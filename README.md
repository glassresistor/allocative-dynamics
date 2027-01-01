# Allocative Dynamics (SCAD): A Structural Theory of Cellular Intelligence

**What is this?** A formal theory of how goal-directed behavior (*drive*) and self-modeling arise in embodied systems — built from a Lean-verified algebraic core under stated empirical premises, instantiated as a hypothesized mechanism (microtubule lattice with MAP eligibility traces), and yielding a structural diagnosis of why flat neural networks lack shared-timescale nesting. It also proposes an architecture class — **Nested Self-Modeling Networks (NSN)** — that would not fail to scale for this reason.

**Two names, used consistently:** the biological theory is **SCAD — Scaled Cellular Allocative Dynamics**; its information-science extension is **SCAD+**; its architecture class is **NSN**. Syntheses: docs/20 (biological), docs/21 (SCAD+/NSN).

> **Naming convention introduced here (Dec 30).** Sections and theories are led by *names*, with numeric identifiers kept as ledger-compatible aliases — the extractor (`scripts/build_claims.py`) parses glyphs next to N-ids, so numbers stay but never lead a heading. The full map lives in `docs/REWRITE_PLAN_AND_NAMING_MAP_DRAFT.md`. Status is tagged inline everywhere using four labels: **[ASSUMED]** (premise/postulate), **[PROVEN given premises]** (theorem under stated assumptions), **[VERIFIED in simulation]** (mechanism-level only), **[OPEN measurement]** (designated test). What we assume vs what we prove gets its own section below — nothing hides inside a proof.

---

## The long view — bodies rotate, cells remember

Life began with a conjunction: noise-driven candidate generation plus retrospective scoring against an environment that persists regardless of any single candidate. Without both, the loop budget α isn't small — it's *undefined*; there is no loop to budget. And the first allocator was already a self: a cell had to score its own actions against outcomes **it** could not fully determine, which means representing something like "this is me acting on this body." Theorem I says that self-referential scoring converges to a stable fixed point — so persistence of self is older than neurons. Nesting never created intelligence; it composed units that already had it (the Asgard archaea record confirms the order: cellular complexity accumulated ~2 billion years before any larger body existed).

Experientially, from inside one organism's day: you act; your body does something slightly different (the gap G > 0, floored by logic because you are part of what you control); you don't predict whether it worked — you look back and score yourself against it. The update lands only on the route you actually took, gated by a decaying eligibility trace. Three things follow as structure, not philosophy: **the self is the fixed point** (a nonempty basin — you fail and still keep trying); **drive lives in the unclosable gap**; and **skill is conditioning inside a budget**, because practice doesn't add speed, it lowers κ.

