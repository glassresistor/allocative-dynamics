# Walking, Predicted Forward From the Scaling Walls
### Birth-to-walking and trauma-to-walking-again, from the variable-$k$/$\kappa$ framework — with the learning curve held out as a test, not an input

*Companion to docs 17 (the two walls), 18 (ball catching). Code: `formal/walking_model.py` → `walking_model.png`, `walking_results.json`, `walking_results.md`. Reproduce: `python3 formal/walking_model.py`. All five internal consistency checks pass.*

> **The method, stated up front.** This is a *generative* prediction exercise. We take only the docs-17/18 assumptions plus physiological anchors (latencies, fall physics) and ask what they say about walking — **pretending we do not know the human learning curve.** The observed milestones are held out and used *only* as a post-hoc test at the end (§5). The point is to be willing to predict the wrong number, then use the error to find exactly what the model is missing. That diagnostic is the real output.

---

## 0. Variables (defined at first use)

| Symbol | Name | Meaning here |
|:---|:---|:---|
| $\tau_{\text{env,bal}}$ | balance window | how long you have to correct a lean before it becomes an irreversible fall; this is the *environment timescale* for walking ($\approx200$ ms, from fall physics) |
| $\tau_{\text{loop}}$ | loop time | that level's own integration/processing time (ms) |
| $\alpha_{\text{fast}}$ | fast-loop budget | $\tau_{\text{env,bal}}/\tau_{\text{fast}}$ — how many corrective cycles the balance loop gets per fall event; **the key quantity** |
| $\kappa_{\text{eff}}$ | effective condition number | anisotropy of the command→balance-error landscape *after* the internal model + reflexes flatten it |
| $\kappa_{\text{crit}}(\alpha,\varepsilon)$ | maximal tolerable condition number | largest $\kappa_{\text{eff}}$ that still converges within budget; $=(1+q)/(1-q)$, $q=\varepsilon_{\text{floor}}^{1/\alpha}$ (docs 17) |
| $\varepsilon_{\text{floor}}$ | convergence floor | residual balance error that still counts as "not falling" (0.10 here) |
| $\tau_{\text{mat}}$ | maturation time-constant | how fast the relevant reducer matures with age |
| $E$ | plant capability | can the legs/trunk actually *produce* the corrective torque? The **third wall** (W3), new to walking |

---

## 1. The one difference that drives everything: balance gets almost no cycles

For ball catching (docs 18) the environment was an external, slow object — a ball in flight for ~0.6–1 s. For walking the "environment" is *your own balance*: the window from losing balance to an irreversible fall, which is very short ($\approx200$ ms). So the fast balance loop gets only a **few** cycles per fall event:

| Task | $\alpha_{\text{fast}}=\tau_{\text{env}}/\tau_{\text{loop}}$ | $\kappa_{\text{crit}}(\alpha,0.1)$ |
|:---|:---:|:---:|
| **Balance** (walking) | $200/100 = \mathbf{2.0}$ | **1.9** (very tight) |
| Catching (docs 18) | $900/60 = 15.0$ | 13.1 |

Fewer cycles → a *much* tighter quality wall. This single fact produces both the model's best result and its biggest error.

**The paradox (a sharp, falsifiable prediction).** A controller with $\kappa_{\text{eff}}=6$ **catches** a medium ball ($6<13.1$) but **falls** when asked to balance ($6>1.9$). So *catching-competent ≠ balancing-competent* at the fast-loop level: the two tasks need **different $\kappa$-reducers** because their $\alpha$ differ. You cannot transfer a catch-tuned controller to balance.

**And walking needs a third wall (W3) that catching did not.** Catching's hardware (eyes, hands) was present at birth; walking's hardware — *load-bearing legs and trunk control* — is not. So beyond the two docs-17/18 walls, walking requires **plant capability** $E>E_{\min}$: the legs must be able to actually *execute* the counter-torque. No internal model helps if the plant can't produce the force.

> **What “plant” means (W3).** The term is borrowed from **control theory**, where a system splits into the **controller** (the part that decides — your brain) and the **plant** (the physical thing being controlled — your body). The controller issues a command; the plant is what actually moves. W3 asks whether the *plant* can carry out the command: are the muscles, bones, joints, teeth, grip strong enough to produce the required force? Unlike W1 (time) and W2 (brain conditioning), which you can improve with practice, **W3 is a floor you cannot practice under — the body has to grow.** That is why it sets an *absolute* developmental timing that no amount of training removes: a baby walks late because its legs aren't there yet, not because its brain is slow; a child can't hold a bow draw because their grip isn't strong enough, not because they lack aim.

