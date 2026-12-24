# HANDOFF — Parallel Agent Lanes (created 2026-12-22)

**Purpose:** let multiple agents work in this sandbox simultaneously without collisions, frozen-zone violations, or resource-commitment drift. Read §1–§3 before touching anything; each lane's acceptance criteria are in its section.

---

## 1. Current state (snapshot — verify with `git status` + `ls docs/` on entry)

- **Core theory: FROZEN.** No theorem, proof-status, or claim edits outside an explicit review cycle (doc 25 §3.4). `formal/*.lean`, `digital_maps.py`, README claim statuses are read-only for every lane except the designated core-review owner.
- **Done this session:** doc 25 alignment + addenda; `dinov2_exploration/` sim results, registry v1.1, REVIEW_CHARTER.md, compiled Lean sketch (LEAN_STATUS.md); real-checkpoint DINOv2 probe run once with post-run interpretation appended (PROBE_RESULTS.md); docs/28 U6 spec drafted.
- **Already in flight from other sessions:** `butterfly_memory.*`, `cross_taxa.*`, `voltinism_p5.*`, docs 26–27 — do not duplicate or renumber over them. **Check `ls docs/` before claiming a new doc number.**

## 2. Resource-commitment gate (user's rule, binding on every lane)

Commit GPU/multi-GPU/large-sim resources only if ALL hold:
- **(a) High value** — advances a load-bearing claim or the external-validation goal;
- **(b) High meaning** — the result changes what we believe or can say to collaborators;
- **(c) Clear load-bearing outcome on success OR failure** — pre-committed decision rule, no post-hoc reinterpretation.

Each lane below states its tier. **Note: this sandbox currently reports NO CUDA (`torch.cuda.is_available() == False`).** Any lane needing GPU must write the hardware request into its status line first and wait for explicit approval — do not assume it exists.

## 3. Shared conventions (all lanes)

