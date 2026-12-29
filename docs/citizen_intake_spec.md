# SCAD Citizen-Science Intake Spec — GitHub PR Pipeline (primary) · Google Forms (fallback)
### How participant submissions become analyzable CSVs, with zero paid tooling

*Companion to docs/47 (experiments), docs/citizen_onepagers (protocols), submission_templates/ (schemas). This document is the design; Section 8 is the build checklist for when you create the actual forms.*

---

## 0. Intake decision: PR-based pipeline is primary

**Chosen intake path:** participants fork the `citizen-scad/` repo scaffold, drop filled-in CSVs into `submissions/<exp>/`, and open a pull request. GitHub Actions (`.github/workflows/submission-ci.yml`) validates schemas (`scripts/check_submission_templates.py`), runs the analyzer per experiment directory, uploads plots as artifacts, and posts verdict lines to the PR + step summary — so **every participant sees the full results pipeline running on their own fork**, and git history is the provenance log (no registration spreadsheet needed).

Why this beats Forms for this project: transparency/reproducibility (the repo *is* the methods section), free CI compute, versioned data with authorship/timestamps, and results visible to participants immediately rather than by email weeks later. Scaffold layout, submissions conventions, and a demo example live in `citizen-scad/` (see its README + `submissions/README.md`).

**The Google Forms track (§§1–9 below) remains the fallback** for participants without GitHub accounts: same templates, same validator/analyzer downstream; coordinator manually downloads attachments per §5. Both tracks produce identical CSV schemas, so data from either path analyzes identically.

**Repo state:** `citizen-scad/` is git-initialized locally (initial commit in place) with both standard remotes configured (`origin` SSH + `git` HTTP → `glassresistor/citizen-scad`). Pushing requires GitHub auth — the sandbox has no `gh` CLI, so publish from an authenticated environment: create the repo on github.com first, then `git push -u origin main`. The parent corpus `.gitignore` excludes `citizen-scad/` so it is never double-tracked here.

---

## 1. Architecture decision, and why

**The core problem:** most experiments generate *repeated observations* (hourly readings, per-trial catches), but a Google Form submission is one row. A form that asks "enter your hourly turbidity readings" would need dozens of submissions per jar — unusable.

**Chosen pattern — "Form first, sheet second":**
1. **Google Form = registration + protocol acknowledgment + file upload.** One submission per participant-batch (not per observation). Metadata fields give us contact/consent/site info; a single *file-upload* question carries the actual data.
2. **Participants fill data in a browser-editable Google Sheet copy** of their experiment's template (`File → Make a copy` from Drive), export it as CSV, and upload that file to the form. No local software required — sheets works on phones.
3. **Form responses land in a linked "Registrations" spreadsheet**, one row per submission with attachment URLs. The coordinator downloads attachments weekly into `raw-submissions/`, validates headers, runs the analyzer, emails results back.

This keeps every participant interaction inside free Google tooling, puts all schema enforcement on our side (templates + validator), and means we never hand-edit a spreadsheet of raw data.

**Rejected alternatives (for the record):**
- *One form row per observation:* unusable volume for CS-1 (~50 readings/jar), CS-4 (daily × sections × weeks), CS-6 (hourly photos).
- *Shared editable sheet, no form:* loses consent tracking and contact capture; participants can corrupt each other's rows.
- *Email attachments only:* no structured registry, easy to lose track of who submitted what under which site ID.

---

## 2. Drive folder structure (create once)

```
Drive root:
  SCAD-Citizen/
    templates/                     ← the 9 submission_templates CSVs uploaded here (cs1–cs6 + cs8),
                                      each also shared as "Google Sheets template" for Make-a-copy
    forms/                         ← links to published forms (notes doc with URLs)
    registrations/                  ← auto-created response spreadsheets, one per form:
        SCAD-CS1-Registrations     etc.
    raw-submissions/               ← coordinator downloads attachments into here,
        cs1/  cs2-patches/  cs2-maze/  cs3/  cs4/  cs5/  cs6-counts/  cs6-trips/  cs8/
    processed/                     ← analyzer output (citizen_results/ lives in the repo;
                                      this Drive folder is just for sharing plots back)
```

---

## 3. Common form fields (every experiment, identical wording)

These appear first on every form; they are the registry half of each submission.

