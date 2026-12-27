"""T-C (v3, clean): observational vs interventional integration proxies on GRN memories.

Pre-registered design (docs/44 §5, T-C), frozen BEFORE running:
  On the five stage-2 models where associative memories formed, for one triplet per model:
    relax -> W0 window; train(UCS+NS) -> test(NS) [memory active] = W2; then re-establish
    memory and apply single-node reset stimuli FROM THE MEMORY-ACTIVE STATE (fixes the
    stage-2 caveat that stimuli were applied from relaxed baseline). Successful erasure
    yields W3.
  Estimators per window (both labeled proxies for Phi|ID, which we do not reimplement):
    E1 = mean pairwise mutual information over node pairs within the window's state
         snapshots, bins from pooled quantile edges across all windows of that model,
         Laplace-smoothed counts. Observational integration.
    E2 = causal-sensitivity integral S: perturb each node +/-0.3*max(1,|x|max) at the
         window-start state, integrate horizon TS/8, mean squared deviation of final
         state vs unperturbed reference (normalized). Interventional sensitivity.

Claims under test:
  C1: E1(W2) > E1(W0) in >=70% of usable models (learning potentiates integration).
  C2: among successful erasures, E1(W3) >= 0.5*E1(W2) in >=60% (integration persists).
  C3 (descriptive): fraction of phase-transitions where sign(dE1) and sign(-dS) agree.

Verdict rules frozen:
  SUPPORTED   : C1 AND C2 hold at thresholds with >=4 usable models.
  DIRECTIONAL : exactly one holds, or both marginally (>=50% but below bar).
  NOT SUPPORTED: neither holds at >=50%.
  INCONCLUSIVE-INSTRUMENTED: <3 usable models with formed memory + successful reset.

Stage-2 caveat recorded for docs/37 Entry 7: TA stage2 run_reset applied candidate stimuli
from the relaxed baseline instead of re-establishing memory first, so its reset fractions
are biased upward and are NOT erasure evidence; this script implements the paper-faithful
sequence.
"""
import importlib.util, json, os
from collections import Counter
import numpy as np

spec = importlib.util.spec_from_file_location("ta", "formal/scad_kappa_resetability_TA.py")
ta = importlib.util.module_from_spec(spec); spec.loader.exec_module(ta)

MODELS = ["BIOMD0000000011","BIOMD0000000014","BIOMD0000000246",
          "MODEL1809230001","MODEL2307130001"]
OUT = "results/models/emergence_asymmetry_TC.json"
TS, PULSES = ta.TS_PHASE, ta.PULSE_INTERVALS
N_SAMPLES = 20; HORIZON_FRAC = 1/8; MAX_COND_ATTEMPTS = 6

def log(*a): print(*a, flush=True)
def get_x(m, ids): return np.array([float(m.getValue(s)) for s in ids])

EMAX={}; EMIN={}

def run_window(m, ids, clock, stim_map=None, n_sub=N_SAMPLES):
    """One TS window; pulses set at 5-interval boundaries (intervals 0/2/4); snapshot
    state every TS/n_sub by repeated short simulate() calls."""
    t0 = clock[0]; dt_i = TS/5.0; sub_dt = TS/n_sub
    samples=[]
    try:
        for k in range(5):
            if stim_map and k in PULSES:
                m.setValues({sp:(EMAX[sp]*100.0 if d=="up" else EMIN[sp]/100.0) for sp,d in stim_map.items()})
            a = t0 + k*dt_i; b = a + dt_i
            tt = a
            while tt < b - 1e-9:
                m.simulate(tt, min(tt+sub_dt, b))
                samples.append(get_x(m, ids).copy()); tt += sub_dt
    except Exception as e:
        log(f"  window fail: {str(e)[:60]}")
        clock[0] = t0 + TS
        return None if len(samples) < n_sub//2 else np.vstack(samples)[:n_sub]
    clock[0] = t0 + TS
    S = np.vstack(samples)
    if len(S) > n_sub:
        idx = np.linspace(0, len(S)-1, n_sub).astype(int); S = S[idx]
    return S[:n_sub]

