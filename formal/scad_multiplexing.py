"""
Approach E - one allocator or many? Quantifying within-level multiplexing in SCAD.
The scaling algebra (docs 07/17) assumes ONE composite loop per level: a single
tau_loop, alpha, kappa. But real units run many allocation processes at once
(a neuron's dendrites compute independently; a cell juggles growth, repair, division).
If 'one' is wrong and it's really 'many', what breaks?

Hypothesis tested here: multiplexing is priced by INTERFERENCE-DRIVEN CONDITIONING (W2),
not by budget (W1). M parallel loops on a shared N-site lattice; loop i tags path P_i with
unit indicator d_i. Composite evaluation E(w) = -sum_i |w.d_i - t_i|^2, conflicting goals on
overlapping paths (worst case). The Hessian condition number of this composite problem is
exactly docs/17's kappa applied to the multiplexed evaluation: for G = D^T D, cond(G) =
sigma_max^2/sigma_min^2 = mu_max/mu_min of -grad^2 E. Disjoint paths (c=0): kappa=1 for any M
(multiplexing free, N6). Full overlap with conflicting goals: kappa -> inf at M>=2 (level
degenerates to one allocator). Then compare against kappa_crit and read off the largest admissible co-hostable loops. Operative rule: one loop is always allowed (kappa=1); for M>=2, k_mult(M,c)<kappa_crit iff c < (kappa_crit-1)/(M+kappa_crit-1) = c_c(M). M_max implements the strict inequality as max(1, ceil(val)-1) with val=(kappa_crit-1)*(1-c)/c — the largest admissible M>=1; this differs from plain floor only when val is an exact integer, where equality must be excluded (F5 fix, Dec 31).

Deterministic. Run: python3 formal/scad_multiplexing.py
"""
import math, os as _os
import numpy as np

OUT_DIR = str(_os.path.join(str(_os.path.dirname(_os.path.abspath(__file__))), "..", "results", "models"))
_os.makedirs(OUT_DIR, exist_ok=True)

PASS=[]
def check(name, cond): PASS.append((name,bool(cond))); print(f"  [{'PASS' if cond else 'FAIL'}] {name}")

# docs/17 closed form (re-derived independently)
def kappa_crit(alpha_0, eps_floor, xi=0.0):
    qv = eps_floor ** (1.0/alpha_0)
    return ((1-xi)+qv)/((1-xi)-qv)

print("="*72); print("GROUND: reproduce docs/17's kappa_crit table"); print("="*72)
check("kappa_crit(5, 0.1)=4.42",   abs(kappa_crit(5,0.1)-4.42)<0.02)
check("kappa_crit(3, 0.1)=2.73",   abs(kappa_crit(3,0.1)-2.73)<0.02)
check("kappa_crit(1.5,0.1)=1.55",  abs(kappa_crit(1.5,0.1)-1.55)<0.02)
check("kappa_crit(20,0.1)=17.39",  abs(kappa_crit(20,0.1)-17.39)<0.05)

# multiplexed condition number
def k_mult(M,c):
    if M<=1: return 1.0
    lam_min = 1.0-c
    if lam_min <= 1e-9: return float('inf')
    return ((1.0-c)+c*M)/lam_min

def c_c(M,kappa_crit):
    """Critical pairwise overlap below which M>=2 loops stay under kappa_crit."""
    if M < 2 or kappa_crit <= 1:
        raise ValueError("c_c requires M>=2 and kappa_crit>1")
    return (kappa_crit-1)/(M+kappa_crit-1)

# sanity check against explicit site-level construction
def gram_cond(N,L,M,c):
    k = int(round(c*L))
    D = np.zeros((N,M))
    for i in range(M):
        lo = k + i*(L-k)
        sites = list(range(k)) + list(range(lo, lo+(L-k)))
        assert len(sites)==L and max(sites)<N, "need N >= k+M*(L-k)"
        D[np.array(sites),i] = 1.0/math.sqrt(L)
    G = D.T @ D
    w = np.linalg.eigvalsh(G)
    return (w.max()/w.min()) if w.min()>1e-9 else float('inf')

print("="*72); print("SANITY: explicit Gram construction vs closed form"); print("="*72)
for c in [0.0, 0.3, 0.5]:
    for M in [2,3,4]:
        gc = gram_cond(100,20,M,c); km = k_mult(M,c)
        ok = (gc==float('inf') and km==float('inf')) or abs(gc-km)<0.06
        check(f"gram_cond(N=100,L=20,M={M},c={c}) ~ k_mult({M},{c})", ok)

