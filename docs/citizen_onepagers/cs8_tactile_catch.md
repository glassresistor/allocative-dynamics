# CS-8 · The Touch-Signal Catch Test
### Can your partner steer a blindfolded catch using nothing but taps?

**The idea in one sentence:** Most catching games assume everyone can see. This test takes away the catcher's eyes and gives them only their partner's fingertips — tap codes on the hand tell them what's coming, including when *nothing* is coming. We want to find out how much a person can learn through touch alone.

## What you need (two people)
- One soft ball each pair: beanbag or crumpled paper balls work best (never hard objects near faces)
- A blindfold — a folded scarf or sleep mask is fine
- An open space, about 2 metres between the two players
- Someone to tally results on a phone (a notes app works; see "What you submit")

## The tap code (agree on it before you start)
The thrower stands facing the blindfolded catcher at ~2 m and touches their raised hand with one of these signals, every single time:
- **No touch at all** → a ball is thrown anyway, but the catcher gets no warning ("blind" trial)
- **1 tap** → gentle underhand toss
- **2 taps** → normal underhand toss
- **3 taps** → hard underhand toss
- **One long press (~1 second), then nothing** → FEINT: no ball is thrown at all — the catcher must not reach or flinch

Throw underhand only, from chest height. The blindfolded player's raised hand stays palm-up toward the thrower throughout — it's the shared "signal pad."

## What to do
1. Run **20 trials of each signal type** (blind, gentle, normal, hard, feint = 100 trials) in a randomized order — write down which came next *before* throwing, or use dice/a random-number app.
2. That's one **session**. Do **4–6 sessions on different days**, and call each one a block (block 1, block 2, …). The whole point is watching what practice does.
3. Halfway through the study, **swap roles** so both of you have been blindfolded — and note which session ran in which direction.
4. Score every trial honestly: on throws, did they catch it (1) or not (0)? On feints, did they correctly *not* react (1) or reach/flinch early (0)? No partial credit — the analysis is built for blunt yes/no data.
5. Keep the same ball and roughly the same throwing style across sessions so practice effects aren't confused with equipment changes.

## What you submit
`date_time, pair_id, block_number, cue_type (blind/gentle/normal/hard/hold), caught_0_or_1`
One row per trial. Optional extras that help a lot: `role_block` (which of you was blindfolded) and `notes`.

## What counts as success
We're testing three things, and all outcomes are interesting:
- **Does touch carry information?** If blindfolded catches with tap warnings aren't better than the no-warning "blind" throws, that's a real finding — it would mean your partner's fingertips added nothing to a task that should benefit from warning.
- **Can people learn inhibition through touch?** On feint trials, does withholding a flinch improve across sessions? That's the surprise we're hunting: practice making *not* catching, guided only by taps.
- **Does it get easier with practice — and symmetrically?** Both of you should improve as blocks go on; if one direction learns much faster than the other, tell us in notes.

**Safety:** underhand throws at chest height max; blindfolded catcher stands still while signals are given (no ball thrown during a tap code); paper/beanbag balls only indoors. Stop if either player gets dizzy or the space is crowded.

---
*Protocol source, pre-registration and falsifier: [docs/47 § CS-8](../47_citizen_scad_experiments.md) — including the simulation-backed power analysis (recruit ≥10 pairs) and the operational flinch criterion.*