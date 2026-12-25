# SCAD — Scaled Cellular Allocative Dynamics
### A Minimal Formalization (v2.0)

*This document replaces the original corpus with a cleaner, more honest statement of what survives scrutiny. It is not a defense or expansion — it is extraction.*

---

## What This Theory Claims

A cell tracks its environment by running one composite loop:

$$\mathcal{U} = \text{Eval} \circ \text{Sample}_\eta \circ \text{Integrate}$$

- **Integrate:** propagate a signal across the cytoskeleton at speed $v$ over length $L$, giving transit time $\tau_{\text{int}} = L/v$
- **Sample:** generate one candidate response from stochastic noise (any physical source; quantum tunneling is one possibility but not required)
- **Eval:** score that candidate retrospectively against what actually happened on a body with dynamics the controller cannot fully determine

The loop time is $\tau_{\text{loop}} = 2L/v + t_s$ where $t_s$ is sampling duration. The regime parameter:

$$\alpha = \frac{\tau_{\text{env}}}{\tau_{\text{loop}}}$$

measures how many complete cycles fit before the environment changes meaningfully.

---

## Three Postulates (Not Theorems)

| # | Statement | Status |
|:---:|:---|:---|
| **P1** | A single cell/neuron already runs $\mathcal{U}$ with its own self-model. It is not a passive component waiting to be wired into something smarter. | Established prior (dendritic computation, eligibility traces) |
| **P2** | Larger organs are this unit nested: level $n$ coordinates $k$ level-$(n{-}1)$ units; parent model = average of children + inter-child correction. | Observed structural self-similarity in neural hierarchies |
| **P3** | Self-similar timescales: the environment seen by level $n$ changes on exactly $k\times$ the timescale below ($\tau_{\text{env},n} = k\,\tau_{\text{env},n-1}$). | **The load-bearing empirical premise.** Measurable. Not settled by algebra. |

**α ≥ 1 is postulated (P4), not derived.** The theory assumes at least one full cycle completes before the environment changes. Below α = 1, the level freezes while its target drifts — there is nothing to track. This has been tested against external data ([docs/36](docs/36_scad_galactose_alpha_analysis.md)) but remains an empirical premise about biology.

---

## What Follows From These Postulates

### Scale Invariance (Algebraic Identity Under P3)

Given P2 and P3:
$$\tau_n = \tau_0 k^n, \quad \tau_{\text{env},n} = \tau_{\text{env},0} k^n \implies \alpha_n = \frac{\tau_{\text{env},0}\,k^n}{\tau_0\,k^n} = \alpha_0$$

The $k^n$ cancels. This is verified in Lean (`formal/unit_hierarchy.lean`). **It proves consistency under P3; it does not prove biology satisfies P3.** The designated measurement — comparing characteristic timescales across adjacent levels in biological data — converts this from dimensional analysis into empirical fact.

### Two Walls (Necessary Conditions for Quality at Depth)

Scale invariance is necessary but not sufficient. Two independent failure modes remain:

1. **Budget wall:** If per-level ratios deviate systematically ($m_i = s_i/r_i \neq 1$), α drifts and crosses below 1 at a finite critical depth where the loop stops running.
2. **Quality wall:** Even with invariant α, each level must satisfy $\kappa_n < \kappa_{\text{crit}}(\alpha_0, \varepsilon)$ to converge within its budget; unbounded conditioning produces degradation regardless of nesting.

Both are quantified in [docs/17](docs/17_variable_k_and_kappa_by_scale.md).

### Retrospective Evaluation Advantage

When the environment has independent dynamics that cannot be fully modeled, scoring against outcomes carries strictly more information than scoring against predictions:

$$\Delta I = \frac{1}{2}\ln(1 + \rho_{\text{env}}^2 \cdot \text{SNR}) > 0$$

This is standard Gaussian channel capacity applied to retrospective evaluation. Its value as a design principle: systems that evaluate consequences rather than predictions maintain higher effective rates under model misspecification.

### Eligibility Traces for Path-Gated Plasticity

Local credit assignment requires decaying tags on recently-used parameters:
$$M_i^{(t+1)} = \beta M_{i-1}^{(t)} - \kappa M_i^{(t)}, \quad 0 < \beta,\kappa < 1$$

