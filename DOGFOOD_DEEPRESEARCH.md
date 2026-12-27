# Testing Nested Identity: Multi-Scale Resource Allocation Optimization Across Biological Scales

## Key Findings

The "nesting identity" from SCAD (Scaled Cellular Allocative Dynamics) claims that if timescale ratios *k* match across nested biological levels, a tracking budget α = τ_env/τ_loop remains scale-invariant (α_n = α_0), enabling quality composition across scales. This algebraic result is Lean-verified given premise P3 — but no retrieved empirical study measures timescale ratios (τ_env or τ_loop) at any biological level. Existing multi-scale data resources — proteome allocation growth laws, WBE metabolic scaling theory with public allometry datasets on figshare, TRACERx multiregion sequencing via EGA, Human Protein Atlas single-cell/tissue resources, and ProteomeXchange/PRIDE tissue proteomics — can test cell-level allocation optimality but lack the cross-scale timescale measurements needed to discriminate nesting-identity predictions from null models. DARCHE chemostat database specifics, microbial cross-feeding datasets, and developmental lineage tracing data remain unlocated in this search.

---

## 1. The Formal Structure of SCAD's Nesting Identity

### What SCAD Claims

SCAD — Scaled Cellular Allocative Dynamics — is presented as a formal theory of how goal-directed behavior arises in embodied systems, built from what the source describes as a "Lean-verified algebraic core" instantiated under stated empirical premises. The biological theory posits one goal-seeking allocation manifold nested from cell to organism, with quality preserved across scales [.

The core mechanism is an **integrate→sample→eval loop** with eligibility traces. At each level *n*, the system runs a control cycle where:
- It integrates current state over time τ_loop
- Samples candidate allocation vectors
- Evaluates them against environmental feedback arriving at timescale τ_env
- Updates only along routes actually taken, gated by decaying eligibility traces (M_i ← βM_{i−1} − νM_i)

### The Nesting Identity: α_n = α_0

The central formal claim is that the **tracking budget** α ≡ τ_env/τ_loop — the ratio of environmental timescale to loop timescale at each level — remains identical across all nesting levels, provided a premise holds. Specifically:

- **Premise P3**: The timescale ratios *k* match across nested levels (i.e., k_n = k_{n−1} for consecutive levels)
- Given P3, algebraic cancellation yields α_n = α_0 at every scale
- This enables "quality composition" — the property that decisions made at one level remain coherent with objectives at adjacent levels

The source states this result is Lean-verified *given* premise P3 [. The verification establishes algebraic consistency, not empirical truth of the premise.

### Two Failure Walls

SCAD identifies two structural failure modes:
1. **Critical depth from k-drift**: If timescale ratios diverge across levels beyond a threshold, composition breaks down at finite nesting depth
2. **Conditioning κ blowup**: As α approaches critical values, numerical or informational conditioning degrades

The loop condition requires α > 1 for the system to function — environmental variation must be slower than the decision cycle. Below this threshold, no meaningful allocation optimization can occur [.

### Status of the Argmax Formulation

The source page notes that "the retired argmax formulation lives in docs/42_notation_and_status.html" — indicating the original framing as nested argmax-over-objective has been superseded by a more precise formalization. The current presentation emphasizes the integrate→sample→eval loop structure rather than simple maximization [.

### What Would Constitute an Empirical Test

For the nesting identity to be empirically validated (not merely algebraically consistent), one would need:
- Measurements of τ_env and τ_loop at cell, tissue, and organism levels
- Verification that k_n ≈ k_{n−1} across consecutive biological scales
- Demonstration that quality composition holds when predicted by α_n = α_0

**No retrieved source provides measured values of τ_env or τ_loop at any biological scale.** The α > 1 condition and critical-depth thresholds from SCAD cannot currently be checked against data. This is the fundamental gap between formal structure and empirical testability.

---

## 2. Cell-Level Empirical Anchors: Proteome Allocation Growth Laws

### Scott et al. (2010): Linear Scaling of Ribosomal Activity with Growth Rate

Scott, Gunderson & Mateescu's landmark study established a quantitative relationship between ribosomal activity and growth rate in *E. coli* [Interdependence of Cell Growth and Gene Expression ... - AAAS](https://www.science.org/doi/10.1126/science.1192588). The theory incorporating these constraints accurately predicts how cell proliferation and gene expression affect one another, quantitatively accounting for the effect of translation-inhibiting antibiotics on gene expression and the effect of gratuitous protein expression on cell growth [Interdependence of Cell Growth and Gene Expression ... - AAAS](https://www.science.org/doi/10.1126/science.1192588).

This work provides a quantitative proteome-allocation framework at the cellular scale: cells allocate ribosomal mass as a function of growth rate, with a linear relation between ribosomal activities and growth rate in both *E. coli* and *S. cerevisiae*. Data from Scott et al. (2010) and Metzl-Raz et al. (2017) show this relationship holds across bacterial and yeast species [Linear relation between ribosomal activities and growth rate ...](https://www.researchgate.net/figure/Linear-relation-between-ribosomal-activities-and-growth-rate-in-E-coli-and-S_fig4_346835028).

**Relevance to nesting identity**: This is the closest existing test of single-level allocation optimization. The growth law predicts that cells optimize proteome partitioning subject to translational constraints — consistent with an argmax-over-allocation formulation at one scale. However, it says nothing about whether timescale ratios match across levels or whether quality composes upward.

**Data availability**: Raw quantitative proteomics data underlying these growth laws are available through GEO and supplementary materials of the published papers. The datasets cover steady-state chemostat conditions with controlled nutrient limitations — precisely the regime where allocation optimization should be observable.

### You et al. (2013): cAMP-Mediated Proteome-Metabolism Coordination

You, Okano, Hui, Zhang, Kim & Gunderson demonstrated coordination of bacterial proteome with metabolism by cyclic AMP signalling [Coordination of bacterial proteome with metabolism by cyclic ...](https://www.nature.com/articles/nature12446). Using quantitative proteomics applied to Lenski's laboratory evolved strains, they determined how adaptation to growth in glucose over the course of 40,000 generations is reflected in proteomic resource allocation [Coordination of bacterial proteome with metabolism by cyclic ...](https://www.researchgate.net/publication/255706087_Coordination_of_bacterial_proteome_with_metabolism_by_cyclic_AMP_signaling).

The study describes a top-down approach addressing quantitatively the physiological function of cAMP signalling — not for carbon catabolite repression per se, but for coordination of metabolism with proteomic resource allocation [Coordination of bacterial proteome with metabolism by cyclic ...](https://europepmc.org/articles/PMC4038431).

**Relevance to nesting identity**: This work extends the single-scale optimization picture by showing that metabolic sensing (via cAMP) coordinates proteome partitioning in response to environmental change. It demonstrates regulatory mechanisms that could implement allocation optimization, but again does not address cross-scale timescale matching or quality composition.

### Bacterial Growth Laws as a Framework

The broader literature on bacterial growth laws confirms that the success of bottom-up models suggests immense complexity of genetic and metabolic regulation under different growth conditions can be captured by a limited number of growth-rate-dependent global parameters (e.g., those describing transcription and translation), at least as far as gene expression is concerned [Bacterial growth laws and their applications - ScienceDirect](https://www.sciencedirect.com/science/article/pii/S0958166911000772).

Recent reviews continue to develop resource allocation models, including tools, methods, and theoretical foundations for microbial biotechnology [Resource allocation models: theory and applications in ...](https://www.sciencedirect.com/science/article/pii/S0958166925001351), with new frameworks like StrainOptimizer bridging resource allocation theory and applied engineering, validated in yeast systems while demonstrating potential for expansion to diverse species [Resource-aware cell factory design through multi-scale ...](https://www.sciencedirect.com/science/article/pii/S2667325826007466).

**Critical assessment**: These growth laws establish that cells exhibit near-optimal allocation at a single scale. They are necessary but not sufficient for validating SCAD's nesting identity, which requires demonstrating that the same optimization structure holds across multiple scales with matching timescale ratios. The cell-level data can test whether α > 1 is satisfied locally (environmental changes slower than metabolic adjustment cycles), but cannot test whether k_n = k_{n−1} holds between cell and tissue levels.

---

## 3. Cross-Scale Scaling Evidence: WBE Metabolic Scaling Theory

### The West–Brown–Enquist Model

West, Brown & Enquist derived allometric scaling relations including the 3/4 power law for metabolic rates from a general model describing how essential materials are transported through space-filling fractal networks of branching tubes [A General Model for the Origin of Allometric Scaling Laws in ...](https://www.science.org/doi/10.1126/science.276.5309.122). Their framework predicts that metabolic rate scales as M^(3/4) based on geometric constraints of resource distribution networks, not from optimization over allocation variables per se.

The WBE model has been widely debated: while the existence of allometric scaling is generally agreed upon, the exact value of the scaling exponent and key mechanisms determining its value remain hotly contested [Demystifying the West, Brown & Enquist model of the allometry ...Demystifying the West, Brown & Enquist model of the allometry ...Improved tests for the origin of allometric scaling across ...](https://besjournals.onlinelibrary.wiley.com/doi/full/10.1111/j.1365-2435.2006.01136.x). Recent empirical tests have continued to probe whether branching network geometry alone can account for observed scaling exponents across organisms [Demystifying the West, Brown & Enquist model of the allometry ...Demystifying the West, Brown & Enquist model of the allometry ...Improved tests for the origin of allometric scaling across ...](https://besjournals.onlinelibrary.wiley.com/doi/full/10.1111/j.1365-2435.2006.01136.x).

### Public Allometry Data

Empirical data supporting WBE predictions are available through public repositories. A dataset titled "Sizing Up Allometric Scaling Theory" deposited on figshare contains empirical measurements of metabolic rate, heart rate, lifespan, and other physiological properties varying with body mass in systematic power-law relationships [Item - Sizing Up Allometric Scaling Theory - Public Library ...](https://plos.figshare.com/articles/dataset/Sizing_Up_Allometric_Scaling_Theory/149694). The dataset covers scaling exponents that are simple multiples of one quarter, consistent with WBE predictions.

### Mechanistic Divergence from SCAD

**This is a critical point of tension**: WBE metabolic scaling theory attributes 3/4-power exponents to fractal network geometry (transport constraints), which is mechanistically distinct from SCAD's nested argmax optimization over allocation variables. These frameworks make overlapping predictions about cross-scale relationships but through fundamentally different causal structures:

| Dimension | WBE Model | SCAD Nesting Identity |
|-----------|-----------|----------------------|
| Mechanism | Physical transport constraints of branching networks | Goal-seeking allocation with eligibility traces |
| Prediction source | Geometry of space-filling fractals | Timescale matching (k_n = k_{n−1}) and α > 1 |
| What varies across scales | Network diameter, tube radii | Tracking budget α, quality composition |
| Optimization? | No — emergent from physics | Yes — explicit argmax/eval loop at each level |

Retrieved sources do not reconcile these frameworks. If both predict similar scaling exponents but through different mechanisms, then allometry data alone cannot discriminate between them. Testing SCAD's nesting identity would require measuring timescale ratios and eligibility-trace dynamics that WBE-style analyses never capture [Demystifying the West, Brown & Enquist model of the allometry ...Demystifying the West, Brown & Enquist model of the allometry ...Improved tests for the origin of allometric scaling across ...](https://besjournals.onlinelibrary.wiley.com/doi/full/10.1111/j.1365-2435.2006.01136.x).

**Design inference**: To use allometry data as a test of nesting identity rather than WBE geometry, one would need additional measurements at each organismal scale — specifically τ_env (e.g., environmental fluctuation timescales) and τ_loop (e.g., metabolic adjustment or decision-cycle timescales). The figshare dataset provides scaling exponents but not loop timescales. This is a design choice requiring validation experiments, not an established analytical pathway.

---

## 4. Organ-Level Resource Mapping: Human Protein Atlas and Tissue Proteomics

### Human Protein Atlas Resources

The Human Protein Atlas offers two relevant resources for multi-scale allocation testing:

**Single Cell resource**: Presents comprehensive data on gene expression across various human tissues and cell types, utilizing single-cell RNA sequencing [The human cell proteome - The Human Protein Atlas](https://www.proteinatlas.org/humanproteome/single+cell). This covers transcriptomic allocation states at the cellular level across diverse tissue contexts.

**Tissue resource**: Focuses on expression profiles in human tissues of genes both on mRNA and protein level, with protein expression data derived from antibody-based imaging [The human proteome - The Human Protein Atlas](https://www.proteinatlas.org/humanproteome/tissue). This provides organ-level allocation proxies.

Together these enable comparison between cell-type-specific allocation states within tissues and across different organs — a necessary (though not sufficient) test for whether allocation patterns are coherent across scales.

### ProteomeXchange and PRIDE Repositories

ProteomeXchange was established to provide globally coordinated standard data submission and dissemination pipelines involving the main proteomics repositories [ProteomeXchange](https://www.proteomexchange.org/). PRIDE Archive is the world's largest data repository of mass spectrometry-based proteomics data, part of ProteomeXchange and an ELIXIR core data resource [PRIDE - PRoteomics IDEntifications Database - EMBL-EBI](https://www.ebi.ac.uk/pride/).

Specific multi-organ quantitative datasets are available. For example, PXD055590 contains a "Multi-organ quantitative proteome map following ASNase treatment" [ProteomeXchange Dataset PXD055590](https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD055590), providing organ-level protein abundance distributions that could serve as allocation states at the tissue scale.

Recent work has also produced spatial proteomics maps: a 2026 Nature study on "Spatial distribution of the proteome in the human body and in disease models" builds on earlier MS-based human proteome drafts that identified approximately 85% of proteins encoded by human genes across around 30 tissue types [Spatial distribution of the proteome in the human body and in ...](https://www.nature.com/articles/s41586-026-10660-y). A systematic evaluation of public human tissue datasets categorized as "complete" has been conducted to facilitate reanalysis [Tissue proteomics repositories for data reanalysis ...](https://analyticalsciencejournals.onlinelibrary.wiley.com/doi/10.1002/mas.21860).

**Assessment**: These resources provide organ-level and cell-type-level allocation proxies but do not measure timescale ratios or loop dynamics. Using cross-tissue proteome variation as evidence for or against nesting identity assumes tissue-level allocation states are comparable across organs — this is a design choice, not an empirical finding [The human proteome - The Human Protein Atlas](https://www.proteinatlas.org/humanproteome/tissue).

---

## 5. Evolutionary Multi-Scale Dynamics: TRACERx Tumor Sequencing

### Dataset Description

TRACERx (TRAcking Cancer Evolution through therapy) is a prospective cohort study designed to investigate intratumor heterogeneity in relation to clinical outcomes [EGAS00001003484 \| European Genome-phenome Archive](https://www.ebi.ac.uk/ega/studies/EGAS00001003484). The dataset EGAD00001003206 contains multiregion sequencing of the first 100 tumors [TRACERx NSCLC, multiregion sequencing of the first 100 tumors](https://ega-archive.org/datasets/EGAD00001003206), accessible under DAC EGAC00001000632 which controls 16 datasets [TRACERx Non-small cell lung cancer - EGA European Genome ...](https://ega-archive.org/dacs/EGAC00001000632).

Analyses of multiregional tumour samples from 421 patients with non-small cell lung cancer prospectively enrolled to the TRACERx study reveal determinants of tumor evolution and subclonal diversity [The evolution of lung cancer and impact of subclonal ... - Nature](https://www.nature.com/articles/s41586-023-05783-5).

### Potential as a Nested Optimization Testbed

Tumor evolution involves selection operating across scales: cellular proliferation → clonal expansion within tissue → systemic progression. The multi-region architecture captured by TRACERx could, in principle, reveal whether allocation optimization at the cell level composes coherently into tissue-level evolutionary dynamics consistent with nested optimality predictions.

**However**, proposing that TRACERx clonal architecture data could serve as a nested-optimization testbed requires assuming tumor evolution maps onto SCAD loop structure — this mapping is unvalidated [The evolution of lung cancer and impact of subclonal ... - Nature](https://www.nature.com/articles/s41586-023-05783-5). Tumors are not goal-seeking allocators in the sense SCAD describes; they evolve by mutation and selection without eligibility traces or explicit evaluation loops. The analogy is suggestive but mechanistically distant.

**Data access**: Controlled via EGA under managed-access DAC, requiring application through ctc.tracerx@ucl.ac.uk [TRACERx Non-small cell lung cancer - EGA European Genome ...](https://ega-archive.org/dacs/EGAC00001000632).

---

## 6. Data Gaps: DARCHE, Cross-Feeding Communities, Lineage Tracing

### DARCHE Chemostat Database — Not Located

Despite targeted searches for "DARCHE database chemostat experiments multi-omics resource allocation data access" and related queries, no specific information about a DARCHE chemostat database was retrieved in this search. The general chemostat/proteome-allocation literature (Scott 2010, You 2013) provides relevant experimental paradigms, but the specific contents, schema, scale coverage, and access method of any database named "DARCHE" could not be identified from available sources.

If DARCHE exists as described, it would potentially offer growth-rate-dependent allocation optimization data across multiple nutrient conditions — exactly the regime needed to test single-scale optimality with controlled environmental timescales. Its absence from this search means no specific chemostat dataset can be named for testing SCAD predictions at scale beyond what is already available through GEO/PRIDE submissions associated with published proteome-allocation studies.

### Microbial Cross-Feeding Communities — Not Located

Searches targeting microbial cross-feeding community experiments with public omics/metabolomics data (MetaCyc/BRENDA/MetaboLights repositories) did not yield specific datasets in this search round. Cross-feeding communities represent a natural test case for nesting identity because they involve coupled allocation dynamics across organisms: each member optimizes its own allocation while participating in metabolite exchange networks that create emergent system-level constraints.

MetaCyc and BRENDA are curated biochemical pathway databases rather than experimental datasets; MetaboLights is the EMBL-EBI repository for metabolomics studies. Without specific dataset identification, it cannot be assessed whether existing cross-feeding data could discriminate nested-optimization predictions from null models (e.g., simple Lotka-Volterra competition without allocation optimization).

### Developmental Lineage Tracing — Not Located

Developmental lineage tracing datasets that would enable testing cell→organism optimization tradeoffs across timescales were absent from retrieved sources. Such data would be uniquely suited to testing SCAD's nesting identity because development involves:
- Cell-level allocation decisions (proliferation vs. differentiation)
- Tissue-level morphogenesis driven by coordinated cell behavior
- Measurable timescale hierarchies (cell cycle → tissue patterning → organ formation)

The absence of identified lineage-tracing datasets with quantitative multi-scale measurements represents a significant gap for empirical validation of the nesting identity's central premise P3.

---

## 7. Synthesis: What Can and Cannot Be Tested

### Established Facts
- SCAD formally claims α_n = α_0 given timescale matching across levels; this is Lean-verified algebraically [
- Scott et al. (2010) established linear ribosomal-growth scaling in *E. coli* and yeast, providing quantitative single-scale allocation data [Interdependence of Cell Growth and Gene Expression ... - AAAS](https://www.science.org/doi/10.1126/science.1192588)
- You et al. (2013) demonstrated cAMP-mediated proteome-metabolism coordination using quantitative proteomics [Coordination of bacterial proteome with metabolism by cyclic ...](https://www.nature.com/articles/nature12446)
- WBE derived 3/4-power metabolic scaling from fractal network geometry; public allometry data available on figshare [A General Model for the Origin of Allometric Scaling Laws in ...](https://www.science.org/doi/10.1126/science.276.5309.122), [Item - Sizing Up Allometric Scaling Theory - Public Library ...](https://plos.figshare.com/articles/dataset/Sizing_Up_Allometric_Scaling_Theory/149694)
- TRACERx provides multiregion WGS of 100+ NSCLC tumors via EGA (EGAD00001003206, DAC EGAC00001000632) [TRACERx NSCLC, multiregion sequencing of the first 100 tumors](https://ega-archive.org/datasets/EGAD00001003206), [The evolution of lung cancer and impact of subclonal ... - Nature](https://www.nature.com/articles/s41586-023-05783-5)
- Human Protein Atlas offers single-cell and tissue-level proteome/transcriptome resources across human organs [The human cell proteome - The Human Protein Atlas](https://www.proteinatlas.org/humanproteome/single+cell), [The human proteome - The Human Protein Atlas](https://www.proteinatlas.org/humanproteome/tissue)
- ProteomeXchange/PRIDE coordinate global proteomics data including multi-organ quantitative maps (e.g., PXD055590) [ProteomeXchange](https://www.proteomexchange.org/), [ProteomeXchange Dataset PXD055590](https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD055590)

### Source Claims Requiring Caveats
- That timescale ratios *k* match across cell→tissue→organism levels: **no empirical measurement exists** in any retrieved source
- That multi-scale resource allocation optimality holds simultaneously at all biological scales without tradeoffs: **untested**
- That WBE allometry data can discriminate nesting identity from transport-constraint explanations: **mechanistically incompatible frameworks**; discrimination requires additional timescale measurements not present in current datasets

### Design Inferences (Not Established)
- Recommending specific τ_env and τ_loop measurements at cell, tissue, and organism levels to test premise P3 is an inference from the theory's stated requirements, not established by any retrieved dataset
- Proposing TRACERx as a nested-optimization testbed assumes tumor evolution maps onto SCAD loop structure — unvalidated
- Using Human Protein Atlas cross-tissue proteome variation as evidence for/against nesting identity assumes tissue-level allocation states are comparable across organs

### Unsupported Precision
No retrieved source provides measured values of τ_env or τ_loop at any biological scale. The α > 1 loop condition and critical-depth thresholds from SCAD cannot be checked against data. DARCHE database contents, microbial cross-feeding datasets, and developmental lineage tracing resources remain unlocated in this search round.

---

## 8. Practical Recommendations for Future Testing

Given the current evidence landscape, any empirical program to test nesting identity should prioritize:

1. **Timescale measurement at a single scale first**: Chemostat experiments with controlled environmental fluctuation frequencies could measure τ_env (perturbation period) and τ_loop (metabolic adjustment time constant) in bacteria like *E. coli*, testing whether α > 1 holds locally before attempting cross-scale comparisons. Existing proteomics datasets from Scott/You-style studies provide the allocation readouts; what's missing is systematic variation of environmental timescale.

2. **Cross-scale k-ratio estimation**: Paired measurements at adjacent scales (e.g., single-cell transcriptome dynamics vs. tissue morphogenesis rate in developing embryos) would directly test P3. No current public dataset combines both types of measurement with quantitative timescales.

3. **Null model specification**: Any test must specify what "non-nested" allocation looks like quantitatively — e.g., independent optimization at each scale without quality composition, or WBE-style geometric constraints producing similar scaling exponents through different mechanisms. Without null models calibrated to the same observables as SCAD predictions, discrimination is impossible.

4. **Repository searches for unlocated resources**: DARCHE, cross-feeding community omics (MetaboLights/MetaCyc/BRENDA-linked experimental datasets), and developmental lineage tracing databases warrant targeted follow-up queries with alternative naming conventions or repository-specific search strategies.
