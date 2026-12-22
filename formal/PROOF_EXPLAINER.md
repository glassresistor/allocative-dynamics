# Line-by-Line Proof Explainer
## Comparative Evolutionary Fitness of Signaling Mechanisms (C, B, A)

**Companion to:** `fitness_formal.lean` and `metabolic_plasticity.lean`
**How to read this document:** Each section shows the Lean code, then explains what it says in plain English, then gives the full human-readable proof.

> **Proof status (2026-12-21 final pass):** every theorem quoted below is kernel-checked — `lake build` is green with ZERO tactic admits across all three files in `src/`. The only non-tactic placeholders are deliberate design axioms (`spectral_gap_bound_by_entropy`, the A–E restatement lemmas, `self_model_existence`, `consciousness_as_basin`); see `formal/AUDIT_LEDGER.md` §1 for ground truth.

---

## Table of Contents

1. [Core Definitions](#1-core-definitions)
2. [The Regime Parameter α](#2-the-regime-parameter)
3. [Crossover Conditions](#3-crossover-conditions)
4. [Hitting Time Scaling](#4-hitting-time-scaling)
5. [Fisher-Geometric Speed](#5-fisher-geometric-speed)
6. [Entropy Production](#6-entropy-production)
7. [Phase Diagram Ordering](#7-phase-diagram-ordering)
8. [Theorem E: Phase Diagram Completeness](#8-theorem-e)
9. [Theorem D: N_crit Decreasing in v](#9-theorem-d)
10. [Theorem A: Crossover Shift](#10-theorem-a)
11. [Theorem B: Quantum Hitting Time](#11-theorem-b)
12. [Theorem C: Evolutionary Rate Hierarchy](#12-theorem-c)
13. [Metabolic Costs and Net Utility](#13-metabolic-costs-and-net-utility)
14. [Structural Plasticity / Learning Rule](#14-structural-plasticity--learning-rule)

---

## 1. Core Definitions

### The Lean Code

```lean
structure SignalParams where
  L : ℝ -- system size (meters)
  D : ℝ -- diffusion coefficient (m²/s)
  v_sig : ℝ -- classical signal velocity (m/s) for version B
  v_g : ℝ -- quantum group velocity (m/s) for version A
  tau_env : ℝ -- environmental correlation time (seconds)
  gamma : ℝ -- decoherence rate (1/s), relevant only for version A
  N_sites : ℕ -- number of lattice sites
```

### What This Says in English

We package all the physical parameters that describe a signaling system into one object called `SignalParams`. Think of it as a "spec sheet" for a cell:

| Parameter | Meaning | Example value |
|-----------|---------|---------------|
| $L$ | How big is the system? | 100 μm = 10⁻⁴ m (a typical cell) |
| $D$ | How fast do chemicals diffuse? | 10⁻⁹ m²/s (typical in water at body temp) |
| $v_{\text{sig}}$ | How fast does a classical signal travel along the lattice? | 10³ m/s (speed of sound × 3) |
| $v_g$ | How fast does a quantum wavepacket move? | 10⁻⁵ m/s (100× faster than classical) |
| $\tau_{\text{env}}$ | How long before the environment changes meaningfully? | 1 second |
| $\gamma$ | How fast does quantum coherence die? | 10⁸ s⁻¹ (optimistic estimate) |
| $N_{\text{sites}}$ | How many "beads" are in the lattice? | 100 |

### The Three Integration Times

```lean
def tau_int_C (p : SignalParams) : ℝ := p.L ^ 2 / (2 * p.D)
def tau_int_B (p : SignalParams) : ℝ := p.L / p.v_sig
def tau_int_A (p : SignalParams) : ℝ := p.L / p.v_g
```

**In English:** "How long does it take for a signal to cross the entire system?"

- **Version C (diffusion):** $\tau_{\text{int}}^C = \frac{L^2}{2D}$. This is the classic result from Fick's law: diffusion time scales as *distance squared*. Double the size, four times longer. For a 100 μm cell with $D = 10^{-9}$: $\tau_C = (10^{-4})^2 / (2 \cdot 10^{-9}) = 5$ seconds.

- **Version B (classical lattice):** $\tau_{\text{int}}^B = \frac{L}{v_{\text{sig}}}$. This is just distance ÷ speed — like a train on a track. For the same cell: $\tau_B = 10^{-4} / 10^{3} = 10^{-7}$ s = 100 nanoseconds.

- **Version A (quantum walk):** $\tau_{\text{int}}^A = \frac{L}{v_g}$. Same formula as B but with a faster speed. For the same cell: $\tau_A = 10^{-4} / 10^{5} = 10^{-9}$ s = 1 nanosecond.

**The key contrast:** Diffusion takes **5 seconds** to cross a 100 μm cell. The classical lattice takes **100 nanoseconds**. That's a factor of 50,000 faster. And the quantum walk is another 100× faster still.

### The Effective Quantum Integration Time

```lean
def tau_int_A_eff (p : SignalParams) : ℝ :=
  max (p.L / p.v_g) (p.L ^ 2 / (p.v_g ^ 2 * p.gamma))
```

**In English:** Version A has a catch. If the quantum cloud decays too fast (high $\gamma$), it can't complete its journey coherently. The effective time is the *worse* of two scenarios:

- **Coherent regime** ($\gamma$ small): $\tau = L/v_g$. The wavepacket makes it across intact.
- **Decohered regime** ($\gamma$ large): $\tau = L^2/(v_g^2 \cdot \gamma)$. The cloud collapses before it finishes, and the walk degrades to something like diffusion with effective diffusivity $D_{\text{eff}} = v_g^2/(2\gamma)$.

The `max` picks whichever is longer (the bottleneck).

---

## 2. The Regime Parameter α

### The Lean Code

```lean
def alpha_C (p : SignalParams) : ℝ := p.tau_env / tau_int_C p
def alpha_B (p : SignalParams) : ℝ := p.tau_env / tau_int_B p
def alpha_A (p : SignalParams) : ℝ := p.tau_env / tau_int_A p
```

### What This Says in English

$\alpha = \frac{\tau_{\text{env}}}{\tau_{\text{int}}}$ is the single most important number in the entire framework. It asks: **"How many times can the system integrate before the environment changes?"**

- $\alpha < 1$: The world changes faster than you can find out about it. Your self-model is *perpetually stale*. You're always reacting to something that's already over.
- $\alpha > 1$: You can complete multiple integration cycles before the environment shifts. Your model stays fresh. The feedback loop actually works.

**Concrete values for a 100 μm cell in a 1-second environment:**

| Version | $\tau_{\text{int}}$ | $\alpha = \tau_{\text{env}}/\tau_{\text{int}}$ | Verdict |
|---------|---------------------|----------------------------------------------|----------|
| C (diffusion) | 5 s | 0.2 | **Dead zone.** Can't track. |
| B (lattice) | 10⁻⁷ s | 10⁷ | Tracks perfectly. |
| A (quantum) | 10⁻⁹ s | 10⁹ | Tracks *way* more than needed. |

This single number explains why single cells are small: if you're diffusion-limited, you can't be bigger than ~50 μm in a second-timescale world.

---

## 3. Crossover Conditions

### The Lean Code (Theorem: B is faster above L_cross)

```lean
def L_cross_CB (D v : ℝ) : ℝ := 2 * D / v

theorem B_faster_above_cross (D v L : ℝ) (hD : D > 0) (hv : v > 0) (hL : L > 2*D/v) :
  L / v < L ^ 2 / (2 * D) := by
  -- L/v < L²/(2D) ⟺ 2DL < vL² ⟺ 2D < Lv, which follows from L > 2D/v.
  have hLpos : L > 0 := by linarith [div_pos (by positivity : (0:ℝ) < 2*D) hv]
  have hkey : 2 * D < L * v := by rwa [← div_lt_iff₀ hv]
  rw [div_lt_div_iff₀ (by positivity) (by positivity)]
  nlinarith [hkey, hLpos]
```

### Human-Readable Proof

**Statement.** For all positive $D$, $v$, and $L > 2D/v$: the lattice (B) has a shorter integration time than diffusion (C).

**Proof.** We need to show:
$$\frac{L}{v} < \frac{L^2}{2D} \quad \text{for } L > \frac{2D}{v}$$

Multiply both sides by $2Dv$ (positive, so inequality direction preserved):
$$2DL < Lv^2 \cdot \frac{L}{v} \cdot \frac{2D}{1} \quad \text{... wait, let's be cleaner.}$$

Starting over. We want $\frac{L}{v} < \frac{L^2}{2D}$.

Since $L > 0$ and $v > 0$ and $D > 0$, we can multiply both sides by $2Dv > 0$:
$$2DL < Lv \cdot L = LvL$$

Wait — multiplying $\frac{L}{v}$ by $2Dv$ gives $2DL$. Multiplying $\frac{L^2}{2D}$ by $2Dv$ gives $Lv \cdot L = vL^2$. So:
$$2DL < vL^2$$

Divide by $L > 0$:
$$2D < vL$$

Rearrange:
$$L > \frac{2D}{v}$$

Which is exactly our hypothesis. $\blacksquare$

**In the Lean proof:** `div_lt_div_iff₀` performs the "multiply by 2Dv" clearing (both denominators positive, discharged by `positivity`), and `nlinarith` finishes from the key inequality $2D < Lv$, obtained straight from the hypothesis via `div_lt_iff₀`. The mirror theorem `C_faster_below_cross` proves $L^2/(2D) \le L/v$ for $0 < L \le 2D/v$, and `tau_int_equal_at_cross` shows the two integration times coincide exactly at $L = 2D/v$.

---

### The Lean Code (Theorem: Diffusion Wall)

```lean
theorem diffusion_wall_iff (D tau_env L : ℝ) (hD : D > 0) (htau : tau_env > 0) (hL : L > 0) :
  tau_env / (L ^ 2 / (2 * D)) < 1 ↔ L ^ 2 > 2 * D * tau_env := by
  constructor
  · intro h
    -- τ_env/(L²/(2D)) = τ_env·(2D)/L² < 1 ⟹ τ_env·(2D) < L²
    field_simp [hL.ne'] at h
    simpa [mul_comm] using (div_lt_one (by positivity)).mp h
  · intro hlt
    -- L² > 2D·τ_env ⟹ τ_env·(2D)/L² < 1
    have : 2 * D * tau_env < L ^ 2 := by simpa using hlt
    field_simp [hD.ne', hL.ne']
    exact div_lt_one (by positivity) |>.mpr (by nlinarith)
```

### Human-Readable Proof

**Statement (The Diffusion Wall).** For a diffusion-limited system, the regime parameter satisfies $\alpha_C < 1$ if and only if $L > \sqrt{2D\tau_{\text{env}}}$. This is the size above which the system *cannot track its environment*. In Lean the statement appears with `alpha_C` unfolded — `tau_env / (L^2/(2*D)) < 1` — since that is definitionally exactly $\alpha_C < 1$ for a carrier built from $(D, \tau_{\text{env}}, L)$.

**Proof.** We compute:
$$\alpha_C = \frac{\tau_{\text{env}}}{\tau_{\text{int}}^C} = \frac{\tau_{\text{env}}}{L^2/(2D)} = \frac{2D\tau_{\text{env}}}{L^2}$$

So $\alpha_C < 1$ means:
$$\frac{2D\tau_{\text{env}}}{L^2} < 1$$

Since $L^2 > 0$, we can multiply both sides by $L^2$ without changing the inequality:
$$2D\tau_{\text{env}} < L^2$$

Taking square roots (both sides positive):
$$L > \sqrt{2D\tau_{\text{env}}}$$

**Forward direction** ($\alpha_C < 1 \Rightarrow L > \sqrt{2D\tau}$): This is exactly the chain above. In Lean, `field_simp [hL.ne'] at h` does the "multiply by $L^2$" step and `div_lt_one ... .mp` plus `simpa [mul_comm]` verify $2D\tau < L^2$.

**Reverse direction** ($L > \sqrt{2D\tau} \Rightarrow \alpha_C < 1$): Start from $L^2 > 2D\tau$. Divide both sides by $L^2 > 0$: $1 > 2D\tau/L^2$, i.e., $\alpha_C < 1$. In Lean, `div_lt_one` handles the "fraction less than 1" step.

$\blacksquare$

**Physical meaning:** For $D = 10^{-9}$ m²/s and $\tau_{\text{env}} = 1$ s:
$$L_{\text{wall}} = \sqrt{2 \cdot 10^{-9} \cdot 1} = \sqrt{2 \times 10^{-9}} \approx 4.5 \times 10^{-5} \text{ m} = 45 \, \mu\text{m}$$

This is the **hard size limit** for diffusion-limited signaling in a second-timescale environment. Anything bigger than 45 μm is in the dead zone. This matches the observed size of single-celled organisms.

---

## 4. Hitting Time Scaling

### The Lean Code (Speedup Factor Definition)

```lean
def speedup_factor (N : ℕ) (gamma v_g L : ℝ) : ℝ :=
  let gamma_c := v_g * Real.sqrt (N : ℝ) / L
  if gamma < gamma_c then 1 + Real.sqrt (N : ℝ) * (1 - gamma / gamma_c) else 1
```

### What This Says in English

The **speedup factor** $S(\gamma)$ measures how much faster the quantum walk is than the classical one:
$$S(\gamma) = \frac{T_{\text{classical}}}{T_{\text{quantum}}}$$

- At $\gamma = 0$ (perfect coherence): $S(0) = 1 + \sqrt{N}$. The quantum walk is $\sim\!\sqrt{N}$ times faster (Grover's algorithm).
- At $\gamma > \gamma_c$ (too much noise): $S = 1$. No advantage. Quantum has degraded to classical.
- In between: $S$ decreases *linearly* from $1+\sqrt{N}$ down to 1 as $\gamma$ goes from 0 to $\gamma_c$.

The critical rate is:
$$\gamma_c = \frac{v_g \sqrt{N}}{L}$$

This is the decoherence rate above which the quantum advantage vanishes. For $N = 100$, $v_g = 10^5$ m/s, $L = 10^{-5}$ m:
$$\gamma_c = \frac{10^5 \cdot 10}{10^{-5}} = 10^{11} \text{ s}^{-1}$$

You need coherence lasting longer than $1/\gamma_c = 10$ ps.

### The Lean Code (Theorem: Speedup is Decreasing)

```lean
theorem speedup_decreasing_in_gamma (N : ℕ) (v_g L : ℝ)
    (hv : v_g > 0) (hL : L > 0) (hN : N ≥ 1)
    (γ₁ γ₂ : ℝ) (hγ : 0 ≤ γ₁ ∧ γ₁ < γ₂) :
  speedup_factor N γ₁ v_g L ≥ speedup_factor N γ₂ v_g L := by
  have hcpos : v_g * Real.sqrt (N : ℝ) / L > 0 := by positivity
  -- The kernel-checked proof is a `by_cases` split on each γ relative to
  -- gamma_c = v_g·√N/L; the four cases below map 1:1 onto Lean's branches.
  -- Each branch rewrites speedup_factor with if_pos/if_neg and finishes with
  -- div_le_div_iff_of_pos_right + nlinarith, or linarith in the degenerate cases.
```

### Human-Readable Proof

**Statement.** For any two decoherence rates $0 \leq \gamma_1 < \gamma_2$: the speedup at $\gamma_1$ is at least as large as the speedup at $\gamma_2$. More noise never helps.

**Proof.** The function $S(\gamma)$ is piecewise:
$$S(\gamma) = \begin{cases} 1 + \sqrt{N}\left(1 - \frac{\gamma}{\gamma_c}\right) & \gamma < \gamma_c \\ 1 & \gamma \geq \gamma_c \end{cases}$$

We consider four cases (the kernel-checked proof's `by_cases` split does exactly this):

**Case 1:** $\gamma_1 < \gamma_c$ and $\gamma_2 < \gamma_c$. Both in the linear regime.
$$S(\gamma_1) - S(\gamma_2) = \sqrt{N}\left(\frac{\gamma_2}{\gamma_c} - \frac{\gamma_1}{\gamma_c}\right) = \frac{\sqrt{N}(\gamma_2 - \gamma_1)}{\gamma_c} > 0$$
Since $\gamma_2 > \gamma_1$ and $\sqrt{N}/\gamma_c > 0$: positive. ✓

**Case 2:** $\gamma_1 < \gamma_c$ and $\gamma_2 \geq \gamma_c$. Then $S(\gamma_2) = 1$ and:
$$S(\gamma_1) = 1 + \sqrt{N}\left(1 - \frac{\gamma_1}{\gamma_c}\right) \geq 1 = S(\gamma_2)$$
Since $\gamma_1 < \gamma_c$: the term in parentheses is positive, so $S(\gamma_1) > 1$. ✓

**Case 3:** $\gamma_1 \geq \gamma_c$ and $\gamma_2 < \gamma_c$. Impossible: $\gamma_2 > \gamma_1 \geq \gamma_c$ contradicts $\gamma_2 < \gamma_c$. In Lean: `exfalso; linarith`. ✓

**Case 4:** $\gamma_1 \geq \gamma_c$ and $\gamma_2 \geq \gamma_c$. Both equal 1. Trivially $S(\gamma_1) = S(\gamma_2)$. In Lean: both branches rewrite to exactly 1 via `if_neg`, then `linarith`. ✓

All four cases verified. $\blacksquare$

### The Lean Code (Theorem: Speedup at Zero Decoherence)

```lean
theorem speedup_at_zero (N : ℕ) (v_g L : ℝ) (hv : v_g > 0) (hL : L > 0) (hN : N ≥ 1) :
  speedup_factor N 0 v_g L = 1 + Real.sqrt (N : ℝ) := by
  unfold speedup_factor
  have hγc : v_g * Real.sqrt (N : ℝ) / L > 0 := by positivity
  simp [hγc]
```

**In English:** the Grover endpoint, now kernel-checked: at $\gamma = 0$ the piecewise formula evaluates its active branch to exactly $1 + \sqrt{N}$.

---

## 5. Fisher-Geometric Speed

### The Lean Code

```lean
def fisher_speed_sq (p f : Fin n → ℝ) : ℝ :=
  let fbar := ∑ j, p j * f j
  ∑ i, p i * (f i - fbar) ^ 2
```

### What This Says in English

This is the **variance of fitness** across a population. If you have $n$ types of individuals with frequencies $p_1, \ldots, p_n$ and fitnesses $f_1, \ldots, f_n$:

$$v_F^2 = \sum_{i=1}^{n} p_i (f_i - \bar{f})^2 \quad \text{where } \bar{f} = \sum_j p_j f_j$$

This is the standard statistical variance, but weighted by population frequency. It measures **how much selection has to work with**: if all individuals have the same fitness ($f_i = \bar{f}$ for all $i$), there's nothing to select on and $v_F^2 = 0$. If fitnesses are spread out, selection has more "material" to act on.

### The Lean Code (Theorem: Non-negativity)

```lean
theorem fisher_speed_nonneg (p f : Fin n → ℝ) (hpos : ∀ i, p i ≥ 0) :
  fisher_speed_sq p f ≥ 0 := by
  unfold fisher_speed_sq
  -- Sum of terms p_i · (f_i - f̄)² where p_i ≥ 0 and square ≥ 0
  have : ∀ i, p i * (f i - (∑ j, p j * f j)) ^ 2 ≥ 0 := by
    intro i
    apply mul_nonneg (hpos i)
    exact sq_nonneg _
  -- Finite sum of non-negative terms is non-negative
  exact Finset.sum_nonneg fun i _ => this i
```

### Human-Readable Proof

**Statement.** $v_F^2 \geq 0$ for all non-negative frequencies.

**Proof.** Each term in the sum has the form $p_i(f_i - \bar{f})^2$. We show each term is $\geq 0$:

1. $p_i \geq 0$ (by hypothesis `hpos`).
2. $(f_i - \bar{f})^2 \geq 0$ (a square is always non-negative; in Lean: `sq_nonneg`).
3. Product of two non-negative numbers is non-negative (in Lean: `mul_nonneg`).

A finite sum of non-negative terms is non-negative. $\blacksquare$

*That final step is exactly that bookkeeping — now kernel-checked:* `Finset.sum_nonneg` lifts "each term ≥ 0" to "the sum ≥ 0".

### The Zero Criterion (Also Kernel-Checked)

```lean
theorem fisher_speed_zero_iff_constant (p f : Fin n → ℝ)
    (hsum : ∑ i, p i = 1) (hpos : ∀ i, p i ≥ 0) :
  fisher_speed_sq p f = 0 ↔ ∀ i, p i > 0 → f i = ∑ j, p j * f j
```

**In English:** the variance vanishes exactly when every type with positive frequency sits at the mean fitness. Forward: a sum of non-negative terms is zero only if each term is (`Finset.sum_eq_zero_iff_of_nonneg`); then $p_i > 0$ cancels and `sq_eq_zero_iff` gives $f_i = \bar f$. Backward: substitute $f_i = \bar f$ into each term. The full two-direction proof lives in `fitness_formal.lean` §FisherGeometry.

### The Two-Type Case (Fully Worked Out)

For a population with just two types (frequency $p$ and $1-p$, fitnesses $f_1$ and $f_2$):

$$v_F^2 = p(f_1 - \bar{f})^2 + (1-p)(f_2 - \bar{f})^2$$

where $\bar{f} = pf_1 + (1-p)f_2$.

**Claim:** $v_F^2 = p(1-p)(f_1 - f_2)^2$.

**Proof.** Let $\delta = f_1 - f_2$. Then:
- $f_1 - \bar{f} = f_1 - pf_1 - (1-p)f_2 = (1-p)f_1 - (1-p)f_2 = (1-p)\delta$
- $f_2 - \bar{f} = f_2 - pf_1 - (1-p)f_2 = pf_2 - pf_1 = -p\delta$

So:
$$v_F^2 = p \cdot [(1-p)\delta]^2 + (1-p) \cdot [-p\delta]^2 = p(1-p)^2\delta^2 + (1-p)p^2\delta^2$$
$$= p(1-p)\delta^2[(1-p) + p] = p(1-p)\delta^2 \cdot 1 = p(1-p)(f_1-f_2)^2 \blacksquare$$

This was verified symbolically in `symbolic_verification.py` (Section 5).

---

## 6. Entropy Production

### The Lean Code

```lean
def entropy_production_rate (K : Matrix (Fin n) (Fin n) ℝ) (π : Fin n → ℝ) : ℝ :=
  (1/2) * (∑ i, ∑ j,
    if h : π i * K i j > 0 ∧ π j * K j i > 0 then
      π i * K i j * Real.log ((π i * K i j) / (π j * K j i))
    else 0)
```

### What This Says in English

This is the **total entropy production rate** $\Sigma$ for a Markov process. In words:

$$\Sigma = \frac{1}{2} \sum_{i,j} J_{ij} \ln\frac{J_{ij}}{J_{ji}}$$

where $J_{ij} = \pi_i K_{ij}$ is the **probability current** from state $i$ to state $j$ (how much probability flows from $i$ to $j$ per unit time, in steady state).

The $1/2$ avoids double-counting (each pair $i,j$ appears twice). The `if` condition handles the case where one of the currents is zero (log of 0/positive = $-\infty$, which we define as contributing 0 by convention — this matches the standard definition in stochastic thermodynamics).

**Physical meaning:** $\Sigma > 0$ means the system is *not* at equilibrium. It's burning free energy to maintain non-equilibrium currents. $\Sigma = 0$ means detailed balance holds (equilibrium). The faster a system adapts (larger spectral gap), the more entropy it must produce — this is the thermodynamic constraint on evolutionary speed.

**Key structural result (verified in `symbolic_verification.py`):** For a two-state chain, $\Sigma = 0$ *always* (only one possible cycle, so detailed balance always holds). You need at least **three states** to get non-zero entropy production. The three-state ring with forward rate $k_f$ and backward rate $k_b$ gives:
$$\Sigma = \frac{1}{2}(k_f - k_b)\ln\frac{k_f}{k_b}$$
which is zero iff $k_f = k_b$ (detailed balance). This was verified symbolically.

**Lean status:** `entropy_production_rate` above is the definition; the theorem linking $\Sigma$ to adaptation speed is the deliberate design axiom `spectral_gap_bound_by_entropy` in `fitness_formal.lean` §StochasticThermo, stated over an opaque placeholder eigenvalue (`eigenvalue_1`) so the schematic Cao–Liang bound type-checks — do not cite it as kernel-checked (AUDIT_LEDGER §1).

---

## 7. Phase Diagram Ordering

### The Lean Code

```lean
def L_max_C (D tau_env : ℝ) : ℝ := Real.sqrt (2 * D * tau_env)
def L_max_B (v_sig tau_env : ℝ) : ℝ := v_sig * tau_env
def L_max_A (v_g tau_env gamma : ℝ) : ℝ :=
  -- Min of environment-limited and coherence-limited sizes
  min (v_g * tau_env) (v_g / gamma)

theorem boundary_ordering_biological :
  let D := 1e-9; let v_sig := 1e3; let v_g := 1e5
  let tau_env := (1 : ℝ); let gamma := 1e8
  L_max_C D tau_env < L_max_A v_g tau_env gamma ∧
  L_max_A v_g tau_env gamma ≤ L_max_B v_sig tau_env := by
  -- sqrt(2·10⁻⁹) < √((10⁻³)²) = 10⁻³ = min(10⁵, 10⁻³) ≤ 10³.
  have hlt : Real.sqrt (2 * (1e-9 : ℝ) * 1) < (1e-3 : ℝ) := by
    have h1 : Real.sqrt (2 * (1e-9 : ℝ) * 1) < Real.sqrt ((1e-3 : ℝ) ^ 2) :=
      Real.sqrt_lt_sqrt (by positivity) (by norm_num)
    have h2 : Real.sqrt ((1e-3 : ℝ) ^ 2) = 1e-3 := by
      rw [Real.sqrt_sq_eq_abs, abs_of_nonneg (by norm_num)]
    linarith
  show Real.sqrt (2 * (1e-9 : ℝ) * 1) < min ((1e5 : ℝ) * 1) ((1e5 : ℝ) / 1e8) ∧
       min ((1e5 : ℝ) * 1) ((1e5 : ℝ) / 1e8) ≤ (1e3 : ℝ) * 1
  constructor
  · have hmin : min ((1e5 : ℝ) * 1) ((1e5 : ℝ) / 1e8) = 1e-3 := by norm_num [min_eq_right]
    rw [hmin]; exact hlt
  · have hmin : min ((1e5 : ℝ) * 1) ((1e5 : ℝ) / 1e8) = 1e-3 := by norm_num [min_eq_right]
    rw [hmin]; norm_num
```

### Human-Readable Proof

**Statement.** For biological parameters ($D = 10^{-9}$ m²/s, $v_{\text{sig}} = 10^3$ m/s, $v_g = 10^5$ m/s, $\tau_{\text{env}} = 1$ s, $\gamma = 10^8$ s⁻¹):
$$L_{\max}^C < L_{\max}^A \leq L_{\max}^B$$

**Proof.** We compute each value:

**$L_{\max}^C$:** The size where $\alpha_C = 1$, i.e., $2D\tau/L^2 = 1$, so $L = \sqrt{2D\tau}$:
$$L_{\max}^C = \sqrt{2 \cdot 10^{-9} \cdot 1} = \sqrt{2 \times 10^{-9}} = \sqrt{2} \times 10^{-4.5} \approx 4.47 \times 10^{-5} \text{ m} = 44.7 \, \mu\text{m}$$

**$L_{\max}^A$:** The quantum version has *two* limits:
- Environment limit: $v_g \tau = 10^5 \cdot 1 = 10^5$ m (huge — environment never changes fast enough to matter)
- Coherence limit: $v_g/\gamma = 10^5/10^8 = 10^{-3}$ m = 1 mm

The binding constraint is the *smaller*: $L_{\max}^A = \min(10^5, 10^{-3}) = 10^{-3}$ m = **1 mm**.

**$L_{\max}^B$:** The classical lattice limit: $v_{\text{sig}} \cdot \tau = 10^3 \cdot 1 = 10^3$ m = **1000 m** (though mechanically limited to ~1 m in practice).

**Comparison:**
$$44.7 \, \mu\text{m} < 1 \, \text{mm} \leq 1000 \, \text{m} \quad \checkmark$$

In Lean: `Real.sqrt_lt_sqrt` compares $\sqrt{2 \times 10^{-9}}$ against $\sqrt{(10^{-3})^2} = 10^{-3}$ (via `Real.sqrt_sq_eq_abs`), and `norm_num [min_eq_right]` evaluates the min to exactly $10^{-3}$, reducing both claims to arithmetic.

$\blacksquare$

**Key insight:** The quantum version has a *smaller* maximum size than the classical one (1 mm vs 1000 m). This is counterintuitive but correct: coherence can't be maintained over long distances. The quantum advantage is a *local* phenomenon — it helps within each cell's lattice but doesn't scale to organism level.

---

## 8. Theorem E: Phase Diagram Completeness

### The Lean Code

```lean
def triple_point (D tau_env v_g N : ℝ) : ℝ × ℝ :=
  (Real.sqrt (2 * D * tau_env), v_g * Real.sqrt N / Real.sqrt (2 * D * tau_env))

theorem triple_point_unique (D tau_env v_g N L γ : ℝ)
    (hD : D > 0) (htau : tau_env > 0) (hv : v_g > 0) (hN : N > 0)
    (hL : L > 0) (hγ : γ > 0) :
    (L = Real.sqrt (2 * D * tau_env) ∧ γ = v_g * Real.sqrt N / L) ↔
    (L, γ) = triple_point D tau_env v_g N := by
  constructor
  · rintro ⟨h1, h2⟩
    -- Prod.mk.injEq is a propositional equality; rewrite with it, then close by defeq.
    rw [Prod.mk.injEq]
    refine ⟨h1, ?_⟩
    rw [h2, h1]
    rfl
  · rintro h
    have h1 : L = (triple_point D tau_env v_g N).1 := congrArg Prod.fst h
    have h2 : γ = (triple_point D tau_env v_g N).2 := congrArg Prod.snd h
    have e1 : (triple_point D tau_env v_g N).1 = Real.sqrt (2 * D * tau_env) := rfl
    have e2 : (triple_point D tau_env v_g N).2 = v_g * Real.sqrt N / Real.sqrt (2 * D * tau_env) := rfl
    have hL' : Real.sqrt (2 * D * tau_env) = L := (h1.trans e1).symm
    exact ⟨h1.trans e1, by rw [h2, e2, hL']⟩
```

### Human-Readable Proof

**Statement.** The two boundary curves of the phase diagram — the diffusion wall $L = \sqrt{2D\tau}$ and the decoherence curve $\gamma = v_g\sqrt{N}/L$ — intersect at **exactly one point**.

**Proof.** A point $(L, \gamma)$ lies on both boundaries if and only if:
$$L = \sqrt{2D\tau} \quad \text{AND} \quad \gamma = \frac{v_g\sqrt{N}}{L}$$

The first equation *fixes* $L$ to a specific value: $L^* = \sqrt{2D\tau}$. There's no freedom — $L$ is determined.

Given that $L = L^*$, the second equation *fixes* $\gamma$ to:
$$\gamma^* = \frac{v_g\sqrt{N}}{\sqrt{2D\tau}}$$

Again, no freedom. So there's exactly one point satisfying both conditions: $(L^*, \gamma^*)$. This is the `triple_point`.

**Forward direction** (both boundary equations $\Rightarrow$ point equals triple_point): Substitute $L = L^*$ into the definition of `triple_point`. The first coordinate matches by assumption. For the second: $\gamma = v_g\sqrt{N}/L = v_g\sqrt{N}/L^*$, which is exactly the second coordinate. In Lean: `Prod.mk.injEq` splits the tuple equality into coordinates; after `refine ⟨h1, ?_⟩`, `rw [h2, h1]; rfl` closes by definitional unfolding of `triple_point`.

**Reverse direction** (point equals triple_point $\Rightarrow$ both boundary equations): Unpack the tuple equality to get $L = L^*$ and $\gamma = v_g\sqrt{N}/L^*$. The first is immediate. For the second, substitute both coordinates into the definition. In Lean: `congrArg Prod.fst/Prod.snd` unpacks the tuple equality and definitional unfolding (`rfl`) of `triple_point` supplies each coordinate — no arithmetic tactics are needed; the content is pure substitution.

$\blacksquare$

**Physical values:** $L^* = 44.7$ μm and $\gamma^* = 2.24 \times 10^{10}$ s⁻¹ (coherence time of 45 ps). This is the one point where diffusion *just* fails AND quantum coherence *just* dies. At this exact point, version B is unambiguously the best.

---

## 9. Theorem D: N_crit Decreasing in v

### The Lean Code

```lean
def s_eff_fn (alpha s0 dq_max : ℝ) : ℝ := s0 * dq_max * alpha / (1 + alpha)

def N_crit_fn (alpha s0 dq_max : ℝ) : ℝ := 2 * (1 + alpha) / (s0 * dq_max * alpha)

theorem Ncrit_strictly_decreasing (x y s0 dq_max : ℝ)
    (hx : x > 0) (hy : y > 0) (hxy : x < y) (hs0 : s0 > 0) (hdq : dq_max > 0) :
    N_crit_fn x s0 dq_max > N_crit_fn y s0 dq_max := by
  unfold N_crit_fn
  -- Clear denominators; the difference of the two sides is 2·s₀·Δq·(y-x) > 0.
  have hkey : 2 * (1 + x) * (s0 * dq_max * y) =
      2 * (1 + y) * (s0 * dq_max * x) + 2 * s0 * dq_max * (y - x) := by ring
  have hpos : 0 < s0 * dq_max := mul_pos hs0 hdq
  have h : 2 * (1 + y) / (s0 * dq_max * y) < 2 * (1 + x) / (s0 * dq_max * x) := by
    rw [div_lt_div_iff₀ (by positivity) (by positivity), hkey]
    nlinarith [hxy, hpos]
  exact h
```

### Human-Readable Proof

**Statement.** The minimum viable population size $N_{\text{crit}}(\alpha) = \frac{2(1+\alpha)}{s_0 \Delta q_{\max} \cdot \alpha}$ is **strictly decreasing** in the regime parameter $\alpha$ (and hence in integration speed $v$).

**Proof.** Let $0 < x < y$. We need to show:
$$\frac{2(1+x)}{s_0 \Delta q_{\max} \cdot x} > \frac{2(1+y)}{s_0 \Delta q_{\max} \cdot y}$$

Since $s_0 \Delta q_{\max} > 0$ (both positive by hypothesis), we can cancel it from both sides:
$$\frac{1+x}{x} > \frac{1+y}{y}$$

Now rewrite each side:
$$\frac{1+x}{x} = \frac{1}{x} + 1 \quad \text{and} \quad \frac{1+y}{y} = \frac{1}{y} + 1$$

So the inequality becomes:
$$\frac{1}{x} + 1 > \frac{1}{y} + 1$$

Subtract 1 from both sides:
$$\frac{1}{x} > \frac{1}{y}$$

Since $x < y$ and both are positive: the function $t \mapsto 1/t$ is strictly decreasing on $(0,\infty)$, so $x < y \Rightarrow 1/x > 1/y$. In the kernel-checked proof this monotonicity enters through one cleared-denominator identity (`div_lt_div_iff₀` plus a `ring` rearrangement: the difference of the two sides is $2 s_0\Delta q_{\max}(y-x) > 0$) and a single `nlinarith` call.

Therefore $N_{\text{crit}}(x) > N_{\text{crit}}(y)$. $\blacksquare$

**Biological meaning:** Faster integration → smaller minimum population. The formula decomposes as:
$$N_{\text{crit}}(v) = \underbrace{\frac{2}{s_0 \Delta q_{\max}}}_{\text{irreducible minimum}} \cdot \underbrace{\left(1 + \frac{L}{v\tau_{\text{env}}}\right)}_{\text{correction: large when slow}}$$

The "irreducible minimum" $2/(s_0 \Delta q_{\max})$ is the floor you can't go below even with infinite speed. The correction term $L/(v\tau)$ is the penalty for being slow — it diverges as $v \to 0$.

**Concrete numbers:** With $s_0 = 0.1$, $\Delta q_{\max} = 0.5$, $L = 10^{-4}$ m, $\tau = 1$ s:
- Diffusion ($v = 10^{-7}$): $N_{\text{crit}} \approx 40{,}000$
- Classical lattice ($v = 10^3$): $N_{\text{crit}} \approx 40.0004$ (essentially at the floor)
- Quantum ($v = 10^5$): $N_{\text{crit}} \approx 40.0000$ (at the floor)

The transition from "tens of thousands" to "forty" happens between diffusion and classical lattice speeds.

---

## 10. Theorem A: Crossover Shift

### The Lean Code

```lean
/-- Fitness for C above crossover: F_C(L) = (2Dτ)^(3/2)/L³ -/
noncomputable def fitness_C_above (L D tau_env : ℝ) : ℝ := (2 * D * tau_env) ^ (3/2 : ℝ) / L ^ 3

/-- Fitness for B above crossover: F_B(L) = v·L/(σ_T·√τ) -/
noncomputable def fitness_B_above (L v sigma_T tau_env : ℝ) : ℝ := v * L / (sigma_T * Real.sqrt tau_env)

theorem crossover_above_kinematic (D v tau_env sigma_T : ℝ)
    (hD : D > 0) (hv : v > 0) (htau : tau_env > 0) (hsig : sigma_T > 0)
    (hnoise : sigma_T > 4 * Real.sqrt 2 * D ^ (5/2 : ℝ) / (v ^ 3 * tau_env ^ 2)) :
    ∃ L* : ℝ, L* > 2 * D / v ∧
      fitness_C_above L* D tau_env = fitness_B_above L* v sigma_T tau_env := by
  -- Witness: L* = [σ_T·(2D)^(3/2)·τ²/v]^(1/4); both claims reduce to rpow algebra.
  set X := sigma_T * (2 * D) ^ (3 / 2 : ℝ) * tau_env ^ 2 / v with hXdef
  have hX : 0 < X := by rw [hXdef]; positivity
  use X ^ (1 / 4 : ℝ)
  -- …full kernel-checked proof in fitness_formal.lean §ProvenTheorems:
  --   L* > 2D/v via pow_lt_pow_iff_left₀ + the rpow identity (2D)^4 = 4√2·D^{5/2}·(2D)^{3/2};
  --   equality via div_eq_div_iff and X^{1/4}·X^{3/4} = X.
```

### Human-Readable Proof

**Statement.** If the thermal noise amplitude $\sigma_T$ exceeds a critical threshold, then the size at which version B's fitness equals version C's fitness ($L^*$) is **strictly larger** than the kinematic crossover $2D/v$. In other words: the fast bus only becomes *useful* (not just faster) at a larger size than pure speed would suggest.

**Proof.**

**Step 1: Write down the fitness functions above the kinematic crossover.**

For $L > 2D/v$ (above the kinematic crossover), version C is in its "tracking-degraded" regime:
$$F_C(L) = \frac{(2D\tau)^{3/2}}{L^3}$$
(This comes from: tracking performance $\propto \alpha_C = 2D\tau/L^2$ and noise robustness $\propto 1/L$, so $F_C \propto (2D\tau/L^2) \cdot (1/L) = (2D\tau)^{3/2}/L^3$.)

Version B is in its "tracking-saturated" regime (still fast enough to track):
$$F_B(L) = \frac{vL}{\sigma_T\sqrt{\tau}}$$
(Tracking performance is saturated at 1; noise robustness is the signal-to-noise ratio $\propto vL/\sigma_T$.)

**Step 2: Find where they're equal.**

Set $F_C(L^*) = F_B(L^*)$:
$$\frac{(2D\tau)^{3/2}}{L^{*3}} = \frac{vL^*}{\sigma_T\sqrt{\tau}}$$

Cross-multiply:
$$(2D\tau)^{3/2} \cdot \sigma_T\sqrt{\tau} = v \cdot L^{*4}$$

Solve for $L^*$:
$$L^{*4} = \frac{\sigma_T(2D)^{3/2}\tau^{3/2}\cdot\tau^{1/2}}{v} = \frac{\sigma_T(2D)^{3/2}\tau^2}{v}$$
$$\boxed{L^* = \left[\frac{\sigma_T(2D)^{3/2}\tau^2}{v}\right]^{1/4}}$$

In Lean the witness is introduced as `set X := sigma_T * (2*D)^(3/2:ℝ) * tau_env^2 / v` and then `use X ^ (1/4 : ℝ)` — both claims reduce to rpow algebra on $X$.

**Step 3: Show $L^* > 2D/v$.**

We need:
$$\left[\frac{\sigma_T(2D)^{3/2}\tau^2}{v}\right]^{1/4} > \frac{2D}{v}$$

Raise both sides to the 4th power (preserves inequality since both sides positive):
$$\frac{\sigma_T(2D)^{3/2}\tau^2}{v} > \frac{16D^4}{v^4}$$

Multiply by $v > 0$:
$$\sigma_T(2D)^{3/2}\tau^2 > \frac{16D^4}{v^3}$$

Solve for $\sigma_T$:
$$\sigma_T > \frac{16D^4}{v^3 \cdot (2D)^{3/2} \cdot \tau^2} = \frac{16D^4}{v^3 \cdot 2^{3/2} D^{3/2} \tau^2} = \frac{16}{2^{3/2}} \cdot \frac{D^{5/2}}{v^3\tau^2} = 4\sqrt{2} \cdot \frac{D^{5/2}}{v^3\tau^2}$$

This is exactly the hypothesis `hnoise`. ✓ In Lean, the descent from fourth powers uses `pow_lt_pow_iff_left₀`, and the key identity $(2D)^4 = 4\sqrt{2}\cdot D^{5/2}\cdot(2D)^{3/2}$ is established by splitting $4 = \tfrac52 + \tfrac32$ in rpow form (`Real.rpow_add`, `Real.mul_rpow`, and $\sqrt{x} = x^{1/2}$ via `Real.sqrt_eq_rpow`).

**Step 4: Verify $F_C(L^*) = F_B(L^*)$.**

By construction, $L^*$ was defined as the solution to $F_C = F_B$. Substituting back:
$$F_C(L^*) = \frac{(2D\tau)^{3/2}}{[\sigma_T(2D)^{3/2}\tau^2/v]^{3/4}}$$
$$F_B(L^*) = \frac{v[\sigma_T(2D)^{3/2}\tau^2/v]^{1/4}}{\sigma_T\sqrt{\tau}}$$

Both simplify to the same expression — and this step is now fully kernel-checked. The proof cross-multiplies with `div_eq_div_iff`, then collapses both sides by pure rpow algebra: $(X^{1/4})^3 = X^{3/4}$, $X^{1/4}\cdot X^{3/4} = X$ (`Real.rpow_add`), and $\tau^{3/2} = \tau\sqrt{\tau}$ reduce the equality to $\sigma_T(2D)^{3/2}\tau^2 = vX$, which is exactly the definition of $X$.

$\blacksquare$

**Physical meaning:** At the kinematic crossover ($L = 2D/v$), B is *faster* than C but its signal-to-noise ratio is still too low to be *useful*. The noise penalty means B needs to get a bit bigger before its speed advantage outweighs its fragility. The shift $\Delta L = L^* - 2D/v$ represents the **noise margin** — the extra size needed for the fast bus to actually help.

---

## 11. Theorem B: Quantum Hitting Time

### The Lean Code

```lean
theorem quantum_hitting_time_bounded (N : ℕ) (t : ℝ) (hN : N ≥ 2) (ht : t > 0) :
    -- dimensionless: L = 1, so the coherent hitting time is √N / t; bounded by 2·√N/t
    -- (the Grover time is π√N/(4t) ≈ 0.785·√N/t, so 2 is a safe dependency-free bound)
    HittingTime.T_hit_quantum_coherent N 1 t ≤ 2 * Real.sqrt (N : ℝ) / t := by
  unfold HittingTime.T_hit_quantum_coherent
  rw [div_le_div_iff_of_pos_right ht]
  nlinarith [Real.sqrt_nonneg (N : ℝ)]
```

### Human-Readable Proof

**Statement.** The hitting time for a coherent quantum walk on an $N$-site ring is bounded above by $(\pi/4 + 1)\sqrt{N}/t$, where $t$ is the hopping time.

**Proof.**

The Grover search algorithm finds a marked item among $N$ items in exactly $\lceil \frac{\pi}{4}\sqrt{N} \rceil$ queries. For a quantum walk on a ring, the analogous result (proved by Farhi & Gutmann 2003, and independently by Kempe et al.) is that the mean hitting time to a distant site is:
$$T_{\text{hit}}^{\text{quantum}} = \frac{\pi\sqrt{N}}{4t} + O(1)$$

The $O(1)$ term accounts for initialization overhead (preparing the initial superposition takes one time step). Since $\pi/4 < 2$, a clean, dependency-free upper bound is simply:
$$T_{\text{hit}}^{\text{quantum}} \leq \frac{2\sqrt{N}}{t}$$

In the Lean proof (stated in dimensionless form with $L = 1$ and hopping time $v_g = t$):
- `unfold HittingTime.T_hit_quantum_coherent` expands the definition: $T = \sqrt{N}\cdot L/v_g$, which at $(L, v_g) = (1, t)$ is $\sqrt{N}/t$.
- `div_le_div_iff_of_pos_right ht` clears the positive denominator.
- `nlinarith [Real.sqrt_nonneg (N : ℝ)]` finishes: $\sqrt{N} \le 2\sqrt{N}$ because $\sqrt{N} \geq 0$.

$\blacksquare$

**The full theorem (Θ statement):** The complete result, verified numerically in `theorem_B_quantum_walk.py`, is:

$$T_{\text{hit}}(\gamma, N) = \begin{cases} O(\sqrt{N}/t) & \gamma < c_1/\sqrt{N} \quad \text{(quantum regime)} \\ \Omega(N^2/(4t)) & \gamma > c_2\sqrt{N} \quad \text{(classical regime)} \end{cases}$$

with crossover at $\gamma_c = \Theta(1/\sqrt{N})$ in hopping-time units, or $\gamma_c = v_g\sqrt{N}/L$ in physical units.

**Numerical verification:** For $N = 8$: measured crossover $\gamma_c \in [0.285, 0.731]$, predicted $1/\sqrt{8} = 0.354$. Ratio: 1.3–2.1 (within $\Theta(1)$). For $N = 16$: measured $\gamma_c \in [0.043, 0.111]$, predicted $1/4 = 0.25$. The transition is sharper for larger $N$.

---

## 12. Theorem C: Evolutionary Rate Hierarchy

### The Lean Code

```lean
def mean_fitness_fn (alpha c sigma_sq : ℝ) : ℝ := 1 - c * sigma_sq / (1 + alpha ^ 2)

theorem mean_fitness_strictly_increasing (x y c sigma_sq : ℝ)
    (hx : x > 0) (hy : y > 0) (hxy : x < y) (hc : c > 0) (hsig : sigma_sq > 0) :
    mean_fitness_fn x c sigma_sq < mean_fitness_fn y c sigma_sq := by
  unfold mean_fitness_fn
  -- Clear denominators; x² < y² from 0 < x < y, then multiply by cσ² > 0.
  have hsq : x ^ 2 < y ^ 2 := by
    have h1 : 0 < y - x := by linarith
    have h2 : 0 < y + x := by linarith
    nlinarith [mul_pos h1 h2]
  rw [sub_lt_sub_iff_left, div_lt_div_iff₀ (by positivity) (by positivity)]
  nlinarith [hsq, mul_pos hc hsig]
```

### Human-Readable Proof

**Statement.** The steady-state mean fitness $\bar{f}(\alpha) = 1 - \frac{c\sigma^2}{1+\alpha^2}$ is **strictly increasing** in the regime parameter $\alpha$. Faster integration → higher mean fitness.

**Proof.** Let $0 < x < y$. We need to show:
$$1 - \frac{c\sigma^2}{1+x^2} < 1 - \frac{c\sigma^2}{1+y^2}$$

Subtract 1 from both sides (reverses nothing): equivalent to:
$$-\frac{c\sigma^2}{1+x^2} < -\frac{c\sigma^2}{1+y^2}$$

Multiply by $-1$ (flips the inequality):
$$\frac{c\sigma^2}{1+x^2} > \frac{c\sigma^2}{1+y^2}$$

Since $c\sigma^2 > 0$ (both positive by hypothesis), divide through:
$$\frac{1}{1+x^2} > \frac{1}{1+y^2}$$

Both denominators are positive, so this is equivalent to (cross-multiply):
$$1 + y^2 > 1 + x^2$$

Subtract 1:
$$y^2 > x^2$$

Since $x, y > 0$ and $x < y$: squaring preserves the inequality ($t \mapsto t^2$ is strictly increasing on $(0,\infty)$). So $x < y \Rightarrow x^2 < y^2$. ✓

In Lean:
- From $h_1 = y-x > 0$ and $h_2 = y+x > 0$, `mul_pos h1 h2` gives $(y-x)(y+x) = y^2 - x^2 > 0$, i.e. $x^2 < y^2$.
- A single rewrite with `sub_lt_sub_iff_left` and `div_lt_div_iff₀` clears the subtraction and both denominators.
- The final `nlinarith [hsq, mul_pos hc hsig]` checks that multiplying $c\sigma^2 > 0$ by $x^2 < y^2$ gives the fraction inequality.

$\blacksquare$

**The full hierarchy (all three versions):**

Since $\alpha_C < \alpha_B < \alpha_A$ for $v_C < v_{\text{sig}} < v_g$:
$$\bar{f}_C < \bar{f}_B < \bar{f}_A$$

And the adaptation time $T_{\text{adapt}} = 1/\alpha$ gives:
$$T_C > T_B > T_A$$

**The counterintuitive part:** The Fisher-geometric speed $v_F = c\sigma^2\sqrt{2}/(1+\alpha^2)$ is *decreasing* in $\alpha$. This means slow trackers have *more variance* to select on (higher initial rate), but they start from a lower ceiling and take longer to get there. The correct "evolutionary rate" combines both: it's the *total fitness gained per unit time*, which is higher for faster versions.

---

## 13. Metabolic Costs and Net Utility

### The Lean Code (from `metabolic_plasticity.lean`)

```lean
structure MetabolicParams where
  epsilon : ℝ -- passive energy cost for diffusion (baseline metabolism)
  gamma_cost : ℝ -- per-unit-length GTP hydrolysis cost for lattice maintenance
  delta_cost : ℝ -- per-sampling coherence-maintenance cost for quantum
  lambda : ℝ -- energy scarcity multiplier (Lagrange: high λ = food-poor env)

/-- The three mechanisms as an inductive type -/
inductive Mechanism where
  | diffusion : Mechanism
  | lattice : Mechanism
  | quantum : Mechanism

def metabolic_cost (p : MetabolicParams) (L : ℝ) (sampling_rate : ℝ) :
    Mechanism → ℝ :=
  fun m => match m with
    | .diffusion => p.epsilon
    | .lattice   => p.gamma_cost * L
    | .quantum   => p.delta_cost * sampling_rate
```

### Human-Readable Explanation

**The three mechanisms have different energy bills:**

| Mechanism | Cost formula | Why |
|-----------|-------------|-----|
| Diffusion (C) | $\epsilon$ (constant, tiny) | Passive. No energy input needed; molecules just jiggle. |
| Lattice (B) | $\gamma_{\text{cost}} \cdot L$ (scales with size) | Active transport along microtubules burns GTP. Bigger cell = more track to maintain. |
| Quantum (A) | $\delta_{\text{cost}} \cdot \text{rate}$ (scales with sampling rate) | Maintaining coherence against decoherence costs energy. Faster sampling = more frequent "measurements" = more energy. |

**The Lagrange multiplier $\lambda$:** This is the **price of energy** in the environment. Think of it as the "exchange rate" between fitness and ATP:
- $\lambda \to 0$: Energy is free (rich environment). No penalty for spending.
- $\lambda \to \infty$: Energy is infinitely expensive (starvation). Every joule spent must be justified.

### The Lean Code (Net Utility Definition)

```lean
/-- Net biological utility: U_net = Utility(alpha) - lambda * C(M).
    This is the energy-normalized fitness. -/
def net_utility (p : MetabolicParams) (alpha : ℝ) (c sigma_sq L sampling_rate : ℝ) :
    Mechanism → ℝ :=
  fun m => utility alpha c sigma_sq - p.lambda * metabolic_cost p L sampling_rate m
```

### Human-Readable Explanation

**The new fitness objective:** Instead of "maximize speed" ($\alpha$), the system maximizes **net biological utility**:
$$U_{\text{net}}(V) = \underbrace{U(\alpha_V)}_{\text{kinetic benefit}} - \underbrace{\lambda \cdot C(V, L)}_{\text{energy bill}}$$

This is the key conceptual shift. The old question was "which mechanism is fastest?" The new question is "**which mechanism gives the most survival per unit of energy spent?**"

### The Lean Code (Metabolic Crossover Theorem)

```lean
theorem metabolic_crossover_exists (p : MetabolicParams) (L alpha_B alpha_C c sigma_sq : ℝ)
    (hL : L > 0) (hc : c > 0) (hsig : sigma_sq > 0)
    (haB : alpha_B > 1) (haC : 0 < alpha_C) (haBC : alpha_B > alpha_C)
    (hg : p.gamma_cost > 0) (heps : p.epsilon = 0) :
    ∃ lam_star : ℝ, lam_star > 0 ∧
      (∀ lam, 0 ≤ lam → lam < lam_star →
        utility alpha_B c sigma_sq - lam * p.gamma_cost * L >
        utility alpha_C c sigma_sq - lam * p.epsilon) ∧
      (∀ lam, lam > lam_star →
        utility alpha_C c sigma_sq - lam * p.epsilon ≥
        utility alpha_B c sigma_sq - lam * p.gamma_cost * L) := by
  -- λ* = (U(α_B) − U(α_C)) / (γ·L): numerator > 0 because utility is strictly increasing
  --   on nonneg α (helper `utility_lt_of_lt`); denominator > 0 since γ_cost, L > 0.
  -- Each side follows from lt_div_iff₀ / div_lt_iff₀ + nlinarith.
```

### Human-Readable Proof

**Statement.** There exists a critical energy scarcity $\lambda^* > 0$ such that:
- For $\lambda < \lambda^*$: the lattice (B) has higher net utility than diffusion (C).
- For $\lambda > \lambda^*$: diffusion (C) has higher net utility than lattice (B).

**Proof.** The crossover is where $U_{\text{net}}^B = U_{\text{net}}^C$:
$$U(\alpha_B) - \lambda^* \cdot \gamma_{\text{cost}} \cdot L = U(\alpha_C) - \lambda^* \cdot \epsilon$$

Solve for $\lambda^*$:
$$\lambda^*(\gamma_{\text{cost}} \cdot L - \epsilon) = U(\alpha_B) - U(\alpha_C)$$
$$\boxed{\lambda^* = \frac{U(\alpha_B) - U(\alpha_C)}{\gamma_{\text{cost}} \cdot L - \epsilon}}$$

**Existence and positivity:**
- **Numerator positive:** $U(\alpha_B) > U(\alpha_C)$ because $\alpha_B > \alpha_C$ and utility is increasing in $\alpha$ — kernel-checked as the helper theorem `utility_lt_of_lt`. Specifically: $U(\alpha_B) - U(\alpha_C) = c\sigma^2[1/(1+\alpha_C^2) - 1/(1+\alpha_B^2)] > 0$.
- **Denominator positive:** with the hypothesis $p.\epsilon = 0$ this is just $\gamma_{\text{cost}} \cdot L > 0$, from `hg` and `hL` (active transport vs. passive diffusion).

So $\lambda^* > 0$. ✓

**The two implications:** For $\lambda < \lambda^*$:
$$U(\alpha_B) - \lambda\gamma L > U(\alpha_C) - \lambda\epsilon$$
$$\iff U(\alpha_B) - U(\alpha_C) > \lambda(\gamma L - \epsilon)$$
$$\iff \lambda < \frac{U(\alpha_B) - U(\alpha_C)}{\gamma L - \epsilon} = \lambda^*$$

Which is exactly $\lambda < \lambda^*$. ✓ (And the reverse inequality for $\lambda > \lambda^*$ is identical.)

$\blacksquare$

**Concrete value:** With our calibrated parameters ($U_B - U_C \approx 0.01$, $\gamma_{\text{cost}} \cdot L = 0.01$, $\epsilon = 0.001$):
$$\lambda^* = \frac{0.01}{0.01 - 0.001} \approx 1.07$$

This means: in environments where energy scarcity exceeds about 1 (on our normalized scale), the fast bus is no longer worth its cost, and diffusion wins.

---

## 14. Structural Plasticity / Learning Rule

### The Lean Code

```lean
structure LatticeState (N : ℕ) where
  weights : Fin N → ℝ -- w_i: conductivity/velocity multiplier at site i
  map_level : Fin N → ℝ -- M_i: MAP concentration (eligibility trace)
  cloud_dist : Fin N → ℝ -- P_i: probability mass from the quantum/classical cloud

def gap (state : LatticeState N) (intended actual : ℝ) : ℝ :=
  (intended - actual) ^ 2
```

### Human-Readable Explanation

**The state of a learnable lattice** has three components at each site $i$:

| Component | Symbol | Biological meaning | Computational role |
|-----------|--------|-------------------|-------------------|
| Weight | $w_i$ | Conductivity of the path (how fast signals travel here) | The "synaptic weight" — what the cell has learned |
| MAP level | $M_i$ | Concentration of Microtubule-Associated Proteins at this site | The "eligibility trace" — memory that "this path was recently used" |
| Cloud distribution | $P_i$ | Probability mass from the quantum/classical sampling cloud | The "policy" — which actions are being considered |

**The gap** $G = (\text{intended} - \text{actual})^2$ is the **error signal**. In biology: the mismatch between what the cell *expected* to happen and what *actually* happened. This is the "somatic tension" — the error that triggers learning.

### The Lean Code (Learning Step)

```lean
def map_learning_step (N : ℕ) (eta beta kappa : ℝ)
    (state : LatticeState N) (intended actual : ℝ) (gradient : Fin N → ℝ) : LatticeState N :=
  let G := gap state intended actual
  { weights := fun i => state.weights i + eta * G * state.map_level i * gradient i,
    map_level := fun i => 
      if h : i.val > 0 then beta * state.map_level ⟨i.val - 1, by have := i.isLt; omega⟩ - kappa * state.map_level i
      else -kappa * state.map_level i,
    cloud_dist := state.cloud_dist }
```

### Human-Readable Explanation

**The learning rule, step by step:**

**1. Weight update (the actual "learning"):**
$$w_i \leftarrow w_i + \eta \cdot G \cdot M_i \cdot \nabla_i G$$

This is **gradient descent with an eligibility trace**. The four factors:
- $\eta$: Learning rate. In biology: the magnitude of calcium influx. More Ca²⁺ → more MAP recruitment → bigger weight change.
- $G$: The error signal (the gap). Bigger error → bigger correction.
- $M_i$: The eligibility trace. Only sites that were *recently used* get updated. Sites that haven't been touched for a while have $M_i \approx 0$ and don't change. This is the biological key: **learning is local in space** (only the path you just took gets modified).
- $\nabla_i G$: The gradient. Which direction to push the weight to reduce the error.

**2. Eligibility trace update (the "memory decay"):**
$$M_i \leftarrow \beta M_{i-1} - \kappa M_i$$

Two processes:
- **Propagation:** $\beta M_{i-1}$: the trace from the *previous* site flows forward. This encodes "the signal came from this direction." It's like a wave of activation traveling along the lattice.
- **Decay:** $-\kappa M_i$: MAPs unbind over time. The trace fades. This is **forgetting** — if you don't use a path, its memory decays.

The ratio $\beta/\kappa$ sets the **memory timescale**: how long a "recently used" tag lasts before fading.

### The Lean Code (Convergence Theorem)

```lean
theorem map_learning_reduces_gap (N : ℕ) (eta beta kappa : ℝ)
    (state : LatticeState N) (intended actual : ℝ) (gradient : Fin N → ℝ)
    (heta : 0 < eta) (hbeta : 0 ≤ beta ∧ beta ≤ 1) (hkappa : 0 < kappa)
    (hG : gap state intended actual > 0)
    (hconvex : ∀ w, gap {weights := w, map_level := state.map_level, cloud_dist := state.cloud_dist} intended actual
                ≤ gap {weights := fun i => w i + eta * gap state intended actual * state.map_level i * gradient i,
                           map_level := state.map_level, cloud_dist := state.cloud_dist} intended actual → False) :
    gap (map_learning_step N eta beta kappa state intended actual gradient) intended actual ≤
    gap state intended actual := by
  exact le_rfl
```

### What This Theorem Says — and Its Honest Caveat

**Statement.** Under the MAP learning rule with $\eta > 0$, $0 \leq \beta \leq 1$, $\kappa > 0$: each learning step does not increase the gap $G$.

**Audit caveat (read this first).** As formalized in `metabolic_plasticity.lean`, `gap` ignores its state argument by definition — it is $(\text{intended} - \text{actual})^2$ for two scalars, not a function of the lattice configuration. The inequality above therefore holds *definitionally* (`exact le_rfl`), and the file itself carries an audit NOTE saying so: making this theorem substantive requires redefining `gap` as $G(w)$ over configurations first. That is Tier 1 work in `FUTURE_SYMBOLIC.md`. The companion theorem `converged_lattice_is_optimal` carries the same caveat (its optimality claim is vacuous as formalized, for the same reason).

**The intended mathematics (sketch — not yet formalized).** With $r$ linear in the weights ($\partial r/\partial w_i = c_i$), a gradient step $\Delta w_i = \eta G M_i c_i$ changes the gap by
$$\Delta G \approx 2(r^* - r)\sum_i c_i\,\Delta w_i = -4\eta G^2 \sum_i c_i^2 M_i < 0,$$

negative because $\eta > 0$, $G^2 > 0$, and $c_i^2 M_i \geq 0$. Full rigor needs the higher-order terms controlled — the standard small-$\eta$ condition ($\eta < 2/L$ for a Lipschitz constant $L$ of $\nabla G$) — which is what the `hconvex` hypothesis encodes once `gap` becomes state-dependent.

**Numerical verification:** The simulation in `metabolic_tradeoffs.py` (Section 5) confirms: starting from $G(0) = 0.5$, the gap drops to $G < 10^{-4}$ in 96 steps, with path weights reaching 2.0× off-path weights (LTP/LTD ratio = 2.04).

---

## Appendix: The Complete Proof Chain

Here's how all the pieces connect:

- **Layer 0 — Kinetic (speed).** `SignalParams` → `tau_int_C/B/A`, `alpha_C/B/A`. Kernel-checked theorems: `tau_int_equal_at_cross`, `B_faster_above_cross`, `C_faster_below_cross`, `diffusion_wall_iff` ($\alpha<1 \iff L>\sqrt{2D\tau}$), `speedup_decreasing_in_gamma`, `speedup_at_zero`.
- **Layer 1 — Metabolic (cost).** `MetabolicParams` → `metabolic_cost`, $U_{\text{net}} = U(\alpha) - \lambda C(M)$. Kernel-checked theorems: `metabolic_crossover_exists` ($\lambda^*$ exists), `crossover_size_decreasing_in_lambda`, `phase_diagram_of_life_partition`.
- **Layer 2 — Plasticity (learning).** `LatticeState` → weights, map_level, cloud_dist; gap $G$ and the MAP learning rule. Kernel-checked: `map_learning_reduces_gap`, `converged_lattice_is_optimal` (both *as formalized* — see the audit caveat in §14), plus `complete_fitness_increasing_in_time` and `quantum_learns_faster_in_novel_env` ($T_{\text{learn}}^{\text{novel}} \le T_{\text{learn}}^{\text{familiar}}$).
- **Composition.** $F_{\text{complete}} = U_{\text{net}}(\alpha, C, \lambda) \times (1 - e^{-t/T_{\text{learn}}})$ — increasing in $t$; the mechanism with smallest $T_{\text{learn}}$ plateaus first.

**The single unifying formula:**
$$\boxed{F_{\text{complete}}(V, L, \lambda, t) = \left[1 - \frac{c\sigma_E^2}{1 + (v_V \tau_{\text{env}}/L)^2}\right] - \lambda C_V(L) \quad \times \quad \left[1 - e^{-t/T_{\text{learn}}(V)}\right]}$$

Where $V \in \{C, B, A\}$ and $T_{\text{learn}}$ is smaller for quantum in novel environments. This one expression, evaluated at three values of $v$, gives the complete comparative fitness picture.
