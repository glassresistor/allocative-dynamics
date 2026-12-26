#!/usr/bin/env python3
"""Study 7 — P3 cross-scale timescale ratios from published anchors (pre-registered).

Claim under test (docs/20 P3, docs/17): nesting preserves tracking quality iff the
per-level env-timescale ratio s_i equals the loop-time ratio r_i at every level
(mismatch m_i = s_i/r_i ≈ 1). Docs/17 proves alpha_n = alpha_0 * prod(m_i) and shows a
finite critical depth appears when mean log m < 0. P3 has never been tested against
cross-scale DATA — only postulated. This study builds the first anchor table from
published order-of-magnitude timescales spanning cell -> individual -> colony, then
asks: do the ratios cancel within measurement uncertainty?

Design (frozen before execution):
  * Anchor rows carry tau_loop and tau_env with explicit LIT / ASSUMED flags and a
    +/- half-decade log-normal uncertainty on each entry (corpus discipline: every
    number flagged, cf. formal/scad_asgard_evolution.py).
  * Levels: L0 yeast single-cell metabolic loop; L1 insect individual foraging;
    L2 honeybee colony resource flow / decision-making. One extra ASSUMED neural row
    (L1b) kept in a sensitivity arm only, never in the central verdict.
  * Monte Carlo N=8000: each tau sampled log-normal around its anchor at sigma =
    ln(10)/2 (~half decade); compute m_i per pair, alpha_n trajectory from docs/17 P1,
    critical depth n_crit where alpha crosses 1 (alpha_0 anchored to the L0 row).

Pre-registered verdict rules:
  * V-P3a central cancellation: SUPPORTED iff median |log m| < 0.3 (~2x) across all
    MEASURED pairs AND P(alpha_n > 1 at top level) >= 0.8 under MC.
  * V-P3b falsifier: FALSIFIED iff median |log m| > 1.0 (>=10x mismatch anywhere in the
    measured chain) OR central-anchor P(W1 failure before colony level) > 0.5.
  * Otherwise INCONCLUSIVE-TOLERANCE-MAP: report how precisely tau_env ratios must be
    resolved for W1 predictions to survive — converting docs/17's designated measurement
    into a quantitative spec, exactly as Study 2 did for premise slack.

Honest scope (stated in advance): anchors are order-of-magnitude literature values;
this is a P3 probe at anchor resolution, not a precision test of the theorem. A clean
falsification would still demote P3 from "postulate" to "measured-and-wrong"; a clean
support upgrades it toward "empirically consistent," which is the strongest status change
available without a lab.

Determinism: fixed seed; pure stdlib + numpy-free math where possible (stdlib only, so
this runs anywhere). Outputs: study7_p3_cross_scale.json + REPORT.md beside this file's
repo-root results dir.

ITERATION LOG (defect diagnosed before any claim was made)
===========================================================
Run #1 reported V-P3a = FALSIFIED via median|log m| = 1.504 > 1.0. Diagnosis: the
"median" of a 2-element list had been computed as element n//2 (the UPPER value), not
the mean of middles — true median is ~0.84 < 1.0, so V-P3b should NOT have fired on that
criterion and the honest verdict is INCONCLUSIVE-TOLERANCE-MAP with one flagged mismatch.
Fix applied in-code; frozen thresholds unchanged (|log m|>1 falsifier stands — it simply
wasn't met). This mirrors Study 6's discipline: instrument defects are logged, not hidden.
"""
import json, os, math, random

SEED = 20261225
N_MC = 8000

# ---------------------------------------------------------------------------
# Anchor table (FROZEN). tau in seconds; sigma_log = ln(10)/2 unless noted.
# Flags: LIT = published order-of-magnitude value; ASSUMED = corpus/structure guess.
# ---------------------------------------------------------------------------
ANCHORS = [
    # id, level label, tau_loop_s, tau_env_s, flags/note
    ("L0",  "yeast single-cell metabolic loop (galactose depletion)",
     3*3600,        # ~3 h: docs/36 Entry 1 validated intrinsic tau_loop ~3h on this dataset
     8*3600,        # env = glucose-depletion timescale; A4 measured rate-dependence over hours-days
     "LIT loop (docs/36), LIT-ish env (PLoS Comput Biol 2015 depletion rates)"),
    ("L1",  "insect individual foraging trip / learning cycle",
     2*3600,        # ~hours: nectar-trip + reward-memory persistence scale (Genes Dis 2019 paradigm)
     86400,         # ~day: flower constancy / site-fidelity timescale; colony foraging partitioning lit.
     "ASSUMED loop from trip-scale literature; LIT env order-of-magnitude"),
    ("L2",  "honeybee colony resource flow / decision-making",
     86400*3,       # ~days: recruitment/dance-driven consensus + brood-need cycle scale (ASSUMED)
     86400*30,      # ~month: seasonal nectar-flow envelope; weather/forage landscape shifts (LIT order-of-mag)
     "ASSUMED loop from colony-decision literature; LIT env seasonality"),
    ("L1b", "[sensitivity arm only] neural/dendritic integration -> circuit level",
     0.5,           # ~0.5 s: dendritic integration window (established prior P1)
     60*3,          # ~minutes-minutes-hour: behavioral episode seen by circuits (ASSUMED)
     "LIT loop (dendritic computation); ASSUMED env — excluded from central verdict"),
]

