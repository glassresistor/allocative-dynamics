# Study 9 — N6 repair: traces as complement to Fisher?

**Run:** 2026-12-25 23:24 · **Reproduce:** `python3 falsification_studies/study9_n6_repair.py`

## Sweep (4 betas x 3 kappas x 2 stim modes, 12 seeds/config)

| config | naive | trace | EWC | hybridA | hybridB | tr−naive CI95 | hybA−EWC CI95 |
| :-- | --: | --: | --: | --: | --: | :-- | :-- |
| b0.5_k0.12_per_step | 0.002 | 0.674 | 0.417 | 0.871 | 0.854 | [+0.656,+0.688] | [+0.425,+0.485] |
| b0.5_k0.12_event | 0.002 | 1.000 | 0.417 | 1.000 | 1.000 | [+0.997,+0.998] | [+0.569,+0.599] |
| b0.5_k0.3_per_step | 0.002 | 0.691 | 0.417 | 0.878 | 0.866 | [+0.674,+0.703] | [+0.433,+0.492] |
| b0.5_k0.3_event | 0.002 | 0.969 | 0.417 | 0.997 | 0.981 | [+0.958,+0.975] | [+0.565,+0.595] |
| b0.5_k0.6_per_step | 0.002 | 0.004 | 0.417 | 0.267 | 0.264 | [+0.002,+0.002] | [-0.252,-0.050] |
| b0.5_k0.6_event | 0.002 | 0.003 | 0.417 | 0.408 | 0.408 | [+0.000,+0.001] | [-0.010,-0.008] |
| b0.7_k0.12_per_step | 0.002 | 0.609 | 0.417 | 0.833 | 0.804 | [+0.590,+0.625] | [+0.385,+0.450] |
| b0.7_k0.12_event | 0.002 | 0.982 | 0.417 | 0.999 | 0.990 | [+0.973,+0.987] | [+0.566,+0.597] |
| b0.7_k0.3_per_step | 0.002 | 0.644 | 0.417 | 0.854 | 0.832 | [+0.625,+0.658] | [+0.408,+0.470] |
| b0.7_k0.3_event | 0.002 | 0.083 | 0.417 | 0.507 | 0.459 | [+0.076,+0.086] | [+0.076,+0.103] |
| b0.7_k0.6_per_step | 0.002 | 0.003 | 0.417 | 0.363 | 0.361 | [+0.001,+0.001] | [-0.115,-0.022] |
| b0.7_k0.6_event | 0.002 | 0.003 | 0.417 | 0.399 | 0.399 | [+0.000,+0.000] | [-0.018,-0.016] |
| b0.85_k0.12_per_step | 0.002 | 0.549 | 0.417 | 0.720 | 0.749 | [+0.527,+0.568] | [+0.161,+0.393] |
| b0.85_k0.12_event | 0.002 | 0.394 | 0.417 | 0.798 | 0.687 | [+0.379,+0.404] | [+0.366,+0.397] |
| b0.85_k0.3_per_step | 0.002 | 0.004 | 0.417 | 0.300 | 0.296 | [+0.002,+0.002] | [-0.220,-0.018] |
| b0.85_k0.3_event | 0.002 | 0.003 | 0.417 | 0.411 | 0.411 | [+0.000,+0.000] | [-0.006,-0.005] |
| b0.85_k0.6_per_step | 0.002 | 0.003 | 0.417 | 0.399 | 0.399 | [+0.000,+0.000] | [-0.018,-0.016] |
| b0.85_k0.6_event | 0.002 | 0.003 | 0.417 | 0.401 | 0.401 | [+0.000,+0.000] | [-0.017,-0.015] |
| b0.95_k0.12_per_step | 0.002 | 0.007 | 0.417 | 0.408 | 0.398 | [+0.004,+0.005] | [-0.011,-0.007] |
| b0.95_k0.12_event | 0.002 | 0.004 | 0.417 | 0.407 | 0.407 | [+0.001,+0.001] | [-0.011,-0.008] |
| b0.95_k0.3_per_step | 0.002 | 0.003 | 0.417 | 0.306 | 0.304 | [+0.001,+0.001] | [-0.216,-0.009] |
| b0.95_k0.3_event | 0.002 | 0.003 | 0.417 | 0.415 | 0.415 | [+0.000,+0.000] | [-0.002,-0.001] |
| b0.95_k0.6_per_step | 0.002 | 0.003 | 0.417 | 0.402 | 0.402 | [+0.000,+0.000] | [-0.016,-0.014] |
| b0.95_k0.6_event | 0.002 | 0.003 | 0.417 | 0.401 | 0.401 | [+0.000,+0.000] | [-0.016,-0.014] |

## Pre-registered verdicts (frozen in docstring)
- **V-HYB** (b0.5_k0.12_per_step): COMPLEMENT — hybrid-A beats pure EWC at its best config (CI>0)
- **V-SWEEP:** boundary exists in both modes — protected configs: event 5/12, per-step 5/12

## Post-hoc robustness addenda (qualify, do not revise, the frozen verdicts)
- **V-HYB distribution:** hybridA beats pure EWC in only 10/24 configs and LOSES to it in 14/24 — complementarity is config-dependent (slow-propagation regime), not general. The single-config rule fired on a favorable point; do not cite 'COMPLEMENT' without this line.
- **Metric-artifact guard** (final-task MSE after sequential training; lower = better learning of the CURRENT task):

  - per_step b=0.5 k=0.12: naive=0.0006 trace=0.1764 ewc=0.18 hybridA=0.1435
  - per_step b=0.95 k=0.12: naive=0.0006 trace=0.0013 ewc=0.18 hybridA=0.1672
  - event b=0.5 k=0.12: naive=0.0006 trace=0.1104 ewc=0.18 hybridA=0.1116
  - event b=0.95 k=0.12: naive=0.0006 trace=0.0006 ewc=0.18 hybridA=0.1685

  **Reading:** in the protected region (b=0.5), trace/hybridA retention ≈1.0 coexists with final-task MSE ~0.12–0.19 vs naive's ~0.0006 — their 'perfect protection' partly reflects UNDERFITTING new tasks, not free lunch. At native b=0.95 traces learn fine (MSE ~0.001) but retain nothing. The retention-only metric overstates protection in the slow-propagation regime; any future claim from Study 9's protected region must carry this tradeoff.

## Honest caveats
- Linear chain substrate; tests computational complementarity only, not wet biology.
- hybridA/hybridB share EWC's Fisher estimation; a fair 'traces-only' comparison is the trace rule itself.
- Bootstrap CIs from 4k resamples of 12 paired seeds — wider than Study 1/4 (more configs).
