"""SCAD Stage B — control planes: Nested Self-Modeling Networks vs. flat stack.

NESTED arm (docs/21 NSN class), with K=2 and n_mus=8 so every level divides
exactly (no top-channel hacks needed):
  L1  8 neurons, one per muscle, uses={drive,brake,hold}, update EVERY tick
  L2  4 organs x 2 muscles; policy = gain vector over its children, applied
element-wise and renormalized to sum K each refresh (every K ticks).
      P2 parent model = mean of children's policies + correction: stored as a
      running diagnostic here.
  L3  2 body units x 2 organs; same element-wise gain rule, every K^2 ticks.
The staggered periods ARE the k-fold timescale structure P3 needs for the
k^n cancellation; measured per-level niche autocorrelations decide if it holds.

FLAT arm (docs/07 diagnosis test): one weight vector w in R^8, single update
rate, no levels, no staggered timescales. Same plant physics — control is the
ONLY difference between arms.
"""

import numpy as np
from .unit import AllocativeUnit

K = 2  # nesting factor (P3): design ratio tau_loop,n+1 / tau_loop,n = K


def _gumbel_sample(rng, p):
    """ONE noisy stochastic event per cycle (P5): Gumbel-max over log policy."""
    g = rng.gumbel(size=len(p)) + np.log(np.maximum(p, 1e-9))
    return int(np.argmax(g))


