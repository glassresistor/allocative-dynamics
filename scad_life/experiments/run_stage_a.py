#!/usr/bin/env python3
"""Stage A runner: pupal simulation under scarcity vs. control, with diagnostics.

Outputs (results/lifecycle/stage_a/):
  - history_scarcity.csv / history_control.csv : per-log-tick snapshots
  - events_*.csv                                : division/death log
  - w1_regime_<cond>.csv                        : alpha_i = tau_exp/tau_loop per cell
  - stage_a_summary.json / .md                  : headline numbers + verdicts
  - *.png                                       : population, differentiation, W1 map
"""
import json
import os
import sys

import numpy as np

_REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))  # scad_life/experiments/ -> repo root
sys.path.insert(0, _REPO_ROOT)

from scad_life.world_pupa import PupaWorld
from scad_life import metrics

OUT = os.path.join(_REPO_ROOT, "results", "lifecycle", "stage_a")
os.makedirs(OUT, exist_ok=True)

# scarcity=2.2: harsh enough to select, gentle enough that lineages survive
# long enough to differentiate (3.0 was total wipeout by tick 25 — no signal).
CONDITIONS = {"scarcity": dict(scarcity=2.2), "control": dict(scarcity=1.0)}
COMMON = dict(seed=7, n_cells=32)
RUN_KWARGS = dict(n_ticks=1500, log_every=25)


def run_condition(name):
    world = PupaWorld(**COMMON, **CONDITIONS[name])
    history = world.run(**RUN_KWARGS)

    # CSVs
    with open(f"{OUT}/history_{name}.csv", "w") as f:
        cols = list(history[0].keys())
        f.write(",".join(cols) + "\n")
        for h in history:
            f.write(",".join(str(h[c]) for c in cols) + "\n")
    with open(f"{OUT}/events_{name}.csv", "w") as f:
        f.write("tick,kind,lineage,L,energy\n")
        for e in world.events:
            f.write(",".join(str(x) for x in e) + "\n")

    # W1 regime map at end of run (measured tau_exp per cell)
    rows = metrics.w1_regime_map(list(world.cells.values()), world.TAU_BLOOM)
    with open(f"{OUT}/w1_regime_{name}.csv", "w") as f:
        f.write("lineage,L,tau_loop,tau_exp,alpha,frozen\n")
        for r in rows:
            f.write(f"{r['lineage']},{r['L']:.2f},{r['tau_loop']:.1f},"
                    f"{r['tau_exp']:.1f},{r['alpha']:.2f},{int(r['frozen'])}\n")

    return world, history, rows


def make_plots(all_hist, all_rows):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, axes = plt.subplots(1, 3, figsize=(15, 4.5))

    # (a) population size over time
    for name, hist in all_hist.items():
        ax = axes[0]
        ax.plot([h["tick"] for h in hist], [h["n"] for h in hist], label=name)
    axes[0].set_xlabel("tick")
    axes[0].set_ylabel("alive cells")
    axes[0].set_title("Pupal population")
    axes[0].legend()

    # (b) differentiation index over time (policy simplex variance sum)
    for name, hist in all_hist.items():
        ax = axes[1]
        t = [h["tick"] for h in hist]
        v = [h.get("policy_var", np.nan) for h in hist]
        ax.plot(t, v, label=name)
    axes[1].set_xlabel("tick")
    axes[1].set_ylabel("policy variance (differentiation index)")
    axes[1].set_title("Does scarcity drive specialization?")
    axes[1].legend()

    # (c) W1 regime map: alpha vs L at end of run, colored by condition
    ax = axes[2]
    colors = {"scarcity": "tab:red", "control": "tab:blue"}
    for name, rows in all_rows.items():
        if not rows:
            continue
        Ls = [r["L"] for r in rows]
        al = [max(r["alpha"], 1e-3) for r in rows]
        frz = [r["frozen"] for r in rows]
        ax.scatter(Ls, al, c=["tab:red" if f else colors[name] for f in frz],
                   s=28, alpha=0.75, label=name + (" (frozen=W1)" if any(frz) else ""))
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.axhline(1.0, color="k", ls="--", lw=1)
    ax.text(ax.get_xlim()[0] * 1.2, 1.15, "W1: alpha = 1 (loop stops)", fontsize=8)
    ax.set_xlabel("cell size L")
    ax.set_ylabel("alpha = tau_exp / tau_loop")
    ax.set_title("Measured W1 regime map (end of run)")
    ax.legend(fontsize=7)

    fig.tight_layout()
    fig.savefig(f"{OUT}/stage_a_overview.png", dpi=130)
    plt.close(fig)


def summarize(all_worlds, all_hist, all_rows):
    summary = {}
    for name, (world, hist, rows) in all_worlds.items():
        first, last = hist[0], hist[-1]
        n_div = sum(1 for e in world.events if e[1] == "divide")
        n_dth = sum(1 for e in world.events if e[1] == "death")
        frozen = sum(1 for r in rows if r["frozen"])
        lin = metrics.lineage_summary(world.events)
        pv0, pv1 = first.get("policy_var"), last.get("policy_var")
        gain = (round(pv1 / pv0, 2) if pv0 and pv0 > 1e-4 else None)
        summary[name] = {
            "final_population": last.get("n", 0),
            "divisions": n_div,
            "deaths": n_dth,
            "mean_L_final": last.get("mean_L"),
            "policy_var_start": pv0,
            "policy_var_end": pv1,
            "differentiation_gain": gain,
            "alpha_mean_end": last.get("alpha_mean"),
            "alpha_min_end": last.get("alpha_min"),
            "frozen_cells_end": frozen,
            "tau_exp_median_end": last.get("tau_exp_median"),
            "lineage_roots_with_divisions": sum(1 for v in lin.values() if v["div"] > 0),
        }

    with open(f"{OUT}/stage_a_summary.json", "w") as f:
        json.dump(summary, f, indent=2)

    lines = ["# Stage A (pupa) run summary", ""]
    for name, s in summary.items():
        lines += [f"## {name}", "",
                  f"- final population: **{s['final_population']}** "
                  f"({s['divisions']} divisions, {s['deaths']} deaths)",
                  f"- mean cell size L: start ~1.9 -> end **{s['mean_L_final']:.2f}**",
                  f"- differentiation index (policy variance): "
                  f"{s['policy_var_start']:.5f} -> {s['policy_var_end']:.5f}"
                  + (f" (gain x{s['differentiation_gain']})" if s["differentiation_gain"] else ""),
                  f"- alpha at end: mean {s['alpha_mean_end']:.2f}, min {s['alpha_min_end']:.2f}; "
                  f"**{s['frozen_cells_end']} cells frozen (W1)**",
                  f"- median experienced tau_env: {s['tau_exp_median_end']}",
                  f"- lineage roots that divided at least once: "
                  f"{s['lineage_roots_with_divisions']}", ""]
    with open(f"{OUT}/stage_a_summary.md", "w") as f:
        f.write("\n".join(lines))
    return "\n".join(lines)


def main():
    all_worlds, all_hist, all_rows = {}, {}, {}
    for name in CONDITIONS:
        w, h, r = run_condition(name)
        all_worlds[name] = (w, h, r)
        all_hist[name] = h
        all_rows[name] = r
        print(f"[{name}] done: {h[-1].get('n', 0)} alive, "
              f"{sum(1 for e in w.events if e[1]=='divide')} divisions")
    make_plots(all_hist, all_rows)
    text = summarize(all_worlds, all_hist, all_rows)
    print(text)


if __name__ == "__main__":
    main()
