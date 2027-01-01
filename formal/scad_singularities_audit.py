#!/usr/bin/env python3
"""[EXPLORATORY] Singularity & degenerate-limit audit of the SCAD scaling core.

Dialectical-evolution batch (docs/59), stretch item 2: find where the theory
breaks, diverges to infinity, or collapses to zero. Pure-math probes on the
committed formulas (docs/58 minimal form, docs/07 walls, entry-21 strict M_max
rule, Study-26/27 trace dynamics). No randomness; deterministic JSON artifact.

Classification vocabulary used in findings:
  benign-clamp        : implementation clamps a region the algebra leaves open
  metric-artifact     : observed anomaly is the observable's normalization, not physics
  true-domain-boundary: theory has no content there (must be stated, not fixed)
  open-mechanism-gap  : divergence/selectivity unexplained by committed mechanisms

No verdict weight attaches to this audit ([EXPLORATORY] tier, docs/42 s7).
"""
import json, math, os
from fractions import Fraction

OUT = os.path.join(os.path.dirname(__file__), "..", "results", "models",
                   "scad_singularities_audit.json")

def rho_star(xi, kappa):
    return (1.0 - xi) * (kappa - 1.0) / (kappa + 1.0)

findings = {}

# ---- S1: Q(alpha,kappa;xi) is discontinuous at alpha=1 by definition -------
# Q = 1-rho*^alpha for alpha>1, else 0. Right-limit jump at alpha=1+.
xi, kappa = 0.5, 3.0
q_left = 0.0
q_right = 1.0 - rho_star(xi, kappa) ** 1.0
findings["S1_Q_discontinuity_at_alpha_1"] = {
    "example": {"xi": xi, "kappa": kappa},
    "Q_left_limit": q_left, "Q_right_limit": round(q_right, 6),
    "jump_size": round(q_right - q_left, 6),
    "classification": "true-domain-boundary",
    "note": ("W1 postulates the loop does not run at alpha<=1; Q jumps by the full "
             "single-window elimination fraction. The theory never states the jump "
             "size -- a discontinuity is fine for a phase boundary but should be declared.")}

# ---- S2: kappa_crit domain -- unrescuable region ---------------------------
# kappa_crit = ((1-xi)+q)/((1-xi)-q), q = eps^(1/alpha0). Defined only for q < 1-xi.
def kappa_crit(xi_, eps, alpha0):
    q = eps ** (1.0 / alpha0)
    den = (1.0 - xi_) - q
    if den <= 0: return None
    return ((1.0 - xi_) + q) / den

unrescuable = []
for xi_ in [0.1, 0.3, 0.5, 0.7]:
    for eps in [0.01, 0.05, 0.1, 0.2]:
        alpha0 = 2.0
        q = eps ** (1.0 / alpha0)
        if q >= 1.0 - xi_:
            unrescuable.append({"xi": xi_, "eps_floor": eps,
                                "q": round(q,4), "one_minus_xi": round(1-xi_,4)})
findings["S2_kappa_crit_domain"] = {
    "formula": "kappa_crit=((1-xi)+q)/((1-xi)-q), q=eps_floor^(1/alpha0)",
    "domain_condition": "q < 1-xi, i.e. eps_floor < (1-xi)^alpha0",
    "unrescuable_grid_points_alpha0_2": unrescuable,
    "classification": "true-domain-boundary",
    "note": ("When eps_floor >= (1-xi)^alpha0 no finite conditioning rescues quality: "
             "the wall binds for every kappa. docs/58 does not state this precondition.")}

# ---- S3: ill-conditioning ceiling as kappa -> infinity ---------------------
# rho* -> (1-xi); residual (1-xi)^alpha must beat eps_floor or C4 fails forever.
xi_ = 0.5; alpha0 = 2.0
ceilings = {}
for eps in [0.01, 0.05, 0.1]:
    # need (1-xi)^alpha < eps  =>  xi > 1 - eps^(1/alpha)
    ceilings[str(eps)] = round(1.0 - eps ** (1.0 / alpha0), 6)
findings["S3_conditioning_ceiling"] = {
    "limit": "rho* -> (1-xi) as kappa->inf; residual floor (1-xi)^alpha",
    "xi_threshold_eps_floor_lt_alpha0_2": ceilings,
    "classification": "true-domain-boundary",
    "note": ("Above the xi threshold no amount of conditioning helps: W2 binds from "
             "the irreducible-error side. Complements S2 (eps-side) as a dual bound.")}

