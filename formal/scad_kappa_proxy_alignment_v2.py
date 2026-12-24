"""
Item-3 deliverable v2 (docs/35 shortlist): unified kappa-proxy alignment check.

Claim under test: in continual learning, forgetting tracks *spectral capacity* of the
update sequence (energy / effective rank) better than directional geometry -- mirroring
the cross-domain pattern (R^3-Bench: 80.4% of gap = allocation; connectome paper:
cost inside the learning signal), unified under SCAD's wall framing.

Toy protocol (stable by construction): sequential linear-regression tasks, one bounded
update per task with method-specific direction AND magnitude:
  free        : step = eta * grad            (raw energy)
  orthogonal  : project grad off past update directions, keep residual norm
  shared      : step along running mean of past unit directions
After each task t>=1: forgetting_t = MSE on task-0 data at current W.
Predictors pooled over tasks x runs x methods:
  P_energy    = ||step||^2                (spectral-energy proxy)
  P_geometry  = |cos(step_dir, last past step_dir)|   (directional geometry)
Test: Pearson r(forgetting, P_energy) vs r(forgetting, P_geometry).
Honest label: synthetic pipeline demonstration; not a replication of SPAR/R^3-Bench scale.
"""
import json
from pathlib import Path

import numpy as np

rng = np.random.default_rng(20261223)
OUT_JSON = Path('../results/models/kappa_proxy_alignment.json')
OUT_PNG = Path('../results/models/kappa_proxy_alignment.png')

D, N_PER_TASK, T, ETA = 6, 50, 8, 0.02
NOISE_SD = 0.3
N_RUNS = 16


def make_task(seed):
    r = np.random.default_rng(seed)
    w_star = rng.normal(size=D) / np.sqrt(D)
    X = rng.normal(size=(N_PER_TASK, D))
    y = X @ w_star + NOISE_SD * rng.normal(size=N_PER_TASK)
    return X, y


def mse(X, y, W):
    return float(np.mean((y - X @ W) ** 2))


def run(mode, seed_base):
    tasks = [make_task(seed_base + t) for t in range(T)]
    X0, y0 = tasks[0]
    W = np.zeros(D)
    past_dirs = []          # unit directions of applied steps
    rows = []               # per-task records after each update
    for t in range(1, T):
        X, y = tasks[t]
        grad = -(X.T @ (y - X @ W)) / len(y)
        if mode == 'free':
            step = ETA * grad
        elif mode == 'orthogonal' and past_dirs:
            B = np.vstack(past_dirs)
            resid = grad - (grad @ B.T) @ B
            step = ETA * resid / max(np.linalg.norm(resid), 1e-9) * min(np.linalg.norm(grad), 1.0)
        elif mode == 'shared' and past_dirs:
            mean_dir = np.mean(past_dirs, axis=0)
            mean_dir /= max(np.linalg.norm(mean_dir), 1e-9)
            step = ETA * mean_dir
        else:  # first task or empty history for constrained modes
            gn = np.linalg.norm(grad)
            step = ETA * grad / max(gn, 1e-9) if mode != 'free' else ETA * grad
        W = W + step
        s_norm2 = float(np.sum(step ** 2))
        sd = step / max(np.sqrt(s_norm2), 1e-12)
        geom = abs(float(sd @ past_dirs[-1])) if past_dirs else np.nan
        rows.append({'mode': mode, 'task': t,
                     'forgetting_mse': mse(X0, y0, W),
                     'spectral_energy': s_norm2, 'geometry_cos': geom})
        past_dirs.append(sd)
    return rows


def pearson(a, b):
    m = np.isfinite(a) & np.isfinite(b)
    a, b = a[m], b[m]
    if len(a) < 3 or a.std() == 0 or b.std() == 0:
        return float('nan')
    az, bz = (a - a.mean()) / a.std(), (b - b.mean()) / b.std()
    return float(np.dot(az, bz) / len(a))


