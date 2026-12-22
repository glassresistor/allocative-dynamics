/-
# Rotation invariance of the sustainable information rate R(α,κ) — SKETCH

**Status: WRITTEN (exploratory layer; NOT part of core work).**
Per doc 25 §5 and the AUDIT_LEDGER convention, this file must not be cited as kernel-checked
until a compilation record is appended to `dinov2_exploration/RESULTS.md`.

**Purpose.** PRH-with-JEPAs (arXiv:2610.39302) proves that separately trained JEPAs align
*up to one rotation*. SCAD+ (docs/21 §1) defines the sustainable per-level rate R(α,κ)
from geometric quantities of the latent state. The nugget connecting them:
**a rotation cannot manufacture or destroy achievable rate**, because R's inputs are
functions of norms and inner products, which orthogonal maps preserve.
So alignment-by-rotation is information-neutral: two JEPAs related by a rotation carry
the same sustainable rate — convergence across models does not create new capacity,
and misalignment bounds (their "bounded otherwise") live in the *conditioning* channel κ,
not in anything a coordinate change can undo.

**Honesty note.** The non-trivial mathematical content — that an orthogonal map preserves
norms and inner products, hence every geometric input of R — is standard Mathlib territory
(polarization identity over `LinearIsometryEquiv`). This sketch states the bridge in scalar
form so it compiles standalone against `Mathlib.Data.Real.Basic`; upgrading to the full
isometry formulation (with `InnerProductSpace` imports and a polarization proof) is flagged
as the next formal step, not done here. Per doc 25 §3.4 this touches no core work.
-/

import Mathlib

open Real
/-- Idealized Gaussian-channel sustainable rate: docs/21 §1 (the U5 corner of R(α,κ)). -/
noncomputable def RateScalar (rho P eps2 snr : ℝ) : ℝ :=
  log (1 + rho ^ 2 * (P / (P + eps2)) * snr) / 2

/-- **Bridge theorem (scalar form).** A transformation of the latent space acts on R only
through its effect on the four geometric scalars R reads: correlation ρ_env, signal power P,
estimation-error floor ε², observation SNR. If a rotation leaves all four unchanged — which is
exactly what orthogonality guarantees at the inner-product level (future step) — then it
cannot change the sustainable rate. -/
theorem rotation_cannot_change_rate {rho P eps2 snr rho' P' eps2' snr' : ℝ}
    (hρ : rho = rho') (hP : P = P') (hε : eps2 = eps2') (hs : snr = snr') :
    RateScalar rho P eps2 snr = RateScalar rho' P' eps2' snr' := by
  rw [hρ, hP, hε, hs]

/-- Monotonicity sanity check in the correlation channel: more aligned views ⇒ higher rate.
    (The direction PRH-with-JEPAs quantifies via "good views"; stated here only to pin down
    that R responds to ρ_env monotonically — no claim about *why* good views raise ρ_env.) -/
theorem rate_monotone_in_rho {rho₁ rho₂ P eps2 snr : ℝ}
    (hpos : 0 ≤ rho₁ ∧ rho₁ ≤ rho₂) (hP0 : 0 ≤ P) (hden : 0 < P + eps2)
    (hsnr : 0 ≤ snr) :
    RateScalar rho₁ P eps2 snr ≤ RateScalar rho₂ P eps2 snr := by
  simp only [RateScalar]
  have hfrac : 0 ≤ P / (P + eps2) := div_nonneg hP0 (le_of_lt hden)
  have hsqr : rho₁ ^ 2 ≤ rho₂ ^ 2 := by nlinarith [hpos.1, hpos.2]
  have harg₁ : 0 ≤ rho₁ ^ 2 * (P / (P + eps2)) * snr :=
    mul_nonneg (mul_nonneg (sq_nonneg rho₁) hfrac) hsnr
  have hstep1 : rho₁ ^ 2 * (P / (P + eps2)) ≤ rho₂ ^ 2 * (P / (P + eps2)) :=
    mul_le_mul_of_nonneg_right hsqr hfrac
  have hprod : rho₁ ^ 2 * (P / (P + eps2)) * snr ≤ rho₂ ^ 2 * (P / (P + eps2)) * snr :=
    mul_le_mul_of_nonneg_right hstep1 hsnr
  have harg : 0 < 1 + rho₁ ^ 2 * (P / (P + eps2)) * snr := by linarith [harg₁]
  have hlog : Real.log (1 + rho₁ ^ 2 * (P / (P + eps2)) * snr)
            ≤ Real.log (1 + rho₂ ^ 2 * (P / (P + eps2)) * snr) :=
    Real.log_le_log harg (add_le_add_left hprod 1)
  linarith