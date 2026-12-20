# The Allocative Dynamics: A Structural Theory of Drive in Embodied Systems
### Full theory, formal core, and experimental results with honest status

*Audience: researchers. Source of truth: `somatic-coupling-research-paper.md` (95 KB) + `formal/` Lean sources.*

---

## 1. Abstract

We develop and empirically test a structural theory of motivation in embodied systems. Central claim: sustained goal-directed behavior (*drive*) is not computed and emitted by a controller; it is a pressure generated in the **gap between intention and execution**, where the body has dynamics not determined by the controller. A second, novel claim: a **self-model** — any internal representation of the system as a persistent entity with needs — amplifies drive, converting silent error correction into sustained re-engagement after failure and flexible strategy generation under blockage.

We instantiate the theory in *particle-brain*, a deterministic 2D system in which populations of learning neural nets act on a ~20,000-particle body through motor neurons; the body's autonomous dynamics come from an interaction matrix the brains cannot override (the structural analog of somatic coupling). We define five operational quantities — novelty rate *N*, intention–execution gap *G*, homeostatic efficiency *P*, free-energy proxy *F*, latent output vector *h* — and test 14 hypotheses (H1–H6, D1–D2, J1–J2, A1–A3) plus a five-level latent-space probe battery (L0–L4), using 74 multi-seed primary tasks and ~300 replication, dose-response, and causal-isolation runs.

Results split into three groups. **Positive:** the latent state is a near-complete linear readout of body dynamics (R² up to 0.996); latent dynamics share the physical system's power spectrum (ρ = 0.80–0.93); body autonomy is constitutive of novelty under causal isolation (puppet experiment); disruption of the latent state produces a clean monotonic dose-response (r = −0.9997) with a partially invariant homeostatic report; behavior degrades smoothly under perturbed physics; and the measured gap plateaus above zero as control authority increases. **Negative:** no inverted-U in novelty vs. control authority (saturated, physics-dominated regime); the predicted gap–novelty correlation is *inverted* (r = −0.793 — the system explores when succeeding, not struggling); self-model amplification predictions failed; and the internal report tracks activity level rather than intention alignment.

The formal core comprises five Lean-proven theorems on comparative mechanism fitness (A–E), seven symbolically verified unit-hierarchy results (U1–U7) including scale invariance $\alpha_n = \alpha_0$, a proven metabolic crossover $\lambda^*$, and a fully specified binary experimental discriminator (6× predicted model difference at two temperatures).

---

## 2. Definitions

- **Embodiment (structural).** A system is embodied if it has the same degrees of action, options, and rails as a multibody constrained mechanical system: components linked by constraints defining a configuration space, with dynamics on that manifold.
- **Somatic coupling.** Specific channels ("tethers") connect decision-making to specific bodily degrees of freedom. Four properties: *specificity*, *independence* (the body has dynamics not determined by the controller), *severability*, *topology*.
- **Lived constraint.** What somatic coupling is from the inside: the system does not observe its coupling; it is bounded by it. Merleau-Ponty's Leib/Körper distinction made structural.
- **Control gap $G(t)$.** Measurable separation between intended and actual motion. Operational form: $1 - |\cos(\hat{u}, \hat{v})|$ averaged over brains, where $\hat{u}$ points from brain to target-color centroid and $\hat{v}$ is that color's mean velocity.
- **Drive.** Sustained goal-directed pressure satisfying four criteria: persistence across action cycles, modulation by internal state, flexibility under blockage, reactivation when threatened. A raw feedback loop satisfies none of these.
- **Self-model.** Any internal representation of the system as a persistent entity with needs that can fail. The amplification claim depends only on this structural role, not on any specific biological mechanism (e.g., attention schema theory).
- **Operational quantities.** *N(t)*: rate of change of spatial structure (windowed ΔShannon entropy of joint color–position distribution). *P(t)*: fraction of homeostatic setpoints satisfied. *F(t)*: aggregate squared drive error (local proxy only). *h(t)*: the brain's latent output vector.
- **Vector-space clause.** Measures of drive or consciousness, if definable, are *vectors* in a high-dimensional space (per domain, timescale, quality) — not scalars. "X has more consciousness than Y" is undefined; "X and Y differ in configuration across this space" is the only claim made. This blocks scalar reduction and any derivation of moral hierarchies from structural measurements.

---

## 3. The Theory

### 3.1 Core claims

