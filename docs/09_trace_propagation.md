# The Traveling Trace: What $\beta M_{i-1}$ Actually Does
### Why the eligibility trace is a *wave* that moves and fades — not a static highlight — and why that is what makes learning local

*The one mechanism on the poster, unpacked. Companion to `docs/08` (the full substrate/memory/loop thread) and demonstrated runnably in `digital_maps.py`.*

---

## 0. The question, answered in one line

**When we say “$\beta M_{i-1}$ travels forward on the lattice,” we mean that the memory of *which pathway was just used* is itself a dynamic process: a pulse of MAP concentration that advects one step per substep in the direction the signal went, while it decays — so credit from an outcome lands only on the route that was actually traversed, and nowhere else.**

It is not a highlight painted onto the path. It is a *wave* that sweeps along it and then fades.

---

## 1. What happens when a candidate is applied

The retrospective loop reaches its **Apply** step: a sampled candidate is committed to the body (the microtubule lattice), and a signal moves through it. As the signal passes each site $i$, MAPs bind locally, so the eligibility level rises there:

$$M_i > 0 \quad\text{at every site the signal touched.}$$

This is the *instantaneous* trace — a bump of “just used” sitting on the traversed path. If that were all, learning could already be local. But the trace does not stay put.

---

## 2. The propagation rule: advection plus decay

On the next step the trace evolves by

$$\boxed{M_i \;\leftarrow\; \beta\, M_{i-1} \;-\; \kappa\, M_i}$$

applied **simultaneously** to every site (a discrete advection–dissipation step). Read the two terms separately:

| Term | Meaning | Effect |
|:---|:---|:---|
| $\beta\, M_{i-1}$ | the level at the *previous* (upstream) site is copied, scaled by $\beta$, into this site | **advects** the bump one step forward, in the direction of travel |
| $-\kappa\, M_i$ | a fraction $\kappa$ of whatever is here leaks away | **decays** the bump wherever it sits (structural forgetting) |

The first term is what makes it *travel*; the second is what makes it *fade*. The ratio $\beta/\kappa$ sets the memory timescale — how long a “recently used” tag survives before it is gone. This is the structural analog of the LTP/LTD window in a real synapse.

### Why the peak moves exactly one site per substep

Look for a stationary spatial profile $M_i = r^i$ of the update operator. Substituting gives

$$r^{i} = \beta\, r^{i-1} - \kappa\, r^{i} \;\Rightarrow\; 1 = \tfrac{\beta}{r} - \kappa \;\Rightarrow\; \boxed{r = \tfrac{\beta}{1+\kappa}.}$$

For $\beta<1,\,\kappa>0$ we have $r<1$: the profile decays to the right, and each time step shifts it one index forward while scaling it down. That is precisely a **damped rightward-traveling pulse**.

### Verified numerically (this is not hand-waving)

Run `digital_maps.py`; section (A) seeds one bump at site 3 and lets the rule run. The peak site over substeps is

```
t=0  peak@ 3   mass=2.00
t=1  peak@ 4   mass=0.94
t=2  peak@ 5   mass=0.49
...  t=8  peak@11  mass=0.06
```

The tag **travels** (peak $3\to12$) and **fades** (mass $2.0\to\sim0$). The traveling wave on the poster is this, drawn.

---

## 3. Why a *traveling* trace is what makes learning local

The weight update is **gated by the trace**:

$$w_i \;\leftarrow\; w_i + \eta\, G\, M_i\, \nabla_i G,$$

where $G$ is the retrospective gap (intention vs. actual outcome). The gate $M_i$ does the work:

- **Only sites with $M_i>0$ update.** That is only the path the wave has recently passed through.
- **Sites off the path have $M_i\approx0$ and do not move**, no matter how large their gradient would be.

So when the outcome is evaluated, credit (or blame) is delivered *to the route that was actually used* — and the traveling nature of the trace means “used” has a **temporal extent**: it covers the path as it was traversed over the last $\sim\beta/\kappa$ window, not just a single frozen snapshot. This is exactly the eligibility-trace mechanism that biological Hebbian/LTP learning uses to bind “what I did” to “what happened.”

**The three properties, restated:** (1) *locality* — only used sites change; (2) *path memory* — the wave encodes the direction and extent of travel; (3) *built-in forgetting* — $-\kappa M_i$ fades the tag without any external regularizer.

---

## 4. The biological analog, precisely scoped

In a real neuron this is not metaphor: calcium influx at an activated site → CaMKII activation → recruitment of MAPs (tau, MAP1B) → local microtubule stabilization. A calcium signal propagates down the dendrite as a wave; wherever it passes, the cytoskeleton is tagged “recently used.” Later, when the cell scores whether the action produced the needed outcome, only those tagged sites are eligible for strengthening or weakening (LTP/LTD). The $\beta/\kappa$ ratio is the analog of how long a tag lasts before it fades.

The theory’s claim is **structural, not mechanistic**: MAPs need not *be* eligibility traces in a computational sense; they play the *structural role* of one — local, propagating, decaying memory of recent use. (See `docs/08` §2.4.)

---

## 5. What neural networks have instead (the structural absence)

| | Traveling trace (cell) | Backprop (NN) |
|:---|:---|:---|
| **Update scope** | Local: gated by $M_i>0$ (used path only) | Global: every weight with nonzero gradient |
| **Path memory** | Yes: the wave encodes route + direction taken | No: the forward pass is a function; no route record |
| **Temporal extent of credit** | $\sim\beta/\kappa$ window (the trace’s lifetime) | Instantaneous at the backprop step; no persistent “recently used” tag |
| **Forgetting** | Structural: $-\kappa M_i$ in the rule | External: weight decay / dropout / scheduled pruning |

Because a forward pass leaves **no record of which route produced the output**, two inputs that reach the same output by different routes leave identical (empty) traces. The latent carries *what you see*, not *where you’ve been*. That is the precise structural absence that makes the self-map fixed point (Theorem I, `docs/07` §4) unreachable in a flat network: there is no persistent, path-dependent structure for it to converge toward.

---

## 6. The runnable demonstration

`digital_maps.py` implements this exact rule and prints the wave. Run it:

```bash
.pdfvenv/bin/python digital_maps.py
```

- **Section (A)** — one cycle of $M_i\leftarrow\beta M_{i-1}-\kappa M_i$: the tag travels and fades.
- **Section (B)** — 40 cycles toward a goal: the learned weight $w_i$ rises *only* on the used path (locality), then retargeting opens a fresh trace on the new path while the old tag has already faded (path dependence + forgetting).
- It writes `digital_maps_trace.png` (the wave + the localized learned weights).

The full biological story and the complete digital twin are in **`docs/10_biological_story_and_digital_version.md`**.
