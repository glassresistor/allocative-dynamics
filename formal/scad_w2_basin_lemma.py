"""
W2-basin minority lemma — deterministic check (research note for HARD_OFF F7).

Claim status: [PROVEN given premises] for the bound below, plus [VERIFIED in simulation]
on Approach F's sampled parameter paths. This script writes no artifacts and is run by
scripts/verify.sh (cheap deterministic sims); it exists so the lemma can be re-checked without
importing (and triggering) scad_basin_at_scale.py.

Lemma (W2 => minority basin; diagonal Approach-F/G model). Fix xi in [0,1), alpha>0,
eps_floor>0 and d>=2. Let mu_min=1<mu_max=kappa be included among the directions
eigenvalues of -grad^2 E used by Theorem I / Approach F, eta* = 2(1-xi)/(mu_min+mu_max),
and a_j(kappa) = |(1-xi)-eta* mu_j|^alpha. Define r(kappa)=rho*(kappa)^alpha with
rho*=(1-xi)(kappa-1)/(kappa+1). For e0~N(0,I_d), let b(kappa)=P(||e_final||<eps_floor).
Then:
  (1) Success ||e_final||<eps implies every coordinate condition |a_j X_j|<eps;
      independence gives the valid upper bound
          b(kappa) <= prod_j P(|N(0,1)| < eps/a_j) = prod_j erf((eps/a_j)/sqrt2).
  (2) If W2 binds for that kappa (r>=eps_floor), then at least two endpoint directions have
      a_endpoint=r, so success forces |X|<eps/r<=1 in both; hence
          b(kappa) <= [erf(1/sqrt2)]^2 < 1/2.
      A constant-free analytic upper bound for the same Gaussian factor is
          P(|N|<1) = (2/sqrt(2pi)) int_0^1 e^{-t^2/2} dt
                   <= (2/sqrt(pi)) atan(1/sqrt2),
      using e^{-u}<=1/(1+u); its square is also <1/2.
Premises made explicit: d>=2 with mu_min<mu_max both present; xi in [0,1); alpha>0;
eps_floor>0; deterministic contraction (sampling noise s=0).

Continuity (PROVEN given premises, for fixed d/alpha/xi): for each fixed e0 the map
kappa -> A_kappa e0 is continuous because eta* and geomspace(1,kappa,d) are continuous and
the norm is continuous; hence 1_{||A_kappa e0||<eps_floor} converges pointwise a.e. as
kappa_n->kappa (boundary has Gaussian measure zero), so dominated convergence gives
b(kappa_n)->b(kappa).

Monotonicity decision: do NOT claim b(kappa) monotone in general. The obvious per-coordinate
domination route fails for d>=4: interior directions can contract faster as kappa grows while
endpoints slow down (e.g., with xi=0, alpha=1, the third geomspace direction of d=4 has
|1-eta*mu_j| ~ 0.040 at kappa=3 but ~0.008 at kappa=4). Approach F's sampled depth/multiplexing
grids and a fine common-random-number scan (d in {2,4,8}, alpha in {1,5}, eps=.1) show no
increases, but that is evidence for the tested paths, not a theorem. Keep monotonicity as an
open item / simulation-verified claim unless an aggregate majorization or stochastic-dominance
proof is produced.
"""
import math
import numpy as np

PASS = []
def check(name, cond):
    PASS.append((name, bool(cond)))
    print(f"  [{'PASS' if cond else 'FAIL'}] {name}")

def rho_star(kappa, xi=0.0):
    return (1-xi)*(kappa-1)/(kappa+1)

def eta_star(kappa, xi=0.0):
    mu_min, mu_max = 1.0, kappa
    return 2*(1-xi)/(mu_min+mu_max)

def direction_rates(kappa, alpha, xi=0.0, d=8):
    mus = np.geomspace(1.0, kappa, d)
    return np.abs((1-xi) - eta_star(kappa, xi)*mus)**alpha

def mc_basin_fraction(kappa, alpha=5.0, eps_floor=0.1, xi=0.0, d=8, n_ens=4000, seed=7):
    """Same deterministic estimator as formal/scad_basin_at_scale.py (copied to avoid import side effects)."""
    a = direction_rates(kappa, alpha, xi, d)
    rng = np.random.default_rng(seed)
    E0 = rng.normal(0.0, 1.0, (n_ens, d))
    Ef = E0 * a[None, :]
    return float(np.mean(np.linalg.norm(Ef, axis=1) < eps_floor))

def coordinatewise_upper_bound(kappa, alpha=5.0, eps_floor=0.1, xi=0.0, d=8):
    a = direction_rates(kappa, alpha, xi, d)
    p = 1.0
    for aj in a:
        if aj > 0:
            p *= math.erf((eps_floor/aj)/math.sqrt(2))  # P(|N|<z)=erf(z/sqrt2)
    return min(p, 1.0)

