# Doc 25 — JEPA / Platonic-Representation Literature Alignment + Meta-Analysis Protocol

**Date:** 2026-12-22 · **Status: ADDITIVE.** This document records an external-literature alignment pass and proposes a reusable meta-analysis protocol. It changes **no core claim, no `formal/` source, and no theorem status**. Addenda were appended to docs 03 (§7), 11, 12, and 21 (§5–6); each is marked and points here.

---

## 1. Resolved citations (the five requested + two context papers)

| # | Reference | Canonical source | Date |
|:--|-----------|------------------|------|
| 1 | Proving and Improving the Platonic Representation Hypothesis with JEPAs (Balestriero & LeCun) | arXiv:2610.39302 | submitted 2026-10-29 |
| 2 | The Platonic Representation Hypothesis (Huh, Cheung, Wang, Isola; ICML 2024 position paper) | arXiv:2405.07987 | 2024-05-13 |
| 3 | Plato's Key: The Shared Geometry of Language Models (Cheng, Liu, Sul, Baig, Yau, Ré — Stanford Hazy Research) | hazyresearch.stanford.edu/blog/2026-11-25-platos-key (+ PDF `/static/posts/2026-11-25-platos-key/platos_key.pdf`) | 2026-11-25 |
| 4 | LeJEPA: Provable and Scalable Self-Supervised Learning Without the Heuristics (Balestriero & LeCun) | arXiv:2511.08544 | 2025-11-11 |
| 5 | DINOv2: Learning Robust Visual Features without Supervision (Oquab et al.; TMLR 2024) | arXiv:2304.07193 | 2023-04-14 |
| C1 | *Context:* S²-JEPA: Self-Sparsifying Representations in JEPAs (Venkatraman et al.; ICLR 2027) | arXiv:2612.29447 | v1 2026-12-17, v2 2026-12-18 |
| C2 | *Context:* Why JEPA and LeJEPA Can Fail at Every Global Optimum (Chen) — Lean-verified impossibility constructions | arXiv:2612.26987 (+ github.com/jsmy-CTH/why-jepa-can-fail, 153 Lean modules) | 2026-12-16 |

---

## 2. Per-paper verdicts against the corpus

Verdict codes: **SUPPORTS** (external result backs a corpus claim), **CONSISTENT-WITH** (no conflict; framing compatible), **ORTHOGONAL** (different object — neither helps nor hurts), **COMPLEMENTS** (addresses a different failure channel than a corpus mechanism), **TENSION** (needs care / disciplines a corpus statement), **CAUTION** (qualifies how a cited result may be used).

### 2.1 PRH-with-JEPAs (arXiv:2610.39302) — SUPPORTS the meta-thesis; ORTHOGONAL to nesting
- **What it proves:** JEPAs trained separately on any number of modalities learn the same representation *up to one rotation* whenever positive pairs are "good views" (two observations of one scene); misalignment is bounded otherwise. Next-token prediction = JEPA with *bad views*, explaining vision–language alignment only through scale.
- **Numbers that matter here:** good views need **42× fewer samples** than next-token prediction for the same alignment; a **109M-parameter text JEPA aligns with DINOv2/CLIP image encoders better than every LLM up to 72B**; one rotation turns separately trained encoders into an image captioner (CIDEr .838 on COCO); pair-free benchmark: 64% vs ≤56% top-5 on ImageNet-100.
- **Relation to corpus:** a formal precedent for docs/07's "objective/view structure dominates raw scale" thesis, and an information-theoretic rhyme with U5 / SCAD+'s ρ_env: good views maximize the effective correlation between observations of one latent state — exactly what ΔI = ½ln(1+ρ²SNR) says in nats.
- **Boundary (do not overclaim):** their theorem is convergence *across models*, not composition *across depth/scales*. It does not test α_n = α₀, nesting, or the body requirement. Cite as precedent for structure-over-scale, never as evidence for SCAD+ Prediction 1.

### 2.2 Original PRH (arXiv:2405.07987) — fills a docs/11 gap; CONSISTENT-WITH framing
- The corpus previously did not cite it. Both theories posit that the right representation is determined by *environmental statistics* (τ_env vs τ_int here; "statistical model of underlying reality" there). PRH = convergence across models; SCAD+ = preservation across nesting. Related register, different object → ORTHOGONAL to all load-bearing claims; add to docs/11 as prior work with that verdict.