1. **Intelligence, drives, and consciousness are distinct properties.** Intelligence can be disembodied; drives require embodiment; consciousness requires both embodiment and self-modeling.
2. **Drives require a control gap** — specifically, a body with dynamics not determined by the controller, in an environment that cannot be fully predicted. Each attempt to control an imperfect body produces an unpredicted outcome; unpredictability forces updating; updating, when represented in a self-model, becomes drive.
3. **Self-modeling amplifies drives** (the novel claim): without it, error correction is silent (weights update; nothing persists); with it, the same error is attributed to a persistent entity — "I am failing — I will keep trying" — and persistence follows because the self provides temporal continuity.

### 3.2 Why the gap cannot close (structural argument)

Three facts make complete closure structurally unreachable for finite self-contained systems: **computational irreducibility** (the body is too complex to fully determine; simulating is cheaper than predicting), **drift** (the body changes faster than the controller can update its model), and **reflexivity** (the controller is part of the body it controls). This is not an engineering limitation — no finite architecture exists in which the gap is *defined to be zero*. The dynamic consequence: measured $G$ should plateau at a positive floor $G^* > 0$. Tested by J2.

### 3.3 Biological instantiation: cerebrum and cerebellum

The cleanest instance of the separation is within one organism: cerebrum (slow, deliberative, intention generation) vs. cerebellum (fast, parallel, execution and error correction; ~half to two-thirds of brain neurons; largely unconscious). Severed coupling channels (cerebellar damage) do not kill the system — it reorganizes, and the cerebrum becomes *acutely aware* of every movement because the gap has widened pathologically. **Drive strength in the motor domain increases precisely because control decreases.** The coevolutionary loop: novel intention → execution error → cerebellar model update → convergence/automaticity → drive fades → new novelty reopens the gap. The cerebellum is a natural gap-closer; the cerebrum keeps generating novelty faster than it can converge.

### 3.4 Formal core (Lean 4)

**Original framework — comparative mechanism fitness (Theorems A–E, all proven):**

| Theorem | Statement | Key formula |
| :--- | :--- | :--- |
| **A** (crossover shift) | If thermal noise $\sigma_T$ exceeds a threshold, the size at which Lattice beats Diffusion in *net fitness* exceeds the kinematic crossover $2D/v$ — the fast bus needs extra size to be *useful*, not just faster | $L^* = [\sigma_T(2D)^{3/2}\tau^2/v]^{1/4}$ |
| **B** (quantum hitting time) | Coherent quantum walk: $T_{hit} = O(\sqrt{N}/t)$ below $\gamma_c$; $\Omega(N^2/4t)$ above — Θ-bounded, numerically verified | $\gamma_c = v_g\sqrt{N}/L$ |
| **C** (rate hierarchy) | Steady-state mean fitness $\bar{f}(\alpha) = 1 - c\sigma^2/(1+\alpha^2)$ strictly increasing in regime parameter $\alpha$; adaptation time $T_{adapt} = 1/\alpha$ decreasing. Subtlety: Fisher-geometric speed *decreases* with $\alpha$ — the correct rate measure is ceiling × timescale | — |
| **D** ($N_{crit}$) | Minimum viable population strictly decreasing in integration speed, with finite floor as $v \to \infty$ | $N_{crit}(\alpha) = 2(1+\alpha)/(s_0\Delta q_{max}\cdot\alpha)$ |
| **E** (phase diagram) | Two continuous boundaries (diffusion wall $L=\sqrt{2D\tau}$; decoherence curve $\gamma = v_g\sqrt{N}/L$), one triple point, three open regions — verified on a 40k-point grid | — |

**Unit-hierarchy modification (U1–U7, symbolically verified):** the question shifts from "which mechanism wins at what scale?" to "does one composite unit — `Eval ∘ Sample ∘ Integrate` on a microtubule lattice — have a stable self-model when nested inside itself?" The base unit is **a neuron**, which already instantiates the full structure (lattice, eligibility-trace memory, retrospective evaluation, and — by Theorem I — its own self-model); nesting does not create intelligence, it composes units that already have it. The quantum step is **sampling** (one candidate), not computation (Grover search). Headline results: $\tau_{loop} = 2L/v + t_{sample}$ with $\alpha_{unit} \propto 1/L$ (**no diffusion wall**, U1.3); sampling threshold $\gamma_{crit,samp} = 1/t_s$ is size-independent and higher than the computation threshold (U2.1); **scale invariance $\alpha_n = \alpha_0$ for all hierarchy levels** (U3.1, ring-proven — "the same unit at every scale" falls out of the nesting structure rather than being postulated); self-representation dimension $(k^n-1)/(k-1)$ with $d_{min} < 1$ for all $k \geq 2$ (U4); retrospective bonus $\frac{1}{2}\ln(1+\rho^2\text{SNR}) > 0$ for correlated environments (U5); **falsifiable discriminator: 6× factor difference** between sampling and computation models at a specified temperature pair (U6.1); hierarchy spans neuron→organism in 5–7 levels at $k \sim 10$ (U7).

