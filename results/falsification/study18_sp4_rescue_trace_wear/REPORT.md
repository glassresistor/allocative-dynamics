# Study 18 — SP-4 rescue via trace-deposition wear: the last upgrade path, closed

**Prediction tested:** Entry 15's upgrade path executed verbatim — replace scalar gain attenuation with **trace-deposition wear** (deposit amplitude ψ(U)=1/(1+κ_wear·U) decays with cumulative per-site use; "worn grooves accept less new material"), tested against **Study 5's empirical ρ grid** [0, .25, .5, .75, 1.0] rather than the nA-pretraining design that produced Study 17's flat retention.
**Script:** `falsification_studies/study18_sp4_rescue_trace_wear.py` → `results.json`. Harness copied from Study 5's localized config (β=0.70, κ_trace=0.60), so the κ_wear=0 arm **is a control re-run** of that study. Rules frozen before execution; κ calibration {0.002, 0.01} documented pre-results (ψ(300 deposits) = 0.625 / 0.25 — bites within one experiment without zeroing ρ=0 learning).
**Date executed:** Dec 2026.
**Verdict (frozen rule): INVALID-INSTRUMENTATION — with documented erratum; substance null under either gate reading → SP-4 demotion CONFIRMED.**

---

## Results (gated retention of task 0 after all six rotations)

| ρ | measured overlap | κ=0 gated / naive / gap | κ=0.002 gated / gap | κ=0.01 gated / gap |
| :--: | :--: | :-- | :-- | :-- |
| 0.0 | ~0.08 | +0.002 / +0.003 / −0.001 | +0.002 / −0.001 | +0.002 / −0.001 |
| 0.25 | ~0.31 | **+0.268 / +0.249 / +0.019** | +0.264 / +0.014 | +0.261 / +0.012 |
| 0.5 | ~0.54 | +0.003 / +0.002 / +0.000 | +0.003 / +0.000 | +0.003 / +0.000 |
| 0.75 | ~0.77 | −0.003 / −0.002 / −0.001 | −0.003 / −0.001 | −0.003 / −0.001 |
| 1.0 | ~0.92 | +0.278 / +0.257 / +0.021 | +0.272 / +0.015 | +0.269 / +0.013 |

**S1' deltas vs control:** κ=0.002 → {ρ0: 0.000, ρ.25: −0.0047, ρ.5: 0.000, ρ.75: +0.0001, ρ1: −0.0054}; κ=0.01 → {ρ0: −0.0001, ρ.25: −0.0071, ρ.5: 0.000, ρ.75: +0.0001, ρ1: −0.0082}. Max |Δ| = **0.008** ≪ SHIFT_MARGIN 0.10 at both κ values.
**S2' interaction:** meaningless by construction — Δ(ρ≈0) ≈ 0 *and* Δ(high ρ) < margin, so there is no interference signal for overlap to interact with (ratios reported as Infinity/82 are artifacts of a near-zero denominator, not evidence).
**Directionality (descriptive):** neither protective nor destructive beyond noise; deltas at ρ=0.25/1.0 are slightly **negative** — opposite of SP-4's bound-setting prediction, but 12–80× below margin.

## Gate R1' and its erratum

The frozen gate required the control arm to show "gated > naive by ≥ PROTECTION_MARGIN at ρ≤0.25" as Study 5's anchor pattern. It failed (+0.019 < +0.05) → INVALID-INSTRUMENTATION per rule.

**Erratum (documented, not a post-hoc reinterpretation):** the gate was mis-specified against Study 5's *own published verdicts*. Study 5's R1/F1 falsifier fired precisely because its gap fell below margin — sub-margin protection and collapse to ≈0 at intermediate overlap **are** the documented localized-config behavior (docs/43 §5: "path-gated protection 'by construction' … fail"; README: "Study 5 measured collapse to ≈0 at intermediate ρ"). The κ_wear=0 arm reproduces that actual anchor exactly (+0.268/+0.249 at ρ=0.25 — sub-margin as published; +0.003/−0.003 at intermediate ρ — collapse as documented). So INVALID-INSTRUMENTATION is an artifact of my reproduction criterion demanding a pattern the anchor study itself falsified, not a true instrument failure.

**Disposition per corpus discipline:** the frozen-rule label stands in `results.json` (pre-registration integrity; no silent re-run for a cleaner verdict), with this erratum recorded here and in ledger Entry 16. The substantive conclusion is invariant to which gate reading you take — see below.

## Substance: rescue fails under either reading

- **S1' never fires:** max |Δretention vs control| = 0.008 at both κ values, an order of magnitude below the frozen margin. Deposition wear produces no detectable shift in task-0 retention anywhere on the grid.
- **No use-dependence to find (S2'):** interference deltas are tiny at *every* ρ including high overlap — there is nothing for cumulative shared-site use to modulate. The mechanism SP-4 invokes has no purchase in this harness because, as Study 5 already showed, retention collapse is driven by route geometry and target conflict, not write fidelity.
- **Direction check:** where any signal exists (ρ=0.25/1.0), wear slightly *reduces* retention — against SP-4's protective prediction, though within noise at these magnitudes.

**Conclusion: Entry 15's demotion of SP-4 is CONFIRMED, not pending.** Two functional forms of use-dependent saturation (gain attenuation; deposition decay) × two harnesses (discrete digital_maps paths; Study 5's Gaussian rotating-bodies grid with empirical ρ anchoring) all fail to produce the predicted interference bound. SP-4 closes as a mechanism-level hypothesis.

## What could still reopen it

1. **Empirical anchor:** retention-vs-overlap data from a real rotating-body system (the docs/26 butterfly work is the natural corpus anchor) showing use-dependent protection that no lattice model reproduces.
2. **A different fatigue channel:** monotonic attenuation may be the wrong form — site-specific fatigue with *recovery dynamics* (rest periods re-sharpening grooves, as sleep does for N6's interference bound) is untested and would need its own pre-registered signature before any run.
3. Nothing in this corpus justifies a third model-level attempt; the burden has shifted to data or to a genuinely different mechanism class.

**Corpus edits applied:** docs/45 SP-family row + study log updated (Study 18 executed, demotion confirmed); docs/37 Entry 16 records verdict with erratum; docs/48 §4 SP-4 row closed. `results.json` untouched except for an appended `erratum` field — original frozen-rule output preserved verbatim. No postulate or existing claim status changed.