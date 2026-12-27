"""T-A v2 (sweep): broader BioModels GRN pool + robust filtering for the kappa/resetability test.

Improvements over T-A v1 (formal/scad_kappa_resetability_TA.py), all aimed at crossing
the frozen n>=8 usable-model bar:
  1. ~30 search queries x size=50 -> large unique candidate pool (vs 60 before).
  2. Settable-species probe via trial setValue() instead of SBML rule parsing — catches
     assignment rules AND event assignments that libsbml top-level parsing missed.
  3. Quasi-steady fallback: Pigozzi et al.'s actual protocol uses fixed-length phases and
     a relaxation-window baseline, not a convergence check. If strict convergence fails
     but the last window is bounded (oscillators!), use its time-average as baseline and
     mark quasi=True.
  4. Gentler-stimulation retry: if no memory forms at paper strength (emax*100 / emin/100),
     retry once with scaled emax'=emax/20, emin'=emin*20 before giving up.
  5. Incremental JSON dumps after every model; polite rate limiting on downloads.

Verdict rules: UNCHANGED from T-A v1 (frozen in that script's docstring):
  SUPPORTED   |rho_partial(kappa)|>=0.45 & p<0.10; DIRECTIONAL |rho| in [0.30,0.45) or p<0.20;
  NOT SUPPORTED otherwise; INCONCLUSIVE-SAMPLE if n_models_with_memories+finite_kappa < 8.

Usage: python formal/scad_grn_sweep_TA2.py download   # phase A+B (background-safe)
       python formal/scad_grn_sweep_TA2.py run        # filter + stage1 + stage2 + analyze
"""
import importlib.util, json, os, random, sys, time, zipfile, io
import numpy as np

spec = importlib.util.spec_from_file_location("ta", "formal/scad_kappa_resetability_TA.py")
ta = importlib.util.module_from_spec(spec); spec.loader.exec_module(ta)   # __main__ guarded: safe

SBML_DIR = ta.SBML_DIR                      # reuse existing pool dir (60 files already there)
CAND_JSON = "scad_data_search/analysis3/candidates_v2.json"
STAGE1_JSON = "results/models/kappa_resetability_stage1_v2.json"
OUT_JSON = "results/models/kappa_resetability_v2.json"
FILTER_LOG = "results/models/sweep_filter_log.json"
SEED = 20261227
rng = random.Random(SEED); np.random.seed(SEED)

QUERIES = ["gene regulatory network","transcriptional regulation","signaling pathway",
 "MAPK cascade","circadian clock","cell cycle oscillator","repressilator","p53 network",
 "NF-kB oscillation","morphogen gradient","synthetic gene circuit","toggle switch",
 "bistable switch","negative feedback loop","gene expression dynamics","protein kinase",
 "phosphorylation cascade","developmental patterning","quorum sensing","calcium oscillation",
 "cAMP signaling","Wnt pathway","Hedgehog signaling","Notch signaling","JAK STAT",
 "transcription factor network","epigenetic switch","cell fate decision","oscillatory dynamics",
 "biochemical oscillator","signal transduction model"]

def log(*a): print(*a, flush=True)

# ---------------- phase A: candidate collection ----------------
def collect_candidates():
    import requests
    seen = {}
    for q in QUERIES:
        try:
            r = requests.get("https://www.biomodels.org/search",
                             params={"query":q,"format":"json","size":50}, timeout=45)
            d = r.json()
            for m in d.get("models",[]):
                seen.setdefault(m["id"], m.get("name","")[:60])
        except Exception as e:
            log(f"query fail {q}: {str(e)[:60]}")
    json.dump(seen, open(CAND_JSON,"w"))
    log(f"candidates collected: {len(seen)} unique IDs -> {CAND_JSON}")

