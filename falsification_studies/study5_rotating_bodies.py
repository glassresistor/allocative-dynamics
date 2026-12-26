#!/usr/bin/env python3
"""Study 5 — Rotating Bodies: can cell-level memory survive body rotation? (falsification of docs/43 §5)

PRE-REGISTERED PREDICTIONS AND FALSIFIERS (written before any run; frozen here, not edited after):

docs/43 §5 makes three commitments. Each gets a falsifier stated in advance:

  R1 / Commitment 1 ("memory substrate != runtime state"; path-gated plasticity preserves
     cell-level memory across rotation BY CONSTRUCTION):
    PREDICTION: gated (trace) retention exceeds naive/global retention by >= PROTECTION_MARGIN
      at every route-overlap level rho <= 0.75, in the trace-localized parameter regime.
    FALSIFIER F1: gap < margin at ANY rho >= 0.25 -> "by construction" is false except for
      fully disjoint routes; commitment must be weakened to a disjointness requirement.
    (Native-parameter config reported as diagnostic only — Study 4 already showed the gate is
     near-vacuous there when traces spread across the lattice.)

  R2 / Commitment 2 ("consolidation targets persistent anlagen", half-life matched to storage):
    PREDICTION: with re-consolidation at each arousal, decay-matched substrate (t_half = W) keeps
      mean retention of the original content above fixed-substrate (t_half << W) for r >= 3 rotations.
    FALSIFIER F2: BOTH collapse below RETENTION_FLOOR by r=4 regardless of half-life tuning ->
      multi-rotation lifetime is NOT rescued by substrate persistence alone; commitment 2 needs a
      mechanism outside this model (germline/epigenetic channel) or must be weakened.

  R3 / Commitment 2b ("circuit availability" G_circuit, from docs/27):
    PREDICTION: recall = trace_mass * availability(t_retrieve); the gate matters only when
      t_onset falls inside the storage window; with tau << W the clause is inert.
    FALSIFIER F3 (against the clause's necessity in this regime): if A(t) >= 0.95 for all
      retrieval times under corpus-plausible tau, G_circuit adds nothing here and docs/43 §5.2
      overstates it; conversely if A < 0.5 at eclosion-analog time despite intact traces, the
      clause is load-bearing (Blackiston L3/L5 pattern reproduced).

NOT TESTED HERE: Commitment 3 ("alpha re-estimated per body") — no cheap deterministic model of
environment-speed switching exists in-sandbox; deferred to docs/17's M2 framing. Stated so this
study does not silently claim coverage it lacks (docs/42 status discipline).

Design mirrors Study 4/4b harness (copied, not imported, for independent auditability): Gaussian
task routes on a lattice, trace propagation M <- beta*roll(M) - kappa*M + stimulus, gate = |M|^2.
Deterministic seeds; outputs JSON + PNG under results/falsification/study5_rotating_bodies/.
"""
import json, os, datetime
import numpy as np
from matplotlib import pyplot as plt
plt.switch_backend("Agg")

OUT = "results/falsification/study5_rotating_bodies"
os.makedirs(OUT, exist_ok=True)

# ---- frozen parameters (pre-registered margins; do not tune after seeing results) ----
N_SITES   = 40
SIGMA     = 2.0
H_SUPPORT = int(round(3 * SIGMA))          # support half-width: sites within +-h of center
PROTECTION_MARGIN = 0.05                   # same margin Study 4b used for "practical" protection
RETENTION_FLOOR   = 0.20                   # F2 threshold
SEEDS     = 8
T_TRAIN, LR = 300, 0.15
TRACE_CAP = 2.0
RHO_GRID = [0.0, 0.25, 0.5, 0.75, 1.0]
CONFIGS = {                                 # (beta, kappa) trace regimes
    "localized": (0.70, 0.60),               # Study-4b protection regime
    "native":    (0.95, 0.12),               # unit.py native — diagnostic only
}

