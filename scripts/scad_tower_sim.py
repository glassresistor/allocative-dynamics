#!/usr/bin/env python3
"""SCAD sandbox model of C. elegans tower superorganisms.

Motivated by Perez, Greenway, Stier, Font-Massot, Pertzelan & Ding (MPI-AB),
Current Biology 2025: "Towering behavior and collective dispersal in
Caenorhabditis nematodes" -- worms self-assemble into living towers under
starvation (~2 h on food-free agar), respond to touch, extend arms that
attach collectively to passing insects, and hitchhike to new patches.

SCAD mapping (working definitions for this exploration):
  p_i = {p_B, p_A, p_C} per-worm allocation simplex:
    B = basal maintenance/metabolism (low activity)
    A = active investment: foraging + attachment/climbing
    C = reproductive / dauer-conversion investment
  Each worm is goal-seeking: argmax F_complete(p_i), updated by projected
  gradient ascent on the simplex. The superorganism layer enters as a shared
  colony-intent vector g with coupling strength lambda (cell -> organism
  manifold nesting). Cheater variant: selfish worms hoard p_B and never pay
  the climbing cost, testing MPI-AB's open cooperators-vs-cheaters question.

Headline result (10 seeds/scenario): strong coupling is self-defeating --
at lambda >= 0.5 every worm converges to identical p_A ~ 1, so nobody exceeds
the relative attachment threshold and towers stall at height 1; weak/zero
coupling or cheaters preserve allocation heterogeneity, producing the tallest
towers (4.9) and most insect-hitchhiking dispersal events (9.3). Figures:
scad_towers_final.png in repo root.

Run: python scripts/scad_tower_sim.py
"""
import numpy as np


def simplex_proj(p):
    p = np.clip(p, 1e-4, None)
    return p / p.sum()


class Worm:
    def __init__(self, x, y, selfish=False):
        self.x, self.y = float(x), float(y)
        self.p = simplex_proj(np.array([0.55, 0.25, 0.20]))
        self.selfish = selfish
        self.in_tower = False

    def utility(self, p, g, food_local):
        s = max(0.0, 1.0 - food_local)  # starvation pressure
        base = np.array([-0.6 * p[2] ** 2 - 0.3 * s * p[2],   # C costly when hungry
                         +0.9 * s - 0.5 * (1 - s),            # A pays off under stress
                         -0.7 * s])                           # B is a trap while starving
        u = float(np.dot(p, base))
        if self.selfish:
            u += 2.5 * p[0]                                   # cheater hoards basal budget
        else:
            u += (g @ np.array([-0.6, 1.8 + 2.0 * max(0.0, 1 - food_local), -0.9])) * p[1]
        return u

    def step_allocation(self, g, food_local):
        h = 1e-3; eta = 0.04; grad = np.zeros(3)
        for k in range(3):
            e = np.eye(3)[k] * h
            pp = simplex_proj(np.clip(self.p + e, None, None))
            pm = simplex_proj(np.clip(self.p - e, None, None))
            grad[k] = (self.utility(pp, g, food_local) - self.utility(pm, g, food_local)) / (2 * h)
        self.p = simplex_proj(self.p + eta * grad)


def run(lambda_coupling=1.0, n_selfish=0, seed=7):
    rng = np.random.default_rng(seed)
    worms = [Worm(rng.uniform(5, 95), rng.uniform(3, 12)) for _ in range(40 - n_selfish)]
    worms += [Worm(rng.uniform(5, 95), rng.uniform(3, 12), selfish=True) for _ in range(n_selfish)]

    tower_col = None; cur_h = 0; max_cur_h = 0; first_tick = np.nan
    disp_total = 0; next_insect = 300
    logA = []; starve_A = []

    for t in range(1200):
        def avail(w):
            a = sum(np.exp(-((w.x - fx) ** 2 + (w.y - fy) ** 2) / (2 * 14 ** 2))
                    for fx, fy in [(30, 8), (75, 6)])
            return min(1.0, a * max(0.0, 1 - t / 500))  # patches rot away over ~500 ticks

        food = np.array([avail(w) for w in worms]); mean_food = float(food.mean())
        g = lambda_coupling * np.array([-0.6, 1.8 + 2.0 * max(0, 1 - mean_food), -0.9])

        for w in worms:
            w.step_allocation(g, avail(w))

        climb = np.array([w.p[1] for w in worms]); hungry = mean_food < 0.3
        if hungry: starve_A.append(float(np.mean(climb)))
        logA.append(float(np.mean(climb)))

        # tower self-assembly (first worm above-mean climbing investment)
        if tower_col is None and hungry and rng.random() < 0.25:
            hot = [i for i, c in enumerate(climb) if c > np.mean(climb)]
            if hot:
                w0 = worms[hot[rng.integers(len(hot))]]
                tower_col = int(np.clip(round(w0.x), 3, 97)); w0.in_tower = True; cur_h = 1
        if first_tick is np.nan and tower_col is not None: first_tick = t

        # attachment requires ABOVE-MEAN climbing investment (relative threshold)
        if tower_col is not None:
            for i, w in enumerate(worms):
                if abs(w.x - tower_col) < 3 and climb[i] > np.mean(climb) + 0.04 \
                        and not w.in_tower and rng.random() < 0.5 * climb[i]:
                    w.in_tower = True; cur_h += 1

        # insect hitchhiking: reach = tower height x mean climbing investment of members
        in_t = [i for i, w in enumerate(worms) if w.in_tower]
        max_cur_h = max(max_cur_h, cur_h)
        if tower_col is not None and t >= next_insect:
            reach = len(in_t) * (float(np.mean(climb[in_t])) if in_t else 0.2)
            if rng.random() < min(0.85, 0.1 + 0.4 * reach / 15):
                fx, fy = [(30, 8), (75, 6)][rng.integers(2)]
                for i in in_t:
                    w = worms[i]
                    w.x, w.y = rng.uniform(fx - 9, fx + 9), rng.uniform(max(3, fy - 2), min(14, fy + 3))
                    w.in_tower = False; disp_total += 1
                tower_col = None; cur_h = 0; next_insect = t + rng.integers(300, 500)

    return dict(first_tick=first_tick, max_cur_h=max_cur_h, disp=disp_total,
                meanA=float(np.mean(logA)), starve_A=float(np.mean(starve_A)) if starve_A else np.nan)


