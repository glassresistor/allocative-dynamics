# Sheaf Gluing & N6 — Draft v1
### Reading cellular memory as a locality/gluing condition — and what the framing adds beyond existing measurements

*Status: DRAFT synthesis note. Model-level; no new verdicts (Study 5/6 evidence base cited, not re-run). Every term maps to a measurable quantity per doc 31's rule or it would have been cut.*

---

## The correspondence

| Sheaf-theoretic notion | SCAD counterpart | Measurable / evidenced by |
|:---|:---|:---|
| Local section over path segment P_i | Eligibility-gated update family on tagged sites (N3 trace M_i ← βM_{i−1} − νM_i) | trace decay rates; `digital_maps.py` verification |
| Restriction map along inclusions of segments | Trace fade/propagation: restricting to a subpath = decaying tag profile | β, ν |
| Overlap region P_i ∩ P_j | Shared sites where two allocation tasks compete for updates | overlap fraction c (Approach E) |
| Gluing compatibility condition | N6 interference bound: competing updates on shared sites must agree or one overwrites the other | Study 5/6 ρ-grid; κ(M,c) from Approach E |
| Global section | Settled self-state z* — a compatible family of local self-models across all segments (Theorem I's fixed point) | basin fraction (Approaches F/G) |
| Gluing failure | Catastrophic forgetting / interference: no compatible global assignment when overlap is unbounded and goals conflict | Study 5 (100% vs 30%); Approach E M_max boundary; Study 6 partial-overlap verdicts |

## What the framing adds — honestly

1. **Unification.** N6's "interference bounded by tag overlap," Approach E's κ(M,c), and Theorem III's basin robustness are all instances of ONE phenomenon: success/failure of gluing on overlapping covers — each with its own measurable quantity (c, κ_eff, basin fraction). One language, three walls.
2. **A derivation sketch for P6.** Disjoint multiplexing is free because disjoint sections impose no compatibility constraints; interference pricing emerges from the *necessity* of gluing rather than being assumed. This upgrades P6's status reasoning (still model-level — not a theorem).
3. **One new falsifiable prediction, not yet measured:** gluing failure should track Approach E's critical curve `c_c(M)=(κ_crit−1)/(M+κ_crit−1)` (inversion of κ(M,c)<κ_crit for M≥2; one loop is always admissible) — a measurable overlap threshold where retention degrades from "structural" to "luck of disjointness." Study 6 found partial-overlap behavior formally inconclusive; the c_c prediction gives that testbed a specific target (the registered continual-learning challenge: path-gated vs EWC/replay at equal offline budget).
4. **A limit on what category theory buys here.** It organizes and predicts; it adds no new constants — every quantity reduces to α, κ_eff, c, ν, or basin measure per doc 31's rule. And symmetric structures remain inadmissible (GLN Phase B adjudication: ordered pipelines are not symmetric — time-ordering matters); the honest structure is an ordered presheaf-like one where restriction maps follow path inclusion and trace decay, not arbitrary morphisms.

## Relation to existing evidence

- **Study 5** (disjoint vs shared routes): gluing holds trivially at zero overlap; fails under full sharing ✓ consistent with the table's failure row.
- **Study 6** (partial overlap + sleep consolidation): local gating recovered tasks regardless of route overlap at model scale — restriction maps are forgiving for gated rules; verdict formally inconclusive → exactly where c_c sharpens it.
- **Study 9** (N6 repair): protection/interference boundary exists at β ≤ 0.85 with a learn/protect tradeoff — the gluing language predicts that tradeoff as the *cost of compatibility on overlaps*, not a bug ✓.

## Pointers
Approach E (`formal/scad_multiplexing.py`) · docs/21 (NSN class) · GLN Phase B/C artifacts (`bridge_types.lean`, docs/55–56) · bookkeeping items 9–10 for the evidence base. No new script needed: every cited quantity runs from existing `formal/` code.
