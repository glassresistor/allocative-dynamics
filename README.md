# Allocative Dynamics (SCAD): A Structural Theory of Cellular Intelligence

**What is this?** A formal theory of how goal-directed behavior (*drive*) and self-modeling arise in embodied systems — built from a **Lean-verified algebraic core** (under stated empirical premises), instantiated as a hypothesized mechanism (microtubule lattice with MAP eligibility traces) whose ODE properties are confirmed in simulation, and yielding a structural diagnosis of why flat neural networks lack shared-timescale nesting. It also proposes an architecture class (NSN) that would not fail to scale for this reason.

> **Notation & status ownership.** One canonical symbol table, identifier-family pointers, and the retired argmax formulation live in [docs/42 — Notation & Status](docs/42_notation_and_status.md). Claim statuses are owned by a single ledger: [docs/37 — External Evidence Log](docs/37_external_evidence_log.md); no document redefines another's status.

**Two names, two sides.** The biological theory is **SCAD — Scaled Cellular Allocative Dynamics**: one goal-seeking allocation manifold, nested from cell to organism, with quality preserved across scales (synthesis: [docs 20](docs/20_scad_theory.md)). Its information-science extension is **SCAD+ — the Neural Extension**, architecture class **Nested Self-Modeling Networks (NSN)**: the same scaling walls recast as constraints on an achievable *information rate* $R(\alpha,\kappa)$, plus the architecture that would not fail to scale (synthesis: [docs 21](docs/21_scad_plus_neural.md)).

---

## The long view — bodies rotate, cells remember

*(The whole story in one arc. Full version with honest status lines and citations: [docs/43](docs/43_life_cycle_narrative.md).)*

**Before there was anyone to have a model.** Life began not with more machinery but with a conjunction: noise-driven candidate generation (Sample) plus retrospective scoring against an environment that persists regardless of any single candidate (Eval). Without both, the loop budget $\alpha$ isn't small — it's undefined; there is no loop to budget. And the first allocator was already a self: a cell had to score its own actions against outcomes *it* could not fully determine, which means representing something like "this is me acting on this body." Theorem I says that self-referential scoring converges to a stable fixed point — so persistence of self is older than neurons. It was done at cellular scale by one complete unit (P1), and the Asgard archaea record confirms the order: cellular complexity accumulated ~2 billion years before any larger body existed, and nesting never created intelligence — it composed units that already had it.

**Experientially, from inside one organism's day.** You act; your body does something slightly different (the gap $G>0$, floored by logic because you are part of what you control). You don't predict whether it worked — you look back and score yourself against it. The update lands only on the route you actually took, gated by a decaying eligibility trace. Three things follow as structure, not philosophy: **the self is the fixed point** (a nonempty basin — you fail and still keep trying); **drive lives in the unclosable gap** between intention and execution; and **the world model is inherited from timescales** — practice doesn't add speed, it lowers $\kappa$, so skill is conditioning inside a budget. Self- and world-models bootstrap together from the bottom: score yourself against an unmodelable body → stable self; nest at slower timescales → richer worlds.

**Then life adds its twist.** Bodies die, dissolve, and rotate — and memory still has somewhere to go. A butterfly's caterpillar liquefies into soup inside a sealed case; wings emerge behaving as if they remember. Motor memories die (the executing plant is digested); odor associations survive — not because traces are immortal, but through **substrate continuity plus circuit availability**: consolidation onto tissue that does not dissolve, whose adult circuits exist by training time ([docs/26](docs/26_scad_applied_butterfly_memory.md), [docs/27](docs/27_scad_voltinism_and_cross_taxa.md)). Across the tree of life — migration, diapause, inheritance — complex organisms routinely outlive the bodies that learned, and evolution repeatedly made memory a property of cellular substrate rather than any one body's runtime state. The loop was already cell-based before bodies were: **life cycles are standing experiments in rotating bodies around cell-borne memory**, which motivates treating learning as something that rotates through bodies rather than accumulating in one. Study 5 (`falsification_studies/study5_rotating_bodies.py`) then falsified the framing's strongest form — path-gated protection "by construction" and decay-matched substrate alone both fail across rotations; what survives is a weakened claim: disjoint-route memory plus active re-consolidation at each body transition, with availability-gated retrieval (the one commitment that passed). See [docs/43 §5](docs/43_life_cycle_narrative.md) for the verdict table.

**Why it matters.** The alternative story — intelligence switching on at brain scale with enough parameters — is historically backwards and architecturally condemned by its own failures. Cells were complete allocators two billion years before nesting; self-models are fixed points of retrospective scoring against unmodelable bodies; drive is the pressure of an unclosable gap; skill is conditioning inside a budget; and memory outlives every body that learned. The interesting unit of learning may never have been the individual at all — it was always the cell: small enough to rotate through bodies, complete enough to keep trying after each one fails.

