"""
Approach F - modeling Theorem III's basin AT SCALE: does the basin of z* survive nesting,
and what kills it? Model: diagonal error dynamics e_{t+1} = ((1-xi)I - eta*M)e_t with M's
eigenvalues mu_j spanning [mu_min, kappa*mu_min]; speed-optimal step
eta* = 2(1-xi)/(mu_min+mu_max), which reproduces rho* = (1-xi)(kappa-1)/(kappa+1) exactly.

Basin measure: fraction of an initial-error ensemble (e0 ~ N(0,I), d=8 dims, fixed seed)
whose norm stays below eps_floor after the budget alpha_0 steps - Theorem III's basin,
estimated empirically instead of assumed nonempty-and-open.

Two arms:
  F1 depth sweep kappa_n = 3+0.4n (docs/17 Part 2 curve): basins must collapse at the
     level docs/17 says fails first (n=4 for alpha_0=5, eps_floor=0.1).
  F2 multiplexing arm: kappa_eff = k_mult(M,c) from Approach E; basin fraction vs M per
     overlap c - basins must vanish exactly at the M_max boundary there.

Deterministic (seeded). Run: python3 formal/scad_basin_at_scale.py
"""
import math, os as _os
import numpy as np

OUT_DIR = str(_os.path.join(str(_os.path.dirname(_os.path.abspath(__file__))), "..", "results", "models"))
_os.makedirs(OUT_DIR, exist_ok=True)

PASS=[]
def check(name, cond): PASS.append((name,bool(cond))); print(f"  [{'PASS' if cond else 'FAIL'}] {name}")

def rho_star(kappa, xi=0.0): return (1-xi)*(kappa-1)/(kappa+1)
def residual(kappa, alpha_0, eps_floor, xi=0.0): return rho_star(kappa,xi)**alpha_0 < eps_floor
def k_mult(M,c):
    if M<=1: return 1.0
    lam_min = 1.0-c
    if lam_min <= 1e-9: return float('inf')
    return ((1.0-c)+c*M)/lam_min

def eta_star(kappa, xi=0.0):
    mu_min, mu_max = 1.0, kappa
    return 2*(1-xi)/(mu_min+mu_max)

def basin_fraction(kappa, alpha_0, eps_floor, d=8, n_ens=4000, seed=7, xi=0.0):
    eta = eta_star(kappa, xi)
    mus = np.geomspace(1.0, kappa, d)
    a = (np.abs((1-xi) - eta*mus))**alpha_0          # per-direction shrink over budget
    rng = np.random.default_rng(seed)
    E0 = rng.normal(0.0, 1.0, (n_ens, d))
    Ef = E0 * a[None,:]
    return float(np.mean(np.linalg.norm(Ef, axis=1) < eps_floor))

print("="*72); print("F0: speed-optimal eta reproduces rho* exactly"); print("="*72)
for kappa in [2.0, 3.0, 4.42]:
    mu_min, mu_max = 1.0, kappa
    eta = eta_star(kappa)
    # exact: eigenvalues at the two extremes; interior ones lie between them in magnitude
    a_lo = abs(1 - eta*mu_min); a_hi = abs(1 - eta*mu_max)
    got = max(a_lo, a_hi)
    expect = (kappa-1)/(kappa+1)   # xi=0 => rho*
    check(f"kappa={kappa}: worst-direction rate {got:.6f} == rho* {expect:.6f}", abs(got-expect)<1e-9)

print("="*72); print("F1: depth sweep kappa_n = 3 + 0.4n (alpha_0=5, eps_floor=0.1)"); print("="*72)
print("   n | kappa_n | analytic residual rho*^a | MC basin fraction")
frac_hist=[]
for n in range(0,7):
    kn = 3+0.4*n
    res = rho_star(kn)**5
    bf = basin_fraction(kn,5,0.1)
    frac_hist.append((n,kn,res,bf))
    print(f" {n:2d} | {kn:6.2f} | {res:.4f}" + ("  <- exceeds eps_floor (W2 binds)" if res>=0.1 else "                    ") + f"| {bf*100:5.1f}%")
ncrit_analytic = next((n for n in range(7) if rho_star(3+0.4*n)**5 >= 0.1), None)
check("analytic first failing level == docs/17's 'level 4'", ncrit_analytic==4)
mono = all(frac_hist[i][3] > frac_hist[i+1][3] for i in range(len(frac_hist)-1))
check("MC basin fraction monotonically decreasing with depth", mono)

print("="*72); print("F2: multiplexing arm - basins vs co-hosted loops M"); print("="*72)
alpha_0, eps_floor = 5.0, 0.1
for c in [0.0, 0.3, 0.5]:
    kc = (eps_floor**(1/alpha_0)); kcrit=(1+kc)/(1-kc)
    # strict W2 rule (F5, same definition as Approach E's M_max): equality excluded at exact-integer val
    mmax = float('inf') if c<1e-9 else max(1, math.ceil((kcrit-1)*(1-c)/c) - 1)
    print(f"  overlap c={c}: M_max boundary = {mmax}")
    Ms = list(range(1, min(mmax+2, 9))) if mmax != float('inf') else list(range(1,5))
    for M in Ms:
        ke = k_mult(M,c); res = rho_star(ke)**alpha_0; bf = basin_fraction(ke,alpha_0,eps_floor)
        tag = "OK" if res<eps_floor else "basin empty (W2)"
        print(f"    M={M}: kappa_eff={ke:6.2f}  residual={res:.4f}  basin={bf*100:5.1f}%  {tag}")

nfail=sum(1 for _,ok in PASS if not ok)
print(f"\n{len(PASS)-nfail}/{len(PASS)} checks passed")

# ---------- figure ----------
from matplotlib import pyplot as plt
fig,(ax1,ax2)=plt.subplots(1,2,figsize=(11.5,4.6))
ns=[t[0] for t in frac_hist]; bfs=[t[3]*100 for t in frac_hist]
ax1.plot(ns,bfs,'o-',color='b',lw=2,label="MC basin fraction")
for n,kn,res,bf in frac_hist:
    if res>=0.1:
        ax1.axvline(n,color='r',alpha=0.7,ls='--'); break
ax1.set_xlabel("nesting depth n"); ax1.set_ylabel("basin fraction [%]  (e0 ~ N(0,I), d=8)")
ax1.set_ylim(0,105); ax1.grid(alpha=0.3); ax1.legend(fontsize=8)
Ms=np.arange(1,7)
colors={0.0:'k',0.3:'g',0.5:'b'}
for c in colors:
    ys=[basin_fraction(k_mult(M,c),5,0.1)*100 for M in Ms]
    ax2.plot(Ms,ys,'o-',color=colors[c],lw=1.8,label=f"overlap c={c}")
kc=(0.1**0.2); kcrit=(1+kc)/(1-kc); mmax=max(1, math.ceil((kcrit-1)*0.5/0.5) - 1)  # strict rule (F5), same as F2 arm
ax2.axvline(mmax,color='r',alpha=0.7,ls='--')
ax2.text(mmax+0.15,40,f"M_max={mmax} (c=0.5)",color='r',fontsize=8)
ax2.set_xlabel("co-hosted loops M"); ax2.set_ylabel("basin fraction [%]")
ax2.set_ylim(0,105); ax2.grid(alpha=0.3); ax2.legend(fontsize=8)
fig.suptitle("Approach F: Theorem III's basin at scale - depth (left) and multiplexing (right)",fontsize=9)
fig.tight_layout()
fig.savefig(OUT_DIR+"/scad_basin_at_scale.png",dpi=110)
print(f"wrote {OUT_DIR}/scad_basin_at_scale.png")