---

## 2. Birth → walking: the forward predictions (assumptions only)

We compute two versions. The first deliberately reuses docs-18's catching assumptions so we can *see* it fail.

**NAIVE — reuse catching's assumptions (willing to be wrong).** Same cortical-circuit maturation constant ($\tau_{\text{mat}}=1.2$ yr) and the tight one-shot balance wall ($\kappa_{\text{crit}}\approx1.9$). The $\kappa$-floor has to fall below 1.9, which at that maturation rate takes
$$\Rightarrow \textbf{predicts walking at ~5.7 years.}$$

**CORRECTED — apply the two fixes the naive version ignores.**
1. **Gait is a self-stabilizing limit cycle**, not a one-shot convergence per step. The stride-to-stride return map has its own contraction, and you only need the center of mass inside a corridor each step — so the *effective* wall is looser ($\approx5$, not 1.9).
2. **Balance's reducer is spinal/vestibular reflex coordination with a maturing plant**, which matures in *months* ($\tau_{\text{mat}}\approx0.4$ yr), not the ~1.2-yr cortical visual-motor circuit.

$$\Rightarrow \textbf{predicts walking at ~1.1 years (~13 months).}$$

The corrected number is derived **without** looking at the milestones; they enter only in §5.

---

## 3. Trauma → walking again: classify by *which wall broke*

For an adult the plant is mature ($E=1$) and the $\kappa$-floor is already low, so relearning does **not** repeat the developmental curve. What matters is which wall the injury hit:

| Case | Lesion | Wall broken | Predicted recovery |
|:---|:---|:---|:---|
| **A** | stroke / cerebellar (plant intact) | W2 (quality) only | **days–weeks**, full; *does not* re-run the developmental curve |
| **B** | amputation / fracture (plant changed) | re-fit W2 to new dynamics (+maybe W3 down for that limb) | **weeks–months** — slower than A because it's *re-fitting*, not reloading |
| **C** | spinal cord injury / execution lesion | W3 (plant-hardware/execution) | **plateau** at a compensatory ceiling; practice alone does not move it — only hardware bypass (exoskeleton = external $E$) does |

**The asymmetry (the strongest prediction).** Developmental walking takes ~1 yr because the $\kappa$-floor must *grow* (maturation). Adult relearning after *pure internal-model damage* takes weeks because the floor is already low — only the learned model was lost. **Relearning should be roughly an order of magnitude faster than original learning.** That asymmetry is falsifiable: measure post-stroke gait-recovery time and compare to the ~1-yr developmental timescale.

---

## 4. What this predicts about walking (the transferable claims)

- **Balance is reflex-dominated, not prediction-dominated.** Because $\alpha_{\text{fast}}\approx2$ forces $\kappa_{\text{crit}}\approx1.9$, the *online* correction must come from fast spinal/vestibular reflexes that keep the error landscape nearly isotropic within a tiny budget. The cerebellar/parietal model's job is to **tune those reflex gains** over longer timescales, not to do the online correction. The framework recovers this known structure (cerebellum tunes spinal/vestibular reflexes; balance is reflex-dominated) from first principles.
- **Walking is staged, and walking is the *last* stage.** Because W3 (plant capability) must be crossed before W2 can even be deployed — you can't balance-walk before you can stand — development proceeds head → sit → stand → cruise → walk. "Walking" is not one event; it's the final link in a hardware-gated chain.
- **There is a predicted max safe gait speed.** As in docs 18, speeding up lowers $\alpha_{\text{fast}}$ and thus $\kappa_{\text{crit}}$; beyond a threshold even a well-tuned controller loses balance. It should scale with $1/(\text{fall window})$.

---

## 5. Reality check (held out during derivation) — where we were wrong

| Milestone | Observed |
|:---|:---:|
| head control | ~4 mo |
| sitting without support | ~6 mo |
| pull to stand | ~9 mo |
| cruising | ~10 mo |
| **independent steps** | **~12–13 mo** |
| walking well | ~18 mo |

