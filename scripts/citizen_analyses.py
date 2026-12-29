#!/usr/bin/env python3
"""
SCAD citizen-science analysis toolkit (companion to docs/47_citizen_scad_experiments.md).

Reads tidy CSV submissions, produces per-experiment plots + summary stats, and prints the
pre-registered decision rules from docs/47 as verdict lines. No theory required to run it.

Usage:
    python scripts/citizen_analyses.py --demo                 # end-to-end on SYNTHETIC data (labeled DEMO)
    python scripts/citizen_analyses.py cs1 path/to/cs1.csv   # real submission(s); multiple files allowed per exp
    python scripts/citizen_analyses.py all dir/              # run every experiment over a directory of CSVs

Output goes to ./citizen_results/<exp>/ (plots + summary.txt). Demo output goes to the same
folders with DEMO_ prefix on filenames — never mix demo and real data in one folder.
"""
import argparse, glob, os, sys
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.optimize import minimize

RESULTS = "citizen_results"          # real submissions only
RESULTS_DEMO = "citizen_results_demo"  # synthetic --demo output, never mixed with real
DEMO_DIR = "citizen_demo_data"

# ---------------------------------------------------------------- shared helpers
def load_csvs(paths):
    frames = []
    for p in paths:
        df = pd.read_csv(p)
        df["_source"] = os.path.basename(p)
        frames.append(df)
    return pd.concat(frames, ignore_index=True) if frames else pd.DataFrame()

def outdir(exp, demo=False):
    d = os.path.join(RESULTS_DEMO if demo else RESULTS, exp)
    os.makedirs(d, exist_ok=True)
    return d

# ---------------------------------------------------------------- CS-1 yeast alpha ladder
ALPHA_DESIGN = {2: (0.8, 0.25), 5: (2.0, 0.67), 10: (4.0, 1.33), 20: (8.0, 2.67)}
#   sugar_gL -> (depletion_hours_expected, alpha)

