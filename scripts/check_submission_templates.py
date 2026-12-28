#!/usr/bin/env python3
"""
Validate submission CSV headers against what scripts/citizen_analyses.py requires.
Usage: python scripts/check_submission_templates.py [dir_or_files...]
       (default: scans ./submission_templates and any dirs given)
Mirrors the `need` column sets inside each analyze_csN function — if you change a schema
there, update REQUIRED here too.
"""
import sys, glob, os
import pandas as pd

REQUIRED = {
    "cs1":   {"batch_id","jar_id","sugar_g_per_L","hour","turbidity"},
    "cs2p":  {"date","patch_id","oats_remaining","slime_area_squares"},
    "cs2m":  {"trial","route_taken"},
    "cs3":   {"session_date","animal_id","flicker_rate_hz","trial_number","responded_0_or_1"},
    "cs4":   {"date_time","pot_id","leaf_section","aphid_cluster_count"},
    "cs5":   {"participant_id","distance_m","speed_bucket","trial_number","caught_0_or_1"},
    "cs6c":  {"site_id","week_block","refresh_interval_h","hour_index","dot_distance_cm","ant_count_per_photo"},
    "cs6t":  {"trip_id","round_trip_seconds"},
}
# cs2 dispatches on schema, so try both modes; cs6 needs both count+trips files separately.
def classify(header_cols):
    cols = set(header_cols)
    if REQUIRED["cs2m"] <= cols: return "cs2m"   # maze file (trial/route_taken present)
    for key in ["cs1","cs3","cs4","cs5","cs6c","cs6t"]:
        if REQUIRED[key] <= cols: return key
    if {"date","patch_id","oats_remaining","slime_area_squares"} <= cols: return "cs2p"
    return None

def check(path):
    try:
        head = pd.read_csv(path, nrows=0).columns.tolist()
    except Exception as e:
        return path, False, f"unreadable CSV ({e})", set()
    kind = classify(head)
    if kind is None: return path, False, "no recognized schema (check header spelling)", set(head)
    need = REQUIRED[kind]
    missing = sorted(need - set(head))
    ok = not missing
    msg = f"{kind} OK" if ok else f"{kind}: MISSING {missing}"
    return path, ok, msg, set(head)

# Coordinator-side bookkeeping (not participant data): skip schema validation.
SKIP = {"submission_log.csv"}

def main():
    targets = sys.argv[1:] or ["submission_templates"]
    files = []
    for t in targets:
        found = glob.glob(os.path.join(t, "**", "*.csv"), recursive=True) if os.path.isdir(t) else ([t] if t.endswith(".csv") else [])
        files += [f for f in found if os.path.basename(f) not in SKIP]
    if not files: print("no CSVs found"); sys.exit(1)
    fails = 0
    for f in sorted(files):
        path, ok, msg, cols = check(f)
        print(f"{'PASS' if ok else 'FAIL':4s}  {path:55s}  {msg}")
        fails += (not ok)
    sys.exit(1 if fails else 0)

if __name__ == "__main__":
    main()
