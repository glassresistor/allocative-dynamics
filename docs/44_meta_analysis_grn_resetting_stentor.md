# Meta-analysis: two memory papers at cellular scale — Pigozzi/Cirrito/Levin (GRN resetting) × Doan et al. (Stentor conditioning)

*Companion to docs/37 (external evidence ledger). Two 2025–26 preprints, read together because they attack the same SCAD question from opposite directions: **can a single cell / molecular network form and erase associative memory without synapses or rewiring?** Pigozzi et al. do it in silico on real GRN models; Doan et al. demonstrate it wet-lab in a ciliate. Neither cites the other, but both are direct external evidence for SCAD's core premise (docs/20 §1–4): that memory is an allocation-policy phenomenon running on 𝓤 = Eval∘Sample∘Integrate at cellular scale.*

---

## 1. What each paper establishes (numbers as reported)

### Pigozzi, Cirrito & Levin — *AI-Guided Resetting of Memories in Gene Regulatory Network Models* (bioRxiv 2025.09.10.675114)
- **Setup:** 29 peer-reviewed GRNs from BioModels as ODEs; all node triplets tested for Pavlovian-style associative conditioning (R / UCS / NS); **808 memories across 19 networks** passed pretest.
- **Erasure without rewiring:** brute-force single-node stimulation at t=0 resets **48.27%** of memories; RL over the *timing* axis reaches **64.71 ± 1.18%** (best); combinatorial GA over node sets: 53.57%; numerical GA over stimulation values: worst, **26.92%** — attributed to a rugged fitness landscape.
- **Topology/dynamics predictors:** breakability correlates with network identity (ρ=0.58, p<0.01); reset fraction rises with **edge count** (ρ=0.55, p≈0.026; path density matters, not node count) and falls with **DFA long-range correlation** (ρ=−0.47, p≈0.06 — robustness to perturbation).
- **Causal emergence ratchet:** training raises Φ|ID; erasure *increases* causal emergence in 63.95% of successful resets (249/390, Wilcoxon p<0.001) but not for failed stimuli; causal emergence correlates strongly with learning ability (**ρ=0.76**; +1 nat ↔ +35% trainable triplets) but **not** with resettability (ρ=0.15). Authors' reading: a "meta-memory" — integration gains persist after the behavioral association is wiped.

### Doan, Theroux, Ramdas & Gershman — *Associative learning in the protozoan Stentor coeruleus* (bioRxiv 2026.02.25.708045)
- **Setup:** ~300+ cells/condition across 10–15 runs; weak tap paired with strong tap (ISI=1s, ITI=45s) → transient *enhanced* contraction to the weak tap, then decay — an inverted-U.
- **Associativity controls:** rules out single-event arousal (p=0.94), cumulative sensitization from unpaired strong taps (p=0.23), and sustained salience of weak taps (pre-habituation + 1.5h rest leaves *stronger* non-monotonicity). Mixed-effects quadratic: β₁=0.934 (p=0.026), inflection ≈ trial 3.2; Bayesian posterior 0.95 for in-range peak.
- **Temporal structure:** ITI predicts *whether* cells learn (β=−0.24, p=0.001); ISI predicts response consistency/peak (p=0.012); acquisition speed and persistence are invariant to both; learning window spans seconds–minutes but collapses at 10-min scales.
- **Model:** associative coupling α_c·r_s against stimulus-specific habituation (α_w > α_s) reproduces the inverted-U at aggregate level; authors explicitly disclaim mechanistic completeness — "cannot explain the quantitative dependence on ITI and ISI."

---

## 2. Cross-paper synthesis: what they jointly support for SCAD

