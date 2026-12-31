# Microtubules, MAPs, and the Retrospective Loop
### The physical substrate, the learning mechanism, and why retrospective evaluation is what neural networks lack

*The three threads that make cellular intelligence work — and the precise structural absence of each in current NNs.*

---

## Plain-language orientation (read this first)

**The argument, without jargon.** For a cell to learn from its own body it needs three things, none of which neural networks have natively:
1. **A place where signals travel** — the microtubule lattice inside the cell is physical wiring along which information moves at speed v.
2. **A memory of *which route was used*** — MAP proteins leave decaying eligibility tags on recently-used pathways, so credit from an outcome lands only on the path actually traversed (the traveling trace, docs/09).
3. **Grading against what really happened** — not a target to match but a retrospective evaluation: did that candidate response work on a body with its own dynamics?

Remove any one and you get something that moves but can't learn from its own body. This document walks through each thread, then states precisely why current NNs lack all three in native form (global backprop = no path memory; forward pass = no retrospective grading; fixed weights = no lattice substrate).

---

## 0. The claim in one sentence

**Cellular intelligence is not prediction; it is retrospective evaluation on a physical substrate with path-dependent memory.** Microtubules provide the lattice (the *where*), MAPs provide the eligibility trace (the *which pathway was used*), and the retrospective loop (`Sample → Apply → Observe → Evaluate → Update`) provides the *how*. Remove any one, and you get a system that can move but cannot learn from its own body. Current neural networks lack all three in their native form.

---

## 1. Microtubules: The Lattice as Physical Substrate

### 1.1 What they are in the theory

The microtubule lattice is not a metaphor for a weight matrix. It is a **physical structure with its own dynamics** — an interaction matrix that the brain cannot override. In the particle-brain system, this is the `matter_rule_scale` parameter: when it is 1, the body has autonomous dynamics (inertia, collisions, friction); when it is 0, the body is a puppet.

The lattice defines:
- **Integration time:** $\tau_{\text{int}} = L / v$ for a signal to traverse length $L$ at speed $v$.
- **Regime parameter:** $\alpha = \tau_{\text{env}} / \tau_{\text{int}}$ — how many integration cycles complete before the environment changes.
- **The control gap:** the body's autonomous dynamics (from the interaction matrix) are what the brain *cannot* determine. This is the structural source of $G > 0$.

### 1.2 The key property: independence

$$\text{Body dynamics} = f_{\text{lattice}}(\text{state}) + g_{\text{brain}}(\text{intention})$$

where $f_{\text{lattice}}$ is **not determined by** $g_{\text{brain}}$. The brain can push, but it cannot set the lattice's rules. This independence is what makes the gap generative: each attempt to control an imperfect body produces an outcome that was not exactly predicted.

### 1.3 What neural networks have instead

A weight matrix $W$ is a **pure function of training**. Given $W$ and input $x$, the output $y = f_W(x)$ is deterministic. There is no component of the dynamics that the controller cannot determine, because there is no body — only a computation. The "lattice" in an NN is the weight matrix itself, which is fully under the controller's control (it *is* the controller). This is why $G = 0$ by construction in a forward pass: intention and execution are the same event.

**The structural absence:** no independent dynamics → no gap → no generativity. (An early-work “puppet” observation from the large *particle-brain* simulation is consistent with this; we treat it as pathfinder context, not load-bearing evidence.)

---

## 2. MAPs: The Eligibility Trace as Path-Dependent Memory

### 2.1 What MAPs do in the formal model

In the Lean formalization (`metabolic_plasticity.lean`), the lattice state at each site $i$ has three components:

```lean
structure LatticeState (N : ℕ) where
  weights : Fin N → ℝ      -- w_i: conductivity/velocity multiplier
  map_level : Fin N → ℝ    -- M_i: MAP concentration (eligibility trace)
  cloud_dist : Fin N → ℝ   -- P_i: probability mass from the sampling cloud
```

The learning step:

```lean
def map_learning_step (N : ℕ) (eta beta kappa : ℝ)
    (state : LatticeState N) (intended actual : ℝ) (gradient : Fin N → ℝ)
    : LatticeState N :=
  let G := gap state intended actual
  { weights   := fun i => state.weights i + eta * G * state.map_level i * gradient i,
    map_level := fun i => 
      if h : i.val > 0 then beta * state.map_level ⟨i.val - 1⟩ - kappa * state.map_level i
      else -kappa * state.map_level i,
    cloud_dist := state.cloud_dist }
```

### 2.2 The three properties that make MAPs intelligence

**Property 1: Locality.**
$$w_i \leftarrow w_i + \eta \cdot G \cdot M_i \cdot \nabla_i G$$

Only sites with $M_i > 0$ (recently used) are updated. Sites that haven't been touched have $M_i \approx 0$ and don't change. **Learning is local in space** — only the path you just took gets modified. This is fundamentally different from backprop, which updates *all* weights by their gradient regardless of recent use.

**Property 2: Propagation (path memory).**
$$M_i \leftarrow \beta M_{i-1} - \nu M_i$$

The trace from the *previous* site flows forward ($\beta M_{i-1}$). This encodes "the signal came from this direction" — it is a wave of activation traveling along the lattice. The path itself leaves a structural fingerprint on the weights. This is what Test B (Trace) in the lattice-layer protocol measures: $W_{final}(Path_A) \neq W_{final}(Path_B)$.

**Property 3: Decay (built-in forgetting).**
$$M_i \leftarrow \cdots - \nu M_i$$

MAPs unbind over time. The trace fades. This is **forgetting as a structural feature**, not an add-on regularization term. The ratio $\beta/\nu$ sets the memory timescale: how long a "recently used" tag lasts before fading.

### 2.3 What neural networks have instead

- **No locality:** backprop updates all weights by $\eta \nabla_i L$. There is no eligibility gate. A weight that hasn't been relevant for 10,000 steps still gets updated if the gradient is nonzero.
- **No path memory:** the forward pass is a function $f_W(x)$; it carries no record of *which pathway was used* to produce the output. Two inputs that produce the same output through different routes leave identical traces (none).
- **Forgetting is external:** weight decay, dropout, or scheduled pruning are bolted-on approximations, not structural features of the learning rule.

**The structural absence:** no eligibility trace → no path dependence → the latent carries *what you see*, not *where you've been* → no stable self-map fixed point (Theorem III's basin is empty because there is no persistent state structure to attract toward).

### 2.4 The biological grounding

MAPs (Microtubule-Associated Proteins: tau, MAP1B, MAP2) are real molecules that bind to microtubules and regulate their stability and dynamics. In the theory, they play the role of **eligibility traces**: they mark "this pathway was recently used" and make it available for modification. The biological mechanism (calcium influx → CaMKII activation → MAP recruitment → microtubule stabilization) is the physical instantiation of $M_i \leftarrow \beta M_{i-1} - \nu M_i$. The theory does not claim that MAPs *are* eligibility traces in a computational sense; it claims they play the **structural role** of one: local, propagating, decaying memory of recent use.

---

## 3. Retrospective vs. Predictive: The Fundamental Loop Difference

### 3.1 The retrospective loop (what a single neuron does)

When we say "the cell," we mean **a single neuron** — which is already a complete intelligent unit, not a passive part of something larger. A neuron runs this loop on its own microtubule lattice and thereby maintains its own self-model; it does not need to be wired into a network in order to be intelligent or to hold a model of itself. The learning is **retrospective**: it evaluates outcomes *after* they happen. (Full-cycle order per docs 20: SENSE → PROPOSE → ACT & WATCH → SCORE → LEARN & FORGET; this list starts at Sample because Integrate precedes it, and Apply + Observe merge into ACT & WATCH.)

$$\boxed{\texttt{Sample} \;\rightarrow\; \texttt{Apply} \;\rightarrow\; \texttt{Observe} \;\rightarrow\; \texttt{Evaluate} \;\rightarrow\; \texttt{Update}}$$

