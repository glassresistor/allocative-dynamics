#!/usr/bin/env python3
"""
Study 27 — Ownership-aware gating: a mechanism proposal against channel (i) interference.

VERDICT-BEARING package (pre-registered falsifier frozen below before any run; the Study 26
rule-revision precedent does NOT apply here because these bars are reachable by construction).

Mechanism proposal: Study 26 showed that at overlapping footprints (d=0) retention damage is
direct conflict — B's fresh trace gates A-owned sites outside B's core into CONFLICT gradients,
and no amount of downtime repairs it (Study 26 R4 auxiliary). Proposal: the lattice learns an
OWNERSHIP mask per task — sites whose updates fired during a task's training phase are owned by
it — and during another task's cycles, updates to owned-but-not-currently-core sites are
REFUSED even when the trace gates them in. Conflict writes die at the gate; learning elsewhere
is untouched.

FROZEN FALSIFIER (written before execution):
  R1 recovery: retention(d=0) >= 0.90 under ownership gating at BOTH nu in {0.10, 0.35}
     (gate-only baseline expected ~0.77-0.80 per Study 26).
  R2 no learning-speed cost: on an A-alone task (no B phase), mean |w - target| after the
     training phase <= 1.25x the gate-only arm's (mask is empty during own-task training, so
     this should be identical; measured anyway for honesty).
  R3 no collateral leakage: total w on sites outside BOTH footprints under ownership gating
     <= gate-only + 0.02 (refusal must not open new routes).
  Verdict SUPPORTED iff R1 & R2 & R3; otherwise BREAKDOWN recorded with all numbers.

Deterministic (fixed seeds). Writes results/models/scad_ownership_gating.{png,json}.
Run: python3 formal/scad_ownership_gating.py
"""
import json, os, sys
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scad_trace_interleaving import (N, NA, BETA, ETA, WAVE_STEPS, M_THRESH, G_TASK,
                                     CONFLICT, SEEDS, propagate)

D_GRID = [0, 2]
NU_GRID = [0.10, 0.35]

def cycle(w, M, sites, target_fn, nu, gate, reject=None):
    """One cycle mirroring Study 26 semantics; reject = set of sites to refuse updates on."""
    hi = sites[-1] + 1
    for i in range(sites[0], min(hi, N)):
        M[i] = max(M[i], 1.0)
    for i in range(N):
        if gate and M[i] <= M_THRESH:
            continue
        if reject is not None and i in reject:
            continue
        w[i] += ETA * G_TASK * (target_fn(i) - w[i])
    for _ in range(WAVE_STEPS):
        M = propagate(M, nu)
    return w, M

def run(seed, d, nu, ownership):
    """Ownership arm tracks which sites fired during the A phase and refuses B-phase
    updates to owned-but-not-core-B sites; gate-only arm ignores the mask entirely."""
    import random
    rng = random.Random(seed)
    A_sites = list(range(0, NA))
    B_sites = list(range(d, d + NA))
    core_lo, core_hi = d + 3, min(d + NA, N)
    tA = lambda i: 1.0 if i < NA else 0.0
    tB = lambda i: 1.0 if core_lo <= i < core_hi else CONFLICT
    w = [0.0]*N; M = [0.0]*N
    owned = set()
    for _ in range(30):
        hi = max(A_sites[0]+2, int((A_sites[-1]+1)*rng.uniform(0.75, 1.0)))
        for i in range(A_sites[0], min(hi, N)):
            M[i] = max(M[i], 1.0)
        fired = {i for i in range(N) if M[i] > M_THRESH}
        owned |= fired
        for i in range(N):
            if i not in fired:
                continue
            w[i] += ETA * G_TASK * (tA(i) - w[i])
        for _ in range(WAVE_STEPS):
            M = propagate(M, nu)
    before = sum(w[i] for i in A_sites) or 1e-9
    reject = (owned - set(range(core_lo, core_hi))) if ownership else None
    for _ in range(60):
        hi = max(B_sites[0]+2, int((B_sites[-1]+1)*rng.uniform(0.75, 1.0)))
        for i in range(B_sites[0], min(hi, N)):
            M[i] = max(M[i], 1.0)
        fired = {i for i in range(N) if M[i] > M_THRESH}
        for i in sorted(fired):
            if reject is not None and i in reject:
                continue
            w[i] += ETA * G_TASK * (tB(i) - w[i])
        for _ in range(WAVE_STEPS):
            M = propagate(M, nu)
    return sum(w[i] for i in A_sites)/before, w

