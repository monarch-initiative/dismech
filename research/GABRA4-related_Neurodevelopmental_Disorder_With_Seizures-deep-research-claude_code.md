---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8, claude-opus-5-6
cached: false
start_time: '2026-12-30T17:15:08.966381'
end_time: '2026-12-30T17:28:07.555567'
duration_seconds: 778.59
template_file: templates/disease_pathophysiology_research.md
template_variables:
  disease_name: GABRA4-related neurodevelopmental disorder with seizures
  mondo_id: MONDO:0700358
  category: Mendelian
  causal_genes: GABRA4
  omim_id: not assigned
  synonyms: none recorded in MONDO
provider_config:
  timeout: 1800
  max_retries: 3
  parameters:
    allowed_domains: []
    claude_executable: claude
    skip_permissions: false
    allowed_tools:
    - WebSearch
    - WebFetch
    add_dirs: []
    timeout: 1800
    min_report_chars: 200
    extra_args: []
run_metadata:
  models_used:
  - claude-haiku-5-5
  - claude-opus-4-8
  - claude-opus-5-6
  web_search_requests: 14
  num_turns: 37
  total_cost_usd: 2.548156380000001
  session_id: eb144cb2-3b46-4051-8215-a0db0b5cdc51
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 183
  retrieval_calls: 181
  assistant_text_blocks: 3
citation_count: 36
reference_validation:
  total_references: 28
  verified: 26
  not_found: 2
  unverifiable: 0
  confabulation_rate: 0.071
  quotes_checked: 14
  quotes_valid: 7
  quotes_unsupported: 7
  unsupported_quote_references:
  - PMID:38565639
  - PMC:PMC11291759
  - PMID:35152403
  relevance_assessed: 26
  on_topic: 16
  unresolved_references:
  - DOI:10.1111/epi.17358
  - DOI:10.1038/s41431-024-01600-3
  needs_review: true
  validator_version: 0.8.0
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** GABRA4-related neurodevelopmental disorder with seizures
- **MONDO ID:** MONDO:0700358 (if available)
- **Causal gene(s):** GABRA4
- **OMIM:** not assigned
- **Synonyms:** none recorded in MONDO
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **GABRA4-related neurodevelopmental disorder with seizures** covering all of the
disease characteristics listed below. This report will be used to populate a disease knowledge
base entry. Be thorough and cite primary literature (PMID preferred) for all claims.

For each section, **suggested databases/resources** are listed. These are the first places
you should search for information on each topic.

---

### 1. Disease Information
> **Search first:** OMIM, Orphanet, ICD-10/ICD-11, MeSH, PubMed

- What is the disease? Provide a concise overview.
- What are the key identifiers? (OMIM, Orphanet, ICD-10/ICD-11, MeSH, Mondo)
- What are the common synonyms and alternative names?
- Is the information derived from individual patients (e.g., EHR) or aggregated disease-level resources?

### 2. Etiology

- **Disease Causal Factors**: What are the primary causes? (genetic, environmental, infectious, mechanistic)
- **Risk Factors**:
  > **Search first:** PubMed, Cochrane Library, UpToDate, clinical guidelines, ClinVar, ClinGen, GWAS Catalog, PheGenI, CTD, CDC, WHO, epidemiological databases
  - Genetic risk factors (causal variants, susceptibility loci, modifier genes)
  - Environmental risk factors (toxins, lifestyle, occupational exposures, age, sex, family history)
- **Protective Factors**:
  > **Search first:** PubMed, Cochrane Library, clinical trial databases, GWAS Catalog, gnomAD, WHO, CDC, nutrition databases
  - Genetic protective factors (protective variants, modifier alleles)
  - Environmental protective factors (diet, lifestyle, exposures that reduce risk)
- **Gene-Environment Interactions**: How do genetic and environmental factors interact to influence disease?
  > **Search first:** CTD, PubMed, PheGenI, GxE databases

### 3. Phenotypes
> **Search first:** HPO (Human Phenotype Ontology), OMIM, Orphanet, PubMed, clinicaltrials.gov, MedDRA, SNOMED CT, DECIPHER, LOINC

For each phenotype, provide:
- **Phenotype type**: symptoms, clinical signs, physical manifestations, behavioral changes, or laboratory abnormalities
  > For symptoms/signs: HPO, OMIM, Orphanet, PubMed
  > For behavioral changes: HPO, DSM, RDoC (Research Domain Criteria), PubMed
  > For laboratory abnormalities: LOINC, SNOMED CT, LabTests Online, PubMed
- **Phenotype characteristics**:
  > **Search first:** OMIM, Orphanet, HPO, PubMed
  - Age of symptom onset (neonatal, childhood, adult-onset, late-onset)
  - Symptom severity (mild, moderate, severe, variable)
  - Symptom progression (stable, progressive, episodic, fluctuating)
  - Frequency among affected individuals (percentage or qualitative)
- **Quality of life impact**: Effects on daily functioning and well-being (per-phenotype when possible)
  > **Search first:** EQ-5D database, SF-36, WHO QOL databases, PubMed
- Suggest HPO (Human Phenotype Ontology) terms for each phenotype

### 4. Genetic/Molecular Information

- **Causal Genes**: Gene mutations or chromosomal abnormalities responsible for disease (gene symbols, OMIM IDs)
  > **Search first:** OMIM, ClinVar, HGMD, Ensembl, NCBI Gene
- **Pathogenic Variants**:
  - Affected genes (gene symbols, HGNC IDs)
    > **Search first:** OMIM, NCBI Gene, Ensembl, HGNC, UniProt, GeneCards
  - Variant classification (pathogenic, likely pathogenic, VUS per ACMG/AMP guidelines)
    > **Search first:** ClinVar, ClinGen, ACMG/AMP guidelines, VarSome
  - Variant type/class (missense, frameshift, nonsense, splice-site, structural)
  - Allele frequency in population databases
    > **Search first:** gnomAD, 1000 Genomes, ExAC, TOPMed, dbSNP
  - Somatic vs germline origin
    > **Search first:** COSMIC (somatic), ClinVar, ICGC, TCGA
  - Functional consequences (loss of function, gain of function, dominant negative)
- **Modifier Genes**: Genes that modify disease severity or expression
- **Epigenetic Information**: DNA methylation, histone modifications, chromatin changes affecting disease
  > **Search first:** ENCODE, Roadmap Epigenomics, MethBase, DiseaseMeth
- **Chromosomal Abnormalities**: Large-scale genetic changes (aneuploidy, translocations, inversions)
  > **Search first:** DECIPHER, ClinVar, ECARUCA, UCSC Genome Browser

### 5. Environmental Information

- **Environmental Factors**: Non-genetic contributing factors (toxins, radiation, pollution, occupational exposure)
  > **Search first:** CTD (Comparative Toxicogenomics Database), TOXNET, PubMed, EPA databases
- **Lifestyle Factors**: Behavioral factors (smoking, diet, exercise, alcohol consumption)
  > **Search first:** CDC databases, WHO, PubMed, NHANES
- **Infectious Agents**: If applicable, pathogens causing or triggering disease (bacteria, viruses, fungi, parasites)
  > **Search first:** NCBI Taxonomy, ViPR, BV-BRC, MicrobeDB, GIDEON

### 6. Mechanism / Pathophysiology

