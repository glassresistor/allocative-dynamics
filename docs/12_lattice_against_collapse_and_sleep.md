# The Lattice Against Collapse: Forgetting Nothing It Should Keep, Without Downtime
### How path-gated plasticity solves both catastrophic forgetting and model collapse *online* — and why that is why single cells and plants don't sleep while large animals do

*Hypothesis N6. A corollary of the traveling-trace mechanism (`docs/09`) and the self-map basin result (Theorem III, `docs/07` §5). Runnable in `digital_maps.py`, section (C).*

---

## 0. The claim in one line

**Path-gated (local) plasticity on a lattice solves two collapse modes at once — catastrophic forgetting and model collapse — *online*, with no offline consolidation phase, because interference between memories is bounded by the overlap of their eligibility tags, and the persistent self stays inside its basin of attraction. The same mechanism explains why single cells and plants never sleep while large animals must: sleep is a *scheduling* solution to an interference problem that only **global, shared-weight** plasticity creates — and a lattice does not have that problem.**

---

## 1. The two collapse modes (defined precisely)

Two distinct failure modes both amount to “the system lost the structure it should have kept.” They are usually treated separately; the lattice treats them as one.

### 1.1 Catastrophic forgetting
Learning a new task overwrites an old one because both tasks share weights: the new task's update moves the shared parameters away from the configuration that solved the old task. Established in ML (McCloskey & Cohen, 1989; French, 1999). The standard fixes — **EWC** (penalize movement of important weights), **replay** (re-present old data), **regularization** — all require either extra compute or **offline time**: replay literally needs a phase where the system is not doing anything else.

### 1.2 Model collapse
The persistent structure is destroyed by the system's *own* updates. Two readings, both real:
- **Corpus-native:** the self-model — the stable fixed point $M^*$ of the self-map $\Phi$ (Theorem I) — is ejected from its basin of attraction by the system's own learning. Theorem III says the basin volume $V \sim 2^d/|\det J_\Phi|$ **shrinks** as the learning rate grows: learn faster, and the self becomes *less robust* to its own updates.
- **AI sense:** self-consuming feedback — a system that trains on its own outputs drifts distribution over generations and degrades. The model collapses onto its own image.

