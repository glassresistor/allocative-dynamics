# Lifecycle run summary (pupa -> rebuild -> birth)

## Phase A: 400 survivors from 32 founders, 2 lineage roots

- WARNING: only 2 distinct lineages among the 8 seeded neurons (cyclic assignment) — priors are near-clones; diversity caveat applies to Q1/Q2

## Phase C arms (identical adaptation config)

- **lifecycle**: success 0.50, dist 3.4, saturation 1.00
- **sim_trained**: success 0.33, dist 3.6, saturation 1.00
- **random_init**: success 0.67, dist 2.4, saturation 1.00

## Q1 — does development confer transfer advantage?
mixed/weak signal: lifecycle 0.50 vs sim-trained 0.33 vs random 0.67 — no clear provenance advantage; consistent with Stage C panel B null result

## Q2 — retention of larval structure through birth
larval structure retention after birth: 0.965 >=0.9: persisted nearly intact; 0.7-0.9: partially survived; <0.7: did not survive adaptation
- per-neuron retention: [0.929, 0.982, 0.974, 0.957, 0.991, 0.975, 0.928, 0.986]
- sim_trained overlap with its own start: 0.999 — adaptation at eta=0.01 barely moves policies, so high retention measures transfer FIDELITY through birth, not restructuring under adaptation; a meaningful basin-persistence test needs larger eta or a noisier body where adaptation actually bites

- three-way reference: lifecycle 0.50 vs sim_trained 0.33 vs random_init 0.67

## Caveats

- H-M mapping (forage->drive, store->brake, grow->hold) is a labeled
  hypothesis; an adverse Q1 verdict indicts the mapping OR the carryover.
- Adaptation config fixed at eta=0.01, noise=0.0:
  Stage A found gentle adaptation wins when transfer is good, so arms
  differ mainly through INITIAL policy quality — which is the point.
- n=6 episodes/arm; small-sample noise around common regimes expected.