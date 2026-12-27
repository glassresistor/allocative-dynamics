#!/usr/bin/env python3
"""Study 7b — Provenance sensitivity of the P3 anchor table (SENSITIVITY MAP, not a new verdict).

Origin: docs/46 WS-B1. Study 7's central finding was one pair (L0->L1) at m=4.5 exceeding
the ~2x tolerance, resting on mixed-provenance anchors (yeast tau_loop LIT via docs/36;
insect loop ASSUMED). This study asks two questions WITHOUT touching Study 7's frozen verdict:

  Q1 (attribution): how much of the per-pair m uncertainty is carried by ASSUMED entries?
      Arm A perturbs every entry log-normally as in Study 7; Arm B fixes all LIT-flagged
      entries exactly and perturbs only ASSUMED ones. If Arm B's spread ~ Arm A's, assumed
      values are not the dominant driver — provenance is a red herring for that pair.

  Q2 (measurement asks): invert the tolerance rules. For each pair, compute what measured
      value of each ASSUMED anchor would bring |log m| into [0, 0.3] (~2x tolerance) or
      push it past the Study-7 falsifier at |log m| > 1.0. Output is a numeric ask table:
      "measure X; if Y then L0->L1 resolves / falsifies." This converts OUTREACH_DRAFT.md's
      qualitative asks into quantitative targets without re-opening any frozen rule.

Also records an anchor upgrade for future passes: Study 7's L0 tau_env was a single
"LIT-ish" value (8 h); docs/36 measured the depletion family T_dep in {0.25..8} h with
tau_loop ~ 3 h validated intrinsic across all ten rates — same provenance on both sides,
alpha spanning [~0.08, ~2.7] and crossing the loop condition alpha=1. L0 is therefore the
first fully same-provenance level in the corpus; a future cross-scale pass should treat it
as a range anchor, not a point.

Frozen rules inherited from Study 7 (unchanged): tolerance |log m| < 0.3 per pair;
falsifier median |log m| > 1.0 over measured pairs. This study issues NO P3 verdict —
verdict label: SENSITIVITY-MAP-RECORDED, filed as instrumented context for Study 7 and WS-B.

Determinism: fixed seed 20261227; stdlib only (random/math/json/os), mirroring Study 7.
"""
import json, os, math, random

SEED = 20261227
N_MC = 8000
SIGMA_LOG = math.log(10) / 2          # half-decade spread, as in Study 7
TOL = 0.3                              # |log m| tolerance (~2x), frozen from Study 7
FALS = 1.0                             # falsifier threshold on median |log m|

# Anchor table FROZEN from study7_p3_cross_scale_ratios.py (tau in seconds).
# prov: 'LIT' = published value used as-is; 'ASSUMED' = corpus/structure guess.
ANCHORS = [
    ("L0", "yeast single-cell metabolic loop (galactose depletion)", 10800, 28800,
     {"loop": "LIT", "env": "LIT-ish"}),
    ("L1", "insect individual foraging trip / learning cycle", 7200, 86400,
     {"loop": "ASSUMED", "env": "LIT-ish"}),
    ("L2", "honeybee colony resource flow / decision-making", 259200, 2592000,
     {"loop": "ASSUMED", "env": "LIT-ish"}),
]

# Literature-plausible ranges for ASSUMED entries (wide by design; each range spans at
# least a decade and is anchored to the cited family in Study 7's anchor notes). Used
# ONLY for Q2 inversion — never as new point estimates.
ASSUMED_RANGES = {
    ("L1", "loop"): (0.5 * 3600, 24 * 3600),      # trip-scale learning loop: minutes..day
    ("L1", "env"):  (8 * 3600, 7 * 86400),        # site fidelity: hours..week
    ("L2", "loop"): (6 * 3600, 14 * 86400),       # recruitment consensus/brood cycle: h..2wk
    ("L2", "env"):  (86400 / 3, 90 * 86400),      # forage-landscape shift: month..quarter
}

def sample_lognorm(mu_s, rng):
    return mu_s * math.exp(rng.gauss(0.0, SIGMA_LOG))

def pair_m(a0, a1):
    """m = (tau_env next / tau_env cur) / (tau_loop next / tau_loop cur), as Study 7."""
    s = a1[2] / a0[2]
    r = a1[1] / a0[1]
    return s / r

