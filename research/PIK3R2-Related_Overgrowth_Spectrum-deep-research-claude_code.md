---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-14T16:51:26.252241'
end_time: '2026-12-14T16:59:31.329496'
duration_seconds: 485.08
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: PIK3R2-Related Overgrowth Spectrum
  mondo_id: MONDO:1040004
  category: Genetic
  causal_genes: PIK3R2
  omim_id: not recorded
  synonyms: PIK3R2-related megalencephaly; PIK3R2-related megalencephaly syndrome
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
  - claude-opus-5-5
  web_search_requests: 3
  num_turns: 14
  total_cost_usd: 1.140048425
  session_id: 27c6d5e0-a228-4f74-bbc3-847f80191387
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 115
  retrieval_calls: 113
  assistant_text_blocks: 4
citation_count: 4
reference_validation:
  total_references: 12
  verified: 11
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.083
  quotes_checked: 23
  quotes_valid: 23
  relevance_assessed: 11
  on_topic: 9
  unresolved_references:
  - PMID:41982962
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 52
  verified: 49
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 30
  labels_matching: 29
  labels_variant: 1
  not_configured: 2
  not_configured_terms:
  - PUB_YEAR:2016
  - GARD:0027114
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** PIK3R2-Related Overgrowth Spectrum
- **MONDO ID:** MONDO:1040004 (if available)
- **Causal gene(s):** PIK3R2
- **OMIM:** not recorded
- **Synonyms:** PIK3R2-related megalencephaly; PIK3R2-related megalencephaly syndrome
- **Category:** Genetic

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **PIK3R2-Related Overgrowth Spectrum** covering all of the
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


## Ontology terms

Where a concept you discuss belongs to one of these ontologies, give its term as a CURIE followed by the term's label in brackets, in the form `PREFIX:ID (term label)`: MONDO, HP, GO, CL, UBERON, CHEBI, NCIT, NCBITaxon, HGNC. Put only the term's own label in the brackets, and any comment outside them. Use no other ontologies for this. Give only identifiers you have looked up, not ones recalled from memory, and leave a concept without a term rather than guess one.

## Output

Status: MONDO and HGNC identifiers are confirmed. PubMed, PMC and GeneReviews pages are behind bot checks, so I'm now pulling abstracts through the Europe PMC and NCBI E-utilities APIs.

I've started a background lookup that pulls short exact quotes from the key PIK3R2 papers. While it runs, I'm looking up the ontology terms.

**Europe PMC results: 8 PMIDs, plus searches (a) to (c)**

Every quote below is copied from Europe PMC JSON abstracts (sources are non-preapproved, so quotes are kept under 125 characters). Where an abstract says nothing about a requested item, I say so. Two PMIDs (41982962, 43115202) timed out on the first try and succeeded on one retry.

## The 8 PMIDs

**22729224**: Rivière JB; Nature genetics (Nat Genet); 2012. "De novo germline and postzygotic mutations in AKT3, PIK3R2 and PIK3CA cause a spectrum of related megalencephaly syndromes."
- Variant: the abstract does not name the PIK3R2 residue. "1 recurrent mutation in PIK3R2 in 11 unrelated families with MPPH"
- Cohort: "We performed exome sequencing in 3 families with MCAP or MPPH"
- Germline/mosaic: "We identified de novo germline or postzygotic mutations in three core components"; "combined with postzygotic mosaicism"
- Phenotype/mechanism: "are sporadic overgrowth disorders associated with markedly enlarged brain size"; "Our data highlight the central role of PI3K-AKT signaling in vascular, limb and brain development"

**26860062**: Terrone G; European journal of human genetics (Eur J Hum Genet); 2016. "De novo PIK3R2 variant causes polymicrogyria, corpus callosum hyperplasia and focal cortical dysplasia."
- Variant: "Whole-exome sequencing revealed a yet unreported de novo variant in the PIK3R2 gene"; "the patient described herein exhibits the c.1669G>C (p.(D557H)) variant"
- Prior variants: "affecting the SH2 domain of the PIK3R2 protein have been reported in MPPH and BPP syndromes"
- Cohort/phenotype: n=1 case. "We report an 8-year-old boy with a complex cerebral malformation, intellectual disability, and complex partial seizures"
- Germline/mosaic: only "de novo" is stated. No mosaicism statement.

