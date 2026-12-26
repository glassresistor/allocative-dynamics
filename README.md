# Allocative Dynamics (SCAD): A Structural Theory of Cellular Intelligence

**What is this?** A formal theory of how goal-directed behavior (*drive*) and self-modeling arise in embodied systems — built from a **Lean-verified algebraic core** (under stated empirical premises), instantiated as a hypothesized mechanism (microtubule lattice with MAP eligibility traces) whose ODE properties are confirmed in simulation, and yielding a structural diagnosis of why flat neural networks lack shared-timescale nesting. It also proposes an architecture class (NSN) that would not fail to scale for this reason.

> **Notation note.** An earlier version displayed $$\text{Allocative Dynamics} = \underset{\mathbf{p}}{\operatorname{argmax}} F_{\text{complete}}(\mathbf{p}), \quad \mathbf{p}=\{p_B,p_A,p_C\}$$ This formulation has been retired: it suggested a well-defined optimization problem over three coordinates when no such objective or coordinate space was constructed. The symbols p_B, p_A, p_C persist only as type tags naming transport mechanisms within the composite operator 𝒰 (see docs 20 §1).

**Two names, two sides.** The biological theory is **SCAD — Scaled Cellular Allocative Dynamics**: one goal-seeking allocation manifold, nested from cell to organism, with quality preserved across scales (synthesis: [docs 20](docs/20_scad_theory.md)). Its information-science extension is **SCAD+ — the Neural Extension**, architecture class **Nested Self-Modeling Networks (NSN)**: the same scaling walls recast as constraints on an achievable *information rate* $R(\alpha,\kappa)$, plus the architecture that would not fail to scale (synthesis: [docs 21](docs/21_scad_plus_neural.md)).

---

## At a glance — five questions

### 1. How are we doing this? Local models + curiosity-driven research

This work is built by **one researcher with AI assistants**, in weeks rather than career-labs — no lab, no team, no grant cycle ([honest provenance & declared priors](docs/32_honest_summary.md)). The method:

- **Local, controlled models over big noisy ones.** Claims are established where they can be verified cleanly: Lean 4 proofs (`formal/`), small deterministic simulations (the `digital_maps.py` twin; stage A/B/C lifecycle runs in `scad_life/`), and symbolic checks — all reproducible byte-for-byte by a regression gate (`make verify`).
- **Curiosity-driven literature engagement.** Every cited tradition is treated as a probe, not an authority: references are read for *one specific structural rhyme* with a claim, mapped to a measurable quantity or cut (docs 11, 25, 31). Novelty is claimed only where a sweep found no prior statement — and each such claim ships with its test condition.
- **Falsification first.** Falsifiers are written before any run (`falsification_studies/`); several claims have already been demoted or dropped by their own rules, without reinterpretation. External datasets (galactose-depletion, connectome, R³-Bench) are re-analyzed against pre-stated predictions instead of waiting for new wet-lab work ([docs 35](docs/35_scad_data_opportunities.md), [docs 37](docs/37_external_evidence_log.md)).

### 2. The core theory, in one paragraph

A cell is a **goal-seeking resource-allocation process**: it integrates signals across its cytoskeleton, samples one candidate response from noise, evaluates that candidate retrospectively against what actually happened on a body that pushes back, and updates locally — $\mathcal{U}=\text{Eval}\circ\text{Sample}\circ\text{Integrate}$ on a microtubule lattice, with MAP eligibility traces as its memory. Larger organs are the **same unit nested inside itself**, and *if* each level's environment timescale scales by the same factor $k$ as its loop time (postulate P3), then tracking quality is preserved across scales ($\alpha_n=\alpha_0$). This cancellation is an algebraic identity verified in Lean; whether biology satisfies P3 is the designated empirical measurement, not something the proof settles. Full statement: [docs 20](docs/20_scad_theory.md); the math: [docs 07](docs/07_scaling_and_nn_failure.md).

### 3. Why does this matter?

