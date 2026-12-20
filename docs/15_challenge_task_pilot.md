# The Challenge-Task Pilot — turning internal model into external fact
*The concrete experiment(s) that convert the corpus from "a theory with internal simulations" into something a research team's progress bar can read. Built to their stated standard: a challenge task where the standard baseline demonstrably fails, a disconfirmation condition stated in advance, and a negative result that is still informative.*

> **Why this exists.** The corpus's load-bearing *empirical* results today are Lean proofs of an abstract model plus a small controlled twin. That verifies the mechanism is *implementable*; it does not yet show biology instantiates it, or that an embodied agent with substrate stochasticity actually outperforms one without — on a task someone who doesn't already believe you would care about. The target research program measures progress on **challenge tasks where humans beat SOTA AI** and treats **theories as opinions until validated with data.** These pilots are the bridge.

---

## Pilot A — Continual-learning challenge task (strongest; run this first)

**The question, externally stated.** Does *local, path-gated* plasticity beat *global* plasticity at **equal offline budget** on a continual-learning task — i.e., does it retain more of the old task and need less downtime/replay to consolidate?

**Task.** A sequence of $K$ regression/control sub-tasks with partially overlapping structure, learned online. Two regimes:
- **Disjoint pathways:** sub-tasks map to largely non-overlapping latent pathways (the favorable case — theory predicts ~100% retention, no offline phase).
- **Shared pathways:** sub-tasks share a core of pathways (the hard case — this is where catastrophic forgetting bites and where the standard fixes earn their keep).

**Conditions (the actual comparison):**
| Arm | Update rule | Notes |
| :--- | :--- | :--- |
| **Path-gated (ours)** | $w_i\leftarrow w_i+\eta\,G\,M_i\,\nabla_i G$ with $M_i\leftarrow\beta M_{i-1}-\kappa M_i$; only tagged sites move | the eligibility gate is the single structural difference |
| **Global backprop** | $w\leftarrow w+\eta\,\nabla_w L$ on all weights | the standard baseline |
| **EWC** | global + Fisher penalty on important weights | standard fix #1 (needs a cost) |
| **Experience replay** | global + re-present old data in an offline phase | standard fix #2 (needs downtime) |

**Metrics (copy-paste ready):**
- **Retention of task $j$ after learning tasks $j+1\dots K$** (accuracy/loss on a held-out probe).
- **Offline time to consolidate** at equal final accuracy — the *downtime* number. Theory predicts path-gated needs ~0 in the disjoint regime.
- **Replay volume required** to reach a retention floor (replay arm only) — tests the "sleep scales with pathway overlap" corollary: more shared pathways → more replay needed.
- **Forgetting curve shape** over the sequence (smooth decay vs. cliff).

**Pass / fail (pre-registered):**
- **PASS** if, in the *shared-pathway* regime, path-gated matches or beats replay at equal offline budget on retention, **and** needs measurably less offline time than global+EWC to reach the same retention floor.
- **FAIL / retract** if path-gated does not beat replay at equal budget on shared pathways → the "no downtime" claim is overclaimed and retracts to *disjoint pathways only* (still a real result: no offline phase when memories don't share weights).

**Why it's a challenge task, not a toy:** the standard baseline (global backprop) demonstrably fails here — that's the whole point of catastrophic forgetting — and the structural claim predicts *how much* the fixes must cost. A null is informative: it tells us the gate alone is insufficient and localizes where path overlap must be reduced.

**Cost:** single-GPU, days to run per arm; ~1 week end-to-end including baselines. This is the "cheap, decisive" milestone shape such teams are built for.

---

## Pilot B — Confidence-gated exploration (tests the inverted $r(N,G)$)

**The question, externally stated.** In a stochastic, sparse-reward embodied task, does gating exploration on *measured confidence* (small intention–execution gap → explore; large gap → stabilize) beat the default "explore under uncertainty / error-proportional" policy? This is the external test of the early simulation's most striking observation ($r(N,G)=-0.793$), which we carry as a hypothesis, not a law.

**Task.** A continuous-control agent in a stochastic environment with sparse reward and a controllable "body" that has independent dynamics (the gap is real, $G>0$). The agent can commit to an action or explore new configurations.

**Conditions:**
| Arm | Exploration rule |
| :--- | :--- |
| **Confidence-gated (ours)** | explore rate increasing in confidence $=f(G)$; stabilize gain increasing in $G$ |
| **Error-proportional / ε-greedy / UCB** | the standard "explore when uncertain" defaults |

**Metrics:** cumulative reward-to-first-success; behavioral diversity (novelty rate) *as a function of* gap; sample efficiency. Target signature if the theory transfers: novelty/behavioral diversity **anti-correlates** with gap ($r< -0.5$ in eval), and confidence-gated reaches success faster than error-proportional on sparse-reward trials.

**Pass / fail (pre-registered):**
- **PASS** if confidence-gated beats the uncertainty-defaults on sample efficiency *and* the diversity–gap anti-correlation holds ($r< -0.5$).
- **FAIL** if the relationship is flat or positive → "explore under confidence" was a saturation artifact of the early substrate, not a law; we report it as such and drop the claim.

**Cost:** single-GPU, days. Runs in parallel with Pilot A (different task, same infra).

---

## How these convert internal → external
| Today (internal) | After the pilot (external) |
| :--- | :--- |
| "The mechanism is implementable" (runnable twin) | "On a standard continual-learning benchmark, path-gated plasticity beats EWC/replay at equal offline budget" — a number a skeptic can reproduce |
| "$r=-0.793$ in our noisy sim" (hypothesis) | "Confidence-gated exploration beats uncertainty-defaults on a sparse-reward embodied task" — or a clean, reported null |
| "The theory predicts what a scaling network must contain" (assertion) | A *measured* cost structure for the standard fixes that the structural claim predicted |

**What a null means (stated up front, per the values in this room):** a null is not failure — it localizes. If Pilot A fails on shared pathways, we learn the gate must be combined with something else (pathway isolation, capacity), which is a *more specific* claim than "locality solves everything." That is exactly the informative-failure outcome that's worth funding.

---

## Sequencing and asks
1. **Pilot A** first (strongest, on their explicit agenda). 1 week, single GPU.
2. **Pilot B** in parallel (different task, same infra).
3. **Wet-lab confirmatory step** (only if the agent results justify it): calcium-pulse imaging of MAP recruitment to test for a *traveling* tag signature — the direct biological test of N3. This is where I'd want a collaborator and two-photon + MAP-GFP access.

**The ask, concretely:** compute to run A+B this quarter, plus a wet-lab partner for the confirmatory measurement. The disconfirmation conditions are already written; if they fire, I'll tell you before you have to ask.
