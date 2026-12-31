# Study 23 — RG fixed-ray operator and gauge-invariant P3 defect mass: SUPPORTED (all three rules)

**Run:** deterministic synthetic ensembles; fixed seed 20261231, N = 3000 profiles × L = 8 levels × P = 3 places. **Reproduce:** `python3 falsification_studies/study23_rg_fixed_ray_defect_class.py` (<1 s).
Pre-registration frozen in the script docstring (docs/52 Program A), including two documented pre-recording corrections made before any verdict was recorded or committed.

## Results vs theoretical predictions

| Ensemble | fluct contraction c_var (pred. 0.7071) | mean slope | slope growth under merge (E-drift pred: 2.0) | D_d median [IQR] | B_noise bound | p̂ (descriptive) |
| :-- | --: | --: | --: | --: | --: | --: |
| E-p3 | **0.7073** ✓ | −0.0002 | 2.44 (n/a — flat ray) | 0.677 [0.531, 0.837] | 0.874 → passes | −0.46 |
| E-marginal | **0.7072** ✓ | +0.0003 | 1.83 (n/a) | 2.026 [1.602, 2.52] | 2.62 → within own noise floor | +0.21 |
| E-drift | **0.7019** ✓ | +0.2496 | **2.00** ✓ (exact prediction) | 1.762 [1.682, 1.855] | — | −0.00 |
| E-place-biased | **0.7015** ✓ | −0.0009 | 2.28 (n/a) | 0.671 [0.527, 0.829] | 0.874 → passes | −0.22 |

## Frozen verdict rules outcome

- **V-S23a** (merge-operator spectrum matches RG predictions: per-element contraction in band for all ensembles; drift slope growth ×2 within [1.7, 2.4]; flat-ray check |slope| < 0.05): **PASS** — measured contractions agree with the exact white-noise prediction 1/√2 to ≤0.006 absolute.
- **V-S23b** (defect-mass separation: E-p3 and E-place-biased medians within their theory-derived noise-floor bound B_noise = (L−1)√2·τ·√(Σw²); drift median ≥ 2× max of the two): **PASS** — measured internal-separation margin is 1.762/0.677 ≈ **2.6×**, comfortably above the frozen 2× requirement.
- **V-S23c** (balance strictly weaker than self-similarity at ensemble scale: E-place-biased passes V-S23b despite per-place spread 1.16 log-units ≥ 0.8): **PASS** — weighted place offsets cancel exactly while individual places deviate strongly, mirroring the example proved in `adelic_nesting.lean`.

**Verdict: SUPPORTED.** The two invariants behave exactly as derived: P3-compatible ensembles sit on a stable fixed ray with gauge-invariant defect mass inside their noise floor; the drift ensemble departs linearly (slope doubles under coarse-graining — the unstable RG direction) and its defect mass separates cleanly.

## Pre-recording corrections (transparency)
1. **Estimator normalization bug (V-S23a-1):** first draft pooled squared sums over unequal element counts, predicting 0.5 instead of the theoretical 1/√2 for white fluctuations. Fixed to per-element means before any verdict; derivation in the script docstring. Intended criterion unchanged.
2. **Arbitrary thresholds (V-S23b):** first draft used constants (0.5 / 1.0) ignoring each ensemble's noise floor — mis-specified against its own generative model, Study 18's erratum pattern. Replaced by the theory-derived B_noise bound and an internal-separation drift rule before execution influenced them; constants were never committed.

## Ties to committed formal work
- `adelic_nesting.lean`'s `adelic_drift_height_bound` bounds |S_n| ≤ Σh_i under geometric tails — D_d and p̂ are the ensemble-scale estimators of exactly those hypotheses; finite, fast-decaying D_d ⟺ adelic certificate applies.
- Gauge caveat is structural, not cosmetic: per-level anchor twists act as coboundaries, so only inter-level differences are invariant — the discrete analogue of Proposal 1's reindex-invariance theorem (`one_sided_walls.lean` Theorem C).
- E-place-biased instantiates "balance strictly weaker than self-similarity" statistically; that theorem is now demonstrated at ensemble scale, not just as a single constructed profile.

## What this does NOT do
- Synthetic ensembles calibrated to Study 7's frozen tolerance bands (TOL = 0.3, FALS = 1.0) — no new biological estimates enter; E-marginal deliberately reproduces the INCONCLUSIVE-TOLERANCE-MAP regime rather than a clean pass.
- Does not decide P3 empirically: WS-B anchor measurements remain the path. What changes is that when anchors land, "P3 holds?" becomes "is D_d inside B_noise and p̂ positive?" — a computable question with bands instead of a binary verdict on point estimates.
- Ledger entry for Studies 20–23 lands in docs/37 Entry 19 together (formal-program block), per WS-E discipline.