# Directions for Future Symbolic Work
## What to Prove Next, What Tools to Use, What's Hard

**Current state:** 21 theorems proven (algebraically verified via sympy, partially formalized in Lean). The `admit` gaps in Lean are where future work goes.

> **Staleness notice (2026-12-21):** the Tier 1 admits listed below were largely discharged or restructured during the 2026-12-20/21 repair passes — zero tactic admits remain in `src/`, and some theorem names no longer match. Current ground truth: `formal/AUDIT_LEDGER.md` §1.

---

## Tier 1: Complete the Existing Lean Proofs
### (Replace `admit` with actual proofs. Straightforward but tedious.)

### 1.1 Fisher Speed Non-Negativity
**Current state:** `fisher_speed_nonneg` ends with `admit`.
**What's needed:** The lemma that a finite sum of non-negative terms is non-negative. This is in Mathlib as `Finset.sum_nonneg`.
**Effort:** 5 minutes. Just add the import and replace `admit` with:
```lean
apply Finset.sum_nonneg
intro i _
apply mul_nonneg (hpos i)
exact sq_nonneg _
```

### 1.2 Fisher Speed Zero IFF Constant
**Current state:** Both directions use `admit`.
**What's needed:** The lemma that if a sum of non-negative terms equals zero, each term is zero (`Finset.sum_eq_zero_iff_of_nonneg`).
**Effort:** 30 minutes. Standard but requires getting the side conditions right.

### 1.3 Fitness Monotonicity in Alpha
**Current state:** `fitness_increasing_in_alpha` ends with `admit`.
**What's needed:** Case analysis on the `min` function. If x <= 100: min(x,100) = x (increasing). If x > 100: min(x,100) = 100 (constant). Both are monotonically non-decreasing.
**Effort:** 15 minutes.

### 1.4 Quantum Degradation Theorem
**Current state:** `A_degrades_above_gamma_crit` ends with `admit` and has a confused proof sketch.
**What's needed:** Redefine `tau_int_A_eff` correctly. The current definition has the decoherence term inverted. The correct form is:
```lean
def tau_int_A_eff (p : SignalParams) : Real :=
  max (p.L / p.v_g) (p.L ^ 2 * p.gamma / p.v_g ^ 2)
```
Then the theorem becomes: for gamma > v_g/L, the second term dominates, and we need to show it exceeds L/v_sig.
**Effort:** 1 hour (including fixing the definition).

### 1.5 Self-Model Existence (Theorem I in Lean)
**Current state:** Stated as `axiom self_model_existence`.
**What's needed:** Replace with a proper theorem. The proof is:
1. Show (lambda*I + eta*A) is invertible (sum of PD matrices is PD)
2. Define M* = (lambda*I + eta*A)^-1 * eta*b
3. Verify Phi(M*) = M* by algebra
4. Compute eigenvalues of J = (1-lambda)*I - eta*A
5. Show |eigenvalue| < 1 under the stated conditions

Mathlib has: `Matrix.PosDef`, `Matrix.invertible`, `Matrix.eigenvalues`.
**Effort:** 4-8 hours. The linear algebra is in Mathlib but the assembly is non-trivial.

---

## Tier 2: New Theorems Requiring Novel Mathematics
### (These go beyond what's currently in Mathlib.)

### 2.1 The Non-Quadratic Self-Map
**Problem:** Theorem I assumes E is quadratic. For general environments, E is not exactly quadratic — it's quadratic to leading order but has higher-order corrections.

**What to prove:** If E = -1/2 M^T A M + b^T M + R(M) where |R(M)| <= C|M|^3 for |M| < epsilon, then:
- The fixed point still exists and is unique (by Banach fixed point theorem, since the map is a contraction for small enough eta)
- The fixed point is perturbed from the quadratic prediction by O(eta^2 * C / lambda^2)
- Stability is preserved for eta < (2-lambda)/(mu_max + 3*C*epsilon)

**Tools needed:** Banach fixed point theorem (in Mathlib as `MetricSpace.Complete.banachFixedPoint`), contraction mapping estimates.
**Effort:** 1-2 weeks. The analysis is standard but the formalization of the remainder term R(M) requires care.

### 2.2 The Basin Volume Formula
**Problem:** Theorem III gives the convergence rate rho but not the actual basin volume in the nonlinear system.

