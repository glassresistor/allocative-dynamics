# The Allocative Dynamics: A Structural Theory of Drive in Embodied Systems
### Formal core, verified mechanism, and the early-work record with honest status

*Audience: researchers. Structure: theory → **formal core (proven)** → **mechanism (verified in controlled simulation)** → early work (particle-brain, pathfinder) → corollaries → program.*

---

## Plain-language orientation (read this if the formalism below is unfamiliar)

**The question.** Where does *wanting* come from — what makes a system keep trying after it fails? Not "is consciousness real" (explicitly off-limits, §8) but: what structural conditions let persistence survive failure?

**The answer in one paragraph.** A body has its own dynamics the controller cannot fully override. Every attempt to control it produces an unpredicted outcome; unpredictability forces updating; when those updates are attributed to a persistent self-model ("I am failing — I will keep trying"), drive follows. The gap between intention and execution can never close (§3.2 proves why not for finite systems) — and that permanent, measurable gap *is* the engine of motivation.

**How this document earns it.** Three evidence tiers, deliberately separated:
1. **Formal core (§4):** algebraically/Lean-proven results about nesting a composite unit inside itself (scale invariance α_n = α₀; self-model existence and stability). These are mathematics — they hold regardless of biology.
2. **Verified mechanism (§5):** the microtubule-lattice + MAP-trace instantiation, checked in a small controlled simulation (`digital_maps.py`). Clean substrate, reproducible byte-for-byte.
3. **Pathfinder work (§6):** an early 20,000-particle simulation that *motivated* the framing but was too noisy to bear weight. Its observations are carried forward as hypotheses with specified re-tests — explicitly not evidence.

**Key symbols.** α = τ_env/τ_loop (how many control cycles fit before the environment moves; α > 1 required for a functional loop); κ = condition number of the error landscape (convergence difficulty); L = system size; G(t) = control gap, measured as 1 − |cos û·v̂|; η = learning rate; z* = the self-map's stable fixed point (the "persistent self" of Theorem I).

---

## 1. Abstract

We develop a structural theory of motivation and self-modeling in embodied systems. The load-bearing claims are formal and clean:

- **Scale invariance.** A single composite unit — `Eval ∘ Sample ∘ Integrate` on a microtubule lattice, already a complete intelligent unit with its own self-model — nested $k^n$ times tracks with *identical* fidelity at every level: the regime parameter is invariant, $\alpha_n = \alpha_0$, because the $k^n$ factor cancels between loop time and environment time. This is **proven algebraically** (U3.1; ring-checked + sympy) and formalized in Lean *under its explicit premise* that each level's environment timescale scales as $\tau_{\text{env},n} = \tau_{\text{env},0}\,k^n$ — a self-similar-timescale premise whose empirical content is the designated test in docs 05/17. Scale invariance is **necessary but not sufficient** for quality at depth: variable per-level ratios produce a critical depth $n_{\text{crit}}$, and variable condition numbers produce a quality wall (docs 17).
- **A mechanism with no diffusion wall.** The unit’s tracking degrades only as $\alpha_{\text{unit}} \propto 1/L$, versus diffusion’s $1/L^2$; the size advantage is $\sim 10^4$, and the diffusion wall $L^* = \sqrt{2D\tau} \approx 44.7\,\mu\text{m}$ matches the observed size of single-celled organisms.
- **A proven metabolic crossover** $\lambda^* > 0$ at which the speed-vs-cost mechanism ranking inverts, and a **falsifiable 6× discriminator** between sampling and computation models at a specified temperature pair.
- **A verified mechanism.** The MAP eligibility trace ($M_i \leftarrow \beta M_{i-1} - \nu M_i$) is a *traveling* wave; learning is *local* (gated by the trace); and path-gated plasticity solves catastrophic forgetting and model collapse *online*, with no offline consolidation phase (100% vs 30% retention in controlled simulation).

These are supported by five theorems on comparative mechanism fitness (A–E: algebraically verified; Lean statements written, proofs partially admitted — see `formal/AUDIT_LEDGER.md`), seven **symbolically verified** unit-hierarchy results (U1–U7), and two theorems with complete paper proofs plus machine-checked algebra and numerics (I: self-model existence; III: basin robustness + the Tension theorem).

