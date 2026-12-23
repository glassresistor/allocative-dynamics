"""Stage A diagnostics: W1 regime map, differentiation index, lineage stats.

Everything here is a *measurement*, not an assumption — the corpus treats these
as the designated tests for P3/N4 (docs/20 §5) and N6 (README §2).
"""

import numpy as np


def e_folding_time(history, max_lag=60):
    """E-folding autocorrelation time of a scalar signal history.

    Shared by Stage A (unit.update_tau_exp) and Stage B (per-level niche
    timescales for the P3 premise test). Returns nan if too short or flat.
    """
    h = np.asarray(history, dtype=float)
    if len(h) < 24:
        return float("nan")
    hc = h - h.mean()
    v0 = float(np.dot(hc, hc)) / len(h)
    if v0 <= 1e-9:
        return float("nan")
    for lag in range(1, min(len(h), max_lag + 1)):
        c = float(np.dot(hc[:-lag], hc[lag:])) / (len(h) - lag)
        if c <= v0 / np.e:
            return float(lag)
    return float(min(len(h), max_lag))


def w1_regime_map(cells, tau_env_ref):
    """alpha_i = tau_env / tau_loop per cell; flag frozen cells (alpha < 1)."""
    rows = []
    for u in cells:
        te = u.tau_exp if np.isfinite(u.tau_exp) else tau_env_ref
        alpha = te / u.tau_loop
        rows.append({"lineage": u.lineage, "L": u.L, "tau_loop": u.tau_loop,
                     "tau_exp": float(te), "alpha": float(alpha),
                     "frozen": bool(alpha < 1.0)})
    return rows


def differentiation_index(cells):
    """Spread of allocation policies across the population (simplex variance sum).

    Rising index under scarcity = lineages specializing; flat index = everyone
    converging on one policy (the failure mode N6 is supposed to prevent only in
    the *interference* sense, not this one).
    """
    if len(cells) < 2:
        return float("nan")
    P = np.stack([u.p for u in cells])
    return float(np.var(P, axis=0).sum())


def lineage_summary(events):
    """Count divisions/deaths per lineage root; returns dict root -> (div, death)."""
    out = {}
    for tick, kind, lin, L, E in events:
        root = lin.split(".")[0]
        d = out.setdefault(root, {"div": 0, "death": 0})
        d["div" if kind == "divide" else "death"] += 1
    return out
