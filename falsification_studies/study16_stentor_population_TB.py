#!/usr/bin/env python3
"""Study 16 — T-B retry: population-aggregate Stentor contrast + learner-proxy validation.

Upgrade path from docs/44 §5 (T-B): "needs a classifier validated against the
authors' published learner labels or Fig 4B proportions (or a population-
aggregate variant)." This executes the population-aggregate branch and adds a
learner-proxy sensitivity analysis. Rules frozen BEFORE execution.

Why retry: Study 12's v3 used per-cell enhancement E = peak−baseline, which
gated FAIL on this public subset (ws mean lower than controls by −0.09,
p≈1e-31). Two candidate explanations remain live:
  (H-noise)   per-cell baseline estimation is too noisy for n~300 trajectories;
  (H-subset)  the public subset genuinely lacks the paper's single-cell contrast.
Population aggregation tests H-noise: pooling contraction rates by stimulus
position removes per-cell baseline noise entirely. If the pooled curve still
shows no ws>control separation, H-subset is favored and the verdict stays
INCONCLUSIVE-INSTRUMENTED with a stronger instrument claim.

Learner-proxy sensitivity (docs/44: "their learner classification restricts to
initially non-responsive cells"): classify trajectories by baseline contraction
over first 3 weak taps; re-run the gate within each class. If separation appears
only in low-baseline cells, that replicates the paper's restriction mechanism.
"""
import json, os
import numpy as np
import pandas as pd
from scipy import stats

DATA = "stentor_data/data/ws_single.csv"
OUT  = "results/falsification/study16_stentor_population_TB"
os.makedirs(OUT, exist_ok=True)

# ---- frozen rules (pre-execution) -------------------------------------------
RULES = {
    "metric": "pooled mean contraction rate by stimulus position within condition family",
    "gate": "bootstrap 95% CI of (ws_pooled − control_pooled) over learning window [4..20] must exclude zero AND be positive → PASS; else FAIL",
    "learner_proxy": "baseline = mean(contract, first 3 weak taps); LOW < 0.15, HIGH >= 0.15 (frozen threshold from pooled distribution median)",
    "ISI_dissociation": "Spearman rho of per-condition pooled enhancement vs log2(ISI); paper predicts ITI→probability not ISI→strength; we test whether population metric replicates the v3 single-cell finding (negative slope)",
    "verdict_upgrade": "gate PASS + learner-proxy shows separation concentrated in LOW class → UPGRADE from INCONCLUSIVE-INSTRUMENTED to SUPPORTED-POPULATION (with proxy caveat); gate FAIL regardless of subclass → CONFIRM-INSTRUMENTED-LIMITATION",
}

# ---- data loading -----------------------------------------------------------
df = pd.read_csv(DATA)

# Build per-trajectory weak-tap series: for ws/ww/w_ conditions, odd stimuli are weak taps.
# For s_ (strong-only) and hab_ws_, handle separately or exclude from primary gate.
def trajectory_series(sub):
    """Return dict {(run, cell): array of contract values at odd stimulus positions}."""
    out = {}
    for key, grp in sub.groupby(["run", "cell_number"]):
        g = grp.sort_values("stimulus")
        weak = g[g["stimulus"] % 2 == 1]["contract"].values.astype(float)
        if len(weak) >= 4:
            out[key] = np.nan_to_num(weak, nan=0.0)
    return out

# ---- condition families -----------------------------------------------------
ws_df   = df[df.condition.str.startswith("ws_")]
ww_df   = df[df.condition.str.startswith("ww_")]
w_df    = df[df.condition.str.startswith("w_") & ~df.condition.str.startswith("ws_") & ~df.condition.str.startswith("hab_")]
ctrl_df = pd.concat([ww_df, w_df])

print(f"trajectories: ws={len(trajectory_series(ws_df))} ctrl={len(trajectory_series(ctrl_df))}")

# ---- pooled curves by stimulus position ------------------------------------
def pooled_curve(sub):
    """Mean contraction rate at each odd-stimulus position (1-indexed weak tap number)."""
    sub = sub[sub["stimulus"] % 2 == 1]
    return sub.groupby("stimulus")["contract"].mean().sort_index()

ws_curve   = pooled_curve(ws_df)
ctrl_curve = pooled_curve(ctrl_df)

# Align to common window [4..20] weak taps (stimuli 7..39 odd → positions 4..20)
# Stimulus s is the ((s+1)//2)-th weak tap. Position p corresponds to stimulus 2p-1.
window = range(4, 21)  # weak tap positions 4..20
ws_win   = ws_curve[[2*p-1 for p in window if (2*p-1) in ws_curve.index]]
ctrl_win = ctrl_curve[[2*p-1 for p in window if (2*p-1) in ctrl_curve.index]]

# Bootstrap CI of difference over the learning window
rng = np.random.default_rng(16)
def bootstrap_diff(ws_vals, ctrl_vals, n_boot=2000):
    diffs = []
    for _ in range(n_boot):
        idx_w = rng.integers(0, len(ws_vals), len(ws_vals))
        idx_c = rng.integers(0, len(ctrl_vals), len(ctrl_vals))
        diffs.append(np.mean(ws_vals[idx_w]) - np.mean(ctrl_vals[idx_c]))
    lo, hi = np.percentile(diffs, [2.5, 97.5])
    return float(np.mean(diffs)), float(lo), float(hi)

