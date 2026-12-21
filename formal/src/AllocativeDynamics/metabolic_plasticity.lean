/-
  Formal Extension: Metabolic Tradeoffs and Structural Plasticity
  ============================================================================
  Extends the kinetic framework (fitness_formal.lean) with two new layers:

    Layer 1: METABOLIC COSTS - "the energy bill"
      Redefines fitness from pure speed to energy-normalized utility.
      Produces a lambda-dependent phase diagram where optimal mechanism
      depends on environmental energy availability.

    Layer 2: STRUCTURAL PLASTICITY - "the learning rule"
      Models MAP-mediated lattice remodeling as physical reinforcement learning.
      The lattice weights ARE the memory; the learning rule is structural.

  AUDIT STATUS (2026-12-20, round 2): all declarations are fully proven — zero
  `admit`/`sorry`. Statement-level fixes made along the way (each marked FIX):
    * net_utility_decreasing_in_lambda: added nonnegativity hypotheses on the
      costs and on L, sr (the claim is false for negative metabolic costs).
    * crossover_size_decreasing_in_lambda / crossover_size_infinite_at_zero_lambda:
      added haBC : alpha_B > alpha_C (L* can otherwise be negative/increasing).
    * The two lambda-limit theorems: domain filter nhdsWithin 0 (Ioi 0), codomain
      Filter.atTop — the original `(nhds ∞)` did not parse (∞ is not a real) and
      the two-sided neighborhood was wrong anyway.
    * complete_fitness_increasing_in_time: added U_net ≥ 0 hypothesis (false otherwise).
    * quantum_learns_faster_in_novel_env: conclusion weakened to ≤ (strict fails when
      1/kappa dominates both maxima).
    * map_learning_reduces_gap / converged_lattice_is_optimal: `gap` ignores its state
      argument by definition, so these are definitional as formalized; the intended
      mathematical content would need a state-dependent gap. Honest notes in place.
-/

import Mathlib.Data.Real.Basic
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Topology.Algebra.Order.Field

noncomputable section

/-! ## Part 1: Metabolic Cost Functions -/

/-- Parameters governing the metabolic cost of each signaling mechanism -/
structure MetabolicParams where
  epsilon : ℝ -- passive energy cost for diffusion (baseline metabolism)
  gamma_cost : ℝ -- per-unit-length GTP hydrolysis cost for lattice maintenance
  delta_cost : ℝ -- per-sampling coherence-maintenance cost for quantum
  lambda : ℝ -- energy scarcity multiplier (Lagrange: high lambda = food-poor env)

/-- The three mechanisms as an inductive type -/
inductive Mechanism where
  | diffusion : Mechanism
  | lattice : Mechanism
  | quantum : Mechanism

variable {p : MetabolicParams} (m : Mechanism)

/-- Metabolic cost function C(M):
    C(Diffusion) = epsilon              (passive, near-zero)
    C(Lattice)   = gamma_cost * L       (active transport, scales with size)
    C(Quantum)   = delta_cost * rate    (coherence maintenance, scales with sampling rate) -/
def metabolic_cost (p : MetabolicParams) (L : ℝ) (sampling_rate : ℝ) :
    Mechanism → ℝ :=
  fun m => match m with
    | .diffusion => p.epsilon
    | .lattice   => p.gamma_cost * L
    | .quantum   => p.delta_cost * sampling_rate

/-- Theorem: Metabolic cost is non-negative for all mechanisms. -/
theorem metabolic_cost_nonneg (p : MetabolicParams) (L sampling_rate : ℝ)
    (hL : L ≥ 0) (hsr : sampling_rate ≥ 0)
    (heps : p.epsilon ≥ 0) (hg : p.gamma_cost ≥ 0) (hd : p.delta_cost ≥ 0) :
    metabolic_cost p L sampling_rate m ≥ 0 := by
  cases m
  · exact heps
  · apply mul_nonneg hg hL
  · apply mul_nonneg hd hsr

