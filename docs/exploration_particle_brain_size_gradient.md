# Exploration — Particle-Brain Size-Gradient Experiment (SPEC, not implemented)

**Date:** 2026-12-30 · **Status:** design spec only. No particle-brain code was modified — that tree is gitignored with a version-control policy decision pending; changes below are *proposals* routed through whoever owns that repo.

## Why this experiment exists

The emergence probe (`results/p3_emergence_probe/REPORT.md`, 8 seeds × 1400 frames, 3098 lineage pairs) found **r_i median ≈ 1.09**: clone-based nesting produces no per-level loop-time slowdown, because clones inherit identical substrate scale — there is no size gradient, so τ_loop = 2L/v + t_s has nothing to scale by kⁿ. That structural finding clarifies what P3/Timescale Coupling actually needs from biology: **a physical size–timescale coupling across levels**, not nesting per se.

This spec designs the simulation that tests whether m_i ≈ 1 is *recoverable when the kⁿ mechanism exists* — i.e., simulating docs/17's premise rather than its consequence (REPORT.md "what would make it decisive", item 2). It is a **mechanism check**, not biological evidence: s_b below is chosen, not measured.

## Grounding in current instrumentation (verified against source this round)

- `TimescaleTracker` (`particle-brain/src/timescales.rs`): `record_lineage(child_slot, parent_slot)`, `compute_m_ratio(&parent_state)`, EMA-smoothed τ_loop/τ_env proxies via `BrainTimescaleState::update(smoothing_alpha)`, JSONL dump per snapshot.
- `lifecycle.tick()` returns clone events `(child_slot, parent_slot)`; slots are recycled after death (`find_free_brain_slot`), so a lineage pair can outlive its parent — the known slot-reuse bias that pushed probe m_i medians upward (~3 vs seed-min ~2).
- `sense_radius: 60.0` is a **global** config constant (config.rs); no per-brain scale or generation field exists anywhere in brain.rs/lifecycle.rs. A size gradient must be introduced as new state, not read from existing fields.

## Proposed changes (two minimal mechanisms)

### Change 1 — Stable brain IDs (kills slot-reuse contamination)
Assign a monotonic u64 ID at slot allocation; never reuse an ID for a recycled slot. Lineage becomes `(child_id, parent_id)`; `TimescaleTracker` keys state by ID with explicit retirement on death. Cost: one Vec<u64> + map change in lifecycle.rs and timescales.rs. This removes the upward m_i bias *and* makes lifetimes censoring-explicit (a pair's data ends when either member dies — record it, don't silently pool).

### Change 2 — Simulated size gradient via lineage depth
Each brain carries a scale factor s_b = k^g where g = clone generation depth and k is the experiment knob (k ∈ {1.5, 2, 3}; k=1 recovers the current probe as control). Two sub-options for making τ_loop actually depend on s_b — pick ONE per run, never both:
- **(a) Transport-lag buffer (preferred):** integrate each brain's signal after a delay of ⌈2·s_b·L₀/v_eff⌉ frames with v_eff fixed. The EMA τ_loop proxy then mechanically inherits the size gradient by construction; honest caveat: this *injects* the coupling rather than letting it emerge, so it tests docs/17's premise arithmetic, not emergent allometry.
- **(b) Scaled interaction radius:** sense_radius_b = s_b · 60.0 (per-brain override of the global constant). τ_env proxy then scales with neighbor-change geometry — closer to "emergent," but confounds transport with environment definition; use only as a sensitivity arm.

## Pre-registered verdict rules (frozen before any run)

With stable IDs + option (a), k ∈ {1.5, 2, 3}, ≥8 seeds each:
- **V-SG-A SUPPORTED** iff median m_i ∈ [0.5, 2] across pooled pairs AND r_i median > 1.5 in every k>1 arm — i.e., the size coupling both slows loop times *and* keeps mismatch near 1.
- **V-SG-B PARTIAL** iff r_i grows with k but m_i stays outside [0.5, 2] — the premise exists but tolerance fails; record which s_b/k combination breaks it (feeds δ_max sensitivity).
- **INCONCLUSIVE** if heavy tails dominate even medians (IQR/median ratio > 10) — then report distribution shape only, per REPORT.md's mean-is-meaningless rule.

Discipline carried over: median/IQR only; short-run × many-seeds design (sandbox OOM-kills runs beyond ~1400–2700 frames regardless of instrumentation); generation depth will cap at ~3–4 levels per run — enough for m_i structure, **not** for n_crit predictions, which stay on the allometry/anchor-table side.

## What this does NOT establish

- Biological τ_env: proxy definitions unchanged (inverse signal-rate EMA; neighbor |Δsignal|).
- Real allometric exponents: s_b is chosen by fiat. A positive result says "kⁿ machinery can produce m_i ≈ 1" — it cannot say biology runs kⁿ.
- The R-A/R-B fork from Phase 2c: untouched by this experiment; τ_env measurement at matched levels remains the deciding data.

## Rollback containment

Spec lives within the program's material only (post-merge: docs/ + formal/timescale_coupling/). If particle-brain changes are ever approved, they land in that repo's own git history with their own revert path — timescale-coupling artifacts here remain additive and deletable without touching anything else.