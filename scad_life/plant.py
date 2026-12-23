"""SCAD Stage B — the plant: a 1D mass-spring crawler with force-capped muscles.

Controller/plant split kept strict (docs/20 §3, W3): this module knows nothing
about policies. Muscles actuate spring rest lengths along a traveling wave;
applied forces are clipped at F_MAX so the body has an EXECUTION floor —
saturated ticks and strain-tracking error are logged as the W3 diagnostic.
Physics: semi-implicit Euler, N_SUB substeps per control tick (deterministic cost).
"""

import numpy as np


class CrawlerPlant:
    """N_SEG point masses in a line, springs + actuated muscles between neighbors."""

    N_SEG = 9                 # -> N_MUS = 8 muscles (one per adjacent pair)
    L0 = 1.5                  # spring rest length
    K_S = 12.0                # spring stiffness — RETUNED three times: K=200 always
                              # saturated; K=30 ~60% saturation at A_MAX=0.25;
                              # K=15 responsive but crawl speed too slow to reach
                              # targets in an episode. K=12 + heavier damping keeps
                              # strains under the F_MAX cap with real headroom.
    C_S = 6.0                 # neighbor damping — heavier: tracking lag was what
                              # pushed strains past the F_MAX ceiling at low K_S
    F_MAX = 6.0               # muscle force ceiling (W3 floor — cannot practice under)
    B_FRIC_FWD = 0.25         # ANISOTROPIC friction: resistance moving +x.
                              # RETUNED from 0.5/2.0 (ratio 4): rectified creep was
                              # ~0.016/tick open-loop, too slow to reach targets in
                              # an episode even with learning. Ratio 12 gives ~3-5x
                              # more authority per stroke without touching F_MAX.
    B_FRIC_BACK = 3.0         # ... vs -x. Isotropic friction gave EXACTLY zero net
                              # drift for every traveling-wave configuration (verified
                              # in debug_crawl.py): symmetric viscous damping cannot
                              # rectify periodic actuation. Directional anchoring is
                              # how real crawlers work (setae) — this is the plant's
                              # W3-adjacent design choice, not a fudge.
    DT_SUB = 0.02             # physics substep
    N_SUB = 4                 # substeps per control tick -> dt_tick = 0.08
    OMEGA = np.pi / 4         # oscillator angular frequency (period 8 ticks)
    A_MAX = 0.35              # RETUNED: modulation depth sets crawl speed in the
                              # rectification regime; 0.2 was ~0.02/tick (targets
                              # unreachable), 0.35 gives ~4-8x more authority

    def __init__(self, rng, x0=0.0, f_max=None, b_fwd=None, b_back=None,
                 k_s=None, motor_noise=0.0):
        """Stage C: keyword overrides instantiate the ROBOT body variant.

        Defaults reproduce the sim crawler exactly; Stage C passes tighter specs
        (lower F_MAX = harder W3 floor, per F1''s finding that learned gaits spend
        execution margin) plus motor noise for Theorem III's variance term.
        """
        self.rng = np.random.default_rng(rng) if isinstance(rng, int) else rng
        n = self.N_SEG
        # instance-level overrides of the class constants (step()/set_muscle_commands
        # already read via self.*, so no other code changes needed)
        self.F_MAX = float(f_max) if f_max is not None else CrawlerPlant.F_MAX
        self.B_FRIC_FWD = float(b_fwd) if b_fwd is not None else CrawlerPlant.B_FRIC_FWD
        self.B_FRIC_BACK = float(b_back) if b_back is not None else CrawlerPlant.B_FRIC_BACK
        self.K_S = float(k_s) if k_s is not None else CrawlerPlant.K_S
        self.motor_noise = float(motor_noise)
        self.x = np.array([x0 + i * self.L0 for i in range(n)], dtype=float)
        self.v = np.zeros(n)
        self.m = 1.0
        # commanded rest lengths (set by controller each tick)
        self.r_cmd = np.full(n - 1, self.L0)
        # W3 diagnostics accumulators (saturation counted per SUBSTEP)
        self.sat_substeps = 0
        self.total_ticks = 0
        self.strain_err_acc = 0.0

    @property
    def n_mus(self):
        return self.N_SEG - 1

    def center_of_mass(self):
        return float(np.mean(self.x))

    # ---------------------------------------------------------------- control input
    def set_muscle_commands(self, amps, tick):
        """amps[j] in [-1,1]: commanded rest-length modulation for muscle j.

        Traveling-wave phase phi_j = -j * 2pi/N_MUS so the contraction wave runs
        toward +x (peristaltic crawl direction). motor_noise > 0 injects real-
        hardware-style actuation jitter (Stage C: Theorem III variance term).
        """
        phis = np.arange(self.n_mus) * (-2.0 * np.pi / self.n_mus)
        mod = amps * self.A_MAX * np.sin(self.OMEGA * tick + phis)
        if self.motor_noise > 0.0:
            mod = mod + self.rng.normal(0.0, self.motor_noise, size=self.n_mus)
        self.r_cmd = self.L0 * (1.0 + mod)

    # ---------------------------------------------------------------- physics
    def step(self, tick):
        """Advance one control tick: N_SUB semi-implicit Euler substeps.

        The actuated spring IS the muscle (v1 simplification): strain force is
        clipped at F_MAX and that clipped value propagates — so saturation means
        the plant physically cannot execute the command (W3 floor).
        """
        n = self.N_SEG
        for _ in range(self.N_SUB):
            dt = self.DT_SUB
            f = np.zeros(n)
            d = np.diff(self.x)                     # current distances
            strain = d - self.r_cmd                 # >0 stretched, <0 compressed
            force_spring = self.K_S * strain        # pulls together when stretched
            self.sat_substeps += int(np.count_nonzero(np.abs(force_spring) > self.F_MAX))
            # SIGN CONVENTION (bug fix): strain > 0 means stretched, so the spring
            # pulls segment i TOWARD i+1: f[i] += k*strain, reaction on i+1 is -.
            # The earlier inverted signs were masked by F_MAX clipping at K_S=200
            # and diverged exponentially once springs softened to K_S=30.
            for j in range(self.n_mus):
                fm = float(np.clip(force_spring[j], -self.F_MAX, self.F_MAX))
                f[j] += fm        # stretched spring pulls i toward i+1
                f[j + 1] -= fm    # equal and opposite on segment i+1
            # neighbor damping (antisymmetric): resisting separation damps apart
            dv = np.diff(self.v)
            fd = self.C_S * dv
            for j in range(self.n_mus):
                f[j] += fd[j]
                f[j + 1] -= fd[j]
            # anisotropic ground friction: backward motion costs 4x more than forward
            fwd = (self.v > 0).astype(float)
            B_loc = self.B_FRIC_FWD + (self.B_FRIC_BACK - self.B_FRIC_FWD) * (1.0 - fwd)
            f -= B_loc * self.v                      # rectifies actuation into creep
            self.v += dt * f / self.m               # semi-implicit Euler
            self.x += dt * self.v
        self.total_ticks += 1
        # strain-tracking error: how far the plant is from commanded rest lengths
        d = np.diff(self.x)
        err = float(np.mean(np.abs(d - self.r_cmd)) / self.L0)
        self.strain_err_acc += err

    def w3_stats(self):
        """Execution-floor diagnostics: saturation fraction + mean strain error.

        High saturation = the plant is too weak to carry out commanded actions;
        that is W3, and unlike W2 it cannot be trained away — it sets a floor.
        """
        return {
            "saturation_fraction": float(np.clip(
                self.sat_substeps / max(1.0, self.total_ticks * self.N_SUB), 0.0, 1.0)),
            "mean_strain_error": self.strain_err_acc / max(1, self.total_ticks),
        }
