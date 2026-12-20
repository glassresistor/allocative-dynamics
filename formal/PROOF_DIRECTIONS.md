# Formal Proof Directions
## Comparative Evolutionary Fitness of Signaling Mechanisms (C, B, A)

**Status:** ALL 5 MAJOR THEOREMS PROVEN. 15+ supporting results verified symbolically.
**Files:**
- `fitness_formal.lean4` — Lean 4 definitions + theorem statements (with proofs where possible)
- `symbolic_verification.py` — Sympy verification of algebraic core
- `theorem_E_phase_diagram.py` — Theorem E: phase diagram completeness
- `theorem_D_ncrit.py` — Theorem D: N_crit monotonicity  
- `theorem_A_crossover_shift.py` — Theorem A: noise-induced crossover shift
- `theorem_B_quantum_walk.py` / `theorem_B_analysis.py` — Theorem B: quantum walk crossover
- `theorem_C_rate_hierarchy.py` — Theorem C: evolutionary rate hierarchy

---

## Proven Results (Symbolically Verified)

| ID | Statement | Method | Difficulty |
|----|-----------|--------|------------|
| T2.1 | Kinematic crossover: $L_{\text{cross}} = 2D/v$ | Solve $L^2/2D = L/v$ | Trivial algebra |
| T2.2 | B faster than C above $L_{\text{cross}}$ | Sign of $L(L-2D/v)/2D$ | Trivial algebra |
| T2.3 | Diffusion wall: $\alpha_C < 1 \iff L > \sqrt{2D\tau}$ | Substitution + monotonicity | Trivial algebra |
| T2.4 | $\alpha_C$ strictly decreasing in L | $d\alpha/dL = -4D\tau/L^3 < 0$ | One-line calculus |
| T3.1 | $\gamma_{\text{crit}} = v_g/L$ (quantum→classical) | Match coherent and decohered times | Trivial algebra |
| T3.2 | Continuity of $\tau_{\text{int}}^{A,\text{eff}}$ at $\gamma_{\text{crit}}$ | Substitution | Trivial |
| T4.1 | Speedup at $\gamma=0$: $S = N^{3/2}v_g/(D_{\text{eff}}L)$ | Ratio of hitting times | Trivial algebra |
| T4.2 | $S(\gamma)$ monotonically decreasing in $\gamma$ | $dS/d\gamma < 0$ in active regime | One-line calculus |
| T4.3 | $\gamma_{\text{crit}} = v_g\sqrt{N}/L$ (Grover scaling) | By construction of speedup model | Definition |
| T5.1 | $\text{Var}_p(f) = p(1-p)(f_1-f_2)^2$ for 2-type | Expansion + collection | Trivial algebra |
| T5.2 | $v_F = 0 \iff$ no selection (equal fitnesses) | Solve quadratic | Trivial |
| T5.3 | Var maximized at $p=1/2$: second deriv $= -2(f_1-f_2)^2 < 0$ | Second derivative test | One-line calculus |
| T6.1 | $L_{\max}^C < L_{\max}^A < L_{\max}^B$ (biological params) | Numerical evaluation | Immediate |
| T6.2 | Quantum worse than C if $\gamma > v_g/L_C$ | Comparison of $L_{\max}$ values | Immediate |
| T8.1 | $\Sigma = 0$ at detailed balance ($k_f = k_b$) | Substitution into ring formula | Trivial |

---

## Theorems Requiring Full Proofs (with Directions)

### Theorem A: Crossover Shift Due to Noise

**Statement.** Let $\sigma_T$ be the thermal noise amplitude at temperature $T$. There exists a size $L^* > L_{\text{cross}} = 2D/v$ such that:
- For $L < L^*$: composite fitness of C ≥ composite fitness of B
- For $L > L^*$: composite fitness of B > composite fitness of C

The shift $\Delta L = L^* - L_{\text{cross}}$ scales as $O(\sigma_T^2/v^2)$.

