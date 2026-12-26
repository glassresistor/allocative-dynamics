# Scaling with Variable $k$ and Variable $\kappa$ by Scale
### The two uniformity assumptions hidden in $\alpha_n = \alpha_0$, made explicit — and the walls they produce

*Companion to docs 03 (U3.1 scale invariance) and 07 (§2, §4–5). Code: `formal/variable_k_by_scale.py` → `variable_k_by_scale.png`. Reproduce: `python3 formal/variable_k_by_scale.py`.*

> **Why this document exists.** The headline scaling result $\alpha_n = \alpha_0$ (U3.1) is proven under a *single uniform ratio* at every level, and the self-model quality results (Theorem I's convergence rate, stability window) depend on the condition number $\kappa$ with **no cross-level variation stated**. This document makes both into explicit functions of scale/depth and measures exactly what breaks. The short version: **$\alpha_n=\alpha_0$ is necessary but not sufficient for quality to hold at depth.** Two independent walls appear, each absent from the uniform-$k$/uniform-$\kappa$ analysis.

### Variables used in this document (defined at first use)

| Symbol | Name | Definition / meaning | Units |
|:---|:---|:---|:---|
| $\alpha$ (alpha) | regime parameter | $\tau_{\text{env}}/\tau_{\text{loop}}$ — how many integration cycles complete before the environment changes meaningfully; $\alpha>1$ means the loop runs | – |
| $\tau_{\text{loop}}$ | loop time | duration of one full Integrate→Sample→Evaluate cycle at a level; base ≈ membrane time constant $R_mC_m$ | s (ms) |
| $\tau_{\text{env}}$ | environment timescale | how fast the environment seen by a level changes meaningfully | s (ms) |
| $n$ | depth | hierarchy level index; $0$ = single base unit, $n$ = $k^n$ nestings up | – |
| $k$ | branching / size ratio | per-level spatial growth factor ($\sim10$: neuron→organism in 5–7 levels); in the uniform-$k$ theorem also the per-level timescale ratio | – |
| $r_i$ | loop-time ratio (level $i$) | $\tau_{\text{loop},i}/\tau_{\text{loop},i-1}$ — how much slower the loop gets going one level up | – |
| $s_i$ | env-timescale ratio (level $i$) | $\tau_{\text{env},i}/\tau_{\text{env},i-1}$ | – |
| $m_i$ | per-level mismatch | $s_i/r_i$; the cancellation $\alpha_n=\alpha_0$ holds **iff** $m_i=1$ at every level | – |
| $\kappa$ (kappa) | condition number | $\mu_{\max}/\mu_{\min}$ — anisotropy of the evaluation landscape $-\nabla^2E(M^*)$; higher = more ill-conditioned = slower convergence | – |
| $\mu_{\max},\mu_{\min}$ | curvature bounds | largest / smallest eigenvalue magnitude of $-\nabla^2E(M^*)$ at the fixed point | – |
| $\lambda$ | damping | coefficient in the self-map $\Phi(M)=(1-\lambda)M+\eta\nabla E(M)$; keeps updates from overshooting; $\in[0,1)$ | – |
| $\eta$ | step size | learning rate of the self-map update | – |
| $\rho(\eta)$ | contraction rate | per-step error reduction near $M^* = \max_i\lvert(1-\lambda)-\eta\mu_i\rvert$; speed-optimal $\rho^*=(1-\lambda)(\kappa-1)/(\kappa+1)$ | – |
| $\varepsilon_{\text{floor}}$ | convergence floor | residual self-model error below which tracking quality no longer improves (set by SNR) | – |
| $q$ | intermediate | $\varepsilon_{\text{floor}}^{1/\alpha_0}$; appears in the $\kappa_{\text{crit}}$ formula | – |
| $n_{\text{crit}}$ | critical depth | first level where $\alpha_n<1$ (the loop stops running) | levels |
| $\kappa_{\text{crit}}$ | maximal tolerable condition number | largest $\kappa$ that still lets a level converge within its env window | – |
| $T_{\text{adapt}}$ | adaptation time | env-cycles needed to reach $\varepsilon_{\text{floor}}$; $\to\infty$ as $\kappa\to\kappa_{\text{crit}}$ | env-cycles |
| $d$ | model capacity | dimension of the self-representation subspace | – |

---

## 0. The two hidden uniformity assumptions

The scale-invariance proof (docs 07 §2) uses two premises, both with a *single* $k$ at every level:
1. **Loop-time ratio:** $\tau_n = k\,\tau_{n-1}$ → $\tau_n = \tau_0\,k^n$.
2. **Env-timescale ratio:** $\tau_{\text{env},n} = k\,\tau_{\text{env},n-1}$ → $\tau_{\text{env},n}=\tau_{\text{env},0}\,k^n$ — the *same* $k$.

The cancellation $\alpha_n=\tau_{\text{env},n}/\tau_n=\alpha_0$ requires premise 2's ratio to equal premise 1's ratio **at every level**. Separately, Theorem I gives per-level convergence rate $\rho^*=(1-\lambda)(\kappa-1)/(\kappa+1)$ and stability window $\eta<(2-\lambda)/\mu_{\max}$ — both set by the condition number $\kappa=\mu_{\max}/\mu_{\min}$ of that level's evaluation landscape. Nothing in the corpus says $\kappa$ is the same at every level. It almost certainly isn't: bigger, more interconnected structures are typically more ill-conditioned.

We therefore treat **two quantities as curves by depth** $n$: the per-level ratio mismatch (Part 1) and the condition number $\kappa_n$ (Part 2).

---

## 1. Part 1 — Variable branching/timescale ratio: $\alpha$ drifts, and a critical depth appears

**Generalization.** Let $r_i = \tau_i/\tau_{i-1}$ be the loop-time ratio at level $i$, and $s_i = \tau_{\text{env},i}/\tau_{\text{env},i-1}$ the env-timescale ratio. Then
$$\alpha_n \;=\; \alpha_0\,\prod_{i=1}^{n}\frac{s_i}{r_i}.\tag{P1}
$$
The uniform-$k$ theorem is the special case $s_i=r_i=k\ \forall i$, where every factor is 1. Define the per-level **mismatch** $m_i = s_i/r_i$. Cancellation holds iff $m_i=1$ for all $i$; any systematic deviation compounds multiplicatively, so $\log(\alpha_n/\alpha_0)=\sum_{i\le n}\log m_i$.

**Consequence: a finite critical depth.** If $m_i<1$ on average (the loop time grows *faster* than the env timescale as you go up — e.g. higher levels integrate longer paths or slower signals while their children's cycle-completion doesn't slow as fast), then $\alpha_n$ decays with depth and crosses $\alpha=1$. Below $\alpha=1$ the loop **stops running** (fewer than one integration cycle per env change). This is a genuine scaling wall that the uniform-$k$ theorem is completely silent about — base $\alpha_0>1$ gives no protection at depth.

**Measured curves** (`variable_k_by_scale.py`, Part 1; $\alpha_0=5$):

| mismatch curve $m_i$ | $\alpha_{60}$ | critical depth $n_{\text{crit}}$ where $\alpha_n<1$ |
|:---|:---:|:---:|
| uniform $k$: $m_i=1$ (baseline) | 5.0 | — (never; invariant) |
| mild env-slower: $m_i=0.95$ | 0.23 | **32** |
| loop slows faster: $m_i=1-0.03\,i$ | 0 | **10** |
| geometric: $m_i=0.8^i$ | $2.3\times10^{-177}$ | **4** |

Even a *constant* 5% per-level mismatch ($m_i=0.95$) kills the loop by depth 32; a linear drift kills it by depth 10. The wall's location is set by $\sum\log m_i = -\log\alpha_0$ — so **larger base margin $\alpha_0$ buys more depth**, but no finite margin survives a mismatch that compounds.

**Designated measurement (falsifiable).** Measure the ratio of characteristic timescales between *adjacent* levels and compare loop-time-growth to env-timescale-growth. Uniform-$k$ predicts $m_i=1$ at every level. A systematic $m_i<1$ trend is a direct, quantitative falsification of scale invariance *independent of any $\kappa$ effect*, and it locates the depth at which nesting stops being a tracking mechanism.

**Tolerance spec (Study 2, simulation-derived — added 2026-12-22).** The designated measurement now has a quantitative precision requirement attached. `falsification_studies/study2_alpha_sensitivity.py` Monte-Carlo's the premise over $H=7$ hierarchies under three jitter models anchored to this document's calibration constraints ($\alpha_0 \in \{3,5,10\}$, $r\approx2$): under **independent** per-level ratio jitter (M1), adjacent-level timescale-ratio measurements must resolve the per-level log-ratio error to within **±0.28 (~±32% multiplicative)** for top-level W1 failure probability ($\alpha_n<1$) to stay below 5% at $\alpha_0=5$. Under **coupled/coarse-grained tracking** (M2 — env timescales track loop times in step even when absolute values deviate from geometric $k^n$), the required precision relaxes substantially: only ratio *matching* ($m_i\approx1$) matters, not equal ratios. This refines the premise framing above — "the same $k$" is stronger than necessary; per-level $m_i\approx1$ suffices — and it gives the designated measurement a discriminating edge: whether observed $s_i/r_i$ deviations are common-mode (M2) or independent (M1) determines which variant of the invariance claim biology supports. Under pessimistic systematic drift (M3, $\mu_d=-0.15..-0.3$), finite critical depth appears at levels 5–7 depending on $\alpha_0$, matching Part 1's consequence quantitatively.

*Honesty note: these are sensitivity maps of assumed jitter models, not empirical calibration — the σ values carry no biological weighting until the designated measurement exists.* Reproduce: `python3 falsification_studies/study2_alpha_sensitivity.py` → verdicts and figures in `results/falsification/study2_alpha_sensitivity/REPORT.md`.

> **Instrumentation update (Dec 2026).** Minimal timescale measurement infrastructure has been added to the particle-brain simulation as an internal proof-of-concept for P3 validation. The module (`particle-brain/src/timescales.rs`, committed in that sub-repo at `c2796f2`) provides per-brain EMA-smoothed τ_loop proxies via signal-rate tracking and neighbor-change-rate aggregation as τ_env indicators, with parent-child lineage logging through genome-copy events for m_i ratio computation. Current status: measurement infrastructure compiles and passes unit tests (12/12 lib); full functionality requires wiring lifecycle event returns + spatial neighbor population + output serialization, documented in the root repo's `P3_MEASUREMENT_PLAN.md`. This enables testing whether self-similar timescale structure emerges naturally from nested adaptive systems with genome-copy inheritance before committing to biological data collection. See also `OUTREACH_DRAFT.md` for researcher contacts targeting direct τ_env measurements at matched hierarchy levels.

---

## 2. Part 2 — Variable condition number: a quality wall even when $\alpha$ is invariant

This is the deeper result. Suppose Part 1's premise holds ($\alpha_n=\alpha_0$, loop runs everywhere). That still does **not** guarantee each level *converges within its env window*, because convergence speed depends on $\kappa_n$.

**Setup.** At level $n$, the speed-optimal per-step contraction is $\rho_n=(1-\lambda)(\kappa_n-1)/(\kappa_n+1)$. The environment changes once per $\alpha_0$ loop cycles, so the step budget before the target moves is $T\approx\alpha_0$ (constant across levels — that's exactly what invariance gives). Residual error after the budget:
$$\varepsilon_n \;=\; \rho_n^{\,\alpha_0}.\tag{P2}
$$
A level **converges in time** iff $\varepsilon_n < \varepsilon_{\text{floor}}$.

**Closed-form maximal tolerable condition number.** Setting $\varepsilon_n=\varepsilon_{\text{floor}}$ and solving for $\kappa$:
$$\boxed{\;\kappa_{\text{crit}}(\alpha_0,\,\varepsilon_{\text{floor}}) \;=\; \frac{(1-\lambda)+q}{(1-\lambda)-q},\qquad q = \varepsilon_{\text{floor}}^{\,1/\alpha_0}\;}\tag{P3}
$$
If **any** level has $\kappa_n > \kappa_{\text{crit}}$, that level cannot converge within its env window — a **quality wall** that exists even though $\alpha$ is perfectly invariant. This is the precise sense in which $\alpha_n=\alpha_0$ is *necessary but not sufficient*: it fixes the *budget*, not the *speed of using it*.

**Measured curves** (`variable_k_by_scale.py`, Part 2; $\lambda=0$, $\alpha_0=5$, $\varepsilon_{\text{floor}}=0.1$ → $\kappa_{\text{crit}}=4.42$):

| $\kappa_n$ curve | $\kappa_{60}$ | first level that fails to converge in time |
|:---|:---:|:---:|
| constant $\kappa=3$ (< $\kappa_{\text{crit}}$) | 3.0 | — (quality invariant) |
| linear in depth: $3+0.4\,n$ | 27 | **4** |
| power in size: $3\cdot2^{0.15 n}$ ($L_n\sim k^n$, $\kappa\sim L^\gamma$) | 1536 | **4** |
| saturating: $3\to50$ (time-const 8) | 50.0 | **1** |

The tolerable window is *tight*: with $\alpha_0=5$ and a 90%-convergence floor, every level must have $\kappa<4.42$. Mild ill-conditioning at depth destroys quality within a few levels.

**Adaptation time diverges at the wall.** The env-cycles needed to reach $\varepsilon_{\text{floor}}$ is $T_{\text{adapt}}=\log(\varepsilon_{\text{floor}})/(\alpha_0\log\rho_n)$, which $\to\infty$ as $\kappa_n\to\kappa_{\text{crit}}$:

| $\kappa_n$ | 2.0 | 3.0 | 4.0 | 4.33 ($=0.98\,\kappa_{\text{crit}}$) | 4.64 ($>\kappa_{\text{crit}}$) |
|:---:|:---:|:---:|:---:|:---:|:---:|
| $T_{\text{adapt}}$ (env-cycles) | 0.42 | 0.66 | 0.90 | 0.98 | 1.05 (fails) |

**Connection to Theorem C.** The steady-state ceiling $\bar f(\alpha_n)$ is invariant (since $\alpha_n=\alpha_0$), so the *ceiling* survives nesting. But the *time to reach it* at level $n$ grows without bound as $\kappa_n\to\kappa_{\text{crit}}$. The correct evolutionary quantity — **ceiling × timescale** (docs 07 §5) — therefore degrades by depth even when the ceiling alone does not. Ill-conditioning at scale is a first-order cost on exactly the quantity that selects.

**Regime dependence ($\kappa_{\text{crit}}$ table).** Slower-tracking regimes are more robust to ill-conditioning (more cycles per env change → larger budget):

| $\alpha_0$ ↓ / $\varepsilon_{\text{floor}}$ → | 0.10 | 0.50 |
|:---:|:---:|:---:|
| 1.5 | 1.55 | 4.41 |
| 3.0 | 2.73 | 8.70 |
| 5.0 | **4.42** | 14.45 |
| 20.0 | 17.39 | 57.71 |

So the theory makes a sharp, testable tradeoff: **a level that tracks slowly (large $\alpha_0$) can tolerate a far more ill-conditioned landscape than one that tracks fast.** This is a concrete prediction about where in the hierarchy quality should degrade first — the fastest-tracking levels, not the largest.

---

## 3. The combined statement

Quality holds at depth **iff both**:
1. **Ratio uniformity (Part 1):** $\sum_{i\le n}\log(s_i/r_i)$ stays above $-\log\alpha_0$ — i.e. loop-time-growth and env-timescale-growth stay matched to within the base margin, at every level.
2. **Condition-number bound (Part 2):** $\kappa_n < \kappa_{\text{crit}}(\alpha_0,\varepsilon_{\text{floor}})$ for every level $n$.

The original corpus asserts neither; both are *measurable* properties of a real hierarchy. The uniform-$k$/uniform-$\kappa$ theorem is the idealized corner where both hold with slack. Every realistic deviation produces one of two walls — a **loop-stops wall** (Part 1, $\alpha_n<1$) or a **quality-degrades wall** (Part 2, $\kappa_n>\kappa_{\text{crit}}$) — and the *first* wall hit is the effective scaling limit of that hierarchy. *(Evidence status update, Dec 2026: the α-wall now has one independent quantitative reproduction — docs/36 (galactose dataset, perfect CV separation at α=1). The κ-wall remains untested by external data; note that the spectral-capacity literature (arXiv:2612.36720, App. B) independently finds "more previous tasks need not imply greater interference" — a U3′-flavored caveat that capacity decay is not automatic in $\kappa_n$. See docs/37 ledger.)*

**Interpretation.** This sharpens docs 07's central claim from "nesting scales quality for free" to the precise statement: **nesting removes the diffusion wall (the $L^2$ degradation) but not a conditioning wall.** Biology must either (a) keep per-level condition numbers bounded ($\kappa_n<\kappa_{\text{crit}}$) — e.g. via local normalization, compartmentalization, or the eligibility-trace forgetting that keeps effective rank low — or (b) accept that deep levels track more slowly and pay for it in adaptation time. The theory now says *which* failure to look for and *at what depth*, rather than assuming it away.

---

## 4. Real-world estimates (biological calibration)

The closed forms above have three free inputs — $\alpha_0$, the per-level mismatch $m_i$, and the per-level condition number $\kappa_n$. This section anchors each to a named biological quantity so the numbers are order-of-magnitude real, not arbitrary. All values are derived below and asserted in `formal/variable_k_by_scale.py` (Part 3); a lab/simulation test replaces them with measurements.

**Calibration table.**

| Quantity | Biological anchor | Estimate | Key assumption |
|:---|:---|:---|:---|
| $\tau_{\text{loop,base}}$ | single-neuron membrane time constant $\tau_m=R_mC_m$ (cortical pyramidal ~10–50 ms) | **~20 ms** | one Integrate→Sample→Evaluate cycle ≈ one membrane-time-constant integration window |
| $r$ (effective loop-time ratio/level) | lobe-level dynamics are s-to-minutes, not 33 min (below) | **~2**, *not* $k_{\text{spatial}}\sim10$ | parallelism across children compresses the per-level slowdown well below the spatial branching factor |
| $\alpha_0=\tau_{\text{env}}/\tau_{\text{loop}}$ | sensory integration window (~100–200 ms) ÷ membrane time constant (~20 ms) | **~3–10 (central 5)** | loop must run ($\alpha_0>1$); env changes on tens-to-hundreds of ms |
| $m_i=s_i/r_i$ | whether higher levels' environments slow in step with loop time | **unknown sign — the measurement** | self-similar ⇒ $m_i=1$; timescale compression ⇒ $m_i<1$ |
| $\kappa_n$ | anisotropy of a level's evaluation/response landscape (sharp vs flat tuning directions) | **~10–50 plausible** for tuned populations | condition number of $-\nabla^2E$ ≈ ratio of steepest to flattest response direction |
| $\varepsilon_{\text{floor}}$ | precision below which the environment's own noise dominates; ~1/SNR | **~0.1 (SNR~10)** | diminishing returns in self-model precision near 1/SNR |

**Why $r$ is ~2 and not $k_{\text{spatial}}\sim10$.** If the loop time grew by the *spatial* branching factor each level ($r=10$), a 5-level hierarchy's top would run at $\tau_{\text{base}}\cdot10^{5}\approx3\times10^{6}$ ms ≈ **33 minutes** per cycle — absurd for lobe dynamics. Real higher levels integrate *in parallel* across many children, so the effective per-level slowdown is far smaller. Requiring the level-5 loop to be seconds-scale gives $r\approx2$ ($\tau_{\text{top}}\approx0.6$ s). This is a calibration constraint, not a theorem: **$r$ must be measured, not assumed equal to $k$.** It is also exactly the quantity Part 1 tests — if $r$ and $s$ do not match, $\alpha$ drifts.

**Critical depth for a real brain.** With $\alpha_0=5$, the loop-stops wall sits at $n_{\text{crit}}=\ln(\alpha_0)/\ln(1/m)$:

| per-level mismatch $m$ | $n_{\text{crit}}$ (levels) |
|:---:|:---:|
| 0.95 (mild) | 31 |
| 0.90 | 15 |
| 0.85 | 10 |
| **0.80** | **7.2** |
| 0.70 | 4.5 |
| 0.50 (strong) | 2.3 |

A biological hierarchy is only ~5–7 levels deep. So a *mild* constant mismatch ($m=0.95$) never bites within a real brain — the wall is at depth 31. **To falsify scale invariance in an actual 5–7 level brain, the per-level timescale compression must reach $m\lesssim0.8$** (loop time grows >20%/level faster than the environment slows), which puts the loop-stops wall right at the top of the hierarchy. That is a sharp, quantitative threshold for the measurement: we are not looking for *some* mismatch, we are looking for **at least ~20%/level sustained compression**.

**The condition-number tension (the honest problem).** The quality-wall criterion is *tight*. At the base level ($\alpha_0=5$), $\kappa_{\text{crit}}\approx4.4$ ($\varepsilon_{\text{floor}}=0.1$) or 14.5 ($\varepsilon_{\text{floor}}=0.5$). Plausible condition numbers for sharply-tuned neural populations are ~10–50 — **at or above the base-level wall.** Taken at face value, the theory predicts that fast-tracking, sharply-tuned levels should *not* converge within their environment window unless one of three things is true:

1. **Effective $\kappa$ is actively bounded** below the raw anisotropy — by compartmentalization, gain normalization, or the eligibility-trace forgetting (N3) that keeps effective rank low;
2. **Deep/fast levels track more slowly** (larger $\alpha_0$), which raises $\kappa_{\text{crit}}$ ($\alpha_0=20 \Rightarrow \kappa_{\text{crit}}\approx17$–58); or
3. **$\varepsilon_{\text{floor}}$ is looser** where precision does not buy quality ($\varepsilon_{\text{floor}}=0.5$ relaxes the wall ~3×).

This is not a flaw to hide — it is the theory's most informative prediction: *if* real per-level $\kappa$ exceeds $\kappa_{\text{crit}}$ and *none* of the three relief mechanisms operate, then tracking quality should measurably degrade at specific, predictable depths (fastest-tracking levels first). Measuring whether the relief mechanisms actually bound $\kappa$ is itself a test.

---

## 5. Test protocols (lab + simulation)

Each protocol states what to measure, how, and the **disconfirmation condition** — the observation that would falsify the corresponding claim. Simulation tests double as an internal consistency check: they must reproduce the closed forms ($n_{\text{crit}}$, $\kappa_{\text{crit}}$) before any biological number is trusted.

### 5.1 Simulation (run first — validates the math, cheap)

> **Status: RUN and PASSING (5/5).** `formal/s1_s4_hierarchy_sim.py` builds a nested hierarchy where each level runs the actual damped self-map iterates on a diagonal quadratic landscape with its own $\kappa_n$ and update budget $B_n=\lfloor\alpha_n\rfloor$. It reproduces every closed form from first-principles dynamics: S1 measured divergence depth equals $\lceil n_{\text{crit}}\rceil$ for all five mismatch curves (32/16/10/8/5 vs 31.4/15.3/9.9/7.2/4.5); S2 simulated residual matches analytic $\rho^{\alpha_0}$ to **0.0000** relative deviation and locates the wall at $\kappa=4.424$ vs closed-form $4.419$; S3 confirms fastest-first degradation; S4 shows gain-normalization recedes the wall ($g_{\text{needed}}=0.935$, $\kappa_{\text{eff}}=4.18<\kappa_{\text{crit}}$). Artifacts: `s1_s4_hierarchy_sim.png`, `s1_s4_results.json`, `s1_s4_results.md`. Reproduce: `python3 formal/s1_s4_hierarchy_sim.py`.

Extend the clean lattice/MAP twin (`n1n2_retest.py`) into a *nested* hierarchy of depth $n$ with **per-level** $r_i$, $s_i$, and $\kappa_n$ as free inputs. Then:
- **S1 — critical-depth check.** Sweep constant mismatch $m$; measure the depth where tracking quality (alignment or decoding accuracy) collapses to $\alpha<1$. **Must match** $n_{\text{crit}}=\ln(\alpha_0)/\ln(1/m)$. *Disconfirmation:* simulated collapse at a depth inconsistent with the closed form → the analytic identity (P1) is misapplied.
- **S2 — quality-wall check.** Fix $\alpha$ invariant; sweep $\kappa_n$ by level; measure residual error $\varepsilon_n=\rho_n^{\alpha_0}$. **Must match** the wall at $\kappa_{\text{crit}}(\alpha_0,\varepsilon_{\text{floor}})$. *Disconfirmation:* no sharp transition at $\kappa_{\text{crit}}$ → the step-budget $T\approx\alpha_0$ assumption is wrong.
- **S3 — fastest-first degradation.** Set $\kappa_n$ scale-invariant but $\alpha_0$ varying by level; verify quality degrades first at the smallest-$\alpha_0$ levels, per the $\kappa_{\text{crit}}(\alpha_0)$ table.
- **S4 — relief mechanisms.** Add eligibility-trace forgetting / gain normalization to a high-$\kappa$ level; measure whether *effective* $\kappa$ is bounded below raw anisotropy and the wall recedes. This directly tests hypothesis 1 above in silico.

### 5.2 Lab (the designated empirical measurements)

- **L1 — timescale-ratio trend (Part 1).** Record multi-electrode activity across a cortical hierarchy; estimate each level's characteristic timescale $\tau$ (from LFP/population power spectrum, autocorrelation decay, or drift-diffusion integration fits). Compute adjacent-level ratios $r_i$ (loop/integration) and $s_i$ (env) and the mismatch $m_i=s_i/r_i$. **Predict:** $m_i\approx1$ (scale invariance). **Disconfirmation:** a sustained $m_i\lesssim0.8$ trend → scale invariance is false *in this brain*, with $n_{\text{crit}}$ located directly from $\sum\log m_i=-\log\alpha_0$. A first-pass estimate can come from published timescale atlases (integration windows lengthen with hierarchical level) before any new recording.
- **L2 — condition number by depth (Part 2).** Drive each level with structured (white-noise or multi-sine) input; fit a local quadratic response surface (Volterra/kernel estimation or a linear-nonlinear model); form the Hessian of the fitted evaluation/response function and take $\kappa_n=\lambda_{\max}/\lambda_{\min}$. **Predict:** either a bounded plateau $\kappa_n<\kappa_{\text{crit}}$, or a crossover at a specific depth where decoding/tracking accuracy drops. **Disconfirmation:** $\kappa_n>\kappa_{\text{crit}}$ at some depth with *no* accompanying quality drop → the quality-wall claim (Part 2) is false for that substrate.
- **L3 — causal slowdown.** Pharmacologically slow one level's conduction/integration (e.g. reduce Na⁺-channel conductance, or mild cooling to slow $\tau_m$) so that $r_i$ at that level increases; measure whether downstream tracking degrades at the predicted depth. This converts L1 from correlational to causal and tests the critical-depth prediction directly. **Disconfirmation:** no downstream degradation consistent with $n_{\text{crit}}$ despite a confirmed local slowdown.
- **L4 — fastest-first test.** Compare tracking quality across levels that differ in $\alpha_0$ but have similar $\kappa$; verify degradation is greatest at the fastest-tracking (smallest-$\alpha_0$) level, per the $\kappa_{\text{crit}}(\alpha_0)$ table.

**Sequencing.** Run S1–S4 first (deterministic, reproduce the closed forms). Then L1/L2 on existing or new hierarchical data to locate $m_i$ and $\kappa_n$. Only if both point to a wall within 5–7 levels do L3/L4 causal tests follow — they are the expensive, decisive step and are only worth running when the cheap measurements predict a wall in-range.

---

## 6. Honest scope

- Part 1's identity (P1) is **rigorous** algebra; the critical-depth numbers are exact for the stated $m_i$ curves. The biological claim (that biology's $m_i$ deviate from 1) is *not* established — it is the designated measurement.
- Part 2's $\kappa_{\text{crit}}$ closed form (P3) is **rigorous** for the scalar speed-optimal rate; the per-level curves are illustrative shapes, not fitted to any organism. The step-budget $T\approx\alpha_0$ assumes the self-map iterates once per loop cycle — a modeling choice stated here, not a theorem.
- Neither part claims necessity of nesting or consciousness. They locate *where* and *why* a nested tracker can fail at depth, and convert two hidden uniformity assumptions into measurable quantities with explicit disconfirmation conditions.
