# SCAD Citizen-Science Experiments — Household & Backyard Protocols
### Testable predictions from docs/20 (SCAD theory) with kitchen-table tooling

*Companion to docs/35 (data opportunities, re-analysis only), P3_MEASUREMENT_PLAN.md (researcher/lab track), and docs/30_wetlab_onepager.md. These are the **collection-side** analog: protocols a motivated non-specialist can run at home or outdoors with phone + kitchen tools. Every experiment states its falsifier in advance, per corpus discipline (docs/32 epistemic stance; nothing here is endorsement of SCAD — each entry is a hypothesis labeled for testing).*

---

## Design principles borrowed from the corpus

1. **Manipulate α = τ_env/τ_loop directly.** The theory's central regime parameter is environmental-change time over loop time. Every good citizen experiment turns one knob (depletion rate, patch-refresh interval, flicker period) while holding the organism constant.
2. **Use anchors already in hand.** docs/36 validated yeast τ_loop ≈ 3 h across ten depletion rates — that's a *published-free* anchor for design math. Study-7b says per-level ratio measurements must resolve better than ~2× to matter; protocols below are built so a single season of data hits that bar on at least one nesting pair (CS-6).
3. **Binary or bounded readouts.** Smartphone turbidity, weight loss, catch/miss counts — no lab instruments. Power is modest but the falsifiers are sharp: we're testing for *qualitative regime changes* near α→1 and *ceiling curves*, not small effect sizes.
4. **Pre-register the null.** Each protocol lists what a negative result would localize (W1 vs W2 vs substrate), matching docs/30's "we report it whichever way it comes."

---

## CS-1 · Kitchen yeast α-ladder — *the flagship* (cellular scale, strongest anchor)

**Theory tested:** P4/W1 functional-loop condition + A4-analog prediction: response timing **and variability** degrade as α→1; below 1 the level freezes while its target drifts. docs/36 already showed clean CV separation at α=1 for galactose induction in a lab — this is the household replication with *different* sugar regimes and turbidity readouts, i.e., an independent substrate check of the same threshold prediction.

**What it tests concretely:** whether allocation-switch timing (here: growth-phase transition visible as turbidity/CO2 curve shape) becomes bimodal or high-variance near α=1 when τ_env is set by sugar depletion rate — and whether very fast depletion (α<1) produces the predicted *freezing* (flat, non-responsive curves).

**Tooling:** active dry yeast (~5 g packet), white sugar, clear jars/bottles with lids, kitchen scale (0.1 g precision ideal; 1 g fine), balloons or zip-bags + ruler for CO2 volume, smartphone flashlight + any light-meter app (or phone camera in a dark box pointed at the jar) for turbidity proxies. Optional: bread machine as constant-temperature incubator (~30 °C).

**Procedure:**
1. Prepare parallel yeast suspensions at sugar concentrations spanning the W1 boundary (design math from sandbox calc, τ_loop ≈ 3 h anchor):
   - 2 g/L → depletion ~0.8 h → **α ≈ 0.25** (expect freezing)
   - 5 g/L → ~2 h → **α ≈ 0.67** (near-boundary; expect max variability/bimodality)
   - 10 g/L → ~4 h → **α ≈ 1.3**
   - 20 g/L → ~8 h → **α ≈ 2.7** (expect tight, early switching)
   Keep yeast density, temperature, volume identical across jars; ≥6 replicate jars per concentration; run at least 2 independent batches on different days.
2. Log turbidity every hour (photo in standardized dark box with flashlight behind jar → same phone settings each time) and/or balloon circumference daily. Record wall-clock times of visible phase changes.
3. Analyze: switch-time coefficient of variation per concentration; look for a variability peak at α≈1 and flatness below it. ~20–90 observations per group is adequate for these qualitative contrasts (power check in sandbox: two-proportion detection needs tens, not thousands).

**Falsifier:** if timing/variability shows no structure near α=1 across concentrations — or variability *increases monotonically* with depletion speed without a threshold — the A4-analog prediction fails on this substrate and docs/36's CV separation was dataset-specific. Report either way; a clean null here is as informative as the lab result because it decouples "α threshold" from "galactose network."

