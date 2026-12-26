# Study 7 — P3 cross-scale timescale ratios (pre-registered)

**Run:** deterministic seed 20261225; N_MC=8000. **Reproduce:** `python3 falsification_studies/study7_p3_cross_scale_ratios.py`

## Anchor table (frozen; flags per corpus discipline)
- **L0** yeast single-cell metabolic loop (galactose depletion): tau_loop=10800s, tau_env=28800s — LIT loop (docs/36), LIT-ish env (PLoS Comput Biol 2015 depletion rates)
- **L1** insect individual foraging trip / learning cycle: tau_loop=7200s, tau_env=86400s — ASSUMED loop from trip-scale literature; LIT env order-of-magnitude
- **L2** honeybee colony resource flow / decision-making: tau_loop=259200s, tau_env=2592000s — ASSUMED loop from colony-decision literature; LIT env seasonality
- **L1b** [sensitivity arm only] neural/dendritic integration -> circuit level: tau_loop=0s, tau_env=180s — LIT loop (dendritic computation); ASSUMED env — excluded from central verdict

## Central-chain results (L0 -> L1 -> L2)

| pair | r = loop ratio | s = env ratio | m = s/r | log m |
| :-- | --: | --: | --: | --: |
| L0->L1 | 0.67 | 3.0 | 4.500 | +1.504 |
| L1->L2 | 36.00 | 30.0 | 0.833 | -0.182 |

alpha_0 (L0) = 2.67; trajectory: [12.0, 10.0]

## Monte Carlo verdicts
- **V-P3a_central_cancellation:** `{"status": "INCONCLUSIVE-TOLERANCE-MAP", "median_abs_log_m_measured_pairs": 0.843, "m_values": [4.5, 0.833], "alpha_trajectory_from_L0": [12.0, 10.0], "mc_P_alpha_below_1_at_colony_level": 0.1905}`
- **V-P3b_falsifier_check:** `{"median_abs_log_m_gt_1": false, "mc_P_W1_failure_central": 0.1905}`
- **sensitivity_L1b_neural_arm:** `{"P_alpha_below_1_with_assumed_neural_row": 0.231, "note": "L1b env anchor is ASSUMED; arm reported for transparency only"}`
- **tolerance_map_required_resolution:** `{"1.00x_halfdecade": 0.185, "0.50x_halfdecade": 0.0377, "0.25x_halfdecade": 0.0003}`

## Interpretation (post-hoc; frozen verdicts stand as reported above)
- Chain-level falsifier did NOT fire (median |log m| = 0.84 < 1.0), but ONE pair exceeds the ~2x per-pair tolerance: **L0->L1** with m = 4.50. That mismatch rests on mixed-provenance anchors (yeast tau_loop ~3h from docs/36; insect trip-scale loop ASSUMED), so it is a candidate for measurement, not yet a refutation of P3. - The other pair (L1->L2) nearly cancels (m = 0.83): colony decision-making timescale (~days) tracks individual loop time (~hours x k) about as well as P3 requires — encouraging, but one good pair is not a chain.
- Tolerance map: at the current half-decade anchor uncertainty, W1-failure probability at colony level is 19%; halving log-spread drops it to ~4%, quartering to ~0.03%. **The designated P3 measurement must resolve adjacent-level tau_env/tau_loop ratios to better than ~2x before W1 predictions carry weight** — this converts docs/17's open question into a quantitative spec.
- What would flip the verdict: measured insect individual learning/tracking loop times and colony resource-flow decision timescales from the cited literature families (docs/35 §2.1). Until then this stands as 'P3 neither supported nor falsified at anchor resolution; first cross-scale attempt shows one 4.5x mismatch on an assumed-anchor pair.'
