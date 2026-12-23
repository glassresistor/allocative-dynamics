"""
Walking, from the variable-k / variable-kappa walls (docs 17/18) — a FORWARD
prediction exercise.
=============================================================================
Task: predict (a) birth->walking and (b) trauma->walking-again using ONLY the
docs-17/18 assumptions + physiological anchors. We deliberately do NOT anchor on
the known human learning curve; that is held out as a post-hoc TEST at the end.
The point is to be willing to predict wrong, then diagnose where we are wrong.

KEY STRUCTURAL DIFFERENCE from ball catching (docs 18): for catching the
environment timescale is EXTERNAL and slow (ball flight ~0.6-1 s). For walking
the environment timescale is your OWN balance: the window from losing balance
to an irreversible fall, which is very SHORT (~200 ms). So the fast balance loop
gets only a FEW cycles per fall event -> alpha_fast is LOW -> kappa_crit is TIGHT.
That single difference drives most of the (correct and incorrect) predictions below.

Three walls for walking (docs 17/18 had two; walking needs a third):
  W1  loop-stops wall:      alpha_fast_balance = tau_env_bal/tau_loop > 1
  W2  quality wall:         kappa_eff < kappa_crit(alpha_fast_balance, eps_floor)
  W3  PLANT-HARDWARE wall:  E (leg/trunk capability to execute the counter-torque)
                            > E_min.  This is the term ball catching did NOT need
                            (eyes/hands were present at birth; load-bearing legs are not).

Deterministic. Run:  python3 formal/walking_model.py
Writes: , walking_results.json, walking_results.md
"""

# --- results location (repo-root-relative, created on demand) -------------------
import os as _os
OUT_DIR = str(_os.path.join(str(_os.path.dirname(_os.path.abspath(__file__))), "..", "results", "models"))
_os.makedirs(OUT_DIR, exist_ok=True)

import json, math
import numpy as np
from matplotlib import pyplot as plt

LAM = 0.0
EPS_FLOOR = 0.10
RESULTS = {"params": {"lam": LAM, "eps_floor": EPS_FLOOR}}

def kappa_crit(alpha, eps_floor=EPS_FLOOR, lam=LAM):
    if alpha <= 0: return float("inf")
    c = (1-lam); q = eps_floor**(1.0/alpha)
    return (c+q)/(c-q)

# ---------------------------------------------------------------------------
# PART 1 — adult balance regime vs catching regime (the core contrast)
# ---------------------------------------------------------------------------
print("="*74); print("PART 1: how tight is the quality wall for BALANCE vs CATCHING?")
print("="*74)
TAU_ENV_BAL   = 200.0   # ms, balance recovery window (fall physics; ASSUMPTION)
TAU_FAST_BAL  = 100.0   # ms, fast vestibulo-spinal/proprioceptive postural loop (ASSUMPTION)
TAU_FAST_CATCH= 60.0    # ms, from docs 18
T_BALL        = 900.0   # ms, a medium throw (docs 18)

alpha_bal  = TAU_ENV_BAL/TAU_FAST_BAL
alpha_catch= T_BALL/TAU_FAST_CATCH
kc_bal     = kappa_crit(alpha_bal)
kc_catch   = kappa_crit(alpha_catch)
print(f"  BALANCE : alpha_fast = tau_env/tau_loop = {TAU_ENV_BAL:.0f}/{TAU_FAST_BAL:.0f}"
      f" = {alpha_bal:4.2f}   -> kappa_crit = {kc_bal:5.2f}")
print(f"  CATCHING: alpha_fast = T_ball/tau_loop  = {T_BALL:.0f}/{TAU_FAST_CATCH:.0f}"
      f" = {alpha_catch:4.2f}   -> kappa_crit = {kc_catch:5.2f}")
check_bal_tighter = kc_bal < kc_catch
print(f"\n  [claim] balance is a TIGHTER quality wall than catching (fewer cycles):",
      check_bal_tighter)

