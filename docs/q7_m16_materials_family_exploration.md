# Q7 M16 — Materials-Family Exploration Under the Evidence Bar: Conclusive Negative on Both Remaining Lines (Named Sources Directly Inspected per Q7-C1)

**Purpose:** Execute M16 as pre-registered in `docs/q6_closeout_and_q7_gate.md` §5 — evaluate whether the two remaining M7 materials families (domain-wall pinning; glassy aging) yield directly inspectable canonical formulations at available access that bind honestly under the current taxonomy. Outcome recorded per Q7-C1 with specific sources named and reasons stated, positive or negative.

## 1. Sources inspected (named per Q7-C1's substance requirement)

| Line | Source | Access | Inspection coverage |
|---|---|---|---|
| Domain-wall pinning | Jeudy, Diaz Pardo, Savero Torres, Bustingorry, Kolton — arXiv:1709.08009v2 (PRB 98, 054406 lineage), open access | Full text reachable | Formulation sections II–III read in full (Eqs. 1–19); annex parameter tables surveyed; no dynamical-system formulation present beyond cited underlying model |
| Glassy aging | J.C. Dyre — "The material-time description of physical aging," arXiv:2612.46360, dated Dec 30 2026 (inspected Dec 31), open access | Full text reachable | Sections 2–5 read covering all canonical TN equations (Eqs. 2–9); Section 6 theoretical extensions surveyed; KAHR equivalence and SPA reduction noted |

No paywall or access failure occurred this quarter: both canonical open-access sources were fully reachable. The verdict below is therefore **not** an access-INCONCLUSIVE but a structural non-fitting finding — the more informative negative, recorded as such rather than downgraded to "couldn't try."

## 2. Family A — domain-wall pinning / creep-depinning (Jeudy et al.)

**Formulation content found:** steady-state velocity laws v(H,T) for the creep regime (Arrhenius form with field-suppressed barrier ΔE ∼ H^{−μ}, universal μ=1/4; Eqs. 1–2), the depinning transition via a generalized homogeneous scaling function y=g(x/x0) with asymptotic power laws β≈0.25 and thermal-rounding ψ≈0.15 (Eqs. 3–6, quenched Edwards-Wilkinson universality cited), plus free-energy/scaling relations connecting pinning parameters to microscopic quantities through Larkin-length arguments (Eqs. 7–19). The underlying elastic-line-in-disorder dynamics are cited but **not formulated** in the source — no time-evolution equation for any state variable appears.

