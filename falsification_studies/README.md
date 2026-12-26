# Falsification Studies — pre-registered 2026-12-22

*Design discipline: falsifiers and verdict rules are written BEFORE any run. Each study attacks a
different load-bearing wall of the theory, is cheap (CPU seconds–minutes), and writes its artifacts
to `results/falsification/<study>/` with an auto-generated REPORT.md carrying the pre-registered
verdict logic.*

The question these studies ask: **what if this is all wrong — or not bold enough?** The corpus's own
honesty ledger (docs 32, README §9) already labels N1/N2 as open and flags α-invariance's premise as
the empirical claim. These three studies convert those flags into measurements.

---

## Study 1 — `study1_ewc_equivalence.py`: "Is N6 just EWC?" (novelty falsification)

**Claim under test (N6, README §2):** path-gated eligibility traces solve catastrophic forgetting
*online*, and this is a mechanism no prior statement found. The bold counter-hypothesis: trace gating
in weight space is a special case of **diagonal-Fisher importance weighting with decay** — i.e., the
EWC/SI family — so N6's *computational* novelty collapses to "locality + decaying masks" even if its
*biological substrate* claim survives.

**Design.** Sequential task learning on a block-structured linear map (tasks activate disjoint weight
blocks, so "paths" are meaningful — in dense nets every coordinate fires every step and usage gating
would be vacuous; that degeneracy is itself recorded as a finding). Rules compared: naive SGD,
trace-gated plasticity (N3/N6 recursion instantiated on weights), diagonal-Fisher EWC. Identical data,
optimizer steps, seeds.

**Falsifier / verdict rule (pre-registered).**
- Retention curves trace-vs-EWC statistically indistinguishable (paired bootstrap CI of the area gap
  includes 0) → **N6 computational novelty FALSIFIED as stated**; report what survives (substrate claim).
- Trace > EWC with margin, especially in low-data regimes where Fisher estimation is noisy →
  **survival scenario**: traces need no second-order statistics; N6 stands on a different axis.

## Study 2 — `study2_alpha_sensitivity.py`: "How fragile is α-invariance?" (premise attack)

**Claim under test (N4/U3.1):** scale invariance α_n = α₀, Lean-proven *under the premise* that env-
timescale growth matches loop-time growth at every level (docs 17: "the same k"). Docs 17 already
proves the generalization α_n = α₀·Π m_i with m_i = s_i/r_i and names m_i's sign **unknown — the
measurement**. This study quantifies how much premise slack exists before nesting stops being a
tracking mechanism.

**Design.** Monte Carlo over hierarchies of H levels: per-level ratios r_i, s_i drawn log-normal with
spread σ around the geometric baseline; α₀ anchored to docs 17 (3–10, central 5); report P(W1 fails,
α_n<1) vs depth and σ, critical-depth quantiles, and ceiling-margin degradation.

**Falsifier / verdict rule.** Output is a **tolerance map**, not a pass/fail: the deliverable is "the
wet-lab measurement of adjacent-level timescale ratios must resolve m_i to within X% or the wall
predictions degrade" — turning docs 17's designated measurement into a quantitative spec. If even
σ=0.25 log-spread kills W1 at biologically plausible depths, the premise is knife-edge and N4's
empirical content is much smaller than "proven" suggests.

## Study 3 — `study3_gap_generation.py`: "Does drive emerge from the gap?" (N1 clean re-test)

**Claim under test (N1):** drive is *generated* in the intention–execution gap where the body has
dynamics the controller cannot determine — not computed and emitted. Early-work evidence was a causal
puppet observation, suggestive only.

**Design.** Minimal embodiment: linear-Gaussian body with autonomous dynamics vs fully-determined
puppet (A=0); same homeostatic setpoint goal, same retrospective evaluation loop, no reward shaping.
Drive proxy pre-registered as **post-goal corrective persistence**: effort the controller keeps spending
after the setpoint is reached, normalized by puppet-condition baseline.

**Falsifier.** If autonomous-vs-puppet drive separation < 2× noise floor across a sweep of body
stiffness/noise parameters, N1's generation mechanism is **not supported in clean substrate** —
drive-like persistence was an artifact of the noisy physics-dominated early setup. Stated up front so
a null result counts as information.

---

## Study 6 — `study6_sleep_overlap.py`: "Does sleep need scale with pathway overlap?" (N6b at model scale)

**Claim under test (docs/12 §4, N6b):** the need for offline consolidation is an artifact of
global/shared-weight interference and scales with route overlap; corollaries 1–4 were designated
but never instantiated. This study instantiates them on a lattice: K=6 tent tasks, overlap grid via
path width vs spacing, globalness g ∈ {0, 0.5, 1}, awake stream then offline replay until recovery.
Sleep need S = substeps to mean expression ≥ 0.8 (cap-censored).

