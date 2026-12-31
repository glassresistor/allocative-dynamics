# SCAD Corpus Atlas — theorem cards, proof routes, and the module dependency map

*Status: Phase A deliverable 3 of the cross-system plan ([docs/53](53_cross_system_transfer_adjudication.md)). Methodology note: this atlas is an INDEPENDENT implementation adapted from the general concept described in the external report; the two atlas repositories it cited (`KokunoYumeto/gln-atlas`, `leenathomas01/gln-proof-forensics`) are 🔴 unverified citations per docs/53 §1 — nothing here is copied from them. Every declaration name below was extracted mechanically from the current tree on Dec 30, 2026 (no reconstruction from memory).*

---

## 1. Module dependency graph (exact internal edges)

```
bridge_types ──▶ scad_monoid ──▶ scad_forcing ──▶ one_sided_walls          [transfer chain, 4 modules]
adelic_nesting · unit_hierarchy · nesting_taxonomy · nesting_classifier ·
fitness_formal · metabolic_plasticity                                        [independent, Mathlib-only]
```

| Module | Lines | Internal imports |
| :-- | --: | :-- |
| `bridge_types.lean` | 119 | scad_monoid |
| `scad_monoid.lean` | 196 | scad_forcing |
| `scad_forcing.lean` | 167 | one_sided_walls |
| `one_sided_walls.lean` | 267 | — (Mathlib) |
| `adelic_nesting.lean` | 209 | — (Mathlib) |
| `unit_hierarchy.lean` | 963 | — (Mathlib) |
| `nesting_taxonomy.lean` | 170 | — (Mathlib) |
| `nesting_classifier.lean` | 188 | — (Mathlib) |
| `fitness_formal.lean` | 582 | — (Mathlib) |
| `metabolic_plasticity.lean` | 470 | — (Mathlib) |

The transfer chain is deliberately linear: the interface layer (`bridge_types`) knows about exactly one module below it, so a regression in any link shows up as a build failure at a known point rather than diffuse breakage.

## 2. Theorem cards by module

### `one_sided_walls` — wall certificates and anchor invariance (Proposal 1)
| Declaration | Role |
| :-- | :-- |
| `alphaAt`, `driftUpTo`, `contraction`, `totalContraction` | budget observation, log-drift accumulation, per-level contraction bookkeeping |
| `wall_cross_iff_drift_lt` | crossing criterion as a drift inequality — the wall's analytic core |
| `one_sided_wall_certificate` | one-sided certificate: bounded drift ⇒ never crosses within horizon |
| `never_crossed_geometric_tail` | geometric-tail specialization (constant profile m < 1) |
| `size_controls_divisibility` | size-vs-divisibility control linking scale to fragment structure |
| **`crossing_criterion_anchor_invariant`** | **Theorem C**: re-anchoring cannot change any crossing prediction — the forcing-invariance standard |
| `wall_cross_anchor_invariant` | Theorem C as an iff on the criterion itself |

### `scad_forcing` — admissible perturbations and the bounded fragment (Proposal 3)
| Declaration | Role |
| :-- | :-- |
| `Hierarchy`, `AdmissiblePerturbation`, `idTwist`, `obsFrom` | anchor-twist class 𝔽 and observer-indexed observations |
| `twist_composition` | twists compose to a single twist by the sum — directedness, not an arbitrary relation |
| `perturbation_invariance` | re-basing the clock reproduces shifted predictions exactly (Theorem C repackaged) |
| `wall_freedom_invariant` | wall-freedom survives every admissible re-anchoring |
| `RationalHierarchy`, `ratObs`, `ratObs_cast` | exact-ℚ observation machinery for decidability work |
| `CoherenceRequirement`, `Sat`, `satDecidable`, **`boundedFragmentDecided`** | the bounded maximality fragment over ℚ: coherence corridors are decidable on finite fragments — Study 20's dry run exercised exactly this |

### `scad_monoid` — monoid algebra of 𝒰 (Program C)
| Declaration | Role |
| :-- | :-- |
| `Stage`, `StageWord`, `composeWords`, `word_assoc/id_left/id_right` | phase-word monoid laws |
| **`stage_monoid_not_group`** | the no-inverse theorem: only [] is invertible — you cannot un-evaluate |
| `shiftAction`, `shift_comp`, `shift_id` | gauge action of (ℕ,+) on depth profiles; both monoid-action laws |
| **`eval_equivariance`**, `crossing_gauge_iff` | Theorem C through the action: naturality of evaluation under re-anchoring |
| `ProfileHom`, `profileComp`, `profileIdHom`, `profileComp_assoc`, id laws | twist-and-evaluate category skeleton, all five laws proven |
| `TwistSkeleton`, `twistSkeleton` | bundled instantiation; CategoryTheory lift deferred deliberately (laws suffice) |

### `bridge_types` — shared interface layer (Phase A deliverable 1)
| Declaration | Role |
| :-- | :-- |
| `TransportTag` (pB/pA/pC) | mechanism labels only, per docs/20 deprecation note |
| **`ComposableOperator`** + instance `ScadMonoid.stageWordComposable` | the class both systems' processes could target; SCAD side discharges every law with existing scad_monoid proofs — zero new content |
| `BudgetConfig`, `reanchor` | minimal configuration shape and 𝔽's action on it |
| **`RetrospectiveScorer`** + `scadScorer` | scoring interface whose gauge-equivariance field is a proof obligation discharged by eval_equivariance — invariance as theorem, not axiom |

