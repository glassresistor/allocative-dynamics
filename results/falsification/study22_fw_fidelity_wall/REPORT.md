# Study 22 — Freidlin–Wentzell quasipotential as the fidelity wall: INVALID-INSTRUMENTATION (scheme defect, documented)

**Run:** deterministic exact-rational-free simulation; fixed seed 20261230. **Reproduce:** `python3 falsification_studies/study22_fw_fidelity_wall.py` (~11 s).
Pre-registration frozen in the script docstring (docs/52 Program B). Verdict rules read verbatim from that file; no rule, threshold, or config was re-tuned after execution.

## Frozen verdict rules outcome

| Rule | Criterion | Outcome |
| :--: | :-- | :-- |
| V-S22a | Dijkstra quasipotential within 5% of analytic separable quadratic (gradient case) | **FAILED** — max relative deviation **132.3%** over ~1000 compared nodes, at both σ = 0.5 and σ = 0.8 |
| V-S22b | ln τ_exit vs ΔV_eff slope ∈ [0.7, 1.4] with R² ≥ 0.9 (pooled) | **FAILED** — pooled slope **0.400**, R² = 0.864; per-config slopes 0.377 / 0.343 |

**Verdict: INVALID-INSTRUMENTATION** per the frozen rule, recorded verbatim in results.json. Both failures trace to identifiable instrumentation defects below — not to a failure of Freidlin–Wentzell theory itself.

## Diagnosis (evidence, all deterministic)

### 1. The deviation is a scheme artifact, not noise-scaling physics
V_num/V_analytic ratios are **σ-independent** at fixed grid (identical values for σ = 0.05 vs 0.1; for σ = 0.2 vs 0.4) — both cost fields scale as 1/σ² exactly like the analytic rate function, so any discrepancy is geometric/discretization, not physical.

### 2. Grid refinement makes it WORSE (h-divergence)
At fixed x and σ = 0.05, refining h: ratios at x = 2 grow **1.23 → 1.75 → 2.89 → 5.22** for h = 0.2 → 0.1 → 0.05 → 0.025. A convergent scheme must approach the analytic value; this one diverges ~linearly in path length.

### 3. Root cause: uniform-grid action minimization is ill-posed for contracting maps
For e_{t+1} = λe_t + ξ_i.i.d.(0,σ²), Cauchy–Schwarz on the endpoint constraint Σλ^{n−1−j}ξ_j = x gives the exact infimum over ALL schedules and all n:
**inf action = x²(1−λ²)/(2σ²)** (vs one-hop x²/(2σ²)) — attained by an exponentially weighted noise schedule ξ_j ∝ λ^{n−1−j}, i.e., creep-then-jump paths. Uniform 8-neighborhood staircases cannot represent such schedules: each refined staircase pays a drift-correction tax ~linear in step count, which is why refinement diverges instead of converging.

### 4. The missing-measure-factor hypothesis was tested and rejected
Adding the per-step likelihood term +½log(2πσ²) to every edge cost (the natural candidate fix for path-counting bias) makes divergence **worse**: ratios at x = 0.5 grow 14.8 → 36.0 → 71.1 for h = 0.2 → 0.1 → 0.05 at σ = 0.8. Rejected as root cause.

### 5. Secondary mechanism: right-censoring in the scaling fit
At B = 3.5, σ = 0.5 only **9 of 150** trajectories exited within T_MAX = 60k steps; τ_mean over exiters is censored-low and noisy (n = 9). The frozen validity gate checked barrier height and finiteness but NOT an exit-count floor — so this point entered aggregation with a biased ln τ, compressing the pooled slope. Recorded here because it compounds mechanism 1–2; future rules must include n_exited ≥ some floor.

### Descriptive (no pass/fail): non-conservativeness measure
A(r) = max−min of V over directions: at c = 0.3, A(2) = 5.47 (σ=0.5), 2.14 (σ=0.8) — strongly anisotropic landscapes as expected without a potential. Caveat: even the gradient case has a nonzero elliptical baseline because λ ≠ μ makes s_x ≠ s_y; no c = 0 comparison was recorded, so these numbers are context, not evidence.

## Follow-up design (Study 22b — spec only, NOT executed; pre-registration discipline applies when run)
1. **Gradient case without any grid:** the infimum action has a closed form (above) — validate escape statistics against x²(1−λ²)/(2σ²)-type barriers directly; zero discretization error.
2. **Non-gradient 2D:** either (a) exact one-dimensional reduction along dominant escape directions with approximation status labeled, or (b) HJB/eikonal PDE solver in the continuous-time embedding where FW theory is standard — chosen scheme must be pre-registered before execution.
3. **New frozen rules** must add: exit-count floor per point; weak-noise regime specification (barrier ≥ k/σ² with k stated); and a convergence check under refinement as part of the rule, not post-hoc diagnostics.

## What this does NOT do
- Does not falsify Freidlin–Wentzell theory — only my uniform-grid validation scheme for discrete contracting maps.
- Touches no corpus claim: Theorems I/III/tension and the superseded basin-monotonicity note are unaffected; docs/52 Program B remains open with this run recorded.
- Was NOT wired into scripts/verify.sh yet, deliberately: wiring a study whose machinery is documented as defective would bake its artifacts in as expected outputs until Study 22b's corrected scheme lands. Re-wire when the verdict becomes meaningful.