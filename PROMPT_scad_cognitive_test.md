# PROMPT — Apply SCAD blindly to COGNITIVE (non-motor) skills; test whether the theory is general or motor-specific

> Paste this whole file to the next agent (or follow it yourself). It is self-contained: no prior
> conversation context needed. The repo already contains the corpus it references, but every load-bearing
> definition you must use is restated inline below so you can execute without reading anything else.

---

## 0. Mission (read this first — it sets everything)

SCAD has so far been applied **blindly and forward** to *motor* skills: catching a ball (doc 18),
walking/balance (doc 19), and eating + whale swim/breathe + bow-and-arrow (doc 22, code in
`formal/scad_applied_three.py`). In every case the same machinery produced a **tightness ranking**
and a **wall taxonomy**, and the forward predictions bracketed reality.

Your job is to run that *exact same blind treatment* on **cognitive (non-motor) skills** — the two the
user named are **learning to read** and **juggling multiple concurrent conversations** — and to answer,
honestly, one question:

> **Does the tightness ranking and the W3/W4 wall taxonomy hold when there is no external body to control?**
> If yes → SCAD is a *general* theory of skill acquisition. If a specific wall (especially W3) breaks or
> has to be reinterpreted → SCAD is *motor-specific*, and that breakage **is** the result. A clean negative
> is as valuable as a positive.

This is the strongest available test of SCAD's scope. Do not tune anything to make it pass. Be willing
to be wrong, and diagnose exactly where.

---

## 1. The framework you must apply (restated inline — do not need to open other docs)

### The walls
Every task is read as gated by up to four walls:

| Wall | Meaning | Fails when | Trainable? |
|:---|:---|:---|:---:|
| **W1 loop-stops** | budget $\alpha=\tau_{\text{env}}/\tau_{\text{loop}}>1$ — you must finish ≥1 integrate–sample–evaluate cycle before the event changes | $\alpha<1$: zero completed cycles → frozen → channel closes | no (set by timescales) |
| **W2 quality** | conditioning $\kappa_{\text{eff}}<\kappa_{\text{crit}}(\alpha,\varepsilon)$ — the controller must converge within that budget | $\kappa$ too high to converge in time | **yes** (practice lowers $\kappa$) |
| **W3 plant** | the *plant* can execute the action ($E>E_{\min}$). “Plant” = control-theory term for the physical system being controlled, vs. the controller | hardware not yet capable → developmental floor | **no — must grow** |
| **W4 timing-gate** | a discrete all-or-nothing decision with a hard deadline (e.g. swallow: airway must close before the bolus passes) | mistimed = failure (aspiration, dropped ball, missed word) | partially (sharpens the gate) |

### The two formulas (use exactly these)
```
q          = eps_floor ** (1.0/alpha)
kappa_crit = (1.0 + q) / (1.0 - q)          # with eps_floor = 0.10
```
and the SCAD+ sustainable information rate $R(\alpha,\kappa)$ in nats/cycle, which **hard-closes to 0 below
$\alpha=1$**. The working implementation is `formal/scad_applied_three.py` — copy its `info_rate()`
function verbatim so your numbers are on the same scale as docs 18/19/22. (If you cannot open it, use the
same structure: $R$ increases in $\alpha$, decreases in $\kappa$, and is 0 for $\alpha<1$.)

### The tightness ranking (the transferable core you are testing)
> **The faster the event, the tighter the wall, the lower the sustainable rate $R$, the less online rescue,
> the more the task must be pure prediction, and the slower it is to learn online.**

For motor tasks this produced a clean monotone order (fastest → slowest to learn):
bow-arrow ($\alpha{=}1.25$) < balance ($2.0$) < swallow-gate ($3.0$) < whale-breathe / catching ($15$).
**Your test: does this ordering principle survive for cognitive skills?**

---

## 2. The method (blind forward-prediction discipline — non-negotiable)

This is the same discipline as docs 19/22. Violating it voids the result:

1. **Pick your physiological/cognitive anchors FIRST** and write them down as assumptions. They must be
   *independent, order-of-magnitude* facts (e.g. “a saccade/fixation is ~200–250 ms,” “an attentional
   context-switch costs ~200–500 ms of re-orientation,” “working-memory span ~4±1 chunks”). They must **not**
   be reverse-engineered from the skill's known learning timeline.
