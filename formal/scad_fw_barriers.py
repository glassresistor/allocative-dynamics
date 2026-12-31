"""Program B prototype - Freidlin-Wentzell escape barriers with the CORRECTED schedule scheme.

Study 22 was recorded INVALID-INSTRUMENTATION because uniform-grid action minimization is provably
defective for contracting maps: optimal weak-noise schedules are smooth (Cauchy-Schwarz-weighted)
and unrepresentable by staircases. Study 22b's corrected spec says: optimize over continuous-time
schedules, not coarse grids. This script implements that correction as a directional prototype AND
quantifies the grid-distortion flaw itself:

  Process: dx = -lam*x dt + s*dW (OU error dynamics; lam=-ln(rho*) links to the ledger's rho*).
  Escape action from inside the floor (x=0) to outside (x=xT), fixed horizon T:
      A[x] = int_0^T 0.5*(xdot+lam*x)^2/s^2 dt, x(0)=0, x(T)=xT.
  Stage 1 (defect family): piecewise-constant derivative on M=8 intervals, optimized on its own grid.
  Stage 2 (corrected): smooth paths warm-started from the coarse schedule, L-BFGS with curvature penalty.
  Fair comparison: BOTH final paths re-evaluated with ONE fine-grid quadrature -> A_smooth <= A_stair_fine
  must hold (staircase family is a constrained subset). The difference between Stage-1's own-grid value
  and its fine-grid re-evaluation IS Study 22's grid distortion, measured.

Status: PROTOTYPE / DIRECTIONAL ONLY - unit-agnostic illustration; no verdict weight (Program B
discipline). Quasi-potential conventions must be pinned to corpus units before any wall claim attaches.

Deterministic. Run: python3 formal/scad_fw_barriers.py
"""
import math, os as _os
import numpy as np
from scipy.optimize import minimize

OUT = str(_os.path.join(str(_os.path.dirname(_os.path.abspath(__file__))), "..", "results", "models"))
_os.makedirs(OUT, exist_ok=True)

RHO=0.5; LAM=-math.log(RHO); S_NOISE=0.15; XT=1.0; T_HORIZON=8.0

def action_smooth(u):
    Jn=len(u)+2; h=T_HORIZON/(Jn-1)
    x=np.concatenate([[0.0],u,[XT]])
    dxdt=np.gradient(x,h)
    resid=dxdt+LAM*x
    A=float(np.sum(0.5*(resid**2)/S_NOISE**2)*h)
    pen=1e-3*float(np.sum(np.diff(x,2)**2))          # mild curvature preference (soft constraint)
    return A+pen

def pure_action(u):
    Jn=len(u)+2; h=T_HORIZON/(Jn-1)
    x=np.concatenate([[0.0],u,[XT]])
    dxdt=np.gradient(x,h)
    return float(np.sum(0.5*((dxdt+LAM*x)**2)/S_NOISE**2)*h)

def action_stair(v):
    M=len(v); h=T_HORIZON/M
    total=float(np.sum(v))*h
    scale=XT/total if abs(total)>1e-12 else 1.0
    vv=v*scale
    x_left=np.concatenate([[0.0],np.cumsum(vv)*h])[:-1]
    resid=vv+LAM*x_left
    return float(np.sum(0.5*resid**2/S_NOISE**2)*h)

# ---- Stage 1: Study-22 defect family (coarse staircase), optimized on its own grid ----
M=8; hst=T_HORIZON/M; v0=np.ones(M)*(XT/hst)
res_k=minimize(action_stair,v0,method='Nelder-Mead',options={'maxiter':400,'xatol':1e-9,'fatol':1e-12})
A_K_coarse=float(res_k.fun)

# ---- Stage 2: corrected scheme - smooth schedules warm-started from the coarse path ----
Jn=49; xs=np.linspace(0,T_HORIZON,Jn); tk=np.linspace(0,T_HORIZON,M+1)
_tot=float(np.sum(res_k.x))*hst; _sc=XT/_tot if abs(_tot)>1e-12 else 1.0
vk=res_k.x*_sc; path_coarse=np.concatenate([[0.0],np.cumsum(vk)*hst])   # M+1 points on tk
u_init=np.interp(xs[1:-1],tk,path_coarse)                                # warm start
res_s=minimize(action_smooth,u_init,method='L-BFGS-B',options={'maxiter':500,'ftol':1e-13})

# ---- Fair comparison: both final paths on ONE fine-grid quadrature ----
def to_interior(path):   # path on its own uniform grid -> interior node values on xs
    return np.interp(xs[1:-1],np.linspace(0,T_HORIZON,len(path)),path)
A_S=float(pure_action(res_s.x))
A_K_fine=float(pure_action(to_interior(path_coarse)))

print("="*72); print("Program B prototype: corrected smooth schedules vs Study-22 staircase grid"); print("="*72)
print(f"  lam=-ln(rho*)={LAM:.4f}, s_noise={S_NOISE}, T={T_HORIZON}, xT={XT}")
print(f"  Stage-1 staircase action on its OWN coarse grid (M=8):        {A_K_coarse:.4f}")
print(f"  Same staircase path re-evaluated on the FINE grid:            {A_K_fine:.4f}")
print(f"  -> Study-22-style grid distortion alone moves the barrier by {100*abs(A_K_fine-A_K_coarse)/max(A_K_fine,1e-9):.1f}%")
print(f"  Stage-2 smooth optimum (fine grid, warm-started):             {A_S:.4f}")
ok = A_S <= A_K_fine + 1e-6
print(f"  [{'PASS' if ok else 'FAIL'}] corrected scheme attains the constrained-family bound (A_smooth <= A_stair_fine)")

from matplotlib import pyplot as plt
fig,ax=plt.subplots(figsize=(7.2,4.6))
path_s=np.concatenate([[0.0],res_s.x,[XT]])
ax.plot(xs,path_s,lw=2,color='b',label="corrected smooth schedule")
ax.plot(tk,path_coarse,lw=2,ls='--',color='r',label=f"staircase schedule (M={M}, defect family)")
ax.set_xlabel("t"); ax.set_ylabel("x(t)"); ax.legend(fontsize=9); ax.grid(alpha=0.3)
fig.suptitle("Program B prototype: escape schedules for contracting OU dynamics",fontsize=10)
fig.tight_layout(); fig.savefig(OUT+"/scad_fw_barriers.png",dpi=110)
print(f"\nwrote {OUT}/scad_fw_barriers.png")
