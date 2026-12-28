# CS-2 · The Slime Mould Budget Test
### A pet with no brain that still makes smart food decisions — and remembers its shortcuts

**The idea in one sentence:** *Physarum* (slime mould) is a single living cell the size of a blob. It has no neurons, yet it optimises where to send its body for food and learns shortcuts between repeated routes. We want to see if it reallocates toward better food *in proportion* to how much better it is — and whether it remembers.

## What you need
- A live Physarum culture (many mycology suppliers ship dormant cultures by post; they wake up in water within hours)
- Unflavored gelatin packets + a shallow plastic container (~15 cm square) or buy ready-made agar plates from a garden/aquarium shop if available
- Oat flakes (breakfast oats, whole not rolled is fine)
- A flashlight (slime mould hates light — you can nudge it gently), ruler, graph paper under the lid
- Phone camera for daily photos; tape to mark container corners so every photo lines up

## What to do
1. **Make a food map.** Pour set gelatin in the container. Place 4–6 oat patches at fixed spots (mark positions on graph paper). Let it colonise about 3 days until you see a spreading web.
2. **The budget test.** After day 3, remove half the oats from two of the patches. Photograph daily and estimate how much slime covers each patch (count squares on the grid under the lid — no fancy tools needed).
3. **The memory test.** Two weeks later with the same layout, build a simple maze: two food sources connected by a long detour vs a short gap in a wall. Watch which route it takes over several days and count repeats of each path.

## What you submit
`date, patch_id, oats_remaining (count), slime_area_squares (from photo grid), notes`
and for the maze: `day, trial, route_taken (short/long), repeated_from_yesterday (yes/no)`

## What counts as success
If it moves toward the *remaining* food roughly in proportion to how much is left there — and starts taking shortcuts after repeats — that's a living cell doing budget maths without a brain. If it just spreads evenly or forgets everything, we report that too; both answers are useful.

**Sourcing note:** buy only from reputable mycology/mycological-society suppliers; never collect wild slime mould for this (identification risk + collection ethics).
