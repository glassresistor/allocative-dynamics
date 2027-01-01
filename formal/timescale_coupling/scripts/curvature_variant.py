#!/usr/bin/env python3
"""Exploration — curvature-aware local identity test + alternative coupling laws.

Motivation (Phase 2c): Kolokotrones et al. 2010 shows mass-metabolic-rate scaling
has CONVEX curvature — beta is not a pure power law, so the global verdict
(FAIL at central values) may be an artifact of pairing a global gamma with an
asymptotic beta. If beta_local within mammals sits in the UPPER part of the
flagged range [0.67, 0.9], the identity could pass locally.

This script computes, per k:
  A. The admissible beta window given gamma=1.195 (LIT) and t in [0.20, 0.30]:
     which beta values satisfy |gamma - beta - t| <= delta_max(k) across the
     whole flagged t-range (robust window = intersection over worst-case corners).
  B. Whether that window overlaps the flagged range width — i.e., is a local
     curvature rescue viable, or does it require extrapolating beyond evidence?
  C. Surface-limited small-size branch check: beta -> 2/3 gives what delta?
  D. Two alternative coupling-law sketches printed as falsifiable hypotheses.
"""
import math

GAMMA = 1.195            # LIT (Lindstedt & Boyce 1985; Yeakel et al. 2026)
T_RANGE = (0.20, 0.30)   # LIT-PROXY
BETA_FLAGGED = (0.67, 0.90)
K_SET = [2, 5, 10]

def delta_max(k):
    return 0.28 / (3 * math.log(k))

def beta_window(k):
    """beta values satisfying |gamma - beta - t| <= delta_max for ALL t in T_RANGE.
    Worst-case corners: t_lo and t_hi give the two bounding constraints; robust
    window = intersection."""
    dm = delta_max(k)
    # For each t the admissible set is beta in [g-t-dm, g-t+dm]; as t grows the
    # interval shifts down. Intersection over t in [t_lo, t_hi]:
    #   lower = max_t (g - t - dm) = g - t_lo - dm  (tightest at smallest t)
    #   upper = min_t (g - t + dm) = g - t_hi + dm  (tightest at largest t)
    # The window is EMPTY when upper < lower — no beta survives the full flagged
    # t-range. Emptiness is a result, not an error; main() reports it explicitly.
    lo_i = GAMMA - T_RANGE[0] - dm
    hi_i = GAMMA - T_RANGE[1] + dm
    return (lo_i, hi_i), dm

def main():
    print("=" * 74)
    print("A/B — Admissible beta window per k (robust over t in [0.20, 0.30])")
    print(f"gamma = {GAMMA} LIT; flagged beta range {BETA_FLAGGED}")
    print("=" * 74)
    for k in K_SET:
        (lo, hi), dm = beta_window(k)
        if hi < lo:
            print(f"  k={k:>2}: delta_max={dm:.4f} | robust window EMPTY "
                  f"(would-be [{lo:.3f}, {hi:.3f}], upper<lower) — no beta survives "
                  f"the full flagged t-range at this k")
            continue
        overlap_lo = max(lo, BETA_FLAGGED[0])
        overlap_hi = min(hi, BETA_FLAGGED[1])
        width = max(0.0, overlap_hi - overlap_lo)
        verdict = "OVERLAP" if width > 0 else "DISJOINT"
        print(f"  k={k:>2}: delta_max={dm:.4f} | beta window [{lo:.3f}, {hi:.3f}] "
              f"(width {hi - lo:.3f}) | overlap with flagged range: width="
              f"{width:.3f} -> {verdict}")

    print()
    print("=" * 74)
    print("C — Surface-limited small-size branch (beta = 2/3)")
    print("=" * 74)
    b_sl = 2 / 3
    for t in T_RANGE:
        d = abs(GAMMA - b_sl - t)
        row = " | ".join(f"k={k}: {'PASS' if d <= delta_max(k) else 'FAIL'}"
                         f" (d/dmax={d / delta_max(k):.1f})" for k in K_SET)
        print(f"  t={t:.2f}: delta={d:.3f} -> {row}")
    print("  Reading: surface-limited metabolism makes the identity FAIL harder at")
    print("  every k — consistent with Phase 2c R-A (tau_env != S/P below organism")
    print("  scale), not with a rescue via small-size allometry.")

    print()
    print("=" * 74)
    print("D — Alternative coupling-law sketches (hypotheses, flagged ASSUMED)")
    print("=" * 74)
    print("""
  H-alt1 POWER-CONSTRAINED LOOP RATE:
     If cycle rate is bounded by available power: tau_loop >= E_cycle/(phi*P),
     then in mass units t = -beta < 0 — SIGN-MISMATCH with the observed
     quarter-POWER positive transport times (heart period ~ M^+1/4).
     Falsifier if adopted: requires E_cycle itself to scale as M^(beta+t)...
     Status: sketch only; no computation attempted because the sign conflict
     is already visible. Recorded so future rounds don't re-derive it blind.

  H-alt2 SEASONALITY-AS-TAU_ENV (Phase 2c R-A operationalization):
     If tau_env ~ resource phenology, roughly SIZE-INVARIANT across mammals
     (c_alt ~ 0), then the diagonal c = 1-a requires a=1 i.e. t=0 — which
     contradicts measured quarter-power timescales directly.
     Consequence: under H-alt2 the co-scaling mechanism CANNOT explain organism-
     level nesting via allometry at all; nesting quality would have to come from
     something else (e.g., docs/48's wave-based decoupling, SP-3 in docs/45).
     Falsifier: any measured c_alt != 0 within a taxon+size band.
     Status: hypothesis-level; the Phase-3 design already routes this as branch
     R-A (tau_env measurement decides), so no separate test needed here.
""")

if __name__ == "__main__":
    main()