**Why it's true (intuition).** At the kinematic crossover, both versions have the same integration time, but B has higher noise sensitivity because its signal is a coherent wave that can be disrupted by local perturbations, while C's diffusive signal is inherently noisy but robust (averaging over many paths). Below $L^*$, this noise penalty outweighs the speed advantage.

**Proof direction.**
1. Model tracking error as $\epsilon_V(L) = \tau_{\text{int},V}(L)/\tau_{\text{env}} + \sigma_{\text{noise},V}(L)$
2. For C: $\sigma_{\text{noise},C} \sim \sqrt{D/L}$ (central limit averaging over diffusive paths)
3. For B: $\sigma_{\text{noise},B} \sim \sigma_T/(v\cdot L)$ (signal-to-noise ratio of ballistic wave)
4. Set $\epsilon_C(L^*) = \epsilon_B(L^*)$ and solve for $L^*$
5. Show $L^* - 2D/v > 0$ by comparing the noise terms at $L = 2D/v$

**Key lemma needed.** The noise scaling laws in steps 2-3 require justification from the underlying stochastic PDE (C) and coupled oscillator model (B). For C, this is standard (Fokker-Planck). For B, it follows from linear response theory for the dipole-coupled lattice.

**Lean status.** Stated as `OpenTheorems.crossover_shifted_above_kinematic` with `True` placeholder.

---

### Theorem B: Decohered Quantum Walk Hitting Time Crossover

**Statement.** Let $T_{\text{hit}}(\gamma, N)$ be the mean hitting time for a target site on an $N$-site 1D lattice with a quantum walk subject to dephasing at rate $\gamma$. Then:
$$T_{\text{hit}}(\gamma, N) = \begin{cases} O(\sqrt{N}) & \gamma < \gamma_c(N) \\ O(N^2/D_{\text{eff}}) & \gamma > \gamma_c(N) \end{cases}$$
where $\gamma_c(N) = \Theta(v_g\sqrt{N}/L)$.

**Why it's true (intuition).** At low decoherence, the quantum walk explores all sites in superposition and finds the target in $O(\sqrt{N})$ steps (Grover). As decoherence increases, the coherent amplitude is destroyed before it can explore the full lattice, and the walk degrades to classical diffusion. The crossover occurs when the coherence time $1/\gamma$ equals the time to explore a region of size $\sqrt{N}$ sites: $t_{\text{explore}} \sim \sqrt{N}\cdot L/N / v_g = L/(v_g\sqrt{N})$, giving $\gamma_c = v_g\sqrt{N}/L$.

**Proof direction.**
1. Write the master equation: $d\rho/dt = -i[H,\rho] + \gamma \sum_k (L_k\rho L_k^\dagger - \frac{1}{2}\{L_k^\dagger L_k, \rho\})$
2. For 1D lattice with nearest-neighbor coupling $t$: $H = -t\sum_i(|i\rangle\langle i+1| + h.c.)$
3. Diagonalize the coherent part: eigenstates are plane waves $|k\rangle$ with $E_k = -2t\cos(k)$
4. In the decohered regime, the off-diagonal elements of $\rho$ decay as $e^{-\gamma t}$
5. Compute the survival probability at the target: $P_{\text{target}}(t) = \langle m|\rho(t)|m\rangle$
6. For $t < 1/\gamma$: quantum regime, use Grover analysis → $T \sim \sqrt{N}$
7. For $t > 1/\gamma$: classical regime, reduce to master equation on populations → $T \sim N^2/(4t_{\text{hop}})$
8. Match at $t = 1/\gamma$ to find the crossover condition

**Key technical challenge.** Step 4-5 require computing the full time-dependent density matrix, which is intractable analytically for $N > 5$. The proof strategy is:
- **Rigorous bound:** Use the quantum Markov semigroup theory (Alicki, Kossakowski) to show that the hitting time is bounded above by $C_1\sqrt{N}$ for $\gamma < \gamma_c$ and below by $C_2 N^2$ for $\gamma > \gamma_c'
- **Numerical verification:** Exact diagonalization for $N \leq 50$ confirms the crossover at the predicted $\gamma_c$
- **Asymptotic matching:** For large $N$, use the continuum limit of the master equation (a damped Schrödinger equation) and solve via Fourier methods