---

## The theory in five minutes

*(No math required. This is the whole argument in plain language; every claim links to where it is proven, tested, or falsified. Status glyphs: ✅ proven/verified · 🧭 explored, not confirmed cleanly · ❌ falsified as claimed · 🆕 clean math, untested — all verdicts live in one ledger, [docs/37](docs/37_external_evidence_log.md).)*

**The unit.** A cell isn't a machine being controlled from above — it's a small goal-seeking loop that keeps trying: integrate signals across its body → sample one candidate response out of noise → evaluate *retrospectively* against what the world actually did, not against a prediction. Memory is cheap and local: recently-used pathways carry decaying marks (eligibility traces), so learning lands where it just mattered and fades where it didn't ([docs/20](docs/20_scad_theory.md)). That loop has three ingredients flat neural networks lack — an independent substrate that pushes back, path-dependent memory, and outcome-based rather than target-based scoring. The diagnosis is structurally clean but empirically untested as a whole (N5 🆕; [docs/07](docs/07_scaling_and_nn_failure.md)).

**Why nesting could work — and exactly what's proven.** A neuron (~10 µm) already runs that loop complete on its own (P1: an established prior from dendritic computation, not a theorem here). Organs are the same unit nested inside itself. If each level's environment changes on precisely the timescale ratio $k$ that scales its own loop time, those factors cancel and the tracking budget α = τ_env/τ_loop is *identical at every level* — so quality composes across scales instead of washing out. That cancellation (α_n = α_0) is Lean-verified algebra **given** the timescale premise P3; whether biology satisfies P3 is an open empirical measurement, not something the proof settles ([docs/17](docs/17_variable_k_and_kappa_by_scale.md)).

**The negative results matter too.** Scale-invariance is necessary but *not sufficient* for quality at depth. Docs 17 proves and simulates two walls the uniform analysis hides: if the timescale ratios drift even slightly per level, α decays to a **finite critical depth** where the loop stops running; and if convergence conditioning κ grows past a threshold with depth, adaptation time blows up before any wall does. Both are quantified, not hand-waved — they say what would have to be true for nesting to work, and they're falsifiable.

**Why flat AI doesn't scale (per this theory).** A transformer's layers are depth without nesting: no shared-timescale structure to cancel, no independent dynamics pushing back, no path memory, learning scored against targets rather than consequences. "Deeper" in a flat stack is not the same axis as "bigger nest" ([docs/07](docs/07_scaling_and_nn_failure.md)).

**The demo worth your time — with its limits stated.** `digital_maps.py` (runs in under a second, deterministic) shows one mechanism: after learning task A on one path then task B on another, **path-gated local updates retain A at 100% vs 30% for global updates** — the only difference is whether the update fires where the trace fired. Read it as a demonstration that locality alone blocks interference *when routes are separable*, not as forgetting solved: tasks here occupy disjoint paths by construction, and Study 5 falsified the stronger claim (path-gated protection "by construction") across body rotations — what survives is route separation plus active re-consolidation at each transition ([docs/43 §5](docs/43_life_cycle_narrative.md)).

**Honest caveats, up front.** Scale-invariance assumes P3 (above); the α > 1 loop condition it rests on has one external data point in its favor — clean separation at the α = 1 threshold in a galactose-depletion dataset ([ledger Entry 1](docs/37_external_evidence_log.md)) — but remains an empirical premise. Drive-in-the-gap (N1 🧭) and self-model amplification (N2 🧭) passed all six pre-registered signatures in a clean-substrate re-test at model scale ([docs/16](docs/16_n1_n2_clean_substrate_retest.md)) — but that is threshold-location, not biological confirmation. Most pre-registered tests have not been executed yet (Next steps below). Nothing here establishes consciousness (§9).

---

## The math in one block

Everything above reduces to four local statements. They are given here exactly as the corpus states them — each with its honest status tag, because two of the four carry premises that measurement has not yet settled. Every symbol below is defined plainly in [docs/42 — Notation & Status](docs/42_notation_and_status.md), where all three historical letter collisions are resolved ($M_i$ keeps trace mass alone; self-state is $z$; damping is $\xi$; trace fade rate is $\nu$; metabolic cost weight keeps $\lambda$) and every equation here is walked through sentence by sentence.

**1 · The loop.** A unit runs one composite operator on a substrate of length $L$ at transport speed $v$:

$$\mathcal{U} = \text{Eval}\circ\text{Sample}_\eta\circ\text{Integrate}, \qquad \tau_{\text{loop}} = 2L/v + t_s, \qquad \alpha = \frac{\tau_{\text{env}}}{\tau_{\text{loop}}}$$

