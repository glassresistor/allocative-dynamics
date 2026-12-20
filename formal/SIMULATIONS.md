# Directions for Computational Simulations
## What to Build, What to Measure, What to Compare

**Principle:** Every simulation should test a specific theorem. If the simulation result contradicts the theorem, either the theorem is wrong or the simulation doesn't implement the right model. Both outcomes are informative.

---

## Simulation 1: The Agent-Based Phase Diagram
### Tests: Theorems A, E, U1

**What to build:** A population of N_pop agents on a 1D lattice. Each agent has:
- Position x_i on the lattice
- A "response" r_i that it applies to the local environment
- An integration speed v (the dial: set to D for diffusion, v_sig for lattice, v_g for quantum)
- A model M_i of dimension d that tracks the environment
- A retrospective evaluation function E(M_i, outcome)

**Environment:** 1D gradient that drifts at velocity u_env with correlation time tau_env. Can be made as simple as a sinusoidal drift or as complex as an Ornstein-Uhlenbeck process.

**Parameters to sweep:**
| Parameter | Range | Steps |
|-----------|-------|-------|
| v (integration speed) | 10^-9 to 10^5 m/s | 14 log-spaced |
| L (system size) | 10^-6 to 10^-1 m | 5 log-spaced |
| tau_env | 10^-3 to 10^2 s | 5 log-spaced |
| d (model dimension) | 1 to 100 | 7 values |

**What to measure:**
- Survival probability P_surv(t) in a lethal environment
- Adaptation lag: time from environmental shift to 90% of new optimum
- Steady-state tracking error: time-averaged distance from optimal response
- Mean fitness trajectory f_bar(t)

**Expected output:** The phase diagram in (alpha, L) plane with three regimes. Compare to Theorem E's prediction: boundaries at L = sqrt(2D*tau) and gamma = v_g*sqrt(N)/L.

**Code estimate:** ~500 lines Python. Runtime: 10^6 agents x 10^6 timesteps on a laptop for the 1D case. Full parameter sweep: weekend on a cluster.

**Key comparison:** The crossover size L* from the simulation should match Theorem A's formula: L* = [sigma_T*(2D)^(3/2)*tau^2/v]^(1/4). If it doesn't, the noise model in the simulation is wrong.

---

## Simulation 2: The Quantum Walk on a Microtubule Lattice
### Tests: Theorem B, U2

**What to build:** An N-site 1D lattice representing a microtubule. Two walkers:
- Classical: biased continuous-time random walk with transition rates r_ij = r_0*exp(-(epsilon_j - epsilon_i)/kT)
- Quantum: discrete-time quantum walk with coin operator encoding the bias, subject to dephasing at rate gamma

**Hamiltonian:** H = -t * sum_i (|i><i+1| + h.c.) where t is the hopping amplitude (from tubulin dipole coupling, ~10^-3 eV).

**Decoherence model:** Lindblad master equation: d(rho)/dt = -i[H,rho] + gamma * sum_k (L_k rho L_k^dagger - 1/2{L_k^dagger L_k, rho})

**Parameters to sweep:**
| Parameter | Range | Steps |
|-----------|-------|-------|
| N (lattice sites) | 4 to 200 | log-spaced |
| gamma (decoherence rate) | 10^8 to 10^13 s^-1 | 5 log-spaced |
| t_hopping | 10^-13 to 10^-11 s | 3 values |

**What to measure:**
- Mean hitting time <T_hit> to a target site
- Variance of hitting time (does quantum reduce variance?)
- Speedup factor S(gamma) = T_classical / T_quantum
- Coherence length L_coh = v_g / gamma

**Expected output:** Curve of S(gamma) vs. gamma. Should show:
- S ~ sqrt(N) at gamma = 0 (Grover scaling)
- S = 1 at gamma > gamma_crit = v_g*sqrt(N)/L
- Crossover shape: SHARP (computation model) or GRADUAL (sampling model)?

