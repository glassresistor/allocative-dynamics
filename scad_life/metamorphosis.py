"""SCAD lifecycle — metamorphosis mapping: pupal allocation tendencies -> motor priors.

H-M (metamorphic-mapping HYPOTHESIS, explicitly labeled):
    forage -> drive   (acquisition tendency becomes propulsion)
    store  -> brake   (conservation/resistance becomes braking)
    grow   -> hold    (self-investment becomes postural maintenance)
The simplex is copied coordinate-wise — larval and motor uses are aligned in
order, so this is a relabeling, not a transformation. The mapping is itself
testable: the lifecycle run compares larva-seeded birth against uniform-init
and sim-trained-only birth on the robot body. If seeded policies do not beat
the others, developmental carryover conferred no value at this scale — which
probes docs/20's M*-basin transfer claim in operational form (does the self-
model live in weights, or in developmental trajectory?).
"""

import numpy as np
from .unit import USES          # ("forage", "store", "grow") — pupal simplex order
from .nsn import NestedControlPlane

MOTOR_USES = ("drive", "brake", "hold")   # aligned coordinate-wise with USES


def larva_to_motor_prior(p_larva):
    """Relabel a pupal allocation simplex as a motor prior (coordinate copy)."""
    p = np.asarray(p_larva, dtype=float)
    if len(p) != len(USES):
        raise ValueError(f"expected {len(USES)}-coord pupal policy, got {len(p)}")
    return p.copy()


def sample_seeds(world, n_seeds, rng):
    """One survivor per lineage root (round-robin), random fill if short.

    Sampling across roots maximizes prior diversity: all cells descend from a
    handful of founders, so taking one-per-root keeps the seeded NSN from being
    a clone. Deterministic given rng; raises only if the pupa went extinct.
    """
    by_root = {}
    for u in list(world.cells.values()):
        if u.alive:
            by_root.setdefault(u.lineage.split(".")[0], []).append(u)
    if not by_root:
        raise RuntimeError("pupa extinct before metamorphosis — no seeds")
    roots = sorted(by_root.keys())
    rng.shuffle(roots)
    seeds, i = [], 0
    while len(seeds) < n_seeds and any(by_root.values()):
        r = roots[i % len(roots)]
        pool = by_root[r]
        if pool:
            seeds.append(pool[0])
        else:
            by_root.pop(r, None)
            if not by_root:
                break
        i += 1
    while len(seeds) < n_seeds:      # fallback: random fill from all survivors
        alive = [u for u in world.cells.values() if u.alive]
        seeds.append(alive[int(rng.integers(len(alive)))])
    return seeds[:n_seeds]


def build_seeded_nsn(rng, seeds, n_mus=8):
    """NSN with L1 initialized from larva-derived priors (cyclic assignment).

    Eligibility traces start at zero: a new body has no history to gate plasticity
    against — same rationale as port_policies in transfer.py.
    """
    ctrl = NestedControlPlane(rng=rng, n_mus=n_mus)
    for j, u in enumerate(ctrl.l1):
        seed_cell = seeds[j % len(seeds)]
        u.p = larva_to_motor_prior(seed_cell.p)
        u.M[:] = 0.0
    return ctrl
