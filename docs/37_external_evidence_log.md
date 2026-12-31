# External Evidence Log — Living Ledger of Data-Opportunity Verdicts

*Consolidates every external-dataset re-analysis run against SCAD claims, with the verdict per claim and the corpus edits applied or proposed. Entries are added as analyses execute; nothing here is endorsement (docs/32 stance). Companion docs: 35 (opportunity sweep), 36 (galactose α-calibration).*

---

## Entry 1 — Galactose depletion dataset → α-condition of the functional loop
**Source:** Nguyen-Huu, Gupta, Ma et al., PLoS Comput Biol 2015 (doi:10.1371/journal.pcbi.1004399), S1 Dataset re-analyzed (`formal/scad_galactose_alpha_analysis.py`, `results/models/galactose_alpha.{json,png}`). Full write-up: **docs/36**.

| SCAD claim | Verdict | Key number |
| :--- | :--: | :--- |
| α > 1 is the condition for a functional loop (docs/20 §1) | **SUPPORTED** | CV(t_ind): α<1 → ≥0.120; α≥1 → ≤0.088, zero overlap across 10 conditions; τ_loop≈3h validated intrinsic |
| U3′ second wall (κ/misadjustment) visible at slow depletion | INCONCLUSIVE | CV keeps falling to T_dep=8h; range too narrow / κ untested here |
| Zero non-inducers: phenotype is timing, not presence/absence | **SUPPORTED** | 0/473 induced-cell failures across all conditions |

**Corpus edits applied:** docs/20 §1 (α-condition evidence note); docs/17 two-walls paragraph (evidence-status update).

**Annotation (Dec 2026, per Entry 12):** a parametric form was fitted to this dataset's CV(α) — mild power law exponent ≈ −0.34 (ΔAIC +17.5 vs constant), form-ambiguous vs saturating exponential; degradation is gradual over α ∈ [0.08, 2.7], not a sharp critical divergence. The separation-level verdict above stands unchanged as written; see Study 14 (`falsification_studies/study14_alpha_joint_fit.py`) and the docs/36 F1′ annotation.

## Entry 2 — Drosophila optic-lobe connectome → F_complete structure & P2 regularity
**Source:** *"Energy-efficient information processing and eligibility-trace plasticity in the Drosophila optic lobe connectome,"* Sci Rep 2026 (doi:10.1038/s41598-026-52140-3), open access; full text parsed (`scad_data_search/analysis2/connectome.html`).

**Extracted quantitative content:** MDL description-length compression by cell-type symmetries ≈ 9% (typed dataset) / 16% (mapped core); held-out Poisson NLL: type-SBM M2 = 0.0742±0.0003 vs independent-edge M0 = 0.1318 bits/dyad; retinotopic model M3 beats coordinate-shuffled null (0.416±0.041 vs 0.527±0.037) but unregularized M3 loses to M2 on held-out dyads → spatial structure real, not yet parsimoniously parameterizable. Decoder MI bound I_lb = 0.408±0.050 bits; label- and connectivity-shuffled nulls collapse it to 0. Energy regime: real wiring total energy ≈ **0.80×** the connectivity null at equal-or-better information, higher bits-per-energy across cost-weight sweeps. Plasticity objective **J = I_lb − λE_tot with the cost term inside the learning signal** L_i(t) = ∂I/∂x − λ∂E/x; E-prop (eligibility-trace propagation) reaches its best objective in ~186 forward passes while driving the energy proxy to ~0.40 of initial, vs REINFORCE ~509 passes staying near initial energy.

| SCAD claim | Verdict | Mapping |
| :--- | :--: | :--- |
| F_complete = benefit−cost scored *inside* the update loop (docs/20 §1; docs/04 corollary) | **SUPPORTED (structural)** | Their J is exactly argmax(benefit−cost) with gradient split into info/cost terms; E-prop's 3× sample-efficiency advantage under noisy feedback ≈ SCAD's Eval/Sample loop claim, weak form |
| P2 nesting regularity: parent structure = child average + inter-child correction (docs/20 P2) | **PARTIAL** | Type-symmetry compression quantifies the "average" part (9–16%); residual idiosyncratic wiring is an empirical coupling-heterogeneity proxy — a candidate κ-analog, not yet tied to outcomes |
| Naive parameterizations fail unless pooled/regularized (docs/07 scaling-failure family) | **SUPPORTED** | M3 overfits without regularization; real coordinates beat shuffled null only when structured — same failure mode SCAD+ predicts for unstructured architectures |
| Observed wiring sits near the energy-information frontier below matched nulls | **SUPPORTED (weak)** | 0.80× energy at equal-or-better information; authors explicitly disclaim optimality claims, so this is "better than null," not "at argmax" |

**No corpus edit applied yet** — Entry 2 supports P2 regularity language and the cost-inside-the-loop framing but adds no new theorem-grade number; flagged for docs/09 (trace propagation) as external support at next revision pass.

**Executed open test for Entry 2 (Dec 2026):** `formal/scad_connectome_trace_test.py` — pre-registered model-scale tests of the docs/09 trace rule on connectome-calibrated heterogeneous lattices, pooling fraction spanning the published compression range (0.09–0.16) plus out-of-range controls (0.0, 0.5); verdicts frozen in-script before running; outputs `results/models/connectome_trace_test.{json,png}`.
- **T1 propagation fidelity: PASS** — peak travel stays at r = β/(1+ν) ≈ +1.0 site/substep within tolerance across every pooling level, with monotone mass decay: the damped-traveling-pulse rule is robust to connectome-level wiring heterogeneity *at model scale*. This upgrades the docs/09 external-support flag above from qualitative to executed model-class evidence.
- **T2 regularity→localization: INCONCLUSIVE as instrumented** — Spearman ρ = +0.000 because the localization metric saturated at 1.000±0.000 across the entire pooling grid (zero variance; ceiling effect), not because discrimination failed against P2. Re-instrumentation required before T2 can carry weight: finer path-band tolerance, heterogeneous lattice ensembles, or credit-width measurement instead of mass containment.
- **Re-instrumentation executed same day (v3/v4):** the saturated containment metric was replaced by a two-phase retargeting measure (stale-trace gate firing beyond GOAL_B + travel band) with an explicit effect-size guard after the first re-run's frozen rule fired on noise-level ordering — iteration log in the script header. Outcome: T2 INCONCLUSIVE-no-signal at every pooling level and decay rate tested, while docs/09's fading claim is supported a fortiori (S ≤ 3e-4 ≪ 0.02 bar). See Entry 4 and docs/38; both runs' outputs are preserved in git history.
- **T3:** directional agreement noted in-script only; no numeric mapping (as pre-registered).

