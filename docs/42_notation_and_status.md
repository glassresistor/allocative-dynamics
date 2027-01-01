# Notation & Status — symbols in plain language, statuses in one ledger

**Why this document exists.** The corpus accumulated symbols and identifier families organically (N1–N6, U1–U7, W1–W6, T1–T4, D1–D4…). This page is where every core symbol gets exactly one plain-language meaning — with all three historical collisions resolved ($M\to z$, damping-$\lambda\to\xi$, trace-fade-$\kappa\to\nu$; legacy mapping in §6), the $\rho$ ambiguity settled by notation convention (§1), and claim-status ownership stated once (§4). Every equation in the README's "math in one block" is walked through sentence by sentence (§2). If a symbol appears anywhere in the corpus, its definition lives here or it doesn't exist.

---

## 1. Symbols, one at a time

### $\alpha$ — the loop budget (does the loop have time to run?)

$\alpha = \tau_{\text{env}}/\tau_{\text{loop}}$: **how many complete sense→try→see-what-happened cycles fit inside one meaningful change of the environment.** It is a pure ratio of two times, so it has no units — only size. If $\alpha \ge 1$, at least one full cycle completes before the world changes enough to matter: there is something to track, and tracking can work. If $\alpha < 1$, the unit freezes mid-flight while its target drifts away — this is the *budget wall* (docs/17), and it is why loop speed matters more than raw brain size. Nesting must preserve $\alpha$ across levels ($\alpha_n = \alpha_0$); that preservation, not any extra machinery at depth, is what makes scale-invariant intelligence possible.

### $\beta$ — how far the "just used" tag travels (and how bright it stays)

In the trace rule $M_i \leftarrow \beta M_{i-1} - \nu M_i$, $\beta \in (0,1)$ is **the fraction of a site's tag handed to its downstream neighbor each substep.** High $\beta$: recent activity propagates far and stays bright — long-range coordination, blurrier credit. Low $\beta$: credit stays local — sharp but myopic. One measured fact worth knowing: the wave *peak* advances exactly one site per substep at every coupling level tested (docs/38, +1.000 sites/substep across 32 seeds/cell) — **$\beta$ and $\nu$ set how fast the tag's mass fades, not how fast it moves.** Status: fitted in simulation; never measured independently of it — one of the two constants a skeptic should attack first (README, "Where a skeptic should push first").

### $\nu$ — trace fade rate (the forgetting term of N3)

In $M_i \leftarrow \beta M_{i-1} - \nu M_i$, $\nu \in (0,1)$ is **the per-substep fraction of a site's tag mass that fades away** — structural forgetting, not regularization. With $\beta$ it sets the memory timescale ($\sim\beta/\nu$: how long "recently used" stays true) and the envelope decay of the traveling wave; docs/38 measured that these set *how fast the tag dims*, never *how fast it moves* (peak advances one site per substep regardless). Status: fitted in simulation, never measured independently — a designated skeptic target. Historical note: this was formerly $\kappa$, colliding with conditioning throughout the walls literature; falsification-study code keeps its original `kappa` identifiers because pre-registered result artifacts are keyed on them (§6).

### $M_i$ — eligibility-trace mass on the lattice

The scalar credit at site $i$ in $M_i \leftarrow \beta M_{i-1} - \nu M_i$ — think *a fading highlighter on the pathway you just walked.* It says "something happened here recently; if an outcome arrives, let learning land here." Untouched sites hold exactly zero, which is why memories on disjoint routes cannot interfere with each other (docs/09, `digital_maps.py`). **$M_i$ now carries this letter alone** — the self-model state that used to share it has been renamed $z$ (§1 legacy mapping).

### $z$ — the internal state of the self-model

