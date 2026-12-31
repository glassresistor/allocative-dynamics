"""
Approach G - measure-theoretic basin and the negative-entropy ledger.
Extends Approach F (deterministic contraction) with per-step sampling noise, turning
"converges within budget" into a stochastic measure/first-passage statement, and builds an
operational negentropy ledger from quantities that already exist in the corpus:

  Model: e_{t+1} = A e_t + s*z_t   (A = Approach F's per-direction multipliers; z ~ N(0,I))
  Rigorous Gaussian facts used here:
    - stationary variance per direction: v_inf_j = s^2/(1-a_j^2)        [AR(1)]
    - basin measure at budget alpha_0: P(||e_alpha|| < eps_floor)       [MC, seeded]
    - injection-side feasibility (NEW):  s^2 < eps_floor^2 * (1-rho*^2)
      per-cycle noise variance must fit under the convergence floor given contraction.
    - order extracted per cycle: dI = 0.5*ln(1+rho^2*SNR)              [U5, docs/21]

Ledger reading: a self-model persists iff it holds v_inf inside eps_floor (basin robust)
while evaluation extracts more order than sampling injects disorder. W2 (docs/17) is the
budget-side feasibility condition; this adds the injection-side one - complementary, not
redundant. Note the coupling: rho* -> 1 as kappa -> kappa_crit shrinks s*_crit, so
ill-conditioning RAISES the tolerable-noise bar (practice lowers kappa partly by doing so).

Organic/synthetic reading (see draft doc): metabolism keeps s low in cells; flat synthetic
nets score against targets, so dI from retrospective evaluation is structurally absent -
they can mimic contraction but not self-reference. No consciousness claims (docs/20 S6).

Deterministic (seeded). Run: python3 formal/scad_negentropy_ledger.py
"""
import math, os as _os
import numpy as np

OUT_DIR = str(_os.path.join(str(_os.path.dirname(_os.path.abspath(__file__))), "..", "results", "models"))
_os.makedirs(OUT_DIR, exist_ok=True)

PASS=[]
def check(name, cond): PASS.append((name,bool(cond))); print(f"  [{'PASS' if cond else 'FAIL'}] {name}")

def rho_star(kappa, xi=0.0): return (1-xi)*(kappa-1)/(kappa+1)
def eta_star(kappa, xi=0.0): return 2*(1-xi)/(1+kappa)          # mu_min=1, mu_max=kappa

def direction_rates(kappa, d=8, xi=0.0):
    mus = np.geomspace(1.0, kappa, d)
    return np.abs((1-xi) - eta_star(kappa,xi)*mus)               # per-direction |multiplier|

N_ENS, D = 4000, 8

def basin_with_noise(kappa, alpha_0, eps_floor, s, seed=7):
    a = direction_rates(kappa, D)
    rng = np.random.default_rng(seed)
    E = rng.normal(0.0, 1.0, (N_ENS, D))                          # e0 ~ N(0,I), unit prior scale
    for t in range(alpha_0):
        E = a[None,:]*E
        if s > 0: E = E + s*rng.standard_normal((N_ENS,D))
    return float(np.mean(np.linalg.norm(E,axis=1) < eps_floor)), E

def basin_det(kappa, alpha_0, eps_floor):
    a = direction_rates(kappa, D)
    rng = np.random.default_rng(7)
    E = rng.normal(0.0,1.0,(N_ENS,D)) * (a**alpha_0)[None,:]
    return float(np.mean(np.linalg.norm(E,axis=1)<eps_floor))

print("="*72); print("G1: stochastic basin vs deterministic Approach F"); print("="*72)
for kappa in [3.0, 4.42]:
    bf_det = basin_det(kappa,5,0.1)
    bf_nz  = basin_with_noise(kappa,5,0.1,s=0.0)[0]
    check(f"kappa={kappa}: noiseless MC == deterministic ({bf_det:.3f} vs {bf_nz:.3f})", abs(bf_det-bf_nz)<2e-3)
    for s in [0.05, 0.15]:
        bf_s = basin_with_noise(kappa,5,0.1,s=s)[0]
        print(f"    noise s={s}: basin fraction {bf_s*100:.1f}% (deterministic {bf_det*100:.1f}%)")
        check(f"kappa={kappa}, s={s}: noise lowers basin measure", bf_s <= bf_nz+1e-9)

print("="*72); print("G2: stationary variance matches AR(1) closed form v_inf=s^2/(1-a^2)"); print("="*72)
kappa, s = 3.0, 0.4
a = direction_rates(kappa, D)
rng = np.random.default_rng(11)
E = rng.normal(0.0,1.0,(N_ENS,D))
for t in range(600):                                            # burn-in to stationarity
    E = a[None,:]*E + s*rng.standard_normal((N_ENS,D))
v_emp = np.mean(E**2, axis=0)
v_inf = s**2/(1-a**2)
rel_err = np.max(np.abs(v_emp-v_inf)/v_inf)
print(f"    max relative error over {D} directions: {rel_err*100:.2f}%")
check("stationary variance matches closed form (<=5%)", rel_err < 0.05)

nfail=sum(1 for _,ok in PASS if not ok)
print(f"\n{len(PASS)-nfail}/{len(PASS)} checks passed so far")

