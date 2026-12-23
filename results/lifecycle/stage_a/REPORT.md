# Stage A (pupa) — first run report

**Run:** 2026-12-22, `python3 scad_life/experiments/run_stage_a.py` (~30 s for both conditions)
**Code:** `scad_life/` (unit.py, world_pupa.py, metrics.py; body_sim.py / transfer.py are Stage B/C stubs)

## What this stage tests

From docs/20: P1 (cells are complete allocators), N5 (retrospective evaluation on a system with independent dynamics), the W1 budget alpha = tau_env/tau_loop > 1, and whether allocation policies differentiate under metabolic scarcity. Differentiation index = sum of policy-simplex variances across the population.

## Final configuration

- Torus world 64x64; blooms: Poisson lambda=0.25/tick, sigma=10, mean lifetime ~84 ticks (independent dynamics — never scripted)
- OU noise std ~0.07 (negligible); V_LATTICE=0.5 -> tau_loop = 4L + 2
- Population: 32 founders with pupal yolk reserves (E ~ U[25,40], storage ~ U[3,6]); POP_CAP=400; density tax quadratic in crowding
- Scarcity condition: c_in divided by 2.2 vs control

## Headline results

| | scarcity (2.2x) | control |
|---|---|---|
| final population | 400 (cap) | 392 |
| divisions / deaths | 210 / 28 | 209 / 33 |
| mean L end | 7.32 | 6.69 |
| differentiation index | ~0 -> 0.110 | ~0 -> 0.135 |
| alpha at end (mean/min) | 0.13 / 0.03 | 0.20 / 0.12 |
| frozen cells at end | 400/400 | 392/392 |

## Findings

**F1 — Differentiation happens, but in the unfrozen early window.** Policy variance rises ~0 -> 0.11-0.14 within the first ~100 ticks under BOTH conditions, then plateaus. All control divisions occur before tick 100; scarcity keeps dividing past it (slightly). Scarcity does NOT produce higher final diversity — at this scale specialization is driven by time-unfrozen x exploration pressure, not by harshness per se.

**F2 — W1 binds universally late-run, with the predicted size gradient.** Measured experienced tau_env (~3-7 ticks) << tau_loop (4L+2 >= 6). The alpha-vs-L map shows the theory-predicted negative slope (small cells ~0.7-0.9, large ~0.03-0.2), but every cell ends frozen: populations go static at cap after ~tick 150 because division and plasticity are W1-gated. Interpretation: **active foraging makes the experienced niche exploration-limited** (cells slide along patch boundaries; bloom-crossing decorrelates the signal in ~10 ticks), so a bloom-lifetime analysis of tau_env would overestimate it by an order of magnitude. This is exactly the class of measurement docs/20 §5 designates as the P3 premise test.

**F3 — Iteration bugs worth recording (corpus hygiene).**
1. `tau_loop` stored at init instead of derived from current L: grown cells were judged on birth-time loop times, producing inconsistent W1 maps and flip-flopping freeze regimes. Fixed as a property.
2. Linear density tax caused a synchronous near-zero death cascade at n=32 (everyone hovered below waterline together); fixed with quadratic crowding + yolk reserves drawn BEFORE the death check (storage draw previously ran after it, so reserves could never save anyone).
3. Field evaluation was O(cells x blooms) in Python — any nontrivial population made runs unusable; now rasterized once per tick onto a grid (O(1) lookup).

## What this means for Stage B

Single-level W1 universality is expected: with no nesting there is no k-fold timescale structure for the k^n cancellation to act on. In Stage B, level-n environments ARE level-(n-1) dynamics, so tau_env,n = k·tau_env,n−1 holds by construction (P3 premise becomes testable via m_i = s_i/r_i rather than assumed). V_LATTICE and movement speed become per-level control-plane parameters to tune against measured m_i. The exploration-limited tau_env finding (F2) should be carried forward as a design constraint: the body's sensory-motor loop sets each neuron-unit's effective alpha.

## Reproduce

```
cd <repo root> && python3 scad_life/experiments/run_stage_a.py   # ~30 s; writes this directory
```
Artifacts: history_*.csv, events_*.csv, w1_regime_*.csv, stage_a_summary.{json,md}, stage_a_overview.png.
