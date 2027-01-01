# Hardoff Findings Draft

*Adversarial re-read of the SCAD corpus. Each finding gives its claim status category, both sides with citations or reproduced script output, and a minimal fix. No existing document was modified; this file is findings only.*

---

## F1 — N4 / `α_n = α₀` registered as unconditional **Proven** although it is proven only given P3

**Severity:** critical  
**Lens:** contradiction / status-tag drift  
**Claim status:** should be `[PROVEN given premises]` (P3 self-similar timescales); empirical content of P3 is `[ASSUMED]/[OPEN measurement]`. It is registered as unconditional `Proven`.

**Sides.**
- `docs/45_bookkeeping.md:14`: N4 status is “✅ **Proven** in Lean 4 (U3.1, ring-proven + sympy).” This parses into `claims.yaml`, where the N4 entry has `raw_status: "**Proven** in Lean 4 ..."` and `status_key: proven_or_verified` (`claims.yaml` lines 32–38).
- `docs/20_scad_theory.md:122`: N4/U3 row says “Under P3 (self-similar timescales), α_n=α₀ for all levels... Algebraically verified (U3.1) + sympy; **empirical status depends on P3**.”
- `formal/UNIT_HIERARCHY_PROOFS.md:79`: “This is an algebraic identity *given P3*, not a proof that biology satisfies the premise... U3.1 should be described as 'algebraically verified under P3' rather than simply 'proven.'”
- `docs/42_notation_and_status.md:94`: “The cancellation itself is proven algebra (Lean 4); **P3 — the premise doing all the work — is untested in biology**.”

**Minimal fix.** Change N4’s canonical status to `[PROVEN given P3]` / `proven_given_premises`, with raw_status explicitly saying “algebraically verified under P3; empirical content remains the designated τ_env/τ_loop measurement.” Because docs/45 is append-only and claims.yaml is frozen, record this as a new bookkeeping correction entry and regenerate `claims.yaml` only if the freeze rule permits an erratum.

---

## F2 — docs/40 says P3 is “demonstrated by biology,” contradicting the registered zero-direct-measurement status of P3

**Severity:** moderate  
**Lens:** contradiction (known open item mis-registered)  
**Claim status:** P3 is `[ASSUMED]/[OPEN measurement]`; docs/40’s phrase reads as settled evidence.

**Sides.**
- `docs/40_asgard_archaea_scad_evolution.md:50`: “... composing pre-existing allocators into a larger body whose environment changes on k× slower timescales — satisfying P3, which algebra alone cannot verify but biology now demonstrates.”
- `docs/20_scad_theory.md:107`: P3 row says self-similar timescale is “**The load-bearing empirical premise** — measurable, not settled by algebra.”
- `docs/42_notation_and_status.md:94` and `formal/UNIT_HIERARCHY_PROOFS.md:79`: P3 remains untested / should not be called proven.

**Minimal fix.** Reword docs/40 to “provides a historical mechanism consistent with P3” or tag the sentence `[HISTORICAL INFERENCE]`; explicitly state that no direct adjacent-level τ_env/τ_loop measurements are being claimed. No theorem status changes needed if phrased as consistency, not demonstration.

---

## F3 — U3.1’s displayed Claim omits its load-bearing P3 premise

**Severity:** moderate  
**Lens:** missing step (premise hidden from claim statement)  
**Claim status:** `[PROVEN given premises]`; the proof text includes both premises, but the Claim line lists only α₀>1.

**Sides.**
- `docs/07_scaling_and_nn_failure.md:61`: “**Claim.** If the base loop runs (α₀ > 1), then α_n = α₀ for **all** n.” This omits self-similar environment scaling.
- Same section, `docs/07...md:57` and lines 63–64: the proof explicitly takes premise 2 (`τ_env,n = k τ_env,n−1`) as a fact; line 57 says this is the empirical content. Thus the Claim as displayed is not equivalent to the theorem proved.

**Minimal fix.** Restate the claim as: “If α₀>1 and P3 holds (each level’s environment timescale scales by k), then α_n=α₀ for all n.” The existing honesty note can stay; the premise belongs in the Claim itself, not only in the proof prose.

---

## F4 — Theorem I at hierarchy depth uses U3.1 as an unconditional ingredient, hiding P3 from its premise list

