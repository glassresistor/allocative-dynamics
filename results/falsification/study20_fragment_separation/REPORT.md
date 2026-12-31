# Study 20 — Bounded-fragment separation dry run: N-IND vs SCAD-compatible profiles

**Run:** deterministic exact-rational arithmetic (no RNG, no seeds). **Reproduce:** `python3 falsification_studies/study20_fragment_separation.py`

Pre-registration frozen in the script docstring per docs/46 WS-C item C2 and study13_null_models_spec.md discipline. This is a DRY RUN of pre-registration infrastructure — verdicts carry NO empirical weight; no biology enters.

## Question

Does the bounded maximality fragment of `formal/src/AllocativeDynamics/scad_forcing.lean` (admissible anchor twists + rational coherence corridors, decided by constructive finite search) SEPARATE the SCAD-compatible profile class from the N-IND-type complement on concrete instances — with a separating statistic that exists before any data are touched?

## Design (frozen in script header)

Corridor family: alpha0 = 1, q = 1, rho ∈ {3/4, 1/2}, D ∈ {4, 8}; requirements R_D(k) = (k, rho^k, 1) for k = 0..D — "budget stays inside a geometric corridor of slope rho," exactly what adelic_wall_freedom's height-bound certificates guarantee under per-level mismatch bounded below by rho and above by 1.

- SCAD-type: constant contraction c ∈ [rho, 1) (height-boundedness + balance hold by construction).
- N-IND-type: constant contraction mu < rho ("degrades immediately from the first mismatched pair," docs/46's N-IND commitment, made formal as corridor violation at every anchor).

## Results

| class | cases | decisions across B = 1..6 | witness anchors | hand-prediction match |
| :-- | --: | :-- | :-- | :--: |
| SCAD-type (c ∈ [rho,1)) | 12 | TRUE at every B | always anchor 0 | yes (True) |
| N-IND-type (mu < rho) | 10 | FALSE at every B | none exists | yes (True) |

Exact-fraction spot check (rho = 3/4, anchor 0): SCAD c=7/8 gives obs(4) = 2401/4096 >= 81/256 and obs(8) = 5764801/16777216 >= 6561/65536 — corridor holds componentwise. N-IND mu=1/2 gives obs(4) = 81/4096 < 81/256 and obs(8) = 6561/16777216 >= 6561/65536 (k=8 passes marginally; k=4 already violates) — the fragment's FALSE is correct at every anchor because later anchors only contract further.

## Frozen verdict rules outcome

- V-S20a (fragment decides TRUE for all SCAD-type profiles AND FALSE for all N-IND-type, witnesses match hand computation): **True**
- V-S20b (any decision/hand disagreement or TRUE on an over-contracting profile → INVALID-INSTRUMENTATION): **False**

**Verdict: SUPPORTED (V-S20a), DRYRUN — no empirical weight.** Separation demonstrated: 22 cases, all decisions match hand predictions.

## Interpretation guardrails
- The separation is about the DECISION PROCEDURE on profile classes, not a proof that N-IND biologically over-contracts; mu < rho formalizes "no compositional constraint keeps mismatch inside the corridor."
- This complements Study 13a (S2 empirical shape discrimination at model scale) with the C2 deliverable: a separating statistic definable before data. When WS-B anchor tables land, re-instantiate the same corridor family on measured per-level ratios — the decision procedure is unchanged.
- The Lean fragment's semantics were mirrored independently in exact rational arithmetic; agreement across both implementations is a cross-validation of `ratObs`/`Sat`/decision behavior, not new mathematics.

## Ledger status
Per docs/35 discipline this dry run carries no verdict weight for the corpus ledger; the entry will land in docs/37 together with the pending bookkeeping pass (its working-tree hunk is entangled with concurrent uncommitted work at time of writing).
