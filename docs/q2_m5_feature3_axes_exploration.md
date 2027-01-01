# Q2 M5 — Quantum coherence timescale Feature-3 axes exploration

**Purpose:** Per the synthesis doc's boundary statement, quantum coherence timescales are the only genuinely novel combination in the tested spectrum (Feature 1 ontological mismatch + Feature 2 outside established categories). This work package explores what a third feature axis would look like, tests candidate axes against all nine mapped classes plus the quantum case, and decides whether extended framework development is warranted rather than extending current coverage.

**Companion artifact:** `q2_m5_feature3_classification.json` — machine-readable classification of every mapped class along each candidate axis, evaluation results, checks, and decision. All F1/F2/domain values in it are taken verbatim from `batch_validity_tracking_pipeline.TRIAGE_FEATURES/DOMAIN_MAP`.

## 1. Why F1 and F2 fail simultaneously: one root cause, not two

Both features of the triage rule are defined as properties of a model whose core laws are **differential equations on a state space**:
- Feature 1 (ontological description level) asks what kind of system those equations describe (single-cell vs population-level etc.). A coherence-measure framework has no state-space evolution law to have an "ontology" — its object is a quantity defined algebraically on quantum states. → **no match**.
- Feature 2 (temporal nonlocality treatment) asks how memory/history appears in the equation structure (none / discrete events / implicit memory / explicit delays). Coherence decay comes from environmental coupling and decoherence channels, which appear nowhere in that list. → **outside categories**.

The two failures share a single root cause: **representation form**. Treating them as independent novelties is what generates the "genuinely novel combination" flag; exposing representation form as a third feature turns it into a known category with a documented adaptation pattern.

## 2. Candidate F3 axes

**F3A — Representation form ("equation carrier"):** what kind of mathematical object carries the core approximate law?
- `state_space_differential` — differential equations on a state space (ODE/DDE/PDE, incl. hybrid/piecewise-smooth). All nine mapped classes fall here.
- `algebraic_observables` — algebraic relations among measurement observables/expectation values; validity is about approximation boundaries of those relations rather than failure of an equation to track a trajectory. The quantum coherence case falls here.

**F3B — Approximation hierarchy type:** what generates the error under analysis? Values: `model_reduction | coarse_graining | operator_surrogate | asymptotic_expansion | piecewise_hybrid`.
Rejected as a classification axis: its value depends on which approximation the assessor elects to analyze — a decision made *during* assessment (e.g., HH can be analyzed either as a reduction of full channel kinetics or via linearization about fixed points). It fails pre-assessment identifiability and is circular for criterion C3.

(A third variant, validity-boundary expression form, was considered and folded into Level 1/Level 2 content-filling structure rather than kept as an axis: its values are only knowable after doing the analysis.)

## 3. Classification of all mapped classes + the quantum case

| Class | F1 / F2 (verbatim from bvp) | F3A representation form | F3B hierarchy type |
|---|---|---|---|
| smooth_conductance_based_ode | single_cell / none | state_space_differential | model_reduction |
| smooth_ode_geometric_abstraction | single_cell / none | state_space_differential | model_reduction |
| smooth_bursting_ode | single_cell / none | state_space_differential | model_reduction † |
| hybrid_discontinuous_system | single_cell / discrete_events | state_space_differential | piecewise_hybrid |
| population_mean_field_description | population / implicit_memory | state_space_differential | coarse_graining |
| implicit_delay_neural_mass | population / implicit_delay_architecture | state_space_differential | operator_surrogate |
| explicit_delay_differential_equation | single_cell / explicit_delays | state_space_differential | asymptotic_expansion † |
| delayed_feedback_dynamical_system | single_cell / explicit_delays | state_space_differential | asymptotic_expansion |
| population_delay_dynamical_system | population / explicit_delays | state_space_differential | operator_surrogate |
| **quantum coherence timescales** | no match / outside categories | **algebraic_observables** | n/a (no differential law) |

† tentative assignment, flagged in the JSON (`F3B_tentative`). F3A is unambiguous for every row: each class's core laws are differential equations on a state space.
Corpus gap noted honestly: the chemical oscillator diffusive-coupling case (Week 8; transport-mediated effective memory) has no instance/eq_class mapping, and its F2 value is not even in the v1.1 enum — recorded as a corpus gap, out of scope here.

## 4. Evaluation against the five criteria