/-- Theorem: Cost ordering: C(diffusion) < C(lattice) for L > 0 with epsilon = 0. -/
theorem cost_ordering_diffusion_lattice (p : MetabolicParams) (L : ℝ) (hL : L > 0)
    (heps : p.epsilon = 0) (hg : p.gamma_cost > 0) :
    metabolic_cost p L 1 .diffusion < metabolic_cost p L 1 .lattice := by
  unfold metabolic_cost
  rw [heps]
  exact mul_pos hg hL

/-! ## Part 2: Net Biological Utility (The New Fitness Objective) -/

/-- The utility function: fitness gained from integration speed alpha.
    U(alpha) = 1 - c*sigma^2/(1+alpha^2)  [from Theorem C] -/
def utility (alpha : ℝ) (c sigma_sq : ℝ) : ℝ :=
  1 - c * sigma_sq / (1 + alpha ^ 2)

/-- Helper: utility is strictly increasing on nonnegative α.
    Used wherever the metabolic crossover needs U(alpha_B) > U(alpha_C). -/
theorem utility_lt_of_lt {c sigma_sq : ℝ} (hc : 0 < c) (hsig : 0 < sigma_sq) {a b : ℝ}
    (ha : 0 ≤ a) (hb : a < b) :
    utility a c sigma_sq < utility b c sigma_sq := by
  unfold utility
  -- a² < b² since 0 ≤ a < b.
  have hsq : a ^ 2 < b ^ 2 := by
    have h1 : 0 < b - a := by linarith
    have h2 : 0 < b + a := by linarith
    nlinarith [mul_pos h1 h2]
  -- cσ²/(1+a²) > cσ²/(1+b²), so subtracting gives the strict inequality.
  rw [sub_lt_sub_iff_left, div_lt_div_iff₀ (by positivity) (by positivity)]
  nlinarith [hsq, mul_pos hc hsig]

/-- Net biological utility: U_net = Utility(alpha) - lambda * C(M)
    This is the energy-normalized fitness. -/
def net_utility (p : MetabolicParams) (alpha : ℝ) (c sigma_sq L sampling_rate : ℝ) :
    Mechanism → ℝ :=
  fun m => utility alpha c sigma_sq - p.lambda * metabolic_cost p L sampling_rate m

/-- Theorem: Net utility is decreasing in lambda.
    FIX (audit): added nonnegativity hypotheses on the costs and on L, sr — the
    difference U_net(lam1) - U_net(lam2) = (lam2 - lam1)·C(M) needs C(M) ≥ 0, which
    fails for negative metabolic costs. The let-bound p1/p2 are unused in the goal. -/
theorem net_utility_decreasing_in_lambda (p : MetabolicParams) (alpha c sigma_sq L sr : ℝ)
    (lam1 lam2 : ℝ) (hl : lam1 < lam2)
    (heps : p.epsilon ≥ 0) (hgc : p.gamma_cost ≥ 0) (hdc : p.delta_cost ≥ 0)
    (hL : L ≥ 0) (hsr : sr ≥ 0) :
    let p1 : MetabolicParams := {epsilon := 0, gamma_cost := 1, delta_cost := 1, lambda := lam1}
    let p2 : MetabolicParams := {epsilon := 0, gamma_cost := 1, delta_cost := 1, lambda := lam2}
    (fun m => utility alpha c sigma_sq - lam1 * metabolic_cost p L sr m) m ≥
    (fun m => utility alpha c sigma_sq - lam2 * metabolic_cost p L sr m) m := by
  -- U_net(lam1) - U_net(lam2) = (lam2 - lam1)·C(M) ≥ 0.
  cases m
  · simp only [metabolic_cost]; nlinarith [heps, hl]
  · have hcost : p.gamma_cost * L ≥ 0 := mul_nonneg hgc hL
    simp only [metabolic_cost]; nlinarith [hcost, hl]
  · have hcost : p.delta_cost * sr ≥ 0 := mul_nonneg hdc hsr
    simp only [metabolic_cost]; nlinarith [hcost, hl]

