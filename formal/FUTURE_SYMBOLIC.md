# Directions for Future Symbolic Work
## What to Prove Next, What Tools to Use, What's Hard

**Current state (rev. 2026-12-21 final pass):** all three Lean files compile with ZERO tactic admits (`lake build` green); Theorems A–E, the U-results, the M/P-layer claims and T5.x are kernel-checked; I/III remain paper-proof + sympy-verified (8/8 `theorems_I_III_verify.py`). What remains open is no longer "fill in the admits" — it is (a) a handful of small de-duplication/instantiation tasks around deliberate design axioms, (b) one modeling-level gap that gates Theorem I's applicability, and (c) genuinely novel mathematics. Tier 1 below has been rewritten accordingly; ground truth: `formal/AUDIT_LEDGER.md` §1.

---

## Tier 1: Small Formalization Tasks Around the Design Axioms
### (No admits remain — these remove scaffolding and make placeholder claims substantive.)

### 1.1 De-duplicate the A–E Restatement Axioms in `unit_hierarchy.lean`
**Current state:** The file re-states Theorems A–E as axioms (`lemma_crossover_shifted`, `lemma_Ncrit_antitone_in_v`, `lemma_phase_diagram_complete`, `lemma_quantum_hitting_time`, `lemma_rate_hierarchy`) "for self-containment" — but fitness_formal.lean now proves all five in restructured form with zero admits.
**What's needed:** Import them (or delete the restatements and cite fitness_formal directly). Pure bookkeeping; removes 5 axioms from the ledger's placeholder list.
**Effort:** Hours.

### 1.2 Make `gap` State-Dependent (Plasticity Layer Becomes Substantive)
**Current state:** In metabolic_plasticity.lean, `map_learning_reduces_gap` and `converged_lattice_is_optimal` hold definitionally (`exact le_rfl`) because `gap(state, intended, actual)` ignores its state argument; both carry audit NOTEs in-file (see PROOF_EXPLAINER.md §14 for the intended mathematics).
**What's needed:** Redefine gap as G(w) over lattice configurations (e.g., via a linear readout r(w) of the weights), then prove monotone decrease under the MAP learning rule for small enough η. The `hconvex` hypothesis in the current statement is already shaped to receive this content.
**Effort:** Days-to-a-week; standard gradient-descent estimates, and the pieces plausibly exist in Mathlib (inner-product bounds on `Fin d → ℝ`).

### 1.3 Instantiate T4.1 as `self_model_existence`
**Current state:** Theorem I is a design axiom fixed to schematic placeholders (η = 0.1, ξ = 0.5, zero Hessian matrix) so it type-checks without content.
**What's needed:** Now that `unique_stable_fixed_point` is kernel-checked, derive the concrete instance: for E with negative-definite Hessian bounded below by μ_max and η·μ_max < 2−ξ, there exists a unique stable fixed point; pair it with the dimension condition (`consciousness_emergence`) and the loop-run condition (α > 1) to discharge the axiom's three hypotheses.
**Effort:** Hours-to-days.

### 1.4 Derive `consciousness_as_basin` in Finite Dimensions
**Current state:** Design axiom over an opaque positive-real predicate (`basin_volume`).
**What's needed:** With J_Φ = I + ηH − ξI from `unique_stable_fixed_point`, the local basin volume scales as 1/|det J_Φ| (UNIT_HIERARCHY_PROOFS.md Theorem III); Mathlib has `Matrix.det` for finite dimensions. State and prove a concrete corollary: explicit ball radius + determinant formula under the spectral cap.
**Effort:** Days-to-weeks (the nonlinear global basin is Tier 2.2 below; this is the linear/local version).

---

## Tier 2: New Theorems Requiring Novel Mathematics
### (These go beyond what's currently in Mathlib.)

### 2.1 The Non-Quadratic Self-Map
**Problem:** Theorem I assumes E is quadratic. For general environments, E is not exactly quadratic — it's quadratic to leading order but has higher-order corrections.

**Base case now kernel-checked:** `unique_stable_fixed_point` proves the concave/quadratic case under an explicit spectral cap η·μ_max < 2−ξ; this item extends that result with remainder-term corrections rather than starting from scratch.

**What to prove:** If E = -1/2 z^T A z + b^T z + R(z) where |R(z)| <= C|z|^3 for |z| < epsilon, then:
- The fixed point still exists and is unique (by Banach fixed point theorem, since the map is a contraction for small enough eta)
- The fixed point is perturbed from the quadratic prediction by O(eta^2 * C / lambda^2)
- Stability is preserved for eta < (2-lambda)/(mu_max + 3*C*epsilon)

**Tools needed:** Banach fixed point theorem (in Mathlib as `MetricSpace.Complete.banachFixedPoint`), contraction mapping estimates.
**Effort:** 1-2 weeks. The analysis is standard but the formalization of the remainder term R(z) requires care.

### 2.2 The Basin Volume Formula
**Problem:** Theorem III gives the contraction rate ρ(η) but not the actual basin volume in the nonlinear system.

**What to prove:** For the self-map Phi with a hyperbolic fixed point z* (all |eigenvalues of J| < 1), the local basin of attraction contains an open ball of radius:
```r_min >= epsilon / (1 + L/(1-ρ(η)))```
where ρ(η) = max_i |(1−ξ) − ημ_i| is the contraction rate, L is the Lipschitz constant of Phi - J on a neighborhood of z*, and epsilon is the radius where the linear approximation holds.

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
- Does the fixed point z* exist in the Hilbert space l^2?
- Is it stable? (The spectral radius condition becomes: sup_i |(1-lambda) - eta*mu_i| < 1, which requires eta*sup(mu_i) < 2-lambda — the finite-dimensional version of exactly this bound is now kernel-checked as `unique_stable_fixed_point`. If mu_i is unbounded, no finite eta works!)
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
| 0 | Derive strict concavity of E for Gaussian linear-quadratic environments (modeling-level, cheap and high-value) | days | Closes UNIT_HIERARCHY_PROOFS.md's "remaining step" where Theorem I is applied |
| 1 | Tier 1 small tasks: de-duplicate A–E axioms, state-dependent `gap`, instantiate T4.1 as self_model_existence | ~1 week | Removes design-axiom scaffolding; makes the plasticity layer substantive |
| 2 | Simulation 4 (self-map dynamics) | 1 week | Validates Theorems I, III numerically |
| 3 | Tier 2.4 (Tension in full generality) | 1 week | Makes the prediction robust to model details |
| 4 | Tier 2.1 (Non-quadratic self-map) | 2 weeks | Removes the quadratic assumption |
| 5 | Simulation 2 (quantum walk) | 2 weeks | Validates Theorem B numerically |
| 6 | Tier 3.3 (Infinite dimensions) | 1-3 months | Proves regularization is necessary |
| 7 | Tier 4.1 (RG beta functions) | 2-4 weeks | Connects to physics formalism |
| 8 | Tier 3.1 (Rigorous hitting times) | 2-6 months | Publication-grade quantum result |

**The critical path to a complete, publishable formalization:**
Tier 0 + Tier 1 (~1-2 wks) -> Simulation 4 (1 wk) -> Tier 2.4 (1 wk) -> Tier 2.1 (2 wks) -> Tier 3.3 (1-3 mo).

Total: ~3 months for a complete, rigorous, machine-checked formalization of the core results.
The Tier 3 and 4 items are research projects that can proceed in parallel.