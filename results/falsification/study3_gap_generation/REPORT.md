# Study 3 — Does drive emerge from the gap? (N1 clean re-test)

**Run:** 2026-12-22 22:52 · **Reproduce:** `python3 falsification_studies/study3_gap_generation.py`
**Pre-registered rule (falsification_studies/README.md):** Δ = D_autonomous − D_noise with bootstrap CI;
CI includes 0 or separation < 2× seed noise floor → N1 generation mechanism NOT supported in clean
substrate; insufficient achieved seeds → INCONCLUSIVE.

## Design
Error-frame simulation (setpoint is the equilibrium of every condition by construction).
Identical controller everywhere: u = −k·e, k=0.4, no model knowledge. Conditions:
PUPPET (D=0, ξ=0) · NOISE (D=0, ξ>0) · AUTONOMOUS (D(ω)=rotation–dilation, same ξ).
Sweep ω ∈ (0.3, 0.7, 1.1), ξ ∈ (0.05, 0.2); 40 seeds/cell; T=250 steps.

## Verdicts per cell
| Cell | Δ(D_auto−D_noise) | CI95 | sep. ratio | Verdict |
| :-- | --: | :--: | --: | :-- |
| ω=0.3_ξ=0.05 | -0.001 | [-0.001, -0.001] | 0.86 | FALSIFIES N1-as-stated — autonomous dynamics add nothing over plain disturbance |
| ω=0.3_ξ=0.2 | +nan | [+nan, +nan] | nan | INCONCLUSIVE — insufficient achieved seeds |
| ω=0.7_ξ=0.05 | +0.001 | [+0.001, +0.001] | 0.95 | WEAK — Δ CI excludes zero but separation below the pre-registered 2× floor bar |
| ω=0.7_ξ=0.2 | +nan | [+nan, +nan] | nan | INCONCLUSIVE — insufficient achieved seeds |
| ω=1.1_ξ=0.05 | +0.005 | [+0.004, +0.005] | 3.57 | SUPPORTS N1 — autonomous dynamics add persistence beyond plain disturbance |
| ω=1.1_ξ=0.2 | +nan | [+nan, +nan] | nan | INCONCLUSIVE — insufficient achieved seeds |

**Overall:** 1 cell(s) support, 1 falsify N1-as-stated (see per-cell rows).

## Honest caveats
- The proxy measures corrective persistence under unmodeled dynamics — NOT consciousness or
  motivation (README §9 discipline applies in full).
- "Drive" here is operationalized as effort that survives goal attainment; a richer behavioral
  battery could reach different conclusions.
- Cells where no seed achieves the goal within EPS_HOLD are structurally inconclusive at that noise
  level — stationary error variance exceeds the hold tolerance for ANY controller with this gain —
  not a seed-count artifact. They are reported as INCONCLUSIVE, never auto-supported.
- A null result is informative, not embarrassing: it would mean drive-like persistence was an
  artifact of the noisy physics-dominated early setup (particle-brain), exactly what the clean
  re-test was designed to discover.