**Pre-registered verdict rules:** frozen in the script docstring before any run, with tie/censor
guards added after two instrument defects were diagnosed and logged (re-seeding during replay;
one-directional trace advection invading neighbor regions). No threshold was ever changed.

**Result (executed):** local gating recovers 12/12 seeds at every overlap level in a median ≤40
substeps that does NOT grow with overlap; shared-substrate rules (g≥0.5) never recover within cap —
sleep need effectively unbounded under maximal sharing. Awake-only interference scales with sharing
(0.48–0.52 vs 0.17–0.29 mean expression). Frozen paired verdicts: INCONCLUSIVE-CENSORED (both sides
must be measurable); secondary censoring-aware readout is direction-consistent with N6b but labeled
post-hoc. Caveat recorded in REPORT.md: g=1 is maximal-overwrite semantics, not EWC-style importance
weighting — Study 1's finding that diagonal-Fisher dominates traces under real interference stands.
Verdicts and full tables: `results/falsification/study6_sleep_overlap/REPORT.md`.

---

## Study 7 — `study7_p3_cross_scale_ratios.py`: "Do published cross-scale timescales cancel?" (P3 anchor probe)

**Claim under test (docs/20 P3):** nesting preserves tracking quality iff per-level env-timescale
ratios match loop-time ratios (m_i = s_i/r_i ≈ 1). Never tested against data — only postulated.
This study builds the first anchor table from published order-of-magnitude timescales spanning
yeast single-cell → insect individual foraging → honeybee colony resource flow, with every entry
flagged LIT/ASSUMED and half-decade log-normal uncertainty (corpus discipline).

**Pre-registered verdict rules:** frozen in the script docstring before execution; one instrument
defect (even-length median bug inflating |log m|) diagnosed and fixed before any claim — logged in
the iteration section, thresholds untouched.

**Result (executed):** INCONCLUSIVE-TOLERANCE-MAP. Chain falsifier did not fire (median |log m|
= 0.84), but one pair shows a 4.5× mismatch on mixed-provenance anchors; the colony-level pair
cancels well (m = 0.83). Tolerance map: W1 predictions need adjacent-level ratio resolution
better than ~2× before they carry weight — docs/17's designated measurement now has a quantitative
spec. Verdicts and anchor table: `results/falsification/study7_p3_cross_scale/REPORT.md`.

---

## Study 8 — `study8_nsn_vs_flat.py`: "Does nesting preserve rate?" (docs/21 Prediction 1, first instantiation)

**Claim under test:** docs/21 §5 Prediction 1 — an NSN should hold tracking quality roughly flat
with depth while a flat stack degrades; §6 calls this "the decisive test" and admits no NSN has
ever been built-and-benchmarked. This study implements minimal linear toy controllers with the
docs/21 §4 ingredients (local traces, retrospective gap-scoring, parent aggregation + correction)
and ablates each ingredient.

**Pre-registered verdict rules:** frozen in the script docstring; two instrument defects caught
before any claim (flat children indexing; predictive-ablation branch described but unimplemented).

**Result (executed): FALSIFIED per the frozen rule — with a major honest caveat.** NSN never beat
flat at matched depth, and all three ablations landed within ~0.02 of full NSN. But both arms sat
near the zero-prediction baseline (best NSN 0.65 vs baseline 0.64), so this falsifies Prediction 1's
sufficiency side **for this crude instantiation only** — children were nearly identical and the state
feedback uncalibrated, so there was little signal for any mechanism to exploit. Recorded as a Study
8b candidate (differentiated children + tuned flat stack) before "FALSIFIED" can carry weight against
the theory. Verdicts: `results/falsification/study8_nsn_vs_flat/REPORT.md`.

---

## Study 9 — `study9_n6_repair.py`: "Are traces a competitor to Fisher, or a complement?" (N6 repair attempt)

**Claim under test:** Studies 1/4 falsified trace gating as standalone protection under dense
overlap; Study 4b localized the failure to trace reach > task spacing and left event-gated
stimulation untested. This study asks two things: does a finer (β, κ) × stim-mode grid contain a
protected region (boundary existence), and can traces CARRY what Fisher lacks rather than compete
with it (hybrid rules)?

**Pre-registered verdict rules:** frozen in the script docstring before execution.

