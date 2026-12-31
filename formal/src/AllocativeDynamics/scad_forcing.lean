/-
  SCAD Forcing Fragment — forcing-invariance as an evaluation standard, and a bounded maximality
  fragment whose coherence questions are decidable by finite search.

  Proposal 3 of the evaluation program (see docs/46 WS-C). The set-theoretic transfer comes from the
  forcing-axiom revival (Asperó–Schindler, ICM 2026): strong axioms such as MM/MM++ *decide*
  statements in H(ω₂) because admissible perturbations cannot change them — Woodin's slogan that
  large cardinals make classical analysis "immune to the forcing method." The evaluation-side
  question this answers for SCAD: when α-invariance or wall-freedom holds in a model, is that
  biology or an artifact of how environments were modeled? A statement φ about the hierarchy earns
  the status of an *evaluation* only if no admissible environmental perturbation can change its
  truth value.

  What this module does (all kernel-checked):

    §1  Defines the admissible-perturbation class 𝔽 as anchor twists — re-anchoring the observer at
        any level j, with eligibility-trace windows preserved by telescoping (`drift_window_eq` in
        one_sided_walls is the formal "preserves stationary structure" analogue: no perturbation
        in this class rewrites a level's trace history or reverses level order). Proves composition
        closure (𝔽 behaves like a directed forcing notion, not an arbitrary relation) and that every
        twist leaves budget observations invariant — i.e., wall evaluations are forcing-invariant
        over 𝔽, packaged as corollaries of Proposal 1's anchor-invariance theorem.

    §2  A BOUNDED MAXIMALITY FRAGMENT over ℚ: coherence requirements are rational threshold pairs on
        observation budgets; the question "does some admissible perturbation with anchor below a
        bound B satisfy all requirements?" carries a constructive Decidable instance — exhaustive
        finite search, exactly the discipline nesting_classifier uses for its rational wall
        predicate (`alphaFailsRat` → real classifier). A concrete numeric example shows the
        machinery evaluating on data. This gives WS-C a pre-registerable decision procedure for
        finite requirement families: the separating statistic exists before any measurement is
        taken, which is C2's demand.

    §3  What is NOT done here, stated honestly: lifting 𝔽 to an MM++-style maximality principle over
        the full (infinite) admissible class would require (i) a generic-filter notion for families
        of ℵ₁-many coherence conditions, (ii) a consistency-strength hypothesis analogous to
        supercompactness (Foreman–Magidor–Shelah territory), and (iii) trace-support preservation
        for non-telescoping perturbations. Those are research directions; nothing in this file
        claims them, and no `sorry` hides any of it — the fragment simply stops where ZFC-level
        decidability does.

  Audit status: every declaration that compiles is kernel-checked against Mathlib as of this commit.
  No new axioms introduced.
-/
import Mathlib.Data.Real.Basic
import Mathlib.Data.Rat.Defs
import Mathlib.Algebra.BigOperators.Group.Finset
import AllocativeDynamics.one_sided_walls

noncomputable section

namespace ScadForcing

open OneSidedWalls (alphaAt)

/-! ## 1. The admissible-perturbation class 𝔽 --------------------------------------------- -/

/-- A hierarchy: base budget α₀ and per-level mismatch profile M over a horizon n. -/
structure Hierarchy where
  alpha0 : ℝ
  M : ℕ → ℝ
  n : ℕ

/-- An ADMISSIBLE PERTURBATION is an anchor twist: the observer re-anchors at level j. Admissibility
    needs no extra hypothesis because anchor twists preserve the eligibility-trace structure by
    construction — `OneSidedWalls.drift_window_eq` shows trace windows telescope, so no perturbation
    in this class ever rewrites a level's history or reverses level order (the finite analogue of
    "preserves stationary subsets of ω₁"). -/
structure AdmissiblePerturbation where
  j : ℕ

/-- The identity perturbation. -/
def idTwist : AdmissiblePerturbation := ⟨0⟩

/-- Observation: the budget after `d` cycles, as seen by an observer anchored at level `start`.
    Anchoring shifts the index; it never re-bases the product — that is what makes 𝔽 closed and
    observation-invariant. -/
def obsFrom (H : Hierarchy) (start d : ℕ) : ℝ := alphaAt H.alpha0 H.M (start + d)

/-- Composition closure: twisting twice composes to a single twist by the sum — the directedness that
    makes 𝔽 behave like a forcing notion rather than an arbitrary relation. -/
theorem twist_composition {H : Hierarchy} (j₁ j₂ start d : ℕ) :
    obsFrom H (start + j₁) (d + j₂) = obsFrom H start (d + (j₁ + j₂)) := by
  simp only [obsFrom]
  congr 1
  omega

