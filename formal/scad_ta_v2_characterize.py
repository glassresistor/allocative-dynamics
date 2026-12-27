"""Characterize T-A v2 sweep results (docs/44 §5, Entry 7 addendum).

The frozen verdict was DIRECTIONAL via partial correlation kappa~reset|edges = +0.443,
n=26. Questions to answer before writing up:
  Q1: significance of the partial correlation (permutation p-value; bootstrap CI)
      — is +0.44 robust or noise-level?
  Q2: confounder check — does quasi_steady status, n_memories_formed, or memory-formation
      rate explain reset_fraction better than kappa? (partial correlations of each)
  Q3: sign interpretation — positive partial means higher FD-Jacobian conditioning
      associates with MORE erasability at matched edge density. Does that contradict the
      paper's DFA result (long-range correlation -> less resettable)? Compare rank order:
      which models are most/least resettable and what do they look like?
  Q4: sensitivity — recompute partial corr excluding quasi_steady models, and using
      log(kappa) instead of raw kappa (kappa spans orders of magnitude).
"""
import json, os
import numpy as np
from scipy.stats import spearmanr, rankdata

STAGE1 = "results/models/kappa_resetability_stage1_v2.json"
OUT = "results/models/ta_v2_characterization.json"
rng = np.random.default_rng(42)

data = json.load(open(STAGE1))
rows = [d for d in data if d.get("status") == "ok" and d.get("stage2") == "done"
        and d.get("reset_fraction") is not None and d.get("kappa_eff") and np.isfinite(d["kappa_eff"])]
n = len(rows)
kappa = np.array([d["kappa_eff"] for d in rows], float)
rf = np.array([d["reset_fraction"] for d in rows], float)
edg = np.array([float(d.get("n_edges") or 0) for d in rows])
nmem = np.array([float(d.get("n_memories_formed") or 0) for d in rows])
quasi = np.array([bool(d.get("quasi_steady")) for d in rows])
logk = np.log(kappa)
print(f"n={n} usable models; quasi_steady: {int(quasi.sum())}/{n}")

def resid(a, b):
    bz = float(np.dot(b, b)); c = float(np.dot(a, b) / bz if bz > 0 else 0.0)
    return a - c * b

def partial(x, y, z):
    xr = resid(x - x.mean(), z - z.mean()); yr = resid(y - y.mean(), z - z.mean())
    den = np.sqrt(float(np.dot(xr, xr)) * float(np.dot(yr, yr)))
    return float(np.dot(xr, yr) / den) if den > 0 else None

def perm_p(x, y, z, nperm=20000):
    """Permutation test for partial correlation: shuffle x within strata of rank(y)?
    Standard approach: permute residuals of x and recompute; preserves z structure."""
    obs = partial(x, y, z)
    xr = resid(x - x.mean(), z - z.mean()); yr = resid(y - y.mean(), z - z.mean())
    cnt = 0
    for _ in range(nperm):
        xp = rng.permutation(xr)
        den = np.sqrt(float(np.dot(xp, xp)) * float(np.dot(yr, yr)))
        r = float(np.dot(xp, yr) / den) if den > 0 else 0.0
        if abs(r) >= abs(obs): cnt += 1
    return obs, (cnt + 1) / (nperm + 1)

def boot_ci(x, y, z, nboot=5000):
    vals = []
    for _ in range(nboot):
        idx = rng.integers(0, len(x), len(x))
        r = partial(x[idx], y[idx], z[idx])
        if r is not None and np.isfinite(r): vals.append(r)
    return (float(np.percentile(vals, 2.5)), float(np.percentile(vals, 97.5))) if vals else (None, None)

out = {"n": n}
k0, p0 = perm_p(kappa, rf, edg)
out["partial_kappa_reset_edges"] = {"r": k0, "perm_p": float(p0)}
b_lo, b_hi = boot_ci(kappa, rf, edg)
out["boot_CI95"] = [b_lo, b_hi]
k1, p1 = perm_p(logk, rf, edg)
out["partial_logk_reset_edges"] = {"r": k1, "perm_p": float(p1)}
# Q2: alternative predictors
for name, pred in (("edges", edg), ("log_edges", np.log(np.maximum(edg, 1))), ("n_memories", nmem)):
    r = partial(pred.astype(float), rf, kappa if name != "kappa" else logk)
    out[f"partial_{name}_reset_given_kappa"] = r
# Q4: exclude quasi-steady
mask = ~quasi
if mask.sum() >= 8:
    kq, pq = perm_p(kappa[mask], rf[mask], edg[mask])
    out["excluding_quasi_steady"] = {"n": int(mask.sum()), "r": float(kq), "perm_p": float(pq)}
else:
    out["excluding_quasi_steady"] = {"note": f"only {int(mask.sum())} converged models"}
# Q3: rank table
order = np.argsort(-rf)
out["top5_resettable"] = [{"id": rows[i]["id"], "reset_frac": float(rf[i]), "kappa": float(kappa[i]),
                            "edges": int(edg[i]), "quasi": bool(quasi[i]), "memories": int(nmem[i])} for i in order[:5]]
out["bottom5_resettable"] = [{"id": rows[i]["id"], "reset_frac": float(rf[i]), "kappa": float(kappa[i]),
                              "edges": int(edg[i]), "quasi": bool(quasi[i]), "memories": int(nmem[i])} for i in order[-5:]]
out["spearman_kappa_reset"] = [float(spearmanr(kappa, rf).statistic), float(spearmanr(kappa, rf).pvalue)]
out["spearman_logk_reset"] = [float(spearmanr(logk, rf).statistic), float(spearmanr(logk, rf).pvalue)]
json.dump(out, open(OUT, "w"), indent=1)
print(json.dumps({k: v for k, v in out.items() if not isinstance(v, list) or len(v) < 6}, indent=1))