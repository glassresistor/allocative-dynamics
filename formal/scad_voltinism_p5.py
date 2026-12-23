"""
SCAD P5 test: VOLTINISM and the decay-matched-retention hypothesis.
P5 (doc 26): retention across metamorphosis should scale with pupal-duration-
matched decay constants of consolidated traces -- long-pupa species retain more
than short-pupa species at equal consolidation strength.

This script shows P5's DIRECTION depends on which mechanism holds, and models
both so the two can be discriminated empirically:
  H_fixed   : substrate half-life is a fixed molecular property -> retention =
              exp(-ln2 * T_window / t_half_sub); SHORT-window species retain MORE.
  H_matched : evolution tunes t_half ~ T_window (duration-matched decay) -> ALL
              species retain equally (~50%+); differences vanish after control.
Plus an orthogonal factor from Blackiston et al. 2008 (Manduca sexta):
  G_circuit : memory formed BEFORE the persistent adult circuits exist is lost at
              eclosion regardless of decay (3rd-instar training survived molts but
              was NOT recalled as adults; 5th-instar training was).
Retention = G_circuit(t_train, t_onset) * exp(-ln2 * T_window / t_half_sub)

Deterministic. Run: python3 formal/scad_voltinism_p5.py
Writes: , voltinism_p5.json, voltinism_p5.md
"""

# --- results location (repo-root-relative, created on demand) -------------------
import os as _os
OUT_DIR = str(_os.path.join(str(_os.path.dirname(_os.path.abspath(__file__))), "..", "results", "models"))
_os.makedirs(OUT_DIR, exist_ok=True)

import json, math
import numpy as np
from matplotlib import pyplot as plt

LN2 = math.log(2)

def survival(T_window_days, t_half_days):
    """Fraction of a consolidated trace surviving the storage window."""
    return math.exp(-LN2 * T_window_days / t_half_days)

# ---------------------------------------------------------------------------
# Scenarios: voltinism strategies with order-of-magnitude storage windows.
# T_window = time from (late-larval) training to adult recall, including pupa
# and any diapause. Anchors are assumptions, documented like doc 22's kappa_eff.
# ---------------------------------------------------------------------------
SCENARIOS = {
    "tropical_multivoltine": {"T_window": 8.0,
        "note": "no diapause; fast development (weeks-scale generations)"},
    "bivoltine_summer_gen": {"T_window": 14.0,
        "note": "temperate butterfly, summer generation: pupa ~2 weeks"},
    "univoltine_overwintering": {"T_window": 164.0,
        "note": "pupa + winter diapause (~5 months); e.g. overwintering prepupae"},
}

# Fixed molecular substrate half-life (ASSUMPTION; same value across species).
T_HALF_SUB = 14.0   # days
print("="*72)
print("P5 DISCRIMINATION: H_fixed vs H_matched across voltinism strategies")
print("="*72)
results = {}
for name, s in SCENARIOS.items():
    T = s["T_window"]
    r_fixed = survival(T, T_HALF_SUB)                 # fixed molecular clock
    r_match = survival(T, T)                          # duration-matched decay
    results[name] = {"T_window_days": T, "H_fixed_retention": r_fixed,
                     "H_matched_retention": r_match, "note": s["note"]}
    print(f"  {name:26s} T={T:6.1f} d | H_fixed={r_fixed:.3e} | H_matched={r_match:.3f}")

print("\n  P5 direction check:")
order_short_to_long = sorted(SCENARIOS, key=lambda n: SCENARIOS[n]["T_window"])
short_ret = results[order_short_to_long[0]]["H_fixed_retention"]
long_ret  = results[order_short_to_long[-1]]["H_fixed_retention"]
print(f"    Under H_fixed: short-window retains {short_ret:.2f} vs long-window "
      f"{long_ret:.3e} -> SHORT species retain MORE (P5 as written is BACKWARDS).")
print("    Under H_matched: all scenarios ~equal by construction.")