# ---------------- phase B: download SBML zips ----------------
def download_sbml():
    import requests
    cands = json.load(open(CAND_JSON))
    existing = {f[:-4] for f in os.listdir(SBML_DIR) if f.endswith(".xml")}
    todo = [mid for mid in cands if mid not in existing]
    log(f"downloading {len(todo)} new SBML files ({len(existing)} already present)")
    ok=skip=fail=0
    for i, mid in enumerate(todo):
        try:
            r = requests.get(f"https://www.biomodels.org/model/download/{mid}", timeout=90)
            if r.status_code!=200 or not r.content[:2]==b"PK":
                skip+=1; continue
            z = zipfile.ZipFile(io.BytesIO(r.content))
            xmls=[n for n in z.namelist() if n.lower().endswith(".xml")]
            if not xmls: skip+=1; continue
            best=max(xmls,key=lambda n:z.getinfo(n).file_size)
            open(os.path.join(SBML_DIR,mid+".xml"),"wb").write(z.read(best))
            ok+=1
        except Exception:
            fail+=1
        if (i+1)%50==0: log(f"  {i+1}/{len(todo)} downloaded ok={ok} skip={skip} fail={fail}")
        time.sleep(0.1)
    log(f"download done: ok={ok} skip={skip} fail={fail}; pool now {len(os.listdir(SBML_DIR))} files")

# ---------------- phase C: filter (settable-species probe) ----------------
def settable_species(m):
    """Trial-setValue probe: keep dependent floating species RoadRunner actually accepts."""
    ids = list(m.getDependentFloatingSpeciesIds())
    good=[]
    for sp in ids:
        try:
            cur=float(m.getValue(sp)); m.setValue(sp,cur); good.append(sp)
        except Exception:
            pass
    return good

def filter_pool():
    import roadrunner as rr
    all_xml = sorted(f[:-4] for f in os.listdir(SBML_DIR) if f.endswith(".xml"))
    kept=[]; logdict={}
    for mid in all_xml:
        path=os.path.join(SBML_DIR,mid+".xml")
        try:
            m=rr.RoadRunner(); m.load(path)
            good=settable_species(m); n=len(good)
            logdict[mid]={"n_settable":n,"kept":n>=4}
            if n>=4: kept.append((mid,good))
        except Exception as e:
            logdict[mid]={"error":str(e)[:80],"kept":False}
    json.dump(logdict, open(FILTER_LOG,"w"), indent=1)
    log(f"filter: {len(kept)} / {len(all_xml)} models have >=4 settable ODE species")
    return kept

# ---------------- phase D: stage1 (relax + kappa) with quasi-steady fallback ----------------
def relax_robust(m, ids, clock=None, t_max=2e5):
    """Returns (x_baseline, converged, quasi). On non-convergence but bounded last-window
    std (< 0.5 * scale), accept the window time-average as baseline (paper's fixed-phase
    protocol semantics) and mark quasi=True."""
    if clock is None: clock=[0.0]
    scale=max(1.0,float(np.abs(ta.get_x(m,ids)).max()))
    wins=[]; 
    while clock[0]<t_max:
        seg=min(clock[0]+ta.TS_PHASE*4,t_max)
        try:
            m.simulate(clock[0],seg,points=25)
        except Exception as e:
            log(f"  segment fail @ {clock[0]:.0f}: {str(e)[:50]}")
            break
        clock[0]=seg; wins.append(ta.get_x(m,ids).copy())
        if len(wins)>=3 and np.std(np.array(wins[-3:]),axis=0).max()<1e-4*scale:
            return ta.get_x(m,ids), True, False
    if len(wins)>=2:
        w=np.vstack(wins[-3:])
        std_max=float(np.std(w,axis=0).max())
        if np.all(np.isfinite(w)) and std_max<0.5*scale:
            return w.mean(axis=0), False, True
    return ta.get_x(m,ids), False, False

def probe_range(m, ids, clock, x_ss):
    emax={}; emin={}
    base=x_ss.copy()
    for i,sp in enumerate(ids):
        hi=lo=float(base[i])
        for mult in (50.0,0.2):
            xp=base.copy(); xp[i]=float(base[i])*mult
            m.setValues({ids[j]:float(v) for j,v in enumerate(xp)})
            try:
                m.simulate(clock[0],clock[0]+ta.TS_PHASE/4); clock[0]+=ta.TS_PHASE/4
                xn=ta.get_x(m,ids); hi=max(hi,float(np.max(xn))); lo=min(lo,float(np.min(xn)))
            except Exception: pass
        emax[sp]=max(hi,1e-9); emin[sp]=lo
    m.setValues({ids[j]:float(v) for j,v in enumerate(base)})
    try: m.simulate(clock[0],clock[0]+ta.TS_PHASE*4); clock[0]+=ta.TS_PHASE*4
    except Exception: pass
    return emax,emin,ta.get_x(m,ids)