Then bodies die, dissolve, and rotate — and memory still has somewhere to go: through substrate continuity plus circuit availability, complex organisms routinely outlive the bodies that learned ([docs/43](docs/43_life_cycle_narrative.md), with Study 5's falsification of the strongest form recorded there).

---

## The theory in five minutes — named sections

### The Loop (the unit)
A cell isn't a machine being controlled from above — it runs one composite operator, **𝒰 = Eval ∘ Sample ∘ Integrate**, on its cytoskeleton: integrate signals across the lattice → sample *one* candidate response out of noise → evaluate *retrospectively* against what the world actually did, not against a prediction. Memory is cheap and local: recently-used pathways carry decaying marks (eligibility traces), so learning lands where it just mattered and fades where it didn't ([docs/20](docs/20_scad_theory.md)). The canonical five moves — SENSE → PROPOSE → ACT & WATCH → SCORE → LEARN & FORGET — are stated once in docs/20 §1. That loop has three ingredients flat neural networks lack: an independent substrate that pushes back, path-dependent memory, and outcome-based rather than target-based scoring **[ASSUMED as a mechanism; the diagnosis is structurally clean but empirically untested as a whole]**.

### Fixed points, basins, and why concavity matters (plain version)
The self-map update is damped gradient ascent on the evaluation score E: Φ(z)=(1−ξ)z+η∇E(z). A **fixed point** z* satisfies Φ(z*)=z*: acting with that self-model and scoring against real outcomes produces no net correction. Its **basin** is all starting states whose iterates eventually return to z*; a large basin means the system can absorb noise or perturbation without losing its self-description. Concavity of E (strict, bounded curvature) is assumed because it makes the score landscape a smooth hill: −∇²E has positive eigenvalues μ_i, so Jacobian eigenvalues are 1−ξ−ημ_i and η<(2−ξ)/μmax keeps them in the unit interval → contraction. A **convex** E turns the hill into a valley; damped gradient ascent then tends to move away from interior minima or hit boundaries (no uniform stability bound). A **linear slope** has zero curvature: with ξ>0 it still contracts toward z*=(η/ξ)b, but without damping it drifts forever and κ/rate formulas degenerate. *(Explanatory restatement of Theorem I’s premises; no new claim.)*

### Why nesting could work — and exactly what's proven
A neuron (~10 µm) already runs that loop complete on its own **[ASSUMED prior P1: dendritic computation, not a theorem here]**. Organs are the same unit nested inside itself. If each level's environment changes on precisely the timescale ratio k that scales its own loop time, those factors cancel and the tracking budget α = τ_env/τ_loop is *identical at every level* — quality composes across scales instead of washing out **[PROVEN given premises: Lean-verified algebra under P3]**. Whether biology satisfies P3 (self-similar timescales) is **[OPEN measurement]** — the designated test, with zero direct τ_env/τ_loop measurements published anywhere yet ([docs/17](docs/17_variable_k_and_kappa_by_scale.md)).

### The Two Walls
Scale-invariance is necessary but *not sufficient* for quality at depth. If timescale ratios drift even slightly per level, α decays to a **finite critical depth** where the loop stops (wall: *loop-stops*, W1); if convergence conditioning κ grows past a threshold with depth, adaptation time blows up before any wall does (wall: *quality*, W2) **[PROVEN given premises + simulated]**. Both are quantified and falsifiable — they say what would have to be true for nesting to work ([docs/17](docs/17_variable_k_and_kappa_by_scale.md)). A third wall (*plant*, W3) is a developmental floor; a fourth (*timing-gate*, W4) makes mistimed discrete decisions fail rather than degrade.

### Multiplexing: one allocator, or many?
A unit runs not one loop but a *family* of them on shared substrate **[ASSUMED postulate P6, Dec 30]**. The family's parallelism is priced by interference-driven conditioning, not budget: for M≥2 co-hosted loops (one loop is always κ=1), κ(M,c)=((1−c)+cM)/(1−c); the critical-overlap curve is c_c(M)=(κ_crit−1)/(M+κ_crit−1) — at baseline budget α₀=5: unlimited if disjoint, 7 at 30% overlap, 3 at 50%, **one** at 80%. Disjoint multiplexing is free (N6's tag-overlap bound in hard form); slow-tracking levels host far more than fast ones ([docs/20](docs/20_scad_theory.md) §2; `formal/scad_multiplexing.py`).

### The Negentropy Ledger
A self-model persists when both feasibility conditions hold; budget-side W2 is ρ*^α₀ < ε_floor, and the injection condition must be dimension-corrected for norm basins: the per-coordinate form s² < ε_floor²(1−ρ*²) is necessary but not sufficient in d>1 (conservative bound: divide by d or use a chi-square quantile). The two walls are complementary — a system can have all the time it needs and still fail to hold its self-model because noise injects faster than contraction removes order. Given P3, both conditions are identical in form at every nesting level: timescale self-similarity makes *thermodynamic feasibility itself* scale-invariant **[PROVEN algebraically given premises; margin measured by Monte Carlo]** (`formal/scad_negentropy_ledger.py`, `scad_ledger_shock_test.py`: persistence after a noise shock tracks the ledger margin monotonically, 79%→17%).

