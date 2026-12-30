/-
  Nesting Taxonomy: integer-level timescale algebra and first-passage walls.

  This module ports the exploratory Python checks in formal/nesting_type_framework.py
  into Lean. It proves:
    A. alpha_uniform_mismatch_formula -- uniform loop/env ratio mismatch cancels at every level.
    B. alpha_first_passage_floor_spec -- W1 critical depth for constant m < 1 is floor(T)+1.
    C. kappa_quality_wall_floor_spec -- W2 quality-wall depth for exponential kappa growth.
    F. variable_ratio_product + alpha_log_drift_additive -- per-edge mismatch products telescope
       and log drifts are additive (variable-ratio nesting).
    G. geometric_backward_passage_floor_spec -- first failing level below cell 0 for q > 1.

  The hierarchy coordinate is an integer: negative levels are subcellular modules,
  level 0 is the cell/neuron, positive levels are supracellular nesting levels.
-/
import Mathlib.Data.Real.Basic
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Algebra.BigOperators.Group.Finset

namespace NestingTaxonomy

/-- The dimensionless first-passage threshold for a constant per-level mismatch m < 1:
    alpha_n = alpha0 * m^n, so the loop stops when n > log(alpha0)/log(1/m). -/
noncomputable def alpha_first_passage_threshold (alpha0 m : ℝ) : ℝ :=
  Real.log alpha0 / Real.log (m⁻¹)

/-- The dimensionless first-passage threshold for exponential conditioning growth:
    kappa_n = kappa0 * exp(gamma*n), so the quality wall is hit when n > T. -/
noncomputable def kappa_quality_wall_threshold (kappa0 kappacrit gamma : ℝ) : ℝ :=
  (Real.log kappacrit - Real.log kappa0) / gamma

/-- Integer-arithmetic bridge between strict real-threshold passage and the discrete nesting depth formula. -/
lemma floor_add_one_le_iff_lt {T : ℝ} {z : ℤ} :
    Int.floor T + 1 ≤ z ↔ T < (z : ℝ) := by
  constructor
  · intro hgoal; have hlt : T < (Int.floor T : ℝ) + 1 := Int.lt_floor_add_one T
    have hgreal : (Int.floor T : ℝ) + 1 ≤ (z : ℝ) := by exact_mod_cast hgoal
    linarith [hlt, hgreal]
  · intro hz; by_contra hnot; have hle : z ≤ Int.floor T := by omega
    have hreal : (z : ℝ) ≤ (Int.floor T : ℝ) := by exact_mod_cast hle
    linarith [Int.floor_le T, hz]

/-- Log comparison helpers for positive reals (same order as Real.log_lt_log_iff). -/
lemma lt_iff_log_lt {x y : ℝ} (hx : 0 < x) (hy : 0 < y) :
    x < y ↔ Real.log x < Real.log y :=
  (Real.log_lt_log_iff hx hy).symm

lemma gt_iff_log_gt {x y : ℝ} (hx : 0 < x) (hy : 0 < y) :
    x > y ↔ Real.log x > Real.log y :=
  (Real.log_lt_log_iff hy hx).symm

/-- A. Uniform mismatch formula, including negative integer levels.
    If level n has loop time tau0*r^n and env time env0*s^n with r,s>0, then the regime
    parameter is alpha0*(s/r)^n; i.e. the k^n factors cancel exactly as in U3.1. -/
theorem alpha_uniform_mismatch_formula {tau0 env0 r s : ℝ} (n : ℤ)
    (hne_tau0 : tau0 ≠ 0) (hr : 0 < r) (_hs : 0 < s) :
    (env0 * s ^ n) / (tau0 * r ^ n) = (env0 / tau0) * ((s / r) ^ n) := by
  have hrn : r ^ n ≠ 0 := zpow_ne_zero _ hr.ne'
  rw [div_zpow s r n]
  field_simp [hne_tau0, hrn]
  try ring

/-- B. W1 critical depth for constant per-level mismatch m < 1.
    The first integer level at which alpha_n < 1 is exactly floor(T)+1, with T the
    log-threshold above. Equivalently, a natural-number level k fails iff this closed form <= k. -/