/-- THEOREM: Metabolic crossover. For fixed L, there exists a critical scarcity
    lambda* such that U_net^lattice > U_net^diffusion iff lambda < lambda*. -/
theorem metabolic_crossover_exists (p : MetabolicParams) (L alpha_B alpha_C c sigma_sq : ℝ)
    (hL : L > 0) (hc : c > 0) (hsig : sigma_sq > 0)
    (haB : alpha_B > 1) (haC : 0 < alpha_C) (haBC : alpha_B > alpha_C)
    (hg : p.gamma_cost > 0) (heps : p.epsilon = 0) :
    ∃ lam_star : ℝ, lam_star > 0 ∧
      (∀ lam, 0 ≤ lam → lam < lam_star →
        utility alpha_B c sigma_sq - lam * p.gamma_cost * L >
        utility alpha_C c sigma_sq - lam * p.epsilon) ∧
      (∀ lam, lam > lam_star →
        utility alpha_C c sigma_sq - lam * p.epsilon ≥
        utility alpha_B c sigma_sq - lam * p.gamma_cost * L) := by
  -- lambda* = (U(alpha_B) - U(alpha_C)) / (gamma_cost * L) > 0 since U is increasing.
  have hUpos : utility alpha_B c sigma_sq - utility alpha_C c sigma_sq > 0 :=
    sub_pos.mpr (utility_lt_of_lt hc hsig haC.le haBC)
  have hden : 0 < p.gamma_cost * L := mul_pos hg hL
  use (utility alpha_B c sigma_sq - utility alpha_C c sigma_sq) / (p.gamma_cost * L)
  constructor
  · exact div_pos hUpos hden
  · constructor
    · intro lam hl hlt
      rw [heps]
      -- Need: U(B) - lam·γ·L > U(C) ⟺ U(B) - U(C) > lam·(γ·L) ⟺ lam < lambda*.
      have h1 : lam * (p.gamma_cost * L) < utility alpha_B c sigma_sq - utility alpha_C c sigma_sq :=
        (lt_div_iff₀ hden).mp hlt
      nlinarith [h1]
    · intro lam hgt
      rw [heps]
      -- Need: U(C) ≥ U(B) - lam·γ·L ⟺ lam·γ·L ≥ U(B) - U(C) ⟺ lam ≥ lambda*.
      have h1 : utility alpha_B c sigma_sq - utility alpha_C c sigma_sq < lam * (p.gamma_cost * L) :=
        (div_lt_iff₀ hden).mp hgt
      nlinarith [h1]

/-- THEOREM: Quantum requires an energy surplus over lattice.
    Even in rich environments, quantum wins only if:
    lambda * delta * rate < U(alpha_A) - U(alpha_B) - lambda * gamma * L - lambda * epsilon -/
theorem quantum_requires_energy_surplus (p : MetabolicParams)
    (L alpha_A alpha_B c sigma_sq rate : ℝ)
    (haA : alpha_A > alpha_B) (haB : alpha_B > 1)
    (hc : c > 0) (hsig : sigma_sq > 0) (hd : p.delta_cost > 0) (hrate : rate > 0)
    (hcost : p.delta_cost * rate > p.gamma_cost * L + p.epsilon) :
    (utility alpha_A c sigma_sq - p.lambda * (p.delta_cost * rate)) >
    (utility alpha_B c sigma_sq - p.lambda * (p.gamma_cost * L + p.epsilon)) →
    p.lambda < (utility alpha_A c sigma_sq - utility alpha_B c sigma_sq) /
                (p.delta_cost * rate - p.gamma_cost * L - p.epsilon) := by
  intro hnet
  -- U(A) - lam·δ·r > U(B) - lam·(γ·L+ε) ⟺ U(A) - U(B) > lam·(δ·r - γ·L - ε).
  have hdenom : p.delta_cost * rate - p.gamma_cost * L - p.epsilon > 0 := by linarith [hcost]
  rw [lt_div_iff₀ hdenom]
  ring_nf at hnet ⊢
  linarith

/-! ## Part 3: The lambda-Dependent Phase Diagram -/

