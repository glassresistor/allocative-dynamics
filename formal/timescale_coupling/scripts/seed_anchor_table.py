#!/usr/bin/env python3
"""Seed formal/timescale_coupling/data/anchor_table.csv from existing SCAD assets — programmatically,
never retyped, so provenance stays machine-checkable.

Sources (read-only imports):
  * ../../falsification_studies/study7_p3_cross_scale_ratios.py :: ANCHORS  (frozen, corpus root)
  * ../../results/p3_emergence_probe/summary.json               (particle-brain probe, corpus root)
  * Murray et al. cortical r_i estimates: transcribed from ../../P3_MEASUREMENT_PLAN.md
    Option-A table (the only source not machine-importable; flagged TRANSCRIBED).

Schema (one row per evidence item):
  row_id, level_proxy, tau_loop_s, tau_env_s, sigma_log_tau_loop,
  sigma_log_tau_env, r_i_est, s_i_est, provenance_class, source_path, note
provenance_class in {LIT_LOOP, LIT_ENV, ASSUMED_LOOP, ASSUMED_ENV, SIM_PROXY, TRANSCRIBED}.
"""
import csv, json, math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)                      # formal/timescale_coupling/ bundle
PARENT = os.path.dirname(os.path.dirname(ROOT))   # repo root (SCAD corpus)
sys.path.insert(0, os.path.join(PARENT, "falsification_studies"))
from study7_p3_cross_scale_ratios import ANCHORS  # frozen anchor table

SIGMA_LOG = math.log(10) / 2                     # half-decade log-normal (Study 7 rule)
OUT = os.path.join(ROOT, "data", "anchor_table.csv")

rows = []

# --- Source 1: Study 7 frozen anchors -------------------------------------
for aid, label, tl, te, note in ANCHORS:
    rows.append({
        "row_id": f"study7_{aid}",
        "level_proxy": label,
        "tau_loop_s": tl, "tau_env_s": te,
        "sigma_log_tau_loop": SIGMA_LOG, "sigma_log_tau_env": SIGMA_LOG,
        "r_i_est": "", "s_i_est": "",
        "provenance_class": note.replace("ASSUMED loop", "ASSUMED_LOOP").replace(
            "LIT loop", "LIT_LOOP") + "; STUDY7_FROZEN",
        "source_path": "falsification_studies/study7_p3_cross_scale_ratios.py::ANCHORS",
        "note": note,
    })

# --- Source 2: particle-brain emergence probe (SIM_PROXY, ratios not taus) --
s = json.load(open(os.path.join(PARENT, "results", "p3_emergence_probe", "summary.json")))
pool = s["m_ratio_pooled"]
rows.append({
    "row_id": "pb_probe_pooled",
    "level_proxy": "synthetic clone-nested brains (8 seeds x 1400 frames)",
    "tau_loop_s": "", "tau_env_s": "",
    "sigma_log_tau_loop": "", "sigma_log_tau_env": "",
    "r_i_est": f"{pool and s['r_i_pooled']['median']:.3f}",
    "s_i_est": f"{s['s_i_pooled']['median']:.3f}",
    "provenance_class": "SIM_PROXY; m_i_median=" + f"{pool['median']:.2f}" + "; IQR_"
                        + f"[{pool['q1']:.2f},{pool['q3']:.2f}]",
    "source_path": "results/p3_emergence_probe/summary.json",
    "note": ("Structural finding: r_i median ~1.09 — clone nesting has no size gradient, "
             "so tau_loop = 2L/v + t_s cannot grow; k^n must come from L growth."),
})

# --- Source 3: Murray et al. cortical loop-time ratios (TRANSCRIBED) --------
murray_r = [1.6, 1.5, 1.7, 1.75]
rows.append({
    "row_id": "murray_cortical",
    "level_proxy": "macaque visual->prefrontal hierarchy (V1/S1 -> MT -> LIP -> LPFC -> ACC)",
    "tau_loop_s": "", "tau_env_s": "",
    "sigma_log_tau_loop": "", "sigma_log_tau_env": "",
    "r_i_est": ";".join(f"{x:.2f}" for x in murray_r),
    "s_i_est": "MISSING — tau_env per level never measured at matched levels (known gap)",
    "provenance_class": "TRANSCRIBED; LIT_LOOP ratios only",
    "source_path": "P3_MEASUREMENT_PLAN.md Option-A table (Murray et al. 2014 Nat Neurosci PMC4241138)",
    "note": ("Spike-count autocorrelation decay; rs=0.89-0.97 vs anatomical hierarchy. "
             "m_i = s_i/r_i NOT computable without tau_env — this is Timescale Coupling's Phase-1 bottleneck."),
})

os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader()
    w.writerows(rows)
print(f"wrote {len(rows)} rows -> {os.path.relpath(OUT, PARENT)}")
for r in rows:
    print(" ", r["row_id"], "|", r["provenance_class"][:60])
