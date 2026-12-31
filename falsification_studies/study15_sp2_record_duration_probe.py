#!/usr/bin/env python3
"""Study 15 — SP-2 probe: does record duration match environment timescale?

SP-2 (docs/48 §4): trace fade rate nu should scale so that record duration
tau_rec ~ c / tau_env with small spread in c across levels and taxa.
Operationalization: assemble published/corpus pairs of (tau_env, tau_rec),
compute c = tau_env / tau_rec, test directionality + constancy under the
frozen rules below. Rules are frozen BEFORE execution; this script never
re-tunes them post hoc (docs/32 discipline).

Data provenance honesty: tau values are typical literature orders of
magnitude or corpus-internal measurements, flagged per row. No tau_env has
ever been directly measured in biology anywhere (README caveat) — this probe
therefore inherits the P3 measurement bottleneck and is expected to return
INCONCLUSIVE-SAMPLE unless enough defensible pairs exist.
"""
import json, math, os
import numpy as np
from scipy.stats import spearmanr

OUT = "results/falsification/study15_sp2_record_duration_probe"
os.makedirs(OUT, exist_ok=True)

# ---- dataset: (name, tau_env_s, tau_rec_s, provenance, flags) --------------
# flags: TUNED=record duration tuned by selection to the relevant env epoch
#        DEGENERATE=circular by construction; HETEROGENEOUS=within-system spread too large for a single c
ROWS = [
    ("E_coli_chemotaxis_adaptation", 300.0, 240.0, "lit-typical",
     ["receptor-methylation adaptation ~minutes; natural gradient decorrelation while swimming is minutes-scale"]),
    ("Stentor_conditioning_window", 1800.0, 600.0, "corpus-doc44",
     ["doc44: conditioning window collapses beyond ~10 min ITI; tau_env proxy = flow/turbulence fluctuation scale"]),
    ("Aplysia_sensitization", 300.0, 2700.0, "lit-typical",
     ["short-term sensitization trace ~45 min vs predator-encounter duration seconds-minutes"]),
    ("Yeast_pheromone_gradient_adaptation", 600.0, 900.0, "lit-typical",
     ["mating-signaling adaptation ~15 min; gradient change timescale minutes-to-tens-of-minutes"]),
    ("Arabidopsis_vernalization", 7.8e6, 7.8e6, "lit-typical", ["TUNED",
     "cold record spans exactly the winter it is read out against; seasonal cycle sets both sides"]),
    # excluded from primary statistics:
    ("Circadian_light_dark_oscillator", 86400.0, 86400.0, "degenerate",
     ["DEGENERATE", "c=1 by construction — oscillator matches its own driving cycle"]),
    ("Rodent_behavioral_tagging", 86400.0, 7200.0, "ambiguous",
     ["AMBIGUOUS", "tag window 1-3 h; relevant env epoch undefined (daily context vs weeks-long novelty)"]),
    ("Immune_memory_heterogeneity", 3.15e7, None, "heterogeneous",
     ["HETEROGENEOUS", "record spans days(influenza)-decades(measles) against annual pathogen seasonality; no single c exists"]),
    ("Mammalian_LTP_molecular_vs_behavioral", None, None, "rung-ambiguous",
     ["RUNG-MISMATCH", "molecular trace minutes vs consolidation days — rung confusion (R2 vs R4), not a pair"]),
]

PRIMARY = [r for r in ROWS if r[3] in ("lit-typical", "corpus-doc44") and r[1] is not None and r[2] is not None]
EXCLUDED = [r for r in ROWS if r not in PRIMARY]