**Result (executed): boundary EXISTS — but qualified, not clean.** 10/24 configs protect trace-vs-
naive by ≥ margin, all at slow propagation (β ≤ 0.85), confirming Study 4b's mechanistic prediction
that the boundary lives below native β=0.95. Two post-hoc addenda qualify it: (i) hybridA beats pure
EWC in only 10/24 configs and loses in 14 — complementarity is regime-dependent, not general; (ii)
a metric-artifact probe shows the protected region's near-perfect retention coexists with heavy
underfitting of new tasks (final-task MSE ~0.12–0.19 vs naive ~0.0006), so "protection" there is
partly plasticity suppression. Net: N6 gating is weak-but-real protection in a slow-trace regime,
with an explicit learn/protect tradeoff — not the free lunch Study 4b's null left open.
Verdicts + addenda: `results/falsification/study9_n6_repair/REPORT.md`.

---

## Study 10 — `study10_galactose_bimodality.py`: "Is there a single-cell bimodality signature?" (docs/35 §2.3 proposal 2)

**Claim under test:** SCAD+ predicts allocation switching near α→1 leaves a critical bimodality/
hysteresis signature in single-cell traces that population averages erase. Ledger Entry 1 analyzed
timing variability; this runs the distinct probe available locally: the per-cell Gal1p-YFP
distribution of the galactose-only run (n=1341), unimodal vs bimodal.

**Pre-registered verdict rules:** frozen in the script docstring before execution (GMM BIC + 1.0σ
separation threshold; KDE mode count over a frozen bandwidth grid; both methods must agree).
Two instrument bugs diagnosed and fixed before any verdict was read — logged in the iteration section.

**Result (executed): UNIMODAL.** ΔBIC = −14.2 favoring one component; no persistent second KDE mode;
both methods agree. Honest scope: one condition/snapshot cannot test α-dependence — this weakens the
strong form of proposal 2 without refuting it. Recorded as ledger Entry 6 in docs/37.
Verdict + numbers: `results/falsification/study10_galactose_bimodality/REPORT.md`.

---

## Study 8b — `study8b_nsn_recalibrated.py`: NSN vs flat, recalibrated (Study 8 prerequisite)

**Why it exists:** Study 8 falsified docs/21 Prediction 1 but both arms sat near baseline with an
off-by-one in retrospective scoring; its own REPORT flagged a recalibrated re-run as prerequisite.
This is that re-run: differentiated children, clean one-step-delayed scoring, and a **validity gate**
frozen before execution (both arms must beat baseline×0.8 or no architectural verdict issues).

**Result (executed): INVALID-INSTRUMENTATION — the gate fired as designed.** Best NSN err 0.699,
best flat err 0.550, threshold 0.509. Two independent instantiations of Prediction 1 now both fail
to lift either arm above baseline on this task class: depth-vs-nesting is vacuous when nothing
tracks. Recorded conclusion: docs/21 Prediction 1 needs a testbed where nesting has measurable
content (per-level timescale budgets / multi-rate environments), not generic tracking — and further
tuning of this design would be fishing past the gate, so it stops here.
Verdict + numbers: `results/falsification/study8b_nsn_recalibrated/REPORT.md`.

---

## Study 8c — `study8c_multirate_nesting.py`: multi-rate nesting testbed (Study 8b's prerequisite, executed)

**Why it exists:** Study 8b recorded that Prediction 1 needs a testbed where nesting has measurable
content. This instantiates docs/17's W1 logic architecturally: L=4 levels of OU environments whose
correlation times double per level (the P3 premise enforced structurally); budget-MATCHED vs
MISMATCHED per-level learning rates, plus a shared-weight flat arm.

**Instrument history:** seven logged runs before any verdict meant anything — dead variable bindings,
gain runaway, an AR(1)-persistence controller class that structurally cannot track oscillatory or
stationary-noisy targets (replaced by lag-regression learners), and finally a spec-vs-code mismatch
where main() gated ALL arms while the frozen rule gates PER ARM. All fixes logged in the script's
iteration section; thresholds/seeds/task design untouched throughout.

**Result (executed): V-MR1 SUPPORTED — with small effect sizes.** Cross-level error ratio: matched
1.76 vs mismatched 2.34 (~33% spread penalty for budget mismatch), both arms valid on all levels;
shared-weight arm sat at/below its zero-prediction baseline everywhere (V-FLAT void per gate — one
weight vector cannot serve four timescales, consistent with Study 1/4 interference findings).
Honest scope: lag-regression stand-in for NSN blocks, single OU task family; this supports the
mechanism claim at architectural scale, not a full U3 vindication.
Verdict + numbers: `results/falsification/study8c_multirate_nesting/REPORT.md`.