### S1 — Memory without substrate rewriting is real (supports P1, weakens W-rewiring necessity)
Both papers converge on **erasure/learning as policy change, not topology change**. Pigozzi et al.: memories wiped by stimuli alone, connectivity intact. Doan et al.: a cell with no synapses acquires an anticipatory response that survives controls designed to catch non-associative explanations. This is exactly SCAD's claim that the allocative loop — Eval∘Sample∘Integrate on whatever substrate exists (microtubule lattice, GRN ODEs, cortical myonemes) — is the memory mechanism, and that a cell "is already a complete allocator" (docs/20 P1). Two independent traditions (synthetic-biology control theory; comparative psychology) landing on the same conclusion strengthens P1's *functional* reading even though neither tests microtubules.

### S2 — The timing axis is the dominant intervention channel (supports W1/α)
Pigozzi et al.'s headline methodological result — RL over **stimulus time** beats search over node sets and, far more decisively, stimulation *values* — is a behavioral-scale instance of SCAD's W1 wall: what gates success is whether the loop gets enough well-timed cycles before the environment (here, the memory trace) changes. Doan et al.'s complementary result sharpens it from the other side: **ITI controls learning probability** (the budget question — does a cycle complete between pairings?) while ISI controls response strength (quality/consistency), and acquisition speed is invariant to both. That dissociation maps cleanly onto SCAD's split of α (loop-budget) vs κ (convergence quality): timing sets *whether* the channel opens, conditioning sets *how well* it runs once open.

### S3 — Ruggedness predicts search failure (supports W2/κ)
Pigozzi et al.'s numerical GA collapse (26.92%) on a "more rugged fitness landscape" is an external datapoint for the κ story: when the error surface over intervention values is ill-conditioned, sample-based optimization fails even though the combinatorial axis works. Their DFA result — long-range-correlated trajectories resist erasure — is the same robustness phenomenon SCAD reads as high effective conditioning protecting a basin (Theorem III's open basin around z*). Circadian networks being hardest to reset fits "cyclical dynamics = deep, wide basins." Caveat: ρ=−0.47 at p≈0.06 is suggestive, not established.

### S4 — The learning/forgetting asymmetry (tension + opportunity for U5)
The most interesting joint finding is Pigozzi et al.'s **asymmetry**: causal emergence tracks learning ability strongly (ρ=0.76) but resettability not at all (ρ=0.15). Read through SCAD: the integration gain from retrospective evaluation (U5's ΔI = ½ln(1+ρ²SNR)) is retained because it lives in the *dynamics* — a structural property of the attractor landscape — whereas specific associations live in transient trajectories that stimuli can push off. That predicts forgetting should be stimulus-geometry-dependent while integration gains are state-intrinsic, which matches their data. Doan et al.'s model adds the decay side: coupling α_c is transient precisely because habituation (the "evaluating against outcomes" term) keeps running; persistence of *integration* vs transience of *association* appears in both systems.

### S5 — Evolutionary ratchet language converges independently
Pigozzi et al. propose a learning↔causal-emergence positive feedback loop as an "intelligence ratchet" that needs no selection to start; Doan et al. conclude associative learning predates nervous systems, implying cellular mechanisms evolution can exploit. SCAD's Theorem C (fitness increases in α while Fisher speed decreases — ceiling × timescale is the evolutionary rate) and docs/40's Asgard analysis (loop closure as the Darwinian transition) predict exactly this division of labor: **the loop machinery comes first; selection later tunes its parameters.** Both papers, from different fields, are independently reinventing SCAD's central evolutionary claim.

---

## 3. Verdict table against specific SCAD claims

