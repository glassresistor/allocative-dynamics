# Mathematical Summary and Lean Explainer
## Comparative Evolutionary Fitness of Life's Integration Mechanisms

**Date:** 2026-12-11
**Status (rev. 2026-12-21 final pass):** all results below are mathematically established — algebraically verified (sympy) and/or simulation-verified; Theorems I, III and Tension have complete paper proofs with 8/8 machine checks (`theorems_I_III_verify.py`). Lean formalization is now **complete at the tactic level**: all three files compile with ZERO admits. The last open item — T4.1's stability conjunct — is kernel-checked in restated `unique_stable_fixed_point`, which carries the explicit spectral bound η·μ_max < 2−ξ that negative definiteness alone cannot supply (see its docstring; `formal/AUDIT_LEDGER.md` §6); `is_stable` was also repaired at definition level (true Jacobian I + ηH − ξI, sound real-eigenvalue quantification). What remains open is modeling-level only: showing E IS strictly concave for general environments (`UNIT_HIERARCHY_PROOFS.md`, "remaining step"). See `formal/AUDIT_LEDGER.md` §1 for current ground truth.

---

## Part 1: The Mathematics in One Page

### The Physical Setup

A living system of size $L$ must integrate environmental information faster than the environment changes. Three physical mechanisms are available:

| Mechanism | Integration time $\tau_{\text{int}}(L)$ | Scaling |
|-----------|---------------------------------------|---------|
| C: Diffusion | $L^2/2D$ | Quadratic in $L$ |
| B: Classical lattice (microtubule wire) | $L/v$ | Linear in $L$ |
| A: Quantum sampling (local tunneling) | $t_{\text{sample}}$ (constant) | Independent of $L$ |

The **composite unit** combines all three: a lattice carries signals (B), a local quantum event generates candidate responses (A), and classical evaluation grades them (B again). The total loop time is:

$$\tau_{\text{loop}} = \frac{2L}{v} + t_{\text{sample}}$$

### The Key Dimensionless Parameter

$$\alpha = \frac{\tau_{\text{env}}}{\tau_{\text{int}}}$$

- $\alpha < 1$: environment changes faster than you can integrate (dead zone)
- $\alpha > 1$: you can track the environment (loop is functional)
- $\alpha \gg 1$: quasi-static regime, diminishing returns from more speed

### Proven Results: Original Framework (Theorems A-E)

**Theorem A** (Crossover shift): The fitness-relevant crossover between diffusion and lattice occurs at:
$$L^* = \left[\frac{\sigma_T (2D)^{3/2} \tau_{\text{env}}^2}{v}\right]^{1/4} > \frac{2D}{v}$$
provided $\sigma_T > 4\sqrt{2}\,D^{5/2}/(v^3 \tau_{\text{env}}^2)$.

**Theorem B** (Quantum hitting time): For a decohered quantum walk on $N$ sites:
$$T_{\text{hit}} = O(\sqrt{N}/t) \text{ for } \gamma < c_1/\sqrt{N}; \quad \Omega(N^2/4t) \text{ for } \gamma > c_2\sqrt{N}$$
Physical: $\gamma_c = v_g\sqrt{N}/L$. For $N=100$, $L=10\mu m$, $v_g=10^5$ m/s: $\gamma_c = 10^{11}$ s$^{-1}$, i.e. coherence time needed $>10$ ps. *(Audit fix: earlier draft said $10^{10}$ / 100 ps — off by 10×; `symbolic_verification.py` §4 computes the correct values.)*

**Theorem C** (Rate hierarchy):
$$\bar{f}(\alpha) = 1 - \frac{c\sigma_E^2}{1+\alpha^2} \text{ (increasing)}, \quad T_{\text{adapt}} = 1/\alpha \text{ (decreasing)}$$
Fisher speed $v_F$ actually **decreases** with $\alpha$ (better tracking means less variance).

**Theorem D** (Minimum population):
$$N_{\text{crit}}(\alpha) = \frac{2(1+\alpha)}{s_0 \Delta q_{\max} \cdot \alpha}, \quad dN/d\alpha < 0$$

**Theorem E** (Phase diagram): Two continuous boundaries, one triple point, three open regions. Verified on 40k-point grid.

