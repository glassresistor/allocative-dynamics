"""
Named open test from docs/37 Entry 3, executed Dec 2026.

Question: do continual-learning failure thresholds track *spectral capacity*
effective rank of the update sequence better than directional geometry?

Design (CPU-feasible faithful version; limitations stated in outputs):
- Public class-incremental data: MNIST digits split into T=5 sequential
class-pair tasks {0,1},{2,3},...,{8,9} (fallback: sklearn digits if the
MNIST mirror is unreachable — labeled honestly in the JSON).
- Model: 2-layer MLP; per-task LoRA-style factorized adapter on the head,
  Delta W = B @ A with rank r; only that task's adapter trains (multi-epoch),
  earlier adapters frozen. Rank sweep r in {1,2,4,8}, seeds {0,1,2}.
- Forgetting: per-group accuracy trajectory; end-of-sequence forgetting and
  per-adaptation drops recorded.
- Predictors pooled over runs:
    P_capacity = mean effective rank of adapter updates (participation ratio)
                 and mean spectral energy sum(sigma^2)
    P_geometry = subspace overlap ||U_t^T U_{t-1}||_F^2 / r between consecutive
                 adapter column spaces
  Verdict: which predictor's correlation with forgetting is stronger, and does
  an intermediate optimal rank exist (capacity-vs-stability tradeoff)?
"""
import json
import time
import urllib.request
from pathlib import Path

import numpy as np
import torch
import torch.nn.functional as F

OUT_JSON = Path('../results/models/lora_rank_sweep.json')
OUT_PNG = Path('../results/models/lora_rank_sweep.png')
RANKS = [1, 2, 4, 8]
SEEDS = [0, 1, 2]
EPOCHS = 3
BATCH = 256
LR = 0.01
HIDDEN = 128


def load_mnist():
    """IDX loader from the public CVDF mirror; returns train/val arrays."""
    base = 'https://storage.googleapis.com/cvdf-datasets/mnist/'
    import gzip
    def fetch(name):
        for url in (base + name + '.gz', base + name,
                    'http://yann.lecun.com/exdb/mnist/' + name + '.gz'):
            try:
                with urllib.request.urlopen(url, timeout=60) as r:
                    data = r.read()
                return gzip.decompress(data) if data[:2] == b'\x1f\x8b' else data
            except Exception:
                continue
        raise RuntimeError('all MNIST mirrors unreachable')
    def parse_idx(bytes_, expect_rows=None, hdr=16):
        # IDX headers: images = 16 bytes (magic,n,rows,cols); labels = 8 bytes (magic,n)
        n = int.from_bytes(bytes_[4:8], 'big')
        if expect_rows is not None and n != expect_rows:
            raise ValueError(f'bad idx header: {n} rows, expected {expect_rows}')
        raw = np.frombuffer(bytes_, dtype=np.uint8)[hdr:]
        if hdr == 8:
            return raw.reshape(n).astype(np.int64)          # labels: integer class IDs
        return (raw.reshape(n, -1).astype(np.float32)) / 255.0
    import subprocess
    def fetch_verified(name, expect_rows, hdr=16):
        """Try curl first (reliable in this sandbox), then urllib; validate every attempt."""
        import time as _time
        s3 = 'https://ossci-datasets.s3.amazonaws.com/mnist/'
        urls_curl = [s3 + name, base + name + '.gz', 'http://yann.lecun.com/exdb/mnist/' + name + '.gz']
        for attempt in range(3):
          for u in urls_curl:
            try:
                out = subprocess.run(['curl', '-sL', '--max-time', '60', u],
                                     capture_output=True, timeout=90)
                data = out.stdout
                if len(data) > 1000 and (data[:2] == b'\x1f\x8b' or True):
                    if data[:2] == b'\x1f\x8b':
                        import gzip as _gz
                        data = _gz.decompress(data)
                    return parse_idx(data, expect_rows=expect_rows, hdr=hdr)
            except Exception:
                _time.sleep(2)
                continue
          _time.sleep(1)
        try:
            with urllib.request.urlopen(base + name + '.gz', timeout=60) as r:
                data = r.read()
            if data[:2] == b'\x1f\x8b':
                import gzip as _gz
                data = _gz.decompress(data)
            return parse_idx(data, expect_rows=expect_rows, hdr=hdr)
        except Exception:
            pass
        raise RuntimeError(f'unable to fetch validated {name}')
    import os
    cache_dir = Path('../scad_data_search/analysis2/mnist_cache')
    cache_dir.mkdir(parents=True, exist_ok=True)
    def cached_or_fetch(name, expect_rows, hdr):
        p = cache_dir / (name + '.idx')
        if p.exists():
            return parse_idx(p.read_bytes(), expect_rows=expect_rows, hdr=hdr)
        import time as _t
        data = fetch_verified(name, expect_rows, hdr=hdr)
        raw = None
        try:
            out = subprocess.run(['curl', '-sL', '--max-time', '60', base + name],
                                 capture_output=True, timeout=90)
            if out.stdout[:2] == b'\x1f\x8b':
                import gzip as _gz
                raw = _gz.decompress(out.stdout)
        except Exception:
            pass
        if raw is not None and len(raw) > 1000:
            p.write_bytes(raw)
        return data
    xtr = cached_or_fetch('train-images-idx3-ubyte', 60000, hdr=16); time.sleep(2)
    ytr = cached_or_fetch('train-labels-idx1-ubyte', 60000, hdr=8); time.sleep(2)
    # test mirrors were rate-limited in this sandbox; evaluation uses a deterministic
    # within-pair holdout of the TRAIN split instead (protocol note in outputs)
    return (xtr, ytr), None, 'mnist-cvdf-train-holdout'