**Severity:** moderate  
**Lens:** missing step (premise list hides assumption)  
**Claim status:** should be `[PROVEN given premises including P3 or ∀n α_n>1]`; currently statement lists only d≥1,k≥2,α₀>1 and concavity/T4.1.

**Sides.**
- `docs/07_scaling_and_nn_failure.md:116`: Theorem I statement for hierarchy depth n says if α₀>1 then Φ_n has a unique stable fixed point; no P3/self-similar-timescale premise appears in the statement.
- `docs/07...md:119`: ingredient list uses “**U3.1 (proven):** α_n = α₀ > 1 for all n,” without saying U3.1 is conditional on P3. If P3 fails, α_n can drop below 1 at depth and Theorem I’s loop-runs premise at level n may fail.
- `formal/theorems_I_III_proofs.md:25`: the formal single-level theorem assumes only `(A3) Loop runs. α₀>1 (U3.1)`; it does not itself require P3. The hierarchy extension in docs/07 is what needs P3, but that need is not listed in the statement.

**Minimal fix.** Add to the hierarchy-depth version of Theorem I an explicit premise: either `P3` or `(∀ n ≤ depth, α_n > 1)`. In the ingredient list write “U3.1 **given P3**” rather than “proven.” Annotate docs/20’s theorem-stack row similarly if it presents Φ_n at depth.

---

## F5 — Approach E closed forms omit the M≤1 special case and use a floor/max convention inconsistent with the stated formula

**Severity:** moderate  
**Lens:** contradiction / missing step  
**Claim status:** model-level `[VERIFIED in simulation]` bound; the prose formulas are intended as exact but do not match the script’s actual definitions.

**Sides.**
- `docs/45_bookkeeping.md:75`: states `κ(M,c)=((1−c)+cM)/(1−c)` with no M≤1 exception. At M=1,c=0.8 this formula gives 5, above κ_crit≈4.42; but the script’s k_mult special-cases one loop to condition number 1 (`formal/scad_multiplexing.py:41-45`). One competing-free loop should not fail because of self-overlap notation.
- `docs/20_scad_theory.md:110` and `docs/45...md:75`: state `M_max = floor((κ_crit−1)(1−c)/c)`. At α₀=5,c=0.8 the argument is ≈0.855, so literal floor is 0; but script output/table says M_max=1 (`formal/scad_multiplexing.py:68-72` uses `max(1,int(val))`; re-run prints `alpha_0=5.0 ... c=0.8: 1`).
- The script’s own docstring (`formal/scad_multiplexing.py:16`) says “values < 1 => only M=1,” so the implementation encodes a convention not present in the prose formula.
- Strict-inequality issue: `k_mult(M,c)<κ_crit` is strict, but plain floor/int admits equality when the argument is an integer. The checked parameter grid avoids exact integers; the mathematical statement should handle them (e.g., largest M with `<`, equivalently `ceil(val)-1`).

**Minimal fix.** Define κ(M,c) piecewise: κ(1,c)=1, and for M≥2 use the formula. Define M_max as the largest integer M≥1 with k_mult(M,c)<κ_crit; for c>0 this is `max(1, ceil((κcrit−1)(1−c)/c)-1)` (with inf at c=0). Update docs/20 P6 and docs/45 item E accordingly; Approach F’s local mmax should use the same definition.

---

## F6 — `c_c(M)` in the sheaf-gluing draft is referenced but never defined; explicit inversion of Approach E supplies it

**Severity:** moderate  
**Lens:** missing step / potential proof  
**Claim status:** currently a draft prediction `[OPEN]`; can be upgraded to an explicit model-level lemma (not yet proven/verified).

**Sides.**
- `docs/draft_sheaf_gluing_and_n6_DRAFT.md:23`: “gluing failure should track Approach E's critical curve c_c(M) — a measurable overlap threshold...”; this gives the name but no formula.
- `formal/scad_multiplexing.py` defines only `k_mult(M,c)` (lines 41–45) and `M_max(alpha_0, eps_floor, c)` (lines 68–72); there is no `c_c` function or curve. Thus the sheaf draft’s prediction is not yet operationalized.
- `README.md:67` lists c_c(M) as a gluing-failure curve predicted by the sheaf note and marked untested, but no formula for it is supplied anywhere; this confirms c_c is currently a named placeholder rather than an operationalized Approach E curve.

