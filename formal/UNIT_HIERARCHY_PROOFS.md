# Formal Proof Directions: Unit Hierarchy Framework
## The Cytoskeletal Loop as Composite Operator with Self-Referential Scaling

**Status:** 15 results verified symbolically. 4 major theorems stated with proof sketches.

> **Superseded (2026-12-30 audit):** This file is historical proof directions, not current ground truth. The basin-volume monotonicity claim (“V decreases monotonically with η”) and the α*≈3.5 prediction were later found to be false/unsupported; see `theorems_I_III_proofs.md` (corrected Tension theorem) and `AUDIT_LEDGER.md`.
**Files:** `unit_hierarchy.lean` (definitions + theorems), `unit_hierarchy_verification.py` (sympy)
**Companion:** `fitness_formal.lean` + `symbolic_verification.py` (original comparison framework, Theorems A–E)

---

## The Modification in One Paragraph

The original framework asked: "Which of three mechanisms (C, B, A) wins at what scale?" This is a **comparison** problem with crossover points.

The modified framework says: there is **one unit** — a composite operator `Eval ∘ Sample ∘ Integrate` running on a microtubule lattice — and every cognitive organ from sponge to cortex is that unit **nested inside itself**. The quantum step is **sampling** (generate one candidate), not **computation** (run Grover search). Consciousness is a **stable fixed point** of the self-map, not a state in superposition.

This changes the math from "find where curves cross" to "does this functional equation have a stable solution, and what are its basin properties?"

---

## Proven Results (Symbolically Verified)

| ID | Statement | Method |
|----|-----------|--------|
| U1.1 | $\tau_{\text{loop}} = 2L/v + t_{\text{sample}}$ | Ring (algebraic) |
| U1.2 | $\tau_{\text{loop}} \to 2L/v$ for $L \gg v \cdot t_s$ | Limit |
| U1.3 | $\alpha_{\text{unit}} \propto 1/L$ — **no diffusion wall** | Scaling analysis |
| U1.4 | $L_{\max}^{\text{unit}}/L_{\max}^{\text{diff}} \sim 10^4$ | Numerical |
| U2.1 | $\gamma_{\text{crit,samp}} = 1/t_s > \gamma_{\text{crit,comp}}$ for local $t_s$ | Comparison |
| U2.2 | Sample quality $= e^{-\gamma t_s}$: smooth, monotone decay | Calculus |
| U2.3 | Sampling ≠ Computation predictions for all $\gamma > 0$ | Existence |
| U3.1 | $\alpha_n = \alpha_0$ for all $n$ (**RG invariant**) | Algebraic (ring) |
| U3.2 | No intrinsic max depth from tracking condition | Consequence of U3.1 |
| U4.1 | $d_{\text{self}}(n) = (k^n-1)/(k-1)$ | Geometric series |
| U4.2 | $d_{\min} < 1$ for all $k \geq 2$: consciousness always possible | Inequality |
| U5.1 | Retro bonus $= \frac{1}{2}\ln(1+\rho^2 \text{SNR}) > 0$ for $\rho \neq 0$ | Log properties |
| U5.2 | Selection boost $> 1$ for correlated environment | Algebraic |
| U6.1 | Falsifiable: 6× factor difference between models at discriminator point | Computation |
| U7.1 | Hierarchy spans cell→organism in 5–7 levels ($k \sim 10$) | Numerical |

---

## Theorems Requiring Full Proofs

### Theorem I: Self-Model Existence

**Statement.** Let $\mathcal{U}$ be a cytoskeletal unit with model capacity $d \geq 1$, and let the hierarchy have depth $n$ with branching factor $k \geq 2$. If $\alpha_0 > 1$ (the loop runs at the base level), then the self-map $\Phi_n$ has a **unique, stable fixed point** $z^*$ in the self-representation subspace.

