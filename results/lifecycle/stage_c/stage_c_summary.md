# Stage C (birth into robot body) run summary

## A — eta* tension (Theorem III)

- noise=0.0: argmax at eta* = 0.003 (GRID EDGE — no interior peak observed; ported policies near-optimal, see REPORT panel A)
- noise=0.15: argmax at eta* = 0.003 (GRID EDGE — no interior peak observed; ported policies near-optimal, see REPORT panel A)

## B — W3 floor sweep

- F_MAX=6.0, ported: success 1.00, dist 2.1, saturation 1.00
- F_MAX=6.0, random: success 1.00, dist 1.3, saturation 1.00
- F_MAX=4.5, ported: success 0.67, dist 1.8, saturation 1.00
- F_MAX=4.5, random: success 0.83, dist 1.7, saturation 1.00
- F_MAX=3.0, ported: success 0.67, dist 2.9, saturation 1.00
- F_MAX=3.0, random: success 0.50, dist 3.4, saturation 1.00

## C — N6 corollary (sleep benefit = online_dist - sleep_dist; >0 helps)

- high_overlap: benefit -0.78
- low_overlap: benefit +0.38
- verdict: **corollary NOT confirmed at this scale — report as measured**

## Caveats (honest status)

- n=6 episodes/config; variance estimates are noisy.
- eta_adapt applied to L1 only; L2/L3 keep Stage B defaults.
- Robot-body retuning (k_s=18, b_fwd=0.4) saturates muscles at EVERY
  force ceiling tested (saturation ~1.0 for both arms): the W3 floor on
  this body binds universally rather than selectively — read panel B as
  'no execution margin anywhere', not 'freezing below ceiling X'.
- Ported vs random-init success is comparable at every ceiling: transfer
  conferred no measurable advantage ON THIS BODY SPEC. Whether that is
  friction rectification doing the work or an undertrained source (8x400)
  needs a longer-source ablation before claiming either way.
- target_range fixed at (8,16); smoke tests showed bodies reach near it
  (final distances 1.3-3.4), so panel B differences are not reachability.
- robot body is a SIM stand-in (ROBOT_KW); real-hardware specs would
  replace it wholesale at birth time.