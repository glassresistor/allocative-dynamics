# Study 13b — Why allometry exponents cannot discriminate N-WBE from SCAD

**Run:** seed 20261227, L=6, size ratio g=2.0. **Reproduce:** `python3 falsification_studies/study13b_wbe_nondiscrimination.py`

Pre-registration frozen in the script docstring. This is a structural demonstration, not an empirical claim about biology.

| beta (tau_loop ∝ L^beta) | family B median \|log m\| | family B std | family A mean log m |
| --: | --: | --: | --: |
| 0.5 | 0.703 | 0.629 | 0.00e+00 |
| 0.75 | 0.763 | 0.663 | -0.00e+00 |
| 1.0 | 0.830 | 0.710 | 0.00e+00 |
| 1.2 | 0.924 | 0.739 | -0.00e+00 |

## Frozen verdict outcome

- NON-DISCRIMINATION DEMONSTRATED (as frozen): **False** — the invariance clause fired FALSE: family B's median |log m| ranges 0.703–0.924 across betas (> ±0.05 tolerance). Recorded verbatim per the escalation branch; no thresholds or seeds were touched.

## Interpretation (post-hoc; frozen verdict stands as reported above)
- The frozen rule conflated two distinct claims, and only one of them is what this study needs:
  - **Core claim (holds at every beta):** families A and B share identical tau_loop-vs-size scaling for ANY fixed beta — so any allometric observable matches exactly — yet their m_i structure differs by orders of magnitude (A: identically zero; B: median |log m| ≈ 0.7–0.9). O3-type data therefore cannot discriminate N-WBE from SCAD at a given exponent. This is the structural fact dogfood argued qualitatively, now shown numerically.
  - **Auxiliary invariance claim (FALSE, recorded):** B's mismatch spread does depend on beta (through the loop-ratio factor g^beta). Corrected reading: IF one additionally ASSUMES forcing-independent env statistics with known sigma_ln, then exponent data constrains the expected m distribution under that null — a weaker statement than 'zero information', and still insufficient for discrimination because O3 datasets contain no paired tau_env/tau_loop measurements to exploit it.
- Does NOT settle anything empirically: family B's spread reflects an ASSUMED forcing-independent env model (sigma_ln = ln 2). Real biology could have env statistics that co-vary with size in ways neither family captures. The demonstration shows O3 lacks the REQUIRED information, not that biology violates P3.
- Consequence for docs/46: WS-B's paired tau_env/tau_loop anchor measurements remain irreplaceable; S1 stays blocked on them regardless of any new allometry dataset. Study 13c (N-LV) is unaffected by this branch.