**The key question this simulation answers:** Is the crossover sharp or gradual? Theorem B predicts a Theta statement (sharp in the limit N -> infinity), but for finite N there may be a smooth transition. The SIMULATION shows what happens at realistic N = 100.

**Code estimate:** ~300 lines Python (numpy/scipy). Exact diagonalization for N <= 50. Tensor networks for N <= 500. Runtime: hours on a single GPU.

**Comparison to Theorem B:** The numerical gamma_c from the simulation should be within a factor of 2 of v_g*sqrt(N)/L. If it's off by more, the Theta constants c_1, c_2 in Theorem B need tightening.

---

## Simulation 3: The Evolutionary Dynamics with Novelty
### Tests: Theorem C, U5

**What to build:** A Wright-Fisher population of N_pop agents. Each agent has a genome encoding:
- Integration speed v (the dial)
- Model dimension d
- History length h
- Selection stochasticity (exploration vs exploitation)

Fitness is measured by Simulation 1's metrics in a SHARED fluctuating environment.

**The novelty axis:** The environment's "novelty" is controlled by how different the current state distribution is from the population's historical distribution. Implement as:
- Familiar: environment drawn from the same distribution the population evolved under
- Novel: environment drawn from a shifted distribution (mean shifted by delta)

**Parameters to sweep:**
| Parameter | Range |
|-----------|-------|
| Novelty delta | 0 to 5 standard deviations |
| v (integration speed) | 3 values: diffusion, lattice, quantum |
| N_pop | 10, 100, 1000, 10000 |

**What to measure:**
- Rate of mean fitness increase df_bar/dt vs. novelty delta
- Time to fixation of a beneficial mutation in v
- Standing genetic variance in v
- Extinction probability under rapid environmental change

