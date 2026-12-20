# Theorems I & III — Completed Proofs (plus the Tension Theorem)
### Self-model existence, basin of attraction, and the robustness-weighted speed optimum

**Status: PROVEN.** Previously these were "open theorems with proof directions specified" (`open_theorems.py`, `PROOF_DIRECTIONS.md`). This document closes them. Every algebraic claim is verified symbolically (sympy) in `theorems_I_III_verify.py`; every dynamical claim is verified numerically (numpy) in the same file. Run it: `python3 formal/theorems_I_III_verify.py`.

**What changed from the sketch.** Two corrections are made relative to the earlier informal statements, both of which make the result *stronger and more honest*:
1. The "basin volume $V\sim 2^d/|\det J_\Phi|$" is presented precisely as a **local linearized scale** (the exact one-step preimage volume of a unit region), not as the true nonlinear basin volume. The true basin is shown nonempty and open; its full measure requires global analysis we do not claim.
2. The "faster loops shrink the basin" tension is restated in the only form that is actually true and provable: the **tracking bias / misadjustment-variance tradeoff**, which has a genuine interior optimum. (The naive $|\det J|$-shrinking story is *false* — stronger contraction makes the local preimage *larger*, not smaller. See §4.)

---

## 0. Shared setup and assumptions

Let $E:\mathcal{D}\to\mathbb{R}$ be the retrospective evaluation function on an open convex set $\mathcal{D}\subset\mathbb{R}^d$. The self-map is **damped gradient ascent** on $E$:

$$\Phi(M) \;=\; (1-\lambda)\,M \;+\; \eta\,\nabla E(M), \qquad \lambda\in[0,1),\ \eta>0,$$

which is exactly the quadratic-case update from `docs/07` ($J_\Phi=(1-\lambda)I-\eta A$) written in general form. The damped fixed point satisfies $M=(1-\lambda)M+\eta\nabla E(M)$, i.e. $\nabla E(M)=\tfrac{\lambda}{\eta}M$ — the maximizer of the regularized concave functional $E(M)-\tfrac{\lambda}{2\eta}\|M\|^2$.

