#!/usr/bin/env python3
"""Exploratory nesting/type framework for SCAD.

Checks the integer-level timescale algebra, first-passage wall depths,
and a finite-range organism-type classifier that works above and below cell level 0.
Run: python3 formal/nesting_type_framework.py
"""
import math, random, sys

PASS = []
FAIL = []

def ck(name, ok, detail=""):
    (PASS if ok else FAIL).append(name)
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f" ({detail})" if detail else ""))

# A. Uniform mismatch alpha formula including negative integer levels.
def verify_alpha_formula():
    random.seed(12345)
    ok = True; worst = 0.0
    for _ in range(200):
        alpha0 = random.uniform(1.05, 20.0)
        m = random.choice([random.uniform(0.6, 0.98), random.uniform(1.02, 2.0)])
        tau0 = random.uniform(1e-4, 1.0); env0 = alpha0 * tau0
        r = random.uniform(0.5, 3.0); s = r * m
        for n in range(-20, 40):
            expected = alpha0 * (m ** n)
            got = (env0 * (s ** n)) / (tau0 * (r ** n))
            rel = abs(got - expected) / max(1.0, abs(expected))
            worst = max(worst, rel)
            if rel > 1e-9:
                ok = False; break
    ck("A uniform mismatch alpha formula incl negative levels", ok, f"worst_rel={worst:.3g}")

# B. Critical depth for constant m < 1 (forward).
def first_failing_alpha_forward(alpha0, m, maxn=1000):
    for n in range(0, maxn + 1):
        if alpha0 * (m ** n) < 1.0:
            return n
    return None

# Numerical note: floor(T)+1 is only safe when T is not within EPS of an integer,
# because log/exp round-trips can place exact-integer thresholds just below (e.g.
# log(k0*exp(2)) - log(k0) == 1.9999999999999998). SNAP_EPS guards that case;
# for continuous random parameters the snap is a measure-zero no-op.
SNAP_EPS = 1e-9

def _snap(T):
    r = round(T)
    return float(r) if abs(T - r) <= SNAP_EPS else T

def formula_alpha_forward(alpha0, m):
    T = math.log(alpha0) / math.log(1.0 / m)
    return math.floor(_snap(T)) + 1

def verify_alpha_critical():
    random.seed(54321); ok = True; tested = 0
    for _ in range(150):
        alpha0 = random.uniform(1.05, 20.0)
        m = random.uniform(0.6, 0.98)
        brute = first_failing_alpha_forward(alpha0, m)
        formula = formula_alpha_forward(alpha0, m); tested += 1
        if brute is None or brute != formula:
            ok = False; print("alpha mismatch", alpha0, m, brute, formula); break
    ck("B critical depth for constant m<1 (forward)", ok, f"tested={tested}")

# C. Quality-wall depth for exponential kappa growth (forward).
def first_failing_kappa_forward(kappa0, kappacrit, gamma, maxn=1000):
    if not (kappa0 > 0 and kappacrit > kappa0 and gamma > 0): return None
    for n in range(0, maxn + 1):
        if kappa0 * math.exp(gamma * n) > kappacrit: return n
    return None

def formula_kappa_forward(kappa0, kappacrit, gamma):
    T = (math.log(kappacrit) - math.log(kappa0)) / gamma
    return math.floor(_snap(T)) + 1

def verify_kappa_critical():
    random.seed(98765); ok = True; tested = 0
    for _ in range(150):
        kappa0 = random.uniform(1.0, 3.0)
        kappacrit = kappa0 * random.uniform(1.1, 30.0)
        gamma = random.uniform(0.05, 0.5)
        brute = first_failing_kappa_forward(kappa0, kappacrit, gamma)
        formula = formula_kappa_forward(kappa0, kappacrit, gamma); tested += 1
        if brute is None or brute != formula:
            ok = False; print("kappa mismatch", kappa0, kappacrit, gamma, brute, formula); break
    ck("C quality-wall depth for exponential kappa growth (forward)", ok, f"tested={tested}")

# D. Finite-range classification above and below cell level 0.
def first_failing_alpha_any(alpha0, m, nmin=-80, nmax=120):
    fails = [n for n in range(nmin, nmax + 1) if alpha0 * (m ** n) < 1.0]
    return None if not fails else min(fails, key=lambda n: (abs(n), n))