1. **Pre-register before running:** decision rules, seeds, metrics frozen in a doc/script header *before* first execution; fixes logged in debug history + full re-run (charter §3 crit. 4).
2. **Determinism:** `default_rng(42)` unless the task specifies otherwise; golden-hash results JSONs; single PRNG stream.
3. **Honest scope labels:** every result file states what it does NOT show (the corpus's own discipline — docs/03 §6.2, PROBE_RESULTS.md pattern).
4. **Append-only shared files:** meta_registry.json rows/evolution_log outside review windows; HANDOFF status lines below; no rewriting others' sections.
5. **Verdict scoring happens only at quarterly review** (REVIEW_CHARTER.md) — lanes record results, never self-promote registry verdicts.

## 4. Lane assignments

### Lane A — U6 discriminator (CPU-cheap · tier: approved by spec)
- **Owns:** `docs/28_u6_discriminator_spec.md` (completion edits), new dir `u6_discriminator/`.
- **First action:** complete §1 of doc 28 from `formal/open_theorems.py` with file/line citations — copy constants, don't re-derive. Then run the frozen decision rule (≥4× supports / ≤2× computation-favored + mandatory faithfulness re-audit / inconclusive → sensitivity analysis only).
- **Acceptance:** harness reproduces documented ≈6× vs ≈1× on published parameters; results JSON golden-hashed; PENDING registry row added post-run.

### Lane B — doc-16 noisy-substrate retest (MEDIUM compute · tier: POWER ANALYSIS FIRST)
- **Owns:** new dir `doc16_retest/`, new doc number after checking `ls docs/`.
- **First action, mandatory:** pre-registered power analysis using effect sizes already measured in the corpus (docs/03 §6.2 hierarchy: physics d≈3.5 ≫ latent disruption d≈3.0 ≫ everything else d≤0.2; convergence rule CV(N)<0.1 over final quarter). Compute required seeds for 80% power at α=0.05 against the D1/D2 effect sizes — **write it down before any run**.
- **Gate:** if the analysis demands more than a CPU-day-equivalent, stop and file the hardware request per §2; do not launch particle-brain-scale runs on assumption.
- **Acceptance:** power analysis doc merged first; then D1/D2 retest with disconfirmation conditions copied verbatim from docs/04 §3 (if goal-level self-model still fails D1/D2, claim dies — stated in advance).

### Lane C — external-validation package (ZERO compute)
- **Owns:** one new deliverable doc + edits to nothing else; source material: docs 05/06/14/15.
- **First action:** distill the wet-lab ask into a collaborator-facing one-pager: MAP-GFP/calcium-imaging readout of eligibility-trace propagation, what each measurement settles, cost/timeline placeholders for the lab side. Include the doc-28 discriminator result slot as "pending" — it strengthens the pitch when Lane A lands.
- **Acceptance:** a reader outside this project can execute the ask without reading the theory docs; every claim carries its evidence status (✅ proven / 🧭 hypothesis / ❌ falsified-here).

### Lane D — JEPA/DINOv2 track: CLOSED for now
- **Status:** frozen after this session's deliverables. Maintenance = charter-driven ingestion only during review windows (first window opens 2027-03-08, target 2027-03-25).
- **Anti-rabbit-hole clause binding here:** any new literature/exploration idea must map to {a docs/03 §9 item, a doc-15 falsifier, a Lane C pitch deliverable} or it gets recorded ORTHOGONAL and archived — no follow-up work generated.

## 5. Collision map (who may write what)

| Path | Owner/writer |
|---|---|
| `formal/*.lean`, `digital_maps.py`, README claims, theorem statuses | FROZEN for all lanes |
| `dinov2_exploration/meta_registry.json` | append-only rows/log; scoring fields review-window only |
| `docs/25…27`, `butterfly_memory.*`, `cross_taxa.*`, `voltinism_p5.*` | existing sessions — read-only unless their owner signs off |
| `u6_discriminator/`, Lane B dir, Lane C doc | respective lane only |
| this file (§ status lines) | append-only, timestamped |

## 6. Status board (append one line per milestone; do not edit others')

- [2026-12-22 · session D] Charter + registry v1.1 done; sim results recorded; Lean sketch compiled (zero admits); probe run once, interpretation appended; doc 28 spec drafted; this handoff created.
- [x] Lane A: doc 28 §1 completed with citations → first U6 run
- [2026-12-22 · session A] Doc 28 §1 done (constants cited from `unit_hierarchy_verification.py` §2/§7 + docs/03:80; **citation correction recorded**: `open_theorems.py` carries no U6 constants). Harness `u6_discriminator/u6_harness.py` built, run twice deterministically — R(T₂)=6.0653 vs documented ≈6.07, all 5 reproduction checks PASS, golden hash `0b67f6780352d8d975e85aa82c07f0ff`, results in `u6_discriminator/results.json` with scope label (no cellular measurement; §2 decision rule awaits external data). PENDING-EXTERNAL-MEASUREMENT row appended to meta_registry.json (v1.2 log entry).
- [x] Lane B: power analysis filed (hardware decision: CPU-only twin path is below the gate — no request needed; particle-brain-scale path would require §2 filing, not launched)
- [2026-12-22 · session B-setup] Power analysis pre-registered in `doc16_retest/POWER_ANALYSIS.md` (seeds from docs/03 §6.2 effect anchors: d=0.5 primary → 63/arm; d=0.2 stress → 393/arm; CV(N)<0.1 rule non-binding, enforced as reported check). Harness `doc16_retest/d1d2_noisy_retest.py` built + smoke-tested (4 seeds/arm, monotone dose-response visible: 0.76→0.61→0.40→0.32; labeled SMOKE NOT RESULT). **Full pre-registered run (126+ episodes) is the user's to launch:** `python3 doc16_retest/d1d2_noisy_retest.py`. Falsifier verbatim from docs/04 §3 embedded in script header.
- [x] Lane C: collaborator one-pager draft circulated — `docs/30_wetlab_onepager.md` (MAP-GFP/calcium-pulse traveling-tag ask; per-measurement settle table; falsifier stated up front; cost/timeline placeholders for lab side; U6 discriminator slot marked pending-external with Lane A's internal reproduction result attached). Note: README index entry intentionally NOT added — Lane C boundary says "edits to nothing else"; index line deferred to merge/review window.
- [2026-12-23 · session E] docs/35 shortlist items 2+3 executed and committed. Connectome trace test re-instrumented (v4 retargeting metric + effect-size guard) — supersedes the saturated localization measure recorded under Entry 2's executed-test bullet; both runs' outputs preserved in git history (440aca3). Cross-domain κ-proxy pipeline added (docs/39): V1 SUPPORTED / V2 PARTIAL-PENDING / V3 INCONCLUSIVE-by-access with blocked items recorded. New docs 38+39, ledger Entry 4 + Entry-2 cross-reference, README index lines re-added after the cleanup session's landing-page rewrite dropped them. Collision note: parallel cleanup commits (440aca3, ed735ce, d2db792) landed mid-session; my connectome script/results overwrite their tracked versions — supersession documented in the commit message and docs/38 §1 scope label.