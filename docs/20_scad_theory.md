# SCAD — Scaled Cellular Allocative Dynamics
### The biological theory, named and unified: one goal-seeking allocation manifold, nested from cell to organism

*This is the synthesis document for the biological side of the corpus. It gives the theory a name, states its core object, lists its postulates and proven theorem stack, and points to where each claim is established or tested. The information-science extension is [docs 21 (SCAD+)](21_scad_plus_neural.md). Detailed derivations live in docs 03/07/16/17/18/19 and `formal/`.*

---

## Read this first: the whole theory in five sentences

1. **A cell is a resource-allocation problem.** It must decide how to spend scarce energy, molecules, and attention among competing uses — grow, move, repair, reproduce — and it scores each decision against what actually happened.
2. **That scoring loop is the basic unit of biological intelligence:** integrate a signal → sample one candidate response from noise → evaluate that candidate retrospectively against real outcomes (`Eval ∘ Sample ∘ Integrate`).
3. **Bigger bodies are the same loop nested inside itself.** An organ is many cells running this loop; a brain is many organs doing the same — and each level's environment changes on exactly the timescale its own loop can track.
4. **That proportionality is algebraically proven *given* its one empirical premise:** because loop time grows linearly with size while environments grow quadratically slower per level, the ratio α ("how many cycles fit before the world moves") stays identical at every scale — so quality survives nesting. The cancellation itself is Lean-proven; whether biology satisfies the timescale self-similarity it rests on (P3) is the designated open measurement (§2).
5. **Everything else in this document is bookkeeping** around those five claims: which are proven, which are postulates, which are open measurements, and what would falsify each.

> **Symbol glossary — every letter-number reference in this document, with its name.**
>
> | Symbol | Name | Plain meaning |
> |:---:|:---|:---|
> | 𝒰 | the Allocative Dynamics operator (the composite loop) | Eval ∘ Sample ∘ Integrate as one pipeline — the whole theory in three words; there is no controller outside it deciding anything in advance |
> | α | the loop budget | τ_env/τ_loop: how many complete sense→try→see-what-happened cycles fit inside one meaningful change of the environment. Pure ratio, no units |
> | κ (κ_eff, κ_crit) | conditioning / condition number (effective; critical tolerance) | How badly small errors get amplified when solving for an update — "how hard is it to converge." Practice lowers κ; below α=1 nothing converges regardless of κ |
> | L | unit size | Length scale of the allocating body/unit along its cytoskeleton |
> | v | signal transport speed | How fast a signal crosses the lattice. Loop time grows linearly in L (2L/v) while diffusion costs grow quadratically — that exponent gap is the ~10⁴ "no diffusion wall" advantage |
> | D | diffusion coefficient | Passive background transport rate; sets the quadratic diffusion timescale L²/2D that the composite loop avoids |
> | t_sample (t_s) | sampling dwell time | How long one stochastic candidate-response draw takes. Constant in L — the part of the loop that doesn't scale with size |
> | τ_loop, τ_env | loop period; environment timescale | The two clocks whose ratio is α: how fast the unit cycles vs how fast its world moves |
> | z* (z) | settled self-state | The internal state at which the system's own scoring reproduces itself step after step — "this organism acting on this body," continuously re-derived. **Not an optimum** (see the note under §3) |
> | η | adaptation gain | How strongly one scored outcome moves the state per step; bigger = faster learning, but corrections can overshoot |
> | ξ | damping coefficient | Per-step leakage of unrefreshed internal state — how fast stale configuration relaxes away |
> | μ_max | stiffest curvature direction | Largest eigenvalue of the concave evaluation's Hessian; sets how small η must be for stability (η < (2−ξ)/μ_max) |
> | ρ* vs bare ρ | speed-optimal contraction rate vs prediction–outcome correlation | ρ* = the fastest rate at which errors shrink toward z*; bare ρ appears only inside ΔI as "how correlated your prediction turned out to be" — structurally impossible to confuse within one equation |
> | ε_floor (ε) | convergence floor / noise floor | Residual self-model error below which tracking quality no longer improves (set by measurement SNR, ~1/SNR); it anchors the quality wall κ_crit(α₀, ε_floor) |
> | E_min | minimum executable energy | The body's energetic/physical floor for actually carrying out an action — W3's "can the plant execute at all" threshold |
> | M_i, β, ν | eligibility-trace mass; trace hand-off fraction; trace fade rate | A fading highlighter on the pathway you just walked: each substep a fraction β of upstream tag is handed downstream and a fraction ν fades. Sets how long "recently used" stays true |
> | m_i = s_i/r_i | per-level timescale mismatch (s_i = env-timescale ratio, r_i = loop-time ratio) | Whether level i's world slows in step with its loop; scale invariance holds iff m_i ≈ 1 at every level — the designated empirical measurement |
> | k^n | nesting growth factor | The common multiplier each timescale picks up per added level; it cancels between τ_loop and τ_env *if* P3 holds, which is why α_n = α₀ |
> | R(α, κ) | sustainable per-level information rate (SCAD+) | "How much can a nested unit reliably communicate per cycle" under the two walls — docs/21 |
> | E | evaluation function | The concave score the loop grades candidates against — "how good was this action for me"; its curvature bounds are what make Theorems I/III workable |
> | ΔI, SNR | retrospective information bonus; signal-to-noise ratio | ΔI = ½ln(1+ρ²SNR): the extra information gained by scoring against *outcomes* rather than predictions; SNR is how cleanly the outcome was measured. Both appear in U5 below |
> | A (polysemy) | task-level polysemy | Variance of a policy's scored outcome across context permutations that preserve physical structure; predicted to correlate with κ_eff (P-SEM-1, below)
>
> **Identifier families** (N1–N6 hypotheses, U3/U5 unit-hierarchy results, W1–W4 walls, P1–P5 postulates, Theorems I/III/C) are defined in place wherever they first appear; the full ledger lives in [docs 42 — Notation & Status](42_notation_and_status.md).
>
> **Type definition — transport mechanism labels:** The symbols p_B, p_A, p_C below are *type tags* naming three physical transport mechanisms used as stages within the composite operator 𝒰. They are NOT coordinates in an optimization vector and should not be read as a meaningful equation argmax F(p). Specifically: p_B = classical lattice transport (signal propagation along microtubule wire); p_A = local stochastic sampling (one noisy event generating a candidate response — quantum tunneling is one physical realization but any noise source suffices); p_C = passive diffusion. These labels appear only in the table and operator description; they carry no algebraic role.

