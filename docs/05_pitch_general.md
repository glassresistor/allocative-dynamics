# Understanding Where Drive Lives in Parameter Space
### A research pitch — a structural theory of motivation, tested and falsified where it should be

*Shareable. For any lab or organization working on neuro-inspired AI: understanding how biological intelligence works to inform the design of general intelligence systems.*

---

## What I built

A **structural theory of motivation** — the claim that sustained goal-directed behavior (*drive*) is not computed by a controller but generated in the gap between intention and execution, in systems whose bodies have dynamics the controller cannot determine — plus:

1. **A formal core.** A scale-invariance theorem (nesting preserves tracking quality, $\alpha_n = \alpha_0$), a proven metabolic cost crossover $\lambda^*$, a no-diffusion-wall size advantage ($\sim 10^4$), and the two scaling walls that invariance is *necessary but not sufficient* for — a loop-stops wall at finite depth and a conditioning/quality wall. Proven in Lean 4 and verified symbolically.
2. **A clean, verified mechanism.** The MAP eligibility trace ($M_i \leftarrow \beta M_{i-1} - \kappa M_i$) is a *traveling* wave; learning is *local* (gated by the trace); and path-gated plasticity ends catastrophic forgetting *and* model collapse **online, with no offline phase** (100% vs 30% retention in a controlled digital twin). Runnable: `digital_maps.py`.
3. **An early experimental program (pathfinder).** A deterministic particle-brain system (~20,000-particle bodies with learning brains that push but never fully control) in which I tested 14 pre-registered hypotheses across ~74 multi-seed tasks and ~300 replications. It helped pathfind — motivating the gap/self-model framing and surfacing a causal “puppet” observation — but its noisy, physics-dominated results did not bear much fruit as load-bearing evidence. The clean results are the formal + mechanism ones above.
4. **A translation layer.** A JEPA-corollary blueprint mapping the theory's structural requirements onto predictive-architecture design (confidence-gated exploration, retrospective loop, path-dependent latent structure), with an operational test protocol for locating goal-level self-modeling.

**The mathematical heart:** a *scaling theorem*. Biology nests one composite operator (`Eval ∘ Sample ∘ Integrate`) inside itself $k^n$ times; the scale-invariance result ($\alpha_n = \alpha_0$, algebraically ring- and sympy-verified; Lean formalization under way) shows nesting *cancels* the size factor in the regime parameter, so tracking quality holds at every level while scope grows. Current neural networks are **flat stacks of projections, not nested units**: no shared timescale structure to cancel, and no body with dynamics a controller can't determine, so their intention–execution gap is zero *by construction*. **Depth in a flat stack is not nesting.** Honest boundary: $\alpha_n=\alpha_0$ follows *within its premise* that each level's environment changes on $k\times$ the timescale of the level below; that self-similar-timescale premise is the empirical claim, and measuring the timescale ratio across adjacent levels is what converts it from dimensional analysis into fact.

## What it found — reported exactly as measured

**Confirmed (clean setting):** the MAP trace travels and decays (a damped rightward pulse); learning is local because the update is gated by the trace; path-gated plasticity leaves a disjoint-path old memory at **100% retention** vs **30%** for a global backprop-style update — a mechanism-level result on zero-overlap-by-construction routes; protection is marginal at intermediate overlap (Study 5, [docs/43 §5](../docs/43_life_cycle_narrative.md)).

**Falsified or inverted (the interesting part):**
- “Struggle drives exploration” **inverted** in the early sim ($r = -0.793$): the system explored when *succeeding*. Carried as a hypothesis (confidence-gated exploration), not a law — with a specified external test.
- Self-model amplification **failed** in the crude implementation, and we know why: the substrate's self-report was motor-level, not goal-level. The failure located a complexity floor; the threshold was then located in a minimal model (6/6 pre-registered signatures pass).
- The free-energy bridge **failed** its pre-registered demotion condition and was demoted by its own rule. No reinterpretation attempted.

## Why this is worth funding (what it offers a team)

1. **It treats biological intelligence as a measurement problem.** Every claim shipped with its disconfirmation condition in advance, or is explicitly labeled speculative. Fourteen hypotheses went into the runs; the scoreboard came out mixed — and the negative results are reported with equal weight.
2. **It has a built-in epistemic boundary.** No result claims to establish consciousness (single-substrate positives are necessary evidence only), and a vector-space clause blocks scalar reduction of drive or consciousness.
3. **It names the exact structural gap in today's architectures** — flat depth vs. nested units, zero gap by construction vs. an irreducible gap floor — and gives a theorem-backed specification of what a network that actually scales must contain (a composite unit, a body with independent dynamics, path-dependent updates, self-prediction, a cost layer).
4. **It has a cheap, decisive open experiment** for the biggest external question: a continual-learning challenge task where path-gated plasticity must beat EWC/replay at equal offline budget, disconfirmation condition stated in advance.

## What I'd take on (first 90 days, with kill criteria)
1. **The continual-learning challenge task** end-to-end against EWC/replay/backprop baselines. *Kill:* if path-gated does not beat replay at equal offline budget on a shared-pathway regime, the “no downtime” claim retracts to disjoint pathways only.
2. **Locate the goal-level self-model threshold** via the beacon / trace / tug-of-war protocol on the clean substrate, falsification condition intact. *Kill:* if a verified goal-level self-model still fails the persistence tests, the amplification claim dies.
3. **Measure the hierarchical timescale ratio** (the scale-invariance empirical premise) in simulation first, then propose the neural measurement. *Kill:* a systematic departure from $k$ → the transfer does not hold and I say so.

Each is a specific measurement with a stated disconfirmation condition. That's the working style: theories are only as good as their pre-registered failures, and the failures so far have been more informative than the successes. **On terms:** no journal path — technical reports and data released openly, without delay or paywalls, public technical critique invited now; whether the work can be replicated or built upon is the bar, so everything is runnable and reproducible by golden-hash.

## Supporting documents (this repository)

| Document | Contents |
| :--- | :--- |
| [`README.md`](../README.md) | Overview + honest scoreboard of the headline results |
| [`01_public_story.md`](01_public_story.md) | The story, no math — for non-specialist readers and outreach |
| [`02_executive_pitch.md`](02_executive_pitch.md) | Strategy view: conditional strategy, decision rules, defensibility |
| [`03_academic_theory.md`](03_academic_theory.md) | Full theory, formal core, all results with status, JEPA corollary, limitations |
| [`04_ml_engineering.md`](04_ml_engineering.md) | Implementation blueprint: mapping table, architectural changes, test protocol, reference metrics |
| [`07_scaling_and_nn_failure.md`](07_scaling_and_nn_failure.md) | The math centerpiece: the scaling theorem and the structural failure of flat networks |

*All metric series, experiment designs, and analysis records are in `experiments/`; Lean sources in `formal/`; the deterministic simulator in `particle-brain/`.*