2. **Predict forward from assumptions only.** Compute $\alpha$, $\kappa_{\text{crit}}$, $R$ for each task's
   *fast loop*; identify the binding wall (W1/W2/W3/W4); state what gates the skill and in what order sub-skills
   come online.
3. **Hold out the real learning/development timeline as a post-hoc TEST at the very end.** Only after you have
   committed your forward prediction do you look up “when does a human actually learn to read / when can an adult
   sustain N concurrent conversations” and check whether your order and timing bracket it.
4. **Be willing to be wrong.** Where a prediction misses, the miss is the *informative output*: it names a missing
   parameter or a missing wall type. Do not quietly adjust constants to force agreement.
5. **Label every assumption** (central value, order-of-magnitude anchor, or hypothesis). Separate what is robust
   to the exact constants from what is not.

---

## 3. The crux — the one question that decides general-vs-motor

For motor skills the controller (brain) and the plant (body) are **separate**, so W3 = external hardware
(muscles, bones, teeth, grip) that must *grow* and cannot be practiced under.

**Cognitive skills have no external body. So what is the plant?** You must explicitly resolve this — it is the
entire point of the test. There are two candidate readings, and you must determine which holds (or argue a third):

- **(A) W3 survives as *neural-substrate maturation*.** The “plant” becomes the relevant circuitry itself:
  myelination, prefrontal/executive development, working-memory capacity, phonological/visual-stream maturation.
  Under this reading W3 still sets an **absolute developmental floor that training cannot remove** (e.g. you cannot
  read before the phonological + visual-word system matures; you cannot juggle $N$ conversations before executive/
  switching capacity matures). *Test: does it actually set a hard, un-practicable floor, like muscles do?*
- **(B) W3 is motor-specific and vanishes for cognition.** Cognitive skills are purely W1/W2 (+ maybe W4), and the
  “plant must grow” wall was an artifact of body-dependent control. *If this holds, that is a clean, important
  negative result: SCAD's W3 is a feature of embodied skills, not a general one.*

State your verdict plainly (A, B, or a specific hybrid) and give the evidence from your forward predictions.
**Also test whether W4 maps onto cognition.** Candidate cognitive timing-gates: the reading *fixation* (you must
commit to what a word is before the eyes move on — discrete, hard deadline); the *response/turn deadline* in a
conversation; the *attentional switch* that must complete before the next demand arrives. If W4 maps cleanly,
that supports generality; if cognitive “gates” are actually soft (gradable) rather than all-or-nothing, note it.

---

## 4. The tasks

Do these two (the user named them). For each: identify the **fast loop**, its $\tau_{\text{loop}}$ and
$\tau_{\text{env}}$, compute $\alpha / \kappa_{\text{crit}} / R$, name the binding wall(s), and predict forward.