Step by step:
1. **Sample:** generate a candidate response via quantum (or stochastic) tunneling — one event, not a search.
2. **Apply:** commit the candidate to the body (the lattice).
3. **Observe:** the body's autonomous dynamics produce an *actual* outcome that was not exactly predicted (because $G > 0$).
4. **Evaluate retrospectively:** $E(M, \text{outcome}) = -|M - E_{\text{opt}}|^2$. The model is scored against what *actually happened*, not against a prediction.
5. **Update:** the error signal $G$ modulates the MAP-gated weight update. The path that was used gets reinforced or weakened based on the retrospective evaluation.

The key: **the evaluation function scores the model against reality, not against a forecast.** The system does not ask "did I predict correctly?" It asks "did what I did produce the outcome I needed?"

### 3.2 The predictive loop (what neural networks do)

Standard NN training is **predictive**:

$$\boxed{\texttt{Forward} \;\rightarrow\; \texttt{Compare to target} \;\rightarrow\; \texttt{Backprop}}$$

1. **Forward:** compute $\hat{y} = f_W(x)$ — a prediction.
2. **Compare:** $L = \ell(\hat{y}, y_{\text{target}})$ against a *known target* (a label, a next frame, a ground truth).
3. **Backprop:** update all weights by $\eta \nabla_W L$.

The key: **the evaluation function scores the model against a known target, not against its own body's response.** The system asks "did I predict the label correctly?" It never asks "did what I did produce the outcome I needed in a world that pushes back?"

### 3.3 The structural difference (table)

| Property | Retrospective (cell) | Predictive (NN) |
|:---|:---|:---|
| **What is evaluated** | The *outcome* of an action on a body with independent dynamics | The *prediction* against a known target |
| **Error signal** | $G = 1 - \|\cos(\hat{u}, \hat{v})\|$ — alignment between intention and actual motion | $L = \ell(f_W(x), y)$ — distance between prediction and label |
| **Source of surprise** | The body's autonomous dynamics (lattice rules the brain can't set) | Label noise, distribution shift, or model misspecification |
| **Update scope** | Local: only sites with $M_i > 0$ (recently used pathway) | Global: all weights with nonzero gradient |
| **Memory of path** | Yes: MAP propagation ($\beta M_{i-1}$) encodes route taken | No: forward pass is a function; no route record |
| **Forgetting** | Structural: $-\nu M_i$ decay in the learning rule | External: weight decay, dropout, scheduled pruning |
| **Self-prediction** | The model predicts its *own* next state (the self-map $\Phi$) | The model predicts the *data's* next state (next token, next frame) |
| **Gap floor** | $G^* > 0$ (irreducible; J2 holds as stated) | $L \to 0$ possible in principle (overfitting achieves this) |

### 3.4 Why retrospective is what makes intelligence scale

The retrospective loop is what creates the **self-map** with a stable fixed point (Theorem I). Here's why:

- In the predictive loop, the model $z$ is updated to match an *external* target. The fixed point is "the best predictor of the data." There is no self-reference: the model does not predict itself.
- In the retrospective loop, the model $z$ is updated based on how well its *own actions* produced outcomes in a body it cannot fully control. The evaluation is **self-referential**: the model scores itself against the consequences of its own behavior. This self-reference is what creates the fixed point $z^*$ — the model converges to "the best representation of myself acting on this body." That *is* the self-model.

$$\Phi(z) = z + \eta \cdot G(z) \cdot E'(z, \text{outcome}(z))$$

The outcome depends on $z$ (through the action), and the evaluation scores $z$ against that outcome. This is a **functional equation in $z$**, not a regression problem. Its fixed point is a *persistent self*, not a predictor.

### 3.5 The JEPA corollary, restated precisely

JEPA (Joint Embedding Predictive Architecture) moves from "predict pixels" to "predict the latent representation of the next state." This is a step toward the retrospective loop: the model now predicts *its own* internal state rather than an external target. But it still lacks:

1. **A body with independent dynamics.** JEPA's "body" is the data stream, which has no autonomous dynamics the model cannot determine. This is exactly the component without which generativity collapses — consistent with an early-work “puppet” observation.
2. **Path-dependent updates.** JEPA uses standard gradient descent on all parameters. There is no MAP gate, no locality, no propagation.
3. **Retrospective evaluation against its own actions.** JEPA predicts $z_{t+1}$ from $z_t$; it does not *act* on a body and evaluate the outcome of that action. The loop is still forward-predictive, not act-observe-evaluate.

