# Walking from the Variable-k / Variable-κ Walls — a forward prediction

Params: λ=0.0, ε_floor=0.1. Deterministic. Held-out reality check at the end.
Reproduce: `python3 formal/walking_model.py`. Figure: `walking_model.png`.

## 1. Why walking is a harder convergence problem than catching
- BALANCE fast loop: α_fast = τ_env/τ_loop = 200/100 = **2.00** -> κ_crit = **1.92** (TIGHT).
- CATCHING fast loop: α_fast = 900/60 = **15.00** -> κ_crit = **13.05**.
- **Paradox:** a controller with κ_eff=6 CATCHES a medium ball (6<13.1) but FALLS on balance (6>1.9).  Catching-competent ≠ balancing-competent: different α -> different κ-reducer needed.
- Walking needs a THIRD wall (W3, plant-hardware): legs/trunk must be able to EXECUTE the  counter-torque. Ball catching had no W3 (eyes/hands present at birth; load-bearing legs are not).

## 2. Birth->walking: forward predictions (assumptions only)
- **NAIVE** (reuse docs-18 catching assumptions: cortical τ_mat=1.2y, one-shot  wall 1.92): predicts walking at **~5.7 years**. *(willing-to-be-wrong)*
- **CORRECTED** (Fix 1: gait is a self-stabilizing limit cycle -> effective wall ~5;  Fix 2: balance reducer = spinal/vestibular reflex + plant, matures in months τ_mat~0.4y):  predicts walking at **~1.1 years**.

## 3. Trauma->walking again: classify by which wall broke (adult, floor already low)
| case | lesion | wall broken | predicted recovery |
|---|---|---|---|
| A | stroke / cerebellar (plant intact) | W2 (quality) only | **days-weeks**, full; does NOT repeat the developmental curve |
| B | amputation / fracture (plant changed) | re-fit W2 (+maybe W3 down) | **weeks-months** (re-fitting, not reloading) |
| C | SCI / execution lesion | W3 (plant-hardware/execution) | **plateau** at a compensatory ceiling; only hardware bypass moves it |
- **Asymmetry:** developmental walking ~1 yr (the κ floor must GROW) vs adult relearning after pure  model damage ~weeks (floor already low). Relearning should be MUCH faster than original learning.

## 4. Reality check (held out during derivation)
- observed: head~4mo, sit~6mo, stand~9mo, cruise~10mo, independent steps~12.5mo, walking well~18mo.
- NAIVE ~68 mo -> **WRONG by ~5.5x** (too late).
- CORRECTED ~13 mo -> brackets the observed first-steps window.

## 5. Where we are wrong (the informative part) — three findings
1. **Missing plant-hardware term (W3).** The docs-17/18 α is about *computation* loop time; walking   needs a *plant capability* dimension (can the legs execute the torque?). Without W3 the model cannot   predict absolute timing, only ordering + the trauma asymmetry. This is the main gap.
2. **One-shot vs limit cycle.** Treating each step as a one-shot convergence makes the wall too tight   (κ_crit~1.9); gait is a self-sustained rhythm with its own stability, so the effective wall   is looser (~5). The naive over-prediction is mostly this + the maturation constant.
3. **Reflex vs circuit maturation.** Balance's reducer is spinal/vestibular REFLEX coordination with a   maturing plant (months), NOT the ~1.2y cortical visual-motor circuit. Reusing the cortical τ_mat is   what pushed the naive prediction to ~6y.
- **Self-tuning speed knob:** unlike catching, you can walk slower to raise α -> W1 is SOFT for walking;  standing is the α→∞ limit. My fixed-α treatment overstates how binding W1 is.
- **Mis-attributed reducer:** carrying over 'walking is κ-gated by the same circuit as catching' is WRONG —  balance uses a vestibular/proprioceptive/spinal loop, not the visual intercept circuit. Vision is secondary  for infant balance (they walk before vision-guided reaching is strong).

## 6. Falsifiable predictions
1. **Catching≠balancing dissociation:** a person/subject who catches well but has impaired fast balance   (and vice versa) should show κ_eff on the SAME side of its task's κ_crit in each domain — measurable by   per-task intercept/balance error-landscape anisotropy.
2. **Relearning asymmetry:** after pure internal-model damage (stroke/cerebellar) an adult relearns walking   in weeks, NOT a repeat of the ~1y developmental curve. Measure recovery time; it should be ≈ order-of-   magnitude faster than development.
3. **SCI plateau:** execution-wall (W3) lesions should plateau at a compensatory ceiling that practice alone   does not move, but external plant augmentation (exoskeleton = added E) does. A clean W2-vs-W3 dissociation.
4. **Max safe gait speed:** as in docs 18, there is a predicted top walking/running speed where α_fast drops   and κ_crit falls below κ_eff -> loss of balance; should scale with 1/(fall window).

## Honest scope
- τ_env,bal (~200 ms) and τ_fast,bal (~100 ms) are physiological ASSUMPTIONS (fall physics + vestibulo-  spinal latency), central values. The QUALITATIVE result (balance wall tighter than catching; W3 needed) is  robust to the exact constants.
- The corrected developmental number (~1y) depends on two labeled assumptions (limit-cycle loosening, fast  reflex/plant maturation). It brackets reality but is an illustration, not a precise age prediction; the  robust output is the ORDERING (walking after postural milestones, later than reaching/catching) and the  trauma wall-classification.
- Nothing here claims consciousness. It locates where walking can exist in parameter space and what breaks it.
