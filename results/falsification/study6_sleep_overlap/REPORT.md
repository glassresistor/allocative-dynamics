# Study 6 — Sleep-overlap corollaries at model scale (N6b)

**Run:** frozen pre-registration in script docstring; deterministic seeds=12.
**Reproduce:** `python3 falsification_studies/study6_sleep_overlap.py`

## Design
Lattice N=32, K=6 tent tasks, overlap via half-width {2,4,6} vs spacing ~5.3;
globalness g in {0, 0.5, 1}; awake stream then offline replay until mean expression >= 0.8 (cap 3000).

## Sleep need S = median substeps to recovery (censoring shown)
| overlap | g=0 local | g=0.5 hybrid | g=1 shared |
| :-- | --: | --: | --: |
| low | 40 | 3000 (12/12) | 3000 (12/12) |
| mid | 32 | 3000 (12/12) | 3000 (12/12) |
| high | 24 | 3000 (12/12) | 3000 (12/12) |

## Awake-only mean expression (no replay; interference while awake)
| overlap | g=0 | g=1 |
| :-- | --: | --: |
| low | 0.479 | 0.167 |
| mid | 0.485 | 0.228 |
| high | 0.523 | 0.294 |

## Pre-registered verdicts (frozen thresholds; iteration log in script header)
- **V-C1_corollary1_shared_needs_more_sleep:** `{"status": "INCONCLUSIVE-CENSORED", "censor_frac": 1.0}`
- **V-C2a_locality_removes_bottleneck_when_separable:** `{"status": "INCONCLUSIVE-CENSORED", "censor_frac": 1.0}`
- **V-C2b_nothing_to_serialize_falsifier:** `{"status": "INCONCLUSIVE-CENSORED", "frac_seeds_local_ge_80pct_of_global_budget": null}`
- **V-C3_corollary4_hybrid_monotone_in_g:** `{"supported": true, "medians_by_g": {"low": [40, 3000, 3000], "mid": [32, 3000, 3000], "high": [24, 3000, 3000]}}`
- **secondary_posthoc_readout:** `{"recovery_rate_by_config": {"g0.0_low": 1.0, "g0.0_mid": 1.0, "g0.0_high": 1.0, "g0.5_low": 0.0, "g0.5_mid": 0.0, "g0.5_high": 0.0, "g1.0_low": 0.0, "g1.0_mid": 0.0, "g1.0_high": 0.0}, "note": "censored S treated as +inf; local rule finite-recovery vs shared-rule non-recovery within CAP is the direction-consistent observation, but frozen V-C1/C2 verdicts stand as reported above."}`

## Mechanistic reading & caveats
- **Local gating converts unbounded consolidation need into finite, small need:** recovery rate 100%/100%/100% (low/mid/high overlap), median sleep budget 40/32/24 substeps — and it does NOT grow with route overlap.
- **Shared substrate never recovers within CAP at any overlap** (g=0.5 and g=1: 0% recovery): every replay block fully overwrites all coordinates toward the active task, so no offline schedule suffices under this operationalization. Sleep need is effectively unbounded for maximal sharing — consistent with N6b's direction ('nothing to serialize' holds only locally), but formally INCONCLUSIVE-CENSORED under the frozen rules because both sides must be measurable for a paired comparison.
- **Awake-only interference scales with sharing** (auxiliary table above): mean expression 0.48–0.52 local vs 0.17–0.29 fully shared — awake forgetting is a property of substrate sharing, independent of any replay confound.
- **Caveats:** (i) g=1 is maximal-overwrite semantics, NOT calibrated EWC-style importance weighting — Study 1 showed diagonal-Fisher dominates traces under real interference, so 'shared substrate fails' here must not be read as 'EWC fails'; (ii) offline in-place tag decay follows docs/12 §4 ('no new input arrives') but is a modeling assumption; (iii) V-C3's monotonicity holds only through censored ties — weak support for corollary 4, recorded per the frozen rule.
- **Iteration discipline:** runs #1–#3 each diagnosed an instrument defect before any claim was made (re-seeding during replay; tie/censor artifact in verdict logic; one-directional trace advection invading neighbor regions). All fixes are logged in the script docstring; no frozen threshold was ever changed.
