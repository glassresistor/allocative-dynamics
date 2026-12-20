# Human Visual-Motor Model: Ball Catching from the Variable-k / Variable-κ Walls

Params: λ=0.0, ε_floor=0.1. Deterministic.
Reproduce: `python3 formal/visual_catching_model.py`. Figure: `visual_catching_model.png`.

## A. Participation (loop-stops wall): α_n = T_ball/τ_loop,n
| level | τ_loop (ms) | anchor |
|---|---|---|
| L0  Photoreceptors (cones) | 50 | cone phototransduction + response peak ~40-80ms |
| L1  RGC + optic nerve | 20 | ganglion spike latency; short optic conduction |
| L2  LGN | 10 | relay, minimal integration |
| L3  V1 | 40 | simple/complex cell integration window ~30-50ms |
| L4  V2/V3 | 50 | +10-15ms per cortical stage |
| L5  V4 (form/color) | 60 | higher visual form processing |
| L6  MT/V5 (motion) | 80 | motion integration window ~50-100ms |
| L7  Parietal intercept | 200 | LIP/7a evidence accumulation ~100-300ms |
| L8  Premotor planning | 150 | motor plan formation ~100-200ms |
| L9  Motor+muscle exec | 80 | corticomuscular 20-40ms + contractile 50ms |
| prefrontal (deliberative) | 800 | willful re-planning |

For a fast throw (~600 ms), all visual + parietal + motor levels still get ≥1 cycle (α>1); only slow prefrontal deliberation (α=0.75<1) drops out. => the binding constraint for catching is the QUALITY wall (κ), not the loop-stops wall, except at the very top of the hierarchy.

## B. Quality wall of the fast within-throw loop (τ_fast=60 ms)
| throw | α_fast | κ_crit | untrained κ=50 | trained κ=6 |
|---|---|---|---|---|
| fast (30 m/s) | 10.00 | 8.72 | MISS | CATCH |
| medium (20 m/s) | 15.00 | 13.05 | MISS | CATCH |
| slow (10 m/s) | 16.67 | 14.50 | MISS | CATCH |

An untrained fast loop **misses** even though it has plenty of cycles (α_fast≫1): its κ is over the wall. Training (cerebellar internal model + gain normalization) compresses κ below the wall and the **same hardware catches**. => hand-eye coordination, in this framing, is κ reduction, not more speed.

## C. 'How long before a human could catch a ball?' — three timescales
1. **Execution (per throw)** = the flight time: ~0.6 s (fast) to 1.0 s (slow). A skilled catcher   catches within one flight; no extra time is needed once both walls are inside.
2. **Skill acquisition (practice)**: the slow per-throw learning loop converges in   N=ln(ε_floor)/ln(ρ) throws:
      - ρ=0.7: **6 throws** ≈ 19 s of active practice
      - ρ=0.8: **10 throws** ≈ 31 s of active practice
      - ρ=0.9: **22 throws** ≈ 66 s of active practice
   For an adult with mature hardware, the *motor-skill* part is minutes to a few hours.
3. **Developmental maturation**: catching emerges when BOTH walls are crossed — hardware α   is NOT the gate (α_fast≫1 at every age -- throws are slow relative to even an infant's loop);
   the gate is κ: the internal-model circuit that reduces effective κ matures over years, with a
   maturation floor you cannot practice under. Model crossover ≈ 3.1 years, inside the
   observed first-catches ~2-4 yr / reliable ~5-7 yr window (order-of-magnitude).

## Falsifiable predictions
1. A person/child who *cannot yet* catch should sit **right at the κ wall** — effective κ just above   κ_crit (internal model not yet formed). For ball catching α is almost never the gate (throws are slow),   so the binding constraint is κ, and it matures over years with a floor you cannot practice under.
   Targeted intervention on the binding wall (more/varied practice to lower κ; or maturation to lower its   floor) should move them across.
2. **Cerebellar damage** should raise effective κ (remove the internal-model κ-reducer) and turn   catches into misses *without* changing α — a clean dissociation of the two walls in one subject.
3. **Speeding the ball** lowers α_fast and thus κ_crit, so there is a predicted maximum throw speed
   beyond which even a trained controller misses (κ_eff > κ_crit(T_ball)). Measure it; it should
   track 1/T_ball.

## Honest scope
- τ_loop values are established physiological ranges (central values used); they are the solid part.
- κ values (50 untrained, 6 trained) are **order-of-magnitude assumptions** about the anisotropy of   the command→outcome intercept landscape, NOT measurements. Measurement method: drive the motor
   system with structured commands, fit the local quadratic command→catch-error map, take the Hessian
   eigenvalue ratio. That measurement — not this model — is what would make κ empirical.
- The developmental crossover uses labeled myelination/experience assumptions; it reproduces the
   observed window but is an illustration, not a precise age prediction.
