# Minimal Formulation of the Scaling Core
### The whole nesting theory in three numbers per level and five checks

*Canonical short form promoted from `draft_scad_simplification_and_scale_extensions.md` §A (Dec 30, owner-approved). Model-level mathematics; no biological verdict weight attached. Reproduce: `python3 formal/scad_minimal_formulation.py`.*

---

## The three numbers per level

| Symbol | Meaning | Where measured/proven |
|:---:|:---|:---|
| α_n = τ_env,n/τ_loop,n | loop budget — cycles before the world moves | docs/17; P4 premise (α>1) |
| κ_n | conditioning of that level's evaluation landscape | Theorem I window; docs/17 Part 2 wall |
| m_i = s_i/r_i | per-level timescale mismatch (env ratio / loop ratio) | designated measurement (P3); Study-2 tolerance ±0.28 log under M1 |

## The five checks

| # | Check | Wall / theorem | Status |
|:---:|:---|:---|:---|
| C1 | α_n > 1 | W1 loop-stops | postulate P4; one external data point (docs/36) |
| C2 | \|log m_i\| < δ ∀i | timescale matching (P3 premise) | designated measurement; looser under M2 coarse-graining |
| C3 | κ_n < κ_crit(α₀, ε_floor), with q = ε_floor^(1/α₀): κ_crit = ((1−ξ)+q)/((1−ξ)−q) | W2 quality wall | proven + simulated (docs/17 Part 2) |
| C4 | ρ*^α₀ < ε_floor, ρ* = (1−ξ)(κ_n−1)/(κ_n+1) | convergence within budget | equivalent to C3 by construction |
| C5 | η < (2−ξ)/μ_max | self-map stability window | Theorem I (docs/07 §4) |

## One scalar unifies the walls

$$Q(\alpha,\kappa;\xi) = \begin{cases} 1 - \rho^{*\,\alpha} & \alpha > 1 \\ 0 & \alpha \le 1 \end{cases}, \qquad \rho^* = (1-\xi)\frac{\kappa-1}{\kappa+1}$$

Q is the fraction of self-model error eliminated within one environment-change window. **W1 ⟺ Q=0** (the loop does not run at all); **W2 ⟺ residual ρ*^α ≥ ε_floor** (quality below floor despite a healthy budget). Verified against docs/17 exactly: κ_crit table, T_adapt column, and all four critical-depth curves from α_n = α₀∏m_i — including the geometric case α₆₀ = 2.3×10⁻¹⁷⁷ (recomputed 2.26×10⁻¹⁷⁷).

## What this reduction does NOT cover

Theorem III's basin structure, N3/N6 trace dynamics, and U5's information bonus are separate modules; the minimal form covers only the scaling core (docs/07 §2–5 + docs/17). The basin itself is modeled at scale in `formal/scad_basin_at_scale.py` (draft doc §F): basins survive nesting while κ_n < κ_crit and empty exactly where W2 binds — including under multiplexing, where Approach E's M_max boundary marks basin death.

## Pointers

- Full exploration context: `draft_scad_simplification_and_scale_extensions.md`
- Notation ownership: docs/42 §2.9 · Scaling derivations: docs/07, docs/17 · Multiplexing (P6): docs/20 §2 + `formal/scad_multiplexing.py`
