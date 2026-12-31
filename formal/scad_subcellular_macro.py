"""
Approach D - extending SCAD to smaller and larger systems.
D1 Subcellular instantiation (gene-regulatory loop): no lattice -> Integrate reverts to
   diffusion; tau_loop ~ t_s + L^2/2D; W1 boundary is tau_env > t_s + L^2/(2D).
D2 Macro nesting table: order-of-magnitude estimates of r_i, s_i per adjacent level pair;
   m_i = s_i/r_i at midpoints and range spreads; compare to Study 2 tolerance (+/-0.28 log, M1)
   and the coarse-grained variant (M2). One clean anchor: circadian entrainment alpha~1.
Deterministic. Run: python3 formal/scad_subcellular_macro.py
"""
import math

print("="*74); print("D1: subcellular instantiation - does a GRN loop satisfy W1?"); print("="*74)
# E. coli-scale gene-regulatory decision (e.g., lac operon switching / p53 pulse commitment)
L = 2e-6          # m, cell radius scale
D = 1e-9          # m^2/s, small-molecule diffusion in cytoplasm
tau_diff = L**2/(2*D)
print(f"  tau_diff at subcellular scale (L={L:.0e} m): {tau_diff*1000:.1f} ms -> negligible vs t_s")
print("  W1 boundary: loop runs iff tau_env > t_s + tau_diff ~ t_s. Alpha over plausible ranges:")
ts_vals = [30, 300, 1800, 21600]           # s: fast switching .. rare commitment
te_vals = [600, 3600, 21600]               # s: fluctuating env .. slow depletion
hdr = "t_s\\tau_env".ljust(14) + "".join(f"{e/60:>9.0f}m" for e in te_vals)
print("        " + hdr)
for ts in ts_vals:
    row = f"{ts//60 if ts>=60 else ts}s      ".ljust(14)
    for te in te_vals:
        a = te/(ts+tau_diff)
        verdict = "runs" if a>1 else "STOPS"
        row += f"{a:>7.2f} {verdict[:5]:<3}"
    print("  " + row)

print("="*74); print("D2: macro nesting table - order-of-magnitude P3 estimates"); print("="*74)
# levels with plausible ranges; m_i = s_i/r_i at midpoints, spread over range ends
levels = [
 ("neuron/synapse",        1e-2, (3e-3,2e-2),   "synaptic input",      4e-2, (2e-2,8e-2)),
 ("minicolumn (~mm)",      6e-2, (3e-2,1.5e-1), "local circuit state", 0.3,  (0.1,0.8)),
 ("cortical area (~cm)",   4e-1, (1e-1,1.0),    "behavioral state",    3.0,  (1.0,10.0)),
 ("whole brain+autonomic", 4.0,  (1.0,20.0),    "physiological state", 60.0, (10.0,600.0)),
]
print("  pair                     r_i(mid) s_i(mid) m_i(mid) | log-range of m_i      within +/-0.28?")
for j in range(1,len(levels)):
    n0=levels[j-1]; n1=levels[j]
    t0m = math.sqrt(n0[2][0]*n0[2][1]); t1m = math.sqrt(n1[2][0]*n1[2][1])   # geometric midpoints of loop-time ranges
    e0m = math.sqrt(n0[5][0]*n0[5][1]); e1m = math.sqrt(n1[5][0]*n1[5][1])   # env-timescale ranges
    r_mid = t1m/t0m; s_mid = e1m/e0m; m_mid = s_mid/r_mid
    lo_m = ((n1[5][0]/n0[5][1]))/((n1[2][1]/n0[2][0]))   # min m: env slows least, loop slows most
    hi_m = ((n1[5][1]/n0[5][0]))/((n1[2][0]/n0[2][1]))   # max m: env slows most, loop slows least
    inside = abs(math.log(m_mid)) <= 0.28
    print(f"  {n0[0]:<22s} -> {n1[0][:18]:<19s} r={r_mid:5.1f} s={s_mid:6.1f} m={m_mid:6.2f} | [{lo_m:.2f},{hi_m:.2f}] {'YES' if inside else 'no'}")

print("  Clean anchor: circadian entrainment - tau_loop ~ 24 h (oscillation period),")
print("    tau_env = light-dark cycle = 24 h -> alpha ~ 1, exactly at the W1 boundary.")
print("    This is why clocks are phase-locked and fragile to jet lag: budget=1 leaves no slack.")

print("="*74); print("D3: verdicts"); print("="*74)
print("  D1: subcellular GRN loops satisfy W1 iff tau_env > t_s; fast-switching systems in")
print("      fluctuating environments fall below the boundary -> loop does not run there.")
print("  D2: midpoint estimates give m_i ~[0.8, 2.4]; only the first pair is inside Study-2's")
print("      +/-0.28 tolerance; higher levels sit in the SAFE direction (m>1) but outside it.")
print("      Full ranges span both directions (~+/-1 order of magnitude): estimates are too coarse")
print("      P3 remains genuinely untested even at macro scales - but tau_env there IS measurable.")
