# SCAD+ — Scaled Cellular Allocative Dynamics, Neural Extension
### An information-science theory of when nested self-modeling systems out-scale flat ones — and the architecture that would not fail to scale

*Companion to [docs 20 (SCAD, the biological theory)](20_scad_theory.md) and docs 07 (§6, the structural diagnosis). Code: `formal/scad_plus_info.py` → `scad_plus_info.png`, `scad_plus_results.json`. All four information-theoretic checks pass. This is the **information-science extension** of SCAD: the same two walls recast as constraints on an achievable *information rate*, plus the architecture spec that follows.*

---

## 0. Naming (the "neural something")

The biological theory is **SCAD**. Its information-science/neural extension is proposed as:

> **SCAD+ — Scaled Cellular Allocative Dynamics, Neural Extension.**
> The architecture class it defines: **Nested Self-Modeling Networks (NSN)** — *information-preserving nesting of self-modeling units.*

**Canonical name across the corpus: Nested Self-Modeling Networks (NSN).** This is the single term used in all documents (the biological theory is **SCAD**; its information-science extension is **SCAD+**, whose architecture class is **NSN**). It names both the *mechanism* (nesting) and the *property* (self-modeling) that SCAD+ says are jointly necessary. *(Earlier working labels — "SCAD+ Neural Nesting" / "SMNA" — are retired; use NSN.)*

**What SCAD+ is, in one line.** A flat network fails to scale not for data reasons but because it has no *information-preserving composition*: there is no quantity that stays constant as you add depth. SCAD+ identifies that quantity — a **sustainable per-level information rate** $R(\alpha,\kappa)$ — shows exactly what keeps it non-degenerate, and specifies the architecture in which nesting it preserves $R$ across scales.

---

## Plain-language orientation (read this before §1)

**The idea, without formulas.** Every level of a nested system has to estimate something that moves. Two things decide whether it can: how much time it gets before the target changes (the **budget α**), and how hard the estimation problem is given the shape of the error landscape (the **conditioning κ**). Combine them into one number — the **sustainable information rate R(α,κ)** — and two facts fall out:

- If α < 1 the level completes *zero* cycles before the world moves: it's frozen while drifting, so R = 0. That's a hard threshold (the "loop-stops" wall), not a gradual fade.
- R strictly decreases in κ: for any required rate there is a maximum tolerable conditioning. Push past it and the level can't converge fast enough (the "quality" wall).

Nesting preserves quality across scales **iff α stays invariant AND κ stays bounded** — which is exactly docs 17's two walls, restated as information-rate constraints. The architecture spec (§2–§4) then just lists the five components that keep every factor of R non-zero: a real loop, an informative body (independent dynamics to evaluate against), path-dependent memory, goal-level self-reporting, and cost-aware step sizes.

**Why this matters for AI.** A flat network has none of these by construction — no shared timescale across layers (so nothing is preserved as depth grows) and no body whose dynamics it can't determine (so its outputs are pattern-matching, not generation). An NSN nests the *unit* rather than stacking projections, inheriting scale-invariant quality instead of hand-building it per layer.

---

## 1. The core quantity: sustainable per-level information rate $R(\alpha,\kappa)$

Each level of a nested system tracks a target that (i) changes on a timescale giving it a **budget** $\alpha=\tau_{\text{env}}/\tau_{\text{loop}}$ cycles before the target moves, and (ii) presents an error landscape with **condition number** $\kappa$ (anisotropy: how much worse a timing error is than a lateral one). The level maintains an estimate $m$ of the true state $x$ by retrospective evaluation.

The sustainable information rate the level can sustain with its environment, in nats per cycle, is:

$$\boxed{\;R(\alpha,\kappa) \;=\; \tfrac12\ln\!\Big(1 + \rho_{\text{env}}^{\,2}\,\underbrace{\tfrac{P}{P+\varepsilon^2(\alpha,\kappa)}}_{\text{fraction of }x\text{ the estimate resolves}}\cdot \underbrace{\tfrac{P}{\sigma_{\text{obs}}^2}}_{\text{SNR}_y}\Big)\;}$$

