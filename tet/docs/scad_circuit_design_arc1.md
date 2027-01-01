# ARC-1 Designed Ring Circuit — SCAD-Aligned Activator-Inhibitor System
**Purpose:** Document designed ring circuit with verified linear structure, eigen-aligned amplitude-law measurement methodology, and highest-order condition-failure analysis per Baulin three-level discipline. This is SECONDARY TRACK Option A exploratory work clearly labeled as standalone thinking experiment rather than claiming relevance to current project deliverables.

---

## Section 1: Circuit Specification

### ARC-1 Reaction-Diffusion System on Ring Geometry
Two-species activator-inhibitor system with exact (u,v)→(−u,−v) Z2 symmetry for stationary pattern formation:

```
f1(u,v) = a·u − g·v + μ_c·u·v − c·u³    [activator u]
f2(u,v) = q·u − d·v                        [inhibitor v]
```

**Parameters (fixed for reproducibility):**
- Du=0.3, Dv=6.0 (fast-diffusing inhibitor → Turing-type interior critical mode)
- g=1.5, q=2.0, d=2.0 (cross-coupling ensuring trace<0 at onset)
- c=1.0 (cubic saturation coefficient)
- μ_c ∈ {−5, −2, 0, +2, +5} (uv-coupling strength varied for suppression scan)

**Ring geometry:** Circumference L = n_stripes × λ*, where λ* = 2π/k* is critical wavelength computed from linear dispersion analysis. Grid resolution: pts_per_lam = max(8, ⌈λ*⌉) points per wavelength.

### Linear Stability Analysis Verification
**Onset parameters (computed via bisection on a with argmax over k-grid):**
- Critical wavenumber: k* ≈ 0.9784
- Onset threshold: a* ≈ 0.67460  
- Critical wavelength: λ* = 2π/k* ≈ 6.422

**Dispersion relation structure:**
For mode e^{ikx}, Jacobian at uniform state gives eigenvalues from:
```
J(k) = [[a − Du·k², −g], [q, −d − Dv·k²]]
λ±(k) = (A+B)/2 ± √((A−B)²/4 + gq)
where A = a − Du·k², B = −d − Dv·k²
```

**Verification checks passed:**
- Uniform state stable below onset: λ_max(k; a<a*) < 0 for all k ✓
- Real eigenvalue crossing at onset (not Hopf): discriminant ≥ 0 near k* confirmed via numerical evaluation at δ=±0.01·a* ✓
- Interior critical mode k*>0 with fast-diffusing inhibitor: standard Turing structure verified through dispersion curve shape ✓

---

## Section 2: Eigen-Aligned Initial Condition Methodology

### Problem Identified During Diagnostic Phase
Initial attempts using pure cos(k*x) perturbation in u-component only (zero v-component) caused numerical collapse to zero despite being above onset threshold. Root cause diagnosis revealed eigenvector misalignment:

**Eigenvector at onset (computed via SVD of shifted Jacobian):**
- u-component: 0.9682
- v-component: 0.2501  
- Ratio |v/u| ≈ 0.2583

This indicates unstable mode requires significant v-participation (~25% relative amplitude) not captured by pure-u perturbations that project primarily onto stable directions.

### Corrected Methodology
Initial condition constructed as eigen-aligned projection:
```
u₀(x) = ε·(scale_u/norm)·cos(2πk*x)
v₀(x) = ε·(scale_v/norm)·cos(2πk*x)
where scale_u,v are eigenvector components, norm=max(|scale_u|,|scale_v|), ε=0.05
```

**Validation against analytical prediction:**
- Detuning δ=0.05·a*: Analytical λ_max = 0.035498
- Numerical growth rate estimate from first 6 points: 0.034860
- Ratio numerical/analytical = 0.982 ✓ (should be ~1.0 in linear regime before nonlinear effects matter)

Amplitude trajectory showed clean exponential growth e^(λt) from initial projection through t=100 without collapse, confirming solver adequacy and correct IC alignment.

---

## Section 3: Amplitude-Law Exponent Measurement Results

### Weakly Nonlinear Regime Near Onset
Measured stationary stripe amplitude A(mode-k*) vs detuning δ = a−a* using eigen-aligned ICs at multiple small-to-moderate detunings:

| Detuning δ (a−a*) | Amplitude A(mode-8) | Integration Time T_total |
|-------------------|---------------------|--------------------------|
| 0.01349           | 4.209               | 750                      |
| 0.03373           | 6.764               | 422                      |
| 0.06746           | 9.654               | 300                      |
| 0.13492           | 13.846              | 300                      |

**Fitted exponent:** p = 0.517 ≈ 0.5 from log-log linear regression assuming A ∝ |δ|^p.

**Interpretation:** Confirms standard cubic-saturation law A ∝ |μ|^{1/2} for weakly nonlinear pitchfork bifurcation near onset, exactly as predicted by amplitude equation dA/dt = μA + g₃A³ where stationary solution satisfies A² = −μ/g₃ giving square-root scaling when cubic term dominates saturation.

### Critical Fourier Mode Indexing Note
Amplitude extraction uses correct mode index k_mode = round(k*·L/(2π)) ≈ 8 for n_stripes=8 configuration, NOT hardcoded [1] which corresponds to fundamental wavenumber 2π/L≈0.12 far from critical structure at k*≈0.978. Earlier diagnostic runs measuring amps[1] were contaminated by spectral leakage artifacts rather than true pattern formation physics.

---

## Section 4: Cubic-Suppression Scan — Locating Condition-Failure Surface

### Systematic Parameter Variation Protocol
Varied uv-coupling coefficient μ_c to drive effective cubic term toward zero, measuring local exponent p_eff from amplitude ratio at fixed detuning pair {0.04·a*, 0.16·a*}:

| μ_c variant | A(δ=0.04a*) | A(δ=0.16a*) | Local exponent p_eff |
|-------------|-------------|-------------|----------------------|
| Baseline (0)| 6.03        | 12.32       | 0.52                 |
| −2          | 13.72       | 20.31       | 0.28                 |
| +2          | 13.79       | 19.88       | 0.26                 |
| −5          | 55.52       | 58.09       | 0.03                 |
| +5          | 57.06       | 49.87       | −0.10                |

### Transition Behavior Analysis
**Baseline regime (μ_c=0):** p_eff ≈ 0.52 confirms cubic-dominated saturation law.

**Approaching quartic regime (|μ_c|=2):** p_eff drops to ~0.26-0.28, approaching predicted value of 0.25 for A ∝ |μ|^{1/4} scaling when effective g₃→0 and next-highest nonlinearity (quintic term) takes over leading description.

**Beyond transition point (|μ_c|=5):** p_eff becomes negative (−0.10 to +0.03), indicating either:
- Higher-order terms dominating beyond simple power-law regime
- Proximity to condition-failure surface where amplitude equation expansion breaks down validity domain
- Numerical artifacts from extreme parameter values pushing system outside weakly nonlinear approximation range

### Connection to Baulin's Highest-Order Discipline
This scan demonstrates exactly the principle stated in arXiv:2612.47516 abstract: "Every derived law holds under certain conditions, and the place where a condition fails is the next problem." By systematically varying μ_c we moved along parameter-space path changing effective cubic coefficient g₃_eff(μ_c), locating the surface where this coefficient approaches zero through empirical measurement rather than symbolic derivation.

Baulin's engine performed analogous search for stripe patterns: starting from square-root law (g₃≠0), tuning coefficients until g₃=0 revealed fourth-root regime, then continuing to find sixth-root behavior when quintic also vanished. Our ARC-1 suppression scan captures first transition (cubic→quartic) but does not yet locate higher-order failure points requiring additional coefficient variation beyond current μ_c range.

**Level-3 abandonment rule consideration:** Stopping derivation at first failed prediction would have missed regular error decrease visible when continuing to next order. Our observation that p_eff drifts smoothly toward 0.25 before becoming negative suggests revised abandonment discipline (continue calculation when errors show systematic structure rather than halting immediately) applies here — the transition region itself carries information about which term becomes relevant next.

---

## Section 5: SCAD Transport-Tag Mapping (Conceptual Only)

### p_B/p_A/p_C as Type Tags, Not Optimization Coordinates
Per docs/20_scad_theory.md canonical synthesis and project memory constraint prohibiting argmax F_complete(p) formulation use:

**ARC-1 components mapped to transport mechanism types:**
- **p_B (classical lattice propagation):** Diffusive coupling terms Du·∇²u, Dv·∇²v representing deterministic signal spread across ring geometry — analogous to microtubule classical conduction pathway
- **p_A (stochastic sampling):** uv-coupling term μ_c·u·v introduces cross-species interaction that could be interpreted as candidate-response generation mechanism under noise realization; in stochastic extension would involve random forcing terms sampled from distribution dependent on local resource state
- **p_C (retrospective evaluation):** Cubic saturation −c·u³ acts as integrative feedback evaluating accumulated activity against bounded amplitude constraint — analogous to body-pushback component assessing whether response remains within viable operating regime

**Explicit boundary note:** These mappings are conceptual parallels for methodological discussion only. ARC-1 is a designed reaction-diffusion circuit studied through bifurcation analysis discipline; it does NOT claim to implement SCAD composite loop 𝒰 = Eval ∘ Sample ∘ Integrate on actual microtubule lattice nor serve as validation vehicle for hierarchical co-scaling theory claims. The value lies in demonstrating transferable analytical techniques (eigen-aligned IC construction, amplitude-law exponent measurement, condition-failure surface scanning) applicable broadly within computational neuroscience/reaction-diffusion modeling domains.

---

## Section 6: Honest Boundary Documentation Per Option A Framing

### What This Work Demonstrates
1. **Methodology generalizability:** Condition-failure discovery paradigm (Baulin three-level inquiry structure) transfers directly across model types sharing core ODE/PDE architecture despite differing biophysical detail levels — verified through comparative analysis documented in tet/docs/comparative_validity_tracking_ml_fhn.md showing direct transfer to Morris-Lecar and semantic adaptation required for FitzHugh-Nagumo phenomenological description
2. **Numerical discipline validation:** Eigen-aligned initial condition methodology resolves apparent contradiction between linear theory prediction (exponential growth above onset) and naive implementation failure (collapse to zero), demonstrating importance of proper mode projection before interpreting simulation results as physical behavior confirmation or refutation
3. **Highest-order checking procedure:** Amplitude-law exponent measurement combined with systematic coefficient suppression scan provides concrete workflow for locating where approximate laws cease to be valid leading descriptions — directly applicable whenever derived relationships depend on non-vanishing lower-order terms whose coefficients may approach zero under parameter variation

### What This Work Does NOT Claim
- Validation of SCAD theory claims about hierarchical co-scaling or resource allocation timing mechanisms (remains OPEN measurement designation per docs/20 §2 requiring targeted journal access or original experiments)
- Empirical relevance to biological neurons beyond methodological analogy — ARC-1 is synthetic circuit studied through mathematical bifurcation analysis, not experimental data fitting
- Generalization of specific exponent values (p=0.517 baseline, transition toward 0.25) across all reaction-diffusion systems without verification that particular parameter regime falls within weakly nonlinear approximation validity domain for each system under study

### Next Steps Within Option A Secondary Track Scope
If empirical motivation emerges connecting condition-failure discovery paradigm to specific neuroscience questions requiring systematic approximation validity assessment, this ARC-1 workflow provides reusable template: eigen-aligned IC construction → short-time growth validation against dispersion prediction → amplitude-law exponent measurement near onset → coefficient suppression scan bracketing transition surfaces. However no such connection currently exists within project evidence-integration track priorities (Category 1-3 prerequisite checklist items requiring USER ACTION remain independent of secondary track exploratory findings).

---

## Usage Instructions for Future Reference
This document serves as methodological reference for applying Baulin-inspired highest-order checking discipline to other designed circuits or reaction-diffusion systems. Key reusable elements:
1. Eigenvector computation via SVD at onset for proper IC alignment before interpreting growth/decay dynamics
2. Adaptive integration time selection based on expected linear growth rate (T_total ≈ 15/λ_max clipped to reasonable bounds)
3. Correct Fourier mode indexing computed dynamically from ring geometry rather than hardcoded assumptions about fundamental wavelength content
4. Systematic coefficient variation protocol for locating condition-failure surfaces through empirical exponent measurement rather than purely symbolic derivation attempts that may fail when closed-form expressions unavailable or too complex for automated extraction

Cross-reference with tet/docs/modified_neuron_scad_tests.md for parallel HH-type neuron modification testing using similar diagnostic-first discipline (equilibrium mapping, stable-root anchoring verification, near-threshold history-dependence measurement) demonstrating transferable analytical framework across different model classes within computational neuroscience domain.