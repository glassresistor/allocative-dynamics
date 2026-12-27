# AUDIT LEDGER — Claim-by-Claim Evidence Status
**Date:** 2026-12-20 · **Method:** first-principles re-verification (independent recalculation, script re-runs, Lean compilation, literature checks)
**Evidence codes:** `CALC` = independently recalculated/symbolically verified · `SIM` = simulation reproduced · `PRIOR` = external citation verified against literature · `LEAN-PROVEN` = compiles with complete kernel-checked proof · `LEAN-ADMITTED` = statement typechecks but proof is `admit`/sorry · `WRITTEN` = human-readable proof exists, not machine-checked · `UNSUPPORTED` = claim found nowhere

---

## 1. Lean compilation ground truth (re-measured 2026-12-21 after the FINAL repair pass; toolchain v4.15.0)

| File | Errors | Tactic admits | Status |
|:--|:--:|:--:|:--|
| `AllocativeDynamics.lean` | 0 | 0 | imports only |
| `fitness_formal.lean` | 0 | **0** | fully compiles; Theorems A–E stated and proven in restructured form (crossover witness via rpow algebra; N_crit monotonicity via explicit derivative computation). One axiom by design: `spectral_gap_bound_by_entropy` over the opaque `eigenvalue_1` placeholder. |
| `metabolic_plasticity.lean` | 0 | **0** | fully compiles; M1–M8/P1–P4 + crossover theorems kernel-checked (λ* = ΔU/(γL) constructed explicitly in `metabolic_crossover_exists`). Header documents statement-level hypothesis fixes made during repair. |
| `unit_hierarchy.lean` | 0 | **0** | fully compiles; ZERO tactic admits — the last DEFECT-marked admit (T4.1 STABILITY) is now kernel-checked in restated `unique_stable_fixed_point`: negative definiteness alone bounds eigenvalues in sign only, never magnitude, so the statement carries an explicit spectral cap (`hbound`, supplying μ_max via ∑ᵢ(Hv)ᵢ·vᵢ ≥ −μ_max∑ᵢ vᵢ²) plus η·μ_max < 2−ξ (`hspec`) — exactly UNIT_HIERARCHY_PROOFS.md T4.1's binding constraint; `is_stable`/eigenvalue predicate repaired at definition level (true Jacobian I + ηH − ξI replacing the earlier ηH − ξI, and sound real-eigenvalue quantification replacing the old all-ℂ/μ.re-only test that made stability false for any map with a real eigenvalue). Since earlier passes: T2.1 restated + proven unconditionally (γ_samp > v/L); fixed-point part kernel-checked as `unique_fixed_point_of_concavity`; T4.3 restated via `RepresentsHierarchy` and proven by dimension counting, threshold formula in `d_self_hierarchy_sum`. U-results and T1.x/T2.2/T2.3/T3.1/T3.3/T4.4/T5.x are kernel-checked; three theorems gained explicit positivity hypotheses during repair (`tau_loop_large_L`, `alpha_unit_large_L`, `max_depth_bound`) — otherwise statements unchanged. |

Intentional non-tactic placeholders that remain: restatement axioms for A–E in
`unit_hierarchy.lean` (`lemma_crossover_shifted`, `lemma_Ncrit_antitone_in_v`,
`lemma_phase_diagram_complete`, `lemma_quantum_hitting_time`, `lemma_rate_hierarchy`) and the
schematic `self_model_existence` / `consciousness_as_basin`. Do not cite these as kernel-checked.

**Repair pass log (2026-12-20 → 2026-12-21):** lakefile gained a `[[lean_lib]]` stanza (`lake build`
is now green end-to-end); metabolic_plasticity repaired from 27 errors to zero admits; fitness_formal
restructured and fully proven (was 14 admits); unit_hierarchy discharged 10 of 12 original
admits (T2.1 by restatement; T4.1 split into a kernel-checked fixed-point part + an open stability conjunct).

**Final pass log (2026-12-21):** the last admit — T4.1 STABILITY — is discharged; unit_hierarchy now has
ZERO tactic admits (`lake build` green). Statement-level repairs, each marked in-file:
(i) `hbound`/`hspec` hypotheses supply the spectral bound η < (2−ξ)/μ_max that negative definiteness alone
cannot (counterexample: H = −diag(10⁻³, 10⁶) is negative definite yet unstable for every η > 0);
(ii) "stable for η ∈ (0, 2λ)" replaced by the conditional — it was never sufficient;
(iii) definition-level repair of `is_stable` + eigenvalue predicate: true Jacobian I + ηH − λI
(matching `self_map` and the docs' J_Φ derivation), and real-eigenvalue quantification (the old
all-ℂ/μ.re-only test made stability FALSE for any map with a real eigenvalue, so T4.1 was unprovable
as stated — which is why it had survived earlier passes as an admit).
What remains open is modeling-level only: showing E IS strictly concave for general environments
(UNIT_HIERARCHY_PROOFS.md "remaining step") — outside Lean's scope.