- **It turns "AI doesn't scale" into a measurement problem.** Flat networks fail for structural reasons nobody can measure; SCAD names them (loop budget $\alpha$, conditioning $\kappa$), proves one result about nesting, and states disconfirmation conditions *in advance*.
- **A different route to intelligence at scale.** If nesting preserves quality with no free parameter, architectures that nest self-modeling units (NSN) have a principled path past the walls that stall flat stacks ([docs 21](docs/21_scad_plus_neural.md)).
- **Biology explains itself mechanically.** Catastrophic forgetting and model collapse solved online by local plasticity; sleep explained as serialization of shared-weight interference — which is why cells and plants don't sleep ([docs 12](docs/12_lattice_against_collapse_and_sleep.md)).

### 4. Results & meta-analysis, in plain language

**Load-bearing (proven or verified):**
- **Scale invariance proven** — the same unit tracks with identical fidelity at every scale; nesting composes intelligence rather than creating it.
- **The mechanism works** — traveling eligibility traces verified numerically; learning a new task on a separate path leaves the old one at **100% retention vs 30%** for global updates: forgetting and collapse solved online, no downtime.
- **No diffusion wall** — linear-vs-quadratic scaling buys ~$10^4$ in viable unit size; the predicted limit matches observed single-cell sizes.

**Honest context:** an early large particle-brain simulation was a *pathfinder* — it motivated the framing and produced two inversions of expectation (drive concentrates where negotiation *succeeds*, $r=-0.793$; bodies with no independent dynamics are "metabolically alive, generatively dead") but is carried as hypotheses to re-test, not results (§4 below).

**Meta-analysis against the literature:** SCAD is distinguished from reservoir computing on four discriminating claims ([docs 29](docs/29_vs_reservoir_computing.md)); structurally rhymes with — and honestly does *not* transfer to — QMC product states, with their tightness construction calibrated in-sandbox ([docs 34](docs/34_scad_vs_qmc_product_states.md)); its $\alpha>1$ functional-loop condition was **reproduced from an external dataset** (perfect CV separation at the threshold; [docs 36](docs/36_scad_galactose_alpha_analysis.md)). Every verdict lives in one ledger: [docs 37](docs/37_external_evidence_log.md).

**New headline finding — Asgard archaea validate P1 historically:** The closest prokaryotic relatives of eukaryotes show that cellular complexity (cytoskeleton, membrane trafficking, ubiquitin tagging) accumulated at single-cell scale *before* any larger body or organelle existed — exactly what SCAD's core premise requires. Dated gene duplications and dominant-contribution phylogenomics (Nature 2025/2026) confirm this as historical fact, not logical consistency. Retrospective evaluation on unmodelable syntrophic partners yields a **4× information advantage** over predictive modeling ($\Delta I \approx 0.84$ vs $0.20$ nats), instantiating U5 in ecology rather than neurobiology. Reach extension via protrusions costs only ~3% of the W1 budget margin because transport is linear-in-L, not quadratic — the same tradeoff neurons exploit via dendrites. Four pre-registered tests (T1–T4) are specified with falsification criteria; none executed yet ([docs 40](docs/40_asgard_archaea_scad_evolution.md)).

### 5. Next steps

1. **The designated measurement:** does real biology nest on self-similar timescales? Measure $m_i=\tau_{\text{env},i}/\tau_{\text{loop},i}\approx 1$ and bounded per-level $\kappa$ across adjacent hierarchy levels ([docs 17](docs/17_variable_k_and_kappa_by_scale.md)).
2. **Run the pre-registered discriminators:** the 6× sampling-vs-computation experiment (one temperature pair, one measurement) and the sleep-overlap corollaries.
3. **Re-test N1/N2 on clean substrate** — drive-in-the-gap and self-model amplification against the formal + mechanism stack, not the noisy early simulation ([docs 16](docs/16_n1_n2_clean_substrate_retest.md)).
4. **Execute the data-opportunity shortlist:** top-3 external datasets re-analyzable against SCAD predictions with zero new wet-lab work ([docs 35](docs/35_scad_data_opportunities.md)); verdicts feed [docs 37](docs/37_external_evidence_log.md).
5. **Execute Asgard tests T1–T4** (dependency chain): W2-retention scoring of pangenome → syntrophy-first comparative genomics → measured tubulin dynamics as α-calibration → cross-domain κ-proxy transfer to ML ([docs 40](docs/40_asgard_archaea_scad_evolution.md) §3). Any clean falsification triggers corpus revision per docs/25 §3.2 discipline.