**32856318**: Shi X; Annals of neurology (Ann Neurol); 2020. "PIK3R2/Pik3r2 Activating Mutations Result in Brain Overgrowth and EEG Changes."
- Design: mouse knock-in study. No human cohort count in the abstract. "knock-in mouse model for the most common human PIK3R2 mutation, p.G373R (p.G367R in mice)"
- Mechanism: "The PI3K-AKT pathway was hyperactivated in these mice"; "confirming the p.G367R mutation is an activating mutation in vivo"; "We found cell size to be increased but not cell numbers."
- EEG: "electroencephalogram (EEG) recordings from mutant mice showed background slowing and rare seizures"
- Germline/mosaic status in humans: not stated.

**42978020**: Digkas E; Orphanet journal of rare diseases (Orphanet J Rare Dis); 2026. "PIK3R2-related megalencephaly syndrome: expanded phenotypic spectrum associated with craniosynostosis."
- Cohort: n=1. "We describe a 7-year-old girl with developmental delay, epilepsy, and structural brain anomalies"
- Variant: "A heterozygous de novo PIK3R2 c.1117G > A (p.Gly373Arg) variant was identified and classified as pathogenic"
- Phenotype: "The patient exhibited congenital megalencephaly, bilateral perisylvian and parietotemporal polymicrogyria, and hypotonia"; "She lacked polydactyly but presented with complex bicoronal and sagittal craniosynostosis"
- Mosaicism: not stated.

**43115202**: Wang C; Frontiers in medicine (Front Med, Lausanne); 2026. "Prenatal diagnosis of PIK3R2-related MPPH syndrome presenting with fetal megalencephaly and ventriculomegaly: a case report."
- Cohort: n=1 fetus. Pregnancy terminated.
- Variant/germline: "identified a heterozygous PIK3R2 c.1117G > A (p.Gly373Arg) variant that was absent from parental samples"
- Phenotype: "showed macrocephaly (head circumference, +3.97 standard deviations (SD))"; "No polydactyly or definite polymicrogyria was identified on the available prenatal imaging"
- Mechanism: "The recurrent PIK3R2 p.Gly373Arg variant has been associated with a gain-of-function mechanism"

**41982962**: Liu Y; Translational pediatrics (Transl Pediatr); 2026. "Megalencephaly-polymicrogyria-polydactyly-hydrocephalus (MPPH) syndrome with aplasia cutis congenita due to PIK3R2 mutations: case report."
- Cohort: n=1. "We describe a full-term female infant with macrocephaly"
- Variant: "Genetic testing identified a heterozygous c.1117G>A (p.G373R) mutation in PIK3R2 and confirmed it to be MPPH syndrome"
- Phenotype: "Neuroimaging revealed bilateral perisylvian polymicrogyria"; "a well-demarcated area of ACC was observed on the anterior neck"; "The patient was also found to have a patent ductus arteriosus (PDA)"
- Mosaicism/germline: not stated.

**40851311**: Kittock CM; HGG advances (HGG Adv); 2025. "Modeling MPPH syndrome in vivo using Breasi-CRISPR."
- Design: in vivo mouse electroporation model. The abstract names neither PIK3R2 nor any patient variant. "Here, we use Breasi-CRISPR to model megalencephaly postaxial polydactyly polymicrogyria hydrocephalus (MPPH) syndrome."
- Phenotype/mechanism: "increased cyclin D2 protein abundance and an increase in neural progenitor proliferation"
- Conclusion: "Breasi-CRISPR can efficiently model MPPH syndrome"

**35997716**: Lai A; Genetics in medicine (Genet Med); 2022. "The ClinGen Brain Malformation Variant Curation Expert Panel: Rules for somatic variants in AKT3, MTOR, PIK3CA, and PIK3R2."
- Design: variant-classification rules, not a patient cohort. No PIK3R2 case counts.
- Mosaicism: "Postzygotic (somatic) variants in the mTOR pathway genes cause a spectrum of distinct developmental abnormalities"; "using variant allele fraction differences as evidence that somatic mutagenesis occurred as a proxy for de novo variation"
- Scope: "We selected the genes AKT3, MTOR, PIK3CA, and PIK3R2 as the first set of genes"

