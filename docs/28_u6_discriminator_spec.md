# Doc 28 — U6 Discriminator: Experiment Spec (PRE-REGISTRATION DRAFT — Lane A to complete before any run)

**Status (updated 2026-12-22, Lane A):** §1 completed with file/line citations from frozen sources; first harness run recorded in `u6_discriminator/results.json` (reproduction check PASS). The doc-28 §2 decision-rule verdict remains **PENDING external measurement** — this run reproduces model predictions on published parameters, it does not measure cellular adaptation speed. Per corpus discipline (docs/15 pattern), disconfirmation conditions are stated **before** execution and may not be revised afterward.

**Why this experiment is load-bearing (a/b/c gate):**
- **(a) High value:** U6 settles the quantum-sampling vs classical-computation account for the composite unit — the substrate question underwriting N3 (MAP eligibility traces), Theorem B, and the whole "Eval ∘ Sample ∘ Integrate" architecture story. It is docs/03 §9 item 3, specified but never run.
- **(b) High meaning:** a failure here demotes or restructures core claims; a success upgrades the substrate hypothesis from plausible to measured-within-model-class. Either outcome moves the theory.
- **(c) Clear load-bearing result on success OR failure:** the predicted ratio is binary-ish and pre-committed below — there is no "interpret flexibly" escape hatch.

**Cost tier:** CPU-cheap (two-temperature numerical experiment on decoherence formulas; no GPU, no training). This lane does NOT require the user's resource-commitment gate beyond approval of this spec.

---

## 1. Design (COMPLETED by Lane A, 2026-12-22)

**Citation correction (recorded before any run, per §2 disconfirmation discipline):** this spec originally pointed at `formal/open_theorems.py` for the U6 constants; that file contains only Theorem I/III/Tension derivations and **no decoherence parameters**. The frozen sources that actually carry the U6 protocol are:
- `formal/unit_hierarchy_verification.py` §7 (lines 290–345) — temperature pair, thresholds, both model predictions;
- `docs/03_academic_theory.md` line 80 (U6.1) — ratio definition and the "6× is not a decay factor" clarification;
- `formal/UNIT_HIERARCHY_PROOFS.md` Theorem IV (~lines 111–125) + `formal/AUDIT_LEDGER.md` line 61 — reconciliation of the e⁻⁹ regime with the T₂ ratio.

### 1.1 Frozen constants (copied verbatim, file:line)

| Constant | Value | Source |
|---|---|---|
| t_s (sample time) | 1×10⁻¹² s | `unit_hierarchy_verification.py:96` (`t_sample_val = 1e-12`) and §7 line ~308 |
| γ_crit,samp | 1/t_s = 1×10¹² s⁻¹ | `:97` |
| v_g, N, L | 1×10⁵ m/s, 100, 1×10⁻⁵ m | `:100–102` |
| γ_crit,comp = v_g√N/L | 1×10¹¹ s⁻¹ | `:103` (printed `:108–109`) |
| γ₁ (T₁) | 5×10¹⁰ s⁻¹ — below both thresholds | §7 comment + `gamma_1 = 5e10` (~line 309) |
| γ₂ (T₂) | 5×10¹¹ s⁻¹ — above γ_crit,comp, below γ_crit,samp | §7 comment + `gamma_2 = 5e11` (~line 310) |

### 1.2 The two model predictions (explicit functions)

- **Sampling:** A_samp(γ) = e^{−γ·t_s}·√N — smooth decay (`:146` `adv_sampling`; §7 lines ~320–322).
- **Computation:** A_comp(γ) = √N if γ < γ_crit,comp else 1 — sharp drop (`:150–154` Piecewise; §7 lines ~325–326).
- **Discriminant observable R(T₂)** = A_samp(γ₂)/A_comp(γ₂). At published parameters: A_samp(γ₂) = e^{−0.5}·√100 ≈ 6.065; A_comp(γ₂) = exactly 1 (γ₂ > γ_crit,comp); **R ≈ 6.07**, matching the documented "≈6×" (`:334` prints the factor difference). Per docs/03:80 this is *the ratio of the two models' predictions at T₂*, not a decay factor; AUDIT_LEDGER:61 records the reconciliation with Theorem IV's e⁻⁹ regime.

### 1.3 Numerical harness (`u6_discriminator/u6_harness.py`)

Pure closed-form evaluation — **no stochastic elements**, so `default_rng(42)` is reserved but unused (noted per HANDOFF §3.2); golden-hash convention copied from `dinov2_exploration/flat_vs_body_sim.py:113–117`; determinism check = run twice, compare hashes; results JSON carries the honest scope label (HANDOFF §3.3): it reproduces model predictions on published parameters and does **not** show measured adaptation speed in cells.

## 2. Pre-registered decision rule (frozen before execution)

| Measured ratio R = sampling/computation prediction at T₂ | Verdict |
|---|---|
| R ≥ 4× | **Supports** the sampling account within model class; U6 moves to "verified in controlled simulation" status candidate for quarterly review |
| R ≤ 2× | **Computation account favored**, or both accounts wrong — triggers mandatory third-check (is the formula implementation faithful? re-audit against `formal/open_theorems.py` before any claim) |
| 2× < R < 4× | **Inconclusive** — do NOT refine temperatures post-hoc; record and escalate at review with sensitivity analysis over γ, t_s ranges instead |

**Disconfirmation condition (stated in advance):** if the harness reproduces the documented ≈6× for sampling and ≈1× for computation on the *published* parameter values but any corpus-quoted constant disagrees with `formal/open_theorems.py`, the discrepancy — not the ratio — is the finding, and it goes to AUDIT_LEDGER as a claim-integrity event.

**Sensitivity analysis (executed, permitted escalation path):** `u6_discriminator/u6_sensitivity.py` → `u6_sensitivity.json` + `SENSITIVITY_NOTES.md`. Key finding: the published γ₂ = 5×10¹¹ s⁻¹ sits just outside the robust support window [1.08×10¹¹, 4.41×10¹¹] s⁻¹ — at t_sample = 2 ps the verdict drops to INDETERMINATE (R ≈ 3.7). Recommendation recorded there: pin/measure t_sample before choosing γ₂, or move γ₂ to ≈4×10¹¹ for robustness across all three t_sample values. The decision rule below is unchanged and still awaits external measurement.

## 3. Ownership & boundaries

- Lane A owns: this doc (completion edits only), new directory `u6_discriminator/` for harness + results.
- **Frozen:** `formal/*.lean`, `digital_maps.py`, theorem statements, README claim statuses (doc 25 §3.4). Reading `formal/open_theorems.py` is fine; editing it is not.
- Registry: Lane A may add a PENDING row for this experiment to `dinov2_exploration/meta_registry.json` after first run (append-only per charter §2); scoring waits for review.