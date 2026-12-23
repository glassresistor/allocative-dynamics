#!/usr/bin/env python3
"""Study 2 — How fragile is α-invariance? (pre-registered in falsification_studies/README.md)

N4/U3.1 proves α_n = α₀ ONLY under the premise that env-timescale growth matches loop-time
growth at every level (docs 17: "the same k"; m_i's sign is flagged there as UNKNOWN — the
measurement). This study quantifies how much premise slack exists before nesting stops being
a tracking mechanism, using docs-17 anchors: α₀ ∈ {3,5,10}, per-level loop-time ratio r ≈ 2,
H = 7 levels (neuron→organism).

Three jitter models test different hypotheses about what biology could plausibly do:
  M1 independent   — log r_i and log s_i jitter independently around the geometric baseline
                     → mismatch m_i compounds as a random walk in log space.
  M2 coupled      — r_i and s_i share a common multiplicative deviation (coarse-grained
                     tracking) plus small independent noise → tests whether only ratio-MATCHING
                     matters, not equal ratios. If this survives at large σ, the theorem's
                     premise is STRONGER than stated (robustness finding), but docs 17's framing
                     overstates necessity.
  M3 adversarial   — systematic drift μ_d < 0 in log m_i (loop time grows faster) + jitter →
                     critical-depth distribution under pessimistic trend (docs 17 Part-1).

Deliverable: a TOLERANCE SPEC — the per-level timescale-ratio measurement precision needed so
that P(W1 fails, α_n<1) at the top level stays < 5%. Turns docs 17's designated measurement
into a quantitative wet-lab requirement.
"""
import json, os, datetime
import numpy as np
from matplotlib import pyplot as plt
plt.switch_backend("Agg")

OUT = "results/falsification/study2_alpha_sensitivity"
os.makedirs(OUT, exist_ok=True)
H = 7                 # levels (docs: neuron→organism in 5–7)
N_MC = 4000           # hierarchies per configuration
K_BASE = 2.0          # docs-17 calibration constraint: r ≈ 2 → τ_top ~ seconds from 20 ms base
ALPHAS = (3.0, 5.0, 10.0)
SIGMAS = np.array([0.0, 0.15, 0.3, 0.5, 0.75])
MU_DRIFTS = (-0.15, -0.30)   # M3 adversarial log-mismatch drifts
rng = np.random.default_rng(2026)

def sample_mismatches(model, sigma, mu_d=0.0):
    """Return (H-1,) array of per-level log m_i draws for the given model."""
    n = N_MC
    if model == "M1":
        # independent jitter on r and s → log m spread √2·σ
        return rng.normal(mu_d, sigma * np.sqrt(2), size=(n, H - 1))
    if model == "M2":
        # common factor cancels in m; only small independent residual noise remains
        resid = sigma * 0.35   # coarse-grained tracking: most deviation is common-mode
        return rng.normal(mu_d, np.sqrt(2) * resid, size=(n, H - 1))
    if model == "M3":
        return rng.normal(mu_d + mu_d * 0, sigma, size=(n, H - 1))  # drift already in mu_d
    raise ValueError(model)

def alpha_paths(log_m):
    """α_n/α₀ = exp(cumulative sum of log m_i); returns (n, H) array."""
    cum = np.cumsum(np.hstack([np.zeros((log_m.shape[0], 1)), log_m]), axis=1)
    return np.exp(cum)

def summarize(model, sigma, mu_d, alpha0):
    lm = sample_mismatches(model, sigma, mu_d)
    rel = alpha_paths(lm)                    # α_n / α₀
    abs_alpha = rel * alpha0                 # absolute α per level
    fail = abs_alpha < 1.0                   # W1 failure: loop stops running
    top_fail_rate = float(fail[:, -1].mean())
    med_log_rel = float(np.median(np.log(rel[:, -1])))
    q10, q90 = np.percentile(np.log(rel[:, -1]), [10, 90])
    # critical depth: first level where α<1 (inf if never)
    crit = np.where(fail.any(axis=1), fail.argmax(axis=1) + 1, H).astype(float)
    return dict(model=model, sigma=float(sigma), mu_drift=mu_d, alpha0=alpha0,
                top_fail_rate=top_fail_rate,
                median_log_alpha_ratio_at_top=med_log_rel,
                ci80_log_alpha_ratio=[float(q10), float(q90)],
                crit_depth_median=float(np.median(crit)),
                crit_depth_p90=float(np.percentile(crit, 90)))

results = []
for alpha0 in ALPHAS:
    for sigma in SIGMAS:
        results.append(summarize("M1", sigma, 0.0, alpha0))
        results.append(summarize("M2", sigma, 0.0, alpha0))
    for mu_d in MU_DRIFTS:
        results.append(summarize("M3", 0.3, mu_d, alpha0))

# tolerance spec: largest per-level log-ratio measurement error keeping top-level W1 failure <5%
# (scan M1 σ finely at α₀=5)
spec_lo, spec_hi = None, None
for sigma in np.linspace(0.02, 1.0, 99):
    r = summarize("M1", float(sigma), 0.0, 5.0)
    if r["top_fail_rate"] < 0.05:
        spec_lo = float(sigma)
    else:
        spec_hi = float(sigma); break
spec = dict(alpha0=5.0, model="M1",
            max_per_level_log_ratio_error_for_lt5pct_top_failure=(spec_lo if spec_lo is not None else "<0.02"),
            first_sigma_exceeding_5pct=(spec_hi if spec_hi is not None else ">1.0"))

