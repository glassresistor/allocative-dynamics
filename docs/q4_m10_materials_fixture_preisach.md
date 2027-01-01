# Q4 M10 — Materials-domain fixture: classical Preisach operator (binds M7 verification to corpus)

**Purpose:** Add the first assessed canonical instance of the rate-independent hysteresis operator family, satisfying pre-registered condition C2′ ("directly inspected canonical formulation with provenance recorded in the card `source_provenance` field") and activating the v1.2 enum value that M9 deliberately left mapping-absent. Boundary unchanged: Option A secondary track; no SCAD theory claims advanced; no docs/20 §2 OPEN designation converted.

## Condition C2′ evidence: formulation directly inspected
Source consulted this session (full text, not abstract): the canonical Preisach model treatment — Preisach 1935 (*Z. Phys.* **94**(5–6):277–302, "Über die magnetische Nachwirkung"), with the Mayergoyz 1991/2003 mathematical-models lineage and Visintin's differential-models-of-hysteresis generalization as the standard references.

Inspected structural content:
- **Relay hysteron** R_{α,β}: two-valued operator with switch-on threshold β and switch-off threshold α (α ≥ β); output at time t is 1 if x ≥ β last exited from above, 0 if x ≤ α last exited from below — i.e., the output *is* a function of input history through a discrete internal state. No differential equation governs it; there is no drift expression to extract.
- **Continuous Preisach model:** y(t) = ∬_{α≥β} μ(α,β)·R_{αβ}[x] (t) dα dβ — weighted superposition of hysterons over the Preisach half-plane with density μ (the "memory state" is the plane configuration recording past input extrema; wiping-out property follows).
- **Cross-domain generality confirmed:** same operator family applied to ferromagnetism, soil-water retention hysteresis, SMA-type systems, and geophysical hysteretic elasticity per the inspected reference lineage — this is what justifies the domain mapping below.

## Mapping decisions (each with rationale recorded in code comments)
| Field | Value | Rationale |
|---|---|---|
| equation_class | `rate_independent_hysteresis_operator_class` (new) | Family-level class; SMA/domain-wall/glassy instances from M7 would join under sibling classes if assessed later — no fixture invented for them without inspected formulations |
| F1 ontological level | `population` | Schema-compression approximation, documented honestly: macroscopic response aggregated over a distribution of hysterons/domains matches the handbook's population-level definition (collective variables replacing explicit unit description). M7 noted the ideal category is a dedicated materials row — flagged as future handbook/schema candidate, NOT forced into an existing value beyond this compression |
| F2 temporal nonlocality | `rate_independent_hysteresis_operator` (v1.2) | First user of the enum value; exactly one mapping uses it, enforced by regression |
| domain_classification | `interdisciplinary_synthesis` | No materials-science domain value exists in v1.2 and none was silently added; the canonical treatment is genuinely cross-domain per the inspected lineage (ferromagnetism → general hysteresis theory → soil/SMA/geophysical applications). Dedicated materials domain value = future schema candidate, recorded here so it cannot be forgotten or silently enacted |

## Corpus + regression state after M10
- Fixtures 20 → **21**; extraction 19/21 (2 designed failures unchanged); symbolic extractor routes the new class to `not_applicable_unclassified` — correct: no ODE drift exists, cubic-coefficient analysis is inapplicable by construction (same routing logic as laser/predator-prey population classes).
- Regression suite **32 checks, all PASS, exit 0**. The M9 "mapping-absent until M10" guard was *retired and replaced* (not deleted): new contracts lock the Preisach mapping (`interdisciplinary_synthesis/population/rate_independent_hysteresis_operator`), its provenance wiring ("Preisach 1935" citation present in `citation_reference`), and an exactly-one-mapping count on the v1.2 value so family growth requires a deliberate contract update.
- Content-gap census: 24 → **25** across 21 models (measured from `formal/timescale_coupling/data/q4_m10_batch_results_v1_2.json`; +1 standard citation placeholder, pre-existing-model total unchanged at 24). Ratio remains below the pre-registered 6% Q4 ceiling.
- Governing schema for this batch: **v1.2** (first-but-one v1.2-governed artifact; M9's `formal/timescale_coupling/data/q4_m9_batch_results_v1_2.json` is the first).

## What M10 did NOT do
No SMA, domain-wall-pinning, or glassy-dynamics fixtures — M7 verified those at formulation-family level only; each would need its own inspected canonical instance before joining the corpus (evidence bar applied uniformly). No materials-science enum values added to schema or pipeline constants.

## Boundary statement
No SCAD theory claims advanced; Scenario B standing preserved. The Preisach classification is a methodology-corpus bookkeeping decision binding M7's doc-level verification — it makes no claim about any physical system beyond the cited model literature.