**Assumptions (stated, not hidden):**
- **(A1) Strong concavity with uniform Hessian bounds.** $E\in C^2$, and $\exists\ 0<\mu_{\min}\le\mu_{\max}$ such that for all $M\in\mathcal{D}$:
$$-\mu_{\max}\,I \;\preceq\; \nabla^2 E(M) \;\preceq\; -\mu_{\min}\,I .$$
(Eigenvalues of $-\nabla^2E$ lie in $[\mu_{\min},\mu_{\max}]$. This is the "local concavity of evaluation" condition from Theorem I's original statement, made uniform.)
- **(A2) Interior maximizer exists.** $\mathcal{D}$ is bounded and $E$ attains its maximum at an interior point $M^*\in\mathcal{D}$. (For the quadratic case this holds automatically when $A\succ0$; in general it is a compactness/coercivity condition we assume rather than derive.)
- **(A3) Loop runs.** $\alpha_0>1$ (U3.1), so the self-map is actually iterated — the fixed point, if stable, is reached.

Write $\kappa=\mu_{\max}/\mu_{\min}\ge1$ (condition number of $-\nabla^2E$ at $M^*$).

---

## 1. Theorem I — Self-model existence: unique stable fixed point

**Statement.** Under (A1)–(A3), the self-map $\Phi$ has **exactly one** fixed point $M^*$ in $\mathcal{D}$. It is locally asymptotically stable **if and only if**
$$0<\eta<\frac{2-\lambda}{\mu_{\max}},$$
and in a neighborhood of $M^*$ the iterates contract at rate
$$\rho(\eta)\;=\;\max_{i}\,\big|(1-\lambda)-\eta\,\mu_i\big|\;<\;1,$$
where $\mu_i$ are the eigenvalues of $-\nabla^2E(M^*)$. The **speed-optimal** step is
$$\eta^{*}_{\text{speed}}=\frac{2(1-\lambda)}{\mu_{\max}+\mu_{\min}}, \qquad \rho^{*}=\frac{(1-\lambda)(\kappa-1)}{\kappa+1} .$$

### 1.1 Uniqueness

**Proof.** A fixed point of $\Phi$ satisfies $M=(1-\lambda)M+\eta\nabla E(M)$, i.e. $\nabla E(M)=\tfrac{\lambda}{\eta}M$, so $M$ maximizes
$$\widetilde E(M)\;=\;E(M)-\tfrac{\lambda}{2\eta}\|M\|^2 .$$
$E$ is strictly concave (A1) and $-\tfrac{\lambda}{2\eta}\|M\|^2$ is concave (strictly, if $\lambda>0$); a sum of a strictly concave and a concave function is strictly concave. Hence $\widetilde E$ is **strictly concave** on the convex set $\mathcal{D}$, so it has **at most one** maximizer: if $M_1\ne M_2$ both maximized $\widetilde E$, strict concavity gives $\widetilde E(\tfrac{M_1+M_2}{2})>\tfrac12(\widetilde E(M_1)+\widetilde E(M_2))=\max$, a contradiction. Existence is (A2). Therefore $\Phi$ has exactly one fixed point, $M^*$. ∎

*(Quadratic special case: $E(M)=-\tfrac12 M^{\!T}AM+b^{\!T}M$, $A\succ0$. Fixed point $(A+\tfrac{\lambda}{\eta}I)M^*=b$; the matrix is positive definite, so the solution is unique. This is exactly `open_theorems.py`.)*

### 1.2 Stability bound

**Proof.** The Jacobian of $\Phi$ at any $M$ is $J_\Phi(M)=(1-\lambda)I+\eta\,\nabla^2E(M)$. At $M^*$, the eigenvalues of $\nabla^2E(M^*)$ are $-\mu_i$ with $\mu_i\in[\mu_{\min},\mu_{\max}]$ (A1), so the eigenvalues of $J_\Phi(M^*)$ are
$$\sigma_i(\eta)=(1-\lambda)-\eta\,\mu_i .$$
By the discrete-time linearization theorem, $M^*$ is locally asymptotically stable $\iff$ the spectral radius $\max_i|\sigma_i(\eta)|<1$. We bound this:
- **Upper side:** $\sigma_{\min}=(1-\lambda)-\eta\mu_{\min}<1$ since $\lambda+\eta\mu_{\min}>0$. Always satisfied.
- **Lower side:** need $\sigma_{\max}=(1-\lambda)-\eta\mu_{\max}>-1\iff \eta\mu_{\max}<2-\lambda\iff \boxed{\eta<\tfrac{2-\lambda}{\mu_{\max}}}$.

Both hold $\iff 0<\eta<(2-\lambda)/\mu_{\max}$. ∎

### 1.3 Convergence rate and speed-optimal step

**Proof.** In a neighborhood of $M^*$, $\|M_{t+1}-M^*\le\rho(\eta)\|M_t-M^*\|$ with $\rho(\eta)=\max_i|(1-\lambda)-\eta\mu_i|$ (spectral radius of the symmetric $J_\Phi(M^*)$). The two binding extremes are $\mu_{\min}$ and $\mu_{\max}$. For $\eta>(1-\lambda)/\mu_{\max}$, $\sigma_{\max}<0$ and
$$\rho(\eta)=\max\big((1-\lambda)-\eta\mu_{\min},\ \eta\mu_{\max}-(1-\lambda)\big).$$
This is minimized when the two terms are equal:
$$(1-\lambda)-\eta\mu_{\min}=\eta\mu_{\max}-(1-\lambda)\iff \eta^{*}_{\text{speed}}=\frac{2(1-\lambda)}{\mu_{\max}+\mu_{\min}},$$
giving $\rho^{*}=(1-\lambda)-\eta^{*}\mu_{\min}=\dfrac{(1-\lambda)(\mu_{\max}-\mu_{\min})}{\mu_{\max}+\mu_{\min}}=\dfrac{(1-\lambda)(\kappa-1)}{\kappa+1}$. One checks $\eta^{*}_{\text{speed}}>(1-\lambda)/\mu_{\max}$ (since $\mu_{\max}>\mu_{\min}$), so the balance point is in the oscillatory regime where both terms are positive. This is the classical Chebyshev/optimal-gradient-descent rate, recovered here for the damped self-map. ∎

**Interpretation (why this is a *self-model*, not just convergence).** $M^*$ is the unique persistent fixed point of a **self-referential** map — $E$ scores $M$ against the outcome of $M$'s own action, so the update depends on $M$ through both the gradient and the evaluated outcome. A stable, *unique* such fixed point is a **persistent self**: the representation converges to "the best model of myself acting on this body," and no other attractor competes with it. That uniqueness + stability is precisely the structural seed the theory calls a self-model (Theorem I's role in `docs/07` §4).