One candidate response is sampled from noise ($t_s$ its duration) and scored *retrospectively* against what actually happened on a body whose dynamics the controller cannot fully determine. The loop only runs when $\alpha > 1$ — at least one full cycle before the world changes meaningfully; that threshold has one external data point in its favor (ledger Entry 1) but remains empirical. *Status: structural definition; timing verified in simulation; biological substrate hypothesized ([docs/08](docs/08_microtubules_maps_retrospective.md), [docs/20](docs/20_scad_theory.md)).*

**2 · The trace.** Recently-used pathways carry a decaying, forward-propagating tag:

$$M_i \leftarrow \beta M_{i-1} - \nu M_i, \qquad 0 < \beta,\,\nu < 1$$

This is the memory that gates learning: updates fire where the trace fired and nowhere else. *Status: verified numerically — traveling wave, locality, mass decay ([docs/09](docs/09_trace_propagation.md)); mechanism-level only; in-vivo implementation unproven.*

**3 · The score.** When the environment has independent dynamics that cannot be fully modeled, scoring against outcomes carries strictly more information than scoring against predictions:

$$\Delta I = \tfrac{1}{2}\ln\!\left(1 + \rho^2\,\text{SNR}\right) > 0$$

*Status: mathematically clean. Honest label: standard Gaussian-channel mutual information applied as a design principle — not a novel theorem ([docs/41](docs/41_misc_complaints.md), Part D).*

**4 · The nesting identity.** Nest the same unit $n$ deep; if each level's environment changes on timescales scaled by exactly the factor that scales its loop time ($m_i = \tau_{\text{env},i}/\tau_{\text{loop},i} \approx 1$, postulate P3), then:

$$\tau_n = k^n\,\tau_0, \quad \tau_{\text{env},n} = k^n\,\tau_{\text{env},0} \;\Longrightarrow\; \alpha_n = \frac{k^n\,\tau_{\text{env},0}}{k^n\,\tau_0} = \alpha_0$$

The $k^n$ cancels: every level tracks with identical fidelity, and a single unit is already the full theory. *Status: proven algebra given P3 (Lean 4); **P3 itself is an open empirical premise** — measuring $m_i$ across adjacent levels is the designated test ([docs/17](docs/17_variable_k_and_kappa_by_scale.md)).*

**What follows from the four.** Drive becomes locatable where the body's dynamics outrun the controller (the irreducible gap); interference between memories is bounded by tag overlap; consolidation cost scales with shared-weight structure; and flat depth fails because there is nothing for $k^n$ to cancel — "deeper" in a stack of point units is not nesting. The corollaries are catalogued under Meaning (§5); the derivations live in [docs/07](docs/07_scaling_and_nn_failure.md).

**Where a skeptic should push first.** Two effective constants ($\beta, \nu$) and one premise (P3) carry most of the weight. Neither constant has been measured independently of simulation, and P3 is untested in biology. Those are designated measurements — not rhetorical defenses.

---

## How to read this corpus

| You are… | Read in this order |
| :--- | :--- |
| **A skeptic (10 min)** | "The theory in five minutes" (above) → Part B of [docs/41](docs/41_misc_complaints.md) (*"isn't this just reservoir computing?"*) → the ledger ([docs/37](docs/37_external_evidence_log.md)) for what is proven vs assumed |
| **A builder / implementer** | [docs/20](docs/20_scad_theory.md) (named theory) → [docs/09](docs/09_trace_propagation.md) + `digital_maps.py` (§8) → [docs/21](docs/21_scad_plus_neural.md) (NSN architecture spec) |
| **A researcher** | [docs/03](docs/03_academic_theory.md) (full record incl. early work) → [docs/07](docs/07_scaling_and_nn_failure.md) (math) → Part A of [docs/41](docs/41_misc_complaints.md) (novelty audit & refutations ranked by threat) → the index in §6 for everything else |

**Status discipline.** Every claim carries a glyph — ✅ proven / verified · 🧭 explored, not confirmed cleanly · ❌ falsified or not demonstrated as claimed · 🆕 mathematically clean, empirically untested (glyph definitions: [docs/42](docs/42_notation_and_status.md)) — and **every verdict lives in one ledger** ([docs/37](docs/37_external_evidence_log.md)). Reviewer-facing defensive material (prior-work sweeps, "isn't this just X?" comparisons) is consolidated in [docs/41 — Misc Complaints](docs/41_misc_complaints.md).

---

## At a glance — five questions

### 1. How are we doing this? Local models + curiosity-driven research

This work is built by **one researcher with AI assistants**, in weeks rather than career-labs — no lab, no team, no grant cycle ([honest provenance & declared priors](docs/32_honest_summary.md)). The method:

