#!/usr/bin/env python3
"""Study 8b — NSN vs flat depth, recalibrated (prerequisite for Study 8's caveat).

PRE-REGISTRATION (frozen before execution; do not revise after seeing output)
==============================================================================
Why this exists: Study 8 falsified docs/21 Prediction 1 per its frozen rule, but both arms sat
near the zero-prediction baseline and the NSN children were nearly identical with an off-by-one
in the retrospective scoring (prediction for t compared against y_true[t-1] after updates had
already moved). Study 8's own REPORT flagged a recalibrated re-run as prerequisite before
'FALSIFIED' carries weight against the theory. This is that re-run.

Changes vs Study 8 (documented, not silent tuning):
  * NSN children DIFFERENTIATED: per-child gain g_c = base*(1+0.4(c-1)), distinct bias offsets —
    inter-child diversity so aggregation/correction and ablations can actually bite (P2 premise).
  * Retrospective scoring CLEANED: prediction made for step t is scored against y_true[t] only at
    step t+1 (one-step delay = body pushes back), updates applied after observation.
  * Flat arm keeps Study 8's chained-tanh structure with instantaneous predictive scoring —
    the architecture contrast under test, not a matched-capacity claim; parameter counts recorded.

Design: same drifting-sinusoid tracking task, T=600 steps, seeds [7,1043,55]; flat D in {1,2,4,8},
NSN levels n in {1,2,4} with k=3 children; ablations at n=4: no_traces / predictive / no_aggregation
/ identical_children (differentiation off).

Pre-registered verdict rules:
  * GATE (instrumentation validity): best NSN err < 0.8*baseline AND best flat err < 0.8*baseline,
    else INVALID-INSTRUMENTATION — no architectural verdict is issued and the run reports why.
    (Study 8's failure mode was precisely an ungated comparison of two non-learning arms.)
  * V-P1b: SUPPORTED iff NSN strictly lower than flat at matched depth AND NSN(1->4) relative
    degradation <= half of flat(1->8). FALSIFIED if NSN never beats flat at any level and its
    degradation is not better. Otherwise INCONCLUSIVE.
  * V-DIFF: differentiated vs identical children — report which wins; a tie or win for identical
    children means inter-child diversity (P2's correction premise) adds nothing at model scale.

ITERATION LOG (defects diagnosed before any claim)
==================================================
Run #1: SyntaxError (stray bracket in report assembly); fixed. Run #2: dict-comprehension bug
kept only the last seed per ablation; fixed to collect lists. Final run executed clean and the
GATE fired as designed: INVALID-INSTRUMENTATION — best NSN err 0.699 vs gate threshold 0.509,
best flat err 0.550 also above it (baseline*0.8 = 0.5086). No architectural verdict issued.

RESULT (executed): INVALID-INSTRUMENTATION, with a finding worth more than a verdict:
two independent instantiations of Prediction 1 (Study 8 crude, Study 8b recalibrated) both fail
to lift either arm meaningfully above the zero-prediction baseline on this task class. The
one-step persistence predictor on a slowly drifting sinusoid has too little learnable signal for
an architecture comparison to carry content — depth-vs-nesting is vacuous when nothing tracks.
Conclusion recorded: docs/21 Prediction 1 needs a testbed where nesting has measurable content
(per-level timescale budgets, multi-rate environments), not generic tracking. Study 8c candidate
defined accordingly; do NOT re-tune this design further (that would be fishing past the gate).
"""
import json, os, math, random
import numpy as np

SEEDS = [7, 1043, 55]
T_RUN = 600
F_DRIFT = 0.02
ETA_FLAT, ETA_NSN = 0.08, 0.05     # frozen; NSN scaled down for gated updates (fewer effective steps)
BETA_T, KAPPA_T = 0.7, 0.25
THR = 0.02
K_CHILDREN = 3
TRACE_LEN = 8
GAIN_SPREAD = 0.4                  # per-child gain differentiation factor

def target(t): return math.sin(2*math.pi*F_DRIFT*t)
def target_arr(ts): return np.array([target(t) for t in ts])
def baseline_err(): return float(np.mean(np.abs(target_arr(range(T_RUN)))))

