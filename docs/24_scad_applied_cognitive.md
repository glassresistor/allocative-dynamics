# SCAD Applied Blindly to Cognitive Skills: Reading and Conversation Juggling
### The scope test — does the tightness ranking and wall taxonomy survive with no external body?

*Companion to docs 20 (SCAD), 21 (SCAD+), 22 (the motor blind-application this mirrors). Code: `formal/scad_applied_cognitive.py` → `scad_applied_cognitive.png`, `.json`, `.md`. All five forward-prediction checks land in the predicted direction or diagnose a miss; nothing was tuned to pass. Anchors were committed before any timeline lookup, per docs 19/22 discipline.*

---

## §0 The walls (recap) and the one question this doc exists for

| Wall | Meaning | Fails when | Trainable? |
|:---|:---|:---|:---:|
| **W1 loop-stops** | budget $\alpha=\tau_{\text{env}}/\tau_{\text{loop}}>1$ — ≥1 integrate–sample–evaluate cycle before the event changes | $\alpha<1$: frozen, channel closes | no |
| **W2 quality** | conditioning $\kappa_{\text{eff}}<\kappa_{\text{crit}}(\alpha,\varepsilon)$ — converge within budget | too ill-conditioned to converge in time | **yes** (practice lowers $\kappa$) |
| **W3 plant** | the *plant* can execute ($E>E_{\min}$); "plant" = control-theory term for the system being controlled, defined once in docs 20 §3 | hardware not yet capable → developmental floor | no — must grow |
| **W4 timing-gate** | discrete all-or-nothing decision with a hard deadline (introduced by doc 22 from swallowing) | mistimed = failure, not degradation | partially |

**The crux.** For motor skills controller and plant are separate bodies. Cognitive skills have no external body — so what is the plant? This doc commits to a verdict (§7): **reading A-hybrid** — W3 survives as *neural-substrate maturation plus fixed capacity ceiling*, not as muscle-like hardware, and reading B (W3 motor-specific) is rejected.

---

## §1 The cognitive tightness ranking (alongside the motor values from doc 22)

| Task | $\alpha$ (budget) | $\kappa_{\text{crit}}$ (wall) | $R$ (nats/cyc) | Class |
|:---|:---:|:---:|:---:|:---|
| **Reading — early decoding** | **1.20** | **1.34** | 0.056–0.069¹ | **tightest task in the corpus** |
| Bow & arrow (doc 22) | 1.25 | 1.38 | 0.078 | tight, pure prediction |
| Balance / walking (docs 19/22) | 2.00 | 1.92 | 0.107 | medium |
| Swallow gate (doc 22) | 3.00 | 2.73 | 0.111 | W4-dominated |
| **Juggling, 2 threads** | **3.75** | **3.36** | ~0.126² | medium-tight |
| **Chess (intermediate)** | **6.67** | **5.85** | 0.107–0.124³ | loose, W2-dominated |
| **Single conversation** | **7.50** | **6.57** | ~0.113² | loose |
| Whale breathing (doc 22) | 15.0 | 13.1 | 0.116 | loosest motor |
| Catching a ball (docs 18/22) | 15.0 | 13.1 | 0.093 | loosest, W2-dominated |

¹ Early-decoding $\kappa_{\text{eff}}$ hypothesized at 8–12 ([HYP], anchored on grapheme→phoneme mappings being novel and many-to-many); the range brackets $R$. ² Evaluated at $\kappa=\kappa_{\text{crit}}/2$ as a bookkeeping proxy (the concurrency rows of `scad_applied_cognitive.json`). ³ Hypothesized intermediate-player conditioning $\kappa_{\text{eff}}\in[2,4]$ ([HYP]).

**The ordering principle survives cognition.** No cognitive task falls below reading's tight end ($\alpha\approx1.2$, the arrow-flight class), none breaks monotonicity in $\alpha$, and the two named skills land exactly where their timescale anchors put them: word-level reading is as tight as projectile flight; conversation juggling degrades from loose (single thread) through medium-tight (two threads) toward closure ($N\ge8$ fast channels at a 3 s/thread base).

---

## §2 T1 — Learning to read

**Fast loop:** fixation-level word recognition. Anchors: fixation ~200–250 ms + saccade ~30–60 ms → $\tau_{\text{loop}}\approx0.25$ s [OOM]; each novel word string must be resolved within one fixation, and the next foveal target arrives at the inter-fixation interval ≈ 0.30 s [OOM] → **α = 1.20**.