| SCAD claim (docs/20–21) | Evidence from these two papers | Verdict |
| :--- | :--- | :--: |
| **P1** — cell is already a complete allocator; memory needs no synapses | GRN memories formed and erased without topology change; ciliate conditioning surviving 3 non-associative controls | **SUPPORTED (functional, cross-substrate)** |
| **W1/α** — timing budget gates whether the loop runs | Timing axis = best erasure channel (RL > GA); ITI predicts learning probability in Stentor; window collapses beyond ~10 min | **SUPPORTED** |
| **W2/κ** — conditioning quality, not raw search power, separates methods | Numerical-GA collapse on rugged landscape; DFA robustness gradient; ISI→consistency dissociation | **DIRECTIONAL SUPPORT** (no condition numbers measured anywhere) |
| **U5 / N6** — evaluation-derived gains persist beyond the trained association | Φ|ID rises and survives erasure in 64% of resets while associations vanish; "meta-memory" framing | **SUPPORTED at model scale** (Φ|ID is measure-dependent; not yet tested for interference under partial path overlap) |
| **Theorem C / evolutionary ratchet** — loop-first, selection-tunes-later | Independent convergence: pre-neural associative learning + selection-free integration ratchet hypothesis | **CONVERGENT (interpretive)** |
| **P3 self-similar timescales across levels** | Untouched by both papers — they operate at a single scale. No nesting evidence either way | **NOT TESTED** |

---

## 4. Limitations and what would strengthen the mapping

1. **No κ measurements in either paper.** Both condition-number stories are inferred from optimization failure modes, not measured. A concrete follow-up: compute Jacobian spectra at GRN steady states (the BioModels SBML files are public) and test whether resettability predicts λ_max/λ_min better than edge count or DFA — this would convert S3's directional support into an executed test in the docs/37 Entry-2 style.
2. **Φ|ID is a model choice, not physics.** The meta-memory claim rests on one causal-emergence estimator; a replication with effective-information (TE-type) measures would be needed before citing this as evidence for N6-style persistent consolidation rather than an artifact of the Φ|ID decomposition.
3. **Stentor's mechanism is explicitly unresolved** by its authors — the two-term ODE fits aggregate curves but cannot explain ITI/ISI structure. Notably, SCAD's α-dissociation (S2) offers a *candidate* explanation they lack: if τ_loop for Stentor's contraction circuit scales with cell size (~1mm ciliate!) while stimulus intervals are fixed by the experimenter, then ITI sweeps across an effective α boundary — a falsifiable prediction (learning probability should collapse where ITI/τ_loop > critical value).
4. **Single-scale evidence.** Neither paper tests nesting; both support P1 but say nothing about whether these cellular loops compose into larger tracking systems (P2/P3 remain the designated open measurement, docs/20 §2).
5. **Preprint status + circularity risk:** Pigozzi et al. build on their own prior GRN-training work and Levin-lab diverse-intelligence framing; Doan et al.'s learner-classification threshold (60%) was tuned to separate the two conditions, though they show robustness across thresholds. Treat verdicts as external-evidence entries per docs/32 stance — curiosity-and-tooling, not endorsement.

---

## 5. Pre-registered tests — EXECUTED results (Dec 2026)

All three tests were run against public data/pipelines; scripts and outputs preserved:
`formal/scad_kappa_resetability_TA.py`, `formal/scad_stentor_alpha_TB.py`,
`formal/scad_emergence_TC.py` → `results/models/{kappa_resetability,stentor_alpha_boundary,emergence_asymmetry_TC}.json`.