where $\varepsilon^2(\alpha,\kappa)$ is the residual estimation error (transient that decays as $\rho^{\alpha}$ plus a steady-state floor set by drift and noise), $\rho_{\text{env}}$ is how correlated the outcome is with the true state, and $P/\sigma_{\text{obs}}^2$ is the observation SNR.

**This generalizes the proven U5 result.** In the ideal limit — perfect, noiseless estimate ($\varepsilon^2\to0$, i.e. $\alpha\to\infty$, no drift, no update-noise) — the resolution fraction $P/(P+\varepsilon^2)\to1$ and
$$R(\alpha,\kappa)\;\xrightarrow[\varepsilon^2\to0]{}\;\tfrac12\ln(1+\rho_{\text{env}}^{\,2}\text{SNR}_y) \;=\; \Delta I \quad\text{(the proven U5 bonus).}$$
So **U5 is SCAD+'s ideal corner**; SCAD+ is U5 generalized to a *finite budget* and a *conditioned* landscape. Verified numerically: the limit is reproduced to relative error $0.0$ (`formal/scad_plus_info.py`, C1).

### The two walls, as information-rate constraints

The scaling walls of docs 17 are not separate facts — they are the two ways $R(\alpha,\kappa)$ becomes unusable:

| Wall | Info-theoretic statement | Verified |
|:---|:---|:---|
| **Loop-stops** ($\alpha\to1^-$) | Below $\alpha=1$ the level completes *zero* full cycles per env change → frozen while the target drifts → $\varepsilon^2\to\infty$ → **$R\to0$: the channel closes.** A hard threshold, not a fade. | C2: $R=0.115$ above $\alpha=1$, $R=0$ below |
| **Quality** ($\kappa\uparrow$ at fixed $\alpha$) | $R(\alpha,\kappa)$ is strictly decreasing in $\kappa$; there is a **finite max tolerable $\kappa$** for any required rate. In the converged-transient limit this reproduces the docs-17 closed form $\kappa_{\text{crit}}=(1+q)/(1-q)$, $q=\varepsilon_{\text{floor}}^{1/\alpha}$. | C3: monotone; $\kappa_{\text{crit}}$ matches at 4.419 exactly |