---

## 2. Theorem III — Basin of attraction: nonempty, open, and its local scale

**Statement.** Under (A1)–(A3) with $\eta$ in the stable range of Theorem I:
- **(III-a)** The basin $\mathcal{B}(M^*)=\{M_0:\Phi^{t}(M_0)\to M^*\}$ is **nonempty and open** (it contains an open neighborhood of $M^*$).
- **(III-b)** The Jacobian determinant at the fixed point is exactly
$$|\det J_\Phi(M^*)|\;=\;\prod_{i=1}^{d}\big|(1-\lambda)-\eta\,\mu_i\big| ,$$
and the **one-step preimage** of any region $R$ under the linearized map has volume $\operatorname{vol}(R)/|\det J_\Phi(M^*)|$. In particular the preimage of the unit cube $[-1,1]^d$ (volume $2^d$) has local scale
$$V_{\text{local}}(\eta)\;=\;\frac{2^{d}}{\prod_i|(1-\lambda)-\eta\mu_i|} .$$
This is a rigorous statement about the *linearized* dynamics; it is an **estimate** for the true nonlinear basin, which we do not fully compute.

### 2.1 (III-a) Nonempty and open

**Proof.** Local asymptotic stability (Theorem I.2) gives an open neighborhood $U$ of $M^*$ such that $\forall M_0\in U$, $\Phi^t(M_0)\to M^*$. Thus $U\subseteq\mathcal{B}(M^*)$, so $\mathcal{B}$ is **nonempty**. For openness: take any $M_0\in\mathcal{B}$. Then $\exists t$ with $\Phi^t(M_0)\in U$. The map $\Phi^t$ is continuous (composition of $C^1$ maps), so $U$'s preimage under $\Phi^t$ is an open neighborhood $W$ of $M_0$ with $\Phi^t(W)\subseteq U$; hence $W\subseteq\mathcal{B}$. So every point of $\mathcal{B}$ has a neighborhood in $\mathcal{B}$ — $\mathcal{B}$ is **open**. ∎

*(Honest scope: we do **not** claim $\mathcal{B}$ is dense or all of $\mathcal{D}$; that requires global contraction, which strong concavity on a convex domain gives only under additional one-sided Lipschitz conditions. The nonempty+open result is what the stability theorem licenses.)*

### 2.2 (III-b) Determinant and local volume identity

**Proof.** $J_\Phi(M^*)=(1-\lambda)I+\eta\nabla^2E(M^*)$ is symmetric with eigenvalues $(1-\lambda)-\eta\mu_i$, so $|\det J_\Phi|=\prod_i|(1-\lambda)-\eta\mu_i|$ (product of eigenvalues). For an invertible linear map $J$, the change-of-variables formula gives $\operatorname{vol}(J^{-1}R)=\operatorname{vol}(R)/|\det J|$; with $R=[-1,1]^d$, $\operatorname{vol}(R)=2^d$. ∎

