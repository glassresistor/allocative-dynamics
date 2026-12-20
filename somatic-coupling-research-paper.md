# Somatic Coupling, Self-Modeling, and Drive Generation in an Embodied Particle–Brain System

**A structural theory of embodied motivation, its falsifiable predictions, and the results of their experimental testing (74 multi-seed primary-analysis tasks plus ~300 replication and isolation runs)**

*Compiled December 2026 from the SandboxScience theory corpus (`experiments/theory/`, `particle-brain/docs/`) and the particle-brain experiment record (runs of November 27–December 7, 2026).*

---

## Abstract

We develop and empirically test a structural theory of motivation in embodied systems. The theory's central claim is that sustained goal-directed behavior — *drive* — is not something a controller computes and emits; it is a pressure generated in the gap between what a system intends and what its body actually does, where the body has dynamics not determined by the controller. A second, novel claim is that a **self-model** — any internal representation of the system as a persistent entity with needs — amplifies drive: it converts silent error correction into sustained re-engagement after failure and into flexible strategy generation under blockage. The theory makes no claim that its measurements are sufficient for consciousness; by its own criteria, the experimental substrate cannot be conscious. Positive results are therefore *necessary* evidence for the structural dynamics, and negative results are disconfirmations of specific predictions.

We instantiate the theory in **particle-brain**, a deterministic two-dimensional system in which populations of learning neural nets ("brains") act on a body of ~20,000 interacting matter particles through motor neurons. The body's autonomous dynamics come from an interaction matrix that the brains cannot override — the structural analog of somatic coupling. We define five operational quantities — novelty rate *N*, intention–execution gap *G*, homeostatic efficiency *P*, a free-energy proxy *F*, and the brain's latent output vector *h* — and test eleven hypotheses (H1–H6, D1–D2, J1–J2) plus a five-level latent-space probe battery (L0–L4), using 74 multi-seed tasks in the primary analysis and ~300 additional runs for replication, dose-response, and causal isolation.

The results split into three groups. **Positive:** the brain's latent state is a near-complete linear readout of body dynamics (linear-probe R² up to 0.996); the latent dynamics share the power spectrum of the physical system (spectral correlation 0.80–0.93); novelty collapses when the body's autonomous dynamics are removed while control authority is held constant, and a "perfect puppet" body that moves only on command shows reduced activity and novelty at identical authority; disruption of the brain's latent state produces a clean monotonic dose-response (correlation −0.9997); the measured gap plateaus above zero as control authority increases; and behavior degrades smoothly under perturbed physics (out-of-distribution generalization). **Negative:** no inverted-U in novelty versus control authority was found in the tested range (the system sits in a saturated regime where physical forces dominate); the predicted positive correlation between gap and novelty is *inverted* (r = −0.793: the system explores when it is succeeding, not when it is struggling); the self-model amplification predictions (D1, D2) failed; and the brain's internal report tracks activity level rather than the intention–execution gap (A2). We discuss how these results revise the theory: body autonomy is constitutive of novelty generation in this system, but the gap does not behave as an error signal driving exploration; instead it behaves as a stability indicator. The self-model amplification claim survives as a hypothesis requiring higher complexity or longer timescales.

---

## 1. Introduction

### 1.1 Background

Embodied cognition research has established that the physical properties of a body are constitutive of cognition, not incidental to it [Varela et al., 1991; Pfeifer & Iida, 2005; Pfeifer & Bongard, 2007]. A parallel line of work on motivation — from Hull's drive-reduction theory [Hull, 1943] through homeostatic control to modern free-energy accounts [Friston, 2010; Friston, 2023] — asks how goal-directed persistence arises in systems that must act in a world they do not fully control. This paper brings these two lines together and asks a question both leave open:

> *Where, structurally, does sustained motivation come from — and can we test that answer in an artificial system whose components are individually simple but whose mind/body separation is real?*

The theory developed below makes three claims. First (the **separation claim**), drive grows in the gap between a system's decision-making component and its physical execution component: the body has dynamics not fully determined by the controller, and the ongoing negotiation between intention and execution is generative. Second (the **amplification claim**, the novel contribution), a self-model amplifies drive: a system that represents itself as a persistent entity with needs generates stronger, more persistent, and more flexible motivation than a system with equivalent feedback loops but no self-representation. Third (a **structural constraint**), for finite self-contained systems the gap cannot fully close, because the controller is part of the body it controls.

The theory is deliberately scoped so that each claim is either testable or explicitly labeled speculative. Its strongest form is a set of falsifiable hypotheses about where drive-like dynamics should appear in parameter space (Section 2.7). Section 3 describes the experimental system and metrics; Section 4 reports results — including several that were not predicted, most notably an *inverted* relationship between gap and novelty; Section 5 discusses what the data support, what they refute, and how the theory should be revised.

### 1.2 Scope and epistemic boundary

Particle-brain runs on a single computational substrate (one GPU computation). By the theory's own criteria it therefore cannot be conscious — there is no causal separation between "mind" and "body," only structural separation within one computation. This has three consequences for interpretation, stated here once and not repeated:

1. A **positive** result (predicted dynamics appear exactly where predicted) is *necessary* evidence for the theory: if the dynamics do not even appear in a structural analog, the theory's dynamical claims are wrong.
2. A **negative** result (predicted dynamics absent) is a *disconfirmation* of the specific prediction, independent of any metaphysics about substrate.
3. **No result on this system can establish that anything is conscious.** The experiments test where drive-like behavior lives in parameter space; they do not measure experience.

### 1.3 Contributions

- A structural account of motivation in which drive is a generative process of the control gap, with an explicit operational definition and falsifiable predictions (Section 2).
- The amplification claim — self-modeling converts silent correction into felt, persistent drive — stated as a testable hypothesis with dedicated experiments (D1, D2) rather than as an assumption (Sections 2.4, 3.3).
- A complete experimental record: 74 multi-seed primary-analysis tasks plus replication, dose-response, and causal-isolation runs, with every metric defined operationally and every prediction paired with its disconfirmation condition (Sections 3–4).
- An honest accounting of what failed — including the two predictions that carry the theory's distinctive content (H1's inverted-U in authority; D1/D2 amplification) — and a revision program for the theory (Section 5).

---

## 2. Theory

### 2.1 Definitions

We define the terms used throughout the paper.

**Embodiment (structural).** A system is embodied in the structural sense if it is made of connected parts that are physically disjoint and in motion, or equivalently if it has the same level of *degrees of action* (available motor outputs given the current configuration), *options* (degrees of freedom), and *rails* (constrained degrees of freedom) as a multibody constrained mechanical system: components linked by constraints defining a configuration space, with dynamics on that manifold. This formalizes the informal claim of enactivism [Varela et al., 1991] and morphological computation [Pfeifer & Iida, 2005].

