# SCAD Data Opportunities — Existing Datasets & Experiments Re-Analyzable from the SCAD Perspective

*Deep-search sweep (Dec 2026) over recent machine learning, cellular biology, and insect/marine memory research for **existing data or experiments** that can be analyzed against SCAD predictions without new wet-lab work. Method: two-pass API sweep (EuropePMC field-restricted + arXiv), 28 queries total, ~350 hits triaged to the anchors below; artifacts in `scad_data_search/` (`digest.txt`, `digest2.txt`, `top_verified.json`). Every anchor's abstract was fetched and verified — nothing here is from memory alone.*

**Framing (doc-29 discipline):** these are *analysis opportunities*, not validations. The point of each entry is that someone else already measured the quantities SCAD says matter (α = τ_env/τ_loop regimes, trace decay/interference, allocation tradeoffs under budget), so re-analysis costs computation only. Per docs/32's epistemic stance: citations are curiosity-and-tooling, not endorsement; speculative sources are flagged as such.

---

## 1. Verified anchors (abstracts fetched this sweep)

| # | Source | What it measured | SCAD construct mapped | Data availability |
| :-- | :--- | :--- | :--- | :--- |
| A1 | **Energy-efficient information processing and eligibility-trace plasticity in the Drosophila optic lobe connectome** (Sci Rep 2026, doi:10.1038/s41598-026-52140-3) | Energy–information tradeoffs on a real circuit; cell-type symmetries compress wiring description length 9–16%; decoder mutual-information bounds in motion decoding | **N3 eligibility traces + F_complete energy budget** — the closest published analog of 𝓤 = Eval∘Sample∘Integrate with explicit cost accounting | FlyWire optic-lobe connectome, public |
| A2 | **Bridging energy and proteome allocation models allows prediction of the resource cost of traits across environments** (PLoS Biol 2026, doi:10.1371/journal.pbio.3003995) | Unifies energy-allocation vs protein-allocation frameworks; predicts trait costs across environments despite different units/currency | **The core SCAD object**: argmax F_complete(p) under multi-resource budget — their "different units" problem is exactly our benefit-minus-cost scoring problem | Model code + literature datasets |
| A3 | **Direct Observation of the Dynamics of Single-Cell Metabolic Activity during Microbial Diauxic Growth** (mBio 2020, doi:10.1128/mbio.01519-19) | Isotope-label/SIMS tracking of C/N uptake in *single cells* through a metabolic regime switch | **α at cellular scale**: τ_env (environmental shift rate) vs τ_loop (metabolic cycle); time-resolved allocation switching | Raw isotope dynamics, published |
| A4 | **Timing and Variability of Galactose Metabolic Gene Activation Depend on the Rate of Environmental Change** (PLoS Comput Biol 2015, doi:10.1371/journal.pcbi.1004399) | Glucose-depletion *rate* determines timing **and variability** of galactose-network activation; Gal1p paradoxically accumulates faster under some rates | **α-regime parameter measured directly**: response quality (timing/variability) as a function of τ_env/τ_loop — the single best existing probe of docs/20's α>1 functional-loop condition and its failure modes | Public yeast data |
| A5 | **R³-Bench: LLMs Struggle with Resource-Rational Reasoning under Shared Budgets** (arXiv 2608.16033) | Six-problem contests under a per-model shared budget; de-biased knapsack oracle; competence-realization gap decomposed four ways | **F_complete argmax at inference with opportunity costs**; benchmark = ready-made allocative-dynamics testbed for artificial agents (cf. SCAD+ NSN specs, docs/21) | Public benchmark |
| A6 | **Scaling Gain Estimator: Learning to Allocate Test-Time Compute Dynamically for VLA Models** (arXiv 2612.02941) | Learns "when to scale" sampling by predicting expected success improvement per action step; TTS at wrong steps *hurts* | **Eval stage of 𝓤**: retrospective grading of candidates against outcomes under a loop-time budget τ_loop vs task time | Code + VLA eval harness |
| A7 | **Rethinking Directional Constraints in Continual Learning through Spectral Capacity** (arXiv 2612.36720) | Orthogonal-isolation vs shared-transfer update constraints produce similar *update spectra*; spectrum-matched training without directional constraints matches performance | **N6 interference geometry**: capacity allocation across tasks as an allocative tradeoff; the update spectrum is a candidate empirical proxy for κ (conditioning of the evaluation landscape) | Public CL benchmarks |
| A8 | **Semi-automated detection of cleaning interactions using supervised machine learning** (Sci Rep 2026, doi:10.1038/s41598-026-56200-6) | DeepLabCut tracking + classification of cleaner-wrasse↔tang mutualistic interactions in controlled 3D lab settings | **Marine τ_env vs learning cycle**: client turnover rate = environmental change speed for the cleaner's decision loop; ML-ready behavioral pipeline | Video + DLC models, published |
| A9 | **ManyFishes: a big team science collaboration on fish comparative cognition** (Animal Cognition 2025, doi:10.1007/s10071-025-02031-3) | Infrastructure/collaboration paper for standardized cross-species fish cognitive data | **Marine theme anchor**: the emerging open-data substrate for marine cognition; pairs with GoFish (open-source aquatic behavioral automation, J Fish Biol 2025, doi:10.1111/jfb.15937) | Collaboration + tooling |

