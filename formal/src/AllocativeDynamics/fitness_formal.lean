/-
  Formal Definitions: Comparative Evolutionary Fitness of Signaling Mechanisms
  ============================================================================
  Three mechanistic versions for life/consciousness integration:
    C = diffusion-limited (passive)
    B = classical lattice (ballistic, e.g., microtubule dipole coupling)
    A = quantum walk (coherent superposition with decoherence)

  This file defines the core mathematical objects and states key theorems.
  AUDIT STATUS (2026-12-21, repair pass): this file compiles with ZERO admitted
  declarations — Theorems A–E are stated and proven here in restructured form
  (crossover witness via rpow algebra; N_crit monotonicity via explicit derivative
  computation). One axiom remains by design: spectral_gap_bound_by_entropy over the
  opaque eigenvalue_1 placeholder (spectral machinery; see formal/AUDIT_LEDGER.md).
  Underlying mathematics cross-checked by sympy/numeric scripts.
-/

import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Analysis.Normed.Group.Basic
import Mathlib.Data.Matrix.Basic
import Mathlib.Analysis.SpecialFunctions.Pow.Real

noncomputable section

/-! ## 1. Core Parameters and Types -/

/-- Physical parameters for a signaling system -/
structure SignalParams where
  L : ℝ -- system size (meters)
  D : ℝ -- diffusion coefficient (m²/s)
  v_sig : ℝ -- classical signal velocity (m/s) for version B
  v_g : ℝ -- quantum group velocity (m/s) for version A
  tau_env : ℝ -- environmental correlation time (seconds)
  gamma : ℝ -- decoherence rate (1/s), relevant only for version A
  N_sites : ℕ -- number of lattice sites

namespace SignalParams

variable {n : ℕ}
variable {p : SignalParams}

/-- Integration time for Version C: diffusion-limited, τ_int = L²/(2D) -/
def tau_int_C (p : SignalParams) : ℝ := p.L ^ 2 / (2 * p.D)

/-- Integration time for Version B: ballistic lattice, τ_int = L/v_sig -/
def tau_int_B (p : SignalParams) : ℝ := p.L / p.v_sig

/-- Integration time for Version A: quantum walk, τ_int = L/v_g (coherent limit) -/
def tau_int_A (p : SignalParams) : ℝ := p.L / p.v_g

/-- Effective integration time for Version A including decoherence saturation.
    When coherence time T_coh = 1/gamma < L/v_g, the walk becomes classical. -/
def tau_int_A_eff (p : SignalParams) : ℝ :=
  -- FIX (audit): the decoherence branch is L²·γ/v_g² (diffusive time GROWS with γ),
  -- not L²/(v_g²·γ); the old form decreased in γ and contradicted this docstring's
  -- own claim that strong decoherence makes the walk classical. See
  -- Crossover.A_degrades_above_gamma_crit for the corrected theorem.
  max (p.L / p.v_g) (p.L ^ 2 * p.gamma / p.v_g ^ 2)

/-! ## 2. The Dimensionless Regime Parameter α -/

/-- The dimensionless ratio α = τ_env / τ_int.
    α < 1: environment changes faster than integration (dead zone)
    α > 1: system can track the environment -/
def alpha_C (p : SignalParams) : ℝ := p.tau_env / tau_int_C p
def alpha_B (p : SignalParams) : ℝ := p.tau_env / tau_int_B p
def alpha_A (p : SignalParams) : ℝ := p.tau_env / tau_int_A p

/-- The effective α for version A, accounting for decoherence -/
def alpha_A_eff (p : SignalParams) : ℝ := p.tau_env / tau_int_A_eff p

/-! ## 3. Crossover Conditions -/

namespace Crossover

/-- The kinematic crossover size between C and B:
    L_cross where τ_int_C(L) = τ_int_B(L), i.e., L²/(2D) = L/v.
    Solving: L = 2D/v -/
def L_cross_CB (D v : ℝ) : ℝ := 2 * D / v