Both are “the state left the region where it should be.” Both are, in this framework, **basin-loss** events: catastrophic forgetting is loss of *stored knowledge* (off the memory manifold); model collapse is loss of the *persistent self* (out of $M^*$'s basin).

---

## 2. One mechanism that solves both: local, time-gated plasticity

The MAP rule (`docs/09`) updates a site **only if its eligibility tag is present**:

$$w_i \;\leftarrow\; w_i + \eta\, G\, M_i\, \nabla_i G, \qquad M_i \leftarrow \beta M_{i-1} - \kappa M_i .$$

Two properties do all the work.

### 2.1 Locality bounds interference to path overlap
The gate $M_i$ means an update touches **only the path just used**. Two memories interfere *exactly* to the extent their tags overlap. If memory A lives on path $S_A$ and memory B on disjoint path $S_B$, then during B's learning $M_i=0$ for all $i\in S_A$, so **A is provably untouched** — not approximately, exactly.

> **Verified in `digital_maps.py` (C):** learn task A on sites $[0..9]$, then task B on disjoint sites $[12..21]$ where B wants a *different* value on A's sites. The path-gated lattice retains **100%** of A; a global (backprop-style) update that touches every site retains only **30%**. The entire difference is the gate — but disjoint sites are zero-overlap by construction, so this verifies gating correctness, not biological forgetting prevention. Study 5 measured collapse to ≈0 at intermediate route overlap for both rules ([docs/43 §5](../docs/43_life_cycle_narrative.md)).

Within the twin this is interference blocked **by route separation** — no EWC penalty, no replay buffer, no offline phase — because there is simply nowhere for B's gradient to reach A. The boundary: that holds only while routes stay separable; Study 5 measured collapse at intermediate overlap, so "solved" belongs to the mechanism-level result, not to biology (yet).

### 2.2 Time-gating makes consolidation continuous (no write phase)
Consolidation — making a memory stable so it won't be clobbered — is not a separate step here; it **is** the tag decay. While a path is hot ($M_i$ high) it is plastic; as it cools ($-\kappa M_i$), it becomes inert and frozen *in real time*, with no dedicated “write” phase. An old memory is protected precisely because its tag has faded, so new learning cannot touch it; **reactivation** (the path being used again) re-deposits the tag and reopens the plasticity window. This is the eligibility-trace mechanism of biological LTP (tag + neuromodulator → consolidation), running continuously.

### 2.3 Why this also prevents model collapse
- **Basin preservation (Theorem III, decoupled).** The robustness–speed tension says a larger $\eta$ shrinks the basin. But that tension is about *global* disruption per step. Locality decouples **local speed** from **global disruption**: you can run a high learning rate on the active path while only a small fraction of the state moves per step, so the trajectory stays inside $M^*$'s basin even when each touched site updates fast. The self does not get ejected by its own learning because no single step is a large push to the whole state.
- **Grounding (no self-consuming drift).** The retrospective loop scores the model against the **outcome of its own action on a body with independent dynamics** — not against its own prior outputs. The feedback signal stays anchored to reality, so the system cannot collapse onto its own image the way a self-consuming generator does. Old grounded memory is additionally protected by locality (§2.1), so newer self-generated behavior cannot overwrite it.

**Both collapse modes reduce to one statement: grounded, local, time-gated plasticity keeps the state where it should be — inside the basin, on the memory manifold — without ever needing to stop.**

---

## 3. Why no downtime is needed

In **global** plasticity, consolidation must be *serialized offline*. You cannot be writing new memories and consolidating old ones on the **same shared weights** at the same time without crosstalk: the incoming sensory stream keeps re-tagging the very pathways you are trying to stabilize. So the system schedules a dedicated phase — no new input, just replay and stabilization. **Downtime is the price of global interference.**

In **local, path-gated** plasticity there is nothing to serialize. Each memory consolidates independently, in real time, as its own tag decays; memories on disjoint paths do not interfere at all. The system never has an offline-consolidation bottleneck, so it never needs a phase where it does nothing else. **Consolidation is a continuous byproduct of learning, not a separate job.**

---

## 4. The sleep corollary: large animals vs. single cells and plants

This gives a mechanistic account of a striking biological fact — that large animals sleep but single cells and plants do not — without invoking “rest” or “recovery” as the cause.

### 4.1 Large animals: global substrate → interference → must serialize
A large brain is a high-capacity, **globally shared** substrate. There are not enough disjoint pathways to isolate every memory, so many memories map onto **overlapping** routes and interference is unavoidable and large. While awake, the sensory stream is continuously re-tagging active pathways; consolidating old memories on those same pathways would crosstalk with new learning. The system therefore allocates an offline phase — slow-wave sleep with hippocampal replay — where no new input arrives and consolidation can proceed undisturbed. **Sleep is downtime for a bottleneck that global, shared-weight plasticity creates.**

### 4.2 Single cells and plants: local substrate → ~no interference → no serialization
A cell or plant has no centralized brain and no globally shared weight matrix. Its “learning” is **distributed and local**, path-gated on an extended lattice (the cytoskeleton, epigenetic marks, metabolic states). Memories occupy largely **disjoint** routes, so interference between most of them is ~zero. Consolidation happens **online** as tags decay — continuously, while the organism does everything else. There is nothing to serialize, so there is no phase where it must do nothing. **A single cell or a plant is “always awake” because it never has an offline-consolidation bottleneck.** (Their memory — habituation, sensitization, epigenetic and immune memory — is real; it simply does not require downtime to consolidate.)

### 4.3 The unifying, testable prediction (N6)
> **Sleep requirement scales with pathway overlap — i.e., with the degree of global (shared-weight) plasticity in the system.** A system whose memories share pathways must allocate offline consolidation time; a system whose memories are spatially isolated does not.

Corollaries, each a measurement:
1. **More shared plasticity → more sleep.** Increasing the degree of global/shared-weight plasticity in an organism should increase its sleep requirement.
2. **More local plasticity → less sleep.** Making plasticity more path-gated/local should reduce it, holding total learning constant.
3. **Replay volume tracks overlap.** The amount of offline replay during sleep should correlate with the pathway overlap between recently-learned and to-be-consolidated memories — high overlap → more replay needed.
4. **Hybrid prediction.** A system with a *small* globally-shared core plus a *large* local lattice should show an intermediate, core-proportional sleep need — not all-or-none.

---

## 5. What is established vs. what is novel (N6)

| | Status |
|:---|:---|
| Catastrophic forgetting is real; EWC/replay/regularization are the standard fixes and need extra compute or offline time | **Established** (ML, 1989–present) |
| Synaptic eligibility traces / local, tag-gated plasticity exist in biology | **Established** (`docs/08`, `docs/11`) |
| Sleep consolidates memory; hippocampal replay during slow-wave sleep; synaptic-homeostasis (SHY) hypothesis distinguishes local vs. global homeostasis | **Established** (replay literature; Tononi & Cirelli, SHY) |
| Decoherence / physical bounds on warm-tissue coherence | **Established** (Tegmark 2000; respected here) |
| **(N6a)** Local path-gated plasticity solves *both* catastrophic forgetting and model collapse **online, without downtime**, because interference = path overlap and the self stays in its basin | **Novel claim** — no prior statement found for this unification; reproduced qualitatively in `digital_maps.py` (C) |
| **(N6b)** The need for sleep is an *artifact of global/shared-weight interference*, scaling with pathway overlap — explaining no-sleep in cells/plants as “nothing to serialize,” not “no need to rest” | **Novel explanatory hypothesis** — consistent with replay/SHY literature but stated here as a unifying, falsifiable principle |

The honest boundary: N6a is a structural consequence of the gating rule, demonstrated (100% vs 30%) on disjoint routes by construction in the digital twin; protection requires near-disjoint routes and is marginal even then at intermediate overlap (Study 5), and it is not yet shown in a *biological* substrate. N6b is an explanatory hypothesis that reframes established sleep facts; corollaries 1–4 are the designated tests. Neither claims consciousness or “rest”; both are about **interference and its scheduling**.

> **Model-scale instantiation (executed, Study 6):** `falsification_studies/study6_sleep_overlap.py` instantiates corollaries 1–4 on a lattice with frozen pre-registered verdicts. Result: local gating recovers in finite, overlap-insensitive time while shared-substrate rules never recover within cap — direction-consistent with N6b's "nothing to serialize," formally inconclusive-censored under the paired rules; awake-only interference scales with substrate sharing (0.48–0.52 vs 0.17–0.29 mean expression). Full verdicts, iteration log, and caveats: `results/falsification/study6_sleep_overlap/REPORT.md`. The corollaries remain *biological* predictions; this is model-class evidence only.

---

## 6. The runnable demonstration

`digital_maps.py`, section **(C)** (run `.pdfvenv/bin/python digital_maps.py`):

```
(C) CATASTROPHIC FORGETTING: learn task A, then task B (disjoint paths)
    lattice = path-gated (local);  global = update every site (backprop-style)
  task A learned weight (before B): lattice=10.00  global=10.00
  task A remaining after learning B: lattice=10.00  global=3.00
  -> retention of A:  lattice=100%   global=30%
     lattice: B's trace never touched A's path -> A fully retained (no downtime needed)
     global : B updated every site -> A partially overwritten (catastrophic forgetting)
```

The only difference between the two columns is the eligibility gate. That single structural feature is what converts “learning B destroys A” into “learning B leaves A exactly as it was” — continuously, online, with no offline phase.

---

## 7. The one-sentence version

*A cell forgets nothing it should keep and never needs to sleep, because its learning is local: each memory lives on its own path, consolidates in real time as its tag fades, and cannot be overwritten by a memory on a different path — so there is no interference to serialize, and no downtime to pay for it. Large animals sleep only because their shared-weight brains create that interference, and sleep is the schedule they run to live with it.*

---

## Addendum (2026-12-22): positioning N6 against objective-level anti-collapse regularizers — additive (see [Part D of `docs/41_misc_complaints.md`](41_misc_complaints.md); former docs/25)

The 2025–2026 JEPA literature introduced *objective-level* collapse control: LeJEPA/SIGReg (arXiv:2511.08544) matches embedding distributions to an isotropic Gaussian so predictive training cannot collapse by distribution matching; S²-JEPA (arXiv:2612.29447) shows sparsity cliffs are largely optimization cost, recoverable by pacing rather than capacity changes.

**Repositioning (no claim changed):** N6 is an *update-rule-level* mechanism — path-gated local updates prevent interference-based forgetting and basin escape online. SIGReg-style regularizers act at the *objective level* against dimensional/distributional collapse. These are **complementary channels, not competitors**: "N6 solves the forgetting/collapse channel that objective regularization does not; objective regularization solves distributional collapse that path-gating does not." The corpus's 100%-vs-30% retention result (digital_maps.py §C) remains untouched and is *not* evidence either way about SIGReg.

**Citation caution:** arXiv:2612.26987 shows even provable predictive objectives can admit task-useless optima at every global optimum; "provable anti-collapse" claims must carry their scope conditions, exactly as this ledger does for its own results.
