# Phase B — Category-Theoretic Bridge: Gated Decisions, Discharged Coherence, and Fixed-Point Obstructions

*Status: Phase B of the cross-system plan ([docs/53](53_cross_system_transfer_adjudication.md) §4 records the gating decision this document implements). Executed per no-stub-run discipline: every kernel-checked claim lives in `bridge_types.lean` Part 4; everything else is analysis with explicit unlock conditions.*

---

## 1. Why no separate operad module was built — and what discharged the demand anyway

Phase B deliverable 1 asked for an operad on {Eval, Sample_η, Integrate} with coherence conditions across system boundaries. Two findings made the full construction unnecessary or vacuous:

**(a) The demanded coherence condition already exists, kernel-checked.** The report's own risk note (F1: "may produce trivially true but uninformative morphisms") applies to building operadic scaffolding over a 3-stage loop whose stages were never given categorical types. What the pipeline actually needs — and what Phase B deliverable 2's presheaf restriction maps would have encoded — is **stream-level naturality of evaluation under re-anchoring**. That is now `Bridge.eval_stream_naturality` (bridge_types Part 4): an equality of entire observation streams, one line over Theorem C, with the corollary `reanchor_stream_shift` stating that re-anchoring is index translation on observations, never a rewrite. The verdict-level equivariance field of `RetrospectiveScorer` is its shadow.

**(b) A nontrivial SYMMETRIC operad cannot exist here — for a structural reason.** Operads' defining feature is permutation-equivariant composition; that requires stage reordering to be admissible. 𝒰's semantics is dataflow-ordered (Integrate propagates → Sample_η draws from the propagated signal → Eval scores against outcomes); permuting stages changes meaning, as the external report itself observes (§3.4: "you cannot simply permute stages without changing meaning"). The honest algebraic structure on an ordered pipeline is therefore the **monoid** already built in `scad_monoid.lean` (associativity + identity, no inverses — and the no-inverse theorem proves that's a feature, not a bug). Building a symmetric operad module would manufacture exactly the vacuous morphisms F1 warned about.

**Recorded decision:** coherence conditions get added to scad_monoid/bridge_types only when a concrete theorem demands them. As of this commit, none does beyond what Part 4 discharges.

## 2. Presheaf instantiation test — BLOCKED, with precise unlock condition

Deliverable 2 asked to "test whether GLN's functorial language can instantiate the presheaf structure meaningfully." The test requires verified GLN content. Current state (docs/53 §2): proof **validity** passed 6 of 8 independent kernels with nothing rejected, but statement **fidelity** rests on 37,779 author-defined challenge lines that no one has reviewed — Sutherland's own caveat: checks confirm proofs are valid "not that the statements mean what their names suggest."

Instantiating a presheaf against unverified statements would produce formally correct nonsense about objects whose meaning is unknown — the §6.3 failure mode ("transfer requires assumptions so strong they effectively assume the conclusion"). **Blocked until:** an independent review establishes that at least one GLN headline statement (e.g., `Results.grandRiemann`) asserts what its name suggests, AND its functoriality statements (`Results.functoriality_all_representations`, 12 clauses) are semantically reviewed. The SCAD-side presheaf data structures (AdmissiblePerturbation families, shiftAction action laws) already exist and would instantiate immediately once that gate opens.

## 3. Fixed-point transfer attempt — success on the SCAD side, obstruction list for importation

**The finding:** there is nothing to import for Theorem I, because the Banach structure was already present. docs/20's committed theorem (`unit_hierarchy.unique_stable_fixed_point`) gives uniqueness + local asymptotic stability of z* under concavity for η < (2−ξ)/μ_max with **explicit contraction rate ρ* = (1−ξ)(κ−1)/(κ+1)**. That is precisely a contraction-mapping-principle input: the fixed-point machinery GLN-style arguments would borrow already runs inside our own proof. The transfer attempt "succeeds" trivially in one direction and has no work to do.

**Obstruction list for importing p-adic/adelic FIXED-POINT TECHNIQUES into Theorem I's stability analysis** (report F2, high-risk rating confirmed):
1. z* lives in an ODE/dynamical state space with concavity hypotheses — not in any arithmetic or adelic object; there is no Frobenius-type operator whose eigenvalues could be bounded p-adically.
2. The η-bound is an analytic contraction condition on a real parameter, not a congruence or valuation condition; p-adic methods have nothing to bite on.
3. Neither system currently possesses the "common topological or metric framework" F2 would require — constructing one for its own sake violates the gating decision in §1.
4. Conversely, importing SCAD's stability arguments into GLN faces the mirror obstruction: no dynamical-systems content exists in arithmetic geometry to receive them.

**Per report §6.3:** a documented failure with identified obstructions is itself knowledge about the relationship between the systems — recorded here as such.

## 4. What DID transfer (methodology channel) — running record

| Technique | GLN-style origin | SCAD landing site | Status |
| :-- | :-- | :-- | :-- |
| One-sided-bound proof architecture (Alpöge–Claude RH-proof style: vary an auxiliary parameter to remove a proviso) | reported in the external comparison's fixed-point/resonance discussion | `one_sided_walls.crossing_criterion_anchor_invariant` — anchor variation removes level-dependence exactly as Prop 3.2 varies d | committed, kernel-checked |
| Adelic / theta-correspondence flavor (place-indexed balance as a coboundary) | adelic representation theory vocabulary | `adelic_nesting.place_convex_bound`, `adelic_drift_height_bound` — heights and tails bounding drift uniformly in n | committed, kernel-checked; Study 23's defect mass estimates these hypotheses at ensemble scale |
| Claim-ledger separation (statements vs proof status as machine-readable registries) | Challenge.lean + comparator.json architecture | docs/37 ledger + `claims.yaml` via `build_claims.py --check` drift detection | both sides exist; N5 in docs/53 §3 |

The object-level channel remains invalid per mappings I1–I4 (docs/53) — and the methodology record above is why that verdict must not be over-read: technique transfer has already paid off twice, kernel-checked.

## 5. Unlock conditions summary

- **Operads/presheaves:** reopen only on concrete theorem demand (§1) or GLN statement-fidelity review (§2).
- **Fixed-point importation:** closed unless a common framework is constructed for independent reasons; ρ* already supplies the contraction input internally (§3).
- **Methodology channel:** open-ended — every new committed technique gets a row in §4.