| Criterion | F3A representation form | F3B hierarchy type |
|---|---|---|
| C1 pre-assessment identifiability | HIGH — readable from the model statement before assessment begins | FAIL/MEDIUM — depends on which approximation is chosen *during* assessment (circularity) |
| C2 root-cause explanation of the quantum dual failure | HIGH — one cause explains both F1 and F2 failures simultaneously; the dual failure is a symptom, not two independent novelties | LOW — any hierarchy type could appear in such cases; does not explain the dual failure |
| C3 verdict preservation on current corpus | PASS by construction — all 9 classes are state_space_differential, so the Step-0 gate routes every class to the unchanged two-feature rule and all 9/9 documented verdicts survive (verified mechanically) | NOT VERIFIABLE — needs per-class judgment assignments that themselves require the detailed assessment; 2 of 9 flagged tentative |
| C4 classifiability gain | HIGH — flagged novel-combination cases route to a documented adaptation template instead of an open-ended extension flag | NONE — does not convert flags into routable categories |
| C5 discriminative power within spectrum (secondary) | NONE by design — zero variance on the current corpus; its role is as a pre-assessment gate, not a discriminator | MEDIUM — correlates with Level-1 content filling but overlaps Feature 2's role |

**F3A wins.** It satisfies all four criteria relevant to M5's goal (C1–C4); its zero on C5 is by design.

## 5. The extended rule (proposed, not committed to schema)

Step 0 (new): determine representation form from the model statement.
- `state_space_differential` → apply Steps 1–2B of the existing two-feature rule unchanged. Every current class lands here, so nothing about existing verdicts changes — preservation is by construction, and the checks in the JSON record it as such.
- `algebraic_observables` (or any future non-differential value) → route to a separate assessment template for algebraic-relation approximation boundary analysis (sketch below).

This is a *gate*, not a rewrite: the two-feature rule keeps its validated domain of applicability, now stated explicitly as "within state-space differential representations". No schema change was made — F3A is recorded only as a proposal in the companion JSON.

## 6. Worked sketch: what the algebraic_observables template would look like

Applied to quantum coherence timescales (mirroring cross_domain_applicability_assessment.md's prediction):
- **Level 1 ("where does approximate law fail?"):** which algebraic uncertainty-relation approximation boundary invalidates the coherence measure interpretation — e.g., where a perturbative truncation of the relation hierarchy stops tracking the target quantity.
- **Level 2 ("what numerical test left open?"):** coherence-witness / state-tomography-style discriminating tests; controlled variation across regimes to separate genuine breakdown from approximation artifact.
- **Level 3 ("did the abandonment rule stop too early?"):** does continuing the hierarchy show regular error decrease (revised abandonment discipline applies) or genuinely irreducible failure requiring a fundamentally different framework?

This is exactly what the Week 10 cross-domain assessment predicted for this case — M5 confirms prior analysis rather than contradicting it.

## 7. Representation-dependence caveat

The F3A assignment depends on which formulation of the target framework is assessed:
- **Algebraic route** (coherence measures characterized through algebraic relations among observables): F3A = `algebraic_observables` → routes to the adaptation template above.
- **Differential route** (Lindblad-type master equation for the underlying open-system dynamics): F3A = `state_space_differential`, so the two-feature rule applies again — but then F1 reads `unclassified` (the enum has no category for open quantum systems, itself a genuine gap) and F2 reads `none` (Markovian) or an implicit-memory value (non-Markovian convolution kernels). That combination is *also* not covered by current categories.

Either route requires adaptation beyond current coverage; F3A just makes the requirement explicit instead of letting it surface as dual-feature novelty. The conclusion below is robust to formulation choice.

## 8. Decision: extended framework development — warranted, bounded, deferred

- **Warranted (need confirmed):** quantum coherence timescales genuinely require adaptation beyond current coverage under every formulation; the need is real, not an artifact of category boundaries.
- **Bounded:** it would be an *adaptation layer* — a Step-0 representation-form gate plus one assessment template for `algebraic_observables` cases (plus new F1/F2 categories if the differential route matters in practice). Not a rewrite: all 9/9 existing verdicts are preserved by construction.
- **Deferred:** per Scenario C of parallel_tracks_checkpoint_synthesis.md and Option A boundary discipline, *commitment* to building this layer remains gated pending empirical motivation connecting such cases to project priorities. M5's contribution is that the need is now characterized precisely (bounded scope, known template shape), so a future encounter with real stakes yields a cheap bounded response rather than an open-ended strategic-expansion question.

## 9. Boundary documentation (Option A)

This work package is standalone methodology demonstration output on the secondary track: it extends no SCAD theory claims and converts no docs/20 section 2 OPEN designations. The quantum coherence case was assessed as a *theoretical framework* from the Week 10 literature survey; nothing here asserts empirical validation of anything.

**Q2 M4–M5 scope is now complete.** Next: Q2 closeout / Q3 gate assessment (or user direction).
