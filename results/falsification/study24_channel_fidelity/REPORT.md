# Study 24 — Channel-theoretic fidelity: ΔI identity vs empirical MI; DPI under nesting

**Run:** deterministic (numpy fixed seeds). **Reproduce:** `python3 falsification_studies/study24_channel_fidelity.py`.
Pre-registration frozen in the script docstring (docs/52 Program D). Channel model and baseline constants are docs/21's own (P=1, ρ_env=0.8, σ_obs=1); this study adds the data-side link docs/21 did not test: closed form vs SAMPLE-ESTIMATED mutual information.

## Part 1 — identity link

| σ_obs (SNR_y) | ρ | Î empirical | I closed form | abs dev (nats) | within band? |
| --: | --: | --: | --: | --: | :--: |
| 1.0 (1) | 0.3 | 0.04358 | 0.04309 | 0.00049 | yes |
| 1.0 (1) | 0.6 | 0.15327 | 0.15374 | 0.00047 | yes |
| 1.0 (1) | 0.8 | 0.24258 | 0.24735 | 0.00476 | yes |
| 1.0 (1) | 0.9 | 0.29518 | 0.29666 | 0.00149 | yes |
| 0.5 (4) | 0.3 | 0.15206 | 0.15374 | 0.00169 | yes |
| 0.5 (4) | 0.6 | 0.43977 | 0.446 | 0.00622 | yes |
| 0.5 (4) | 0.8 | 0.6248 | 0.63488 | 0.01008 | yes |
| 0.5 (4) | 0.9 | 0.71354 | 0.72228 | 0.00874 | yes |

## Part 2 — nesting as noisy compression (DPI)

**g = 0.9:** retention ratios across depths L=0..4: [1.0, 0.5086, 0.3202, 0.2205, 0.1588]; monotonic within 0.10 nats/step: **True**; all depths match closed form within band: **True**

**g = 0.7:** retention ratios across depths L=0..4: [1.0, 0.387, 0.1795, 0.0886, 0.0457]; monotonic within 0.10 nats/step: **True**; all depths match closed form within band: **True**

## Frozen verdict rules outcome

- V-S24a (identity link: band + ρ-monotonicity): **True**
- V-S24b (DPI under nesting: monotonicity + closed-form match): **True**

**Verdict: SUPPORTED**

## Pre-recording correction (fixed before any verdict was recorded)

An earlier draft implemented V-S24b's monotonicity check with the inequality inverted — it penalized DECREASES (`seq[i+1] >= seq[i] - tol`), flagging perfectly monotone sequences precisely because their first drops (0.119 / 0.152 nats) exceeded the tolerance. The frozen criterion was always 'non-increasing within per-step tolerance'; only the implementation direction was wrong. Fixed to `seq[i+1] <= seq[i] + tol` before any verdict was recorded or committed — same pre-recording-correction pattern as Study 23, and a reminder that estimator noise (here ≤0.004 nats against true gaps of 0.015–0.15) is why the tolerance exists at all.

## What this does NOT do

- Does not re-run docs/21's C1–C4 (formula-internal checks stay theirs); it supplies the missing sample-side link between R(α,κ)/ΔI and actual mutual information.
- Attaches no verdict weight to wall semantics: κ_crit etc. remain docs/21/docs/17 objects; this study grounds them information-theoretically at model scale only.
- Histogram-MI discretization bias is systematic; deviations are reported in full above rather than hidden by a wider band.