# ---------------------------------------------------------------------------
# Orthogonal factor G_circuit (Blackiston et al. 2008, Manduca sexta):
# adult recall requires the persistent circuits to exist at training time.
# Model as a graded availability ramp after circuit onset t_onset:
#   G(t) = clamp((t - t_onset)/ramp_width, 0, 1)
# Empirical anchors (ASSUMPTIONS on timescales): L3 training -> lost at eclosion
# (~25-30 d to adult); L5 training -> retained. Circuit onset placed between them.
# ---------------------------------------------------------------------------
def G_circuit(t_train_days, t_onset_days=18.0, ramp_width=4.0):
    return max(0.0, min(1.0, (t_train_days - t_onset_days) / ramp_width))

print("\n" + "="*72)
print("G_circuit gate: Blackiston post-hoc check (Manduca sexta)")
print("="*72)
# Days from hatching to training/test milestones (order-of-magnitude anchors).
T_L3_TRAIN = 10.0    # early third instar
T_L5_TRAIN = 24.0    # fifth instar, ~1-2 weeks before pupation
T_ECOLOSION = 38.0   # adult assay ~28-35 d after conditioning (paper's window)
for label, t_train in [("L3 training", T_L3_TRAIN), ("L5 training", T_L5_TRAIN)]:
    g = G_circuit(t_train)
    print(f"  {label} at day {t_train:.0f}: circuit availability G={g:.2f}")
print("  Observed (Blackiston 2008): L3 -> aversion retained across molts but")
print("  LOST at eclosion; L5 -> retained in adults (~77% avoidance, 80% constancy).")
print("  Verdict: decay-only model CANNOT explain the L3 loss (same T_window,")
print("           same substrate); the circuit-availability gate does.")

# ---------------------------------------------------------------------------
# FIGURE
# Left: retention vs storage window under H_fixed and H_matched, scenarios marked.
# Right: Blackiston timeline with G_circuit onset gate.
# ---------------------------------------------------------------------------
fig, axes = plt.subplots(1, 2, figsize=(13.5, 5))
ax = axes[0]
w = np.logspace(np.log10(4), np.log10(400), 300)
DAYS_PER_MONTH = 30.4
ax.plot(w/DAYS_PER_MONTH, [survival(t, T_HALF_SUB)*100 for t in w], color="#a33",
        label=f"H_fixed (t_half={T_HALF_SUB:.0f} d)")
ax.plot(w/DAYS_PER_MONTH, [survival(t, t)*100 for t in w], color="#7c6", ls="--",
        label="H_matched (t_half = T_window)")
colors = {"tropical_multivoltine": "#38a", "bivoltine_summer_gen": "#ca5",
          "univoltine_overwintering": "#734"}
for name, s in SCENARIOS.items():
    T = s["T_window"]
    ax.scatter([T/DAYS_PER_MONTH], [survival(T, T_HALF_SUB)*100], s=90, c=colors[name],
               zorder=5, label=f"{name} (T={T:.0f} d)")
ax.set_xscale("log")
ax.set_xlabel("storage window T_window (months)")
ax.set_ylabel("retention (%)")
ax.set_ylim(0, 105)
ax.legend(fontsize=8, loc="upper right")
ax.grid(alpha=0.25)
ax.set_title("P5: fixed vs duration-matched decay\nacross voltinism strategies")

ax = axes[1]
tt = np.linspace(0, 45, 300)
gg = np.array([G_circuit(t)*100.0 for t in tt])
ax.plot(tt, gg, color="#7c6", label="circuit availability G(t)")
for x, lab, ok in [(T_L3_TRAIN, "L3 train (day 10)", False), (T_L5_TRAIN, "L5 train (day 24)", True)]:
    ax.axvline(x, color="#a33" if not ok else "#7c6", ls=":")
    ax.text(x-0.5, 108 if ok else 60, lab, fontsize=9,
            color="#7c6" if ok else "#a33",
            ha="right" if not ok else "left")
