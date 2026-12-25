# SCAD and Biosemiotics — Peirce, Pattee, Hoffmeyer & Emmeche
### What triadic semiotics, the epistemic cut, and code-duality do to the theory: confirmations, one genuine pressure, and a new falsifiable prediction

*Companion to docs 20 (SCAD), 21 (SCAD+), 03 (academic theory) and 29 (vs. reservoir computing). This doc imports three external frameworks — Peirce's triadic semiotics, Pattee's physics of symbols / epistemic cut, Hoffmeyer & Emmeche's code-duality — maps them onto SCAD's machinery claim by claim, states where each framework pressures the theory rather than confirming it, and adds one new measurable prediction (ambiguity ↔ $\kappa_{\text{eff}}$) to the falsifiable list. Status: conceptual mapping + derived predictions; no new simulations yet.*

---

## Plain-language orientation (read this first)

**The question this document exists for.** SCAD has so far been argued mainly against ML-side objections (does it reduce to reservoir computing? to JEPA?) and scaling objections. Biosemiotics asks a different kind of question: *is meaning irreducible to dynamics?* Can you explain "a sign means something" purely with physics plus computation?

**SCAD's structural answer.** No mind/body split is needed: the system is one computation in which interpretation never terminates at any level — it is merely relocated between levels (peircean semiosis without a final interpreter). But three canonical frameworks sharpen *why* that answer is right, and two of them genuinely pressure the theory rather than just confirming it:

- **Peirce:** every interpretant becomes itself a sign → interpretation has no built-in terminus. SCAD's scale invariance makes this regress uniformly stable instead of vicious.
- **Pattee:** the epistemic cut (physics vs. meaning) must be maintained *internally* at every level by living systems. SCAD bridges it across scales rather than dissolving it — a constraint, not an escape.
- **Hoffmeyer & Emmeche:** biological signs are polysemous and use-dependent (code duality). This yields the one new falsifiable prediction: task-level ambiguity should correlate with measured conditioning κ_eff, and high-polysemy tasks should fail at the *quality* wall before the *timing* wall.

If you've never heard of these frameworks, the takeaway is just this: meaning-in-dynamics has a vocabulary older than ML, and SCAD's nesting gives it precise structural teeth — plus one measurement that could falsify it.

---

## 0. Why these three, and why now

SCAD has been argued almost entirely against ML-side objections (reservoir computing, JEPA/PRH — docs 25/29) and scaling objections (docs 07/17). The biosemiotics tradition raises a different class of question: *is meaning irreducible to dynamics?* SCAD's answer is structural — the system is one computation with no mind/body split (§6 of doc 20) — but the tradition supplies sharper vocabulary for why that answer is right, and two places where it genuinely bites. The three works below are the minimal canonical set:

| Work | Core claim used here |
|:---|:---|
| **C. S. Peirce** (1860s–1910s; e.g. *Collected Papers* 1.342ff, 5.470) | A sign-relation is irreducibly triadic (Representamen–Object–Interpretant); every interpretant becomes itself a sign — semiosis has no built-in terminus |
| **H. H. Pattee**, "The physics of symbols: bridging the epistemic cut", *BioSystems* 60(1–3) (2001), pp. 5–14 | The split between physical dynamics and semantic reference is produced by distinction-making, yet living systems must maintain that same cut internally at every level; material constraints are both physically constrained and semiotically open — the self-reference problem |
| **J. Hoffmeyer & C. Emmeche**, "Code-duality and the semiotics of nature" (1991) | Biological codes differ from linguistic codes by *code duality*: signs are polysemous, interpretation is indexical and use-dependent rather than fixed by a code table |

---

## 1. Pattee: SCAD as a quantitative answer to the physics of symbols

### 1.1 The match

Pattee's program asks how living systems keep the epistemic cut *inside* themselves — how material constraints (DNA, and by extension any symbol) are both physically governed and semiotically open without an external interpreter closing the loop. SCAD's architecture is that question in dynamical-systems form:

- **The gap floor $G^*>0$** (doc 03 §3.2: computational irreducibility + drift + reflexivity ⇒ no finite self-contained system closes its own control gap) *is* Pattee's thesis formalized: the cut is structural, not an engineering limitation. A reservoir computer has gap = 0 by construction (doc 29); a living allocator cannot.
- **Theorem I** (unique locally asymptotically stable fixed point $M^*$ for $\eta<(2-\lambda)/\mu_{\max}$) is the stability condition on *internal interpretation*: under what parameters does the system contain an interpreter of its own dynamics rather than needing one outside? Pattee asserts life requires this; SCAD says when, quantitatively — a basin (Theorem III), a rate ($\rho^*$), and a noise-speed tradeoff (the Tension theorem).
- **Retrospective Eval against a body with independent dynamics** is the material constraint *in use*: meaning constituted by physical consequence, exactly Pattee's "constraints as symbols" reading.