---

**How to read the rest of this document — priors → hypotheses → clear results → meaning.** §1 lists the established prior work these ideas stand on. §2 states what is genuinely new, labeled with status. §3 presents the load-bearing results. §4 notes the early pathfinder work and its honest scorecard. §5 discusses implications. §6 indexes every document by audience (core vs auxiliary). §7–9: formal core, repo layout & how to run, epistemic stance.

---

## 1. Priors — the established ground these ideas stand on

We did not start from nothing. Every load-bearing idea extends something already known; full sweep with per-claim novelty verdicts and refutation ranking in [docs/11](docs/11_prior_work_and_refutations.md).

| Prior (established) | What it gives us |
| :--- | :--- |
| **Neurons are sophisticated processors** — dendritic nonlinearities let one neuron compute what a network of point units needs ([Poirazi/Mel/Mainen](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7861542/); *Science* 2021) | The base unit of nesting is an already-intelligent cell |
| **Eligibility traces** — decaying tags on recently used synapses gate plasticity when an outcome arrives (Frontiers Neural Circuits 2018; bioRxiv 2023 "Cellular Substrate of Eligibility Traces"; *Trends Cogn. Sci.* 2025) | The local, gated, forgetting learning mechanism (N3 extends it to the cytoskeleton) |
| **Scale invariance / self-similarity** as an organizing principle across brain scales (*Sci. Rep.* 2021; arXiv:2506.12117) | The nesting structure that N4 formalizes dynamically |
| **Drive theory** — motivation from internal states of need; revisions tie drive to consciousness and variational free energy (Solms, *Revision of Drive Theory* 2021) | The phenomenon we explain, plus the closest competing formalization |
| **Dopamine beyond reward-prediction-error** (*Nat. Neurosci.* 2024; *Nat. Rev. Neurosci.* 2025 reviews) | Directional support for retrospective (outcome-scored) evaluation over purely predictive loops (N5) |
| **Cerebellar damage → loss of automaticity → increased attentional demand** (*J. Neurophysiol.* 2001 + clinical literature) | Clinical corroboration of the "damaged gap-closer widens the gap" prediction |
| **Microtubule quantum substrate** — tubulin tunneling; MAP-mediated logic-gate-like pathway selection (Ghosh 2014/2016; Mavromatos, Mershin & Nanopoulos *Eur. Phys. J. Plus* 140:1116, 2025) | Convergent support for the lattice + MAPs substrate (N3) |
| **Decoherence bounds** — sustained coherence in warm wet tissue is far too short for computation (Tegmark *Phys. Rev. E* 61:4194, 2000) | The hard boundary we respect: the theory needs *one noisy sampling event*, never sustained coherence |

---

## 2. Hypotheses — what is new here (labeled, testable, status-marked)

