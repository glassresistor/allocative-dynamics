"""Diagnostic: is the rank>=2 chance-level holdout overfitting or interference?
Prints fit-split vs eval-holdout accuracy per task for ranks 1 and 2."""
import sys
sys.path.insert(0, '.')
import numpy as np
import torch
from scad_lora_rank_sweep import (get_data, MLP, Adapter, train_adapter,
                                  apply_adapter, eval_pair_acc)

(xtr, ytr), _, dataset = get_data()
print('dataset:', dataset, 'train shape:', xtr.shape)
pairs = [(0, 1), (2, 3), (4, 5), (6, 7), (8, 9)]
split_rng = np.random.default_rng(7)
fit_idx, eval_idx = {}, {}
for g in range(10):
    idxs = np.where(ytr == g)[0]
    perm = split_rng.permutation(len(idxs))
    cut = int(0.8 * len(idxs))
    fit_idx[g] = idxs[perm[:cut]]
    eval_idx[g] = idxs[perm[cut:]]

for rank in [1, 2]:
    torch.manual_seed(rank)
    model = MLP(xtr.shape[1])
    adapters = []
    print(f'\n=== rank {rank} ===')
    for t, (ga, gb) in enumerate(pairs):
        idxs = np.concatenate([fit_idx[ga], fit_idx[gb]])
        Xg = torch.tensor(xtr[idxs]); Yg = torch.tensor(ytr[idxs])
        adapter = Adapter(rank, model.body[-1].weight.shape[1], model.body[-1].weight.shape[0])
        loss = train_adapter(model, adapter, Xg, Yg)
        adapters.append(adapter)
        # fit-split accuracy after training
        with torch.no_grad():
            h = torch.nn.functional.relu(model.body[0](Xg))
            out = torch.nn.functional.linear(h, model.body[-1].weight)
            for a in adapters:
                out = out + (h @ a.A.T) @ a.B.T
            fit_acc = float(((out[:, ga] - out[:, gb]) > 0).float().mean())
        # eval holdout accuracy on this pair
        eidx = np.concatenate([eval_idx[ga], eval_idx[gb]])
        Xe = torch.tensor(xtr[eidx]); Ye = ytr[eidx]
        ev_acc = eval_pair_acc(model, adapters, Xe, ga, gb)
        print(f'task {t}: loss={loss:.3f} fit_acc={fit_acc:.3f} holdout_acc={ev_acc:.3f}')