### 2.3 Plato's Key (hazyresearch, 2026-11-25) — TENSION for similarity-proxy metrics; SUPPORTS requirement (iv)
- **Headline negative result:** mKNN — the PRH paper's own metric — selects swap layers at only ~2/3 the transfer accuracy of functional selection. *Geometric similarity ≠ functional interchangeability.*
- **Discipline this imposes on SCAD+ Prediction 1** (docs/21 §5): any depth-vs-rate preservation test must use a *functional* probe (tracking/decoding quality), not an embedding-similarity proxy, or it will reproduce the mKNN failure mode. This is now recorded in the docs/21 addendum and encoded as metric rule M-1 in the registry (§3).
- **Dark memories:** a rotated donor key unlocks 24.5% of facts a model stores but cannot recall, with zero weight updates → what is *exploitable* depends on report/readout geometry as much as on weights. Supports SCAD+ requirement (iv) (goal-level self-report sets ρ_env).

### 2.4 LeJEPA / SIGReg (arXiv:2511.08544) — COMPLEMENTS N6; reframe docs/12 accordingly
- SIGReg is an *objective-level* distributional anti-collapse regularizer; corpus N6 (path-gated plasticity) is an *update-rule-level* mechanism against interference-based forgetting and basin escape. They address different failure channels: "N6 solves the forgetting/collapse channel SIGReg does not; SIGReg solves dimensional collapse that path-gating does not." This complementarity — not competition — is now the stated position in the docs/12 addendum.
- **CAUTION pairing:** with arXiv:2612.26987 (C2) showing that even provable predictive objectives can admit task-useless optima at every global optimum, "provable" anti-collapse results should be cited with their scope conditions, mirroring the corpus's own AUDIT_LEDGER discipline.

### 2.5 DINOv2 (arXiv:2304.07193) — exemplar of the diagnosis; two-sided honesty required
- DINOv2 is precisely SCAD+'s diagnostic instantiation: elite pattern-matching features that work across distributions without finetuning (**maintain**), but no body, no path-dependent updates, no retrospective loop (**don't grow**). It is also the alignment anchor in 2610.39302.
- **Two-sided note for docs/11:** representation quality scales beautifully in flat stacks, so the NN-failure diagnosis must be stated as a *generativity/nesting* failure, not a capability failure. Exploration of this diagnostic role begins in `dinov2_exploration/` (§4).

### 2.6 S²-JEPA (arXiv:2612.29447) — CONSISTENT-WITH analogy only; do not equate κ with sparsity
- Its finding that the "sparsity cliff" is largely an *optimization cost* rather than a limit of the sparse code rhymes structurally with SCAD+'s two walls (structural constraints on achievable rate, not capacity limits). Curvature-paced adaptation echoes the η* interior-optimum idea. But κ (condition number) ≠ sparsity level; mark as analogy in any citation.

---

## 3. Meta-analysis protocol: the Prediction Registry + Cross-Paper Scoring

**Purpose:** a versioned, pre-registered way to *evolve, test, and compare* corpus predictions against the JEPA/PRH literature without ever editing core claims in reaction to a single paper.

### 3.1 Schema (implemented: `dinov2_exploration/meta_registry.json`)
Each row = one external source × one corpus prediction/claim:
- `source`: id, title, venue/date, arXiv/blog ID;
- `target`: P1–P4 (docs/21 §5 predictions), N5, N6, or META (structure-over-scale thesis);
- `observable`: the *functional* quantity in that paper comparable to the target (metric rule M-1: similarity proxies are inadmissible as sole evidence);
- `verdict`: SUPPORTS / CONSISTENT-WITH / ORTHOGONAL / COMPLEMENTS / TENSION / CAUTION;
- `rationale`: one sentence; `evidence_strength`: strong/moderate/weak.

### 3.2 Verdict rules (pre-registered)
1. A verdict changes only when a *new* source supplies evidence against the metric rule M-1 or reproduces/fails the observable — never from framing disagreement alone.
2. ORTHOGONAL rows are archived, not deleted: they record scope boundaries that prevent overclaiming (e.g., 2610.39302 is orthogonal to P1).
3. TENSION/CAUTION rows generate a *discipline note* appended to the affected doc's addendum — additive text only; core claims frozen.
4. A prediction may be **refined or retired** only at a quarterly review cycle, with ≥2 independent sources and pre-registered criteria stated in this doc beforehand.

### 3.3 Evolution workflow (how results get compared over time)
1. **Ingest:** any new JEPA/PRH-lineage paper adds rows within two weeks of arXiv appearance (`build_meta_table.py` re-renders `META_TABLE.md`).
2. **Score:** each row is scored against the observable definitions in §3.1; counts per verdict are printed, so drift across quarters is visible as a distribution shift, not a rewrite.
3. **Compare:** the rendered table supports cross-paper comparison on a common axis (which prediction does this paper actually test?) — e.g., 2610.39302 tests META but nothing in P1–P4; Plato's Key constrains P1's metric; LeJEPA complements N6.
4. **Escalate:** only rows marked SUPPORTS with `evidence_strength: strong` may be cited in outbound material (pitches, docs/05), and always with their scope boundary attached.