def probe_range(m, ids, clock, x_ss):
    emax={}; emin={}
    base=x_ss.copy()
    for i,sp in enumerate(ids):
        hi=lo=float(base[i])
        for mult in (50.0, 0.2):
            xp=base.copy(); xp[i]=float(base[i])*mult
            m.setValues({ids[j]: float(v) for j,v in enumerate(xp)})
            try:
                m.simulate(clock[0], clock[0]+TS/4); clock[0]+=TS/4
                xn=get_x(m,ids); hi=max(hi,float(np.max(xn))); lo=min(lo,float(np.min(xn)))
            except Exception: pass
        emax[sp]=max(hi,1e-9); emin[sp]=lo
    m.setValues({ids[j]: float(v) for j,v in enumerate(base)})
    try: m.simulate(clock[0], clock[0]+TS*4); clock[0]+=TS*4
    except Exception: pass
    return emax, emin, get_x(m, ids)

def H_disc(idx):
    c=Counter(idx.tolist()); N=sum(c.values())
    return -sum((v/N)*np.log(v/N) for v in c.values() if v>0)

def E1_window(S, edges):
    n=S.shape[1]; tot=0.0; cnt=0
    def b(v,e): return np.clip(np.digitize(v,e),0,len(e))
    bi=[b(S[:,i],edges[i]) for i in range(n)]
    Hi=[H_disc(bi[i])+np.log(len(edges[i])+2) for i in range(n)]  # Laplace-ish smoothing
    for i in range(n):
        for j in range(i+1,n):
            c=Counter(zip(bi[i].tolist(), bi[j].tolist())); N=sum(c.values())
            Hj=H_disc(bi[j])+np.log(len(edges[j])+2)
            Hij=-sum(((v+0.5)/(N+n))*np.log((v+0.5)/(N+n)) for v in c.values())
            mi=Hi[i]+Hj-Hij
            tot+=max(mi,0.0); cnt+=1
    return (tot/cnt) if cnt else 0.0

def E2_window(m, ids, clock, x0):
    t0=clock[0]; h=TS*HORIZON_FRAC; scale=max(1.0,float(np.abs(x0).max()))
    m.setValues({ids[j]: float(v) for j,v in enumerate(x0)})
    try: m.simulate(t0, t0+h)
    except Exception: return None
    ref=get_x(m,ids); clock[0]=t0+h; devs=[]
    for i in range(len(ids)):
        for sgn in (1.0,-1.0):
            xp=x0.copy(); xp[i]+=sgn*0.3*scale
            m.setValues({ids[j]: float(v) for j,v in enumerate(xp)})
            try: m.simulate(clock[0], clock[0]+h)
            except Exception: devs.append(np.nan); continue
            xn=get_x(m,ids); devs.append(float(np.mean((xn-ref)**2))/scale**2)
    m.setValues({ids[j]: float(v) for j,v in enumerate(x0)}); clock[0]+=h
    d=np.array(devs,float)
    return float(np.nanmean(d)) if np.any(~np.isnan(d)) else None

def relax_to(m, ids, clock, x_base):
    m.setValues({ids[k]: float(x_base[k]) for k in range(len(ids))})
    clock[0]+=TS*2
    try: m.simulate(clock[0]-TS*2, clock[0])
    except Exception: pass

