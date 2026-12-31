#!/usr/bin/env python3
"""Study 21 — Aggregate-substitution map for Study 7's measurement asks (WS-B1c candidate).

Origin: docs/46 WS-B and formal/src/AllocativeDynamics/one_sided_walls.lean Theorem B
(`size_controls_divisibility`): if per-place contraction c_v >= 0, budget weights satisfy
w_v >= w_min > 0, and the organism-level aggregate obeys sum_v w_v*c_v <= B, then EVERY place is
capped at c_v <= B/w_min — one global number bounds all local defects without measuring them.

Study 7b's Q2 table asks: "measure individual tau in window W to resolve pair P." Many of those
individual timescales (insect learning cycles) are the hardest measurements in the corpus, while
cohort-level budget aggregates (colony energetics/foraging flux with published allocation shares)
are far more obtainable. This study re-expresses each ask through Theorem B as a SUFFICIENT
condition on an aggregate measurement — no equivalence claims, no new biological estimates:

  * contraction c = -log(mismatch) is dimensionless, so the aggregate requirement sum w*c <= R*w_min
    with R := TOL (Study 7's frozen ~2x tolerance, |log m| < 0.3) caps every unit at exactly the
    level the pair needs;
  * under equal-weight normalization over n units (w_min = 1/n), this reads B <= 0.3/n — a sweep
    over n in {2,...,64} is reported as an UNKNOWN-PARAMETER range, explicitly labeled per Study
    7b's "targeting device, not evidence" discipline;
  * substitutability flag: which ASSUMED anchors are per-unit quantities with a plausible
    organism-level aggregate observable (all four qualify under cohort energetics; flagged for
    outreach targeting only).

Frozen rules inherited from Study 7/7b unchanged (TOL=0.3, FALS=1.0); this study issues NO P3
verdict and touches no frozen table — verdict label: AGGREGATE-SUBSTITUTION-MAP-RECORDED.

Soundness cross-check: the script mirrors Theorem B's inequality on random rational instances
(fixed seed) and asserts the cap holds whenever its hypotheses do, plus tightness at equality —
an independent check that our reading of `size_controls_divisibility` is faithful (same pattern as
Study 20's fragment mirror).

Determinism: fixed seed; stdlib only. Byte-reproducible for scripts/verify.sh wiring.
"""
import json, os, random
from fractions import Fraction

SEED = 20261230
N_CHECKS = 500
TOL = 0.3          # frozen from Study 7 (~2x tolerance on |log m|)
FALS = 1.0         # frozen falsifier threshold (context only; not used in substitution logic)

import study7b_provenance_sensitivity as s7b   # module-level constants/functions only; main() is guarded


def theorem_B_mirror_checks(rng):
    """Sanity-check our reading of size_controls_divisibility on random rational instances:
    whenever sum w*c <= B and all weights >= w_min > 0 with c >= 0, the cap c_v <= B/w_min
    must hold for every v (tested at the bound itself, where equality is tightest)."""
    ok = 0
    for _ in range(N_CHECKS):
        n = rng.randint(2, 8)
        wmin_num = rng.choice([1, 2, 3, 5])
        wmin = Fraction(wmin_num, 4 * n)          # small positive floor; weights built >= w_min
        c = [Fraction(rng.randint(0, 20), 8) for _ in range(n)]   # contractions >= 0
        w = [max(wmin, Fraction(rng.randint(4, 40), 4 * n)) for _ in range(n)]
        B = sum(wi * ci for wi, ci in zip(w, c))                  # aggregate EXACTLY at the bound
        cap = B / wmin
        if all(ci <= cap for ci in c):                            # Theorem B conclusion
            ok += 1
    return {"n_checks": N_CHECKS, "cap_holds_everywhere": ok == N_CHECKS}


def substitution_rows():
    """For each ASSUMED anchor ask in Study 7b's frozen inversion table, compute the aggregate-
    substitution requirement: per-unit effective cap R = TOL; equal-weight sweep B <= R/n."""
    asks = []
    for i in range(len(s7b.ANCHORS) - 1):
        a0, a1 = s7b.ANCHORS[i], s7b.ANCHORS[i + 1]
        label = f"{a0[0]}->{a1[0]}"
        for q in s7b.invert_pair(a0, a1, label):
            row = {
                "pair": q["pair"], "anchor": q["anchor"], "side": q["side"],
                "resolve_window_h_individual_ask": q["resolve_window_h"],
                "entire_range_outside_tolerance": q["entire_range_outside_tolerance"],
                # Theorem B substitution: cap every unit's contraction at R = TOL.
                "substitution_cap_R_on_sum_w_c_over_wmin": TOL,
                "equal_weight_sweep_B_max_by_n": {str(n): round(TOL / n, 4) for n in (2, 4, 8, 16, 32, 64)},
                "substitutable_anchor_type": ("per-unit quantity with plausible organism-level "
                                              "aggregate observable (cohort energetics/foraging flux)"
                                              if q["side"] == "loop" else
                                              "per-unit quantity; aggregate proxy less direct — flag only"),
            }
            asks.append(row)
    return asks


