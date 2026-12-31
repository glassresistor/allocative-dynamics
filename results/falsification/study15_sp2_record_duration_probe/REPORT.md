# Study 15 — SP-2 probe: record duration vs environment timescale

**Prediction tested:** SP-2 (docs/48 §4) — trace fade rate ν should scale so that record duration τ_rec ≈ c/τ_env with small spread in c across levels and taxa.
**Script:** `falsification_studies/study15_sp2_record_duration_probe.py` → `results.json`; rules frozen in-script before execution (docs/32 discipline).
**Date executed:** Dec 2026. **Verdict: INCONCLUSIVE-SAMPLE, directionality CIRCULARITY-DEPENDENT.**

---

## Frozen decision rules (pre-execution)

| Rule | Content |
| :--: | :-- |
| R1 sample bar | Any SUPPORTED/WEAK label requires n_usable ≥ 6; below that → INCONCLUSIVE-SAMPLE regardless of statistics |
| R2 directionality | Spearman ρ on log-log usable pairs, reported with p; no verdict weight below the bar |
| R3 constancy | SUPPORTED additionally requires geometric SD of c ≤ 3× |
| R4 circularity sensitivity | Recompute excluding TUNED rows; if directional sign flips → label CIRCULARITY-DEPENDENT and withhold directionality claim |

## Dataset (5 usable pairs + 4 flagged exclusions)

| System | τ_env (s) | τ_rec (s) | c = τ_env/τ_rec | Provenance / flags |
|:--|--:|--:|--:|:--|
| E. coli chemotaxis adaptation | 300 | 240 | 1.25 | lit-typical — methylation adaptation ~minutes vs gradient decorrelation while swimming, minutes-scale |
| Stentor conditioning window | 1800 | 600 | 3.00 | corpus (docs/44) — window collapses beyond ~10 min ITI; τ_env proxy = flow/turbulence fluctuation scale |
| Aplysia sensitization trace | 300 | 2700 | 0.11 | lit-typical — short-term trace ~45 min vs predator-encounter duration seconds–minutes |
| Yeast pheromone gradient adaptation | 600 | 900 | 0.67 | lit-typical — signaling adaptation ~15 min vs gradient change timescale |
| Arabidopsis vernalization | 7.8e6 | 7.8e6 | 1.00 | **TUNED** — cold record spans exactly the winter it is read out against; selection tunes both sides (R4 trigger row) |

Excluded from primary statistics, with reasons recorded in-script: circadian light–dark oscillator (**DEGENERATE**, c=1 by construction); rodent behavioral tagging (**AMBIGUOUS** — relevant env epoch undefined); immune memory (**HETEROGENEOUS** — record spans days-to-decades against annual seasonality; no single c exists); mammalian LTP molecular-vs-behavioral (**RUNG-MISMATCH**, R2 vs R4 rung confusion).

## Results under frozen rules

| Statistic | Primary (n=5) | Excluding TUNED row (n=4) |
|:--|--:|--:|
| Spearman ρ (log-log) | **+0.46** (p=0.43) | **−0.11** (p=0.89) — sign flip → R4 fires |
| Geometric mean c | 0.77 | 0.73 |
| Geometric SD of c | 2.97× | 3.35× |
| Geo-SD under ±1-decade jitter (median, 200 draws) | 6.3× | 6.0× |
| Sign-flip rate under jitter | **96%** | 42% |

**Rule application:** R1 fires first — n_usable = 5 < bar of 6 → verdict INCONCLUSIVE-SAMPLE regardless of the statistics above. Directionality is reported per R2 but carries no verdict weight, and R4 marks it CIRCULARITY-DEPENDENT: the only positive signal in the dataset comes from vernalization, whose record duration equals its relevant env epoch *by tuning* — precisely the circularity SP-2 must not lean on.

## Honest reading

1. **SP-2's strong form is untested, not supported.** With n=5 defensible pairs and 96% sign-flip robustness under one-decade jitter, nothing here distinguishes "record duration tracks τ_env" from noise at this sample size. The constancy statistic (geo SD ≈ 3×) sits exactly on the SUPPORTED bar — but R1 blocks any label below n≥6, correctly.
2. **The structural finding is more interesting than the verdict: SP-2 inherits P3's measurement bottleneck.** Every τ_env value in this dataset is a proxy or an inference; no study anywhere has directly measured τ_env at any biological scale (README caveat; docs/46 WS-B anchors). Until anchor tables land, *no* cross-system version of SP-2 can reach its sample bar — the probe's failure mode is corpus-wide, not prediction-specific.
3. **Two rows carry real directional pressure in opposite directions.** Vernalization supports the tuned reading (record spans exactly the relevant epoch); Aplysia (c≈0.1) and Stentor (c=3) pull against constancy from both sides — consistent with SP-2 being at best a weak-form claim (positive correlation, loose constant), which is how docs/48 should phrase it if any future round supports it.
4. **The HETEROGENEOUS immune row is qualitative falsification pressure** on the strong form: within one system, record duration spans days-to-decades against a single annual env cycle — no fixed multiple can hold across rungs of that ladder. Recorded as context, not verdict weight (no τ_rec pair was defined).

## What would upgrade this verdict

- **≥6 defensible pairs with measured or anchor-table τ_env** — i.e., the docs/46 WS-B cross-scale anchor program paying off; SP-2 should be re-run *after* Study 7-style anchors exist, not before.
- A within-system design that removes the τ_env estimation problem entirely: measure both plasticity decay constants and field-relevant environmental fluctuation timescales in one organism (e.g., Stentor flow experiments with quantified turbulence statistics — extends docs/44 limitation #3).
- Pre-specified rung separation: SP-2 tested separately per recording rung (R1 traces vs R2 latches vs R4 archives) rather than pooled, since pooling rungs guarantees heterogeneity by construction.

**Corpus edits applied:** docs/45 bookkeeping gained the SP-family ledger section + Study 15 log entry; docs/37 Entry 13 records this verdict; docs/48 §4 marks SP-2 as executed-inconclusive. No postulate or existing claim status changed.