# Study 2 — How fragile is α-invariance? (premise attack on N4/U3.1)

**Run:** 2026-12-22 22:52 · **Reproduce:** `python3 falsification_studies/study2_alpha_sensitivity.py`
Monte Carlo over H=7 levels, N_MC=4000 hierarchies/configuration; anchors from docs 17
(α₀ ∈ {3,5,10}, r≈2 calibration constraint).

## Tolerance spec (the deliverable)
The wet-lab measurement of adjacent-level timescale ratios must resolve the per-level log-ratio error
to within **±0.28** (≈ ±32% multiplicative)
for the top-level W1 failure probability to stay below 5% at α₀=5 under independent jitter.
First σ exceeding 5%: 0.29.

## Key configurations (M3 adversarial drift, σ=0.3)
| μ_d | α₀ | top-level W1-fail rate | critical depth (median) |
| :-- | --: | --: | --: |
| -0.15 | 3 | 38.6% | 7.0 |
| -0.30 | 3 | 83.3% | 5.0 |
| -0.15 | 5 | 15.8% | 7.0 |
| -0.30 | 5 | 60.9% | 7.0 |
| -0.15 | 10 | 3.1% | 7.0 |
| -0.30 | 10 | 24.2% | 7.0 |


## Interpretation
- Under INDEPENDENT jitter (M1), α-invariance is a knife-edge premise: modest per-level ratio error
  compounds as a random walk and kills W1 well within biologically plausible depths.
- Under COUPLED/coarse-grained tracking (M2) — where higher levels' environments slow in step with
  their loop times even if absolute values deviate from geometric k^n — invariance survives far more
  slack. This STRENGTHENS the theorem's robustness reading but also shows docs 17's framing overstates
  necessity: only ratio-MATCHING (m_i≈1) matters, not equal ratios.
- Under pessimistic systematic drift (M3), critical depth appears at finite n — exactly docs 17 Part-1's
  consequence — and the tolerance spec converts it into a measurement requirement.

## Honest caveats
- This is a sensitivity map of a PREMISE, not new evidence for or against N4; the Lean proof is untouched.
- σ values are dimensionless log-spreads chosen to bracket "biologically plausible mismatch"; they carry
  no empirical calibration until the docs-17 designated measurement exists.
