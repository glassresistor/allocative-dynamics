# Allocative Dynamics: A Structural Theory of Cellular Intelligence

**What is this?** A theory of how goal-directed behavior (*drive*) arises in embodied systems, built from a formal framework (Lean-proven theorems), tested in a deterministic particle-brain simulation (74 multi-seed primary tasks + ~300 replication runs), and translated into an architectural blueprint for predictive AI.

**How to read it — priors → hypotheses → tests → meaning.** Section 1 lists the established prior work that gave rise to these ideas. Section 2 states what is genuinely new, explicitly labeled as hypotheses with their test conditions and current status. Section 3 reports how those hypotheses fared; section 4 discusses what the results mean. Nothing here is presented as established that has not been tested or credited.

$$\text{Allocative Dynamics} = \underset{\mathbf{p}}{\operatorname{argmax}} \; F_{\text{complete}}(\mathbf{p}) \quad \text{where } \mathbf{p} = \{p_B, p_A, p_C\}$$

---

## 1. Priors — the established ground these ideas stand on

We did not start from nothing. Every load-bearing idea in this corpus extends something already known:

| Prior (established) | What it gives us | Source |
| :--- | :--- | :--- |
| **Neurons are sophisticated processors**, not point units — dendritic nonlinearities let a single neuron compute what a network of point neurons needs | The base unit of nesting is an already-intelligent cell | Poirazi/Mel/Mainen dendritic computation; *Science* 2021, “Architectures of neuronal circuits” |
| **Eligibility traces** — slowly decaying tags on recently used synapses that gate plasticity when an outcome arrives | The local, gated, forgetting learning mechanism (N3 extends it to the cytoskeleton) | Frontiers in Neural Circuits 2018; bioRxiv 2023 “Cellular Substrate of Eligibility Traces”; *Trends Cogn. Sci.* 2025 |
| **Scale invariance / self-similarity** as an organizing principle of brain networks across scales | The nesting structure that N4 formalizes dynamically | *Sci. Rep.* 2021; arXiv:2506.12117 (AI–brain scale-invariant representations) |
| **Drive theory** — motivation arises from internal states of need / homeostatic disturbance; recent revisions tie drive to consciousness and variational free energy | The phenomenon we explain, plus the closest competing formalization | Classical drive theory; Solms, *Revision of Drive Theory* (2021) |
| **Dopamine beyond reward-prediction-error** — outcome signals richer than pure prediction error | Directional support for retrospective (outcome-scored) evaluation over purely predictive loops (N5) | *Nat. Neurosci.* 2024; *Nat. Rev. Neurosci.* 2025 reviews |
| **Cerebellar damage → loss of automaticity → increased attentional demand for movement** | Clinical corroboration of the “damaged gap-closer widens the gap” prediction (N5) | *J. Neurophysiol.* 2001; cerebellar clinical literature |
| **Microtubule quantum substrate** — tubulin tunneling devices; MAP-mediated logic-gate-like behavior and pathway selection across a microtubule network | Convergent support for the lattice + MAPs substrate (N3) | Ghosh 2014/2016; Mavromatos, Mershin & Nanopoulos, *Eur. Phys. J. Plus* **140**:1116 (2025) |
| **Decoherence bounds** — sustained quantum coherence in warm wet tissue is far too short for computation | The hard boundary we respect: the theory needs *one noisy sampling event*, never sustained coherence | Tegmark, *Phys. Rev. E* **61**:4194 (2000) |

Full literature sweep with per-claim novelty verdicts and refutation ranking: [`docs/11_prior_work_and_refutations.md`](docs/11_prior_work_and_refutations.md).

---

## 2. Hypotheses — what is new here (labeled, testable, status-marked)

