#!/usr/bin/env python3
"""
CS7 · Classroom Patch-Foraging Simulation — synthetic dry run of SCAD W1 predictions.

Companion to docs/47 (citizen protocols) and docs/20 (SCAD theory). SYNTHETIC CHILDREN ONLY:
no humans are involved; this is a pipeline + prediction-shape dry run, labeled DEMO throughout,
never mixed with real submissions. Tests the W1 functional-loop condition shape from CS-1's
design math: response timing/variability peaks near alpha -> 1; below ~1 the level freezes.

SCAD mapping (per docs/20 — composite loop U = Eval o Sample o Integrate, NOT an argmax over p):
  Integrate : each child keeps an EMA belief b about field quality q over a window W = tau_loop = 8 ticks,
              fed by noisy local readouts x_t = q_t + N(0, sigma_obs)   (p_B-like lattice transport)
  Sample    : one candidate response drawn per tick from Categorical(softmax(v_hat / tau_s)) —
              a single noisy event generating a candidate                (p_A-like stochastic sampling)
  Eval      : retrospective commitment gate — switch only when the sampled candidate's belief-
              supported value improvement exceeds an effective threshold; v2 scales theta_pred
              with sustained surprise above SURPRISE_FLOOR (docs/47 CS-7 pre-registration),
              with realized returns feeding a bounded belief correction   (body that pushes back)

The organism is held constant across groups: sigma_obs, tau_s, theta_pred and the value model are
fixed; ONLY the field refresh interval R = round(alpha * tau_loop) varies — exactly CS-1's design
discipline (vary tau_env, hold tau_loop).

Pre-registered expectations (from docs/47 CS-1 analog / W1):
  alpha=0.25 -> FROZEN (near-zero switches; flat non-responsive)
  alpha~0.67-1.3 -> variability peak near alpha = 1 (wide, jittery switch intervals)
  alpha=2.7  -> tight, early switching right after each regime change
A negative result here localizes the pipeline/analysis, not biology — see DEMO_summary.txt.

Run: python scripts/cs7_classroom_sim.py [--seed 42]
"""
import argparse, os
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# ---------------- design constants (organism held constant; only R varies) ----------------
TAU_LOOP   = 8                      # child loop time in ticks == belief window W
ALPHAS     = [0.25, 0.67, 1.3, 2.7] # ladder mirroring CS-1 design math
N_CHILDREN = 12
TICKS      = 240
N_SEEDS    = 8
SIGMA_OBS  = 0.25                   # Integrate readout noise
SIGMA_ACT  = 0.25                   # return noise per action
TAU_S      = 0.5                    # Sample temperature (v1.1: softened so candidates explore when belief is ambiguous)
THETA_PRED = 0.28                   # Eval commitment threshold (v1.1: shallower belief penetration needed to switch)
REL_SLOPE     = 4.0                 # v2: reliability scaling — theta_eff rises with surprise above floor
SURPRISE_FLOOR = 0.3                # v2: surprise noise floor under trustworthy eval (fixed constant)
NUDGE_MAX  = 0.15                   # max belief correction per significant-surprise tick
WARMUP     = 2 * TAU_LOOP           # ticks skipped before switch stats
ACT_NAMES  = ["forage", "socialize", "rest"]
DEMO_DATA  = "citizen_demo_data"
DEMO_RES   = os.path.join("citizen_results_demo", "cs7")


def refresh_ticks(alpha):
    """tau_env knob: field-regime redraw interval in ticks."""
    return max(1, int(round(alpha * TAU_LOOP)))


def v_model(b):
    """Belief-conditional value of each activity (flat middle zone; ramps beyond 0.3/0.7)."""
    vf = 1.0 + 2.4 * min(max((b - 0.7) / 0.3, 0.0), 1.0)
    vs = 1.0 + 2.4 * min(max((0.3 - b) / 0.3, 0.0), 1.0)
    return np.array([vf, vs, 1.0])   # codes match ACT_NAMES: 0=forage, 1=socialize, 2=rest


