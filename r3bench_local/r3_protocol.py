"""Protocol core for the local R³-Bench reimplementation (docs/35 item 3, docs/39 §4 blocked item 1).

Faithful to the PUBLISHED STRUCTURE of arXiv:2608.16033v2 as far as the parsed text defines it:
six-problem contests spanning math/coding/abstract reasoning under a per-model shared budget;
b^rho = floor(rho * R_inf) on a geometric pressure grid; matched single-problem response curves
define a de-biased held-out knapsack oracle; uniform-split and turn-by-turn controls.

NOT faithful (stated in RUNBOOK + every output): the paper's exact 50-suite-per-domain task
bank, prompts, judges and model lineup are not publicly reconstructable from parsed text —
this ships a small auditable starter suite (inject your own via --suite JSONL) so that the
WITHIN-MODEL structural quantities item 3 needs (allocation share of the gap, capability-
realization inversion, closed-loop vs open-loop gains) are measurable on local weights.
Absolute scores are not comparable to the paper's frontier-model numbers; say so everywhere.

Budget unit: completion tokens. R_inf per problem is measured once by an unconstrained probe
(--probe mode), then b^rho = floor(rho * median_unconstrained_tokens).
"""
import json
import random
import re
import subprocess
import sys
import tempfile
from pathlib import Path

RHO_GRID = [0.05, 0.1, 0.2, 0.4, 0.8]          # published grid; b^rho = floor(rho * R_inf)
CONTEST_SIZE = 6                                # six-problem contests (paper §3.1)
PER_DOMAIN_IN_CONTEST = 2                       # math/coding/abstract: 2 each

# ---- starter suite (auditable, verifiable). Replace via --suite path JSONL:
#      {"domain": ..., "id": ..., "prompt": ..., "answer"|"tests": ...}
SUITE = [
    # --- mathematics: boxed-answer numeric equivalence judge ---
    dict(domain='math', id='m1', prompt='Compute (17 * 4) - (6 * 9) / 3. Give the integer answer in \\boxed{}.', answer=50),
    dict(domain='math', id='m2', prompt='Solve for x: 3x + 7 = 2x - 5. Give x in \\boxed{}.', answer=-12),
    dict(domain='math', id='m3', prompt='What is the sum of all integers from 1 to 40 inclusive? Give it in \\boxed{}.', answer=820),
    dict(domain='math', id='m4', prompt='A train leaves at 9:05 and arrives at 12:37. How many minutes does the journey take? Answer in \\boxed{}.', answer=212),
    dict(domain='math', id='m5', prompt='If 5x - 3 = 2x + 12, what is x^2? Give it in \\boxed{}.', answer=81),
    dict(domain='math', id='m6', prompt='Compute floor(200 / 7) * 3. Answer in \\boxed{}.', answer=84),
    # --- coding: executable tests run in a temp dir against the model's written file ---
    dict(domain='coding', id='c1', prompt='Write a Python function first_n_primes(n) that returns the first n prime numbers as a list. Put it in solution.py.',
         tests="""
import importlib.util, sys
spec = importlib.util.spec_from_file_location('solution', 'solution.py')
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
assert m.first_n_primes(1) == [2]
assert m.first_n_primes(5) == [2, 3, 5, 7, 11]
assert len(m.first_n_primes(20)) == 20
"""),
    dict(domain='coding', id='c2', prompt='Write a Python function reverse_words(s) that reverses word order (single spaces preserved). Put it in solution.py.',
         tests="""
import importlib.util, sys
spec = importlib.util.spec_from_file_location('solution', 'solution.py')
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
assert m.reverse_words('hello world foo') == 'foo world hello'
assert m.reverse_words('a') == 'a'
"""),
    dict(domain='coding', id='c3', prompt='Write a Python function is_palindrome(s) returning True iff s reads the same forwards and backwards, ignoring case. Put it in solution.py.',
         tests="""
import importlib.util
spec = importlib.util.spec_from_file_location('solution', 'solution.py')
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
assert m.is_palindrome('Racecar') is True
assert m.is_palindrome('hello') is False
"""),
    dict(domain='coding', id='c4', prompt='Write a Python function sum_of_evens(n) returning the sum of even numbers from 2 to n inclusive. Put it in solution.py.',
         tests="""
import importlib.util
spec = importlib.util.spec_from_file_location('solution', 'solution.py')
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
assert m.sum_of_evens(10) == 30
assert m.sum_of_evens(1) == 0
"""),
    # --- abstract reasoning: rule-based letter extraction ---
    dict(domain='abstract', id='a1', prompt='Series: 2, 6, 18, 54, ... What is the next term? Answer with exactly one of A) 108 B) 162 C) 96 D) 216.', answer='B'),
    dict(domain='abstract', id='a2', prompt='Odd one out: hammer, screwdriver, wrench, shovel. Answer with exactly one of A) hammer B) screwdriver C) wrench D) shovel.', answer='D'),
    dict(domain='abstract', id='a3', prompt='If all bloops are razzies and some razzies are lazzies, which MUST be true? A) Some bloops are lazzies B) No bloops are lazzies C) Nothing follows D) All lazzies are bloops. Answer with exactly one letter.', answer='C'),
    dict(domain='abstract', id='a4', prompt='Mirror image of "b" rotated 180 degrees looks like which letter? A) d B) q C) p D) b. Answer with exactly one letter.', answer='A'),
]