- **Local, controlled models over big noisy ones.** Claims are established where they can be verified cleanly: Lean 4 proofs (`formal/`), small deterministic simulations (the `digital_maps.py` twin; stage A/B/C lifecycle runs in `scad_life/`), and symbolic checks — all reproducible byte-for-byte by a regression gate (`make verify`).
- **Curiosity-driven literature engagement.** Every cited tradition is treated as a probe, not an authority: references are read for *one specific structural rhyme* with a claim, mapped to a measurable quantity or cut ([docs/41](docs/41_misc_complaints.md) Parts A & D; [docs 31](docs/31_peirce_pattee_biosemiotics.md)). Novelty is claimed only where a sweep found no prior statement — and each such claim ships with its test condition.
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
- **The mechanism works (at mechanism level)** — traveling eligibility traces verified numerically; on disjoint routes (zero overlap by construction), path-gated local updates retain task A at **100% vs 30%** for global updates. That demonstrates locality blocks interference *when routes are separable* — not forgetting solved: Study 5 measured collapse to ≈0 at intermediate route overlap ([docs/43 §5](docs/43_life_cycle_narrative.md)).
- **No diffusion wall** — linear-vs-quadratic scaling buys ~$10^4$ in viable unit size; the predicted limit matches observed single-cell sizes.

**Honest context:** an early large particle-brain simulation was a *pathfinder* — it motivated the framing and produced two inversions of expectation (drive concentrates where negotiation *succeeds*, $r=-0.793$; bodies with no independent dynamics are "metabolically alive, generatively dead") but is carried as hypotheses to re-test, not results (§4 below).

**Meta-analysis against the literature:** SCAD is distinguished from reservoir computing on four discriminating claims ([docs 41, Part B](docs/41_misc_complaints.md)); structurally rhymes with — and honestly does *not* transfer to — QMC product states, with their tightness construction calibrated in-sandbox ([docs 41, Part C](docs/41_misc_complaints.md)); its $\alpha>1$ functional-loop condition was **reproduced from an external dataset** (perfect CV separation at the threshold; [docs 36](docs/36_scad_galactose_alpha_analysis.md)). Every verdict lives in one ledger: [docs 37](docs/37_external_evidence_log.md).

**New headline finding — Asgard archaea validate P1 historically:** The closest prokaryotic relatives of eukaryotes show that cellular complexity (cytoskeleton, membrane trafficking, ubiquitin tagging) accumulated at single-cell scale *before* any larger body or organelle existed — exactly what SCAD's core premise requires. Dated gene duplications and dominant-contribution phylogenomics (Nature 2025/2026) confirm this as historical fact, not logical consistency. Retrospective evaluation on unmodelable syntrophic partners yields a **4× information advantage** over predictive modeling ($\Delta I \approx 0.84$ vs $0.20$ nats), instantiating U5 in ecology rather than neurobiology. Reach extension via protrusions costs only ~3% of the W1 budget margin because transport is linear-in-L, not quadratic — the same tradeoff neurons exploit via dendrites. Four pre-registered tests (T1–T4) are specified with falsification criteria; none executed yet ([docs 40](docs/40_asgard_archaea_scad_evolution.md)).

### 5. Next steps

