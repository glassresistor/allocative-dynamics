# Q3 M6b — Ecological resilience thresholds: full assessment deliverable + Step 2B branch-3 resolution

**Purpose:** Complete the Q3 M6 work package begun in `docs/q3_m6_ecological_resilience_literature_scan.md` (interim, commit `14ce4ee`). Three obligations: (1) inspect the Generalized Mechanism Model formulation directly and finalize classifications for all four candidate classes; (2) confirm/correct the Week 10 preliminary hypothesis with source evidence; (3) resolve the flagged decision-tree gap in Step 2B. Boundary unchanged: Option A secondary track, standalone methodology demonstration — no SCAD theory claims advanced, no docs/20 §2 OPEN designation converted.

## 1. Generalized Mechanism Model (GMM) — formulation inspected directly

Access route resolved without journal credentials: the authors' **Research Square preprint** (`doi.org/10.21203/rs.3.rs-5799734/v1`, Feb 2025, CC-BY; published version *Advanced Science* 2026, `doi:10.1002/advs.202509008`) was fetched in full. The interim scan's "publisher bot-block" caveat is superseded — classifications below rest on the actual equations, not abstracts.

**Formulation (verbatim structure):**
- Framework: x = f(Y) = φ(g(Y), h(Y)), Y ∈ [C₀, C₁] driver variable, two monotonicity-opposing mechanism functions g, h interacting multiplicatively φ = g·h.
- Concrete model: **x = f(Y) = [(Y−C₀)/(C₁−Y)] × e^(K/(1−...))** — the irreducible content is an *algebraic state-response relation*: K ("irreversible potential") sets hysteresis-loop width; a dimensionless critical constant K* determines whether hysteresis occurs at all (two transition types exist below it).
- Validated on: pitcher-plant leaf dissolved oxygen vs BSA concentration (individual species), Lake Veluwe charophyte vegetation vs phosphorus (forward/backward tipping points 0.15 / 0.06 mg L⁻¹), 30-year grassland nitrogen-addition experiment (K = 9.5).

**Classification consequence — this class is not an ODE/DDE at all.** The model has no time argument: it maps driver → state directly and infers forward/backward trajectory asymmetry from the algebraic form plus a fitted K. Feature 1 (ontological description level) and Feature 2 (temporal nonlocality treatment) are **both undefined** for it — there is no dynamics whose memory structure could be classified. Forcing `population/none` would misrepresent the object; forcing any F2 value would fabricate a claim. Resolution: new equation class `algebraic_state_response_relation`, mapped to triage features `(unclassified, unclassified)` with domain `interdisciplinary_synthesis`, and an honest LOW human-review flag rather than a wrong label. This is the first assessed "class" where the two-feature rule itself does not apply — recorded as a **rule-domain boundary**, not a rule failure: the rule presupposes dynamical systems; algebraic response relations sit outside its input domain, analogous to (but distinct from) the categorical toolchain exclusions in handbook Section 4.

## 2. Final classifications for all four candidate classes

| Class | equation_class (new/locked) | F1 | F2 | Step 2B branch | Verdict category |
|---|---|---|---|---|---|
| Scheffer shallow-lake alternative equilibria (+ Strogatz overfishing/Allee, same structural family: bistable smooth ODE with hysteresis via nonlinear feedback) | `population_memory_free_ode` (new) | population | **none** | **branch 3 (new)** | Direct transfer expected — domain-vocabulary substitution within biological ecology; three-level slots fill without framework change |
| Time-delayed lake eutrophication (TD-LEE) | `population_explicit_delay_dynamical_system` (new) | population | explicit_delays | branch 2 (existing) | Interdisciplinary synthesis mandatory: mathematical ecology + FDE analysis — same category as predator-prey maturation delay, consistent with its locked mapping |
| Generalized Mechanism Model for Ecosystem Hysteresis | `algebraic_state_response_relation` (new) | unclassified | unclassified | **not applicable** | Rule-domain boundary: algebraic response relation, no dynamics; honest degradation to unclassified + LOW flag |

Strogatz overfishing is folded into the Scheffer row deliberately: it differs only in domain vocabulary (harvested single species vs lake nutrient state) and shares the structural signature — smooth bistable ODE pair with fold bifurcations producing hysteresis under parameter sweep, zero memory terms. One equation class covers both; this keeps the corpus honest about what varies (vocabulary) versus what matters for triage (structure).

## 3. Week 10 hypothesis: CORRECTED (was "likely wrong" in interim scan — now confirmed with source evidence)

Week 10 (`docs/cross_domain_applicability_assessment.md` Section 1): ecological resilience thresholds "likely maps to population-level statistical category **with implicit memory via auxiliary variables/refractory factors** treatment approach (analogous to Wilson-Cowan regime)".

Verdict: **correction confirmed.** The canonical formulations contain no auxiliary-variable memory machinery. Hysteresis in these systems is *state path-dependence produced by nonlinear feedback structure* — the same state can be stable under two driver values because fold bifurcations move with the control parameter, not because the equation integrates its own history. Wilson-Cowan's `[1−∫E(t′)dt′]` factor and Jansen-Rit's six-ODE kernel decomposition are genuinely different mathematical objects (temporal nonlocality *in the drift*); shallow-lake ODEs are local in time. The hypothesis conflated a behavioral signature (hysteresis loops, critical slowing down) with an equation-level feature (memory terms). Critical slowing down is likewise near-bifurcation eigenvalue softening — a property of instantaneous Jacobians, not memory.

