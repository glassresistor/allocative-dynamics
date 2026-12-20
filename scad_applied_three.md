# SCAD Applied Blindly: Eating / Whale Swim+Breathe / Bow & Arrow

Params: eps_floor=0.1. Forward predictions; learning curve held out as a test.
Reproduce: `python3 formal/scad_applied_three.py`. Figure: `scad_applied_three.png`.

## Cross-task tightness ranking (the clean SCAD+ result)
| task | alpha (budget) | kappa_crit (wall) | R (nats/cyc) |
|---|---|---|---|
| bow fast-loop | 1.25 | 1.38 | 0.0781 |
| balance (walk) | 2.00 | 1.92 | 0.1066 |
| swallow gate | 3.00 | 2.73 | 0.1112 |
| whale breathing | 15.00 | 13.05 | 0.1163 |
| catching | 15.00 | 13.05 | 0.0929 |

Tighter alpha -> tighter quality wall -> LESS online rescue -> MORE pure-prediction -> SLOWER to learn online.
The fastest event (bow) is the tightest and hardest to correct; the most forgiving (whale swim/breathe, buoyant + minutes-scale O2 window) is the loosest.

## T1 Eating (human) — a safety-critical DISCRETE gate + a limit cycle + a reach
- swallow: alpha=3.00, kappa_crit=2.73 (TIGHT; mistimed = aspiration). A new kind of wall:
  an all-or-nothing GATE with a hard deadline, not continuous balance.
- chewing: limit cycle -> effective wall ~5 (loose, self-stabilizing rhythm).
- self-feeding: alpha=15.0, kappa_crit=13.05 (visual-motor + grip, like catching).
- FORWARD order: suckling~0.5mo (W3 oral plant present at birth + reflex) < chewing~6mo (W3 jaw/teeth) <= self-feed~10mo (W3 grip/reach).
- NEW clinical prediction: choking/aspiration risk should track swallow-timing kappa (rises with stroke,
  fatigue, neurological damage -> dysphagia). The gate is the same structure as balance but discrete.

## T2 Whales — obligate air-breather in water (precocial)
- swimming: alpha=75.0 (HUGE, buoyant) -> not binding; W3 fluke/tail plant present at birth.
- breathing/surfacing: alpha=15.0, kappa_crit=13.05; REFLEX-triggered (CO2/O2), NOT learned.
- FORWARD: swimming competent ~hours; first breath ~minutes (reflex, not learned); dive-timing optimization over days.
- SCAD ERROR (informative): human-based maturation constants would predict ~months; reality is hours-days
  -> over-predicted by ~48x. Need a PRECOICIAL/ALTRICIAL parameter. Direction right, magnitude wrong.
- Structural insight: the environment DEMANDS both skills at birth (obligate air-breather in water), so W3+reflex
  are more complete at birth than in humans. Breathing is a hardwired reflex; only dive-timing is learned.

## T3 Bow & arrow (early man) — too fast to track -> pure prediction
- arrow flight (10m @ 100 m/s) = 100 ms; correction loop = 80 ms -> alpha_fast=1.25.
- Online channel ~CLOSED (kappa_crit=1.38, R=0.0781) -> NO online rescue; must be set correctly AT RELEASE.
- W3 plant (grip/shoulder/arm) present in adult -> no W3 barrier, but the coordination is not innate -> learned
  from OUTCOME-ONLY feedback (you only see where it landed).
- FORWARD: adult hours-to-weeks. NEW PREDICTION: because alpha_fast~1.2 and feedback is outcome-only,
  per-trial learning is SLOWER than a trackable task -> bowshooting needs MORE practice than ball-catching for equal accuracy.
- Child/early-man: W3 grip/strength sets a kappa floor (~8.0 weak -> ~4.0 strong);
  younger => can't hold the draw => higher effective kappa (a developmental floor, testable).

## Where SCAD is wrong (the informative part)
1. **Precociality magnitude (whales).** Human-based maturation constants over-predict whale development ~48x.
   The framework needs a PRECOICIAL/ALTRICIAL parameter; it gets the DIRECTION (early) right but not the scale.
2. **Discrete vs continuous walls.** SCAD's two walls assume continuous tracking; swallowing is a DISCRETE all-or-nothing
   gate with a hard deadline. The framework handles it by treating the gate as a very-tight-continuous wall, but the
   right object is a *gated sequence* (a new wall type: W4 = timing-gate). This predicts dysphagia/aspiration structure.
3. **Learning rate vs tracking rate.** SCAD+ R(alpha,kappa) is a TRACKING rate; when alpha_fast->0 the task is pure
   prediction and LEARNING proceeds by outcome-only sampling, a different (slower) channel. The framework conflates
   these; the bow result shows they decouple (untrackable-fast skills are harder to learn than trackable ones).

## Falsifiable predictions
1. **Eating order + dysphagia:** suckling < chewing <= self-feeding in development; and aspiration/choking risk tracks
   swallow-timing kappa (rises with stroke/fatigue -> clinical dysphagia). Measure swallow timing dispersion post-stroke.
2. **Whale precociality:** calves swim+surface within hours of birth (not months); a precocial/altricial parameter is
   required for cross-species developmental timing. Test: first-breathe latency vs O2-window scaling across species.
3. **Bow learning difficulty:** per-trial learning rate for a too-fast-to-track projectile should be LOWER than for a
   trackable object at equal kappa; and a child's bow performance should floor at grip strength (W3), not just practice.
4. **Max shot speed:** as in docs 18/19, there is a predicted max projectile speed beyond which online correction is
   impossible (alpha_fast<1) and only prediction works; should scale with 1/(flight time).

## Honest scope
- tau values are physiological order-of-magnitude anchors (central values); the QUALITATIVE results (tightness ranking,
  discrete-gate for swallowing, precociality error, pure-prediction for bow) are robust to exact constants.
- The developmental/learning TIMELINES are forward predictions; where they miss (whale magnitude), the miss is the
  informative output that identifies a missing parameter (precociality) or a missing wall type (timing-gate W4).
- Nothing here claims consciousness. It locates where each skill can exist in parameter space and what gates it.
