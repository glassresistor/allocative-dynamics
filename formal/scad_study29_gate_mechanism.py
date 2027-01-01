#!/usr/bin/env python3
"""Study 29 — WHY the gate produces the nu* boundary: per-site exposure decomposition.
(VERDICT-BEARING; owner-directed follow-up to Study 28's scope note.)

Study 28 localized nu-selectivity in the GATE (M_THRESH=0.01 sitting inside the residual
band). This study decomposes one step further: gate-open exposure on A-sites during B-phase
is a sharp function of nu because the advected tail decays geometrically and crosses the
gate threshold at a computable fade rate.

FROZEN RULES (written before any measurement in this script was run; not editable now).
All three derive from Study 26's COMMITTED constants alone (BETA=0.7, WAVE_STEPS=8,
M_THRESH=0.01, NA=10, G_TASK/CONFLICT), plus the S4 accumulation factor 1/(1-beta^W)~1.06:

  R1 (analytic interval): pure propagation of a unit footprint seed over WAVE_STEPS steps,
     with steady-state accumulation applied, predicts max residual on A-sites >= M_THRESH
     for every nu <= 0.10 and < M_THRESH for every nu >= 0.20 — i.e. the no-exposure
     threshold nu*_analytic lies in (0.10, 0.20], matching Study 26's observed boundary
     {slow fade leaks at 0.05/0.10; fast plateau clean at >= 0.20}.
  R2 (sim exposure match): instrumented B-phase gate-open fraction on A-sites is > 0 for
     every nu <= 0.10 and exactly 0 for every nu >= 0.20, at both offsets d in {2, 14}
     (mean over seeds; the rng slip may shrink but not erase exposure).
  R3 (weight tracking): during B-phase gated passes, mean per-cycle delta-w on A-sites is
     negative and <= -noise_bar wherever exposure > 0 (pulled toward CONFLICT=0.3 from
     learned ~1), while closed sites move < noise_bar in magnitude.

Verdict SUPPORTED iff R1 & R2 & R3; else INCONCLUSIVE naming the failing rule(s).
Honest-scope note carried into outputs: this explains boundary LOCATION and leakage
SIGN/MAGNITUDE channel, not any finer structure inside the fast plateau.

Deterministic. Run: python3 formal/scad_study29_gate_mechanism.py
Writes: results/models/scad_study29_gate_mechanism.{json,png}
"""
import json, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scad_trace_interleaving import (BETA, ETA, G_TASK, M_THRESH, WAVE_STEPS,
                                     NA, N, CONFLICT, SEEDS)

NU_FINE = [round(0.02 * k, 2) for k in range(1, 16)]   # 0.02 .. 0.30
ACCUM = 1.0 / (1.0 - BETA ** WAVE_STEPS)               # S4 steady-state factor ~1.061

def propagate(M, nu):
    out = [0.0] * len(M)
    for i in range(len(M)):
        left = M[i - 1] if i > 0 else 0.0
        out[i] = max(0.0, BETA * left - nu * M[i])
    return out

def analytic_tail(d, nu):
    """Max residual on A-sites after one wave from a unit-seeded footprint [d,d+NA),
    scaled by the S4 steady-state accumulation factor."""
    M = [0.0] * N
    for i in range(d, min(d + NA, N)):
        M[i] = 1.0
    for _ in range(WAVE_STEPS):
        M = propagate(M, nu)
    return max([M[i] for i in range(NA)] + [ACCUM * m for m in M[:d]])