class NestedControlPlane:
    """Three-level NSN over n_mus muscles (default 8 -> organs of 2, body of 2)."""

    def __init__(self, rng, n_mus=8):
        self.rng = np.random.default_rng(rng) if isinstance(rng, int) else rng
        assert n_mus % (K ** 2) == 0, "need n_mus divisible by K^2 for exact nesting"
        self.n_mus = n_mus
        self.k = K
        # level 1: neurons
        self.l1 = [AllocativeUnit(self.rng, uses=("drive", "brake", "hold"),
                                   lineage=f"N{j}") for j in range(n_mus)]
        n_organs = n_mus // K
        # level 2: organs (gain channels over their K muscles)
        self.l2 = [AllocativeUnit(self.rng, uses=tuple(range(K)),
                                   lineage=f"O{o}") for o in range(n_organs)]
        # level 3: body units (gain channels over their K organs)
        n_body = max(1, n_organs // K)
        self.l3 = [AllocativeUnit(self.rng, uses=tuple(range(K)),
                                   lineage=f"B{b}") for b in range(n_body)]
        # exact element-wise mappings
        self.mus2organ = np.array([j // K for j in range(n_mus)])       # muscle -> organ
        self.organ2body = np.array([o // n_body for o in range(n_organs)]) if n_body else None
        # piecewise-constant gains refreshed on each level's boundary
        self.gain_child = {o: np.full(K, float(K)) for o in range(n_organs)}
        self._body_gain = {}  # body unit -> gain vector over its organs
        # Stage C consolidation scheduler (N6 corollary): sleep_interval > 0 puts
        # L1 plasticity into batched mode — credits accumulate across ticks and
        # apply as a mean at each boundary, serializing interference the way an
        # offline consolidation phase would. None = online (Stage B behavior).
        self.sleep_interval = None
        self._credit_buf = [[] for _ in range(n_mus)]
        # P2 diagnostic: running mean of children's policies per organ
        self.parent_model = {o: np.zeros(K) for o in range(n_organs)}
        self.t = 0
        # niche signal histories (P3 premise measurement)
        self.hist_l1 = [[] for _ in range(n_mus)]      # muscle strain
        self.hist_l2 = [[] for _ in range(len(self.l2))]  # organ input aggregate
        self.hist_l3 = [[] for _ in range(len(self.l3))]  # body COM velocity

    # ---------------------------------------------------------------- per-tick drive
    def raw_outputs(self):
        """L1 neurons sample drive/brake/hold -> raw command in {-0.8, 0, +0.8}.

        BUG FIX (found via sabotage test): this used the module-level _gumbel_sample
        helper instead of u.sample_action(), so units never recorded _last_sample —
        evaluate()'s fallback chain hit None and every L1 credit update was dropped
        (policy drift exactly 0.0000 after 24 episodes; inverted-credit sabotage
        changed nothing). sample_action() is the same Gumbel-max event per P5.
        """
        vals = np.array([0.8, -0.8, 0.0])
        return np.array([vals[u.sample_action()] for u in self.l1])

    # ---------------------------------------------------------------- level updates
    def update_levels(self, tick, strains, organ_inputs, com_vel,
                      l1_credits=None, global_credit=0.0, vels=None, l1_niche=None):
        """Advance staggered levels; returns effective muscle amplitudes.

        Credit routing (v1 simplification, documented in REPORT): L1 neurons get
        their local progress share; organs the mean of children's credits;
        body units the global task credit. Trace gating (N3/N6) shapes WHERE
        updates land — spatial eligibility propagation is a Stage C item.
        """
        self.t = tick
        organ_inputs = np.asarray(organ_inputs, dtype=float)  # caller may pass a list
        # niche histories every 2 ticks (P3 measurement). Priority order:
        #   l1_niche: TASK-PROJECTED signal (velocity onto progress direction) —
        #     the F3 fix: organ/neuron niches defined by task-relevant aggregate
        #     state instead of raw kinematics, so aggregation has a chance to
        #     inherit timescales rather than just average them away.
        #   vels: mechanically low-passed segment velocity (strain is oscillator-
        #     frequency white noise at sample resolution — measured tau_env=1).
        #   strains: last-resort fallback for old callers/tests.
        if tick % 2 == 0:
            for j in range(self.n_mus):
                h = self.hist_l1[j]
                if l1_niche is not None:
                    sig = float(l1_niche[j])
                elif vels is not None:
                    sig = float(vels[j])
                else:
                    sig = float(strains[j])
                h.append(sig)
                if len(h) > 80: h.pop(0)
            for o in range(len(self.l2)):
                h = self.hist_l2[o]
                # organ_inputs is already per-organ (caller aggregates its muscles)
                h.append(float(organ_inputs[o]))
                if len(h) > 80: h.pop(0)
            for b in range(len(self.l3)):
                h = self.hist_l3[b]
                h.append(float(com_vel))
                if len(h) > 80: h.pop(0)

        # ---- L1: grade the LAST sampled action against local credit, then sample
        #      this cycle's outputs (P5; grading precedes sampling so credit is
        #      retrospective). Sleep mode batches: accumulate between boundaries,
        #      apply the mean at each boundary (N6-corollary analog — true replay
        #      of stored actions via N3 spatial traces is Stage C+).
        if l1_credits is not None:
            si = self.sleep_interval
            for j, u in enumerate(self.l1):
                c = float(l1_credits[j])
                if si and tick % si != 0:
                    self._credit_buf[j].append(c)
                elif si:
                    buf = self._credit_buf[j]
                    r = float(np.mean(buf)) if buf else c
                    buf.clear()
                    u.evaluate(r)
                else:
                    u.evaluate(c)  # resolves via _last_sample fallback
        raw = self.raw_outputs()

        # ---- L2 every K ticks: organ samples which child to emphasize (P5),
        #      grades that channel with children's mean credit, then derives gains
        if tick % self.k == 0:
            for o, u in enumerate(self.l2):
                mask = self.mus2organ == o
                child_credits = ([float(l1_credits[j]) for j in np.where(mask)[0]]
                                 if l1_credits is not None else [global_credit] * int(mask.sum()))
                ch = _gumbel_sample(self.rng, u.p)
                u.evaluate(float(np.mean(child_credits)) if child_credits else 0.0, action=ch)
                self.gain_child[o] = float(self.k) * u.p / max(u.p.sum(), 1e-9)
                # P2 parent model: mean of children's policies + correction term.
                # v1 stores the running mean; correlation with children is a
                # Stage B diagnostic (metrics.nsn_parent_model_check).
                self.parent_model[o] = 0.9 * self.parent_model[o] + 0.1 * u.p
        g2_eff = np.ones(self.n_mus)
        for o in range(len(self.l2)):
            mask = self.mus2organ == o
            # element-wise: organ channel c drives its c-th muscle (exact since K muscles/organ)
            idx = np.where(mask)[0]
            g2_eff[idx] *= self.gain_child[o][:len(idx)]

        # ---- L3 every K^2 ticks: body gains over organs (element-wise)
        if tick % (self.k ** 2) == 0 and len(self.l3) > 0:
            n_organs = len(self.l2)
            per_body = max(1, n_organs // len(self.l3))
            for b, u in enumerate(self.l3):
                lo, hi = b * per_body, min(n_organs, (b + 1) * per_body)
                oc = [float(np.mean(l1_credits[j]) if l1_credits is not None else global_credit)
                      for j in range(self.n_mus) if lo <= self.mus2organ[j] < hi]
                ch_b = _gumbel_sample(self.rng, u.p)
                u.evaluate((float(np.mean(oc)) if oc else 0.0) + float(global_credit), action=ch_b)
                self._body_gain[b] = (float(self.k) * u.p / max(u.p.sum(), 1e-9))[:per_body]
        g3_eff = np.ones(len(self.l2))
        if len(self.l3) > 0:
            n_organs = len(self.l2)
            per_body = max(1, n_organs // len(self.l3))
            for b in range(len(self.l3)):
                lo, hi = b * per_body, min(n_organs, (b + 1) * per_body)
                gb = self._body_gain.get(b, np.full(per_body, float(K)))
                for i, oo in enumerate(range(lo, hi)):
                    g3_eff[oo] *= gb[i % len(gb)]

        amps = np.clip(raw * g2_eff * (g3_eff[self.mus2organ] if len(self.l3) else 1.0), -1.5, 1.5)
        return amps

    def measure_tau_env(self):
        """Per-level experienced niche timescales (P3 premise measurement)."""
        from .metrics import e_folding_time
        return {
            1: [e_folding_time(h) for h in self.hist_l1],
            2: [e_folding_time(h) for h in self.hist_l2],
            3: [e_folding_time(h) for h in self.hist_l3],
        }


class FlatController:
    """Flat stack arm: one weight vector, single update rate, no nesting.

    The docs/07 failure-mode candidate — depth without shared-timescale
    structure. Same plant and oscillator mapping; control architecture is the
    ONLY difference between arms.
    """

    ETA = 0.05

    def __init__(self, rng, n_mus=8):
        self.rng = np.random.default_rng(rng) if isinstance(rng, int) else rng
        self.n_mus = n_mus
        self.w = np.zeros(n_mus)
        self.sigma = 0.25
        self.t = 0
        self._last_a = None
        self.hist_flat = []

    def amps(self, tick):
        if self.t == 0:
            a = np.zeros(self.n_mus)          # first tick: neutral start
        else:
            a = self.rng.normal(self.w, self.sigma)
        self._last_a = a.copy()
        self.t += 1                          # BUG FIX: t was never advanced,
                                             # so amps() returned zeros forever
        return np.clip(a, -1.5, 1.5)

    def update(self, credit):
        """REINFORCE-style single-timescale update (no traces, no levels)."""
        if self._last_a is not None:
            c = float(np.clip(credit, -1.0, 1.0))
            grad = (self._last_a - self.w) / self.sigma ** 2
            self.w += self.ETA * c * grad
            # clip to the actuator's own range: weights beyond +-1.5 command more
            # than the muscles can execute (this made the flat arm saturate 100%)
            self.w = np.clip(self.w, -1.5, 1.5)