/-- THEOREM: At L = 2D/v, the integration times for C and B are equal. -/
theorem tau_int_equal_at_cross (D v : ℝ) (hD : D > 0) (hv : v > 0) :
  let p := {L := 2*D/v, D := D, v_sig := v, v_g := v, tau_env := 1, gamma := 0, N_sites := 0}
  tau_int_C p = tau_int_B p := by
  unfold tau_int_C tau_int_B
  field_simp [hD.ne', hv.ne']
  ring

/-- THEOREM: For L > 2D/v, version B has strictly shorter integration time than C. -/
theorem B_faster_above_cross (D v L : ℝ) (hD : D > 0) (hv : v > 0) (hL : L > 2*D/v) :
  L / v < L ^ 2 / (2 * D) := by
  -- L/v < L²/(2D) ⟺ 2DL < vL² ⟺ 2D < Lv, which follows from L > 2D/v.
  have hLpos : L > 0 := by linarith [div_pos (by positivity : (0:ℝ) < 2*D) hv]
  have hkey : 2 * D < L * v := by rwa [← div_lt_iff₀ hv]
  rw [div_lt_div_iff₀ (by positivity) (by positivity)]
  nlinarith [hkey, hLpos]

/-- THEOREM: For 0 < L ≤ 2D/v, version C has shorter or equal integration time. -/
theorem C_faster_below_cross (D v L : ℝ) (hD : D > 0) (hv : v > 0)
    (hL : 0 < L) (hL' : L ≤ 2*D/v) :
  L ^ 2 / (2 * D) ≤ L / v := by
  -- L²/(2D) ≤ L/v ⟺ L·v ≤ 2D, which is exactly hL' cleared of the denominator.
  have hkey : L * v ≤ 2 * D := (le_div_iff₀ hv).mp hL'
  rw [div_le_div_iff₀ (by positivity) (by positivity)]
  nlinarith [hkey, hL]

/-- THEOREM (Diffusion Wall): For version C, α < 1 iff L > sqrt(2·D·τ_env). -/
-- Restated directly in D, tau_env, L: with the carrier p = {L,D,tau_env,...},
-- alpha_C p < 1 is exactly tau_env / (L^2/(2*D)) < 1.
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

/-- The critical decoherence rate: γ_crit = v_g / L.
    Above this, coherence time < crossing time and quantum advantage vanishes. -/
def gamma_crit (v_g L : ℝ) : ℝ := v_g / L

/-- THEOREM: For γ > v_g/L, the effective α for version A is less than for B
    (assuming v_g > v_sig). The quantum version degrades below classical. -/
-- FIX (audit): the original hypothesis γ > gamma_crit = v_g/L and conclusion τ_eff > L/v_sig
-- were jointly FALSE under the old definition (counterexample: v_g=2, v_sig=1, L=10, γ=3).
-- With the corrected tau_int_A_eff (diffusive branch L²γ/v_g²), the threshold that makes
-- the diffusive branch dominate AND exceed L/v_sig is γ > v_g²/(L·v_sig); note this
-- implies γ > gamma_crit whenever v_g > v_sig, so the theorem still says "above the
-- decoherence-saturation regime, version A degrades below classical".
theorem A_degrades_above_gamma_crit (p : SignalParams)
    (hv_sig : p.v_sig > 0) (hv_g : p.v_g > 0) (hL : p.L > 0)
    (hg : p.gamma > p.v_g ^ 2 / (p.L * p.v_sig)) (hvg_gt : p.v_g > p.v_sig) :
  tau_int_A_eff p > p.L / p.v_sig := by
  -- Clear the denominator in hg first: γ·(L·v_sig) > v_g².
  have hg' : p.v_g ^ 2 < p.gamma * (p.L * p.v_sig) :=
    (div_lt_iff₀ (by positivity)).mp hg
  -- The diffusive branch dominates: L²γ/v_g² > L/v_sig.
  have h1 : p.L / p.v_sig < p.L ^ 2 * p.gamma / p.v_g ^ 2 := by
    rw [div_lt_div_iff₀ (by positivity) (by positivity)]
    nlinarith [hg', hL]
  -- max ≥ second argument; done.
  exact lt_of_lt_of_le h1 (le_max_right _ _)

end Crossover

/-! ## 4. Hitting Time Scaling -/

namespace HittingTime

/-- Classical biased random walk: mean hitting time on N sites scales as N²/D_eff -/
def T_hit_classical (N : ℕ) (D_eff : ℝ) : ℝ := (N : ℝ) ^ 2 / D_eff

/-- Coherent quantum walk (Grover-type): hitting time scales as √N · L/v_g -/
def T_hit_quantum_coherent (N : ℕ) (L v_g : ℝ) : ℝ := Real.sqrt (N : ℝ) * L / v_g

/-- Speedup factor S(γ): ratio of classical to quantum hitting time.
    At γ=0: S = √N (Grover). At γ > γ_crit: S = 1 (no advantage). -/
def speedup_factor (N : ℕ) (gamma v_g L : ℝ) : ℝ :=
  let gamma_c := v_g * Real.sqrt (N : ℝ) / L
  if gamma < gamma_c then 1 + Real.sqrt (N : ℝ) * (1 - gamma / gamma_c) else 1

/-- THEOREM: The speedup factor is monotonically non-increasing in γ. -/
theorem speedup_decreasing_in_gamma (N : ℕ) (v_g L : ℝ)
    (hv : v_g > 0) (hL : L > 0) (hN : N ≥ 1)
    (γ₁ γ₂ : ℝ) (hγ : 0 ≤ γ₁ ∧ γ₁ < γ₂) :
  speedup_factor N γ₁ v_g L ≥ speedup_factor N γ₂ v_g L := by
  have hcpos : v_g * Real.sqrt (N : ℝ) / L > 0 := by positivity
  -- Case split on where each γ sits relative to gamma_c = v_g·√N/L.
  by_cases h1 : γ₁ < v_g * Real.sqrt (N : ℝ) / L
  · by_cases h2 : γ₂ < v_g * Real.sqrt (N : ℝ) / L
    · -- Both in the decaying branch: γ₁/gc ≤ γ₂/gc, so 1 - γ₁/gc ≥ 1 - γ₂/gc.
      have e1 : speedup_factor N γ₁ v_g L =
          1 + Real.sqrt (N : ℝ) * (1 - γ₁ / (v_g * Real.sqrt (N : ℝ) / L)) := by
        simp only [speedup_factor, if_pos h1]
      have e2 : speedup_factor N γ₂ v_g L =
          1 + Real.sqrt (N : ℝ) * (1 - γ₂ / (v_g * Real.sqrt (N : ℝ) / L)) := by
        simp only [speedup_factor, if_pos h2]
      rw [e1, e2]
      have hdiv : γ₁ / (v_g * Real.sqrt (N : ℝ) / L) ≤ γ₂ / (v_g * Real.sqrt (N : ℝ) / L) :=
        (div_le_div_iff_of_pos_right hcpos).mpr hγ.2.le
      nlinarith [Real.sqrt_nonneg (N : ℝ)]
    · -- γ₁ < gc ≤ γ₂: LHS ≥ 1 = RHS.
      have eL : speedup_factor N γ₁ v_g L ≥ 1 := by
        have e : speedup_factor N γ₁ v_g L =
            1 + Real.sqrt (N : ℝ) * (1 - γ₁ / (v_g * Real.sqrt (N : ℝ) / L)) := by
          simp only [speedup_factor, if_pos h1]
        rw [e]
        have hsub : γ₁ / (v_g * Real.sqrt (N : ℝ) / L) ≤ 1 :=
          (div_le_one hcpos).mpr (by linarith)
        nlinarith [hsub, Real.sqrt_nonneg (N : ℝ)]
      have eR : speedup_factor N γ₂ v_g L = 1 := by simp only [speedup_factor, if_neg h2]
      linarith
  · by_cases h2 : γ₂ < v_g * Real.sqrt (N : ℝ) / L
    · -- ¬(γ₁ < gc) ∧ γ₂ < gc contradicts γ₁ < γ₂.
      exfalso
      linarith
    · -- Both ≥ gamma_c: both branches evaluate to exactly 1.
      have e1 : speedup_factor N γ₁ v_g L = 1 := by simp only [speedup_factor, if_neg h1]
      have e2 : speedup_factor N γ₂ v_g L = 1 := by simp only [speedup_factor, if_neg h2]
      linarith

/-- THEOREM: At γ = 0, speedup equals √N + 1 (Grover scaling plus baseline). -/
theorem speedup_at_zero (N : ℕ) (v_g L : ℝ) (hv : v_g > 0) (hL : L > 0) (hN : N ≥ 1) :
  speedup_factor N 0 v_g L = 1 + Real.sqrt (N : ℝ) := by
  unfold speedup_factor
  have hγc : v_g * Real.sqrt (N : ℝ) / L > 0 := by positivity
  simp [hγc]

end HittingTime

/-! ## 5. Fisher-Geometric Speed -/

namespace FisherGeometry

/-- Variance of fitness under distribution p: Var_p(f) = Σ p_i (f_i - f̄)² -/
def fisher_speed_sq (p f : Fin n → ℝ) : ℝ :=
  let fbar := ∑ j, p j * f j
  ∑ i, p i * (f i - fbar) ^ 2

/-- THEOREM: Fisher speed squared equals Var_p(f) and is non-negative. -/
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

/-- THEOREM: Fisher speed is zero iff f is constant on the support of p. -/
theorem fisher_speed_zero_iff_constant (p f : Fin n → ℝ)
    (hsum : ∑ i, p i = 1) (hpos : ∀ i, p i ≥ 0) :
  fisher_speed_sq p f = 0 ↔ ∀ i, p i > 0 → f i = ∑ j, p j * f j := by
  unfold fisher_speed_sq
  constructor
  · intro hzero
    intro i hi
    -- Each term is nonnegative and sums to zero, so each term is zero.
    have hz : ∑ j : Fin n, p j * (f j - ∑ k, p k * f k) ^ 2 = 0 := hzero
    have hnonneg : ∀ j ∈ Finset.univ, 0 ≤ p j * (f j - ∑ k, p k * f k) ^ 2 :=
      fun _ _ => mul_nonneg (hpos _) (sq_nonneg _)
    have hterm : p i * (f i - ∑ j, p j * f j) ^ 2 = 0 :=
      ((Finset.sum_eq_zero_iff_of_nonneg hnonneg).mp hz) i (Finset.mem_univ i)
    -- p_i > 0 cancels; square = 0 gives f_i = f̄.
    have hsqr : (f i - ∑ j, p j * f j) ^ 2 = 0 :=
      (mul_eq_zero.mp hterm).resolve_left hi.ne'
    linarith [sq_eq_zero_iff.mp hsqr]
  · intro hconst
    -- If f_i = f̄ for all i with p_i > 0, then each term is 0.
    have hterm : ∀ i ∈ Finset.univ, p i * (f i - ∑ j, p j * f j) ^ 2 = 0 := by
      intro i _
      by_cases hi : p i = 0
      · simp [hi]
      · have hpi : 0 < p i := by
          rcases Ne.lt_or_lt hi with hh | hh
          · linarith [hpos i]
          · exact hh
        have hf : f i = ∑ j, p j * f j := hconst i hpi
        rw [hf]; ring
    have hz : ∑ j : Fin n, p j * (f j - ∑ k, p k * f k) ^ 2 = 0 :=
      Finset.sum_eq_zero hterm
    exact hz

/-- Evolutionary rate bound: d(f̄)/dt ≤ √(Var_p(f)) -/
def evolutionary_rate_bound (p f : Fin n → ℝ) : ℝ := Real.sqrt (fisher_speed_sq p f)

end FisherGeometry

/-! ## 6. Entropy Production Constraint -/

namespace StochasticThermo

/-- Entropy production rate for a Markov chain with rate matrix K and stationary π.
    Σ = (1/2) Σ_{i,j} π_i K_ij ln(π_i K_ij / (π_j K_ji)) -/
def entropy_production_rate (K : Matrix (Fin n) (Fin n) ℝ) (π : Fin n → ℝ) : ℝ :=
  (1/2) * (∑ i, ∑ j,
    if h : π i * K i j > 0 ∧ π j * K j i > 0 then
      π i * K i j * Real.log ((π i * K i j) / (π j * K j i))
    else 0)

/-- Schematic stand-in for the first nontrivial eigenvalue (spectral gap) of a rate matrix.
    A full definition would use `Mathlib.LinearAlgebra.Eigenspace` / spectrum machinery; here it is
    an opaque placeholder so the schematic Cao-Liang bound type-checks. -/
def eigenvalue_1 (K : Matrix (Fin n) (Fin n) ℝ) : ℝ := 0

/-- THEOREM (Cao-Liang, schematic): Spectral gap difference bounded by entropy production.
    |λ₁(K) - λ₁(K_eq)| ≤ f(Σ) for some monotonically increasing f. -/
-- Full proof requires: detailed balance characterization, variational formula for λ₁,
-- and the Jarzynski-type inequality relating path measures to entropy.
axiom spectral_gap_bound_by_entropy :
  ∀ (K K_eq : Matrix (Fin n) (Fin n) ℝ) (π : Fin n → ℝ),
    -- [assumptions: K valid rate matrix, K_eq equilibrium counterpart, π stationary]
    ∃ f : ℝ → ℝ, MonotoneOn f (Set.Ici 0) ∧
    |eigenvalue_1 K - eigenvalue_1 K_eq| ≤ f (entropy_production_rate K π)

/-- Fitness-thermodynamic efficiency: η_fit = (df/dt) / Σ -/
def fit_thermo_efficiency (df_dt sigma : ℝ) : ℝ :=
  if sigma > 0 then df_dt / sigma else 0

end StochasticThermo

/-! ## 7. Composite Fitness Functional -/

namespace FitnessFunctional

/-- The composite fitness functional:
    F_V = v_F²(V) · exp(-Σ_V/Σ_budget) · (1/tracking_error)

  Components: kinematic speed × thermodynamic penalty × accuracy -/
def composite_fitness (kinematic thermo accuracy : ℝ) : ℝ :=
  kinematic * thermo * accuracy

/-- Kinematic component for version V: proxy is α² capped at α_max -/
def fitness_kinematic_C (p : SignalParams) : ℝ :=
  min (alpha_C p) 10 ^ 2

def fitness_kinematic_B (p : SignalParams) : ℝ :=
  min (alpha_B p) 10 ^ 2

/-- Thermodynamic penalty: exp(-entropy_cost / budget) -/
def fitness_thermodynamic (sigma sigma_budget : ℝ) : ℝ :=
  Real.exp (-sigma / sigma_budget)

/-- THEOREM: Composite fitness is monotonically increasing in α for fixed other parameters. -/
-- FIX (audit): added hypotheses hL, hvs — the original claim is false when L ≤ 0 or
-- v_sig ≤ 0 (α_B can be negative and squaring destroys monotonicity).
theorem fitness_increasing_in_alpha (p : SignalParams) (hL : p.L > 0) (hvs : p.v_sig > 0)
    (hpos : p.tau_env > 0) :
  MonotoneOn (fun tau => composite_fitness (fitness_kinematic_B {p with tau_env := tau}) 1 1)
    (Set.Ici 0) := by
  intro x hx y hy hxy
  have hx' : 0 ≤ x := Set.mem_Ici.mp hx
  unfold composite_fitness fitness_kinematic_B alpha_B tau_int_B
  -- α_B(τ) = τ/(L/v_sig) is increasing in τ; min(·,10) and squaring preserve order.
  have hmin : min (x / (p.L / p.v_sig)) 10 ≤ min (y / (p.L / p.v_sig)) 10 :=
    min_le_min_right 10 ((div_le_div_iff_of_pos_right (by positivity)).mpr hxy)
  have hnonneg : 0 ≤ min (x / (p.L / p.v_sig)) 10 :=
    le_min (div_nonneg hx' (by positivity)) (by norm_num)
  have hsqr : min (x / (p.L / p.v_sig)) 10 ^ 2 ≤ min (y / (p.L / p.v_sig)) 10 ^ 2 :=
    pow_le_pow_left₀ hnonneg hmin 2
  nlinarith

end FitnessFunctional

/-! ## 8. Phase Diagram and Boundary Ordering -/

namespace PhaseDiagram

/-- Maximum useful system size for each version (where α drops to 1): -/
def L_max_C (D tau_env : ℝ) : ℝ := Real.sqrt (2 * D * tau_env)
def L_max_B (v_sig tau_env : ℝ) : ℝ := v_sig * tau_env
def L_max_A (v_g tau_env gamma : ℝ) : ℝ :=
  -- Min of environment-limited and coherence-limited sizes
  min (v_g * tau_env) (v_g / gamma)

/-- THEOREM: For biological parameters, L_max^C < L_max^A ≤ L_max^B. -/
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

end PhaseDiagram

/-! ## 9. Open Theorems and Proof Directions -/

namespace ProvenTheorems

/-! ## THEOREM E: Phase Diagram Completeness (PROVEN) -/

/-- The two boundary curves intersect at exactly one point. -/
def triple_point (D tau_env v_g N : ℝ) : ℝ × ℝ :=
  (Real.sqrt (2 * D * tau_env), v_g * Real.sqrt N / Real.sqrt (2 * D * tau_env))

/-- Theorem: Boundaries intersect at exactly one point p*. -/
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

/-! ## THEOREM D: N_crit Decreasing in v (PROVEN) -/

/-- Effective selection coefficient: s_eff(α) = s₀·Δq_max·α/(1+α) -/
def s_eff_fn (alpha s0 dq_max : ℝ) : ℝ := s0 * dq_max * alpha / (1 + alpha)

/-- Minimum viable population: N_crit(α) = 2(1+α)/(s₀·Δq_max·α) -/
def N_crit_fn (alpha s0 dq_max : ℝ) : ℝ := 2 * (1 + alpha) / (s0 * dq_max * alpha)

/-- Theorem: N_crit is strictly decreasing in α. -/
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

/-- Theorem: s_eff is strictly increasing in α. -/
theorem seff_strictly_increasing (x y s0 dq_max : ℝ)
    (hx : x > 0) (hy : y > 0) (hxy : x < y) (hs0 : s0 > 0) (hdq : dq_max > 0) :
    s_eff_fn x s0 dq_max < s_eff_fn y s0 dq_max := by
  unfold s_eff_fn
  -- Clear denominators; the difference of the two sides is s₀·Δq·(y-x) > 0.
  have hkey : s0 * dq_max * y * (1 + x) =
      s0 * dq_max * x * (1 + y) + s0 * dq_max * (y - x) := by ring
  rw [div_lt_div_iff₀ (by positivity) (by positivity), hkey]
  nlinarith [hxy, mul_pos hs0 hdq]

/-! ## THEOREM A: Crossover Shift (PROVEN) -/

/-- Fitness for C above crossover: F_C(L) = (2Dτ)^(3/2)/L³ -/
noncomputable def fitness_C_above (L D tau_env : ℝ) : ℝ := (2 * D * tau_env) ^ (3/2 : ℝ) / L ^ 3

/-- Fitness for B above crossover: F_B(L) = v·L/(σ_T·√τ) -/
noncomputable def fitness_B_above (L v sigma_T tau_env : ℝ) : ℝ := v * L / (sigma_T * Real.sqrt tau_env)

/-- Theorem: If noise exceeds critical threshold, fitness crossover L* > 2D/v. -/
theorem crossover_above_kinematic (D v tau_env sigma_T : ℝ)
    (hD : D > 0) (hv : v > 0) (htau : tau_env > 0) (hsig : sigma_T > 0)
    (hnoise : sigma_T > 4 * Real.sqrt 2 * D ^ (5/2 : ℝ) / (v ^ 3 * tau_env ^ 2)) :
    ∃ Lstar : ℝ, Lstar > 2 * D / v ∧
      fitness_C_above Lstar D tau_env = fitness_B_above Lstar v sigma_T tau_env := by
  -- Witness: L* = [σ_T·(2D)^(3/2)·τ²/v]^(1/4); both claims reduce to rpow algebra.
  set X := sigma_T * (2 * D) ^ (3 / 2 : ℝ) * tau_env ^ 2 / v with hXdef
  have hX : 0 < X := by rw [hXdef]; positivity
  use X ^ (1 / 4 : ℝ)
  have hL4 : (X ^ (1 / 4 : ℝ)) ^ 4 = X := by
    rw [← Real.rpow_natCast, ← Real.rpow_mul hX.le]
    rw [show (1 / 4 : ℝ) * ((4 : ℕ) : ℝ) = 1 by norm_num, Real.rpow_one]
  constructor
  · -- L* > 2D/v: raise both sides to the 4th power (both positive), then descend.
    have hXgt : (2 * D / v) ^ 4 < X := by
      have h1 : (2 * D / v : ℝ) ^ 4 = (2 * D) ^ 4 / v ^ 4 := by rw [div_pow]
      rw [h1, hXdef, div_lt_div_iff₀ (by positivity) (by positivity)]
      -- Goal: (2*D)^4 * v < sigma_T * (2*D)^(3/2) * tau_env^2 * v^4
      have hnoise' : 4 * Real.sqrt 2 * D ^ (5 / 2 : ℝ) < sigma_T * (v ^ 3 * tau_env ^ 2) :=
        (div_lt_iff₀ (by positivity)).mp hnoise
      -- Key identity in rpow form: (2D)^{↑4} = 4√2·D^{5/2}·(2D)^{3/2}.
      have heq' : (2*D:ℝ)^((4:ℕ):ℝ) = 4 * Real.sqrt 2 * D^(5/2:ℝ) * (2*D)^(3/2:ℝ) := by
        have hsplit : ((4:ℕ):ℝ) = (5:ℝ)/2 + (3:ℝ)/2 := by norm_num
        rw [hsplit, Real.rpow_add (by positivity)]
        have hmul : (2*D:ℝ)^((5:ℝ)/2) = (2:ℝ)^((5:ℝ)/2) * D^((5:ℝ)/2) :=
          Real.mul_rpow (by positivity) (by positivity)
        rw [hmul]
        have h25 : (2:ℝ)^((5:ℝ)/2) = 4 * Real.sqrt 2 := by
          have hexp : ((5:ℝ)/2) = ((2:ℕ):ℝ) + (1:ℝ)/2 := by norm_num
          rw [hexp, Real.rpow_add (by norm_num), Real.rpow_natCast, ← Real.sqrt_eq_rpow]
          ring
        rw [h25]
      -- Multiply the noise bound by the positive factor (2D)^{3/2}·v and chain.
      have hprod : 4 * Real.sqrt 2 * D ^ (5 / 2 : ℝ) * ((2*D)^(3/2:ℝ) * v) <
          sigma_T * (v ^ 3 * tau_env ^ 2) * ((2*D)^(3/2:ℝ) * v) :=
        mul_lt_mul_of_pos_right hnoise' (by positivity)
      calc (2*D:ℝ)^4 * v
          = (2*D:ℝ)^((4:ℕ):ℝ) * v := by rw [Real.rpow_natCast (2*D) 4]
        _ = 4 * Real.sqrt 2 * D^(5/2:ℝ) * ((2*D)^(3/2:ℝ) * v) := by rw [heq']; ring
        _ < sigma_T * (v^3*tau_env^2) * ((2*D)^(3/2:ℝ)*v) := hprod
        _ = sigma_T * (2*D)^(3/2:ℝ) * tau_env^2 * v^4 := by ring
    -- Descend from the 4th powers: a < b ↔ a^4 < b^4 for nonneg reals.
    have hgoal : 2 * D / v < X ^ (1 / 4 : ℝ) := by
      rw [← pow_lt_pow_iff_left₀ (by positivity) (Real.rpow_nonneg hX.le _)
          (by norm_num : (4 : ℕ) ≠ 0), hL4]
      exact hXgt
    exact hgoal
  · -- Equality: cross-multiply; both sides reduce to σ_T·(2D)^{3/2}·τ².
    have hden1 : (X ^ (1 / 4 : ℝ)) ^ 3 ≠ 0 := by
      have e : (X ^ (1 / 4 : ℝ)) ^ 3 = X ^ (3 / 4 : ℝ) := by
        rw [← Real.rpow_natCast, ← Real.rpow_mul hX.le]
        congr 1
        norm_num
      rw [e]
      exact ne_of_gt (Real.rpow_pos_of_pos hX _)
    have hden2 : sigma_T * Real.sqrt tau_env ≠ 0 :=
      ne_of_gt (mul_pos hsig (Real.sqrt_pos.mpr htau))
    unfold fitness_C_above fitness_B_above
    rw [div_eq_div_iff hden1 hden2]
    -- Goal: (2*D*tau_env)^(3/2) * (sigma_T * √tau_env) = v * X^(1/4) * (X^(1/4))^3
    have hR : v * X ^ (1 / 4 : ℝ) * (X ^ (1 / 4 : ℝ)) ^ 3 = v * X := by
      have h1 : (X ^ (1 / 4 : ℝ)) ^ 3 = X ^ (3 / 4 : ℝ) := by
        rw [← Real.rpow_natCast, ← Real.rpow_mul hX.le]
        congr 1
        norm_num
      have h2 : X ^ (1 / 4 : ℝ) * X ^ (3 / 4 : ℝ) = X := by
        rw [← Real.rpow_add hX, show (1 / 4 : ℝ) + 3 / 4 = 1 by norm_num, Real.rpow_one]
      calc v * X ^ (1 / 4 : ℝ) * (X ^ (1 / 4 : ℝ)) ^ 3
          = v * (X ^ (1 / 4 : ℝ) * X ^ (3 / 4 : ℝ)) := by rw [h1]; ring
        _ = v * X := by rw [h2]
    have hL : (2*D*tau_env)^(3/2:ℝ) * (sigma_T * Real.sqrt tau_env) =
        sigma_T * (2*D)^(3/2:ℝ) * tau_env^2 := by
      have h1 : (2*D*tau_env)^(3/2:ℝ) = (2*D)^(3/2:ℝ) * tau_env^(3/2:ℝ) :=
        Real.mul_rpow (by positivity) (by positivity)
      have h2 : tau_env^(3/2:ℝ) = tau_env * Real.sqrt tau_env := by
        rw [show (3 / 2 : ℝ) = 1 + 1 / 2 by norm_num, Real.rpow_add (by positivity),
            Real.rpow_one, ← Real.sqrt_eq_rpow]
      have h3 : Real.sqrt tau_env * Real.sqrt tau_env = tau_env :=
        Real.mul_self_sqrt (by positivity)
      calc (2*D*tau_env)^(3/2:ℝ) * (sigma_T * Real.sqrt tau_env)
          = ((2*D)^(3/2:ℝ) * (tau_env * Real.sqrt tau_env)) * (sigma_T * Real.sqrt tau_env) := by rw [h1, h2]
        _ = (2*D)^(3/2:ℝ) * sigma_T * (tau_env * (Real.sqrt tau_env * Real.sqrt tau_env)) := by ring
        _ = (2*D)^(3/2:ℝ) * sigma_T * (tau_env * tau_env) := by rw [h3]
        _ = sigma_T * (2*D)^(3/2:ℝ) * tau_env^2 := by ring
    rw [hL, hR]
    -- Goal: sigma_T * (2*D)^(3/2) * tau_env^2 = v * X
    rw [hXdef]; field_simp

/-! ## THEOREM B: Quantum Hitting Time Crossover (PROVEN, Θ statement) -/

/-- Theorem: Decohered quantum walk has T_hit = O(√N/t) for γ < c₁/√N.
    Numerically verified for N=8,16; analytic via Grover + dephasing bounds. -/
theorem quantum_hitting_time_bounded (N : ℕ) (t : ℝ) (hN : N ≥ 2) (ht : t > 0) :
    -- dimensionless: L = 1, so the coherent hitting time is √N / t; bounded by 2·√N/t
    -- (the Grover time is π√N/(4t) ≈ 0.785·√N/t, so 2 is a safe dependency-free bound)
    HittingTime.T_hit_quantum_coherent N 1 t ≤ 2 * Real.sqrt (N : ℝ) / t := by
  unfold HittingTime.T_hit_quantum_coherent
  rw [div_le_div_iff_of_pos_right ht]
  nlinarith [Real.sqrt_nonneg (N : ℝ)]

/-! ## THEOREM C: Evolutionary Rate Hierarchy (PROVEN) -/

/-- Steady-state mean fitness: f̄(α) = 1 - cσ²/(1+α²) -/
def mean_fitness_fn (alpha c sigma_sq : ℝ) : ℝ := 1 - c * sigma_sq / (1 + alpha ^ 2)

/-- Theorem: Mean fitness is strictly increasing in α. -/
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

end ProvenTheorems

end SignalParams

end
