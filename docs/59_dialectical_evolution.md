# Dialectical Evolution of SCAD — Dead Ends, Singularities, External Negatives

**Date:** 2027-01-01 · **Status:** synthesis document. Parts I–III are inventory + re-evaluation ([EXPLORATORY] tier per docs/42 §7 for anything proposing new work); Part IV amendments V1/V5 are ledger-level clarifications, V2–V4 propose future studies whose frozen rules must be written *before* execution. **No verdict weight attaches to any postulate from this document.** Reproduce the singularity audit: `python3 formal/scad_singularities_audit.py` → `results/models/scad_singularities_audit.json`.

## Method

Thesis: what the corpus claims and where it is load-bearing (scaling core docs/58, trace dynamics Studies 26/26b/27, basin/multiplexing Approach E/F). Antithesis: three adversarial passes — (I) past dead ends re-tested against current capability, (II) singular/degenerate limits of the committed formulas, (III) external-data failures and negative verdicts. Synthesis: five amendments that either state where the theory breaks instead of silently failing there, or convert an antithesis into a pre-registerable study.

---

## Part I — Dead-end re-evaluation

| # | Dead end | Original reason | Worth exploring locally now? |
|---|---|---|---|
| D1 | H-alt1 power-constrained loop rate (`exploration_curvature_and_alternatives.md`) | predicts t = −β < 0; sign conflict with M^{+1/4} transport times | **No.** Reopening condition unchanged (E_cycle scaling steep enough to flip the sign); no new capability touches it. Keep closed on inspection. |
| D2 | H-alt2 seasonality-as-τ_env | forces t = 0, contradicts measured timescales; routed to Phase-3 branch R-A | **Conditional, not local.** One τ_env measurement decides; that is a data-access event, not sandbox work. Keep routed. |
| D3 | Curvature rescue of the identity at k ≥ 5 | δ_max shrinks faster than any plausible curvature effect; verification blocked across seven independent routes (logged exhaustive) | **No.** Structurally dead regardless of β_local; non-load-bearing. Reopen only if shallow-k taxa dominate nesting data *and* Kolokotrones local fits become accessible. |
| D4 | DARCHE chemostat database hunt | closed as negative after two independent search rounds | **No**, per docs/35 negative-result convention. Reopen on an exact dataset name from a collaborator. |
| D5 | TETC alternative-coupling-law exploration (pre-merge `tet/`) | curvature + alt-law dead ends inside the embedded repo | **Moot.** Absorbed into the corpus (entries 18–20); its dead ends are now documented history, not a live track. The merge was the right dialectic: TETC failures became SCAD R-A/R-B routing evidence. |
| D6 | `argmax F_complete(p)` optimization formulation | deprecated as misleading; 𝒰 = Eval ∘ Sample ∘ Integrate is canonical (docs/20) | **Keep deprecated — with vindication.** Studies 27 and the allocative lattice are the first *dynamical* implementations of 𝒰, producing results an argmax framing could not express (falsifier-gated mechanism; conserved-capacity allocation). The deprecation was correct. |
| D7 | Strong-form critical bimodality (Study 10: galactose n=1341 UNIMODAL under two methods) | dataset lacks the switching condition the strong form requires | **Yes, as data work.** Weak form survives; docs/35 shortlist switching-condition datasets are the natural re-test. Zero new wet-lab needed. |
| D8 | Entry-29 open mechanism questions (ν-selectivity despite sub-threshold steady carryover) | Claim B returned an honest negative: threshold crossing alone cannot explain Study 26 ν-selectivity | **Yes — top priority.** Pure math against existing twin code; Part II/S4 sharpens the target. |

---

## Part II — Singular & degenerate-limit audit (S1–S7)

Probe script `formal/scad_singularities_audit.py` (deterministic, exact where clean). Classifications: *true-domain-boundary* = theory has no content there and must say so; *open-mechanism-gap* = divergence or selectivity unexplained by committed mechanisms; *benign-clamp* = implementation hides an algebraically open region.

| # | Where it breaks / diverges / vanishes | Class | Demand on the theory |
|---|---|---|---|
| S1 | Q(α,κ;ξ) jumps by 1−ρ\* at α=1 (defined 0 for α≤1) | true-domain-boundary | A phase boundary may be discontinuous — but declare the jump size. |
| S2+S3 | κ_crit undefined when ε_floor ≥ (1−ξ)^{α₀}; conditioning ceiling ξ > 1−ε_floor^{1/α} | true-domain-boundary | **S2 and S3 are two faces of ONE domain condition**: q<1−ξ ⟺ ε_floor<(1−ξ)^{α₀}. Conditioning can rescue quality only if the irreducible error (1−ξ) is small enough relative to the floor. docs/58 states neither face. → V1 |
| S4 | Carryover pole Σβᵗ = 1/(1−β); corpus sits *away* from it (ρ_cycle=0.7⁸≈0.058, cycle-sum ≈1.06) | open-mechanism-gap | Bounded accumulation **sharpens** entry-29: slow-fade leakage cannot come from un-gated mass buildup, so it must live in gating dynamics — a concrete target for D8/Study 28. Also flags retention>1 overshoots (Study 27) as ratio-not-probability metric artifacts. → V2 |
| S5 | Strict M_max rule max(1, ceil(val)−1): drops a full basin at integer val; clamps to 1 where raw algebra predicts ≤0 | benign-clamp | Define the clamp semantics: does zero predicted basins mean W2 binds regardless of κ? Candidate lemma. → V3 |
| S6 | α_n = α₀∏m_i never crosses 1 if any m_i ≥ 1 (W1 unreachable by depth); float64 underflow at deep stacks (α₆₀≈2.3×10⁻¹⁷⁷) | true-domain-boundary | State the non-decaying-mismatch clause; keep exact arithmetic for deep stacks (corpus already does). |
| S7 | Footprint ∝ k⁻ⁿ ⇒ per-site mass ∝ kⁿ unbounded while w_i saturates at grid cap 1.0 | open-mechanism-gap | Beyond some depth the flat-parameter arm measures saturation, not physics. Theory needs a per-site quantization floor. → V4 |

