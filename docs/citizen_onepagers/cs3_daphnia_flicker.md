# CS-3 · The Flickering-Light Test (Daphnia)
### Finding the exact speed at which a tiny animal can no longer keep up

**The idea in one sentence:** Daphnia (water fleas) react to light within about a second. If we flash light faster and faster, there must be a point where they simply can't respond anymore — like trying to catch a ball thrown too fast. We want to measure that breaking point.

## What you need
- Daphnia: collect pond water from any puddle/lake (a fine net or even a colander works) OR buy a culture from a pet/aquarium shop
- A clear jar, a phone with a flashlight app that can strobe/flash repeatedly (many have one; if not, tap the jar base to your own beat)
- A metronome app or stopwatch
- Smartphone video camera if you have slow-motion mode (great, but optional)

## What to do
1. Put several daphnia in a jar of pond/conditioned water. Let them settle for 20 minutes.
2. Pick ONE flashing speed per session and stick with it: about 8 flashes/sec is "fast", 4/sec "medium", 2/sec "slow", 1/sec "very slow" (count your taps or use the app's BPM).
3. Flash at one spot near the jar for ~30 trials, watching from a fixed distance. After each flash, note within 2 seconds whether the animal moved toward/away/up-down (yes/no). Same observer per session if possible.
4. Repeat on different days — animals vary, and we average across sessions.

## What you submit
`session_date, animal_id, flicker_rate_hz, trial_number, responded_0_or_1`

## What counts as success
We plot how often they respond against flashing speed. If reliability drops off sharply around a specific frequency — that's the measured limit of how fast this animal can process its world. A flat line (responds to everything or nothing) is also a real answer and we'll report it honestly.

**Ethics:** pond water organisms are common and harmless; return any surplus daphnia to the water you collected them from, never flush non-natives. Don't use soap/detergent anywhere near the jar.