## Searches

**(a) PIK3R2 AND perisylvian AND Mirzaa (32 hits)**
- The 2015 Lancet Neurology paper is not verified. Its PMID 26520804 appears only in a model-generated summary, and I could not read that part of the page verbatim. I have no verbatim quotes from it (no G373R counts, mosaicism, BPP-vs-MPPH, epilepsy or ID statements). The summary's claims (mosaic PIK3R2 in two children, 118 children screened, 20 PIK3R2 carriers) are unconfirmed.
- Closest verbatim substitute, PMID 27854409 (Mirzaa G, GeneReviews "MPPH Syndrome"). Its metadata shows a 1993 year despite a 2022 revision date, so the year is unclear.
  - "some have a somatic mosaic pathogenic variant (most commonly reported in PIK3R2 or AKT3)"
  - "somatic mosaic pathogenic variants in PIK3R2 and AKT3 have been reported in a few affected individuals"
  - "Presumed parental germline mosaicism has been suggested in three families."
  - "epilepsy (50%), and mild-to-severe intellectual disability (100%)" (bilateral perisylvian polymicrogyria; ID and epilepsy)

**(b) Mirzaa AND (MPPH OR megalencephaly) AND "Lancet Neurol" AND PUB_YEAR:2016**
- Zero hits. No PMID or quotes. I did not guess an alternative query. I can run a broader one if you give me a title fragment.

**(c) PIK3R2 AND (endometrial OR oncogenic) AND Cheung (33 hits)**
- The 2011 Cancer Discovery paper is not verified. Its PMID 21984976 appears only in a summary, not in verbatim text, and I found no verbatim abstract for it. The summary's title is "High frequency of PIK3R1 and PIK3R2 mutations in endometrial cancer elucidates a novel mechanism for regulation of PTEN protein stability." Treat this as unconfirmed.
- The nearest verbatim PIK3R2 oncogenic source is PMID 32385243 (Rao L, Cheung LWT; Nature communications; 2020). It concerns amplification, not mutation. "PIK3R2 encodes the p85β regulatory subunit of phosphatidylinositol 3-kinase and is frequently amplified in cancers"
- No verbatim quote on PIK3R2 mutations being activating or oncogenic in endometrial cancer was available.

## URLs read
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:<PMID>%20AND%20SRC:MED&resultType=core&format=json for 22729224, 26860062, 32856318, 42978020, 40851311, 35997716, plus retries for 41982962 and 43115202
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=PIK3R2%20AND%20perisylvian%20AND%20Mirzaa&resultType=core&format=json (first page, plus continuation at offset 139853)
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=Mirzaa%20AND%20(MPPH%20OR%20megalencephaly)%20AND%20%22Lancet%20Neurol%22%20AND%20PUB_YEAR:2016&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=PIK3R2%20AND%20(endometrial%20OR%20oncogenic)%20AND%20Cheung&resultType=core&format=json (first page, plus continuation at offset 139834)

# PIK3R2-Related Overgrowth Spectrum (MONDO:1040004): research report

**How I read the request.** The target is MONDO:1040004 (PIK3R2-related overgrowth spectrum). The causal gene is **PIK3R2** (HGNC:8980), which encodes p85β, a class IA PI3K regulatory subunit. All the clinical literature I found on PIK3R2 in development describes a brain-predominant condition: megalencephaly, polymicrogyria and MPPH. I found no reports of PIK3R2 variants causing segmental body overgrowth like PROS. "Overgrowth" here therefore means brain overgrowth.

**What I could and could not access.** PubMed, PMC, GeneReviews full text, OMIM and Orphanet pages all returned bot checks or HTTP 403. All abstract quotes below come from the Europe PMC REST API. The quoting tool limited each quote to 125 characters or less, so some quotes are sentence fragments; each is exact. Identifiers come from OLS4 (MONDO, HP, GO, CL, UBERON, NCIT, NCBITaxon), HGNC REST, and NCBI MedGen. Sections I could not support are marked as gaps.

