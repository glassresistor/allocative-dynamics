"""
Human visual-motor hierarchy model for ball catching.
=============================================================================
Applies the variable-k / variable-kappa framework (docs 17) to the real human
visual system and evaluates hand-eye coordination, answering:
   "Given this framing, how long before a human could catch a ball?"

Method: assign each stage of the visual-motor hierarchy a REAL anatomical
integration/latency time tau_loop (ms), from established physiology. For a ball
in flight for T_ball seconds, the number of integration cycles a level gets is
   alpha_n = T_ball / tau_loop,n.
A level can only drive an in-flight correction if alpha_n > 1 (it completes at
least one cycle before the ball arrives); otherwise it must rely on a pre-formed
internal model (prediction), not online tracking. This is the loop-stops wall
(docs 17 Part 1) applied to a real task.

The QUALITY wall (docs 17 Part 2): within-throw, the fast visual-motor loop has
budget alpha_fast = T_ball/tau_loop,fast and must converge on an intercept whose
error landscape is anisotropic (timing errors are catastrophic, lateral-angle
errors tolerable) -> condition number kappa. It catches iff
   kappa_eff < kappa_crit(alpha_fast, eps_floor).
An untrained controller has high effective kappa (unknown command->outcome map);
a trained one (cerebellar/internal model + gain normalization) compresses it.
This is relief mechanism 1 (docs 17 S4) applied to real hand-eye coordination.

"How long to catch" decomposes into THREE timescales, all computed below:
  (A) EXECUTION (per throw): T_ball. A skilled catcher catches within one flight
      iff the fast loop is inside both walls. No extra time needed.
  (B) SKILL ACQUISITION (practice): the slow per-throw learning loop converges in
      N = ln(eps_floor)/ln(rho_slow) throws -> seconds-to-minutes of active practice
      for an adult with mature hardware.
  (C) DEVELOPMENTAL MATURATION (why kids take years): hardware alpha rises with
      myelination, effective kappa falls with experience; catching emerges when
      BOTH walls are crossed. Order-of-magnitude illustration -> ~2-7 yr window.

Every tau_loop is a named physiological anchor; every kappa is a clearly-labeled
order-of-magnitude ASSUMPTION (the anisotropy of the intercept landscape) with a
stated measurement method. Deterministic. Run:
   python3 formal/visual_catching_model.py
Writes: , visual_catching_results.json, visual_catching_results.md
"""

# --- results location (repo-root-relative, created on demand) -------------------
import os as _os
OUT_DIR = str(_os.path.join(str(_os.path.dirname(_os.path.abspath(__file__))), "..", "results", "models"))
_os.makedirs(OUT_DIR, exist_ok=True)

import json, math
import numpy as np
from matplotlib import pyplot as plt

LAM = 0.0
EPS_FLOOR = 0.10   # residual intercept error that still counts as a catch (fraction)
RESULTS = {"params": {"lam": LAM, "eps_floor": EPS_FLOOR}}

def kappa_crit(alpha, eps_floor=EPS_FLOOR, lam=LAM):
    if alpha <= 0: return float("inf")
    c = (1-lam); q = eps_floor**(1.0/alpha)
    return (c+q)/(c-q)

