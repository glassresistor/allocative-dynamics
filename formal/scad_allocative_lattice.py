#!/usr/bin/env python3
"""
Study 27 — Allocative lattice: the composite loop U = Eval o Sample o Integrate run as a
resource-allocation manifold with conserved capacity.

[EXPLORATORY - no verdict weight] per docs/42 section 7. The digital twin so far prices ONE
allocator's locality; Approach E (docs/20 P6, formal/scad_multiplexing.py) prices M parallel
loops algebraically via kappa(M,c). This script asks whether the same pricing EMERGES from
running U as dynamics: M loops compete for a shared conductance budget P on one lattice;
per cycle each loop SAMPLES a candidate allocation (noisy ledger weights), APPLYs it to its
footprint sites (trace seeded where signal went), OBSERVEs achieved conductance per site,
EVALUATEs retrospectively against demand, and UPDATEs local ledgers gated by the trace --
with total update mass conserved at P per cycle (the capacity manifold is a budget, not a
free good). Cross-validation target (directional only): as footprint overlap c grows, the
number of loops holding >= share of P should shrink monotonically, mirroring Approach E's
admissible-M boundary shape; equilibrium allocation entropy should rise with contention.
No frozen verdict rules at this tier -- promotion path per docs/42 section 7 if a claim
earns weight. Deterministic (fixed seeds); writes results/models/scad_allocative_lattice.{png,json}.
Run: python3 formal/scad_allocative_lattice.py
"""
import json, math, os, random
from PIL import Image, ImageDraw

N = 24; M_LOOPS = [1, 2, 4, 6]; C_GRID = [0.0, 0.25, 0.5]
P = 1.0                 # conserved capacity budget per cycle
ETA_A = 0.3             # ledger learning rate (allocation side)
KAPPA_W = 0.5           # site conductance integration rate
CYCLES = 400; SEEDS = 6; SIGMA = 0.25

def footprints(M, c):
    """Staggered contiguous blocks with pairwise overlap fraction ~c."""
    span = int(round((1 - c) * N / M)) if M > 1 else N
    span = max(3, min(N, span))
    step = max(1, int(round(span * (1 - c))))
    return [list(range(i * step, min(i * step + span, N))) for i in range(M)]

def run(seed, M, c):
    rng = random.Random(seed)
    fps = footprints(M, c)
    a = [1.0 / M] * M                 # ledger: candidate allocation shares
    w = [0.0] * N                     # site conductance (integrated history)
    for _ in range(CYCLES):
        cand = [max(0.0, x + rng.uniform(-SIGMA, SIGMA)) for x in a]
        tot = sum(cand) or 1e-9
        q = [P * x / tot for x in cand]              # conserved capacity split
        Mtr = [0.0] * N                              # trace seeded on union of footprints
        for i, fp in enumerate(fps):
            for s in fp:
                Mtr[s] = max(Mtr[s], q[i] / (len(fp) / N))
        fired = {i for i in range(N) if Mtr[i] > 0.02}
        achieved = [sum(w[s] for s in fps[i]) / len(fps[i]) for i in range(M)]
        scores = [min(1.0, achieved[i] * M) - max(0.0, sum(q) - P) for i in range(M)]
        for i in range(M):
            a[i] += ETA_A * (scores[i] - 0.0) / M
        ssum = sum(a) or 1e-9
        a = [max(0.0, x) / ssum for x in a]
        for i in fired:
            load = sum(q[j] for j, fp in enumerate(fps) if i in fp)
            w[i] += KAPPA_W * (load - w[i])
    alloc = [sum(w[s] for s in fps[i]) / len(fps[i]) for i in range(M)]
    hostable = sum(1 for x in alloc if x >= P / M * 0.5)
    ent = (-sum(x * math.log(x + 1e-12) for x in a) / math.log(max(M, 2))) if M > 1 else 0.0
    return hostable, ent, alloc

def main():
    os.makedirs("results/models", exist_ok=True)
    out = {"tier": "exploratory", "grid": {}}
    for M in M_LOOPS:
        for c in C_GRID:
            hs = [run(s, M, c)[0] for s in range(SEEDS)]
            en = [run(s, M, c)[1] for s in range(SEEDS)]
            out["grid"][f"M{M}_c{c}"] = {"hostable_mean": round(sum(hs)/SEEDS, 3),
                                          "entropy_mean": round(sum(en)/SEEDS, 3)}
    mono_ok = all(out["grid"][f"M{M}_c0.0"]["hostable_mean"] >= out["grid"][f"M{M}_c{c}"]["hostable_mean"] - 0.5
                  for M in M_LOOPS for c in (0.25, 0.5))
    ent_rise = all(out["grid"][f"M{M}_c{c1}"]["entropy_mean"] <= out["grid"][f"M{M}_c{c2}"]["entropy_mean"] + 0.05
                   for M in M_LOOPS for c1, c2 in ((0.0, 0.25), (0.25, 0.5)))
    out["directional_P1_hostable_shrinks_with_c"] = mono_ok
    out["directional_P2_entropy_rises_with_contention"] = ent_rise
    json.dump(out, open("results/models/scad_allocative_lattice.json", "w"), indent=1)

    W, H = 900, 380
    img = Image.new("RGB", (W, H), "white"); dr = ImageDraw.Draw(img)
    dr.rectangle([30, 30, W-30, H-30], outline="#8aa4c0")
    dr.text((45, 42), "Co-hostable loops at equilibrium vs footprint overlap c (M = loop count)", fill="#1a3a5c")
    cols = {1: "#2e7d4f", 2: "#2980b9", 4: "#e67e22", 6: "#8e44ad"}
    x0, y0, pw, ph = 110, 100, 700, 220
    for M in M_LOOPS:
        pts = [(x0 + c/0.5*pw, y0 + ph - out["grid"][f"M{M}_c{c}"]["hostable_mean"]/6*ph)
               for c in (0.0, 0.25, 0.5)]
        dr.line(pts, fill=cols[M], width=3)
        dr.text((pts[-1][0]+8, pts[-1][1]-8), f"M={M}", fill=cols[M])
    for gy in range(7):
        yy = y0 + ph - gy/6*ph
        dr.text((50, yy-7), str(gy), fill="#555")
    img.save("results/models/scad_allocative_lattice.png")
    print(json.dumps({k: v for k, v in out.items() if k != "grid"}, indent=1))
    print("wrote results/models/scad_allocative_lattice.{png,json}")

if __name__ == "__main__":
    main()
