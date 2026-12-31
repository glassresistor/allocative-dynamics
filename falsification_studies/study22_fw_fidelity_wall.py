#!/usr/bin/env python3
"""Study 22 — Freidlin-Wentzell quasipotential as the SCAD fidelity wall (Program B, docs/52).

PRE-REGISTRATION (frozen before execution; per docs/52 Program B and Study-13a discipline)
===========================================================================================
Question: the corpus's falsified claim "basin volume decreases monotonically with eta" (UNIT_HIERARCHY_PROOFS,
superseded note) was replaced by nothing. Freidlin-Wentzell large-deviation theory supplies the correct object:
for weak-noise dynamics near a stable state z*, escape statistics are governed by the QUASIPOTENTIAL V — a
well-defined variational quantity — with log exit times affine in V's barrier height. This study validates that
machinery on SCAD-type linearized fidelity dynamics, entirely in-sandbox:

  Model (frozen): e_{t+1} = M e_t + xi_t,  xi ~ N(0, sigma^2 I_2),  M = [[lam, -c], [c, mu]].
    * lam = 0.7, mu = 0.5 — contraction rates from the stability condition eta*mu_bnd < 2 - xi;
    * c = rotational coupling: the non-conservative component of Eval scoring against outcomes
      (no gradient exists for SCAD's loop — this is exactly the regime FW extensions now cover);
    * sigma = noise intensity playing the role of epsilon_floor / SNR.

  Quasipotential computation (frozen): weak-noise action minimization in discrete time. To move from grid node y
  to z requires noise xi = z - M*y, log-cost |z - My|^2 / (2 sigma^2). V(x) = shortest-path distance from the
  attractor {0} over the 8-neighborhood graph with these edge costs — Dijkstra-exact. This is the Freidlin-Wentzell
  quasipotential for linear-Gaussian weak noise, computed constructively.

  Gradient validation case (c = 0): M diagonal => V separable quadratic with s_x^2 = sigma^2/(1-lam^2),
    s_y^2 = sigma^2/(1-mu^2):  V_analytic(x,y) = x^2/(2 s_x^2) + y^2/(2 s_y^2). Exact ground truth.

  Non-conservative case (c > 0): no potential exists; report the asymmetry measure
    A(r) = max_theta V(r,theta) - min_theta V(r,theta) over sampled directions at r in {1, 2} — a number for
    "how non-gradient" the fidelity landscape is (descriptive, not pass/fail).

  Escape scaling law (the physics test): simulate trajectories from e_0 = 0 until |e| > B or T_max; mean first
    exit time tau(B, sigma). Weak-noise FW prediction: log tau ~= DeltaV_eff(B) + O(1), where
    DeltaV_eff(B) = min{ V(x) : |x| >= B } is the dominant escape barrier from the computed field.

Frozen validity gate (Study 8b/13a lesson applied up front): a config enters verdict aggregation only if its
barrier satisfies DeltaV_eff >= 3.0 — below that, exits are not rare events and FW asymptotics do not apply;
such configs are recorded as INVALID-INSTRUMENTATION points, never silently dropped or re-tuned.

Frozen config grid: c in {0.0, 0.3}; sigma in {0.5, 0.8}; basins B in {2.0, 2.75, 3.5}.
Trajectories per config: N = 150 (fixed seed; deterministic). T_max = 60000 steps — chosen so the
worst-case config stays under ~10 s for verify.sh regression wiring; trajectories that never exit
within T_max are recorded as non-exits and excluded from scaling fits (never silently dropped:
the count is reported per point).

Pre-registered verdict rules:
  * V-S22a (machinery validated on gradient case): max relative deviation of Dijkstra V from the analytic
    separable quadratic < 5% over all grid nodes with |V_analytic| >= 1, for every c=0 config -> PASS.
  * V-S22b (quasipotential predicts escape times — theorem-grade scaling law): across valid basins at fixed
    sigma and c, OLS slope of ln tau vs DeltaV_eff lies in [0.7, 1.4] AND R^2 >= 0.9 -> PASS; the barrier is
    predictive up to an O(1) prefactor, exactly as FW prescribes.
  * Either rule fails -> record INVALID-INSTRUMENTATION verbatim naming the failing axis; no re-tuning of frozen
    rules, thresholds, or configs in place (docs/35 discipline). Mixed outcomes recorded per-axis independently.

Determinism: fixed seeds, stdlib only (math/random/json/os), mirroring Studies 7b/20/21 — byte-reproducible so
it can be wired into scripts/verify.sh as a regression check.

Honest scope note: this validates the FW machinery on LINEARIZED fidelity dynamics — the same regime Theorems
I/III/tension already cover analytically. It does not claim to settle kappa_crit(alpha, epsilon_floor) semantics;
it supplies the large-deviation foundation those walls can now be stated against (docs/52 Program B).
"""

import json
import math
import os
import random
from collections import deque

