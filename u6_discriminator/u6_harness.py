"""U6 discriminator harness — Lane A (docs/28 §1.3).

Pre-registered constants, copied verbatim from frozen sources:
  formal/unit_hierarchy_verification.py:96-103 (§2) and :307-310 (§7)
  docs/03_academic_theory.md:80 (U6.1 ratio definition)

Determinism: pure closed-form evaluation — no stochastic elements, so
default_rng(42) is reserved but unused (HANDOFF §3.2). Golden-hash convention
copied from dinov2_exploration/flat_vs_body_sim.py:113-117.

SCOPE LABEL (honest scope per HANDOFF §3.3): this harness reproduces the two
models' predictions on published parameters and checks them against the
documented ≈6× / ≈1× values. It does NOT show measured adaptation speed in
cells; the docs/28 §2 decision rule applies only to an external measurement.
"""
import json, hashlib, math
from pathlib import Path

# ---- frozen constants (file:line citations above) ----
T_S = 1e-12            # s        (unit_hierarchy_verification.py:96)
GAMMA_CRIT_COMP = 1e11 # s^-1     (:103, v_g*sqrt(N)/L with :100-102)
N_VAL = 100
GAMMA_1 = 5e10         # s^-1 T1, below both thresholds (§7 ~:309)
GAMMA_2 = 5e11         # s^-1 T2, above comp threshold, below samp (§7 ~:310)

# documented reference values (UNIT_HIERARCHY_PROOFS.md Theorem IV; AUDIT_LEDGER:61)
DOC_SAMP_AT_T2 = math.exp(-0.5) * math.sqrt(N_VAL)  # ≈ 6.065
DOC_COMP_AT_T2 = 1.0
TOL_REL = 0.01

def adv_sampling(gamma):
    return math.exp(-gamma * T_S) * math.sqrt(N_VAL)

def adv_computation(gamma):
    return math.sqrt(N_VAL) if gamma < GAMMA_CRIT_COMP else 1.0

def golden_hash(results: dict) -> str:
    h = hashlib.sha256()
    for k in sorted(results):
        v = results[k]
        s = f"{k}:{v:.12f}" if isinstance(v, float) else f"{k}:{v}"
        h.update(s.encode())
    return h.hexdigest()[:32]

def run():
    a_samp_1 = adv_sampling(GAMMA_1)
    a_samp_2 = adv_sampling(GAMMA_2)
    a_comp_1 = adv_computation(GAMMA_1)
    a_comp_2 = adv_computation(GAMMA_2)
    R = a_samp_2 / a_comp_2  # docs/03:80 — ratio of model predictions at T2

    checks = {
        "T1_below_both_thresholds": GAMMA_1 < min(GAMMA_CRIT_COMP, 1.0 / T_S),
        "T2_above_comp_below_samp": GAMMA_CRIT_COMP <= GAMMA_2 < 1.0 / T_S,
        "samp_T2_matches_documented": abs(a_samp_2 - DOC_SAMP_AT_T2) <= TOL_REL * DOC_SAMP_AT_T2,
        "comp_T2_is_exactly_one": a_comp_2 == DOC_COMP_AT_T2,
        "ratio_approx_6x_per_docs03": R >= 4.0,  # docs/28 §2 'Supports' band boundary
    }
    return {
        "gamma_1_s^-1": GAMMA_1, "gamma_2_s^-1": GAMMA_2,
        "t_sample_s": T_S, "gamma_crit_comp_s^-1": GAMMA_CRIT_COMP,
        "adv_sampling_T1": a_samp_1, "adv_sampling_T2": a_samp_2,
        "adv_computation_T1": a_comp_1, "adv_computation_T2": a_comp_2,
        "R_ratio_at_T2": R,
        "checks": checks,
        "reproduction_pass": all(checks.values()),
    }

if __name__ == "__main__":
    out_dir = Path(__file__).parent
    r1, r2 = run(), run()
    h1, h2 = golden_hash(r1), golden_hash(r2)
    assert h1 == h2, "determinism check failed"
    payload = dict(results=r1, golden_hash=h1,
                   determinism_check="run twice, hashes equal",
                   scope_label="Model-prediction reproduction on published parameters only; no cellular measurement. Decision rule (docs/28 §2) awaits external data.")
    (out_dir / "results.json").write_text(json.dumps(payload, indent=2))
    print(f"R(T2) = {r1['R_ratio_at_T2']:.4f}  (documented ≈6.07)")
    print("checks:", json.dumps(r1["checks"], indent=None))
    print("reproduction_pass:", r1["reproduction_pass"])
    print(f"golden_hash: {h1}")