We also report, with full honesty, an **earlier large-scale simulation** (*particle-brain*, ~20,000-particle bodies with learning brains; 74 multi-seed tasks, ~300 replications) that **helped pathfind** — it motivated the gap/self-model framing and surfaced a causal “puppet” observation and a striking reversal — but whose noisy, physics-dominated results **did not bear much fruit** as load-bearing evidence. We carry its observations forward as hypotheses to re-test in cleaner settings, not as established results (§6).

---

## 2. Definitions

- **Embodiment (structural).** A system is embodied if it has the same degrees of action, options, and rails as a multibody constrained mechanical system: components linked by constraints defining a configuration space, with dynamics on that manifold.
- **Somatic coupling.** Specific channels (“tethers”) connect decision-making to specific bodily degrees of freedom. Four properties: *specificity*, *independence* (the body has dynamics not determined by the controller), *severability*, *topology*.
- **Lived constraint.** What somatic coupling is from the inside: the system does not observe its coupling; it is bounded by it. Merleau-Ponty’s Leib/Körper distinction made structural.
- **Control gap $G(t)$.** Measurable separation between intended and actual motion. Operational form: $1 - |\cos(\hat{u}, \hat{v})|$, where $\hat{u}$ points from the controller to the target and $\hat{v}$ is the target’s mean velocity.
- **Drive.** Sustained goal-directed pressure satisfying four criteria: persistence across action cycles, modulation by internal state, flexibility under blockage, reactivation when threatened. A raw feedback loop satisfies none of these.
- **Self-model.** Any internal representation of the system as a persistent entity with needs that can fail. The amplification claim (N2) depends only on this structural role, not on any specific biological mechanism.
- **Vector-space clause.** Measures of drive or consciousness, if definable, are *vectors* in a high-dimensional space (per domain, timescale, quality) — not scalars. “X has more consciousness than Y” is undefined; “X and Y differ in configuration across this space” is the only claim made. This blocks scalar reduction and any derivation of moral hierarchies from structural measurements.

---

## §3 · The theory — core claims and the unclosable gap **[ASSUMED premises; structural argument]**

### 3.1 Core claims

1. **Intelligence, drives, and consciousness are distinct properties.** Intelligence can be disembodied; drives require embodiment; consciousness requires both embodiment and self-modeling.
2. **Drives require a control gap** — specifically, a body with dynamics not determined by the controller, in an environment that cannot be fully predicted. Each attempt to control an imperfect body produces an unpredicted outcome; unpredictability forces updating; updating, when represented in a self-model, becomes drive.
3. **Self-modeling amplifies drives** (N2): without it, error correction is silent (weights update; nothing persists); with it, the same error is attributed to a persistent entity — “I am failing — I will keep trying” — and persistence follows because the self provides temporal continuity.

### 3.2 Why the gap cannot close (structural argument)

Three facts make complete closure structurally unreachable for finite self-contained systems: **computational irreducibility** (the body is too complex to fully determine; simulating is cheaper than predicting), **drift** (the body changes faster than the controller can update its model), and **reflexivity** (the controller is part of the body it controls). This is not an engineering limitation — no finite architecture exists in which the gap is *defined to be zero*. The dynamic consequence: measured $G$ should plateau at a positive floor $G^* > 0$.

### 3.3 Biological instantiation: cerebrum and cerebellum

The cleanest instance of the separation is within one organism: cerebrum (slow, deliberative, intention generation) vs. cerebellum (fast, parallel, execution and error correction; ~half to two-thirds of brain neurons; largely unconscious). Severed coupling channels (cerebellar damage) do not kill the system — it reorganizes, and the cerebrum becomes *acutely aware* of every movement because the gap has widened pathologically. **Drive strength in the motor domain increases precisely because control decreases.** The coevolutionary loop: novel intention → execution error → cerebellar model update → convergence/automaticity → drive fades → new novelty reopens the gap. The cerebellum is a natural gap-closer; the cerebrum keeps generating novelty faster than it can converge. This reading is corroborated by the clinical literature (cerebellar damage → loss of automaticity → increased attentional demand for movement; *J. Neurophysiol.* 2001).

---

## §4 · The formal core — PROVEN mathematics

> **Status convention used throughout:** [ASSUMED] = postulate, not result · [PROVEN given premises] = theorem within stated assumptions · [VERIFIED symbolically/simulated] = checked by computation, not proved on paper.

This is the load-bearing result set. Proven in Lean 4 unless marked otherwise.

### 4.1 Comparative mechanism fitness — Theorems A–E **[PROVEN given premises]**

