# Q6 M14b — Schema v1.3 candidate decision record: Candidate A (materials domain value) ENACT; Candidate B (materials F1 row) DEFER

**Purpose:** Execute the queued evaluation that M13's recorded revisit condition anticipated (`docs/q5_m13_f3a_trigger_review_and_v1_3_evaluation.md` §2): with n≥2 assessed materials instances now in the corpus (Preisach, Q4 M10; SMA, Q6 M14 — both formulations directly inspected), decide enact-or-defer for Candidate A (dedicated `materials_science` domain_classification value) and Candidate B (dedicated materials ontological-description level / handbook Feature-1 materials row). Per the M8→M9 precedent, this decision record is committed BEFORE any enactment; v1.3 files are created only in a subsequent commit that cites it. Boundary unchanged: Option A secondary track; no SCAD theory claims advanced; no docs/20 §2 OPEN designation converted.

## Evidence status (the bar M13 recorded)
| Instance | Fixture | Formulation inspection | Corpus milestone |
|---|---|---|---|
| Classical Preisach operator | `preisach_hysteresis_operator` (`rate_independent_hysteresis_operator_class`) | Direct: relay hysteron R_{α,β} + continuous superposition; Preisach 1935 Z. Phys. 94:277–302 | Q4 M10 (`2212fc1`) |
| SMA internal-variable constitutive model | `sma_transformation_hysteresis` (`sma_internal_variable_hysteresis_ode`) | Direct: G(σ,T,Υ), Υ={ε_t, ε_p, β, ξ}; direction-switching Λ on sign of ξ̇; Xu/Solomou/Lagoudas arXiv:1812.10466 (Boyd–Lagoudas lineage) | Q6 M14 (`b639860`) |

n=2 with inspected provenance at both — the revisit condition M13 recorded is **satisfied**. Both instances currently carry `interdisciplinary_synthesis` domain labels that their own milestone docs describe as honest degradation ("no materials-science value exists in v1.2 … not silently added here").

## Candidate A — dedicated `materials_science` domain_classification value: **ENACT (as schema v1.3)**

**For:**
1. The revisit condition was written for exactly this trigger; deferring after satisfaction would be the silent-lapse pattern the project's lapse-detection discipline exists to prevent (cf. Q6 NO-GO trigger (d) for the F3A park — same governance spirit applied consistently).
2. Two corpus entries now wear a label their assessments explicitly rejected as a fit. The honest-degradation-then-fill pattern is precisely what v1.2 institutionalized (M8 decision → M9 enactment); running it again for domain_classification keeps one consistent mechanism instead of inventing a special case.
3. Enactment cost is proven-cheap and fully checklist-able (M9 precedent): schema file + SUPERSEDED lineage rename, `ALLOWED_DOMAINS` extension, two documented reclassifications, regression retarget, handbook sync-block version bump (which C1″ machinery *forces* — the verification loop working as designed).
4. Future M7-family instances (domain-wall pinning, glassy aging) would land correctly from day one instead of repeating the degradation note a third time.

**Alternatives considered and rejected:**
- *Map SMA → `engineering_physics` (existing value):* rejected — M7's verification explicitly corrected the device-physics framing for these families ("physical-device analogy does not survive"); re-mapping at the domain axis would resurrect exactly that rejected analogy, and Preisach (ferromagnetic hysteresis) is not engineering physics either. One consistent `materials_science` value covers both instances and future family members.
- *Keep `interdisciplinary_synthesis` and defer again:* rejected — with n=2 satisfied this becomes inertia-by-preference rather than evidence-gating; the degradation notes in DOMAIN_MAP would remain standing TODOs dressed as mappings.