def first_failing_kappa_any(kappa0, kappacrit, gamma, nmin=-80, nmax=120):
    fails = [n for n in range(nmin, nmax + 1) if kappa0 * math.exp(gamma * n) > kappacrit]
    return None if not fails else min(fails, key=lambda n: (abs(n), n))

def classify(alpha0, m, kappa0, kappacrit, gamma, nmin=-80, nmax=120):
    na = first_failing_alpha_any(alpha0, m, nmin, nmax)
    nk = first_failing_kappa_any(kappa0, kappacrit, gamma, nmin, nmax)
    if na is None and nk is None: return ("robust-invariant", None, None)
    if na is not None and (nk is None or abs(na) < abs(nk)):
        return ("timescale-limited", na, nk)
    return ("conditioning-limited", na, nk)

def verify_classification():
    cases = [
        ((5.0, 1.0, 2.0, 4.42, 0.0), "robust-invariant"),
        ((5.0, 0.9, 2.0, 4.42, 0.0), "timescale-limited"),
        ((5.0, 1.0, 2.0, 4.42, 0.3), "conditioning-limited"),
        ((5.0, 2.0, 2.0, 4.42, 0.0), "timescale-limited"),
        ((5.0, 1.0, 2.0, 4.42, -0.3), "conditioning-limited"),
    ]
    ok = True
    for params, expected in cases:
        t = classify(*params)
        if t[0] != expected:
            ok = False; print("classification mismatch", params, t, expected); break
    ck("D finite-range nesting type classification incl below cell", ok)

# E. Consistency of classifier with brute-force definitions.
def verify_classification_consistency():
    random.seed(314159); ok = True
    for _ in range(60):
        alpha0 = random.uniform(0.5, 20.0)
        m = random.choice([random.uniform(0.6, 0.9), random.uniform(1.1, 2.0)])
        kappa0 = random.uniform(1.0, 4.0)
        kappacrit = kappa0 * random.uniform(1.05, 30.0)
        gamma = random.choice([random.uniform(-0.4, -0.05), random.uniform(0.05, 0.4)])
        t = classify(alpha0, m, kappa0, kappacrit, gamma)
        na, nk = t[1], t[2]
        afail = na is not None and alpha0 * (m ** na) < 1.0
        kfail = nk is not None and kappa0 * math.exp(gamma * nk) > kappacrit
        if t[0] == "robust-invariant":
            bad = afail or kfail
        elif t[0] == "timescale-limited":
            bad = (not afail) or (nk is not None and abs(na) >= abs(nk))
        else:
            bad = (not kfail) or (na is not None and abs(na) < abs(nk))
        if bad:
            ok = False; print("inconsistent classification", t, params); break
    ck("E classifier consistency on random nesting parameters", ok)

# F. Variable per-edge mismatch product and additive log drift (forward nesting).
def verify_variable_ratio_sequence():
    random.seed(20261230); ok = True; worst_rel = 0.0; worst_log = 0.0
    for _ in range(150):
        n = random.randint(1, 8)
        alpha0 = random.uniform(1.05, 20.0)
        tau0 = random.uniform(1e-4, 1.0); env0 = alpha0 * tau0
        rs = [random.uniform(0.7, 1.4) for _ in range(n)]
        ss = [random.uniform(0.7, 1.4) for _ in range(n)]
        m = [ss[i] / rs[i] for i in range(n)]
        tau_k = tau0; env_k = env0; logsum = 0.0
        for k in range(n + 1):
            if k > 0:
                tau_k *= rs[k - 1]; env_k *= ss[k - 1]
            alpha_k = env_k / tau_k
            expected = alpha0 * math.prod(m[:k])
            rel = abs(alpha_k - expected) / max(1.0, abs(expected))
            worst_rel = max(worst_rel, rel)
            if k > 0:
                logsum += math.log(m[k - 1])
            dlog = abs(math.log(alpha_k / alpha0) - logsum)
            worst_log = max(worst_log, dlog)
            if rel > 1e-9 or (k > 0 and dlog > 1e-8):
                ok = False; break
    ck("F variable per-edge mismatch product + additive log drift", ok,
       f"worst_rel={worst_rel:.3g}, worst_log={worst_log:.3g}")

