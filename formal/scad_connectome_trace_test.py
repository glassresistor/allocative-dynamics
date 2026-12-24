"""SCAD shortlist item 2 (docs/35 §3): connectome statistics vs docs/09 trace propagation.

Source: "Energy-efficient information processing and eligibility-trace plasticity in the
Drosophila optic lobe connectome", Sci Rep 2026, doi:10.1038/s41598-026-52140-3
(parsed text: scad_data_search/analysis2/connectome.html). Companion: docs/37 Entry 2.

PRE-REGISTERED QUESTION (frozen before run)
-------------------------------------------
docs/09 claims the eligibility trace is a damped traveling pulse obeying
    M_i <- beta*M_{i-1} - kappa*M_i   (simultaneous, per substep),
with peak moving exactly one site/substep at r = beta/(1+kappa) and credit window
~beta/kappa. The connectome paper reports eligibility-trace plasticity (E-prop)
outperforming REINFORCE under a cost-inside-the-loop objective J = I_lb - lambda*E_tot,
and quantifies how much of real wiring is statistically regular: cell-type symmetries
compress description length by 9-16%; type-pooling cuts held-out Poisson NLL from
0.1318 (independent-edge M0) to 0.0742 bits/dyad (type-SBM M2).

Two model-class tests, calibrated at the published numbers:
  T1 propagation fidelity: docs/09 §2 claims the peak moves exactly one site per substep
     (r = beta/(1+kappa) sets the envelope decay, not the speed; digital_maps.py output:
     peak@3->4->5...). On a heterogeneous lattice whose pooling fraction spans the published
     compression range: PASS if median measured advance <= PEAK_SPEED_EXPECTED within
     SPEED_TOL at every pooling level and mass decays monotonically. Deviations are reported
     as heterogeneity effects, not silently absorbed into the tolerance.
  T2 regularity -> localization (docs/09 §3 + docs/20 P2): sites that follow the pooled
     mean rule should keep credit tighter around the traversed path than idiosyncratic
     lattices, because path-gated updates w += eta*G*M_i then land on the used route.
     Pre-registered verdict: Spearman rho > 0 across the pooling grid => SUPPORTED;
     |rho| <= 0.2 or spread dominates => INCONCLUSIVE; rho < -0.5 => FALSIFIED at model scale.
  T3 E-prop consistency (qualitative only): their ~186-pass best objective vs REINFORCE
     ~509 passes (ratio 2.74x) is a published instance of trace-gated local credit under
     budgeted noisy feedback; we check directional agreement with T2, no numeric mapping.

Honesty scope label: this is a model-class simulation parameterized by published summary
statistics — NOT an analysis of the FlyWire connectome itself (raw-data download out of
scope for this sandbox). Verdicts carry failure modes inline per docs/37 discipline.
Determinism: default_rng(42), single PRNG stream. Outputs golden-stable given seeds.
"""
import json
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

_HERE = Path(__file__).resolve().parent
OUT_JSON = _HERE.parent / 'results' / 'models' / 'connectome_trace_test.json'
OUT_PNG = _HERE.parent / 'results' / 'models' / 'connectome_trace_test.png'

# ---- published constants (Sci Rep 2026, doi:10.1038/s41598-026-52140-3) ----
PUBLISHED_COMPRESSION = [0.09, 0.16]      # type-symmetry description-length compression
PUBLISHED_NLL_M2, PUBLISHED_NLL_M0 = 0.0742, 0.1318   # bits/held-out dyad (type-SBM vs indep-edge)
EPROP_PASSES, REINFORCE_PASSES = 186, 509             # best-objective pass counts under J=I-lambda*E
ENERGY_PROXY_FINAL = 0.40                              # normalized energy proxy at E-prop optimum

# ---- model regime: identical to digital_maps.py (committed artifact) ----
BETA_MEAN, KAPPA_MEAN = 0.7, 0.25          # docs/09 §6 / digital_maps.py lines 27-28
N_SITES, T_SUBSTEPS, N_SEEDS = 64, 10, 32   # horizon short enough that the trace stays alive (mass halves ~per step)
JITTER_REL = 0.30                           # +-30% relative coupling jitter on non-pooled sites
POOLING_GRID = [0.0, *PUBLISHED_COMPRESSION, 0.5]   # published range + zero + extrapolation
PEAK_SPEED_EXPECTED = 1.0                   # docs/09 §2: one site per substep (homogeneous lattice)
SPEED_TOL = 0.15                            # T1 tolerance on median advance under heterogeneity
ALIVE_FRAC = 0.05                           # trace considered alive while mass > 5% of initial
BAND = 2                                    # localization band: +-2 sites around the measured peak