| # | Novel hypothesis | Extends prior → delta | Tested by | Status |
| :---: | :--- | :--- | :--- | :--- |
| **N1** | Drive is *generated in the intention–execution gap* — a pressure arising where the body has dynamics the controller cannot determine — not computed and emitted by a controller | Drive theory → mechanism (gap generation, not homeostatic deficit) | H3 causal puppet experiment; J2 gap-floor sweep | ⚠️ **Revised**: autonomy is constitutive of novelty (PASS), but the gap measures *engagement*, not generation (R8 inversion) — see §4 |
| **N2** | A *self-model* — representing the system as a persistent entity with needs that can fail — amplifies drive: silent error correction becomes attributed persistence | Attention schema theory / Solms 2021 → falsifiable amplification mechanism | D1/D2 self-model disruption experiments | ❌ **Fails in this implementation** (no goal-level self-model was instantiated); survives as hypothesis with a specified falsifier (lattice-layer protocol, doc 04) |
| **N3** | *MAPs on the microtubule lattice are a path-propagating eligibility trace*: $M_i \leftarrow \beta M_{i-1} - \kappa M_i$ — local, propagating, decaying memory of recent use that gates learning | Synaptic eligibility traces → **cytoskeletal substrate + propagation term** (no prior statement found) | `digital_maps.py` runnable twin; lattice-layer test protocol (beacon / trace / tug-of-war) | 🆕 **Novel claim**; qualitative signatures (traveling wave, locality, gap floor) reproduced in the digital twin |
| **N4** | *Nesting scale invariance*: $\alpha_n = \alpha_0$ for all hierarchy levels — falls out of the $k^n$ cancellation between loop time and environment time; a single neuron is already the full unit, so nesting composes intelligence rather than creating it | Scale-invariance principle → **dynamical derivation from nesting** (no prior statement found) | Lean ring-proof (U3.1) + sympy verification | ✅ **Proven** (formal core) |
| **N5** | *Retrospective evaluation* (score your own action against its outcome on a body that pushes back) vs. *predictive* (score against a target) is the fundamental loop difference — and flat networks lack all three ingredients: independent-dynamics substrate, path memory, retrospective loop | Dopamine beyond-RPE literature → **structural diagnosis of NN failure** (no prior statement found) | R3 causal puppet; six-point failure table (doc 07) | 🆕 **Novel claim**; substrate half corroborated causally (R3) |
| **N6** | *Path-gated plasticity solves both collapse modes online — no downtime:* interference between memories is bounded by tag overlap (→ no catastrophic forgetting), the self stays in its basin (→ no model collapse), and consolidation is continuous tag decay. Corollary: **sleep scales with pathway overlap** — large animals sleep because shared-weight brains create interference to serialize; cells/plants don't, because there's nothing to serialize | Catastrophic forgetting + EWC/replay (ML); eligibility traces, replay & SHY hypothesis (bio) → **unifying online-consolidation principle** (no prior statement found) | `digital_maps.py` (C): 100% vs 30% retention; corollaries 1–4 as measurements | 🆕 **Novel claim**; forgetting half demonstrated in the digital twin |

The one-sentence version of N5: *a neural network fails to scale because depth in a flat stack is not nesting* — biology’s $k^n$ nestings cancel in $\alpha$; a transformer’s 50 layers have no shared timescale structure, so there is nothing to cancel and the intention–execution gap is zero by construction. Full derivation: [`docs/07_scaling_and_nn_failure.md`](docs/07_scaling_and_nn_failure.md).

---

## 3. Tests — the honest scoreboard

| # | Claim (hypothesis) | Result | What it means |
| :--- | :--- | :--- | :--- |
| 1 | **Body autonomy is constitutive of novelty** (H3 → N1) | ✅ **PASS (causal)** | A “puppet” body that moves only on command is metabolically alive but generatively dead. Novelty comes from the body’s independence, not the controller’s weakness. |
| 2 | **The gap–novelty trade-off** (H2 → N1) | ⚠️ **INVERTED** (r = −0.793) | The system explores when *succeeding*, not when struggling. The gap is a **confidence gauge / stability indicator**, not an error signal driving exploration. |
| 3 | **Self-model amplifies drive** (D1/D2 → N2) | ❌ **FAILS here** | No goal-level self-model was instantiated (the latent report tracks activity, not intention). Survives as a hypothesis requiring higher complexity — with a specified test protocol. |
| 4 | **Free-energy organizes novelty** (J1) | ❌ **FAILS** | Aggregate drive error shows no inverted-U and no minimization. The physics bridge is demoted to naming coincidence, per the theory’s own decision rule. |

**Also solid:** latent state is a near-complete linear readout of body dynamics (R² up to 0.996); latent dynamics share the physical system’s power spectrum (ρ = 0.80–0.93); behavior degrades smoothly under perturbed physics (level-4 evidence); and the measured gap plateaus at a positive floor as control authority increases (reflexivity floor, holds as stated).

---

## 4. Meaning — what the results mean

1. **The revised central claim.** Drive-like activity does not grow *in* the gap; it concentrates **where negotiation succeeds**. The gap is a stability indicator / confidence gauge. This inverts the popular “explore under uncertainty” default: commit under low error, stabilize under high error. Both the corpus’s own best negative result (R8) and external value-based motivation literature point this way — the original “drive grows in the gap” is retired to historical status.
2. **The NN diagnosis stands.** The three structural absences (no independent-dynamics substrate → $G=0$ by construction; no path-dependent updates → no persistent self structure; predictive rather than retrospective evaluation → no self-referential fixed point) are mathematical, not empirical — “bigger model” plateaus where “deeper nesting” does not.
3. **The constructive corollary.** A network that scales biologically needs: a body with independent dynamics, MAP-style path-gated updates, a retrospective evaluation loop, self-prediction as byproduct, and a cost layer $\lambda C(L,m)$ in the objective. JEPA-style models gesture at the last two; an embodied predictive agent is the open architecture question (doc 04).
4. **No downtime needed — and why cells don't sleep.** Path-gated plasticity solves catastrophic forgetting *and* model collapse online: interference is bounded by path overlap (digital twin: 100% vs 30% retention), the self stays in its basin, and consolidation is continuous tag decay. The corollary (N6): **sleep scales with pathway overlap** — large animals serialize consolidation offline because their shared-weight brains interfere; single cells and plants have nothing to serialize, so they never sleep. Full account + testable predictions: [`docs/12_lattice_against_collapse_and_sleep.md`](docs/12_lattice_against_collapse_and_sleep.md).
5. **What remains to be settled.** The genuinely novel claims (N3, N5-loop, N6) are qualitative so far; N2 has zero positive evidence and a designated falsifier; N4 is proven. The next experiments are measurements, not reinterpretations (doc 03 §9).

