#!/usr/bin/env python3
"""Probe (not a re-run): does trace/hybridA actually LEARN the current task, or do their
perfect retention scores reflect reduced plasticity? Measures final MSE on the LAST task
after sequential training, for naive/trace/EWC/hybridA at two configs."""
import sys, numpy as np
sys.path.insert(0, "falsification_studies")
from study9_n6_repair import run_rule, task_targets, M_SITES, K_TASKS

def current_task_mse(rule, beta, kappa, sm, seed):
    rng_t = np.random.default_rng(1000 + seed)
    T, centers = task_targets(rng_t)
    # replicate run_rule's loop but return final MSE on last task
    s = rng_t.standard_normal(M_SITES) * 0.1
    Mtr = np.zeros(M_SITES); F = np.zeros(M_SITES); s_star = None
    LR, T_TRAIN, TRACE_CAP, LAMBDA_EWC = 0.15, 400, 2.0, 1.0
    for k in range(K_TASKS):
        stim = centers[k]
        for t in range(T_TRAIN):
            g = 2.0 * (s - T[k]) / M_SITES
            if sm == "per_step":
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

for sm in ("per_step", "event"):
    for beta, kappa in ((0.5, 0.12), (0.95, 0.12)):
        print(f"{sm} b={beta} k={kappa}: final-task MSE (lower=better learning)")
        for rule in ("naive", "trace", "ewc", "hybridA"):
            vals = [current_task_mse(rule, beta, kappa, sm, i) for i in range(6)]
            print(f"  {rule:8s}: {np.mean(vals):.4f} ± {np.std(vals):.4f}")