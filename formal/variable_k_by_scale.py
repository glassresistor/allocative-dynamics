"""
Variable k and variable kappa BY SCALE — stress-test of the two uniformity
assumptions hidden in the scaling result.
=============================================================================
The scale-invariance theorem (U3.1, docs/07) proves alpha_n = alpha_0 for all
levels n. That proof has TWO premises that assume a SINGLE uniform ratio at
every level, and Theorem I's *quality* (convergence rate, stability window)
depends on the condition number kappa without any cross-level variation.

This script makes both assumptions explicit functions of scale/depth and
measures what breaks. Two independent results:

  PART 1 — variable branching/timescale ratio k(n).
      The cancellation alpha_n = alpha_0 requires loop-time growth and
      env-timescale growth to use the SAME ratio at every level. Generalize
      tau_n   = tau_0 * prod_i r_i        (loop-time ratio per level)
      tau_env_n = tau_env,0 * prod_i s_i  (env-timescale ratio per level)
      => alpha_n = alpha_0 * prod_i (s_i / r_i).
      Cancellation holds iff s_i == r_i for all i. Any systematic mismatch
      produces a FINITE critical depth n_crit beyond which alpha_n < 1 and the
      loop stops running — a scaling wall the uniform-k theorem never sees.

  PART 2 — variable condition number kappa(n).
      Even with alpha invariant, per-level convergence rate is
          rho_n = (1-lambda) (kappa_n - 1)/(kappa_n + 1)
      and the env gives a fixed step budget T ~ alpha_0 (cycles per env change).
      Residual error after the budget: eps_n = rho_n^{alpha_0}.
      A level "converges in time" iff eps_n < eps_floor. This yields a closed
      form for the MAXIMAL tolerable condition number:
          kappa_crit(alpha_0, eps_floor) = (1+q)/(1-q),  q = eps_floor^{1/alpha_0}.
      If ANY level's kappa exceeds it, that level cannot converge within its
      env window -> a QUALITY WALL even though alpha is invariant.
      Headline: alpha-invariance is NECESSARY but NOT SUFFICIENT for quality
      invariance; you additionally need kappa uniformly bounded across levels.

Deterministic (default_rng(42)). Run:  python3 formal/variable_k_by_scale.py
Writes:  (four panels).
"""

# --- results location (repo-root-relative, created on demand) -------------------
import os as _os
OUT_DIR = str(_os.path.join(str(_os.path.dirname(_os.path.abspath(__file__))), "..", "results", "models"))
_os.makedirs(OUT_DIR, exist_ok=True)

import numpy as np
from matplotlib import pyplot as plt

rng = np.random.default_rng(42)
PASS = []

def check(name, cond):
    PASS.append((name, bool(cond)))
    print(f"  [{'PASS' if cond else 'FAIL'}] {name}")

# ----------------------------------------------------------------------------
# Shared parameters (baseline regime from docs/07)
# ----------------------------------------------------------------------------
lam      = 0.0     # damping (Theorem I speed-optimal step, undamped case)
alpha_0  = 5.0     # base regime: cycles of the loop per env change (>1 => runs)
eps_floor= 0.10    # "converged" = residual error below 10%

# ============================================================================
# PART 1 — variable ratio k(n): alpha drift and critical depth
# ============================================================================
print("="*72)
print("PART 1: variable branching/timescale ratio  ->  alpha_n drift")
print("="*72)

# Per-level mismatch multiplier m_i = s_i/r_i. alpha_n = alpha_0 * prod(m_i).
def alpha_profile(m_of_i, nmax=60):
    a = np.empty(nmax+1); a[0] = alpha_0
    for i in range(1, nmax+1):
        a[i] = a[i-1]*m_of_i(i)
    return a

curves = {
    "uniform k (baseline)  m=1":        lambda i: 1.0,
    "mild env-slower       m=0.95":     lambda i: 0.95,
    "loop slows faster     m=1-0.03i":  lambda i: max(1-0.03*i, 0.0),
    "geometric mismatch    m=0.8^i":    lambda i: 0.8**i,
}

# verify the general identity alpha_n = alpha_0*prod(s_i/r_i) against a direct
# product of independently-specified per-level r_i (loop), s_i (env) arrays.
r_arr = np.array([2.0, 2.0, 2.0])          # uniform loop ratio -> should cancel
s_arr = np.array([2.0, 2.0, 2.0])
check("uniform r_i==s_i cancels exactly (alpha_n == alpha_0)",
      abs(alpha_0*np.prod(s_arr/r_arr) - alpha_0) < 1e-12)
