# Q6 M14c — Schema v1.3 enactment record (per M14b decision-record checklist)

**Purpose:** Enact schema v1.3 exactly per the Candidate A checklist in `docs/q6_m14b_schema_v1_3_candidates_decision.md` (committed `855aeb8`, BEFORE this enactment per the M8→M9 precedent), under condition C1′ extended to v1.3 (pre-v1.3 artifacts keep their governing version stated; no retroactive relabeling). Boundary unchanged: Option A secondary track; no SCAD theory claims advanced; no docs/20 §2 OPEN designation converted.

## Checklist execution

| M14b checklist item | Executed as |
|---|---|
| New schema file, domain enum += `materials_science`, changelog cites decision record + evidence docs, NO F1/F2 changes | `formal/timescale_coupling/schemas/validity_tracking_schema_v1_3.json` — exactly one axis touched; changelog cites M7/M10/M14 inspection provenance and the n≥2 revisit-condition satisfaction |
| v1.2 renamed SUPERSEDED (lineage precedent, third iteration) | `git mv` → `formal/timescale_coupling/schemas/validity_tracking_schema_v1_2_SUPERSEDED.json`; regression contract added asserting its presence as the C1′ reproducibility anchor for all pre-v1.3 measurements |
| Pipeline: SCHEMA_VERSION → v1.3; ALLOWED_DOMAINS extended; two documented reclassifications | Done with inline notes citing the decision record in three places before effect (decision doc §Candidate A, v1.3 changelog, pipeline comments) — Q5 NO-GO trigger (a) discipline satisfied prospectively |
| Regression retarget + contract updates | Schema path/presence checks retargeted to v1.3 (+ new v1.2 SUPERSEDED presence check); Preisach/SMA lock contracts updated to `materials_science` with history comments recording the M10/M14 bind → M14b reclassification; F2-value persistence contract kept as a guard against accidental enum loss during retarget. **All contracts PASS, exit 0** |
| Handbook sync block version bump + note updates (C1″-forced) | Block `schema_version` → v1.3 (the mechanical contract *forced* this touch — the verification loop working as designed); bullet 4 stale "21 fixtures total" corrected to non-brittle phrasing including SMA (drift found during evaluation, fixed and marked); new bullet 5 records the domain extension + reclassifications + Candidate B deferral with TB1–TB3 |
| Living pointer fix in synthesis doc | M12 note's `formal/timescale_coupling/schemas/validity_tracking_schema_v1_2_SUPERSEDED.json` reference updated to version-agnostic phrasing (current governing file; _SUPERSEDED lineage). Historical decision records untouched per C1′ |

## Condition C1′ compliance statement (extended to v1.3)
- All pre-v1.3 artifacts — `formal/timescale_coupling/data/q4_m9_batch_results_v1_2.json`, `formal/timescale_coupling/data/q6_m10…`/`q6_m14` batch files, every gate measurement JSON through Q5 closeout — are **untouched** and remain reproducible against `validity_tracking_schema_v1_2_SUPERSEDED.json`, which stays in-repo under a regression presence contract.
- The two reclassifications (Preisach + SMA domain: interdisciplinary_synthesis → materials_science) were documented in three places before taking effect; the first v1.3-governed batch artifact is `formal/timescale_coupling/data/q6_m14b_batch_results_v1_3.json` (this commit).

## Measured state after enactment
- Batch re-run under v1.3: 22 fixtures, 20 extracted, exit 0; both materials classes emit `materials_science`; **content-gap census unchanged at 26** — reclassification touches labels, not placeholder fields, exactly as predicted in the decision record (ratio ≈5.3%, below the carried-forward 6% ceiling).
- Regression suite: all contracts PASS (count includes the new v1.2 SUPERSEDED presence check); link audit clean (147 resolved, 0 broken).

## What M14c did NOT do
No F1 enum change (Candidate B deferred with triggers TB1–TB3 — see decision record); no changes to GMM or explicit-delay class mappings; no relabeling of any pre-v1.3 artifact; no edits to historical decision records.

## Boundary statement
No SCAD theory claims advanced; Scenario B standing preserved. v1.3 corrects two descriptive labels against an explicitly rejected fit and adds one enum value on n=2 inspected evidence — it makes no claim about any physical material beyond the cited model literature.
