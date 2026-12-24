# QMC Certification Template — Porting Parekh & Thompson's Proof Pattern to SCAD Walls

**Source:** O. Parekh & K. Thompson, *An Optimal Product-State Approximation for 2-Local Quantum Hamiltonians with Positive Terms*, Quantum 10, 2315 (2026); arXiv:2206.08342v4. Sections cited below are from that paper.

**Status of this document:** WRITTEN template + CALC verification of the *source* lemma only. Nothing here is a new SCAD theorem; it is a recipe for upgrading existing SCAD wall claims (docs/17, Theorems I–III) from SIM/CALC status to algebraically certified bounds. Evidence codes per `AUDIT_LEDGER.md`.

---

## 1. The three transferable patterns

### Pattern A — "Monotonicity + single-point check" (their Lemma 6)

**What they did.** To bound min over a continuum of edge values v ∈ (−1/3, γ] of g(v) = (1+F(3,v))/(1+3v), they proved analytically that g is *decreasing* on the interval (via sign analysis of h(v,v) = dg/dv built from ₂F₁ series bounds), so the minimum reduces to a single endpoint evaluation at γ. A numerical search over an interval was replaced by one algebraic lemma plus one point check.

**Why it matters for SCAD.** docs/17's κ-wall is currently "proven + simulated S1–S4": the claim that T_adapt(κ) → ∞ as κ → κ_crit(α₀, ε_floor), and that quality dies past κ_crit, rests on curves measured by simulation. The Lemma-6 pattern says: if you can show d/dκ of the relevant quantity has a fixed sign (or bound it via series/algebraic inequalities), the wall location becomes an exact statement checkable at one point — e.g., verify T_adapt(κ_crit) = ∞ or the contraction condition ρ*(η) < 1 fails, symbolically.

**Recipe.**
1. Write the wall quantity as a single-variable function (e.g., G(κ) := required env-cycles to reach ε_floor given ρ*(η)=(1−λ)(κ−1)/(κ+1) and η < (2−λ)/μ_max).
2. Prove sign-of-derivative or monotonicity algebraically — sympy first (`theorems_I_III_verify.py` pipeline), then Lean if it ports cleanly into `unit_hierarchy.lean`'s existing spectral-bound hypotheses (`hbound`, `hspec`).
3. Discharge the boundary condition at one explicit parameter value.
4. Record in AUDIT_LEDGER as CALC (sympy) or LEAN-PROVEN per outcome; never upgrade SIM rows to PROVEN without this step.

### Pattern B — "PSD ⟺ finite polynomial inequalities" (their Lemma 7)

**What they did.** The Level-2 Lasserre moment matrix M(p,q,r) built from triangle SWAP expectations is PSD **iff** two explicit polynomial conditions hold: 0 ≤ p+q+r ≤ 3 and p²+q²+r²+2(p+q+r)−2(pq+pr+qr) ≤ 3. Proof route: block Schur complement + exact eigendecomposition of C (λ₁ = s, λ₂₃ = (3−s)/2).

**Verified here.** `lemma7_symbolic.py` re-certifies this with sympy exact arithmetic: eigenvector residuals zero; the Schur numerator simplifies to exactly 3×(inequality-14 residual) — constant-factor equivalence, no numerics. Log: `qmc_analysis/lemma7_verification_log.txt`. Empirical region check: 0 mismatches in 20,000 random triples (`tightness_calibration.py` Part 2).

**Why it matters for SCAD.** The analog of "M ⪰ 0" for a nested level is *feasibility of the inter-child correction within the stability window*: given children's models and couplings, when does there exist a parent self-model M* satisfying concavity + basin conditions (Theorem I/III)? Pattern B says: replace "does a feasible object exist?" (an infinite-dimensional search) with "do finitely many polynomial inequalities in canonical coupling coordinates hold?" — exactly checkable.

**Recipe.** Identify the small number of *canonical configurations* whose feasibility implies all others by symmetry/monotonicity (their SWAP trick: one vector per edge instead of three; their Fact 2/L is-a-matching reduction). For SCAD nesting, candidate canonical configurations are the worst-case child-pair couplings at depth n — e.g., uniform coupling vs. maximally anisotropic κ_n. Prove the reduction lemma (symmetry or averaging argument), then certify each configuration with Pattern A/B tooling.

### Pattern C — "Exact certificate over asymptotics"

Their whole framing: a classical CSP-like problem whose approximability is *resolved* (tight 1/2) rather than merely bounded, because the output guarantee is exact against an exactly-computable upper bound (ℒ₂). SCAD's corpus already prefers Lean-proven exact statements; this template exists to convert docs/17's measured walls into that class.

## 2. What does NOT transfer

- **The Lasserre hierarchy itself.** ℒₖ requires quantum pseudo-densities on a tensor-product Hilbert space (Def. 6, Lemma 2). SCAD's evaluation landscape is a classical concave manifold — no moment hierarchy applies. Use Theorem I/III machinery (concavity, Hessian bounds) directly; Pattern B transfers as *method*, not as SDP.
- **Positivity assumptions.** QMC terms are PSD by construction; F_complete is benefit-minus-cost with concave E. Do not map "positive Hamiltonian" onto "concave evaluation" — the ledger already flags strong concavity of E as assumption gap G2, open at modeling level.
- **Physical claims.** Nothing here supports P5 or microtubule sampling; see docs/34 §5 for the full concession list.

## 3. Calibration data now available in-sandbox

`qmc_analysis/tightness_limit.py`: on K3 weights (1,1,w), E_quantum = w + ½ exactly while best product state → w/2 + ½; ratio runs 0.75 → 0.625 → … → 0.501 at w=256 and converges to the paper's optimal 1/2 from above, with grid+Nelder-Mead verification of E_prod_opt at small w (`tightness_limit_results.json`). If SCAD+ ever formalizes a factorized-allocation ceiling across nested levels, this family is the ready-made worst-case testbed.

## 4. Reproduction

```
cd qmc_analysis
python3 tightness_calibration.py   # Def-4 structure, K3/K4 scan, Lemma 7 region check
python3 tightness_limit.py         # w→∞ limit test + verification (writes JSON)
python3 lemma7_symbolic.py         # exact symbolic certification of Lemma 7 (writes log)
```