---

## 5. Documents by audience

| Document | For whom | One-line pitch |
| :--- | :--- | :--- |
| [`docs/01_public_story.md`](docs/01_public_story.md) | Everyone | Why cells keep trying — the story, no math required |
| [`docs/02_executive_pitch.md`](docs/02_executive_pitch.md) | Executives / Strategy | Intelligence is a conditional strategy: when to commit, when to explore, what it costs |
| [`docs/03_academic_theory.md`](docs/03_academic_theory.md) | Researchers | The full theory, all 14 hypotheses with honest pass/fail status, and the revision program |
| **[`docs/07_scaling_and_nn_failure.md`](docs/07_scaling_and_nn_failure.md)** | **Anyone who wants the math** | **The centerpiece: the scaling theorem $\alpha_n=\alpha_0$, the self-model at scale, and the precise structural failure of flat neural networks** |
| [`docs/08_microtubules_maps_retrospective.md`](docs/08_microtubules_maps_retrospective.md) | Substrate-focused readers | The three threads: lattice (where), MAPs (which path), retrospective loop (how) — and the NN absence of each |
| [`docs/09_trace_propagation.md`](docs/09_trace_propagation.md) | Mechanism-focused readers | What $\beta M_{i-1}$ actually does: the traveling eligibility wave, derived and verified |
| [`docs/10_biological_story_and_digital_version.md`](docs/10_biological_story_and_digital_version.md) | Biologists and engineers alike | The cell’s loop told twice: wet biology, then a runnable Python twin |
| [`docs/11_prior_work_and_refutations.md`](docs/11_prior_work_and_refutations.md) | Reviewers | Prior work, refutations ranked by threat, and the per-claim novelty verdict |
| [`docs/12_lattice_against_collapse_and_sleep.md`](docs/12_lattice_against_collapse_and_sleep.md) | Everyone who's asked why cells don't sleep | How local plasticity ends catastrophic forgetting & model collapse without downtime — and what that makes of sleep |
| [`docs/04_ml_engineering.md`](docs/04_ml_engineering.md) | ML engineers | What to steal: JEPA corollary, confidence-modulated learning, lattice-layer test protocol |

---

## 6. The formal core (Lean)

Five original theorems on comparative mechanism fitness (A–E) are **proven in Lean 4**; the unit-hierarchy modification adds symbolically verified results U1–U7, including:

- **Scale invariance:** $\alpha_n = \alpha_0$ for all hierarchy levels — “the same unit at every scale” is a *consequence* of nesting, not an assumption.
- **Metabolic crossover:** a critical scarcity $\lambda^* > 0$ where Lattice (speed) beats Diffusion (cost), and vice versa above it.
- **Falsifiable discriminator:** sampling vs. computation models differ by a factor of 6× at a specified temperature-pair measurement — a clean binary experiment.

Sources: [`formal/`](formal/) (Lean + symbolic verification scripts).

---

## 7. Repository layout

```
README.md                              ← you are here (priors → hypotheses → tests → meaning)
docs/01–11                             ← the corpus, by audience and depth
formal/                                ← Lean 4 sources + symbolic verification (the proofs)
somatic-coupling-research-paper.md     ← the full 95 KB research paper (source of truth)
build.sh / Makefile / watch_build.py   ← one-command autobuild (+ continuous watch mode)
build_pdf.py                           ← compiles the volume → Allocative_Dynamics_theory.pdf
build_poster.py                        ← generates the MAPs poster PDF
digital_maps.py                        ← runnable digital twin of the cell's loop (→ PNG)
Allocative_Dynamics_theory.pdf         ← compiled 12-document volume
Allocative_Dynamics_MAPs_poster.pdf    ← single-page A3 poster: the MAPs process at both scales
```

*The particle-brain Rust/Vulkan simulator and experiment records live in a companion workspace, not this repo.*

---

## 8. Epistemic stance (stated once, applied everywhere)

1. **Positive results** on this single-substrate system are *necessary* evidence for the structural dynamics — if they don’t appear here, the dynamical claims are wrong.
2. **Negative results** disconfirm specific predictions, independent of any metaphysics about substrate.
3. **No result here establishes consciousness.** The experiments test where drive-like behavior lives in parameter space; they do not measure experience.
4. **Novelty is claimed only where a literature sweep found no prior statement** (docs/11) — and every such claim ships with its test condition.

This is the discipline the theory was built to enforce: every claim is either tested or explicitly labeled speculative.