### `adelic_nesting` — place-indexed mismatch and weakened P3 (Proposal 2)
| Declaration | Role |
| :-- | :-- |
| `AdelicProfile`, `adelicDrift`, `adelicAlpha` | place-weighted profile machinery; balance as a coboundary statement |
| **`place_convex_bound`**, **`adelic_drift_height_bound`** | convexity bound and the height bound \|S_n\| ≤ Σh_i under geometric tails — what Study 23's defect mass D_d estimates at ensemble scale |
| `adelic_wall_freedom`, `p3_special_case` | wall-freedom from balance; P3 as the exact special case where place weights collapse |

### `unit_hierarchy` — timescales, self-model, and the invariance core
| Declaration | Role |
| :-- | :-- |
| `tau_loop_formula`, `alpha_unit_large_L`, `max_depth_bound` | loop-timescale algebra and depth bounds |
| **`alpha_rg_invariant`** | α-invariance under nesting — the scale-invariance core given premises |
| **`unique_fixed_point_of_concavity`**, **`unique_stable_fixed_point`** | docs/20 Theorem I: unique, locally asymptotically stable z* (η < (2−ξ)/μ_max; ρ* = (1−ξ)(κ−1)/(κ+1)); premises P4/A1–A3 are premises |
| `sampling_vs_computation_regime`, `sample_time_independent_of_L`, `advantage_discriminator` | sampling-vs-computation separation and its discriminator |
| `retro_bonus_positive`, `retro_bonus_zero_at_white_noise`, `selection_boost_exceeds_one` | the U5 bonus family: retrospective scoring pays off exactly when prediction-outcome correlation is nonzero |
| `scale_invariance_is_theorem` | top-level packaging of what remains theorem vs premise |

### `nesting_taxonomy` / `nesting_classifier` — wall floors and classification
| Declaration | Role |
| :-- | :-- |
| `alpha_uniform_mismatch_formula`, `alpha_first_passage_floor_spec`, `kappa_quality_wall_floor_spec`, `geometric_backward_passage_floor_spec` | the two walls' closed-form floors (docs/17 lineages) |
| `variable_ratio_product`, `alpha_log_drift_additive` | ratio-product and log-drift additivity identities |
| `classifyNesting_of_none / _of_alpha_only / _of_kappa_only / robust_iff / both_fails_dichotomy` | exhaustive nesting classification by which wall fails |
| `rat_alpha_fails_sound`, `rat_alpha_fails_complete` | exact-ℚ decision procedure for α-failure — sound AND complete, the decidability anchor Study 20 built on |

### `fitness_formal` / `metabolic_plasticity` — cost structure and plasticity bounds
| Declaration | Role |
| :-- | :-- |
| `diffusion_wall_iff`, `tau_int_equal_at_cross`, `B_faster_above_cross`, `C_faster_below_cross` | the diffusion wall as an iff with crossing-point ordering |
| `gamma_crit`, `A_degrades_above_gamma_crit`, `speedup_*` family, `fisher_speed_*` | critical gamma and quantum-speedup/Fisher-information bounds |
| `metabolic_crossover_exists`, `quantum_requires_energy_surplus`, `crossover_size_*`, `phase_diagram_of_life_partition` | metabolic crossover structure and the life-partition phase diagram |
| `map_learning_reduces_gap`, `converged_lattice_is_optimal`, `complete_fitness_increasing_in_time`, `quantum_learns_faster_in_novel_env` | lattice-learning monotonicity results feeding the gap-floor discussion (G* > 0) |

## 3. Study and report cross-references

| Artifact | Verifies / exercises |
| :-- | :-- |
| Studies 20–25 (`results/falsification/study2[0-5]_*`) + docs/37 Entry 19 | fragment decidability dry run; aggregate-substitution map; FW scheme diagnosis (INVALID-INSTRUMENTATION, root-caused); RG defect mass; channel-fidelity identity + DPI; reflection error |
| Programs A–E status board ([docs/52](52_mathematical_programs_beyond_wetlab.md)) | the five mathematical programs these modules and studies serve |
| `scripts/build_claims.py --check` (gate) | claims.yaml ↔ docs/37/docs/45 drift detection — machine-readable claim ledger, N5 in docs/53 |
| `scripts/verify.sh` regression checks | Studies 20, 21, 23, 24, 25 wired as deterministic byte-reproducible gates; Study 22 deliberately unwired until its corrected scheme lands |

## 4. How to extend this atlas

New theorem ⇒ add a card row in §2 with the declaration name extracted mechanically (`grep -Hn "^theorem\|^def \|^structure"`), not from memory; new study ⇒ add a cross-reference row in §3 and an Entry in docs/37 per WS-E discipline. The atlas is part of the corpus, so it inherits its verification standards: links resolve (check_corpus gates this) and every name matches the tree.