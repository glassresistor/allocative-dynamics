# Public Data Paper Inventory — SCAD Evidence Strengthening Exploration
**Date:** 2026-12-31 · **Status:** exploration complete; OA channels exhausted for specific τ_env/τ_loop paired measurements

## Tier 1: Strongly Relevant (dynamic environment + cellular response kinetics paired)

### Duveau et al. eLife 2024 (PMC10990491, cited by 15)
- **Title:** Yeast cell responses and survival during periodic osmotic stress are controlled by glucose availability
- **Why relevant:** Quantifies dual periodic environmental fluctuations (osmotic stress + glucose deprivation) via microfluidics/time-lapse microscopy; shows phasing-dependent proliferation/survival/signaling — clearest example of τ_env decomposition concept in accessible literature
- **Public data:** PDF=Y, Suppl=Y
- **Gap for SCAD:** Measures yeast-specific dynamics not matched-hierarchy-level co-scaling; single-taxon result limits generalization

### Boulineau et al. PLoS One 2013 (PMC3640066, cited by 68)  
- **Title:** Single-cell dynamics reveals sustained growth during diauxic shifts
- **Why relevant:** Minute-resolution single-cell E. coli tracking during glucose→lactose transition; measures environmental change timing (glucose exhaustion) paired with cellular response kinetics (growth arrest duration, stochastic lac expression triggering resumption)
- **Public data:** PDF=Y, Suppl=Y
- **Gap for SCAD:** Bacterial system only; no hierarchical nesting or cross-level τ_env comparison

### Bren et al. BMC Syst Biol 2013 (PMC3626568, cited by 71) [NEEDS FULL ASSESSMENT]
- **Title:** The last generation of bacterial growth in limiting nutrient
- **Why relevant:** Alon lab robotic assay measuring E. coli growth rate/promoter activity/substrate level at high temporal resolution under N/C limitation; abrupt vs gradual cessation depending on nutrient status
- **Public data:** PDF=Y, Suppl=Y
- **Status:** Abstract suggests direct relevance but needs full-text verification for paired-timescale content

## Tier 2: Moderately Relevant (environmental change → molecular response without explicit pairing)

### Morin et al. mSphere 2020 (PMC7380570, cited by 26)
- **Title:** Genomewide Stabilization of mRNA during a "Feast-to-Famine" Growth Transition in Escherichia coli
- **Why relevant:** Transcriptome + mRNA decay analyses during glucose-acetate-starvation transition; genome-wide molecular response to environmental shift but no explicit timescale pairing reported in abstract
- **Public data:** PDF=Y, Suppl=Y

### Botte et al. Lab Chip 2024 (PMC11334764)
- **Title:** Size-related variability of oxygen consumption rates in individual human hepatic cells  
- **Why relevant:** Single-cell metabolic scaling with lognormal covariance between cell size and O₂ consumption; mentions "scaling laws" explicitly but focuses on tissue-model relevance rather than hierarchical co-scaling prediction
- **Public data:** PDF=N, Suppl=Y (supplementary materials available)

## Tier 3: Adjacent Framework Value / Methodology References

### Grigaitis et al. mSystems 2022 (PMC9426579, cited by 14)
- **Title:** A Computational Toolbox to Investigate the Metabolic Potential and Resource Allocation in Fission Yeast
- **Why adjacent:** Constraint-based modeling framework for resource allocation; theoretical reconstruction without measured environmental coupling data — similar profile to Yamagishi PNAS 2025

### Wang & Tang Nat Commun 2019 (PMC6901517, cited by 15)
- **Title:** Emergence of collective oscillations in adaptive cells
- **Why adjacent:** Theory predicting onset density/frequency from measured single-cell response functions; relevant to α budget/co-scaling conceptually but requires full-text assessment for quantitative predictions matching SCAD thresholds

### Mackay et al. Front Physiol 2016 (PMC5102910, cited by 21)
- **Title:** Systematic Characterization of Dynamic Parameters of Intracellular Calcium Signals
- **Why methodology reference:** Signal-processing algorithm for calcium transient parameter extraction; useful tooling reference if future τ_env experiments generate time-series data needing automated characterization

## Tier 4: Partially Relevant Technique/Modeling Papers

### Devriese et al. Biotechnol J 2026 (PMC13732799)
- **Title:** Liquid-Suspendable Metabolic Sensors Allow Real-Time Oxygen Consumption Monitoring in Caco-2 and Colon Organoid-Based Gut-on-a-Chip Models
- **Why partial:** Real-time metabolic measurement technique demonstration; relevant to experimental capability but not direct resource-allocation theory connection

### Mancini/Botte Front Bioeng Biotechnol 2026 (PMC13793550)  
- **Title:** Finite element simulations drive the design of in vitro models of down-scaled crosstalk in oxygen metabolism
- **Why partial:** Modeling + experimental validation of local resource effects in multi-spheroid systems; informs how microenvironment geometry affects individual cell metabolism but not hierarchical timescale coordination

### Wang Y et al. PLoS One 2015 (PMC4439059, cited by 11)
- **Title:** Studies of Antibiotic Resistance of Beta-Lactamase Bacteria under Different Nutrition Limitations at the Single-Cell Level
- **Why partial:** Microfluidic nutrient control enabling phenotype/genotype-resolved resistance studies; resource trade-off measurement but focused on drug response rather than fundamental allocation kinetics

## Honest Bottom Line for Outreach Narrative

**What we have:** 11 papers with public data spanning cellular metabolic scaling, microbial growth limitation dynamics, environmental fluctuation responses, and computational frameworks. Duveau + Boulineau provide strongest examples of dynamic-environment-plus-cellular-response pairing accessible via OA channels today — sufficient to demonstrate mechanistic plausibility for fundraising conversations without claiming definitive τ_env validation.

**What remains blocked:** Specific τ_env measurements at matched hierarchy levels across taxa (the core OPEN item in docs/20 §2) confirmed unavailable through all tested OA routes including Europe PMC REST, NCBI E-utilities, Wayback Machine variants, and Semantic Scholar citation graph mining. Journal access offer directly addresses this gap by enabling retrieval of paywalled primary literature that may contain these paired measurements — particularly Kolokotrones 2010 Nature for mammalian local β verification and Seeley/Visscher house-hunting papers for colony decision timescales.

**Recommended next step:** Use Duveau/Boulineau as concrete evidence examples in outreach materials showing "researchers are already measuring environmental-coupling dynamics at cellular scale" while positioning journal access requests as the path to completing the hierarchical co-scaling test that would convert SCAD from theoretically grounded hypothesis to empirically validated framework.
