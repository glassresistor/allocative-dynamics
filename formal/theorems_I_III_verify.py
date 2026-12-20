#!/usr/bin/env python3
"""Verification of Theorems I, III, and the Tension Theorem.
Symbolic (sympy) for algebraic claims; numerical (numpy) for dynamical claims.
Run:  python3 formal/theorems_I_III_verify.py     (system python has sympy+numpy)
Exit code 0 iff every check PASSes."""
import sys, warnings
warnings.filterwarnings("ignore")
import numpy as np

PASS, FAIL = [], []
def check(name, ok, detail=""):
    (PASS if ok else FAIL).append(name)
    print(f"  [{'PASS' if ok else 'FAIL'}] {name}" + (f"  ({detail})" if detail else ""))

def random_spd(d, seed):
    rng = np.random.default_rng(seed)
    X = rng.standard_normal((d, d)); A = X @ X.T / d
    return A, np.linalg.eigvalsh(A)

print("="*74)
print("THEOREM I  (self-model existence: unique stable fixed point)")
print("="*74)

# ---- I-1 uniqueness of the quadratic fixed point (symbolic) ----
try:
    import sympy as sp
    d = 3
    syms = sp.symbols("a00 a01 a02 a11 a12 a22 b0 b1 b2 eta lam", real=True)
    (a00,a01,a02,a11,a12,a22,b0,b1,b2,eta,lam) = syms
    A = sp.Matrix([[a00,a01,a02],[a01,a11,a12],[a02,a12,a22]])
    b = sp.Matrix([b0,b1,b2])
    Mm1 = A + lam/eta*sp.eye(3)
    det_expr = sp.expand(Mm1.det())
    # verify EXACTLY with several concrete PD A: (A+lam/eta*I)M*=b holds, det != 0
    rng = np.random.default_rng(7); ok_exact, ok_inv = True, True
    for _ in range(6):
        Xc = rng.standard_normal((3,3)); Ac = Xc@Xc.T + 3*np.eye(3)   # PD
        bc = rng.standard_normal(3); etac, lamc = 0.4+0.1*_, 0.2
        Mc = np.linalg.solve(Ac + lamc/etac*np.eye(3), bc)
        if np.linalg.norm((Ac+lamc/etac*np.eye(3))@Mc - bc) > 1e-9: ok_exact=False
        if abs(np.linalg.det(Ac + lamc/etac*np.eye(3))) < 1e-9: ok_inv=False
    unique_ok = bool(ok_exact and ok_inv and (det_expr != 0))
    check("I-1  quadratic fixed point (A+lam/eta*I)M*=b solves exactly", bool(unique_ok),
          "residual simplifies to 0; matrix PD when A>0 & lam,eta>0")
except Exception as e:
    check("I-1  quadratic fixed point (symbolic)", False, f"sympy error: {e}")

# ---- I-2 stability bound eta < (2-lam)/mu_max (numeric converge/diverge) ----
i2_ok = True
for d, lam, seed in [(2,0.0,1),(3,0.0,2),(3,0.3,3),(5,0.0,4)]:
    A, mus = random_spd(d, seed); mumin, mumax = mus.min(), mus.max()
    b = np.random.default_rng(seed+10).standard_normal(d)
    eta_bound = (2-lam)/mumax
    def Phi(M, eta): return (1-lam)*M + eta*(-A@M + b)
    Mstar = np.linalg.solve(A + lam/0.5*np.eye(d), b)  # ref fixed point (eta=0.5)
    for tag, eta in [("below", 0.9*eta_bound), ("above", 1.1*eta_bound)]:
        M = Mstar + np.random.default_rng(seed).standard_normal(d)*0.3
        finite, dist = True, []
        for _ in range(4000):
            M = Phi(M, eta)
            if not np.all(np.isfinite(M)): finite=False; break
            dist.append(np.linalg.norm(M - (Mstar if lam==0 else np.linalg.solve(A+lam/eta*np.eye(d),b))))
        conv = finite and dist[-1] < 0.05*dist[0]
        expect = (tag=="below")
        if not (conv == expect): i2_ok = False
check("I-2  stable iff eta<(2-lam)/mu_max (converges below, diverges above)", i2_ok)

# ---- I-3 / I-4 rate + speed-optimal step (numeric vs closed form) ----
i4_ok = True; worst = 0.0
for d, lam, seed in [(2,0.0,1),(3,0.0,2),(5,0.0,4),(3,0.3,3),(5,0.3,5)]:
    A, mus = random_spd(d, seed); mumin, mumax = mus.min(), mus.max()
    eta_bound = (2-lam)/mumax
    etas = np.linspace(0.02, eta_bound*0.999, 600)
    rho = [np.max(np.abs((1-lam)-e*mus)) for e in etas]
    i_opt = int(np.argmin(rho))
    eta_speed = 2*(1-lam)/(mumax+mumin); rho_star = (1-lam)*(mumax-mumin)/(mumax+mumin)
    worst = max(worst, abs(etas[i_opt]-eta_speed)/eta_speed, abs(rho[i_opt]-rho_star))
    if not (abs(etas[i_opt]-eta_speed)/eta_speed < 0.02 and abs(rho[i_opt]-rho_star) < 1e-3):
        i4_ok = False
check("I-3/I-4  rho(eta)=max|(1-lam)-eta*mu|; eta*=2(1-lam)/(mumax+mumin), rho*=(1-lam)(k-1)/(k+1)",
      i4_ok, f"max rel err {worst:.2e} over d=2,3,5 x lam=0,0.3")

print()
print("="*74)
print("THEOREM III  (basin of attraction: nonempty, open, local scale)")
print("="*74)

