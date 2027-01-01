# Q5 M12 — Handbook + synthesis doc synced to enacted taxonomy, with mechanical verification (condition C1″)

**Purpose:** Close the recorded doc-vs-code drift risk: `docs/condition_failure_discovery_methodology_handbook.md` and `docs/cross_model_synthesis_condition_failure.md` still described the pre-Q3 five-category, two-branch world after three quarters of enacted changes. Per condition C1″ (`docs/q4_closeout_and_q5_gate.md` §4), the sync is *verified*, not just written — a regression contract now fails loudly if the docs and schema/code disagree. Boundary unchanged: Option A secondary track; no SCAD theory claims advanced; no docs/20 §2 OPEN designation converted.

## Method: dated prepended notes, originals preserved verbatim
Correction-logging discipline (established Q2 M4 W1 Condition 2) applied to both documents: the historical bodies are untouched; each carries a dated sync note at the top stating what has superseded it and where the authoritative state lives. No silent rewrites of Week 8–12 era records — the corpus's own audit trail depends on those originals remaining readable as written.

**Handbook sync note covers four enacted changes:**
1. Step 2B branch 3 (Q3 M6b) — memory-free population-level → direct transfer with domain-vocabulary substitution; body text still showing two branches is historical.
2. Feature-2 enum now seven values + unclassified under schema v1.2 (M9/M10) — including the handbook's own "emergent refinement category" (`transport_mediated_memory`) finally getting its schema counterpart, and `rate_independent_hysteresis_operator` from M7/M10. The novel-combination rule's "five established categories" phrase is explicitly superseded.
3. Rule-domain boundary (GMM algebraic state-response relation) — outside the two-feature rule's input domain; unclassified/unclassified + LOW flag, not forced into F1/F2.
4. Five new corpus rows since eight-variant coverage (Scheffer/TD-LEE/GMM/Brusselator/Preisach); 21 fixtures, all mappings regression-bound.

**Synthesis doc note** is a lighter pointer: historical capstone preserved; authoritative taxonomy = handbook sync note + `formal/timescale_coupling/schemas/validity_tracking_schema_v1_2_SUPERSEDED.json`; F3A park status cross-referenced to the M11 decision record.

## Mechanical verification (C1″) — six new regression contracts, suite now 38 checks all PASS exit 0
The handbook carries a machine-readable fenced block:

```sync_taxonomy_json
{"f2_enum": [...seven values + unclassified...], "step_2b_branches": 3, "schema_version": "validity-tracking/v1.2"}
```

Contracts bound to it: block present; parses as JSON; **F2 enum set-equal to BOTH schema v1.2 and pipeline `ALLOWED_NONLOC`** (three-way agreement — doc↔JSON↔code); branch count == 3; schema_version matches `SCHEMA_VERSION`; synthesis doc carries its dated note. Any future taxonomy change that forgets the handbook now fails the suite instead of drifting silently — this is the Q6 NO-GO trigger (a) ("handbook/schema doc-vs-code disagreement surviving a regression run") made structurally impossible to miss.

## What M12 did NOT do
No edits to historical body text; no new taxonomy content invented in the notes beyond what decision records already enacted (every claim traces to `e879b08`/`beef928`/`41ff477`/`2212fc1`/`e791b2e`); no schema or pipeline changes.

## Boundary statement
No SCAD theory claims advanced; Scenario B standing preserved. This is documentation-hygiene work binding three quarters of enacted decisions into the reference documents practitioners would actually read — it changes no classifications and makes no empirical claim about any model system.
