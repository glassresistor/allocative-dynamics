"""No-GPU smoke harness: synthetic trajectories + protocol unit checks.

Usage: python3 r3bench_local/make_fake_trajectories.py && python3 r3bench_local/analyze_r3bench.py --traj r3bench_local/fake_trajectories.jsonl

Proves judge()/oracle/uniform logic and the whole analyzer path run end-to-end on a machine
with no model server. The synthetic scores are PLAINLY FAKE (seeded plausible pattern) —
this validates plumbing, never produces evidence.
"""
import json
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from r3_protocol import SUITE, judge, knapsack_oracle, uniform_split

RNG = random.Random(7)
OUT = HERE / 'fake_trajectories.jsonl'


def unit_checks():
    ok = True
    # math judge: boxed + bare number
    m = [p for p in SUITE if p['id'] == 'm2'][0]
    ok &= judge(m, 'so x = \boxed{-12} done') is True
    ok &= judge(m, 'x = -11') is False
    # abstract judge: letter extraction robust to chatter
    a = [p for p in SUITE if p['id'] == 'a3'][0]
    ok &= judge(a, 'After analysis, the answer is C) nothing follows.') is True
    ok &= judge(a, 'I think A') is False
    # coding judge: correct and incorrect implementations
    c = [p for p in SUITE if p['id'] == 'c1'][0]
    good = '```python\ndef first_n_primes(n):\n    primes, x = [], 2\n    while len(primes) < n:\n        if all(x % d for d in range(2, int(x**0.5)+1)):\n            primes.append(x)\n        x += 1\n    return primes\n```'
    bad = 'def first_n_primes(n): return list(range(n))'
    ok &= judge(c, good) is True
    ok &= judge(c, bad) is False
    # oracle + uniform on toy curves
    curve_q = {'p1': [(0, 0.0), (50, 0.4), (150, 0.9)], 'p2': [(0, 0.0), (80, 0.3)]}
    alloc = knapsack_oracle(curve_q, 200)
    ok &= sum(alloc.values()) <= 200 and len(alloc) >= 1
    u = uniform_split(60, 4)
    ok &= all(v == 15 for v in u.values())
    print('unit checks:', 'PASS' if ok else 'FAIL')
    return ok


def fake_log():
    rhos = [0.2, 0.8]
    with open(OUT, 'w') as fh:
        def w(rec):
            rec['ts'] = RNG.random()
            fh.write(json.dumps(rec) + '\n')
        for rho in rhos:
            base = 300 if rho == 0.2 else 90   # R_inf proxy per pressure level
            # curves
            for p in SUITE:
                for r_, q in [(base // 3, RNG.uniform(0.1, 0.5)), (base, RNG.uniform(0.3, 0.8))]:
                    w(dict(phase='curve', pid=p['id'], rho=rho, budget=r_, success=RNG.random() < q, reps=2,
                           completion_tokens=r_))
            # two autonomous contests + uniform controls
            for c in range(2):
                probs = SUITE[:6]
                s = 0.0
                for p in probs:
                    b = base if rho == 0.8 else base * 3 // 4
                    succ = RNG.random() < (0.55 if rho == 0.2 else 0.35)
                    w(dict(phase='contest', arm='autonomous', rho=rho, domain=p['domain'], pid=p['id'],
                           prompt_tokens=100, completion_tokens=b, success=succ, budget=b))
                for p in probs:
                    b = base
                    succ = RNG.random() < (0.5 if rho == 0.2 else 0.3)
                    w(dict(phase='contest', arm='uniform', rho=rho, domain=p['domain'], pid=p['id'],
                           prompt_tokens=100, completion_tokens=b, success=succ, budget=b))
                # gate + ucb: same per-problem log format as every other arm
                p_gate = 0.6 if rho == 0.2 else 0.45
                for p in probs:
                    w(dict(phase='contest', arm='static_gate', rho=rho, domain=p['domain'], pid=p['id'],
                           prompt_tokens=100, completion_tokens=base,
                           success=RNG.random() < p_gate, budget=base))
                for t in range(6):
                    p_ucb = (0.5 + 0.02 * t) if rho == 0.2 else (0.3 + 0.02 * t)
                    for p in probs:
                        w(dict(phase='contest', arm='ucb', rho=rho, domain=p['domain'], pid=p['id'],
                               prompt_tokens=100, completion_tokens=base,
                               success=RNG.random() < p_ucb, budget=base, trial_idx=t))
    print(f'wrote {OUT} (FAKE data — plumbing check only)')


if __name__ == '__main__':
    if not unit_checks():
        raise SystemExit('unit checks failed')
    fake_log()
