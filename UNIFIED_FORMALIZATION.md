# Allocative Dynamics: A Unified Formalization

**Version:** 1.0 · **Date:** 2026-12-25 · **Status:** Synthesis replacing prior corpus

---

## Why This Document Exists

The original SCAD corpus conflated three distinct levels of claim — biological mechanism, mathematical derivation, and architectural design principle — under a single name with overlapping vocabulary. The Lean proofs proved algebraic identities under empirical assumptions; the "verified" simulations verified ODE properties rather than biological mechanisms; the information-theoretic extension recast textbook channel capacity results as novel discoveries. This document strips away that conflation and presents what survives scrutiny as a cleaner, more honest formalization.

What follows is not a defense of SCAD. It is an extraction: identify the durable structural insights from all three works examined (SCAD itself, Probability-Guided Reasoning, Ilievski et al.'s Rethinking Abstraction in AI), discard what doesn't hold up, and rebuild on firmer ground.

---

## Part I: The Durable Core — What Survives Scrutiny

### 1. Budget-Constrained Local Evaluation (BCLE)

Every serious theory of adaptive systems converges on the same operational shape:

$$\text{Agent}_i = \argmax_{a_i} \; \mathbb{E}\big[F(a_i, s_t) \mid b_i\big]$$

where $F$ is a fitness/outcome function evaluated *retrospectively* against what actually happened, and $b_i$ encodes the agent's local budget constraint (time, energy, compute). Three properties follow necessarily:

- **Path dependence.** The evaluation at step $t+1$ depends on the trajectory taken to reach it. Memory of recent actions gates future updates.
- **Local information sufficiency.** Each agent needs only its own neighborhood state and its budget to act; global optimization is neither required nor assumed.
- **Budget sensitivity.** When $b_i \to 0$, behavior degrades continuously toward frozen/inertial policy. There exists a critical threshold below which the loop ceases to be functional.

This triad appears in SCAD ($\alpha > 1$ condition, eligibility traces), PGR (token budgets, Path Probability gating), and Ilievski (purpose-conditioned level construction). It is not specific to any substrate. **It is the minimal specification for adaptive allocation.**

### 2. Retrospective Evaluation Beats Predictive Scoring Under Uncertainty

When the environment has independent dynamics that cannot be fully modeled, scoring against outcomes carries strictly more information than scoring against predictions:

$$\Delta I = \frac{1}{2}\ln(1 + \rho_{\text{env}}^2 \cdot \text{SNR}) > 0$$

This is not a novel discovery — it's the mutual information of an AWGN channel with correlation $\rho^2$, well-known in estimation theory. But its *application* as a design principle matters: systems that evaluate consequences rather than predictions maintain higher effective rates when model misspecification is present.

**Key correction:** This result does not require quantum mechanics, microtubules, or any specific biological mechanism. It holds for any stochastic estimator operating under model uncertainty. The formula should be cited as standard Gaussian channel capacity applied to retrospective evaluation, not presented as a proven theorem unique to SCAD.

### 3. Eligibility Traces Are Necessary for Path-Gated Plasticity Without Catastrophic Interference

Local credit assignment requires decaying tags on recently-used parameters:

$$M_i^{(t+1)} = \beta M_{i-1}^{(t)} - \kappa M_i^{(t)}, \quad 0 < \beta, \kappa < 1$$

The property that matters: update magnitude is bounded by tag overlap between current and past tasks. When paths are disjoint ($M_i = 0$ for all relevant $i$), interference vanishes identically. This is trivially true but also *exactly* the right mechanism — it means forgetting prevention comes from architecture, not regularization.

**Key correction:** The "100% vs 30% retention" result demonstrates nothing about biology because disjoint paths have zero overlap by construction. The meaningful question is behavior under partial overlap, which neither SCAD nor this formalization can answer without empirical data.

### 4. Abstraction Is Purpose-Relative Representational Reorganization

Ilievski et al.'s contribution survives independent of their specific examples: abstraction is not a fixed mapping from concrete to abstract but a *process* indexed by four dimensions:

| Dimension | Variable | Role |
|---|---|---|
| Level | $\ell \in [0, 1]$ | Granularity (constructed in context, not selected from fixed set) |
| Purpose | $p \in \mathcal{P}$ | Determines what to preserve/suppress |
| Ambiguity | $\mu \geq 0$ | Productive openness; zero when purpose demands commitment |
| Interaction | $I_t$ | External surprises driving revision |

Formally, an abstraction at time $t$ is:

$$A^{(t)} = R_{p}^{\ell}(S^{(t)}, \mu^{(t)}, I_{<t})$$

where $R_p^\ell$ is a purpose-conditioned reorganization operator that takes source information $S$, current ambiguity level, and interaction history. The key insight: **level is constructed by the purpose**, not discovered or chosen.

This subsumes SCAD's allocation manifold (which selects one point on a fixed manifold) and generalizes it to allow purpose-driven construction of new representational spaces — something SCAD cannot do because its manifold is given, not built.

### 5. Information Rate as the Correct Scaling Metric

The quantity that must be preserved across nesting/composition/deepening is not accuracy or parameter count but *sustainable information rate*:

$$R(\alpha, \kappa) = \frac{1}{2}\ln\left(1 + \rho_{\text{env}}^2 \cdot \frac{P}{P + \epsilon^2(\alpha, \kappa)} \cdot \frac{P}{\sigma_{\text{obs}}^2}\right)$$

Where $\alpha$ is budget ratio (cycles before target changes), $\kappa$ is landscape conditioning, and $\epsilon^2$ captures residual error from drift/noise/transient decay.

**Two walls emerge naturally:**
- **Budget wall ($\alpha \to 1^-$):** Zero complete cycles per environment change → frozen while target drifts → $R \to 0$. Hard threshold, not gradual fade.
- **Quality wall ($\kappa$ increasing at fixed $\alpha$):** Finite maximum tolerable conditioning for any required rate. Reproduced by closed form $\kappa_{\text{crit}} = (1+q)/(1-q)$ where $q = \epsilon_{\text{floor}}^{1/\alpha}$.

**Key correction:** These are Gaussian channel capacity results applied to a control-tracking problem. They are useful as *organizing principles* but should not be called "proven" in any sense beyond standard information theory. The constants ($P$, $\sigma_{\text{obs}}$, $\rho_{\text{env}}$) are placeholders; the structure is robust, the numbers are not.

---

## Part II: What Was Discarded and Why

### Discarded from SCAD:

| Claim | Reason for discard |
|---|---|
| Scale invariance $\alpha_n = \alpha_0$ as "proven" | Proves algebraic identity under P3; the empirical content is entirely in P3, which is an unverified assumption about biology |
| Three-coordinate allocation $p = \{p_B, p_A, p_C\}$ | Conflates communication mechanisms with resource-allocation policies; no actual optimization problem defined over these coordinates |
| Quantum sampling via tubulin tunneling | Adds nothing beyond classical stochastic sampling when only one event per cycle is needed; Tegmark bounds eliminate any genuine quantum advantage |
| Microtubule MAP mechanism as "verified" | Simulation verifies ODE solutions, not biological plausibility; supporting literature (Ghosh, Mavromatos) is fringe with low citation counts |
| 100% retention on disjoint paths | Trivially true by construction; tells us nothing about real plasticity under partial overlap |
| NN failure diagnosis as novel structural insight | Ignores residual connections, multi-scale architectures, and actual failure modes (optimization pathology, distribution shift); cherry-picks features that make SCAD look good |

### Discarded from PGR-as-comparison:

PGR is an inference-time engineering method, not a theory of adaptive systems. Its contributions are real but orthogonal: it improves test-time compute efficiency without claiming anything about how learning works or what biological systems do. It belongs in the toolbox, not the ontology.

### Discarded from Ilievski-as-comparison:

Ilievski's framework is valuable as a research agenda but operates at a level of analysis incompatible with mechanistic claims. His treatment of ambiguity as productive conflicts with SCAD's conditioning-based view; his rejection of fixed hierarchies contradicts SCAD's nesting requirement. These aren't failures — they're category differences. The unified formalization absorbs what's compatible (purpose-relative reorganization, constructed levels) and leaves incompatible elements explicitly separated.

---

## Part III: The Unified Formalization

### Definition 1: Adaptive Allocation System

An **adaptive allocation system** is a tuple $(\mathcal{S}, \mathcal{A}, F, B, M)$ where:
- $\mathcal{S}$: state space of the environment/system being tracked
- $\mathcal{A}$: action/policy space (allocation decisions)
- $F: \mathcal{A} \times \mathcal{S} \to \mathbb{R}$: fitness function evaluated retrospectively against outcomes
- $B$: budget constraint mapping states to available resources per decision cycle
- $M: \mathcal{A}_{<t} \to [0,1]^d$: eligibility trace memory (path-dependent gating)

The system operates via:
$$a_t^* = \argmax_{a_t \in \mathcal{A}} \; F(a_t, s_t) - \lambda C(a_t, B(s_t)) + \gamma \langle M_t, \phi(a_t)\rangle$$

where $C$ is cost (energy/compute), $\lambda$ weights cost against fitness, and $\gamma$ couples eligibility traces to action selection. The inner product term ensures recently-used actions receive preferential treatment proportional to their trace magnitude.

### Definition 2: Nesting Condition

A system **nests** if it can be composed as:
$$U_n = \text{Eval} \circ \text{Sample}_\eta \circ \text{Integrate}(U_{n-1})$$

with the requirement that there exists a quantity $Q$ (the sustainable rate $R$) satisfying:
$$Q(U_n) = Q(U_{n-1}) = Q_0 \quad \forall n$$

This is NOT automatic. It requires two conditions simultaneously:
1. **Timescale self-similarity:** Environment timescales at level $n$ differ from level $n-1$ by a factor that exactly compensates for loop-time changes.
2. **Conditioning boundedness:** Landscape conditioning $\kappa_n$ remains below $\kappa_{\text{crit}}(R_0)$ across all levels.

If either fails, nesting produces degradation rather than preservation. This is the honest version of SCAD's scale-invariance claim: it's a *conditional* result requiring two empirical checks, not an unconditional theorem.

### Definition 3: Purpose-Indexed Abstraction Operator

Given source information $S$, purpose $p \in \mathcal{P}$, and current ambiguity budget $\mu$:
$$A^{(t)} = R_p^\ell(S^{(t)}, \mu^{(t)})$$

where $R_p^\ell$ satisfies:
- **Purpose alignment:** $\|\nabla_A F(A; p)\|$ decreases monotonically until purpose criterion met
- **Ambiguity tracking:** $\mu^{(t+1)} = f(\mu^{(t)}, \text{surprise}_t)$ where surprise measures prediction error of current abstraction against new observations
- **Level construction:** $\ell$ is determined by solving $\min_\ell [D(A^\ell, S) + \beta I(S; A^\ell)]$ subject to purpose constraints, where $D$ is distortion and $I$ is information retained. The level emerges from this tradeoff rather than being specified.

### Definition 4: Sustainable Information Rate

$$R(\alpha, \kappa) = \frac{1}{2}\ln\left(1 + \rho_{\text{env}}^2 \cdot \frac{P}{P + \epsilon^2(\alpha, \kappa)} \cdot \text{SNR}_{\text{obs}}\right)$$

with $\epsilon^2(\alpha, \kappa)$ capturing transient decay plus steady-state floor. The two walls are:
- **W1 (budget):** $R = 0$ when $\alpha < 1$
- **W2 (quality):** $\kappa > \kappa_{\text{crit}}(\alpha, R_{\min})$ implies unbounded error growth

Nesting preserves $R$ iff both conditions hold at every level. This is the precise content of "scale invariance" stripped of its misleading proof status.

### Definition 5: Elastic Inference Protocol (from PGR)

For any frozen policy $\pi$, define readout queries $q^{\text{ans}}, q^{\text{path}}$ that produce:
- Answer probability: $p_t^{\text{ans}}(c) = \Pr(a = c \mid x, r_{\leq t}, q^{\text{ans}})$
- Path probability: $p_t^{\text{path}} = \Pr(a(r) = a^* \mid x, r_{\leq t}, q^{\text{path}})$

Control policy:
$$\text{Action}_t = \begin{cases} \text{Filter}(C) & \text{if } p_0^{\text{ans}}(c^*) < \tau_{\text{filter}} \\ \text{Succeed} & \text{if } p_t^{\text{ans}}(c^*) > \tau_{\text{succeed}} \\ \text{Fail} & \text{if } p_t^{\text{path}} < \tau_{\text{fail}} \\ \text{Continue} & \text{otherwise}\end{cases}$$

This is an inference-time control layer, not a learning mechanism. It complements but does not replace Definitions 1-4.

---

## Part IV: Relationships Between Components

```
                    ┌─────────────────────┐
                    │   BCLE (Def. 1)     │
                    │  Core operational    │
                    │  specification       │
                    └──────────┬──────────┘
                               │
              ┌────────────────┼────────────────┐
              ▼                ▼                ▼
   ┌──────────────┐  ┌──────────────┐  ┌──────────────┐
   │ Nesting      │  │ Retrospective│  │ Eligibility  │
   │ Condition    │  │ Evaluation   │  │ Traces       │
   │ (Def. 2)     │  │ (§I.2)       │  │ (§I.3)       │
   └──────┬───────┘  └──────────────┘  └──────────────┘
          │                │                │
          ▼                ▼                ▼
   ┌──────────────┐  ┌──────────────┐  ┌──────────────┐
   │ Sustainable  │  │ NN Diagnosis │  │ Forgetting    │
   │ Info Rate    │  │ via R(α,κ)   │  │ Prevention   │
   │ (Def. 4)     │  │              │  │ mechanism    │
   └──────────────┘  └──────────────┘  └──────────────┘
          │                                   
          ▼                                   
   ┌──────────────────────────────────────────────┐
   │         Purpose-Indexed Abstraction (Def. 3)│
   │    Generalizes allocation to constructed     │
   │    representational spaces                    │
   └──────────────────────────────────────────────┘
          │
          ▼
   ┌──────────────────────────────────────────────┐
   │      Elastic Inference (Def. 5, from PGR)    │
   │   Complementary inference-time control;       │
   │   orthogonal to learning mechanisms           │
   └──────────────────────────────────────────────┘
```

**Reading the diagram:** BCLE is the foundation. Nesting and eligibility traces are two consequences of applying it across scales. Retrospective evaluation informs why outcome-based scoring beats prediction under uncertainty. The sustainable rate gives us measurable walls instead of vague scaling claims. Purpose-indexed abstraction generalizes everything above to allow constructed (not just selected) representations. Elastic inference sits outside the learning loop as a complementary control strategy.

---

## Part V: What This Formalization Does NOT Claim

1. **No biological mechanism is asserted.** Nothing here says microtubules, tubulin tunneling, or MAP proteins implement any of this. Those were hypotheses dressed as verified results in the original corpus. They remain open questions.

2. **No uniqueness claims about nesting.** The original SCAD proved a unique fixed point under concavity conditions. Here we say only that *if* certain conditions hold, quality is preserved. Whether nature satisfies those conditions is empirical, not mathematical.

3. **No consciousness or experience claims.** Goal-directedness and self-modeling are functional descriptions of system behavior. Nothing here licenses statements about subjective experience.

4. **No architectural prescription.** The NSN blueprint from the original corpus assumed nesting was necessary for scaling. This formalization says nesting *preserves* quality when conditions hold — it doesn't say flat architectures can't work through other means (residual connections, multi-scale attention, etc.).

5. **No overclaiming of information-theoretic results.** The Gaussian channel formulas are standard. Their value is as organizing principles for identifying where systems fail, not as novel discoveries about biology or AI.

---

## Part VI: Open Questions This Formalization Makes Sharper

By separating durable structure from speculative mechanism and empirical assumption from mathematical derivation, several questions become cleanly statable:

1. **Does any real biological hierarchy satisfy timescale self-similarity?** Measure $m_i = \tau_{\text{env},i}/\tau_{\text{loop},i}$ across adjacent levels in neural hierarchies. If $m_i$ varies systematically, nesting-based explanations of scale preservation fail.

2. **What happens under partial path overlap?** The eligibility trace mechanism prevents interference for disjoint paths trivially. What is the actual forgetting curve as a function of overlap fraction? This determines whether the mechanism has practical value beyond toy problems.

3. **Can purpose-driven level construction be implemented computationally?** Ilievski argues levels should be constructed, not selected. Current hierarchical methods fix levels before task execution. Is there a tractable algorithm for solving $\min_\ell [D + \beta I]$ dynamically?

4. **Is the budget wall sharp or soft in practice?** Theory says $R = 0$ exactly at $\alpha = 1$. Real systems may show graceful degradation near threshold due to parallel processing, memory buffering, or other compensatory mechanisms not captured by single-loop models.

5. **How do elastic inference and learning interact?** PGR improves inference without changing weights. Does adding eligibility-trace-based online learning on top of elastic inference produce compounding benefits, or do they target different failure modes that don't compose?

---

## Closing Note

The original SCAD corpus contained genuine insights buried under layers of conflation between mathematical derivation, biological hypothesis, and architectural design. This document extracts what holds — budget-constrained local evaluation with path-dependent memory, retrospective scoring advantage under uncertainty, eligibility traces as architecture-level forgetting prevention, purpose-relative abstraction construction, and information rate as the correct scaling metric — and states it without borrowing credibility from proofs that proved assumptions or simulations that simulated abstractions.

The better theory isn't more elaborate. It's clearer about what kind of claim each component makes, what evidence supports it, and where the boundaries of current knowledge lie.