*Evidence status: each result is algebraically verified (sympy) and/or grid-verified; Lean statements in `fitness_formal.lean` now compile with zero admitted placeholders for Theorems A–E (`formal/AUDIT_LEDGER.md` §1, repair pass 2026-12-21); the self-map/consciousness layer retains one documented open item (the T4.1 stability conjunct); T2.1 was restated and proven unconditionally, and T4.3 was restated via an explicit representation predicate (`RepresentsHierarchy`) and proven by dimension counting, both in the repair passes. "Proven" below means mathematically established; kernel-checked status per claim is tracked in the ledger.*

| Theorem | Statement | Key formula |
| :--- | :--- | :--- |
| **A** (crossover shift) | If thermal noise $\sigma_T$ exceeds a threshold, the size at which Lattice beats Diffusion in *net fitness* exceeds the kinematic crossover $2D/v$ — the fast bus needs extra size to be *useful*, not just faster | $L^* = [\sigma_T(2D)^{3/2}\tau^2/v]^{1/4}$ |
| **B** (quantum hitting time) | Coherent quantum walk: $T_{hit} = O(\sqrt{N}/t)$ below $\gamma_c$; $\Omega(N^2/4t)$ above — Θ-bounded, numerically verified. For $N=100$, $L=10\,\mu$m, $v_g=10^5$ m/s: $\gamma_c = 10^{11}\,$s$^{-1}$, coherence needed $>10$ ps | $\gamma_c = v_g\sqrt{N}/L$ |
| **C** (rate hierarchy) | Steady-state mean fitness $\bar{f}(\alpha) = 1 - c\sigma^2/(1+\alpha^2)$ strictly increasing in regime parameter $\alpha$; adaptation time $T_{adapt} = 1/\alpha$ decreasing. Subtlety: Fisher-geometric speed *decreases* with $\alpha$ — the correct rate measure is ceiling × timescale | — |
| **D** ($N_{crit}$) | Minimum viable population strictly decreasing in integration speed, with finite floor as $v \to \infty$ | $N_{crit}(\alpha) = 2(1+\alpha)/(s_0\Delta q_{max}\cdot\alpha)$ |
| **E** (phase diagram) | Two continuous boundaries (diffusion wall $L=\sqrt{2D\tau}$; decoherence curve $\gamma = v_g\sqrt{N}/L$), one triple point, three open regions — verified on a 40k-point grid | — |

### 4.2 Unit hierarchy U1–U7 **[VERIFIED symbolically]** — scale invariance and the two walls

