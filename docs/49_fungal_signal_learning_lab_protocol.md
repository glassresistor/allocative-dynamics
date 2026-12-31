# Fungal Signal Learning — Lab Protocol (One Page)
### Can a fungal allocation loop learn ritual-timed signals? Bundling, credit assignment, and entrainment

*Companion to docs 20/47; distilled so a mycology lab can execute it without reading SCAD theory. Evidence-status legend: ✅ proven/verified in controlled setting · 🧭 hypothesis, testable · ❌ falsified here.*

---

## 1. The claims being tested (plain language)

Prior simulations (`scad_hyphal_regimes.png`, `scad_hyphal_summary.png`; Parts A–C of this thread) predict that **scheduled human ritual signals — fire, vibration/dance, offerings — are strong enough to be learned by a fungal-style allocation loop**, with component-level credit assignment possible only when components vary independently. Three predictions, each testable here:

- **P1 (history dependence):** prior exposure modulates later response beyond acute stress physiology.
- **P2 (bundling asymmetry):** stereotyped co-occurring signals are encoded as one composite cue; independent variation permits component recovery (our C2 result: bundled ρ identical across components = +0.62 each; separated ρ = 0.40–0.51).
- **P3 (entrainment):** allocation phase-locks to *predictable* pulse schedules even when total energy is matched aperiodic.

**Binary question for the lab:** does a fungal culture respond differently to a signal it has experienced before, in a pattern that depends on how components were bundled during training — or is every response an acute stress reaction?

---

## 2. Organisms and facilities

| Role | Species | Why |
|---|---|---|
| Model basidiomycete | *Pleurotus ostreatus* / *Agaricus bisporus* | Fast, reproducible fruiting induction on defined media |
| Pyrophilous reference | *Pyronema domesticum* or *Mycena* sp. | Documented post-fire fruiting; heat/charcoal cue responsive |
| Clock/entrainment control | *Neurospora crassa* (+ clock mutants) | Known circadian machinery; mutants = negative controls for P3 |

Defined agar plates (mesocosm soil variant optional). ≥15 biological replicates per group; plates randomized within incubator.

---

## 3. Stimulus apparatus and calibration

| Channel | Delivery | Calibration target |
|---|---|---|
| Fire cue | Charcoal amendment (0.5–2% w/w autoclaved char) + brief heat shock if needed | Charcoal % documented; pyrophilous positive control run first |
| Vibration/dance | Shaker or piezo transducer under plate: 4–7 Hz band (stomping), plus drum-like acoustic component via speaker | Accelerometer-measured g-level at dish base; dB at colony position |
| Offering/deposit | Nutrient bolus buried adjacent to colony edge | Mass/position logged per plate |

Run a **stimulus-only sham arm** (apparatus on, no amendment/vibration delivered) to control for handling and vibration artifacts.

---

## 4. Design A — Factorial screening (2³)

Fire × Vibration × Offering, all 8 combinations including all-absent control. Readouts: radial growth rate (mm/day), fruiting induction % by day 30, sporulation counts. Purpose: establish per-channel effect sizes Δ in σ units before the credit-assignment experiments; compare against predicted ceilings (fire ≈3σ → ρ_max 0.98; vibration ≈1.5σ → 0.93; offerings ≈1σ → 0.86).

---

## 5. Design B — Bundling / credit assignment (**the key experiment**)

**Training arms (≥20 cycles each, e.g., every other week):**
- F-only · V-only · **AB-simultaneous** · AB-alternating · naive control

**Test phase:** all trained groups receive F-alone, V-alone, and AB on fresh plates; measure fruiting induction.

| Training | Predicted test-phase pattern |
|---|---|
| AB-simultaneous | Non-additive / gestalt-like response to AB; poor component recovery (overshadowing) |
| AB-alternating or separated arms | Component-level responses recoverable (F and V each elicit their own signature) |
| Naive | Additive-by-default baseline for comparison |

This is the direct lab analogue of our C2 asymmetry and the Rescorla–Wagner overshadowing tradition. **If simultaneous training yields strictly additive component-specific responses, P2 is falsified** — credit assignment would not require independent variation in this system.

---

## 6. Design C — Entrainment / phase-locking (cleanest "learned signal" evidence)

- Periodic arm: pulses every 14 days for ≥8 cycles. Aperiodic arm: same total pulse energy, randomized intervals.
- Readout: fruiting induction timing relative to last pulse; **phase-lock index** via Rayleigh test on induction-time distribution.
- *Neurospora* clock mutants as negative controls (entrainment should weaken without intact clock machinery).

Phase-locking under predictability-only is the strongest available signature that allocation tracks signal *statistics*, not just stimulus presence.

---

## 7. Power and sample sizes

| Target effect | n needed (80% power, α=0.05) |
|---|---|
| ρ = 0.4 (correlation readouts) | ~48 independent cycles/events |
| ρ = 0.6 | ~20 |
| ρ = 0.9 | ~6–9 |

Design B/C use cycle counts, not plate counts: budget ≥20 training cycles per arm for ρ≥0.6 detectability; Design A needs only n=15–20 plates/group for medium effect sizes (Cohen's d ≈ 0.8+ expected from literature on acoustic stimulation).

---

## 8. Falsification and interpretation matrix

| Outcome | Verdict |
|---|---|
| No history dependence under matched acute stimulation | **Learning framing dead** — stress physiology only; SCAD trace story unsupported for fungi |
| History dependence present but decays faster than β/ν bounds predict (η < (2−ξ)/μ_max) | Trace parameters need retuning; P1 survives, calibration fails |
| AB-simultaneous training → additive component-specific responses AND separated arms fail to recover components in field analogues | Credit-assignment story wrong |
| Vibration ρ consistently ≪ predicted ceiling across ≥2 replicates | Dance channel too weak; prioritize fire/offerings |
| Phase-lock under predictable pulses, none under aperiodic matched energy | **P3 confirmed** — strongest single result for "learned ritual signal" |

---

## 9. Precedents (why this should work)

- Kobayashi et al. 2023, *Ecol Evol* — environmental vibrations promote fungal growth and fruit-body formation.
- *Trends in Biotechnology* 2026 review — targeted acoustic stimulation modulates fungal growth/metabolism; agricultural applications.
- Pyrophilous fungi reliably produce large post-fire fruitings across four continents (Forrest Ecol & Mgmt 2021 synthesis).
- Overshadowing/blocking in associative learning (Rescorla–Wagner tradition) — the theoretical basis for Design B's predicted asymmetry.

---

## 10. What this settles for the corpus

Success here converts 🧭 to ✅ for: (a) anthropogenic ritual signals as learnable fungal cues at ritual periodicities; (b) bundling-dependent credit assignment — a prediction no other system in the corpus tests this cleanly. Failure of P1 alone redirects effort to historical data mining (doc 50) for real-world ρ estimates without the learning claim.