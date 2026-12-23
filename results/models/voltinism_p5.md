# SCAD P5 test: Voltinism and decay-matched retention

Reproduce: `python3 formal/scad_voltinism_p5.py`. Figure: `voltinism_p5.png`.

## Result 1 — P5 as written is backwards under H_fixed
With a fixed molecular substrate half-life (t_half=14 d), retention =
exp(-ln2·T_window/t_half): the SHORT-window species retain MORE, not less.
P5's stated direction only holds if evolution MATCHES t_half to T_window
(then all voltinism strategies retain equally). The two hypotheses make
OPPOSITE predictions and are separable with one experiment:
- **Discriminating test:** compare retention across seasonal morphs of the
  SAME genome (e.g. *Bicyclus anynana* wet vs dry-season forms, which differ
  in developmental delay/diapause). Equalized retention -> H_matched;
  short-window advantage -> H_fixed.

## Result 2 — decay is not the whole story: G_circuit gate (Blackiston 2008)
*Manduca sexta*: L3-trained caterpillars retained aversion across molts but
LOST it at eclosion; L5-trained retained it in adults (~77% avoidance, 80%
constancy); chemical legacy ruled out. Same T_window, same substrate decay —
so the loss must be SUBSTRATE AVAILABILITY: adult recall circuits do not exist
until late larval development. SCAD reads this as a second wall on memory:
**W3-substrate splits into (a) persistence through histolysis and (b)
availability of the persistent circuit at training time.**

- **tropical_multivoltine** (T=8 d): H_fixed retention 6.730e-01, H_matched 0.50. no diapause; fast development (weeks-scale generations).
- **bivoltine_summer_gen** (T=14 d): H_fixed retention 5.000e-01, H_matched 0.50. temperate butterfly, summer generation: pupa ~2 weeks.
- **univoltine_overwintering** (T=164 d): H_fixed retention 2.976e-04, H_matched 0.50. pupa + winter diapause (~5 months); e.g. overwintering prepupae.

## Where SCAD is wrong / strained (informative part)
1. P5's direction assumed duration-matched decay; under fixed decay it inverts.
   The framework had no vocabulary for 'decay constant is itself an evolved
   trait matched to a developmental deadline' — now stated as H_matched.
2. Blackiston shows retention can be ZERO even with intact substrate timing:
   the circuit gate dominates when training precedes adult-circuit onset.
   N6 tag-overlap alone does not predict this; add W3-substrate(b).
