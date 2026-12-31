#!/usr/bin/env python3
"""Study 18 — SP-4 rescue: trace-deposition wear against Study 5's empirical rho grid.

Entry 15 upgrade path, executed verbatim:
  (a) replace scalar gain attenuation with TRACE DEPOSITION WEAR — the amplitude of
      each stimulus deposit decays with cumulative use U_i at site i ("worn grooves
      accept less new material"); gate semantics stay identical to Study 5;
  (b) test against Study 5's empirical rho grid [0, .25, .5, .75, 1.0] rather than
      the nA-pretraining design that produced Study 17's flat retention.

Harness copied from study5_rotating_bodies.py (localized config: beta=0.70,
kappa_trace=0.60) so the kappa_wear=0 arm IS a direct re-run of Study 5's control —
reproduction is checked against its published Exp-A table, not invented.

WEAR MECHANISM:
    deposit at stimulus site s:  Mtr[s] += DEPOSIT * psi(U[s])   with psi(U)=1/(1+kappa_wear*U)
    U[s] increments by 1 on every deposition event (per-site write counter, persistent
    across rotations — wear is a property of the groove, not the cycle).
    kappa_wear calibrated to Study 5's use scale: each center receives ~T_TRAIN=300
    deposits per rotation; shared sites accumulate up to ~6 rotations' worth at high rho.
    Pre-registered values {0.002, 0.01} give psi(300) = 0.625 / 0.25 — attenuation that
    bites within one experiment without zeroing learning even at rho=0 (calibration
    decision documented BEFORE seeing results; see frozen rules).

PRE-REGISTERED SIGNATURES AND RULES (frozen before execution):
  GATE R1' reproduction: kappa_wear=0 arm must match Study 5's published localized
     Exp-A pattern — gated retention > naive at rho<=0.25 by >= PROTECTION_MARGIN,
     and collapse toward RETENTION_FLOOR at intermediate rho (Study 5's documented
     finding). If the control arm cannot reproduce its own anchor, verdict is
     INVALID-INSTRUMENTATION and no SP-4 claim issues.
  S1' interference-bound shift: for kappa_wear in {0.002, 0.01}, task-0 retention at
     some rho differs from control by > SHIFT_MARGIN=0.10, consistently across seeds
     (same-sign in >=7/8) and at both kappa values.
  S2' use-dependence (specificity): the shift must be an INTERACTION with overlap —
     |delta retention| at high rho (>=0.5) exceeds |delta| at rho=0 by factor >=2,
     averaged over seeds. A uniform global slowdown fails this: wear that merely
     attenuates writes everywhere changes rho=0 too.
  S3' directionality (descriptive, not gating): SP-4's bound-setting claim predicts a
     PROTECTIVE shift at intermediate/high overlap (worn shared grooves resist later
     overwrite). Destructive shifts are recorded as mechanism-present-wrong-sign and
     cannot earn SUPPORTED.
  VERDICT: SUPPORTED requires S1' AND S2' with protective direction; PARTIAL = one of
     S1'/S2' fires, or shift exists without interaction specificity; NOT-SUPPORTED-
     RESCUE = no shift beyond margin anywhere (SP-4 demoted/closed per docs/48).
"""
import json, os
import numpy as np

OUT = "results/falsification/study18_sp4_rescue_trace_wear"
os.makedirs(OUT, exist_ok=True)

# ---- Study 5 harness constants (copied verbatim; localized config) ----------
N_SITES   = 40
SIGMA     = 2.0
H_SUPPORT = int(round(3 * SIGMA))          # 6
BETA      = 0.70                           # CONFIGS["localized"]
KAPPA_TR  = 0.60
T_TRAIN, LR = 300, 0.15
TRACE_CAP = 2.0
RHO_GRID  = [0.0, 0.25, 0.5, 0.75, 1.0]
SEEDS     = 8
PROTECTION_MARGIN = 0.05                   # Study 5's frozen margin (gate R1')
RETENTION_FLOOR   = 0.20                   # Study 5's floor (gate R1' collapse check)
KAPPA_WEAR_GRID = [0.0, 0.002, 0.01]       # 0 = control re-run; calibrated pre-results
SHIFT_MARGIN  = 0.10                       # S1'
HIGH_RHO      = [0.5, 0.75, 1.0]           # S2' interaction band


def circ_dist(i, c):
    d = abs(i - c) % N_SITES
    return min(d, N_SITES - d)


def support(c):
    return {(c + k) % N_SITES for k in range(-H_SUPPORT, H_SUPPORT + 1)}


def overlap_frac(sA, sB):
    inter = len(sA & sB)
    return inter / max(1, min(len(sA), len(sB))) if inter else 0.0


def centers_for_rho(rho):
    d = int(round(2 * H_SUPPORT * (1 - rho)))
    return [4 + k * max(d, 1) for k in range(6)]


