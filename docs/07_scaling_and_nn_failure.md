# The Math of Scaling Intelligence: Why Nested Cells Scale and Flat Networks Don't
### The unit-hierarchy result, the self-model at scale, and the precise structural failure of current neural networks

*Audience: anyone who wants the actual mathematics. This is the centerpiece — the other docs are projections of it.*

---

## Plain-language orientation (read this before §1)

**The question, concretely.** A single neuron (~10 µm) already tracks its environment well and keeps a memory of what it just did. Stack thousands of them and you get an organ — but does the *quality* of tracking survive? For diffusion-limited systems the answer is no: grow past ~45 µm and signaling can't keep up (that's roughly the size ceiling for single-celled organisms). Yet brains scale to meters with the same mechanism at every level. This document derives **why** — and then shows that today's neural networks fail at exactly this step, for mathematical rather than empirical reasons.

**The answer in one paragraph.** The cell doesn't rely on diffusion alone; it runs a composite loop (integrate → sample one candidate → evaluate against the real outcome) whose time grows only *linearly* with size. When you nest such units — organ inside organism, k children per parent — both the loop time and the environment's timescale grow by the same factor kⁿ, so their ratio α = τ_env/τ_loop stays **identical at every level**. That cancellation (U3.1) is why quality survives nesting; it is necessary but not sufficient — two failure modes remain (variable ratios → a critical depth where the loop stops; unbounded conditioning κ → a quality wall), and both are quantified in docs 17.

**Why flat networks fail, in one sentence.** Depth in a stack of heterogeneous projections preserves no quantity across layers: there is no α to cancel, no shared timescale, so adding depth adds capacity but not scope — and with no body whose dynamics the controller can't determine, the outputs are pattern-matching rather than generation.

**Symbol map used below:** τ_loop = time for one integrate–sample–evaluate cycle (2L/v + t_sample); α = τ_env/τ_loop (control budget; α > 1 required); κ = condition number of the error landscape (convergence difficulty); L = size; v = lattice signal speed; D = diffusion coefficient; G(t) = control gap between intention and execution.

---

## 0. The question in one line

**A single neuron is already a complete intelligent unit** — it runs the composite operator on its own microtubule lattice, keeps an eligibility-trace memory of which pathways it used, evaluates *retrospectively* against the outcome, and maintains a self-model. It is not a passive component waiting to be wired into something smarter. The question this document asks is therefore sharper: **why does *nesting* many such already-intelligent neurons produce an organ with the *same quality* of intelligence, rather than just a bigger, noisier lump?** A diffusion-limited system that gets bigger hits a hard wall (its tracking quality goes to zero). Biological intelligence does not hit that wall — it scales from one neuron's ~10 µm cytoskeleton to a meter-scale brain with the *same* mechanism at every level. This document derives why, and then shows that current neural networks fail at exactly this step, for structural reasons that are mathematical, not empirical.

---

## 1. The unit that scales

The framework's core move is to stop asking "which of three mechanisms (diffusion C / lattice B / quantum A) wins at what scale?" — a *comparison* problem with crossover points — and instead say: **there is one composite operator**, and every cognitive organ from sponge to cortex is that operator **nested inside itself**.

$$\mathcal{U} \;=\; \texttt{Eval} \circ \texttt{Sample} \circ \texttt{Integrate}$$

run on a microtubule lattice. The three stages:
- **Integrate** — a signal traverses the lattice of length $L$ at speed $v$;
- **Sample** — one quantum (or stochastic) tunneling event generates *a candidate* (sampling, not Grover computation). **Boundary:** this is a single noisy sampling event — stochastic or tunneling — which is exactly what the Tegmark decoherence bounds (*Phys. Rev. E* 2000) allow for warm tissue; the theory never requires sustained quantum coherence.
- **Eval** — the candidate is evaluated retrospectively against the outcome, updating the model.

The loop time for one cycle around a ring of length $L$:

$$\boxed{\tau_{\text{loop}} \;=\; \frac{2L}{v} + t_{\text{sample}}} \qquad (\text{U1.1, ring-proven})$$

with the limit $\tau_{\text{loop}} \to 2L/v$ when $L \gg v\,t_s$ (U1.2). The regime parameter for the unit is $\alpha = \tau_{\text{env}}/\tau_{\text{loop}}$: how many integration cycles complete before the environment changes meaningfully.

**The first scaling advantage (U1.3–U1.4):** unlike diffusion, where $\alpha_C = 2D\tau/L^2 \to 0$ as $L$ grows (the *diffusion wall*), the unit's tracking degrades only as $\alpha_{\text{unit}} \propto 1/L$. The ratio of maximum viable sizes is

$$\frac{L_{\max}^{\text{unit}}}{L_{\max}^{\text{diff}}} \;\sim\; 10^{4}.$$

A diffusion-limited tracker dies above $L^* = \sqrt{2D\tau}$. With biological values ($D=10^{-9}$ m²/s, $\tau=1$ s):

$$L^* = \sqrt{2\cdot10^{-9}\cdot 1} \;=\; 4.47\times10^{-5}\text{ m} \;=\; \mathbf{44.7\,\mu m},$$

which is the observed size of single-celled organisms — the hard size limit for diffusion-limited signaling in a second-timescale world. The lattice unit removes this wall by four orders of magnitude. **This is why a *neuron* — already a complete intelligent unit at ~10 µm — can be nested into an organ:** the mechanism that makes one neuron track well does not degrade as you nest it, so intelligence compounds across levels instead of washing out.

---

## §2 · The scaling theorem — αₙ = α₀ (U3.1) **[PROVEN given premises]**

The scale-invariance result is clean and, *within its assumptions*, not an assumption but a consequence of the nesting structure. It is ring-proven in Lean and verified by substitution in sympy. **Honesty note (stated before the math):** the proof takes as its second premise that the environment seen by level $n$ changes on exactly $k\times$ the timescale of the level below ($\tau_{\text{env},n}=k\,\tau_{\text{env},n-1}$). That self-similar-timescale premise is where the real scientific content lives — it is an *empirical* claim about whether neural hierarchies actually have self-similar timescale structure, not something the algebra settles. The theorem shows that *if* nesting is genuinely self-similar in timescale, then scale-invariance follows with no free parameter; the open question is whether biology satisfies the premise (§2 test).

**Setup.** A hierarchy of depth $n$: level 0 is a single unit on a lattice of size $L_0$; level 1 is $k$ level-0 units coordinated by a parent; level 2 is $k$ parents, etc. The coordination rule: the parent's model is the average of its children's models plus an inter-child communication correction.