### Why flat AI doesn't scale (per this theory)
A transformer's layers are depth without nesting: no shared-timescale structure to cancel, no independent dynamics pushing back, no path memory, learning scored against targets rather than consequences. "Deeper" in a flat stack is not the same axis as "bigger nest" **[ASSUMED diagnosis; structurally clean, empirically untested as a whole]** ([docs/07](docs/07_scaling_and_nn_failure.md)).
---

## The math in one block — every statement tagged

**1 · The Loop.** 𝒰 = Eval ∘ Sample ∘ Integrate; τ_loop = 2L/v + t_s; α = τ_env/τ_loop. One candidate sampled from noise, scored *retrospectively* against outcomes on a body whose dynamics the controller cannot fully determine **[STRUCTURAL DEFINITION]**; timing verified in simulation; biological substrate hypothesized. The loop only runs when α > 1 — one external data point (galactose-depletion separation at the threshold) but still an empirical premise **[ASSUMED, P4]** ([docs/08](docs/08_microtubules_maps_retrospective.md), [docs/36](docs/36_scad_galactose_alpha_analysis.md)).

**2 · The Trace.** M_i ← βM_{i−1} − νM_i, 0 < β,ν < 1: recently-used pathways carry a decaying, forward-propagating tag; updates fire where the trace fired and nowhere else **[VERIFIED in simulation — mechanism level only]**; traveling-wave solutions confirmed in `digital_maps.py`; in-vivo implementation unproven ([docs/09](docs/09_trace_propagation.md)).

**3 · The Score.** ΔI = ½ln(1+ρ²·SNR) > 0: scoring against outcomes carries strictly more information than scoring against predictions in correlated environments **[PROVEN algebraically; standard Gaussian-channel mutual information applied as a design principle — not a novel theorem]** ([docs/41](docs/41_misc_complaints.md) Part D).

**4 · The Nesting Identity.** τ_n = k^nτ₀, τ_env,n = k^nτ_env,0 ⟹ α_n = α₀: the k^n cancels **[PROVEN given P3 — Lean-verified algebra]**; P3 itself is **[OPEN measurement]** ([docs/17](docs/17_variable_k_and_kappa_by_scale.md)).

**5 · The Minimal Form (new).** Everything above reduces to three numbers per level {α_n, κ_n, m_i} and five checks, unified by one scalar Q(α,κ) = 1 − ρ*^α with ρ* = (1−ξ)(κ−1)/(κ+1): W1 ⟺ Q=0; W2 ⟺ residual ≥ ε_floor. Reproduces docs/17's tables exactly **[PROVEN algebraically + numerically verified]** ([docs/58](docs/58_scad_minimal_formulation.md); `formal/scad_minimal_formulation.py`).

**What follows from the five.** Drive becomes locatable where the body's dynamics outrun the controller (the irreducible gap); interference between memories is bounded by tag overlap — and now provably prices multiplexing; consolidation cost scales with shared-weight structure; flat depth fails because there is nothing for k^n to cancel. Derivations live in [docs/07](docs/07_scaling_and_nn_failure.md).

**Where a skeptic should push first.** Two effective constants (β, ν) and one premise (P3) carry most of the weight; neither constant has been measured independently of simulation, and P3 is untested in biology. The quantum sampling coordinate p_A is flagged internally as the most likely place to be wrong in a way that matters — not because coherence magic is claimed, but because whether single tunneling events contribute functionally at all is unsettled ([docs/32](docs/32_honest_summary.md) §5B). Those are designated measurements — not rhetorical defenses.

---

## What we assume vs what we prove (read this before citing anything)

