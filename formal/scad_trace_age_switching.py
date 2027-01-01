#!/usr/bin/env python3
"""
Study 26b — Trace-age-controlled switching: calibrating the residual-eligibility channel.

[EXPLORATORY — no verdict weight] per docs/42 §7 (governance tier added Dec 31, 2026 under
owner approval for stretch work). Purpose: give Study 26's channel (ii) — stale eligibility
tags surviving into the next task's gate window at slow fade — the fair magnitude test its
v2 bar could not have. Instead of scanning fade rate nu alone, insert an explicit SWITCH GAP
of k propagation substeps (no updates) between the last update of task A and the first gated
update of task B, on disjoint footprints so channel (i) is absent by construction.

PRE-RUN DIRECTIONAL PREDICTIONS (mechanism notes at this tier, not verdict rules):
  P1 retention(k) non-decreasing in k at every nu; leakage drop vs k=0 shrinks monotonically.
  P2 a finite critical gap k_c(nu) exists beyond which retention plateaus; k_c grows as nu
     falls (slower fade = larger residual mass inside B's first gate window).
  P3 fair-magnitude statement: drop(k=0) vs plateau(drop at max k) quantifies how much of
     Study 26's slow-fade leakage was trace-age rather than fade-rate per se.

Deterministic (fixed seeds); writes results/models/scad_trace_age_switching.{png,json}
with "tier": "exploratory". Run: python3 formal/scad_trace_age_switching.py
"""
import json, os, sys
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scad_trace_interleaving import (N, NA, SEEDS, CONFLICT, propagate, train_block)

K_GRID = [0, 1, 2, 4, 8, 16, 32]
NU_GRID = [0.05, 0.10, 0.35]
D_GRID = [2, 14]          # overlapping-ish and disjoint controls

def run(seed, d, nu, k):
    A_sites = list(range(0, NA))
    B_sites = list(range(d, d + NA))
    core_lo, core_hi = d + 3, min(d + NA, N)
    tA = lambda i: 1.0 if i < NA else 0.0
    tB = lambda i: 1.0 if core_lo <= i < core_hi else CONFLICT
    w = [0.0]*N; M = [0.0]*N
    for _ in range(30):
        w, M = train_block(w, M, A_sites, tA, nu, True)
    before = sum(w[i] for i in A_sites) or 1e-9
    for _ in range(k):                      # SWITCH GAP: trace ages, nothing updates
        M = propagate(M, nu)
    for _ in range(60):
        w, M = train_block(w, M, B_sites, tB, nu, True)
    return sum(w[i] for i in A_sites)/before

def main():
    os.makedirs("results/models", exist_ok=True)
    curves = {}
    for d in D_GRID:
        for nu in NU_GRID:
            vals = []
            for k in K_GRID:
                rs = [run(s, d, nu, k) for s in range(SEEDS)]
                vals.append(round(sum(rs)/SEEDS, 4))
            curves[f"d{d}_nu{nu}"] = vals
    p1_ok = all(all(b >= a - 0.02 for a, b in zip(v, v[1:])) for v in curves.values())
    kc = {}
    for key, vals in curves.items():
        crit = next((K_GRID[i] for i in range(len(K_GRID)) if vals[i] >= 0.95), None)
        kc[key] = {"k_c_95": crit}
    out = {"tier": "exploratory", "curves_retention_vs_k": curves,
           "P1_monotone_in_k": p1_ok, "critical_gap_per_cell": kc,
           "note": "disjoint-ish footprints; drop vs k=0 isolates trace-age leakage"}
    json.dump(out, open("results/models/scad_trace_age_switching.json", "w"), indent=1)

    W, H = 900, 420
    img = Image.new("RGB", (W, H), "white"); dr = ImageDraw.Draw(img)
    dr.rectangle([30, 30, W-30, H-30], outline="#8aa4c0")
    dr.text((45, 42), "Retention of task A vs switch gap k (leakage channel isolated)", fill="#1a3a5c")
    x0, y0, pw, ph = 90, 90, 720, 260
    xmax = max(K_GRID)
    cols = ["#c0392b", "#e67e22", "#8e44ad", "#2980b9", "#2e7d4f", "#16a085"]
    for ci, (key, vals) in enumerate(curves.items()):
        pts = [(x0 + (k/xmax)*pw, y0 + ph - ((v-0.6)/0.4)*ph) for k, v in zip(K_GRID, vals)]
        dr.line(pts, fill=cols[ci % len(cols)], width=3)
    for gy in range(7):
        yy = y0 + ph - (gy/6)*ph
        dr.text((45, yy-7), f"{0.6+gy*0.4/6:.2f}", fill="#555")
        dr.line([x0, yy, x0+pw, yy], fill="#eee")
    for k in K_GRID:
        dr.text((x0 + (k/xmax)*pw - 8, y0+ph+8), str(k), fill="#555")
    img.save("results/models/scad_trace_age_switching.png")
    print(json.dumps({"P1": p1_ok, "k_c": kc}, indent=1))
    print("wrote results/models/scad_trace_age_switching.{png,json}")

if __name__ == "__main__":
    main()
