#!/usr/bin/env python3
"""Lifecycle runner: pupate -> rebuild -> birth as ONE continuous pipeline.

Closes the gap Stage C v1 left open (it retrained a fresh source instead of
carrying policies across stages). Three phases, three birth arms:

  Phase A  pupa: PupaWorld under scarcity; survivors become metamorphic seeds.
  Mapping  larva {forage,store,grow} -> motor {drive,brake,hold} (H-M hypothesis,
           see scad_life/metamorphosis.py — coordinate-wise relabeling).
  Phase B  rebuild: THREE sim-body-trained NSNs with identical budgets:
             - lifecycle          : L1 seeded from larva priors (matched order)
             - lifecycle_shuffled : SAME priors permuted across neurons (item-1 control)
             - sim_trained        : uniform init (Stage C source recipe)
  Phase C  birth: all ported to the robot body + a genuinely RANDOM-init arm
           (Dirichlet simplex — note Stage C's non-ported arm was actually
           UNIFORM, not random; this fixes that label). Identical adaptation
           config for all arms: eta=0.01 (Stage A finding: gentle wins when
           policies transfer well), motor_noise=0, same targets.

Falsifiable questions:
  Q1 Does developmental carryover confer a birth advantage? (three-way, incl. random)
  Q1b Does assignment ORDER carry information? (matched vs shuffled — item-1 control;
      equal results mean H-M has no signal OR the 2-root collapse hides it)
  Q2 Does larval structure survive birth at all? (retention = cosine similarity
     between mapped priors and final robot policies — the M*-basin persistence test)
  Q3 Where does the self-model live: weights or trajectory?
"""
import csv
import json
import os
import sys

import numpy as np

_REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))  # scad_life/experiments/ -> repo root
sys.path.insert(0, _REPO_ROOT)
from scad_life.world_pupa import PupaWorld
from scad_life.body_sim import BodySimulation
from scad_life.transfer import ROBOT_KW, policy_overlap
from scad_life.metamorphosis import sample_seeds, larva_to_motor_prior

OUT = os.path.join(_REPO_ROOT, "results", "lifecycle", "lifecycle")
os.makedirs(OUT, exist_ok=True)

# ---- phase configs (documented; budgets mirror Stage C source recipe) --------
PUPA_SEED = 7
PUPA_TICKS = 1500          # matches Stage A scarcity condition length
SCARCITY = 2.2             # the selected-harshness level from Stage A tuning
N_MUS = 8
TRAIN_B_EP, TRAIN_B_TICKS = 8, 400     # identical for both trained arms
ADAPT_C_ETA = 0.01         # Stage A: grid-edge gentleness when transfer is good
ADAPT_C_NOISE = 0.0        # clean provenance contrast; noise variants listed next
ADAPT_C_EP, ADAPT_C_TICKS = 6, 400
TARGET_RANGE_ROBOT = (8.0, 16.0)   # smoke-verified reachable on robot specs
SEED_B, SEED_C_BASE = 200, 500
# Item 1 control: fixed permutation seed so the shuffled-prior arm is reproducible.
# NOTE: Phase A collapses to ~2 lineage roots (diversity warning), which weakens this
# test's power — matched-vs-shuffled agreement may reflect "no signal" AND "too few
# distinct priors to distinguish". Both readings are reported, never one alone.
SEED_PERM = 777


def phase_a_pupa():
    """Run the pupa; return survivors + lineage-root count."""
    world = PupaWorld(seed=PUPA_SEED, n_cells=32, scarcity=SCARCITY)
    world.run(n_ticks=PUPA_TICKS, log_every=100)
    alive = [u for u in world.cells.values() if u.alive]
    roots = {u.lineage.split(".")[0] for u in alive}
    return world, alive, len(roots)


def train_sim_body_arm(init_priors=None, seed=SEED_B):
    """Train one nested NSN on the sim crawler body; optionally seeded."""
    sim = BodySimulation(arm="nested", seed=seed)
    if init_priors is not None:
        for j, u in enumerate(sim.ctrl.l1):
            u.p = np.asarray(init_priors[j % len(init_priors)], dtype=float).copy()
            u.M[:] = 0.0
    for _ in range(TRAIN_B_EP):
        sim.run_episode(T=TRAIN_B_TICKS)
    return sim, [u.p.copy() for u in sim.ctrl.l1]