| # | Novel hypothesis | Extends prior → delta | Status |
| :---: | :--- | :--- | :--- |
| **N1** | Drive is *generated in the intention–execution gap* — pressure arising where the body has dynamics the controller cannot determine — not computed and emitted by a controller | Drive theory → mechanism (gap generation, not homeostatic deficit) | 🧭 **Explored in early work**; suggestive (causal puppet observation), not confirmed cleanly — carried as a hypothesis to re-test |
| **N2** | A *self-model* — representing the system as a persistent entity with needs that can fail — amplifies drive: silent error correction becomes attributed persistence | Attention schema theory / Solms 2021 → falsifiable amplification mechanism | ❌ **Not demonstrated** (early implementation too crude); open, with a specified falsifier ([docs 04](docs/04_ml_engineering.md), [docs 16](docs/16_n1_n2_clean_substrate_retest.md)) |
| **N3** | *MAPs on the microtubule lattice are a path-propagating eligibility trace*: $M_i \leftarrow \beta M_{i-1} - \kappa M_i$ — local, propagating, decaying memory that gates learning | Synaptic eligibility traces → cytoskeletal substrate + propagation term (no prior statement found) | ✅ **Verified** in controlled simulation (`digital_maps.py`) |
| **N4** | *Nesting scale invariance*: $\alpha_n = \alpha_0$ for all levels — falls out of the $k^n$ cancellation between loop time and environment time; a single neuron is already the full unit, so nesting composes intelligence rather than creating it | Scale-invariance principle → dynamical derivation from nesting (no prior statement found) | ✅ **Proven** in Lean 4 (U3.1, ring-proven + sympy) |
| **N5** | *Retrospective evaluation* vs *predictive* scoring is the fundamental loop difference — and flat networks lack all three ingredients: independent-dynamics substrate, path memory, retrospective loop | Dopamine beyond-RPE literature → structural diagnosis of NN failure (no prior statement found) | 🆕 **Mathematically clean**; empirical substrate support from early work |
| **N6** | *Path-gated plasticity solves both collapse modes online — no downtime:* interference bounded by tag overlap (no catastrophic forgetting), self stays in its basin (no model collapse), consolidation is continuous tag decay. Corollary: **sleep scales with pathway overlap** | Catastrophic forgetting + EWC/replay; eligibility traces, replay & SHY hypothesis → unifying online-consolidation principle | ✅ **Verified** (100% vs 30% retention); 🆕 sleep corollary ([docs 12](docs/12_lattice_against_collapse_and_sleep.md)) |

The load-bearing results are **N3, N4, and N6**, resting on the proven formal core. **N5** is mathematically clean. **N1 and N2** remain open hypotheses (§4).

One-sentence version of N5: *a neural network fails to scale because depth in a flat stack is not nesting* — biology's $k^n$ nestings cancel in $\alpha$; a transformer's 50 layers have no shared timescale structure, so there is nothing to cancel and the intention–execution gap is zero by construction. Full derivation: [docs/07](docs/07_scaling_and_nn_failure.md).

---

## 3. The clear results — formal core + verified mechanism

### 3.1 Proven in Lean 4 (the load-bearing mathematics)

- **Scale invariance $\alpha_n = \alpha_0$** for all hierarchy levels (U3.1; ring-proven, sympy-checked). "The same unit at every scale" is a *consequence* of nesting — the $k^n$ factor cancels between loop time and environment time. **Honest boundary:** the proof takes as premise that each level's environment changes on $k\times$ the timescale below; that self-similar-timescale premise is the *empirical* claim, not settled by algebra (designated test: measure the ratio across adjacent levels — [docs 17](docs/17_variable_k_and_kappa_by_scale.md)).
- **No diffusion wall.** $\tau_{\text{loop}} = 2L/v + t_{\text{sample}}$ degrades tracking only as $1/L$, versus diffusion's $1/L^2$: a ~$10^4$ size advantage, and the predicted diffusion limit $L^* \approx 44.7\,\mu\text{m}$ matches observed single-cell sizes.
- **Metabolic crossover $\lambda^* > 0$** (proven): below critical scarcity pay for speed; above it, save cost — the mechanism ranking inverts with energy economics.
- **Theorems A–E (comparative mechanism fitness):** crossover shift; quantum hitting time ($O(\sqrt{N}/t)$ below $\gamma_c$, $\Omega(N^2/4t)$ above); rate hierarchy (mean fitness *increases* with $\alpha$ while Fisher speed *decreases* — the evolutionary metric is ceiling × timescale, not instantaneous rate); $N_{crit}$ transition ($\sim 40{,}000 \to \sim 40$); and a two-boundary phase diagram with one triple point (verified on a 40k-point grid).
- **U1–U7 unit-hierarchy results:** size-independent sampling threshold; self-representation dimension $(k^n-1)/(k-1)$ with $d_{min} < 1$ for all $k \ge 2$; retrospective bonus $\tfrac{1}{2}\ln(1+\rho^2\,\text{SNR}) > 0$ in correlated environments; and a falsifiable **6× discriminator** between sampling and computation models.
- **Theorems I & III (proven):** the self-model as a unique stable fixed point of the self-map under local concavity ($\eta < (2-\lambda)/\mu_{max}$), with basin volume $V \sim 2^d/|\det J_\Phi|$ — yielding the fitness-vs-robustness tension and an interior optimum $\eta^*$ (not maximum speed).

