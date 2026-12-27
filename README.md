# SCAD — Scaled Cellular Allocative Dynamics
### One loop, nested from cell to organism: a theory of where intelligence comes from — and why flat AI doesn't scale

*A formal theory built by one researcher with AI assistants in weeks: Lean-verified mathematics, runnable simulations, falsification tests written before any run. This page is the ten-minute version; every claim links to its proof, test, or honest status.*

---

## The idea, plainly

**A cell isn't a machine being controlled from above — it's a small goal-seeking loop that keeps trying.** It integrates signals across its body, samples one candidate response out of noise, evaluates *retrospectively* against what the world actually did (not against a prediction), and updates locally: recently-used pathways carry decaying marks so learning lands where it just mattered. That single operator — `Eval ∘ Sample ∘ Integrate` — is the basic unit of biological intelligence.

**Organs are that same loop nested inside itself.** And here is the theorem, not an analogy: if each level's environment changes on exactly the timescale ratio $k$ that scales its own loop time, then the size factors cancel and tracking quality is *identical at every scale* ($\alpha_n = \alpha_0$). A neuron (~10 µm) already runs the complete unit; nesting composes intelligence rather than creating it. The cancellation is proven in Lean 4 — with one honest premise attached: whether biology actually satisfies that timescale self-similarity (P3) is *the designated open measurement*, not something algebra settles.

**Flat neural networks fail for a structural reason.** A transformer's layers are depth without nesting: no shared-timescale structure to cancel, no independent dynamics pushing back, no path-dependent memory, learning scored against targets rather than consequences. "Deeper" in a flat stack is not the same axis as "bigger nest." This turns "AI doesn't scale" from philosophy into two measurable quantities — loop budget $\alpha$ and conditioning $\kappa$ — with disconfirmation conditions stated *in advance*.

The full argument, every symbol defined: [docs/20](docs/20_scad_theory.md) (theory synthesis), [docs/07](docs/07_scaling_and_nn_failure.md) (the math and the NN diagnosis). No-math story version: [docs/43](docs/43_life_cycle_narrative.md).

---

## Why this matters

- **It converts a stuck question into a measurement problem.** Flat-network scaling failure gets named, quantified ($\alpha$, $\kappa$), and given falsifiable walls — two of them proven and simulated: drift in timescale ratios kills nesting at a finite critical depth; conditioning blowup ends adaptation before any wall does ([docs/17](docs/17_variable_k_and_kappa_by_scale.md)).
- **It points somewhere new.** If nesting preserves quality with no free parameter, an architecture class that nests self-modeling units — Nested Self-Modeling Networks (NSN) — has a principled path past the walls that stall flat stacks ([docs/21](docs/21_scad_plus_neural.md)).
- **It explains biology mechanically.** Catastrophic forgetting and model collapse solved online by local plasticity; sleep explained as serialization of shared-weight interference — which is why single cells and plants don't sleep ([docs/12](docs/12_lattice_against_collapse_and_sleep.md)); memory bugs across life cycles (a butterfly's liquefying caterpillar) read through the same walls ([docs/26](docs/26_scad_applied_butterfly_memory.md)).

---

## The author and the process — stated openly, because that's part of the work

This theory was built by **one researcher with a physics undergraduate background and years of computational neuroscience / biophysics research experience**, working with AI assistants in weeks rather than career-labs ([full honest summary](docs/32_honest_summary.md)). The biological materials behind SCAD — visual tuning, microtubule memory, memory bugs across complex life cycles — are not experiments she ran; they are **theories carried for twenty years without a team**. She supplied the hypotheses and responsibility for every claim; the AI supplied formalization (Lean 4), simulation code, symbol checking, and drafting. What that combination produces is worth knowing about:

**1 · Falsification first — claims die by rule, not by reinterpretation.** Every falsifier was written before its run ([`falsification_studies/`](falsification_studies/)). Several claims have already been demoted or dropped by their own rules: an early free-energy bridge failed a pre-registered test and was cut; Study 5 falsified the strongest form of the memory-protection claim across body rotations, and what survives is the weaker version. Two headline predictions (drive-in-the-gap, self-model amplification) failed in noisy early work, were rebuilt on clean substrates, and passed all six pre-registered signatures at model scale — labeled "threshold located," not confirmed ([docs/16](docs/16_n1_n2_clean_substrate_retest.md)).