---

## The name in one line (§0)

**SCAD = Scaled Cellular Allocative Dynamics.**

> *A living cell is a goal-seeking resource-allocation process on a manifold of allocation policies; intelligence at larger scales is the same process nested inside itself, so that tracking quality — not just size — is preserved across scales.*

The name has three load-bearing words:
- **Allocative** — the object is *allocation* (of energy, molecular flux, signal, attention) among competing uses, scored against outcomes. Not "computation" in the abstract; allocation with a cost.
- **Dynamics** — it is a *self-referential dynamical system*: the policy is updated by evaluating its own consequences, so it can settle into recurring configurations (fixed points), tolerate perturbations that return it there (basins of attraction), and drift when noise overwhelms correction (stability) — not just have inputs/outputs. A **fixed point** here means a *self-consistent settled state*: run the system one more step from it and nothing changes, because its own output reproduces itself. It is emphatically **not an optimum** — nothing "scores" it as best; it simply persists, and perturbations decay back toward it rather than away.
- **Scaled Cellular** — the unit that allocates is a *cell* (already a complete allocator), and larger organs are that unit *nested*, with a theorem saying quality survives the nesting.

---

## §1 · The Loop — the core object on the allocative manifold

**Note on notation.** An earlier version of this document presented Allocative Dynamics as $$\text{Allocative Dynamics} = \underset{\mathbf{p}}{\operatorname{argmax}}\; F_{\text{complete}}(\mathbf{p})$$ with $\mathbf{p}=\{p_B, p_A, p_C\}$. That formulation was misleading: it suggested a well-defined optimization problem over three coordinates when no such objective function or coordinate space had been constructed. The symbols p_B, p_A, p_C are retained below only as **type tags** naming transport mechanisms within the composite operator 𝒰 — they carry no algebraic role and do not constitute an equation to optimize.

