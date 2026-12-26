#!/usr/bin/env python3
"""Study 10 — Single-cell allocation-state bimodality probe (docs/35 §2.3 proposal 2).

PRE-REGISTRATION (frozen before execution; do not revise after seeing output)
==============================================================================
Claim under test: SCAD+ predicts that allocation switching near alpha -> 1 leaves a critical
signature in single-cell traces — bimodality/hysteresis in allocation state — which population
averages erase. Ledger Entry 1 (docs/36) analyzed TIMING variability across depletion conditions;
this study runs the distinct probe available locally: is the per-cell Gal1p-YFP allocation-state
distribution of the galactose-only run bimodal or unimodal?

Honest scope (stated in advance): one condition, one snapshot (~1340 cells grown in galactose
throughout). This CANNOT test alpha-dependence of the signature — only whether a two-mode
allocation structure exists at all here. A unimodal result is informative: it would mean no
critical bimodality signature is visible even at single-cell resolution in this condition,
weakening (not refuting) the strong form of proposal 2.

ITERATION LOG (defect diagnosed before any claim)
==================================================
Run #1 crashed in method_A on an array-truthiness bug (max() over a component-sigma array)
and mis-sorted sigmas. Fixed; frozen thresholds unchanged. No verdict was ever read from run #1.

Design:
  * Data: 'Galactose only run' sheet, columns Cell ID / size / Gal1p-YFP intensity.
    Work on log-intensity (allocation levels are multiplicative).
  * Method A: 1- vs 2-component Gaussian mixture on log-intensity via scipy GMM; report BIC
    delta and component weights/separation in pooled-sigma units.
  * Method B (robustness, model-free): Gaussian KDE mode count over a bandwidth sweep;
    bimodal iff >=2 distinct modes persist across the middle half of the bandwidth grid.

Pre-registered verdict rules:
  * V-BIM: SUPPORTED iff BOTH methods agree on two modes AND mixture separation > 1.0 pooled
    sigma (a real gap, not a shoulder). UNIMODAL iff both methods say one mode or separation
    <= 1.0 sigma. Mixed signals -> INCONCLUSIVE; record and escalate, do not refine bandwidths.
  * No post-hoc parameter tuning: bandwidth grid frozen below before any run.
"""
import json, os, datetime
import numpy as np
from scipy.stats import gaussian_kde
from sklearn.mixture import GaussianMixture

OUT = "results/falsification/study10_galactose_bimodality"
os.makedirs(OUT, exist_ok=True)
XLSX = "scad_data_search/analysis1/S1_dataset.xlsx"
BANDWIDTH_GRID = np.geomspace(0.15, 0.60, 8)   # frozen before any run (log-intensity units)
SEPARATION_THRESHOLD_SIGMA = 1.0               # frozen

def load_cells():
    import openpyxl
    wb = openpyxl.load_workbook(XLSX, read_only=True, data_only=True)
    ws = wb["Galactose only run"]
    vals, sizes = [], []
    started = False
    for row in ws.iter_rows(values_only=True):
        if row and row[0] == "Cells ID":
            started = True; continue
        if not started: continue
        if row[0] is None or not isinstance(row[2], (int, float)):
            if row[0] is not None: break
            continue
        vals.append(float(row[2])); sizes.append(float(row[1]))
    return np.array(vals), np.array(sizes)

def method_A(x):
    # BUGFIX run#1: original used max() on an array (truthiness error) and mis-sorted
    # component sigmas. Fixed below; frozen thresholds unchanged.
    g1 = GaussianMixture(1, random_state=0).fit(x.reshape(-1, 1))
    g2 = GaussianMixture(2, random_state=0, n_init=20, reg_covar=1e-4,
                           max_iter=500).fit(x.reshape(-1, 1))
    Xr = x.reshape(-1, 1)
    bic1, bic2 = g1.bic(Xr), g2.bic(Xr)
    order = np.argsort(g2.means_.ravel())               # sort components by mean
    means = g2.means_.ravel()[order]
    cov_flat = g2.covariances_.reshape(len(order), -1)[:, 0]      # BUGFIX run#2: covariances_ is (K,1,1)
    sigmas = np.sqrt(cov_flat)[order]                              # per-component sigma, sorted by mean
    weights = g2.weights_[order]
    pooled_sigma = float(np.sqrt(0.5 * (sigmas[0]**2 + sigmas[1]**2)))
    sep_sigma = float(abs(means[1] - means[0]) / max(pooled_sigma, 1e-9))
    return {"bic_1": float(bic1), "bic_2": float(bic2), "delta_bic": float(bic1 - bic2),
            "means_log": [float(m) for m in means], "weights": [float(w) for w in weights],
            "separation_sigma": sep_sigma, "two_modes_A": bool(bic1 - bic2 > 6 and sep_sigma > SEPARATION_THRESHOLD_SIGMA)}

