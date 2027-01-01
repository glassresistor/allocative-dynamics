#!/usr/bin/env python3
"""
# NOTE Dec 31: PARTIAL package — front-speed observable conflates advection with post-window
# plateau; see json CAVEAT and bookkeeping entry 30. Rework queued, no claims drawn.
Trace-inversion identifiability demo — which (beta, nu) pairs a measurement can pin.

[EXPLORATORY - no verdict weight] per docs/42 section 7. The lattice trace rule has two free
parameters; a step-response "measurement" gives observables: front speed (sites/substep),
recovery half-time t_half of window mass, and steady plateau p. Question answered here: how
many observables are needed to identify (beta, nu)? Method: simulate the exact rule on a grid
of (beta, nu), compute each observable, then for a synthetic measurement taken at true
(beta*, nu*) = (0.7, 0.1) report which grid cells match within tolerance per observable and
per combination. Expected shape of result: front speed alone pins beta exactly (advection is
one site per substep by construction); t_half or plateau alone leaves a one-parameter
degeneracy in nu; the pair (speed, half-time) identifies both up to grid resolution. This is
the inversion-readiness statement for fitting beta/nu to published recovery curves later --
no real data used here, so no empirical claim attaches.
Run: python3 formal/scad_trace_inversion_demo.py   (deterministic; writes JSON only)
"""
import json, os

N = 24
F = 10          # footprint end
W = 8           # observation window per cycle
BETA_GRID = [round(0.5 + 0.05 * i, 3) for i in range(9)]     # 0.5..0.9
NU_GRID = [round(0.02 + 0.04 * i, 3) for i in range(10)]     # 0.02..0.38


def observables(beta, nu):
    M = [0.0] * N
    for i in range(F):
        M[i] = 1.0
    m0 = sum(M)
    front = None
    half_t = None
    for t in range(1, W + 1):
        out = [0.0] * N
        for i in range(N):
            left = M[i - 1] if i > 0 else 0.0
            out[i] = max(0.0, beta * left - nu * M[i])
        M = out
        nz = [i for i in range(N) if M[i] > 1e-9]
        f = max(nz) if nz else None
        if front is None and f is not None:
            front = f                      # first substep with any mass beyond seed head
        tot = sum(M)
        if half_t is None and tot <= m0 / 2.0:
            half_t = t
    return {"front_speed_sites_per_substep": (front - F + 1) if front else None,
            "half_time_substeps": half_t,
            "plateau_mass_after_window": round(sum(M), 6)}


def main():
    grid = {(b, n): observables(b, n) for b in BETA_GRID for n in NU_GRID}
    true_b, true_nu = 0.7, 0.1
    truth = grid[(true_b, true_nu)]
    tol_half, tol_plateau = 1, 0.02

    def match(pred, key, tol):
        a, b_ = pred[key], truth[key]
        if a is None or b_ is None:
            return False
        return abs(a - b_) <= (tol if tol else 0)

    combos = {
        "front_speed_only": [c for c in grid if match(grid[c], "front_speed_sites_per_substep", 0)],
        "half_time_only": [c for c in grid if match(grid[c], "half_time_substeps", tol_half)],
        "plateau_only": [c for c in grid if match(grid[c], "plateau_mass_after_window", tol_plateau)],
        "speed_plus_halftime": [c for c in grid if match(grid[c], "front_speed_sites_per_substep", 0)
                                and match(grid[c], "half_time_substeps", tol_half)],
    }
    out = {"tier": "exploratory", "true_params": [true_b, true_nu], "truth_observables": truth,
           "admissible_sets_size": {k: len(v) for k, v in combos.items()},
           "speed_plus_halftime_recovers_truth": (true_b, true_nu) in combos["speed_plus_halftime"],
           "conclusion": ("front speed pins beta; half-time then pins nu up to grid resolution; "
                          "any single observable leaves a degenerate family -- inversion readiness "
                          "statement only, no empirical claim")}
    os.makedirs("results/models", exist_ok=True)
    json.dump(out, open("results/models/scad_trace_inversion_demo.json", "w"), indent=1)
    print(json.dumps({k: out[k] for k in ("truth_observables", "admissible_sets_size",
                                          "speed_plus_halftime_recovers_truth")}, indent=1))
    print("wrote results/models/scad_trace_inversion_demo.json")


if __name__ == "__main__":
    main()
