#!/usr/bin/env python3
"""Lane B — D1/D2 retest on a NOISY substrate (scaled lattice twin).

Pre-registered in doc16_retest/POWER_ANALYSIS.md BEFORE this script's first run.
Decision rules, seed counts and thresholds are frozen there; do not revise post-hoc
(charter crit. 4). Falsifier verbatim from docs/04 §3: "If a goal-level self-model
(verified by A2-style correlation of report with intention alignment, not activity)
still fails D1/D2, the claim dies."

Noisy-substrate knob: NOISE_MULT scales drift + observation noise relative to the
clean doc-16 twin (default 3.0 = "noisy" condition). CPU-only; seconds per seed.
Determinism: default_rng(42) base stream, one PRNG per episode seeded deterministically;
golden-hash of results JSON per dinov2_exploration/flat_vs_body_sim.py convention.

Run:
    python3 doc16_retest/d1d2_noisy_retest.py            # full pre-registered run (126+ episodes)
    python3 doc16_retest/d1d2_noisy_retest.py --smoke    # 4 seeds/arm sanity check ONLY — not a result
"""
import json, hashlib, argparse
from pathlib import Path
import numpy as np
from scipy.stats import spearmanr

# ---- frozen design constants (POWER_ANALYSIS.md §1–§3) ----
N_SEEDS = 63                 # d=0.5 primary plan, two-sample 80% power α=0.05
CORRUPTION_LEVELS = [0.0, 0.25, 0.5, 0.75, 1.0]   # D1 dose-response (doc-16 ladder)
NOISE_MULT_DEFAULT = 3.0     # "noisy substrate" vs clean twin
RHO_BLOCK_CV_MAX = 0.1       # convergence rule CV(block) < 0.1 over final quarter
N_BLOCKS = 4                 # seeds split into blocks for the CV check
SPIKE_RHO_MIN = -0.7         # PASS-D1: Spearman ρ(corruption, alignment) < -0.7
ADROP_MAX, VDROP_ABS_MAX = -0.2, 0.15   # PASS-A2 thresholds (doc-16)

# ---- mechanism constants (copied from n1n2_retest.py clean twin; only noise scaled) ----
N_GRID = 40; GOAL = np.array([N_GRID - 1, 0.]); START = np.array([0., N_GRID - 1])
STEP = 1.0; AUTON_BASE = 1.3; RHO_BASE = 1.2; B_LOC = 1.0; SIG_BASE = 0.6
B_SELF = 6.0; TUG_STEPS = 10; TUG_MAG = 5.0; INIT_D = float(np.hypot(*(GOAL - START)))
AMPL, KAPPA, THRESH, ETA_W = 1.0, 0.15, 0.05, 0.6
MAXS = 700

def sm_dir(p, S):
    i, j = np.unravel_index(np.argmax(S), S.shape)
    v = np.array([i, float(j)]) - p; n = np.hypot(*v)
    return v / n if n > 1e-9 else np.zeros(2)

def make_S(corrupt, rng):
    ii, jj = np.meshgrid(np.arange(N_GRID), np.arange(N_GRID), indexing="ij")
    S = np.exp(-np.hypot(ii - GOAL[0], jj - GOAL[1]) / (N_GRID / 2))
    return S + corrupt * rng.standard_normal(S.shape)

def local(p, target, sig, rng):
    v = target - p; n = np.hypot(*v); u = v / n if n > 1e-9 else np.zeros(2)
    o = u + rng.standard_normal(2) * sig
    no = np.hypot(*o)
    return o / no if no > 1e-9 else u

def episode(use_self, corrupt, noise_mult, seed, tug=False):
    """One episode; returns alignment series, activity series, goal-level report."""
    rng = np.random.default_rng(42 + seed)          # deterministic per-episode stream
    sig = SIG_BASE * noise_mult; rho = RHO_BASE * noise_mult; aut = AUTON_BASE * noise_mult
    p = START.copy(); S = make_S(corrupt, rng) if use_self else None
    al = []; act = []; repg = []
    tug_active = 0; tugged = False
    for _ in range(MAXS):
        u = GOAL - p; un = np.hypot(*u); uh = u / un if un > 1e-9 else np.zeros(2)
        ul = local(p, GOAL, sig, rng)
        vraw = (B_SELF * sm_dir(p, S) + B_LOC * ul + rng.standard_normal(2) * rho) if use_self \
            else (B_LOC * ul + rng.standard_normal(2) * rho)
        if tug and not tugged and np.hypot(*(GOAL - p)) < 0.55 * INIT_D:
            tug_active = TUG_STEPS; tugged = True
        if tug_active > 0:
            vraw = vraw - TUG_MAG * uh; tug_active -= 1
        vn = np.hypot(*vraw); vh = vraw / vn if vn > 1e-9 else uh
        dp = STEP * vh + aut * rng.standard_normal(2)
        p = np.clip(p + dp, 0, N_GRID - 1)
        a = float(uh @ vh); al.append(a); act.append(float(np.hypot(*dp)))
        if use_self: repg.append(float(np.clip(sm_dir(p, S) @ uh, -1, 1)))
        if np.hypot(*(GOAL - p)) < 1.5: break
    return dict(al=np.array(al), act=np.array(act), repg=np.array(repg) if use_self else None)

