# N1 & N2 Re-Test on the Clean Mechanism Substrate
### The lattice/MAP twin, extended with a goal-level self-model — run against the pre-registered beacon / trace / tug-of-war protocol

*Companion to docs 03 (hypotheses) and 04 (test protocol). Code: `n1n2_retest.py` → `n1n2_retest.png`. Reproduce: `python3 n1n2_retest.py`.*

> **Honest scope.** This is a minimal controlled model of the mechanism — a 2-D lattice agent with path-gated eligibility traces, learned weights, a persistent goal-level self-model, and autonomous body drift. It is **not** biology and not the full particle-brain substrate. Passing here means the clean mechanism **can produce** the signatures the theory predicts and lets us locate the threshold behavior doc 04 pre-registered for. It does not by itself establish the biological claim.

## What was built on the substrate
- **Persistent goal-level self-model** $S$: a plan field over the lattice, maintained across steps and refreshed retrospectively; its peak defines the intended direction $d_S$. The motor is biased toward $d_S$ (weight $B_{self}$) — this is the *global persistent intent* the Beacon test looks for.
- **Reactive baseline**: identical substrate with $B_{self}=0$ (only noisy local goal-sense + noise). The **only** difference between the two agents is the persistent self-model.
- **Autonomous drift**: each step adds body motion the controller cannot set — this is what makes the intention–execution gap irreducible (N1).

## Results — 6/6 acceptance criteria met
| # | Test | Criterion | Result | Verdict |
|---|------|-----------|--------|---------|
| N1 | Gap floor | $G^*>0$, irreducible as authority→max | $G^*=0.371$; gap $0.65\!\to\!0.51$ then plateaus | PASS |
| A  | Beacon | sustained goal alignment $>0.85$ under noise, self>reactive | self $0.976$ vs reactive $0.227$ | PASS |
| C  | Tug-of-war | $T_{recal}$(self) $< T_{recal}$(reactive) | self $1$ vs reactive $104$ steps | PASS |
| D1 | Persistence dose-response | disruption monotonically degrades persistence | mid-align $0.98,0.57,0.26,0.14,-0.04$ | PASS |
| B  | Trace | $W_{final}(A)\neq W_{final}(B)$ | normalized field diff $0.976$ | PASS |
| A2 | Goal-level precondition | alignment disruptable, activity not | align drop $-1.22$ vs activity $-0.13$ | PASS |
## Interpretation against the pre-registered rule (doc 04)
The rule: *if A/B/C pass where the current substrate fails, the amplification claim moves from "falsified here" to "threshold located."* Here A (Beacon), B (Trace), and C (Tug-of-war) all pass on the clean substrate with a goal-level self-model, while D1 confirms persistence depends on that self-model and A2 confirms alignment is measurable apart from activity. **Status: threshold located, in a minimal model.**

**What this does NOT show.** It is a designed mechanism demonstrating sufficiency (a goal-level self-model *can* generate these signatures), not necessity, and not biology. The particle-brain's original D1/D2/A2 failure remains the empirical anchor that motivated building this; closing that gap in the *noisy large substrate* — not just the clean twin — is the remaining step before any biological claim.

## Reproduction
`python3 n1n2_retest.py` prints the 6 verdicts and writes `n1n2_retest.png` (six panels: N1 plateau, Beacon, Tug-of-war, D1 dose-response, Trace heatmaps, A2). Deterministic (`default_rng(42)`); single PRNG stream.