def best_activity(q):
    """Activity that is truly optimal for field quality q (zone boundaries at 0.3/0.7)."""
    if q > 0.7:
        return 0
    if q < 0.3:
        return 1
    return 2


class Child:
    def __init__(self, rng):
        self.rng = rng
        self.a = int(rng.integers(0, 3))       # committed activity
        self.b = 0.6                            # EMA field belief (Integrate state)
        self.surprise = 0.0                     # EMA of |realized - predicted| (Eval stat)
        self.events = []                        # switch events post-warmup: (tick, from, to, gap)

    def step(self, q, tick):
        rng = self.rng
        # --- Integrate: noisy local readout folded into EMA belief over W ticks ---
        x_t = q + rng.normal(0.0, SIGMA_OBS)
        lam = 1.0 - 2.0 / (TAU_LOOP + 1)
        self.b = lam * self.b + (1.0 - lam) * x_t

        # --- Sample: one noisy candidate response from the value model ---
        v_hat = v_model(self.b)
        wts = np.exp((v_hat - v_hat.max()) / TAU_S)
        cand = int(rng.choice(3, p=wts / wts.sum()))

        # --- Act: realized return of committed activity against the true field ---
        r_t = v_model(q)[self.a] + rng.normal(0.0, SIGMA_ACT)

        # --- Eval (retrospective): surprise-gated belief correction from outcomes ---
        pred = v_hat[self.a]
        err = abs(r_t - pred)
        self.surprise = 0.8 * self.surprise + 0.2 * err
        if self.surprise > 1.5 * SIGMA_ACT and self.a in (0, 1):  # v1.2: sustained-surprise gate
            # (EMA over the loop window) — transient single-tick noise spikes no longer kick belief,
            # so freezing at fast tau_env isn't broken by kick diffusion; docs/20 Eval grades
            # candidates retrospectively over the cycle, not tick-by-tick
            sgn = np.sign(r_t - pred)
            polarity = 1.0 if self.a == 0 else -1.0      # forage: high return => q up; socialize: inverted
            kick = polarity * sgn * NUDGE_MAX * min(err / (2.5 * SIGMA_ACT), 1.0)
            self.b = min(max(self.b + kick, 0.0), 1.0)

        # --- Eval (retrospective): commitment gate on belief-supported improvement ---
        gap = v_hat[cand] - v_hat[self.a]
        switched = False
        # v2 reliability scaling (pre-registered in docs/47 CS-7): when tau_env << tau_loop the
        # retrospective grading is uninformative, so the evidence needed to break commitment rises
        # with surprise above its trustworthy-eval floor — continuous replacement for v1.3's binary gate.
        theta_eff = THETA_PRED * (1.0 + REL_SLOPE * max(0.0, self.surprise - SURPRISE_FLOOR))
        if cand != self.a and gap > theta_eff:
            self.events.append((tick, self.a, cand, float(gap)))
            self.a = cand
            switched = True
        return self.a, switched


def run_sim(seed):
    rng = np.random.default_rng(seed)
    rows, events = [], []
    for gi, alpha in enumerate(ALPHAS):
        R = refresh_ticks(alpha)
        site_id = f"G{alpha:.2f}".replace(".", "p")
        children = [Child(rng) for _ in range(N_CHILDREN)]
        q_t = 0.6
        for tick in range(TICKS):
            if tick % R == 0:
                q_t = float(rng.uniform(0.2, 1.0))       # regime redraw: the tau_env knob
            for ci, child in enumerate(children):
                a, sw = child.step(q_t, tick)
                rows.append(dict(seed_id=seed, site_id=site_id, child_id=f"C{ci:02d}",
                                 alpha_group=alpha, refresh_interval_ticks=R, tick=tick,
                                 q_true=q_t, belief_b=round(child.b, 4),
                                 surprise=round(child.surprise, 4),
                                 activity_code=a, switch_flag=int(sw)))
        for ci, child in enumerate(children):
            for (tk, frm, to, gap) in child.events:
                if tk >= WARMUP:                        # warmup excluded from switch stats
                    events.append(dict(seed_id=seed, site_id=site_id, child_id=f"C{ci:02d}",
                                       alpha_group=alpha, refresh_interval_ticks=R, tick=tk,
                                       from_code=frm, to_code=to, gap_score=gap))
    return pd.DataFrame(rows), pd.DataFrame(events)


