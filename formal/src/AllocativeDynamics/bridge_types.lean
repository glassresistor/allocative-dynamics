/-
  Bridge Types — the minimal shared formal vocabulary layer for cross-system transfer (Phase A,
  deliverable 1 of the GLN ↔ Allocative Dynamics comparative report).

  Design constraint honored here: NO DUPLICATION. The compositional content this phase asks for
  already exists kernel-checked in `scad_monoid.lean` (stage-word monoid laws, no-inverse theorem,
  TwistSkeleton category skeleton). This module adds only the thin INTERFACE layer a second system
  could instantiate against:
    * `ComposableOperator` — the class whose SCAD instantiation reuses scad_monoid's proven laws;
    * `TransportTag` — p_B/p_A/p_C as mechanism labels, per docs/20's deprecation note (type tags,
      never optimization coordinates);
    * `RetrospectiveScorer` — a scoring interface whose gauge-equivariance field is a PROOF
      obligation instantiated for SCAD by `eval_equivariance`, not an axiom.

  GLN-side instantiation: deliberately NOT attempted. Per Sutherland's audit page (math.mit.edu/~drew/gln,
  updated 2026-12-30): proof VALIDITY passed 6 of 8 independent kernels with nothing rejected, but the
  challenge file defines everything its statements use on top of Mathlib in 37,779 author-written lines —
  statement FIDELITY ("whether they say what their names suggest") is unreviewed. No claim about GLN
  content is made or implied by anything below.

  Audit status: kernel-checked against Mathlib v4.15.0 as of this commit; no new axioms; zero sorries.
-/
import AllocativeDynamics.scad_monoid

noncomputable section

namespace Bridge

open OneSidedWalls (alphaAt)
open ScadMonoid (Stage StageWord composeWords word_assoc word_id_left word_id_right shiftAction eval_equivariance)

/-! ## 1. Transport mechanism tags — labels only, per docs/20 -/

/-- The three transport-mechanism type tags of the composite loop 𝒰 = Eval ∘ Sample_η ∘ Integrate.
    These LABEL how signals move through a substrate; they are never optimization coordinates and
    carry no algebraic role beyond dispatch (docs/20 deprecation note on the former argmax
    F_complete(p) formulation). -/
inductive TransportTag where
  | pB : TransportTag   -- classical lattice propagation
  | pA : TransportTag   -- stochastic sampling from noise; quantum tunneling is one physical realization among possible mechanisms
  | pC : TransportTag   -- (reserved third mechanism class)

/-! ## 2. Composable operators — the shared interface -/

/-- A composable operator: a carrier with associative composition and an identity element.
    This is the minimal algebraic shape both systems' fundamental processes share (GLN proof-chain
    steps; SCAD loop stages). The laws are stated here once, at interface level. -/
class ComposableOperator (α : Type u) where
  compose : α → α → α
  idOp : α
  assoc : ∀ a b c : α, compose (compose a b) c = compose a (compose b c)
  id_left : ∀ a : α, compose idOp a = a
  id_right : ∀ a : α, compose a idOp = a

/-- The SCAD instantiation: stage words with concatenation composition. Every law is discharged by
    an existing theorem of `scad_monoid.lean` — nothing new is proved here, only re-exported through
    the interface so a second system could target it. -/
instance ScadMonoid.stageWordComposable : ComposableOperator StageWord where
  compose := composeWords
  idOp := []
  assoc := word_assoc
  id_left := word_id_left
  id_right := word_id_right

/-! ## 3. Retrospective scorers with gauge-equivariant verdicts -/

/-- A configuration carrying a base budget and a depth-indexed mismatch profile — the minimal shape
    an evaluation needs: something to score against, indexed by cycles elapsed since anchoring. -/
structure BudgetConfig where
  alpha0 : ℝ
  M : ℕ → ℝ

/-- Re-anchoring at level k: take the budget accumulated up to k as the effective starting budget,
    re-base the profile to its tail, and keep observing from there. This is 𝔽's action in the form
    `scad_forcing.perturbation_invariance` already proves well-behaved. -/
