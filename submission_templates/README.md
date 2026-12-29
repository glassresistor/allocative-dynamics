# Submission Templates — SCAD Citizen Science

One CSV template per data type. **Header-only**: each file contains the exact column names the analysis toolkit (`scripts/citizen_analyses.py`) expects, plus one example row marked `DELETE THIS ROW` so you can see the format.

## Rules of the road
1. **File naming:** `<exp>_<site-or-batch-id>.csv` — e.g., `cs6_S1.csv`, `cs1_batchB2.csv`. One file per batch/site; never merge two sites into one row set.
2. **Delete the example row** before filling in your data, or replace it with real observations.
3. **One observation per row.** Timestamps as `YYYY-MM-DD HH:MM` where a column is named `date_time`; plain dates elsewhere are fine.
4. **CS-2 has two file types** (patches and maze) — run the analyzer once on each; they have different schemas by design.
5. **CS-8's `caught_0_or_1` is dual-purpose:** ball caught on throw trials, *correctly withheld* on hold feints (`cue_type=hold`). One meaning per column value set — see the one-pager before scoring.
6. **Don't tidy-as-you-go.** Raw counts, raw photos-of-values, honest zeros. We handle smoothing/outliers; you handle honesty.

## What a filled-in example looks like
See `citizen_demo_data/` — synthetic but schema-real datasets for every experiment (`--demo` mode regenerates them). Copy the *shape* of those rows, never their numbers into real submissions.

## Validating before you submit
Run:
```
python scripts/check_submission_templates.py your_directory/
```
it checks every CSV's header against what each analyzer requires and tells you exactly which columns are missing — no guesswork about whether your spreadsheet will be readable.
