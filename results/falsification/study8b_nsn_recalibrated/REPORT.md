# Study 8b — NSN vs flat depth (recalibrated)

**Run:** frozen seeds [7, 1043, 55], T=600. **Reproduce:** `python3 falsification_studies/study8b_nsn_recalibrated.py`

Zero-prediction baseline: 0.6358
| arm | err mean ± std |
| :-- | --: |
| flat D=1 | 0.5527 ± 0.0243 |
| flat D=2 | 0.5503 ± 0.0112 |
| flat D=4 | 0.5660 ± 0.0446 |
| flat D=8 | 0.6278 ± 0.0182 |
| NSN levels=1 | 0.7272 ± 0.0578 |
| NSN levels=2 | 0.7153 ± 0.1018 |
| NSN levels=4 | 0.6988 ± 0.0511 |

## Ablations at levels=4
- `no_traces`: 0.6988
- `predictive`: 0.6988
- `no_aggregation`: 0.6604
- `identical_children`: 0.6922

## Verdict: **INVALID-INSTRUMENTATION**
```json
{
  "baseline": 0.6357817937546122,
  "best_nsn": 0.6987754219797964,
  "best_flat": 0.5503191641124815,
  "note": "an arm failed to beat baseline*0.8; architectural verdict withheld per frozen gate"
}
```
Gate rule and all verdict thresholds frozen in the script docstring before execution.
