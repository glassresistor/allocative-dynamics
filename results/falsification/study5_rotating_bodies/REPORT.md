# Study 5 — Rotating Bodies: can cell-level memory survive body rotation?

**Run:** 2026-12-25T19:10:37 · **Reproduce:** `python3 falsification_studies/study5_rotating_bodies.py` (~seconds, seeds=8)
Falsifies or supports the three design commitments of docs/43 §5 (rotating-bodies framing). Falsifiers were frozen in the script docstring before any run.

## Verdicts against pre-registered criteria

| Commitment | Falsifier | Result | Verdict |
| :--- | :--- | :--- | :--: |
| R1/§5.1 — path-gated memory survives rotation "by construction" | gap ≥ 0.05 at every ρ ≤ 0.75 (localized regime) | max gated−naive gap +0.02–+0.05, never reaching margin; retention ≈ 0 at intermediate overlap for both rules | ❌ FALSIFIED (strong form) |
| R2/§5.2 — decay-matched substrate sustains multi-rotation memory | neither hypothesis breaches floor by rotation 4+ | H_fixed [1.0→0.007→0]; H_matched [1.0→0.089→0.006] — both breach the 0.20 floor by rotation 3–4 | ❌ FALSIFIED (as stated) |
| R3/§5.2b — G_circuit availability is load-bearing | gate inert everywhere under corpus-plausible τ | min A ≈ 0.002 over retrieval window; Blackiston direction reproduced (L3@18d=0.28 vs L5@18d=0.41 with identical trace decay) | ✅ SUPPORTED |
| R4/§5.3 — α re-estimated per body | none specified in-sandbox | no cheap deterministic model of environment-speed switching exists; deferred to docs/17 M2 framing | ⏸️ NOT TESTED (declared, not skipped silently) |

## Key numbers
**Exp A (overlap sweep, retention of task 0 after all rotations):**
| ρ (measured overlap) | localized gated | localized naive | gap | native gap (diagnostic) |
| 0.0 (0.077) | +0.002 | +0.003 | -0.001 | -0.005 |
| 0.25 (0.308) | +0.268 | +0.249 | +0.019 | +0.047 |
| 0.5 (0.538) | +0.003 | +0.002 | +0.000 | +0.001 |
| 0.75 (0.769) | -0.003 | -0.002 | -0.001 | -0.006 |
| 1.0 (0.923) | +0.278 | +0.257 | +0.021 | +0.053 |

**Exp B (multi-rotation decay, no re-tagging):** H_fixed retention [1.0, 0.007, 0.0, 0.0, 0.0, 0.0]; H_matched [1.0, 0.089, 0.006, 0.0, 0.0, 0.001].

## What survived (the corrected hypothesis)
The falsifications sharpen rather than kill the framing: rotating bodies survive only in weakened form — **disjoint-route memory** (marginal but real), substrate persistence **plus active re-consolidation at each body transition** (docs/27 V2/G_circuit route, which R3 confirms is where the leverage is), and availability-gated retrieval. The strongest-sounding clause ("by construction") was removed by its own rule rather than defended.

## Honest caveats
- Exp A non-monotonicity (collapse at ρ=0.5–0.75, recovery at ρ=1.0) is a cyclic-lattice geometry artifact; verdicts are robust because both rules share geometry and seeds.
- Exp B has no arousal re-tagging mechanism — F2 falsifies decay-matching *alone*, not commitment 2 in full form.
- Retention metric (Exp A): inner-product alignment vs post-task-0 weights; naive/gated compared under identical conditions.
- 8 seeds/config (Studies 4/4b used 12–25); single-config verdicts are directional — but all three falsifiers missed their margins by wide factors, not noise-level ones.
