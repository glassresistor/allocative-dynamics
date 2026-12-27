# Study 13a — Drift-shape testbed (S2): plateau-and-cliff vs monotonic decay

**Run:** seeds [7, 1043, 55], L=6, T=800. **Reproduce:** `python3 falsification_studies/study13a_drift_shape.py`

Pre-registration frozen in the script docstring (study13_null_models_spec.md S2). Verdict rules read verbatim from that file.

## Per-delta results

| delta | valid? | gate beat/6 | best model | ΔAIC(best vs runner-up) | F(n) profile |
| --: | :--: | :--: | :--: | --: | :-- |
| 0.0 | yes | 5 | C | 0.03745936276726525 | [1.45, 1.85, 1.92, 2.39, 1.60, 1.24] |
| 0.025 | yes | 5 | P | 0.47869872551676806 | [1.45, 1.84, 1.90, 2.35, 1.55, 1.20] |
| 0.05 | yes | 5 | P | 1.0559465610076835 | [1.45, 1.84, 1.88, 2.31, 1.50, 1.16] |
| 0.1 | yes | 5 | P | 2.464998653357803 | [1.45, 1.83, 1.84, 2.23, 1.41, 1.11] |
| 0.2 | yes | 5 | P | 4.8824943669054335 | [1.45, 1.80, 1.76, 2.09, 1.29, 1.03] |
| 0.4 | yes | 4 | P | 6.581776851841738 | [1.45, 1.76, 1.62, 1.87, 1.15, 0.96] |

## Consistency check vs Study 8c (delta=0 must reproduce matched arm)

max|diff| over L=4 subset: 0.0; identical within 1e-9: True

## Frozen verdict rules outcome

- V-S2a (P-logistic wins majority of valid deltas>0, M never wins): **True**
- V-S2b (all fits within ΔAIC<2 — unobservable at this resolution): **False**
- V-S2c (M-exponential wins majority — N-IND favored): **False**
- winners per delta: {0.025: 'P', 0.05: 'P', 0.1: 'P', 0.2: 'P', 0.4: 'P'}


## Interpretation guardrails
- Gate-failed deltas are INVALID-INSTRUMENTATION per the frozen rule — excluded from aggregation, never re-tuned.

## Interpretation (post-hoc; frozen verdicts stand as reported above)
- V-S2a fired: P-logistic won best-AIC at all 5 valid deltas>0 and M-exponential never won. Margins GROW with drift (0.48 → 6.58), so discrimination is strongest where it matters most (moderate-to-large δ); margins are thin (<2 AIC) at the smallest drifts: [0.025, 0.05].
- docs/17 corroboration check: fitted knee D_crit vs delta Spearman = -0.8 ([(0.025, 4.555555555555555), (0.05, 4.555555555555555), (0.1, 4.111111111111111), (0.2, 3.8888888888888884), (0.4, 3.8888888888888884)]) — negative, i.e., deeper drift → shallower plateau, consistent with finite critical depth.
- Honest caveats: (1) F(n) profiles are gently declining knees, NOT collapses to zero — 'cliff' here means curvature change in log-quality, a shape discriminator at model scale, not a magnitude prediction for biology. (2) F(n) is non-monotonic even at delta=0 (level-3 peak), a testbed artifact of per-level OU/baseline dynamics; shape fits on 6 points are fragile and AIC margins should be read as ordinal evidence only. (3) This discriminates SHAPES, not the nesting identity's empirical premise — biological translation still requires WS-B anchor data regardless of this result.
