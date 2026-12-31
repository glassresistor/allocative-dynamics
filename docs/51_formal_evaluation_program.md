# Formal Evaluation Program — Three Lean-Verified Routes for Evaluating SCAD and Its Nesting

*Origin: a Dec 2026 analysis of the formal corpus (`formal/src/AllocativeDynamics/`) against recent
breakthroughs in number theory and set theory (the Alpöge–Claude RH proof, Nov 2026; OpenAI's October
bulk release incl. quasi-RH and arithmetic tensor geometry; the forcing-axiom revival surveyed by
Asperó–Schindler at ICM 2026). Each proposal transfers one concrete technique into the SCAD evaluation
stack. All three now exist as kernel-checked Lean modules under `formal/src/AllocativeDynamics/`,
building green against Mathlib v4.15.0 (`lake build` passes; zero admits, zero new axioms).* 

---

## What the corpus looked like going in

- **Proven:** nesting taxonomy (W1/W2 first-passage floors, telescoping variable-ratio products,
  additive log drift), the nesting classifier with its decidable rational bridge, metabolic
  plasticity layers. `unit_hierarchy` carries 7 intentional axiom stand-ins (incl. two `True`
  placeholders) — untouched by this program.
- **Structural gaps:** (1) all wall results need *two-sided* data while WS-A/B can realistically
  produce one side; (2) nesting is homogeneous (integer levels, single global k under P3), which the
corpus's own measurements contradict (emergence probe r_i ≈ 1.09; Murray geometric mean ~1.6);
  (3) evaluation quantities R(α,κ), ΔI live in prose, not Lean; (4) no criterion separates
  "biology" from "modeling artifact" — WS-C's open discrimination problem.

## Proposal 1 — One-sided nesting evaluation (`one_sided_walls.lean`)

**Breakthrough used:** the Alpöge–Claude RH proof's one-sidedness (Theorem 1.2 proves an upper bound
only; "no lower bound is proved, and none is needed") plus its divisibility-vs-size duality.

