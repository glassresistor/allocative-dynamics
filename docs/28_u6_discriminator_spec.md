# Doc 28 — U6 Discriminator: Experiment Spec (PRE-REGISTRATION DRAFT — Lane A to complete before any run)

**Status:** SPEC ONLY. No simulation has been run; no numbers below are results. Per corpus discipline (docs/15 pattern), disconfirmation conditions are stated **before** execution and may not be revised afterward.

**Why this experiment is load-bearing (a/b/c gate):**
- **(a) High value:** U6 settles the quantum-sampling vs classical-computation account for the composite unit — the substrate question underwriting N3 (MAP eligibility traces), Theorem B, and the whole "Eval ∘ Sample ∘ Integrate" architecture story. It is docs/03 §9 item 3, specified but never run.
- **(b) High meaning:** a failure here demotes or restructures core claims; a success upgrades the substrate hypothesis from plausible to measured-within-model-class. Either outcome moves the theory.
- **(c) Clear load-bearing result on success OR failure:** the predicted ratio is binary-ish and pre-committed below — there is no "interpret flexibly" escape hatch.

**Cost tier:** CPU-cheap (two-temperature numerical experiment on decoherence formulas; no GPU, no training). This lane does NOT require the user's resource-commitment gate beyond approval of this spec.

---

## 1. Design (to be completed by Lane A from frozen sources)

Pull the exact U6 formula and constants from `formal/open_theorems.py` and docs/20 §U-results — **do not re-derive them here**; the spec must cite, not reimplement. Expected structure per README/formal notes: sampling account keeps coherence-weighted amplitude e^{−γ·t_s}·√N ≈ 6× at the designated temperature pair T₂; computation account drops to ≈1×.

Lane A deliverables before running:
1. Temperature pair (T₁, T₂) and decoherence parameters γ(T), t_s — copied verbatim from `formal/open_theorems.py` with file/line citations.
2. The two model predictions as explicit functions; the 6× ratio definition (which amplitude, at which observable).
3. Numerical harness: deterministic (`default_rng(42)` if stochastic elements exist), golden-hash output convention per `dinov2_exploration/flat_vs_body_sim.py`.

## 2. Pre-registered decision rule (frozen before execution)

| Measured ratio R = sampling/computation prediction at T₂ | Verdict |
|---|---|
| R ≥ 4× | **Supports** the sampling account within model class; U6 moves to "verified in controlled simulation" status candidate for quarterly review |
| R ≤ 2× | **Computation account favored**, or both accounts wrong — triggers mandatory third-check (is the formula implementation faithful? re-audit against `formal/open_theorems.py` before any claim) |
| 2× < R < 4× | **Inconclusive** — do NOT refine temperatures post-hoc; record and escalate at review with sensitivity analysis over γ, t_s ranges instead |

**Disconfirmation condition (stated in advance):** if the harness reproduces the documented ≈6× for sampling and ≈1× for computation on the *published* parameter values but any corpus-quoted constant disagrees with `formal/open_theorems.py`, the discrepancy — not the ratio — is the finding, and it goes to AUDIT_LEDGER as a claim-integrity event.

## 3. Ownership & boundaries

- Lane A owns: this doc (completion edits only), new directory `u6_discriminator/` for harness + results.
- **Frozen:** `formal/*.lean`, `digital_maps.py`, theorem statements, README claim statuses (doc 25 §3.4). Reading `formal/open_theorems.py` is fine; editing it is not.
- Registry: Lane A may add a PENDING row for this experiment to `dinov2_exploration/meta_registry.json` after first run (append-only per charter §2); scoring waits for review.