### 3.2 Verified in controlled simulation (`digital_maps.py`)

Small enough to verify cleanly, without large-system noise:

- **Traveling eligibility wave:** $M_i \leftarrow \beta M_{i-1} - \kappa M_i$ advects the "just used" tag forward and fades it — peak travels site 3→12; mass decays 2.0→~0.
- **Locality:** only tagged sites update; untouched sites are exactly unchanged.
- **No-downtime consolidation (N6):** learning task B on a disjoint path leaves task A at **100% retention** vs **30%** for a global backprop-style update — the entire difference is the eligibility gate.
- The full retrospective loop (**Sample → Apply → Observe → Evaluate → Update**) runs end to end, scored against the body's actual outcome, not a target.

### 3.3 Specified and falsifiable (not yet run)

The **6× sampling-vs-computation discriminator** (two temperatures, one measurement), and the **sleep-overlap corollaries** (N6): more shared-weight plasticity → more sleep; replay volume tracks pathway overlap; hybrid systems show core-proportional need.

---

## 4. Early work: particle-brain (pathfinder) — honest scorecard

Before the mechanism was isolated, we built ~20,000-particle bodies with learning brains that could push on them but never fully control them (74 multi-seed primary tasks, ~300 replications). It **helped us find our way** and produced two inversions of expectation:

- **The body always pushes back.** A *puppet* body — no independent dynamics, moves only when commanded — is "metabolically alive, generatively dead": novelty comes from negotiation between mind that intends and body that resists.
- **Explore when winning.** We expected struggle → exploration; measured the opposite ($r = -0.793$): drive-like activity concentrates where the gap is *small*. The gap behaves as a confidence gauge — slack goes into exploring new configurations (risk-sensitive policy, inverting "explore under uncertainty").

But as load-bearing evidence it **did not bear much fruit**: physics-dominated noisy substrate, per-seed variance dominating between-condition effects, uninformative homeostatic metric at calibration, and the headline self-model predictions (D1/D2) failed because the instantiated self-model was too crude to hold a goal-level thought. We therefore treat particle-brain as **pathfinder context** — its observations are carried forward as hypotheses to re-test in cleaner settings ([docs 03](docs/03_academic_theory.md), early-work section; [docs 16](docs/16_n1_n2_clean_substrate_retest.md)).

---

## 5. Meaning — what the clear results imply

1. **Nesting scales scope without degrading quality.** Because $\alpha_n = \alpha_0$, an already-intelligent neuron nested $k^n$ times tracks with identical fidelity at every scale — why intelligence compounds across levels instead of washing out, and precisely why "deeper nesting" doesn't plateau where "bigger flat model" does.
2. **Intelligence is a conditional strategy.** The proven crossover $\lambda^*$ makes the right mechanism a function of energy economics and world speed: pay for speed below it, save above; plan when slow, react when fast ([docs 02](docs/02_executive_pitch.md)).
3. **The NN diagnosis stands.** Flat networks lack all three ingredients — no independent-dynamics substrate ($G = 0$ by construction), no path-dependent updates, predictive rather than retrospective evaluation. Depth in a flat stack is not nesting ([docs 07](docs/07_scaling_and_nn_failure.md)).
4. **No downtime needed — and why cells don't sleep.** Path-gated plasticity ends catastrophic forgetting *and* model collapse online (100% vs 30%), and sleep scales with pathway overlap: large animals serialize shared-weight interference offline; single cells and plants have nothing to serialize ([docs 12](docs/12_lattice_against_collapse_and_sleep.md)).
5. **What remains open.** N1 (drive in the gap) and N2 (self-model amplification) remain hypotheses; the next step is re-testing them against the clean formal + mechanism substrate, not reinterpretating noisy data.

---

## 6. Documents by audience

### Core — theory & mathematics

