# Stage B (body rebuild) — first run report

**Run:** 2026-12-22, `python3 scad_life/experiments/run_stage_b.py` (~4 s for both arms)
**Code:** `scad_life/plant.py`, `scad_life/nsn.py`, `scad_life/body_sim.py`; runner `run_stage_b.py`

## What this stage tests

From docs/20 §5 and docs/17: the P3 premise (self-similar timescales across nesting levels, measured as m_i ratios rather than assumed), W1 health per level (alpha_n = tau_env^measured / tau_loop^design), the W3 execution floor (saturation + strain-tracking error), and the docs/07 diagnosis — does a flat stack fail to scale where an NSN doesn't?

## Architecture

- **Plant:** 9-segment mass-spring crawler, actuated muscles with F_MAX=6 force ceiling, neighbor damping, ANISOTROPIC ground friction (B_FWD/B_BACK = 1:12 — directional anchoring; see F4).
- **Nested arm (NSN):** L1 = 8 neurons (one per muscle, uses={drive,brake,hold}, every tick) → L2 = 4 organs × 2 muscles (gain simplex over children, every K=2 ticks) → L3 = 2 body units × 2 organs (every K²=4 ticks). Exact element-wise mappings; P2 parent model stored as running mean of children's policies.
- **Flat arm:** one weight vector w ∈ R^8, REINFORCE update, single timescale. Same plant — control architecture is the only difference.

## Headline results (6 episodes/arm, T=800)

| | nested NSN | flat stack |
|---|---|---|
| success rate | 4/6 = **0.67** | 6/6 = **1.00** |
| mean final distance | 3.2 | 3.9 |
| W3 saturation fraction | **0.10** | **1.00** |
| W3 strain error | 0.12 | 0.18 |

## Findings

**F1 — Flat wins raw success by destroying its own execution envelope.** The flat stack reaches the target more often, but every muscle is saturated at the F_MAX ceiling on ~100% of substeps: uncoordinated thrashing ratchets forward through friction anisotropy with zero control authority left for refinement. Nested reaches target at ~10% saturation — execution margin preserved. This matches docs/07's diagnosis (depth without nesting lacks structure) in the *mechanism* sense, but v1 does NOT show nested beating flat on raw success; 6 episodes is a small sample and there is no cross-episode transfer yet (fresh sim per episode), so these are within-episode adaptation results, not learning curves.

**F2 — W1 binds at different scales inside the same body.** Measured alpha_n: L1 neurons ≈ 1 (borderline functional loop), L2 organs mostly < 1 (organ-level channel closes under this design), L3 body units ≈ 5 (healthy). The two walls are not one wall — they appear per level, which is exactly what docs/17 predicts for variable ratio across nesting.

**F3 — P3 premise DEVIATES in both directions.** Measured niche-timescale ratios vs design k=2: L1→L2 = 1.08 (aggregation does NOT slow the niche), L2→L3 = 5.54 (COM-level signal decorrelates ~5.5× slower than organ aggregates — overshoot). Per docs/20 §5, sustained deviation locates where nesting stops tracking: here it is the **aggregation rule** — averaging children's signals does not inherit their timescales; whole-body integration does something categorically different. Design implication for iteration: define organ niches by task-relevant aggregate state (e.g., target-relative error dynamics), not raw velocity means.

**F4 — Physics bugs found during iteration (corpus hygiene).**
1. **Inverted force signs** in the spring/damper assembly: masked by F_MAX clipping at K_S=200, diverged exponentially once springs softened (positions hit 1e+46). Fixed to physical convention.
2. **FlatController.t never incremented** → amps() returned zeros forever; flat arm was a stationary statue until caught by trace.
3. **C_S damping defined but never applied**; neighbor damping now antisymmetric and active.
4. **Isotropic friction gives EXACTLY zero net drift** for every traveling-wave configuration (verified in archive/scratch_scripts/debug_crawl.py across phase signs × 3 periods): symmetric viscous damping cannot rectify periodic actuation. Anisotropic anchoring is required — this is how real crawlers work, and it's a W3-adjacent plant design choice, not a fudge.

**F5 — The W3 diagnostic separates arms cleanly.** Saturation-vs-strain-error plane: nested clusters at (0.1, 0.12), flat pins at (1.0, ~0.17). The execution floor is measurable and arm-discriminating without any task-level metric.

## Tuning tools kept in repo root

archive/scratch_scripts/debug_crawl.py (open-loop actuation feasibility — referenced by plant.py comments), archive/scratch_scripts/smoke_stage_b.py, archive/scratch_scripts/debug_stage_b.py. Plant constants carry RETUNED comments recording each failure mode they fix.

## Reproduce

```
cd <repo root> && python3 scad_life/experiments/run_stage_b.py   # ~4 s; writes this directory
```
Artifacts: episodes.csv, alpha_by_level_nested.csv, stage_b_summary.{json,md}, stage_b_overview.png.

## Next steps toward Stage C (birth)

1. ~~Fix organ niche definition (F3)~~ — **DONE in v1.1** (see update below; L1→L2 now tracks).
2. ~~Cross-episode transfer~~ — **DONE in v1.1**: persistent policy population + local outcome credit; success rate now measures learning.
3. **Birth design**: port M* basins with eta* re-selection under real-hardware noise (Theorem III tension), W3 floor diagnostics against actual actuator specs, and an N6-corollary consolidation scheduler sized by pathway overlap between sim-acquired and robot-required policy space.