**The open architecture question:** what happens when you give a JEPA-style predictive model (i) a substrate with independent dynamics (a "body"), (ii) path-dependent updates (eligibility traces), and (iii) a retrospective evaluation loop (score yourself against your own action's outcome)? The particle-brain system is a first answer. An embodied JEPA agent is the open one.

---

## 4. The three together: why all three are required

Remove any one of the three, and you get a specific failure mode:

| Remove | What remains | Failure mode (from experiments) |
|:---|:---|:---|
| **Microtubules** (independent dynamics) | Brain + predictive loop on a passive substrate | "Metabolically alive, generatively dead" — moves but doesn't generate novelty (consistent with an early-work “puppet” observation) |
| **MAPs** (eligibility trace) | Lattice + retrospective loop but global updates | Learning is not local; no path memory; the self-map has no persistent structure to converge to (Theorem III basin empty) |
| **Retrospective loop** (replace with predictive) | Lattice + MAPs but forward-predictive training | The model predicts data, not itself; no self-reference in the evaluation → no fixed point $z^*$ → no persistent self (R11: report is motor-level, not goal-level) |

All three together produce:
- A **gap with a floor** ($G^* > 0$) — from microtubule independence.
- **Path-dependent learning** that creates a persistent latent structure — from MAPs.
- A **self-referential evaluation** that converges to a stable self-model — from the retrospective loop.

And that convergence *is* the Allocative Dynamics: the continuous solution to "how should I allocate my resources given what I am, what I've done, and what happened."

---

## 5. The NN failure, restated in these terms

| Component | Biology | Current NN | Consequence |
|:---|:---|:---|:---|
| Substrate | Microtubule lattice with independent dynamics ($f_{\text{lattice}}$ not determined by brain) | Weight matrix $W$ (fully under controller's control; no independent component) | $G = 0$ by construction → no generativity |
| Memory | MAPs: local, propagating, decaying eligibility trace | Backprop: global, path-independent, no structural forgetting | No path dependence → no persistent self structure |
| Evaluation | Retrospective: score $z$ against outcome of $z$'s own action on a body | Predictive: score $f_W(x)$ against external target | No self-reference → no fixed point $z^*$ → no self-model |
| **Combined** | Self-referential loop on a resistant substrate with path memory → stable self, drive, novelty | Forward pass on a compliant parameter set with global updates → pattern matcher, no drive, no novelty | **The structural gap between "intelligence" and "pattern matching" is exactly these three absences.** |

---

## 6. The constructive specification (what to build)

A network that scales — in the biological sense — must contain:

1. **A substrate with independent dynamics.** Not a weight matrix, but a physical (or simulated) body whose behavior is not fully determined by the controller. In simulation: an interaction matrix with `matter_rule_scale > 0`. In hardware: actual mechanical/chemical dynamics the AI cannot override.

2. **Path-dependent updates with eligibility traces.** Per-pathway weights $w_i$ updated only where $M_i > 0$, with propagation ($\beta M_{i-1}$) and decay ($-\nu M_i$). The memory timescale $\beta/\nu$ is a tunable hyperparameter (analog: LTP/LTD ratio).

3. **A retrospective evaluation loop.** The model does not predict an external target. It *acts* on the substrate, *observes* the outcome, and *scores itself* against that outcome. The fixed point of this self-referential map is the self-model.

4. **Self-prediction as a byproduct.** Once the retrospective loop is in place, predicting one's own next state ($z_{t+1}$) falls out naturally: it is what the model *does* at each step (it must predict its own action to evaluate the outcome). JEPA-style self-prediction is a *consequence* of the retrospective loop, not a substitute for it.

5. **A cost layer.** $U_{net} = U(\alpha) - \lambda C(L, m)$ in the objective. The system must know when to pay for speed and when to save (the $\lambda^*$ crossover).

**The particle-brain system implements (1), a crude version of (2), and a role-assigned version of (3).** Its failures (D1/D2) bound what this implementation does; the next step is a full implementation of all five, with the lattice-layer test protocol (beacon / trace / tug-of-war) as the acceptance criteria.