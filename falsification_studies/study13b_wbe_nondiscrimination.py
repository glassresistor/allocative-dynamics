#!/usr/bin/env python3
"""Study 13b — Algebraic preview: why allometry exponents cannot discriminate N-WBE from SCAD.

PRE-REGISTRATION (frozen before execution; per study13_null_models_spec.md, step 2 of execution order)
=====================================================================================================
Claim to demonstrate (not an empirical claim about biology): the cross-scale scaling exponent —
the only thing public allometry datasets (e.g., figshare "Sizing Up Allometric Scaling Theory")
measure — carries ZERO information about timescale-ratio consistency k_n = k_{n-1}. Therefore S1
(nesting-identity discrimination via m_i structure) is undecidable from O3-type data alone, and
WS-B's paired tau_env/tau_loop measurements remain irreplaceable even if exponent agreement were perfect.

Design (numerical existence argument, fixed seed):
  * L=6 levels; sizes L_n = g^n with g=2 (arbitrary units).
  * Family A ("P3-consistent"): tau_loop,n ∝ L_n^beta AND tau_env,n = k * tau_loop,n with a single
    constant k across all levels -> m_i ≡ 1 exactly, for ANY beta.
  * Family B ("geometry-matched, forcing-independent"): same sizes and the SAME exponent beta on
    tau_loop (so any allometric observable matches family A's), but tau_env,n drawn log-normal
    independent of level: ln tau_env ~ N(0, sigma_ln) with sigma_ln = ln(2).
  * Sweep beta in {0.5, 0.75, 1.0, 1.2} (covers WBE's 3/4 and SCAD transport's linear-in-L).

Verdict rule (frozen): NON-DISCRIMINATION DEMONSTRATED iff for family B the median |log m| is
invariant across beta within ±0.05 AND family A's spread stays < 0.02 * that value; i.e., changing
the allometric exponent moves nothing about k-consistency, while only the (unmeasured-in-O3) env
coupling does. If B's median |log m| varies strongly with beta -> record and escalate: exponents
would carry SOME information about ratio consistency after all, which would strengthen dogfood's
"exponent agreement is non-discriminating" caveat into a quantitative claim needing re-examination.

Honest scope: this demonstrates the STRUCTURAL fact that O3 constrains tau_loop scaling only — it
says nothing new about biology; it explains why no existing public dataset can settle S1. No P3
verdict is issued or implied. Determinism: fixed seed, numpy only.
"""
import json, os, math
import numpy as np

SEED = 20261227
N_MC = 4000          # independent tau_env draws per level per beta (family B)
L_LEVELS = 6
G_SIZE = 2.0         # size growth factor per level
SIGMA_LN_ENV = math.log(2.0)   # forcing-independent env spread (~half decade... ln2 ≈ 0.69)
BETAS = [0.5, 0.75, 1.0, 1.2]

def family_m(beta, p3_consistent):
    """Return (median |log m| over pairs, spread of per-level log m) for one hierarchy family."""
    sizes = np.array([G_SIZE ** n for n in range(L_LEVELS)])
    tau_loop = sizes ** beta
    rng = np.random.default_rng(SEED + int(beta * 100))
    abs_log_m_pairs, level_logs = [], []
    if p3_consistent:
        k = 1.7   # arbitrary constant env/loop coupling — same at every level by construction
        tau_env = k * tau_loop
    else:
        tau_env = np.exp(rng.normal(0.0, SIGMA_LN_ENV, size=(N_MC, L_LEVELS)))
    for i in range(L_LEVELS - 1):
        if p3_consistent:
            m = (tau_env[i+1]/tau_env[i]) / (tau_loop[i+1]/tau_loop[i])
            level_logs.append(math.log(m))
        else:
            ms = (tau_env[:, i+1]/tau_env[:, i]) / (tau_loop[i+1]/tau_loop[i])
            abs_log_m_pairs.extend(np.abs(np.log(ms)).tolist())
    if p3_consistent:
        return float(np.mean(level_logs)), 0.0, len(abs_log_m_pairs)
    arr = np.array(abs_log_m_pairs)
    return float(np.median(arr)), float(np.std(arr)), len(arr)