def main():
    all_rows = []
    for mode in ['free', 'orthogonal', 'shared']:
        for r in range(N_RUNS):
            all_rows += run(mode, 100 + 7 * r)
    F = np.array([r['forgetting_mse'] for r in all_rows])
    E = np.array([r['spectral_energy'] for r in all_rows])
    G = np.array([r['geometry_cos'] if not np.isnan(r['geometry_cos']) else np.nan for r in all_rows])
    M = np.array([{'free': 0, 'orthogonal': 1, 'shared': 2}[r['mode']] for r in all_rows], dtype=float)

    r_energy = pearson(F, E)
    r_geom = pearson(F[np.isfinite(G)], G[np.isfinite(G)])
    r_mode = pearson(F, M)
    print(f'n records: {len(all_rows)}')
    for mode in ['free', 'orthogonal', 'shared']:
        f = np.array([r['forgetting_mse'] for r in all_rows if r['mode'] == mode])
        e = np.array([r['spectral_energy'] for r in all_rows if r['mode'] == mode])
        print(f'  {mode:10s} forgetting mean={f.mean():.4f} sd={f.std():.4f} | energy mean={e.mean():.5f}')
    print(f'\nPearson r(forgetting, spectral_energy) = {r_energy:.3f}')
    print(f'Pearson r(forgetting, geometry_cos)     = {r_geom:.3f}')
    print(f'Pearson r(forgetting, method indicator) = {r_mode:.3f}')

    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    json.dump({'records': all_rows[:400], 'summary': {
        'n_records': len(all_rows), 'r_forgetting_vs_spectral_energy': r_energy,
        'r_forgetting_vs_geometry_cos': r_geom, 'r_forgetting_vs_method_indicator': r_mode}},
        open(OUT_JSON, 'w'), indent=1)

    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    fig, axes = plt.subplots(1, 2, figsize=(9.5, 4.2))
    colors = {'free': 'tab:blue', 'orthogonal': 'tab:green', 'shared': 'tab:orange'}
    ax = axes[0]
    for mode in colors:
        pts = [(r['spectral_energy'], r['forgetting_mse']) for r in all_rows if r['mode'] == mode and np.isfinite(r['geometry_cos']) or True]
        xs, ys = [], []
        for p in pts:
            if isinstance(p[0], (int, float)) and isinstance(p[1], (int, float)) and not (isinstance(p[1], float) and not np.isfinite(p[1])):
                xs.append(p[0]); ys.append(p[1])
        ax.scatter(xs, ys, c=colors[mode], label=mode, s=20)
    z = np.polyfit(E[np.isfinite(F)], F[np.isfinite(F)], 1)
    exs = np.linspace(np.nanmin(E), np.nanmax(E), 40)
    ax.plot(exs, np.polyval(z, exs), 'k--', alpha=0.5, label=f'fit r={r_energy:.2f}')
    ax.set_xlabel('update spectral energy ||step||^2 (kappa-proxy)')
    ax.set_ylabel('forgetting MSE on task 0')
    ax.legend(fontsize=7); ax.set_title(f'r(forgetting, energy) = {r_energy:.2f}')

    ax = axes[1]
    gm = np.isfinite(G)
    for mode in colors:
        sel = [i for i, r in enumerate(all_rows) if r['mode'] == mode and gm[i]]
        ax.scatter(G[sel], F[sel], c=colors[mode], label=mode, s=20)
    ax.set_xlabel('|cos| with previous update direction (geometry proxy)')
    ax.legend(fontsize=7); ax.set_title(f'r(forgetting, geometry) = {r_geom:.2f}')

    fig.suptitle('Item-3 toy check: which predictor tracks forgetting? (synthetic)', fontsize=10)
    fig.tight_layout()
    fig.savefig(OUT_PNG, dpi=140)
    print(f'wrote {OUT_JSON} and {OUT_PNG}')


if __name__ == '__main__':
    main()
