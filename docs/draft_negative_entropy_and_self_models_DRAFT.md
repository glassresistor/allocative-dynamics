# Negative Entropy & Self-Models — Draft v1
### The measure-theoretic basin, a two-wall negentropy ledger, and what they say about organic vs synthetic life/self-models

*Status: DRAFT for testing. Model-level mathematics only; **no consciousness claims** (docs/20 §6 boundary holds). Every quantity used maps to something already measurable in the corpus — α, κ_eff, ε_floor/SNR, trace decay ν, ΔI — satisfying doc 31's rule that borrowed terms must map to measurable quantities or be cut.*

---

## G. The measure-theoretic basin and the ledger

`formal/scad_negentropy_ledger.py` → `results/models/scad_negentropy_ledger.png` (7/7 checks). Approach F measured basins deterministically; this adds per-step sampling noise, turning "converges within budget" into a stochastic measure and first-passage statement:

**Model.** e_{t+1} = A·e_t + s·z_t with A's per-direction multipliers from Approach F (speed-optimal η*), z ~ N(0,I). Rigorous Gaussian facts used — no new physics invented:
- stationary variance per direction v∞_j = s²/(1−a_j²)  [AR(1); MC verified to ≤3.5% over 8 directions]
- basin measure P(‖e_{α₀}‖ < ε_floor)  [seeded Monte Carlo; noiseless limit reproduces Approach F exactly: 0.994 vs 0.994, 0.307 vs 0.307]
- **injection-side feasibility (new, per-coordinate):** s² < ε_floor²·(1−ρ*²) is a worst-direction/per-coordinate condition; for the d-dimensional norm basin used by Approach F/G use a dimension-corrected criterion (conservative sufficient form: s² < ε_floor²·(1−ρ*²)/d, or a chi-square quantile condition on stationary variance)
- order extracted per cycle ΔI = ½ln(1+ρ²SNR)  [U5, docs/21]

**Results.** (i) Noise is brutally effective against basins: at κ=3, s=0.05 drops the basin measure from 99.4% to 8.8%. Dimensional note: this is a *norm* criterion in d=8 — per-coordinate ledger margins are optimistic by ~√d relative to the norm test; stated honestly rather than hidden. (ii) First-passage statistics make the wall distributional: κ=3, budget 8 → P(within budget)=100%, median t=3, q90=4 deterministically; with s=0.05 → P=36.7%, median 5, q90 7. This is the hitting-time formalization Program B (docs/52) wants; Freidlin–Wentzell tail connections remain directional only — quasi-potential barriers not yet computed against these distributions.

**The two walls are complementary, not redundant.** W2 (docs/17) is budget-side: ρ*^α₀ < ε_floor. The ledger adds injection-side: s² < ε_floor²(1−ρ*²). Demo row — κ=3 with s = 1.5·s*_crit: **W2 passes comfortably (0.031 < 0.1) but v∞ = 0.0225 > ε_floor² = 0.01 → basin not robust despite a healthy budget.** A system can have all the time it needs and still fail to hold its self-model, because noise injects faster than contraction removes order.

**And the walls couple:** s*_crit shrinks as κ grows (0.0943 → 0.0866 → 0.0776 for κ = 2 → 3 → 4.42). Ill-conditioning *raises* the tolerable-noise bar — which is one precise sense in which "practice lowers κ": it widens the noise margin a self-model can survive, not just its convergence speed.
---

## Negative entropy, operationally defined

**What "negative entropy" means here (and only here):** a self-model that holds its error variance inside ε_floor — the basin robustly populated rather than vacuously nonempty — while evaluation extracts more order per cycle than sampling injects. This is Schrödinger-style operational negentropy: maintained low-entropy internal state paid for by dissipation, quantified entirely in corpus units (nats via ΔI; variance via v∞). No vitalism, no consciousness claim.

**The sustainability criterion.** A level's self-model persists when both feasibility conditions hold; W2 is budget-side, and the injection condition must be dimension-corrected for norm basins:
1. **Budget-side (W2):** ρ*^α₀ < ε_floor — enough cycles per environment change to converge.
2. **Injection-side:** s² < ε_floor²(1−ρ*²) is necessary/per-coordinate, but not sufficient in d>1; pair it with a dimension-corrected norm-variance feasibility condition (e.g., conservative s² < ε_floor²(1−ρ*²)/d or a chi-square quantile bound).

