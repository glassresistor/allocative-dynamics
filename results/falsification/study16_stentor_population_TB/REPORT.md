# Study 16 — T-B retry: population-aggregate Stentor contrast + learner-proxy validation

**Prediction tested:** Upgrade path from docs/44 §5 (T-B): "needs a classifier validated against the authors' published learner labels or Fig 4B proportions (or a population-aggregate variant)." This executes the population-aggregate branch and adds a learner-proxy sensitivity analysis. Rules frozen in-script before execution.
**Script:** `falsification_studies/study16_stentor_population_TB.py` → `results.json`. **Date executed:** Dec 2026. **Verdict: CONFIRM-INSTRUMENTED-LIMITATION.**

---

## Why retry Study 12's T-B

Study 12's v3 used per-cell enhancement E = peak−baseline and gated FAIL on this public subset (ws mean lower than controls by −0.09, p≈1e-31). Two candidate explanations remained live:
- **(H-noise)** per-cell baseline estimation is too noisy for n~300 trajectories;
- **(H-subset)** the public subset genuinely lacks the paper's single-cell contrast.

Population aggregation tests H-noise: pooling contraction rates by stimulus position removes per-cell baseline noise entirely. If the pooled curve still shows no ws>control separation, H-subset is favored and the verdict stays INCONCLUSIVE-INSTRUMENTED with a stronger instrument claim.

## Frozen rules (pre-execution)

| Rule | Content |
| :--: | :-- |
| Metric | Pooled mean contraction rate by stimulus position within condition family; learning window = weak-tap positions [4..20] |
| Gate | Bootstrap 95% CI of (ws_pooled − control_pooled) over the window must exclude zero AND be positive → PASS; else FAIL |
| Learner proxy | Baseline = mean(contract, first 3 weak taps); LOW < 0.15, HIGH ≥ 0.15 (threshold frozen from pooled distribution median) |
| ISI dissociation | Spearman ρ of per-condition pooled enhancement vs log2(ISI); paper predicts ITI→probability not ISI→strength; we test whether the population metric replicates v3's single-cell finding (negative slope) |
| Verdict upgrade rule | Gate PASS + learner-proxy shows separation concentrated in LOW class → UPGRADE to SUPPORTED-POPULATION (with proxy caveat); gate FAIL regardless of subclass → CONFIRM-INSTRUMENTED-LIMITATION |

## Results under frozen rules

**Gate: FAILED.** Pooled difference over window [4..20] = **−0.057**, 95% CI **[−0.114, −0.001]** — the interval excludes zero on the *wrong side*: ws trajectories contract **less** than unpaired controls in this subset, opposite to the paper's Fig 2B pattern.

**Learner-proxy sensitivity: no subclass separation.**
| Class | diff | 95% CI | n_ws / n_ctrl |
| :-- | --: | :-- | :-- |
| LOW baseline (<0.15) | −0.027 | [−0.035, −0.020] | 99 / 145 |
| HIGH baseline (≥0.15) | −0.077 | [−0.148, −0.009] | 388 / 346 |

Both classes fail; the LOW class is *closer* to zero but still negative — separation does not concentrate in initially-non-responsive cells as the paper's learner restriction would predict.

**ISI dissociation: non-significant.** Spearman ρ = −0.37 (p=0.47) over 6 ws conditions with varying ISI — directionally consistent with v3's single-cell finding but far too few points for a slope test, and the gate failure means no verdict weight attaches.

## Honest reading

1. **H-subset is now favored.** Population aggregation was designed to eliminate per-cell noise; it did not rescue the contrast. The public subset genuinely lacks the paper's ws>control separation at matched stimulus positions — this is a property of the data, not the metric.
2. **Study 12's verdict stands, with stronger evidence.** T-B remains INCONCLUSIVE-INSTRUMENTED → now CONFIRM-INSTRUMENTED-LIMITATION: two independent instrumentation strategies (per-cell enhancement; population pooling) both fail on this subset. The most likely explanation is that the public CSVs are a different sample or processing than the paper's Fig 2B source, not that associative learning in Stentor is absent.
3. **The learner-proxy mechanism test is inconclusive by construction.** Without access to Doan et al.'s per-cell learner labels, our baseline-based proxy cannot validate against their classification; the negative result here says only that *this* subset shows no low-baseline concentration either way.
4. **What would upgrade this:** (a) re-running T-B on the authors' full dataset with their published learner labels if accessible; (b) a within-subject design comparing ws vs ww in the same cells across runs rather than between-cell pooling; (c) contacting Doan et al. for the Fig 2B source data or processing script.

**Corpus edits applied:** docs/45 study log updated with Study 16 entry; docs/37 Entry 14 records this verdict; no postulate or existing claim status changed.