**Why this is *not* the robustness measure (correction to the sketch).** Note $V_{\text{local}}$ **increases** as $\eta\to(1-\lambda)/\mu_{\max}$ (a factor hits $0$, $|\det J|\to0$, preimage $\to\infty$): *stronger* local contraction makes the one-step preimage *larger*. So "larger $\eta$ shrinks the basin" is **false** under this measure. Robustness of a *maintained* self against ongoing perturbation is governed instead by the steady-state variance of the perturbed fixed point, which is handled correctly in §3 (Tension). The corpus's earlier one-line "$V\sim2^d/|\det J|$" is retained only as this local scale, explicitly labeled.

---

## 3. Tension Theorem — robustness-weighted speed has an interior optimum

This is the deep result the sketch called "the tension theorem," now stated in its provable form.

**Model.** The self-model $m_t$ tracks a target $m^*_t$ that **drifts** by $\delta>0$ per step (environment non-stationarity) and is hit by i.i.d. perturbation $\xi_t$ of variance $\sigma^2$. Linearizing the damped ascent around the moving optimum (curvature $\mu$, damping folded in) gives the scalar error dynamics
$$e_{t+1}\;=\;(1-\eta\mu)\,e_t\;-\;\delta\;+\;\xi_t, \qquad e_t=m_t-m^*_t .$$

**Statement.** The steady-state cost $C(\eta)=\underbrace{\delta^2/(\eta^2\mu^2)}_{\text{bias}^2\ (\text{lag})}\;+\;\underbrace{\sigma^2/(\eta\mu(2-\eta\mu))}_{\text{misadjustment variance}}$ has a **unique interior minimum** $\eta^{*}\in(0,2/\mu)$. It is **never at an endpoint**, and it shifts monotonically:
$$\frac{\partial \eta^{*}}{\partial \sigma}>0\ \text{is false; instead } \eta^{*}\downarrow\text{ as }\sigma\uparrow, \qquad \eta^{*}\uparrow\text{ as }\delta\uparrow .$$
That is: **more noise → slower (more stable) optimum; more drift → faster (less-lag) optimum.** The robustness-weighted optimum is a *balance*, not maximum speed.

### 3.1 Proof (scalar, rigorous)

**Bias.** Taking expectations in the steady state, $\mathbb{E}[e]=(1-\eta\mu)\mathbb{E}[e]-\delta$ $\Rightarrow$ $\mathbb{E}[e]=-\delta/(\eta\mu)$, so $\text{bias}^2=\delta^2/(\eta^2\mu^2)$ — strictly **decreasing** in $\eta$.

**Variance.** The zero-mean part $v_{t+1}=(1-\eta\mu)v_t+\xi_t$ has steady-state variance $\sigma^2/(1-(1-\eta\mu)^2)=\sigma^2/(\eta\mu(2-\eta\mu))$ — strictly **increasing** in $\eta$ on $(0,2/\mu)$ (the stability range).

**Interior minimum.** $C(\eta)\to\infty$ as $\eta\to0^+$ (bias term $\sim\eta^{-2}$) and $C(\eta)\to\infty$ as $\eta\to(2/\mu)^-$ (variance denominator $\eta\mu(2-\eta\mu)\to0$). $C$ is continuous on $(0,2/\mu)$, so by the extreme-value theorem + IVT it attains a minimum at some $\eta^{*}\in(0,2/\mu)$ — an **interior** point. Since the bias term is strictly decreasing and the variance term strictly increasing, any interior critical point is the unique global minimum. ∎

### 3.2 Direction of the shift (verified)

