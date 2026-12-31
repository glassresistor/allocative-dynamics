# SCAD Simplification & Scale Extensions — Draft v1
### Four approaches tested today: minimal formulation, viable size band, multiplexing ("one or many?"), and extensions both directions

*Status: DRAFT for testing. All results are model-level math/simulation with **no biological verdict weight attached** (docs/51 precedent). Every claim below reproduces numbers already in the corpus from fewer premises — that is the point of a simplification test.*

---

## Summary of what was run today

| Approach | Question | Result | Script / figure |
|:---|:---|:---|:---|
| **A** minimal formulation | Can the scaling core be reduced to three numbers per level? | Yes — one scalar Q(α,κ) reproduces both walls and every number in docs/17 exactly | `formal/scad_minimal_formulation.py` |
| **B** viable size band | Where can the composite loop run at all? | Band [L*, L_max]; derived M_avoid ≈ 8.3×10³ from stated assumptions — the corpus's "~10⁴" is a derivation, not magic | `formal/scad_scale_band.py` → `results/models/scad_scale_band.png` |
| **E** multiplexing (prior turn) | One allocator or many? | Many is priced by W2: M_max = ⌊(κ_crit−1)(1−c)/c⌋; disjoint paths free, 80% overlap → one allocator | `formal/scad_multiplexing.py` → `results/models/scad_multiplexing.png` |
| **D** extensions both ways | Smaller (subcellular) and larger (macro)? | Subcellular W1 boundary τ_env > t_s; macro P3 estimates span ±1 order of magnitude — too coarse to confirm, but measurable | `formal/scad_subcellular_macro.py` |

---

## A. The minimal formulation ("the theory on one page")

**Three numbers per level:** α_n (budget), κ_n (conditioning), m_i = s_i/r_i (timescale mismatch). **Five checks:**

| # | Check | Name | Status in corpus |
|:---:|:---|:---|:---|
| C1 | α_n > 1 | loop runs (W1) | postulate P4; one external data point (docs/36) |
| C2 | \|log m_i\| < δ ∀i | timescale matching (P3 premise) | designated measurement; δ≈0.28 under Study-2 M1, looser under M2 |
| C3 | κ_n < κ_crit(α₀, ε_floor), closed form ((1−ξ)+q)/((1−ξ)−q), q=ε^(1/α₀) | conditioning (W2) | proven + simulated (docs/17 Part 2) |
| C4 | ρ*^α₀ < ε_floor with ρ*=(1−ξ)(κ_n−1)/(κ_n+1) | convergence within budget | equivalent to C3 by construction |
| C5 | η < (2−ξ)/μ_max | self-map stability window | Theorem I (docs/07 §4) |

