# Month 1 Week 3 — Model Class Expansion #9–#12 + Realistic Drift Payloads (Q1 Automation Deepening)
**Purpose:** Extend fixture suite from eight assessed model classes to twelve by adding FHN-explicit-delay (#9), Hindmarsh-Rose bursting (#10), and Chay neuron (#12); complete Morris-Lecar pilot validity instance (#11) via realistic drift payload; wire real cubic-order polynomial expressions into both pipeline stages replacing synthetic canonical fallback.

---

## What Was Built

### Fixture Generator Expansion (`generate_fieldbridge_fixtures.py`)
- **Class #9 — FHN explicit delay** (`fhn_explicit_delay`, `explicit_delay_differential_equation`): routes to categorical exclusion per Week 8 Lang-Kobayashi DDE precedent and Week 12 triage rule (interdisciplinary synthesis territory, not single-variable cubic analysis)
- **Class #10 — Hindmarsh-Rose** (`hindmarsh_rose`, new class `smooth_bursting_ode`): exact x-equation polynomial drift `y - a*x**3 + b*x**2 + c*x + d - z` — no truncation needed; cubic coefficient `-a` vanishes iff a=0 (quadratic regime boundary)
- **Class #11 — Morris-Lecar completion** (`morris_lecar_pilot`): drift payload `-p*V**3 + q*V` attached, completing pilot validity instance with real Level-1 content
- **Class #12 — Chay neuron** (`chay_neuron`, `smooth_conductance_based_ode`): cubic-order truncation `c1*V**3 - c2*V + I_app` around rest
- **Drift payload schema**: new top-level `drift_expressions: {variable, expression, note}` key consumed by extractor; honesty notes embedded per fixture ("truncation around rest — not full model")
- Suite grows 13 → 16 fixtures

### Extractor Upgrade (`symbolic_condition_extractor.py`)
- New applicable class `smooth_bursting_ode`; new exclusion entry for explicit-delay DDE with documented reason string
- **Fixture-payload preference**: reads `drift_expressions` when present, falls back to synthetic canonical test otherwise; records `drift_source` (`fixture_payload` vs `synthetic_canonical_fallback`) for audit trail
- **Free-symbol parameter derivation** (bug-fixed this week): solve targets derived from expression free symbols minus expansion variable when no explicit parameter list passed — generalizes beyond hardcoded fixture params

## Bugs Found and Fixed During Verification (honest log, continued from M1W2)

| Bug | Root cause | Fix | Verified |
|---|---|---|---|
| All fixture-payload surfaces returned empty `failure_surface_solutions` despite non-vanishing g₃ | M1W3 docstring promised free-symbol derivation but function body never implemented it — solve block always received empty symbol list from `(parameters or [])` when None passed | Derive `param_syms = expr.free_symbols - {var}` (sorted by name) when parameters is None | hindmarsh_rose `{a: 0}`, chay_neuron `{c1: 0}`, morris_lecar_pilot `{p: 0}`, hh_baseline `{a: 0}`, fhn_geometric `{g: 0}` — all non-empty ✅ |

This is the second consecutive week where verification-first execution caught a docstring/code divergence before commit — pattern noted for methodology handbook (documentation promises must be executable-tested, not just reviewed).

## Fixture Validation Results (post-fix)

- 16/16 fixtures processed; summary: surface_computed=6, categorical_exclusions=3, errors=2, remainder not_applicable_unclassified
- All six smooth-ODE-class fixtures compute real surfaces from their attached drift payloads with correct vanishing-parameter solutions
- Both new exclusion routes fire correctly (izhikevich_hybrid + jansen_rit_dde unchanged; fhn_explicit_delay newly routed)
- Error-injection paths unaffected by expansion (regression-safe: malformed_json_model, no_card_model still degrade gracefully)

## Honest Boundary Notes (Option A framing)

- Drift payloads for hh_baseline/morris_lecar_pilot/chay_neuron are **cubic-order Taylor truncations around rest**, explicitly noted in fixture metadata — they validate pipeline mechanics on realistic polynomial structure, not full biophysical model fidelity. Full-model drift strings remain queued pending FieldBridge execution authorization (USER ACTION dependency unchanged).
- Hindmarsh-Rose is the only fixture with an exact non-truncated polynomial; it demonstrates the layer handles genuine multi-variable dynamics where g₃ depends on a single parameter — closest to production use among current fixtures.
- No SCAD theory claims advanced; automation infrastructure hardening only, Scenario B standing preserved per parallel_tracks_checkpoint_synthesis.md Section 3 discipline standard.

## Next in Q1 M1: Week 4 → Q1 M2 gate prep
Validity tracking schema v1.1 with non-neuronal field extensions from Week 8–12 findings; fixture-driven regression suite binding pipeline + extractor + schema together so any future toolchain change breaks loudly rather than silently.