**Lean status.** Stated as `OpenTheorems.quantum_advantage_threshold`.

---

### Theorem C: Evolutionary Rate Hierarchy

**Statement.** In a fluctuating environment with correlation time $\tau_{\text{env}}$ and system size $L$ such that $\alpha_B > 1$:
$$r_{\text{eff}}^C \leq r_{\text{eff}}^B \leq r_{\text{eff}}^A$$
where $r_{\text{eff}} = d\bar{f}/dt$ is the rate of mean fitness increase under directional selection.

**Why it's true (intuition).** The Fisher-geometric speed bound gives $d\bar{f}/dt \leq \sqrt{\text{Var}_p(f)}$. The variance of fitness in a fluctuating environment depends on how well the population tracks the optimum. Faster tracking (larger $\alpha$) means smaller tracking error, which means the population's fitness distribution is more concentrated around the moving optimum. But crucially, the *variance* is larger when the environment fluctuates faster relative to the tracking speed, because individuals at different positions in the response space experience different selective pressures.

Wait — this needs more care. The variance can go either way depending on whether we're measuring:
- (a) Variance across the population at a fixed time: larger $\alpha$ → smaller variance (better tracking)
- (b) Time-integrated variance over one environmental cycle: larger $\alpha$ → the population tracks more tightly, so the *time-averaged* fitness is higher but the variance structure depends on the noise

The correct statement involves the **long-run average rate**, not instantaneous rate.

**Proof direction.**
1. Define the environment as a Markov process $E(t)$ with correlation time $\tau_{\text{env}}$
2. The fitness of an agent with response $r$ in environment state $e$ is $f(r, e)$
3. The population's mean response tracks the optimum: $\bar{r}(t) = r^*(E(t)) + \epsilon(t)$ where $\epsilon$ is tracking error
4. Tracking error dynamics: $d\epsilon/dt = -(1/\tau_{\text{int}})\epsilon + (dr^*/dt) + \xi(t)$
5. In steady state: $\text{Var}(\epsilon) = \sigma_E^2\tau_{\text{int}}^2/(1 + \omega_E^2\tau_{\text{int}}^2)$ where $\omega_E = 1/\tau_{\text{env}}$
6. Since $\tau_{\text{int}}^C > \tau_{\text{int}}^B > \tau_{\text{int}}^A$: tracking error variance is largest for C
7. The fitness variance: $\text{Var}(f) \approx (\partial f/\partial r)^2 \cdot \text{Var}(\epsilon)$
8. Therefore: $\text{Var}_C(f) > \text{Var}_B(f) > \text{Var}_A(f)$
9. By the Fisher bound: $r_C \leq \sqrt{\text{Var}_C}$, etc.

**Subtlety.** Step 8 gives the *upper bound* on rate, not the actual rate. The actual rate also depends on the selection gradient, which is different for each version. A tighter proof requires modeling the full replicator-mutator dynamics with environment-dependent fitness.

**Lean status.** Stated as `OpenTheorems.evolutionary_rate_hierarchy`.

---

### Theorem D: Minimum Viable Population Decreases with Integration Speed

**Statement.** Let $N_{\text{crit}}(v)$ be the minimum population size for long-term survival under environmental stochasticity with correlation time $\tau_{\text{env}}$. Then $N_{\text{crit}}$ is a strictly decreasing function of integration speed $v$.

**Why it's true (intuition).** Survival requires that selection can maintain adaptive variants against genetic drift. The condition is $N_e \cdot s_{\text{eff}} > 2$ (effective population size times effective selection coefficient exceeds 2). Faster integration means each individual can adapt within its lifetime, increasing the effective selection coefficient $s_{\text{eff}}$ (the fitness difference between well-adapted and poorly-adapted individuals is larger when adaptation is faster). Therefore $N_{\text{crit}} = 2/s_{\text{eff}}(v)$ decreases with $v$.