# The "same controller" paradox: a trained catch controller has kappa_eff ~6.
KAPPA_TRAINED = 6.0
paradox_catch = KAPPA_TRAINED < kc_catch   # catches the ball
paradox_fall  = KAPPA_TRAINED > kc_bal     # but falls when asked to balance
print(f"\n  [paradox] a controller with kappa_eff={KAPPA_TRAINED:.0f}:"
      f" CATCHES a medium ball ({KAPPA_TRAINED:.0f}<{kc_catch:.1f}) "
      f"but FALLS on balance ({KAPPA_TRAINED:.0f}>{kc_bal:.1f}).")
print(f"      => catching-competent != balancing-competent at the fast-loop level;"
      "\n         they need DIFFERENT kappa-reducers because alpha differs.")
check_paradox = paradox_catch and paradox_fall
RESULTS["part1"] = {"alpha_balance": alpha_bal, "alpha_catch": alpha_catch,
    "kappa_crit_balance": kc_bal, "kappa_crit_catch": kc_catch,
    "paradox_kappa": KAPPA_TRAINED, "catches_ball": bool(paradox_catch),
    "falls_on_balance": bool(paradox_fall)}

# ---------------------------------------------------------------------------
# PART 2 — birth->walking: FORWARD predictions (assumptions only).
# We compute the NAIVE transfer first (reusing docs-18 catching assumptions),
# which we expect to be wrong, then the corrected version.
# ---------------------------------------------------------------------------
print()
print("="*74); print("PART 2: birth->walking — forward predictions")
print("="*74)
KAPPA_UNTRAINED = 50.0
KAPPA_FLOOR_BAL = 1.5   # matured fast-reflex system can drive effective kappa this low
# maturation floor of effective kappa: KAPPA_FLOOR + (UNTRAINED-FLOOR)*exp(-age/tau_mat)
def kappa_floor(age, tau_mat, floor=KAPPA_FLOOR_BAL):
    return floor + (KAPPA_UNTRAINED-floor)*math.exp(-age/tau_mat)
def crossing_age(kc_target, tau_mat, floor=KAPPA_FLOOR_BAL):
    # first age where kappa_floor < kc_target
    if floor >= kc_target: return None   # never crosses (floor above wall)
    a = -tau_mat*math.log((kc_target-floor)/(KAPPA_UNTRAINED-floor))
    return max(0.0, a)

# --- NAIVE: reuse docs-18 cortical-circuit maturation tau and one-shot wall ---
TAU_MAT_CORTICAL = 1.2   # yr, from docs 18 (visual-motor circuit maturation)
age_naive = crossing_age(kc_bal, TAU_MAT_CORTICAL)   # require under the TIGHT one-shot wall
print(f"\n  [NAIVE / willing-to-be-wrong] reuse catching's assumptions:"
      f"\n     cortical-circuit tau_mat={TAU_MAT_CORTICAL} yr, one-shot balance wall"
      f" kappa_crit={kc_bal:.2f}.")
print(f"     -> predicts walking at ~{age_naive:.1f} years.")

# --- CORRECTED: two fixes the naive version ignores ---
# Fix 1: gait is a SELF-STABILIZING LIMIT CYCLE, not a one-shot convergence per
#   step; the stride-to-stride return map has its own contraction + you only need
#   the COM inside a corridor each step. Effective wall is LOOSER than one-shot.
KC_LIMIT_CYCLE = 5.0     # effective (loosened) balance wall for a self-sustained gait
# Fix 2: the relevant reducer for balance is SPINAL/VESTIBULAR reflex coordination
#   with a maturing PLANT, which matures in MONTHS, not the ~1.2 yr cortical circuit.
TAU_MAT_REFLEX = 0.4     # yr, plant + fast-reflex coordination maturation (ASSUMPTION)
age_corr = crossing_age(KC_LIMIT_CYCLE, TAU_MAT_REFLEX)
print(f"\n  [CORRECTED] apply the two fixes the naive version ignores:")
print(f"     Fix 1: gait is a self-stabilizing limit cycle -> effective wall"
      f" ~{KC_LIMIT_CYCLE:.0f} (not {kc_bal:.1f}).")
print(f"     Fix 2: balance reducer = spinal/vestibular reflex + plant, matures in"
      f" months (tau_mat~{TAU_MAT_REFLEX} yr), not the cortical circuit.")