---

## 1. Disease information

**Overview.** MONDO defines MONDO:1040004 (PIK3R2-related overgrowth spectrum) as "Any overgrowth syndrome resulting from pathogenic gain-of-function variants in the PIK3R2 gene. The variants can be germline or somatic." (OLS4 MONDO record, created 2024-07-03).
- MONDO cites PMIDs 22729224, 26860062, 27854409 and 32856318 for this definition.
- Its parent term is MONDO:0019716 (overgrowth syndrome).

**Identifiers**

| Resource | ID | Source / note |
|---|---|---|
| MONDO (spectrum) | MONDO:1040004 (PIK3R2-related overgrowth spectrum) | OLS4 |
| MONDO (germline MPPH subtype) | MONDO:0011313 (megalencephaly-polymicrogyria-polydactyly-hydrocephalus syndrome 1) | OLS4; definition: "...in which the cause of the disease is a mutation in the PIK3R2 gene" |
| GARD | GARD:0027114 | only xref on MONDO:1040004 |
| OMIM phenotype (MPPH1) | 603387 | via MedGen C4012727 cross-link; I could not read the OMIM page itself (403) |
| OMIM gene | 603157 (PIK3R2) | HGNC record |
| Orphanet | not verified | the orpha.net page was blocked |
| ICD-10/11, MeSH | not retrieved | no disease-specific code found |

**Synonyms**
- MONDO:1040004 has one related synonym: "overgrowth syndrome and/or cerebral malformations due to abnormalities in MTOR pathway genes". That label belongs to a separate, broader term, MONDO:0100283.
- MONDO:0011313 has these synonyms: "MPPH1" and "PIK3R2 megalencephaly-polymicrogyria-postaxial polydactyly-hydrocephalus syndrome".
- The template also lists "PIK3R2-related megalencephaly (syndrome)". That name is used in the literature (e.g., Digkas 2026, PMID 42978020) but is not a MONDO synonym.

**Lump/split question (flagged, not resolved).**
- MONDO:1040004 explicitly covers both germline and somatic variants.
- MONDO:0011313 (MPPH1) is a germline-defined MPPH subtype.
- Two groups fall outside MPPH1:
  - Patients with bilateral perisylvian polymicrogyria (BPP) only and normocephaly (Mirzaa 2015, PMID 26520804).
  - Patients with mosaic variants.
- These sit more naturally under MONDO:1040004.
- A curator should decide whether MPPH1 is placed as a child of the spectrum or kept as a sibling. MONDO currently shows MPPH1 is not a subclass of 1040004; I checked parents for 1040004 only.

**Data provenance.** The data are disease-level: case series, case reports, a GeneReviews chapter and a mouse model. No EHR or registry data were found.

---

## 2. Etiology

**Causal factor.** Heterozygous gain-of-function missense variants in PIK3R2, either germline (usually de novo) or postzygotic mosaic.
- Rivière 2012 (Nat Genet, PMID 22729224; human cohort, primary literature): "We identified de novo germline or postzygotic mutations in three core components" of the PI3K-AKT pathway, including "1 recurrent mutation in PIK3R2 in 11 unrelated families with MPPH".
- Mirzaa 2015 (Lancet Neurol, PMID 26520804; human cohort): "Mutations were constitutional in 12 patients and mosaic in eight patients."

**Genetic risk factors.** The only established risk factor is the causal variant. I found no modifier genes or susceptibility loci.

**Environmental, protective and gene–environment factors.** None reported. This is not applicable for a de novo developmental disorder, and I found no literature on these.

---

## 3. Phenotypes

Frequencies from GeneReviews (Mirzaa, PMID 27854409; guideline/expert review) apply to **MPPH syndrome across all genes** (AKT3, CCND2, PIK3R2). They are not PIK3R2-specific; I could not retrieve per-gene breakdowns.