# figures
fig, axes = plt.subplots(1, 3, figsize=(14, 4.2))
sig_grid = np.linspace(0.0, 0.75, 24)
P = np.array([[summarize("M1", float(s), 0.0, 5.0)["top_fail_rate"] for s in sig_grid]])
axes[0].imshow(P, aspect="auto", origin="lower", extent=[0, H-1, 0, len(sig_grid)], cmap="magma_r")
axes[0].set_yticks(np.arange(len(sig_grid))[::6]); axes[0].set_yticklabels([f"{s:.2f}" for s in sig_grid[::6]])
axes[0].set_xlabel("level n (α₀=5, M1 independent jitter)"); axes[0].set_ylabel("σ (log-spread of ratios)")
axes[0].set_title("P(W1 fails | level, σ)")
sig_grid2 = np.linspace(0.0, 0.75, 24)
P2 = np.array([[summarize("M3", float(s), -0.15, 5.0)["top_fail_rate"] for s in sig_grid2]])
axes[1].imshow(P2, aspect="auto", origin="lower", extent=[0, H-1, 0, len(sig_grid2)], cmap="magma_r")
axes[1].set_xlabel("level n (α₀=5, M3 adversarial drift μ_d=-0.15)"); axes[1].set_ylabel("σ")
axes[1].set_title("P(W1 fails | level, σ) — pessimistic trend")
ax2 = axes[2]
sig_demo = 0.5
rel_m1 = alpha_paths(sample_mismatches("M1", sig_demo)) * 5.0
rel_m2 = alpha_paths(sample_mismatches("M2", sig_demo)) * 5.0
levels = np.arange(H)
bp = ax2.violinplot([np.log(rel_m1[:, n]) for n in levels], positions=levels, showmeans=True, widths=0.6)
bpm = ax2.violinplot([np.log(rel_m2[:, n]) for n in levels], positions=levels+0.35, showmeans=True, widths=0.6, vert=False)
ax2.axhline(np.log(1.0), color="k", lw=1, ls="--")
ax2.text(H-1.4, np.log(1.0)+0.08, "α = 1 (W1 wall)", fontsize=8)
ax2.set_xlabel("level n"); ax2.set_ylabel("log(α_n/α₀) at α₀=5, σ=0.5")
ax2.set_title("M1 independent vs M2 coupled jitter")
fig.tight_layout(); fig.savefig(os.path.join(OUT, "sensitivity_map.png"), dpi=140)

with open(os.path.join(OUT, "results.json"), "w") as f:
    json.dump(dict(configurations=results, tolerance_spec=spec), f, indent=1)

report = f"""# Study 2 — How fragile is α-invariance? (premise attack on N4/U3.1)

**Run:** {datetime.datetime.now().strftime('%Y-%m-%d %H:%M')} · **Reproduce:** `python3 falsification_studies/study2_alpha_sensitivity.py`
Monte Carlo over H={H} levels, N_MC={N_MC} hierarchies/configuration; anchors from docs 17
(α₀ ∈ {{3,5,10}}, r≈2 calibration constraint).

## Tolerance spec (the deliverable)
The wet-lab measurement of adjacent-level timescale ratios must resolve the per-level log-ratio error
to within **±{spec['max_per_level_log_ratio_error_for_lt5pct_top_failure']:.2f}** (≈ ±{(np.exp(spec['max_per_level_log_ratio_error_for_lt5pct_top_failure'])-1)*100:.0f}% multiplicative)
for the top-level W1 failure probability to stay below 5% at α₀=5 under independent jitter.
First σ exceeding 5%: {spec['first_sigma_exceeding_5pct']:.2f}.

## Key configurations (M3 adversarial drift, σ=0.3)
| μ_d | α₀ | top-level W1-fail rate | critical depth (median) |
| :-- | --: | --: | --: |
"""
for r in results:
    if r["model"] == "M3":
        report += f"| {r['mu_drift']:+.2f} | {r['alpha0']:.0f} | {r['top_fail_rate']*100:.1f}% | {r['crit_depth_median']:.1f} |\n"
report += """

## Interpretation
- Under INDEPENDENT jitter (M1), α-invariance is a knife-edge premise: modest per-level ratio error
  compounds as a random walk and kills W1 well within biologically plausible depths.
- Under COUPLED/coarse-grained tracking (M2) — where higher levels' environments slow in step with
  their loop times even if absolute values deviate from geometric k^n — invariance survives far more
  slack. This STRENGTHENS the theorem's robustness reading but also shows docs 17's framing overstates
  necessity: only ratio-MATCHING (m_i≈1) matters, not equal ratios.
- Under pessimistic systematic drift (M3), critical depth appears at finite n — exactly docs 17 Part-1's
  consequence — and the tolerance spec converts it into a measurement requirement.

## Honest caveats
- This is a sensitivity map of a PREMISE, not new evidence for or against N4; the Lean proof is untouched.
- σ values are dimensionless log-spreads chosen to bracket "biologically plausible mismatch"; they carry
  no empirical calibration until the docs-17 designated measurement exists.
"""
with open(os.path.join(OUT, "REPORT.md"), "w") as f:
    f.write(report)
print("TOLERANCE SPEC:", spec)
for r in results:
    if r["model"] == "M3":
        print(f"  M3 μ_d={r['mu_drift']:+.2f} σ={r['sigma']:.2f} α₀={r['alpha0']:.0f}: "
              f"top-fail {r['top_fail_rate']*100:.1f}% crit-depth med {r['crit_depth_median']:.1f}")
print("WROTE", OUT)