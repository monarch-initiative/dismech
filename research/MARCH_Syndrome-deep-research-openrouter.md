---
provider: openrouter
model: moonshotai/kimi-k3.1-pro
cached: false
start_time: '2026-12-15T13:35:12.055033'
end_time: '2026-12-15T13:37:52.046396'
duration_seconds: 159.99
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: MARCH Syndrome
  mondo_id: MONDO:0009359
  category: Mendelian
  causal_genes: CEP55
  omim_id: OMIM:236500
  synonyms: hydranencephaly with renal aplasia-dysplasia
provider_config:
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    blocked_domains: []
provider_job_id: gen-1797359712-DBzvMxfV0KZZGpgFNV7Q
run_metadata:
  web_search: true
  upstream_provider: Particle AI
  usage:
    prompt_tokens: 9671
    completion_tokens: 21605
    total_tokens: 31276
    cost: 0.172545391
    is_byok: false
    prompt_tokens_details:
      cached_tokens: 0
      cache_write_tokens: 0
      audio_tokens: 0
      video_tokens: 0
    cost_details:
      upstream_inference_cost: 0.165545391
      upstream_inference_prompt_cost: 0.013597426
      upstream_inference_completions_cost: 0.151947965
    completion_tokens_details:
      reasoning_tokens: 12631
      image_tokens: 0
      audio_tokens: 0
citation_count: 5
reference_validation:
  total_references: 1
  verified: 1
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 1
  on_topic: 1
  validator_version: 0.8.0
term_validation:
  total_terms: 3
  verified: 1
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 1
  not_configured: 2
  not_configured_terms:
  - ORPHA:500135
  - DO:0080327
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** MARCH Syndrome
- **MONDO ID:** MONDO:0009359 (if available)
- **Causal gene(s):** CEP55
- **OMIM:** OMIM:236500
- **Synonyms:** hydranencephaly with renal aplasia-dysplasia
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **MARCH Syndrome** covering all of the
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

# MARCH syndrome: disease-characteristics research report

