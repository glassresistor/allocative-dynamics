"""T-A: Do GRN memory resettability track effective conditioning (kappa)?

Pre-registered design (docs/44 §5, T-A):
  For each downloaded BioModels GRN-type ODE model:
    1. Relax to steady state (adaptive duration, convergence check).
    2. Numerical Jacobian at steady state via finite differences on floating species;
       kappa_eff = max|Re eig| / min nonzero |eig|.
    3. Associative conditioning screen: sample node triplets (R, UCS, NS) among
       responsive nodes; Pavlovian-style train/test with pulse stimulation
       (Pigozzi et al. protocol approximation: emax*100 up / emin/100 down, pulses at
       intervals 1/3/5 of each phase). Memory = R test-mean deviates >2x baseline.
    4. Brute-force reset baseline on formed memories: single-node stimulation trials;
       memory reset if R returns toward relaxation band. Per-network reset fraction.
    5. DFA proxy exponent on the response trajectory (long-range correlation measure).
  Test: Spearman(reset_fraction, kappa_eff) with edges and nodes as controls,
        partial correlations + bootstrap CI over models. Verdict frozen below before running.

Verdict rules (frozen):
  SUPPORTED   : |rho_partial(kappa)| >= 0.45 AND p < 0.10 AND direction negative-ish expected? 
                -> T-A predicted resettability TRACKS kappa: sign is an empirical question;
                   we pre-register magnitude+significance, report sign post hoc.
  DIRECTIONAL : |rho| in [0.30, 0.45) or p < 0.20 without both.
  NOT SUPPORTED: everything else (incl. n_models_with_memories < 8 -> INCONCLUSIVE-SAMPLE).
"""
import json, math, os, random, sys
import numpy as np
import roadrunner as rr

SBML_DIR = "scad_data_search/analysis3/sbml"
OUT_JSON = "results/models/kappa_resetability.json"
SEED = 20261226
rng = random.Random(SEED)
np.random.seed(SEED)

TS_PHASE = 2500.0   # Pigozzi et al.: ts=250k steps x dt=0.01 -> 2500 time units per phase
PULSE_INTERVALS = {0, 2, 4}  # intervals 1/3/5 of five (0-indexed)

def log(*a): print(*a, flush=True)

def load_model(mid):
    path = os.path.join(SBML_DIR, mid + ".xml")
    if not os.path.exists(path): return None
    try:
        m = rr.RoadRunner()
        m.load(path)
        return m
    except Exception as e:
        log(f"  {mid}: load fail {str(e)[:60]}"); return None

_ode_cache = {}
def dep_ids(m, path=None):
    """ODE-integrated floating species only: exclude assignment-rule-derived
    quantities (RoadRunner refuses to set those)."""
    all_ids = list(m.getDependentFloatingSpeciesIds())
    if not path:
        return all_ids
    if path in _ode_cache:
        targets = _ode_cache[path]
    else:
        import libsbml as _lsb
        try:
            doc = _lsb.readSBMLFromFile(path)
            mdl = doc.getModel()
            import libsbml as _l2
            targets = set()
            for rule in (mdl.getListOfRules() or []):
                # only assignment rules make a species non-integrable/non-settable;
                # rate-rule species ARE the ODE states we want.
                if isinstance(rule, _l2.AssignmentRule):
                    v = getattr(rule, "getVariable", None) or getattr(rule, "getSpecies")
                    targets.add(v())
        except Exception:
            targets = set()
        _ode_cache[path] = targets
    return [s for s in all_ids if s not in targets]

def get_x(m, ids): return np.array([float(m.getValue(s)) for s in ids])

def relax(m, ids, clock=None, t_max=2e5):
    """Adaptive relaxation; returns (x_ss, converged, windows)."""
    if clock is None: clock = [0.0]
    scale = max(1.0, float(np.abs(get_x(m, ids)).max()))
    win = []
    while clock[0] < t_max:
        seg_end = min(clock[0] + TS_PHASE*4, t_max)
        m.simulate(clock[0], seg_end, points=25)
        clock[0] = seg_end
        x = get_x(m, ids)
        win.append(x.copy())
        if len(win) >= 3 and np.std(np.array(win[-3:]), axis=0).max() < 1e-4*scale:
            return x, True, win
    return get_x(m, ids), False, win

