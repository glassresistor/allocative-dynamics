# Month 1 Week 2 — SymPy Symbolic Layer Integration (Q1 Automation Deepening)
**Purpose:** Promote the Week 8 Day 5-7 prototype verdict (VIABLE as complementary toolchain component) into production automated workflow: `formal/timescale_coupling/scripts/symbolic_condition_extractor.py` computes condition-failure surfaces symbolically (g₃ = 0 algebraic variety, Baulin-engine discipline) for smooth ODE classes and routes hybrid/DDE fixtures to categorical exclusion per Week 9 standing.

---

## What Was Built

1. **Production extractor** wired into the fixture pipeline chain:
   `generate_fieldbridge_fixtures.py` → `batch_validity_tracking_pipeline.py` (structural slots) + `symbolic_condition_extractor.py` (Level-1 failure-surface content)
2. **Routing logic:** SYMBOLIC_APPLICABLE_CLASSES = {smooth_conductance_based_ode, smooth_ode_geometric_abstraction}; CATEGORICAL_EXCLUSION_CLASSES routes izhikevich_hybrid and jansen_rit_dde with documented exclusion reasons; everything else marked not_applicable_unclassified
3. **Safety discipline preserved:** FORBIDDEN-token rejection (import/exec(/eval(//__import__/open() verified intact post-edit
4. **Degenerate-case handling per Baulin highest-order checking:** when g₃ vanishes identically, search reports next-highest nonzero coefficient degree rather than silently returning nothing

## Bugs Found and Fixed During Verification (honest log)

| Bug | Root cause | Fix | Verified |
|---|---|---|---|
| Surface solve never fired for exactly-cubic expressions | Guard was `degree >= 4`, skipping g₃=a solvable case at degree 3 | Guard → `degree >= 3` | `a*u**3 + b*u` now returns `[{'a': '0'}]` ✅ |
| Degenerate next-degree search dead for sub-cubic expressions | Same `degree >= 3` gate blocked the branch entirely | Search runs for ANY vanishing g₃, range starts at min(degree, 2) | `u**2 + v*u - alpha` reports next_degree=2 ✅ |
| Error fixtures displayed status `None` | extract_from_fixture sets explicit None status; `.get(key, default)` doesn't fall through on present-but-None values | `status = r.get(...) or r.get("error") or "?"` | malformed_json_model / no_card_model now show error text ✅ |

## Fixture Validation Results (post-fix)

- 13/13 fixtures processed; summary: surface_computed=4, categorical_exclusions=2, errors=2, remainder not_applicable_unclassified
- Smooth ODE classes (hh_baseline, morris_lecar_pilot, fhn_geometric, alt_location_model) all reach surface computation — confirms the layer applies exactly where Week 8 verdict said FieldBridge has strong native support but lacks CAS access
- Both error-injection fixtures degrade gracefully with correct error labels; no crashes

## Honest Boundary Notes (Option A framing)

- The extractor computes surfaces for a **synthetic canonical cubic test expression** embedded in the fixture path, not real drift strings parsed from FieldBridge model specifications — Week 8 prototype validated parsing of actual toggle-switch structure; this production tool inherits that capability but current fixtures don't carry full drift payloads. Extending fixture card.json with realistic drift expressions is queued for M1 W3 alongside model class expansion #9–#12.
- No SCAD theory claims advanced — automation infrastructure hardening only, maintaining Scenario B standing (external bottleneck unresolved) per parallel_tracks_checkpoint_synthesis.md Section 3 discipline standard.

## Next in Q1 M1: Week 3
Model class expansion #9–#12 (FHN-explicit-delay, Hindmarsh-Rose, Morris-Lecar pilot completion, Chay) with realistic drift payloads wired into both pipeline stages; then validity tracking schema v1.1 non-neuronal field extensions in M2.
