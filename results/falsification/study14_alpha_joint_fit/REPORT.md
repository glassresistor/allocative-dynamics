# Study 14 — Joint parametric fit: CV(t_ind) vs alpha across ten depletion rates

**Source:** results/models/galactose_alpha.json (docs/36 artifacts; tau_loop=3.0 h frozen). **Reproduce:** `python3 falsification_studies/study14_alpha_joint_fit.py`

Pre-registration frozen in the script docstring. Re-analysis of committed data — no new biological evidence, sharpening only.

Sanity gate (lag plateau >= 0.8·tau_loop at T_dep>=4 h): **PASS**

## CV(alpha) model comparison (9 finite rates)

| model | params | SSE | AIC | rank |
| :-- | :-- | --: | --: | :--: |
| M1_powerlaw | [0.0897, 0.3388] | 0.00243 | -69.94 | 1 |
| M2_satexp | [0.0493, 0.1549, 0.7293] | 0.00222 | -68.77 | 2 |
| M0_constant | [0.1135] | 0.02125 | -52.44 | 3 |

## Secondary sanity model (median t_ind vs T_dep, linear)

params a0=7.43 h, b=0.541 (expect b~1, a0~tau_loop if lag is intrinsic); SSE=0.6271

## Frozen verdict outcome

- **V-J1_PARAMETRIC_SUPPORT** — {"status": "V-J1_PARAMETRIC_SUPPORT", "best_model": "M1_powerlaw", "delta_best_vs_M0": 17.50180747271181}
- Interpretation guardrail: V-J1 support means the variability-vs-alpha curve has functional form consistent with degradation as alpha shrinks; it does NOT establish the wall mechanism (docs/17) over alternatives — that remains WS-B/WS-C territory.
- Form ambiguity recorded per frozen mixed-outcome rule: M1 vs M2 differ by dAIC = 1.17 (< 2) — both decreasing forms fit equally well; the data do not select between power-law and saturating-exponential variability growth, so neither is cited as THE functional form.
- Secondary sanity note: linear fit gives b = 0.54, NOT ~1 — median t_ind grows sublinearly with T_dep even though the lag metric itself plateaus near tau_loop (gate PASS). Consistent reading: lag is intrinsic while onset interacts with growth-phase dynamics; docs/36's 'lag intrinsic' claim stands for the lag metric, not for raw induction timing.
