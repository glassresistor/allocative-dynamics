# Study 17 — SP-4 groove wear: does use-dependent saturation set the interference bound?

**Prediction tested:** SP-4 (docs/48 §4) — repeated use of a path should reduce subsequent write fidelity on that path faster than uniform decay predicts, and this saturation should set N6's interference bound. Mechanism-level test in the digital_maps lattice; rules frozen before execution.
**Script:** `falsification_studies/study17_sp4_groove_wear.py` → `results.json`. **Date executed:** Dec 2026. **Verdict: NOT-SUPPORTED (all three signatures fail at every κ tested).**

---

## Model

digital_maps' mechanism verbatim — traveling eligibility trace $M_i \leftarrow \beta M_{i-1} - \nu M_i$, gated local update $w[i] \mathrel{+}= \eta G M[i]$ on used paths — plus a per-site cumulative-use counter $U_i$ incremented on every fired write, with use-dependent gain attenuation $\phi(U) = 1/(1 + \kappa U)$ ("worn grooves accept less new material"). Arms: κ=0 (uniform control ≡ digital_maps behavior), κ ∈ {0.5, 2.0} (wear). Five seeds per signature.

## Results under frozen rules

| Signature | Rule | Outcome |
| :-- | :-- | :-- |
| **S1** diminishing returns | wear-arm late/early increment ratio < 0.5× control at both κ, AND control still progresses late (ratio > 0.3) — *amended before verdict; original absolute bar mis-specified because the converging control arm has near-zero late increments by construction* | **FAILS** — but informatively: wear medians 0.030/0.035 vs control ~0.000 means wear arms show *weaker* diminishing returns than control, not stronger; final path mass caps at 10.0 → 8.79 (κ=0.5) → 6.0 (κ=2.0), i.e., wear does reduce total fidelity accumulated |
| **S2** relearning cost | reworn-path cycles-to-target > fresh-path cycles at both κ | **FAILS asymmetrically** — κ=0.5: fresh 19 vs reworn 81 (censored at MAX_CYC); κ=2.0: both censored at 81. The asymmetry is real where measurable but the censoring ceiling hides it at high wear |
| **S3** use-dependent interference bound | arm difference > 0.15 at some ρ AND nA-dependence differs between arms | **FAILS on all counts** — retention ≈ 1.0 in every cell (wear 1.02–1.08, control 1.00); no arm difference exceeds 0.15; no nA dependence anywhere |

## Honest reading

1. **SP-4's strong form is not supported at mechanism level.** In this lattice, cumulative use does NOT produce the predicted interference-bound effect: retention of task A after learning B stays ≈1.0 across the full ρ × nA grid in both arms. The geometric-overlap story (Study 5's collapse at intermediate ρ) is driven by route separation and target conflict, not by wear.
2. **But two weaker signals survived, recorded without verdict weight:**
   - Wear caps *total* fidelity accumulated on a path (final mass 10.0 → 6.0 as κ rises) — a saturation ceiling exists, just not the interference asymmetry SP-4 predicts.
   - At κ=0.5, relearning an erased-but-worn path took ≥81 cycles vs 19 for fresh — wear does impose a real retraining cost where measurable; the high-κ arm is censored and uninformative rather than negative.
3. **The S1 amendment matters:** my original bar assumed the control arm would show sustained late increments (>0.8 ratio). It doesn't — any converging update rule drives late increments to zero. The amended contrast (wear < 0.5× control) then failed in the *opposite* direction from prediction, which is itself evidence: wear attenuates writes uniformly across cycles rather than differentially favoring early over late.
4. **What this means for N6:** Study 5's intermediate-overlap collapse stands as the operative interference mechanism; SP-4's "wear sets the bound" hypothesis adds nothing at lattice scale and should be demoted in docs/48 §4 unless a biological substrate with genuine physical fatigue (e.g., MAP depletion kinetics, chromatin remodeling energy costs) shows use-dependence that this abstract gain-attenuation model misses.

## Upgrade paths

- Replace scalar gain attenuation with **trace-deposition wear** (amplitude of M deposited decays with U rather than the update step) — a different functional form SP-4 could still favor.
- Raise MAX_CYC above 81 to uncensor S2 at high κ, or use an asymptotic-rate statistic instead of cycles-to-target.
- Test wear against **partial-overlap retention directly** (Study 5's ρ grid) rather than the nA-pretraining design — Study 5 already has the empirical anchor this simulation was meant to explain.

**Corpus edits applied:** docs/45 study log updated with Study 17 entry; docs/37 Entry 15 records this verdict; SP-4 row in docs/48 §4 and docs/45 ledger marked executed-not-supported at mechanism level. No postulate or existing claim status changed — N6's verified-at-mechanism-level status is untouched.