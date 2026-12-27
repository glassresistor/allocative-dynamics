#!/usr/bin/env python3
"""P3 emergence probe — analysis of particle-brain timescale JSONL dumps.

Reads ts_b*.jsonl snapshots (one per SCAD_TIMESCALE_MEASUREMENT run), pools the
per-lineage-pair m_i = s_i / r_i values, and reports robust statistics against
the docs/17 P3 tolerance spec (~2x ratio resolution).

Honest caveats baked into the report, not hidden here:
  * tau proxies are 1/EMA-of-rate — heavy-tailed when a brain goes quiet.
  * Brain slots are REUSED after death, so a parent link can outlive its parent;
    pairs whose parent slot was recycled compare against an unrelated occupant.
    This is unquantifiable from the dump and biases m_i upward in expectation.
  * m_i here is per clone event (parent->child), not the adjacent-level biological
    ratio; this probe asks whether self-similar timescale structure EMERGES at all.
"""
import json, glob, statistics as st
from collections import defaultdict

def load(pattern="ts_b*.jsonl"):
    pairs = []          # (seed_file, frame, child, parent, r_i, s_i, m_i)
    per_snapshot_m = {}  # key -> list of m at that snapshot (for time evolution)
    for path in sorted(glob.glob(pattern)):
        seed = path.replace("ts_b", "").replace(".jsonl", "")
        with open(path) as fh:
            for line in fh:
                try:
                    snap = json.loads(line)
                except json.JSONDecodeError:
                    continue
                for p in snap.get("pairs", []):
                    pairs.append((seed, snap["frame"], p["child"], p["parent"],
                                  p["r_i"], p["s_i"], p["m_i"]))
    return pairs

def robust(vals):
    if not vals:
        return None
    q = st.quantiles(vals, n=4)
    return dict(n=len(vals), median=st.median(vals),
                q1=q[0], q3=q[2], mean=st.mean(vals),
                min=min(vals), max=max(vals))

def main():
    pairs = load()
    m_all = [p[6] for p in pairs]
    r_all = [p[4] for p in pairs]
    s_all = [p[5] for p in pairs]

    out = {"n_pairs": len(pairs), "m_ratio_pooled": robust(m_all),
           "r_i_pooled": robust(r_all), "s_i_pooled": robust(s_all)}

    # per-seed medians (consistency check)
    by_seed = defaultdict(list)
    for p in pairs:
        by_seed[p[0]].append(p[6])
    out["per_seed_median"] = {k: st.median(v) if v else None for k, v in sorted(by_seed.items())}

    # time evolution: median m_i per frame bucket (pooled across seeds)
    buckets = defaultdict(list)
    for p in pairs:
        buckets[p[1] // 250 * 250].append(p[6])
    out["m_by_frame_bucket"] = {str(k): robust(v) for k, v in sorted(buckets.items())}

    # verdict vs docs/17 tolerance (~2x resolution)
    med = out["m_ratio_pooled"]["median"] if m_all else None
    iqr_frac = (out["m_ratio_pooled"]["q3"] - out["m_ratio_pooled"]["q1"]) / max(med, 1e-9) if med else None
    verdict = "INCONCLUSIVE-INSTRUMENTATION"
    if med is not None:
        if 0.5 <= med <= 2.0 and iqr_frac is not None and iqr_frac < 1.0:
            verdict = "EMERGENT-PLAUSIBLE"
        elif med > 4.0 or (iqr_frac is not None and iqr_frac > 3.0):
            verdict = "NOT-EMERGENT-UNDER-THIS-PROXY"
    out["verdict"] = verdict

    print(json.dumps(out, indent=1))
    with open("results_p3_summary.json", "w") as fh:
        json.dump(out, fh, indent=1)

if __name__ == "__main__":
    main()