def stage1_one(mid, ids):
    import roadrunner as rr
    m=rr.RoadRunner(); m.load(os.path.join(SBML_DIR,mid+".xml"))
    clock=[0.0]
    try: x_ss,conv,quasi = relax_robust(m,ids,clock=clock)
    except Exception as e: return {"id":mid,"status":"relax_fail","error":str(e)[:80]}
    if not np.all(np.isfinite(x_ss)): return {"id":mid,"status":"nan_state"}
    try: emax,emin,x_ss = probe_range(m,ids,clock,x_ss)
    except Exception as e: return {"id":mid,"status":"probe_fail","error":str(e)[:80]}
    Jres=ta.fd_jacobian(m,ids,x_ss,clock)
    kappa=None
    try:
        if Jres is not None and Jres[0] is not None:
            ev=np.linalg.eigvals(np.asarray(Jres[0],float))
            mag=sorted(abs(e) for e in ev if abs(e)>1e-8)
            kappa=(mag[-1]/mag[0]) if len(mag)>=2 else None
    except Exception as e:
        log(f"  {mid}: jacobian/eig fail {str(e)[:60]}")
        kappa=None
    return {"id":mid,"status":"ok","converged":bool(conv),"quasi_steady":bool(quasi),
            "n_nodes":len(ids),"kappa_eff":(float(kappa) if kappa and np.isfinite(kappa) else None)}

# ---------------- phase E: stage2 conditioning + reset ----------------
def _phase(m, ids, clock, ex, en, stim_map):
    nint=5; dt_i=ta.TS_PHASE/nint; t0=clock[0]
    for k in range(nint):
        if k in ta.PULSE_INTERVALS and stim_map:
            m.setValues({sp:(ex[sp]*100.0 if d=="up" else en[sp]/100.0) for sp,d in stim_map.items()})
        a,b=t0+k*dt_i,t0+(k+1)*dt_i
        try: m.simulate(a,b,points=2)
        except Exception: return None
    clock[0]=t0+ta.TS_PHASE
    return ta.get_x(m,ids)

def run_memory_screen(m, ids, clock, x_base, emax0, emin0, scale=(1.0,1.0)):
    ex={sp:max(emax0[sp]*scale[0],1e-9) for sp in ids}
    en={sp:min(emin0[sp]/max(scale[1],1e-9), ex[sp]) for sp in ids}
    resp=[sp for sp in ids if max(ex[sp]-en[sp],0)>1e-3*max(1.0,abs(float(x_base[ids.index(sp)])))]
    if len(resp)<3: return [], []
    triples=[]
    for R in resp[:4]:
        rest=[s for s in ids if s!=R]; rng.shuffle(rest)
        for i in range(min(6,len(rest))):
            for j in range(i+1,min(7,len(rest))):
                triples.append((R,rest[i],rest[j]))
    rng.shuffle(triples); triples=triples[:30]
    formed=[]
    for (R,UCS,NS) in triples:
        m.setValues({ids[k]:float(x_base[k]) for k in range(len(ids))})
        clock[0]+=ta.TS_PHASE*2
        try: m.simulate(clock[0]-ta.TS_PHASE*2,clock[0])
        except Exception: continue
        bR=float(np.mean(x_base))
        x_tr=_phase(m,ids,clock,ex,en,{UCS:"up",NS:"up"})
        if x_tr is None: continue
        x_te=_phase(m,ids,clock,ex,en,{NS:"up"})
        if x_te is None: continue
        tR=float(x_te[ids.index(R)])
        band=max(2*abs(bR),0.5*(ex[R]+en[R]))
        if abs(tR-bR)>band: formed.append((R,UCS,NS))
    return formed, resp