**Consequence:** Theorems A–E, the U-results, the M/P-layer claims and T5.x are now machine-checked in
Lean (per-file notes above); I/III remain paper-proof + sympy-verified (8/8 `theorems_I_III_verify.py`).
The previous blanket statement "no doc claim of the form 'proven in Lean 4' is true" no longer holds.

## 2. Theorem-by-theorem evidence status

> **NOTE (2026-12-21):** the Lean column below reflects the pre-repair state (2026-12-20). Since then:
> fitness_formal has zero tactic admits and carries proven restructured statements for A–E; unit_hierarchy's
> admit count dropped 12 → 3. Rows are kept as historical record; see §1 for current ground truth.

### Theorems A–E (comparative mechanism fitness)
| Thm | Claim | Independent recalculation | Lean |
|:--|:--|:--|:--|
| A | L* = [σ_T(2D)^{3/2}τ²/v]^{1/4} > 2D/v ⟺ σ_T > 4√2·D^{5/2}/(v³τ²) | **CALC — verified exactly** (sympy simplification to 0) | statement in fitness_formal; proof admitted |
| B | T_hit = O(√N/t) coherent / Ω(N²/4t) classical; γ_c = v_g√N/L | **CALC — formula verified; NUMBERS WERE WRONG**: with N=100, L=10µm, v_g=1e5 m/s: γ_c = **1e11 s⁻¹** (docs said 1e10), T_coh > **10 ps** (docs said 100 ps). `symbolic_verification.py` §4 computes the correct values itself. | statement admitted; "Θ-bounded" claim is a *written* argument, not a proof |
| C | f̄(α)=1−cσ²/(1+α²) ↑; T_adapt=1/α ↓; v_F = cσ²√2/(1+α²) ↓ | **CALC — verified**; doc-07 table reproduces exactly with cσ²=1 (0.038/1.360, 0.5/0.707, 0.990/0.014, 1/~0) | statements in fitness_formal; some admitted |
| D | N_crit(α)=2(1+α)/(s₀Δq_max·α), dN/dα<0, floor 2/(s₀Δq_max) | **CALC — verified** (derivative + both limits) | statement admitted (`lemma_Ncrit_antitone_in_v` is an axiom in unit_hierarchy) |
| E | two continuous boundaries, one triple point, three open regions | **SIM/CALC — 40k-point grid partition verified** by `theorem_E_phase_diagram.py`; boundary ordering L_C < L_A ≤ L_B confirmed numerically (44.7µm < 1mm ≤ 1km) | statements in fitness_formal; `lemma_phase_diagram_complete` is an axiom |

