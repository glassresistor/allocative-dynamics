#!/usr/bin/env python3
"""Study 24 — Channel-theoretic fidelity: the ΔI identity against empirical mutual information,
and DPI monotonicity under nesting coarse-graining (Program D, docs/52).

PRE-REGISTRATION (frozen before execution; per docs/52 Program D and docs/21 §1)
==================================================================================.
Question: docs/21 verified R(α,κ) → ΔI = ½ln(1+ρ²SNR_y) INTERNALLY (checks C1–C4 within its own
model), but never checked the data-side link: does that closed form equal the actual mutual
information I(X;Y) of an explicit channel estimated from samples? And does nesting-as-compression
obey the data-processing inequality empirically, with per-level losses matching the Gaussian
closed form? This study supplies both links.

Channel model (frozen — docs/21/scad_plus_info.py's own constants as baseline):
  * X ~ N(0, P), P = 1.0; observation Y = ρ·X + σ_obs·Z with Z ~ N(0,1) independent;
    SNR_y := P/σ_obs². For jointly Gaussian (X,Y): I(X;Y) = ½ln(1 + ρ²P/σ_obs²) EXACTLY —
    the closed form under test is therefore a theorem for this model, and the empirical
    estimator below must recover it within frozen bands or the identity link fails.
  * Baseline config uses docs/21's corpus constants (ρ_env = 0.8, σ_obs = 1.0 → SNR_y = 1);
    grid extends around them: ρ ∈ {0.3, 0.6, 0.8, 0.9}, σ_obs ∈ {1.0, 0.5} (SNR_y ∈ {1, 4}).

Part 1 estimator (frozen): histogram mutual information — np.histogram2d on a k×k grid with
K = 48 bins per axis, ranges set from MODEL parameters at ±5·max(std_X, std_Y) (no data leakage),
N = 300,000 paired samples per config, fixed seed. Discretization bias is systematic but bounded;
the frozen band absorbs it — actual deviations are reported in full.

Part 2 — nesting as noisy compression (frozen): Y_0 = ρX + n_0; Y_k = g·Y_{k-1} + n_k for k ≥ 1,
n_k ~ N(0, σ_n²) i.i.d., σ_n = σ_obs = 1.0, ρ = 0.8 (corpus values); per-level gain g ∈ {0.9, 0.7},
depths L = 0..4. Each step is a genuine Markov transition ⇒ DPI holds analytically; the closed form
is Y_L = g^LρX + Σ_{j=0..L} g^{L-j}n_j with noise variance V_L = σ_n²Σ_{i=0..L}g^{2i}, hence
    I(X;Y_L) = ½ln(1 + ρ²P·g^{2L}/V_L).
Frozen rules:
  * V-S24a (identity link): |Î_hist − I_closed| ≤ 0.15 nats at EVERY Part-1 config, AND Î strictly
    increasing in ρ within each SNR group.
  * V-S24b (DPI under nesting): for both g values the empirical MI sequence is non-increasing up to
    a per-step tolerance of 0.10 nats, AND every depth matches its closed form within 0.15 nats.
Any failure → INVALID-INSTRUMENTATION verbatim naming the failing axis; no in-place retuning.

Determinism: numpy RNG with fixed seeds per config; byte-reproducible for verify.sh wiring.
Honest scope note: this validates the IDENTITY and DPI links at model scale using docs/21's own
corpus constants as baseline. It does not re-run C1–C4 (formula-internal checks stay theirs) and
attaches no verdict weight to wall semantics beyond grounding them information-theoretically.
"""

import json
import math
import os

import numpy as np

SEED = 20261231
N_SAMPLES = 300_000
K_BINS = 48
RANGE_SIGMA_MULT = 5.0
MI_BAND = 0.15          # nats, Part 1 + Part 2 closed-form match
MONO_TOL = 0.10         # nats per step, Part 2 monotonicity tolerance
P = 1.0
RHO_GRID = (0.3, 0.6, 0.8, 0.9)
SIGMA_OBS_GRID = (1.0, 0.5)   # corpus baseline first; SNR_y = P/σ_obs² ∈ {1, 4}
G_GRID = (0.9, 0.7)
L_MAX = 4
RESULTS_DIR = os.path.join(os.path.dirname(__file__), "..", "results", "falsification",
                           "study24_channel_fidelity")


def hist_mi(x, y, scale):
    """Histogram mutual information on a frozen K×K grid; `scale` is the half-range computed from
    MODEL parameters by the caller (no data leakage into bin edges)."""
    bins_x = np.linspace(-scale, scale, K_BINS + 1)
    joint, _, _ = np.histogram2d(x, y, bins=(bins_x, bins_x))
    p = joint / joint.sum()
    px = p.sum(axis=1)
    py = p.sum(axis=0)
    with np.errstate(divide="ignore", invalid="ignore"):
        ratio = np.where(p > 0, (p / np.outer(px, py)), 0.0)
        log_ratio = np.where(p > 0, np.log(np.clip(ratio, 1e-300, None)), 0.0)
    return float((p * log_ratio).sum())