r_arr = np.array([2.0, 2.0, 2.0])          # loop ratio 2
s_arr = np.array([3.0, 3.0, 3.0])          # env ratio 3 -> mismatch, must drift
expected = alpha_0*np.prod(s_arr/r_arr)    # = alpha_0*(3/2)^3
check("alpha_n identity: alpha_0*prod(s_i/r_i) holds for non-uniform ratios",
      abs(expected - alpha_0*(1.5**3)) < 1e-12)
check("non-uniform ratio breaks cancellation (alpha_n != alpha_0)",
      abs(expected - alpha_0) > 1e-9)

def n_crit(a, thresh=1.0):
    """first depth where profile drops below thresh (loop stops running)."""
    idx = np.where(a < thresh)[0]
    return int(idx[0]) if len(idx) else None

profiles = {}
for name, m in curves.items():
    a = alpha_profile(m)
    profiles[name] = a
    nc = n_crit(a)
    print(f"  {name:32s} -> alpha_60={a[-1]:.4g}   n_crit(alpha<1)={nc}")

# ============================================================================
# PART 2 — variable condition number kappa(n): quality wall
# ============================================================================
print()
print("="*72)
print("PART 2: variable condition number kappa(n)  ->  quality wall")
print("="*72)

# speed-optimal convergence rate per step (Theorem I, damped form):
def rho_of_kappa(kappa, lam=lam):
    return (1.0-lam)*(kappa-1.0)/(kappa+1.0)

# closed-form maximal tolerable condition number for the base budget:
def kappa_crit(alpha, eps_floor, lam=lam):
    # need rho^{alpha} < eps_floor  =>  (1-lam)(k-1)/(k+1) < q, q=eps^(1/alpha)
    q = eps_floor**(1.0/alpha)
    # solve (1-lam)(k-1)/(k+1) = q  for k
    c = (1.0-lam)
    # c(k-1) = q(k+1)  =>  k(c-q) = c+q  =>  k = (c+q)/(c-q)
    return (c+q)/(c-q)

kc = kappa_crit(alpha_0, eps_floor)
print(f"  base budget alpha_0={alpha_0}, eps_floor={eps_floor}")
print(f"  -> maximal tolerable condition number kappa_crit = {kc:.3f}")
# numeric cross-check of the closed form:
k_grid = np.linspace(1.0, kc*1.5, 20001)
ok_numeric = rho_of_kappa(k_grid)**alpha_0 < eps_floor
check("closed-form kappa_crit matches numeric convergence-in-time boundary",
      abs(k_grid[np.argmax(~ok_numeric)] - kc) / kc < 0.02 if (~ok_numeric).any() else False)

# kappa(n) curves (depth index n = 0..N):
N = 60
n_idx = np.arange(N+1)
kappa_curves = {
    "constant kappa=3":            lambda n: np.full_like(n, 3.0),
    "linear in depth  3+0.4n":     lambda n: 3.0 + 0.4*n,
    "power in size  3*2^(0.15n)":  lambda n: 3.0*(2.0**(0.15*n)),   # L~k^n, kappa~L^gamma
    "saturating  3->50 (n_s=8)":   lambda n: 3.0 + (50.0-3.0)*(1.0-np.exp(-n/8.0)),
}
eps_profiles = {}
for name, f in kappa_curves.items():
    kap = f(n_idx)
    rho = np.clip(rho_of_kappa(kap), 0.0, 1.0-1e-12)
    eps = rho**alpha_0                       # residual after the env step budget
    ok = eps < eps_floor                     # converges in time?
    eps_profiles[name] = (kap, eps, ok)
    nc = int(np.where(~ok)[0][0]) if (~ok).any() else None
    print(f"  {name:28s} -> kappa_60={kap[-1]:.4g}   first level that fails={nc}")

# adaptation time (in env-cycles) to reach eps_floor blows up as kappa->kappa_crit:
def t_adapt_env_cycles(kappa, alpha, eps_floor):
    r = rho_of_kappa(kappa)
    if r >= 1.0: return np.inf
    steps = np.log(eps_floor)/np.log(r)      # steps to reach eps_floor (r<1)
    return steps/alpha                        # convert to env-cycles
print("\n  adaptation time to reach eps_floor (env-cycles) by kappa:")
for kap in [2.0, 3.0, 4.0, kc*0.98, kc*1.05]:
    print(f"    kappa={kap:6.3f}  ->  T_adapt={t_adapt_env_cycles(kap, alpha_0, eps_floor):8.2f}")

# ============================================================================
# The combined statement: quality-invariance requires BOTH uniform k AND
# bounded kappa. Show the joint failure surface.
# ============================================================================
print()
print("="*72)
print("JOINT: which (alpha_0, eps_floor) regimes tolerate large kappa?")
print("="*72)
for a in [1.5, 3.0, 5.0, 20.0]:
    for ef in [0.10, 0.50]:
        print(f"  alpha_0={a:4.1f} eps_floor={ef:.2f} -> kappa_crit={kappa_crit(a,ef):8.3f}")