def random_init_priors(rng):
    """Genuinely random Dirichlet simplices (fixes Stage C's uniform mislabel)."""
    return [rng.dirichlet(np.ones(3)) for _ in range(N_MUS)]


def adapt_on_robot(starting_policies, tag, seed, eta=None,
                   motor_noise=ADAPT_C_NOISE, n_episodes=None):
    """Port/randomize onto the robot body and adapt identically for all arms.

    eta/motor_noise/n_episodes default to the lifecycle config; run_retention_sweep.py
    passes overrides so adaptation can actually bite (item 2: retention at eta=0.01
    measured fidelity, not basin persistence). Defaults preserve exact prior behavior.
    """
    dst = BodySimulation(arm="nested", seed=seed,
                         plant_kw={**ROBOT_KW, "motor_noise": float(motor_noise)},
                         target_range=TARGET_RANGE_ROBOT)
    if starting_policies is not None:
        for j, u in enumerate(dst.ctrl.l1):
            u.p = np.asarray(starting_policies[j], dtype=float).copy()
            u.M[:] = 0.0
    eta_use = ADAPT_C_ETA if eta is None else float(eta)
    for u in dst.ctrl.l1:
        u.eta = eta_use
    n_ep = ADAPT_C_EP if n_episodes is None else int(n_episodes)
    rows = []
    for i in range(n_ep):
        res = dst.run_episode(T=ADAPT_C_TICKS)
        res["episode"] = i
        rows.append(res)
    final_p = [u.p.copy() for u in dst.ctrl.l1]
    return {
        "tag": tag,
        "success_rate": float(np.mean([r["success"] for r in rows])),
        "mean_distance": float(np.mean([r["distance_final"] for r in rows])),
        "saturation_mean": float(np.mean([r["w3_saturation_fraction"] for r in rows])),
        "final_policies": final_p,
    }


def cosine(a, b):
    na, nb = np.linalg.norm(a), np.linalg.norm(b)
    return float(np.dot(a, b) / (na * nb)) if na > 0 and nb > 0 else float("nan")


