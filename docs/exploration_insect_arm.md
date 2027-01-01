# Exploration — Insect Colony Arm (A5): Measured Individual Rhythms, Consensus Timescale Still ASSUMED

**Date:** 2026-12-30 · **Status:** A5 PARTIAL-DONE. Sources: literature retrieval only; no sandbox computation added this round.

## What A5 asked for

Per `docs/measurement_asklist.md`: upgrade Study 7's L1/L2 ASSUMED loop flags toward LIT via dance-consensus/recruitment timescales from published colony-decision studies — pure re-analysis against the frozen anchor structure, no new data or fitting.

## Result 1 — Individual level (L1): measured floor + mechanism, not the anchor itself

McHenry et al. 2025 (*Frontiers in Bee Science* 3:1654032; open access), fully-marked observation hives (~3,000 bees/colony, feeders at 215 m / 315 m, Blacksburg VA, July 2022):

- **Feeder round-trip rhythm: every 3–4 minutes** under ad libitum conditions — reported in McHenry's discussion citing Ohlinger et al. 2022 (secondhand attribution recorded as such). The paper itself warns natural trip durations vary widely with crop-filling, so this is a **floor**, not the loop.
- **Dance-bout temporal structure: steady, not bursty.** Mean burstiness coefficient −0.05 (95% CI −0.12 to 0.015; n=53 bees dancing ≥2×); left-skewed distribution (skewness −0.68). Paper's own caveat: feeder scenario may overstate regularity vs natural foraging.
- **Dyadic information transfer is fast:** recruits matched to dances "in the minutes preceding" each one's first recorded feeder visit (methods) — dance→departure latency of order minutes where measurable.
- **Quantified leaky pipeline (contextual, flagged):** perception range 18–27 mm; followers observe ~8–23 waggle runs depending on study; 75–88% of experienced-forager dance-following reactivates a known site rather than recruiting; 60–80% of bees dispatched to advertised resources fail to find them (citation chain via Riley et al. 2005, paywalled here — recorded secondhand).

**Implication for Study 7's L1 (~2 h ASSUMED):** measured minutes-scale rhythms under rich conditions sit far below the hour-scale anchor → supports the retro-check fork already on record: either different *kinds* of loops or a definitional mismatch with Timescale Coupling's transport-limited τ_loop. Does **not** resolve the fork; sharpens it. No verdict recomputation — anchors stay frozen and cycle-4 uncertainty labels stand.

## Result 2 — Colony level (L2): still ASSUMED, block recorded

- Palmer et al. 2024 (*Communications Biology* 7:1306; open access): recruitment proportions per hive from 2827 decoded dances across 20 hives; landscape dependence R²=0.73 — but the paper explicitly states its dataset "lacks the temporal resolution" for recruitment timing → **proportions, not timescales**.
- McHenry's steady-rhythm result constrains *dyadic* dynamics (minutes) but colony consensus/decision duration (Study 7 L2 ~3 days ASSUMED) is unmeasured in any open-access source reached this round. Quorum-sensing primary literature paywalled: Europe PMC login wall, ResearchGate PDF HTTP 403 — access attempts logged, not evidence of absence.
- **Cycle-10/11 exhaustive probe update:** Bidari et al. 2019 (*R Soc Open Sci* 6:191681; PMC6936270, OA full text obtained) parsed — 72 refs total, 22 matching L2 decision-timescale/consensus keywords saved to `bidari_l2_refs.json`. Paper itself is mechanistic modeling only (β, γ, ρ ∈ [0,20] min⁻¹ are model bounds not measurements); experimental anchors cited at refs [10], [26], [28]. Pais et al. 2013 (*PLoS ONE* 8:e73216; PMC3759446, OA full text obtained) parsed — **zero** quantitative-timescale sentences near decision language across 52 KB plain text, zero refs with extractable PMIDs/DOIs in this XML rendering. Classic consensus-duration literature (Seeley/Visscher house-hunting papers) confirmed paywalled via Europe PMC REST API (`isOpenAccess:N`, `hasPDF:N`). Camazine exact-title and author+keyword probes returned 0 hits. Block now proven exhaustive across multiple independent OA channels, not merely untried.
- **Verdict: L2 flag remains ASSUMED.** Joins the A1-class measurement block list as a distinct entry (colony decision-duration instrument/protocol need). Do not re-attempt these API routes without new credentials or physical-library access.

## Verdict line

A5 = PARTIAL-DONE: L1 gains a measured floor + mechanism with explicit caveats; L2 consensus timescale stays ASSUMED — same partial shape as A4. Phase-3 central-pair selection unchanged. The structural observation worth carrying forward: **both** central-pair arms now have one refined input and one blocked input, which itself should scope how Phase 3 runs — report the measurable half against tolerance maps (the pre-committed INCONCLUSIVE-TOLERANCE-MAP precedent), never pass/fail on ASSUMED flags.