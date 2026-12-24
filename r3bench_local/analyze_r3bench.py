"""Analyzer: turn r3bench_local trajectory logs into docs/39-compatible verdict inputs.

Usage: python3 r3bench_local/analyze_r3bench.py [--traj r3bench_local/trajectories.jsonl]

Reads the driver's JSONL + meta, rebuilds per-problem response curves, evaluates the greedy
knapsack oracle and the uniform control on the same budgets, then reports — per pressure level:
  autonomous / uniform / static-gate / UCB means,
  allocation share of the competence-realization gap (frozen definition below),
  closed-loop gain + recovery fraction,
  capability→realization inversion analog (isolated single-problem competence vs contest score).

FROZEN DECOMPOSITION DEFINITIONS (auditable; mirrored in RUNBOOK §5):
  gap_total(rho)      = oracle_score - autonomous_mean
  alloc_share(rho)    = clip((uniform_mean - autonomous_mean) / gap_total, 0, 1),
                        undefined->0 when gap_total <= 0 (autonomous already beats uniform)
  context_proxy       = 1 - alloc_share   [residual attribution; see RUNBOOK caveat]
  inversion(rho)      = mean single-problem q at own budget - autonomous_mean
Output is appended evidence for docs/39 V1-V3 — it never overwrites the frozen verdicts.
"""
import argparse
import json
from collections import defaultdict
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
OUT_JSON = HERE.parent / 'results' / 'models' / 'r3bench_local.json'
OUT_PNG = HERE.parent / 'results' / 'models' / 'r3bench_local.png'