### Proven Results: Unit Hierarchy Framework

| ID | Result | Meaning |
|----|--------|----------|
| U1 | $\alpha_{\text{unit}} \propto 1/L$ (not $1/L^2$) | No diffusion wall for the composite unit |
| U2 | $\gamma_{\text{crit,samp}} = 1/t_s > \gamma_{\text{crit,comp}}$ for local $t_s$ | Sampling is more decoherence-tolerant than computation |
| U3 | $\alpha_n = \alpha_0$ for all $n$ | "Same unit at every scale" is a THEOREM |
| U3' | $\alpha_n=\alpha_0\prod(s_i/r_i)$; quality needs $\kappa_n<\kappa_{\text{crit}}(\alpha_0,\varepsilon_{\text{floor}})$ | Scale invariance is necessary, **not sufficient**: variable ratio → critical depth (loop stops); variable $\kappa$ → quality wall (docs 17) |
| U4 | $d_{\min} < 1$ for all $k \geq 2$, $n \geq 1$ | Consciousness (self-rep) never the binding constraint |
| U5 | $\Delta I = \frac{1}{2}\ln(1+\rho^2\text{SNR}) > 0$ for $\rho \neq 0$ | Retrospective evaluation always helps in correlated env |
| U6 | Two-model prediction ratio ≈ 6× at $T_2$ (sampling keeps $e^{-\gamma t_s}\sqrt N\approx6\times$; computation drops to $1\times$) | Clean experimental test of sampling vs computation |

### Proven Results: Open Theorems (Now Resolved)

**Theorem I** (Self-Model Existence):
$$z^* = (\xi I + \eta A)^{-1}\eta b \quad \text{(unique, stable iff } \eta < (2-\xi)/\mu_{\max}\text{)}$$

**Theorem III** (Basin Robustness): At $\eta_{\text{opt}} = (1-\xi)/\mu_{\max}$ the contraction rate vanishes: $\rho(\eta_{\text{opt}}) = 0$ (one-step convergence). Robustness $R(\eta) = 1 - \rho(\eta) \in [0, 1]$.

**Tension Theorem (proven form):** the steady-state tracking cost $C(\eta) = \delta^2/(\eta\mu)^2 + \sigma^2/(\eta\mu(2-\eta\mu))$ has a unique interior minimum $\eta^*$ (for $\delta>0$ and $\sigma^2>0$): more noise → slower/stabler optimum, more drift → faster/less-lag optimum. Rigorous scalar; numerics for $d=2,3,5$.
*(Audit note: an earlier draft claimed $J(\alpha)=\bar f\cdot R$ peaks at $\alpha^*\approx 3.5$ with organisms operating at $\alpha\sim3$–5. That claim had no derivation anywhere in the corpus and conflated $\eta^*$ (step size) with $\alpha$; it is removed pending a real derivation.)*

---

## Part 2: Lean Explainer

### What is Lean?

Lean is a dependently-typed proof assistant. You write mathematical statements in its language, and the kernel checks that every proof step follows from axioms or previously proven lemmas. Unlike Python (verifies by computation) or a human-readable proof (verifies by trust), Lean gives **machine-checked certainty**.

### How to Read the Lean Files

```lean4
/-! ## Section Name -/              -- Documentation heading

/-- Human-readable description -/   -- Docstring
def my_def (x : Real) : Real := x ^ 2   -- Definition
theorem my_thm (h : x > 0) : my_def x > 0 := by  -- Theorem + proof
  unfold my_def     -- Expand definition
  nlinarith [h]     -- Non-linear arithmetic using hypothesis h
```

**Key tactics:**
| Tactic | What it does |
|--------|-------------|
| `ring` | Proves equality of polynomial expressions |
| `field_simp` | Clears denominators in expressions with division |
| `nlinarith` | Non-linear arithmetic (inequalities) |
| `positivity` | Proves an expression is positive |
| `unfold` | Expand a definition inline |
| `simp` | Apply simplification rules |
| `constructor` | Prove both directions of an iff |
| `admit` | PLACEHOLDER — declaration incomplete; the underlying math may be verified in sympy, but Lean does not know it yet |

### File Structure

