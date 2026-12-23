#!/usr/bin/env python3
"""Retention sweep (item 2): does larval structure survive adaptation that BITES?

Stage C / lifecycle v1 measured retention at eta=0.01 where policies barely move
(sim_trained self-overlap was 0.999) — high retention there measures transfer
FIDELITY, not basin persistence. This sweep raises eta and adds motor noise so
plasticity actually restructures policies, then asks:

  - Does lifecycle retention decay toward chance as adaptation moves more?
    (provenance is erased uniformly)
  - Or does it resist restructuring while random-init drifts freely?
    (basin attraction — Theorem III's stable fixed point doing real work)

Arms per config: "ported" (lifecycle-trained NSN ported to robot) vs "random"
(fresh Dirichlet init, no training). Metrics: mean L1 movement ||p_end - p_start||_1,
retention (ported) / self-overlap (random), plus task stats. The random arm is the
reference for how much ANY policy moves at each rate — without it, retention decay
cannot be attributed to erasure of structure vs generic drift.

Pipeline helpers are imported from run_lifecycle.py (single source of truth — no
duplication drift); Phase A/B re-run deterministically so numbers stay comparable
with results/lifecycle/lifecycle artifacts. Runtime ~60-90 s.
"""
import csv
import json
import os
import sys

import numpy as np

_REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))  # scad_life/experiments/ -> repo root
sys.path.insert(0, _REPO_ROOT)
sys.path.insert(1, os.path.dirname(os.path.abspath(__file__)))  # sibling runners (run_lifecycle.py)
from run_lifecycle import (phase_a_pupa, train_sim_body_arm,
                           random_init_priors, adapt_on_robot, cosine)
from scad_life.metamorphosis import sample_seeds, larva_to_motor_prior

OUT = os.path.join(_REPO_ROOT, "results", "lifecycle", "retention_sweep")
os.makedirs(OUT, exist_ok=True)

ETAS = [0.01, 0.03, 0.1, 0.3]      # spans the fidelity regime (0.01) to aggressive
NOISES = [0.0, 0.15]               # Theorem III variance term
N_EP_SWEEP = 4                     # shorter episodes: more configs in budget
ADAPT_TICKS_OVERRIDE = None        # adapt_on_robot default ticks used below via n_episodes only
SEED_BASE = 700


def l1_movement(p_start, p_end):
    """Mean L1 distance between start and end policies across neurons."""
    return float(np.mean([np.linalg.norm(np.asarray(b) - np.asarray(a), ord=1)
                          for a, b in zip(p_start, p_end)]))