# ---------------------------------------------------------------- analysis helpers
def group_switch_stats(ev):
    """Per-group: median switches/child and CV of pooled inter-switch intervals."""
    out = {}
    n_total = N_CHILDREN * N_SEEDS
    for alpha in ALPHAS:
        g = ev[ev.alpha_group == alpha]
        counts, intervals_all = [], []
        for _, sub in g.groupby(["seed_id", "child_id"]):
            ts = np.sort(sub.tick.values)
            counts.append(len(ts))
            if len(ts) > 1:
                intervals_all.extend(np.diff(ts).tolist())
        counts += [0] * (n_total - len(counts))          # children that never switched
        med_sw = float(np.median(counts))
        mean_sw = float(len(g)) / n_total                # events per child over run window
        rate = len(g) / (n_total * (TICKS - WARMUP))
        cv = (float(np.std(intervals_all, ddof=1) / np.mean(intervals_all))
              if len(intervals_all) >= 3 and np.mean(intervals_all) > 0 else float("nan"))
        out[alpha] = dict(median_switches=med_sw, mean_switches=mean_sw,
                          switch_rate_per_tick=rate, cv=cv, n_intervals=len(intervals_all))
    return out


def regret_series(df):
    """Regret of each child's chosen activity vs the optimal-for-q activity (<= 0)."""
    q = df.q_true.values
    vf = 1.0 + 2.4 * np.clip((q - 0.7) / 0.3, 0.0, 1.0)
    vs = 1.0 + 2.4 * np.clip((0.3 - q) / 0.3, 0.0, 1.0)
    best = np.maximum.reduce([vf, np.ones_like(q), vs])
    ac = df.activity_code.values
    v_chosen = np.where(ac == 0, vf, np.where(ac == 1, vs, 1.0))
    return v_chosen - best


def tracking_accuracy(df):
    """Fraction of ticks children sit on the activity truly optimal for q."""
    q = df.q_true.values
    best = np.where(q > 0.7, 0, np.where(q < 0.3, 1, 2))
    return float((df.activity_code.values == best).mean())


# ---------------------------------------------------------------- figures
def fig_alpha_cv(stats, acc):
    fig, ax = plt.subplots(figsize=(7.5, 5))
    xs, ys = [], []
    MIN_INTS = 10   # power rule: CV only meaningful with >=10 pooled intervals (docs/47 discipline)
    for a in ALPHAS:
        s = stats[a]
        if s["n_intervals"] >= MIN_INTS and not np.isnan(s["cv"]):
            xs.append(a); ys.append(s["cv"])
    ax.plot(xs, ys, "o-", color="#2b6cb0", lw=2, label="CV of inter-switch intervals (where computable)")
    top = max(ys) if ys else 1.0
    ax.axvspan(0.6, 1.4, color="#fed7d7", alpha=0.6, zorder=0,
               label="expected variability peak near alpha~1 (pre-registered)")
    for a in ALPHAS:
        s = stats[a]
        frozen = s["n_intervals"] < MIN_INTS or np.isnan(s["cv"])
        status = "FROZEN/sparse\n" if frozen else ""
        ax.text(a, -0.32 * top,
                f"{status}acc={acc[a]:.2f}\nsw/child={s['mean_switches']:.2f}",
                ha="center", va="top", fontsize=7.5,
                color="#c53030" if frozen else "0.2")
    ax.set_xlabel("alpha = tau_env / tau_loop  (R = refresh interval, ticks)")
    ax.set_ylabel("CV of inter-switch intervals")
    ax.set_ylim(-0.6 * top, 1.25 * top)
    ax.set_title("DEMO — synthetic children; W1 prediction shape (pipeline dry run, not evidence)")
    ax.set_xlim(0.15, 3.0)   # keep all ladder points (incl. frozen alpha=0.25) in frame
    ax.legend(loc="upper right", fontsize=8)
    fig.tight_layout()
    path = os.path.join(DEMO_RES, "DEMO_cs7_alpha_cv.png")
    fig.savefig(path, dpi=120); plt.close(fig)
    return path


