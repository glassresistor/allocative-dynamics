#!/usr/bin/env python3
"""Phase-2 minimal co-scaling check (sketch, NOT a derivation yet).

Question: does co-scaling of transport and environmental renewal *force* m_i ≈ 1
within docs/17 tolerance over observed depth ranges — or merely permit it at chosen
parameter points?

Minimal model (measurable parameters only):
    tau_loop(L) = 2L / v(L) + t_s          with v(L) ~ L^a   (transport exponent)
    tau_env(L)  ~ L^c                       (renewal/turnover exponent)
    Per level: r_i = tau_loop(kL)/tau_loop(L), s_i = k^c, m_i = s_i / r_i.

No new constants beyond a, c, t_s/L0 and the base alpha_0. Classification per (a,c):
  FORCED   — max|log m| <= TOL for ALL depth ranges n<=N_MAX and all admissible
             sub-choices of rho = t_s/(2L/v) in [rho_min, rho_max]
  PERMITTED— some admissible choice passes; others fail
  FAILED   — no admissible choice passes anywhere in the depth range
TOL = 0.28 (docs/17 Study-2 M1 tolerance on per-level log-ratio error).
"""
import math

TOL = 0.28                 # docs/17 / Study 2: |log m| <= 0.28 for W1 <5% at alpha_0=5
N_MAX = 6                  # observed biological depth (docs/46 WS-B plans)
RHO_GRID = [i / 20 for i in range(0, 41)]   # t_s/(2L/v) in [0, 2]

def tau_loop(L, a, rho):
    """rho := t_s / (2 L^1 / v_scale); with v ~ L^a absorbed into the scale."""
    return (2 * L + rho * L)      # units of L; constants cancel in ratios only if
                                   # we fix tau_loop(L0)=const -> use relative form
def rel_tau_loop(L, a, rho):
    """tau_loop normalized so that at L=1 it equals 1: (2L/v + t_s)/(2+v-normalized).
    v ~ L^a means transport time 2L/v ~ L^(1-a); sampling dwell constant in L."""
    transport = L ** (1 - a)
    return (transport + rho) / (1 + rho)   # rho anchored at base level

def classify(a, c):
    worst_pass = None
    for rho in RHO_GRID:
        ok_all_depths = True
        max_logm = 0.0
        for n in range(1, N_MAX + 1):
            Lk = 2.0 ** n                     # k=2 per level (conservative small k)
            r_i = rel_tau_loop(Lk, a, rho) / rel_tau_loop(1.0, a, rho)
            s_i = Lk ** c
            logm = abs(math.log(s_i / r_i))
            max_logm = max(max_logm, logm)
            if logm > TOL:
                ok_all_depths = False
        if worst_pass is None or max_logm < worst_pass[0]:
            worst_pass = (max_logm, rho, ok_all_depths)
    best_max, best_rho, passes = worst_pass
    if passes and all(abs(math.log((2.0 ** n) ** c / (rel_tau_loop(2.0**n, a, rr) /
                          rel_tau_loop(1.0, a, rr)))) <= TOL
                      for n in range(1, N_MAX+1)
                      for rr in RHO_GRID):
        return "FORCED", best_max, best_rho
    if passes:
        return "PERMITTED", best_max, best_rho
    return "FAILED", best_max, None

def main():
    print(f"TOL={TOL} (docs/17 M1), N_MAX={N_MAX}, k=2 per level")
    counts = {"FORCED": 0, "PERMITTED": 0, "FAILED": 0}
    forced_cells, permitted_cells = [], []
    print(f"{'a':>5} {'c':>4}   verdict        best max|log m|   rho*")
    for a in [i / 10 for i in range(-20, 31)]:       # v ~ L^a, a in [-2, 3]
        row = []
        for c in [0.0, 0.5, 1.0, 1.5, 2.0, 2.75, 3.0]:
            verdict, best_max, rho = classify(a, c)
            counts[verdict] += 1
            sym = {"FORCED": "F", "PERMITTED": "P", "FAILED": "X"}[verdict]
            row.append(f"{sym}({best_max:.2f})")
            if verdict == "FORCED":
                forced_cells.append((a, c))
            elif verdict == "PERMITTED":
                permitted_cells.append((a, c, best_max, rho))
        print(f"{a:>5.1f}   " + " ".join(row))
    print("\ncolumns: c =", [0.0, 0.5, 1.0, 1.5, 2.0, 2.75, 3.0])
    print("legend: F=FORCED (all rho pass), P=PERMITTED (some rho pass), X=FAILED")
    print("counts:", counts)
    print("FORCED cells (a, c):", forced_cells)
    if permitted_cells:
        pm = sorted(permitted_cells, key=lambda t: t[2])[:8]
        print("best PERMITTED cells (a, c, max|log m|, rho*):")
        for t in pm:
            print(f"  a={t[0]:+.1f} c={t[1]:.2f} max|logm|={t[2]:.3f} rho*={t[3]}")

if __name__ == "__main__":
    main()