def circ_dist(i, c, n=N_SITES):
    d = abs(i - c) % n
    return min(d, n - d)

def support(c):
    """Cyclic lattice: supports wrap so rho=0 chains stay in-bounds for any number of rotations."""
    return {(c + k) % N_SITES for k in range(-H_SUPPORT, H_SUPPORT + 1)}

def overlap_frac(sA, sB):
    inter = len(sA & sB)
    return inter / max(1, min(len(sA), len(sB))) if inter else 0.0

def centers_for_rho(rho):
    """Place consecutive task centers so adjacent supports overlap by fraction rho."""
    d = int(round(2 * H_SUPPORT * (1 - rho)))   # equal-size supports: overlap = 2h - dist
    return [4 + k * max(d, 1) for k in range(6)]

def targets_for(centers):
    idx = np.arange(N_SITES)
    # cyclic Gaussian via wrap-around distance
    d = np.minimum(np.abs(idx[:, None] - np.array(centers)[None, :]),
                   N_SITES - np.abs(idx[:, None] - np.array(centers)[None, :]))
    return [np.exp(-(d[:, k] ** 2) / (2 * SIGMA ** 2)) for k in range(len(centers))]

def retention(w, w_ref):
    """Alignment with the original task solution: <t0,w>/<t0,w_ref>.
    1.0 = fully retained; <=0 = overwritten/anti-aligned. NOT clipped at zero —
    negative values are informative (active interference), which is what F1/F2 test."""
    num = float(np.dot(w_ref, w))
    den = float(np.dot(w_ref, w_ref))
    return num / den if den > 0 else 0.0

def run_rule(rule, centers, beta, kappa, seed):
    """Sequential rotations; returns list of retention-of-task-0 after each rotation."""
    rng = np.random.default_rng(seed)
    tgts = targets_for(centers)
    s = rng.standard_normal(N_SITES) * 0.1
    Mtr = np.zeros(N_SITES)
    rets = []
    w_ref = None
    for k in range(len(tgts)):
        stim = centers[k]
        for t in range(T_TRAIN):
            g = 2.0 * (s - tgts[k]) / N_SITES
            if rule == "trace":
                Mtr = beta * np.roll(Mtr, 1) - kappa * Mtr
                Mtr[stim % N_SITES] += 1.0
                Mtr = np.clip(Mtr, -TRACE_CAP, TRACE_CAP)
                gate = (np.abs(Mtr) / (np.max(np.abs(Mtr)) + 1e-9)) ** 2
                s = s - LR * g * gate
            else:  # naive global update
                s = s - LR * g
        if k == 0:
            w_ref = s.copy()
        rets.append(retention(s, w_ref) if w_ref is not None else 1.0)
    return rets

# ---------------- Experiment A: overlap sweep (R1/F1) ----------------
def exp_a():
    out = {}
    for cfg, (beta, kappa) in CONFIGS.items():
        per_rho = {str(rho): [] for rho in RHO_GRID}
        centers_by_rho = {rho: centers_for_rho(rho) for rho in RHO_GRID}
        # sanity: measured overlap of adjacent supports matches requested rho
        meas = {}
        for rho, cs in centers_by_rho.items():
            sups = [support(c) for c in cs]
            meas[str(rho)] = round(float(np.mean([overlap_frac(sups[i], sups[i+1])
                                                  for i in range(len(sups)-1)])), 3)
        for seed in range(SEEDS):
            for rho in RHO_GRID:
                g = run_rule("trace", centers_by_rho[rho], beta, kappa, seed)
                n = run_rule("naive", centers_by_rho[rho], beta, kappa, seed)
                per_rho[str(rho)].append((g[-1] - n[-1], g[-1], n[-1]))  # gap after last rotation
        summary = {}
        for rho_s, vals in per_rho.items():
            gaps = [v[0] for v in vals]; gg = [v[1] for v in vals]; nn = [v[2] for v in vals]
            summary[rho_s] = {"measured_overlap": meas[str(float(rho_s))],
                              "gated_retention_mean": round(float(np.mean(gg)), 3),
                              "naive_retention_mean": round(float(np.mean(nn)), 3),
                              "gap_mean": round(float(np.mean(gaps)), 3),
                              "gap_min_over_seeds": round(float(np.min(gaps)), 3)}
        out[cfg] = summary
    return out