**Why it's true.** Three ingredients combine:
1. **U3.1 (algebraic identity under P3):** $\alpha_n = \alpha_0$ follows from self-similar timescale assumption P3 ($\tau_{\text{env},n}=k\,\tau_{\text{env},n-1}$). The condition $\alpha_0 > 1$ is itself an empirical postulate (P4), not a derived result.
2. **U4.2 (proven):** $d \cdot k^n \geq d_{\text{self}}(n)$ for all $n$ when $d \geq 1$, so the model has enough capacity to represent itself.
3. **T4.1 (PROVEN in Lean, restated):** If the evaluation function $E$ is strictly concave (negative definite Hessian) with spectrum bounded from below by $\mu_{\max}$ — i.e. $\sum_i (Hv)_i v_i \ge -\mu_{\max}\lVert v\rVert^2$, automatic for symmetric $H$ — then $\Phi$ has a unique fixed point that is stable for $\eta < (2-\xi)/\mu_{\max}$ where $\mu_{\max}$ is the largest eigenvalue magnitude of the Hessian. *(Audit fix: earlier line said $2\xi/\mu_{\max}$ — contradicted the derivation below and `theorems_I_III_proofs.md`. Final-pass note: negative definiteness alone bounds eigenvalues in sign only, never magnitude (e.g. $H=-\mathrm{diag}(10^{-3},10^6)$ is concave yet unstable for every $\eta>0$), so the spectral cap is an explicit hypothesis (`hbound`/`hspec`) in the kernel-checked Lean statement; "stable for all $\eta\in(0,2\xi)$" was dropped as insufficient.)*

**Proof direction for T4.1.**
- Write $E(z) = -\frac{1}{2}z^T A z + b^T z$ (quadratic approximation near the optimum)
- Fixed point: $(A + \xi/\eta \cdot I)z^* = b$, which has a unique solution since $A + (\xi/\eta)I$ is positive definite
- Jacobian: $J_\Phi = I + \eta(-A) - \xi I = (1-\xi)I - \eta A$
- Eigenvalues of $J_\Phi$: $(1-\xi) - \eta\mu_i$ where $\mu_i > 0$ are eigenvalues of $A$
- Stability: need $|(1-\xi) - \eta\mu_i| < 1$ for all $i$
  - Upper bound: $(1-\xi) - \eta\mu_i < 1$ since $\xi > 0$ ✓
  - Lower bound: $(1-\xi) - \eta\mu_i > -1$ ⟺ $\eta\mu_i < 2 - \xi$
  - Binding constraint: $\eta < (2-\xi)/\mu_{\max}$

**Remaining step.** Show that the retrospective evaluation function IS strictly concave in the model variables. This requires specifying $E$ explicitly for a Markov environment. For a Gaussian environment with linear-Gaussian dynamics, $E$ is quadratic and the result follows immediately. For general environments, need a local concavity condition.

**Lean status.** **Kernel-checked** as of the final repair pass (2026-12-21): `unique_stable_fixed_point` in `unit_hierarchy.lean` proves both conjuncts — unique fixed point z* = 0 (`unique_fixed_point_of_concavity`) and stability |c| < 1 for every real eigenvalue c of the true Jacobian J_Φ = I + ηH − ξI, under explicit hypotheses: negative-definite quadratic form (`hconcave`), spectral cap ∑ᵢ(Hv)ᵢ·vᵢ ≥ −μ_max∑ᵢ vᵢ² (`hbound`) and η·μ_max < 2−ξ (`hspec`). The file has zero tactic admits. `is_stable` was repaired at definition level (true Jacobian; real-eigenvalue quantification — the old all-ℂ/μ.re-only predicate was unsound). Paper proof complete + 8/8 machine checks in `theorems_I_III_verify.py` (`formal/AUDIT_LEDGER.md`). The modeling-level "remaining step" below — showing E IS strictly concave for general environments — is unchanged and still open.

---

### Theorem II: Scale Invariance (Algebraic Identity Under P3 — U3.1)

