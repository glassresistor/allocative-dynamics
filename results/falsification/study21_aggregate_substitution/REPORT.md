# Study 21 — Aggregate-substitution map for Study 7's measurement asks

**Run:** deterministic (fixed seed; stdlib only). **Reproduce:** `python3 falsification_studies/study21_aggregate_substitution.py`

Origin: docs/46 WS-B + Theorem B of `one_sided_walls.lean`. Re-expresses each ASSUMED-anchor ask from Study 7b's frozen Q2 table as a SUFFICIENT condition on an organism-level aggregate measurement — no equivalence claims, no new biological estimates.

## The substitution rule

Theorem B: `sum_v w_v*c_v <= B` with all `w_v >= w_min > 0` implies every unit is capped at `c_v <= B/w_min`. Setting the per-unit cap equal to Study 7's frozen tolerance R = 0.3 (|log m| < ~2x) gives the aggregate requirement `sum w*c <= 0.3*w_min`; under equal weights over n units this reads `B <= 0.3/n`.

## Re-expressed asks

| pair | anchor/side | individual ask (resolve window, h) | substitution: cap on sum(w*c)/w_min | B_max by unit count n | substitutable? |
| :-- | --: | :-- | --: | :-- | :-- |
| L0->L1 | L1 tau_loop | 6.7–11.7 | <= 0.3 | n=2: 0.15, n=4: 0.075, n=8: 0.0375, ... | yes (cohort energetics) |
| L1->L2 | L1 tau_loop | 1.8–3.2 | <= 0.3 | n=2: 0.15, n=4: 0.075, n=8: 0.0375, ... | yes (cohort energetics) |
| L1->L2 | L2 tau_loop | 46.6–80.8 | <= 0.3 | n=2: 0.15, n=4: 0.075, n=8: 0.0375, ... | yes (cohort energetics) |

## Soundness cross-check of the theorem reading

Theorem B mirror on 500 random rational instances: cap holds everywhere = **True** (fixed seed 20261230). This validates our Python-side understanding of `size_controls_divisibility`, not new mathematics.

## What this does NOT do

- Does not re-open Study 7's verdict or Study 7b's sensitivity map; both stand frozen.
- The n-sweep is an explicitly labeled unknown-parameter range, never a biological estimate — same 'targeting device' discipline as Study 7b's ASSUMED_RANGES.
- Substitution conditions are SUFFICIENT, not necessary: failing the aggregate test does not falsify resolvability; passing it guarantees per-unit caps at tolerance.
- Ledger entry deferred to the pending bookkeeping pass (docs/37 working tree entangled with concurrent uncommitted work).