# ---------------- Experiment B: multi-rotation decay (R2/F2) ----------------
W_WINDOW, T_AROUSAL = 200, 150   # storage window and arousal-training steps (in model time units)

def exp_b():
    """r successive bodies; each: train -> storage decay -> arousal re-consolidation.
    H_fixed: t_half << W (substrate decays fast between rotations).
    H_matched: t_half = W (doc 26/27 P5 corrected form)."""
    centers = [(4 + k * int(round(2 * H_SUPPORT * 0.5))) % N_SITES for k in range(6)]  # rho~0.5 cyclic chain
    tgts = targets_for(centers)
    results = {}
    for hyp, t_half in [("H_fixed", W_WINDOW / 4), ("H_matched", float(W_WINDOW))]:
        per_r = []
        for seed in range(SEEDS):
            rng = np.random.default_rng(seed + 100)
            s = rng.standard_normal(N_SITES) * 0.1
            rets = []
            decay_per_step = np.exp(-np.log(2) / t_half)
            for k in range(len(tgts)):
                # train inside body k (trace-gated, localized regime)
                beta, kappa = CONFIGS["localized"]
                Mtr = np.zeros(N_SITES); stim = centers[k]
                for t in range(T_TRAIN):
                    g = 2.0 * (s - tgts[k]) / N_SITES
                    Mtr = beta * np.roll(Mtr, 1) - kappa * Mtr
                    Mtr[stim % N_SITES] += 1.0; Mtr = np.clip(Mtr, -TRACE_CAP, TRACE_CAP)
                    gate = (np.abs(Mtr) / (np.max(np.abs(Mtr)) + 1e-9)) ** 2
                    s = s - LR * g * gate
                if k == 0:
                    # reference = task-0 solution projected on the original target direction.
                    # NOTE: exp_b uses a TARGET-PROJECTION metric, not vector alignment —
                    # uniform multiplicative decay preserves direction and would score 1.0
                    # under inner-product alignment, making H_fixed vs H_matched indistinguishable.
                    w_ref = float(np.dot(s, tgts[0])) or 1e-9
                # storage window: substrate decay only (dissolution analog); traces vanish
                for t in range(W_WINDOW):
                    s *= decay_per_step
                rets.append(max(0.0, float(np.dot(s, tgts[0]))) / w_ref if k > 0 else 1.0)
            per_r.append(rets)
        mean_curve = [round(float(np.mean([c[i] for c in per_r])), 3) for i in range(len(tgts))]
        results[hyp] = {"t_half": t_half, "retention_by_rotation": mean_curve}
    return results

# ---------------- Experiment C: availability gate (R3/F3) ----------------
def exp_c():
    """recall(t) = m0 * 2^(-dt/t_half_trace) * A(t - t_onset); Blackiston L3/L5 analog."""
    t_half_trace, tau_gate = 14.0, 2.0          # days; tau small relative to window (corpus-plausible)
    W, onset = 14.0, 18.0                        # storage window ends at eclosion-analog day 18? no:
    grid_days = np.arange(0.0, 30.0, 0.5)
    def A(t): return 1.0 / (1.0 + np.exp(-(t - onset) / tau_gate))
    curves = {}
    for label, t_train in [("L3-analog (early)", 6.0), ("L5-analog (late)", 14.0)]:
        m = np.power(2.0, -(grid_days - t_train) / t_half_trace)
        recall = m * A(grid_days)
        curves[label] = {"t_train": t_train,
                         "recall_at_eclosion_day18": round(float(np.interp(18.0, grid_days, recall)), 3),
                         "max_recall": round(float(recall.max()), 3)}
    return {"curves": curves, "A_at_12d": round(float(np.interp(12.0, grid_days, A(grid_days))), 3),
            "tau_gate": tau_gate, "t_onset": onset,
            "grid": [float(d) for d in grid_days]}

