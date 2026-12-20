# Implementation Blueprint: What to Steal from the Allocative Dynamics
### For ML engineers building predictive / embodied agents

*Audience: ML engineers, researchers implementing JEPA-style or embodied-agent systems. Includes a concrete test protocol and reference metrics.*

> **Provenance note.** The design rules below are *hypotheses extracted from early work*, not established law. The two most-cited empirical anchors — the “puppet” observation (a closed-gap substrate is metabolically alive, generatively dead) and the confidence-gauge reversal (drive-like activity concentrates where negotiation succeeds) — came from a large but noisy early simulation (*particle-brain*), which we now treat as pathfinder context rather than load-bearing evidence. The rules are worth building toward; validate them in your own substrate before treating them as settled.

---

## 1. The mapping (biology → architecture)

| Biological component | Architectural analog | What it buys you |
| :--- | :--- | :--- |
| Microtubule lattice ($L$, $v_{sig}$) | Structured latent space with path-dependent geometry | The representation carries *where you've been*, enabling a stable self-map fixed point (Theorem III basin) instead of an amnesiac embedding |
| Neuron / decision node | Policy head + self-prediction head over $z_t$ | Intention $\hat{u}$ becomes explicit and measurable against outcome $\hat{v}$ |
| Dimer learning rule (eligibility trace $M_i$, weight update $w_i \leftarrow w_i + \eta G M_i \nabla_i G$) | Local, path-credited updates: only recently-used latent pathways are modified; traces propagate ($\beta M_{i-1}$) and decay ($-\kappa M_i$) | Learning is local in space; forgetting is built in; $\beta/\kappa$ sets memory timescale — a hyperparameter you can tune like LTP/LTD |
| Control gap $G = 1 - |\cos(\hat{u}, \hat{v})|$ | Alignment between intended action and achieved state (not raw loss magnitude) | A **confidence gauge** (an early-work observation, to validate): small $G$ → commit; large $G$ → stabilize. Use it to gate exploration, inverting the naive "explore under uncertainty" default |
| Self-model $\mathbf{M}$ | The latent context $z_t$ predicting its own next state ($z_{t+1}$) | Persistent "I" across timesteps; the structural seed of drive. Per R11: verify it is *goal-level* (tracks intention alignment), not merely *motor-level* (tracks activity) — the difference decides whether persistence effects exist at all |
| Metabolic cost $\lambda \cdot C(L, m)$ | Compute/energy budget as a Lagrange multiplier on the objective | Cost-aware mechanism selection: below $\lambda^*$ pay for speed; above it, optimize reach-per-cost. The crossover has a formula (Lean-proven), not a vibe |
| Regime parameter $\alpha = \tau_{env}/\tau_{int}$ | Environment non-stationarity rate ÷ your integration/decision loop time | Context switch: $\alpha < 1$ → stop investing in foresight, shorten decision loops; $\alpha \gg 1$ → long-horizon planning is affordable |

---

## 2. Three concrete architectural changes

### 2.1 Confidence-gated exploration (early-work hypothesis)
Replace uniform or error-proportional exploration with:

```
confidence = f(G)            # e.g., confidence = 1 - G, calibrated per domain
explore_rate = base * g(confidence)   # g increasing: explore MORE when confident
stabilize_gain = h(G)        # h increasing: rigid correction when struggling
```

**Expected signature if the theory transfers:** novelty/behavioral diversity should *anti-correlate* with gap (target r < −0.5 in your eval), and disruption of the latent state should produce a monotonic dose-response in activity while homeostatic setpoint satisfaction stays roughly invariant (our measured pattern: N fell 0.949 → 0.443 across ds ∈ {0…0.1}, r = −0.9997, while P stayed in [0.076, 0.103]).

### 2.2 Predictive-reflective dual loop (JEPA corollary)
1. **Fast path (predict):** $\hat{z}_{t+1} = f(z_t, c_t)$ — low-cost next-state prediction in representation space.
2. **Slow path (reflect):** maintain a distribution over candidate futures (ensemble or stochastic sampling); measure its spread as uncertainty.
3. **Commit rule:** commit to $\hat{z}_{t+1}$ when spread is low; widen the search (more samples, higher temperature, structural exploration) when spread is high *and* confidence is low. The two signals are distinct and both matter — prediction error gauges confidence; distribution spread gauges option value.

### 2.3 Structured latent space with eligibility traces (the lattice lesson)
An early-work “puppet” observation suggests a perfectly controlled substrate is "metabolically alive, generatively dead." Concretely:
- Add **path-dependent structure** to the latent: per-pathway weights updated only by recent use (eligibility trace $M_i$), with propagation and decay.
- **Preserve substrate stochasticity.** Do not chase zero-variance rollouts. Our causal result: removing independent dynamics removes generativity while keeping motion.
- Verify with the OOD test (our L4, PASS): perturb the environment's "physics" without retraining; behavior should degrade *smoothly and monotonically* with perturbation size (we measured N = 1.006 → 0.268 across force factor 1.0 → 0.25). Collapse or a threshold means the model memorized trajectories, not laws.