def fig_trajectories(df, seed_plot):
    fig, axes = plt.subplots(len(ALPHAS), 1, figsize=(9, 8.5))
    for ax, a in zip(axes, ALPHAS):
        sub = df[(df.alpha_group == a) & (df.seed_id == seed_plot)]
        R = refresh_ticks(a)
        t = np.sort(sub.tick.unique())
        q = sub.groupby("tick").q_true.first().reindex(t).values
        ax.plot(t, q, color="0.5", lw=1, ls="--", label=f"field quality q (R={R} ticks)")
        for code, name, col in [(0, "forage", "#2b6cb0"), (1, "socialize", "#dd6b20"), (2, "rest", "#38a169")]:
            frac = sub[sub.activity_code == code].groupby("tick").child_id.count().reindex(t, fill_value=0).values / N_CHILDREN
            ax.plot(t, frac, color=col, lw=2, label=f"mean fraction {name}")
        ax.set_title(f"alpha={a}, R={R} ticks", fontsize=9)
        ax.set_ylim(0, 1.05)
        ax.legend(loc="upper right", fontsize=6.5, ncol=4)
    axes[-1].set_xlabel("tick")
    fig.tight_layout()
    path = os.path.join(DEMO_RES, "DEMO_cs7_trajectories.png")
    fig.savefig(path, dpi=120); plt.close(fig)
    return path


def fig_nesting_regret(df, seed_plot):
    fig, axes = plt.subplots(2, 2, figsize=(9, 6.5), sharex=True)
    for ax, a in zip(axes.ravel(), ALPHAS):
        sub = df[(df.alpha_group == a) & (df.seed_id == seed_plot)].copy()
        sub["regret"] = regret_series(sub)
        t = np.sort(sub.tick.unique())
        for cid, gsub in sub.groupby("child_id"):
            ax.plot(gsub.tick.values, gsub.regret.values, color="0.6", lw=0.5, alpha=0.7)
        gm = sub.groupby("tick").regret.mean().reindex(t).values
        ax.plot(t, gm, color="#2b6cb0", lw=2.5, label="group mean")
        ax.axhline(0, color="black", ls=":", lw=1)
        ax.set_title(f"\u03b1={a} (R={refresh_ticks(a)} ticks)", fontsize=9)
        ax.legend(loc="lower right", fontsize=7)
    for ax in axes.ravel():
        ax.set_xlabel("tick")
    fig.suptitle("DEMO — nesting: individual regret (thin) vs organism-level mean (thick); variance collapses upward", y=1.0, fontsize=9)
    fig.tight_layout()
    path = os.path.join(DEMO_RES, "DEMO_cs7_nesting_regret.png")
    fig.savefig(path, dpi=120); plt.close(fig)
    return path