# ---------------------------------------------------------------------------
# The visual-motor hierarchy with REAL anatomical timescales (ms).
# tau_loop = that stage's own integration/processing time (not cumulative).
# Anchors in comments; these are established ranges, central values used.
# ---------------------------------------------------------------------------
HIER = [
    # name,                      tau_loop(ms), anchor
    ("L0  Photoreceptors (cones)", 50.0,  "cone phototransduction + response peak ~40-80ms"),
    ("L1  RGC + optic nerve",      20.0,  "ganglion spike latency; short optic conduction"),
    ("L2  LGN",                    10.0,  "relay, minimal integration"),
    ("L3  V1",                     40.0,  "simple/complex cell integration window ~30-50ms"),
    ("L4  V2/V3",                  50.0,  "+10-15ms per cortical stage"),
    ("L5  V4 (form/color)",        60.0,  "higher visual form processing"),
    ("L6  MT/V5 (motion)",         80.0,  "motion integration window ~50-100ms"),
    ("L7  Parietal intercept",     200.0, "LIP/7a evidence accumulation ~100-300ms"),
    ("L8  Premotor planning",      150.0, "motor plan formation ~100-200ms"),
    ("L9  Motor+muscle exec",       80.0, "corticomuscular 20-40ms + contractile 50ms"),
]
# Parallel FAST subcortical reflex route (retina->superior colliculus->brainstem/spinal):
TAU_REFLEX = 35.0   # ms, orienting/defensive reflex latency
# Slowest deliberative level (prefrontal) that is NOT in the catch loop:
TAU_PREFRONTAL = 800.0  # ms, deliberative/willful re-planning (a full willful plan)

names  = [h[0] for h in HIER]
taus   = np.array([h[1] for h in HIER])
anchors= [h[2] for h in HIER]

# ---------------------------------------------------------------------------
# Ball flight times (real throws): T_ball in ms.
#  ~30 m/s over ~18m (fast) -> ~0.6s; casual 10 m/s over 10m -> 1.0s;
#  very fast 40 m/s -> ~0.45s. Use a range.
# ---------------------------------------------------------------------------
T_BALLS = {"fast (30 m/s)": 600.0, "medium (20 m/s)": 900.0, "slow (10 m/s)": 1000.0}

print("="*74); print("PART A: which levels participate?  alpha_n = T_ball/tau_loop,n")
print("="*74)
for label, Tb in T_BALLS.items():
    alphas = Tb/taus
    participate = alphas > 1.0
    n_part = int(participate.sum())
    dropped = [names[i] for i in range(len(names)) if not participate[i]]
    a_pref = Tb/TAU_PREFRONTAL
    print(f"\n  T_ball={label} ({Tb:.0f} ms):  {n_part}/{len(names)} visual-motor levels have alpha>1")
    for nm, tau, a in zip(names, taus, alphas):
        flag = "participate" if a>1 else "DROPS OUT"
        print(f"     {nm:26s} tau={tau:5.0f} ms  alpha={a:5.2f}  {flag}")
    print(f"     {'(prefrontal deliberation)':26s} tau={TAU_PREFRONTAL:5.0f} ms  alpha={a_pref:5.2f}  "
          f"{'participate' if a_pref>1 else 'DROPS OUT (too slow for any throw)'}")
    RESULTS.setdefault("participation", {})[label] = {
        "T_ball_ms": Tb, "alphas": alphas.tolist(),
        "n_participate": n_part, "prefrontal_alpha": a_pref}

# key claim: for a fast throw the slowest DELIBERATIVE level drops out, but all
# visual + parietal + motor levels still get >=1 cycle -> binding constraint is
# kappa (quality), not alpha (loop-stops), except at the very top.
fast_alphas = T_BALLS["fast (30 m/s)"]/taus
check_prefrontal_drops = (T_BALLS["fast (30 m/s)"]/TAU_PREFRONTAL) < 1.0
check_all_visual_participate = bool((fast_alphas > 1.0).all())
print("\n  [claim] prefrontal deliberation drops out for a fast throw:"
      , check_prefrontal_drops)
print("  [claim] all visual+parietal+motor levels still participate (alpha>1):",
      check_all_visual_participate)