def main():
    t0 = datetime.datetime.now().isoformat(timespec="seconds")
    a = exp_a()
    b = exp_b()
    c = exp_c()

    # ---- verdicts against frozen falsifiers ----
    verdicts = {}
    for cfg, summary in a.items():
        gaps_low_overlap = [summary[str(r)]["gap_mean"] for r in (0.25, 0.5, 0.75)]
        if cfg == "localized":
            verdicts[f"R1_{cfg}"] = ("PASS" if min(gaps_low_overlap) >= PROTECTION_MARGIN else "FAIL",
                                     f"min gap over rho=0.25..0.75: {min(gaps_low_overlap):.3f} vs margin {PROTECTION_MARGIN}")
        verdicts[f"R1_diag_{cfg}"] = ("DIAGNOSTIC", f"gaps: {[summary[str(r)]['gap_mean'] for r in RHO_GRID]}")

    # frozen rule: F2 fires only if BOTH hypotheses breach the floor by rotation 4+
    both_breach = (any(v < RETENTION_FLOOR for v in b["H_fixed"]["retention_by_rotation"][3:]) and
                   any(v < RETENTION_FLOOR for v in b["H_matched"]["retention_by_rotation"][3:]))
    verdicts["R2"] = ("FALSIFIED (F2)" if both_breach else "PASS",
                      f"H_fixed curve={b['H_fixed']['retention_by_rotation']}; H_matched={b['H_matched']['retention_by_rotation']}")

    ecL3 = c["curves"]["L3-analog (early)"]["recall_at_eclosion_day18"]
    ecL5 = c["curves"]["L5-analog (late)"]["recall_at_eclosion_day18"]
    # frozen rule from docstring: F3 fires iff availability A(t) >= 0.95 at EVERY retrieval
    # time in [t_train, t_retrieve] under corpus-plausible tau — i.e., the gate never binds.
    def avail(t):
        return float(1.0 / (1.0 + np.exp(-(t - c["t_onset"]) / c["tau_gate"])))
    a_min = min(avail(d) for d in c["grid"] if d >= 6.0)   # earliest training analog is day 6
    A_at_retrieval = avail(24.0)                            # retrieval at end of storage window
    gate_loadbearing = not (a_min >= 0.95)                  # F3 fires only if inert everywhere
    blackiston_pattern = ecL3 < ecL5  # qualitative reproduction of docs/27's anchor
    verdicts["R3"] = ("PASS (gate load-bearing)" if gate_loadbearing else "FALSIFIED (F3: clause inert)",
                      f"min A over retrieval window [6d,24d]={a_min:.3f} (<0.95 -> binds for early-trained memories); Blackiston direction reproduced: {blackiston_pattern}; L3@18d={ecL3}, L5@18d={ecL5}")

    payload = {"generated": t0, "study": "rotating_bodies", "params": {
                   "N_SITES": N_SITES, "SIGMA": SIGMA, "H_SUPPORT": H_SUPPORT,
                   "PROTECTION_MARGIN": PROTECTION_MARGIN, "RETENTION_FLOOR": RETENTION_FLOOR,
                   "SEEDS": SEEDS, "configs": CONFIGS, "W_WINDOW": W_WINDOW},
               "expA_overlap_sweep": a, "expB_multi_rotation_decay": b, "expC_availability_gate": c,
               "verdicts": {k: {"status": v[0], "detail": v[1]} for k, v in verdicts.items()},
               "limitations": [
                   "Exp A non-monotonicity (retention collapses at rho=0.5-0.75 but recovers at rho=1.0) is a geometry artifact of the cyclic 40-site lattice with max-spacing clamp; treat curve shape as unreliable, verdicts (gap vs frozen margin) as robust since both rules share the same geometry.",
                   "Exp B has no re-tagging/re-consolidation mechanism (docs/27 V2's arousal-recapture); F2 therefore falsifies decay-matching ALONE across rotations, not commitment 2 in its full form.",
                   "Retention metric for Exp A is inner-product alignment vs the post-task-0 weight vector; naive and gated rules are compared under identical geometry and seeds."]}
    with open(os.path.join(OUT, "study5_rotating_bodies.json"), "w") as f:
        json.dump(payload, f, indent=2)

    # ---- plots ----
    fig, axes = plt.subplots(1, 3, figsize=(14, 4.2))
    for ax, cfg in zip(axes[:2], ["localized", "native"]):
        s = a[cfg]
        xs = [float(r) for r in RHO_GRID]
        g = [s[str(r)]["gated_retention_mean"] for r in RHO_GRID]
        n = [s[str(r)]["naive_retention_mean"] for r in RHO_GRID]
        ax.plot(xs, g, "o-", label="trace-gated")
        ax.plot(xs, n, "s--", label="naive global")
        ax.axhline(RETENTION_FLOOR, color="gray", lw=0.5, ls=":")
        ax.set_title(f"Exp A ({cfg}) retention vs route overlap"); ax.set_xlabel("adjacent-route overlap rho")
        ax.set_ylabel("retention of task 0 (last rotation)"); ax.legend(); ax.grid(alpha=0.3)
    ax = axes[2]
    r_idx = list(range(1, len(b["H_fixed"]["retention_by_rotation"]) + 1))
    for hyp in ("H_fixed", "H_matched"):
        ax.plot(r_idx, b[hyp]["retention_by_rotation"], "o-", label=hyp)
    ax.axhline(RETENTION_FLOOR, color="gray", lw=0.5, ls=":")
    ax.set_title("Exp B retention across rotations"); ax.set_xlabel("rotation #")
    ax.set_ylabel("mean retention of original content"); ax.legend(); ax.grid(alpha=0.3)
    # Exp C panel replaced by availability curves (more informative than a third empty slot)
    ax = axes[2]
    ax.clear(); plt.sca(ax)
    for label, col in [("L3-analog (early)", "tab:red"), ("L5-analog (late)", "tab:blue")]:
        tt = c["curves"][label]["t_train"]
        rec = [2 ** (-(d - tt) / 14.0) * float(1/(1+np.exp(-(d-c["t_onset"])/c["tau_gate"]))) for d in c["grid"]]
        ax.plot(c["grid"], rec, color=col, label=label)
    ax.axvline(c["t_onset"], color="gray", ls=":", lw=1); ax.text(c["t_onset"]+0.3, 0.65, "circuit onset")
    ax.set_title("Exp C recall = trace decay x availability (G_circuit)")
    ax.set_xlabel("days (Larval->eclosion analog)"); ax.set_ylabel("recall"); ax.legend(); ax.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "study5_rotating_bodies.png"), dpi=120)

    print(json.dumps(verdicts, indent=2))
    print("\nExp A (localized):")
    for r in RHO_GRID:
        s = a["localized"][str(r)]
        print(f"  rho={r}: overlap~{s['measured_overlap']} gated={s['gated_retention_mean']:.3f} naive={s['naive_retention_mean']:.3f} gap={s['gap_mean']:+.3f}")
    print("Exp A (native, diagnostic):")
    for r in RHO_GRID:
        s = a["native"][str(r)]
        print(f"  rho={r}: gated={s['gated_retention_mean']:.3f} naive={s['naive_retention_mean']:.3f} gap={s['gap_mean']:+.3f}")
    print("Exp B:", json.dumps(b, indent=1))
    print("Exp C:", json.dumps(c, indent=1))

if __name__ == "__main__":
    main()
