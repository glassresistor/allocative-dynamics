# Cross-Domain κ-Proxy Alignment — LLM Budget Reasoning vs Continual-Learning Spectral Capacity
### Shortlist item 3 of docs/35, executed as far as sandbox access allows (Dec 2026). Companion: `formal/scad_cross_domain_kappa_pipeline.py` → `results/models/cross_domain_kappa_alignment.{json,png}`

*Domains: (A) R³-Bench, arXiv:2608.16033v2 — published numbers only (parsed `scad_data_search/analysis2/r3bench.html`). (B) The executed MNIST class-incremental LoRA-rank sweep of docs/37 Entry 3 — read live from committed `results/models/lora_rank_sweep.json`. Framework: docs/21's R(α,κ); walls taxonomy in docs/17.*

---

## 1. What was asked

docs/35 §3 shortlist item 3: *"Run both through the same κ-proxy pipeline; report whether failure thresholds align across domains."* A live re-run of R³-Bench contests requires LLM API access — **none exists in this sandbox** (verified: no keys/tokens in environment, no local inference server). The executed deliverable is therefore a unified-pipeline analysis over Domain A's published numbers and our own committed Domain B results, with the blocked items recorded rather than papered over.

---

## 2. Unified table

| Quantity | Domain A (R³-Bench, published) | Domain B (MNIST LoRA sweep, executed) |
| :-- | :-- | :-- |
| Realization ratio vs ceiling | RR = 0.788 (2.94/3.73 per contest; oracle wins 62/72 cells) | cumulative realization 0.49–0.78 by rank (see §3) |
| Allocation/capacity share of loss | **80.4%** of the 0.78-problem gap is in-suite allocation (19.6% context overhead) | capacity predictors beat geometry: Δr = r_eff − r_overlap = **+0.339** (energy +0.538 vs overlap +0.345) |
| Capability–realization dissociation | DS-Pro: 4.45 isolated competence → **3.33** in contest (−1.12 problems, −25.2% of competence); rankings invert | per-task convergence at rank ≥2 vs cumulative-application collapse to ~chance-level retention (docs/37 Entry 3; training losses not in committed JSON — qualitative pointer only) |
| Closed-loop vs open-loop reallocation | UCB recovers **52.5%** of the nine-cell gap without retraining; beats static gates (+0.60 vs +0.23 over baseline) and Contest in 9/9 cells | adaptive-rank scheduling arm (SPAR-style) **never executed here** — pending |
| Budget-pressure axis | ρ ∈ {0.05, 0.1, 0.2, 0.4, 0.8}, b^ρ = ⌊ρ·R∞⌋; uniform splitting beats autonomous in 7/18 cells at ρ=0.8 (5/6 abstract reasoning); turn-by-turn control halves positional decay 15.4→7.4 pp | rank as capacity/budget knob: realization collapses to ~0.49 for all ranks ≥2 while rank-1 is bimodal (0.78 ± 0.16) |

---

## 3. Domain B signature worth keeping

The committed sweep shows the capacity-wall fingerprint directly: **rank 1 = 0.784 ± 0.159** across seeds (some runs generalize perfectly, others fail completely — bimodality), while **ranks ≥2 sit uniformly at ~0.49 ± 0.003** (cumulative-application collapse despite per-task convergence). Capacity mismatch, not underfitting or geometry, is the operative variable in this domain — mirroring Domain A's allocation-dominance from the other side.

---

## 4. Verdicts (rules frozen in script header before run)

| Rule | Verdict | Basis |
| :-- | :--: | :-- |
| V1 allocation/capacity dominance ≥50% + capacity-vs-geometry Δ ≥ +0.2 | **SUPPORTED** | A: 80.4%; B: Δ = +0.339 |
| V2 closed-loop beats open-loop in both domains | **PARTIAL-PENDING** | Demonstrated only in A; B arm unexecuted — recorded as pending, never claimed |
| V3 failure-threshold alignment on a common α axis | **INCONCLUSIVE-by-access** | Blocked items below |

**Blocked items (recorded, not reinterpreted):**
1. Live R³-Bench re-runs through our κ-proxy pipeline need LLM API access — absent in this sandbox. **Unblock path shipped (Dec 2026):** `r3bench_local/` (RUNBOOK.md + protocol/driver/analyzer) runs the contest structure against any OpenAI-compatible endpoint on local hardware; awaiting execution on user's RX 7900 XTX. Analysis-path smoke-tested with synthetic trajectories (`make_fake_trajectories.py`) — plumbing proven, no evidence value.
2. Full ρ-grid response curves live in the paper's figures/tables; parsed text carries only grid definition + ρ=0.8 nine-cell means, so no α-response curve can be reconstructed from committed artifacts.
3. Domain B demand-aware scheduling (SPAR-style) unexecuted — would need a torch run on the MNIST cache (present locally, regenerable via `fetch_mnist_patient.py`).

---

## 5. Honest bottom line

The two domains **align structurally** where docs/21 predicts they should: loss concentrates in allocation/capacity rather than raw capability, and closed-loop reallocation beats open-loop gating where it has been tested (A only). What is *not* established: any quantitative threshold mapping across domains — that requires the blocked items above. Per docs/32's stance, this alignment is curiosity-and-tooling evidence for the R(α,κ) framing, not endorsement of either paper.

Reproduce: `python3 formal/scad_cross_domain_kappa_pipeline.py` (pure computation over committed artifacts; no RNG).