# ---------------------------------------------------------------------------
# PART B: the quality wall for the FAST within-throw loop -> catch or miss.
# tau_loop,fast = fastest closed visual-motor feedback cycle (~V1..motor +
# sensory reafference). Take 60 ms. alpha_fast = T_ball/tau_loop,fast.
# ---------------------------------------------------------------------------
print()
print("="*74); print("PART B: quality wall of the fast within-throw loop")
print("="*74)
TAU_FAST = 60.0   # ms, fastest closed visual-motor correction loop
# effective condition number of the intercept error landscape:
KAPPA_UNTRAINED = 50.0   # ASSUMPTION: unknown command->outcome map is very anisotropic
KAPPA_TRAINED   = 6.0    # ASSUMPTION: cerebellar internal model + gain norm flatten it
for label, Tb in T_BALLS.items():
    a_fast = Tb/TAU_FAST
    kc = kappa_crit(a_fast)
    untrained_catch = KAPPA_UNTRAINED < kc
    trained_catch   = KAPPA_TRAINED   < kc
    print(f"\n  T_ball={label}: alpha_fast={a_fast:5.2f}  ->  kappa_crit={kc:6.2f}")
    print(f"     untrained kappa_eff={KAPPA_UNTRAINED:4.0f} : {'CATCH' if untrained_catch else 'MISS'}")
    print(f"     trained   kappa_eff={KAPPA_TRAINED:4.0f} : {'CATCH' if trained_catch else 'MISS'}")
    RESULTS.setdefault("quality_wall", {})[label] = {
        "alpha_fast": a_fast, "kappa_crit": kc,
        "untrained_kappa": KAPPA_UNTRAINED, "trained_kappa": KAPPA_TRAINED,
        "untrained_catch": bool(untrained_catch), "trained_catch": bool(trained_catch)}

# headline: an untrained fast loop MISSES (kappa above the wall) even though it
# has plenty of cycles (alpha_fast>>1); training compresses kappa below the wall
# and the SAME hardware catches. -> hand-eye coordination = kappa reduction, not
# more speed.
kc_med = kappa_crit(T_BALLS["medium (20 m/s)"]/TAU_FAST)
check_untrained_miss = KAPPA_UNTRAINED > kc_med
check_trained_catch  = KAPPA_TRAINED   < kc_med
print("\n  [claim] untrained fast loop misses despite alpha_fast>>1 (kappa over wall):",
      check_untrained_miss)
print("  [claim] trained fast loop catches on the same hardware (kappa under wall):",
      check_trained_catch)

# ---------------------------------------------------------------------------
# PART C: how long? THREE timescales.
# ---------------------------------------------------------------------------
print()
print("="*74); print("PART C: 'how long before a human could catch a ball?'")
print("="*74)

# (A) execution per throw = T_ball (a skilled catcher catches within one flight).
print("\n  (A) EXECUTION, per throw = the ball's flight time:")
for label, Tb in T_BALLS.items():
    print(f"       {label}: catch must happen within ~{Tb/1000.0:.2f} s of flight")

# (B) skill acquisition: slow per-throw learning loop converges in N throws.
print("\n  (B) SKILL ACQUISITION, practice to converge the internal model:")
TRIAL_CYCLE_S = 3.0   # seconds per throw+reset cycle during practice
for rho_slow in [0.7, 0.8, 0.9]:
    N = math.log(EPS_FLOOR)/math.log(rho_slow)
    practice_s = N*TRIAL_CYCLE_S
    print(f"       per-throw contraction rho={rho_slow:.2f}: N={N:5.1f} throws"
          f"  -> ~{practice_s:6.0f} s of active practice ({practice_s/60.0:4.1f} min)")
    RESULTS.setdefault("skill_acquisition", {})[str(rho_slow)] = {
        "N_throws": N, "practice_seconds": practice_s}

# (C) developmental maturation. KEY HONEST POINT: for ball catching, alpha is
# NOT the binding developmental constraint -- even an infant's fast loop gets
# several cycles in a slow throw (alpha_fast>>1 at all ages). The gate is KAPPA:
# the internal-model circuit (cerebellar/parietal) that reduces effective kappa
# matures over years, and there is a MATURATION FLOOR you cannot practice your way
# under. catching emerges when kappa_floor(age) drops below kappa_crit(age).
print("\n  (C) DEVELOPMENTAL MATURATION (order-of-magnitude illustration):")
TAU_MAT = 1.2   # years, time-constant of internal-model circuit maturation
def tau_fast_age(age_y):
    # conduction speed roughly doubles birth->~5y => loop time halves
    s = 1.0 + max(0.0, (5.0-age_y))/5.0   # s=2 at age0 -> 1 at age>=5
    return TAU_FAST * s