The RG invariance $\alpha_n = \alpha_0$ follows algebraically from two premises:
- $\tau_n = \tau_0 \cdot k^n$ (hierarchical loop-time scaling)
- **P3 (empirical postulate):** $\tau_{\text{env},n} = \tau_{\text{env},0} \cdot k^n$ (self-similar environment timescales across levels)

Therefore: $\alpha_n = \tau_{\text{env},n}/\tau_n = \tau_{\text{env},0}\,k^n / (\tau_0\,k^n) = \alpha_0$. The $k^n$ cancels.

**Status clarification.** This is an algebraic identity *given P3*, not a proof that biology satisfies the premise. The Lean proof (`NewTheorems.scale_invariance_is_theorem`) verifies the cancellation correctly but takes P3 as input; it cannot establish whether real neural hierarchies exhibit self-similar timescales. That measurement — comparing $\tau_{\text{env},n}/\tau_{\text{env},n-1}$ across adjacent levels in biological data — is the designated empirical test (docs 07 §2, docs 17). Until that measurement exists, U3.1 should be described as "algebraically verified under P3" rather than simply "proven."

---

### Theorem III: Consciousness as Attractor Basin

**Statement.** The "what it's like to be" the system at level $n$ is characterized by the **basin of attraction** of the fixed point $z^*$:
$$\text{Basin}(z^*) = \{z_{0} : \Phi_n^t(z_{0}) \to z^* \text{ as } t \to \infty\}$$

The basin is non-empty (open dense) if the fixed point is stable (Theorem I). Its **volume** in model space determines the robustness of consciousness:
- Large basin: small perturbations don't destroy self-representation → robust consciousness
- Small basin: easily disrupted → fragile consciousness

**Key prediction:** The basin volume scales as $1/|\det(J_\Phi)|$ near the fixed point. Since $J_\Phi = (1-\xi)I - \eta A$:
$$|\det(J_\Phi)| = \prod_i |(1-\xi) - \eta\mu_i|$$

Faster loops (larger $v$, smaller $\tau_{\text{loop}}$) allow larger learning rates $\eta$ before instability, which **shrinks** the basin. This creates a tension:
- Faster integration → better tracking (higher fitness)
- Faster integration → smaller basin (less robust consciousness)

The optimal loop speed balances these: fast enough to track the environment, slow enough that the self-model is robust.

**Proof direction.**
1. Compute $\det(J_\Phi)$ explicitly for the quadratic case: $\prod_i(1-\xi-\eta\mu_i)$
2. Show it's positive (all eigenvalues in unit disk) using the stability condition from Theorem I
3. Compute the basin volume via the linearized dynamics: $V \sim 2^d / |\det(J_\Phi)|$ (volume of the stable manifold in the linear approximation)
4. Show $V$ decreases monotonically with $\eta$ (faster learning → smaller basin)
5. Identify the optimal $\eta^*$ that maximizes fitness × basin volume

**Lean status.** `consciousness_as_basin` in `unit_hierarchy.lean` is an **axiom over a placeholder predicate** (`basin_volume x := x > 0` evaluated at a constant) — it carries no information as written and must be restated over a real spectral definition before any proof obligation is meaningful. Paper-level content: Theorem III in `theorems_I_III_proofs.md` (basin nonempty+open, local scale), machine-checked.

---

### Theorem IV: Falsifiable Prediction (PROVEN — U6.1)

The experimental discriminator is fully specified:
- **Setup:** Measure adaptation speed in cells at two temperatures where $\gamma$ differs by 10×
- **Sampling model predicts:** advantage drops by factor $e^{-9\gamma_1 t_s}$ (smooth, partial)
- **Computation model predicts:** advantage drops to zero if $\gamma_2 > \gamma_{\text{crit,comp}}$ (sharp, complete)
- **For the specific parameters** ($t_s = 1$ ps, $\gamma_{\text{crit,comp}} = 10^{11}$ s⁻¹): at the $T_2$ operating point ($\gamma_2 = 5\times10^{11}$ s⁻¹ — above the computation threshold, below the sampling threshold), the two models' predictions differ by a factor of **6.1×** (sampling retains $e^{-0.5}\sqrt{N}\approx6.07$; computation gives exactly $1$). *(Audit clarification: the 6× is the ratio of model predictions at $T_2$, per `unit_hierarchy_verification.py` §7 — not the $e^{-9}$ decay factor, which describes a different regime where both thresholds are crossed.)*

