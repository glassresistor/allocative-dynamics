# SCAD — Scaled Cellular Allocative Dynamics
### The biological theory, named and unified: one goal-seeking allocation manifold, nested from cell to organism

*This is the synthesis document for the biological side of the corpus. It gives the theory a name, states its core object, lists its postulates and proven theorem stack, and points to where each claim is established or tested. The information-science extension is [docs 21 (SCAD+)](21_scad_plus_neural.md). Detailed derivations live in docs 03/07/16/17/18/19 and `formal/`.*

---

## Read this first: the whole theory in five sentences

1. **A cell is a resource-allocation problem.** It must decide how to spend scarce energy, molecules, and attention among competing uses — grow, move, repair, reproduce — and it scores each decision against what actually happened.
2. **That scoring loop is the basic unit of biological intelligence:** integrate a signal → sample one candidate response from noise → evaluate that candidate retrospectively against real outcomes (`Eval ∘ Sample ∘ Integrate`).
3. **Bigger bodies are the same loop nested inside itself.** An organ is many cells running this loop; a brain is many organs doing the same — and each level's environment changes on exactly the timescale its own loop can track.
4. **That proportionality is provable, not assumed:** because loop time grows linearly with size while environments grow quadratically slower per level, the ratio α ("how many cycles fit before the world moves") stays identical at every scale — so quality survives nesting.
5. **Everything else in this document is bookkeeping** around those five claims: which are proven, which are postulates, which are open measurements, and what would falsify each.

> **Symbol cheat-sheet (used throughout):** α = τ_env/τ_loop, the "cycles before the world changes" budget; κ = condition number of the error landscape (how anisotropic/hard-to-converge it is); L = system size; v = signal speed on the lattice; D = diffusion coefficient; t_sample = one stochastic sampling event's duration. The three allocation coordinates: p_B = classical lattice transport, p_A = local quantum *sampling* (one tunneling event — not computation), p_C = diffusion.

---

## 0. Name and one-line definition

**SCAD = Scaled Cellular Allocative Dynamics.**

> *A living cell is a goal-seeking resource-allocation process on a manifold of allocation policies; intelligence at larger scales is the same process nested inside itself, so that tracking quality — not just size — is preserved across scales.*

The name has three load-bearing words:
- **Allocative** — the object is *allocation* (of energy, molecular flux, signal, attention) among competing uses, scored against outcomes. Not "computation" in the abstract; allocation with a cost.
- **Dynamics** — it is a *self-referential dynamical system*: the policy is updated by evaluating its own consequences, so it has fixed points, basins, and stability — not just inputs/outputs.
- **Scaled Cellular** — the unit that allocates is a *cell* (already a complete allocator), and larger organs are that unit *nested*, with a theorem saying quality survives the nesting.

---

## 1. The core object: the Allocative Dynamics manifold

The central quantity of the theory (the term "Allocative Dynamics" names) is:

$$\text{Allocative Dynamics} \;=\; \underset{\mathbf{p}}{\operatorname{argmax}}\; F_{\text{complete}}(\mathbf{p}) \qquad \text{where } \mathbf{p}=\{p_B, p_A, p_C\}.$$

*In plain terms:* $F_{\text{complete}}(\mathbf{p})$ asks "given everything I could spend my resources on, which mix leaves me best off after costs?" The theory's answer: the optimal mix is found by running one composite loop that combines three physical transport mechanisms. $\mathbf{p}$ is not a list of options to choose between — it is the *relative weight* given to each mechanism at once:

$F_{\text{complete}}$ is the complete fitness of an allocation policy $\mathbf{p}$ — benefit *minus* cost. The three coordinates are the three physical ways a system of size $L$ can integrate information faster than its environment changes:

| Coordinate | Mechanism | Integration time $\tau_{\text{int}}(L)$ | Scaling |
|:---:|:---|:---|:---|
| $p_C$ | Diffusion | $L^2/2D$ | quadratic (hits a wall) |
| $p_B$ | Classical lattice (microtubule wire) | $L/v$ | linear |
| $p_A$ | Local quantum sampling (one tunneling event) | $t_{\text{sample}}$ | constant in $L$ |

The key move of the theory: these are **not three competing candidates** with crossover points. They are **stages of one composite operator**, and a cell runs all three at once:

$$\boxed{\;\mathcal{U} \;=\; \operatorname{Eval}\circ\operatorname{Sample}\circ\operatorname{Integrate}\;}$$
run on a microtubule lattice. **Integrate** carries a signal across the lattice ($p_B$); **Sample** generates one candidate response by a single noisy tunneling/stochastic event ($p_A$ — *sampling, not Grover computation*; this respects the Tegmark decoherence bounds for warm tissue); **Eval** grades the candidate retrospectively against its outcome on a body that pushes back ($p_B$ again). The loop time is
$$\tau_{\text{loop}} = \frac{2L}{v} + t_{\text{sample}},$$
and the regime parameter $\alpha = \tau_{\text{env}}/\tau_{\text{loop}}$ counts how many integration cycles complete before the environment changes. **$\alpha>1$ is the condition for a functional loop** — and it has now been reproduced quantitatively from an external dataset (perfect CV separation at $\alpha=1$: [docs 36](36_scad_galactose_alpha_analysis.md)).

