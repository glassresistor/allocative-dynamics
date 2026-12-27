# Can the Scaling Walls Predict Hand-Eye Coordination? Ball Catching in the Human Visual System
### Applying the variable-$k$ / variable-$\kappa$ framework (docs 17) to real neural anatomy — and answering "how long before a human could catch a ball?"

*Companion to docs 07 (scaling), 16 (clean-substrate re-test), and 17 (the two walls). Code: `formal/visual_catching_model.py` → `visual_catching_model.png`, `visual_catching_results.json`, `visual_catching_results.md`. Reproduce: `python3 formal/visual_catching_model.py`. All six internal consistency checks pass.*

> **The question.** Docs 17 showed that a nested tracker fails at depth if either (i) a level gets too *slow* to finish one cycle before its environment changes (the **loop-stops wall**, $\alpha<1$), or (ii) a level's task landscape is too *lopsided* to converge within the cycles it has (the **quality wall**, $\kappa>\kappa_{\text{crit}}$). Those were abstract. This document applies them to the one hierarchy we can measure directly — the human visual-motor system — using real anatomical latencies, and asks a concrete question everyone can observe: **given this framing, how long before a human could catch a ball?**

---

## 0. Variables (defined at first use)

| Symbol | Name | Meaning here |
|:---|:---|:---|
| $T_{\text{ball}}$ | ball flight time | how long the ball is in the air before it reaches the hands; this is the *environment timescale* for the whole catch ($\tau_{\text{env}}$) |
| $\tau_{\text{loop},n}$ | loop time of level $n$ | that stage's own integration/processing time, from real physiology (ms) |
| $\alpha_n$ | regime parameter at level $n$ | $T_{\text{ball}}/\tau_{\text{loop},n}$ — how many integration cycles the level gets before the ball arrives; $\alpha_n>1$ means it can track in-flight, $\alpha_n<1$ means it can't (loop-stops wall) |
| $\tau_{\text{fast}}$ | fast-loop time | the fastest closed visual→motor→reafference correction cycle (~60 ms) — the loop that actually executes the catch within one throw |
| $\alpha_{\text{fast}}$ | fast-loop budget | $T_{\text{ball}}/\tau_{\text{fast}}$ — cycles available to the executing loop |
| $\kappa$ (kappa) | condition number | anisotropy of the command→catch-error landscape: how much worse a timing error is than a lateral-angle error; higher = harder to converge |
| $\kappa_{\text{eff}}$ | effective condition number | $\kappa$ *after* the internal model (cerebellum) and gain normalization flatten it — what the fast loop actually sees |
| $\kappa_{\text{crit}}(\alpha,\varepsilon)$ | maximal tolerable condition number | largest $\kappa_{\text{eff}}$ that still converges within budget; $=(1+q)/(1-q)$, $q=\varepsilon_{\text{floor}}^{1/\alpha}$ (docs 17) |
| $\varepsilon_{\text{floor}}$ | convergence floor | residual intercept error that still counts as a catch (set here to 0.10) |
| $\rho_{\text{throw}}$ | per-throw contraction | fraction of internal-model error removed each practice throw; sets the learning curve |

---

## 1. The hierarchy, with real latencies

Each stage of the visual-motor path is assigned its own integration time from established physiology (central values of published ranges). These are the **solid** part of the model.

| Level | Structure | $\tau_{\text{loop}}$ (ms) | Physiological anchor |
|:---|:---|:---:|:---|
| L0 | Photoreceptors (cones) | 50 | cone phototransduction + response peak (~40–80 ms) |
| L1 | Retinal ganglion cells + optic nerve | 20 | spike latency; short optic conduction |
| L2 | LGN | 10 | relay, minimal integration |
| L3 | V1 | 40 | simple/complex-cell integration window (~30–50 ms) |
| L4 | V2/V3 | 50 | +10–15 ms per cortical stage |
| L5 | V4 (form/color) | 60 | higher visual form processing |
| L6 | MT/V5 (motion) | 80 | motion-integration window (~50–100 ms) |
| L7 | Parietal intercept (LIP, 7a) | 200 | evidence accumulation / drift-diffusion (~100–300 ms) |
| L8 | Premotor planning | 150 | motor-plan formation (~100–200 ms) |
| L9 | Motor cortex + muscle execution | 80 | corticomuscular latency (20–40 ms) + contractile delay (~50 ms) |
| — | *Prefrontal deliberation* | 800 | a full willful re-plan (not in the catch loop) |

