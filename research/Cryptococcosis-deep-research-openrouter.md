---
provider: openrouter
model: moonshotai/kimi-k3.1-pro
cached: false
start_time: '2026-12-14T23:54:18.660955'
end_time: '2026-12-14T23:56:35.547789'
duration_seconds: 136.89
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Cryptococcosis
  mondo_id: MONDO:0005724
  category: Infectious Disease
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: Cryptococcus neoformans caused disease or disorder; Cryptococcus neoformans
    disease or disorder; Cryptococcus neoformans infectious disease; torulosis
provider_config:
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    blocked_domains: []
provider_job_id: gen-1797310459-t5StUDho4OD5CcJQ9HHG
run_metadata:
  web_search: true
  upstream_provider: Morph
  usage:
    prompt_tokens: 9337
    completion_tokens: 28291
    total_tokens: 37628
    cost: 0.322774117
    is_byok: false
    prompt_tokens_details:
      cached_tokens: 0
      cache_write_tokens: 0
      audio_tokens: 0
      video_tokens: 0
    cost_details:
      upstream_inference_cost: 0.315774117
      upstream_inference_prompt_cost: 0.015153951
      upstream_inference_completions_cost: 0.300620166
    completion_tokens_details:
      reasoning_tokens: 17354
      image_tokens: 0
      audio_tokens: 0
citation_count: 5
reference_validation:
  total_references: 20
  verified: 19
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.05
  relevance_assessed: 19
  on_topic: 7
  off_topic: 1
  off_topic_references:
  - PMID:35961481
  unresolved_references:
  - PMID:38342197
  needs_review: true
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
  - ORPHA:1546
  - DOID:12053
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Cryptococcosis
- **MONDO ID:** MONDO:0005724 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** Cryptococcus neoformans caused disease or disorder; Cryptococcus neoformans disease or disorder; Cryptococcus neoformans infectious disease; torulosis
- **Category:** Infectious Disease

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Cryptococcosis** covering all of the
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

# Cryptococcosis: disease-characteristics research report

**Cryptococcosis — MONDO:0005724 (cryptococcosis) — has no causal human gene and no applicable OMIM gene entry.** It is an acquired, environmentally acquired fungal infection caused principally by members of the *Cryptococcus neoformans* and *Cryptococcus gattii* species complexes. Infection usually follows inhalation of airborne spores or desiccated yeast cells; pulmonary infection may remain localized or latent, but impaired cell-mediated immunity can permit replication and hematogenous dissemination, particularly to the central nervous system (CNS), causing meningoencephalitis. Advanced HIV is the most important global risk factor, although solid-organ transplantation, corticosteroids and other immunosuppression, selected autoimmune or immunologic disorders, and apparently intact immunity—particularly in some *C. gattii* infections—are also important.

The report below emphasizes the 2024 ECMM/ISHAM/ASM global guideline, 2022 WHO guidance, human trials and cohorts, and mechanistic studies. Except for the MONDO identifier retrieved from the supplied source, unverified ontology identifiers are deliberately not guessed; suggested ontology labels are provided for subsequent controlled lookup.

---

## 1. Disease information

### Overview

Cryptococcosis is an acute, subacute or chronic, localized or disseminated infection caused by encapsulated basidiomycetous yeasts. Its major clinical forms are:

1. **Pulmonary cryptococcosis:** asymptomatic nodules or infiltrates, subacute pneumonia, cryptococcomas, or occasionally severe pneumonia/acute respiratory distress.
2. **CNS cryptococcosis:** usually subacute meningitis or meningoencephalitis, frequently complicated by increased intracranial pressure.
3. **Disseminated cryptococcosis:** fungemia or involvement of two or more noncontiguous sites, including skin, bone, eye, prostate and other visceral organs.

The retrieved clinical review summarizes the disease as:

> “Cryptococcosis is an infectious disease with worldwide distribution and wide array of clinical presentations caused by pathogenic encapsulated yeasts in the genus Cryptococcus.”