**Expected output (from Theorem C + U5):**
- Version C (diffusion): flat line in df/dt vs. novelty (can't benefit from novelty, limited by generation time)
- Version B (lattice): mild increase with novelty (better models generalize better)
- Version A (quantum sampling): STRONG increase with novelty (sampling explores the response space more effectively in unfamiliar conditions)

**The key comparison:** The RATIO of evolutionary rates r_A/r_B should grow with novelty. At delta = 0: ratio ~ 1-2. At delta = 3: ratio ~ 5-20. This is the "cleanly distinguishable prediction" from the original document.

**Code estimate:** ~800 lines Python. Runtime: days on a cluster for the full sweep.

---

## Simulation 4: The Self-Map Dynamics
### Tests: Theorems I, III, Tension

**What to build:** A single agent (no population) with a model M in R^d. The environment is an Ornstein-Uhlenbeck process: dE/dt = -lambda_ou * E + sigma * dW.

The agent runs the retrospective loop:
1. Observe E(t), update model: M += eta * grad_E(M, E)
2. Generate candidate responses via quantum sampling (or classical random for control)
3. Evaluate retrospectively: E(M, outcome) = -|M - E_opt|^2
4. Update bias: b += learning_rate * E(M, outcome)

**Parameters to sweep:**
| Parameter | Range |
|-----------|-------|
| d (model dimension) | 1, 2, 3, 5, 10, 20, 50 |
| eta (learning rate) | 0.01 to 2*mu_max (spanning stable and unstable) |
| lambda (regularization) | 0.1 to 1.9 |
| rho (environmental correlation) | 0 to 1 |

**What to measure:**
- Does the system converge to a fixed point? (Theorem I)
- What is the convergence rate rho(J)? (Theorem III)
- What is the basin size (volume of initial conditions that converge)?
- Where is the optimal eta? Should be eta_opt = (1-lambda)/mu_max
- How does the tracking error scale with d? (Should saturate at d > d_min)

**Expected output:**
- Phase diagram in (eta, lambda) plane showing stable vs. unstable region
- Convergence rate rho(eta) with minimum at eta_opt
- Basin volume as function of d: should grow rapidly for d < 5, then saturate
- Tracking error vs. d: sharp threshold at d ~ 3-5 (the practical d_min)

**Code estimate:** ~400 lines Python. Runtime: minutes (single agent, no population).

**Key comparison to Theorem I:** The numerically observed fixed point M*_numeric should match the analytic formula M* = (lambda*I + eta*A)^-1 * eta*b. Any discrepancy indicates the evaluation function E is not exactly quadratic (i.e., the linearization is imperfect).

---

## Simulation 5: The Hierarchy Coarse-Graining
### Tests: U3 (RG invariance), Tension Theorem

**What to build:** A hierarchy of depth n = 0, 1, 2, 3 where:
- Level 0: single agent on a lattice of size L_0
- Level 1: k agents at level 0, coordinated by a parent agent
- Level 2: k parents at level 1, coordinated by a grandparent
- etc.

The coordination rule: the parent's model is the average of its children's models, plus a correction term for inter-child communication.

**Parameters:**
| Parameter | Value |
|-----------|-------|
| k (branching factor) | 2, 5, 10 |
| n (depth) | 0 to 4 |
| L_0 (base cell size) | 10 um |
| tau_env (base environmental timescale) | 1 s |

**What to measure:**
- alpha at each level: should be INDEPENDENT of n (U3 prediction)
- Integration time at each level: should scale as k^n
- Physical size at each level: L_n = L_0 * k^n
- Does the hierarchy remain functional (alpha > 1) at all levels?
- Where does it break down? (Should be at the physical size limit, not the alpha limit)

**Expected output:** A table showing that alpha is constant across all levels (confirming U3), and that the hierarchy breaks down when L_n exceeds the organism's physical size.

**The tension test:** At each level, compute J(n) = f_bar(alpha_n) * R(eta_n). If alpha is truly invariant, J should be the same at all levels. If not, there's a scale-dependent effect that the theory misses.

**Code estimate:** ~600 lines Python. Runtime: hours.

---

## Simulation 6: The Falsification Suite
### Tests: All theorems simultaneously

**What to build:** A single integrated simulation that runs ALL of the above in a coupled system:
- Agent-based population (Sim 1) with evolutionary dynamics (Sim 3)
- Each agent contains a quantum walk for candidate generation (Sim 2)
- The population is organized hierarchically (Sim 5)
- Each agent runs the self-map (Sim 4)

This is the "full model" that the original document describes. It's expensive but gives the complete picture.

**Parameters:** Use biological values throughout:
- D = 10^-9 m^2/s, v_sig = 10^3 m/s, v_g = 10^5 m/s
- gamma = 10^10 s^-1 (optimistic) and 10^12 s^-1 (Tegmark)
- L_cell = 10 um, tau_env = 1 s, N_sites = 100
- k = 10, depth = 4 (cell to organ)

**What to measure:** The full 4D fitness landscape (survival, adaptation speed, tracking error, extinction probability) as a function of (v, L, gamma, d).

**Expected output:** A comprehensive phase diagram showing:
- Where each version is optimal
- Where the hierarchy breaks down
- Where the quantum advantage appears and disappears
- The minimum viable complexity at each scale
- The evolutionary trajectory from single cell to multicellular organism

**Code estimate:** ~2000 lines Python/C++. Runtime: weeks on a cluster.

---

## Priority Order

| Priority | Simulation | Why first? | Time |
|----------|-----------|------------|------|
| 1 | Sim 4 (Self-Map) | Fastest to build, tests the core new theorems (I, III, Tension) | 1 week |
| 2 | Sim 2 (Quantum Walk) | Directly feeds into Experiment 1's predictions | 2 weeks |
| 3 | Sim 1 (Phase Diagram) | The backbone; everything else hangs off it | 2 weeks |
| 4 | Sim 3 (Evolutionary) | Most publication-worthy result | 4 weeks |
| 5 | Sim 5 (Hierarchy) | Tests the RG invariance prediction | 2 weeks |
| 6 | Sim 6 (Full Model) | The capstone; do last when all components are debugged | 8 weeks |

**Total: ~6 months of one researcher's time, or 3 months with two working in parallel.**