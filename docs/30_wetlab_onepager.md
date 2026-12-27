# The Wet-Lab Ask — One Page
### A collaborator-facing request: does the eligibility trace travel? (MAP-GFP + calcium imaging)

*Lane C deliverable. Distilled from docs 05/06/14/15 so a lab outside this project can execute it without reading any theory document. Evidence-status legend used throughout:* ✅ *proven/verified in controlled setting · 🧭 hypothesis, testable · ❌ falsified here (reported as such).*

---

## 1. The claim being tested (one paragraph, no jargon)

We propose that learning in cells is **local and path-credited**: when a signal travels through a cell's cytoskeletal lattice, it leaves behind a decaying memory tag — an *eligibility trace* — at every site the signal touched, and the tag **travels forward along the path** while fading (modeled as $M_i \leftarrow \beta M_{i-1} - \kappa M_i$: copy from the upstream site, scaled by β; lose a fraction κ in place). Only recently-tagged sites are allowed to change weight, so credit lands on the route actually traversed and nowhere else. This is modeled computationally as a **damped rightward-traveling pulse**: the peak moves exactly one lattice site per substep (r = β/(1+κ) < 1) while total mass decays — verified numerically in our digital twin (`digital_maps.py`, ✅ within model class; 🧭 as biology).

**The wet-lab question is binary and cheap to state:** after a localized stimulus, does the recruitment of MAP proteins (GFP-tagged) show a *traveling* concentration peak that propagates away from the stimulus site with a decaying amplitude — or is the tag static / non-directional?

---

## 2. The experiment we are asking for

**Readout:** two-photon time-lapse imaging of **MAP-GFP** (e.g., tau-GFP or EB3-class dynamics reporter, lab's choice) in cultured neurons or cells with a well-defined cytoskeletal axis, combined with a **localized calcium pulse** (uncaged Ca²⁺ via NP-EGTA flash photolysis, or focal caged-glutamate on a single process/dendritic segment).

**Protocol sketch:**
1. Image baseline MAP-GFP distribution along the imaged process/lattice.
2. Deliver one localized calcium pulse at site *i₀* (single flash; sub-pulse calibration to avoid saturation artifacts).
3. Acquire time-lapse stacks (cadence ≪ expected trace decay; expect seconds-to-minutes scale, tunable via β/κ analogs — e.g., temperature or Mg²⁺/ATP depletion as decay knobs if the lab wants a dose-response on κ).
4. Quantify: position of MAP-GFP concentration peak vs time (kymograph), total fluorescence mass vs time, and directionality relative to the stimulus site.

**What each measurement settles:**
| Measurement | Settles |
|---|---|
| Peak position propagates away from i₀ over time | **Traveling tag** (N3 core prediction) vs static highlight ❌→✅/❌ |
| Mass decays ~exponentially with a measurable timescale | Decay term κ; gives the LTP/LTD-window analog and sets β/κ for modeling |
| Tag follows the *stimulated path*, not all processes equally | Path-credit specificity → locality of learning (why updates can be local) |
| Direction reverses when stimulus site moves | Causality control: propagation is signal-driven, not an intrinsic wave artifact |

**Falsifier, stated in advance (from our own interview prep — we will report it whichever way it comes):** *if MAP recruitment after the calcium pulse shows no traveling-wave signature — static tag, isotropic spread, or non-path-specific — then the locality claim collapses and we say so.* A null here is informative: it localizes exactly which structural assumption of the theory biology rejects.

---

## 3. What this buys you (the collaborator's side)

- **A clean binary result** on a mechanism that currently exists only as a verified computational model — publishable either way, and directly relevant to any lab studying local synaptic tagging / plasticity-related protein trafficking.
- **Two-photon + MAP-GFP access is the ask**; we bring: the full quantitative prediction set (travel speed r = β/(1+κ), decay law, path-specificity controls), analysis code for kymographs, and pre-registered decision rules. No journal-first commitment — open technical reports, data released without delay.

---

## 4. Cost / timeline placeholders *(lab side to fill)*
| Item | Estimate |
|---|---|
| Construct validation (MAP-GFP line/transient) | [lab] |
| Imaging sessions (baseline + pulse series, n processes/cells) | [lab — suggest ≥10 cells × 3 replicates for a peak-propagation estimate with CIs] |
| Analysis turnaround on our side | ~2 weeks after first kymograph data |

---

## 5. Pending slots that strengthen this pitch *(status as of 2026-12-22)*

- **U6 two-temperature discriminator (docs/28):** model-prediction reproduction completed internally — sampling account retains ≈6.07× advantage at T₂ vs exactly 1× for the computation account, deterministic golden-hash run (`u6_discriminator/results.json`, ✅ within model class). The *external* measurement (adaptation speed in cells at two temperatures) is **PENDING** — it would convert a paper prediction into a measured number and pairs naturally with the same lab's temperature-controlled imaging.
- **Continual-learning challenge task (doc 15 Pilot A):** path-gated plasticity vs EWC/replay at equal offline budget, disconfirmation pre-registered. Compute-side; runs in parallel — relevant if your team also wants an ML benchmark arm.
- **Confidence-gated exploration (Pilot B):** the inverted gap–novelty relationship (r = −0.793 early work) tested externally as a hypothesis, not a law.
- **Timescale-ratio precision spec (Study 2 tolerance map):** if the same imaging platform can resolve characteristic timescales across *adjacent structural scales*, doc-17's designated measurement now carries a quantitative requirement: per-level log-ratio error must be ≤ ±0.28 (~±32% multiplicative) for top-level W1 failure probability to stay <5% at α₀=5 (simulation-derived; `falsification_studies/study2_alpha_sensitivity.py` → `results/falsification/study2_alpha_sensitivity/REPORT.md`). Whether deviations turn out common-mode or independent discriminates between two premise variants of scale invariance — see the docs 17 tolerance-spec addendum. Not a new ask on its own; it sharpens any multi-scale timescale data this lab already collects.

---

## 6. Evidence-status summary of every claim in this page
| Claim | Status |
|---|---|
| Eligibility trace travels + decays in the modeled lattice (peak moves one site/substep; mass decay) | ✅ verified numerically (`digital_maps.py`) — model class only |
| Path-gated plasticity bounds interference on near-disjoint routes (100% vs 30% retention — zero overlap by construction; marginal at intermediate ρ per Study 5, docs/43 §5) | ✅ controlled digital twin (mechanism level) |
| Traveling tag exists in real cells with these dynamics | 🧭 hypothesis — **this is the experiment** |
| "Struggle drives exploration" | ❌ falsified/inverted in early work (r = −0.793); carried as confidence-gauge hypothesis only |
| U6 discriminator: sampling vs computation differ ≈6× at T₂ | ✅ model prediction verified internally; external measurement pending |

*Nothing on this page claims to establish consciousness or drive-as-experience; the structural claims locate where persistent self-modeling can exist and how robustly it is.*
