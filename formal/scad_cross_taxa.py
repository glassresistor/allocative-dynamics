"""
SCAD cross-taxa check: does the butterfly memory framework transfer to
Coleoptera (beetles) and Lepidoptera-moths?

Method: same blind treatment as doc 26. For each taxon, assign order-of-
magnitude channel-budget anchors per life-cycle task (ASSUMPTIONS, documented),
then compare tightness rankings, W4 eclosion gates, and predicted retention.
Empirical post-hoc test for moths: Blackiston et al. 2008 (Manduca sexta).

Deterministic. Run: python3 formal/scad_cross_taxa.py
Writes: , cross_taxa.json, cross_taxa.md
"""

# --- results location (repo-root-relative, created on demand) -------------------
import os as _os
OUT_DIR = str(_os.path.join(str(_os.path.dirname(_os.path.abspath(__file__))), "..", "results", "models"))
_os.makedirs(OUT_DIR, exist_ok=True)

import json, math
import numpy as np
from matplotlib import pyplot as plt

LN2 = math.log(2)
T_HALF_SUB = 14.0   # fixed molecular substrate half-life (assumption, doc 27 Part A)

def survival(T_days):
    return math.exp(-LN2 * T_days / T_HALF_SUB)

# ---------------------------------------------------------------------------
# Taxa with per-task channel-budget anchors alpha = tau_env/tau_loop.
# All values are order-of-magnitude ASSUMPTIONS (flagged for measurement),
# anchored to the butterfly baseline of doc 26 where possible.
# ---------------------------------------------------------------------------
TAXA = {
 "butterfly": {   # Lepidoptera: Rhopalocera (doc 26 baseline)
   "larval_foraging": 40.0, "adult_nectar": 30.0, "eclosion_gate": 5.0,
   "T_pupa_days": 14.0,
   "notes": "doc 26 anchors; adult nectar learning documented"},
 "beetle": {      # Coleoptera: Tenebrio molitor (mealworm) as model
   "larval_foraging": 35.0, "adult_nectar": None, "eclosion_gate": 4.5,
   "T_pupa_days": 15.0,
   "notes": "no nectar task: adults feed on solids/yeast; foraging + oviposition-site "
            "learning instead (assumption). Pupal period ~2-3 wk lab at 27 C."},
 "moth": {        # Lepidoptera: Sphingidae, Manduca sexta
   "larval_foraging": 40.0, "adult_nectar": 25.0, "eclosion_gate": 5.0,
   "T_pupa_days": 12.0,
   "notes": "Manduca pupa ~10-14 d lab; adult nectar-feeding documented."},
}

print("="*76)
print("CROSS-TAXA: channel budgets, W4 gates, predicted retention")
print("="*76)
out = {"params": {"t_half_sub_days": T_HALF_SUB}, "taxa": {}}
for taxon, d in TAXA.items():
    r = survival(d["T_pupa_days"])
    out["taxa"][taxon] = dict(d); out["taxa"][taxon]["predicted_retention_H_fixed"] = r
    TASK_KEYS = ("larval_foraging", "adult_nectar", "eclosion_gate")
    tasks_str = ", ".join(f"{k}={v:.1f}" if v else f"{k}=n/a" for k, v in d.items()
                          if k in TASK_KEYS)
    print(f"  {taxon:9s}: alpha [{tasks_str}] | T_pupa={d['T_pupa_days']:.0f} d"
          f" -> H_fixed retention ~{r*100:.0f}%")

# Tightness-ranking transfer check: is the ORDER of tasks by alpha consistent?
ranks = {}
TASK_KEYS_R = ("larval_foraging", "adult_nectar", "eclosion_gate")
for taxon, d in TAXA.items():
    pairs = [(k, v) for k, v in d.items() if k in TASK_KEYS_R and isinstance(v, float)]
    ranks[taxon] = [k for k, _ in sorted(pairs, key=lambda kv: -kv[1])]
