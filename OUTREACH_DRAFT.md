# Outreach Drafts for P3 Validation
### Three emails to send this week, plus one literature-based analysis plan

---

## Email 1: Simon Laughlin / Marcus Ito (Fly Visual System Timescales)

**Subject:** Question about cortical timescale hierarchies — could your fly data help test a structural theory?

Dear Prof. [Name],

I'm a solo researcher working on a formal theory of how biological intelligence scales across hierarchical levels. The core postulate (P3) is that each level's environment changes on exactly k× the timescale of its own integration loop — i.e., processing speed and environmental dynamics co-scale across nesting depths so tracking quality is preserved from cell to organism.

This makes a sharp, falsifiable prediction: if you measure characteristic integration timescales at adjacent levels in any biological hierarchy (cortical areas, cerebellar microcomplexes→lobules, or even fly visual pathways), the ratio m_i = τ_env,i / τ_loop,i should be ≈1 across levels. Systematic departure from 1 would mean nesting doesn't preserve tracking quality.

Your work on [specific paper about fly visual system timing/integration windows] measures exactly this kind of quantity in a well-characterized hierarchical system. I'm trying to estimate whether biology plausibly satisfies P3 before investing in new measurement infrastructure. Two specific questions:

1. Do you have published or unpublished data characterizing integration timescales at multiple levels of the fly visual pathway (e.g., photoreceptor → lamina monopolar cell → T4/T5 → lobula plate tangential cells)? Even rough estimates would help.
2. Has anyone in your group looked at whether these timescales co-scale systematically, or does each level have its own characteristic window independent of neighbors?

I've done a preliminary literature search (see attached summary) and found strong evidence for hierarchical ordering of intrinsic timescales in mammalian cortex (Murray et al. 2014 Nat Neurosci: ~50ms sensory → ~350ms prefrontal; Gao/Honey ACW studies showing similar gradients). We have since run our own first anchor-table pass from published timescales spanning yeast cell → insect individual → colony (Study 7; verdict INCONCLUSIVE-TOLERANCE-MAP — one pair shows a 4.5× mismatch on mixed-provenance anchors, and the measurement now has a quantitative spec: adjacent-level ratios must resolve better than ~2× to be meaningful). So this is not an open-ended ask: we need published or unpublished τ_env estimates paired with intrinsic timescales at matched levels — even rough values would move P3 from "unverified premise" toward measured.

If this line of inquiry sounds interesting but not your area, I'd genuinely appreciate a pointer to someone who studies hierarchical timescale organization in any neural system. Even "no, that's not how our data looks" would be enormously valuable — it tells me whether my premise survives contact with real biology before I build measurement tools for it.

Thank you for considering this.

[Your name]
[Affiliation / one-line description of project]

---

## Email 2: Ralf Jung / Mark Walker (Cerebellar Microcomplexes)

**Subject:** Testing whether cerebellar hierarchical levels exhibit self-similar processing timescales

Dear Dr. [Name],

I'm developing a structural theory predicting that biological hierarchies preserve tracking quality across scales because each level's integration loop time co-scales with its environment's characteristic timescale (postulate P3). This makes concrete predictions about measurable quantities: the ratio of environmental-change-timescale to loop-integration-timescale should be ≈1 at every adjacent pair of levels.

The cerebellum seems like an ideal test case for this prediction. You've characterized microcomplexes as candidate hierarchical units with defined input-output relationships and potentially measurable loop timescales. Specifically:

- If granule cell → Purkinje cell → deep nucleus represents distinct processing levels, do their characteristic integration windows differ by a consistent multiplicative factor?
- Is there published data on the temporal response properties (latency, integration window, spike-count autocorrelation decay) at each level that could be used to estimate τ_env / τ_loop ratios?

I've found strong evidence for hierarchical timescale ordering in cortical systems but want to check whether cerebellar architecture — which has more explicit modular hierarchy than cortex — shows the same pattern or something different. A "yes" here would strongly support P3; a clean "no" (e.g., all levels run at similar speeds despite anatomical nesting) would be equally informative and might suggest my definition of "level" needs refinement.

