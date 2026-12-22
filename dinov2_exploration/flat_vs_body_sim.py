#!/usr/bin/env python3
"""
DINOv2 exploration — minimal controlled operationalization of SCAD+ Prediction 2
(docs/21 §5): "Adding a body restores generativity."

Two conditions differing ONLY in substrate determinism:
  F (flat)     : dx = A x + u                      (controller fully determines change)
  B (body)     : dx = A x + u + eps (+ rare kicks) (independent dynamics the controller cannot determine)

Same agent, same online self-prediction head (ridge on [x,u] -> dx), same model-based
controller in both. Metrics are FUNCTIONAL per registry rule M-1:
  * G*          : plateau of intended-vs-realized misalignment, mean late window
                  G_t = 1 - |cos(d_t, dx_t)|, d_t = commanded displacement toward goal
  * gen_index   : out-of-sample residual variance fraction of a controller-only model
                  (fit on first half of post-warmup transitions, predict second half)
  * track_err   : maintenance proxy — mean late-window distance to goal
  * nov_spread  : novelty proxy — sqrt(2*(1-R_bar)) angular spread of realized increments
                  around each seed's mean direction (R_bar = resultant length)

Dose-response sweep over substrate stochasticity sigma_body in {0, .1, .2, .35, .5}.
Prediction-2 signature: G* rises from ~0 and gen_index goes from ~0 to >0 while
track_err stays within a modest band (generativity restored, maintenance preserved).

Determinism: single PRNG stream per condition; run twice, compare golden hashes.
Toy proxy — operationalizes the STRUCTURE of Prediction 2, not DINOv2's features.
"""
import json, hashlib, time
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

T = 300; WIN = 100; WARMUP = 20; N_SEEDS = 60
SIGMAS = [0.0, 0.1, 0.2, 0.35, 0.5]
RIDGE_LAM = 1e-3; SPEED_CAP = 0.9; KICK_P = 0.03

def fit_ridge(X, Y):
    # pinv-based solve: tolerant of rank-deficient feature matrices early in training
    XtX = X.T @ X + RIDGE_LAM * np.eye(X.shape[1])
    try:
        return np.linalg.solve(XtX, X.T @ Y)
    except np.linalg.LinAlgError:
        return np.linalg.pinv(XtX) @ (X.T @ Y)

def gap_and_novelty(d_list, dx_late):
    dn = np.linalg.norm(d_list, axis=1); dxn = np.linalg.norm(dx_late, axis=1)
    ok = (dn > 1e-9) & (dxn > 1e-9)
    cos = np.sum(d_list[ok] * dx_late[ok], axis=1) / (dn[ok] * dxn[ok])
    G_star = float(np.mean(1.0 - np.abs(cos))) if ok.any() else 0.0
    unit = dx_late / np.maximum(dxn[:, None], 1e-9)
    R_bar = float(np.linalg.norm(unit.mean(axis=0)))
    nov_spread = float(np.sqrt(max(2 * (1 - R_bar), 0.0)))
    return G_star, nov_spread