def stats(pairs):
    envs = np.array([p[1] for p in pairs]); recs = np.array([p[2] for p in pairs])
    c = envs / recs
    out = {"n": len(pairs), "c_values": [round(float(x), 3) for x in c],
           "geometric_mean_c": float(np.exp(np.mean(np.log(c)))),
           "geo_sd_of_c": float(np.exp(np.std(np.log(c))))}
    if len(pairs) >= 4:
        rho, p = spearmanr(np.log10(envs), np.log10(recs))
        out["spearman_rho"] = float(rho); out["p_value"] = float(p)
    # robustness: +/- one decade jitter on every value, 200 draws
    rng = np.random.default_rng(15)
    flips = 0; sd_draws = []
    for _ in range(200):
        e = envs * 10 ** (rng.uniform(-1, 1, len(envs)))
        r = recs * 10 ** (rng.uniform(-1, 1, len(recs)))
        cc = e / r
        if len(pairs) >= 4:
            rho2, _ = spearmanr(np.log10(e), np.log10(r))
            flips += int((rho2 < 0.6) if out.get("spearman_rho", -9) >= 0.6 else (rho2 > 0))
        sd_draws.append(float(np.exp(np.std(np.log(cc)))))
    out["geo_sd_c_median_under_jitter"] = float(np.median(sd_draws))
    out["sign_flip_rate_under_1decade_jitter"] = flips / 200
    return out

# ---- frozen decision rules -------------------------------------------------
RULES = {
    "R1_sample_bar": "any SUPPORTED/WEAK label requires n_usable >= 6; below that -> INCONCLUSIVE-SAMPLE regardless of statistics",
    "R2_directionality": "report Spearman rho on log-log usable pairs with p; no verdict weight below the bar",
    "R3_constancy": "SUPPORTED additionally requires geometric SD of c <= 3x",
    "R4_circularity_sensitivity": "recompute excluding TUNED rows; if the directional sign flips, label CIRCULARITY-DEPENDENT and withhold directionality claim",
}

primary_stats = stats(PRIMARY)
ex_tuned = [p for p in PRIMARY if not any(f == "TUNED" for f in p[4])]
sens_stats = stats(ex_tuned) if len(ex_tuned) >= 2 else None

# apply frozen rules in order
n_usable = primary_stats["n"]
rho = primary_stats.get("spearman_rho")
gsd = primary_stats["geo_sd_of_c"]
if n_usable < 6:
    verdict = "INCONCLUSIVE-SAMPLE"
elif rho is not None and rho >= 0.6 and gsd <= 3.0:
    verdict = "SUPPORTED"
elif rho is not None and rho >= 0.4:
    verdict = "WEAK-DIRECTIONAL" if n_usable >= 6 else "INCONCLUSIVE-SAMPLE (directional signal only)"
else:
    verdict = "FALSIFIED-STRONG-FORM" if n_usable >= 6 else "INCONCLUSIVE-SAMPLE (no positive directionality)"
directionality = rho
if sens_stats and directionality is not None:
    s0, s1 = np.sign(directionality), np.sign(sens_stats["spearman_rho"])
    circularity_dependent = (s0 != s1) or abs(sens_stats["spearman_rho"]) < 0.4
else:
    circularity_dependent = False

result = {"study": "15", "prediction": "SP-2",
          "frozen_rules": RULES,
          "rule_application": {"R1_n_usable": n_usable, "bar": 6,
                                "R2_rho": rho, "R3_geo_sd_c": gsd, "constancy_bar": 3.0},
          "dataset": [
              {"name": r[0], "tau_env_s": r[1], "tau_rec_s": r[2],
               "provenance": r[3], "flags": r[4]} for r in ROWS],
          "primary_stats": primary_stats, "tuned_excluded_stats": sens_stats,
          "verdict": verdict, "directionality": None if directionality is None else float(directionality),
          "circularity_dependent": bool(circularity_dependent)}
with open(os.path.join(OUT, "results.json"), "w") as f:
    json.dump(result, f, indent=2)

print(json.dumps({k: v for k, v in result.items() if k != "dataset"}, indent=2))
print("\nn_usable =", primary_stats["n"], "(bar is 6) -> verdict:", verdict)