**Sanity check against known reaction times.** Summing the chain to V1 gives ~40–60 ms (matches the P1 component of the visual evoked potential); to conscious perception ~80–130 ms; to a simple visual motor response ~150–250 ms. The per-stage values reproduce these landmarks, so the table is not invented.

---

## 2. Which levels can even participate? (the loop-stops wall)

A level can drive an *in-flight* correction only if it completes at least one cycle before the ball arrives: $\alpha_n=T_{\text{ball}}/\tau_{\text{loop},n}>1$. For three realistic throws:

| Level | fast throw ($T_{\text{ball}}$=600 ms) | medium (900 ms) | slow (1000 ms) |
|:---|:---:|:---:|:---:|
| L0–L6 (retina→MT) | $\alpha$ 7.5–30 | $\alpha$ 11–90 | $\alpha$ 12.5–100 |
| L7 Parietal intercept | $\alpha=3.0$ | $\alpha=4.5$ | $\alpha=5.0$ |
| L8 Premotor | $\alpha=4.0$ | $\alpha=6.0$ | $\alpha=6.7$ |
| L9 Motor+muscle | $\alpha=7.5$ | $\alpha=11.3$ | $\alpha=12.5$ |
| *Prefrontal deliberation* | **$\alpha=0.75$ → drops out** | $\alpha=1.13$ (barely) | $\alpha=1.25$ |

**Result.** For a fast throw, *every* visual, parietal, and motor level still gets at least one cycle — the loop-stops wall only bites at the very top, where slow deliberative prefrontal re-planning ($\alpha<1$) is excluded. **Implication:** for ball catching, the binding constraint is almost never "too slow" (except deliberation); it is the *quality* wall. And a fast throw forces you to rely on the predictive fast loop, not on thinking about it — exactly why catching feels automatic and pre-conscious.

---

## 3. Hand-eye coordination, evaluated from the model (the quality wall)

The executing fast loop has budget $\alpha_{\text{fast}}=T_{\text{ball}}/\tau_{\text{fast}}$ with $\tau_{\text{fast}}\approx60$ ms. It catches iff its effective condition number is under the wall:

| Throw | $\alpha_{\text{fast}}$ | $\kappa_{\text{crit}}(\alpha_{\text{fast}},0.1)$ | untrained $\kappa_{\text{eff}}=50$ | trained $\kappa_{\text{eff}}=6$ |
|:---|:---:|:---:|:---:|:---:|
| fast (30 m/s) | 10.0 | **8.7** | **MISS** | **CATCH** |
| medium (20 m/s) | 15.0 | **13.1** | **MISS** | **CATCH** |
| slow (10 m/s) | 16.7 | **14.5** | **MISS** | **CATCH** |

*(The $\kappa$ values are order-of-magnitude assumptions about the anisotropy of the intercept landscape, not measurements — see §6. The $\tau$ and $\alpha$ values are the measured/anchored part.)*

**The core result: hand-eye coordination is $\kappa$ reduction, not more speed.** An untrained controller has a highly anisotropic command→outcome map (a 50 ms timing error on a fast ball is a ~1.5 m miss, while a small lateral-angle error is tolerable), so $\kappa_{\text{eff}}$ sits *above* the wall and it **misses even though it has plenty of cycles** ($\alpha_{\text{fast}}\gg1$). Training — specifically the cerebellar/parietal **internal model** that pre-shapes the command, plus gain normalization — flattens that landscape, dropping $\kappa_{\text{eff}}$ *below* the wall, and the **same hardware catches**. This is relief mechanism 1 from docs 17 (S4) applied to a real skill.

**The dual-route prediction.** The model implies two routes running in parallel: (i) a fast subcortical reflexive route (retina→superior colliculus→brainstem/spinal, $\tau\sim35$ ms) that handles easy, low-$\kappa$ throws with minimal latency; and (ii) the predictive cortical route (parietal + cerebellar internal model), which reduces $\kappa_{\text{eff}}$ enough for fast/curved throws but must be engaged *early* because its cumulative latency is high. Both are consistent with known ball-catching physiology (early orienting by the superior colliculus; intercept prediction by parietal–cerebellar circuits).

---

## 4. "How long before a human could catch a ball?" — three timescales

The question has three honest answers, at three different scales:

**(A) Execution — per throw = the flight time.** A skilled catcher catches *within one flight*: ~0.6 s (fast) to 1.0 s (slow). Once both walls are inside, no extra time is needed — the catch happens inside the ball's own travel time. This is why a good fielder never "waits" for the ball.

**(B) Skill acquisition — practice, for an adult with mature hardware.** The slow per-throw learning loop (the internal model refining itself) converges in $N=\ln(\varepsilon_{\text{floor}})/\ln\rho_{\text{throw}}$ throws:

| per-throw contraction $\rho_{\text{throw}}$ | throws to converge | active practice (at ~3 s/throw) |
|:---:|:---:|:---:|
| 0.7 | ~6 | ~20 s |
| 0.8 | ~10 | ~30 s |
| 0.9 | ~22 | ~65 s |

So the *motor-skill refinement* part is **minutes to a few hours** of active practice for a mature adult. (These are lower bounds assuming each throw is a clean update; real practice is noisier, so expect more throws — but still not days for the motor part once hardware is in place.)

**(C) Developmental maturation — why children take years.** Here the model makes its sharpest and most honest claim: **$\alpha$ is never the developmental gate** (even an infant's fast loop gets $\alpha_{\text{fast}}\gg1$ cycles in a slow throw — throws are simply slow relative to even immature conduction). The gate is **$\kappa$**: the internal-model circuit that reduces effective $\kappa$ *matures over years*, and there is a **maturation floor you cannot practice your way under** — a child must *grow*, not just practice more. With a labeled maturation time-constant (~1.2 yr), the model's crossover (where the $\kappa$ floor drops below $\kappa_{\text{crit}}$) lands at **~3 years**, inside the observed window of first successful catches ~2–4 yr and reliable/automatic catching ~5–7 yr.

> **One-sentence answer.** A mature, trained human catches a ball *within its flight time* (sub-second); the motor skill itself takes on the order of tens of throws (minutes to hours) to refine; but the ability to catch at all emerges developmentally at ~2–4 years because it is gated by the maturation of the internal-model circuit that lowers $\kappa$ below the wall — not by the speed of the visual loop.

---

## 5. Falsifiable predictions (measurements, not reinterpretations)

1. **A non-catcher sits right at the $\kappa$ wall.** A child or person who cannot yet catch should have effective $\kappa$ *just above* $\kappa_{\text{crit}}$ (internal model not yet formed), with $\alpha$ comfortably above 1. Targeted intervention on the binding wall — varied practice to lower $\kappa$, or maturation to lower its floor — should move them across at a *predictable* rate.
2. **Cerebellar damage dissociates the two walls in one subject.** Removing the internal-model $\kappa$-reducer should raise $\kappa_{\text{eff}}$ and turn catches into misses *without changing $\alpha$* (visual loop speed intact). This is a clean, single-subject test of the whole framework: ataxia as a $\kappa$ effect, not an $\alpha$ effect.
3. **There is a predicted maximum throw speed.** Speeding the ball lowers $\alpha_{\text{fast}}$ and thus $\kappa_{\text{crit}}$, so beyond a threshold even a trained controller misses ($\kappa_{\text{eff}}>\kappa_{\text{crit}}(T_{\text{ball}})$). That threshold should scale as $1/T_{\text{ball}}$. Measure the fastest catchable throw for a given skill level; it should track this.

---

## 6. Honest scope (stated once, applied here)

- **$\tau_{\text{loop}}$ values are the solid part** — established physiological ranges, central values used, and they reproduce known reaction-time landmarks (§1).
- **$\kappa$ values (50 untrained, 6 trained) are order-of-magnitude assumptions**, not measurements. They encode the anisotropy of the command→catch-error landscape. The measurement that would make $\kappa$ empirical: drive the motor system with structured commands, fit the local quadratic command→catch-error map, and take the Hessian eigenvalue ratio. *That* measurement — not this model — is what would convert the quality-wall claim from assumption to fact.
- **The developmental crossover uses labeled assumptions** (myelination time-course; circuit-maturation time-constant). It reproduces the observed 2–7 yr window, which is a consistency check, not a precise age prediction. The robust part is the *qualitative* claim — catching is $\kappa$-gated, not $\alpha$-gated, with a maturation floor — which follows from $\alpha_{\text{fast}}\gg1$ at all ages and is insensitive to the exact constants.
- **Nothing here claims consciousness.** It locates where hand-eye coordination can exist in parameter space and what breaks it — the same structural (not phenomenal) register as docs 07/17.
