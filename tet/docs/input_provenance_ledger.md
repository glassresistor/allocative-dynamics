# Input Provenance Ledger — Phase-3 Pre-Execution Screening Artifact

**Date:** 2026-12-30 · **Purpose:** single table mapping every quantitative input feeding a frozen TETC verdict or threshold to its current evidence flag, source pointer, and upgrade cycle. Exists because cycles 6–8 upgraded flags across scattered docs, and `docs/phase3_falsification_design.md` requires central-pair screening before execution — this ledger is that gate's checklist.

**Provenance discipline:** exact values live in the cited canonical docs; this table records *flag status* only. Nothing here re-derives or overrides a frozen verdict — cycle-4 uncertainty labels and Phase 2b–3 thresholds stand as written.

| Quantity | Current flag | Canonical source (detail lives there) | Last upgrade / feeds |
|---|---|---|---|
| t (transport-timescale exponent, WBE family) | LIT-MEASURED (literature regressions; heart-period proxy caveat recorded) | `docs/phase2b_metabolic_link.md` §1 | Cycle 2b grounding → identity γ−β = t |
| β (size-local effective mass exponent) | LIT-MEASURED with curvature caveat | `docs/phase2b_metabolic_link.md`; Kolokotrones verification A6 **deprioritized** — revisit only if a taxon implies k≤2 AND Phase 3 lands INCONCLUSIVE | Identity input |
| γ (mammalian fat-reserve exponent) | LIT-MEASURED (1.195 ± 0.025); identity FAILS under S/P operationalization at central values → R-A/R-B fork open, fallback trigger pre-registered | `docs/phase2c_gamma_extraction.md` + `scripts/gamma_verdict.py`; cycle-2c commit e39348c | Fork status gates any "identity confirmed" claim |
| γ−β (fungi / invertebrates / yeast) | **BLOCKED** — no published mass-scaling regressions found (searches logged); pre-committed INCONCLUSIVE-TOLERANCE-MAP outcome, not failure | `docs/exploration_fungal_arm.md` §Result 2; cycle-1 negative result | Phase 3 fungal arm γ−β column |
| δ_max(k), ρ_max, n_crit thresholds | FROZEN — inherit docs/17 tolerances (±0.28); no new constants added | `docs/phase2b_metabolic_link.md`; `scripts/metabolic_link.py` | P-T2 / P-T3 verdict rules |
| S2 E. coli dwell band | **UPGRADED** ASSUMED(5–300 s) → LIT-MEASURED(15–240 s, step-up measurements extend conservatively to ">4 min") — Min et al. PNAS 2012 / PMC3382544; verdict VIOLATED at every k unchanged | `docs/measurement_asklist.md` A3; cycle-6 commit 53caf56 | Dwell-budget test system S2 |
| Fungal cytoplasmic streaming v | **UPGRADED** estimate(~2 µm/s, docs/48) → LIT-MEASURED(10–15 µm/s, *A. niger* 30 °C scope) — Bleichrodt et al. 2013 / PMC3563289; criterion #1 qualification strengthened | `docs/exploration_fungal_arm.md`; Phase-3 cycle-7 revision note | Fungal arm τ_loop inputs |
| Insect L1 (individual foraging rhythm) | **PARTIAL UPGRADE** — measured floors: round-trip 3–4 min ad libitum, burstiness −0.05 CI(−0.12, 0.015), dyadic transfer minutes-scale (McHenry et al. 2025); brackets Study 7's ~2 h ASSUMED anchor from below; sharpens retro-check fork without resolving it | `docs/exploration_insect_arm.md`; Phase-3 cycle-8 revision note | Insect arm L1 inputs |
| Insect L2 (colony consensus duration) | **STILL ASSUMED** — open sources lack temporal resolution; quorum literature paywalled (attempts logged); joins A1-class block list | `docs/exploration_insect_arm.md` §Result 2 | Tolerance-map reporting only |
| Study 7 anchors + MC labels | FROZEN, half-decade log-normal noise; cycle-4 labels stand: mismatch ROBUST(P=0.92), L0→L1 monotonicity INDETERMINATE(P=0.594), L1→L2 tolerance FRAGILE-withdrawn(P(pass)=0.093), L1→L2 monotonicity ROBUST(P=0.987) | `docs/exploration_study7_retro.md`; `scripts/study7_retro_check.py` | Retro-check verdicts |
| r_i ≈ 1.09 (particle-brain structural finding) | Carried from corpus — coupling must run through L/v/P, nesting alone doesn't slow loop time | README scoreboard; corpus docs | Positive constraint on any co-scaling law |
| Environmental-coupling dynamics measurement capability (OA-accessible supporting evidence) | **LIT-MEASURED (framework plausibility support)** — Duveau eLife 2024 + Gupta Nat Commun 2020 + Boulineau PLoS One 2013 provide explicit paired environmental-change timing vs cellular-response kinetics at specific timescales via microfluidics/single-cell time-lapse; combined >100 quantitative statements demonstrating active measurement capability exists across independent labs | `docs/environmental_coupling_evidence.md`; cycle-10 consolidation commit pending | Fundraising/volunteer recruitment narrative foundation; NOT direct Phase 3 verdict input modification |

## Screening checklist for Phase-3 execution (central pair: mycelium + insect colony)

1. Every input consumed by the central-pair runs carries a flag current as of this ledger — re-check rows marked UPGRADED/PARTIAL against their canonical docs before citing numbers.
2. ASSUMED-flag inputs (insect L2; any γ−β cell) are reported **only** via tolerance maps per the pre-committed INCONCLUSIVE-TOLERANCE-MAP precedent — never pass/fail.
3. Species/condition scopes on LIT flags travel with the number (fungal v is *A. niger* 30 °C; E. coli band is lab-condition).
4. If a run's verdict flips under any single input's stated uncertainty, that cell is indeterminate at anchor resolution — record per cycle-4 discipline rather than picking a side.

**Saturation note:** with A1–A6 at terminal states, this ledger plus the Phase-3 design are the complete in-sandbox artifact set. Next real moves are external: an A1-class τ_env decomposition response, or access to the paywalled quorum/Kolokotrones sources.