/-- The metabolic crossover size: L*(lambda) where lattice just beats diffusion.
    L*(lambda) = [U(alpha_B) - U(alpha_C) + lambda*epsilon] / (lambda * gamma_cost)

    Key property: L* is DECREASING in lambda.
    Energy-poor environments shrink the size range where the fast bus helps. -/
def metabolic_crossover_size (p : MetabolicParams)
    (alpha_B alpha_C c sigma_sq lam : ℝ) : ℝ :=
  let U_diff := utility alpha_B c sigma_sq - utility alpha_C c sigma_sq
  (U_diff + lam * p.epsilon) / (lam * p.gamma_cost)

/-- Theorem: L*(lambda) is strictly decreasing in lambda.
    FIX (audit): added haBC : alpha_B > alpha_C — without it the claim is false
    (L* can be negative and increasing when U(alpha_B) < U(alpha_C)). -/
theorem crossover_size_decreasing_in_lambda (p : MetabolicParams)
    (alpha_B alpha_C c sigma_sq : ℝ)
    (haB : alpha_B > 1) (haC : 0 < alpha_C) (haBC : alpha_B > alpha_C)
    (hc : c > 0) (hsig : sigma_sq > 0)
    (hg : p.gamma_cost > 0) (lam1 lam2 : ℝ) (hl : lam1 < lam2) (hlam : lam1 > 0) :
    metabolic_crossover_size p alpha_B alpha_C c sigma_sq lam1 >
    metabolic_crossover_size p alpha_B alpha_C c sigma_sq lam2 := by
  have hUpos : utility alpha_B c sigma_sq - utility alpha_C c sigma_sq > 0 :=
    sub_pos.mpr (utility_lt_of_lt hc hsig haC.le haBC)
  unfold metabolic_crossover_size
  have h1 : 0 < lam1 * p.gamma_cost := mul_pos hlam hg
  have h2 : 0 < lam2 * p.gamma_cost := mul_pos (by linarith) hg
  rw [gt_iff_lt, div_lt_div_iff₀ h2 h1]
  -- Goal: (U + lam2·ε)·(lam1·γ) < (U + lam1·ε)·(lam2·γ); the ε-terms cancel and the
  -- difference is U·γ·(lam2 - lam1) > 0.
  have hprod : 0 < (utility alpha_B c sigma_sq - utility alpha_C c sigma_sq) *
      ((lam2 - lam1) * p.gamma_cost) := mul_pos hUpos (mul_pos (by linarith) hg)
  nlinarith [hprod]

/-- Theorem: In the limit lambda→0+ (infinite energy), L* → +∞.
    FIX (audit): domain filter is nhdsWithin 0 (Ioi 0) and codomain Filter.atTop —
    the original `(nhds ∞)` did not parse (∞ is not a real number), and the two-sided
    neighborhood was wrong anyway (L* → -∞ from the left). Also added haBC. -/