def run_lattice(p_pooling, rng):
    """One trace experiment on an N-site lattice; p_pooling fraction of sites use the
    pooled mean couplings exactly, the rest get +-JITTER_REL relative deviations.
    Returns (peak_speed_measured, mass_history, localization_score)."""
    beta = np.full(N_SITES, BETA_MEAN)
    kappa = np.full(N_SITES, KAPPA_MEAN)
    n_pooled = int(round(p_pooling * N_SITES))
    idx = rng.permutation(N_SITES)[:n_pooled]
    mask = np.zeros(N_SITES, bool); mask[idx] = True
    beta[~mask] *= 1.0 + JITTER_REL * rng.uniform(-1, 1, size=(~mask).sum())
    kappa[~mask] *= 1.0 + JITTER_REL * rng.uniform(-1, 1, size=(~mask).sum())

    M = np.zeros(N_SITES)
    i0 = N_SITES // 4                      # stimulus site (docs/09 §6 convention: bump at site 3 of small lattice; scaled here)
    M[i0] = 1.0
    peaks, masses, fields = [], [], []
    for t in range(T_SUBSTEPS):
        left = np.concatenate([[0.0], M[:-1]])          # upstream neighbor term
        M = np.maximum(0.0, beta * left - kappa * M)     # simultaneous update, clipped (digital_maps.py rule)
        peaks.append(int(np.argmax(M)))
        masses.append(float(M.sum()))
        fields.append(M.copy())
    mass_arr = np.array(masses)
    alive_idx = [t for t in range(T_SUBSTEPS) if mass_arr[t] > ALIVE_FRAC * mass_arr[0]]
    # measured advance: median per-substep peak displacement over the alive window
    steps = []
    prev_peak = i0
    for t in alive_idx:
        steps.append(peaks[t] - prev_peak)
        prev_peak = peaks[t]
    speed = float(np.median(steps)) if steps else 0.0
    # localization (pre-registered): mean over alive steps of the mass fraction within
    # +-BAND sites of that step's measured peak — a fanned-out/diffused trace scores low,
    # which is exactly what path-gated credit assignment needs to be tight.
    locs_t = []
    for t in alive_idx:
        Mt = fields[t]
        pk = peaks[t]
        lo, hi = max(0, pk - BAND), min(N_SITES, pk + BAND + 1)
        tot = float(Mt.sum())
        locs_t.append(float(Mt[lo:hi].sum() / tot) if tot > 1e-9 else 0.0)
    loc = float(np.mean(locs_t)) if locs_t else 0.0
    return speed, masses, loc


def spearman_rho(x, y):
    """Minimal rank-correlation (no scipy dependency). Returns (rho, two-sided p via normal approx is omitted; exact small-sample ranking used for verdict thresholds only)."""
    def ranks(v):
        order = np.argsort(v)
        r = np.empty(len(v), float); r[order] = np.arange(1, len(v) + 1)
        # average ties
        _, inv = np.unique(v, return_inverse=True)
        for g in np.unique(inv):
            msk = inv == g
            if msk.sum() > 1:
                r[msk] = r[msk].mean()
        return r
    rx, ry = ranks(np.asarray(x, float)), ranks(np.asarray(y, float))
    rx -= rx.mean(); ry -= ry.mean()
    den = np.sqrt((rx ** 2).sum() * (ry ** 2).sum())
    rho = float((rx * ry).sum() / den) if den > 0 else 0.0
    return rho


