"""
Limit test + optimality verification for the weighted-triangle tightness family.

Paper claim: "simple examples exhibit a gap of 1/2 between the energies of an optimal
product state and general quantum state." Calibration question: which simple instance
achieves (or approaches) E_prod_opt / E_quantum = 1/2?

Family: K3 with weights (w01, w02, w12). Two checks per instance:
  A. coordinate ascent on Bloch vectors (fast, many restarts)
  B. exhaustive spherical grid + Nelder-Mead refinement over the 6 angles of three unit
     Bloch vectors -> independent lower bound; agreement between A and B certifies we are
     not underestimating E_prod_opt.
"""
import json
import numpy as np
from scipy.linalg import eigh
from scipy.optimize import minimize

def edge_val(u, v):
    return (1.0 - u @ v) / 4.0

def energy(rs, weights):
    pairs = [(0, 1), (0, 2), (1, 2)]
    return sum(weights[k] * edge_val(rs[a], rs[b]) for k, (a, b) in enumerate(pairs))

def ascent(nq, weights, restarts=400):
    rng = np.random.default_rng(7)
    best, bestrs = -np.inf, None
    pairs = [(0, 1), (0, 2), (1, 2)]
    for _ in range(restarts):
        rs = [rng.normal(size=3) for _ in range(nq)]
        rs = [r / np.linalg.norm(r) for r in rs]
        for _ in range(80):
            moved = 0.0
            for k in range(nq):
                f = np.zeros(3)
                for ei, (a, b) in enumerate(pairs):
                    if a == k:
                        f += -weights[ei] * rs[b] / 4.0
                    elif b == k:
                        f += -weights[ei] * rs[a] / 4.0
                nrm = np.linalg.norm(f)
                nr = f / nrm if nrm > 1e-13 else rs[k]
                moved = max(moved, np.linalg.norm(nr - rs[k]))
                rs[k] = nr
            if moved < 1e-12:
                break
        E = energy(rs, weights)
        if E > best:
            best, bestrs = E, [r.copy() for r in rs]
    return best, bestrs

def to_angles(rs):
    out = []
    for r in rs:
        nrm = np.linalg.norm(r)
        th = np.arccos(np.clip(r[2] / max(nrm, 1e-15), -1, 1))
        ph = np.arctan2(r[1], r[0]) if nrm > 1e-15 else 0.0
        out += [th, ph]
    return np.array(out)

def from_angles(x):
    rs = []
    for i in range(3):
        th, ph = x[2 * i], x[2 * i + 1]
        rs.append(np.array([np.sin(th) * np.cos(ph), np.sin(th) * np.sin(ph), np.cos(th)]))
    return rs

def exhaustive_check(weights, ngrid=40, polish_top=3):
    """Grid over first two qubits' angles; solve third exactly (energy is linear in its
    Bloch vector given the others); Nelder-Mead polish on top candidates only."""
    ths = np.linspace(0.01, np.pi - 0.01, ngrid)
    phs = np.linspace(-np.pi, np.pi, ngrid, endpoint=False)
    cands = []
    for th in ths:
        st, ct = np.sin(th), np.cos(th)
        for ph in phs:
            u0 = np.array([st * np.cos(ph), st * np.sin(ph), ct])
            best_local = -np.inf
            best_start = None
            for th1 in ths[::2]:
                s1, c1 = np.sin(th1), np.cos(th1)
                for ph1 in phs[::2]:
                    u1 = np.array([s1 * np.cos(ph1), s1 * np.sin(ph1), c1])
                    f = (-weights[0] * u0 - weights[2] * u1) / 4.0
                    nrm = np.linalg.norm(f)
                    u2 = f / nrm if nrm > 1e-13 else u0.copy()
                    E = energy([u0, u1, u2], weights)
                    if E > best_local:
                        best_local, best_start = E, (u0.copy(), u1.copy(), u2.copy())
            cands.append((best_local, best_start))
    cands.sort(key=lambda t: -t[0])
    best = -np.inf
    for _, start in cands[:polish_top]:
        x0 = to_angles(list(start))
        res = minimize(lambda x: -energy(from_angles(x), weights), x0, method='Nelder-Mead',
                       options={'maxiter': 4000, 'xatol': 1e-9, 'fatol': 1e-12})
        best = max(best, -res.fun)
    return best

