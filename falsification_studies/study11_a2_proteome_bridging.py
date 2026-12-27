#!/usr/bin/env python3
"""Study 11 — Meghrazi & Otto (PLoS Biol 2026, doi:10.1371/journal.pbio.3003995) proteome-allocation
bridging model, re-analysed against SCAD's core object (docs/35 §2.3 proposal 1).

Source of the model: Zenodo deposit 10.5281/zenodo.22756291 (Wolfram notebook + PDF,
fetched and parsed this session). Birth-rate equation reconstructed from the paper's
derivations and VALIDATED against the paper's own worked example:
    {epsP=1.1, epsB=10, phiS=0.1, c=1, D=2, SM=0.1} -> optimal phiB = 0.422233.

Model (phi_P = provisioning fraction = 1 - phiB - phiS; N = net substrate supply):
    b(phiB) = phiB*epsB / (1 + (phiB*epsB - D)/N) - D,   N = epsP*phi_P - SM + c*D

PRE-REGISTERED VERDICT RULES (frozen before any cost sweep was run):
  P1 (abstract headline): food quality ↑ raises the cost of structure-requiring traits and
     lowers the cost of energy-expenditure traits. SUPPORTED iff d(cost_I)/d(epsP) > 0 AND
     d(cost_II)/d(epsP) < 0 on ≥80% of grid points, in BOTH degradation settings tested.
  P2 (limiting-pathway dependence): cost of energy-allocation trait II is much larger when
     provisioning limits growth. SUPPORTED iff cost_II(low epsP) > 2 × cost_II(high epsP).
  P3 (linear cost scaling at low degradation, per their Fig 4c / eq 9): SUPPORTED iff for
     D=0.01 the doubling ratio cost(2δ)/cost(δ) ∈ [1.8, 2.2] AND the same ratio outside that
     band at large D (nonlinearity returns).
  Overall: STRUCTURAL SUPPORT if ≥2 of P1–P3 hold; PARTIAL if exactly 1; NOT OBSERVED if 0.

Trait-cost convention (paper Fig 4): cost = |b(reference optimum) − b(trait cell)|, trait
shifts one parameter by δ=0.05: I phiS+=δ (structural allocation); II SM+=δ (maintenance);
III D+=δ (degradation); IVa epsP−=δ; IVb epsB−=δ. Primary variant re-optimizes the trait
cell's allocation (selection moves cells toward their optimum); fixed-allocation variant
reported as sensitivity.

Run from the REPO ROOT (OUT_DIR is repo-root-relative, matching study10's convention).
"""
import json, os
import numpy as np
from scipy.optimize import minimize_scalar
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT_DIR = "results/falsification/study11_a2_proteome_bridging"
os.makedirs(OUT_DIR, exist_ok=True)
DELTA = 0.05

# ---------------- model (validated against paper anchor) ----------------
def birth(phiB, epsP, epsB, phiS, c, D, SM):
    phi_P = 1.0 - phiB - phiS
    N = epsP * phi_P - SM + c * D
    if N <= 1e-9:
        return -np.inf          # supply collapse: no substrate for biosynthesis ("supply wall")
    denom = 1.0 + (phiB * epsB - D) / N
    if abs(denom) < 1e-9:
        return -np.inf
    return phiB * epsB / denom - D

def optimal_birth(p):
    """Max birth over allocation; returns (b_opt, phiB_opt)."""
    lo, hi = 1e-3, max(1.0 - p["phiS"] - 1e-3, 2e-3)
    if hi <= lo:
        return birth(lo, **p), lo
    res = minimize_scalar(lambda x: -birth(x, **p), bounds=(lo, hi), method="bounded",
                          options={"xatol": 1e-9})
    return -res.fun, res.x

def assert_anchor():
    p = dict(epsP=1.1, epsB=10.0, phiS=0.1, c=1.0, D=2.0, SM=0.1)
    _, phiB_opt = optimal_birth(p)
    ok = abs(phiB_opt - 0.422233) < 5e-5
    assert ok, f"anchor failed: phiB*={phiB_opt:.6f} vs paper 0.422233"
    return phiB_opt

def cost_of(base, kind):
    b_ref, phiB_ref = optimal_birth(base)
    p2 = dict(base)
    if kind == "I":   p2["phiS"] += DELTA          # structural allocation ↑
    elif kind == "II":  p2["SM"]  += DELTA         # maintenance demand ↑
    elif kind == "III": p2["D"]   += DELTA         # degradation ↑
    elif kind == "IVa": p2["epsP"] -= DELTA        # slower provisioning
    elif kind == "IVb": p2["epsB"] -= DELTA        # slower biosynthesis
    else: raise ValueError(kind)
    if np.isfinite(b_ref):
        b_trait_opt, _ = optimal_birth(p2)                     # re-optimized (primary)
        cost_opt = abs(b_ref - b_trait_opt)
        b_trait_fix = birth(phiB_ref, **p2)                    # fixed allocation (sensitivity)
        cost_fix = abs(b_ref - b_trait_fix)
    else:
        cost_opt, cost_fix = float("nan"), float("nan")
    return cost_opt, cost_fix

# ---------------- sweeps ----------------
def sweep(epsP_grid, base):
    rows = []
    for e in epsP_grid:
        p = dict(base); p["epsP"] = float(e)
        row = {"epsP": float(e)}
        b_opt, phiB_opt = optimal_birth(p)
        row["b_opt"] = float(b_opt) if np.isfinite(b_opt) else None
        row["phiB_opt"] = float(phiB_opt)
        for kind in ["I", "II", "III", "IVa", "IVb"]:
            co, cf = cost_of(p, kind)
            row[f"cost_{kind}"] = float(co) if np.isfinite(co) else None
            row[f"costfix_{kind}"] = float(cf) if np.isfinite(cf) else None
        rows.append(row)
    return rows