Update magnitude is bounded by tag overlap between current and past tasks. When paths are disjoint ($M_i = 0$ for relevant $i$), interference vanishes identically — trivially true but architecturally significant: forgetting prevention comes from structure, not regularization.

**Important caveat:** The "100% vs 30% retention" result demonstrates correct gating behavior in simulation (untouched parameters are exactly unchanged). It does not constitute evidence about biological plasticity because disjoint paths have zero overlap by construction. Partial-overlap behavior remains untested experimentally.

---

## What This Theory Does NOT Claim

1. **No specific biological mechanism is asserted.** Microtubules, tubulin tunneling, and MAP proteins are hypothesized substrates for $\mathcal{U}$; they remain open questions pending direct measurement.
2. **α ≥ 1 is an assumption,** not a theorem about how biology works.
3. **Scale invariance follows from P3,** which is unverified empirically. The Lean proof verifies algebra under that premise, not the premise itself.
4. **The NN failure diagnosis identifies one structural asymmetry** (lack of shared-timescale nesting) between biological hierarchies and vanilla flat stacks. It does not claim this is the sole reason deep networks fail; optimization pathology and distribution shift are also major factors, and architectures with residual connections or multi-scale attention partially address some gaps.
5. **No consciousness claims.** Goal-directedness and self-modeling are functional descriptions of system behavior.
6. **Information-theoretic results are standard,** not novel discoveries about biology. Their value is as organizing principles for identifying where systems fail.

---

## Open Questions (Sharpened by This Formalization)

1. **Does any real biological hierarchy satisfy P3?** Measure $m_i = \tau_{\text{env},i}/\tau_{\text{loop},i}$ across adjacent levels in neural hierarchies. Systematic departure from 1 falsifies transfer.
2. **What happens under partial path overlap?** The eligibility-trace mechanism prevents interference for disjoint paths trivially. What is the actual forgetting curve as a function of overlap fraction?
3. **Is the budget wall sharp or soft in practice?** Theory says $R = 0$ exactly at α = 1. Real systems may show graceful degradation near threshold due to parallel processing, memory buffering, or other compensatory mechanisms.
4. **Can purpose-driven level construction be implemented computationally?** Current hierarchical methods fix levels before task execution. Is there a tractable algorithm for dynamically constructing the representational granularity that a situation requires?
5. **How do elastic inference and learning interact?** PGR-style test-time compute control improves inference without changing weights. Does adding eligibility-trace-based online learning produce compounding benefits, or do they target different failure modes that don't compose?

---

## Relationship to Prior Work

| Concept | Origin in SCAD corpus | Status here |
|:---|:---|:---|
| Composite operator 𝒰 = Eval∘Sample∘Integrate | Core postulate | Retained as minimal specification |
| Three-coordinate allocation p={p_B,p_A,p_C} | Misleading formulation | Retired; type tags only |
| Scale invariance α_n=α_0 "proven" | Overclaimed | Reframed as algebraic identity under P3 |
| Quantum sampling via tubulin tunneling | Speculative mechanism | Generalized to any stochastic noise source |
| 100% retention on disjoint paths | Trivially true by construction | Clarified; partial-overlap question flagged |
| NN failure diagnosis "depth ≠ nesting" | Structurally insightful but incomplete | Caveated with counterpoints |
| Information rate R(α,κ) | Standard channel capacity applied to control | Retained as organizing principle |

---

## Summary

SCAD in its current form proposes that biological intelligence scales because cells run a budget-constrained local evaluation loop nested across levels with self-similar timescales. The durable contribution is identifying three necessary ingredients for adaptive allocation at scale: (1) retrospective scoring against outcomes rather than predictions, (2) path-dependent credit assignment via decaying eligibility traces, and (3) shared-timescale structure enabling quality preservation across nesting depths.

What remains uncertain is whether biology actually satisfies these conditions, particularly P3. The formalization above states what follows mathematically from the postulates, distinguishes algebraic verification from empirical validation, and identifies five concrete measurements that would convert this theory from a structural hypothesis into established science.

The better theory isn't more elaborate. It's clearer about what kind of claim each component makes, what evidence supports it, and where the boundaries of current knowledge lie.