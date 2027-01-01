#!/usr/bin/env python3
"""
Study 27 — Nested interleaving: does locality protection survive across nesting levels?

[EXPLORATORY - no verdict weight] per docs/42 section 7. Question (purely within the twin,
no fabricated biology): each nesting level runs its own A-then-B interleaved learning on its
own lattice; bodies shrink with depth, NA_n = max(3, round(NA * k^-n)). Two regimes:
  co-scaling arm: trace fade tied to the level's timescale, nu_n = nu0 * k^-n (slower levels,
slower fade - P3-like self-similar coupling);
  flat arm: same parameters at every depth.
Metric: retention of task A after interleaved B blocks, per level. Directional predictions
(mechanism notes, not verdict rules):
  D1 co-scaling arm: retention stays high across depths while NA_n >= trace window margin;
  D2 flat arm: degrades with depth once the fixed fade/window covers a shrinking body
     (locality margin vanishes); the crossover depth is where nesting breaks protection.
Deterministic; writes results/models/scad_nested_interleaving.{png,json} tagged exploratory.
Run: python3 formal/scad_nested_interleaving.py
"""
import json, os, random
from PIL import Image, ImageDraw

N = 24; BETA = 0.7; ETA = 0.5; WAVE_STEPS = 8; M_THRESH = 0.01; G_TASK = 0.6
NA0 = 10; CONFLICT = 0.3; SEEDS = 8; K = 2; LEVELS = [0, 1, 2, 3]
NU0 = 0.10

def propagate(M, nu):
    out = [0.0]*len(M)
    for i in range(len(M)):
        left = M[i-1] if i > 0 else 0.0
        out[i] = max(0.0, BETA*left - nu*M[i])
    return out

def level_retention(seed, na, nu):
    rng = random.Random(seed)
    S = N
    A_sites = list(range(0, min(na, S)))
    d = max(0, min(na//2, S-na)) if na < S else 0
    B_sites = list(range(d, min(d+na, S)))
    core_lo, core_hi = d+max(1, na//4), min(d+na, S)
    tA = lambda i: 1.0 if i < len(A_sites) else 0.0
    tB = lambda i: 1.0 if core_lo <= i < core_hi else CONFLICT
    w = [0.0]*S; M = [0.0]*S
    def cycle(sites, tf):
        nonlocal M
        hi = max(sites[0]+2, int((sites[-1]+1)*rng.uniform(0.75, 1.0)))
        for i in range(sites[0], min(hi, S)):
            M[i] = max(M[i], 1.0)
        fired = {i for i in range(S) if M[i] > M_THRESH}
        for i in fired:
            w[i] += ETA * G_TASK * (tf(i) - w[i])
        for _ in range(WAVE_STEPS):
            M = propagate(M, nu)
    for _ in range(30):
        cycle(A_sites, tA)
    before = sum(w[i] for i in A_sites) or 1e-9
    for _ in range(60):
        cycle(B_sites, tB)
    return sum(w[i] for i in A_sites)/before

def main():
    os.makedirs("results/models", exist_ok=True)
    out = {"tier": "exploratory", "levels": {}, "predictions": {}}
    for n in LEVELS:
        na = max(3, round(NA0 / (K**n)))
        nu_c = NU0 * (K**-n)          # co-scaling arm
        row = {}
        for arm, nu in (("co_scaling", nu_c), ("flat", NU0)):
            rs = [level_retention(s, na, nu) for s in range(SEEDS)]
            row[arm] = round(sum(rs)/SEEDS, 4)
        out["levels"][f"L{n}_na{na}"] = {"nu_coscale": round(nu_c, 5), **row}
    # D1/D2 descriptive checks
    cos = [out["levels"][k]["co_scaling"] for k in sorted(out["levels"])]
    flat = [out["levels"][k]["flat"] for k in sorted(out["levels"])]
    out["predictions"] = {
        "D1_coscale_stays_high": all(v >= 0.85 for v in cos),
        "D2_flat_degrades_with_depth": flat[-1] < flat[0] - 0.05,
        "coscale_series": cos, "flat_series": flat}
    json.dump(out, open("results/models/scad_nested_interleaving.json", "w"), indent=1)

    W, H = 900, 380
    img = Image.new("RGB", (W, H), "white"); dr = ImageDraw.Draw(img)
    dr.rectangle([30, 30, W-30, H-30], outline="#8aa4c0")
    dr.text((45, 42), "Retention vs nesting depth: co-scaling arm (green) vs flat arm (red)", fill="#1a3a5c")
    x0, y0, pw, ph = 90, 90, 720, 220
    keys = sorted(out["levels"])
    for j, key in enumerate(keys):
        xx = x0 + (j/(len(keys)-1))*pw
        dr.text((xx-14, y0+ph+8), key.split("_")[0], fill="#555")
        for arm, col in (("co_scaling", "#2e7d4f"), ("flat", "#c0392b")):
            v = out["levels"][key][arm]
            yy = y0 + ph - max(0.0, min(1.0, (v-0.5)/0.5))*ph
            dr.rectangle([xx-8, yy, xx+8, y0+ph], fill=col)
    for gy in range(6):
        yy = y0 + ph - (gy/5)*ph
        dr.text((45, yy-7), f"{0.5+gy*0.1:.1f}", fill="#555")
        dr.line([x0, yy, x0+pw, yy], fill="#eee")
    img.save("results/models/scad_nested_interleaving.png")
    print(json.dumps(out["predictions"], indent=1))
    print("wrote results/models/scad_nested_interleaving.{png,json}")

if __name__ == "__main__":
    main()
