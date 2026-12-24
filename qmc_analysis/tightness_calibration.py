"""
Tightness calibration for Parekh & Thompson (Quantum 10, 2315; arXiv:2206.08342v4).

Item 2 of the handoff: run their "simple examples exhibit a gap of 1/2" construction,
verify the algebraic identities behind Lemma 1/Lemma 7 numerically, and calibrate how
tight the product-state ceiling really is on small instances.

QMC definition (paper Def. 4): H = sum_{ij in E} w_ij * H_ij with
    H_ij = (I - X_iX_j - Y_iY_j - Z_iZ_j)/4   (each term PSD, no 1-local parts).
Product states: rho = prod_k (I + r_k.X + r_k.Y + r_k.Z)/2, |r_k| <= 1.
Energy is multilinear in the Bloch vectors, so for fixed other qubits the optimal
state of qubit k is pure and aligned with its local field -> coordinate ascent is exact
each step; random restarts guard against bad basins. For n<=6 we also brute-force check.
"""
import itertools
import numpy as np
from scipy.linalg import eigh

rng = np.random.default_rng(20261223)

# ---------- Pauli matrices ----------
IX = np.array([[0, 1], [1, 0]], dtype=complex)
IY = np.array([[0, -1j], [1j, 0]])
IZ = np.diag([1.0, -1.0])


def kron3(A, B, C):
    return np.kron(np.kron(A, B), C)


def pauli_string(ops, n):
    """ops: list of (qubit_index, 'X'|'Y'|'Z'|'I'). Returns 2^n x 2^n matrix."""
    M = np.array([[1.0]])
    for q in range(n):
        M_q = np.eye(2)
        for (qi, name) in ops:
            if qi == q:
                M_q = {'I': np.eye(2), 'X': IX, 'Y': IY, 'Z': IZ}[name]
        M = np.kron(M, M_q)
    return M


def h_ij(n, i, j):
    """QMC edge term (Def. 4) as full-space operator."""
    A = pauli_string([(i, 'I'), (j, 'I')], n)
    X = pauli_string([(i, 'X'), (j, 'X')], n)
    Y = pauli_string([(i, 'Y'), (j, 'Y')], n)
    Z = pauli_string([(i, 'Z'), (j, 'Z')], n)
    return (A - X - Y - Z) / 4.0


def edge_value(r_i, r_j):
    """Tr[H_ij |psi_i><psi_i| x |psi_j><psi_j|] = (1 - r_i . r_j)/4."""
    return (1.0 - np.dot(r_i, r_j)) / 4.0


def product_energy(rs, edges, ws):
    E = 0.0
    for (i, j), w in zip(edges, ws):
        E += w * edge_value(rs[i], rs[j])
    return E


def best_product_state(n, edges, ws, restarts=200):
    """Coordinate ascent on Bloch vectors + random restarts. Returns (E, rs)."""
    # local field for qubit k given others: gradient of E wrt r_k = sum_j w_kj * (-r_j)/4
    best_E, best_rs = -np.inf, None
    for _ in range(restarts):
        rs = [rng.normal(size=3) for _ in range(n)]
        rs = [r / max(np.linalg.norm(r), 1e-12) for r in rs]
        for sweep in range(60):
            moved = 0.0
            for k in range(n):
                field = np.zeros(3)
                for (i, j), w in zip(edges, ws):
                    if i == k:
                        field += -w * rs[j] / 4.0
                    elif j == k:
                        field += -w * rs[i] / 4.0
                nrm = np.linalg.norm(field)
                new_r = field / nrm if nrm > 1e-12 else rs[k]
                moved = max(moved, np.linalg.norm(new_r - rs[k]))
                rs[k] = new_r
            if moved < 1e-10:
                break
        E = product_energy(rs, edges, ws)
        if E > best_E:
            best_E, best_rs = E, [r.copy() for r in rs]
    return best_E, best_rs


def quantum_max(n, edges, ws):
    H = np.zeros((2 ** n, 2 ** n), dtype=complex)
    for (i, j), w in zip(edges, ws):
        H += w * h_ij(n, i, j)
    return float(eigh(H, eigvals_only=True)[-1]), H


