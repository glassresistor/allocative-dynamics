#!/usr/bin/env python3
"""Phase 2c — first data verdict on the co-scaling identity, using MEASURED gamma.

What changed since Phase 2b: gamma (storage exponent) is no longer purely assumed
for mammals. Measured value:

    gamma = 1.195 +/- 0.025   (mammalian fat-mass allometry M_f ~ M^gamma)
      Source: Lindstedt & Boyce 1985, the most commonly accepted exponent;
      re-confirmed unchanged after adding marine mammals + recent terrestrial
      data spanning shrews to blue whales (Yeakel et al. 2026, Am Nat 208(5),
      "An Origin for the Allometric Scaling of Mammalian Fat Reflects Populations
      Living on the Edge" — seven published datasets, 57 families, seven orders
      of magnitude). Flag: LIT.

    Mechanistic origin per Yeakel et al.: superlinearity is an inevitable
    consequence of foraging in resource-limited environments (37% daily energetic
    surplus above maintenance, independent of body size) — i.e., an ECOLOGICAL
    imprint of scarcity, not purely metabolic design. Flagged because it matters:
    if gamma tracks ecological scarcity rather than physiology, its operational
    meaning for tau_env is questionable at organism level (see verdict below).

Verdict computed here: delta = |gamma - beta - t| against the Study-2-derived
thresholds delta_max(k) from Phase 2b R3.

Honesty constraints (pre-registration §4.3, no-fit rule):
  * beta is NOT pinned by this round of searches — Kolokotrones et al. 2010 shows
    convex curvature in mass-metabolic-rate scaling (not a pure power law), so we
    keep the flagged range [0.67, 0.9] and report verdicts across it rather than
    quoting one number from memory.
  * t keeps its LIT-PROXY range [0.20, 0.30].
  * Uncertainty propagated by Monte Carlo over uniform ranges (fixed seed).
"""
import math, random

SEED = 20261230
N_MC = 20000

GAMMA_CENTRAL, GAMMA_SIGMA = 1.195, 0.025     # LIT (Lindstedt & Boyce 1985; Yeakel et al. 2026)
BETA_RANGE = (0.67, 0.90)                     # flagged range; curvature caveat (Kolokotrones 2010)
T_RANGE = (0.20, 0.30)                        # LIT-PROXY (WBE quarter-power family)
K_SET = [2, 5, 10]
ALPHA0_SET = [3.0, 5.0, 10.0]

def delta_max(k):
    """Study-2 tolerance (+/-0.28 on adjacent-level log ratio) -> max admissible
    identity mismatch delta (Phase 2b R3)."""
    return 0.28 / (3 * math.log(k))

def n_crit(delta, k, alpha0):
    """Depth at which alpha_n < 1 under per-level drift 3*delta*ln k."""
    if delta <= 1e-12:
        return float("inf")
    return math.log(alpha0) / (3 * delta * math.log(k))

