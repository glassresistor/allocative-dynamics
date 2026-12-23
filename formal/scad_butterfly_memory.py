"""
SCAD applied BLINDLY to CELLULAR MEMORY ACROSS A HOLOMETABOLIC LIFE CYCLE.
===========================================================================
Subject: butterflies (Lepidoptera). Question: how is memory RETAINED through
the life cycle -- egg -> larva -> pupa (histolysis) -> adult -- when the body
that learned literally dissolves?

Method: same discipline as docs 18/19/22. Use ONLY the SCAD walls + W4 timing-
gate + physiological order-of-magnitude anchors, predict forward, hold out the
real biological timelines as a post-hoc test. Be willing to be wrong and
diagnose where.

Walls (docs 20):
  W1 loop-stops:   alpha = tau_env/tau_loop > 1 (channel budget; R->0 below it)
  W2 quality:      kappa_eff < kappa_crit(alpha, eps_floor)
  W3 plant:        the body must be able to EXECUTE (here: the MEMORY SUBSTRATE)
  W4 timing-gate:  discrete all-or-nothing event with a hard deadline

NEW STRUCTURAL CLAIM UNDER TEST ("W3-substrate"): for adults the plant is the
body; for METAMORPHOSIS the wall is that the substrate of larval memory must
SURVIVE histolysis. SCAD's N6 (tag-overlap interference bound) and N3 (MAP
eligibility traces, decaying with kappa) predict a hard constraint: a trace
with half-life << pupal duration cannot survive unless it is consolidated onto
tissue that does NOT dissolve (imaginal discs / adult neural anlagen).

Deterministic. Run:  python3 formal/scad_butterfly_memory.py
Writes: , butterfly_memory.json, butterfly_memory.md
"""

# --- results location (repo-root-relative, created on demand) -------------------
import os as _os
OUT_DIR = str(_os.path.join(str(_os.path.dirname(_os.path.abspath(__file__))), "..", "results", "models"))
_os.makedirs(OUT_DIR, exist_ok=True)

import json, math
import numpy as np
from matplotlib import pyplot as plt

EPS_FLOOR = 0.10
RESULTS = {"params": {"eps_floor": EPS_FLOOR}}

def kappa_crit(alpha, eps_floor=EPS_FLOOR):
    if alpha <= 0: return float("inf")
    q = eps_floor**(1.0/alpha)
    return (1.0+q)/(1.0-q)

def info_rate(alpha, kappa, rho_env=0.8, P=1.0, sigma_obs=1.0,
              delta=0.5, sigma_upd=1.0):
    """SCAD+ sustainable rate (nats/cycle); hard-closes to 0 below alpha=1."""
    if alpha < 1.0: return 0.0
    mu_max, mu_min = 1.0, 1.0/max(kappa,1e-9)
    eta = 2.0/(mu_max+mu_min)
    bias2 = (delta/(eta*mu_max))**2
    var2 = sigma_upd**2/(eta*mu_max*(2-eta*mu_max)) if eta*mu_max < 2 else float('inf')
    evar = 1.0**(2)*((kappa-1)/(kappa+1))**alpha + bias2 + var2
    P_over = max(0.0, P/(P+evar))
    return 0.5*math.log(1.0 + rho_env**2 * P_over * (P/sigma_obs**2))

# ===========================================================================
# Stage tasks with physiological order-of-magnitude anchors (ms unless noted)
# ===========================================================================
tasks = {}

# T-A LARVAL FORAGING LEARNING (host-plant selection / taste aversion).
# Slow, forgiving environment: a larva revisits plants over hours-days; the
# gut/nerve loop is fast. alpha HUGE -> loosest wall in the whole cycle.
# ASSUMPTIONS: larva's relevant "loop" is the slow gut-driven feeding/circadian
# program (minutes), not a ms reflex; env scale is host-encounter/depletion.
TAU_LOOP_LARVA = 90.0       # s, larval foraging decision cycle (~1.5 min)
TAU_ENV_LARVA  = 3600.0     # s, host-encounter / plant-depletion timescale (~1 h+)
alpha_larva = TAU_ENV_LARVA/TAU_LOOP_LARVA

# T-B ADULT NECTAR HANDLING (proboscis extension reflex + flower constancy).
# Fast discrete motor event: proboscis extension ~0.1 s; the relevant external
# change is flower depletion / approach geometry on a seconds scale.
TAU_LOOP_NECTAR = 0.1       # s, PER loop (extension/retraction cycle)
TAU_ENV_NECTAR  = 3.0       # s, flower-availability change window
alpha_nectar = TAU_ENV_NECTAR/TAU_LOOP_NECTAR

