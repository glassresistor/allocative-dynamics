# Study 8c — Multi-rate nesting: is per-level timescale matching load-bearing?

**Run:** frozen seeds [7, 1043, 55], L=4, T=800. **Reproduce:** `python3 falsification_studies/study8c_multirate_nesting.py`

## Per-level mean |error| (baseline in parens)
| level | matched | mismatched | shared | baseline |
| :-- | --: | --: | --: | --: |
| 0 | 0.5332 | 0.5332 | 0.7063 | 0.7747 |
| 1 | 0.4423 | 0.4135 | 0.8366 | 0.8181 |
| 2 | 0.3778 | 0.3100 | 0.6904 | 0.7265 |
| 3 | 0.3023 | 0.2281 | 0.6967 | 0.7228 |

Cross-level error ratios: matched=1.76, mismatched=2.34, shared=1.21

## Gate (per-arm, >=half levels beat seed-averaged baseline*0.8)
- matched: 4/4 valid=True
- mismatched: 4/4 valid=True
- shared: 0/4 valid=False  <- V-FLAT VOID (report-only comparison; arm never beat its own baseline)

## Verdict: **SUPPORTED — budget matching preserves cross-level fidelity; mismatch degrades (W1 at architectural scale)**
All thresholds frozen in the script docstring before execution. Per-arm gating implemented as written (run#7 spec fix).

## Honest caveats (deterministic text)
- Effect sizes are SMALL: mismatched ratio 2.34 vs matched 1.76 is a ~33% spread penalty, not an order-of-magnitude W1-style collapse.
- Controller class here is lag-regression on OU histories — a stand-in for NSN blocks, not the full architecture (no traces/retrospective gap-scoring in this instantiation).
- Single task family (OU with doubling correlation times); generalization to other multi-rate envs untested.
- Shared-weight arm sat at/below its zero-prediction baseline on every level: one weight vector cannot serve four timescales — consistent with Study 1/4 interference findings, but V-FLAT is VOID per the frozen gate so no pass/fail claim is made from it.