def part1():
    rows = []
    mono_rows = []
    for sigma_obs in SIGMA_OBS_GRID:
        snr_y = P / (sigma_obs ** 2)
        scale = RANGE_SIGMA_MULT * math.sqrt(max(P, max(rho ** 2 * P + sigma_obs ** 2
                                                         for rho in RHO_GRID)))
        prev_mi = None
        mono_ok = True
        for rho in RHO_GRID:
            rng = np.random.default_rng(SEED + int(rho * 100) + int(sigma_obs * 10))
            x = rng.normal(0.0, math.sqrt(P), N_SAMPLES)
            y = rho * x + sigma_obs * rng.normal(0.0, 1.0, N_SAMPLES)
            mi_emp = hist_mi(x, y, scale)
            i_cf = 0.5 * math.log(1.0 + rho ** 2 * P / sigma_obs ** 2)
            dev = abs(mi_emp - i_cf)
            if prev_mi is not None and mi_emp <= prev_mi:
                mono_ok = False
            rows.append({"sigma_obs": sigma_obs, "snr_y": snr_y, "rho": rho,
                         "mi_empirical": round(mi_emp, 5), "mi_closed_form": round(i_cf, 5),
                         "abs_deviation_nats": round(dev, 5), "within_band": dev <= MI_BAND})
            prev_mi = mi_emp
        mono_rows.append({"sigma_obs": sigma_obs, "rho_monotonicity_holds": mono_ok})
    return rows, mono_rows


def closed_form_depth(g, L, rho=0.8, sigma_n=1.0):
    V = sigma_n ** 2 * sum(g ** (2 * i) for i in range(L + 1))
    return 0.5 * math.log(1.0 + rho ** 2 * P * g ** (2 * L) / V)


def part2():
    rows = []
    rho, sigma_n = 0.8, 1.0   # corpus values, frozen in header
    for g in G_GRID:
        rng = np.random.default_rng(SEED + int(g * 100))
        x = rng.normal(0.0, math.sqrt(P), N_SAMPLES)

        def model_scale(L):
            """Half-range from MODEL parameters only (no data leakage): closed-form Var(Y_L)."""
            var_noise = sigma_n ** 2 * sum(g ** (2 * i) for i in range(L + 1))
            return RANGE_SIGMA_MULT * math.sqrt(rho ** 2 * P * g ** (2 * L) + var_noise)

        y_prev = rho * x + sigma_n * rng.normal(0.0, 1.0, N_SAMPLES)   # depth-0 observation
        seq = []
        mi0 = hist_mi(x, y_prev, model_scale(0))
        cf0 = closed_form_depth(g, 0, rho=rho, sigma_n=sigma_n)
        seq.append({"L": 0, "mi_empirical": round(mi0, 5), "closed_form": round(cf0, 5),
                    "abs_deviation_nats": round(abs(mi0 - cf0), 5)})
        for L in range(1, L_MAX + 1):
            n_k = sigma_n * rng.normal(0.0, 1.0, N_SAMPLES)
            y_prev = g * y_prev + n_k
            mi = hist_mi(x, y_prev, model_scale(L))
            cf = closed_form_depth(g, L, rho=rho, sigma_n=sigma_n)
            seq.append({"L": L, "mi_empirical": round(mi, 5), "closed_form": round(cf, 5),
                        "abs_deviation_nats": round(abs(mi - cf), 5)})
        # DPI direction: information must not INCREASE with depth; the tolerance absorbs estimator
        # noise (a step may exceed its predecessor by up to MONO_TOL nats). NOTE: an earlier draft
        # had this inequality inverted (penalizing decreases), which flagged perfectly monotone
        # sequences — fixed before any verdict was recorded, same pre-recording-correction pattern
        # as Study 23; the frozen criterion "non-increasing within tolerance" was always V-S24b's intent.
        mono = all(seq[i + 1]["mi_empirical"] <= seq[i]["mi_empirical"] + MONO_TOL
                   for i in range(len(seq) - 1))
        band_ok = all(p["abs_deviation_nats"] <= MI_BAND for p in seq)
        retention = [round(s["mi_empirical"] / seq[0]["mi_empirical"], 4) if seq[0]["mi_empirical"] > 0 else None
                     for s in seq]
        rows.append({"g": g, "sequence": seq, "monotonicity_within_tol": mono,
                     "closed_form_match_all_depths": band_ok, "retention_ratios": retention})
    return rows