1. **The designated measurement:** does real biology nest on self-similar timescales? Measure $m_i=\tau_{\text{env},i}/\tau_{\text{loop},i}\approx 1$ and bounded per-level $\kappa$ across adjacent hierarchy levels ([docs 17](docs/17_variable_k_and_kappa_by_scale.md)). **Progress this session:** particle-brain instrumentation completed (lineage wiring, neighbor-based τ_env, JSONL dumps) and run as an emergence probe — 8 seeds × 3098 lineage pairs. Structural finding: clone-based nesting yields r_i ≈ 1.09 (no per-level loop-time slowdown), because clones inherit substrate scale — P3's kⁿ needs a physical size–timescale coupling, not nesting alone. m_i median ~3 sits outside the ~2× tolerance but within known instrumentation bias; verdict INCONCLUSIVE-TOWARD-NOT-EMERGENT ([report](results/p3_emergence_probe/REPORT.md)).
2. **Pre-registered discriminators — status.** Two experiments, two very different situations:
   - **Sleep-overlap corollaries (N6b): done at model scale, in simulation.** We built a toy lattice with several learning tasks that either share memory routes or don't, then asked: how much "offline consolidation" (our stand-in for sleep) does each rule need to recover what it learned? Local gating recovered every task within ~40 steps regardless of route overlap; rules on fully shared substrate never recovered at all. That matches the theory's prediction — memories that share routes create interference, and only interference creates a need for downtime — but because half the comparison couldn't be measured, the pre-registered verdict is formally *inconclusive*, not confirmed ([Study 6](results/falsification/study6_sleep_overlap/REPORT.md)).
   - **Sampling-vs-computation discriminator (U6): blocked on wet-lab work.** The question: when a cell generates one candidate response out of noise, does it behave like quantum sampling or like ordinary computation? Two models make different predictions at two chosen temperatures — sampling predicts roughly 6× residual advantage, computation predicts exactly 1×. We can and did reproduce those *predictions* on paper ([docs/28](docs/28_u6_discriminator_spec.md)), but the experiment itself needs a real cell: measure how fast an actual biological system adapts at two temperatures in the lab. No simulation can substitute — that's why this item is wet-lab, not "next steps we can run ourselves." **Sensitivity analysis executed** (`u6_discriminator/u6_sensitivity.py` → `SENSITIVITY_NOTES.md`, permitted escalation path): the published γ₂ sits just outside the robust support window [1.08×10¹¹, 4.41×10¹¹] s⁻¹ — at t_sample = 2 ps the verdict drops to INDETERMINATE. Recommendation: pin/measure t_sample before choosing γ₂, or move γ₂ to ≈4×10¹¹ for robustness.
   - **P3 cross-scale probe (Study 7):** first anchor-table attempt from published timescales spanning yeast cell → insect individual → colony ([results](results/falsification/study7_p3_cross_scale/REPORT.md)). Verdict: INCONCLUSIVE-TOLERANCE-MAP — one pair shows a 4.5× mismatch on mixed-provenance anchors; the designated P3 measurement now has a quantitative spec (ratios must resolve better than ~2×).
   - **NSN vs flat depth (Studies 8 & 8b):** first two instantiations of docs/21 Prediction 1 ([Study 8](results/falsification/study8_nsn_vs_flat/REPORT.md), [Study 8b](results/falsification/study8b_nsn_recalibrated/REPORT.md)). Study 8 falsified per its frozen rule; Study 8b's validity gate then fired INVALID-INSTRUMENTATION — neither architecture lifted above the zero-prediction baseline on this task class. Recorded as a stop condition for THAT design, not a re-tune target.
   - **Multi-rate nesting testbed (Study 8c):** the stop condition's prerequisite, executed ([results](results/falsification/study8c_multirate_nesting/REPORT.md)). With per-level OU environments whose timescales double with depth, budget-MATCHED controllers hold cross-level fidelity at ratio 1.76 while MISMATCHED degrades to 2.34 — V-MR1 SUPPORTED (small effect sizes; lag-regression stand-in for NSN blocks). The shared-weight arm failed its own gate everywhere: one weight vector cannot serve four timescales, consistent with the Study 1/4 interference findings. Prediction 1's mechanism claim now has a positive model-scale data point where nesting had measurable content.
   - **N6 repair (Study 9):** boundary between protection and interference EXISTS at slow trace propagation (β ≤ 0.85; 10/24 configs), confirming Study 4b's mechanistic prediction — but with an explicit learn/protect tradeoff: protected-region retention ≈1.0 coexists with heavy underfitting of new tasks ([results](results/falsification/study9_n6_repair/REPORT.md)).
3. **N1/N2 re-test is done at model scale** ([docs 16](docs/16_n1_n2_clean_substrate_retest.md)): all six pre-registered signatures pass on the clean substrate; status "threshold located in a minimal model." Next: push past the minimal lattice agent — goal-level self-models complex enough to carry intention-alignment reports, and biological-scale evidence.
4. **Execute the data-opportunity shortlist:** top-3 external datasets re-analyzable against SCAD predictions with zero new wet-lab work ([docs 35](docs/35_scad_data_opportunities.md)); verdicts feed [docs 37](docs/37_external_evidence_log.md). **Progress this session:** Study 10 executed the §2.3 proposal-2 probe on the galactose-only single-cell distribution (n=1341) — UNIMODAL under two independent methods, weakening the strong form of the critical-bimodality prediction without refuting it ([ledger Entry 6](docs/37_external_evidence_log.md)); Study 11 executed the §2.3 proposal-1 model-side half on Meghrazi & Otto's proteome-allocation bridging framework (Zenodo code deposit; independent reconstruction validated to 6 decimals) — headline cost-crossover prediction reproduced independently, supply-freeze semantics demonstrated ([ledger Entry 7](docs/37_external_evidence_log.md)); r3bench_local analyzer path validated end-to-end on synthetic trajectories (plumbing check only, explicitly no evidence). Remaining shortlist items need data access this sandbox lacks.
5. **Execute Asgard tests T1–T4** (dependency chain): W2-retention scoring of pangenome → syntrophy-first comparative genomics → measured tubulin dynamics as α-calibration → cross-domain κ-proxy transfer to ML ([docs 40](docs/40_asgard_archaea_scad_evolution.md) §3). Any clean falsification triggers corpus revision per docs/25 §3.2 discipline.

---

**How the rest of this page is organized — priors → hypotheses → clear results → meaning.** §1 lists the established prior work these ideas stand on. §2 states what is genuinely new, labeled with status. §3 presents the load-bearing results. §4 notes the early pathfinder work and its honest scorecard. §5 discusses implications. §6 indexes every document by reading path (not by number). §7–9: formal core, repo layout & how to run, epistemic stance.

---

## 1. Priors — the established ground these ideas stand on

