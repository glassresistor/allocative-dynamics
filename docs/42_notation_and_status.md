# Notation & Status — one table, one ledger

**Why this document exists.** The corpus accumulated symbols and identifier families organically (N1–N6, U1–U7, W1–W6, T1–T4, D1–D4…), plus one retired core formulation whose symbols survive in a demoted role. This page is the single place where (a) every core symbol gets exactly one definition and known overloads are declared, and (b) claim status ownership is stated once.

---

## 1. Core symbols (canonical)

| Symbol | Meaning | Where defined / used |
| :---: | :--- | :--- |
| $\alpha$ | Loop budget — tracking quality per unit of environment change; the quantity nesting must preserve | docs/07, README §2–3 |
| $\kappa$ | Conditioning of the update map. **Declared overload:** in the trace equation below, $\kappa$ is the per-substep decay rate | docs/17 (conditioning); N3 equation (§1 next row) |
| $k$ | Timescale factor: each nesting level's environment changes on a timescale scaled by $k$ relative to its loop time (postulate P3) | docs/07, docs/20 |
| $m_i = \tau_{\text{env},i}/\tau_{\text{loop},i}$ | Per-level environment-to-loop timescale ratio; P3 asserts $m_i \approx 1$ across adjacent levels — the designated empirical measurement | docs/17, README §5 |
| $L$, $v$ | Unit linear size; signal transport speed along the cytoskeleton. $\tau_{\text{loop}} = 2L/v + t_{\text{sample}}$ (linear in $L$ — why there is no diffusion wall) | docs/07 |
| $M_i$, $\beta$ | Eligibility-trace mass at lattice site $i$; propagation coefficient. Update rule: $M_i \leftarrow \beta M_{i-1} - \kappa M_i$ (traveling, decaying tag) | docs/09, `digital_maps.py` |
| $\mathcal{U}$ | The composite loop operator: $\mathcal{U} = \text{Eval} \circ \text{Sample} \circ \text{Integrate}$ | docs/20 §1 |
| $R(\alpha, \kappa)$ | Achievable information rate under the two scaling walls (SCAD+ extension) | docs/21 |
| $\lambda^*$ | Critical scarcity for the metabolic crossover: below it pay for speed; above it save cost (proven ranking inversion) | docs/07, README §3.1 |
| $\eta$, $\eta^*$ | Self-model coupling gain and its interior fitness optimum under local concavity ($\eta < (2-\lambda)/\mu_{max}$); basin volume $V \sim 2^d/|\det J_\Phi|$ | docs/07, Theorems I & III |

## 2. Identifier families — pointers, not definitions here

These letter-number systems are defined where they were introduced; this table only says where to look, so the notation page never goes stale on their contents.

| Family | What it indexes | Defined in |
| :---: | :--- | :--- |
| **N1–N6** | Novel hypotheses, each with status label | README §2 (hypothesis table); docs/03 |
| **U1–U7** | Unit-hierarchy results (size-independent sampling threshold, self-representation dimension, retrospective bonus, 6× discriminator) | docs/07; `formal/` |
| **W1–W6** | Scaling-wall taxonomy | Introduced in docs/22 (incl. W4 timing-gate); reframed in docs/40 (W1 operator completeness, W2 retention) |
| **T1–T4** | Pre-registered Asgard archaea tests with falsification criteria | docs/40 §3 |
| **D1–D4** | Discriminating claims vs. reservoir computing | Part B of [docs/41](41_misc_complaints.md) |

## 3. Status ownership (single source of truth)

- **Every claim status lives in one ledger:** [docs/37 — external evidence log](37_external_evidence_log.md). Verdicts there are applied as corpus edits; other documents may *display* a status but must not originate or redefine one.
- **Status glyphs used across the corpus** (defined once, here): ✅ proven / verified in controlled simulation · 🧭 explored in early work, suggestive, not confirmed cleanly · ❌ falsified or not demonstrated as claimed · 🆕 mathematically clean, empirically untested.
- **Rule for new claims:** a claim enters the corpus only with (a) a status glyph from this list and (b) a ledger entry stating its test condition. Novelty claims additionally require a sweep result in Part A of docs/41.

## 4. Retired formulations (do not cite)

**Retired core object.** An earlier version displayed:

$$\text{Allocative Dynamics} = \underset{\mathbf{p}}{\operatorname{argmax}} F_{\text{complete}}(\mathbf{p}), \quad \mathbf{p}=\{p_B,p_A,p_C\}$$

This formulation is **retired**: it suggested a well-defined optimization problem over three coordinates when no such objective or coordinate space was ever constructed. The symbols $p_B$, $p_A$, $p_C$ persist **only as type tags** naming transport mechanisms within the composite operator $\mathcal{U}$ (docs/20 §1). They are not decision variables of any optimization problem, and no theorem depends on them.

*This section supersedes the notation note that previously lived at the top of README.md.*