**Potential proof / minimal fix.** For K=κ_crit>1 and M≥2, with k_mult special-cased for M≤1,
```math
k_mult(M,c) < K  ⇔  c < (K-1)/(M+K-1).
```
Define `c_c(M)=(K−1)/(M+K−1)`; M=1 is always admissible. Then N6’s tag-overlap interference bound can be read as a sufficient W2-safe condition: if path overlap is below c_c(M), the composite evaluation stays inside κ_crit, so Theorem I/III give a stable fixed point with nonempty open basin; above it failure may occur depending on goal conflict. Example at K≈4.42: c_c(7)≈0.328 (so M=7 allowed at c=0.3), c_c(8)≈0.300 (so M=8 fails just past equality), matching Approach F’s re-run output (M=7 residual 0.0778 OK; M=8 residual 0.1005 W2). Minimal fix: add `c_c(M)` to the Approach E script/figure and cite it in the sheaf draft as the explicit curve, with its premise list (K>1, M≥2, worst-case conflicting goals).

---

## F7 — Basin robustness vs W2 can be turned from prose into a quantified lemma; current corpus only has simulation/prose

**Severity:** moderate  
**Lens:** potential proof  
**Claim status:** minority-basin bound and continuity are `[PROVEN given premises]` (continuity by dominated convergence); the conclusion on Approach F’s sampled paths is `[VERIFIED in simulation]`. Monotonicity is explicitly **not claimed**: per-coordinate domination fails for d≥4, so it remains an open item unless an aggregate proof appears.

**Sides.**
- `docs/draft_scad_simplification_and_scale_extensions.md:117`: “W2 is not a cliff where basins vanish — it's where they stop being robust: typical starting states no longer converge within budget, while measure-theoretically the basin shrinks continuously...” This is prose about Approach F’s Monte Carlo results.
- `formal/scad_basin_at_scale.py` re-run output gives monotone fractions and W2-boundary collapse (e.g., depth n=3→4: 40.1%→25.2%; multiplexing c=0.3 M=7→8: 49.7%→30.4%), but no lemma statement with quantifiers is stored in the corpus.
- Research output added this pass: `formal/scad_w2_basin_lemma.py` (deterministic; writes no artifacts). Re-run via `python3 formal/scad_w2_basin_lemma.py` prints **68/68 checks passed**, including exact Gaussian constant `erf(1/sqrt2)^2≈0.466<0.5`, analytic upper bound `(2/sqrt(pi) atan(1/sqrt2))^2≈0.482<0.5`, coordinatewise necessary-condition bounds valid across the depth and multiplexing grids within MC resolution, and reproduction of documented Approach F percentages (40.1/25.2; 49.7/30.4/15.7).

**Potential proof sketch.** In Approach F’s diagonal model, let r(κ)=ρ*(κ)^{α₀}. The endpoint directions μ_min=1 and μ_max=κ have contraction factor exactly ρ* per step, hence a_endpoint=r after α₀ steps. If W2 binds (r≥ε_floor), success `||e_final||<ε` implies both independent standard-normal endpoint coordinates satisfy |X|<ε/r≤1. Therefore
```math
b(κ) ≤ (2Φ(ε_floor/r)-1)^2 < 1/2,
```
since `2Φ(1)-1≈0.682`, whose square is <0.5. This formalizes “typical starts fail within budget” once W2 binds, for d≥2 with both endpoints present. Continuity of b(κ) follows from continuity of η*(κ), the geomspace eigenvalue list, and dominated convergence of bounded indicators; monotonicity would require a separate proof that each per-direction contraction factor is nondecreasing in κ (Approach F’s checks verify it on the sampled depth/multiplexing grids but do not prove it generally). **Status after research pass.** The quantified minority-basin bound is implemented and checked in `formal/scad_w2_basin_lemma.py` (68/68 deterministic checks; no artifacts written), now wired into `scripts/verify.sh`. Continuity has been written out as a dominated-convergence argument in the script docstring. Monotonicity was deliberately not claimed: coordinatewise domination fails for d≥4, and although fine common-random-number scans show no increases on tested paths, that is evidence rather than proof.