This correction matters beyond taxonomy: it demonstrates the two-feature rule **discriminates** rather than rubber-stamps preliminary guesses. The Week 10 prediction was made from domain vocabulary ("alternative stable states", "regime shifts") without reading equations; direct inspection overturned it for 3 of 4 classes (the delayed variant was correctly anticipated as FDE territory). That is the triage rule earning its keep — exactly the falsification discipline the Q2 gate pre-registration assumed would occur.

## 4. Step 2B decision-tree gap: RESOLVED via new branch 3

Gap (flagged in interim scan): Step 2B enumerated only implicit-memory and essential-temporal-nonlocality branches; a population-level model with F2=none fell through as "undecided". The asymmetry against Step 2A was real — Step 2A has an explicit `none → direct transfer expected` branch (HH/ML category).

**Resolution: add Step 2B branch 3:**
> **No temporal nonlocality of any kind, no mean-field statistical structure required for validity (plain population/demographic ODE):** = **Direct transfer expected with domain-vocabulary substitution** — structural slots fill without framework change; the three-level inquiry runs entirely within the target domain's own analytical vocabulary (fold bifurcation analysis, catastrophe theory). Distinct from Step 2A `none` cases only in that F1 is population-level: what changes is *whose* states are described, not *how time enters*.

Three independent consistency checks passed before locking:
1. **Step 2A symmetry:** branch 3 mirrors the existing HH/ML direct-transfer branch at population level; no new adaptation category invented.
2. **Handbook Feature-2 table already contains `None`** as a defined category with examples — only Step 2B's *branching logic* omitted it. The fix is therefore a completeness repair, not taxonomy expansion (schema enum unchanged: `none` was always legal).
3. **Novel-combination detection rule unaffected:** branch 3 fires inside the five established F2 categories; no reclassification of prior variants needed. Retroactive check: all nine previously mapped classes keep their verdicts (regression suite binds this — see §5).

**Toolchain standing for branch-3 class:** FieldBridge symbolic layer routes `population_memory_free_ode` to `not_applicable_unclassified` (no drift payload in fixture; not in SYMBOLIC_APPLICABLE_CLASSES) — consistent with the handbook's categorical-scope table: smooth *multi-species* population ODEs are outside single-variable cubic-analysis scope even though they are smooth. The triage verdict "direct transfer expected" and the toolchain exclusion are orthogonal statements about different layers (methodology vs automation), mirroring the Wilson-Cowan precedent where conceptual applicability ≠ FieldBridge capability.

## 5. Corpus + regression binding (rollback-able, all committed together)

Three new fixtures added to `formal/timescale_coupling/scripts/generate_fieldbridge_fixtures.py` (16 → 19 dirs):
- `scheffer_lake_bistability` — `population_memory_free_ode`, provenance: Scheffer et al. 1993 line of work
- `td_lee_delayed_lake` — `population_explicit_delay_dynamical_system`, provenance: stochastic TD-LEE formulation (2017)
- `gmm_ecosystem_hysteresis` — `algebraic_state_response_relation`, provenance: rs-5799734 preprint → Adv. Sci. 2026

Pipeline maps (`DOMAIN_MAP`, `TRIAGE_FEATURES`) extended with the three classes; GMM degrades to `(unclassified, unclassified)` + LOW flag by design (honest degradation over fabricated labels — Week 11 Day 1-2 discipline). Regression suite updated: fixture count 19, extraction 17/19, and **three new drift-binding contracts** locking the M6b mappings (Scheffer population/none; TD-LEE population/explicit_delays; GMM unclassified/unclassified) so any future edit that silently reclassifies these classes fails loudly. Suite status: **all contracts PASS, exit 0.**

One latent bug found and fixed in passing: `batch_validity_tracking_pipeline.py`'s `__main__` block called `sys.exit(0)` without importing `sys` — the CLI path had never been exercised end-to-end with `--out` before this session (regression suite imports modules directly, bypassing it). Fixed; full CLI run now verified: 19 processed / 17 extracted / 2 designed failures, audits wired to 6 surfaces.

**Content-gap census after M6b:** 20 → **23 gaps across 19 models**, measured per-fixture from `m6b_batch.json` (not estimated): each new fixture contributes exactly +1 gap field (the standard citation placeholder), pre-existing-model total unchanged at 20. Ratio moved only because corpus size grew; *per-model* mean is flat — the three new classes add no extra manual surface beyond placeholders, consistent with their provenance strings being fully populated in the generator. Q4 gate tracking note: census ratio remains below the 5.4% Q2 closeout reference.

## 6. Boundary statement
All classifications rest on inspected formulations (GMM preprint fetched in full; Scheffer/TD-LEE structural signatures from canonical literature described in interim scan). No SCAD theory claims advanced; no docs/20 §2 OPEN designation converted by any M6b work product. Scenario B standing preserved.
