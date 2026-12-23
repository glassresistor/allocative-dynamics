# Study 3b — Regime map: where does gap-generation become measurable?

**Run:** 2026-12-22 23:22 · **Reproduce:** `python3 falsification_studies/study3b_regime_map.py`
Exploratory extension of Study 3 (not a re-test of its pre-registered falsifier).

## Grid
ω ∈ (0.3, 0.7, 1.1) rad/step · control authority k = {0.35, 0.6, 0.85}·k_max(ω) (stability-aware; k_max computed numerically)
ξ ∈ (0.0, 0.05, 0.1, 0.2) · 48 paired seeds/cell · T=250 steps · verdict rule identical to Study 3's pre-registration.

## Summary
0/36 cells GAP-DETECTABLE under the corrected rule; 3 WEAK/UNDECIDED;
0 UNHOLDABLE; remainder NO-EFFECT/BELOW-FLOOR or DISTURBANCE-DOMINATED.

## Reading the map (as observed in this run)
- No cell clears the full GAP-DETECTABLE bar (CI>0 AND separation ≥2× floor AND |Δ|≥0.01).
  The strongest positive band is LOW authority × FAST rotation: ω=1.1 at k≈0.35·cap shows
  consistently Δ>0 (+0.004…+0.018), reaching WEAK/UNDECIDED at ξ=0.2 — directional support for gap
  pressure, below the pre-registered separation bar. Coherent with Study 3's single SUPPORTS cell
  (ω=1.1, k=0.4 ≈ 0.36·k_max): both sit in the same low-authority band.
- At MID/HIGH authority Δ goes NEGATIVE at every ω: autonomous rotation–dilation partially cancels
  feedback contraction and *stabilizes* post-goal effort below even the noise-only condition. Gap
  pressure requires control weaker than the body's destabilizing tendency — not monotone in k.
- ξ=0 cells are deterministic limits (NO-EFFECT/BELOW-FLOOR by construction; dust guard active).

## Regime statement for N1
"Drive-from-gap" has a narrow window: fast undetermined dynamics relative to control bandwidth at low
authority. Outside it, autonomous structure is absorbed rather than fought — the strong reading of N1
("undetermined dynamics generate drive wherever they exist") is falsified across most of this map;
the weak, regime-conditional reading survives exactly where Study 3 found support.

## Honest caveats
- Model-knowledge axis deferred (effort-decomposition comparability problem, see script docstring).
- Same proxy caveat as Study 3: corrective persistence ≠ consciousness or motivation.
- k_max values are properties of this rotation–dilation family; a different body class moves the boundary.
