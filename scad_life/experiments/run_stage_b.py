#!/usr/bin/env python3
"""Stage B runner: nested NSN vs flat stack on the crawler task.

Outputs (results/lifecycle/stage_b/):
  - episodes.csv                     : one row per episode (arm, seed, success, speed, W3)
  - alpha_by_level_<arm>.csv         : measured tau_env / design tau_loop per level unit
  - stage_b_summary.json / .md       : headline numbers + P3 premise verdicts
  - stage_b_overview.png             : progress curves, success bars, alpha map, m_i check
"""
import csv
import json
import os
import sys

import numpy as np

_REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))  # scad_life/experiments/ -> repo root
sys.path.insert(0, _REPO_ROOT)
from scad_life.body_sim import BodySimulation
from scad_life.nsn import K

OUT = os.path.join(_REPO_ROOT, "results", "lifecycle", "stage_b")
os.makedirs(OUT, exist_ok=True)

# Cross-episode transfer (item 2): ONE persistent policy population per arm —
# episodes reset plant state but not learned policies, so episode index is a
# LEARNING curve, not seed lottery. More episodes to see the trend.
# 24 episodes: with persistent policies + local outcome credit, learning is now
# measurable (L1 entropy drops ~1.0 -> ~0.9 within an episode); longer curve
# resolves the early-vs-late trend beyond per-episode noise.
N_EPISODES = 24
TICKS = 800             # headroom for retuned crawl speed to reach targets


def run_arm(arm):
    sim = BodySimulation(arm=arm, seed=100)   # persistent population
    rows = []
    for i in range(N_EPISODES):
        res = sim.run_episode(T=TICKS)
        res["episode"] = i
        rows.append(res)
    return rows


def alpha_rows(rows):
    """Per-unit alpha_n = tau_env^measured / tau_loop(design) for the nested arm."""
    out = []
    if not rows or rows[0]["arm"] != "nested":
        return out
    ctrl_tau = {1: 1.0, 2: float(K), 3: float(K ** 2)}
    # average tau_env across episodes per level unit index
    def get(t, lvl):
        return t.get(lvl) or t.get(str(lvl)) or []
    for lvl in (1, 2, 3):
        vals = np.nanmean([np.array(get(r["tau_env_by_level"], lvl), dtype=float)
                           for r in rows if get(r["tau_env_by_level"], lvl)], axis=0) \
            if any(len(get(r["tau_env_by_level"], lvl)) for r in rows) else np.array([])
        for i, v in enumerate(vals):
            out.append({"level": lvl, "unit": i,
                        "tau_loop_design": ctrl_tau[lvl],
                        "tau_env_measured": float(v),
                        "alpha": float(v) / ctrl_tau[lvl] if np.isfinite(v) else float("nan")})
    return out


def m_ratios(alpha_rows_list):
    """P3 premise check: measured niche-timescale ratios between adjacent levels.

    m_i = tau_env(n+1)/tau_env(n) should track the design loop ratio K=2 if the
    self-similar-timescale premise holds. Sustained deviation locates where
    nesting stops tracking (docs/20 §5, docs/17).
    """
    out = []
    for lvl in (1, 2):
        a = [r["tau_env_measured"] for r in alpha_rows_list if r["level"] == lvl and np.isfinite(r["tau_env_measured"])]
        b = [r["tau_env_measured"] for r in alpha_rows_list if r["level"] == lvl + 1 and np.isfinite(r["tau_env_measured"])]
        if a and b:
            out.append({"pair": f"L{lvl}->L{lvl+1}",
                        "design_ratio": float(K),
                        "measured_median_ratio": float(np.median(b) / max(np.median(a), 1e-9))})
    return out


def make_plots(rows_nested, rows_flat, a_rows, mrows):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, axes = plt.subplots(2, 2, figsize=(13, 9))

    # (a) mean progress toward target per arm — need trajectories? use final distance proxy:
    ax = axes[0][0]
    for rows, name, c in ((rows_nested, "nested NSN", "tab:blue"), (rows_flat, "flat stack", "tab:red")):
        d = [r["distance_final"] for r in rows]
        s = [1.0 if r["success"] else 0.3 for r in rows]
        ax.scatter(range(len(d)), d, s=60 * np.array(s), c=c, label=name, alpha=0.8)
    ax.set_yscale("log")
    ax.set_xlabel("episode")
    ax.set_ylabel("final distance to target (log)")
    ax.set_title("Learning across episodes — persistent policies\n(marker size = success)")
    ax.legend()

    # (b) W3 execution floor comparison
    ax = axes[0][1]
    for rows, name, c in ((rows_nested, "nested", "tab:blue"), (rows_flat, "flat", "tab:red")):
        sat = [r["w3_saturation_fraction"] for r in rows]
        err = [r["w3_mean_strain_error"] for r in rows]
        ax.scatter(sat, err, s=50, c=c, label=name, alpha=0.8)
    ax.set_xlabel("muscle saturation fraction (W3 floor pressure)")
    ax.set_ylabel("mean strain-tracking error")
    ax.set_title("Execution gap: can the plant carry out commands?")
    ax.legend()

    # (c) alpha per level with W1 line
    ax = axes[1][0]
    if a_rows:
        colors = {1: "tab:green", 2: "tab:orange", 3: "tab:purple"}
        # jitter x within each level band so units are distinguishable
        counts = {lvl: sum(1 for q in a_rows if q["level"] == lvl) for lvl in (1, 2, 3)}
        seen = {lvl: 0 for lvl in (1, 2, 3)}
        for r in a_rows:
            lvl = r["level"]
            n = counts[lvl]
            xj = lvl + (seen[lvl] - (n - 1) / 2.0) * 0.6 / max(n, 1)
            seen[lvl] += 1
            ax.scatter(xj, max(r["alpha"], 1e-3), s=45,
                       c=colors.get(lvl, "gray"), alpha=0.8)
    ax.axhline(1.0, color="k", ls="--", lw=1)
    ax.text(0.5, 1.1, "W1: alpha = 1", fontsize=8)
    ax.set_yscale("log")
    ax.set_xlabel("level (L1 neurons | L2 organs | L3 body)")
    ax.set_ylabel("alpha_n = tau_env / tau_loop")
    ax.set_title("W1 health per nesting level (nested arm)")

    # (d) P3 premise: measured timescale ratios vs design K
    ax = axes[1][1]
    if mrows:
        for r in mrows:
            ax.bar(r["pair"] + " design", r["design_ratio"], color="0.6", width=0.35)
            ax.bar(r["pair"] + " measured", r["measured_median_ratio"], color="tab:blue", width=0.35)
    ax.axhline(K, color="k", ls="--", lw=1)
    ax.text(0.2, K * 1.05, f"design k = {K}", fontsize=8)
    ax.set_ylabel("tau_env ratio between adjacent levels")
    ax.set_title("P3 premise test: m_i ratios (sustained deviation = tracking stops)")

    fig.tight_layout()
    fig.savefig(f"{OUT}/stage_b_overview.png", dpi=130)
    plt.close(fig)


