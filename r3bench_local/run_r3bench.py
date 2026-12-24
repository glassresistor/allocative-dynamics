"""Driver: local R³-Bench reimplementation contests against an OpenAI-compatible endpoint.

Usage (after serving a model — see RUNBOOK.md):
  python3 r3bench_local/run_r3bench.py --base-url http://localhost:8000/v1 --model <name> \
          [--mode smoke|full] [--rho-grid 0.2,0.4,0.8] [--contests-per-rho 4] \
          [--out r3bench_local/trajectories.jsonl]

Phases (paper-structure faithful; scope labels in RUNBOOK §protocol-fidelity):
  probe        measure R_inf per problem unconstrained -> budgets b^rho = floor(rho*R_inf)
  curve        single-problem response curves at the budget grid (oracle input, de-biasing)
  autonomous   six-problem contests under shared budget (the paper's headline condition)
  uniform      executable uniform-split control (floor(B/6) per problem, single-problem calls)
  static_gate  contest + fixed verification directive (paper's static-gate analog)
  ucb          adaptive allocation via UCB1 over curve marginal gains (paper's UCB arm;
               trial count configurable — paper used 1350, local default is smaller)

Every call is logged to a JSONL trajectory file with phase/arm/rho/token accounting.
No external dependencies beyond stdlib + r3_protocol.py. Deterministic given --seed and
the server's sampling settings (set temperature=0 on the server side for reproducibility).
"""
import argparse
import json
import math
import random
import sys
import time
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from r3_protocol import (RHO_GRID, SUITE, budget_for, judge, knapsack_oracle,
                         load_suite, sample_contest, uniform_split)

SYSTEM_BASE = ('You are solving benchmark problems under a strict shared token budget. '
               'Be concise; spend reasoning tokens only where needed.')
STATIC_GATE_DIRECTIVE = (' Before committing to any problem, verify your answer by re-reading it; '
                         'never exceed one third of the remaining budget on a single unverified attempt.')


def chat(base_url, model, messages, max_tokens):
    req = urllib.request.Request(
        base_url.rstrip('/') + '/chat/completions',
        data=json.dumps({'model': model, 'messages': messages,
                         'max_tokens': max_tokens, 'temperature': 0}).encode(),
        headers={'Content-Type': 'application/json'})
    with urllib.request.urlopen(req, timeout=600) as r:
        j = json.loads(r.read())
    usage = j.get('usage') or {}
    return (j['choices'][0]['message']['content'],
            int(usage.get('prompt_tokens', 0)), int(usage.get('completion_tokens', 0)))


def log(rec, fh):
    rec['ts'] = time.time()
    fh.write(json.dumps(rec) + '\n')
    fh.flush()


