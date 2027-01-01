# Phase 2d — P-T2 First Pass: Dwell Budget vs Measured Single-Cell Loops

**Date:** 2026-12-30 · **Status:** first pass, inconclusive-toward-reformulation (cycle-6 revision: S2 upgraded ASSUMED→LIT-MEASURED; verdict unchanged). Reproduce: `python3 formal/timescale_coupling/scripts/pt2_dwell_check.py` → saved output in `formal/timescale_coupling/data/pt2_dwell_results.txt`.

## What was tested

Phase 2b R2 predicted the dwell budget (t_s ≲ ρ_max × base transport time; ρ_max ≈ 0.4–1.5) binds at **small scales** — so it should be testable against single-cell data that already exists in the corpus, no new wet-lab work.

Two measured/flagged systems:

| System | τ_loop source | Physical transport estimate | ρ = τ_loop/transport |
|---|---|---|---|
| **S1** yeast GAL network (docs/36) | LIT-MEASURED: 2.8–4.2 hr, intrinsic across ten depletion rates | 2L/v ≈ 10–20 s (kinesin/dynein ~1 µm/s, docs/48 table; L = 5–10 µm) | **~500–1500×** over budget at every k |
| **S2** E. coli chemotaxis adaptation (Min et al., PNAS 2012 / PMC3382544; docs/48 diffusion row) | LIT-MEASURED (cycle-6 upgrade): ~15 s to >4 min step-up across 1–1000 µM jumps; step-down saturates at ~15 s | L²/2D ≈ ms at L=1–5 µm, D=10–300 µm²/s | **~12–1.4×10⁵×** over budget — VIOLATED at every k |

### Cycle-6 revision (S2 ASSUMED → LIT-MEASURED)

Ask A3 on the measurement list executed: full text of Min, Mears, Golding & Chemla retrieved via PMC3382544. Extracted values now in `pt2_dwell_check.py`: step-up adaptation ~15 s to >4 min (0→1–1000 µM L-aspartate); step-down saturates at ~15 s, invariant over two orders of magnitude; between-cell-pair CV = 0.189 ± 0.006 (496 pairs). The band uses 240 s as a *conservative lower bound* on the ">4 min" upper end — rho_hi computed from it underestimates the true maximum, but the verdict is unaffected because even the fastest measured adaptation time (15 s) exceeds budget by ~8× at k=2. **The upgrade strengthened rather than overturned Phase 2d's conclusion**: both dwell-budget test systems now rest on LIT-MEASURED inputs.

## Result: REFORMULATION-REQUIRED (honest negative)

Neither measured system satisfies the literal dwell budget — but for the *same structural reason*: both cellular-scale loops are **integration/biochemistry-delay dominated**, not transport dominated. The budget ρ_max was derived under τ_loop ≈ 2L/v + t_s with a genuine transport term; where that term is negligible (hours vs seconds in S1, minutes vs ms in S2), the literal test simply doesn't apply.

Two hypothesis-level readings recorded (no new constants introduced):
- **R-A′:** the relevant L in 2L/v is an *effective information-processing length* (pathway/circuit extent), not physical cell diameter. Then the budget applies to that effective L and may be satisfiable — but effective-L values are unmeasured.
- **R-B′:** t_s is not constant across scales but grows with circuit complexity, breaking docs/20's assumption and requiring a Timescale Coupling amendment.

**Iteration log (Study-7 discipline):** the first run of this script contained an internal contradiction — interpretation text claimed S2 "straddles/sits inside budget" while its own computed ρ band showed VIOLATED at every k. Diagnosed before any claim was made; fix applied in-code and logged in `formal/timescale_coupling/data/pt2_dwell_results.txt`.

## What this changes for the roadmap

1. **P-T2 is not dead — it's mis-specified at cellular scale.** It becomes testable only where a transport term genuinely dominates τ_loop (e.g., long axons, hyphal flow in docs/48's table: ~10 s–17 min regimes) or under R-A′'s effective-L reformulation. Neither regime is yet characterized by matched-scale measurements.
2. **The next discriminating measurement sharpens:** per-cell decomposition of τ_loop into transport vs integration components. docs/36's constant activation lag across depletion rates (2.8–4.2 hr regardless of T_dep) is already the closest existing proxy for an integration-dominated loop — it says S1's delay lives in the circuit, not the wire.
3. **Coherence with Phase 2c:** both rounds now point at the same bottleneck from different directions — τ_env/τ_loop *decomposition* infrastructure, not more theory. The R-A/R-B fork (Phase 2c) and R-A′/R-B′ fork (here) rhyme: in both cases a single unmeasured operationalization choice decides whether Timescale Coupling's diagonal survives.

## Honest bottom line

P-T2 produced no pass/fail on the budget itself — it produced a *scope correction*: the dwell budget constrains transport-limited loops, and biology's best-measured cellular loops are not transport-limited. That is a real result (it tells us where NOT to look for Timescale Coupling support) but it is not confirmation of anything. Status: INCONCLUSIVE-TOWARD-REFORMULATION, logged with its defect history.
