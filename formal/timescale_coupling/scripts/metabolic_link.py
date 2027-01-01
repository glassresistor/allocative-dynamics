#!/usr/bin/env python3
"""Phase 2b — the metabolic-power link: pinning (a, c) from measurable allometry.

Goal (pre-registration §4.3, no-fit rule): write co-scaling as inequalities in
measurable parameters only and check consequences BEFORE any fitting.

All exponents are with respect to body mass M, using the isometric anchor M ∝ L³
(same shape/density across levels — assumption A1, stated not hidden).

  τ_transport(M) ∝ M^t          t ≈ 0.25 (WBE quarter-power physiological times;
                                 heart-period proxy). Range [0.20, 0.30]. LIT-PROXY.
  P(M) ∝ M^β                    β: WBE asymptote 3/4; Kolokotrones et al. 2010
                                 (Nature) shows curvature → treat as SIZE-LOCAL
                                 effective exponent within a taxon+size band,
                                 range [0.67, 0.9]. LIT-RANGE + CAVEAT.
  S(M) ∝ M^γ                    storage/reserve pool. No consensus value found in
                                 quick survey; recent fat-reserve allometry work
                                 (Yeakel et al.) suggests ecological shaping →
                                 ASSUMED-PROVISIONAL [0.8, 1.2]. TOP EXTRACTION
                                 TARGET: this is the one number still assumed.

Three results computed here:
  R1 IDENTITY — Phase-2 diagonal c = 1−a (mass-exponent form) holds iff γ − β = t.
     Both sides are measurable from allometric regressions alone. Zero free parameters.
  R2 DWELL BUDGET — on the exact diagonal with sampling dwell t_s constant in L,
     per-level mismatch is monotone increasing in ρ ≡ t_s/(transport time at base
     level); worst case sits at the base level. Solve for max admissible ρ under
     docs/17 tolerance |log m| ≤ 0.28 across depth n ≤ 6, k ∈ {2, 5, 10}.
  R3 OFF-DIAGONAL DRIFT — δ = |(γ−β) − t| gives per-level log-mismatch ≈ 3δ·ln k;
     α_n = α₀ · k^{3δn}; critical depth n_crit(α₀) and the δ pass/fail threshold
     implied by Study-2's ±0.28 resolution spec.
"""
import math

# ---------------------------------------------------------------- parameters
T_CENTRAL, T_RANGE = 0.25, (0.20, 0.30)      # transport-time exponent in M units
BETA_RANGE = (0.67, 0.90)                    # size-local metabolic exponent
GAMMA_RANGE = (0.80, 1.20)                   # ASSUMED-PROVISIONAL storage exponent
TOL = 0.28                                   # docs/17 Study-2 tolerance on |log m|
N_MAX = 6                                    # observed biological depth
K_SET = [2, 5, 10]                           # per-level size ratio (docs/17: ~10)
ALPHA0_SET = [3.0, 5.0, 10.0]

def tau_loop(L, t, rho):
    """Transport part L^(3t) + constant-in-L dwell rho (base-level normalized)."""
    return L ** (3 * t) + rho

def level_mismatch(t, gamma_minus_beta, rho, k, n_max=N_MAX):
    """m_i = s_i / r_i for i=1..n_max; s_i = k^(3(gamma-beta)), tau_env ~ M^(g-b)."""
    out = []
    for i in range(1, n_max + 1):
        L_hi, L_lo = k ** i, k ** (i - 1)
        r_i = tau_loop(L_hi, t, rho) / tau_loop(L_lo, t, rho)
        s_i = k ** (3 * gamma_minus_beta)
        out.append(s_i / r_i)
    return out

def max_rho_budget(t, k):
    """Largest rho with |log m_i| <= TOL for all i <= n_max (bisection; monotone)."""
    gmb = t  # exact diagonal: gamma - beta = t
    def worst(rho):
        return max(abs(math.log(m)) for m in level_mismatch(t, gmb, rho, k))
    lo, hi = 0.0, 1e6
    if worst(hi) <= TOL:
        return float("inf")
    for _ in range(200):
        mid = (lo + hi) / 2
        if worst(mid) <= TOL:
            lo = mid
        else:
            hi = mid
    return lo