## Entry 3 — R³-Bench + spectral capacity → allocation-dominates-realization & κ-proxy status
**Sources:** arXiv:2608.16033v2 (R³-Bench), arXiv:2612.36720v1 (spectral capacity); HTML parsed (`scad_data_search/analysis2/r3bench.html`, `spectral.html`). Toy check: `formal/scad_kappa_proxy_alignment_v2.py` → `results/models/kappa_proxy_alignment.{json,png}`.

**Extracted quantitative content — R³-Bench:** autonomous six-problem contests score 2.94/6 vs held-out knapsack oracle 3.73/6 (+0.79 gap; oracle wins 62/72 cells); four-level decomposition attributes **80.4% of the 0.78-problem gap to in-suite allocation**, 19.6% to context overhead; static verification gates lift a nine-cell mean 3.21→3.44, adaptive UCB (1,350 trials) → 3.81, beating baseline in all 9 cells and recovering 52.5% of the gap without retraining.
**Spectral capacity:** separation- and sharing-oriented CL methods both produce lower-energy, more concentrated update spectra; matching only the spectrum (directions free) matches or beats directional constraints; controlling spectral energy/effective rank via LoRA-rank schedules substantially improves CL; App. B: heterogeneous interference can *reverse* decay — "more previous tasks need not imply greater interference." The paper contains **zero** condition-number measurements.

| SCAD claim | Verdict | Mapping |
| :--- | :--: | :--- |
| Competence ≠ realization under budget; walls are allocation/quality phenomena (docs/21 R(α,κ)) | **SUPPORTED** | 80.4% of the gap is allocation, not capability — a direct empirical instance of SCAD+'s framing |
| Closed-loop reallocation beats open-loop gating (𝓤 = Eval∘SampleIntegrate requirement) | **SUPPORTED** | Adaptive UCB > static gates across all nine cells; recovery without retraining ≈ retrospective grading against outcomes |
| Update-spectrum geometry is the operative κ-proxy in CL | **DIRECTIONAL SUPPORT at toy scale** (see executed test) | Published work shows spectra carry constraints but measures no condition numbers. Executed Dec 2026 on real MNIST class-incremental data (`formal/scad_lora_rank_sweep.py` + `scad_lora_rank_diag.py`): per-task training converges at rank≥2 (loss 0.02–0.11) while *cumulative* adapter application collapses to chance — interference, not underfitting; forgetting correlates with update spectral capacity/effective rank **r = +0.68** and energy r = +0.54, versus subspace-overlap geometry only r = +0.35. Lowest tested rank generalizes perfectly when tasks succeed but suffers complete per-task failures (capacity wall). Earlier linear-scale attempt failed to reproduce (kept for provenance) because it lacked factorized/multi-epoch dynamics |
| U3′ necessary-not-sufficient flavor: capacity decay not automatic in κ_n | **SUPPORTED (flavor)** | "More previous tasks need not imply greater interference" matches the two-walls caution that invariance is neither sufficient nor a single threshold |

**Executed open test for Entry 3 (Dec 2026):** LoRA-rank sweep r ∈ {1,2,4,8} × seeds {0,1,2} on MNIST split into five sequential class-pair tasks; per-task factorized head adapters trained multi-epoch (~400 steps), earlier adapters frozen; drop-based CI forgetting vs (mean effective rank, spectral energy, consecutive-subspace overlap). Protocol notes: test-set mirrors were rate-limited in this sandbox, so evaluation uses a deterministic within-pair holdout of the train split (stated in outputs); model is an MLP with head-only LoRA-style adapters — not deep-transformer LoRA. Results: capacity predictors beat geometry predictor (0.68/0.54 vs 0.35); diagnostic separates interference (cumulative-application collapse at rank≥2) from capacity limits (rank-1 bimodal task failures). Verdict upgraded from INCONCLUSIVE to DIRECTIONAL SUPPORT; SPAR-style demand-aware scheduling and deep-model confirmation remain untested. *Effect-size caveat:* the drop-based forgetting metric has a small dynamic range here (~1–3% accuracy), so r=+0.68 rests on 12 points — treat it as directional only; the stronger evidence is qualitative (left panel of `lora_rank_sweep.png`): cumulative-application collapse at rank≥2 vs bimodal per-task failures at rank-1, plus rank-1 runs showing *negative* drop-forgetting (positive transfer across tasks).

**Addendum (Dec 2026, docs/39):** the cross-domain κ-proxy pipeline over Domain A published numbers + this entry's executed sweep returns V1 allocation-dominance SUPPORTED (A: 80.4% allocation share; B: capacity-vs-geometry Δr = +0.339), V2 closed-loop PARTIAL-PENDING (B arm unexecuted), V3 threshold alignment INCONCLUSIVE-by-access (no LLM API in sandbox; ρ-grid curves not in parsed text). Blocked items recorded in docs/39 §4.

---

## Entry 4 — Connectome-calibrated trace propagation → docs/09 mechanics & fading claim
**Source:** same Sci Rep 2026 connectome paper as Entry 2, re-used here for its structural statistics (compression 9–16%, NLL M2/M0) rather than its E-prop result. Executed test: `formal/scad_connectome_trace_test.py` → `results/models/connectome_trace_test.{json,png}`; write-up docs/38.

| SCAD claim | Verdict | Key number |
| :--- | :--: | :--- |
| docs/09 wave mechanics robust to connectome-calibrated wiring heterogeneity | **PASS** | +1.000 site/substep median advance at all pooling levels incl. published 9–16% range (32 seeds/cell) |
| docs/09 "old tag has already faded" under retargeting | **SUPPORTED a fortiori** | stale-trace gate firing S ≤ 3e-4 in every cell, even at ν̄=0.05 — two orders below the 0.02 misallocation bar |
| Wiring regularity modulates path credit at twin-class decay rates | **INCONCLUSIVE-no-signal** | ordering of S across pooling levels flips sign between decay levels (ρ=+1.0 vs −0.4) at noise magnitudes; v3 rule's missing magnitude guard caught and fixed pre-publication (v4 log in script header) |
| E-prop 2.74× efficiency advantage consistent with local-credit theory | **DIRECTIONAL (qualitative)** | no numeric mapping between pass counts and lattice substeps claimed |

**No corpus edit applied.** docs/37 Entry 2's "candidate ν-analog" language for idiosyncratic wiring is *not* promoted: heterogeneity at published compression levels yields no measurable credit misallocation at twin-class decay; the question stays open pending wet-lab β/ν (docs/30 ask).

---