**Assessment against candidate F2 values:**
- `rate_independent_hysteresis_operator` — **rejected.** Creep velocity is explicitly thermally activated and temperature-dependent; there is no quasi-static rate-invariant loop limit in this formulation. Real DW hysteresis lives in avalanche/depinning event structure (M7 §7b's characterization), which this source parameterizes via pinning parameters but does not formulate as memory-bearing dynamics.
- `algebraic_state_response_relation` (GMM class) — **rejected.** v(H,T) are steady-state *transport* relations for a driven non-equilibrium interface, not equilibrium state-response correspondences; their algebraic character is an output of universality/scale separation derived FROM an underlying dynamical model that is cited-not-presented. Binding here would be category forcing and would seat a forced member in the corpus (see §4 on F3A T1).
- ODE/DDE/PDE classes — **rejected.** No drift expression for any internal state exists in the inspected content to bind against.

**Verdict: CONCLUSIVE NEGATIVE — not bindable under current taxonomy without forcing.** Reopen conditions (falsifiable, per trigger-based-deferral discipline): **(R-A1)** a source formulating DW hysteresis AS an operator/internal-variable system with a quasi-static rate-independent limit becomes available; or **(R-A2)** an explicit decision record evaluates the driven-interface-in-disorder PDE family (elastic-line/QEW) as its own representation class under M8→M9 precedent — noted here, NOT auto-enqueued, per scope-honesty discipline.

## 3. Family B — glassy aging / material-time formalism (Dyre review)

**Formulation content found:** the TN/Tool-Narayanaswamy canonical equations presented explicitly in modern notation: hereditary memory-kernel linear response ΔX(t)=∫φ(t−t′)δT(t′) (Eq. 2); Tool's fictive-temperature precursor with state-dependent relaxation time τ(T,Tf) (Eqs. 3–4); Narayanaswamy's material-time convolution ΔX(ξ)=∫φ(ξ−ξ′)δT(ξ′) with aging-rate law γ=dξ/dt, γ(T,Tf) carrying an activation enthalpy split between bath and fictive temperature by nonlinearity parameter x∈(0,1) (Eqs. 5–7); single-parameter-aging reduction γ=γ_eq·exp(−cΔT·R(t)) with its cross-jump time-scaling prediction (Eqs. 8–9). KAHR multi-fictive-temperature equivalence is stated; asymmetric approach and the Ritland-Kovacs memory effect are documented as defining aging signatures.

**Assessment against candidate F2 values:**
- `rate_independent_hysteresis_operator` — **rejected.** Aging IS finite-rate relaxation toward equilibrium: τ(T,Tf) is constitutive, not a regularizer of an underlying rate-independent law (contrast M14's SMA, where smooth hardening f(ξ) preserved quasi-static invariance). No observation-time limit yields rate-invariant hysteresis loops while preserving aging effects — equilibration erases them; fast cycling makes loop shape rate-dependent through γ. The v1.2 value's evidence bar (Preisach relay superposition; SMA direction-switching Λ on sign ξ̇) required a genuine quasi-static rate-invariant limit that TN structurally lacks.
- `implicit_memory` — **rejected.** Fails the handbook Feature-2 clause "auxiliary variables *approximating delay kernels or refractory periods*": TN's kernel is a hereditary relaxation spectrum over material time, not an emulation of any delay. Identical rejection logic M7 applied to Preisach memory states ("they ARE the constitutive law") applies verbatim here.
- `transport_mediated_memory` / `explicit_delays` / `implicit_delay_architecture` — **rejected.** No spatial transport term; no time-lagged arguments E(t−τ); material-time reparametrization ξ(t)=∫γdt′ is nonlinear clock revision, not delay architecture (Jansen-Rit's auxiliary-filtering distinction does not transfer).

**Structural refinement finding (recorded as assessment, NOT silently applied):** M7 §7c lumped glassy aging under "history-dependence via internal state variables" alongside the hysteresis-operator families. Direct inspection shows TN's history dependence arises from state-dependent FINITE relaxation rates — a temporal-nonlocality treatment no current F2 value names. No existing artifact is relabeled (C1′ lineage discipline preserved); this stands as a finding informing any future v1.4 candidate evaluation, not as a retroactive correction.

**Verdict: CONCLUSIVE NEGATIVE for binding; the formulation IS directly inspectable and canonical — the gap is taxonomy coverage, not access.** Reopen conditions: **(R-B1)** n≥2 assessed instances across domains exhibiting hereditary structural-relaxation memory treatment accumulate → evaluate a new F2 value candidate under M8→M9 evidence-bar precedent with decision record before any enactment; **(R-B2)** a source formulating aging with genuine quasi-static rate-invariant loop structure appears (physically unlikely per the analysis above — recorded so the bar stays falsifiable in both directions).

## 4. Cross-cutting status notes
- **F3A T1 explicitly considered, NOT fired:** DW velocity laws were assessed as non-members of the algebraic/non-differential representation class (§2 reasons); park integrity protected with a documented basis for the Q7 closeout trigger review — T1's "inspected canonical formulation" clause cannot be satisfied by forced membership.
- **Exactly-two contract untouched:** no fixture bound; `rate_independent_hysteresis_operator` remains Preisach+SMA (suite lock intact). TB1 not exercised (no new materials instance entered). Census/fixtures/schema unchanged: 26 gaps / 499 leaves / v1.3.
- **Scope-honesty note ACTIVATED for Q7 closeout:** M16 returned no bindable instance; per the scope-honesty paragraph in `docs/q6_closeout_and_q7_gate.md` §5, closeout should evaluate steady-state (trigger-review-only) posture as the default for Q8 unless user direction specifies otherwise. No taxonomy work is manufactured to fill a quarter.

## Boundary statement
Option A standing preserved: no SCAD theory claims advanced; Scenario B external bottleneck unresolved; no docs/20 §2 OPEN designation converted by any M16 work product. This milestone changed no schema, code, fixture, or measurement — it records inspected state and assessed non-fitting with falsifiable reopen conditions per family.