### T1 — Learning to read (primary)
- Fast loop: letter/word recognition within a fixation (~tens–200 ms). This is the tight loop.
- Known structure to exploit (predict it, don't assume the answer): reading has a **phase transition** from slow,
  effortful *decoding* (pure prediction, high $\kappa$) to fast, automatic *fluent recognition* ($\kappa$ collapses
  with practice — a textbook W2 that is trainable). Ask: does SCAD's “practice lowers $\kappa$, tighter $\alpha$
  → less online rescue” capture the decoding→fluency transition? What is $\alpha$ for the fixation loop, and is it
  tight enough to make early reading *pure prediction* (you must commit per-word before moving on)?
- W3 question: is there a neural-substrate floor (phonological + visual-word-form system) that sets an absolute
  developmental age below which no amount of practice works? Predict the order: phonemic awareness → decoding →
  fluency, and check against held-out reality.

### T2 — Juggling multiple concurrent conversations (primary)
- Fast loop: the *attentional switch / context re-orientation* between conversations. $\tau_{\text{env}}$ = how fast
  demands arrive across channels; $\tau_{\text{loop}}$ = cost to disengage, re-orient, and re-establish context.
- This is a **W1-dominated** task: the tighter the demand rate (faster incoming turns), the closer $\alpha$ gets to 1
  and the faster the channel closes. Ask: at what conversation *rate* does $\alpha<1$ (you literally cannot keep up
  — the “channel closes” regime)? Predict a **max sustainable concurrency/rate** and check it against held-out reality
  (how many threads can a human actually sustain before performance collapses).
- W3 question: is there an executive/working-memory *capacity floor* (a “plant”) that caps how many contexts you can
  hold regardless of practice? If yes → W3-as-neural-substrate (reading A). If the limit is purely $\kappa$/
  convergence (W2) or pure budget (W1) with no hard capacity floor → evidence for reading B.

### T3 — Optional, for structural diversity (recommended)
Doc 22 used three *structurally different* motor tasks so SCAD couldn't pattern-match. Do the same: add a **slow,
deliberative** cognitive task to bracket the ranking at the slow end — e.g. **chess / strategic planning** or
**writing an argument** (low event rate, large $\alpha$, W2-dominated, minimal W1 pressure). This gives you a
fast (reading) / medium (juggling) / slow (planning) spread to test whether the tightness ranking is truly monotone
across cognition. If you add it, treat it with the same discipline.

---

## 5. Required outputs (definition of done)

1. **A real, runnable model:** `formal/scad_applied_cognitive.py`
   - Deterministic; runs with `python3 formal/scad_applied_cognitive.py`; no network; matplotlib optional.
   - Reuse the exact `kappa_crit()` and `info_rate()` from `formal/scad_applied_three.py` (same scale).
   - Writes `scad_applied_cognitive.png`, `scad_applied_cognitive.json`, `scad_applied_cognitive.md` next to it.
   - Prints each task's $\alpha / \kappa_{\text{crit}} / R$, the binding wall, the forward prediction, and a
     `[FORWARD]` vs held-out `[CHECK]` line per claim. Include at least as many explicit forward-prediction checks
     as doc 22 (which had 5).
2. **A new document:** `docs/24_scad_applied_cognitive.md`, mirroring the structure of doc 22:
   - §0 wall recap + a one-line pointer to the W3 “plant” definition (doc 20 §3) *and* your A/B verdict on what
     “plant” means for cognition.
   - §1 the **cognitive tightness ranking** table ($\alpha$, $\kappa_{\text{crit}}$, $R$ per task, alongside the motor
     values from doc 22 so the reader sees whether cognitive tasks slot into the same monotone order).
   - One section per task (T1 reading, T2 juggling, T3 optional) with: structure, wall table, forward predictions,
     held-out reality check.
   - **“Where SCAD is wrong”** — the informative part. Name every missing parameter or mis-named wall this exposes
     (doc 22 found: precociality magnitude, discrete-vs-continuous gate, learning-rate≠tracking-rate).
   - **Falsifiable predictions** — measurements, not reinterpretations.
   - **Honest scope** — order-of-magnitude anchors; what is robust to constants vs. not; no consciousness claims.
3. **An explicit verdict section** answering the mission question directly:
   - Does the tightness ranking hold for cognition? (yes / partial / no, with the table as evidence)
   - W3: reading A (neural-substrate floor) or B (motor-specific)? State it plainly.
   - W4: does a cognitive timing-gate exist and is it all-or-nothing?
   - **Bottom line:** is SCAD a general theory of skill acquisition, or motor-specific? One paragraph, no hedging
     beyond what the evidence supports.
4. **Commit** the new files (`formal/scad_applied_cognitive.py`, outputs, `docs/24_scad_applied_cognitive.md`) with a
   message following the repo's style (short imperative subject + body listing forward checks and the verdict).

---

## 6. Discipline / honesty rules (repeat of what matters)
- **Forward only.** Anchors chosen before looking at timelines; timelines are a held-out test, never an input.
- **Be willing to be wrong.** A miss that names a missing parameter/wall is a *success* of the method. Do not fit.
- **Order-of-magnitude anchors**, labeled. Separate robust-qualitative from constant-dependent-quantitative.
- **Same scale as docs 18/19/22** (reuse `info_rate`), so your $R$ values are directly comparable to the motor ranking.
- **No consciousness claims.** You are locating where each skill can exist in parameter space and what gates it —
  the same structural register as SCAD (doc 20 §6).
- **Keep the repo clean:** no stray build artifacts; follow `.gitignore`.

---

## 7. Pointers (only if you want more context than this file gives)
- `docs/20_scad_theory.md` — canonical SCAD synthesis; wall taxonomy + “plant” definition in §3.
- `docs/21_scad_plus_neural.md` — SCAD+ (the $R(\alpha,\kappa)$ rate and the tightness-ranking logic).
- `docs/22_scad_applied_three_tasks.md` — the motor blind-application this mirrors; copy its structure.
- `formal/scad_applied_three.py` — the runnable template; reuse its two functions verbatim.
- `docs/18_visual_catching_model.md`, `docs/19_walking_model.md` — the earlier forward-prediction examples.
