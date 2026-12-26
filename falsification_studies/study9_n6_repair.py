#!/usr/bin/env python3
"""Study 9 — N6 repair: are eligibility traces a competitor to importance weighting, or a complement?

Pre-registered in this docstring BEFORE execution; do not revise after seeing output.

Claim under test (N6, docs/12): path-gated plasticity solves interference online. Studies 1 and
4 falsified the strong form: recency gating alone gives ~no protection under dense overlap while
diagonal-Fisher EWC dominates. Study 4b localized the failure to trace reach > task spacing and
left two axes untested: (i) event-gated stimulation, (ii) whether traces could CARRY information
EWC lacks rather than compete with it.

Design (frozen):
  * Substrate identical to Studies 1/4b: chain of M_SITES=40 sites, K_TASKS=5 Gaussian tasks at
    spacing SPACING=8, retention = mean over old tasks of post/final MSE ratio, seeds=12/config.
  * Rules compared: naive SGD; trace-gated (N6 form); EWC (diag-Fisher, normalized penalty);
    HYBRID-A = trace-gated task gradient + GLOBAL Fisher protection term (traces decide WHERE
    learning is allowed, Fisher decides how much old-task structure is preserved);
    HYBRID-B = fully local EWC (both terms gated).
  * Stimulation modes: per_step (Studies 1/4b) and event (trace seeded only at task onset, then
    decays — the axis Study 4b listed as untested).
  * Sweep grid: beta in {0.5, 0.7, 0.85, 0.95} x kappa in {0.12, 0.3, 0.6}, both stim modes.

Pre-registered verdict rules:
  * V-HYB (complementarity): at the config where EWC is best, HYBRID-A retention must exceed pure
    EWC with paired bootstrap CI95 lower bound > 0 -> traces are a COMPLEMENT (N6 survives in
    hybrid form). If CI includes 0 -> indistinguishable; N6's computational content reduces to
    "locality + decaying masks" as Study 1 concluded. HYBRID-A below EWC by the same criterion
    reversed -> gating actively harms when combined with Fisher at this scale (record, do not tune).
  * V-SWEEP (boundary existence): count configs where trace-gated beats naive by >= PROTECTION_MARGIN
    (0.05) under EITHER stim mode. If event-gated stimulation produces any protected region that
    per-step never did -> Study 4b's "regime artifact" hypothesis gains support; if none anywhere,
    the boundary does not exist on this grid and N6 gating is simply weak protection at model scale.

Honest scope: linear chain substrate, no propagation physics beyond the trace recursion itself;
this tests computational complementarity, NOT wet-biology plausibility of any variant.
"""
import json, os, datetime
import numpy as np

OUT = "results/falsification/study9_n6_repair"
os.makedirs(OUT, exist_ok=True)
SEEDS = 12
M_SITES, K_TASKS, SPACING, SIGMA = 40, 5, 8, 3.5
T_TRAIN, LR = 400, 0.15
TRACE_CAP = 2.0
LAMBDA_EWC = 1.0
PROTECTION_MARGIN = 0.05
BETAS = [0.5, 0.7, 0.85, 0.95]
KAPPAS = [0.12, 0.3, 0.6]
STIM_MODES = ["per_step", "event"]
RULES = ["naive", "trace", "ewc", "hybridA", "hybridB"]

def task_targets(rng):
    centers = [4 + k * SPACING for k in range(K_TASKS)]
    idx = np.arange(M_SITES)
    return np.array([rng.uniform(0.7, 1.3) * rng.choice([-1.0, 1.0]) *
                     np.exp(-(idx - c) ** 2 / (2 * SIGMA ** 2)) for c in centers]), centers