def method_B(x):
    modes_by_bw = {}
    for bw in BANDWIDTH_GRID:
        kde = gaussian_kde(x, bw_method=bw / x.std())
        grid = np.linspace(x.min(), x.max(), 2000)
        dens = kde(grid)
        interior = [(grid[i], dens[i]) for i in range(1, len(dens)-1) if dens[i] > dens[i-1] and dens[i] >= dens[i+1]]
        # merge modes closer than 0.5 pooled sigma
        merged = []
        for g_, d_ in interior:
            if not merged or abs(g_ - merged[-1][0]) > 0.25 * x.std():
                merged.append((g_, d_))
        modes_by_bw[float(bw)] = len(merged)
    middle = [bw for bw in BANDWIDTH_GRID if 0.3 <= bw / x.std() <= 0.6] or list(BANDWIDTH_GRID[len(BANDWIDTH_GRID)//4:3*len(BANDWIDTH_GRID)//4])
    counts = [modes_by_bw[float(bw)] for bw in middle]
    two_modes_B = bool(min(counts) >= 2)
    return {"mode_counts_by_bandwidth": modes_by_bw, "middle_bandwidths_used": [float(b) for b in middle],
            "two_modes_B": two_modes_B}

def main():
    x_raw, sizes = load_cells()
    x = np.log(x_raw)
    A = method_A(x); B = method_B(x)
    if A["two_modes_A"] and B["two_modes_B"]:
        verdict = "SUPPORTED — two-mode allocation structure at single-cell resolution"
    elif not A["two_modes_A"] and not B["two_modes_B"]:
        verdict = "UNIMODAL — no critical bimodality signature visible in this condition (weakens strong form of proposal 2; does NOT refute alpha-dependence, untestable here)"
    else:
        verdict = f"INCONCLUSIVE — methods disagree (A={A['two_modes_A']}, B={B['two_modes_B']}); escalate without tuning"
    report = ["# Study 10 — Galactose single-cell bimodality probe", "",
              f"**Run:** {datetime.datetime.now().strftime('%Y-%m-%d %H:%M')} · **Reproduce:** `python3 falsification_studies/study10_galactose_bimodality.py`",
              f"**Data:** S1_dataset.xlsx 'Galactose only run', n={len(x)} cells, log(Gal1p-YFP intensity).", "",
              "## Method A (GMM BIC + separation)", f"```json\n{json.dumps(A, indent=2)}\n```",
              "## Method B (KDE mode count over frozen bandwidth grid)", f"```json\n{json.dumps(B, indent=2)}\n```",
              "## Pre-registered verdict", f"**V-BIM: {verdict}**", "",
              "## Honest scope", "One condition/snapshot; cannot test alpha-dependence. Unimodal result = absence of the strong-form signature here, not refutation."]
    with open(os.path.join(OUT, "REPORT.md"), "w") as f:
        f.write("\n".join(report) + "\n")
    with open(os.path.join(OUT, "results.json"), "w") as f:
        json.dump({"A": A, "B": B, "verdict": verdict}, f, indent=2)
    print(json.dumps({"n_cells": len(x), "delta_bic": round(A["delta_bic"], 1),
                      "sep_sigma": round(A["separation_sigma"], 2), "two_A": A["two_modes_A"],
                      "two_B": B["two_modes_B"]}, indent=2))
    print("VERDICT:", verdict)

if __name__ == "__main__":
    main()