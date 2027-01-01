#!/usr/bin/env python3
"""Retroactive check — Study 7's frozen anchors vs Timescale Coupling monotonicity expectation.

Motivation (founding memo criterion #5: 'beats SCAD on data already available'):
Timescale Coupling derives tau_loop ~ 2L/v + t_s with transport time GROWING in body size L.
Study 7's frozen ANCHORS span yeast cell -> insect individual -> colony, treated
as a nesting chain. If those are size-ordered nested levels, every adjacent pair
must satisfy r_i = tau_loop(i+1)/tau_loop(i) > 1 (loop slows going up). Check it.

No new data, no fitting: pure arithmetic on the frozen anchor table imported from
the corpus script (same import path as seed_anchor_table.py).
"""
import math, os, random, sys

N_MC = 20000                        # uncertainty-propagation sample size
SEED = 20261230                     # fixed for determinism (Study-7 discipline)
SIGMA_LOG = math.log(10) / 2        # half-decade log-normal, Study 7's own convention

HERE = os.path.dirname(os.path.abspath(__file__))
PARENT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))   # repo root (SCAD corpus)
sys.path.insert(0, os.path.join(PARENT, "falsification_studies"))
from study7_p3_cross_scale_ratios import ANCHORS  # frozen (Study 7 design)

def main():
    chain = [a for a in ANCHORS if a[0] != "L1b"]   # central arm only, per Study 7
    print("=" * 74)
    print("STUDY-7 RETRO CHECK — monotonicity of tau_loop along the anchor chain")
    print("Timescale Coupling expectation: r_i > 1 for every size-ordered adjacent pair")
    print("(tau_loop ~ 2L/v + t_s grows with L; env ratio s_i unconstrained here)")
    print("=" * 74)
    violations = []
    for i in range(len(chain) - 1):
        a, b = chain[i], chain[i + 1]
        r = b[2] / a[2]          # tau_loop ratio
        s = b[3] / a[3]          # tau_env ratio
        m = s / r
        flag = "OK" if r > 1 else "VIOLATION (loop time DECREASES going up)"
        print(f"\n  {a[0]} -> {b[0]}:  {a[1][:45]}...")
        print(f"    tau_loop: {a[2]:.0f}s -> {b[2]:.0f}s   r_i = {r:.3f}   [{flag}]")
        print(f"    tau_env : {a[3]:.0f}s -> {b[3]:.0f}s   s_i = {s:.3f}")
        print(f"    m_i = s_i/r_i = {m:.3f}   |log m| = {abs(__import__('math').log(m)):.3f} "
              f"(tolerance 0.28)")
        if r <= 1:
            violations.append((a[0], b[0], r, m))
    print("\n" + "=" * 74)
    if violations:
        print(f"RESULT: {len(violations)} monotonicity violation(s):")
        for lo, hi, r, m in violations:
            print(f"  {lo}->{hi}: r_i={r:.3f}, m_i={m:.2f}")
        print("""
Reading (honest, no overclaim):
  The L0->L1 pair has tau_loop DECREASE from yeast (~3 h) to insect (~2 h).
  Under any co-scaling law where transport time grows with size, that is
  backwards — so either (a) the anchor chain is NOT a size-ordered nesting
  hierarchy of the same operator (yeast metabolic cycle vs individual foraging
  trip are different KINDS of loops, not nested levels), or (b) one anchor's
  tau_loop flag/definition is inconsistent with Timescale Coupling's.
  This does NOT falsify Timescale Coupling — it questions whether Study-7-style cross-scale
  chains count as nesting levels at all. Consequence for Phase 3: taxa selection
  criterion #2 ('nested structure >= 3 levels with identifiable parent->child
  hierarchy') must additionally require SIZE ORDERING of tau_loop across the
  chain, or the central pair (mycelium+insect) risks reproducing this artifact.
""")
    else:
        print("RESULT: no violations — anchor chain is monotone-compatible with Timescale Coupling.")

    # --- Uncertainty propagation over Study 7's own anchor model -------------
    # Convention identical to Study 7: each tau sampled log-normal around its
    # anchor with sigma = ln(10)/2 (half-decade). Fixed seed for determinism.
    # Question this answers: do the point-estimate labels above survive the
    # noise the anchors themselves carry, or are they luck of one draw?
    print("\n" + "=" * 74)
    print(f"UNCERTAINTY PROPAGATION (Study-7 convention: half-decade log-normal,")
    print(f"N={N_MC}, seed={SEED}) — robustness of the point estimates above")
    print("=" * 74)
    rng = random.Random(SEED)
    for i in range(len(chain) - 1):
        a, b = chain[i], chain[i + 1]
        n_pass, n_viol, logs = 0, 0, []
        for _ in range(N_MC):
            tl_a = math.exp(rng.gauss(math.log(a[2]), SIGMA_LOG))
            te_a = math.exp(rng.gauss(math.log(a[3]), SIGMA_LOG))
            tl_b = math.exp(rng.gauss(math.log(b[2]), SIGMA_LOG))
            te_b = math.exp(rng.gauss(math.log(b[3]), SIGMA_LOG))
            r, s = tl_b / tl_a, te_b / te_a
            lm = abs(math.log(s / r))
            logs.append(lm)
            if lm <= 0.28:
                n_pass += 1
            if r <= 1.0:
                n_viol += 1
        logs.sort()
        med = logs[len(logs) // 2]
        print(f"  {a[0]}->{b[0]}: P(|log m|<=0.28) = {n_pass / N_MC:.3f} | "
              f"median |log m| = {med:.3f} | P(r_i<1) [monotonicity violation] = "
              f"{n_viol / N_MC:.3f}")
    print("\n  Interpretation rule (original phrasing was ambiguous about claim direction;")
    print("  clarified post-hoc in cycle 4, logged per iteration-log rule): a point-estimate")
    print("  label is ROBUST only if the probability of its SUPPORTING event exceeds ~0.9.")
    print("  If that probability falls below ~0.1, the opposite claim holds with high")
    print("  confidence and the label must be inverted or downgraded; probabilities in")
    print("  between mean anchors' own uncertainty dominates -> 'indeterminate at anchor")
    print("  resolution'.")

if __name__ == "__main__":
    main()