| Phenotype | HPO | Frequency / evidence | Onset / course |
|---|---|---|---|
| Megalencephaly | HP:0001355 (Megalencephaly) | Core feature: "megalencephaly (brain overgrowth) with the cortical malformation bilateral perisylvian polymicrogyria (BPP)" (PMID 27854409) | Congenital, often prenatal. Fetal "macrocephaly (head circumference, +3.97 standard deviations (SD))" (Wang 2026, PMID 43115202) |
| Macrocephaly | HP:0000256 (Macrocephaly) | Infant "with macrocephaly" (Liu 2026, PMID 41982962) | Congenital |
| Bilateral perisylvian polymicrogyria | HP:0032407 (Bilateral perisylvian polymicrogyria); parent HP:0002126 (Polymicrogyria) | Core. In Mirzaa 2015, 20 PIK3R2-positive children from a BPP cohort: "Seven of these 20 patients had BPP alone, and 13 had BPP in association with features of the" MPPH syndrome (fragment) | Congenital, static malformation |
| Hydrocephalus / ventriculomegaly | HP:0000238 (Hydrocephalus); HP:0002119 (Ventriculomegaly) | "nearly 50% of individuals have frank hydrocephalus" (PMID 27854409); fetal ventriculomegaly (PMID 43115202) | Prenatal or infancy; may progress |
| Postaxial polydactyly | HP:0100259 (Postaxial polydactyly) | "Postaxial hexadactyly occurs in 50% of individuals with MPPH syndrome" (PMID 27854409). Absent in some PIK3R2 cases: "She lacked polydactyly" (PMID 42978020) | Congenital |
| Seizures / epilepsy | HP:0001250 (Seizure) | In BPP: "epilepsy (50%)" (PMID 27854409); "complex partial seizures" (Terrone 2016, PMID 26860062) | Childhood |
| Intellectual disability / developmental delay | HP:0001249 (Intellectual disability); HP:0001263 (Global developmental delay) | "mild-to-severe intellectual disability (100%)" in BPP (PMID 27854409) | Infancy onward; lifelong |
| Oromotor dysfunction | HP:0007301 (Oromotor apraxia); HP:0200136 (Oral-pharyngeal dysphagia) | Listed as a BPP feature: "oromotor dysfunction, cognitive impairment, and epilepsy" (PMID 26520804) | Infancy onward |
| Hypotonia | HP:0001290 (Generalized hypotonia) | Case-level (PMID 42978020) | Infancy |
| Cerebellar tonsillar ectopia / Chiari I | HP:0002308 (Chiari malformation); HP:0007099 (Chiari type I malformation) | MRI surveillance recommended for "cerebellar tonsillar ectopia" (PMID 27854409); frequency not retrieved | May be acquired or progressive (inference from the surveillance recommendation) |
| Thick corpus callosum; focal cortical dysplasia | HP:0007074 (Thick corpus callosum); HP:0032046 (Focal cortical dysplasia) | Single case with p.D557H (PMID 26860062) | Congenital |
| Craniosynostosis | HP:0001363 (Craniosynostosis) | Single case, "complex bicoronal and sagittal craniosynostosis" (PMID 42978020) | Possible phenotype expansion |
| Aplasia cutis congenita | HP:0001057 (Aplasia cutis congenita) | Single case, anterior neck (PMID 41982962) | Possible phenotype expansion |

**Quality of life.** No QoL instrument data found.

---

## 4. Genetic and molecular information

**Gene (HGNC REST).**
- PIK3R2, HGNC:8980, "phosphoinositide-3-kinase regulatory subunit 2", at 19p13.11.
- Entrez 5296; Ensembl ENSG00000105647; UniProt O00459; MANE transcript NM_005027.4; OMIM 603157.

**Variants**

| Variant (NM_005027) | Domain | Origin | Source |
|---|---|---|---|
| c.1117G>A p.(Gly373Arg) | SH2 | Recurrent. "19 patients had the same mutation (Gly373Arg)" (PMID 26520804). De novo, "absent from parental samples" (PMID 43115202). Classified "pathogenic" (PMID 42978020) | Human |
| p.(Lys376Glu) | SH2 | "one had a nearby missense mutation (Lys376Glu)" (PMID 26520804) | Human |
| c.1669G>C p.(Asp557His) | — | "yet unreported de novo variant" (PMID 26860062) | Human, single case |
| c.1202T>C p.(L401P) | SH2 | Mentioned in a web-search summary only; not verified against a primary abstract | Lead |