## Cross-entry observations
1. **Two independent domains now support the α/loop-time structure** (galactose biology; R³-Bench budget pressure), while the κ-side remains untested externally in both — consistent with docs/17's asymmetry between the walls.
2. **Cost-inside-the-loop appears twice** (connectome J = I−λE; F_complete definition) — strengthens treating benefit-minus-cost scoring as structural rather than cosmetic.
3. **Honesty ledger:** every verdict above carries its failure mode or scope limit inline; no entry claims validation beyond what the data shows.

## Artifacts index
| File | Entry |
| :--- | :--: |
| `formal/scad_galactose_alpha_analysis.py`, `results/models/galactose_alpha.{json,png}` | 1 |
| `scad_data_search/analysis2/connectome.html` (parsed text in extraction log) | 2 |
| `scad_data_search/analysis2/{r3bench,spectral}.html` | 3 |
| `formal/scad_kappa_proxy_alignment_v2.py`, `results/models/kappa_proxy_alignment.{json,png}` | 3 (linear toy, negative result retained for provenance) |
| `formal/scad_lora_rank_sweep.py` + `scad_lora_rank_diag.py`, `results/models/lora_rank_sweep.{json,png}`, `scad_data_search/analysis2/mnist_cache/` | 3 (executed open test: MNIST CI rank sweep + interference diagnostic) |
| `formal/scad_connectome_trace_test.py`, `results/models/connectome_trace_test.{json,png}` | 4 (connectome-calibrated trace propagation; docs/38) |
| `formal/scad_cross_domain_kappa_pipeline.py`, `results/models/cross_domain_kappa_alignment.{json,png}` | 3 addendum + new (cross-domain κ-proxy pipeline; docs/39) |

## Entry 5 — Asgard archaea evolutionary record → P1 premise, U5 ecology, W2 retention ordering
**Source:** Multiple primary sources spanning 2017–2026 (Spang et al. Nature 2017; Imachi et al. Nature 2020; Rodriguez-Oliveira et al. Nature 2022; Cell 2025 tubulin paper; Science Advances 2025 dynamic instability; Nature Rev Microbiol 2026 review; Nature Jan 2026 dominant-contribution phylogenomics; Nature Microbiology Mar 2026 pangenome complexity catalogue). Full narrative write-up: **docs/40**. Quantitative companion: `formal/scad_asgard_evolution.py` → `results/models/asgard_evolution.{json,png}`.

| SCAD claim | Verdict | Key number / mapping |
| :--- | :--: | :--- |
| P1: a single cell already runs 𝒰; complexity accumulates at cellular scale before nesting | **SUPPORTED (historical)** | Dated gene duplications + dominant-contribution phylogenomics show cytoskeleton/trafficking/ubiquitin evolved in Asgard lineage *before* mitochondrial capture. Pre-symbiotic completeness is now historical fact, not just logical consistency. |
| U5: retrospective evaluation dominates predictive modeling under correlated-but-unmodelable environments | **SUPPORTED (ecological instantiation)** | ΔI ≈ 0.84 nats for scoring own-output persistence vs. ≈ 0.20 nats for predicting partner dynamics at matched infrastructure — 4× advantage for evaluation-over-prediction in syntrophy, U5's canonical regime. |
| W1 threshold is operator completeness (phase transition), not gradual budget tuning | **SUPPORTED** | All post-protocell stages have α ≫ 1 (~560–2900); pre-cellular ensembles lack Sample/Eval entirely rather than having low α. The Darwinian transition = loop closure, not α crossing. |
| Reach extension (protrusions/dendrites) is affordable at linear transport cost | **SUPPORTED (corrected framing)** | Extending L from 0.5→5 µm drops α only ~3% under fixed v_eff/t_sample; original "tentacles raise α" was directionally wrong but corrected claim (linear-cost reach extension preserves W1 margin) is better supported and matches neuron dendrite tradeoff. |
| ESP acquisition order follows functional hierarchy of 𝒰 stages | **PENDING TEST T1** | Pre-registered prediction: conditioning-reducer ESP classes (trafficking, cytoskeleton scaffolding) should show higher phylogenetic retention than capacity-adders. Requires pangenome re-scoring against biochemical function classification. Not yet executed. |
| Spectral κ-proxy transfers across biology ↔ ML domains | **PENDING TEST T4** | Cross-domain test proposed in docs/39; Asgard PPI network spectral analysis would close the loop between CL forgetting (r=+0.68) and biological allocation conditioning. Blocked on data access/pipeline build. |

**No corpus edits applied yet.** Entry 5 supports P1's historical premise, provides an ecological instantiation of U5, reframes W1 as operator completeness, and generates four pre-registered tests (T1–T4 in docs/40 §3). Flagged for next revision pass: if T1 executes with positive results, upgrade docs/20 §P1 status from "established prior" to "externally validated"; if any test falsifies, append TENSION note per docs/25 §3.2 discipline rather than silent reinterpretation.

**Honesty caveat:** All quantitative anchors in `scad_asgard_evolution.py` are order-of-magnitude assumptions documented in code; qualitative verdicts robust to constant variation per docs/27 discipline. The mapping exercise itself is interpretive — citations are curiosity-and-tooling, not endorsement (docs/32 stance).