The actual content of this section is the composite loop itself: a cell integrates signals across its cytoskeleton, samples one candidate response from noise, evaluates that candidate retrospectively against what actually happened on a body that pushes back, and updates locally. The three transport mechanisms (lattice propagation, stochastic sampling, passive diffusion) are not competing alternatives with crossover points — they are **stages of one operator**, and every cell runs all three simultaneously:

| Type tag | Mechanism role in 𝒰 | Integration time $\tau_{\text{int}}(L)$ | Scaling |
|:---:|:---|:---|:---|
| p_C | Passive diffusion (background transport floor) | $L^2/2D$ | quadratic (hits a wall) |
| p_B | Classical lattice propagation (Integrate stage; also Eval readout path) | $L/v$ | linear |
| p_A | Local stochastic sampling (Sample stage — one noisy event generating a candidate) | $t_{\text{sample}}$ | constant in $L$ |

The key move of the theory: these are **not three competing candidates** with crossover points. They are **stages of one composite operator**, and a cell runs all three at once:

$$\boxed{\;\mathcal{U} \;=\; \operatorname{Eval}\circ\operatorname{Sample}\circ\operatorname{Integrate}\;}$$
run on a microtubule lattice. **Integrate** carries a signal across the lattice (type tag p_B); **Sample** generates one candidate response by a single noisy stochastic event (type tag p_A — *sampling, not Grover computation*; quantum tunneling is one physical realization but any noise source satisfying Tegmark decoherence bounds for warm tissue suffices); **Eval** grades the candidate retrospectively against its outcome on a body that pushes back (p_B readout path again). The loop time is
$$\tau_{\text{loop}} = \frac{2L}{v} + t_{\text{sample}},$$
and the regime parameter $\alpha = \tau_{\text{env}}/\tau_{\text{loop}}$ counts how many integration cycles complete before the environment changes.

**The cycle, in order (canonical).** Composition notation reads right-to-left: one run of $\mathcal{U}=\operatorname{Eval}\circ\operatorname{Sample}\circ\operatorname{Integrate}$ executes **Integrate → Sample → Evaluate**. The full biological cycle has five moves; cite these names rather than ad-hoc step lists (worked version with plain-language detail: `draft_canonical_cycle_walkthrough.md`):

| # | Move | Content | Scaling in $L$ |
|:---:|:---|:---|:---|
| 1 | SENSE (Integrate) | signal crosses the lattice at speed $v$ | linear ($2L/v$) |
| 2 | PROPOSE (Sample) | one noisy event draws a candidate response | constant ($t_s$) |
| 3 | ACT & WATCH | candidate committed; body's independent dynamics push back → gap $G>0$ | linear |
| 4 | SCORE (Eval) | retrospective grading of the outcome against need, not prediction | — |
| 5 | LEARN & FORGET | gated local update $w_i\leftarrow w_i+\eta G M_i\nabla_iG$; trace propagates and fades ($M_i\leftarrow\beta M_{i-1}-\nu M_i$) | — |

Moves 3–4 are the body-side of Eval (commit, then grade); Move 5 is the self-map update that Theorems I/III analyze. One full cycle = $\mathcal{U}$ followed by its gated local update; nothing runs outside this order. Passive diffusion ($p_C$) appears in no move: it is the $L^2/2D$ background floor that moves 1–2 exist to avoid.

**α ≥ 1 is an assumption, not a theorem.** The theory *assumes* that at least one integrate–sample–evaluate cycle completes before the environment changes meaningfully. This is postulated as P4 and treated throughout as the necessary condition for any functional tracking loop — below α = 1 the level freezes while its target drifts, so there is nothing to track. The assumption has been tested against external data (galactose-depletion dataset: clean CV separation at the α = 1 threshold, [docs 36](36_scad_galactose_alpha_analysis.md)), but it remains an empirical premise about biology, not a derived result. For the mathematical consequences of varying α — including the critical-depth wall where α crosses below 1 and the rate hierarchy showing fitness increases with α while Fisher speed decreases — see docs 07 §2–3, docs 17 (variable-k analysis), and `formal/theorem_C_rate_hierarchy.py`.

