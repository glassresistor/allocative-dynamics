# RUNBOOK — Running the R³-Bench reimplementation locally (RX 7900 XTX)

*Unblocks docs/39 §4 blocked item 1: the live LLM arm of the cross-domain κ-proxy pipeline.
Shipped Dec 2026 after the sandbox proved it has no GPU/API access. Companion code:
`check_gpu.py`, `r3_protocol.py`, `run_r3bench.py`, `analyze_r3bench.py`,
`make_fake_trajectories.py` (analysis-path smoke test, needs no model).*

---

## 0. Scope label — read before running anything

This is a **protocol-faithful reimplementation of the published structure** of arXiv:2608.16033v2,
not a reproduction of its numbers. The paper's exact 50-suite-per-domain task bank, prompts and
blind double-annotation judges are not publicly reconstructable; this ships a small auditable
starter suite (14 problems) so the **within-model structural quantities** docs/39 item 3 needs —
allocation share of the competence-realization gap, capability→realization inversion, closed-loop
vs open-loop gains — become measurable on local weights. Absolute scores are not comparable to
the paper's frontier-model results; every output carries this label.

## 1. Hardware: RX 7900 XTX (24 GB, RDNA3 / gfx1100)

| Tier | Weights (Q4-class) | + KV @8k ctx | Verdict on 24 GB |
| :-- | :-- | :-- | :-- |
| qwen2.5-7b-instruct | ~4.6 GiB | ~1.5 | comfortable; fast baseline |
| **qwen2.5-14b-instruct** | ~8.9 GiB | ~1.5 | **recommended starting point** |
| mistral-small-24b-instruct | ~14.3 GiB | ~1.5 | fits with care; slower per token |
| qwen2.5-32b-instruct | ~19.5 GiB | ~1.5 | stretch: drop `--max-model-len` to 4k or use AWQ + offload |

Serving options (both expose an OpenAI-compatible `/v1/chat/completions`, which is all the
driver needs):

```bash
# Option A — vLLM on ROCm (best throughput; RDNA3 sometimes needs the override)
HSA_OVERRIDE_GFX_VERSION=11.0.0 vllm serve Qwen/Qwen2.5-14B-Instruct-AWQ \
    --quantization awq_marlin --max-model-len 8192 --gpu-memory-utilization 0.90
# -> http://localhost:8000/v1   (set temperature=0 server-side for determinism)

# Option B — llama.cpp HIP (most reliable on RDNA3 out of the box)
llama-server -m Qwen2.5-14B-Instruct-Q4_K_M.gguf -ngl 99 -c 8192 \
    --host 0.0.0.0 --port 8080 --temp 0
# -> http://localhost:8080/v1
```

Run `python3 r3bench_local/check_gpu.py` first — it probes torch/ROCm, reports free VRAM and
prints the tier recommendation plus both serving commands.

## 2. Run order

```bash
cd <repo root>
# 0) prove the analysis path works with no model at all (synthetic trajectories):
python3 r3bench_local/make_fake_trajectories.py && python3 r3bench_local/analyze_r3bench.py --traj r3bench_local/fake_trajectories.jsonl
# 1) probe GPU + pick tier:
python3 r3bench_local/check_gpu.py
# 2) serve the model (section 1), then smoke mode — one rho, 2 contests, ~minutes:
python3 r3bench_local/run_r3bench.py --base-url http://localhost:8000/v1 \
    --model Qwen/Qwen2.5-14B-Instruct-AWQ --mode smoke
# 3) full grid (paper's rho set; ~hours on a 7900 XTX at 14B — start with a reduced grid):
python3 r3bench_local/run_r3bench.py --base-url http://localhost:8000/v1 \
    --model Qwen/Qwen2.5-14B-Instruct-AWQ --mode full --rho-grid 0.2,0.4,0.8
# 4) analyze -> results/models/r3bench_local.{json,png} + LIVE verdict lines:
python3 r3bench_local/analyze_r3bench.py
```

Rough runtime math: a contest is 6 calls of ≤ b^ρ tokens each; at ~70 tok/s (14B Q4 on this card)
a full-grid run is dominated by the response-curve phase (14 problems × |grid|+1 levels × reps).
`--mode smoke` exists precisely so you validate serving before committing hours.

## 3. Protocol fidelity — what matches the paper, what doesn't

| Aspect | Paper (arXiv:2608.16033v2) | This reimplementation |
| :-- | :-- | :-- |
| Contest shape | six problems, shared per-model budget, 3 domains | same (2 math + 2 coding + 2 abstract) |
| Pressure grid | ρ ∈ {0.05…0.8}, b^ρ = ⌊ρ·R∞⌋ | same formula; R∞ measured by unconstrained probe per problem |
| Oracle | de-biased held-out knapsack replay on response curves | greedy marginal-gain allocation on the same curve shape (approximation, stated) |
| Controls | executable uniform split ⌊B/6⌋; turn-by-turn serialization control | uniform split implemented; serialization control NOT implemented (recorded as gap) |
| Interventions | static verification gates; adaptive UCB (1350 trials) | prompt-directive analog of the gate; UCB1 over curve marginal gains, trial count configurable (`--ucb-trials`, default 60 local vs 1350 paper) |
| Judges | blind double-annotation + model-based/rule judges per domain | automatic verifiable judges only (numeric equivalence / executable tests / letter extraction); weaker but auditable |
| Task bank | 50 suites/domain, difficulty-stratified | 14-problem starter suite; inject your own via `--suite file.jsonl` (format in r3_protocol.py header) |

## 4. Determinism & hygiene

Driver seeds the contest sampler (`--seed`, default 42); set server-side temperature=0 so
re-runs are comparable. Trajectories land in one JSONL with phase/arm/rho/token accounting —
scope labels ride along in the meta file and every analyzer output.

## 5. Frozen decomposition definitions (mirrored in analyze_r3bench.py header)

- `gap_total(ρ) = oracle − autonomous`
- `alloc_share(ρ) = clip((uniform − autonomous)/gap_total, 0, 1)`; 0 when the autonomous run already beats uniform
- `context_proxy = 1 − alloc_share` — residual attribution only; do not read it as a paper-equivalent "context overhead" measurement
- `inversion(ρ) = mean single-problem q at own budget − autonomous` (local analog of the DS-Pro 4.45→3.33 inversion)

## 6. Feeding results back into the corpus

The analyzer prints **V1-LIVE / V2-LIVE** lines applying docs/39's frozen rules to your local
data — these are *appended evidence*, they never overwrite the frozen verdicts. After a real run:
add Entry 5 (or an addendum) to docs/37 with the LIVE numbers + scope label, and update docs/39
§4 blocked item 1 from "blocked" to "executed on <model>, <date>" with the alloc_share/inversion
table. Quarterly-review scoring stays at review windows per REVIEW_CHARTER discipline.

## 7. Troubleshooting

- **torch sees no GPU:** ROCm not installed/recognized — try `HSA_OVERRIDE_GFX_VERSION=11.0.0`, or fall back to llama.cpp HIP which usually works on RDNA3 without overrides.
- **OOM during serve:** lower `--max-model-len` (8k→4k) or `--gpu-memory-utilization`; check with `check_gpu.py --json` free VRAM first.
- **Timeouts/slow generation:** the coding judge runs your model's code in a subprocess with a 20 s cap — that is deliberate; raise it in r3_protocol.judge only if needed and log why.
- **Scores look worse than paper numbers everywhere:** expected — different model class. Compare *within* this run (autonomous vs uniform vs gate vs UCB), not against arXiv tables.
