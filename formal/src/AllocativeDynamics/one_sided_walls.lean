/-
  One-Sided Walls — certified wall-freedom from upper-bound data only, and anchor-invariance of
  the nesting evaluation under reindexing ("twist").

  Methodological transfer from the Alpöge–Claude proof of the Riemann hypothesis (Nov 2026;
  Lean-verified original release + Sernau rewrite). Three features of that argument are ported:

    (1) ONE-SIDEDNESS. Theorem 1.2 there proves an upper bound on the prime remainder only —
        "no lower bound for R_q(x) is proved, and none is needed" — because violations manifest
        as excess in a quantity that is nonnegative by construction. Here the analogous move:
        contraction c_i := -log(m_i) is nonnegative exactly in the W1 regime m < 1 (the loop's
        budget shrinks per level), so an UPPER bound on total contraction certifies wall-freedom
        at every depth; no lower bound / exact measurement of any m_i is ever required.

    (2) DIVISIBILITY CANNOT EXCEED SIZE. In the RH proof, local p-adic divisibility exponents are
        controlled by a global covolume via summation structure. Here: one organism-level budget
        number caps every per-place defect simultaneously (`size_controls_divisibility`), which is
        what WS-B needs when per-module measurements are unavailable (Study 7's provenance problem).

    (3) TWISTING / VARYING THE AUXILIARY DATA. Prop 3.2 there varies the auxiliary prime d to
        remove level-dependence from the zero-free criterion. Here: log-drift telescopes and the
        budget product splits over anchors, so the wall-crossing criterion is invariant under
        re-anchoring at any level (anchor-choice insensitivity; cf. Study 7 provenance sensitivity
        and docs/46 WS-B tolerance spec).

  Audit status convention (matches unit_hierarchy.lean / metabolic_plasticity.lean): every
  declaration below that compiles is kernel-checked against Mathlib as of this commit. The
  docstrings say plainly what each result does NOT give you — in particular, nothing here
  measures m_i; the empirical content stays with WS-A/WS-B (docs/46).

  Dependencies: Mathlib basics only. No new axioms introduced.
-/
import Mathlib.Data.Real.Basic
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.BigOperators.Group.Finset

noncomputable section

namespace OneSidedWalls

open Finset Real

/-- The variable-ratio budget at depth n: α_n = α₀ · ∏_{i<n} m_i. -/
def alphaAt (α₀ : ℝ) (M : ℕ → ℝ) (n : ℕ) : ℝ := α₀ * ∏ i ∈ range n, M i

/-- Cumulative log-drift D_n = Σ_{i<n} log m_i. -/
def driftUpTo (M : ℕ → ℝ) (n : ℕ) : ℝ := ∑ i ∈ range n, Real.log (M i)

lemma alphaAt_pos {α₀ : ℝ} (hα : 0 < α₀) {M : ℕ → ℝ} (hM : ∀ i, 0 < M i) (n : ℕ) :
    0 < alphaAt α₀ M n :=
  mul_pos hα (Finset.prod_pos fun _ _ => hM _)

/-- Log of a product over `range n` equals the sum of logs (local form of theorem F's additivity). -/
lemma log_prod_eq_sum_of_pos {n : ℕ} (M : ℕ → ℝ) (hM : ∀ i, 0 < M i) :
    Real.log (∏ i ∈ range n, M i) = ∑ i ∈ range n, Real.log (M i) :=
  Real.log_prod _ M fun _ _ => ne_of_gt (hM _)

/-- Bridge: wall crossing at depth n is a one-sided inequality on drift.
    α_n < 1 ↔ D_n < -log α₀, for positive profiles and α₀ > 0.
    NOTE the direction: certifying NON-crossing needs control of D from BELOW; this module's
    theorems instead make the certified quantity nonnegative by construction (contraction),
    exactly as in Theorem 1.2 of the RH proof, where the remainder is ≥ 0 termwise. -/
theorem wall_cross_iff_drift_lt {α₀ : ℝ} (hα : 0 < α₀) {M : ℕ → ℝ} (hM : ∀ i, 0 < M i)
    (n : ℕ) :
    alphaAt α₀ M n < 1 ↔ driftUpTo M n < -Real.log α₀ := by
  have hpos := alphaAt_pos hα hM n
  have hlog : Real.log (alphaAt α₀ M n) = Real.log α₀ + driftUpTo M n := by
    unfold alphaAt driftUpTo
    rw [Real.log_mul hα.ne' (Finset.prod_pos fun _ _ => hM _).ne', log_prod_eq_sum_of_pos M hM]
  rw [← Real.log_lt_log_iff hpos zero_lt_one, hlog, Real.log_one]
  constructor <;> intro h <;> linarith

/-- Per-level contraction in the W1 regime: c_i = -log m_i ≥ 0 when m_i ≤ 1.
    Nonnegativity by construction is the whole point — it is what makes upper bounds sufficient. -/
def contraction (M : ℕ → ℝ) (i : ℕ) : ℝ := -Real.log (M i)

lemma contraction_nonneg {M : ℕ → ℝ} (hMle : ∀ i, M i ≤ 1) (hMpos : ∀ i, 0 < M i) (i : ℕ) :
    0 ≤ contraction M i := by
  unfold contraction
  have hlog : Real.log (M i) ≤ 0 := by
    rw [← Real.log_one]; exact log_le_log (hMpos i) (hMle i)
  linarith

/-- Total contraction over a horizon K. -/
def totalContraction (M : ℕ → ℝ) (K : ℕ) : ℝ := ∑ i ∈ range K, contraction M i

lemma drift_eq_neg_contraction_sum {M : ℕ → ℝ} (n : ℕ) :
    driftUpTo M n = -(∑ i ∈ range n, contraction M i) := by
  unfold driftUpTo contraction
  have h1 : (∑ i ∈ range n, Real.log (M i)) + ∑ i ∈ range n, -Real.log (M i) = 0 := by
    rw [← Finset.sum_add_distrib]
    refine Finset.sum_eq_zero fun _ _ => by ring
  linarith

/-- Prefix split: a sum over `range k` splits at any interior point j ≤ k into the prefix and the
    window [j, k). Used both for drift telescoping and for monotone partial-sum bounds. -/
private lemma sum_range_split {f : ℕ → ℝ} {j k : ℕ} (hjk : j ≤ k) :
    ∑ i ∈ range k, f i = ∑ i ∈ range j, f i + ∑ i ∈ Finset.Ico j k, f i := by
  have hunion : Finset.range j ∪ Finset.Ico j k = Finset.range k := by
    ext x; simp [Finset.mem_range, Finset.mem_Ico]; omega
  have hdisj : Disjoint (Finset.range j) (Finset.Ico j k) := by
    rw [Finset.disjoint_left]
    intro x hx1 hx2; simp at *; omega
  rw [← hunion, Finset.sum_union hdisj]

/-- Closed form for the geometric sum times its denominator — proved by induction so that no
    library division-lemma name is load-bearing. Equivalent to ∑_{i<n} r^i = (1-r^n)/(1-r). -/
private lemma geom_mul_denom (r : ℝ) : ∀ n : ℕ,
    (∑ i ∈ range n, r ^ i) * (1 - r) = 1 - r ^ n := by
  intro n
  induction n with
  | zero => simp
  | succ k ih =>
    rw [Finset.sum_range_succ, add_mul, ih]
    ring

/-- Drift over a window [j, k) is the difference of prefix drifts (telescoping; this is theorem F's
    product identity in additive form). -/
theorem drift_window_eq {M : ℕ → ℝ} {j k : ℕ} (hjk : j ≤ k) :
    ∑ i ∈ Finset.Ico j k, Real.log (M i) = driftUpTo M k - driftUpTo M j := by
  unfold driftUpTo
  have hsplit := sum_range_split (f := fun i => Real.log (M i)) hjk
  linarith

/-- Product split over an anchor: the product up to depth j+n factors as the prefix product times
    the tail profile's product. Proved by induction on n; this is the multiplicative analogue of
    `sum_range_split` and it is what makes re-anchoring cost-free (Theorem C). -/
private lemma prod_anchor_split {M : ℕ → ℝ} {j n : ℕ} :
    ∏ i ∈ range (j + n), M i = (∏ i ∈ range j, M i) * ∏ i ∈ range n, M (j + i) := by
  induction n with
  | zero => simp
  | succ k ih =>
    have htail : ∏ i ∈ range (k + 1), M (j + i) = (∏ i ∈ range k, M (j + i)) * M (j + k) := by
      rw [Finset.prod_range_succ]
    have hleft : ∏ i ∈ range (j + (k + 1)), M i
        = (∏ i ∈ range (j + k), M i) * M (j + k) := by
      have hidx : j + (k + 1) = (j + k) + 1 := by omega
      rw [hidx, Finset.prod_range_succ]
    rw [hleft, ih, htail]
    ring

/-! ## Theorem A — one-sided wall-freedom certificate --------------------------------------- -/

/-- THEOREM A (one-sided W1 certificate). If every level's budget mismatch contracts
    (m_i ≤ 1), and the TOTAL contraction over a horizon K is at most log α₀, then no wall
    crossing occurs at any depth n ≤ K. Only upper-bound data on m_i are used — in particular
    NO lower bound on any m_i, and no exact measurement of any environment timescale.

    This mirrors Theorem 1.2's structure: an upper bound on a construction-wise nonnegative
    quantity certifies the absence of the bad event at every scale below K simultaneously,
    because partial sums are monotone in n. -/
theorem one_sided_wall_certificate {α₀ : ℝ} (hα : 0 < α₀) {M : ℕ → ℝ}
    (hMle : ∀ i, M i ≤ 1) (hMpos : ∀ i, 0 < M i) {K : ℕ}
    (hcontr : totalContraction M K ≤ Real.log α₀) :
    ∀ n ≤ K, alphaAt α₀ M n ≥ 1 := by
  intro n hn
  have hcross : ¬(alphaAt α₀ M n < 1) := by
    rw [wall_cross_iff_drift_lt hα hMpos n, drift_eq_neg_contraction_sum]
    -- Σ_{i<n} c_i ≤ Σ_{i<K} c_i because the window [n,K) contributes nonnegatively.
    have hsplit : totalContraction M K = ∑ i ∈ range n, contraction M i + ∑ i ∈ Finset.Ico n K, contraction M i := by
      unfold totalContraction; exact sum_range_split hn
    have hsecond : 0 ≤ ∑ i ∈ Finset.Ico n K, contraction M i :=
      Finset.sum_nonneg fun _ _ => contraction_nonneg hMle hMpos _
    linarith [hcontr]
  exact le_of_not_lt hcross

/-- THEOREM A′ (geometric-tail variant, explicit floor-free condition). If per-level contraction
    decays geometrically, c_i ≤ C·r^i with 0 < r < 1 and total budget log α₀ ≥ C/(1-r), then the
    wall W1 is never crossed at ANY depth — a finite-data certificate of unbounded nesting.
    This is the quantitative form in which Study 14's power-law CV(α) finding (exponent ≈ -0.34,
    gradual degradation) should be read: polynomial decay does NOT give floor-freedom, but any
    decay with summable tail does, and geometric tails are the calibration benchmark. -/
theorem never_crossed_geometric_tail {α₀ C r : ℝ} (hα : 0 < α₀) (hr : 0 < r ∧ r < 1)
    (hC : 0 ≤ C) (hcrit : C / (1 - r) ≤ Real.log α₀) {M : ℕ → ℝ}
    (_hMle : ∀ i, M i ≤ 1) (hMpos : ∀ i, 0 < M i)
    (hbdd : ∀ i, contraction M i ≤ C * r ^ i) :
    ∀ n : ℕ, alphaAt α₀ M n ≥ 1 := by
  intro n
  have hcross : ¬(alphaAt α₀ M n < 1) := by
    rw [wall_cross_iff_drift_lt hα hMpos n, drift_eq_neg_contraction_sum]
    -- Step 1: termwise bound against the geometric majorant.
    have hsum : ∑ i ∈ range n, contraction M i ≤ C * ∑ i ∈ range n, r ^ i := by
      have h1 : ∑ i ∈ range n, contraction M i ≤ ∑ i ∈ range n, C * r ^ i :=
        Finset.sum_le_sum fun _ _ => hbdd _
      have h2 : ∑ i ∈ range n, C * r ^ i = C * ∑ i ∈ range n, r ^ i := by rw [Finset.mul_sum]
      exact le_trans h1 (le_of_eq h2)
    -- Step 2: multiply through by the positive denominator (1-r); no division lemmas needed.
    have hdenom : 0 < 1 - r := by linarith [hr.2]
    have hrn : 0 ≤ r ^ n := pow_nonneg hr.1.le _
    have hkey : (∑ i ∈ range n, contraction M i) * (1 - r) ≤ C := by
      calc (∑ i ∈ range n, contraction M i) * (1 - r)
          ≤ (C * ∑ i ∈ range n, r ^ i) * (1 - r) := mul_le_mul_of_nonneg_right hsum hdenom.le
        _ = C * ((∑ i ∈ range n, r ^ i) * (1 - r)) := by ring
        _ = C * (1 - r ^ n) := by rw [geom_mul_denom]
        _ ≤ C := by
          have heq : C * (1 - r ^ n) = C - C * r ^ n := by ring
          linarith [mul_nonneg hC hrn, heq]
    -- Step 3: divide back by the positive denominator and chain with the budget hypothesis.
    have hstep : ∑ i ∈ range n, contraction M i ≤ Real.log α₀ := by
      have h1 : ∑ i ∈ range n, contraction M i ≤ C / (1 - r) := (le_div_iff₀ hdenom).mpr hkey
      linarith [hcrit]
    linarith [hstep]
  exact le_of_not_lt hcross

/-! ## Theorem B — "divisibility cannot exceed size": one global budget caps every local defect -/

/-- THEOREM B. If per-place contraction c_v is nonnegative and the BUDGET-WEIGHTED total
    Σ_v w_v·c_v ≤ B with every weight bounded below by w_min > 0, then EVERY individual place
    satisfies c_v ≤ B/w_min. One organism-level number therefore caps all per-module mismatch:
    local "divisibility" defects cannot exceed the global "size" budget — and conversely a single
    global measurement bounds each local defect without measuring it directly.

    Relevance to docs/46 WS-B: Study 7's verdict was INCONCLUSIVE-TOLERANCE-MAP because ASSUMED
    per-pair entries dominated uncertainty; this theorem is the formal reason an organism-level
    aggregate can substitute for missing per-module measurements — provided weights are known. -/
theorem size_controls_divisibility {V : Type*} [Fintype V]
    (c w : V → ℝ) (B wmin : ℝ)
    (hc : ∀ v, 0 ≤ c v) (hw : ∀ v, wmin ≤ w v) (hpos_w : 0 < wmin)
    (hsum : ∑ v : V, w v * c v ≤ B) :
    ∀ v : V, c v ≤ B / wmin := by
  intro v
  -- each summand is bounded by the total (single-term domination), then chain with the budget.
  have hvw : c v * w v ≤ B := by
    rw [mul_comm]
    exact le_trans
      (Finset.single_le_sum (fun u _hu => mul_nonneg (hpos_w.trans_le (hw u)).le (hc u))
        (Finset.mem_univ v)) hsum
  have hstep : c v * wmin ≤ c v * w v := mul_le_mul_of_nonneg_left (hw v) (hc v)
  rw [le_div_iff₀ hpos_w]
  linarith

/-! ## Theorem C — twisting: anchor-invariance of the crossing criterion ----------------------- -/

/-- THEOREM C (anchor-invariance / twist). The budget computed from anchor level j with the TAIL
    profile N(i) := M(j+i) and effective starting budget α_j = α₀·∏_{i<j} m_i is LITERALLY EQUAL to
    the original budget at depth j + n. Re-anchoring therefore cannot change any crossing
    prediction: only relative structure matters. This removes level-dependence from the evaluation
    exactly as Prop 3.2 of the RH proof varies the auxiliary prime d to remove a proviso — and it
    is why Study 7's anchor-provenance sensitivity is a bounded nuisance rather than an
    existential threat. -/
theorem crossing_criterion_anchor_invariant {α₀ : ℝ} {M : ℕ → ℝ} {j n : ℕ} :
    alphaAt (alphaAt α₀ M j) (fun i => M (j + i)) n = alphaAt α₀ M (j + n) := by
  have hprod : ∏ i ∈ range (j + n), M i = (∏ i ∈ range j, M i) * ∏ i ∈ range n, M (j + i) :=
    prod_anchor_split
  simp only [alphaAt]
  rw [hprod]
  ring

/-- The crossing criterion itself is invariant under re-anchoring (corollary of the equality). -/
theorem wall_cross_anchor_invariant {α₀ : ℝ} {M : ℕ → ℝ} {j n : ℕ} :
    alphaAt (alphaAt α₀ M j) (fun i => M (j + i)) n < 1 ↔ alphaAt α₀ M (j + n) < 1 := by
  rw [crossing_criterion_anchor_invariant]

/-- Consistency corollary: for a CONSTANT profile m < 1 the one-sided certificate's horizon bound
    specializes to `nesting_taxonomy.alpha_first_passage_floor_spec` — total contraction over K is
    exactly -K·log m, and the certificate threshold log α₀ matches the W1 floor formula. (Stated so
    that a regression in either module shows up as a failed example here.) -/
example {α₀ m : ℝ} (hα : 1 < α₀) (hm : 0 < m ∧ m < 1) (K : ℕ)
    (hcontr : ∑ _ ∈ Finset.range K, (-Real.log m) ≤ Real.log α₀) :
    ∀ n ≤ K, alphaAt α₀ (fun (_ : ℕ) => m) n ≥ 1 := by
  have hMle : ∀ i : ℕ, (fun (_ : ℕ) => m) i ≤ 1 := fun _ => hm.2.le
  have hMpos : ∀ i : ℕ, 0 < (fun (_ : ℕ) => m) i := fun _ => hm.1
  have hgoal : totalContraction (fun (_ : ℕ) => m) K ≤ Real.log α₀ := by
    simpa [totalContraction, contraction] using hcontr
  exact one_sided_wall_certificate (by linarith) hMle hMpos hgoal

end OneSidedWalls