The vector quantity whose concave evaluation $E(z)$ has a stable fixed point $z^*$ under Theorems I & III (docs/07 §T4) — the system's running representation of itself as it acts on the body. This rename *unifies* notation rather than inventing it: docs/04 and docs/07 already used $z_t$ for the predicted internal state in the JEPA-corollary and NSN-spec discussions; Theorems I & III now use the same letter, so "the self-map's state" has exactly one symbol across the corpus. (Historical note: it was formerly vector $M$, colliding with lattice trace mass $M_i$.)

### Fixed point — the settled configuration the loop returns to

A **fixed point** of a map $\Phi$ is a state $s^*$ with $\Phi(s^*) = s^*$: run the system one more step and nothing changes. It is not a symbol but the central *concept* of Theorems I & III: if the self-model's evaluation $E$ is strictly concave, the self-map has a **unique stable fixed point** — a settled configuration of "me as a persistent thing with needs that can fail" that perturbations get corrected back toward. Uniqueness holds when the adaptation gain is small enough relative to curvature: $\eta < (2-\xi)/\mu_{max}$; the *basin* $V \sim 2^d/|\det J_\Phi|$ measures how many starting states converge into it. N2's claim — that a self-model turns silent error correction into attributed persistence — is precisely the claim that this fixed point exists and carries goal-level content.

### $\eta$ — adaptation gain (how hard one evaluation pulls)

How strongly a single scored outcome moves the system's state per step. Bigger $\eta$: faster learning, but corrections can overshoot — hence the stability ceiling above and the *interior optimum* $\eta^*$: the speed that best balances adapting fast against keeping a stable self (the Tension Theorem). Evolution should select for robustness-weighted speed, not raw speed.

### $\xi$ — damping of the self-map (Theorems I & III)

The per-step *leakage* coefficient — how strongly unrefreshed internal state relaxes toward zero each step. Read off docs/07's Jacobian $J_\Phi = (1-\xi)I - \eta A$: with no input, a fraction $(1-\xi)$ of the state survives; larger $\xi$ means faster forgetting of unrefreshed configuration and a tighter ceiling on allowed gain ($\eta < (2-\xi)/\mu_{max}$). In docs/17's notation table it is the "damping" coefficient of $\Phi(z) = (1-\xi)z + \eta\,\nabla E(z)$, $\xi \in [0,1)$. **Renamed from $\lambda$** so that this letter now belongs exclusively to the metabolic layer:

### $\lambda$, $\lambda^*$ — metabolic cost weight and its crossover (metabolic layer only)

The objective is $U_{net} = U(\alpha) - \lambda C(L,m)$ — utility minus a cost term weighted by $\lambda$ — and docs/07 proves a crossover $\lambda^* = [U(\alpha_B)-U(\alpha_C)]/(\gamma_{cost}L-\epsilon)$ at which the fast-vs-cheap mechanism ranking inverts: below critical scarcity pay for speed; above it, save cost. No theorem connects $\lambda$ to anything else; if you see it outside a cost/utility context, it is stale notation — check the legacy mapping below.

### $\kappa$ — conditioning (condition number; now its own letter alone)

The condition number of the error landscape — how badly small input errors get amplified when solving for the update. The *quality wall*: each level needs $\kappa_n < \kappa_{crit}(\alpha_0, \varepsilon)$ or tracking degrades no matter how good $\alpha$ is (docs/17). **Resolved:** the trace equation's fade rate used to share this letter; it is now $\nu$ (§1 above), so $\kappa$ means conditioning everywhere in the corpus.

### $\rho$ — resolved by convention (not rename)

Two quantities share this letter; the fix is notation rather than a new symbol: **contraction rate always carries its argument or level subscript** — $\rho(\eta)$, $\rho_n$, $\rho^*$ (docs/17, Theorems I & III; enforced corpus-wide) — while **bare $\rho$ appears only as prediction–outcome correlation inside the retrospective bonus** $\Delta I = \tfrac{1}{2}\ln(1+\rho^2\,\text{SNR})$. The functional form makes the two structurally impossible to confuse within any single equation.