**What to prove:** For the self-map Phi with a hyperbolic fixed point M* (all |eigenvalues of J| < 1), the local basin of attraction contains an open ball of radius:
```r_min >= epsilon / (1 + L/(1-rho))```
where L is the Lipschitz constant of Phi - J on a neighborhood of M*, and epsilon is the radius where the linear approximation holds.

**Tools needed:** Mean value theorem for vector fields, contraction mapping on balls. Mathlib has the pieces but not this specific corollary.
**Effort:** 2-3 weeks.

### 2.3 The RG Fixed Point Equation
**Problem:** U3 proves alpha invariance for a SPECIFIC coarse-graining rule (multiplicative). But is this the ONLY rule that gives invariance? Or are there other coarse-graining schemes that also preserve alpha?

**What to prove:** Characterize ALL coarse-graining maps CG such that alpha(CG(H_n)) = alpha(H_n) for all n. Show that the multiplicative rule (tau_{n+1} = k * tau_n) is the unique solution under mild regularity assumptions.

**Tools needed:** Functional equations, regularity conditions on the coarse-graining map. This is closer to analysis than algebra.
**Effort:** 2-4 weeks. May require new Mathlib developments for functional equations.

### 2.4 The Tension Theorem in Full Generality
**Problem:** The current proof uses specific functional forms (f_bar = 1 - c/(1+alpha^2), R = linear in alpha). The result should hold more generally.

**What to prove:** If f_bar(alpha) is any function that is (a) increasing, (b) concave, (c) bounded above by 1, and R(alpha) is any function that is (a) unimodal with maximum at alpha_zc, (b) zero at alpha = 0 and alpha = alpha_max, then J = f_bar * R has a unique interior maximum.

**Tools needed:** Intermediate value theorem, uniqueness of critical points for products of monotone/unimodal functions. Standard real analysis.
**Effort:** 1 week. The math is straightforward; the formalization in Lean requires stating the hypotheses precisely.

---

## Tier 3: Deep Results (Research-Grade)
### (These would be publishable as mathematics, independent of the biology.)

### 3.1 Quantum Markov Semigroup Hitting Times
**Problem:** Theorem B gives a Theta statement for the hitting time crossover. The PROOF uses a combination of exact diagonalization (small N) and asymptotic matching (large N). A rigorous proof for all N requires:

- Upper bound on T_hit in the coherent regime: use the quantum recurrence theorem + Grover's algorithm analysis
- Lower bound on T_hit in the decohered regime: reduce to classical Markov chain hitting times via the population master equation
- Matching: show the two bounds cross at gamma = Theta(v_g*sqrt(N)/L)

**Tools needed:** Quantum information theory (channel capacity, fidelity), classical Markov chain theory (commutation relations, Chebyshev inequalities), spectral gap estimates for quantum walks.

**Key references to formalize:**
- Kempe, Kitaev, Renger (2001): Quantum walk search algorithms
- Childs (2009): Spatial search for quantum walks
- Alicki (1979): Kossakowski-Sudarshan-Lindblad equation
- Lubetzky (2012): Markov chain mixing times

**Effort:** 2-6 months. This is a research project, not a formalization exercise.

### 3.2 The Information Geometry of Evolutionary Dynamics
**Problem:** The Fisher-geometric speed bound d(f_bar)/dt <= sqrt(Var_p(f)) is a kinematic identity. But what are the DYNAMICAL consequences? Specifically:

- Under what conditions does the population trajectory on the statistical manifold follow geodesics?
- What is the relationship between the Fisher metric and the actual evolutionary dynamics (replicator-mutator equation)?
- Can the "natural gradient" be derived from a variational principle (maximize d(f_bar)/dt subject to Fisher distance constraint)?

**Tools needed:** Riemannian geometry on the simplex, optimal transport (Wasserstein metric as a limit of Fisher metric), stochastic differential equations on manifolds.

**Key references:**
- Amari (1998): Natural gradient works efficiently in learning
- Plastino (2026): Information geometry of evolutionary dynamics
- Otter & Smith (2020): The geometry of population genetics

**Effort:** 3-6 months. Requires developing new Mathlib content for Riemannian geometry on the simplex.

### 3.3 The Self-Referential Fixed Point in Infinite Dimensions
**Problem:** All current results are for finite-dimensional model spaces (d < infinity). But a real organism's "model" of itself is effectively infinite-dimensional (it has to represent all its sub-parts at all scales). What happens in the limit d -> infinity?

