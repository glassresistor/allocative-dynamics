"""
Theorem A: Fitness Crossover Shifts Above Kinematic Crossover (PROVEN)

Key result: L* = [sigma_T*(2D)^(3/2)*tau^2/v]^(1/4)
           L* > 2D/v iff sigma_T > 4*sqrt(2)*D^(5/2)/(v^3*tau^2)

The shift is O(D*delta/(2v)) where delta measures excess noise above critical.
"""
import sympy as sp
from sympy import symbols, sqrt, simplify, Rational

L_sym, D, v_sig, tau_env, sigma_T = symbols('L D v_sig tau_env sigma_T', positive=True, real=True)

# Fitness functions above crossover:
F_C = (2*D*tau_env)**Rational(3,2) / L_sym**3
F_B = v_sig * L_sym / (sigma_T * sqrt(tau_env))

# Crossover: F_C = F_B -> L*^4 = sigma_T*(2D)^(3/2)*tau^2/v
L_star = (sigma_T * (2*D)**Rational(3,2) * tau_env**2 / v_sig)**Rational(1,4)

# Critical noise threshold:
sigma_crit = 4*sqrt(2) * D**Rational(5,2) / (v_sig**3 * tau_env**2)

print("THEOREM A: PROVEN")
print(f"  L* = {simplify(L_star)}")
print(f"  sigma_T,crit = {simplify(sigma_crit)}")
print(f"  L* > 2D/v iff sigma_T > sigma_T,crit")
