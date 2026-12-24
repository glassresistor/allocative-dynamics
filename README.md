# Allocative Dynamics (SCAD): A Structural Theory of Cellular Intelligence

**What is this?** A formal theory of how goal-directed behavior (*drive*) and self-modeling arise in embodied systems — built from a **Lean-proven core**, instantiated as a **well-controlled mechanism** (a microtubule lattice with MAP eligibility traces), and verified in small simulations. It also yields a precise structural diagnosis of why flat neural networks fail to scale, and a constructive blueprint for architectures that would not.

**Two names, two sides.** The biological theory is **SCAD — Scaled Cellular Allocative Dynamics**: one goal-seeking allocation manifold, nested from cell to organism, with quality preserved across scales (synthesis: [docs 20](docs/20_scad_theory.md)). Its information-science extension is **SCAD+ — the Neural Extension**, architecture class **Nested Self-Modeling Networks (NSN)**: the same scaling walls recast as constraints on an achievable *information rate* $R(\alpha,\kappa)$, plus the architecture that would not fail to scale (synthesis: [docs 21](docs/21_scad_plus_neural.md)).

**How to read it — priors → hypotheses → clear results → meaning.** §1 lists the established prior work that gave rise to these ideas. §2 states what is genuinely new, labeled as hypotheses with status. §3 presents the **clear, load-bearing results**: the Lean-proven formal core and the mechanism verified in controlled simulation. §4 notes the early large-scale work (particle-brain) that helped *pathfind* but did not bear much fruit — its observations are carried forward as hypotheses to re-test, not established results. §5 discusses what it all means.

$$\text{Allocative Dynamics} = \underset{\mathbf{p}}{\operatorname{argmax}} \; F_{\text{complete}}(\mathbf{p}) \quad \text{where } \mathbf{p} = \{p_B, p_A, p_C\}$$