| Result | Content |
|:--|:--|
| `wall_cross_iff_drift_lt` | α_n < 1 ↔ D_n < −log α₀ (drift bridge) |
| **Theorem A** `one_sided_wall_certificate` | total contraction ≤ log α₀ over horizon K ⇒ no W1 crossing at any depth n ≤ K — **upper-bound data only**; no lower bound on any m_i, no exact τ_env measurement anywhere |
| **Theorem A′** `never_crossed_geometric_tail` | geometric height tail c_i ≤ C·r^i with log α₀ ≥ C/(1−r) ⇒ wall-freedom at **every** depth (no horizon needed). The quantitative reading of Study 14's power-law CV(α): polynomial decay ≠ floor-freedom; summable tails do |
| **Theorem B** `size_controls_divisibility` | one organism-level budget number caps every per-place defect: c_v ≤ B/w_min. Formal reason an aggregate can substitute for missing per-module measurements (Study 7's provenance problem) |
| **Theorem C** `crossing_criterion_anchor_invariant` + corollary | re-anchoring at any level leaves the crossing criterion *literally unchanged* — anchor-choice insensitivity as a theorem, not a measurement nuisance; the twist that removes level-dependence (RH Prop 3.2 analogue) |

**What it changes operationally:** WS-A chemostat protocols need only record one-sided statistics
(upper envelope of response variability vs α); Study 14's fits become certificate inputs rather than
shape evidence.

## Proposal 2 — Adelic nesting (`adelic_nesting.lean`)

**Breakthroughs used:** p-adic/archimedean valuation assembly (ATG's p-adic Schanuel; the RH proof's
product-formula architecture).

| Result | Content |
|:--|:--|
| **Theorem A** `place_convex_bound` | local defect control aggregates, it does not compound: weighted mismatch ≤ max height when weights sum to 1 |
| **Theorem B** `adelic_drift_height_bound` | \|S_n\| ≤ Σ_{i<n} h_i — scale invariance *up to a computable height deficit*, replacing P3's exact identity with an inequality measurable per-module (WS-A at module resolution) |
| **Theorem C** `adelic_wall_freedom` | geometric height tails ⇒ α_n^ad ≥ 1 at every depth: asymptotic scale invariance, uniform in n |
| `p3_special_case` + balance example | P3 recovered as the constant-profile special case; a two-place profile with *exactly zero* aggregate mismatch but disagreeing places (+10 vs −10) exists — **balance is strictly weaker than self-similarity**, and heterogeneous nestings invisible to integer-level taxonomies are exactly what WS-B expects to find |

**What it changes operationally:** P3's testable content splits into (i) per-place height bounds and
(ii) global balance — both measurable; the N-IND null can now sit at balance while SCAD requires
height-boundedness along the path, giving WS-C a structural discriminator that needs no fitting.

## Proposal 3 — Forcing-invariant evaluation (`scad_forcing.lean`)

**Breakthroughs used:** the forcing-axiom revival (MM/MM++ decide H(ω₂); Woodin's L(R) immunity);
the Gu/Astra/Claude ZF-consistency-machine result as feasibility proof that Lean carries concrete
logical objects.

| Result | Content |
|:--|:--|
| `AdmissiblePerturbation` + `twist_composition` | 𝔽 = anchor twists; trace windows telescope (`drift_window_eq`) so no perturbation rewrites level history — the finite "preserves stationary sets" analogue; 𝔽 is closed under composition (directed, forcing-like) |
| **Theorem** `perturbation_invariance`, `wall_freedom_invariant` | budget observations and wall-freedom certificates are invariant under every member of 𝔽: evaluations that survive admissible re-anchoring earn the status of *evaluations* rather than modeling artifacts |
| `ratObs_cast` + `Sat` + **instances** | bounded maximality fragment over ℚ: coherence requirements = rational threshold pairs; "some anchor < B satisfies all" carries a constructive Decidable instance — exhaustive finite search, mirroring nesting_classifier's alphaFailsRat discipline. This is C2's pre-registerable separating statistic *before* any data exist |

**Honestly out of scope (stated in-file, §3):** an MM++-style maximality principle over the full
infinite admissible class would need a generic-filter notion for ℵ₁-many coherence conditions,
a supercompact-analogue consistency hypothesis, and trace-support preservation for non-telescoping
perturbations. No `sorry` hides any of it; the fragment stops where ZFC-level decidability does.

---

## Status & next steps

- **Done (Dec 30):** all three modules compile clean against Mathlib v4.15.0 and integrate into
  `lake build` (full package green). No new axioms; audit convention matches unit_hierarchy /
  metabolic_plasticity headers.
- **Open, in priority order:**
  1. Wire Theorem A′'s geometric-tail condition onto Study 14's fitted CV(α) power law as an
     explicit certificate-vs-fit comparison (WS-A item; needs the mBio dataset fetch from docs/46).
  2. ~~Use `size_controls_divisibility` to recompute Study 7's tolerance map~~ **DONE (Dec 30):
     Study 21** (`falsification_studies/study21_aggregate_substitution.py` →
     [REPORT](../results/falsification/study21_aggregate_substitution/REPORT.md)) — re-expresses
     all three ASSUMED-anchor asks from Study 7b's frozen Q2 table as sufficient aggregate-budget
     conditions (`sum w*c <= 0.3*w_min`; equal-weight sweep `B <= 0.3/n` over n = 2..64), with a
     500-instance exact-rational mirror check of Theorem B's inequality. Verdict
     AGGREGATE-SUBSTITUTION-MAP-RECORDED, no new biological estimates; wired into scripts/verify.sh.
  3. ~~Instantiate the bounded fragment on one WS-C null pair (N-IND vs SCAD) as a dry run~~
     **DONE (Dec 30):** Study 20 (`falsification_studies/study20_fragment_separation.py` →
     [REPORT](../results/falsification/study20_fragment_separation/REPORT.md)) — corridor-family
     requirement families decide TRUE for every height-bounded profile and FALSE for every
     over-contracting one, witnesses matching exact-fraction hand computation; wired into
     scripts/verify.sh. Verdict SUPPORTED (V-S20a), DRYRUN with no empirical weight; ledger entry
     deferred to the pending bookkeeping pass.
  4. Proposals 1–3 do NOT touch `unit_hierarchy`'s axiom stand-ins; closing those remains separate
     work per UNIT_HIERARCHY_PROOFS.md's attack order.