### The supporting cast

| Symbol | Plain meaning |
| :---: | :--- |
| $k$ | Nesting scale factor: each level's environment changes on a timescale scaled by $k$ relative to its own loop time (postulate P3) |
| $m_i = \tau_{\text{env},i}/\tau_{\text{loop},i}$ | The per-level version of that ratio; P3 asserts $m_i \approx 1$ across adjacent levels — the designated empirical measurement, untested in biology |
| $L$, $v$ | Unit size and signal transport speed along the cytoskeleton. Loop time grows *linearly* in $L$ ($2L/v$), while diffusion costs grow quadratically — that gap is the ~$10^4$ "no diffusion wall" advantage |
| $t_s$ | Sampling dwell time: how long one stochastic candidate response takes to draw |
| $\mathcal{U}$ | The composite loop operator, $\text{Eval}\circ\text{Sample}\circ\text{Integrate}$ — the whole theory in three words |
| $\mu_{max}$ | Stiffest curvature direction of the concave evaluation $E$ (largest eigenvalue of $A$); sets how small $\eta$ must be for stability |
| $\rho$, SNR | Correlation between what you predicted and what actually happened; signal-to-noise of your outcome measurement. Both feed the retrospective bonus below |
| $R(\alpha, \kappa)$ | Achievable information rate under the two walls (SCAD+ extension, docs/21) — "how much can a nested unit reliably communicate per cycle?" |

---

## 2. Every equation, in plain language

Each entry below is the README "math in one block" (plus the two relations it leans on), restated sentence by sentence: what the equation says, why that shape, and what happens when you move its knobs.

### 2.1 The loop — $\mathcal{U} = \text{Eval}\circ\text{Sample}\circ\text{Integrate}$

Read right to left as a pipeline: **Integrate** carries signals across the substrate; **Sample** draws one candidate response from noise rather than computing it deterministically; **Eval** scores that candidate against what actually happened on the body. The composition symbol means each stage's output feeds the next — there is no controller sitting outside the loop deciding anything in advance, which is exactly why an intention–execution *gap* exists instead of being designed away. Moving knobs: nothing here has free parameters except the noise level; the theory's bite comes from what the loop implies about timing (§2.2) and memory (§2.3), not from tunable constants inside $\mathcal{U}$ itself.

### 2.2 Timing — $\tau_{\text{loop}} = 2L/v + t_s$ and $\alpha = \tau_{\text{env}}/\tau_{\text{loop}}$

