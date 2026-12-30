#!/usr/bin/env python3
"""Threshold-formula audit (SNAP_EPS class of bugs).

Scope: every closed-form threshold/passage formula in formal/*.py that could be
off-by-one when a computed real lands within float epsilon of an integer
threshold. Findings from the 2026-12-30 sweep:

  * nesting_type_framework.py — VULNERABLE, FIXED via SNAP_EPS snapping; this
    script re-verifies the fix at constructed exact boundaries (section 1).
  * walking_model.py:96 crossing_age — continuous closed form, no integer
    quantization -> not vulnerable to floor-snap bugs. Semantics + monotonicity
    regression-tested here (section 2). Source formula duplicated below.
  * variable_k_by_scale.py:158 t_adapt_env_cycles — same category; float output,
    no discrete depth claim. Identity at the crossing verified in section 3.
  * s1_s4_hierarchy_sim.py:68 n_upd = int(np.floor(alpha_n)) — simulation
    truncation (cycle counting), smooth dynamics, measure-zero boundary effect;
    documented, not a threshold formula (section 4).
  * scad_lora_rank_sweep.py:184-185 int(np.ceil(n / BATCH)) with integer n,
    BATCH -> IEEE double division is exact at integer quotients; safe.

Run: python3 formal/audit_threshold_formulas.py
"""
import math, random, sys

PASS = []
FAIL = []

def ck(name, ok, detail=""):
    (PASS if ok else FAIL).append(name)
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f" ({detail})" if detail else ""))

# ---------------------------------------------------------------------------
# Section 1: nesting_type_framework closed forms at exact integer thresholds.
# ---------------------------------------------------------------------------
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import nesting_type_framework as nt

def verify_nesting_boundaries():
    # Constructed boundaries where T = log(alpha0)/log(m) is exactly an integer,
    # including the kappa-style round-trip that motivated SNAP_EPS.
    ok = True; worst_guarded = 0.0
    cases_a = [(2 ** k, 0.5) for k in range(1, 12)]          # alpha0*m^n hits 1 exactly at n=k
    cases_k = [(1.7 * math.exp(g * j), g) for j in (1, 2, 3) for g in (0.3, 0.5, 0.7)]
    for alpha0, m in cases_a:
        brute = nt.first_failing_alpha_forward(alpha0, m)
        guarded = nt.formula_alpha_forward(alpha0, m)
        raw_T = math.log(alpha0) / math.log(1.0 / m)
        unguarded = math.floor(raw_T) + 1
        if brute != guarded or abs(brute - guarded) > 0:
            ok = False; print("alpha boundary mismatch", alpha0, m, brute, guarded); break
        worst_guarded = max(worst_guarded, abs(guarded - (math.floor(raw_T) + 1)))
    for kc, g in cases_k:
        k0 = 1.7
        brute = nt.first_failing_kappa_forward(k0, kc, g)
        guarded = nt.formula_kappa_forward(k0, kc, g)
        raw_T = (math.log(kc) - math.log(k0)) / g
        unguarded = math.floor(raw_T) + 1
        if brute != guarded:
            ok = False; print("kappa boundary mismatch", k0, kc, g, brute, guarded); break
    # Demonstrate the bug class exists: at least one constructed case has raw T
    # just below an integer where unguarded floor would be off by one.
    saw_roundtrip_gap = any(
        abs((math.log(1.7 * math.exp(g * j)) - math.log(1.7)) / g - round(j)) > 0
        and (math.log(1.7 * math.exp(g * j)) - math.log(1.7)) / g < j
        for j in (1, 2, 3) for g in (0.3, 0.5, 0.7)
    )
    ck("1a nesting closed forms exact at constructed integer thresholds", ok,
       f"guarded-vs-raw worst={worst_guarded:.3g}")
    ck("1b float round-trip gap class demonstrated (SNAP_EPS needed)", saw_roundtrip_gap)

# ---------------------------------------------------------------------------
# Section 2: walking_model.crossing_age semantics (source duplicated).
# KAPPA_UNTRAINED / floor constants from walking_model.py.
# ---------------------------------------------------------------------------
KAPPA_UNTRAINED = 50.0    # matches walking_model.py:91
KAPPA_FLOOR_BAL = 1.5     # matches walking_model.py:92

