# Scaling with Variable $k$ and Variable $\kappa$ by Scale
### The two uniformity assumptions hidden in $\alpha_n = \alpha_0$, made explicit — and the walls they produce

*Companion to docs 03 (U3.1 scale invariance) and 07 (§2, §4–5). Code: `formal/variable_k_by_scale.py` → `variable_k_by_scale.png`. Reproduce: `python3 formal/variable_k_by_scale.py`.*

> **Why this document exists.** The headline scaling result $\alpha_n = \alpha_0$ (U3.1) is proven under a *single uniform ratio* at every level, and the self-model quality results (Theorem I's convergence rate, stability window) depend on the condition number $\kappa$ with **no cross-level variation stated**. This document makes both into explicit functions of scale/depth and measures exactly what breaks. The short version: **$\alpha_n=\alpha_0$ is necessary but not sufficient for quality to hold at depth.** Two independent walls appear, each absent from the uniform-$k$/uniform-$\kappa$ analysis.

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

The original corpus asserts neither; both are *measurable* properties of a real hierarchy. The uniform-$k$/uniform-$\kappa$ theorem is the idealized corner where both hold with slack. Every realistic deviation produces one of two walls — a **loop-stops wall** (Part 1, $\alpha_n<1$) or a **quality-degrades wall** (Part 2, $\kappa_n>\kappa_{\text{crit}}$) — and the *first* wall hit is the effective scaling limit of that hierarchy.

**Interpretation.** This sharpens docs 07's central claim from "nesting scales quality for free" to the precise statement: **nesting removes the diffusion wall (the $L^2$ degradation) but not a conditioning wall.** Biology must either (a) keep per-level condition numbers bounded ($\kappa_n<\kappa_{\text{crit}}$) — e.g. via local normalization, compartmentalization, or the eligibility-trace forgetting that keeps effective rank low — or (b) accept that deep levels track more slowly and pay for it in adaptation time. The theory now says *which* failure to look for and *at what depth*, rather than assuming it away.

---

## 4. Falsifiable predictions (measurements, not reinterpretations)

1. **Ratio mismatch trend.** Measure adjacent-level timescale ratios; fit $m_i=s_i/r_i$. Predict $m_i=1$ (uniform). A monotonic $m_i<1$ trend falsifies scale invariance and gives $n_{\text{crit}}$ directly from $\sum\log m_i=-\log\alpha_0$.
2. **Condition number by depth.** Estimate per-level $\kappa_n$ (e.g. from the spectrum of each level's evaluation/response Jacobian). Predict either a bounded plateau below $\kappa_{\text{crit}}$, or a crossover at a specific depth where tracking quality measurably degrades.
3. **Fastest-first degradation.** If $\kappa_n$ is roughly scale-invariant but $\alpha_0$ varies by level, quality should degrade first at the *fastest-tracking* (smallest-$\alpha_0$) levels, per the $\kappa_{\text{crit}}(\alpha_0)$ table — not at the largest.

---

## 5. Honest scope

- Part 1's identity (P1) is **rigorous** algebra; the critical-depth numbers are exact for the stated $m_i$ curves. The biological claim (that biology's $m_i$ deviate from 1) is *not* established — it is the designated measurement.
- Part 2's $\kappa_{\text{crit}}$ closed form (P3) is **rigorous** for the scalar speed-optimal rate; the per-level curves are illustrative shapes, not fitted to any organism. The step-budget $T\approx\alpha_0$ assumes the self-map iterates once per loop cycle — a modeling choice stated here, not a theorem.
- Neither part claims necessity of nesting or consciousness. They locate *where* and *why* a nested tracker can fail at depth, and convert two hidden uniformity assumptions into measurable quantities with explicit disconfirmation conditions.
