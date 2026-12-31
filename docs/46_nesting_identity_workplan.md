# Nesting Identity Work Plan — Formal Program for Testing P3 and α-Invariance

*Origin: an external deep-research stress test of this corpus (`DOGFOOD_DEEPRESEARCH.md`, added Dec 2026) reviewed the nesting-identity claims against the published literature. Its verdict largely **agrees** with what this corpus already says — the algebra is Lean-verified *given* P3, and no public dataset measures τ_env or τ_loop at any biological scale — but it adds three genuinely new work items (null-model specification, a data-source resolution sweep, and a catalog of newly located resources). This document turns those into one formal program. It **supersedes nothing**: the neural-timescale measurement plan lives in [`P3_MEASUREMENT_PLAN.md`](../P3_MEASUREMENT_PLAN.md), outreach drafts in [`OUTREACH_DRAFT.md`](../OUTREACH_DRAFT.md), and data opportunities in [docs/35](35_scad_data_opportunities.md); this page integrates them, deduplicates against them, and assigns ownership. Verdicts land in the single ledger ([docs/37](37_external_evidence_log.md)); progress lands in the study log ([docs/45](45_bookkeeping.md)).*

---

## 1. What the external review confirmed (no new work needed)

The dogfood analysis independently reached conclusions this corpus already holds; these are recorded here so future sessions don't re-litigate them:

| Finding | Corpus status | Where owned |
| :--- | :--- | :--- |
| α_n = α_0 is algebraically verified **given** P3, not empirically established | ✅ proven in Lean 4 (U3.1) as an identity under premise; empirical claim open | [docs/20](20_scad_theory.md), [formal/](../formal/) |
| No retrieved study measures τ_env or τ_loop at any biological scale | Confirmed — matches the "designated measurement" framing since docs/17 | [P3_MEASUREMENT_PLAN.md](../P3_MEASUREMENT_PLAN.md) §Current Status |
| Proteome-allocation growth laws (Scott 2010; You 2013 cAMP coordination) test **single-scale** allocation optimality only — necessary but not sufficient for nesting identity | Consistent with anchors A2/A4 framing in docs/35 | [docs/35](35_scad_data_opportunities.md) §2.3 |
| WBE allometry (M^(3/4) from fractal transport geometry) is **mechanistically distinct** from goal-seeking allocation; scaling exponents alone cannot discriminate the two frameworks | New emphasis — but consistent with docs/17's necessity-not-sufficiency result: α-invariance holds even when quality degrades, so exponent agreement proves nothing either way | [docs/07](07_scaling_and_nn_failure.md), [docs/17](17_variable_k_and_kappa_by_scale.md) |
| The retired argmax formulation is superseded by the integrate→sample→eval loop formalization | Already canonical | [docs/42](42_notation_and_status.md) |

## 2. Deduplication map — what's already owned vs what's new

The dogfood review's four practical recommendations, mapped onto existing assets so nothing is double-counted:

| Dogfood recommendation | Already covered by | Genuinely new content in this plan |
| :--- | :--- | :--- |
| **1. Measure τ_env/τ_loop at a single scale first** (chemostat frequency sweeps) | Anchor A4 (galactose rate-dependence, Study 10 executed — UNIMODAL result); anchor A3 (single-cell diauxic dynamics) | WS-A: the *systematic* manipulation arm — existing data shows α-regime effects at one depletion-rate family; nothing varies τ_env as an explicit experimental factor with pre-registered failure signatures |
| **2. Cross-scale k-ratio estimation** between adjacent levels | Study 7 anchor table (verdict INCONCLUSIVE-TOLERANCE-MAP, ~2× resolution spec); neural outreach emails; particle-brain emergence probe (r_i ≈ 1.09 — nesting alone doesn't slow loop time) | WS-B: consolidates all three tracks into one program with a single tolerance spec and decision rule |
| **3. Null-model specification** so discrimination is possible at all | docs/35's "analysis opportunities, not validations" discipline; Study 8b's zero-prediction baseline practice | WS-C — **new**: no calibrated nulls exist yet for WBE-geometry vs SCAD-optimization or nested-composition vs independent-local-allocation |
| **4. Repository searches** for unlocated resources (DARCHE, cross-feeding omics, lineage tracing) | docs/35's two-pass sweep methodology and negative-result logging convention | WS-D — **new**: targeted second-round queries with alternative naming conventions + catalog of the dogfood review's newly located resources |

## 3. Workstreams

### WS-A · Single-scale α manipulation (chemostat frequency sweeps)

**Question:** does allocation quality degrade as τ_env → τ_loop at a *controlled* environmental timescale, and where?

- **A1.** Pre-register the design: chemostat or batch cultures with exogenously varied nutrient-fluctuation period spanning τ_env/τ_loop ∈ [0.5, 4]; observables = proteome allocation state (ribosomal fraction) + response timing/variability distributions at single-cell resolution (population averages erase the critical signature — Study 10's lesson).
- **A2. SCOPED (Dec 2026): the pilot is partly executed already.** docs/36 ran F1′–F3′ on the ten-depletion-rate family (α-wall SUPPORTED via clean CV separation at α=1; τ_loop≈3 h validated intrinsic) and Study 10 ran the single-cell bimodality probe on one condition (UNIMODAL, ΔBIC −14.2 — weakens the strong form without refuting). What a *true* A2 pilot still needs:
  1. **DONE (Dec 2026): parametric fit executed as Study 14** (`falsification_studies/study14_alpha_joint_fit.py` → [report](../results/falsification/study14_alpha_joint_fit/REPORT.md), ledger Entry 12). V-J1 SUPPORTED: CV(α) follows a mild power law (exponent ≈ −0.34, ΔAIC +17.5 vs constant) — degradation is gradual over [0.08, 2.7], not a sharp critical divergence; M1-vs-M2 form ambiguity recorded per frozen rule (ΔAIC 1.17 < 2). Secondary finding: median t_ind grows sublinearly with T_dep while lag plateaus near τ_loop — docs/36's "lag intrinsic" claim scoped to the lag metric.
  2. **A3 data acquisition:** the mBio 2020 single-cell diauxic-dynamics dataset is not in this sandbox; fetch from supplementary materials before any re-analysis (same discipline as Study 13c — no stub-runs without data).
  3. **Pre-state what fits cannot discriminate** (docs/46 WS-C logic applies here too): a variance-vs-α fit alone cannot separate "the loop can't track" from "the environment changed faster than the lineage could adapt to," and bimodality/hysteresis near criticality needs multiple conditions × snapshots — Study 10's single-condition UNIMODAL result is consistent with both readings.
- **Falsification criterion:** if response quality is flat in τ_env/τ_loop across [0.5, 4] at single-cell resolution, the functional-loop claim (α > 1 as a binding constraint) loses its strongest empirical support and docs/36's Entry-1 verdict must be re-opened per docs/25 §3.2 discipline.
- **Dependency:** none for item 1 (data local); item 2 blocked on download.

### WS-B · Cross-scale k-ratio estimation (the designated P3 measurement)

**Question:** do adjacent biological levels satisfy m_i = τ_env,i/τ_loop,i ≈ 1 within the ~2× resolution spec?

- **B1.** Consolidate the three existing tracks under one tolerance spec and decision rule:
  - *Neural hierarchy track:* Murray et al. 2014 r_i estimates; outreach responses (Laughlin/Ito, Jung/Walker, Koch/Tononi — [OUTREACH_DRAFT.md](../OUTREACH_DRAFT.md)); Sarkar & Howard emergence-condition check ([P3_MEASUREMENT_PLAN.md](../P3_MEASUREMENT_PLAN.md) action item).
  - *Anchor-table track:* Study 7 verdict (INCONCLUSIVE-TOLERANCE-MAP; one pair at 4.5× mismatch on mixed-provenance anchors); next pass = same-provenance anchor pairs only, plus the docs/35 §2.1 colony-vs-individual rescaling test.
  - *Synthetic track:* particle-brain emergence probe result (r_i ≈ 1.09) stands as a structural finding — **clone nesting alone does not produce per-level loop-time slowdown; P3 needs a physical size–timescale coupling, not nesting by inheritance.** Any future synthetic run must include an explicit size gradient or it cannot test P3.
- **B1b. DONE (Dec 2026): provenance sensitivity pass** — `falsification_studies/study7b_provenance_sensitivity.py` → [results](../results/falsification/study7b_provenance_sensitivity/REPORT.md). Findings: ASSUMED entries carry most of the per-pair uncertainty in both pairs (provenance is not a red herring); numeric measurement-ask table produced by inverting Study 7's frozen tolerance rules (e.g., L0→L1 resolves if insect individual τ_loop measures ≈6.7–12 h, past |log m|>1 below ≈2.5 h — converts OUTREACH_DRAFT asks into quantitative targets); and the L0 anchor is upgraded from a point to a measured range (docs/36 depletion family T_dep ∈ {0.25…8} h with τ_loop≈3 h validated intrinsic → α spans [0.08, 2.7], crossing the loop condition). Verdict label: SENSITIVITY-MAP-RECORDED — Study 7's frozen verdict stands untouched.
- **B2.** Decision rule (pre-registered): P3 is *supported* if ≥3 same-provenance adjacent-level pairs land within the ~2× tolerance band; *falsified-in-practice* if a majority exceed it with clean provenance; otherwise remains open and the corpus keeps its current "unverified premise" status.
- **Dependency:** outreach responses (external latency); B1 anchor-table pass is executable in-sandbox now.

### WS-C · Null models and discrimination design ← *new from dogfood*

**Question:** what does "non-nested allocation" look like quantitatively, so nesting-identity predictions can be discriminated rather than merely illustrated?

- **C1.** Specify three calibrated nulls against the same observables as SCAD's predictions:
  - **N-WBE:** space-filling fractal transport geometry producing M^(3/4)-type exponents with *no* allocation optimization — matches scaling data, predicts no timescale-ratio structure. Discriminator vs SCAD: k_n = k_{n−1} consistency and trace dynamics, which WBE never generates.
  - **N-IND:** independent local optimization at each level without quality composition (each unit maximizes its own allocation; no cross-level coherence term). Predicts α invariance is *accidental* — broken by any per-level timescale drift, with degradation starting immediately rather than at a critical depth. Discriminator: docs/17's finite-critical-depth signature vs immediate decay.
  - **N-LV:** Lotka–Volterra-style competition for cross-feeding communities (no allocation optimization inside each member). Relevant once WS-D locates community data.
- **C1a. DONE (Dec 2026): Study 13a executed** — drift-shape testbed extending Study 8c's Revision-B architecture to L=6 with a controlled per-level mismatch knob δ (η_n = η₀·(2(1+δ))⁻ⁿ); consistency check reproduces Study 8c's matched arm bit-exactly at δ=0. Verdict under frozen rules: **V-S2a SUPPORTED** — P-logistic (plateau-and-cliff) won best-AIC at all five valid drifts, M-exponential (N-IND monotonic decay) never won; margins grow with δ (0.48→6.58), thin (<2 AIC) only at the smallest drifts. docs/17 corroboration: fitted knee D_crit vs δ Spearman = −0.8 (deeper drift → shallower plateau). Caveats recorded in-report: knees not collapses, 6-point fits are ordinal evidence only, and this discriminates shapes — biological translation still needs WS-B anchors. [report](../results/falsification/study13a_drift_shape/REPORT.md)
- **C1b. DONE (Dec 2026): Study 13b executed** — numerical existence argument that O3-type allometry exponents cannot settle S1: hierarchies with identical tau_loop-vs-size scaling differ by orders of magnitude in m_i structure, so exponent agreement is non-discriminating at any fixed β. The frozen auxiliary invariance clause fired FALSE and was recorded verbatim per the escalation branch (no tuning). Consequence: WS-B anchor measurements remain irreplaceable regardless of new allometry datasets. [report](../results/falsification/study13b_wbe_nondiscrimination/REPORT.md); verdicts logged as docs/37 Entries 10–11.
- **C2.** For each null, state the observable statistic that separates it from SCAD *before* any data are touched (docs/35 discipline), and file as a pre-registration stub in `falsification_studies/`.
- **Falsification criterion:** if no statistic separates N-WBE/N-IND from SCAD predictions on currently available observables, the nesting identity is unfalsifiable *with existing data* — that result itself gets recorded in docs/37 and reshapes what WS-A/B must measure.

### WS-D · Data-source resolution sweep ← *new from dogfood*

**Question:** do the three unlocated resource classes exist under other names, and are the newly located resources usable?

- **D1. DONE (Dec 2026): second-round queries executed** — full query log and findings in [`scad_data_search/dogfood_followup.md`](../scad_data_search/dogfood_followup.md); ledger entry: [docs/37 Entry 18](37_external_evidence_log.md). Outcomes: *cross-feeding* → **LOCATED**, PXD019952-2 on PRIDE (Gabrielli et al. 2023 MSB, yeast–bacteria co-culture with measured exchange structure; feeds Study 13c); *lineage tracing* → **PARTIALLY LOCATED**, scLTdb catalogued (NAR 2025 D1 + Zenodo record 12176634) as strongest WS-B cell-level anchor candidate, though morphokinetic-timescale datasets remain the open half; *DARCHE* → **CLOSED AS NEGATIVE** after two independent rounds with different phrasings (no evidence it exists under this name in public indexing).
- **D2.** Catalog newly located resources with access constraints (dogfood findings):

| Resource | What it provides | Access constraint | SCAD use | Verdict on fitness |
| :--- | :--- | :--- | :--- | :--- |
| Figshare "Sizing Up Allometric Scaling Theory" | Empirical scaling exponents (metabolic rate, heart rate, lifespan vs mass) | Public | Organism-level anchor for B1 | Exponents only — **cannot** discriminate WBE from SCAD without timescale measurements; usable as a consistency check at best |
| TRACERx multiregion WGS (EGAD00001003206, DAC EGAC00001000632) | Clonal architecture across 421 NSCLC tumors | Managed access; application via ctc.tracerx@ucl.ac.uk | — | **Rejected as testbed for now:** tumor evolution is mutation+selection without eligibility traces or evaluation loops; the mapping to SCAD's loop structure is unvalidated. Revisit only if a timescale-resolved TRACERx dataset (e.g., therapy-response dynamics) surfaces |
| Human Protein Atlas single-cell + tissue resources | Cell-type and organ-level allocation proxies | Public | Cross-tissue coherence check for B1 anchor table | Comparability across organs is a design assumption, not an empirical finding — flag wherever used |
| ProteomeXchange/PRIDE (e.g., PXD055590 multi-organ map) | Organ-level quantitative proteomes | Public via ProteomeXchange | Same as above; WS-D1 cross-feeding queries run here too | Allocation-state proxies only; no timescales |
| **PXD019952-2** (Gabrielli et al. 2023 MSB) — *newly located this round* | Yeast–bacteria co-culture allocation with measured exchange structure (¹³C proteomics + supernatant metabolites + mutant fitness control) | Public via PRIDE | **Study 13c / N-LV null input** (WS-C S3); community-allocation proxy for WS-D | First concrete cross-feeding dataset; still no timescale measurements |
| **scLTdb** (NAR 2025 D1; scltdb.com + Zenodo record 12176634) — *newly located this round* | Curated single-cell lineage-tracing database: barcode fate outcomes + molecular profiles across studies | Public | WS-B cell-level anchor candidate (τ_loop proxies from fate/cycle windows); developmental time structure | Fate atlases, not morphokinetic timeseries — open half remains; PEtracer Cell 2026 lead unverified |

- **D3.** Log every negative result (docs/35 pass-1 convention): a confirmed "doesn't exist" is worth as much as a located dataset.

### WS-E · Bookkeeping discipline

Every verdict from WS-A–D lands in [docs/37](37_external_evidence_log.md) with its pre-registration reference; every session-level progress note appends to the study log in [docs/45](45_bookkeeping.md). No status is redefined outside the ledger.

## 4. Caveats on the external review itself

Per docs/32's stance, `DOGFOOD_DEEPRESEARCH.md` enters this corpus as a **stress test**, not an endorsement: its SCAD descriptions are second-hand (several citations render as empty brackets), and two of its suggestions carry unvalidated assumptions that this plan explicitly does *not* adopt — the TRACERx-as-testbed mapping (§3 WS-D2) and any inference from allometry exponents to nesting identity. Where the review contradicts a corpus document, the corpus document wins unless the contradiction is itself pre-registered for testing.

## 5. Priority order (first actions)

1. **WS-C null-model stubs** — cheapest, highest leverage: without calibrated nulls, every WS-A/B result is uninterpretable. One page per null, filed before any analysis runs.
2. **WS-B1 same-provenance anchor-table pass** — executable in-sandbox; directly sharpens the designated P3 measurement with data that already exists.
3. ~~**WS-D1 repository queries**~~ **DONE (Dec 2026)** — query log in [`scad_data_search/dogfood_followup.md`](../scad_data_search/dogfood_followup.md); outcomes and PRIDE readiness probe recorded in [docs/37 Entry 18](37_external_evidence_log.md).
4. ~~WS-A2 item 1: joint parametric fit~~ **DONE as Study 14** (ledger Entry 12). Remaining WS-A half: A3 diauxic-dynamics fetch, blocked on data acquisition outside this sandbox's egress.
5. Outreach follow-ups per [P3_MEASUREMENT_PLAN.md](../P3_MEASUREMENT_PLAN.md) continue on their own schedule; responses feed WS-B1 without changing this plan's structure.