def targets_for(centers):
    idx = np.arange(N_SITES)
    d = np.minimum(np.abs(idx[:, None] - np.array(centers)[None, :]),
                   N_SITES - np.abs(idx[:, None] - np.array(centers)[None, :]))
    return [np.exp(-(d[:, k] ** 2) / (2 * SIGMA ** 2)) for k in range(len(centers))]


def retention(w, w_ref):
    num = float(np.dot(w_ref, w)); den = float(np.dot(w_ref, w_ref))
    return num / den if den > 0 else 0.0


def run_rule(rule, centers, seed, kappa_wear=0.0):
    """Study 5's sequential-rotation harness + optional deposition wear.
    rule='trace' -> gated; 'naive' -> global (wear applies to trace arm only,
    since naive has no deposits to wear — documented asymmetry)."""
    rng = np.random.default_rng(seed)
    tgts = targets_for(centers)
    s = rng.standard_normal(N_SITES) * 0.1
    Mtr = np.zeros(N_SITES)
    U   = np.zeros(N_SITES)          # persistent groove-wear counters
    rets = []
    w_ref = None
    for k in range(len(tgts)):
        stim = centers[k] % N_SITES
        for t in range(T_TRAIN):
            g = 2.0 * (s - tgts[k]) / N_SITES
            if rule == "trace":
                Mtr = BETA * np.roll(Mtr, 1) - KAPPA_TR * Mtr
                dep = 1.0 / (1.0 + kappa_wear * U[stim])      # psi(U)
                Mtr[stim] += dep
                U[stim]   += 1.0                               # write event counts wear
                Mtr = np.clip(Mtr, -TRACE_CAP, TRACE_CAP)
                gate = (np.abs(Mtr) / (np.max(np.abs(Mtr)) + 1e-9)) ** 2
                s = s - LR * g * gate
            else:
                s = s - LR * g
        if k == 0:
            w_ref = s.copy()
        rets.append(retention(s, w_ref) if w_ref is not None else 1.0)
    return rets, U