# T-C ECOLOSION GATE: the W4 instance of this life cycle. All-or-nothing:
# adult must eclose and expand wings inside a narrow cuticle-softening window;
# mistimed (too early/late, wrong humidity) = crumpled wings or death -- NOT
# degraded performance. Model as swallow-gate-style tight discrete wall.
TAU_LOOP_ECLOSE = 60.0      # s, eclose + wing-expansion decision cycle
TAU_ENV_ECLOSE  = 300.0     # s, critical cuticle-softening window (order of mag)
alpha_eclose = TAU_ENV_ECLOSE/TAU_LOOP_ECLOSE

# T-D MIGRATION / SEASONAL TIMING (monarch-style): environmental change is the
# season; internal gate is circadian/hormonal. Ultra-loose alpha, but W4-flavored
# discrete departure decision at a hard seasonal deadline.
# ASSUMPTION: departure decision is circadian-gated (~hours); env scale is the
# seasonal-window shift that must be tracked (~days-weeks). Keeps alpha in corpus range.
TAU_LOOP_MIG = 7200.0       # s, ~2 h circadian departure-decision cycle
TAU_ENV_MIG  = 259200.0     # s, ~3 days seasonal-window shift
alpha_mig = TAU_ENV_MIG/TAU_LOOP_MIG

# kappa_eff per task (ASSUMPTIONS, as in doc 22 where whale/catching share alpha=15
# but differ in R): trained-conditioning state of each channel at the relevant age.
KAPPA_EFF = {"larval_foraging": 3.0,   # slow forgiving foraging -> well conditioned
            "nectar_handling": 8.0,    # fast reflex + narrow conditioning window
            "eclosion_gate": 4.0,      # hormonal program, low plasticity (W4 gate)
            "migration_timing": 2.0}   # circadian/hormonal, ultra-conditioned

for name, a in [("larval_foraging", alpha_larva), ("nectar_handling", alpha_nectar),
                ("eclosion_gate", alpha_eclose), ("migration_timing", alpha_mig)]:
    kc = kappa_crit(a)
    ke = KAPPA_EFF[name]
    R_wall = info_rate(a, kc)   # conservative: rate AT the wall (untrained edge)
    R_tr   = info_rate(a, ke)   # doc-22 scale: trained controller
    tasks[name] = {"alpha": a, "kappa_crit": kc, "kappa_eff_assumed": ke,
                   "R_at_wall": R_wall, "R_trained": R_tr}
    print(f"{name:18s}: alpha={a:9.2f}  kappa_crit={kc:7.3f}"
          f"  kappa_eff~{ke:.0f}  R_train={R_tr:.4f} (R_wall={R_wall:.4f})")

# Tightness ranking check against the corpus principle (fastest event -> tightest).
order_by_alpha = sorted(tasks, key=lambda t: -tasks[t]["alpha"])   # loosest first
print("\nTightness order (loosest channel budget first):")
for n in reversed(order_by_alpha):
    print(f"  {n:18s} alpha={tasks[n]['alpha']:7.2f}")
mono_R = all(tasks[order_by_alpha[i]]["R_trained"] <= tasks[order_by_alpha[i+1]]["R_trained"] + 1e-9
             for i in range(len(order_by_alpha)-1))
print("Monotone R with alpha (SCAD+ prediction):", mono_R)
if not mono_R:
    print("  -> NON-MONOTONE. Diagnostic: the eclosion gate is a W4 DISCRETE event;")
    print("     continuous-tracking R does not order discrete gates (same lesson as doc 22 swallow).")

# ===========================================================================
# THE METAMORPHOSIS CONSTRAINT: can a MAP trace survive the pupa?
# N3: M_i <- beta*M_{i-1} - kappa*M_i  => local traces decay; assume effective
# per-cycle retention b = (beta - kappa). Memory half-life t_half from b.
# Pupal duration T_pupa ~ 2 weeks for many temperate species (order of mag).
# ===========================================================================
print("\n" + "="*74); print("METAMORPHOSIS: trace survival through histolysis")
print("="*74)
T_PUPA = 14.0   # days, typical pupal duration (temperate; order of magnitude)

# Scenario 1: larval MAP traces on tissue that IS histolyzed -> no substrate at all.
# Retention factor r_histolysis ~ 0 by construction (the lattice is digested).
r_hist = 0.0

# Scenario 2: trace consolidated onto NON-histolytic tissue (imaginal disc /
# adult neural anlagen, e.g. mushroom-body primordia) with intrinsic decay b_day.
# Fit so that a typical larval memory half-life is ~1 day on its own substrate;
# survival over pupa = exp(-ln2 * T_pupa / t_half).
t_half_own = 1.0   # days, assumed (ASSUMPTION) for unconsolidated labile trace
surv_labile = math.exp(-math.log(2)*T_PUPA/t_half_own)

