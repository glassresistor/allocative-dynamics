#!/usr/bin/env python3
"""Study 17 — SP-4: groove wear. Does use-dependent saturation of write fidelity
set the interference bound that path-gated plasticity invokes?

SP-4 (docs/48 §4): repeated use of a path should REDUCE subsequent write fidelity
on that path faster than uniform decay predicts, and this saturation — not global
capacity — should set N6's interference bound. Mechanism-level test in the
digital_maps lattice; rules frozen before execution.

Model: digital_maps' mechanism (traveling eligibility trace M_i <- beta*M_{i-1}
- nu*M_i; gated local update w[i] += eta*G*M[i]) PLUS a per-site cumulative-use
counter U_i incremented on every fired write, with use-dependent gain attenuation:

    phi(U) = 1 / (1 + kappa * U)          # worn grooves accept less new material

Arms: kappa = 0 (uniform control — exactly digital_maps behavior), and
kappa in {0.5, 2.0} (wear). Three pre-registered signatures:

  S1 diminishing returns: repeated training cycles to the SAME target should show
     decreasing per-cycle increments under wear but near-linear convergence without.
     Statistic: ratio of late-cycle (31-40) to early-cycle (1-10) mean increment,
     per arm; SUPPORTED-signature if wear-arm ratio < 0.5 and control > 0.8, with
     consistent sign across seeds.
  S2 relearning cost: after erasure-by-noise of a trained path, REtraining the same
     path should take more cycles than training an equally-sized FRESH path under
     wear; no asymmetry expected in the control arm (both start from zero w).
     Statistic: median cycles-to-90%-target across seeds.
  S3 use-dependent interference bound: retention(A | B) at MATCHED geometric overlap
     rho should depend on cumulative prior use of shared sites — i.e., retention must
     differ between arms (wear vs control) at fixed rho, and vary with the number of
     pre-trainings N_A applied to A's path before B. Control arm predicts retention
     depends ONLY on rho (flat in N_A); wear arm predicts an N_A dependence.

Verdict rules (frozen):
  SUPPORTED          : S1 AND S3 both fire consistently across all seeds and both kappa values.
  PARTIAL            : exactly one of S1/S3 fires; or S2 fires alone (wear cost real but no interference-bound effect).
  NOT-SUPPORTED      : wear arm indistinguishable from control on all three signatures at every kappa tested
                       — cumulative use adds nothing beyond geometric overlap.
"""
import json, os, random
import numpy as np

OUT = "results/falsification/study17_sp4_groove_wear"
os.makedirs(OUT, exist_ok=True)

# ---- lattice parameters (match digital_maps.py defaults) --------------------
N          = 24
BETA       = 0.7
NU         = 0.25
ETA        = 0.5
M_THRESH   = 0.02
AMPLITUDE  = 1.0
G_DEMO     = 0.6
WAVE_STEPS = 8

def propagate(M):
    out = [0.0]*len(M)
    for i in range(len(M)):
        left = M[i-1] if i > 0 else 0.0
        out[i] = max(0.0, BETA*left - NU*M[i])
    return out

def train_task_wear(w, U, sites, target_fn, cycles=40, kappa=0.0, seed_offset=0):
    """Train one task with optional groove wear. Returns (w, U, increments_per_cycle)."""
    rng = random.Random(17 + seed_offset)
    increments = []
    for c in range(cycles):
        M = [0.0]*N
        for i in sites:
            M[i] = AMPLITUDE
        before = sum(w[i] for i in sites)
        for i in range(N):
            grad = target_fn(i) - w[i]
            if M[i] <= M_THRESH: continue
            phi = 1.0 / (1.0 + kappa * U[i])
            w[i] += ETA * G_DEMO * grad * phi
            U[i] += 1.0
        after = sum(w[i] for i in sites)
        increments.append(after - before)
    return w, U, increments

def train_task_uniform(w, sites, target_fn, cycles=40):
    """Exact digital_maps behavior (kappa=0 equivalent)."""
    return train_task_wear(w, [0.0]*N, sites, target_fn, cycles=cycles, kappa=0.0)