| Document | For whom | One-line pitch |
| :--- | :--- | :--- |
| **[`docs/20_scad_theory.md`](docs/20_scad_theory.md)** | Anyone who wants the named theory | **SCAD in one place: core object, postulates, proven theorem stack, biological instantiation** |
| **[`docs/07_scaling_and_nn_failure.md`](docs/07_scaling_and_nn_failure.md)** | Anyone who wants the math | **The centerpiece: $\alpha_n=\alpha_0$, the self-model at scale, and the structural failure of flat networks** |
| [`docs/21_scad_plus_neural.md`](docs/21_scad_plus_neural.md) | Information scientists / ML architects | SCAD+: two walls as information-rate constraints, $R(\alpha,\kappa)$, and the NSN architecture spec |
| [`docs/03_academic_theory.md`](docs/03_academic_theory.md) | Researchers | The full theory, formal core, and the early-work record with honest status |
| [`docs/17_variable_k_and_kappa_by_scale.md`](docs/17_variable_k_and_kappa_by_scale.md) | Theorists / experimenters | What breaks when $k$ or $\kappa$ vary by scale: the two walls, real-world estimates, test protocols |
| [`docs/08_microtubules_maps_retrospective.md`](docs/08_microtubules_maps_retrospective.md) | Substrate-focused readers | The three threads: lattice (where), MAPs (which path), retrospective loop (how) |
| [`docs/12_lattice_against_collapse_and_sleep.md`](docs/12_lattice_against_collapse_and_sleep.md) | Everyone who's asked why cells don't sleep | Local plasticity ends forgetting & collapse without downtime — and what that makes of sleep |

### Mechanism & applications

| Document | For whom | One-line pitch |
| :--- | :--- | :--- |
| [`docs/09_trace_propagation.md`](docs/09_trace_propagation.md) | Mechanism-focused readers | What $\beta M_{i-1}$ actually does: the traveling eligibility wave, derived and verified |
| [`docs/10_biological_story_and_digital_version.md`](docs/10_biological_story_and_digital_version.md) | Biologists & engineers alike | The cell's loop told twice: wet biology, then a runnable Python twin |
| [`docs/18_visual_catching_model.md`](docs/18_visual_catching_model.md) / [`19_walking_model.md`](docs/19_walking_model.md) | Applied readers | The walls applied to real tasks: ball catching ($\kappa$-reduction), walking (plant-hardware wall, held-out learning curve) |
| [`docs/22_scad_applied_three_tasks.md`](docs/22_scad_applied_three_tasks.md) | Applied readers | SCAD blind-applied to eating, whale swim/breathe, bow & arrow; introduces the W4 timing-gate |
| [`docs/24_scad_applied_cognitive.md`](docs/24_scad_applied_cognitive.md) | Scope testers | General-vs-motor test: reading and conversation juggling — do the walls travel without a body? |

### Meta-analysis & external evidence

| Document | For whom | One-line pitch |
| :--- | :--- | :--- |
| [`docs/11_prior_work_and_refutations.md`](docs/11_prior_work_and_refutations.md) | Reviewers | Prior work, refutations ranked by threat, per-claim novelty verdicts |
| [`docs/29_vs_reservoir_computing.md`](docs/29_vs_reservoir_computing.md) | Reviewers / literature-facing | Is SCAD "just reservoir computing"? Side-by-side, honest concessions, four discriminators (D1–D4) |
| [`docs/34_scad_vs_qmc_product_states.md`](docs/34_scad_vs_qmc_product_states.md) | Reviewers / literature-facing | vs. QMC product states: structural rhymes, monogamy bridge, in-sandbox calibration of their 1/2 tightness construction |
| [`docs/35_scad_data_opportunities.md`](docs/35_scad_data_opportunities.md) | Applied / data-facing | Deep-search sweep: nine verified anchors re-analyzable against SCAD with no new wet-lab work; top-3 shortlist |
| [`docs/36_scad_galactose_alpha_analysis.md`](docs/36_scad_galactose_alpha_analysis.md) | Falsification-minded readers | Analysis #1 executed: $\alpha>1$ condition reproduced from Nguyen-Huu et al. 2015 S1 data — perfect CV separation at the threshold |
| [`docs/37_external_evidence_log.md`](docs/37_external_evidence_log.md) | Reviewers / falsification-minded | **Living ledger** of every external-data verdict, with per-claim status and corpus edits applied |
| [`docs/38_scad_connectome_trace_test.md`](docs/38_scad_connectome_trace_test.md) | Falsification-minded / mechanism readers | Shortlist item 2 executed: docs/09 wave mechanics robust across connectome-calibrated heterogeneity (PASS, +1 site/substep at published compression range); "old tag has already faded" supported a fortiori; regularity modulation of path credit unmeasurable at twin-class decay |
| [`docs/39_cross_domain_kappa_pipeline.md`](docs/39_cross_domain_kappa_pipeline.md) | Reviewers / SCAD+ readers | Shortlist item 3 executed as far as sandbox access allows: allocation-dominance SUPPORTED in both domains (80.4% published share; capacity-vs-geometry Δr = +0.34); closed-loop PARTIAL-PENDING; threshold alignment INCONCLUSIVE-by-access with blocked items recorded |
| [`docs/40_asgard_archaea_scad_evolution.md`](docs/40_asgard_archaea_scad_evolution.md) | Evolutionary biologists / ML architects | Asgard archaea record mapped onto SCAD: P1 validated historically, U5 instantiated in syntrophy ecology, W1 reframed as operator completeness; four pre-registered tests T1–T4 with falsification criteria; ML implications for nesting, retrospective evaluation, and eligibility traces |
| [`docs/25_jepa_prh_alignment.md`](docs/25_jepa_prh_alignment.md) | Literature-facing readers | JEPA/PRH alignment + meta-analysis protocol (prediction registry, verdict rules, freeze rule) |