# G. Backward (downward, n<0) first-failing levels with closed forms.
# For alpha_n = alpha0*m^n with m>1 and alpha0>1: failure needs d>T=log(alpha0)/log(m),
# so the closest failing level below cell 0 is -(floor(T)+1).
# For kappa_n = kappa0*exp(gamma*n) with gamma<0, kappa0<kappacrit:
# same rule with T=(log(kappacrit)-log(kappa0))/|gamma|.
def first_failing_alpha_backward(alpha0, m, maxdepth=500):
    for d in range(1, maxdepth + 1):
        if alpha0 * (m ** (-d)) < 1.0:
            return -d
    return None

def formula_alpha_backward(alpha0, m):
    T = math.log(alpha0) / math.log(m)
    return -(math.floor(_snap(T)) + 1)

def first_failing_kappa_backward(kappa0, kappacrit, gamma, maxdepth=500):
    for d in range(1, maxdepth + 1):
        if kappa0 * math.exp(gamma * (-d)) > kappacrit:
            return -d
    return None

def formula_kappa_backward(kappa0, kappacrit, gamma):
    T = (math.log(kappacrit) - math.log(kappa0)) / abs(gamma)
    return -(math.floor(_snap(T)) + 1)

def verify_backward_critical():
    random.seed(271828); ok_a = True; ok_k = True
    for _ in range(150):
        alpha0 = random.uniform(1.2, 30.0); m = random.uniform(1.05, 4.0)
        brute = first_failing_alpha_backward(alpha0, m)
        formula = formula_alpha_backward(alpha0, m)
        if brute is None or brute != formula:
            ok_a = False; print("alpha backward mismatch", alpha0, m, brute, formula); break
    for _ in range(150):
        kappa0 = random.uniform(1.0, 3.0)
        kappacrit = kappa0 * random.uniform(1.1, 40.0)
        gamma = -random.uniform(0.05, 0.6)
        brute = first_failing_kappa_backward(kappa0, kappacrit, gamma)
        formula = formula_kappa_backward(kappa0, kappacrit, gamma)
        if brute is None or brute != formula:
            ok_k = False; print("kappa backward mismatch", kappa0, kappacrit, gamma, brute, formula); break
    ck("G1 backward alpha depth closed form (m>1)", ok_a)
    ck("G2 backward kappa depth closed form (gamma<0)", ok_k)

# H. Strict-threshold boundary: exact equality must NOT count as failure,
# and the closed form must survive log/exp round-trip error at such thresholds
# (this is what caught the unguarded-floor bug; see SNAP_EPS note above).
def verify_strict_boundaries():
    # alpha: 4 * 0.5^2 == 1 exactly -> not a fail; first fail at n=3 = floor(log_2 4)+1.
    ok_a = (not (4.0 * (0.5 ** 2) < 1.0)) and first_failing_alpha_forward(4.0, 0.5) == formula_alpha_forward(4.0, 0.5) == 3
    # kappa: kappacrit = kappa0*exp(gamma*2) exactly -> not a fail; first fail at n=3.
    k0, g = 1.7, 0.5
    kc = k0 * math.exp(g * 2)
    ok_k = (not (k0 * math.exp(g * 2) > kc)) and first_failing_kappa_forward(k0, kc, g) == formula_kappa_forward(k0, kc, g) == 3
    ck("H strict-threshold boundary (equality is not failure)", ok_a and ok_k)

# I. Tie convention: if both walls are first breached at the same |level|,
# classify reports "conditioning-limited" (tie resolved to conditioning).
def verify_tie_convention():
    # alpha0=3, m=0.5 -> T=log2(3)~1.585 -> first fail n=2.
    # kappa: gamma=0.4, kappacrit=kappa0*e^0.6 -> T=1.5 -> first fail n=2. Tie at |n|=2.
    t = classify(3.0, 0.5, 2.0, 2.0 * math.exp(0.6), 0.4)
    ck("I tie at equal depth resolves to conditioning-limited", t[0] == "conditioning-limited" and abs(t[1]) == abs(t[2]) == 2, str(t))

if __name__ == "__main__":
    verify_alpha_formula()
    verify_alpha_critical()
    verify_kappa_critical()
    verify_classification()
    verify_classification_consistency()
    verify_variable_ratio_sequence()
    verify_backward_critical()
    verify_strict_boundaries()
    verify_tie_convention()
    print(f"\nRESULT: {len(PASS)} passed, {len(FAIL)} failed")
    if FAIL:
        for f in FAIL: print("-", f)
        sys.exit(1)