**2 · Small, clean models over big, noisy ones.** Claims are established where they can be verified: Lean 4 proofs (`formal/`), deterministic simulations that run in seconds and reproduce byte-for-byte under a regression gate (`make verify`). The early ~20,000-particle "particle-brain" simulation is carried honestly as *pathfinder context* — it motivated the framing and produced two genuine inversions of expectation (drive concentrates where negotiation succeeds, $r=-0.793$; puppet bodies are "metabolically alive, generatively dead") — but its noisy results travel only as hypotheses to re-test.

**3 · External data before waiting for a lab.** Published datasets are re-analyzed against pre-stated predictions: the theory's functional-loop condition ($\alpha > 1$) was **reproduced from an external single-cell dataset with perfect cross-validation separation at the threshold** ([docs/36](docs/36_scad_galactose_alpha_analysis.md)); wave mechanics survived connectome-calibrated heterogeneity ([docs/38](docs/38_scad_connectome_trace_test.md)); and the Asgard archaea fossil record validates the core premise *historically* — cellular complexity accumulated ~2 billion years before any larger body existed, exactly what nesting-first requires ([docs/40](docs/40_asgard_archaea_scad_evolution.md)).

**4 · Novelty claimed only where a sweep found none.** Every cited tradition is treated as a probe for one structural rhyme, never an endorsement; every novelty claim ships with its test condition. The defensive material — "isn't this just reservoir computing?", prior-work sweeps, refutation ranking — lives in one place: [docs/41](docs/41_misc_complaints.md).

---

## The scoreboard (one table instead of forty caveats)

Every claim carries a status; every verdict lives in a single ledger ([docs/37](docs/37_external_evidence_log.md)) — no document redefines another's.

| Claim | Status |
| :--- | :--- |
| Scale invariance $\alpha_n=\alpha_0$ (the nesting cancellation) | ✅ Proven in Lean 4, **given** the empirical premise P3; measuring P3 across levels is the designated test ([docs/17](docs/17_variable_k_and_kappa_by_scale.md)) |
| No diffusion wall: linear transport buys ~$10^4$ viable size; predicted limit matches observed cell sizes | ✅ Proven + consistent with observation |
| Eligibility traces as path-gated memory (MAPs on the lattice) | ✅ Verified numerically — traveling wave, locality, mass decay ([docs/09](docs/09_trace_propagation.md)); mechanism level only |
| Path-gated plasticity blocks interference: task A retained **100% vs 30%** for global updates (disjoint routes by construction) | ✅ Verified at mechanism level; Study 5 measured collapse to ≈0 at intermediate overlap — the stronger claim is dead, the weaker one stands ([docs/43 §5](docs/43_life_cycle_narrative.md)) |
| $\alpha>1$ loop condition reproduced from external data | ✅ External dataset, perfect CV separation ([docs/36](docs/36_scad_galactose_alpha_analysis.md)); still an empirical premise for biology |
| Drive is generated in the intention–execution gap (N1); self-models amplify it (N2) | 🧭 Explored — all six pre-registered signatures pass at model scale; biologically open ([docs/16](docs/16_n1_n2_clean_substrate_retest.md)) |
| Retrospective > predictive scoring ($\Delta I = \tfrac{1}{2}\ln(1+\rho^2\,\mathrm{SNR})>0$) | 🆕 Mathematically clean (standard Gaussian-channel MI as a design principle — not claimed as a novel theorem); empirically untested |
| Sleep-overlap corollaries; NSN vs flat depth (Studies 6–8c) | ⏳ Partially executed at model scale with formal verdicts recorded ([docs/43](docs/43_life_cycle_narrative.md), `results/falsification/`) |

**Where a skeptic should push first:** two effective constants ($\beta, \nu$) and one premise (P3) carry most of the weight. Neither constant has been measured outside simulation; P3 is untested in biology. Those are designated measurements — not rhetorical defenses.

---

## Try it yourself

```bash
python3 digital_maps.py        # <1 s, deterministic: path-gated retention 100% vs 30%
make verify                    # regression gate: links + Lean proofs + all cheap simulations
```

`digital_maps.py` is the whole mechanism in one file: after learning task A on one path then task B on another, **path-gated local updates retain A at 100% vs 30% for global updates** — the only difference is whether the update fires where the trace fired. Read it as a demonstration that locality blocks interference *when routes are separable*, not forgetting solved.

