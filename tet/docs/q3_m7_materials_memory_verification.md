# Q3 M7 — Materials memory retention characterization: verification assessment (Week 10 hypothesis, same method as M6b)

**Purpose:** Verify the Week 10 preliminary classification for materials memory retention (`docs/cross_domain_applicability_assessment.md` Section 1/2 table row: "physical device collective behavior" × "transport-mediated effective memory", analogous to chemical oscillator diffusive coupling) using direct inspection of canonical formulations, per the Q3 M6b method. Boundary unchanged: Option A secondary track; standalone methodology demonstration; no SCAD theory claims advanced; no docs/20 §2 OPEN designation converted.

## Week 10 hypothesis under test
F1 = physical device collective behavior (analogous to laser); F2 = transport-mediated effective memory (analogous to chemical oscillator). Verdict category predicted: interdisciplinary synthesis mandatory (materials physics + FDE/PDE), "similar to Jansen-Rit/Lang-Kobayashi pattern". The Week 10 table row itself already carried a ⚠️ partial-mismatch flag on F2, noting thermally activated hopping/stochastic pinning-depinning is *not* deterministic delay or transport-mediated diffusion.

## Canonical formulations inspected (three sub-domains)

### 7a. Shape memory alloys (SMA)
Constitutive models (NiTi line of work; e.g., incomplete-phase-transformation and closed-form continuous-equation families, 2015–2026 literature): stress–strain hysteresis is carried by **internal state variables** — martensitic volume fraction ξ evolving with loading history via transformation-surface/kinetic laws (e.g., drag-type dξ/dσ relations), plus residual-strain accumulation rules across cycles. The mechanical response at time t depends on the *current internal variable configuration*, which encodes prior loading path. No delay terms, no memory kernels over time integrals, no diffusion/advection coupling in the constitutive drift. Structure: **rate-independent hysteretic operator with internal-state (history) variables** — mathematically the play/internal-variable family, not a DDE and not transport-mediated.

### 7b. Magnetic domain-wall pinning / Barkhausen
Canonical treatment (Caldarelli-style domain-wall-in-disordered-medium line; random-field depinning): wall motion between pinned configurations driven by field vs disorder; hysteresis loops emerge from **avalanche/depinning events** — threshold-crossing dynamics in a disordered energy landscape. The rate-independent macroscopic description is the **Preisach operator**: output = weighted superposition of elementary hysteretic relays, with an explicit *memory state* (the Preisach plane configuration) that records past input extrema. Again: history-dependence via internal state / event sequence — not temporal nonlocality in a drift expression, and not transport-mediated memory.

### 7c. Glassy dynamics
Aging/physical-aging literature (enthalpy-relaxation line; Adam-Gibbs formulation): relaxation times are **history-dependent through structural state** (fictive temperature/effective temperature), producing nonlinear retardation — but the constitutive statements are internal-variable or effective-temperature ODE/integral-relaxation constructions. None of the canonical glassy-dynamics characterizations used for *memory retention* experiments (memory/recovery protocols) posits a delay differential equation or transport coupling; the nonlinearity is in relaxation-time state dependence, not in time-lagged arguments.

## Verdict: Week 10 hypothesis CORRECTED on both features

**F2 correction — "transport-mediated effective memory" is wrong for all three sub-domains.** Transport-mediated memory (chemical oscillators) means spatial coupling ∇²u generating temporal nonlocality through diffusion. None of the materials formulations inspected has a transport term in its constitutive drift. The actual F2 signature across SMA/domain-wall/glassy canonical models is **history-dependence via internal state variables and threshold/depinning events** — rate-independent hysteresis operators (play/Preisach family) plus event-driven avalanche dynamics.

