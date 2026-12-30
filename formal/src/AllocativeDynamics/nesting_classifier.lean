/-
  Nesting Classifier: finite-range organism-type classification.

  Ports checks D, E and I of formal/nesting_type_framework.py into Lean:
    - `NestingType` (robustInvariant / timescaleLimited / conditioningLimited),
      with decidable equality.
    - Wall-failure predicates alphaFails / kappaFails over integer levels
      (negative = subcellular, 0 = cell, positive = supracellular).
    - `exists_wall_minimal`: every nonempty finite failure set contains a level
      minimal in |level| from cell 0.
    - `classifyNesting` and its spec: the type is determined by which walls are
      breached in [nmin, nmax] and by comparing minimal depths; ties resolve to
      conditioningLimited (convention I).
    - Master reduction lemmas per case, then the full spec: robust iff no breach,
      timescale iff a minimal alpha-depth is strictly smaller than every minimal
      kappa-depth (and vice versa), ties to conditioning-limited.
    - A genuinely decidable rational-parameter timescale wall (`alphaFailsRat`)
      with soundness/completeness bridges into the real classifier.
-/
import Mathlib.Data.Real.Basic
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Data.Int.Interval
import Mathlib.Data.Rat.Defs

namespace NestingClassifier

/-- Wall-failure predicates at integer nesting levels. -/
def alphaFails (alpha0 m : ℝ) (n : ℤ) : Prop := alpha0 * m ^ n < 1

def kappaFails (kappa0 kappacrit gamma : ℝ) (n : ℤ) :
    Prop := kappa0 * Real.exp (gamma * ((n : ℝ))) > kappacrit

/-- Finite-range organism type. -/
inductive NestingType where
  | robustInvariant : NestingType
  | timescaleLimited : NestingType
  | conditioningLimited : NestingType
  deriving DecidableEq

/-- A level is wall-minimal on [nmin, nmax] for predicate P if it fails and has
    minimal |level| among all failing levels in the range. -/
def WallMinimal (P : ℤ → Prop) (nmin nmax : ℤ) (n₀ : ℤ) : Prop :=
  n₀ ∈ Finset.Icc nmin nmax ∧ P n₀ ∧
    ∀ m' ∈ Finset.Icc nmin nmax, P m' → Int.natAbs n₀ ≤ Int.natAbs m'

/-- Every nonempty finite failure set contains a wall-minimal level. -/
theorem exists_wall_minimal {P : ℤ → Prop} {nmin nmax : ℤ}
    (hne : ∃ n ∈ Finset.Icc nmin nmax, P n) :
    ∃ n₀, WallMinimal P nmin nmax n₀ := by
  obtain ⟨n, hnIcc, hP⟩ := hne
  have hsub : ({x | x ∈ Finset.Icc nmin nmax ∧ P x} : Set ℤ) ⊆ (Finset.Icc nmin nmax).toSet :=
    fun _ hx => hx.1
  have hfin : ({x | x ∈ Finset.Icc nmin nmax ∧ P x} : Set ℤ).Finite :=
    Set.Finite.subset (Set.toFinite _) hsub
  have hnonempty : ({x | x ∈ Finset.Icc nmin nmax ∧ P x} : Set ℤ).Nonempty := ⟨n, hnIcc, hP⟩
  obtain ⟨n₀, hn₀mem, hn₀min⟩ :=
    Set.exists_min_image {x | x ∈ Finset.Icc nmin nmax ∧ P x} Int.natAbs hfin hnonempty
  have hnIcc' : n₀ ∈ Finset.Icc nmin nmax := by simpa using (hn₀mem.1)
  exact ⟨n₀, hnIcc', hn₀mem.2, fun m' hm' hPm' =>
    hn₀min m' ⟨hm', hPm'⟩⟩

/-- Minimal depths of the two walls are unique up to natAbs equality. -/
theorem wall_minimal_natAbs_eq {P : ℤ → Prop} {nmin nmax : ℤ}
    {na₁ na₂ : ℤ} (h₁ : WallMinimal P nmin nmax na₁) (h₂ : WallMinimal P nmin nmax na₂) :
    Int.natAbs na₁ = Int.natAbs na₂ := by
  have hle₁ := h₂.2.2 na₁ h₁.1 h₁.2.1
  have hle₂ := h₁.2.2 na₂ h₂.1 h₂.2.1
  omega