### Unit-hierarchy results U1–U7
All 15 rows of `unit_hierarchy_verification.py` **re-ran clean this audit** (SIM/CALC). Notes:
- **U3.1 scale invariance α_n=α₀**: algebra verified, BUT it is a theorem *under the premise* τ_env,n = τ_env,0·k^n (each level's environment timescale scales by k). The Lean theorem `scale_invariance_is_theorem` takes this as hypothesis. Docs 05/06 carry the honest caveat; **doc 03 did not** (fixed).
- **U4.2 "d_min < 1"**: dimensionally odd — d_min = d_self/k^n is a *ratio* of dimensions, not a dimension. Verified as computed ((k^n−1)/((k−1)k^n) → 1/(k−1) ≤ 1/2 < 1). Wording should say "the self-representation fraction is always < 1".
- **U6 discriminator — TWO PROTOCOLS EXISTED** (now reconciled): the script §7 protocol gives the documented **6×** (sampling predicts ~6.07× classical at T₂ vs computation's 1×, ratio 6.1×); `UNIT_HIERARCHY_PROOFS.md` Theorem IV describes a *different* e⁻⁹ regime. Both are internally consistent; docs must state which protocol the 6× refers to (fixed: ratio of model predictions at T₂).

### Theorems I, III, Tension
- **I & III: WRITTEN + CALC/SIM verified** — `theorems_I_III_verify.py` re-ran **8/8 PASS** this audit. Rigorous under stated assumptions (A1)–(A3); basin *full measure* explicitly not claimed; multivariate Tension is numerics-only (d=2,3,5), full nonlinear proof open.
- **Assumption gap (G2):** strong concavity of E is *assumed*, not derived; `UNIT_HIERARCHY_PROOFS.md` itself flags "remaining step: show E IS strictly concave for general environments."
- **α* ≈ 3.5 prediction (E6): UNSUPPORTED** — appears once in MATHEMATICAL_SUMMARY with no derivation anywhere; the actual Tension Theorem is about η*, not α. Removed/flagged by this audit.

### Metabolic layer M1–M8, plasticity P1–P4
`metabolic_tradeoffs.py` re-ran clean: all 12 rows PROVEN as *algebraic/numeric claims* (CALC/SIM). **But the corresponding Lean file (`metabolic_plasticity.lean`) does not compile** — so "proven in Lean" for λ* is false until that file is repaired. `theorem metabolic_crossover_exists` exists as a statement; proof incomplete.

## 3. Prior-work citations (web-verified this audit)
| Citation | Used for | Verified? |
|:--|:--|:--|
| Mavromatos, Mershin & Nanopoulos, *Eur. Phys. J. Plus* **140**, 1116 (2025) — microtubules as high-Q QED cavities, decoherence O(10⁻⁶ s), MAP-facilitated logic | C5 closest prior work | **PRIOR ✓** (Springer/EPJ Plus/arXiv 2505.20364; decoherence times match)
| Tegmark, *Phys. Rev. E* **61**, 4194 (2000) — brain decoherence refutes Orch OR | standard refutation in doc 11 | **PRIOR ✓** (APS; quote matches abstract)
| Lang & Bastian, *J. Neurophysiol.* — "Cerebellar Damage Impairs Automaticity of a Recently Practiced Movement" | C9 cerebellum-as-gap-closer | **PRIOR ✓** (online Dec 2001, print Feb 2002; doc says "2001" = online-first, acceptable)
| "Unity Theorem" (PhilArchive MATTUO-9, Jul 2026) — unity of consciousness as unique fixed point of self-referential system | C8 philosophical neighbor | **PRIOR ✓** (exists; positioning in doc 11 is accurate)
| Synaptic eligibility-trace literature (2018 review / 2023 bioRxiv / 2025 TiCS) | C4 established-at-synapse | plausible, not individually re-verified this pass (lower stakes)

## 4. Simulation reproduction log (all re-run 2026-12-20)
| Script | Backs doc | Result |
|:--|:--|:--|
| `theorems_I_III_verify.py` | I, III, Tension | **8/8 PASS** |
| `symbolic_verification.py` | A–E algebra | all ✓; note it *also* lists A–E under "RESULTS REQUIRING FURTHER WORK" (stale internal section — the algebra is now verified; see §1 of that file's own summary) |
| `unit_hierarchy_verification.py` | U1–U7 | 15/15 ✓ + 6× discriminator reproduces (6.07 vs 1.00 → 6.1×) |
| `metabolic_tradeoffs.py` | M1–M8, P1–P4 | all ✓ |
| `s1_s4_hierarchy_sim.py` | doc 17 walls | **5/5 PASS** |
| `variable_k_by_scale.py` | doc 17 n_crit, κ wall | **9/9 PASS** (m=0.95 doesn't kill 5–7 levels; m≤0.725 hits wall by level 5) |
| `visual_catching_model.py` | doc 18 | **6/6 PASS** (crossover ~3.1y in observed 2–7y window) |
| `walking_model.py` | doc 19 | **5/5 PASS** (corrected prediction ~13 mo brackets observed 12–13 mo; naive was 5.5× too late) |
| `scad_plus_info.py` | doc 21 | **4/4 PASS** |
| `scad_applied_three.py` | doc 22 | **5/5 PASS** (whale precocial direction right, magnitude wrong → new parameter needed — honestly reported) |
| `digital_maps.py` | docs 08–12 mechanism | retention 100% vs 30% reproduced ✓ |

## 5. Numerical claims re-checked from first principles
- Diffusion wall: √(2·10⁻⁹·1) = 4.47e-5 m = **44.7 µm** ✓ (arithmetic correct; "matches single-celled organisms" is soft — typical bacteria are 1–5 µm; 44.7 µm is upper-end/protist scale)
- Size advantage ~10⁴: L_max^B/L_max^C = 10³ m / 44.7 µm ≈ 2.2e4 — same order ✓
- Fisher-speed table (doc 07): reproduces exactly with cσ²=1 ✓
- Theorem B physical numbers: **were wrong by 10×** (see §2) — corrected in docs by this audit

## 6. Open items (status after repair pass, 2026-12-21)
1. ~~`metabolic_plasticity.lean`: 27 compile errors~~ **DONE** — compiles with zero admits; λ* constructed explicitly.
2. ~~fitness_formal quick wins + rest~~ **DONE for fitness_formal** (zero tactic admits; A–E proven in restructured form). `unit_hierarchy.lean`: 12 of 12 original admits discharged across four repair passes — ZERO tactic admits remain:
   - ~~T2.1 `sampling_vs_computation_regime`~~ **RESOLVED by restatement (2026-12-21)** — original claim was FALSE for d_model ≥ 2; theorem now states and proves the unconditional content γ_crit_sampling > v/L_cell, with a historical note preserving why "always more lenient" fails (needs √d ≤ 1) and pointing to CORRECTED THEOREM (`sample_time_independent_of_L`) for the local-t_sample regime.
   - ~~T4.1 `unique_stable_fixed_point`~~ **RESOLVED — restated + kernel-checked (2026-12-21 final pass)**. Hypothesis defect fixed earlier (`hconcave` now in sum form ∑ᵢ(Hv)ᵢ·vᵢ < 0; was a pointwise-product mis-elaboration); UNIQUE FIXED POINT conjunct kernel-checked as `unique_fixed_point_of_concavity` (z* = 0). STABILITY: the old statement was unprovable AND false-as-stated — `is_stable` quantified over all μ : ℂ but tested only μ.re (false for any map with a real eigenvalue) and used ηH − ξI instead of the true Jacobian I + ηH − ξI (symbols per docs/42 §6; formerly written with λ). Both repaired at definition level; T4.1 restated with explicit spectral hypotheses (`hbound` supplies μ_max, `hspec` imposes η·μ_max < 2−ξ = UNIT_HIERARCHY_PROOFS.md's binding constraint) and proven elementarily (no spectral theory needed: any real eigenvector of J_Φ is an eigenvector of H with eigenvalue s = (c+ξ−1)/η, so concavity gives c < 1−ξ and the cap gives c > −1). Non-vacuous: H = diag(−1,−2), curvature bound mu_bnd = μ_max = 2, η = 0.4, ξ = 0.9 satisfies all hypotheses. Concavity of E for general environments remains open at the modeling level (docs' "remaining step"), not in Lean.
   - ~~T4.3 `consciousness_emergence`~~ **RESOLVED by restatement + proof (2026-12-21)** — original RHS `True` made the statement false as written. Now: `RepresentsHierarchy U k n ↔ d_model ≥ d_self(n)`, where RepresentsHierarchy = existence of an injective encoding of each threshold-many representation slot into a distinct model dimension — exactly the docs' own "dimension-counting argument" reading (cf. Theorem 4.2's phrasing). Both directions kernel-checked (pigeonhole via `Fintype.card_le_of_injective`; explicit injection via `Fin.castLE`). Arithmetic core proven separately: threshold = geometric series (`d_self_hierarchy_sum`) and strictly increasing in depth (`d_self_hierarchy_lt_succ`). DESIGN NOTE for review: the bridge from "consciousness exists" to RepresentsHierarchy is an operationalization documented in-file, not a derivation — flag if different predicate semantics are preferred.
3. ~~lakefile `[[lean_lib]]`~~ **DONE** — stanza added; `lake build` green end-to-end against mathlib v4.15.0.
4. α*≈3.5: derive from J(α)=f̄·R or delete (done earlier: flagged/removed).

## 7. Cosmetic / structural notes
- **Duplicate doc numbering:** two files numbered `05_` (`05_pitch_astera.md`, `05_pitch_general.md`). Left as-is to avoid breaking inbound links; renumber in a future pass if desired.
- ~~**lakefile.toml** declares `defaultTargets = ["AllocativeDynamics"]` but has no `[[lean_lib]]` stanza~~ **FIXED (2026-12-21)** — `[[lean_lib]] name = "AllocativeDynamics"` with `srcDir = "src"`, `globs = ["AllocativeDynamics.+"]`; `lake build` is green end-to-end.
- **Stale `.lean4` references** (files were renamed to `.lean`) fixed across MATHEMATICAL_SUMMARY, PROOF_DIRECTIONS, PROOF_EXPLAINER, UNIT_HIERARCHY_PROOFS, and two Lean headers by this audit.