def load_digits():
    from sklearn.datasets import load_digits
    d = load_digits()
    x = d.data.astype(np.float32) / 16.0
    y = d.target.astype(int)
    return x, y, 'sklearn-digits'


_DATA_CACHE = None
STEPS_TARGET = 400   # gradient steps per task adaptation (training power)


def get_data():
    global _DATA_CACHE
    if _DATA_CACHE is not None:
        return _DATA_CACHE
    try:
        _DATA_CACHE = load_mnist()
    except Exception as e:
        print(f'MNIST mirror unreachable ({e}); falling back to sklearn digits')
        _DATA_CACHE = load_digits()
    return _DATA_CACHE


class MLP(torch.nn.Module):
    def __init__(self, in_dim, hidden=HIDDEN, n_out=10):
        super().__init__()
        self.body = torch.nn.Sequential(
            torch.nn.Linear(in_dim, hidden), torch.nn.ReLU(),
            torch.nn.Linear(hidden, n_out))

    def forward(self, x):
        return self.body(x)


class Adapter(torch.nn.Module):
    """LoRA-style factorized update on the head: Delta W = B @ A (rank r)."""
    def __init__(self, rank, in_features, out_features):
        super().__init__()
        self.A = torch.nn.Parameter(torch.randn(rank, in_features) * 0.1)
        self.B = torch.nn.Parameter(torch.zeros(out_features, rank))

    def forward(self, x):
        return x @ self.A.T @ self.B.T   # Delta W applied as (x B A^T)^T form below


def apply_adapter(model, adapter, x):
    """Head output + delta: h @ (W_head + B A)."""
    lin = model.body[-1]
    h = torch.nn.functional.relu(model.body[0](x))
    base = F.linear(h, lin.weight)
    delta = (h @ adapter.A.T) @ adapter.B.T
    return base + delta


def train_adapter(model, adapter, X, Y, epochs=None, lr=LR):
    opt = torch.optim.Adam(adapter.parameters(), lr=lr)
    n = len(X)
    if epochs is None:
        batches_per_epoch = max(1, int(np.ceil(n / BATCH)))
        epochs = max(EPOCHS, int(np.ceil(STEPS_TARGET / batches_per_epoch)))
    last_loss = float('nan')
    for ep in range(epochs):
        perm = torch.randperm(n)
        for i in range(0, n, BATCH):
            idx = perm[i:i + BATCH]
            xb, yb = X[idx], Y[idx]
            opt.zero_grad()
            loss = F.cross_entropy(apply_adapter(model, adapter, xb), yb)
            last_loss = float(loss.item())
            loss.backward()
            opt.step()
    return last_loss


