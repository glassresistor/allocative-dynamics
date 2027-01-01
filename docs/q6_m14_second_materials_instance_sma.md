# Q6 M14 — Second materials-class instance: SMA internal-variable constitutive model (condition C1‴ satisfied with a CONCLUSIVE result)

**Purpose:** Execute the Q6 gate's M14 scope (`docs/q5_closeout_and_q6_gate.md` §4): hunt for a second assessed materials-class instance under the evidence bar, so the M13-recorded n≥2 revisit condition for schema v1.3 Candidates A/B can be evaluated. Boundary unchanged: Option A secondary track; no SCAD theory claims advanced; no docs/20 §2 OPEN designation converted.

## Result: CONCLUSIVE — one family yielded an inspectable canonical formulation on first attempt

**Sources tried (per C1‴, named explicitly):**
1. Boyd & Lagoudas 1996 thermodynamical constitutive model (ScienceDirect S0749641996000307) — publisher abstract only; **not needed** because the same lineage is available open-access below.
2. **Xu, Solomou & Lagoudas, "A Three-Dimensional Constitutive Modeling for Shape Memory Alloys Considering Two-Way Shape Memory Effect and Transformation-Induced Plasticity" (arXiv:1812.10466, AIAA)** — fetched in full; formulation directly inspected. Author is the originator of the Boyd–Lagoudas line (Lagoudas), so this is canonical-lineage, not a derivative oddity.

**Inspected structural content (the classification-relevant facts):**
- Gibbs free energy G(σ, T, Υ) with internal state variables **Υ = {ε^[t] transformation strain, ε^[p] TRIP strain, β internal stress, ξ martensitic volume fraction}**; effective compliance S(ξ) = S_[A] + ξ·ΔS interpolates phases.
- Transformation-strain evolution **ε̇^[t] = Λ·ξ̇ with Λ switching between forward and reverse direction tensors on the sign of ξ̇** — this direction-switching is the rate-independent hysteresis signature: the stress response at a given ξ depends on loading history direction, producing the classic transformation hysteresis loop.
- Smooth hardening function f(ξ) regularizes the transformation plateau **without introducing any rate/time-scale term**; TRIP strain evolves per Lagoudas–Entchev cycling law; no time-lagged arguments, no memory kernels over time integrals, no diffusion/transport terms anywhere in the constitutive structure.

## Classification (second user of the v1.2 enum value — exactly-two contract updated deliberately)
| Field | Value | Rationale |
|---|---|---|
| equation_class | `sma_internal_variable_hysteresis_ode` (new) | Distinct formulation family from Preisach: ODE-based internal-variable constitutive law rather than relay superposition — same F2 category, different carrier structure. A third materials user would still fail the exactly-two contract until assessed. |
| F1 | `population` | Same documented schema-compression approximation as Preisach (macroscopic continuum response aggregated over microstructure/variants); Candidate B evaluation queued with Candidate A per M13 revisit condition. |
| F2 | `rate_independent_hysteresis_operator` | Matches the v1.2 definition exactly: history-dependence via internal state variables where the memory configuration IS the constitutive law; no delay-kernel approximation, no transport term. This independently confirms M7's family-level characterization with a second instance from a different sub-domain (M7 covered SMA at family level only). |
| domain_classification | `interdisciplinary_synthesis` | Unchanged honest situation: no materials-science value exists in v1.2 and none was silently added — **but the n≥2 revisit condition M13 recorded is now satisfied**, so Candidates A/B evaluation moves from deferred to queued (see below). |

## Corpus + regression state after M14
- Fixtures 21 → **22**; extraction 20/22; symbolic extractor routes the new class to `not_applicable_unclassified` — correct: multi-tensor internal-variable constitutive structure is outside single-variable cubic analysis by construction (same routing logic as all population/materials classes).
- Regression suite: **all contracts PASS, exit 0** (38 checks + updated counts; two new SMA drift-binding contracts lock the mapping and its arXiv provenance wiring; the exactly-one-mapping guard was raised to exactly-two *deliberately*, with a comment that any unplanned third user still fails loudly).
- Content-gap census: 25 → **26** across 22 models (measured from `formal/timescale_coupling/data/q6_m14_batch_results_v1_2.json`; +1 standard citation placeholder; pre-existing-model total unchanged at 25). Ratio ≈ 5.3%, below the carried-forward 6% ceiling.
- Governing schema: **v1.2** (unchanged this milestone — no schema files touched).

## Consequence: v1.3 Candidates A/B decision record is now queued (M8→M9 precedent)
M13 recorded: "a second assessed materials-class instance … satisfies n≥2 and makes enactment a checklist exercise, not an open question." That condition is met. Per the discipline this quarter has followed since M8 (decision documented BEFORE enactment), the enact-or-defer decision for Candidate A (materials-science domain value) and Candidate B (dedicated materials F1 row / handbook Feature-1 materials line) gets its own decision record as the next milestone — it will weigh whether two `interdisciplinary_synthesis` mappings justify a dedicated domain value, and whether the F1 population-compression note should become a real category. No enactment happens inside M14 itself.

## Boundary statement
No SCAD theory claims advanced; Scenario B standing preserved. The SMA classification is methodology-corpus bookkeeping binding M7's family-level verification to a second inspected instance — it makes no claim about any specific NiTi alloy beyond the cited model literature.