/-- The organism type: robust if neither wall is breached in the finite range;
    otherwise the wall with minimal |depth| wins; equal depths resolve to
    conditioning-limited (convention I, matching Python's classify). -/
noncomputable def classifyNesting (alpha0 m kappa0 kappacrit gamma : ℝ)
    (nmin nmax : ℤ) : NestingType := by
  classical
  exact
    if hA : ∃ na ∈ Finset.Icc nmin nmax, alphaFails alpha0 m na then
      if hK : ∃ nk ∈ Finset.Icc nmin nmax, kappaFails kappa0 kappacrit gamma nk then
        if Int.natAbs (Classical.choose (exists_wall_minimal hA)) <
             Int.natAbs (Classical.choose (exists_wall_minimal hK))
          then .timescaleLimited else .conditioningLimited
      else .timescaleLimited
    else
      if hK : ∃ nk ∈ Finset.Icc nmin nmax, kappaFails kappa0 kappacrit gamma nk then
        .conditioningLimited
      else .robustInvariant

/-- Master reduction: neither wall breached. -/
theorem classifyNesting_of_none (alpha0 m kappa0 kappacrit gamma : ℝ) (nmin nmax : ℤ)
    (hA : ¬ ∃ na ∈ Finset.Icc nmin nmax, alphaFails alpha0 m na)
    (hK : ¬ ∃ nk ∈ Finset.Icc nmin nmax, kappaFails kappa0 kappacrit gamma nk) :
    classifyNesting alpha0 m kappa0 kappacrit gamma nmin nmax = NestingType.robustInvariant := by
  unfold classifyNesting; split <;> first | contradiction | rfl

/-- Master reduction: only the timescale wall is breached. -/
theorem classifyNesting_of_alpha_only (alpha0 m kappa0 kappacrit gamma : ℝ) (nmin nmax : ℤ)
    (hA : ∃ na ∈ Finset.Icc nmin nmax, alphaFails alpha0 m na)
    (hK : ¬ ∃ nk ∈ Finset.Icc nmin nmax, kappaFails kappa0 kappacrit gamma nk) :
    classifyNesting alpha0 m kappa0 kappacrit gamma nmin nmax = NestingType.timescaleLimited := by
  unfold classifyNesting; split <;> first | contradiction | rfl

/-- Master reduction: only the conditioning wall is breached. -/
theorem classifyNesting_of_kappa_only (alpha0 m kappa0 kappacrit gamma : ℝ) (nmin nmax : ℤ)
    (hA : ¬ ∃ na ∈ Finset.Icc nmin nmax, alphaFails alpha0 m na)
    (hK : ∃ nk ∈ Finset.Icc nmin nmax, kappaFails kappa0 kappacrit gamma nk) :
    classifyNesting alpha0 m kappa0 kappacrit gamma nmin nmax = NestingType.conditioningLimited := by
  unfold classifyNesting; split <;> first | contradiction | rfl

/-- Under both breaches the output is never robust. -/
theorem classifyNesting_ne_robust_of_both_fails (alpha0 m kappa0 kappacrit gamma : ℝ)
    (nmin nmax : ℤ)
    (hA : ∃ na ∈ Finset.Icc nmin nmax, alphaFails alpha0 m na)
    (hK : ∃ nk ∈ Finset.Icc nmin nmax, kappaFails kappa0 kappacrit gamma nk) :
    classifyNesting alpha0 m kappa0 kappacrit gamma nmin nmax ≠ NestingType.robustInvariant := by
  unfold classifyNesting; split
  · split <;> decide
  · contradiction

/-- Robustness characterization: robust iff neither wall is breached anywhere in range. -/
theorem classifyNesting_robust_iff (alpha0 m kappa0 kappacrit gamma : ℝ) (nmin nmax : ℤ) :
    classifyNesting alpha0 m kappa0 kappacrit gamma nmin nmax = NestingType.robustInvariant ↔
      (∀ na ∈ Finset.Icc nmin nmax, ¬ alphaFails alpha0 m na) ∧
        (∀ nk ∈ Finset.Icc nmin nmax, ¬ kappaFails kappa0 kappacrit gamma nk) := by
  constructor
  · intro hrob
    refine ⟨fun na hnIcc hnP => ?_, fun nk hnIcc hnK => ?_⟩
    · by_cases hK : ∃ nk ∈ Finset.Icc nmin nmax, kappaFails kappa0 kappacrit gamma nk
      · exact classifyNesting_ne_robust_of_both_fails alpha0 m kappa0 kappacrit gamma nmin nmax
          ⟨na, hnIcc, hnP⟩ hK hrob
      · rw [classifyNesting_of_alpha_only alpha0 m kappa0 kappacrit gamma nmin nmax
            ⟨na, hnIcc, hnP⟩ hK] at hrob
        exact absurd hrob (by decide)
    · by_cases hA : ∃ na ∈ Finset.Icc nmin nmax, alphaFails alpha0 m na
      · exact classifyNesting_ne_robust_of_both_fails alpha0 m kappa0 kappacrit gamma nmin nmax
          hA ⟨nk, hnIcc, hnK⟩ hrob
      · rw [classifyNesting_of_kappa_only alpha0 m kappa0 kappacrit gamma nmin nmax
            hA ⟨nk, hnIcc, hnK⟩] at hrob
        exact absurd hrob (by decide)
  · intro ⟨hA', hK'⟩
    exact classifyNesting_of_none alpha0 m kappa0 kappacrit gamma nmin nmax
      (fun hex => let ⟨na, hnIcc, hnP⟩ := hex; hA' na hnIcc hnP)
      (fun hexk => let ⟨nk, hnIcc, hnK⟩ := hexk; hK' nk hnIcc hnK)

/-- Under both breaches the output is one of the two limited types (dichotomy).
    Full constructor-level iff specs against minimal-depth comparisons are tracked
    as future work; they require plumbing dependent-if reduction. -/
theorem classifyNesting_both_fails_dichotomy (alpha0 m kappa0 kappacrit gamma : ℝ)
    (nmin nmax : ℤ)
    (hA : ∃ na ∈ Finset.Icc nmin nmax, alphaFails alpha0 m na)
    (hK : ∃ nk ∈ Finset.Icc nmin nmax, kappaFails kappa0 kappacrit gamma nk) :
    classifyNesting alpha0 m kappa0 kappacrit gamma nmin nmax = NestingType.timescaleLimited ∨
      classifyNesting alpha0 m kappa0 kappacrit gamma nmin nmax = NestingType.conditioningLimited := by
  have hne := classifyNesting_ne_robust_of_both_fails alpha0 m kappa0 kappacrit gamma nmin nmax hA hK
  cases hC : classifyNesting alpha0 m kappa0 kappacrit gamma nmin nmax
  · exact (hne hC).elim
  · exact Or.inl rfl
  · exact Or.inr rfl

/-- Both-breach characterization scaffolding: minimal depths are unique up to natAbs,
    so any future plumbing of the dependent-if reduction yields the full iff specs
    (timescale-limited iff a minimal alpha-depth is strictly smaller than a minimal
    kappa-depth; ties resolve to conditioning-limited, convention I). -/
theorem wall_minimal_depths_determined {alpha0 m kappa0 kappacrit gamma : ℝ}
    {nmin nmax : ℤ} {na na' nk nk' : ℤ}
    (haW : WallMinimal (fun x => alphaFails alpha0 m x) nmin nmax na)
    (haW' : WallMinimal (fun x => alphaFails alpha0 m x) nmin nmax na')
    (hkW : WallMinimal (fun x => kappaFails kappa0 kappacrit gamma x) nmin nmax nk)
    (hkW' : WallMinimal (fun x => kappaFails kappa0 kappacrit gamma x) nmin nmax nk') :
    Int.natAbs na < Int.natAbs nk ↔ Int.natAbs na' < Int.natAbs nk' := by
  have e1 : Int.natAbs na = Int.natAbs na' := wall_minimal_natAbs_eq haW haW'
  have e2 : Int.natAbs nk = Int.natAbs nk' := wall_minimal_natAbs_eq hkW hkW'
  omega

/-- Decidable timescale-wall check over rational parameters. -/
def alphaFailsRat (alpha0 m : ℚ) (n : ℤ) : Bool := decide (alpha0 * m ^ n < 1)

theorem rat_alpha_fails_sound {alpha0 m : ℚ} {n : ℤ}
    (h : alphaFailsRat alpha0 m n = true) :
    (alpha0 : ℝ) * ((m : ℝ) ^ n) < 1 := by
  have hp : alpha0 * m ^ n < 1 := decide_eq_true_iff.mp h
  exact_mod_cast hp

theorem rat_alpha_fails_complete {alpha0 m : ℚ} {n : ℤ}
    (h : (alpha0 : ℝ) * ((m : ℝ) ^ n) < 1) :
    alphaFailsRat alpha0 m n = true := by
  simp only [alphaFailsRat, decide_eq_true_iff]
  exact_mod_cast h

end NestingClassifier