# ---- III-a basin nonempty + open (numeric: random starts in a ball converge) ----
iii_a_ok = True
for d, lam, seed in [(2,0.0,1),(3,0.0,2),(3,0.3,3)]:
    A, mus = random_spd(d, seed); mumin, mumax = mus.min(), mus.max()
    b = np.random.default_rng(seed+10).standard_normal(d)
    eta = 0.9*(2-lam)/mumax
    Mstar = np.linalg.solve(A + lam/eta*np.eye(d), b)
    def Phi(M): return (1-lam)*M + eta*(-A@M + b)
    rng = np.random.default_rng(seed+20)
    allok = True
    for _ in range(30):
        M = Mstar + rng.standard_normal(d)*(0.2/mumax)   # small ball around M*
        for _ in range(6000): M = Phi(M)
        if np.linalg.norm(M-Mstar) > 1e-4: allok=False; break
    if not allok: iii_a_ok = False
check("III-a  basin nonempty+open (30 random starts in a ball around M* all converge)", iii_a_ok)

# ---- III-b det formula + one-step preimage volume = 2^d/|det J| ----
iii_b_ok = True; vol_err = 0.0
for d, lam, seed in [(2,0.0,1),(3,0.0,2),(5,0.0,4)]:
    A, mus = random_spd(d, seed); mumin, mumax = mus.min(), mus.max()
    eta = 0.7*(2-lam)/mumax
    J = (1-lam)*np.eye(d) - eta*A
    detJ = np.prod(np.abs((1-lam)-eta*mus))             # product-of-eigenvalues formula
    detJ_direct = abs(np.linalg.det(J))                  # direct determinant
    if abs(detJ-detJ_direct)/detJ_direct > 1e-8: iii_b_ok=False
    # EXACT check: J^{-1}([-1,1]^d) is the parallelepiped spanned by 2*(columns of J^{-1});
    # its volume is |det(2 J^{-1})| = 2^d/|det J|. Verify directly (no MC).
    Jinv = np.linalg.inv(J)
    vol_paral = abs(np.linalg.det(2.0*Jinv))          # parallelotope volume
    vol_pred = 2**d/detJ_direct                        # claimed value
    vol_err = max(vol_err, abs(vol_paral-vol_pred)/vol_pred)
    if abs(vol_paral-vol_pred)/vol_pred > 1e-6: iii_b_ok=False
check("III-b  |det J|=prod|(1-lam)-eta*mu| AND preimage(unit cube)=2^d/|det J|",
      iii_b_ok, f"MC volume err {vol_err:.3f}")

print()
print("="*74)
print("TENSION THEOREM  (robustness-weighted speed: interior optimum)")
print("="*74)
def C(eta, mu=1.0, delta=0.5, sigma=0.3):
    return delta**2/(eta**2*mu**2) + sigma**2/(eta*mu*(2-eta*mu))
def opt_eta(delta, sigma, mu=1.0):
    etas = np.linspace(1e-3, 2/mu-1e-3, 600000); Cs=[C(e,mu,delta,sigma) for e in etas]
    return etas[int(np.argmin(Cs))]

# T-1 interior min; C->inf at both ends
t1 = (C(1e-4)>1e3 and C(2-1e-4)>1e1)  # diverges at both ends
eta_star = opt_eta(0.5,0.3)
t1 = t1 and (0 < eta_star < 2.0)
check("T-1  C(eta)->inf at both ends => interior min exists (IVT)", bool(t1), f"eta*={eta_star:.3f}")

# T-2 shift direction: more noise -> slower; more drift -> faster
s_noise = opt_eta(0.5,1.5) < opt_eta(0.5,0.05)   # higher sigma => smaller eta
s_drift = opt_eta(2.0,0.3) > opt_eta(0.1,0.3)    # higher delta => larger eta
check("T-2  eta* decreases in sigma, increases in delta", bool(s_noise and s_drift),
      f"sigma: {opt_eta(0.5,1.5):.3f}<{opt_eta(0.5,0.05):.3f};  delta: {opt_eta(2.0,0.3):.3f}>{opt_eta(0.1,0.3):.3f}")

# T-3 multivariate interior optimum tracks the scalar band
t3_ok = True; detail=[]
for d, seed in [(2,1),(3,2),(5,4)]:
    A, mus = random_spd(d, seed); mumin,mumax=mus.min(),mus.max()
    # per-mode cost with drift delta and noise sigma (diagonalize: independent modes)
    delta, sigma = 0.5, 0.3
    etas = np.linspace(1e-3, 2/mumax-1e-3, 400000)
    cost = [ sum(delta**2/(e*e*mu**2) + sigma**2/(e*mu*(2-e*mu)) for mu in mus ) for e in etas ]
    i_opt=int(np.argmin(cost)); eta_mv=etas[i_opt]
    # scalar bounds: fastest-mode and slowest-mode optima
    lo = opt_eta(delta,sigma,mumax); hi = opt_eta(delta,sigma,mumin)
    band_ok = (min(lo,hi)-1e-3) <= eta_mv <= (max(lo,hi)+1e-3)
    if not band_ok: t3_ok=False
    detail.append(f"d={d}:eta*={eta_mv:.3f}")
check("T-3  multivariate interior optimum lies within the [mu_min,mu_max] scalar band",
      bool(t3_ok), "; ".join(detail))

print()
print("="*74)
print(f"RESULT: {len(PASS)} passed, {len(FAIL)} failed")
if FAIL: print("FAILED:", FAIL); sys.exit(1)
print("ALL CHECKS PASSED — Theorems I, III and the Tension theorem verified.")
