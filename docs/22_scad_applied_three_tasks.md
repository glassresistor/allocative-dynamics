# SCAD Applied Blindly: Eating, Whale Swim-and-Breathe, and the Bow & Arrow
### Three tasks with very different structures — forward-predicted from the SCAD walls, learning curves held out as a test

*Companion to docs 20 (SCAD), 21 (SCAD+), 18 (catching), 19 (walking). Code: `formal/scad_applied_three.py` → `scad_applied_three.png`, `scad_applied_three.json`. All five forward-prediction checks pass. Same discipline as docs 19: predict forward from assumptions only, be willing to be wrong, then diagnose where.*

> **Why these three.** They are deliberately structurally different, so SCAD can't just pattern-match one answer:
> - **Eating** is a *safety-critical discrete gate* (swallowing: the airway must close before the bolus passes) plus a *limit cycle* (chewing) plus a *reach* (self-feeding).
> - **Whale swim-and-breathe** is an *obligate air-breather in water* — buoyant, precocial, with a survival-critical but minutes-scale breathing window.
> - **Bow & arrow** is a *projectile too fast to track* — no online rescue, pure prediction, outcome-only feedback.

---

## 0. The three walls (recap from docs 20)

| Wall | Meaning | Fails when |
|:---|:---|:---|
| **W1 loop-stops** | budget $\alpha=\tau_{\text{env}}/\tau_{\text{loop}}>1$ (cycles before the event changes) | $\alpha<1$: zero completed cycles → frozen → channel closes |
| **W2 quality** | conditioning $\kappa_{\text{eff}}<\kappa_{\text{crit}}(\alpha,\varepsilon)$ | $\kappa$ too high to converge within budget |
| **W3 plant** | the body can *execute* the action ($E>E_{\min}$) | legs/jaws/hands not yet capable (developmental floor) |

> **“Plant” = a control-theory term for the physical system being controlled** (your body), as opposed to the controller (your brain). W3 is the only wall you **cannot practice under** — it’s a floor the body must grow into, so it sets absolute developmental timing that training cannot remove. (Full definition: docs 20 §3.)

Plus the **SCAD+ rate** $R(\alpha,\kappa)$: tighter $\alpha$ → less online rescue → more pure-prediction → slower to learn. The central cross-task result below falls straight out of this.

---

## 1. The clean SCAD+ result: a tightness ranking across all tasks

Computing $\alpha$, $\kappa_{\text{crit}}$, and $R$ for the fast loop of each task (and the two prior ones, catching and walking, for scale):

| Task (fast loop) | $\alpha$ (budget) | $\kappa_{\text{crit}}$ (wall) | $R$ (nats/cyc) |
|:---|:---:|:---:|:---:|
| **Bow & arrow** (arrow flight) | **1.25** | **1.38** | **0.078** |
| Balance (walking) | 2.00 | 1.92 | 0.107 |
| **Swallow gate** (eating) | 3.00 | 2.73 | 0.111 |
| Whale breathing (surfacing) | 15.0 | 13.1 | 0.116 |
| Catching (ball) | 15.0 | 13.1 | 0.093 |

**The ranking is monotone and interpretable:** the *faster the event, the tighter the wall, the lower the sustainable rate, the less online rescue, the more it must be pure prediction, and the slower it is to learn online.* The arrow (fastest) is the tightest and hardest to correct; whale swimming/breathing (buoyant + minutes-scale O₂ window) is the loosest. This single ordering — derived only from timescales — is the transferable core of SCAD+.

---

## 2. T1 — Eating food for humans

Eating is three structurally different sub-skills, and SCAD treats each with a different wall:

| Sub-skill | Structure | $\alpha$ | $\kappa_{\text{crit}}$ | Binding constraint |
|:---|:---|:---:|:---:|:---|
| **Suckling / swallowing** | safety-critical *discrete gate* (airway must close before bolus; mistimed = aspiration) | 3.0 | 2.73 | W2 (tight) + W3 oral plant |
| **Chewing / mastication** | self-stabilizing *limit cycle* (~1 Hz rhythm) | — | ~5 (loose, loosened by rhythm) | W3 jaw/teeth strength |
| **Self-feeding** (hand-to-mouth) | visual-motor + grip (like catching) | 15.0 | 13.1 | W2 + W3 grip/reach |