---

## 3. The lattice-layer test protocol (finding goal-level self-modeling)

The amplification claim (D1/D2) failed in our substrate because the self-model was motor-level, not goal-level (A2: corr(h, G) = −0.034, 0/5 seeds significant). To find the threshold where goal-level self-modeling — and with it, felt persistence — switches on, run these three tests on any embodied agent:

### Test A — Beacon (global goal injection)
- **Setup:** place a persistent goal marker at a distant location; run under high local noise that frequently pushes motion sideways.
- **Measure:** alignment of the motor vector with the direction to the goal, $\cos(\hat{u}, \hat{v}_{goal})$, windowed.
- **Pass:** sustained alignment > 0.85 despite local disturbance — local decisions are biased by a *global persistent intent*, not just nearest-local forces.

### Test B — Trace (path dependence)
- **Setup:** force arrival at the same goal via two distinct routes (straight vs. winding).
- **Measure:** final internal weight/trace configuration after each route.
- **Pass:** $W_{final}(Path_A) \neq W_{final}(Path_B)$ — the path leaves a structural fingerprint (eligibility traces converted into structure). The agent knows *how it got there*, not just *where it is*.

### Test C — Tug-of-war (goal-driven persistence)
- **Setup:** en route to the goal, apply a strong local force *away* from the goal at an intermediate point.
- **Measure:** $T_{recal}$ — time for the motor vector to re-align with the goal direction.
- **Pass:** $T_{recal}$ significantly shorter than a purely reactive baseline's recovery time. The goal overrides the local error: this is the operational signature of drive, and it is what D1/D2 require but our substrate lacked.

**Interpretation rule (pre-registered):** if A/B/C pass where the current substrate fails, the amplification claim moves from "falsified here" to "threshold located." If a *goal-level* self-model (verified by A2-style correlation of report with intention alignment, not activity) still fails D1/D2, the claim dies. That is the falsification condition, stated in advance.

---

## 4. Reference metrics (operational definitions, copy-paste ready)

| Metric | Definition | Use |
| :--- | :--- | :--- |
| *N(t)* novelty rate | $\|H(t) - H(t-w)\|$ of normalized Shannon entropy of joint state distribution on a 16×16 grid, window-averaged | Rate of new structure (not amount) |
| *G(t)* intention–execution gap | $1 - \|\cos(\hat{u}, \hat{v})\|$, averaged over agents; $\hat{u}$ = toward target centroid, $\hat{v}$ = mean velocity of target matter | Confidence gauge (R8) |
| *P(t)* homeostatic efficiency | Fraction of (agent, need) pairs with $|error| < \tau_P$ | Setpoint satisfaction; **recalibrate** — ours clustered 0.05–0.10 and was uninformative |
| *F(t)* free-energy proxy | $\sum (\text{clamped error})^2$ over needs | Use only as a local coordinate, never as variational free energy (J1 failed) |
| *h(t)* latent code | Concatenated policy-output vector per sampled frame | The object to probe: linear readout of body state? (L0), spectral match? (L2), OOD degradation? (L4) |
| $T_{reengage}$ | Frames after perturbation until *P* returns to ≥ 90% of pre-event baseline | Persistence (D1) |
| vdiv | Entropy of velocity-direction distribution | Flexibility proxy (D2) |

**Convergence check:** treat a run as converged only if CV(*N*) over its final quarter < 0.1. (~40% of our short runs failed this — never pool unconverged runs.)

**Determinism:** single PRNG stream, fixed draw order, golden-hash integration tests. If two identical runs can produce different states, your ablations are not causal.

---

## 5. Numbers to calibrate against (from the sandbox)

- Latent→body linear readout: R² = 0.989 / 0.990 / 0.929 (speed / momentum / entropy); replications up to 0.996.
- Latent↔body power-spectrum correlation: 0.799–0.928.
- Gap–novelty anti-correlation: r = −0.793 (74 primary runs).
- Disruption dose-response: r = −0.9997 over ds ∈ {0, 0.02, 0.05, 0.1}.
- Gap floor under maximal authority: *G* ≈ 0.32–0.38 (plateau, not zero).
- OOD degradation: smooth and monotonic, N = 1.006 → 0.268 across force factor 1.0 → 0.25.
- Effect-size hierarchy on speed: physics manipulations (d ≈ 3.5) ≫ latent disruption (d ≈ 3.0) ≫ everything else (d ≤ 0.2). *Design your ablations accordingly — if your "cognitive" effect is smaller than your physics noise floor, it is unmeasurable.*