def kappa_floor_age(age_y):
    # maturation floor of effective kappa: high at birth -> adult level by ~6y.
    # You cannot get below this no matter how much you practice (must GROW).
    return KAPPA_TRAINED + (KAPPA_UNTRAINED - KAPPA_TRAINED)*math.exp(-age_y/TAU_MAT)
Tb_dev = T_BALLS["medium (20 m/s)"]
age_grid = np.arange(0, 9, 0.1)
catch_age = None
for a in age_grid:
    tf = tau_fast_age(a); a_fast = Tb_dev/tf; kc = kappa_crit(a_fast)
    if a_fast > 1.0 and kappa_floor_age(a) < kc:
        catch_age = float(a); break
print("       assumptions: infant fast-loop ~2x slower (myelination), adult by ~5y;"
      "\n                 internal-model circuit matures with time-const ~1.2y,"
      "\n                 setting a kappa floor that practice cannot beat.")
for a in [0.5, 1.0, 2.0, 3.0, 4.0, 5.0, 7.0]:
    tf = tau_fast_age(a); a_fast = Tb_dev/tf; kc = kappa_crit(a_fast)
    kfl = kappa_floor_age(a)
    ok = (a_fast>1.0 and kfl<kc)
    print(f"       age {a:4.1f}y: alpha_fast={a_fast:5.2f}(>>1)  kappa_crit={kc:6.2f}"
          f"  kappa_floor={kfl:6.2f}  -> {'CATCHES' if ok else 'not yet'}")
print(f"       -> model crossover (kappa floor drops under kappa_crit) at ~{catch_age:.1f} years")
check_dev_window = catch_age is not None and 1.5 <= catch_age <= 7.0
check_alpha_never_binding = bool((Tb_dev/np.array([tau_fast_age(a) for a in age_grid]) > 1.0).all())
print("  [claim] alpha is NEVER the binding developmental constraint (always >>1):",
      check_alpha_never_binding)
print("  [claim] developmental crossover lands in the observed 2-7 yr window:",
      check_dev_window)
RESULTS["developmental"] = {"catch_age_years": catch_age,
    "binding_constraint": "kappa (internal-model maturation), not alpha",
    "note": "order-of-magnitude; myelination + circuit-maturation assumptions labeled"}

# ---------------------------------------------------------------------------
# Figure: 3 panels
# ---------------------------------------------------------------------------
fig, ax = plt.subplots(1, 3, figsize=(15.5, 4.8))
fig.suptitle("Human visual-motor hierarchy applied to ball catching (docs-17 walls)",
             fontsize=13)

# Panel 1: alpha_n vs level for the fast throw; mark participation + prefrontal.
x = np.arange(len(names))
a_fast_all = T_BALLS["fast (30 m/s)"]/taus
ax[0].bar(x, a_fast_all, color=np.where(a_fast_all>1,'#2e86c1','#c0392b'))
ax[0].axhline(1.0, color='k', ls=':'); ax[0].text(0, 1.05, '$\\alpha=1$ (loop stops)', fontsize=8)
ax[0].bar(len(names), T_BALLS["fast (30 m/s)"]/TAU_PREFRONTAL,
          color='#7f8c8d', label='prefrontal')
ax[0].set_xticks(list(x)+[len(names)]); ax[0].set_xticklabels(
    [nm.split('  ')[1][:6] for nm in names]+['PFC'], rotation=60, fontsize=7)
ax[0].set_title("(A) $\\alpha_n$ = T$_{ball}$/\\tau$_{loop}$ per level (fast throw)")
ax[0].set_ylabel("cycles per throw ($\\alpha_n$)"); ax[0].legend(fontsize=7)

