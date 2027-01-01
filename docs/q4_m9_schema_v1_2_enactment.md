# Q4 M9 — Schema v1.2 enactment record (per M8 decision-record checklist)

**Purpose:** Enact schema v1.2 exactly per the checklist in `docs/q3_m8_chemical_oscillator_corpus_and_v1_2_enum_decision.md` Section 2, under pre-registered condition C1′ (prior measurements keep their governing version stated; no retroactive relabeling). Boundary unchanged: Option A secondary track; no SCAD theory claims advanced; no docs/20 §2 OPEN designation converted.

## Checklist execution

| M8 checklist item | Executed as |
|---|---|
| New schema file with changelog notes citing the two evidence docs | `formal/timescale_coupling/schemas/validity_tracking_schema_v1_2_SUPERSEDED.json` — F2 enum extended with `transport_mediated_memory` (evidence: Brusselator/BZ class + Week 8 assessment) and `rate_independent_hysteresis_operator` (evidence: `docs/q3_m7_materials_memory_verification.md`); changelog cites both |
| v1.1 marked SUPERSEDED per lineage precedent | `git mv` → `formal/timescale_coupling/schemas/validity_tracking_schema_v1_1_SUPERSEDED.json` (mirrors the v1.0 SUPERSEDED precedent from Q1 M3 gate hygiene) |
| Pipeline: reclassify `reaction_diffusion_pde_system` F2 → `transport_mediated_memory` | Done in `TRIAGE_FEATURES` with inline documented-reclassification note; `SCHEMA_VERSION` and schema-load path retargeted to v1.2; `ALLOWED_NONLOC` extended (7 values + unclassified) |
| Materials equation class mapping | **Deliberately NOT done** — no assessed canonical instance exists yet; M10 must add a fixture with inspected-formulation provenance first (evidence bar). Regression contract now actively enforces that `rate_independent_hysteresis_operator` remains mapping-absent until then, so the enum value cannot be silently used |
| Regression retarget + new drift-binding contracts | Suite retargeted to v1.2 (+ SUPERSEDED-file-presence check); brusselator contract updated to post-M9 state with history comment; two new evidence-bar contracts (both values present in schema AND code; hysteresis value mapping-absent). **31 checks, all PASS, exit 0** |
| Q4 gate measurement states governing schema version per census number | Recorded here and in `formal/timescale_coupling/data/q4_m9_batch_results_v1_2.json` run: this batch is the first v1.2-governed artifact; all earlier censuses (31→20→23→24) remain v1.1-governed and unrelabeled per C1′ |

## Condition C1′ compliance statement
- `formal/timescale_coupling/data/q3_m8_batch_results.json`, `docs/q3_closeout_gate_measurements.json`, and all earlier gate/census artifacts are **untouched** — they record v1.1-governed state and stay reproducible against the SUPERSEDED schema file, which remains in-repo.
- The single reclassification (brusselator F2: unclassified → transport_mediated_memory) is documented in three places before it took effect: M8 decision record (§2), v1.2 changelog note, and pipeline inline comment — satisfying Q5 NO-GO trigger (a)'s "documented reclassification note" requirement prospectively.
- Content-gap census under v1.2: **24 gaps / 20 models** — identical to the final v1.1 count, as expected (enum change touches labels, not placeholder fields). Ratio remains ~5.3%, below the pre-registered 6% Q4 ceiling trigger.

## What M9 did NOT do (scope discipline)
No F3A changes (M11 decides that separately); no materials fixture invented; no edits to handbook Feature tables beyond what v1.2 changelog records — the handbook's emergent-refinement category now has its schema counterpart, and the M7-identified operator family awaits its assessed instance in M10.

## Boundary statement
No SCAD theory claims advanced; Scenario B standing preserved. All Q4-gate measurements taken after this commit are governed by schema v1.2 and must say so.