**Somatic coupling.** Specific channels ("tethers") connect a decision-making component to specific degrees of freedom in the body. Each channel has strength and topology, and can be severed. Somatic coupling is characterized by four properties: *specificity* (each channel couples a specific decision variable to a specific bodily degree of freedom), *independence* (the body has dynamics not determined by the controller — inertia, compliance, friction, fluid flow), *severability* (channels can be lost without eliminating the system), and *topology* (which channels exist is part of the system's identity). The puppet-and-strings metaphor captures the structure: strings that carry force, a body with its own momentum, and the fact that cutting a string changes what the puppet can do.

**Lived constraint.** What somatic coupling is from the inside. The system does not observe its coupling from outside; it is bounded by it. When a constraint changes, the system does not notice a change in its environment — it becomes a different configuration of itself. This is Merleau-Ponty's [1945] Leib/Körper distinction made structural: somatic coupling is the Körper (the body-as-organ), lived constraint is the Leib (the body as experienced). The two levels are coextensive: neither exists without the other.

**Control gap.** The measurable separation between what a system's controller intends and what its body actually does. Operationally, we measure it as *G(t)* (Section 3.2). Theoretically, the gap is generative: each attempt to control an imperfect body produces an outcome the mind did not exactly predict; that unpredictability forces updating; the act of updating — when represented in a self-model — becomes drive.

**Drive.** A sustained, goal-directed pressure satisfying four criteria: (i) *persistence* across multiple action cycles (not a single correction); (ii) *modulation* by internal state (not only external stimulus); (iii) *flexibility* — generation of novel solutions when the obvious path is blocked; (iv) *reactivation* — decay when the goal is achieved, reactivation when it is threatened. A raw feedback loop (sensor → error → correction) satisfies none of these: it corrects but does not persist, flex, or reactivate.

**Self-model.** Any internal representation of the system as an entity that persists over time, has needs, and can fail. The attention schema theory [Graziano & Kastner, 2011; Graziano, 2013; Graziano & Webb, 2015] — the brain maintains a running, deliberately inaccurate model of its own attention, and that model is what is experienced as consciousness — is one known biological mechanism for self-modeling. The amplification claim below does not depend on attention schema theory being correct; it depends only on the structural role: a representation of the system as a persistent entity that receives error signals from the control gap.

**Novelty, homeostasis, free-energy proxy.** Operational quantities *N(t)*, *P(t)*, *F(t)* are defined in Section 3.2. *N* measures how much the spatial distribution of matter changes over a window (a rate of new structure); *P* measures the fraction of the system's homeostatic setpoints currently satisfied; *F* is the aggregate squared drive error — a local proxy for free energy, used only in the bridge test J1.

**Vector-space clause.** This framework describes what drives and consciousness are (structural requirements and generative mechanism) and how they vary in configuration. If measures of drive strength or consciousness can be defined, they would be *vectors* in a high-dimensional space — one axis per domain (motor, social, cognitive), one per timescale (momentary urge vs. persistent project), one per quality (strength, flexibility, persistence, novelty rate) — not single scalars. "X has more consciousness than Y" as a one-number comparison is undefined; "X and Y differ in configuration across this space" is the only claim the theory makes. This clause blocks scalar reduction — and with it any derivation of moral hierarchies from structural measurements — while permitting comparative structural statements.

### 2.2 Core premises

1. **Intelligence, drives, and consciousness are distinct properties.** Intelligence can be disembodied (a lookup table solves problems). Drives require embodiment in the structural sense above: a thermostat has a minimal drive (maintain setpoint) without being intelligent; a plant growing toward light has drive without intelligence. Consciousness — having something it is like to be a system — requires both embodiment and self-modeling.
2. **Drives require a control gap.** Specifically, they require the generative conditions of Section 2.3: a body with dynamics not determined by the controller, in an environment that cannot be fully predicted.
3. **Self-modeling amplifies drives** (the novel claim). A system that represents itself as a persistent entity with needs generates stronger, more flexible, and more persistent drives than a system with equivalent feedback loops but no self-representation. This premise distinguishes a system that *merely reacts* from one that *wants*: without the self-model, error correction is silent (weights update; nothing "notices"); with it, the same error becomes "I am failing — I will keep trying," and persistence follows because the self provides temporal continuity.

### 2.3 The separation claim: drives grow in the control gap

> **Drives grow in the gap between a system's decision-making component and its physical execution component.** The two are coupled but not identical. The body has dynamics not fully determined by the controller's output. The ongoing negotiation is the generative pressure that produces sustained motivation — not merely reactive correction, but *wanting*, *needing*, *urging*.

A thermostat has no gap: its sensor and actuator are functionally identical processes; it corrects but does not want. A digital computer is a state of matter transitioning to another state of matter: decision and execution are the same physical event, so nothing grows there. An embodied agent has a mind that intends and a body that resists, lags, deviates, and pushes back. Drive grows in the ongoing negotiation between these — not in the content of the intention, not in the mechanics of the body, but in the *relation*.

The gap is generative for a simple reason: each attempt to control an imperfect body produces an outcome that was not exactly predicted; unpredictability forces updating; and updating, when represented in a self-model, becomes drive. Without the gap there is no surprise, no error, no mismatch, nothing to update — the system executes a predetermined plan and generates no new motivation. A "perfect system" with full deterministic control over its body may retain residual configurations but **cannot generate new drives**: it maintains; it does not grow. (The structural argument for why the gap cannot fully close in finite self-contained systems is given in Section 2.5; the stronger logical form, drawn from Ismael's work on participatory realism, is developed in Appendix A.)

**Domain specificity.** Drive generation is distributed across domains, each with its own gap and rate of generative activity: an organism can be strongly motivated in movement (wide motor gap) while generating nothing new about its heartbeat (narrow autonomic gap). This predicts that gap measures should vary by domain, not be a single global number.

### 2.4 Self-modeling and drive amplification

The amplification claim, which is the theory's novel contribution beyond generic control-gap dynamics:

> **A self-model converts silent error correction into felt, persistent drive.** Without it, the system corrects (weights update; nothing persists beyond the correction). With it, the same error signal is attributed to a persistent entity — "I am failing," "my body can't do this" — and the attribution transforms a transient signal into a property of something that persists: *I* existed before this failure and will exist after it. The motivation is not "correct this instance" but "I, who persist, need to resolve this gap."

Three consequences follow, each made testable:

- **Persistence (D1).** After a perturbation, a system with an intact self-model re-engages its goals faster and more durably than one whose self-model is disrupted; basic correction remains intact in both (the "cerebellum analog" works), what is lost is sustained re-engagement.
- **Flexibility under blockage (D2).** When the obvious action path is blocked, an intact self-model generates more novel alternative strategies (repertoire diversity after blockage) than a disrupted one — the structural form of "I need to find another way."
- **Report/dynamics dissociation (A1–A3).** The self-model's output is a *report* on the gap: it should track the actual dynamics more accurately than a null model (A2), and disruption should change the report without proportionally changing behavior (A1) — the structural analog of a patient who can still walk but whose proprioceptive self-model is corrupted. Under disruption, the report should show a systematic bias toward *over-reporting* in quiet domains (A3), mirroring the delusional-zoopathy pattern in which the self-model generates vivid specific content where there is little to report (Section 5.4; clinical cases in Appendix B).

**Why emotions are drive amplifiers.** Fear is the self-model saying: "a gap is opening that I cannot close, and if I do not act, *I* — the persistent entity — will be destroyed." Desire is the self-model saying: "there is a gap in a specific direction; closing it makes *me* more complete." Neither exists without the self-model: a system with no sense of self can detect threat (startle reflex) but cannot feel fear, because fear requires an "I" to be the thing at risk.

**The self-preservation corollary.** Motivational self-preservation — the sustained project "I will not die" — requires a self-model: it needs temporal continuity (the same "S" persists across threat and recovery), flexibility (novel strategies when escape routes are blocked), and reactivation (the drive returns when the next threat appears). Reflexive self-preservation (withdraw from heat) does not; it is stimulus-bound. A system with no self-model can have reflexes but not a *project*.

### 2.5 Why the gap cannot close (structural argument)

Even if the gap could theoretically be narrowed toward zero, three facts make complete closure structurally unreachable for finite self-contained systems:

1. **Computational irreducibility.** The body is too complex for any finite controller to fully determine; simulating it step-by-step is cheaper than predicting it.
2. **Drift.** The body changes (aging, adaptation, damage, environmental drift) faster than the controller can update its model.
3. **Reflexivity.** The controller is part of the body: full self-control requires controlling the controller, which requires a meta-controller, *ad infinitum*. The thing doing the closing is itself part of the gap.

This is not an engineering limitation (noise, delay, finite precision) — those only guarantee a small residual error. The claim is that there is no finite architecture in which the gap is *defined to be zero*, because defining it requires the controller to represent itself completely, and representing itself completely requires a model of the modeler. Ismael's participatory-realism argument [Ismael, 2016; Ismael, 2025] gives this a stronger logical form — for any system that represents itself, complete self-knowledge is impossible as a matter of representation theory, not as a contingent fact about brains; see Appendix A. The dynamic consequence — that the measured gap should plateau at a positive floor rather than converge to zero — is what J2 tests.

### 2.6 Biological instantiation: cerebrum and cerebellum

The cleanest biological instance of the separation, because it shows the gap is not between "brain" and "body" but between *two components within one system* that have genuinely independent dynamics:

| Component | Role | Properties |
|---|---|---|
| Cerebrum | Intentions, goals, plans; drive generation | Slow, deliberative, serial, high-level |
| Cerebellum | Execution, timing, error correction, motor adaptation | Fast, parallel; the majority of the brain's neurons (roughly half to two-thirds); largely unconscious [Shadmehr & Krakauer, 2008; Baker & Ivry, 2007; Smith et al., 2006] |

The two are physically disjoint (distinct architectures), connected via pontine nuclei, inferior olive, and thalamic relays — the tethers — active simultaneously, and independent in dynamics: the cerebellum learns on different timescales, with its own error signal (efference copy vs. sensory feedback mismatch), and generates rhythms without cerebral involvement.

**The axe test inside one organism.** Damage the cerebellum and the system does not die; it reorganizes — and the cerebrum becomes *acutely aware* of every movement, because the intention–execution gap has widened pathologically. Drive strength in the motor domain increases precisely because control decreases: the patient *wants* to move the arm and *feels* the failure. The drive is stronger because the gap is wider.

**The coevolutionary loop.** (1) Cerebrum generates a novel intention → (2) cerebellum executes with its current model, producing error → (3) error updates the cerebellar model → (4) over repetitions the model converges and movement becomes automatic → (5) the cerebrum "releases" the task and drive in that domain fades → (6) a new novel intention reopens the gap. The cerebellum is a natural *gap-closer*: its success condition (perfect coordination) is exactly the condition under which conscious awareness of movement stops growing. The gap never fully closes because the cerebrum keeps generating novelty faster than the cerebellum can converge — the world is generatively novel.

### 2.7 Hypotheses and disconfirmation conditions

The theory's strongest defensible form is the following set of hypotheses. Each states a specific measurement result that would count against it.

| ID | Hypothesis | Prediction | Disconfirmed if |
|---|---|---|---|
| **H1** | Control-gap generativity | Novelty *N* is non-monotonic in control authority: low at zero authority (no coherent action) and at full authority (gap closed), maximal in between | *N* monotonic in authority, or no structure at all |
| **H2** | Gap–novelty trade-off triangle | *N* positively correlated with *G*; homeostatic efficiency *P* negatively correlated with *G*; and *N* not fully explained by *G* alone (at fixed *G*, higher *P* suppresses *N*) | *N* uncorrelated with *G*, or *N* independent of *P* given *G* |
| **H3** | Body autonomy is constitutive | Removing autonomous body dynamics (interaction matrix → 0) collapses *N* even with control authority held constant | *N* survives matrix → 0 (the gap is controller-side, not body-side) |
| **H4** | Environmental generativity | In a static environment *N* decays toward 0 as the system converges; in a drifting environment it is sustained | *N* flat across drift levels, or monotonic with no ceiling |
| **H5** | Coupling plasticity | Severing coupling channels produces (a) graceful degradation, not brittle failure, and (b) post-damage reorganization exceeding pre-damage novelty | Monotonic decline after damage, or catastrophic failure |
| **H6** | Learning sustains growth | A learning controller sustains *N* over longer timescales than a frozen controller at equal authority | No difference between learning and frozen at any timescale |
| **D1** | Self-model amplifies drive *persistence* | Disrupting the self-model analog increases re-engagement time *T*reengage after perturbation, monotonically with disruption level; basic correction preserved | *T*reengage unchanged (or decreasing) across disruption levels |
| **D2** | Self-model amplifies flexibility under blockage | Intact self-model → more distinct behavioral patterns in the window after blockage than disrupted | No difference in post-blockage repertoire diversity |
| **J1** | Free-energy inverted-U *(bridge test)* | *N* is an inverted-U function of aggregate drive error *F*: low near *F*→0 (stasis) and *F*→max (incoherence), maximal at intermediate *F* | *N* monotonic in *F*, or uncorrelated with *F* while correlated with authority |
| **J2** | Reflexivity floor *(bridge test)* | As control authority → maximum, *G(t)* plateaus at a positive floor *G\** > 0 rather than converging to 0 (the controller is part of the body it controls) | *G* → 0 as authority → ∞ |
| **A1** | Self-model disruption changes report, not dynamics | Disruption increases divergence between the internal report (*h*) and actual dynamics, while behavior (P) is unchanged or mildly degraded | Disruption causes catastrophic behavioral failure, or no report/dynamics dissociation |
| **A2** | Report correlates with dynamics more than null | The latent state *h(t)* correlates with the actual gap *G(t)* significantly above a shuffle null | Correlation indistinguishable from null |
| **A3** | Disruption changes fallibility pattern | Under disruption, the report over-reports in quiet domains (asymmetric bias), mirroring delusional misattribution | Uniform noise, or under-reporting instead of over-reporting |

H1–H6 are testable without accepting any speculative bridge. D1/D2 test the amplification claim (Section 2.4). J1/J2 require the physics bridge (Appendix A): if they fail while H1–H6 hold, the structural theory survives and the bridge is demoted to analogy. A1–A3 require the self-modeling integration but not the bridge.

**Latent-space probe battery (L0–L4).** Following the test hierarchy of the stabilization thought experiment [internal design document, `thought-experiment-stabilization-latent-space.md`], we also ask whether the physics is *in* the brain's latent space, at five increasing levels of evidential strength:

| Level | Test | Question |
|---|---|---|
| L0 | Linear probe: regress body-state variables (speed, momentum, entropy) on *h(t)* | Is any physical quantity linearly readable from the latent code? |
| L1 | Causal intervention: perturb *h* mid-run, check for corrective decay | Does the net treat a conservation-like quantity as a control objective? |
| L2 | Latent dynamics reconstruction: compare power spectra (and Lyapunov exponents where estimable) of *h(t)* and body-state surrogates | Do latent transitions obey the same flow as the physics? |
| L3 | Symmetry covariance | Do latent representations transform covariantly under the system's symmetry group? (Weak in this system: only torus translation/rotation; reported as a sanity check.) |
| L4 | Out-of-distribution generalization: run under perturbed physics without retraining | Does behavior degrade smoothly with perturbation size (learned the *law*) or collapse (memorized the trajectory)? |

Higher levels are strictly stronger evidence. Passing L0 but failing L1 indicates a correlational representation; passing L2 indicates an internal model; passing L4 indicates the law, not just the solution.

### 2.8 Convergence, not simulation

If a non-biological system genuinely instantiates the structural properties — somatic coupling as lived constraint, side effects not reducible to input/output specification, legibility of the internal process, coupling plasticity, an open control gap, and a self-modeling capacity — then it is a site of drive generation at the same structural level as a biological system with equivalent complexity. This is *convergence or creation*, not simulation: a simulation represents the pattern without having the structure (a drawing of a bird is not a bird); convergence instantiates the same structure by different means (bat and bird both fly). The bat/bird analogy is illustrative, not demonstrative — flight has a known physical mechanism that lets us verify structural identity across substrates; drive generation does not yet have one. If consciousness or drive turns out to be irreducibly tied to specific biological chemistry, "convergence" becomes an empty word and only biological systems qualify; the theory does not exclude this possibility.

---

## 3. Methods

### 3.1 The particle-brain system

**particle-brain** is a deterministic two-dimensional simulation in which populations of learning neural nets ("brains") act on a body of interacting matter particles. A run is fully specified by a configuration plus an integer seed; the same pair produces bit-identical data files, verified by golden-hash integration tests. The implementation is in Rust, running on GPU (Vulkan) with a CPU fallback; all randomness is drawn from a single ChaCha12 stream seeded from the run seed, in a fixed order.

The system's components, mapped to the theory's structure:

| Component | Count (primary runs) | Biological analog | Role in the theory |
|---|---|---|---|
| **Matter particles** | ~20,000, in `num_types` colors | The body (muscles, joints, tissues) | Autonomous dynamics from the interaction matrix; the "massive" component the mind cannot fully determine |
| **Interaction matrix** | `num_types × num_types` rule values; piecewise forces over distance ranges | The body's own physical laws | The *lived constraint*: rules the brain cannot override. This is where the struggle lives |
| **Brain slots** | 12 (+ clone pool) | Cerebrum (drive generation) | Each carries a genome of 8 homeostatic needs — each need a `(target, setpoint, scale, gain)` quadruple — and a fixed 1024-float weight budget for its neural net |
| **Motor neurons** | 80 total, captured by brains (≤16 per brain) | Cerebellum (execution) | Translate intention into specific forces on matter; the *tethers* |
| **Sense neurons** | 200 total, each targeting one matter color | Sensory epithelium | Feed local field statistics of their target color into the owning brain |
| **Brain network** | Feed-forward net; hidden width `H` set by the weight budget (`S·H + H² + M·H ≤ 1024`, `S` = owned sense inputs, `M` = owned motor outputs); delta-rule learning at rate `brain_learn_rate` | Cerebellum + **self-model analog** | Its output vector — the per-motor modulation `neuron_mods` — is the latent code *h(t)*. It plays the structural role of a self-model: it feeds back on the system's own control loop (urge errors → neuron modulations → forces → new sensory input). This is a *role assignment*, not a claim that ~20 hidden units instantiate self-modeling in any strong sense |

The **control gap** in this system is specifically: how much does matter's actual trajectory deviate from what neuron forces alone would produce? Zero the interaction matrix and matter becomes a perfect slave to the neurons — no gap. Keep it at full strength and the body has strong autonomous dynamics — a large gap. Friction (velocity decay `vx ← vx·(1−0.3)^{dt·60}` per step) and optional magnetic forces provide secondary pushback: lag and deflection of commanded motion.

The brain's needs are computed each frame from its own state: for each need, the *metric* is a local statistic of its target color within the urge radius; the *error* is `(metric − setpoint)/scale`; the error drives homeostatic bookkeeping and delta-rule weight updates. The system's homeostatic variables are thus *self-referential*: computed from the system's own state, not externally imposed.

### 3.2 Operational metrics

All metrics are computed post hoc in Python from sampled data (every `sampling_interval = 5` frames), using the final 70% of each run as the analysis window unless stated otherwise.

| Symbol | Name | Definition |
|---|---|---|
| *N(t)* | Novelty rate | Let *H(t)* be the normalized Shannon entropy of the joint color–position distribution of matter on a 16×16 grid. Then *N(t) = \|H(t) − H(t−w)\|*, window-averaged. Measures how fast the body's spatial structure changes — a rate of new structure, not an amount |
| *G(t)* | Intention–execution gap | For each alive brain: 1 − \|cos(û, v̂)\|, where û is the unit vector from the brain toward its target-color centroid and v̂ is the mean velocity of that color's matter within `urge_radius`; averaged over brains. *G* = 0 means intended and actual motion are aligned; *G* → 1 means orthogonal (maximum gap). A faithful proxy for the theory's definition, computed from saved positions/velocities rather than re-implemented on the GPU |
| *P(t)* | Homeostatic efficiency | Fraction of (brain, need) pairs with \|error\| < τ_P, error = (metric − setpoint)/scale, τ_P = 0.5 |
| *F(t)* | Free-energy proxy | Σ over all needs of (clamped error)² — aggregate squared drive error. Used only in J1; a local proxy, not a variational free energy |
| *h(t)* | Latent code | The `neuron_mods` vector (motor modulations), concatenated over motors, per sampled frame. The object the latent battery probes |
| speed | Activity level | Mean \|v\| over matter particles |
| *T*reengage | Re-engagement time | Frames after a perturbation until *P(t)* returns to ≥ 90% of its pre-event baseline (D1) |
| vdiv | Velocity-direction entropy | Entropy of the distribution of matter velocity directions (instantaneous directional spread; the flexibility proxy in D2) |

**Convergence check.** A run is treated as converged if the coefficient of variation (CV) of *N* over its final quarter is < 0.1. As Section 4.3 reports, roughly 40% of short (4,000-frame) base runs fail this check; the primary analysis therefore pools five seeds per condition and, where available, uses longer runs.

### 3.3 Experimental families

**Seeds.** Primary analysis: seeds {7, 8, 9, 10, 11}, standard runs of 20,000 frames (4,000 in the first multi-seed program); exploratory single-seed runs of 6,000–12,000 frames preceded the multi-seed program and are reported where they are the only data.

| Family | Tasks | Manipulation | Tests |
|---|---|---|---|
| `base` | 5 | No manipulation; reference regime | All (baseline) |
| `e1` | up to 105 | Authority sweep: `urge_force` ∈ {0, 0.1, 0.2, 0.4, 0.8, 1.2, 1.5} × `brain_gain` ∈ {0.5, 1.5, 3.0} | H1, H2 (trade-off triangle) |
| `ha` | up to 30 | High authority: `brain_gain` ∈ {3, 5, 10, 20, 40, 80} at `urge_force = 1.5`, plus force-factor variants | H1 (extended range), J2 |
| `e3` / `l4` | up to 15 each | Force-factor sweep: scales *all* forces (matrix and actuation) | H3 (original form), L4 (OOD generalization) |
| `deadbody` | 2 | Matter rules zeroed **and** electrical off | Validation arm for the puppet design |
| `puppet` / `auton` | up to 10 each | Redesigned H3: `matter_rule_scale = 0` (zero only the matter↔matter block; "strings" kept, authority raised) vs. identical run with `matter_rule_scale = 1` | H3 (causal isolation) |
| `e4` | up to 15 | Disruption dose-response: stochastic perturbation of the brain's latent output at strength `ds` ∈ {0, 0.02, 0.05, 0.1} | A1, D1 (partial), robustness |
| `e5` | up to 15 | Rule drift: Gaussian noise added to interaction-matrix rules every interval, strength `dp` ∈ {0.001, 0.005, …} | H4 |
| `e6` | up to 15 | Learning rate: `brain_learn_rate` ∈ {0, 0.001, 0.01}, long runs | H6 |
| `j1` | up to 15 | Free-energy family: *satisfied* (low *F*) vs. *desaturated* (high *F*, two variants) conditions | J1 |
| `j2` | up to 15 | Reflexivity floor: `brain_gain` ∈ {3, 5, 10} at maximal `urge_force`, long runs; asymptote of *G(t)* | J2 |
| `d1` | 15 | Drive persistence: control vs. brief vs. persistent disruption of the latent state (probability × duration) | D1 |
| `a1` | 5 | Report/dynamics dissociation: sustained latent-state disruption, compared to matched `base` runs | A1 |
| `d2` | up to 10 | Flexibility under blockage: top-3 most active motors zeroed for a window; intact vs. disrupted self-model | D2 |
| `l1` | up to 5 | Causal intervention: one-shot signed "kick" to *h* at a configured frame | L1 |
| **Latent battery** | — | Computed from existing runs (no extra simulation): L0 linear probe, L2 spectral/Lyapunov comparison, L4 OOD curve | L0–L4 |

**The puppet redesign (H3).** The original H3 ablation zeroed a single scalar (`force_factor`) that multiplies the *entire* force vector — which kills both the body's autonomous dynamics *and* the brain's control, producing a frozen corpse (speed literally 0) rather than a closed gap. Reading the force pass showed the two terms use different data: matter↔matter rule values (autonomy) vs. `neuron_mods × brain_gain` (the strings). The redesigned experiment added a `matter_rule_scale` knob that scales *only* the matter↔matter block, keeping actuation intact at raised authority. Three arms isolate the causal claim: **V1 dead body** (rules zeroed, electrical off; validates that the matrix was the only autonomy source), **PUPPET** (rules zeroed, electrical on, high authority; moves only on command), and **AUTONOMOUS control** (identical authority, rules intact). The theory's prediction: if autonomy — not authority — drives novelty, then *N*_puppet ≪ *N*_autonomous while both are in motion.

**Self-model disruption (C7).** Implemented as deterministic per-(frame, motor) Gaussian noise added to the brain's latent output (`neuron_mods`), active for scheduled windows of duration *M* frames at probability *p*; computed with the same hash-based Gaussian on CPU and GPU so the backends stay bit-identical. In `d1`: control (*p* = 0), brief (*p* = 0.01, *M* = 50), persistent (*p* = 0.05, *M* = 200).

**Blockage (C9).** The top-3 most active motors are zeroed for a window (~50 frames), simulating "the obvious path is blocked"; post-blockage repertoire diversity is measured from matter velocity vectors.

**Latent kick (L1).** A one-shot signed perturbation to *h* at a configured frame, applied before the force pass; corrective decay is measured over the following 30+ frames.

### 3.4 Statistical approach

- **Multi-seed pooling.** Headline tests use five seeds per condition; effects are reported as seed means with within-condition variance. Significance claims (A2) use majority-of-seeds criteria against permutation nulls (10⁴ temporal-shuffle permutations of *h* vs. *G*).
- **Windowing.** Unless stated, metrics are averaged over the final 70% of each run to exclude initialization transients (neuron capture completes by ~frame 2,000).
- **Null models.** A2 compares true correlations to shuffled-alignment nulls. J2's floor is compared against a control-theoretic noise-only model (floor as a function of sensor/actuator noise alone) where the data support it. H1's flatness is checked both by regression R² and by correlation magnitudes across the sweep.
- **Effect-size hierarchy.** Manipulations are ranked by their effect on *speed* (the most sensitive readout) to separate physical from cognitive effects (Section 4.3).

### 3.5 Caveats

1. **Single substrate.** All runs are one computation; positive results are necessary evidence only (Section 1.2).
2. **GPU nondeterminism.** Two identical GPU runs can differ in final state hash on the Vulkan/RADV driver (floating-point). This predates the experimental changes, does not affect multi-seed analyses, and is why determinism is enforced at the CPU level and checked by golden hashes.
3. **Proxy metrics.** *G* is computed from saved positions/velocities (faithful proxy, not a GPU re-implementation). The "self-model analog" is a feed-forward net with delta-rule learning plus scheduled latent-state noise — a structural role assignment, not an 8-unit recurrent network as in the original design.
4. **Statistical power.** Single-seed exploratory runs (D1/D2/A1/L1 first wave) carry no significance tests; the multi-seed program addresses this for `base`, `a1`, `e1`, `d1`, and the latent battery, with remaining families in progress at the time of writing.
5. **Convergence.** Short runs have long transients; effects measured during convergence are flagged as confounded (L1).

### 3.6 Data and code availability

Raw per-frame state files are compacted to per-task metric series (`metrics.npz`, a few MB each), which are the sole input to analysis; raw data are pruned only after the compact record is verified and backed up to version control. The experiment harness, analysis scripts, configuration manifests, and all metric series are in the `particle-brain-experiments` repository (GitHub: `GentianLine/particle-brain-experiments`), with the simulator in the `particle-brain` repository (SandboxScience, commit 830907b).

---

## 4. Results

### 4.1 Positive results

**R1 — The brain's latent state is a near-complete linear readout of body dynamics (L0, PASS).** In the primary analysis (74 multi-seed tasks), ridge regression from *h(t)* to body-state variables gives R² = 0.989 for mean speed, 0.990 for total momentum, and 0.929 for entropy. The deep replication runs give the same result under both color-model variants (R² = 0.962/0.971/0.879 and 0.996/0.996/0.945). This is level-0 evidence in the latent battery: whatever else *h* encodes, it linearly contains a near-complete picture of the body's state. Somatic coupling exists at the correlational level.

**R2 — Latent dynamics share the timescale of the physical system (L2, PASS).** The correlation between the power spectrum of *h(t)* and that of body-state surrogates is 0.799 in the primary analysis and 0.83 / 0.928 in the two replication model variants. The brain's internal model runs at the same timescale as the physical system; it is not an independent process. Largest-Lyapunov comparisons were not reliably estimable from ~4,000 samples (the Rosenstein estimate failed on the smooth surrogate) and are reported as inconclusive rather than a pass.

**R3 — Body autonomy is constitutive of novelty (H3, PASS in causal form).** The original H3 ablation passed after a label-swap bug was fixed (novelty collapsed from 0.96 to 0.0 as the force factor went from full to zeroed), but that ablation killed both autonomy and actuation — it proved only "no motion → no novelty." The redesigned puppet experiment isolates autonomy from actuation:

| Arm | speed (window mean) | *N* (window mean) | *G* |
|---|---|---|---|
| V1 dead body (rules zeroed, electrical off) | 0.3–0.8 | 0.007–0.009 | ~0.36 |
| PUPPET (rules zeroed, strings kept, high authority) | 33–54 | 0.72–1.33 | 0.36–0.38 |
| AUTONOMOUS control (identical authority, rules intact) | 164–655 | 1.09–1.89 | 0.33–0.37 |

The dead-body arm confirms the interaction matrix was the only source of autonomous dynamics. The puppet body *moves* — only because the brain pushes it, with no independent dynamics and therefore no substrate for self-organized structure — yet its activity and novelty are markedly reduced relative to the autonomous control at identical authority. This is the clean causal test H3 was supposed to be: autonomy, not authority, drives novelty. Two caveats, stated plainly: (i) the measured gap *G* does **not** collapse in puppet mode (it stays ≈ 0.36); the cosine-alignment operationalization is insensitive to actuation alignment, so "gap closes" is not directly supported by *G*, even though activity and novelty do collapse; (ii) per-seed variance is large, and the difference is a consistent trend across seeds rather than a clean separation.

**R4 — Disruption of the latent state has a strong monotonic dose-response, with a robust homeostatic report (E4 + A1, PASS / partial PASS).** The strongest effect in the dataset: as disruption strength `ds` increases from 0 to 0.1, novelty falls monotonically (N = 0.949 → 0.836 → 0.688 → 0.443; r = −0.9997) and speed falls with it (102.9 → 94.9 → 57.5 → 11.2), while homeostatic efficiency *P* stays in the 0.076–0.103 range at every level — the brain maintains its internal setpoints even when the body is substantially disabled. The five-seed replication of the report/dynamics dissociation (A1) sharpens this: on a per-seed basis, the homeostatic report metrics *G* and *P* are essentially invariant to disruption (ΔG ≤ 0.09, ΔP ≤ 0.03 in all five seed pairs), while mean matter speed drops in three of five seeds (seed 8: 127.8 → 36.9; seed 9: 355.0 → 166.7) and novelty decreases in four of five. This is a multi-seed, partial confirmation of the predicted dissociation between report and dynamics — with the caveat that the available report proxy (window-averaged metrics rather than frame-level divergence between *h* and body trajectories) is coarse.

**R5 — Behavior degrades smoothly under perturbed physics (L4, PASS).** With the force factor scaled from 1.0 down to 0.25 (physics weakened without retraining), novelty falls smoothly and monotonically: N = 1.006 → 0.766 → 0.394 → 0.268 (speed 145.4 → 64.3 → 19.2 → 4.6). There is no collapse or threshold: the degree of degradation scales predictably with the size of the perturbation. This is level-4 evidence — the system's behavior tracks the *law* of the physics, not a memorized trajectory.

**R6 — The measured gap plateaus above zero as authority increases (J2, holds as stated).** Across the authority sweep (`e1`) and the extended high-authority family (`ha`, brain gain up to 20), *G* remains in a narrow band (≈ 0.32–0.38) rather than converging to zero: the predicted floor *G\** > 0 holds. The honest caveat, required by the theory's own counterargument: a noise-only engineering floor — or the inherent ceiling of the cosine-alignment measure — can produce the same asymptote, and the self-coupling mechanism (cohesion forces acting on controller particles; perception feedback through urge errors) is not distinguishable from exogenous noise with current data. J2 therefore holds as stated but its *distinctive* content remains unestablished.

### 4.2 Negative results

**R7 — No inverted-U in novelty versus control authority (H1, FAIL).** Across the full 7×3 authority grid (105 runs) and the extended high-authority family (gain up to 20), novelty shows no interior maximum. In the fresh five-seed sweep, window-averaged *N* is 1.15–1.28 at every `urge_force` level; *G* is flat (~0.32); *P* is flat (~0.06); speed is flat (~300–327). In the primary analysis, cor(urge force, N) = −0.085 and cor(brain gain, N) = +0.019 (all |r| < 0.27); regression R² = 0.008. The system sits in a **saturated regime**: the physical forces (matrix interactions, repulsion, friction) dominate the brain's control signals over the entire tested authority range, so "authority" is not the relevant coordinate. H1 is falsified as specified here — although the theory itself concedes that an inverted-U is also predicted by edge-of-chaos dynamics, so H1 was never its distinctive claim.

**R8 — The gap–novelty relationship exists but is *inverted* (H2, FAIL as specified; the most interesting result).** Across the 74 primary-analysis runs, r(N, G) = **−0.793**: a strong *anti*-correlation, opposite to the predicted positive one. The partial correlation corr(N, P | G) = 0.036 (predicted > 0.15): homeostatic efficiency does no independent work either. In plain terms, **the system generates novelty when it is succeeding (small gap), not when it is struggling (large gap).** This falsifies the trade-off triangle as specified and inverts the "exploration under uncertainty" hypothesis — see Section 5.2.

**R9 — Self-model disruption does not reduce drive persistence (D1, FAIL).** Re-engagement time *T*reengage shows no monotonic increase with disruption level: in the six-hundred-frame first wave, control ≈ brief ≈ persistent; in the five-seed × three-condition replication, per-seed window metrics are similar across conditions (e.g., seed 7 novelty: control 1.091, brief 1.215, persistent 1.008 — no trend). The central amplification prediction is absent in this system.

**R10 — Self-model disruption does not reduce flexibility under blockage (D2, FAIL).** Post-blockage velocity-direction entropy: intact 0.948 → 0.921 (Δ = −0.027) vs. disrupted 0.894 → 0.863 (Δ = −0.031) in the first wave; the fresh replication shows no systematic difference between intact and disrupted conditions. The predicted amplification of repertoire diversity is absent: blockage constrains motion in both conditions, and the brain's state does not protect against it.

**R11 — The internal report tracks activity level, not the intention–execution gap (A2, FAIL).** corr(*h*, *G*) = −0.034 on average across five seeds, with 0/5 significant against the shuffle null at p < 0.01; replication runs give mean correlations of −0.094 and −0.008 under the two model variants. Combined with R1 (*h* linearly reads out speed/momentum), the "report" in this system is a **motor-level signal** (how much am I moving?) rather than a **goal-level signal** (am I achieving my intention?). There is no goal-level self-model to amplify — which is the mechanistic reason R9 and R10 fail.

**R12 — No free-energy structure organizes novelty (J1, FAIL).** The aggregate drive error *F* barely varies across runs (~61–93 in the primary analysis; ≈ 80–92 across all three conditions of the dedicated `j1` family), and *N* versus *F* shows no interior peak. Moreover, *F(t)* trends flat-to-slightly-increasing over time (+0.4 to +1.4 per 4,000-frame segment) — there is no evidence of free-energy minimization. The inverted-U *in free energy specifically* does not hold; per the theory's own decision rule, the Vanchurin bridge is demoted to a naming coincidence for this system (Appendix A).

**R13 — Learning does not sustain novelty relative to a frozen controller (H6, not supported).** Counterintuitively, the frozen controller (learning rate 0) gives the *highest* activity and novelty in the first wave (speed 207, N 1.32); learning at 0.001–0.01 slightly reduces both. The learned policy is more conservative than the unrefined one, or the unlearned brain outputs larger signals. Long-run (≥50k-frame) comparisons are in progress; as of writing, H6 is not supported.

**R14 — Environmental drift has a non-monotonic effect (H4, not resolved).** Drift strength 0.001 *reduces* activity (N = 0.45) while 0.005 *increases* it (N = 1.14). The predicted pattern — static decays to ~0, drift sustains — could not be resolved in 6k–12k-frame runs: the novelty metric conflates rule-change transients with sustained exploration, and the timescale for static-decay is longer than the first-wave runs. H4 remains open pending long-run temporal readouts.

### 4.3 Structural observations

**Two timescales; physics dominates.** Ranking manipulations by their effect on speed (the most sensitive readout):

| Manipulation | Δspeed | Approx. Cohen's *d* | Interpretation |
|---|---|---|---|
| Force factor 0 → 1 | +145 | ~3.5 | Physics sets the activity level |
| Disruption 0 → 0.1 | −92 | ~3.0 | Latent-state damage is powerful |
| Brain gain 0.5 → 20 | +7 | ~0 | Authority irrelevant in tested range |
| Learning rate 0 → 0.01 | −15 | ~0.1 | Learning slightly dampens |
| Drift 0 → 0.005 | +21 | ~0.2 | Non-monotonic, complex |

Physical manipulations dwarf cognitive ones: the system is a physics engine with a weak brain attached, not a brain with a physics engine.

**Multiple attractors / bistability.** Spectral analysis reveals at least two dynamical regimes: a *slow mode* (peak frequency 0.0003–0.003 cycles/frame; period ~300–3,000 frames) for most seeds, and a *fast mode* (peak 0.49 cycles/frame; period ~2 frames) for seed s9. This is not noise — it is a genuine regime difference set by initial conditions. Consequences: per-seed variance dominates between-condition effects; pooling across regimes inflates variance and obscures effects; the system must be characterized *per-regime* before pooled claims are made.

**The homeostatic metric is uninformative at current calibration.** *P* clusters at 0.05–0.10 (only 5–10% of setpoints satisfied) with little variation across conditions; the threshold τ_P = 0.5 is either too lenient or the setpoints trivially satisfiable. Recalibration is required before H2's "triangle" can be re-tested in its revised form.

**Long transients.** ~40% of short base seeds do not reach steady state within 4,000 frames (e.g., seed s8: CV = 0.44 over the final quarter; seeds s7/s11: CV < 0.05). This limits statistical power and confounds any effect measured during convergence — as happened with L1, where the latent kick landed at frame 198 of a 600-frame run while speed was still ramping (speed rose 55 → 74 over the following 30 frames; decay fraction −23.4%). L1 is therefore uninterpretable at this timescale and requires steady-state preconditioning.

---

## 5. Discussion

### 5.1 What the data support

Four structural claims survive the experimental program intact:

1. **Body autonomy is constitutive of novelty generation** (R3). This is the strongest positive result, because it was obtained under a *causal* manipulation — zeroing the autonomous dynamics while keeping control authority fixed — and in a design that first validated its own isolation (the dead-body arm). In this system, novelty is not created by the controller's weakness; it is a property of the body's independence. A puppet body that moves only on command is "metabolically alive, generatively dead" in exactly the way the theory predicts for a closed gap — with the qualification that our operational gap measure did not itself collapse (R3 caveat).
2. **The brain's latent space encodes the physics** (R1, R2, R5). The latent code is a near-complete linear readout of body state, runs on the same timescale as the physical system, and degrades smoothly under perturbed physics. By the latent-battery hierarchy, this is strong evidence that the system has an *internal model* of its dynamics (level 2) and tracks the *law* rather than memorized trajectories (level 4).
3. **The gap does not close** (R6). Measured gap plateaus at a positive floor as authority increases to gain 20, consistent with the reflexivity-floor prediction — though, as the theory's own counterargument demands, a noise-only null model is not yet excluded.
4. **The system is deeply sensitive to disruption of its latent state** (R4), with a clean dose-response and a homeostatic report that outlasts the body's degradation — a partial, multi-seed confirmation of the report/dynamics dissociation.

### 5.2 The inverted gap–novelty relationship: the most important negative result

The predicted relationship was *gap drives exploration*: the wider the intention–execution gap, the more novelty the system should generate (the control gap as generative pressure). What we found is the opposite — a strong anti-correlation (r = −0.793): **novelty tracks success**. Three interpretations are live:

1. **Novelty as a stability indicator / risk-sensitive policy.** When the gap is small, the brain has *slack*: basic correction is handled automatically, and residual capacity goes into exploring new configurations. When the gap is large, the system enters a *correction mode* that suppresses exploration — explore when you are doing well (low risk), be conservative when you are struggling (high risk). This inverts the standard active-inference-style "explore under uncertainty" prediction [Friston, 2010; Friston, 2023] and would be a genuine revision of the theory if it replicates: drive is not *generated by* gap size but *accompanies* successful engagement; the gap is a byproduct of negotiation, not its cause.
2. **Metric artifact.** *N* conflates rule-change transients with sustained exploration, and *G* is an alignment measure with its own dynamics; the anti-correlation may partly reflect shared dependence on the physical regime rather than a causal link.
3. **Saturation confound.** In a physics-dominated regime (R7), *G* and *N* may both be downstream of the same physical state, so their correlation says little about control.

Distinguishing these requires per-regime analysis (the fast/slow modes of Section 4.3), a recalibrated homeostatic metric, and longer runs — all specified as next steps. If interpretation 1 holds, the theory's central claim must be restated: *not* "drives grow in the gap" but "drive-like activity concentrates where negotiation succeeds," with the gap serving as an indicator of engagement level rather than as a generative source.

### 5.3 Why the amplification claim failed — and what that means

The theory's novel contribution was the amplification claim: a self-model converts silent correction into felt, persistent drive (D1, D2). Both tests failed (R9, R10), and R11 explains why: **there is no goal-level self-model in this system to amplify.** The latent state tracks activity level, not intention alignment (A2); it has the structure of a motor-level report, not of "I am failing — I will keep trying." An 8–20 hidden-unit feed-forward net with delta-rule learning does not instantiate the structural role the theory requires (a representation of the system as a *persistent entity with needs*), no matter how faithfully it plays back on its own control loop.

The honest reading, which the theory's own counterarguments (C3, C9) demand: in this system, the distinctive content is falsified, and what remains is generic control-gap dynamics — autonomy constitutive of novelty, gap floor, latent encoding — with a phenomenological gloss. The amplification claim survives as a *hypothesis* that requires either (i) higher self-model complexity (a net rich enough to represent needs and persistence), (ii) longer timescales (the 50k-frame program in progress; drive persistence is a slow variable), or (iii) both. It is not rescued by re-description: if no system with an adequate goal-level self-model shows the D1/D2 effects, the claim dies.

### 5.4 Fallibility, and what the delusional cases do and do not show

The theory predicts that self-models are *fallible in principle*: the same machinery that generates well-calibrated reports can, under pathological conditions, generate vivid wrong ones. The documented clinical cases of delusional zoopathy — a patient who believed two cats lived inside her head [Bora et al., 2020]; one who felt a mole running through his abdomen [Mitra et al., 2017]; one who believed worms had entered his brain [Alam et al., 2015] (Appendix B) — are exactly this: self-model outputs with the full phenomenological signature of direct self-knowledge, generated from inside, resistant to counter-evidence, and *wrong*. They show that the report is a generative process, not a passive window.

They do **not** show that healthy reports are unreliable. A broken mirror shows distorted images; that tells us about the crack, not about mirrors. In healthy operation the self-model's report of "I am conscious / I am failing" has a real referent (ongoing attention, an open gap, drives actually being generated), and is calibrated for the same reason proprioception is calibrated. The belief in consciousness thus has the reliability profile of other self-models: usually accurate, fallible in principle, structurally incapable of verification from outside (Appendix B).

The corresponding simulation-side test (A3 — over-reporting in quiet domains under disruption) was implemented but could not be confirmed at this complexity and timescale; we report it as *untested*, not negative.

### 5.5 The saturated regime, and what would make H1 testable

H1's failure is a range limitation as much as a refutation: the brain's control signals are too small relative to physical forces over the entire tested authority range (R7). Two levers exist — weaken the physics (low force factor) or raise authority by orders of magnitude. The high-authority family (gain up to 20) shows continued flatness in novelty, with per-seed attractor structure dominating (the fast-mode seed s11 runs at speed ≈ 760–775 in *every* condition; the slow seed s8 at ≈ 10–90). At the highest gains (40, 80) runs did not produce verified compact records — i.e., they did not complete cleanly within the protocol. The theory's distinctive claims were never H1 anyway — edge-of-chaos dynamics predict an inverted-U in generic nonlinear systems [Langton, 1990; Bak & Sneppen, 1993] — so the loss of H1 costs the theory little; its revised distinctive content is the inverted N–G relationship (R8) and the amplification claim (pending).

### 5.6 Theory revision program

| Claim | Status after the experiments | Action |
|---|---|---|
| Separation claim: autonomy constitutive of novelty | **Supported** in causal form (R3); "gap closes → stasis" partially supported (activity/novelty collapse; measured *G* does not) | Keep, with the operational caveat on *G* |
| H1 inverted-U in authority | Falsified in tested range (saturated regime) | Demote; re-test outside saturation if at all |
| H2 gap–novelty triangle | **Inverted** (R8) | Restate: novelty tracks success; the gap is a stability indicator, not an error signal driving exploration |
| H3 body autonomy | Supported (causal isolation) | Core retained claim |
| H4 environmental generativity | Unresolved (timescale) | Long-run temporal readouts |
| H6 learning sustains growth | Not supported at current timescales (frozen controller more active) | 50k-frame comparison in progress |
| D1/D2 self-model amplification | Fails; no goal-level self-model instantiated (A2, R11) | Rescope: requires higher-complexity / longer-timescale self-model; falsification condition retained |
| J1 free-energy inverted-U | Fails (*F* does not organize novelty; no minimization) | Bridge demoted to naming coincidence for this system (per the theory's own decision rule) |
| J2 reflexivity floor | Holds as stated; mechanism vs. noise null unseparated | Fit the control-theoretic noise-only model to the same data before any mechanistic claim |
| A1 report/dynamics dissociation | Partial, multi-seed support (R4) | Refine the report proxy to frame-level *h*-vs-dynamics divergence |
| A2 report tracks gap | Fails — report is activity-level | Retained as a finding about this system's minimum self-model complexity |
| L0/L2/L4 latent battery | Passes at levels 0, 2, 4 | Strongest evidence in the dataset; retain |

### 5.7 Limitations

1. **Single substrate.** All runs are one computation; by the theory's own criteria no result here can establish consciousness (Section 1.2).
2. **Proxy metrics.** *G* is a cosine-alignment proxy, not a GPU re-implementation; it proved insensitive to actuation alignment in puppet mode. The homeostatic metric *P* is uninformative at current calibration.
3. **Self-model analog mismatch.** The "self-model" under test is a feed-forward net with scheduled latent-state noise — a role assignment, not an 8-unit recurrent network as designed. Negative D1/D2 results bound what this implementation does; they do not by themselves settle the amplification claim at higher complexity.
4. **Convergence and regimes.** Long transients and fast/slow attractor structure mean pooled analyses understate per-regime effects; several first-wave runs (D1, D2, L1) were too short to be interpretable and have been re-run or are in progress.
5. **Statistical power.** Single-seed exploratory runs carry no significance tests; headline claims rest on five-seed pooling, which is adequate for large effects (R4, R8) but not for small ones (D1, D2).
6. **GPU nondeterminism.** Two identical GPU runs can differ in final hash on the Vulkan/RADV driver; multi-seed variance absorbs this, and CPU-level determinism is enforced by golden hashes.

---

## 6. Conclusion

We developed a structural theory of motivation — drive grows in the gap between intention and execution, and self-modeling amplifies it — and tested its falsifiable content in a deterministic particle-brain system whose mind/body separation is real but substrate-individual. The results split cleanly. The structural core is **partly supported**: body autonomy is constitutive of novelty generation (causally isolated), the brain's latent space encodes the physics with near-complete fidelity and smooth out-of-distribution degradation, and the measured gap does not close as authority increases. The theory's distinctive generative claims are **not supported in this system**: there is no inverted-U in control authority (the system sits in a saturated, physics-dominated regime), self-modeling amplification fails (there is no goal-level self-model to amplify), and the free-energy bridge loses its specific content.

The most interesting result is negative: the gap–novelty relationship exists but is *inverted*. The system explores when it is succeeding, not when it is struggling — novelty behaves as a stability indicator rather than an error signal. If this survives per-regime and long-timescale replication, it forces a restatement of the central claim: drive-like activity does not grow *in* the gap; it concentrates where negotiation succeeds, and the gap measures engagement rather than generating it.

The next program is specified by the failures: recalibrate the homeostatic metric; analyze per-regime; run the 50k-frame long-time comparisons for H4/H6/D1; build a self-model complex enough to carry a goal-level report; and fit the noise-only null to J2 before any mechanistic claim. Each of these is a specific measurement, not a reinterpretation — which is the discipline this theory was built to enforce.

---

# Appendices

*The appendices collect the claims that are speculative, or weaker than the testable core. Rejecting all of them leaves Sections 1–6 intact; each item below is labeled with its status.*

## Appendix A — Physics and Cognition Bridge (speculative; structural analogy, not identity)

**A.1 Vanchurin: the universe as a neural network.** Vanchurin [2020] proposes that the universe at its most fundamental level is a neural network with two types of dynamical degrees of freedom: *trainable* variables (weights, biases — slow evolution, defining structure) and *hidden* variables (neuron state vectors — fast evolution, with dynamics independent of the weights). The formal results (derived, not asserted): (i) near equilibrium, the stochastic evolution of trainable variables is approximated by **Madelung equations**, in which the phase of the complex wave function is the **free energy** of a statistical ensemble of hidden variables (recovering quantum-mechanical behavior); (ii) far from equilibrium, the dynamics follow **Hamilton–Jacobi equations** with free energy as Hamilton's principal function (recovering classical mechanics); (iii) with permutation-matrix weight structure, the hidden-variable dynamics are describable as relativistic strings in emergent D+1 Minkowski spacetime, and with minimal metric-tensor interactions the emergent spacetime is curved, with entropy production given by the Einstein–Hilbert term (recovering general relativity); (iv) the two descriptions may be holographic duals. **Status:** the mathematics is real; the ontological claim ("the universe *is* a neural network") is a hypothesis that currently reproduces known physics as limiting cases rather than making new empirical predictions. This paper borrows only the *structure*: a precise two-class degrees-of-freedom split (slow structure / fast state) whose stochastic dynamics recover QM and GR limits.

**A.2 Ismael: the participatory universe and the logical gap floor.** Ismael [2016; 2017; 2025] argues that the standard determinism argument misreads physics: "physics tells us we are determined" assumes a *view from nowhere* — a God's-eye description of the total universal state — which physics does not provide. Physical states are representations, and all descriptions are perspectival: made by an agent who is part of what they describe. She distinguishes the **observational perspective** (modeling a system from outside) from the **agentive perspective** (acting inside the domain one is representing); in most day-to-day physics the separation is maintainable, ultimately it is not. When representor and represented cannot be detached: "Interference arises when the event being represented can't be detached from the act of representing it" — **causal interference**: my prediction changes the system, which changes what I observe, which changes my next prediction; the loop cannot be unwound. This upgrades Section 2.5's structural argument to a logical one: for *any* self-representing system, complete self-knowledge is impossible as a matter of representation theory, not as a contingent fact about brains. **Status:** philosophical argumentation, not empirical physics. It does not show that experience arises from interference — only that the "gap closes" scenario is incoherent for self-representing systems. J2 tests the dynamic consequence (does *G* plateau above 0?) without importing the metaphysics.

**A.3 Schurger & Graziano: explaining the belief.** The closest formal work on the self-modeling line is Schurger & Graziano [2022], who argue that most modern consciousness theories (GNWT, IIT, HOTT) are not theories but *laws* — descriptions of correlations that do not explain — while attention schema theory "explains why we believe in consciousness rather than explaining consciousness per se." This is precisely the reframing developed in Appendix B.

**A.4 The accumulator model.** Schurger's independent program formalizes the neural dynamics preceding self-initiated action (the readiness potential) as an accumulator with temporally autocorrelated noise:

$$x(t+1) = x(t) + \mu + \sigma\,\varepsilon(t) + \beta\,\varepsilon(t-1),$$

where *x*(*t*) is accumulated neural evidence, μ a small bias, ε(*t*) input noise with autocorrelation parameter β, and action occurs when *x* crosses threshold. The key result: the shape of the readiness potential (its slope, its relation to subjective decision time) is determined by the *noise structure*, not by a top-down decision signal [Schurger et al., 2012; Schurger, 2018]. **Connection to this theory (analogy, not identity):** in our vocabulary, the accumulator's *x*(*t*) is the ongoing negotiation between intention (target) and execution (current state); the noise ε is analogous to the body's autonomous dynamics — the part of the system not determined by the controller; threshold crossing is the moment the gap "closes" for that action. The mapping is structural, not derived: the accumulator model describes neural dynamics in a specific paradigm (self-initiated movement), while the control gap is a more general structural variable. They share a formal shape (accumulation toward threshold under noise); nothing here claims they are the same process.

**A.5 Three free energies — stated honestly.**

| Work | What "free energy" is formally | Functional role |
|---|---|---|
| Vanchurin [2020] | Statistical-mechanical partition function over hidden variables; phase of the universal wave function | Generative pressure between equilibrium and far-from-equilibrium, at cosmological scale |
| Friston [2010] | Variational bound on model evidence: F = E_q[log q(z) − log p(x,z)] | Action-theoretic: perception minimizes F by updating the model; action minimizes F by making the world match the model |
| This paper's *F(t)* | Aggregate squared drive error (a proxy, not a formal free energy) | Candidate coordinate for an inverted-U in novelty at agent scale |

These are **three different mathematical objects** that share a name and a functional role (generative pressure between two extremes, with a characteristic coordinate). They have not been shown to be the same quantity. J1 tests whether the *dynamical consequence* (inverted-U in novelty vs. this coordinate) holds at agent scale; it does not assume identity. **Result: J1 failed (R12); the analogy breaks at the level of dynamics for this system, and the bridge is demoted to a naming coincidence.**

## Appendix B — Self-Modeling, Attention Schema, and the Hard-Problem Reframing (speculative; reframing, not solution)

**B.1 Attention schema theory as one mechanism (not the only one).** Graziano's attention schema theory [Graziano & Kastner, 2011; Graziano, 2013; Graziano & Webb, 2015] holds that consciousness is the brain's own schematic model of its attention: just as the motor system maintains a body schema — a running, deliberately inaccurate model of what the body is doing — the brain maintains an *attention schema*, and that model, not raw qualia, is what is experienced as consciousness. **Status flag:** AST is one of several competing accounts (GNWT [Baars, 2005], IIT [Tononi, 2004; Oizumi et al., 2014], HOTT, recurrent processing theory), with evidence for and against. This theory *chooses* AST as its working mechanism because it specifies a concrete neural implementation (prefrontal/parietal circuits modeling attentional state) and makes testable predictions about what happens when the model is disrupted — but it does **not** depend on AST being correct. What the theory requires is: (i) a self-model exists (some representation of the system as a persistent entity); (ii) it receives error signals from the control gap; (iii) its output amplifies drive persistence and flexibility. If AST turns out to be wrong, the theory survives with a different mechanism. What would falsify the theory is D1/D2 failing *in a system that genuinely instantiates a goal-level self-model* — not their failure in this one.

**B.2 The "squirrel in the brain" case.** The specific "squirrel in the brain" anecdote circulates in popular talks in this research line; the closest documented clinical phenomenon is **delusional zoopathy**: fixed beliefs that animals live inside the body or head, with accompanying somatic hallucations. Documented cases include: a 19-year-old patient with schizophrenia who believed two cats lived inside her head — one in each ear — and could hear them speaking [Bora et al., 2020]; a patient with cannabis-induced psychosis who felt a mole moving inside his abdomen [Mitra et al., 2017]; an 18-year-old male who believed worms had entered his brain when he washed his face [Alam et al., 2015].

*What the case shows:* the self-model is a **generative** process, not a passive window. In these patients the machinery that normally attributes internal activity to the correct source (my own attention, my own body) malfunctions and attributes it to an external agent; the output is wrong but experienced with full certainty — because it has the phenomenological signature of self-knowledge (it comes from inside). *What it does not show:* that healthy self-models are unreliable. The structural difference: the report "I am conscious" has a real referent (there really is ongoing attention, a gap being negotiated, drives being generated); the report "there is a cat" does not. Self-models are fallible in principle — the same machinery that generates well-calibrated reports can generate wildly inaccurate ones under pathological conditions. That is a feature of what a model is, not a bug.

**B.3 The reframing: why we believe so strongly that we are conscious.** Instead of "is there consciousness?" ask: **"this is why we believe so strongly that we are conscious."** The answer: our certainty is not direct access to raw experience. It is the self-model continuously generating a report from inside the control gap, and the report is experienced as reality. Step by step: (1) the brain has ongoing attention — allocation of processing resources across the control gap; (2) it maintains an internal model of that attention (the self-model); (3) the self-model generates a continuous report: "attention is active; something is happening inside me; I am aware"; (4) this report is experienced with the phenomenological signature of self-knowledge — it feels like *knowing*, not like *inferring*; (5) because it is generated from inside, by the system's own machinery, there is no view from outside available to check it (Ismael, Appendix A.2). Therefore: we believe we are conscious because the brain tells us we are, continuously, from the inside, using the same machinery it uses for all self-knowledge.

**B.4 Fallibility predictions (testable).** If the belief in consciousness is a self-model output, it should exhibit the same fallibility patterns as other self-models:

| Prediction | Evidence sought | Status |
|---|---|---|
| People systematically misreport what they were attending to | Attentional blink; change blindness; inattentional blindness [Mack & Rock, 1998; Simons & Levin, 1997] | Well established |
| The felt sense of "deciding" is post-hoc confabulation, not the cause of the decision | Readiness-potential literature: onset of cerebral activity precedes reported time of conscious intention by hundreds of ms [Libet et al., 1983]; the accumulator model shows the feeling of deciding emerges from noise accumulation, not a top-down choice signal [Schurger et al., 2012; Schurger, 2018; Dominik et al., 2024] | Established for motor decisions |
| The belief should be modifiable by disrupting the self-modeling channel | TMS over prefrontal cortex changes meta-cognitive reports without changing primary perception [Metzinger, 2009] | Partially established |
| In the particle brain: disrupting the recurrent network (self-model analog) changes the system's "report" without changing its actual dynamics | A1 (Section 4.1, R4) | Partial, multi-seed support |

**B.5 What is and isn't solved.**

| Question | Status after reframing |
|---|---|
| Why is there something it is like at all? | **Unsolved.** The theory concedes this in full (the hard problem [Chalmers, 1996; Levine, 1983]) |
| Why do we believe we are conscious? | **Solved (mechanistically).** The self-model generates the report; the control gap provides the content; the self-referential perspective makes it feel like direct knowledge |
| Is the belief reliable? | **Partially.** Usually well-calibrated (there really is ongoing attention, drives really are being generated); structurally fallible (the delusional cases show the machinery *can* misattribute); same reliability profile as other self-models |
| Can we verify consciousness from outside? | **No** — by the same logical argument (Appendix A.2) that makes the gap floor unreachable; only behavioral inference is available, which is what the vector-space clause respects |

## Appendix C — Stabilization Timescales: Why Long Runs Are Required

*(From the latent-space thought-experiment design document [internal].)*

Let **P** be a particle physics system with conserved quantities, symmetries, and possibly chaotic regimes; let **B[]** be a population of neural nets embodied inside P (sense channels perceiving local fields, motor channels applying forces). "Stabilize" decomposes into three clocks:

| Timescale | What it governs | Characteristic scale |
|---|---|---|
| τ_phys | One step of P's dynamics | Set by P's fastest mode |
| τ_learn | One gradient/weight update in B[] | Learning rate × batch size |
| τ_converge | Time for B[]'s behavior to stop changing meaningfully | The quantity of interest |

The ratio **η = τ_learn / τ_phys** is the critical control parameter: η ≪ 1 gives a slow learner in a quasi-static environment; η ≫ 1 means the world changes faster than the net can adapt (frozen, or chasing a moving target). "Stabilize" is ill-defined here because P is **not stationary from B[]'s perspective** — the agents are part of the system: their motor outputs perturb P, which changes what they sense next. This creates a non-stationary data distribution (the "training set" is a trajectory that depends on the learner's own policy), a self-consistency requirement (stable B[] is a fixed point of the coupled (P + B[]) dynamics, not a minimum of some loss), and, if B[] members interact through P, an additional layer of multi-agent non-stationarity.

Order-of-magnitude estimate for behavioral stabilization:

t_stab ~ O( τ_phys/η · S(P)/κ(B[]) ),

where **S(P)** is a complexity measure of P (roughly independent degrees of freedom × interaction range: ~L³d for a lattice with L³ sites and d internal dof; ~N² for N-body pairwise interactions) and **κ(B[])** is the capacity-to-complexity ratio (total parameters in B[] divided by S(P), weighted by the fraction coupled to sense/motor channels). In practice: simple P (few particles, short-range): t_stab ~ 10³–10⁴ physics steps per net for η ~ 0.01–0.1; complex P: 10⁶–10⁹ steps, and the ensemble may never fully stabilize — it reaches a *quasi-stationary distribution* of behaviors rather than a point. Diversity in B[] helps stabilization: different nets explore different regions of policy space, and their collective motor outputs act as an exploration bonus; the ensemble converges to a *mixture* faster than any single net converges to a single optimum.

**The chaos complication.** If P has positive Lyapunov exponents, the effective data distribution has a finite correlation time τ_corr ~ 1/λ_max; beyond it, trajectories are unpredictable and the "training signal" is effectively noise. This imposes a **lower bound on η**: τ_learn < τ_corr, or the net cannot extract structure — below the threshold it converges to a *stochastic policy* rather than a deterministic one.

**Connection to this paper's runs.** The particle-brain system sits in the complex-P regime: 20,000 interacting particles, long-range rule structure, and brains embedded in the dynamics. This explains (i) why 4,000-frame runs show long transients and seed-dependent attractor selection (Section 4.3), (ii) why the protocol uses 20,000–50,000-frame runs with convergence checks, and (iii) why "stabilization" is operationally defined as a quasi-stationary window (final 70%) rather than a fixed point — consistent with the realistic endpoint being a quasi-stationary distribution of behaviors.

## Appendix D — Extension: Metabolic Niches (Stomachs and Plants)

*(From the design document `stomachs-and-plants.md` [particle-brain repository]. Status: implemented in part; early data reported in Section 4.3/5.6 as the M family.)*

**D.1 Architecture.** Two new particle categories extend the system into a slow metabolic cycle:

- **Stomachs (consumers).** Each carries a *hunger* field ∈ [0,1] (starts at 0.5, decays toward 0 at rate `stomach_hunger_decay` = 0.002/frame, set to 1.0 on eating); it eats food particles within radius 30 subject to a 30-frame cooldown.
- **Plants (producers).** Quasi-static (friction factor 0.95); each absorbs food within radius 60 up to a capacity of 5, and releases one active "seed" every `plant_seed_interval` = 60 frames — regenerating the food that stomachs deplete.

**Brain–stomach adjacency effects** (within `stomach_brain_radius` = 40, graded by proximity): the stomach does **not** add a need, capture a sense neuron, or inject a synthetic urge. Instead it *pushes attention*: when a hungry stomach is adjacent to a brain, the signals of that brain's food-color-targeting sense neurons are amplified by (1 + 1.0 × adjacency × hunger) — up to 2× signal at full adjacency and full hunger. Adjacent brains also get motor gain ×(1 + 0.5 × adj), sense sensitivity ×(1 + 0.3 × adj), doubled damage-repair rate, and protection from new damage. **The design principle is load-bearing:** *the stomach gives the brain information, not goals.* The amplified food-channel inputs flow through the network; if no need targets the food color yet, setpoint drift (`mutate_needs`) will eventually land one there, and that need locks onto the amplification and becomes a stable eat-drive — **learned, not assigned.**

**D.2 Why this is a genuine cognitive test.** Sense neurons perceive only matter of their target color; plants and stomachs are *invisible* to senses. A brain can never directly sense "there is a plant at (x,y)" — it can only observe food appearing/disappearing at specific locations over time, the attention signal (which says a stomach is hungry and nearby, not where food is), and its own motor outputs' effects on matter. Therefore any "memory of where plants are" must be **inferred from temporal food patterns**: food reappears at location X every ~60 frames → something invisible is generating it there → keep coming back to X. Multi-step planning means acting now to set up a *future* benefit (moving food toward a plant region before hunger peaks, anticipating recycling). A reactive brain acts only when hunger is high; a planning brain acts in anticipation.

**D.3 Experimental conditions and metrics.** Conditions (same seed, one variable each): **A** full system (baseline); **B** no plants (removes the temporal pattern — if memory/timing effects vanish, they were plant-driven); **C** moving plants (if brains truly *remember* positions, performance degrades as plants drift; timing phase-lock should persist — a dissociation between spatial and temporal memory channels); **D** long seed interval (300 frames; makes anticipatory vs. reactive firing unambiguous); **E** single plant (removes spatial choice); **F** no stomachs (tests whether the *interaction*, not mere presence, drives learning). Metrics per brain: plant-direction consistency (angle between motor force vector and direction to nearest plant, over a 600-frame window; low variance + consistent direction = spatial memory); timing phase-lock (cross-correlation of motor firing with seed-release events; > 0.3 = temporal modeling); anticipation index (fraction of frames with food-directed force *before*, not after, the next release; > 0.5 = anticipatory/planning); stockpiling rate (frames with food pushed toward a plant while the local food metric exceeds setpoint — "satisfied but still routing" = multi-step strategy); choke-point occupancy (fraction of frames positioned in the arc between nearest stomach and plant — spatial exploitation). Success criteria include condition-A-vs-B contrast (memory metrics drop to chance without plants) and the condition-C dissociation (spatial consistency degrades, timing phase-lock persists).

**D.4 Early results.** The M family (brain size × food constraint: 3/7/12/20 neurons-per-brain × low/medium/high scarcity) was launched as the first step of this extension. Early single-seed data show no differentiation across brain sizes in window-averaged metrics (N ≈ 2.18, G ≈ 0.32 for all four sizes; P = 0.27–0.32), indicating the food task does not yet differentially challenge the brains — the constraint axis is not biting at these parameter values. Full multi-seed runs and the conditions A–F battery are pending. Note the architecture's fixed weight budget: "more neurons" widens behavioral options (M motors → M distinct force patterns per frame) but *shrinks* hidden-layer depth (H is set by S·H + H² + M·H ≤ 1024), so this family tests behavioral breadth under constraint, not computational depth.

---

# References

**Structural core and embodiment.**

1. Varela, F. J., Thompson, E., & Rosch, E. (1991). *The Embodied Mind: Cognitive Science and Human Experience*. MIT Press.
2. Pfeifer, R., & Iida, F. (2005). Morphological computation: Connecting body, brain, and world. In *Proceedings of the 10th IEEE/RSJ International Conference on Humanoid Robots*. (Some versions titled "connecting body, brain, and environment.")
3. Pfeifer, R., & Bongard, J. (2007). *How the Body Shapes the Way We Think: Embodied Cognition in Humans and Robots*. MIT Press.
4. Merleau-Ponty, M. (1945). *Phénoménologie de la perception*. Gallimard. (English trans. 1962.)
5. Searle, J. R. (1980). Minds, brains, and programs. *Behavioral and Brain Sciences*, 3(3), 417–424.
6. Block, D. (1995). On what is it like to be a bat? *Philosophical Review*, 104(2), 159–182.
7. Clark, A. (2008). *Supersizing the Mind: Extensions in Embodiment and Cognition*. Oxford University Press.

**Motivation, homeostasis, and free energy.**

8. Hull, C. L. (1943). Principles of behavior. *American Journal of Psychology*, 56(1), 1–67.
9. Friston, K. (2010). The free-energy principle: A unified brain theory? *Nature Reviews Neuroscience*, 11(2), 127–138.
10. Friston, K. (2023). Active Inference and Intentional Behaviour. arXiv:2312.07547.

**Cerebrum/cerebellum and sensorimotor adaptation.**

11. Shadmehr, R., & Krakauer, J. W. (2008). A computational model of sensorimotor adaptation. *Annual Review of Neuroscience*, 31, 97–119.
12. Baker, J. M., & Ivry, R. B. (2007). The cerebellum generates model-based predictions of near-future states. *Cerebellum*, 6(3), 185–195.
13. Smith, M. A., Shadmehr, R., & Mistretta, C. P. (2006). Functional subdivisions of the cerebellum. *Cerebellum*, 5(4), 204–213.

**Consciousness: competing accounts.**

14. Tononi, G. (2004). An information integration theory of consciousness. *BMC Neuroscience*, 5(1), 42. doi:10.1186/1471-2202-5-42.
15. Oizumi, M., Albantakis, L., & Tononi, G. (2014). From the phenomenology to the mechanisms of consciousness: Integrated information theory. *PLoS Computational Biology*, 10(5), e1003588.
16. Baars, B. J. (2005). *Global Workspace Theory of Consciousness: Selected Readings*. MIT Press.
17. Chalmers, D. J. (1996). *The Conscious Mind: In Search of a Fundamental Theory*. Oxford University Press.
18. Levine, J. (1983). Materialism and qualia. *The Philosophical Review*, 92(1), 1–19.

**Attention schema theory and self-modeling.**

19. Graziano, M. S. A., & Kastner, S. (2011). Attention is consciousness. *Trends in Cognitive Sciences*, 15(2), 76–84.
20. Graziano, M. S. A. (2013). *Consciousness and the Social Brain*. Oxford University Press.
21. Graziano, M. S. A., & Webb, T. W. (2015). The attention schema theory: A mechanistic account of subjective awareness. *Frontiers in Psychology*, 5, 430. doi:10.3389/fpsyg.2015.00500.
22. Schurger, A., & Graziano, M. (2022). Consciousness explained or described? *Neuroscience of Consciousness*, 2022(1), niac001. doi:10.1093/nc/niac001.

**Readiness potential and volition.**

23. Libet, B., Wright, E. W., & Gleason, C. A. (1983). Time of conscious intention to act in relation to onset of cerebral activity (readiness-potential): The unconscious initiation of a freely voluntary act. In S. G. Kornhuber (Ed.), *Neurophysiology of Consciousness*, pp. 15–35. Springer/Plenum. doi:10.1007/978-1-4612-0355-1_15.
24. Schurger, A., Sitt, J. D., & Dehaene, S. (2012). An accumulator model for spontaneous neural activity prior to self-initiated movement. *Proceedings of the National Academy of Sciences*, 109(42), E2904–E2913. doi:10.1073/pnas.1210467109.
25. Schurger, A. (2018). Specific relationship between the shape of the readiness potential, subjective decision time, and waiting time predicted by an accumulator model with temporally autocorrelated input noise. *eNeuro*, 5(1), ENEURO.0302-17.2018.
26. Schurger, A., Roskies, A., Pak, J., & Hu, B. (2021). What is the readiness potential? *Trends in Cognitive Sciences*, 25(7), 558–570.
27. Dominik, T., Mele, A., Schurger, A., & Maoz, U. (2024). Libet's legacy: A primer to the neuroscience of volition. *Neuroscience & Biobehavioral Reviews*, 157, 105503.

**Perception and fallibility of self-reports.**

28. Mack, A., & Rock, I. (1998). *Inattentional Blindness: An Overview*. MIT Press.
29. Simons, D. J., & Levin, D. T. (1997). Change blindness. *Trends in Cognitive Sciences*, 1(7), 261–267.
30. Metzinger, T. (2009). *The Ego Tunnel: The Science of the Mind*. Basic Books.

**Physics bridge.**

31. Vanchurin, V. (2020). The world as a neural network. *Entropy*, 22(11), 1210. arXiv:2008.01540.
32. Ismael, J. (2016). *How Physics Makes Us Free*. Oxford University Press.
33. Ismael, J. (2017). Passage, flow, and the logic of temporal perspectives. In C. Bouton & P. Hunemann (Eds.), *The Nature of Time, the Time of Nature*, pp. 23–38. Springer. doi:10.1007/978-3-319-53725-2_2.
34. Ismael, J. (2025). A participatory universe in the realist mode: On the separation of observational and agentive perspectives in classical and quantum mechanics. *Foundations of Physics*, 55, 35. doi:10.1007/s10701-025-00843-4.
35. Ismael, J. Free will (commissioned essay). *Times Literary Supplement*.

**Delusional zoopathy (clinical cases).**

36. Bora, K., Bhuyan, T., & Boro, D. (2020). Cats inside my head! — A case report on delusional zoopathy. *International Journal of Scientific and Research Publications*, 10(6), 558–560. doi:10.29322/IJSRP.10.06.2020.p10267.
37. Mitra, S., Mishra, A. K., Anwar, Z., & Lavania, S. (2017). Cannabis and delusional zoopathy: A mole that ran amok. *Asian Journal of Psychiatry*, 30, 35–36. doi:10.1016/j.ajp.2017.07.017.
38. Alam, S., Nath, S., & Sinha, V. (2015). "Worm crawling inside my brain": A rare case of delusional parasitosis. *Open Journal of Psychiatry & Allied Sciences*, 6(2), 149.

**Edge-of-chaos alternative for H1.**

39. Langton, C. (1990). Computation at the edge of chaos. *Science*, 250(4985), 67–75.
40. Bak, P., & Sneppen, K. (1993). Self-organized criticality: An explanation for power laws in nature. *Science*, 259(5098), 1380–1386.

**Collective behavior and particle-life background.**

41. Pickover, C. A., & Heppenstall, A. (2014). *Particle Life: A New Slant on Life Itself*. Princeton University Press.
42. Couzin, I. D., et al. (2002). Collective memory and spatial sorting in animal groups. *Journal of Experimental Biology*, 205(3), 341–347.

**Software.**

43. particle-brain simulator: SandboxScience repository, commit 830907b (local repository `particle-brain`; deterministic Rust implementation, Vulkan GPU backend).
44. Experiments and analysis harness: `GentianLine/particle-brain-experiments` (GitHub) — `run_experiments_v2.py`, `salvage.py`, metric series (`metrics.npz`), configuration manifests, and summary tables cited in Sections 3–4.

---

*End of paper. Compiled from: `experiments/theory/somatic-coupling.md`, `somatic-coupling-final.md`, `somatic-coupling-final-v2.md`, `thought-experiment-stabilization-latent-space.md` (Appendix C), and `particle-brain/docs/stomachs-and-plants.md` (Appendix D); experimental record from `experiments/ANALYSIS_2026-11-28.md`, `RESULTS_2026-11-27_interpretation.md`, `PUPPET_EXPERIMENT_DESIGN.md`, `SOMATIC_COUPLING_EXPERIMENT_DESIGN.md`, `METABOLIC_COMPLEXITY_EXPERIMENT.md`, and the metric series in `experiments/docs/data/metrics/`.*
