# Directions for Real-World Experiments
## Testing the Composite-Unit / Self-Referential Hierarchy Framework

**Priority order:** Experiments ranked by (information gained per dollar) x (feasibility).

---

## Experiment 1: The Temperature Discriminator
### (The $47K experiment that answers the 27-year question)

**Question:** Is the quantum step in the cytoskeletal loop doing SAMPLING (smooth degradation with decoherence) or COMPUTATION (sharp cutoff at gamma_crit)?

**Protocol:**
1. Purify microtubules from porcine brain (standard biochemistry, 2 days)
2. Reconstitute into bundles of controlled length (10-50 um)
3. Load with a fluorescent reporter that changes conformation in response to a specific chemical gradient
4. Apply the gradient; measure adaptation speed (time to reach 90% of steady-state response) at T1 = 25 C
5. Ramp to T2 = 35 C (increases gamma by ~10x for phonon-mediated decoherence)
6. Measure adaptation speed again
7. Repeat with cytochalasin D treatment (disrupts actin, controls for non-microtubule contributions)

**Predictions:**
| Model | Prediction at T2 |
|-------|-----------------|
| Sampling (our framework) | Adaptation slows by factor exp(-9*gamma_1*t_s) ~ 0.6-0.9x. Still faster than diffusion control. |
| Computation (Grover) | If gamma_2 > gamma_crit: adaptation drops to diffusion speed. Sharp transition. |
| No quantum effect | Adaptation unchanged (or slows only due to general thermal effects on protein kinetics). |

**Controls:**
- Diffusion control: same reporter in solution without microtubules (measures pure diffusion speed)
- Temperature control: measure adaptation of a purely classical process (e.g., enzyme kinetics) at both temperatures to separate thermal effects from decoherence effects
- Length control: vary bundle length from 5 um to 100 um. Sampling model predicts length-INDEPENDENT degradation; computation model predicts length-DEPENDENT (gamma_c scales as 1/L)

**Cost:** ~$47K (see pitch document). 8 weeks. One postdoc.

**Success criterion:** A statistically significant difference (>2 sigma) between the measured temperature dependence and BOTH the pure-sampling AND pure-computation predictions would falsify the entire framework. A match to either prediction confirms that branch.

---

## Experiment 2: The Length Dependence Test
### (Distinguishes local sampling from extended coherence)

**Question:** Does the quantum advantage depend on the length of the microtubule bundle?

**Why it matters:** In our framework, the quantum step is LOCAL (one tunneling event across a few tubulin dimers, t_sample ~ ps, independent of L). In the computation model, coherence must extend across the full search space (gamma_c = v_g*sqrt(N)/L, so longer bundles need MORE coherence).

**Protocol:**
1. Prepare microtubule bundles of controlled lengths: 5, 10, 20, 50, 100 um
2. For each length, measure the quantum-related component of adaptation speed (subtract diffusion control)
3. Plot "quantum bonus" vs. bundle length

**Predictions:**
| Model | Prediction |
|-------|------------|
| Sampling (local) | Quantum bonus is INDEPENDENT of length (flat line). The tunneling event happens at one site regardless of total bundle length. |
| Computation (extended) | Quantum bonus DECREASES with length (gamma_c drops as 1/L, so longer bundles decohere faster relative to their crossing time). |

**Cost:** ~$30K additional (same infrastructure as Experiment 1, just more samples). 4 weeks.

**This is the cleanest discriminator.** If the quantum bonus is flat vs. length, it's sampling. If it decreases, it's computation. No ambiguity.

---

## Experiment 3: The Hierarchy Scaling Test
### (Does the same unit appear at tissue scale?)

**Question:** Does signal integration speed in sponge tissue follow the predicted scaling relative to single-cell speed?

**The prediction (from U3, RG invariance):** If the hierarchy has branching factor k ~ 10, then:
- Cell level: tau_loop ~ 2L_cell/v + t_s
- Tissue level: tau_tissue ~ k * tau_loop
- Organ level: tau_organ ~ k^2 * tau_loop

The RATIO of integration times between levels should be approximately constant (= k), regardless of the absolute speed.

**Protocol:**
1. Measure signal propagation speed in: (a) single cells, (b) sponge tissue (e.g., *Amphimedon queenslandica*), (c) jellyfish nerve net (*Aequorea victoria*)
2. Use the same stimulus (chemical gradient) and same readout (fluorescent reporter) at all three scales
3. Measure the time for a signal applied at one point to affect a response at a fixed fractional distance (e.g., 10% of total system size)
4. Compare the RATIO of times between scales

**Prediction:** tau_tissue / tau_cell ~ k (constant, ~10). If the ratio is NOT constant (e.g., tissue is 100x slower than cell, not 10x), the "same unit" hypothesis is wrong and there's a mechanism replacement at the tissue scale.

**Cost:** ~$200K. 1 year. Requires collaboration with a sponge/jellyfish lab. The *Amphimedon* genome is sequenced; fluorescent reporters exist.