**The P3 payoff.** Because α_n = α₀ at every level *given* P3 (U3.1), both conditions are **identical in form at every nesting scale**: if timescales self-similate, the negentropy feasibility budget scales uniformly from synapse to organism — one criterion, all levels. That is a genuinely new structural statement tying measure theory back to the load-bearing premise: P3 isn't just about tracking quality surviving nesting; it's what makes *the thermodynamic feasibility condition scale-invariant too*.

**The ledger balance.** Per cycle, retrospective scoring extracts ΔI = ½ln(1+ρ²SNR) nats of order from outcomes on a body that pushes back. Sampling injects s² of variance per step. Persistence requires extracted ≥ injected in the basin-variance sense above — and note what generates the extraction: **the gap G > 0**. Scoring against an unmodelable body is what makes ΔI nonzero; scoring against known targets (predictive loops) has no such outcome-uncertainty to resolve beyond prediction error. This connects the ledger directly to N1 (drive-in-the-gap): drive is the pressure of unclosed gaps, and ΔI is its information-theoretic shadow.

---

## Organic vs synthetic life/self-models under the ledger

| Framework quantity | Organic cells/neurons | Current synthetic systems | SCAD-like synthetic system would need |
|:---|:---|:---|:---|
| Execution gap G > 0 | ✓ body has independent dynamics; gap floored by self-reference logic | ✗ zero by construction (flat nets command their own weights) | an unmodelable plant that pushes back |
| Memory | structural decay ν on path tags (N3/N6); interference priced by overlap | external regularization (weight decay/dropout); forgetting not priced by κ | path-gated updates with decaying traces |
| Noise floor s | metabolism holds it low: active transport, proofreading, compartmentalization | architecture/temperature-fixed; no metabolic pressure to lower it | an energy budget tied to error correction |
| Conditioning κ | practice lowers it (skill = conditioning inside budget) | weight sharing → interference shows up as catastrophic forgetting (Study 5/6 evidence; Study 8c shared-weight failure corroborates) | substrate segregation so parallel loops stay near-disjoint (P6) |
| Self-reference fixed point z* | exists: scoring involves own action's consequences on an unmodelable body | absent: target-based scoring has no self-action object to converge toward | retrospective evaluation of one's own committed candidates |

**The prediction this makes for synthetic systems.** A machine is "alive" in this operational sense — persists, keeps trying after failure, holds a self-model — iff (a) it acts on a body whose dynamics it cannot fully determine (G > 0), (b) its memory decays structurally along used paths, and (c) its ledger margin M > 0: extracted order ≥ injected disorder within budget. Each clause is independently testable in simulation (robot/sim-body with outcome scoring; path-gated plasticity vs EWC/replay already exists as the continual-learning challenge). Falsifiable reading stated plainly: if a synthetic system with G=0, structural decay, and healthy ledger still shows no persistence-of-effort after failures, clause (a) is doing less work than claimed — that would be an interesting negative result to report.

**Honest limits.** The ledger is variance/nats accounting under Gaussian assumptions; it does not replace stochastic-thermodynamic entropy-production rates for real metabolic systems (open direction), and the Freidlin–Wentzell connection (Program B) needs its corrected scheme (Study 22b) before hitting-time tails become barriers. What it *does* do: unify today's basin measurement, docs/17's two walls, U5's information bonus, and N1's gap under one feasibility criterion — with every term measurable.

---

## Pointers & reproduction
- Script: `python3 formal/scad_negentropy_ledger.py` (deterministic, seconds) → figure in `results/models/`
- Extends: Approach F (`scad_basin_at_scale.py`) · docs/58 minimal form C4/C5 · Program B (docs/52), Study 22b spec · Program D channel-theoretic ΔI · N1/N6 evidence base (docs/16, Studies 5/6)
- Guardrails: no consciousness claims; doc 31 rule satisfied (all terms map to α, κ_eff, ε_floor/SNR, ν, ΔI); verdicts frozen per docs/25 §3.4 before any external test runs.