We did not start from nothing. Every load-bearing idea extends something already known; full sweep with per-claim novelty verdicts and refutation ranking in [docs/41, Part A](docs/41_misc_complaints.md) (former docs/11).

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
| **N1** | Drive is *generated in the intention–execution gap* — pressure arising where the body has dynamics the controller cannot determine — not computed and emitted by a controller | Drive theory → mechanism (gap generation, not homeostatic deficit) | 🧭 **Explored in early work; threshold located at model scale** — causal puppet observation was suggestive, and the clean-substrate re-test passed all six pre-registered signatures ([docs 16](docs/16_n1_n2_clean_substrate_retest.md)); biological claim still open |
| **N2** | A *self-model* — representing the system as a persistent entity with needs that can fail — amplifies drive: silent error correction becomes attributed persistence | Attention schema theory / Solms 2021 → falsifiable amplification mechanism | 🧭 **Threshold located at model scale** — early implementation too crude (❌ as originally claimed); per the pre-registered rule, the clean-substrate re-test moved it from "falsified here" to "threshold located in a minimal model" ([docs 16](docs/16_n1_n2_clean_substrate_retest.md), [docs 04](docs/04_ml_engineering.md)); biological claim still open |
| **N3** | *MAPs on the microtubule lattice are a path-propagating eligibility trace*: $M_i \leftarrow \beta M_{i-1} - \nu M_i$ — local, propagating, decaying memory that gates learning | Synaptic eligibility traces → cytoskeletal substrate + propagation term (no prior statement found) | ✅ **Verified** in controlled simulation (`digital_maps.py`) |
| **N4** | *Nesting scale invariance*: $\alpha_n = \alpha_0$ for all levels — falls out of the $k^n$ cancellation between loop time and environment time; a single neuron is already the full unit, so nesting composes intelligence rather than creating it | Scale-invariance principle → dynamical derivation from nesting (no prior statement found) | ✅ **Proven** in Lean 4 (U3.1, ring-proven + sympy) |
| **N5** | *Retrospective evaluation* vs *predictive* scoring is the fundamental loop difference — and flat networks lack all three ingredients: independent-dynamics substrate, path memory, retrospective loop | Dopamine beyond-RPE literature → structural diagnosis of NN failure (no prior statement found) | 🆕 **Mathematically clean**; empirical substrate support from early work |
| **N6** | *Path-gated plasticity bounds interference by tag overlap:* no catastrophic forgetting on near-disjoint routes (protection is marginal at intermediate overlap — Study 5), self stays in its basin, consolidation is continuous tag decay. Corollary: **sleep scales with pathway overlap** | Catastrophic forgetting + EWC/replay; eligibility traces, replay & SHY hypothesis → unifying online-consolidation principle | ✅ **Verified at mechanism level** (100% vs 30% on disjoint routes — zero overlap by construction; Study 5 measured collapse to ≈0 at intermediate ρ, [docs/43 §5](docs/43_life_cycle_narrative.md)); 🆕 sleep corollary ([docs 12](docs/12_lattice_against_collapse_and_sleep.md)) |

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
- **Theorems I & III (proven):** the self-model as a unique stable fixed point of the self-map under local concavity ($\eta < (2-\xi)/\mu_{max}$), with basin volume $V \sim 2^d/|\det J_\Phi|$ — yielding the fitness-vs-robustness tension and an interior optimum $\eta^*$ (not maximum speed).

### 3.2 Verified in controlled simulation (`digital_maps.py`)

Small enough to verify cleanly, without large-system noise:

- **Traveling eligibility wave:** $M_i \leftarrow \beta M_{i-1} - \nu M_i$ advects the "just used" tag forward and fades it — peak travels site 3→12; mass decays 2.0→~0.
- **Locality:** only tagged sites update; untouched sites are exactly unchanged.
- **No-downtime consolidation (N6):** learning task B on a disjoint path leaves task A at **100% retention** vs **30%** for a global backprop-style update — the entire difference is the eligibility gate. Disjoint routes are zero-overlap by construction, so this verifies gating correctness, not biological forgetting prevention; Study 5 measured collapse to ≈0 at intermediate overlap ([docs/43 §5](docs/43_life_cycle_narrative.md)).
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
4. **No downtime needed — and why cells don't sleep.** Path-gated plasticity bounds interference when routes are separable (verified at mechanism level: 100% vs 30% on disjoint routes; marginal at intermediate overlap — Study 5, [docs/43 §5](docs/43_life_cycle_narrative.md)), and sleep scales with pathway overlap: large animals serialize shared-weight interference offline; single cells and plants have nothing to serialize ([docs 12](docs/12_lattice_against_collapse_and_sleep.md)).
5. **What remains open.** N1 (drive in the gap) and N2 (self-model amplification) are now "threshold located" at model scale ([docs 16](docs/16_n1_n2_clean_substrate_retest.md)) — but remain hypotheses biologically; the next step is pushing past the minimal lattice agent, not reinterpretating noisy early data.

