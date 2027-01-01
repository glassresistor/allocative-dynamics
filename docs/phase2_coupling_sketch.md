# Phase 2 — Dimensional Coupling Sketch (hypothesis generation only)

**Date:** 2026-12-30 · **Status:** sketch, NOT a derivation. Per pre-registration §4.3 this cannot claim empirical support: the Phase-1 discriminator check already fired NO on current data, so everything below is candidate structure awaiting τ_env measurement.

## Minimal model (measurable parameters only)

$$\tau_{loop}(L) \approx \frac{2L}{v(L)} + t_s, \qquad v(L) \sim L^{a}, \qquad \tau_{env}(L) \sim L^{c}$$

- **a** = transport exponent (how signal speed co-scales with body size; set ultimately by metabolic power supply P ∝ M^β and the diffusion/advection mix — docs/20's 10⁴ "no diffusion wall" argument says advection must dominate, which constrains a but does not pin it).
- **c** = environmental-renewal exponent (resource turnover / storage-to-demand ratio at body scale; for reserve ∝ M^γ and demand ∝ M^β this suggests c ≈ γ−β, measurable from allometry data alone).
- **ρ ≡ t_s/(2L/v)** = sampling-dwell share of loop time — the only non-exponent knob, bounded [0, 2].

No new constants: a, c, ρ are each tied to v, P, turnover rate, or dwell measurement. This satisfies pre-registration §3's no-unmeasured-constants rule *on paper*; whether real biology's (a, c) land in tolerance is the empirical question.

## Numerical check: does co-scaling FORCE m_i ≈ 1, or merely PERMIT it?

Reproduce: `python3 formal/timescale_coupling/scripts/coscaling.py` — grid over a ∈ [−2, 3], c ∈ {0 … 3}, ρ ∈ [0, 2]; tolerance |log m| ≤ 0.28 (docs/17 M1); depth n ≤ 6 at k = 2 per level (conservative: smaller k ⇒ less drift; docs/17 uses k ~ 10 over 5–7 levels).

**Result:** FORCED = 1 cell, PERMITTED = 21 cells, FAILED = 335.

| Region | Verdict | Reading |
|---|---|---|
| (a=1, c=0) | **FORCED** — passes for every ρ | Trivial: transport time *and* env renewal both size-invariant. Biologically implausible as a general law; would mean τ_loop never grows with L, contradicting docs/20's 2L/v scaling. |
| Diagonal c = 1 − a (ρ → 0) | **PERMITTED**, max\|log m\| ≈ 0 at ρ*≈0 | Exponent matching: transport-dominated loop time L^(1−a) cancels renewal L^c exactly — but only when t_s is negligible. Any real sampling dwell breaks it; the further off-diagonal, the faster tolerance dies (e.g., a=+0.8 fails everywhere despite being near diagonal). |
| Everything else | **FAILED** across all ρ | No amount of tuning rescues mismatched exponents over 6 levels at k=2 — consistent with docs/17 Part 1's compounding-log-mismatch result, now located in (a,c) space. |

## What this says (honest)

1. **Co-scaling does not force m_i ≈ 1.** A free power-law model permits it only on a measure-zero-ish diagonal with negligible sampling dwell. Timescale Coupling's derivation must therefore supply an *additional physical law* that pins (a, c) jointly from measurable quantities — the metabolic-power constraint P ∝ M^β is the natural candidate: if v or the advection fraction is power-supply-limited and renewal is storage/demand-limited, β links a to c without free parameters. That link is the actual Phase-2 derivation target; it does not exist yet.
2. **The failure surface is informative.** FAILED regions say *which* transport/renewal mismatches would produce level-dependent α drift — directly feeding pre-registration §4.2's decisive falsification test (taxa where v and renewal do not co-scale should show Study-2-tolerance-exceeding drift).
3. **Status discipline:** this is hypothesis generation, full stop. No claim in this document may cite anchor-table support; Phase 1 showed the table cannot provide it yet.

## Next concrete moves (in order)

1. Write the metabolic-power link as inequalities: P(L) ≥ transport cost + renewal cost, solve for admissible (a, c) region — still zero fitting.
2. Extract β estimates from public allometry datasets (measurable today; no τ_env needed).
3. Wait on Phase-1 bottleneck (τ_env at matched levels) before any verdict on whether biology's (a, c) is in PERMITTED territory.