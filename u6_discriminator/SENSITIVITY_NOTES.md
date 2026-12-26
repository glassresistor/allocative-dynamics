# U6 Sensitivity Notes (docs/28 §2 escalation path)

**What this is:** the sensitivity analysis docs/28 permits *instead of* post-hoc temperature refinement.
Pure closed-form arithmetic over γ ∈ [10⁹, 10¹³] s⁻¹ × t_sample ∈ {0.5, 1, 2} ps; decision bands frozen
from docs/28 §2 (R ≥ 4 SUPPORTS sampling / R ≤ 2 favors computation / else INDETERMINATE). Reproduce:
`python3 u6_discriminator/u6_sensitivity.py` → `u6_sensitivity.json`. No stochastic elements.

## Findings that matter before any wet-lab spend

1. **The published protocol is at the edge of its own robustness.** γ₂ = 5×10¹¹ s⁻¹ (T₂) lies *above*
   the robust support window **[1.08×10¹¹, 4.41×10¹¹] s⁻¹** (~0.6 decades wide). At t_sample = 1 ps
   R(T₂) ≈ 6.07 (SUPPORT); at t_sample = 2 ps it falls to ≈3.7 → **INDETERMINATE**. The discriminator's
   verdict therefore depends on a t_sample that has never been measured in cells.
2. **Actionable recommendation for the wet-lab spec:** either (a) pin/measure t_sample first and report
   R with its uncertainty band, or (b) move γ₂ down to ≈4×10¹¹ s⁻¹ where all three t_sample values agree
   on SUPPORT — trading headline ratio (~5.2× instead of 6.07×) for robustness against the one unknown
   parameter that dominates.
3. **Grid composition:** over the plausible γ range, ~71% of points favor COMPUTATION, ~24% SUPPORT,
   ~6% INDETERMINATE — i.e., most of decoherence-rate space is uninformative for this test; the
   experiment must hit a narrow band or it will be vacuous in either direction.
4. **Scope label (unchanged):** model-prediction arithmetic only. This says *where* to measure, not
   whether cells behave that way — docs/28's decision rule still awaits external measurement.