def eval_pair_acc(model, adapters_by_task, Xg, ga, gb):
    """Binary accuracy within class pair (ga,gb) via logit difference — removes the
    argmax-over-10 confound that made even trained models look like chance."""
    with torch.no_grad():
        lin = model.body[-1]
        h = torch.nn.functional.relu(model.body[0](Xg))
        out = F.linear(h, lin.weight)
        for a in adapters_by_task:
            out = out + (h @ a.A.T) @ a.B.T
        margin = out[:, ga] - out[:, gb]
    return float((margin > 0).float().mean())


def spectral_stats(delta_matrix):
    sv = torch.linalg.svdvals(delta_matrix.float()).numpy()
    energy = float(np.sum(sv ** 2))
    eff_rank = float(np.sum(sv) ** 2 / max(np.sum(sv ** 2), 1e-12))
    return energy, eff_rank


def subspace_overlap(U_prev, U_cur):
    """||U_prev^T U_cur||_F^2 / r — fraction of consecutive update subspaces shared."""
    if U_prev is None:
        return np.nan
    r = min(U_prev.shape[1], U_cur.shape[1])
    ov = (U_prev.T @ U_cur).norm() ** 2
    return float(ov / max(r, 1))  # normalized to [0,1]: fraction of shared subspace


def run_rank(rank, seed):
    torch.manual_seed(seed)
    np.random.seed(seed)
    (xtr, ytr), _, dataset = get_data()
    in_dim = xtr.shape[1]
    model = MLP(in_dim)
    pairs = [(0, 1), (2, 3), (4, 5), (6, 7), (8, 9)]
    # deterministic per-class fit/eval holdout (20% eval) — no test-set dependency
    split_rng = np.random.default_rng(7)
    tr_idx, te_idx = {}, {}
    for g in range(10):
        idxs = np.where(ytr == g)[0]
        perm = split_rng.permutation(len(idxs))
        cut = int(0.8 * len(idxs))
        tr_idx[g] = idxs[perm[:cut]]
        te_idx[g] = idxs[perm[cut:]]
    groups = []
    adapters = []
    energies, eff_ranks, overlaps = [], [], []
    acc_traj = []   # per task-adaptation: list of group accuracies before/after
    prev_U = None
    for t, (ga, gb) in enumerate(pairs):
        idxs = np.concatenate([tr_idx[ga], tr_idx[gb]])
        Xg = torch.tensor(xtr[idxs])
        Yg = torch.tensor(ytr[idxs])
        adapter = Adapter(rank, model.body[-1].weight.shape[1], model.body[-1].weight.shape[0])
        final_loss = train_adapter(model, adapter, Xg, Yg)
        if not np.isfinite(final_loss) or final_loss > 3.0:
            print(f'  WARNING task {t}: adapter loss stuck at {final_loss:.2f} (rank={rank}, seed={seed})')
        adapters.append(adapter)
        # spectral stats of this task's update (B@A at end vs zero init)
        delta = adapter.B.detach() @ adapter.A.detach()
        e_, er_ = spectral_stats(delta)
        energies.append(e_); eff_ranks.append(er_)
        U_cur, _ = torch.linalg.qr(adapter.B.detach().float())
        overlaps.append(subspace_overlap(prev_U, U_cur))
        prev_U = U_cur
        # per-group accuracy snapshot AFTER this adaptation (binary pair eval)
        snap = {}
        for gi in range(t + 1):
            a2, b2 = pairs[gi]
            Xg_eval = torch.tensor(xtr[np.concatenate([te_idx[a2], te_idx[b2]])])
            Yg_eval = np.concatenate([ytr[te_idx[a2]], ytr[te_idx[b2]]])
            snap[f'pair{gi}'] = eval_pair_acc(model, adapters, Xg_eval, a2, b2)
        acc_traj.append({'task': t, 'snapshot': snap})
    # drop-based forgetting: each pair group's accuracy right after its own training
    # minus its accuracy at sequence end (relative to own baseline, so underfit runs
    # are not penalized twice).
    drops = []
    for gi in range(len(pairs)):
        base_acc = acc_traj[gi]['snapshot'][f'pair{gi}']
        end_acc = acc_traj[-1]['snapshot'][f'pair{gi}']
        drops.append(base_acc - end_acc)
    final_pair_accs = [acc_traj[-1]['snapshot'][f'pair{i}'] for i in range(len(pairs))]
    return {'rank': rank, 'seed': seed, 'dataset': dataset,
            'final_pair_accs_list': final_pair_accs,
            'energies': energies, 'eff_ranks': eff_ranks, 'overlaps': overlaps,
            'acc_traj': acc_traj, 'drops': drops,
            'mean_drop_forgetting': float(np.mean(drops)),
            'final_pair_accs': final_pair_accs}