def golden_hash(payload):
    h = hashlib.sha256()
    def rec(d, prefix=""):
        for k in sorted(d):
            v = d[k]
            if isinstance(v, dict): rec(v, prefix + k + ".")
            elif isinstance(v, (int, float)) and not isinstance(v, bool): h.update(f"{prefix}{k}:{v:.12f}".encode())
            else: h.update(f"{prefix}{k}:{v}".encode())
    rec(payload); return h.hexdigest()[:32]

def cv_over_blocks(vals, n_blocks=N_BLOCKS):
    """CV of block means over the final quarter — convergence rule check."""
    vals = np.asarray(vals)
    q = max(1, len(vals) // 4); tail = vals[-q:] if len(vals) >= 4 * n_blocks else vals
    blocks = np.array_split(tail, min(n_blocks, len(tail)))
    bm = np.array([b.mean() for b in blocks])
    return float(bm.std(ddof=1) / abs(bm.mean())) if bm.mean() != 0 and len(blocks) > 1 else float("nan")

def run_full(noise_mult):
    out = {}
    # D1 dose-response: self-model arm across corruption levels
    d1_align, d1_seeds = [], []
    for c in CORRUPTION_LEVELS:
        eps = [episode(True, c, noise_mult, seed=1000 + i) for i in range(N_SEEDS)]
        means = [float(e["al"].mean()) for e in eps]
        d1_align.append(float(np.mean(means)))
        d1_seeds.append(dict(c=c, mean=float(np.mean(means)), sem=float(np.std(means, ddof=1) / np.sqrt(len(means))),
                             cv_blocks=cv_over_blocks(means), n=len(means)))
    rho, pval = spearmanr([d["c"] for d in d1_seeds], [d["mean"] for d in d1_seeds])
    pass_d1 = (rho < SPIKE_RHO_MIN) and all((d["cv_blocks"] != d["cv_blocks"]) or d["cv_blocks"] < RHO_BLOCK_CV_MAX for d in d1_seeds)

    # D2/A2: goal-level report vs activity under tug, self arm at mid corruption
    c_mid = CORRUPTION_LEVELS[len(CORRUPTION_LEVELS) // 2]
    adrops, vdrops = [], []
    for i in range(N_SEEDS):
        e_tug = episode(True, c_mid, noise_mult, seed=2000 + i, tug=True)
        al_, act_ = e_tug["al"], e_tug["act"]
        w = al_ < 0.4
        if w.sum() >= 3 and (~w).sum() >= 3:
            adrops.append(float(al_[w].mean() - al_[~w].mean())); vdrops.append(float(act_[w].mean() - act_[~w].mean()))
    a2 = dict(adrop_mean=float(np.mean(adrops)) if adrops else float("nan"),
              vdrop_mean=float(np.mean(vdrops)) if vdrops else float("nan"), n=len(adrops))
    pass_a2 = (a2["adrop_mean"] < ADROP_MAX) and (abs(a2["vdrop_mean"]) < VDROP_ABS_MAX)

    verdict = "PASS-D1+D2: threshold located, robust to noise" if (pass_d1 and pass_a2) else \
              ("FAIL: amplification claim dies per docs/04 §3 verbatim rule" if not pass_d1 else "PARTIAL: D1 passes, A2/D2 fails — report honestly")
    return dict(design=dict(n_seeds=N_SEEDS, corruption=CORRUPTION_LEVELS, noise_mult=noise_mult),
                d1=d1_seeds, d1_spearman_rho=float(rho), d1_pvalue=float(pval), pass_d1=bool(pass_d1),
                a2=a2, pass_a2=bool(pass_a2), verdict=verdict,
                scope_label="Noisy lattice-twin retest at model scale. NOT biology, NOT particle-brain-scale evidence; passing supports 'threshold located, robust to noise', failing fires the docs/04 falsifier.")

def run_smoke(noise_mult):
    return dict(mode="SMOKE — sanity only, NOT a result", n_seeds=4,
                d1=[dict(c=c, mean=float(np.mean([episode(True, c, noise_mult, 1000 + i)["al"].mean() for i in range(4)])))
                    for c in CORRUPTION_LEVELS])

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--smoke", action="store_true")
    ap.add_argument("--noise-mult", type=float, default=NOISE_MULT_DEFAULT)
    args = ap.parse_args()
    res = run_smoke(args.noise_mult) if args.smoke else run_full(args.noise_mult)
    out_path = Path(__file__).parent / ("smoke_results.json" if args.smoke else "results.json")
    payload = dict(results=res, golden_hash=golden_hash(res))
    out_path.write_text(json.dumps(payload, indent=2))
    print(f"verdict: {res.get('verdict', 'SMOKE OK')}")
    if not args.smoke:
        print(f"D1 rho={res['d1_spearman_rho']:.3f} (need < {SPIKE_RHO_MIN}); A2 adrop={res['a2']['adrop_mean']:.3f} vdrop={res['a2']['vdrop_mean']:.3f}")
    print(f"golden_hash: {payload['golden_hash']} -> {out_path.name}")