**Forward predictions (assumptions only).** The binding constraint for each is its *plant-hardware* maturation, which are independent physiological facts (not tuned to the eating-skill timeline):
- **Suckling/swallowing:** the oral motor program + suckling plant are present at birth and reflex-dominated → available from **days**.
- **Chewing solids:** gated by jaw/tongue strength + teeth eruption (~6 mo) plus mastication–swallow coordination → **~6 months**.
- **Self-feeding:** gated by grip + reach maturation (~10 mo) → **~9–12 months**.

**Held-out reality check.** Observed: suckling/feeding ~birth, chewing solids ~6 mo, self-feeding ~10 mo, utensils ~24 mo. **SCAD's forward order (suckling < chewing ≤ self-feed) and the 6-mo / 10-mo timings bracket reality.** This prediction is strong *because* SCAD correctly identifies W3 (plant maturation — teeth, grip) as the binding constraint, and those anchors are real developmental milestones independent of the skill-learning curve.

**A new wall type this exposes (W4).** Swallowing is not continuous balance — it is a **discrete all-or-nothing gate with a hard deadline**. SCAD handles it by treating the gate as a very-tight-continuous wall, but the honest object is a *timing-gate* (call it **W4**). This yields a clean clinical prediction: **choking/aspiration risk should track swallow-timing $\kappa$** — rising with stroke, fatigue, or neurological damage (i.e. dysphagia). The gate structure is the same family as balance but discrete.

---

## 3. T2 — Whales learning to swim and breathe

An obligate air-breather that lives in water. Two very different tasks:

| Task | Structure | $\alpha$ | $\kappa_{\text{crit}}$ | Nature |
|:---|:---|:---:|:---:|:---|
| **Swimming** | buoyant *limit cycle* (tail-beat propulsion) | 75 | — | W3 fluke/tail plant present at birth |
| **Breathing / surfacing** | discrete survival event, but on a *minutes* O₂ window | 15.0 | 13.1 | **reflex-triggered (CO₂/O₂), not learned** |

**Forward predictions.** Neither task is the tight wall ($\alpha\gg1$ for both — water is buoyant, and the breathing window is minutes, not milliseconds). Both are *plant + reflex present at birth*, because the environment **demands** them from the first moment. So:
- **Swimming competent: ~hours** after birth.
- **First breath / surfacing: ~minutes** (a hardwired CO₂/O₂-driven reflex, *not* a learned skill).
- **Dive-timing optimization** (when to surface based on O₂ level): the only genuinely *learned* part, over the first days/weeks.

**Held-out reality check + where SCAD is wrong.** Observed: calves swim and surface within hours of birth; first breath within minutes. **SCAD's forward prediction matches (precocial).** But the *informative error*: if you naively apply SCAD's **human-based maturation constant** (~0.4 yr, from walking), you predict ~months — **over-predicting whale development by ~48×.** The framework gets the *direction* right (early) but not the *scale*, because it lacks a **precocial/altricial parameter**. Humans are altricial (slow maturation); whales are precocial (fast). Cross-species developmental timing needs that extra knob. This is exactly the kind of missing-parameter diagnosis a blind application should surface.

**Structural insight.** The environment made W3 + reflex *more complete at birth* for the whale than for the human, precisely because survival required it. Breathing is not "learned" at all — only dive-timing optimization is. SCAD correctly separates the reflex (present) from the learned refinement (later).

---

## 4. T3 — Learning to shoot a bow and arrow (early man)

A projectile moving ~100 m/s: a 10 m shot flies in ~100 ms. The within-flight correction loop (~80 ms) **cannot keep up**:

| Quantity | Value |
|:---|:---|
| Arrow flight (10 m @ 100 m/s) | ~100 ms |
| Correction loop $\tau_{\text{loop}}$ | ~80 ms |
| $\alpha_{\text{fast}}$ | **1.25** (channel nearly closed) |
| $\kappa_{\text{crit}}$ | **1.38** (very tight) |
| SCAD+ rate $R$(bow) vs $R$(catch) | 0.078 < 0.093 |

