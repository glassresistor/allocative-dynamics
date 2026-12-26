# S1-S4 Simulation Results — variable-k / variable-κ walls

Params: λ=0.0, α₀=5.0, ε_floor=0.1. Deterministic (seed 42).
Reproduce: `python3 formal/s1_s4_hierarchy_sim.py`. Figure: `results/models/s1_s4_hierarchy_sim.png`.

## S1 — critical depth (real tracking dynamics)
| m | n_crit closed-form | n_diverge measured (>10× baseline) | agree within width? |
| 0.95 | 31.4 | 32 | PASS |
| 0.90 | 15.3 | 16 | PASS |
| 0.85 | 9.9 | 10 | PASS |
| 0.80 | 7.2 | 8 | PASS |
| 0.70 | 4.5 | 5 | PASS |

## S2 — quality wall (simulated vs analytic residual)
- κ_crit(α₀=5.0, ε_floor=0.1) = **4.419**
- max relative deviation sim-vs-analytic residual = **0.0000** (<15%: integer-step discretization)
- measured wall (residual>ε_floor) at κ = **4.424** vs closed-form 4.419

## S3 — fastest-first degradation
- κ=6.0 constant; α₀ by level = [2.0, 4.5, 7.0, 9.5, 12.0, 14.5, 17.0, 19.5]
- residual strictly decreases with depth: **True** → fastest (smallest-α₀) levels fail first

## S4 — relief mechanism (gain normalization)
- raw κ=50.0: residual(no relief) = **0.819** (over wall)
- κ_eff(g)=1+(κ_raw−1)(1−g) [g=0 raw, g=1 fully compressed]; first g with residual≤ε_floor = **0.935** (κ_eff=4.18<κ_crit=4.42)
- PASS: bounding effective κ below κ_crit recedes the wall (relief mechanism 1, in silico)