# ---- S4: carryover accumulation diverges as beta -> 1 ----------------------
# Un-gated per-site interference mass after n cycles ~ sum_{t=0..n-1} beta^t = (1-beta^n)/(1-beta).
rows = []
for beta in [0.5, 0.8, 0.9, 0.958, 0.99, 0.999]:
    n = 200
    mass = sum(beta ** t for t in range(n))
    rows.append({"beta": beta, "mass_200_cycles": round(mass, 3),
                 "infinite_sum_pole": None if beta < 1 else "divergent"})
findings["S4_carryover_divergence"] = {
    "quantity": "sum_{t=0}^{inf} beta^t = 1/(1-beta)",
    "samples": rows,
    "corpus_operating_point": {"beta_per_substep": 0.7,
                               "rho_cycle = beta^WAVE_STEPS (8)": round(0.7 ** 8, 4),
                               "cycle_sum_1_over_1_minus_rho": round(1/(1-0.7**8), 3)},
    "classification": "open-mechanism-gap",
    "note": ("The pole is real but the corpus does NOT sit near it: Study-26's per-cycle residual "
             "rho=beta^WAVE_STEPS~0.058 gives a bounded cycle-sum ~1.06, so un-gated accumulation "
             "cannot by itself explain slow-fade leakage -- this sharpens entry 29's open question "
             "(why nu-selectivity at all when steady carryover is small and sub-threshold-mismatched) "
             "rather than answering it. Separately: Study-27 retention>1 overshoots show the "
             "retention observable is a ratio, not a probability -- metric-artifact risk.")}

# ---- S5: strict M_max rule boundary behavior -------------------------------
def m_strict(val): return max(1, math.ceil(val) - 1)
boundary = {str(v): {"raw_ceil_minus_1": math.ceil(v) - 1, "m_max_strict": m_strict(v)}
            for v in [0.5, 1.0, 2.0, 3.0, 3.0001]}
findings["S5_mmax_strict_boundary"] = {
    "rule": "m_max_strict(val) = max(1, ceil(val)-1)",
    "boundary_values": boundary,
    "classification": "benign-clamp",
    "note": ("At integer val the strict rule drops by a full basin vs non-strict (entry 21 F5); "
             "for val<=1 raw algebra predicts <=0 basins and the max(1,) clamp hides it. The "
             "theory should say what M_max=1-by-clamp means: zero-basin => W2 binds?"),
    "classification_note": None}

# ---- S6: nesting underflow / non-decaying mismatch -------------------------
alpha0 = 3.0; mbar = 0.7
n_star = math.log(1.0/alpha0) / math.log(1.0/mbar)
depths = {}
for n in [1, 5, 10, 20]:
    a = alpha0 * mbar ** n
    depths[str(n)] = {"alpha_n": a, "Q_float64": (1.0 - rho_star(0.5, 3.0) ** max(a, 0)) if a > 1 else 0.0}
findings["S6_nesting_underflow"] = {
    "critical_depth_formula": "n* = ln(1/alpha0)/ln(1/mbar)",
    "example_alpha0_3_mbar_0.7": {"n_star": round(n_star, 2), "alphas": depths},
    "non_decaying_case": ("If any level has m_i >= 1 the product never crosses 1: W1 can "
                          "never be triggered by depth alone."),
    "numerical_zero_note": ("docs/58 geometric case alpha_60 = 2.3e-177 underflows rho*^alpha "
                            "to exactly 0 in float64 long before physical meaning ends; the "
                            "corpus already recomputes it exactly -- keep exact arithmetic for deep stacks."),
    "classification": "true-domain-boundary"}

# ---- S7: footprint scaling divergence --------------------------------------
k = 2.3
rows = []
for n in [1, 5, 10, 20]:
    fp = k ** (-n)          # per-level footprint fraction (Study-26/4 co-scaling arm)
    rows.append({"depth_n": n, "footprint": round(fp, 8),
                 "per_site_mass_if_unit_total": round(1.0 / fp, 3)})
findings["S7_footprint_divergence"] = {
    "law": "footprint ~ k^-n (nested-interleaving co-scaled arm); per-site mass ~ k^n",
    "samples_k_2.3": rows,
    "classification": "open-mechanism-gap",
    "note": ("Per-site mass grows without bound while the lattice observable w_i saturates at "
             "its grid cap (1.0): beyond some depth the flat-parameter arm's degradation is "
             "measuring saturation, not physics. Needs a per-site quantization floor in the theory.")}

os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, "w") as f:
    json.dump({"audit": "SCAD singular/degenerate-limit audit [EXPLORATORY]",
               "findings": findings}, f, indent=2, sort_keys=True)
print("wrote", os.path.normpath(OUT))
for key in sorted(findings):
    print(key, "->", findings[key]["classification"])
