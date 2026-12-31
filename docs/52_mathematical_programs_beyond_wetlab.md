# Mathematical Programs Beyond Wet Lab — Defining and Testing SCAD Without New Data

*Status: umbrella doc for five mathematical programs (A–E) opened Dec 30, 2026, after wet-lab acquisition stalled. Each converts a currently-vague or falsified claim into a computable invariant with pre-registered falsification bands — strictly more testable than binary pass/fail discipline, and every one runs on existing infrastructure (digital_maps lattice, stage-B/simulators, Lean modules against Mathlib v4.15.0, exact-arithmetic + frozen-rules study pattern). Execution order chosen for dependency and speed: B → A → C → D → E.*

**Discipline inherited:** pre-registered frozen rules per falsification_studies convention; deterministic outputs wired into scripts/verify.sh where cheap; REPORT.md under results/falsification/studyNN_*/; no verdict weight beyond what the run earns; docs/45 log bullet per completed program.

---

## Program B — Freidlin–Wentzell quasipotential as the fidelity wall *(Study 22)*

**Object:** noisy dynamics near z* with small parameter ε (ε_floor/SNR) is a large-deviation setting: escape rates from basins scale as exp(−ΔV/ε), V = quasipotential — a well-defined variational object replacing the FALSIFIED "basin volume decreases monotonically with η" claim (UNIT_HIERARCHY_PROOFS superseded note). κ_crit(α, ε_floor) becomes a critical-noise threshold of that principle; gap G > 0 an explicit barrier height.

**Why it fits:** the SCAD loop is non-conservative (Eval scores against outcomes — no gradient exists); 2024–26 FW extensions cover exactly this regime: nonreciprocal forces, multiscale saddle-bypassing, explicit quasipotential construction for four-attractor nonreciprocal systems (arXiv Aug 2026), PRE bridging work to stochastic thermodynamics.

**What it defines precisely:** V as the viscosity solution of the discrete HJB/eikonal equation; empirical exit-time statistics vs exp(ΔV/D) scaling laws with frozen tolerance bands. Rescues a deleted claim with correct math instead of leaving it superseded-by-omission.

**Test path (sandbox, deterministic):** scalar OU fidelity dynamics with exactly computable Gaussian rate function as gradient validation case; then 2D non-gradient map (rotational coupling) with numerical quasipotential via finite-difference HJB iteration on a grid; compare predicted vs empirical escape statistics across a noise-intensity sweep.

**Corpus fit:** replaces the falsified monotonicity claim; gives docs/21's walls a large-deviation foundation; Study-13a-pattern target upgraded from shape-fitting to theorem-grade scaling laws.

## Program A — P3 as an RG fixed point + computable P3-defect class *(Study 23)*

**Object:** the level-addition map R on timescale profiles is a renormalization transfer operator; **α_n = α₀ at every level ⟺ R fixes the scale-free ray projectively**. Stability spectrum decides which perturbations stay bounded — m_i ≈ 1 measurements become eigenvalue data, not point estimates.

**What it defines precisely:** per-place ratios m_v form a cocycle over the groupoid of nesting levels; define the **P3-defect cohomology class** [m] ∈ H¹(levels, ℝ₊). Trivial ⟺ exact self-similarity; bounded-nonzero ⟺ adelic height bounds apply (adelic_nesting balance IS a coboundary statement — make that identification explicit). Quantifies "organs are not uniform k-scalings" as one number with bands instead of a vague complaint.

**Test path:** extend stage-B/digital_maps recording to per-level ratio ensembles; estimate flow toward/away from the fixed ray over depth; defect-class estimator on synthetic multiscale data with frozen falsification bands. Lean follow-up: transfer-operator + cocycle lemmas against adelic_nesting machinery.

**Corpus fit:** unifies adelic nesting (Proposal 2) and classifier threads; gives WS-B's binary P3 verdict a continuous invariant — the thing the anchor-table work has been circling. Grounding: July 2026 predictive-RG universality theory (arXiv 2607.09079); arXiv 2607.14388's fixed-point classification retaining relevant scales = fidelity-vs-forgetting tension in RG language.

## Program C — Monoid/groupoid algebra of 𝒰: no inverses is the theory *(Lean module)*