Because $\tau_{\text{loop}}\propto L$ (not $L^2$), the composite unit removes the diffusion wall by ~$10^4$ in maximum viable size — which is why a *neuron* (~10 µm, already a complete allocator) can be nested into an organ without its tracking quality washing out. That constant is **parametric, not postulated**: with $v=4\times10^{-3}$ m/s and $D=10^{-10}$ m²/s, the avoidance multiplier $L_{\max}/L_{\text{diff}}$ evaluates to ≈8.3×10³ for a cell-decision loop ($t_s$=60 s, $\tau_{env}$=1 h) — see `draft_scad_simplification_and_scale_extensions.md` §B.

---

## §2 · Postulates — what we ASSUME, stated not hidden

> **Status:** every item in this section is **[ASSUMED]** — postulates, not results. Named: base-unit completeness (P1), nesting composition (P2), self-similar timescales (P3), concavity + budget (P4), single-event sampling boundary (P5), multiplexing pricing (P6). See the naming map in `docs/REWRITE_PLAN_AND_NAMING_MAP_DRAFT.md`.

| # | Postulate | Status |
|:---:|:---|:---|
| **P1** | The base unit is a *cell/neuron*, which already runs $\mathcal{U}$ and has its own self-model — not a passive component. | Established prior (dendritic computation; eligibility traces). |
| **P2** | Larger organs are the unit **nested**: level $n$ coordinates $k$ level-$(n-1)$ units, parent model = average of children + inter-child correction. | The nesting structure is observed (minicolumn→lobe self-similarity); the *dynamical* consequence is proven below. |
| **P3** | **Self-similar timescale:** the environment seen by level $n$ changes on $k\times$ the timescale of the level below ($\tau_{\text{env},n}=k\,\tau_{\text{env},n-1}$). | **The load-bearing empirical premise** — measurable, not settled by algebra. Its failure mode is analyzed in docs 17. |
| **P4** | The evaluation function $E$ is (locally) strictly concave with uniform Hessian bounds; the loop runs ($\alpha_0>1$, i.e. base budget above one cycle). | Mathematical regularity for the self-model theorems — "A1–A3" are the three standing assumptions of docs/07 §4 that Theorem I leans on (capacity, budget, concavity); they are premises there, not results here. |
| **P5** | One noisy sampling event per cycle — never sustained quantum coherence. | Hard boundary from decoherence physics (Tegmark 2000); keeps the theory defensible. |
| **P6** | Multiplexing within a level is bounded by interference-driven conditioning: parallel allocation loops sharing substrate raise $\kappa$ with path overlap; disjoint multiplexing costs nothing. | New (Dec 30, owner-approved). Quantified for M≥2 by $\kappa(M,c)=((1-c)+cM)/(1-c)$ (one loop is always $\kappa=1$), with critical-overlap curve $c_c(M)=(\kappa_{crit}-1)/(M+\kappa_{crit}-1)$; $M_{\max}$ is implemented as the strict rule $\max(1,\lceil val\rceil-1)$ for $val=(\kappa_{crit}-1)(1-c)/c$ — largest $M\ge1$ with $\kappa(M,c)<\kappa_{crit}$ (equality excluded at exact-integer $val$; F5 fix); model-level only, no biological verdict weight. |

> **Restating P1–P2 as loop families.** A unit is not one loop but a *family* of allocation loops on shared substrate; the scaling algebra tracks the family's aggregate budget $\alpha$ (dominant process) and interference-inflated $\kappa$ (P6). Across levels, nesting remains how many becomes one: level $n$ coordinates $k$ children whose models are averaged plus corrected (P2). This keeps every existing proof intact while making "many" part of the theory rather than an unmodeled detail.

---

## §3 · Theorem stack — PROVEN given premises, and what that does not settle

> **Status:** every row below carries its own qualifier; "proven" in this document always means *mathematically established within stated premises* — never premise-free. [PROVEN given P1–P5] unless a row says otherwise.

> **Plain version — fixed points, basins, concavity.** In the damped-gradient form used by Theorem I, Φ(z)=(1−ξ)z+η∇E(z). A fixed point z* is a settled self-model (no net correction after acting and scoring); its basin is the set of initial states that converge to it, measuring robustness. Strict concavity with bounded curvature makes E a hill: if −∇²E has positive eigenvalues μ_i, then Jacobian eigenvalues 1−ξ−ημ_i stay inside the unit disk when η<(2−ξ)/μmax, giving contraction and a unique stable fixed point. Convex E is a valley (gradient ascent leaves interior minima or runs to boundaries; no uniform bound); linear slope has zero curvature and degenerates κ/rate formulas — with ξ>0 it still contracts to z*=(η/ξ)b, without damping it drifts. *(Explanatory restatement of Theorem I’s premises; no new claim.)*