The repo: [`formal/`](https://github.com/glassresistor/allocative-dynamics/tree/main/formal) (Lean 4 proofs + symbolic checks), `scad_life/` (nested-unit lifecycle simulations, Stages A–C), `falsification_studies/` (pre-registered stress tests with verdicts in `results/falsification/*/REPORT.md`). The site renders every document as standalone HTML: **https://glassresistor.github.io/allocative-dynamics/**.

---

## Where to go next — three doors

| You are… | Read |
| :--- | :--- |
| **A skeptic (10 min)** | This page → [docs/32](docs/32_honest_summary.md) (*"calmly assume most of this is wrong"* framing, and what survives it anyway) → Part B of [docs/41](docs/41_misc_complaints.md) ("isn't this just reservoir computing?") |
| **A builder** | [docs/20](docs/20_scad_theory.md) (the named theory) → `digital_maps.py` + [docs/09](docs/09_trace_propagation.md) (traces) → [docs/21](docs/21_scad_plus_neural.md) (NSN architecture spec) |
| **A researcher** | [docs/43](docs/43_life_cycle_narrative.md) (the long view, with the Study 5 verdict table) → [docs/07](docs/07_scaling_and_nn_failure.md) (math) → Part A of [docs/41](docs/41_misc_complaints.md) (novelty audit) → [docs/37](docs/37_external_evidence_log.md) (the ledger — single source of truth for every status) |

**Next steps, in priority order:** measure whether real biology nests on self-similar timescales (P3; first cross-scale probe already run with a quantitative spec); execute the Asgard archaea tests T1–T4 ([docs/40](docs/40_asgard_archaea_scad_evolution.md)); and run one cheap decisive experiment — path-gated plasticity vs EWC/replay at equal offline budget, which will produce an answer either way within months.

---

## The stance (stated once)

Positive results on the clean formal + mechanism substrate are load-bearing; early noisy work is context, not evidence. Nothing here establishes consciousness — the claims test where drive-like behavior can exist in parameter space, not what it feels like. And every claim is either proven, verified in controlled simulation, or explicitly labeled open.

This is the discipline the theory was built to enforce: **every claim carries its kill criterion, and several have already been killed.** That's why this work deserves ten minutes — even if you conclude most of it is wrong.

---

## The hypothesis ledger — N1–N6 (canonical statuses)

*Compact status table for the six novel hypotheses; `scripts/build_claims.py` reads this section, and every glyph verdict is owned by the single external-evidence ledger [docs/37](docs/37_external_evidence_log.md). Plain-language versions of each claim appear in "The scoreboard" above.*

| # | Hypothesis | Extends prior → delta | Status |
| :---: | :--- | :--- | :--- |
| **N1** | Drive is generated in the intention–execution gap — pressure where the body has dynamics the controller cannot determine, not computed and emitted by a controller | Drive theory → mechanism (gap generation) | 🧭 Explored; threshold located at model scale ([docs/16](docs/16_n1_n2_clean_substrate_retest.md)); biologically open |
| **N2** | A self-model amplifies drive: silent error correction becomes attributed persistence ("I am failing — I will keep trying") | Attention schema theory / Solms 2021 → falsifiable amplification mechanism | 🧭 Threshold located in a minimal model ([docs/16](docs/16_n1_n2_clean_substrate_retest.md)); early implementation ❌ as originally claimed, rebuilt per the pre-registered rule |
| **N3** | MAPs on the microtubule lattice are a path-propagating eligibility trace: $M_i \leftarrow \beta M_{i-1} - \nu M_i$ — local, propagating, decaying memory that gates learning | Synaptic eligibility traces → cytoskeletal substrate + propagation term (no prior statement found) | ✅ Verified in controlled simulation ([docs/09](docs/09_trace_propagation.md); `digital_maps.py`); mechanism level only |
| **N4** | Nesting scale invariance $\alpha_n = \alpha_0$: the $k^n$ cancellation between loop time and environment time preserves tracking quality at every depth; a single unit is already the full theory | Scale-invariance principle → dynamical derivation from nesting (no prior statement found) | ✅ Proven in Lean 4 given premise P3 ([docs/17](docs/17_variable_k_and_kappa_by_scale.md)); P3 itself remains an open empirical measurement |
| **N5** | Retrospective evaluation vs predictive scoring is the fundamental loop difference — and flat networks lack all three ingredients: independent-dynamics substrate, path memory, retrospective loop | Dopamine-beyond-RPE literature → structural diagnosis of NN failure (no prior statement found) | 🆕 Mathematically clean; empirical substrate support from early work only |
| **N6** | Path-gated plasticity bounds interference by tag overlap; corollary: sleep scales with pathway overlap | Catastrophic forgetting + EWC/replay/SHY hypothesis → unifying online-consolidation principle | ✅ Verified at mechanism level (100% vs 30%, disjoint routes); Study 5 falsified the stronger form — protection is marginal at intermediate overlap ([docs/43 §5](docs/43_life_cycle_narrative.md)) |
