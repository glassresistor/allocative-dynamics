# Study 25 — Reflection error on truncated hierarchies

**Run:** deterministic exact-rational sweep; fixed seed. **Reproduce:** `python3 falsification_studies/study25_reflection_error.py`.
Pre-registration frozen in the script docstring (docs/52 Program E). Semantics mirrored from `scad_forcing.lean` in exact Fractions (Study-20 pattern). Truncation pads unknown levels neutrally — recorded so truncation can only be over-optimistic about coherence, never under.

## Reflection-error curve

| k | epsilon(k) | flips | crossing triples | crossing flip rate | fragment agreement |
| --: | --: | --: | --: | --: | :--: |
| 0 | 0.6694 | 2410 | 3600 | 66.9% | 0.635 |
| 1 | 0.6100 | 2196 | 3400 | 64.6% | 0.635 |
| 2 | 0.5344 | 1924 | 3000 | 64.1% | 0.635 |
| 3 | 0.4328 | 1558 | 2400 | 64.9% | 0.635 |
| 4 | 0.2311 | 832 | 1800 | 46.2% | 0.635 |
| 5 | 0.2306 | 830 | 1200 | 69.2% | 0.585 |
| 6 | 0.0631 | 227 | 600 | 37.8% | 0.960 |
| 7 | 0.0383 | 138 | 200 | 69.0% | 0.960 |
| 8 | 0.0000 | 0 | 0 | — | 1.000 |

## Frozen verdict rules outcome

- V-S25a (epsilon non-increasing in k; exact zero at k=K): **True**
- V-S25b (every window ending inside known levels agrees exactly — provable property, empirical guard against implementation bugs): **True** (0 violations)

**Verdict: SUPPORTED**

## Sensitivity profile (descriptive)

Crossing-class flip rates in the table above show where truncation actually changes verdicts. The resolution-vs-depth tradeoff of corridor families is a design question for future requirement sets; no frozen threshold was set here deliberately — freezing one would repeat Study 24's tolerance mis-specification pattern.

## What this does NOT do

- Does not answer whether REAL nesting truncates coherently — that remains an open measurement question (WS-B anchors). This study supplies the invariant, its error-curve shape, and the provable in-window reflection property.
- Attaches no verdict weight to any biological claim; model-scale decidability infrastructure only.