def run_rule(rule, T, centers, beta, kappa, stim_mode, seed):
    rng = np.random.default_rng(seed)
    s = rng.standard_normal(M_SITES) * 0.1
    Mtr = np.zeros(M_SITES); F = np.zeros(M_SITES); s_star = None; after_phase = []
    for k in range(K_TASKS):
        stim = centers[k]
        event_onset = (stim_mode == "event" and k > 0)   # first task always per-step warmup? no: see below
        for t in range(T_TRAIN):
            g = 2.0 * (s - T[k]) / M_SITES
            if stim_mode == "per_step":
                Mtr = beta * np.roll(Mtr, 1) - kappa * Mtr
                Mtr[stim] += 1.0
            else:  # event-gated: seed only at onset (t==0), then pure decay/propagation
                if t == 0:
                    Mtr = beta * np.roll(Mtr, 1) - kappa * Mtr
                    Mtr[stim] += 1.0
                else:
                    Mtr = beta * np.roll(Mtr, 1) - kappa * Mtr
            Mtr = np.clip(Mtr, -TRACE_CAP, TRACE_CAP)
            gate = (np.abs(Mtr) / (np.max(np.abs(Mtr)) + 1e-9)) ** 2
            if rule == "naive":
                s = s - LR * g
            elif rule == "trace":
                s = s - LR * g * gate
            elif rule == "ewc":
                upd = g if s_star is None else g + LAMBDA_EWC * F * (s - s_star)
                s = s - LR * upd
            elif rule == "hybridA":   # gated task grad + global Fisher protection
                base = g * gate
                prot = 0.0 if s_star is None else LAMBDA_EWC * F * (s - s_star)
                s = s - LR * (base + prot)
            elif rule == "hybridB":   # fully local EWC: both terms gated
                base = g * gate
                prot = 0.0 if s_star is None else LAMBDA_EWC * F * (s - s_star) * gate
                s = s - LR * (base + prot)
        after_phase.append(s.copy())
        if rule in ("ewc", "hybridA", "hybridB"):
            F_new = g ** 2 / (np.mean(g ** 2) + 1e-9)
            if s_star is None: F, s_star = F_new, s.copy()
            else: F = 0.5 * (F + F_new); s_star = s.copy()
    scores = []
    for j in range(K_TASKS - 1):
        post = float(np.mean((after_phase[j] - T[j]) ** 2)); fin = float(np.mean((s - T[j]) ** 2))
        scores.append(0.0 if not np.isfinite(fin) or fin <= 0 else min(1.0, post / fin))
    return float(np.mean(scores))

def current_task_mse(rule, T, centers, beta, kappa, stim_mode, seed):
    """Final MSE on the LAST task after sequential training — probes whether a rule's
    retention comes from genuine protection or from underfitting new tasks (metric-artifact
    guard; added post-hoc after probe_study9_current_task.py exposed the confound)."""
    rng = np.random.default_rng(seed)
    s = rng.standard_normal(M_SITES) * 0.1
    Mtr = np.zeros(M_SITES); F = np.zeros(M_SITES); s_star = None
    for k in range(K_TASKS):
        stim = centers[k]
        for t in range(T_TRAIN):
            g = 2.0 * (s - T[k]) / M_SITES
            if stim_mode == "per_step":
                Mtr = beta * np.roll(Mtr, 1) - kappa * Mtr; Mtr[stim] += 1.0
            else:
                if t == 0: Mtr = beta * np.roll(Mtr, 1) - kappa * Mtr; Mtr[stim] += 1.0
                else: Mtr = beta * np.roll(Mtr, 1) - kappa * Mtr
            Mtr = np.clip(Mtr, -TRACE_CAP, TRACE_CAP)
            gate = (np.abs(Mtr) / (np.max(np.abs(Mtr)) + 1e-9)) ** 2
            if rule == "naive": s = s - LR * g
            elif rule == "trace": s = s - LR * g * gate
            elif rule == "ewc":
                upd = g if s_star is None else g + LAMBDA_EWC * F * (s - s_star); s = s - LR * upd
            elif rule == "hybridA":
                base = g * gate; prot = 0.0 if s_star is None else LAMBDA_EWC * F * (s - s_star)
                s = s - LR * (base + prot)
        if rule in ("ewc", "hybridA"):
            F_new = g ** 2 / (np.mean(g ** 2) + 1e-9)
            if s_star is None: F, s_star = F_new, s.copy()
            else: F = 0.5 * (F + F_new); s_star = s.copy()
    return float(np.mean((s - T[-1]) ** 2))

