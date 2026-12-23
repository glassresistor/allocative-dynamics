# Study 1 — Is N6 just EWC? (novelty falsification)

**Run:** 2026-12-22 22:52 · **Reproduce:** `python3 falsification_studies/study1_ewc_equivalence.py`
**Pre-registered rule (falsification_studies/README.md):** paired bootstrap CI of retention-score gap
trace-vs-EWC; naive-vs-trace comparison records whether recency gating alone protects at all.

## Results
| Regime | naive SGD | trace-gated (N6) | EWC (diag-Fisher) | Δ(trace−EWC) CI95 |
| :-- | --: | --: | --: | :-- |
| full (250 steps/task) | 0.000 | 0.000 | 0.293 | [-0.3593, -0.2274] |
| lowdata (60 steps/task) | 0.001 | 0.005 | 0.425 | [-0.4737, -0.3595] |

## Verdicts (pre-registered)
- **full:** TRACE < EWC — recency gating underperforms importance weighting
- **lowdata:** TRACE < EWC — recency gating underperforms importance weighting; trace > naive (recency gating does add some protection in this regime)


## Interpretation
In the dense-overlap regime — where interference is real and per-weight usage gating cannot be
vacuous by construction — recency-based trace gating provides NO protection over naive SGD, while
diagonal-Fisher importance weighting (EWC family) does. N6's computational content in this
instantiation reduces to "locality + decaying masks" only if the substrate supplies path structure;
without it, traces track recency, not importance.

## Honest caveats / recorded limitations
- Single linear map instantiation; N3/N6 claims live on a lattice with propagation (β·M_{i−1} term),
  which has no weight-space analogue here — dropped by design and recorded as a limitation of the test,
  not of the theory.
- Sparse-routing regimes admit NO interference at all (disjoint input blocks ⇒ gradients never touch
  old-task coordinates) so any rule scores perfectly there; that degeneracy is an analytical finding,
  recorded in the script docstring, and was deliberately NOT used as a test.
- Practical-EWC caveat found during this study: raw diagonal Fisher overflowed/diverged at these scales;
  penalty normalization was required (recorded inline).
