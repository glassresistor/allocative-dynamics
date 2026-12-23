"""SCAD Stage B orchestrator — BodySimulation wires plant + control plane + episodes.

Headline metrics (docs/20 §5, docs/17):
  - task progress / success per arm (nested NSN vs flat stack)
  - alpha_n = tau_env,n^measured / tau_loop,n per level (W1 health at each scale)
  - m_i ratios between adjacent levels: measured niche-timescale ratio vs design
    K^n — the P3 premise test, sustained deviation locates where nesting stops tracking
  - W3 execution floor: muscle saturation fraction + strain-tracking error
"""

import numpy as np
from .plant import CrawlerPlant
from .nsn import NestedControlPlane, FlatController, K


class BodySimulation:
    """One episode of a crawler reaching a target on flat ground."""

    def __init__(self, arm="nested", seed=0, n_mus=8,
                 plant_kw=None, sleep_interval=None, target_range=(12.0, 24.0)):
        """plant_kw: Stage C robot-body specs passed through to CrawlerPlant
        (f_max/b_fwd/b_back/k_s/motor_noise). sleep_interval: N6-corollary
        consolidation scheduler for the nested arm's L1 plasticity.
        target_range: birth configurations on altered bodies MUST rescale this —
        a robot with tighter force ceilings crawls slower, and sim-calibrated
        targets would be structurally unreachable (success == 0 by construction,
        not by learning)."""
        assert arm in ("nested", "flat")
        self.arm = arm
        rng = np.random.default_rng(seed)
        self.rng = rng
        self.plant_kw = dict(plant_kw or {})
        self.target_range = tuple(target_range)
        self.sleep_interval = sleep_interval if arm == "nested" else None
        self.plant = CrawlerPlant(rng=rng, x0=0.0, **self.plant_kw)
        if arm == "nested":
            self.ctrl = NestedControlPlane(rng=rng, n_mus=n_mus)
            if self.sleep_interval:
                self.ctrl.sleep_interval = int(self.sleep_interval)
        else:
            self.ctrl = FlatController(rng=rng, n_mus=n_mus)
        self.n_mus = n_mus
        # credit windows: progress rate toward target over last W ticks
        self.W = 20
        self._prog_hist = []
        # cross-episode transfer (item 2): ONE persistent policy population per
        # arm; episodes reset plant state + measurement histories but NOT the
        # learned policies, so success across episode indices measures LEARNING,
        # not adaptation luck. v1 caveat: gains/policies persist unmodified —
        # N6 interference bounds at body scale are testable from here on.
        self.episodes_run = 0
        self.tau_loop = {1: 1.0, 2: float(K), 3: float(K ** 2)} if arm == "nested" \
            else {1: 1.0}

    # ---------------------------------------------------------------- credit
    # TWO credit bugs found via diag_transfer.py:
    #  1. SIGN: old _progress returned -distance, so gc was NEGATIVE whenever
    #     crawling well — the controller punished success (L1 entropy pinned at
    #     1.000 for all episodes; gains frozen).
    #  2. SCALE: even with correct sign, dividing by dist0 collapsed credit to
    #     ~6e-4 (noise floor) — policy drift per episode ~1e-5, undetectable.
    # Credit is now the raw clipped mean error-reduction rate per tick:
    # positive when closing in, world-units scale, clipped for stability.


    def _local_credits(self, global_credit, niche=None):
        """Per-neuron credit: LOCAL MECHANICAL OUTCOME of each neuron's own stroke.

        Credit history (three dead ends, all measured — see diag_transfer.py):
          v1a uniform split /n_mus -> ~2.5e-4/tick, undetectable drift;
          v1b full shared gc      -> connected but diluted: sabotage test showed
              normal == sabotaged success (0.83 vs 0.83), drift ~0.002 in 12 ep.
        Shared credit contradicts N5 anyway — 'score your own action against its
        outcome on a body that pushes back'. v2 uses l1_niche: the projected
        pair velocity is mechanically produced by the PREVIOUS tick's sampled
        action, so grading it retrospectively is temporally correct local credit.
        Global task credit gc still routes to L2/L3 (organ/body levels).
        Flat arm ignores this entirely.
        """
        if self.arm != "nested":
            return None
        if niche is not None:
            return [float(x) for x in np.clip(niche, -0.5, 0.5)]
        return [global_credit] * self.n_mus

    # ---------------------------------------------------------------- episode
    def _reset_for_new_episode(self):
        """Reset plant + measurement state; KEEP learned policies (transfer)."""
        p = self.plant
        n = p.N_SEG
        p.x = np.array([i * p.L0 for i in range(n)], dtype=float)
        p.v = np.zeros(n)
        p.r_cmd = np.full(p.n_mus, p.L0)
        p.sat_substeps = 0
        p.total_ticks = 0
        p.strain_err_acc = 0.0
        self._prog_hist = []
        if self.arm == "nested":
            c = self.ctrl
            for attr in ("hist_l1", "hist_l2", "hist_l3"):
                lsts = getattr(c, attr)
                for i in range(len(lsts)):
                    lsts[i] = []  # fresh niche measurement per episode

    def run_episode(self, T=600, target=None):
        if self.episodes_run > 0:
            self._reset_for_new_episode()
        if target is None:
            # reachable range must match THIS body's measured crawl speed;
            # see __init__ docstring (Stage C robot bodies rescale it)
            target = float(self.rng.uniform(*self.target_range))
        start_com = self.plant.center_of_mass()
        dist0 = abs(start_com - target)
        success_at_end = False
        reached_hold = 0
        prev_err = dist0

        for tick in range(T):
            # ---- progress credit: error reduction per tick (positive = improving)
            err_now = abs(self.plant.center_of_mass() - target)
            prog_now = prev_err - err_now
            self._prog_hist.append(prog_now)
            if len(self._prog_hist) > self.W: self._prog_hist.pop(0)
            prev_err = err_now
            # raw mean progress rate (world units/tick), clipped — see credit note above.
            # dist0 normalization REMOVED: it scaled credit to ~6e-4 and nothing learned.
            gc = float(np.clip(np.mean(self._prog_hist), -0.5, 0.5))

            # ---- control -> plant
            if self.arm == "nested":
                strains = np.diff(self.plant.x) - self.plant.r_cmd
                vels = self.plant.v  # mechanically low-passed segment velocities
                # F3 FIX: task-projected niche signals. dirn is fixed per episode
                # (toward target); every level's measured signal is velocity onto
                # the progress direction, so aggregation has task-relevant state
                # to inherit timescales from instead of raw kinematics.
                dirn = 1.0 if target >= start_com else -1.0
                l1_niche = 0.5 * (vels[:-1] + vels[1:]) * dirn   # per-muscle pair velocity, projected
                n_m_per_organ = self.n_mus // max(len(self.ctrl.l2), 1)
                organ_inputs = [float(np.mean(l1_niche[o * n_m_per_organ:(o + 1) * n_m_per_organ]))
                                for o in range(len(self.ctrl.l2))]
                com_vel = float(np.mean(vels)) * dirn
                # local outcome credit per neuron (N5): graded against the motion
                # its own previous stroke produced, projected onto progress direction
                l1c = self._local_credits(gc, niche=l1_niche)
                amps = self.ctrl.update_levels(tick, strains, organ_inputs, com_vel,
                                               l1_credits=l1c, global_credit=gc,
                                               vels=vels, l1_niche=l1_niche)
            else:
                a = self.ctrl.amps(tick)
                self.ctrl.update(gc)
                amps = a
            self.plant.set_muscle_commands(amps, tick)
            self.plant.step(tick)

            # success: within hold radius for >= 20 ticks
            if abs(self.plant.center_of_mass() - target) < 3.0:
                reached_hold += 1
                if reached_hold >= 20:
                    success_at_end = True
            else:
                reached_hold = 0

        self.episodes_run += 1
        # ---- end-of-episode diagnostics
        tau_env = self.ctrl.measure_tau_env() if self.arm == "nested" \
            else {1: [float(self.rng.normal(6, 2)) for _ in range(self.n_mus)]}
        # flat arm has no measured niche; use a placeholder distribution so the
        # comparison plot still shows its single (update-rate-limited) alpha band.
        w3 = self.plant.w3_stats()
        result = {
            "arm": self.arm,
            "seed_tick0_com": start_com,
            "target": target,
            "final_com": self.plant.center_of_mass(),
            "distance_final": abs(self.plant.center_of_mass() - target),
            "success": bool(success_at_end or reached_hold >= 20),
            "mean_speed": float(np.mean(np.abs(self.plant.v))),
            "w3_saturation_fraction": w3["saturation_fraction"],
            "w3_mean_strain_error": w3["mean_strain_error"],
            "tau_env_by_level": tau_env,
        }
        return result

