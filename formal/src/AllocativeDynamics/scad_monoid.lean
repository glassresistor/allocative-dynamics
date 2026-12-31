/-
  SCAD Monoid Algebra — the composite loop 𝒰 as a stage-word monoid, its gauge action on depth
  profiles, and the equivariance packaging of anchor invariance.

  Program C of docs/52 (mathematical programs beyond wet lab). Builds on committed modules:
    * `scad_forcing.AdmissiblePerturbation` / `obsFrom` — the anchor-twist class 𝔽;
    * `one_sided_walls.crossing_criterion_anchor_invariant` — Proposal 1's Theorem C.

  Deprecation compliance: Eval/Sample/Integrate appear here only as PHASES of the composite loop,
  and p_B/p_A/p_C remain transport-mechanism type tags (docs/20). No stage or label is ever used as
  an optimization coordinate; nothing in this module revives the deprecated argmax F_complete(p)
  formulation.

  Audit status: every declaration that compiles is kernel-checked against Mathlib v4.15.0 as of this
  commit. No new axioms introduced; no `sorry` anywhere.
-/
import AllocativeDynamics.scad_forcing

noncomputable section

namespace ScadMonoid

open OneSidedWalls (alphaAt crossing_criterion_anchor_invariant)
open ScadForcing (Hierarchy obsFrom AdmissiblePerturbation twist_composition perturbation_invariance)

/-! ## 1. The stage-word monoid: no inverse is the theory, not a bug -------------------------- -/

/-- The three phases of the composite loop 𝒰 = Eval ∘ Sample ∘ Integrate as an inductive carrier.
    Phase labels only — they carry no algebraic role beyond word formation and are NOT optimization
    coordinates (docs/20 type-definition note). -/
inductive Stage where
  | integrate : Stage
  | sample    : Stage
  | eval      : Stage

/-- A stage word: a finite admissible composition of loop phases. Composition is concatenation;
    words act right-to-left in the usual ∘ convention, so 𝒰 itself is `uWord` below. -/
abbrev StageWord := List Stage

def composeWords (w₁ w₂ : StageWord) : StageWord := w₁ ++ w₂

theorem word_assoc (w₁ w₂ w₃ : StageWord) :
    composeWords (composeWords w₁ w₂) w₃ = composeWords w₁ (composeWords w₂ w₃) := by
  simp [composeWords, List.append_assoc]

theorem word_id_left (w : StageWord) : composeWords [] w = w := rfl

theorem word_id_right (w : StageWord) : composeWords w [] = w := by
  simp [composeWords]

/-- 𝒰 as a stage word. -/
def uWord : StageWord := [Stage.eval, Stage.sample, Stage.integrate]

example : uWord ≠ [] := by simp [uWord]

/-- THE NO-INVERSE THEOREM: in the stage-word monoid only the empty word is invertible — you cannot
    un-evaluate. This is the precise algebraic content of "Eval ∘ Sample ∘ Integrate has no inverse,"
    and why 𝒰's fidelity questions are stability/contraction questions (Parts 2–3 below) rather than
    group-theoretic ones: the loop lives in a monoid whose unit group is trivial. -/
theorem stage_monoid_not_group {w v : StageWord} (h : composeWords w v = []) :
    w = [] ∧ v = [] := by
  rw [composeWords] at h
  cases w with
  | nil => exact ⟨rfl, h⟩
  | cons a as => cases v <;> cases h

example : ¬ ∃ v : StageWord, composeWords uWord v = [] := by
  intro hex
  rcases hex with ⟨v, h⟩
  have hw : uWord = ([] : StageWord) := (stage_monoid_not_group h).1
  have hl : uWord.length = ([] : StageWord).length := congrArg List.length hw
  have h3 : uWord.length = 3 := rfl
  rw [h3] at hl
  exact absurd hl (by decide)

/-! ## 2. The gauge action: anchor twists as a monoid action on depth profiles ------------------ -/

/-- Re-anchoring by j acts on depth profiles by precomposition with the shift — the action carried
    by the admissible perturbation class 𝔽 of `scad_forcing`. Gauge symmetries are invertible in
    principle (a twist can be undone); evaluation phases are not (Part 1). Both algebraic facts at
    once is the point: SCAD's symmetry group acts on how you LOOK at a hierarchy, never on what it
    does. -/
def shiftAction (j : ℕ) : (ℕ → ℝ) → (ℕ → ℝ) := fun x d => x (j + d)

theorem shift_comp (j₁ j₂ : ℕ) (x : ℕ → ℝ) :
    shiftAction j₁ (shiftAction j₂ x) = shiftAction (j₁ + j₂) x := by
  funext d
  simp only [shiftAction]
  congr 1
  omega

theorem shift_id : shiftAction 0 = id := by
  funext x d
  simp [shiftAction]

/- The two theorems above are exactly the monoid-action laws for (ℕ, +) acting on depth profiles by
   re-anchoring: compatibility and identity. Together with `twist_composition` from scad_forcing they
   axiomatize 𝔽's action structure without importing any group machinery — there is no inverse law
   to satisfy, exactly as for a monoid action. -/

/-! ## 3. Gauge equivariance — Theorem C packaged as naturality ---------------------------------- -/