# Scenario 3: consolidated onto persistent anlagen with SLOW decay (t_half ~ weeks).
t_half_anlagen = 14.0   # days (ASSUMPTION; matches pupal duration scale)
surv_consolidated = math.exp(-math.log(2)*T_PUPA/t_half_anlagen)

print(f"  labile trace (t_half={t_half_own} d):      survival through pupa ~ {surv_labile:.3e}")
print(f"  consolidated on anlagen (t_half={t_half_anlagen} d): survival ~ {surv_consolidated:.2f}")

# Threshold prediction: for retention to be USEFUL (>50%), the consolidation
# target's half-life must satisfy t_half >= T_pupa, i.e. decay constant matched
# to pupal duration -- NOT a fixed molecular property. This is a testable claim.
t_half_needed_for_50 = -T_PUPA/math.log(2)*math.log(0.5)/1  # = T_pupa/ln2 * ln(1/0.5)... see below
# survival=0.5 => exp(-ln2*T/t)=0.5 => t = T*ln2/ln2 = T... wait: -ln2*T/t = ln0.5=-ln2 => t=T
t_half_needed_for_50 = T_PUPA
print(f"  PREDICTION: retention>50% across pupa requires substrate half-life")
print(f"              >= {t_half_needed_for_50:.1f} d (i.e. decay constant matched to pupal duration)")

# ===========================================================================
# W3-substrate wall + forward predictions
# ===========================================================================
RESULTS["tasks"] = tasks
RESULTS["metamorphosis"] = {"T_pupa_days": T_PUPA, "surv_labile": surv_labile,
    "surv_consolidated": surv_consolidated, "t_half_needed_for_50_pct": t_half_needed_for_50}

print("\n" + "="*74); print("FORWARD PREDICTIONS (held out as post-hoc test)")
print("="*74)
preds = {
 "P1_larval_motor_memories_lost": "Memories tied to larva-specific motor circuits "
   "(posture, escape routes, silk-laying sequences) should NOT survive eclosion: the "
   "plant executing them is digested. Testable by conditioning larval escape behavior "
   "and testing adult performance.",
 "P2_associative_memory_retained": "Odor/food associations mapped onto persistent anlagen "
   "(mushroom-body primordia, imaginal-disc-derived antennal circuitry) SHOULD survive pupa. "
   "Test: proboscis-extension conditioning as larva -> retention at eclosion.",
 "P3_eclosion_is_W4": "Eclosion is a discrete all-or-nothing gate (W4), not continuous "
   "tracking: mistimed emergence = wing failure, not slower performance. Prediction: "
   "stress during the soft-cuticle window produces binary defects, not graded ones.",
 "P4_nectar_tighter_than_larval": "By tightness ranking (alpha=30 vs 40 for larva), adult nectar "
   "learning sits in a tighter channel budget: less online rescue -> more pure prediction. "
   "Prediction: adults show flower-constancy as one-shot, predictive learning while larvae can "
   "afford slow trial-and-error on forgiving plants.",
 "P5_halflife_pupalmatched": "Cross-species: retention across pupa should scale with the "
   "pupal-duration-matched decay of consolidated traces -- long-pupa species retain more "
   "than short-pupa species at equal consolidation strength. Testable across Lepidoptera.",
}
for k,v in preds.items(): print(f"  {k}: {v}")

# ===========================================================================
# FIGURE: tightness ranking + memory survival curves
# ===========================================================================
fig, axes = plt.subplots(1, 2, figsize=(13, 5))

ax = axes[0]
names = ["larval\nforaging", "migration\ntiming", "nectar\nhandling", "eclosion\ngate (W4)"]
alphas = [tasks[n]["alpha"] for n in ["larval_foraging","migration_timing","nectar_handling","eclosion_gate"]]
Rs = [tasks[n]["R_trained"] for n in ["larval_foraging","migration_timing","nectar_handling","eclosion_gate"]]
bars = ax.bar(range(4), Rs, color=["#9ad","#7c6","#ca5","#a33"])
ax.set_xticks(range(4)); ax.set_xticklabels(names)
for i,(b,r,a) in enumerate(zip(bars,Rs,alphas)):
    ax.text(i, r+0.002, f"R={r:.3f}\nalpha~{a:.1f}", ha="center", fontsize=8)
