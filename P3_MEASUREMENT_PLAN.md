# P3 Measurement Plan — Option A + B Synthesis
### What we know, what's missing, and two paths forward

> **Superseded as a standalone plan?** No — but consolidated: the formal program that integrates this plan (neural outreach track), Study 7 anchor tables, particle-brain probes, null-model specification, and data-source sweeps now lives in [docs/46_nesting_identity_workplan.md](docs/46_nesting_identity_workplan.md). This file remains the detailed record of the Option A/B synthesis; new work items route through docs/46.

---

## Current Status Summary

**P3 (self-similar timescales across nesting levels)** is the load-bearing empirical premise of SCAD. Without it, scale invariance α_n = α_0 is an algebraic identity under assumption rather than a biological prediction. The question: does real biology satisfy P3 within tolerance?

### What Option A (Literature Synthesis) Established ✅

**Quantitative estimates extracted from published data:**

| Source | Hierarchy Measured | τ Range | Per-Level Ratio Estimate | Notes |
|--------|-------------------|---------|---------------------------|-------|
| Murray et al. 2014 Nat Neurosci (PMC4241138) | Macaque visual-prefrontal: V1/S1 → MT → LIP → LPFC → ACC | ~50ms → ~350ms (~7× total) | r_i ≈ {1.6, 1.5, 1.7, 1.75}; geometric mean ~1.6 | Spike-count autocorrelation decay; population-level statistic; Spearman rs=0.89-0.97 vs anatomical hierarchy |
| Zeraati et al. 2024 review (arXiv:2409.02684) | Cross-modal comparison (spiking, LFP, ECoG, fMRI) | Modality-dependent absolute values differ by orders of magnitude | Cannot extract uniform r_i across modalities | Intrinsic vs response timescales NOT correlated within single neurons despite both increasing along hierarchy |
| Sarkar & Howard 2026 arXiv:2601.02618 | Computational model (SITHCon/SITH-RNN) with hierarchical language task | Emergent TRWs across layers from log-spaced time constants | Scale-invariant priors produce self-similar hierarchy naturally | Demonstrates that IF local circuits have heterogeneous timescales AND global structure is scale-invariant, THEN hierarchical processing windows emerge without explicit per-level tuning |
| PNAS 2415695121 (Dec 2024) | Human cortex spatial+temporal integration | Both increase along anatomical hierarchy | Consistent gradient but no ratio values reported | Confirms directional prediction; lacks quantitative precision for m_i estimation |

**Critical gap identified:** Literature measures τ_intrinsic per area but NEVER pairs it with τ_env estimates at matched levels. Environmental timescales depend on task/stimulus statistics, not fixed brain properties. We have r_i proxies (loop-time ratios) but cannot compute m_i = s_i/r_i without new measurements or researcher collaboration providing both quantities.

**Rough calculation from Murray data:** If adjacent cortical areas serve as "levels" with per-level ratios ~1.5-1.75, cumulative drift over 5 levels reaches ~6.5× — enough to push α below 1 from baseline of 3-5 unless s_i compensates correspondingly. This is the quantitative threshold P3 must satisfy within biology's actual depth (~5-7 levels).

**Verdict:** P3 plausible but unverified. Structural pattern (timescales increase along hierarchy) matches predictions. Ratio consistency and environment co-scaling unknown. Existing literature provides τ_loop proxies only; missing half (τ_env per level) requires researcher collaboration or new measurement infrastructure.

### What Option B (Particle-Brain Instrumentation) Provides 🔧

**Infrastructure built:** `particle-brain/src/timescales.rs` module with:
- Per-brain EMA-smoothed signal rate as τ_loop proxy
- Neighbor-change-rate aggregation as τ_env proxy  
- Parent-child lineage tracking via genome copy events
- m_i ratio computation for validated parent-child pairs
- Unit tests passing (12/12 lib tests)

**Current limitations:**
1. Particle-brain directory is gitignored — instrumentation exists locally but isn't version-controlled unless .gitignore modified *(still open — policy decision pending)*
2. ~~Lineage detection wiring placeholder~~ **DONE 2026-12-26**: `lifecycle.tick()` now returns clone events `(child_slot, parent_slot)`; sim records them into the tracker.
3. ~~Spatial neighbor population TODO~~ **DONE 2026-12-26**: neighbors built from pairwise distances within `sense_radius` (single-pass slot→particle index map); τ_env proxy uses true frame-to-frame neighbor signal deltas.
4. ~~No output serialization~~ **DONE 2026-12-26**: `TimescaleTracker::dump_jsonl()` writes per-snapshot JSONL (`SCAD_TIMESCALE_OUT` env var, cadence = sampling_interval).

**First results (2026-12-26):** 8 seeds × 1400 frames → [results/p3_emergence_probe/REPORT.md](results/p3_emergence_probe/REPORT.md). Headline: r_i median ≈ 1.09 — clone nesting produces no per-level loop-time slowdown absent a size gradient (structural clarification of what P3 needs); m_i median ~3 outside the ~2× tolerance but within known slot-reuse/heavy-tail bias; verdict INCONCLUSIVE-TOWARD-NOT-EMERGENT under this proxy. Note: sandbox OOM-kills particle-brain runs beyond ~1400–2700 frames regardless of instrumentation (pre-existing), hence short-run × many-seeds design.

