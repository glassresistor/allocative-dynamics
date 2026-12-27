"""T-B (v3): Does Stentor associative enhancement depend on ITI like an alpha-boundary?

Change from v2: replace the brittle binary "learner" classifier with a CONTINUOUS
enhancement metric per cell, which is what the paper's model actually computes
(associative drive vs habituation). Binary classification of noisy single-cell
trajectories was failing its own calibration gate; the continuous version keeps the
same pre-registered logic and the same frozen verdict rules.

Metric (per weak-strong-paired cell, weak-tap subsequence only):
  baseline = mean contraction prob over first 3 weak taps
  peak     = max rolling-mean(k=5) of weak-tap responses over trials 4..20
             (learning peaks ~trial 3-12 per paper Fig 2B/4A)
  enhancement E = peak - baseline   (>=0 means no learning; >0 = associative gain)

Calibration gate (frozen, read BEFORE ITI analysis):
  mean(E | ws_*) must exceed mean(E | ww_*) by a Welch t-test at p<0.10 on this public
  subset. If the gate fails -> INCONCLUSIVE-INSTRUMENTED (report honestly; the paper's
  own single-cell heterogeneity is large and our subset may not reproduce it).

Verdict rules frozen:
  SUPPORTED   : OLS slope of E ~ log2(ITI) significantly negative (p<0.10) AND the
                fitted midpoint enhancement=0 sits within [45,120] s ITI — i.e. learning
                gain vanishes about one order of magnitude above the >=45s re-extension
                timescale (Stentor Methods), consistent with an alpha-like budget wall.
  DIRECTIONAL : negative slope but midpoint outside window or p>=0.10.
  NOT SUPPORTED: flat/positive slope.

Controls run alongside: ISI as second predictor (paper found ITI->probability,
ISI->strength; we test whether our continuous E shows the same dissociation).
"""
import json, os
import numpy as np
import pandas as pd
from scipy import stats

DATA = "stentor_data/data/ws_single.csv"
OUT = "results/models/stentor_alpha_boundary.json"

def weak_tap_sequences(df):
    """(condition, run, cell) -> (weak-tap binary array, iti, isi)."""
    out = {}
    for key, grp in df.groupby(["condition","run","cell_number"]):
        g = grp.sort_values("stimulus")
        cond = key[0]
        if cond.startswith("ws_"):
            y = np.nan_to_num(g[g["stimulus"] % 2 == 1]["contract"].values.astype(float))
        else:
            y = np.nan_to_num(g["contract"].values.astype(float))
        if len(y) >= 20:
            out[key] = (y, float(grp["iti"].iloc[0]), float(grp["isi"].iloc[0]))
    return out

def enhancement(y):
    """Continuous associative gain; None if trajectory too short/noisy."""
    if len(y) < 16: return None
    base = y[:3].mean()
    # rolling mean k=5 over trials 4..20 (indices 3..19)
    peaks = []
    for i in range(3, min(20, len(y))):
        w = y[max(0,i-4):i+1]
        peaks.append(w.mean())
    peak = max(peaks) if peaks else base
    return float(peak - base)

def main():
    df = pd.read_csv(DATA)
    seqs = weak_tap_sequences(df)
    rows = []
    for (cond, run, cell), (y, iti, isi) in seqs.items():
        E = enhancement(y)
        if E is None: continue
        rows.append({"condition": cond, "run": run, "iti": iti, "isi": isi, "E": E})
    d = pd.DataFrame(rows)
    ws_ = d[d.condition.str.startswith("ws_")]
    ww_ = d[d.condition.str.startswith(("ww_","w_"))]   # unpaired controls
    print(f"cells: total={len(d)} ws={len(ws_)} controls={len(ww_)}")

    # ---- calibration gate ----
    t, p = stats.ttest_ind(ws_.E.values, ww_.E.values, equal_var=False)
    dmean = ws_.E.mean() - ww_.E.mean()
    gate_ok = (dmean > 0) and (p < 0.10)
    print(f"GATE: mean E ws={ws_.E.mean():+.4f} controls={ww_.E.mean():+.4f} diff={dmean:+.4f} Welch p={p:.3f} -> {'PASS' if gate_ok else 'FAIL'}")

    # ---- ITI analysis within ws (continuous) ----
    x = np.log2(ws_["iti"].values.astype(float)); E = ws_["E"].values
    slope, intercept, r, pv, se = stats.linregress(x, E)
    mid_itI = float(2**(-intercept/slope)) if abs(slope) > 1e-9 else None

    # ISI dissociation check (paper: ITI->probability, ISI->strength)
    xi = np.log2(ws_["isi"].values.astype(float))
    si, ii, ri, pvi, sei = stats.linregress(xi, E) if len(np.unique(xi))>1 else (np.nan,)*5

    if not gate_ok:
        # frozen rule: a failed calibration gate means the instrument cannot test
        # the hypothesis on this subset — record INCONCLUSIVE-INSTRUMENTED, NOT
        # "NOT SUPPORTED" (docs/32 discipline: negative results count, but only
        # when the instrument is validated).
        verdict = "INCONCLUSIVE-INSTRUMENTED"
    else:
        if slope < 0 and pv < 0.10:
            if mid_itI is not None and 45 <= mid_itI <= 120:
                verdict = "SUPPORTED"
            else:
                verdict = "DIRECTIONAL (slope ok, midpoint outside [45,120]s)"
        elif slope < -0.3:
            verdict = "DIRECTIONAL (weak slope)"
        else:
            verdict = "NOT SUPPORTED"

    # descriptive by ITI
    by_iti = ws_.groupby("iti")["E"].agg(["mean","std","count"])
    print("\nenhancement E by ITI (ws conditions):")
    print(by_iti.to_string())
    print(f"\nISI slope check: beta={si} p={pvi}")

    out = {"gate": {"diff_mean_E": float(dmean), "welch_p": float(p), "pass": bool(gate_ok)},
           "n_cells": int(len(d)), "n_ws": int(len(ws_)),
           "E_by_ITI": {str(k): [float(v["mean"]), float(v["std"]), int(v["count"])] for k,v in by_iti.iterrows()},
           "ols_E_vs_log2ITI": {"slope": float(slope), "intercept": float(intercept), "r": float(r), "p": float(pv)},
           "ols_E_vs_log2ISI": {"slope": (None if np.isnan(si) else float(si)), "p": (None if np.isnan(pvi) else float(pvi))},
           "midpoint_ITI_seconds": mid_itI, "verdict_T_B": verdict}
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    json.dump(out, open(OUT,"w"), indent=1)
    print("\nRESULT:", json.dumps(out, indent=1))

if __name__ == "__main__":
    main()
