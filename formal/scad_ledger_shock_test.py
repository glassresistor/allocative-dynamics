"""Ledger shock test - clause (c) of the synthetic-persistence prediction, end to end.

Question: after a mid-run noise shock ("metabolic stress"), does a self-model keep holding its
basin, and does persistence track the ledger margin M = 1 - v_inf/eps^2 computed BEFORE the shock?

Model (rigorous AR(1), same machinery as Approach G/F): e_{t+1} = rho*·e_t + s·z_t, ensemble of
6000 initial states ~ N(0,I); shock multiplies sampling noise x4 at t=6 of a 12-step horizon.
Persistence operationalized honestly: fraction of the ensemble still inside eps_floor at T=12,
plus post-shock first-passage quantiles (the wall as a distributional statement).

Clause coverage note (honest scoping): clause (c) - injection margin - is tested here because it
is NEW and rigorous. Clauses (a) unmodelable body and (b) structural decay already have corpus
testbeds with measured evidence: the puppet simulation ("metabolically alive, generatively dead",
docs/32 S5A / docs/10 Part I) for (a), and Studies 5/6/9 + the continual-learning challenge for
(b). Re-simulating those would confirm known results rather than produce new knowledge; they are
cited here, not re-run. A full embodied three-clause NSN testbed remains future work (docs/21).

Deterministic seeds. Run: python3 formal/scad_ledger_shock_test.py
"""
import math, os as _os
import numpy as np

OUT = str(_os.path.join(str(_os.path.dirname(_os.path.abspath(__file__))), "..", "results", "models"))
_os.makedirs(OUT, exist_ok=True)
PASS=[]
def check(n,c): PASS.append((n,bool(c))); print(f"  [{'PASS' if c else 'FAIL'}] {n}")

KAPPA=3.0; EPS=0.1; T_HORIZON=12; SHOCK_AT=6; SHOCK_MULT=4.0; N_ENS=6000
RS = (KAPPA-1)/(KAPPA+1)                      # rho* for xi=0
SCRIT = EPS*math.sqrt(1-RS**2)                # injection-side floor s*_crit

def ensemble_run(s_pre, seed=3):
    rng=np.random.default_rng(seed)
    E=rng.normal(0.0,1.0,N_ENS)               # unit prior scale (same convention as Approach F/G)
    first_hit=np.full(N_ENS,-1); recovered=np.zeros(N_ENS,bool)
    for t in range(T_HORIZON):
        s_t = SHOCK_MULT*s_pre if t>=SHOCK_AT else s_pre
        E = RS*E + s_t*rng.standard_normal(N_ENS)
        below = np.abs(E)<EPS
        newly = below & (first_hit<0); first_hit[newly]=t
        if t==T_HORIZON-1: recovered = below  # persistence := inside eps_floor at horizon end (steady-state criterion)
    return float(np.mean(recovered)), first_hit[first_hit>=SHOCK_AT]

print("="*72); print("Ledger shock test: kappa=3, eps_floor=0.1, horizon 12, shock x4 at t=6"); print("="*72)
rows=[]
for k in [0.2,0.5,0.8,1.1]:
    s_pre = k*SCRIT
    vinf = s_pre**2/(1-RS**2); M = 1 - vinf/EPS**2
    rec, hits = ensemble_run(s_pre)
    med = float(np.median(hits)) if len(hits) else float('nan')
    rows.append((k,M,rec,med,len(hits)))
    print(f"  s={k:.1f}*s*_crit: margin M={M:+.2f} | persistence (inside floor post-shock) = {rec*100:5.1f}% | median recovery t={med if med==med else float('nan'):.1f}")

check("persistence decreases monotonically with pre-shock noise level", all(rows[i][2]>=rows[i+1][2] for i in range(len(rows)-1)))
healthy=[r[2] for r in rows if r[1]>0]; unhealthy=[r[2] for r in rows if r[1]<=0]
check("M>0 runs persist substantially more than M<=0 runs", (min(healthy) > max(unhealthy)) if healthy and unhealthy else True)
print(f"  healthy-margin group: {['%.0f%%'%(h*100) for h in healthy]} | failing-margin group: {['%.0f%%'%(u*100) for u in unhealthy]}")

# figure
from matplotlib import pyplot as plt
fig,ax=plt.subplots(figsize=(7.2,4.6))
ks=[r[0] for r in rows]; recs=[r[2]*100 for r in rows]; Ms=[r[1] for r in rows]
ax.plot(ks,recs,'o-',color='b',lw=2,label="persistence %")
for k,m,r in zip(ks,Ms,recs): ax.text(k+0.03,r+4,f"M={m:+.2f}",fontsize=8,color='gray')
ax.axhline(50,ls='--',color='gray'); ax.set_xlabel("pre-shock noise s / s*_crit")
ax.set_ylabel("persistence: fraction inside eps_floor post-shock [%]")
ax.legend(fontsize=9); ax.grid(alpha=0.3)
fig.suptitle("Ledger shock test: persistence tracks the injection margin (clause c)",fontsize=10)
fig.tight_layout(); fig.savefig(OUT+"/scad_ledger_shock_test.png",dpi=110)
print(f"\nwrote {OUT}/scad_ledger_shock_test.png")
nfail=sum(1 for _,ok in PASS if not ok); print(f"{len(PASS)-nfail}/{len(PASS)} checks passed")
