# CS-6 · The Ant Bait Refresh Test
### Measuring how fast an ant colony re-decides — a number science has never measured directly

**The idea in one sentence:** Individual ants forage on timescales of minutes; colonies redistribute traffic over hours-to-days. Scientists have a theory predicting these two clocks should stay locked together across scales — but nobody has ever *measured* both sides of that lock at once. Your backyard can.

## What you need
- An active ant trail near food sources (any garden/park path works)
- Sugar-water bait dots: 1–2 drops per spot on small paper squares, same dropper/pipette for every dot so volume is standard
- Tape to fix a photo grid over the area; phone camera propped on books/tripod for identical framing every hour
- Stopwatch or video timer

## What to do
1. Place 3 bait dots at measured distances from the nest entrance (mark positions with tape). Photograph hourly.
2. Run three weekly blocks with different refresh intervals: **6 h**, **24 h**, **72 h**. Randomise dot positions each week so location doesn't bias results; count ants per photo (manual tally or a free counting app).
3. **The key measurement:** pick the nearest dot and time individual round trips nest→bait→nest with video/stopwatch — expect minutes, but *your number* is what matters.
4. Keep all photos + counts organized by week/block.

## What you submit
`site_id, week_block, refresh_interval_h, dot_distance_cm, hour_index, ant_count_per_photo`
plus one row per timed trip: `trip_id, round_trip_seconds`

## What counts as success
We compute the ratio (refresh interval ÷ your measured individual loop time) and check whether colony traffic re-optimises within a predictable number of loops after each refresh. If that ratio lands near 1 — or even if it clearly doesn't — either way this is the first *measured* value for a prediction most theories leave as an assumption. This one genuinely helps science regardless of outcome.

**Ethics:** sugar water only (no pesticides, no salt); use paper not plastic; release any captured surplus ants where you found them; don't disturb nest entrances beyond placing dots.
