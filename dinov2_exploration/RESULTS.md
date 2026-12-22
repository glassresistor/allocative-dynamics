# DINOv2 exploration — first results (Prediction 2 operationalization)

Run: 5.94 s · determinism check passed: **True** · 60 seeds/condition

| sigma_body | G* (gap floor) | gen_index | track_err | nov_spread |
|---|---|---|---|---|
| 0.0 | 0.0361 ± 0.0157 | 0.0000 ± 0.0000 | 0.432 ± 0.063 | 1.253 ± 0.053 |
| 0.1 | 0.1590 ± 0.0114 | 0.2092 ± 0.0183 | 0.480 ± 0.062 | 1.391 ± 0.001 |
| 0.2 | 0.2310 ± 0.0065 | 0.3066 ± 0.0236 | 0.570 ± 0.058 | 1.385 ± 0.002 |
| 0.35 | 0.2559 ± 0.0053 | 0.3583 ± 0.0243 | 0.753 ± 0.055 | 1.377 ± 0.003 |
| 0.5 | 0.2676 ± 0.0055 | 0.4084 ± 0.0243 | 0.971 ± 0.054 | 1.372 ± 0.004 |

**Signature checks (pre-registered in doc 25 §4):**
- monotone G* dose-response: **True**; monotone generativity index: **True**
- flat baseline G*: 0.0361 (expected ≈0 — 'generatively dead')
- max tracking-error ratio vs flat baseline: 2.25× (maintenance preserved if modest)

**Honest scope:** toy proxy for the *structure* of Prediction 2 — not a measurement of DINOv2 or any trained model.
Metrics are functional per registry rule M-1. Core work frozen; this layer is additive (doc 25 §3.4).
