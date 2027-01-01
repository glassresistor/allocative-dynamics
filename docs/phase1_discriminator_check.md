# Phase 1 — Discriminator Check (M1 vs M2)

**Date:** 2026-12-30 · **Reproduce:** `python3 formal/timescale_coupling/scripts/seed_anchor_table.py && python3 formal/timescale_coupling/scripts/discriminator_check.py`

## Question

Per pre-registration §4.1: can the seeded anchor table distinguish **M1** (independent per-level ratio jitter, docs/17 Study 2) from **M2** (coupled/coarse-grained tracking)? If not, that falsifies the strongest form of Timescale Coupling and redirects effort.

## Method

No fitting. Pure precision arithmetic against frozen specs:
- Target: resolve per-level log-ratio error to **±0.28** so W1 failure probability stays <5% at α₀=5 under M1 (docs/17, Study 2 MC).
- Since m_i = s_i/r_i and logs add in quadrature for independent log-normals: σ_log(m) ≤ 0.28 requires **σ_log(τ) ≤ 0.198 per anchor** (~×1.4 multiplicative), versus the half-decade default (σ ≈ 1.15, ~×3.16).

## Result (computed, not asserted)

| Quantity | Value |
|---|---|
| Rows with absolute τ_loop & τ_env | 4 (all Study-7 anchors) |
| Of those, precise enough for ±0.28 on log m | **0 / 4** |
| Implied σ_log(m) from current anchor uncertainty | ~1.63 per pair — **~5.8× the tolerance** |
| Rows with no absolute τ at all (ratio-only or sim) | 2 (`murray_cortical`, `pb_probe_pooled`) |

**VERDICT: NO.** The table cannot discriminate M1 from M2.

## What this means (honest reading)

This is the pre-registered failure branch, and it fires cleanly:

1. **The strongest form of Timescale Coupling is already falsified-as-stated**: α-invariance derived purely from co-scaling cannot be *tested* on current data, because τ_env at matched hierarchy levels has never been measured (the gap P3_MEASUREMENT_PLAN Option A identified independently). No amount of derivation fixes a missing column.
2. **Where effort goes next** is exactly what the founding memo said: τ_env measurement infrastructure — researcher collaboration for paired τ_loop/τ_env at matched levels, autocorrelation-based estimators as a second method against particle-brain EMA proxies (REPORT.md "what would make it decisive", item 3), and stable brain IDs to kill slot-reuse bias.
3. **Precision target is now quantitative**: any new anchor needs σ_log ≤ ~0.2 per τ entry (~×1.4, i.e., better than a quarter-decade). That converts docs/17's "designated measurement" from aspiration into an instrument spec Timescale Coupling can be held to.
4. **The structural hint survives the failure**: `pb_probe_pooled` (r_i median ≈ 1.09) shows clone nesting produces no loop-time slowdown absent a size gradient — so whatever derivation comes next must run through L/v/P coupling, not nesting per se. Timescale Coupling's core claim is *strengthened* in emphasis by this negative result even though its strongest form lost the test.

## Status discipline note

Per corpus rules (Study 7 iteration-log rule), this negative verdict is logged at the same status as a positive one: computed before execution, frozen thresholds untouched, no post-hoc relaxation. The Phase-2 derivation proceeds only as *hypothesis generation* — it cannot claim empirical support from this table.
