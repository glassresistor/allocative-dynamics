# Historical Data Mining — Ritual/Fire Signals and Fungal Fruiting (Plan)
### Decadal-scale correlation tests using existing harvest, fire, and weather archives

*Companion to doc 49. No new fieldwork; executable by a data-oriented collaborator with archival access. Evidence-status legend: ✅ proven/verified · 🧭 hypothesis, testable · ❌ falsified.*

---

## 1. The claim being tested

Simulated signal-strength analysis (Parts A/C of this thread) predicts that scheduled human disturbance signals produce **learnable correlations** with fungal fruiting: fire Δ≈3σ_nat → ρ_max ≈0.98; vibration/dance ≈1.5σ → 0.93; offerings ≈1σ → 0.86 (σ_nat = interannual weather noise, ~0.3 in most regions). Archives can test whether **real** human-signal records correlate with real fruiting/harvest metrics at those magnitudes — and whether the correlation structure matches predicted channel kinetics.

---

## 2. Data sources

| Source | What it provides | Era/coverage |
|---|---|---|
| Japanese matsutake harvest & market shipment records (prefectural forestry/market archives) | Fruitings/volume by date and locale; known fire-history overlap in pine forests | Meiji–present, regional variation |
| European truffle harvest diaries/records (Italy, France — communal harvesting rules often encode burn/graze management) | Harvest timing vs documented land-management events | 19th–20th c. |
| Fire history archives (USFS Fire History Atlas, state/provincial records; Australian herbarium + Indigenous burning maps) | Event dates for alignment | Continental, multi-century where available |
| Weather reanalysis / station data (ERA5 or national networks) | σ_nat estimation and covariate control | Global coverage |
| Optional: archaeological soil DNA from ceremonial vs domestic sites | Community-shift signature of repeated ritual disturbance | Site-dependent |

---

## 3. Analysis plan

1. **Event-study alignment:** for each documented burn/ritual-management event, extract fruiting/harvest metrics in windows [−2y, +5y] (fire) and within-season windows (vibration proxies where land-management timing is known). Bootstrap CIs over events.
2. **Mixed-effects models:** harvest metric ~ signal indicator + weather covariates (temperature/precipitation anomalies from ERA5) + random intercepts per site/region; hierarchical pooling across ≥3 regions to reach effective n.
3. **Kinetics fingerprint (P3):** compare fitted response shapes — fire should show transient flush + multi-year successional shift; chronic management (grazing/trampling analogues) slow community-level drift. Differentiate by fitting exponential vs logistic vs power-law decay kernels per channel and comparing AIC.
4. **Pre-registered bands:** observed ρ within [0.5×, 1.2×] of predicted ceiling = success; <0.3× ceiling for a channel across ≥2 independent regions = that channel falsified as a driver.

---

## 4. Power

| Target ρ | Independent events needed (80% power) |
|---|---|
| 0.4 | ~48 |
| 0.6 | ~20 |
| 0.9 | ~6–9 |

Decadal archives yield few clean events per site → **pool hierarchically across regions** (target n_eff ≥ 20–48). Selection-bias caveat: records exist where markets/markets existed — pre-register inclusion criteria and run sensitivity analyses dropping the most-recorded regions.

---

## 5. What archives can and cannot settle

| Prediction | Testable from archives? |
|---|---|
| P3 kinetics / real-world ρ magnitudes | ✅ Yes — this is the plan's core deliverable |
| P1 history dependence (learning vs acute response) | ❌ No — needs doc 49 lab design |
| P2 bundling asymmetry | ⚠️ Partially, only where ritual forms varied historically (e.g., documented changes in ceremony intensity/component mix over time) |

---

## 6. Falsification and interpretation

- No correlation between fire/management events and fruiting metrics across ≥3 pooled regions → real-world signal strength below simulated ceilings; revisit Δ estimates from literature.
- Correlations present but fully explained by weather covariates (partial ρ → 0) → confound, not learning; report as such.
- Kinetics fingerprint mismatched for a channel (e.g., fire shows no transient flush) → that channel's mechanism story needs revision even if correlation survives.

---

## 7. Deliverables

1. Correlation table with bootstrap CIs per region and pooled estimate.
2. Event-study figure (aligned harvest anomalies vs event dates).
3. One-page summary cross-referencing doc 49 outcomes; feeds `docs/35_scad_data_opportunities.md` and the external evidence log (`docs/37`).