| Status | Items |
|:---|:---|
| **[ASSUMED]** postulates/premises | P1 cell/neuron is already a complete allocator · P2 organs are nested units · **P3 self-similar timescales** (the load-bearing one) · P4 concave evaluation + α₀>1 · P5 one noisy event per cycle, never sustained coherence · **P6 multiplexing priced by conditioning** |
| **[PROVEN given premises]** theorems | U3.1 scale invariance α_n=α₀ (Lean 4) · Theorem I self-model existence/stability under concavity · Theorem III basin + tension · Theorem C rate hierarchy · U5 information bonus ΔI · κ_crit closed form and critical-depth walls (docs/17) |
| **[VERIFIED in simulation]** mechanism level only | N3 traveling eligibility trace · N6 path-gated plasticity bounds interference (disjoint routes; partial-overlap question open per Study 6) · basin robustness measurements (Approaches F/G/shock test) · digital_maps demos with their stated limits |
| **[OPEN measurement]** designated tests | P3's m_i ≈ 1 across adjacent levels (zero direct data anywhere yet) · α ≥ 1 in biology beyond one dataset · U6 sampling-vs-computation discriminator (wet-lab blocked; sensitivity analysis done) · c_c(M) gluing-failure curve predicted by the sheaf note, untested |
| **[FALSIFIED as claimed]** demoted or killed by their own rules | drive-in-the-gap in its original strong form (threshold located at model scale instead); path-gated protection "by construction" across body rotations (Study 5) — weakened claim survives; free-energy bridge (failed pre-registered test, dropped without reinterpretation) |

Full ledger with verdicts: [docs/37](docs/37_external_evidence_log.md) · notation ownership: [docs/42](docs/42_notation_and_status.md) · running study log: [docs/45](docs/45_bookkeeping.md).

---

## The demo worth your time — with its limits stated

`digital_maps.py` (runs in under a second, deterministic): after learning task A on one path then B on another, **path-gated local updates retain A at 100% vs 30% for global updates**. Read it as a demonstration that locality alone blocks interference *when routes are separable* — not forgetting solved: tasks here occupy disjoint paths by construction, and Study 5 falsified the stronger claim across body rotations ([docs/43](docs/43_life_cycle_narrative.md) §5).

## At a glance

1. **How?** Local models + curiosity-driven research; one person directing AI tools for formalization/simulation/checking — authorship of every claim and kill criterion retained by the human ([docs/32](docs/32_honest_summary.md)).
2. **Core theory in one paragraph:** a cell is a goal-seeking resource-allocation loop scored against outcomes on an unmodelable body; nesting composes those loops with quality preserved when timescales self-similate; two walls (budget, conditioning) plus injection-side noise feasibility say exactly where each fails — and every claim ships with its kill criterion.
3. **Why it matters:** intelligence-scaling becomes a measurement problem with named failure modes, one cheap decisive experiment available now, and a theorem-backed spec of what scaling networks would need that flat ones lack.
4. **Results & meta-analysis:** plain-language scoreboard in §"The math in one block" tags above; falsification studies logged in docs/37/docs/45.
5. **Next steps:** P3 outreach (macro physiological anchors added to OUTREACH_DRAFT.md), Study 22b corrected FW scheme formalization, c_c(M) gluing test, synthetic three-clause persistence testbed beyond clause (c).

## Document index — reading paths

- **Start here:** this README → [docs/01](docs/01_public_story.md) (~6 min story) → [docs/32](docs/32_honest_summary.md) §5B (skeptic's entry point).
- **Theory & math:** docs/20 (synthesis), docs/58 (minimal form), docs/07, docs/17, docs/42.
- **New Dec 30 drafts:** `draft_canonical_cycle_walkthrough.md` · `draft_scad_simplification_and_scale_extensions.md` · `draft_negative_entropy_and_self_models_DRAFT.md` · `draft_sheaf_gluing_and_n6_DRAFT.md` · REWRITE_PLAN_AND_NAMING_MAP + PUBLISHING_CHECKLIST (same folder).
- **Archive policy:** superseded material is moved to `archive/`, never deleted; originals of any rewritten doc are copied there first.

*Notation & status ownership: one canonical symbol table in docs/42; claim statuses owned by the single ledger docs/37; no document redefines another's status.*
