# Study 11 — Meghrazi & Otto proteome-allocation bridging model × SCAD core object

**Date:** 2026-12-26 · **Source:** Meghrazi M, Otto SP (2026), PLoS Biol 24(10):e3003995, doi:10.1371/journal.pbio.3003995; code deposit Zenodo 10.5281/zenodo.22756291 (Wolfram notebook + PDF — fetched and parsed this session). **Script:** `falsification_studies/study11_a2_proteome_bridging.py` · verdict rules frozen in the docstring before any sweep ran.

## What was done

docs/35 §2.3 proposal 1 asked whether A2's framework can be tested against SCAD's core object without new wet-lab work. The Zenodo deposit contains only model code (no observational dataset), so the testable half is **model-side**: reconstruct their birth-rate model independently, validate it against the paper's own worked example, then check whether its cost-crossover predictions match SCAD's structural claims.

**Model reconstruction validated exactly:** `b(φB) = φB·εB / (1 + (φB·εB − D)/(εP·φP − SM + cD)) − D` with provisioning fraction φP = 1−φB−φS; at the paper's worked example {εP=1.1, εB=10, φS=0.1, c=1, D=2, SM=0.1} my solver returns **φB\* = 0.422233** vs their printed 0.422233 (6 decimals).

## Verdicts (frozen rules)

| Prediction | Rule | Result |
| :--- | :--- | :--: |
| **P1** food quality ↑ → structural-trait cost ↑, energy-trait cost ↓ | slope signs + ≥80% step-consistency in both D settings | ✅ **SUPPORTED** (+0.0178/+0.0171 for I; −0.0045/−0.0016 for II; 100%/92% consistency) |
| **P2** energy-trait cost ≫ when provisioning limits growth | cost_II(low εP) > 2×cost_II(high εP) | ❌ NOT OBSERVED (spread ~1.5×, monotone decrease in both settings — direction right, magnitude short of the frozen bar) |
| **P3** linear cost scaling at low D; nonlinear returns at large D | doubling ratio ∈[1.8,2.2] at D=0.01 and outside it at D=2 | ❌ NOT OBSERVED as pre-registered (ratios 2.00 vs 1.98 — both in-band) |
| **Overall** | ≥2 held → STRUCTURAL SUPPORT; 1 → PARTIAL | **PARTIAL** |

## Post-hoc sensitivity (clearly labeled, not part of the frozen verdict)

- P3's *mechanism* is real but needs bigger shifts: trait-II doubling ratios at high D go 1.98 (δ=0.05) → 1.77 (δ=0.25) → strongly nonlinear (δ=0.5), while low-D stays exactly linear (2.000). My pre-registered δ range was simply too small to expose curvature — consistent with their Fig 4c, which sweeps allocation over a wider range.
- P2's direction is confirmed everywhere cost_II is finite: it decreases monotonically with food quality in both settings (lowD 0.032→0.021; highD 0.0215→0.0182), i.e., energy-allocation traits are cheapest when provisioning is fast — their claim, at ~1.5× rather than >2× magnitude in this parameterization.
- **Supply wall demonstrated:** with heavy structural fraction + poor food quality (εP=0.3, φS=0.6, SM=0.5), net supply N ≤ 0 and no allocation sustains growth (b_opt undefined) — a clean model-scale analog of SCAD's α<1 freeze / W1 channel closure: when provisioning cannot cover maintenance + overhead, the loop stops regardless of how cleverly resources are allocated.

## SCAD mapping (structural correspondence)

| Meghrazi & Otto | SCAD construct |
| :--- | :--- |
| Net substrate supply N = εP·φP − SM + cD; N≤0 → no growth | Provisioning budget; α<1 freeze semantics (docs/17 W1) |
| Optimal φB\* balancing two rate-limiting pathways; "the less efficient pathway remains more limiting" (their eq 4) | Allocation at F_complete argmax under joint constraints; docs/17's walls are the failure modes when one constraint dominates |
| Cost crossover: trait-cost ranking inverts along food quality | Same *architecture* as docs/07's λ\* metabolic crossover — a benefit-differential-over-constraint-slack ratio that flips mechanism rankings across an environmental axis. Different functional forms; structural analogy only, not numerical identity |
| Return on investment R (harmonic-mean-like of the two efficiencies) | Analog of U_net curvature terms in Theorem I's stability window |

## Honest limits

- Parameter grids are mine (centered on the paper's fully-specified worked example + a Fig-4-like low-D setting); the paper's exact Fig-4 reference values were not recoverable from the deposit. Sign patterns held across both settings, which is the robustness argument.
- Proposal 1's original ask — "do *observed* allocations sit at argmax predictions out-of-sample?" — remains open: no observational dataset is deposited (code only). This study covers the model-side half; the data-side half needs their growth-law compilations or a proteome-allocation cohort.
- Verdict discipline: overall PARTIAL per frozen rules. P1's independent reproduction is the load-bearing result for citing this entry as *structural* support, not confirmation of SCAD-specific predictions.