**Mosaicism.**
- Mosaic levels were "equivalent to 5-73% of cells analysed" (PMID 26520804).
- ClinGen has published somatic-variant rules for PIK3R2, "using variant allele fraction differences as evidence that somatic mutagenesis occurred as a proxy for de novo variation" (Lai 2022, Genet Med, PMID 35997716; guideline).

**ClinGen gene–disease validity.** I could not determine whether one exists; the ClinGen pages rendered without data.

**Functional class.** Gain of function, shown in the knock-in mouse: "confirming the p.G367R mutation is an activating mutation in vivo" (Shi 2020, PMID 32856318).

**Cancer context (separate somatic entity).** In tumors, PIK3R2 acts as a cancer gene. Cheung 2011 (Cancer Discov, PMID 21984976) reports "PIK3R2 (p85β), not previously demonstrated to be a cancer gene, is also frequently mutated" in endometrial cancer, and "Multiple PIK3R1 and PIK3R2 mutations demonstrate gain of function". PIK3R2 is also "frequently amplified in cancers" (Rao 2020, PMID 32385243).
- These are somatic tumor findings, kept separate here from the germline disorder.
- I found no evidence of increased tumor risk in people with PIK3R2-related megalencephaly.

**Population frequency, epigenetics, structural variants.** gnomAD was not queried. No epigenetic or chromosomal data found.

---

## 5. Environmental information
Not applicable. No environmental, lifestyle or infectious contributors reported.

---

## 6. Mechanism / pathophysiology

**Causal chain**
1. A heterozygous activating missense variant in PIK3R2 (most often p.Gly373Arg in the SH2 domain), germline or postzygotic (PMIDs 26520804, 22729224), leads to:
2. reduced inhibitory restraint of p85β on the class IA PI3K catalytic subunit. This step is **inferred** from SH2-domain location and the GoF data; I did not retrieve direct structural or biochemical evidence. It results in:
3. hyperactivation of PI3K–AKT signaling. In the mouse: "The PI3K-AKT pathway was hyperactivated in these mice" (PMID 32856318). Mechanism (Rivière 2012): "Our data highlight the central role of PI3K-AKT signaling in vascular, limb and brain development". Downstream mTOR involvement is **inferred** from pathway grouping (ClinGen groups AKT3/MTOR/PIK3CA/PIK3R2, PMID 35997716). This leads to:
4. increased cell growth in the developing cortex. "We found cell size to be increased but not cell numbers" (mouse, PMID 32856318). In a related Breasi-CRISPR MPPH model, the abstract reports "an increase in neural progenitor proliferation" (PMID 40851311), but that abstract does not name PIK3R2. This results in:
5. brain overgrowth (megalencephaly) and disordered cortical development. The mouse shows mild lamination defects (paraphrased from the abstract, PMID 32856318). Linking this to polymicrogyria in humans is **inferred**: mice are lissencephalic and do not model polymicrogyria. The pathway branches into:
   - 5a. cortical malformation (BPP), which leads to epilepsy, intellectual disability and oromotor dysfunction;
   - 5b. ventricular enlargement and hydrocephalus, with possible cerebellar tonsillar ectopia (mechanism not established);
   - 5c. limb patterning effect, which leads to postaxial polydactyly (mechanism not studied for PIK3R2).
6. Network dysfunction: mutant mice "showed background slowing and rare seizures" on EEG (PMID 32856318). This parallels the epilepsy seen in patients.

**Ontology terms**
- GO:0043491 (phosphatidylinositol 3-kinase/protein kinase B signal transduction)
- GO:0005943 (phosphatidylinositol 3-kinase complex, class IA)
- GO:0036312 (phosphatidylinositol 3-kinase regulatory subunit binding)
- GO:0031929 (TOR signaling); the mTOR link is inferred
- GO:0008361 (regulation of cell size)
- GO:0030307 (positive regulation of cell growth)
- GO:0021987 (cerebral cortex development)
- GO:0001764 (neuron migration); lamination link inferred
- CL:0011020 (neural progenitor cell)
- CL:0000681 (radial glial cell)
- CL:0010012 (cerebral cortex neuron)
- CL:0000540 (neuron)