theorem alpha_first_passage_floor_spec {alpha0 m : ℝ} (hα : 1 < alpha0)
    (hm : 0 < m ∧ m < 1) :
    ∀ k : ℕ,
      alpha0 * m ^ (k : ℤ) < 1 ↔
        Int.floor (alpha_first_passage_threshold alpha0 m) + 1 ≤ (k : ℤ) := by
  intro k
  have hm0 : 0 < m := hm.left
  have hαpos : 0 < alpha0 := by linarith [hα]
  set T := alpha_first_passage_threshold alpha0 m with hTdef
  have hxpos : 0 < alpha0 * m ^ (k : ℤ) := mul_pos hαpos (zpow_pos hm0 _)
  rw [lt_iff_log_lt hxpos (by norm_num : (0 : ℝ) < 1),
      Real.log_mul (ne_of_gt hαpos) (ne_of_gt (zpow_pos hm0 _)),
      Real.log_zpow m (k : ℤ), Real.log_one]
  have hlogm_neg : Real.log m < 0 := by
    rw [← Real.log_one]; exact Real.log_lt_log hm0 (by linarith)
  set c := -Real.log m with hcdef
  have hcpos : 0 < c := neg_pos.mpr hlogm_neg
  have ht_eq : T = Real.log alpha0 / c := by
    rw [hTdef, alpha_first_passage_threshold, Real.log_inv, ← hcdef]
  have hmain :
      Real.log alpha0 + ((k : ℤ) : ℝ) * Real.log m < 0 ↔ T < ((k : ℤ) : ℝ) := by
    rw [ht_eq, show Real.log m = -c by linarith [hcdef], mul_neg, div_lt_iff₀ hcpos]
    constructor <;> intro h <;> linarith
  rw [hmain]
  exact (floor_add_one_le_iff_lt).symm

/-- C. W2 quality-wall depth for exponential conditioning growth.
    If kappa_n = kappa0*exp(gamma*n) with gamma>0 and kappa0<kappacrit, then the first integer
    level whose condition number exceeds kappacrit is exactly floor(T)+1. -/
theorem kappa_quality_wall_floor_spec {kappa0 kappacrit gamma : ℝ}
    (hk0 : 0 < kappa0) (hkc : kappa0 < kappacrit) (hg : 0 < gamma) :
    ∀ k : ℕ,
      kappa0 * Real.exp (gamma * (((k : ℤ) : ℝ))) > kappacrit ↔
        Int.floor (kappa_quality_wall_threshold kappa0 kappacrit gamma) + 1 ≤ (k : ℤ) := by
  intro k
  set T := kappa_quality_wall_threshold kappa0 kappacrit gamma with hTdef
  have hxpos : 0 < kappa0 * Real.exp (gamma * (((k : ℤ) : ℝ))) :=
    mul_pos hk0 (Real.exp_pos _)
  have hcritpos : 0 < kappacrit := by linarith [hkc]
  rw [gt_iff_log_gt hxpos hcritpos,
      Real.log_mul (ne_of_gt hk0) (ne_of_gt (Real.exp_pos _)),
      Real.log_exp]
  have ht_eq : T = (Real.log kappacrit - Real.log kappa0) / gamma := by
    rw [hTdef, kappa_quality_wall_threshold]
  have hmain :
      Real.log kappa0 + gamma * (((k : ℤ) : ℝ)) > Real.log kappacrit ↔ T < ((k : ℤ) : ℝ) := by
    rw [ht_eq, div_lt_iff₀ hg, mul_comm (((k : ℤ) : ℝ)) gamma]
    constructor <;> intro h <;> linarith
  rw [hmain]
  exact (floor_add_one_le_iff_lt).symm

/-- F. Telescoping product identity for variable per-edge mismatches.
    If level k has loop time tau0*prod(rs) and env time env0*prod(ss), then the regime parameter at
    depth n is alpha0 * prod_i (ss_i / rs_i): the r/s factors telescope exactly, as in F. -/