## 2. Theme-by-theme candidates and concrete analysis proposals

### 2.1 Insect memory & cognitive energetics → F_complete tradeoffs, N3/N6 traces

**Candidates.**
- *Energetic efficiency of foraging mediates bee niche partitioning* (Ecology 2021) — measured cost/benefit curves per flower type.
- Bumblebee energy metabolism under nectar starvation (Sci Total Environ 2024); honeybee brood-rearing energetics, "heater bees are cheap" (J Insect Physiol 2024); adjacent-colony foraging partitioning (Ecol Evol 2025).
- Drosophila reversal learning: dopaminergic punishment-omission encoding (Nat Commun 2021); clock-neuron gating of extinction (Curr Biol 2021); reward-memory persistence paradigm (Genes Dis 2019).
- *Dopamine-mediated interactions between short- and long-term memory dynamics* (Nature 2024); memory-transcriptome time course of LTM consolidation factors (Nat Commun 2025).

**Proposals.**
1. **Trace-decay fits against N3/N6.** Extinction/reversal curves in the Drosophila papers give decay constants per task; fit M_i ← βM_{i−1} − νM_i and test whether interference (N6 tag-overlap bound) predicts *simultaneous* reversal deficits across tasks better than single-trace models. Discriminator: N6 requires overlap-dependent cross-task interference that single-trace fits cannot produce.
2. **STM→LTM gating as Eval stage.** The Nature 2024 dopamine interaction data can be re-read as 𝓤's retrospective grading step: does dopaminergic manipulation change the *gain* on consolidation (Eval) or the sampling rate (Sample)? SCAD predicts gain modulation with loop-time invariance.
3. **Colony-vs-individual scale-invariance test (N4/U3).** Colony-level energetics papers give τ_env at colony scale; individual foraging gives τ_loop at cell scale. If α_n = α₀ holds across the nesting, colony-level allocation ratios should match individual-level ones after k-timescale rescaling — a direct empirical shot at U3's load-bearing premise (P3), which docs/20 admits is "measurable, not settled by algebra."

### 2.2 Marine life memory & cognition → α regimes, self-modeling, environmental-change walls

**Candidates.**
- Cleaner wrasse: learning→reversal in the biological-market task (Animal Cognition 2025); mirror self-recognition with body-size mental images (Sci Rep 2024/2025); cognition under marine heatwaves (2025 preprint/journal);
- Octopus: juvenile learning/memory husbandry methodology (Meth X 2024); arm-use persistence in nine-arm octopus (Animals 2025).
- Cuttlefish episodic-like memory simulation (Sci Rep 2025).