| Result | Statement | Where |
|:---|:---|:---|
| **N4 / U3** — *scale invariance* | Under P3 (self-similar timescales), $\alpha_n=\alpha_0$ for all levels: the $k^n$ cancels between loop time and environment time. This is an algebraic identity given the premise, not a proof that biology satisfies it. The empirical content is entirely in P3. | Algebraically verified (U3.1) + sympy; **empirical status depends on P3** |
| **U3′** — *the two walls* | Invariance is **necessary, not sufficient**: variable ratio → finite critical depth where $\alpha<1$ (loop stops); variable condition number $\kappa_n>\kappa_{\text{crit}}(\alpha_0,\varepsilon_{\text{floor}})$ → quality wall. | docs 17 (proven + simulated S1–S4) |
| **Theorem I** — *self-model existence* | Under concavity, and — at hierarchy depth — given P3 (or equivalently ∀n α_n>1), the self-map has a **unique, locally asymptotically stable** fixed point $z^*$ for $\eta<(2-\xi)/\mu_{\max}$; speed-optimal contraction rate $\rho^*=(1-\xi)(\kappa-1)/(\kappa+1)$. A persistent self. | docs 07 §4; `formal/theorems_I_III_proofs.md` (proven) |

> **What "stable fixed point" means here — and what it does not.** Read $z^*$ as a *settled configuration*, not an achievement to be optimized toward. The self-map Φ updates the system's internal state each cycle; a fixed point is a state where that update leaves things unchanged, because the state now accurately describes "me acting on this body" and scoring against real outcomes produces no correction. **Stability** means small perturbations (a slipped muscle, a noisy measurement) shrink back toward it rather than growing — robustness of *persistence*, not optimality of *performance*. The system is never guaranteed to be doing the best possible thing; it is guaranteed (under the stated premises) that its self-description converges instead of wandering or dissolving. That distinction matters: a fixed point can persist while being mediocre, and "unique" refers to there being exactly one such settled configuration in the self-representation subspace — not to it being globally best. The basin (Theorem III) then measures how many starting states fall into it; an empty basin would mean no persistent self at all.
| **Theorem III** — *basin + robustness* | Basin of $z^*$ is nonempty and open; local scale $2^d/\lvert\det J_\Phi\rvert$; the **Tension theorem**: tracking bias ↓ in $\eta$, misadjustment variance ↑ in $\eta$ ⇒ a robustness-weighted interior optimum $\eta^*$ (more noise → slower, more drift → faster). | docs 07 §5; `formal/theorems_I_III_proofs.md` (proven) |
| **Theorem C** — *rate hierarchy* | Steady-state fitness $\bar f(\alpha)$ increases in $\alpha$; Fisher speed $v_F$ **decreases** in $\alpha$. The correct evolutionary rate is ceiling × timescale, not instantaneous rate. | `formal/theorem_C_rate_hierarchy.py` (proven) |
| **U5** — *information bonus* | Retrospective evaluation adds $\Delta I=\tfrac12\ln(1+\rho^2\text{SNR})>0$ in correlated environments. | `formal/`; generalized in docs 21 (SCAD+) |
| **N3** — *traveling eligibility trace* | MAPs on the lattice are a path-propagating, decaying eligibility trace $M_i\leftarrow\beta M_{i-1}-\nu M_i$ that gates learning locally. | Verified in `digital_maps.py` |
| **N6** — *online consolidation* | Path-gated plasticity bounds interference by tag overlap → no catastrophic forgetting, no model collapse, continuous consolidation; corollary: sleep scales with pathway overlap. | Simulation-verified (`digital_maps.py`) |

> **Clarification on "verified" results (added after AI-assisted review):** The N6 retention result (100% vs 30%) was initially reported as evidence about biological plasticity. On closer inspection, this is trivially true by construction: when two learning tasks use literally disjoint paths through the network, there is zero parameter overlap and therefore zero interference — regardless of mechanism. This demonstrates that the eligibility-trace gating *works correctly* in simulation (untouched parameters are exactly unchanged), but it does not constitute evidence about real biological forgetting prevention. The meaningful open question is behavior under **partial** path overlap, which neither this simulation nor any current experiment has resolved. Similarly, N3's "verified" status means the ODE $M_i \leftarrow \beta M_{i-1} - \nu M_i$ produces traveling-wave solutions with desired properties in `digital_maps.py`; it does not verify that MAP proteins implement these dynamics in vivo.

