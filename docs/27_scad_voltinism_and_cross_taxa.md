# SCAD Applied Blindly, Continued: Voltinism (P5 test) and Cross-Taxa Check

*Follow-up to doc 26. Code: `formal/scad_voltinism_p5.py`, `formal/scad_cross_taxa.py`; outputs in `results/models/` (`voltinism_p5.*`, `cross_taxa.*`). Empirical anchor: Blackiston, Silva Casey & Weiss (2008), "Retention of Memory through Metamorphosis: Can a Moth Remember What It Learned As a Caterpillar?", PLoS ONE 3(3): e1736 — *Manduca sexta*.

---

## Part A — Voltinism and the decay-matched-retention hypothesis (P5)

**Result A1: P5 as written is backwards under H_fixed.** With a fixed molecular substrate half-life (t_half = 14 d, assumption), retention = exp(−ln2·T_window/t_half) *decreases* with storage window. Under this mechanism the SHORT-window species retain more:

| voltinism strategy | T_window | H_fixed retention | H_matched retention |
|---|---|---|---|
| tropical multivoltine (no diapause) | 8 d | ~67% | 50% |
| bivoltine summer generation | 14 d | ~50% | 50% |
| univoltine overwintering (pupa + winter) | 164 d | ~3×10⁻⁴ | 50% |

P5's stated direction only holds under **H_matched** — evolution tunes t_half ≈ T_window, equalizing retention across all strategies. The two hypotheses make opposite predictions and are separable with one experiment: compare seasonal morphs of the *same genome* (e.g. *Bicyclus anynana* wet vs dry-season forms, which differ in developmental delay/diapause). Equalized retention → H_matched; short-window advantage → H_fixed.

**Result A2: decay is not the whole story — G_circuit.** Blackiston 2008 found that L3-trained *Manduca* caterpillars retained odor aversion across molts but **lost it at eclosion**, while L5-trained individuals recalled it as adults (~77% avoidance, ~80% constancy) — with chemical legacy explicitly ruled out (odorants on naive pupae and washing trained pupae had no effect). Same T_window, same substrate decay → a decay-only model cannot explain the loss. The mechanism is **substrate availability**: adult recall circuits do not exist until late larval development.

SCAD formalization: retention = G_circuit(t_train, t_onset) × exp(−ln2·T_window/t_half_sub), where G ramps from 0 to 1 over ~4 days after circuit onset (t_onset ≈ day 18 in the *Manduca* anchor). This splits W3-substrate into **(a) persistence through histolysis** and **(b) availability of the persistent circuit at training time**. N6 tag-overlap alone does not generate (b); it is a new, empirically confirmed wall on memory.

## Part B — Cross-taxa check: beetles and moths vs the butterfly baseline

| taxon | larval foraging α | adult task α | eclosion gate (W4) | T_pupa (d) | predicted retention (H_fixed) |
|---|---|---|---|---|---|
| butterfly (*Rhopalocera*) | 40 | 30 (nectar) | 5.0 | 14 | ~50% |
| beetle (*Tenebrio molitor*) | 35 | n/a (solids/oviposition sites) | 4.5 | 15 | ~48% |
| moth (*Manduca sexta*) | 40 | 25 (nectar) | 5.0 | 12 | ~55% |

**Verdict:** the tightness ranking transfers — in all three taxa the eclosion gate is the tightest continuous-channel task and larval foraging the loosest. But retention predictions are nearly identical because T_window is similar (12–15 d): **voltinism/diapause dominates taxon identity**, not phylogeny per se.

**Post-hoc test (moths, Blackiston 2008):** all four observations match SCAD readings — L5 retention CONFIRMS P2; ~80% constancy is CONSISTENT with N6 tag-overlap mapping onto adult-accessible circuitry; the L3 loss at eclosion CONFIRMS G_circuit and falsifies decay-only models; the null chemical-legacy controls RULE OUT the alternative mechanism.

## Where SCAD is wrong / strained (informative part)

1. **P5's direction assumed duration-matched decay.** Under fixed molecular decay it inverts. The framework lacked vocabulary for "the decay constant is itself an evolved trait matched to a developmental deadline" — now stated as H_matched and made falsifiable via *Bicyclus* seasonal morphs.
2. **G_circuit has no SCAD-native derivation.** It is an availability gate on the substrate, not a decay process; N6 does not generate it. Candidate home: a W3-substrate(b) wall with its own developmental timing (analogous to doc 24's neural-maturation floor for reading onset).
3. **Beetle anchors are assumptions.** Coleoptera learning literature is thinner than Lepidoptera/Diptera; the beetle transfer claim rests on shared holometabolous architecture plus order-of-magnitude timescales — designated as the measurement to close.
4. **Cross-taxa generality is underdetermined by retention data alone:** all three taxa sit in one narrow T_window band, so the check cannot separate "framework transfers" from "all these species have similar storage windows." The discriminating comparison remains long-window vs short-window (Part A).

## Falsifiable predictions added to the corpus

- **V1 (*Bicyclus anynana* test):** seasonal morphs with different diapause delays should show retention differences ONLY under H_fixed; equalization supports H_matched.
- **V2 (diapausing species):** overwintering memory must either be re-consolidated at arousal or rely on matched decay — otherwise larval-acquired oviposition-site memories (Hopkins' host-selection principle) would be impossible for long-window species. Test: compare host-fidelity carryover in univoltine vs bivoltine congeners.
- **V3 (G_circuit across taxa):** if the availability gate is general, training-timing effects on adult recall should exist in beetles and flies too — e.g. *Drosophila* larvae trained before MB-neuron maturation should fail adult recall even with intact traces.

## Honest scope

All τ anchors, t_half values, G_circuit onset/ramp parameters are order-of-magnitude assumptions documented in code; the qualitative results (P5 direction flip, circuit gate necessity, ranking transfer) are robust to exact constants. The Blackiston comparison is post-hoc and single-species — it confirms structure, it does not calibrate parameters.