---

## 6. Document index — reading paths

The corpus is numbered historically (gaps were never reused); read it in this order instead of by number. Claim statuses live only in the ledger ([docs/37](docs/37_external_evidence_log.md)); notation, identifier families, and retired formulations live in [docs/42](docs/42_notation_and_status.md).

### Start here

| Document | What it is |
| :--- | :--- |
| **This page** | The theory in five minutes (§ above), the scoreboard, and the index |
| [`docs/01_public_story.md`](docs/01_public_story.md) | Why cells keep trying — the story, no math required (~6 min read) |
| [`docs/32_honest_summary.md`](docs/32_honest_summary.md) | The honest one-pager: goals, declared priors and hopes, two entry framings — curious and skeptic |
| [`docs/43_life_cycle_narrative.md`](docs/43_life_cycle_narrative.md) | **The long view as a narrative**: how self- and world-models bootstrap from the cell up, and why complex life cycles point toward memory that rotates through bodies (additive; rotating-bodies framing labeled a design hypothesis) |
| [`docs/41_misc_complaints.md`](docs/41_misc_complaints.md) | **Defensive material in one place** (Parts A–D): prior work & refutations · vs. reservoir computing · vs. QMC product states · JEPA/PRH alignment protocol |
| [`docs/42_notation_and_status.md`](docs/42_notation_and_status.md) | Canonical symbol table, identifier-family pointers, status glyphs, retired formulations |

### Theory & mathematics

| Document | One-line pitch |
| :--- | :--- |
| **[`docs/20_scad_theory.md`](docs/20_scad_theory.md)** | **SCAD in one place: core object, postulates, proven theorem stack, biological instantiation** |
| **[`docs/07_scaling_and_nn_failure.md`](docs/07_scaling_and_nn_failure.md)** | **The centerpiece: $\alpha_n=\alpha_0$, the self-model at scale, and the structural failure of flat networks** |
| [`docs/21_scad_plus_neural.md`](docs/21_scad_plus_neural.md) | SCAD+: two walls as information-rate constraints, $R(\alpha,\kappa)$, and the NSN architecture spec |
| [`docs/03_academic_theory.md`](docs/03_academic_theory.md) | The full theory, formal core, and the early-work record with honest status |
| [`docs/17_variable_k_and_kappa_by_scale.md`](docs/17_variable_k_and_kappa_by_scale.md) | What breaks when $k$ or $\kappa$ vary by scale: the two walls, real-world estimates, test protocols |
| [`docs/08_microtubules_maps_retrospective.md`](docs/08_microtubules_maps_retrospective.md) | The three threads: lattice (where), MAPs (which path), retrospective loop (how) — *one candidate substrate; see its honest-uncertainty section* |
| [`docs/12_lattice_against_collapse_and_sleep.md`](docs/12_lattice_against_collapse_and_sleep.md) | Local plasticity ends forgetting & collapse without downtime — and what that makes of sleep |

### Mechanism & applications

| Document | One-line pitch |
| :--- | :--- |
| [`docs/09_trace_propagation.md`](docs/09_trace_propagation.md) | What $\beta M_{i-1}$ actually does: the traveling eligibility wave, derived and verified |
| [`docs/10_biological_story_and_digital_version.md`](docs/10_biological_story_and_digital_version.md) | The cell's loop told twice: wet biology, then a runnable Python twin |
| [`docs/18_visual_catching_model.md`](docs/18_visual_catching_model.md) / [`19_walking_model.md`](docs/19_walking_model.md) | The walls applied to real tasks: ball catching ($\kappa$-reduction), walking (plant-hardware wall, held-out learning curve) |
| [`docs/22_scad_applied_three_tasks.md`](docs/22_scad_applied_three_tasks.md) | SCAD blind-applied to eating, whale swim/breathe, bow & arrow; introduces the W4 timing-gate |
| [`docs/24_scad_applied_cognitive.md`](docs/24_scad_applied_cognitive.md) | General-vs-motor test: reading and conversation juggling — do the walls travel without a body? |
| [`docs/26_scad_applied_butterfly_memory.md`](docs/26_scad_applied_butterfly_memory.md) | Memory bugs across complex life cycles read through the walls |
| [`docs/27_scad_voltinism_and_cross_taxa.md`](docs/27_scad_voltinism_and_cross_taxa.md) | Voltinism and cross-taxa allocation compared against SCAD predictions |

### Evidence — external data & falsification