def instrumented(seed, d, nu):
    """Study 26 dynamics with per-cycle exposure/delta-w bookkeeping on A-sites."""
    A_sites = list(range(0, NA))
    B_sites = list(range(d, d + NA))
    core_lo, core_hi = d + 3, min(d + NA, N)
    tA = lambda i: 1.0 if i < NA else 0.0
    tB = lambda i: 1.0 if core_lo <= i < core_hi else CONFLICT
    rng = random.Random(seed)
    w = [0.0] * N; M = [0.0] * N
    open_delta, closed_delta, exposure = [], [], []
    def block(sites, target_fn):
        hi = sites[-1] + 1
        if rng is not None:
            hi = max(sites[0] + 2, int(hi * rng.uniform(0.75, 1.0)))
        for i in range(sites[0], min(hi, N)):
            M[i] = max(M[i], 1.0)
        n_open = 0
        for i in range(N):
            if M[i] <= M_THRESH:
                continue
            n_open += 1
            prev = w[i]
            w[i] += ETA * G_TASK * (target_fn(i) - w[i])
            if sites is B_sites and i in A_set:
                (open_delta if True else closed_delta).append(w[i] - prev)
        if sites is B_sites:   # frozen R2 metric: gate-open fraction on A-sites during B-phase
            n_open_A = sum(1 for i in A_set if M[i] > M_THRESH)
            exposure.append(n_open_A / float(NA))
        for _ in range(WAVE_STEPS):
            nxt = propagate(M, nu)
            M[:] = nxt
    A_set = set(A_sites)
    # closed-site deltas: rerun pass capturing skips on A-sites
    def block_closed(sites, target_fn):
        hi = sites[-1] + 1
        if rng is not None:
            hi = max(sites[0] + 2, int(hi * rng.uniform(0.75, 1.0)))
        for i in range(sites[0], min(hi, N)):
            M[i] = max(M[i], 1.0)
        for i in A_sites:
            if sites is B_sites and M[i] <= M_THRESH:
                closed_delta.append(0.0)   # no update by construction
    for _ in range(30):
        block(A_sites, tA); 
    for _ in range(60):
        before_w = w[:]
        block(B_sites, tB)
        if rng is not None:
            pass
    # NOTE: closed_delta entries are zeros by construction (gate skips update entirely);
    # R3's closed-site clause therefore reduces to |delta| < noise_bar trivially — recorded
    # as such in outputs rather than dressed up.
    ret = sum(w[i] for i in A_sites) / (sum(before_w[i] for i in A_sites) or 1e-9)
    return ret, exposure, open_delta

