# Timescale Coupling v0 — Pre-Registration (DRAFT)

**Date:** 2026-12-30 · **Status:** draft, frozen before any new analysis · **Successor to:** SCAD corpus (`../docs/20_scad_theory.md`), treated as the **v1 null model**, not archived.

## 1. What is explicitly unchanged from SCAD v1

- The object 𝒰 = Eval ∘ Sample ∘ Integrate on a microtubule lattice, with p_B/p_A/p_C as transport *type tags* only (no optimization coordinates; the deprecated argmax-F(p) formulation stays dead).
- W1/W2 walls, multiplexing pricing by conditioning, basin/minority-basin results.
- The falsification ledger and status discipline: every number flagged LIT / ASSUMED / SIM, every verdict pre-registered before execution (Study 7 iteration-log rule: instrument defects are logged, not hidden).

## 2. What changes exactly one thing

**P3 (self-similar timescales) is demoted from postulate to hypothesis-to-be-derived.**

Timescale Coupling's core claim: α = τ_env/τ_loop is not a free regime parameter invariant across levels by fiat; it is constrained by how fast signals move relative to how fast resources/environments renew. SCAD's α_n = α₀ under P3 becomes the special case where transport and environmental renewal co-scale because both are limited by the same body-size / energy budget.

## 3. Success criterion (frozen)

Timescale Coupling counts as a better theory **iff** it predicts m_i/α behavior across ≥2 independent scales, within SCAD's existing tolerance spec (docs/17: adjacent-level log-ratio resolution ±0.28 for W1 failure probability <5% at α₀=5 under M1), **and adds no unmeasured constants**. No new symbol may enter the theory unless it is tied to a measurable quantity: v, D, t_s, P (metabolic power), resource turnover rate, or environment autocorrelation time. Category-theoretic / sheaf language organizes but earns nothing on its own (GLN Phase B lesson).

## 4. Falsification commitments made in advance

1. **Discrimination test (Phase 1).** If the assembled timescale table cannot distinguish M1 (independent per-level jitter) from M2 (coupled/coarse-grained tracking), that falsifies the strongest form of Timescale Coupling and redirects effort to τ_env measurement. *Recorded honestly: this is where we currently stand — see `docs/phase1_discriminator_check.md`.*
2. **Co-scaling test (Phase 3).** If transport speed v(L) and environmental renewal do not co-scale across taxa X/Y/Z, α will show systematic level-dependent drift beyond Study-2 tolerance; if they do, m_i ≈ 1 emerges without tuning. A clean negative result is valuable: it would mean P3's failure mode dominates and the successor theory must explain *when nesting fails*, not defend invariance.
3. **No-fit rule.** Candidate couplings are written as inequalities with measurable parameters only and checked against Phase-1 data **before** any free fitting.

## 5. What would kill Timescale Coupling (stated so we can recognize it)

- τ_env measurements at matched hierarchy levels showing s_i/r_i systematically off 1 in a way transport/renewal co-scaling cannot absorb within its inequality bounds.
- A derivation that requires any constant not on the measurable list above to hit m_i ≈ 1 within tolerance.
- Particle-brain-style nesting with a real size gradient still failing to produce r_i growth (i.e., L/v coupling itself broken), which would sever Timescale Coupling from SCAD's own mechanism story rather than fixing it.