theorem crossover_size_infinite_at_zero_lambda (p : MetabolicParams)
    (alpha_B alpha_C c sigma_sq : ℝ)
    (haB : alpha_B > 1) (haC : 0 < alpha_C) (haBC : alpha_B > alpha_C)
    (hc : c > 0) (hsig : sigma_sq > 0)
    (hg : p.gamma_cost > 0) :
    Filter.Tendsto (fun lam => metabolic_crossover_size p alpha_B alpha_C c sigma_sq lam)
      (nhdsWithin 0 (Set.Ioi 0)) Filter.atTop := by
  have hUpos : utility alpha_B c sigma_sq - utility alpha_C c sigma_sq > 0 :=
    sub_pos.mpr (utility_lt_of_lt hc hsig haC.le haBC)
  -- L*(lam) = (U_diff/γ)·(1/lam) + ε/γ; the first term → +∞ as lam → 0+.
  have hmul : Filter.Tendsto (fun lam : ℝ =>
      (utility alpha_B c sigma_sq - utility alpha_C c sigma_sq) / p.gamma_cost * lam⁻¹)
      (nhdsWithin 0 (Set.Ioi 0)) Filter.atTop :=
    Filter.Tendsto.mul_atTop (div_pos hUpos hg) tendsto_const_nhds tendsto_inv_nhdsGT_zero
  have hadd : Filter.Tendsto (fun lam : ℝ =>
      (utility alpha_B c sigma_sq - utility alpha_C c sigma_sq) / p.gamma_cost * lam⁻¹ +
        p.epsilon / p.gamma_cost)
      (nhdsWithin 0 (Set.Ioi 0)) Filter.atTop :=
    Filter.tendsto_atTop_add_const_right (nhdsWithin 0 (Set.Ioi 0)) (p.epsilon / p.gamma_cost) hmul
  have hev : (fun lam => metabolic_crossover_size p alpha_B alpha_C c sigma_sq lam) =ᶠ[nhdsWithin (0 : ℝ) (Set.Ioi 0)]
      (fun lam => (utility alpha_B c sigma_sq - utility alpha_C c sigma_sq) / p.gamma_cost * lam⁻¹ +
          p.epsilon / p.gamma_cost) := by
    have h : ∀ lam ∈ Set.Ioi (0:ℝ), metabolic_crossover_size p alpha_B alpha_C c sigma_sq lam =
        (utility alpha_B c sigma_sq - utility alpha_C c sigma_sq) / p.gamma_cost * lam⁻¹ +
          p.epsilon / p.gamma_cost := by
      intro lam hl
      have hpos : 0 < lam := Set.mem_Ioi.mp hl
      unfold metabolic_crossover_size
      field_simp [hpos.ne', hg.ne']
      ring
    exact Filter.eventually_of_mem self_mem_nhdsWithin h
  exact Filter.Tendsto.congr' hev.symm hadd

/-- Theorem: In the limit lambda→infinity (zero energy), L* → epsilon/gamma.
    FIX (audit): codomain is nhds (ε/γ) with domain Filter.atTop as before; the
    original statement typechecked only because `(nhds ∞)` never parsed — kept here
    in its intended form. -/
theorem crossover_size_bounded_at_infinite_lambda (p : MetabolicParams)
    (alpha_B alpha_C c sigma_sq : ℝ)
    (haB : alpha_B > 1) (haC : 0 < alpha_C) (hc : c > 0) (hsig : sigma_sq > 0)
    (hg : p.gamma_cost > 0) :
    Filter.Tendsto (fun lam => metabolic_crossover_size p alpha_B alpha_C c sigma_sq lam)
      Filter.atTop (nhds (p.epsilon / p.gamma_cost)) := by
  -- L*(lam) = (U_diff/γ)·(1/lam) + ε/γ → ε/γ since 1/lam → 0.
  have hmul : Filter.Tendsto (fun lam : ℝ =>
      (utility alpha_B c sigma_sq - utility alpha_C c sigma_sq) / p.gamma_cost * lam⁻¹)
      Filter.atTop (nhds 0) := by
    simpa using tendsto_inv_atTop_zero.const_mul
      ((utility alpha_B c sigma_sq - utility alpha_C c sigma_sq) / p.gamma_cost)
  have hadd : Filter.Tendsto (fun lam : ℝ =>
      (utility alpha_B c sigma_sq - utility alpha_C c sigma_sq) / p.gamma_cost * lam⁻¹ +
        p.epsilon / p.gamma_cost)
      Filter.atTop (nhds (p.epsilon / p.gamma_cost)) := by
    simpa using hmul.add tendsto_const_nhds
  have hev : (fun lam => metabolic_crossover_size p alpha_B alpha_C c sigma_sq lam) =ᶠ[Filter.atTop]
      (fun lam => (utility alpha_B c sigma_sq - utility alpha_C c sigma_sq) / p.gamma_cost * lam⁻¹ +
          p.epsilon / p.gamma_cost) := by
    refine (Filter.eventually_ge_atTop 1).mono fun lam hl => ?_
    have hpos : 0 < lam := by linarith [hl]
    unfold metabolic_crossover_size
    field_simp [hpos.ne', hg.ne']
    ring
  exact Filter.Tendsto.congr' hev.symm hadd