def mc_pair(a0, a1, arm, rng):
    """MC distribution of |log m| for one pair under provenance arm."""
    vals = []
    for _ in range(N_MC):
        def pick(entry, side):
            pos = 2 if side == "loop" else 3   # raw anchor tuple: (id, label, loop_s, env_s, prov)
            base, prov = entry[pos], entry[4][side]   # element 4 is the provenance dict
            if arm == "B" and prov != "ASSUMED":
                return float(base)
            return sample_lognorm(float(base), rng)
        # pair_m layout: [label, tau_loop_s, tau_env_s]
        b0 = ["", pick(a0, "loop"), pick(a0, "env")]
        b1 = ["", pick(a1, "loop"), pick(a1, "env")]
        vals.append(abs(math.log(pair_m(b0, b1))))
    vals.sort()
    return {"median": vals[len(vals)//2], "p_within_tol": sum(v < TOL for v in vals)/N_MC,
            "p_past_falsifier": sum(v > FALS for v in vals)/N_MC}

def invert_pair(a0, a1, pair_label):
    """Q2: per-ASSUMED-anchor measured-value windows that resolve or falsify the pair.

    Numeric inversion over a fine log grid of each ASSUMED anchor's plausible range:
    'resolve_window' = values of tau for which |log m| <= TOL (~2x); 'falsify_above'
    = largest value still inside the Study-7 falsifier band (|log m| > FALS means the
    pair is already past it at that setting — reported as a one-sided threshold).
    The varied entry is ALWAYS the anchor being asked about; the other tuple stays
    frozen at its Study-7 values. pair_m(a, b) computes ratios of b over a.
    """
    out = []
    base_a0 = [a0[0], a0[2], a0[3]]   # pair_m layout: [label, tau_loop_s, tau_env_s]
    base_a1 = [a1[0], a1[2], a1[3]]
    for anchor in (a0, a1):
        first_is_anchor = anchor is a0
        for side in ("loop", "env"):
            if anchor[4][side] != "ASSUMED":
                continue
            lo_s, hi_s = ASSUMED_RANGES[(anchor[0], side)]
            pos = 1 if side == "loop" else 2   # index within [label, loop, env]
            n_steps = int(math.log(hi_s / lo_s) / 0.05)
            resolved = []
            for i in range(n_steps + 1):
                t = lo_s * math.exp(i * 0.05)
                aa = list(base_a0); bb = list(base_a1)
                (aa if first_is_anchor else bb)[pos] = t
                lm = abs(math.log(pair_m(aa, bb)))
                if lm <= TOL: resolved.append(t)
            # Analytic boundaries: log m is linear in log tau for a single varied anchor,
            # so the |log m| > FALS thresholds sit exactly one e-fold outside the resolve
            # window edges (when the window exists). Clamped to the plausible range;
            # 'entire_range_past_falsifier' fires when even the best in-range value fails.
            if resolved:
                r_lo, r_hi = resolved[0], resolved[-1]
                fb = r_lo / math.exp(FALS)
                fa = r_hi * math.exp(FALS)
                below = None if fb < lo_s else round(fb/3600, 2)      # falsified under this
                above = None if fa > hi_s else round(fa/3600, 2)     # falsified over this
            else:
                below = above = None
            out.append({
                "pair": pair_label,
                "anchor": anchor[0], "side": side,
                "current_value_s": anchor[2 if side == "loop" else 3],
                "resolve_window_h": [resolved[0]/3600, resolved[-1]/3600] if resolved else None,
                "falsifies_below_h": below,
                "falsifies_above_h": above,
                "entire_range_outside_tolerance": not resolved,
            })
    return out

def pos_of(anchor, side):
    return 2 if side == "loop" else 3

def main():
    rng = random.Random(SEED)
    rows_a, rows_b = {}, {}
    asks = []
    for i in range(len(ANCHORS)-1):
        a0, a1 = ANCHORS[i], ANCHORS[i+1]
        label = f"{a0[0]}->{a1[0]}"
        rows_a[label] = mc_pair(a0, a1, "A", rng)   # full uncertainty (Study 7 arm)
        rows_b[label] = mc_pair(a0, a1, "B", rng)   # LIT fixed, ASSUMED only
        asks.extend(invert_pair(a0, a1, label))

    report = {
        "study": "7b-provenance-sensitivity",
        "seed": SEED, "n_mc": N_MC, "sigma_log": SIGMA_LOG,
        "tolerance_abs_log_m": TOL, "falsifier_abs_log_m": FALS,
        "verdict_label": "SENSITIVITY-MAP-RECORDED (no P3 verdict; Study 7 frozen rules unchanged)",
        "arm_A_full_uncertainty": rows_a,
        "arm_B_assumed_only_perturbation": rows_b,
        "measurement_asks": asks,
        "l0_anchor_upgrade_note": {
            "from": "single LIT-ish tau_env = 8 h",
            "to_measured_family_h": [0.25, 0.5, 1.0, 1.5, 2.0, 3.0, 4.0, 6.0, 8.0],
            "tau_loop_validated_intrinsic_h": 3.0,
            "alpha_span": [round(0.25/3, 3), round(8/3, 3)],
            "source": "docs/36 (Nguyen-Huu et al. 2015 S1 re-analysis); results/models/galactose_alpha.json",
        },
    }

    outdir = os.path.join("results", "falsification", "study7b_provenance_sensitivity")
    with open(os.path.join(outdir, "results.json"), "w") as f:
        json.dump(report, f, indent=1)

    lines = ["# Study 7b — Provenance sensitivity of the P3 anchor table (SENSITIVITY MAP)", "",
             f"**Run:** seed {SEED}, N_MC={N_MC}. **Reproduce:** `python3 falsification_studies/study7b_provenance_sensitivity.py`", "",
             "No new P3 verdict is issued; Study 7's frozen rules stand. This file attributes uncertainty and converts them into numeric measurement asks (docs/46 WS-B1, Q2).", "",
             "## Arm A vs Arm B per pair (|log m|)", "",
             "| pair | Arm A median | Arm A P(<tol) | Arm B median | Arm B P(<tol) | attribution |",
             "| :-- | --: | --: | --: | --: | :-- |"]
    for label in rows_a:
        a, b = rows_a[label], rows_b[label]
        same = abs(a["median"] - b["median"]) < 0.15 and abs(a["p_within_tol"] - b["p_within_tol"]) < 0.2
        attribution = "ASSUMED entries are NOT the dominant driver" if same else "ASSUMED entries carry most of the uncertainty"
        lines.append(f"| {label} | {a['median']:.3f} | {a['p_within_tol']:.2f} | {b['median']:.3f} | {b['p_within_tol']:.2f} | {attribution} |")
    lines += ["", "## Measurement asks (invert the frozen tolerance rules)", "",
              "Each row: if the ASSUMED anchor is measured inside 'resolves if', that pair lands within Study 7's ~2× tolerance; boundaries in the last column mark where |log m| crosses 1 (one e-fold outside the resolve window, clamped to each anchor's plausible range). Ranges are wide by design — this targets outreach, not evidence.", "",
              "| pair | anchor/side | current value | resolves if measured in window | past ~2× tolerance when |",
              "| :-- | --: | --: | :-- | :-- |"]
    for q in report["measurement_asks"]:
        rw = f"{q['resolve_window_h'][0]:.1f}–{q['resolve_window_h'][1]:.1f} h" if q["resolve_window_h"] else "none within plausible range"
        parts = []
        if q["entire_range_outside_tolerance"]:
            parts.append("whole plausible range outside ~2× tolerance")
        if q["falsifies_below_h"] is not None: parts.append(f"past |log m|>1 below {q['falsifies_below_h']:.1f} h")
        if q["falsifies_above_h"] is not None: parts.append(f"past above {q['falsifies_above_h']:.1f} h")
        fa = "; ".join(parts) if parts else "no falsifier boundary inside plausible range"
        lines.append(f"| {q['pair']} | {q['anchor']} τ_{q['side']} | {q['current_value_s']/3600:.1f} h | {rw} | {fa} |")
    lines += ["", "## L0 anchor upgrade for future passes", "",
              f"Study 7's L0 tau_env was a single 'LIT-ish' value (8 h). docs/36 measured the depletion family T_dep ∈ {{0.25, …, 8}} h with tau_loop ≈ 3 h validated intrinsic across all ten rates — same provenance both sides; alpha spans [{report['l0_anchor_upgrade_note']['alpha_span'][0]}, {report['l0_anchor_upgrade_note']['alpha_span'][1]}], crossing the loop condition. **L0 is now a range anchor, not a point** — future cross-scale passes should propagate it as such.", "",
              "## What this does NOT do", "",
              "- Does not re-open Study 7's verdict (INCONCLUSIVE-TOLERANCE-MAP stands).",
              "- Ranges in ASSUMED_RANGES are wide by design and literature-anchored, but they are still assumptions; the ask table is a *targeting* device for outreach, not evidence.", ""]
    with open(os.path.join(outdir, "REPORT.md"), "w") as f:
        f.write("\n".join(lines))
    print(json.dumps({"armA": {k: v["median"] for k, v in rows_a.items()},
                      "armB": {k: v["median"] for k, v in rows_b.items()}}, indent=1))

if __name__ == "__main__":
    main()