**Object:** Eval∘Sample∘Integrate has no inverse (you can't un-evaluate) → monoid action, or groupoid over levels; anchor-twist group F from scad_forcing.lean is the genuine gauge group of evaluation.

**What it defines precisely:** fidelity = orbit convergence of a contraction semigroup; scaling = equivariance under level relabeling — Proposal 1's reindex-invariance theorem IS an equivariance statement, promotable to functoriality in a category whose morphisms are admissible twist-and-evaluate maps. WS-C's artifact-vs-biology question becomes sharp: artifacts die exactly when quotiented by F; surviving invariants ARE the biological content. Diagram-commutativity failure rates = measurable fidelity defect.

**Test path:** axiomatize admissible compositions; Lean module scad_monoid.lean (monoid action axioms, gauge-equivariance theorem restated from one_sided_walls Theorem C, categorical skeleton using Mathlib CategoryTheory where pure algebra suffices); small-sim commutator-defect checks.

**Corpus fit:** formalizes the deprecation note that p_B/p_A/p_C are type tags not coordinates — the algebraic home for 𝒰's structure without resurrecting argmax formulations.

## Program D — Channel-theoretic fidelity: ΔI *is* a capacity formula *(Study 24)*

**Object:** U5's bonus ½ln(1+ρ²SNR) is literally the Gaussian-channel mutual-information expression → docs/21's R(α,κ) made rigorous via data-processing inequalities.

**What it defines precisely:** "nesting destroys at most (1−rate) per level below the wall" as a provable DPI statement; κ_crit = critical distortion where retrospective scoring cannot distinguish signal from noise — an information-theoretic definition of the wall, not a fitted one.

**Test path:** explicit finite noisy channel built from digital_maps' scoring step; numerically verify ΔI formula against empirical mutual-information estimates (deterministic identity check); demonstrate DPI loss bound under one nesting-level coarse-graining with frozen bands.

**Corpus fit:** cheapest add-on — folds into existing wall formalism wherever κ_crit is quoted; converts docs/21 from heuristic to theorem-shaped object.

## Program E — Finite model theory / reflection for truncated hierarchies *(Study 25 or spec)*

**Object:** which SCAD properties are preserved between a full lattice and its k-level truncations? The bounded fragment over ℚ (scad_forcing) is already the decidability move; Löwenheim–Skolem flavor: does evaluation behavior reflect down to finite fragments below some complexity threshold?

**What it defines precisely:** **reflection error** = output divergence between truncated and extended systems under matched inputs, as a function of depth and requirement complexity. "Where truncation breaks" gets a principled answer instead of an empirical one.

**Test path:** simulator comparison on matched truncated/extended lattices; divergence curves per property class (wall-freedom vs coherence vs maximality); frozen rules for which properties reflect at which depths. Exotic — may land as pre-registration spec first if the initial sweep is inconclusive, per no-stub-run discipline.

**Corpus fit:** extends the Decidable-instance discipline; connects to nesting_classifier's threshold formulas (which properties survive coarse-graining decides what the classifier can certify).

---

## Status board

| Program | Deliverable | Status |
| :--: | :-- | :-- |
| **B** | Study 22 — FW/Kramers fidelity-wall simulator + frozen rules | ⚠️ executed, recorded INVALID-INSTRUMENTATION (uniform-grid scheme defect for contracting maps; root-caused with evidence); Study 22b corrected-scheme spec filed in REPORT, not yet executed |
| **A** | Study 23 — RG fixed-ray operator + P3 defect-class estimator | ✅ SUPPORTED (all three rules): contraction matches 1/√2 to ≤0.006, drift slope doubles exactly under merge, D_d separates with measured 2.6× margin; wired into verify.sh |
| **C** | scad_monoid.lean — monoid action, gauge equivariance, functoriality skeleton | ✅ compiled clean (zero admits/sorries): stage-word monoid with no-inverse theorem; shiftAction monoid-action laws; eval_equivariance packages Theorem C as naturality under the gauge action; ProfileHom category skeleton with all five laws proven. CategoryTheory lift deferred deliberately — only its laws are needed |
| **D** | Study 24 — ΔI = MI identity check + DPI under nesting compression | ✅ SUPPORTED (both rules): empirical histogram-MI matches the Gaussian closed form to ≤0.010 nats across all 8 configs on docs/21's own constants; nesting chains show monotone information loss with retention quantified per depth (g=0.7: 4.6% remaining at L=4). One pre-recording inequality-direction fix documented in REPORT |
| **E** | Study 25 — reflection error on truncated hierarchies | ✅ SUPPORTED (both rules): ε(k) falls monotonically 0.669→0 with exact zero at k=K; provable in-window reflection property confirmed empirically (zero violations); crossing-class flip rates 37–69% at every intermediate depth — corridor family detects truncation throughout. One pre-recording bug fixed (Fraction floor-division collapsed corridors to integers) |

*Each completion updates this board and appends a docs/45 log bullet. Honest scope note for all five: none can empirically decide P3 — measurement remains blocked either way; each replaces "unfalsifiable premise" with a computable invariant carrying pre-registered falsification bands.*
