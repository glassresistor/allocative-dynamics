# Lane B — Pre-Registered Power Analysis: D1/D2 retest on a noisy substrate
### Written BEFORE any run (HANDOFF §4 Lane B "first action, mandatory"; charter crit. 4 pre-registration)

**Question.** Doc 16 located the goal-level self-model threshold in a *minimal clean* twin (D1 dose-response 0.98→−0.04 across corruption levels; A2 alignment-vs-activity dissociation). The remaining step per doc 16: close D1/D2 **in the noisy large substrate** — not just the clean twin. Falsification condition, copied verbatim from docs/04 §3:

> *"If a goal-level self-model (verified by A2-style correlation of report with intention alignment, not activity) still fails D1/D2, the claim dies."*

And per docs/04's interpretation rule: if A/B/C pass where the current substrate fails, amplification moves from "falsified here" to "threshold located."

---

## 1. Effect sizes used for planning (from the corpus, not invented)

| Anchor | Source | Value |
|---|---|---|
| Physics-dominated effects are huge; everything brain-side is small | docs/03 §6.2 hierarchy | force factor d≈3.5 ≫ latent disruption d≈3.0 ≫ drift 0.2 ≫ learning 0.1 ≫ authority ≈0 |
| Particle-brain A2 (the failed implementation) | docs/03 §6 / R9–R11 row | corr(h,G) = −0.034, 0/5 seeds significant → **effectively d≈0**; a retest must be powered to detect small effects, not replicate the null |
| Clean-twin D1 dose-response spread (doc 16 table) | docs/16 | mid-alignments 0.98 / 0.57 / 0.26 / 0.14 / −0.04 → adjacent-level differences ≈0.3–0.4 in alignment units; with per-episode SD ~0.3, planning d≈**0.5–1.0** for dose-response slope tests |
| Beacon self-vs-reactive gap (doc 16) | docs/16 table A | 0.976 vs 0.227 → large; but under *noisy substrate* conditions we plan conservatively at d=0.5 |

**Planning targets (pre-registered):** primary = detect a self-vs-reactive alignment difference and a monotone D1 dose-response slope at **d = 0.5**, with **d = 0.2 as the "small-effect" stress case** (if biology/substrate noise makes effects this small, we need to know that up front).

## 2. Required seeds — two-sample comparison, α=0.05 two-sided, power 80%

Formula: n per group = 2(z₁₋α/₂ + z_power)² / d² ≈ **15.70 / d²** (z's = 1.960, 0.8416).

| Planned effect d | Seeds/arm (two-sample) | Total arms×seeds (2-arm design: self vs reactive) |
|---|---|---|
| 3.5 (physics-scale anchor) | 2 | 4 |
| 1.0 | 16 | 32 |
| **0.5 (primary plan)** | **63** | **126** |
| 0.3 | 175 | 350 |
| 0.2 (stress case) | 393 | 786 |

One-sample test of D1 slope vs zero: n = 7.85/d² → d=0.5 ⇒ **32 seeds**; d=0.2 ⇒ **197**.

## 3. Convergence rule (docs/03 §6.2 / HANDOFF): CV(N) < 0.1 over final quarter

If per-seed relative spread is r, the SEM of the mean meets CV<0.1 when n > (r/0.1)²: r=0.3 ⇒ ≥9 seeds; r=0.5 ⇒ ≥25; r=1.0 ⇒ ≥100. The power table above already dominates at every planning d, so **CV rule is non-binding** — but the harness enforces it as a *reported* check (per-condition CV of the aggregate over seed blocks), and any condition whose CV fails after the full run is flagged INCONCLUSIVE rather than averaged away.

## 4. Compute gate decision (HANDOFF §2 / Lane B "Gate")

- **Design chosen: scaled noisy lattice twin** (CPU-only, seconds per seed). At d=0.5 primary plan: ~126 episodes ≈ minutes of CPU — **far below a CPU-day-equivalent → no hardware request needed; lane proceeds on CPU.**
- Particle-brain-scale retest (the literal "noisy large substrate") would exceed the gate: 74-task particle runs are GPU/Vulkan-class. Per §2, that path requires filing the hardware request **first**; this power analysis is that filing's supporting document. Status: **not launched on assumption** — awaiting explicit approval if the twin result motivates it.
- Sandbox note (verified at setup time): `torch.cuda.is_available() == False`; particle-brain uses Vulkan/wgpu, so a GPU path would need its own device probe before any commitment.

## 5. Decision rules (frozen before run)

1. **PASS-D1:** monotone dose-response of persistence/alignment under increasing self-model corruption across ≥63 seeds/arm conditions, Spearman ρ < −0.7 against corruption level, CV(block) < 0.1.
2. **PASS-A2/D2:** goal-level report (intention-alignment correlation) disrupted by the away-force while activity is not — adrop < −0.2 and |vdrop| < 0.15 (doc-16 thresholds), replicated across seeds with CI excluding zero.
3. **FAIL:** either test fails at d=0.5 power ⇒ per docs/04 verbatim rule, *the amplification claim dies* — reported as such, no reinterpretation.
4. **INCONCLUSIVE:** CV ≥ 0.1 after full seed budget, or effect lands between CI and threshold ⇒ record + escalate at quarterly review with sensitivity analysis; never refine parameters post-hoc (charter crit. 4).

**Determinism:** `default_rng(42)` base stream, single PRNG per condition, seeds enumerated deterministically; golden-hash of results JSON per `dinov2_exploration/flat_vs_body_sim.py` convention.

**Scope label (what this does NOT show):** a noisy *lattice-twin* retest bounds the mechanism under substrate noise at model scale. It is not biology and not particle-brain-scale evidence; passing here supports "threshold located, robust to noise," failing fires the falsifier against the claim class.