**Metabolic layer:** net utility $U_{net} = U(\alpha) - \lambda \cdot C(L, m)$ with per-mechanism costs (diffusion: constant $\epsilon$; lattice: $\gamma_{cost}\cdot L$; quantum: $\delta_{cost}\cdot$ sampling rate). Proven: a critical scarcity $\lambda^* = [U(\alpha_B) - U(\alpha_C)] / (\gamma_{cost}L - \epsilon) > 0$ at which the mechanism ranking inverts — lattice dominates below, diffusion above.

**Open theorems (stated, proof directions specified):** I (self-model existence: unique stable fixed point of the self-map under local concavity of evaluation $E$); III (consciousness as attractor basin: basin volume $\sim 1/|\det J_\Phi|$; faster loops shrink the basin — a genuine fitness-vs-robustness tension with an interior optimum).

---

## 4. Experimental System and Metrics

**particle-brain:** deterministic Rust/Vulkan simulation. ~20,000 matter particles (the body) with autonomous dynamics from a type-interaction matrix; 12 brain slots (each: 8 homeostatic needs as `(target, setpoint, scale, gain)` quadruples + fixed 1024-float net budget); 80 motor neurons (tethers); 200 sense neurons. Single ChaCha12 stream seeded per run; bit-identical reproducibility via golden-hash integration tests. The control gap is specifically: how much does matter's actual trajectory deviate from what neuron forces alone would produce?

**Operational metrics:** *N* (windowed Δentropy of 16×16 color–position grid), *G* (cosine alignment proxy, averaged over brains), *P* (fraction of needs with |error| < 0.5), *F* (clamped squared error sum), *h* (concatenated `neuron_mods`), speed, $T_{reengage}$ (frames to ≥90% of pre-perturbation *P*), vdiv (velocity-direction entropy). Final-70% windowing; five-seed pooling for headline tests; permutation nulls (10⁴ shuffles) for significance claims.

---

## 5. Results: The Honest Scoreboard

### 5.1 Positive results

| ID | Result | Evidence |
| :--- | :--- | :--- |
| **R1** (L0, PASS) | Latent state is a near-complete linear readout of body dynamics | Ridge regression R² = 0.989 (speed), 0.990 (momentum), 0.929 (entropy); replications up to 0.996 |
| **R2** (L2, PASS) | Latent dynamics share the physical system's timescale | Power-spectrum correlation 0.799 primary; 0.83 / 0.928 replications. Lyapunov comparison inconclusive (reported as such) |
| **R3** (H3, PASS — causal) | Body autonomy is constitutive of novelty | Puppet redesign: dead-body arm (rules zeroed, electrical off: N ≈ 0.007–0.009) validates isolation; PUPPET (rules zeroed, strings kept, high authority: moves at speed 33–54 but N = 0.72–1.33) vs AUTONOMOUS control (identical authority: speed 164–655, N = 1.09–1.89). **Autonomy, not authority, drives novelty.** Caveats stated: measured *G* does not collapse in puppet mode; per-seed variance large |
| **R4** (E4+A1, PASS / partial) | Strong monotonic dose-response to latent-state disruption | N = 0.949 → 0.836 → 0.688 → 0.443 as ds: 0 → 0.1 (r = −0.9997); *P* invariant across all levels (0.076–0.103). Five-seed A1: report metrics ΔG ≤ 0.09, ΔP ≤ 0.03 in all pairs while speed drops in 3/5 seeds — partial multi-seed report/dynamics dissociation |
| **R5** (L4, PASS) | Behavior degrades smoothly under perturbed physics | Force factor 1.0 → 0.25 without retraining: N = 1.006 → 0.766 → 0.394 → 0.268, no collapse or threshold — level-4 evidence (the law, not the trajectory) |
| **R6** (J2, holds as stated) | Gap plateaus above zero as authority increases | *G* in narrow band ≈ 0.32–0.38 across full sweep and gain up to 20. Honest caveat: a noise-only engineering floor or the cosine measure's ceiling produces the same asymptote; mechanism vs. exogenous noise unseparated |