def main():
    rng = random.Random(SEED)

    print("=" * 74)
    print(f"GAMMA EXTRACTION VERDICT — mammalian fat-reserve operationalization")
    print(f"gamma = {GAMMA_CENTRAL} +/- {GAMMA_SIGMA} (LIT); beta in {BETA_RANGE}; t in {T_RANGE}")
    print("=" * 74)

    # --- central deterministic readout -------------------------------------
    for k in K_SET:
        dm = delta_max(k)
        dc = abs(GAMMA_CENTRAL - 0.75 - 0.25)   # central beta=3/4, t=1/4
        verdict = "PASS" if dc <= dm else ("MARGINAL" if dc <= 2 * dm else "FAIL")
        print(f"  k={k:>2}: delta_max={dm:.4f} | central delta={dc:.3f} -> {verdict}"
              f" | n_crit(a0=5) at this delta: {n_crit(dc, k, 5.0):.1f} levels")

    # --- Monte Carlo over flagged ranges ------------------------------------
    print()
    print("=" * 74)
    print(f"Monte Carlo (N={N_MC}, uniform beta/t, normal gamma) — fraction of draws")
    print("passing delta <= delta_max(k), and median n_crit(a0=5):")
    print("=" * 74)
    stats = {k: [0, []] for k in K_SET}
    for _ in range(N_MC):
        g = rng.gauss(GAMMA_CENTRAL, GAMMA_SIGMA)
        b = BETA_RANGE[0] + (BETA_RANGE[1] - BETA_RANGE[0]) * rng.random()
        t = T_RANGE[0] + (T_RANGE[1] - T_RANGE[0]) * rng.random()
        d = abs(g - b - t)
        for k in K_SET:
            dm = delta_max(k)
            if d <= dm:
                stats[k][0] += 1
            stats[k][1].append(n_crit(d, k, 5.0))
    for k in K_SET:
        frac = stats[k][0] / N_MC
        med = sorted(stats[k][1])[N_MC // 2]
        print(f"  k={k:>2}: P(pass) = {frac:6.3f} | median n_crit(a0=5) = "
              f"{med if med != float('inf') else 'inf':>8}")

    # --- corner analysis (worst/best admissible combinations) ---------------
    print()
    corners = [
        ("best case for identity", GAMMA_CENTRAL - GAMMA_SIGMA, BETA_RANGE[1], T_RANGE[1]),
        ("central",                GAMMA_CENTRAL,               0.75,            0.25),
        ("worst admissible",       GAMMA_CENTRAL + GAMMA_SIGMA, BETA_RANGE[0],    T_RANGE[0]),
    ]
    print("Corner analysis (delta vs delta_max):")
    for name, g, b, t in corners:
        d = abs(g - b - t)
        row = " | ".join(f"k={k}: {'PASS' if d <= delta_max(k) else 'FAIL'}"
                         f" (d/dmax={d / delta_max(k):.2f})" for k in K_SET)
        print(f"  {name:<20} g={g:.3f} b={b:.2f} t={t:.2f} -> delta={d:.3f}: {row}")

    print()
    print("=" * 74)
    print("VERDICT (honest reading, no overclaim):")
    print("""
  Under the S/P operationalization of tau_env and mammalian fat allometry,
  the co-scaling identity gamma - beta = t FAILS at central values:
  delta ~ 0.195 exceeds delta_max for every k in {2, 5, 10} (worst case is
  only marginal). Two readings follow, both recorded per status discipline:

  R-A: tau_env != S/P at organism level. Fasting endurance (S/P) measures an
       INTERNAL buffer against starvation; 'environment renewal' for an organism
       plausibly means resource phenology / seasonality — external timescales not
       derivable from storage allometry. Yeakel et al.'s own mechanism (fat scales
       with FORAGING SCARCITY, a 37% surplus independent of size) supports reading
       gamma as an ecological imprint rather than a physiological clock.
       => The identity is untested under this operationalization; it needs direct
          tau_env measurement at matched levels — exactly Phase 1's bottleneck.

  R-B: if S/P IS the right tau_env (e.g., for hibernators / famine-prone taxa),
       Timescale Coupling's diagonal fails for mammals and the pre-registered fallback fires:
       a theory of NESTING BREAKDOWN, with delta_max as its quantitative failure
       criterion. Predicted signature: level-dependent alpha drift beyond Study-2
       tolerance in taxa whose gamma-beta departs from t by > 0.13 (k=2).

  Small-size regime: searches for invertebrate/yeast reserve allometry found NO
  published mass-scaling regressions for glycogen/TAG/trehalose pools — the
  literature is mechanistic, not allometric, at cellular scale. gamma there is
  UNMEASURABLE from existing data; new measurement needed (consistent with the
  Phase-1 finding that tau_env infrastructure is the bottleneck).
""")

if __name__ == "__main__":
    main()
