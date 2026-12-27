# Study 7b — Provenance sensitivity of the P3 anchor table (SENSITIVITY MAP)

**Run:** seed 20261227, N_MC=8000. **Reproduce:** `python3 falsification_studies/study7b_provenance_sensitivity.py`

No new P3 verdict is issued; Study 7's frozen rules stand. This file attributes uncertainty and converts them into numeric measurement asks (docs/46 WS-B1, Q2).

## Arm A vs Arm B per pair (|log m|)

| pair | Arm A median | Arm A P(<tol) | Arm B median | Arm B P(<tol) | attribution |
| :-- | --: | --: | --: | --: | :-- |
| L0->L1 | 1.871 | 0.09 | 1.547 | 0.08 | ASSUMED entries carry most of the uncertainty |
| L1->L2 | 1.554 | 0.10 | 1.143 | 0.14 | ASSUMED entries carry most of the uncertainty |

## Measurement asks (invert the frozen tolerance rules)

Each row: if the ASSUMED anchor is measured inside 'resolves if', that pair lands within Study 7's ~2× tolerance; boundaries in the last column mark where |log m| crosses 1 (one e-fold outside the resolve window, clamped to each anchor's plausible range). Ranges are wide by design — this targets outreach, not evidence.

| pair | anchor/side | current value | resolves if measured in window | past ~2× tolerance when |
| :-- | --: | --: | :-- | :-- |
| L0->L1 | L1 τ_loop | 2.0 h | 6.7–11.7 h | past |log m|>1 below 2.5 h |
| L1->L2 | L1 τ_loop | 2.0 h | 1.8–3.2 h | past |log m|>1 below 0.7 h; past above 8.6 h |
| L1->L2 | L2 τ_loop | 72.0 h | 46.6–80.8 h | past |log m|>1 below 17.1 h; past above 219.6 h |

## L0 anchor upgrade for future passes

Study 7's L0 tau_env was a single 'LIT-ish' value (8 h). docs/36 measured the depletion family T_dep ∈ {0.25, …, 8} h with tau_loop ≈ 3 h validated intrinsic across all ten rates — same provenance both sides; alpha spans [0.083, 2.667], crossing the loop condition. **L0 is now a range anchor, not a point** — future cross-scale passes should propagate it as such.

## What this does NOT do

- Does not re-open Study 7's verdict (INCONCLUSIVE-TOLERANCE-MAP stands).
- Ranges in ASSUMED_RANGES are wide by design and literature-anchored, but they are still assumptions; the ask table is a *targeting* device for outreach, not evidence.