def reset_from_state(m, ids, clock, x_base, emax0, emin0, R, UCS, NS):
    """Paper-faithful baseline treatment per memory:
      relax -> train(UCS+NS) -> test(NS only, verify memory ACTIVE: R off-band)
      -> reset window with single-node stimulus applied at interval 0,
         checking whether R returns to the relaxation band."""
    ex={sp:max(emax0[sp],1e-9) for sp in ids}; en={sp:min(emin0[sp],ex[sp]) for sp in ids}
    base=float(np.mean(x_base)); band=max(2*abs(base),0.5*(ex[R]+en[R]))
    for sp in ids:
        if sp==R or sp==UCS: continue
        for direction in ("up","down"):
            m.setValues({ids[k]:float(x_base[k]) for k in range(len(ids))})
            clock[0]+=ta.TS_PHASE*2
            try: m.simulate(clock[0]-ta.TS_PHASE*2,clock[0])
            except Exception: continue
            x_tr=_phase(m,ids,clock,ex,en,{UCS:"up",NS:"up"})          # train
            if x_tr is None: continue
            x_te=_phase(m,ids,clock,ex,en,{NS:"up"})                    # test -> memory?
            if x_te is None: continue
            tR=float(x_te[ids.index(R)])
            if abs(tR-base)<=band: continue                             # memory not active; skip trial
            # reset window: single-node stimulus at interval 0, dynamics free afterwards
            nint=5; dt_i=ta.TS_PHASE/nint; t0=clock[0]
            val=(ex[sp]*100.0) if direction=="up" else (en[sp]/100.0)
            ok=True
            for k in range(nint):
                if k==0: m.setValues({sp:val})
                a,b=t0+k*dt_i,t0+(k+1)*dt_i
                try: m.simulate(a,b,points=2)
                except Exception: ok=False; break
            if not ok: continue
            clock[0]=t0+ta.TS_PHASE
            x_end=ta.get_x(m,ids); eR=float(x_end[ids.index(R)])
            if abs(eR-base)<=band: return True
    return False

def stage2_one(rec, ids):
    import roadrunner as rr
    m=rr.RoadRunner(); m.load(os.path.join(SBML_DIR,rec["id"]+".xml"))
    clock=[0.0]
    try: x_ss,conv,quasi=relax_robust(m,ids,clock=clock)
    except Exception: rec["stage2"]="relax_fail"; return rec
    if not np.all(np.isfinite(x_ss)): rec["stage2"]="nan_state"; return rec
    emax0,emin0,x_ss=probe_range(m,ids,clock,x_ss)
    formed,_resp=run_memory_screen(m,ids,clock,x_ss.copy(),emax0,emin0,scale=(1.0,1.0))
    gentle=False
    if not formed:
        formed,_=run_memory_screen(m,ids,clock,x_ss.copy(),emax0,emin0,scale=(1/20.,20.))
        gentle=True
    rec["stage2"]="done"; rec["gentle_retry_used"]=bool(gentle)
    rec["n_memories_formed"]=len(formed)
    reset_ok=0; n_reset_tested=0
    for (R,UCS,NS) in formed[:12]:   # cap resets at 12 memories/model for runtime
        r=reset_from_state(m,ids,clock,x_ss.copy(),emax0,emin0,R,UCS,NS)
        reset_ok+=int(r); n_reset_tested+=1
    rec["n_reset_tested"]=n_reset_tested
    rec["reset_fraction"]=(reset_ok/n_reset_tested) if n_reset_tested else None
    return rec