def run_contest(base_url, model, problems, budget_per_problem, arm, rho, rng, fh,
                directive='', trial_idx=None):
    """One contest: solve each problem with its own token allowance; judge verifiably."""
    score = 0.0
    for pid_i, p in enumerate(problems):
        msgs = [{'role': 'system', 'content': SYSTEM_BASE + directive},
                {'role': 'user', 'content': p['prompt']}]
        txt, ptok, ctok = chat(base_url, model, msgs, budget_per_problem[pid_i])
        ok = judge(p, txt)
        score += 1.0 if ok else 0.0
        log(dict(phase='contest', arm=arm, rho=rho, domain=p['domain'], pid=p['id'],
                 prompt_tokens=ptok, completion_tokens=ctok, success=bool(ok),
                 budget=budget_per_problem[pid_i], trial_idx=trial_idx), fh)
    return score


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--base-url', default='http://localhost:8000/v1')
    ap.add_argument('--model', required=True)
    ap.add_argument('--mode', choices=['smoke', 'full'], default='smoke')
    ap.add_argument('--rho-grid', default=','.join(str(r) for r in RHO_GRID))
    ap.add_argument('--contests-per-rho', type=int, default=None)
    ap.add_argument('--ucb-trials', type=int, default=None)
    ap.add_argument('--suite', default=None)
    ap.add_argument('--seed', type=int, default=42)
    ap.add_argument('--out', default='r3bench_local/trajectories.jsonl')
    args = ap.parse_args()

    rng = random.Random(args.seed)
    suite = load_suite(args.suite)
    rhos = [float(x) for x in args.rho_grid.split(',')]
    if args.mode == 'smoke':
        rhos, n_contests, n_ucb, reps = rhos[-1:], 2, 8, 1
    else:
        n_contests = args.contests_per_rho or 4
        n_ucb = args.ucb_trials or 60
        reps = 2

    out_path = Path(args.out)
    with open(out_path, 'w') as fh:
        # ---- probe: R_inf per problem (unconstrained) ----
        r_inf = {}
        for p in suite[:min(len(suite), 6 if args.mode == 'full' else 3)]:
            _, ptok, ctok = chat(args.base_url, args.model,
                                 [{'role': 'system', 'content': SYSTEM_BASE},
                                  {'role': 'user', 'content': p['prompt']}], 2048)
            r_inf[p['id']] = max(64, ctok)
            log(dict(phase='probe', pid=p['id'], completion_tokens=ctok), fh)
        print(f'probe done: R_inf median={sorted(r_inf.values())[len(r_inf)//2]} tokens')

        # ---- response curves (oracle input) ----
        curve_q = {}
        for p in suite:
            pts = []
            base_b = r_inf[p['id']]
            for rho in rhos + [1.0]:
                b = budget_for(rho, base_b)
                succ = 0
                for _ in range(reps):
                    _, ptok, ctok = chat(args.base_url, args.model,
                                         [{'role': 'system', 'content': SYSTEM_BASE},
                                          {'role': 'user', 'content': p['prompt']}], b)
                    succ += int(judge(p, _))
                pts.append((b, succ / reps))
                log(dict(phase='curve', pid=p['id'], rho=rho, budget=b,
                         completion_tokens=ctok, success=bool(succ), reps=reps), fh)
            curve_q[p['id']] = sorted(pts)

        # ---- autonomous contests + controls per rho ----
        summary = {}
        for rho in rhos:
            scores_aut, scores_unif = [], []
            for c in range(n_contests):
                probs = sample_contest(suite, rng)
                budgets = {p['id']: budget_for(rho, r_inf[p['id']]) for p in probs}
                B = sum(budgets.values())
                s_aut = run_contest(args.base_url, args.model, probs,
                                    [budgets[p['id']] for p in probs], 'autonomous', rho, rng, fh)
                scores_aut.append(s_aut)
                # uniform control: same total budget split evenly, single-problem calls
                per = B // len(probs)
                s_uni = 0.0
                for p in probs:
                    _, ptok, ctok = chat(args.base_url, args.model,
                                         [{'role': 'system', 'content': SYSTEM_BASE},
                                          {'role': 'user', 'content': p['prompt']}], per)
                    s_uni += int(judge(p, _))
                    log(dict(phase='contest', arm='uniform', rho=rho, domain=p['domain'],
                             pid=p['id'], completion_tokens=ctok, success=bool(ok), budget=per), fh)
                scores_unif.append(s_uni)
            # static gate + UCB arms
            probs = sample_contest(suite, rng)
            budgets = {p['id']: budget_for(rho, r_inf[p['id']]) for p in probs}
            B = sum(budgets.values())
            s_gate = run_contest(args.base_url, args.model, probs,
                                 [budgets[p['id']] for p in probs], 'static_gate', rho, rng, fh,
                                 directive=STATIC_GATE_DIRECTIVE)
            # UCB1 over marginal gains from curves
            n_i = {p['id']: 0 for p in probs}
            mean_g = {p['id']: 0.5 for p in probs}
            ucb_scores = []
            for t in range(n_ucb):
                alloc = {}
                remaining = B
                order = sorted(probs, key=lambda p: (
                    -(mean_g[p['id']] + math.sqrt(2 * math.log(max(t, 1) / max(n_i[p['id'], 0.5])))),
                    -budgets[p['id']]))
                for p in order:
                    if remaining <= 0:
                        break
                    take = min(budgets[p['id']], remaining)
                    alloc[p['id']] = take
                    remaining -= take
                s = run_contest(args.base_url, args.model, probs,
                                [alloc.get(p['id'], 1) for p in probs], 'ucb', rho, rng, fh,
                                trial_idx=t)
                ucb_scores.append(s)
                for p in probs:
                    n_i[p['id']] += 1
                    mean_g[p['id']] = (mean_g[p['id']] * (n_i[p['id']] - 1) + (s / len(probs))) / n_i[p['id']]
            summary[rho] = dict(n_contests=n_contests,
                                autonomous_mean=sum(scores_aut) / max(1, len(scores_aut)),
                                uniform_mean=sum(scores_unif) / max(1, len(scores_unif)),
                                static_gate=s_gate, ucb_mean=sum(ucb_scores) / max(1, len(ucb_scores)))
            print(f'rho={rho}: aut={summary[rho]["autonomous_mean"]:.2f} unif={summary[rho]["uniform_mean"]:.2f}'
                  f' gate={s_gate:.2f} ucb={summary[rho]["ucb_mean"]:.2f}')

        meta = dict(model=args.model, mode=args.mode, rho_grid=rhos, seed=args.seed,
                    suite='starter (see r3_protocol.SUITE)' if not args.suite else args.suite,
                    scope=('Local open-weight reproduction of the PUBLISHED STRUCTURE; absolute scores '
                           'not comparable to arXiv:2608.16033v2 frontier-model numbers.'),
                    summary=summary)
        (out_path.with_suffix('.meta.json')).write_text(json.dumps(meta, indent=1))
    print(f'wrote {out_path} + meta; run analyze_r3bench.py on it next')


if __name__ == '__main__':
    main()
