# Study 4 — Does topology save N6? (native-substrate instantiation)

**Run:** 2026-12-23 20:18 · **Reproduce:** `python3 falsification_studies/study4_n6_topology.py`
Pre-registered verdict rules in the script docstring; retention metric and bootstrap identical to Study 1.

## Design fidelity note
Chain substrate with unit.py's own recursion parameters (β=0.95, κ=0.12, cap 2.0) and
digital_maps-style center stimulation — a controlled abstraction of the lattice, NOT a full NSN run.
Sparsity is structural: localized task envelopes mean old-task-only sites are cold under new-task
gradients while junction zones carry real conflict (the property dense weight space lacked).

## Results
| Rule | Mean retention |
| :-- | --: |
| naive SGD | 0.002 |
| trace-gated (N6 native) | 0.007 |
| EWC (diag-Fisher, normalized) | 0.417 |

Δ(trace−EWC) = -0.4095, CI95 [-0.4261, -0.3946] → **NARROWED AGAINST trace gating — diagonal-Fisher importance still dominates**
Δ(naive−trace) = -0.0047, CI95 [-0.0049, -0.0044] → statistically detectable but PRACTICALLY NEGLIGIBLE: trace beats naive by only +0.0047 (< 0.05 margin) — no meaningful protection from this gating form

## Mechanistic reading of the negative result
With β=0.95 and per-step stimulation, the propagated trace wave reaches nearly every site within a
task phase (decay length ~1/ln(1/(β−κ)) sites at 1-site/step propagation) → gate ≈ uniform across the
chain → Study 1's dense-regime vacuity is REPRODUCED in native form. Protection would require traces to
stay path-localized: faster decay (larger κ), sparser stimulation, or shorter task intervals than the
trace lifetime. `study4b_trace_lifetime_sweep.py` tests exactly this axis.

## Honest caveats
- Positive result rehabilitates N6 as a mechanism claim in native form; it does not prove wet biology.
  (This run is negative at unit.py's parameters — see sweep for the regime question.)
- EWC normalization caveat carried from Study 1 (raw diagonal Fisher diverged at these scales).
- Gate exponent fixed at 2 for comparability with Study 1's instantiation; other exponents untested here.
- No idle consolidation window between phases in this instantiation (traces decay continuously during
  training instead); noted as a deviation from N6's "no downtime" framing.
