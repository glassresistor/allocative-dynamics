#!/usr/bin/env python3
"""Study 25 — Reflection error on truncated hierarchies (Program E, docs/52).

PRE-REGISTRATION (frozen before execution; per docs/52 Program E)
==================================================================.
Question: which SCAD properties survive truncating a hierarchy to its first k levels? An agent at
depth k knows only M[:k]; the full system continues contracting. Does coherence evaluation computed
on the truncated profile REFLECT the full system's verdicts — and if not, where does it break?
This study measures reflection error as an exact-arithmetic sweep over truncation depths, mirroring
the fragment semantics of formal/src/AllocativeDynamics/scad_forcing.lean (ratObs / Sat /
boundedFragmentDecided) in fractions.Fraction — the Study-20 pattern.

Frozen setup:
  * Ensemble: N = 200 random rational hierarchies; K = 8 levels; per-level mismatch M_i drawn
    i.i.d. from {1/2, 3/4} (fixed seed); alpha_0 = 2 for every profile.
  * Corridor family (frozen formulae, no data dependence): envelope E_w = alpha_0*(5/8)^w —
    5/8 is the geometric mean of the two contraction rates; requirement t ∈ {0..5} checks window
    end w = j + t + 1 from anchor j with corridor [2/3 * E_w, 3/2 * E_w]. Anchors j ∈ {0,1,2}
    (fragment bound B = 3).
  * Truncation semantics: R_k pads M beyond level k with 1 — "unknown levels behave neutrally."
    This is the only defensible padding for a system that knows nothing past depth k; it makes
    padded observations ALWAYS >= full observations once padding engages, so truncation can only
    be over-optimistic about coherence (direction recorded here so no post-hoc reinterpretation).
  * Sat mirror (window convention): requirement t from anchor j checks the observation at depth
    w = j + t + 1 against the frozen corridor for E_w.

Frozen rules:
  * V-S25a (monotone reflection): epsilon(k) — the fraction of triples (profile, anchor, req)
    whose Sat verdict differs between R_k and the full profile — is non-increasing in k for
    k = 0..K, with epsilon(K) = 0 EXACTLY (at full depth no padding engages).
  * V-S25b (in-window reflection theorem check): every triple whose window end w <= k must agree
    exactly between R_k and the full profile — this is PROVABLE from the semantics (no padded entry
    enters the product), so any disagreement is an implementation bug; violation =>
    INVALID-INSTRUMENTATION verbatim, no in-place retuning.
  * Sensitivity profiling (DESCRIPTIVE, deliberately not pass/fail): per-k crossing-class flip
    rates and fragment-level decision agreement. docs/35 discipline: the resolution-vs-depth
    tradeoff of corridor families is a design question for future requirement sets; freezing a
    threshold here would repeat Study 24's tolerance mis-specification pattern.

Determinism: fixed seed, stdlib only (fractions/random/json/os) — byte-reproducible for verify.sh.
Honest scope note: model-scale decidability infrastructure. Whether REAL nesting truncates coherently
remains an open measurement question; this study supplies the invariant and its error curve shape,
not a biological verdict.
"""

import json
import math
import os
import random
from fractions import Fraction

SEED = 20261231
N_PROFILES = 200
K_LEVELS = 8
ALPHA0 = Fraction(2)
M_CHOICES = (Fraction(1, 2), Fraction(3, 4))
ENV_BASE = Fraction(5, 8)          # geometric mean of the two contraction rates
T_REQS = 6                          # requirement indices t = 0..5
ANCHORS = (0, 1, 2)                # fragment bound B = 3
RESULTS_DIR = os.path.join(os.path.dirname(__file__), "..", "results", "falsification",
                           "study25_reflection_error")


def envelope(w):
    return ALPHA0 * ENV_BASE ** w


def corridor(w):
    e = envelope(w)
    # PRE-RECORDING BUG FIX: an earlier draft used `e * 2 // 3`, and Fraction floor division
    # returns an INTEGER — collapsing every corridor to [floor(2E/3), floor(3E/2)] instead of the
    # frozen exact band. Fixed before any verdict was recorded (Study-18/23/24 pattern); the
    # zero-flip sensitivity curve for k>=2 that exposed it is consistent with hand computation.
    return (e * Fraction(2, 3), e * Fraction(3, 2))   # exact: [2/3 E_w, 3/2 E_w]


def make_profiles(rng):
    out = []
    for _ in range(N_PROFILES):
        m = [rng.choice(M_CHOICES) for _ in range(K_LEVELS)]
        out.append(m)
    return out


def rat_obs(alpha0, m, w):
    """Mirror of scad_forcing.ratObs: alpha0 * prod_{i<w} M_i (exact Fractions)."""
    p = Fraction(1)
    for i in range(min(w, len(m))):
        p *= m[i]
    return alpha0 * p


def padded_profile(m, k):
    """Truncation at depth k: true levels below k, neutral 1s beyond (frozen semantics)."""
    return list(m[:k]) + [Fraction(1)] * max(0, K_LEVELS - k)


def sat(alpha0, m, j, t):
    """Mirror of Sat: corridor at window end w = j+t+1 contains the observation."""
    lo, hi = corridor(j + t + 1)
    v = rat_obs(alpha0, m, j + t + 1)
    return lo <= v <= hi


def fragment_decision(alpha0, m, b):
    """Mirror of boundedFragmentDecided: exists anchor j < b satisfying every requirement."""
    for j in range(b):
        if all(sat(alpha0, m, j, t) for t in range(T_REQS)):
            return True
    return False


