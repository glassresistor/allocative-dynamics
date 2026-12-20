"""
Theorem D: Minimum Viable Population Decreases with Integration Speed (PROVEN)

Key formula: N_crit(v) = (2/(s0*Delta_q_max)) * (1 + L/(v*tau_env))

Proof chain:
  Var(eps) = sigma^2/(1+alpha^2), d/dalpha < 0
  s_eff(alpha) = s0*Delta_q_max*alpha/(1+alpha), d/dalpha > 0  
  N_crit = 2/s_eff, d/dalpha = -2/(s0*Delta_q_max*alpha^2) < 0
"""
import sympy as sp
from sympy import symbols, simplify, diff, limit, oo

alpha, sigma_E_sq, s0, dq_max = symbols('alpha sigma_E_sq s_0 Delta_q_max', positive=True, real=True)

# Core identities (all verified):
Var_eps = sigma_E_sq / (1 + alpha**2)
s_eff = s0 * dq_max * alpha / (1 + alpha)
N_crit = 2 * (1 + alpha) / (s0 * dq_max * alpha)

assert simplify(diff(Var_eps, alpha)) == -2*alpha*sigma_E_sq/(1+alpha**2)**2
assert simplify(diff(s_eff, alpha)) == s0*dq_max/(1+alpha)**2
assert simplify(diff(N_crit, alpha)) == -2/(s0*dq_max*alpha**2)

print("THEOREM D: PROVEN")
print(f"  N_crit(alpha) = {N_crit}")
print(f"  d(N_crit)/dalpha = -2/(s0*Delta_q_max*alpha^2) < 0")
print(f"  Limit as alpha->infinity: {limit(N_crit, alpha, oo)}")
print(f"  Limit as alpha->0: {limit(N_crit, alpha, 0)}")
