#!/usr/bin/env python3
"""U6 sensitivity map (docs/28 §2 escalation path — permitted instead of post-hoc refinement).

Question: given uncertainty in t_sample and the decoherence rate gamma, WHERE does the
sampling-vs-computation discriminator actually decide? The published protocol fixes
gamma_1=5e10, gamma_2=5e11 s^-1, t_s=1ps, N=100 -> R(T2) = 6.07 (supports sampling).
This script maps R over a grid and reports:
  * the decisive window: gamma ranges where R >= 4 holds ROBUSTLY across t_sample in
    {0.5, 1, 2} ps (i.e., no wet-lab team gets burned by t_s uncertainty);
  * fraction of the plausible grid in each pre-registered decision band
    (R>=4 SUPPORTS / R<=2 FAVORS-COMPUTATION / else INDETERMINATE — bands frozen from docs/28 §2);
  * where the verdict FLIPS as a function of t_s — the fragility report.
Pure closed-form arithmetic; no stochastic elements. Deterministic.
"""
import json, os
import numpy as np

GAMMA_GRID = np.geomspace(1e9, 1e13, 60)          # s^-1, spans both thresholds with margin
TS_GRID_PS = [0.5, 1.0, 2.0]                       # t_sample uncertainty band (ps)
N_CHILDREN = 100                                   # published N (frozen source: unit_hierarchy_verification.py)
GAMMA_CRIT_COMP = 1e11                             # s^-1 (published constant)
BAND_SUPPORT, BAND_COMPUTE = 4.0, 2.0              # frozen from docs/28 §2 decision rule

def A_samp(gamma, ts_s):
    return np.exp(-gamma * ts_s) * np.sqrt(N_CHILDREN)

def A_comp(gamma):
    return np.where(gamma < GAMMA_CRIT_COMP, np.sqrt(N_CHILDREN), 1.0)

def main():
    outdir = os.path.dirname(os.path.abspath(__file__))
    rows = []
    for g in GAMMA_GRID:
        row = {"gamma": float(g)}
        R_by_ts = {}
        for ts_ps in TS_GRID_PS:
            ts_s = ts_ps * 1e-12
            R = float(A_samp(g, ts_s) / A_comp(np.array([g]))[0]) if np.isscalar(g) else None
            # careful: vectorized call above; do scalar explicitly
            R = float((np.exp(-g * ts_s) * np.sqrt(N_CHILDREN)) /
                      (np.sqrt(N_CHILDREN) if g < GAMMA_CRIT_COMP else 1.0))
            band = "SUPPORT" if R >= BAND_SUPPORT else ("COMPUTE" if R <= BAND_COMPUTE else "INDET")
            R_by_ts[f"t_s={ts_ps}ps"] = {"R": round(R, 3), "band": band}
        bands = [v["band"] for v in R_by_ts.values()]
        row["R_by_t_sample"] = R_by_ts
        row["robust_decisive"] = (bands == ["SUPPORT", "SUPPORT", "SUPPORT"])   # all three agree SUPPORT
        rows.append(row)

    robust_gammas = [r["gamma"] for r in rows if r["robust_decisive"]]
    any_support = [r["gamma"] for r in rows if any(v["band"] == "SUPPORT" for v in r["R_by_t_sample"].values())]
    flip_points = []
    prev = None
    for r in rows:
        sig = tuple(sorted((v["band"] for v in r["R_by_t_sample"].values())))
        if prev is not None and sig != prev:
            flip_points.append({"gamma": r["gamma"], "from": list(prev), "to": list(sig)})
        prev = sig
    frac = {b: sum(1 for r in rows for v in r["R_by_t_sample"].values() if v["band"] == b) /
            (len(rows) * len(TS_GRID_PS)) for b in ("SUPPORT", "INDET", "COMPUTE")}

    summary = {
        "published_protocol_R_T2": 6.065,
        "robust_support_window_gamma_s^-1": [min(robust_gammas), max(robust_gammas)] if robust_gammas else None,
        "robust_window_width_decades": (np.log10(max(robust_gammas)/min(robust_gammas)) if len(robust_gammas) > 1 else 0.0),
        "any_support_gamma_range_s^-1": [min(any_support), max(any_support)] if any_support else None,
        "band_fractions_over_grid": {k: round(v, 3) for k, v in frac.items()},
        "verdict_flip_points": flip_points[:6],
        "fragility_note": ("If robust_window is empty or narrow (<1 decade), the protocol as published "
                           "is t_s-fragile: wet-lab teams must pin t_sample before choosing gamma_2."),
    }
    with open(os.path.join(outdir, "u6_sensitivity.json"), "w") as f:
        json.dump({"summary": summary, "grid": rows}, f, indent=1)
    print(json.dumps(summary, indent=2))

if __name__ == "__main__":
    main()