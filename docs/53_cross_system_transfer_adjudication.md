# Cross-System Knowledge Transfer (GLN ↔ Allocative Dynamics): Adjudication and Vocabulary Cross-Reference

*Status: Phase A deliverable 2 of the staged cross-system plan. This document adjudicates an externally produced comparative report on GLN (`constantterm/gln`) vs this corpus, records which of its claims are verified / stale / imprecise against ground truth fetched Dec 30, 2026, and extends its mapping tables with one new natural correspondence discovered during alignment (N5). Companion: [docs/54](54_scad_corpus_atlas.md) (Phase A deliverable 3); interface layer in `formal/src/AllocativeDynamics/bridge_types.lean` (A1).*

**Flag legend:** ✅ VERIFIED (fetched source, dated) · ⚠️ STALE (superseded by newer corpus state) · ❌ IMPRECISE (misstates committed content) · 🔴 UNVERIFIED-CITATION (could not confirm existence).

---

## 1. Source verification status

| Source | Role in the report | Status |
| :-- | :-- | :-- |
| Waterloo reading-guide page (`math.uwaterloo.ca/~mrubinst/langlands_gln/`) | GLN identity, claim list, guide PDF (describes commit `9924a353b`), link to verification | ✅ VERIFIED — fetched Dec 30; states claims: local Langlands for GL*n*, reciprocity both directions, functoriality for products of restrictions of scalars, automorphy of motives, Hasse–Weil + weight–monodromy, GRH, Ramanujan at every place, Selberg eigenvalue conjecture, Sato–Tate; ~129.5K files / 18M lines; **3,858 statements in the challenge file, 29 headline** |
| Sutherland audit page (`math.mit.edu/~drew/gln/`) | Verification status of GLN proofs | ✅ VERIFIED — fetched Dec 30, page updated 15:40 UTC; details §2 |
| `leenathomas01/gln-proof-forensics` | Cited by report as independent forensics source | 🔴 UNVERIFIED-CITATION — zero search results. Do not build dependencies on it until existence is confirmed |
| `KokunoYumeto/gln-atlas` | Cited by report as atlas scaffold (Phase A deliverable 2) | 🔴 UNVERIFIED-CITATION for the repo itself; **partial corroboration:** its cited commit `2e2c0bfdd88e` matches exactly the commit Sutherland audited ✅ — so at least that reference is real |

## 2. Verified GLN facts (audit page, Dec 30 15:40 UTC)

- Repo `constantterm/gln` @ `2e2c0bfdd88e`: 129,496 Lean files, 18,164,373 lines; Lean v4.34.1 + Mathlib tag v4.34.1.
- Challenge architecture: `comparator.json` names **3,858 theorems** — 29 headline in namespace `Results`, plus 3,829 auxiliary (3,337 auto-generated `_proof_N`). Each stated with `sorry`; module `Results.All` must prove them under exactly the challenge statements.
- **Status: 6 of 8 checks passed; nothing rejected.** Passed: challenge export, comparator ("Your solution is okay!", with a documented allocator-setting wrapper), con-leche --compare and con-leche (v4.37-rc2 / v4.36), Lean paranoid, nanoda. No verdict: both con-ron runs — the 99.7 GB export exceeds con-ron's arena; it accepted the first 1,178,000,000-line prefix (67.6 GB; 1,662,498 of 2,314,919 declarations = **72%**) before declining on a size limit. Not rejections.
- **The decisive caveat, in Sutherland's words:** checks "confirm that the proofs are valid, not that the statements mean what their names suggest" — and "the challenge defines everything its statements use on top of Mathlib, in 37,779 lines." Statement *fidelity* is unreviewed by anyone.
- Documented build deviations (both transparently logged): five doc-comment commands deleted to complete the build; first pass ran without `LEAN_ABORT_ON_PANIC` because four `GaussianModel` modules trigger simp panics in Lean's own dispatcher (942 messages) — with the stated justification that a tactic panic cannot make a wrong proof pass, and the export itself was made with the flag on.
- con-leche/con-ron v4.36 declined on "reflexive member of Hironaka.PrincCert" (unsupported inductive kind; not a rejection); v4.37-rc2 handles it.

## 3. Adjudication of the pasted report

### SCAD-side profile