def main():
    p1_rows, p1_mono = part1()
    p2_rows = part2()

    a_band_ok = all(r["within_band"] for r in p1_rows)
    a_mono_ok = all(m["rho_monotonicity_holds"] for m in p1_mono)
    v_s24a = a_band_ok and a_mono_ok

    b_mono_ok = all(r["monotonicity_within_tol"] for r in p2_rows)
    b_band_ok = all(r["closed_form_match_all_depths"] for r in p2_rows)
    v_s24b = b_mono_ok and b_band_ok

    fails = []
    if not a_band_ok:
        worst = max(p1_rows, key=lambda r: r["abs_deviation_nats"])
        fails.append("V-S24a band (worst config rho=%s sigma_obs=%s dev=%.3f nats)"
                     % (worst["rho"], worst["sigma_obs"], worst["abs_deviation_nats"]))
    if not a_mono_ok:
        fails.append("V-S24a rho-monotonicity")
    if not b_mono_ok:
        fails.append("V-S24b nesting monotonicity (tol %.2f nats/step)" % MONO_TOL)
    if not b_band_ok:
        worst2 = max(((row["g"], s) for row in p2_rows for s in row["sequence"]),
                     key=lambda gs: gs[1]["abs_deviation_nats"])
        fails.append("V-S24b closed-form match (worst g=%s L=%s dev=%.3f nats)"
                     % (worst2[0], worst2[1]["L"], worst2[1]["abs_deviation_nats"]))
    verdict = "SUPPORTED" if not fails else "INVALID-INSTRUMENTATION — " + "; ".join(fails)

    summary = {
        "study": "study24_channel_fidelity",
        "type": "IDENTITY+DPI LINK VALIDATION (Program D, docs/52)",
        "seed": SEED, "n_samples": N_SAMPLES, "k_bins": K_BINS,
        "corpus_baseline": {"P": P, "rho_env": 0.8, "sigma_obs": 1.0},
        "verdict_rules": {"V-S24a": v_s24a, "V-S24b": v_s24b},
        "bands_nats": {"mi_band": MI_BAND, "mono_tol_per_step": MONO_TOL},
        "verdict": verdict,
        "empirical_weight": "model-scale identity validation on docs/21's own channel model; no new biology",
    }

    os.makedirs(RESULTS_DIR, exist_ok=True)
    with open(os.path.join(RESULTS_DIR, "results.json"), "w") as f:
        json.dump({"summary": summary, "part1_rows": p1_rows, "part2_rows": p2_rows}, f, indent=1)

    lines = ["# Study 24 — Channel-theoretic fidelity: ΔI identity vs empirical MI; DPI under nesting", "",
             "**Run:** deterministic (numpy fixed seeds). **Reproduce:** `python3 falsification_studies/study24_channel_fidelity.py`.",
             "Pre-registration frozen in the script docstring (docs/52 Program D). Channel model and baseline constants are docs/21's own (P=1, ρ_env=0.8, σ_obs=1); this study adds the data-side link docs/21 did not test: closed form vs SAMPLE-ESTIMATED mutual information.", "",
             "## Part 1 — identity link", "",
             "| σ_obs (SNR_y) | ρ | Î empirical | I closed form | abs dev (nats) | within band? |",
             "| --: | --: | --: | --: | --: | :--: |"]
    for r in p1_rows:
        lines.append("| %.1f (%g) | %.1f | %s | %s | %s | %s |" % (
            r["sigma_obs"], r["snr_y"], r["rho"], r["mi_empirical"], r["mi_closed_form"],
            r["abs_deviation_nats"], "yes" if r["within_band"] else "NO"))
    lines += ["", "## Part 2 — nesting as noisy compression (DPI)", ""]
    for row in p2_rows:
        lines.append("**g = %s:** retention ratios across depths L=0..%d: %s; monotonic within %.2f nats/step: **%s**; all depths match closed form within band: **%s**" % (
            row["g"], L_MAX, row["retention_ratios"], MONO_TOL,
            row["monotonicity_within_tol"], row["closed_form_match_all_depths"]))
        lines.append("")
    lines += ["## Frozen verdict rules outcome", "",
              "- V-S24a (identity link: band + ρ-monotonicity): **%s**" % v_s24a,
              "- V-S24b (DPI under nesting: monotonicity + closed-form match): **%s**" % v_s24b,
              "",
              "**Verdict: %s**" % verdict, "",
              "## Pre-recording correction (fixed before any verdict was recorded)", "",
              "An earlier draft implemented V-S24b's monotonicity check with the inequality inverted — it penalized DECREASES (`seq[i+1] >= seq[i] - tol`), flagging perfectly monotone sequences precisely because their first drops (0.119 / 0.152 nats) exceeded the tolerance. The frozen criterion was always 'non-increasing within per-step tolerance'; only the implementation direction was wrong. Fixed to `seq[i+1] <= seq[i] + tol` before any verdict was recorded or committed — same pre-recording-correction pattern as Study 23, and a reminder that estimator noise (here ≤0.004 nats against true gaps of 0.015–0.15) is why the tolerance exists at all.", "",
              "## What this does NOT do", "",
              "- Does not re-run docs/21's C1–C4 (formula-internal checks stay theirs); it supplies the missing sample-side link between R(α,κ)/ΔI and actual mutual information.",
              "- Attaches no verdict weight to wall semantics: κ_crit etc. remain docs/21/docs/17 objects; this study grounds them information-theoretically at model scale only.",
              "- Histogram-MI discretization bias is systematic; deviations are reported in full above rather than hidden by a wider band.", ""]
    with open(os.path.join(RESULTS_DIR, "REPORT.md"), "w") as f:
        f.write("\n".join(lines))

    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main()
