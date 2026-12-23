# SCAD Cross-Taxa Check: Beetles and Moths vs the Butterfly Baseline

Reproduce: `python3 formal/scad_cross_taxa.py`. Figure: `cross_taxa.png`.

## Does the framework transfer?

| taxon | larval foraging alpha | adult task alpha | eclosion gate (W4) | T_pupa (d) | predicted retention (H_fixed, t_half=14 d) |
|---|---|---|---|---|---|
| butterfly | 40 | 30 | 5.0 | 14 | ~50% |
| beetle | 35 | n/a (solids/oviposition) | 4.5 | 15 | ~48% |
| moth | 40 | 25 | 5.0 | 12 | ~55% |

**Verdict:** the tightness ranking transfers — in all three taxa the eclosion
gate is the tightest continuous-channel task and larval foraging the loosest.
Retention predictions are nearly identical across the three because T_window
is similar (12-15 d): **voltinism/diapause dominates taxon identity** for memory
across metamorphosis, not phylogeny per se. Coleoptera anchors are weaker
(less learning literature) — designated as the measurement to close this gap.

## Empirical post-hoc test (Manduca sexta, Blackiston et al. 2008)

- **CONFIRMED**: L5-trained odor aversion recalled by adult moths (~77% avoidance) — predicted by: P2: associative memory on persistent anlagen survives pupa
- **CONSISTENT**: Adult constancy score ~80% for L5-trained individuals — predicted by: trace maps onto adult-accessible circuitry (N6 tag overlap)
- **CONFIRMED**: L3-trained aversion present at L5 but ABSENT in adults — predicted by: G_circuit gate: recall circuits not yet available at training time
- **RULES OUT ALTERNATIVE**: No effect of odorants on naive pupae / washing trained pupae — predicted by: mechanism is neural persistence, not carryover chemicals

All four observations are consistent with the SCAD reading; the L3-loss is the
sharpest one because it falsifies decay-only models (same T_window, same
substrate) and confirms the G_circuit availability gate from Part A.

## Where SCAD is wrong / strained (informative part)
1. **Beetle anchors are assumptions, not measurements** — Coleoptera learning
   literature is thinner; the transfer claim for beetles rests on shared
   holometabolous architecture plus order-of-magnitude timescales.
2. **Taxon-level generality is underdetermined by retention data alone:** all three
   taxa sit in one narrow T_window band, so the cross-taxa check cannot separate
   'framework transfers' from 'all these species have similar storage windows'.
   The discriminating comparison remains long-window vs short-window (Part A).
3. **G_circuit has no SCAD-native formulation yet:** it is an availability gate on
   the substrate, not a decay process; N6 tag-overlap does not generate it.