**What would make it functional:**
1. Modify lifecycle.tick() to return Vec<(child_slot, parent_slot)> on clone/birth events → feed into tracker.record_lineage()
2. Populate spatial_neighbors from existing build_grid output in sim.step() before calling tracker.step()
3. Add TimescaleSummary serialization (JSON line per frame or periodic snapshot) compatible with formal/s1_s4_hierarchy_sim.py input format
4. Run baseline simulation + measurement mode; compare m_i distributions against Murray-derived r_i estimates

**Value proposition:** Even without full biological validation, particle-brain instrumentation answers: "Does self-similar timescale structure EMERGE naturally from nested adaptive systems with genome-copy inheritance?" If yes → strengthens P3 plausibility (mechanism exists in synthetic system). If no → suggests either my definition of "level" needs refinement OR biology uses different mechanism than genome-copy nesting.

---

## Recommended Next Steps

### Immediate (This Week)
1. **Send the three outreach emails** from OUTREACH_DRAFT.md to Laughlin/Ito, Jung/Walker, Koch/Tononi. Each asks specifically for τ_env or paired τ_intrinsic/τ_env data at matched hierarchy levels. Even negative responses narrow search space.

2. **Decide on particle-brain gitignore policy.** Options:
   - (a) Force-add timescales.rs + modified sim.rs/lib.rs/Cargo.toml despite .gitignore exclusion → preserves work in repo history
   - (b) Move instrumentation to separate non-gitignored directory (e.g., `p3_instrumentation/`) as standalone Rust crate depending on particle-brain as path dependency
   - (c) Leave local-only; document design decisions in this file for future reference

### Short-Term (2-4 Weeks)
3. **If any researcher responds positively** with relevant data → extract their τ_env estimates, compute preliminary m_i bounds, update docs/17 tolerance spec section with actual biological numbers instead of assumed jitter models.

4. **Complete particle-brain instrumentation** regardless of outreach response: wire lineage detection + spatial neighbors + output serialization. Run baseline simulation to characterize what m_i distribution looks like in synthetic nested system WITHOUT explicit timescale tuning. This becomes internal proof-of-concept for docs/17 S-series simulations but grounded in actual dynamical emergence rather than prescribed parameters.

5. **Systematic literature extraction** beyond Murray 2014: search for ALL papers reporting per-area integration windows with quantitative values (not just directional claims). Build database of r_i estimates across species/modalities/tasks. Look specifically for studies that measured BOTH intrinsic timescales AND environmental-change-timescale proxies (even indirectly via scrambling experiments like Honey et al. 2012 TRW work).

### Medium-Term (1-3 Months)
6. **If literature synthesis shows m_i ≈ 1 is plausible** → proceed with Option B full implementation + run particle-brain hierarchy experiment comparing coupled vs uncoupled timescale regimes (analogous to docs/17 S1-S4 but in synthetic substrate).

7. **If literature synthesis shows m_i deviates systematically** → P3 may need revision before building further on top of it. Consider alternative scaling mechanisms or refined definition of "level." Document negative result honestly per falsification-first methodology.

8. **Contact additional researchers if initial outreach yields no response after 2 weeks.** Expanded target list: Ralf Jung (cerebellum), Mark Walker (cerebellar timing), Simon Laughlin (fly vision), Marcus Ito (fly visual hierarchy), Christof Koch/Giulio Tononi (IIT scale-invariance perspective), plus anyone publishing on cortical timescale hierarchies in last 2 years.

---

## Key Insight from Sarkar & Howard 2026

The computational paper demonstrates that **scale-invariant hierarchical processing windows emerge naturally** when:
1. Local circuits have heterogeneous (log-spaced) time constants within each region
2. Global architecture has scale-invariant priors (geometric eigenvalues, translation-equivariant convolutions)
3. Task structure itself is hierarchically organized across timescales

This maps directly onto P3's requirement: if biological hierarchies satisfy these conditions, self-similar timescale co-scaling emerges without explicit per-level tuning of τ_env/τ_loop ratios. It suggests P3 might be an emergent property rather than a separately maintained postulate — which would strengthen confidence while also reframing what "measurement" means (we'd be testing for emergence conditions, not directly measuring m_i).

**Action item:** Read Sarkar & Howard 2026 fully; determine whether their scale-invariance priors correspond to anything measurable in biological data or are purely architectural assumptions. If the former → look for those signatures in existing datasets. If the latter → P3 remains an empirical premise requiring direct measurement regardless of computational plausibility.

---

## Honest Assessment of Probability P3 Holds Biologically

Based on current evidence:
- **Structural pattern matches** (timescales increase along hierarchy across species/modalities) ✓
- **Quantitative ratio consistency unknown** (no published m_i measurements exist) ?
- **Emergence mechanism plausible** (Sarkar & Howard show it can happen computationally) ~
- **Direct empirical test feasible** (researchers have relevant data; particle-brain infrastructure ready pending wiring) ✓

**Best guess:** P3 holds approximately within ±20% per level for some biological hierarchies (likely cerebellum given explicit modular structure), breaks down for others (cortex may be too heterogeneous or environment-dependent). This partial validity would still support SCAD's core claims about nesting preserving quality up to a critical depth, consistent with docs/17 analysis showing mild mismatch (m=0.95) never bites within real 5-7 level brains while severe compression (m≤0.8) does.

**What would change this assessment:** Any researcher response providing actual m_i data points, especially from systems where both τ_intrinsic and τ_env were measured at matched levels. Even one clean measurement shifts probability substantially in either direction.