SEED = 20261230
LAM, MU = 0.7, 0.5
C_VALUES = [0.0, 0.3]
SIGMA_VALUES = [0.5, 0.8]
BASINS = [2.0, 2.75, 3.5]
N_TRAJ = 150
T_MAX = 60_000
GRID_STEP = 0.25
GRID_HALF = 4.0            # nodes in [-4, 4]^2 -> 33x33 grid
BARRIER_GATE = 3.0         # rare-event validity gate on DeltaV_eff
REL_TOL_A1 = 0.05          # V-S22a relative deviation tolerance

RESULTS_DIR = os.path.join(os.path.dirname(__file__), "..", "results", "falsification",
                           "study22_fw_fidelity_wall")


def grid_nodes():
    n = int(round(2 * GRID_HALF / GRID_STEP)) + 1     # 33 per axis
    return [(i - (n - 1) // 2, j - (n - 1) // 2) for i in range(n) for j in range(n)]


def neighbors(idx_xy):
    """8-neighborhood indices within the grid."""
    n = int(round(2 * GRID_HALF / GRID_STEP)) + 1
    out = []
    for di in (-1, 0, 1):
        for dj in (-1, 0, 1):
            if di == 0 and dj == 0:
                continue
            i, j = idx_xy[0] + di, idx_xy[1] + dj
            if 0 <= i < n and 0 <= j < n:
                out.append((i, j))
    return out


def compute_quasipotential(c, sigma):
    """Dijkstra-exact weak-noise quasipotential V on the grid; returns dict keyed by (x, y) positions."""
    n = int(round(2 * GRID_HALF / GRID_STEP)) + 1
    pos_of = {}
    for i in range(n):
        for j in range(n):
            pos_of[(i, j)] = ((i - (n - 1) // 2) * GRID_STEP,
                              (j - (n - 1) // 2) * GRID_STEP)

    import heapq
    INF = float("inf")
    V = [INF] * (n * n)
    start_i = (n - 1) // 2
    start_j = (n - 1) // 2
    V[start_i * n + start_j] = 0.0
    pq = [(0.0, start_i, start_j)]
    inv_2sig2 = 1.0 / (2.0 * sigma * sigma)
    while pq:
        d, i, j = heapq.heappop(pq)
        if V[i * n + j] < d:
            continue
        x, y = pos_of[(i, j)]
        for di, dj in neighbors((i, j)):
            nx_, ny_ = pos_of[(di, dj)]
            # deterministic drift from (x,y) to target (nx_,ny_) requires noise xi = z - M*(x,y)
            mx = LAM * x - c * y
            my = c * x + MU * y
            dxz, dyz = nx_ - mx, ny_ - my
            w = inv_2sig2 * (dxz * dxz + dyz * dyz)
            nd = d + w
            k = di * n + dj
            if nd < V[k]:
                V[k] = nd
                heapq.heappush(pq, (nd, di, dj))
    return {pos_of[(i, j)]: V[i * n + j] for i in range(n) for j in range(n)}


def analytic_V(c_unused, sigma, x, y):
    sx2 = sigma * sigma / (1.0 - LAM * LAM)
    sy2 = sigma * sigma / (1.0 - MU * MU)
    return x * x / (2 * sx2) + y * y / (2 * sy2)


def a1_check(V, sigma):
    """V-S22a: max relative deviation vs analytic quadratic where |V_analytic| >= 1."""
    worst = 0.0
    n_pts = 0
    for (x, y), v in V.items():
        va = analytic_V(0.0, sigma, x, y)
        if abs(va) >= 1.0 and math.isfinite(v):
            rel = abs(v - va) / max(abs(va), 1e-9)
            worst = max(worst, rel)
            n_pts += 1
    return {"max_rel_dev": worst, "n_points_compared": n_pts, "pass": worst < REL_TOL_A1}


def asymmetry(V_by_pos):
    """A(r) = max - min of V over sampled directions at radius r — the non-conservativeness number.
    Directions are snapped to nearest grid nodes; needs >= 36 finite samples per circle."""
    xs = sorted(set(p[0] for p in V_by_pos))
    ys = sorted(set(p[1] for p in V_by_pos))

    def nearest(xq, yq):
        i = min(range(len(xs)), key=lambda k: abs(xs[k] - xq))
        j = min(range(len(ys)), key=lambda k: abs(ys[k] - yq))
        return (xs[i], ys[j])

    out = {}
    for r in (1.0, 2.0):
        vals = []
        for t in range(72):
            th = 2 * math.pi * t / 72
            p = nearest(r * math.cos(th), r * math.sin(th))
            if math.isfinite(V_by_pos[p]):
                vals.append(V_by_pos[p])
        out[str(r)] = (max(vals) - min(vals)) if len(vals) >= 36 else None
    return out


def simulate_exit(c, sigma, B, rng):
    """Mean first exit time from |e| <= B starting at origin; returns (tau, n_exited)."""
    mx_sign = c
    taus = []
    n_exited = 0
    for _ in range(N_TRAJ):
        x = y = 0.0
        t = 0
        while t < T_MAX:
            xi1 = rng.gauss(0.0, sigma)
            xi2 = rng.gauss(0.0, sigma)
            nx_ = LAM * x - c * y + xi1
            ny_ = c * x + MU * y + xi2
            x, y = nx_, ny_
            t += 1
            if math.hypot(x, y) > B:
                taus.append(t)
                n_exited += 1
                break
    tau = sum(taus) / len(taus) if taus else float("inf")
    return tau, n_exited


def deltaV_eff(V_by_pos, B):
    """min{ V(x) : |x| >= B } over grid nodes — dominant escape barrier."""
    best = float("inf")
    for (x, y), v in V_by_pos.items():
        if math.hypot(x, y) >= B and math.isfinite(v):
            best = min(best, v)
    return best


def ols(xs, ys):
    n = len(xs)
    mx = sum(xs) / n
    my = sum(ys) / n
    sxx = sum((x - mx) ** 2 for x in xs)
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    if abs(sxx) < 1e-12:
        return None, None, None
    slope = sxy / sxx
    intercept = my - slope * mx
    ss_res = sum((y - (slope * x + intercept)) ** 2 for x, y in zip(xs, ys))
    ss_tot = sum((y - my) ** 2 for y in ys)
    r2 = 1.0 - ss_res / ss_tot if abs(ss_tot) > 1e-12 else None
    return slope, intercept, r2


def main():
    rng = random.Random(SEED)
    rows_a1 = []
    rows_c1 = {}
    asym_rows = []

    for c in C_VALUES:
        for sigma in SIGMA_VALUES:
            V = compute_quasipotential(c, sigma)
            if c == 0.0:
                chk = a1_check(V, sigma)
                rows_a1.append({"sigma": sigma, **chk})
            else:
                asym_rows.append({"c": c, "sigma": sigma, "A_r": asymmetry(V)})
            # escape scaling per basin (valid gate applied inside)
            pts = []
            for B in BASINS:
                dV = deltaV_eff(V, B)
                tau, n_ex = simulate_exit(c, sigma, B, rng)
                finite_tau = math.isfinite(tau) and tau > 0
                valid = dV >= BARRIER_GATE and finite_tau
                pts.append({"B": B, "deltaV_eff": dV,
                            "tau_mean": tau if finite_tau else None,
                            "n_exited_of_n": n_ex, "valid_for_verdict": valid})
            rows_c1[f"c{c}_sigma{sigma}"] = {"points": pts}

    # V-S22b aggregation per (c>0? or both) — frozen: aggregate over ALL configs with valid points,
    # pooling ln tau vs DeltaV_eff; also report per-config slopes descriptively.
    all_pts = []
    per_config_slopes = {}
    for key, row in rows_c1.items():
        xs, ys = [], []
        for p in row["points"]:
            if p["valid_for_verdict"] and p["tau_mean"] is not None:
                xs.append(p["deltaV_eff"])
                ys.append(math.log(p["tau_mean"]))
                all_pts.append((key, p))
        slope, intercept, r2 = ols(xs, ys) if len(xs) >= 3 else (None, None, None)
        per_config_slopes[key] = {"n_valid": len(xs), "slope": slope, "intercept": intercept, "r2": r2}

    pooled_slope, pooled_intercept, pooled_r2 = ols([p["deltaV_eff"] for _, p in all_pts],
                                                    [math.log(p["tau_mean"]) for _, p in all_pts]) \
        if len(all_pts) >= 3 else (None, None, None)

    v_s22a = all(r["pass"] for r in rows_a1) and len(rows_a1) > 0
    band_ok = pooled_slope is not None and 0.7 <= pooled_slope <= 1.4
    r2_ok = pooled_r2 is not None and pooled_r2 >= 0.9
    v_s22b = band_ok and r2_ok

    verdict_parts = []
    if not v_s22a:
        verdict_parts.append("V-S22a FAILED")
    if not v_s22b:
        verdict_parts.append("V-S22b FAILED (slope in [0.7,1.4]: %s; R2>=0.9: %s)" % (band_ok, r2_ok))
    verdict = "SUPPORTED" if not verdict_parts else "INVALID-INSTRUMENTATION — " + "; ".join(verdict_parts)

    summary = {
        "study": "study22_fw_fidelity_wall",
        "type": "FORMAL-MACHINERY-VALIDATION (Program B, docs/52)",
        "model": {"lam": LAM, "mu": MU, "c_grid": C_VALUES, "sigma_grid": SIGMA_VALUES,
                  "basins": BASINS, "n_traj": N_TRAJ, "t_max": T_MAX},
        "validity_gate_deltaV_eff_min": BARRIER_GATE,
        "verdict_rules": {"V-S22a": v_s22a, "V-S22b": v_s22b},
        "pooled_slope_ln_tau_vs_dV": pooled_slope,
        "pooled_r2": pooled_r2,
        "per_config_slopes": per_config_slopes,
        "verdict": verdict,
        "empirical_weight": "model-scale formal validation; no biology enters",
    }

    os.makedirs(RESULTS_DIR, exist_ok=True)
    with open(os.path.join(RESULTS_DIR, "results.json"), "w") as f:
        json.dump({"summary": summary, "a1_checks": rows_a1, "asymmetry": asym_rows,
                   "escape_points": rows_c1}, f, indent=1)

    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main()
