#!/usr/bin/env python3
"""Study 28 — gate-removal ablation of Study 26 nu-selectivity (VERDICT-BEARING).

Owner-directed follow-up to docs/59 amendment V2. Question: is Study 26's slow-fade
leakage boundary (nu* = 0.05) GATING-CAUSED, or does it survive without the gate?

FROZEN RULE (docs/59 Part IV V2, committed before this study ran; not editable now):
  Verdict SUPPORTED iff ALL of:
    (a) selectivity fires in the gated arm at both offsets d in {2,14}:
        slow_drop >= noise_bar AND slow_drop - fast_plateau >= noise_bar
        (slow = nu in {0.05,0.10}; fast plateau = mean over nu in {0.20,0.35,0.60});
    (b) removing the gate DESTROYS selectivity: ungated slow_drop < noise_bar at both d;
    (c) measured steady-state carryover outside the active footprint stays < 0.06
        at every nu (S4 predicted bounded accumulation; this measures it in-sim).
  If (a) holds but selectivity PERSISTS ungated -> channel (ii) needs re-specification.
  If carryover >= 0.06 anywhere -> the S4 bound does not transfer to the sim; record
  and downgrade to INCONCLUSIVE with mechanism note.
noise_bar = 2 x mean seed SD, recomputed in this study from its own seeds.

Consistency gate: gated/ungated retentions must reproduce Study 26's committed JSON
(results/models/scad_trace_interleaving.json) exactly at d in {2,14}; a mismatch aborts.

V2a observable hygiene: raw retention is a ratio and can exceed 1 (Study 27 overshoots);
this study additionally reports the bounded additive observable protective_gain =
gated - ungated. No verdict uses any observable that can leave [0, inf) unflagged.

Deterministic (fixed seeds via Study 26's experiment()). Run:
  python3 formal/scad_study28_gate_removal.py
Writes: results/models/scad_study28_gate_removal.{json,png}
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scad_trace_interleaving import (experiment, propagate, seed_footprint, N, NA,
                                     WAVE_STEPS, SEEDS)

D_GRID = (2, 14)
NU_SLOW = (0.05, 0.10)
NU_FAST = (0.20, 0.35, 0.60)
CARRYOVER_CAP = 0.06   # frozen in docs/59 V2

def instrumented_run(seed, d, nu):
    """Mirror of Study 26 experiment() that also records steady-state carryover.
    Carryover per cycle = max residual mass on sites OUTSIDE the active footprint,
    measured after the wave step (what will gate the NEXT block's updates)."""
    import random
    from scad_trace_interleaving import BETA, ETA, G_TASK, M_THRESH, CONFLICT
    A_sites = list(range(0, NA))
    B_sites = list(range(d, d + NA))
    core_lo, core_hi = d + 3, min(d + NA, N)
    tA = lambda i: 1.0 if i < NA else 0.0
    tB = lambda i: 1.0 if core_lo <= i < core_hi else CONFLICT
    rng = random.Random(seed)
    w = [0.0] * N; M = [0.0] * N
    carries = []
    def block(sites, target_fn):
        hi = sites[-1] + 1
        if rng is not None:
            hi = max(sites[0] + 2, int(hi * rng.uniform(0.75, 1.0)))
        seed_footprint(M, sites[0], hi)
        for i in range(N):
            if M[i] <= M_THRESH:
                continue
            w[i] += ETA * G_TASK * (target_fn(i) - w[i])
        for _ in range(WAVE_STEPS):
            nonlocal_M = propagate(M, nu)
            M[:] = nonlocal_M
        carries.append(max([M[i] for i in range(N) if i not in sites], default=0.0))
    for _ in range(30):
        block(A_sites, tA)
    before = sum(w[i] for i in A_sites) or 1e-9
    for _ in range(60):
        block(B_sites, tB)
    steady = carries[-20:]                      # last 20 B-phase cycles
    return sum(w[i] for i in A_sites) / before, max(steady), sum(steady) / len(steady)

def arm_stats(d, nu, gate):
    vals = [experiment(s, d, nu, gate)[0] for s in range(SEEDS)]
    mu = sum(vals) / SEEDS
    sd = (sum((v - mu) ** 2 for v in vals) / SEEDS) ** 0.5
    return mu, sd

def main():
    os.makedirs("results/models", exist_ok=True)
    # --- consistency gate vs Study 26 committed artifact -------------------
    s26 = json.load(open(os.path.join(os.path.dirname(__file__), "..",
                                      "results", "models",
                                      "scad_trace_interleaving.json")))
    for d in D_GRID:
        for nu in sorted(set(NU_SLOW) | set(NU_FAST)):
            key = "%d_%s" % (d, nu)
            mg, _ = arm_stats(d, nu, True)
            mu_, _ = arm_stats(d, nu, False)
            # Study 26 JSON stores round(v,4); compare at that precision
            assert round(mg, 4) == s26["retention_lattice"][key], (key, mg, "lattice")
            assert round(mu_, 4) == s26["retention_global"][key], (key, mu_, "global")
    # --- selectivity per arm ----------------------------------------------
    sel = {}
    sds = []
    for d in D_GRID:
        gated = {nu: arm_stats(d, nu, True) for nu in sorted(set(NU_SLOW) | set(NU_FAST))}
        ungated = {nu: arm_stats(d, nu, False) for nu in sorted(set(NU_SLOW) | set(NU_FAST))}
        sds += [gated[nu][1] for nu in gated] + [ungated[nu][1] for nu in ungated]
        def drops(tab):
            slow = sum(tab[nu][0] for nu in NU_SLOW) / len(NU_SLOW)
            fast = sum(tab[nu][0] for nu in NU_FAST) / len(NU_FAST)
            return tab[0.60][0], slow, fast
        g_hi, g_slow, g_fast = drops(gated)
        u_hi, u_slow, u_fast = drops(ungated)
        sel[d] = {
            "gated": {"ret_nu060": round(g_hi, 4), "slow_mean": round(g_slow, 4),
                      "fast_plateau": round(g_fast, 4),
                      "slow_drop": round(g_hi - g_slow, 4),
                      "selectivity_gap": round((g_hi - g_slow) - (g_hi - g_fast), 4)},
            "ungated": {"ret_nu060": round(u_hi, 4), "slow_mean": round(u_slow, 4),
                        "fast_plateau": round(u_fast, 4),
                        "slow_drop": round(u_hi - u_slow, 4)},
            "protective_gain_at_slow_fade": round(g_slow - u_slow, 4),  # V2a bounded observable
        }
    noise_bar = 2 * (sum(sds) / len(sds))
    # --- steady-state carryover measurement (frozen condition c) -----------
    carry = {}
    for d in D_GRID:
        carry[d] = {}
        for nu in sorted(set(NU_SLOW) | set(NU_FAST)):
            rows = [instrumented_run(s, d, nu) for s in range(SEEDS)]
            carry[d][str(nu)] = {"max_over_seeds": round(max(r[1] for r in rows), 4),
                                 "mean_over_seeds": round(sum(r[2] for r in rows) / SEEDS, 4)}
    max_carry = max(v["max_over_seeds"] for d in carry for v in carry[d].values())
    # --- frozen rule evaluation --------------------------------------------
    cond_a = all(sel[d]["gated"]["slow_drop"] >= noise_bar and
                 sel[d]["gated"]["selectivity_gap"] >= noise_bar for d in D_GRID)
    cond_b = all(sel[d]["ungated"]["slow_drop"] < noise_bar for d in D_GRID)
    cond_c = max_carry < CARRYOVER_CAP
    if cond_a and cond_b and cond_c:
        verdict = "SUPPORTED"
        branch = "nu-selectivity is GATING-CAUSED (destroyed by gate removal; carryover bounded)"
    elif cond_a and not cond_b:
        verdict = "NOT-SUPPORTED"
        branch = "selectivity PERSISTS ungated -> channel (ii) needs re-specification"
    else:
        verdict = "INCONCLUSIVE"
        branch = "carryover bound does not transfer to sim" if not cond_c else "gated selectivity did not fire"
    out = {"study": 28, "verdict": verdict, "branch": branch,
           "frozen_rule_source": "docs/59 Part IV V2 (committed before execution)",
           "noise_bar_2sd": round(noise_bar, 6), "carryover_cap": CARRYOVER_CAP,
           "max_measured_carryover": max_carry,
           "conditions": {"a_gated_selectivity": cond_a, "b_destroyed_ungated": cond_b,
                          "c_carryover_bounded": cond_c},
           "selectivity": sel, "steady_state_carryover": carry,
           "observable_hygiene": "raw retention is a ratio (may exceed 1); protective_gain = gated - ungated reported alongside",
           "consistency_gate": "reproduced Study 26 committed retentions exactly at d in {2,14}"}
    with open("results/models/scad_study28_gate_removal.json", "w") as f:
        json.dump(out, f, indent=1)
    # --- small PNG ----------------------------------------------------------
    try:
        from PIL import Image, ImageDraw
        img = Image.new("RGB", (760, 420), "white")
        dr = ImageDraw.Draw(img)
        dr.text((20, 15), "Study 28: nu-selectivity gated vs ungated (d=2 / d=14)", fill="black")
        y = 60
        for d in D_GRID:
            g = sel[d]["gated"]; u = sel[d]["ungated"]
            dr.text((20, y), "d=%d gated:   slow_drop=%.3f  gap=%.3f" % (d, g["slow_drop"], g["selectivity_gap"]), fill="#1a7")
            dr.text((400, y), "ungated:     slow_drop=%.3f  ret=%.2f flat" % (u["slow_drop"], u["ret_nu060"]), fill="#c33")
            y += 28
        dr.text((20, y + 10), "noise_bar=%.4f   max carryover=%.4f (< %.2f)   verdict: %s"
                % (noise_bar, max_carry, CARRYOVER_CAP, verdict), fill="black")
        img.save("results/models/scad_study28_gate_removal.png")
    except ImportError:
        pass
    print(json.dumps({"verdict": verdict, "branch": branch, "conditions": out["conditions"],
                      "max_carryover": max_carry}, indent=1))

if __name__ == "__main__":
    main()