**Omics, single-cell and CRISPR screen data.** None found for PIK3R2.

---

## 7. Anatomical structures

| Level | Structures |
|---|---|
| Primary | UBERON:0000955 (brain); UBERON:0000956 (cerebral cortex), with a perisylvian predominance around UBERON:0002721 (lateral sulcus) |
| Secondary | UBERON:0002285 (telencephalic ventricle), for hydrocephalus/ventriculomegaly; UBERON:0002037 (cerebellum), for tonsillar ectopia |
| Limb | UBERON:0002470 (autopod region), for postaxial polydactyly |
| Laterality | Bilateral, per the definition of BPP. Asymmetry in mosaic cases was not reported in the abstracts I retrieved |
| Subcellular | The PI3K complex acts at the plasma membrane and in the cytosol (GO:0005943 above). There is no disease-specific subcellular data |

---

## 8. Temporal development
- **Onset:** congenital or prenatal. Megalencephaly and ventriculomegaly have been detected on fetal imaging (PMID 43115202). Notably, "No polydactyly or definite polymicrogyria was identified on the available prenatal imaging" (PMID 43115202).
- **Course:** the cortical malformation is static. Hydrocephalus and tonsillar ectopia may need intervention or surveillance, based on the recommendations in PMID 27854409. Epilepsy emerges in childhood.
- **Natural history:** no longitudinal natural-history data found.
- **Critical periods:** early neurosurgical management of hydrocephalus ("Hydrocephalus warrants early neurosurgical intervention", PMID 27854409).

---

## 9. Inheritance and population
- **Inheritance:** autosomal dominant. Most cases are de novo (PMIDs 22729224, 43115202).
  - Recurrence: "Each child of an individual with a germline AKT3, CCND2, or PIK3R2 pathogenic variant has a 50% chance" of inheriting it (PMID 27854409).
  - Germline mosaicism: "Presumed parental germline mosaicism has been suggested in three families" (PMID 27854409, MPPH overall; gene not specified in the abstract).
  - Somatic mosaicism: 8 of 20 patients in Mirzaa 2015 (PMID 26520804).
- **Penetrance and expressivity:** expressivity is variable, ranging from BPP alone with normal head size to full MPPH (PMID 26520804). Penetrance data were not found.
- **Prevalence, sex ratio, founder effects, geography:** no data found. Orphanet was not accessible.

---

## 10. Diagnostics
- **Imaging:**
  - Brain MRI for megalencephaly, polymicrogyria, ventriculomegaly and tonsillar ectopia (PMID 27854409).
  - Fetal ultrasound or MRI can detect megalencephaly and ventriculomegaly (PMID 43115202).
- **Genetic testing:**
  - Exome sequencing identified the reported variants (PMIDs 26860062, 22729224).
  - Because mosaic levels can be as low as 5% (PMID 26520804), deep or targeted sequencing should be considered when exome or panel testing on blood is negative. This is an inference from the VAF range. Mirzaa 2015 used targeted single-molecule molecular inversion probes (smMIPs, per its abstract).
  - ClinGen somatic-variant rules apply (PMID 35997716).
  - PIK3R2 is included on overgrowth gene panels (web-search finding; panel names not verified).
- **Differential diagnosis:** other MPPH genes (AKT3, CCND2; PMID 27854409) and PIK3CA-related megalencephaly-capillary malformation (MCAP; PMID 22729224). Distinguishing features were not retrieved in detail.
- **Biomarkers, labs, EEG:** EEG is used to evaluate seizures (standard practice). There are no disease-specific laboratory tests.

---

## 11. Outcome and prognosis
- I found no survival or mortality data.
- Morbidity is driven by intellectual disability (described as universal in BPP, PMID 27854409), epilepsy (around 50%) and hydrocephalus (around 50%).
- No prognostic biomarkers have been established. A genotype–phenotype correlation for mosaic versus constitutional variants was not retrievable from the abstracts.