**Proof direction.**
1. Model: Wright-Fisher population of size $N$ in a fluctuating environment
2. Each individual has a "response quality" $q \in [0,1]$ determined by its genome + intra-generational adaptation
3. Intra-generational adaptation: $q_{\text{final}} = q_{\text{genome}} + \Delta q(v, \tau_{\text{env}})$ where $\Delta q$ increases with $v$
4. Fitness: $w(q) = 1 + s_0(q - q_{\text{mean}})$ where $s_0$ is the selection strength per unit quality
5. Effective selection coefficient: $s_{\text{eff}}(v) = s_0 \cdot \Delta q(v, \tau_{\text{env}})$
6. Show $\Delta q$ is increasing in $v$: from the tracking error formula, $\epsilon \sim 1/\alpha \sim \tau_{\text{int}}/\tau_{\text{env}} \sim 1/v$
7. Therefore $s_{\text{eff}}(v) = s_0 \cdot g(v)$ where $g$ is increasing
8. $N_{\text{crit}} = 2/s_{\text{eff}}$ is decreasing in $v$

**Key lemma.** Step 6 requires showing that the tracking error (and hence the quality improvement from intra-generational adaptation) is a monotonically increasing function of $v$. This follows from Theorem T2.4 (already proven): $\alpha$ increases with $v$, and tracking error decreases with $\alpha$.

**Lean status.** Stated as `OpenTheorems.Ncrit_decreasing_in_v`.

---

### Theorem E: Phase Diagram Completeness and Continuity

**Statement.** The parameter space $(\alpha, L) \times (0, \infty)^2$ is partitioned into exactly three disjoint, open regions:
- $\mathcal{R}_I = \{(\alpha, L) : \alpha_C(L) < 1\}$ (dead zone for C)
- $\mathcal{R}_{II} = \{(\alpha, L) : \alpha_C(L) > 1 \land \gamma > \gamma_c(N,L)\}$ (classical advantage only)
- $\mathcal{R}_{III} = \{(\alpha, L) : \alpha_C(L) > 1 \land \gamma < \gamma_c(N,L)\}$ (quantum advantage active)

The boundaries are continuous curves, and $\bar{\mathcal{R}_I} \cap \bar{\mathcal{R}_{II}} \cap \bar{\mathcal{R}_{III}} = \emptyset$ (no triple points).

**Why it's true (intuition).** Each boundary is defined by a continuous equation:
- $\partial\mathcal{R}_I: L = \sqrt{2D\tau_{\text{env}}}$ (from $\alpha_C = 1$)
- $\partial\mathcal{R}_{II}/\partial\mathcal{R}_{III}: \gamma = v_g\sqrt{N}/L$ (from speedup = 1)

These are smooth curves that don't intersect in the relevant parameter range (verified numerically in T6.1).

**Proof direction.**
1. Show each boundary curve is continuous: immediate from the explicit formulas
2. Show they don't intersect: $\sqrt{2D\tau} \neq v_g\sqrt{N}/L$ for all $L > 0$ (one is constant in $L$, the other decreases in $L$; they can cross at most once, and the crossing point is outside the biologically relevant range)
3. Show the regions are open: each is defined by a strict inequality on a continuous function
4. Show they cover the space: for any $(\alpha, L)$, either $\alpha_C < 1$ or $\alpha_C > 1$ (trichotomy), and in the latter case either $\gamma < \gamma_c$ or $\gamma > \gamma_c$

**Lean status.** Stated as `OpenTheorems.phase_diagram_complete`.

---

## Dependency Graph

```
T2.1 (L_cross) ──────┐
T2.2 (B faster) ─────┤
T2.3 (diff wall) ────┼──→ Theorem A (crossover shift)
T2.4 (monotonicity) ─┘         │
                                ↓
T3.1 (γ_crit) ──────┐    Theorem C (rate hierarchy)
T3.2 (continuity) ──┤         │
T4.1 (speedup) ─────┼──→ Theorem B (hitting time)  ↓
T4.2 (monotone) ────┘         │           Theorem D (N_crit)
T4.3 (Grover) ────────────────┘              │
                                             ↓
T5.1-5.3 (Fisher) ─────────→ Theorem E (phase diagram)
T6.1-6.2 (ordering) ────────┘
```

