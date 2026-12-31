# SCAD Beyond the Lattice, and Life as a Wax Record Player
### Substrate pluralism for 𝒰 — transport media that are similar-but-different to microtubules — and how early life may have built record-and-playback machines before there was anything like DNA

*Status: ADDITIVE speculative exploration. This document extends docs/20 (SCAD) into two directions the corpus has not yet committed to: (1) a substrate-pluralism reading of 𝒰 = Eval ∘ Sample ∘ Integrate, in which microtubules are one physical realization rather than the theory's privileged medium; and (2) an evolutionary account of record-and-playback as the founding function of biological memory machines. No postulate is upgraded, no theorem status changes, and every speculative claim below is flagged as a design hypothesis under the honest-status discipline of docs/32. Companion to docs/44 (cellular-scale memory: Stentor conditioning × GRN resetting), docs/08–09 (microtubule/MAP machinery), docs/31 (biosemiotics, Pattee's constraint), and docs/40 (Asgard archaea staging).*

---

## 0. Plain-language orientation (read this first)

Two questions, one document.

**Question 1 — is the microtubule load-bearing or incidental?** SCAD as written runs 𝒰 "on a microtubule lattice." But nothing in the algebra requires tubulin. What the theory actually needs from its transport medium are three functional properties: near-linear signal time vs body length, addressable paths (signals can be routed to specific places), and coupling of that path to both a sampling event and an evaluation readout. Many biological media have those properties — actin cables, action potentials, calcium waves, cytoplasmic streaming in plants, fungal hyphal flow, slime-mold networks — and bacteria run the same loop with no linear medium at all (a phosphorylation cascade plus motor-switching bias). This document calls that reading **substrate pluralism**: microtubules are one *realization* of the Integrate stage; what is theory-bearing is the functional signature.

**Question 2 — why does a control loop need a recorder at all?** Because Eval is *retrospective*. Scoring a candidate against its outcome requires holding "what I expected" somewhere physical long enough to compare it with "what happened." Every allocator is therefore already a record player: the eligibility trace of docs/20 N3 — $M_i \leftarrow \beta M_{i-1} - \nu M_i$ — is literally a wax-cylinder model, groove plus wear. This document pushes further back in time and asks what early life did *before* genetic archives existed: how do you build a record-and-playback machine out of nothing but persistent physical structure? The mechanical analogy (phonograph cylinder, stylus, groove, rotation rate, surface noise) turns out to map onto SCAD's machinery with unusual precision — including one genuine twist that separates biology from machines.

**The honest-status line.** Sections 1–3 are re-readings of established corpus material plus explicit hypotheses. Section 4 (the evolutionary ladder of recording media) and section 5 (early-life recorders) are **design hypotheses**, not results: they generate predictions but no simulation or external evidence backs them yet, except where a specific doc is cited as prior work.

---

## 1. What the Integrate stage actually requires — substrate pluralism

### 1.1 The functional signature, not the molecule

Strip docs/20 §4 down to what 𝒰's Integrate stage needs from its medium:

| Requirement | Why the loop needs it | Microtubule realization |
|:---|:---|:---|
| **R1 — near-linear transport time** | $\tau_{\text{int}} \propto L/v$, not $L^2/D$; this is the ~10⁴ diffusion-wall escape that makes nesting possible (docs/20 §1) | cargo translocation at ~1 µm/s along a polar wire |
| **R2 — addressable paths** | Eval must grade *this* candidate against *that* outcome; learning needs to land where the signal went (N3 eligibility traces are path-propagating) | lattice as a wired topology with MAP-gated branch selection |
| **R3 — coupling to Sample and Eval** | one noisy event generates the candidate; the readout grades it retrospectively | stochastic tubulin events + Ca²⁺/kinase readouts at the terminal field |

A medium that satisfies R1–R3 hosts 𝒰. A medium that fails R1 (pure diffusion) cannot host a *scaled* loop — it is still present in every cell as the p_C background floor, but it caps size. This is why the theory keeps three transport type tags as **stages**, not alternatives: real media are composites.

### 1.2 The inventory of candidate media (what biology actually runs 𝒰 on)

Order-of-magnitude literature values; $\tau_{\text{loop}} = 2L/v + t_s$ with $t_s \approx 1$ ms for the linear/advection regimes, and $\tau_{\text{diff}} = L^2/2D$ for passive transport. Numbers are my back-of-envelope computations from typical reported values — treat them as scale checks, not measurements.

