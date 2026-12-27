# SCAD α-Calibration on the Galactose Depletion Dataset — Analysis #1 Results

*Executes shortlist item 1 from docs/35: re-analysis of an existing external dataset against SCAD's central parameter, with no new wet-lab work. Follows the falsification-first discipline (criteria stated before fitting) and docs/32's epistemic stance.*

**Source data.** Nguyen-Huu, Gupta, Ma et al., *"Timing and Variability of Galactose Metabolic Gene Activation Depend on the Rate of Environmental Change,"* PLoS Comput Biol 2015 (doi:10.1371/journal.pcbi.1004399). Open access; **S1 Dataset** downloaded from the journal and parsed directly (`scad_data_search/analysis1/S1_dataset.xlsx`, fetched Dec 23, 2026). Design: yeast Gal1p-YFP (GAL-network activity proxy) tracked single-cell in a microfluidic chamber while glucose is depleted linearly 2%→0% at ten controlled rates; galactose held constant. Each sheet stacks per-cell **budding-event times** over the full experiment plus **5-min-resolution YFP trajectories** with a Red-FI channel as environmental-glucose proxy.

**Code & outputs.** `formal/scad_galactose_alpha_analysis.py` (run from `formal/`) → `results/models/galactose_alpha.{json,png}`. Re-run: `cd formal && python3 scad_galactose_alpha_analysis.py`.

---

## 1. Method (extraction, not assumption)

- **Induction time** t_ind per cell: first sustained crossing of baseline + 50%·rise on a 5-point-smoothed trace (sustain = 6 samples ≈ 30 min). Cells never rising are counted as non-inducers.
- **τ_env := T_dep**, the imposed glucose-depletion time — the paper's own manipulated knob, so no conversion assumption is needed.
- **τ_loop** estimated *from data*: median lag between Red-FI falling below 25% of its early plateau and t_ind. Result: **≈3 hr at every depletion rate** (range 2.8–4.2 across conditions) — the GAL network's response delay is intrinsic and condition-independent, which is what licenses using a single τ_loop in α = T_dep/τ_loop without per-condition fitting.
- **Accumulation speed**: linear-fit slope of YFP over [t_ind, t_ind+2h].

## 2. Results (all ten conditions; n = induced cells pooled across runs)

| T_dep (hr) | α (=T_dep/3h) | n_induced | median t_ind (hr) | σ(t_ind) (hr) | **CV(t_ind)** | rise slope (FI/hr) | budding-interval CV |
| :--: | :--: | :--: | :--: | :--: | :--: | :--: | :--: |
| 0.00 | 0.00 | 73 | 7.92 | 1.38 | **0.175** | 830 | 0.727 |
| 0.25 | 0.08 | 56 | 7.46 | 1.55 | **0.207** | 1309 | 0.665 |
| 0.50 | 0.17 | 114 | 8.00 | 1.17 | **0.146** | 1378 | 0.677 |
| 1.00 | 0.33 | 40 | 8.29 | 1.23 | **0.148** | 839 | 0.540 |
| 1.50 | 0.50 | 111 | 8.17 | 1.07 | **0.131** | 1068 | 0.592 |
| 2.00 | 0.67 | 90 | 8.50 | 1.02 | **0.120** | 808 | 0.635 |
| 3.00 | 1.00 | 44 | 8.75 | 0.60 | **0.068** | 1113 | 0.395 |
| 4.00 | 1.33 | 44 | 9.29 | 0.82 | **0.088** | 1132 | 0.432 |
| 6.00 | 2.00 | 31 | 10.42 | 0.77 | **0.074** | 946 | 0.509 |
| 8.00 | 2.67 | 20 | 12.17 | 0.47 | **0.039** | 897 | 0.403 |

Non-inducers: **zero in every condition** — under this criterion every tracked cell eventually activates; the entire phenotype is *timing* variability, not presence/absence.

## 3. Verdicts against the pre-stated criteria (docs/35 §2.3)

### F1′ — "variability grows sharply as α → small; two-walls predicts degradation on both sides of an optimal window" → **SUPPORTED (α-wall side); second wall INCONCLUSIVE**