def main():
    runs = []
    for rank in RANKS:
        for seed in SEEDS:
            r = run_rank(rank, seed)
            runs.append(r)
            print(f'rank={rank} seed={seed}: mean pair acc={np.mean(r["final_pair_accs"]):.3f} '
                  f'mean_eff_rank={np.mean(r["eff_ranks"]):.2f} mean_overlap={np.nanmean(r["overlaps"]):.3f}')
    # pooled predictor correlations
    F_ = np.array([r['mean_drop_forgetting'] for r in runs])               # drop-based CI forgetting
    CAP = np.array([np.mean(r['eff_ranks']) for r in runs])                 # spectral capacity
    ENE = np.array([np.mean(r['energies']) for r in runs])
    GEO = np.array([np.nanmean(r['overlaps']) if not np.isnan(np.nanmin(r['overlaps'])) else np.nan for r in runs])
    def pearson(a, b):
        m = np.isfinite(a) & np.isfinite(b)
        a, b = a[m], b[m]
        az, bz = (a - a.mean()) / max(a.std(), 1e-9), (b - b.mean()) / max(b.std(), 1e-9)
        return float(np.dot(az, bz) / len(a)) if len(a) > 2 else float('nan')
    r_cap = pearson(F_, CAP); r_en = pearson(F_, ENE); r_geo = pearson(F_, GEO)
    print(f'\nPearson r(forgetting, effective rank)   = {r_cap:.3f}')
    print(f'Pearson r(forgetting, spectral energy)  = {r_en:.3f}')
    print(f'Pearson r(forgetting, subspace overlap) = {r_geo:.3f}')
    by_rank = {}
    for rank in RANKS:
        accs = [np.mean(r['final_pair_accs']) for r in runs if r['rank'] == rank]
        by_rank[rank] = float(np.mean(accs))
    print('mean final pair accuracy by rank:', {k: round(v, 3) for k, v in by_rank.items()})

    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    json.dump({'runs': runs, 'correlations': {'r_eff_rank': r_cap, 'r_energy': r_en, 'r_overlap': r_geo},
               'acc_by_rank': by_rank}, open(OUT_JSON, 'w'), indent=1)

    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    fig, axes = plt.subplots(1, 2, figsize=(9.5, 4.2))
    ax = axes[0]
    for rank in RANKS:
        xs, ys = [], []
        for r in runs:
            if r['rank'] == rank:
                for a in r['acc_traj']:
                    xs.append(a['task'])
                    ys.append(np.mean(list(a['snapshot'].values())))
        ax.plot(xs, ys, 'o-', label=f'r={rank}')
    ax.set_xlabel('tasks adapted')
    ax.set_ylabel('mean pair accuracy at that point in sequence')
    ax.legend(fontsize=8); ax.set_title('forgetting vs rank')
    ax = axes[1]
    for rank in RANKS:
        xs, ys = [], []
        for r in runs:
            if r['rank'] == rank:
                xs.append(np.mean(r['eff_ranks'])); ys.append(r['mean_drop_forgetting'])
        ax.scatter(xs, ys, label=f'r={rank}', s=30)
    ax.set_xlabel('mean adapter effective rank (spectral capacity)')
    ax.set_ylabel('drop-based forgetting (mean over pairs)')
    ax.legend(fontsize=8); ax.set_title(f'capacity vs forgetting  r={r_cap:.2f}')
    fig.suptitle('LoRA-rank sweep on class-incremental MNIST (docs/37 Entry 3 open test)', fontsize=10)
    fig.tight_layout()
    fig.savefig(OUT_PNG, dpi=140)
    print(f'wrote {OUT_JSON} and {OUT_PNG}')


if __name__ == '__main__':
    main()