### 1.2 The pressure point: $M^*$ must not be reified as an absolute interpreter

Pattee insists the cut is *constitutive of* semiosis — fully bridging it destroys meaning rather than completing it. Two SCAD results flirt with that error:

1. Theorem I's language of a **unique persistent self** invites reading $M^*$ as *the* interpreter, i.e. a terminus.
2. Scale invariance ($\alpha_n=\alpha_0$) could be misread as meaning being anchored at some top level where the regress stops.

**Resolution (to be stated in doc 20 §6):** $M^*$ is a *local closure* of semiosis — a stable truncation, valid within budget $\alpha$, not an absolute interpretant. Semiosis does not terminate; it becomes **scale-invariant**: the regress runs forever but each rung interprets the one below at identical fidelity, so no level needs to be final for meaning to function (see §3.2). This is consistent with doc 20 §6's existing structural-not-phenomenal clause and should be added there explicitly.

---

## 2. Peirce: triads are not pairs — and the regress that nesting answers

### 2.1 Confirmation against dyadic reductionism

Peirce's claim that sign-relations are irreducibly triadic maps onto SCAD in two places:

- **$\{p_B,p_A,p_C\}$ as stages of one composite operator** (doc 20 §1: "not three competing candidates"), not a menu. Integrate–Sample–Eval cannot be flattened to any dyad without losing the thirdness: *evaluation is what makes allocation goal-seeking rather than mere dynamics*. Remove Eval and SCAD reduces to transport physics; remove Sample and it reduces to a deterministic controller with no candidate-generation — both reductions are visible in flat-network failures (docs 07/29).
- **The RC contrast** (doc 29) is dyadic by construction: fixed reservoir dynamics + trained readout. The triadic reading gives the divergence principle a non-ad-hoc shape, and the vector-space clause (doc 03 §2) blocks scalarization for the same family of reasons Peirce rejects secondness-only accounts.

### 2.2 The genuine pressure: infinite semiosis vs. Theorem I's fixed point

If every interpretant becomes a new sign requiring further interpretation, a *unique stable fixed point* looks like an arbitrary stopping rule. SCAD's answer — which should be made explicit rather than left implicit:

> The chain terminates nowhere globally; it is **relocated between levels**. Level $n$ interprets level $(n-1)$'s signs (P2: parent model = average of children + correction); the interpretant at each rung is itself interpreted by the next. Because $\alpha_n=\alpha_0$ (U3.1), every rung runs the loop at identical budget, so the regress is *uniformly stable* rather than vicious — semiosis without a terminus, with scale-invariant fidelity.

This converts Peirce's strongest objection to internalist self-modeling into a motivation for SCAD's nesting theorem: **nesting exists because interpretation cannot be closed at any single level.** It also answers Pattee's "who interprets the interpreter?" without vitalism — the answer is *the level above*, whose own interpretant is likewise interpreted.

### 2.3 The cost of engaging Peirce

Peircean framing invites pansemiotic overreach ("the cell as sign" taken literally, thirdness as an unfinalizable escape hatch). Two existing clauses are the ballast and must stay prominent if this vocabulary is adopted: **P5** (one noisy sample per cycle; Tegmark decoherence bounds) keeps the physics honest, and doc 20 §6's structural-not-phenomenal clause plus the vector-space clause block the mystification moves. Rule of engagement: *every Peircean term must map to a measured or measurable quantity* ($\alpha$, $\kappa$, $G^*$, trace decay $\beta$) — otherwise it is decoration.

---

## 3. Hoffmeyer & Emmeche: code-duality as the most generative import

### 3.1 MAP traces are indexical signs (mechanism-level instantiation)

$$M_i \leftarrow \beta M_{i-1} - \kappa M_i \qquad (\text{N3, docs 20 §4})$$

is a path-propagating, decaying pointer: *this trace marks this pathway as recently used*. That is Hoffmeyer's deictic sign in mechanism form — code-duality has a substrate-level instantiation, not merely an interpretive overlay. This strengthens the biological story against the "just Hebbian plasticity" objection: Hebbian tags encode *strength*, MAP traces encode *route* (indexicality), which is what bounds interference by tag overlap (N6).

