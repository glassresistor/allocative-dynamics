# SCAD vs. Quantum Max Cut Product States — A Meta-Analysis

> **Why this document exists.** Parekh & Thompson, *"An Optimal Product-State Approximation for 2-Local Quantum Hamiltonians with Positive Terms,"* Quantum 10, 2315 (Dec 22, 2026; arXiv:2206.08342v4) looked structurally close to SCAD's core object. This note does the comparison honestly: where the resemblance is real, where it is only formal, and what — if anything — SCAD can legitimately take from it. It follows the doc 29 pattern (side-by-side table, concessions, discriminating claims). All numerical calibration was re-run in this sandbox; scripts live in `qmc_analysis/`.

**Verdict up front:** the resemblance is real but *structural*, not substantive. Both projects ask the same shape of question — "what can a restricted class of states/policies achieve on an objective built from local (pairwise) terms, and what is the ceiling?" — but they live in different worlds: the paper bounds approximation ratios for spin Hamiltonians; SCAD is a biological theory of nested goal-seeking allocation. The payoff is three transferable ideas (§4), not validation.

---

## 1. What the paper does (one paragraph)

QMC maximizes ⟨ψ|H|ψ⟩ over *all* quantum states, H = Σ w_ij·(I − X_iX_j − Y_iY_j − Z_iZ_j)/4 over graph edges (each term PSD, no 1-local parts). Prior best classical guarantee was 0.498 via a basic SDP relaxation; improving it is conjectured UG-hard, mirroring Max Cut. The paper gives a **classical 1/2-approximation using only product states that is unconditionally optimal** — simple examples exhibit exactly a factor-2 gap between the best product state and the true quantum optimum. The engine: a new **nonlinear monogamy-of-entanglement inequality on triangles** derived from level 2 of the quantum Lasserre hierarchy (Lemma 7 below), plus an analytic monotonicity argument (Lemma 6) that replaces numerical search over a parameter interval with a single algebraic check at γ = 0.911. Results extend to positive 2-local Hamiltonians without 1-local terms and to the Heisenberg model.

## 2. Side-by-side: where they rhyme

| Dimension | Parekh & Thompson (QMC) | SCAD |
| :--- | :--- | :--- |
| **Core object** | argmax ⟨ψ\|H\|ψ⟩, H = Σ positive 2-local terms | argmax F_complete(p), p = {p_B, p_A, p_C} on the allocation manifold (docs/20 §1) |
| **Locality structure** | Pairwise couplings only; "no 1-local parts" is load-bearing | Nested units: parent model = average of children + *inter-child correction* — local terms plus coupling between them (P2) |
| **Restricted-class question** | Product states vs. full quantum states → tight bound 1/2 | Factorization analog: if allocation policies across nested levels were fully independent, what tracking quality survives? U3′ "two walls" is this flavor of ceiling result (docs/17) |
| **Certification style** | Exact nonlinear inequality from Level-2 Lasserre; analytic single-point check instead of numeric search | Lean-proven theorem stack + sympy verification (`formal/AUDIT_LEDGER.md`); same epistemic ambition — exact statements over heuristics |
| **Worst-case vs. typical** | Worst-case tightness (infimum over instances = 1/2) | Walls are per-level conditions (α<1 depth wall; κ_crit quality wall), not instance infima |

## 3. The one deep connection — entanglement as the price of going beyond factorization

Their headline negative result: product states cap out at exactly half the optimum, and a derived monogamy inequality quantifies *why* pairwise correlations among three units cannot be freely shared (Lemma 7: for SWAP expectations p,q,r on a triangle, M ⪰ 0 ⟺ 0 ≤ p+q+r ≤ 3 **and** p²+q²+r²+2(p+q+r)−2(pq+pr+qr) ≤ 3).

Mapped onto SCAD's nesting: the inter-child correction in P2 *is* the analog of entanglement — precisely the part lost if each level only runs its own local loop without sharing state with siblings. Their inequality is structurally a proof that three-unit pairwise coupling obeys an exact algebraic feasibility region; SCAD's Theorem III basin analysis and docs/17 κ-wall are, in spirit, asking what happens when inter-unit constraints bind. This gives SCAD+ a concrete mathematical vocabulary: "inter-child correction" could someday be analyzed with monogamy/LOCC-style tools rather than purely by simulation.

## 4. What transfers (and how it was calibrated here)

### 4.1 Their tightness construction, run numerically in this sandbox (`qmc_analysis/tightness_calibration.py`, `tightness_limit.py`)