### 5.2 Negative results (reported with equal weight)

| ID | Result | Consequence for the theory |
| :--- | :--- | :--- |
| **R7** (H1, FAIL) | No inverted-U in novelty vs. control authority across 105-run grid + extended family (\|r\| < 0.27; regression R² = 0.008) | System sits in a **saturated regime**: physical forces dominate control signals over the entire tested range. H1 demoted — it was never the theory's distinctive claim (edge-of-chaos dynamics predict inverted-U generically) |
| **R8** (H2, FAIL as specified; most interesting result) | r(N, G) = **−0.793**: strong *anti*-correlation. The system generates novelty when **succeeding**, not struggling. Partial corr(N, P \| G) = 0.036: homeostatic efficiency does no independent work | **Restatement of the central claim is forced if it replicates:** drive-like activity does not grow *in* the gap; it concentrates where negotiation succeeds. The gap is a stability indicator / confidence gauge, not an error signal driving exploration. Three live interpretations: (1) risk-sensitive policy (explore under slack, stabilize under strain) — inverts active-inference-style "explore under uncertainty"; (2) metric artifact (N conflates rule-change transients; G has its own dynamics); (3) saturation confound. Distinguishing requires per-regime analysis + recalibrated P + longer runs |
| **R9** (D1, FAIL) | No monotonic increase in $T_{reengage}$ with disruption level across two waves | The amplification prediction is absent in this system |
| **R10** (D2, FAIL) | No systematic difference in post-blockage repertoire diversity between intact and disrupted self-model | Blockage constrains motion in both conditions; the brain's state does not protect against it |
| **R11** (A2, FAIL) | corr(h, G) = −0.034 mean across five seeds; 0/5 significant vs. shuffle null | Combined with R1: the internal report is a **motor-level signal** (how much am I moving?), not a **goal-level signal** (am I achieving my intention?). *This is the mechanistic reason R9 and R10 fail — there is no goal-level self-model to amplify* |
| **R12** (J1, FAIL) | Aggregate drive error *F* barely varies (~61–93); no interior peak in N vs. F; *F(t)* trends flat-to-increasing (+0.4 to +1.4 per 4k-frame segment) — no evidence of free-energy minimization | Per the theory's own pre-registered decision rule, the physics bridge is **demoted to a naming coincidence** for this system. The three "free energies" (Vanchurin / Friston / this paper's proxy) are different mathematical objects sharing a name; the analogy breaks at the level of dynamics here |
| **R13** (H6, not supported) | Frozen controller gives *highest* activity and novelty in first wave; learning slightly reduces both | Long-run (≥50k-frame) comparisons in progress |
| **R14** (H4, unresolved) | Drift 0.001 *reduces* activity; 0.005 *increases* it — non-monotonic, timescale-confounded | Open pending long-run temporal readouts |

### 5.3 Structural observations

- **Physics dominates.** Ranking manipulations by effect on speed: force factor (d ≈ 3.5) ≫ latent disruption (d ≈ 3.0) ≫ drift (d ≈ 0.2) ≫ learning (d ≈ 0.1) ≫ authority (d ≈ 0). The system is a physics engine with a weak brain attached — which is precisely why the *causal* isolation of R3 matters more than any correlation.
- **Bistability.** At least two dynamical regimes (slow mode: period ~300–3,000 frames; fast mode: period ~2 frames) set by initial conditions. Per-seed variance dominates between-condition effects; pooled analyses understate per-regime effects.
- **Homeostatic metric uninformative at current calibration** (*P* clusters 0.05–0.10 with little variation). Recalibration required before H2's triangle can be re-tested in revised form.
- **Long transients.** ~40% of short base seeds do not reach steady state within 4,000 frames; effects measured during convergence are flagged as confounded (as happened with L1).

---

## 6. Discussion: What Each Outcome Means for Meaning and Priorities