def sweep(**kw):
    runs = [run(seed=s, **kw) for s in range(10)]
    return {k: (np.nanmean([r[k] for r in runs]), np.nanstd([r[k] for r in runs])) for k in runs[0]}


if __name__ == "__main__":
    c = sweep(lambda_coupling=1.0, n_selfish=0)   # coupled clonal colony (MPI-AB-like)
    u = sweep(lambda_coupling=0.0, n_selfish=0)   # uncoupled control: no shared manifold
    ch = sweep(lambda_coupling=1.0, n_selfish=8)  # cheaters present

    print(f"{'scenario':<22} {'first tower':>14} {'max height':>13} {'dispersed':>12} {'mean p_A':>9}")
    for name, s in [('coupled colony', c), ('uncoupled λ=0', u), ('with cheaters', ch)]:
        ft = 'never' if np.isnan(s['first_tick'][0]) else f"{s['first_tick'][0]:.0f}±{s['first_tick'][1]:.0f}"
        print(f"{name:<22} {ft:>14} {s['max_cur_h'][0]:>7.1f}±{s['max_cur_h'][1]:<5.1f} "
              f"{s['disp'][0]:>6.1f}±{s['disp'][1]:<5.1f} {s['meanA'][0]:>9.2f}")

    print("\nMechanism check — coupling vs uniform allocation (attachment needs above-mean p_A):")
    for lam in [0.0, 0.5, 1.0, 2.0]:
        rs = [run(lambda_coupling=lam, seed=k) for k in range(6)]
        print(f"  λ={lam:.1f}: mean p_A={np.mean([r['meanA'] for r in rs]):.3f}, "
              f"max tower height={np.mean([r['max_cur_h'] for r in rs]):.1f}")

    try:
        import matplotlib; matplotlib.use('Agg')
        import matplotlib.pyplot as plt
        fig, axes = plt.subplots(1, 2, figsize=(12, 4.2))
        scen = ['coupled', 'uncoupled λ=0', 'cheaters']; cols = ['tab:blue', 'gray', 'tab:red']
        data = [c['disp'][0], u['disp'][0], ch['disp'][0]]
        errs = [c['disp'][1], u['disp'][1], ch['disp'][1]]
        axes[0].bar(scen, data, color=cols, yerr=errs, capsize=6)
        axes[0].set_ylabel('worms dispersed by insect hitchhiking')
        axes[0].set_title('Dispersal yield (mean±sd, 10 seeds)')

        lams = [0.0, 0.5, 1.0, 2.0]; mh = []; ma = []
        for lam in lams:
            rs = [run(lambda_coupling=lam, seed=k) for k in range(6)]
            mh.append(np.mean([r['max_cur_h'] for r in rs])); ma.append(np.mean([r['meanA'] for r in rs]))
        axes[1].plot(lams, mh, 'o-', label='max tower height')
        axes[1].plot(lams, ma, 's--', label='mean p_A')
        axes[1].set_xlabel('colony-intent coupling λ (SCAD manifold strength)')
        axes[1].set_title('Non-monotonic: too much shared intent → uniform p_A → stalled towers')
        axes[1].legend()
        plt.tight_layout(); plt.savefig('scad_towers_final.png', dpi=130)
        print("\nSaved scad_towers_final.png")
    except ImportError:
        pass