| # | Test | Executed outcome |
| :--: | :--- | :--- |
| **T-A** | v1: 60 BioModels GRN candidates; relaxation + FD-Jacobian κ_eff + Pigozzi-style conditioning screen + brute-force reset → **INCONCLUSIVE-SAMPLE** (n=4 < 8 bar). **v2 sweep** (`formal/scad_grn_sweep_TA2.py`, `scad_ta_v2_characterize.py`): expanded pool to 207 SBML models via ~30 search queries; settable-species probe replaces rule parsing; quasi-steady fallback recovers oscillators (Pigozzi's actual protocol uses fixed-phase baselines, not convergence); gentle-stimulation retry; paper-faithful reset applied *from memory-active state*. | **DIRECTIONAL under frozen rules — but flagged NOT-ESTABLISHED after robustness checks.** v2 reached n=26 usable models: partial κ~reset\|edges = **+0.44 (perm p=0.032)**, yet bootstrap CI [−0.26, +0.80] straddles zero and the signal **vanishes under log(κ) (+0.07, p=0.75)** — leverage-driven by one extreme-κ model (MODEL2307130001, κ≈4×10⁸, resettable). Sign is also *opposite* to the "robust basins resist erasure" reading of Pigozzi's DFA result. Strongest predictor found: n_memories_formed ~ reset \| κ = **+0.59** — easily-formed memories erase easily (latent malleability axis, not conditioning). Verdict stands as pre-registered DIRECTIONAL; recorded here as insufficient evidence for the W2/κ hypothesis in either direction. |
| **T-B** | Doan et al.'s public per-cell CSVs (`associative_learning_Stentor` GitHub) re-analyzed: weak-tap subsequences for ws conditions; continuous enhancement metric E = peak(rolling k=5, trials 4–20) − baseline(first 3). Calibration gate (ws>ww contrast) frozen before ITI analysis. | **INCONCLUSIVE-INSTRUMENTED** — the gate FAILED on this subset: mean E was *lower* for ws than unpaired controls (diff −0.09, Welch p≈1e-31), opposite to the paper's Fig 2B pattern. Honest reading: our public-subset reimplementation could not reproduce their single-cell contrast (their learner classification restricts to initially non-responsive cells and uses different smoothing; population curves here show only a weak early rise in ws). One genuine signal survived: **ISI→strength dissociation replicated** — E declines with log2(ISI) (β=−0.0066, p=5e-4), matching the paper's finding that ISI predicts response consistency while ITI does not; our ITI slope was flat/positive (p=0.27). The α-boundary prediction remains untested until a validated instrument exists. |
| **T-C** | Paper-faithful sequence on the 5 stage-2 models with formed memories: relax→train→test(memory active)→reset *from memory-active state* (fixes stage-2's relaxed-baseline caveat). Two integration proxies per window: E1 = mean pairwise MI (observational), E2 = causal-sensitivity integral (interventional). | **INCONCLUSIVE-INSTRUMENTED** — only 2 usable models (<3 bar): BIOMD0000000011 and MODEL1809230001. Directional hints recorded, not verdicts: E1 rose W0→W2 in both (C1=1/1), and the one successful erasure retained integration (MODEL1809230001: E1 W2=3.34 → W3=3.13 ≥ 0.5·W2; C2=1/1). Consistent with Pigozzi's meta-memory asymmetry at model scale, but far too few cases to distinguish from noise. |

**What would upgrade each verdict:** T-A has crossed its sample bar (n=26) but the κ signal is leverage-fragile — what's needed now is a *pre-specified robust statistic* (e.g., rank-based partial correlation on log κ with leave-one-out stability reporting, or a pre-registered effect-size floor) rather than more models; the n_memories~reset finding (+0.59) deserves its own test round as a malleability-axis hypothesis. T-B needs a classifier validated against the authors' published learner labels or their Fig 4B proportions (or a population-aggregate variant); T-C needs ≥3 usable models with successful erasures (looser memory-formation criterion or longer relaxation for stiff systems).

**Corpus edits applied:** docs/37 Entries 7–8 added (ledger discipline: verdicts recorded as executed, negative/instrumented results count per Entry-6 precedent). No changes to docs/20 postulates — none of these tests touch P1–P5 directly; they refine the evidence status of W1/W2 at cellular scale. Flagged for docs/17 revision pass: κ vocabulary should note that DFA-as-robustness (Pigozzi ρ=−0.47) and FD-Jacobian conditioning are two distinct operationalizations worth keeping separate.

*Honesty caveat per docs/32: all three executed tests returned inconclusive/instrumented verdicts under frozen rules — recorded as such rather than reinterpreted post hoc. The directional signals (κ-reset alignment, ISI-dissociation replication, E1 persistence after erasure) are flagged for future test rounds but carry no verdict weight.*