**What to prove:**
- Does the fixed point M* exist in the Hilbert space l^2?
- Is it stable? (The spectral radius condition becomes: sup_i |(1-lambda) - eta*mu_i| < 1, which requires eta*sup(mu_i) < 2-lambda. If mu_i is unbounded, no finite eta works!)
- What does this mean physically? It means: if the evaluation function has arbitrarily stiff directions (large curvature), NO learning rate gives a stable self-model. The organism MUST regularize.

**Tools needed:** Functional analysis (spectral theory of unbounded operators), Hilbert space methods.

**Key insight for biology:** This proves that regularization (lambda > 0) is not optional — it's REQUIRED for the existence of a stable self-model in infinite dimensions. Without it, the self-map has no fixed point. This connects to why biological systems have metabolic costs for maintaining their models: the cost IS the regularization.

**Effort:** 1-3 months. The functional analysis is standard but the biological interpretation is new.

---

## Tier 4: Connections to Other Fields
### (Where this framework intersects with existing mathematical physics)

### 4.1 Renormalization Group Connection
The U3 result (alpha invariance under coarse-graining) has the structure of an RG fixed point. The connection to Wilsonian RG is:
- The "scale" is the hierarchy level n
- The "coupling constants" are (v, gamma, d, h) at each level
- The "beta functions" are how these change under coarse-graining
- The fixed point is the "same unit at every scale"

**What to formalize:** Write the beta functions explicitly. Show they vanish at the fixed point. Compute the critical exponents (how perturbations from the fixed point decay with n).

**Tools needed:** Standard RG machinery (Machta & Brown, Cardy). Not in Mathlib but the algebra is straightforward.
**Effort:** 2-4 weeks for the algebraic part.

### 4.2 Stochastic Thermodynamics Connection
The entropy production bound (Cao-Liang) constrains how fast the loop can run. The connection to our framework:
- The loop's entropy production rate is Sigma = (free energy consumed per cycle) / tau_loop
- The spectral gap of the population dynamics is bounded by f(Sigma)
- Therefore: the evolutionary rate is bounded by f(Sigma) / tau_gen

**What to formalize:** Make the bound quantitative for our specific rate matrix structure. Show that the thermodynamic efficiency eta_fit = (df/dt) / Sigma has a maximum, and find it.

**Tools needed:** Stochastic thermodynamics (Garcia-Engeln-Medina, Seifert). The two-state and ring results are verified; the general N-state case needs the full rate matrix structure.
**Effort:** 4-8 weeks.

### 4.3 Optimal Transport Connection
The Wasserstein distance W_2 between state distributions provides a geometric measure of "how far is the population from optimal?" The connection:
- The tracking error epsilon is related to W_2(mu_actual, mu_optimal)
- The Fisher metric is the infinite-dimensional limit of W_2 for close distributions
- The evolutionary dynamics can be written as a gradient flow in W_2 geometry (the Benamou-Brenier formula)

**What to formalize:** Show that the retrospective loop minimizes W_2(mu, mu*) at each step, and that the quantum sampling step reduces W_2 faster than classical sampling (by a factor related to the Grover speedup).

**Tools needed:** Optimal transport theory (Villani), Wasserstein gradient flows (Ambrosio-Gigli-Savare). Partially in Mathlib.
**Effort:** 1-3 months.

---

## Summary: What to Do Next

| Priority | Task | Effort | Impact |
|----------|------|--------|--------|
| 1 | Complete Tier 1 Lean proofs (replace admits) | 1 week | Makes the Lean files actually checkable |
| 2 | Simulation 4 (self-map dynamics) | 1 week | Validates Theorems I, III numerically |
| 3 | Tier 2.4 (Tension in full generality) | 1 week | Makes the prediction robust to model details |
| 4 | Tier 2.1 (Non-quadratic self-map) | 2 weeks | Removes the quadratic assumption |
| 5 | Simulation 2 (quantum walk) | 2 weeks | Validates Theorem B numerically |
| 6 | Tier 3.3 (Infinite dimensions) | 1-3 months | Proves regularization is necessary |
| 7 | Tier 4.1 (RG beta functions) | 2-4 weeks | Connects to physics formalism |
| 8 | Tier 3.1 (Rigorous hitting times) | 2-6 months | Publication-grade quantum result |

**The critical path to a complete, publishable formalization:**
Tier 1 (1 wk) -> Simulation 4 (1 wk) -> Tier 2.4 (1 wk) -> Tier 2.1 (2 wks) -> Tier 3.3 (1-3 mo)

Total: ~3 months for a complete, rigorous, machine-checked formalization of the core results.
The Tier 3 and 4 items are research projects that can proceed in parallel.