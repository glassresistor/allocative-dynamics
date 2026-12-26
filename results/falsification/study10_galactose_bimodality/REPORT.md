# Study 10 — Galactose single-cell bimodality probe

**Run:** 2026-12-25 23:39 · **Reproduce:** `python3 falsification_studies/study10_galactose_bimodality.py`
**Data:** S1_dataset.xlsx 'Galactose only run', n=1341 cells, log(Gal1p-YFP intensity).

## Method A (GMM BIC + separation)
```json
{
  "bic_1": 85.1299300729226,
  "bic_2": 99.33203422857531,
  "delta_bic": -14.202104155652705,
  "means_log": [
    8.829287785787551,
    9.160117754149958
  ],
  "weights": [
    0.5238169100321732,
    0.4761830899678269
  ],
  "separation_sigma": 1.7863574025191529,
  "two_modes_A": false
}
```
## Method B (KDE mode count over frozen bandwidth grid)
```json
{
  "mode_counts_by_bandwidth": {
    "0.15": 1,
    "0.1828520481306713": 1,
    "0.22289914337054226": 1,
    "0.271717099279172": 1,
    "0.3312268541021437": 1,
    "0.4037700577897068": 1,
    "0.4922012136045827": 1,
    "0.6": 1
  },
  "middle_bandwidths_used": [
    0.22289914337054226,
    0.271717099279172,
    0.3312268541021437,
    0.4037700577897068
  ],
  "two_modes_B": false
}
```
## Pre-registered verdict
**V-BIM: UNIMODAL — no critical bimodality signature visible in this condition (weakens strong form of proposal 2; does NOT refute alpha-dependence, untestable here)**

## Honest scope
One condition/snapshot; cannot test alpha-dependence. Unimodal result = absence of the strong-form signature here, not refutation.