| # | Field | Type | Required | Maps to |
|---|-------|------|----------|---------|
| 1 | Pseudonym or display name | Short text | yes | participant/site ID prefix (no real names — see §7) |
| 2 | Contact email | Short text, validate=Email | yes | registry only; results sent here |
| 3 | Experiment code + batch/site ID | Short text, pattern hint e.g. `CS1-B1` | yes | becomes the CSV filename stem: `<exp>_<id>.csv` |
| 4 | Where are you running this? (city/region, indoor/outdoor) | Paragraph | optional | environment notes for pooled analysis |
| 5 | I've read the one-pager and understand what's being tested, including that a null result is a valid outcome | Checkbox: "Yes" | yes | consent + expectation-setting |
| 6 | Any safety/ethics acknowledgment specific to this experiment | Paragraph (per-experiment text in §4) | conditional | e.g. CS-2 sourcing ethics |

**File-upload question (last field on every form):**
> "Upload your filled-in data file (CSV exported from the sheet copy). One file per batch/site. If you have two file types for this experiment (e.g., patches AND maze), upload both — name them clearly in the filename or add a note here: ____"

Forms accepts multiple files per submission; each attachment appears as its own column URL in the response sheet.

---

## 4. Per-experiment form specifics

Each experiment gets **one published form** named `SCAD-CS<n>-<short>`. Field list = common fields (§3) + these extras:

### CS-1 Yeast α-ladder → `submission_templates/cs1_yeast.csv`
- Extra field: "Which sugar levels did you run?" (checkboxes 2/5/10/20 g/L) — lets us flag incomplete ladders.
- Ethics/safety note text: burping fermenters, ordinary baking yeast.
- Expected volume per submission: 1–4 files (one per jar-set batch), each ~30–60 rows.

### CS-2 Physarum → TWO forms recommended: `SCAD-CS2-Patches` and `SCAD-CS2-Maze`
(schemas differ; one form with branching adds confusion for little gain)
- Patches extra field: "How many patches, and did you remove oats from any after day 3?" (paragraph).
- Maze extra field: "Number of trials run" (short text) — sanity check against row count.
- Ethics note text (required reading): buy cultures only from reputable suppliers; never collect wild slime mould.

### CS-3 Daphnia → `submission_templates/cs3_daphnia.csv`
- Extra fields: "Flicker rates used (Hz)" (checkboxes 0.5/1/2/4/8), "Number of animals observed" (short text).
- Ethics note text: return surplus to source water; no detergents near jars.

### CS-4 Aphids → `submission_templates/cs4_aphids.csv`
- Extra fields: "Which species of plant?" (paragraph), "Did you run both fast and slow perturbations?" (radio: both / fast only / slow only) — partial submissions still useful, flag them.
- Ethics note text: no pesticides near experimental pots; release surplus colonies.

### CS-5 Catch → `submission_templates/cs5_catch.csv`
- Extra fields: "Approximate age band" (radio 10-14/15-25/26-40/41+ — optional, enables age-stratified ceiling curves), "Who threw?" (short text).
- Safety note text: underhand/sidearm throws only; paper balls safest indoors.

### CS-6 Ants → TWO forms: `SCAD-CS6-Counts` and `SCAD-CS6-Trips`
(trips file is tiny — could merge into counts form as a second upload, but separate keeps schemas clean)
- Counts extra fields: "Refresh intervals used" (checkboxes 6/24/72 h), "Approximate trail location type" (radio sidewalk/garden/park).
- Trips extra field: none beyond common.
- Ethics note text: sugar water only; paper not plastic; don't disturb nest entrances.

### CS-8 Tactile Catch Duo → `submission_templates/cs8_tactile_catch.csv` — NO form needed
Pair-run protocol (blindfolded catcher + tap-coded guide), so there is nothing for a registration form to collect beyond what the CSV already carries. Intake path: participants drop filled templates into `submissions/cs8/` on their fork and open a PR (scaffold track), or email the CSV to the coordinator who files it under `raw-submissions/cs8/`. Downstream validation (`check_submission_templates.py`) and analysis (`citizen_analyses.py cs8`) are identical either way. Reminder for scorers: `caught_0_or_1` is dual-purpose — catch on throws, correctly-withheld on hold feints (one-pager "What you submit" box).

---

## 5. Coordinator workflow (the part that's fully manual today, ~30 min/week)

