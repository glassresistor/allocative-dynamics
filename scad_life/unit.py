"""SCAD Stage A — AllocativeUnit: one cell as a complete allocator (P1).

Each unit runs U = Eval o Sample o Integrate over an allocation simplex
p = {forage, store, grow}, with MAP-style eligibility traces gating plasticity.
N3 is implemented here in its policy-coordinate form (v1); the full spatial
lattice version M_i <- beta*M_{i-1} - nu*M_i was verified separately in
digital_maps.py and is a planned upgrade once nesting exists (Stage B).
"""

import numpy as np

USES = ("forage", "store", "grow")  # allocation coordinates of the simplex

# Integration speed tuned so tau_loop = 4L + 2: at the bloom timescale
# (~20-40 ticks) W1 binds SELECTIVELY — small cells keep alpha > 1 and learn,
# large cells freeze. With v=0.25 everything froze late-run (degenerate map).
V_LATTICE = 0.5    # lattice units/tick (p_B channel)
T_SAMPLE = 2.0     # one noisy sampling event per cycle (P5: never sustained coherence)
TRACE_CAP = 2.0    # trace saturation so gating stays bounded


class AllocativeUnit:
    """A single SCAD unit (cell-scale allocator)."""

    @property
    def tau_loop(self):
        """W1 bookkeeping: loop time tau_loop = 2L/v + t_sample (docs/20 §1).

        A PROPERTY, not an attribute — cells grow L in _metabolize and the W1
        regime parameter must track current size. (Storing it at init caused
        grown cells to be judged on birth-time loop times: a real bug found by
        inconsistent w1_regime rows.)
        """
        return 2.0 * self.L / V_LATTICE + T_SAMPLE

    def __init__(self, rng, L=1.0, x=32.0, y=32.0, energy=None,
                 lineage="A0", depth=1, uses=USES):
        self.rng = rng
        self.L = float(L)                  # integration length (lattice units)
        self.x, self.y = float(x), float(y)
        self.lineage = lineage             # division-tree id, e.g. "A3.1"
        self.depth = int(depth)            # nesting level
        # allocation coordinates: Stage A cells use {forage,store,grow};
        # Stage B neurons/organs pass their own simplex (e.g. drive/brake/hold,
        # or child-gain channels). The allocator machinery is identical — that
        # identity across stages is the point of SCAD nesting (P1/P2).
        self.uses = tuple(uses)

        # economy state
        self.energy = float(energy if energy is not None else rng.uniform(8.0, 14.0))
        self.storage = 0.0                 # buffered surplus (store action)
        self.age = 0
        self.alive = True
        self.n_divisions = 0

        # allocation policy + eligibility traces (N3/N6)
        self.p = np.full(len(self.uses), 1.0 / len(self.uses))
        self.M = np.zeros(len(self.uses))  # decaying, path-gated credit memory
        self.beta, self.nu = 0.95, 0.12 # trace propagation / fade rate ν
        self.eta = 0.03                    # plasticity rate (Theorem I bound applies)

        # retrospective evaluation pipeline (N5): action at t is graded against
        # its outcome on the world a few ticks later — never predictive.
        self._pending = None               # (action_idx, credit_sum, n_ticks_left)
        self._last_sample = None           # remembered sample for direct-credit callers

        # experienced-environment estimator: rolling buffer of local field value
        self.v_hist = []                   # last ~80 ticks of v at cell position
        self.tau_exp = float("nan")        # empirical autocorrelation time of own niche

    # ---------------------------------------------------------------- sampling
    def sample_action(self):
        """ONE noisy stochastic event per cycle (P5): Gumbel-max over log p.

        This is 'Sample' — a single candidate response, not sustained coherence
        and not exhaustive search. The index is remembered as _last_sample so
        direct-credit callers (NSN levels) can grade it without an eval window.
        """
        g = self.rng.gumbel(size=len(self.p)) + np.log(np.maximum(self.p, 1e-9))
        idx = int(np.argmax(g))
        self._last_sample = idx
        return idx

    # ---------------------------------------------------------------- plasticity
    def evaluate(self, r, action=None):
        """'Eval': grade an action retrospectively against its outcome.

        r is a normalized signed credit in roughly [-1, 1] (benefit minus cost,
        F_complete direction). Trace dynamics gate WHERE learning lands (N3);
        policy moves along the simplex toward the sampled use when credit flows
        (Theorem I: eta kept well below the stability bound).

        Action resolution chain: explicit `action` arg -> open eval window's
        action (Stage A path) -> unit's last sample (NSN direct-credit path).
        The old guard (`if self._pending is None: return`) silently dropped
        every direct call — that no-op was why all three NSN levels learned
        NOTHING in Stage B v1 despite correct-sign, correctly-scaled credit.
        """
        if action is None:
            if self._pending is not None:
                action = self._pending[0]
            else:
                action = getattr(self, "_last_sample", None)
        if action is None:
            return
        a = int(action)
        r = float(np.clip(r, -1.0, 1.0))

        # N3 trace update (policy-coordinate form): propagate toward higher-index
        # uses with decay, then inject the retrospective credit at the sampled use.
        self.M = self.beta * np.roll(self.M, 1)
        self.M[a] += r
        self.M = np.clip(self.M, -TRACE_CAP, TRACE_CAP)

        # trace-gated policy update: gate_i ~ |M_i| bounds interference (N6) —
        # learning concentrates on recently-used coordinates, so competing uses
        # do not overwrite each other.
        gate = np.minimum(1.0, np.abs(self.M) / TRACE_CAP)
        d = np.zeros(len(self.p))
        d[a] = 1.0
        self.p += self.eta * r * (d - self.p) * gate
        self.p = np.maximum(self.p, 1e-4)
        self.p /= self.p.sum()

    def push_credit(self, action_idx, credit):
        """Accumulate outcome evidence for the pending evaluation."""
        if self._pending is None:
            self._pending = [action_idx, float(credit), 0]
        else:
            a0, c0, n0 = self._pending
            # only the most recent action's credit stream matters in v1
            self._pending = [a0, c0 + credit, max(n0, 0)]

    def settle_pending(self):
        """Called when the evaluation window closes; returns True if evaluated."""
        if self._pending is not None:
            a, c, _ = self._pending
            self.evaluate(c / (1.0 + abs(c)))  # saturating normalization
            self._pending = None
            return True
        return False

    def schedule_eval(self, action_idx, delay):
        """Open an evaluation window: outcome will be graded `delay` ticks later."""
        self._pending = [action_idx, 0.0, int(delay)]

    # ---------------------------------------------------------------- diagnostics
    def alpha_with(self, tau_env):
        """W1 regime parameter for a given experienced environment timescale."""
        return float(tau_env) / self.tau_loop

    def update_tau_exp(self):
        """Estimate the e-folding autocorrelation time of this unit's own niche.

        P3 premise check (docs/20 §5): does tau_env experienced by a unit scale
        with its size? Large cells average over more patches, so their local
        field should decorrelate more slowly — that is exactly the k-fold
        self-similar-timescale premise N4 relies on. Shared implementation in
        metrics.e_folding_time (Stage B levels use it directly).
        """
        from .metrics import e_folding_time
        self.tau_exp = e_folding_time(self.v_hist[-80:])