**MARCH syndrome is an autosomal-recessive, perinatally lethal congenital disorder caused by biallelic pathogenic variants in _CEP55_**, the gene encoding centrosomal protein 55 kDa. Its core phenotype combines severe hydranencephaly, multinucleated neurons, cerebellar hypoplasia, renal dysplasia or agenesis, and oligohydramnios/anhydramnios. The relevant disease identifier is `MONDO:0009359 (multinucleated neurons-anhydramnios-renal dysplasia-cerebellar hypoplasia-hydranencephaly syndrome)`, corresponding to OMIM phenotype 236500; _CEP55_ is OMIM gene 610000 and is located at chromosome 10q23.33. MARCH should therefore not be confused with nonsyndromic hydranencephaly or with another similarly named disorder. [omim.org](https://omim.org/entry/236500)

**Evidence limitations.** The evidence base consists of aggregated rare-disease resources and a small number of published families, functional cell experiments, and zebrafish experiments—not electronic-health-record cohorts, population registries, clinical trials, or natural-history studies. Consequently, phenotype frequencies, penetrance, prevalence, and genotype–phenotype correlations remain poorly quantified.

**Ontology-identifier note.** Among the requested ontology identifiers, MONDO:0009359 was explicitly verified in the retrieved records. HPO, GO, CL, UBERON, NCIT, NCBITaxon, and numeric HGNC identifiers were not present in those records; mapping labels are suggested below without inventing identifiers. Where a PMID was not verifiable from the retrieved material, a stable PMCID, DOI, or source URL is cited instead.

---

## 1. Disease information

### Overview

MARCH is an acronym for **multinucleated neurons, anhydramnios, renal dysplasia, cerebellar hypoplasia, and hydranencephaly**. It is a lethal multiple-congenital-anomaly syndrome characterized by:

- Near-complete absence of the cerebral hemispheres, with replacement by fluid.
- Relative preservation of posterior-fossa structures compared with the cerebral hemispheres, although cerebellar hypoplasia is part of the syndrome.
- Multinucleated neurons in residual brain tissue.
- Renal dysplasia, hypoplasia, cysts, or agenesis, sometimes with absent ureters or bladder.
- Oligohydramnios or anhydramnios and associated Potter-sequence manifestations.
- Arthrogryposis and other limb, craniofacial, and neck anomalies.
- Death in utero or shortly after birth. [omim.org](https://omim.org/entry/236500)

The original description stated: “Hydranencephaly is a congenital anomaly leading to replacement of the cerebral hemispheres with a fluid-filled cyst,” and identified a homozygous nonsense variant in _CEP55_ segregating with MARCH in the index family. [pmc.ncbi.nlm.nih.gov](https://pmc.ncbi.nlm.nih.gov/articles/PMC5502313/)

### Key identifiers and names

| Resource | Identifier or name |
|---|---|
| MONDO | `MONDO:0009359 (multinucleated neurons-anhydramnios-renal dysplasia-cerebellar hypoplasia-hydranencephaly syndrome)` |
| OMIM phenotype | 236500 |
| Causal gene | _CEP55_; OMIM 610000; NCBI Gene 55165 |
| Orphanet | ORPHA:500135 |
| ICD-11 | LD20.Y, as cross-referenced by KEGG |
| ICD-10 | No disease-specific ICD-10 code was verified |
| MeSH | C565507 |
| SNOMED CT | 1169358003 |
| Disease Ontology | DO:0080327 |
| UMLS | C1856053 |
| KEGG Disease | H01937 |
| Full synonym | Multinucleated neurons-anhydramnios-renal dysplasia-cerebellar hypoplasia-hydranencephaly syndrome |
| Alternative name | Hydranencephaly with renal aplasia-dysplasia |

Sources: [omim.org](https://omim.org/entry/236500), [kegg.jp](https://www.kegg.jp/entry/H01937), and [rarediseaseatlas.org](https://www.rarediseaseatlas.org/disease/500135).

---

## 2. Etiology

### Primary causal factor

The established cause is **germline biallelic disruption of _CEP55_**, usually through homozygous variants and, in one Japanese family, compound-heterozygous missense variants. The original functional study concluded: “CEP55 loss of function mutations likely underlie MARCH, a novel multiple congenital anomaly syndrome.” [pmc.ncbi.nlm.nih.gov](https://pmc.ncbi.nlm.nih.gov/articles/PMC5502313/)

The evidence includes:

1. **Human genetic evidence:** rare biallelic variants segregating with disease in multiple unrelated families.
2. **Human cellular evidence:** the p.Ser425Ter protein failed to localize correctly to the midbody and produced abscission failure and multinucleated daughter cells in an experimental expression system.
3. **Rescue evidence:** full-length, but not truncated, human _CEP55_ messenger RNA rescued relevant zebrafish phenotypes.
4. **Independent replication:** additional homozygous truncating/founder variants and, subsequently, biallelic missense variants were reported. [omim.org](https://omim.org/entry/236500) [nature.com](https://www.nature.com/articles/s10038-024-01298-7)

### Risk factors

- **Family history:** when both parents are heterozygous carriers, each pregnancy has a 25% chance of an affected child, a 50% chance of an unaffected carrier, and a 25% chance of inheriting neither familial variant.
- **Consanguinity or a shared founder background:** these can increase the probability that both parents carry the same rare allele. Consanguinity was documented for the Amish family, and founder effects were reported for the Mennonite, Swedish, and Amish variants. Consanguinity itself is not the molecular cause. [omim.org](https://omim.org/entry/236500)
- **Parental carrier status:** this is the principal modifiable reproductive-risk variable through carrier testing and reproductive counseling.
- **Age, sex, lifestyle, occupation, and environmental exposures:** no association with MARCH has been established.

### Protective factors and gene–environment interactions

No protective _CEP55_ allele, modifier allele, diet, lifestyle measure, exposure, or gene–environment interaction has been demonstrated. Not carrying a pathogenic genotype is not a “protective factor” in the epidemiological sense. There is also no evidence that an environmental exposure converts a carrier into an affected individual.

---

## 3. Phenotypes

All core abnormalities arise **prenatally and are congenital**. The available publications do not provide sufficiently consistent denominators to calculate phenotype percentages. “Defining” below means part of the characteristic syndrome, not that the feature was proven present in every patient.

| Phenotype and type | Onset, severity, and course | Frequency evidence | Suggested HPO mapping label* |
|---|---|---|---|
| **Hydranencephaly**, with almost complete absence of cerebral hemispheres/cortex and fluid replacement; structural neurologic sign | Fetal; profound; fixed developmental anomaly rather than an episodic postnatal symptom | Defining feature | Hydranencephaly; Cerebral cortical atrophy or a more appropriate cortical-absence term should be selected after reviewing the actual imaging/pathology |
| **Cerebellar hypoplasia**; structural neurologic sign | Fetal; severe malformation | Defining feature | Cerebellar hypoplasia |
| **Brainstem hypoplasia**; structural neurologic sign | Fetal; reported in OMIM | Reported; frequency unavailable | Brainstem hypoplasia |
| **Multinucleated neurons**; histopathologic finding, not a symptom | Demonstrable in residual fetal brain tissue; reflects abnormal cell division | Characteristic pathologic feature | Multinucleated neurons |
| **Renal dysplasia, hypoplastic or absent kidneys, renal cysts**; structural/developmental signs | Fetal; severe enough in the classic phenotype to impair fetal urine production | Renal dysplasia or agenesis is part of the core syndrome | Renal dysplasia; Hypoplastic kidneys; Renal agenesis; Renal cysts |
| **Absent ureters or bladder**; structural urinary-tract signs | Congenital; severe | Reported in some affected fetuses | Ureteral agenesis; Bladder agenesis, subject to exact HPO validation |
| **Oligohydramnios or anhydramnios**; prenatal imaging/clinical sign | Develops prenatally; often profound | Anhydramnios is in the disease name; oligohydramnios also reported | Oligohydramnios; Anhydramnios |
| **Pulmonary hypoplasia**; structural respiratory sign | Congenital; potentially immediately lethal through respiratory failure | Reported; likely secondary to severe amniotic-fluid deficiency | Pulmonary hypoplasia |
| **Arthrogryposis**; physical/musculoskeletal sign | Congenital; fixed joint contractures | Reported | Arthrogryposis multiplex congenita |
| **Clubfeet and toe syndactyly**; physical signs | Congenital | Reported | Talipes equinovarus; Toe syndactyly |
| **Fifth-finger hypoplasia or clinodactyly and single palmar crease**; physical signs | Congenital; generally minor relative to brain and renal disease | Reported | 5th finger hypoplasia; 5th finger clinodactyly; Single transverse palmar crease |
| **Potter facies, microretrognathia, pinched nose, choanal narrowing**; craniofacial signs | Congenital; several plausibly related to oligohydramnios/anhydramnios | Reported | Potter facies; Microretrognathia; Pinched nose; Choanal stenosis or narrowing, depending on the validated term |
| **Redundant neck skin and cystic hygroma**; prenatal/physical signs | Fetal/congenital | Reported | Redundant neck skin; Cystic hygroma |

\*These are mapping suggestions, not verified HPO CURIE assertions.

### Quality-of-life impact

There are no EQ-5D, SF-36, PROMIS, or disease-specific quality-of-life studies. The profound brain malformation, pulmonary hypoplasia, and perinatal lethality preclude ordinary independent daily functioning in the reported cases. Assigning separate quality-of-life scores to individual phenotypes would therefore be artificial. The principal documented burdens are fetal or neonatal death and, for live-born infants, immediate severe physiologic compromise. Family psychosocial burden is plausible but was not quantitatively measured in the cited studies.

No characteristic behavioral disorder or routine blood/urine laboratory-abnormality profile has been described.

---

## 4. Genetic and molecular information

### Causal gene

- **Symbol:** _CEP55_.
- **Protein:** centrosomal protein 55 kDa.
- **OMIM gene:** 610000.
- **NCBI Gene:** 55165.
- **Chromosomal locus:** 10q23.33.
- **Disease mechanism:** predominantly loss of cytokinesis/abscission function; missense variants may disrupt functionally important C-terminal localization determinants without necessarily causing complete absence of the protein.
- **Origin:** reported disease-causing variants are germline and biallelic. Somatic _CEP55_ alterations or overexpression reported in cancer literature should not be conflated with MARCH.

### Well-documented variants

This table summarizes the variants specifically documented in the retrieved sources; it is **not an exhaustive ClinVar or HGMD variant list**.

| Variant | Zygosity and family | Population data | Functional consequence/evidence |
|---|---|---|---|
| **NM_001127182.1:c.1274C>A, p.Ser425Ter (S425X)**; rs201430235; nonsense/truncating | Homozygous in three affected male siblings of Mennonite ancestry; segregation confirmed; founder haplotype | Reported ExAC allele frequency **0.0016% in January 2016**; earlier variant-identification work had observed heterozygotes | Reduced overall _CEP55_ message and a transcript likely encoding a truncated protein. The variant lies in the last exon and was predicted to escape nonsense-mediated decay, removing the terminal 40 amino acids. Mutant protein failed to localize to the midbody, caused abscission failure/multinucleation in cells, and did not rescue the zebrafish phenotype |
| **p.Arg86Ter (R86X)**; nonsense | Homozygous in two affected Swedish brothers; segregation and founder-haplotype evidence | No reliable frequency supplied | Degraded intestinal tissue from one fetus appeared to lack CEP55 immunoreactivity, supporting—but not definitively proving—loss of function |
| **c.514dup**; duplication predicted to cause a frameshift | Homozygous in two affected sibling fetuses of consanguineous Amish parents; autozygosity mapping and exome sequencing; founder variant | One heterozygote in gnomAD at the time of the report. Among 179 healthy Amish adults, seven were heterozygous: carrier proportion **7/179 ≈ 3.9%**, and estimated allele frequency **7/358 ≈ 0.0195, approximately 0.02** | Predicted loss of function; no variant-specific functional assay was described in the retrieved summary |
| **c.[1357C>T];[1358G>A], p.[(Arg453Cys)];[(Arg453His)]**; compound-heterozygous missense variants | Two affected Japanese siblings with typical lethal MARCH | Frequencies were not supplied in the abstract | Both variants alter **Arg453**, within the terminal 40 amino acids implicated in midbody localization. The authors proposed that this region may be associated with severe outcomes but explicitly called for more cases |

Sources: Frosk et al., published online 6 March 2017, *Journal of Medical Genetics* 54:490–501, PMCID: PMC5502313 [pmc.ncbi.nlm.nih.gov](https://pmc.ncbi.nlm.nih.gov/articles/PMC5502313/); Bondeson et al. 2017 and Rawlins et al. 2019 as summarized in [omim.org](https://omim.org/entry/236500); 2024 *Journal of Human Genetics* report [nature.com](https://www.nature.com/articles/s10038-024-01298-7).

The 2024 authors stated: “Although a combination of missense and nonsense variants has been reported previously, this is the first report of biallelic missense CEP55 variants.” They also emphasized that “more cases of pathogenic CEP55 variants are needed to establish the genotype–phenotype correlation.” [nature.com](https://www.nature.com/articles/s10038-024-01298-7)

### Classification caveats

- These variants were reported as disease-causing in the original publications, but the table does **not** assert a current ClinVar review status or a de novo ACMG/AMP classification.
- A current clinical classification should incorporate population frequency, segregation, computational evidence, functional evidence, and any subsequently reported affected or unaffected individuals.
- The Amish c.514dup carrier estimate is population-specific and should not be extrapolated to other populations.
- No modifier gene, protective variant, disease-associated DNA-methylation pattern, histone modification, or chromatin mechanism has been established.
- No large chromosomal aneuploidy, translocation, inversion, or recurrent copy-number abnormality is known to cause MARCH. The 10q23.33 designation is the normal gene location, not a disease-causing cytogenetic lesion.

---

## 5. Environmental information

No toxin, radiation exposure, pollutant, occupational exposure, medication, smoking, alcohol use, diet, or other lifestyle factor has been shown to cause or modify MARCH. No bacterial, viral, fungal, or parasitic agent has been implicated.

This is important because **hydranencephaly in general** can have acquired prenatal causes, including destructive vascular or infectious processes. Those alternative causes belong in the differential diagnosis of hydranencephaly, but they are not established causes of genetically defined MARCH syndrome. The defining etiologic evidence for MARCH is biallelic _CEP55_ dysfunction.

---

## 6. Mechanism and pathophysiology

### Ordered causal chain

1. **Biallelic germline pathogenic _CEP55_ variants lead to absent, truncated, or functionally defective CEP55 protein.**  
   This is demonstrated genetically in affected families; the strength of direct functional evidence varies by variant. [omim.org](https://omim.org/entry/236500)

2. **Loss of functional CEP55, particularly its normal C-terminal-dependent localization, results in failure to recruit or maintain its normal function at the midbody during terminal cell division.**  
   For p.Ser425Ter, defective midbody localization was directly demonstrated in human cells. Generalization to every other variant is mechanistically plausible but not individually demonstrated.

3. **Defective midbody function leads to failed cytokinetic abscission, which results in binucleated or multinucleated daughter cells and abnormal mitotic output.**  
   The original study explicitly reported “a failure of truncated protein to localise to the midbody, leading to abscission failure and multinucleated daughter cells.” [pmc.ncbi.nlm.nih.gov](https://pmc.ncbi.nlm.nih.gov/articles/PMC5502313/)

4. **Branch A—nervous system:** abnormal cell division during brain development results in multinucleated neurons and profoundly abnormal brain development, producing the observed hydranencephaly/cortical absence and cerebellar or brainstem hypoplasia.  
   Multinucleated neurons are demonstrated histologically. The precise sequence by which cytokinesis failure produces near-complete cerebral-hemisphere loss is **inferred**, rather than resolved by longitudinal human imaging or cell-type-specific experiments.

5. **Branch B—urinary system:** CEP55 dysfunction leads to renal dysplasia, hypoplasia, cystic change, or agenesis and, in some cases, ureter/bladder agenesis.  
   The zebrafish experiments support a causal role for cep55l loss in renal dysplasia, but the exact affected human renal progenitor populations and intervening developmental events remain unknown.

6. **Severe renal malformation or absent renal function results in markedly reduced fetal urine production, leading to oligohydramnios or anhydramnios.**  
   This is a physiologically strong causal inference consistent with the combined renal and amniotic-fluid phenotype.

7. **Severe amniotic-fluid deficiency, together with the effects of profound neurologic disease and reduced fetal movement, leads to components of the Potter/oligohydramnios sequence:** pulmonary hypoplasia, Potter facies, positional limb abnormalities, and contractures.  
   The relative contribution of primary developmental defects versus secondary constraint/akinesia has not been quantified for each anomaly.

8. **The combined catastrophic brain malformation and pulmonary/renal developmental failure results in fetal death or rapid neonatal death.**  
   OMIM summarizes the outcome as death in utero or within minutes after birth. [omim.org](https://omim.org/entry/236500)

### Protein and cellular dysfunction

CEP55 is a centrosomal/midbody-associated protein required for the completion of cytokinesis. The p.Ser425Ter allele removes the terminal 40 amino acids. Its failure to localize correctly to the midbody provides a mechanistic connection between the C-terminus, abscission, and multinucleation. The 2024 Arg453 missense findings further implicate this terminal region, although those abstract data do not by themselves establish protein misfolding, aggregation, or a dominant-negative mechanism. [nature.com](https://www.nature.com/articles/s10038-024-01298-7)

### Signaling pathways

Frosk et al. suggested that impaired **PI3K/AKT signaling** might also contribute to pathogenesis. This remains a proposed adjunct mechanism, not a demonstrated necessary step in the human causal chain. No disease-specific Wnt, MAPK, mTOR, metabolic, or immune cascade has been established. [omim.org](https://omim.org/entry/236500)

Bondeson et al. interpreted the phenotype as consistent with an autosomal-recessive lethal ciliopathy. That classification should be treated cautiously: CEP55 has a demonstrated centrosomal/midbody role in MARCH, but the retrieved evidence does not establish a primary structural ciliary defect as the cause of every manifestation.

### Tissue injury, immunity, metabolism, and epigenetics

- No evidence indicates that autoimmunity, immunodeficiency, or chronic inflammation initiates MARCH.
- No characteristic oxidative-stress, fibrotic, necrotic, ischemic, enzyme-deficiency, receptor, ion-channel, or metabolite disorder has been demonstrated.
- No diagnostic transcriptomic, proteomic, metabolomic, lipidomic, single-cell, spatial-transcriptomic, or multi-omic signature has been published in the sources reviewed.
- The molecular methods actually used were homozygosity/autozygosity mapping, exome sequencing, Sanger confirmation, haplotype analysis, RT-PCR, immunohistochemistry, cell imaging, and zebrafish functional experiments.

### Suggested ontology mappings for curation

Without asserting unverified identifiers:

- **GO biological-process labels:** mitotic cytokinesis; cytokinetic abscission; cell division; brain development; kidney development; cerebellum development. The latter three are disease-development mappings rather than demonstrated CEP55-specific pathway annotations.
- **GO cellular-component labels:** midbody; centrosome; intercellular bridge.
- **Cell-type labels:** neuron for the demonstrated multinucleated-neuron pathology. Neural progenitor cells and renal progenitor/epithelial populations are plausible mechanistic participants but were not directly identified as the causal human cell populations.

---

## 7. Anatomical structures affected

### Organ and system level

| System | Structures and involvement |
|---|---|
| **Central nervous system—primary** | Cerebral hemispheres/cortex, with near-total loss and fluid replacement; cerebellum and brainstem, with hypoplasia. Residual neurons show multinucleation |
| **Urinary system—primary** | Kidneys, with dysplasia, hypoplasia, cysts, or agenesis; ureters and bladder may be absent |
| **Respiratory system—secondary/associated** | Pulmonary hypoplasia, plausibly related to severe oligohydramnios/anhydramnios |
| **Musculoskeletal system** | Arthrogryposis, clubfeet, toe syndactyly, fifth-finger anomalies |
| **Craniofacial and neck structures** | Potter facies, microretrognathia, nasal anomalies, choanal narrowing, redundant neck skin, cystic hygroma |
| **Prenatal environment** | Oligohydramnios or anhydramnios |

Suggested UBERON mapping labels include cerebral hemisphere, cerebral cortex, cerebellum, brainstem, kidney, ureter, urinary bladder, lung, and amniotic fluid where applicable. Exact ontology terms should be selected according to whether the source describes absence, hypoplasia, or dysplasia.

### Tissue, cell, and subcellular levels

- **Directly demonstrated affected cell population:** neurons, based on multinucleated neurons in residual brain tissue.
- **Other tissues:** renal and urinary-tract tissues are malformed, but the specific causal epithelial or progenitor populations have not been established.
- **Subcellular compartments:** centrosome-associated biology and, most importantly for the demonstrated mechanism, the midbody on the intercellular bridge between daughter cells.
- **Lateralization:** cerebral disease involves the hemispheres diffusely and catastrophically rather than showing a reported consistent unilateral pattern. Renal disease can be severe enough to cause anhydramnios, but systematic side-by-side laterality data are unavailable. Limb findings were not reported with a consistent lateralization pattern.

---

## 8. Temporal development

- **Onset:** embryonic/fetal; the disorder is congenital and frequently detectable prenatally through severe brain, renal, amniotic-fluid, and movement abnormalities.
- **Onset pattern:** developmental, not an acute postnatal illness. The exact gestational age at which each feature becomes detectable has not been established.
- **Course:** severe developmental anomalies are established before birth. There is no documented relapsing-remitting, episodic, or gradually progressive postnatal course because reported patients die in utero or shortly after birth.
- **Stages:** no validated clinical staging system exists. A descriptive sequence is early developmental CEP55 dysfunction → major brain/renal malformations → severe amniotic-fluid deficiency and secondary complications → perinatal lethality.
- **Remission or recovery:** none reported.
- **Critical periods:** periods of fetal neurogenesis and renal/urinary-tract organogenesis are biologically plausible windows of vulnerability, but no precise intervention window has been demonstrated.

---

## 9. Inheritance and population characteristics

### Inheritance and expression

- **Pattern:** autosomal recessive.
- **Penetrance:** no unbiased estimate exists. All published individuals with the reported disease-associated biallelic genotypes had severe disease, which is consistent with high penetrance, but the small, ascertained case series cannot prove complete penetrance.
- **Expressivity:** the core phenotype is consistently severe and lethal; individual renal, craniofacial, neck, and limb findings vary.
- **Anticipation:** not reported and not expected from the known variant types.
- **Germline mosaicism:** no documented case in the retrieved sources.
- **De novo disease mechanism:** not established; reported cases involve inherited biallelic variants.
- **Consanguinity:** documented in the Amish family and relevant because it increases the chance of homozygosity for a rare shared allele.

### Epidemiology

No defensible population prevalence, incidence, or global carrier frequency is available. The core sources describe only a handful of families: three affected Mennonite siblings, two Swedish brothers, two Amish sibling fetuses, and two Japanese siblings, while the 2024 report also alludes to additional earlier variant combinations. These numbers cannot be converted into prevalence because there is no population denominator and ascertainment is highly incomplete. [omim.org](https://omim.org/entry/236500) [nature.com](https://www.nature.com/articles/s10038-024-01298-7)

### Founder effects and geography

- **Mennonite p.Ser425Ter:** haplotype analysis supported a founder effect.
- **Swedish p.Arg86Ter:** haplotype analysis suggested a founder effect.
- **Amish c.514dup:** founder variant; approximately 2% estimated allele frequency in the studied healthy Amish sample.
- **Japanese Arg453 variants:** demonstrate that MARCH is not confined to European-derived founder populations.

These reports describe where cases were found, not the full geographic distribution of _CEP55_-related disease.

### Sex and age distribution

Autosomal-recessive inheritance predicts no intrinsic sex bias. The early families included several affected males, but this is insufficient to estimate a sex ratio. Affected individuals are fetuses or neonates; there is no adult age distribution.

---

## 10. Diagnostics

### Clinical recognition

A strong diagnostic pattern is:

1. Severe fetal hydranencephaly or near-absence of cerebral hemispheres.
2. Cerebellar hypoplasia, sometimes with brainstem hypoplasia.
3. Bilateral/severe renal malformation or agenesis.
4. Marked oligohydramnios or anhydramnios.
5. Arthrogryposis or other fetal-akinesia/positional findings.
6. Recurrence in siblings or a known familial/founder _CEP55_ variant.

### Imaging, pathology, and laboratory studies

- **Prenatal ultrasound:** can evaluate amniotic fluid, renal presence/structure, cerebral anatomy, cerebellum, fetal movement, joints, and growth. Anhydramnios can make detailed sonographic assessment difficult.
- **Fetal MRI:** may better define residual cerebral tissue, posterior-fossa structures, and associated malformations when clinically feasible.
- **Postnatal or postmortem imaging:** can confirm the distribution of brain and urinary-tract abnormalities.
- **Histopathology:** examination of residual brain for multinucleated neurons and renal tissue for dysplasia is particularly valuable.
- **CEP55 immunohistochemistry:** apparent absence of immunoreactivity in degraded intestinal tissue was reported for one Swedish fetus, but this is not a validated standalone clinical assay.
- **Routine laboratory biomarkers:** none are established. There is no specific blood, urine, CSF, metabolite, enzyme, or protein biomarker.
- **EEG, EMG, nerve-conduction studies, pulmonary-function testing, and cardiac functional testing:** no established diagnostic role in this perinatally lethal syndrome.

### Recommended genetic-testing approach

1. **_CEP55_ sequence analysis** in a fetus or infant with the characteristic phenotype, followed by appropriate deletion/duplication analysis if sequencing finds only one or no variant and suspicion remains high.
2. **Parental testing and segregation analysis** to establish that variants are in trans where applicable and to confirm carrier status.
3. **Trio exome or genome sequencing**, with copy-number assessment, when the phenotype is nonspecific, _CEP55_ testing is negative, or alternative lethal fetal syndromes remain under consideration. Both homozygosity/autozygosity mapping and exome sequencing were important in the original discoveries.
4. **Targeted familial-variant testing** for future pregnancies, carrier testing of relatives, and reproductive testing when the familial variants are known.
5. A broader panel may reasonably include _CEP55_ when designed for lethal fetal brain malformations, renal agenesis/dysplasia, arthrogryposis/fetal akinesia, or suspected ciliopathies; no single universally mandated panel was identified.

Chromosomal microarray, karyotyping, or FISH may help exclude alternative diagnoses but are not expected to detect the usual small _CEP55_ variants. Mitochondrial-DNA and repeat-expansion testing have no established indication. RNA sequencing, proteomics, metabolomics, epigenomics, and liquid biopsy remain research approaches rather than validated diagnostics.

### Diagnostic criteria and differential diagnosis

No formal society-endorsed clinical diagnostic criteria were identified. A confident diagnosis generally requires the compatible phenotype plus biallelic pathogenic/likely pathogenic _CEP55_ variants, with pathology providing important supportive evidence.

Important alternatives include:

- **Other causes of hydranencephaly:** destructive vascular events or congenital infection may produce severe cerebral loss but do not ordinarily explain the full recurrent renal–brain syndrome with multinucleated neurons and biallelic _CEP55_ variants.
- **Fowler syndrome and related severe fetal brain-vascular disorders:** should be considered in appropriate imaging/pathology contexts; vascular pathology and the relevant molecular findings differ.
- **Isolated bilateral renal agenesis or other Potter-sequence disorders:** may reproduce anhydramnios, pulmonary hypoplasia, facies, and contractures but lack the characteristic _CEP55_-related brain pathology.
- **Meckel syndrome and other lethal ciliopathies:** can combine CNS and renal disease, but their characteristic patterns—such as occipital encephalocele, cystic renal disease, and polydactyly in classic Meckel syndrome—differ from typical MARCH.

### Screening

MARCH is not a routine newborn-screening condition. There is no evidence supporting general-population _CEP55_ screening. Targeted carrier screening is most useful for relatives of an affected individual or, potentially, in a founder population after appropriate validation and counseling. Population-specific research carrier frequencies should not automatically be incorporated into general screening policy.

---

## 11. Outcome and prognosis

MARCH is described as **perinatally lethal**. OMIM states that “affected fetuses either die in utero or shortly after birth” and lists death in utero or within minutes after birth among its miscellaneous features. [omim.org](https://omim.org/entry/236500)

- **Long-term survival:** no long-term survivor is described in the retrieved sources.
- **Five- or ten-year survival:** no registry-based estimate exists; the reported natural history is incompatible with ordinary long-term survival, but an exact population case-fatality percentage cannot be calculated from case reports.
- **Life expectancy:** fetal demise or survival only into the immediate neonatal period in the classic reported phenotype.
- **Principal complications:** catastrophic neurologic malformation, pulmonary hypoplasia and respiratory failure, severe renal/urinary-tract malformation, and the systemic consequences of profound oligohydramnios/anhydramnios.
- **Recovery or remission:** none documented.
- **Prognostic factors:** no validated prognostic model or biomarker exists. It has been suggested that variants affecting the terminal 40 amino acids, including Arg453, may be associated with severe outcomes, but all described genotypes have produced severe disease and the sample is too small for genotype-based prognostication.
- **Disability/QoL measures:** no validated long-term disability or patient-reported outcome data exist because of perinatal lethality.

---

## 12. Treatment

There is **no curative or disease-modifying treatment** and no evidence that any intervention reverses the established brain or renal malformations.

- **Pharmacotherapy:** no disease-specific drug, drug class, or pharmacogenomic recommendation.
- **Gene, cell, RNA, targeted, or immune therapy:** no clinical therapy or trial was identified in the reviewed sources. Zebrafish messenger-RNA rescue is proof of mechanism, not a clinically deliverable treatment.
- **Surgery/intervention:** no procedure has been shown to improve survival or modify the syndrome.
- **Supportive care:** for a live-born infant, care is generally comfort-focused and may include warmth, symptom relief, avoidance of unnecessary distress, and individualized decisions about respiratory support. Obstetric and neonatal teams should involve palliative-care and family-support services when appropriate.
- **Rehabilitation:** no demonstrated role in the classic lethal phenotype.
- **Treatment response/adverse-event data:** unavailable because no effective disease-specific treatment has been studied.
- **Clinical trials:** no NCT identifier or MARCH-specific therapeutic trial was reported in the retrieved literature.

Possible intervention labels for subsequent NCIT mapping include palliative care, genetic counseling, prenatal diagnosis, and preimplantation genetic testing, but no unverified NCIT identifiers are asserted. No CHEBI chemical entity has an established disease-specific treatment role.

---

## 13. Prevention and reproductive risk management

### Primary prevention and family planning

There is no vaccine, dietary intervention, lifestyle change, medication, or environmental measure known to prevent _CEP55_-related MARCH. For families with known pathogenic variants, options for non-directive reproductive counseling include:

- Carrier testing of the reproductive partner and relevant relatives.
- Explanation of the 25% recurrence risk when both partners are carriers.
- Preimplantation genetic testing for a monogenic disorder where available and acceptable to the family.
- Prenatal diagnostic testing using chorionic-villus sampling or amniocentesis for known familial variants.
- Consideration of donor gametes or adoption according to family preferences.
- Detailed prenatal ultrasound to aid detection and planning, recognizing that imaging alone does not establish the molecular diagnosis.

### Secondary and tertiary prevention

- **Secondary prevention/early detection:** targeted molecular testing and expert fetal imaging permit early diagnosis, preparation, and informed decision-making; they do not reverse the disease.
- **Tertiary prevention:** principally prevention of unnecessary suffering through coordinated palliative care and support of the family.
- **Public-health measures:** no sanitation, vector-control, vaccination, or environmental-remediation strategy is applicable.
- **Prophylaxis:** no preventive medication or procedure is established.

---

## 14. Other species and natural disease

Naturally occurring MARCH has been documented in humans. No naturally occurring veterinary equivalent, breed predisposition, livestock disorder, wildlife disease, or OMIA entry was identified in the supplied sources. There is no transmission between individuals or species and no zoonotic potential because this is an inherited developmental disorder.

A zebrafish **_cep55l_ ortholog** is experimentally relevant. Rescue of zebrafish abnormalities by full-length human _CEP55_ message provides direct evidence of functional conservation between the human and zebrafish systems. No ortholog-specific NCBI Gene identifier or NCBITaxon CURIE was verified in the retrieved records.

---

## 15. Model organisms and experimental systems

### Zebrafish loss-of-function model

Frosk et al. suppressed or ablated **_cep55l_ in zebrafish embryos**. The abstract states:

> “Suppression or ablation of cep55l in zebrafish embryos recapitulated key features of MARCH, most notably renal dysplasia, cerebellar hypoplasia and craniofacial abnormalities.”

It further reports:

> “These phenotypes could be rescued by full-length but not truncated human CEP55 message.”

The p.Ser425Ter mutant also failed to rescue the abnormal jaw phenotype after cep55l knockdown, supporting functional nullity. [pmc.ncbi.nlm.nih.gov](https://pmc.ncbi.nlm.nih.gov/articles/PMC5502313/)

**Evidence type:** experimental model organism plus cross-species rescue.

**Recapitulated features:**

- Renal dysplasia.
- Cerebellar hypoplasia.
- Craniofacial abnormalities.

**Limitations:**

- The model did not reproduce the entire human fetal syndrome, including human-type hydranencephaly, anhydramnios, Potter sequence, and perinatal presentation.
- Knockdown/ablation phenotypes can include developmental features whose severity differs from variant-specific human disease.
- It does not define the precise human neural and renal cell types responsible for each malformation.

### Human cellular systems

- Patient-derived material showed reduced overall _CEP55_ message and evidence consistent with production of a truncated transcript/protein.
- Expression of truncated CEP55 in human cells demonstrated defective midbody localization, abscission failure, and multinucleated daughter cells.
- These systems are particularly useful for testing variant effects on localization, cytokinesis, and rescue, but they do not model organ-level brain or renal development.

### Other models

No validated MARCH mouse, rat, organoid, iPSC, single-cell, or humanized model was identified in the retrieved sources. No specific zebrafish stock or model-database accession was supplied. Future high-value models would include variant-specific human neural and renal organoids, provided they can be linked back to the human pathology rather than only to generic proliferation defects.

---

## Overall knowledge-base interpretation

The strongest disease causal chain is:

**biallelic _CEP55_ loss/dysfunction → defective CEP55 midbody function → failed cytokinetic abscission → multinucleation and abnormal development → severe brain and renal/urinary-tract malformations → oligohydramnios/anhydramnios and secondary Potter-sequence complications → fetal or neonatal death.**

The **CEP55–midbody–abscission–multinucleation** portion is supported by human genetics, cellular experiments, and zebrafish rescue. The detailed steps connecting cytokinesis failure to human hydranencephaly and each renal anomaly remain partly inferred. Proposed PI3K/AKT involvement and the lethal-ciliopathy interpretation should be annotated as secondary hypotheses rather than established equivalents of the demonstrated cytokinesis mechanism.

### Principal sources

- OMIM entry 236500, including summaries of Frosk et al. 2017, Bondeson et al. 2017, and Rawlins et al. 2019: [omim.org](https://omim.org/entry/236500).
- Frosk et al., “A truncating mutation in CEP55 is the likely cause of MARCH, a novel syndrome affecting neuronal mitosis,” *Journal of Medical Genetics* 54(7):490–501; published online 6 March 2017; PMCID: PMC5502313: [pmc.ncbi.nlm.nih.gov](https://pmc.ncbi.nlm.nih.gov/articles/PMC5502313/).
- “Biallelic missense CEP55 variants cause prenatal MARCH syndrome,” *Journal of Human Genetics*, 2024; DOI-linked article: [nature.com](https://www.nature.com/articles/s10038-024-01298-7).
- KEGG Disease H01937: [kegg.jp](https://www.kegg.jp/entry/H01937).
- Rare Disease Research Atlas cross-references for ORPHA:500135/MONDO:0009359: [rarediseaseatlas.org](https://www.rarediseaseatlas.org/disease/500135).

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 1 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 1 |
| On topic | 1 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 3 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 1 |
| Terms named correctly | 1 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:500135` (2 mentions), reported as "Orphanet"
- `DO:0080327` (1 mention), reported as "Disease Ontology"

1 of 3 terms resolved to a current term; the rest could not be looked up either way.