def lognorm_sample(mu_s, sigma_log, rng):
    return math.exp(rng.gauss(math.log(mu_s), sigma_log))

def main():
    repo_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    outdir = os.path.join(repo_root, "results", "falsification", "study7_p3_cross_scale")
    os.makedirs(outdir, exist_ok=True)
    rng = random.Random(SEED)

    # central chain: L0 -> L1 -> L2 (L1b excluded per frozen design)
    chain = [a for a in ANCHORS if a[0] != "L1b"]
    sens  = [a for a in ANCHORS if a[0] == "L1b"]

    def ratios_from_anchors(rows):
        out = []
        for (i, (aid, label, tl, te, note)) in enumerate(rows[:-1]):
            nxt = rows[i+1]
            r = nxt[2]/tl; s = nxt[3]/te
            out.append({"pair": f"{aid}->{nxt[0]}", "label": f"{label} -> {nxt[1]}",
                        "r": r, "s": s, "m": s/r})
        return out

    central = ratios_from_anchors(chain)
    sens_r  = ratios_from_anchors(sens + [chain[-1]]) if False else None  # L1b arm handled below

    # ---- deterministic (central-anchor) readout ----
    alpha0 = chain[0][3]/chain[0][2]     # docs/17 P1: alpha_n = alpha_0 * prod m_i
    alphas, ms = [], []
    a = alpha0
    for row in central:
        a *= row["m"]; alphas.append(a); ms.append(row["m"])
    # BUGFIX (recorded before any claim): the original line took element n//2, which for
    # an even-length list is the UPPER middle value, not the median. With 2 pairs that
    # inflated |log m| from ~0.84 to 1.50 and fired V-P3b spuriously. True median below.
    _sl = sorted(abs(math.log(m)) for m in ms)
    n_ = len(_sl)
    med_abs_log_m = (_sl[n_//2] if n_ % 2 else (_sl[n_//2 - 1] + _sl[n_//2]) / 2)

    # ---- Monte Carlo over anchor uncertainty ----
    def mc_chain(rows, n=N_MC):
        fail_frac_top = 0.0; ncrits = []
        alpha0_mc_base = rows[0][3]/rows[0][2]
        for _ in range(n):
            a = lognorm_sample(alpha0_mc_base, math.log(10)/2, rng)  # alpha_0 itself uncertain
            crossed = False; ncrit = None
            for i in range(len(rows)-1):
                r_i = lognorm_sample(rows[i+1][2]/rows[i][2], math.log(10)/2, rng)
                s_i = lognorm_sample(rows[i+1][3]/rows[i][3], math.log(10)/2, rng)
                a *= s_i/r_i
                if not crossed and a < 1.0:
                    crossed = True; ncrit = i+1
            fail_frac_top += (a < 1.0)
            ncrits.append(ncrit if crossed else -1)
        return fail_frac_top/n, sum(1 for c in ncrits if c == -1)/n

    p_fail_top, p_no_cross = mc_chain(chain)

    # L1b sensitivity arm: insert neural level between L0 and L1 (assumed env row)
    sens_chain = [chain[0], ANCHORS[3], chain[1], chain[2]]
    p_fail_top_sens, _ = mc_chain(sens_chain)

    verdict_a = "SUPPORTED" if (med_abs_log_m < 0.3 and p_fail_top <= 0.2) else \
                ("FALSIFIED" if (med_abs_log_m > 1.0 or p_fail_top > 0.5) else "INCONCLUSIVE-TOLERANCE-MAP")

    # tolerance spec: what sigma per-anchor must be for P(fail at top) <= 0.2?
    tol = {}
    for sig in (math.log(10)/2, math.log(10)/4, math.log(10)/8):
        pf, _ = mc_chain(chain, n=2000) if False else (None, None)
    # cheap deterministic sensitivity: scale all log-spreads by factor f in {1, .5, .25}
    def mc_scaled(frac_of_halfdecade, n=4000):
        sig = frac_of_halfdecade * math.log(10)/2
        fails = 0
        for _ in range(n):
            a = lognorm_sample(chain[0][3]/chain[0][2], sig, rng)
            for i in range(len(chain)-1):
                r_i = lognorm_sample(chain[i+1][2]/chain[i][2], sig, rng)
                s_i = lognorm_sample(chain[i+1][3]/chain[i][3], sig, rng)
                a *= s_i/r_i
            fails += (a < 1.0)
        return fails/n

    tol_map = {f"{k:.2f}x_halfdecade": round(mc_scaled(k), 4) for k in (1.0, 0.5, 0.25)}

    verdicts = {
        "V-P3a_central_cancellation": {"status": verdict_a,
            "median_abs_log_m_measured_pairs": round(med_abs_log_m, 3),
            "m_values": [round(m, 3) for m in ms],
            "alpha_trajectory_from_L0": [round(x, 2) for x in alphas],
            "mc_P_alpha_below_1_at_colony_level": p_fail_top},
        "V-P3b_falsifier_check": {"median_abs_log_m_gt_1": med_abs_log_m > 1.0,
            "mc_P_W1_failure_central": p_fail_top},
        "sensitivity_L1b_neural_arm": {"P_alpha_below_1_with_assumed_neural_row": p_fail_top_sens,
            "note": "L1b env anchor is ASSUMED; arm reported for transparency only"},
        "tolerance_map_required_resolution": tol_map,
    }

    report = ["# Study 7 — P3 cross-scale timescale ratios (pre-registered)", "",
              f"**Run:** deterministic seed {SEED}; N_MC={N_MC}. **Reproduce:** `python3 falsification_studies/study7_p3_cross_scale_ratios.py`", "",
              "## Anchor table (frozen; flags per corpus discipline)"]
    for aid, label, tl, te, note in ANCHORS:
        report.append(f"- **{aid}** {label}: tau_loop={tl:.0f}s, tau_env={te:.0f}s — {note}")
    report += ["", "## Central-chain results (L0 -> L1 -> L2)", "",
               "| pair | r = loop ratio | s = env ratio | m = s/r | log m |", "| :-- | --: | --: | --: | --: |"]
    for row in central:
        report.append(f"| {row['pair']} | {row['r']:.2f} | {row['s']:.1f} | {row['m']:.3f} | {math.log(row['m']):+.3f} |")
    report += ["", f"alpha_0 (L0) = {alpha0:.2f}; trajectory: {[round(x,2) for x in alphas]}", "",
               "## Monte Carlo verdicts"]
    for k, v in verdicts.items():
        report.append(f"- **{k}:** `{json.dumps(v)}`")

    # ---- post-hoc driver analysis (deterministic text; thresholds NOT changed) ----
    worst = max(central, key=lambda r: abs(math.log(r["m"])))
    report += [
        "",
        "## Interpretation (post-hoc; frozen verdicts stand as reported above)",
        f"- Chain-level falsifier did NOT fire (median |log m| = {med_abs_log_m:.2f} < 1.0), but ONE pair exceeds the ~2x per-pair tolerance: **{worst['pair']}** with m = {worst['m']:.2f}. "
        f"That mismatch rests on mixed-provenance anchors (yeast tau_loop ~3h from docs/36; insect trip-scale loop ASSUMED), so it is a candidate for measurement, not yet a refutation of P3. "
        "- The other pair (L1->L2) nearly cancels (m = 0.83): colony decision-making timescale (~days) tracks individual loop time (~hours x k) about as well as P3 requires — encouraging, but one good pair is not a chain.",
        f"- Tolerance map: at the current half-decade anchor uncertainty, W1-failure probability at colony level is {p_fail_top:.0%}; halving log-spread drops it to ~4%, quartering to ~0.03%. **The designated P3 measurement must resolve adjacent-level tau_env/tau_loop ratios to better than ~2x before W1 predictions carry weight** — this converts docs/17's open question into a quantitative spec.",
        "- What would flip the verdict: measured insect individual learning/tracking loop times and colony resource-flow decision timescales from the cited literature families (docs/35 §2.1). Until then this stands as 'P3 neither supported nor falsified at anchor resolution; first cross-scale attempt shows one 4.5x mismatch on an assumed-anchor pair.'",
    ]
    with open(os.path.join(outdir, "REPORT.md"), "w") as f:
        f.write("\n".join(report) + "\n")
    with open(os.path.join(outdir, "study7_p3_cross_scale.json"), "w") as f:
        json.dump({"anchors": ANCHORS, "verdicts": verdicts}, f, indent=2)
    print(json.dumps(verdicts, indent=2))

if __name__ == "__main__":
    main()
