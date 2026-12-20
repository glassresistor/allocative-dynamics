# Allocative Dynamics: A Structural Theory of Cellular Intelligence

**What is this?** A theory of how goal-directed behavior (*drive*) arises in embodied systems, built from a formal framework (Lean-proven theorems), tested in a deterministic particle-brain simulation (74 multi-seed primary tasks + ~300 replication runs), and translated into an architectural blueprint for predictive AI (JEPA-style models).

**The core claim:** Sustained goal-directed behavior is not something a controller computes and emits. It is a pressure generated in the **gap between what a system intends and what its body actually does**, where the body has dynamics the controller cannot determine. The cell's strategy — which we call the **Allocative Dynamics** — is the continuous solution to a resource-allocation problem over that gap.

$$\text{Allocative Dynamics} = \underset{\mathbf{p}}{\operatorname{argmax}} \; F_{\text{complete}}(\mathbf{p}) \quad \text{where } \mathbf{p} = \{p_B, p_A, p_C\}$$

---

## 📄 Documents by Audience

| Document | For whom | One-line pitch |
| :--- | :--- | :--- |
| [`docs/01_public_story.md`](docs/01_public_story.md) | Everyone | Why cells keep trying — the story, no math required |
| [`docs/02_executive_pitch.md`](docs/02_executive_pitch.md) | Executives / Strategy | Intelligence is a conditional strategy: when to commit, when to explore, what it costs |
| [`docs/03_academic_theory.md`](docs/03_academic_theory.md) | Researchers | The full theory, all 14 hypotheses with honest pass/fail status, and the revision program |
| **[`docs/07_scaling_and_nn_failure.md`](docs/07_scaling_and_nn_failure.md)** | **Anyone who wants the math** | **The centerpiece: the scaling theorem $\alpha_n=\alpha_0$, the self-model at scale, and the precise structural failure of flat neural networks** |
| [`docs/04_ml_engineering.md`](docs/04_ml_engineering.md) | ML engineers | What to steal: JEPA corollary, confidence-modulated learning, lattice-layer test protocol |

---

## ⚠️ The Central Claim About Neural Networks

**Current neural networks are flat stacks of projections, not nested composite units.** A single neuron is already a complete intelligent unit — it runs one composite operator (`Eval ∘ Sample ∘ Integrate`) on its own microtubule lattice and maintains its own self-model. Biology scales intelligence by *nesting* such already-intelligent neurons inside one another $k^n$ times — and the scale-invariance theorem ($\alpha_n = \alpha_0$, ring-proven) shows that nesting cancels the size factor in the regime parameter, so tracking *quality* holds at every level while *scope* grows. A transformer's 50 layers have no such shared timescale structure: there is nothing to cancel, and — because a forward pass has no body with dynamics it cannot determine — the intention–execution gap is zero *by construction*, which our causal puppet result (R3) shows is exactly the condition for being "metabolically alive, generatively dead." **Depth in a flat stack is not nesting.** That is the precise, mathematical reason "bigger model" plateaus where "deeper nesting" does not. Full derivation + the six-point structural failure table: [`docs/07_scaling_and_nn_failure.md`](docs/07_scaling_and_nn_failure.md).

---

## 🧪 The Four Headline Results (Honest Status)

| # | Claim | Result | What it means |
| :--- | :--- | :--- | :--- |
| 1 | **Body autonomy is constitutive of novelty** (H3) | ✅ **PASS (causal)** | A "puppet" body that moves only on command is metabolically alive but generatively dead. Novelty comes from the body's independence, not the controller's weakness. |
| 2 | **The gap–novelty trade-off** (H2) | ⚠️ **INVERTED** (r = −0.793) | The system explores when *succeeding*, not when struggling. The gap is a **confidence gauge / stability indicator**, not an error signal driving exploration. |
| 3 | **Self-model amplifies drive** (D1/D2) | ❌ **FAILS here** | No goal-level self-model was instantiated (the latent report tracks activity, not intention). Survives as a hypothesis requiring higher complexity — with a specified test protocol. |
| 4 | **Free-energy organizes novelty** (J1) | ❌ **FAILS** | Aggregate drive error shows no inverted-U and no minimization. The physics bridge is demoted to naming coincidence, per the theory's own decision rule. |

**Also solid:** latent state is a near-complete linear readout of body dynamics (R² up to 0.996); latent dynamics share the physical system's power spectrum (ρ = 0.80–0.93); behavior degrades smoothly under perturbed physics (level-4 evidence); and the measured gap plateaus at a positive floor as control authority increases (reflexivity floor, holds as stated).

---

## 🏛️ The Formal Core (Lean)

Five original theorems on comparative mechanism fitness (A–E) are **proven in Lean 4**; the unit-hierarchy modification adds symbolically verified results U1–U7, including:

- **Scale invariance:** $\alpha_n = \alpha_0$ for all hierarchy levels — "the same unit at every scale" is a *consequence* of nesting, not an assumption.
- **Metabolic crossover:** a critical scarcity $\lambda^* > 0$ where Lattice (speed) beats Diffusion (cost), and vice versa above it.
- **Falsifiable discriminator:** sampling vs. computation models differ by a factor of 6× at a specified temperature-pair measurement — a clean binary experiment.

---

## 🗂️ Repository Layout

```
README.md                     ← you are here
docs/01_public_story.md       ← general audience
docs/02_executive_pitch.md    ← executives / strategy
docs/03_academic_theory.md    ← full theory + results
docs/04_ml_engineering.md     ← JEPA corollary + implementation
formal/                       ← Lean 4 sources (fitness_formal, metabolic_plasticity, unit_hierarchy)
experiments/                  ← experiment designs, analysis records, metric series
particle-brain/               ← deterministic Rust/Vulkan simulator (the substrate)
somatic-coupling-research-paper.md   ← the full 95 KB research paper (source of truth)
```

---

## 🧭 Epistemic Stance (Stated Once, Applied Everywhere)

1. **Positive results** on this single-substrate system are *necessary* evidence for the structural dynamics — if they don't appear here, the dynamical claims are wrong.
2. **Negative results** disconfirm specific predictions, independent of any metaphysics about substrate.
3. **No result here establishes consciousness.** The experiments test where drive-like behavior lives in parameter space; they do not measure experience.

This is the discipline the theory was built to enforce: every claim is either tested or explicitly labeled speculative.