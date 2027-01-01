#!/usr/bin/env python3
"""Phase-1 discriminator check (pre-registration §4.1).

Question: can data/anchor_table.csv as currently seeded distinguish M1 (independent
per-level ratio jitter) from M2 (coupled/coarse-grained tracking)?

Method (no new fitting — pure precision arithmetic against frozen specs):
  * docs/17 / Study-2 tolerance: per-level log-ratio error must resolve to ±0.28 for
    W1 failure probability <5% at alpha_0=5 under M1.
  * m_i = s_i/r_i, so Var(log m) = Var(log tau_env) + Var(log tau_loop); a target of
    sigma_log(m) <= 0.28 requires each anchor to carry sigma_log <= 0.28/sqrt(2).
  * Compare that requirement against the uncertainty actually recorded per row,
    and count coverage gaps (rows missing an absolute tau entirely).
"""
import csv, math, os

HERE = os.path.dirname(os.path.abspath(__file__))
TABLE = os.path.join(HERE, "..", "data", "anchor_table.csv")
TARGET_LOGM = 0.28                      # docs/17 Study-2 tolerance (M1)
REQ_SIGMA_ANCHOR = TARGET_LOGM / math.sqrt(2)   # ~0.198 -> x~1.4 per anchor
HALF_DECADE = math.log(10) / 2          # current default uncertainty (~1.151)

def main():
    rows = list(csv.DictReader(open(TABLE)))
    tau_rows, gap_rows = [], []
    for r in rows:
        has_tau = r["tau_loop_s"] and r["tau_env_s"]
        if has_tau:
            sigmas = [float(r[f"sigma_log_{k}"]) for k in ("tau_loop", "tau_env")]
            implied = math.sqrt(sum(s * s for s in sigmas))
            tau_rows.append((r["row_id"], min(sigmas), implied, implied <= REQ_SIGMA_ANCHOR))
        else:
            gap_rows.append(r["row_id"])

    n_tau = len(tau_rows)
    n_ok = sum(1 for t in tau_rows if t[3])
    print(f"rows with absolute taus: {n_tau}; of those, precise enough "
          f"(sigma_log <= {REQ_SIGMA_ANCHOR:.3f}): {n_ok}")
    print(f"required per-anchor sigma_log for +-0.28 on log m: {REQ_SIGMA_ANCHOR:.3f} "
          f"(~x1.4 multiplicative)")
    print(f"current default (half-decade): {HALF_DECADE:.3f} (~x3.16) -> shortfall "
          f"factor ~{HALF_DECADE / REQ_SIGMA_ANCHOR:.1f}")
    for rid, smin, implied, ok in tau_rows:
        print(f"  {rid}: min sigma_log={smin:.2f}, implied sigma_log(m)={implied:.2f} "
              f"{'OK' if ok else 'TOO IMPRECISE'}")
    print(f"rows with NO absolute taus (ratio-only or sim): {len(gap_rows)} -> {gap_rows}")

    verdict = (
        "NO — the seeded table cannot discriminate M1 from M2."
        if n_ok == 0 else f"PARTIAL — {n_ok}/{n_tau} tau-rows meet precision; still not decisive.")
    print("\nVERDICT:", verdict)
    return verdict

if __name__ == "__main__":
    main()