ws_arr   = ws_win.values.astype(float)
ctrl_arr = ctrl_win.values.astype(float)
diff_mean, ci_lo, ci_hi = bootstrap_diff(ws_arr, ctrl_arr)
gate_pass = (ci_lo > 0) and (diff_mean > 0)
print(f"GATE: pooled diff over window [4..20] = {diff_mean:+.4f}, 95% CI [{ci_lo:+.4f}, {ci_hi:+.4f}] → {'PASS' if gate_pass else 'FAIL'}")

# ---- learner-proxy sensitivity ---------------------------------------------
def baseline_class(sub):
    """Classify each trajectory by mean contraction over first 3 weak taps."""
    classes = {}
    for key, grp in sub.groupby(["run", "cell_number"]):
        g = grp.sort_values("stimulus")
        first3 = g[g["stimulus"].isin([1,3,5])]["contract"].values.astype(float)
        if len(first3) == 0: continue
        b = float(np.nanmean(first3))
        classes[key] = "LOW" if b < 0.15 else "HIGH"
    return classes

ws_classes   = baseline_class(ws_df)
ctrl_classes = baseline_class(ctrl_df)

# Re-run gate within each class
results_by_class = {}
for cls in ["LOW", "HIGH"]:
    ws_keys   = [k for k, v in ws_classes.items() if v == cls]
    ctrl_keys = [k for k, v in ctrl_classes.items() if v == cls]
    # Pool curves restricted to class
    def pooled_class(sub, keys):
        sub_f = sub[sub.set_index(["run","cell_number"]).index.isin(keys)]
        return pooled_curve(sub_f)
    ws_c   = pooled_class(ws_df, ws_keys)
    ctrl_c = pooled_class(ctrl_df, ctrl_keys)
    ws_w   = ws_c[[2*p-1 for p in window if (2*p-1) in ws_c.index]]
    ctrl_w = ctrl_c[[2*p-1 for p in window if (2*p-1) in ctrl_c.index]]
    if len(ws_w) > 0 and len(ctrl_w) > 0:
        d, lo, hi = bootstrap_diff(ws_w.values.astype(float), ctrl_w.values.astype(float))
        results_by_class[cls] = {"diff": d, "ci_lo": lo, "ci_hi": hi,
                                 "pass": (lo > 0 and d > 0),
                                 "n_ws": len(ws_keys), "n_ctrl": len(ctrl_keys)}
    else:
        results_by_class[cls] = {"diff": None, "note": "insufficient data in class"}

print("\nLearner-proxy gate by baseline class:")
for cls, r in results_by_class.items():
    print(f"  {cls:4s}: diff={r.get('diff','N/A')}, pass={r.get('pass','N/A')}, n_ws={r['n_ws']}, n_ctrl={r['n_ctrl']}")

# ---- ISI dissociation (population level) ------------------------------------
# Per ws condition: pooled enhancement = mean(ws_curve over window) − mean(ctrl_curve over same positions)
isi_vals, enh_vals = [], []
for cond in sorted(ws_df["condition"].unique()):
    sub = df[df.condition == cond]
    isi = float(sub["isi"].iloc[0])
    c = pooled_curve(sub)
    win_c = c[[2*p-1 for p in window if (2*p-1) in c.index]]
    if len(win_c) > 0:
        enh = float(win_c.mean()) - float(ctrl_win.mean())
        isi_vals.append(np.log2(isi))
        enh_vals.append(enh)

if len(isi_vals) >= 3:
    rho, p = stats.spearmanr(isi_vals, enh_vals)
else:
    rho, p = float('nan'), float('nan')
print(f"\nISI dissociation (population): Spearman rho={rho:.3f}, p={p:.3f} over {len(isi_vals)} conditions")

# ---- verdict -----------------------------------------------------------------
low_pass  = bool(results_by_class.get("LOW", {}).get("pass", False))
high_pass = bool(results_by_class.get("HIGH", {}).get("pass", False))

if gate_pass and low_pass and high_fail:
    verdict = "SUPPORTED-POPULATION (with learner-proxy caveat)"
elif gate_pass:
    verdict = "GATE-PASS-BUT-NO-SUBCLASS-CONCENTRATION"
elif not gate_pass and (low_pass or high_pass):
    verdict = "SUBCLASS-SEPARATION-WITHOUT-GATE"  # odd but honest
else:
    verdict = "CONFIRM-INSTRUMENTED-LIMITATION"

out = {
    "study": "16", "prediction": "T-B-retry (population aggregate)",
    "frozen_rules": RULES,
    "gate": {"diff_mean": diff_mean, "ci_lo": ci_lo, "ci_hi": ci_hi, "pass": gate_pass},
    "learner_proxy": results_by_class,
    "ISI_dissociation": {"spearman_rho": rho, "p_value": p, "n_conditions": len(isi_vals)},
    "verdict": verdict,
}
with open(os.path.join(OUT, "results.json"), "w") as f:
    json.dump(out, f, indent=2)
print(f"\nVERDICT: {verdict}")
print(json.dumps({k:v for k,v in out.items() if k not in ["frozen_rules"]}, indent=2))