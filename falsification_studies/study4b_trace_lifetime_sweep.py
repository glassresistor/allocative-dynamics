#!/usr/bin/env python3
"""Study 4b — Is N6's failure a parameter-regime artifact? (companion sweep to Study 4)

Study 4 showed trace gating ≈ naive at unit.py's native parameters (β=0.95, κ=0.12) with
per-step stimulation: the propagated wave reaches nearly every site → gate ≈ uniform →
vacuity reproduced in native form. Mechanistic prediction: protection requires traces to stay
path-localized relative to task spacing — faster decay (larger κ), or slower propagation (smaller β).
This sweep varies (β, κ) and asks whether ANY region makes trace-gating beat naive by a practical
margin while EWC stays as reference.

Design is identical to Study 4 (same chain, tasks, retention metric, seeds=12 for speed);
functions are copied rather than imported because study4 runs its main loop at module level —
duplication noted here deliberately so the two stay independently auditable.
"""
import json, os, datetime
import numpy as np
from matplotlib import pyplot as plt
plt.switch_backend("Agg")

OUT = "results/falsification/study4b_trace_lifetime_sweep"
os.makedirs(OUT, exist_ok=True)
SEEDS = 12
M_SITES, K_TASKS, SPACING, SIGMA = 40, 5, 8, 3.5
T_TRAIN, LR = 400, 0.15
TRACE_CAP = 2.0
LAMBDA_EWC = 1.0
PROTECTION_MARGIN = 0.05
CONFIGS = [(0.95, 0.12), (0.95, 0.30), (0.85, 0.40), (0.70, 0.60)]   # native → fast-decay regime

def task_targets(rng):
    centers = [4 + k * SPACING for k in range(K_TASKS)]
    idx = np.arange(M_SITES)
    return np.array([rng.uniform(0.7, 1.3) * rng.choice([-1.0, 1.0]) *
                     np.exp(-(idx - c) ** 2 / (2 * SIGMA ** 2)) for c in centers]), centers

def run_rule(rule, T, centers, beta, kappa, seed):
    rng = np.random.default_rng(seed)
    s = rng.standard_normal(M_SITES) * 0.1
    Mtr = np.zeros(M_SITES); F = np.zeros(M_SITES); s_star = None; after_phase = []
    for k in range(K_TASKS):
        stim = centers[k]
        for t in range(T_TRAIN):
            g = 2.0 * (s - T[k]) / M_SITES
            if rule == "trace":
                Mtr = beta * np.roll(Mtr, 1) - kappa * Mtr
                Mtr[stim] += 1.0
                Mtr = np.clip(Mtr, -TRACE_CAP, TRACE_CAP)
                gate = (np.abs(Mtr) / (np.max(np.abs(Mtr)) + 1e-9)) ** 2
                s = s - LR * g * gate
            elif rule == "ewc":
                upd = g if s_star is None else g + LAMBDA_EWC * F * (s - s_star)
                s = s - LR * upd
            else:
                s = s - LR * g
        after_phase.append(s.copy())
        if rule == "ewc":
            F_new = g ** 2 / (np.mean(g ** 2) + 1e-9)
            if s_star is None: F, s_star = F_new, s.copy()
            else: F = 0.5 * (F + F_new); s_star = s.copy()
    scores = []
    for j in range(K_TASKS - 1):
        post = float(np.mean((after_phase[j] - T[j]) ** 2)); fin = float(np.mean((s - T[j]) ** 2))
        scores.append(0.0 if not np.isfinite(fin) or fin <= 0 else min(1.0, post / fin))
    return float(np.mean(scores))