**Claim.** If the base loop runs ($\alpha_0 > 1$) and P3 holds (each level's environment timescale scales by k, $\tau_{\text{env},n}=k\,\tau_{\text{env},n-1}$), then $\alpha_n = \alpha_0$ for **all** $n$.

**Proof.** Two facts about nesting:
1. The loop time at level $n$ is $k$ times that below it: $\tau_n = k\,\tau_{n-1}$, hence $\tau_n = \tau_0\,k^n$.
2. The environment *as seen by* level $n$ changes on the timescale of its sub-units completing cycles: $\tau_{\text{env},n} = k\,\tau_{\text{env},n-1}$, hence $\tau_{\text{env},n} = \tau_{\text{env},0}\,k^n$.

Therefore:
$$\boxed{\alpha_n \;=\; \frac{\tau_{\text{env},n}}{\tau_n} \;=\; \frac{\tau_{\text{env},0}\,k^n}{\tau_0\,k^n} \;=\; \frac{\tau_{\text{env},0}}{\tau_0} \;=\; \alpha_0.}$$

The $k^n$ cancels. Within those two premises, this follows with no free parameter.

**What this theorem does and does not do (and the test).** The algebra proves *consistency*: self-similar nesting has no scale at which tracking quality must degrade — there is no hidden parameter that breaks as $n$ grows. It does **not** prove biology nests this way. The load-bearing empirical content is premise 2 — that each level's environment changes on $k\times$ the timescale of the level below. That is a *measurable* statement about hierarchical timescale structure, not something the Lean proof settles. **Designated test:** measure the ratio of characteristic timescales between adjacent levels (in the particle-brain hierarchy first, then in neural data); a systematic departure from $k$ falsifies the transfer. That measurement — not the proof — is what converts this centerpiece from dimensional analysis into an empirical claim.

**Two hidden uniformity assumptions (see docs 17).** The cancellation above uses a *single* ratio $k$ at every level, and the per-level quality that follows (Theorem I's rate, §4) depends on the condition number $\kappa$ with no cross-level variation stated. docs 17 makes both explicit functions of depth and shows each produces a distinct wall absent from the uniform analysis: (i) if loop-time-growth and env-timescale-growth stop matching ($m_i=s_i/r_i\neq1$), $\alpha_n$ drifts and crosses $\alpha=1$ at a finite **critical depth** where the loop stops running; (ii) even with $\alpha$ invariant, each level must satisfy $\kappa_n<\kappa_{\text{crit}}(\alpha_0,\varepsilon_{\text{floor}})$ to converge within its env window, else a **quality wall** appears. Net: $\alpha_n=\alpha_0$ is *necessary but not sufficient* for quality at depth; nesting removes the diffusion wall but not a conditioning wall.

**Why this matters.** It removes the most controversial postulate in any "same mechanism at every scale" theory — you no longer have to argue *why* evolution would use the same unit from sponge to cortex. Given genuine nesting, it *has to*: any deviation from self-similarity would require the environment at level $n$ to fluctuate on a timescale that is **not** $k$× the level below — which would mean the levels aren't actually nested the way biology shows them to be.

The remaining questions are not "is it the same unit?" (yes, by theorem) but **"does the unit have a stable self-model?"** (§4) and **"how robust is that self-model?"** (§5).

---

## 3. Intelligence scaled by networks of neurons

This is where the math becomes biology — and where the point that *neurons themselves are intelligent* does the work.

**The base level is not a dumb substrate; it is a neuron, which already has the full structure.** A single neuron runs $\mathcal{U} = \texttt{Eval}\circ\texttt{Sample}\circ\texttt{Integrate}$ on its own microtubule lattice: it integrates signals across that lattice, samples candidate responses, and evaluates them retrospectively against the outcome. It keeps an eligibility-trace memory (MAPs) of which pathways it used, and — by Theorem I in §4 — because $\alpha_0>1$ and it has enough model capacity to represent itself, it possesses a **stable self-model**. In other words, *intelligence and self-modeling exist at the single-neuron level first.* Nesting does not create them; it starts from units that already have them. (An early large-scale simulation — *particle-brain*, treated here as pathfinder work rather than load-bearing evidence — produced negative self-model-amplification results; those bound a crude *implementation* of the base unit, not the neuron itself, which biology shows to carry the structure.)

**The hierarchy has a physical size.** With branching factor $k\sim10$ and base-neuron scale $L_0\sim10\,\mu$m, the nesting spans **neuron → organism in 5–7 levels** (U7.1):

| Level | Physical scale | Biological analog |
|:---:|:---|:---|
| 0 | ~10 µm | a single neuron — itself a complete intelligent unit with its own self-model |
| 1 | ~100 µm | cortical column / ganglion (neurons nested under shared coordination) |
| 2 | ~1 mm | nucleus-scale circuit |
| 3 | ~1 cm | association area |
| 4 | ~10 cm | lobe |
| 5–6 | ~m | whole brain / organism |

**Because $\alpha_n = \alpha_0$, nesting already-intelligent neurons scales *scope* without degrading *quality*.** This is the precise sense in which intelligence is scaled by networks of neurons: a cortical column tracking its inputs at quality $\alpha_0$ hands that same-quality signal to a lobe, which hands it to the whole brain — each level seeing a slower, coarser environment (its children's completed cycles) but tracking it with *identical* fidelity. The network is not a sum of cells; it is the **same intelligent unit run at $k^n$ scales**, and the $k^n$ cancels in $\alpha$. A lobe is not "smarter" than a neuron in kind — it is the same kind of self-modeling, tracking process, operating on a slower, larger environment.

**The within-system instance: cerebrum and cerebellum.** The cleanest biological proof that the gap is between *two components with independent dynamics*, not between "brain" and "body":

| Component | Role | Dynamics |
|:---|:---|:---|
| Cerebrum | intentions, goals; drive generation | slow, deliberative, serial |
| Cerebellum | execution, timing, error correction | fast, parallel; ~⅓–⅔ of all neurons; largely unconscious |

The cerebellum is a **natural gap-closer**: its success condition (perfect coordination) is exactly the condition under which conscious awareness of movement stops. The coevolutionary loop: *(1)* cerebrum generates a novel intention → *(2)* cerebellum executes with its current model, producing error → *(3)* error updates the cerebellar model → *(4)* over repetitions the model converges and movement becomes automatic → *(5)* drive in that domain fades → *(6)* a new novel intention reopens the gap. The gap never fully closes because **the cerebrum keeps generating novelty faster than the cerebellum can converge** — the world is generatively novel.

The **axe test**: damage the cerebellum and the system does not die; it reorganizes — and the cerebrum becomes *acutely aware* of every movement, because the intention–execution gap has widened pathologically. **Drive strength in the motor domain increases precisely because control decreases.** This is the theory's signature prediction, and it is a scaling statement: the same gap mechanism that operates in one neuron's lattice operates across the cerebrum/cerebellum split.

---

## §4 · The self-model at scale — Theorem I **[proven on paper; machine-checked algebra + numerics]**

**Statement.** Let $\mathcal{U}$ have model capacity $d\ge1$ and the hierarchy depth $n$, branching $k\ge2$. If $\alpha_0>1$ and P3 holds (so that $\alpha_n=\alpha_0>1$ at every level), the self-map $\Phi_n$ has a **unique, stable fixed point** $z^*$ in the self-representation subspace.

Three ingredients combine:
1. **U3.1 given P3:** $\alpha_n = \alpha_0 > 1$ for all $n$ — the loop runs at every level; if P3 fails, this premise can fail at depth even though it holds algebraically under self-similar timescales.
2. **U4.2 (proven):** the self-representation dimension is $d_{\text{self}}(n) = (k^n-1)/(k-1)$, and $d\cdot k^n \ge d_{\text{self}}(n)$ for all $n$ when $d\ge1$ — i.e. $d_{\min}<1$ for all $k\ge2$: **the model always has enough capacity to represent itself.**
3. **T4.1 (proof direction):** if the evaluation function $E$ is strictly concave, $\Phi$ has a unique stable fixed point for $\eta < (2-\xi)/\mu_{\max}$.

**The stability computation (quadratic case).** Write $E(z) = -\tfrac12 z^T A z + b^T z$ with $A$ positive definite. The fixed point $(A + \tfrac{\xi}{\eta}I)z^* = b$ is unique since the matrix is positive definite. The Jacobian:
$$J_\Phi \;=\; (1-\xi)I - \eta A, \qquad \text{eigenvalues } (1-\xi) - \eta\mu_i,\; \mu_i>0.$$
Stability requires $|(1-\xi)-\eta\mu_i|<1$ for all $i$; the binding constraint is
$$\boxed{\eta \;<\; \frac{2-\xi}{\mu_{\max}}}.$$

**Why this is intelligence, not just learning:** a stable self-map fixed point is a *persistent self*. The system doesn't just track the environment; it tracks *itself tracking the environment*, and that representation converges. That is the structural seed of "there is something it is like to be this system." (The theory is explicit that this is a structural claim, not a consciousness claim — see §6.)

---

## §5 · Robustness at scale — Theorem III and the fundamental tension **[proven on paper; basin volume measured in simulation, docs/42 Approach F]**

**Statement.** The basin of attraction of $z^*$,
$$\text{Basin}(z^*) = \{z_{0} : \Phi_n^t(z_{0})\to z^*\},$$
is non-empty (open dense) if the fixed point is stable. Its volume sets robustness:
$$V \;\sim\; \frac{2^d}{|\det J_\Phi|} \;=\; \frac{2^d}{\prod_i |(1-\xi)-\eta\mu_i|}.$$

**The tension (this is the deep result).** Faster loops (larger $v$, smaller $\tau_{\text{loop}}$) permit a larger learning rate $\eta$ before instability — but higher $\eta$ raises tracking variance while lowering lag. So:
- faster integration → better tracking → higher mean fitness $\bar f$;
- higher $\eta$ → less lag but more misadjustment noise → *less robust* self-representation.

The steady-state cost $C(\eta) = \delta^2/(\eta\mu)^2 + \sigma^2/(\eta\mu(2-\eta\mu))$ has a unique interior minimum $\eta^*$ — **not maximum speed, but the speed that best balances adapting fast and keeping a stable self.** This is the Tension Theorem (`formal/theorems_I_III_proofs.md` §3): rigorous in the scalar case, numerically verified for $d=2,3,5$; evolution should select for robustness-weighted speed, not raw speed. *(Audit correction: an earlier draft said "a larger $\eta$ shrinks the basin" via $V\sim 2^d/|\det J_\Phi|$ — that direction is false under the correct measure (stronger contraction → *larger* one-step preimage); $2^d/|\det J_\Phi|$ is only a local linearized scale, and robustness is governed by the bias/variance trade-off above.)*

**The Fisher-speed subtlety (Theorem C) sharpens this.** The steady-state mean fitness is *increasing* in $\alpha$:
$$\bar f(\alpha) = 1 - \frac{c\sigma^2}{1+\alpha^2} \quad (\uparrow),$$
and adaptation time $T_{\text{adapt}}=1/\alpha$ is *decreasing* — but the Fisher-geometric speed
$$v_F = \frac{c\sigma^2\sqrt{2}}{1+\alpha^2} \quad (\downarrow)$$
is **decreasing** in $\alpha$. Slow trackers have *more variance to select on* (higher initial rate) but a lower ceiling and longer time. The correct evolutionary rate is **ceiling × timescale**, not instantaneous Fisher speed:

| $\alpha$ | $\bar f(\alpha)$ | $v_F$ |
|:---:|:---:|:---:|
| 0.2 | 0.038 | 1.360 |
| 1 | 0.500 | 0.707 |
| 10 | 0.990 | 0.014 |
| $10^4$ | 1.000 | ~0 |

Optimizing the wrong quantity (instantaneous rate) is a concrete, mathematical failure mode — and it is exactly what standard training does (§7).

---

## §6 · Flat stacks of projections, not nested units — where NNs structurally fail (no scale invariance, no control gap, no path memory, no self-prediction)

**The thesis: current NNs are *flat stacks of projections*, not *nested composite units*.** Every scaling property biology gets for free from nesting must be hand-built in a network, and none of them are present. The failures are structural and mathematical, not "we need more data."

> **Important caveat on this diagnosis (added after review).** This section identifies properties that biological systems have *and* standard flat architectures lack. It does NOT claim these absences are the *sole or primary* reason deep networks fail to scale in practice. Several significant counterpoints deserve acknowledgment:
>
> 1. **Residual connections and multi-scale attention already address some structural gaps.** Skip connections partially restore information preservation across depth; U-Nets, transformers with hierarchical attention, and dense connectivity patterns do implement forms of nesting. The diagnosis applies most cleanly to vanilla feedforward/transformer stacks without such modifications.
> 2. **The dominant empirical failure modes of deep learning are optimization pathology (vanishing/exploding gradients, loss landscape topology) and distribution shift**, not missing nesting per se. A theory that explains why biology scales but doesn't explain why ResNet-152 trains successfully is incomplete as a general account of NN scaling.
> 3. **The diagnosis selects features favorable to the proposed alternative.** By choosing "nesting" as the criterion for successful scaling, it risks circularity: any architecture can be shown to lack some property SCAD values. This doesn't make the observation wrong — shared-timescale structure genuinely matters for tracking quality — but it means the diagnosis should be read as identifying one necessary ingredient among many, not a complete explanation.
>
> The constructive corollary below remains useful as an architectural checklist, but readers should treat it as *one lens* on scaling rather than *the* structural diagnosis.

| # | Structural requirement (theorem) | Biology gets it from… | Current NN has… | Consequence |
|:---:|:---|:---|:---|:---|
| 1 | **Scale invariance** $\alpha_n=\alpha_0$ (U3.1) | Nesting: both $\tau$ and $\tau_{env}$ scale by $k^n$, cancel | A stack of *heterogeneous* projections; layer 50 is not the "same unit" as layer 1 at a higher scale — no nesting, no cancellation | **Depth ≠ scaling.** Adding layers adds capacity, not self-similar scope. There is no theorem guaranteeing tracking quality holds at depth. |
| 2 | **Control-gap floor** $G^*>0$ (J2; §2.5) | The body has dynamics the controller cannot determine (reflexivity, drift, computational irreducibility) — so the gap *cannot* be defined to be zero | A forward pass is deterministic given weights + input; intention and execution are the same computation, so $G=0$ **by construction** | An early causal observation (*particle-brain*, pathfinder work): a closed-gap “puppet” body is "metabolically alive, generatively dead." This is *why* current NNs are elite pattern matchers that don't generate novelty or drive — they maintain; they don't grow. |
| 3 | **Path-dependent learning** (dimer/MAP rule $w_i\leftarrow w_i+\eta G M_i\nabla_i G$, trace propagation $\beta M_{i-1}$, decay $-\nu M_i$) | Eligibility traces make learning *local in space* with a built-in forgetting timescale $\beta/\nu$ | Global backprop updates *all* weights by gradient; no locality, no path memory, no forgetting timescale | The latent carries **what you see**, not **where you've been** → no stable self-map fixed point to attract toward (Theorem III's basin is empty because there is no persistent state structure). |
| 4 | **Self-prediction / goal-level self-model** (§2.4; R11) | $z_t$ predicts its *own* next state; the report tracks intention alignment | The model predicts the *data*, not itself; and it has no body to have intentions *about* | No persistent "I." R11 showed amplification fails when the self-report is motor-level (activity) rather than goal-level (intention); a pure NN is further still, because there is no execution gap to attribute. |
| 5 | **Cost-aware mechanism selection** (metabolic layer; $\lambda^*>0$ proven) | Objective $U_{net}=U(\alpha)-\lambda C(L,m)$; a proven crossover $\lambda^*=[U(\alpha_B)-U(\alpha_C)]/(\gamma_{cost}L-\epsilon)$ at which speed-vs-cost ranking inverts | The training objective has **no** $\lambda\cdot C$ term; no cost-aware switching | The system cannot know when to *pay for speed* vs *save and explore*. It runs its "fast bus" regardless of energy economics — the exact strategic error §2 of the exec doc flags. |
| 6 | **Correct rate measure** (Theorem C) | $\bar f\cdot T$ (ceiling × timescale); $v_F$ *decreases* with $\alpha$ | Optimizes instantaneous gradient signal $\propto v_F$ proxy | The "faster is better" intuition is mathematically wrong: it over-weights initial rate and under-weights the ceiling. A concrete, provable mismatch between the training objective and the quantity that actually selects. |

**The one-sentence version (with caveat):** *Depth in a flat stack of heterogeneous projections preserves no quantity across layers — there is no α to cancel and no shared timescale structure.* This is mathematically precise for vanilla stacks, but as noted above, it ignores architectural modifications that partially address the gap and overstates the case by treating nesting as uniquely sufficient when optimization pathology and distribution shift are also major failure modes. The statement identifies a real structural asymmetry between biological hierarchies and unmodified flat networks; whether closing this asymmetry alone would produce scalable AI is an open question.

**The constructive corollary (what a network that scales would need):** (i) a *composite unit* (`Eval ∘ Sample ∘ Integrate`) repeated as the atomic block, not arbitrary projections; (ii) an explicit *body* — a substrate with dynamics the controller cannot determine — so the gap has a floor and generativity survives; (iii) *path-dependent* updates with eligibility traces so the latent is persistent (Theorem III basin non-empty); (iv) *self-prediction* so $z_t$ models its own next state (goal-level report); (v) a *cost layer* $\lambda C(L,m)$ in the objective. JEPA-style predictive models gesture at (iv) but lack (ii) — which is exactly the component without which novelty generation collapses. **The open architecture question this theory poses: what happens to generativity when a predictive model is coupled to a substrate with independent dynamics?** These five requirements are the defining spec of **Nested Self-Modeling Networks (NSN)** — the architecture class of the information-science extension **SCAD+** (docs 21). Naming used throughout: biological theory = **SCAD**, extension = **SCAD+**, architecture class = **NSN**.

---

## 7. The numbers that anchor the scaling story (verified)

| Quantity | Value | Source |
|:---|:---|:---|
| Diffusion wall $L^*=\sqrt{2D\tau}$ | **44.7 µm** | Theorem E; biological $D,\tau$ |
| Triple point $(L^*,\gamma^*)$ | $(44.7\,\mu m,\;2.24\times10^{10}\,s^{-1})$ → coherence **44.7 ps** | Theorem E |
| Boundary ordering $L_{max}^C < L_{max}^A \le L_{max}^B$ | $44.7\,\mu m < 1\,mm \le 1\,km$ | Theorem E (quantum's max size is *smaller* than classical — coherence is a local phenomenon) |
| Quantum critical rate $\gamma_c = v_g\sqrt{N}/L$ at $L=10\,\mu m$ | $1.0\times10^{11}\,s^{-1}$ → **10 ps** | Theorem B |
| Size advantage $L_{max}^{unit}/L_{max}^{diff}$ | $\sim 10^4$ | U1.4 |
| Hierarchy depth neuron→organism at $k\sim10$ | **5–7 levels** | U7.1 |
| $N_{crit}$: diffusion vs lattice/quantum ($L=10^{-4}$ m) | **~40,000 → ~40** (finite floor $2/(s_0\Delta q_{max})$) | Theorem D — the transition from "tens of thousands" to "forty" happens between diffusion and lattice speeds |
| Fisher speed $v_F$ vs $\alpha$ | decreasing: 1.360 ($\alpha{=}0.2$) → ~0 ($\alpha{=}10^4$) | Theorem C |

---

## 8. Epistemic boundary (stated once, applied here)

The self-map fixed point and its basin are **structural** claims about where a persistent self can exist in parameter space. They do not establish that anything is conscious: the system is one computation, there is no causal separation between "mind" and "body," only structural separation within one substrate. Positive results are *necessary* evidence for the dynamics; the vector-space clause blocks any scalar reduction of drive or consciousness — so none of the scaling math above licenses a claim like "this network is more conscious than that one." What it does license: a precise account of *why nested units scale and flat stacks don't*, and a falsifiable specification of what a scaling architecture must contain.