print("="*72); print("G3: first-passage statistics - the wall as a quantile statement"); print("="*72)
def first_passage(kappa, alpha_0, eps_floor, s, seed=7):
    a = direction_rates(kappa, D)
    rng = np.random.default_rng(seed)
    E = rng.normal(0.0,1.0,(N_ENS,D))
    rng2 = np.random.default_rng(seed)
    E = rng2.normal(0.0,1.0,(N_ENS,D))
    first_hit = np.full(N_ENS, -1)
    for t in range(alpha_0):
        E = a[None,:]*E + (s*rng2.standard_normal((N_ENS,D)) if s>0 else 0)
        below = np.linalg.norm(E,axis=1) < eps_floor
        newly = below & (first_hit<0)
        first_hit[newly] = t
    hit_t = first_hit[first_hit>=0]
    p_hit = len(hit_t)/N_ENS
    med = float(np.median(hit_t)) if len(hit_t) else float('nan')
    q90 = float(np.percentile(hit_t,90)) if len(hit_t) else float('nan')
    return p_hit, med, q90

for s in [0.0, 0.05]:
    ph,med,q90 = first_passage(3.0, 8, 0.1, s)
    print(f"    kappa=3, budget alpha_0=8, noise s={s}: P(first passage within budget)={ph*100:.1f}%, median t={med:.0f}, q90 t={q90:.0f}")

print("="*72); print("G4: the two-wall ledger (budget-side W2 + injection-side, alpha_0=5)"); print("="*72)
eps_floor = 0.1; alpha_0 = 5
print("   kappa | rho*    | s*_crit=inj floor | v_inf at s=s*_crit | margin M | dI(SNR=1/s*) | W2 budget?")
for kappa in [2.0, 3.0, 4.42]:
    rs = rho_star(kappa)
    scrit = eps_floor*math.sqrt(1-rs**2)
    vinf = scrit**2/(1-rs**2)          # = eps_floor^2 by construction at the boundary
    M = 1 - vinf/eps_floor**2
    dI = 0.5*math.log(1+rs**2*(1/scrit))
    w2ok = rs**alpha_0 < eps_floor
    print(f"   {kappa:5.2f} | {rs:.3f} | {scrit:.4f}            | {vinf:.4f}             | {M:+.3f}  | {dI:.3f} nats     | {'OK' if w2ok else 'FAILS'}")
print("   Note: at the injection boundary v_inf = eps_floor^2 exactly (margin zero);")
print("   s*_crit SHRINKS as kappa grows -> ill-conditioning raises the tolerable-noise bar.")

# demo row: healthy budget but failed injection
rs3 = rho_star(3.0)
s_demo = 1.5*eps_floor*math.sqrt(1-rs3**2)
vinf_d = s_demo**2/(1-rs3**2)
print(f"   Demo (kappa=3, s=1.5*s*_crit={s_demo:.4f}): W2 budget OK ({rs3**alpha_0:.3f}<0.1)")
print(f"     but v_inf={vinf_d:.4f} > eps_floor^2=0.01 -> basin NOT robust despite healthy budget.")

# ---------- figure ----------
from matplotlib import pyplot as plt
fig,(ax1,ax2)=plt.subplots(1,2,figsize=(11.5,4.6))
budgets=np.arange(0,9)
for s,c in [(0.0,'k'),(0.05,'b'),(0.10,'r')]:
    ys=[basin_with_noise(3.0,b,0.1,s=s)[0]*100 for b in budgets]
    ax1.plot(budgets,ys,'o-',color=c,lw=1.8,label=f"noise s={s}")
ax1.set_xlabel("budget alpha_0 (cycles)"); ax1.set_ylabel("basin fraction [%]")
ax1.legend(fontsize=8); ax1.grid(alpha=0.3)
ss=np.linspace(0,0.25,60)
for kappa,col in [(2.0,'g'),(3.0,'b'),(4.42,'r')]:
    rs=rho_star(kappa)
    Ms=[1-(s**2/(1-rs**2))/eps_floor**2 for s in ss]
    ax2.plot(ss,Ms,color=col,lw=1.8,label=f"kappa={kappa}")
ax2.axhline(0,ls='--',color='gray')
for kappa,col in [(2.0,'g'),(3.0,'b'),(4.42,'r')]:
    rs=rho_star(kappa); scrit=eps_floor*math.sqrt(1-rs**2)
    ax2.plot([scrit],[0],'o',color=col,ms=7)
ax2.set_xlabel("per-cycle noise s"); ax2.set_ylabel("margin M = 1 - v_inf/eps^2")
ax2.legend(fontsize=8); ax2.grid(alpha=0.3)
fig.suptitle("Approach G: stochastic basin (left) and the two-wall negentropy ledger (right)",fontsize=9)
fig.tight_layout()
fig.savefig(OUT_DIR+"/scad_negentropy_ledger.png",dpi=110)
print(f"\nwrote {OUT_DIR}/scad_negentropy_ledger.png")

nfail=sum(1 for _,ok in PASS if not ok)
print(f"{len(PASS)-nfail}/{len(PASS)} checks passed total")
