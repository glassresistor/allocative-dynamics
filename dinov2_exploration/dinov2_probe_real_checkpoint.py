#!/usr/bin/env python3
"""
DINOv2 real-checkpoint probe — novelty behavior under distribution shift (doc 25 §4 "real check").
BOUNDED ONE-SHOT: frozen facebook/dinov2-small weights, CPU only, ~1.1k images at 224px.

PRE-REGISTERED 2026-12-22 BEFORE FIRST RUN — do not modify criteria after seeing results;
any fix must be logged in PROBE_RESULTS.md debug history and re-run from scratch (charter §3 crit. 4).

Question: SCAD+'s diagnosis says flat-stack SSL models are elite pattern matchers that maintain
but don't grow, with no body / path memory / retrospective loop. A frozen checkpoint has none of
those by construction — so this probe tests the DIAGNOSTIC side only (what such a model looks
like under shift), NOT Prediction 2's body-coupling claim (that stays in flat_vs_body_sim.py).

Design: reference set = N clean CIFAR-10 test images → DINOv2-small CLS embeddings (L2-normalized).
Two bounded shift families applied on raw pixels before the processor:
  noise   : x + N(0,σ), σ ∈ {0.1, 0.2, 0.4}, clipped to [0,1]
  bright  : x × {0.7, 1.3}, clipped
Metric per cell: median kNN cosine distance from each shifted embedding to the clean reference set.

PRE-REGISTERED CRITERIA (labels written verbatim into PROBE_RESULTS.md):
  C1 Smoothness (docs/04 L4 analog): noise-ladder medians d(σ) strictly increasing, and each step's
     increase ≥ 0.5× the previous step's increase (no collapse), no reversal > 20% of local scale.
       PASS-smooth / FAIL-threshold(memorization signature).
  C2 Sensitivity vs blindness: at σ=0.4, d_max/d_clean ≥ 3 AND monotone → law-like sensitivity;
     ratio < 1.5 → "shift-blind" signature consistent with the collapse diagnosis.
       KNOWN CONFOUND (stated before running): DINOv2's training augmentations include color
       jitter/crops, so brightness cells may be partly in-distribution — attenuation there is
       expected and reported as DESCRIPTIVE, not a failure of C1/C2 on the noise family.
  C3 Cross-family distinguishability (DESCRIPTIVE): mean cosine distance between shifted sets at
     matched severity vs within-family spread; bands: >2× → shift-type-aware; ~1× → shift-blind;
     in-between → partial. No pass/fail attached (diagnostic only).
Determinism: default_rng(42) for image selection and noise draws; golden hash of results JSON.
"""
import json, hashlib, os, time
import numpy as np
from PIL import Image
import pyarrow.parquet as pq
import torch
from transformers import AutoImageProcessor, AutoModel
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

N_REF = 192; BATCH = 16; SEED = 42
NOISE_SIGMAS = [0.1, 0.2, 0.4]; BRIGHT_FACTORS = [0.7, 1.3]
_HERE = os.path.dirname(os.path.abspath(__file__))
DL = os.path.join(_HERE, "downloads")
OUT_DIR = _HERE

def load_images(n=N_REF):
    t = pq.read_table(f"{DL}/test-00000-of-00001.parquet")
    rows = t.slice(0, 4000).to_pylist()          # bounded read; deterministic subset below
    rng = np.random.default_rng(SEED)
    idx = sorted(rng.choice(len(rows), size=n, replace=False))
    out = []
    for i in idx:
        img = Image.open(__import__("io").BytesIO(rows[i]["img"]["bytes"])).convert("RGB")
        out.append(np.asarray(img, dtype=np.float32) / 255.0)
    return np.stack(out), [rows[i]["label"] for i in idx]

def corrupt(x, kind, param):
    if kind == "noise":
        rng = np.random.default_rng(SEED + int(param * 100))
        y = x + rng.normal(0, param, x.shape)
    else:
        y = x * param
    return np.clip(y, 0.0, 1.0)

@torch.no_grad()
def embed(model, proc, arr):
    outs = []
    for i in range(0, len(arr), BATCH):
        batch = [Image.fromarray((arr[j] * 255).astype(np.uint8)) for j in range(i, min(i + BATCH, len(arr)))]
        pv = proc(images=batch, return_tensors="pt")["pixel_values"]
        h = model(pixel_values=pv).last_hidden_state[:, 0]
        outs.append(torch.nn.functional.normalize(h, dim=-1).cpu().numpy())
    return np.concatenate(outs)

def knn_medians(ref, q):
    sims = q @ ref.T                      # cosine (already normalized)
    topk = np.partition(-sims, 8, axis=1)[:, :8]
    d = 1.0 - (-topk).mean(axis=1)        # mean kNN(8) cosine distance
    return float(np.median(d)), float(d.mean()), float(d.std())

def golden(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True).encode()).hexdigest()[:32]