### 3.2 Code-duality ↔ the $\kappa$ wall — and the new prediction

Polysemy means one allocation policy must be re-interpreted as contexts shift; if interpretive drift outruns correction, conditioning degrades. SCAD's W2 ($\kappa_{\text{eff}}<\kappa_{\text{crit}}(\alpha,\varepsilon)$) then has a semiotic reading: **$\kappa$ measures how badly one direction of the error landscape contaminates another — i.e., how much polysemy the system can absorb within budget $\alpha$.** High code-duality load ⇒ interpretation spread across contexts ⇒ larger effective conditioning.

> **New falsifiable prediction (P-SEM-1): interpretive ambiguity correlates with measured effective conditioning, and high-polysemy tasks fail at W2 before W1.**
>
> - *Operationalization:* define task-level ambiguity $A$ = variance of the policy's scored outcome across context permutations that preserve physical structure (e.g., same reach target approached from different body configurations; same swallow timing gate under different postural loads). Measure $\kappa_{\text{eff}}$ per docs 17/24 machinery.
> - *Prediction:* across tasks, $A \uparrow \Rightarrow \kappa_{\text{eff}} \uparrow$, and the binding wall shifts from W1 (timing budget) to W2 (quality) — polysemy is a quality-wall phenomenon, not a timing one. Falsified if high-$A$ tasks fail at W1 with $\kappa_{\text{eff}}$ in range.
> - *Status:* prediction only; no simulation run yet. Candidate test bed: the doc 24 cognitive battery (reading fixation commitment vs. conversational turn deadlines differ precisely in polysemy load).

### 3.3 W4 timing-gates as timed signs

A discrete all-or-nothing decision under deadline (docs 20 §3, from swallowing/aspiration) is a sign admitting exactly one interpretation *at the right time* — mistimed is failure, not degradation. Hoffmeyer gives this a name and predicts practice sharpens the gate without removing discreteness, matching SCAD's "partially trainable" verdict on W4. Code-duality also explains why W4 resists full training: the gate's single-interpretation requirement is imposed by physical consequence (aspiration), not by the code — it cannot be semiotically dissolved.

---

## 4. Verdict table and action items

| Work | Effect on SCAD | Action |
|:---|:---|:---|
| **Pattee (2001)** | Strongly confirmatory; supplies vocabulary for why $G^*>0$ is structural; Theorem I = stability condition on internal interpretation | Cite in docs 03/20 §6; add the "$M^*$ is local closure, not absolute interpreter" caveat there |
| **Peirce (triads)** | Confirmatory against dyadic reductionism (esp. doc 29); infinite-interpretant regress answered by nesting + scale invariance — make that answer explicit | This doc §2.2; cross-reference from docs 03/29 |
| **Hoffmeyer & Emmeche (1991)** | Most generative: indexicality of MAP traces, $\kappa$-as-polysemy-absorption, W4 as timed sign; yields P-SEM-1 | Add P-SEM-1 to docs 20 §5 falsifiable list |

**Standing risk (all three):** semiotic vitalism — meaning irreducible, cells-as-signs taken literally. SCAD survives it only via the decoherence bound (P5) and the structural-not-phenomenal clause; if Peircean/Patteeian vocabulary is adopted anywhere in the corpus, every term must remain mapped to a measurable quantity ($\alpha$, $\kappa_{\text{eff}}$, $G^*$, $\beta$). "Thirdness" that maps to nothing is decoration and should be cut.

---

## 5. References (minimal set)

- Peirce, C. S. *Collected Papers*, esp. 1.342ff (triplicity of categories), 1.578–590 & 5.470ff (triadic sign-relation; interpretant). Standard editions.
- Pattee, H. H. "The physics of symbols: bridging the epistemic cut." *BioSystems* **60**(1–3) (2001) 5–14. See also Pattee & Weber, "Evolution as a physical problem?" (*Physica A*, 1991) for the constraints-as-symbols lineage.
- Hoffmeyer, J. & Emmeche, C. "Code-duality and the semiotics of nature." In *On Semiotic Modeling* (Mouton de Gruyter), 1991. See also Hoffmeyer, *Biosemiotics: An Introduction*, esp. ch. on indexicality.
- Internal anchors: docs 03 §2–3 (gap floor, vector-space clause), doc 07 §4–5 (Theorems I/III), docs 17 & 24 ($\kappa_{\text{eff}}$ machinery), docs 20 §§3–6 (walls W1–W4, epistemic boundary), docs 29 (dyadic RC contrast).