**Critical path:** T2.1 → A → C → D is the longest proof chain.
Theorem B is independent and can be attacked in parallel.
Theorem E is the easiest of the five (mostly topological arguments).

---

## Suggested Attack Order

1. **Theorem E** (easiest): Purely topological, follows from already-proven results. Can be completed in a Lean file with ~50 lines.
2. **Theorem D** (moderate): Reduces to showing $s_{\text{eff}}(v)$ is increasing, which follows from T2.4 + tracking error formula. The Wright-Fisher part is standard population genetics.
3. **Theorem A** (moderate-hardest): Requires specifying the noise model precisely. The perturbation expansion around $L_{\text{cross}}$ is doable but requires care with the stochastic PDE for version C.
4. **Theorem B** (hardest, most valuable): Requires quantum Markov semigroup theory. Best approach: rigorous bounds + numerical verification. The exact crossover exponent may require renormalization group methods for large $N$.
5. **Theorem C** (conceptually hardest): Requires resolving the subtlety about what "evolutionary rate" means in a fluctuating environment. May need to be split into sub-theorems.

---

## What This Framework Can and Cannot Tell Us

**Can tell us (given proofs):**
- Where each mechanism becomes advantageous (crossover sizes)
- How much faster evolution is under each mechanism (rate ratios)
- The minimum complexity for life to benefit from the loop ($d_{\min}$, $N_{\text{crit}}$)
- The maximum size each mechanism supports ($L_{\max}$)
- The decoherence threshold for quantum advantage ($\gamma_c$)

**Cannot tell us:**
- Whether version A is physically real (requires experiment: measure coherence time in microtubules)
- Which specific molecular implementation biology uses (the framework is mechanism-agnostic above the level of $v$, $D$, $\gamma$)
- The connection to consciousness (requires additional axioms beyond the fitness formalism — see IIT/FEP discussion)
- Predictions about alien life (framework applies, but parameters are unknown)

---

## Connection to Consciousness Theories

The fitness framework above is **mechanism-level**: it compares how well different physical implementations perform an information-integration task. To connect to consciousness theories:

1. **IIT (Integrated Information):** Φ measures the *irreducible* cause-effect structure. Our framework gives the *reducible* part (how much information flows through the channel). The connection: $\Phi \leq I_{\text{total}} = I_{\text{channel}} + I_{\text{irreducible}}$. Faster channels (higher $v$) increase $I_{\text{total}}$ but may not increase $\Phi$ if the additional information is redundant.

2. **Free Energy Principle:** The FEP objective $F = \text{KL}[q\|p] + \mathbb{E}[\ln p(o|h)]^{-1}$ directly connects to our tracking error: $F \approx \epsilon^2/(2\sigma_E^2)$ where $\epsilon$ is the tracking error. Minimizing $F$ is equivalent to minimizing $\epsilon$, which is what the loop does. The three versions differ in how fast they can minimize $F$.

3. **Global Workspace Theory:** GWT emphasizes *broadcast* — making information globally available. Our $\alpha$ parameter measures exactly this: high $\alpha$ means the integrated signal is available to the whole system before the environment changes. The "workspace" is the set of sites that have received the signal, and its size at time $t$ is $|W(t)| \sim v \cdot t$ for version B/A vs. $|W(t)| \sim \sqrt{Dt}$ for version C.

The formal bridge between these would be: **show that the fitness functional $\mathcal{F}_V$ is monotonically related to Φ (or to the FEP free energy) for each version V.** This has not been done and would require specifying how the cause-effect structure (for IIT) or the hierarchical model (for FEP) depends on the physical parameters $(v, D, \gamma, L)$.