1. **Check registrations sheets.** New rows = new submissions. Note batch/site IDs from the form field.
2. **Download attachments** into `raw-submissions/<exp>/`, renaming each to `<exp>_<site-or-batch>.csv` per submission_templates/README.md conventions (e.g., `cs6_S1.csv`). Forms gives a download link per file; browser downloads are fine at this volume.
3. **Validate:**
   ```
   python scripts/check_submission_templates.py raw-submissions/
   ```
   Any FAIL → email the participant with the exact missing columns (the validator prints them) and their sheet-copy link so they can re-export.
4. **Analyze** everything that passed:
   ```
   python scripts/citizen_analyses.py all raw-submissions/cs1/
   # per-experiment as needed; output lands in citizen_results/<exp>/
   ```
5. **Send results back.** Attach the participant's own plot(s) + summary.txt; quote the verdict lines verbatim (they're pre-registered, so quoting is honest by construction). Thank them and invite pooling if their experiment supports it (CS-4/CS-6 especially).
6. **Log submissions** in a `submission_log.csv` at Drive root: date, exp, site/batch ID, participant pseudonym, status (validated/null-flagged/rejected), notes. One row per file — this becomes the provenance table if results ever get written up.

---

## 6. Data flow diagram

```
participant                    coordinator                         repo
----------                    -----------                         ----
copies Sheet template    →     downloads CSVs        →      check_submission_templates.py
fills in browser         →     renames per convention →     citizen_analyses.py all raw/
fills form (metadata +  →     validates headers     →      citizen_results/<exp>/
file upload)             →     logs to submission_log.csv    plots+verdicts emailed back
       ↓
Registrations spreadsheet (one row per submission: pseudonym, email,
batch ID, environment notes, attachment URLs, timestamp)
```

---

## 7. Privacy & ethics notes for the forms themselves

- **Pseudonyms only** in all participant-facing fields; real names never requested. Contact email is stored solely to send results back and deleted on request (state this in field help text).
- **CS-5 age bands are optional** and coarse — no precise DOBs, no identifying info.
- **Location questions stay city/region-level**, never addresses (§3 field 4 wording enforces this).
- Forms' ToS + Google privacy policy apply; add a one-line footer to every form: "Submissions are stored in a Google Sheet accessible only to the project coordinator. You may request deletion of your data at any time by emailing [CONTACT]."
- Minors: for CS-5 school recruitment, require the submitting adult's email as contact and note guardian consent expectation in the post.

---

## 8. Build checklist (when you're ready to click through Google Forms)

Per form (~10 minutes each):
1. forms.google.com → Blank form → title `SCAD-CS<n>-<short>`.
2. Add §3 common fields in order; set required flags and email validation on field 2.
3. Add the experiment-specific extras from §4 (checkbox/radio/paragraph as noted).
4. Add the file-upload question last: type "File upload", allow multiple files, enable "Allow users to download their responses" OFF (we don't want participants re-uploading junk), set help text quoting the template filename.
5. Settings → Collect responses → link a **new** Google Sheet named `SCAD-CS<n>-Registrations` in Drive/registrations/.
6. Settings → Presentation: confirmation message = "Thanks! You'll get your plots and verdict lines by email within ~2 weeks of the data window closing." + link back to the one-pager.
7. Publish; paste URL into `SCAD-Citizen/forms/` notes doc AND replace `[SUBMISSION LINK]` in the matching post under docs/citizen_outreach/.
8. Upload the experiment's template CSV(s) to Drive/templates/, open each in Sheets, and enable "Make a copy" sharing so participants can create their own editable version (Share → Anyone with link → Viewer; they'll be prompted to copy).
9. Smoke-test: submit one dummy row + tiny CSV through the form end-to-end, then run steps §5.2–5.4 on it and delete the test submission from the registrations sheet.

**Suggested build order:** CS-1 first (most likely to attract participants — fermentation communities log data anyway), then CS-6 (longest lead time: three weekly blocks means early signups matter most), rest as recruitment momentum allows.

---

## 9. What this spec deliberately does NOT do yet

- No automation of attachment download/rename (Google Drive API or Apps Script could script §5.1–5.2; manual is fine until >~20 submissions/week).
- No participant-facing status page — results go by email individually.
- No deduplication logic beyond the batch/site ID convention; if two households submit overlapping CS-4 pots, the submission_log notes it and pooled analysis handles weighting later.

These are future-work items, not gaps in the current design — at pilot scale, manual beats infrastructure.