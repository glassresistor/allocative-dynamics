# P3 Emergence Probe — does self-similar timescale structure emerge from nesting alone?

**Date:** 2026-12-26 · **Type:** internal proof-of-concept (P3_MEASUREMENT_PLAN Option B, step 4) · **Verdict: INCONCLUSIVE-TOWARD-NOT-EMERGENT under this proxy — with a structural finding worth more than the number**

## What was run

Completed the particle-brain timescale instrumentation that P3_MEASUREMENT_PLAN listed as unfinished:

1. `lifecycle.tick()` now returns clone events `(child_slot, parent_slot)`; sim records them into the tracker (was a placeholder).
2. τ_env proxy now uses true frame-to-frame neighbor signal deltas (was a crude same-signal stand-in); neighbors populated from actual pairwise distances within `sense_radius` (was an empty vec).
3. JSONL snapshot serialization (`dump_jsonl`) with per-slot proxies and per-pair r_i/s_i/m_i.
4. Batch runs: 8 seeds × 1400 frames, config in this directory (`p3_batch.json`: 8 brains + 20 clone pool, lifecycle every 30 frames). Analysis: `p3_emergence_analysis.py` → `summary.json`. Source lives in the gitignored `particle-brain/` tree (git policy decision pending — see plan Option a/b/c).

## Results (3098 lineage pairs pooled)

| Statistic | m_i = s_i/r_i | r_i (loop ratio) | s_i (env ratio) |
| :--- | :---: | :---: | :---: |
| median | **3.00** | **1.09** | 2.92 |
| IQR [q1, q3] | [0.59, 19.1] | [0.28, 5.2] | [1.00, 21.8] |
| per-seed medians | 2.0 – 5.6 (all 8 seeds) | — | — |

Against the docs/17 / Study-7 tolerance spec (P3 ratios must resolve better than ~2×):
the pooled median (~3) sits **outside** it, but inside a band fully explainable by known instrumentation biases below; one seed lands at ≈2.0.

## The structural finding (read this first)

**r_i median ≈ 1.09: clone-based nesting produces NO systematic per-level loop-time slowdown.** Clones inherit the same substrate scale — there is no size gradient, so L and v cannot differ between parent and child, and τ_loop = 2L/v + t_s has nothing to scale by kⁿ. This clarifies what P3 actually needs from biology: **a physical size–timescale coupling across levels**, not nesting per se. Nesting alone (however implemented) leaves loop times flat; the kⁿ in docs/17 must come from L growth, which a genome-copy synthetic system structurally cannot produce.

## Honest caveats (why "inconclusive", not "refuted")

- **Slot reuse contaminates parent links.** Brain slots are recycled after death (`find_free_brain_slot`), so a lineage pair can outlive its parent; later snapshots compare the child against an unrelated slot occupant. Biases m_i upward in expectation — consistent with median 3 vs seed-min 2.
- **Heavy tails by construction.** τ proxies are 1/EMA-of-rate; quiet brains → near-infinite τ (max m_i ≈ 3×10⁵). Medians/IQR only; means are meaningless here (pooled mean 748).
- **Proxy definitions, not biology.** τ_loop = inverse signal-rate EMA; τ_env = neighbor |Δsignal|. Neither is a measured integration window.
- **Environment:** runs are capped at ~1400 frames because the sandbox OOM-kills longer particle-brain runs (reproduced with measurement disabled — pre-existing sim memory behavior, not instrumentation).

## What would make this decisive

1. Stable brain IDs (no slot reuse) so lineage pairs stay valid for their lifetime.
2. A size-gradient nesting experiment: child units on a larger substrate (bigger L → longer τ_loop), testing whether m_i ≈ 1 is recoverable when the kⁿ mechanism actually exists — i.e., simulating docs/17's premise rather than its consequence.
3. Independent τ measurements (autocorrelation-based, as in Murray et al.) to validate the EMA proxies against a second estimator.

## Status discipline

No ledger entry: this is internal instrumentation characterization, not external evidence (docs/37 scope). It updates P3_MEASUREMENT_PLAN step 4 and docs/17's P3-progress note only.