**One scalar unifies the walls:** Q(α,κ;ξ) = 1 − ρ*^α when α>1, else 0. W1 ⟺ Q=0; W2 ⟺ residual ≥ ε_floor. Verified against docs/17: κ_crit table (4.42/2.73/1.55/17.39/14.45 ✓ exact), T_adapt column (0.42/0.66/0.90/0.98/fail ✓ exact), and all four critical-depth curves (n_crit = —/32/10/4; α₆₀ geometric case 2.26×10⁻¹⁷⁷ vs docs/17's 2.3×10⁻¹⁷⁷ ✓).

**What the reduction loses:** Theorems I/III basin structure, N3/N6 trace results, U5 information bonus — separate modules; the minimal form covers only the scaling core (docs/07 §2–5 + docs/17). That scoping is part of the honesty.
---

## B. The viable size band — where can the composite loop run at all?

With τ_loop(L) = 2L/v + t_s and α(L) = τ_env/(2L/v + t_s):

- **L\* = v·t_s/2** — below this, integration contributes less than half the loop time: the unit degenerates to a pure sampler (no Integrate structure left).
- **L_max(α=1) = v(τ_env − t_s)/2** — above this, budget runs out at fixed environment speed.
- **Pure-diffusion viable size L_diff = √(2D·τ_env)**; avoidance multiplier M_avoid = L_max/L_diff.

Stated assumptions (to be pinned by measurement): v = 4×10⁻³ m/s, D = 10⁻¹⁰ m²/s.

**Worked example — cell-decision loop (t_s=60 s, τ_env=1 h):** L\* ≈ 12 cm, L_max ≈ 7.1 m, M_avoid ≈ **8.3×10³**. The corpus's "~10⁴ diffusion-wall avoidance" therefore *falls out of the parametric choices* — it is a derivation from (v, D, τ_env), not an independent postulate. That strengthens docs/20 §1: the number was never magic; it needed only these three constants measured once.

**Neuron-scale loop (t_s=1 ms, τ_env=50 ms):** α drops below 1 around L ≈ 10 cm at fixed τ_env — a fast loop with a short environment timescale cannot support large bodies. Nesting requires P3 to keep environments slow as bodies grow; B quantifies exactly how much slack that buys before W1 binds.

**Crossover:** τ_int = τ_diff at L_c = 4Dv ≈ 2 nm → lattice propagation beats passive diffusion everywhere biological sizes exist (this is why p_B exists and p_C is only a floor). R(L) = vL/(4D) reaches 10⁵ at cm scale.

---

## E. One allocator or many? — multiplexing priced by W2 *(prior turn, included for completeness)*

M parallel loops on shared substrate with pairwise path overlap c: κ(M,c) = ((1−c)+cM)/(1−c), and comparing against docs/17's κ_crit gives the closed form **M_max = ⌊(κ_crit − 1)(1−c)/c⌋**.

| | disjoint (0) | 30% | 50% | 80% |
|:---|:---:|:---:|:---:|:---:|
| M_max at α₀=5 | ∞ | **7** | **3** | **1** |
| M_max at α₀=20 | ∞ | 38 | 16 | 4 |

Three consequences: (1) disjoint multiplexing is free — N6's tag-overlap bound in hard form; (2) conflicting processes on overlapping paths force the level back to one allocator, so "one" emerges from W2 where interference is severe rather than being assumed; (3) **multiplexing capacity scales with budget** — slow-tracking levels host many parallel processes, fast ones must be lean. Caveat: worst case assumes conflicting goals, so M_max is an upper bound.

**Proposed addition:** P6 (multiplexing): "Within-level parallelism is bounded by interference-driven conditioning; disjoint multiplexing costs nothing." Restate P1 as a *family* of loops on shared substrate whose aggregate α (dominant process) and κ (interference-inflated) are what the scaling algebra tracks. This keeps all existing proofs intact while making "many" part of the theory.
---

## D. Extensions both directions

### D1 — Smaller systems: does a gene-regulatory loop satisfy W1?

At subcellular scale there is no microtubule lattice, so Integrate reverts to diffusion (p_C): τ_loop ≈ t_s + L²/2D. For an E. coli-scale decision (L=2 µm, D≈10⁻⁹ m²/s) the diffusion term is ~2 ms — negligible against any plausible sampling dwell. **The W1 boundary therefore collapses to τ_env > t_s:** a GRN loop runs iff its environment changes slower than one stochastic decision dwell.

| t_s ↓ / τ_env → | 10 min | 60 min | 360 min |
|:---|:---:|:---:|:---:|
| 30 s (fast switching) | α=20 runs | 120 runs | 720 runs |
| 5 min | 2.0 runs | 12 runs | 72 runs |
| 30 min | **0.33 STOPS** | 2.0 runs | 12 runs |
| 6 h (rare commitment) | **0.03 STOPS** | **0.17 STOPS** | ~1 borderline |

This is a *prediction with an existing data source*: single-cell time-lapse statistics of lac-operon switching or p53 pulses already contain the two timescales needed to test it (switching dwell vs environmental change rate). If fast-switching systems in fluctuating environments empirically show no allocation-like scoring, that would locate where nesting stops *below* the cell — a falsifiable boundary for P1/P2.

### D2 — Larger systems: an order-of-magnitude P3 table at macro scales

Estimates (ranges given; midpoints shown) of loop-time ratio r_i and env-timescale ratio s_i per adjacent level pair, with m_i = s_i/r_i checked against Study-2's ±0.28 log tolerance:

| pair | r_mid | s_mid | m_mid | full range of m | within ±0.28? |
|:---|:---:|:---:|:---:|:---:|:---:|
| neuron/synapse → minicolumn | 8.7 | 7.1 | **0.82** | [0.03, 26.7] | YES (midpoint) |
| minicolumn → cortical area | 4.7 | 11.2 | 2.37 | [0.04, 150] | no — safe direction |
| cortical area → whole brain+autonomic | 14.1 | 24.5 | 1.73 | [0.01, 600] | no — safe direction |

Honest reading: the estimates are **too coarse to confirm P3** (ranges span ±1 order of magnitude in both directions), but two things are useful. First, the midpoint pattern suggests m ≥ 1 at macro levels — budget grows with depth rather than decaying, so W1 is not the binding wall up there; κ remains the constraint. Second, **macro τ_env values ARE measurable** from existing literature and field data (physiological control loops, behavioral state dynamics), unlike microscale ones — this gives P3's designated measurement a concrete macro-scale entry point that docs/45's outreach plan does not yet cover.

**One clean anchor:** circadian entrainment has τ_loop ≈ 24 h (oscillation period) and τ_env = light–dark cycle = 24 h → **α ≈ 1, exactly at the W1 boundary**. That is why clocks phase-lock and are fragile to jet lag: budget=1 leaves no slack. A system sitting precisely at α≈1 is a natural testbed for the whole wall vocabulary.

---

## F. The basin at scale *(Approach F, added Dec 30 on request)*

`formal/scad_basin_at_scale.py` → `results/models/scad_basin_at_scale.png`. Theorem III says the basin of z* is nonempty and open; this measures it empirically instead. Model: diagonal error dynamics e_{t+1} = ((1−ξ)I − η*M)e_t with speed-optimal step η* = 2(1−ξ)/(μ_min+μ_max), which reproduces ρ* = (1−ξ)(κ−1)/(κ+1) **exactly** (verified to 1e-9); basin fraction = share of an initial-error ensemble (e₀ ~ N(0,I), d=8, seeded) with ‖e‖ < ε_floor after the budget α₀.

**Depth arm** (κ_n = 3+0.4n, docs/17's curve; α₀=5, ε_floor=0.1):

| n | κ_n | analytic residual ρ*^α₀ | MC basin fraction |
|:---:|:---:|:---:|:---:|
| 0 | 3.0 | 0.031 | **99.4%** |
| 2 | 3.8 | 0.068 | 62.7% |
| 3 | 4.2 | 0.088 | 40.1% |
| 4 | 4.6 | **0.110 — W2 binds** | **25.2%** |
| 6 | 5.4 | 0.154 | 10.3% |

The analytic first-failing level is exactly docs/17's "level 4"; the MC basin fraction decreases monotonically and crosses ~half-way at n=3–4.

**Multiplexing arm:** basins hold ≈100% up to M_max−1, then collapse just past Approach E's boundary — c=0.3: 49.7% at M=7 (=M_max) → 30.4% "basin empty" at M=8; c=0.5: 49.7% at M=3 → 15.7% at M=4.

**Reading:** W2 is not a cliff where basins vanish — it's where they stop being *robust*: typical starting states no longer converge within budget, while measure-theoretically the basin shrinks continuously (consistent with Theorem III's "nonempty and open" language; an empty basin in the operative sense = most initial conditions fail). This ties three strands together: Approach E's κ inflation, docs/17 Part 2's wall location, and Theorem III's persistence claim — one simulation, all five checks passing.

---

## Decision list (all five APPROVED by owner Dec 30 — executed; see docs/45 item 10)

1. **Adopt P6** → one row in docs/20 §2; restate P1/P2 as loop families (docs 20, 03).
2. **Promote the minimal formulation** to a canonical short doc (this file could become it); cross-link from docs/42 §2 and README's math block.
3. **Add the viable-band paragraph + derived ~10⁴ derivation** to docs/20 §1 — turns an asserted constant into a parametric result.
4. **Subcellular boundary (τ_env > t_s)** → propose as a designated measurement in docs/37/45; data already exists in single-cell time-lapse studies.
5. **Macro P3 entry point** → extend `OUTREACH_DRAFT.md` targets to physiological-control-loop timescales.

## Reproduce everything from today

```bash
python3 formal/scad_minimal_formulation.py     # Approach A: reproduces docs/17 exactly
python3 formal/scad_scale_band.py              # Approach B: viable band + figure
python3 formal/scad_multiplexing.py            # Approach E: multiplexing table + figure
python3 formal/scad_subcellular_macro.py       # Approach D: subcellular boundary + macro P3 table
python3 formal/scad_basin_at_scale.py          # Approach F: basin at scale (depth + multiplexing arms)
```

*All four scripts are deterministic, run in seconds, and attach no biological verdict weight — consistent with the corpus epistemic rules (docs/42 §4).*