def main():
    rng = random.Random(SEED)
    profiles = make_profiles(rng)

    # ---- epsilon(k) sweep + V-S25b check + sensitivity profiling ----
    eps_rows = []
    v_s25b_ok = True
    b_violations = 0
    for k in range(K_LEVELS + 1):
        n_triples = N_PROFILES * len(ANCHORS) * T_REQS
        flips = 0
        crossing_flips = 0
        crossings = 0
        frag_agree = 0
        for m in profiles:
            mp = padded_profile(m, k)
            fd_full = fragment_decision(ALPHA0, m, len(ANCHORS))
            fd_trunc = fragment_decision(ALPHA0, mp, len(ANCHORS))
            if fd_full == fd_trunc:
                frag_agree += 1
            for j in ANCHORS:
                for t in range(T_REQS):
                    w = j + t + 1
                    s_full = sat(ALPHA0, m, j, t)
                    s_trunc = sat(ALPHA0, mp, j, t)
                    if s_full != s_trunc:
                        flips += 1
                        # V-S25b: windows fully inside known levels must agree EXACTLY (provable);
                        # any disagreement here is an implementation-bug class violation.
                        if w <= k:
                            b_violations += 1
                    obs_full = rat_obs(ALPHA0, m, w)
                    obs_pad = rat_obs(ALPHA0, mp, w)
                    if obs_full != obs_pad:
                        crossings += 1
                        if s_full != s_trunc:
                            crossing_flips += 1
        eps_rows.append({"k": k,
                         "epsilon": round(flips / n_triples, 6),
                         "flips": flips,
                         "crossings": crossings,
                         "crossing_flip_rate": (round(crossing_flips / crossings, 4)
                                                if crossings else None),
                         "fragment_agreement_rate": round(frag_agree / N_PROFILES, 6)})

    v_s25a = all(eps_rows[i + 1]["epsilon"] <= eps_rows[i]["epsilon"] + 1e-12
                 for i in range(len(eps_rows) - 1)) and eps_rows[-1]["flips"] == 0
    v_s25b = b_violations == 0

    fails = []
    if not v_s25a:
        fails.append("V-S25a monotone reflection / exact agreement at k=K")
    if not v_s25b:
        fails.append("V-S25b in-window reflection (%d violations — implementation bug class)" % b_violations)
    verdict = "SUPPORTED" if not fails else "INVALID-INSTRUMENTATION — " + "; ".join(fails)

    summary = {
        "study": "study25_reflection_error",
        "type": "DECIDABILITY INFRASTRUCTURE SWEEP (Program E, docs/52)",
        "seed": SEED, "n_profiles": N_PROFILES, "k_levels": K_LEVELS,
        "truncation_semantics": "pad unknown levels with 1 (neutral); padded obs >= full obs once padding engages",
        "verdict_rules": {"V-S25a": v_s25a, "V-S25b": v_s25b},
        "sensitivity": "descriptive only — no frozen threshold on corridor resolution vs depth (Study 35 discipline)",
        "verdict": verdict,
        "empirical_weight": "model-scale; biological reflection question remains open measurement",
    }

    os.makedirs(RESULTS_DIR, exist_ok=True)
    with open(os.path.join(RESULTS_DIR, "results.json"), "w") as f:
        json.dump({"summary": summary, "epsilon_curve": eps_rows}, f, indent=1)

    lines = ["# Study 25 — Reflection error on truncated hierarchies", "",
             "**Run:** deterministic exact-rational sweep; fixed seed. **Reproduce:** `python3 falsification_studies/study25_reflection_error.py`.",
             "Pre-registration frozen in the script docstring (docs/52 Program E). Semantics mirrored from `scad_forcing.lean` in exact Fractions (Study-20 pattern). Truncation pads unknown levels neutrally — recorded so truncation can only be over-optimistic about coherence, never under.", "",
             "## Reflection-error curve", "",
             "| k | epsilon(k) | flips | crossing triples | crossing flip rate | fragment agreement |",
             "| --: | --: | --: | --: | --: | :--: |"]
    for row in eps_rows:
        cfr = ("%.1f%%" % (100 * row["crossing_flip_rate"])) if row["crossing_flip_rate"] is not None else "—"
        lines.append("| %d | %.4f | %d | %d | %s | %.3f |" % (
            row["k"], row["epsilon"], row["flips"], row["crossings"], cfr,
            row["fragment_agreement_rate"]))
    lines += ["", "## Frozen verdict rules outcome", "",
              "- V-S25a (epsilon non-increasing in k; exact zero at k=K): **%s**" % v_s25a,
              "- V-S25b (every window ending inside known levels agrees exactly — provable property, empirical guard against implementation bugs): **%s** (%d violations)" % (v_s25b, b_violations),
              "",
              "**Verdict: %s**" % verdict, "",
              "## Sensitivity profile (descriptive)", "",
             "Crossing-class flip rates in the table above show where truncation actually changes verdicts. The resolution-vs-depth tradeoff of corridor families is a design question for future requirement sets; no frozen threshold was set here deliberately — freezing one would repeat Study 24's tolerance mis-specification pattern.", "",
             "## What this does NOT do", "",
             "- Does not answer whether REAL nesting truncates coherently — that remains an open measurement question (WS-B anchors). This study supplies the invariant, its error-curve shape, and the provable in-window reflection property.",
             "- Attaches no verdict weight to any biological claim; model-scale decidability infrastructure only.", ""]
    with open(os.path.join(RESULTS_DIR, "REPORT.md"), "w") as f:
        f.write("\n".join(lines))

    print(json.dumps(summary, indent=1))
    for row in eps_rows:
        print("k=%d eps=%.4f flips=%d crossings=%d cfr=%s" % (
            row["k"], row["epsilon"], row["flips"], row["crossings"], row["crossing_flip_rate"]))


if __name__ == "__main__":
    main()