| Medium | Regime | v or D | τ_loop at L=10 µm (cell) | L=100 µm | L=1 mm | Verdict for 𝒰 |
|:---|:---|:---|:---|:---|:---|:---|
| Microtubule cargo (kinesin/dynein) | linear | ~1 µm/s | ~20 s | ~200 s | ~34 min | canonical Integrate wire |
| Axonal action potential | regenerative linear | 1–120 m/s | ~ms, L-independent within a segment | same | same | fastest R1 medium known; why neurons nest well (docs/20 §1) |
| Ca²⁺ excitation waves (physarum, muscle, plants) | wavefront advection | 0.1–1 mm/s | ~70 ms | ~0.7 s | ~7 s | network-scale Integrate; shared-medium coupling across cells |
| Cytoplasmic streaming (large plant/animal cells) | advective | 10–50 µm/s | ~0.7 s | ~7 s | ~67 s | plausible Integrate in long cells; turgor-coupled |
| Fungal hyphal cytoplasmic flow | pressure-driven through septal pores | ~2 µm/s | ~10 s | ~100 s | ~17 min | slow but R2-addressable (pores = gates); supports whole-mycelium coupling |
| Bacterial internal signaling (CheY-P etc.) | **diffusion inside a 1–5 µm cell** | D ~ 10–300 µm²/s | seconds-scale, L is tiny | n/a | n/a | the counterexample: no linear medium needed at cellular scale — see §1.4 |
| Passive cytosolic diffusion (p_C) | diffusive floor | D ~ 10–300 µm²/s | 5 s / 1 s / 0.2 s at L=10 µm for D=10/50/300 | — | hours-scale at mm | background stage only; hits the wall by construction |
| Chromatin state (methylation, histone marks) | slow chemical record | — | minutes–hours per mark | days across divisions | generations | not a transport medium: it is a **record** medium (§3)

Two observations fall out of the table:

1. **The α envelope is medium-specific.** Since $\tau_{\text{loop}} \propto L/v$, every medium carries its own maximum body size before W1 (the loop-stops wall, docs/20 §W-table) binds for a given environment timescale. A mycelium can afford slow flow because hyphal environments change on hour scales; a neuron cannot, and instead buys speed with regenerative waves rather than raw v.
2. **Fast media decouple from L.** Regenerative/excitation-wave transport (action potentials, Ca waves) has $\tau_{\text{int}}$ essentially constant in L over physiological ranges — the strongest possible form of R1. This is a *prediction hook*: nesting quality should be highest where wave-based rather than advection-based integration dominates at the level boundary.

### 1.3 Actin, turgor, and the media SCAD has under-used

- **Actin–myosin cables** satisfy R1 (0.5–2 µm/s myosin-X-like transport; treadmilling itself is a conveyor) and are the dominant medium in motile cells, filopodia, and plant polarity. If substrate pluralism is right, actin-based Integrate should show the same eligibility-trace phenomenology as tubulin — a testable convergence (do MAP-analog trace dynamics appear on actin cables? docs/08–09 machinery read across).
- **Plant hydraulic loops** are SCAD-relevant in a different way: xylem transport is *passive and quadratic-cost-free at the organism level* because water under tension moves en masse, while turgor-driven motion (Mimosa, Dionaea) adds an excitation layer. A plant is arguably 𝒰 run on two media at once — slow chemical record (hormones, methylation; docs/27 voltinism work) and fast hydraulic/electrical transport — with the W3 "plant" wall doing developmental timing.
- **Slime mold networks** (Physarum; already in-corpus via cs2_physarum_allocation) are the cleanest case of a *shared* medium: oscillatory Ca waves couple hundreds of cells into one allocator whose Integrate stage is network-wide. SCAD+ nesting (docs/21) predicts its per-level α should sit near 1 across the whole tube — measurable.

### 1.4 The honest counterexample: bacteria

Bacteria run 𝒰 with **no linear transport medium at all**: CheY-P diffuses over ~1–5 µm in seconds, and the "sampling" stage is motor bias (run vs tumble) rather than a lattice event. Two readings are possible, and this document does not pretend to choose:

- *Pluralist reading:* R1 matters only when L exceeds the diffusion horizon; below it, p_C suffices and α is bought by keeping L small. Bacteria are the proof that 𝒰's substrate requirement is conditional on scale.
- *Skeptical reading (against this doc):* if bacteria work without a wire, then R1–R3 may be over-specified for cellular scale generally, and "substrate pluralism" is just an excuse to avoid committing. The falsifiable difference: the pluralist predicts medium-specific W1 ceilings that vanish below ~10 µm; the skeptic predicts no measurable substrate effect anywhere at cellular scale.

### 1.5 Beyond life (flagged as analogy, not claim)

The user-facing extension — "systems" in general — admits markets, cities, and economies: allocation under scarcity, sampled candidate policies, retrospective scoring against outcomes that push back, with transport media of prices, cables, and language instead of lattices. SCAD's nesting algebra (α_n = α₀ given P3) is scale-free enough to *ask* whether such systems show the same per-level timescale self-similarity. This document deliberately stops there: social-system claims are outside the biological corpus and would need their own status discipline before joining docs/20.

---

## 2. Record-and-playback is not storage — it is retrospective evaluation's precondition

The standard story treats memory as *storage for later retrieval*. SCAD forces a different reading, and it matters for the evolutionary question:

- Eval grades a candidate **after** the outcome exists (docs/20 §1: "evaluate that candidate retrospectively"). Retrospective comparison requires two things held simultaneously in physical state: what was expected/predicted, and what happened. The gap between them is ΔI (U5's information bonus).
- Therefore a control loop without any persistent trace cannot evaluate — it can only react. **The first memory machine was not built to remember; it was built so that scoring could happen at all.**
- Under this reading, N3's eligibility trace $M_i \leftarrow \beta M_{i-1} - \nu M_i$ is already a complete mechanical model of a recording device:

| Phonograph part | SCAD counterpart |
|:---|:---|
| wax cylinder (persistent medium) | any slowly-decaying physical state that can hold a trace |
| groove trajectory (what was written) | the pathway tag M_i — where the signal actually went |
| stylus tracing back over it (playback) | readout of M_i gating plasticity at the path just used |
| rotation rate (the clock) | τ_loop / α budget: how many writes fit per environment change |
| surface noise & wear | ε_floor, SNR — trace fidelity floor; ν is controlled decay = engineered "wear" |
| fade-in of old grooves | β hand-off and ν fade — recency weighting without unbounded storage |

The twist that separates biology from machines: **a wax cylinder plays back blindly.** A phonograph replays a groove whether or not the world still matches it. Biological playback is *re-scored every cycle* — the trace does not command; it gates where Eval may update (N6's path-gated plasticity). Playback without re-evaluation would be exactly the rigidity Theorem III's tension theorem says noise prevents. This is why SCAD should say "record-and-rescore," not "store-and-retrieve" — and why the evolutionary story below ends with playback machinery, never storage alone.

---

## 3. The ladder of recording media: how early life could have built record players

**Design hypothesis.** Recording technology in evolution climbed a ladder from purely structural persistence to chemical archives with dedicated readout machines. Each rung is defined by three properties — *duration* (how long a write survives), *fidelity* (noise floor ε_floor vs the signal it must carry), and *cost of playback machinery* (does reading require evolving new hardware?).

### Rung 0 — Structure as implicit record (pre-life / protocell)
No dynamics-level "write" exists yet, but persistent physical structure records without any recorder: autocatalytic sets persist because they are self-consistent (a fixed point is a record of its own formation); coacervate/vesicle geometry encodes compartment identity; and — the striking environmental case — **hydrothermal vent chimney mineral stratigraphy literally layers ocean chemistry into solid form**: precipitate banding is a physical record of fluid state, readable later by anyone with mass spectrometry. The rock was a wax cylinder before anything played it back.
- *SCAD relevance:* R0 shows records can be **passive** — the environment writes itself into matter without an allocator doing the writing. What turns passive structure into active recording is only the arrival of Eval: something must later compare readout against expectation.

### Rung 1 — Transient traces (eligibility, seconds)
The first *active* recorder is N3's trace: a fading highlighter on recently-used pathways ($\nu$ sets duration; docs/20 §4). Duration ~0.1–1 s at cellular loop rates. Fidelity is irrelevant here because the only consumer is same-cycle or next-cycle Eval — surface noise above ε_floor does not matter when playback happens within milliseconds.
- *Why first:* it requires no new hardware beyond a decay constant — every dynamical system with memory of recent input already has one. Evolution's cheapest recorder was probably free: any slow variable is a trace.

### Rung 2 — Physical latches (minutes–hours)
Covalent modification converts a fading trace into a switchable state: phosphorylation cascades, CaMKII autophosphorylation (a molecular self-sustaining latch), G-protein cycling. These are Pattee-style constraints (§3 of docs/31): material states that are physically governed yet semiotically open — the medium can be *read* as meaning only by downstream machinery that evolved to interpret it.
- *Distinguishing property:* latches are **bistable** — they hold between writes, and erasure costs energy. This is the first rung where "wear" (erasure) becomes a selectable trait: a latch you cannot reset is a ratchet; a latch you can is plasticity.

### Rung 3 — Template records (self-replicating patterns)
Prion conformations, amyloid seeds, and RNA-based self-organization introduce something new: the record **copies itself**. A template record decouples fidelity from energy — replication is cheap once machinery exists — but couples it to a fatal constraint: errors compound. This rung is where *mutation* enters as noise on the groove, i.e., where evolution's own recording device starts degrading its playback.

### Rung 4 — Chemical archive with dedicated playback machines (the DNA solution)
The genome-plus-expression apparatus is the mature record player, and the mechanical analogy is exact:

| Phonograph | Genetic system |
|:---|:---|
| groove on cylinder | nucleotide sequence / methylation pattern |
| stylus tracing grooves | transcription machinery reading a template strand |
| turntable rotation (clock) | cell-cycle / developmental clock gating expression |
| playback re-scored by the listener | epigenetic marks read *against current metabolic state* and scored — chromatin remodeling is Eval on the archive itself |

The deep point: **translation is literally playback.** mRNA is a groove, tRNA is the stylus carrying an interpretant (anticodon = reading convention), the ribosome is the turntable, and codon recognition is stylus-groove contact. Code duality (docs/31) is exactly the property that makes this more than mechanical: one physical pattern (a sequence) supports multiple readings depending on which machinery touches it — a groove can be played by different styli with different meanings.

### 3.5 The early-life question, asked honestly

Before Rung 4 existed there was no archive — so what did record-and-playback look like for the first allocators? Candidate designs (all flagged as hypotheses):
1. **Metabolic flux patterns as records.** An autocatalytic network's steady state *is* a memory of its history: which reactions ran, in what order, is encoded in which intermediates persist. Playback = the same flux pattern re-constraining new inputs. No readout hardware needed; "playback" is automatic because dynamics replay through structure.
2. **Compartment geometry as record.** Membrane curvature, domain partitioning, and surface-pattern instabilities are persistent physical states that bias future reactions — a positional record readable by diffusion-limited encounters.
3. **Environmental stratigraphy internalized.** If vent chemistry layers into minerals (R0), protocells could inherit *pre-written* structure: the first "memories" may have been geological, read by descendants of whatever survived in favorable strata. Selection then does the playback-scoring automatically — survivors are those whose inherited structure still fits.
4. **Morphogenetic priming without sequence.** Stress-response memory (plant vernalization; docs/27's voltinism line) is a modern existence proof that Rung 2–3 records can guide development with no genome rewrite — evidence the early rungs were functional, not vestigial.

The falsifiable core of this section: **each rung should still leave fingerprints.** Rung-1 traces predict short-lived path-gated plasticity in organisms lacking any known latch; Rung-2 latches predict bistability with measurable reset kinetics; template records (Rung 3) predict heritable-but-error-prone states with characteristic error rates. docs/44's Stentor and GRN-resetting results are the current best probes of exactly this: a single cell forming *and erasing* associative memory without synapses is Rung-1/Rung-2 behavior in vivo.

---

## 4. Falsifiable predictions generated by this document

*Status discipline: all five are registered with glyphs in [docs/45 — bookkeeping](docs/45_bookkeeping.md) (SP-family section); verdicts live in [docs/37](docs/37_external_evidence_log.md). SP-2 has had its first probe executed (Study 15, INCONCLUSIVE-SAMPLE); the rest are untested.*

| # | Prediction | Test |
|:---|:---|:---|
| **SP-1 (medium-specific W1)** | Slowing the Integrate medium (MT destabilizer, Ca-wave blocker) should bind at W1 *before* quality effects appear; the ceiling L_max(v) is medium-specific and vanishes below ~10 µm where p_C suffices | dose-response of behavioral/physiological loop failure vs transport speed across taxa |
| **SP-2 (record duration ↔ α budget)** — *probe executed Dec 2026* | Trace fade rate ν should scale so record duration τ_rec ≈ a fixed multiple of the level's environment timescale: $\nu \approx c/\tau_{env}$ with small spread in c across levels and taxa. Measured plasticity time constants that ignore τ_env falsify it | compare measured synaptic/epigenetic decay constants against field-measured τ_env per species (extends docs/35 data opportunities). **Study 15 verdict: INCONCLUSIVE-SAMPLE** — n=5 defensible pairs < frozen bar of 6; directional signal ρ=+0.46 is CIRCULARITY-DEPENDENT (flips to −0.11 excluding the tuned vernalization row); 96% sign-flip under ±1-decade jitter. Structural finding: SP-2 inherits P3's τ_env measurement bottleneck — re-run after docs/46 WS-B anchors land ([report](results/falsification/study15_sp2_record_duration_probe/REPORT.md), [ledger Entry 13](docs/37_external_evidence_log.md)) |
| **SP-3 (wave-decoupling)** | Levels whose boundary transport is regenerative-wave-based should show weaker L-dependence of tracking quality than advection-based levels at matched α — i.e., nesting tolerance scales with wave fraction, not raw speed | cross-species comparison of τ_loop(L) slopes in nested hierarchies |
| **SP-4 (groove wear)** — *simulated Dec 2026* | Repeated use of a path should *reduce* subsequent write fidelity on that path faster than uniform decay predicts (use-dependent saturation = physical wear analog), and this saturation — not global capacity — should set the interference bound N6 invokes | partial-overlap retention experiments, which docs/20 already flags as unresolved. **Study 17 verdict: NOT-SUPPORTED at mechanism level** — all three frozen signatures fail in a digital_maps lattice with cumulative-use gain attenuation; retention ≈1.0 across the full ρ×nA grid means wear adds nothing beyond geometric overlap here. Weaker signals recorded without verdict weight (fidelity cap under wear; retraining cost at moderate κ). **Rescue attempted and failed** (Study 18, Dec 2026): trace-deposition wear ψ(U)=1/(1+κ_wear·U) tested on Study 5's empirical ρ grid with its localized config copied — max |Δretention vs control| = 0.008 ≪ margin 0.10; no use-dependent interference signal exists to detect in either κ arm. Frozen-rule verdict INVALID-INSTRUMENTATION with documented erratum (the reproduction gate demanded a pattern Study 5's own F1 falsifier contradicted). **SP-4 closed as mechanism-level hypothesis** — two functional forms × two harnesses all null; reopening requires empirical retention-vs-overlap data or a non-monotonic fatigue channel ([Study 17 report](results/falsification/study17_sp4_groove_wear/REPORT.md), [Study 18 report](results/falsification/study18_sp4_rescue_trace_wear/REPORT.md), [ledger Entries 15–16](docs/37_external_evidence_log.md)) |
| **SP-5 (playback is re-scored)** | Traces whose readout is *uncoupled* from Eval (e.g., artificially stabilized marks that cannot be erased) should produce rigid behavior and empty basins — Theorem III's tension made physical: erasability is part of the recorder, not a bug | optogenetic/chemical lock-in experiments on plasticity substrates |

---

## 5. What this document does *not* change

- No postulate (P1–P5) is upgraded; substrate pluralism is an interpretive extension of §4 of docs/20, not a new premise.
- The p_B/p_A/p_C type-tag discipline holds: nothing here introduces optimization coordinates over media. Media are *realizations*, and choosing among them is never an argmax — it is what evolution already did under W1–W4 constraints.
- Sections 3 and 5's early-life material remains at design-hypothesis status; the ladder should be read as a set of well-posed questions with fingerprints, not a history. The corpus rule from docs/32 applies: speculation earns attention only by stating what would kill it — hence §4.

**One-sentence summary.** Microtubules are one groove among many; what SCAD has always been about is the machine that writes grooves and then plays them back *against a world that pushes back* — and every living thing, from vent-chemistry strata to Stentor to your hippocampus, is still running that same record-and-rescore loop it started with.

---

## 6. Addendum (Dec 2026): Nicole King's rosette system — a worked example of §1–§3 together

The corpus has been abstract on media and rungs; the choanoflagellate work gives concrete instances of both at once. *Salpingoeca rosetta* forms multicellular rosettes through serial division without abscission, triggered by environmental chemistry — a facultative developmental program read off an external record.

**6.1 Substrate pluralism in the wild.** The Colgren & Burkhardt study (*Science Advances*, Jan 2025; Bergen lab, **not** King's) imaged RGECO1 calcium dynamics in live rosettes and chains: spontaneous transients depend on extracellular Ca²⁺ entry through voltage-gated channels (ablated by Gd³⁺/Ca-free media, reduced by verapamil); depolarizing K⁺ or electric-field pulses synchronize the whole field; and critically, **chains show predominantly asynchronous events while rosettes show synchronous ones**, with coordinated ciliary arrest coupled to colony-wide contraction. Read against §1: cytoplasmic bridges are R2-addressable paths, Ca²⁺ transients are a wave/advection-class medium satisfying R1 at colony scale, and the chain→rosette contrast is a natural experiment in how *structure* (bridge persistence) gates coupling quality — exactly the nesting-quality question SP-3 poses. This is substrate pluralism with evidence rather than inventory.

**6.2 Cross-kingdom record-and-playback.** King's lab showed rosette induction runs on bacterial lipids: RIF-1, a sulfonolipid from *Algoriphagus machipongonensis* (Nature 2012), plus two further structurally divergent classes that activate, synergize with, or inhibit the response (PNAS 2016); red-algal polysaccharides (*Porphyra umbilicalis*) also induce rosettes (Current Biology, Aug 2025). The bacterium writes its own ecological state into a diffusible molecule; the choanoflagellate *reads it back* and replays a developmental program. This is §3's Rung-1→Rung-4 handoff made literal: no genome rewrite occurs — an environmental record triggers playback of a stored morphogenetic routine, and the combinatorial lipid logic (activator/synergist/inhibitor) is early evidence that such records are *interpreted against context*, not read blindly (§2's re-scoring twist applies to decoding too).

**6.3 The ECM as record-becomes-constraint.** Rosetteless (Rtls), the first known gene required for choanoflagellate multicellular development (eLife 2015, forward genetics), is secreted into the ECM core at rosette centers; rosette size/shape is set by adhesion to this self-secreted matrix (Larson et al. 2020). The transient developmental decision thus lands in persistent physical structure — a Rung-2→Rung-3 transition where the record becomes the constraint that shapes playback geometry. And Combredet et al. (*Cell Reports*, Oct 2025) show Hippo-pathway homologs (Warts/Yorkie) regulate rosette size *via quantity of secreted ECM* — a closed loop in which signaling sets how much record is written and the record feeds back on cell–cell geometry: Eval running on the recorder itself, §4 Rung-2's "erasure costs energy" made measurable.

**6.4 Status discipline.** All three readings are interpretive extensions of published results; none upgrades a postulate. Two honest caveats: (i) rosette formation is partly a laboratory-facultative response under nutrient-rich co-culture — natural-history prevalence is unresolved, so the evolutionary weight of "early life played back environmental records" rests on inference from choanoflagellate proximity to animals plus generality across inducing molecules, not direct observation of early multicellular lineages; (ii) the M. brevicollis-era claim that cadherin/kinase families are animal-specific has been substantially complicated by later eukaryotic-genome work — King's own framing is toolkit-before-function, and this doc keeps that discipline: the *machinery* for §1 media and §3 records exists in choanoflagellates; whether early animals used rosette-style playback specifically remains a hypothesis.


### 6.5 Extracted parameter inventory (Dec 2026 literature sweep)

Machine-readable copy: [`scad_data_search/king_rosette_params.yaml`](../scad_data_search/king_rosette_params.yaml). Values below were read from open-access full texts or abstracts; anything marked ⚠ is figure/supplement-level and was **not** extracted (needs supplementary access) — do not cite numbers for those without pulling the supplement. Two predictions are generated from this inventory: **SP-6** (structure-gated coupling, a within-system probe of SP-3) and **SP-7** (bounded dynamic range + record quantity ↔ structure), registered in [docs/45](docs/45_bookkeeping.md).

**A. Signal chemistry — the environmental record itself (King lab)**

| Parameter | Value | Source |
|:---|:---|:---|
| RIF-1 potency | rosette induction at ~femtomolar (~10⁻¹⁵ M) | Alegado et al., eLife 2012 (10.7554/eLife.00013) |
| Response dynamic range | ≥9 orders of magnitude; response to ≤10⁻¹⁷ M | same |
| Inducer specificity | all 15 *Algoriphagus* spp. positive; non-Bacteroidetes mostly negative (~40 species screened, Table 1) — phylogenetically clustered readout | same |
| Combinatorial logic | three lipid classes act as activator + synergist(s) + inhibitor; RIFs alone suffice but yield size-restricted rosettes → **size scales with synergy** | Machidon et al., PNAS 2016 (10.1073/pnas.1605015113) |
| Inhibitor class | IOR-1 sulfonolipids inhibit RIF activity dose-dependently (synthesis: JACS 2016; Angew Chem 2022) — competitive-shift logic is testable | ⚠ exact IC₅₀/shift magnitudes not extracted |
| Cross-kingdom convergence | red-algal polysaccharide (*Porphyra umbilicalis*) also induces rosettes | *Current Biology*, Aug 2025 (S096098222500819X); ⚠ inducing concentration not extracted |

**B. Signaling dynamics — the Integrate medium in action (Colgren & Burkhardt, Sci Adv Jan 2025; Bergen lab)**

| Parameter | Value | Use |
|:---|:---|:---|
| Spontaneous Ca²⁺ event rate | 0.027 events/min/cell (bacteria-depleted) vs 0.356 (high bacteria) → **~13× prey-density modulation** | τ_env sensitivity of the loop; SP-2-style pairing |
| VGCC dependence | ablated by Ca-free media / Gd³⁺ 5 µM; verapamil 10 µM reduces but does not abolish → mixed channel populations | medium identification for §1.2 table (Ca-wave class) |
| Depolarization triggers | K⁺ 25 mM perfusion; electric-field pulses 10 V / 50 V synchronize the field | controlled-sample analog of SP-3's matched-α comparison |
| Single-cell event kinetics | rise→peak ~1000 ms, plateau ~400 ms, decay ~2500 ms (~3.9 s total); ciliary arrest begins 600–900 ms after Ca²⁺ rise (full arrest ~600 ms); apical-basal contraction starts ~500 ms post-arrest onset, lasts 2000–3000 ms; events ≤8 s | τ_loop candidate at colony scale; event-duration distribution for trace-fade analogs |
| Ca²⁺→arrest latency (high-speed) | cytosolic rise precedes flagellar arrest by **30–60 ms** — tension with the 600–900 ms figure above (different event classes/definitions); flagged unresolved, do not average | propagation-delay upper bound |
| Event vocabulary | kShape clustering → 6 transient classes; clusters 4 & 5 VGCC-dependent and enriched at high bacteria | discrete signal alphabet — code-duality read-across to docs/31 |
| **Colony synchrony fractions** | rosettes: full-sync **62.9%**, partial-sync 33.6%, rapid (<3 s) async only **3.5%**; chains: async **77.9%**, partial 8.9%, full-sync **13.3%** | the core SP-6 datum — structure-gated coupling at matched cell biology |
| Inter-cell propagation | in rosettes, signal rises in cell 1 before cells 2–3; all visible flagella arrest within **60–90 ms** of first rise (no distance calibration) | upper bound on inter-cell coupling delay |

**C. Developmental feedback — Eval on the recorder (Combredet et al., Cell Reports 2025, Institut Pasteur)**

| Parameter | Value | Use |
|:---|:---|:---|
| Hippo-pathway loss of function | *warts*-KO rosettes **consistently larger** than WT; *yorkie*/*hippo* KOs also affect development | record-quantity feedback loop (§6.3) |
| Mechanism | Warts/Yorkie regulate ECM genes incl. *couscous* (RNA-seq) → signaling sets quantity of secreted ECM | SP-7(b): secretion dose ↔ equilibrium rosette size |
| Method note | selection-based knockout now works in *S. rosetta*; rtls/couscous/jumble KOs reproduce known phenotypes | future experiments are feasible, not hypothetical |

**D. Not extracted (⚠ figure/supplement-level — required before any SP-6/SP-7 run reaches its sample bar)**
1. RIF-1 dose-response curve values / strain-to-strain threshold spread (needed for SP-7a's reproducibility band).
2. IOR-1A inhibition constants and competitive-shift magnitudes.
3. Red-algal polysaccharide inducing concentrations.
4. *warts*-KO rosette diameter distributions (µm) + ECM secretion quantification curves (needed for SP-7b's dose-response fit).
5. Direct bridge-permeability measurements (ion flux across cytoplasmic bridges) — the missing link between "synchrony observed" and "medium characterized."