---

## 12. Treatment
- **Neurosurgical:** early management of hydrocephalus (PMID 27854409). NCIT:C168483 (Ventriculoperitoneal Shunt Placement) is suggested; the GeneReviews abstract does not specifically name shunting.
- **Epilepsy:** "Follow up with a pediatric neurologist regularly to monitor and treat epilepsy" (PMID 27854409). Suggested term: NCIT:C264 (Anticonvulsant Agent).
- **Supportive care:** NCIT:C15302 (Physical Therapy) and NCIT:C15240 (Genetic Counseling). Speech/feeding therapy for oromotor dysfunction is an inference; no NCIT "Speech Therapy" term was found (nearest is NCIT:C159273, "Speech Language Therapy").
- **Targeted therapy:**
  - I found no clinical use or trials of PI3K/AKT/mTOR inhibitors specifically for PIK3R2-related disease.
  - NCIT:C1212 (Sirolimus) and NCIT:C94214 (Alpelisib) are listed only as pathway-rational **leads**; there is no supporting evidence for this disease.
  - I did not search ClinicalTrials.gov directly.

---

## 13. Prevention
- No primary prevention exists.
- Prenatal diagnosis is feasible: one fetus was diagnosed by trio testing and the pregnancy was terminated (PMID 43115202).
- Genetic counseling should cover the 50% risk to offspring of germline carriers, the lower but uncertain transmission risk for mosaic individuals, and the risk from parental germline mosaicism (PMID 27854409).
- Tertiary prevention: MRI surveillance for hydrocephalus and tonsillar ectopia, and seizure monitoring (PMID 27854409).
- No tumor surveillance recommendation was found.

---

## 14. Other species
I found no naturally occurring disease and did not query OMIA. The mouse ortholog Pik3r2 carries the equivalent residue, p.G367R (PMID 32856318), in NCBITaxon:10090 (Mus musculus). The mouse NCBI Gene ID was not retrieved.

---

## 15. Model organisms

| Model | Type | Recapitulation | Source |
|---|---|---|---|
| Pik3r2 p.G367R knock-in mouse (equivalent of human G373R) | Germline knock-in, NCBITaxon:10090 (Mus musculus) | Reproduces brain overgrowth (from larger cell size, not more cells), PI3K-AKT hyperactivation, mild lamination defects, EEG slowing and rare seizures. Polymicrogyria is not modeled (mice are lissencephalic; inferred limitation) | Shi 2020, PMID 32856318 |
| Breasi-CRISPR in vivo mouse model of MPPH | Somatic in utero editing | Shows "increased cyclin D2 protein abundance and an increase in neural progenitor proliferation". The abstract does not name PIK3R2, so its relevance to PIK3R2 is unverified | Kittock 2025, PMID 40851311 |

I did not query the MGI or IMPC allele catalogs.

---

## Key gaps
- No per-gene MPPH phenotype frequencies.
- OMIM, Orphanet, ClinGen validity and gnomAD were not accessed.
- No prevalence, survival, quality-of-life or treatment-trial data.
- p.L401P is unverified.
- The germline-versus-spectrum MONDO placement (MPPH1 vs MONDO:1040004) needs a curator decision.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 12 |
| Resolved | 11 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 23 |
| Quoted claims found in source | 23 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 11 |
| On topic | 9 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `PMID:41982962` (2 mentions) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 52 |
| Resolved | 49 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 30 |
| Terms named correctly | 29 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 1 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `MONDO:0011313` (3 mentions) - the report calls it "megalencephaly-polymicrogyria-polydactyly-hydrocephalus syndrome 1", "MPPH1"; MONDO calls it **megalencephaly-polymicrogyria-polydactyly-hydrocephalus syndrome 1**, and lists "MPPH1" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0011313` - called "megalencephaly-polymicrogyria-polydactyly-hydrocephalus syndrome 1", "MPPH1"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `PUB_YEAR:2016` (1 mention)
- `GARD:0027114` (1 mention), reported as "GARD"

49 of 52 terms resolved to a current term; the rest could not be looked up either way.