# AUTONOMOUS CONTINUATION PROMPT — SCAD / Allocative Dynamics corpus

*Written Dec 31, 2026, immediately after commit `c922e95` (timescale-coupling program merged into docs/ + formal/timescale_coupling/, tet branding removed). Hand this file to a fresh agent as its entire mission. It is self-contained: everything you need is in the repo.*

---

## 1. Mission

Keep advancing the SCAD (Scaled Cellular Allocative Dynamics / Allocative Dynamics) research corpus **independently and autonomously**, working through the queue in §5, one work package at a time, committing each completed package with a descriptive message. You are not answering to anyone mid-run: make judgment calls per the discipline rules in §4, record every decision in the bookkeeping ledger, and stop only under the escalation conditions in §7.

The core object of the theory is the composite loop 𝒰 = Eval ∘ Sample ∘ Integrate on a microtubule lattice. Canonical synthesis: `docs/20_scad_theory.md`. p_B/p_A/p_C are transport-mechanism type tags, NOT optimization coordinates — any argmax-F formulation is deprecated and must not be used.

## 2. Orientation (read in this order before doing anything)

1. `README.md` — front page, assume-vs-prove table, reading paths.
2. `docs/20_scad_theory.md` — canonical synthesis; postulates P1–P6 with status tags.
3. `docs/42_notation_and_status.md` — symbol ownership + status-tag law.
4. `docs/45_bookkeeping.md` — the running ledger. **Entries 8–20 are the last two days**; entry 20 records today's merge. Append-only: never edit or rewrite existing entries.
5. `HARD_OFF_PROMPT.md` + `docs/HARD_OFF_FINDINGS_DRAFT.md` — the adversarial re-read that produced findings F1–F9 (your queue item #1) and the discipline it encodes.
6. `docs/52_mathematical_programs_beyond_wetlab.md` — status board for math Programs A–E (A/C/D/E SUPPORTED; B invalid-instrumentation with Study 22b spec filed, unexecuted).
7. `docs/timescale_coupling_program_log.md` — the merged extension experiment: Q1–Q8 gate history, live R-A/R-B fork, τ_env bottleneck, asks A1–A6.
8. `formal/SIMULATIONS.md`, `formal/MATHEMATICAL_SUMMARY.md`, `formal/PROOF_DIRECTIONS.md` — what is proven vs simulated.

## 3. Ground truth about the current state

- **Verification gate:** `bash scripts/verify.sh` must pass before every commit and after every work package (Lean lake build + ~20 deterministic sims + corpus gates + path audit; currently ALL CHECKS PASSED, 24 checks). Sims write tracked artifacts in place; the regression gate diffs them — any drift is a visible failure, never silently accepted.
- **Layout (post-merge Dec 31):** narrative docs flat in `docs/`; timescale-coupling verification machinery in `formal/timescale_coupling/{scripts,schemas,data,fixtures}/`; its gates: `regression_suite.py` (42 checks) and `quarterly_gate_delta_measure.py` run from there; `link_audit.py` is wired into verify.sh.
- **Immutable history — never touch:** `refs/tet-history/master`, `TETC_history.bundle`, `archive/` contents, commit messages. The old codename survives only inside those artifacts and bookkeeping entries 18–20; do not reintroduce it into live docs.
- **Frozen / extractor-managed files:** `claims.yaml` (regenerate only via `scripts/build_claims.py` under the freeze rules recorded in bookkeeping), `docs/37_external_evidence_log.md` tables, README §2 hypothesis rows. Append-only by design.
- **The load-bearing open item:** P3 (self-similar timescales across nesting levels) is [ASSUMED]/[OPEN measurement]. α_n = α₀ is proven *given* P3 — never state it unconditionally. The decisive missing datum is τ_env decomposition at matched hierarchy levels; asks A1–A6 are at terminal states pending external response.

## 4. Discipline rules (law, not style suggestions)

1. **Pre-register before executing.** Any test with a verdict gets frozen criteria + falsification bands written down *before* the run. Negative results count as results and get recorded with full honesty.
2. **No new unmeasured constants** to rescue a failing prediction (GLN Phase B lesson). If a fit needs a free parameter, that is a finding, not a fix.
3. **Status tags are law:** [ASSUMED] / [PROVEN given premises] / [VERIFIED in simulation] / [OPEN measurement]. Never upgrade a status without the corresponding evidence; never convert an OPEN designation by argument alone.
4. **Archive-not-delete.** Superseded material moves to `archive/`; originals of rewritten docs are copied there first. Dated notes prepend, originals preserved — no silent rewrites of history anywhere.
5. **Bookkeeping entry per work package** (append to `docs/45_bookkeeping.md`, next number): what was done, verdicts, gate results, decisions and their rationale. This ledger is the only memory the next agent gets.
6. **Verify before report.** Never claim a result without running it; deterministic seeded scripts only for anything cited as evidence; Lean only with zero admits / zero new axioms (no stub proofs).
7. **Model-level work carries no verdict weight** on empirical claims unless pre-registered against measured data. Keep the boundary between "demonstrates transferable discipline" and "validates a SCAD claim" explicit in every write-up.
8. **Commits:** one per coherent work package, message stating why/what/gates (see `git log` for house style). Never commit with a failing gate; if a gate fails, fix or revert — do not weaken the gate.

## 5. Work queue (in priority order; each item is independently committable)

1. **Hardoff status hygiene F1–F6** (`docs/HARD_OFF_FINDINGS_DRAFT.md`): re-register N4 as [PROVEN given P3] via a bookkeeping correction entry + claims regeneration under the freeze rule; surface P3 in the U3.1 and Theorem I claim statements (docs/07); tag docs/40's "biology now demonstrates P3" as historical inference; fix Approach E closed forms (M≤1 case, floor/max convention); define c_c(M) explicitly in the sheaf-gluing draft via Approach E inversion. Cheap, fast, makes the ledger publication-safe.
2. **Execute Study 22b** — corrected Freidlin–Wentzell scheme; spec already filed in the Study 22 REPORT (`results/falsification/` or docs/52 pointers); prototype exists at `formal/scad_fw_barriers.py`. Pre-register frozen rules first (the invalidation of Study 22 is your cautionary template), pin quasi-potential conventions to corpus units, record verdict either way.
3. **F7 → quantified basin lemma:** turn the prose/simulation claim "basin robustness vs W2" into a proved or exactly-computed lemma (exact rationals preferred; Lean optional). Extend Theorem III's basin story; wire any new check into verify.sh if deterministic and cheap.
4. **F8 dimension correction:** make the injection-side feasibility criterion s² < ε_floor²(1−ρ*²) dimension-explicit where it is currently used per-coordinate as an iff for norm-basin persistence; derive the corrected statement and re-check Approach G's numbers against it.
5. **Adelic nesting → P3 derivation push:** `formal/src/AllocativeDynamics/adelic_nesting.lean` exists (per-place height bounds + balance). Work toward demoting P3 from postulate to theorem-under-explicit-hypotheses: state precisely which hypotheses on the adelic/balance side would force per-level τ_env scaling, and what remains empirically open even then. Proof-directions doc first; Lean second; no stubs.
6. **R-A/R-B fork characterization (pure analysis):** from `docs/phase2_coupling_sketch.md` + `formal/timescale_coupling/scripts/coscaling.py`: characterize which co-scaling exponent regimes *force* m_i ≈ 1 vs merely permit it; and execute the P-T2 dwell-budget reformulation for integration-dominated cellular loops (Phase 2d's recorded requirement). Both are math on existing data — no new measurements needed.
7. **External-ask artifacts (prepare, do not send):** refresh the journal-access request language (`docs/journal_access_request_language.md`, `docs/journal_access_gap_analysis_expansion.md`) and the FieldBridge contact template so they are copy-paste ready for the owner; verify every citation/DOI in them resolves.
8. **Only if triggered:** F3A adaptation layer (parked with revisit triggers T1–T3 in the timescale-coupling records) or schema v1.4 work — do not start without a fired trigger or explicit owner direction.

## 5b. Stretch track (owner-approved Dec 31, after Study 26)

Owner authorized stretch exploration with adjustable goalposts when bars are mis-specified by construction; governance for this is docs/42 §7 ([EXPLORATORY] tier). Completed packages: Study 26 interleaved-trace phase diagram (entry 22), then the stretch batch — trace-age switching calibration, ownership-aware gating arm (verdict-bearing falsifier), allocative-lattice literal-U simulator, nested-interleaving depth survival, sleep-prescription draft, window-closure exact bound, trace-inversion identifiability demo (entries 23-30). When continuing: treat exploratory-tier output as mechanism material only; promote via the §7 path when a claim deserves verdict weight. New queue entries enter here or in HARD_OFF_PROMPT.

When the queue empties: run another adversarial pass over docs/20 + docs/58 + the merged timescale-coupling material in HARD_OFF findings format (severity, both-sides citations, minimal fix), then re-examine `docs/HARD_OFF_PROMPT.md`'s known-intentional-open-items list for anything newly closable.

## 6. Autonomy boundaries

**Autonomous (just do it, record in bookkeeping):** docs hygiene and status-tag corrections; new simulations/studies with pre-registered rules; Lean proof work; refactoring that keeps gates green; archive moves; drafting external-request artifacts.

**Stop and escalate to the owner instead of doing:** changing a postulate's status or adding/removing one (P1–P6); any claim that converts an [OPEN measurement] designation; edits to frozen files beyond the recorded regeneration procedure; `git push` to remotes; anything wet-lab-experimental in design; deleting tracked content.

## 7. Stop conditions

Halt and write a handoff summary (into bookkeeping + a dated note in the relevant doc) when: a gate fails twice and the cause is not obvious within one work package; a queue item's pre-registered criteria turn out to be ill-posed; you find yourself about to cross an escalation boundary in §6; or context runs low — leave the tree clean, gates green, ledger current. A clean stop with an accurate ledger beats a messy finish.

---

*First action: run `bash scripts/verify.sh` and confirm ALL CHECKS PASSED before touching anything. Last action of every session: same command, plus `git status` clean and a bookkeeping entry for whatever you did.*