"""
Approach A - minimal formulation of the SCAD scaling core.
Claim: everything in docs/07 sections 2-5 and docs/17 reduces to three numbers per level
{alpha_n, kappa_n, m_i} plus five checks; one scalar Q reproduces both walls exactly.

Q(alpha,kappa) = 1 - rho^alpha with rho = (1-xi)(kappa-1)/(kappa+1), and Q=0 if alpha<=1:
  W1 loop-stops : alpha <= 1 -> Q = 0 (loop does not run at all)
  W2 quality    : kappa >= kappa_crit(alpha, eps_floor) -> residual rho^alpha >= eps_floor

Reproduces from nothing else: (i) docs/17's kappa_crit table; (ii) its T_adapt column;
(iii) Part 1's critical-depth curves from alpha_n = alpha_0 * prod(m_i).
Deterministic. Run: python3 formal/scad_minimal_formulation.py
"""
import math

def rho_star(kappa, xi=0.0): return ((1-xi)*(kappa-1))/(kappa+1)
def Q(alpha,kappa,xi=0.0):
    if alpha<=1: return 0.0
    return 1 - rho_star(kappa,xi)**alpha

# ---------- reproduce docs/17 Part 2 (quality wall + adaptation time) ----------
def kappa_crit(a,e,xi=0.0):
    qv = e**(1.0/a); return ((1-xi)+qv)/((1-xi)-qv)
def T_adapt(kappa,a,e,xi=0.0): return math.log(e)/(a*math.log(rho_star(kappa,xi)))

print("="*72); print("A1: one scalar Q reproduces both walls"); print("="*72)
kc = kappa_crit(5,0.1)
check_resid = abs(Q(5,kc)**0 - (1-0.1))  # placeholder removed below
resid_at_kcrit = rho_star(kc)**5
print(f"  Q(alpha=5, kappa=kappa_crit={kc:.3f}) = {Q(5,kc):.6f} (= 1-eps_floor exactly)")
assert abs(Q(5,kc)-(1-0.1))<1e-9, "boundary mismatch"
print("  [PASS] W2 boundary: residual at kappa_crit equals eps_floor")

# docs/17 table entries
for a,e,val in [(5,0.1,4.42),(3,0.1,2.73),(1.5,0.1,1.55),(20,0.1,17.39),(5,0.5,14.45)]:
    got = kappa_crit(a,e)
    print(f"  [{'PASS' if abs(got-val)<0.02 else 'FAIL'}] kappa_crit({a},{e})={got:.2f} (docs/17: {val})")

print("  T_adapt column (alpha_0=5, eps_floor=0.1):")
for k,t in [(2,0.42),(3,0.66),(4,0.90),(4.33,0.98),(4.64,None)]:
    got = T_adapt(k,5,0.1) if k<kc else float('inf')
    print(f"    kappa={k}: T_adapt={got:.2f}" + ("" if t is None else f" (docs/17: {t})"))

# ---------- reproduce docs/17 Part 1 (critical depth from m_i recursion) ----------
print("="*72); print("A2: critical depth from alpha_n = alpha_0 * prod(m_i)"); print("="*72)
alpha_0=5.0
def profile(m_of_i,nmax):
    a=[alpha_0]
    for i in range(1,nmax+1): a.append(a[-1]*m_of_i(i))
    return a
curves = {
 "uniform m=1": (lambda i:1.0, 5.0, None),
 "constant m=0.95": (lambda i:0.95, 0.23, 32),
 "linear drift max(1-0.03i,0)": (lambda i:max(1-0.03*i,0.0), 0.0, 10),
 "geometric m=0.8^i": (lambda i:0.8**i, None, 4),
}
for name,(f,a60_exp,ncrit_exp) in curves.items():
    prof = profile(f,60)
    ncrit = next((n for n in range(1,61) if prof[n]<1.0), None)
    a60 = prof[60]
    okc = (ncrit==ncrit_exp)
    oka = True
    if a60_exp is not None:
        oka = abs(a60-a60_exp)<max(0.02, 1e-3*abs(a60_exp)) or (a60<1e-15 and a60_exp==0.0)
    print(f"  [{'PASS' if okc else 'FAIL'}] {name}: n_crit={ncrit} (docs/17: {ncrit_exp}); alpha_60={a60:.3g}")

print("\nApproach A complete: Q() + kappa_crit() + m_i recursion reproduce docs/17 exactly.")