def summarize(rows_nested, rows_flat, a_rows, mrows):
    def agg(rows):
        half = max(1, len(rows) // 2)
        early, late = rows[:half], rows[half:]
        d0 = float(np.mean([r["distance_final"] for r in early])) if early else None
        d1 = float(np.mean([r["distance_final"] for r in late])) if late else None
        return {
            "success_rate": float(np.mean([r["success"] for r in rows])) if rows else None,
            "mean_final_distance": float(np.mean([r["distance_final"] for r in rows])) if rows else None,
            "median_speed": float(np.median([r["mean_speed"] for r in rows])) if rows else None,
            "w3_saturation_mean": float(np.mean([r["w3_saturation_fraction"] for r in rows])) if rows else None,
            "w3_strain_error_mean": float(np.mean([r["w3_mean_strain_error"] for r in rows])) if rows else None,
            "early_success_rate": float(np.mean([r["success"] for r in early])) if early else None,
            "late_success_rate": float(np.mean([r["success"] for r in late])) if late else None,
            "distance_improvement": (round(d0 / d1, 2) if d0 and d1 else None),
        }
    summary = {"nested": agg(rows_nested), "flat": agg(rows_flat),
               "alpha_by_level": a_rows, "p3_m_ratios": mrows}
    with open(f"{OUT}/stage_b_summary.json", "w") as f:
        json.dump(summary, f, indent=2)

    lines = ["# Stage B (body rebuild) run summary", ""]
    for arm, s in (("nested NSN", summary["nested"]), ("flat stack", summary["flat"])):
        if not s or s["success_rate"] is None:
            continue
        lines += [f"## {arm}", "",
                  f"- success rate: **{s['success_rate']:.2f}** ({N_EPISODES} episodes)",
                  f"- mean final distance: {s['mean_final_distance']:.1f}",
                  f"- median speed: {s['median_speed']:.3f}",
                  f"- W3 saturation fraction: {s['w3_saturation_mean']:.2f}; "
                  f"strain error: {s['w3_strain_error_mean']:.2f}",
                  f"- learning (early half -> late half): success "
                  f"{s['early_success_rate']:.2f} -> {s['late_success_rate']:.2f}, "
                  f"distance improvement x{s['distance_improvement'] or float('nan')}", ""]
    if mrows:
        lines += ["## P3 premise (m_i ratios)", ""]
        for r in mrows:
            # tight tolerance: within 25% of design k counts as tracking; the
            # earlier 50% band called a 46%-off ratio "tracks" (too lenient)
            verdict = "tracks" if abs(r["measured_median_ratio"] - K) <= 0.25 * K else "DEVIATES"
            lines.append(f"- {r['pair']}: measured median ratio {r['measured_median_ratio']:.2f} "
                         f"vs design {r['design_ratio']} -> **{verdict}**")
        lines.append("")
    with open(f"{OUT}/stage_b_summary.md", "w") as f:
        f.write("\n".join(lines))
    return "\n".join(lines)


def main():
    rows_nested = run_arm("nested")
    rows_flat = run_arm("flat")
    with open(f"{OUT}/episodes.csv", "w") as f:
        w = csv.writer(f)
        w.writerow(["arm", "episode", "success", "distance_final", "mean_speed",
                    "w3_saturation_fraction", "w3_mean_strain_error"])
        for r in rows_nested + rows_flat:
            w.writerow([r["arm"], r["episode"], int(r["success"]), round(r["distance_final"], 2),
                        round(r["mean_speed"], 4), round(r["w3_saturation_fraction"], 3),
                        round(r["w3_mean_strain_error"], 3)])
    a_rows = alpha_rows(rows_nested)
    with open(f"{OUT}/alpha_by_level_nested.csv", "w") as f:
        w = csv.writer(f)
        w.writerow(["level", "unit", "tau_loop_design", "tau_env_measured", "alpha"])
        for r in a_rows:
            w.writerow([r["level"], r["unit"], r["tau_loop_design"],
                        round(r["tau_env_measured"], 2), round(r["alpha"], 3)])
    mrows = m_ratios(a_rows)
    make_plots(rows_nested, rows_flat, a_rows, mrows)
    text = summarize(rows_nested, rows_flat, a_rows, mrows)
    print(text)


if __name__ == "__main__":
    main()