---

## Part III — External-data failures & negatives (docs/37 + studies)

| # | Result | Theory-negative or instrument-negative? | Consequence |
|---|---|---|---|
| E1 | Study 10 galactose single-cell UNIMODAL (n=1341, two methods) | **Theory-negative for the strong form only** — dataset lacks switching conditions | Strong-form bimodality must not be cited as supported (already recorded); weak form survives → D7 re-test queued. |
| E2 | Stentor W1/α boundary test: classifier failed frozen calibration gate; sign opposite on public subset | **Instrument-negative.** Population curves DO show the predicted rise-then-decay vs monotone decay | Population-aggregate re-run is a live local opportunity (docs/37 already names it). |
| E3 | SP-4 protection: S1′ shift never fires, deltas slightly negative; S2 relearning asymmetry FAILS asymmetrically (censoring) | Mixed — sub-margin collapse matches documented localized-config behavior (erratum logged); high-κ arm uninformative | No promotion; the erratum discipline held. κ=0.5 asymmetry is a genuine observation to explain, not discard. |
| E4 | T2 regularity→localization: ρ=+0.000 from metric saturation (ceiling effect) | **Instrument-negative** | Re-instrumentation specified in docs/37 before T2 carries weight. |
| E5 | LoRA-rank sweep: DIRECTIONAL SUPPORT but 1–3% dynamic range, r rests on 12 points; deep-transformer confirmation untested | Support-with-caveat | Small local proxy (deeper model / wider task set) is the cheap upgrade path. |
| E6 | DARCHE chemostat DB | Search-negative | Closed per D4. |

Pattern worth stating: **every hard external negative in the corpus so far is either an instrument failure with a named fix or a strong-form claim about a condition its dataset lacked.** No committed postulate has been falsified by external data — but that is partly because verdict-bearing tests have stayed at model scale, which is itself a limitation to state rather than celebrate.

---

## Part IV — Synthesis: five amendments

**V1 (ledger-level). Domain-of-validity clause for the scaling core.** Add to docs/58 neighborhood of "what this does NOT cover": *C3/C4 carry content only when ε_floor < (1−ξ)^{α₀} (equivalently q < 1−ξ); outside it, no finite conditioning rescues quality and W2 binds from the irreducible-error side.* Both faces proven in S2/S3; this converts two silent failures into stated boundaries.

**V2 ([EXPLORATORY] → Study-28 proposal). Retention-observable hygiene + gated-carryover study.** (a) Rename/renormalize retention so overshoots >1 are impossible or interpreted explicitly as protective gain over the global baseline; (b) since S4 proves un-gated accumulation is bounded at corpus parameters, Study 28 must locate ν-selectivity in gating dynamics — pre-registered rule to be frozen before execution: *if removing the gate from Study 26 lattice arm destroys ν-selectivity while steady carryover stays <0.06, selectivity is gating-caused; if it persists, channel (ii) needs re-specification.*

**V3 (proof-direction). M_max boundary semantics.** Define strict-rule behavior at integer val and inside the clamp region; candidate lemma target for `formal/PROOF_DIRECTIONS.md`: *zero predicted basins ⇒ W2 binds regardless of κ*, which would make entry 21 F5 rule a theorem instead of a convention.

**V4 ([EXPLORATORY]). Footprint quantization floor.** Extend the nested co-scaling law with a per-site mass floor (one lattice site cannot hold fractional-below-resolution mass); re-run Study-26/4 flat-parameter arms on finer grids to separate saturation from physics before any depth claim is made.

**V5 (ledger-level). Negative-result cross-referencing.** Strong-form bimodality demotion (E1) gets a pointer so no docs/20-family narrative cites it as supported; the W1 instrument lesson (E2/E4) becomes a standing rule: *population-aggregate or re-instrumented observables before verdict-bearing external tests.*

---

## What this pass did NOT do

No postulate was edited, no claim promoted, no frozen falsifier touched. V2–V4 are proposals with their kill criteria sketched but **not yet frozen** — freezing happens at execution time per docs/42 discipline. The two genuinely new theoretical statements (S2/S3 dual bound; S4 sharpening of entry 29) are the strongest outputs: one closes a silent-failure mode, the other converts an open question into a targeted experiment.


---

## Part I — Dead-end re-evaluation

| # | Dead end | Original reason | Worth exploring locally now? |