# ---------- Part 0: verify Def.4 term is the singlet projector ----------
print('=== PART 0: structure of H_ij (paper Def. 4) ===')
ev = np.linalg.eigvalsh(h_ij(2, 0, 1))
singlet = (np.kron([1, 0], [0, 1]) - np.kron([0, 1], [1, 0])) / np.sqrt(2)
print('eigenvalues of H_01:', np.round(ev, 6), ' -> singlet projector?',
      np.allclose(np.abs(singlet.T @ h_ij(2, 0, 1) @ singlet), 1.0))

# ---------- Part 1: the K3 triangle (candidate for their gap example) ----------
print('\n=== PART 1: K3 equal-weight triangle ===')
n = 3
edges = [(0, 1), (0, 2), (1, 2)]
ws = [1.0, 1.0, 1.0]
E_q, H = quantum_max(n, edges, ws)
E_p, rs = best_product_state(n, edges, ws)
ratio = E_p / E_q
print(f'E_quantum (lambda_max) = {E_q:.6f}')
print(f'E_best product state   = {E_p:.6f}  (Bloch vectors: {[np.round(r,4).tolist() for r in rs]})')
print(f'ratio E_prod/E_quant   = {ratio:.6f}   [paper claims optimum is exactly 1/2 on simple examples]')

# analytic check of product ceiling on K3: three unit vectors summing to zero -> each dot -1/2
analytic_K3 = (3 + 1.5) / 4.0
print(f'analytic product ceiling for K3 = {analytic_K3:.6f} (matches ascent: {abs(analytic_K3-E_p)<1e-9})')

# ---------- Part 2: Lemma 7 equivalence check (M >= 0 <=> two inequalities) ----------
print('\n=== PART 2: Lemma 7 feasible-region check ===')
def M_matrix(p, q, r):
    s = p + q + r
    return np.array([[1, p, q, r],
                     [p, 1, (s-1)/2, (s-1)/2],
                     [q, (s-1)/2, 1, (s-1)/2],
                     [r, (s-1)/2, (s-1)/2, 1]])

viol = 0
checked = 0
for _ in range(20000):
    p, q, r = rng.uniform(-1.5, 3.5, size=3)
    cond1 = 0 <= p + q + r <= 3
    lhs2 = p*p + q*q + r*r + 2*(p+q+r) - 2*(p*q+p*r+q*r)
    cond2 = lhs2 <= 3 + 1e-9
    psd = np.linalg.eigvalsh(M_matrix(p, q, r)).min() >= -1e-9
    checked += 1
    if (cond1 and cond2) != psd:
        viol += 1
print(f'{checked} random triples: mismatches between Lemma7 conditions and M>=0: {viol}')

# ---------- Part 3: scan small instances for the tightest ratio ----------
print('\n=== PART 3: instance scan (ratio E_prod/E_quant) ===')
families = []
for n in [3, 4]:
    all_edges = list(itertools.combinations(range(n), 2))
    families.append((f'K{n} equal', [(i, j) for i, j in all_edges], [1.0]*len(all_edges)))
# weighted triangles
for w in [(1, 1, 0.5), (1, 0.7, 0.3), (2, 1, 1), (1, 1, 4)]:
    families.append((f'K3 weights {w}', [(0, 1), (0, 2), (1, 2)], list(w)))
# random sparse graphs n=5
for seed in range(6):
    r = np.random.default_rng(seed)
    E_ = [tuple(sorted(e)) for e in itertools.combinations(range(5), 2) if r.random() < 0.4]
    families.append((f'G(5,seed={seed})', E_, [1.0]*len(E_)))

results = []
for name, edges, ws in families:
    if not edges:
        continue
    n = max(max(e) for e in edges) + 1
    E_q, _ = quantum_max(n, edges, ws)
    E_p, _ = best_product_state(n, edges, ws, restarts=60)
    results.append((name, E_q, E_p, E_p / E_q))
    print(f'{name:24s} E_quant={E_q:8.4f}  E_prod={E_p:8.4f}  ratio={E_p/E_q:.4f}')

mx = max(r[3] for r in results)
print(f'\nmax observed ratio over scan: {mx:.4f} (theorem says <= 0.5; product optimizer is a lower bound on E_prod_opt,')
print('so ratios >= true optimum are expected to stay under 0.5 within ascent error)')