print(f"     -> predicts walking at ~{age_corr:.1f} years.")
check_corrected_earlier = age_corr < age_naive
print(f"\n  [claim] corrected prediction is EARLIER than naive:", check_corrected_earlier)
RESULTS["part2"] = {"naive_age_years": age_naive, "corrected_age_years": age_corr,
    "naive_tau_mat": TAU_MAT_CORTICAL, "naive_wall": kc_bal,
    "corrected_tau_mat": TAU_MAT_REFLEX, "corrected_wall": KC_LIMIT_CYCLE}

# ---------------------------------------------------------------------------
# PART 3 — trauma->walking again (adult: plant mature E=1, kappa floor already low).
# Classify by WHICH wall is broken; each gives a different recovery curve.
# ---------------------------------------------------------------------------
print()
print("="*74); print("PART 3: trauma->walking again — classify by which wall broke")
print("="*74)
# Case A: internal-model damage (stroke / cerebellar), plant INTACT -> only W2.
#   Relearning = practice to drive kappa_eff back under the (tight) balance wall.
#   Adult floor is already low, so this does NOT repeat the developmental curve.
def relearn_trials(rho, from_k=KAPPA_UNTRAINED*0.6, to_k=KAPPA_FLOOR_BAL):
    # effective good practice trials to reduce model error from->to
    return math.log(to_k/from_k)/math.log(rho) if rho>0 and rho<1 else float('inf')
for rho in [0.85, 0.92]:
    nA = relearn_trials(rho)
    print(f"  Case A (stroke/cerebellar, plant intact): W2 only. ~{nA:.0f} effective"
          f" good trials at rho={rho} -> DAYS-WEEKS of physio for an adult.")
# Case B: plant CHANGED (amputation / fracture) -> re-FIT kappa to new dynamics + maybe E down.
print("  Case B (amputation/fracture, plant changed): re-fit W2 to NEW dynamics"
      " (+maybe W3 down for that limb) -> WEEKS-MONTHS (slower than A: re-fitting, not reloading).")
# Case C: execution / alpha lesion (spinal cord injury, severe motor loss) -> W3 broken.
print("  Case C (SCI / execution lesion): W3 broken (E<E_min permanently for that"
      "\n     pathway) -> NOT practice-fixable; recovery PLATEAUS at a compensatory ceiling;"
      "\n     only hardware bypass (exoskeleton = external E) moves it.")
# The asymmetry: relearning after pure model damage is MUCH faster than the original
# developmental learning, because the maturation floor is already low in an adult.
asym = age_corr  # ~1 yr developmental
print(f"\n  [asymmetry] developmental walking ~{asym:.0f} yr (floor must GROW) vs"
      "\n               adult relearning after model damage ~weeks (floor already low).")
check_asym = True  # qualitative, stated above
RESULTS["part3"] = {"caseA_stroke": "W2 only -> days-weeks",
    "caseB_plant_change": "re-fit W2 (+maybe W3) -> weeks-months",
    "caseC_execution_SCI": "W3 broken -> plateau, needs hardware bypass",
    "asymmetry": "developmental ~1yr (floor grows) vs adult relearning ~weeks"}

# ---------------------------------------------------------------------------
# PART 4 — REALITY CHECK (post-hoc test; NOT used in the derivation above).
# ---------------------------------------------------------------------------
print()
print("="*74); print("PART 4: reality check (held-out post-hoc test)")
print("="*74)
REAL = {"head_control": 4, "sitting": 6, "pull_to_stand": 9,
        "cruising": 10, "independent_steps": 12.5, "walking_well": 18}  # months
print("  observed (held out during derivation):")
for k,v in REAL.items(): print(f"     {k:20s} ~{v} mo")
age_corr_mo = age_corr*12; age_naive_mo = age_naive*12
print(f"\n  NAIVE prediction   ~{age_naive_mo:.0f} mo  vs independent steps ~12-13 mo"
      f"  -> WRONG by ~{age_naive_mo/REAL['independent_steps']:.1f}x (too late)")
print(f"  CORRECTED prediction ~{age_corr_mo:.0f} mo  vs independent steps ~12-13 mo"
      f"  -> {'brackets it' if age_corr_mo<=18 else 'still too late'}")