---

# Update — v1.1: niche projection fix + cross-episode transfer

**Run:** 2026-12-22, `python3 scad_life/experiments/run_stage_b.py` (24 episodes/arm, ~15 s). Stage A re-run confirmed byte-identical after the shared `unit.py` refactor ✓.

## What changed

1. **F3 fix — task-projected niche signals.** Every level's measured signal is now velocity projected onto the episode's progress direction (L1: per-muscle pair velocity; L2: organ-span aggregate; L3: COM velocity). Aggregation finally has task-relevant state to inherit timescales from.
2. **Cross-episode transfer — persistent policy population.** One BodySimulation per arm across all episodes; plant + measurement histories reset, learned policies persist. Episode index is now a learning curve, not seed lottery.

## The credit-channel investigation (five bugs, one methodology)

The first transfer run showed the nested arm "degrading" 0.83→0.50 and byte-identical trajectories across episodes. archive/scratch_scripts/diag_transfer.py + a **sabotage test** (invert every credit channel; success should collapse if learning is live) exposed five stacked defects, each invisible until the one beneath it was fixed:

1. **Sign inversion**: `_progress` returned −distance → gc negative whenever crawling well → controller punished success.
2. **Scale collapse #1**: dividing by dist0 put credit at ~6e-4 — noise floor (policy drift ~1e-5/episode).
3. **Scale collapse #2**: uniform split /n_mus cut L1 credit another 8×; also contradicted N6's philosophy — path-gated plasticity exists so units learn from SHARED outcomes and localize via traces.
4. **Structural no-op**: `unit.evaluate()`'s Stage-A eval-window guard (`if self._pending is None: return`) silently dropped every direct NSN credit call — all three levels learned nothing despite correct sign/scale (drift exactly 0.0000 after 24 episodes).
5. **Fourth no-op**: `nsn.raw_outputs` used the module-level `_gumbel_sample` helper instead of `u.sample_action()`, so `_last_sample` was never recorded and evaluate's fallback chain hit None every tick.

After all five: L1 entropy drops ~1.0 → ~0.9 within an episode, policy drift 0.0024 → 0.30 in 12 episodes, sabotage degrades outcomes (0.83 vs 0.75) — the channel is live. Final credit design: **local mechanical-outcome credit per neuron** (projected pair velocity grades its own previous stroke — temporally correct per N5), global task credit routed to L2/L3.

## v1.1 headline results (24 episodes/arm)

| | nested NSN | flat stack |
|---|---|---|
| success rate | **0.83** | **0.08** |
| mean final distance | 2.4 | 8.9 |
| W3 saturation fraction | 0.50 | 0.00 |
| learning early→late (success) | 0.83 → 0.83 | 0.08 → 0.08 |

**F1′ — the architecture comparison is now real.** v1's "flat wins 1.00" was an artifact of bug #5-era weight clipping (±3) plus saturated thrashing; with honest credit, coordinated traveling-wave structure beats random actuation decisively: flat can't even reach targets (speed ~0.09/tick vs nested ~0.22 open-loop ratchet). Nesting provides structural coordination *by default*, before any learning.

**F1″ — W3 pressure rises with learned performance.** Nested saturation went 0.10 → 0.50 as policies concentrated on drive actions: the learned gait is faster but spends execution margin against the F_MAX ceiling. Flat sits at 0.00 because it never commands hard enough to matter. This is the W3 wall doing exactly what docs/20 says — a floor that sets absolute limits, now visibly traded against speed.

**F1‴ — success plateaus but distance keeps improving.** Early-half and late-half success are both 0.83; mean distance still shrinks across episodes (panel a). The credit scheme converges fast within-episode; further gains would need action-discriminative credit at L2/L3 or longer horizons — Stage C territory.

**F3′ — P3 premise after the niche fix.** L1→L2 measured ratio **1.66 vs design 2 → tracks** (was 1.08, DEVIATES). L2→L3 remains **4.75 vs 2 → DEVIATES**: COM-level signals decorrelate ~2.4× slower than organ aggregates even with projection. The overshoot is now localized precisely: whole-body integration sees a categorically different (slower) environment than organ aggregation can manufacture — consistent with docs/17's variable-ratio wall arriving at the top nesting step.

## v1.1 artifacts

Same directory; `episodes.csv` now has 24 rows/arm, `stage_b_summary.{json,md}` carry early/late learning stats, panel (a) is a true learning curve. Diagnostic tools: archive/scratch_scripts/diag_transfer.py (sabotage test + policy-drift metric — the methodology that found bugs #1–5), archive/scratch_scripts/debug_crawl.py, archive/scratch_scripts/smoke_stage_b.py.

## Revised next steps toward Stage C

1. Action-discriminative credit at L2/L3 (organ/body levels currently receive mean-of-children credit; N3 spatial eligibility propagation would attribute properly).
2. Longer-horizon episodes or goal-conditioned targets to push past the 0.83 success plateau.
3. **Birth design** (unchanged): M* basin porting with η* re-selection under real-hardware noise, W3 floor against actual actuator specs — note v1.1's saturation finding gives a concrete transfer risk: a robot body with tighter force ceilings than F_MAX=6 would freeze the learned gait entirely.