**Proposals.**
1. **Cleaner fish as Theorem-I testbed.** Self-recognition + body-size estimation is the only published non-mammalian case where a self-model z* with measurable accuracy exists; re-analyze recognition latencies/accuracy vs client density (τ_env proxy) and ask whether performance degrades along docs/17's κ-wall or α-wall predictions.
2. **Heatwave cognition = τ_env manipulation.** Marine-heatwave cleaner-fish studies change environmental variability exogenously — exactly the knob SCAD+ uses for R(α,κ). Re-fit their learning curves to predict which cognitive tasks fail first (docs/17's ordering: W1 channel closure before quality wall).
3. **Octopus arm independence as inter-child correction probe.** Nine semi-autonomous arms = nine near-independent allocation units under one central model; persistence data can test whether parent-model averaging + correction (P2) beats or loses to fully independent local loops — the factorization-ceiling question from docs/34 §4.3.

### 2.3 Cellular resource allocation → the core object at cell scale

**Candidates.**
- Genomic traits predict proteome allocation in natural bacterial communities (Nat Commun 2026); membrane/proteome constraints during overflow metabolism (Biophys J 2026).
- Single-cell diauxic dynamics (A3 above); galactose rate-dependence (A4 above); phenotypic variation across environmental transitions (mBio 2022 review anchor).

**Proposals.**
1. **Fit the argmax directly.** A2's bridging framework + community proteome data: test whether observed allocations sit at F_complete argmax predictions out-of-sample, or show systematic bias toward a wall (docs/17 U3′ necessity-not-sufficiency result predicts allocation *quality* degrades even when α stays invariant). **Status update (Entry 9, docs/37):** model-side half executed as Study 11 — independent reconstruction validated to 6 decimals against the paper's worked example; headline cost-crossover prediction reproduced independently (P1 SUPPORTED), supply-freeze semantics demonstrated. The Zenodo deposit contains code only, so the data-side half still needs an observational proteome-allocation cohort.
2. **Diauxic switching as α-criticality experiment.** A4 already shows timing variability grows with depletion rate; re-analyze single-cell traces for the critical-switch signature SCAD+ predicts near α→1 (bimodality/hysteresis in allocation state), which population averages erase — this is where single-cell resolution is *necessary*, not just nice. **Status update (Entry 6, docs/37):** executed on the galactose-only single-cell distribution (n=1341) as Study 10 — UNIMODAL under two independent methods (ΔBIC = −14.2; no persistent KDE second mode). One condition/snapshot cannot test α-dependence, so this weakens the strong form without refuting it; the proposal remains open but should not be cited as supported.
3. **Microtubule↔memory causal link (W3 substrate).** PHDP5 MT-dynamin inhibitor rescues spatial learning deficits in AD mice (Brain Res 2024) is the strongest existing causal manipulation of tubulin dynamics ↔ cognition; tabulate against P5's decoherence-boundary claims. ⚠️ The IJMS 2026 "microtubules + RF waves = quantum consciousness" paper surfaced in the sweep and is **flagged speculative — excluded from analysis per docs/32 stance**, noted only because it sits adjacent to the P5 debate.

### 2.4 Machine learning → artificial allocative dynamics (SCAD+ territory)

**Candidates.**
- R³-Bench (A5); Scaling Gain Estimator (A6); test-time compute allocation cluster (arXiv Dec 2026: "Where to Recompute" 2612.30824, Circuit budgeted reasoning 2612.21581, TTS-Route 2612.29495).
- Continual learning + energy/spectral capacity (A7; LoRA capacity-utilization tradeoff arXiv 2611.17191; Reinforced Neural Processes memory policies arXiv 2612.23780).

**Proposals.**
1. **R³-Bench as NSN stress test.** The knapsack-oracle decomposition already separates "competence" from "realization under budget" — map onto docs/21's R(α,κ): does the gap grow with κ (task-spectrum anisotropy) or with α compression (budget pressure)? Either would be a cross-domain confirmation of the two-walls architecture in an artificial system.
2. **Spectral capacity as empirical κ.** A7's finding that *spectra* (not directions) carry the constraint suggests update-space conditioning — not task geometry — is what continual-learning walls actually measure; check whether CL failure thresholds track condition-number proxies across methods, unifying apparently contradictory papers under one wall.
3. **When-to-scale as Eval-stage ablation.** A6's negative result (TTS at wrong steps hurts) is a published instance of misallocated F_complete budget; re-analyze their gain curves for the α>1 functional-loop condition — does "when to scale" succeed exactly when loop time ≪ task horizon?

## 3. Shortlist: top three for immediate deep-dive (no new data collection needed)

| Rank | Source | Why first | First analysis deliverable |
| :-- | :--- | :--- | :--- |
| **1** | A4 + A3 (galactose rate-dependence; single-cell diauxic) | The only existing datasets where α is *manipulated and measured* at cellular resolution — SCAD's central parameter, not an assumption | Re-fit activation timing/variability curves to docs/20's α-regime table; produce a falsification plot of predicted vs observed variability near α→1 |
| **2** | A1 (eligibility-trace connectome) + FlyWire data | Only published energy-accounted eligibility-trace analysis on real circuit structure; directly instantiates N3+F_complete and P2 regularity | Extract their symmetry-compression numbers as inter-child-correction strength estimates; test against docs/09 trace-propagation predictions |
| **3** | A5 (R³-Bench) + A7 (spectral capacity) | Cheapest path to a *cross-domain* wall confirmation: artificial agents under explicit budgets, with published oracle decomposition | Run both through the same κ-proxy pipeline; report whether failure thresholds align across domains |

> **Status update (Dec 2026):** shortlist item 1 executed → `docs/36_scad_galactose_alpha_analysis.md`. Verdicts: F1′ α-wall **SUPPORTED** (clean CV separation at α=1, zero non-inducers), F2′ accumulation paradox **INCONCLUSIVE** with threshold-crossing metric, F3′ cell-cycle variability **PARTIAL**. τ_loop ≈ 3 hr validated as intrinsic across all ten depletion rates.
> Items 2–3 executed → `docs/37_external_evidence_log.md` (living ledger). Item 2: connectome paper supports cost-inside-the-loop structurally and P2 regularity partially. Item 3: R³-Bench allocation-dominance **SUPPORTED** (80.4% of gap); spectral-capacity κ-proxy executed on MNIST class-incremental data → **DIRECTIONAL SUPPORT at toy scale** (capacity/energy predictors r=+0.68/+0.54 beat geometry r=+0.35; interference-vs-capacity diagnostic separates mechanisms); deep-model confirmation still open.

## 4. Honest caveats

- **Pass-1 noise:** loose EuropePMC queries returned mostly irrelevant recent-index hits (recorded in `digest.txt` for provenance); pass-2 field-restricted queries fixed this. Treat digest.txt as a negative-result log, not a candidate list.
- **Marine data is thinner than insect/ML data** on published behavioral time series; ManyFishes/GoFish are infrastructure anchors whose datasets may still be maturing — re-check availability before committing to §2.2 proposals.
- **No endorsement by default:** per docs/11/32 conventions, every anchor above enters the corpus as *prior art / data opportunity*; SCAD-specific interpretations (§2 proposals) are hypotheses labeled for testing, not claims about those papers' authors' intent.
- **The IJMS RF-wave paper is excluded** (speculative); it appears in sweep logs only.

## 5. Artifacts

| File | Content |
| :--- | :--- |
| `scad_data_search/search.py` + `digest.txt/json` | Pass-1 broad sweep (14 queries, incl. noise — kept as provenance) |
| `scad_data_search/search2.py` + `digest2.txt/json` | Pass-2 field-restricted sweep (14 queries) |
| `scad_data_search/verify_top.py` + `top_verified.json` | Abstract verification of the nine anchors in §1 |