Would you be willing to share any relevant data or point me toward colleagues who've measured cerebellar timescales quantitatively?

Thank you,
[Your name]

---

## Email 3: Christof Koch / Giulio Tononi (Integrated Information Theory)

**Subject:** Structural question about scale-invariant causal structure in IIT-compatible systems

Dear Prof. [Name],

I'm working on a theory that proposes biological intelligence scales because cells run budget-constrained local evaluation loops nested across levels with self-similar timescales. The formalization identifies three necessary ingredients for adaptive allocation at scale: retrospective scoring against outcomes, path-dependent credit assignment via decaying eligibility traces, and shared-timescale structure enabling quality preservation across nesting depths.

Your Integrated Information Theory also cares deeply about what makes systems causally integrated across scales rather than just spatially extended. I'm wondering if you see a connection between:
1. Your notion of φ (integrated information) being maximized at specific spatiotemporal grain sizes, and
2. My postulate that tracking quality is preserved only when each level's loop time matches its environment's timescale within ~20% per level (docs/17 gives quantitative tolerance specs).

Specifically: does IIT predict anything about *timescale* relationships between subsystems at different levels of a hierarchy, or is φ primarily concerned with spatial/causal structure regardless of temporal scaling?

I ask because if both frameworks converge on similar constraints from independent directions, that strengthens confidence in the structural claims. If they diverge cleanly, understanding why would sharpen my own theory's boundaries.

My work is open-access and pre-registered; happy to share relevant docs if useful. The honest status: P3 (self-similar timescales) is currently an unverified empirical premise — I'm actively trying to determine whether biology satisfies it before building further on top of it.

Best regards,
[Your name]

---

## Quantitative Targets from Study 7b (Dec 2026) — what to ask for, with numbers

Study 7b ([results](results/falsification/study7b_provenance_sensitivity/REPORT.md)) inverted Study 7's frozen tolerance rules into numeric measurement asks. These replace the qualitative phrasing in Emails 1–3 wherever a target applies:

| Anchor | Currently assumed | Resolves P3 pair if measured in window | Past ~2× tolerance when |
| :-- | --: | :-- | :-- |
| L0→L1 · insect individual τ_loop (foraging trip / learning cycle) | 2 h | **≈6.7–11.7 h** | below ≈2.5 h |
| L1→L2 · insect individual τ_loop | 2 h | ≈1.8–3.2 h | below ≈0.7 h or above ≈8.6 h |
| L1→L2 · colony decision-making τ_loop (recruitment consensus / brood cycle) | 72 h | **≈47–81 h — current assumption already inside the window** | below ≈17 h or above ≈220 h |

How these map onto the emails:
- **Emails 1–3 (neural hierarchies):** unchanged in substance, but when a responder offers per-area integration windows, ask for them *paired with* environmental-change timescales at matched levels — Study 7b showed ASSUMED entries carry most of the anchor-table uncertainty, so an unpaired τ_loop alone cannot move any verdict.
- **Emails 1–3 do NOT cover L1/L2** (those are insect-individual and colony scales). That gap is filled by Email 4 below — honeybee/foraging-ecology labs own exactly these quantities via the docs/35 §2.1 literature families (trip-scale reward-memory persistence, site fidelity, recruitment consensus).

---

## Email 4: Insect foraging / colony-decision timescales (NEW — targets Study 7b's L1/L2 asks)

**Subject:** Two timescales that would settle a structural theory of biological scaling — nectar-trip learning loops and colony decision-making rates

Dear Dr. [Name],

I'm testing whether biological hierarchies preserve tracking quality across nesting levels because each level's environment changes on exactly the timescale its own integration loop can track (postulate P3). My first cross-scale anchor table found one pair — yeast single-cell metabolic loop → insect individual foraging/learning cycle — with a 4.5× mismatch, but it rests partly on an *assumed* value: I currently assume an insect individual learning/tracking loop of ~2 h (trip scale + reward-memory persistence literature).

