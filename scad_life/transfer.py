"""SCAD Stage C — birth into a robotic body.

The transfer problem, per docs/20 §3 (W3) and Theorem III:
  - the SELF-MODEL transfers: M* is a basin in policy space, so L1 simplices can
    be ported; but tau_env and actuator dynamics change on both sides of
    alpha = tau_env / tau_loop.
  - birth is RE-BASINING, not naive fine-tuning: eta_adapt must respect the
    Theorem III tension (tracking bias down in eta, misadjustment variance up),
    so we sweep it under motor noise instead of picking one value.
  - W3 is untrainable and sets absolute timing: a robot body with tighter force
    ceilings than F_MAX=6 can freeze the learned gait entirely (F1''s saturation
    finding gives the concrete transfer risk this module tests).
  - N6 corollary: consolidation scales with pathway overlap — sleep_interval
    batches L1 credit so interference is serialized; tested against randomized-
    init birth where overlap is low by construction.
"""

import numpy as np
from .body_sim import BodySimulation

# Robot-body specs: tighter W3 floor (F_MAX halved) per F1''s finding that the
# learned gait spends execution margin; friction/damping retuned for a slower,
# heavier-feeling body. All values are SIM robot stand-ins — real-hardware specs
# would replace this dict wholesale at birth time.
ROBOT_KW = {"f_max": 3.0, "b_fwd": 0.4, "b_back": 2.5, "k_s": 18.0}


def train_source(n_episodes=8, ticks=400, seed=100):
    """Train the nested policy in sim-world conditions (Stage B setup)."""
    sim = BodySimulation(arm="nested", seed=seed)
    for _ in range(n_episodes):
        sim.run_episode(T=ticks)
    return sim


def port_policies(src, dst):
    """Port L1 policy simplices — NOT eligibility traces.

    Traces are substrate-specific memory of recent use (N3); a new body has no
    history to gate plasticity against, so M resets and robot-side credit rebuilds
    it. Porting M as well is a listed ablation for later iterations.
    """
    assert len(src.ctrl.l1) == len(dst.ctrl.l1)
    for js, jd in zip(src.ctrl.l1, dst.ctrl.l1):
        jd.p = js.p.copy()
        jd.M[:] = 0.0


def policy_overlap(p_src, dst_policies):
    """Mean cosine similarity between ported and current policies.

    dst_policies: sequence of CURRENT L1 policy vectors (callers pass
    [u.p for u in ctrl.l1] — this function does not touch unit objects).

    This is the pathway-overlap measure the N6 corollary needs: high overlap =
    many shared plastic pathways = more interference to serialize (sleep helps);
    low overlap = little shared structure (sleep should matter less).
    """
    sims = []
    for a, b in zip(p_src, dst_policies):
        na, nb = float(np.linalg.norm(a)), float(np.linalg.norm(b))
        if na > 0 and nb > 0:
            sims.append(float(np.dot(a, b) / (na * nb)))
    return float(np.mean(sims)) if sims else float("nan")


def run_birth_transfer(seed=200, eta_adapt=0.03, motor_noise=0.0,
                       transfer=True, sleep_interval=None, n_episodes=6,
                       adapt_ticks=400, source=None, robot_kw=None,
                       target_range=(8.0, 16.0)):
    """One birth configuration: (reuse) trained source -> port or randomize ->
    adapt on the robot body for n_episodes short episodes.

    eta_adapt applies to L1 only in v1 (L2/L3 keep Stage B defaults — documented
    simplification; hierarchical credit at higher levels is a listed next step).
    """
    src = source if source is not None else train_source()
    p_src = [u.p.copy() for u in src.ctrl.l1]
    dst = BodySimulation(arm="nested", seed=seed,
                         plant_kw=dict(robot_kw or ROBOT_KW),
                         sleep_interval=sleep_interval,
                         target_range=target_range)
    if transfer:
        port_policies(src, dst)
    for u in dst.ctrl.l1:
        u.eta = float(eta_adapt)

    rows = []
    for i in range(n_episodes):
        res = dst.run_episode(T=adapt_ticks)
        res["episode"] = i
        rows.append(res)
    overlap = policy_overlap(p_src, [u.p for u in dst.ctrl.l1]) if transfer else float("nan")
    return {"rows": rows, "overlap": overlap,
            "saturation_mean": float(np.mean([r["w3_saturation_fraction"] for r in rows])),
            "success_rate": float(np.mean([r["success"] for r in rows])),
            "mean_distance": float(np.mean([r["distance_final"] for r in rows]))}