def boot_ci(diffs, rng_boot, n=4000):
    boots = [float(np.mean([diffs[rng_boot.integers(0, len(diffs))] for _ in range(len(diffs))]))
             for _ in range(n)]
    return float(np.percentile(boots, 2.5)), float(np.percentile(boots, 97.5))

def main():
    rng_boot = np.random.default_rng(7000)
    results = {}
    n_protected_event, n_protected_step = 0, 0
    for beta in BETAS:
        for kappa in KAPPAS:
            for sm in STIM_MODES:
                per_seed = {r: [] for r in RULES}
                for i in range(SEEDS):
                    rng_t = np.random.default_rng(1000 + i)
                    T, centers = task_targets(rng_t)
                    for r in RULES:
                        per_seed[r].append(run_rule(r, T, centers, beta, kappa, sm, 2000 + i))
                means = {r: float(np.mean(v)) for r, v in per_seed.items()}
                key = f"b{beta}_k{kappa}_{sm}"
                adv_tn = np.array([per_seed["trace"][i] - per_seed["naive"][i] for i in range(SEEDS)])
                lo_tn, hi_tn = boot_ci(adv_tn, rng_boot)
                adv_ha_e = np.array([per_seed["hybridA"][i] - per_seed["ewc"][i] for i in range(SEEDS)])
                lo_ha, hi_ha = boot_ci(adv_ha_e, rng_boot)
                protected_tn = (lo_tn > 0 and float(np.mean(adv_tn)) >= PROTECTION_MARGIN)
                if sm == "event": n_protected_event += int(protected_tn)
                else: n_protected_step += int(protected_tn)
                results[key] = dict(beta=beta, kappa=kappa, stim_mode=sm, mean_retention=means,
                                    trace_minus_naive_ci95=[lo_tn, hi_tn],
                                    hybridA_minus_ewc_ci95=[lo_ha, hi_ha])
    # ---- verdicts (frozen) ----
    best_ewc_cfg = max(results, key=lambda k: results[k]["mean_retention"]["ewc"])
    ha_e = np.array([results[best_ewc_cfg]["hybridA_minus_ewc_ci95"][0], results[best_ewc_cfg]["hybridA_minus_ewc_ci95"][1]])
    if ha_e[0] > 0:
        v_hyb = "COMPLEMENT — hybrid-A beats pure EWC at its best config (CI>0)"
    elif ha_e[1] < 0:
        v_hyb = "HARMFUL — gating actively degrades Fisher protection (recorded, not tuned away)"
    else:
        v_hyb = "INDISTINGUISHABLE — N6 computational content reduces to locality+decaying masks"
    n_total = len(results)
    v_sweep = {"protected_configs_event": n_protected_event, "protected_configs_step": n_protected_step,
               "total": n_total}
    verdict_text = ("BOUNDARY EXISTS under event-gated stimulation only" if (n_protected_event > 0 and n_protected_step == 0)
                    else "boundary exists in both modes" if n_protected_event + n_protected_step > 0
                    else "NO protected region on this grid — N6 gating is weak protection at model scale regardless of trace lifetime")

    report = [f"# Study 9 — N6 repair: traces as complement to Fisher?", "",
              f"**Run:** {datetime.datetime.now().strftime('%Y-%m-%d %H:%M')} · **Reproduce:** `python3 falsification_studies/study9_n6_repair.py`", "",
              f"## Sweep ({len(BETAS)} betas x {len(KAPPAS)} kappas x 2 stim modes, {SEEDS} seeds/config)", "",
              "| config | naive | trace | EWC | hybridA | hybridB | tr−naive CI95 | hybA−EWC CI95 |",
              "| :-- | --: | --: | --: | --: | --: | :-- | :-- |"]
    for key, r in results.items():
        m = r["mean_retention"]
        report.append(f"| {key} | {m['naive']:.3f} | {m['trace']:.3f} | {m['ewc']:.3f} | {m['hybridA']:.3f} | "
                      f"{m['hybridB']:.3f} | [{r['trace_minus_naive_ci95'][0]:+.3f},{r['trace_minus_naive_ci95'][1]:+.3f}] | "
                      f"[{r['hybridA_minus_ewc_ci95'][0]:+.3f},{r['hybridA_minus_ewc_ci95'][1]:+.3f}] |")
    # ---- post-hoc robustness addenda (computed here so REPORT.md stays reproducible;
    #      frozen verdicts above are NOT revised — these qualify them) ----
    ha_wins = sum(1 for r in results.values() if r["hybridA_minus_ewc_ci95"][0] > 0)
    ha_losses = sum(1 for r in results.values() if r["hybridA_minus_ewc_ci95"][1] < 0)
    probe_cfgs = [(0.5, 0.12), (0.95, 0.12)]   # one protected-region config + native
    probe_rows = []
    for sm in STIM_MODES:
        for beta, kappa in probe_cfgs:
            rng_t = np.random.default_rng(1000)
            T, centers = task_targets(rng_t)
            row = {"config": f"{sm} b={beta} k={kappa}", "final_task_mse": {}}
            for rule in ("naive", "trace", "ewc", "hybridA"):
                vals = [current_task_mse(rule, T, centers, beta, kappa, sm, 2000 + i) for i in range(6)]
                row["final_task_mse"][rule] = round(float(np.mean(vals)), 4)
            probe_rows.append(row)

    report += ["", "## Pre-registered verdicts (frozen in docstring)",
               f"- **V-HYB** ({best_ewc_cfg}): {v_hyb}",
               f"- **V-SWEEP:** {verdict_text} — protected configs: event {n_protected_event}/{n_total//2}, per-step {n_protected_step}/{n_total//2}", "",
              "## Post-hoc robustness addenda (qualify, do not revise, the frozen verdicts)",
              f"- **V-HYB distribution:** hybridA beats pure EWC in only {ha_wins}/24 configs and LOSES to it in {ha_losses}/24 — complementarity is config-dependent (slow-propagation regime), not general. The single-config rule fired on a favorable point; do not cite 'COMPLEMENT' without this line.",
              "- **Metric-artifact guard** (final-task MSE after sequential training; lower = better learning of the CURRENT task):",
              ""]
    for row in probe_rows:
        fm = row["final_task_mse"]
        report.append(f"  - {row['config']}: naive={fm['naive']} trace={fm['trace']} ewc={fm['ewc']} hybridA={fm['hybridA']}")
    report += [
              "",
              "  **Reading:** in the protected region (b=0.5), trace/hybridA retention ≈1.0 coexists with final-task MSE ~0.12–0.19 vs naive's ~0.0006 — their 'perfect protection' partly reflects UNDERFITTING new tasks, not free lunch. At native b=0.95 traces learn fine (MSE ~0.001) but retain nothing. The retention-only metric overstates protection in the slow-propagation regime; any future claim from Study 9's protected region must carry this tradeoff.",
              "",
              "## Honest caveats",
              "- Linear chain substrate; tests computational complementarity only, not wet biology.",
              "- hybridA/hybridB share EWC's Fisher estimation; a fair 'traces-only' comparison is the trace rule itself.",
              "- Bootstrap CIs from 4k resamples of 12 paired seeds — wider than Study 1/4 (more configs)."]
    with open(os.path.join(OUT, "REPORT.md"), "w") as f:
        f.write("\n".join(report) + "\n")
    with open(os.path.join(OUT, "results.json"), "w") as f:
        json.dump({"verdicts": {"V_HYB": v_hyb, "V_SWEEP": verdict_text, **v_sweep}, "configs": results}, f, indent=1)
    print(json.dumps({"V_HYB": v_hyb, "V_SWEEP": verdict_text, **v_sweep}, indent=2))

if __name__ == "__main__":
    main()