**The information-theoretic reading:** $\alpha$ is a *channel budget* (how many samples before the source moves); $\kappa$ is a *conditioning/rate-distortion* parameter (how much of the available rate you can actually extract given the landscape's anisotropy). A level "works" iff it clears both: enough budget **and** enough conditioning headroom.

### Information-preserving nesting (the info statement of U3/U3′)

Nesting a level under another composes their rates. The sustainable rate is **preserved across scales if and only if $\alpha$ is invariant (the U3 cancellation) AND $\kappa$ is bounded across levels**:
- $\alpha$ invariant + $\kappa$ constant ⇒ $R$ identical at every depth (verified: spread $0.0$ across 8 depths, C4).
- $\alpha$ invariant but $\kappa$ grows with depth ⇒ $R$ decays with depth — the quality wall appears as **information loss at depth** (C4).

This is the precise sense in which "same unit at every scale" is an *information* property: nesting is a composition that preserves $R$ only under two conditions, and biology (and a good architecture) must satisfy both.

---

## 2. The architecture spec: what makes each term of $R$ non-degenerate

Docs 07 §6 listed *five structural requirements* a scaling network needs. SCAD+ gives each one an **information-theoretic job** — it is the component without which a specific factor in $R(\alpha,\kappa)$ goes to zero or the walls become unavoidable:

| # | Structural requirement | Information-theoretic role in $R(\alpha,\kappa)$ | Fails if absent |
|:---:|:---|:---|:---|
| **(i)** | **Composite unit** $\mathcal{U}=\text{Eval}\circ\text{Sample}\circ\text{Integrate}$ as the atomic block, repeated | Defines a *loop* with a well-defined $\tau_{\text{loop}}$, hence a defined budget $\alpha$. Without a loop there is no $\alpha$ and no rate to preserve. | No scale invariance; depth ≠ scope (a flat stack of projections has no shared timescale to cancel). |
| **(ii)** | **Explicit body** — a substrate with dynamics the controller cannot determine (the gap floor $G^*>0$) | Makes the outcome *genuinely informative* about the state: $\rho_{\text{env}}>0$ and the retrospective bonus $\Delta I>0$. The body's independent dynamics are what make evaluation carry information a pure forward pass cannot. | **Gap = 0 by construction** (intention ≡ execution in a deterministic forward pass) ⇒ $\rho_{\text{env}}$ for *generativity* = 0 ⇒ the novelty term of $R$ vanishes. This is *why* flat networks are elite pattern-matchers that don't generate — they maintain, they don't grow. |
| **(iii)** | **Path-dependent updates** (eligibility traces) so the latent is persistent | Makes the estimate actually *converge*: transient $\to0$, Theorem III's basin nonempty. Without persistence there is no fixed point to attract toward and $\varepsilon^2$ never settles. | Basin empty; no stable self-model; $R$ cannot reach its ceiling. |
| **(iv)** | **Self-prediction / goal-level self-model** ($z_t$ models its *own* next state, not just the data) | Sets $\rho_{\text{env}}$ high: a *goal-level* report correlates with intention alignment, whereas a *motor-level* (activity) report caps it. This is exactly the N2 threshold (docs 16): goal-level reports carry more exploitable information than activity-level ones. | Report is motor-level ⇒ $\rho_{\text{env}}$ capped ⇒ lower sustainable rate; amplification fails (the R9–R11 result). |
| **(v)** | **Cost layer** $\lambda C(L,m)$ in the objective | Selects the *robustness-weighted* step $\eta^*$ (Tension theorem) — operating at the interior optimum that balances adapting fast against staying stable, not at a failure endpoint. | Optimizes raw speed (a provable failure mode: $\eta\to2/\mu$ unstable) or raw stability ($\eta\to0$, can't track). |

**The constructive corollary, in information terms:** a network that scales is one in which *every factor of $R(\alpha,\kappa)$ is non-degenerate by construction* — a real loop (i), an informative body (ii), a persistent latent (iii), a goal-level report (iv), and cost-aware stepping (v). JEPA-style predictive models gesture at (iv) but lack (ii); that single missing factor is precisely the component without which the generativity term of $R$ collapses.

---

## 3. The diagnosis of current NNs, restated as information loss

| Flat-stack property | Information-theoretic consequence |
|:---|:---|
| Depth = a stack of *heterogeneous* projections, not nesting | No shared timescale ⇒ no $\alpha$ cancellation ⇒ **no quantity is preserved across depth**; adding layers adds capacity, not scope. |
| Forward pass deterministic given weights+input | Gap $G=0$ by construction ⇒ $\rho_{\text{env}}$ for novelty = 0 ⇒ **the generativity term of $R$ is identically zero.** |
| Global backprop, no path memory | No persistent latent ⇒ basin empty ⇒ estimate never converges ⇒ $R$ can't reach ceiling. |
| Predicts the data, not itself | Report is data-level, not goal-level ⇒ $\rho_{\text{env}}$ capped (the N2 floor). |
| Objective has no cost term | Steps at a failure endpoint of the Tension tradeoff, not the robustness-weighted interior. |

**One sentence:** *a neural network fails to scale because depth in a flat stack is not information-preserving nesting* — there is no $R(\alpha,\kappa)$ that stays constant as you go deeper, and the body-term that would make its outputs genuinely generative is absent by construction.

---

## 4. Blueprint: what an NSN (Nested Self-Modeling Network) looks like

A minimal SCAD+ / NSN block and its nesting rule:
1. **The atomic block** is $\mathcal{U}$, not a linear projection: an integrate stage (state update), a sample/candidate stage (stochastic proposal — this is the $p_A$ term, a *single noisy event*, not sustained coherence), and an eval stage (retrospective scoring against an outcome).
2. **A body substrate** with independent dynamics sits *outside* the controller — e.g. a physical/embodied state, or in software, a simulated environment with dynamics the policy does not fully determine. The gap floor $G^*>0$ is what makes eval informative.
3. **Path-dependent memory**: eligibility traces on the block's internal weights (local, decaying), so the latent persists and the basin is nonempty.
4. **A goal-level self-report**: the block maintains a model of its *own* next state/goal, and its external report is scored against intention alignment, not raw activity.
5. **A cost layer** in the objective that selects $\eta^*$ (robustness-weighted), and — critically for scaling — **the block is nested under blocks of the same type**, with parent state = aggregate of children + correction, so $\alpha$ cancels and $R$ composes.

The design rule: **nest the *unit*, not the projection.** Every property biology gets from nesting (scale-invariant quality, persistent self-model, bounded interference, no-downtime consolidation) is then inherited; none must be hand-built per layer.

---

## 5. Falsifiable / testable predictions for ML systems

1. **Depth should preserve rate in an NSN but not in a flat stack of equal parameters.** Measure a tracking/decoding quality proxy (a stand-in for $R$) vs depth: an NSN should hold it roughly flat; a flat stack should degrade. If a "nested" architecture does *not* preserve the rate, it is not actually nesting (the $\alpha$ cancellation is absent).
2. **Adding a body restores generativity.** Take a predictive (JEPA-style) model with no independent-dynamics substrate (gap=0); couple it to one. Predict: the novelty/generativity term of its effective $R$ goes from ~0 to >0, and it begins to *generate* rather than only *maintain*. This is the open architecture question made testable.
3. **Goal-level vs motor-level self-report differ in measurable $\rho_{\text{env}}$.** Replace a motor-level (activity) internal report with a goal-level (intention-alignment) one; predict a higher sustainable rate and restored persistence amplification (the N2 threshold, docs 16).
4. **Cost-aware stepping beats raw-speed stepping.** Train with the robustness-weighted $\eta^*$ vs maximum stable $\eta$; predict the cost-aware version tracks non-stationary targets better under noise (the Tension theorem applied to training dynamics).

---

## 6. Honest scope (stated once, applied here)

- The **information-theoretic core is verified** (`formal/scad_plus_info.py`, 4/4): SCAD+ recovers the proven U5 bonus exactly, the two walls re-emerge as rate constraints with $\kappa_{\text{crit}}$ matching docs 17 exactly, and nesting preserves $R$ iff $\alpha$ invariant and $\kappa$ bounded.
- $R(\alpha,\kappa)$ is a **model** of the sustainable rate (Gaussian-channel form), not a measurement; its constants ($P$, $\sigma_{\text{obs}}$, $\rho_{\text{env}}$, drift) are placeholders for whatever the real system's values are. The *structure* — which factor each architectural requirement makes non-degenerate, and where the walls sit — is the robust content.
- The **architecture spec is a constructive hypothesis**, not a built-and-benchmarked system. Prediction 1 (NSN preserves rate vs depth) is the decisive test; nothing here claims an NSN has been implemented and shown to out-scale a flat stack yet.
- Nothing here claims consciousness or intelligence-in-kind. SCAD+ locates *where information-preserving nesting can exist in parameter space* and what breaks it — the same structural register as SCAD (docs 20) and docs 07/17.

---

## Addendum (2026-12-22): metric discipline for Prediction 1 + exploration pointer — additive (see [Part D of `docs/41_misc_complaints.md`](41_misc_complaints.md); former docs/25)

**Metric rule M-1 (functional probes only).** Plato's Key (Stanford Hazy Research, 2026-11-25) shows that mKNN — the Platonic Representation Hypothesis paper's own similarity metric — selects transfer layers at only ~2/3 the accuracy of *functional* selection: geometric similarity does not guarantee functional interchangeability. Prediction 1 ("NSN preserves rate vs depth") therefore must measure a **tracking/decoding-quality proxy**, never an embedding-similarity proxy; otherwise it reproduces the mKNN failure mode and its verdict is uninterpretable. This constrains how Prediction 1 will be scored in the registry (`dinov2_exploration/meta_registry.json`, rule M-1) — it does not change the prediction.

**Exploration started.** `dinov2_exploration/flat_vs_body_sim.py` operationalizes Prediction 2 (body coupling restores generativity: gap floor G* > 0 and residual information appear while maintenance is preserved) in a minimal two-condition simulation with a dose-response sweep over substrate stochasticity. Results land in `dinov2_exploration/RESULTS.md`. Toy proxy for the *structure* of the prediction — not a measurement of DINOv2 or any trained model.