| Wall | Status for early decoding |
|:---|:---|
| W1 | $\alpha=1.2$ — *barely open*. One fixation, one commitment; no time to revisit mid-word. Tightest budget in the corpus (bow: 1.25). |
| W2 | **Binding.** Hypothesized early $\kappa_{\text{eff}}\in[8,12] \gg \kappa_{\text{crit}}=1.34$: grapheme→phoneme mapping is novel and many-to-many. Practice collapses it — the textbook trainable wall. |
| W3 | **Neural-substrate floor** (see §7 verdict): phonological + visual-word-form maturation sets an onset window training cannot simply buy; softer than muscle, but real. |
| W4 | **Clean map.** The fixation is a discrete commitment with a hard deadline (the eyes move on); miss = the word is unresolved → regression/repair cost. All-or-nothing per word. |

**Forward predictions (committed before timeline lookup).**
- **F1/F1b:** $\alpha\approx1.2$ puts early reading in arrow-flight's tight class with essentially zero online rescue — per-word commitment is pure prediction, and feedback is outcome-only (word right/wrong). Per-trial learning should be among the *slowest* in the corpus.
- **F2:** Decoding→fluency is a W2 event: practice collapses $\kappa_{\text{eff}}$ below $\kappa_{\text{crit}}$, and automaticity shortens $\tau_{\text{loop}}$ (raising $\alpha$). Predicted sub-skill order: phonemic awareness → decoding (the multi-year phase) → fluency.

**Held-out reality check [C1, C2].** Phonemic awareness typically preschool–early grade 1; formal decoding grades 1–2 (~age 6–7); fluent automaticity by end of grade 2/3. Order and the "decoding is the multi-year phase" both match — tight $\alpha$ + high $\kappa$ predicts exactly what early reading instruction looks like: slow, effortful, outcome-only learning. On W3: children with phonological-processing deficits show persistent difficulty *despite* intensive intervention (a real floor), yet dyslexic readers improve substantially with sustained targeted training (the floor deforms). **Hybrid confirmed — not muscle-like.**

---

## §3 T2 — Juggling multiple concurrent conversations

**Fast loop:** the attentional context switch. Anchor: switch cost ~300–500 ms → $\tau_{\text{loop}}=0.4$ s [OOM/CEN]. Environment: natural spoken-dialogue turn interval ~2–6 s → 3 s per thread [OOM].

| Threads (equally paced) | $\tau_{\text{env,agg}}$ | $\alpha$ | $\kappa_{\text{crit}}$ |
|:---:|:---:|:---:|:---:|
| 1 | 3.0 s | **7.50** | 6.57 |
| 2 | 1.5 s | **3.75** | 3.36 |
| 4 | 0.75 s | **1.88** | 1.83 |
| 8 | 0.375 s | **0.94 → R = 0** | — (closed) |

This is a **W1-dominated** task: the binding resource is the demand rate, not conditioning.

**Forward predictions.**
- **F3:** Channel closure ($\alpha<1$) needs aggregate inter-demand below the ~400 ms switch cost — at a 3 s/thread base that is $N\ge8$. But the *practical quality ceiling* arrives far earlier: two interleaved threads already sit in the bow/walking band where $\kappa_{\text{crit}}\approx2–3.4$, and complex-content conditioning exceeds that for most adults.
- **F3b:** Sustainable concurrency from anchors alone: ~1 loose, ~2 tight-but-trainable, ≥3 demanding threads collapse quality.

**Held-out reality check [C3].** Divided-attention research and heavy-media-multitasker findings show degradation with concurrent demands, real switch costs of hundreds of ms, and *no large practice gains in switching ability itself*. The predicted band (~2–4 threads before collapse) matches; the exact ceiling is rate-dependent — robust qualitatively, **not** constant-independent quantitatively. Note what F3b implies for W3: a capacity that does not grow with practice behaves like hardware, i.e., plant-like (§7).

---

## §4 T3 — Chess / strategic planning (the slow end)

Anchors: deliberate thinking ~30–60 s/move → $\tau_{\text{loop}}=45$ s; inter-move interval both sides ~2–10 min → 300 s [OOM] → **α = 6.67**, $\kappa_{\text{crit}}=5.85$, with hypothesized intermediate-player conditioning $\kappa_{\text{eff}}\in[2,4]$ giving $R\approx0.107–0.124$.

**Forward prediction F4:** chess is W2-dominated with essentially no W1 pressure — skill grows over years as $\kappa_{\text{eff}}$ falls (model building), and **no critical-period-like hard floor** should gate basic competence, unlike reading onset. [C4] matches: basic play is acquirable at any age; ratings grow steadily with study; elite pattern recognition requires massive deliberate practice (~10⁴ hours); late-life declines belong to fluid capacity, not W3-as-growth.

**Framework stress point (kept honest):** *writing an argument* — the natural fourth task — has **no exogenous event clock**: $\tau_{\text{env}}$ is undefined for self-paced work, so the W1/α framing degenerates rather than predicts. Recorded in §5 as a missing parameter, not quietly dropped.

