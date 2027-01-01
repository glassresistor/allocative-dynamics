#!/usr/bin/env python3
"""P-T2 first pass — single-cell switching/timing statistics vs the dwell budget.

Question (Phase 2b R2): on an exact diagonal, sampling dwell t_s must stay below
rho_max of base transport time (~40% at k=10, ~150% at k=2) or invariance degrades
upward — and the binding constraint lives at SMALL scales. Is that satisfied where
we can actually measure single-cell loop times?

Two measured systems from existing assets (no new data collected):

  S1 Yeast GAL network (docs/36, LIT-MEASURED): tau_loop ~ 3 hr = 10800 s,
     range 2.8-4.2 hr across ten depletion rates; CV(t_ind) separates cleanly at
     alpha=1 — the strongest quantitative hit in the corpus for SCAD's core param.
     Physical scale: L ~ 5-10 um cell diameter, microtubule cargo v ~ 1 um/s
     (docs/48 back-of-envelope) -> transport time 2L/v ~ 10-20 s.

  S2 E. coli chemotaxis adaptation — UPGRADED TO LIT-MEASURED in cycle 6 from
     Min, Mears, Golding & Chemla, PNAS 109(25):9869-9874 (2012), PMC3382544:
     single-cell optical-trapping step-response kinetics. Step-up adaptation
     times ~15 s to over 4 min across 1-1000 uM L-aspartate jumps; step-down
     saturates at ~15 s (invariant over two orders of magnitude of jump size);
     between-cell-pair CV of adaptation time = 0.189 +/- 0.006 (496 pairs).
     Transport here is DIFFUSIVE (p_C background), not linear-advection
     (docs/48: CheY-P diffusion inside 1-5 um cells, D ~ 10-300 um^2/s).

The check computes rho_measured = tau_loop / (2L/v) per system and compares against
the R2 budget. Flagged inputs only; no fitting, no new constants.
"""
import math

# ---- flagged inputs -------------------------------------------------------
RHO_MAX = {2: 1.52, 5: 0.54, 10: 0.42}        # Phase 2b R2, tolerance |log m|<=0.28
S1 = {
    "name": "yeast GAL network (docs/36)",
    "tau_loop_s": 10800.0,                     # LIT-MEASURED median lag; range below
    "tau_range_s": (2.8 * 3600, 4.2 * 3600),
    "L_um": (5.0, 10.0),                       # cell diameter scale (docs/48 regime row)
    "v_um_s": 1.0,                             # microtubule cargo (docs/48 table)
    "medium": "linear/advection (kinesin-dynein) + network integration",
}
S2 = {
    "name": "E. coli chemotaxis adaptation (Min et al., PNAS 2012; PMC3382544)",
    "tau_loop_s": None,                        # step-response kinetics; range below is the LIT band
    "tau_range_s": (15.0, 240.0),              # LIT-MEASURED: ~15 s to >4 min step-up; upper end a lower bound
    "L_um": (1.0, 5.0),
    "v_um_s": None,                            # diffusive medium: no linear v
    "D_um2_s": (10.0, 300.0),                  # docs/48 table row
    "medium": "diffusion inside cell (p_C background stage)",
}

def transport_time(s):
    if s["v_um_s"]:
        lo, hi = [2 * L / s["v_um_s"] for L in s["L_um"]]
        return lo, hi
    Dlo, Dhi = s["D_um2_s"]
    # diffusive crossing time L^2/(2D), slowest corner:
    return min(L * L / (2 * D) for L in s["L_um"] for D in (Dlo, Dhi)), \
           max(L * L / (2 * D) for L in s["L_um"] for D in (Dlo, Dhi))

