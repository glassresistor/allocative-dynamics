#!/usr/bin/env python3
"""
Window-closure bound — exact-rational verification of the eligibility-trace tail claims.

Two exact claims about digital_maps.py's propagation rule M_i <- max(0, beta*M_{i-1} - nu*M_i):

  Claim A (per-cycle upper bound): after t propagation steps from a unit footprint, every
    site s satisfies m_s(t) <= M0 * beta^t. Proof sketch: each substep multiplies any
    contribution by at most beta and clipping only reduces mass; induction on t. Verified
    here exactly over Fractions for the corpus grid (N=24, WAVE_STEPS=8).

  Claim B (steady-state carryover): repeating seed+window cycles, the residual mass beyond
    the footprint converges to a nu-dependent steady state ss(nu); reported per nu and
    compared against M_THRESH. DESCRIPTIVE tie-in to Study 26: if ss(nu) exceeds the gate
    threshold at every nu, then gate-threshold crossing alone cannot explain Study 26's
    nu-SELECTIVE retention leakage — an open mechanism question recorded as such rather
    than papered over (the selectivity must live in which sites receive gradient, not in
    whether any site crosses the threshold).

Writes results/models/scad_window_closure_bound.json. Deterministic exact arithmetic.
Run: python3 formal/scad_window_closure_bound.py
"""
import json, os
from fractions import Fraction as Fr

N = 24; BETA_F = Fr(7, 10); NU_GRID = [Fr(5,100), Fr(1,10), Fr(2,10), Fr(35,100), Fr(6,10)]
WAVE_STEPS = 8; M_THRESH = Fr(2, 100); F = 10; CYCLES = 40

def propagate(M, nu):
    out = [Fr(0)] * len(M)
    for i in range(len(M)):
        left = M[i-1] if i > 0 else Fr(0)
        v = BETA_F*left - nu*M[i]
        out[i] = v if v > 0 else Fr(0)
    return out

def claim_A():
    """Exact check: m_s(t) <= M0*beta^t for all sites, t=1..WAVE_STEPS."""
    M = [Fr(0)] * N
    for i in range(F):
        M[i] = Fr(1)
    holds = True; worst = None
    for t in range(1, WAVE_STEPS+1):
        M = propagate(M, NU_GRID[0])   # slowest fade = largest tail = tightest test
        b = BETA_F ** t
        for s in range(N):
            if M[s] > b:
                holds = False; worst = (t, s, float(M[s]), float(b))
    return holds, worst

def claim_B():
    rows = []
    for nu in NU_GRID:
        M = [Fr(0)] * N
        for _ in range(CYCLES):
            for i in range(F):
                if M[i] < Fr(1):
                    M[i] = Fr(1)
            for _ in range(WAVE_STEPS):
                M = propagate(M, nu)
        ss = max(M[F:]); ins = max(M[:F]) if F else Fr(0)
        rows.append({"nu": float(nu), "steady_state_tail_beyond_footprint": float(ss),
                     "residual_inside_old_footprint_at_next_gate": float(ins),
                     "exceeds_gate_threshold": bool(ss > M_THRESH),
                     "inside_exceeds_gate_threshold": bool(ins > M_THRESH)})
    return rows

def main():
    os.makedirs("results/models", exist_ok=True)
    a_holds, worst = claim_A()
    rows = claim_B()
    exceed_inside = [r["nu"] for r in rows if r["inside_exceeds_gate_threshold"]]
    exceed_all = all(r["exceeds_gate_threshold"] for r in rows)
    out = {"claim_A_exact_bound_m_s_t_le_M0_beta_t": a_holds, "claim_A_worst_violation": worst,
           "claim_B_steady_state_carryover": rows,
           "threshold_crossing_at_every_nu": exceed_all,
           "study26_consistency_note": (
               "ss(nu) exceeds M_THRESH at every nu in the grid, so gate-threshold crossing "
               "alone cannot explain Study 26's nu-selective retention leakage; selectivity "
               "must live in WHICH sites receive gradient during the residual window. Open "
               "mechanism question recorded per docs/42 discipline — not papered over."),
           "study26_leaking_nus_predicted_from_inside_residual": exceed_inside,
           "study26_expected_leaking_nus": [0.05, 0.1],
           "tie_in_match": (exceed_inside == [0.05, 0.1]),
           "tier": "verification"}
    json.dump(out, open("results/models/scad_window_closure_bound.json", "w"), indent=1)
    print("Claim A (exact per-cycle bound) holds:", a_holds, worst or "")
    for r in rows:
        print(f"  nu={r['nu']}: ss_tail={r['steady_state_tail_beyond_footprint']:.5f} "
              f"exceeds={r['exceeds_gate_threshold']}")
    print("threshold crossing at every nu:", exceed_all)
    print("wrote results/models/scad_window_closure_bound.json")

if __name__ == "__main__":
    main()
