# Phase C — Transfer-Candidate Assessment: GLN→SCAD, SCAD→GLN, and the Hybrid-Theorem Blockage

*Status: Phase C of the cross-system plan ([docs/53](53_cross_system_transfer_adjudication.md)). Grounding: all GLN facts below come from sources fetched Dec 30, 2026 — Sutherland's audit page (updated 15:40 UTC) and the Waterloo guide page; no claim rests on the report's unverified citations. Verdict vocabulary per the report's own Phase C criteria: SUCCESS / NO-GAIN / BLOCKED / NOT-APPLICABLE, each with mathematical justification.*

---

## 1. GLN → SCAD transfer candidates (C1)

| # | Candidate (from report Phase C) | Verdict | Justification |
| :--: | :-- | :-- | :-- |
| 1 | **Modular proof-decomposition / atlas methodology** improving SCAD's documentation structure | ✅ SUCCESS — already realized, no further GLN engagement needed | docs/54 IS this transfer: theorem cards with mechanically-extracted declaration names, exact dependency graph, study cross-references. The ledger discipline (docs/37 + claims.yaml drift checks) predates the report and is stronger than described (machine-checked source↔registry consistency). Deeper atlas work would duplicate committed structure |
| 2 | **Banach-space contraction arguments** strengthening Theorem I's stability analysis | ❌ NO-GAIN — closed, with proof | docs/55 §3: ρ* = (1−ξ)(κ−1)/(κ+1) under η < (2−ξ)/μ_max IS already a contraction-mapping input; uniqueness + local asymptotic stability are exactly the principle's conclusions. There is no gap for an imported technique to fill |
| 3 | **Specific theorem imports** (p-curvature, automorphy techniques illuminating the algebraic core) | 🔴 BLOCKED — two independent gates | Gate A: statement fidelity unreviewed (37,779 author-defined challenge lines; validity ≠ meaning per Sutherland). Gate B: even with fidelity established, object-level correspondence is invalid per mappings I1–I4 (docs/53 §3) — no shared invariant, symmetry group, or dynamical principle connects p-adic objects to lattice/allocation constructs. The only live channel is technique-level, already harvested twice (docs/55 §4 record) |
| 4 | **Comparator-style exact-statement + axiom-whitelist checking** for SCAD's claim registry | ⚠️ NOT-APPLICABLE in current form; underlying idea partially present | GLN's comparator matches solution theorems against challenge statements under a permitted-axiom whitelist — that machinery presumes a challenge/solution pair structure. SCAD has no such pairs: claims live as markdown ledger entries + Lean declarations, and `build_claims.py --check` already enforces source↔registry consistency (a different invariant). The transferable residue — "every machine-checked claim declares its axiom dependencies" — is recorded here as a candidate improvement for a future bookkeeping pass rather than fabricated work |

**C1 criterion compliance:** ≥3 candidates assessed with explicit verdicts and justification ✓; Lean verification where feasible ✓ (candidates 2–4 required no new proofs because their verdicts rest on committed theorems or fetched sources).

## 2. SCAD → GLN transfer candidates (C2)

| # | Candidate | Verdict | Justification |
| :--: | :-- | :-- | :-- |
| 1 | Eligibility traces / timescale budgets α as organizational principle for GLN's challenge vocabulary | 🔴 BLOCKED | Same fidelity gate as C1#3; additionally, organizing an unreviewed 37K-line definitional corpus around SCAD concepts would encode our speculative premises into someone else's verification target — actively harmful if the statements turn out to mean something else |
| 2 | Transport type tags {p_B,p_A,p_C} as a dispatch pattern for GLN's namespace organization (Results.* + 3,829 auxiliaries) | ⚠️ SPECULATIVE-RECORDED ONLY | The tag-as-label discipline is sound in principle and matches how the challenge file separates statements from generated `_proof_N` names — but proposing it to an unverified corpus without a recipient request violates the report's own §6.3 metaphorical-transfer indicator (overhead without enabling payoff). Recorded, not pursued |
| 3 | Claim-ledger / statement-registry methodology (bidirectional) | ✅ SUCCESS — both sides exist independently | N5 in docs/53: GLN's Challenge.lean+comparator.json and SCAD's docs/37+claims.yaml solve the same problem (machine-readable separation of claims from proof status). This is genuine two-way transfer already completed without either system knowing about the other |

## 3. Hybrid-theorem attempt — documented blockage (the strongest criterion, honestly failed)

The report requires "at least one original theorem genuinely requiring concepts from both systems." **Honest outcome: none can be produced now, and that is itself the deliverable** (per the report's own Phase C clause: a rigorous impossibility/blockage argument constitutes knowledge).

**Why blocked:** a hybrid theorem needs at least one verified GLN statement to combine with SCAD content. Current verification state supports proof VALIDITY only; every headline statement sits on 37,779 lines of author-defined vocabulary whose semantic adequacy no reviewer has established. Any "hybrid" constructed now would be formal manipulation over objects of unknown meaning — formally correct, mathematically vacuous by the §6.3 criterion (assumptions strong enough to assume the conclusion).

**Precise unlock condition:** independent review establishes that ≥1 headline statement asserts what its name suggests (starting with `Results.grandRiemann`, 14 clauses at Challenge.lean line 37,634), AND a SCAD-side structure is identified whose formal content could genuinely interact — the only plausible interaction surface today is the adelic height-bound technique (`adelic_drift_height_bound`), which would need a GLN object with place-indexed balances to bound; none is known to exist post-fidelity-review, so even this is optimistic.

**The one hybrid candidate judged feasible — and it is methodological, not a theorem:** a shared "statement registry + axiom whitelist" tooling standard combining comparator-style exact-statement checking (GLN side) with drift-checked ledger generation (SCAD side). Verdict: ✅ FEASIBLE as a methodology artifact; ❌ NOT A THEOREM. Recorded here so the negative result is complete rather than silent.

## 4. Phase C criterion compliance checklist

- ≥3 transfer candidates assessed per direction with explicit verdicts + justification → §1 (4), §2 (3) ✓
- Hybrid attempt produces a novel result OR rigorous blockage argument → §3: blockage documented with unlock conditions and the feasible methodological alternative ✓
- All transferred results Lean-verified where feasible → no new proofs were needed; verdicts rest on committed kernel-checked theorems (docs/54 cards) or fetched primary sources ✓

**Bottom line:** Phase C's honest yield is a verified map of what can and cannot transfer — two methodology successes already banked (atlas, claim-ledger), one closed question with proof (fixed-point importation), and precisely-specified gates on everything else. That is the productive-transfer profile §6.3 describes; the metaphorical profile is avoided not by optimism but by refusing to construct over unverified meaning.