**R3 (causal PASS) is the strongest result** because it survived a design that first validated its own isolation. Novelty in this system is a property of the body's independence — a puppet body "metabolically alive, generatively dead" is exactly what a closed gap should look like. *Priority: retain as core claim; note the operational caveat that measured G did not collapse in puppet mode (the cosine proxy is insensitive to actuation alignment).*

**R8 (inversion) is the most important negative result.** If interpretation 1 (risk-sensitive policy) survives per-regime and long-timescale replication, the theory's central claim must be restated from "drives grow in the gap" to **"drive-like activity concentrates where negotiation succeeds; the gap measures engagement, not generation."** This is a genuine revision of active-inference-style exploration predictions, not a reinterpretation. *Priority: recalibrate P; analyze per-regime (fast/slow modes); run 50k-frame comparisons. Each is a specific measurement.*

**R9/R10/R11 (amplification failure) bound the claim precisely.** The distinctive content — self-model amplification — is falsified *in this system*, and R11 explains why: an 8–20 hidden-unit feed-forward net does not instantiate a representation of the system as a persistent entity with needs. What remains is generic control-gap dynamics with a phenomenological gloss. The amplification claim survives only as a hypothesis requiring (i) higher self-model complexity, (ii) longer timescales, or (iii) both — and it dies if no adequate goal-level self-model shows D1/D2 effects. *Priority: build the goal-level self-model (lattice-layer test protocol in `04_ml_engineering.md`); retain the falsification condition.*

**R12 (J1 failure) is a model of epistemic discipline.** The bridge was pre-registered with its own demotion rule, and the data triggered it. *Priority: stop importing free-energy identity claims; keep only the structural observation that a two-class degrees-of-freedom split (slow structure / fast state) recurs across scales.*

**R6 (J2 holds as stated) requires the noise-only null before any mechanistic claim.** *Priority: fit the control-theoretic noise-only model to the same data.*

---

## 7. The JEPA Corollary

Joint Embedding Predictive Architectures (LeCun's program; I-JEPA, V-JEPA) instantiate three structural requirements of this theory without importing its metaphysics:

1. **Prediction in representation space, not pixel space** → the latent $z_t$ is a persistent state, the structural seed of a self-model: the model predicts *its own* next state.
2. **The prediction error is a confidence gauge, per R8** → use it to gate exploration (commit under low error; stabilize under high error), inverting the naive "explore under uncertainty" default.
3. **Structured latent geometry with path dependence** → the lattice lesson: the representation should carry *where you've been* (eligibility traces, path weights), not just *what you see*, so that the self-map has a stable fixed point to attract toward (Theorem III's basin).

Where JEPA is a corollary and not an identity: it lacks the **body** — no autonomous dynamics the controller cannot determine. Per R3, that is exactly the component without which novelty generation collapses. The next architecture question this theory poses: *what happens to generativity when a predictive model is coupled to a substrate with independent dynamics?* (The particle-brain system is a first answer; an embodied JEPA agent is the open one.)

---

## 8. Limitations

1. **Single substrate.** All runs are one computation; by the theory's own criteria no result here establishes consciousness. Positive results are necessary evidence only.
2. **Proxy metrics.** *G* is a cosine-alignment proxy (insensitive to actuation alignment in puppet mode); *P* is uninformative at current calibration.
3. **Self-model analog mismatch.** The "self-model" under test is a feed-forward net with scheduled latent-state noise — a role assignment, not the designed recurrent network. Negative D1/D2 results bound this implementation; they do not settle the amplification claim at higher complexity.
4. **Convergence and regimes.** Long transients + fast/slow attractor structure confound pooled analyses; several first-wave runs were re-run or are in progress.
5. **Statistical power.** Headline claims rest on five-seed pooling — adequate for large effects (R4, R8), not small ones (D1, D2).
6. **GPU nondeterminism.** Identical GPU runs can differ in final hash (Vulkan/RADV); CPU-level determinism is enforced by golden hashes.

---

## 9. Next Program (Each Item a Measurement, Not a Reinterpretation)

1. Recalibrate the homeostatic metric *P*; re-test H2's triangle in revised form.
2. Per-regime analysis across the fast/slow attractor modes.
3. 50k-frame long-time comparisons for H4, H6, D1.
4. Build a self-model complex enough to carry a goal-level report; run the lattice-layer test protocol (beacon / trace / tug-of-war).
5. Fit the noise-only null to J2 before any mechanistic claim.
6. Run the temperature-pair discriminator experiment (U6.1): 6× predicted difference between sampling and computation models.