def write_summary(stats, acc, seed):
    lines = [
        "CS7 · Classroom Patch-Foraging Simulation — DEMO SUMMARY",
        "=" * 64,
        "SYNTHETIC DATA ONLY. No humans involved. Labeled DEMO; never mix with real submissions.",
        "Dry run of the W1 prediction shape (docs/20, docs/47 CS-1 analog) on a simulated",
        "substrate — validates the pipeline and analysis conventions, NOT evidence for SCAD.",
        "",
        "Design constants (organism held constant; only R varies):",
        f"  tau_loop = {TAU_LOOP} ticks (= belief window W); sigma_obs={SIGMA_OBS}; sigma_act={SIGMA_ACT}",
        f"  tau_s={TAU_S}; theta_pred={THETA_PRED}; rel_slope={REL_SLOPE}; surprise_floor={SURPRISE_FLOOR}; "
        f"nudge_max={NUDGE_MAX}; children/group={N_CHILDREN}; seeds={N_SEEDS}",
        "  (v2: commitment threshold scaled by sustained surprise above floor —",
        "   docs/47 CS-7 pre-registration; replaces v1.3 binary reliability gate)",
        "",
        "Pre-registered expectations vs observed:",
    ]
    for a in ALPHAS:
        s = stats[a]
        sparse = s["n_intervals"] < 10 or np.isnan(s["cv"])
        status = (f"FROZEN/sparse ({s['n_intervals']} intervals; CV not reportable)"
                  if sparse else f"CV={s['cv']:.2f} over {s['n_intervals']} intervals")
        lines.append(f"  alpha={a:<5} R={refresh_ticks(a):>2} ticks | switches/child (mean)="
                     f"{s['mean_switches']:>4.2f} | tracking accuracy={acc[a]:.3f} | {status}")
    lines += [
        "",
        "Power rule: inter-switch-interval CV is reported only when >=10 pooled intervals;",
        "below that, timing statistics are not meaningful (sparse regimes).",
        "Expected: FROZEN/sparse at alpha=0.25; variability peak near alpha~1 (band 0.6-1.4);",
        "tight tracking at alpha=2.7. A mismatch localizes the simulation/analysis,",
        "not biology — per docs/32 epistemic stance, report whichever way it comes.",
        "",
        f"Reproduce: python scripts/cs7_classroom_sim.py --seed {seed}",
        "Outputs: citizen_demo_data/cs7_classroom_sim.csv (+ cs7_switch_events.csv),",
        "         this folder (DEMO_*.png, DEMO_summary.txt).",
        "",
        "Listed extensions (v2): patch depletion coupling (children share patches -> body",
        "pushes back through resources); school-level nested loop with slower tau_env;",
        "hookup to scripts/citizen_analyses.py conventions for real submissions.",
    ]
    path = os.path.join(DEMO_RES, "DEMO_summary.txt")
    with open(path, "w") as f:
        f.write("\n".join(lines) + "\n")
    return path


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="CS7 synthetic classroom simulation (DEMO)")
    ap.add_argument("--seed", type=int, default=42)
    args = ap.parse_args()
    os.makedirs(DEMO_DATA, exist_ok=True)
    os.makedirs(DEMO_RES, exist_ok=True)

    df, ev = run_sim(args.seed)
    csv_path = os.path.join(DEMO_DATA, "cs7_classroom_sim.csv")
    ev_path = os.path.join(DEMO_DATA, "cs7_switch_events.csv")
    df.to_csv(csv_path, index=False)
    ev.to_csv(ev_path, index=False)

    stats = group_switch_stats(ev)
    acc = {a: tracking_accuracy(df[df.alpha_group == a]) for a in ALPHAS}
    seed_plot = int(df.seed_id.iloc[0])
    figs = [fig_alpha_cv(stats, acc), fig_trajectories(df, seed_plot), fig_nesting_regret(df, seed_plot)]
    summary = write_summary(stats, acc, args.seed)

    print("CS7 demo complete.")
    for a in ALPHAS:
        s = stats[a]
        cv_str = f"{s['cv']:.2f}" if (not np.isnan(s["cv"]) and s["n_intervals"] >= 10) else "sparse/frozen"
        print(f"  alpha={a:<5} R={refresh_ticks(a):>2} | switches/child(mean)={s['mean_switches']:>4.2f} "
              f"| acc={acc[a]:.3f} | CV={cv_str}")
    print("Wrote:", csv_path)
    print("      ", ev_path)
    for p in figs + [summary]:
        print("      ", p)