This exposes a genuine taxonomy gap, second of its kind: schema v1.1's F2 enum {none, discrete_events, implicit_memory, explicit_delays, implicit_delay_architecture} has no value for "rate-independent hysteretic operator / internal-state history dependence". Closest existing values fail precisely:
- `implicit_memory` is defined (handbook Feature-2 table) as auxiliary variables *approximating delay kernels or refractory fractions* — temporal-nonlocality emulation inside smooth ODEs. Preisach memory states are not approximations of any kernel; they ARE the constitutive law.
- `discrete_events` covers threshold-crossing *resets* (Izhikevich spike rule v←c, u←u+d) — point resets on a switching surface. Depinning avalanches share event structure but their hysteresis lives in the accumulated relay configuration, not the reset map.

**F1 correction — "physical device collective behavior" is a stretch.** That category was built for laser delayed optical feedback: an engineered device with domain-specific conservation laws (Maxwell-Bloch field-carrier interaction). SMA/domain-wall/glassy systems are *condensed-matter materials whose hysteretic response emerges from microscopic disorder + phase transitions* — closer to "materials collective behavior" than to instrumented-device physics. The Week 10 row's own analogy note ("analogous to laser delayed optical feedback engineered system description") does not survive inspection: there is no external-cavity reentry analogue, no propagation-time parameter playing the role of τ.

**Verdict category:** NOT "interdisciplinary synthesis mandatory (FDE/PDE)" as Week 10 predicted. Rate-independent hysteresis operators are outside FDE/PDE territory entirely — closer in kind to the GMM case from M6b: a formulation family where the two-feature rule's *presuppositions* (dynamical systems with classifiable time-nonlocality structure) partially fail. But unlike GMM, these ARE dynamical/hysteretic systems with well-defined history dependence — so this is a **rule-extension case**, not a rule-domain boundary: F2 needs a new value (candidate: `rate_independent_hysteresis_operator`), and the handbook Feature-1 table needs a materials row. Both are schema v1.2 candidates, deferred to M8's documented enum decision per Q3 plan discipline — no silent taxonomy edits this quarter.

**Toolchain standing:** all three sub-domains route to categorical exclusion from FieldBridge symbolic layer (no smooth single-variable ODE drift; hysteretic operators are not expressible as cubic coefficient analysis). Consistent with handbook Section 4 pattern; no new automation pathway warranted at Q3 scope.

## What survives of the Week 10 hypothesis
- "History-dependent response functions" — correct, and now precisely characterized (internal-state/Preisach memory, avalanche event sequences) rather than gestured at via transport analogy.
- The ⚠️ partial-mismatch flag on F2 in the Week 10 table was directionally right: thermally activated stochastic pinning/depinning is indeed not deterministic delay or diffusion. Verification confirms the flag and completes the correction it anticipated.

## Scoreboard after M6b + M7 (two of three Week 10 domains verified)
| Domain | Week 10 F2 guess | Verified F2 | Outcome |
|---|---|---|---|
| Ecological resilience thresholds | implicit_memory | none / explicit_delays / n-a (GMM algebraic) | corrected; branch 3 added + locked |
| Materials memory retention | transport-mediated effective memory | rate-independent hysteretic operator (new candidate value) | corrected; v1.2 enum decision deferred to M8 |

Pattern worth recording for the Q4 gate: both corrections ran in the same direction — Week 10 over-attributed temporal nonlocality from *behavioral* signatures (hysteresis loops, history-dependent response) that any of several distinct mechanisms produce. The triage rule's vocabulary-vs-equation discipline keeps catching this; that is evidence the falsification mechanism works rather than a defect in Week 10 specifically (its classifications were explicitly labeled hypotheses pending verification — exactly as designed).

## Boundary statement
All three sub-domain characterizations rest on canonical formulation families identified via literature inspection (constitutive-model line, depinning/Preisach line, aging-relaxation line); no full-text paywalled derivations were required for the F2 verdicts because the structural signatures (internal-state variables vs delay terms vs transport terms) are visible at model-family level. No SCAD theory claims advanced; Scenario B standing preserved.