**The honest status line:** the *formal core* (scale-invariance algebra under P3, self-model existence/stability given concavity assumptions, the two walls, rate hierarchy, information bonus) is **mathematically established within stated premises**. The *biological instantiation* — whether real neural hierarchies satisfy P3 and keep $\kappa$ bounded, whether MAPs actually propagate eligibility traces as modeled, whether α ≥ 1 holds across biological scales — remains **the designated measurement**, not something the algebra settles. N1 (drive-in-the-gap) and N2 (self-model amplifies drive) are **hypotheses** — N2's threshold was located in a minimal model (docs 16); closing it in the noisy large substrate remains open.

> **P3 validation progress (Dec 2026).** Three parallel efforts toward testing P3 are underway: (1) researcher outreach targeting direct τ_env measurements at matched hierarchy levels (`OUTREACH_DRAFT.md`), and (2) internal proof-of-concept instrumentation in the particle-brain simulation (`particle-brain/src/timescales.rs`, sub-repo commit `c2796f2`) providing EMA-based τ_loop/τ_env proxies with parent-child lineage tracking for m_i ratio computation. Literature synthesis extracted quantitative r_i estimates from Murray et al. 2014 (~50ms sensory → ~350ms prefrontal, geometric mean per-level ratio ~1.6) but confirmed that existing studies never pair τ_intrinsic with τ_env at matched levels — so m_i cannot be computed from published data alone. (3) **Emergence probe** ([results/p3_emergence_probe/REPORT.md](../results/p3_emergence_probe/REPORT.md)): completed particle-brain instrumentation, 8 seeds × 1400 frames; clone-based nesting produced r_i ≈ 1.09 — no per-level loop-time slowdown without a size gradient, sharpening what P3 must test (physical L–timescale coupling); m_i median ~3 with slot-reuse bias, verdict INCONCLUSIVE-TOWARD-NOT-EMERGENT under this proxy. Full synthesis and next-steps plan: `P3_MEASUREMENT_PLAN.md`. See docs/17 for tolerance specs and instrumentation update.

**The four walls (W1–W4) — shared vocabulary.** Across the applied docs (18/19/22/24), every task is read as gated by up to four walls:

| Wall | Condition | Trainable? |
|:---:|:---|:---|
| **W1 loop-stops** | Budget $\alpha=\tau_{\text{env}}/\tau_{\text{loop}}>1$: at least one integrate–sample–evaluate cycle must complete before the event changes; below 1 the level is frozen and the channel closes (docs 17) | No — set by world speed vs loop time |
| **W2 quality** | Conditioning $\kappa_{\text{eff}}<\kappa_{\text{crit}}(\alpha,\varepsilon)$: your brain must converge within that budget; practice builds the internal model and lowers $\kappa$ | **Yes — this is where practice lives** |
| **W3 plant** | The body can actually *execute* the action ($E>E_{\min}$). “Plant” = the physical system being controlled (your body: muscles, bones, joints, teeth, grip), as opposed to the controller (your brain) | No — a floor the body must grow into; sets developmental timing training cannot remove. For cognitive skills with no external body, doc 24 splits W3 into a *neural-substrate maturation* floor and a *fixed capacity ceiling* |
| **W4 timing-gate** | A discrete all-or-nothing decision with a hard deadline — mistimed is failure, not degraded performance (introduced from swallowing in doc 22; cognitive candidates: the reading fixation commitment, the conversational turn deadline) | Partially — practice sharpens the gate but cannot remove its discreteness |

The SCAD+ rate $R(\alpha,\kappa)$ (docs 21) then orders tasks: tighter $\alpha$ → less online rescue → more pure prediction → slower to learn.

---

## §4 · Biological instantiation — the microtubule lattice and MAP traces **[hypothesized mechanism]**

