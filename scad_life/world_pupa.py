"""SCAD Stage A — pupal world: many cells in a stochastic, independent-dynamics
resource field under metabolic scarcity (N5's 'body that pushes back').

The environment is NOT scripted and NOT learnable in closed form: blooms appear
and die as an independent Poisson-marked process with exponential lifetimes,
plus OU noise. Cells compete for the same patches, so one cell's policy changes
the resource landscape other cells experience — evaluation is retrospective
against outcomes on a system with dynamics the controller cannot determine.
"""

import numpy as np
from .unit import AllocativeUnit, USES


class Bloom:
    __slots__ = ("x", "y", "val", "born", "life")

    def __init__(self, x, y, val, born, life):
        self.x, self.y, self.val = float(x), float(y), float(val)
        self.born, self.life = int(born), float(life)

    @property
    def alive(self):
        return True  # removal handled by the world sweep; kept explicit for clarity


class PupaWorld:
    """Torus world with a stochastic bloom field and an N-cell population."""

    SIGMA = 10.0         # spatial width of a bloom: large enough that crossing
                          # one takes tens of ticks, so niche autocorrelation is
                          # bloom-limited rather than movement-limited
    BLOOM_LAMBDA = 0.25  # fewer blooms (independent Poisson dynamics)
    TAU_BLOOM = 80.0     # mean bloom lifetime -> slow environmental timescale
    OU_MU, OU_SIGMA = -0.40, 0.06   # negligible fast perturbation (std ~0.07)

    def __init__(self, seed=7, size=64, n_cells=32, scarcity=1.0,
                 max_L=8.0, div_threshold=20.0):
        self.rng = np.random.default_rng(seed)
        self.size = float(size)
        self.max_L = float(max_L)
        self.div_threshold = float(div_threshold)

        # scarcity scales metabolic income down (and maintenance stays fixed):
        #   scarcity=1.0 -> normal;  scarcity=3.0 -> harsh pupal economy.
        self.c_in = 1.8 / scarcity
        self.scarcity = float(scarcity)
        self.E_MAX_BASE = 60.0   # energy ceiling scales with size (see _metabolize)

        self.blooms = []
        self.cells = {}
        self.tick = 0
        self.events = []          # division/death log: (tick, kind, lineage, L, E)
        self._next_id = 0
        self._ou = np.zeros((int(size), int(size)))

        for i in range(n_cells):
            x = self.rng.uniform(0, size)
            y = self.rng.uniform(0, size)
            u = AllocativeUnit(self.rng, L=self.rng.uniform(1.0, 3.0),
                               x=x, y=y, lineage=f"A{i}",
                               energy=self.rng.uniform(25.0, 40.0))
            # pupal yolk reserve: stored surplus drawn on when energy dips
            u.storage = float(self.rng.uniform(3.0, 6.0))
            self.cells[i] = u
        self.n_alive = n_cells

    # ---------------------------------------------------------------- field
    def _torus_dist2(self, dx, dy):
        s = self.size
        dx = dx - s * np.round(dx / s)
        dy = dy - s * np.round(dy / s)
        return dx * dx + dy * dy

    def step_field(self):
        """Independent-dynamics update: Poisson blooms, exponential lifetimes, OU noise.

        The field is rasterized ONCE per tick onto a grid so every cell lookup
        is O(1) — without this the loop is O(cells x blooms) in Python and any
        nontrivial population makes the run unusable (learned the hard way).
        """
        t = self.tick
        n_new = self.rng.poisson(self.BLOOM_LAMBDA)
        for _ in range(n_new):
            life = self.rng.exponential(self.TAU_BLOOM) + 4.0
            self.blooms.append(Bloom(self.rng.uniform(0, self.size),
                                     self.rng.uniform(0, self.size),
                                     self.rng.uniform(1.0, 3.0), t, life))
        self.blooms = [b for b in self.blooms if t - b.born < b.life]

        # OU noise field (fast component)
        z = self.rng.normal(0.0, 1.0, size=(int(self.size), int(self.size)))
        self._ou = self.OU_MU * self._ou + self.OU_SIGMA * z

        # rasterize bloom kernels onto the grid (vectorized over blooms)
        gx, gy = np.meshgrid(np.arange(int(self.size)), np.arange(int(self.size)), indexing="ij")
        v_grid = np.zeros_like(gx, dtype=float)
        cut2 = (4 * self.SIGMA) ** 2
        for b in self.blooms:
            d2 = self._torus_dist2(gx - b.x, gy - b.y)
            mask = d2 < cut2
            v_grid[mask] += b.val * np.exp(-d2[mask] / (2.0 * self.SIGMA ** 2))
        self.v_grid = np.clip(v_grid + self._ou, 0.0, None)

    def field_value(self, x, y):
        """v(x,y,t) from the per-tick rasterized grid (nearest-neighbor lookup)."""
        ix = int(round(x)) % int(self.size)
        iy = int(round(y)) % int(self.size)
        return float(self.v_grid[ix, iy])

    # ---------------------------------------------------------------- cell step
    def _move_toward_richness(self, u):
        """Forage action: biased random walk up the local field gradient."""
        best, bx, by = -1e9, u.x, u.y
        for dx in (-1.0, 0.0, 1.0):
            for dy in (-1.0, 0.0, 1.0):
                if dx == 0 and dy == 0:
                    continue
                nx, ny = u.x + dx, u.y + dy
                v = self.field_value(nx, ny)
                if v > best:
                    best, bx, by = v, nx, ny
        # movement tuned so experienced tau_env is BLOOM-limited (~tens of ticks)
        # rather than exploration-limited: at step ~0.3L cells crossed patches
        # every ~15 ticks, making W1 freeze everyone regardless of size.
        # Bloom coverage (SIGMA=10, ~20 active blooms) is high enough that slow
        # foragers still find resources — scarcity pressure comes from the
        # economy, not from starvation-by-navigation.
        step = min(0.8, 0.20 * u.L) * (1.0 + 0.2 * self.rng.normal())
        ddx, ddy = bx - u.x, by - u.y
        nrm = np.hypot(ddx, ddy)
        if nrm > 1e-9:
            u.x += step * ddx / nrm
            u.y += step * ddy / nrm
        u.x %= self.size
        u.y %= self.size

    def _metabolize(self, u, action, frozen=False):
        """Energy economy: intake ~ v(pos) * L^1.5 (bigger cells gather more),
        maintenance ~ L with a density tax, growth costs a lump sum and is
        AFFORDABILITY-GATED (never suicide) and blocked when the W1 loop is
        frozen (a cell whose learning channel has closed cannot invest blindly).
        Returns net delta and gross gain."""
        v = self.field_value(u.x, u.y)
        intake = self.c_in * v * (u.L ** 1.5) / max(self.max_L, 1.0) ** 1.5 * 4.0
        # density-dependent maintenance: quadratic in crowding so early game is
        # survivable (linear tax at n=32 caused a synchronous near-zero death
        # cascade — everyone hovered below waterline and died together)
        crowd = min(1.0, len(self.cells) / 64.0) ** 2
        maint = (0.12 * u.L + 0.05) * (1.0 + 3.0 * crowd)
        delta = -maint
        gross = intake

        if action == 0:      # forage: move and harvest locally (best multiplier)
            self._move_toward_richness(u)
            v_new = self.field_value(u.x, u.y)
            extra = self.c_in * max(v_new - v, 0.0) * (u.L ** 1.5) / max(self.max_L, 1.0) ** 1.5
            gross += extra
            delta += intake + extra
        elif action == 1:    # store: bank surplus at 80% efficiency, no movement
            u.storage = min(u.storage + 0.4 * intake, 6.0)
            delta += 0.8 * intake - maint * 0.5   # cheaper to sit still
        else:                # grow: pay for mass; raises future intake and tau_loop
            cost = 1.2 * u.L + 0.5
            if not frozen and u.energy > cost and u.L < self.max_L:
                delta += intake - maint - cost
                u.L = min(u.L + 0.3, self.max_L)
            else:
                delta += intake - maint   # cannot afford / channel closed: no investment
        return delta, gross

    POP_CAP = 400  # hard cap: keeps the run tractable and makes space a real resource

    def _maybe_divide(self, key, u):
        # division threshold scales with size so growth does not trivially outpace it
        thresh = self.div_threshold + 3.0 * u.L
        if len(self.cells) >= self.POP_CAP:
            return
        if u.energy >= thresh and u.L < self.max_L * 0.95:
            parent = u.lineage
            child_id = f"{parent}.{u.n_divisions}"
            u.n_divisions += 1
            # children inherit a mutated policy simplex (Dirichlet jitter) and half energy
            mut_p = self.rng.dirichlet(np.maximum(u.p * 8.0, 1e-3))
            e_child = 0.5 * (u.energy - self.div_threshold * 0.4)
            u.energy *= 0.5
            for cx_off in (-0.7, 0.7):
                cid = self._next_id
                self._next_id += 1
                child = AllocativeUnit(
                    self.rng,
                    L=max(0.8, min(self.max_L, u.L + self.rng.normal(0.0, 0.4))),
                    x=(u.x + cx_off) % self.size, y=u.y % self.size,
                    energy=e_child, lineage=child_id, depth=u.depth)
                child.p = mut_p.copy()
                self.cells[cid] = child
            self.events.append((self.tick, "divide", parent, u.L, e_child))

    # ---------------------------------------------------------------- main loop
    def run(self, n_ticks=1500, log_every=25, eval_delay=3):
        history = []
        for t in range(n_ticks):
            self.tick = t
            self.step_field()

            keys = list(self.cells.keys())
            frozen_now = {}
            for key in keys:
                u = self.cells[key]
                if not u.alive:
                    continue
                u.age += 1

                # W1 gate: alpha < 1 freezes the learning channel (docs/20 §3).
                tau_env_local = max(u.tau_exp, 8.0) if np.isfinite(u.tau_exp) else self.TAU_BLOOM
                frozen = u.alpha_with(tau_env_local) < 1.0
                frozen_now[key] = frozen

                action = u.sample_action()
                delta, gross = self._metabolize(u, action, frozen=frozen)
                u.energy += delta

                # Retrospective evaluation window (N5): open a window on the
                # sampled action; accumulate outcome credits for `eval_delay`
                # ticks, then grade against F_complete direction.
                if not frozen:
                    if u._pending is None:
                        u.schedule_eval(action, eval_delay)
                    r = delta / max(1.0, abs(gross) + maint_scale(u))
                    u.push_credit(action, r)
                    u._pending[2] -= 1
                    if u._pending[2] <= 0:
                        a, c, _ = u._pending
                        u.evaluate(c / (1.0 + abs(c)))
                        u._pending = None

                # niche timescale estimator every few ticks (P3 premise measurement)
                v_now = self.field_value(u.x, u.y)
                if len(u.v_hist) == 0 or t % 2 == 0:
                    u.v_hist.append(v_now)
                    if len(u.v_hist) > 120:
                        u.v_hist.pop(0)
                if t % 10 == 9 and not frozen:
                    u.update_tau_exp()

            # energy ceiling (size-scaled) + yolk draw BEFORE the death check,
            # so reserves can actually save a cell that dips below zero
            alive_keys = [k for k in keys if self.cells[k].alive]
            e_cap = (self.E_MAX_BASE + 8.0 * max(self.cells[k].L for k in alive_keys)
                     if alive_keys else self.E_MAX_BASE)
            for key in alive_keys:
                u = self.cells[key]
                u.energy = min(u.energy, e_cap)
                if u.storage > 0:
                    draw = min(u.storage, max(0.0, -u.energy))
                    if draw > 0:
                        u.storage -= draw
                        u.energy += draw * 0.9   # buffered energy costs a little on use

            # death / division (after reserves are available)
            for key in keys:
                u = self.cells[key]
                if not u.alive:
                    continue
                if u.energy < 0.0:
                    u.alive = False
                    self.events.append((t, "death", u.lineage, u.L, u.energy))
                elif t % 5 == 4 and not frozen_now.get(key, False):
                    self._maybe_divide(key, u)

            self.cells = {k: v for k, v in self.cells.items() if v.alive}
            self.n_alive = len(self.cells)

            if t % log_every == 0 or t == n_ticks - 1:
                history.append(self.snapshot(t))
        return history

    def snapshot(self, t):
        alive = list(self.cells.values())
        if not alive:
            return {"tick": int(t), "n": 0, "mean_L": float("nan"), "std_L": float("nan"),
                    "mean_E": float("nan"), "policy_var": float("nan"),
                    "alpha_mean": float("nan"), "alpha_min": float("nan"),
                    "tau_exp_median": float("nan")}
        Ls = np.array([u.L for u in alive])
        Es = np.array([u.energy for u in alive])
        Ps = np.stack([u.p for u in alive])
        taus_exp = np.array([u.tau_exp for u in alive], dtype=float)
        alphas = np.array([
            (u.tau_exp if np.isfinite(u.tau_exp) else self.TAU_BLOOM) / u.tau_loop
            for u in alive])
        return {
            "tick": int(t),
            "n": len(alive),
            "mean_L": float(Ls.mean()),
            "std_L": float(Ls.std()),
            "mean_E": float(Es.mean()),
            "policy_var": float(np.var(Ps, axis=0).sum()),   # differentiation index
            "alpha_mean": float(alphas.mean()),
            "alpha_min": float(alphas.min()),
            "tau_exp_median": float(np.nanmedian(taus_exp)) if np.any(np.isfinite(taus_exp)) else float("nan"),
        }


def maint_scale(u):
    return 0.12 * u.L + 0.05
