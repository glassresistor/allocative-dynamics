# Consolidated Measurement Ask-List (what would actually move Timescale Coupling)

**Date:** 2026-12-30 · **Status:** synthesis of Phases 1–3 + cycle-2 explorations. Every item below is something a *computational or literature* round could not produce; all are measurement/digitization asks. Provenance discipline applies to each: LIT / ASSUMED / SIM flags required, σ_log recorded per entry.

## The one-sentence version

Three independent routes (Phase 1 discriminator NO, Phase 2c R-A fork, Study 13b non-discrimination) terminate at the same missing data: **paired τ_env/τ_loop with decomposition metadata at matched hierarchy levels**. Everything else is downstream of that.

## Prioritized asks

### A1. Paired τ_env/τ_loop at matched levels — THE decisive measurement
- **Resolves:** R-A vs R-B fork (Phase 2c); M1-vs-M2 discrimination (Phase 1); whether co-scaling emerges or nesting breaks down (Phase 3 central verdict).
- **Spec inherited, not new:** adjacent-level ratios must resolve better than ~2× (Study 7 tolerance-map spec); per-entry σ_log ≤ ~0.2 preferred (~×1.4) to reach the ±0.28 log-ratio resolution docs/17 needs.
- **Critical metadata field (new requirement from Phase 2c):** for each τ_env entry, record *what it tracks* — internal-buffer depletion vs external resource phenology. That single column decides the fork; without it a positive/negative result is uninterpretable between R-A and R-B.
- **Existing leads:** Murray et al. cortical r_i proxies (loop side exists; env half missing); OUTREACH_DRAFT.md emails 1–2 already ask for exactly this pairing in fly/cerebellar systems — Timescale Coupling adds the metadata-column requirement to those asks.

### A2. Per-cell τ_loop decomposition: transport vs integration components
- **Resolves:** R-A′ (effective-L reformulation) vs R-B′ (scale-dependent t_s) fork from Phase 2d; makes the dwell budget testable where it was shown inapplicable.
- **Closest existing proxy:** docs/36's constant activation lag across depletion rates (already suggests integration-dominated for yeast GAL — formalize as a decomposition protocol, not a new experiment).
- **Why literature-first works here:** optical-trapping / single-cell time-lapse datasets exist; the ask is re-analysis with an explicit two-component model.

### A3. Digitization pass: PNAS 2012 E. coli adaptation-time distributions — ✅ DONE (cycle 6, 2026-12-30)
- **Outcome:** full text retrieved via PMC3382544 (Min, Mears, Golding & Chemla, PNAS 109(25):9869–9874). Extracted: step-up adaptation ~15 s to >4 min across 1–1000 µM L-aspartate jumps; step-down saturates at ~15 s (invariant over two orders of magnitude); between-cell-pair CV = 0.189 ± 0.006 (496 pairs).
- **Applied:** S2 band in `pt2_dwell_check.py` upgraded ASSUMED (5–300 s) → LIT-MEASURED (15–240 s, upper end a conservative lower bound of ">4 min"). Verdict unchanged: VIOLATED at every k — the upgrade strengthened rather than overturned Phase 2d's conclusion.

### A4. Hyphal arm extraction (Phase 3 central pair #1) — ◐ PARTIAL-DONE (cycle 7, 2026-12-30)
- **τ_loop half — refined:** measured PA-GFP streaming at 10–15 µm/s in *A. niger* vegetative hyphae + aerial structures (Bleichrodt et al. 2013, PMC3563289) upgrades docs/48's ~2 µm/s back-of-envelope estimate to LIT-MEASURED (*A. niger*, 30 °C scope). See `docs/exploration_fungal_arm.md`; Phase-3 taxa table annotated via cycle-7 revision note.
- **γ−β half — blocked as pre-committed:** searches found only mechanistic literature (trehalose/glycogen regulation), no mass-scaling regressions for fungal storage compounds → INCONCLUSIVE by construction; remains dependent on A1-class paired measurement or a new allometric dataset.

### A5. Insect colony digitization (Phase 3 central pair #2) — ◐ PARTIAL-DONE (cycle 8, 2026-12-30)
- **L1 half — refined with measured floor:** feeder round-trip rhythm every 3–4 min under ad libitum conditions; steady dance bouts (burstiness −0.05, CI −0.12 to 0.015); dyadic transfer on order of minutes (McHenry et al. 2025, Front Bee Sci 3:1654032). Brackets Study 7's ~2 h ASSUMED anchor from below under rich conditions; sharpens the retro-check fork without resolving it. See `docs/exploration_insect_arm.md`.
- **L2 half — still ASSUMED, exhaustively probed (cycle 10–11):** colony consensus/decision duration unmeasured in open sources reached. Palmer et al. 2024 explicitly lacks temporal resolution; Bidari 2019 + Pais 2013 OA full texts obtained and parsed — both model-only with zero measured timescale anchors (see `docs/exploration_insect_arm.md` Result 2 for probe log). Classic Seeley/Visscher house-hunting literature confirmed paywalled via Europe PMC REST API. Joins the A1-class measurement block list as a distinct entry; do not re-attempt logged channels without new access.

### A6. Kolokotrones mammalian local β verification — DEPRIORITIZED, explicitly; exhaustively blocked (cycle 10)
- **Status this round:** blocked in-sandbox across four independent channels, all logged: direct PDF mirror 404 ×2; Semantic Scholar HTML unreadable; citation searches empty. Cycle-10 retry added two new routes, both exhausted: Wayback Machine snapshot of the UVM PDF returns an identical 1867-byte HTML wrapper under both normal and `id_` raw-resource URL variants (archive captured an error page, not the paper); Europe PMC REST confirms PMID 20360740 `isOpenAccess:N`, `inPMC:N`, `hasPDF:N`. Semantic Scholar *citation-graph API* (programmatic JSON) returned 15 citing papers with abstracts intact — zero report Kolokotrones local-β/curvature numbers. Logged in `docs/exploration_curvature_and_alternatives.md`.
- **Consequence for future cycles:** do not re-attempt these four channels without new access credentials or a physical-library scan; the block is now proven exhaustive rather than merely untried.
- **Why low priority:** the k=2 curvature rescue dies at k≥5 regardless of β_local's value — δ_max(5)=0.058 vs window width 0.016 is already disjoint. Only becomes load-bearing if a taxon's nesting implies k≤2 *and* Phase 3 lands INCONCLUSIVE; revisit then, not before.

## What we will NOT ask for (scope discipline)

- No new wet-lab experiments — founding memo rule: existing assets first; A1–A5 are all re-analysis or collaboration asks.
- No category-theoretic/sheaf artifacts unless tied to a column above (GLN Phase B lesson, pre-registration §3).
- No fitting of any kind against these datasets until verdict rules execute — thresholds (δ_max, ρ_max, n_crit) are frozen in Phases 2b–3 and inherit docs/17 tolerances rather than adding constants.

## Rollback note

This doc is additive within the program's material (post-merge: docs/ + formal/timescale_coupling/). If timescale coupling is rejected, the ask-list's only external footprint would be the metadata-column addition proposed for OUTREACH_DRAFT.md emails — which lives in the corpus repo and can be declined there independently.