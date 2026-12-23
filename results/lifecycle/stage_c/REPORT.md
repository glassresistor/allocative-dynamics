# Stage C (birth into robot body) — first run report

**Run:** 2026-12-22, `python3 scad_life/experiments/run_stage_c.py` (~25 s; two consecutive full runs reproduced identical panel B/C numbers — deterministic seeds).
**Code:** `scad_life/transfer.py`, parameterized `plant.py` / `nsn.py` / `body_sim.py`; runner `run_stage_c.py`. Probe tool: archive/scratch_scripts/smoke_stage_c.py (reachability check before trusting panel B).

## What this stage tests

The transfer problem from docs/20 §3 and Theorem III, operationalized as three falsifiable predictions:
- **A:** eta* is an INTERIOR optimum under motor noise (tracking bias ↓ in η vs misadjustment variance ↑ in η → robustness-weighted peak).
- **B:** a robot body with tighter force ceilings freezes the learned gait below some ceiling that random-init practice cannot avoid (W3 untrainable floor, informed by Stage B F1″'s saturation finding).
- **C (N6 corollary):** sleep-batched consolidation helps MORE when pathway overlap is high (ported policies) than low (randomized init), because interference scales with shared plastic pathways.

## Architecture

- **Robot body:** `ROBOT_KW = {f_max: 3.0, b_fwd: 0.4, b_back: 2.5, k_s: 18.0}` — SIM stand-in for real-hardware specs; F_MAX halved per F1″ (learned gait spends execution margin), friction/damping retuned slower/heavier.
- **Porting:** L1 policy simplices only; eligibility traces M reset to zero (substrate-specific memory — a new body has no history to gate against). Porting M is a listed ablation.
- **Overlap metric:** mean cosine similarity between ported and post-adaptation policies = the pathway-overlap measure C needs.
- **Sleep mode:** `sleep_interval=25` batches L1 credit (accumulate → apply mean at boundary), serializing interference like an offline consolidation phase. True replay of stored actions via N3 spatial traces is Stage C+.

## Results — three honest verdicts, two predictions NOT confirmed

### Panel A: no interior eta* observed — transfer makes adaptation rate nearly irrelevant

eta* = 0.003 (grid edge) at BOTH noise levels across the extended grid {0.003…0.1}. With ported policies already near-optimal for the robot body (final overlap ~0.98), success improves monotonically as adaptation gets gentler: there is no policy-body mismatch large enough to re-basinize, so Theorem III's tension never manifests. **Interpretation:** eta* selection matters at birth only when the new body sits far from the sim basin; on this spec, "don't disturb what transferred" wins. To make the tension observable we would need a larger body change (e.g., inverted friction asymmetry) or a deliberately undertrained source.

### Panel B: W3 binds UNIVERSALLY on this spec — and transfer conferred no measurable advantage

Saturation ≈ 1.0 at every force ceiling for both arms: the robot retuning (k_s=18, b_fwd=0.4) pushes muscles to their cap regardless of F_MAX ∈ {6, 4.5, 3}. Success rates are comparable ported-vs-random at every ceiling (1.0/1.0, 0.67/0.83, 0.67/0.50 — n=6 noise around a common regime). Two candidate explanations, both unadjudicated: (a) friction rectification does the locomotion work and gait quality barely matters here; (b) the source was undertrained (8×400 ticks vs Stage B's 24×800). **A longer-source ablation is required before claiming either.** The predicted "freezing below ceiling X" pattern did not appear — on this body there is no execution margin anywhere, so W3 operates as a universal tax rather than a selective floor.

### Panel C: N6 corollary REFUTED at this scale — direction reversed, but coherently

Sleep benefit (online_dist − sleep_dist): **high overlap −0.78 (sleep HURTS), low overlap +0.38 (sleep HELPS)** — opposite of the stated corollary in both conditions. The reversal is consistent, not noise: batched consolidation helps when plasticity demand is high and pathways are diverse (random-init's fast early learning benefits from interference serialization) but hurts converged policies (averaging delays small per-tick updates that a near-optimal ported policy needs). **Refined claim for the corpus:** sleep scales with *plasticity demand × pathway diversity*, not raw overlap alone — high-overlap regimes may want consolidation OFF or at lower frequency.

## Caveats (honest status)

- n=6 episodes/config; variance estimates noisy. Panel A's eta* is a grid-edge argmax, flagged as such rather than dressed up as an interior optimum.
- eta_adapt applied to L1 only; L2/L3 keep Stage B defaults.
- target_range fixed (8,16); smoke tests confirmed bodies reach near it (distances 1.3–3.4), so panel B differences are not reachability artifacts.
- Robot body is a SIM stand-in; real-hardware specs replace ROBOT_KW wholesale at birth time.

## Next steps

1. **Longer-source ablation** for panel B's transfer question (source 24×800 vs 8×400) — adjudicates friction-rectification vs undertrained-source.
2. **Larger-mismatch birth** to make Theorem III's eta* tension observable (panel A design fix).
3. **End-to-end lifecycle run**: chain Stage A pupa → Stage B rebuild → Stage C birth as one continuous simulation — the original a/b/c arc, with policies carrying across all three stages instead of retrained sources per stage.

## Reproduce

```
cd <repo root> && python3 scad_life/experiments/run_stage_c.py   # ~25 s; writes this directory
python3 archive/scratch_scripts/smoke_stage_c.py                    # reachability probe (~3 s)
```
Artifacts: panel_A_eta_tension.csv, panel_B_w3_floor.csv, panel_C_sleep_overlap.csv, stage_c_summary.{json,md}, stage_c_overview.png.