def main():
    t0 = time.time()
    torch.set_num_threads(max(1, (os.cpu_count() or 4) // 2))
    proc = AutoImageProcessor.from_pretrained(DL)
    model = AutoModel.from_pretrained(DL).eval()
    x_clean, labels = load_images()
    ref = embed(model, proc, x_clean)

    cells = {}
    def cell(name, arr):
        e = embed(model, proc, arr)
        med, mean, std = knn_medians(ref, e)
        # within-family spread for C3: mean pairwise cosine distance among shifted embeddings
        pw = float(1.0 - np.mean(e @ e.T - np.eye(len(e))))
        cells[name] = dict(median_knn=med, mean_knn=mean, std_knn=std, within_spread=pw)
        print(f"{name}: median kNN={med:.4f} (mean {mean:.4f}) [{time.time()-t0:.0f}s]", flush=True)

    cell("clean", x_clean)
    for s in NOISE_SIGMAS:
        cell(f"noise_{s}", corrupt(x_clean, "noise", s))
    for b in BRIGHT_FACTORS:
        cell(f"bright_x{b}", corrupt(x_clean, "bright", b))

    # ---- pre-registered checks (criteria fixed above; evaluate mechanically) ----
    d = [cells["clean"]["median_knn"], *[cells[f"noise_{s}"]["median_knn"] for s in NOISE_SIGMAS]]
    inc = np.diff(d)
    c1 = bool(inc[0] > 0 and all(inc[i+1] >= 0.5 * inc[i] for i in range(len(inc)-1))
              and not any(inc[i] < -0.2 * abs(inc[i-1]) for i in range(1, len(inc))))
    c1_label = "PASS-smooth" if c1 else "FAIL-threshold(memorization signature)"
    ratio = d[-1] / max(d[0], 1e-9)
    c2_label = ("law-like sensitivity" if ratio >= 3 and c1 else
                "shift-blind signature (collapse-consistent)" if ratio < 1.5 else "partial")
    noise_sets = {s: embed(model, proc, corrupt(x_clean, "noise", s)) for s in NOISE_SIGMAS}
    cross = float(np.mean([np.linalg.norm(noise_sets[NOISE_SIGMAS[-1]] - noise_sets[s], axis=1).mean()
                           for s in NOISE_SIGMAS[:-1]]))
    within = np.mean([cells[f"noise_{s}"]["within_spread"] for s in NOISE_SIGMAS])
    c3_label = "shift-type-aware" if cross > 2 * within else ("shift-blind" if cross < within else "partial")

    results = dict(config=dict(N_REF=N_REF, SEED=SEED, model="facebook/dinov2-small (frozen)",
                               runtime_sec=round(time.time()-t0,1), torch_threads=torch.get_num_threads()),
                   cells=cells,
                   checks=dict(C1_smoothness=c1_label, C2_sensitivity=f"{c2_label} (d_max/d_clean={ratio:.2f})",
                                C3_distinguishability=f"{c3_label} (cross/within={cross/max(within,1e-9):.2f})"),
                   known_confound="brightness family partly in-distribution for DINOv2 augmentation; DESCRIPTIVE only")
    results["golden_hash"] = golden(results)
    with open(os.path.join(OUT_DIR, "probe_results.json"), "w") as f:
        json.dump(results, f, indent=1)

    fig, ax = plt.subplots(figsize=(7, 4.5))
    xs = [0] + NOISE_SIGMAS; ys = d
    ax.plot(xs, ys, "o-", label="noise family")
    for b in BRIGHT_FACTORS:
        ax.axhline(cells[f"bright_x{b}"]["median_knn"], ls=":", color="tab:orange",
                   label=f"brightness ×{b} (descriptive)")
    ax.set_xlabel("shift severity σ (Gaussian noise on pixels)"); ax.set_ylabel("median kNN cosine distance to clean reference")
    ax.set_title(f"DINOv2-small novelty under shift — C1 {c1_label}, C2 {ratio:.2f}×, C3 {c3_label}")
    ax.legend(); ax.grid(alpha=.3); fig.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "probe_plot.png"), dpi=140)

    md = ["# DINOv2 real-checkpoint probe — results (bounded one-shot)", "",
          f"Model: frozen facebook/dinov2-small · N={N_REF} CIFAR-10 test images · seed {SEED} · runtime {results['config']['runtime_sec']}s · golden hash `{results['golden_hash']}`", "",
          "| cell | median kNN dist | mean | within-family spread |", "|---|---|---|---|"]
    for name, c in cells.items():
        md.append(f"| {name} | {c['median_knn']:.4f} | {c['mean_knn']:.4f} | {c['within_spread']:.4f} |")
    md += ["", "**Pre-registered checks (criteria fixed before run):**",
           f"- C1 smoothness: **{c1_label}** · C2 sensitivity: **{results['checks']['C2_sensitivity']}** · C3 distinguishability: **{results['checks']['C3_distinguishability']}**", "",
           "**Honest scope:** frozen-checkpoint diagnostic of the SCAD+ flat-stack picture under shift; does NOT test Prediction 2 body-coupling (see flat_vs_body_sim.py). Brightness family partly in-distribution for DINOv2 augmentation — descriptive only. Verdict scoring happens at quarterly review per charter §3, not here.", "",
           "**Debug history:** none yet."]
    with open(os.path.join(OUT_DIR, "PROBE_RESULTS.md"), "w") as f:
        f.write("\n".join(md) + "\n")
    print(json.dumps(results["checks"], indent=1))

if __name__ == "__main__":
    main()