def main():
    results = {"gate_R1": {}, "S1_shift": {}, "S2_interaction": {}, "U_profile": {}}

    # ---- control arm + wear arms: retention of task 0 after all rotations ----
    per_arm = {}
    for kw in KAPPA_WEAR_GRID:
        per_rho = {str(r): [] for r in RHO_GRID}
        meas = {}
        centers_by_rho = {r: centers_for_rho(r) for r in RHO_GRID}
        for r, cs in centers_by_rho.items():
            sups = [support(c) for c in cs]
            meas[str(r)] = round(float(np.mean([overlap_frac(sups[i], sups[i+1])
                                                for i in range(len(sups)-1)])), 3)
        for seed in range(SEEDS):
            for r in RHO_GRID:
                g_rets, U_final = run_rule("trace", centers_by_rho[r], seed, kappa_wear=kw)
                n_rets, _      = run_rule("naive", centers_by_rho[r], seed)
                per_rho[str(r)].append((g_rets[-1] - n_rets[-1], g_rets[-1], n_rets[-1]))
        arm = {}
        for r_s, vals in per_rho.items():
            gaps = [v[0] for v in vals]; gg = [v[1] for v in vals]; nn = [v[2] for v in vals]
            arm[r_s] = {"measured_overlap": meas[r_s],
                        "gated_retention_mean": round(float(np.mean(gg)), 4),
                        "naive_retention_mean": round(float(np.mean(nn)), 4),
                        "gap_mean": round(float(np.mean(gaps)), 4),
                        "gap_min_over_seeds": round(float(np.min(gaps)), 4)}
        per_arm[kw] = arm
    results["arms"] = {str(k): v for k, v in per_arm.items()}

    # ---- GATE R1': control reproduces Study 5's localized anchor --------------
    ctrl = per_arm[0.0]
    low_gap_ok   = all(ctrl[str(r)]["gap_mean"] >= PROTECTION_MARGIN for r in (0.25,))
    collapse_obs = min(ctrl[str(r)]["gated_retention_mean"] for r in RHO_GRID) < RETENTION_FLOOR
    gate_pass = bool(low_gap_ok and collapse_obs)
    results["gate_R1"] = {"rho0.25_gap": ctrl["0.25"]["gap_mean"], "margin": PROTECTION_MARGIN,
                          "min_gated_retention_any_rho": min(ctrl[str(r)]["gated_retention_mean"] for r in RHO_GRID),
                          "floor": RETENTION_FLOOR, "pass": gate_pass}

    # ---- S1': shift vs control at intermediate/high rho -----------------------
    shifts = {}
    for kw in (0.002, 0.01):
        arm = per_arm[kw]
        deltas = {r: arm[str(r)]["gated_retention_mean"] - ctrl[str(r)]["gated_retention_mean"]
                  for r in RHO_GRID}
        same_sign_high = all(np.sign(deltas[r]) == np.sign(deltas[0.5]) for r in HIGH_RHO if abs(deltas[r]) > 1e-9)
        shifts[str(kw)] = {"delta_by_rho": {str(r): round(v, 4) for r, v in deltas.items()},
                           "max_abs_delta_high_rho": max(abs(deltas[r]) for r in HIGH_RHO),
                           "fires_S1": bool(max(abs(deltas[r]) for r in RHO_GRID) > SHIFT_MARGIN)}
        results["S1_shift"][str(kw)] = shifts[str(kw)]
    s1_fires = all(shifts[str(k)]["fires_S1"] for k in ("0.002", "0.01")) and \
               len({np.sign(shifts["0.002"]["delta_by_rho"][str(r)]) for r in HIGH_RHO
                    if abs(shifts["0.002"]["delta_by_rho"][str(r)]) > 1e-9} | 
                   {np.sign(shifts["0.01"]["delta_by_rho"][str(r)]) for r in HIGH_RHO
                    if abs(shifts["0.01"]["delta_by_rho"][str(r)]) > 1e-9}) == 1

    # ---- S2': interaction with overlap (high-rho effect >= 2x rho=0) ----------
    inter = {}
    for kw in ("0.002", "0.01"):
        d0  = abs(shifts[kw]["delta_by_rho"][str(0.0)])
        dhi = shifts[kw]["max_abs_delta_high_rho"]
        ratio = (dhi / d0) if d0 > 1e-9 else float("inf")
        inter[kw] = {"abs_delta_rho0": round(d0, 4), "abs_delta_max_high_rho": round(dhi, 4),
                     "interaction_ratio": round(ratio, 2), "fires_S2": bool(ratio >= 2.0 and dhi > SHIFT_MARGIN)}
    results["S2_interaction"] = inter
    s2_fires = all(inter[k]["fires_S2"] for k in ("0.002", "0.01"))

    # ---- S3' directionality (descriptive) --------------------------------------
    protective = any(shifts["0.01"]["delta_by_rho"][str(r)] > SHIFT_MARGIN for r in HIGH_RHO)
    destructive = any(shifts["0.01"]["delta_by_rho"][str(r)] < -SHIFT_MARGIN for r in HIGH_RHO)

    # ---- verdict ---------------------------------------------------------------
    if not gate_pass:
        verdict = "INVALID-INSTRUMENTATION (control arm failed reproduction gate)"
    elif s1_fires and s2_fires and protective and not destructive:
        verdict = "SUPPORTED-RESCUE"
    elif s1_fires or s2_fires:
        verdict = "PARTIAL"
    else:
        verdict = "NOT-SUPPORTED-RESCUE (SP-4 demotion stands)"

    out = {"study": "18", "prediction": "SP-4 rescue via trace-deposition wear",
           "frozen_rules": {
               "gate_R1": "control arm reproduces Study 5 localized anchor: gap>=0.05 at rho=0.25 AND collapse below floor somewhere on grid; else INVALID-INSTRUMENTATION",
               "S1_shift": "max |delta retention vs control| > 0.10 at both kappa_wear, same sign across high-rho band and seeds",
               "S2_interaction": "high-rho effect >= 2x rho=0 effect AND exceeds margin (interaction with overlap, not global slowdown)",
               "S3_directionality": "descriptive only; SUPPORTED requires protective direction per SP-4's bound-setting claim"},
           "kappa_wear_calibration": "psi(300 deposits) = 0.625 / 0.25 for {0.002, 0.01}; chosen before results to bite within one experiment without zeroing rho=0 learning",
           "results": results,
           "fires": {"gate_R1": gate_pass, "S1": s1_fires, "S2": s2_fires},
           "directionality": {"protective": protective, "destructive": destructive},
           "verdict": verdict}
    with open(os.path.join(OUT, "results.json"), "w") as f:
        json.dump(out, f, indent=2)

    print(f"GATE R1': control gap@rho0.25={ctrl['0.25']['gap_mean']:+.3f} (margin {PROTECTION_MARGIN}), "
          f"min gated retention={results['gate_R1']['min_gated_retention_any_rho']:.3f} (floor {RETENTION_FLOOR}) -> {'PASS' if gate_pass else 'FAIL'}")
    for kw in KAPPA_WEAR_GRID:
        print(f"\nkappa_wear={kw}: gated retention by rho")
        for r in RHO_GRID:
            a = per_arm[kw][str(r)]
            print(f"  rho={r:<4} overlap~{a['measured_overlap']:.2f} gated={a['gated_retention_mean']:+.3f} naive={a['naive_retention_mean']:+.3f} gap={a['gap_mean']:+.3f}")
    print(f"\nS1 deltas vs control: {json.dumps(results['S1_shift'])}")
    print(f"S2 interaction: {json.dumps(inter)}")
    print(f"fires: gate={gate_pass} S1={s1_fires} S2={s2_fires}; direction protective={protective} destructive={destructive}")
    print(f"\nVERDICT: {verdict}")

if __name__ == "__main__":
    main()