—Maziarz and Perfect, 2016; PMID 26897067; [pmc.ncbi.nlm.nih.gov](https://pmc.ncbi.nlm.nih.gov/articles/PMC5808417/), [pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/26897067/).

The major contemporary management reference is the 2024 global ECMM/ISHAM/ASM guideline (Chang et al., published online February 2024; PMID 38342197; [pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/38342197/)).

### Identifiers

| Resource | Identifier |
|---|---|
| MONDO | **MONDO:0005724 (cryptococcosis)** |
| OMIM | Not applicable; no Mendelian causal gene or OMIM gene-based entry identified |
| Orphanet | **ORPHA:1546** |
| Disease Ontology | **DOID:12053** |
| MeSH | **D003453** |
| ICD-10-CM | **B45**, with site-specific subcategories including pulmonary, cerebral, cutaneous, osseous and disseminated disease |
| ICD-11 foundation identifier in retrieved resource | **390527954**; the deployable ICD-11 code should be confirmed against the current WHO browser |
| UMLS | **C0010414** |
| SNOMED CT | **42386007** |
| GARD | **0006218** |
| NORD | **1019** |
| MedDRA | **10011490** |
| NCI Thesaurus disease identifier | **C2967** |

These identifiers, except ICD-10-CM subcategories, are exposed in the retrieved disease-level record at [arca.inc](https://www.arca.inc/tools/diseases/cryptococcosis).

### Synonyms

- *Cryptococcus neoformans*-caused disease or disorder
- *Cryptococcus neoformans* infectious disease
- Cryptococcal infection
- Cryptococcal meningitis, when specifically involving the CNS
- Torulosis — historical term
- European blastomycosis — obsolete historical term, best avoided because it can cause confusion

**Knowledge-base caveat:** the MONDO/Orphanet-style definition emphasizes *C. neoformans*, but contemporary clinical usage of “cryptococcosis” also encompasses *C. gattii* species-complex disease. The entry should not inadvertently exclude *C. gattii*.

### Evidence provenance

This is **aggregated disease-level information**, not an individual-patient or EHR-derived description. Clinical frequencies and outcomes derive from cohorts, trials and guidelines; molecular mechanisms often derive from animal, macrophage, endothelial-cell or fungal-genetic experiments and should not be represented as directly demonstrated in every patient.

---

## 2. Etiology

### Infectious causal factors

The principal pathogens are:

- ***Cryptococcus neoformans* species complex:** worldwide distribution; especially associated with advanced immunosuppression. It includes *C. neoformans* sensu stricto and *C. deneoformans* in classifications that recognize multiple species.
- ***Cryptococcus gattii* species complex:** classically associated with tropical and subtropical regions but established in temperate areas, including Australia, British Columbia/Vancouver Island, the U.S. Pacific Northwest and California. It can infect apparently immunocompetent hosts and may produce bulky pulmonary or CNS cryptococcomas.

A seven-species proposal was advanced by Hagen and colleagues in 2015, while other mycologists favor species-complex nomenclature because of clinical utility and taxonomic uncertainty (Hagen et al., PMID 25912384; [pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/25912384/)). For most diagnostic laboratories, reporting the **species complex** is more reproducible than assigning a fine-grained molecular species without sequencing.

Environmental reservoirs include soil, decaying wood and tree hollows; *C. neoformans* is also associated with bird droppings, particularly pigeon guano. Infection follows environmental exposure rather than ordinary person-to-person spread. Rare traumatic inoculation and donor-derived transplant infection have been reported. See the CDC clinical overview at [cdc.gov](https://www.cdc.gov/cryptococcosis/hcp/clinical-overview/index.html).

The pathogen review states:

> “Infection proceeds via inhalation and subsequent dissemination to the central nervous system to cause meningoencephalitis.”

—Cold Spring Harbor Perspectives in Medicine; [perspectivesinmedicine.cshlp.org](https://perspectivesinmedicine.cshlp.org/content/4/7/a019760.full).

### Established host risk factors

| Risk factor | Interpretation |
|---|---|
| Advanced HIV, particularly CD4 counts below approximately 100 cells/µL | Strongest global risk factor for cryptococcal meningitis |
| Solid-organ transplantation | Major risk through T-cell-directed and other immunosuppression; donor-derived infection is uncommon |
| Prolonged corticosteroid treatment | Well-established risk, including in patients without HIV |
| Other immunosuppressive therapy, chemotherapy and hematologic malignancy | Risk depends on the depth and duration of cellular immune impairment |
| Idiopathic CD4 lymphocytopenia and other rare immune defects | Can produce severe disease in HIV-negative patients |
| Anti-GM-CSF autoantibodies | Reported in small studies of otherwise apparently immunocompetent patients, especially with CNS disease; an acquired immune abnormality, not a germline causal variant |
| Apparently intact immunity | Particularly relevant to *C. gattii*; absence of recognized immunosuppression does not exclude infection |

Rosen et al. reported anti-GM-CSF autoantibodies in patients with cryptococcal meningitis (2013; PMID 23509356; [pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/23509356/)); subsequent work specifically implicated these antibodies in some otherwise immunocompetent patients with *C. gattii* CNS infection ([doi.org](https://doi.org/10.1128/mBio.00912-14)). These are small human studies and do not justify testing every patient indiscriminately.

Cirrhosis, renal failure, diabetes, sarcoidosis and other chronic diseases appear in clinical series, but their independent effects are often confounded by corticosteroid use, severity of illness or other immunosuppression.

### Genetic susceptibility

- **No germline causal variants, HGNC disease genes, ACMG/AMP-classified variants or chromosomal abnormalities are established for cryptococcosis itself.**
- Candidate-gene studies have explored pathways such as mannose-binding lectin, Fc receptors and pattern-recognition/cytokine pathways, but findings are not sufficiently replicated or clinically actionable to annotate a host gene as a MONDO causal gene.
- Primary immunodeficiency genes may be relevant in exceptional patients with a broader syndrome of recurrent or unusual infections, but this is an evaluation of the patient’s immune disorder—not evidence that cryptococcosis is generally genetic.

### Environmental and demographic risk

Risk reflects exposure to environmental propagules, geographic distribution of fungal lineages and host immunity. Outdoor work, soil disturbance, construction and bird-droppings exposure are biologically plausible exposure settings, but a quantifiable occupational exposure threshold has not been established. Age and sex distributions vary by the underlying HIV, transplant and geographic epidemiology.

### Protective factors

- Preservation or restoration of CD4 T-cell-mediated immunity, including effective ART, is protective against HIV-associated disease.
- Access to cryptococcal-antigen screening, early diagnosis, effective antifungal induction and intracranial-pressure management reduces progression and mortality.
- **No validated protective human allele, diet, supplement or exercise intervention has been established.**

### Gene–environment interaction

Disease is best modeled as a **three-way interaction**:

> environmental inoculum and fungal lineage/virulence × host immune state × timeliness of diagnosis and treatment.

For example, the same environmental exposure can produce asymptomatic containment in one host, localized pulmonary disease in another, and disseminated meningitis in a patient with profound CD4 depletion. This is a biologic interaction, not evidence of a validated human GWAS gene-by-exposure effect.

---

## 3. Phenotypes

The retrieved Arca summary reports 42 HPO-associated clinical features, led by fever, but does not expose sufficient per-feature frequencies to justify numerical HPO frequency annotations. The following frequencies are therefore qualitative and syndrome-dependent.

| Phenotype | Type, onset and progression | Frequency/severity | Quality-of-life effect | Suggested HPO mapping labels* |
|---|---|---|---|---|
| Asymptomatic pulmonary infection or latent containment | Often discovered incidentally; can remain stable for prolonged periods | Frequency uncertain; generally no immediate functional impairment | Anxiety or treatment burden may exceed physiologic impairment | No obligatory phenotype; pulmonary nodule if imaged |
| Cough, sputum, pleuritic chest pain, dyspnea, fever, weight loss | Usually subacute pulmonary illness; occasionally progressive or severe | Common among symptomatic pulmonary cases but absent in many immunocompetent patients | Dyspnea and chest pain limit exertion; severe pneumonia can require critical care | Cough; Dyspnea; Fever; Weight loss; Chest pain |
| Pulmonary nodules, masses, infiltrates, consolidation or cavitation | Imaging sign; single or multiple, unilateral or bilateral | Variable by host and species | Usually indirect; severe disease impairs respiratory function | Pulmonary nodule; Pulmonary infiltrate; Pulmonary consolidation |
| Headache | Often the dominant CNS symptom; usually progressive over days to weeks | Very common in cryptococcal meningitis | Can severely impair sleep, cognition and basic daily activity | Headache |
| Fever, malaise, nausea/vomiting, meningismus | Systemic/meningeal symptoms; neck stiffness may be inconspicuous in advanced HIV | Variable | Acute incapacity and reduced oral intake | Fever; Nausea; Vomiting; Meningismus |
| Altered mental status, confusion, somnolence or coma | May develop with high fungal burden, hydrocephalus or very high intracranial pressure | Clinically severe and prognostically adverse | Loss of independence; coma and critical-care requirement | Confusion; Lethargy; Coma |
| Increased intracranial pressure and papilledema | Causes headache, vomiting, visual symptoms and sixth-nerve dysfunction | A major complication of CNS infection | Risk of permanent visual loss and neurologic disability | Increased intracranial pressure; Papilledema |
| Cranial neuropathies, visual loss, hearing loss, ataxia or seizures | From meningeal inflammation, pressure, hydrocephalus or parenchymal involvement | Less universal than headache; potentially persistent | Hearing/vision loss, imbalance and epilepsy can cause lasting disability | Cranial nerve paralysis; Visual impairment; Hearing impairment; Ataxia; Seizure |
| Cryptococcomas, hydrocephalus, infarcts or gelatinous pseudocysts | Structural CNS manifestations; more prominent in some *C. gattii* and inflammatory presentations | Variable; imaging can also be normal, especially in advanced HIV | Focal deficits and cognitive impairment | Hydrocephalus; Cerebral infarction; Brain mass lesion |
| Cutaneous papules, nodules, ulcers or molluscum-like umbilicated lesions | Usually indicate dissemination, although primary cutaneous inoculation is rare | Variable | Pain, disfigurement and a visible marker of severe illness | Skin nodule; Cutaneous ulcer |
| Bone, joint, ocular, prostatic or other visceral involvement | Focal or disseminated, sometimes persistent despite improvement elsewhere | Uncommon relative to lung/CNS disease | Site-specific pain, visual impairment or functional limitation | Map according to the involved site |
| CSF abnormalities | Elevated opening pressure, high protein and low glucose; pleocytosis may be minimal in advanced HIV | Laboratory phenotype, not a symptom | No direct QoL effect, but predicts severe disease and need for repeated procedures | Abnormal cerebrospinal fluid; Increased CSF protein; Decreased CSF glucose |

\*Suggested labels only; HPO CURIEs require controlled lookup.

### General phenotypic characteristics

- **Age:** any age can be affected, but recognized disease is predominantly adult because adult HIV, transplantation and immunosuppressive exposures dominate.
- **Severity:** ranges from an incidental pulmonary nodule to fatal meningoencephalitis.
- **Progression:** usually subacute and progressive without treatment; pulmonary disease can be indolent.
- **Behavioral changes:** confusion, apathy and reduced consciousness are neurologic manifestations, not primary psychiatric phenotypes.
- **Quality-of-life evidence:** there is no universally accepted cryptococcosis-specific EQ-5D, SF-36 or PROMIS profile. Long-term quality of life is driven mainly by visual, auditory, cognitive and motor sequelae and by underlying HIV or transplantation.

Clinical phenotype descriptions are supported by the 2016 clinical review (PMID 26897067) and the 2024 global guideline (PMID 38342197).

---

## 4. Genetic and molecular information

### Human causal genes and variants: not applicable

There is no justification for annotating:

- a causal HGNC gene;
- pathogenic/likely pathogenic germline variants;
- gnomAD allele frequencies for cryptococcosis;
- somatic versus germline disease variants;
- penetrance, expressivity or anticipation;
- chromosomal translocations, aneuploidy or copy-number causes.

Host candidate associations and anti-GM-CSF autoantibodies should be stored separately as **susceptibility or immune-associated findings**, not causal mutations.

### Fungal molecular determinants

These are pathogen genes or phenotypes, not human disease genes:

| Fungal determinant | Function and evidence |
|---|---|
| Polysaccharide capsule, including glucuronoxylomannan | Inhibits effective phagocytosis and modulates host immune responses; capsule-deficient mutants have markedly reduced virulence in experimental systems |
| Laccase-mediated melanin production | Protects against oxidative and other host stresses |
| Growth at mammalian body temperature | Calcineurin and stress-response pathways are important for thermotolerance and virulence |
| Urease | In experimental models, promotes microvascular sequestration and CNS invasion; Olszewski et al., 2004, PMID 15111322, [pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/15111322/) |
| Phospholipase and secreted protease activity | Contributes to tissue interaction and dissemination; a secreted metalloprotease promoted BBB invasion in experimental studies, PMID 24895304, [pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/24895304/) |
| Titan-cell formation | Enlarged cells resist phagocytosis and can support persistence in animal infection models; Zaragoza et al., 2010, PMID 20585557, [pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/20585557/) |
| cAMP/PKA, high-osmolarity glycerol and cell-wall/stress-response pathways | Regulate capsule, melanin, stress adaptation and virulence, principally from fungal-genetic and animal studies |

### Epigenetics

Fungal phenotypic switching, morphologic adaptation and gene-expression regulation are active research areas. There is **no validated host DNA-methylation, histone-modification or chromatin biomarker** that explains routine clinical cryptococcosis or guides its treatment.

---

## 5. Environmental, lifestyle and infectious information

- **Environmental exposure:** soil, decaying wood, tree hollows and bird-droppings-contaminated environments; the importance of each reservoir differs by fungal complex and geography.
- **Geographic expansion:** highly virulent *C. gattii* genotypes have been documented in the Pacific Northwest, demonstrating that this pathogen is not confined to the tropics (Byrnes et al., 2010; PMID 20421942; [pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/20421942/)).
- **Smoking, alcohol, diet and exercise:** no consistently established causal or protective relationship specific to cryptococcosis. Smoking may complicate pulmonary diagnosis but should not be annotated as an established cause.
- **Family history:** not a risk factor in the Mendelian sense. Household clustering would more plausibly indicate shared exposure than inherited cryptococcosis.
- **Transmission:** routine person-to-person and direct animal-to-person transmission are not considered the normal route. The shared environment is the principal source.

---

## 6. Mechanism and pathophysiology

### Ordered causal chain

1. **Environmental fungal spores or desiccated yeast are inhaled, leading to deposition in the pulmonary alveoli.**  
   This is the demonstrated principal portal of entry; traumatic inoculation is an uncommon alternative.  
   *Evidence: human clinical-pathologic synthesis.*

2. **Alveolar macrophages and other innate cells encounter the yeast, leading to phagocytosis and either killing, intracellular persistence or fungal escape.**  
   Capsule, melanin, thermotolerance and stress adaptation reduce effective clearance; macrophage containment can lead to granulomatous infection.  
   *Evidence: human pathology plus macrophage and animal experiments.*

3. **An effective Th1/CD4 T-cell response leads to macrophage activation, nitric-oxide/reactive-oxygen-mediated fungal restriction and granulomatous containment.**  
   TNF, interferon-γ, interleukin-2 and related cellular responses are central. In some individuals, viable yeast can persist in a pulmonary granuloma or thoracic lymph-node complex, resulting in latent infection.  
   *Evidence: human immunology and pathology; the precise latent focus is often inferred in an individual patient.*

4. **Profound CD4 depletion, corticosteroid exposure or other immune impairment leads to loss of containment, resulting in intracellular and extracellular fungal proliferation.**  
   This can produce progressive pulmonary disease or hematogenous dissemination. An inflammatory but ineffective response—often involving Th2-associated or alternatively activated macrophage states—can also fail to control infection.  
   *Evidence: strong human clinical association, with detailed pathways principally from models.*

5. **The mechanism then branches:**
   - **Containment branch:** effective immunity leads to clearance or stable latent/localized infection.
   - **Pulmonary-progression branch:** local replication leads to nodules, masses, consolidation, cavitation or severe pneumonia.
   - **Dissemination branch:** yeast enters blood or lymphatics, leading to fungemia, antigenemia and seeding of extrapulmonary organs.

6. **Bloodstream yeast reaches the CNS through blood–brain or blood–CSF barrier transit, leading to subarachnoid and brain infection.**  
   Proposed routes include transcytosis of free yeast through endothelial cells and transport within infected phagocytes—the “Trojan horse” mechanism. Fungal urease, phospholipase and metalloprotease activity can facilitate different stages.  
   *Evidence: convincing in vitro and animal experiments; the relative contribution of each route in human disease is not quantified.*

7. **CNS replication and shedding of capsular polysaccharide lead to cryptococcal meningitis/meningoencephalitis.**  
   In advanced HIV, very high fungal burdens may coexist with sparse CSF leukocytosis. Parenchymal involvement produces cryptococcomas or meningoencephalitis, while vascular involvement can contribute to ischemic injury.

8. **Organisms, polysaccharide and inflammation in the subarachnoid compartment lead to impaired CSF flow or resorption, resulting in increased intracranial pressure and sometimes hydrocephalus.**  
   Increased pressure then causes headache, vomiting, papilledema, cranial neuropathies, visual loss, altered consciousness and potentially death.

9. **Pressure, direct parenchymal infection and inflammatory vascular injury lead to tissue damage.**  
   Unlike some bacterial infections, injury is not explained by a single dominant exotoxin. Pressure-related injury, inflammatory edema, ischemia and host immune pathology are major downstream mechanisms.

10. **In a subset of treated patients, ART-mediated immune recovery or reduction of transplant immunosuppression leads to an exaggerated inflammatory response to residual fungal antigen, resulting in immune reconstitution inflammatory syndrome (IRIS).**  
    IRIS can cause recurrent meningitis, cryptococcomas, lymphadenitis or respiratory deterioration despite negative cultures; it must be distinguished from microbiologic relapse.

The clinical-pathologic framework is summarized in Maziarz and Perfect, 2016 (PMID 26897067), including pulmonary latency, Th1/TNF/interferon-γ responses, free-yeast transcytosis and Trojan-horse CNS entry.

### Upstream versus downstream mechanisms

| Level | Principal processes |
|---|---|
| Upstream pathogen factors | Inhalation, thermotolerance, capsule, melanin, fungal stress responses, intracellular survival and morphologic adaptation |
| Upstream host factors | CD4/Th1 competence, macrophage activation, dendritic-cell responses, immunosuppressive drugs and selected autoantibody-mediated immune defects |
| Intermediate | Granulomatous containment or failure, bloodstream dissemination, BBB transit and CNS seeding |
| Downstream | Meningeal inflammation, high CSF fungal burden, impaired CSF dynamics, increased intracranial pressure, hydrocephalus, ischemia and organ-specific lesions |
| Post-treatment downstream branch | Microbiologic clearance with recovery, persistent neurologic injury, culture-positive relapse, or culture-negative inflammatory IRIS |

### Cellular and molecular processes

- **Cells:** alveolar macrophages, monocytes, dendritic cells, neutrophils, CD4 T cells and Th1 cells; CNS endothelial cells, microglia and astrocytes participate in later stages.
- **Subcellular processes:** phagocytosis, phagolysosomal survival, nonlytic escape from phagocytes and endothelial transcytosis. Environmental amoeba–fungus interactions support the hypothesis that some macrophage-survival traits originated outside mammalian hosts (Steenbergen et al., 2001; PMID 11742090; [pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/11742090/)).
- **Metabolism:** melanin synthesis and fungal nutrient/stress adaptation contribute to survival. Host energy, amino-acid or lipid metabolic defects are not primary causes. Ergosterol is therapeutically important because amphotericin B targets fungal membranes, while fluconazole inhibits ergosterol biosynthesis.
- **Molecular profiling:** transcriptomic, proteomic, metabolomic and lipidomic studies are research tools. No host single-cell, spatial-transcriptomic or multi-omic signature is currently validated to diagnose cryptococcosis, predict individual outcome or replace antigen/culture testing.

### Ontology mapping targets

Controlled IDs should be looked up before deposition. Useful labels include:

- **GO biological processes:** defense response to fungus; phagocytosis; macrophage activation; granuloma formation; type 1 immune response; interferon-gamma-mediated signaling pathway; tumor necrosis factor-mediated signaling pathway; transcytosis.
- **GO cellular components:** phagolysosome; extracellular region; host–pathogen interface where supported by the ontology.
- **CL cell types:** alveolar macrophage; monocyte; dendritic cell; CD4-positive alpha-beta T cell; neutrophil; microglial cell; brain microvascular endothelial cell.

---

## 7. Anatomical structures affected

| Level | Structures and pattern |
|---|---|
| Primary organ/portal | Lung, especially alveoli and pulmonary interstitium |
| Principal severe target | Meninges, subarachnoid space and brain; spinal meninges can also be involved |
| Secondary organs | Skin, bone, joints, eye, prostate, lymph nodes, liver, spleen, adrenal glands and other viscera in disseminated disease |
| Tissues | Respiratory epithelium and alveolar tissue; connective tissue in granulomas; leptomeninges; CNS parenchyma and blood vessels; skin and subcutaneous tissue |
| Cells | Alveolar macrophages, monocytes, dendritic cells, lymphocytes, endothelial cells, microglia and other resident CNS cells |
| Subcellular sites | Macrophage phagosome/phagolysosome; extracellular capsular polysaccharide; endothelial transit compartments during experimental BBB crossing |
| Localization/laterality | Meningeal disease is generally diffuse and bilateral. Pulmonary disease may be solitary, multifocal, unilateral or bilateral. Disseminated skin and visceral lesions are multifocal. There is no fixed lateralization |

Suggested UBERON mapping labels include lung, lung alveolus, meninges, brain, cerebrospinal fluid, skin and bone; exact CURIEs require verification.

---

## 8. Temporal development

1. **Exposure/primary infection:** often unrecognized and asymptomatic.
2. **Containment or latency:** may persist without symptoms; the duration in an individual patient is usually unknowable.
3. **Localized pulmonary disease:** can be indolent, incidental or subacute.
4. **Dissemination:** often occurs after new or worsening immunosuppression; serum antigenemia can precede clinically obvious meningitis.
5. **CNS disease:** commonly presents subacutely over days to weeks, although *C. gattii* and immunocompetent-host disease may be more chronic and mass-forming.
6. **Treatment course:** induction is followed by consolidation and, in many hosts, prolonged maintenance. CNS symptoms and intracranial pressure require early, intensive management.
7. **Late course:** recovery, neurologic sequelae, relapse/reinfection, or IRIS.

There is **no validated AJCC-like staging system**. The sequence above is a natural-history framework, not a requirement that every patient pass through every stage. Untreated CNS infection is generally progressive and fatal; localized pulmonary infection in an immunocompetent person can remain stable or resolve.

---

## 9. Inheritance and population epidemiology

### Inheritance

Cryptococcosis is **not inherited**. Autosomal dominant/recessive, X-linked, mitochondrial and polygenic inheritance fields, penetrance, genetic anticipation, germline mosaicism, founder variants, consanguinity and carrier frequency are not applicable.

### Global burden

Using 2020 UNAIDS and programmatic data, Rajasingham and colleagues estimated:

- **152,000 cases annually** of HIV-associated cryptococcal meningitis, with a 95% uncertainty interval of approximately **112,000–194,000**;
- approximately **112,000 deaths annually**, uncertainty interval approximately **79,000–134,000**;
- cryptococcosis accounting for roughly **19% of AIDS-related deaths**.

These estimates concern **HIV-associated cryptococcal meningitis**, not all pulmonary or non-HIV cryptococcosis. Rajasingham et al., 2022; PMID 35961481; [pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/35961481/).

There is no reliable single global prevalence or incidence per 100,000 for all cryptococcosis because:

- pulmonary infection is underdiagnosed;
- many countries lack mandatory reporting;
- risk is highly concentrated in specific immune-compromised populations;
- diagnostic access strongly affects ascertainment.

The often-quoted estimate of more than 600,000 annual deaths in the older 2014 pathogen review is historical and should not replace the updated HIV-associated estimate.

### Geography and demographics

- *C. neoformans* complex disease occurs worldwide.
- *C. gattii* complex disease is important in Australia, Papua New Guinea, parts of Asia, Africa and South America, and in British Columbia, the U.S. Pacific Northwest and California.
- HIV-associated meningitis has its greatest burden in sub-Saharan Africa and parts of Asia.
- Many non-HIV clinical series show male predominance and increasing occurrence with age, but there is no stable universal male:female ratio; HIV epidemiology, occupational exposure and transplant demographics confound these observations.
- No ethnicity has an established, independent germline predisposition suitable for clinical risk annotation.

---

## 10. Diagnostics

### Diagnostic strategy

Diagnosis combines the clinical syndrome and host context with **cryptococcal antigen detection, culture, microscopy and/or histopathology**. There is no standalone genetic or clinical score that replaces microbiologic confirmation.

### Key tests

| Test | Use and interpretation |
|---|---|
| Cryptococcal antigen lateral-flow assay in CSF | Rapid, high-performance first-line test for meningitis; especially valuable where laboratory infrastructure is limited |
| Serum or plasma cryptococcal antigen | Detects disseminated infection and screens selected advanced-HIV populations; a positive result does not by itself establish or exclude meningitis |
| CSF opening pressure | Essential for identifying and managing increased intracranial pressure |
| CSF cell count, protein and glucose | Supportive; pleocytosis can be minimal in advanced HIV, so an apparently bland CSF does not exclude infection |
| CSF fungal culture | Confirms viable infection, permits species identification and susceptibility testing, and is important in suspected relapse or treatment failure |
| India ink microscopy | Rapid but operator- and burden-dependent; less sensitive than antigen testing |
| Blood culture and cultures of other involved sites | Useful in disseminated or extrapulmonary disease |
| Histopathology | Encapsulated, narrow-based budding yeast; Grocott/Gomori methenamine-silver demonstrates fungal forms, mucicarmine highlights capsule, and Fontana–Masson can demonstrate melanin |
| Species identification | Culture-based methods, MALDI-TOF in suitably validated laboratories, and molecular sequencing in reference settings |
| Quantitative CSF culture | Principally a research and early-fungicidal-activity endpoint rather than a routine test everywhere |

The point-of-care antigen assay was clinically validated in HIV-associated meningitis by Jarvis et al., 2011; PMID 21910719; [pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/21910719/). Current testing and treatment algorithms are summarized by WHO ([who.int](https://www.who.int/publications/i/item/9789240052178), 2022) and the 2024 global guideline (PMID 38342197).

### Imaging

- **Chest CT:** nodules, masses, consolidation, cavitation, lymphadenopathy or pleural disease; findings are not specific.
- **Brain MRI:** preferred when structural CNS disease is suspected. Findings can include leptomeningeal enhancement, hydrocephalus, cryptococcomas, dilated Virchow–Robin spaces/gelatinous pseudocysts and infarcts.
- **Normal imaging does not exclude meningitis**, particularly in advanced HIV.
- PET, EEG, EMG and nerve-conduction studies are not routine cryptococcosis diagnostics.

### Genetic and omics testing

- WGS, WES, gene panels, single-gene testing, chromosomal microarray, karyotyping, FISH, mitochondrial testing and repeat-expansion testing are **not recommended to diagnose cryptococcosis**.
- Host immune evaluation may include HIV testing, CD4 count, review of immunosuppression and, in selected unexplained HIV-negative cases, specialized immunodeficiency or autoantibody assessment.
- RNA sequencing, proteomics, metabolomics and epigenomics remain research tools. Fungal sequencing can support outbreak investigation and species/lineage resolution but is not equivalent to host genetic testing.

### Differential diagnosis

- **Subacute meningitis:** tuberculous meningitis, bacterial or viral meningoencephalitis, histoplasmosis, coccidioidomycosis, other endemic mycoses, CNS lymphoma and neoplastic meningitis.
- **Pulmonary nodules or masses:** malignancy, tuberculosis, bacterial abscess and other endemic fungal infections.
- **Disseminated skin lesions:** molluscum contagiosum, histoplasmosis and other disseminated infections.
- **Neurologic deterioration during treatment:** increased intracranial pressure, IRIS, culture-positive relapse, drug toxicity, hydrocephalus and alternative CNS disease.

Serial cryptococcal-antigen titers should not be used alone as a test of cure because antigen can remain detectable after clinical and microbiologic response.

---

## 11. Outcome and prognosis

### Survival and mortality

- Untreated cryptococcal meningitis is almost invariably fatal.
- Prognosis varies substantially by host, fungal burden, CNS complications, species/lineage and access to amphotericin B, flucytosine, repeated lumbar punctures and critical care.
- In the AMBITION-cm randomized trial, 10-week mortality was **24.8%** with single-dose liposomal amphotericin B-based therapy and **28.7%** in the control group; the new regimen met its noninferiority criterion. These selected African trial results should not be interpreted as a universal survival rate (Jarvis et al., 2022; PMID 35320642; [pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/35320642/)).
- No meaningful universal five- or ten-year survival estimate exists for the entire disease spectrum. Many survivors of localized pulmonary infection have an excellent prognosis, while CNS and disseminated disease carry substantial early mortality.

### Morbidity

Potential long-term sequelae include:

- visual impairment or blindness;
- hearing loss;
- cognitive impairment;
- motor deficits, ataxia and cranial neuropathies;
- epilepsy;
- chronic headache;
- disability related to hydrocephalus, infarction or large cryptococcomas.

Disease-specific EQ-5D/SF-36 norms and reliable life-expectancy reductions for survivors are not established.

### Adverse prognostic factors

Commonly reported factors include:

- altered mental status at presentation;
- high CSF fungal burden or very high antigen burden;
- markedly elevated intracranial pressure;
- very low CSF inflammatory-cell response in advanced HIV;
- anemia and severe underlying illness;
- fungemia/dissemination;
- delayed effective therapy or inability to control CSF pressure;
- persistent immunosuppression.

These are prognostic associations, not a validated universal bedside calculator.

### Complications and recovery

Acute complications include coma, hydrocephalus, vision/hearing loss, infarction, respiratory failure, sepsis-like critical illness and antifungal toxicity. Recovery can be complete, particularly in localized disease, but CNS recovery may be prolonged and incomplete. Neurologic rehabilitation, vision/hearing support and management of the underlying immune disorder may be required.

---

## 12. Treatment

Treatment should follow host-specific guidelines. The doses below summarize adult guidance and are not individualized prescribing advice.

### CNS, disseminated or severe pulmonary disease in HIV

WHO’s 2022 preferred induction regimen for adults and adolescents with HIV-associated cryptococcal meningitis is:

- **Liposomal amphotericin B, 10 mg/kg IV as a single dose on day 1**, plus
- **Flucytosine, 100 mg/kg/day orally in four divided doses for 14 days**, plus
- **Fluconazole, 1,200 mg/day orally for 14 days**.

This is followed by consolidation fluconazole—commonly **800 mg/day for eight weeks**—and then maintenance **200 mg/day**, with duration and cessation determined by treatment duration, clinical response, ART status and immune reconstitution. Alternative induction regimens are required when liposomal amphotericin B or flucytosine is unavailable; they generally have practical, toxicity or efficacy disadvantages. See [who.int](https://www.who.int/publications/i/item/9789240052178).

AMBITION-cm found single-dose liposomal amphotericin B noninferior to the previous WHO control regimen, with fewer grade 3 or 4 adverse events (**50.0% versus 62.3%**), supporting simpler induction and reduced amphotericin exposure (PMID 35320642). Earlier trials established the importance of flucytosine-containing fungicidal induction (Day et al., 2013; PMID 23550668; [pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/23550668/)).

### Other hosts

- **Solid-organ transplant recipients:** liposomal amphotericin B plus flucytosine is generally preferred for CNS or severe disease, followed by prolonged fluconazole consolidation/maintenance. Immunosuppression should be reduced cautiously because overly rapid immune restoration can cause IRIS and graft complications.
- **Non-HIV, non-transplant CNS disease:** amphotericin B plus flucytosine is commonly given for a longer induction—often at least four weeks in complicated disease—followed by prolonged fluconazole. Duration is individualized according to clinical, imaging and microbiologic response.
- **Mild-to-moderate localized pulmonary disease:** fluconazole, commonly 400 mg/day for 6–12 months in adults, is frequently used. Selected asymptomatic immunocompetent patients with a small localized lesion may be observed after appropriate assessment.
- ***C. gattii* mass-forming disease:** often needs longer therapy and specialist surgical/infectious-diseases management.

These host-specific approaches are detailed in the 2024 global guideline (PMID 38342197) and, historically, the IDSA guideline (Perfect et al., 2010; PMID 20047480; [pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/20047480/)).

### Intracranial-pressure management

This is a core antifungal-adjunctive treatment, not optional supportive care:

1. Measure CSF opening pressure at lumbar puncture.
2. For symptomatic elevated pressure, remove sufficient CSF to achieve a meaningful pressure reduction—often approximately 50% of a markedly elevated opening pressure or return toward a normal value.
3. Repeat therapeutic lumbar punctures when symptoms and pressure recur; temporary lumbar drainage or a CSF shunt may be necessary for persistent cases.
4. Routine acetazolamide, mannitol and prophylactic corticosteroids are not substitutes for CSF drainage.

Elevated-pressure management is supported by clinical series and guidelines (Graybill et al., PMID 10619732; [pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/10619732/); Rolfes et al., PMID 25057102; [pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/25057102/)).

### ART timing and IRIS

For patients newly starting ART, guidelines generally recommend deferring initiation until approximately **4–6 weeks after starting antifungal therapy**, after clinical stabilization. The COAT trial found higher mortality with ART started at 1–2 weeks than with deferred initiation, particularly in patients with very low CSF inflammation (Boulware et al., 2014; PMID 24886309; [pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/24886309/)).

Routine adjunctive dexamethasone is harmful or unhelpful and should not be used for uncomplicated HIV-associated meningitis; a randomized trial was stopped without benefit and with safety concerns (PMID 26863355; [pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/26863355/)). Corticosteroids may be considered by specialists for selected life-threatening inflammatory complications, not as routine induction therapy.

### Drug toxicities and monitoring

| Drug | Principal concerns |
|---|---|
| Amphotericin B deoxycholate | Nephrotoxicity, hypokalemia, hypomagnesemia, anemia and infusion reactions; requires renal function and electrolyte monitoring |
| Liposomal amphotericin B | Similar toxicities but generally reduced renal and infusion toxicity compared with deoxycholate |
| Flucytosine | Neutropenia and other myelosuppression, hepatotoxicity and gastrointestinal toxicity; monitor blood counts, renal/hepatic function and concentrations where available |
| Fluconazole | Hepatotoxicity, QT prolongation and clinically important CYP-mediated drug interactions, especially at high doses |

There is no established pharmacogenomic test that routinely selects cryptococcosis therapy.

### Surgery and rehabilitation

- Ventriculoperitoneal or another appropriate CSF shunt for refractory hydrocephalus/intracranial hypertension.
- Resection or drainage of selected obstructive, compressive or diagnostically uncertain cryptococcomas.
- Pulmonary surgery when malignancy cannot be excluded or for selected persistent/complicated focal lesions.
- Physical, occupational, cognitive, visual and auditory rehabilitation according to residual deficits.

### Experimental and advanced therapeutics

No gene therapy, CRISPR treatment, stem-cell therapy, CAR-T therapy, RNA therapeutic, licensed vaccine or pathogen-targeted monoclonal antibody is standard care. New antifungal agents and vaccine candidates remain investigational; no unverified clinical-trial identifier is asserted here.

**NCIT mapping labels for later controlled lookup:** liposomal amphotericin B therapy; amphotericin B therapy; flucytosine therapy; fluconazole therapy; therapeutic lumbar puncture; ventriculoperitoneal shunt; antiretroviral therapy.

---

## 13. Prevention

### Primary prevention

- Prevent advanced immunosuppression through HIV testing, linkage to care and effective ART.
- No licensed cryptococcal vaccine exists.
- Avoiding heavy exposure to bird-droppings-contaminated dust or disturbed soil may be reasonable for profoundly immunocompromised people, but the effectiveness of specific environmental avoidance measures has not been quantified.
- Routine primary fluconazole prophylaxis for every immunocompromised person is not recommended in low-prevalence settings because of limited benefit, cost, drug interactions and resistance concerns.
- Routine pet removal or avoidance of all outdoor activity is not supported; ordinary acquisition is environmental, not direct pet-to-human transmission.

### Secondary prevention: screening and early treatment

WHO recommends reflex cryptococcal-antigen screening for ART-naive adults and adolescents with advanced HIV, particularly when:

- **CD4 count is below 100 cells/µL**, and
- screening may be considered at **CD4 100–200 cells/µL**, according to prevalence and program context.

A positive screening result requires prompt assessment for meningitis, including lumbar puncture when feasible and clinically indicated. Patients with asymptomatic antigenemia and no CNS disease receive guideline-directed preemptive fluconazole-based therapy; those with meningitis receive full CNS treatment. General-population, newborn, carrier, prenatal and cascade genetic screening are not applicable.

### Tertiary prevention

- Ensure adequate induction, consolidation and maintenance therapy.
- Measure and treat elevated intracranial pressure.
- Monitor renal function, electrolytes, blood counts and hepatic function.
- Maintain secondary fluconazole prophylaxis until guideline criteria for stopping are met. NIH guidance generally requires at least one year of treatment, clinical stability, sustained ART response with suppressed HIV RNA and CD4 recovery—commonly **at least 100 cells/µL for at least three months**—while guideline details vary ([clinicalinfo.hiv.gov](https://clinicalinfo.hiv.gov/en/guidelines/hiv-clinical-guidelines-adult-and-adolescent-opportunistic-infections/cryptococcosis?view=full)).
- Investigate recurrence to distinguish relapse, reinfection and IRIS.
- Prevent disability through neurologic, visual, auditory and cognitive follow-up.

Genetic counseling and reproductive carrier counseling are not relevant unless a separate inherited immunodeficiency is discovered.

---

## 14. Other species and natural disease

### Naturally affected species

Natural cryptococcosis occurs in:

- domestic cats and dogs;
- koalas and other marsupials;
- ferrets and other small mammals;
- horses, goats, sheep, camelids and other livestock;
- selected wildlife and marine mammals.

Cats often develop nasal/sinus, cutaneous, ocular or CNS disease. Dogs can develop disseminated or CNS-predominant infection. Koalas are particularly notable for severe *C. gattii*-associated respiratory and systemic disease. Animals can act as sentinels for environmental fungal activity.

### Comparative pathology

Shared features across mammals include environmental acquisition, pulmonary entry, granulomatous inflammation and CNS dissemination. Differences in organ tropism, inflammatory response and outcome reflect host immunity, species and fungal lineage.

### Transmission and zoonotic potential

Cryptococcosis is **not conventionally considered a directly zoonotic infection**. Humans and animals usually acquire it independently from shared environmental reservoirs. An infected cat, dog or koala should not be represented as the usual source of human infection.

No NCBITaxon or breed-ontology identifiers are supplied here because they were not verified in the retrieved sources.

---

## 15. Model organisms and experimental systems

| Model | Disease features reproduced | Main limitations and applications |
|---|---|---|
| Inbred mice, using intranasal/pulmonary or intravenous inoculation | Pulmonary infection, dissemination, CNS fungal burden, granulomatous inflammation, survival and antifungal response | Outcome depends strongly on mouse strain, fungal strain, inoculum and route; mouse immunity and cryptococcoma formation do not fully reproduce human HIV-associated meningitis |
| Immunosuppressed or immune-gene-manipulated mice | Effects of CD4/T-cell, interferon-γ, TNF, macrophage and other immune pathways | Useful for causal immune experiments, but host knockouts are not models of a human inherited cryptococcosis gene |
| Immunosuppressed rabbit CNS models | Meningitis, CSF infection and antifungal CNS pharmacology | Resource-intensive; limited immunologic diversity |
| Zebrafish embryos/larvae | Live imaging of phagocyte–fungus interactions and early dissemination | Larvae lack the complete adult mammalian immune and CNS context |
| *Galleria mellonella* | High-throughput fungal virulence and antifungal screening | No adaptive immunity or human meningitis; temperature and inoculum conditions require careful control |
| *Caenorhabditis elegans* and environmental amoebae | Fungal killing/persistence and evolutionarily conserved phagocyte interactions | Do not model human organ disease; amoebae are particularly useful for studying environmental selection of virulence traits |
| Human monocyte-derived macrophages and macrophage cell lines | Phagocytosis, intracellular replication, nonlytic escape and fungal gene function | Cannot reproduce tissue architecture, systemic immunity or CSF pressure |
| Brain microvascular endothelial and BBB co-culture systems | Adhesion, transcytosis and contributions of fungal enzymes | Demonstrate possible routes, not their quantitative importance in patients |
| Fungal knockout/complementation strains | Capsule, melanin, urease, protease, thermotolerance and signaling-pathway functions | Establish pathogen-gene mechanisms in vitro or in animals; they are not human causal variants |

**Overall assessment:** mammalian pulmonary/CNS models reproduce important components of human infection and are indispensable for antifungal development, but no single model captures advanced-HIV immunosuppression, human CSF dynamics, high intracranial pressure, ART-related IRIS and long-term neurologic disability simultaneously. Human trial and cohort evidence should therefore take precedence for clinical annotations, with animal and in-vitro studies explicitly labeled as mechanistic evidence.

---

## Knowledge-base deposition cautions

1. **Causal gene:** none; do not convert fungal virulence genes or weak host candidate associations into human causal-gene annotations.
2. **Phenotype frequencies:** use syndrome- and host-specific human cohorts before assigning numerical HPO frequencies; “common in CNS disease” cannot be applied to all cryptococcosis.
3. **Mechanistic evidence:** label BBB transit, Trojan-horse entry and several fungal virulence pathways as animal/in-vitro supported where appropriate.
4. **Epidemiology:** keep the 2020-derived HIV-associated meningitis estimate separate from non-HIV and pulmonary disease.
5. **Treatment:** distinguish WHO HIV guidance, host-specific 2024 global recommendations and historical IDSA regimens.
6. **Ontology identifiers:** only **MONDO:0005724 (cryptococcosis)** was verified in the retrieved material. HPO, GO, CL, UBERON, CHEBI, NCIT, NCBITaxon and HGNC CURIEs should be added only after direct controlled-vocabulary lookup.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 20 |
| Resolved | 19 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| References weighed for topical relevance | 19 |
| On topic | 7 |
| Off topic | 1 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `PMID:38342197` (5 mentions) - Identifier did not resolve to a record

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:35961481` (2 mentions) - Slugging: TikTok(TM) as a source of a viral "harmless" beauty trend.
  - shared terms: patient, human

Weighed against this report's own most characteristic terms: `disease`, `cns`, `pulmonary`, `host`, `fungal`, `cryptococcosis`, `meningitis`, `infection`, `clinical`, `hiv`, `treatment`, `ncbi`, `immune`, `cell`, `pressure`, `patient`, `environmental`, `response`, `human`, `advanced`.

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

- `ORPHA:1546` (1 mention), reported as "Orphanet"
- `DOID:12053` (1 mention), reported as "Disease Ontology"

1 of 3 terms resolved to a current term; the rest could not be looked up either way.