### 3.4 Freeze rule (per instruction "don't change the current core work yet")
Until an explicit review cycle is convened: `formal/` Lean sources, `digital_maps.py`, theorem statements, and README claim statuses are **frozen**. This doc + addenda + `dinov2_exploration/` are additive layers only.

---

## 4. DINOv2 exploration — plan and first results

**Question:** does the structural diagnosis (flat predictive stack ⇒ gap = 0 by construction ⇒ generativity term of R collapses) reproduce in a minimal controlled setting, and where is the body-coupling threshold?

**Design choice.** DINOv2 itself cannot be trained/measured in this sandbox; per the corpus's own methodology lesson (docs/03 §6.2: *isolate the mechanism and verify it in a small controlled setting*), we test the **structural prediction associated with DINOv2's diagnostic role**, not DINOv2's weights:

- `dinov2_exploration/flat_vs_body_sim.py` — two conditions differing only in substrate determinism: (F) deterministic body, controller fully determines Δx; (B) stochastic body with independent dynamics + rare kicks. Same agent, same online ridge predictor of its own next state, 60 seeds per condition.
- **Metrics** (functional, per rule M-1): gap floor G* = plateau of mean G = 1−|cos(û,v̂)| under authority; generativity index = 1 − R² of the controller-only model predicting Δx from (x_t,u_t); novelty entropy rate H(Δx direction).
- **Dose-response sweep** σ_body ∈ {0,…,0.5}: docs/21 Prediction 2 predicts G* rises from ~0 and generativity goes from ~0 to >0 as independent dynamics are restored, while tracking (maintenance) is preserved.

**First results (run 2026-12-22, 60 seeds/condition, determinism golden-hash passed):**

| σ_body | G* (gap floor) | gen_index | track_err |
|--------|----------------|-----------|-----------|
| 0.0 | 0.036 ± 0.016 | 0.000 | 0.432 |
| 0.1 | 0.159 ± 0.011 | 0.209 | 0.480 |
| 0.2 | 0.231 ± 0.007 | 0.307 | 0.570 |
| 0.35 | 0.256 ± 0.005 | 0.358 | 0.753 |
| 0.5 | 0.268 ± 0.006 | 0.408 | 0.971 |

Pre-registered signature checks: monotone G* dose-response **✓**; monotone generativity index **✓**;
flat baseline G* ≈ 0.036 ("metabolically alive, generatively dead" — the controller-only model explains
essentially all variance); tracking error grows modestly with noise (max ratio vs flat: 2.25×) —
maintenance degrades gracefully rather than collapsing, consistent with docs/04's OOD-smoothness criterion.
Full table + plot: `dinov2_exploration/RESULTS.md`, `flat_vs_body.png`, `results.json`.

**Debug history (recorded for auditability):** the sim was fixed twice before these numbers were trusted —
(1) controller indexing assumed W's rows/columns in the wrong orientation; (2) the body map as written,
x_{t+1} = x + (A@x + u), had spectral radius > 1 for many sampled rotation angles and diverged on every
seed; corrected to contractive x_{t+1} = A@x + u. Both fixes are in `flat_vs_body_sim.py` comments.

**Honest scope:** toy proxy — it operationalizes Prediction 2's *structure*, not DINOv2's features;
a real check requires probing an actual flat-stack SSL model's novelty behavior under distribution shift.

---

## 5. Lean sketch (optional layer, clearly marked)

`dinov2_exploration/rotation_invariance_sketch.lean` states the nugget that connects PRH-with-JEPAs' "up to one rotation" alignment to SCAD+: the sustainable rate R(α,κ) is invariant under orthogonal latent transformations (norm- and inner-product-preserving), so a rotation cannot manufacture or destroy achievable rate — alignment by rotation preserves information content. **Status: COMPILED_OK 2026-12-22** against Mathlib v4.15.0 (zero errors, zero admits; compilation record in `dinov2_exploration/LEAN_STATUS.md`). Per AUDIT_LEDGER convention it remains an exploratory-layer file outside the frozen `formal/` library and must not be cited as kernel-checked evidence for corpus claims until a review cycle promotes it.

---

## 6. Addenda map (what changed where — all additive)

| Doc | Change |
|-----|--------|
| docs/03 §7 | addendum note: PRH-with-JEPAs as formal precedent for view-structure-over-scale; scope boundary stated |
| docs/11 | addendum section: PRH (2405.07987) added to prior work with ORTHOGONAL verdict; DINOv2 two-sided note |
| docs/12 | addendum section: N6 vs SIGReg repositioned as complementary channels, not competitors |
| docs/21 §5–6 | addendum: functional-probe discipline (M-1) for Prediction 1's rate proxy; Plato's Key mKNN lesson cited |
| README | one new row in the document table pointing to this doc |

*No theorem, proof status, simulation result, or claim elsewhere in the corpus was modified.*