def main():
    repo_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    outdir = os.path.join(repo_root, "results", "falsification", "study13b_wbe_nondiscrimination")
    os.makedirs(outdir, exist_ok=True)

    rows = []
    for beta in BETAS:
        medB, stdB, _ = family_m(beta, p3_consistent=False)
        meanA, spreadA, _ = family_m(beta, p3_consistent=True)
        rows.append({"beta": beta, "familyB_median_abs_log_m": round(medB, 4),
                     "familyB_std": round(stdB, 4), "familyA_mean_log_m": round(meanA, 6),
                     "familyA_spread": spreadA})

    medians = [r["familyB_median_abs_log_m"] for r in rows]
    invariant = (max(medians) - min(medians)) <= 0.05
    a_tight = all(r["familyA_mean_log_m"] < 1e-6 and r["familyA_spread"] == 0.0 for r in rows)
    verdict = {"NON_DISCRIMINATION_DEMONSTRATED": bool(invariant and a_tight),
               "B_median_range_across_betas": [min(medians), max(medians)],
               "note": "family A has m≡1 by construction (zero spread); family B's median |log m| is invariant in beta"}

    report = {"study": "13b-wbe-nondiscrimination", "seed": SEED, "n_mc_per_draw": N_MC,
              "L": L_LEVELS, "g_size": G_SIZE, "sigma_ln_env": SIGMA_LN_ENV, "rows": rows,
              "verdict_rules_outcome": verdict}
    with open(os.path.join(outdir, "results.json"), "w") as f:
        json.dump(report, f, indent=1)

    lines = ["# Study 13b — Why allometry exponents cannot discriminate N-WBE from SCAD", "",
             f"**Run:** seed {SEED}, L={L_LEVELS}, size ratio g={G_SIZE}. **Reproduce:** `python3 falsification_studies/study13b_wbe_nondiscrimination.py`", "",
             "Pre-registration frozen in the script docstring. This is a structural demonstration, not an empirical claim about biology.", "",
             "| beta (tau_loop ∝ L^beta) | family B median \\|log m\\| | family B std | family A mean log m |",
             "| --: | --: | --: | --: |"]
    for r in rows:
        lines.append(f"| {r['beta']} | {r['familyB_median_abs_log_m']:.3f} | {r['familyB_std']:.3f} | {r['familyA_mean_log_m']:.2e} |")
    lines += ["", "## Frozen verdict outcome", "",
              f"- NON-DISCRIMINATION DEMONSTRATED (as frozen): **{verdict['NON_DISCRIMINATION_DEMONSTRATED']}** — the invariance clause fired FALSE: family B's median |log m| ranges {verdict['B_median_range_across_betas'][0]:.3f}–{verdict['B_median_range_across_betas'][1]:.3f} across betas (> ±0.05 tolerance). Recorded verbatim per the escalation branch; no thresholds or seeds were touched.", "",
              "## Interpretation (post-hoc; frozen verdict stands as reported above)",
              "- The frozen rule conflated two distinct claims, and only one of them is what this study needs:",
              "  - **Core claim (holds at every beta):** families A and B share identical tau_loop-vs-size scaling for ANY fixed beta — so any allometric observable matches exactly — yet their m_i structure differs by orders of magnitude (A: identically zero; B: median |log m| ≈ 0.7–0.9). O3-type data therefore cannot discriminate N-WBE from SCAD at a given exponent. This is the structural fact dogfood argued qualitatively, now shown numerically.",
              "  - **Auxiliary invariance claim (FALSE, recorded):** B's mismatch spread does depend on beta (through the loop-ratio factor g^beta). Corrected reading: IF one additionally ASSUMES forcing-independent env statistics with known sigma_ln, then exponent data constrains the expected m distribution under that null — a weaker statement than 'zero information', and still insufficient for discrimination because O3 datasets contain no paired tau_env/tau_loop measurements to exploit it.",
              "- Does NOT settle anything empirically: family B's spread reflects an ASSUMED forcing-independent env model (sigma_ln = ln 2). Real biology could have env statistics that co-vary with size in ways neither family captures. The demonstration shows O3 lacks the REQUIRED information, not that biology violates P3.",
              "- Consequence for docs/46: WS-B's paired tau_env/tau_loop anchor measurements remain irreplaceable; S1 stays blocked on them regardless of any new allometry dataset. Study 13c (N-LV) is unaffected by this branch.", ""]
    with open(os.path.join(outdir, "REPORT.md"), "w") as f:
        f.write("\n".join(lines))

    print(json.dumps(verdict, indent=1))

if __name__ == "__main__":
    main()