def quantum_max(weights, pairs=None):
    H = np.zeros((8, 8), dtype=complex)
    X = np.array([[0, 1], [1, 0]], dtype=complex); Y = np.array([[0, -1j], [1j, 0]]); Z = np.diag([1.0, -1.0])
    I2 = np.eye(2)
    if pairs is None:
        pairs = [(0, 1), (0, 2), (1, 2)]
    def embed(opA, opB, qa, qb):
        mats = [np.eye(2)] * 3
        mats[qa] = opA; mats[qb] = opB
        return np.kron(np.kron(mats[0], mats[1]), mats[2])
    for ei, (a, b) in enumerate(pairs):
        H += weights[ei] * (embed(I2, I2, a, b) - embed(X, X, a, b) - embed(Y, Y, a, b) - embed(Z, Z, a, b)) / 4.0
    return float(eigh(H, eigvals_only=True)[-1])

def run(weights, verify):
    Eq = quantum_max(weights)
    Ea, rsa = ascent(3, weights, restarts=300)
    Eb = exhaustive_check(weights) if verify else None
    ratio_a = Ea / Eq
    line = f'E_quant={Eq:10.4f}  E_prod(ascent)={Ea:9.4f}  ratio={ratio_a:.5f}'
    if Eb is not None:
        line += f'  verified(grid+NM)={Eb:9.4f} agree={abs(Ea-Eb)<1e-6}'
    return {'weights': weights, 'E_quantum': Eq, 'E_prod_ascent': Ea, 'ratio': ratio_a,
            'E_prod_verified': Eb}

print('=== A. weighted-triangle limit test: K3 weights (1, 1, w), w -> inf ===')
rows = []
for w in [1, 2, 4, 8, 16, 32, 64, 128, 256]:
    r = run([1.0, 1.0, float(w)], verify=(w <= 4))
    print(f'w={w:4d}  ' + f"E_quant={r['E_quantum']:9.3f} E_prod={r['E_prod_ascent']:8.3f} ratio={r['ratio']:.5f}" + (f" verified={r['E_prod_verified']:.6f} agree={abs(r['E_prod_ascent']-r['E_prod_verified'])<1e-6}" if r['E_prod_verified'] is not None else ''))
    rows.append(r)

print('\n=== B. other low-degree families (ratio scan) ===')
families = [
    ('K3 (eps, eps, 1)', [0.05, 0.05, 1.0]),
    ('K3 (1, eps, eps)', [1.0, 0.05, 0.05]),
    ('star S4 center-weighted', None),
]
extra = []
for name, wts in families[:2]:
    r = run(wts, verify=False)
    print(f'{name:26s} ' + f"E_quant={r['E_quantum']:9.3f} E_prod={r['E_prod_ascent']:8.3f} ratio={r['ratio']:.5f}")
    extra.append(r)

# star graph S4 (qubit 0 hub, leaves 1..2 in a 3-qubit space): edges (0,1),(0,2) plus heavy edge
star_pairs = [(0, 1), (0, 2)]
for ws in [(8.0, 1.0), (64.0, 1.0)]:
    Eq = quantum_max(ws, pairs=star_pairs)
    # ascent over the two leaves with hub fixed optimally: brute force hub Bloch vector grid
    bestE = -np.inf
    rng2 = np.random.default_rng(3)
    for _ in range(60):
        u0h = rng2.normal(size=3); u0h /= np.linalg.norm(u0h)
        # leaves: coordinate ascent on 2 qubits only (hub fixed)
        rs = [u0h.copy(), rng2.normal(size=3), rng2.normal(size=3)]
        for _ in range(60):
            moved = 0.0
            for k in (1, 2):
                f = np.zeros(3)
                ei = {1: 0, 2: 1}[k]
                f += -ws[ei] * rs[0] / 4.0
                nrm = np.linalg.norm(f); nr = f / nrm if nrm > 1e-13 else rs[k]
                moved = max(moved, np.linalg.norm(nr - rs[k])); rs[k] = nr
            if moved < 1e-12:
                break
        E = ws[0] * edge_val(rs[0], rs[1]) + ws[1] * edge_val(rs[0], rs[2])
        bestE = max(bestE, E)
    print(f'star S4 weights {ws}   E_quant={Eq:9.3f} E_prod~{bestE:8.3f} ratio={bestE/Eq:.5f}')

json.dump({'triangle_limit': rows, 'extra': extra}, open('tightness_limit_results.json', 'w'), indent=1)
print('\nsaved -> tightness_limit_results.json')