# Panel 2: the quality wall - kappa_eff vs kappa_crit for fast/med/slow.
ax[1].axis('off')
txt = ["(B) Quality wall of the fast within-throw loop", "",
       f"$\\kappa_{{crit}}(\\alpha_{{fast}})$  (eps_floor={EPS_FLOOR}):"]
for label, Tb in T_BALLS.items():
    kc = kappa_crit(Tb/TAU_FAST)
    txt.append(f"   {label:16s} $\\kappa_{{crit}}$={kc:5.2f}")
txt += ["",
        f"untrained $\\kappa_{{eff}}$={KAPPA_UNTRAINED:.0f}  ->  MISS (over wall)",
        f"trained   $\\kappa_{{eff}}$={KAPPA_TRAINED:.0f}  ->  CATCH (under wall)",
        "",
        "=> hand-eye coordination = $\\kappa$ reduction, not more speed"]
ax[1].text(0.05, 0.95, "\n".join(txt), family='monospace', fontsize=9,
           va='top', transform=ax[1].transAxes)

# Panel 3: developmental crossover.
a_dev = age_grid; a_fast_dev = Tb_dev/np.array([tau_fast_age(a) for a in a_dev])
k_floor_dev = np.array([kappa_floor_age(a) for a in a_dev])
k_crit_dev = np.array([kappa_crit(af) for af in a_fast_dev])
ax[2].plot(a_dev, k_floor_dev, label='effective $\\kappa$ floor (maturation)')
ax[2].plot(a_dev, k_crit_dev, '--', label='$\\kappa_{{crit}}(\\alpha_{fast}(age))$')
if catch_age is not None:
    ax[2].axvline(catch_age, color='g', ls=':'); ax[2].text(catch_age+0.1, 40,
        f'crossover\n~{catch_age:.1f}y', fontsize=8, color='g')
ax[2].set_xlabel("age (years)"); ax[2].set_ylabel("condition number")
ax[2].set_title("(C) developmental: both walls crossed ~2-7y")
ax[2].legend(fontsize=8); ax[2].set_ylim(0, 55)

fig.tight_layout(rect=[0,0,1,0.94])
fig.savefig(_os.path.join(OUT_DIR, "visual_catching_model.png"), dpi=120)
print("\nwrote visual_catching_model.png")

# ---------------------------------------------------------------------------
with open(_os.path.join(OUT_DIR, "visual_catching_results.json"), "w") as f:
    json.dump(RESULTS, f, indent=2)

md = ["# Human Visual-Motor Model: Ball Catching from the Variable-k / Variable-κ Walls",
      "",
      f"Params: λ={LAM}, ε_floor={EPS_FLOOR}. Deterministic.",
      "Reproduce: `python3 formal/visual_catching_model.py`. Figure: `results/models/visual_catching_model.png`.",
      "",
      "## A. Participation (loop-stops wall): α_n = T_ball/τ_loop,n",
      "| level | τ_loop (ms) | anchor |",
      "|---|---|---|"]
for nm, tau, anc in zip(names, taus, anchors):
    md.append(f"| {nm} | {tau:.0f} | {anc} |")
md.append(f"| prefrontal (deliberative) | {TAU_PREFRONTAL:.0f} | willful re-planning |")
md += ["",
       "For a fast throw (~600 ms), all visual + parietal + motor levels still get ≥1 cycle"
       f" (α>1); only slow prefrontal deliberation (α={T_BALLS['fast (30 m/s)']/TAU_PREFRONTAL:.2f}<1) drops out."
       " => the binding constraint for catching is the QUALITY wall (κ), not the loop-stops wall,"
       " except at the very top of the hierarchy.",
       "",
       "## B. Quality wall of the fast within-throw loop (τ_fast=60 ms)",
       "| throw | α_fast | κ_crit | untrained κ=50 | trained κ=6 |",
       "|---|---|---|---|---|"]