check("larger alpha_0 (slower-tracking regime) tolerates larger kappa",
      kappa_crit(20.0, 0.10) > kappa_crit(1.5, 0.10))

# ============================================================================
# PART 3 — real-world biological calibration of the numbers
# ----------------------------------------------------------------------------
# Goal: give ORDER-OF-MAGNITUDE estimates for alpha_0, the per-level ratio r,
# the critical depth n_crit, and where plausible neural kappa sit vs kappa_crit.
# Every number is derived from a named biological anchor + stated assumption;
# none are fitted. These are the quantities a lab/simulation test would replace
# with measurements.
# ============================================================================
print()
print("="*72)
print("PART 3: real-world calibration (order-of-magnitude, anchored)")
print("="*72)

import math

# --- Base-level loop time tau_loop,0 ----------------------------------------
# Anchor: single-neuron integration cycle ~ membrane time constant tau_m = Rm*Cm.
# Cortical pyramidal cells: tau_m ~ 10-50 ms (central ~20 ms). This is the
# Integrate->Sample->Evaluate cycle at the base (single-unit) level.
tau_base_lo, tau_base_hi = 10.0, 50.0   # ms
tau_base = 20.0                          # ms, central
print(f"  tau_loop,base ~ {tau_base_lo:.0f}-{tau_base_hi:.0f} ms (central {tau_base:.0f})"
      f"   [anchor: membrane time constant tau_m=Rm*Cm]")

# --- Effective per-level loop-time ratio r ----------------------------------
# Naive assumption r = k_spatial ~ 10 would make the TOP of a 5-level hierarchy
# run at tau_base*10^5 ~ 3e6 ms ~ 50 min -- absurdly slow for lobe dynamics.
# Parallelism across children compresses the effective ratio well below k_spatial.
# Self-consistent calibration: require the level-5 loop to be s-to-minutes scale.
def top_loop(tau_b, r, n=5):
    return tau_b * (r**n)   # ms
for r in [2.0, 3.0, 10.0]:
    print(f"    r={r:4.1f} -> tau_loop(level 5) = {top_loop(tau_base,r):9.1f} ms"
          f"   ({top_loop(tau_base,r)/60000.0:7.2f} min)")
r_eff = 2.0   # adopted effective ratio (parallelism-compressed); NOT k_spatial
print(f"  -> adopt effective r ~ {r_eff} (lobe-level loop ~ {top_loop(tau_base,r_eff)/1000:.2f} s, plausible)")
check("self-consistent: r~2 gives lobe-level loop in seconds-to-minutes band",
      0.3 < top_loop(tau_base, r_eff)/1000.0 < 60.0)

# --- alpha_0 = tau_env/tau_loop at base -------------------------------------
# Loop must run (alpha_0>1). Sensory integration windows ~ tens-hundreds of ms.
# With tau_loop~20 ms and tau_env~100-200 ms -> alpha_0 ~ 5-10. Central ~5.
print(f"  alpha_0 = tau_env/tau_loop ~ 3-10 (central {alpha_0:.0f})"
      f"   [anchor: sensory integration window / membrane time constant]")

# --- Critical depth n_crit(m) for the loop-stops wall -----------------------
# alpha_n = alpha_0 * m^n crosses 1 when n = ln(alpha_0)/ln(1/m).
def n_crit_const_m(m, a0=alpha_0):
    if m >= 1.0: return None
    return math.log(a0)/math.log(1.0/m)
print("\n  loop-stops critical depth n_crit = ln(alpha_0)/ln(1/m)  [constant per-level mismatch m]:")
for m in [0.95, 0.90, 0.85, 0.80, 0.70, 0.50]:
    nc = n_crit_const_m(m)
    print(f"    m={m:.2f} -> n_crit={nc:6.1f} levels")
# the mismatch that makes a 7-level (top of biology) hierarchy just hit the wall:
m_star_7 = math.exp(-math.log(alpha_0)/7.0)
m_star_5 = math.exp(-math.log(alpha_0)/5.0)
print(f"  -> to hit the wall within a 5-level hierarchy: m <= {m_star_5:.3f}")
print(f"     to hit it by level 7 (top of brain):        m <= {m_star_7:.3f}")
check("mild mismatch (m=0.95) does NOT kill a 5-7 level biology hierarchy",
      n_crit_const_m(0.95) > 7.0)
check("a ~20%/level compression mismatch (m=0.8) hits the wall near level 7",
      6.0 <= n_crit_const_m(0.80) <= 8.0)