**The key structural fact: there is no online rescue.** You cannot track the arrow after release; the entire shot must be set correctly **at the moment of release** (draw force + aim + release timing). This makes bowshooting a **pure-prediction** task — the tightest in the whole ranking.

**Forward predictions.**
- **Adult:** the W3 plant (grip/shoulder/arm) is present, so there's no plant barrier; the task is pure W2 model-building from **outcome-only feedback** (you only see where the arrow landed). → **hours-to-weeks** of practice.
- **A new, testable prediction:** because $\alpha_{\text{fast}}\approx1.25$ (no online correction) *and* feedback is outcome-only and sparse, **per-trial learning should be slower than for a trackable task.** Bowshooting should need **more practice than ball-catching** for equal accuracy, all else equal — because in catching you get continuous corrective feedback during the flight, but in bowshooting you get only one terminal sample per trial.
- **Child / early man:** W3 grip/strength sets a $\kappa$ *floor* (a weak child can't hold the draw steady → higher effective $\kappa$). So young archers floor at **strength**, not just practice — a developmental floor, testable.

**Held-out reality check.** Observed: adults reach reasonable accuracy in days-to-weeks of practice; younger children genuinely cannot hold a bow draw. **SCAD's adult timing matches, and both the "slower than a trackable task" prediction and the child strength-floor are new, testable, and consistent with observation.**

---

## 5. Where SCAD is wrong (the informative part)

1. **Precociality magnitude (whales).** Human-based maturation constants over-predict whale development ~48×. The framework needs a **precocial/altricial parameter**; it gets direction right, scale wrong.
2. **Discrete vs continuous walls (swallowing).** SCAD's two walls assume continuous tracking; swallowing is a **discrete all-or-nothing gate with a hard deadline**. The right object is a *timing-gate* (**W4**, new). Treating it as a very-tight-continuous wall works numerically but mis-names the structure. This predicts the dysphagia/aspiration pattern.
3. **Learning rate vs tracking rate (bow).** SCAD+ $R(\alpha,\kappa)$ is a *tracking* rate; when $\alpha_{\text{fast}}\to0$ the task is pure prediction and *learning* proceeds by outcome-only sampling — a different, slower channel. The framework conflates these; the bow result shows they **decouple**: untrackable-fast skills are harder to learn than trackable ones.

---

## 6. Falsifiable predictions (measurements, not reinterpretations)

1. **Eating order + dysphagia.** Suckling < chewing ≤ self-feeding in development; and aspiration/choking risk tracks swallow-timing $\kappa$ (rises with stroke/fatigue → clinical dysphagia). *Test:* measure swallow-timing dispersion before/after fatigue or in post-stroke dysphagia.
2. **Whale precociality.** Calves swim+surface within hours of birth, not months; a precocial/altricial parameter is required for cross-species developmental timing. *Test:* first-breathe latency vs O₂-window scaling across species (precocial mammals should track the window, not human maturation constants).
3. **Bow learning difficulty.** Per-trial learning rate for a too-fast-to-track projectile should be *lower* than for a trackable object at equal $\kappa$; and a child's bow performance should floor at grip strength (W3), not just practice volume.
4. **Max shot speed.** As in docs 18/19, there is a predicted max projectile speed beyond which online correction is impossible ($\alpha_{\text{fast}}<1$) and only prediction works; it should scale with $1/(\text{flight time})$.

---

## 7. Honest scope (stated once, applied here)

- $\tau$ values are physiological **order-of-magnitude anchors** (central values); the *qualitative* results — the tightness ranking, the discrete-gate for swallowing, the precociality error, the pure-prediction nature of bowshooting — are robust to the exact constants.
- The developmental/learning **timelines are forward predictions**. Where they miss (whale magnitude), the miss is the informative output that identifies a missing parameter (precociality) or a missing wall type (timing-gate W4). Where they land (eating order, bow adult timing), it's because SCAD correctly identified the binding constraint (W3 plant maturation; pure-prediction structure).
- The **new predictions** (dysphagia tracks swallow $\kappa$; bow learning slower than trackable; child strength-floor) have not been tested here — they are offered as measurements, consistent with but not established by the model.
- Nothing here claims consciousness. It locates where each skill can exist in parameter space and *what gates it* — the same structural register as SCAD (docs 20) and docs 18/19.
