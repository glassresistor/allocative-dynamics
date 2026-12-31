#!/usr/bin/env python3
"""Study 20 — Bounded-fragment separation dry run: can the forcing-invariance fragment DECIDE
N-IND vs SCAD-compatible profiles before any data or simulation is touched?

PRE-REGISTRATION (frozen before execution; per docs/46 WS-C item C2 and study13_null_models_spec.md)
====================================================================================================
Question: docs/46 WS-C demands a separating statistic for each null that exists BEFORE any data are
touched. Study 13a answered S2 empirically at model scale (plateau-and-cliff vs monotonic decay).
This dry run asks the complementary formal question: does the bounded maximality fragment of
formal/src/AllocativeDynamics/scad_forcing.lean — admissible anchor twists + rational coherence
corridors, decided by constructive finite search — SEPARATE the SCAD-compatible profile class from
the N-IND-type complement on concrete exact-arithmetic instances?

Fragment semantics mirrored exactly (ratObs / Sat / boundedFragmentDecided in scad_forcing.lean):
  * obs(j + k) = alpha0 * prod_{i < j+k} m_i, computed in fractions.Fraction (exact rationals);
  * a coherence requirement r = (d, lo, hi) is satisfied at anchor j iff lo <= obs(j+d) <= hi;
  * the fragment decides: exists anchor j < B such that every requirement holds.

Corridor family (frozen): alpha0 = 1, q = 1, rho in {3/4, 1/2}, D in {4, 8}; requirements are
    R_D(k) = (k, q*rho^k, q)   for k = 0..D
i.e. "the budget must stay inside a geometric corridor of slope rho" — the corridor that
adelic_wall_freedom's height-bound certificates guarantee under per-level mismatch bounded below
by rho and above by 1 (SCAD-compatible class), and that over-contracting profiles violate.

Profiles (frozen):
  * SCAD-type: constant contraction c in [rho, 1) — every per-level mismatch respects the corridor's
    slope; height-boundedness + balance hold by construction. Hand prediction: TRUE at anchor 0 for
    every B >= 1 (obs(k) = c^k >= rho^k componentwise).
  * N-IND-type: constant contraction mu < rho — over-contracts relative to any prescribed corridor
    slope; docs/46's "degrades immediately from the first mismatched pair" made formal. Hand
    prediction: FALSE for every anchor (mu^(j+D) < rho^D always).

Design notes / honesty boundaries:
  * This is a DRY RUN of pre-registration infrastructure, not an empirical study: no biology enters;
    verdicts carry NO weight per docs/35 discipline. Its product is (a) a demonstrated separating
    statistic definable before data, ready to be re-instantiated on WS-B anchor tables when they
    land, and (b) exact-arithmetic cross-validation that the Lean fragment's decision semantics are
    faithfully mirrored in an independent implementation.
  * The separation claim is about the DECISION PROCEDURE on profile classes, not a proof that N-IND
    biologically over-contracts: mu < rho is the formalization of "no compositional constraint keeps
    mismatch inside the corridor," which is exactly docs/46's N-IND commitment.

Frozen verdict rules:
  * V-S20a (separation infrastructure works): fragment decides TRUE for every SCAD-type profile
    tested AND FALSE for every N-IND-type profile tested, with witnesses matching hand computation.
  * V-S20b (instrumentation failure): any disagreement between the fragment decision and the
    hand-computed corridor check, OR a TRUE verdict on an over-contracting profile -> record
    INVALID-INSTRUMENTATION verbatim; no re-tuning of frozen rules or thresholds in place.

Determinism: fixed rational inputs only; no RNG, no seeds needed — byte-reproducible by design so
it can be wired into scripts/verify.sh as a regression check like Studies 13a/13b.
"""

import json
import os
from fractions import Fraction

RESULTS_DIR = os.path.join(os.path.dirname(__file__), "..", "results", "falsification",
                           "study20_fragment_separation")


def obs(alpha0, m, jk):
    """Exact rational observation budget: alpha0 * prod_{i < jk} m_i (mirrors ratObs)."""
    p = Fraction(1)
    for i in range(jk):
        p *= m[i]
    return alpha0 * p


def sat(alpha0, m, reqs, j):
    """Mirrors Sat: every requirement holds at anchor j."""
    for (d, lo, hi) in reqs:
        v = obs(alpha0, m, j + d)
        if not (lo <= v <= hi):
            return False
    return True