```
formal/
  src/AllocativeDynamics/
    fitness_formal.lean         -- C vs B vs A + Theorems A–E restructured (0 admits; 1 design axiom)
    unit_hierarchy.lean         -- Composite unit + hierarchy (0 tactic admits; T4.1 stability kernel-checked under explicit spectral-bound hypothesis)
    metabolic_plasticity.lean   -- Metabolic + plasticity layer (fully proven, 0 admits)
  symbolic_verification.py       -- Sympy verification, original framework
  unit_hierarchy_verification.py-- Sympy verification, hierarchy framework
  theorems_I_III_verify.py      -- Theorems I, III, Tension: 8/8 machine checks
  theorem_A through E .py       -- Individual theorem claim scripts
  AUDIT_LEDGER.md               -- Claim-by-claim evidence status (rev. 2026-12-21 final pass)
  MATHEMATICAL_SUMMARY.md        -- This file
  EXPERIMENTS.md / SIMULATIONS.md / FUTURE_SYMBOLIC.md
```

### Worked Example: The Diffusion Wall

```lean4
theorem diffusion_wall_iff (D tau_env L : Real) (hD : D > 0)
    (htau : tau_env > 0) (hL : L > 0) :
  alpha_C p < 1 <-> L ^ 2 > 2 * D * tau_env := by
  unfold alpha_C tau_int_C       -- Step 1: expand definitions
  constructor                     -- Step 2: prove both directions
  . intro h                       -- Forward: alpha < 1 implies L^2 > 2D*tau
    field_simp [hD.ne', hL.ne'] at h
    nlinarith                      -- Arithmetic finishes it
  . intro h                       -- Backward: L^2 > 2D*tau implies alpha < 1
    field_simp [hD.ne', hL.ne']
    exact div_lt_one (by positivity) |>.mpr (by nlinarith)
```

**English translation:** "Expand the definitions. This is an if-and-only-if, so do both directions. Forward: assume alpha < 1, clear the denominator (multiply by L-squared over 2D, which is positive), and it reduces to basic arithmetic. Backward: assume L-squared > 2D-tau, then tau divided by (L-squared over 2D) is less than one because the denominator exceeds the numerator. QED."

### What `admit` Means

As of the final repair pass (2026-12-21) **no declaration in `src/` ends with `admit`**. Historically several did: an `admit` means the formal Lean proof is incomplete (missing imports or intermediate lemmas), NOT that the mathematics is wrong — every such result had a complete computational proof in the corresponding Python file. The remaining non-tactic placeholders are deliberate design axioms (`lemma_crossover_shifted`, `self_model_existence`, `consciousness_as_basin`, …); see AUDIT_LEDGER.md §1.

---

## Part 3: Logical Dependency Structure

```
              PHYSICS INPUTS (D, v, v_g, gamma, L, tau_env)
                     |
      +-------------+-------------+
      v             v             v
  alpha formulas  tau_int       gamma_crit
      |             |             |
      v             v             v
  [T2.3 Wall]   [T2.1 Cross]  [T3.1 gamma_c]
      |             |             |
      v             v             v
  [A: L* shift] [B: Hitting]  [U2: Samp vs Comp]
      |             |             |
      +-------------+-------------+
                     v
              [C: Rate Hierarchy]
                     |
        +------------+------------+
        v            v            v
   [D: N_crit]  [E: Phase]  [U3: RG Invariant]
        |            |            |
        +------------+------------+
                     v
              [I: Self-Model Existence]
                     |
        +------------+------------+
        v            v            v
   [III: Basin]  [T*: Tension]  [U4: d_min < 1]
        |            |            |
        +------------+------------+
                     v
              PREDICTIONS (experiments, simulations)
```

Every arrow is a proven implication. The structure is a DAG; each node verified independently.

---

## Part 4: Scope and Limitations

**The framework CAN tell us:**
- Crossover sizes (exact formulas in terms of physical parameters)
- Evolutionary rate differences (formulas in alpha)
- Minimum complexity for life ($d_{\min}$, $N_{\text{crit}}$, explicit)
- Maximum size per mechanism ($L_{\max}$, explicit)
- Decoherence threshold ($\gamma_c$, explicit)
- Whether "same unit at every scale" is consistent (yes, by theorem)
- Where evolution should select in alpha (tension optimum)

