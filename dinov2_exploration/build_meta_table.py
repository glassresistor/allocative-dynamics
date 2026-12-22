#!/usr/bin/env python3
"""Render META_TABLE.md from meta_registry.json (doc 25 §3 protocol).
Groups rows by target prediction; prints verdict counts so drift across quarters is visible.
Re-run after ingesting any new JEPA/PRH-lineage source (within two weeks of arXiv appearance)."""
import json, collections
from datetime import date

reg = json.load(open("dinov2_exploration/meta_registry.json"))
sources = {s["id"]: s for s in reg["sources"]}
target_order = ["META", "P1", "P2", "P3", "P4", "N5", "N6", "DIAG", "HYGIENE", "OTHER"]
rows_by_target = collections.defaultdict(list)
for r in reg["rows"]:
    rows_by_target[r["target"]].append(r)

VERDICT_ICON = {"SUPPORTS": ":white_check_mark: SUPPORTS", "CONSISTENT-WITH": "~ CONSISTENT",
                "ORTHOGONAL": "o ORTHOGONAL", "COMPLEMENTS": "+ COMPLEMENTS",
                "TENSION": "! TENSION", "CAUTION": "(!) CAUTION", "PENDING-INTERNAL-RUN": "... PENDING"}

lines = [f"# META_TABLE — JEPA/PRH literature × SCAD+ predictions", "",
         f"Registry v{reg['version']} · rendered {date.today().isoformat()} · protocol: docs/25 §3", ""]
counts = collections.Counter(r["verdict"] for r in reg["rows"])
lines += ["**Verdict counts:** " + ", ".join(f"{k}: {v}" for k, v in sorted(counts.items())), ""]
for t in target_order:
    if not rows_by_target.get(t):
        continue
    lines.append(f"## {t}")
    lines += ["| Source | Observable (rule M-1) | Verdict | Strength | Rationale |", "|---|---|---|---|---|"]
    for r in rows_by_target[t]:
        s = sources.get(r["source"], {})
        label = s.get("title", r["source"])
        lines.append(f"| [{r['source']}]({s.get('url','')}) — {label} | {r['observable']} | "
                     f"{VERDICT_ICON[r['verdict']]} | {r['strength']} | {r['rationale']} |")
    lines.append("")
lines += ["## Metric rules (pre-registered)"] + [f"- **{k}**: {v}" for k, v in reg["metric_rules"].items()]
lines += ["", "## Evolution log"] + [f"- v{e['version']} ({e['date']}): {e['change']}" for e in reg["evolution_log"]]
lines += ["", f"**Freeze rule:** {reg['freeze_rule']}"]

open("dinov2_exploration/META_TABLE.md", "w").write("\n".join(lines) + "\n")
print(f"META_TABLE.md written · {len(reg['rows'])} rows · verdicts: {dict(counts)}")