def fd_jacobian(m, ids, x_ss, clock):
    """Numerical Jacobian at steady state by finite differences on floating species.
    Integrates a tiny window from the perturbed state; returns (J, dt_used)."""
    n = len(ids)
    eps_rel = 1e-6
    # probe fastest timescale: perturb one species hard, integrate short windows until change decays
    scale = max(1.0, float(np.abs(x_ss).max()))
    dt = TS_PHASE/2000.0
    J = np.zeros((n, n))
    for i in range(n):
        xp = x_ss.copy()
        e = eps_rel*scale + 1e-14
        xp[i] += e
        m.setValues({ids[j]: float(v) for j, v in enumerate(xp)})
        try:
            out = m.simulate(clock[0], clock[0]+dt)
        except Exception:
            return None, dt
        xn = get_x(m, ids)
        if not np.all(np.isfinite(xn)):
            return None, dt
        J[:, i] = (xn - xp)/dt
        clock[0] += dt
        m.setValues({ids[j]: float(v) for j, v in enumerate(x_ss)})  # restore before next column
    return J, dt

def eigen_kappa(J):
    ev = np.linalg.eigvals(np.asarray(J, float))
    ar = [abs(e.real) for e in ev if abs(e) > 1e-9] + [abs(e.imag) for e in ev if abs(e.imag) > 1e-9 and abs(e.real) <= 1e-9]
    # use magnitude of eigenvalues, excluding numerical zeros
    mag = sorted(abs(e) for e in ev if abs(e) > 1e-8)
    if len(mag) < 2: return None, mag
    return mag[-1]/mag[0], mag

def stim_value(m, sp, direction, emax_vals):
    hi, lo = emax_vals[sp]
    return hi*100.0 if direction == "up" else max(lo/100.0, 0.0)

def pulse_phase(m, ids, x_base, stim_map, T=TS_PHASE):
    """Run phase with pulses: at start of intervals in PULSE_INTERVALS set values, then evolve."""
    nint = 5; dt_i = T/nint
    cur = x_base.copy()
    m.setValues({ids[j]: float(v) for j, v in enumerate(cur)})
    t0 = 0.0
    for k in range(nint):
        if k in PULSE_INTERVALS and stim_map:
            sv = {ids[i]: float(stim_value(m, ids[i], d, emax_cache[1])) for i, d in stim_map.items()}
            m.setValues(sv)
        seg0, seg1 = t0 + k*dt_i, t0 + (k+1)*dt_i
        try:
            m.simulate(seg0, seg1, points=3)
        except Exception:
            return get_x(m, ids), False
        cur = get_x(m, ids)
    return cur, True