**Enactment checklist (v1.3), per M9 template:**
- New `formal/timescale_coupling/schemas/validity_tracking_schema_v1_3.json`: domain enum += `materials_science`; changelog cites this decision record + M7/M10/M14 evidence docs; **no F2 or F1 enum changes** (scope discipline — v1.3 touches exactly one axis).
- `git mv` v1.2 file → `validity_tracking_schema_v1_2_SUPERSEDED.json` (lineage precedent, third iteration).
- Pipeline: `SCHEMA_VERSION` → `validity-tracking/v1.3`; `ALLOWED_DOMAINS` += `materials_science`; reclassify `rate_independent_hysteresis_operator_class` and `sma_internal_variable_hysteresis_ode` DOMAIN_MAP entries with inline documented-reclassification notes (Q5-trigger-(a) discipline: documented in decision record + changelog + code comment before effect).
- Regression suite: retarget schema path/presence checks (+ v1.2 SUPERSEDED presence), update Preisach/SMA lock contracts to `materials_science` with history comments; domain-enum agreement check auto-covers the new value via set comparison.
- Handbook sync block: `schema_version` → v1.3 (contract-forced); sync note gains a Q6 M14b bullet recording the domain extension + reclassifications; stale "21 fixtures total" prose in bullet 4 corrected to non-brittle phrasing including SMA (drift found during this evaluation — fixed here, marked).
- Living pointer fix: synthesis doc's M12 note references `formal/timescale_coupling/schemas/validity_tracking_schema_v1_2_SUPERSEDED.json` as authoritative-current; updated to version-agnostic phrasing (current governing file in `schemas/`; superseded versions retained with _SUPERSEDED suffix). Historical decision records are NOT touched (C1′ discipline — they describe what was true when written).

## Candidate B — dedicated materials ontological-description level: **DEFER, with recorded triggers**

**Against enacting now:**
1. **No functional consequence.** F1's job in the triage rule is routing (Step 2A vs Step 2B / novel-combination flag). A `materials` level would route identically to `population` — every materials class proceeds to Step 2B under either label. The change is label-honesty only, where Candidate A's was label-*accuracy* against an explicitly rejected fit.
2. **The compression is disclosed and working.** Both instances carry the documented schema-compression note (macroscopic response aggregated over microstructure/variants matches the collective-description definition); M7/M10/M14 each recorded it inline. Unlike the domain labels, nothing in the corpus currently *asserts* population-level statistical mechanics for these classes — it discloses an approximation.
3. **Blast radius is real and lands on fresh work.** Enacting B means: new F1 enum value, re-reclassifying two locked contracts a second time within one quarter (contract churn that erodes their signal value), Step 2B routing text amendments, and editing the handbook Feature-1 table that M12 *just* synced — for zero routing gain.

**Revisit triggers (any ONE suffices; recorded so this defer cannot silently become permanent):**
- **TB1:** a third materials-family instance arrives whose collective description genuinely does not fit the population-compression reading (e.g., single-defect or domain-wall models where "population" would actively mislead);
- **TB2:** F1 gains behavioral/routing consequences that make the single-cell-vs-collective distinction operative for materials classes (then the label starts doing work and must be right);
- **TB3:** the handbook Feature-1 table is reopened for other evidenced edits — Candidate B then rides along at near-zero marginal cost instead of paying its own churn toll.

## What this decision does NOT do
No F2 enum changes; no F1 enum changes; GMM stays `interdisciplinary_synthesis` (genuinely cross-domain per M6b) and the explicit-delay class keeps its existing mapping — v1.3 reclassifies exactly two entries, both materials-operator classes. No pre-v1.3 artifact is relabeled: `formal/timescale_coupling/data/q4_m9_batch_results_v1_2.json`, `formal/timescale_coupling/data/q6_m10…`/`q6_m14` batch files and all earlier gate measurements remain v1.2-governed, unrelabeled, and reproducible against the SUPERSEDED file (condition C1′ extended to v1.3).

## Boundary statement
No SCAD theory claims advanced; Scenario B standing preserved. This is taxonomy governance for a methodology corpus — it changes two descriptive labels and adds one enum value; it makes no claim about any physical material beyond the cited model literature.
