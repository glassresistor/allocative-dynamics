# Phase 2b — The Metabolic-Power Link (sketch + computed consequences)

**Date:** 2026-12-30 · **Status:** hypothesis generation, no-fit rule honored. Reproduce: `python3 formal/timescale_coupling/scripts/metabolic_link.py` → console output saved to `formal/timescale_coupling/data/metabolic_link_results.txt`.

## The derivation target (from Phase 2 sketch)

Phase 2 found co-scaling *permits but does not force* m_i ≈ 1 — the PERMITTED region was a diagonal c = 1−a requiring negligible sampling dwell. The missing piece: a physical law pinning transport exponent **a** and renewal exponent **c** jointly from measurable quantities, with zero free parameters.

## R1 — The identity (zero free parameters)

Anchor M ∝ L³ (assumption A1: same shape/density across levels — stated, not hidden). With mass exponents:

- Transport time τ_tr(M) ∝ M^t → in length units a = 1 − 3t.
- Renewal τ_env = S/P ∝ M^(γ−β) (storage over power) → c = 3(γ−β).
- Phase-2 diagonal c = 1−a becomes **γ − β = t** — an identity between two *measurable* allometric regressions:
  - **t ≈ 0.25** [0.20–0.30]: WBE quarter-power physiological timescale family; heart-period ∝ M^−1/4 is the canonical proxy (West, Brown & Enquist 1997 *Science*; JACC Adv 2026 review confirms M^−1/4 tempo scaling). Flag: LIT-PROXY.
  - **β**: WBE asymptote 3/4, but Kolokotrones et al. 2010 (*Nature*) shows mass–metabolic-rate curvature — treat β as a *size-local effective exponent within a taxon+size band*, range [0.67, 0.9]. Flag: LIT-RANGE + CAVEAT.
  - **γ**: storage/reserve exponent — **no consensus value exists**; recent fat-reserve allometry work (Yeakel et al.) suggests ecological shaping rather than pure metabolic design. Flag: ASSUMED-PROVISIONAL [0.8, 1.2]. This is the one number still assumed; extracting it from reserve-allometry data is now Timescale Coupling's top-priority measurement.

Numerical verification: exact diagonal + ρ=0 gives max|log m_i| ≈ 1e−16 across k ∈ {2,5,10}, depth ≤ 6. The identity holds; whether biology satisfies it is untested — **untested, not confirmed** (status discipline).

## R2 — Sampling-dwell budget (quantitative prediction P-T2)

With t_s constant in L (docs/20) and ρ ≡ t_s/(transport time at base level), per-level mismatch on the exact diagonal is monotone increasing in ρ, **worst at the base level** and decaying geometrically with depth — verified numerically: at k=10, ρ=0.42 gives |log m| = [0.279, 0.059, 0.011, 0.002, …] across levels 1–6.

| k per level | max admissible ρ | reading |
|---|---|---|
| 2 | **1.52** | t_s may equal ~1.5× base transport time before tolerance breaks |
| 5 | **0.54** | ~half of base transport time |
| 10 | **0.42** | ~40% of base transport time |

Sensitivity across the t-range at k=10: ρ_max ∈ [0.39, 0.48] — robust to transport-exponent uncertainty.

**Structural finding worth more than the numbers:** invariance violation is concentrated at *small* scales and vanishes upward. The binding constraint on Timescale Coupling's diagonal mechanism therefore lives at cellular/sub-organism levels — which makes it testable against single-cell time-lapse switching statistics (already cited in docs/35/docs/46 WS-B plans) rather than requiring colony-scale data.

## R3 — Off-diagonal drift → critical depth (quantitative threshold P-T3)

δ = |(γ−β) − t| gives per-level log-mismatch ≈ 3δ·ln k, so α_n = α₀·k^(3δn). Study-2's ±0.28 resolution spec implies a pass/fail threshold **set by allometry alone**:

| k | δ_max(k) | n_crit (α<1) at tolerance edge |
|---|---|---|
| 2 | 0.135 | α₀=3: ~4 · α₀=5: ~6 · α₀=10: ~8 levels |
| 5 | 0.058 | same n_crit (δ_max scales as 1/ln k) |
| 10 | 0.041 | same |

Cross-check vs docs/17 Part-1/M3: systematic per-level mismatch −0.15…−0.3 gave critical depths at levels 5–7; our tolerance-edge mapping lands in the same band — order-of-magnitude consistent, independently parameterized (mass exponents vs per-level log-ratios). This is a coherence check, not a derivation.

## Honest bottom line

1. The identity γ−β = t closes Phase 2's "missing physical law" **on paper** with zero free parameters — but one side of it (γ−β) has never been measured as a regression. Timescale Coupling now has exactly one assumed quantity left, and it is measurable from published reserve-allometry data.
2. Two quantitative predictions are ready for Phase 3: the dwell budget (P-T2, small-scale testable) and the δ_max/n_crit thresholds (P-T3, cross-taxa drift test). Neither required fitting; both inherit docs/17 tolerances rather than adding constants — pre-registration §3 satisfied.
3. Rollback discipline holds (as of authoring, pre-merge): this document + script were additive inside the then-standalone program directory; no corpus file was touched. If the identity fails against measured γ−β, the fallback is unchanged from the founding memo — a theory of *nesting breakdown*, now with δ_max as its quantitative failure criterion instead of an ad hoc one.

## Next concrete moves (in order)

1. **Extract γ−β**: reserve/storage allometry regressions within taxon+size bands (the flagged ASSUMED-PROVISIONAL quantity). One number decides whether R1 survives or Timescale Coupling pivots to breakdown theory.
2. **P-T2 test**: pull single-cell switching statistics; compare observed t_s/transport-time ratios at cellular scale against ρ_max ≈ 0.4–1.5.
3. **Phase 3 design doc**: cross-taxa δ comparison with the n_crit table as pre-registered verdict rule.