QMC terms verified as singlet projectors (eigenvalues {0,0,0,1}); product-state energy optimized by coordinate ascent on Bloch vectors (exact per step — energy is linear in each qubit's state given the others), independently cross-checked with spherical grid + Nelder-Mead polish. The weighted-triangle family K3 weights (1, 1, w) reproduces their "simple example" gap:

| w | E_quantum | best product state | ratio |
| :--- | :--- | :--- | :--- |
| 1 | 1.500 | 1.125 (= analytic ceiling (3+3/2)/4) | **0.750** |
| 2 | 2.500 | 1.5625 | **0.625** |
| 4 | 4.500 | 2.531 | **0.5625** |
| 16 | 16.500 | 8.508 | **0.5156** |
| 64 | 64.500 | 32.502 | **0.5039** |
| 256 | 256.500 | 128.500 | **0.5010 → 1/2 as w→∞** |

E_quantum = w + ½ exactly on this family while E_prod → w/2 + ½: the ratio converges to their claimed optimum of 1/2 from above, and no scanned instance exceeded it (consistent with Theorem 3; ascent gives a lower bound on E_prod_opt, so true ratios can only be higher — none approached violating 0.5 within optimizer error). Lemma 7's feasible-region equivalence was also checked empirically: **0 mismatches in 20,000 random triples** between the two polynomial conditions and M ⪰ 0.

### 4.2 The certification technique (`qmc_analysis/lemma7_symbolic.py`, log in `lemma7_verification_log.txt`)

Lemma 7 re-certified symbolically with exact arithmetic: (i) C's eigendecomposition verified to zero residual; (ii) the Schur-complement condition on the open branch simplifies to exactly **3 × (inequality-14 residual)** — a constant-factor equivalence, no numerics needed. This is the pattern worth stealing for SCAD, and it is templated in `formal/qmc_certification_template.md`: *prove monotonicity algebraically so that a min-over-a-continuum reduces to one endpoint check* (their Lemma 6), then discharge the single point symbolically.

### 4.3 Monogamy as a design constraint for nesting

If SCAD+ ever formalizes "factorized allocation across nested levels," the K3 gap construction above is a ready-made worst-case instance to test whether the walls behave analogously at small scale — cheap, and diagnostic of whether docs/17's κ-wall mirrors a factorization ceiling.

## 5. Honest concessions (what does NOT transfer)

- **Different physics.** Their H is an abstract spin system; SCAD's p_A invokes actual tunneling events under Tegmark decoherence bounds (P5). Nothing in the QMC literature bears on whether warm microtubules sample anything. The formal rhyme must not smuggle physical credibility into mechanism claims.
- **Different objectives.** QMC maximizes energy with no cost term; F_complete is explicitly benefit-minus-cost with concave E (Theorem I/III machinery). Positive-semidefinite terms ≠ concave evaluation; the mapping is loose.
- **"Product states" ≠ "factorized levels."** Product state = no entanglement across *all* qubits; SCAD nesting is hierarchical with parent-average + correction. The analogy is suggestive, not an isomorphism.
- **Their own cautionary parallel.** The paper frames product states as a *limitation* ("further evidence that product states are essential"). Any SCAD claim resting on unentangled local sampling should note this cuts both ways: entanglement-free strategies have provable ceilings in their setting; P5's decoherence boundary is SCAD's version of the same humility.

## 6. Discriminating claims (doc-29 style)

If SCAD were "just QMC wearing biology," then:
- **D1.** F_complete would be linear in a state vector with PSD pairwise terms — it is not; E is concave over policies, and the manifold has no tensor-product structure.
- **D2.** The scaling story would reduce to graph degree (Brandão–Harrow: product states near-optimal as degree grows) — SCAD's walls are about timescale ratios α and condition numbers κ_n by depth, not connectivity density.
- **D3.** Nesting would preserve exact optimality across levels — U3′ explicitly says invariance is necessary but *not sufficient* (finite critical depth; quality wall at κ_crit).

All three discriminate against the naive identification. The paper remains valuable as prior art on tight bounds for restricted strategy classes, and its Lemma 6/7 certification pattern is genuinely reusable.

## 7. How to cite it (if cited publicly)

As prior work on **tight approximation bounds for restricted strategy classes over pairwise-coupled objectives**, alongside AGM 2015 / PT21 lineage — *not* as support for quantum-biology or microtubule-sampling claims. Subsequent literature note: the field has moved to partially-entangled strategies (Apte, Lee, Marwaha, Parekh & Sud, ESA 2025; current general-graph SOTA 0.614), which anchors this paper as the product-state baseline it claims to be.

## 8. Artifacts in this sandbox

| File | What it is |
| :--- | :--- |
| `qmc_analysis/tightness_calibration.py` | Def-4 term verification, K3/K4/random-graph ratio scan, Lemma 7 region check (20k samples) |
| `qmc_analysis/tightness_limit.py` + `tightness_limit_results.json` | Weighted-triangle limit test w→∞ with grid+Nelder-Mead verification |
| `qmc_analysis/lemma7_symbolic.py` + `lemma7_verification_log.txt` | Exact symbolic certification of Lemma 7 (sympy) |
| `formal/qmc_certification_template.md` | Recipe for porting the Lemma-6/Lemma-7 certification pattern to SCAD's κ_crit wall claims |
