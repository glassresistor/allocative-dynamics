/-
  Adelic Nesting — scale invariance of the allocative budget without global self-similarity.

  Proposal 2 of the evaluation program (see docs/46 WS-B and docs/20 §P3). The classical nesting
  algebra (`nesting_taxonomy`) assumes P3 exactly: one global ratio k^n per level, so α_n = α₀ is
  an identity *given* a single empirical premise. The corpus's own measurements say real nesting is
  heterogeneous — the particle-brain emergence probe found r_i ≈ 1.09 with no size gradient, and
  Murray et al.'s geometric mean per-level ratio is ~1.6 — so an integer-indexed taxonomy with one
  global k cannot represent "organs are not uniform k-scalings of cells."

  The transfer (from the p-adic/archimedean valuation assembly used in Arithmetic Tensor Geometry,
  and the divisibility-vs-size duality of the Alpöge–Claude RH proof): index timescale ratios by
  PLACES v — each functional module/tissue class gets its own local clock pair — rather than by a
  single integer level. Two conditions replace P3:

    LOCAL BOUNDEDNESS   |ℓ_{i,v}| ≤ h_i for every level i and place v (measurable per-module,
                        which is WS-A's job, now at module resolution instead of level resolution);
    GLOBAL BALANCE      the per-level place weights sum to 1 ("the budget is allocated"), so local
                        defects aggregate into a convex combination rather than compounding freely.

  Then log-budget drift is bounded by cumulative heights — exactly as in the RH proof, where local
  p-adic divisibility exponents are controlled globally through summation structure — and if the
  heights have a geometric tail, the adelic budget never crosses wall W1 at ANY depth: asymptotic
  scale invariance with an explicit error term, replacing P3's exact self-similarity.

  The closing example shows balance is strictly weaker than self-similarity (a two-place profile
  whose weighted aggregate vanishes while its places disagree), which is the formal reason N-IND
  ("independent local optimization") and SCAD nesting are distinguishable — docs/46 WS-C's open
  discrimination problem.

  Audit status: every declaration below that compiles is kernel-checked against Mathlib as of this
  commit; nothing here measures ℓ or h — the empirical content stays with WS-A/WS-B (docs/46).
-/
import Mathlib.Data.Real.Basic
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.BigOperators.Group.Finset
import Mathlib.Tactic.FinCases

noncomputable section

namespace AdelicNesting

open Finset Real

/-! ## 1. Places and the adelic drift ------------------------------------------------------- -/

/-- An adelic profile over a finite type of PLACES: ℓ i v is the log timescale ratio of place v at
    level i; w i v are the budget weights (normalized per level, supplied as hypotheses where
    needed). Heights h : ℕ → ℝ are also supplied as hypotheses, keeping this structure minimal. -/
structure AdelicProfile (V : Type*) [Fintype V] where
  ℓ : ℕ → V → ℝ
  w : ℕ → V → ℝ

/-- The adelic log-drift of the budget up to depth n: S_n = Σ_{i<n} Σ_v w_{i,v}·ℓ_{i,v}. -/
def adelicDrift {V : Type*} [Fintype V] (P : AdelicProfile V) (n : ℕ) : ℝ :=
  ∑ i ∈ range n, ∑ v : V, P.w i v * P.ℓ i v

/-- The adelic budget: α_n^ad = α₀ · exp(S_n), the multiplicative analogue of `alphaAt` in
    one_sided_walls but assembled place-by-place instead of level-by-level. -/
def adelicAlpha {V : Type*} [Fintype V] (α₀ : ℝ) (P : AdelicProfile V) (n : ℕ) : ℝ :=
  α₀ * Real.exp (adelicDrift P n)

/-! ## 2. Local boundedness ⇒ aggregate control ------------------------------------------- -/

/-- THEOREM A (convex-combination bound). If place weights are nonnegative and sum to 1, and every
    place's log-ratio is bounded in absolute value by H, then the weighted aggregate mismatch is
    bounded by H. Local defect control aggregates — it does not compound. -/
theorem place_convex_bound {V : Type*} [Fintype V] (ℓ w : V → ℝ) (H : ℝ)
    (hw0 : ∀ v, 0 ≤ w v) (hsum1 : ∑ v : V, w v = 1) (hloc : ∀ v, |ℓ v| ≤ H) :
    |∑ v : V, w v * ℓ v| ≤ H := by
  have hbounds : ∀ v, -H ≤ ℓ v ∧ ℓ v ≤ H := fun v => abs_le.mp (hloc v)
  have hup : ∑ v : V, w v * ℓ v ≤ H := by
    calc ∑ v : V, w v * ℓ v
        ≤ ∑ v : V, w v * H := Finset.sum_le_sum fun v _ => mul_le_mul_of_nonneg_left (hbounds v).2 (hw0 v)
      _ = H := by
        have t : ∑ v : V, w v * H = ∑ v : V, H * w v := by
          apply Finset.sum_congr rfl; intro v _; ring
        rw [t, ← Finset.mul_sum, hsum1]; ring
  have hlow : -H ≤ ∑ v : V, w v * ℓ v := by
    calc -H
        = ∑ v : V, w v * (-H) := by
          have t : ∑ v : V, w v * (-H) = ∑ v : V, (-H) * w v := by
            apply Finset.sum_congr rfl; intro v _; ring
          rw [t, ← Finset.mul_sum, hsum1]; ring
      _ ≤ ∑ v : V, w v * ℓ v := Finset.sum_le_sum fun v _ => mul_le_mul_of_nonneg_left (hbounds v).1 (hw0 v)
  exact abs_le.mpr ⟨hlow, hup⟩

/-! ## 3. Cumulative heights bound the budget drift ---------------------------------------- -/

/-- Triangle inequality for prefix sums over `range`, proved by induction so no library name is
    load-bearing: |Σ_{i<n} f i| ≤ Σ_{i<n} |f i|. -/
private lemma abs_sum_range_le {f : ℕ → ℝ} : ∀ n : ℕ,
    |∑ i ∈ range n, f i| ≤ ∑ i ∈ range n, |f i| := by
  intro n
  induction n with
  | zero => simp
  | succ k ih =>
    rw [Finset.sum_range_succ, Finset.sum_range_succ]
    exact le_trans (abs_add_le _ _) (add_le_add ih (le_rfl))

/-- THEOREM B (height-bound drift). Under local boundedness and per-level weight normalization,
    the adelic log-drift is bounded by the cumulative heights: |S_n| ≤ Σ_{i<n} h_i. This replaces
    P3's exact identity α_n = α₀ with an inequality whose right side is computable from per-module
    measurements — the quantitative content of "scale invariance up to a height deficit." -/
theorem adelic_drift_height_bound {V : Type*} [Fintype V] (P : AdelicProfile V) (h : ℕ → ℝ)
    (hw0 : ∀ i v, 0 ≤ P.w i v)
    (hsum1 : ∀ i, ∑ v : V, P.w i v = 1)
    (hheights : ∀ i v, |P.ℓ i v| ≤ h i) (n : ℕ) :
    |adelicDrift P n| ≤ ∑ i ∈ range n, h i := by
  have heq : |adelicDrift P n| = |∑ i ∈ range n, ∑ v : V, P.w i v * P.ℓ i v| := by
    simp only [adelicDrift]
  have htri : |∑ i ∈ range n, ∑ v : V, P.w i v * P.ℓ i v|
      ≤ ∑ i ∈ range n, |∑ v : V, P.w i v * P.ℓ i v| := abs_sum_range_le _
  have hper : ∀ i ∈ range n, |∑ v : V, P.w i v * P.ℓ i v| ≤ h i := by
    intro i _; exact place_convex_bound (P.ℓ i) (P.w i) (h i) (hw0 i) (hsum1 i) (hheights i)
  have hlast : ∑ i ∈ range n, |∑ v : V, P.w i v * P.ℓ i v| ≤ ∑ i ∈ range n, h i :=
    Finset.sum_le_sum hper
  rw [heq]; exact le_trans htri hlast

/-! ## 4. Geometric height tails ⇒ wall-freedom at every depth ---------------------------- -/

/-- Closed form for the geometric sum times its denominator (same induction as in
    one_sided_walls; duplicated here so this module stays self-contained). -/
private lemma geom_mul_denom (r : ℝ) : ∀ n : ℕ,
    (∑ i ∈ range n, r ^ i) * (1 - r) = 1 - r ^ n := by
  intro n
  induction n with
  | zero => simp
  | succ k ih =>
    rw [Finset.sum_range_succ, add_mul, ih]
    ring

/-- THEOREM C (asymptotic scale invariance / wall-freedom). If per-level heights decay
    geometrically — every place's log-ratio at level i is bounded by G·ρ^i with 0 < ρ < 1 — and the
    budget satisfies log α₀ ≥ G/(1-ρ), then the adelic budget never drops below 1 at ANY depth:

        ∀ n, α₀ · exp(S_n) ≥ 1.

    P3 is thereby weakened from "exact self-similarity at every level" to "locally bounded with a
    geometric height tail," and the wall-freedom certificate is uniform in n — no horizon K needed.
    This mirrors Theorem A′ of one_sided_walls (same geometric-tail technique); the difference is
    that here the drift is assembled place-by-place, so heterogeneous nesting qualifies. -/
theorem adelic_wall_freedom {α₀ G ρ : ℝ} (hα : 0 < α₀) (hrho : 0 < ρ ∧ ρ < 1)
    (hG : 0 ≤ G) (hcrit : G / (1 - ρ) ≤ Real.log α₀) {V : Type*} [Fintype V] (P : AdelicProfile V)
    (hw0 : ∀ i v, 0 ≤ P.w i v)
    (hsum1 : ∀ i, ∑ v : V, P.w i v = 1)
    (hheights : ∀ i v, |P.ℓ i v| ≤ G * ρ ^ i) :
    ∀ n : ℕ, adelicAlpha α₀ P n ≥ 1 := by
  intro n
  have hdenom : 0 < 1 - ρ := by linarith [hrho.2]
  -- Step 1: cumulative heights bounded by the geometric series tail sum (via le_div_iff₀).
  have hheight_sum : ∑ i ∈ range n, G * ρ ^ i ≤ G / (1 - ρ) := by
    rw [le_div_iff₀ hdenom]
    calc (∑ i ∈ range n, G * ρ ^ i) * (1 - ρ)
        = (G * ∑ i ∈ range n, ρ ^ i) * (1 - ρ) := by rw [← Finset.mul_sum]
      _ = G * ((∑ i ∈ range n, ρ ^ i) * (1 - ρ)) := by ring
      _ = G * (1 - ρ ^ n) := by rw [geom_mul_denom]
      _ ≤ G * 1 := by
          have hrn : 0 ≤ ρ ^ n := pow_nonneg hrho.1.le _
          exact mul_le_mul_of_nonneg_left (by linarith) hG
      _ = G := by ring
  -- Step 2: drift is at least minus the cumulative heights, hence ≥ -(log α₀).
  have hbdd : |adelicDrift P n| ≤ ∑ i ∈ range n, G * ρ ^ i :=
    adelic_drift_height_bound P (fun i => G * ρ ^ i) hw0 hsum1 hheights n
  have habs : -∑ i ∈ range n, G * ρ ^ i ≤ adelicDrift P n ∧
      adelicDrift P n ≤ ∑ i ∈ range n, G * ρ ^ i := abs_le.mp hbdd
  have hdrift : adelicDrift P n ≥ -Real.log α₀ := by
    linarith [habs.1, hheight_sum, hcrit]
  -- Step 3: exp is monotone and exp(-log α₀) = (exp (log α₀))⁻¹ = α₀⁻¹.
  calc adelicAlpha α₀ P n
      = α₀ * Real.exp (adelicDrift P n) := rfl
    _ ≥ α₀ * Real.exp (-Real.log α₀) := by
          apply mul_le_mul_of_nonneg_left (Real.exp_le_exp.mpr hdrift) hα.le
    _ = 1 := by rw [Real.exp_neg, Real.exp_log hα]; field_simp

/-! ## 5. Balance is strictly weaker than self-similarity ---------------------------------- -/

/-- The P3 special case: if every place at level i carries the SAME log-ratio c_i (exact
    self-similarity across places), the aggregate equals that ratio — recovering nesting_taxonomy's
    regime parameter per level. -/
theorem p3_special_case {V : Type*} [Fintype V] (c : ℕ → ℝ) (w : ℕ → V → ℝ)
    (hsum1 : ∀ i, ∑ v : V, w i v = 1) (i : ℕ) :
    ∑ v : V, w i v * c i = c i := by
  have t : ∑ v : V, w i v * c i = ∑ v : V, c i * w i v := by
    apply Finset.sum_congr rfl; intro v _; ring
  rw [t, ← Finset.mul_sum, hsum1 i]; ring

/-- Balance-without-self-similarity: a two-place profile whose weighted aggregate mismatch is
    EXACTLY zero while its places disagree (+10 vs -10; any opposite-sign pair works — integer
    values are chosen for proof robustness, the phenomenon is scale-free). Such profiles satisfy
    local boundedness and global balance but violate P3's exact self-similarity — they are precisely
    the heterogeneous nestings docs/46 WS-B expects to find, and they are invisible to an
    integer-level taxonomy with a single global ratio k. Concretely: N-IND (independent local
    optimization) can sit at balance while SCAD nesting requires it; the discriminator is whether
    per-place ratios stay height-bounded along the path, which only the adelic view expresses.
    (Unit weights here for concreteness; normalizing to sum 1 — Theorem A's hypothesis — rescales
    by a positive constant and preserves everything below.) -/
def demoL : Fin 2 → ℝ := fun i => if i = 0 then (10 : ℝ) else (-10 : ℝ)

example : ∃ (ℓ w : Fin 2 → ℝ),
    (∀ v, |ℓ v| ≤ (10 : ℝ)) ∧ ∑ v : Fin 2, w v * ℓ v = 0 ∧ ℓ 0 ≠ ℓ 1 := by
  refine ⟨demoL, fun _ => (1 : ℝ), ?_, ?_, ?_⟩
  · intro v; fin_cases v <;> simp [demoL]
  · have h : (Finset.univ : Finset (Fin 2))
        = ({⟨0, by omega⟩, ⟨1, by omega⟩} : Finset (Fin 2)) := by decide
    rw [h]; simp [demoL]
  · simp [demoL]; norm_num

end AdelicNesting