Numerically (and by implicit-function reasoning on $C'(\eta^{*})=0$): increasing $\sigma$ raises the variance term everywhere, pulling the balance to smaller $\eta$; increasing $\delta$ raises the bias term, pulling it to larger $\eta$. Confirmed in `theorems_I_III_verify.py` (§Tension block): e.g. at $(\delta,\sigma)=(0.5,0.3)$, $\eta^{*}\approx1.49$; raising $\sigma$ to $1.5$ drops $\eta^{*}$ to $\approx1.09$ (slower/stabler); raising $\delta$ to $2.0$ raises $\eta^{*}$ to $\approx1.82$ (faster/less lag).

### 3.3 Multivariate extension (stated + numerically verified)

For the full $d$-dimensional map with a drifting target, the per-mode costs sum: bias is dominated by the slowest mode ($\mu_{\min}$) and misadjustment by the fastest ($\mu_{\max}$). The total cost again has an interior minimum; the optimum lies between the single-mode values set by $\mu_{\min}$ and $\mu_{\max}$. Verified numerically for $d=2,3,5$ in the verify script (the multivariate $\eta^{*}$ tracks the scalar prediction within the $[\mu_{\min},\mu_{\max}]$-induced band).

**Interpretation (the "tension theorem").** Faster loops (larger $v$, smaller $\tau_{\text{loop}}$) raise the tracking ceiling $\bar f(\alpha)$ (Theorem C) but also tighten the stability window and increase misadjustment for a given $\eta$. The quantity evolution should select is **not** raw speed or even pure convergence speed, but the **robustness-weighted** rate — the interior $\eta^{*}$ that balances adapting fast against keeping a stable self. Optimizing the wrong endpoint (maximum speed $\eta\to2/\mu$, or maximum stability $\eta\to0$) is a concrete, provable failure mode; this is exactly the "ceiling × timescale, not instantaneous rate" lesson of Theorem C made operational for the self-map.

---

## 4. Verification summary (all PASS in `theorems_I_III_verify.py`)

| # | Claim | Method | Result |
|:--|:-------|:--------|:--------|
| I-1 | Unique fixed point $M^*$ (quadratic) | sympy: $(A+\tfrac{\lambda}{\eta}I)$ positive definite ⇒ unique solve | PASS |
| I-2 | Stability $\iff\eta<(2-\lambda)/\mu_{\max}$ | eigenvalue bound + numeric converge/diverge at $0.9\times$ and $1.1\times$ the bound | PASS |
| I-3 | Rate $\rho(\eta)=\max_i|(1-\lambda)-\eta\mu_i|$ | spectral radius of symmetric $J_\Phi$ vs measured contraction | PASS |
| I-4 | Speed-optimal $\eta^{*}=2(1-\lambda)/(\mu_{\max}+\mu_{\min})$, $\rho^{*}=(1-\lambda)(\kappa-1)/(\kappa+1)$ | grid argmin of $\rho$ matches closed form (d=2,3,5; λ=0,0.3) | PASS |
| III-a | Basin nonempty + open | local stability ⇒ neighborhood ⊂ basin (numeric: random starts in a ball converge) | PASS |
| III-b | $|\det J_\Phi|=\prod_i|(1-\lambda)-\eta\mu_i|$; preimage volume $2^d/|\det J|$ | sympy determinant + change-of-variables (numeric volume ratio) | PASS |
| T-1 | Interior min of $C(\eta)$; $C\to\infty$ at both ends | IVT + numeric argmin in $(0,2/\mu)$ | PASS |
| T-2 | $\eta^{*}\downarrow$ in $\sigma$, $\uparrow$ in $\delta$ | numeric sweep | PASS |
| T-3 | Multivariate interior optimum tracks scalar band | numeric d=2,3,5 | PASS |

**Honest scope (stated once).** Theorems I and III-a/III-b are **rigorous** under (A1)–(A3). The basin's *full* measure (density, global extent) is not computed — only nonempty+open+local-scale. The Tension theorem is rigorous in the scalar case and numerically verified multivariate; its full nonlinear multivariate proof is the remaining formal work (direction: sum of per-mode costs + monotone comparison). None of this establishes consciousness — it locates *where a persistent self can exist* in parameter space and *how robustly*, which is the structural claim the theory makes.
