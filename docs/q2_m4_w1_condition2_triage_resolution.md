# Q2 M4 W1 — Gate Condition 2: predator-prey triage resolution + retroactive v2 test

**Purpose:** Resolve the `TODO(Q2 M4-M5 triage v2)` standing on TRIAGE_FEATURES'
`population_delay_dynamical_system` mapping before lock-in, per GO condition 2 of
`docs/q1_m3_quarterly_gate_decision.md`, then retroactively test the two-feature rule across all nine mapped classes.

---

## 1. The ambiguity

Two source statements pulled in opposite directions:

- `cross_model_synthesis_condition_failure.md` (Week 8 extension bullet): predator-prey maturation lag introduces
  "temporal nonlocality **analogous to Jansen-Rit implicit delays** but at ecological rather than cellular scale" —
  while the same sentence asserts "Feature 2 **explicit delay treatment** = interdisciplinary synthesis mandatory."
- `predator_prey_maturation_delay_transfer_assessment.md` §1/§2: maturation lag is an "**explicit distributed delay**
  representing biological developmental timescale… distinct from Jansen-Rit implicit-delay auxiliary variable architecture,"
  and the model "cannot be represented within FieldBridge… without introducing auxiliary variable chains approximating
  memory kernels per Jansen-Rit approach — losing essential explicit distributed delay feature."

## 2. Resolution (decisive, three independent grounds)

1. **Mathematical:** linearizing the stage-structured system around coexistence yields
   D(λ) = λ + d − e·c̄·N*·e^{−λτ} — a point-delay characteristic relation solvable via Lambert W, i.e., an explicit
   delay written *in the equation itself*. Jansen-Rit's "implicit" designation means the kernel is approximated by an
   auxiliary-variable chain inside smooth ODEs with no literal τ term; predator-prey has a literal τ.
2. **Source-doc primacy:** the dedicated assessment (the document whose whole job is this variant) states explicit-delay
  treatment twice, including the FieldBridge incompatibility argument that only makes sense for an explicit delay.
   The synthesis doc's "analogous" phrasing appears once and its own same-sentence Feature-2 clause agrees with the assessment.
3. **Ontological separation:** the JR analogy is sound at *Feature 1* (population collective behavior) — that is what it
   was probably meant for — but Feature 2 asks specifically about delay treatment, where the two differ categorically.

**Verdict: mapping locked as `("population", "explicit_delays")`** — which is also what TRIAGE_FEATURES already held;
the resolution converts a standing TODO into a documented decision rather than changing behavior. A dated resolution note
was prepended to the Week 8 bullet in the synthesis doc (original text preserved unedited, per cycle-4 correction-logging discipline).

## 3. Retroactive triage-v2 test across all nine mapped classes

Executable comparison of TRIAGE_FEATURES against expectations sourced from each class's assessment verdicts
(results: `docs/q2_m4_w1_triage_v2_retro_results.json`): **9/9 match, 0 mismatches.**

| Class | (ontological, nonlocality) | Domain | Predicted adaptation |
|---|---|---|---|
| smooth_conductance_based_ode | single_cell / none | neuroscience | direct transfer; biophysical reframing L1 |
| smooth_ode_geometric_abstraction | single_cell / none | neuroscience | direct transfer; geometric reinterpretation |
| smooth_bursting_ode | single_cell / none | neuroscience | direct transfer; exact polynomial drift |
| hybrid_discontinuous_system | single_cell / discrete_events | neuroscience | categorical exclusion from symbolic layer |
| population_mean_field_description | population / implicit_memory | neuroscience | semantic reframing; finite-size open question |
| implicit_delay_neural_mass | population / implicit_delay_architecture | neuroscience | interdisciplinary FDE + neurophysiology synthesis |
| explicit_delay_differential_equation | single_cell / explicit_delays | interdisciplinary_synthesis | DDE synthesis (Lang-Kobayashi precedent) |
| delayed_feedback_dynamical_system | single_cell / explicit_delays | engineering_physics | FDE theory mandatory; device-level ontology |
| population_delay_dynamical_system | **population / explicit_delays** ← resolved | biological_ecology | ecology + DDE bifurcation synthesis |

Two consistency observations recorded honestly: (a) the four delay-framework classes are exactly those whose assessments
demand functional-differential-equation integration — the rule's Feature-2 signal predicts framework necessity with no
exception in the tested set; (b) domain routing and triage features stay orthogonal by design (FHN-DDE is single-cell at
the ontological level yet routes to interdisciplinary_synthesis as a *domain* because delay theory must be synthesized).

## 4. Gate-condition status after this turn

- **Condition 1:** DONE with measured evidence (`q2_m4_w1_condition1_symbolic_audit_wiring.md`; gaps 25→20, ratio
  10.6%→5.4%, 6/6 surfaces wired).
- **Condition 2:** DONE — ambiguity resolved on three grounds, mapping locked with dated note, retroactive test 9/9 clean.

Remaining Q2 M4–M5 scope: quantum coherence timescale Feature-3 axes exploration (the one genuinely novel combination
flagged in the synthesis doc's boundary statement). Boundary unchanged: no docs/20 §2 OPEN designation is converted by any work here.