def load_suite(path=None):
    if not path:
        return [dict(p) for p in SUITE]
    out = []
    for line in Path(path).read_text().splitlines():
        line = line.strip()
        if line and not line.startswith('#'):
            out.append(json.loads(line))
    return out


def sample_contest(suite, rng):
    """Six-problem contest: PER_DOMAIN_IN_CONTEST problems from each of the three domains."""
    picked = []
    for dom in ('math', 'coding', 'abstract'):
        pool = [p for p in suite if p['domain'] == dom]
        k = min(PER_DOMAIN_IN_CONTEST, len(pool))
        picked += rng.sample(pool, k)
    return picked


def judge(problem, response_text):
    """Verifiable judges only (paper's blind double-annotation is not reconstructable locally)."""
    txt = response_text.strip()
    if problem['domain'] == 'math':
        m = re.findall(r'\\boxed\s*{([^}]*)}', txt)
        cand = m[-1] if m else (re.search(r'-?\d+(?:\.\d+)?', txt.replace(',', '')) or [None])[0]
        try:
            return abs(float(cand) - float(problem['answer'])) <= 1e-6 * max(1.0, abs(float(problem['answer'])))
        except (TypeError, ValueError):
            return False
    if problem['domain'] == 'abstract':
        m = re.findall(r'\b([A-D])\b', txt)
        return bool(m) and m[-1] == problem['answer']
    # coding: execute the model's file against its tests in a temp dir
    code = re.search(r'```python\s*(.*?)```', txt, flags=re.S)
    body = code.group(1) if code else txt
    with tempfile.TemporaryDirectory() as td:
        (Path(td) / 'solution.py').write_text(body)
        try:
            r = subprocess.run([sys.executable, '-c', problem['tests']], cwd=td,
                               capture_output=True, timeout=20)
            return r.returncode == 0
        except subprocess.TimeoutExpired:
            return False


def budget_for(rho, r_inf_tokens):
    """Published rule: b^rho = floor(rho * R_inf)."""
    return max(1, int(rho * r_inf_tokens))


def knapsack_oracle(curve_q, total_budget):
    """Greedy marginal-gain allocation over per-problem response curves (paper uses a
    de-biased held-out knapsack oracle; greedy on the same curves is the auditable local
    analog — stated in RUNBOOK §protocol-fidelity). curve_q: {pid: [(budget, q), ...]} sorted."""
    remaining = total_budget
    gains = []
    for pid, pts in curve_q.items():
        prev_b, prev_q = 0, 0.0
        for b, q in pts:
            if b <= remaining + max(1, (b - prev_b)):
                marginal = (q - prev_q) / max(1, b - prev_b)
                gains.append((marginal, pid, b - prev_b))
                prev_b, prev_q = b, q
    chosen = {}
    for _, pid, spend in sorted(gains, reverse=True):
        if remaining <= 0:
            break
        take = min(spend, remaining)
        chosen[pid] = chosen.get(pid, 0) + take
        remaining -= take
    return chosen


def uniform_split(total_budget, n_problems):
    """Executable uniform baseline: floor(B / K) per problem (paper §4.3 control)."""
    per = max(1, total_budget // n_problems)
    return {i: per for i in range(n_problems)}
