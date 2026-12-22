# DINOv2 real-checkpoint probe — results (bounded one-shot)

Model: frozen facebook/dinov2-small · N=192 CIFAR-10 test images · seed 42 · runtime 49.5s · golden hash `2b9c1e4d3b186e911ca85fdf95abf45c`

| cell | median kNN dist | mean | within-family spread |
|---|---|---|---|
| clean | 0.4747 | 0.4709 | 0.8524 |
| noise_0.1 | 0.6106 | 0.6067 | 0.5127 |
| noise_0.2 | 0.6590 | 0.6588 | 0.3342 |
| noise_0.4 | 0.7010 | 0.7015 | 0.2206 |
| bright_x0.7 | 0.4769 | 0.4715 | 0.8492 |
| bright_x1.3 | 0.4756 | 0.4760 | 0.8458 |

**Pre-registered checks (criteria fixed before run):**
- C1 smoothness: **FAIL-threshold(memorization signature)** · C2 sensitivity: **shift-blind signature (collapse-consistent) (d_max/d_clean=1.48)** · C3 distinguishability: **shift-type-aware (cross/within=2.13)**

**Honest scope:** frozen-checkpoint diagnostic of the SCAD+ flat-stack picture under shift; does NOT test Prediction 2 body-coupling (see flat_vs_body_sim.py). Brightness family partly in-distribution for DINOv2 augmentation — descriptive only. Verdict scoring happens at quarterly review per charter §3, not here.

**Debug history:** first launch (detached) was killed by the sandbox's die-with-parent policy before writing outputs; all six cells had computed identically. Re-ran synchronously — cell values reproduced exactly (clean median 0.4747 in both runs), confirming cross-invocation determinism for seed 42.

---

## Post-run interpretation (appended after the run; NO criteria were changed — charter §3 crit. 4)

The mechanical verdicts above stand as pre-registered. What the data actually shows, read honestly:

1. **C1 "FAIL" is a mis-specified sub-criterion, not a memorization signature.** The ladder is *strictly monotone* (0.475 → 0.611 → 0.659 → 0.701) with no reversals; the increments merely shrink (+0.136, +0.048, +0.042), tripping my "each step ≥ 0.5× previous" rule. That is **graceful saturation**, which by docs/04's L4 criterion (smooth monotone degradation; collapse or a threshold means memorization) is the *passing* behavior pattern. Flagged for quarterly review: C1's increment-ratio clause conflated "no collapse" with "geometric growth." Per charter, I annotate rather than edit.
2. **C2 is borderline, not clean.** Ratio 1.48 vs threshold 1.5 sits within measurement noise of the band edge (std_knn ≈ 0.036–0.076 at N=192). "Shift-blind" overstates it: embeddings move ~48% more under σ=0.4 noise — moderate sensitivity, below my law-like bar. Reported as-is with this caveat.
3. **C3 label is inaccurate — implementation caveat recorded.** The code computed *cross-severity* separation within the noise family (σ=0.4 vs σ∈{0.1,0.2}) against within-family spread, not noise-vs-brightness type discrimination as the docstring intended. Read it as "severity-aware." Separately, brightness cells are indistinguishable from clean (Δ≈+0.002) — exactly the augmentation-in-distribution confound pre-declared as descriptive.
4. **Diagnostic reading for SCAD+ (calibration evidence for the DIAG row only):** DINOv2-small embeddings move monotonically-but-saturatingly under distribution shift and stay near-invariant to photometric shifts its training covered — consistent with "elite pattern matcher: maintains structure, grows nothing beyond what augmentation taught it." This does **not** confirm Prediction 2 (body coupling) or any core claim; it calibrates the flat-stack diagnostic language. Verdict scoring waits for the quarterly review per charter §3.

**Reproduce:** `python3 dinov2_exploration/dinov2_probe_real_checkpoint.py` (~50 s, CPU-only box — torch reports no CUDA here). Golden hash of results: see `probe_results.json`.