def main():
    print("source: Phase A pupa + lifecycle training (deterministic)...")
    world, alive, n_roots = phase_a_pupa()
    rng_seed_rng = np.random.default_rng(7 + 1)
    seeds = sample_seeds(world, 8, rng_seed_rng)
    larva_priors = [larva_to_motor_prior(s.p) for s in seeds]
    _, priors_life = train_sim_body_arm(init_priors=larva_priors)

    # FIXED random start reused across configs so only eta/noise vary between them
    rng_fix = np.random.default_rng(909)
    rand_fixed = random_init_priors(rng_fix)

    rows_out = []
    counter = 0
    for noise in NOISES:
        for eta in ETAS:
            res_ported = adapt_on_robot(priors_life, f"ported_e{eta}_n{noise}",
                                        SEED_BASE + counter,
                                        eta=eta, motor_noise=noise,
                                        n_episodes=N_EP_SWEEP)
            counter += 1
            res_random = adapt_on_robot(rand_fixed, f"random_e{eta}_n{noise}",
                                        SEED_BASE + counter,
                                        eta=eta, motor_noise=noise,
                                        n_episodes=N_EP_SWEEP)
            counter += 1
            ret = [cosine(larva_priors[j], res_ported["final_policies"][j])
                   for j in range(8)]
            mov_p = l1_movement(priors_life, res_ported["final_policies"])
            mov_r = l1_movement(rand_fixed, res_random["final_policies"])
            self_ov_r = float(np.mean([cosine(rand_fixed[j], res_random["final_policies"][j])
                                       for j in range(8)]))
            rows_out.append({
                "noise": noise, "eta": eta,
                "ported_retention_mean": float(np.nanmean(ret)),
                "ported_retention_per_neuron": [round(x, 4) for x in ret],
                "ported_movement_l1": mov_p,
                "random_self_overlap": self_ov_r,
                "random_movement_l1": mov_r,
                "ported_success": res_ported["success_rate"],
                "random_success": res_random["success_rate"],
                "ported_saturation": res_ported["saturation_mean"],
            })
            print(f"  eta={eta:<5} noise={noise:<4}: retention="
                  f"{rows_out[-1]['ported_retention_mean']:.3f} "
                  f"mov_p={mov_p:.3f} mov_r={mov_r:.3f}")

    with open(f"{OUT}/sweep.csv", "w") as f:
        w = csv.writer(f)
        cols = [k for k in rows_out[0] if not isinstance(rows_out[0][k], list)] + \
               ["ported_retention_per_neuron"]
        w.writerow(cols)
        for r in rows_out:
            w.writerow([r[c] if c != "ported_retention_per_neuron"
                        else json.dumps(r[c]) for c in cols])

    # ---- verdict logic ---------------------------------------------------------
    def curve(arm_key, noise):
        pts = [(r["eta"], r[arm_key]) for r in rows_out if r["noise"] == noise]
        return pts

    ret_hi = [r["ported_retention_mean"] for r in rows_out
              if r["noise"] == 0.15 and r["eta"] >= 0.1]
    mov_gap = [abs(r["ported_movement_l1"] - r["random_self_overlap"]) for r in rows_out]
    ret_lo_all = min(r["ported_retention_mean"] for r in rows_out)

    if all(x > 0.8 for x in ret_hi):
        verdict = ("PERSISTENCE: retention stays >=0.8 even under aggressive "
                   "adaptation — structure resists restructuring, consistent with "
                   "Theorem III basin attraction")
    elif min(ret_hi) < 0.6 and max(mov_gap) < 0.15:
        verdict = ("UNIFORM ERASURE: retention collapses at high eta/noise AND the "
                   "ported arm moves about as much as random policies drift — "
                   "adaptation erases provenance generically, no special basin work")
    else:
        verdict = (f"INTERMEDIATE/unresolved: retention ranges {ret_lo_all:.2f}-"
                   f"{max(r['ported_retention_mean'] for r in rows_out):.2f} across "
                   "configs; no clean persistence-vs-erasure split — read the curves")

    summary = {"verdict": verdict, "rows": [{k: v for k, v in r.items()
               if not isinstance(v, list)} for r in rows_out],
               "etas": ETAS, "noises": NOISES}
    with open(f"{OUT}/sweep_summary.json", "w") as f:
        json.dump(summary, f, indent=2)

    lines = ["# Retention sweep summary (item 2)", "",
             f"## Verdict: {verdict}", "",
             "| eta | noise | retention(ported) | mov_ported | self_ov(random) | mov_random |", "|"]
        
    lines = ["# Retention sweep summary (item 2)", "",
             f"## Verdict: {verdict}", "",
             "| eta | noise | retention(ported) | mov_ported | self_ov(random) | mov_random |", "|"]
        
    lines = ["# Retention sweep summary (item 2)", "",
             f"## Verdict: {verdict}", "",
             "| eta | noise | retention(ported) | mov_ported | self_ov(random) | mov_random |", "|"]
        
    lines = ["# Retention sweep summary (item 2)", "",
             f"## Verdict: {verdict}", "",
             "| eta | noise | retention(ported) | mov_ported | self_ov(random) | mov_random |", "|"]
        
    lines = ["# Retention sweep summary (item 2)", "",
             f"## Verdict: {verdict}", "",
             "| eta | noise | retention(ported) | mov_ported | self_ov(random) | mov_random |", "|"]
        
    lines = ["# Retention sweep summary (item 2)", "",
             f"## Verdict: {verdict}", "",
             "| eta | noise | retention(ported) | mov_ported | self_ov(random) | mov_random |", "|"]
        
    lines = ["# Retention sweep summary (item 2)", "",
             f"## Verdict: {verdict}", "",
             "| eta | noise | retention(ported) | mov_ported | self_ov(random) | mov_random |", "|"]
        
    lines = ["# Retention sweep summary (item 2)", "",
             f"## Verdict: {verdict}", "",
             "| eta | noise | retention(ported) | mov_ported | self_ov(random) | mov_random |", "|"]
        
    lines = ["# Retention sweep summary (item 2)", "",
             f"## Verdict: {verdict}", "",
             "| eta | noise | retention(ported) | mov_ported | self_ov(random) | mov_random |", "|"]
        
    lines = ["# Retention sweep summary (item 2)", "",
             f"## Verdict: {verdict}", "",
             "| eta | noise | retention(ported) | mov_ported | self_ov(random) | mov_random |", "|"]
        
    lines = ["# Retention sweep summary (item 2)", "",
             f"## Verdict: {verdict}", "",
             "| eta | noise | retention(ported) | mov_ported | self_ov(random) | mov_random |", "|"]
        
    lines = ["# Retention sweep summary (item 2)", "",
             f"## Verdict: {verdict}", "",
             "| eta | noise | retention(ported) | mov_ported | self_ov(random) | mov_random |", "|"]
        
    lines = ["# Retention sweep summary (item 2)", "",
             f"## Verdict: {verdict}", "",
             "| eta | noise | retention(ported) | mov_ported | self_ov(random) | mov_random |", "|"]
        
    lines = ["# Retention sweep summary (item 2)", "",
             f"## Verdict: {verdict}", ""]

    for r in rows_out:
        lines.append(f"| {r['eta']:<5} | {r['noise']:<4} | {r['ported_retention_mean']:.3f} "
                     f"| {r['ported_movement_l1']:.3f} | {r['random_self_overlap']:.3f} "
                     f"| {r['random_movement_l1']:.3f} |")
    lines += ["", "## Caveats", "",
              "- n=4 episodes/config; retention estimates noisy per config.",
              "- Phase A 2-root collapse means ported priors are near-clones (same as",
              "  lifecycle run — deterministic seeds keep numbers comparable).",
              "- 'random' arm uses a FIXED start across configs so movement differences",]
    

if __name__ == "__main__":
    main()