results = {}
for beta, kappa in CONFIGS:
    per_seed = {r: [] for r in ("naive", "trace", "ewc")}
    for i in range(SEEDS):
        rng_t = np.random.default_rng(1000 + i)
        T, centers = task_targets(rng_t)
        for r in per_seed:
            per_seed[r].append(run_rule(r, T, centers, beta, kappa, 2000 + i))
    means = {r: float(np.mean(v)) for r, v in per_seed.items()}
    brng = np.random.default_rng(7000)
    diffs = np.array([per_seed["trace"][i] - per_seed["naive"][i] for i in range(SEEDS)])
    boots = [float(np.mean([diffs[brng.integers(0, SEEDS)] for _ in range(SEEDS)])) for _ in range(2000)]
    lo, hi = float(np.percentile(boots, 2.5)), float(np.percentile(boots, 97.5))
    adv = float(np.mean(diffs))   # diffs = trace − naive; positive = gating helps
    if lo <= 0 <= hi:
        verdict = "no significant difference from naive"
    elif adv >= PROTECTION_MARGIN:
        verdict = f"PROTECTED — gating beats naive by +{adv:.3f} ≥ margin (regime matters!)"
    elif adv > 0:
        verdict = f"significant but practically negligible (+{adv:.4f} < {PROTECTION_MARGIN}) — no meaningful protection from this gating form"
    else:
        verdict = "naive ≥ trace at these parameters"
    results[f"β={beta}_κ={kappa}"] = dict(beta=beta, kappa=kappa, mean_retention=means,
                                          trace_minus_naive_ci95=[lo, hi], advantage=adv, verdict=verdict)
    print(f"β={beta} κ={kappa}: naive={means['naive']:.3f} trace={means['trace']:.3f} ewc={means['ewc']:.3f} "
          f"adv={adv:+.4f} CI[{lo:+.4f},{hi:+.4f}] → {verdict}")

# figure: retention by config per rule
fig, ax = plt.subplots(figsize=(8, 4.5))
labels = [f"β={b}\nκ={k}" for b, k in CONFIGS]
x = np.arange(len(CONFIGS)); w = 0.26
for j, (r, c) in enumerate((( "naive", "#c0392b"), ("trace", "#27ae60"), ("ewc", "#2c5f8a"))):
    vals = [results[f"β={b}_κ={k}"]["mean_retention"][r] for b, k in CONFIGS]
    ax.bar(x + j*w - w, vals, width=w, label=r, color=c)
ax.set_xticks(x); ax.set_xticklabels(labels); ax.set_ylabel("retention score")
ax.axhline(PROTECTION_MARGIN, color="#5b6b7f", ls=":", lw=1)
ax.text(len(CONFIGS)-0.4, PROTECTION_MARGIN+0.02, "protection margin", fontsize=8, ha="right", color="#5b6b7f")
ax.legend(); ax.set_title("N6 trace-gating vs decay/propagation regime (12 seeds/config)")
fig.tight_layout(); fig.savefig(os.path.join(OUT, "lifetime_sweep.png"), dpi=140)

with open(os.path.join(OUT, "results.json"), "w") as f:
    json.dump(results, f, indent=1)
n_prot = sum(1 for r in results.values() if r["verdict"].startswith("PROTECTED"))
report = f"""# Study 4b — Trace-lifetime sweep: is N6's failure a regime artifact?

**Run:** {datetime.datetime.now().strftime('%Y-%m-%d %H:%M')} · **Reproduce:** `python3 falsification_studies/study4b_trace_lifetime_sweep.py`
Companion to Study 4 (same design; functions duplicated deliberately for independent auditability).
Prediction under test: protection requires trace reach < task spacing → faster decay or slower propagation.

## Results ({SEEDS} seeds/config)
| Config | naive | trace-gated | EWC | trace advantage vs naive | Verdict |
| :-- | --: | --: | --: | --: | :-- |
"""
for key, r in results.items():
    m = r["mean_retention"]
    report += f"| {key} | {m['naive']:.3f} | {m['trace']:.3f} | {m['ewc']:.3f} | {r['advantage']:+.4f} | {r['verdict']} |\n"
report += f"""
**Regime statement:** {n_prot}/{len(results)} configuration(s) reach the protection margin.

## Honest caveats
- 12 seeds/config (Study 4 used 25); CIs are wider — treat single-config verdicts as directional.
- Sweep is coarse (4 points on a 2-parameter grid); the boundary, if any, lies between them.
- Stimulation remains per-step at task center in all configs; event-gated stimulation untested.
"""
with open(os.path.join(OUT, "REPORT.md"), "w") as f:
    f.write(report)
print("WROTE", OUT)