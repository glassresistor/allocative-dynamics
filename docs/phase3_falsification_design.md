# Phase 3 — One Decisive Falsification Test (DESIGN, frozen before execution)

**Date:** 2026-12-30 · **Status:** design doc. No data collected yet; verdict rules below are frozen BEFORE any run, per pre-registration discipline.

## The test (founding memo §Phase 3, sharpened by Phases 2b–2d)

> If transport and environmental renewal do not co-scale across taxa X/Y/Z, α will show systematic level-dependent drift beyond Study-2 tolerance; if they do, m_i ≈ 1 emerges without tuning.

Phases 2b–2c converted this from a qualitative fork into quantitative thresholds:
- **δ_max(k) = 0.28/(3·ln k)** — the identity γ−β=t survives iff |δ| ≤ δ_max (k=2: 0.135; k=5: 0.058; k=10: 0.041).
- **n_crit(α₀, δ)** — depth at which α_n < 1 under off-diagonal drift (~4–5 levels for δ≈0.2 at α₀=5).

Phase 2d added a *scope condition* the test must respect: the co-scaling mechanism binds only where τ_loop carries a genuine 2L/v transport term. Both best-measured cellular loops (yeast GAL, E. coli chemotaxis) are integration-dominated — so taxa selection is not arbitrary; it must target transport-limited regimes.

## Taxa selection criteria (frozen)

A candidate taxon enters the test only if ALL hold:
1. **Transport-limited loop:** τ_loop ≈ 2L/v + t_s with a measurable v at the relevant scale — excludes network/biochemistry-delay-dominated systems (docs/48's inventory is the screening tool).
2. **Nested structure ≥ 3 levels** with identifiable parent→child hierarchy (colony, module, unit) or an explicit nesting proxy.
3. **At least one of γ−β or t measurable from published allometry/timescale data within taxon+size band** — no ASSUMED-only rows in the central verdict arm.
4. **Existing assets first:** prefer taxa already anchored in the corpus (Study 7, docs/27, docs/40, hyphal simulations) over new wet-lab work.

## Candidate taxa (flagged, not committed)

| Taxon | Why it qualifies | Existing asset | Gap |
|---|---|---|---|
| **Fungal mycelium** (pressure-driven cytoplasmic flow ~2 µm/s through septal pores) | docs/48: rare regime where τ_loop has a genuine transport term across mm–cm scales; hyphal networks are explicitly nested (hypha→mycelium→colony) | `scad_hyphal_regimes.png`, `scad_hyphal_summary.png`; docs/49 lab protocol | τ_env at matched levels unmeasured; γ−β for fungi unextracted |
| **Insect colony** (honeybee: recruitment/dance consensus → colony resource flow) | Study 7 L1/L2 anchors already exist (ASSUMED loop, LIT env seasonality); social nesting is explicit | Study 7 anchor table rows | Loop times ASSUMED-flagged; needs digitization of dance-consensus timescales |
| **Asgard archaea ESP complexes** (docs/40 T1–T4 chain) | Cross-domain transfer test already designed; cytoskeletal dynamics as α-modulator (T3) is transport-adjacent | docs/40 §Tests | T3 calibration data not yet collected; nesting proxy is pangenome-level, weaker |
| **Voltinism/diapause taxa** (*Bicyclus anynana* seasonal morphs, docs/27 V1 test) | Developmental deadlines are a *measured* environmental timescale — rare clean τ_env anchor | docs/27 post-hoc moths analysis | Single-taxon; needs cross-taxa pairing to become the decisive test |

**Selection rule (frozen):** run mycelium + insect colony as the central pair first (both nesting-explicit, both transport-relevant); voltinism/Asgard arms are sensitivity only, never in the central verdict — mirroring Study 7's L1b handling.

## Pre-registered verdict rules (frozen before execution)

Let δ_tax = |(γ−β) − t| measured per taxon within size band; let D_obs = observed level-dependent α drift across ≥3 adjacent-level pairs, with uncertainty propagated per docs/17 tolerance rules.

- **V-P3-TETC SUPPORTED** iff for both central taxa: δ_tax ≤ δ_max(k_local) AND |D_obs| within Study-2 tolerance (±0.28 log-ratio resolution), i.e., m_i ≈ 1 emerges without tuning.
- **V-P3-BREAKDOWN CONFIRMED** iff either taxon shows δ_tax > 2·δ_max OR D_obs systematically exceeds tolerance with sign matching the predicted n_crit depth — this fires the Phase 2c R-B fallback: nesting-breakdown theory with δ_max as quantitative failure criterion.
- **INCONCLUSIVE-TOLERANCE-MAP** otherwise: report what precision δ and D_obs would need for a verdict, converting the test into an instrument spec (Study 7 precedent).

A clean negative is valuable per the founding memo: it means P3's failure mode dominates and Timescale Coupling must explain *when nesting fails*, not defend invariance. That outcome is pre-committed as informative, not embarrassing.

## Branch handling (explicit fork points)

1. **R-A vs R-B (Phase 2c):** if τ_env measurements show internal-buffer depletion tracks organism-level α better than external phenology, R-B fires and the breakdown branch becomes central. The design records both outcomes as pre-registered branches — no post-hoc choice.
2. **P-T2 reformulation requirement:** any taxon whose loop is integration-dominated (R-A′/R-B′ fork) is EXCLUDED from the central arm rather than silently re-parameterized; effective-L estimates, if proposed, must be measured not assumed.
3. **No-fit rule inherited:** δ_max and n_crit thresholds come from allometry + Study-2 tolerances only. If a verdict requires tuning any constant to pass, that is recorded as a failed pre-registration, exactly as GLN Phase B taught.

## Execution order (when data collection starts)

1. Hyphal arm: extract τ_loop(L) slope from cytoplasmic-flow literature + existing simulation assets; estimate δ for fungi (γ−β unextracted → this arm may land INCONCLUSIVE by construction, which is itself the honest result).
2. Insect arm: digitize dance-consensus/recruitment timescales from published colony-decision studies to upgrade Study 7's ASSUMED loop flags toward LIT.
3. Joint verdict only after both arms complete; sensitivity arms reported separately, never pooled into central statistics.

## Honest bottom line

This design converts the founding memo's "one decisive test" into something with quantitative pass/fail thresholds (δ_max, n_crit), a scope condition learned from P-T2's failure (transport-limited only), and pre-committed handling of both branches. It is still blocked on the same bottleneck every round has hit: **τ_env at matched hierarchy levels**. The design's job is to make that measurement decisive when it happens — not to pretend it can be worked around.

---

## ADDENDUM (2026-12-30, cycle 3) — amendment to criterion #2, recorded not silent-edited

The retroactive check on Study 7's frozen anchors (`docs/exploration_study7_retro.md`, `formal/timescale_coupling/scripts/study7_retro_check.py`) found the cell→individual step shows τ_loop *decreasing* at point estimate (r_i = 0.667 < 1; m_i = 4.5) while insect→colony shows a clean ratio — i.e., "level" changes biological *kind* exactly where the chain breaks. Cycle-4 uncertainty propagation downgrades the violation to indeterminate at anchor resolution (P(r_i<1) = 0.59 under Study 7's own half-decade noise); the amendment is retained because it is justified as a design requirement against artifact risk regardless — point estimates that flip verdicts under anchor noise are exactly what this clause prevents. Since no execution has occurred, this remains a legitimate pre-execution amendment:

**Criterion #2 (amended):** a candidate taxon enters only if it has nested structure ≥ 3 levels with identifiable parent→child hierarchy **AND τ_loop is size-ordered across the chain** (r_i > 1 at every adjacent pair), or the ordering violation is explicitly resolved as a loop-kind change and those pairs excluded from central statistics.

Rationale: without this, a verdict could conflate Timescale Coupling-failure with level-definition artifact — the exact ambiguity Study 7's own iteration log already encountered once. The mycelium+insect central pair must be screened against this clause before execution.

---

## CYCLE-7 REVISION NOTE (2026-12-30) — recorded, not silent-edited

A4 exploration (`docs/exploration_fungal_arm.md`) retrieved a **measured** cytoplasmic streaming rate for *Aspergillus niger*: PA-GFP at **10–15 µm/s** in vegetative hyphae and aerial structures (Bleichrodt et al. 2013, Stud. Mycol. 74(1):31–46, PMC3563289) — 5–7× the ~2 µm/s back-of-envelope estimate carried in docs/48 and cited in the taxa table above (which that doc itself flags as "scale checks, not measurements"). Criterion #1 screening for the fungal arm is unaffected — transport time at mm scale (~2·L/v ≈ 130–200 s) remains far below hour-scale hyphal environments, so α>1 qualification survives and strengthens — but any τ_loop computation for this arm must use the measured v (species- and condition-scoped LIT flag), not docs/48's estimate. The γ−β half of A4 is blocked: no published mass-scaling regression for fungal storage compounds exists in searched literature, exactly as pre-committed.

---

## CYCLE-8 REVISION NOTE (2026-12-30) — recorded, not silent-edited

A5 exploration (`docs/exploration_insect_arm.md`) adds measured individual-level inputs for the insect arm: feeder round-trip rhythm 3–4 min under ad libitum conditions and steady (non-bursty) dance-bout structure (burstiness −0.05; McHenry et al. 2025, Front Bee Sci), plus quantified recruitment-pipeline efficiencies. These bracket Study 7's ASSUMED L1 (~2 h) from below under rich conditions — sharpening the retro-check fork between loop-kind mismatch and definitional inconsistency without resolving it. Colony-level consensus timescale (L2, ~3 days ASSUMED) remains unmeasured in open-access sources reached; quorum-sensing primary literature paywalled. Consequence for execution: run the insect arm with L1 lower-bound inputs flagged LIT-MEASURED(floor), and report L2 as a tolerance map per Phase 3's INCONCLUSIVE-TOLERANCE-MAP precedent — never pass/fail on ASSUMED flags.