# Study 13 (pre-registration spec) — Calibrated Null Models for Nesting-Identity Discrimination

*Filed per docs/46 WS-C before any analysis runs. Origin: external deep-research review (`DOGFOOD_DEEPRESEARCH.md`, rec #3) correctly notes that without null models calibrated to the same observables as SCAD's predictions, discrimination is impossible — nesting identity can be illustrated forever and still never risk being wrong. This spec defines three nulls, the shared observable set, the separating statistics, and what each verdict means for the corpus.*

**Status discipline:** this file is a *spec*, not an executed study. No results exist yet; `results/falsification/study13*/` does not exist. Each sub-study (13a/13b) gets its own REPORT.md when run, with verdicts owned by docs/37.

---

## 0. Shared observables (measured identically in SCAD and every null)

| ID | Observable | Where measurable |
| :--: | :--- | :--- |
| **O1** | Per-level timescale ratios m_i = τ_env,i/τ_loop,i at adjacent levels | Neural hierarchies, chemostat systems, synthetic multi-rate testbeds (docs/46 WS-B) |
| **O2** | Allocation-quality-vs-depth profile Q(n): does composition degrade immediately or hold to a finite critical depth? | Simulation testbeds now; biology eventually |
| **O3** | Cross-scale scaling exponents of size-related observables (metabolic rate, resource flux vs mass/size) | Public allometry data (figshare), community proteomics |
| **O4** | Path-dependent learning signatures: retention asymmetry between used and unused routes under trace decay M_i ← βM_{i−1} − νM_i | Behavioral/synthetic; connects to N3/N6 studies 1, 4b, 9 |

## 1. Null models (each calibrated to reproduce its target framework's headline predictions)

### N-WBE — geometric transport constraint (no optimization)
**Calibration:** space-filling fractal branching networks reproducing M^(3/4)-type exponents (West/Brown/Enquist; public figshare allometry dataset as exponent check).
**Structural commitments:** supply time set by network geometry, not allocation decisions; no evaluation loop; no eligibility traces.
**Unique predictions vs SCAD:** O3 exponents match either framework — **not discriminating**. Discriminates on O1/O2: environmental timescales are external forcing statistics, so per-level m_i has no reason to cluster near 1 and no critical-depth structure in Q(n).

### N-IND — independent local optimization (no composition term)
**Calibration:** each level maximizes its own allocative objective; cross-level coupling only through actual resource fluxes. No shared timescale premise, no quality-composition claim.
**Unique predictions vs SCAD:** α-invariance is *accidental*. Under controlled per-level k-drift δk, composition degrades **immediately from the first mismatched pair**, monotonically — not as plateau-then-cliff at a finite depth D_crit(δk) (docs/17's U3′ result).

### N-LV — competitive dynamics without allocation optimization
**Calibration:** Lotka–Volterra-style abundance dynamics with exchange terms for cross-feeding communities; members carry no objective, only growth-rate responses to metabolite concentrations.
**Unique predictions vs SCAD:** community-level allocation ratios emerge from abundance trajectories off any argmax manifold; per-member proteome/allocation states sit systematically *off* the self-objective optimum that Study 11's bridging framework (docs/37 Entry 7) computes for isolated cells.

## 2. Separating statistics (pre-registered before data)

| Stat | Nulls it separates | Definition | Decision rule |
| :--: | :--- | :--- | :--- |
| **S1** | N-WBE vs SCAD | Spread of m_i across adjacent same-provenance level pairs, rescaled by k^n | If observed m_i spread exceeds what external-forcing statistics produce (N-WBE) but clusters within the ~2× tolerance at matched provenance → favors nesting structure over pure geometry. *Caveat: needs WS-B1 anchor data; not sandbox-executable.* |
| **S2** | N-IND vs SCAD | Shape of Q(n) under controlled k-drift sweep δk ∈ {0, 0.05, …}: plateau-and-cliff (finite D_crit) vs monotonic decay from pair 1 | Fit both shapes; AIC/BIC comparison per docs/36 convention. **Sandbox-executable now** as Study 13a — extends the Study 8c multi-rate testbed with a drift sweep and shape-fitting instead of endpoint fidelity only. |
| **S3** | N-LV vs SCAD | Distance of observed member allocation states from their own-objective argmax, compared to distance predicted by LV trajectories under measured exchange fluxes | Requires community data → blocked on WS-D1 cross-feeding queries. Spec-only for now. |

## 3. Verdict rules and corpus consequences (pre-registered)

- **S2 favors plateau-and-cliff over monotonic decay** at drift magnitudes biology plausibly exhibits (docs/17 σ range): nesting structure gains a model-scale discriminator; N4's empirical content grows beyond "algebraically clean."
- **S2 fails to discriminate** (both shapes fit within noise on every δk): record in docs/37 that *critical-depth is not observable at simulation scale* — WS-B1 anchor data becomes the only path, and the work plan priority order changes accordingly.
- **No statistic separates any null from SCAD on currently available observables:** this result itself gets recorded as "nesting identity unfalsifiable with existing data" per docs/46 §3 WS-C falsification criterion — an honest negative that reshapes what must be measured, not a pass for the theory.
- **Any clean win for a null** (e.g., N-WBE reproduces observed m_i spread better): triggers corpus revision per docs/25 §3.2 discipline; no reinterpretation in place.

## 4. Execution order & dependencies

1. **Study 13a (S2, sandbox-executable):** drift-shape testbed extending Study 8c. Prerequisite: none. Do first.
2. **Study 13b (S1 algebraic preview):** symbolic check that N-WBE's geometry-implied environment timescales carry no k_n-consistency constraint — demonstrates *why* exponent agreement is non-discriminating, cheap, in-sandbox.
3. **Study 13c (S3):** blocked on WS-D1 cross-feeding data location; do not stub-run without data.

*Falsification-first discipline: if any run produces a verdict the spec didn't anticipate, freeze it as INSTRUMENTED and file a follow-up rather than re-tuning this page.*
