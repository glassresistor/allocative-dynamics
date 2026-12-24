# Study 4 — Does topology save N6? (native-substrate instantiation)

**Run:** 2026-12-22 23:40 · **Reproduce:** `python3 falsification_studies/study4_n6_topology.py`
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
Δ(naive−trace) = -0.0047, CI95 [-0.0049, -0.0044] → topology does NOT beat naive either — drop computational-novelty language for good

## Honest caveats
- Positive result rehabilitates N6 as a mechanism claim in native form; it does not prove wet biology.
- EWC normalization caveat carried from Study 1 (raw diagonal Fisher diverged at these scales).
- Gate exponent fixed at 2 for comparability with Study 1's instantiation; other exponents untested here.