**Pitfalls:** temperature drift (biggest confound — same room, not windowsill); evaporation (lids on, weigh jars daily and top up with measured water to keep concentration honest); yeast lot variation (same packet brand across batches).

---

## CS-2 · Physarum patch allocation — *resource-budget argmax + path memory* (cellular-scale organism)

**Theory tested:** the core object — allocation under a resource budget scored against outcomes — in an organism with no neurons; plus trace-like persistence (N3's "memory that travels along used paths" as a behavioral analog).

**What it tests concretely:** whether the plasmodium reallocates biomass toward higher-value patches *in proportion to* their value after moves, and whether repeated patch layouts produce route shortcuts/habitation faster than naive geometry predicts — i.e., outcome-scored allocation rather than random exploration.

**Tooling:** unflavored gelatin (or store-bought agar plates if accessible), oat flakes, plastic food containers with lids (~15 cm square), flashlight (Physarum avoids light — use for gentle steering), kitchen scale, ruler + phone photo per day.

**Procedure:**
1. Pour a gelatin plate in a container; place 4–6 oat patches at fixed positions. Let the plasmodium colonize ~3 days (buy Physarum culture online — many mycology suppliers ship them dormant and safe).
2. **Budget manipulation phase:** remove half the oats from two patches after colonization. Photograph daily; measure occupied area per patch by photo overlay (free apps fine) or grid counting on printed graph paper under the plate.
3. **Prediction check:** does reallocation toward remaining high-value patches track *value ratio* within ~2×? Compare against a no-allocation null (random walk simulation, 10 lines of Python — we can supply code).
4. **Memory phase:** after 2 weeks of identical layout, test whether the plasmodium crosses between two food sources via shorter known routes when forced around an obstacle (classic Physarum maze result — replicate with your own mazes and record traversal counts per route over days; expect decreasing repeats = trace decay analog).

**Falsifier:** if reallocation is proportional to patch *area* not value, or shows no route-learning across trials beyond geometric shortening, the "scored against outcomes" clause adds nothing over passive diffusion for this organism.

---

## CS-3 · Daphnia/brine-shrimp flicker sweep — *direct W1 boundary at second-scale loops*

**Theory tested:** α<1 channel closure with a fast loop (τ_loop ~ seconds) — the cheapest living system where you can *manipulate environmental change speed by minutes*, not weeks. If tracking fails below some critical flicker period, that's a measured W1 wall in a wild-caught animal.

**What it tests concretely:** whether phototactic/vertical response reliability collapses at a flicker frequency comparable to 1/τ_loop — locating the boundary empirically instead of assuming α₀>1 (docs/20 calls this "an assumption, not a theorem").

**Tooling:** daphnia from any pond water collection or pet-store culture; jar + flashlight app with adjustable brightness (many have strobe/flicker modes) or a phone-mounted metronome tapping the jar base; stopwatch; smartphone slow-mo video if available.

**Procedure:**
1. Fix one flicker frequency per session: sweep 0.5, 1, 2, 4, 8 Hz (and steady light as control). 3–5 animals per frequency, ≥3 sessions on different days to average animal-to-animal noise.
2. Score binary response within a fixed window after each flicker onset (move toward/away/up-down). ~30 trials per frequency gives usable proportions at the qualitative level.
3. Plot reliability vs log(flicker period); look for a drop-off where period ≈ behavioral latency (~1–3 s) — that's your α=1 crossing, measured not assumed.

**Falsifier:** if response reliability is flat across frequencies (animals track everything or nothing regardless of τ_env), then either the loop isn't flicker-sensitive at this scale or W1 closure doesn't manifest as graded tracking loss here — a real result about where the wall sits for fast loops.

---

## CS-4 · Aphid–plant natural field station — *long-horizon α monitoring* (near-natural)

**Theory tested:** P3 in an unmanipulated system: does allocation behavior shift when environmental change speed crosses from trackable to not? Here τ_env = leaf-state-change time (wilting/defense induction, hours–days), τ_loop ≈ aphid probing cycles (~minutes). Sandbox estimate α ~ 70 — deep inside the safe regime; the experiment earns its keep by *perturbing* that ratio.

**What it tests concretely:** whether aphids on a potted plant (broad bean or nasturtium are classic hosts) shift colony allocation after you change water/heat supply — and whether recovery tracks the *rate* of environmental change, not just its size. A second pot serves as control with unchanged conditions.

**Tooling:** two identical potted plants, aphids from a garden (or buy online), phone macro lens clip or close-focus camera mode, tape measure + graph paper for leaf-area scoring, calendar-style log sheet.

**Procedure:**
1. Baseline week: photograph both colonies daily; count aphid clusters per leaf section.
2. Perturbation phase A (fast): withhold water from pot 1 → expect wilting over ~24–48 h (τ_env ≈ hours). Log colony behavior hourly for the first day via photos.
3. Perturbation phase B (slow, matched magnitude if possible): gradual daily water reduction over a week — same total change, τ_env stretched ~7×. Compare allocation-shift curves: SCAD predicts shift timing/quality tracks τ_env regime; mismatch between A and B at equal endpoint stress is the signal.
4. Continue 2–3 weeks to see recovery (does allocation return as leaf state stabilizes?).

**Falsifier:** if shift dynamics are identical across fast/slow perturbations of matched magnitude, environmental-change *rate* carries no information for this loop — weakens the α framing at organism-adjacent scale. Note honestly: n=2 plants is anecdotal-grade; frame it as a pilot feeding CS-6-style coordination (find other households with the same plant + aphids and pool).

---

## CS-5 · Standardized human catch protocol — *W2 quality wall, not speed* (self-as-experiment)

**Theory tested:** docs/18's headline: catching is κ-reduction, gated by a quality wall with a predicted **maximum catchable throw speed**; and W4 timing-gate behavior on discrete all-or-nothing tasks. Also P-SEM-1 flavor: task polysemy should bind at W2 before W1.

**What it tests concretely:** whether miss rate is better explained by *arrival-time margin* (throw speed × distance, a proxy for budget compression) than by raw reaction time — and whether an age/skill ceiling curve exists that practice shifts downward (W2 is trainable; W1 isn't).

**Tooling:** tennis balls or crumpled paper balls (standardize mass/size across participants!), tape measure, smartphone slow-mo video (30–120 fps), stopwatch app. Two experimenters: thrower and scorer.

**Procedure:**
1. Fixed protocol per participant: throws from 2 m and 4 m at three speeds (~"gentle", "normal", "hard"; verify with phone video + frame counting, target ±10% speed consistency). 30 trials per cell; score catch/miss blind to hypothesis order (scorer doesn't know which condition is which until after scoring — cheap blinding!).
2. Also record simple reaction time on a separate tap task as the "speed" control.
3. Analysis: logistic miss-rate vs arrival margin per participant; fit ceiling curves. Prediction: misses cluster where arrival < ~250–400 ms (visuomotor loop budget), and *practice reduces the ceiling speed* while leaving reaction time roughly flat — that dissociation is W2, not W1.

**Falsifier:** if miss rate tracks reaction time uniformly across speeds/distances with no margin threshold, or practice shifts RT but not catch ceilings, docs/18's quality-wall account loses its behavioral signature at this resolution. Pool ≥30 participants via any community (school, club, online) for the ceiling curve to mean anything; per-person data alone is noise.

---

## CS-6 · Ant bait-patch refresh intervals — *the P3 nesting anchor nobody has* (colony↔individual scale pair)

**Theory tested:** this is the one that attacks Study 7's open gap directly: L1→L2 m_i measurement with *measured* τ_loop and τ_env at matched levels. docs/35 §2.1 proposal 3 and Study-7b both flag insect individual-loop times as ASSUMED anchors — a backyard protocol can supply them.

**What it tests concretely:** how colony-level traffic reallocation (τ_env proxy: patch refresh interval) tracks individual foraging loop time (~minutes), and whether the crossover point where colonies stop re-optimizing matches P3's k-timescale prediction rather than arbitrary observer choice of "colony timescale."

**Tooling:** ant bait stations = sugar-water dots (1–2 drops on paper/cardboard, standardized drop volume via pipette or eyedropper), fixed photo grid (tape corners in place; phone camera mounted on a small tripod or stacked books for identical framing every hour).

**Procedure:**
1. Pick one active trail network near food sources. Place 3 bait dots at known distances from the nest entrance, photographed hourly.
2. **Refresh sweep phase:** run three weeks with refresh intervals of 6 h, 24 h, and 72 h (randomize dot positions weekly to control location effects; count ants per photo — free counting apps or manual tally).
3. Estimate τ_loop empirically: from video/photo cadence, time individual round-trips nest→bait→nest on the nearest dot (~minutes expected; this is the *measurement* Study 7 lacks).
4. Compute m_i = (refresh interval)/(individual loop) per regime and compare against the colony-level reallocation lag you measured — does traffic re-optimize within ~k loops of each refresh, or only after many? The ratio's proximity to 1 (within the ±0.28 log tolerance from Study-2!) is a genuine P3 data point at L1→L2.

**Falsifier:** if colony reallocation lag is constant across refresh intervals (ignoring τ_env entirely), or m_i sits far outside ~2× with tight error bars, that's the first *measured* per-level ratio — either direction is publishable-adjacent and directly updates Study 7b's anchor table.

---

## CS-7 · Classroom patch-foraging simulation — *synthetic dry run of the W1 shape* (pipeline validation; no humans)

**Theory tested:** the qualitative regime structure W1/P4 predicts near α→1 — timing variability peaking at the boundary zone and freezing below it — reproduced on a simulated substrate where every constant is known. This tests no biology: it tests whether our *analysis conventions* recover the predicted shape from tidy data, giving CS-1/CS-3/CS-6 a dry-run harness before real submissions arrive.

**What it tests concretely:** whether an implementation of the composite loop (docs/20: 𝒰 = Eval ∘ Sample ∘ Integrate — Integrate as EMA belief over τ_loop ticks from noisy readouts, Sample as categorical candidate draws at temperature τ_s, Eval as a retrospective commitment gate θ_pred plus surprise-gated belief correction) exhibits CS-1's design-math signatures when only the field refresh interval R = round(α·τ_loop) varies across an α ladder {0.25, 0.67, 1.3, 2.7}, with all organism constants held fixed (CS-1 discipline: vary τ_env, hold τ_loop).

**Tooling:** `scripts/cs7_classroom_sim.py` — pure numpy/pandas/matplotlib; no equipment, no humans. Writes tidy CSVs to `citizen_demo_data/` and DEMO-labeled plots + summary to `citizen_results_demo/cs7/`, matching citizen_analyses.py conventions.

**Procedure:**
1. Run `python scripts/cs7_classroom_sim.py --seed 42` (any seed; qualitative shape should be stable across seeds — check two or three).
2. Verify the three pre-registered signatures in DEMO_summary.txt: (a) α=0.25 frozen/sparse — near-zero switches and lowest tracking accuracy; (b) CV of inter-switch intervals peaks inside the 0.6–1.4 band and drops sharply at α=2.7; (c) nesting panel shows variance collapse from individual children to classroom means at every α (docs/20 claim 3).
3. Power rule: inter-switch-interval CV is reported only with ≥10 pooled intervals; below that, timing statistics are not meaningful — same coarse-readout discipline as CS-1..6.

**Falsifier:** if the CV-vs-α curve is monotonic across seeds (no boundary-zone peak), or the low-α group switches *more* than mid-α groups (freezing fails to emerge from evaluation staleness), then either the loop implementation diverges from docs/20's description, or W1's qualitative shape is not recoverable even on a substrate with fully known constants — localize to implementation-vs-premise before touching real data. A negative result here indicts the harness, not biology (docs/32 stance).

**Scope note:** simulation-only by design. The classroom-game variant with actual children stays out of scope for this document: human-subject research involving minors requires formal ethics review and consent procedures that no sandbox tool substitutes for; if ever pursued it would be education/demonstration, not data collection on the theory.

**Seed-stability audit (8 seeds × 12 children/group; v1.1 → v1.3):** pre-registered signatures were tested across three Eval operationalizations — per-tick surprise gate (v1.1), EMA-gated kicks (v1.2), hard reliability gate on commitment, S_MAX_SURPRISE=0.4 (v1.3; superseded by v2 below). Pass counts of 8: frozen@α=0.25 scored 6/8 → 2/8 → 4/8; tightest-CV@α=2.7 scored 5/8 → 4/8 → 4/8; mid-band CV reportable per seed was always 8/8 but **does not survive pooling** (mid-group pooled CVs flat within ~0.97–1.04); acc-lowest@α=0.25 passed only 2/8 in every version — though *pooled* accuracy rises monotonically with α (0.36 → 0.46), consistent with W1's low-α degradation, the per-seed check was underpowered at n=12 children.

**Localization:** this fires the implementation-vs-premise branch of the falsifier above. Freezing is marginal by construction in this parameterization: belief hover std ≈ 0.09 (EMA of σ_obs=0.25 over W=8 ticks) sits ~1.5σ from the switch threshold (b≈0.73), so noise excursions and kick diffusion occasionally clear θ regardless of gate design — a hard on/off reliability gate cannot fix a distance problem. v2 design implication: freezing likely requires *reliability-scaled* commitment thresholds (θ_pred rising with sustained surprise) rather than binary gating; recorded here as the next diagnostic, not tuned into green per docs/32. Artifacts on disk were regenerated with the current (v2) code at seed 42 for consistency; no version across v1.1–v2 reproduced all four signatures robustly, so CS-7 currently validates the *pipeline and analysis conventions* — not W1's full qualitative shape.

**v2 pre-registration (reliability-scaled commitment):** one mechanism change — replace v1.3's binary surprise gate with continuous scaling of the commitment threshold itself: θ_eff = θ_pred·(1 + slope·max(0, surprise − s_floor)) with the slope constant fixed at 4.0 and s_floor=0.3 (surprise noise floor under trustworthy eval; both fixed across groups per CS-1 discipline). Rationale from docs/20: when τ_env ≪ τ_loop the retrospective grading is uninformative, so the evidence required to break commitment should rise with grading unreliability rather than switching off at an arbitrary cutoff. *Expected outcomes (stated before running):* frozen@α=0.25 pass count improves over v1.3's 4/8 (target ≥6/8); tightest-CV@α=2.7 preserved; the boundary-zone CV peak may or may not emerge — that is the open question this run exists to answer, not a guaranteed outcome. *Falsifier:* if frozen pass count does not improve over v1.3, reliability scaling is insufficient and freezing should be re-derived at theory level (which docs/20 clause actually produces it?) rather than patched again; if α=2.7 tracking degrades below mid-α groups, the scaling cost is too high → recalibrate floor/κ once within a documented range or abandon v2. Either outcome localizes the next move; neither is tuned into green per docs/32.

**v2 observed (8-seed sweep):** reliability scaling did NOT improve freezing — frozen@α=0.25 passed 3/8, below v1.3's 4/8 and far short of the ≥6/8 target; tightest-CV@α=2.7 unchanged at 4/8; pooled statistics near-identical to v1.3 (sw/child 1.56 vs 1.45 at α=0.25, acc ordering preserved). The first falsifier branch fires: per docs/32 no further calibration patching will be done on this mechanism. Mechanistic reading: θ_eff rises only above s_floor, but switch leakage happens exactly in the windows where belief penetrates a zone (gaps up to ~2.4 ≫ any plausible θ_eff) — raising the bar does not change the ~1.5σ excursion geometry that produces the leaks.

**Localization for theory-level work:** freezing is not recoverable by threshold mechanics on this substrate; v2 is abandoned as an implementation patch, not declared a failure of W1. Re-derivation should ask which docs/20 clause actually produces it — e.g., whether commitment strength must scale with *accumulated* evidence over τ_loop rather than instantaneous surprise, or whether single-tick retrospective comparison is too generous an evaluator for W1-style freezing to emerge at all. Recorded as open questions, not conclusions.

---

## CS-8 · Tactile Catch Duo — *a touch-only channel inside a coupled loop* (CS-5's successor: two people, no sighted catcher)

**Theory tested:** the same W2 quality wall as CS-5 (docs/18), but with vision removed from the catching side and replaced by a deliberately bandwidth-starved **tactile communication channel**: one partner guides the other using only tap codes on their hand. This is the corpus's first human-pair protocol that measures *communication allocation* rather than single-agent budget compression: two coupled loops sharing one noisy, low-bandwidth evidence stream.

**What it tests concretely:** (1) whether a touch-only signal carries decision-relevant information at all — do cued throws beat uncued "blind" throws for the blindfolded catcher?; (2) whether the channel supports **inhibition**, not just speed — on feint trials (sustained press = hold), does the catcher learn to withhold response, and how fast?; (3) whether CS-5's arrival-margin ceiling structure survives degraded sensing, where margin is set by auditory/tactile latency instead of vision.

**Tooling:** one soft ball per pair (beanbag or crumpled paper — standardize across pairs), a blindfold or scarf, an open space. No electronics required beyond the phone used to record trials; slow-mo video optional for speed verification exactly as in CS-5.

**Procedure (pre-registered tap code):**
1. Catcher A is blindfolded and stands facing thrower-guide B at ~2 m, one hand raised palm-up toward B as a shared "signal pad." B may see everything; A sees nothing.
2. Before each trial B touches A's raised hand with exactly one of five pre-registered patterns: **no touch** = blind throw (A gets zero information); **1 tap** = gentle (~3 m/s underhand); **2 taps** = normal (~6 m/s); **3 taps** = hard (~9 m/s); **sustained press ~1 s, then release without throwing** = HOLD feint — A must not react or reach.
3. 20 trials per condition in randomized order (100 total) per pair-session; run 4–6 sessions across days as blocks so learning curves exist. Swap roles mid-study and record which direction each block ran (`role_block`), to check the channel works symmetrically — a guide who can only signal well in one body orientation is itself a finding.
4. Scoring per trial is binary: `caught_0_or_1` = ball caught on throw trials; **correctly withheld** (no reach/flinch before B's release) on HOLD trials. One row per trial, submitted as CSV — schema identical in spirit to CS-5's.

**Analysis:** catch rate by cue type with block-wise learning slopes; information gain Δ = mean(cued gentle/normal/hard catch rate) − mean(blind catch rate); hold-withholding accuracy vs chance (0.5). `scripts/citizen_analyses.py cs8` prints the verdict lines.

**Falsifier:** if blind throws are caught at least as often as cued ones (Δ indistinguishable from zero with overlapping intervals), or HOLD withholding sits near 0.5 regardless of practice, then a bandwidth-starved touch channel contributes nothing measurable to this coordination loop — either the catcher's peripheral audition already dominates and taps are noise by comparison, or communication allocation is not where this task's bottleneck lives. Both outcomes localize: first indicts "more signals = better coupling" as a design premise; second says inhibition here is sensory-latency-bound, not evidence-bound. Pool ≥10 pairs before any verdict line means anything — per-pair data alone is noise (same discipline as CS-5).

**Relation to CS-5:** CS-8 keeps CS-5's speed ladder and binary readout but deletes the sighted-catcher assumption and adds a second agent plus an action-gating condition. A pair that runs both protocols gets the cleanest dissociation available at household scale: same arms, same balls — only the sensing channel and the presence of a signaling partner change.

**Power (simulation-backed, run before recruitment):** trials are nested in pairs, so *pair count* is the effective sample size; analysis aggregates to one pair-mean per condition and uses paired tests. Monte Carlo (4000 reps/cell, α=0.05 two-sided): information gain Δ=0.15 reaches 78% power at 6 pairs with only 40 trials/condition/pair, 98% at 10 pairs; Δ=0.20 is ≥96% power from 6 pairs up. The feint arm (hold accuracy vs chance) needs ~8–12 pairs for ≥82–97% power at a true rate of 0.65–0.75 with 40 hold trials/pair. Block-wise learning slopes over only 4–6 points are underpowered by construction — report them descriptively or as a mixed-effects block trend, never as standalone verdicts. **Recruitment target: ≥10 pairs** (matches the CS-5 pooling discipline); below that, every line is descriptive.

**Operational scoring for feints (the one subjective cell):** a "flinch" = the blindfolded catcher's free hand or torso crosses toward the ball path *before* B's release; score from slow-mo video when available, otherwise two independent scorers watching live and disagreeing trials go to video review. Define this before session 1 runs — pre-committing the criterion is what keeps the inhibition arm honest.

**Novelty positioning (honest):** touch-only guidance itself has prior art (vibrotactile sensory substitution, haptic teleoperation cues, blindfolded catching with auditory feedback), so CS-8 claims no new phenomenon. What it adds: (1) an *inhibition* condition — measured learned non-response through a bandwidth-starved tactile channel, where the literature mostly measures detection/recognition accuracy; (2) zero-equipment citizen scale with a pre-registered falsifier tied to docs/18's quality wall under degraded sensing; (3) role-swap direction control. A null Δ is itself publishable-adjacent: it would localize peripheral audition as dominating the loop and indict "more signals = better coupling" as a design premise.

---

## Coordination & data submission

- **Format:** CSV of raw counts/timestamps + protocol ID (CS-n) + environmental notes (temperature, weather for CS-4/6). One shared spreadsheet or GitHub issue per experiment; we can supply analysis notebooks so participants only submit tidy data.
- **Recruitment:** mycology groups (CS-2), pond-biology clubs (CS-3), anting/garden forums (CS-6), schools and maker clubs for CS-5's participant pool, sourdough communities for CS-1 (they already keep fermentation logs — the yeast ladder slots into existing practice). CS-8 recruits from the same two-person pools as CS-5 (partners/friends who will run sessions together) but needs no equipment beyond a ball and a blindfold.
- **Ethics/safety:** all four organisms are common non-hazardous species; release pond water/aphids after study where local rules require; no wild vertebrates involved anywhere. State plainly in any public writeup that these are *pilot-scale regime probes*, not validation — the corpus's own honesty standard (docs/32) applies to our outreach too.
- **Priority order:** CS-1 first (strongest existing anchor, cheapest), then CS-6 (highest theoretical payoff: it measures a number the theory currently lacks entirely), CS-5 in parallel (needs people, not equipment), CS-8 right behind CS-5 on the same recruited pairs (zero extra recruitment cost — one session can run both protocols). CS-7's simulation harness runs anytime at zero cost and needs no recruitment — use it to rehearse analysis before any real submission lands.

## Honest caveats

- Household readouts are coarse; every protocol is designed so its falsifier fires on *qualitative* regime structure (thresholds, ceilings, bimodality) rather than small effects. A null here localizes a premise — it does not refute the formal core, which lives in `formal/`.
- τ_loop estimates for CS-3/4/6 organisms are order-of-magnitude priors from general entomology/limnology; the protocols' first job is to *measure* them, so treat published numbers as design inputs only.
- None of these tests consciousness or experience — per docs/20 §6 they probe where persistent self-modeling can exist and how robustly, which is all SCAD claims structurally.

## Artifacts (added after first pass)
- Participant-facing one-pagers: [docs/citizen_onepagers/](citizen_onepagers/) — plain-language recruitment sheets, one per experiment, ready to paste into a forum post or hand out at a club meeting. They contain no theory jargon and lead with the doable task.
- Analysis toolkit: `scripts/citizen_analyses.py` — reads tidy CSVs (schema documented in each one-pager's "What you submit" box), produces per-experiment plots + summary stats, and prints pre-registered verdict lines from docs/47. Run `python scripts/citizen_analyses.py --demo` to see it work end-to-end on synthetic data clearly labeled DEMO (never mix demo output with real submissions).
- Tidy-data schemas are identical in spirit across experiments: one row per observation, an ID column, a condition column, and either a count or a 0/1 outcome. Analysis code is supplied so participants only ever submit the spreadsheet.
- Recruitment posts (community-tuned): [docs/citizen_outreach/](citizen_outreach/) — seven paste-ready drafts, one per experiment including CS-8, with `[SUBMISSION LINK]` placeholders to fill once forms are live.
- Submission templates + header validator: `submission_templates/` and `scripts/check_submission_templates.py` (run against any directory; prints exact missing columns per file).
- Intake pipeline design: [docs/citizen_intake_spec.md](citizen_intake_spec.md) — Google Forms "form first, sheet second" pattern: registration + consent + file-upload form per experiment, participant-filled Sheet copies exported as CSV, coordinator validation → analysis → results-by-email loop. Includes build checklist (§8) and privacy notes (§7).
- Simulation harness (CS-7): `scripts/cs7_classroom_sim.py` — synthetic α-ladder dry run writing tidy CSVs + DEMO plots; pre-registered signatures and falsifier in docs/47 CS-7 above.