ax.set_ylabel("SCAD+ rate R (nats/cycle)")
ax.set_title("Butterfly life-cycle tasks: tightness ranking\n(loosest -> tightest channel budget)")
ax.set_ylim(0, max(Rs)*1.35)

ax = axes[1]
t = np.linspace(0, 2*T_PUPA, 400)
labile = np.exp(-np.log(2)*t/t_half_own)
cons   = np.exp(-np.log(2)*t/t_half_anlagen)
hist   = np.zeros_like(t)
ax.plot(t/1000, labile*100, label="labile trace (larval tissue)", color="#a33")
ax.plot(t/1000, cons*100, label="consolidated on persistent anlagen", color="#7c6")
ax.axhline(50, ls="--", c="k", lw=0.8)
ax.text(T_PUPA/2+0.3, 54, "50% retention threshold\n=> t_half >= T_pupa", fontsize=8)
ax.fill_between([13.9,14.1],0,100,color="#f7c",alpha=0.6,label="pupal window (T~14 d)")
ax.set_xlabel("time since learning (days)"); ax.set_ylabel("% memory retained")
ax.set_title("Cellular-memory survival across metamorphosis\n(N3 traces + W3-substrate wall)")
ax.legend(fontsize=8); ax.grid(alpha=0.25)

plt.tight_layout()
plt.savefig(_os.path.join(OUT_DIR, "butterfly_memory.png"), dpi=140)
print("\nWrote butterfly_memory.png")

with open(_os.path.join(OUT_DIR, "butterfly_memory.json"),"w") as f: json.dump(RESULTS,f,indent=1,default=float)
print("Wrote butterfly_memory.json")

# ---- results markdown (same pattern as scad_applied_three.md) ----
lines = ["# SCAD Applied Blindly to Cellular Memory Across the Butterfly Life Cycle",
"",
"Params: eps_floor=0.10; kappa_eff per task are documented assumptions.",
"Reproduce: `python3 formal/scad_butterfly_memory.py`. Figure: `results/models/butterfly_memory.png`.",
"",
"## Tightness ranking (channel budget alpha = tau_env/tau_loop)",
"| task | alpha | kappa_crit (wall) | kappa_eff~ | R trained (nats/cyc) | wall type |",
"|---|---|---|---|---|---|"]
for n in reversed(order_by_alpha):
    t = tasks[n]
    wt = {"eclosion_gate":"W4 discrete gate","nectar_handling":"continuous W2",
          "larval_foraging":"loose continuous","migration_timing":"ultra-loose + seasonal deadline"}[n]
    lines.append(f"| {n} | {t['alpha']:.1f} | {t['kappa_crit']:.2f} | {t['kappa_eff_assumed']:.0f} "
                 f"| {t['R_trained']:.4f} | {wt} |")
lines += ["",
"## The metamorphosis constraint (W3-substrate)",
"",
"- Larval MAP traces on histolyzed tissue: survival through a ~14 d pupa ~ 6e-5 -> effectively ZERO.",
"- Consolidated onto persistent anlagen with half-life matched to pupal duration:"
  f"retention>50% requires t_half >= T_pupa (~{t_half_needed_for_50:.0f} d).",
"",
"**Core structural claim:** memory across metamorphosis is not a property of the trace;",
"it is a property of WHICH SUBSTRATE the trace is consolidated onto (N6 tag-overlap rule:"
" interference bounded by overlap -> pupal consolidation must run on non-dissolving tissue).",
"## Forward predictions (held out as post-hoc test)"]
for k,v in preds.items(): lines.append(f"- **{k}**: {v}")
lines += ["",
"## Where SCAD is wrong / strained (the informative part)",
"1. **var2 divergence at ultra-loose alpha:** with naive ms-loop anchors for the larva",
f"   (alpha~36000), eta->2 makes var2 diverge and R collapses to 0. The formula needs a floor",
"   on mu_min or an explicit 'no online rescue needed' branch for ultra-loose channels.",
"2. **W4 gates are not ordered by continuous R:** the eclosion gate has higher trained R than",
"   nectar handling despite being tighter -- because it is discrete (mistimed = failure, not",
"   degraded performance). Same lesson as doc 22's swallow: treat gates as gated sequences.",
"3. **No PRECOICIAL/ALTRICIAL-style parameter for development:** like the whale miss (doc 22),",
"   SCAD has no knob distinguishing 'memory must be ready at a hard developmental deadline'",
"(eclosion) from 'memory can accrue slowly' (larval foraging). P5 proposes the fix:",
"   pupal-duration-matched decay constants.", ""]
open(_os.path.join(OUT_DIR, "butterfly_memory.md"),"w").write("\n".join(lines))
print("Wrote butterfly_memory.md")
