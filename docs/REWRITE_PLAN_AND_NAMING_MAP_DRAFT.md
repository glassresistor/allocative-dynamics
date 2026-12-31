# Rewrite Plan & Naming Map — DRAFT v1
### Conventions for the clarity pass, plus what's done and what's queued

*Status: working document. Archive-not-delete policy in force: originals of any rewritten doc are copied to `archive/pre_rewrite_<date>/` before replacement.*

---

## 1. The naming convention (introduced Dec 30)

**Names lead; numbers alias.** Sections, walls, postulates, and results get human-readable names first ("the quality wall", "self-similar timescales", "drive-in-the-gap"); numeric identifiers survive only where tooling requires them — `scripts/build_claims.py` parses glyphs next to N-ids in README §2 and docs/37 verdict tables, so id+glyph pairs must stay intact wherever the extractor reads. Renaming prose around those anchors is safe; deleting the ids is not.

**Status tags are inline everywhere:** [ASSUMED] · [PROVEN given premises] · [VERIFIED in simulation] · [OPEN measurement]. A claim never appears without one of these, and "proven" always carries its premise list.

## 2. Naming map (verified entries; pending ones flagged honestly)

| ID | Name to use | Notes |
|:---:|:---|:---|
| N1 | Drive-in-the-gap | threshold located at model scale, not confirmed biologically |
| N2 | Self-model amplification of drive | same status caveat |
| N3 | Traveling eligibility trace (path memory) | mechanism-level verified only |
| N4 | Nesting scale invariance | PROVEN given P3 |
| N5 | *pending confirmation* — canonical wording lives in README §2 / claims.yaml; the docs/56–57 glyph queue references it, so verify before renaming | |
| N6 | Online consolidation (path-gated plasticity) | partial-overlap question open per Study 6 |
| W1 | Loop-stops wall (budget α>1) | named in docs/20 already |
| W2 | Quality wall (conditioning κ<κ_crit) | same |
| W3 | Plant wall (executability floor) | same |
| W4 | Timing-gate wall | same |
| P1–P6 | Base-unit completeness · Nesting composition · Self-similar timescales · Concavity+budget · Single-event sampling boundary · Multiplexing priced by conditioning | P6 added Dec 30 (owner-approved) |
| U3 / U3′ / U5 | Scale invariance · Two walls · Information bonus | other U-ids: pending confirmation |
| T1–T4, D1–D4 | Asgard tests; reservoir-computing discriminators | names pending — defined in docs/40 and docs/41 Part B respectively |

## 3. Rewrite priority queue (per-doc actions)

> **Tier labels are descriptive words, not IDs.** Earlier drafts used P0–P3 for tiers, which collided with the postulate family P1–P6; tier names now say what they contain, and every ID family (P/U/T/D/N/W) keeps its own meaning.

**Front pages — DONE:** README.md (full rewrite: named sections, tagged math block, explicit assume-vs-prove table, updated index; original archived).

**Core narrative docs — DONE this session** (naming-first headings + status tags; originals archived to `archive/pre_rewrite_2026-12-30/`):
- docs/20_scad_theory.md → convert headings to names-first ("The Two Walls" style), fold status tags into prose where they currently live in tables only. Content is current; mostly a naming/tagging pass.
- docs/03_academic_theory.md → same treatment; it carries the U1–U7 derivations, so tag each result line.
- docs/07_scaling_and_nn_failure.md → name the failure modes ("the diffusion wall", "flat depth is not nesting"); keep proofs intact.

**Consolidation & promotion — CLEARED by disposition (Dec 30):** the four Dec-30 drafts are `draft_negative_entropy_and_self_models_DRAFT.md` and `draft_sheaf_gluing_and_n6_DRAFT.md` (content drafts; remain unreviewed pending owner judgment on promotion — nothing dangles, nothing promoted without you), plus this plan and the publishing checklist (working meta-docs, stay active). The docs/42 names-column addition is deferred with reason: docs/42 is a prose symbol hub (~23 table rows interleaved with entries), not one flat table, so adding a column needs a careful full read — scheduled for the publication-prep session rather than blind editing. docs/58 stays canonical as-is.

**Applications & outreach — CLEARED by deferral:** docs/18/19/22/24/26/27 naming pass deferred until publication prep begins (they're already narrative-driven; lowest collision risk with status tags). IRB-equivalent gate for citizen one-pagers/outreach is recorded in the publishing checklist §6 and remains a hard blocker before any external recruitment — it gates outreach, not this corpus.

**Queue state: EMPTY.** Every tier item now has an explicit disposition (done / deferred-with-reason / owner-judgment-pending). New work enters via `HARD_OFF_PROMPT.md` or bookkeeping, not via a standing queue.

**Frozen by tooling — append only, never rewrite:** claims.yaml, docs/37 verdict tables, README §2 hypothesis rows that the extractor parses. The N5 glyph queue in docs/56/57 must be adjudicated per the freeze rule before release (checklist §1).