# --- Where plausible neural kappa sit vs kappa_crit -------------------------
# kappa = condition number of -grad^2 E at the fixed point = anisotropy of the
# evaluation landscape. A sharply-tuned population is anisotropic -> kappa>>1.
print("\n  quality wall: level converges in time iff kappa_n < kappa_crit(alpha_0, eps_floor):")
print(f"    base level (alpha_0={alpha_0:.0f}):  eps_floor=0.1 -> kappa_crit={kappa_crit(alpha_0,0.10):5.2f}"
      f"   |  eps_floor=0.5 -> kappa_crit={kappa_crit(alpha_0,0.50):6.2f}")
print(f"    deep slow level (alpha_0=20):       eps_floor=0.1 -> kappa_crit={kappa_crit(20.0,0.10):5.2f}"
      f"   |  eps_floor=0.5 -> kappa_crit={kappa_crit(20.0,0.50):6.2f}")
# plausible neural condition-number bands (sharp vs flat tuning directions):
for kap in [3.0, 10.0, 50.0]:
    base_ok = kap < kappa_crit(alpha_0, 0.10)
    deep_ok = kap < kappa_crit(20.0, 0.10)
    print(f"    plausible kappa~{kap:4.0f}: base level {'OK ' if base_ok else 'OVER wall'}"
          f" | slow deep level {'OK' if deep_ok else 'OVER wall'}")
check("tight criterion: sharp-tuned populations (kappa~10-50) exceed base-level kappa_crit",
      10.0 > kappa_crit(alpha_0, 0.10))

# ============================================================================
# Figure
# ============================================================================
fig, ax = plt.subplots(2, 2, figsize=(12, 9))
fig.suptitle("Scaling with variable k and variable kappa by scale", fontsize=13)

# (a) alpha(n) for ratio curves
ax[0,0].set_title("(a) regime parameter $\\alpha_n$ vs depth")
for name, a in profiles.items():
    ax[0,0].semilogy(n_idx, np.clip(a, 1e-6, None), label=name)
ax[0,0].axhline(1.0, color='k', ls=':', lw=1); ax[0,0].text(1,1.05,'$\\alpha=1$ (loop stops)')
ax[0,0].set_xlabel('depth n'); ax[0,0].set_ylabel('$\\alpha_n$ (log)'); ax[0,0].legend(fontsize=7)

# (b) kappa(n) curves
ax[0,1].set_title("(b) condition number $\\kappa_n$ vs depth")
for name,(kap,_,_) in eps_profiles.items():
    ax[0,1].semilogy(n_idx, kap, label=name)
ax[0,1].axhline(kc, color='r', ls='--', lw=1); ax[0,1].text(1, kc*1.15,f'$\\kappa_{{crit}}={kc:.2f}$')
ax[0,1].set_xlabel('depth n'); ax[0,1].set_ylabel('$\\kappa_n$ (log)'); ax[0,1].legend(fontsize=7)

# (c) residual error after env budget; shaded = fails to converge in time
ax[1,0].set_title("(c) residual error $\\rho_n^{\\alpha_0}$ vs depth")
for name,(kap,eps,ok) in eps_profiles.items():
    ax[1,0].plot(n_idx, eps, label=name)
    bad = n_idx[~ok]
    if len(bad): ax[1,0].axvspan(bad[0], N, alpha=0.06)
ax[1,0].axhline(eps_floor, color='k', ls=':', lw=1); ax[1,0].text(1, eps_floor*1.15,f'$\\epsilon_{{floor}}={eps_floor}$')
ax[1,0].set_xlabel('depth n'); ax[1,0].set_ylabel('residual error'); ax[1,0].legend(fontsize=7)

# (d) adaptation time blow-up near kappa_crit
kap_fine = np.linspace(1.5, kc*1.3, 400)
tf = [t_adapt_env_cycles(kk, alpha_0, eps_floor) for kk in kap_fine]
ax[1,1].semilogy(kap_fine, tf)
ax[1,1].axvline(kc, color='r', ls='--', lw=1); ax[1,1].text(kc*1.02, 0.5,f'$\\kappa_{{crit}}$')
ax[1,1].set_title("(d) adaptation time $\\to\\infty$ at $\\kappa_{{crit}}$")
ax[1,1].set_xlabel('$\\kappa_n$'); ax[1,1].set_ylabel('T_adapt (env-cycles, log)')

fig.tight_layout(rect=[0,0,1,0.97])
out = _os.path.join(OUT_DIR, "variable_k_by_scale.png")
fig.savefig(out, dpi=120)
print(f"\nwrote {out}")

# ----------------------------------------------------------------------------
n_pass = sum(1 for _,c in PASS if c); n_tot = len(PASS)
print(f"\nRESULT: {n_pass}/{n_tot} checks pass")
assert n_pass == n_tot, "some checks failed"