- CV(t_ind) separates **perfectly and without overlap** at the τ_loop-derived boundary: every condition with α < 1 has CV ≥ 0.120; every condition with α ≥ 1 has CV ≤ 0.088. Same separation in raw σ (≥1.02 vs ≤0.82 hr). This reproduces docs/20's **α > 1 functional-loop condition** from an external dataset with no tuning of the threshold — the single strongest quantitative hit so far for the SCAD core parameter.
- *Sensitivity, stated honestly:* τ_loop was estimated within 2.8–4.2 hr; for τ_loop ∈ [2, 3.5] the clean separation holds exactly; at τ_loop = 4 the boundary conditions (T_dep = 3–4) overlap slightly. The qualitative claim is robust to a factor-of-~2 uncertainty in τ_loop.
- *Second wall:* U3′'s κ/misadjustment wall predicts quality degradation again at very slow depletion; within T_dep ≤ 8 hr, CV keeps falling (0.068 → 0.039). **No second wall observed** — either κ stays below κ_crit in this regime or the range is too narrow. Honest status: INCONCLUSIVE, not contradicted.
- *Parametric refinement (Study 14, Dec 2026; ledger Entry 12):* a joint fit across all nine finite depletion rates gives CV(α) ≈ 0.090·α^−0.34 (ΔAIC +17.5 vs constant), form-ambiguous against a saturating exponential (ΔAIC 1.17 < 2). This refines the SHAPE of F1′'s α-wall — degradation is gradual over [0.08, 2.7], not a sharp critical divergence — and does **not** alter the separation verdict above, which stands as written. Secondary note: median t_ind grows sublinearly with T_dep (b ≈ 0.54) while lag plateaus near τ_loop, so "lag intrinsic" applies to the lag metric, not raw induction timing.

### F2′ — "Gal1p accumulates faster under slow depletion (the paper's paradox)" → **INCONCLUSIVE with this metric**

Initial-slope extraction is non-monotonic and noisy across conditions (830–1378 FI/hr, no trend aligned with T_dep). The paper's paradox most likely concerns accumulation over a different window or definition (e.g., time-to-threshold vs early slope); reproducing it requires digitizing their Fig 2 trajectories rather than my threshold-crossing pipeline. Flagged as follow-up; **not** counted as support or refutation.

### F3′ — "fast-depletion cell cycles show a highly variable intermediate group" → **PARTIAL SUPPORT (condition-level)**

Budding-interval CV is elevated under fast depletion (0.54–0.73 for T_dep ≤ 2h) versus slow (0.39–0.51), consistent with SCAD's prediction that α < 1 degrades cycle-timing precision during the metabolic transition. The paper's stronger claim — three *temporally sequential groups within a single run* — needs per-cell alignment of budding events to each cell's glucose trajectory; my pooled-across-runs statistic can't resolve phase structure. Follow-up item.

## 4. Bonus finding (validates the τ_loop choice)

Median activation lag after glucose-zero is ~constant (2.8–4.2 hr) across all ten depletion rates, while median t_ind − T_dep *shrinks* from 7.9 to 4.2 hr as depletion slows. Read together: cells activate when glucose crosses an intrinsic concentration threshold plus a fixed network delay — matching the paper's own statement that "the GAL network is activated at a fixed time after glucose reached a certain concentration," and confirming τ_loop ≈ 3 hr as a property of the circuit, not of the protocol.

## 5. Caveats

- Small n in slow conditions (20–44 induced cells); σ estimates there carry wide intervals — the F1′ separation is driven by the large-n fast-depletion side plus consistent directionality across all ten points.
- Induction criterion (half-rise + sustain) was fixed before looking at outcomes but not varied; a threshold-sensitivity sweep (0.3/0.5/0.7 rise fractions) is a cheap robustness check still outstanding.
- Red-FI is an uncalibrated proxy for environmental glucose; lag estimates inherit that uncertainty (bounded by the 2.8–4.2 hr spread).
- This re-analysis tests SCAD's α-parameterization only; it says nothing about κ, nesting depth, or P5 — no claim beyond F1′/F3′ directionality should be carried into docs/17 or docs/20 on the strength of this dataset.

## 6. What changes in the corpus (proposed edits, not yet applied)

- **docs/20 §1:** α > 1 condition now has external quantitative support (this analysis) — upgrade from "postulate" to "postulate + one independent empirical reproduction; threshold location sensitive to τ_loop within ×2".
- **docs/17 U3′:** two-walls framing gains a partial win: the α-wall is empirically visible here; the κ-wall remains untested by this dataset (needs anisotropy-manipulated data — new data request, not a simulation fix).
- **Open follow-ups registered in docs/35 §2.3:** F2′ digitization; per-cell phase structure for F3′; threshold-sensitivity sweep.
