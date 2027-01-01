# Q3 M8 — Chemical-oscillator corpus-gap fill + schema v1.2 F2 enum decision (documented, not yet enacted)

**Purpose:** Close the last Q3 work-package item: (1) give the Week 8 chemical-oscillator class a real corpus instance with equation_class mapping (it existed only as an assessment doc — `docs/chemical_oscillator_diffusive_coupling_transfer_assessment.md`); (2) make and document the deferred decision on whether schema v1.2 needs F2 enum values for the two emergent categories now evidenced: **transport-mediated effective memory** (Week 8, chemical oscillators) and **rate-independent hysteresis operator** (M7, materials). Boundary unchanged: Option A secondary track; no SCAD theory claims advanced; no docs/20 §2 OPEN designation converted.

## 1. Corpus-gap fill: Brusselator fixture added

New equation class `reaction_diffusion_pde_system` with one fixture (`brusselator_reaction_diffusion`, generator count 19 → **20**):
- F1 = population (spatially distributed concentrations; not single-cell mechanistic)
- Domain = physical_chemistry (matches Week 8 assessment attribution)
- F2 = **unclassified + LOW flag — deliberate honest degradation.** The handbook's emergent refinement category "transport-mediated effective memory" has no v1.1 enum value. The closest *legal* value, `explicit_delays`, would be factually wrong: the Brusselator drift contains no time-lagged arguments; its temporal nonlocality is spatial (∇²u coupling generating wavenumber-dependent dispersion λ(k)). Forcing a wrong label to fill a field is exactly what the Week 11 graceful-degradation design and the Q2 NO-GO trigger discipline exist to prevent.
- Toolchain routing: `not_applicable_unclassified` in symbolic extractor (PDE eigenmode analysis outside FieldBridge finite-dimensional scope — consistent with Week 8 Section 4 categorical exclusion standing). No drift payload; no synthetic fallback fabricated.

Regression suite updated and **all contracts PASS, exit 0**: fixture count 20, extraction 18/20, plus a new drift-binding contract locking brusselator → physical_chemistry/population/unclassified so the honest-degradation decision cannot silently drift to a wrong label later without failing loudly.

**Content-gap census after M8:** 23 → **24 gaps across 20 models** (measured from `formal/timescale_coupling/data/q3_m8_batch_results.json`; +1 standard citation placeholder, pre-existing-model total unchanged at 20+3). Per-model mean flat; ratio remains below the 5.4% Q2 closeout reference.

## 2. Schema v1.2 F2 enum decision — DECIDED: extend in v1.2, do NOT amend v1.1

**Decision:** schema **v1.2 will add two F2 enum values**:
1. `transport_mediated_memory` — spatially distributed coupling creating temporal nonlocality through diffusion/advection rather than discrete lags (evidence: Brusselator/BZ class; Week 8 emergent refinement category, now corpus-bound).
2. `rate_independent_hysteresis_operator` — history-dependence via internal-state variables / hysteretic relay operators (play/Preisach family) where the memory state IS the constitutive law rather than an approximation of a delay kernel (evidence: SMA constitutive models, domain-wall pinning/Barkhausen, glassy aging line; M7 verification).

**Why v1.2 and not an in-place v1.1 amendment:**
- The repo's own supersession lineage discipline (`validity_tracking_schema_v1_0_SUPERSEDED.json` precedent) treats enum semantics changes as version events. Adding values that change what existing classifications *mean* (transport-mediated was previously unrepresentable, so any pre-v1.2 "unclassified" PDE instance silently becomes reclassifiable) is a semantic migration, not a patch.
- The regression suite binds schema↔code enum agreement; an in-place edit would require touching the v1.1 contract mid-quarter, after Q2 closeout measurements were taken against it. Version bump keeps every committed measurement reproducible against the schema version that governed it.
- Both candidates now have corpus evidence (fixtures + docs), satisfying the "no taxonomy expansion without assessed instances" bar this quarter established twice (M6b branch 3 was a completeness *repair*; these two are genuine expansions).

**What v1.2 enactment requires (deferred to Q4, listed so it cannot be forgotten):**
- New schema file `validity_tracking_schema_v1_2.json` with changelog notes citing the two evidence docs; v1.1 marked SUPERSEDED per lineage precedent.
- Pipeline: reclassify `reaction_diffusion_pde_system` F2 → `transport_mediated_memory`; add materials equation classes (`rate_independent_hysteresis_operator` family) when a materials fixture is added — **no materials fixture exists yet; M7 was doc-level verification only, and inventing one now without an assessed canonical instance would violate the evidence bar.**
- Regression suite: enum-agreement checks retargeted to v1.2; new drift-binding contracts for both reclassifications.
- Q4 gate measurement must state which schema version governed each census number (v1.1 governs all pre-Q4 numbers).

**Rejected alternative:** leave F2 unrepresentable and keep `unclassified` permanently for PDE/hysteresis-operator classes. Rejected because the categories are now evidenced in two independent domains; permanent unclassifiable status would make the triage rule structurally blind to whole model families — the opposite of what Q3 verification was authorized to discover.

## 3. Quarter scoreboard (feeds Q4 gate)
| Item | Status |
|---|---|
| M6b ecological resilience full assessment + Step 2B branch 3 | DONE (`e879b08`) — Week 10 hypothesis corrected, locked by regression |
| M7 materials memory verification | DONE (`beef928`) — both features corrected; v1.2 candidate #2 evidenced |
| M8 corpus-gap fill + enum decision | DONE (this commit) — fixture bound, decision documented, enactment deferred to Q4 with checklist |

Pattern for the gate record: three Week 10 preliminary hypotheses tested by direct-formulation inspection → **three corrections**, all in the same direction (behavioral signatures over-attributed as temporal nonlocality). The falsification mechanism fired exactly as the pre-registration assumed it might.

## Boundary statement
No SCAD theory claims advanced; no docs/20 §2 OPEN designation converted by any M8 work product. Scenario B standing preserved. v1.2 enactment is a *decision record*, not an enacted change — all Q3 measurements remain governed by schema v1.1.