def run_seed(sigma_body, seed):
    """Full per-seed run returning all four functional metrics."""
    rng = np.random.default_rng(seed)
    th = rng.uniform(0.3, 2.8)
    A = np.array([[np.cos(th), -np.sin(th)], [np.sin(th), np.cos(th)]]) * 0.97
    g = rng.uniform(-2.5, 2.5, 2)
    x = rng.uniform(-1.0, 1.0, 2)
    XtX = np.zeros((5, 5)); Xty = np.zeros((5, 2))
    W = None; feats = []; dxs = []; d_late = []; xs_late = []
    for t in range(T):
        diff = g - x; dist = float(np.linalg.norm(diff))
        d = np.zeros(2) if dist < 1e-9 else diff / dist * min(SPEED_CAP, max(0.25, dist))
        # W is (5 features, 2 outputs): rows = [x0,x1,u0,u1,bias], cols = dims of dx.
        # Controller: solve for u making the learned self-model predict displacement d.
        u = d.copy()
        if W is not None:
            base = W[0] * x[0] + W[1] * x[1] + W[4]
            resid = d - base
            Wu = np.stack([W[2], W[3]], axis=1)  # (2,2): columns for u0,u1
            try:
                u = np.linalg.lstsq(Wu, resid, rcond=None)[0]
            except np.linalg.LinAlgError:
                u = d.copy()
        un = float(np.linalg.norm(u)) if np.all(np.isfinite(u)) else float("nan")
        if not (np.isnan(un) or un <= 2.5): u *= 2.5 / max(un, 1e-12)
        # Contractive body map: x_{t+1} = A@x + u with ||A||=0.97 => bounded trajectories.
        # Realized increment dx_true is therefore (A - I)x + u; the gap metric compares
        # commanded displacement d against this realized change (body drift included).
        dx_true = (A - np.eye(2)) @ x + u
        if sigma_body > 0:
            dx_true = dx_true + rng.normal(0, sigma_body, 2)
            if rng.random() < KICK_P:
                dx_true += rng.normal(0, 2 * sigma_body + 0.4, 2)
        feat = np.array([x[0], x[1], u[0], u[1], 1.0])
        XtX += np.outer(feat, feat); Xty += np.outer(feat, dx_true)
        if t >= WARMUP:
            feats.append(feat.copy()); dxs.append(dx_true.copy())
        if t >= T - WIN: d_late.append(d.copy()); xs_late.append(x.copy())
        try:
            W = fit_ridge(XtX, Xty) if t >= WARMUP else None
        except np.linalg.LinAlgError:
            pass  # keep previous W; singular early feature matrices are transient
        x = x + dx_true
    feats = np.array(feats); dxs = np.array(dxs)
    n2 = max(len(dxs) // 2, 1)
    W_half = fit_ridge(feats[:n2], dxs[:n2])
    pred = np.hstack([feats[n2:, :4], np.ones((len(dxs) - n2, 1))]) @ W_half
    resid_var = float(np.mean(np.sum((dxs[n2:] - pred) ** 2, axis=1)))
    # Denominator: POOLED post-warmup variance (not second-half only). The agent converges
    # near the goal late in runs, so a second-half-only denominator collapses and inflates
    # the ratio spuriously; pooled variance keeps gen_index = unexplained-variance fraction.
    denom = float(np.var(dxs, axis=0).sum())
    gen_index = resid_var / max(denom, 1e-9)
    # realized late increments align with the last len(d_late) stored transitions
    G_star, nov_spread = gap_and_novelty(np.array(d_late), dxs[-len(d_late):])
    track_err = float(np.mean(np.linalg.norm(np.array(xs_late) - g, axis=1)))
    return dict(G_star=G_star, gen_index=gen_index, track_err=track_err, nov_spread=nov_spread)

def golden_hash(seed_results):
    h = hashlib.sha256()
    for r in seed_results:
        for k in sorted(r): h.update(f"{k}:{r[k]:.12f}".encode())
    return h.hexdigest()[:32]

def sweep():
    out = {}
    for sigma in SIGMAS:
        seeds = [run_seed(sigma, 1000 + i) for i in range(N_SEEDS)]
        agg = {}
        for k in ("G_star", "gen_index", "track_err", "nov_spread"):
            vals = np.array([s[k] for s in seeds])
            agg[k] = dict(mean=float(vals.mean()), sem=float(vals.std(ddof=1) / np.sqrt(len(vals))), min=float(vals.min()), max=float(vals.max()))
        out[str(sigma)] = dict(agg=agg, golden_hash=golden_hash(seeds))
    return out

def determinism_check():
    a = [run_seed(0.35, 42) for _ in range(3)]
    b = [run_seed(0.35, 42) for _ in range(3)]
    return golden_hash(a) == golden_hash(b)

if __name__ == "__main__":
    t0 = time.time()
    det_ok = determinism_check()
    results = sweep()
    base = results["0.0"]["agg"]
    mono_G = all(results[str(SIGMAS[i+1])]["agg"]["G_star"]["mean"] >= results[str(SIGMAS[i])]["agg"]["G_star"]["mean"] - 1e-9 for i in range(len(SIGMAS)-1))
    mono_gen = all(results[str(SIGMAS[i+1])]["agg"]["gen_index"]["mean"] >= results[str(SIGMAS[i])]["agg"]["gen_index"]["mean"] - 1e-9 for i in range(len(SIGMAS)-1))
    track_ratio_max = max(results[str(s)]["agg"]["track_err"]["mean"] / max(base["track_err"]["mean"], 1e-9) for s in SIGMAS)

    payload = dict(config=dict(T=T, WIN=WIN, WARMUP=WARMUP, N_SEEDS=N_SEEDS, SIGMAS=SIGMAS,
                               RIDGE_LAM=RIDGE_LAM, SPEED_CAP=SPEED_CAP, KICK_P=KICK_P),
                   determinism_check_passed=bool(det_ok), runtime_sec=round(time.time()-t0, 2),
                   results=results,
                   signature_checks=dict(monotone_G_star=bool(mono_G), monotone_gen_index=bool(mono_gen),
                                         flat_baseline_G=float(base["G_star"]["mean"]),
                                         max_track_err_ratio_over_flat=float(track_ratio_max)))
    with open("dinov2_exploration/results.json", "w") as f:
        json.dump(payload, f, indent=1)

    fig, axes = plt.subplots(1, 2, figsize=(11, 4.2))
    ax = axes[0]
    for key, lbl in (("G_star", "gap floor G* (misalignment)"), ("nov_spread", "novelty spread (angular)")):
        xs = SIGMAS; ys = [results[str(s)]["agg"][key]["mean"] for s in xs]
        ye = [results[str(s)]["agg"][key]["sem"] for s in xs]
        ax.errorbar(xs, ys, yerr=ye, marker="o", label=lbl)
    ax.set_xlabel("substrate stochasticity sigma_body (independent dynamics)")
    ax.set_ylabel("functional metric")
    ax.set_title("Prediction 2: body coupling restores gap + novelty")
    ax.legend(); ax.grid(alpha=.3)
    ax = axes[1]
    ys = [results[str(s)]["agg"]["gen_index"]["mean"] for s in SIGMAS]
    ye = [results[str(s)]["agg"]["gen_index"]["sem"] for s in SIGMAS]
    ax.errorbar(SIGMAS, ys, yerr=ye, marker="s", color="tab:red", label="generativity index (1 - R^2 controller-only)")
    te = [results[str(s)]["agg"]["track_err"]["mean"] for s in SIGMAS]
    ax2 = ax.twinx()
    ax2.errorbar(SIGMAS, te, marker="^", color="tab:blue", label="tracking error (maintenance proxy)")
    ax.set_xlabel("sigma_body"); ax.set_ylabel("generativity index (unexplained var. fraction)")
    ax2.set_ylabel("tracking error (maintenance proxy)")
    ax.set_title("Generativity rises; maintenance band")
    lines1, labels1 = ax.get_legend_handles_labels(); lines2, labels2 = ax2.get_legend_handles_labels()
    ax.legend(lines1 + lines2, labels1 + labels2, loc="upper left")
    fig.tight_layout(); fig.savefig("dinov2_exploration/flat_vs_body.png", dpi=140)

    md = ["# DINOv2 exploration — first results (Prediction 2 operationalization)", "",
          f"Run: {payload['runtime_sec']} s · determinism check passed: **{det_ok}** · {N_SEEDS} seeds/condition", "",
          "| sigma_body | G* (gap floor) | gen_index | track_err | nov_spread |", "|---|---|---|---|---|"]
    for s in SIGMAS:
        a = results[str(s)]["agg"]
        md.append(f"| {s} | {a['G_star']['mean']:.4f} ± {a['G_star']['sem']:.4f} | {a['gen_index']['mean']:.4f} ± {a['gen_index']['sem']:.4f} | {a['track_err']['mean']:.3f} ± {a['track_err']['sem']:.3f} | {a['nov_spread']['mean']:.3f} ± {a['nov_spread']['sem']:.3f} |")
    md += ["", "**Signature checks (pre-registered in doc 25 §4):**",
           f"- monotone G* dose-response: **{mono_G}**; monotone generativity index: **{mono_gen}**",
           f"- flat baseline G*: {base['G_star']['mean']:.4f} (expected ≈0 — 'generatively dead')",
           f"- max tracking-error ratio vs flat baseline: {track_ratio_max:.2f}× (maintenance preserved if modest)", "",
           "**Honest scope:** toy proxy for the *structure* of Prediction 2 — not a measurement of DINOv2 or any trained model.",
           "Metrics are functional per registry rule M-1. Core work frozen; this layer is additive (doc 25 §3.4)."]
    with open("dinov2_exploration/RESULTS.md", "w") as f:
        f.write("\n".join(md) + "\n")
    print(json.dumps(payload["signature_checks"], indent=1))
    for s in SIGMAS:
        a = results[str(s)]["agg"]
        print(f"sigma={s}: G*={a['G_star']['mean']:.4f} gen={a['gen_index']['mean']:.4f} track={a['track_err']['mean']:.3f} nov={a['nov_spread']['mean']:.3f}")