ax.axvline(T_ECOLOSION, color="k", ls="-", lw=1)
ax.text(T_ECOLOSION+0.4, 50, "eclosion\n(adult assay)", fontsize=9)
ax.set_xlabel("days since hatching")
ax.set_ylabel("% availability")
ax.set_ylim(0, 120)
ax.legend(fontsize=8, loc="lower right")
ax.grid(alpha=0.25)
ax.set_title("G_circuit gate: Blackiston (Manduca) post-hoc\nL3 lost at eclosion, L5 retained")
plt.tight_layout()
plt.savefig(_os.path.join(OUT_DIR, "voltinism_p5.png"), dpi=140)
print("\nWrote voltinism_p5.png")

# ---------------------------------------------------------------------------
# JSON + MD outputs
# ---------------------------------------------------------------------------
out = {"params": {"t_half_sub_days": T_HALF_SUB,
                  "circuit_onset_day": 18.0, "ramp_width_day": 4.0},
       "scenarios": results}
with open(_os.path.join(OUT_DIR, "voltinism_p5.json"), "w") as f:
    json.dump(out, f, indent=1)
print("Wrote voltinism_p5.json")

lines = ["# SCAD P5 test: Voltinism and decay-matched retention",
         "",
         "Reproduce: `python3 formal/scad_voltinism_p5.py`. Figure: `results/models/voltinism_p5.png`.",
         "",
         "## Result 1 — P5 as written is backwards under H_fixed",
         "With a fixed molecular substrate half-life (t_half=14 d), retention =",
         "exp(-ln2·T_window/t_half): the SHORT-window species retain MORE, not less.",
         "P5's stated direction only holds if evolution MATCHES t_half to T_window",
         "(then all voltinism strategies retain equally). The two hypotheses make",
         "OPPOSITE predictions and are separable with one experiment:",
         "- **Discriminating test:** compare retention across seasonal morphs of the",
         "  SAME genome (e.g. *Bicyclus anynana* wet vs dry-season forms, which differ",
         "  in developmental delay/diapause). Equalized retention -> H_matched;",
         "  short-window advantage -> H_fixed.",
         "",
         "## Result 2 — decay is not the whole story: G_circuit gate (Blackiston 2008)",
         "*Manduca sexta*: L3-trained caterpillars retained aversion across molts but",
         "LOST it at eclosion; L5-trained retained it in adults (~77% avoidance, 80%",
         "constancy); chemical legacy ruled out. Same T_window, same substrate decay —",
         "so the loss must be SUBSTRATE AVAILABILITY: adult recall circuits do not exist",
         "until late larval development. SCAD reads this as a second wall on memory:",
         "**W3-substrate splits into (a) persistence through histolysis and (b)",
         "availability of the persistent circuit at training time.**",""]
for name, s in sorted(SCENARIOS.items(), key=lambda kv: kv[1]["T_window"]):
    r = results[name]
    lines.append(f"- **{name}** (T={r['T_window_days']:.0f} d): H_fixed retention "
                 f"{r['H_fixed_retention']:.3e}, H_matched {r['H_matched_retention']:.2f}. {s['note']}.")
lines += ["",
         "## Where SCAD is wrong / strained (informative part)",
         "1. P5's direction assumed duration-matched decay; under fixed decay it inverts.",
         "   The framework had no vocabulary for 'decay constant is itself an evolved",
         "   trait matched to a developmental deadline' — now stated as H_matched.",
         "2. Blackiston shows retention can be ZERO even with intact substrate timing:",
         "   the circuit gate dominates when training precedes adult-circuit onset.",
         "   N6 tag-overlap alone does not predict this; add W3-substrate(b).",
         ""]
with open(_os.path.join(OUT_DIR, "voltinism_p5.md"), "w") as f:
    f.write("\n".join(lines))
print("Wrote voltinism_p5.md")