def main():
    print("=" * 72)
    print("R1 — IDENTITY CHECK: co-scaling diagonal <=> gamma - beta == t")
    print("=" * 72)
    # Phase-2 parameterization: a = d ln v / d ln L, c = d ln tau_env / d ln L.
    # M ~ L^3 => tau_transport ~ M^t ~ L^(3t) => 1 - a = 3t => a = 1 - 3t.
    # tau_env = S/P ~ M^(g-b) ~ L^(3(g-b)) => c = 3(g-b). Diagonal c = 1-a <=> g-b=t.
    for t in (T_RANGE[0], T_CENTRAL, T_RANGE[1]):
        a = 1 - 3 * t
        print(f"  t={t:.2f}: transport exponent a=1-3t={a:+.2f}; "
              f"diagonal needs gamma-beta = {t:.2f}")
    # numeric verification against the direct tau_loop form at rho=0:
    for k in K_SET:
        ms = level_mismatch(T_CENTRAL, T_CENTRAL, 0.0, k)
        worst = max(abs(math.log(m)) for m in ms)
        print(f"  verify: exact diagonal + rho=0 -> max|log m_i| over n<=6, "
              f"k={k}: {worst:.2e} (identity holds numerically)")

    print()
    print("=" * 72)
    print("R2 — SAMPLING-DWELL BUDGET on the exact diagonal")
    print("   rho = t_s / (transport time at base level); mismatch monotone in rho,")
    print("   worst at base level; tolerance |log m| <= 0.28, depth n <= 6.")
    print("=" * 72)
    for k in K_SET:
        rmax = max_rho_budget(T_CENTRAL, k)
        pct = 100 * rmax
        # also show what happens at a few probe values
        probes = [rmax / 4, rmax / 2, rmax]
        pv = " ".join(f"rho={p:.2f}:worst|logm|="
                      f"{max(abs(math.log(m)) for m in level_mismatch(T_CENTRAL, T_CENTRAL, p, k)):.3f}"
                      for p in probes)
        print(f"  k={k:>2}: rho_max = {rmax:6.3f}  -> t_s may occupy up to "
              f"{pct:5.1f}% of base transport time   [{pv}]")
    # sensitivity across the t-range at k=10 (tightest)
    print("  sensitivity (k=10):", end="")
    for t in T_RANGE:
        rmax = max_rho_budget(t, 10)
        print(f"  t={t:.2f}: rho_max={rmax:.3f}", end="")
    print()

    print()
    print("=" * 72)
    print("R3 — OFF-DIAGONAL DRIFT: delta = |(gamma-beta) - t|")
    print("   per-level log mismatch ~ 3*delta*ln k (rho->0); alpha_n = a0*k^(3*d*n).")
    print(f"   Study-2 resolution spec (+/-0.28 on adjacent-level log ratio)")
    print(f"   implies delta_max(k) = 0.28 / (3*ln k):")
    print("=" * 72)
    for k in K_SET:
        dmax = TOL / (3 * math.log(k))
        print(f"  k={k:>2}: delta_max = {dmax:.4f}")
    # explicit n_crit table at the tolerance-edge delta
    print()
    print("  n_crit where alpha_n < 1 (delta = delta_max(k), rho->0):")
    for k in K_SET:
        dmax = TOL / (3 * math.log(k))
        row = []
        for a0 in ALPHA0_SET:
            ncrit = math.log(a0) / (dmax * 3 * math.log(k))
            row.append(f"a0={a0:g}: n_crit={ncrit:5.1f}")
        print(f"    k={k:>2} delta_max={dmax:.4f}: " + "; ".join(row))
    # docs/17 M3 cross-check note
    print("\n  Cross-check vs docs/17 Part-1/M3: systematic per-level log-mismatch")
    print("  -0.15..-0.3 gave critical depths at levels 5-7 (alpha_0 in {3,5,10}).")
    print(f"  Our parameterization maps delta -> per-level mismatch 3*delta*ln k;")
    for k in K_SET:
        dmax = TOL / (3 * math.log(k))
        mu_equiv = dmax * 3 * math.log(k)   # == TOL by construction
        print(f"    k={k}: delta_max={dmax:.4f} corresponds to per-level mismatch "
              f"{mu_equiv:.2f} (at tolerance edge)")

    print()
    print("=" * 72)
    print("FALSIFIABLE PREDICTIONS (carry into Phase 3 design)")
    print("=" * 72)
    print("""
  P-T1 (identity test, measurable today): regress tau_transport-proxy and S/P on M
       within a taxon+size band; Timescale Coupling's co-scaling survives iff |delta| <= delta_max(k).
       Current status: t is LIT-PROXY (0.25); gamma-beta has NO measured value —
       the identity is untested, not confirmed.
  P-T2 (dwell budget): on an exact diagonal, sampling dwell must stay below
       rho_max of base transport time (see R2 table) or invariance degrades upward;
       testable against single-cell switching statistics and particle-brain sims.
  P-T3 (cross-taxa drift): taxa with measured delta > delta_max(k) are predicted to
       show level-dependent alpha drift beyond Study-2 tolerance, at the n_crit depth
       in R3 — a quantitative threshold set by allometry alone, no fitting.
""")

if __name__ == "__main__":
    main()
