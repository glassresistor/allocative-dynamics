# Dogfood Follow-up — Second-Round Repository Queries (WS-D1)

*Targeted second round after the external deep-research review (`DOGFOOD_DEEPRESEARCH.md`) left three resource classes unlocated. Method follows docs/35 discipline: alternative naming conventions, repository-specific queries where possible, and negative results logged with equal weight to finds. Executed Dec 2026.*

## Round-2 query log

| # | Query / target | Outcome |
| :-- | :--- | :--- |
| Q1 | "DARCHE chemostat database multi-omics resource allocation data repository" | No DARCHE hit; generic multi-omics databases only |
| Q2 | MetaboLights/PRIDE co-culture cross-feeding paired datasets | Hit: Gabrielli et al. 2023 MSB (yeast–bacteria cross-feeding) + GNPS explorer index of all MetaboLights/Metabolomics Workbench studies |
| Q3 | "DARCHE" exact-term variants ("chemostat bacterial growth proteomics dataset") | No DARCHE hit again — two independent rounds, different phrasings |
| Q4 | developmental lineage tracing quantitative multi-scale (scverse/EvoMap-style) | Hit: **scLTdb** (curated scLT database); Cell 2026 PEtracer mouse whole-embryo reconstruction (>1.4M cells, E7.5–E10.0) as future lead |
| Q5 | Gabrielli 2023 data availability → accession | Hit: **PXD019952-2** on PRIDE (label matches the paper title exactly) |

## Findings

### ✓ Cross-feeding communities — LOCATED: PXD019952-2
Gabrielli, Maga-Nteve, Kafkia et al. 2023, *Mol Syst Biol* ("Unravelling metabolic cross-feeding in a yeast–bacteria community using ¹³C-based proteomics", doi:10.15252/msb.202211501; PMC10090948 open access). *S. cerevisiae* + *L. lactis* co-culture on lactose with ¹³C labelling of the glucose/galactose fractions; species-resolved peptide intensities plus supernatant metabolite labelling and a galactose-negative-mutant fitness control.
**SCAD fit:** first concrete input for Study 13c (N-LV null, WS-C S3): community-level allocation proxies with measured exchange structure — exactly the regime where "members off their own-objective argmax manifold" can be tested against LV-style dynamics. **Caveat (pattern-consistent):** no timescale measurements in the deposit; it supplies allocation states and interactions, not τ_env/τ_loop.

### ✓ Developmental lineage tracing — PARTIALLY LOCATED: scLTdb
scLTdb: a comprehensive single-cell lineage-tracing database (Jiang et al., NAR 2025 D1; scltdb.com; processed data on Zenodo record 12176634). Curates barcode-based fate + molecular profiles across published studies.
**SCAD fit:** strongest identified candidate for WS-B cell-level anchors — fate-decision dynamics give τ_loop proxies (cell cycle/fate commitment windows) at single-cell resolution, with developmental time structure. **Caveat:** entries are mostly fate outcomes and expression atlases rather than quantitative morphokinetic time series; the "lineage tracing + measured timescales" dataset dogfood wanted is still not fully in hand. Future lead: Cell 2026 PEtracer whole-embryo mouse reconstruction (data availability unverified — check before citing).

### ✗ DARCHE chemostat database — CLOSED AS NEGATIVE
Two independent rounds with different phrasings ("DARCHE chemostat multi-omics", exact-term variants, proteome-database contexts) returned nothing. Per docs/35 negative-result convention: **no evidence the resource exists under this name in public indexing.** If it came from a specific paper or grant description, that source would be needed to chase it; otherwise treat as unlocated-and-probably-misnamed and stop spending search budget here.

## Net effect on docs/46 WS-D
- D1 cross-feeding queries: **done** — PXD019952-2 feeds Study 13c when data access is exercised.
- D1 lineage tracing: **partially done** — scLTdb catalogued; morphokinetic-timescale datasets remain the open half.
- D1 DARCHE: **closed negative** (two rounds).
- D2 resource catalog in docs/46 §3 WS-D stands as written, now with two entries upgraded from "unlocated" to located/partially-located.

## Study 13c readiness probe — PXD019952 (Dec 2026, executed via PRIDE API)

Metadata fetched from the live PRIDE archive (`pride/ws/archive/v3/projects/PXD019952/files`); artifacts kept in `scad_data_search/pride_*`:

- **Inventory:** 28 files, ~21.3 GB total — 9 raw `.raw` (~706 MB each), 9 converted `.mzML`, **9 identification tables `.mzid.gz` (~104–122 MB each, ≈1 GB combined)**, 1 TSV. Samples named `Tom_180605_P0644_MR_NG_sample{1..9}` (R1/R11 runs).
- **Access:** public, no DAC; per-file checksums + Aspera/FTP locations listed in the API response. The analytically useful subset for Study 13c is the mzid.gz identification tables alone (~1 GB), not the raw data.
- **Sandbox feasibility:** bulk download blocked by the sandbox egress proxy (502 on the FTP host); metadata-level probe succeeded. Acquisition needs an unrestricted environment or manual transfer — recorded so nobody re-probes blindly.
- **Verdict for docs/46 WS-D:** Study 13c remains BLOCKED ON DATA ACQUISITION, now with verified specifics: what to fetch (9 mzid.gz), how much (~1 GB), from where (PRIDE archive path `2023/02/PXD019952/`), and that the schema question ("do peptide-level tables carry species-resolved intensities for yeast vs L. lactis?") is the first thing to check on arrival — it decides whether S3's argmax-distance statistic is computable at all.