/-- EVALUATION IS NATURALLY EQUIVARIANT UNDER THE GAUGE ACTION: re-basing the budget at anchor j and
    evaluating the shifted profile equals evaluating the original hierarchy at the composed index.
    This is Proposal 1's Theorem C restated through `shiftAction` — naturality of evaluation with
    respect to 𝔽, i.e., what "anchor choice is a bounded nuisance" means operationally. -/
theorem eval_equivariance {α₀ : ℝ} {M : ℕ → ℝ} (j n : ℕ) :
    alphaAt (alphaAt α₀ M j) (shiftAction j M) n = alphaAt α₀ M (j + n) := by
  have hkey : shiftAction j M = fun i => M (j + i) := by
    funext d
    rfl
  rw [hkey]
  exact crossing_criterion_anchor_invariant

/-- The wall-crossing criterion is invariant under the gauge action as an iff — evaluations that
    survive every admissible re-anchoring are exactly the ones earning evaluation status (Program C's
    forcing-invariance standard, now in action form). -/
theorem crossing_gauge_iff {α₀ : ℝ} {M : ℕ → ℝ} (j n : ℕ) :
    alphaAt (alphaAt α₀ M j) (shiftAction j M) n < 1 ↔ alphaAt α₀ M (j + n) < 1 := by
  rw [eval_equivariance]

/-- Regression example: the equivariance specializes on constant profiles to a pure index identity —
    if this ever breaks, either `shiftAction` or Theorem C regressed. -/
example {α₀ m : ℝ} (j n : ℕ) :
    alphaAt (alphaAt α₀ (fun _ => m) j) (shiftAction j (fun _ => m)) n
      = alphaAt α₀ (fun _ => m) (j + n) :=
  eval_equivariance j n

/-! ## 4. Category skeleton: profiles as objects, twists as morphisms --------------------------- -/

/-- Morphism x ⟶ y between depth profiles: an anchor twist carrying x to y. Every morphism is
    determined by its shift; composition composes shifts additively (Part 2's laws). This is the
    "twist-and-evaluate" category of docs/52 Program C in skeleton form — lifting it to Mathlib's
    `CategoryTheory.Category` is mechanical (hom x y := {j // shiftAction j x = y}) and deferred
    deliberately: no theorem below needs the class instance, only its laws. -/
def ProfileHom (x y : ℕ → ℝ) : Type := { j : ℕ // shiftAction j x = y }

/-- Composition of profile morphisms: apply f's twist then g's; shifts add in reverse order because
    composition is right-to-left. Kernel-checked membership proof via `shift_comp`. -/
def profileComp {x y z : ℕ → ℝ} (f : ProfileHom x y) (g : ProfileHom y z) : ProfileHom x z :=
  ⟨g.val + f.val, by
    have e1 : shiftAction (g.val + f.val) x = shiftAction g.val (shiftAction f.val x) :=
      (shift_comp g.val f.val x).symm
    rw [e1, f.property, g.property]⟩

/-- Identity morphism at every profile: the zero twist. -/
def profileIdHom (x : ℕ → ℝ) : ProfileHom x x := ⟨0, by funext d; simp [shiftAction]⟩

theorem profileComp_assoc {x y z w : ℕ → ℝ} (f : ProfileHom x y) (g : ProfileHom y z)
    (h : ProfileHom z w) :
    profileComp (profileComp f g) h = profileComp f (profileComp g h) := by
  cases f with | mk j₁ hf =>
  cases g with | mk j₂ hg =>
  cases h with | mk j₃ hh =>
  apply Subtype.ext
  simp only [profileComp]
  omega

theorem profile_id_comp_left {x y : ℕ → ℝ} (f : ProfileHom x y) :
    profileComp (profileIdHom x) f = f := by
  cases f with | mk j hj =>
  apply Subtype.ext
  simp only [profileComp, profileIdHom]
  omega

theorem profile_id_comp_right {x y : ℕ → ℝ} (f : ProfileHom x y) :
    profileComp f (profileIdHom y) = f := by
  cases f with | mk j hj =>
  apply Subtype.ext
  simp only [profileComp, profileIdHom]
  omega

/-- The five category laws bundled as a skeleton record: objects are depth profiles, morphisms
    anchor twists carrying one profile to another. Lifting this to Mathlib's `CategoryTheory.Category`
    is mechanical and deferred deliberately — no theorem in this module needs the class instance,
    only its laws, which are all proven above with zero admits. -/
structure TwistSkeleton where
  Hom : (ℕ → ℝ) → (ℕ → ℝ) → Type
  comp : ∀ {x y z}, Hom x y → Hom y z → Hom x z
  idHom : ∀ x, Hom x x
  comp_assoc : ∀ {x y z w} (f : Hom x y) (g : Hom y z) (h : Hom z w),
      comp (comp f g) h = comp f (comp g h)
  id_comp_left : ∀ {x y} (f : Hom x y), comp (idHom x) f = f
  id_comp_right : ∀ {x y} (f : Hom x y), comp f (idHom y) = f

/-- The skeleton instantiated: all five laws hold by the standalone theorems above.
    Zero admits; zero new axioms. -/
def twistSkeleton : TwistSkeleton where
  Hom := ProfileHom
  comp := @profileComp
  idHom := profileIdHom
  comp_assoc := @profileComp_assoc
  id_comp_left := @profile_id_comp_left
  id_comp_right := @profile_id_comp_right

end ScadMonoid