Because $\tau_{\text{loop}}\propto L$ (not $L^2$), the composite unit removes the diffusion wall by ~$10^4$ in maximum viable size — which is why a *neuron* (~10 µm, already a complete allocator) can be nested into an organ without its tracking quality washing out.

---

## 2. Postulates (stated, not hidden)

| # | Postulate | Status |
|:---:|:---|:---|
| **P1** | The base unit is a *cell/neuron*, which already runs $\mathcal{U}$ and has its own self-model — not a passive component. | Established prior (dendritic computation; eligibility traces). |
| **P2** | Larger organs are the unit **nested**: level $n$ coordinates $k$ level-$(n-1)$ units, parent model = average of children + inter-child correction. | The nesting structure is observed (minicolumn→lobe self-similarity); the *dynamical* consequence is proven below. |
| **P3** | **Self-similar timescale:** the environment seen by level $n$ changes on $k\times$ the timescale of the level below ($\tau_{\text{env},n}=k\,\tau_{\text{env},n-1}$). | **The load-bearing empirical premise** — measurable, not settled by algebra. Its failure mode is analyzed in docs 17. |
| **P4** | The evaluation function $E$ is (locally) strictly concave with uniform Hessian bounds; the loop runs ($\alpha_0>1$). | Mathematical regularity for the self-model theorems (A1–A3). |
| **P5** | One noisy sampling event per cycle — never sustained quantum coherence. | Hard boundary from decoherence physics (Tegmark 2000); keeps the theory defensible. |

---

## 3. The proven theorem stack (what is established)

| Result | Statement | Where |
|:---|:---|:---|
| **N4 / U3** — *scale invariance* | $\alpha_n=\alpha_0$ for all levels: the $k^n$ cancels between loop time and environment time. Tracking quality is scale-invariant with no free parameter. | Lean-proven (U3.1) + sympy |
| **U3′** — *the two walls* | Invariance is **necessary, not sufficient**: variable ratio → finite critical depth where $\alpha<1$ (loop stops); variable condition number $\kappa_n>\kappa_{\text{crit}}(\alpha_0,\varepsilon_{\text{floor}})$ → quality wall. | docs 17 (proven + simulated S1–S4) |
| **Theorem I** — *self-model existence* | Under concavity, the self-map has a **unique, locally asymptotically stable** fixed point $M^*$ for $\eta<(2-\lambda)/\mu_{\max}$; speed-optimal rate $\rho^*=(1-\lambda)(\kappa-1)/(\kappa+1)$. A persistent self. | docs 07 §4; `formal/theorems_I_III_proofs.md` (proven) |
| **Theorem III** — *basin + robustness* | Basin of $M^*$ is nonempty and open; local scale $2^d/\lvert\det J_\Phi\rvert$; the **Tension theorem**: tracking bias ↓ in $\eta$, misadjustment variance ↑ in $\eta$ ⇒ a robustness-weighted interior optimum $\eta^*$ (more noise → slower, more drift → faster). | docs 07 §5; `formal/theorems_I_III_proofs.md` (proven) |
| **Theorem C** — *rate hierarchy* | Steady-state fitness $\bar f(\alpha)$ increases in $\alpha$; Fisher speed $v_F$ **decreases** in $\alpha$. The correct evolutionary rate is ceiling × timescale, not instantaneous rate. | `formal/theorem_C_rate_hierarchy.py` (proven) |
| **U5** — *information bonus* | Retrospective evaluation adds $\Delta I=\tfrac12\ln(1+\rho^2\text{SNR})>0$ in correlated environments. | `formal/`; generalized in docs 21 (SCAD+) |
| **N3** — *traveling eligibility trace* | MAPs on the lattice are a path-propagating, decaying eligibility trace $M_i\leftarrow\beta M_{i-1}-\kappa M_i$ that gates learning locally. | Verified in `digital_maps.py` |
| **N6** — *online consolidation* | Path-gated plasticity bounds interference by tag overlap → no catastrophic forgetting, no model collapse, continuous consolidation; corollary: sleep scales with pathway overlap. | Verified (100% vs 30% retention) |

**The honest status line:** the *formal core* (scale invariance, self-model existence/stability, the two walls, rate hierarchy, information bonus) is **proven or verified**. The *biological instantiation* (that real neural hierarchies satisfy P3 and keep $\kappa$ bounded) is **the designated measurement**, not an assumption the algebra settles. N1 (drive-in-the-gap) and N2 (self-model amplifies drive) are **hypotheses** — N2's threshold was located in a minimal model (docs 16); closing it in the noisy large substrate remains open.

**The four walls (W1–W4) — shared vocabulary.** Across the applied docs (18/19/22/24), every task is read as gated by up to four walls:

| Wall | Condition | Trainable? |
|:---:|:---|:---|
| **W1 loop-stops** | Budget $\alpha=\tau_{\text{env}}/\tau_{\text{loop}}>1$: at least one integrate–sample–evaluate cycle must complete before the event changes; below 1 the level is frozen and the channel closes (docs 17) | No — set by world speed vs loop time |
| **W2 quality** | Conditioning $\kappa_{\text{eff}}<\kappa_{\text{crit}}(\alpha,\varepsilon)$: your brain must converge within that budget; practice builds the internal model and lowers $\kappa$ | **Yes — this is where practice lives** |
| **W3 plant** | The body can actually *execute* the action ($E>E_{\min}$). “Plant” = the physical system being controlled (your body: muscles, bones, joints, teeth, grip), as opposed to the controller (your brain) | No — a floor the body must grow into; sets developmental timing training cannot remove. For cognitive skills with no external body, doc 24 splits W3 into a *neural-substrate maturation* floor and a *fixed capacity ceiling* |
| **W4 timing-gate** | A discrete all-or-nothing decision with a hard deadline — mistimed is failure, not degraded performance (introduced from swallowing in doc 22; cognitive candidates: the reading fixation commitment, the conversational turn deadline) | Partially — practice sharpens the gate but cannot remove its discreteness |

The SCAD+ rate $R(\alpha,\kappa)$ (docs 21) then orders tasks: tighter $\alpha$ → less online rescue → more pure prediction → slower to learn.

---

## 4. Biological instantiation: the microtubule lattice + MAPs

The cell runs $\mathcal{U}$ on its cytoskeleton:
- **Integrate** — a signal traverses the microtubule lattice of length $L$ at speed $v$.
- **Sample** — one local tubulin tunneling/stochastic event generates a candidate (the MAP-mediated pathway selection); coherence is needed only for the duration of one sample, which decoherence bounds allow.
- **Eval** — the candidate is graded retrospectively against the outcome on a body with independent dynamics.
- **Memory** — MAPs ($M_i\leftarrow\beta M_{i-1}-\kappa M_i$) are path-propagating eligibility traces: local, decaying memory of recent use that gates where learning happens. This is what makes the latent *persistent* (Theorem III's basin nonempty) and what makes interference bounded by tag overlap (N6).

A single neuron is therefore **already a complete intelligent unit with its own self-model** (Theorem I). Nesting does not create intelligence; it composes units that already have it, and the $k^n$ cancellation means the composition preserves quality.

---

## 5. What SCAD predicts (falsifiable, across the corpus)

- **Scaling:** a real hierarchy should show self-similar timescales ($m_i=s_i/r_i\approx1$) and bounded per-level $\kappa$; a sustained $m_i\lesssim0.8$ or an unbounded $\kappa_n$ locates where nesting stops tracking (docs 17).
- **Hand-eye coordination** is $\kappa$-reduction, not speed: catching is gated by the quality wall, and there is a predicted max catchable throw speed (docs 18).
- **Walking** needs a third, plant-hardware wall; balance is a tighter wall than catching; relearning after model damage should be ~an order of magnitude faster than developmental learning (docs 19).
- **Consolidation/sleep:** the need for offline consolidation scales with pathway overlap — large animals sleep to serialize shared-weight interference; cells/plants don't because there's nothing to serialize (N6, docs 12).
- **Interpretive ambiguity ↔ conditioning (P-SEM-1, from biosemiotics):** task-level polysemy $A$ (variance of a policy's scored outcome across context permutations preserving physical structure) should correlate with measured $\kappa_{\text{eff}}$, and high-polysemy tasks should fail at the **quality wall W2 before the timing wall W1** — code-duality is absorbed by conditioning, not budget. Falsified if high-$A$ tasks bind at W1 with in-range $\kappa_{\text{eff}}$. Derivation and operationalization: docs 31.

---

## 6. Epistemic boundary (stated once, applied everywhere)

The self-map fixed point and its basin are **structural** claims about *where a persistent self can exist in parameter space* and *how robustly*. They do not establish that anything is conscious: the system is one computation with no causal mind/body split. Positive results are necessary evidence for the dynamics; the vector-space clause blocks any scalar reduction of drive or consciousness. SCAD licenses a precise account of **why nested allocators scale and flat ones don't**, and falsifiable measurements of where each fails — not a statement about experience.

**One caveat, stated against reification (docs 31):** $M^*$ is a *local closure* of semiosis — a stable truncation valid within budget $\alpha$ — not an absolute interpreter. Interpretation does not terminate at any level; it is relocated between levels (P2), and scale invariance ($\alpha_n=\alpha_0$, U3.1) makes that regress uniformly stable rather than vicious. The same applies to Pattee's epistemic cut: SCAD bridges it *across scales*, not by dissolving it.

**The extension.** The same two walls, recast as *information-rate* constraints with $\alpha$ as channel budget and $\kappa$ as conditioning, become the information-science theory **SCAD+** (docs 21), whose architecture class is **Nested Self-Modeling Networks (NSN)** — *information-preserving nesting of self-modeling units*. That is where the constructive implications for neural systems live.

> **Naming, used consistently everywhere:** biological theory = **SCAD**; information-science extension = **SCAD+**; its architecture class = **NSN** (Nested Self-Modeling Networks).
