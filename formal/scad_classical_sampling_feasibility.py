"""
Classical-sampling feasibility envelope for cell-scale learning at speed.

Question: is it even possible for a cell to learn and act quickly using fully classical,
non-coherent stochastic sampling? Status: model-level [VERIFIED in simulation] envelope —
not a wet-lab verdict. No artifacts are written; this script prints feasibility tables only.

Method (all quantities already exist elsewhere in the corpus):
- W1 budget: tau_loop = 2L/v + t_s, alpha = tau_env/tau_loop > 1 is required before any
  sampling mechanism matters. L=10 um and v=4 mm/s are Approach B/docs/20 parametric choices.
- W2 residual: rho*=(kappa-1)/(kappa+1) (xi=0); typical starts cannot succeed within budget
  once rho*^alpha >= eps_floor (endpoint/minority-basin bound, formal/scad_w2_basin_lemma.py).
- Classical sampling noise s is the ledger-normalized per-cycle error injection of Approach G.
  For each kappa/alpha we scan log-spaced s with common random numbers and report the largest
  interval over which P(first passage into eps_floor within budget) >= target. If alpha exceeds
  cap_steps, the reported envelope is a lower bound (larger budgets only help).
- Regression anchor: Approach G's documented first-passage point kappa=3, alpha=8, s=.05,
  d=8 -> P(within budget)=36.7% must be reproduced.

Interpretation guardrail: s is dimensionless ledger noise, not volts/nM; converting to physical
candidate-selection variance requires measuring candidate variability against evaluation curvature
(the designated measurement). The envelope separates two failure modes that are often conflated:
fast-environment/slow-commitment W1 failures (no sampling mechanism helps) versus finite-budget/
conditioning/noise-margin learning failures (classical noise can be made small enough or kappa lowered).
"""
import math
import numpy as np

PASS = []
def check(name, cond):
    PASS.append((name, bool(cond)))
    print(f"  [{'PASS' if cond else 'FAIL'}] {name}")

L_UM = 10e-6          # m; Approach B cell-decision scale
V_EFF = 4e-3          # m/s; Approach B/docs/20 parametric transport speed
EPS_FLOOR = .1        # same convergence floor as Approach F/G/D
D_REF = 8             # effective dimension used by Approach F/G checks
CAP_STEPS = 96        # MC horizon cap for large-alpha scenarios (lower-bound reporting)

def rho_star(kappa):
    return (kappa - 1) / (kappa + 1)

def eta_star(kappa, xi=0.0):
    mu_min, mu_max = 1.0, kappa
    return 2 * (1 - xi) / (mu_min + mu_max)

def direction_rates(kappa, d=D_REF, xi=0.0):
    mus = np.geomspace(1.0, kappa, d)
    return np.abs((1 - xi) - eta_star(kappa, xi) * mus)

def make_stream(N, D, n_steps, seed=7):
    """Single RNG stream: initial error block then one noise block per step (Approach G convention)."""
    rng = np.random.default_rng(seed)
    E0 = rng.normal(0.0, 1.0, (N, D))
    zs = [rng.standard_normal((N, D)) for _ in range(n_steps)]
    return E0, zs

def first_passage_prob(kappa, alpha, eps_floor, s, E0, zs, d=D_REF):
    b = direction_rates(kappa, d)
    N = E0.shape[0]
    n = min(int(alpha), len(zs))
    E = E0.copy()
    hit = np.zeros(N, bool)
    for t in range(n):
        E = b[None, :] * E + (s * zs[t] if s > 0 else 0.0)
        below = np.linalg.norm(E, axis=1) < eps_floor
        newly = below & ~hit
        hit |= newly
    return float(hit.mean())

def s_envelope(kappa, alpha, target, N=1500, d=D_REF, seed=7):
    """Largest conservative interval of classical noise s with P(first passage within budget)>=target."""
    n_steps = int(min(alpha, CAP_STEPS))
    if n_steps < 1:
        return None
    E0, zs = make_stream(N, d, n_steps, seed)
    grid = np.exp(np.linspace(math.log(2e-4), math.log(.30), 49))
    last_good = -1
    for s in grid:
        p = first_passage_prob(kappa, alpha, EPS_FLOOR, float(s), E0, zs, d)
        if p >= target:
            last_good += 1
        else:
            break
    if last_good < 0:
        return None
    lo = float(grid[last_good])
    hi = float(grid[last_good + 1]) if last_good + 1 < len(grid) else math.inf
    p_lo = first_passage_prob(kappa, alpha, EPS_FLOOR, lo, E0, zs, d)
    return {"lo": lo, "hi": hi, "p_lo": p_lo}