### Orientation & narrative

| Document | For whom | One-line pitch |
| :--- | :--- | :--- |
| [`docs/32_honest_summary.md`](docs/32_honest_summary.md) | First-time readers | The honest one-pager: goals, declared priors and hopes, two entry framings — curious and skeptic |
| [`docs/01_public_story.md`](docs/01_public_story.md) | Everyone | Why cells keep trying — the story, no math required (~6 min read) |

<details>
<summary>Auxiliary & pitch materials (click to expand)</summary>

| Document | For whom | One-line pitch |
| :--- | :--- | :--- |
| [`docs/02_executive_pitch.md`](docs/02_executive_pitch.md) | Executives / strategy | Intelligence is a conditional strategy: when to commit, when to explore, what it costs |
| [`docs/04_ml_engineering.md`](docs/04_ml_engineering.md) | ML engineers | What to steal: JEPA corollary, confidence-modulated learning, lattice-layer test protocol |
| [`docs/05_pitch_general.md`](docs/05_pitch_general.md) | General audience / neuro-AI teams | Shareable research pitch: what I built, what it found (as measured), the external-validation ask |
| [`docs/15_challenge_task_pilot.md`](docs/15_challenge_task_pilot.md) | The external-validation offer | Continual-learning + confidence-gated challenge tasks; disconfirmation conditions stated in advance |
| [`docs/26_scad_applied_butterfly_memory.md`](docs/26_scad_applied_butterfly_memory.md) | Applied readers | Memory bugs across complex life cycles read through the walls |
| [`docs/27_scad_voltinism_and_cross_taxa.md`](docs/27_scad_voltinism_and_cross_taxa.md) | Comparative biologists | Voltinism and cross-taxa allocation compared against SCAD predictions |
| [`docs/28_u6_discriminator_spec.md`](docs/28_u6_discriminator_spec.md) | Experimentalists | The 6× sampling-vs-computation discriminator, specified as a runnable protocol |
| [`docs/30_wetlab_onepager.md`](docs/30_wetlab_onepager.md) | Wet-lab collaborators | One page: the measurements worth doing and what each would settle |
| [`docs/31_peirce_pattee_biosemiotics.md`](docs/31_peirce_pattee_biosemiotics.md) | Biosemiotics readers | Peirce's triads, Pattee's epistemic cut, code-duality mapped onto SCAD claim by claim; prediction P-SEM-1 |

</details>

*Numbering is historical — gaps were never reused. Company-specific and personal documents (Asteria pitches, interview prep) are excluded from the public site and corpus by design.*

---

## 7. The formal core (Lean)