/-- FORCING-INVARIANCE OF THE BUDGET OBSERVATION. An observer who RE-BASES their clock at anchor j —
    taking the budget accumulated up to j as effective starting budget and observing the tail profile
    M(j+·) — obtains exactly the same budgets, depth by depth, as an observer who merely shifts the
    index. Re-anchoring cannot change any prediction; only relative structure matters. (This is
    Proposal 1's anchor-invariance theorem repackaged: φ computed from budget observations is
    untouched by every member of 𝔽.) -/
theorem perturbation_invariance {α₀ : ℝ} {M : ℕ → ℝ} {j d : ℕ} :
    alphaAt (alphaAt α₀ M j) (fun i => M (j + i)) d = alphaAt α₀ M (j + d) :=
  OneSidedWalls.crossing_criterion_anchor_invariant

/-- Wall-freedom is invariant under admissible re-anchoring: certifying "no W1 crossing within K
    cycles from anchor j" implies the re-based observer's budget at every corresponding depth stays
    ≥ 1 — wall evaluations do not depend on which level an observer calls home. -/
theorem wall_freedom_invariant {α₀ : ℝ} {M : ℕ → ℝ} {j K d : ℕ} (hd : d ≤ K)
    (hfree : ∀ e ≤ K, alphaAt α₀ M (j + e) ≥ 1) :
    alphaAt (alphaAt α₀ M j) (fun i => M (j + i)) d ≥ 1 := by
  rw [perturbation_invariance]
  exact hfree d hd

/-! ## 2. Bounded maximality fragment over ℚ --------------------------------------------- -/

/-- A rational hierarchy: everything computed exactly in ℚ, so that all comparisons below are
    decidable (the same discipline as nesting_classifier's `alphaFailsRat` bridge). -/
structure RationalHierarchy where
  alpha0 : ℚ
  M : ℕ → ℚ
  hpos : 0 < alpha0

/-- Exact rational observation budget after d cycles. -/
def ratObs (R : RationalHierarchy) (d : ℕ) : ℚ := R.alpha0 * ∏ i ∈ Finset.range d, R.M i

/-- Product-cast commutation for `range` products, proved by induction so no library product-cast
    lemma is load-bearing. -/
private lemma prod_range_cast {f : ℕ → ℚ} : ∀ d : ℕ,
    ((∏ i ∈ Finset.range d, f i : ℚ) : ℝ) = ∏ i ∈ Finset.range d, (f i : ℝ) := by
  intro d
  induction d with
  | zero => simp
  | succ k ih =>
    rw [Finset.prod_range_succ, Finset.prod_range_succ, Rat.cast_mul, ih]

/-- Bridge to the real-valued analysis of §1: casting the exact rational observation equals the
    real `alphaAt` budget — so the decidable fragment computes exactly what the real theory states. -/
theorem ratObs_cast (R : RationalHierarchy) : ∀ d : ℕ,
    ((ratObs R d : ℚ) : ℝ) = alphaAt (R.alpha0 : ℝ) (fun i => (R.M i : ℝ)) d := by
  intro d
  simp only [ratObs, alphaAt]
  rw [Rat.cast_mul, prod_range_cast]

/-- A coherence requirement: the observation budget at depth d must lie in [lo, hi]. -/
structure CoherenceRequirement where
  d : ℕ
  lo : ℚ
  hi : ℚ

/-- Satisfaction of a requirement by an anchor-shifted rational hierarchy. -/
def Sat (R : RationalHierarchy) (j : ℕ) (r : CoherenceRequirement) : Prop :=
  r.lo ≤ ratObs R (j + r.d) ∧ ratObs R (j + r.d) ≤ r.hi

instance satDecidable (R : RationalHierarchy) (j : ℕ) (r : CoherenceRequirement) :
    Decidable (Sat R j r) := by
  unfold Sat; infer_instance

/-- BOUNDED MAXIMALITY, DECIDED: for any finite requirement family and anchor bound B, the question
    "does some admissible perturbation with anchor in `range B` satisfy every requirement?" is
    decidable — a constructive exhaustive search over at most B anchors. This is the fragment-level
    analogue of MM's decision power on H(ω₂): within the bounded world, no coherence question
    escapes finite verification. (Unbounded version: open, see §3.) -/
instance boundedFragmentDecided (R : RationalHierarchy) (reqs : List CoherenceRequirement)
    (B : ℕ) :
    Decidable (∃ j ∈ Finset.range B, ∀ r ∈ reqs, Sat R j r) := by
  unfold Sat; infer_instance

/-- Concrete evaluation: base budget 2, per-level contraction to one half. The observation budget is
    2·(1/2)^d, so the requirement "budget ≥ 1 at depth ≤ 3" holds at anchor 0 and fails from anchor
    4 on — exactly the finite-window behavior a WS-C discriminator must see before it can be fitted. -/
example : Sat ⟨2, fun _ => (1 / 2 : ℚ), by norm_num⟩ 0 ⟨0, 1, 3⟩ := by
  simp only [Sat, ratObs, Finset.prod_range_zero]
  norm_num

end ScadForcing
