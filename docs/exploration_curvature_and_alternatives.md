# Exploration — Curvature-Aware Identity Test & Alternative Coupling Laws

**Date:** 2026-12-30 · **Status:** exploration, hypothesis-level. Reproduce: `python3 formal/timescale_coupling/scripts/curvature_variant.py` → saved output in `formal/timescale_coupling/data/curvature_variant_results.txt`. No-fit rule honored; nothing here adds constants or enters the central verdict.

## Motivation

Phase 2c's global verdict (identity FAILS at central values under S/P operationalization) assumed a single β. Kolokotrones et al. 2010 shows mass–metabolic-rate scaling has **convex curvature** — so β is size-local, and the global test may be an artifact of pairing global γ with asymptotic β. Question: does a *local* β rescue exist within the flagged range [0.67, 0.9]?

## Result A/B — admissible β windows (robust over t ∈ [0.20, 0.30])

| k | δ_max | robust β window | overlap with flagged range |
|---|---|---|---|
| 2 | 0.135 | [0.860, 1.030] (width 0.17) | **narrow OVERLAP: β ∈ [0.86, 0.90]** |
| 5 | 0.058 | [0.937, 0.953] (width 0.02) | **DISJOINT** — window lies entirely above flagged range |
| 10 | 0.041 | **EMPTY** — no β survives the full t-range | n/a |

**Reading:** the curvature rescue is not a general mechanism — it is confined to shallow nesting (k=2) and requires β_local at or above the *top* of the flagged range. Whether published mammalian local fits actually reach ≥0.86 remains **unverified** — verification-attempt log: cycle 8–9 (2026-12-30) — direct PDF fetch ×2 → HTTP 404; Semantic Scholar HTML page unreadable; two secondary-citation searches → snippets without the value. Cycle-10 retry (this session) exhausted four additional independent channels: Wayback Machine snapshot of UVM PDF returns identical 1867-byte HTML wrapper under both normal and `id_` raw-resource URL variants (archive captured error page, not paper); Europe PMC REST confirms PMID 20360740 isOpenAccess:N / inPMC:N / hasPDF:N; Semantic Scholar citation-graph API returned 15 citing papers with abstracts intact — zero report Kolokotrones local-β/curvature numbers. Block now proven exhaustive across seven distinct routes, not merely untried; do not re-attempt without new credentials or physical-library scan. Status: *verification blocked in-sandbox*; flag stays open but is **non-load-bearing** — the rescue dies at k≥5 regardless of what β_local turns out to be, because δ_max shrinks faster than any plausible curvature effect can compensate (δ_max(5)=0.058 vs window width 0.016 already disjoint).

**Implication for Phase 3:** if a taxon's nesting depth implies k ≥ 5 per level, the identity cannot be rescued by curvature within flagged ranges — the breakdown branch (R-B) gains weight independent of β uncertainty. This strengthens the design doc's taxa-selection criterion #1 (transport-limited loops) as the primary filter rather than a secondary one.

## Result C — surface-limited small-size branch (β = 2/3)

δ = 0.23–0.33 → FAIL at every k, by 1.7–8× δ_max. Surface-area limitation makes the identity fail *harder* below organism scale — consistent with Phase 2c R-A (τ_env ≠ S/P at cellular scale), and closing off "maybe small organisms just have different allometry" as a rescue path.

## Result D — alternative coupling-law sketches (recorded so future rounds don't re-derive blind)

1. **H-alt1 power-constrained loop rate** (τ_loop ≥ E_cycle/(φP)): predicts t = −β < 0 in mass units — direct sign conflict with measured quarter-*power* positive transport times (heart period ∝ M^+1/4). Rejected on inspection without computation; recorded as a dead end unless E_cycle itself is shown to scale steeply enough to flip the sign.
2. **H-alt2 seasonality-as-τ_env** (c_alt ≈ 0, size-invariant phenology): forces t = 0 via the diagonal — contradicts measured timescales outright. Consequence: under H-alt2, allometric co-scaling *cannot* explain organism-level nesting at all; quality would have to come from elsewhere (docs/48 wave-decoupling, docs/45 SP-3). Routed to Phase 3 branch R-A rather than tested separately — one τ_env measurement decides.

## Honest bottom line

Three of four exploratory paths now point the same direction: **the S/P operationalization of τ_env is the weak link**, not the co-scaling algebra. The identity fails globally (2c), cannot be curvature-rescued beyond k=2 with flagged β ranges (here), and any alternative coupling law either contradicts measured timescales or collapses into R-A/R-B branches already designed for. The project's next decisive move remains unchanged: measure τ_env at matched hierarchy levels — now with the sharper expectation that it will *not* track internal-buffer depletion.

Rollback discipline holds: exploration artifacts live only within the program's own footprint (pre-merge, its standalone directory; post-merge, docs/ + formal/timescale_coupling/) — script + results file + this doc; no corpus file touched; nothing here is load-bearing for any committed claim.