One full cycle costs two signal transits across the unit (the integrate phase out, the evaluate phase back — docs/07's symbol map counts transport twice per cycle) plus the time to draw one stochastic candidate. **The crucial structural fact: $\tau_{\text{loop}}$ grows linearly in size $L$, while diffusion-limited tracking would grow quadratically.** That single exponent difference is worth ~$10^4$ in viable unit size and puts the predicted diffusion limit at $L^* \approx 44.7\,\mu m$ — close to observed single-cell sizes (docs/07). Then $\alpha = \tau_{\text{env}}/\tau_{\text{loop}}$ asks: how many of these cycles fit before the world changes meaningfully? Move a knob and watch two walls appear: slow the loop or speed up the world until $\alpha < 1$ and the budget wall closes the channel (the level freezes while its target drifts); keep $\alpha$ fine but let update conditioning blow up and the quality wall degrades tracking anyway.

### 2.3 The trace — $M_i \leftarrow \beta M_{i-1} - \nu M_i$, with $0 < \beta, \nu < 1$

Two operations per substep: **hand off** a fraction $\beta$ of the upstream site's tag to this site, then **fade** a fraction $\nu$ of what you hold. The result is a highlighter that advects one site downstream per step (verified exactly — docs/38) while its brightness decays behind it; untouched sites stay at precisely zero. That last property is load-bearing: it means interference between two memories is bounded by how much their tags *overlap* — disjoint routes interfere not at all, which is the mechanism-level content of N6's retention result (with Study 5's boundary: protection requires near-disjoint routes and is marginal at intermediate overlap). Move a knob: $\beta \to$ coordination range vs credit sharpness; $\nu \to$ how long "recently used" stays true. Both are currently fitted in simulation, never measured independently — the honest weak point of this equation.

### 2.4 The update rule it gates — $w_i \leftarrow w_i + \eta\, G\, M_i\, \nabla_i G$

Four factors multiplied into one weight step: **$\eta$** how hard you move per evaluation; **$G$** the outcome signal (did the body push back or not); **$M_i$** the recency gate — learning fires *only* where the trace fired; **$\nabla_i G$** the direction that improved outcomes. In plain terms: *move along the path you just walked, in the direction that worked, proportionally to how recently you walked it and how strongly the outcome spoke.* Because $M_i = 0$ off-path, a global update cannot clobber distant memories — forgetting prevention comes from architecture (where updates land), not regularization (penalties for moving).

### 2.5 The score — $\Delta I = \tfrac{1}{2}\ln(1 + \rho^2\,\text{SNR}) > 0$

The information advantage of scoring against *outcomes* over scoring against *predictions*, when the world has dynamics you cannot fully model: it is positive whenever $\rho$ (how correlated your prediction turned out to be) and SNR (how cleanly you measured the outcome) are both nonzero — and grows only logarithmically, so diminishing returns kick in fast. **Honest label, per docs/41 Part D:** this is standard Gaussian-channel mutual information applied as a design principle; it is not a novel theorem unique to SCAD. Its role here is directional support for retrospective evaluation (N5), nothing more.

### 2.6 The nesting identity — $\tau_n = k^n\tau_0$, $\tau_{\text{env},n} = k^n\,\tau_{\text{env},0} \Rightarrow \alpha_n = \alpha_0$

Nest the unit $n$ levels deep and every timescale picks up a factor $k^n$ — *if* P3 holds (each level's environment scales by exactly the same $k$ as its loop time). Then in the ratio $\alpha_n = \tau_{\text{env},n}/\tau_n$, the $k^n$ cancels top and bottom: **every level tracks with identical fidelity.** The plain analogy is gears: if each gear turns $k$ times slower but sits in a world that also changes $k$ times slower, every gear sees the same number of opportunities per event — and nothing degrades as you stack more gears. This is why nesting *composes* intelligence rather than creating it at depth, and its contrapositive is the NN diagnosis: a flat stack has no shared-timescale structure, so there is nothing to cancel, and "deeper" buys nothing on that axis. The cancellation itself is proven algebra (Lean 4); **P3 — the premise doing all the work — is untested in biology**, which is why measuring $m_i$ across adjacent levels is the designated experiment.

### 2.7 The self-model fixed point — $(A + \tfrac{\xi}{\eta}I)z^* = b$, stable when $\eta < (2-\xi)/\mu_{max}$

Under a concave evaluation, the settled configuration solves a linear system with a unique solution ($A$ positive definite ⇒ no flat directions to wander in). Stability asks: does one more step shrink errors toward $z^*$? The Jacobian's eigenvalues are $(1-\xi) - \eta\mu_i$, and requiring them all inside the unit circle collapses to one inequality — **gain times curvature must stay inside a contraction window**: adapt hard enough to correct, not so hard that corrections overshoot and oscillate. $V \sim 2^d/|\det J_\Phi|$ measures the basin of attraction (how many starting states converge in). The corpus's own audit correction is worth keeping visible: an earlier draft claimed larger $\eta$ shrinks the basin via this formula — that direction was false under the correct measure; robustness is governed by the bias/variance trade-off, and $\eta^*$ is interior for exactly that reason (docs/07 §T4 audit note).

### 2.8 The quality wall — $\kappa_n < \kappa_{crit}(\alpha_0, \varepsilon)$

Even with perfect $\alpha$, each level's update map must not amplify small errors without bound: conditioning below a critical value (set by the loop budget and noise floor) keeps tracking convergent; unbounded $\kappa$ degrades quality *regardless of nesting*. The two walls are independent — fixing one does not buy the other — which is why docs/17 treats variable-$k$ and variable-$\kappa$ scenarios as separate failure modes with separate test protocols.

### 2.9 Minimal formulation pointer

The scaling core reduces further to three numbers per level {α_n, κ_n, m_i} plus five checks, unified by one scalar Q(α,κ) = 1 − ρ*^α that reproduces both walls: see [docs/58 — minimal formulation of the scaling core](58_scad_minimal_formulation.md). Reproduce with `formal/scad_minimal_formulation.py`.

---

## 3. Identifier families — pointers, not definitions here

These letter-number systems are defined where they were introduced; this table only says where to look, so the notation page never goes stale on their contents.

| Family | What it indexes | Defined in |
| :---: | :--- | :--- |
| **N1–N6** | Novel hypotheses, each with status label | README §2 (hypothesis table); docs/03 |
| **U1–U7** | Unit-hierarchy results (size-independent sampling threshold, self-representation dimension, retrospective bonus, 6× discriminator) | docs/07; `formal/` |
| **W1–W6** | Scaling-wall taxonomy | Introduced in docs/22 (incl. W4 timing-gate); reframed in docs/40 (W1 operator completeness, W2 retention) |
| **T1–T4** | Pre-registered Asgard archaea tests with falsification criteria | docs/40 §3 |
| **D1–D4** | Discriminating claims vs. reservoir computing | Part B of [docs/41](41_misc_complaints.md) |

## 4. Status ownership (single source of truth)

- **Every claim status lives in one ledger:** [docs/37 — external evidence log](37_external_evidence_log.md) (human-readable), with a machine-readable extract at [`claims.yaml`](../claims.yaml) in the repo root: N-hypothesis statuses from README §2 and every docs/37 verdict table, regenerated by `make claims`. The regression gate (`make verify`) fails if `claims.yaml` drifts from its sources.
- **Adjudication queue.** Statuses are frozen outside review cycles (docs/25 §3.4), so the extractor never edits them: lines elsewhere in the corpus whose glyph for an N-id disagrees with README §2 are printed by `python3 scripts/build_claims.py` as a *queue* for human decision — drift surfaces, it is not silently reconciled.
- **Status glyphs used across the corpus** (defined once, here): ✅ proven / verified in controlled simulation · 🧭 explored in early work, suggestive, not confirmed cleanly · ❌ falsified or not demonstrated as claimed · 🆕 mathematically clean, empirically untested.
- **Rule for new claims:** a claim enters the corpus only with (a) a status glyph from this list and (b) a ledger entry stating its test condition. Novelty claims additionally require a sweep result in Part A of docs/41.

## 5. Retired formulations (do not cite)

**Retired core object.** An earlier version displayed:

$$\text{Allocative Dynamics} = \underset{\mathbf{p}}{\operatorname{argmax}} F_{\text{complete}}(\mathbf{p}), \quad \mathbf{p}=\{p_B,p_A,p_C\}$$

This formulation is **retired**: it suggested a well-defined optimization problem over three coordinates when no such objective or coordinate space was ever constructed. The symbols $p_B$, $p_A$, $p_C$ persist **only as type tags** naming transport mechanisms within the composite operator $\mathcal{U}$ (docs/20 §1). They are not decision variables of any optimization problem, and no theorem depends on them.

*This section supersedes the notation note that previously lived at the top of README.md.*

---

## 6. Legacy symbol mapping (for older materials)

Three symbol fixes were applied to eliminate letter collisions (M→z and damping-λ→ξ on 2026-12-25; trace-fade κ→ν and the ρ convention on 2026-12-26). Older PDFs, archived drafts, and any external notes using the old symbols should be read through this table:

| Old symbol | New symbol | Why |
| :---: | :---: | :--- |
| vector $M$, fixed point $M^*$ (self-model state; Theorems I & III) | $z$, $z^*$ | Collided with lattice trace mass $M_i$; also unifies with the $z_t$ already used in docs/04/docs/07 for predicted internal state |
| $\lambda$ as self-map damping (Theorems I & III, docs/17 table) | $\xi$ | Freed $\lambda$ exclusively for the metabolic cost weight ($U_{net} = U(\alpha)-\lambda C$, crossover $\lambda^*$) |
| trace fade rate $\kappa$ in $M_i \leftarrow \beta M_{i-1} - \kappa M_i$ | $\nu$ | Collided with conditioning $\kappa$ across the walls literature. Exception: falsification-study code and their pre-registered result artifacts keep `kappa` identifiers — frozen by design, not an oversight |
| bare $\rho$ for contraction rate | notation convention only | Contraction now always written $\rho(\eta)$/$\rho_n$; bare $\rho$ reserved for ΔI correlation (§1) |

Unaffected: lattice trace mass $M_i$ and its rule (unchanged), metabolic $\lambda/\lambda^*$ (unchanged), and every other symbol. The Lean proofs (`formal/src/AllocativeDynamics/unit_hierarchy.lean`) were renamed in lockstep and re-verified by `lake build`.

**Frozen code exceptions — beyond the falsification studies.** These files keep legacy identifiers *by design*, because committed artifacts are keyed on them or their values are unchanged; renaming them requires regenerating the artifact first:

- `formal/{variable_k_by_scale, s1_s4_hierarchy_sim, theorems_I_III_verify, scad_plus_info, visual_catching_model, walking_model}.py` keep `lam` as the damping coefficient (prose — docs/17 and elsewhere — says $\xi$; only the code identifiers are legacy).
- `formal/scad_connectome_trace_test.py` and its committed output `results/models/connectome_trace_test.json` keep `kappa` for trace fade rate.

These exceptions, plus this document's own legacy table, are encoded in `scripts/check_notation.py`, which `make verify` runs against both the corpus prose **and** the committed PDF artifacts — so a renamed-docs-but-stale-PDF failure (found once on 2026-12-26) now fails the gate instead of shipping.

## 7. The exploratory tier ([EXPLORATORY] tag)

Added Dec 31, 2026 under owner approval for stretch work ("It's OK to adjust goalposts if it's looking like they are too strict" — the Study 26 rule-revision precedent, bookkeeping entry 22). Pre-registration discipline (§4 of HARD_OFF_PROMPT) stays law for any run that carries a verdict; but discovery runs whose purpose is mechanism exploration or curve calibration should not be forced into frozen magnitude bars guessed before the mechanism scale is known — Study 26's v1/v2 bars were unreachable by construction, and bending them ad hoc after seeing results would have been worse than either keeping them or formalizing an alternative.

**Rules of the tier:**
- A discovery run may proceed without pre-registered verdict rules **iff** every claim it produces carries the tag `[EXPLORATORY — no verdict weight]` in its docstring, artifacts (JSON `"tier": "exploratory"` field), and any prose citing it.
- Exploratory output is excluded from claims.yaml, from docs/37 ledger entries, and from README status tables until promoted.
- **Promotion path:** an exploratory claim becomes verdict-bearing only via a bookkeeping entry that (a) states frozen rules written before the confirming run, (b) records why the earlier bars were mis-specified if they were, and (c) names the owner approval if any. Study 26 v3 is the template: noise-matched bars + directional triple, revision logged in-script.
- Determinism still applies: fixed seeds, byte-identical reruns, artifacts committed; only the *verdict machinery* is optional at this tier.
- The tag never attaches to a postulate status change or an OPEN-designation conversion — those remain owner-only escalations regardless of tier.