def main():
    print("Phase A: pupating...")
    world, alive, n_roots = phase_a_pupa()
    rng_seed_rng = np.random.default_rng(PUPA_SEED + 1)
    seeds = sample_seeds(world, N_MUS, rng_seed_rng)
    larva_priors = [larva_to_motor_prior(s.p) for s in seeds]
    n_distinct = len({s.lineage.split(".")[0] for s in seeds})
    print(f"  survivors={len(alive)} roots={n_roots}; seeded {N_MUS} neurons from "
          f"{n_distinct} distinct lineages")

    # Item 1 control: SAME priors, permuted across neurons — if matched ≈ shuffled
    # on both success and retention, assignment order carries no information at any
    # pipeline stage (H-M mapping has no signal OR carryover is worthless; the two
    # readings are indistinguishable without more lineage diversity).
    rng_perm = np.random.default_rng(SEED_PERM)
    perm = rng_perm.permutation(N_MUS)
    priors_shuffled = [larva_priors[perm[j]] for j in range(N_MUS)]

    print("Phase B: rebuilding on sim body (three trained arms, identical budget)...")
    sim_life, priors_life = train_sim_body_arm(init_priors=larva_priors)
    sim_shuf, priors_shuf = train_sim_body_arm(init_priors=priors_shuffled)
    sim_flat, priors_flat = train_sim_body_arm(init_priors=None)
    print("  lifecycle / shuffled / sim_trained arms trained")

    print("Phase C: birth into robot body (four arms)...")
    rng_c = np.random.default_rng(SEED_C_BASE + 99)
    rand_priors = random_init_priors(rng_c)

    res_life = adapt_on_robot(priors_life, "lifecycle", SEED_C_BASE + 1)
    res_shuf = adapt_on_robot(priors_shuf, "lifecycle_shuffled", SEED_C_BASE + 4)
    res_flat = adapt_on_robot(priors_flat, "sim_trained", SEED_C_BASE + 2)
    res_rand = adapt_on_robot(rand_priors, "random_init", SEED_C_BASE + 3)

    # ---- retention / overlap metrics ---------------------------------------
    ret_life = [cosine(larva_priors[j], res_life["final_policies"][j])
                for j in range(N_MUS)]
    # shuffled arm: neuron j RECEIVED larva_priors[perm[j]] — compare against that
    # received prior, not the original index (otherwise retention is meaningless)
    ret_shuf = [cosine(larva_priors[perm[j]], res_shuf["final_policies"][j])
                for j in range(N_MUS)]
    ov_flat_start = policy_overlap(priors_flat, res_flat["final_policies"])
    ov_rand_start = policy_overlap(rand_priors, res_rand["final_policies"])

    arms = [res_life, res_shuf, res_flat, res_rand]
    summary = {
        "phase_a": {"survivors": len(alive), "roots": n_roots},
        "arms": [{k: v for k, v in a.items() if k != "final_policies"} for a in arms],
        "larva_retention_per_neuron": [round(x, 4) for x in ret_life],
        "larva_retention_mean": float(np.nanmean(ret_life)),
        "shuffled_retention_per_neuron": [round(x, 4) for x in ret_shuf],
        "shuffled_retention_mean": float(np.nanmean(ret_shuf)),
        "perm_seed": SEED_PERM,
        "sim_trained_overlap_with_start": ov_flat_start,
        "random_init_overlap_with_start": ov_rand_start,
    }

    # ---- verdicts -------------------------------------------------------------
    # THREE-WAY comparison: random_init is the reference that matters. A Q1
    # verdict comparing only lifecycle-vs-sim_trained would overclaim whenever
    # untrained init happens to do well on a given body spec (it did — Stage C's
    # panel B null predicted this shape). All three numbers are printed below.
    s_life = res_life["success_rate"]
    s_flat = res_flat["success_rate"]
    s_rand = res_rand["success_rate"]
    if s_life >= max(s_flat, s_rand) - 0.05:
        q1 = (f"developmental carryover CONFERS an advantage at this scale "
              f"(lifecycle {s_life:.2f} >= both references)")
    elif s_life < min(s_flat, s_rand) + 0.05:
        q1 = (f"larva-seeded birth UNDERPERFORMS both baselines ({s_life:.2f} vs "
              f"{s_flat:.2f}/{s_rand:.2f}) — H-M mapping or carryover is suspect "
              "on this body spec")
    else:
        q1 = (f"mixed/weak signal: lifecycle {s_life:.2f} vs sim-trained {s_flat:.2f} "
              f"vs random {s_rand:.2f} — no clear provenance advantage; consistent "
              "with Stage C panel B null result")
    # Item 1 verdict: matched vs shuffled — success delta AND retention delta.
    diff_ms = res_life["success_rate"] - res_shuf["success_rate"]
    ret_m, ret_s = float(np.nanmean(ret_life)), float(np.nanmean(ret_shuf))
    if abs(diff_ms) <= 0.2 and abs(ret_m - ret_s) <= 0.1:
        q1b = (f"MATCHED ≈ SHUFFLED on both success (Δ{diff_ms:+.2f}) and retention "
               f"({ret_m:.3f} vs {ret_s:.3f}) — assignment order carries no "
               "information; H-M mapping has no signal at any pipeline stage OR the "
               "2-root Phase A collapse makes them indistinguishable")
    elif ret_m > ret_s + 0.1 or diff_ms > 0.2:
        q1b = (f"MATCHED retains more structure (ret {ret_m:.3f} vs {ret_s:.3f}; "
               f"success Δ{diff_ms:+.2f}) — assignment order carries some signal")
    else:
        q1b = (f"mixed/weak separation between matched and shuffled "
               f"(Δsuccess {diff_ms:+.2f}, Δretention {ret_m - ret_s:+.3f}) — "
               "inconclusive at n=6")

    ret = summary["larva_retention_mean"]
    q2 = (f"larval structure retention after birth: {ret:.3f} "
          + (">=0.9: persisted nearly intact; 0.7-0.9: partially survived; "
             "<0.7: did not survive adaptation"))

    with open(f"{OUT}/lifecycle_summary.json", "w") as f:
        json.dump(summary, f, indent=2)
    lines = ["# Lifecycle run summary (pupa -> rebuild -> birth)", "",
             f"## Phase A: {len(alive)} survivors from 32 founders, {n_roots} lineage roots", ""]
    if n_distinct < N_MUS:
        lines.append(f"- WARNING: only {n_distinct} distinct lineages among the "
                     f"{N_MUS} seeded neurons (cyclic assignment) — priors are "
                     "near-clones; diversity caveat applies to Q1/Q2")
    lines += ["", "## Phase C arms (identical adaptation config)", ""]
    for a in arms:
        lines.append(f"- **{a['tag']}**: success {a['success_rate']:.2f}, "
                     f"dist {a['mean_distance']:.1f}, saturation {a['saturation_mean']:.2f}")
    lines += ["", f"## Q1 — does development confer transfer advantage?\n{q1}", "",
              f"## Q1b — shuffled-prior control (item 1): does assignment order matter?\n{q1b}",
              f"- matched retention: {[round(x, 3) for x in ret_life]} (mean {ret_m:.3f})",
              f"- shuffled retention: {[round(x, 3) for x in ret_shuf]} (mean {ret_s:.3f})",
              "", f"## Q2 — retention of larval structure through birth\n{q2}",
              f"- per-neuron retention: {[round(x, 3) for x in ret_life]}",
              f"- sim_trained overlap with its own start: {ov_flat_start:.3f} — "
              "adaptation at eta=0.01 barely moves policies, so high retention "
              "measures transfer FIDELITY through birth, not restructuring under "
              "adaptation; a meaningful basin-persistence test needs larger eta or "
              "a noisier body where adaptation actually bites", "",
              f"- three-way reference: lifecycle {s_life:.2f} vs sim_trained "
              f"{s_flat:.2f} vs random_init {s_rand:.2f}", "",
              "## Caveats", "",
              "- H-M mapping (forage->drive, store->brake, grow->hold) is a labeled",
              "  hypothesis; an adverse Q1 verdict indicts the mapping OR the carryover.",
              f"- Adaptation config fixed at eta={ADAPT_C_ETA}, noise={ADAPT_C_NOISE}:",
              "  Stage A found gentle adaptation wins when transfer is good, so arms",
              "  differ mainly through INITIAL policy quality — which is the point.",
              "- n=6 episodes/arm; small-sample noise around common regimes expected."]
    with open(f"{OUT}/lifecycle_summary.md", "w") as f:
        f.write("\n".join(lines))

    # ---- plot ------------------------------------------------------------------
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, axes = plt.subplots(1, 2, figsize=(12, 4.5))
    ax = axes[0]
    tags = [a["tag"] for a in arms]
    x = np.arange(len(tags)); wdt = 0.38
    succ = [a["success_rate"] for a in arms]
    dist = [a["mean_distance"] for a in arms]
    ax.bar(x - wdt / 2, succ, wdt, color="tab:blue", label="success rate")
    ax.set_ylabel("success rate")
    ax2 = ax.twinx()
    ax2.bar(x + wdt / 2, dist, wdt, color="tab:red", alpha=0.6, label="mean distance")
    ax2.set_ylabel("mean final distance (lower better)")
    ax.set_xticks(x); ax.set_xticklabels(tags)
    ax.set_title("Four birth arms on robot body\n(matched / shuffled / sim-trained / random)")
    h1, l1 = ax.get_legend_handles_labels(); h2, l2 = ax2.get_legend_handles_labels()
    ax.legend(h1 + h2, l1 + l2, fontsize=8, loc="upper right")

    ax = axes[1]
    xw = np.arange(N_MUS); bw = 0.4
    ax.bar(xw - bw / 2, ret_life, bw, color="tab:green", label="matched")
    ax.bar(xw + bw / 2, ret_shuf, bw, color="tab:orange", alpha=0.75,
           label="shuffled (item 1 control)")
    mean_ret = float(np.nanmean(ret_life))
    mean_ret_s = float(np.nanmean(ret_shuf))
    ax.axhline(mean_ret, ls="--", c="k", lw=0.8)
    ax.text(0.2, min(1.0, mean_ret + 0.04), f"matched mean {mean_ret:.3f}", fontsize=7)
    ax.set_ylim(0, 1.05)
    ax.set_xlabel("neuron index (seeded from distinct larval lineages)")
    ax.set_ylabel("cosine(received prior, final robot policy)")
    ax.set_title("Q2/Q1b: retention — matched vs shuffled\n(dashed = matched mean)")
    ax.legend(fontsize=8)

    fig.tight_layout()
    fig.savefig(f"{OUT}/lifecycle_overview.png", dpi=130)
    plt.close(fig)

    print("\n".join(lines))


if __name__ == "__main__":
    main()