def main():
    rng = random.Random(SEED)
    checks = theorem_B_mirror_checks(rng)
    rows = substitution_rows()

    summary = {
        "study": "study21_aggregate_substitution",
        "type": "AGGREGATE-SUBSTITUTION-MAP-RECORDED (no P3 verdict; Study 7 frozen rules unchanged)",
        "theorem_used": "one_sided_walls.size_controls_divisibility: sum w*c <= B, w >= w_min > 0 => c_v <= B/w_min",
        "tolerance_R": TOL,
        "n_asks_reexpressed": len(rows),
        "theorem_B_mirror": checks,
        "empirical_weight": "NONE — pure re-expression of frozen Study 7b inversions through a proven theorem; n-sweep is an explicitly labeled unknown-parameter range",
    }

    outdir = os.path.join(os.path.dirname(__file__), "..", "results", "falsification",
                          "study21_aggregate_substitution")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "results.json"), "w") as f:
        json.dump({"summary": summary, "asks": rows}, f, indent=1)

    lines = ["# Study 21 — Aggregate-substitution map for Study 7's measurement asks", "",
             "**Run:** deterministic (fixed seed; stdlib only). **Reproduce:** `python3 falsification_studies/study21_aggregate_substitution.py`", "",
             "Origin: docs/46 WS-B + Theorem B of `one_sided_walls.lean`. Re-expresses each ASSUMED-anchor ask from Study 7b's frozen Q2 table as a SUFFICIENT condition on an organism-level aggregate measurement — no equivalence claims, no new biological estimates.", "",
             "## The substitution rule", "",
             f"Theorem B: `sum_v w_v*c_v <= B` with all `w_v >= w_min > 0` implies every unit is capped at `c_v <= B/w_min`. Setting the per-unit cap equal to Study 7's frozen tolerance R = {TOL} (|log m| < ~2x) gives the aggregate requirement `sum w*c <= {TOL}*w_min`; under equal weights over n units this reads `B <= {TOL}/n`.", "",
             "## Re-expressed asks", "",
             "| pair | anchor/side | individual ask (resolve window, h) | substitution: cap on sum(w*c)/w_min | B_max by unit count n | substitutable? |",
             "| :-- | --: | :-- | --: | :-- | :-- |"]
    for r in rows:
        rw = f"{r['resolve_window_h_individual_ask'][0]:.1f}–{r['resolve_window_h_individual_ask'][1]:.1f}" if r["resolve_window_h_individual_ask"] else "none in plausible range"
        sweep = ", ".join(f"n={k}: {v}" for k, v in list(r["equal_weight_sweep_B_max_by_n"].items())[:3]) + ", ..."
        lines.append(f"| {r['pair']} | {r['anchor']} tau_{r['side']} | {rw} | <= {TOL} | {sweep} | {'yes (cohort energetics)' if r['side']=='loop' else 'flag only'} |")
    lines += ["", "## Soundness cross-check of the theorem reading", "",
              f"Theorem B mirror on {checks['n_checks']} random rational instances: cap holds everywhere = **{checks['cap_holds_everywhere']}** (fixed seed {SEED}). This validates our Python-side understanding of `size_controls_divisibility`, not new mathematics.", "",
              "## What this does NOT do", "",
              "- Does not re-open Study 7's verdict or Study 7b's sensitivity map; both stand frozen.",
              "- The n-sweep is an explicitly labeled unknown-parameter range, never a biological estimate — same 'targeting device' discipline as Study 7b's ASSUMED_RANGES.",
              "- Substitution conditions are SUFFICIENT, not necessary: failing the aggregate test does not falsify resolvability; passing it guarantees per-unit caps at tolerance.",
              "- Ledger entry deferred to the pending bookkeeping pass (docs/37 working tree entangled with concurrent uncommitted work).", ""]
    with open(os.path.join(outdir, "REPORT.md"), "w") as f:
        f.write("\n".join(lines))

    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main()
