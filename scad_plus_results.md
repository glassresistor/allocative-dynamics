# SCAD+ Information-Theoretic Results

Params: \u03bb=0.0. Deterministic (seed 42). Generalizes the proven U5 bonus.
Reproduce: `python3 formal/scad_plus_info.py`. Figure: `scad_plus_info.png`.

## C1 — recovers U5 in the ideal limit
- U5 (proven) = **0.247348** nats/cycle; SCAD+ R(alpha=60,kappa=1,noiseless) = **0.247348**
- relative error = 0.00e+00  -> SCAD+ reduces to U5 when the estimate is perfect & noiseless.

## C2 — loop-stops wall = channel closure
- hard threshold at alpha=1: R(alpha=5)=0.1150 above the wall, R(alpha=0.99)=0.0000 below (zero completed cycles -> frozen).

## C3 — quality wall = rate decay in kappa
- R strictly decreasing in kappa (fixed alpha): **True**.
- docs-17 $\kappa_{crit}$(eps_floor=0.1,alpha=5.0) = **4.419**; R-based max tolerable kappa for R>=R(crit) = **4.419** (matches).
- The quality wall is a finite condition-number bound on the achievable information rate.

## C4 — information-preserving nesting
- alpha invariant & kappa const: R identical at all depths (spread 0.00e+00).
- alpha invariant but kappa grows: R decays with depth -> the quality wall appears as information loss.
- Nesting preserves the sustainable rate iff alpha is invariant AND kappa bounded (info statement of U3/U3').