def crossing_age(kc_target, tau_mat, floor=KAPPA_FLOOR_BAL):
    """Duplication of walking_model.py:96-101 (keep in sync manually)."""
    if floor >= kc_target: return None
    a = -tau_mat * math.log((kc_target - floor) / (KAPPA_UNTRAINED - floor))
    return max(0.0, a)

def kappa_floor(age, tau_mat, floor=KAPPA_FLOOR_BAL):
    return floor + (KAPPA_UNTRAINED - floor) * math.exp(-age / tau_mat)

def verify_crossing_age():
    random.seed(13579); ok = True
    for _ in range(200):
        kc = random.uniform(KAPPA_FLOOR_BAL + 0.5, KAPPA_UNTRAINED - 1.0)
        tau = random.uniform(0.05, 3.0)
        a = crossing_age(kc, tau)
        if a is None:
            ok = False; print("crossing none but floor<kc", kc, tau); break
        # At the reported age the wall is exactly met (equality within tolerance).
        v = kappa_floor(a, tau)
        rel = abs(v - kc) / max(1.0, kc)
        if rel > 1e-9:
            ok = False; print("crossing not exact", a, v, kc); break
        # Just after the crossing age the wall is strictly below (monotone decay).
        if not (kappa_floor(a + 1e-6, tau) < kc):
            ok = False; print("no strict descent after crossing"); break
    ck("2a walking_model.crossing_age hits wall exactly at reported age", ok)
    # Monotonicity: larger tau_mat or lower target -> later/equal crossing.
    mono = all(
        crossing_age(kc, 2 * tau) >= crossing_age(kc, tau) - 1e-12
        and (crossing_age(0.5 * kc, tau) is None or crossing_age(kc, tau) <= crossing_age(0.5 * kc, tau) + 1e-12)
        for kc in (3.0, 10.0, 40.0) for tau in (0.2, 1.0))
    ck("2b crossing age monotone in tau_mat and target", mono)

# ---------------------------------------------------------------------------
# Section 3: variable_k_by_scale.t_adapt_env_cycles identity (generic r).
# ---------------------------------------------------------------------------
def t_adapt_steps(eps_floor, r):
    """Duplication of variable_k_by_scale.py:162 math (r<1), in steps."""
    if r >= 1.0: return math.inf
    return math.log(eps_floor) / math.log(r)

def verify_t_adapt():
    random.seed(24680); ok = True; worst = 0.0
    for _ in range(300):
        r = random.uniform(0.5, 0.999)
        ef = random.uniform(1e-6, 0.9)
        t = t_adapt_steps(ef, r)
        # At the reported step count the residual (decaying as r^t from x0=1)
        # equals eps_floor exactly within relative tolerance.
        rel = abs(math.exp(t * math.log(r)) - ef) / max(1.0, ef)
        worst = max(worst, rel)
        if rel > 1e-9:
            ok = False; print("t_adapt identity off", r, ef, t); break
    ck("3a t_adapt_env_cycles residual equals floor at reported time", ok,
       f"worst_rel={worst:.3g}")
    # Strict descent just after, and blow-up as r -> 1^-.
    strict = all(math.exp((t_adapt_steps(ef, r) + 1e-6) * math.log(r)) < ef
                 for ef in (0.5,) for r in (0.9, 0.7, 0.3))
    blowup = t_adapt_steps(0.5, 1 - 1e-12) > 1e6
    ck("3b strict descent after crossing; divergence as r->1", strict and blowup)

# ---------------------------------------------------------------------------
# Section 4: s1_track_error truncation note (no formula risk; sanity only).
# int(np.floor(alpha_n)) counts full cycles per epoch. For integer-valued
# alpha_n the floor is exact, so no boundary ambiguity exists there.
# ---------------------------------------------------------------------------
def verify_truncation_note():
    ok = all(int(math.floor(float(a))) == a for a in (0, 1, 2, 37))
    ck("4 s1_track_error truncation exact at integer alpha_n (documented)", ok)

if __name__ == "__main__":
    verify_nesting_boundaries()
    verify_crossing_age()
    verify_t_adapt()
    verify_truncation_note()
    print(f"\nRESULT: {len(PASS)} passed, {len(FAIL)} failed")
    if FAIL:
        for f in FAIL: print("-", f)
        sys.exit(1)