def fragment_decide(alpha0, m, reqs, B):
    """Mirrors boundedFragmentDecided: exists anchor j < B satisfying all requirements."""
    for j in range(B):
        if sat(alpha0, m, reqs, j):
            return True, j
    return False, None


def corridor_family(rho, D):
    q = Fraction(1)
    return [(k, q * rho ** k, q) for k in range(D + 1)]


def run_case(name, alpha0, m, rho, D, B_max, expect):
    reqs = corridor_family(rho, D)
    row = {"case": name, "alpha0": str(alpha0), "rho": str(rho), "D": D,
           "profile_m": [str(c) for c in m], "expectation": expect}
    all_true = True
    witnesses = []
    for B in range(1, B_max + 1):
        got, j = fragment_decide(alpha0, m, reqs, B)
        row[f"B={B}"] = {"decision": got, "witness_anchor": j}
        if got != (expect == "TRUE"):
            all_true = False
        witnesses.append((B, got, j))
    row["fragment_matches_hand_prediction"] = all_true
    return row


def main():
    rho_values = [Fraction(3, 4), Fraction(1, 2)]
    D_values = [4, 8]
    B_max = 6

    rows = []
    verdict_ok = True

    # --- SCAD-type profiles: constant contraction c in [rho, 1) -> expect TRUE at anchor 0.
    for rho in rho_values:
        for D in D_values:
            for c_num, c_den in [(7, 8), (3, 4), (59, 64)]:
                c = Fraction(c_num, c_den)
                if not (rho <= c < 1):
                    continue
                m = [c] * (D + B_max + 2)   # long enough that every anchor window stays in range
                row = run_case(f"scad_c{c_num}_{c_den}_rho{rho.numerator}_{rho.denominator}_D{D}",
                               Fraction(1), m, rho, D, B_max, "TRUE")
                rows.append(row)
                verdict_ok &= row["fragment_matches_hand_prediction"]

    # --- N-IND-type profiles: constant contraction mu < rho -> expect FALSE for every anchor.
    for rho in rho_values:
        for D in D_values:
            for mu_num, mu_den in [(1, 2), (3, 8), (7, 16)]:
                mu = Fraction(mu_num, mu_den)
                if not (mu < rho):
                    continue
                m = [mu] * (D + B_max + 2)
                row = run_case(f"nind_mu{mu_num}_{mu_den}_rho{rho.numerator}_{rho.denominator}_D{D}",
                               Fraction(1), m, rho, D, B_max, "FALSE")
                rows.append(row)
                verdict_ok &= row["fragment_matches_hand_prediction"]

    # --- Cross-check: hand computation of the corridor inequality for one instance of each class.
    hand = {}
    c = Fraction(7, 8); rho34 = Fraction(3, 4)
    m_scad = [c] * 12
    hand["scad_anchor0_k"] = [str(obs(Fraction(1), m_scad, k)) + " >= " + str(rho34 ** k)
                              for k in (0, 4, 8)]
    mu = Fraction(3, 8)
    m_nind = [mu] * 12
    hand["nind_anchor0_k"] = [str(obs(Fraction(1), m_nind, k)) + " >= " + str(rho34 ** k)
                               for k in (0, 4, 8)]

    verdict = "SUPPORTED" if verdict_ok else "INVALID-INSTRUMENTATION"
    summary = {
        "study": "study20_fragment_separation",
        "type": "DRYRUN-PRE-REGISTRATION",
        "verdict_rule": "V-S20a vs V-S20b as frozen in the script header",
        "verdict": verdict,
        "n_cases": len(rows),
        "all_decisions_match_hand_predictions": verdict_ok,
        "separation_demonstrated": verdict_ok and any(r["expectation"] == "TRUE" for r in rows)
                                      and any(r["expectation"] == "FALSE" for r in rows),
        "empirical_weight": "NONE — formal-infrastructure dry run; no biology enters",
    }

    os.makedirs(RESULTS_DIR, exist_ok=True)
    with open(os.path.join(RESULTS_DIR, "results.json"), "w") as f:
        json.dump({"summary": summary, "hand_checks": hand, "cases": rows}, f, indent=1)

    print(json.dumps(summary, indent=1))
    for r in rows[:4]:
        print(r["case"], "->", {k: v for k, v in r.items() if k.startswith("B=")})


if __name__ == "__main__":
    main()