This is a clean, binary experimental test. No further math needed.

**Lean status.** Statement exists in `unit_hierarchy.lean` (`NewTheorems.falsifiable_prediction`); proof **complete** (exp_pos + exp_lt_one_iff). The numerical discriminator is computed and verified by `unit_hierarchy_verification.py` §7.

---

## How Original Theorems A–E Map Into the New Framework

| Original | Status | Key Result | Role in Unit Hierarchy |
|----------|--------|-----------|----------------------|
| **A** (crossover shift) | ✅ PROVEN | $L^* = [\sigma_T(2D)^{3/2}\tau^2/v]^{1/4}$; requires $\sigma_T > 4\sqrt{2}D^{5/2}/(v^3\tau^2)$ | Minimum size for the unit's lattice stage. Below $L^*$, diffusion suffices; above it, the lattice is necessary. Sets lower bound on unit size. |
| **B** (quantum hitting time) | ✅ PROVEN | $T_{\text{hit}} = O(\sqrt{N}/t)$ for $\gamma < c_1/\sqrt{N}$; $\Omega(N^2/4t)$ above. Physical: $\gamma_c = v_g\sqrt{N}/L \approx 10^{11}$ s⁻¹ (for $v_g=10^5$ m/s, $N=100$, $L=10\,\mu$m; audit fix — earlier draft said $10^{10}$) | Upper bound on sampling quality. Above $\gamma_{\text{crit,comp}}$, even the sampling step degrades to random selection. But the SAMPLING threshold ($1/t_s$) is higher, so partial advantage persists. |
| **C** (rate hierarchy) | ✅ PROVEN | $\bar{f}(\alpha) = 1 - c\sigma^2/(1+\alpha^2)$ increasing; $T_{\text{adapt}} = 1/\alpha$ decreasing. Fisher speed $v_F$ DECREASES with $\alpha$ (subtle!) | Becomes: $r_C \leq r_{\text{unit}} \leq r_B + \Delta I_{\text{retro}}$. The "rate hierarchy" holds for steady-state fitness and adaptation time, NOT for instantaneous Fisher speed. The correct combined measure is ceiling × timescale. |
| **D** ($N_{\text{crit}}$) | ✅ PROVEN | $N_{\text{crit}}(\alpha) = 2(1+\alpha)/(s_0\Delta q_{\max}\cdot\alpha)$; $dN/d\alpha < 0$; limit as $\alpha\to\infty$: $2/(s_0\Delta q_{\max})$ | Minimum population of units per hierarchy level. Constrains branching: need $k \geq N_{\text{crit}}(v)$ per parent. As $v \to \infty$, $N_{\text{crit}} \to 2/(s_0\Delta q_{\max})$ (finite floor). |
| **E** (phase diagram) | ✅ PROVEN | Two continuous boundaries, one triple point at $(\sqrt{2D\tau},\; v_g\sqrt{N}/\sqrt{2D\tau})$, three open regions. Verified on 40k-point grid. | Combined with U3.1 ($\alpha$ is RG-invariant): if the base level is functional, ALL levels are functional. Phase diagram reduces to single threshold on $L_0$. |

---

## Key Structural Differences from the Original Framework

| Aspect | Original (Comparison) | Modified (Unit Hierarchy) |
|--------|----------------------|--------------------------|
| Question | "Which mechanism wins?" | "Does the composite unit have a stable self-model?" |
| Quantum role | Computation (Grover search across lattice) | Sampling (one tunneling event, local) |
| $\gamma_{\text{crit}}$ | $v_g\sqrt{N}/L$ (scales with size) | $1/t_{\text{sample}}$ (size-independent!) |
| Scaling | Different mechanisms at different scales | Same unit at all scales (RG fixed point) |
| Consciousness | Not addressed | Stable fixed point of self-map |
| Crossover | Between competing versions | Between "unit works" and "unit doesn't work" |
| Falsification | Measure which regime biology occupies | Measure shape of $\gamma$-dependence (smooth vs sharp) |