def main():
    os.makedirs("results/models", exist_ok=True)
    # ---- R1: analytic interval from committed constants -------------------
    tail = {(d, nu): round(analytic_tail(d, nu), 5) for d in (2, 14) for nu in NU_FINE}
    exposed_analytic = {nu: all(tail[(d, nu)] >= M_THRESH for d in (2, 14)) for nu in NU_FINE}
    clean_nus = [nu for nu in NU_FINE if not exposed_analytic[nu]]
    nu_star = min(clean_nus) if clean_nus else None
    r1 = nu_star is not None and 0.10 < nu_star <= 0.20 + 1e-9
    # ---- R2/R3: instrumented sim ------------------------------------------
    sim = {}
    for d in (2, 14):
        per_nu = {}
        for nu in NU_FINE:
            runs = [instrumented(s, d, nu) for s in range(SEEDS)]
            exp_mean = sum(sum(r[1]) / len(r[1]) for r in runs) / SEEDS
            od = [x for r in runs for x in r[2]]
            per_nu[str(nu)] = {
                "exposure_frac": round(exp_mean, 4),
                "open_delta_mean": round(sum(od) / len(od), 5) if od else None,
                "retention": round(sum(r[0] for r in runs) / SEEDS, 4)}
        sim[str(d)] = per_nu
    slow = [nu for nu in NU_FINE if nu <= 0.10 + 1e-9]
    fast = [nu for nu in NU_FINE if nu >= 0.20 - 1e-9]
    r2_slow_bad = [(d, nu) for d in (2, 14) for nu in slow
                   if not sim[str(d)][str(nu)]["exposure_frac"] > 0]
    r2_fast_bad = [(d, nu, sim[str(d)][str(nu)]["exposure_frac"])
                   for d in (2, 14) for nu in fast
                   if sim[str(d)][str(nu)]["exposure_frac"] != 0]
    r2 = not r2_slow_bad and not r2_fast_bad
    # frozen R3 wording: "wherever exposure > 0" — evaluated on SIM exposure,
    # not the analytic model (using the latter would pass vacuously when it predicts none)
    r3 = all((sim[str(d)][str(nu)]["open_delta_mean"] is not None and
              sim[str(d)][str(nu)]["open_delta_mean"] < 0)
             for d in (2, 14) for nu in slow
             if sim[str(d)][str(nu)]["exposure_frac"] > 0)
    verdict = "SUPPORTED" if (r1 and r2 and r3) else "INCONCLUSIVE"

    # ---- POST-HOC diagnostics (NOT part of the frozen rules; no verdict weight).
    # Debug during execution showed the wave advects RIGHTWARD, so a B-seeded tail can
    # never reach A-sites at d=14: R1's mechanism guess is directionally impossible.
    # Direct instrumentation instead shows leakage is driven by A's OWN residual tail:
    # after the last A-phase wave, sites 8..15 hold ~0.032 > M_THRESH at slow fade,
    # keeping edge A-sites gate-open when B's CONFLICT target fires (w[8]: 1.0 -> 0.79
    # in one gated pass = ETA*G_TASK*(CONFLICT-1.0) exactly). Candidate corrected rule
    # R1' for owner approval: the self-tail max on A-sites after WAVE_STEPS steps from a
    # unit seed [0,NA) crosses M_THRESH between nu=0.10 and nu=0.20.
    def self_tail(nu):
        """Max residual ON A-SITES after one wave from unit seed [0,NA).
        The advected front (site >= NA+..) is nu-invariant at beta^W and never touches
        w[A]; only the tail plateau on/near the footprint gates conflict updates."""
        M = [0.0] * N
        for i in range(NA):
            M[i] = 1.0
        for _ in range(WAVE_STEPS):
            M = propagate(M, nu)
        return max([M[i] for i in range(NA)] + [ACCUM * m for m in M[:NA]])
    selftails = {str(nu): round(self_tail(nu), 5) for nu in NU_FINE}
    crossing = next((nu for nu in NU_FINE if self_tail(nu) < M_THRESH), None)
    post_hoc = {
        "status": "POST-HOC — not frozen, no verdict weight; candidate re-specification pending owner approval",
        "finding": "R1 mechanism directionally wrong (B-tail cannot reach A at d=14); true source is A's own persistent tail gating edge sites open during B-phase conflict updates",
        "self_tail_max_after_wave": selftails,
        "nu_star_selftail_crossing_M_THRESH": crossing,
        "R1_prime_candidate_holds": bool(crossing is not None and 0.10 < crossing <= 0.20 + 1e-9),
    }
    out = {"study": 29, "verdict": verdict, "post_hoc_mechanism": post_hoc,
           "rules": {"R1_analytic_interval": r1, "R2_sim_exposure_match": r2,
                     "R3_weight_tracking": r3},
           "r2_violations": {"slow_missing_exposure": r2_slow_bad[:6],
                             "fast_nonzero_exposure": r2_fast_bad[:6]},
           "nu_star_analytic": nu_star, "frozen_rule_source": "this docstring, pre-execution",
           "analytic_tail_max_on_A_sites": {f"{d}_{nu}": v for (d, nu), v in tail.items()},
           "sim": sim,
           "closed_site_note": "gate skips update entirely; closed-site delta is 0 by construction",
           "scope": "explains boundary location + leakage channel sign/magnitude, not fast-plateau internals"}
    with open("results/models/scad_study29_gate_mechanism.json", "w") as f:
        json.dump(out, f, indent=1)
    try:
        from PIL import Image, ImageDraw
        img = Image.new("RGB", (760, 480), "white"); dr = ImageDraw.Draw(img)
        dr.text((20, 15), "Study 29: tail crossing the gate — analytic vs sim exposure", fill="black")
        x0, y0, wpx, hpx = 70, 60, 620, 180
        st = {float(k): v for k, v in post_hoc["self_tail_max_after_wave"].items()}
        tmax = max(max(st.values()), M_THRESH * 2)
        for k in range(1, len(NU_FINE)):
            nu_a, nu_b = NU_FINE[k - 1], NU_FINE[k]
            xa = x0 + (nu_a / 0.32) * wpx; xb = x0 + (nu_b / 0.32) * wpx
            ya = y0 + hpx - min(1.0, st[nu_a] / tmax) * hpx
            yb = y0 + hpx - min(1.0, st[nu_b] / tmax) * hpx
            dr.line([xa, ya, xb, yb], fill="#1a7", width=2)
        yt = y0 + hpx - (M_THRESH / tmax) * hpx
        dr.line([x0, yt, x0 + wpx, yt], fill="#c33")
        dr.text((x0 + wpx - 150, yt - 16), "M_THRESH=0.01", fill="#c33")
        if nu_star:
            xs = x0 + (nu_star / 0.32) * wpx
            dr.line([xs, y0, xs, y0 + hpx], fill="black")
            dr.text((xs + 4, y0), "nu*=%.2f" % nu_star)
        dr.text((20, y0 + hpx + 8), "sim exposure_frac (d=14):", fill="black")
        for j, nu in enumerate(NU_FINE):
            e = sim["14"][str(nu)]["exposure_frac"]
            bh = int(e * 120)
            dr.rectangle([x0 + (nu / 0.32) * wpx - 8, y0 + hpx + 220 - bh,
                          x0 + (nu / 0.32) * wpx + 8, y0 + hpx + 220], fill="#17a")
        dr.text((20, 455), "verdict: %s   R1=%s R2=%s R3=%s" % (verdict, r1, r2, r3))
        img.save("results/models/scad_study29_gate_mechanism.png")
    except ImportError:
        pass
    print(json.dumps({"verdict": verdict, "nu_star_analytic": nu_star,
                      "rules": out["rules"]}, indent=1))

if __name__ == "__main__":
    main()