def dfa_proxy(traj):
    """Crude DFA exponent on a 1-D signal via cumulative integration + bin scaling."""
    x = np.asarray(traj, float); x = (x - x.mean())/(x.std()+1e-12)
    n = len(x); y = np.cumsum(x); out = []
    for scale in [max(4, n//8), max(8, n//4), max(16, n//2)]:
        if scale >= n: continue
        segs = [y[i:i+scale] - (i*y[-1]/n) for i in range(0, n-scale, scale)]
        if not segs: return None
        fluc = np.array([np.std(s)/(math.sqrt(scale)*x.std()+1e-12) for s in segs])
        out.append(math.log(np.mean(fluc)+1e-12)/math.log(scale))
    return float(np.mean(out)) if len(out) >= 2 else None

emax_cache = {}

# ---------------- stage 2: conditioning + brute-force reset ----------------
MAX_TRIPLETS_PER_MODEL = 30
RESET_TRIALS_CAP = 60

def responsive_nodes(emin, emax, x_ss, ids):
    out = []
    for sp in ids:
        rng_ = max(emax[sp] - emin[sp], 0.0)
        if rng_ > 1e-3*max(1.0, abs(float(x_ss[ids.index(sp)]))): 
            out.append(sp)
    return out

def run_conditioning(m, ids, clock, x_base, emax, emin, R, UCS, NS):
    """Pigozzi-style protocol approximation: relax -> train(UCS+NS pulses) -> test(NS only).
    Returns (formed: bool, baseline_mean_R, test_mean_R)."""
    base = float(np.mean(x_base[ids.index(R)]))
    def phase(stim_map):
        nint = 5; dt_i = TS_PHASE/nint
        t0 = clock[0]
        for k in range(nint):
            if k in PULSE_INTERVALS and stim_map:
                sv = {sp: (float(emax[sp]*100.0) if d=="up" else float(emin[sp]/100.0))
                      for sp, d in stim_map.items()}
                m.setValues(sv)
            a, b = t0 + k*dt_i, t0 + (k+1)*dt_i
            try:
                m.simulate(a, b, points=2)
            except Exception:
                return None
        clock[0] = t0 + TS_PHASE
        return get_x(m, ids)
    # relax baseline
    x_rel = phase({})
    if x_rel is None: return False, base, None
    bR = float(np.mean(x_rel))
    x_tr = phase({UCS: "up", NS: "up"})
    if x_tr is None: return False, base, None
    x_te = phase({NS: "up"})
    if x_te is None: return False, base, None
    tR = float(np.mean(x_te))
    # memory-formation criterion mirroring the paper: R deviates from relaxation
    # baseline by more than a factor of 2 in either direction (or > half its dynamic range)
    formed = abs(tR - bR) > max(2*abs(bR), 0.5*(emax[R]+emin[R]))
    return bool(formed), bR, tR

def run_reset(m, ids, clock, x_base, emax, emin, R, CS, trials):
    """Brute-force: stimulate one node (not R/CS) at fixed value during reset phase;
    memory reset if R returns toward relaxation band."""
    base = float(np.mean(x_base[ids.index(R)]))
    for sp in ids:
        if sp == R or sp == CS: continue
        if trials <= 0: break
        trials -= 1
        for direction in ("up", "down"):
            nint = 5; dt_i = TS_PHASE/nint; t0 = clock[0]
            ok = True
            val = float(emax[sp]*100.0) if direction=="up" else float(emin[sp]/100.0)
            for k in range(nint):
                if k == 0:
                    m.setValues({ids[kk]: float(x_base[kk]) for kk in range(len(ids))})
                    m.setValues({sp: val})
                a, b = t0 + k*dt_i, t0 + (k+1)*dt_i
                try:
                    m.simulate(a, b, points=2)
                except Exception:
                    ok = False; break
            if not ok: continue
            clock[0] = t0 + TS_PHASE
            x_end = get_x(m, ids)
            eR = float(x_end[ids.index(R)])
            # reset criterion (paper): value back within relaxation band around base
            if abs(eR - base) <= max(2*abs(base), 0.5*(emax[R]+emin[R])):
                return True
    return False

def stage2(results):
    for rec in results:
        mid = rec["id"]
        if rec.get("status") != "ok": continue
        m = load_model(mid)
        if m is None: continue
        path = os.path.join(SBML_DIR, mid+".xml")
        ids = dep_ids(m, path); clock = [0.0]
        try:
            x_ss, conv, _ = relax(m, ids, clock=clock)
        except Exception:
            rec["stage2"] = "relax_fail"; continue
        # responsive-node probe (short version of stage-1 probes)
        emax = {}; emin = {}
        base = x_ss.copy()
        for i, sp in enumerate(ids):
            hi = lo = float(base[i])
            for mult in (50.0, 0.2):
                xp = base.copy(); xp[i] = float(base[i])*mult
                m.setValues({ids[j]: float(v) for j,v in enumerate(xp)})
                try:
                    m.simulate(clock[0], clock[0]+TS_PHASE/2); clock[0] += TS_PHASE/2
                    xn = get_x(m, ids)
                    hi = max(hi, float(np.max(xn))); lo = min(lo, float(np.min(xn)))
                except Exception: pass
            emax[sp] = max(hi, 1e-9); emin[sp] = lo
        m.setValues({ids[j]: float(v) for j,v in enumerate(base)})
        try:
            m.simulate(clock[0], clock[0]+TS_PHASE*4); clock[0] += TS_PHASE*4
        except Exception: pass
        x_ss = get_x(m, ids)
        resp = responsive_nodes(emin, emax, x_ss, ids)
        if len(resp) < 3:
            rec["stage2"] = "few_responsive"; continue
        # enumerate ordered (R, UCS, NS) assignments over responsive nodes,
        # deterministically shuffled and capped (paper tested ALL triplets)
        triples = []
        for R in resp:
            rest = [s for s in resp if s != R]
            rng.shuffle(rest)
            for i in range(len(rest)):
                for j in range(i+1, len(rest)):
                    triples.append((R, rest[i], rest[j]))
        rng.shuffle(triples)
        triples = triples[:MAX_TRIPLETS_PER_MODEL]
        formed = []; reset_ok = 0; n_tested = 0
        for (R, UCS, NS) in triples:
            # fresh relaxation before each memory test
            try:
                m.setValues({ids[j]: float(v) for j,v in enumerate(x_ss)})
                clock[0] += TS_PHASE*2
                m.simulate(clock[0]-TS_PHASE*2, clock[0]); 
            except Exception: pass
            f_, bR, tR = run_conditioning(m, ids, clock, x_ss, emax, emin, R, UCS, NS)
            n_tested += 1
            if f_:
                formed.append((R, UCS, NS))
                r_ok = run_reset(m, ids, clock, x_ss, emax, emin, R, CS=UCS,
                                 trials=min(RESET_TRIALS_CAP, len(ids)-2)*2)
                reset_ok += int(r_ok)
        rec["stage2"] = "done"
        rec["n_triplets_tested"] = n_tested
        rec["n_memories_formed"] = len(formed)
        rec["reset_fraction"] = (reset_ok/len(formed)) if formed else None
        log(f"{mid}: stage2 triplets={n_tested} memories={len(formed)} reset_frac={rec['reset_fraction']}")
        json.dump(results, open(OUT_JSON.replace(".json","_stage1.json"),"w"), indent=1)

def analyze():
    data = json.load(open(OUT_JSON.replace(".json","_stage1.json")))
    rows = [d for d in data if d.get("stage2") == "done" and d.get("reset_fraction") is not None
            and d.get("kappa_eff") and np.isfinite(d["kappa_eff"])]
    log(f"analysis: {len(rows)} models with memories+resets+kappa")
    if len(rows) < 8:
        out = {"verdict_T_A": "INCONCLUSIVE-SAMPLE", "n_models": len(rows),
               "note": "frozen rule: n<8 models with formed memories + finite kappa -> no verdict",
               "rows": [{k: d.get(k) for k in ("id","kappa_eff","reset_fraction","n_edges","n_nodes")} for d in rows]}
        json.dump(out, open(OUT_JSON,"w"), indent=1)
        log(json.dumps(out, indent=1))
        return
    from scipy.stats import spearmanr, pearsonr
    def corr(xs, ys):
        if len(xs) < 4: return None, None
        rho = spearmanr(xs, ys).statistic; p = spearmanr(xs, ys).pvalue
        return float(rho), float(p)
    kap = [d["kappa_eff"] for d in rows]; rf = [d["reset_fraction"] for d in rows]
    edg = [float(d["n_edges"]) for d in rows]; nod = [float(d["n_nodes"]) for d in rows]
    out = {"n_models": len(rows),
           "spearman_kappa_reset": corr(kap, rf),
           "spearman_edges_reset": corr(edg, rf),
           "spearman_nodes_reset": corr(nod, rf)}
    # partial correlation kappa~reset | edges
    import numpy as _np
    def partial(x, y, z):
        if len(x) < 5: return None
        rx = (x - _np.mean(x)); ry = (y - _np.mean(y)); rz = (z - _np.mean(z))
        # residualize x and y on z
        def resid(a, b):
            bz = float(_np.dot(b,b)); coef = float(_np.dot(a,b))/bz if bz>0 else 0.0
            return a - coef*b
        xr = resid(rx, rz); yr = resid(ry, rz)
        den = _np.sqrt(float(_np.dot(xr,xr))*float(_np.dot(yr,yr)))
        r = float(_np.dot(xr,yr))/den if den>0 else None
        return r
    out["partial_kappa_reset_given_edges"] = partial(kap, rf, edg)
    json.dump(out, open(OUT_JSON,"w"), indent=1)
    log(json.dumps(out, indent=1))

if __name__ == "__main__":
    import sys
    mode = sys.argv[1] if len(sys.argv)>1 else "all"
    S1 = OUT_JSON.replace(".json","_stage1.json")
    if mode in ("2", "analyze") and os.path.exists(S1):
        results = json.load(open(S1))
        log(f"loaded stage-1 cache: {len(results)} records")
        if mode == "2":
            stage2(results)
        analyze()
        sys.exit(0)
    mids = sorted(f[:-4] for f in os.listdir(SBML_DIR) if f.endswith(".xml"))
    log(f"{len(mids)} models on disk")
    results = []
    import libsbml
    for mid in mids:
        try:
            doc = libsbml.readSBMLFromFile(os.path.join(SBML_DIR, mid+".xml"))
            n_edges = doc.getModel().getNumReactions() if doc and doc.getModel() else -1
        except Exception:
            n_edges = -1
        m = load_model(mid)
        if m is None: continue
        path = os.path.join(SBML_DIR, mid+".xml")
        ids = dep_ids(m, path); n_nodes = len(ids)
        if n_nodes < 4:
            results.append({"id": mid, "status": "degenerate", "n_nodes": n_nodes, "n_edges": n_edges})
            log(f"{mid}: degenerate (too few ODE species: {n_nodes})"); continue
        clock = [0.0]
        try:
            x_ss, conv, wins = relax(m, ids, clock=clock)
        except Exception as e:
            log(f"{mid}: relax fail {str(e)[:50]}"); continue
        if not np.all(np.isfinite(x_ss)) or n_nodes < 4:
            results.append({"id": mid, "status": "degenerate", "n_nodes": n_nodes, "n_edges": n_edges})
            log(f"{mid}: degenerate (conv={conv}, n={n_nodes})"); continue
        # dynamic-range probe: perturb each node up/down briefly from steady state to estimate emax/emin
        emax = {}; emin = {}
        base = x_ss.copy()
        for i, sp in enumerate(ids):
            hi = lo = float(base[i])
            for direction, mult in (("up", 50.0), ("down", 0.2)):
                xp = base.copy(); xp[i] = max(mult*float(base[i]), 1e-9) if direction=="up" else min(max(float(base[i])*mult,0.0), float(base[i]))
                m.setValues({ids[j]: float(v) for j,v in enumerate(xp)})
                try:
                    m.simulate(clock[0], clock[0]+TS_PHASE/2)
                    clock[0] += TS_PHASE/2
                    xn = get_x(m, ids)
                    hi = max(hi, float(np.max(xn))); lo = min(lo, float(np.min(xn)))
                except Exception:
                    pass
            emax[sp] = max(hi, 1e-9); emin[sp] = lo
        # restore steady state and re-relax briefly (probe disturbed it)
        m.setValues({ids[j]: float(v) for j,v in enumerate(base)})
        clock[0] += TS_PHASE/2
        try:
            m.simulate(clock[0], clock[0]+TS_PHASE*4); clock[0] += TS_PHASE*4
        except Exception: pass
        x_ss = get_x(m, ids)
        # Jacobian at (re-)steady state
        Jres = fd_jacobian(m, ids, x_ss, clock)
        if Jres is None:
            kappa = None; eig_abs = []
        else:
            J, _ = Jres
            ev = np.linalg.eigvals(np.asarray(J, float))
            mag = sorted(abs(e) for e in ev if abs(e) > 1e-8)
            kappa = (mag[-1]/mag[0]) if len(mag) >= 2 else None
            eig_abs = [float(v) for v in mag[:6]]
        results.append({"id": mid, "status": "ok", "converged": bool(conv), "n_nodes": n_nodes,
                        "n_edges": n_edges, "kappa_eff": kappa, "eig_top": eig_abs})
        log(f"{mid}: n={n_nodes} edges={n_edges} conv={conv} kappa={kappa if kappa is None else round(kappa,2)}")
    json.dump(results, open(OUT_JSON.replace(".json","_stage1.json"),"w"), indent=1)
    log("stage 1 done:", len(results))
    if mode in ("all", "2"):
        stage2(results)
    if mode in ("all", "analyze") or os.path.exists(OUT_JSON.replace(".json","_stage1.json")) and mode == "analyze":
        analyze()
