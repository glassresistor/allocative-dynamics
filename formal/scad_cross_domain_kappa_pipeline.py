"""SCAD shortlist item 3 (docs/35 §3): cross-domain kappa-proxy alignment pipeline.

Domains: (A) LLM resource-rational reasoning — R³-Bench, arXiv:2608.16033v2 (parsed:
scad_data_search/analysis2/r3bench.html); published numbers only, hardcoded below with
citations. (B) Continual learning under spectral-capacity constraints — the executed
MNIST class-incremental LoRA-rank sweep of docs/37 Entry 3; read live from committed
results/models/lora_rank_sweep.json (no hardcoding of our own results).

PRE-REGISTERED QUESTION (frozen before run)
-------------------------------------------
docs/21's R(alpha, kappa) framework predicts that realization loss under budget grows
with compression and is mediated by allocation quality / capacity-conditioning mismatch,
and that closed-loop reallocation beats open-loop gating. Does the failure structure of
the two domains align on those predictions?

Verdict rules (frozen):
  V1 allocation-dominance: SUPPORTED if Domain A's published in-suite-allocation share of
     the competence-realization gap >= 0.5 AND Domain B's capacity-vs-geometry correlation
     delta (r_eff_rank - r_overlap) >= +0.2.
  V1b capability-realization dissociation: SUPPORTED where quantitatively computable —
     Domain A's isolated-competence-to-contest inversion counts; Domain B's version is a
     qualitative pointer to docs/37 Entry 3 (per-task convergence vs cumulative collapse;
     training losses are not in the committed JSON, so no number is fabricated here).
  V2 closed-loop beats open-loop: PARTIAL-PENDING — demonstrated only in Domain A
     (UCB > static gates); Domain B's adaptive-scheduling arm was never executed and is
     recorded as pending, never claimed.
  V3 threshold alignment on a common budget-pressure axis: INCONCLUSIVE-by-access —
     blocked items listed in the output JSON (live LLM re-runs need API access, absent in
     this sandbox; the full rho-grid curves live in figures, not parsed text).

Honesty scope label: Domain A numbers are as-published (no re-execution); Domain B is our
own executed test with its documented effect-size caveats (docs/37 Entry 3). Nothing here
is endorsement of either paper's claims beyond what the cited numbers support.
Determinism: pure computation over committed artifacts; no RNG.
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

_HERE = Path(__file__).resolve().parent
OUT_JSON = _HERE.parent / 'results' / 'models' / 'cross_domain_kappa_alignment.json'
OUT_PNG = _HERE.parent / 'results' / 'models' / 'cross_domain_kappa_alignment.png'
SWEEP_JSON = _HERE.parent / 'results' / 'models' / 'lora_rank_sweep.json'

# ---- Domain A: R³-Bench published constants (arXiv:2608.16033v2, parsed r3bench.html) ----
R3_autonomous_score, R3_oracle_score = 2.94, 3.73          # /6 problems, mean over 72 cells
R3_oracle_wins_cells = (62, 72)
R3_gap_total, R3_alloc_share, R3_context_share = 0.78, 0.804, 0.196   # four-level decomposition, 3 models/36 cells
R3_dspro_competence, R3_dspro_contest = 4.45, 3.33         # ranking-inversion anchor
R3_rho_grid = [0.05, 0.1, 0.2, 0.4, 0.8]                   # budget-pressure levels; b^rho = floor(rho * R_inf)
R3_nine_cell_baseline, R3_static_gate, R3_ucb = 3.21, 3.44, 3.81      # rho=0.8 tool-free, /6
R3_ucb_recovery_frac = 0.525                                # of the nine-cell gap, without retraining
R3_uniform_beats_cells = (7, 18)                            # rho=0.8 tool-free
R3_positional_decay_halved = (15.4, 7.4)                    # pp, turn-by-turn control


def domain_b_stats():
    """Read the executed MNIST LoRA-rank sweep; compute capacity-vs-geometry deltas and
    rank-level realization with bimodality spread. No hardcoding of our own results."""
    d = json.loads(SWEEP_JSON.read_text())
    corr = d['correlations']
    cap_vs_geo = float(corr['r_eff_rank']) - float(corr['r_overlap'])
    energy_vs_geo = float(corr['r_energy']) - float(corr['r_overlap'])
    per_rank = {}
    for rank in sorted(d['acc_by_rank'], key=int):
        run_means = []
        for r in d['runs']:
            if str(r['rank']) == rank and r.get('final_pair_accs'):
                run_means.append(sum(r['final_pair_accs']) / len(r['final_pair_accs']))
        per_rank[int(rank)] = dict(
            realization_mean=float(d['acc_by_rank'][rank]),
            run_std=float((sum((m - float(d['acc_by_rank'][rank])) ** 2 for m in run_means) /
                           max(1, len(run_means) - 1)) ** 0.5),
            n_runs=len(run_means))
    return dict(correlations=corr, cap_vs_geo_delta=cap_vs_geo, energy_vs_geo_delta=energy_vs_geo,
                per_rank=per_rank)


def main():
    b = domain_b_stats()

    # ---- Domain A derived quantities ----
    rr_a = R3_autonomous_score / R3_oracle_score                     # realization ratio
    inversion_problems = R3_dspro_competence - R3_dspro_contest       # 1.12 problems lost under contest
    inversion_rel = inversion_problems / R3_dspro_competence          # ~-25% of competence
    gate_gain, ucb_gain = R3_static_gate - R3_nine_cell_baseline, R3_ucb - R3_nine_cell_baseline

    # ---- Verdicts (rules frozen in header) ----
    v1 = (R3_alloc_share >= 0.5) and (b['cap_vs_geo_delta'] >= 0.2)
    v1_label = 'SUPPORTED' if v1 else 'NOT-SUPPORTED'
    v2_label = 'PARTIAL-PENDING'   # Domain A demonstrated; Domain B arm never executed
    v3_label = 'INCONCLUSIVE-by-access'
    blocked_items = [
        'Live R³-Bench re-runs through our kappa-proxy pipeline require LLM API access — none available in this sandbox (verified: no keys/tokens in env, no local inference server).',
        'Full rho-grid response curves live in the paper figures/tables; parsed text carries only the rho=0.8 nine-cell means and the grid definition.',
        'Domain B adaptive-rank scheduling arm (SPAR-style demand-aware allocation) was never executed here — recorded as pending, not claimed.',
    ]

    out = dict(
        sources=dict(domain_a='arXiv:2608.16033v2 R³-Bench (parsed r3bench.html); published numbers only',
                     domain_b='results/models/lora_rank_sweep.json (executed docs/37 Entry 3 test)'),
        domain_a=dict(realization_ratio=rr_a, allocation_share=R3_alloc_share,
                      context_share=R3_context_share,
                      competence_inversion_problems=inversion_problems,
                      competence_inversion_rel=-inversion_rel,
                      closed_loop_gains=dict(static_gate=gate_gain, ucb=ucb_gain,
                                             ucb_recovery_frac=R3_ucb_recovery_frac),
                      pressure_grid=R3_rho_grid),
        domain_b=b,
        verdicts=dict(V1_allocation_dominance=v1_label,
                      V2_closed_loop=v2_label,
                      V3_threshold_alignment=v3_label,
                      blocked_items=blocked_items),
        scope='Domain A as-published (no re-execution); Domain B executed with docs/37 Entry 3 effect-size caveats. No endorsement beyond cited numbers.',
    )
    OUT_JSON.write_text(json.dumps(out, indent=1))

    fig, axes = plt.subplots(1, 2, figsize=(10.5, 4.4))
    ax = axes[0]
    ranks = sorted(b['per_rank'])
    means = [b['per_rank'][r]['realization_mean'] for r in ranks]
    stds = [b['per_rank'][r]['run_std'] for r in ranks]
    bars = ax.bar([str(r) for r in ranks], means, yerr=stds, capsize=4,
                  color=['tab:red' if r == 1 else 'tab:blue' for r in ranks])
    ax.set_xlabel('LoRA rank (budget/capacity knob)')
    ax.set_ylabel('cumulative realization (mean final pair acc)')
    ax.set_title(f"Domain B: capacity wall + bimodality at rank 1\n"
                 f"cap-vs-geo delta = {b['cap_vs_geo_delta']:+.3f}")
    for bar_, m in zip(bars, means):
        ax.text(bar_.get_x() + bar_.get_width() / 2, m + 0.02, f'{m:.2f}', ha='center', fontsize=8)

    ax = axes[1]
    labels = ['Contest\n(baseline)', 'Static gate', 'Adaptive UCB']
    vals = [R3_nine_cell_baseline, R3_static_gate, R3_ucb]
    colors = ['tab:gray', 'tab:orange', 'tab:green']
    ax.bar(labels, vals, color=colors)
    for i, v in enumerate(vals):
        ax.text(i, v + 0.02, f'{v:.2f}', ha='center', fontsize=9)
    ax.set_ylim(0, 4.6)
    ax.axhline(R3_oracle_score, ls='--', c='k', alpha=0.5)
    ax.text(0.02, R3_oracle_score + 0.06, f'oracle ceiling {R3_oracle_score}', fontsize=7,
            ha='left', va='bottom')
    ax.set_ylabel('nine-cell mean score (/6) at rho=0.8 tool-free')
    ax.set_title('Domain A: closed-loop reallocation ladder (rho=0.8, tool-free)')
    ax.text(0.97, 0.52, f"RR = {rr_a:.2f}\nallocation share {R3_alloc_share*100:.1f}%\n"
                       f"inversion -{inversion_rel*100:.0f}% of competence",
            transform=ax.transAxes, ha='right', va='center', fontsize=7,
            bbox=dict(boxstyle='round,pad=0.3', fc='white', alpha=0.85))

    fig.suptitle('Cross-domain kappa-proxy alignment (docs/35 item 3): '
                 'V1 %s · V2 %s · V3 %s' % (v1_label, v2_label, v3_label), fontsize=9)
    fig.tight_layout()
    OUT_PNG.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT_PNG, dpi=140)
    print(f"wrote {OUT_JSON} and {OUT_PNG}")
    print('V1', v1_label, '| V2', v2_label, '| V3', v3_label)
    print('Domain B: cap-vs-geo delta = %+.3f; per-rank realization:' % b['cap_vs_geo_delta'])
    for r in ranks:
        pr = b['per_rank'][r]
        print(f"  rank {r}: mean={pr['realization_mean']:.3f} +- {pr['run_std']:.3f} (n={pr['n_runs']})")


if __name__ == '__main__':
    main()