---

## F8 — Injection-side feasibility criterion in the negentropy draft is per-coordinate but used as an iff for norm-basin persistence; dimension correction missing

**Severity:** moderate  
**Lens:** contradiction / missing step  
**Claim status:** model-level `[VERIFIED in simulation]` facts plus an asserted sustainability criterion; the criterion as stated is too strong for the d-dimensional norm basin used by Approach F/G.

**Sides.**
- `docs/draft_negative_entropy_and_self_models_DRAFT.md:15`: injection-side feasibility is `s² < ε_floor²·(1−ρ*²)`, a per-coordinate/worst-direction condition. Lines 29–31 state “A level's self-model persists iff both hold...” including this condition.
- Re-run of `formal/scad_negentropy_ledger.py` at κ=3, α₀=5,d=8,s=0.05: W2 passes (`ρ*^α=0.031<0.1`) and injection passes because s*_crit≈0.0866 > 0.05; yet G1 prints basin fraction **8.8%** versus deterministic 99.4%. So the stated iff is false as a sufficient condition for norm-basin persistence in d=8.
- The draft’s own dimensional note (`docs/draft...md:18`) says per-coordinate margins are optimistic by ~√d relative to the norm test, but does not revise the sustainability criterion.
- `README.md:36` repeats the same injection-side condition in a front-page persistence statement (W2 plus `s² < ε_floor²(1−ρ*²)`) with no dimension caveat, showing the overclaim also appears outside the draft.

**Minimal fix.** State injection-side feasibility as a necessary per-coordinate condition and add a dimension-corrected sufficient/norm criterion. Simple options: require `s² < ε_floor²(1−ρ*²)/d` (then mean squared final error is below floor), or use Gaussian chi-square quantile condition `sqrt(v∞ · χ²_{d,p}) < ε_floor`. Then restate the sustainability criterion as W2 plus the dimension-corrected norm-variance feasibility, not the per-coordinate iff. Update the synthetic-persistence prediction accordingly.

---

## F9 — Approach G is used in scripts/README but not named in docs/45 bookkeeping

**Severity:** minor  
**Lens:** status-label drift  
**Claim status:** naming/bookkeeping only; no claim content contradiction.

**Sides.**
- `formal/scad_negentropy_ledger.py:2`: header says “Approach G - measure-theoretic basin and the negative-entropy ledger.”
- `README.md:66` references “basin robustness measurements (Approaches F/G/shock test).”
- `docs/45_bookkeeping.md:80` describes the same script/item 11 as “Measure-theoretic basin + negative-entropy ledger,” but does not label it Approach G. The sheaf draft (`docs/draft_sheaf_gluing_and_n6_DRAFT.md:16`) references “Approaches F/G.”

**Minimal fix.** Append a bookkeeping note naming item 11 as Approach G (append-only) so the approach labels used in scripts/README are registered in the status hub. No claim-status change needed.

---

## Top 5 highest-leverage items

1. **F1 — N4 unconditional proven tag.** If wrong, it makes the corpus’s headline scaling theorem look empirically settled when P3 is still an open measurement; fixing it protects the whole conditional-proof discipline and claims.yaml ledger.
2. **F4 — Theorem I at depth hides P3 in its premise list.** This is a formal proof-gap presentation issue: if uncorrected, readers may treat hierarchy-depth self-model existence as requiring only α₀>1/concavity, when it actually needs ∀n α_n>1 or P3.
3. **F5 — Approach E M_max/k_mult closed-form conventions.** The new P6 quantification is a central Dec 30 addition; inconsistent floor/special-case statements undermine the precision of multiplexing bounds and any downstream c_c/Study 6 target.
4. **F6 — Define c_c(M) explicitly as inversion of Approach E.** This turns an unnamed curve in the sheaf draft into a concrete, testable threshold for partial-overlap gluing/N6 and connects Approach E to N6/Sheaf language.
5. **F7 — Quantified W2-basin lemma (partially resolved this pass).** The endpoint-coordinate minority bound is now proven and checked in `formal/scad_w2_basin_lemma.py`; completing the continuity argument and, if desired, a monotonicity lemma would turn the corpus’s key prose claim (“basins shrink continuously while typical starts fail”) into a formal theorem tied to Theorem III/W2.