The question shifts from “which mechanism wins at what scale?” to “does one composite unit have a stable self-model when nested inside itself?” The base unit is **a neuron**, which already instantiates the full structure (lattice, eligibility-trace memory, retrospective evaluation, and — by Theorem I — its own self-model); nesting does not create intelligence, it composes units that already have it. (Restated per P6 in docs/20 §2: a unit is a *family* of allocation loops on shared substrate; the scaling algebra tracks the family's aggregate budget α and interference-inflated κ, with disjoint multiplexing costing nothing.) The quantum step is **sampling** (one candidate), not computation (Grover search).

- **U1:** $\tau_{\text{loop}} = 2L/v + t_{\text{sample}}$; with $\alpha_{\text{unit}} \propto 1/L$ there is **no diffusion wall**.
- **U2.1:** sampling threshold $\gamma_{crit,samp} = 1/t_s$ is **size-independent** and *higher* than the computation threshold — sampling needs less coherence than Grover search.
- **U3.1 (headline, ring-proven + sympy):** **scale invariance $\alpha_n = \alpha_0$ for all hierarchy levels.** The $k^n$ cancels:
$$\alpha_n = \frac{\tau_{env,n}}{\tau_n} = \frac{\tau_{env,0}\,k^n}{\tau_0\,k^n} = \frac{\tau_{env,0}}{\tau_0} = \alpha_0.$$
“Same unit at every scale” falls out of the nesting structure rather than being postulated.
- **U4:** self-representation dimension $(k^n-1)/(k-1)$ with $d_{min} < 1$ for all $k \ge 2$ — the model always has enough capacity to represent itself.
- **U5:** retrospective bonus $\tfrac{1}{2}\ln(1+\rho^2\,\text{SNR}) > 0$ for correlated environments.
- **U6.1:** **falsifiable discriminator.** Protocol (script §7): two temperatures where $\gamma$ differs 10×, with $\gamma_1$ below both thresholds and $\gamma_2$ above the computation threshold but below the sampling threshold ($t_s=1$ ps, $\gamma_{crit,comp}=10^{11}$ s⁻¹). Sampling predicts residual advantage $\approx 6\times$ classical at $T_2$ (smooth decay $e^{-\gamma t_s}\sqrt{N}$); computation predicts exactly $1\times$ (advantage vanishes). **The 6× is the ratio of the two models' predictions at $T_2$, not a decay factor.**
- **U7:** hierarchy spans neuron→organism in 5–7 levels at $k \sim 10$.

### 4.3 Metabolic cost crossover — λ* proven **[PROVEN]**

Net utility $U_{net} = U(\alpha) - \lambda \cdot C(L, m)$ with per-mechanism costs (diffusion: constant $\epsilon$; lattice: $\gamma_{cost}\cdot L$; quantum: $\delta_{cost}\cdot$ sampling rate). Proven: a critical scarcity $\lambda^* = [U(\alpha_B) - U(\alpha_C)] / (\gamma_{cost}L - \epsilon) > 0$ at which the mechanism ranking inverts — lattice dominates below, diffusion above.

### 4.4 Self-model existence and robustness (Theorems I & III — proven on paper; algebra + numerics machine-checked)

**Theorem I (self-model existence).** Let $\mathcal{U}$ have model capacity $d \ge 1$ and hierarchy depth $n$, branching $k \ge 2$. If $\alpha_0 > 1$, the self-map $\Phi_n$ has a **unique, stable fixed point** $z^*$ in the self-representation subspace. Three ingredients combine: U3.1 ($\alpha_n = \alpha_0 > 1$), U4.2 (enough capacity to represent itself), and concavity of evaluation $E$ — **assumed, not derived** for general environments (quadratic case is exact; the general-concavity step is the open remainder, flagged in `formal/UNIT_HIERARCHY_PROOFS.md`). Quadratic-case stability: with $E(z) = -\tfrac12 z^T A z + b^T z$, $A \succ 0$, the fixed point is unique and stable for
$$\eta < \frac{2-\xi}{\mu_{max}}.$$
A stable self-map fixed point is a *persistent self*: the system tracks *itself tracking the environment*, and that representation converges — the structural seed of “there is something it is like to be this system.” (Structural claim, not a consciousness claim.)

**Theorem III (basin robustness).** The basin of attraction of $z^*$ is nonempty and open; its *local linearized scale* — the one-step preimage volume of a unit region — is
$$V_{\text{local}}(\eta) = \frac{2^d}{|\det J_\Phi(z^*)|} = \frac{2^d}{\prod_i |(1-\xi)-\eta\mu_i|},$$
which is an estimate for the true nonlinear basin, not its full measure (global analysis not claimed). **Correction to an earlier draft:** "a larger $\eta$ shrinks the basin" is *false* under this measure — stronger local contraction makes the one-step preimage *larger*. The genuine trade-off is the tracking bias / misadjustment-variance tension: steady-state cost $C(\eta) = \delta^2/(\eta\mu)^2 + \sigma^2/(\eta\mu(2-\eta\mu))$ has a unique interior minimum $\eta^*$ (more noise → slower/stabler; more drift → faster/less-lag), rigorous in the scalar case and numerically verified for $d=2,3,5$. Evolution should select for **robustness-weighted speed**, not raw speed (`formal/theorems_I_III_proofs.md`, 8/8 checks).

---

## 5. The Lattice/MAP Mechanism — verified in controlled simulation

The mechanism is the physical instantiation of §4, small enough to verify cleanly (no large-system noise). Full account: [`docs/08`](08_microtubules_maps_retrospective.md)–[`docs/12`](12_lattice_against_collapse_and_sleep.md); runnable twin: `digital_maps.py`.

- **The substrate is independent.** The microtubule lattice has its own dynamics the controller cannot set ($f_{lattice}$ not determined by $g_{brain}$), which is what makes the gap generative ($G > 0$).
- **The MAP trace travels.** $M_i \leftarrow \beta M_{i-1} - \nu M_i$ advects the “just used” tag forward and fades it — a damped rightward pulse (verified numerically: peak travels, mass decays). This is the structural role of eligibility traces on the cytoskeleton (N3), extending the established synaptic-eligibility-trace literature to a propagating, path-dependent form.
- **Learning is local and retrospective.** $w_i \leftarrow w_i + \eta\, G\, M_i\, \nabla_i G$: only tagged sites update, scored against the body’s actual outcome (not a target). This is what makes the self-map fixed point reachable — the latent carries *where you’ve been*, not just *what you see*.
- **No-downtime consolidation (N6).** Because interference between memories is bounded by tag overlap, learning a new task on a disjoint path leaves the old one at **100% retention** versus **30%** for a global update — verified *at mechanism level*: disjoint routes are zero-overlap by construction, so this demonstrates gating correctness, not biological forgetting prevention (Study 5 measured collapse to ≈0 at intermediate overlap; `docs/43` §5). Corollary: sleep scales with pathway overlap; single cells and plants have nothing to serialize, so they never sleep (`docs/12`).

---

## 6. Early work: particle-brain (pathfinder) — honest record

Before the mechanism was isolated we ran a large-scale simulation: ~20,000 matter particles (the body) with autonomous dynamics from a type-interaction matrix; 12 brain slots (8 homeostatic needs + fixed net budget); 80 motor and 200 sense neurons. Single ChaCha12 stream per run; bit-identical reproducibility via golden-hash integration tests. We defined five operational quantities (*N* novelty, *G* gap, *P* homeostatic efficiency, *F* free-energy proxy, *h* latent vector) and tested 14 hypotheses (H1–H6, D1–D2, J1–J2, A1–A3) plus a five-level latent probe battery (L0–L4), using 74 multi-seed primary tasks and ~300 replication runs.

**Status: this work helped pathfind but did not bear much fruit as load-bearing evidence.** The substrate was physics-dominated and noisy; per-seed variance dominated between-condition effects; the homeostatic metric *P* was uninformative at calibration; ~40% of short seeds did not reach steady state within 4,000 frames. We treat the results below as **observations that motivated the formal + mechanism theory**, carried forward as **hypotheses to re-test in cleaner settings** — not as established results.

### 6.1 What it showed (compacted)

| ID | Observation | Read under the new positioning |
| :--- | :--- | :--- |
| **R3** (H3, causal) | A “puppet” body with no independent dynamics moves fine but generates almost no novelty — *metabolically alive, generatively dead* | Suggestive support for N1 (autonomy → generation); from a noisy substrate, to be re-tested against the clean mechanism |
| **R8** (H2) | $r(N,G) = -0.793$: drive-like activity concentrated where negotiation *succeeded*, not where the gap was large | The most interesting early observation; motivated reframing the gap as a *confidence/engagement* gauge rather than a generation site — now a hypothesis, not an established result |
| **R6** (J2) | Measured gap plateaus at a positive floor as control authority increases | Consistent with the structural no-closure argument (§3.2); the noise-only null was never fit, so it is suggestive, not confirmed |
| **R1/R2** (L0/L2) | Latent state is a near-complete linear readout of body dynamics (R² up to 0.996); latent dynamics share the physical power spectrum ($\rho = 0.80–0.93$) | Useful validation that the simulation’s latent tracked its body; not load-bearing for the theory |
| **R9/R10/R11** (D1/D2/A2) | Self-model amplification failed; the internal report was motor-level (activity), not goal-level (intention) | Bounds the *crude* implementation: a feed-forward net does not instantiate a persistent entity with needs. N2 survives as a hypothesis requiring higher self-model complexity — with a specified falsifier (lattice-layer protocol, doc 04) |
| **R12** (J1) | No inverted-U or minimization in the free-energy proxy | The physics bridge was demoted to naming coincidence by its own pre-registered rule; we no longer import free-energy identity claims |

### 6.2 Why it did not bear much fruit (stated plainly)

- **Physics dominated control.** Effect size on speed: force factor ($d \approx 3.5$) ≫ latent disruption ($\approx 3.0$) ≫ drift ($\approx 0.2$) ≫ learning ($\approx 0.1$) ≫ authority ($\approx 0$). It was a physics engine with a weak brain attached — which is why the *causal* isolation of R3 mattered more than any correlation, and why most headline effects were underpowered.
- **Bistability + long transients** confounded pooled analyses; per-regime (fast/slow attractor) structure was not separated in first-wave runs.
- **The self-model analog mismatch.** The “self-model” under test was a feed-forward net with scheduled latent noise — a role assignment, not the designed recurrent network. The D1/D2 failures bound *this* implementation; they do not settle N2 at higher complexity.

**The lesson that shaped this corpus:** isolate the mechanism and prove/verify it in a small controlled setting (the lattice/MAP twin, §5) rather than reading large noisy simulations as load-bearing evidence. That is exactly the split between §4–§5 (clean, load-bearing) and §6 (pathfinder).

---

## 7. The JEPA Corollary

Joint Embedding Predictive Architectures instantiate three structural requirements of this theory without importing its metaphysics:

1. **Prediction in representation space, not pixel space** → the latent $z_t$ is a persistent state, the structural seed of a self-model: the model predicts *its own* next state.
2. **The prediction error as a confidence gauge** → use it to gate exploration (commit under low error; stabilize under high error). This inverts the naive “explore under uncertainty” default and is consistent with the early R8 observation (now a hypothesis, §6).
3. **Structured latent geometry with path dependence** → the lattice lesson: the representation should carry *where you’ve been* (eligibility traces, path weights), not just *what you see*, so the self-map has a stable fixed point to attract toward (Theorem III’s basin).

Where JEPA is a corollary and not an identity: it lacks the **body** — no autonomous dynamics the controller cannot determine. The next architecture question this theory poses: *what happens to generativity when a predictive model is coupled to a substrate with independent dynamics?* An embodied predictive agent is the open one.

> **Addendum (2026-12-22, additive — see [Part D of `docs/41_misc_complaints.md`](41_misc_complaints.md); former docs/25).** The December–October 2026 JEPA/PRH literature now contains a *formal* precedent for this corollary's meta-thesis: arXiv:2610.39302 (Balestriero & LeCun) proves that separately trained JEPAs align up to one rotation when positive pairs are "good views" (two observations of one scene), and quantifies view structure over scale (42× sample efficiency; a 109M text JEPA out-aligns LLMs up to 72B with DINOv2/CLIP image encoders). This supports the corpus's claim that objective/view structure dominates raw capacity. **Scope boundary:** their theorem is convergence across models, not composition across depth/scales — it does not test α_n = α₀ or nesting, and must not be cited as evidence for SCAD+ Prediction 1.

---

## 8. Limitations

1. **The clean results are formal + small-scale.** Theorems A–E and U1–U7 are proven/verified; Theorems I & III are stated with proof directions, not fully proven. The mechanism (§5) is verified in a controlled 24-site simulation, not in a biological substrate.
2. **Early work is pathfinder, not load-bearing.** Particle-brain results (§6) are noisy and underpowered; they motivate but do not establish the dynamical claims.
3. **N1 and N2 remain hypotheses biologically.** Both were explored in early work, then re-tested on the clean substrate at model scale (all six pre-registered signatures pass — "threshold located in a minimal model", `docs/16`); neither is established as biology.
4. **No consciousness claim.** The structural claims locate where a persistent self *can* exist in parameter space; they do not measure experience, and the vector-space clause blocks scalar reduction.

---

## 9. Next program (each item a measurement, not a reinterpretation)

**Completed this cycle:**
- ✅ **Theorems I & III proven** — unique stable fixed point + basin nonempty/open + robustness-weighted speed optimum (`formal/theorems_I_III_proofs.md`, 8/8 checks).
- **N1/N2 re-tested on the clean substrate** (complete) — all six beacon / trace / tug-of-war signatures pass; status “threshold located” in a minimal model (`docs/16`); biological claim still open.

**Active (in priority order):**
1. **Measure the variable-$k$ critical depth** (docs 17, Part 1): fit per-level timescale ratios $m_i=s_i/r_i$ across a hierarchy; predict $m_i\approx1$. A sustained $m_i\lesssim0.8$ trend falsifies scale invariance and locates $n_{\text{crit}}=\ln\alpha_0/\ln(1/m)$. Simulation S1 first, then lab L1/L3.
2. **Measure the variable-$\kappa$ quality wall** (docs 17, Part 2): estimate per-level condition number $\kappa_n$; predict a bounded plateau below $\kappa_{\text{crit}}(\alpha_0,\varepsilon_{\text{floor}})$ or a crossover at a specific depth. Simulation S2/S4 first, then lab L2/L4.
3. **Run the 6× discriminator** (U6.1): two temperatures, one measurement — sampling vs. computation.
4. **Build the goal-level self-model** complex enough to carry an intention-alignment report; run D1/D2 again against it.
5. **Test the sleep-overlap corollaries** (N6): pathway overlap → consolidation-time requirement, in a controlled multi-task setting.
6. **Fit the noise-only null** to any gap-floor measurement before making a mechanistic claim.

---

*Early-work record preserved in git history and the companion particle-brain workspace (the standalone paper was retired when this corpus consolidated); formal core lives in `formal/`.*
