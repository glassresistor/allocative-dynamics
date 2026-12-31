"""Scale checks for docs/48 — substrate pluralism time constants.
Back-of-envelope tau_loop = 2L/v + t_s (linear/advection regimes) and
tau_diff = L^2 / 2D (passive floor). Values are typical reported orders of
magnitude; treat as scale checks, not measurements."""

t_sample = 1e-3  # s, one stochastic candidate draw
scales_um = [10, 100, 1000]  # cell / small organ-segment / long-process

linear_media = {
    "microtubule cargo (kinesin/dynein)": 1e-6,
    "axonal action potential": 50.0,
    "cytoplasmic streaming (plant)": 3e-5,
    "fungal hyphal flow": 2e-6,
    "physarum Ca waves": 3e-4,
}

def tau_linear(L_m, v):
    return 2 * L_m / v + t_sample

def tau_diff(L_um, D_um2_s):
    return L_um ** 2 / (2 * D_um2_s)

if __name__ == "__main__":
    print(f"{'medium':40s} {'L=10um':>9s} {'L=100um':>9s} {'L=1mm':>9s}")
    for name, v in linear_media.items():
        vals = [tau_linear(L * 1e-6, v) for L in scales_um]
        print(f"{name:40s}" + "".join(f" {x:8.2g}s" for x in vals))
    print("\npassive diffusion floor (seconds):")
    for D in [10, 50, 300]:
        row = {L: tau_diff(L, D) for L in scales_um}
        print(f"  D={D:4d} um^2/s -> " + ", ".join(f"{k}um:{v:.1f}s" for k, v in row.items()))
