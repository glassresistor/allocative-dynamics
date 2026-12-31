# Publishing Checklist — Before Open-Access Release (DRAFT v1)
### What's needed, grouped by blocker type. Items marked ⚠️ are hard blockers; the rest are hygiene.

## 1. Scientific completeness (the honest core)
- ⚠️ **P3 remains unmeasured.** Zero direct τ_env/τ_loop measurements exist anywhere in biology. The nesting story is PROVEN-given-premise; releasing it as OA without foregrounding this invites exactly the overclaim critique docs/32 anticipates. Minimum viable release: abstract states P3 status verbatim; "proven" claims always carry premise lists (README's assume-vs-prove table now does).
- ⚠️ **Claims gate must pass at release:** adjudicate the N5 glyph queue surfaced by `build_claims.py` (docs/56:24, docs/57:11 use ✅ where canonical is 🆕) per the freeze rule (docs/25 §3.4), then regenerate claims.yaml and confirm `make verify`-equivalent green.
- **Study 22b formalization:** the FW prototype (`scad_fw_barriers.py`) is directional only — grid distortion quantified at 42.9%, but quasi-potential conventions aren't pinned to corpus units yet. Don't cite it as a Program B result until that's done.
- **c_c(M) gluing prediction untested** (sheaf note): fine to publish as a prediction with its kill criterion; do not present as evidence.
- **U6 discriminator:** wet-lab blocked, sensitivity analysis complete — represent exactly this way in any methods section.

## 2. Authorship & AI-assistance disclosure
- Single human author retained all claim authorship and kill criteria (docs/32 §1 declares the division of labor). Venue norms on generative-AI assistance vary: arXiv/bioRxiv require disclosure statements; some journals restrict AI as author entirely. Draft a disclosure paragraph mirroring docs/32's language before submission — do not improvise it at submission time.

## 3. Citation audit
- ⚠️ **Two flagged repos:** `leenathomas01/gln-proof-forensics` and `KokunoYumeto/gln-atlas` were marked UNVERIFIED-CITATION in the GLN program (docs/45 item 9) — verify or remove before any paper cites them.
- Sweep every external reference against docs/37's status discipline: citations are "reading notes, not endorsements" (docs/32 §4); ensure none reads as endorsement of a cited tradition beyond the stated structural resemblance.

## 4. Reproducibility & data availability
- Public-repo assembly was documented as user action (`gh` CLI unavailable in sandbox) — complete it or deposit to Zenodo/OSF with a DOI before release; OA readers expect artifact access.
- Reproducibility manifest: all Dec 30 scripts are deterministic and seeded (list them + versions); figures regenerate from the same runs. Include `formal/scad_{minimal_formulation,multiplexing,scale_band,subcellular_macro,basin_at_scale,negentropy_ledger,ledger_shock_test,fw_barriers}.py` in the artifact list.
- ⚠️ **claims.yaml gate green at release** (see §1).

## 5. Licensing & accessibility
- Choose license early (CC-BY 4.0 is typical for OA preprints and matches the corpus's open-by-default posture); state it in README and deposit metadata.
- Plain-language summary per venue; alt-text for all figures (the naming pass makes figure captions nameable too).

## 6. Ethics & boundary language
- ⚠️ **Consciousness boundary must appear in the abstract**, not just §6 of docs/20: SCAD licenses structural claims about persistence and goal-directedness, never experience. Reviewers will probe this; pre-empt it.
- **Citizen-science gate:** citizen one-pagers/outreach drafts (docs/citizen_*) involve no human-subject data yet — confirm none was collected without IRB-equivalent review before any external recruitment goes live.

## 7. Venue selection & anticipated pushback
- Candidates: bioRxiv (biology framing) vs arXiv q-bio.BM; pick one primary + Zenodo artifact mirror.
- Known soft spots reviewers will hit, in expected order of severity: (1) quantum sampling p_A — flagged internally as most likely wrong-in-a-way-that-matters; the U6 discriminator exists precisely to test it, so cite its status accurately; (2) "proven" language without premises; (3) P3's zero-data status; (4) single-author AI-assisted workflow — disclosure covers this if done per §2.

## 8. Versioning & archive discipline
- Tag `v0.1-prepublication` at release cut; keep the archive-not-delete policy in force (`archive/` directories); changelog lives on docs/45 (bookkeeping) as it already does — every session's work is logged there, which doubles as the paper's methods-of-record for what was tested and when.

**Bottom line:** nothing here requires new biology to *publish* — only honesty about what's missing (§1), disclosure hygiene (§2–3), artifacts (§4), boundary language (§6). The theory's falsification discipline is its strongest publishing asset; the checklist exists so release doesn't dilute it.