def endpoint_minority_bound(kappa, alpha=5.0, eps_floor=0.1, xi=0.0):
    r = rho_star(kappa, xi)**alpha
    if r < eps_floor:
        return None  # lemma only claims minority basin once W2 binds
    t = eps_floor/r
    assert t <= 1 + 1e-15
    return math.erf(t/math.sqrt(2))**2

def mc_tolerance(mc_frac, n_ens=4000):
    """MC-resolution slack: at least one sample's worth of resolution near p~1."""
    return max(5e-4, 3*math.sqrt(max(mc_frac*(1-mc_frac), 0)/n_ens))

def k_mult(M, c):
    if M <= 1:
        return 1.0
    lam_min = 1.0-c
    if lam_min <= 1e-9:
        return float('inf')
    return ((1.0-c)+c*M)/lam_min

print("="*72); print("L0: Gaussian constant and analytic upper bound"); print("="*72)
p_exact_sq = math.erf(1/math.sqrt(2))**2
p_analytic = (2/math.sqrt(math.pi))*math.atan(1/math.sqrt(2))  # via e^{-u}<=1/(1+u)
check(f"exact P(|N|<1)^2 < 0.5 ({p_exact_sq:.6f})", p_exact_sq < 0.5)
check(f"analytic upper bound squared < 0.5 ({p_analytic**2:.6f})", p_analytic**2 < 0.5)
check("analytic bound dominates exact probability", math.erf(1/math.sqrt(2)) <= p_analytic + 1e-15)

print("="*72); print("L1: endpoint contraction factors equal rho* for xi in [0, .3]"); print("="*72)
ok = True
for kappa in [2.0, 3.0, 4.6, 8.0]:
    for xi in [0.0, 0.1, 0.2, 0.3]:
        eta = eta_star(kappa, xi)
        lo = abs((1-xi) - eta*1.0)
        hi = abs((1-xi) - eta*kappa)
        target = (1-xi)*(kappa-1)/(kappa+1)
        ok &= max(abs(lo-target), abs(hi-target)) < 1e-12
check("both endpoint multipliers equal rho*", ok)

print("="*72); print("L2: depth grid kappa_n=3+0.4n (Approach F arm; alpha=5, eps=.1, d=8)"); print("="*72)
depth_points = [(n, 3+0.4*n) for n in range(7)]
expected_depth = {3: 40.1, 4: 25.2}  # documented Approach F percentages
for n, kappa in depth_points:
    r = rho_star(kappa)**5
    mc = mc_basin_fraction(kappa)*100
    ub = coordinatewise_upper_bound(kappa)*100
    emb = endpoint_minority_bound(kappa)
    valid = ub >= mc - mc_tolerance(mc)
    minority_ok = (emb is None) or (emb < 0.5 and mc < 50)
    print(f" n={n}: kappa={kappa:.2f} r={r:.4f} MC={mc:5.1f}% upper_all={ub:6.2f}% endpoint_bound={'<50' if emb is not None else 'n/a'}")
    check(f"depth n={n}: coordinatewise bound valid", valid)
    check(f"depth n={n}: W2-basin minority conclusion holds when r>=eps", minority_ok)
check("reproduces documented Approach F depth percentages (40.1/25.2)",
      abs(mc_basin_fraction(4.2)*100 - expected_depth[3]) < 0.06 and
      abs(mc_basin_fraction(4.6)*100 - expected_depth[4]) < 0.06)

print("="*72); print("L3: multiplexing arm (Approach F c=0/0.3/0.5 grid)"); print("="*72)
mux_points = [(c, M) for c in [0.0, 0.3, 0.5] for M in range(1, 9)]
expected_mux = {(0.3, 7): 49.7, (0.3, 8): 30.4, (0.5, 3): 49.7, (0.5, 4): 15.7}
for c, M in mux_points:
    kappa = k_mult(M, c)
    if not np.isfinite(kappa):
        continue
    r = rho_star(kappa)**5
    mc = mc_basin_fraction(kappa)*100
    ub = coordinatewise_upper_bound(kappa)*100
    emb = endpoint_minority_bound(kappa)
    valid = ub >= mc - mc_tolerance(mc)
    minority_ok = (emb is None) or (emb < 0.5 and mc < 50)
    print(f" c={c}: M={M} kappa_eff={kappa:6.2f} r={r:.4f} MC={mc:5.1f}% upper_all={ub:6.2f}% endpoint_bound={'<50' if emb is not None else 'n/a'}")
    check(f"mux c={c},M={M}: coordinatewise bound valid", valid)
    check(f"mux c={c},M={M}: W2-basin minority conclusion holds when r>=eps", minority_ok)
check("reproduces documented Approach F multiplexing percentages (49.7/30.4/15.7)",
      all(abs(mc_basin_fraction(k_mult(M,c))*100 - v) < 0.06 for (c,M),v in expected_mux.items()))

nfail = sum(1 for _, ok in PASS if not ok)
print(f"\n{len(PASS)-nfail}/{len(PASS)} checks passed")
if nfail:
    raise SystemExit(1)
