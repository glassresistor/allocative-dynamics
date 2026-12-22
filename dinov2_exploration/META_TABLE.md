# META_TABLE — JEPA/PRH literature × SCAD+ predictions

Registry v1.0 · rendered 2026-12-22 · protocol: docs/25 §3

**Verdict counts:** CAUTION: 1, COMPLEMENTS: 1, CONSISTENT-WITH: 2, ORTHOGONAL: 1, PENDING-INTERNAL-RUN: 2, SUPPORTS: 4, TENSION: 1

## META
| Source | Observable (rule M-1) | Verdict | Strength | Rationale |
|---|---|---|---|---|
| [prh-jepa-2610.39302](https://arxiv.org/abs/2610.39302) — Proving and Improving the Platonic Representation Hypothesis with JEPAs | cross-modal alignment measured functionally: CIDEr .838 captioning after one rotation; pair-free ImageNet-100 top-5 (64% vs <=56% for LLMs up to 8B) | :white_check_mark: SUPPORTS | strong | Good views => alignment up to rotation with 42x fewer samples; formal precedent that view/objective structure dominates raw scale (docs/07 meta-thesis). |
| [prh-2405.07987](https://arxiv.org/abs/2405.07987) — The Platonic Representation Hypothesis | convergence surveys + mKNN cross-modal alignment (similarity proxy) | ~ CONSISTENT | weak | Both posit representation determined by environmental statistics; PRH=convergence across models vs SCAD+=preservation across nesting. Origin of the mKNN metric later constrained by Plato's Key. |

## P1
| Source | Observable (rule M-1) | Verdict | Strength | Rationale |
|---|---|---|---|---|
| [prh-jepa-2610.39302](https://arxiv.org/abs/2610.39302) — Proving and Improving the Platonic Representation Hypothesis with JEPAs | none applicable — convergence across models, not composition across depth/scales | o ORTHOGONAL | moderate | Does not test alpha_n=alpha_0 or nesting; archive as scope boundary to prevent overclaiming. |
| [platos-key-2026-11-25](https://hazyresearch.stanford.edu/blog/2026-11-25-platos-key) — Plato's Key: The Shared Geometry of Language Models | functional transfer accuracy (40.3% median rotation vs 56.5% self-swap); mKNN layer selection at ~2/3 of functional-selection accuracy | ! TENSION | strong | Geometric similarity != functional interchangeability => metric rule M-1: Prediction 1's rate proxy must be a tracking/decoding-quality measure, never an embedding-similarity proxy. |

## P2
| Source | Observable (rule M-1) | Verdict | Strength | Rationale |
|---|---|---|---|---|
| [dinov2_exploration/flat_vs_body_sim.py]() — dinov2_exploration/flat_vs_body_sim.py | internal simulation (additive layer): G* floor, controller-only generativity index, tracking maintenance under sigma_body dose-response; 60 seeds/condition; golden-hash determinism check | ... PENDING | n/a | First run results recorded in dinov2_exploration/RESULTS.md; promotion into scored rows happens at quarterly review per M-3 (no self-scoring before the run completes). |

## P3
| Source | Observable (rule M-1) | Verdict | Strength | Rationale |
|---|---|---|---|---|
| [platos-key-2026-11-25](https://hazyresearch.stanford.edu/blog/2026-11-25-platos-key) — Plato's Key: The Shared Geometry of Language Models | dark-memory unlock: rotated donor key recovers 24.5% of stored-but-unrecalled facts with zero weight updates (controls <=9.2%) | :white_check_mark: SUPPORTS | moderate | What is exploitable depends on report/readout geometry as much as weights — supports requirement (iv): goal-level self-report sets rho_env. |

## N5
| Source | Observable (rule M-1) | Verdict | Strength | Rationale |
|---|---|---|---|---|
| [impossibility-2612.26987](https://arxiv.org/abs/2612.26987) — Why JEPA and LeJEPA Can Fail at Every Global Optimum (Lean-verified) | constructed stationary process: input permits 99% accuracy while every globally optimal predictive code permits 1%; action-conditioned loss can select a control-useless code | :white_check_mark: SUPPORTS | moderate | Predictive-only loops lack consequence grounding — aligns with the retrospective-vs-predictive distinction (N5). Lean-verified counterexamples, same formal register as corpus AUDIT_LEDGER. |

## N6
| Source | Observable (rule M-1) | Verdict | Strength | Rationale |
|---|---|---|---|---|
| [lejepa-2511.08544](https://arxiv.org/abs/2511.08544) — LeJEPA: Provable and Scalable Self-Supervised Learning Without the Heuristics | objective-level distributional anti-collapse (SIGReg matches embeddings to isotropic Gaussian) | + COMPLEMENTS | strong | Different failure channels: N6 is update-rule-level against interference/basin escape; SIGReg is objective-level against dimensional collapse. Complementary, not competing (docs/12 addendum). |

## DIAG
| Source | Observable (rule M-1) | Verdict | Strength | Rationale |
|---|---|---|---|---|
| [dinov2-2304.07193](https://arxiv.org/abs/2304.07193) — DINOv2: Learning Robust Visual Features without Supervision | cross-distribution feature robustness without finetuning; alignment anchor in 2610.39302 | :white_check_mark: SUPPORTS | moderate | Two-sided exemplar: elite pattern matcher that maintains but does not grow (no body, no path-dependent updates, no retrospective loop). Capability caveat: representation quality scales fine in flat stacks — failure claim is about generativity/nesting only. |
| [dinov2_exploration/dinov2_probe_real_checkpoint.py]() — Internal: frozen DINOv2-small novelty-under-shift probe (bounded one-shot) | frozen DINOv2-small CLS embeddings: median kNN cosine distance to clean reference under noise/brightness shift; pre-registered C1 smoothness / C2 sensitivity / C3 distinguishability criteria fixed before first run | ... PENDING | n/a | Diagnostic-side test of the flat-stack picture (not Prediction 2). Results in PROBE_RESULTS.md; scoring at quarterly review per charter §3. Brightness family partly in-distribution for DINOv2 augmentation — descriptive only. |

## HYGIENE
| Source | Observable (rule M-1) | Verdict | Strength | Rationale |
|---|---|---|---|---|
| [impossibility-2612.26987](https://arxiv.org/abs/2612.26987) — Why JEPA and LeJEPA Can Fail at Every Global Optimum (Lean-verified) | provable objectives can admit task-useless optima at every global optimum | (!) CAUTION | strong | Qualifies any 'provable anti-collapse' claim incl. LeJEPA/SIGReg: cite with scope conditions, mirroring corpus discipline. |

## OTHER
| Source | Observable (rule M-1) | Verdict | Strength | Rationale |
|---|---|---|---|---|
| [s2jepa-2612.29447](https://arxiv.org/abs/2612.29447) — S²-JEPA: Self-Sparsifying Representations in JEPAs (ICLR 2027) | sparsity cliff as optimization cost recoverable by curvature-paced adaptation (+10 pts ImageNet-1K at 95% sparsity) | ~ CONSISTENT | weak | Analogy only: 'structural constraint, not capacity limit' rhymes with the two walls; kappa (condition number) != sparsity level — never equate in citations. |

## Metric rules (pre-registered)
- **M-1**: Functional probes only for P1-type rate claims; embedding-similarity proxies (mKNN, cosine of embeddings) inadmissible as sole evidence — Plato's Key showed mKNN selects transfer layers at ~2/3 the accuracy of functional selection.
- **M-2**: Every SUPPORTS citation must carry its scope boundary attached in outbound material.
- **M-3**: Verdict changes require new evidence against the observable definition, never framing disagreement; refinements/retirements only at quarterly review with >=2 independent sources.

## Evolution log
- v1.0 (2026-12-22): Initial registry: 7 external sources, 11 rows; metric rules M-1..M-3; freeze rule per doc 25 §3.4.
- v1.1 (2026-12-22): Added REVIEW_CHARTER.md (quarterly cadence anchored to registry creation: first window opens 2027-03-08, target 2027-03-25); added PENDING row for the bounded DINOv2 real-checkpoint probe; append-only ingestion per charter §2.

**Freeze rule:** Per doc 25 §3.4: formal/ Lean sources, digital_maps.py, theorem statements and README claim statuses are FROZEN until an explicit review cycle. This registry is additive.
