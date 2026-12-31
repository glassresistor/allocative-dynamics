# The Canonical Cycle, Walked Through Once
### Folded into docs/20 §1 — retained for the stage-merge decisions and meta-notes

*Status: **folded into docs/20 §1** (the five moves now live there) — retained here for the stage-merge decisions (Apply+Observe→ACT & WATCH; Update+Forget→LEARN & FORGET), the notation fix applied to docs 10 ($M$ → $z$ in the score equation), and the meta-notes on what this writing experiment tests.*

---

## Why a new walkthrough exists (draft rationale)

The corpus already explains the loop three times, in three different orders:

| Source | Order given | Stages named |
|:---|:---|:---|
| docs/20 §1 | 𝒰 = Eval ∘ Sample ∘ Integrate | 3 stages (composition reads right-to-left) |
| docs/08 §3.1 | Sample → Apply → Observe → Evaluate → Update | 5 steps, starts with Sample |
| docs/10 Part I | Sample → Apply → Observe → Evaluate → Update (+ Forget) | 6–7 narrative beats |

These are consistent in content but inconsistent as *instructions*: a reader meeting 𝒰 = Eval ∘ Sample ∘ Integrate first will parse the cycle backwards relative to the biological story, and no document states which order is canonical. This draft fixes that with one rule: **𝒰's composition order defines the cycle; everything else hangs off it.**

---

## The five moves of one cycle

One complete run of 𝒰 = Eval ∘ Sample ∘ Integrate takes τ_loop = 2L/v + t_s. It has five moments, in exactly this order:

### Move 1 — SENSE (Integrate)
*A signal crosses the body.*
The unit integrates incoming signals across its cytoskeleton of length L at transport speed v; integration time scales as L/v — **linear in size**, which is the whole reason a neuron can be nested into an organ without washing out. The old type tag for this stage was p_B (classical lattice propagation).

### Move 2 — PROPOSE (Sample)
*One candidate, drawn from noise.*
A single noisy event generates one candidate response — not a search over options, never sustained coherence (P5; quantum tunneling is only one physical realization, any qualifying noise source suffices). Its dwell time t_s is **constant in L**: the part of the loop that does not scale with size. Old tag: p_A.

### Move 3 — ACT & WATCH
*The candidate rides the lattice; the body pushes back.*
The committed signal propagates to its target (organelle, branch, vesicle). The substrate has dynamics the controller cannot override — f_lattice(state) + g_neuron(intention), with f_lattice not set by g_neuron — so the actual outcome always differs from intent. That mismatch is the gap G > 0, and it has a logical floor: the controller is part of what it controls, so no model can close it completely.
*(In docs/10 this beat was split into "Apply" and "Observe"; here they are one move because nothing happens between commitment and observation that the loop could act on.)*

### Move 4 — SCORE (Evaluate)
*Retrospective grading against what happened.*
The system does not ask "did I predict correctly?" It asks **"did what I just do produce the outcome I needed?"** The score E is graded locally concave (P4), and scoring against outcomes rather than predictions carries a strict information bonus in correlated environments: ΔI = ½ ln(1 + ρ²·SNR) > 0. This self-referential grading — the model scores *itself acting* — is what makes Theorem I's fixed point z* possible at all; a predictive loop has no such object.

### Move 5 — LEARN & FORGET (Update, gated by trace)
*Credit lands only where the path was.*
The gap modulates a local update w_i ← w_i + η·G·M_i·∇_i G, but **only at sites carrying the eligibility trace** M_i. The trace itself is memory of recent use: it propagates forward and decays as M_i ← β·M_{i-1} − ν·M_i. Locality (update only where tagged) prevents interference; decay (tags fade if not re-taken) makes forgetting structural, not a bolted-on regularizer. Together these are N3/N6 — verified in simulation at mechanism level only.

**The loop closes here and restarts.** Run repeatedly on a resistant substrate with path memory, the self-description converges to z* — a *settled configuration*, emphatically not an optimum (docs/20 §3 note). That convergence is what we mean by "the cell has a self."

---

## What the five moves are NOT: two clocks and one dial

The cycle above only exists inside conditions. Three standing facts gate it, and none of them is a stage:

1. **Clock 1 — the budget α.** α = τ_env/τ_loop counts how many full sense→propose→score cycles fit before the environment changes meaningfully. The loop requires α > 1 (postulate P4; one external data point in its favor, docs/36). Below 1: frozen while the target drifts — nothing to track. This is wall **W1**.
2. **Clock 2 — self-similar timescales (P3).** Each nesting level sees an environment k× slower than the level below, exactly matching its own loop-time growth. *Given* P3, the k^n factors cancel and α_n = α_0 at every scale (Lean-verified algebra). Whether biology satisfies P3 is **the designated open measurement** — zero direct τ_env/τ_loop measurements exist anywhere yet.
3. **Dial — conditioning κ.** Even with a healthy budget, convergence quality depends on how badly errors amplify: practice lowers κ_eff; past κ_crit(α₀, ε_floor) adaptation time blows up before any wall does (wall W2). This is where skill lives.

Two more walls sit outside the cycle entirely: **W3 plant** (the body must be able to execute at all — a developmental floor training cannot remove) and **W4 timing-gate** (all-or-nothing decisions with hard deadlines; practice sharpens, never removes discreteness).

---

## Nesting in one paragraph

A neuron (~10 µm) already completes all five moves on its own scaffold (P1 — established prior from dendritic computation). Organs are those units coordinated by the same operator at a larger L. Because Move 1 scales linearly in L while diffusion costs scale quadratically, the composite loop removes the ~10⁴ diffusion wall; and because α is invariant across levels *given* P3 (Clock 2 above), nesting composes scope without degrading quality — up to the finite critical depth where ratios drift or κ grows past its threshold (docs/17). Nesting never created intelligence; it composed units that already had it.

---

## Notation compliance notes for this draft

- Uses z* for the settled self-state and M_i exclusively for trace mass, per docs/42. **Flag:** docs/10 Part I §5 currently writes E(M, outcome) = −|M − E_opt|² using M where current notation requires z — a live symbol-collision bug in an otherwise excellent document; candidate fix: E(z, outcome).
- p_B/p_A/p_C appear here only as retired type tags with their stage mapping (Sense=p_B, Propose=p_A), never as optimization coordinates. Passive diffusion (p_C) is deliberately absent from the five moves: it is the background floor the loop avoids by using Moves 1–2 instead of waiting on L²/2D — worth stating explicitly somewhere in doc 20 §1's table caption.
- "Apply" and "Observe" are merged into Move 3; "Update" and "Forget" are merged into Move 5. If the corpus later needs them separate, split along that seam rather than inventing a new order.

## What this experiment is testing (meta)

1. **One canonical order beats three coexisting ones** — does a reader who meets Moves 1–5 first have any trouble with docs/08's or docs/20's phrasing afterward?
2. **Stage names as verbs** (Sense / Propose / Act & Watch / Score / Learn & Forget) vs the current nouns — do the verbs make the composition direction obvious without a math note?
3. **Conditions separated from stages** ("what happens each cycle" vs "two clocks and one dial") — does keeping α, P3, κ out of the step list reduce the premise/stage confusion that currently forces doc 20 to interleave warnings into its operator description?

If all three land, this becomes §1.5 of doc 20; if not, salvage the merge decisions (Apply+Observe, Update+Forget) and the notation fix for docs/10 regardless.