## Entry 6 — Galactose-only single-cell distribution → critical-bimodality probe (docs/35 §2.3 proposal 2)
**Source:** Nguyen-Huu et al., PLoS Comput Biol 2015 (doi:10.1371/journal.pcbi.1004399), S1 Dataset, 'Galactose only run' sheet — n=1341 individual cells with Gal1p-YFP fluorescence intensity; same file as Entry 1 but a distinct probe (single-cell allocation-state distribution vs Entry 1's timing-variability analysis).
**Script:** `falsification_studies/study10_galactose_bimodality.py` → `results/falsification/study10_galactose_bimodality/REPORT.md`. Pre-registered verdict rules frozen in the script docstring before execution; two instrument bugs (array truthiness; covariance shape) diagnosed and fixed before any verdict was read — logged in the iteration section.

| SCAD claim | Verdict | Key number |
| :--- | :--: | :--- |
| Allocation switching near α→1 leaves a single-cell bimodality signature that population averages erase (docs/35 §2.3 proposal 2, strong form) | **NOT OBSERVED in this condition** | ΔBIC(1 vs 2 comps) = −14.2 favoring unimodal; KDE finds no persistent second mode across the frozen bandwidth grid; both methods agree |

**Reading:** one condition, one snapshot — this cannot test α-dependence of the signature, only whether a two-mode allocation structure exists here at all. The unimodal result weakens the strong form ("bimodality visible at single-cell resolution even in galactose-grown cells") without refuting the weaker claim that criticality signatures emerge near α→1 under switching dynamics; no such condition exists in this dataset. Recorded as a negative/limiting result per docs/32 stance — it counts, and proposal 2's strong form should not be cited as supported.

**No corpus edits applied yet.** Flagged for docs/35 §2.3 revision pass: annotate proposal 2 with "untested at α→1 in available public data; single-cell galactose-only distribution is unimodal (Entry 6)."

## Entry 7 — Pigozzi/Cirrito/Levin GRN memory-resetting preprint → W1/W2 evidence sweep + meta-memory replication attempt
**Source:** *"AI-Guided Resetting of Memories in Gene Regulatory Network Models,"* bioRxiv 2025.09.10.675114 (preprint, not peer-reviewed). Full text parsed; our re-execution: `formal/scad_kappa_resetability_TA.py` → `results/models/kappa_resetability{,_stage1}.json`, logs in `results/models/TA_run.log`, `TA_stage2.log`. Write-up and paper synthesis: **docs/44**.

| SCAD claim | Verdict (executed) | Key number |
| :--- | :--: | :--- |
| W1/α — timing budget gates whether the loop runs (docs/20 §3, docs/17) | **SUPPORTED (paper-internal)** | Their best erasure channel is RL over stimulus *time* (64.7% reset) vs node-set search (53.6%) and value search (26.9%, rugged landscape); timing dominates both |
| W2/κ — conditioning quality separates methods; robust basins resist perturbation | **DIRECTIONAL** | Reset fraction anti-correlates with DFA long-range correlation (ρ=−0.47, p≈0.06) and rises with edge/path density (ρ=0.55); our FD-Jacobian κ sweep gave no verdict (n=4 usable models < 8 bar) |
| U5/N6 — evaluation-derived integration persists beyond the trained association | **INCONCLUSIVE-INSTRUMENTED** | Paper reports Φ\|ID rises with training and survives erasure in ~64% of resets, correlates with learning ability (ρ=0.76) but not resettability (ρ=0.15); our two-proxy replication on 2 usable GRNs showed E1 rising W0→W2 in both and persisting after the one successful erasure — directionally consistent, far too few cases |
| P1 — cell/GRN is already a complete allocator; memory needs no rewiring | **SUPPORTED (functional)** | Memories formed AND erased by stimuli alone across 19 networks with connectivity intact |

**Executed-test caveat (recorded per Entry-6 discipline):** stage-2's first-pass `run_reset` applied candidate stimuli from the relaxed baseline instead of re-establishing memory first — reset fractions there are biased upward and were discarded; T-C (`formal/scad_emergence_TC.py`) implements the paper-faithful sequence. Stage-1 κ values for 5/7 converged models were finite; MODEL2307130001 (κ≈4.4×10⁸, resettable) vs BIOMD0000000014 (κ≈3.4, hardest to reset, 36%) is the one κ-resettability pairing worth re-testing with more models.

**Addendum — T-A v2 sweep executed (Dec 2026):** `formal/scad_grn_sweep_TA2.py` expanded the pool to 207 SBML models (~30 BioModels search queries), replaced rule-parsing with a trial-setValue settable-species probe, added a quasi-steady fallback for oscillators (matching Pigozzi's fixed-phase baseline semantics), and applied resets paper-faithfully from memory-active state. Result: **n=26 usable models** — partial κ~reset|edges = +0.44 (permutation p=0.032) crossing the frozen DIRECTIONAL bar, but flagged NOT-ESTABLISHED after robustness checks (`formal/scad_ta_v2_characterize.py` → `results/models/ta_v2_char.log`): bootstrap CI [−0.26,+0.80] straddles zero; signal vanishes under log(κ) (+0.07, p=0.75), indicating single-model leverage (MODEL2307130001); and the sign is opposite to the robust-basin reading of Pigozzi's DFA result. The strongest predictor instead is n_memories_formed ~ reset | κ = +0.59 — easily-formed memories erase easily, pointing at a latent malleability axis rather than conditioning. **W2/κ verdict for this claim pair: DIRECTIONAL-AS-FROZEN but NOT-ESTABLISHED; do not cite as support in either direction.** Outputs: `results/models/kappa_resetability_v2.json`, `kappa_resetability_stage1_v2.json`, `sweep_filter_log.json`.

**No docs/20 postulate edits.** Flagged for docs/17: keep DFA-robustness and Jacobian-conditioning as *distinct* κ operationalizations; do not conflate. Preprint status noted — citations are curiosity-and-tooling, not endorsement (docs/32 stance).

## Entry 8 — Doan et al. Stentor conditioning preprint → W1 at cellular scale: instrument failure recorded honestly
**Source:** *"Associative learning in the protozoan Stentor coeruleus,"* bioRxiv 2026.02.25.708045 (preprint). Public per-cell data cloned from `nhithuydoan/associative_learning_Stentor`; our re-analysis: `formal/scad_stentor_alpha_TB.py` → `results/models/stentor_alpha_boundary.json`. Write-up: **docs/44**.

| SCAD claim | Verdict (executed) | Key number |
| :--- | :--: | :--- |
| W1/α — learning probability should collapse at an ITI/τ_loop boundary (~one order above the ≥45s re-extension timescale) | **INCONCLUSIVE-INSTRUMENTED** | Our continuous-enhancement metric failed its frozen calibration gate on the public subset (ws−control contrast −0.09, Welch p≈1e-31 — sign opposite to paper Fig 2B); ITI slope flat/positive (p=0.27). The α-boundary prediction is untested until a validated classifier exists |
| W2 vs W1 dissociation — timing sets *whether* the channel opens, conditioning/consistency how well it runs | **SUPPORTED (partial replication)** | ISI→strength replicated in our data: E declines with log2(ISI), β=−0.0066, p=5×10⁻⁴; matches paper's finding that ISI predicts peak consistency while ITI does not |
| P1 — associative learning exists without synapses (cell is already an allocator) | **SUPPORTED (paper-internal)** | Three control experiments rule out arousal/sensitization/pre-salience explanations in the source paper |

**Instrument note:** two classifier iterations failed before the gate verdict was frozen; the failure mode (weak-tap baseline salience ~0.42 in ws conditions overlaps the learning window, making peak-minus-baseline enhancement unreliable per-cell) is itself informative — single-cell associative signals here are small relative to trial-to-trial noise, which is exactly the heterogeneity the source paper documents ("individual runs show substantial heterogeneity"). Population-level curves DO show the weak rise-then-decay in ws vs monotone decay in ww; a population-aggregate re-run of T-B is the natural next step.

**No docs/20 edits.** Flagged for docs/17 and future test rounds: (i) population-aggregate T-B variant, (ii) request author learner labels if available. Preprint status noted per docs/32 stance.

---

## Entry 9 — Meghrazi & Otto proteome-allocation bridging model → SCAD core-object structure (docs/35 §2.3 proposal 1)
**Source:** Meghrazi M, Otto SP (2026), "Bridging energy and proteome allocation models allows prediction of the resource cost of traits across environments," PLoS Biol 24(10):e3003995 (doi:10.1371/journal.pbio.3003995); model code deposited at Zenodo 10.5281/zenodo.22756291 (Wolfram notebook + PDF; no observational dataset). **Script:** `falsification_studies/study11_a2_proteome_bridging.py` → `results/falsification/study11_a2_proteome_bridging/REPORT.md`. Verdict rules frozen in the script docstring before execution; model independently reconstructed and validated to 6 decimals against the paper's worked example (φB\* = 0.422233).

| SCAD claim | Verdict | Key number |
| :--- | :--: | :--- |
| Cost ranking inverts along an environmental axis with benefit-differential-over-constraint-slack structure (docs/07 λ\* architecture; docs/35 §2.3 proposal 1, model-side half) | **SUPPORTED (structural)** | P1 reproduced independently: d(cost_structural)/d(food quality) = +0.018/+0.017 and d(cost_energy)/d(food quality) = −0.004/−0.002 across both degradation settings, 92–100% step-consistency |
| Energy-trait cost magnitude ≫ under provisioning limitation (>2× spread) | **NOT OBSERVED** (direction correct, magnitude short) | ~1.5× monotone decrease in both settings; post-hoc note in REPORT |
| Linear cost scaling at low degradation with nonlinear returns at large D | **NOT OBSERVED as pre-registered**; mechanism confirmed post-hoc at larger shifts | doubling ratios 2.00 vs 1.98 (in-band); high-D ratio → 1.77 at δ=0.25 and strongly nonlinear at δ=0.5 |
| Supply-freeze semantics: provisioning cannot cover maintenance+overhead → no allocation sustains growth (α<1 / W1 analog) | **SUPPORTED** | N ≤ 0 ⇒ b_opt undefined at εP=0.3, φS=0.6, SM=0.5 |

**Reading:** the deposit contains model code only, so proposal 1's data-side half ("do observed allocations sit at argmax predictions out-of-sample?") remains open — this entry covers the model-side structural test. Overall verdict PARTIAL per frozen rules; P1 is the load-bearing result and should be cited as *structural* support for SCAD's cost-crossover architecture, not confirmation of SCAD-specific numbers. The supply-wall demonstration gives a second biologically-grounded instance of α<1 freeze semantics independent of the yeast data (Entry 1).

---

## Entry 10 — Study 13a drift-shape testbed → S2 shape discriminator: plateau-and-cliff vs monotonic decay (docs/46 WS-C)
**Source:** internal pre-registered study per `falsification_studies/study13_null_models_spec.md` §S2; rules frozen in-script before execution. Script: `falsification_studies/study13a_drift_shape.py` → `results/falsification/study13a_drift_shape/{REPORT.md,results.json}`. Extends Study 8c's Revision-B architecture to L=6 with a controlled per-level mismatch knob δ (η_n = η₀·(2(1+δ))⁻ⁿ); consistency check reproduces Study 8c's matched arm bit-exactly at δ=0 (max|diff| = 0.0).

| Frozen rule | Outcome |
| :--- | :--: |
| V-S2a — P-logistic wins best-AIC at majority of valid drifts>0, M never wins | **SUPPORTED** (5/5; margins grow with δ, 0.48→6.58) |
| V-S2b — all fits within ΔAIC<2 (unobservable) | not fired |
| V-S2c — N-IND monotonic shape wins majority | not fired |

**docs/17 corroboration:** fitted knee D_crit vs δ Spearman = −0.8 (deeper drift → shallower plateau), consistent with finite-critical-depth predictions at model scale.
**Reading / caveats recorded in-report:** knees are curvature changes in log-quality, NOT collapses to zero; F(n) is non-monotonic even at δ=0 (testbed artifact); 6-point fits are ordinal evidence only; margins thin (<2 AIC) at the smallest drifts. This discriminates SHAPES — it does not touch P3's empirical premise, which stays blocked on WS-B anchor measurements.
**No corpus edit applied yet.** Supports the architectural reading of docs/17 U3′ (mismatch degrades composition; matched budget holds it) with a shape-level discriminator Studies 8/8c lacked. Flagged for next revision pass: if biological anchors ever show plateau-and-cliff structure, this entry becomes the model-scale comparator.

## Entry 11 — Study 13b non-discrimination preview → why allometry exponents cannot settle S1 (docs/46 WS-C)
**Source:** internal pre-registered structural demonstration per `study13_null_models_spec.md` execution order step 2. Script: `falsification_studies/study13b_wbe_nondiscrimination.py` → `results/falsification/study13b_wbe_nondiscrimination/{REPORT.md,results.json}`.
**Frozen rule outcome:** NON-DISCRIMINATION DEMONSTRATED = **False as frozen** — the auxiliary invariance clause fired FALSE (family B's median |log m| ranges 0.70–0.92 across β ∈ {0.5,…,1.2}, exceeding ±0.05). Recorded verbatim per the escalation branch; no thresholds or seeds touched.
**Reading:** the frozen rule conflated two claims. The CORE claim holds at every fixed β: families with identical tau_loop-vs-size scaling (hence identical allometric observables) differ by orders of magnitude in m_i structure (m≡1 vs median |log m| ≈ 0.7–0.9). So O3-type exponent data cannot discriminate N-WBE from SCAD — dogfood's qualitative argument, now numerical. The corrected auxiliary reading: under ASSUMED forcing-independent env statistics, exponents constrain the expected mismatch distribution only weakly, and no public dataset contains the paired tau_env/tau_loop measurements that would exploit it.
**No corpus edit applied.** Consequence recorded in docs/46 WS-C/D: WS-B anchor measurements remain irreplaceable regardless of any new allometry dataset; Study 13c (N-LV) unaffected by this branch.

---

**Bookkeeping note (collision resolved Dec 2026):** an earlier duplicate-numbering defect had two entries labeled "Entry 7" — Pigozzi/Cirrito/Levin GRN memory-resetting and Meghrazi & Otto proteome-allocation bridging. Resolved by renumbering in physical file order: Pigozzi stays Entry 7, Doan/Stentor stays Entry 8, Meghrazi → **Entry 9**, Study 13a → **Entry 10**, Study 13b → **Entry 11**. All cross-references audited and updated (docs/35 §2.3 proposal 1; docs/45 bookkeeping items 1 & 4; study13_null_models_spec.md N-LV note). Pigozzi-7 references in formal/scad_emergence_TC.py, scad_ta_v2_characterize.py, docs/44 and docs/45 item 4 remain valid unchanged.

## Entry 12 — Study 14 joint parametric fit → CV(α) has functional form; power-law vs saturating-exp unresolved (docs/46 WS-A item 1)
**Source:** re-analysis of committed docs/36 artifacts (`results/models/galactose_alpha.json`; τ_loop=3 h frozen from Entry 1's validation). Script: `falsification_studies/study14_alpha_joint_fit.py` → `results/falsification/study14_alpha_joint_fit/{REPORT.md,results.json}`; rules frozen in-script before execution.

| Frozen rule | Outcome |
| :--- | :--: |
| Sanity gate (lag plateau ≥ 0.8·τ_loop at slow rates) | **PASS** (2.83–4.17 h vs 2.4 h bar) |
| V-J1 parametric support (decreasing model beats constant by ΔAIC ≥ 2) | **SUPPORTED** — M1 power law CV=0.090·α^−0.34, ΔAIC = +17.5 vs constant |

**Form ambiguity recorded per frozen mixed-outcome rule:** M1 vs M2 (saturating exponential) differ by ΔAIC 1.17 < 2 — the data do not select between decreasing functional forms; neither is cited as THE form.
**Secondary finding:** median t_ind grows sublinearly with T_dep (b=0.54, not ~1) while the lag metric itself plateaus near τ_loop — docs/36's "lag intrinsic" claim stands for the lag metric, not raw induction timing; onset interacts with growth-phase dynamics.
**Reading:** Entry 1's separation-level α-dependence now has a parametric counterpart: variability scales as a mild power law in α (exponent ≈ −0.34), i.e., degradation is gradual over [0.08, 2.7] rather than a sharp critical divergence — consistent with docs/17's "necessity-not-sufficiency" reading but NOT evidence for the wall mechanism itself; that remains WS-B/WS-C territory.
**Corpus edits applied (Dec 2026):** the flagged annotation pass was executed — Entry 1 now carries a pointer annotation; docs/36 F1′ gained a parametric-refinement note scoped to shape only. No status changes anywhere: Entry 1's SUPPORTED row and docs/36's F1′ separation verdict stand as written.

## Entry 13 — Study 15 SP-2 probe → record duration vs environment timescale: INCONCLUSIVE-SAMPLE, directionality circularity-dependent (docs/48 §4)
**Source:** literature/corpus sweep of (τ_env, τ_rec) pairs for five defensible systems + four flagged exclusions; rules frozen in-script before execution. Script: `falsification_studies/study15_sp2_record_duration_probe.py` → `results/falsification/study15_sp2_record_duration_probe/{REPORT.md,results.json}`.

| Frozen rule | Outcome |
| :--- | :--: |
| R1 sample bar (n_usable ≥ 6 for any verdict label) | **FIRED** — n=5 → INCONCLUSIVE-SAMPLE regardless of statistics |
| R2 directionality (Spearman ρ on log-log pairs) | +0.46 (p=0.43), reported without verdict weight per bar |
| R3 constancy (geometric SD of c ≤ 3× for SUPPORTED) | 2.97× — sits exactly on the bar, blocked by R1 anyway |
| R4 circularity sensitivity (exclude TUNED rows) | **FIRED** — ρ flips +0.46 → −0.11; directionality labeled CIRCULARITY-DEPENDENT and withheld |

**Robustness:** under ±1-decade jitter on every value, the directional sign flips in 96% of draws (primary set) / 42% (tuned-excluded). The only positive signal comes from vernalization, whose record duration equals its relevant env epoch *by tuning* — precisely the circularity SP-2 must not lean on.
**Structural finding:** SP-2 inherits P3's measurement bottleneck — no τ_env has ever been directly measured in biology anywhere (README caveat), so cross-system versions cannot reach their sample bar until docs/46 WS-B anchor tables land. Upgrade paths recorded in-report: post-anchor re-run; within-system design (Stentor flow statistics × conditioning decay, extending docs/44 limitation #3); per-rung testing instead of pooling rungs.
**Qualitative pressure noted (no verdict weight):** the immune-memory row spans days-to-decades of record duration against a single annual env cycle — no fixed multiple holds across that rung ladder; consistent with SP-2 being at best weak-form if ever supported.
**Corpus edits applied:** docs/45 gained the SP-family ledger section (SP-1…SP-5 registered, glyphs assigned) + Study 15 log entry; docs/48 §4 marks SP-2 executed-inconclusive and points here. No postulate or existing claim status changed.

## Entry 14 — Study 16 population-aggregate T-B retry → CONFIRM-INSTRUMENTED-LIMITATION (docs/44 §5 upgrade path)
**Source:** Doan et al. public per-cell CSVs (`stentor_data/data/ws_single.csv`, ~330k rows, 978 trajectories across ws/control families). Script: `falsification_studies/study16_stentor_population_TB.py` → `results/falsification/study16_stentor_population_TB/{REPORT.md,results.json}`; rules frozen in-script before execution.

| Frozen rule | Outcome |
| :--- | :--: |
| Population gate (bootstrap CI of ws−control pooled diff over weak-tap window [4..20] must exclude zero on the positive side) | **FAILED** — diff = −0.057, 95% CI [−0.114, −0.001]: interval excludes zero on the *wrong* side |
| Learner-proxy subclass concentration (separation expected in LOW-baseline class per paper's learner restriction) | **ABSENT** — both classes negative; LOW closer to zero but still fails |
| ISI dissociation replication at population level | Non-significant (ρ=−0.37, p=0.47, n=6 conditions); no verdict weight attached due to gate failure |

**Structural finding:** Study 12's T-B was designed against two live explanations — per-cell noise (H-noise) vs subset mismatch (H-subset). Population aggregation eliminates the per-cell baseline-estimation noise by construction; it did not rescue the contrast. **H-subset is now favored**: the public CSVs genuinely lack the paper's ws>control separation at matched stimulus positions, making this a property of the data rather than the metric.
**Upgrade paths recorded in-report:** authors' full dataset with published learner labels; within-cell ws-vs-ww comparison across runs instead of between-cell pooling; direct contact for Fig 2B source/processing script. No postulate or existing claim status changed — Entry 8's INCONCLUSIVE-INSTRUMENTED verdict is strengthened, not reversed.

## Entry 15 — Study 17 SP-4 groove-wear simulation → NOT-SUPPORTED at mechanism level (docs/48 §4)
**Source:** digital_maps lattice mechanism + per-site cumulative-use counter with gain attenuation φ(U)=1/(1+κU); arms κ∈{0, 0.5, 2.0}, five seeds; rules frozen in-script before execution (S1 bar amended pre-verdict and documented — original absolute control-bar mis-specified because converging updates drive late increments to zero). Script: `falsification_studies/study17_sp4_groove_wear.py` → `results/falsification/study17_sp4_groove_wear/{REPORT.md,results.json}`.

| Frozen signature | Outcome |
| :--- | :--: |
| S1 diminishing returns (wear < 0.5× control late/early ratio) | **FAILS in opposite direction** — wear arms show weaker diminishing returns than control; but final path mass caps 10.0→8.79→6.0 as κ rises (saturation ceiling exists, not the predicted asymmetry) |
| S2 relearning cost (reworn > fresh cycles-to-target) | **FAILS asymmetrically** — real asymmetry at κ=0.5 (19 vs 81 censored); high-κ arm censored at MAX_CYC, uninformative rather than negative |
| S3 use-dependent interference bound (arm diff + nA-dependence) | **FAILS on all counts** — retention ≈1.0 across full ρ×nA grid in both arms; wear adds nothing beyond geometric overlap here |

**Structural finding:** SP-4's strong form is not supported at lattice scale — Study 5's intermediate-overlap collapse stands as the operative interference mechanism, driven by route separation and target conflict rather than cumulative use. Two weaker signals recorded without verdict weight: a fidelity cap under wear (S1 final mass) and a measurable retraining cost at moderate κ (S2). N6's verified-at-mechanism-level status untouched.
**Upgrade paths:** trace-deposition wear instead of gain attenuation; uncensored S2 statistic; direct test against Study 5's empirical ρ grid rather than the nA-pretraining design. SP-4 should be demoted in docs/48 §4 unless a biological substrate with genuine physical fatigue shows use-dependence this abstract model misses.

## Entry 16 — Study 18 SP-4 rescue via trace-deposition wear → INVALID-INSTRUMENTATION as frozen, substance null under either reading; demotion CONFIRMED (docs/48 §4)
**Source:** execution of Entry 15's upgrade path verbatim — deposition wear ψ(U)=1/(1+κ_wear·U) replacing gain attenuation, tested on Study 5's empirical ρ grid [0,.25,.5,.75,1] with the harness copied from its localized config (β=0.70, κ_trace=0.60), so the κ_wear=0 arm IS a control re-run of that study. Script: `falsification_studies/study18_sp4_rescue_trace_wear.py` → `results/falsification/study18_sp4_rescue_trace_wear/{REPORT.md,results.json}`; rules frozen pre-execution; κ calibration {0.002, 0.01} documented before results (ψ(300 deposits)=0.625/0.25).

| Frozen signature | Outcome |
| :--- | :--: |
| Gate R1' reproduction (control gap ≥ margin at ρ≤0.25) | **FIRED as written** — control gap@ρ=0.25 = +0.019 < 0.05 → INVALID-INSTRUMENTATION per frozen rule |
| S1' interference-bound shift (>0.10, both κ) | Does not fire under any reading: max \|Δretention vs control\| = **0.008** ≪ margin; deltas slightly negative at ρ=0.25/1.0 — opposite of SP-4's protective prediction but within noise |
| S2' use-dependence interaction | Meaningless by construction: Δ(ρ≈0) ≈ 0 AND Δ(high ρ) < margin — no interference signal exists for cumulative shared-site use to modulate |

**Erratum (documented, not post-hoc reinterpretation):** the reproduction gate was mis-specified against Study 5's own published verdicts. It demanded margin-holding protection at ρ≤0.25 as the anchor pattern; Study 5's R1/F1 falsifier fired precisely because its gap fell below margin — sub-margin gaps and collapse to ≈0 at intermediate overlap ARE the documented localized-config behavior (docs/43 §5: "path-gated protection 'by construction' … fail"; README: "Study 5 measured collapse to ≈0 at intermediate ρ"). The κ_wear=0 arm reproduces that actual anchor (+0.268/+0.249 gated/naive at ρ=0.25 — sub-margin as published; +0.003/−0.003 at intermediate ρ — collapse as documented). INVALID-INSTRUMENTATION is therefore an artifact of the criterion, not a true instrument failure.
**Disposition:** frozen-rule label stands in results.json (pre-registration integrity; no silent re-run for a cleaner verdict) with erratum appended to that file and recorded here. Substance invariant to gate reading → Entry 15's SP-4 demotion CONFIRMED, no longer pending: two functional forms of use-dependent saturation × two harnesses all null for interference bounds. SP-4 closed as mechanism-level hypothesis; reopening requires empirical retention-vs-overlap data (docs/26 butterfly anchor) or a non-monotonic fatigue channel with recovery dynamics — both pre-registerable before any run.
**Corpus edits applied:** docs/45 SP-family row + study log updated; docs/48 §4 SP-4 row closed. No postulate or existing claim status changed.

## Entry 17 — Study 19 SP-6 structure-gated coupling testbed → INVALID-INSTRUMENTATION (model-scale probe; no verdict weight on SP-6) (docs/48 §6.5)
**Source:** execution of `falsification_studies/study19_sp6_structure_gated_coupling.py` → `results/falsification/study19_sp6_structure_gated_coupling/{REPORT.md,results.json}`; rules frozen pre-execution (R1–R3 + ±0.75 s primary window); four runs documented in the REPORT instrumentation notes, final label from Run 4b under unchanged rules; parameters extracted from Colgren & Burkhardt *Sci Adv* 2025 (event kinetics, 60–90 ms delay, synchrony fractions) with single-cell rate calibrated to the published 0.356/min via a pre-execution gate (θ=2.861 → 0.3560/min, PASS).
**Findings:** structure-gating signal visible where geometry permits — full-sync ratio A/C = 7.1× at N=8; mid-G event contrast A:B:C ≈ 2.17:1.06:1.00 (corrected per-cell rates ~14.1/6.9/6.5 min⁻¹, both under the refractory cap of ~15.4). Strict frozen criterion unmet everywhere: pooled full-sync fractions ≤0.0086; at N≥16 full-sync is structurally impossible for propagating waves because ring traversal ((N−1)×75 ms = 2.3 s at N=32) exceeds the ±0.75 s per-onset window — a pre-registration design flaw derivable from extracted delay parameters, not evidence against SP-6.
**Disposition:** V-SP6-INVALID-INSTRUMENTATION; no verdict weight carried on SP-6, which remains 🆕 untested. Upgrade paths recorded in REPORT: episode-based classification matching the paper's own <3 s rapid-async logic, or wet-lab rosette-vs-chain synchrony with bridge/ECM ablation — both pre-registerable before any run. No postulate changed; SP-7 still blocked on its six figure-level inputs (`scad_data_search/king_rosette_params.yaml`).
**Corpus edits applied:** docs/45 SP-6 row status updated (model-scale probe, INVALID-INSTRUMENTATION, no verdict weight) + study log bullet added. No postulate or existing claim status changed.

## Entry 18 — WS-D second-round repository queries + PRIDE readiness probe → cross-feeding LOCATED; lineage tracing PARTIALLY LOCATED; DARCHE CLOSED AS NEGATIVE (docs/46 §5 item 3, WS-D1–D3)
**Source:** `scad_data_search/dogfood_followup.md` — full query log Q1–Q5 across two independent rounds with different phrasings; Study 13c readiness probe executed against the live PRIDE archive API (Dec 2026), artifacts tracked at `scad_data_search/pride_PXD019952_meta.json` + `pride_files_try2.json`. Filed here per WS-E discipline ("every verdict from WS-A–D lands in docs/37"); this closes the bookkeeping loop for bullet 3 of docs/46 §5, whose D1 row was already marked DONE with its query log but had no ledger entry.

| Resource class | Outcome | Access / specifics |
| :-- | :--: | :-- |
| Cross-feeding communities | **LOCATED** — PXD019952-2 (Gabrielli et al. 2023 *MSB*, yeast–*L. lactis* co-culture; label matches paper title exactly) | Public via PRIDE; feeds Study 13c / N-LV S3 argmax-distance statistic when data access is exercised |
| Developmental lineage tracing | **PARTIALLY LOCATED** — scLTdb (Jiang et al., *NAR* 2025 D1; scltdb.com; processed data on Zenodo record 12176634) as strongest WS-B cell-level anchor candidate | Fate/cycle-window atlases, not morphokinetic timeseries — the open half remains documented; Cell 2026 PEtracer lead (>1.4M cells, E7.5–E10.0) unverified |
| DARCHE chemostat database | **CLOSED AS NEGATIVE** after two independent rounds with different phrasings (multi-omics contexts + exact-term variants) | Per docs/35 negative-result convention: no evidence the resource exists under this name in public indexing; treat as unlocated-and-probably-misnamed and stop spending search budget here — D3 satisfied |

**Readiness probe (PXD019952, executed via PRIDE API):** inventory verified — 28 files ≈21.3 GB total; the analytically useful subset for Study 13c is the 9 `.mzid.gz` identification tables (~1 GB) at archive path `2023/02/PXD019952/`, not the ~706 MB raw files each. Bulk download blocked by the sandbox egress proxy (502 on the FTP host); metadata-level probe succeeded — recorded so nobody re-probes blindly. **First thing to check on arrival:** whether peptide-level tables carry species-resolved intensities for yeast vs *L. lactis* — that schema question decides whether S3's argmax-distance statistic is computable at all.
**Disposition:** no dataset carries verdict weight; Study 13c remains BLOCKED ON DATA ACQUISITION, now with verified specifics (what to fetch, how much, from where). No postulate or existing claim status changed. Cross-reference added to docs/46 §5 item 3 and the WS-D section.

## Entry 19 — Formal evaluation program Studies 20–23: fragment separation, aggregate substitution, FW fidelity wall (INVALID-INSTRUMENTATION, root-caused), RG defect-mass invariants (docs/52 Programs A/B/C)
**Source:** four deterministic studies executed Dec 30 under the formal evaluation program opened by commit `88a908e` and umbrella doc [docs/52](52_mathematical_programs_beyond_wetlab.md); scripts in `falsification_studies/study2[0-3]_*.py`, reports under `results/falsification/study2[0-3]_*/`. All wired into `scripts/verify.sh` as regression checks except Study 22 (deliberately unwired until its corrected scheme lands — see disposition).

| Study | Question | Outcome (study-level; not a claims.yaml verdict row — see build_claims.py convention) |
| :--: | :-- | :-- |
| **20** | Can the bounded forcing fragment DECIDE N-IND vs SCAD-compatible profiles before data? | **SUPPORTED (V-S20a), DRYRUN** — corridor families decide TRUE for every height-bounded profile at anchor 0, FALSE for every over-contracting one; witnesses match exact-fraction hand computation. No empirical weight |
| **21** | Can Theorem B's aggregate cap re-express Study 7b's ASSUMED-anchor asks? | **AGGREGATE-SUBSTITUTION-MAP-RECORDED** — all three asks become sufficient budget conditions (Σw·c ≤ 0.3·w_min; sweep B ≤ 0.3/n); 500-instance exact-rational mirror check of the theorem passes. No new biological estimates |
| **22** | Does Freidlin–Wentzell machinery predict escape statistics for SCAD-type fidelity dynamics? | **INVALID-INSTRUMENTATION** (frozen rules fired verbatim; no in-place retuning) — uniform-grid action minimization is a defective scheme for contracting maps: deviations σ-independent, grid refinement diverges, optimal weak-noise schedules (Cauchy–Schwarz, exponentially weighted draws) unrepresentable by staircases; measure-factor hypothesis tested and rejected. Study 22b corrected-scheme spec filed in REPORT, NOT executed |
| **23** | Do RG fixed-ray spectrum + gauge-invariant defect mass separate P3-compatible from drifting ensembles? | **SUPPORTED (all three rules)** — per-element fluctuation contraction matches exact prediction 1/√2 to ≤0.006; drift slope doubles under merge exactly as depth-compression predicts; D_d separates with measured 2.6× margin over the frozen 2× requirement; balance-weaker-than-self-similarity demonstrated at ensemble scale |

**Disposition:** verdict weights exactly as earned per study (DRYRUN / map-recorded / INVALID-INSTRUMENTATION / SUPPORTED); none attaches to any postulate or claim status. Study 23's invariants are pre-registered discrimination infrastructure: when WS-B anchors land, "P3 holds?" becomes "is D_d inside B_noise with p̂ > 0?" — a banded computable question instead of a binary verdict on point estimates. Study 22's root-cause diagnosis is itself recorded as evidence that the corpus distinguishes scheme defects from theory failures (Study 18 pattern extended to numerical analysis). Ledger entries for Studies 20/21 were deferred at execution time pending this bookkeeping pass; they land here together.
**Corpus edits applied:** docs/52 status board updated per program; docs/45 study-log item 8 added. No postulate or existing claim status changed.