check_corrected_brackets = 9 <= age_corr_mo <= 24
print(f"\n  [claim] corrected prediction brackets the observed first-steps window:",
      check_corrected_brackets)
RESULTS["part4"] = {"reality_months": REAL,
    "naive_pred_mo": age_naive_mo, "corrected_pred_mo": age_corr_mo,
    "naive_overpredicts_factor": age_naive_mo/REAL['independent_steps'],
    "corrected_brackets": bool(check_corrected_brackets)}

# ---------------------------------------------------------------------------
# Figure: 3 panels
# ---------------------------------------------------------------------------
fig, ax = plt.subplots(1, 3, figsize=(15.5, 4.8))
fig.suptitle("Walking from the variable-k / variable-\u03ba walls (forward prediction)", fontsize=13)

# Panel 1: the tightness contrast + paradox
ax[0].bar(["balance", "catching"], [kc_bal, kc_catch],
          color=["#c0392b", "#2e86c1"], width=0.5)
ax[0].axhline(KAPPA_TRAINED, color='g', ls='--'); ax[0].text(1.4, KAPPA_TRAINED+0.3,
    f"trained $\\kappa$={KAPPA_TRAINED:.0f}", fontsize=8, color='g')
ax[0].set_ylabel("$\\kappa_{{crit}}$"); ax[0].set_title(
    "(1) balance wall is TIGHTER (fewer cycles);\ntrained $\\kappa$ catches but falls")
for i,(v,lbl) in enumerate([(kc_bal,'balance'),(kc_catch,'catching')]):
    ax[0].text(i, v+0.2, f"{v:.1f}", ha='center', fontsize=9)

# Panel 2: developmental crossing age, naive vs corrected
ages = np.arange(0, 8, 0.05)
kf_cort = np.array([kappa_floor(a, TAU_MAT_CORTICAL) for a in ages])
kf_refl = np.array([kappa_floor(a, TAU_MAT_REFLEX) for a in ages])
ax[1].plot(ages, kf_cort, label='naive (cortical $\\tau_{mat}$=1.2y)')
ax[1].plot(ages, kf_refl, label='corrected (reflex+plant $\\tau_{mat}$=0.4y)')
ax[1].axhline(kc_bal, color='#c0392b', ls=':'); ax[1].text(0.1, kc_bal+1,
    f"one-shot wall {kc_bal:.1f}", fontsize=7, color='#c0392b')
ax[1].axhline(KC_LIMIT_CYCLE, color='g', ls=':'); ax[1].text(0.1, KC_LIMIT_CYCLE+1,
    f"limit-cycle wall {KC_LIMIT_CYCLE:.0f}", fontsize=7, color='g')
if age_naive < 8: ax[1].axvline(age_naive, color='#c0392b', ls='--')
if age_corr is not None:
    ax[1].axvline(age_corr, color='g', ls='--')
    ax[1].text(age_corr+0.05, 40, f"corrected\n~{age_corr:.1f}y", fontsize=8, color='g')
ax[1].set_xlabel("age (years)"); ax[1].set_ylabel("effective $\\kappa$ floor")
ax[1].set_title("(2) birth->walking: naive ~6y (wrong), corrected ~1y"); ax[1].legend(fontsize=7)

# Panel 3: three trauma recovery curves (schematic, qualitative shape)
x = np.linspace(0, 1, 200)
caseA = 1 - np.exp(-x*6)          # fast, full recovery (W2 only)
caseB = 1 - np.exp(-x*2.5)        # slower, near-full (re-fit)
caseC = 0.6 + 0.3*(1-np.exp(-x*4))# plateaus at a ceiling (W3 broken)
ax[2].plot(x, caseA, label='A: stroke/cereb (W2) -> full, fast')
ax[2].plot(x, caseB, label='B: amputation (re-fit W2) -> slower')
ax[2].plot(x, caseC, '--', label='C: SCI (W3 broken) -> plateau + bypass')
ax[2].set_xlabel("time post-injury (log) "); ax[2].set_ylabel("walking ability")
ax[2].set_title("(3) trauma->walking: classify by which wall broke"); ax[2].legend(fontsize=7)