| Report claim | Verdict |
| :-- | :-- |
| 𝒰 = Eval ∘ Sample_η ∘ Integrate; p_B/p_A/p_C are type tags, argmax formulation deprecated | ✅ accurate (matches docs/20 and the deprecation note) |
| z* is a fixed point of own scoring, "not an optimum" | ✅ accurate (docs/20 §symbol glossary + caveat paragraph) |
| α = τ_env/τ_loop scale-invariance under stated premise P3; Lean-verified algebraic core | ✅ accurate as far as it goes — but see staleness row below |
| "Theorem I states that self-referential scoring converges to a stable fixed point" | ❌ IMPRECISE. The committed theorem (docs/20 line 105; `unit_hierarchy.unique_stable_fixed_point`) is *self-model existence*: **unique, locally asymptotically stable** z* under concavity for η < (2−ξ)/μ_max, with explicit speed-optimal contraction rate ρ* = (1−ξ)(κ−1)/(κ+1); premises P4/A1–A3 are premises there, not results. Phase C's fixed-point analysis must target this precise statement |
| "SCAD treats stages as sequential pipeline without categorical coherence conditions" / Phase A deliverable 1 (`ComposableOperator` typeclass) | ⚠️ STALE — superseded today by `scad_monoid.lean` (commit `06fe2e7`: stage-word monoid laws, no-inverse theorem, TwistSkeleton with all five category laws kernel-checked) and `bridge_types.lean` (ComposableOperator class with SCAD instance reusing those proofs; RetrospectiveScorer interface whose gauge-equivariance law is discharged by Theorem C). A separate bridge library would duplicate committed work |

### GLN-side profile

Report §2.1's core facts match the verified sources (file/line counts, 29 headline theorems, anonymous publication). Its two atlas/forensics citations are 🔴 unconfirmed (§1) — Phase A deliverable 2 was therefore rebuilt from fetched primary sources instead of the cited scaffold.

### Mapping-table verdicts (report §4)

- **N1, N3, N4: agree** — natural at meta-level. N4's payoff is realized immediately as docs/54 (independent atlas implementation; not copied from unverified sources).
- **N2 (proof DAG ↔ eligibility traces M_i): weakest of the "natural" set.** A justification-dependency graph propagates validity monotonically; M_i updates are stochastic and adaptive — directionality is opposite. Methodological inspiration only, never a formalization target.
- **F1, F2: risk levels correct; re-gated.** With scad_monoid committed, coherence conditions get added only when a concrete theorem demands them (no-stub-run discipline). Building operads over a 3-stage loop speculatively is exactly the report's own §6.3 "metaphorical transfer" failure mode.
- **I1–I4: agree fully** — no object-level correspondence between p-adic/automorphic structures and microtubule/allocation constructs. One caution recorded: this corpus has already successfully imported GLN-style *proof techniques* (Alpöge-flavored one-sided bounds in `one_sided_walls`, adelic/theta-correspondence flavor in `adelic_nesting`) as methodology; object-level invalidity does not contaminate the technique channel.

### N5 — new natural correspondence discovered during alignment

**Claim-ledger methodology.** GLN's Challenge.lean + comparator.json is a machine-readable registry separating *statements* (with permitted-axiom configuration) from *proof status*; this corpus has the same object: docs/37 external-evidence ledger + `claims.yaml` generated and drift-checked by `scripts/build_claims.py --check`. Both make "what is claimed vs what is proven" mechanically auditable. ✅ Verified on both sides; implementable today with zero new infrastructure.

**Structural resonance worth recording:** Sutherland's validity ≠ statement-fidelity distinction mirrors SCAD's own discipline of "Lean-verified algebraic core **under stated empirical premise P3**." Both systems explicitly separate a machine-checkable layer from an unreviewed semantic/premise layer. This is the deepest genuine correspondence found in the alignment, and it defines exactly what Phase C can honestly claim: transfer *methodology* for keeping those layers apart, not transfer of theorem content.

## 4. Recorded phase-gating decisions

- **Phase B:** gated — operads/presheaves only on concrete theorem demand; extend `scad_monoid`/`bridge_types` rather than building parallel structures.
- **Phase C:** proceeds as *assessment* grounded in the verified audit facts above, with the statement-fidelity caveat (37,779 author-defined lines) prominently attached to every candidate verdict. Hybrid-theorem attempts are documented per no-stub discipline: blocked until fidelity review advances; the blockage analysis is itself a deliverable.
- **Phase D:** synthesis consolidates A–C outcomes once they exist.

## 5. Pointers

A1 interface layer: `formal/src/AllocativeDynamics/bridge_types.lean` (compiles clean, zero admits). A3 atlas: [docs/54](54_scad_corpus_atlas.md). Phase B/C/D outputs land as docs/55–57 with ledger/bookkeeping entries per repo discipline.