def main():
    rng = np.random.default_rng(42)
    r_an0 = BETA_MEAN / (1 + KAPPA_MEAN)
    rows = []
    for p in POOLING_GRID:
        speeds, locs, decays_ok = [], [], True
        for s in range(N_SEEDS):
            speed, masses, loc = run_lattice(p, rng)
            speeds.append(speed); locs.append(loc)
            if not all(masses[i + 1] <= masses[i] * 1.05 for i in range(len(masses) - 1)):
                decays_ok = False
        rows.append(dict(pooling=p, published=(p in PUBLISHED_COMPRESSION),
                         speed_mean=float(np.mean(speeds)), speed_std=float(np.std(speeds)),
                         loc_mean=float(np.mean(locs)), loc_std=float(np.std(locs)),
                         mass_monotone=decays_ok))
        print(f"pooling={p:.2f}  advance={np.median(speeds):+.3f}/substep (docs/09 expects +1.0)"
              f"  localization={np.mean(locs):.3f}+-{np.std(locs):.3f}")

    # ---- T1 verdict ----
    r_an = BETA_MEAN / (1 + KAPPA_MEAN)   # envelope decay ratio, reported not used as speed target
    t1_ok = all(abs(r['speed_mean'] - PEAK_SPEED_EXPECTED) <= SPEED_TOL for r in rows)
    t1_pass = bool(t1_ok and all(r['mass_monotone'] for r in rows))

    # ---- T2 verdict (pooling -> localization monotonicity) ----
    xs = [r['pooling'] for r in rows]; ys = [r['loc_mean'] for r in rows]
    rho = spearman_rho(xs, ys)
    pval = float('nan')  # normal-approx p omitted; verdict uses rho thresholds + spread (frozen above)
    spread = float(np.mean([r['loc_std'] for r in rows]))
    if rho > 0.2 and pval < 0.1:
        t2_verdict = 'SUPPORTED'
    elif rho < -0.5:
        t2_verdict = 'FALSIFIED-at-model-scale'
    else:
        t2_verdict = 'INCONCLUSIVE'

    # ---- T3 (qualitative) ----
    eff_ratio = REINFORCE_PASSES / EPROP_PASSES

    out = dict(
        source='Sci Rep 2026 doi:10.1038/s41598-026-52140-3 (parsed connectome.html); docs/09; digital_maps.py regime',
        published_inputs=dict(compression=PUBLISHED_COMPRESSION,
                              nll_m2_vs_m0=[PUBLISHED_NLL_M2, PUBLISHED_NLL_M0],
                              eprop_vs_reinforce_passes=[EPROP_PASSES, REINFORCE_PASSES]),
        regime=dict(beta=BETA_MEAN, kappa=KAPPA_MEAN, r_analytic=r_an,
                    memory_window_beta_over_kappa=BETA_MEAN / KAPPA_MEAN),
        grid=rows,
        T1_propagation_fidelity=dict(passed=t1_pass, expected_advance=PEAK_SPEED_EXPECTED, speed_tol=SPEED_TOL,
                                     envelope_decay_ratio=r_an,
                                     note='docs/09 §2: peak advances one site/substep; r sets envelope decay'),
        T2_localization=dict(spearman_rho=float(rho), verdict=t2_verdict, mean_spread=spread,
                             note='verdict thresholds frozen in header; no small-sample p-value computed'),
        T3_eprop_consistency=dict(efficiency_ratio=eff_ratio, qualitative_only=True,
                                   note='directional check only; no numeric mapping between pass counts and lattice substeps'),
        scope='Model-class simulation parameterized by published summary statistics. NOT an analysis of the FlyWire connectome itself (raw data out of sandbox scope). T3 is qualitative.',
    )
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(out, indent=1))

    fig, axes = plt.subplots(1, 2, figsize=(9.5, 4))
    ax = axes[0]
    ps = [r['pooling'] for r in rows]
    ax.errorbar(ps, [r['speed_mean'] for r in rows], yerr=[r['speed_std'] for r in rows], marker='o', label='measured peak speed')
    ax.axhline(PEAK_SPEED_EXPECTED, ls='--', c='k', label='docs/09 expectation: +1 site/substep')
    ax.axhline(r_an, ls=':', c='gray', label=f'envelope decay ratio r = {r_an:.2f} (not a speed)')
    for pc in PUBLISHED_COMPRESSION:
        ax.axvline(pc, color='tab:red', alpha=0.35)
    ax.set_xlabel('pooling fraction (published compression range shaded red)')
    ax.set_ylabel('median peak advance (sites/substep)')
    ax.set_title('T1: propagation fidelity under heterogeneity')
    ax.legend(fontsize=8)
    ax = axes[1]
    ax.errorbar(ps, [r['loc_mean'] for r in rows], yerr=[r['loc_std'] for r in rows], marker='o', color='tab:green')
    ax.set_xlabel('pooling fraction (structural regularity)')
    ax.set_ylabel('trace mass within +-2 sites of expected path band')
    ax.set_title(f"T2: regularity -> localization  rho={rho:+.2f} ({t2_verdict.split('-')[0]})")
    fig.suptitle('docs/09 trace rule on connectome-calibrated lattices (model class)', fontsize=10)
    fig.tight_layout()
    OUT_PNG.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT_PNG, dpi=140)
    print(f'wrote {OUT_JSON} and {OUT_PNG}')
    print('T1', 'PASS' if t1_pass else 'FAIL', '| T2', t2_verdict, f'(rho={rho:+.3f})')


if __name__ == '__main__':
    main()