The cell runs $\mathcal{U}$ on its cytoskeleton:
- **Integrate** — a signal traverses the microtubule lattice of length $L$ at speed $v$.
- **Sample** — one local tubulin tunneling/stochastic event generates a candidate (the MAP-mediated pathway selection); coherence is needed only for the duration of one sample, which decoherence bounds allow.
- **Eval** — the candidate is graded retrospectively against the outcome on a body with independent dynamics.
- **Memory** — MAPs ($M_i\leftarrow\beta M_{i-1}-\nu M_i$) are path-propagating eligibility traces: local, decaying memory of recent use that gates where learning happens. This is what makes the latent *persistent* (Theorem III's basin nonempty) and what makes interference bounded by tag overlap (N6).

A single neuron is therefore **already a complete intelligent unit with its own self-model** (Theorem I). Nesting does not create intelligence; it composes units that already have it, and the $k^n$ cancellation means the composition preserves quality.

---

## §5 · Falsifiable predictions — where SCAD stakes on measurements

- **Scaling:** a real hierarchy should show self-similar timescales — the per-level mismatch $m_i = s_i/r_i \approx 1$, where $s_i$ is each level's environment-timescale ratio and $r_i$ its loop-time ratio — and bounded per-level conditioning $\kappa_n$; a sustained $m_i\lesssim0.8$ or an unbounded $\kappa_n$ locates where nesting stops tracking (docs 17).
- **Hand-eye coordination** is $\kappa$-reduction, not speed: catching is gated by the quality wall, and there is a predicted max catchable throw speed (docs 18).
- **Walking** needs a third, plant-hardware wall; balance is a tighter wall than catching; relearning after model damage should be ~an order of magnitude faster than developmental learning (docs 19).
- **Consolidation/sleep:** the need for offline consolidation scales with pathway overlap — large animals sleep to serialize shared-weight interference; cells/plants don't because there's nothing to serialize (N6, docs 12).
- **Interpretive ambiguity ↔ conditioning — the Polysemy–Conditioning Prediction (P-SEM-1), from biosemiotics:** task-level polysemy $A$ (variance of a policy's scored outcome across context permutations preserving physical structure) should correlate with measured $\kappa_{\text{eff}}$, and high-polysemy tasks should fail at the **quality wall W2 before the timing wall W1** — code-duality is absorbed by conditioning, not budget. Falsified if high-$A$ tasks bind at W1 with in-range $\kappa_{\text{eff}}$. Derivation and operationalization: docs 31.
- **Subcellular W1 boundary:** below the cell there is no lattice, so Integrate reverts to diffusion and the loop runs iff $\tau_{env} > t_s + L^2/2D \approx t_s$ — fast-switching gene-regulatory systems in fluctuating environments should show no allocation-like scoring. Testable against existing single-cell time-lapse data (lac-operon switching, p53 pulse statistics). `formal/scad_subcellular_macro.py` §D1.

---

## 6. Epistemic boundary (stated once, applied everywhere)

The self-map fixed point and its basin are **structural** claims about *where a persistent self can exist in parameter space* and *how robustly*. They do not establish that anything is conscious: the system is one computation with no causal mind/body split. Positive results are necessary evidence for the dynamics; the vector-space clause blocks any scalar reduction of drive or consciousness. SCAD licenses a precise account of **why nested allocators scale and flat ones don't**, and falsifiable measurements of where each fails — not a statement about experience.

**One caveat, stated against reification (docs 31):** the settled self-state $z^*$ — again, a stable configuration, not an optimum or a final interpreter — is a *local closure* of semiosis — a stable truncation valid within budget $\alpha$ — not an absolute interpreter. Interpretation does not terminate at any level; it is relocated between levels (P2), and scale invariance ($\alpha_n=\alpha_0$, U3.1) makes that regress uniformly stable rather than vicious. The same applies to Pattee's epistemic cut: SCAD bridges it *across scales*, not by dissolving it.

**The extension.** The same two walls, recast as *information-rate* constraints with $\alpha$ as channel budget and $\kappa$ as conditioning, become the information-science theory **SCAD+** (docs 21), whose architecture class is **Nested Self-Modeling Networks (NSN)** — *information-preserving nesting of self-modeling units*. That is where the constructive implications for neural systems live.

> **Naming, used consistently everywhere:** biological theory = **SCAD**; information-science extension = **SCAD+**; its architecture class = **NSN** (Nested Self-Modeling Networks).