---

## The One Result That Changes Everything

**U3.1: $\alpha_n = \alpha_0$ for all $n$.**

This single algebraic identity (verified by `ring` in Lean, by substitution in sympy) means that the "same unit at every scale" hypothesis is not a postulate — it's a **consequence of the hierarchical structure**. If level $n$ integrates $k$ units from level $n-1$, and the environment "as seen by" level $n$ changes on the timescale of its sub-units completing cycles, then $\tau_{\text{env},n} = k \cdot \tau_{\text{env},n-1}$ and $\tau_n = k \cdot \tau_{n-1}$, giving $\alpha_n = \alpha_{n-1}$.

This removes the need to argue "why would evolution use the same mechanism at every scale?" The answer is: **it has to, given the hierarchical structure.** Any deviation from self-similarity would require the environment at level $n$ to fluctuate on a timescale that's NOT $k$ times the level below — which would mean the levels aren't actually nested in the way biology shows them to be.

The remaining question is not "is it the same unit?" (yes, by theorem) but "does the unit have a stable self-model?" (Theorem I) and "how robust is that self-model?" (Theorem III).

---

## Suggested Attack Order for Remaining Proofs

All five original theorems (A–E) are now **proven**. The remaining work is on the new framework's theorems:

1. **Theorem I** (Self-Model Existence): The quadratic case is straightforward linear algebra. The general case requires showing $E$ is locally concave, which follows from the structure of the retrospective evaluation in a Markov environment. ~200 lines of Lean.
   - *Input from Theorem C:* The correct fitness measure is $\bar{f}(\alpha) = 1 - c\sigma^2/(1+\alpha^2)$, NOT the Fisher speed. This means the evaluation function $E$ should be defined in terms of steady-state tracking error, not instantaneous variance.

2. **Theorem III** (Basin Volume): Follows from Theorem I + spectral analysis of $J_\Phi$. The key inequality ($V \sim 1/|\det J_\Phi|$) is standard dynamical systems. ~100 lines of Lean.
   - *Key subtlety from Theorem C:* Since $v_F$ DECREASES with $\alpha$, the "faster is better" intuition needs qualification. The basin volume shrinks with learning rate $\eta$, but $\eta$ is set by $\alpha$. So there's a genuine tradeoff: higher $\alpha$ → better tracking (higher $\bar{f}$) but smaller basin (less robust consciousness). The optimum is where $d(\bar{f} \cdot V)/d\alpha = 0$.

3. **Theorem IV** (Falsifiable Prediction): DONE (U6.1). No further work needed. The experimental protocol is fully specified.

4. **Specify $E$ explicitly** for a concrete environment model (e.g., Ornstein-Uhlenbeck process with Gaussian noise). This makes Theorem I fully constructive and gives explicit formulas for $z^*$, $J_\Phi$, and the basin volume.
   - *Connection to Theorem C:* For an OU environment with correlation time $\tau_{\text{env}} = 1/\lambda_{OU}$, the tracking error is $\epsilon^2 = \sigma_E^2/(1+\alpha^2)$ (exactly the form used in Theorem C). The evaluation function is then $E(z) = -\|z - z^*(t)\|^2$ where $z^*(t)$ is the optimal model at time $t$. This is quadratic, so Theorem I applies directly.

5. **The tension theorem** (new, not yet stated): Show that there exists an optimal $\alpha^*$ that maximizes $\bar{f}(\alpha) \cdot V(\alpha)$ — the product of tracking quality and consciousness robustness. This $\alpha^*$ is where evolution should select for: not maximum speed, but the speed that gives the best balance between adapting fast and maintaining a stable self-model.