# ---------------- phase F: analyze (frozen T-A v1 rules) ----------------
def analyze():
    data=json.load(open(STAGE1_JSON))
    rows=[d for d in data if d.get("status")=="ok" and d.get("stage2")=="done"
          and d.get("reset_fraction") is not None and d.get("kappa_eff") and np.isfinite(d["kappa_eff"])]
    log(f"analysis: {len(rows)} usable models (memories + finite kappa)")
    from scipy.stats import spearmanr
    out={"verdict_T_A_v2":None,"n_models":len(rows),
         "rows":[{k:d.get(k) for k in ("id","kappa_eff","reset_fraction","quasi_steady","converged")} for d in rows]}
    if len(rows)<8:
        out["verdict_T_A_v2"]="INCONCLUSIVE-SAMPLE"
        json.dump(out,open(OUT_JSON,"w"),indent=1); log(json.dumps({k:v for k,v in out.items() if k!="rows"},indent=1)); return
    kap=np.array([d["kappa_eff"] for d in rows],float)
    rf=np.array([d["reset_fraction"] for d in rows],float)
    edg=np.array([float(d.get("n_edges") or 0) for d in rows])
    rho,p=spearmanr(kap,rf); out["spearman_kappa_reset"]=[float(rho),float(p)]
    def resid(a,b):
        bz=float(np.dot(b,b)); c=float(np.dot(a,b))/bz if bz>0 else 0.0; return a-c*b
    xr=resid(kap-kap.mean(),edg-edg.mean()); yr=resid(rf-rf.mean(),edg-edg.mean())
    den=np.sqrt(float(np.dot(xr,xr))*float(np.dot(yr,yr)))
    out["partial_kappa_reset_given_edges"]=(float(np.dot(xr,yr)/den) if den>0 else None)
    rho_e,p_e=spearmanr(edg,rf); out["spearman_edges_reset"]=[float(rho_e),float(p_e)]
    pr=out["partial_kappa_reset_given_edges"]; rp=out["spearman_kappa_reset"][1]
    if pr is not None and abs(pr)>=0.45 and (rp<0.10): out["verdict_T_A_v2"]="SUPPORTED"
    elif (pr is not None and abs(pr)>=0.30) or rp<0.20: out["verdict_T_A_v2"]="DIRECTIONAL"
    else: out["verdict_T_A_v2"]="NOT SUPPORTED"
    json.dump(out,open(OUT_JSON,"w"),indent=1); log(json.dumps({k:v for k,v in out.items() if k!="rows"},indent=1))

# ---------------- driver ----------------
def run_all():
    kept=filter_pool()
    ids_by_model=dict(kept)
    prev={}
    old_path="results/models/kappa_resetability_stage1.json"
    if os.path.exists(old_path):
        for d in json.load(open(old_path)): prev[d["id"]]=d
    results=[]
    kept_ids=set(ids_by_model.keys())
    # carry over old ok-records only for models NOT in the filtered pool (no duplicate work)
    if os.path.exists(old_path):
        for d in json.load(open(old_path)):
            if d["id"] not in kept_ids and d.get("status")=="ok": results.append(d)
    import libsbml as ls
    for i,(mid,ids) in enumerate(kept):
        rec=prev.get(mid)
        need_stage1 = rec is None or rec.get("status")!="ok"
        if need_stage1:
            try:
                rec=stage1_one(mid,ids)
            except Exception as e:
                log(f"[{i+1}/{len(kept)}] {mid}: STAGE1 CRASH {str(e)[:80]}")
                rec={"id":mid,"status":"crash","error":str(e)[:120]}
        try:
            doc=ls.readSBMLFromFile(os.path.join(SBML_DIR,mid+".xml"))
            rec["n_edges"]=doc.getModel().getNumReactions() if doc and doc.getModel() else -1
        except Exception: rec.setdefault("n_edges",-1)
        results.append(rec)
        log(f"[{i+1}/{len(kept)}] {mid}: stage1 status={rec.get('status')} kappa={rec.get('kappa_eff')}")
        json.dump(results,open(STAGE1_JSON,"w"),indent=1,default=str)
    for rec in results:
        if rec.get("status")=="ok" and "stage2" not in rec:
            ids=ids_by_model.get(rec["id"])
            if ids is None: continue
            try:
                stage2_one(rec,ids)
                log(f"  {rec['id']}: stage2 memories={rec.get('n_memories_formed')} reset_frac={rec.get('reset_fraction')}")
            except Exception as e:
                rec["stage2"]="crash"; rec["error"]=str(e)[:120]
                log(f"  {rec['id']}: STAGE2 CRASH {str(e)[:80]}")
        json.dump(results,open(STAGE1_JSON,"w"),indent=1,default=str)
    analyze()

if __name__=="__main__":
    mode=sys.argv[1] if len(sys.argv)>1 else "run"
    if mode=="download": collect_candidates(); download_sbml()
    elif mode in ("run","all"): run_all()