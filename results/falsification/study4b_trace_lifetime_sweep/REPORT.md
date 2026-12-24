# Study 4b — Trace-lifetime sweep: is N6's failure a regime artifact?

**Run:** 2026-12-23 20:23 · **Reproduce:** `python3 falsification_studies/study4b_trace_lifetime_sweep.py`
Companion to Study 4 (same design; functions duplicated deliberately for independent auditability).
Prediction under test: protection requires trace reach < task spacing → faster decay or slower propagation.

## Results (12 seeds/config)
| Config | naive | trace-gated | EWC | trace advantage vs naive | Verdict |
| :-- | --: | --: | --: | --: | :-- |
| β=0.95_κ=0.12 | 0.002 | 0.007 | 0.417 | +0.0047 | significant but practically negligible (+0.0047 < 0.05) — no meaningful protection from this gating form |
| β=0.95_κ=0.3 | 0.002 | 0.003 | 0.417 | +0.0009 | significant but practically negligible (+0.0009 < 0.05) — no meaningful protection from this gating form |
| β=0.85_κ=0.4 | 0.002 | 0.003 | 0.417 | +0.0009 | significant but practically negligible (+0.0009 < 0.05) — no meaningful protection from this gating form |
| β=0.7_κ=0.6 | 0.002 | 0.003 | 0.417 | +0.0008 | significant but practically negligible (+0.0008 < 0.05) — no meaningful protection from this gating form |

**Regime statement:** 0/4 configuration(s) reach the protection margin.

## Honest caveats
- 12 seeds/config (Study 4 used 25); CIs are wider — treat single-config verdicts as directional.
- Sweep is coarse (4 points on a 2-parameter grid); the boundary, if any, lies between them.
- Stimulation remains per-step at task center in all configs; event-gated stimulation untested.