def q_at(curve, budget):
    """Interpolated success probability at a spend level (nearest grid point below)."""
    best = 0.0
    for b, q in curve:
        if b <= budget + max(1, b // 4):
            best = max(best, q)
    return best


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--traj', default=str(HERE / 'trajectories.jsonl'))
    args = ap.parse_args()
    traj_path = Path(args.traj)
    meta_path = traj_path.with_suffix('.meta.json')
    if not traj_path.exists():
        raise SystemExit(f'no trajectory log at {traj_path} — run run_r3bench.py first')

    recs = [json.loads(l) for l in traj_path.read_text().splitlines() if l.strip()]
    meta = json.loads(meta_path.read_text()) if meta_path.exists() else {}

    curves = defaultdict(list)
    for r in recs:
        ph, arm, rho = r.get('phase'), r.get('arm'), str(r.get('rho'))
        if ph == 'curve':
            curves[r['pid']].append((r['budget'], float(r['success']) / max(1, r.get('reps', 1))))

    for pid in curves:
        curves[pid] = sorted(curves[pid])

    def group_contest_sums(rho, arm):
        """Contest arms log one record per problem; regroup consecutive records into
        per-contest sums of length n_problems and return the mean score (/6)."""
        sums, cur, cnt = [], 0.0, 0
        for r in recs:
            if r.get('phase') == 'contest' and r.get('arm') == arm and str(r['rho']) == rho:
                cur += float(r['success']); cnt += 1
                n = len(budgets_by_rho.get(rho, {})) or 6
                if cnt >= n:
                    sums.append(cur); cur, cnt = 0.0, 0
        return (sum(sums) / len(sums)) if sums else float('nan')

    # budgets per rho from autonomous entries (6 problems each)
    budgets_by_rho = {}
    for r in recs:
        if r.get('phase') == 'contest' and r.get('arm') == 'autonomous':
            budgets_by_rho.setdefault(str(r['rho']), {})[r['pid']] = int(r['budget'])

    rows = []
    for rho, bmap in sorted(budgets_by_rho.items(), key=lambda kv: float(kv[0])):
        n_problems = len(bmap)
        B = sum(bmap.values())
        # autonomous/uniform entries are logged per problem; a contest score is the sum
        # over its six problems — recover per-contest sums by grouping consecutive records:
        aut = group_contest_sums(rho, 'autonomous')
        uni = group_contest_sums(rho, 'uniform')
        gate = group_contest_sums(rho, 'static_gate')
        ucb = group_contest_sums(rho, 'ucb')
        # oracle: greedy knapsack on curves at this rho's total budget
        alloc, remaining = {}, B
        gains = []
        for pid, curve in curves.items():
            prev_b, prev_q = 0, q_at(curve, 0)
            for b, q in curve:
                if b > 0:
                    gains.append(((q - prev_q) / max(1, b - prev_b), pid, min(b, B)))
                prev_b, prev_q = b, q
        for _, pid, spend in sorted(gains, reverse=True):
            if remaining <= 0:
                break
            take = min(spend, remaining)
            alloc[pid] = alloc.get(pid, 0) + take
            remaining -= take
        oracle = sum(q_at(curves.get(pid, [(1, 0.0)]), spend) for pid, spend in alloc.items())

        gap_total = oracle - aut
        alloc_share = max(0.0, min(1.0, (uni - aut) / gap_total)) if gap_total > 1e-9 else 0.0
        single_q = sum(q_at(curves.get(pid, [(1, 0.0)]), bmap[pid]) for pid in bmap) / max(1, n_problems)
        inversion = single_q - aut
        recov = (ucb - aut) / gap_total if gap_total > 1e-9 else float('nan')
        rows.append(dict(rho=float(rho), autonomous=aut, uniform=uni,
                         static_gate=None if gate != gate else gate,
                         ucb=None if ucb != ucb else ucb, oracle=oracle,
                         alloc_share=alloc_share, context_proxy=1 - alloc_share,
                         inversion=inversion, closed_loop_gain=(ucb - gate) if (ucb == ucb and gate == gate) else None,
                         recovery_frac=None if recov != recov else recov))

    out = dict(source=str(traj_path), meta=meta.get('model'), mode=meta.get('mode'),
               definitions=dict(gap_total='oracle - autonomous', alloc_share='clip((uniform-aut)/gap,0,1)',
                                 context_proxy='1 - alloc_share (residual attribution; see RUNBOOK §5)',
                                 inversion='mean single-problem q at own budget - autonomous'),
               rows=rows,
               scope=(meta.get('scope') or 'Local open-weight reproduction of published structure; '
                      'absolute scores not comparable to arXiv:2608.16033v2.'))
    OUT_JSON.write_text(json.dumps(out, indent=1))

    fig, axes = plt.subplots(1, 2, figsize=(11, 4.2))
    ax = axes[0]
    rhos = [r['rho'] for r in rows]
    w = 0.18
    xs = range(len(rows))
    series = [('autonomous', 'tab:gray'), ('uniform', 'tab:orange'),
              ('static_gate', 'tab:red'), ('ucb', 'tab:green')]
    for i, (key, col) in enumerate(series):
        vals = [0 if r[key] is None else r[key] for r in rows]
        ax.bar([x + (i - 1.5) * w for x in xs], vals, width=w, color=col, label=key)
    ax.plot(list(xs), [r['oracle'] for r in rows], 'k--', marker='.', label='greedy oracle')
    ax.set_xticks(list(xs)); ax.set_xticklabels([f'{r:.2g}' for r in rhos])
    ax.set_xlabel('budget pressure rho'); ax.set_ylabel('mean contest score (/6)')
    ax.legend(fontsize=7); ax.set_title('intervention ladder by rho (local weights)')
    ax = axes[1]
    ax.plot(rhos, [r['alloc_share'] for r in rows], 'o-', color='tab:blue', label='allocation share of gap')
    ax.axhline(0.5, ls='--', c='k', alpha=0.6)
    ax.text(len(rhos) - 1, 0.52, 'docs/39 V1 bar = 0.5', fontsize=7, ha='right')
    ax.set_xlabel('rho'); ax.set_ylabel('alloc_share (clip((uni-aut)/gap))')
    ax.set_ylim(0, 1); ax.legend(fontsize=7)
    ax.set_title('allocation dominance across pressure levels')
    fig.suptitle('R³-Bench local reimplementation — docs/39 blocked item 1 evidence', fontsize=9)
    fig.tight_layout()
    OUT_PNG.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT_PNG, dpi=140)

    print(f'wrote {OUT_JSON} and {OUT_PNG}')
    for r in rows:
        print(f"rho={r['rho']:.2f}: aut={r['autonomous']:.2f} uni={r['uniform']:.2f} "
              f"gate={'-' if r['static_gate'] is None else round(r['static_gate'],2)} "
              f"ucb={'-' if r['ucb'] is None else round(r['ucb'],2)} oracle={r['oracle']:.2f} "
              f"alloc_share={r['alloc_share']:.2f} inv={r['inversion']:+.2f}")
    med = rows[len(rows) // 2] if rows else None
    if med:
        print('V1-LIVE (docs/39 rule applied to local data):',
              'SUPPORTED' if med['alloc_share'] >= 0.5 else 'NOT-SUPPORTED', f"(share={med['alloc_share']:.2f} at rho={med['rho']})")
        cl = [r for r in rows if r['closed_loop_gain'] is not None]
        print('V2-LIVE closed-loop:', 'SUPPORTED' if cl and all(r['closed_loop_gain'] > 0 for r in cl) else 'NOT-SUPPORTED/INCONCLUSIVE')


if __name__ == '__main__':
    main()
