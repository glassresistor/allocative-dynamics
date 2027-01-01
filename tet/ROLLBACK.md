# ROLLBACK — unwind map for the stated worst case

> **Dec 31, 2026 — integration update:** `tet/` is now tracked content of the allocative-dynamics repo (no embedded `.git`; see tet/README.md *Integration note*). Option A's `rm -rf tet/` no longer applies as written — full discard now means reverting the integration commit in the parent repo. The standalone history remains fully recoverable: ref `refs/tet-history/master`, bundle `TETC_history.bundle` (parent root), local backup `archive/backups/tet-embedded-repo.git`. Option B's per-commit reverts apply to that preserved history (`git revert` against commits reachable from the ref).

**Purpose:** this project was built on an explicit promise: "worst case we don't like it" → roll it back. This doc makes that path concrete instead of implicit-in-git.

## Option A — full discard (cleanest)

`rm -rf tet/` (it contains its own `.git`; the parent repo sees only an untracked directory).

**Evidence the corpus is untouched:** every interaction with SCAD assets in this project was read-only — imports of frozen constants (`study7_p3_cross_scale_ratios.py::ANCHORS`), JSON reads (`results/p3_emergence_probe/summary.json`), and doc references. **Important correction (cycle 5):** the parent working tree is *not* clean — it carried pre-existing uncommitted modifications from earlier sessions before TETC began. Verified non-attribution two ways: (a) all modified files' mtimes precede tet/'s first commit (`git log --reverse` → 8d73b64 at 2026-12-30 23:06; corpus file mtimes 22:33–22:46); (b) `git -C .. diff | grep -ci "tetc\|tet/"` returns **0** — no project content appears anywhere in the corpus diffs. The correct invariant is therefore *no new tracked-file modifications attributable to TETC*, not an empty status. Deleting this directory changes nothing outside it either way.

## Option B — selective revert (if one claim is rejected, not the whole theory)

Commits in `tet/` are linear and additive; `git revert` in reverse order works cleanly. Commit themes, oldest first:

| Hash | Theme |
|---|---|
| 8d73b64 | v0 skeleton: pre-registration, anchor-table seed, Phase-1 discriminator |
| 386f315 | Phase 2b metabolic link (identity γ−β=t, δ_max/n_crit thresholds) |
| e39348c | Phase 2c γ extraction + first data verdict (R-A/R-B fork) |
| d4368d2 | Phase 2d P-T2 dwell-budget reformulation requirement |
| c22fd2d | Phase 3 falsification design frozen |
| 6c59caa | Curvature exploration + alternative-law dead ends |
| 4a2500b | Particle-brain size-gradient experiment spec |
| 8a81034 | README session state |
| 1b501d4 | Cycle 2a: Kolokotrones log + Study-13b consistency check |
| 7aed1ea | Cycle 2b: measurement ask-list A1–A6 |
| a5bbd50 | Cycle 3: link audit, Study-7 retro check, Phase-3 addendum |
| 8a4f13d | Cycle 4: MC self-correction of cycle-3 labels |

**One caution:** `docs/phase3_falsification_design.md` was amended twice *after* its freeze (cycle-3 addendum, cycle-4 revision) — by design these are dated sections appended to the doc, not silent edits. Reverting "the amendment" means deleting those two sections from that file, or reverting commits a5bbd50/8a4f13d wholesale; either is coherent, just don't half-revert.

## Claim → artifact index (for surgical excision)

| Claim | Files carrying it |
|---|---|
| Identity γ−β = t closes the diagonal | `docs/phase2b_metabolic_link.md`, `scripts/metabolic_link.py` |
| Mammalian γ = 1.195 ± 0.025 (LIT) + FAIL verdict under S/P | `docs/phase2c_gamma_extraction.md`, `scripts/gamma_verdict.py` |
| Dwell budget inapplicable to integration-dominated loops | `docs/phase2d_pt2_first_pass.md`, `scripts/pt2_dwell_check.py` |
| τ_loop size-ordering clause (Phase-3 criterion #2) | `docs/exploration_study7_retro.md`, `scripts/study7_retro_check.py`, addendum sections in `docs/phase3_falsification_design.md` |
| Measurement asks A1–A6 | `docs/measurement_asklist.md` |

## After any rollback, re-verify

1. `python3 scripts/link_audit.py` exits 0 (no dangling refs left behind) — run from a surviving checkout if partial.
2. Regression determinism: each script rerun bit-identical to its saved `data/*_results.txt` (the gate used in cycle 4).
3. Parent corpus attribution check (not "empty status" — the tree was already dirty pre-TETC): confirm no TETC content in tracked diffs via `git -C .. diff | grep -ci "tetc\|tet/"` → 0, and that any modified-file mtimes still precede this project's first commit.