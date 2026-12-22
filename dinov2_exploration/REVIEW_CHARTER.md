# Review Charter — JEPA/PRH Meta-Analysis Registry (doc 25 §3 governance)

**Created:** 2026-12-22 · **Registry version at creation:** v1.0 (`meta_registry.json`)
**Cadence:** quarterly, anchored to registry creation → first review window opens **2027-03-08**, target date **2027-03-25** (±2 weeks), then every +90 days.

---

## 1. What this charter governs

The meta-analysis registry is the containment mechanism for literature engagement: new JEPA/PRH-lineage sources get ingested, scored against pre-registered observables, and promoted or retired **only here** — never reactively in response to a single paper (doc 25 §3.2 rule M-3). Core work stays frozen per doc 25 §3.4 until an explicit review cycle convenes.

## 2. Single-writer rule for scoring fields

- **Anytime, append-only:** new source rows with verdict `PENDING` or `ORTHOGONAL`; evolution_log entries; ingestion of sources published since last review (SLA: within two weeks of arXiv appearance).
- **Review window only:** changing any existing row's `verdict`, `strength`, or `observable`; promoting/demoting rows; bumping the registry major version; retiring predictions.
- The reviewer for a cycle is designated in that cycle's agenda header (rotating); all scoring changes go through an evolution_log entry with rationale citing ≥2 independent sources where M-3 requires it.

## 3. Pre-registered promotion criteria (applies to every PENDING internal row)

A pending row — including `dinov2_exploration/flat_vs_body_sim.py` (P2) and the real-checkpoint probe (`dinov2_probe_real_checkpoint.py`, DIAG/DIAG-PROBE) — is promoted to a scored verdict **only if all four hold**:

1. **Determinism:** golden-hash check passed and recorded in results JSON.
2. **Signature compliance:** every pre-registered signature check (doc 25 §4 for the sim; the probe script's own docstring criteria) passes, OR failures are documented with an honest scope note — a failed check blocks promotion but does not delete the row.
3. **Independent reproduction:** at least one re-run by a different agent/script session on the same frozen inputs reproduces the headline numbers within tolerance (relative error ≤5% on means).
4. **No post-hoc metric changes:** no observable, denominator, or threshold was modified after seeing results; any fix made during debugging is recorded in the debug history (as done for the sim's two fixes) and re-runs from scratch.

Otherwise the row stays `PENDING` with a note listing exactly what is missing. **Demotion** requires a later source contradicting the observable definition itself, cited in-row.

## 4. Agenda template (copy per cycle)

1. Ingestion sweep: arXiv query "JEPA"/"Platonic representation", sorted by submission date since last review; add PENDING rows.
2. Score pending rows against §3 criteria (evidence attached, not asserted).
3. Verdict drift check: recompute counts table vs previous render (`build_meta_table.py` output diff).
4. Freeze-rule status: does any result now justify convening a **core-work review cycle** (doc 25 §3.4)? Candidates queued as of creation: U6 discriminator outcome; doc-16 noisy-substrate retest.
5. Refinement/retirement proposals for P1–P4/N5/N6 with ≥2 independent sources each.

## 5. Anti-rabbit-hole clause

Literature threads that map to none of {a §9 core item, a doc-15 falsifier, a pitch-facing deliverable} are recorded as `ORTHOGONAL` and archived — they do not generate follow-up work. The registry exists so engagement ends cleanly instead of sprawling.