**Present this section as an ordered causal chain first, then the detail below.**
Open with a numbered sequence of mechanistic steps running from the initiating
lesion (mutation, exposure, infection) to the clinical manifestation, one step per
line, each naming what it causes next. State the causal verb explicitly ("leads
to", "results in") and say where a step is inferred rather than demonstrated.
Where the mechanism branches, show the branch. The categories below are a
checklist of what to cover within those steps, not the organizing structure —
a step may draw on several of them, and a category may contribute to several
steps.

- **Molecular Pathways**: Specific signaling cascades or biochemical pathways involved (Wnt, MAPK, mTOR, PI3K-AKT, etc.)
  > **Search first:** KEGG, Reactome, WikiPathways, PathBank, BioCyc
- **Cellular Processes**: Cell-level mechanisms (apoptosis, autophagy, cell cycle dysregulation, inflammation, etc.)
  > **Search first:** Gene Ontology (GO), Reactome, KEGG, PubMed
- **Protein Dysfunction**: How protein structure or function is altered (misfolding, aggregation, loss of function, gain of function)
  > **Search first:** UniProt, PDB (Protein Data Bank), InterPro, Pfam, AlphaFold
- **Metabolic Changes**: Alterations in metabolic processes (energy metabolism, lipid metabolism, amino acid metabolism)
  > **Search first:** KEGG, BioCyc, HMDB (Human Metabolome Database), BRENDA
- **Immune System Involvement**: Role of immune response (autoimmunity, immunodeficiency, chronic inflammation)
  > **Search first:** ImmPort, Immunome Database, IEDB, Gene Ontology
- **Tissue Damage Mechanisms**: How tissues/ are injured (oxidative stress, ischemia, fibrosis, necrosis)
  > **Search first:** PubMed, Gene Ontology, Reactome
- **Biochemical Abnormalities**: Specific molecular defects (enzyme deficiencies, receptor dysfunction, ion channel defects)
  > **Search first:** BRENDA, UniProt, KEGG, OMIM, PubMed
- **Epigenetic Changes**: DNA methylation, histone modifications affecting gene expression in disease
  > **Search first:** ENCODE, Roadmap Epigenomics, MethBase, DiseaseMeth
- **Molecular Profiling** (if available):
  - Transcriptomics/gene expression changes
    > **Search first:** GEO (Gene Expression Omnibus), ArrayExpress, GTEx, Human Cell Atlas, SRA
  - Proteomics findings
    > **Search first:** PRIDE, ProteomeXchange, Human Protein Atlas, STRING, BioGRID
  - Metabolomics signatures
    > **Search first:** MetaboLights, Metabolomics Workbench, HMDB, METLIN
  - Lipidomics alterations
    > **Search first:** LIPID MAPS, SwissLipids, LipidHome, Metabolomics Workbench
  - Genomic structural features
    > **Search first:** UCSC Genome Browser, Ensembl, NCBI, dbVar, DGV
- **Advanced Technologies** (if applicable):
  - Single-cell analysis findings (cell-type specific mechanisms, cellular heterogeneity)
    > **Search first:** Human Cell Atlas, Single Cell Portal, GEO, CELLxGENE
  - Spatial transcriptomics findings
    > **Search first:** GEO, Spatial Research, Vizgen, 10x Genomics data
  - Multi-omics integration results
    > **Search first:** TCGA, ICGC, cBioPortal, LinkedOmics, PubMed
  - Functional genomics screens (CRISPR, RNAi)
    > **Search first:** DepMap, GenomeRNAi, PubMed, BioGRID ORCS

For each mechanism, describe:
- The causal chain from initial trigger to clinical manifestation
- Which mechanisms are upstream vs downstream
- What cell types and biological processes are involved
- Suggest GO terms for biological processes and CL terms for cell types

### 7. Anatomical Structures Affected

- **Organ Level**:
  - Primary organs directly affected
  - Secondary organ involvement (complications, secondary effects)
  - Body systems involved (cardiovascular, nervous, digestive, respiratory, endocrine, etc.)
  > **Search first:** Uberon, FMA (Foundational Model of Anatomy), OMIM, HPO, ICD-11, MeSH, SNOMED CT
- **Tissue and Cell Level**:
  - Specific tissue types affected (epithelial, connective, muscle, nervous)
  - Specific cell populations targeted (with Cell Ontology terms)
  > **Search first:** Uberon, Human Protein Atlas, Cell Ontology, Human Cell Atlas, CellMarker, PanglaoDB
- **Subcellular Level**:
  - Cellular compartments involved (mitochondria, nucleus, ER, lysosomes) (with GO Cellular Component terms)
  > **Search first:** Gene Ontology (Cellular Component), UniProt, Human Protein Atlas
- **Localization**:
  - Specific anatomical sites (with UBERON terms)
    > **Search first:** FMA, Uberon, NeuroNames (for brain), SNOMED CT
  - Lateralization (unilateral, bilateral, asymmetric)
    > **Search first:** HPO, clinical literature, imaging databases

### 8. Temporal Development

- **Onset**:
  - Typical age of onset (congenital, pediatric, adult, geriatric)
  - Onset pattern (acute, subacute, chronic, insidious)
  > **Search first:** OMIM, Orphanet, HPO, PubMed
- **Progression**:
  - Disease stages (early, intermediate, advanced, end-stage)
    > **Search first:** Cancer Staging Manual (AJCC), WHO classifications, PubMed
  - Progression rate (rapid, slow, variable)
  - Disease course pattern (episodic, relapsing-remitting, progressive, stable)
  - Disease duration (self-limited, chronic lifelong)
  > **Search first:** Disease registries, longitudinal cohort databases, natural history studies, PubMed, Orphanet, OMIM
- **Patterns**:
  - Remission patterns (spontaneous, treatment-induced)
    > **Search first:** Clinical trial databases, disease registries, PubMed
  - Critical periods (time windows of vulnerability or opportunity for intervention)
    > **Search first:** PubMed, developmental biology databases, clinical guidelines

### 9. Inheritance and Population

- **Epidemiology**:
  - Prevalence (cases per 100,000 at given time)
  - Incidence (new cases per 100,000 per year)
  > **Search first:** Orphanet, CDC, WHO, GBD (Global Burden of Disease), national registries, SEER, disease registries
- **For Genetic Etiology**:
  - Inheritance pattern (AD, AR, X-linked, mitochondrial, multifactorial, polygenic)
    > **Search first:** OMIM, Orphanet, ClinVar, GTR (Genetic Testing Registry)
  - Penetrance (complete, incomplete, age-dependent)
    > **Search first:** ClinVar, OMIM, PubMed, ClinGen
  - Expressivity (variable, consistent)
    > **Search first:** OMIM, ClinVar, PubMed
  - Genetic anticipation (increasing severity in successive generations)
    > **Search first:** OMIM, PubMed (especially for repeat expansion disorders)
  - Germline mosaicism
    > **Search first:** ClinVar, OMIM, genetic counseling literature, PubMed
  - Founder effects (population-specific mutations)
    > **Search first:** gnomAD, population genetics databases, PubMed
  - Consanguinity role
    > **Search first:** OMIM, population studies, genetic counseling resources
  - Carrier frequency
    > **Search first:** gnomAD, carrier screening databases, GeneReviews, GTR
- **Population Demographics**:
  - Affected populations (ethnic or demographic groups with higher prevalence)
    > **Search first:** gnomAD, 1000 Genomes, PAGE Study, PubMed, population registries
  - Geographic distribution (endemic areas, regional variation)
    > **Search first:** WHO, CDC, GBD, Orphanet, geographic epidemiology databases
  - Geographic distribution of specific variants
  - Sex ratio (male:female)
    > **Search first:** Disease registries, OMIM, PubMed, epidemiological databases
  - Age distribution of affected individuals
    > **Search first:** CDC, disease registries, SEER, Orphanet

### 10. Diagnostics

- **Clinical Tests**:
  - Laboratory tests (blood, urine, tissue chemistry, specific enzyme assays)
    > **Search first:** LOINC, LabTests Online, PubMed
  - Biomarkers (proteins, metabolites, genetic markers, circulating biomarkers)
    > **Search first:** FDA Biomarker List, BEST (Biomarkers, EndpointS, and other Tools), PubMed
  - Imaging studies (X-ray, CT, MRI, PET, ultrasound)
    > **Search first:** RadLex, DICOM, Radiopaedia, imaging databases
  - Functional tests (pulmonary function, cardiac stress tests)
    > **Search first:** LOINC, clinical guidelines, PubMed
  - Electrophysiology (EEG, EMG, ECG, nerve conduction studies)
    > **Search first:** LOINC, clinical neurophysiology databases, PubMed
  - Biopsy findings (histopathology, immunohistochemistry)
    > **Search first:** SNOMED CT, College of American Pathologists resources, PubMed
  - Pathology findings (microscopic examination)
    > **Search first:** SNOMED CT, Digital Pathology databases, PubMed
- **Genetic Testing**:
  > **Search first:** GTR (Genetic Testing Registry), GeneReviews, ClinGen
  - Overview of recommended genetic testing approach
  - Whole genome sequencing (WGS) utility
    > **Search first:** GTR, ClinVar, GEL (Genomics England), gnomAD
  - Whole exome sequencing (WES) utility
    > **Search first:** GTR, ClinVar, OMIM, GeneMatcher
  - Gene panels (which panels, which genes)
    > **Search first:** GTR, ClinVar, laboratory-specific databases
  - Single gene testing
    > **Search first:** GTR, ClinVar, OMIM, GeneReviews
  - Chromosomal microarray (CMA)
    > **Search first:** DECIPHER, ClinVar, dbVar, ECARUCA
  - Karyotyping
    > **Search first:** Chromosome Abnormality Database, ClinVar, cytogenetics resources
  - FISH
    > **Search first:** ClinVar, cytogenetics databases, PubMed
  - Mitochondrial DNA testing
    > **Search first:** MITOMAP, MSeqDR, ClinVar, GTR
  - Repeat expansion testing
    > **Search first:** GTR, ClinVar, repeat expansion databases, PubMed
- **Omics-Based Diagnostics** (if applicable):
  - RNA sequencing / transcriptomics
    > **Search first:** GEO, ArrayExpress, GTEx, RNA-seq databases
  - Proteomics
    > **Search first:** PRIDE, ProteomeXchange, FDA Biomarker database
  - Metabolomics
    > **Search first:** MetaboLights, Metabolomics Workbench, HMDB
  - Epigenomics
    > **Search first:** GEO, ENCODE, Roadmap Epigenomics, MethBase
  - Liquid biopsy
    > **Search first:** COSMIC, ClinVar, liquid biopsy databases, PubMed
- **Clinical Criteria**:
  - Standardized diagnostic criteria (DSM, ICD, society guidelines)
    > **Search first:** DSM-5, ICD-11, clinical society guidelines, UpToDate
  - Differential diagnosis (other conditions to rule out, with distinguishing features)
    > **Search first:** DynaMed, UpToDate, clinical decision support systems
- **Screening**:
  - Screening methods for asymptomatic individuals (newborn screening, carrier screening, cascade screening)
    > **Search first:** ACMG recommendations, CDC newborn screening, GTR

### 11. Outcome/Prognosis

- **Survival and Mortality**:
  - Survival rate (5-year, 10-year, overall)
    > **Search first:** SEER, cancer registries, disease-specific registries, PubMed
  - Life expectancy (with and without treatment if applicable)
    > **Search first:** Orphanet, disease registries, actuarial databases, PubMed
  - Mortality rate
    > **Search first:** CDC, WHO, GBD, national mortality databases
  - Disease-specific mortality (deaths directly attributable to disease)
    > **Search first:** Disease registries, CDC Wonder, GBD, PubMed
- **Morbidity and Function**:
  - Morbidity (disease-related disability and health impacts)
    > **Search first:** GBD, WHO, disability databases, PubMed
  - Disability outcomes (long-term functional impairments)
    > **Search first:** ICF (International Classification of Functioning), disability registries
  - Quality of life measures (EQ-5D, SF-36, PROMIS, disease-specific tools)
    > **Search first:** EQ-5D database, SF-36, PROMIS, PubMed
- **Disease Course**:
  - Complications (secondary problems: infections, organ failure, etc.)
    > **Search first:** ICD codes, disease registries, clinical databases, PubMed
  - Recovery potential (likelihood and extent of recovery, with vs without treatment)
    > **Search first:** Natural history studies, rehabilitation databases, PubMed
- **Prediction**:
  - Prognostic factors (age, disease severity, biomarkers, treatment response)
    > **Search first:** Prognostic models databases, clinical calculators, PubMed
  - Prognostic biomarkers (molecular markers predicting disease course)
    > **Search first:** FDA Biomarker database, PubMed, cancer prognostic databases

### 12. Treatment

- **Pharmacotherapy**:
  - Pharmacological treatments (drug names, drug classes, mechanisms of action)
    > **Search first:** DrugBank, RxNorm, ATC classification, DailyMed, FDA databases
  - Pharmacogenomics (how genetic variants affect drug metabolism, efficacy, toxicity)
    > **Search first:** PharmGKB, CPIC (Clinical Pharmacogenetics), FDA Table of PGx Biomarkers
- **Advanced Therapeutics**:
  - Gene therapy (viral vectors, CRISPR, gene replacement, gene editing)
    > **Search first:** ClinicalTrials.gov, FDA gene therapy database, ASGCT resources
  - Cell therapy (stem cell transplant, CAR-T, cellular therapeutics)
    > **Search first:** ClinicalTrials.gov, FDA cell therapy database, FACT standards
  - RNA-based therapies (ASOs, siRNA, mRNA therapies)
    > **Search first:** ClinicalTrials.gov, FDA approvals, PubMed
  - Targeted therapies (treatments directed at specific molecular targets)
    > **Search first:** My Cancer Genome, OncoKB, ClinicalTrials.gov, FDA approvals
  - Immunotherapies (checkpoint inhibitors, monoclonal antibodies)
    > **Search first:** Cancer Immunotherapy Database, FDA approvals, ClinicalTrials.gov
- **Surgical and Interventional**:
  - Surgical interventions (types of surgery, timing, outcomes)
    > **Search first:** CPT codes, surgical registries, clinical guidelines, PubMed
- **Supportive and Rehabilitative**:
  - Supportive care (symptom management, pain control, nutrition)
    > **Search first:** Clinical guidelines, Cochrane Library, PubMed
  - Rehabilitation (physical therapy, occupational therapy, speech therapy)
    > **Search first:** Rehabilitation medicine databases, clinical guidelines, PubMed
- **Experimental**:
  - Experimental treatments in clinical trials (with NCT identifiers if available)
    > **Search first:** ClinicalTrials.gov, EU Clinical Trials Register, WHO ICTRP
- **Treatment Outcomes**:
  - Treatment response rates
    > **Search first:** Clinical trial databases, FDA reviews, systematic reviews, PubMed
  - Side effects and adverse events
    > **Search first:** FDA Adverse Event Reporting System (FAERS), MedWatch, PubMed
- **Treatment Strategy**:
  - Treatment algorithms (clinical pathways, decision trees)
    > **Search first:** Clinical practice guidelines, NCCN Guidelines, UpToDate
  - Combination therapies
    > **Search first:** ClinicalTrials.gov, treatment guidelines, PubMed
  - Personalized medicine approaches (genotype-guided treatment)
    > **Search first:** My Cancer Genome, CIViC, PharmGKB, precision medicine databases

For each treatment, suggest NCIT (NCI Thesaurus) clinical-intervention terms where applicable.

### 13. Prevention

- **Prevention Levels**:
  - Primary prevention (preventing disease occurrence: vaccination, risk factor modification)
    > **Search first:** CDC, WHO, USPSTF recommendations, Cochrane Library
  - Secondary prevention (early detection and treatment: screening programs, early intervention)
    > **Search first:** USPSTF, CDC screening guidelines, WHO
  - Tertiary prevention (preventing complications in those with disease)
    > **Search first:** Clinical guidelines, disease management protocols, PubMed
- **Immunization**: Vaccine strategies (if applicable)
  > **Search first:** CDC vaccine schedules, WHO immunization, FDA vaccine database
- **Screening and Early Detection**:
  - Screening programs (population-based: newborn screening, cancer screening)
    > **Search first:** CDC screening programs, USPSTF, cancer screening databases
  - Genetic screening (carrier screening, preimplantation genetic diagnosis, prenatal testing)
    > **Search first:** ACMG recommendations, ACOG guidelines, GTR
  - Risk stratification (identifying high-risk individuals for targeted prevention)
    > **Search first:** Risk prediction models, clinical calculators, PubMed
- **Behavioral Interventions**: Lifestyle modifications to reduce risk
  > **Search first:** CDC, WHO, behavioral intervention databases, Cochrane Library
- **Counseling**: Genetic counseling (risk assessment, family planning guidance)
  > **Search first:** NSGC resources, ACMG guidelines, GeneReviews
- **Public Health**:
  - Public health interventions (sanitation, vector control, health education)
    > **Search first:** CDC, WHO, public health databases, PubMed
  - Environmental interventions (reducing environmental risk factors)
    > **Search first:** EPA databases, WHO environmental health, PubMed
- **Prophylaxis**: Preventive medications or procedures
  > **Search first:** Clinical guidelines, FDA approvals, PubMed

### 14. Other Species / Natural Disease

- **Taxonomy**: Species affected (with NCBI Taxon identifiers)
  > **Search first:** NCBI Taxonomy
- **Breed**: Specific breeds affected (with VBO identifiers if applicable)
  > **Search first:** VBO (Vertebrate Breed Ontology)
- **Gene**: Orthologous genes in other species (with NCBI Gene IDs)
  > **Search first:** NCBI Gene
- **Natural Disease**:
  - Naturally occurring disease in other species (companion animals, wildlife)
    > **Search first:** OMIA (Online Mendelian Inheritance in Animals), VetCompass, PubMed
  - Veterinary relevance and importance in animal health
    > **Search first:** OMIA, veterinary databases, PubMed
- **Comparative Biology**:
  - Comparative pathology (similarities and differences across species)
    > **Search first:** OMIA, comparative pathology databases, PubMed
  - Evolutionary conservation of disease mechanisms
    > **Search first:** HomoloGene, OrthoMCL, Alliance of Genome Resources
- **Transmission** (if applicable):
  - Zoonotic potential
    > **Search first:** CDC zoonotic diseases, WHO zoonoses, GIDEON
  - Cross-species susceptibility
    > **Search first:** NCBI Taxonomy, veterinary databases, PubMed

### 15. Model Organisms

- **Model Types**:
  - Model organism type (mammalian, invertebrate, cellular, in vitro)
    > **Search first:** Alliance of Genome Resources, model organism databases
  - Specific model systems (mouse, rat, zebrafish, Drosophila, C. elegans, yeast, cell lines, organoids, iPSCs)
    > **Search first:** MGI, RGD, ZFIN, FlyBase, WormBase, SGD, ATCC, Cellosaurus
  - Induced models (drug treatment, surgical intervention, environmental manipulation)
    > **Search first:** MGI, model organism databases, PubMed
- **Genetic Models**:
  - Types available (knockout, knock-in, transgenic, conditional, humanized)
    > **Search first:** MGI, IMPC, KOMP, EuMMCR, IMSR
- **Model Characteristics**:
  - Phenotype recapitulation (how well model reproduces human disease features)
    > **Search first:** Model organism databases, comparative studies, PubMed
  - Model limitations (aspects of human disease not captured)
    > **Search first:** Model organism databases, PubMed, review articles
- **Applications**:
  - Research applications (what aspects of disease can be studied)
    > **Search first:** Model organism databases, PubMed
- **Resources**:
  - Model databases
    > **Search first:** MGI, RGD, ZFIN, FlyBase, WormBase, IMSR, EMMA, MMRRC

---

## Citation Requirements

- Cite primary literature (PMID preferred) for all mechanistic and clinical claims
- Prioritize recent reviews and landmark papers
- Include direct quotes from abstracts where possible to support key statements
- Distinguish evidence source types: human clinical, model organism, in vitro, computational

## Output Format

Structure your response as a comprehensive narrative organized by the sections above.
For each section, provide:
- Factual content with specific details (numbers, percentages, gene names, variant nomenclature)
- Ontology term suggestions (HPO, GO, CL, UBERON, CHEBI, NCIT, MONDO) where applicable
- Evidence citations with PMIDs
- Direct quotes from abstracts to support key claims
- Clear indication when information is not available or not applicable for this disease

This report will be used to populate a disease knowledge base entry with:
- Pathophysiology descriptions with causal chains
- Gene/protein annotations (HGNC, GO terms)
- Phenotype associations (HP terms) with frequencies
- Cell type involvement (CL terms)
- Anatomical locations (UBERON terms)
- Chemical entities (CHEBI terms)
- Treatment annotations (NCIT terms)
- Evidence items with PMIDs and exact abstract quotes
- Epidemiology, prognosis, diagnostic, and prevention information
- Animal model descriptions with phenotype recapitulation details


## Output

The shell has no network access here, so I'll read the primary pages with the web-fetch tool, in the foreground.

# GABRA4-related neurodevelopmental disorder with seizures (MONDO:0700358): research report

*Causal gene: **GABRA4** (HGNC:4078). Report date: 2026-12-30.*

## Scope, bottom line and limits

**Interpretation used.** This report covers the monoallelic germline or early post-zygotic GABRA4 disorder under MONDO:0700358. It excludes GABRA4 common-variant association with autism, addiction and similar traits, except as background.

**Bottom line**
- The gene is GABRA4, encoding the GABA-A receptor α4 subunit.
- The detailed human evidence is one four-patient series, which includes the index case ([PMID 38565639](https://pmc.ncbi.nlm.nih.gov/articles/PMC11291759/)), plus one further proband with a VUS ([PMID 42359281](https://www.micropublication.org/static/jats/micropub-biology-002162.xml)).
- Only the two codon-300 variants recur at a site, and both carriers are mosaic.
- The direction of the functional effect is disputed.
- No treatment, survival, prevalence or penetrance data exist beyond single-patient observations.

**Evidence I could not read**
- **Ahring 2022** ([PMID 35781801](https://pubmed.ncbi.nlm.nih.gov/35781801/)): title only, plus how others describe it. The full text was blocked, and PubMed lists no abstract.
- **Kuroda 2026** ([PMID 42469594](https://pubmed.ncbi.nlm.nih.gov/42469594/)): title and metadata only. This paper may add a patient and should be obtained before curating.
- **Fan 2020** ([PMID 32033586](https://pubmed.ncbi.nlm.nih.gov/32033586/)): abstract only.
- OMIM, Orphanet, PanelApp and the gnomAD browser could not be read.

**Quotes.** I read Vogel 2022 directly from its PDF. Other quotes came through a page-fetch tool, so check them against the source before using them as `snippet` values.

---

## 1. Disease information

**Overview.** MONDO defines it as "A neurodevelopmental disorder caused by variation in the GABRA4 gene." The definition lists developmental delay, epileptiform EEG abnormalities, and autism and/or ADHD. It gives seizures, brain MRI abnormalities and intellectual disability as *less* frequent ([OLS4](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0700358)). The disease name therefore overstates how constant seizures are.

| Resource | Finding |
|---|---|
| MONDO | MONDO:0700358; no synonyms; parent MONDO:0100500, Mendelian neurodevelopmental disorder ([OLS4](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0700358)) |
| OMIM | Gene entry 137141 only was retrieved ([HGNC](https://rest.genenames.org/fetch/symbol/GABRA4)). I could not check for a phenotype entry; the request states none is assigned |
| Orphanet, ICD-10/11, MeSH | No disease-specific entry confirmed. Orphanet was blocked; ICD and MeSH were not searched |
| Gene2Phenotype | G2P03766, same disease name, **moderate** confidence ([G2P](https://www.ebi.ac.uk/gene2phenotype/lgd/G2P03766)) |

**Alternative names in use**
- "GABRA4-associated disorder" and "GABRA4-related developmental and epileptic encephalopathy" are ClinVar condition labels ([ClinVar VCV002691736](https://www.ncbi.nlm.nih.gov/clinvar/variation/2691736/), [VCV002686038](https://www.ncbi.nlm.nih.gov/clinvar/variation/2686038/)).
- These are submitter labels, not MONDO synonyms.

**Gene–disease validity (structured databases)**

| Source | Classification | Disease term used | Evaluated |
|---|---|---|---|
| PanelApp Australia | Strong, AD | Neurodevelopmental disorder (MONDO:0700092) | 2025-01-17 |
| G2P | Moderate, AD | Complex neurodevelopmental disorder (MONDO:0100038) | 2025-08-11 |
| Ambry | Limited, AD | Genetic DEE (MONDO:0100062) | 2024-06-17 |
| Illumina | Limited, AD | Genetic DEE (MONDO:0100062) | 2023-06-23 |
| ClinGen | **None published**; Epilepsy GCEP in precuration | n/a | n/a |

Sources: [GenCC](https://thegencc.org/genes/HGNC:4078); [ClinGen](https://search.clinicalgenome.org/kb/genes/HGNC:4078).

**Source type.** Knowledge comes from individual case reports, not registries or cohort data.

---

## 2. Etiology

**Cause.** Monoallelic GABRA4 missense variants, typically de novo ([G2P](https://www.ebi.ac.uk/gene2phenotype/lgd/G2P03766)).

**Genetic risk factors**
- *Causal variants:* see Section 4.
- *Autism association (separate claim):* A family study of 470 white families reported allelic association at RS1912960 in GABRA4 (P = .01) and a GABRA4–GABRB1 interaction (OR 2.9, P = .002) ([PMID 16080114](https://pubmed.ncbi.nlm.nih.gov/16080114/)).
- *Copy-number observation:* A 2.4 Mb 4p12–p11 duplication including GABRA4 was maternally inherited by three siblings in a family with autism. A TOP3B-region deletion was also present in the family ([PMID 32028044](https://pubmed.ncbi.nlm.nih.gov/32028044/)). This does not support the missense disorder directly.

**Environmental risk, protective factors and gene–environment interaction.** I found no disease-specific evidence for any of these.

---

## 3. Phenotypes

### Individual patients

| | P1 | P2 | P3 | P4 | Watson proband |
|---|---|---|---|---|---|
| Variant | p.Thr300Ile | p.Pro266Leu | p.Thr300Asn | p.Val212Ile | p.Ile114Asn |
| Sex, age | F, 8 y | F, 9 y | M, 4 y | M, 10 y | M, 6 y |
| Zygosity | Mosaic | Heterozygous | Mosaic | Heterozygous | Heterozygous |
| Seizures | Sleep-related hypermotor, BTCS; onset 3.5 y | None | Atonic, myoclonic, focal, BTCS; onset 6–7 mo | None | Medically refractory |
| EEG | Right frontal | Right fronto-centro-temporal sharp waves | Slow spike-wave, multifocal spikes | Normal | Not extracted |
| MRI | Normal | White-matter signal, delayed myelination | Suspected FCD, delayed myelination; histology MOGHE | Normal | Not extracted |
| Development | Delay, mainly speech; borderline ID | Global delay; IQ <55 | Severe, non-verbal; regression 6–20 mo | Global delay; borderline ID | Global delay with regression |
| Behaviour, other | Dyspraxia, attention and executive deficits, insomnia | ASD, aggression, attention deficit; unsteady broad-based gait | Axial hypotonia, choreiform movements | ADHD, ASD, tics, disruptive mood | DEE |

Sources: P1–P4, [PMID 38565639](https://pmc.ncbi.nlm.nih.gov/articles/PMC11291759/) and, for P1, [PMID 35152403](https://push-zb.helmholtz-munich.de/deliver.php?id=32964). Watson proband, [PMID 42359281](https://www.micropublication.org/static/jats/micropub-biology-002162.xml).

### Frequencies and HPO terms

Denominators are the four-patient series. P4 has a variant of uncertain contribution, so I also show the three transmembrane-domain (TMD) patients. **The TMD-only column is my recount, not a published figure.**

| Phenotype | HPO | Series | TMD only |
|---|---|---|---|
| Global developmental delay (speech-predominant in P1) | HP:0001263 | 4/4 | 3/3 |
| Delayed speech and language development | HP:0000750 | Not tabulated | Documented in P1, P2, P3 |
| Epileptiform EEG | HP:0011182; HP:0011185 if focal | 3/4 | 3/3 |
| Attention deficit | HP:0000736; HP:0007018 for P4 | 3/4 | 2/3 |
| Seizure | HP:0001250 | 2/4 | 2/3 |
| Autistic behavior | HP:0000729 | 2/4 | 1/3 |
| Structural brain abnormality (includes delayed myelination, HP:0012448) | Per finding | 2/4 | 2/3 |
| Intellectual disability beyond borderline | HP:0001249 | 2/4 (recount) | 2/3 |

The abstract gives: "developmental delay (4/4), epileptiform EEG abnormalities (3/4), attention deficits (3/4), seizures (2/4)" ([PMID 38565639](https://pubmed.ncbi.nlm.nih.gov/38565639/)). Adding the Watson proband brings seizures to 3/5 (my arithmetic, across non-uniform ascertainment).

**Reported in one or two patients** ([PMID 38565639](https://pmc.ncbi.nlm.nih.gov/articles/PMC11291759/)):
- *Seizure types:* bilateral tonic-clonic seizure with focal onset (HP:0007334), focal-onset seizure (HP:0007359), myoclonic seizure (HP:0032794), atonic seizure (HP:0010819).
- *Motor:* axial hypotonia (HP:0008936), chorea (HP:0002072), broad-based gait (HP:0002136), speech apraxia (HP:0011098; P1 was described as having verbal dyspraxia).
- *Course and behaviour:* developmental regression (HP:0002376), aggressive behavior (HP:0000718), insomnia (HP:0100785).

**Dysmorphism.** Features were described in P2 and P4, but no shared facial pattern is evident. P4 also had ptosis with Marcus Gunn jaw-winking, IUGR and syndactyly, and some features were shared with the mother. I would not curate these as disease features.

**Severity and progression.** Severity ranges from borderline cognition to profound impairment. Regression occurred in P3 and in the Watson proband. P1 and P2 had none.

**Quality of life.** No instrument-based data were found. Functional impact is inferred from case descriptions: P1 attended kindergarten with special education at 5.5 years ([PMID 35152403](https://push-zb.helmholtz-munich.de/deliver.php?id=32964)). P3 cannot sit or stand and does not speak. P4 required residential admission for aggression ([PMID 38565639](https://pmc.ncbi.nlm.nih.gov/articles/PMC11291759/)).

---

## 4. Genetic and molecular information

**Gene.** GABRA4: HGNC:4078, OMIM 137141, NCBI Gene 2557, UniProt P48169, 4p12, MANE Select NM_000809.4 ([HGNC](https://rest.genenames.org/fetch/symbol/GABRA4)).

### Variants

| Variant (NM_000809.4) | Domain | Origin | In silico (REVEL / AlphaMissense) | ClinVar | Function |
|---|---|---|---|---|---|
| c.899C>T, p.Thr300Ile | TM2 | De novo, mosaic | 0.95 / 0.9945 | **P/LP**, multiple submitters | Patch data; interpretation disputed |
| c.899C>A, p.Thr300Asn | TM2 | De novo, mosaic | 0.85 / 0.9921 | VUS (2024-07-03) | Simulation only |
| c.797C>T, p.Pro266Leu | TM1 | De novo, heterozygous | 0.94 / 0.9963 | No record found | Simulation only |
| c.634G>A, p.Val212Ile | Extracellular | Probably de novo, not confirmed | 0.43 / 0.223 (benign) | VUS (2023-02-18) | Not tested |
| c.341T>A, p.Ile114Asn | Extracellular | Unresolved; mother negative, father "possibly mosaic" | Not extracted | VUS (2023-11-19) | Reduced current |

Sources: in silico and origin, [PMID 38565639](https://pmc.ncbi.nlm.nih.gov/articles/PMC11291759/); Ile114Asn, [PMID 42359281](https://www.micropublication.org/static/jats/micropub-biology-002162.xml); classifications, [ClinVar](https://www.ncbi.nlm.nih.gov/clinvar/?term=GABRA4%5Bgene%5D).

- **Class.** All are missense. Thr300Ile was the only P/LP record among the entries I retrieved from 76 single-gene ClinVar records. My significance filter did not apply cleanly, so confirm that count.
- **Population frequency.** The four series variants are reported absent from gnomAD ([PMID 38565639](https://pmc.ncbi.nlm.nih.gov/articles/PMC11291759/)).
- **Constraint.** pLI is 1 and LOEUF 0.39 on the [ClinGen gene page](https://search.clinicalgenome.org/kb/genes/HGNC:4078). Missense variation is depleted, "particularly in the region of the gene that encodes amino acids 1-334" ([PMID 38565639](https://pmc.ncbi.nlm.nih.gov/articles/PMC11291759/), citing a preprint).

**Val212Ile should be treated cautiously.**
- The authors conclude its contribution "remains uncertain", and that "non-paternity cannot be completely ruled out" ([PMID 38565639](https://pmc.ncbi.nlm.nih.gov/articles/PMC11291759/)).
- The abstract calls all three new variants de novo, but Table 1 marks this one as *not* confirmed.
- G2P's comment describes a maternally inherited variant in a separate domain. The paper says the SNV was found "only in the patient"; the maternally inherited finding was an Xq25–q26.1 duplication. This looks like a G2P curation error (my inference).

**Mosaicism**
- *Thr300Ile:* 17% of blood reads (26/155), confirmed in oral mucosa ([PMID 35152403](https://push-zb.helmholtz-munich.de/deliver.php?id=32964)).
- *Thr300Asn:* 16% by genome sequencing (7/44). Sanger estimates were about 9.2% in blood and 19.8% in oral mucosa ([PMID 38565639](https://pmc.ncbi.nlm.nih.gov/articles/PMC11291759/)).
- Brain mosaicism is unmeasured in P1: "Because no brain tissue was analyzed, the degree of mosaicism in epileptogenic brain areas remains unknown" ([PMID 35152403](https://push-zb.helmholtz-munich.de/deliver.php?id=32964)). I found no report of variant testing in P3's resected tissue.
- That both codon-300 carriers are mosaic could suggest constitutional codon-300 variants are more severe. This is my speculation, and no source tests it.

**Modifier genes, epigenetics, recurrent chromosomal abnormality.** None established. The CNVs in P3 (2q13 duplication) and P4 (Xq duplication) were judged non-contributory by the authors.

---

## 5. Environmental information

I found no evidence for toxin, lifestyle or infectious causes. P1 had a suspected fever-related seizure at 10 weeks during pyelonephritis ([PMID 35152403](https://push-zb.helmholtz-munich.de/deliver.php?id=32964)). This is one observation, not evidence of a trigger.

---

## 6. Mechanism and pathophysiology

### Ordered causal chain

1. A de novo or early post-zygotic GABRA4 missense variant **produces** an altered α4 subunit. *(Demonstrated genetically for TMD variants.)*
2. The altered α4 **is incorporated into** GABA-A receptors. *(Shown in vitro for Thr300Ile, with expression and surface trafficking comparable to wild type.)*
3. The mechanism then **branches by variant**:
   - **3a. Thr300Ile, kinetic change:** **results in** faster and more extensive desensitization, and **loss of** neurosteroid potentiation. *(Demonstrated in oocytes.)*
   - **3b. Thr300Ile, gain-of-function reading:** **results in** higher peak currents. *(Reported by a second group; known to me only second-hand.)*
   - **3c. Pro266Leu:** **may lead to** a more dynamic pore with a gain-of-function tendency. *(Simulation only.)*
   - **3d. Ile114Asn:** **results in** roughly halved peak current, **attributed to** reduced membrane expression. *(In vitro; expression itself was not measured.)*
4. Altered receptors **disrupt** extrasynaptic tonic inhibition, notably in dentate gyrus and thalamus. *(Inferred for patients; the normal α4 role is demonstrated in knockout mice.)*
5. Disrupted tonic inhibition **leads to** abnormal network excitability and altered circuit development. *(Inferred.)*
6. Network dysfunction **results in** epileptiform EEG changes, seizures, developmental delay and behavioural features. *(Association in patients; causality of this step not shown in a model.)*

### Is it gain or loss of function?

The sources disagree, and I would not record a single direction.

| Source | Variant | Finding | Reading |
|---|---|---|---|
| Vogel 2022, primary ([PMID 35152403](https://push-zb.helmholtz-munich.de/deliver.php?id=32964)) | Thr300Ile | "accelerated desensitization and a lack of seizure-protective neurosteroid function"; maximal current and dose-response comparable to WT | "molecular change-of-function"; disrupted tonic inhibition |
| Ahring 2022, letter ([PMID 35781801](https://pubmed.ncbi.nlm.nih.gov/35781801/)) | Thr300Ile | Title: "displays gain-of-function traits"; Sajan cites "higher peak current amplitudes" | Partial gain of function |
| Sajan 2024, computational ([PMID 38565639](https://pmc.ncbi.nlm.nih.gov/articles/PMC11291759/)) | Thr300Ile, Thr300Asn | Stiffer TMD; "potentially loss of function" | Possible loss |
| Sajan 2024, computational | Pro266Leu | More mobile TM2; "could hint towards a gain-of-function effect" | Possible gain |
| Watson 2026, primary ([PMID 42359281](https://www.micropublication.org/static/jats/micropub-biology-002162.xml)) | Ile114Asn | Median current about half of WT (n = 12 per group, p = 0.033); EC50 2.4 vs 4.3 µM, described as similar | Possible loss via expression |
| G2P, database | Disease level | "undetermined non-loss-of-function" (inferred) | Non-LoF |

**Vogel 2022 detail** ([PDF](https://push-zb.helmholtz-munich.de/deliver.php?id=32964))
- Human α4β2 and α4β3 receptors were tested in *Xenopus* oocytes, with western blots in HEK293 cells.
- My approximate readings from Figure 2, for α4β3 at 1 µM GABA: desensitization rose from about 0.1 to 0.7. Potentiation by 1 µM THDOC fell from about 450% to 150% of control. Read exact values from the supplement before curating.
- The desensitization effect was reproduced with rat subunits.
- Neither the oocyte nor HEK experiments in the main text used δ-containing receptors, which limits inference about native extrasynaptic α4βδ receptors.

**Simulation limits.** The authors caution about "Finite simulation time (here sub-microsecond) combined with a relatively low number of replicates" (three per condition) ([PMID 38565639](https://pmc.ncbi.nlm.nih.gov/articles/PMC11291759/)).

### Supporting biology

- **Normal function.** α4-containing receptors are mainly extrasynaptic and contribute to tonic inhibition ([UniProt P48169](https://rest.uniprot.org/uniprotkb/P48169.txt)). α4 knockout mice show "a lack of tonic inhibition in dentate granule cells and thalamic relay neurons" ([PMID 17005728](https://pubmed.ncbi.nlm.nih.gov/17005728/), model organism).
- **Pharmacology.** α4-containing receptors "are insensitive to benzodiazepine (BDZ) modulation" ([PMID 17512983](https://pubmed.ncbi.nlm.nih.gov/17512983/), review).
- **Secondary regulation.** Seizures upregulate α4 through Egr3 at the GABRA4 promoter, and Egr3 knockout mice have about 50% less hippocampal GABRA4 mRNA ([PMID 16091474](https://pubmed.ncbi.nlm.nih.gov/16091474/), rodent). In paediatric cortical epilepsy specimens, α4 expression was increased and neurosteroid potentiation reduced ([PMID 32243088](https://pubmed.ncbi.nlm.nih.gov/32243088/), human tissue). These are consequences of epilepsy generally, not of this disorder.
- **Analogous genes.** Four of five functionally altered GABRD variants were gain-of-function, in patients with neurodevelopmental disorders and generalized epilepsy ([PMID 34633442](https://pubmed.ncbi.nlm.nih.gov/34633442/)). Variants at the paralogous proline of GABRA1, GABRB2, GABRB3 and GABRG2 "caused GOF by increasing GABA sensitivity by 3- to 23-fold" ([PMID 39642202](https://pubmed.ncbi.nlm.nih.gov/39642202/)). This supports, but does not prove, gain of function for Pro266Leu.
- **Glia.** GABRA4 is also expressed in astrocytes and microglia, and its role there "is still widely unknown" ([PMID 35152403](https://push-zb.helmholtz-munich.de/deliver.php?id=32964)).

**Not available for this disorder.** Metabolic, immune, tissue-damage, epigenetic, proteomic, metabolomic, single-cell or spatial data. P1's CSF, metabolic and autoimmune workup was unrevealing.

**Suggested terms**
- *GO process:* gamma-aminobutyric acid signaling pathway (GO:0007214); synaptic transmission, GABAergic (GO:0051932); chloride transmembrane transport (GO:1902476).
- *GO function:* GABA-A receptor activity (GO:0004890).
- *CL:* dentate gyrus granule cell (CL:2000089). No suitable CL term for thalamic relay neuron was found.
- *CHEBI:* gamma-aminobutyric acid (CHEBI:16865).

---

## 7. Anatomical structures affected

- **Organ and system.** Brain, central nervous system. No consistent extracerebral involvement.
- **Regions (inferred from expression and mouse physiology).** Dentate gyrus of hippocampal formation (UBERON:0001885) and thalamus. Sajan states expression is highest in these regions ([PMID 38565639](https://pmc.ncbi.nlm.nih.gov/articles/PMC11291759/)). For thalamus, the search returned dorsal plus ventral thalamus (UBERON:0001897); check its fit.
- **Regions (observed in patients).** Frontal cortex (UBERON:0001870). Right-sided frontal or fronto-centro-temporal EEG or MRI findings appeared in P1, P2 and P3. Three patients are too few to infer lateralization.
- **White matter.** Signal change or delayed myelination in P2 and P3.
- **Subcellular.** Plasma membrane, mainly extrasynaptic; GABA-A receptor complex (GO:1902711).

**MOGHE in P3.** MOGHE stands for mild malformation of cortical development with oligodendroglial hyperplasia.
- Somatic SLC35A2 variants were found in 9/20 (45%) of MOGHE patients in one series ([PMID 33407896](https://pubmed.ncbi.nlm.nih.gov/33407896/)).
- I found no mention of SLC35A2 testing in the Sajan paper. P3 could therefore have a second, independent lesion, although this is my inference.
- I would not curate MOGHE as a feature of the GABRA4 disorder on this evidence.

---

## 8. Temporal development

- **Onset.** Infancy to early childhood. P3 had hypotonia from early infancy and seizures from 6–7 months. P1 had delay noted at 2 years and seizures from 3.5 years.
- **Course.** Chronic. P1's seizures clustered, remitted for 2 years, then recurred ([PMID 35152403](https://push-zb.helmholtz-munich.de/deliver.php?id=32964)). P3 lost milestones between 6 and 20 months.
- **Stages, adult course and critical periods.** Not defined. The oldest patient described was about 11 years, so there are no adult data.

---

## 9. Inheritance and population

- **Prevalence and incidence.** Not established. I found individual-level detail for five probands. Kuroda 2026 may add more.
- **Inheritance.** Autosomal dominant, typically de novo ([G2P](https://www.ebi.ac.uk/gene2phenotype/lgd/G2P03766)).
- **Penetrance.** Unknown. No unaffected carrier of a TMD variant was described. The Ile114Asn father is "possibly mosaic", and I did not extract his clinical status.
- **Expressivity.** Variable. Thr300Ile and Thr300Asn affect one codon at similar blood mosaicism, yet P1 is borderline and P3 is profoundly affected. Brain mosaic fraction is unknown.
- **Sex ratio.** Two female and three male. Uninformative.
- **Ancestry.** All four series patients are recorded as white, which likely reflects ascertainment.
- **Anticipation, founder effects, consanguinity, carrier frequency.** No evidence, and not expected for a de novo dominant disorder.
- **Germline mosaicism.** Not documented. Possible paternal mosaicism was raised for Ile114Asn only ([PMID 42359281](https://www.micropublication.org/static/jats/micropub-biology-002162.xml)).

---

## 10. Diagnostics

**Genetic testing**
- There is no GABRA4-specific guideline. General guidelines apply:
  - ACMG: "We strongly recommend that ES/GS be considered as a first- or second-tier test for patients with CA/DD/ID" ([PMID 34211152](https://pubmed.ncbi.nlm.nih.gov/34211152/)).
  - NSGC: "Genetic testing is strongly recommended for all individuals with unexplained epilepsy, without limitation of age" ([PMID 36281494](https://pubmed.ncbi.nlm.nih.gov/36281494/)).
- Trio exome or genome is the practical choice, because de novo status carries much of the evidence.
- **Check low allele fractions.** The two codon-300 variants sat at 16–17% of reads, so germline filters could discard them. Confirming in a second tissue such as oral mucosa was informative in both cases.
- Panels may omit GABRA4, given its limited-to-strong ratings. I could not verify panel content.
- Karyotype, FISH, mtDNA and repeat testing have no specific role. Microarray serves the differential.

**Other tests**
- *EEG:* epileptiform in 3/4, including P2, who had no apparent seizures. A baseline EEG is therefore reasonable without overt seizures (my inference).
- *MRI:* normal in 2/4; abnormalities are nonspecific.
- *Biomarkers, omics, biopsy:* none are diagnostic.

**Diagnostic criteria.** None exist. Diagnosis is molecular plus a compatible phenotype.

**Differential diagnosis**

| Condition | Distinguishing point |
|---|---|
| GABRD disorder | Overlaps strongly. Generalized epilepsy reported ([PMID 34633442](https://pubmed.ncbi.nlm.nih.gov/34633442/)); GABRA4 cases with seizures include focal epilepsy |
| GABRB3 disorder | Gain- and loss-of-function variants give distinct phenotypes ([PMID 35383156](https://pubmed.ncbi.nlm.nih.gov/35383156/)) |
| GABRB1 disorder | 19 individuals; gain-of-function variants cause severe early-onset disease ([PMID 40472023](https://pubmed.ncbi.nlm.nih.gov/40472023/)) |
| SLC35A2 brain mosaicism | Consider when MOGHE is present ([PMID 33407896](https://pubmed.ncbi.nlm.nih.gov/33407896/)) |

Clinical features do not reliably separate these, so sequencing does.

**Screening.** I found no newborn or carrier screening programme. Parental testing should be offered.

---

## 11. Outcome and prognosis

- **Survival, life expectancy, mortality.** No data. No deaths were reported in the cases I read.
- **Function.** Ranges from kindergarten attendance with support (P1) to complete dependence (P3).
- **Epilepsy outcome.** P1 was seizure-free for 2 years, then relapsed. P3's seizure frequency fell only after callosotomy. The Watson proband is medically refractory.
- **Prognostic factors.** None validated. In the series, all three patients with epileptic features had TMD variants and P4 (extracellular) had neither seizures nor EEG changes. The later Ile114Asn proband, also extracellular, has refractory DEE. A simple domain rule therefore does not hold, assuming that VUS is causal.

---

## 12. Treatment

**There is no disease-specific therapy.** A ClinicalTrials.gov search for "GABRA4" returned [zero studies](https://clinicaltrials.gov/search?term=GABRA4). All evidence below is single-patient observation.

| Intervention | NCIT | Patient | Outcome |
|---|---|---|---|
| Brivaracetam add-on | C65270 | P1 | Reduced to one to two nocturnal seizures per night |
| Zonisamide + brivaracetam | n/a | P1 | Seizure-free 2 years, then recurrence |
| Lamotrigine | C38703 | P1 | Stabilization in combination; later withdrawn |
| Levetiracetam, lacosamide | n/a | P1 | Withdrawn for agitation |
| Valproate | n/a | P1 | Stopped for hepatopathy; seizures then increased |
| Midazolam infusion (plus LCM, LEV, chloral hydrate, propofol) | n/a | P1 | Clinical improvement in ICU |
| Sultiame, clobazam | n/a | P2 | "did not show any benefit" |
| Ketogenic diet | C173168 | P3 | "worsened both seizures and development"; stopped at 15 months |
| Right frontal resection | n/a | P3 | Treatment resistance continued |
| Corpus callosotomy | None found | P3 | "eventually reduced the seizure frequency" |

Sources: P1, [PMID 35152403](https://push-zb.helmholtz-munich.de/deliver.php?id=32964); P2 and P3, [PMID 38565639](https://pmc.ncbi.nlm.nih.gov/articles/PMC11291759/).

**Source conflict.** Sajan states P1 was seizure-free on brivaracetam *and lamotrigine*. The original report says "LTG was withdrawn and she remained seizure-free under ZNS and BRV for 2 years, but later experienced a recurrence". I would follow the original.

**Vigabatrin: caution, by analogy only**
- Hypersensitivity occurred with GABRB3 gain-of-function variants, and the authors state "caution is required when prescribing vigabatrin" ([PMID 33585817](https://pubmed.ncbi.nlm.nih.gov/33585817/)).
- Serious side effects were also reported in two GABRB1 gain-of-function carriers ([PMID 40472023](https://pubmed.ncbi.nlm.nih.gov/40472023/)).
- I found no report of vigabatrin use in a GABRA4 patient. Because gain of function is plausible here, functional data should precede its use where possible (my inference).

**Benzodiazepines and neurosteroids.** α4-containing receptors are benzodiazepine-insensitive, but other receptor subtypes remain responsive, so this does not predict clinical failure. Neurosteroid therapy has a theoretical problem for Thr300Ile, whose receptors lost THDOC potentiation. Neither point has been tested clinically.

**Supportive care.** Physical therapy (NCIT:C15302), occupational therapy (NCIT:C121351), speech language therapy (NCIT:C159273), special education and behavioural support are standard for the phenotype. They have not been studied in this disorder.

**Gene, cell or RNA therapy; pharmacogenomics.** None found. The unresolved direction of effect is a barrier to knockdown or replacement strategies (my inference).

---

## 13. Prevention

- **Primary prevention.** None for de novo variants.
- **Genetic counseling (NCIT:C15240).** Recurrence risk is usually low for de novo variants but not zero because of possible parental mosaicism. No GABRA4-specific figure exists. This is general genetics reasoning rather than a sourced claim.
- **Reproductive options.** Prenatal or preimplantation testing is technically possible once a familial pathogenic variant is known. VUS such as Val212Ile and Ile114Asn are poor targets.
- **Secondary and tertiary prevention.** Early developmental referral, EEG when episodes are suspected, and seizure safety planning. No disease-specific evidence.
- **Immunization, prophylaxis, environmental and public health measures.** No disease-specific guidance found.

---

## 14. Other species and natural disease

- **Orthologs**

| Species | Taxon | Gene |
|---|---|---|
| Human | NCBITaxon:9606 | [NCBI Gene 2557](https://www.ncbi.nlm.nih.gov/gene/2557) |
| Mouse | NCBITaxon:10090 | [NCBI Gene 14397, MGI:95616](https://www.informatics.jax.org/marker/MGI:95616) |
| Zebrafish | NCBITaxon:7955 (from general knowledge; verify) | [ZDB-GENE-050417-360](https://zfin.org/ZDB-GENE-050417-360) |

- **Naturally occurring disease.** I did not retrieve any, and OMIA was not searched.
- **Conservation.** Thr300 lies in a TT(I/L) motif described as conserved and "intolerant towards variation" ([PMID 35152403](https://push-zb.helmholtz-munich.de/deliver.php?id=32964)).
- **Transmission.** Not applicable.

---

## 15. Model organisms

**No model carries a patient variant**, as far as I found. Existing animal models are loss-of-function, so they may not reproduce a missense change-of-function disorder.

| Model | Findings | Relevance |
|---|---|---|
| Gabra4 KO mouse, Chandra 2006 ([PMID 17005728](https://pubmed.ncbi.nlm.nih.gov/17005728/)) | "viable, breed normally, and are superficially indistinguishable from WT mice"; lost tonic inhibition; insensitive to gaboxadol | Establishes α4 role in tonic inhibition |
| Gabra4 KO mouse, Chandra 2008 ([PMID 18076749](https://pubmed.ncbi.nlm.nih.gov/18076749/)) | "significantly more sensitive to pentylenetetrazol-induced seizures" | Supports loss → excitability |
| Gabra4 KO mouse, Fan 2020 ([PMID 32033586](https://pubmed.ncbi.nlm.nih.gov/32033586/)) | Autistic-like behaviour, enhanced spatial memory, "attenuated susceptibility to pentylenetrazol-induced seizures"; NMDAR signalling upregulated | Recapitulates behaviour, not seizures |
| gabra4 mutant zebrafish ([PMID 41416012](https://pubmed.ncbi.nlm.nih.gov/41416012/)) | Mutations "result in increased swim velocity of larval zebrafish" | Mild hyperactivity |
| *Xenopus* oocytes, HEK cells ([PMID 35152403](https://push-zb.helmholtz-munich.de/deliver.php?id=32964), [PMID 42359281](https://www.micropublication.org/static/jats/micropub-biology-002162.xml)) | Variant electrophysiology | Direct variant evidence, non-neuronal |

**The knockout seizure data conflict.** Chandra 2008 reports *increased* and Fan 2020 *reduced* pentylenetetrazol susceptibility. Sajan's introduction states knockouts are "more susceptible" and appears to cite Fan 2020 for that passage. That direction matches Chandra 2008, not Fan's abstract. Do not carry the citation forward unchecked.

**

I have retrieved enough to write the report. Writing it now.

# Comprehensive Research Report: GABRA4-related neurodevelopmental disorder with seizures (MONDO:0700358)

**Interpretation note (stated per instructions):** This report covers the disorder defined by **MONDO:0700358**, whose causal gene is **GABRA4** (HGNC:4078; encoding the γ-aminobutyric acid type A receptor subunit α4). The MONDO label uses the human-readable disease name, not a serial number; the gene is confirmed by the MONDO definition's citation to PMID 38565639 and by the MONDO/HGNC cross-reference retrieved below. This is an **ultra-rare, recently delineated (2022–2024) candidate monogenic entity** with four published patients in total. The evidence base is correspondingly thin, and I flag evidence class (case report, functional study, model organism, ontology/database, guideline) throughout. I was unable to retrieve a ClinGen validity classification (none exists yet — see §9), the Wiley/Nature publisher pages and OMIM/Orphanet were bot-blocked, and I could not read the Kuroda 2026 full text (abstract not indexed); these gaps are marked in place.

---

## 1. Disease Information

**Overview.** GABRA4-related neurodevelopmental disorder with seizures is a neurodevelopmental disorder caused by (presumed) de novo or early post-zygotic missense variation in *GABRA4*. Per the MONDO definition (EBI OLS4, verbatim): *"A neurodevelopmental disorder caused by variation in the GABRA4 gene. This disorder is characterised by developmental delay, epileptiform EEG abnormalities, and autism spectrum disorder, and/or attention deficit hyperactivity disorder. Other phenotypes observed less frequently include seizures, brain MRI abnormalities, and intellectual disability."* (source class: structured ontology; MONDO:0700358, cites PMID 38565639).

Note the nomenclature tension: although the MONDO *name* places "with seizures" in the title, the MONDO *definition* and the primary cohort (Sajan 2024, PMID 38565639) classify overt seizures as a **less frequent (2/4)** feature, with developmental delay and epileptiform EEG being the more consistent findings. GABRA4 "has not been associated with a monogenic condition" historically (Vogel 2022, PMID 35152403, abstract verbatim: *"To date, GABRA4, encoding the α4-subunit, has not been associated with a monogenic condition"*), and the primary authors frame it as a **candidate** gene still requiring corroboration.

**Key identifiers.**
- **MONDO:** MONDO:0700358 (OLS4; parent = MONDO:0100500 "Mendelian neurodevelopmental disorder")
- **Gene (HGNC):** HGNC:4078; symbol GABRA4; name "gamma-aminobutyric acid type A receptor subunit alpha4"; locus 4p12; Entrez Gene 2557; Ensembl ENSG00000109158; UniProt P48169; MANE Select NM_000809.4 / ENST00000264318.4 (source: genenames.org REST).
- **OMIM:** Gene entry 137141 (GABRA4). **No OMIM phenotype (disease) MIM number is assigned** — consistent with the template header. (OMIM entry pages were 403-blocked; the esummary confirmed only the gene title.)
- **Orphanet:** No Orphanet disease entry for GABRA4 could be confirmed (orpha.net bot-blocked; api.orphacode.org returned no entry). Likely none exists.
- **ICD-10 / ICD-11 / MeSH:** No disease-specific code identified; this entity has no dedicated ICD or MeSH term. (Not retrieved because almost certainly not assigned for this newly described entity.)
- **Synonyms:** None recorded in MONDO (OLS4 returned an empty synonym list). Note that competing GenCC disease terms exist (see §9): "neurodevelopmental disorder" (MONDO:0100092), "complex neurodevelopmental disorder" (MONDO:0100038, used by Gene2Phenotype), and "genetic developmental and epileptic encephalopathy" (MONDO:0100062, used by Ambry and Illumina). The field has **not** converged on a single disease term — this is a live lump/split issue.

**Data derivation.** Information is derived from **individual patient reports** (n=4 total across 2 papers) plus functional/model-organism studies and structured databases, not from any aggregated registry. There is no EHR-scale or epidemiologic dataset.

---

## 2. Etiology

**Primary cause.** Heterozygous missense variants in *GABRA4*, arising **de novo** or as **early post-zygotic (mosaic)** events. No environmental, infectious, or acquired cause is implicated. Four variants are published (all in NM_000809.4):

| Variant (cDNA) | Protein | Domain | Patient | Origin | PMID |
|---|---|---|---|---|---|
| c.899C>T | p.Thr300Ile | TMD2 (pore) | P1 | de novo, **mosaic 17%** (26/155 reads blood) | 35152403; 38565639 |
| c.797C>T | p.Pro266Leu | TMD1 | P2 | de novo, heterozygous (VAF 63%) | 38565639 |
| c.899C>A | p.Thr300Asn | TMD2 (pore) | P3 | de novo, **mosaic** (~9.2% blood / 19.8% oral mucosa) | 38565639 |
| c.634G>A | p.Val212Ile | ECD | P4 | presumed de novo (father Sanger-negative; non-paternity not excluded) | 38565639 |

Thr300Asn affects the **same codon** as the index Thr300Ile variant (Sajan 2024, verbatim: *"The p.(Thr300Asn) variant impacts the same codon as the previously reported variant p.(Thr300Ile)"*). An additional variant, **p.Ile114Asn (c.341T>A, ECD)**, was functionally studied in a 2026 micropublication (Watson 2026, DOI 10.17912/micropub.biology.002162) in a boy with DEE — relevant to the gene but **not** part of the Sajan cohort. A 2026 report (Kuroda, PMID 42469594, Am J Med Genet A, DOI 10.1002/ajmg.a.70255) describes another **ECD** GABRA4 variant contributing to developmental delay and epilepsy, but **its abstract is not indexed and I could not read the full text** — treat as an unverified additional case lead.

**Genetic risk factors / susceptibility loci.** Separately from this Mendelian entity, common and rare *GABRA4* variation has a **long, weaker literature as an autism and generalized-epilepsy susceptibility locus** — e.g., allelic association and GABRA4×GABRB1 interaction in autism (Ma 2005, PMID 16080114, verbatim: *"we conclude that GABRA4 is involved in the etiology of autism"*; OR 2.9, P=.002), "Further evidence of GABRA4 and TOP3B as autism susceptibility genes" via a 4p duplication (Riley 2020, PMID 32028044), and GABA-A subunit mutational burden in genetic generalized epilepsy (May 2018, Lancet Neurol, cited in Vogel 2022). **Source class: association/GWAS-type studies — these support a polygenic/susceptibility role and should be kept conceptually separate from the monogenic entity MONDO:0700358.** Vogel 2022 explicitly straddles both: *"growing evidence points toward both a monogenic and a polygenic role also in focal epilepsies."*

**Constraint as supporting evidence.** GABRA4 is **loss-of-function intolerant but the pathogenic variants are missense gain/change-of-function** (see §4, §6). ClinGen gene facts: **pLI = 1, LOEUF = 0.39, %HI = 27.48** (ClinGen KB). Sajan 2024 notes regional missense constraint: *"The GABRA4 gene shows a statistically significant depletion of missense variation in the general population … particularly in the region of the gene that encodes amino acids 1-334"* (cites a bioRxiv preprint — preprint-class evidence).

**Environmental / lifestyle / infectious risk factors; protective factors; gene–environment interactions.** **None reported.** No toxin, exposure, dietary, or infectious contributor is described for this monogenic disorder, and no protective alleles or GxE interactions are published. (Not applicable.)

---

## 3. Phenotypes

All frequencies are from the **n=4 Sajan 2024 cohort (PMID 38565639)** unless noted — these denominators are tiny and should be read as qualitative. Gene2Phenotype (G2P03766) curates the phenotype set as **Seizure, Global developmental delay, Intellectual disability, Autism**, all sourced to PMID 38565639 (confidence "moderate").

| Phenotype | Type | Frequency | Onset / course | HPO suggestion |
|---|---|---|---|---|
| Developmental delay (speech-predominant to global) | neurodevelopmental | **4/4** | childhood; non-progressive (regression in P3 only) | HP:0001263 Global developmental delay; HP:0000750 Delayed speech and language development |
| Epileptiform EEG abnormalities | lab/electrophysiology | **3/4** | childhood | HP:0011185 EEG with focal epileptiform discharges; HP:0011182 Interictal epileptiform activity |
| Intellectual disability (borderline→severe/non-verbal) | cognitive | 4/4 (borderline in P1,P4; IQ<55 P2; severe non-verbal P3) | childhood | HP:0001249 Intellectual disability |
| Attention deficits / ADHD | behavioral | 3/4 | childhood | HP:0007018 Attention deficit hyperactivity disorder; HP:0000736 Short attention span |
| Autistic features / ASD | behavioral | 2/4 (P2, P4) | childhood | HP:0000729 Autistic behavior |
| Seizures | clinical sign | **2/4** (P1, P3) | **P1 onset 3.5 y; P3 onset 6–7 mo** | HP:0001250 Seizure |
| — seizure types | | | sleep-related hypermotor + BTCS (P1); atonic, myoclonic, focal, BTCS (P3) | HP:0007359 Focal-onset seizure; HP:0007334 Bilateral tonic-clonic seizure with focal onset; HP:0032794 Myoclonic seizure; HP:0010819 Atonic seizure |
| Structural brain MRI abnormality | imaging | 2/4 (P2 delayed myelination/WM lesions; P3 suspected FCD→MOGHE) | congenital/early | HP:0012448 Delayed myelination; HP:0032046 Focal cortical dysplasia |
| Hypotonia (axial) + choreiform movements | neurological | P3 | infancy | HP:0001252 Hypotonia; HP:0008936 Axial hypotonia; HP:0002072 Chorea |
| Aggressive behavior, tics, disruptive mood | behavioral | P2, P4 | childhood | HP:0000718 Aggressive behavior |
| Insomnia, verbal dyspraxia | behavioral/neuro | P1 | childhood | HP:0100785 Insomnia; HP:0011098 Speech apraxia |
| Developmental regression | neurodevelopmental | P3 (milestones lost 6–20 mo) | infancy | HP:0002376 Developmental regression |
| Broad-based/unsteady gait | neurological | P2 | childhood | HP:0002136 Broad-based gait |

Per-patient "Additional neurological/behavioral abnormalities" (Table 1, verbatim): P1 *"Dyspraxia, deficits affecting attention, executive function, language comprehension, insomnia"*; P2 *"ASD with impaired social interaction, aggressive behavior, attention deficits, repetitive behavior/language"*; P3 *"Truncal and axial hypotonia, choreiform movements"*; P4 *"ADHD and ASD with learning disability, tics, disruptive mood behavior."*

Dysmorphism is **variable and likely non-specific/coincidental** (P2: broad face, upslanting palpebral fissures, hypotelorism; P4: ptosis, Marcus Gunn jaw-winking, microcephaly OFC 6th centile, strabismus, 2–3 toe syndactyly [possibly familial]). All HP IDs above were verified in OLS4 in this session.

**Quality-of-life impact.** No formal QoL instrument (EQ-5D/SF-36/PROMIS) data exist. Functional burden is inferable from the case descriptions: P3 is *"globally delayed, not aware of his surroundings, non-verbal"* with feeding dependence after multifocal drug-resistant epilepsy and two brain surgeries; P1 attends kindergarten with special education; P4 required residential placement for behavioral dysregulation. (Source class: case description, not validated QoL measurement.)

---

## 4. Genetic / Molecular Information

**Causal gene.** *GABRA4* (HGNC:4078; OMIM 137141; Entrez 2557; Ensembl ENSG00000109158; UniProt P48169; 4p12; 9 exons; minus strand NC_000004.12:46,918,899–46,993,580). MANE NM_000809.4. Protein: 554 aa α4 subunit of the heteropentameric GABA-A receptor chloride channel.

**Pathogenic variants and classification (ClinVar, retrieved this session).**
- **p.Thr300Ile (VCV002691736):** **Pathogenic/Likely pathogenic**, criteria provided, multiple submitters, no conflicts, last evaluated 2025-11-20; trait "GABRA4-associated disorder." Variant xrefs include **OMIM 137141.0001** (i.e., OMIM has catalogued this as an allelic variant) and ClinGen CA356769711. This is the **only P/LP** GABRA4 variant in ClinVar.
- **p.Thr300Asn (VCV002686038):** VUS, multiple submitters no conflicts, last eval 2024-07-03; trait "GABRA4-related developmental and epileptic encephalopathy."
- **p.Val212Ile (VCV003342750):** VUS, single submitter, 2023-02-18.
- **p.Ile114Asn (VCV003364428):** VUS, single submitter, 2023-11-19.
- **p.Pro266Leu:** **no ClinVar record** (count 0).

Across all GABRA4, ClinVar holds ~76 single-gene records, overwhelmingly VUS. **No ACMG class is assigned in the primary papers**; Sajan 2024 relies on in-silico predictors only. In-silico (Sajan 2024): REVEL/AlphaMissense were pathogenic/pathogenic for Thr300Ile (0.95/0.9945), Pro266Leu (0.94/0.9963), Thr300Asn (0.85/0.9921); but **Val212Ile was REVEL 0.43 (inconclusive) / AlphaMissense 0.223 (benign)** — the authors state its contribution *"remains uncertain."*

**Variant type/class.** All published pathogenic variants are **missense**, clustering in the transmembrane domains (TMD1 Pro266; TMD2/pore Thr300) with one extracellular (Val212/Ile114). Thr300 lies in a conserved **T-T-I/L (TTL) motif** at the pore, described by Vogel 2022 as *"a hot spot for epilepsy-causing de novo variants in GABAA receptors"* that is *"intolerant towards variation."* Gene2Phenotype comment (verbatim): *"Evidence is for 3 variants clustered in neurotransmitter-gated ion-channel transmembrane region."*

**Allele frequency.** All four Sajan variants and Thr300Ile are **absent from gnomAD** (gnomAD page itself was not readable this session; absence is per the primary papers).

**Somatic vs germline.** **Germline / post-zygotic mosaic.** Two of four are demonstrably mosaic (P1 Thr300Ile 17%; P3 Thr300Asn ~9–20%), confirmed in ectodermal (oral mucosa) tissue. Sajan 2024: *"Somatic mosaicism of pathogenic variants has been observed in many genes that cause monogenic epilepsy."* UniProt P48169 lists only one unrelated somatic entry (a breast-cancer S516R) — not disease-relevant here.

**Functional consequence — change-of-function (not simple LoF).** This is the crux and is genuinely unsettled:
- **Vogel 2022 (TEVC in *Xenopus* oocytes + HEK, α4β2/α4β3 ± δ):** The Thr300Ile mutant showed *"comparable GABA-elicited maximal whole cell amplitudes and dose-response curves"* to WT, but **markedly accelerated desensitization** (*"The extent of desensitization was much higher in receptors formed with the α4T300I mutant … indicative of faster channel inactivation"*) and **loss of neurosteroid potentiation** — THDOC (tetrahydrodeoxycorticosterone, 1 µM) potentiation was *"markedly reduced"* and the mutant was *"nearly THDOC insensitive."* They frame this as *"a molecular change-of-function"* producing *"disrupted tonic inhibition."*
- **Ahring 2022 commentary (PMID 35781801, Epilepsia; no abstract):** reinterprets the same variant as displaying **gain-of-function traits** (title). Sajan 2024 summarizes this as *"a partial gain-of-function effect based on higher peak current amplitudes."* I could **not** retrieve the Ahring numbers (Wiley 403); EC50/fold-change values are unverified.
- **Sajan 2024 MD simulations (PDB 7QN9 α4β3δ, GROMACS, 0.5 µs, n=3):** Thr300Ile/Thr300Asn → *"an overall less dynamic TMD,"* *"longer time spent in the closed state and hence potentially loss of function"*; Pro266Leu → *"a more dynamic behavior,"* which *"could hint towards a gain-of-function effect."* So within one cohort the two codons point in **opposite mechanistic directions** — the authors explicitly decline to resolve gain vs loss.
- **Ile114Asn (Watson 2026, not in cohort):** α4(I114N)β3δ in HEK293T showed *"similar GABA-sensitivity to wild-type"* (EC50 4.3→2.4 µM, NS) but **~50% reduced peak current** (KS p=0.033), interpreted as *"impairs assembly or trafficking to reduce expression of channels in the plasma membrane"* — i.e., a **loss/reduced-expression** mechanism for this ECD variant.

Gene2Phenotype codes the mechanism as **"undetermined non-loss-of-function"** with variant consequence "altered gene product structure" (SO:0002318) — an explicit acknowledgment that the molecular mechanism is not settled.

**Modifier genes / epigenetics / chromosomal abnormalities.** No modifier genes identified. *GABRA4* transcription is seizure-inducibly upregulated via **Egr3** binding its promoter (Roberts 2005, PMID 16091474, verbatim: *"Egr3 knockout mice display approximately 50% less GABRA4 mRNAs in the hippocampus"*) — relevant to acquired/reactive α4 expression rather than to germline disease epigenetics. CNVs in two patients (P3 2q13 dup, maternally inherited; P4 Xq25-26.1 dup, maternally inherited) were judged **non-contributory**. No disease-specific methylation signature (episignature) is reported.

---

## 5. Environmental Information

**Not applicable.** No environmental, lifestyle, occupational, or infectious factors are implicated in this monogenic disorder. No CTD/TOXNET or exposure data are relevant. (The only "environmental" modifier in the broader α4 literature is pharmacologic/physiologic induction of α4 expression by seizures and by neurosteroid withdrawal — see §6 — which is a downstream biology, not a disease cause.)

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain (initiating lesion → clinical manifestation)

1. A **de novo or post-zygotic missense variant** in *GABRA4* (most commonly in the TMD pore region, e.g., Thr300Ile/Asn, or TMD1 Pro266Leu) **leads to** an α4 subunit with altered channel kinetics. *(Demonstrated for Thr300Ile; inferred-from-MD for Thr300Asn and Pro266Leu.)*
2. The variant subunit assembles into **extrasynaptic α4βδ (and α4βγ) GABA-A receptors**, which normally mediate **tonic inhibition** in dentate gyrus and thalamus. *(α4 localization demonstrated: Chandra 2006, PMID 17005728; UniProt P48169.)*
3. The variant **results in a change-of-function of receptor gating** — for Thr300Ile, **accelerated macroscopic desensitization** (slow→fast-desensitizing kinetics) **and loss of neurosteroid (THDOC/allopregnanolone) potentiation**; Vogel 2022: *"a change of their kinetics from a slow- into a fast-desensitizing type can be expected to destabilize net tonic inhibition."* For Pro266Leu, MD predicts increased mobility consistent with **gain-of-function**. *(Demonstrated electrophysiologically for Thr300Ile; the gain-vs-loss direction across variants is unresolved.)*
4. Altered desensitization/potentiation **leads to** **destabilized tonic (extrasynaptic) inhibitory tone** in affected circuits. The loss of the endogenous seizure-protective neurosteroid brake is specifically invoked: Vogel 2022: *"This likely gets further escalated by the loss of neurosteroid sensitivity."* *(Inferred from in-vitro kinetics; no human brain-tissue confirmation — the degree of brain mosaicism is unknown.)*
5. Disrupted tonic inhibition **results in** **altered neuronal/network excitability** during development, **leading to** the clinical phenotype — developmental delay and epileptiform EEG consistently, and **focal/multifocal seizures** when circuit destabilization crosses the seizure threshold (branch point: only 2/4 patients had overt seizures). *(Inferred; the developmental-circuit consequences are explicitly stated as unpredictable — Sajan 2024: "it cannot be predicted how molecular gain or loss of function properties precisely impact the prenatal and postnatal circuitries.")*
6. A **parallel/branch mechanism** is plausible via **glial α4 expression**: Vogel 2022 notes *"GABRA4 is also expressed in astrocytes and microglia … Yet the role it plays in these cells is still widely unknown."* Sajan 2024 links this to the **MOGHE** (mild malformation of cortical development with oligodendroglial hyperplasia) histology in P3 and to *"the role of GABRA4 expression in the prenatal brain and in neuroglial precursor cells"* — raising, but not proving, a **neurodevelopmental/malformation arm** distinct from the channelopathy arm. *(Speculative; GABRA4 was not tested in resected brain tissue, and no SLC35A2 testing is reported — SLC35A2 brain mosaicism is the established MOGHE driver, Bonduelle 2021 PMID 33407896, so P3's MOGHE could be independent.)*

### Supporting detail by category
- **Molecular pathways:** GABAergic signaling (GO:0007214 gamma-aminobutyric acid signaling pathway; GO:0051932 synaptic transmission, GABAergic); chloride transmembrane transport (GO:1902476). Downstream, the *Gabra4*-knockout mouse implicates **upregulated NMDA-receptor signaling** as a convergent pathway (Fan 2020, PMID 32033586) — model-organism evidence.
- **Protein dysfunction / biochemistry:** ion-channel gating defect (GABA-A receptor activity, GO:0004890; GABA-A receptor complex, GO:1902711). Not aggregation/misfolding in the classic sense; the Ile114Asn ECD variant instead reduces **membrane expression/trafficking** (Watson 2026).
- **Cellular processes:** altered tonic inhibition in extrasynaptic compartments; no apoptosis/autophagy mechanism invoked.
- **Metabolic / immune:** not implicated.
- **Transcriptomics:** Fan 2020 *Gabra4*-KO hippocampal transcriptome → NMDAR-pathway dysregulation shared across autism/memory/epilepsy phenotypes (GEO data underlying PMID 32033586). Human epilepsy cortex shows **increased α4 expression** and reduced neurosteroid potentiation (Joshi 2020, PMID 32243088, verbatim: *"Expression of α4 subunits was increased in pediatric cortical epilepsy specimens"*) — a reactive/acquired parallel.
- **Advanced technologies:** MD simulation (Sajan 2024). No single-cell/spatial/CRISPR-screen data specific to this disorder.

**Upstream vs downstream:** the variant (upstream) → receptor kinetic change → tonic-inhibition destabilization → network excitability/developmental miswiring → clinical phenotype (downstream). **Cell types:** dentate gyrus granule cells (CL:2000089), hippocampal granule cells (CL:0001033), thalamic relay neurons (no exact CL term resolved — "thalamocortical relay neuron" returned no OLS match), oligodendrocytes (CL:0000128, via MOGHE), astrocytes/microglia (glial α4). **GO suggestions:** GO:0007214, GO:0051932, GO:1902476, GO:0004890, GO:1902711.

---

## 7. Anatomical Structures Affected

- **Organ/system:** Central nervous system (brain); body system = nervous system. Primary: cerebral cortex (esp. **frontal**, UBERON:0001870 frontal cortex), hippocampal formation, thalamus. Secondary: none outside CNS.
- **Localization (UBERON):** **dentate gyrus of hippocampal formation (UBERON:0001885)** and **thalamus** — the two regions of highest α4 expression and α4-mediated tonic inhibition (Chandra 2006; Sajan 2024 Introduction: highest expression *"in the dentate gyrus and thalamus"*). For "thalamus," OLS4 exact search returned only broader/subregion terms; closest usable IDs are **UBERON:0004703 (dorsal thalamus)** or **UBERON:0001897 (dorsal plus ventral thalamus)** — flagged as an imperfect ontology mapping. Ventral posterior nucleus = UBERON:0002596. Seizure onset zones were **frontal** (P1 right frontal; P3 right frontal lesion/MOGHE).
- **Tissue/cell level (CL):** neurons — dentate granule cells (CL:2000089), thalamic relay neurons (no exact CL); glia — oligodendrocytes (CL:0000128, MOGHE), astrocytes, microglia.
- **Subcellular (GO Cellular Component):** plasma/postsynaptic and **extrasynaptic cell membrane** (GABA-A receptor complex, GO:1902711; UniProt: "Cell membrane, multi-pass membrane protein … postsynaptic cell membrane"). The receptor's functional site is the **integral membrane chloride channel**.
- **Lateralization:** variable/asymmetric epileptogenic foci (right frontal in P1 and P3); the underlying receptor defect is diffuse/bilateral.

---

## 8. Temporal Development

- **Onset:** **pediatric**, typically with developmental delay recognized in infancy/toddlerhood (e.g., P1 speech delay from 2 y; P3 hypotonia from early infancy). **Seizure onset ranges from infancy (P3, 6–7 mo) to early childhood (P1, 3.5 y).** Pattern is insidious for delay, and acute/clustering for seizures (P1 had sleep-related clusters "several episodes per hour").
- **Progression:** generally **static encephalopathy** with respect to development, except **P3 showed regression** (milestones lost between 6 and 20 months) in the context of multifocal drug-resistant epilepsy. Seizure course ranged from **pharmacoresponsive** (P1 eventually 2 years seizure-free, later relapse) to **drug-resistant requiring epilepsy surgery** (P3: lesion resection at 2.5 y + corpus callosotomy).
- **Disease course/duration:** chronic, lifelong. No natural-history study exists (n=4). No defined staging.
- **Critical period / windows:** the developmental timing of (mosaic) variant action is emphasized as determining phenotype, but intervention windows are undefined. Seizure-protective neurosteroid loss is a mechanistically implicated vulnerability.

---

## 9. Inheritance and Population

**Epidemiology.** **Unknown — ultra-rare.** Four patients published worldwide (plus 1–2 additional single reports in 2026). No prevalence or incidence estimate exists; no Orphanet epidemiologic class. (Source class: case reports only.)

**Inheritance.** **Autosomal dominant, essentially all de novo (monoallelic).** Gene2Phenotype (G2P03766): allelic requirement *"monoallelic_autosomal,"* *"typically de novo."* All GenCC submitters assert AD. **Post-zygotic mosaicism is prominent** (2/4 demonstrably mosaic), with important genetic-counseling implications: a mosaic parent could in principle transmit, and mosaicism complicates variant detection (deep sequencing / tissue sampling of ectoderm may be needed).

**Penetrance / expressivity.** Cannot be estimated from n=4; expressivity is **highly variable** (borderline ID with no seizures → severe non-verbal ID with drug-resistant multifocal epilepsy). No anticipation (not a repeat disorder). No founder effect, consanguinity role, or carrier frequency applies (de novo dominant). 

**Gene–disease validity (important attribution point).** **ClinGen has NOT published a validity classification** — ClinGen KB verbatim: *"ClinGen has not yet published curations for GABRA4"*; the **Epilepsy GCEP lists GABRA4 status "Precuration."** GenCC submissions diverge: **PanelApp Australia "Strong" (neurodevelopmental disorder, MONDO:0100092); Gene2Phenotype "Moderate" (complex NDD, MONDO:0100038, 4 families/PMID 38565639); Ambry "Limited" and Illumina "Limited" (developmental & epileptic encephalopathy, MONDO:0100062).** So formal validity ranges from Limited to Strong depending on submitter, with no ClinGen arbitration yet — the disorder remains a **moderately-supported candidate**, not a definitively established gene-disease relationship. (Source class: structured gene-curation databases.)

**Population demographics.** Reported patients are of European ("white," German) and mixed European/Latino ancestry; too few to infer ethnic predilection or geographic clustering. **Sex:** published cohort is 2 female (P1, P2) : 2 male (P3, P4) — no sex bias discernible. No variant-specific geographic distribution.

---

## 10. Diagnostics

**Genetic testing is the definitive diagnostic modality.** 
- **Recommended approach:** trio **exome or genome sequencing** — this is how all four patients (and the index case, via trio ES) were diagnosed. This aligns with guideline-level recommendations for the presenting phenotypes: ACMG 2021 (Manickam, PMID 34211152, verbatim: *"We strongly recommend that ES/GS be considered as a first- or second-tier test for patients with CA/DD/ID"*) and NSGC 2023 for unexplained epilepsy (Smith, PMID 36281494, verbatim: *"Genetic testing is strongly recommended for all individuals with unexplained epilepsy, without limitation of age"*). (Source class: evidence-based guidelines.)
- **Critical technical caveat — mosaicism:** because ~50% of reported variants are post-zygotic (VAF as low as ~9–17%), **standard-depth sequencing and Sanger can miss them**; high-depth sequencing and **testing of a second tissue (e.g., buccal/oral mucosa)** were used to confirm Thr300Ile and Thr300Asn. Trio analysis and careful read-depth inspection (IGV) are important.
- **Gene panels:** GABRA4 appears on epilepsy/NDD panels (PanelApp lists it), but given VUS-heavy ClinVar and candidate-level validity, panel inclusion varies. **CMA** detected incidental non-causative CNVs; **karyotype/FISH/mtDNA/repeat-expansion testing are not indicated.**
- **Variant interpretation:** most GABRA4 missense are **VUS**; only Thr300Ile is **P/LP** in ClinVar. Functional assays (TEVC/patch-clamp for desensitization and neurosteroid potentiation) and MD are research-level supporting evidence, not clinical tests.

**Phenotypic workup (supportive, not diagnostic):**
- **EEG:** focal/multifocal epileptiform discharges (frontal/fronto-centro-temporal); may be abnormal even without clinical seizures (P2 had discharges but no seizures). LOINC/electrophysiology.
- **Brain MRI:** may be normal (P1, P4) or show **delayed myelination/white-matter changes (P2)** or **FCD-like lesion that proves to be MOGHE on histology (P3)**.
- **Metabolic/CSF/autoimmune workup:** performed in P1 and **non-contributory** (Vogel: *"did not reveal a specific etiology"*) — i.e., used to exclude differentials.
- **Biopsy/histopathology:** only in surgical epilepsy (P3 → **MOGHE**: clusters of increased oligodendroglial density, patchy hypomyelination, heterotopic white-matter neurons — Bonduelle 2021, PMID 33407896). This should prompt **brain-tissue SLC35A2 testing**, which is the established MOGHE driver and a key differential/co-factor (not reported done in P3).

**Differential diagnosis:** other GABA-A receptor subunit disorders (GABRA1, GABRB1/2/3, GABRG2, GABRD — all cause overlapping DD/epilepsy/DEE with gain- or loss-of-function spectra); other genetic DEE/NDD genes; SLC35A2-related MOGHE; structural/malformation epilepsies. No biomarker or imaging finding is specific; **molecular confirmation distinguishes it.**

**Screening:** No newborn/population/carrier screening (de novo dominant, ultra-rare). Cascade testing is generally not applicable except to assess parental mosaicism for recurrence counseling.

---

## 11. Outcome / Prognosis

- **Survival/mortality:** No deaths reported; no survival or mortality data (n=4). No evidence of reduced life expectancy, though SUDEP risk is a general consideration in any drug-resistant epilepsy (not specifically studied here).
- **Morbidity/function:** Dominated by **neurodevelopmental disability** (intellectual disability borderline→severe; ASD/ADHD) and, in the subset with epilepsy, **seizure burden and treatment complications**. Worst reported outcome (P3): non-verbal, globally delayed, feeding-dependent, after drug-resistant multifocal epilepsy and two neurosurgeries. Milder end (P1): kindergarten with special education, extended seizure-free interval.
- **Disease course/complications:** drug-resistant epilepsy, epilepsy surgery (lesionectomy, corpus callosotomy), behavioral dysregulation requiring residential care (P4).
- **Prognostic factors (hypothesis-level):** a tentative **genotype–phenotype signal** — Sajan 2024 note the **TMD variants (P1,P2,P3) carried the epileptic/epileptiform features**, whereas the **ECD variant (P4) had no epilepsy and uncertain causality**; and the two **mosaic** patients (P1, P3) sit at opposite severity extremes, so VAF alone does not predict severity. **No statistical correlation** was tested; treat as a lead, not an established prognostic rule.
- **QoL/prognostic biomarkers:** none validated.

---

## 12. Treatment

**No disease-specific or approved therapy exists; management is symptomatic (antiseizure medication, developmental/behavioral support). There are no clinical trials — ClinicalTrials.gov returned zero studies for "GABRA4."**

**Antiseizure medications (reported, with responses):**
- **P1:** many ASMs tried — lacosamide, levetiracetam, phenobarbital, zonisamide, valproate, **brivaracetam (NCIT:C65270)**, **lamotrigine (NCIT:C38703)**; status-epilepticus-level care with midazolam infusion in ICU. Outcome: *"a significant reduction to one to two nocturnal seizures per night"* on brivaracetam; later **seizure-free for 2 years on ZNS+BRV+LTG** (then relapse). (CHEBI: brivaracetam CHEBI:133013; lamotrigine CHEBI:6367; GABA CHEBI:16865.)
- **P2:** sultiame + clobazam — *"did not show any benefit"* (but P2 had no overt seizures).
- **P3:** multiple ASMs without satisfactory control; **ketogenic diet (NCIT:C173168) worsened seizures and development** and was stopped; **right frontal lesionectomy** (MOGHE) then **corpus callosotomy**, which *"eventually reduced the seizure frequency."*
- **P4:** no ASMs (no seizures).

**Mechanism-informed / precision-therapy considerations (extrapolated, flagged as inference):** Because GABA-A receptor variants can be **gain- or loss-of-function**, and GABA-potentiating drugs can **worsen gain-of-function** channelopathies, the broader GABA-A literature urges caution with **vigabatrin (CHEBI:63638)**: in gain-of-function GABRB3, Absalom 2020 (PMID 33585817) found *"caution is required when prescribing vigabatrin"* and *"vigabatrin should be considered in patients with clear loss-of-function GABRB3 variants"*; serious vigabatrin side effects were also seen in gain-of-function GABRB1 carriers (Millevert 2026, PMID 40472023). **Because GABRA4 Thr300Ile has change/gain-of-function features and loss of neurosteroid potentiation, GABA-enhancing strategies may be double-edged — this is a reasonable mechanistic caution but has NOT been tested for GABRA4** (no GABRA4 pharmacologic-response data exist). Conversely, the **loss of neurosteroid (allopregnanolone) sensitivity** raises a theoretical question about neurosteroid-based therapy; untested in GABRA4.

**Advanced/experimental therapeutics (gene/cell/RNA/targeted/immuno):** none for this disorder.

**Supportive/rehabilitative (NCIT):** developmental and behavioral support — **physical therapy (NCIT:C15302), occupational therapy (NCIT:C121351), speech-language therapy (NCIT:C159273)**, and management of ADHD/ASD and insomnia. **Genetic counseling (NCIT:C15240)** including discussion of de novo status and parental mosaicism/recurrence. Epilepsy surgery (lesionectomy; **corpus callosotomy** — no exact NCIT term resolved) for drug-resistant focal/multifocal cases.

**Pharmacogenomics:** none specific.

---

## 13. Prevention

- **Primary prevention:** none possible (de novo dominant). 
- **Secondary prevention / early detection:** early trio exome/genome sequencing in children with unexplained DD/epilepsy/ASD (per ACMG 2021 and NSGC 2023 guidelines, §10) enables diagnosis and tailored management; early EEG can detect epileptiform abnormality even before overt seizures (as in P2).
- **Reproductive/genetic counseling:** For future pregnancies, recurrence risk is low but **not zero** owing to possible **parental germline/somatic mosaicism**; prenatal or preimplantation testing could be offered if a parental mosaic variant were documented. (NSGC/ACMG counseling frameworks.)
- **Immunization / public health / environmental / prophylaxis:** not applicable.

---

## 14. Other Species / Natural Disease

- **Orthologs (NCBI Gene / MGI / ZFIN):** Mouse **Gabra4 (Entrez 14397; MGI:95616)**, chr5, *"Orthologous to human GABRA4"*; zebrafish **gabra4 (ZFIN ZDB-GENE-050417-360)**, chr14, *"Orthologous to human GABRA4,"* expressed in CNS/neurons/otic vesicle. (NCBI Taxon: *Mus musculus* 10090; *Danio rerio* 7955; *Homo sapiens* 9606.)
- **Natural disease in other species:** None identified (no OMIA entry retrieved; this is a human-defined candidate disorder). No breed-specific (VBO) disease. No veterinary natural-disease counterpart reported.
- **Comparative biology / conservation:** α4-subunit function (extrasynaptic tonic inhibition in thalamus and dentate gyrus; neurosteroid sensitivity) is **conserved across mammals** (Chandra 2006; the Vogel study even used rat α4 subunits to supplement the poorly-expressing human α4). The disease mechanism (tonic-inhibition channelopathy) is therefore evolutionarily conserved at the pathway level.
- **Transmission / zoonosis:** not applicable.

---

## 15. Model Organisms

**Mouse — *Gabra4* knockout (the principal model; MGI:95616 lists ~15 alleles).**
- **Chandra 2006 (PMID 17005728):** global KO is *"viable, breed normally, and are superficially indistinguishable from WT mice,"* with *"a lack of tonic inhibition in dentate granule cells and thalamic relay neurons"* and insensitivity to the extrasynaptic agonist **gaboxadol** — establishing α4 as the molecular substrate of extrasynaptic tonic inhibition in these regions.
- **Seizure susceptibility (direction is important and consistent):** Chandra 2008 (PMID 18076749) — *"alpha 4 knockout mice were significantly more sensitive to pentylenetetrazol-induced seizures"* (baseline behaviors and ethanol responses normal). Sajan 2024's Introduction concurs: *"While Gabra4 knockout mice do not exhibit overt seizures, they are more susceptible to pentylenetetrazole induced seizures."* **Caveat / contradiction to resolve:** Fan 2020 (PMID 32033586) reports the **opposite** — their KO showed *"attenuated susceptibility to pentylenetrazol-induced seizures,"* an *"anti-epilepsy phenotype,"* plus **autism-like behavior** (increased self-grooming, loss of social novelty preference), **enhanced spatial memory**, and hippocampal transcriptomic **upregulation of NMDAR signaling**. The two groups' PTZ results diverge (likely strain/background/protocol differences) — I flag this as an unresolved discrepancy rather than smoothing it.
- **Model relevance/limitations:** A **constitutive KO models loss of α4**, whereas the human disorder is caused by **missense change/gain-of-function** variants — so the KO captures α4's role in tonic inhibition and seizure threshold but is **not a faithful genocopy** of the patient variants. No knock-in mouse carrying a patient variant (e.g., T300I) is reported. MGI notes *"Homozygous mutation of this gene does not appear to result in a phenotype"* for some alleles, and ties the gene to human autistic disorder (DOID:12849).

**Zebrafish:** *gabra4* is expressed in CSF-contacting neurons; loss/knockdown *"result[s] in increased swim velocity"* (mild hyperactivity) — Barnaby 2025 (PMID via microPublication 41416012). Developmental/behavioral model, not an epilepsy model.

**In vitro / heterologous systems:** HEK293 and *Xenopus* oocyte expression of α4β2/α4β3 ± δ for TEVC and patch-clamp (Vogel 2022; Watson 2026). Key limitation stated repeatedly: **human α4 subunits express poorly in heterologous systems** (Vogel: *"human α4-containing receptors express poorly … and are known to produce lower currents than their rat homologs"*), and heterologous receptors *"[do not reflect] native GABAARs"* (Sajan 2024) — a major constraint on functional interpretation. No patient iPSC/organoid or CRISPR-screen models are published.

**Model databases:** MGI (MGI:95616), ZFIN (ZDB-GENE-050417-360), Alliance of Genome Resources.

---

## Summary of evidence quality and key gaps

- **Strongest evidence:** 4 patients with (mostly) de novo *GABRA4* missense variants clustering in the receptor's TMD (PMID 35152403, 38565639); electrophysiologic change-of-function for Thr300Ile; Thr300Ile is **P/LP in ClinVar** and catalogued as OMIM 137141.0001.
- **Weakest/unsettled:** gene-disease validity is **Limited–Strong depending on submitter, with no ClinGen classification** (Epilepsy GCEP "Precuration"); mechanism is **"undetermined non-loss-of-function"** (Gene2Phenotype) with Thr300 variants predicted toward loss and Pro266Leu toward gain; Val212Ile causality is explicitly **uncertain**; most GABRA4 variants are VUS; no natural history, epidemiology, QoL, or trial data.
- **Could not retrieve this session (flagged):** full text of Ahring 2022 (functional GoF numbers; Wiley 403), Kuroda 2026 abstract (AJMG; 2026 ECD-variant case), OMIM/Orphanet phenotype pages, gnomAD constraint page.
- **Lump/split and attribution flags surfaced (not silently decided):** (1) MONDO name says "with seizures" but seizures are a minority feature; (2) four competing GenCC disease terms (MONDO:0100092 / :0100038 / :0100062 / and the MONDO:0700358 used here); (3) the long *GABRA4*-as-autism/epilepsy-**susceptibility**-locus literature (polygenic) must be kept separate from this monogenic candidate; (4) P3's MOGHE may reflect independent SLC35A2 brain mosaicism (untested) rather than GABRA4.

### Suggested ontology annotations (verified in OLS4 this session)
**MONDO:** 0700358 (disease); parent 0100500. **HGNC:** 4078. **HPO:** HP:0001263, HP:0000750, HP:0001249, HP:0001250, HP:0011185, HP:0011182, HP:0007018, HP:0000736, HP:0000729, HP:0000718, HP:0007359, HP:0007334, HP:0032794, HP:0010819, HP:0001252, HP:0008936, HP:0002072, HP:0002136, HP:0012448, HP:0032046, HP:0002376, HP:0100785, HP:0011098. **GO:** 0007214, 0051932, 1902476, 0004890, 1902711. **CL:** 2000089, 0001033, 0000128 (thalamic relay neuron — no exact CL term). **UBERON:** 0001885, 0001870, 0002596; thalamus imperfect (0004703 / 0001897). **CHEBI:** 16865 (GABA), 133013 (brivaracetam), 6367 (lamotrigine), 63638 (vigabatrin), 34910 (pentetrazol); allopregnanolone unresolved in CHEBI exact search. **NCIT:** C65270, C38703, C173168, C15240, C15302, C121351, C159273 (speech-language therapy); "corpus callosotomy" unresolved in NCIT.

### Principal references (PMID / DOI; source class)
- Vogel FD et al. *Epilepsia* 2022;63(4):e35–e41. PMID **35152403**, DOI 10.1111/epi.17188. *(Index case report + functional study; open access, read in full.)*
- Ahring PK et al. *Epilepsia* 2022;63(9):2439–2441. PMID **35781801**, DOI 10.1111/epi.17358. *(Commentary — GoF reinterpretation; full text not retrieved.)*
- Sajan SA, Gradisch R et al. *Eur J Hum Genet* 2024;32(8):912–919. PMID **38565639**, DOI 10.1038/s41431-024-01600-3. *(Cohort of 3 new + 1 prior patient + MD; read in full via PMC.)*
- Kuroda Y et al. *Am J Med Genet A* 2026;200(12):2808–2810. PMID **42469594**, DOI 10.1002/ajmg.a.70255. *(Additional ECD-variant case; abstract/full text not retrieved — lead only.)*
- Watson DA et al. *microPublication Biology* 2026. PMID **42359281**, DOI 10.17912/micropub.biology.002162. *(Ile114Asn functional study — gene-relevant, not in MONDO cohort.)*
- Chandra D et al. *PNAS* 2006;103(41):15230–5. PMID **17005728**. / Chandra D et al. *Alcohol Clin Exp Res* 2008;32(1):10–18. PMID **18076749**. *(KO extrasynaptic inhibition; ↑PTZ susceptibility.)*
- Fan C et al. *Mol Autism* 2020;11:13. PMID **32033586**. *(KO transcriptomics; autism-like behavior; reports ↓PTZ susceptibility — contradicts Chandra.)*
- Roberts DS et al. *PNAS* 2005;102(33):11894–9. PMID **16091474**; Joshi S et al. *Ann Clin Transl Neurol* 2020;7(4):527–42. PMID **32243088**. *(Reactive α4 regulation/expression in epilepsy.)*
- Ahring PK et al. (GABRD) *Brain* 2022;145(4):1299–1309. PMID **34633442**; Absalom NL et al. (GABRB3/vigabatrin) *Brain Commun* 2020. PMID **33585817**; Millevert C et al. (GABRB1) *Brain* 2026. PMID **40472023**. *(Comparator GABA-A subunit disorders; precision-treatment/vigabatrin caution.)*
- Manickam K et al. (ACMG ES/GS) *Genet Med* 2021. PMID **34211152**; Smith L et al. (NSGC epilepsy) *J Genet Couns* 2023. PMID **36281494**. *(Diagnostic/testing guidelines.)*
- Bonduelle T et al. (MOGHE/SLC35A2) *Acta Neuropathol Commun* 2021;9:3. PMID **33407896**. *(Differential for P3's histology.)*
- Databases: MONDO:0700358 (OLS4); HGNC:4078; ClinVar VCV002691736/2686038/3342750/3364428; Gene2Phenotype G2P03766; ClinGen KB (GABRA4, no curation; Epilepsy GCEP precuration); UniProt P48169; MGI:95616; ZFIN ZDB-GENE-050417-360.

Two sources I could not open (Ahring 2022 functional numbers; Kuroda 2026 details) are the main residual gaps; both are noted at each relevant point rather than filled from memory.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 28 |
| Resolved | 26 |
| Unresolved (possible confabulation) | 2 |
| Unverifiable | 0 |
| Quoted claims checked | 14 |
| Quoted claims found in source | 7 |
| Quoted claims **not** found in source | 7 |
| References weighed for topical relevance | 26 |
| On topic | 16 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1111/epi.17358` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1038/s41431-024-01600-3` (1 mention) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:38565639` *(abstract only)*: "particularly in the region of the gene that encodes amino acids 1-334"
  - Text part not found as substring: 'particularly in the region of the gene that encodes amino acids 1-334' (note: only abstract available for PMID:38565639, full text may contain this excerpt)
- `PMC:PMC11291759` *(abstract only)*: "particularly in the region of the gene that encodes amino acids 1-334"
  - Text part not found as substring: 'particularly in the region of the gene that encodes amino acids 1-334' (note: only abstract available for PMID:38565639, full text may contain this excerpt)
- `PMID:38565639` *(abstract only)*: "non-paternity cannot be completely ruled out"
  - closest text in source: "Nine out of 19 genes encoding GABAA receptor subunits have been linked to monogenic syndromes characterized by seizures and developmental disorders"
- `PMC:PMC11291759` *(abstract only)*: "non-paternity cannot be completely ruled out"
  - closest text in source: "Nine out of 19 genes encoding GABAA receptor subunits have been linked to monogenic syndromes characterized by seizures and developmental disorders"
- `PMID:35152403` *(abstract only)*: "Because no brain tissue was analyzed, the degree of mosaicism in epileptogenic brain areas remains unknown"
  - Text part not found as substring: 'Because no brain tissue was analyzed, the degree of mosaicism in epileptogenic brain areas remains unknown' (note: only abstract available for PMID:35152403, full text may contain this excerpt)
- `PMID:35152403` *(abstract only)*: "is still widely unknown"
  - Text part not found as substring: 'is still widely unknown' (note: only abstract available for PMID:35152403, full text may contain this excerpt)
- `PMID:35152403` *(abstract only)*: "intolerant towards variation"
  - Text part not found as substring: 'intolerant towards variation' (note: only abstract available for PMID:35152403, full text may contain this excerpt)