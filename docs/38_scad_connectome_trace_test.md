# Connectome-Calibrated Trace Propagation — Does Wiring Regularity Matter for Path Credit?
### Shortlist item 2 of docs/35, executed (Dec 2026). Companion: `formal/scad_connectome_trace_test.py` → `results/models/connectome_trace_test.{json,png}`

*Source paper: "Energy-efficient information processing and eligibility-trace plasticity in the Drosophila optic lobe connectome", Sci Rep 2026, doi:10.1038/s41598-026-52140-3 (parsed text in `scad_data_search/analysis2/connectome.html`; quantitative content already summarized in docs/37 Entry 2). Theory side: docs/09 (traveling trace), docs/20 P2 (parent = child average + inter-child correction).*

---

## 1. What was asked, and what this is not

docs/35 §3 shortlist item 2: *"Extract their symmetry-compression numbers as estimates of inter-child-correction strength; test against docs/09's trace-propagation predictions."*

**Scope label (read first):** this is a model-class simulation parameterized by the paper's published summary statistics — **not** an analysis of the FlyWire connectome itself. The raw connectome download is out of sandbox scope, and the paper reports type-level compression only, not per-site coupling distributions; the (pooling fraction s, jitter) mapping used here is a stated calibration assumption, frozen in the script header before any run.

**Published inputs used:** description-length compression by cell-type symmetries 9–16%; held-out Poisson NLL 0.0742±0.0003 (type-SBM M2) vs 0.1318±0.0002 bits/dyad (independent-edge M0); E-prop best objective at ~186 forward passes with energy proxy → ~0.40, REINFORCE ~509 passes near initial energy; objective J = I_lb − λE_tot.

---

## 2. Results

### T1 — propagation fidelity under heterogeneity: **PASS**

docs/09 §2 claims the peak advances exactly one site per substep (r = β/(1+ν) sets envelope decay, not speed). On lattices whose coupling pooling spans s ∈ {0, 0.09, 0.16, 0.5} — including both published compression levels — median advance is **+1.000 site/substep at every level**, mass decays monotonically in all seeds (32 per cell). Wave mechanics are robust to wiring heterogeneity calibrated at the connectome's regularity range.

### T2 — regularity → path credit under retargeting: **INCONCLUSIVE-no-signal**

Two-phase gated learning with digital-twin semantics (M persists across cycles; goal switches 48 → 20): during phase B, gate firing beyond GOAL_B + travel band can only come from stale traces of the old path. Measured stale-firing rate S:

| κ̄ | s=0 | s=0.09 | s=0.16 (published) | s=0.5 |
| :-- | :-- | :-- | :-- | :-- |
| 0.05 | 1.8e-4 | 2.0e-4 | 2.5e-4 | 2.7e-4 |
| 0.10 | 2.5e-4 | 1.6e-4 | 2.4e-4 | 2.2e-4 |
| 0.25 (twin control) | 3.0e-4 | 2.0e-4 | 3.0e-4 | 2.7e-4 |

Every cell sits **two to three orders of magnitude below** any misallocation bar (S_low = 0.02, S_min_effect = 0.01). Two readings, both honest:

1. **docs/09's "old tag has already faded" holds a fortiori in model class.** At twin-class decay rates traces fall >50× within one cycle's propagation window; stale credit never becomes measurable even at ν̄ = 0.05 (five times slower than committed).
2. **Regularity modulation is unmeasurable here** — the ordering of S across pooling levels flips sign between decay levels (ρ = +1.0 at ν̄=0.05, −0.4 at ν̄=0.10/0.25) at magnitudes far below the effect-size floor. The v3 pre-registered rule initially fired FALSIFIED on a noise-level ordering; that was caught and fixed with an explicit magnitude guard (v4 iteration log in the script header) **before** any external use of these numbers.

### T2b — measurable-stale-credit boundary: outside explored range

S stays < 3e-4 across ν̄ ∈ {0.05, 0.10, 0.25} at both pooling levels; the committed twin regime (β=0.7, ν̄=0.25) is trivially in the low-S region because everything tested is. A boundary would require much slower decay or a higher gate threshold — i.e., this effect is not where SCAD's load-bearing claims live.

### T3 — E-prop consistency: qualitative only

Their ~186-pass best objective vs REINFORCE ~509 (2.74× efficiency advantage) under cost-inside-the-loop J = I − λE is a published instance of trace-gated local credit winning under budgeted noisy feedback — directionally consistent with docs/09 §3's locality argument and docs/37 Entry 2's structural SUPPORTED verdict. No numeric mapping between pass counts and lattice substeps is claimed or possible.

---

## 3. Verdict table (docs/37 discipline)

| Claim tested | Status | Key number |
| :-- | :--: | :-- |
| docs/09 wave mechanics robust to connectome-calibrated heterogeneity | **PASS** | +1.000 site/substep at all s incl. published range |
| docs/09 "old tag has already faded" (retargeting) | **SUPPORTED a fortiori** | S ≤ 3e-4 ≪ 0.02 bar, even at ν̄=0.05 |
| Wiring regularity modulates path credit at twin-class decay | **INCONCLUSIVE-no-signal** | ordering flips sign across decay levels at noise magnitudes |
| E-prop efficiency advantage consistent with local-credit theory | **DIRECTIONAL (qualitative)** | 2.74× pass-count ratio; no numeric mapping |

**Failure modes stated inline:** calibration assumption on per-site couplings; single-lattice geometry (no branching — sibling leakage untested); S metric measures gate firing, not downstream task performance.

---

## 4. What this changes in the corpus

- docs/37 Entry 2's "candidate ν-analog" language for idiosyncratic wiring: **not promoted**. Heterogeneity at published compression levels produces no measurable credit misallocation at twin-class decay rates; the ν-analog question stays open pending wet-lab β/ν measurements (docs/30 ask).
- No edits to docs/09 or docs/20 — nothing here contradicts them; T1 confirms their mechanics, T2 confirms their fading claim more strongly than tested.

Reproduce: `python3 formal/scad_connectome_trace_test.py` (deterministic seeds 42/43/44 per section).
