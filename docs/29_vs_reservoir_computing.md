# SCAD vs. Reservoir Computing — a meta-analysis and positioning
### Is the theory "just reservoir computers"? No — but it shares their family tree, and here is exactly where the two diverge.

*Companion to docs 20 (SCAD), 21 (SCAD+/NSN), 07 (scaling failure of flat nets) and 11 (prior work). This doc exists because a reviewer will ask: "isn't NSN just an echo state network with self-talk?" The answer below is written to survive that question honestly — including the concessions.*

---

## 0. One-line verdict

**SCAD/NSN is not reservoir computing, but it descends from the same insight**: computation lives in dynamics, and learning can be cheap and local. They diverge on five load-bearing points; three of them are things SCAD+ (doc 21 §3) already lists as structural requirements that flat networks — *including reservoirs* — lack by construction.

---

## 1. Side-by-side comparison

| Dimension | Reservoir Computing (Jaeger/Maass lineage) | SCAD / SCAD+ / NSN |
|:---|:---|:---|
| **Core object** | Fixed random recurrent map; state trajectory `x(t)` used as features for a trained readout | Goal-seeking allocation manifold $\arg\max_p F_{complete}(p)$, with self-map fixed point $M^*$ (Theorem I) |
| **What learns** | Only the readout; reservoir never adapts | Plasticity inside the loop — path-gated eligibility traces ($M_i \leftarrow \beta M_{i-1} - \kappa M_i$, N3/N6); learning reshapes the substrate, not just a head on top |
| **Timescale theory** | Echo state property / spectral-radius conditions; fading memory is an *assumed* contract with the data | $\alpha = \tau_{env}/\tau_{loop}$ as derived budget with hard threshold ($\alpha<1$ ⇒ channel closes, W1) and proven scale invariance (U3.1, $k^n$ cancellation); no nesting theorem exists for RC |
| **Conditioning** | Not formalized; spectral radius proxies stability only | $\kappa_{crit}(\alpha,\varepsilon)$ as the second wall; $R(\alpha,\kappa)$ unifies both into one sustainable information rate (doc 21) — this is SCAD+'s actual contribution relative to RC |
| **Body / evaluation** | Readout trained offline against labeled targets; no environment with independent dynamics in the loop | Gap floor $G^*>0$: retrospective eval against a body whose dynamics the controller cannot determine ⇒ $\rho_{env}>0$ and the generativity term of $R$. RC structurally has gap = 0 (doc 21 §3) |
| **Scaling** | No theory; depth/size is engineering | Scale invariance + two walls (U3′), finite critical depth under variable ratio — a falsifiable nesting claim RC cannot make |

---

## 2. Where they genuinely overlap (concessions, stated first)

1. **Both separate dynamics from learning.** Jaeger's move ("the reservoir is fixed; only the readout trains") and N6/path-gated plasticity are the same move — SCAD internalizes plasticity into the substrate with interference bounded by tag overlap.
2. **Echo state property ≈ a weaker W1.** Fading memory (contraction of the map) is essentially "the system must complete enough cycles before inputs matter." SCAD's W1 is the sharp, quantified version: RC *assumes* memory decay; SCAD *derives* when the channel closes from $\tau_{env}/\tau_{loop}$.
3. **Rich stochastic substrate.** The lattice + single tunneling sample (P5) plays the role of the random recurrent topology: high-dimensional exploration with cheap scoring. Both exploit complex dynamics, simple evaluation.
4. **Both are dynamical-systems-first**, not feedforward — fixed points, basins and stability are native concepts in both.

---

## 3. Where SCAD is strictly stronger (the discriminating claims)

| # | Claim RC cannot make | Corpus anchor |
|:---:|:---|:---|
| **D1** | *Scale invariance.* RC has zero results about composition across scales; U3/U3′ + doc 17 simulations are the direct counterpoint ("flat stacks add capacity, not scope" — a reservoir is one flat stack) | docs 07/17/20 |
| **D2** | *Self-model.* Theorem I (unique stable $M^*$, nonempty basin) has no RC analogue; RC systems have state trajectories but no persistent internal model of themselves | docs 03 §4, formal/theorems_I_III_proofs.md |
| **D3** | *Informative evaluation.* RC readouts are trained against ground truth offline — there is no retrospective eval against an independent body, so the $\Delta I$ bonus (U5) and requirement (ii) of doc 21 §2 do not exist in RC. Cleanest discriminator: **RC maintains; SCAD grows** | docs 07/21 |
| **D4** | *Cost layer.* No account of operating at interior $\eta^*$ rather than a failure endpoint (Tension theorem) | docs 03 §5, formal/metabolic_plasticity.lean |

---

## 4. Foundational work on the RC side (what to cite when positioning NSN)

- **Foundations:** Jaeger & Haas (2001), "Echo state network"; Maass, Natschläger & Sigtermann — liquid state machines (~2001–02); Jaeger et al. (*Scholarpedia*, 2007), "Echo State Networks and self-organizing criticality." (Wikipedia-only verification pass; full bibliographic check pending — see §6 status.)
- **Biological grounding:** Tanaka et al. (2019), *Neural Networks* review of biological neural networks as reservoirs of computation. This is the paper that most directly overlaps P1 (a neuron as a complete computational unit) and should be engaged, not ignored: it argues neurons *are* effective reservoirs — i.e., RC's strongest version already concedes part of SCAD's premise.
- **Theory:** echo state property results (Yildiz & Jaeger; Grinfeld et al.); fading-memory / universal approximation for RC (Baccani, Scarpellini and collaborators).
- **Closer neighbors to the actual claims** (more relevant than RC itself): predictive coding / JEPA (doc 25), active inference (Friston — self-modeling + body gap is nearly the same program), eligibility-trace learning in RL (Sutton–Barto TD; N3/N6 recast it as path-gated plasticity).

---

## 5. Falsifiable discriminators (runnable with existing code)

1. **Scale-invariance test.** Run the U3′ variable-ratio protocol on an RC system: a reservoir should hit $\alpha<1$ at finite depth while NSN's $k^n$ cancellation survives by construction. If RC shows no scale behavior at all, that is the point — it has no theory of nesting to fail.
2. **Gap test (doc 04 L4/OOD protocol).** Perturb environment "physics" without retraining: RC readouts should memorize trajectories and collapse or degrade non-monotonically; NSN-style eval-against-body should degrade smoothly and monotonically with perturbation size.
3. **Readout-only ablation.** Freeze substrate dynamics, train only the head (the RC regime) vs. allow trace-gated plasticity: compare forgetting curves against N6's 100% vs 30% retention result.

---

## 6. Honest status line

- The comparison table (§1) and concessions (§2) are **analysis of published frameworks** — safe to state as-is.
- The citations in §4 were verified only via a Wikipedia-level search pass in this session; **full bibliographic verification (authors/years/journals) is a designated task before any external use**, per the corpus rule that novelty claims ship with test conditions (README §9).
- Discriminator protocols (§5) are **specified, not yet run** — they reuse doc 17 and doc 04 machinery.

---

## 7. Positioning sentence (for docs/25-style alignment passes)

> Reservoir computing is the correct answer to "can fixed dynamics compute?" SCAD+ answers a different question: "what must be present for nested allocators to keep scaling, and what does a flat stack provably lack?" The two share lineage; they do not share claims. NSN should never cite RC as prior work *for* its nesting or self-model theorems — only as the fixed-dynamics baseline whose failure modes §5 measures.