theorem variable_ratio_product {alpha0 tau0 env0 : ℝ} (henvtau : env0 / tau0 = alpha0)
    {n : ℕ} (rs ss : Fin n → ℝ) (hr : ∀ i, 0 < rs i) (htau0 : tau0 ≠ 0) :
    (env0 * ∏ i : Fin n, ss i) / (tau0 * ∏ i : Fin n, rs i) = alpha0 * ∏ i : Fin n, (ss i / rs i) := by
  have hprod_rs_ne : ∏ i : Fin n, rs i ≠ 0 :=
    Finset.prod_ne_zero_iff.mpr fun _ _ => ne_of_gt (hr _)
  calc (env0 * ∏ i : Fin n, ss i) / (tau0 * ∏ i : Fin n, rs i)
      = env0 / tau0 * ((∏ i : Fin n, ss i) / (∏ i : Fin n, rs i)) := by
        field_simp [htau0, hprod_rs_ne]
    _ = alpha0 * ((∏ i : Fin n, ss i) / ∏ i : Fin n, rs i) := by rw [henvtau]
    _ = alpha0 * ∏ i : Fin n, (ss i / rs i) := by rw [Finset.prod_div_distrib]

/-- F. Log of a product of positive reals is the sum of logs (additive log drift),
    via Mathlib's Finset-level log_prod. -/
lemma log_prod_eq_sum {n : ℕ} (m : Fin n → ℝ) (hm : ∀ i, 0 < m i) :
    Real.log (∏ i : Fin n, m i) = ∑ i : Fin n, Real.log (m i) :=
  Real.log_prod Finset.univ m fun _ _ => ne_of_gt (hm _)

/-- F. Additive log drift for the regime parameter along a variable-ratio nesting path:
    log(alpha0 * prod m) = log alpha0 + sum log m, i.e. per-level log mismatches accumulate linearly. -/
theorem alpha_log_drift_additive {n : ℕ} (m : Fin n → ℝ) (hm : ∀ i, 0 < m i)
    {alpha0 : ℝ} (hα : 0 < alpha0) :
    Real.log (alpha0 * ∏ i : Fin n, m i) = Real.log alpha0 + ∑ i : Fin n, Real.log (m i) := by
  rw [Real.log_mul hα.ne' (Finset.prod_pos fun _ _ => hm _).ne', log_prod_eq_sum m hm]

/-- G. Backward threshold for geometric growth with q > 1: x_n = x0*q^n fails downward when n < -T. -/
noncomputable def geometric_backward_threshold (x0 q : ℝ) : ℝ :=
  Real.log x0 / Real.log q

/-- G. First failing level below cell 0 for a growing per-level ratio.
    For x_n = x0*q^n with q>1 and x0>0, the closest failing subcellular level is -(floor(T)+1),
    T = log(x0)/log(q): failure at depth d means x_{-d} < 1. -/
theorem geometric_backward_passage_floor_spec {x0 q : ℝ} (hx0 : 0 < x0) (hq : 1 < q) :
    ∀ k : ℕ,
      x0 * q ^ (-((k + 1 : ℕ) : ℝ)) < 1 ↔
        Int.floor (geometric_backward_threshold x0 q) + 1 ≤ (((k + 1 : ℕ) : ℤ)) := by
  intro k
  have hqpos : 0 < q := lt_trans zero_lt_one hq
  have hqlog : 0 < Real.log q := Real.log_pos hq
  have hpow : 0 < q ^ (-((k + 1 : ℕ) : ℝ)) := Real.rpow_pos_of_pos hqpos _
  have ht : geometric_backward_threshold x0 q = Real.log x0 / Real.log q := rfl
  have hcast : (((k + 1 : ℕ) : ℤ) : ℝ) = ((k + 1 : ℕ) : ℝ) := by norm_cast
  rw [lt_iff_log_lt (mul_pos hx0 hpow) zero_lt_one, Real.log_one,
      Real.log_mul hx0.ne' hpow.ne', Real.log_rpow hqpos _, neg_mul]
  have hmain : Real.log x0 + -(((k + 1 : ℕ) : ℝ) * Real.log q) < 0 ↔
      Real.log x0 / Real.log q < ((k + 1 : ℕ) : ℝ) := by
    rw [div_lt_iff₀ hqlog]
    constructor <;> intro h <;> linarith
  rw [hmain, ht, floor_add_one_le_iff_lt, hcast]

end NestingTaxonomy