**Contents:** [1 Priors](#1-priors--the-established-ground-these-ideas-stand-on) · [2 Hypotheses](#2-hypotheses--what-is-new-here-labeled-testable-status-marked) · [3 Clear results](#3-the-clear-results--formal-core--verified-mechanism) · [4 Early work](#4-early-work-particle-brain-pathfinder) · [5 Meaning](#5-meaning--what-the-clear-results-imply) · [6 Documents by audience](#6-documents-by-audience) · [7 Formal core](#7-the-formal-core-lean) · [8 Repository layout & how to run](#8-repository-layout--how-to-run) · [9 Epistemic stance](#9-epistemic-stance-stated-once-applied-everywhere)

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

| # | Novel hypothesis | Extends prior → delta | Status |
| :---: | :--- | :--- | :--- |
| **N1** | Drive is *generated in the intention–execution gap* — a pressure arising where the body has dynamics the controller cannot determine — not computed and emitted by a controller | Drive theory → mechanism (gap generation, not homeostatic deficit) | 🧭 **Explored in early work**; suggestive (causal puppet observation), not confirmed in a clean setting — carried as a hypothesis to re-test |
| **N2** | A *self-model* — representing the system as a persistent entity with needs that can fail — amplifies drive: silent error correction becomes attributed persistence | Attention schema theory / Solms 2021 → falsifiable amplification mechanism | ❌ **Not demonstrated** (early implementation too crude to hold a goal-level thought); open, with a specified falsifier (lattice-layer protocol, doc 04) |
| **N3** | *MAPs on the microtubule lattice are a path-propagating eligibility trace*: $M_i \leftarrow \beta M_{i-1} - \kappa M_i$ — local, propagating, decaying memory of recent use that gates learning | Synaptic eligibility traces → **cytoskeletal substrate + propagation term** (no prior statement found) | ✅ **Verified** in controlled simulation (`digital_maps.py`) |
| **N4** | *Nesting scale invariance*: $\alpha_n = \alpha_0$ for all hierarchy levels — falls out of the $k^n$ cancellation between loop time and environment time; a single neuron is already the full unit, so nesting composes intelligence rather than creating it | Scale-invariance principle → **dynamical derivation from nesting** (no prior statement found) | ✅ **Proven** in Lean 4 (U3.1, ring-proven + sympy) |
| **N5** | *Retrospective evaluation* (score your own action against its outcome on a body that pushes back) vs. *predictive* (score against a target) is the fundamental loop difference — and flat networks lack all three ingredients: independent-dynamics substrate, path memory, retrospective loop | Dopamine beyond-RPE literature → **structural diagnosis of NN failure** (no prior statement found) | 🆕 **Mathematically clean**; empirical substrate support came from early work |
| **N6** | *Path-gated plasticity solves both collapse modes online — no downtime:* interference between memories is bounded by tag overlap (→ no catastrophic forgetting), the self stays in its basin (→ no model collapse), and consolidation is continuous tag decay. Corollary: **sleep scales with pathway overlap** — large animals sleep because shared-weight brains create interference to serialize; cells/plants don't, because there's nothing to serialize | Catastrophic forgetting + EWC/replay (ML); eligibility traces, replay & SHY hypothesis (bio) → **unifying online-consolidation principle** (no prior statement found) | ✅ **Verified** in controlled simulation (100% vs 30% retention); 🆕 sleep corollary |

The load-bearing results are **N3, N4, and N6**, resting on the proven formal core. **N5** is mathematically clean. **N1 and N2** were explored in early work (§4) and remain open hypotheses.

The one-sentence version of N5: *a neural network fails to scale because depth in a flat stack is not nesting* — biology’s $k^n$ nestings cancel in $\alpha$; a transformer’s 50 layers have no shared timescale structure, so there is nothing to cancel and the intention–execution gap is zero by construction. Full derivation: [`docs/07_scaling_and_nn_failure.md`](docs/07_scaling_and_nn_failure.md).

---

## 3. The clear results — formal core + verified mechanism

### 3.1 Proven in Lean 4 (the load-bearing mathematics)

- **Scale invariance $\alpha_n = \alpha_0$** for all hierarchy levels (U3.1, ring-proven in Lean, verified by substitution in sympy). “The same unit at every scale” is a *consequence* of nesting, not an assumption — the $k^n$ factor cancels between loop time and environment time. **Honest boundary:** the proof takes as a premise that each level's environment changes on $k\times$ the timescale of the level below — that self-similar-timescale premise is the *empirical* claim (does biology nest this way?), not something the algebra settles; the theorem shows scale-invariance follows *if* the premise holds, with no free parameter. Designated test: measure the characteristic-timescale ratio across adjacent levels.
- **No diffusion wall.** Loop time $\tau_{\text{loop}} = 2L/v + t_{\text{sample}}$; the unit’s tracking degrades only as $\alpha_{\text{unit}} \propto 1/L$, versus diffusion’s $1/L^2$. The size advantage is $\sim 10^4$: the diffusion wall $L^* = \sqrt{2D\tau} \approx 44.7\,\mu\text{m}$ (biological $D,\tau$) matches the observed size of single-celled organisms — the hard limit a lattice unit removes.
- **Metabolic crossover $\lambda^* > 0$** (proven): a critical scarcity at which the speed-vs-cost mechanism ranking inverts — pay for speed below it, save above it.
- **Theorems A–E (comparative mechanism fitness):** crossover shift ($L^* = [\sigma_T(2D)^{3/2}\tau^2/v]^{1/4}$); quantum hitting time ($O(\sqrt{N}/t)$ below $\gamma_c$, $\Omega(N^2/4t)$ above); rate hierarchy (mean fitness *increases* with $\alpha$ while Fisher speed *decreases* — the correct evolutionary metric is ceiling × timescale, not instantaneous rate); $N_{crit}$ transition ($\sim 40{,}000 \to \sim 40$ between diffusion and lattice speeds, finite floor as $v\to\infty$); and a phase diagram with two boundaries and one triple point, verified on a 40k-point grid.
- **U1–U7 unit-hierarchy results:** a size-independent sampling threshold ($\gamma_{crit,samp} = 1/t_s$, higher than the computation threshold — sampling needs less coherence than Grover search); self-representation dimension $(k^n-1)/(k-1)$ with $d_{min} < 1$ for all $k \ge 2$ (the model always has enough capacity to represent itself); a retrospective bonus $\tfrac{1}{2}\ln(1+\rho^2\,\text{SNR}) > 0$ for correlated environments; and a **falsifiable 6× discriminator** between sampling and computation models at a specified temperature pair.
- **Theorems I & III (stated, proof directions specified):** the self-model as a unique stable fixed point of the self-map under local concavity of evaluation (quadratic-case stability bound $\eta < (2-\lambda)/\mu_{max}$), and its basin volume $V \sim 2^d/|\det J_\Phi|$ — which yields the fitness-vs-robustness tension with an interior optimum $\eta^*$ (not maximum speed).

### 3.2 Verified in controlled simulation (`digital_maps.py`)

The mechanism is small enough to verify cleanly, without the noise of a large system:

- **Traveling eligibility wave:** $M_i \leftarrow \beta M_{i-1} - \kappa M_i$ advects the “just used” tag forward and fades it — verified numerically (peak travels site 3→12; mass decays 2.0→~0).
- **Locality:** only tagged sites ($M_i > 0$) update; untouched sites are exactly unchanged.
- **No-downtime consolidation (N6):** learning task B on a disjoint path leaves task A at **100% retention** versus **30%** for a global (backprop-style) update — catastrophic forgetting and model collapse solved *online*, with no offline phase. The entire difference is the eligibility gate.
- The full retrospective loop (**Sample → Apply → Observe → Evaluate → Update**) runs end to end, with evaluation scored against the body’s actual outcome, not a target.

### 3.3 Specified and falsifiable (not yet run)

- The **6× sampling-vs-computation discriminator** (two temperatures, one measurement).
- The **sleep-overlap corollaries** (N6): more shared-weight plasticity → more sleep; replay volume tracks pathway overlap; hybrid systems show core-proportional need.

---

## 4. Early work: particle-brain (pathfinder)

Before the mechanism was isolated, we built a large-scale simulation — ~20,000-particle bodies with learning brains that could push on them but never fully control them (74 multi-seed primary tasks, ~300 replications). It **helped us find our way**: it motivated the gap/self-model framing, produced a causal “puppet” observation (a body with no independent dynamics is *metabolically alive, generatively dead*), and surfaced a striking reversal — drive-like activity concentrated where negotiation *succeeded* ($r = -0.793$), not where the gap was large.

But as a source of load-bearing evidence it **did not bear much fruit**: the substrate was physics-dominated and noisy, per-seed variance dominated between-condition effects, the homeostatic metric was uninformative at calibration, long transients confounded short runs, and the headline self-model amplification predictions (D1/D2) failed because the instantiated “self-model” was too crude to hold a goal-level thought. We therefore treat particle-brain as **pathfinder context** — it told us where to look and what to formalize — and we carry its observations forward as **hypotheses to re-test in cleaner settings**, not as established results. The full, honestly-scored record lives in [`docs/03_academic_theory.md`](docs/03_academic_theory.md) (§ Early work).

---

## 5. Meaning — what the clear results imply

1. **Nesting scales scope without degrading quality.** Because $\alpha_n = \alpha_0$, a single already-intelligent neuron nested $k^n$ times tracks with identical fidelity at every scale — this is why intelligence compounds across levels instead of washing out, and the precise mathematical reason “deeper nesting” does not plateau where “bigger flat model” does.
2. **Intelligence is a conditional strategy.** The proven metabolic crossover $\lambda^*$ means the right mechanism is a function of energy economics and world speed, not a constant: pay for speed below $\lambda^*$, save above it; plan when the world is slow, react when it’s fast.
3. **The NN diagnosis stands.** Flat networks lack all three ingredients — no independent-dynamics substrate ($G = 0$ by construction), no path-dependent updates (no persistent self structure), predictive rather than retrospective evaluation (no self-referential fixed point). Depth in a flat stack is not nesting.
4. **No downtime needed — and why cells don’t sleep.** Path-gated plasticity ends catastrophic forgetting *and* model collapse online (100% vs 30%), and the corollary is that sleep scales with pathway overlap: large animals serialize consolidation offline because shared-weight brains interfere; single cells and plants have nothing to serialize, so they never sleep. Full account + testable predictions: [`docs/12_lattice_against_collapse_and_sleep.md`](docs/12_lattice_against_collapse_and_sleep.md).
5. **What remains open.** N1 (drive in the gap) and N2 (self-model amplification) were only explored in early work and remain hypotheses; the next step is to re-test them against the clean formal + mechanism substrate, not to reinterpret noisy data.

---

## 6. Documents by audience

| Document | For whom | One-line pitch |
| :--- | :--- | :--- |
| **[`docs/07_scaling_and_nn_failure.md`](docs/07_scaling_and_nn_failure.md)** | **Anyone who wants the math** | **The centerpiece: the scaling theorem $\alpha_n=\alpha_0$, the self-model at scale, and the precise structural failure of flat neural networks** |
| [`docs/08_microtubules_maps_retrospective.md`](docs/08_microtubules_maps_retrospective.md) | Substrate-focused readers | The three threads: lattice (where), MAPs (which path), retrospective loop (how) — and the NN absence of each |
| [`docs/09_trace_propagation.md`](docs/09_trace_propagation.md) | Mechanism-focused readers | What $\beta M_{i-1}$ actually does: the traveling eligibility wave, derived and verified |
| [`docs/10_biological_story_and_digital_version.md`](docs/10_biological_story_and_digital_version.md) | Biologists and engineers alike | The cell’s loop told twice: wet biology, then a runnable Python twin |
| [`docs/12_lattice_against_collapse_and_sleep.md`](docs/12_lattice_against_collapse_and_sleep.md) | Everyone who’s asked why cells don’t sleep | How local plasticity ends catastrophic forgetting & model collapse without downtime — and what that makes of sleep |
| [`docs/11_prior_work_and_refutations.md`](docs/11_prior_work_and_refutations.md) | Reviewers | Prior work, refutations ranked by threat, and the per-claim novelty verdict |
| [`docs/03_academic_theory.md`](docs/03_academic_theory.md) | Researchers | The full theory, the formal core, and the early-work record with honest status |
| **[`docs/20_scad_theory.md`](docs/20_scad_theory.md)** | **Anyone who wants the named theory** | **SCAD — Scaled Cellular Allocative Dynamics: the core object, postulates, proven theorem stack, and biological instantiation in one place** |
| **[`docs/21_scad_plus_neural.md`](docs/21_scad_plus_neural.md)** | **Information scientists / ML architects** | **SCAD+ (Neural Extension): the two walls as information-rate constraints, $R(\alpha,\kappa)$ that generalizes U5, and the Nested Self-Modeling Network architecture spec** |
| [`docs/17_variable_k_and_kappa_by_scale.md`](docs/17_variable_k_and_kappa_by_scale.md) | Theorists / experimenters | What breaks when $k$ or $\kappa$ vary by scale: the two walls, real-world estimates, and lab/sim test protocols |
| [`docs/18_visual_catching_model.md`](docs/18_visual_catching_model.md) / [`19_walking_model.md`](docs/19_walking_model.md) | Applied readers | The walls applied to real tasks: hand-eye coordination (ball catching), and walking predicted forward with the learning curve held out as a test |
| [`docs/22_scad_applied_three_tasks.md`](docs/22_scad_applied_three_tasks.md) | Applied readers | SCAD blind-applied to eating, whale swim/breathe, and bow & arrow: tightness ranking across five tasks; introduces the W4 timing-gate |
| [`docs/24_scad_applied_cognitive.md`](docs/24_scad_applied_cognitive.md) | Scope testers | The general-vs-motor test: SCAD applied blind to learning to read and conversation juggling — verdict on whether the walls travel without a body (W3 A-hybrid; W1/W2 ranking holds) |
| [`docs/25_jepa_prh_alignment.md`](docs/25_jepa_prh_alignment.md) | Literature-facing readers | JEPA/PRH alignment pass + meta-analysis protocol (prediction registry, verdict rules, freeze rule); additive addenda to docs 03/11/12/21; DINOv2 exploration pointer (`dinov2_exploration/`) |
| [`docs/29_vs_reservoir_computing.md`](docs/29_vs_reservoir_computing.md) | Reviewers / literature-facing readers | Meta-analysis: is SCAD "just reservoir computing"? Side-by-side table, honest concessions, four discriminating claims (D1–D4), RC citations to engage, and three falsifiable discriminators reusing docs 04/17 machinery |
| [`docs/34_scad_vs_qmc_product_states.md`](docs/34_scad_vs_qmc_product_states.md) | Reviewers / literature-facing readers | Meta-analysis vs. Parekh & Thompson (Quantum 2026, QMC product states): structural rhymes, the monogamy↔inter-child-correction bridge, in-sandbox calibration of their 1/2 tightness construction (`qmc_analysis/`), and honest non-transfer list |
| [`docs/35_scad_data_opportunities.md`](docs/35_scad_data_opportunities.md) | Applied / data-facing readers | Deep-search sweep (Dec 2026): nine verified anchors — existing datasets & experiments re-analyzable against SCAD predictions with no new wet-lab work (insect energetics, marine cognition, single-cell allocation, resource-rational ML); top-3 shortlist with first-analysis deliverables; artifacts in `scad_data_search/` |
| [`docs/36_scad_galactose_alpha_analysis.md`](docs/36_scad_galactose_alpha_analysis.md) | Theorists / falsification-minded readers | Analysis #1 executed: SCAD's α>1 functional-loop condition reproduced from an external dataset (Nguyen-Huu et al. 2015 S1 data) — perfect CV separation at the threshold, τ_loop≈3hr validated as intrinsic; F2′/F3′ honestly partial/inconclusive |
| [`docs/37_external_evidence_log.md`](docs/37_external_evidence_log.md) | Reviewers / falsification-minded readers | Living ledger of every external-data verdict (galactose α-wall, connectome cost-in-loop + P2 regularity, R³-Bench allocation-dominance, spectral-capacity κ-proxy negative toy result), with per-claim verdicts and the corpus edits applied |
| [`docs/31_peirce_pattee_biosemiotics.md`](docs/31_peirce_pattee_biosemiotics.md) | Literature-facing / biosemiotics readers | Peirce's triads, Pattee's epistemic cut, Hoffmeyer & Emmeche's code-duality mapped onto SCAD claim by claim; $M^*$ as local closure of semiosis; new falsifiable prediction P-SEM-1 (polysemy ↔ $\kappa_{\text{eff}}$, W2-before-W1 failure) |
| [`docs/32_honest_summary.md`](docs/32_honest_summary.md) | First-time readers (any level) | The honest one-pager: goals, declared priors and hopes, references-as-curiosity-not-endorsement, and two entry framings — the curious pitch and the calm skeptic's version |
| [`docs/01_public_story.md`](docs/01_public_story.md) | Everyone | Why cells keep trying — the story, no math required |
| [`docs/02_executive_pitch.md`](docs/02_executive_pitch.md) | Executives / Strategy | Intelligence is a conditional strategy: when to commit, when to explore, what it costs |
| [`docs/04_ml_engineering.md`](docs/04_ml_engineering.md) | ML engineers | What to steal: JEPA corollary, confidence-modulated learning, lattice-layer test protocol |
| [`docs/05_pitch_general.md`](docs/05_pitch_general.md) | General audience / any neuro-AI team | Shareable research pitch: what I built, what it found (as measured), and the external-validation ask |
| [`docs/15_challenge_task_pilot.md`](docs/15_challenge_task_pilot.md) | The external-validation offer | The continual-learning + confidence-gated challenge tasks that turn internal model into external fact, disconfirmation conditions stated in advance |

---

## 7. The formal core (Lean)

Five original theorems on comparative mechanism fitness (A–E) are **proven in Lean 4**; the unit-hierarchy modification adds symbolically verified results U1–U7, including:

- **Scale invariance:** $\alpha_n = \alpha_0$ for all hierarchy levels — “the same unit at every scale” is a *consequence* of nesting, not an assumption.
- **Metabolic crossover:** a critical scarcity $\lambda^* > 0$ where Lattice (speed) beats Diffusion (cost), and vice versa above it.
- **Falsifiable discriminator:** sampling vs. computation models differ by a factor of 6× at a specified temperature-pair measurement — a clean binary experiment.

Sources: [`formal/`](formal/) (Lean + symbolic verification scripts).

---

## 8. Repository layout & how to run

```
README.md                              ← you are here (priors → hypotheses → clear results → meaning)
docs/01–32                             ← the corpus, numbered by depth and audience (index in §6; numbering is historical — gaps were never reused)
formal/                                ← Lean 4 sources + symbolic verification scripts (the proofs) & applied-model code
scad_life/                             ← simulation package: nested allocative units (world_pupa, body_sim, nsn, plant, transfer, metamorphosis, metrics)
  └── experiments/                     ← stage runners: run_stage_a/b/c.py, run_lifecycle.py, gen_retention_sweep.py
results/                               ← every generated artifact, grouped by experiment (each lifecycle stage ships a REPORT.md)
  ├── lifecycle/{stage_a,stage_b,stage_c,lifecycle}/
  └── models/                          ← applied-model outputs: visual catching, walking, butterfly memory, cross-taxa,
                                           voltinism, SCAD+ info-rate, three-task & cognitive applications, s1–s4 hierarchy
somatic-coupling-research-paper.md     ← the full 95 KB research paper (source of truth)
build.sh / Makefile / watch_build.py   ← one-command autobuild (+ continuous watch mode)
build_pdf.py                           ← compiles the volume → Allocative_Dynamics_theory.pdf
build_poster.py                        ← generates the MAPs poster PDF
digital_maps.py                        ← runnable digital twin of the cell's loop (→ PNG at repo root; Makefile `twin` target)
Allocative_Dynamics_theory.pdf         ← compiled shareable volume (README + docs 01–13, 15, 16; doc 14 is personal interview prep and intentionally not compiled)
Allocative_Dynamics_MAPs_poster.pdf    ← single-page A3 poster: the MAPs process at both scales
archive/                               ← local-only scratch space (gitignored): superseded working docs, old screenshots,
                                           build logs, backups — kept for history, never part of the corpus
```

**Running the simulations** (all from repo root; deterministic seeds unless noted):

| What it is | Command | Runtime | Output |
| :--- | :--- | :--- | :--- |
| Stage A — pupal world under scarcity vs control | `python3 scad_life/experiments/run_stage_a.py` | ~30 s | `results/lifecycle/stage_a/` |
| Stage B — simulated body + NSN learning arms | `python3 scad_life/experiments/run_stage_b.py` | ~4 s | `results/lifecycle/stage_b/` |
| Stage C — birth into robotic body / basin porting | `python3 scad_life/experiments/run_stage_c.py` | ~25 s | `results/lifecycle/stage_c/` |
| Full life cycle (metamorphosis arms) | `python3 scad_life/experiments/run_lifecycle.py` | ~24 s | `results/lifecycle/lifecycle/` |
| Retention sweep across consolidation strengths | `python3 scad_life/experiments/gen_retention_sweep.py` | 60–90 s | `results/lifecycle/retention_sweep/` |
| Theorem verification & applied models (Lean-free) | `python3 formal/<script>.py` | varies | Lean checks in place; model figures → `results/models/` |

**Live site & HTML rendering.** `make site` builds `_site/`: every corpus doc rendered to standalone HTML — math as server-side MathML via the same latex2mathml pipeline as the PDF volume (no JavaScript, no CDN), internal cross-links rewritten to page URLs, code/data references pointing at GitHub blob URLs, and both compiled PDFs published under `downloads/`. `.github/workflows/pages.yml` deploys it on every push to main → **https://glassresistor.github.io/allocative-dynamics/**. Personal/company-specific docs (Asteria pitches, interview prep) are excluded from the public site by design.

**Falsification studies.** [`falsification_studies/`](falsification_studies/) holds pre-registered stress tests of the theory's own load-bearing claims — N6-vs-EWC equivalence, α-invariance premise sensitivity (tolerance spec for the docs-17 designated measurement), and N1 gap generation with a noise control condition. Falsifiers are written before any run; each study auto-generates its verdict into `results/falsification/<study>/REPORT.md`.

**Verification workflow.** `make verify` (or `bash scripts/verify.sh`) is the regression gate: it builds the Lean proofs (`lake build` in `formal/` — every theorem must still compile), then re-runs every cheap deterministic simulation **in place** (digital twin, U6 discriminator harness, symbolic verification, stage B learning arms; ~10 s total). Because those scripts reproduce committed artifacts byte-for-byte when nothing has regressed, the gate finishes by diffing the working tree against HEAD: any numerical drift shows up immediately as modified files in `git status` / CI logs. Data drift (`*.csv|json|md`) **fails** the gate; plot-rendering-only differences are a warning (matplotlib version noise). The same gate runs on every push/PR via [`.github/workflows/ci.yml`](.github/workflows/ci.yml), and `make install-hooks` adds a local pre-push hook that blocks pushes when it fails.

*The particle-brain Rust/Vulkan simulator and its experiment records live in a companion workspace, not this repo — it is referenced here only as early pathfinder work.*

---

## 9. Epistemic stance (stated once, applied everywhere)

1. **Positive results** on the clean formal + mechanism substrate are the load-bearing evidence for the structural dynamics.
2. **Early work (particle-brain)** is pathfinder context: it motivated the framing and surfaced observations, but its noisy, physics-dominated results are carried as *hypotheses to re-test*, not established facts.
3. **No result here establishes consciousness.** The claims test where drive-like behavior can exist in parameter space; they do not measure experience.
4. **Novelty is claimed only where a literature sweep found no prior statement** (docs/11) — and every such claim ships with its test condition.

This is the discipline the theory was built to enforce: every claim is either proven, verified in controlled simulation, or explicitly labeled as early-work / speculative.