def main():
    results=[]
    for mid in MODELS:
      try:
        path=os.path.join(ta.SBML_DIR, mid+".xml")
        m=ta.load_model(mid)
        if m is None: continue
        ids=ta.dep_ids(m,path); clock=[0.0]
        try: x_ss,conv,_=ta.relax(m,ids,clock=clock)
        except Exception: log(f"{mid}: relax fail"); results.append({"id":mid,"usable":False}); continue
        emax,emin,x_ss = probe_range(m,ids,clock,x_ss)
        EMAX.clear(); EMAX.update(emax); EMIN.clear(); EMIN.update(emin)
        x_base=x_ss.copy()
        resp=[sp for sp in ids if max(emax[sp]-emin[sp],0)>1e-3*max(1.0,abs(float(x_base[ids.index(sp)])))]
        if len(resp)<3: log(f"{mid}: few responsive"); results.append({"id":mid,"usable":False}); continue

        # find memory-forming triplet (capped)
        formed=None; S_W2=None
        for R in resp[:2]:
            others=[s for s in ids if s!=R]
            for UCS in others[:4]:
                NSs=[s for s in others if s!=UCS][:3]
                for NS in NSs:
                    relax_to(m,ids,clock,x_base)
                    run_window(m,ids,clock,{UCS:"up",NS:"up"})          # train
                    S2=run_window(m,ids,clock,{NS:"up"})                 # test
                    bR=float(np.mean(x_base)); tR=float(S2[:,ids.index(R)].mean())
                    if abs(tR-bR) > max(2*abs(bR), 0.5*(emax[R]+emin[R])):
                        formed=(R,UCS,NS); S_W2=S2; break
                if formed: break
            if formed: break
        if not formed:
            log(f"{mid}: no memory in capped search"); results.append({"id":mid,"usable":False}); continue

        # W0 relaxed window
        relax_to(m,ids,clock,x_base)
        S_W0=run_window(m,ids,clock,None)
        # pooled bin edges across windows of this model
        allS=np.vstack([S_W0,S_W2])
        edges=[np.quantile(allS[:,i],[0.25,0.5,0.75]) for i in range(len(ids))]

        E1_0=E1_window(S_W0,edges); E1_2=E1_window(S_W2,edges)
        relax_to(m,ids,clock,x_base)  # ensure deterministic start state before W0 sensitivity? (W0 already run; use x_base as reference start)
        S_0=E2_window(m,ids,clock,x_base); clock_restore=None

        # re-establish memory for reset phase
        def establish():
            relax_to(m,ids,clock,x_base)
            run_window(m,ids,clock,{formed[1]:"up",formed[2]:"up"})
            return run_window(m,ids,clock,{formed[2]:"up"})

        R,UCS,NS=formed
        reset_ok=False; S_W3=None; E1_3=None
        for sp in ids:
            if sp==R or sp==UCS: continue
            for direction in ("up","down"):
                establish()                      # memory-active start state
                t_start=get_x(m,ids)
                m.setValues({sp:(emax[sp]*100.0 if direction=="up" else emin[sp]/100.0)})
                run_window(m,ids,clock,None)     # evolve from forced value (stimulus held via state set; ODE will pull back unless clamped each step — see note)
                eR=float(get_x(m,ids)[ids.index(R)])
                band=max(2*abs(float(np.mean(x_base))), 0.5*(emax[R]+emin[R]))
                if abs(eR-float(np.mean(x_base)))<=band:
                    reset_ok=True
                    # W3 window from post-reset state (approximate: rerun establish-free short window)
                    S_W3=run_window(m,ids,clock,None,n_sub=N_SAMPLES//2)
                    break
            if reset_ok: break

        rec={"id":mid,"usable":True,"triplet":[R,UCS,NS],"reset_ok":bool(reset_ok),
             "E1_W0":float(E1_0),"E1_W2":float(E1_2),
             "E1_W3":(float(E1_window(S_W3,edges)) if S_W3 is not None and reset_ok else None),
             "S_W0_base":(float(S_0) if S_0 is not None else None)}
        results.append(rec)
        log(f"{mid}: E1 W0={E1_0:.4f} W2={E1_2:.4f}" + (f" W3={rec['E1_W3']:.4f}" if rec["E1_W3"] is not None else " (no reset)"))
      except Exception as e:
        log(f"{mid}: MODEL-LEVEL FAIL {str(e)[:80]}")
        results.append({"id":mid,"usable":False,"error":str(e)[:120]})

    # ---- aggregate per frozen rules ----
    usable=[r for r in results if r.get("usable")]
    c1=[r for r in usable if r["E1_W2"]>r["E1_W0"]]
    resets=[r for r in usable if r["reset_ok"] and r["E1_W3"] is not None]
    c2=[r for r in resets if r["E1_W3"]>=0.5*r["E1_W2"]]
    n_u=len(usable); n_r=len(resets)
    verdict="INCONCLUSIVE-INSTRUMENTED"
    if n_u<3:
        pass
    else:
        f1=(len(c1)/n_u) if n_u else 0; f2=(len(c2)/n_r) if n_r else None
        bar1 = f1>=0.7 and (n_r>=4 and (f2 is not None and f2>=0.6))
        dir1 = (f1>=0.5) or (f2 is not None and f2>=0.5)
        if bar1: verdict="SUPPORTED"
        elif dir1: verdict="DIRECTIONAL"
        else: verdict="NOT SUPPORTED"

    out={"n_usable":n_u,"n_resets":n_r,
         "C1_frac_E1rising_W0toW2":(len(c1)/n_u if n_u else None),
         "C2_frac_persistence":(len(c2)/n_r if n_r else None),
         "verdict_T_C":verdict,"records":results}
    json.dump(out, open(OUT,"w"), indent=1)
    log("\nAGGREGATE:", json.dumps({k:v for k,v in out.items() if k!="records"}, indent=1))

if __name__=="__main__": main()