print("\n  Tightness order per taxon (loosest first):")
for t_, r_ in ranks.items(): print(f"    {t_:9s}: {' > '.join(r_)}")
# Compare only on tasks shared by ALL three taxa (beetle has no nectar task).
common = set.intersection(*[{k for k, v in d.items() if isinstance(v, float)}
                            for d in TAXA.values()]) & {"larval_foraging", "eclosion_gate"}
same_order = all([k for k in ranks[t] if k in common] == [k for k in ranks["butterfly"] if k in common]
                 for t in ranks)
print(f"  Ranking transfers across taxa (shared tasks {sorted(common)}):", same_order)

# ---------------------------------------------------------------------------
# Empirical post-hoc test: Blackiston et al. 2008, Manduca sexta.
# Predictions from doc 26/27 vs observations:
#   P1/P2 + G_circuit (doc 27 Part A):
#     - L5 training -> retained in adults; chemical legacy ruled out
#     - L3 training -> retained across molts, LOST at eclosion
# ---------------------------------------------------------------------------
POSTHOC = [
 ("L5-trained odor aversion recalled by adult moths (~77% avoidance)", "RETAINED",
  "P2: associative memory on persistent anlagen survives pupa", "CONFIRMED"),
 ("Adult constancy score ~80% for L5-trained individuals", "HIGH CONSTANCY",
  "trace maps onto adult-accessible circuitry (N6 tag overlap)", "CONSISTENT"),
 ("L3-trained aversion present at L5 but ABSENT in adults", "LOST AT ECOLOSION",
  "G_circuit gate: recall circuits not yet available at training time", "CONFIRMED"),
 ("No effect of odorants on naive pupae / washing trained pupae", "NO CHEMICAL LEGACY",
  "mechanism is neural persistence, not carryover chemicals", "RULES OUT ALTERNATIVE"),
]
print("\n" + "="*76)
print("POST-HOC TEST: Blackiston et al. 2008 (Manduca sexta) vs SCAD predictions")
print("="*76)
for obs, result, pred, verdict in POSTHOC:
    print(f"  [{verdict}] {obs} <- {pred}")
out["posthoc"] = [list(p) for p in POSTHOC]

# ---------------------------------------------------------------------------
# FIGURE: left = alpha comparison across taxa; right = retention prediction.
# ---------------------------------------------------------------------------
fig, axes = plt.subplots(1, 2, figsize=(13.5, 5))
ax = axes[0]
task_names = ["larval_foraging", "adult_nectar/foraging", "eclosion_gate"]
x = np.arange(len(task_names)); width = 0.26
bar_colors = {"butterfly": "#38a", "beetle": "#ca5", "moth": "#7c6"}
for i, (taxon, d) in enumerate(TAXA.items()):
    vals = [d["larval_foraging"] or np.nan,
            d["adult_nectar"] if d["adult_nectar"] else np.nan,
            d["eclosion_gate"]]
    bars = ax.bar(x + (i-1)*width, vals, width, color=bar_colors[taxon], label=taxon)
    for b, v in zip(bars, vals):
        if not np.isnan(v):
            ax.text(b.get_x()+b.get_width()/2, v+0.8, f"{v:.1f}", ha="center", fontsize=7)
ax.set_xticks(x); ax.set_xticklabels(task_names, fontsize=9)
ax.set_ylabel("alpha = tau_env/tau_loop (channel budget)")
ax.set_ylim(0, 52)
ax.legend(fontsize=8); ax.grid(alpha=0.25, axis="y")
ax.set_title("Cross-taxa channel budgets\n(tightness ranking transfers: eclosion gate tightest in all three)")

