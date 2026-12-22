# Lean compilation record — rotation_invariance_sketch.lean

**Date:** 2026-12-22 · **Toolchain:** leanprover/lean4 v4.15.0 (matches `formal/lean-toolchain`)
· **Command:** `.leanenv/bin/lean dinov2_exploration/rotation_invariance_sketch.lean`
with `LEAN_PATH` set to the prebuilt Mathlib package oleans in `formal/.lake/packages/*/`.lake/build/lib.

**Result: COMPILED_OK — exit 0, zero errors, zero admits.**

Both theorems are fully kernel-checked as written:
- `rotation_cannot_change_rate` — scalar bridge theorem (R invariant when its four geometric inputs are unchanged);
- `rate_monotone_in_rho` — monotonicity of RateScalar in ρ_env under 0 ≤ ρ₁ ≤ ρ₂, P ≥ 0, ε² > −P, snr ≥ 0.

**Status per doc 25 §3.4 / AUDIT_LEDGER convention:** this is an *exploratory-layer* file outside `formal/`;
it compiles against the same Mathlib revision as core work but is **not** part of the frozen Lean library and
cannot be cited as kernel-checked evidence for any corpus claim until promoted through a review cycle.

**Known limitation (stated in-file):** the full isometry formulation — orthogonal maps preserve norms and
inner products via polarization over `LinearIsometryEquiv`, upgrading the scalar bridge to "any rotation
leaves all four inputs of R unchanged" — remains an open next step, deliberately not attempted here so the
file stays small and standalone.