| Document | One-line pitch |
| :--- | :--- |
| [`docs/37_external_evidence_log.md`](docs/37_external_evidence_log.md) | **The living ledger** — every external-data verdict, per-claim status, corpus edits applied. The single source of truth for statuses |
| [`docs/35_scad_data_opportunities.md`](docs/35_scad_data_opportunities.md) | Deep-search sweep: nine verified anchors re-analyzable against SCAD with no new wet-lab work; top-3 shortlist |
| [`docs/36_scad_galactose_alpha_analysis.md`](docs/36_scad_galactose_alpha_analysis.md) | Analysis #1 executed: $\alpha>1$ condition reproduced from Nguyen-Huu et al. 2015 S1 data — perfect CV separation at the threshold |
| [`docs/38_scad_connectome_trace_test.md`](docs/38_scad_connectome_trace_test.md) | Shortlist item 2 executed: docs/09 wave mechanics robust across connectome-calibrated heterogeneity (PASS); regularity modulation unmeasurable at twin-class decay |
| [`docs/39_cross_domain_kappa_pipeline.md`](docs/39_cross_domain_kappa_pipeline.md) | Shortlist item 3 as far as sandbox access allows: allocation-dominance SUPPORTED in both domains; closed-loop PARTIAL-PENDING; threshold alignment INCONCLUSIVE-by-access |
| [`docs/40_asgard_archaea_scad_evolution.md`](docs/40_asgard_archaea_scad_evolution.md) | Asgard archaea record mapped onto SCAD: P1 validated historically, U5 instantiated in syntrophy ecology; four pre-registered tests T1–T4 with falsification criteria |
| [`docs/28_u6_discriminator_spec.md`](docs/28_u6_discriminator_spec.md) | The 6× sampling-vs-computation discriminator, specified as a runnable protocol |
| [`docs/30_wetlab_onepager.md`](docs/30_wetlab_onepager.md) | One page: the measurements worth doing and what each would settle |

<details>
<summary>Pitch & audience-specific materials (click to expand)</summary>

| Document | For whom | One-line pitch |
| :--- | :--- | :--- |
| [`docs/02_executive_pitch.md`](docs/02_executive_pitch.md) | Executives / strategy | Intelligence is a conditional strategy: when to commit, when to explore, what it costs |
| [`docs/04_ml_engineering.md`](docs/04_ml_engineering.md) | ML engineers | What to steal: JEPA corollary, confidence-modulated learning, lattice-layer test protocol |
| [`docs/05_pitch_general.md`](docs/05_pitch_general.md) | General audience / neuro-AI teams | Shareable research pitch: what I built, what it found (as measured), the external-validation ask |
| [`docs/15_challenge_task_pilot.md`](docs/15_challenge_task_pilot.md) | The external-validation offer | Continual-learning + confidence-gated challenge tasks; disconfirmation conditions stated in advance |
| [`docs/31_peirce_pattee_biosemiotics.md`](docs/31_peirce_pattee_biosemiotics.md) | Biosemiotics readers | Peirce's triads, Pattee's epistemic cut, code-duality mapped onto SCAD claim by claim; prediction P-SEM-1 |

</details>

*Numbering is historical — gaps were never reused. Former docs 11, 25, 29 and 34 were consolidated into [docs/41](docs/41_misc_complaints.md) (Parts A–D); originals are preserved in git history. Company-specific and personal documents now live in local `archive/personal_docs/` (gitignored), outside the corpus entirely.*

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
archive/                               ← local-only, gitignored: superseded_docs/, personal_docs/, screenshots/
                                          — never part of the corpus; history preserved in git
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

**Verification workflow.** `make verify` is the regression gate: checks that every internal markdown link in README/docs/paper resolves (`scripts/check_corpus.py`, also runnable standalone via `make check-links`), builds the Lean proofs (`lake build` — every theorem must still compile), re-runs every cheap deterministic simulation in place (~10 s), then diffs the working tree against HEAD — numerical drift shows up immediately as modified files; data drift **fails**, plot-rendering noise warns. Runs on every push/PR via [`.github/workflows/ci.yml`](https://github.com/glassresistor/allocative-dynamics/blob/main/.github/workflows/ci.yml); `make install-hooks` adds a local pre-push hook.

*The particle-brain Rust/Vulkan simulator and its experiment records live in a companion workspace, not this repo — referenced here only as early pathfinder work.*

---

## 9. Epistemic stance (stated once, applied everywhere)

1. **Positive results** on the clean formal + mechanism substrate are the load-bearing evidence for the structural dynamics.
2. **Early work (particle-brain)** is pathfinder context: it motivated the framing and surfaced observations, but its noisy results are carried as *hypotheses to re-test*, not established facts.
3. **No result here establishes consciousness.** The claims test where drive-like behavior can exist in parameter space; they do not measure experience.
4. **Novelty is claimed only where a literature sweep found no prior statement** ([docs/41, Part A](docs/41_misc_complaints.md)) — and every such claim ships with its test condition.

This is the discipline the theory was built to enforce: every claim is either proven, verified in controlled simulation, or explicitly labeled as early-work / speculative.
