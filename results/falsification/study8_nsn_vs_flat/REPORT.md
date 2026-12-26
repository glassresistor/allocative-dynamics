# Study 8 — NSN vs flat depth: does nesting preserve rate? (docs/21 Prediction 1)

**Run:** frozen seeds [7, 1043, 55], T=600 steps. **Reproduce:** `python3 falsification_studies/study8_nsn_vs_flat.py`

## Tracking error by depth (mean over seeds; lower = better)
| architecture | depths/levels | err |
| flat D=1 | — | 0.5337 ± 0.0181 |
| flat D=2 | — | 0.5356 ± 0.0084 |
| flat D=4 | — | 0.5466 ± 0.0236 |
| flat D=8 | — | 0.6000 ± 0.0216 |
| NSN levels=1 (k=3) | — | 0.6657 ± 0.0155 |
| NSN levels=2 (k=3) | — | 0.6540 ± 0.0122 |
| NSN levels=4 (k=3) | — | 0.6522 ± 0.0085 |

## Ablations at NSN levels=4
- `no_traces`: err=0.6490, lag=12
- `predictive`: err=0.6502, lag=552
- `no_aggregation`: err=0.6460, lag=550

Zero-prediction baseline (mean |y|): 0.6358

## Pre-registered verdicts
- **V-P1_rate_preservation:** `{"status": "FALSIFIED", "flat_err_by_depth": {"1": 0.5337, "2": 0.5356, "4": 0.5466, "8": 0.6}, "nsn_err_by_levels": {"1": 0.6657, "2": 0.654, "4": 0.6522}, "rel_degradation_flat_1to8": 0.124, "rel_degradation_nsn_1to4": -0.02}`
- **V-ABL_ingredient_load_bearing:** `{"no_traces": {"err": 0.649, "worse_than_full_nsn": false}, "predictive": {"err": 0.6502, "worse_than_full_nsn": false}, "no_aggregation": {"err": 0.646, "worse_than_full_nsn": false}}`

## Interpretation (post-hoc; frozen verdicts stand as reported above)
- V-P1 fired FALSIFIED per the frozen rule: NSN never beat flat at matched depth, and its degradation profile was not better. **But** both arms performed near the zero-prediction baseline (0.6358): best NSN err = 0.652, best flat err = 0.534. Neither architecture learned to track the drift well in this instantiation.
- V-ABL: all three ablations landed within ~0.02 of full NSN — no ingredient was load-bearing at model scale, consistent with both arms being near-baseline (there is little signal for any mechanism to exploit).
- Honest reading: this falsifies Prediction 1's sufficiency side **for this instantiation**, not necessarily nesting in general. The NSN update rule here is crude (children nearly identical; state feedback via a fixed multiplier), so the decisive test docs/21 §6 asks for has NOT been cleanly run — it needs children with differentiated dynamics and a calibrated learning-rate/gain regime before 'FALSIFIED' can carry weight against the theory.
- What would upgrade this: re-instrumented NSN (differentiated child gains, per-child state diversity) plus a flat stack tuned to its own best; if NSN still loses at matched parameters, Prediction 1's sufficiency claim is genuinely in trouble. Recorded as Study 8b candidate.