That assumption is now the bottleneck, and Study 7b turned it into a number: if your work or collaborators have measured how long an individual insect's tracking/learning cycle actually runs — e.g., nectar-trip-to-reward-association windows, reversal-learning trial cadence, site-fidelity revisit intervals — then:

1. **If the true value lands in Study 7b's resolution window (≈6.7–11.7 h)**, that anchor pair settles within my ~2× tolerance and P3 survives its first cross-scale test.
2. **If it's below ≈2.5 h**, the pair fails beyond my falsifier threshold, and I'd want to know what timescale structure your system actually shows instead — a clean "no" reshapes the theory as much as a "yes."

A second quantity matters equally: colony-level decision-making rate (recruitment consensus time, brood-need cycle). My assumption (~72 h) already sits inside its tolerance window (47–81 h), so I'm mostly asking whether published values confirm or displace it.

Would any of these be measurable from your existing data, or is there a lab in this space whose measurements land closest? Even rough order-of-magnitude values would help — the analysis pipeline ([results](results/falsification/study7b_provenance_sensitivity/REPORT.md)) consumes them directly.

Thank you,
[Your name]

---

## Literature-Based First-Pass Estimate (Option A)

### What the existing literature says about hierarchical timescales

**Key finding from Murray et al. 2014 (Nat Neurosci, PMC4241138):**
- Measured spike-count autocorrelation decay across 7 macaque cortical areas spanning visual-prefrontal hierarchy + somatosensory hierarchy
- Intrinsic timescales range **~50 ms (sensory) to ~350 ms (prefrontal/ACC)** — roughly a **7× ratio** across the full hierarchy
- Hierarchical ordering present in both visual and somatosensory systems with Spearman rs = 0.89–0.97 against anatomical projection hierarchy
- Timescales cannot be explained by firing rate differences alone
- Autocorrelation offset correlates with intrinsic timescale (slope m ≈ 0.8 kHz), suggesting longer-timescale contributions persist beyond the measured window

**From Zeraati et al. 2024 review (arXiv:2409.02684):**
- Confirms hierarchical increase in timescales across modalities (spiking, LFP, ECoG, fMRI) and species
- BUT notes absolute values differ by orders of magnitude between modalities due to biophysical vs measurement-process constraints
- Spiking: tens-to-hundreds ms; LFP/ECoG: ~10× faster than spiking in same region (suggests different underlying processes dominate); fMRI BOLD: seconds-scale
- **Critical caveat:** intrinsic and response timescales are NOT correlated within single neurons despite both increasing along hierarchy — suggests distinct mechanisms

**From PNAS 2415695121 (Dec 2024):**
- Reports spatial AND temporal integration windows systematically increase along anatomical hierarchy
- Both electrophysiological and BOLD studies identify similar hierarchical gradients

### Can I estimate m_i from these numbers?

**Partially.** The Murray data gives me τ_loop proxies (intrinsic timescales per area). But P3 requires comparing:
- r_i = loop-time ratio between level i and i−1 (how much slower each level integrates)
- s_i = environment-timescale ratio between level i and i−1 (how fast the world looks from that level)

The literature measures τ_intrinsic per area but **does not measure τ_env per level**. Environmental timescales depend on task, stimulus statistics, and behavioral context — they're not a fixed property of a brain region.

**Rough estimate attempt using Murray data as proxy:**
- If we treat adjacent cortical areas as "levels" (V1 → MT → LIP → LPFC → ACC):
  - Approximate τ values: V1/S1 ~50ms, MT ~80ms, LIP ~120ms, LPFC ~200ms, ACC ~350ms
  - Per-level ratios r_i ≈ {1.6, 1.5, 1.7, 1.75} — roughly consistent but not exactly uniform k
  - Geometric mean ratio across 4 transitions: (1.6×1.5×1.7×1.75)^(1/4) ≈ **1.6**
- This means α drifts by factor ~1.6 per level if environments don't slow correspondingly
- Over 5 levels: cumulative drift could reach 1.6^4 ≈ 6.5× — enough to push α below 1 from baseline of 3–5 unless s_i compensates

