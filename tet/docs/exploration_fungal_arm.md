# Exploration — Fungal Arm (A4): Measured Streaming Rate + Blocked γ−β

**Date:** 2026-12-30 · **Status:** A4 PARTIAL-DONE. Sources: literature retrieval only (PMC full-text fetches); no sandbox computation added this round.

## What A4 asked for

Per `docs/measurement_asklist.md`: fungal τ_loop(L) slope from cytoplasmic-flow literature (~2 µm/s regime, docs/48 table row), plus first attempt at γ−β for fungi. Honest expectation recorded in advance: "may land INCONCLUSIVE-TOLERANCE-MAP by construction (γ−β likely unextractable)."

## Result 1 — τ_loop half: REFINED with a measured value

Bleichrodt, Vinck, Krijgsheld, van Leeuwen, Dijksterhuis & Wösten 2013 (*Studies in Mycology* 74(1):31–46; PMC3563289) report **PA-GFP streaming at 10–15 µm/s** within vegetative hyphae and aerial structures of *Aspergillus niger*, with directional asymmetry (vegetative→aerial yes, reverse no) and no RNA streaming. docs/48's ~2 µm/s was explicitly labeled "back-of-envelope computations… treat them as scale checks, not measurements" — so this is an upgrade of an estimate-class number to LIT-MEASURED for one species under stated conditions (30 °C minimal medium), not a contradiction.

**Impact on the Phase-3 fungal arm:** transport time at mm scale becomes 2L/v ≈ 130–200 s instead of ~1000 s — still far below hour-scale hyphal environments, so criterion #1 (transport-relevant loop) qualification **survives and strengthens**. Any τ_loop computation for this arm must use the measured v with its species/condition scope; docs/48's number is demoted to superseded-for-this-species.

**Caveats recorded:** single species (*A. niger*); PA-GFP as proxy for bulk cytoplasmic flow; not a universal fungal constant — flag LIT-MEASURED(*A. niger*, 30 °C) wherever consumed.

## Result 2 — γ−β half: BLOCKED, as pre-committed

Searches returned only mechanistic/physiological literature (trehalose fitness reviews, glycogen-synthase regulation in *P. microspora* fruiting bodies and *A. niger*, morphology-engineering tools) — **no published mass-scaling regressions** for fungal storage compounds across body/mycelium size. Same negative shape as cycle 1's yeast/invertebrate search. γ−β for fungi remains unextractable from existing literature; the arm stays dependent on A1-class paired measurement (τ_env/τ_loop with decomposition metadata) or a new allometric dataset.

## Structural note (flagged ASSUMED, excluded from any verdict)

If hyphal diameter is roughly invariant across species while network extent varies, fungal k^n would operate through length rather than unit thickness — consistent in spirit with the particle-brain finding (r_i ≈ 1.09: nesting alone doesn't slow loop time) but **unverified this round** (no citation obtained); recorded as hypothesis only.

## Verdict line

A4 = PARTIAL-DONE: τ_loop half refined to LIT for one species; γ−β half blocked by construction, exactly the pre-committed outcome. Phase-3 central-pair selection unchanged; fungal arm's v input upgraded via dated revision note in `docs/phase3_falsification_design.md`.