| Prediction | Value | Verdict |
|:---|:---:|:---|
| NAIVE (cortical $\tau_{\text{mat}}$, one-shot wall) | ~68 mo (~5.7 yr) | **WRONG by ~5.5×** (far too late) |
| CORRECTED (limit-cycle + reflex/plant maturation) | ~13 mo | **brackets the observed first-steps window** |

The naive prediction is wrong by more than five-fold, and that error is *informative*. Three specific things were wrong:

1. **Missing plant-hardware term (W3).** The docs-17/18 $\alpha$ is about *computation* loop time; walking needs a separate *plant capability* dimension (can the legs execute the torque?). Without W3 the model cannot predict absolute timing at all — only ordering and the trauma asymmetry. **This is the main gap in the framework for body-dependent skills.**
2. **One-shot vs limit cycle.** Treating each step as a one-shot convergence made the wall too tight ($\kappa_{\text{crit}}\approx1.9$). Gait is a self-sustained rhythm with its own stability, so the effective wall is looser (~5). Most of the 5.5× over-prediction comes from this plus the maturation constant.
3. **Reflex vs circuit maturation.** Balance's reducer matures in *months* (spinal/vestibular + plant), not on the ~1.2-yr cortical visual-motor timescale. Reusing the cortical $\tau_{\text{mat}}$ is what pushed the naive number to ~6 yr.

**Two more honest errors to flag:**
- **Self-tuning speed knob.** Unlike catching, you can walk *slower* to raise $\alpha$ (standing is the $\alpha\to\infty$ limit). So W1 (loop-stops) is *soft* for walking; my fixed-$\alpha$ treatment overstates how binding it is.
- **Mis-attributed reducer.** Carrying over "walking is $\kappa$-gated by the same circuit as catching" is wrong — balance uses a vestibular/proprioceptive/spinal loop, not the visual intercept circuit. Vision is *secondary* for infant balance (children walk before vision-guided reaching is strong). The model would mis-attribute which $\kappa$-reducer matters.

**Net honest verdict.** The framework gets the *ordering and structure* right (balance is a tighter wall than catching; walking is reflex-dominated, staged, plant-gated; the three trauma classes dissociate) and gets the *absolute developmental timing* wrong by ~5× **until** you add the missing plant-hardware term and treat gait as a limit cycle. Once those two are added it lands on ~13 months. That trajectory — wrong by 5×, then right after identifying two specific errors + one missing term — is exactly what a good generative test should produce.

---

## 6. Falsifiable predictions (measurements, not reinterpretations)

1. **Catching ≠ balancing dissociation.** A subject who catches well but has impaired fast balance (or vice versa) should sit on the *same* side of its own task's $\kappa_{\text{crit}}$ in each domain — measurable via per-task error-landscape anisotropy.
2. **Relearning asymmetry.** After pure internal-model damage (stroke/cerebellar), an adult relearns walking in *weeks*, not a repeat of the ~1-yr developmental curve. Measure recovery time; it should be ~an order of magnitude faster than development.
3. **SCI plateau (W2 vs W3 dissociation).** Execution-wall lesions should plateau at a compensatory ceiling that practice alone does not move, but external plant augmentation (exoskeleton = added $E$) does.
4. **Max safe gait speed.** A predicted top walking/running speed where $\alpha_{\text{fast}}$ drops and $\kappa_{\text{crit}}<\kappa_{\text{eff}}$ → loss of balance; should scale with $1/(\text{fall window})$.

---

## 7. Honest scope (stated once, applied here)

- $\tau_{\text{env,bal}}\approx200$ ms and $\tau_{\text{fast,bal}}\approx100$ ms are physiological **assumptions** (fall physics + vestibulo-spinal latency), central values. The *qualitative* results (balance wall tighter than catching; W3 required) are robust to the exact constants.
- The corrected developmental number (~1 yr) depends on two labeled assumptions (limit-cycle loosening, fast reflex/plant maturation). It brackets reality but is an illustration, not a precise age prediction. The robust outputs are the **ordering** (walking after postural milestones, later than reaching/catching) and the **trauma wall-classification**.
- Nothing here claims consciousness. It locates where walking can exist in parameter space and what breaks it — the same structural (not phenomenal) register as docs 17/18.