**Verdict:** The literature shows hierarchical timescale ordering exists and is roughly monotonic, but:
1. Ratios aren't perfectly uniform (variance ~±20% per transition)
2. Nobody has measured whether environmental timescales co-scale with these intrinsic ratios
3. Different modalities give wildly different absolute values, making cross-study comparison unreliable without controlling for measurement process

### What this means for next steps

**P3 is plausible, partially probed, and now has quantitative targets.** Study 7 executed our own first anchor-table pass (yeast cell → insect individual → colony) from published timescales: verdict INCONCLUSIVE-TOLERANCE-MAP — one pair shows a 4.5× mismatch on mixed-provenance anchors ([results](results/falsification/study7_p3_cross_scale/REPORT.md)). Study 7b then attributed that uncertainty (ASSUMED entries dominate both pairs) and inverted the frozen tolerance rules into the numeric ask table above, including Email 4's targets; L0 is also now a measured range anchor rather than a point (docs/36 depletion family: α spans [0.08, 2.7]). At model scale the direction is encouraging: in Study 8c's multi-rate nesting testbed, budget-matched controllers held cross-level fidelity at ratio 1.76 while mismatched ones degraded to 2.34 (V-MR1 SUPPORTED; small effect sizes) — timescale *matching*, not nesting alone, appears to be the operative variable ([results](results/falsification/study8c_multirate_nesting/REPORT.md)). What remains genuinely unmeasured in biology:
- New measurements pairing intrinsic timescales with environmental-change-timescale estimates at matched levels, OR
- Contacting researchers who have both types of data to check whether m_i ≈ 1 holds implicitly in their existing analyses

The outreach emails above are designed to elicit exactly this information without requiring new experiments. Even negative responses ("our system doesn't show that pattern") narrow the search space and prevent wasted development effort on infrastructure for a premise that may not hold biologically.

---

## Email targets (NEW, Dec 30): macro physiological control loops as P3 anchors

The designated P3 measurement needs τ_env at matched hierarchy levels. Macro-level timescales are the easiest to obtain from existing literature — unlike microscale ones, they are routinely measured in physiology:
- **Baroreflex / cardiovascular control:** loop time ~1 s (pressure→HR response); env = blood chemistry/demand changes on ~minutes scale → candidate r/s pair at organ level.
- **Respiratory rhythm entrainment:** loop ~3–10 s; env = chemoreceptor drive/behavioral state on tens of seconds.
- **Circadian entrainment (clean anchor):** τ_loop ≈ 24 h oscillation period vs light–dark cycle 24 h → α ≈ 1 exactly at the W1 boundary; phase-response curves give direct budget measurements.

Ask targets for: published τ_loop estimates AND matched-level τ_env values from the same study population, so m_i = s_i/r_i can be computed rather than inferred across sources (Study 7b's mixed-provenance failure mode). See `formal/scad_subcellular_macro.py` §D2 for the estimate table and tolerance spec.

## Appendix: The one-paragraph version (optional attachment)

*A condensed statement of what this work is about, suitable as background when contacting researchers outside the immediate P3 question. Full narrative: [docs/43_life_cycle_narrative.md](docs/43_life_cycle_narrative.md).*

SCAD's premise is that a cell already runs a complete goal-seeking loop — integrate signals across its scaffold, sample one candidate response from noise, evaluate it retrospectively against what actually happened on a body it cannot fully control, and update locally along the path just used. Two consequences make the theory more than neuroscience. First, **self-models bootstrap from the bottom**: that self-referential scoring converges to a stable fixed point (a persistent "this is me acting"), so nesting composes units that already have selves rather than creating intelligence at brain scale — and the Asgard archaea record shows cellular completeness accumulated ~2 billion years before any larger body existed. Second, **complex life cycles are standing experiments in rotating bodies**: butterflies retain odor memory through pupal histolysis only where consolidation lands on non-dissolving substrate with available adult circuits; migration, diapause, and inheritance all require memory to outlive the body that learned. If learning is cell-borne from the start, the interesting unit of intelligence may never have been the individual — it was always the cell: small enough to rotate through bodies, complete enough to keep trying after each one fails.