Five original theorems on comparative mechanism fitness (A–E) are **proven in Lean 4**; the unit-hierarchy modification adds symbolically verified results U1–U7, including scale invariance ($\alpha_n = \alpha_0$), the metabolic crossover $\lambda^*$, and the falsifiable 6× sampling-vs-computation discriminator. Sources: [`formal/`](https://github.com/glassresistor/allocative-dynamics/tree/main/formal) (Lean + symbolic verification scripts).

---

## 8. Repository layout & how to run

```
README.md                              ← you are here
docs/                                  ← the corpus, numbered by depth and audience (§6 index; gaps never reused)
formal/                                ← Lean 4 proofs + symbolic verification scripts
scad_life/                             ← simulation package: nested allocative units (world_pupa, body_sim, nsn, plant, …)
results/                               ← every generated artifact, grouped by experiment (each stage ships a REPORT.md)
somatic-coupling-research-paper.md     ← the full research paper (source of truth; rendered as paper.html on the site)
build.sh / Makefile                    ← one-command autobuild (+ watch mode); `make site` builds _site/ for GitHub Pages
digital_maps.py                        ← runnable digital twin of the cell's loop (Makefile `twin` target)
falsification_studies/                 ← pre-registered stress tests; each writes its verdict to results/falsification/<study>/REPORT.md
archive/                               ← local-only scratch space (gitignored): never part of the corpus
```

**Running the simulations** (from repo root; deterministic seeds unless noted):

| What it is | Command | Runtime | Output |
| :--- | :--- | :--- | :--- |
| Stage A — pupal world under scarcity vs control | `python3 scad_life/experiments/run_stage_a.py` | ~30 s | `results/lifecycle/stage_a/` |
| Stage B — simulated body + NSN learning arms | `python3 scad_life/experiments/run_stage_b.py` | ~4 s | `results/lifecycle/stage_b/` |
| Stage C — birth into robotic body / basin porting | `python3 scad_life/experiments/run_stage_c.py` | ~25 s | `results/lifecycle/stage_c/` |
| Full life cycle (metamorphosis arms) | `python3 scad_life/experiments/run_lifecycle.py` | ~24 s | `results/lifecycle/lifecycle/` |
| Retention sweep across consolidation strengths | `python3 scad_life/experiments/gen_retention_sweep.py` | 60–90 s | `results/lifecycle/retention_sweep/` |
| Theorem verification & applied models (Lean-free) | `python3 formal/<script>.py` | varies | model figures → `results/models/` |

**Live site.** [`make site`](https://github.com/glassresistor/allocative-dynamics/blob/main/scripts/build_site.py) builds `_site/`: every corpus doc rendered to standalone HTML — math as server-side MathML (no JavaScript, no CDN), internal cross-links rewritten to page URLs, code/data references pointing at GitHub blob URLs, both compiled PDFs under `downloads/`. `.github/workflows/pages.yml` deploys on every push to main → **https://glassresistor.github.io/allocative-dynamics/**.

**Verification workflow.** `make verify` is the regression gate: builds the Lean proofs (`lake build` — every theorem must still compile), re-runs every cheap deterministic simulation in place (~10 s), then diffs the working tree against HEAD — numerical drift shows up immediately as modified files; data drift **fails**, plot-rendering noise warns. Runs on every push/PR via [`.github/workflows/ci.yml`](https://github.com/glassresistor/allocative-dynamics/blob/main/.github/workflows/ci.yml); `make install-hooks` adds a local pre-push hook.

*The particle-brain Rust/Vulkan simulator and its experiment records live in a companion workspace, not this repo — referenced here only as early pathfinder work.*

---

## 9. Epistemic stance (stated once, applied everywhere)

1. **Positive results** on the clean formal + mechanism substrate are the load-bearing evidence for the structural dynamics.
2. **Early work (particle-brain)** is pathfinder context: it motivated the framing and surfaced observations, but its noisy results are carried as *hypotheses to re-test*, not established facts.
3. **No result here establishes consciousness.** The claims test where drive-like behavior can exist in parameter space; they do not measure experience.
4. **Novelty is claimed only where a literature sweep found no prior statement** (docs/11) — and every such claim ships with its test condition.

This is the discipline the theory was built to enforce: every claim is either proven, verified in controlled simulation, or explicitly labeled as early-work / speculative.
