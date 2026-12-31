#!/usr/bin/env python3
"""Study 23 — RG fixed-ray operator and gauge-invariant P3 defect mass (Program A, docs/52).

PRE-REGISTRATION (frozen before execution; per docs/52 Program A)
==================================================================.
Question: P3 (alpha_n = alpha_0 at every level) is currently a binary empirical premise. Two
computable invariants replace it:
  (1) The RG spectrum of the level-addition/coarse-graining operator on log-mismatch profiles —
      self-similar scaling corresponds to a fixed ray, stability to its eigenvalue structure.
  (2) A gauge-invariant defect mass D_d built from inter-level differences of weighted place
      imbalance — finite and geometrically decaying iff the adelic height bounds apply
      (adelic_nesting.lean: adelic_drift_height_bound gives |S_n| <= sum h_i under tails).
Gauge caveat, stated honestly: per-level anchor twists act as coboundaries in cochain language,
so only DIFFERENCES of level observables are invariant — mirroring Proposal 1's reindex-invariance
theorem (classification invariant under order-preserving relabelings). D_d is that observable.

Model (frozen): L = 8 levels; P = 3 places with weights w = (0.40, 0.35, 0.25); per-profile,
per-level, per-place log-mismatch u_{i,v} generated as mu*i + beta_v + N(0, tau^2) i.i.d.;
level observable t_i = sum_v w_v * u_{i,v}. Ensembles calibrated to Study 7's frozen tolerance
bands (TOL = 0.3 ~ 2x; FALS = 1.0), NOT to any new biological estimate:
  * E-p3:            mu=0,    tau=0.15          — P3 holds with noise inside TOL.
  * E-marginal:      mu=0,    tau=0.45          — straddles the tolerance band (Study 7's
                                                 INCONCLUSIVE-TOLERANCE-MAP regime).
  * E-drift:         mu=0.25, tau=0.15          — linear departure from the ray; at level 4 the
                                                 mean crosses FALS = 1.0.
  * E-place-biased:  mu=0,    beta=(0.5,-0.1,-0.66), tau=0.15 — weighted place offsets cancel
                                                 (sum w*beta = 0) so balance holds EXACTLY while
                                                 individual places deviate by up to 1.16 in log —
                                                 the ensemble-scale instantiation of "balance is
                                                 strictly weaker than self-similarity" proved in
                                                 adelic_nesting.lean.
N = 3000 profiles per ensemble, fixed seed; stdlib only (math/random/json/os).

Part 1 — merge-operator spectrum (frozen predictions):
  Coarse-graining M: v_j = (x_{2j} + x_{2j+1})/2 on length-L sequences. Decompose each profile
  into ensemble-mean m̄_i and fluctuation F (per depth, across profiles). Predictions:
    * white fluctuations around the ray contract by RMS factor 1/sqrt(2) ≈ 0.707 PER ELEMENT;
    * a linear mean slope doubles under M (depth compression); flat means stay flat.
  Frozen rules: V-S23a-1 per-element fluctuation contraction in [0.65, 0.80] for ALL ensembles;
  V-S23a-2 E-drift slope growth factor in [1.7, 2.4]; V-S23a-3 non-drift ensembles have
  |slope(m̄)| < 0.05 (flat-ray check).

Part 2 — defect mass (frozen; scale-aware thresholds derived BEFORE verdict recording):
  Per profile: d_i = t_{i+1} - t_i; D_d = sum_i |d_i|; report median + IQR across profiles.
  Ensemble-level tail exponent p̂ from log-linear regression of |d̄_i| on i over entries above
  a 0.02*max floor (descriptive, not pass/fail).
  Noise-floor bound derived from the generative model: per-place noise tau gives level observable
  std sigma_t = tau*sqrt(sum_v w_v^2); differences of independent levels give std sigma_d =
  sqrt(2)*sigma_t; hence B_noise := (L-1) * sqrt(2) * tau * sqrt(sum w_v^2) is the expected
  defect-mass scale for a pure-noise ensemble. Frozen rules:
    V-S23b passes iff median D_d <= B_noise for E-p3 AND E-place-biased, AND
                   median D_d(E-drift) >= 2 * max(median D_d of those two ensembles)
    — internal-separation form: no arbitrary drift multiplier; the margin is measured, not assumed.
  V-S23c passes iff E-place-biased satisfies V-S23b despite max per-place spread >= 0.8 log-units.
Any rule failure -> INVALID-INSTRUMENTATION verbatim naming the failing axis; no in-place retuning
(docs/35 discipline). Determinism: byte-reproducible for verify.sh wiring once verdicts are meaningful.

PRE-RECORDING CORRECTIONS (documented, both fixed BEFORE any verdict was recorded or committed):
  * The first draft's V-S23a-1 pooled the squared sums over unequal element counts (L merged vs L
    original), conflating "half as many values" with per-element variance shrinkage and predicting
    0.5 instead of the theoretical 1/sqrt(2). Corrected to per-element normalization; derivation
    shown above. This is an estimator-bug fix, not a rule change: the intended criterion (per-element
    contraction against the exact prediction) was always what V-S23a-1 meant.
  * The first draft's V-S23b used arbitrary constants (0.5 / 1.0) that ignored each ensemble's own
    noise floor — mis-specified against its generative model, exactly Study 18's erratum pattern.
    Replaced by the theory-derived B_noise bound and an internal-separation drift rule before any
    execution result influenced them (the constants were never committed or published).
"""