def retention_after_overlap(N_sites_A, N_sites_B, overlap_rho, n_pretrain_A, kappa, seed):
    """S3: train A on path P (repeatedly), then B on a path overlapping P by rho.
    Returns retention of A's target values after B's training."""
    rng = random.Random(seed)
    # Path A: sites [0..12); overlap region determined by rho
    pathA = list(range(0, 13))
    n_overlap = int(round(overlap_rho * len(pathA)))
    # Clamp B so the lattice (N=24) is never exceeded; overlap region shifts left as rho grows
    startB = max(0, min(len(pathA) - n_overlap, N - 13))
    pathB = list(range(startB, startB + 13))
    tA = lambda i: 1.0 if i in set(pathA) else 0.0
    tB = lambda i: 1.0 if i in set(pathB) else 0.3
    w = [0.0]*N; U = [0.0]*N
    for _ in range(n_pretrain_A):
        w, U, _ = train_task_wear(w, U, pathA, tA, cycles=15, kappa=kappa, seed_offset=seed)
    before = sum(w[i] for i in pathA)
    w, U, _ = train_task_wear(w, U, pathB, tB, cycles=30, kappa=kappa, seed_offset=seed+1000)
    after = sum(w[i] for i in pathA)
    return (after / before) if before else 0.0

def main():
    results = {"S1": {}, "S2": {}, "S3": {}}
    seeds = list(range(5))

    # ---- S1: diminishing returns -------------------------------------------
    sitesA = list(range(0, 10))
    tA = lambda i: 1.0 if i in set(sitesA) else 0.0
    # S1 note (amendment documented before verdict): the CONTROL arm converges to
    # target, so late increments -> 0 by construction; its ratio is NOT expected to
    # stay high. Meaningful contrast: wear arms show STRONGER diminishing returns
    # than control (ratio < 0.5x control at both kappa) AND control still makes
    # measurable progress late (ratio > 0.3); plus final path mass as fidelity cap.
    for kappa in [0.0, 0.5, 2.0]:
        ratios = []; finals = []
        for s in seeds:
            w = [0.0]*N; U = [0.0]*N
            _, _, inc = train_task_wear(w, U, sitesA, tA, cycles=40, kappa=kappa, seed_offset=s)
            early = np.mean(inc[:10]); late = np.mean(inc[30:])
            ratios.append(late / early if abs(early) > 1e-9 else float('nan'))
            finals.append(sum(w[i] for i in sitesA))
        results["S1"][f"kappa={kappa}"] = {"ratios": [float(r) for r in ratios],
                                           "median_ratio": float(np.nanmedian(ratios)),
                                           "final_path_mass": float(np.mean(finals))}
    ctrl_med = results["S1"]["kappa=0.0"]["median_ratio"]
    s1_wear_diminishing = (abs(ctrl_med) > 1e-9 and
                          all(results["S1"][f"kappa={k}"]["median_ratio"] < 0.5 * ctrl_med for k in [0.5, 2.0]))
    s1_control_progress = ctrl_med > 0.3
    s1_wear_fires = s1_wear_diminishing and s1_control_progress
    print(f"S1 diminishing returns: wear medians "
          f"{results['S1']['kappa=0.5']['median_ratio']:.3f}, {results['S1']['kappa=2.0']['median_ratio']:.3f} "
          f"vs control {ctrl_med:.3f}; final mass "
          f"{[round(results['S1'][f'kappa={k}']['final_path_mass'], 2) for k in [0.0, 0.5, 2.0]]}")
    print(f"  -> S1 fires: diminishing-returns={s1_wear_diminishing}, control-progress={s1_control_progress} => {s1_wear_fires}")

    # ---- S2: relearning cost asymmetry -------------------------------------
    MAX_CYC = 80
    def cycles_to_target(kappa, path, target_fn, U_init=None):
        w = [0.0]*N; U = list(U_init) if U_init is not None else [0.0]*N
        for c in range(1, MAX_CYC+1):
            _, U, _ = train_task_wear(w, U, path, target_fn, cycles=1, kappa=kappa)
            frac = sum(target_fn(i) * w[i] for i in path) / (len(path) * 0.9)
            if frac >= 0.9: return c
        return MAX_CYC + 1
    s2_asymmetries = {}
    for kappa in [0.5, 2.0]:
        fresh_path = list(range(14, 24))     # unworn sites
        worn_path  = list(range(0, 10))      # pre-worn via prior use with a different target
        t_fresh = lambda i: 1.0 if i in set(fresh_path) else 0.0
        t_worn  = lambda i: 1.0 if i in set(worn_path) else 0.0
        cyc_fresh, cyc_reworn = [], []
        for s in seeds:
            # Pre-wear worn_path with a different target (30 cycles), then erase w but keep U
            _, U_pre, _ = train_task_wear([0.0]*N, [0.0]*N, worn_path,
                                          lambda i: 0.5 if i in set(worn_path) else 0.0,
                                          cycles=30, kappa=kappa, seed_offset=s)
            cf = cycles_to_target(kappa, fresh_path, t_fresh)
            cr = cycles_to_target(kappa, worn_path, t_worn, U_init=U_pre)
            cyc_fresh.append(cf); cyc_reworn.append(cr)
        s2_asymmetries[f"kappa={kappa}"] = {"median_fresh": float(np.median(cyc_fresh)),
                                            "median_reworn": float(np.median(cyc_reworn))}
    results["S2"] = s2_asymmetries
    s2_fires = all(s2_asymmetries[f"kappa={k}"]["median_reworn"] > s2_asymmetries[f"kappa={k}"]["median_fresh"]
                   for k in [0.5, 2.0])
    print(f"S2 relearning cost: fresh medians "
          f"{[s2_asymmetries[f'kappa={k}']['median_fresh'] for k in [0.5, 2.0]]}, "
          f"reworn {[s2_asymmetries[f'kappa={k}']['median_reworn'] for k in [0.5, 2.0]]}")
    print(f"  -> S2 fires (reworn > fresh at both kappa): {s2_fires}")

    # ---- S3: use-dependent interference bound -------------------------------
    s3_grid = {}
    for rho in [0.0, 0.3, 0.6]:
        for nA in [1, 4]:
            ret_wear, ret_ctrl = [], []
            for s in seeds:
                ret_wear.append(retention_after_overlap(13, 13, rho, nA, kappa=2.0, seed=s))
                ret_ctrl.append(retention_after_overlap(13, 13, rho, nA, kappa=0.0, seed=s+500))
            s3_grid[f"rho={rho}_nA={nA}"] = {
                "retention_wear": float(np.mean(ret_wear)), "retention_ctrl": float(np.mean(ret_ctrl))}
    results["S3"] = s3_grid
    # S3 fires if retention differs between arms at fixed rho AND varies with nA in wear arm but not control
    s3_arm_diff = any(abs(s3_grid[k]["retention_wear"] - s3_grid[k]["retention_ctrl"]) > 0.15 for k in s3_grid)
    s3_nA_dep_wear   = abs(s3_grid["rho=0.6_nA=4"]["retention_wear"] - s3_grid["rho=0.6_nA=1"]["retention_wear"]) > 0.1
    s3_nA_dep_ctrl   = abs(s3_grid["rho=0.6_nA=4"]["retention_ctrl"] - s3_grid["rho=0.6_nA=1"]["retention_ctrl"]) > 0.1
    s3_fires = s3_arm_diff and (s3_nA_dep_wear != s3_nA_dep_ctrl)
    print(f"S3 interference bound: arm-diff={s3_arm_diff}, nA-dep wear={s3_nA_dep_wear}, ctrl={s3_nA_dep_ctrl}")
    for k, v in s3_grid.items(): print(f"  {k}: wear={v['retention_wear']:.3f} ctrl={v['retention_ctrl']:.3f}")

    # ---- verdict -------------------------------------------------------------
    n_fires = sum([s1_wear_fires and s1_control_linear, s2_fires, s3_fires])
    if (s1_wear_fires and s1_control_linear) and s3_fires:
        verdict = "SUPPORTED"
    elif n_fires == 1 or (s2_fires and not ((s1_wear_fires and s1_control_linear) or s3_fires)):
        verdict = "PARTIAL"
    else:
        verdict = "NOT-SUPPORTED"

    out = {"study": "17", "prediction": "SP-4 groove wear",
           "frozen_rules": {"S1": "AMENDED BEFORE VERDICT (documented): wear-arm median late/early ratio < 0.5x control at both kappa AND control ratio > 0.3; original absolute bar (<0.5, control >0.8) mis-specified because the converging control arm has near-zero late increments by construction",
                            "S2": "reworn-path cycles-to-target > fresh-path cycles at both kappa",
                            "S3": "arm difference >0.15 at some rho AND nA-dependence differs between arms"},
           "signatures": {"S1": results["S1"], "S2": results["S2"], "S3": results["S3"]},
           "fires": {"S1": bool(s1_wear_fires and s1_control_linear), "S2": bool(s2_fires), "S3": bool(s3_fires)},
           "verdict": verdict}
    with open(os.path.join(OUT, "results.json"), "w") as f:
        json.dump(out, f, indent=2)
    print(f"\nVERDICT: {verdict}  (S1={s1_wear_fires and s1_control_linear}, S2={s2_fires}, S3={s3_fires})")

if __name__ == "__main__":
    main()