def main():
    print("=" * 74)
    print("P-T2 FIRST PASS — dwell budget vs measured single-cell loop times")
    print(f"R2 budgets: " + ", ".join(f"k={k}: rho_max={v}" for k, v in RHO_MAX.items()))
    print("=" * 74)

    # S1: yeast GAL
    tlo, thi = transport_time(S1)
    r_lo = S1["tau_range_s"][0] / thi   # slowest transport corner -> smallest rho
    r_hi = S1["tau_range_s"][1] / tlo   # fastest transport corner -> largest rho
    print(f"\nS1 {S1['name']}")
    print(f"  tau_loop = {S1['tau_loop_s']/3600:.1f} hr (range "
          f"{S1['tau_range_s'][0]/3600:.1f}-{S1['tau_range_s'][1]/3600:.1f})")
    print(f"  transport time 2L/v = {tlo:.0f}-{thi:.0f} s at L={S1['L_um']} um, v={S1['v_um_s']} um/s")
    print(f"  rho_measured = tau_loop / transport ~ {r_lo:.0f} to {r_hi:.0f}")
    for k, rm in RHO_MAX.items():
        verdict = "VIOLATED" if r_lo > rm else ("marginal" if r_lo <= rm <= r_hi else "OK")
        print(f"    vs rho_max(k={k}) = {rm}: {verdict}  (exceeds budget by ~{r_lo/rm:.0f}x at best corner)")

    # S2: E. coli
    dlo, dhi = transport_time(S2)
    print(f"\nS2 {S2['name']}")
    print(f"  adaptation-time band (LIT-MEASURED, PMC3382544): "
          f"{S2['tau_range_s'][0]:.0f}-{S2['tau_range_s'][1]:.0f} s (upper end is a lower bound: '>4 min')")
    print(f"  diffusive crossing L^2/2D = {dlo:.1f}-{dhi:.1f} s at L={S2['L_um']} um, D={S2['D_um2_s']}")
    rho_lo = S2["tau_range_s"][0] / dhi
    rho_hi = S2["tau_range_s"][1] / dlo
    print(f"  rho band ~ {rho_lo:.1f} to {rho_hi:.0f}")
    for k, rm in RHO_MAX.items():
        verdict = "OK (within budget)" if rho_hi <= rm else (
            "band straddles budget" if rho_lo <= rm <= rho_hi else "VIOLATED")
        print(f"    vs rho_max(k={k}) = {rm}: {verdict}")

    print("\n" + "=" * 74)
    print("INTERPRETATION (honest, no new constants):")
    print("""
  The two systems sit on opposite sides of the budget, and the contrast is the
  finding — not a pass/fail:

  S1 yeast GAL: rho ~ 500-2000x over budget. The measured loop time is NOT
     transport-limited; it is dominated by network/circuit integration delay.
     Under docs/20's reading (t_s constant in L, tau_loop = 2L/v + t_s), a
     cellular-scale loop with hours-long response cannot satisfy the dwell
     budget at ANY k. Two readings follow, both hypothesis-level:
       R-A': the relevant 'L' in 2L/v is an effective information-processing
            length (pathway/circuit extent), not physical cell diameter — then
            the budget applies to that effective L and may be satisfied;
       R-B': t_s is NOT constant across scales but grows with circuit complexity,
            breaking docs/20's assumption and requiring a Timescale Coupling amendment.
     Either way this refines WHERE the diagonal mechanism can apply: it binds
     only where tau_loop carries a genuine 2L/v transport term — which neither
     measured system currently does at cellular scale.

  S2 E. coli: SAME qualitative verdict as S1 once computed honestly — and now
     backed by MEASURED kinetics instead of an assumed band (cycle-6 upgrade,
     Min et al. PNAS 2012 / PMC3382544): adaptation times ~15 s to >4 min exceed
     diffusive crossing (~ms at L=1-5 um), so rho ~ 12 to ~1.4e5 — VIOLATED at
     every k with no corner escape (even the fastest measured adaptation time,
     15 s, exceeds budget by ~8x at k=2). The ASSUMED-flag caveat that previously
     softened this row is retired; S2 and S1 now both rest on LIT-MEASURED inputs.

  ITERATION LOG (defect diagnosed before any claim was made, per Study-7 rule):
     First run of this script printed 'S2 straddles/inside budget' in its
     interpretation while its own computed rho band showed VIOLATED at every k —
     an internal contradiction. Diagnosis: the interpretive text assumed a fast-
     transport comparison that the numbers do not support (diffusive crossing is
     milliseconds; adaptation is seconds-to-minutes). Fix applied in-code;
     both systems are integration-dominated under the literal reading.

  Verdict: REFORMULATION-REQUIRED — the literal P-T2 test cannot discriminate on
  either measured system, because cellular-scale 'loops' in existing data are
  network/biochemistry-delay dominated rather than transport dominated. The dwell
  budget applies where tau_loop ~ 2L/v + t_s with a genuine transport term; that
  regime is not yet characterized at matched scale by any corpus asset.
  Next discriminating measurement: per-cell decomposition of tau_loop into
  transport vs integration components (docs/36's constant activation lag across
  depletion rates is the closest existing proxy for an integration-dominated loop).
""")

if __name__ == "__main__":
    main()