import json
import math
import os
import random

SEED = 20261231
N_PROFILES = 3000
L = 8
W = (0.40, 0.35, 0.25)
ENSEMBLES = {
    "E-p3":           {"mu": 0.0,   "tau": 0.15, "beta": None},
    "E-marginal":     {"mu": 0.0,   "tau": 0.45, "beta": None},
    "E-drift":        {"mu": 0.25,  "tau": 0.15, "beta": None},
    "E-place-biased": {"mu": 0.0,   "tau": 0.15, "beta": (0.5, -0.1, -0.66)},
}
FLAT_SLOPE_MAX = 0.05
CONTRACTION_BAND = (0.65, 0.80)
SLOPE_GROWTH_BAND = (1.7, 2.4)
SPREAD_MIN = 0.8


def gen_profiles(ens, rng):
    """Return list of N profiles; each profile is a length-L list of level observables t_i."""
    mu, tau, beta = ens["mu"], ens["tau"], ens.get("beta")
    out = []
    for _ in range(N_PROFILES):
        prof = []
        for i in range(L):
            base = mu * i
            t = 0.0
            for v, wv in enumerate(W):
                bv = beta[v] if beta else 0.0
                t += wv * (base + bv + rng.gauss(0.0, tau))
            prof.append(t)
        out.append(prof)
    return out


def slope(xs_ys):
    n = len(xs_ys)
    mx = sum(p[0] for p in xs_ys) / n
    my = sum(p[1] for p in xs_ys) / n
    sxx = sum((p[0] - mx) ** 2 for p in xs_ys)
    if abs(sxx) < 1e-12:
        return 0.0
    return sum((p[0] - mx) * (p[1] - my) for p in xs_ys) / sxx


