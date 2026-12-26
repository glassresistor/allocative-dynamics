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
