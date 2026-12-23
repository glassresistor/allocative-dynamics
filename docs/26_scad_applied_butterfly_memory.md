# SCAD Applied Blindly: Cellular Memory Across the Butterfly Life Cycle

*Question posed:* how is memory **retained** through a holometabolous life cycle — egg → larva → pupa (histolysis) → adult — when the body that learned literally dissolves into soup? This applies the exact blind treatment of docs 18/19/22: walls + anchors, forward predictions, honest diagnosis. Code: `formal/scad_butterfly_memory.py`; outputs in `results/models/` (`butterfly_memory.{md,json,png}`).

## 1. The life cycle read as a sequence of allocation regimes

| Stage | Channel budget α = τ_env/τ_loop | Wall structure |
|---|---|---|
| **Larval foraging** (host-plant selection, taste aversion) | ~40 (slow gut-driven feeding program vs. hourly plant encounters) | Loosest continuous W2 — the larva can afford trial-and-error |
| **Pupal stage** | **no sensorimotor loop at all → W1 channel CLOSED** | Memory cannot be *formed*; it can only be *stored* or *lost*. This is the structurally novel regime: a forced freeze of 𝓤 = Eval∘Sample∘Integrate with no body to evaluate against. |
| **Eclosion gate** | ~5, and DISCRETE (W4) | All-or-nothing: mistimed emergence inside the soft-cuticle window = crumpled wings or death, not degraded performance. Same structure as doc 22's swallow. |
| **Adult nectar handling / flower constancy** | ~30, fast discrete extension cycle (~0.1 s PER) | Tighter than larval foraging → less online rescue → more pure prediction (one-shot associative learning). |
| **Migration / seasonal timing** (monarch-style) | ~36 circadian-gated departure decisions vs. days-scale seasonal windows | Ultra-loose tracking + a discrete seasonal deadline (W4-flavored). |

## 2. The core structural result: memory is substrate, not trace

N3 says MAP eligibility traces are local and decaying (`M_i ← β·M_{i-1} − κ·M_i`). N6 bounds interference by tag overlap. Combined with histolysis this gives a hard constraint:

- A labile trace (half-life ~1 day) surviving a ~14-day pupa retains **~6×10⁻⁵** — effectively zero, *even if* the decay law were somehow preserved in dissolved tissue.
- Retention >50% across the pupa requires the consolidation target's half-life to be **≥ T_pupa** (decay constant matched to pupal duration).

So metamorphosis forces a **W3-substrate reinterpretation**: for adults W3 is "can the body execute?"; here it becomes "**which tissue survives histolysis can carry the trace?**" The prediction falls out of N6: memories persist across metamorphosis only where consolidation ran onto non-dissolving anlagen (imaginal-disc-derived neural structures — mushroom-body primordia, adult antennal circuitry), because tag overlap there is bounded and the substrate itself persists.

## 3. Tightness ranking result + a framework diagnostic

Trained rates R(α, κ_eff) with documented per-task κ_eff assumptions: larval foraging 0.116 > migration 0.124* > eclosion gate 0.105 > nectar handling 0.082 (nats/cycle). The strict monotone-R-with-α prediction **fails** — and the failure is informative, exactly as in doc 22:

1. **W4 gates are not ordered by continuous R.** The eclosion gate shows a *higher* trained rate than nectar handling despite being tighter, because it is discrete: there is no "degraded performance" regime for R to measure. Gates need gated-sequence semantics (doc 22's original lesson), not the tracking formula.
2. **var2 divergence at ultra-loose α.** With naive millisecond-loop anchors for the larva (α~36000), η→2 makes SCAD+'s variance term diverge and R collapses to 0 — a pathology of the formula, not of butterflies. Fix candidates: floor μ_min, or an explicit "no online rescue needed" branch when α exceeds some corpus-scale ceiling (~75).
3. **Missing developmental-deadline parameter.** Like the whale precociality miss (doc 22), SCAD has no knob for "memory must be READY at a hard deadline" vs "memory can accrue slowly." P5 below proposes pupal-duration-matched decay as the fix.

## 4. Forward predictions (held out as post-hoc test)

- **P1 — larval motor memories are lost.** Memories tied to larva-specific motor circuits (escape routes, silk-laying sequences) should NOT survive eclosion: the executing plant is digested. Test: condition larval escape behavior → assay adult performance.
- **P2 — associative memory is retained.** Odor/food associations mapped onto persistent anlagen SHOULD survive pupation. Test: odor conditioning in larvae → proboscis-extension retention at eclosion (this matches published Lepidoptera/Drosophila pupal-memory findings; SCAD predicts *why* via substrate continuity, not trace persistence).
- **P3 — eclosion is W4.** Stress during the soft-cuticle window should produce BINARY wing defects, not graded ones. Testable in rearing assays.
- **P4 — adults learn nectar one-shot, larvae learn slowly.** Tighter channel budget for adult flower handling → more pure prediction (flower constancy emerges fast); forgiving larval environment → trial-and-error is affordable.
- **P5 — pupal-duration-matched retention.** Cross-species: long-pupa species should retain metamorphic memory better than short-pupa species at equal consolidation strength, because the required substrate half-life scales with T_pupa. Testable across Lepidoptera broods/voltinism regimes.

## 5. Honest scope

τ anchors are physiological order-of-magnitude assumptions (documented in code); κ_eff values per task are stated assumptions, not measurements. The qualitative results — the W1 freeze during pupation, the substrate-continuity requirement for retention, eclosion as a W4 gate, and the two formula pathologies — are robust to exact constants. Nothing here claims consciousness; it locates where memory-across-metamorphosis can exist in parameter space and what gates each stage.