def slope(rows, key):
    xs = np.array([r["epsP"] for r in rows], dtype=float)
    ys = np.array([r[key] if r[key] is not None else np.nan for r in rows], dtype=float)
    m = ~np.isnan(ys)
    if m.sum() < 3: return None, 0.0
    A = np.polyfit(xs[m], ys[m], 1)
    # fraction of local steps consistent with the global slope sign:
    dy = np.diff(ys[m]); dx = np.diff(xs[m])
    loc = np.sign(dy) * np.sign(dx)
    consistency = float(np.mean(loc == np.sign(A[0]))) if len(loc) else 0.0
    return float(A[0]), consistency

def main():
    anchor_phiB = assert_anchor()
    print(f"anchor OK: phiB*={anchor_phiB:.6f} (paper 0.422233)")

    epsP_grid = np.linspace(0.6, 3.0, 25)
    results = {"anchor_phiB": anchor_phiB}

    # P1/P2: two degradation settings (paper Fig-4-like low D; anchor high D)
    for tag, base in [("lowD", dict(epsP=1.1, epsB=10.0, phiS=0.1, c=0.8, D=0.01, SM=0.1)),
                      ("highD", dict(epsP=1.1, epsB=10.0, phiS=0.1, c=1.0, D=2.0, SM=0.1))]:
        rows = sweep(epsP_grid, base)
        sI, cI = slope(rows, "cost_I")
        sII, cII = slope(rows, "cost_II")
        results[tag] = {"rows": rows, "slope_costI": sI, "consistencyI": cI,
                        "slope_costII": sII, "consistencyII": cII}
        print(f"[{tag}] d(cost_I)/d(epsP)={sI:+.4f} (step-consistency {cI:.0%})  "
              f"d(cost_II)/d(epsP)={sII:+.4f} (consistency {cII:.0%})")

    # P1 verdict across both settings
    p1 = all(results[t]["slope_costI"] > 0 and results[t]["consistencyI"] >= 0.8
             and results[t]["slope_costII"] < 0 and results[t]["consistencyII"] >= 0.8
             for t in ("lowD", "highD"))
    # P2: cost_II at low epsP vs high epsP within each setting
    p2 = all(results[t]["rows"][0]["cost_II"] > 2 * results[t]["rows"][-1]["cost_II"] for t in ("lowD", "highD"))
    # P3: doubling ratio at D=0.01 vs large D
    base_lo = dict(epsP=1.1, epsB=10.0, phiS=0.1, c=0.8, D=0.01, SM=0.1)
    def double_ratio(base, mult=2):
        """Cost of trait II at δ vs 2δ (re-optimized cell), for clean scaling test."""
        b_ref, _ = optimal_birth(base)
        def cost_at(dd):
            q = dict(base); q["SM"] += dd
            return abs(b_ref - birth(optimal_birth(q)[1], **q))
        return cost_at(DELTA), cost_at(mult * DELTA)
    base_big = dict(epsP=1.1, epsB=10.0, phiS=0.1, c=1.0, D=2.0, SM=0.1)
    rs, rl = double_ratio(base_lo)     # low degradation (D=0.01): expect ~linear
    rsb, rlb = double_ratio(base_big)  # large degradation (D=2): expect nonlinear
    ratio_low = rl / rs if rs > 0 else float("nan")
    ratio_big = rlb / rsb if rsb > 0 else float("nan")
    lin_low = 1.8 <= ratio_low <= 2.2
    p3 = lin_low and not (1.8 <= ratio_big <= 2.2)

    n_hold = sum([p1, p2, p3])
    verdict = "STRUCTURAL SUPPORT" if n_hold >= 2 else ("PARTIAL" if n_hold == 1 else "NOT OBSERVED")
    results["verdicts"] = {"P1": bool(p1), "P2": bool(p2), "P3": bool(p3),
                           "doubling_ratio_lowD": rl / rs if rs else None,
                           "doubling_ratio_highD": ratio_big, "overall": verdict}
    print("VERDICTS:", results["verdicts"])

    with open(os.path.join(OUT_DIR, "study11_results.json"), "w") as fh:
        json.dump(results, fh, indent=1)

    # figure: cost_I and cost_II vs epsP for both settings + b_opt curves
    fig, axes = plt.subplots(1, 3, figsize=(12, 4))
    for tag, ax in zip(["lowD", "highD"], axes[:2]):
        rows = results[tag]["rows"]
        xs = [r["epsP"] for r in rows]
        ax.plot(xs, [r["cost_I"] for r in rows], label="I structural")
        ax.plot(xs, [r["cost_II"] for r in rows], label="II maintenance/energy")
        ax.set_xlabel("provisioning efficiency epsP (food quality)")
        ax.set_ylabel(f"trait cost (δ=0.05), {tag}")
        ax.legend(); ax.grid(alpha=0.3)
    rows = results["lowD"]["rows"]
    axes[2].plot([r["epsP"] for r in rows], [r["b_opt"] for r in rows])
    axes[2].set_xlabel("epsP"); axes[2].set_ylabel("optimal birth rate (lowD)")
    axes[2].grid(alpha=0.3); axes[2].set_title("fitness surface at optimum")
    fig.suptitle("Study 11 — Meghrazi & Otto model vs SCAD cost-crossover structure")
    fig.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "fig_study11.png"), dpi=120)
    print("wrote", OUT_DIR)

if __name__ == "__main__":
    main()