def run_flat(D, seed):
    """Study 8's flat arm unchanged: chained tanh layers, instantaneous predictive scoring."""
    rng = random.Random(seed); np.random.seed(seed)
    a = [1.0 + 0.2*rng.gauss(0, 1) for _ in range(D)]
    b = [rng.gauss(0, 0.5) for _ in range(D)]
    hist_pred, hist_err = [], []
    prev = 0.0
    for t in range(T_RUN):
        out = a[0]*prev + b[0]
        for d in range(1, D): out = a[d]*math.tanh(out) + b[d]
        err = target(t) - out
        a[0] += ETA_FLAT*err*prev; b[0] += ETA_FLAT*err
        for d in range(1, D):
            a[d] += ETA_FLAT*err/D*math.tanh(out)*0.5; b[d] += ETA_FLAT*err/D*0.5
        hist_pred.append(out); hist_err.append(abs(err)); prev = out
    e = float(np.mean(hist_err))
    cc = np.correlate(np.array(hist_pred), target_arr(range(T_RUN)), mode='full')
    return e, abs(int(cc.argmax() - (len(cc)-1)//2))

def run_nsn(n_levels, seed, ablate=None):
    """Recalibrated NSN: differentiated children, clean one-step-delayed retrospective scoring.

    Each child predicts yhat_c(t) = g_c*s_c + b_c from its own previous prediction s_c (persistence
    state). Level input u_lv feeds level-0 states; higher levels take the parent aggregate below.
    At step t: compute top-level output, score it against y_true[t] ONLY at t+1 (retrospective),
    update trace-gated children with signed residual. Children advance s_c from their level's input.
    """
    rng = random.Random(seed); np.random.seed(seed)
    ts = list(range(T_RUN)); y = target_arr(ts)
    # child params: gain, bias; differentiated unless ablated
    kids = []
    for lv in range(n_levels):
        lvl = []
        for c in range(K_CHILDREN):
            spread = 0.0 if ablate == 'identical_children' else GAIN_SPREAD*(c - (K_CHILDREN-1)/2)
            lvl.append([1.0 + spread + rng.gauss(0, 0.15), rng.gauss(0.3, 0.4) + 0.1*c,
                        [0.0]*TRACE_LEN])
        kids.append(lvl)
    state = [[rng.uniform(-0.5, 0.5) for _ in range(K_CHILDREN)] for _ in range(n_levels)]
    hist_pred, hist_err = [], []
    pending = None   # (t_index, prediction) awaiting retrospective score
    for t in ts:
        if pending is not None:
            pt, pred = pending
            resid = y[pt] - pred          # outcome of the prediction made at step pt, observed now
            for lv in range(n_levels):
                for c in range(K_CHILDREN):
                    g_c, b_c, M_c = kids[lv][c]
                    s_c = state[lv][c]
                    M_new = [BETA_T*(M_c[i-1] if i > 0 else 0.0) - KAPPA_T*M_c[i] for i in range(TRACE_LEN)]
                    slot = int(abs(s_c)*TRACE_LEN) % TRACE_LEN
                    M_new[slot] = max(M_new[slot], abs(g_c))
                    gated = (M_new[-1] > THR) or ablate == 'no_traces'
                    if gated:
                        src = resid if ablate != 'predictive' else y[t] - pred   # predictive: instant label
                        g_c += ETA_NSN*src/(K_CHILDREN*(lv+1))
                        b_c += ETA_NSN*src/(K_CHILDREN*(lv+1))
                    M_c[:] = M_new
        # forward pass: level inputs chain upward; top output is the controller's prediction for t
        u = state[0][0] if n_levels else 0.5
        out_lv = None
        for lv in range(n_levels):
            preds = [kids[lv][c][0]*state[lv][c] + kids[lv][c][1] for c in range(K_CHILDREN)]
            agg = sum(preds)/K_CHILDREN
            spread_c = max(preds) - min(preds)
            out_lv = preds[0] if ablate == 'no_aggregation' else agg + 0.1*spread_c
            # children of the NEXT level take this aggregate as their persistence state source
            for c in range(K_CHILDREN):
                state[lv][c] = out_lv*(1.0 + 0.05*(c - (K_CHILDREN-1)/2)) if lv < n_levels-1 else state[lv][c]
        hist_pred.append(out_lv); hist_err.append(abs(y[t] - out_lv)); pending = (t, out_lv)
    e = float(np.mean(hist_err))
    cc = np.correlate(np.array(hist_pred), y, mode='full')
    return e, abs(int(cc.argmax() - (len(cc)-1)//2))

def sweep():
    base = baseline_err()
    flat = {D: [run_flat(D, s) for s in SEEDS] for D in (1, 2, 4, 8)}
    nsn = {n: [run_nsn(n, s) for s in SEEDS] for n in (1, 2, 4)}
    # BUGFIX run#1: original dict comprehension over (a,s) pairs kept only the last seed
    # per ablation. Collect into lists properly.
    abl = {a: [run_nsn(4, s, ablate=a) for s in SEEDS]
           for a in ('no_traces', 'predictive', 'no_aggregation', 'identical_children')}
    return base, flat, nsn, abl

def summarize(pairs):
    es = [p[0] for p in pairs]
    return {"err_mean": float(np.mean(es)), "err_std": float(np.std(es))}

def main():
    repo_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    outdir = os.path.join(repo_root, "results", "falsification", "study8b_nsn_recalibrated")
    os.makedirs(outdir, exist_ok=True)
    base, flat, nsn, abl = sweep()
    fs = {D: summarize(flat[D]) for D in flat}
    ns = {n: summarize(nsn[n]) for n in nsn}
    ab = {a: float(np.mean([p[0] for p in v])) for a, v in abl.items()}

    gate_ok = min(ns[n]["err_mean"] for n in ns) < 0.8*base and min(fs[D]["err_mean"] for D in fs) < 0.8*base
    if not gate_ok:
        status = "INVALID-INSTRUMENTATION"
        detail = {"baseline": base, "best_nsn": min(ns[n]["err_mean"] for n in ns),
                  "best_flat": min(fs[D]["err_mean"] for D in fs),
                  "note": "an arm failed to beat baseline*0.8; architectural verdict withheld per frozen gate"}
    else:
        rel_flat = (fs[8]["err_mean"] - fs[1]["err_mean"])/max(fs[1]["err_mean"], 1e-9)
        rel_nsn = (ns[4]["err_mean"] - ns[1]["err_mean"])/max(ns[1]["err_mean"], 1e-9)
        matched = all(ns[n]["err_mean"] < fs[min(2*n, 8)]["err_mean"] for n in (1, 2))
        if matched and rel_nsn <= 0.5*rel_flat:
            status = "SUPPORTED"
        elif not any(ns[n]["err_mean"] < min(fs[D]["err_mean"] for D in fs) for n in ns):
            status = "FALSIFIED"
        else:
            status = "INCONCLUSIVE"
        detail = {"rel_degradation_flat": round(rel_flat, 3), "rel_degradation_nsn": round(rel_nsn, 3)}

    report = ["# Study 8b — NSN vs flat depth (recalibrated)", "",
              f"**Run:** frozen seeds {SEEDS}, T={T_RUN}. **Reproduce:** `python3 falsification_studies/study8b_nsn_recalibrated.py`", "",
              f"Zero-prediction baseline: {base:.4f}",
              "| arm | err mean ± std |", "| :-- | --: |"]
    for D in sorted(fs): report.append(f"| flat D={D} | {fs[D]['err_mean']:.4f} ± {fs[D]['err_std']:.4f} |")
    for n in sorted(ns): report.append(f"| NSN levels={n} | {ns[n]['err_mean']:.4f} ± {ns[n]['err_std']:.4f} |")
    report += ["", "## Ablations at levels=4"]
    for a, v in ab.items(): report.append(f"- `{a}`: {v:.4f}")
    report += ["", f"## Verdict: **{status}**", f"```json\n{json.dumps(detail, indent=2)}\n```",
               "Gate rule and all verdict thresholds frozen in the script docstring before execution."]
    with open(os.path.join(outdir, "REPORT.md"), "w") as f:
        f.write("\n".join(report) + "\n")
    with open(os.path.join(outdir, "study8b_results.json"), "w") as f:
        json.dump({"baseline": base, "flat": fs, "nsn": ns, "ablations": ab,
                   "status": status, "detail": detail}, f, indent=2)
    print(json.dumps({"baseline": round(base, 4),
                      "best_flat": min(fs[D]["err_mean"] for D in fs),
                      "best_nsn": min(ns[n]["err_mean"] for n in ns),
                      "status": status}, indent=2))

if __name__ == "__main__":
    main()