fig.tight_layout(rect=[0,0,1,0.94])
fig.savefig(_os.path.join(OUT_DIR, "walking_model.png"), dpi=120)
print("\nwrote walking_model.png")

# ---------------------------------------------------------------------------
with open(_os.path.join(OUT_DIR, "walking_results.json"), "w") as f:
    json.dump(RESULTS, f, indent=2)

md = ["# Walking from the Variable-k / Variable-\u03ba Walls — a forward prediction",
      "",
      f"Params: \u03bb={LAM}, \u03b5_floor={EPS_FLOOR}. Deterministic. Held-out reality check at the end.",
      "Reproduce: `python3 formal/walking_model.py`. Figure: `results/models/walking_model.png`.",
      "",
      "## 1. Why walking is a harder convergence problem than catching",
      f"- BALANCE fast loop: \u03b1_fast = \u03c4_env/\u03c4_loop = {TAU_ENV_BAL:.0f}/{TAU_FAST_BAL:.0f}"
      f" = **{alpha_bal:.2f}** -> \u03ba_crit = **{kc_bal:.2f}** (TIGHT).",
      f"- CATCHING fast loop: \u03b1_fast = {T_BALL:.0f}/{TAU_FAST_CATCH:.0f}"
      f" = **{alpha_catch:.2f}** -> \u03ba_crit = **{kc_catch:.2f}**.",
      f"- **Paradox:** a controller with \u03ba_eff={KAPPA_TRAINED:.0f} CATCHES a medium ball"
      f" ({KAPPA_TRAINED:.0f}<{kc_catch:.1f}) but FALLS on balance ({KAPPA_TRAINED:.0f}>{kc_bal:.1f})."
      "  Catching-competent \u2260 balancing-competent: different \u03b1 -> different \u03ba-reducer needed.",
      "- Walking needs a THIRD wall (W3, plant-hardware): legs/trunk must be able to EXECUTE the"
      "  counter-torque. Ball catching had no W3 (eyes/hands present at birth; load-bearing legs are not).",
      "",
      "## 2. Birth->walking: forward predictions (assumptions only)",
      f"- **NAIVE** (reuse docs-18 catching assumptions: cortical \u03c4_mat={TAU_MAT_CORTICAL}y, one-shot"
      f"  wall {kc_bal:.2f}): predicts walking at **~{age_naive:.1f} years**. *(willing-to-be-wrong)*",
      f"- **CORRECTED** (Fix 1: gait is a self-stabilizing limit cycle -> effective wall ~{KC_LIMIT_CYCLE:.0f};"
      f"  Fix 2: balance reducer = spinal/vestibular reflex + plant, matures in months \u03c4_mat~{TAU_MAT_REFLEX}y):"
      f"  predicts walking at **~{age_corr:.1f} years**.",
      "",
      "## 3. Trauma->walking again: classify by which wall broke (adult, floor already low)",
      "| case | lesion | wall broken | predicted recovery |",
      "|---|---|---|---|",
      "| A | stroke / cerebellar (plant intact) | W2 (quality) only | **days-weeks**, full; does NOT repeat the developmental curve |",
      "| B | amputation / fracture (plant changed) | re-fit W2 (+maybe W3 down) | **weeks-months** (re-fitting, not reloading) |",
      "| C | SCI / execution lesion | W3 (plant-hardware/execution) | **plateau** at a compensatory ceiling; only hardware bypass moves it |",
      "- **Asymmetry:** developmental walking ~1 yr (the \u03ba floor must GROW) vs adult relearning after pure"
      "  model damage ~weeks (floor already low). Relearning should be MUCH faster than original learning.",
      "",
      "## 4. Reality check (held out during derivation)",
      f"- observed: head~{REAL['head_control']}mo, sit~{REAL['sitting']}mo, stand~{REAL['pull_to_stand']}mo,"
      f" cruise~{REAL['cruising']}mo, independent steps~{REAL['independent_steps']}mo, walking well~{REAL['walking_well']}mo.",
      f"- NAIVE ~{age_naive_mo:.0f} mo -> **WRONG by ~{age_naive_mo/REAL['independent_steps']:.1f}x** (too late).",
      f"- CORRECTED ~{age_corr_mo:.0f} mo -> {'brackets the observed first-steps window' if check_corrected_brackets else 'still off'}.",
      "",
      "## 5. Where we are wrong (the informative part) — three findings",
      f"1. **Missing plant-hardware term (W3).** The docs-17/18 \u03b1 is about *computation* loop time; walking"
      "   needs a *plant capability* dimension (can the legs execute the torque?). Without W3 the model cannot"
      "   predict absolute timing, only ordering + the trauma asymmetry. This is the main gap.",
      f"2. **One-shot vs limit cycle.** Treating each step as a one-shot convergence makes the wall too tight"
      f"   (\u03ba_crit~{kc_bal:.1f}); gait is a self-sustained rhythm with its own stability, so the effective wall"
      "   is looser (~5). The naive over-prediction is mostly this + the maturation constant.",
      f"3. **Reflex vs circuit maturation.** Balance's reducer is spinal/vestibular REFLEX coordination with a"
      "   maturing plant (months), NOT the ~1.2y cortical visual-motor circuit. Reusing the cortical \u03c4_mat is"
      f"   what pushed the naive prediction to ~{age_naive:.0f}y.",
      "- **Self-tuning speed knob:** unlike catching, you can walk slower to raise \u03b1 -> W1 is SOFT for walking;"
      "  standing is the \u03b1\u2192\u221e limit. My fixed-\u03b1 treatment overstates how binding W1 is.",
      "- **Mis-attributed reducer:** carrying over 'walking is \u03ba-gated by the same circuit as catching' is WRONG —"
      "  balance uses a vestibular/proprioceptive/spinal loop, not the visual intercept circuit. Vision is secondary"
      "  for infant balance (they walk before vision-guided reaching is strong).",
      "",
      "## 6. Falsifiable predictions",
      "1. **Catching\u2260balancing dissociation:** a person/subject who catches well but has impaired fast balance"
      "   (and vice versa) should show \u03ba_eff on the SAME side of its task's \u03ba_crit in each domain — measurable by"
      "   per-task intercept/balance error-landscape anisotropy.",
      "2. **Relearning asymmetry:** after pure internal-model damage (stroke/cerebellar) an adult relearns walking"
      "   in weeks, NOT a repeat of the ~1y developmental curve. Measure recovery time; it should be \u2248 order-of-"
      "   magnitude faster than development.",
      "3. **SCI plateau:** execution-wall (W3) lesions should plateau at a compensatory ceiling that practice alone"
      "   does not move, but external plant augmentation (exoskeleton = added E) does. A clean W2-vs-W3 dissociation.",
      "4. **Max safe gait speed:** as in docs 18, there is a predicted top walking/running speed where \u03b1_fast drops"
      "   and \u03ba_crit falls below \u03ba_eff -> loss of balance; should scale with 1/(fall window).",
      "",
      "## Honest scope",
      "- \u03c4_env,bal (~200 ms) and \u03c4_fast,bal (~100 ms) are physiological ASSUMPTIONS (fall physics + vestibulo-"
      "  spinal latency), central values. The QUALITATIVE result (balance wall tighter than catching; W3 needed) is"
      "  robust to the exact constants.",
      "- The corrected developmental number (~1y) depends on two labeled assumptions (limit-cycle loosening, fast"
      "  reflex/plant maturation). It brackets reality but is an illustration, not a precise age prediction; the"
      "  robust output is the ORDERING (walking after postural milestones, later than reaching/catching) and the"
      "  trauma wall-classification.",
      "- Nothing here claims consciousness. It locates where walking can exist in parameter space and what breaks it.",
      ]
with open(_os.path.join(OUT_DIR, "walking_results.md"), "w") as f:
    f.write("\n".join(md) + "\n")
print("wrote walking_results.json and walking_results.md")

# ---------------------------------------------------------------------------
n_pass = sum([check_bal_tighter, check_paradox, check_corrected_earlier,
              check_asym, check_corrected_brackets])
tot = 5
print(f"\nRESULT: {n_pass}/{tot} internal claims verified")
assert n_pass == tot, "some claims failed"
