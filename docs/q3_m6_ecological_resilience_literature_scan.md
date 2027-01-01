# Q3 M6 (interim) — Ecological resilience thresholds: literature scan + preliminary classification

**Purpose:** First step of the Q3 M6 verification work package: identify concrete model classes in the ecological-resilience-thresholds domain and classify them along F1/F2(/F3A), comparing against the Week 10 preliminary hypothesis (`cross_domain_applicability_assessment.md` Section 1). This is an INTERIM scan; classification assignments are preliminary pending the full assessment deliverable.

## Candidate model classes identified

| Class | Formulation type | F1 (schema) | F2 | F3A | Source |
|---|---|---|---|---|---|
| Scheffer shallow-lake alternative equilibria | small ODE system, nutrient/algal/turbidity feedback loops; bistability + hysteresis in loading | population | none (no memory terms) | state_space_differential | Schelhorn & Scheffer 1993 "Alternative equilibria in shallow lakes" (ScienceDirect pii/016953479390254M); Utrecht practical minicourse aquatic-vegetation model |
| Strogatz overfishing with strong Allee effect | single-species harvested-population ODE; bistability + hysteresis as H varies | population | none (no memory terms) | state_space_differential | Strogatz, Nonlinear Dynamics and Chaos (overfishing/Allee example); MIT OCW 18.385J notes |
| Time-delayed lake eutrophication ecosystem (TD-LEE) | ODE system with explicit time delays in feedback loops + noise terms | population | explicit_delays (candidate) | state_space_differential | "Stochastic ecological kinetics of regime shifts in a time-delayed lake eutrophication ecosystem" (2017, ResearchGate) |
| Generalized Mechanism Model for Ecosystem Hysteresis | formulation not yet inspected (publisher bot-block); sensitivity analysis of ASS uncertainty with/without hysteresis via irreversible potential | ? | ? | state_space_differential? | Advances in Sustainable Systems 2026, doi:10.1002/advs.202509008 — access pending |

## Hypothesis comparison → likely CORRECTION

Week 10 hypothesis: "Likely maps to population-level statistical category with implicit memory via auxiliary variables/refractory factors treatment approach (analogous to Wilson-Cowan regime)".
Evidence from the canonical formulations: they are plain ODE systems whose hysteresis arises from nonlinear feedback structure and parameter sweeps — i.e., **path-dependence of states, not temporal nonlocality in the equation**. No delays, no memory kernels, no auxiliary-variable chains. → F2 = none for the standard classes; hypothesis likely wrong (it conflated path-dependent behavior with implicit-memory treatment). The TD-LEE variant shows the domain is NOT uniformly F2=none — delayed-feedback variants exist and would classify as `explicit_delays` ✓ covered by Step 2B branch 2.

## Structural observation: decision-tree gap

Step 2B of the two-feature rule has only two branches (implicit memory factors present; functionally essential temporal nonlocality). A population-level model with F2=none and no mean-field structure is **undecided** by the tree as encoded at schema-level features. The canonical ecological-resilience classes fall exactly in this gap → flagged for resolution in the full M6 assessment (candidate fix: add a "no temporal nonlocality, no mean-field structure = direct transfer with domain-vocabulary substitution" branch). Note also that Step 2A has an analogous `none` branch ("Direct transfer expected"), so the asymmetry is real.

## Boundary
Interim scan output under Option A; all classifications are preliminary hypotheses pending the full assessment. No SCAD theory claims advanced; no docs/20 section 2 OPEN designation converted.