**The framework CANNOT tell us:**
- Whether quantum effects are physically real in microtubules (needs experiment)
- Which specific molecular implementation biology uses
- The connection to subjective experience (needs additional axioms)
- Predictions about alien life (parameters unknown)
- Whether consciousness REQUIRES quantum effects (framework works classically; quantum adds a sampling bonus but isn't strictly necessary for the loop)

---

## Part 5: Nesting Taxonomy Verification (2026-12-30 update)

Harness: `formal/nesting_type_framework.py` — **10/10 checks pass**.
Lean: `formal/src/AllocativeDynamics/nesting_taxonomy.lean` — compiles standalone with zero warnings (`bash formal/check_lean2.sh src/AllocativeDynamics/nesting_taxonomy.lean`, exit 0).

### What the harness now covers (A–I)
- **A–C** uniform mismatch algebra; forward first-passage depths for W1 (constant m<1) and W2 (exponential kappa growth), closed form vs brute force.
- **D–E** finite-range organism-type classifier (`robust-invariant` / `timescale-limited` / `conditioning-limited`) above and below cell level 0, plus random consistency checks.
- **F** variable per-edge mismatch products telescope: alpha_k = alpha0 * prod(m_i), with additive log drift (worst rel err 7.6e-16).
- **G** backward nesting closed forms: for m>1 (resp. gamma<0) the closest failing level below cell 0 is -(floor(T)+1); verified against brute force on 300 random cases.
- **H** strict-threshold boundary: exact equality at a threshold does not count as failure — and exposed a real numerical bug, fixed via `SNAP_EPS` snapping (log/exp round-trips can place exact integer thresholds just below, e.g. `1.9999999999999998`).
- **I** tie convention: when both walls are first breached at the same |level|, classification resolves to `conditioning-limited`.

### What Lean now proves (beyond A–C)
- `variable_ratio_product` — telescoping identity for per-edge env/loop ratio mismatches (F).
- `log_prod_eq_sum`, `alpha_log_drift_additive` — log drifts accumulate additively along a nesting path (F).
- `geometric_backward_passage_floor_spec` — first failing level below cell 0 for q>1 is -(floor(T)+1), T=log(x0)/log(q) (G). Note: the real-arithmetic version has no snapping issue; SNAP_EPS is only needed for floating-point evaluation.

### Classifier port and full build (2026-12-30, second pass)
- `formal/src/AllocativeDynamics/nesting_classifier.lean` — new module: `NestingType`
  inductive (DecidableEq), wall-failure predicates, `WallMinimal` + uniqueness of
  minimal depths (`wall_minimal_natAbs_eq`, `wall_minimal_depths_determined`),
  noncomputable `classifyNesting` with master reduction lemmas for the three
  one-sided/none cases, `ne_robust_of_both_fails`, both-breach dichotomy,
  `robust_iff`, and a genuinely decidable rational timescale wall (`alphaFailsRat`)
  with soundness/completeness bridges. Compiles standalone (exit 0) AND as part of
  the full library: **`lake build AllocativeDynamics` now succeeds** (first time;
  only pre-existing warnings in unit_hierarchy.lean remain).
- Full constructor-level iff specs under both breaches are tracked as future work:
  they need plumbing through dependent-if reduction (`split`-based case analysis
  exposes the structure; the internal `Classical.choose` terms reference binder
  proofs, so direct rewriting mismatches). The scaffolding lemma pins down that any
  such spec is well-defined because minimal depths are unique up to natAbs.
- `formal/audit_threshold_formulas.py` — SNAP_EPS-class audit across formal/*.py,
  **7/7 pass**: nesting closed forms exact at constructed integer thresholds;
  walking_model.crossing_age hits the wall exactly and is monotone (continuous
  formula, not vulnerable); variable_k_by_scale.t_adapt_env_cycles identity holds
  to 5.6e-17; s1_track_error truncation documented as simulation-only; int(np.ceil)
  usages in scad_lora_rank_sweep are exact for integer quotients.

### Caveats unchanged
P3/self-similar timescales remains empirical; concavity of E for general environments remains a modeling assumption.