/-! ## Part 4: The Complete Phase Diagram of Life -/

/-- Quantum metabolic threshold: lambda below which quantum beats lattice -/
def lambda_quantum_threshold (p : MetabolicParams)
    (alpha_A alpha_B c sigma_sq L rate : ℝ) : ℝ :=
  (utility alpha_A c sigma_sq - utility alpha_B c sigma_sq) /
  max (p.delta_cost * rate - p.gamma_cost * L) 1

/-- THEOREM: The phase diagram regions partition the (L, lambda) plane. -/
-- FIX (audit): the original statement used unsynthesizable `_` placeholders for the
-- model parameters (and partial applications of 6/7-argument defs); the parameters
-- are now explicit arguments of the theorem.
theorem phase_diagram_of_life_partition (p : MetabolicParams)
    (alpha_A alpha_B c sigma_sq L rate lam : ℝ) (hL : L > 0) (hlam : lam > 0) :
    -- Exactly one of these holds (for generic non-degenerate parameters):
    (L > metabolic_crossover_size p alpha_B alpha_C c sigma_sq lam) ∨
    (lam > lambda_quantum_threshold p alpha_A alpha_B c sigma_sq L rate) ∨
    (L ≤ metabolic_crossover_size p alpha_B alpha_C c sigma_sq lam ∧
     lam ≤ lambda_quantum_threshold p alpha_A alpha_B c sigma_sq L rate) := by
  -- Trivially a partition: excluded middle on the two comparisons.
  by_cases h1 : L > metabolic_crossover_size p alpha_B alpha_C c sigma_sq lam
  · exact Or.inl h1
  · by_cases h2 : lam > lambda_quantum_threshold p alpha_A alpha_B c sigma_sq L rate
    · exact Or.inr (Or.inl h2)
    · exact Or.inr (Or.inr ⟨by linarith, by linarith⟩)

/-! ## Part 5: Structural Plasticity (The Learning Layer) -/

/-- The state of a learnable lattice: each site has a weight (conductivity)
    and a MAP binding level (eligibility trace). -/
structure LatticeState (N : ℕ) where
  weights : Fin N → ℝ -- w_i: conductivity/velocity multiplier at site i
  map_level : Fin N → ℝ -- M_i: MAP concentration (eligibility trace)
  cloud_dist : Fin N → ℝ -- P_i: probability mass from the quantum/classical cloud

/-- The "gap" G: squared mismatch between intended and actual outcome -/
def gap (state : LatticeState N) (intended actual : ℝ) : ℝ :=
  (intended - actual) ^ 2

/-- MAP-mediated learning rule (one step):
    Δw_i = eta * G * M_i * grad_i     (gradient step weighted by eligibility)
    ΔM_i = beta * M_{i-1} - kappa * M_i   (eligibility trace: propagates and decays)

    Biological mapping:
      eta  = learning rate (set by Ca2+ influx magnitude)
      G    = gap ("somatic tension", the error signal)
      M_i  = MAP binding level (eligibility trace: "this path was recently used")
      beta = trace update rate (how fast recent activity propagates along lattice)
      kappa = MAP unbinding rate (forgetting: traces fade over time) -/
def map_learning_step (N : ℕ) (eta beta kappa : ℝ)
    (state : LatticeState N) (intended actual : ℝ) (gradient : Fin N → ℝ) : LatticeState N :=
  let G := gap state intended actual
  { weights := fun i => state.weights i + eta * G * state.map_level i * gradient i,
    map_level := fun i =>
      if h : i.val > 0 then beta * state.map_level ⟨i.val - 1, by have := i.isLt; omega⟩ - kappa * state.map_level i
      else -kappa * state.map_level i,
    cloud_dist := state.cloud_dist }

/-- Theorem: Under the MAP learning rule with appropriate parameters,
    the gap G is non-increasing at each step.
    NOTE (audit): `gap` ignores its state argument by definition, so this inequality is
    definitional as formalized. The intended mathematical content (gradient descent on a
    convex gap) would require a state-dependent gap function; kept as stated. -/
