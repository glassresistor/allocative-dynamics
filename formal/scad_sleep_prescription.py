#!/usr/bin/env python3
"""
Sleep-prescription table from Study 26b's switch-gap calibration.

[EXPLORATORY - no verdict weight] per docs/42 section 7. Reads the committed 26b curve and
converts it into a prescription: minimum trace-age gap k* (in propagation substeps) that
restores task-A retention to >= TARGET after interleaved task-B blocks, per interference
load; loads where no finite k works are flagged as requiring ownership-aware gating
(Study 27's mechanism) instead of downtime. Writes results/models/scad_sleep_prescription.json.
Run: python3 formal/scad_sleep_prescription.py   (deterministic; reads committed JSON)
"""
import json, os

TARGET = 0.99          # retention considered "recovered to plateau"
SRC = "results/models/scad_trace_age_switching.json"
OUT = "results/models/scad_sleep_prescription.json"

def main():
    src = json.load(open(SRC))
    curves = src["curves_retention_vs_k"]
    ks = [0, 1, 2, 4, 8, 16, 32]
    table = {}
    for key, vals in curves.items():
        kstar = next((k for k, v in zip(ks, vals) if v >= TARGET), None)
        load_drop = round(1.0 - vals[0], 4)
        plateau = max(vals)
        table[key] = {
            "retention_at_k0": vals[0],
            "interference_load_drop_at_k0": load_drop,
            "k_star_for_recovery": kstar,
            "verdict_style": ("gap-sufficient" if kstar is not None
                              else "no-finite-gap: ownership gating required"),
        }
    out = {"tier": "exploratory", "target_retention": TARGET, "prescription_table": table,
           "note": ("k* in propagation substeps between last update of task A and first gated "
                    "update of task B; disjoint-footprint loads only. Overlapping-footprint loads "
                    "(d=2 cells) show no finite gap works - Study 26 R4-aux + 26b agree: downtime "
                    "cannot repair direct conflict, ownership-aware gating (Study 27) is the fix.")}
    os.makedirs("results/models", exist_ok=True)
    json.dump(out, open(OUT, "w"), indent=1)
    print(json.dumps(table, indent=1))
    print(f"wrote {OUT}")

if __name__ == "__main__":
    main()