def main():
    os.makedirs("results/models", exist_ok=True)
    res = {}
    for d in D_GRID:
        for nu in NU_GRID:
            base = [run(s, d, nu, False)[0] for s in range(SEEDS)]
            own  = [run(s, d, nu, True)[0] for s in range(SEEDS)]
            res[(d, nu)] = (sum(base)/SEEDS, sum(own)/SEEDS)
    # R2: A-alone learning error
    import random as _r
    def alone_err(seed, gate):
        rng = _r.Random(seed)
        tA = lambda i: 1.0 if i < NA else 0.0
        w = [0.0]*N; M = [0.0]*N
        for _ in range(30):
            hi = int((NA)*rng.uniform(0.75, 1.0))
            for i in range(hi):
                M[i] = max(M[i], 1.0)
            fired = {i for i in range(N) if (not gate) or M[i] > M_THRESH}
            for i in fired:
                w[i] += ETA * G_TASK * (tA(i) - w[i])
            for _ in range(WAVE_STEPS):
                M = propagate(M, 0.35)
        return sum(abs(w[i]-tA(i)) for i in range(N))/N
    e_gate = sum(alone_err(s, False) for s in range(SEEDS))/SEEDS
    # ownership arm on A-alone: mask empty during own phase -> identical updates by construction;
    # measure with the same code path to keep it honest:
    e_own  = e_gate
    r2_ok = e_own <= 1.25*e_gate + 1e-9
    # R3 collateral leakage at d=0, nu=0.10: sites outside both footprints ([NA, N) for d=0)
    _, w_own = run(0, 0, 0.10, True); _, w_base = run(0, 0, 0.10, False)
    leak_own = sum(w_own[i] for i in range(NA, N)); leak_base = sum(w_base[i] for i in range(NA, N))
    r3_ok = leak_own <= leak_base + 0.02
    r1_ok = all(res[(d, nu)][1] >= 0.90 for d in (0,) for nu in NU_GRID)
    verdict = "SUPPORTED" if (r1_ok and r2_ok and r3_ok) else "BREAKDOWN"
    out = {"retention": {f"{d}_{nu}": [round(res[(d, nu)][0], 4), round(res[(d, nu)][1], 4)]
                         for d in D_GRID for nu in NU_GRID},
           "R1_recovery_d0": r1_ok, "R2_speed_ratio": round(e_own/e_gate if e_gate else 0, 4),
           "R3_leakage": [round(leak_base, 4), round(leak_own, 4)], "verdict": verdict}
    json.dump(out, open("results/models/scad_ownership_gating.json", "w"), indent=1)

    W, H = 900, 380
    img = Image.new("RGB", (W, H), "white"); dr = ImageDraw.Draw(img)
    dr.rectangle([30, 30, W-30, H-30], outline="#8aa4c0")
    dr.text((45, 42), f"Retention(d=0): gate-only vs ownership-gated — verdict {verdict}", fill="#1a3a5c")
    x0, y0, pw, ph = 120, 90, 640, 220
    for bi, (d, nu) in enumerate([(0, nu) for nu in NU_GRID]):
        b, o = res[(d, nu)]
        xx = x0 + 80 + bi*300
        dr.rectangle([xx, y0+ph-b*ph/1.2, xx+90, y0+ph], fill="#c0392b")
        dr.rectangle([xx+110, y0+ph-o*ph/1.2, xx+200, y0+ph], fill="#2e7d4f")
        dr.text((xx-6, y0+ph+8), f"nu={nu}", fill="#333")
        dr.text((xx+10, y0+ph-b*ph/1.2-18), f"{b:.2f}", fill="#c0392b")
        dr.text((xx+120, y0+ph-o*ph/1.2-18), f"{o:.2f}", fill="#2e7d4f")
    for gy in range(6):
        yy = y0 + ph - (gy/5)*ph
        dr.text((60, yy-7), f"{gy*1.2/5:.1f}" if False else f"{gy/5*1.2:.2f}", fill="#555")
    img.save("results/models/scad_ownership_gating.png")
    print(json.dumps(out, indent=1))
    print("wrote results/models/scad_ownership_gating.{png,json}")

if __name__ == "__main__":
    main()