for label, Tb in T_BALLS.items():
    kc = kappa_crit(Tb/TAU_FAST); q = RESULTS["quality_wall"][label]
    md.append(f"| {label} | {q['alpha_fast']:.2f} | {kc:.2f} | "
              f"{'CATCH' if q['untrained_catch'] else 'MISS'} | "
              f"{'CATCH' if q['trained_catch'] else 'MISS'} |")
md += ["",
       "An untrained fast loop **misses** even though it has plenty of cycles (α_fast≫1): its κ is over"
       " the wall. Training (cerebellar internal model + gain normalization) compresses κ below the wall"
       " and the **same hardware catches**. => hand-eye coordination, in this framing, is κ reduction,"
       " not more speed.",
       "",
       "## C. 'How long before a human could catch a ball?' — three timescales",
       f"1. **Execution (per throw)** = the flight time: ~0.6 s (fast) to 1.0 s (slow). A skilled catcher"
       "   catches within one flight; no extra time is needed once both walls are inside.",
       "2. **Skill acquisition (practice)**: the slow per-throw learning loop converges in"
       "   N=ln(ε_floor)/ln(ρ) throws:"]
for rho_slow in [0.7, 0.8, 0.9]:
    v = RESULTS["skill_acquisition"][str(rho_slow)]
    md.append(f"      - ρ={rho_slow}: **{v['N_throws']:.0f} throws** ≈ {v['practice_seconds']:.0f} s of active practice")
md += ["   For an adult with mature hardware, the *motor-skill* part is minutes to a few hours.",
       f"3. **Developmental maturation**: catching emerges when BOTH walls are crossed — hardware α"
       f"   is NOT the gate (α_fast≫1 at every age -- throws are slow relative to even an infant's loop);",
       f"   the gate is κ: the internal-model circuit that reduces effective κ matures over years, with a",
       f"   maturation floor you cannot practice under. Model crossover ≈ {catch_age:.1f} years, inside the",
       "   observed first-catches ~2-4 yr / reliable ~5-7 yr window (order-of-magnitude).",
       "",
       "## Falsifiable predictions",
       "1. A person/child who *cannot yet* catch should sit **right at the κ wall** — effective κ just above"
       "   κ_crit (internal model not yet formed). For ball catching α is almost never the gate (throws are slow),"
       "   so the binding constraint is κ, and it matures over years with a floor you cannot practice under.",
       "   Targeted intervention on the binding wall (more/varied practice to lower κ; or maturation to lower its"
       "   floor) should move them across.",
       "2. **Cerebellar damage** should raise effective κ (remove the internal-model κ-reducer) and turn"
       "   catches into misses *without* changing α — a clean dissociation of the two walls in one subject.",
       "3. **Speeding the ball** lowers α_fast and thus κ_crit, so there is a predicted maximum throw speed",
       "   beyond which even a trained controller misses (κ_eff > κ_crit(T_ball)). Measure it; it should",
       "   track 1/T_ball.",
       "",
       "## Honest scope",
       "- τ_loop values are established physiological ranges (central values used); they are the solid part.",
       "- κ values (50 untrained, 6 trained) are **order-of-magnitude assumptions** about the anisotropy of"
       "   the command→outcome intercept landscape, NOT measurements. Measurement method: drive the motor",
       "   system with structured commands, fit the local quadratic command→catch-error map, take the Hessian",
       "   eigenvalue ratio. That measurement — not this model — is what would make κ empirical.",
       "- The developmental crossover uses labeled myelination/experience assumptions; it reproduces the",
       "   observed window but is an illustration, not a precise age prediction.",
      ]
with open(_os.path.join(OUT_DIR, "visual_catching_results.md"), "w") as f:
    f.write("\n".join(md) + "\n")
print("wrote visual_catching_results.json and visual_catching_results.md")

# ---------------------------------------------------------------------------
n_pass = sum([check_prefrontal_drops, check_all_visual_participate,
              check_untrained_miss, check_trained_catch, check_alpha_never_binding,
              check_dev_window])
tot = 6
print(f"\nRESULT: {n_pass}/{tot} claims verified")
assert n_pass == tot, "some claims failed"
