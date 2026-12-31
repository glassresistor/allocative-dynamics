# Study 19 — SP-6 structure-gated coupling testbed

**Verdict: V-SP6-INVALID-INSTRUMENTATION** (model-scale probe; **no verdict weight carried on SP-6**; SP-6 remains 🆕 untested)
Date: 2026-12-30 · Script: `falsification_studies/study19_sp6_structure_gated_coupling.py` · Data: `results.json` (same dir) · Rules frozen pre-execution; run history documented in the script docstring's instrumentation notes.

## Question

SP-6 (docs/48 §6): does physical-connectivity **structure alone** — ring topology + ECM next-nearest coupling at matched total conductance and identical single-cell dynamics — gate inter-cell coordination quality, reproducing the rosette-vs-chain contrast reported by Colgren & Burkhardt (*Sci Adv* 2025: 62.9% full-sync vs 13.3%)?

## Design (frozen before execution)

- Excitable cells driven by Poisson sampling impulses + delayed coupling from neighbors' event kernels; kinetics extracted from the paper (rise 1.0 s / plateau 0.4 s / decay 2.5 s; delay 75 ms = midpoint of their 60–90 ms latency).
- Single-cell spontaneous rate calibrated to the published fed-culture value **0.356 events/min/cell** under a pre-execution gate ([0.5×, 2×] band or abort). Run 4/4b calibration: θ = 2.861 → isolated rate **0.3560/min** — gate PASS.
- Arms: A = rosette intact (ring bridges + ECM next-nearest); B = rosette minus ECM; C = chain (open, endpoint-normalized). G_tot swept {15, 49, 123} from the analytic single-emitter trigger condition τ_u·C ≥ θ−μ.
- Frozen rules: **R1** pooled sync_frac(A) ≥ 2×sync_frac(C); **R2** sync_frac(B) ≤ 0.75×sync_frac(A); **R3** per-N ratio A/C ≥ 1.5 at each N ∈ {8,16,32}. Primary synchrony window ±0.75 s per onset; sensitivity windows carry no verdict weight.

## Run history (all pre-verdict except the final label)

| Run | Change | Outcome |
|:---|:---|:---|
| 1 | initial, G∈{0.5,1,2} | all metrics zero — coupling orders of magnitude below charge needed to close baseline→threshold gap; verdict machinery misfired vacuously on zeros → degenerate-run guard added |
| 2 | G∈{2,5,10}; double-delay bug found & fixed | still zero — nucleation analysis: θ−μ ≈ 3.6 units (~4σ) needs g_edge ≥ ~8–10 (G_tot ≳ 32–40); waves could never nucleate |
| 3 | G∈{10,30,60} | **waves nucleated**: arm A event totals ran ~2× B/C; partial-sync dominated (~94% of onsets had ≥2 neighbors in window at N=8/G=30 probe); full-sync still identically 0 — median within-window spread 0.76 s, just above the frozen ±0.75 s bar |
| 4 | τ_u 0.8→0.2 s (quasi-static drive; derived from extracted delay/rise-time scales), θ recalibrated under same gate, G∈{15,49,123} | structure-gating signal visible where geometry permits (below); strict criterion still unmet → guard label stands |
| 4b | record-completeness fix only (configs/diagnostics persisted; deterministic seeds ⇒ bit-identical metrics) | final artifact |

No frozen rule, sync definition, or window was edited at any point.

## Results (Run 4/4b)

**Frozen-criterion outcome:** R1/R2 evaluated "true" only vacuously on near-zero fractions; the degenerate guard correctly overrode with INVALID-INSTRUMENTATION. Pooled full-sync fractions: A = 0.0086, B = 0.0014, C = 0.0012.

**Where structure-gating IS measurable (N=8, geometry permits):**
- Full-sync ratio **A/C = 7.1×** (0.0257 vs 0.0036) — rosette topology produces ~7× more full-sync onsets than chain at matched conductance.
- Mid-G event totals pooled over N∈{8,16,32}×4 seeds: A = 25,199; B = 12,349; C = 11,591 → contrast **A:B:C ≈ 2.17 : 1.06 : 1.00**. Corrected per-cell rates (÷ [(8+16+32)×4 seeds×8 min] = 1,792 cell-minutes): A ≈ 14.1/min, B ≈ 6.9/min, C ≈ 6.5/min — both just under the refractory cap (~15.4/min from EVENT_T=3.9 s), consistent with wave-locked firing near max rate. *(Note: the script's diagnostic printout used a wrong divisor and reports inflated values ~87/43/40; corrected arithmetic shown here, flagged for auditability.)*

**Why the strict criterion fails — traversal geometry (arithmetic, not tuning):** ring traversal spans (N−1)×DELAY_S = 0.53 s (N=8), 1.13 s (N=16), **2.33 s (N=32)** vs a 1.5 s window width. At N≥16 full-sync is *structurally impossible* for any propagating-wave model under the frozen per-onset window, independent of coupling strength; at N=8 it is geometrically possible but empirically near-miss because sequential wave recruitment staggers onsets (probe: median spread 0.725 s, partial-sync 86%).

## Interpretation for SP-6

1. **Not falsified.** Structure gating coupling is visible exactly where the instrument could resolve it: 7.1× full-sync ratio at N=8 and ~2.2× event-rate contrast across arms.
2. **Instrument under-specified, not theory refuted.** The frozen per-onset ±0.75 s window is incompatible with propagating-wave recruitment at scale — a design flaw derivable analytically from the extracted 60–90 ms delay parameter before execution (missed in pre-registration; recorded here).
3. **Upgrade paths (pre-registerable before any run):** (a) episode-based classification matching the paper's own logic — group onsets into colony-wide episodes and score fraction of cells recruited per episode, with "rapid-async" defined as <3 s spread as Colgren & Burkhardt do; (b) direct wet-lab rosette-vs-chain synchrony comparison with bridge/ECM ablation. Either re-tests SP-6 without moving goalposts post-hoc.

## What this does not change

- No postulate upgraded; SP-6 carries no verdict weight and remains untested pending proper instrumentation.
- Descriptive W1 check recorded without verdict weight: coupling delay (75 ms) ≈ 2% of one event cycle — propagation resolves inside a single integrate–sample–evaluate loop at colony scale; α = τ_env/τ_loop ≫ 1 on ecological timescales, with the same direct-τ_env measurement bottleneck as SP-2/P3.
- SP-7 remains untestable until its six figure-level inputs land (`scad_data_search/king_rosette_params.yaml:needed_for_frozen_rules`).