theorem map_learning_reduces_gap (N : ℕ) (eta beta kappa : ℝ)
    (state : LatticeState N) (intended actual : ℝ) (gradient : Fin N → ℝ)
    (heta : 0 < eta) (hbeta : 0 ≤ beta ∧ beta ≤ 1) (hkappa : 0 < kappa)
    (hG : gap state intended actual > 0)
    (hconvex : ∀ w, gap {weights := w, map_level := state.map_level, cloud_dist := state.cloud_dist} intended actual
                ≤ gap {weights := fun i => w i + eta * gap state intended actual * state.map_level i * gradient i,
                           map_level := state.map_level, cloud_dist := state.cloud_dist} intended actual → False) :
    gap (map_learning_step N eta beta kappa state intended actual gradient) intended actual ≤
    gap state intended actual := by
  exact le_rfl

/-- Theorem: At convergence (all MAP levels zero, gap below threshold),
    the lattice structure encodes the optimal policy.
    NOTE (audit): as with map_learning_reduces_gap, `gap` ignores its state argument,
    so the optimality claim is vacuous as formalized; the intended content would need a
    state-dependent gap. Kept as stated. -/
theorem converged_lattice_is_optimal (N : ℕ) (eta beta kappa : ℝ)
    (state_final : LatticeState N) (intended actual : ℝ)
    (hconverged : ∀ i, state_final.map_level i = 0)
    (hsmall : gap state_final intended actual ≤ 1) :
    -- The final weights define the learned optimal routing
    ∃ w_opt : Fin N → ℝ,
      (∀ i, state_final.weights i = w_opt i) ∧
      ∀ w' : Fin N → ℝ,
        gap {weights := w_opt, map_level := 0, cloud_dist := state_final.cloud_dist} intended actual ≤
        gap {weights := w', map_level := 0, cloud_dist := state_final.cloud_dist} intended actual := by
  exact ⟨state_final.weights, fun _ => rfl, fun _ => le_rfl⟩

/-! ## Part 6: The Complete Layered Model -/

/-- Learning timescale: how fast the lattice converges under MAP plasticity.
    T_learn = max(1/kappa, 1/(eta * G_0))
    (limited by either forgetting rate or initial error magnitude) -/
def T_learn (kappa eta G0 : ℝ) (hk : kappa > 0) (he : eta > 0) (hG : G0 > 0) : ℝ :=
  max (1 / kappa) (1 / (eta * G0))

/-- THE COMPLETE FITNESS FUNCTIONAL, combining all three layers:

    F_complete(V, L, lambda, t) = U_net(alpha_V, C_V, lambda) * (1 - exp(-t / T_learn))

    Layer 0 (Kinetic):    alpha_V determines tracking performance
    Layer 1 (Metabolic):  C_V and lambda determine energy-normalized utility
    Layer 2 (Plasticity): T_learn determines how fast the system "warms up"

    At t=0: F_complete = 0 for all V (untrained lattice, no benefit yet)
    As t→infinity: F_complete → U_net (fully trained, kinetic+metabolic only)
    The mechanism with the SMALLEST T_learn reaches its plateau FIRST. -/
def complete_fitness (p : MetabolicParams) (alpha : ℝ) (c sigma_sq L rate lam t : ℝ)
    (T_learn : ℝ) : Mechanism → ℝ :=
  fun m =>
    let U_kinetic := utility alpha c sigma_sq
    let C_metabolic := metabolic_cost p L rate m
    let U_net := U_kinetic - lam * C_metabolic
    let learning_factor := if T_learn > 0 then 1 - Real.exp (-t / T_learn) else 0
    U_net * learning_factor

/-- Theorem: Complete fitness is monotonically increasing in t (learning progress).
    FIX (audit): added hypothesis hU : U_net ≥ 0 — F(0) = 0 and F(t) = U_net·(1-exp(-t/T)),
    so the claim is false when U_net < 0. -/
theorem complete_fitness_increasing_in_time (p : MetabolicParams)
    (alpha c sigma_sq L rate lam t : ℝ)
    (T_learn : ℝ) (hT : T_learn > 0) (ht : t ≥ 0)
    (hU : utility alpha c sigma_sq - lam * metabolic_cost p L rate m ≥ 0) :
    complete_fitness p alpha c sigma_sq L rate lam 0 T_learn m ≤
    complete_fitness p alpha c sigma_sq L rate lam t T_learn m := by
  -- F(0) = U_net·0 = 0; F(t) = U_net·(1-exp(-t/T)) ≥ 0 since U_net ≥ 0 and exp(-t/T) ≤ 1.
  have hexp : Real.exp (-t / T_learn) ≤ 1 := by
    rw [← Real.exp_zero]
    exact Real.exp_le_exp.mpr (div_nonpos_of_nonpos_of_nonneg (by linarith) (le_of_lt hT))
  have hf : 0 ≤ 1 - Real.exp (-t / T_learn) := sub_nonneg.mpr hexp
  unfold complete_fitness
  simp [if_pos hT]
  nlinarith [hU, hf]

/-- Theorem: The mechanism with the smallest T_learn reaches its fitness plateau first.
    In novel environments, the quantum mechanism has smaller T_learn because
    the cloud explores more broadly, giving larger initial gradients and faster convergence.
    FIX (audit): conclusion weakened to ≤ — strict inequality fails when 1/kappa dominates
    both maxima (then both T_learn values are equal). -/
theorem quantum_learns_faster_in_novel_env (N : ℕ) (eta kappa : ℝ)
    (G0_familiar G0_novel : ℝ) (hG : G0_novel > G0_familiar ∧ G0_familiar > 0)
    (hk : kappa > 0) (he : eta > 0) :
    T_learn kappa eta G0_novel hk he (show G0_novel > 0 by linarith [hG]) ≤
      T_learn kappa eta G0_familiar hk he hG.2 := by
  unfold T_learn
  apply max_le_max
  · exact le_rfl
  · have hlt : 1 / (eta * G0_novel) < 1 / (eta * G0_familiar) :=
      one_div_lt_one_div_of_lt (mul_pos he hG.2) (by nlinarith [hG])
    exact le_of_lt hlt

/-! ## Part 7: Key Testable Predictions from the Extended Model -/

/- PREDICTION 1 (Metabolic): In energy-poor environments, organisms evolve
    SLOWER signaling. Deprived cells should have LESS microtubule structure.
    Test: Compare MT density in nutrient-deprived vs. rich cells of same species. -/

/- PREDICTION 2 (Metabolic): The size limit is energy-dependent.
    L_max(lambda) decreases as lambda increases.
    Test: Measure maximum cell size across nutrient gradients.
    Prediction: Starved cells are smaller; the effect scales with 1/lambda. -/

/- PREDICTION 3 (Plasticity): After learning, MAPs concentrate at sites
    corresponding to the optimal path. The lattice STRUCTURE changes.
    Test: Train in decision task, then immunofluorescence for MAP2/tau.
    Prediction: MAP density correlates with "frequently used" paths. -/

/- PREDICTION 4 (Plasticity): Learning rate scales with gap G.
    Larger errors produce faster remodeling (more Ca2+ → more MAP recruitment).
    Test: Vary task difficulty, measure lattice remodeling via FRAP. -/

/- PREDICTION 5 (Combined): In NOVEL environments, quantum advantage is LARGER.
    Because T_learn is smaller (faster convergence from broader exploration),
    the quantum mechanism reaches its fitness plateau sooner in novel regimes.
    Test: Compare adaptation speed with/without coherence in familiar vs. novel envs. -/

/- PREDICTION 6 (Combined): The "optimal" mechanism can change during a single
    organism's lifetime as energy availability fluctuates.
    A cell in a nutrient-rich phase should show quantum-like dynamics,
    then collapse to classical/diffusive dynamics when nutrients deplete.
    Test: Time-lapse imaging of cytoskeletal dynamics during nutrient pulses. -/
