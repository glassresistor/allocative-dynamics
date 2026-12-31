# The Cell’s Loop, Told Twice
### Part I — the full biological story of one cell using its microtubules; Part II — a runnable digital twin of the same process

*The same mechanism in two languages: wet biology, then code. Read Part I for what happens in the cell; read Part II to see that it is a precise, executable algorithm — not a metaphor.*

---

# Part I — The biological story: one neuron, one decision

A single neuron is already a complete intelligent unit. It does not need to be wired into a network to think or to hold a model of itself. Here is what it does in one cycle, told from the inside.

*(Stage names below map onto docs/20's canonical five moves: Sample = PROPOSE (Move 2); Apply + Observe = ACT & WATCH (Move 3); Evaluate = SCORE (Move 4); Update + Forget = LEARN & FORGET (Move 5). Move 1, SENSE/Integrate, precedes them.)*

## 1. The body it must negotiate with (the lattice)

Inside the neuron runs a cytoskeleton: a dense, load-bearing lattice of **microtubules** cross-linked into a scaffold that spans the cell body, the dendrites, and the axon. This is not inert packing material. It has its own dynamics — tension, buckling, growth-and-shrinkage (dynamic instability), transport by molecular motors. Call this autonomous behavior $f_{\text{lattice}}$. The key fact for everything that follows:

$$\text{what happens} \;=\; f_{\text{lattice}}(\text{state}) \;+\; g_{\text{neuron}}(\text{intention}),$$

and **$f_{\text{lattice}}$ is not set by $g_{\text{neuron}}$.** The neuron can push on the scaffold, but it cannot rewrite the scaffold’s rules. That independence is what guarantees a **control gap** $G>0$: every attempt to act produces an outcome that was not exactly predicted, because the body has dynamics the controller does not determine.

## 2. Sample — one candidate, not a search

The neuron must do *something*: shift its membrane potential, gate a channel, bias which branch of the cytoskeleton carries the next signal. It does not enumerate options. It **samples** one candidate — in the formal model a quantum (or stochastic) tunneling event that yields a single response, $\texttt{Sample}$, not a Grover-style computation over all of them. One roll, one commitment.

## 3. Apply — the signal rides the lattice

The candidate is committed: a signal propagates along the microtubule scaffold toward its target (an organelle to move, a branch to reinforce, a vesicle to route). As it passes each site $i$, the local environment is perturbed and **MAPs** — microtubule-associated proteins (tau, MAP1B, MAP2) — bind where the signal passed. In computational terms the eligibility level rises on the traversed path:

$$M_i > 0 \quad\text{at each site the signal touched.}$$

The scaffold now carries a structural fingerprint of *the route just taken*.

## 4. The body pushes back (observe)

Because $f_{\text{lattice}}$ is independent, the actual outcome drifts from the intended one: the vesicle undershoots, the branch buckles a little, the potential settles short of target. The neuron **observes** this actual result. It was not exactly what $g_{\text{neuron}}$ asked for — and that mismatch is the raw material of learning.

## 5. Evaluate retrospectively (not predictively)

The neuron does not ask “did I *predict* the label correctly?” It asks **“did what I just *do* produce the outcome I needed?”** The evaluation scores the model $z$ against the *consequence of its own action on a body it cannot fully control*:

$$E(z,\text{outcome}) \;=\; -\lvert z - E_{\text{opt}}\rvert^{2}, \qquad G = 1-\lvert\cos(\hat u,\hat v)\rvert,$$

where $\hat u$ is the intended direction and $\hat v$ the actual one. This **retrospective** evaluation is self-referential — the model scores *itself acting* — and that self-reference is what (by Theorem I, `docs/07` §4) yields a stable fixed point: a **self-model**. A predictive loop that scores against an external target has no such self-reference and no persistent self.

## 6. Update — but only where the tag is (locality)

The gap $G$ modulates a weight/conductivity change, **gated by the MAP trace**:

$$w_i \;\leftarrow\; w_i + \eta\, G\, M_i\, \nabla_i G.$$

Only sites with $M_i>0$ — the path that was actually used, within its $\sim\beta/\nu$ lifetime — are eligible to change. This is LTP/LTD in structural form: the outcome’s credit lands on the route taken, and only there. Sites the signal never touched keep their $w_i$.

## 7. Forget — the tag fades (structural decay)

MAPs unbind over time; calcium clears; the trace evolves by

$$M_i \leftarrow \beta M_{i-1} - \nu M_i,$$

so the “recently used” fingerprint **travels forward and decays** (`docs/09`). Forgetting is not an add-on regularizer — it is built into the memory rule. After a while, if the same route is not re-taken, its tag is gone and the path can be relearned.

## 8. The loop closes — and that is the self-model

$$\boxed{\texttt{Sample} \;\to\; \texttt{Apply} \;\to\; \texttt{Observe} \;\to\; \texttt{Evaluate} \;\to\; \texttt{Update}}$$

Run repeatedly, this self-referential loop on a resistant substrate with path memory converges to a stable representation of *this neuron acting on this body*. **That convergence is the Allocative Dynamics**: the continuous answer to “how should I allocate my resources given what I am, what I’ve done, and what happened?” A single neuron already runs all of it. Nesting many such neurons scales its *scope* without degrading its *quality* — $\alpha_n=\alpha_0$ (`docs/07` §2) — because each level is the same unit, already intelligent.

---

# Part II — The digital twin: the same process as an executable algorithm

The point of this section is to show that Part I is not a story *about* a mechanism; it **is** a mechanism, and it runs. `digital_maps.py` implements the loop 1:1 in pure Python (stdlib + PIL, no numpy). Every biological step above has a named line of code.

## The mapping

| Biological event (Part I) | Digital operation (`digital_maps.py`) | Parameter |
|:---|:---|:---|
| Lattice with independent dynamics | 1-D chain of $N$ sites; the “body may slip short” injects $f_{\text{lattice}}$ independence | `slip_p` |
| Sample one candidate | pick realized reach `actual` (stochastic, can undershoot `goal`) | — |
| Apply: MAPs bind on the traversed path | `seed_path(M, actual)` deposits a smooth bump on $[0..\text{actual}]$ | `AMPLITUDE` |
| Evaluate retrospectively | $G = 1 - \text{actual}/\text{goal}$ (scored vs. what happened) | — |
| Update, gated & local | `w[i] += ETA*G*M[i]` **only if** `M[i] > M_THRESH` | `ETA`, `M_THRESH` |
| Forget: trace travels + decays | `propagate(M)`: $M_i\leftarrow\beta M_{i-1}-\nu M_i$ (clip ≥ 0) | `BETA`, `KAPPA` |

## The core, verbatim

```python
def propagate(M):            # the traveling trace: advection + decay
    out = [0.0]*len(M)
    for i in range(len(M)):
        left = M[i-1] if i > 0 else 0.0
        out[i] = max(0.0, BETA*left - KAPPA*M[i])   # beta*M_{i-1} - kappa*M_i
    return out

def run_cycle(w, M, goal, slip_p=0.35):
    intended = goal                                    # 2. SAMPLE (intention)
    actual   = goal if rng.random() > slip_p else int(goal*rng.uniform(0.45, 0.9))  # body slips short
    seed_path(M, actual)                               # 3. APPLY: MAPs bind on the used path
    G = max(0.0, 1.0 - actual/intended)                # 4/5. OBSERVE + EVALUATE (retrospective gap)
    for i in range(len(M)):                            # 6. UPDATE: gated & local
        if M[i] > M_THRESH:
            w[i] += ETA * G * M[i]
    frames = [list(M)]                                 # 7. FORGET: trace travels + decays
    for _ in range(WAVE_STEPS):
        M = propagate(M); frames.append(list(M))
    return w, M, G, intended, actual, frames
```

## What the run shows (verified outputs)

Run `.pdfvenv/bin/python digital_maps.py`. Two things become visible that prose alone cannot make you *see*:

**(A) The trace is a wave.** One seeded bump under `propagate`:

```
t=0  peak@ 3   mass=2.00 |.+##                    |
t=4  peak@ 7   mass=0.24 |       +                |
t=8  peak@11   mass=0.06 |           .            |
```

The “just used” tag travels forward (peak $3\to12$) and fades (mass $2.0\to\sim0$) — the eligibility window of `docs/09`, executed.

**(B) Learning is local.** After 40 cycles toward `goal=20`:

```
site :   0        5       10       15       20       23
w    :   0.00     0.00     0.94     0.41     0.02     0.00
-> weight on used path [0..20] = 6.84 ; beyond goal [21..23] = 0.02
```

The learned conductivity rises **only** on the path that was actually traversed and is essentially zero beyond the goal — locality, not a global gradient sweep. Retargeting to `goal=10` opens a fresh trace on the new path while the old tag has already faded: path dependence plus structural forgetting.

The run writes `digital_maps_trace.png`: top panel = the traveling wave across substeps; bottom panel = the localized learned weights as bars.

## What the digital twin does — and does not — claim

- **It makes three structural claims visible:** (1) the trace is a *traveling, decaying* eligibility signal; (2) learning is *local* because the update is gated by that signal; (3) evaluation is *retrospective*, scored against the body’s actual response, not a label. These are exactly the three absences in current NNs (`docs/08` §4–5).
- **It is a role-assignment model, not a mechanism.** The sites are not microtubules; `slip_p` is not calcium. The claim is that the *structure* (independent dynamics + path-gated local update + retrospective evaluation) is what produces the behavior — and that this structure is implementable, testable, and currently missing from flat networks.
- **It bounds an implementation.** Like the particle-brain D1/D2 results (`docs/03`), a crude instantiation bounds *this* model; it does not settle the biology. The honest status: the twin reproduces the *qualitative* signatures (traveling trace, locality, gap floor) that motivate the theory, and is a substrate on which the lattice-layer test protocol (`docs/04`) can be run.

**The one-sentence version:** *a cell is intelligent because it runs a retrospective, path-gated learning loop on a body that pushes back; that loop is an algorithm, and once you write it down you can see — and test — exactly which of its three ingredients a neural network is missing.*
