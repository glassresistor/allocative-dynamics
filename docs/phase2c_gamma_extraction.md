# Phase 2c — γ Extraction and the First Data Verdict on the Identity

**Date:** 2026-12-30 · **Status:** computed verdict, no-fit rule honored. Reproduce: `python3 formal/timescale_coupling/scripts/gamma_verdict.py` → console output saved to `formal/timescale_coupling/data/gamma_verdict_results.txt`.

## What changed since Phase 2b

γ (storage exponent) is no longer purely ASSUMED-PROVISIONAL for mammals:

| Quantity | Value | Flag | Source |
|---|---|---|---|
| γ (mammalian fat-mass allometry, M_f ∝ M^γ) | **1.195 ± 0.025** | LIT | Lindstedt & Boyce 1985 (most commonly accepted exponent); re-confirmed unchanged after adding marine mammals + recent terrestrial data spanning shrews→blue whales: Yeakel et al. 2026, *Am Nat* 208(5), seven datasets, 57 families, seven orders of magnitude |
| β (metabolic exponent) | [0.67, 0.9] range kept | LIT-RANGE + CAVEAT | Kolokotrones et al. 2010 (*Nature*): mass–metabolic-rate scaling has convex curvature — not a pure power law; treat as size-local effective exponent within taxon+size band |
| t (transport-timescale exponent) | [0.20, 0.30], central 0.25 | LIT-PROXY | WBE quarter-power family; heart-period M^−1/4 proxy (unchanged from Phase 2b) |

**Mechanistic origin matters and is recorded:** Yeakel et al.'s model shows superlinear fat scaling is an inevitable consequence of foraging in resource-limited environments — matching the empirical exponent requires a **37% daily energetic surplus above maintenance, independent of body size**. They read γ as an *ecological imprint of scarcity*, not purely metabolic design. If true, γ's operational meaning for τ_env at organism level is questionable (see R-A below).

## The verdict (computed, not asserted)

delta = |γ − β − t| against Study-2-derived thresholds δ_max(k) from Phase 2b R3:

| k | δ_max | central δ (=0.195) | MC P(pass), N=20k | median n_crit(α₀=5) |
|---|---|---|---|---|
| 2 | 0.135 | **FAIL** (δ/δ_max = 1.45) | 0.39 | ~4.8 levels |
| 5 | 0.058 | **FAIL** (3.4×) | 0.10 | ~2.1 levels |
| 10 | 0.041 | **FAIL** (4.8×) | 0.06 | ~1.5 levels |

Corner analysis: the *best admissible* combination (γ=1.17, β=0.90, t=0.30) gives δ=0.030 — passes everywhere; but that corner requires simultaneously extreme values of all three flagged quantities. The central case fails at every k.

**Small-size regime:** searches for invertebrate/yeast reserve allometry (glycogen/TAG/trehalose pools vs body/cell mass) found **no published mass-scaling regressions** — the literature is mechanistic, not allometric, at cellular scale. γ there is unmeasurable from existing data; new measurement needed.

## Two readings, both recorded per status discipline

- **R-A (identity untested under this operationalization):** τ_env = S/P measures *fasting endurance* — an internal buffer against starvation. "Environment renewal" for an organism plausibly means resource phenology/seasonality: external timescales not derivable from storage allometry. Yeakel's own scarcity mechanism supports reading γ as ecological imprint rather than physiological clock. ⇒ The identity needs direct τ_env measurement at matched levels — exactly Phase 1's bottleneck, now with a sharper target.
- **R-B (fallback fires if S/P *is* right):** for famine-prone taxa (hibernators), Timescale Coupling's diagonal fails for mammals and the pre-registered fallback activates: a theory of **nesting breakdown**, with δ_max as its quantitative failure criterion. Predicted signature: level-dependent α drift beyond Study-2 tolerance in taxa whose γ−β departs from t by > 0.13 (k=2), critical depths ~4–5 levels at α₀=5 — *before* organism-level nesting even completes.

## Honest bottom line

This is the first round where Timescale Coupling met real data and got a **negative** result under one operationalization — which is what the project was built for. The negative is not noise: δ/δ_max ≈ 1.5–4.8× across k, far outside uncertainty bands. What it does *not* establish: that co-scaling fails in general (R-A leaves τ_env ≠ S/P open), nor that nesting breaks down biologically (n_crit ~2–5 levels assumes the operationalization is right). The next discriminating move is therefore unchanged from Phase 1 but more targeted: **measure τ_env directly at matched hierarchy levels** — and when doing so, record whether it tracks internal-buffer depletion or external resource phenology. That single measurement decides between R-A and R-B.

## Next concrete moves (in order)

1. P-T2 first pass: single-cell switching statistics vs the dwell budget ρ_max ≈ 0.4–1.5 (small-scale test that doesn't need τ_env at matched levels).
2. Phase 3 design doc: cross-taxa δ comparison with pre-registered verdict rules, now including the R-A/R-B fork as an explicit branch point.
3. Keep γ extraction honest: if anyone proposes a measured γ−β for another clade, it must come from a mass-scaling regression within taxon+size band — not mechanistic physiology alone.