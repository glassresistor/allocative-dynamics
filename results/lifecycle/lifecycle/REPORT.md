# Lifecycle run report — pupate → rebuild → birth as one pipeline

**Run:** 2026-12-22, `python3 scad_life/experiments/run_lifecycle.py` (~24 s; deterministic seeds — arm statistics stable across reruns).
**Code:** `scad_life/metamorphosis.py` (H-M mapping, seed sampling, seeded NSN), runner `run_lifecycle.py`. Builds on Stages A/B/C modules unchanged.

## Pipeline

```
Phase A  PupaWorld(scarcity=2.2, 32 founders, 1500 ticks) -> survivors
Mapping  larva {forage,store,grow} -> motor {drive,brake,hold}   (H-M hypothesis)
Phase B  two sim-body-trained NSNs, identical budget (8 x 400):
           lifecycle arm : L1 seeded from larva priors
           sim_trained   : uniform init (Stage C source recipe)
Phase C  robot body birth, three arms, identical adaptation:
           eta=0.01, motor_noise=0, targets (8,16), ROBOT_KW specs
```

## Results

| arm | success | mean dist | saturation |
|---|---|---|---|
| lifecycle (larva-seeded) | 0.50 | 3.4 | 1.00 |
| sim_trained (uniform init + training) | 0.33 | 3.6 | 1.00 |
| **random_init (Dirichlet, untrained)** | **0.67** | **2.4** | 1.00 |

Phase A: 400 survivors from 32 founders — but only **2 lineage roots**, so the 8 seeded neurons cycle through ~2 distinct priors (near-clones). Saturation is 1.00 for every arm, reproducing Stage C's universal W3 binding on this robot spec.

## Q1 — does developmental carryover confer a birth advantage? NO (three-way verdict)

Lifecycle beats sim_trained by +0.17 but **loses to random init by −0.17**. The earlier two-arm verdict logic ("CONFERS an advantage") was corrected after the fact: comparing only against sim_trained overclaims whenever untrained initialization happens to do well — and Stage C's panel B null result predicted exactly this shape. On this body spec, developmental history provides no measurable benefit over starting from scratch; random init is currently the strongest baseline tested anywhere in the corpus.

## Q2 — does larval structure survive birth? Retention 0.965, but interpret it carefully

Per-neuron cosine(larva prior, final robot policy): 0.93–0.99, mean **0.965**. However, sim_trained's overlap with its own starting policies is **0.999** — at eta=0.01 adaptation barely moves anything in any arm. High retention therefore measures transfer *fidelity* through birth, not restructuring under adaptation. A meaningful M*-basin persistence test needs larger η or a noisier body where plasticity actually bites; until then Q2 is uninformative by construction, and that is stated rather than celebrated.

## H-M mapping status: not exonerated, not condemned

The weak/mixed verdict applies equally to "the forage→drive/store→brake/grow→hold correspondence is wrong" and "carryover doesn't matter on this body." Disentangling them needs a **shuffled-priors control arm** (same priors, randomly permuted across neurons): if shuffled does as well as matched, the mapping carries no information; if worse, H-M has signal even though absolute advantage over random is absent.

## Open items for iteration

1. Shuffled-prior control (above) — isolates mapping value from carryover value.
2. Larger η / motor-noise sweep on robot body so adaptation restructures policies and retention becomes a real test.
3. Phase A diversity: 400-cap pupa converges to ~2 roots; longer scarcity phase or lower division pressure would keep multiple lineages alive to seed from (sample_seeds' root-diversity promise currently unmet).
4. Stage C's non-ported arm was actually UNIFORM init, not random — this runner fixes the label with Dirichlet samples; retroactively worth noting in stage_c_results when that report is next touched.

## Reproduce

```
cd <repo root> && python3 scad_life/experiments/run_lifecycle.py   # ~24 s; writes this directory
```
Artifacts: lifecycle_summary.{json,md}, lifecycle_overview.png (three-arm comparison + per-neuron retention bars).