**Why sponges:** They have no neurons, no nerve net. Their "cognition" (if any) must be done by the same cellular mechanism as single cells. If the hierarchy hypothesis is right, sponge tissue should show the SAME integration physics as individual sponge cells, just slower by a factor of k.

---

## Experiment 4: The Alpha Measurement
### (Testing the Tension Theorem prediction)

**Question:** Do organisms operate at alpha ~ 3-5, as the Tension Theorem predicts?

**The prediction:** Evolution should select for alpha* ~ 3.5, NOT maximum alpha. Organisms that are "too fast" (alpha >> 5) should show reduced self-model stability (measurable as increased variability in response to the same stimulus). Organisms that are "too slow" (alpha < 2) should show reduced tracking (measurable as increased lag in responding to environmental changes).

**Protocol:**
1. Select organisms with known, measurably different integration speeds (e.g., different cell sizes in the same species, or different species with known signal velocities)
2. For each, measure: (a) integration speed v, (b) environmental timescale tau_env (from behavioral data), (c) compute alpha = tau_env / tau_int
3. Measure "self-model stability" as trial-to-trial variability in response to a standardized stimulus
4. Plot variability vs. alpha

**Prediction:** Variability should be U-shaped in alpha: high at low alpha (poor tracking), minimum at alpha ~ 3-5 (optimal balance), increasing again at very high alpha (self-model instability from Theorem III).

**Cost:** ~$100K. 6 months. Primarily a measurement campaign across existing model organisms.

---

## Experiment 5: The Retrospective Bonus Test
### (Does evaluating the past help more than evaluating the present?)

**Question:** Does an organism that uses RETROSPECTIVE evaluation ("which response would have been best?") outperform one that uses only PROSPECTIVE evaluation ("which response looks best now?") in a temporally correlated environment?

**The prediction (U5):** The retrospective bonus is Delta_I = (1/2)ln(1 + rho^2 * SNR). For rho = 0.5, SNR = 4: bonus = 0.2 nats ~ 17% faster adaptation.

**Protocol:**
1. Train two populations of cells (or simple organisms like *C. elegans*) in the same fluctuating environment
2. Population A: receives feedback only on current outcome (prospective)
3. Population B: receives feedback on counterfactual outcomes ("you would have done better if you had responded X") — implemented by presenting the optimal response alongside the actual one
4. Compare adaptation speed over 100 environmental cycles

**Prediction:** Population B adapts ~15-20% faster than A, IF the environment has temporal correlation (rho > 0). In a white-noise environment (rho = 0), no difference.

**Cost:** ~$50K. 3 months. Standard behavioral ecology methods.

---

## Experiment 6: The Minimum Complexity Test
### (What is the smallest system that shows self-referential behavior?)

**Question:** Is there a minimum model capacity d_min below which self-representation is impossible?

**The prediction (U4):** d_min < 1 for all hierarchy depths. This means even the simplest possible model (d = 1, a single variable) can in principle represent itself. BUT: the PRACTICAL threshold (where the fixed point becomes stable and the basin becomes large enough to be biologically relevant) is higher.

**Protocol:**
1. Build artificial "cells" (synthetic biology or computational agents) with controllable model dimension d = 1, 2, 3, 5, 10, 20
2. For each d, implement the retrospective loop: integrate environment, generate candidates, evaluate retrospectively, update model
3. Measure: does the system converge to a stable self-model? How robust is it (basin size)?
4. Find the practical d_min where self-representation becomes stable and robust

**Prediction:** d = 1 gives an unstable or marginally stable fixed point. d = 3-5 gives a robust self-model. The transition should be sharp (bifurcation-like).

**Cost:** Computational (see SIMULATIONS.md). No wet-lab needed for the first pass.

---

## Summary Table

| # | Experiment | Cost | Time | What it tests | Kill criterion |
|---|-----------|------|------|---------------|----------------|
| 1 | Temperature discriminator | $47K | 8 wk | Sampling vs computation | Neither prediction matches |
| 2 | Length dependence | $30K | 4 wk | Local vs extended coherence | Bonus depends on length AND temperature in wrong way |
| 3 | Hierarchy scaling | $200K | 1 yr | Same unit at every scale | Ratio between levels not constant |
| 4 | Alpha measurement | $100K | 6 mo | Tension theorem (alpha* ~ 3.5) | Organisms cluster at alpha >> 5 or << 2 |
| 5 | Retrospective bonus | $50K | 3 mo | Counterfactual evaluation helps | No difference in correlated env |
| 6 | Minimum complexity | Computational | 2 mo | d_min for self-representation | Self-model stable at d = 1 (trivial) or never stable |

**Total for all six:** ~$427K + computational resources. 2-3 years with parallel workstreams.

**Minimum viable subset (highest information per dollar):** Experiments 1 + 2 ($77K, 12 weeks). These two together definitively answer whether the quantum step is real, local, and sampling-based. If they confirm, the rest follow. If they falsify, the rest are moot. 