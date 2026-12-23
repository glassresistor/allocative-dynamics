# SCAD Applied Blindly to Cellular Memory Across the Butterfly Life Cycle

Params: eps_floor=0.10; kappa_eff per task are documented assumptions.
Reproduce: `python3 formal/scad_butterfly_memory.py`. Figure: `butterfly_memory.png`.

## Tightness ranking (channel budget alpha = tau_env/tau_loop)
| task | alpha | kappa_crit (wall) | kappa_eff~ | R trained (nats/cyc) | wall type |
|---|---|---|---|---|---|
| eclosion_gate | 5.0 | 4.42 | 4 | 0.1050 | W4 discrete gate |
| nectar_handling | 30.0 | 26.07 | 8 | 0.0816 | continuous W2 |
| migration_timing | 36.0 | 31.28 | 2 | 0.1244 | ultra-loose + seasonal deadline |
| larval_foraging | 40.0 | 34.75 | 3 | 0.1163 | loose continuous |

## The metamorphosis constraint (W3-substrate)

- Larval MAP traces on histolyzed tissue: survival through a ~14 d pupa ~ 6e-5 -> effectively ZERO.
- Consolidated onto persistent anlagen with half-life matched to pupal duration:retention>50% requires t_half >= T_pupa (~14 d).

**Core structural claim:** memory across metamorphosis is not a property of the trace;
it is a property of WHICH SUBSTRATE the trace is consolidated onto (N6 tag-overlap rule: interference bounded by overlap -> pupal consolidation must run on non-dissolving tissue).
## Forward predictions (held out as post-hoc test)
- **P1_larval_motor_memories_lost**: Memories tied to larva-specific motor circuits (posture, escape routes, silk-laying sequences) should NOT survive eclosion: the plant executing them is digested. Testable by conditioning larval escape behavior and testing adult performance.
- **P2_associative_memory_retained**: Odor/food associations mapped onto persistent anlagen (mushroom-body primordia, imaginal-disc-derived antennal circuitry) SHOULD survive pupa. Test: proboscis-extension conditioning as larva -> retention at eclosion.
- **P3_eclosion_is_W4**: Eclosion is a discrete all-or-nothing gate (W4), not continuous tracking: mistimed emergence = wing failure, not slower performance. Prediction: stress during the soft-cuticle window produces binary defects, not graded ones.
- **P4_nectar_tighter_than_larval**: By tightness ranking (alpha=30 vs 40 for larva), adult nectar learning sits in a tighter channel budget: less online rescue -> more pure prediction. Prediction: adults show flower-constancy as one-shot, predictive learning while larvae can afford slow trial-and-error on forgiving plants.
- **P5_halflife_pupalmatched**: Cross-species: retention across pupa should scale with the pupal-duration-matched decay of consolidated traces -- long-pupa species retain more than short-pupa species at equal consolidation strength. Testable across Lepidoptera.

## Where SCAD is wrong / strained (the informative part)
1. **var2 divergence at ultra-loose alpha:** with naive ms-loop anchors for the larva
   (alpha~36000), eta->2 makes var2 diverge and R collapses to 0. The formula needs a floor
   on mu_min or an explicit 'no online rescue needed' branch for ultra-loose channels.
2. **W4 gates are not ordered by continuous R:** the eclosion gate has higher trained R than
   nectar handling despite being tighter -- because it is discrete (mistimed = failure, not
   degraded performance). Same lesson as doc 22's swallow: treat gates as gated sequences.
3. **No PRECOICIAL/ALTRICIAL-style parameter for development:** like the whale miss (doc 22),
   SCAD has no knob distinguishing 'memory must be ready at a hard developmental deadline'
(eclosion) from 'memory can accrue slowly' (larval foraging). P5 proposes the fix:
   pupal-duration-matched decay constants.