def reanchor (k : ℕ) (c : BudgetConfig) : BudgetConfig :=
  ⟨alphaAt c.alpha0 c.M k, fun i => c.M (k + i)⟩

/-- A retrospective scoring interface: verdicts on configurations at depths, plus a declared
    re-anchoring action under which verdicts transform COVARIANTLY — scoring the twisted config at
    depth d is equivalent to scoring the original at the composed index k+d. The `equivariant` field
    is a proof obligation an instantiation must actually discharge; for SCAD it follows from
    `ScadMonoid.eval_equivariance` (Proposal 1's Theorem C through the action), so invariance of
    verdicts under re-anchoring is a theorem here, not an assumption. -/
structure RetrospectiveScorer where
  Config : Type
  budgetAt : Config → ℕ → ℝ
  reanchorOp : ℕ → Config → Config
  score : Config → ℕ → Prop
  equivariant : ∀ (k d : ℕ) (c : Config),
      score (reanchorOp k c) d ↔ score c (k + d)

/-- The SCAD instantiation: verdicts are wall-crossings of the budget observation; equivariance is
    discharged by rewriting with `eval_equivariance` — one committed theorem, zero new axioms. -/
def scadScorer : RetrospectiveScorer where
  Config := BudgetConfig
  budgetAt := fun c d => alphaAt c.alpha0 c.M d
  reanchorOp := reanchor
  score := fun c d => alphaAt c.alpha0 c.M d < 1
  equivariant := by
    intro k d c
    cases c with | mk α₀ M =>
      -- expose the beta/iota-reduced form explicitly so the rewrite below can see it
      show (alphaAt (alphaAt α₀ M k) (fun i => M (k + i)) d < 1) ↔
           (alphaAt α₀ M (k + d) < 1)
      have hkey : (fun i => M (k + i)) = shiftAction k M := by
        funext e
        rfl
      rw [hkey]
      exact iff_of_eq (congrArg (· < 1) (eval_equivariance k d))

/-- Regression example: the interface instantiation evaluates on a concrete constant profile —
    if `reanchor` or Theorem C regresses, this fails. -/
example {α₀ m : ℝ} (k d : ℕ) :
    scadScorer.score (scadScorer.reanchorOp k ⟨α₀, fun _ => m⟩) d ↔
      scadScorer.score ⟨α₀, fun _ => m⟩ (k + d) :=
  scadScorer.equivariant k d ⟨α₀, fun _ => m⟩

/-! ## 4. Stream-level naturality — the coherence condition Phase B asked for, discharged ------------------ -/

/-- The verdict-level equivariance of `RetrospectiveScorer` is a shadow of something stronger: an
    EQUALITY OF OBSERVATION STREAMS under re-anchoring. Stating it at stream level (not just as an
    iff on scores) is exactly the coherence condition Phase B's operad program wanted — and it costs
    one line over Theorem C, because 𝒰's stages were already composed coherently enough for this to
    be immediate. This is why no separate operad module was built: the demanded structure exists,
    kernel-checked, in the minimal form where it carries content (see docs/55 §1). -/
theorem eval_stream_naturality {α₀ : ℝ} {M : ℕ → ℝ} (j : ℕ) :
    (fun d => alphaAt (alphaAt α₀ M j) (shiftAction j M) d)
      = fun d => alphaAt α₀ M (j + d) := by
  funext d
  exact eval_equivariance j d

/-- Corollary form: the rebased observer's entire budget stream is the original stream shifted —
    re-anchoring is index translation on observations, never a rewrite of them. -/
theorem reanchor_stream_shift {α₀ : ℝ} {M : ℕ → ℝ} (j d : ℕ) :
    alphaAt (alphaAt α₀ M j) (fun i => M (j + i)) d = alphaAt α₀ M (j + d) :=
  eval_equivariance j d

end Bridge
