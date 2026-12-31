"""
Approach B - viable size band of the composite operator, and where it degenerates.
tau_int(L)=2L/v; tau_loop=2L/v+t_s; alpha(L)=tau_env/(2L/v+t_s).
  L*   = v*t_s/2            (below this integration contributes <half loop time -> pure sampler)
  L_max(alpha=1) = v*(tau_env-t_s)/2
  Pure-diffusion viable size: L_diff=sqrt(2*D*tau_env); avoidance multiplier M_avoid=L_max/L_diff.
Stated assumptions (to be pinned by measurement): v=4e-3 m/s, D=1e-10 m^2/s.
Deterministic. Run: python3 formal/scad_scale_band.py
"""
import math, os as _os
import numpy as np

OUT_DIR = str(_os.path.join(str(_os.path.dirname(_os.path.abspath(__file__))), "..", "results", "models"))
_os.makedirs(OUT_DIR, exist_ok=True)

v = 4e-3      # m/s lattice signal speed (assumption)
D = 1e-10     # m^2/s large-molecule diffusion in cytoplasm (assumption)

def tau_int(L): return 2*L/v
def alpha_L(L,ts,te): return te/(2*L/v+ts)
def L_star(ts): return v*ts/2
def L_max(ts,te): return max(v*(te-ts)/2.0, 0.0) if ts<te else 0.0
def L_diff(te): return math.sqrt(2*D*te)

print("="*74); print("B1: band boundaries for two worked scenarios (assumptions stated above)"); print("="*74)
scenarios = [("cell-decision loop",60.0,3600.0), ("neuron-scale loop",1e-3,50e-3)]
for name,ts,te in scenarios:
    ls=L_star(ts); lm=L_max(ts,te); ld=L_diff(te)
    print(f"  {name}: t_s={ts:g}s tau_env={te:g}s")
    print(f"    L* (integration negligible below) = {ls:.2e} m | L_max(alpha=1) = {lm:.3f} m")
    print(f"    pure-diffusion viable size L_diff = {ld:.2e} m -> avoidance multiplier M_avoid = {lm/ld:,.0f}")
    for L in [1e-6,1e-5,1e-4]:
        print(f"      L={L:.0e} m: tau_int={tau_int(L):.3g}s  alpha={alpha_L(L,ts,te):.2f}")

print("="*74); print("B2: lattice-vs-diffusion crossover and the ~10^4 statement"); print("="*74)
Lc = 4*D*v
print(f"  tau_int=tau_diff at L_c=4Dv={Lc:.1e} m (nanometers!) -> lattice beats diffusion everywhere biological")
for L in [1e-5,1e-2]:
    print(f"  R(L)=v*L/(4D) = {v*L/(4*D):,.0f} at L={L:.0e} m")

# ---------- figure (ASCII labels only; no LaTeX escapes) ----------
from matplotlib import pyplot as plt
fig,(ax1,ax2)=plt.subplots(1,2,figsize=(11.5,4.6))
Ls=np.logspace(-7,1,300)
ax1.loglog(Ls,tau_int(Ls),lw=2,label="tau_int = 2L/v (lattice)")
ax1.loglog(Ls,Ls**2/(2*D),lw=2,ls='--',label="tau_diff = L^2/2D (passive diffusion)")
ax1.axhline(60,color='k',alpha=0.4,label="t_s = 60 s (cell-decision sampling dwell)")
ax1.set_xlabel("body size L [m]"); ax1.set_ylabel("time [s]")
ax1.legend(fontsize=8); ax1.grid(alpha=0.3)
ts,te=60.0,3600.0
ax2.loglog(Ls,alpha_L(Ls,ts,te),lw=2,color='b',label="alpha(L)")
ax2.axhline(1.0,ls='--',color='r')
for x in [L_star(ts), L_max(ts,te)]: ax2.axvline(x,color='k',alpha=0.5,lw=1)
ax2.fill_betweenx([0.3,60], L_star(ts), L_max(ts,te), color='green', alpha=0.15)
ax2.text(L_star(ts)*1.4, 8, "viable band\n[L*, L_max]", fontsize=9)
ax2.set_xlabel("body size L [m]"); ax2.set_ylabel("alpha = tau_env / tau_loop")
ax2.legend(fontsize=8); ax2.grid(alpha=0.3, which='both')
fig.suptitle("Approach B: viable size band of the composite loop (assumptions: v=4e-3 m/s, D=1e-10)",fontsize=9)
fig.tight_layout()
fig.savefig(OUT_DIR+"/scad_scale_band.png",dpi=110)
print(f"\nwrote {OUT_DIR}/scad_scale_band.png")