# max co-hostable loops — strict W2 rule (F5 fix): largest M>=1 with k_mult(M,c)<kappa_crit.
# One loop is always allowed (kappa=1 < kappa_crit); for M>=2 admissibility is M < val with
# val=(kappa_crit-1)*(1-c)/c, so the answer is max(1, ceil(val)-1). Plain floor(int) differs
# only when val is an exact integer, where the strict inequality must exclude equality.
def m_max_strict(kc, c):
    if c<1e-9: return float('inf')
    val=(kc-1)*(1-c)/c
    return max(1, math.ceil(val) - 1)

def M_max(alpha_0, eps_floor, c):
    return m_max_strict(kappa_crit(alpha_0,eps_floor), c)

def _ref_scan(kc, c):
    """Reference semantics for the boundary checks: largest M>=1 with k_mult(M,c)<kc."""
    if c < 1e-9: return float('inf')
    best = 1; M = 2
    while M <= 4096 and ((1.0-c)+c*M)/(1.0-c) < kc:
        best = M; M += 1
    return best

def M_max_brute(alpha_0,c):
    kc=kappa_crit(alpha_0,0.1); M=1
    while M<256 and k_mult(M+1,c)<kc: M+=1
    return M if c>1e-9 else float('inf')

print("="*72); print("MAIN: max co-hostable loops at fixed budget (eps_floor=0.1)"); print("="*72)
for alpha_0 in [1.5,3.0,5.0,20.0]:
    row=[f"alpha_0={alpha_0}  kappa_crit={kappa_crit(alpha_0,0.1):.2f}"]
    for c in [0.0,0.3,0.5,0.8]:
        m=M_max(alpha_0,0.1,c)
        row.append(f"c={c}: {m}")
    print("  " + " | ".join(row))

check("closed form matches brute force", all(
    M_max(a,0.1,c)==M_max_brute(a,c) for a in [3.0,5.0] for c in [0.2,0.4,0.6]))

# F5 exact-integer boundary: strict rule must exclude equality where plain floor admits it.
# Rational kappa_crit + binary-exact c keep val exact in floating point (no rounding luck).
check("F5: strict rule excludes equality at exact-integer val",
      m_max_strict(4.0, 0.5) == 2 and k_mult(3, 0.5) >= 4.0
      and m_max_strict(4.0, 0.75) == 1 and k_mult(2, 0.75) >= 4.0)
check("strict rule == reference scan on rational-K grid (incl. integer vals)",
      all(m_max_strict(K,c)==_ref_scan(K,c) for K in [2.5,3.0,4.0] for c in [0.25,0.5,0.75]))

check("c_c inversion brackets k_mult", all(
    (k_mult(M,c_c(M,K)-1e-9)<K) and not (k_mult(M,c_c(M,K)+1e-9)<K)
    for M in [2,3,7] for K in [kappa_crit(3.0,0.1), kappa_crit(5.0,0.1)]))

nfail=sum(1 for _,ok in PASS if not ok)
print(f"\n{len(PASS)-nfail}/{len(PASS)} checks passed")

# ---------- figure ----------
from matplotlib import pyplot as plt
fig,(ax1,ax2)=plt.subplots(1,2,figsize=(11.5,4.6))
Ms=np.arange(1,33)
for c,col in [(0,'k'),(0.2,'g'),(0.4,'b'),(0.6,'m'),(0.8,'r')]:
    ax1.plot(Ms,[k_mult(m,c) for m in Ms],color=col,lw=1.5,label=f"overlap c={c}")
ax1.axhline(kappa_crit(5,0.1),ls='--',color='gray')
ax1.text(2,kappa_crit(5,0.1)*1.15,r"$\kappa_{crit}(\alpha_0=5,\varepsilon=0.1)\approx4.4$",fontsize=8,color='gray')
ax1.set_yscale('log'); ax1.set_xlabel("co-hosted loops $M$")
ax1.set_ylabel(r"condition number $\kappa(M,c)$"); ax1.legend(fontsize=8,loc='upper left')
cs=np.linspace(0.05,0.95,38)
for a,col in [(1.5,'r'),(3.0,'m'),(5.0,'b'),(20.0,'g')]:
    ax2.plot(cs,[M_max(a,0.1,c) for c in cs],color=col,lw=1.5,label=fr"$\alpha_0$={a}")
ax2.set_xlabel("pairwise path overlap $c$"); ax2.set_ylabel(r"max co-hostable loops $M_{max}$")
ax2.legend(fontsize=8); ax2.grid(alpha=0.3)
fig.suptitle("SCAD multiplexing: interference-driven conditioning prices 'many' (Approach E)",fontsize=10)
fig.tight_layout()
fig.savefig(OUT_DIR+"/scad_multiplexing.png",dpi=110)
print(f"\nwrote {OUT_DIR}/scad_multiplexing.png")

nfail=sum(1 for _,ok in PASS if not ok)
print(f"\n{len(PASS)-nfail}/{len(PASS)} checks passed")