ax = axes[1]
T = np.linspace(4, 60, 300)
ret = [survival(t)*100 for t in T]
ax.plot(T, ret, color="#a33", label=f"H_fixed (t_half={T_HALF_SUB:.0f} d)")
for taxon, d in TAXA.items():
    Tp = d["T_pupa_days"]
    ax.scatter([Tp], [survival(Tp)*100], s=80, c=bar_colors[taxon], zorder=5,
               label=f"{taxon} (T={Tp:.0f} d)")
ax.axhline(50, ls="--", c="k", lw=0.8); ax.text(46, 52, "50% threshold", fontsize=8)
ax.set_xlabel("storage window T_window (days)"); ax.set_ylabel("retention (%)")
ax.set_ylim(0, 105); ax.legend(fontsize=8, loc="upper right")
ax.grid(alpha=0.25)
ax.set_title("Predicted retention across taxa\n(all short-window -> similar; voltinism dominates)")
plt.tight_layout()
plt.savefig(_os.path.join(OUT_DIR, "cross_taxa.png"), dpi=140)
print("\nWrote cross_taxa.png")

with open(_os.path.join(OUT_DIR, "cross_taxa.json"), "w") as f:
    json.dump(out, f, indent=1)
print("Wrote cross_taxa.json")

lines = ["# SCAD Cross-Taxa Check: Beetles and Moths vs the Butterfly Baseline",
         "",
         "Reproduce: `python3 formal/scad_cross_taxa.py`. Figure: `results/models/cross_taxa.png`.",
         "",
         "## Does the framework transfer?",
         "",
         "| taxon | larval foraging alpha | adult task alpha | eclosion gate (W4) | T_pupa (d) | predicted retention (H_fixed, t_half=14 d) |",
         "|---|---|---|---|---|---|"]
for taxon, d in TAXA.items():
    an = f"{d['adult_nectar']:.0f}" if d["adult_nectar"] else "n/a (solids/oviposition)"
    lines.append(f"| {taxon} | {d['larval_foraging']:.0f} | {an} | {d['eclosion_gate']:.1f} "
                 f"| {d['T_pupa_days']:.0f} | ~{survival(d['T_pupa_days'])*100:.0f}% |")
lines += ["",
         "**Verdict:** the tightness ranking transfers — in all three taxa the eclosion",
         "gate is the tightest continuous-channel task and larval foraging the loosest.",
         "Retention predictions are nearly identical across the three because T_window",
         "is similar (12-15 d): **voltinism/diapause dominates taxon identity** for memory",
         "across metamorphosis, not phylogeny per se. Coleoptera anchors are weaker",
         "(less learning literature) — designated as the measurement to close this gap.",
         "",
         "## Empirical post-hoc test (Manduca sexta, Blackiston et al. 2008)",""]
for obs, result, pred, verdict in POSTHOC:
    lines.append(f"- **{verdict}**: {obs} — predicted by: {pred}")
lines += ["",
         "All four observations are consistent with the SCAD reading; the L3-loss is the",
         "sharpest one because it falsifies decay-only models (same T_window, same",
         "substrate) and confirms the G_circuit availability gate from Part A.",
         "",
         "## Where SCAD is wrong / strained (informative part)",
         "1. **Beetle anchors are assumptions, not measurements** — Coleoptera learning",
         "   literature is thinner; the transfer claim for beetles rests on shared",
         "   holometabolous architecture plus order-of-magnitude timescales.",
         "2. **Taxon-level generality is underdetermined by retention data alone:** all three",
         "   taxa sit in one narrow T_window band, so the cross-taxa check cannot separate",
         "   'framework transfers' from 'all these species have similar storage windows'.",
         "   The discriminating comparison remains long-window vs short-window (Part A).",
         "3. **G_circuit has no SCAD-native formulation yet:** it is an availability gate on",
         "   the substrate, not a decay process; N6 tag-overlap does not generate it.",
         ""]
with open(_os.path.join(OUT_DIR, "cross_taxa.md"), "w") as f:
    f.write("\n".join(lines))
print("Wrote cross_taxa.md")
f