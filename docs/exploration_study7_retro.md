# Exploration — Study 7 Anchors, Retroactively Checked Against Timescale Coupling Monotonicity

**Date:** 2026-12-30 · **Status:** exploration on existing frozen data only. Reproduce: `python3 formal/timescale_coupling/scripts/study7_retro_check.py` → saved output in `formal/timescale_coupling/data/study7_retro_results.txt`. No new data, no fitting — arithmetic on Study 7's ANCHORS via the same corpus import path as `seed_anchor_table.py`. **Cycle-4 revision (same day):** every point-estimate label below was stress-tested under Study 7's own half-decade anchor noise (MC, N=20k, fixed seed); two labels were downgraded and one corrected — see "Uncertainty propagation" section. Corrections are logged here rather than silently edited.

## Why this check exists

Founding memo criterion #5: a successor theory should "beat SCAD on data already available." Timescale Coupling derives τ_loop ≈ 2L/v + t_s with transport time *growing* in size — so any size-ordered nesting chain must show r_i > 1 at every adjacent pair. Study 7's frozen anchors (yeast → insect → colony) are the only existing cross-scale chain; check them.

## Result

| Pair | r_i = τ_loop ratio | s_i | m_i | \|log m\| vs 0.28 | Monotonicity |
|---|---|---|---|---|---|
| L0 yeast → L1 insect | **0.667** | 3.00 | **4.50** | **1.504 — FAIL** | **VIOLATION** (loop time *decreases* going up) |
| L1 insect → L2 colony | 36.0 | 30.0 | 0.833 | 0.182 — within tolerance | OK |

*Labels above are point estimates only; cycle-4 uncertainty propagation revises two of them (see below).* 

Two findings, one of which is a cross-validation:

1. **Independent reproduction.** The L0→L1 pair's m_i = 4.5 / \|log m\| = 1.504 matches the mismatch Study 7's iteration log flagged ("median had been computed as element n//2 — true median ~0.84"). Two independently written scripts, same frozen anchors, same number: the corpus asset and Timescale Coupling's reading of it agree.
2. **The violation is a point estimate — downgraded to indeterminate (cycle-4 correction).** r_i = 0.667 < 1 means τ_loop *shrinks* from yeast (~3 h) to insect (~2 h). Under any co-scaling law where transport grows with L, that is backwards — so the hypothesis fork survives: either (a) the chain is not a size-ordered nesting hierarchy of the same operator at all (a yeast metabolic cycle and an individual foraging trip are different *kinds* of loops), or (b) one anchor's τ_loop definition is inconsistent with Timescale Coupling's. But under Study 7's own half-decade anchor noise, P(r_i < 1) = 0.594 — the middle zone of the frozen interpretation rule — so "structural violation" cannot be claimed on these anchors; it is indeterminate at anchor resolution. The original cycle-3 wording overstated this and is corrected here per iteration-log discipline.

## Uncertainty propagation (cycle-4 addition)

Study 7's anchors carry half-decade log-normal uncertainty (σ = ln10/2); its own verdict was INCONCLUSIVE-TOLERANCE-MAP. Propagating that noise through the retro check (N=20,000, seed 20261230; saved in `formal/timescale_coupling/data/study7_retro_results.txt`) and applying the frozen interpretation rule — robust iff supporting-event probability > ~0.9; inverted/downgraded if < ~0.1; middle zone → indeterminate:

| Claim (cycle-3 label) | MC probability of supporting event | Cycle-4 status |
|---|---|---|
| L0→L1 mismatch FAIL (\|log m\| > 0.28) | P = 0.92 | **ROBUST — stands** |
| L0→L1 monotonicity VIOLATION (r_i < 1) | P = 0.594 | **INDETERMINATE at anchor resolution** |
| L1→L2 within tolerance (\|log m\| ≤ 0.28) | P(pass) = 0.093 | **CORRECTED — withdrawn as fragile**: fails in ~91% of draws under anchor noise; cycle-3's "passes cleanly" was luck of the point estimate |
| L1→L2 monotonicity OK (r_i > 1) | P = 0.987 | **ROBUST — stands** |

MC medians \|log m\| ≈ 1.9 / 1.5 independently reinforce Study 7's INCONCLUSIVE verdict: at anchor resolution, *neither* pair reliably satisfies cancellation (tolerance is 0.28). The corrected picture is more honest and more useful — these anchors cannot settle P3-type questions in either direction, consistent with Phase-1's discriminator NO and Study 13b's non-discrimination result.

## Consequence for the frozen Phase-3 design (amendment recorded there)

Taxa selection criterion #2 must additionally require **size ordering of τ_loop across the chain** — otherwise a central pair could reproduce this artifact and its verdict would be uninterpretable between Timescale Coupling-failure and level-definition-artifact. Cycle-4 MC strengthens the case for this clause: point estimates on these anchors flip tolerance labels under their own uncertainty (L1→L2 passes at point estimate but fails in ~91% of noise draws), which is precisely the verdict-flip failure mode the size-ordering requirement prevents. The mycelium+insect central pair is at risk here: hypha→mycelium is size-ordered, but if any arm's "levels" mix loop *kinds*, the same confound applies.

## Honest bottom line

This does not falsify Timescale Coupling, and cycle 4 corrected it further: what survives stress-testing is narrower than originally claimed. Robust after MC: (i) independent reproduction of Study 7's flagged L0→L1 mismatch (P = 0.92); (ii) demonstration that point-estimate labels on these anchors flip under their own uncertainty — which justifies the Phase-3 size-ordering clause as artifact-risk prevention regardless of whether Study 7 specifically violated it; (iii) independent reinforcement of Study 7's INCONCLUSIVE verdict via MC medians (~1.5–1.9 vs tolerance 0.28). The "beats SCAD on available data" claim is hereby **downgraded**: the retro check produced no new confirmed constraint, but a sharpened account of why anchor-resolution data cannot settle P3-type questions — consistent with Phase-1's discriminator NO and Study 13b. That negative-space result is itself worth logging.

Rollback discipline (as of authoring, pre-merge): additive doc + script inside the then-standalone program directory only; Study 7's frozen ANCHORS imported read-only, never modified.