def analyze_cs1(df, demo=False):
    """Columns: batch_id, jar_id, sugar_g_per_L, hour, turbidity(0-100 or balloon cm), notes(optional)."""
    need = {"batch_id","jar_id","sugar_g_per_L","hour","turbidity"}
    missing = need - set(df.columns)
    if missing:
        sys.exit(f"CS-1 CSV missing columns: {missing}. Expected schema in docs/citizen_onepagers/cs1_yeast_alpha_ladder.md")
    switch_times, groups = [], []
    for (batch, jar), g in df.groupby(["batch_id","jar_id"]):
        g = g.sort_values("hour")
        x = g["turbidity"].to_numpy(float)
        if len(x) < 4: 
            print(f"  [skip] {batch}/{jar}: only {len(x)} readings (need >=4)"); continue
        # smooth, then take the 50%-of-range crossing as the phase-switch proxy
        # (midpoint is stable on noisy plateaus; max-slope argmax is not)
        k = max(1, len(x)//6)
        xs = np.convolve(x, np.ones(k)/k, mode="valid")
        ts = g["hour"].to_numpy()[k//2:k//2+len(xs)]
        half = xs.min() + 0.5*(xs.max()-xs.min())
        idx = np.where(xs >= half)[0]
        if len(idx)==0 or len(idx)==len(xs):
            print(f"  [skip] {batch}/{jar}: curve never crosses midpoint (flat/freezing?)")
            continue
        i0 = idx[0]
        # linear interpolation for sub-hour precision between the two bracketing samples
        x_lo, x_hi = xs[i0-1], xs[i0]; t_lo, t_hi = ts[i0-1], ts[i0]
        frac = (half - x_lo)/(x_hi - x_lo) if x_hi != x_lo else 0.5
        switch_times.append(t_lo + frac*(t_hi-t_lo)); groups.append((batch, jar, float(g["sugar_g_per_L"].iloc[0])))
    if not switch_times:
        sys.exit("CS-1: no usable jars (need >=4 hourly readings per jar).")
    st = pd.DataFrame({"switch_time_h": switch_times,
                       "batch_id":[b for b,_,_ in groups], "jar_id":[j for _,j,_ in groups],
                       "sugar_gL":[s for _,_,s in groups]})
    st["alpha"] = st["sugar_gL"].map(lambda s: ALPHA_DESIGN.get(s, (np.nan,np.nan))[1])
    summary = st.groupby("sugar_gL")["switch_time_h"].agg(["mean","std","count"])
    fig, ax = plt.subplots(figsize=(6.5,4.5))
    for s in sorted(st["sugar_gL"].unique()):
        sub = st[st.sugar_gL==s]
        a = ALPHA_DESIGN.get(s,(np.nan,np.nan))[1]
        ax.errorbar([0],[sub.switch_time_h.mean()], yerr=sub.switch_time_h.std()/max(1,len(sub)-.5), fmt="o",
                    label=f"{s} g/L (alpha~{a:.2f})", capsize=4)
    ax.set_xlabel("sugar concentration group"); ax.set_ylabel("phase-switch time (h, proxy)")
    ax.set_title("CS-1 yeast: switch-time spread vs sugar speed")
    fig.tight_layout(); p = os.path.join(outdir("cs1", demo), ("DEMO_" if demo else "")+"cs1_switch_times.png")
    fig.savefig(p, dpi=140)
    # pre-registered verdict: spread peak near alpha~1?
    # NOTE: absolute std, not CV — low-alpha groups floor near 0 h (freezing), which would
    # inflate CV artificially; compare spread across the ladder instead and eyeball summary.txt.
    spreads = summary["std"].sort_values(ascending=False)
    peak_sugar = float(spreads.index[0])
    peak_alpha = ALPHA_DESIGN.get(peak_sugar, (np.nan, np.nan))[1]  # [1] is alpha, not depletion hours
    print("\n== CS-1 verdict lines (pre-registered in docs/47) ==")
    print(f"  max switch-time spread at {peak_sugar} g/L (alpha~{peak_alpha:.2f})")
    if 0.5 <= peak_alpha <= 1.5:
        print("  VERDICT: variability peaks near alpha=1 -> SUPPORTS A4-analog threshold prediction (this substrate).")
    else:
        print(f"  VERDICT: no threshold structure at alpha~1 on this data -> null result; report as such.")
    with open(os.path.join(outdir("cs1", demo), ("DEMO_" if demo else "")+"summary.txt"), "w") as f:
        f.write(summary.to_string() + "\n")

# ---------------------------------------------------------------- CS-2 Physarum allocation
def analyze_cs2(df, demo=False):
    """Two modes by schema (run the toolkit once per file type):
       patches: date, patch_id, oats_remaining, slime_area_squares
       maze:    trial, route_taken [, repeated_from_yesterday]"""
    if {"trial","route_taken"} <= set(df.columns):  # ---- maze mode (descriptive tally)
        need = {"trial","route_taken"}
        if missing := need - set(df.columns): sys.exit(f"CS-2 maze CSV missing: {missing}")
        df["short"] = df.route_taken.astype(str).str.lower().isin(["short","s"])
        n = len(df); third = max(1, n//3)
        early, late = df.short[:third].mean(), df.short[-third:].mean()
        fig, ax = plt.subplots(figsize=(6.5,4))
        ax.plot(df.trial, df.short.astype(int), ".-")
        ax.set_xlabel("trial"); ax.set_ylabel("short route taken (1/0)")
        ax.set_title("CS-2 maze: route choice over trials")
        fig.tight_layout(); p = os.path.join(outdir("cs2", demo), ("DEMO_" if demo else "")+"cs2_maze.png")
        fig.savefig(p, dpi=140)
        print("\n== CS-2 maze verdict lines ==")
        print(f"  short-route rate: first third {early:.0%} -> last third {late:.0%}")
        if late > early + 0.15:
            print("  VERDICT: route preference strengthens over trials -> trace-like persistence present (behavioral N3 analog).")
        else:
            print("  VERDICT: no strengthening detected at this trial count; extend sessions or report as null.")
        return
    # ---- patches mode
    need = {"date","patch_id","oats_remaining","slime_area_squares"}
    if missing := need - set(df.columns): sys.exit(f"CS-2 patches CSV missing: {missing}. Schema in docs/citizen_onepagers/cs2_physarum_allocation.md")
    df["date"] = pd.to_datetime(df.date, errors="coerce")
    if df.date.isna().all(): df["date"] = df.index  # fall back to row order if dates unparseable
    rows=[]
    for d, g in df.groupby("date", sort=True):
        tot_o = g.oats_remaining.sum(); tot_s = g.slime_area_squares.sum()
        if len(g) < 3 or tot_o <= 0 or tot_s <= 0: continue
        vs = (g.oats_remaining/tot_o).to_numpy(); ss = (g.slime_area_squares/tot_s).to_numpy()
        corr = float(np.corrcoef(vs, ss)[0, 1]) if (np.std(vs) > 0 and np.std(ss) > 0) else np.nan
        rows.append((str(d)[:10], corr,
                     float(np.median(np.abs(np.log(np.maximum(ss,1e-6)/np.maximum(vs,1e-6)))))))
    if not rows: sys.exit("CS-2: need >=3 patches with nonzero oats and slime per date.")
    res = pd.DataFrame(rows, columns=["date","corr_value_slime","median_abs_log_ratio"])
    fig, ax = plt.subplots(figsize=(6.5,4.5))
    for d, g in df.groupby("date", sort=True):
        tot_o=g.oats_remaining.sum(); tot_s=g.slime_area_squares.sum()
        if tot_o>0 and tot_s>0:
            ax.scatter(g.oats_remaining/tot_o, g.slime_area_squares/tot_s, label=str(d)[:10], s=40)
    lo,hi=[0.25,1],[0.25,4]
    ax.plot(lo,hi,"--",color="gray",label="proportional (slime share = oat share)")
    ax.set_xlabel("oat value share per patch"); ax.set_ylabel("slime area share per patch")
    ax.set_title("CS-2: does slime reallocate in proportion to food value?")
    ax.legend(fontsize=7, loc="upper left"); fig.tight_layout()
    p = os.path.join(outdir("cs2", demo), ("DEMO_" if demo else "")+"cs2_allocation.png")
    fig.savefig(p, dpi=140)
    med = float(res.median_abs_log_ratio.mean()); corr = float(np.nanmean(res.corr_value_slime))
    print("\n== CS-2 patches verdict lines ==")
    print(f"  mean corr(value share, slime share) across dates: {corr:.2f}; median |log ratio| deviation: {med:.2f}")
    if corr > 0.7 and med < np.log(2):
        print("  VERDICT: reallocation tracks food value within ~2x -> budget-argmax signature present (pilot scale).")
    else:
        print("  VERDICT: no proportional-reallocation structure detected; report as null or extend observation window.")

# ---------------------------------------------------------------- CS-3 daphnia flicker
def analyze_cs3(df, demo=False):
    need = {"session_date","animal_id","flicker_rate_hz","trial_number","responded_0_or_1"}
    if missing := need - set(df.columns): sys.exit(f"CS-3 CSV missing: {missing}")
    agg = df.groupby("flicker_rate_hz")["responded_0_or_1"].agg(["mean","count"])
    lo, hi = binom_ci(agg["mean"], agg["count"])
    fig, ax = plt.subplots(figsize=(6.5,4.5))
    ax.errorbar(np.log10(agg.index), agg["mean"], yerr=[agg["mean"]-lo, hi-agg["mean"]], fmt="o-", capsize=3)
    ax.axhline(0.5, ls=":", color="gray")
    ax.set_xlabel("log10 flicker rate (Hz)"); ax.set_ylabel("response reliability")
    ax.set_title("CS-3 daphnia: tracking reliability vs environmental speed")
    fig.tight_layout(); p = os.path.join(outdir("cs3", demo), ("DEMO_" if demo else "")+"cs3_reliability.png")
    fig.savefig(p, dpi=140)
    below50 = agg[agg["mean"]<0.5].index.min() if (agg["mean"]<0.5).any() else None
    print("\n== CS-3 verdict lines ==")
    if below50 is not None:
        print(f"  reliability crosses 50% at ~{below50} Hz -> measured W1-style boundary (period ~{1/below50:.2f} s).")
    else:
        print("  no crossing found in tested range -> flat response curve; report as real finding.")

# ---------------------------------------------------------------- CS-4 aphid pilot (descriptive only)
def analyze_cs4(df, demo=False):
    need = {"date_time","pot_id","leaf_section","aphid_cluster_count"}
    if missing := need - set(df.columns): sys.exit(f"CS-4 CSV missing: {missing}")
    df["date"] = pd.to_datetime(df["date_time"]).dt.date
    daily = df.groupby(["date","pot_id"])["aphid_cluster_count"].sum().unstack()
    fig, ax = plt.subplots(figsize=(6.5,4))
    for col in daily.columns:
        ax.plot(daily.index, daily[col], marker=".", label=f"pot {col}")
    ax.set_ylabel("total aphid clusters/day"); ax.legend(); ax.grid(alpha=.3)
    ax.set_title("CS-4: colony totals (fast vs slow water withholding — pilot scale)")
    fig.tight_layout(); p = os.path.join(outdir("cs4", demo), ("DEMO_" if demo else "")+"cs4_daily.png")
    fig.savefig(p, dpi=140)
    print("\n== CS-4 note ==")
    print("  Descriptive pilot (n=2 pots). Pool across households before any verdict; see docs/47 CS-4.")

# ---------------------------------------------------------------- CS-5 human catch
def analyze_cs5(df, demo=False):
    need = {"participant_id","distance_m","speed_bucket","trial_number","caught_0_or_1"}
    if missing := need - set(df.columns): sys.exit(f"CS-5 CSV missing: {missing}")
    SPEED_MID = {"gentle":3.0, "normal":6.0, "hard":9.0}  # m/s; refine with video frame counts
    df["arrival_ms"] = df.distance_m / df.speed_bucket.map(SPEED_MID) * 1000
    cell = df.groupby(["distance_m","speed_bucket"])["caught_0_or_1"].mean().unstack()
    fig, axes = plt.subplots(1,2, figsize=(9,4), sharey=True)
    for ax_, d in zip(axes,[2,4]):
        if d in cell.index:
            sub = cell.loc[d]
            order=[b for b in ["gentle","normal","hard"] if b in sub.index]
            ax_.bar(order, sub[order], color=["#4c9f70","#e8a33d","#c0504d"][:len(order)])
        ax_.set_title(f"throw distance {d} m"); ax_.set_ylabel("catch rate") if d==2 else None
    fig.suptitle("CS-5: catch rate vs arrival margin (misses should cluster at short margins)")
    fig.tight_layout(); p = os.path.join(outdir("cs5", demo), ("DEMO_" if demo else "")+"cs5_catch.png")
    fig.savefig(p, dpi=140)
    # logistic: caught ~ arrival_ms (+ rt if present) via scipy
    X = np.c_[np.ones(len(df)), df.arrival_ms.to_numpy()]
    y = df.caught_0_or_1.astype(int).to_numpy()
    def nll(b):
        z = X@b; return -np.sum(y*z - np.logaddexp(0,z)) + 1e-6*np.sum(b**2)
    res = minimize(nll, np.zeros(2), method="BFGS")
    slope = res.x[1]
    thr = -res.x[0]/slope if slope!=0 else float("nan")
    print("\n== CS-5 verdict lines ==")
    print(f"  logistic slope on arrival_ms: {slope:.4f} per ms (negative expected)")
    print(f"  model 50%-catch margin ~{thr:.0f} ms; compare against ~250-400 ms visuomotor budget from docs/18.")
    if slope < -1e-3 and 150 <= thr <= 600:
        print("  VERDICT: misses track arrival margin within predicted band -> W2-style ceiling signature present.")
    else:
        print("  VERDICT: no margin-threshold structure in this pool; report as null (check RT-dominance instead).")

# ---------------------------------------------------------------- CS-8 tactile catch duo
CUES_CS8 = ["blind", "gentle", "normal", "hard", "hold"]
# blind = no touch (zero-information control); gentle/normal/hard = 1/2/3 taps;
# hold = sustained press feint, where caught_0_or_1 means the catcher correctly withheld.
def analyze_cs8(df, demo=False):
    need = {"pair_id", "block_number", "cue_type", "caught_0_or_1"}
    if missing := need - set(df.columns): sys.exit(f"CS-8 CSV missing: {missing}. Expected schema in docs/citizen_onepagers/cs8_tactile_catch.md")
    bad = set(df.cue_type.unique()) - set(CUES_CS8)
    if bad: sys.exit(f"CS-8 unknown cue_type values: {bad}; expected one of {CUES_CS8}")
    fig, axes = plt.subplots(1, 2, figsize=(9.5, 4)); ax_l, ax_r = axes
    # left: success rate per cue type
    by_cue = df.groupby("cue_type")["caught_0_or_1"].agg(["mean", "count"])
    order = [c for c in CUES_CS8 if c in by_cue.index]
    ax_l = axes[0]
    colors = {"blind": "#9aa0a6", "gentle": "#4c9f70", "normal": "#e8a33d", "hard": "#c0504d", "hold": "#7b5ea7"}
    ax_l.bar(order, by_cue.loc[order, "mean"], color=[colors[c] for c in order])
    n = by_cue.loc[order, "count"]
    z = 1.96
    err = z * np.sqrt(by_cue.loc[order, "mean"] * (1 - by_cue.loc[order, "mean"]) / n)
    ax_l.errorbar(order, by_cue.loc[order, "mean"], yerr=err, fmt="none", capsize=4, color="#333")
    ax_l.set_ylim(0, 1.05); ax_l.set_ylabel("success rate (catch / correctly-withheld)")
    ax_l.set_title("CS-8: touch-only channel — success by cue type")
    # right: learning curves per block, cued throws vs blind
    throw_df = df[df.cue_type != "hold"]
    for label, sub in [("cued (gentle/normal/hard)", throw_df[throw_df.cue_type != "blind"]),
                       ("blind (no touch)", throw_df[throw_df.cue_type == "blind"])]:
        if len(sub):
            g = sub.groupby("block_number")["caught_0_or_1"].mean()
            ax_r.plot(g.index, g.values, marker="o", label=label)
    ax_r.set_xlabel("session block (practice)"); ax_r.set_ylabel("catch rate")
    ax_r.set_ylim(0, 1.05); ax_r.legend(loc="lower right", fontsize=8)
    ax_r.set_title("CS-8: does practice teach the channel?")
    fig.tight_layout(); p = os.path.join(outdir("cs8", demo), ("DEMO_" if demo else "") + "cs8_tactile.png")
    fig.savefig(p, dpi=140)
    # verdict lines (pre-registered rules from docs/47 CS-8)
    cued = throw_df[throw_df.cue_type != "blind"]
    blind = throw_df[throw_df.cue_type == "blind"]
    holds = df[df.cue_type == "hold"]
    print("\n== CS-8 verdict lines ==")
    if len(cued) and len(blind):
        d = cued.caught_0_or_1.mean() - blind.caught_0_or_1.mean()
        se = np.sqrt(cued.caught_0_or_1.var(ddof=1)/len(cued) + blind.caught_0_or_1.var(ddof=1)/max(len(blind), 2))
        lo, hi = d - 1.96*se, d + 1.96*se
        print(f"  information gain Δ (cued − blind catch rate): {d:+.3f} [95% CI {lo:+.3f}..{hi:+.3f}]")
        if lo > 0:
            print("  VERDICT: touch channel carries decision-relevant information — cued throws beat no-touch controls.")
        else:
            print("  VERDICT: Δ interval covers zero — tap cues add nothing measurable over blind throwing (localize: peripheral audition may dominate, or coupling isn't the bottleneck).")
    else:
        print("  [skip] need both cued and blind throw trials for the information-gain verdict.")
    if len(holds):
        hp = holds.caught_0_or_1.mean()
        per_block = holds.groupby("block_number")["caught_0_or_1"].mean().reset_index(name="rate")
        slope = per_block.corr(method="spearman").iloc[0, 1] if len(per_block) > 2 else float("nan")
        print(f"  hold-withholding accuracy: {hp:.3f} (chance = 0.5); block learning slope (Spearman): {slope:+.3f}")
        if hp >= 0.75 and (not np.isfinite(slope) or slope > -0.2):
            print("  VERDICT: inhibition is supported by the touch channel alone.")
        elif hp < 0.6:
            print("  VERDICT: feint withholding near chance — action gating is NOT carried by this channel at this resolution.")
        else:
            print("  VERDICT: partial inhibition signal; more blocks/pairs needed before calling it either way.")
    if "role_block" in df.columns and df.role_block.nunique() > 1:
        asym = {r: round(float(df[df.role_block == r].caught_0_or_1.mean()), 3) for r in sorted(df.role_block.unique())}
        print(f"  direction check (success by role_block): {asym} — large gaps mean the channel is orientation-dependent.")
    if not demo:
        npairs = df.pair_id.nunique()
        print(f"  pairs pooled: {npairs}" + (" (<10 — per-pair noise; pool more before any verdict means anything)" if npairs < 10 else ""))

# ---------------------------------------------------------------- CS-6 ant m_i measurement
def analyze_cs6(df, demo=False):
    need = {"site_id","week_block","refresh_interval_h","hour_index","ant_count_per_photo"}
    if missing := need - set(df.columns): sys.exit(f"CS-6 CSV missing: {missing}")
    trips = df[["trip_id","round_trip_seconds"]].dropna() if "round_trip_seconds" in df else pd.DataFrame()
    loop_s = float(trips.round_trip_seconds.median()) if len(trips) else float("nan")

    # Per refresh block: per-dot traffic shares, then reallocation lag for the fastest-moving dot.
    d = df[df.hour_index >= 0].copy()  # drop sentinel rows (e.g., trip-only rows)
    lags = []
    for (wb, iv), g in d.groupby(["week_block","refresh_interval_h"]):
        piv = g.pivot_table(index="hour_index", columns="dot_distance_cm",
                            values="ant_count_per_photo", aggfunc="sum")
        if piv.shape[1] < 2: continue
        shares = piv.div(piv.sum(axis=1), axis=0)  # per-hour dot shares (rows=sum over dots)
        # lag for the dot whose share moves most: first hour its 3-pt rolling mean deviates >15pp from start
        best = np.nan
        for col in shares.columns:
            s = shares[col].rolling(3, min_periods=1).mean()
            base = s.iloc[0]
            dev = (s - base).abs()
            hit = np.where(dev > 0.15)[0]
            lag_h = float(hit[0]) if len(hit) else np.nan
            best = lag_h if np.isnan(best) else min(best, lag_h)
        lags.append((float(iv), best))
    lag_df = pd.DataFrame(lags, columns=["refresh_h","lag_hours"])

    fig, ax = plt.subplots(figsize=(6.5,4.5))
    for _, row in lag_df.iterrows():
        if np.isfinite(row.lag_hours): ax.scatter([row.refresh_h],[row.lag_hours], s=80)
    if not np.isnan(loop_s):
        # P3 anchor: m_i = tau_env(refresh interval) / tau_loop(measured), tolerance ±0.28 log (Study-2)
        band_lo, band_hi = 1/np.e**0.28, np.e**0.28
        ax.axhspan(band_lo*lag_df.lag_hours.mean(), band_hi*lag_df.lag_hours.mean(), alpha=.15,
                   color="tab:green", label=f"m_i≈1 ±0.28 log (band around mean lag)")
    ax.set_xlabel("bait refresh interval (h) = tau_env proxy")
    ax.set_ylabel("traffic reallocation lag (h)")
    ax.set_title("CS-6: colony re-decision lag vs environmental clock")
    if not np.isnan(loop_s): ax.legend(loc="upper left", fontsize=8)
    fig.tight_layout(); p = os.path.join(outdir("cs6", demo), ("DEMO_" if demo else "")+"cs6_lag.png")
    fig.savefig(p, dpi=140)

    print("\n== CS-6 verdict lines ==")
    if np.isnan(loop_s):
        print("  round_trip_seconds missing -> cannot compute m_i yet; collect the timed trips (see one-pager).")
        return
    print(f"  measured individual loop time ~{loop_s:.0f} s (median of {len(trips)} trips) — this is the number Study-7b lacks.")
    # tau_env here is experimenter-set, so m_i = refresh/loop is informational, not a pass/fail band:
    # P3's testable content is whether re-decision LAG tracks the environmental clock (lag ~ interval).
    finite = lag_df.dropna()
    if len(finite) >= 2 and np.all(np.diff(finite.refresh_h.to_numpy()) > 0):
        slope, intercept = np.polyfit(finite.refresh_h, finite.lag_hours, 1)
        r = np.corrcoef(finite.refresh_h, finite.lag_hours)[0,1]
        print(f"  lag vs refresh interval: slope {slope:.2f} h/h, corr {r:.2f}")
        if r > 0.8 and slope > 0:
            print("  VERDICT: colony re-decision tracks the environmental clock (lag scales with tau_env)"
                  " -> P3-style coupling present at L1->L2; report m_i table below as anchor data.")
        else:
            print("  VERDICT: lag does not scale cleanly with refresh interval -> colony clock is NOT"
                  " locked to environmental speed in this setup; first measured deviation, report honestly.")
    for _, row in lag_df.iterrows():
        m_i = row.refresh_h*3600/loop_s
        print(f"  anchor table: refresh {row.refresh_h:.0f} h -> m_i (tau_env/tau_loop) ~{m_i:.1f},"
              f" reallocation lag ~{row.lag_hours if np.isfinite(row.lag_hours) else float('nan'):.1f} h")
    print("  note: pool across sites/households before any verdict; one trail network is a pilot.")

# ---------------------------------------------------------------- tiny stats helper (no extra deps)
def binom_ci(p, n):
    z=1.96; den=n.to_numpy(float); phat=np.asarray(p,float)
    margin = z*np.sqrt(phat*(1-phat)/np.maximum(den,1))
    return np.clip(phat-margin,0,1), np.clip(phat+margin,0,1)

# ---------------------------------------------------------------- demo data generation (SYNTHETIC — labeled DEMO)
def make_demo():
    os.makedirs(DEMO_DIR, exist_ok=True); rng = np.random.default_rng(7)
    # CS-1: switch time peaks near alpha~1 (5 g/L), flat/noisy at 2 g/L
    rows=[]
    for batch in ["B1","B2"]:
        sd_by_sugar = {2:0.35, 5:1.0, 10:0.4, 20:0.2}  # spread peaks near alpha~1 (5 g/L)
        for jar_i,(sugar,st,mu) in enumerate([(2,0.8,0.4),(5,2.0,1.6),(10,4.0,3.2),(20,8.0,7.0)]):
            for j in range(6):
                sw = max(0.05, rng.normal(mu, sd_by_sugar[sugar]))
                hours = np.arange(0,int(sw)+4)
                curve = 1/(1+np.exp(-(hours-sw)*3))*rng.uniform(.7,1.0,len(hours))+rng.normal(0,3,len(hours))
                for h,c in zip(hours,np.clip(curve,0,100)):
                    rows.append(dict(batch_id=batch,jar_id=f"J{jar_i}-{j}",sugar_g_per_L=sugar,hour=h,turbidity=round(c,1)))
    pd.DataFrame(rows).to_csv(f"{DEMO_DIR}/cs1_demo.csv", index=False)
    # CS-2 patches: slime follows value share after a lag; maze: short-route preference strengthens
    rows=[]
    oats={"P1":8,"P2":6,"P3":4,"P4":2}
    for d in range(1,11):
        tot_o=sum(oats.values()); tot_s=5+d*3.5
        lag_share = {k: v/tot_o for k,v in oats.items()} if d<=3 else None  # days 1-3: no reallocation yet
        vs = np.array([oats[k]/tot_o for k in ["P1","P2","P3","P4"]])
        target_ss = vs if d>3 else np.full(4,0.25)
        ss = target_ss*rng.uniform(.85,1.15,4); ss=ss/ss.sum()
        for (k,_),area in zip(oats.items(), ss*tot_s):
            rows.append(dict(date=f"2026-03-{d:02d}",patch_id=k,oats_remaining=oats[k],slime_area_squares=int(round(area))))
    pd.DataFrame(rows).to_csv(f"{DEMO_DIR}/cs2_demo.csv", index=False)
    rows=[]
    for t in range(1,25):
        p_short = 0.45+0.45*(t/24)+rng.normal(0,.08)
        rows.append(dict(date=f"2026-03-{t:02d}",trial=t,route_taken="short" if rng.random()<p_short else "long",
                         repeated_from_yesterday=int(rng.random()<min(.9,p_short))))
    pd.DataFrame(rows).to_csv(f"{DEMO_DIR}/cs2_maze_demo.csv", index=False)
    # CS-3: reliability falls with rate
    rows=[]
    for hz in [0.5,1,2,4,8]:
        p = {0.5:.95,1:.85,2:.6,4:.35,8:.15}[hz]
        for a in range(4):
            for t in range(30): rows.append(dict(session_date="2026-01-0%d"%(a%9+1),animal_id=f"A{a}",flicker_rate_hz=hz,trial_number=t,responded_0_or_1=int(rng.random()<p)))
    pd.DataFrame(rows).to_csv(f"{DEMO_DIR}/cs3_demo.csv", index=False)
    # CS-4: two pots diverging after withholding
    rows=[]; dates=pd.date_range("2026-02-01",periods=28,freq="D")
    for pot in ["A","B"]:
        base = 30 if pot=="A" else 30
        for d_i,d in enumerate(dates):
            decay = np.exp(-max(0,(d_i-7))/ (1.5 if pot=="A" else 6))*base + rng.normal(0,2)
            for sec in range(4): rows.append(dict(date_time=str(d),pot_id=pot,leaf_section=f"S{sec}",aphid_cluster_count=max(0,int(round(decay/4+rng.normal(0,.5)))),water_ml_given_today=(60 if d_i<7 else (10 if pot=="A" and d_i<12 else 30))))
    pd.DataFrame(rows).to_csv(f"{DEMO_DIR}/cs4_demo.csv", index=False)
    # CS-5: catch prob logistic in arrival ms
    rows=[]; pid=0
    for p_ in range(6):
        rt = rng.normal(230,25)
        for d,b in [(2,"gentle"),(2,"normal"),(2,"hard"),(4,"gentle"),(4,"normal"),(4,"hard")]:
            v={"gentle":3.0,"normal":6.0,"hard":9.0}[b]; arr=d/v*1000
            for t in range(30):
                pr = 1/(1+np.exp(-( - (arr-420)/60 )))*rng.uniform(.8,1.05)
                rows.append(dict(participant_id=f"P{p_}",distance_m=d,speed_bucket=b,trial_number=t,caught_0_or_1=int(rng.random()<pr),rt_ms=round(rt+rng.normal(0,20))))
    pd.DataFrame(rows).to_csv(f"{DEMO_DIR}/cs5_demo.csv", index=False)
    # CS-6: lag scales with refresh; loop ~90 s
    rows=[]; trip_id=0
    for wb in [1,2,3]:
        iv=[6,24,72][wb-1]
        for h in range(0,int(iv)+8):
            shares = {"near":max(.05,.9*np.exp(-h/(iv/6))+rng.normal(0,.05)), "mid":min(.95,.3+h/(iv*4))}
            for dot,sh in shares.items():
                rows.append(dict(site_id="S1",week_block=wb,refresh_interval_h=iv,hour_index=h,dot_distance_cm={"near":20,"mid":60}[dot],ant_count_per_photo=int(50*sh+rng.normal(0,3))))
        for t in range(8): rows.append(dict(site_id="S1",week_block=wb,refresh_interval_h=iv,hour_index=-1,dot_distance_cm=20,ant_count_per_photo=np.nan))
    df6=pd.DataFrame(rows); trips=[]
    for i in range(40):
        trips.append(dict(trip_id=f"T{i}",round_trip_seconds=int(rng.normal(95,15))))
    df6.to_csv(f"{DEMO_DIR}/cs6_demo.csv", index=False)  # main counts CSV
    pd.DataFrame(trips).to_csv(f"{DEMO_DIR}/cs6_demo_trips.csv", index=False)
    # CS-8: touch-only channel — cued throws beat blind, feint withholding improves with practice.
    # Appended last so every earlier RNG draw is unchanged (committed demo artifacts stay reproducible).
    rows = []
    for p_i in range(3):
        base = rng.normal(.50, .05)
        bonus = {"gentle": .35, "normal": .25, "hard": .12}
        for blk in range(1, 6):
            role = "AB" if blk <= 3 else "BA"
            for cue, ntr in [("blind", 20), ("gentle", 20), ("normal", 20), ("hard", 20), ("hold", 20)]:
                if cue == "hold":
                    pr = min(.95, .55 + .07 * blk)
                elif cue == "blind":
                    pr = float(np.clip(base, .02, .98))
                else:
                    # channel-use skill grows with practice: full bonus only by the last block
                    pr = float(np.clip(base + bonus[cue] * (0.2 + 0.16 * blk), .02, .98))
                for t in range(ntr):
                    rows.append(dict(date_time=f"2026-04-{blk:02d} 17:{t//3:02d}", pair_id=f"P{p_i+1}", block_number=blk,
                                     cue_type=cue, caught_0_or_1=int(rng.random() < pr), role_block=role))
    pd.DataFrame(rows).to_csv(f"{DEMO_DIR}/cs8_demo.csv", index=False)
    print(f"demo data written to {DEMO_DIR}/ (SYNTHETIC — labeled DEMO)")

# ---------------------------------------------------------------- CLI
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("exp", nargs="?", choices=["cs1","cs2","cs3","cs4","cs5","cs6","cs8","all"])
    ap.add_argument("paths", nargs="*", help="CSV files or a directory to scan")
    ap.add_argument("--demo", action="store_true", help="generate + analyze synthetic DEMO data end-to-end")
    args = ap.parse_args()
    if args.demo:
        make_demo(); print("\n*** DEMO MODE: all numbers below come from SYNTHETIC data. ***")
        for exp in ["cs1","cs2","cs3","cs4","cs5","cs6","cs8"]:
            df = load_csvs(glob.glob(f"{DEMO_DIR}/{exp}_demo*.csv"))
            globals()[f"analyze_{exp}"](df, demo=True)
        # CS-2 maze is a separate file type (different schema); analyze it on its own
        maze = load_csvs(glob.glob(f"{DEMO_DIR}/cs2_maze_demo.csv"))
        if len(maze): analyze_cs2(maze, demo=True)
        return
    if not args.exp: ap.print_help(); sys.exit(1)
    files=[]
    for p in args.paths:
        files += glob.glob(os.path.join(p,"**","*.csv"), recursive=True) if os.path.isdir(p) else [p]
    exps = ["cs1","cs2","cs3","cs4","cs5","cs6","cs8"] if args.exp=="all" else [args.exp]
    for e in exps:
        if args.exp == "all":
            # mixed-directory mode: match by basename prefix OR any directory segment
            # (e.g. submissions/cs2-patches/siteA.csv matches cs2). Full paths never start
            # with the code, so path-prefix matching alone silently finds nothing.
            sub=[f for f in files
                 if os.path.basename(f).lower().startswith(e)
                 or any(seg.lower().startswith(e) for seg in f.replace(os.sep,"/").split("/")[:-1])]
        else:
            # explicit single experiment: trust the caller's paths, no name filtering
            # (submissions/cs2-patches/ etc. may contain arbitrarily-named participant CSVs)
            sub=files
        if not sub: print(f"[{e}] no matching CSVs found in {args.paths}"); continue
        df = load_csvs(sub)
        globals()[f"analyze_{e}"](df, demo=False)

if __name__ == "__main__":
    main()