def merge(seq):
    return [(seq[2 * j] + seq[2 * j + 1]) / 2.0 for j in range(len(seq) // 2)]


def part1(profiles, name):
    mbar = [sum(p[i] for p in profiles) / len(profiles) for i in range(L)]
    fluct = [[p[i] - mbar[i] for i in range(L)] for p in profiles]
    # PER-ELEMENT fluctuation contraction under M (normalized by element counts, not raw sums):
    n_prof = len(profiles)
    num_mean = sum(merge(f)[j] ** 2 for f in fluct for j in range(L // 2)) / (n_prof * (L // 2))
    den_mean = sum(x * x for f in fluct for x in f) / (n_prof * L)
    c_var = math.sqrt(num_mean / den_mean) if den_mean > 0 else float("nan")
    sl_before = slope(list(enumerate(mbar)))
    m_merged = merge(mbar)
    sl_after = slope(list(enumerate(m_merged)))
    growth = (sl_after / sl_before) if abs(sl_before) > 1e-9 else None
    return {"ensemble": name, "mean_profile": [round(x, 4) for x in mbar],
            "slope_mean": sl_before, "slope_merged": sl_after,
            "slope_growth_factor": growth, "fluct_contraction_pooled": c_var}


def part2(profiles):
    dds = []
    for p in profiles:
        ds = [abs(p[i + 1] - p[i]) for i in range(L - 1)]
        dds.append(sum(ds))
    dds.sort()
    med = dds[len(dds) // 2]
    q_lo = dds[int(0.25 * len(dds))]
    q_hi = dds[int(0.75 * len(dds))]
    # ensemble-mean tail exponent (descriptive)
    mbar = [sum(p[i] for p in profiles) / len(profiles) for i in range(L)]
    dm = [abs(mbar[i + 1] - mbar[i]) for i in range(L - 1)]
    floor = 0.02 * max(dm)
    pts = [(i, math.log(v)) for i, v in enumerate(dm) if v > floor]
    p_hat = slope(pts) if len(pts) >= 3 else None
    return {"D_d_median": med, "D_d_iqr": [q_lo, q_hi],
            "ensemble_mean_D_d": sum(dm), "tail_exponent_phat": p_hat,
            "n_profiles": len(profiles)}


def main():
    rng = random.Random(SEED)
    results = {}
    for name, ens in ENSEMBLES.items():
        profiles = gen_profiles(ens, rng)
        p1 = part1(profiles, name)
        p2 = part2(profiles)
        if ens.get("beta"):
            bmax = max(max(ens["beta"]) - min(ens["beta"]), 0.0) * 1.0
            # per-place spread in log units (weighted offsets cancel; raw spread is the point)
            p2["place_spread_log"] = max(ens["beta"]) - min(ens["beta"])
        results[name] = {"params": ens, "part1": p1, "part2": p2}

    # ---- frozen verdict rules ----
    a1_ok = all(CONTRACTION_BAND[0] <= r["part1"]["fluct_contraction_pooled"] <= CONTRACTION_BAND[1]
                for r in results.values())
    drift_growth = results["E-drift"]["part1"]["slope_growth_factor"]
    a2_ok = drift_growth is not None and SLOPE_GROWTH_BAND[0] <= drift_growth <= SLOPE_GROWTH_BAND[1]
    flat_ok = all(abs(r["part1"]["slope_mean"]) < FLAT_SLOPE_MAX
                  for k, r in results.items() if k != "E-drift")
    v_s23a = a1_ok and a2_ok and flat_ok

    def noise_bound(name):
        tau = ENSEMBLES[name]["tau"]
        return (L - 1) * math.sqrt(2.0) * tau * math.sqrt(sum(wv ** 2 for wv in W))

    b_p3 = results["E-p3"]["part2"]["D_d_median"] <= noise_bound("E-p3")
    b_pb = results["E-place-biased"]["part2"]["D_d_median"] <= noise_bound("E-place-biased")
    med_p3 = results["E-p3"]["part2"]["D_d_median"]
    med_pb = results["E-place-biased"]["part2"]["D_d_median"]
    med_drift = results["E-drift"]["part2"]["D_d_median"]
    b_sep = med_drift >= 2.0 * max(med_p3, med_pb)
    v_s23b = b_p3 and b_pb and b_sep
    for name in ENSEMBLES:
        results[name]["part2"]["B_noise_bound"] = noise_bound(name)

    c_ok = (results["E-place-biased"]["part2"].get("place_spread_log", 0.0) >= SPREAD_MIN) and b_pb
    v_s23c = c_ok

    fails = []
    if not a1_ok:
        fails.append("V-S23a-1 contraction band")
    if not a2_ok:
        fails.append("V-S23a-2 drift slope growth")
    if not flat_ok:
        fails.append("V-S23a-3 flat-ray check")
    if not v_s23b:
        fails.append("V-S23b defect-mass separation (p3<=B_noise: %s, place-biased<=B_noise: %s, "
                     "drift>=2x max: %s)" % (b_p3, b_pb, b_sep))
    if not v_s23c:
        fails.append("V-S23c balance-weaker-than-self-similarity")
    verdict = "SUPPORTED" if not fails else "INVALID-INSTRUMENTATION — " + "; ".join(fails)

    summary = {
        "study": "study23_rg_fixed_ray_defect_class",
        "type": "FORMAL-INVARIANT PRE-REGISTRATION (Program A, docs/52)",
        "seed": SEED, "n_profiles": N_PROFILES, "L": L, "place_weights": W,
        "verdict_rules": {"V-S23a": v_s23a, "V-S23b": v_s23b, "V-S23c": v_s23c},
        "verdict": verdict,
        "invariant_definitions": {
            "D_d": "sum_i |t_{i+1} - t_i| per profile; gauge-invariant under common re-anchoring",
            "tail_exponent_phat": "log-linear slope of ensemble-mean |d_i| (descriptive)",
        },
        "empirical_weight": "synthetic ensembles calibrated to Study 7 frozen tolerance bands; no new biology",
    }

    outdir = os.path.join(os.path.dirname(__file__), "..", "results", "falsification",
                          "study23_rg_fixed_ray_defect_class")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "results.json"), "w") as f:
        json.dump({"summary": summary, "ensembles": results}, f, indent=1)

    print(json.dumps(summary, indent=1))
    for name in ENSEMBLES:
        r = results[name]
        print("%-16s c_var=%.4f slope=%+.4f growth=%s D_d_med=%.3f IQR=%s p_hat=%s" % (
            name,
            r["part1"]["fluct_contraction_pooled"],
            r["part1"]["slope_mean"],
            ("%.2f" % r["part1"]["slope_growth_factor"]) if r["part1"]["slope_growth_factor"] else "None",
            r["part2"]["D_d_median"],
            [round(x, 3) for x in r["part2"]["D_d_iqr"]],
            ("%.2f" % r["part2"]["tail_exponent_phat"]) if r["part2"]["tail_exponent_phat"] is not None else "None"))


if __name__ == "__main__":
    main()
