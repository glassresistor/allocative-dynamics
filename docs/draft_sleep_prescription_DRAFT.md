# DRAFT — Sleep-prescription proposal from trace-age calibration (Study 26b/27)

**Status:** [EXPLORATORY — no verdict weight] per docs/42 §7. Draft for owner review; not cited by any committed claim.

## The prescription table

From Study 26b's switch-gap calibration (`formal/scad_trace_age_switching.py` →
`results/models/scad_sleep_prescription.json`), the minimum trace-age gap k* (propagation
substeps between the last update of task A and the first gated update of task B) that restores
task-A retention to ≥0.99 after interleaved task-B blocks:

| Interference load | Footprints | k* (substeps) | Downtime sufficient? |
|---|---|---|---|
| slow fade ν=0.05, disjoint-ish d=14 | drop 0.042 at k=0 | **2** | yes — gap repairs leakage fully |
| ν=0.10, d=14 | drop 0.042 | **2** | yes |
| ν=0.35, d=14 | no leakage | **0** | n/a — fast fade closes the window anyway |
| any ν, overlapping d=2 | pinned ≈0.79–0.88 at every k | **none** | **no** — channel (i) is gated by B's own fresh seed; downtime cannot repair it |

## The proposal

1. **Downtime is a trace-age remedy, not a general forgetting cure.** Where interference is
   residual-eligibility leakage (disjoint footprints, slow fade), a gap of ~2 substeps — the
   time for the carried tail to decay below the eligibility threshold — restores retention
   completely. The required gap grows as fade slows, exactly as channel (ii)'s mechanism bound
   predicts (carryover mass ≤ β^k per substep).
2. **Where footprints overlap, downtime is useless and ownership gating is the fix.** Study 26's
   R4-auxiliary result (idle cycles leave d=0 damage untouched) and Study 27's ownership-aware
   arm (retention 0.77→1.00 at d=0; off-footprint leakage 2.1→0.0) agree: the damage channel is
   direct conflict gated in by B's own trace, so no amount of quiet between tasks helps. The
   lattice must instead learn which sites a task owns and refuse conflict writes onto other-owned
   sites.
3. **Cross-scale comparative proposal (the stretch part).** If biological memory consolidation
   involves offline replay/quiescent periods, this model predicts their *necessary* effect is
   trace-age clearance: short relative to the eligibility window's fade time, and ineffective
   against interference whose source is shared-resource conflict rather than stale tags. That is
   a falsifiable comparative claim for sleep/homeostatic-trace-clearance hypotheses in the
   consolidation literature — e.g., quiescent periods should protect *stored* traces from decay
   but not prevent *overwrite* by competing activations on shared substrates; preventing the
   latter requires ownership/partitioning mechanisms (synaptic tagging-and-capture style
   specificity), not sleep per se. Literature anchors to verify before any citation: none are
   cited here deliberately — this draft proposes the shape of the comparison, and the owner or a
   literature pass must supply real sources.
4. **Honest limits.** k* is in model substeps with no biological time mapping yet; the overlap
   grid gives task B no claim on shared periphery, so ownership gating's cost to B (blocked
   legitimate access) is untested; and everything here is [EXPLORATORY] until promoted via the
   docs/42 §7 path.