print("="*78); print("Classical-sampling feasibility envelope (model-level; no artifacts written)"); print("="*78)

# Regression anchor against Approach G's documented first-passage point.
p_reg = None
for N in [4000]:
    E0, zs = make_stream(N, D_REF, 8, seed=7)
    p_noisy = first_passage_prob(3.0, 8, EPS_FLOOR, .05, E0, zs)
    p_clean = first_passage_prob(3.0, 8, EPS_FLOOR, 0.0, E0, zs)
check("reproduces Approach G anchor P(k=3,a=8,s=.05)~36.7%", abs(p_noisy*100 - 36.7) < .2)
check("noiseless first passage is certain at alpha=8,kappa=3", p_clean == 1.0)

scenarios = [
    ("slow chemical environment", dict(t_s=.001, tau_env=60.0)),
    ("fast oscillation, fast classical events", dict(t_s=.001, tau_env=.05)),
    ("moderate env, slow biochemical commitment", dict(t_s=.100, tau_env=.20)),
    ("fast env, slow commitment (W1 stress)", dict(t_s=.100, tau_env=.05)),
]
kappas = [2.0, 3.0, 4.42]

for name, p in scenarios:
    t_s, tau_env = p["t_s"], p["tau_env"]
    tau_loop = 2*L_UM/V_EFF + t_s
    alpha = tau_env/tau_loop
    print(f"\n{name}: L={L_UM*1e6:.0f} um, v={V_EFF*1e3:.0f} mm/s, t_s={t_s*1e3:.0f} ms, "
          f"tau_env={tau_env if tau_env>=1 else tau_env*1e3:.3g}{'' if tau_env>=1 else 'ms'}, "
          f"tau_loop={tau_loop*1e3:.2f} ms, alpha={alpha:.3g}")
    if alpha <= 1:
        print("  W1 FAIL — loop cannot complete before the environment changes; "
              "classical vs quantum sampling is irrelevant at this budget.")
        continue
    for kappa in kappas:
        rho = rho_star(kappa)
        residual = rho**alpha
        w2 = residual < EPS_FLOOR
        if not w2 and alpha <= CAP_STEPS:
            print(f"  kappa={kappa:.2f}: W2 binds (residual={residual:.3g} >= {EPS_FLOOR}); "
                  "majority success impossible by endpoint bound, so no s helps.")
            continue
        env = s_envelope(kappa, alpha, .5)
        cap_note = f"cap={CAP_STEPS}-step lower bound" if alpha > CAP_STEPS else "exact horizon"
        if env is None:
            print(f"  kappa={kappa:.2f}: W2 residual={residual:.3g}; no s in grid reaches P>=50% ({cap_note}).")
        else:
            hi_txt = f"{env['hi']:.4f}" if math.isfinite(env["hi"]) else "grid edge"
            print(f"  kappa={kappa:.2f}: W2 residual={residual:.3g}; s_50 envelope [{env['lo']:.4f}, {hi_txt}] "
                  f"(P>=50% up to lo; first grid fail at hi) ({cap_note}).")

# Informational: effective-dimension penalty for the norm criterion.
print("\nEffective-dimension penalty (informational, kappa=3 alpha=8 s=.05):")
for d in [2, 4, 8]:
    E0d, zsd = make_stream(1000, d, 8, seed=7)
    pd = first_passage_prob(3.0, 8, EPS_FLOOR, .05, E0d, zsd, d=d)
    print(f"  d={d}: P(within budget)={pd*100:.1f}%")

nfail = sum(1 for _, ok in PASS if not ok)
print(f"\n{len(PASS)-nfail}/{len(PASS)} checks passed")
if nfail:
    raise SystemExit(1)