---

## §5 Where SCAD is wrong (the informative part)

1. **W3 bifurcation is missing from the taxonomy.** Motor "plant" conflates two distinct things that cognition separates: a *developmental substrate floor* (reading onset window — grows, like muscle maturation) and a *fixed capacity ceiling* (adult working-memory/switching limits — hardware you cannot upgrade with practice). One wall label, two mechanisms; the theory needs both.
2. **No endogenous-pacing parameter.** The α framing assumes an exogenous event clock. Self-paced deliberative cognition (writing, proofreading, long-form reasoning) has none — W1 says nothing there. A task-pacing flag (exogenous / endogenous / hybrid) is a missing variable.
3. **$\kappa_{\text{eff}}$ for cognition lacks an independent measurement.** In motor tasks, conditioning connects to observable dispersion (reaction-time variance, movement error). For reading/juggling/chess the hypothesized ranges are structural arguments; qualitative rankings are robust to them, quantitative $R$ values are not.
4. **W4 needs a hardness parameter.** The fixation gate is genuinely all-or-nothing per word; conversation turn deadlines are gradable (late ≠ failed). "Discrete with hard deadline" mis-names the soft end — doc 22 found this for swallowing too, but here it generalizes: W4 spans a continuum from catastrophic to degrading.
5. **Confirmed earlier finding:** tracking rate ≠ learning rate reappears — decoding's outcome-only feedback channel (doc 22 §5.3) is the same decoupling that makes bowshooting slower per trial than catching.

---

## §6 Falsifiable predictions (measurements, not reinterpretations)

1. **Decoding plateau shape.** If W2-collapse drives fluency, reading speed should show a *transition* once $\kappa_{\text{eff}}<\kappa_{\text{crit}}(\alpha)$ — measurable as automaticity onset (latency drop) tracking practice volume nonlinearly, not linearly.
2. **Concurrency ceiling scales with demand rate.** The predicted collapse band (~2–4 threads) should shift inversely with per-thread message/turn rate: slow-paced channels → higher sustainable $N$; fast chat → lower. Test by varying channel pace at fixed thread count.
3. **Switch-cost floor is not trainable away.** Practice should reduce *content* switching costs modestly but leave the ~400 ms re-orientation component (W1 budget) intact — measurable via dual-task paradigms pre/post training.
4. **No onset critical period for chess, yes for reading.** Matched-cohort comparison: late-starters reach basic competence at any age in chess; phonological-deficit children show persistent decoding difficulty despite equivalent intensive intervention.
5. **Regression cost as W4 signature.** In early readers, fixations that fail word identification should produce measurably longer regressions than successful ones — the behavioral trace of the discrete gate.

---

## §7 Verdict (the mission question, answered plainly)

**Does the tightness ranking hold for cognition? Yes.** The monotone principle — faster event → tighter wall → lower $R$ → less online rescue → slower per-trial learning — orders all three cognitive tasks without exception and slots them into the motor ranking: reading decodes at arrow flight's tight end ($\alpha=1.20$ vs 1.25), two-thread juggling sits between swallow-gate and chess, single conversations join the loose band beside catching.

**W3: reading A-hybrid, B rejected.** Both named tasks exhibit un-practicable floors — a developmental substrate window for reading onset (persistent despite intervention) and a fixed adult capacity ceiling for concurrency/switching that practice does not remove. But cognition's plant is *neural*, so the floor deforms under sustained targeted training in ways muscle never does: A survives, bifurcated into growth-type and spec-type ceilings (§5.1).

**W4 maps — unevenly.** Clean and all-or-nothing for the reading fixation (commit before the eyes move on); soft/gradable for conversation turn deadlines. W4 exists in cognition but is not universal.

**Bottom line:** SCAD is **not motor-specific, but it is not yet fully general either**. The tightness ranking — its transferable core — survives the bodyless test intact; the wall taxonomy needs two repairs to travel (split W3 into substrate-floor vs capacity-ceiling; add an endogenous-pacing flag for self-paced work). A clean negative would have killed the theory; what we got instead is a precise diagnosis of where it stretches, which is the same output discipline docs 19/22 used on motor tasks.

---

## §8 Honest scope

- $\tau$ values are order-of-magnitude anchors (central values); *qualitative* results — the ranking, the W3 hybrid verdict, the writing degeneracy — are robust to the exact constants. Quantitative ceilings (concurrency band, $R$ values) depend on hypothesized $\kappa_{\text{eff}}$ ranges and per-thread rates.
- Held-out timelines were consulted only after forward predictions were committed in `scad_applied_cognitive.py` ([FORWARD] lines precede [CHECK] lines there).
- Nothing here claims consciousness. The doc locates where each skill can exist in parameter space and what gates it — the same structural register as docs 20/21.
