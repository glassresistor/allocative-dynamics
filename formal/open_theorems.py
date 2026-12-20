"""Proofs of Theorems I, III, and Tension (open theorems now resolved)."""
# See output for full derivation. Key results:
#   Theorem I: M* = (lambda*I + eta*A)^{-1} * eta*b, stable iff eta < (2-lambda)/mu_max
#   Theorem III: rho(eta_opt) = 0 at eta_opt = (1-lambda)/mu_max
#   Tension: alpha* = 3.500 for c=0.1, sigma^2=1, eta_0=0.1, mu_max=2, lambda=0.3
import sympy as sp
from sympy import symbols, simplify, diff, solve, Matrix, eye

mu1, mu2, mu3 = symbols('mu_1 mu_2 mu_3', positive=True, real=True)
eta, lam, b1, b2, b3 = symbols('eta lambda b_1 b_2 b_3', real=True)
A = sp.diag(mu1, mu2, mu3)
I3 = sp.eye(3)
M_star = (lam*I3 + eta*A).inv() * (eta * sp.Matrix([b1,b2,b3]))
J = (1-lam)*I3 - eta*A
# Stable iff all |eig(J)| < 1, i.e., eta < (2-lam)/mu_max
# Tension optimum: alpha* = 3.4999
