#!/usr/bin/env python3
"""Robustness check for Study 9 (not a re-run; reads results.json only).
Questions: (1) does hybridA beat EWC across configs or only at the best-EWC one?
(2) are 'protected' trace-vs-naive regions real (CI>0 AND margin), not bootstrap noise?
(3) what beta/kappa region carries them?"""
import json

d = json.load(open("results/falsification/study9_n6_repair/results.json"))
c = d["configs"]
rows = []
for k, v in c.items():
    m = v["mean_retention"]
    ha_ci = v["hybridA_minus_ewc_ci95"]
    tn_ci = v["trace_minus_naive_ci95"]
    rows.append((k, m["naive"], m["trace"], m["ewc"], m["hybridA"], ha_ci, tn_ci))

ha_wins = sum(1 for r in rows if r[5][0] > 0)
ha_loses = sum(1 for r in rows if r[5][1] < 0)
print(f"hybridA beats EWC (CI95 lo>0): {ha_wins}/{len(rows)} configs")
print(f"hybridA loses to EWC (CI95 hi<0): {ha_loses}/{len(rows)}")
print()
prot = [r for r in rows if r[6][0] > 0 and (r[2]-r[1]) >= 0.05]
print(f"protected trace-vs-naive configs: {len(prot)}/{len(rows)}")
for r in prot:
    print(f"  {r[0]}: naive={r[1]:.3f} trace={r[2]:.3f} ewc={r[3]:.3f} hybA={r[4]:.3f}")
print()
betas = sorted({float(r[0].split('_')[0][1:]) for r in rows})
kappas = sorted({float(r[0].split('_k')[1].split('_')[0]) for r in rows})
print("beta grid:", betas, " kappa grid:", kappas)
# per-beta protected counts
from collections import Counter
cnt = Counter(r[0].split('_')[0][1:] for r in prot)
print("protected by beta:", dict(cnt))
