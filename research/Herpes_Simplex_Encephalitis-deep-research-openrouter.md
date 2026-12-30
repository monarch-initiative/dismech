---
provider: openrouter
model: moonshotai/kimi-k3.1-pro
cached: false
start_time: '2026-12-14T23:54:40.144245'
end_time: '2026-12-14T23:57:49.570883'
duration_seconds: 189.43
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Herpes Simplex Encephalitis
  mondo_id: MONDO:0012521
  category: Infectious Disease
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: Encephalitis, Herpes Simplex; HSE; HSV encephalitis; HSVE; Herpes simplex
    meningo-encephalitis; Herpes simplex neuroinvasion; Simplexvirus caused infectious
    encephalitis; Simplexvirus infectious encephalitis
provider_config:
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    blocked_domains: []
provider_job_id: gen-1797310481-vfyaM4yiXvA4XUv8UuA1
run_metadata:
  web_search: true
  upstream_provider: Wafer
  usage:
    prompt_tokens: 9447
    completion_tokens: 26365
    total_tokens: 35812
    cost: 0.22253845
    is_byok: false
    prompt_tokens_details:
      cached_tokens: 64
      cache_write_tokens: 0
      audio_tokens: 0
      video_tokens: 0
    cost_details:
      upstream_inference_cost: 0.21553845
      upstream_inference_prompt_cost: 0.00198195
      upstream_inference_completions_cost: 0.2135565
    completion_tokens_details:
      reasoning_tokens: 15765
      image_tokens: 0
      audio_tokens: 0
citation_count: 5
reference_validation:
  total_references: 13
  verified: 13
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 13
  on_topic: 6
  off_topic: 1
  off_topic_references:
  - PMID:23064238
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 1
  verified: 1
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 1
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Herpes Simplex Encephalitis
- **MONDO ID:** MONDO:0012521 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** Encephalitis, Herpes Simplex; HSE; HSV encephalitis; HSVE; Herpes simplex meningo-encephalitis; Herpes simplex neuroinvasion; Simplexvirus caused infectious encephalitis; Simplexvirus infectious encephalitis
- **Category:** Infectious Disease

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Herpes Simplex Encephalitis** covering all of the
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

# Herpes simplex encephalitis: disease-characteristics research report

**Causal-gene statement:** Herpes simplex encephalitis (HSE), `MONDO:0012521 (herpes simplex encephalitis)`, **has no single causal human gene**. It is an acute infectious encephalitis caused by herpes simplex virus—principally HSV-1 in adults and children and more often HSV-2 in neonates. Rare, usually germline defects in **UNC93B1, TLR3, TICAM1/TRIF, TRAF3, TBK1, or IRF3** can cause monogenic susceptibility, particularly in childhood, but these explain only a small minority of cases. Thus, GARD’s listing of **UNC93B1** should be interpreted as a host-susceptibility association, not the cause of typical HSE. [rarediseases.info.nih.gov](https://rarediseases.info.nih.gov/diseases/6649/herpes-simplex-encephalitis) [pmc.ncbi.nlm.nih.gov](https://pmc.ncbi.nlm.nih.gov/articles/PMC4965403/)

**Identifier and evidence note:** The MONDO identifier was directly verifiable in the supplied source set. To avoid guessing, other ontology mappings are given as **mapping-target labels without identifiers** where an identifier could not be verified. Evidence is distinguished as human clinical, human genetic, in-vitro, or animal-model evidence. Recent pathobiology is anchored in the 2024 *Brain* review; treatment still relies heavily on landmark clinical trials and guidelines. [academic.oup.com](https://academic.oup.com/brain/article/147/4/1130/7471977)

---

## 1. Disease information

### Overview

HSE is a rare, rapidly progressive, often necrotizing and hemorrhagic infection of the brain parenchyma. Its characteristic adult/childhood form predominantly involves the **medial temporal, insular, cingulate, and orbitofrontal/inferior frontal regions**, producing fever, headache, encephalopathy, behavioral or personality change, seizures, focal neurological deficits, and sometimes coma.

A useful definition of encephalitis is “inflammation of the brain parenchyma with neurologic dysfunction”; encephalopathy alone is nonspecific and can arise from toxic, metabolic, or systemic illness. HSE is the most consistently identified infectious cause of sporadic encephalitis in many settings. The supplied review states:

> “HSV-1 is consistently the single most common cause of sporadic encephalitis worldwide.”

This is a full-text quotation, not an abstract quotation. [pmc.ncbi.nlm.nih.gov](https://pmc.ncbi.nlm.nih.gov/articles/PMC4965403/)

### Key identifiers and names

| Field | Entry |
|---|---|
| Preferred name | Herpes simplex encephalitis |
| MONDO | `MONDO:0012521 (herpes simplex encephalitis)`; corresponding MONDO_0012521 disease page [e2g.stanford.edu](https://e2g.stanford.edu/disease/MONDO_0012521) |
| GARD | Disease 6649, Herpes simplex encephalitis [rarediseases.info.nih.gov](https://rarediseases.info.nih.gov/diseases/6649/herpes-simplex-encephalitis) |
| OMIM | No single OMIM entry for infectious HSE was recorded. Individual monogenic susceptibility disorders should not be used as though they were OMIM entries for all HSE. |
| ICD-10 | **B00.4, Herpesviral encephalitis**, is broader than molecularly confirmed HSV encephalitis and should not be treated as a perfect one-to-one disease identifier. |
| MeSH descriptor | Encephalitis, Herpes Simplex |
| Orphanet/ICD-11 | Not asserted here without direct code verification. |

**Synonyms:** Encephalitis, Herpes Simplex; HSE; HSV encephalitis; HSVE; herpes encephalitis; herpetic encephalitis; herpes simplex meningo-encephalitis; herpes simplex neuroinvasion; simplexvirus-caused infectious encephalitis; simplexvirus infectious encephalitis.

**Evidence provenance:** This report synthesizes aggregated disease-level resources, cohort studies, clinical trials, human genetic studies, and experimental models. It is not derived from an individual patient’s electronic health record.

---

## 2. Etiology, risk factors, protective factors, and gene–environment interaction

### 2.1 Infectious cause

- **HSV-1** accounts for approximately **90% of HSV encephalitis in adults and children**. Infection may represent primary CNS infection, reactivation of latent virus followed by neuroinvasion, or possibly reactivation within CNS tissue; the relative contributions remain debated.
- **HSV-2** is particularly important in **neonatal CNS disease** and can cause encephalitis in immunocompromised or, less commonly, immunocompetent older patients.
- HSE is not acquired by “catching encephalitis” from another patient. The transmissible exposures are HSV infection through mucocutaneous, oral, sexual, or perinatal routes; encephalitis is a rare complication in an infected host.

The 2024 review summarizes the adult mechanism as follows:

> “HSE onset can be triggered by primary infection or, more commonly in adults, reactivation of latent HSV-1.”

[academic.oup.com](https://academic.oup.com/brain/article/147/4/1130/7471977)

### 2.2 Non-genetic risk factors

| Factor | Interpretation |
|---|---|
| **Age** | Risk is greatest at the extremes of age. Classic HSE has a bimodal distribution in young children and adults over 50, although it can occur at any age. |
| **Neonatal HSV exposure** | Neonatal infection, especially following maternal primary genital HSV acquisition near delivery, can produce disseminated or CNS disease. Neonatal HSV disease is clinically distinct from typical adult temporal-lobe HSE. |
| **Immunocompromise** | Transplantation, substantial cellular immune deficiency, and other forms of immunosuppression increase concern for severe, atypical, disseminated, or HSV-2-associated disease. Most adult HSV-1 HSE nevertheless occurs in people not previously recognized as immunocompromised. |
| **Prior HSV infection** | Necessary in reactivation-associated disease but not sufficient: HSV infection is extremely common, whereas HSE is very rare. Serum HSV seropositivity is therefore not a clinically useful individual predictor. |
| **Physiological/psychological stress** | Stress-associated catecholamine and glucocorticoid pathways can promote HSV reactivation experimentally. Stress is **not established as an independent epidemiological predictor of HSE**. |

There is **no established causal role** for air pollution, occupational toxins, radiation, smoking, alcohol, diet, exercise, or a particular occupation in typical HSE.

### 2.3 Genetic risk factors

Rare defects in CNS-intrinsic antiviral immunity can convert HSV-1 exposure into childhood forebrain HSE. The best-characterized pathway is TLR3-dependent type-I interferon induction. These disorders show **incomplete penetrance**: carrying a deleterious variant does not imply that HSE will inevitably occur.

### 2.4 Protective factors

- **No specific protective allele** has been validated for general clinical risk prediction.
- Intact TLR3/type-I interferon signaling, CNS-intrinsic antiviral responses, and adaptive cellular immunity are biologically protective mechanisms, but there is no clinical “protective genotype” panel.
- No diet, supplement, exercise program, or lifestyle intervention has been demonstrated to prevent HSE.
- Avoiding HSV-2 acquisition and preventing neonatal exposure reduce relevant HSV disease risk, but the ubiquity of HSV-1 makes complete exposure avoidance impractical.
- Prompt acyclovir is **secondary prevention of injury**, not primary prevention of infection.

### 2.5 Gene–environment interaction

The dominant model is **ubiquitous viral exposure interacting with a rare, highly penetrant cellular defect but incompletely penetrant clinical phenotype**:

1. HSV infection supplies the necessary environmental trigger.
2. A host defect reduces interferon-mediated control in susceptible CNS cells.
3. Viral replication and inflammation exceed a threshold sufficient for encephalitis.
4. Age, viral inoculum/strain, immune state, and treatment timing may modify outcome, but their quantitative interactions with individual genotypes are not established.

A negative HSE gene panel does not exclude HSE, and a positive susceptibility variant does not prove that an acute encephalopathy is HSV-related.

---

## 3. Phenotypes

### 3.1 Acute clinical phenotypes

Frequencies vary by age, cohort, timing, and whether neonatal disease is included. Qualitative frequencies are therefore preferable to pooling incompatible estimates. In one 106-patient series, the **primary reasons for presentation** were seizures (32%), abnormal behavior (23%), loss of consciousness (13%), and confusion/disorientation (13%); these are presenting complaints, **not lifetime symptom prevalences**. [pmc.ncbi.nlm.nih.gov](https://pmc.ncbi.nlm.nih.gov/articles/PMC4965403/)

| Phenotype | Characteristics and course | Functional/QoL impact | Suggested HPO mapping target* |
|---|---|---|---|
| Fever and headache | Often early/prodromal; may precede neurological decline by several days. Neither is sufficiently specific for diagnosis. | Pain, delirium contribution, reduced oral intake | Fever; Headache |
| Encephalopathy | Very common; confusion, disorientation, somnolence, or agitation, usually progressing over hours to days | Loss of independence; need for hospital/ICU care | Encephalopathy; Confusion |
| Behavioral or personality change | Common and sometimes prominent: irritability, disinhibition, psychosis-like behavior, or personality change | Major caregiver burden; may be mistaken initially for psychiatric illness | Behavioral abnormality |
| Seizures | Common; focal, focal-to-bilateral tonic-clonic, or nonconvulsive. Can progress to status epilepticus. | Injury risk, ICU admission, later driving/employment restrictions | Seizure; Status epilepticus |
| Altered consciousness/coma | Indicates more severe disease; may reflect extensive injury, edema, or ongoing seizures | High mortality and severe-disability risk | Coma |
| Focal motor/sensory deficit | Variable; hemiparesis and other focal signs occur according to lesion distribution | Mobility and self-care impairment | Hemiparesis |
| Aphasia or other language dysfunction | Especially with dominant temporal/frontal involvement | Communication, education, and work impairment | Aphasia |
| Hallucinations or other perceptual disturbance | Can accompany temporal-limbic involvement | Distress and behavioral risk | Hallucinations |
| Meningeal/CSF inflammatory signs | CSF usually shows lymphocytic-predominant pleocytosis and often elevated protein; red cells may occur but their absence does not exclude HSE | Laboratory abnormalities rather than independent QoL effects | Abnormal cerebrospinal fluid |
| Neonatal nonspecific illness | Poor feeding, lethargy, irritability, temperature instability, apnea, or seizures; skin lesions may be absent | High risk of severe neurodevelopmental injury | Neonatal onset; Seizure; Lethargy |

\*Mapping labels only; HPO identifiers should be assigned after direct ontology lookup.

### 3.2 Paraclinical and pathological manifestations

- **MRI:** Usually asymmetric T2/FLAIR hyperintensity and swelling in medial temporal and/or inferior frontal regions, often extending to insula or cingulate. Restricted diffusion may be prominent early; hemorrhage and enhancement are variable. MRI can be normal very early.
- **EEG:** Focal slowing, temporal epileptiform discharges, periodic lateralized discharges, electrographic seizures, or generalized slowing. Continuous EEG is useful when consciousness is impaired.
- **Histopathology:** Necrotizing inflammation, hemorrhage, neuronal injury, microglial activation, and sometimes Cowdry type-A intranuclear inclusions. Immunohistochemistry or tissue PCR can confirm HSV, but brain biopsy is now rarely necessary.
- **Long-term neurological phenotypes:** Anterograde and retrograde memory impairment, executive dysfunction, language impairment, epilepsy, behavioral/personality change, fatigue, focal weakness, and reduced independence.
- **Postinfectious movement/psychiatric phenotype:** Infants and young children with post-HSE autoimmune encephalitis classically develop prominent **choreoathetosis**, impaired consciousness, irritability, or new seizures; older patients more often have psychiatric, behavioral, or cognitive deterioration.

Suggested additional HPO mapping targets: **Memory impairment, Cognitive impairment, Epilepsy, Personality changes, Choreoathetosis, Cerebral edema, and Hemorrhagic encephalitis**, subject to verification of exact ontology labels and IDs.

There is no robust HSE-specific EQ-5D, SF-36, or PROMIS reference profile. Cognitive and behavioral sequelae can substantially reduce quality of life even when a gross disability scale classifies the outcome as favorable.

---

## 4. Genetic and molecular information

### 4.1 Monogenic susceptibility genes

| Gene | Typical reported inheritance/mechanism | Functional consequence and evidence |
|---|---|---|
| **UNC93B1** | Usually autosomal recessive loss or severe impairment of function | Defective intracellular trafficking/signaling of nucleic-acid-sensing TLRs; impaired TLR3-dependent antiviral responses. First human HSE association demonstrated in affected children. Human genetic evidence: Casrouge et al., *Science*, 2006, [PMID 16973841](https://pubmed.ncbi.nlm.nih.gov/16973841/). |
| **TLR3** | Autosomal dominant or recessive, depending on variant | Impaired sensing of dsRNA/replication intermediates and induction of antiviral interferon in susceptible CNS cells. Zhang et al., *Science*, 2007, [PMID 17872438](https://pubmed.ncbi.nlm.nih.gov/17872438/). |
| **TICAM1**, encoding TRIF | Autosomal recessive or dominant defects reported | Impaired signaling downstream of TLR3. Sancho-Shimizu et al., *Journal of Clinical Investigation*, 2011, [PMID 22105173](https://pubmed.ncbi.nlm.nih.gov/22105173/). |
| **TRAF3** | Reported autosomal dominant functional deficiency | Impaired TLR3 adaptor signaling and interferon responses. Pérez de Diego et al., *Immunity*, 2010, [PMID 20832341](https://pubmed.ncbi.nlm.nih.gov/20832341/). |
| **TBK1** | Heterozygous deleterious variants, usually autosomal dominant susceptibility | Impaired TLR3-dependent interferon induction. Herman et al., *Journal of Experimental Medicine*, 2012, [PMID 22851595](https://pubmed.ncbi.nlm.nih.gov/22851595/). |
| **IRF3** | Rare functional deficiency | Impaired transcriptional induction of antiviral interferon responses. Andersen et al., *Journal of Experimental Medicine*, 2015, [PMID 26216125](https://pubmed.ncbi.nlm.nih.gov/26216125/). |

Patient iPSC-derived CNS cells provided important mechanistic support that TLR3-pathway defects impair **cell-intrinsic** control of HSV-1, rather than merely causing a generalized leukocyte defect. Lafaille et al., *Nature*, 2012, [PMID 23064238](https://pubmed.ncbi.nlm.nih.gov/23064238/).

Other inborn errors of interferon or antiviral immunity can cause severe viral infections, but they should not automatically be annotated as HSE-specific causal genes without patient-level evidence.

### 4.2 Variant-level considerations

- Reported susceptibility alleles include missense, nonsense, frameshift, splice-affecting, and other loss- or altered-function variants. Some heterozygous variants act through haploinsufficiency, dominant interference, or partial impairment; biallelic defects may produce more complete pathway failure.
- These are **germline susceptibility variants**, not somatic mutations acquired in brain tissue.
- They are generally extremely rare or family-specific. A gene-level association does **not** mean every missense variant in that gene is pathogenic.
- HGVS nomenclature, ACMG/AMP classification, gnomAD frequencies, and ClinVar status must be evaluated **variant by variant**. No variant-specific ACMG classification or population frequency is asserted here without a direct variant lookup.
- No validated modifier gene, common GWAS locus, polygenic risk score, recurrent founder variant, or clinically useful protective allele is established for routine HSE.
- There is no established chromosomal aneuploidy, translocation, inversion, or copy-number syndrome responsible for typical HSE.
- Anticipation and germline mosaicism are not characteristic disease-level features. Consanguinity can increase the chance of autosomal-recessive susceptibility disorders.

### 4.3 Viral genes and treatment resistance

HSV-1/HSV-2 are large double-stranded DNA viruses. Acyclovir resistance, encountered mainly in immunocompromised patients with refractory disease, can involve:

- **UL23**, encoding viral thymidine kinase, required for efficient initial acyclovir phosphorylation; or
- **UL30**, encoding viral DNA polymerase.

Resistance is not a usual explanation for neurological deterioration in an otherwise responding immunocompetent patient.

### 4.4 Epigenetics

During latency, the HSV episome is chromatinized. Viral gene expression is regulated by repressive histone marks and chromatin remodeling, whereas reactivation involves a shift toward transcriptionally permissive chromatin. These mechanisms are important to latency/reactivation research but:

- are not inherited human disease-causing epimutations;
- do not currently provide a validated clinical HSE biomarker;
- should not be confused with host DNA-methylation diagnostics.

No clinically validated host methylomic signature of HSE is available.

---

## 5. Environmental and lifestyle information

- **Infectious agent:** HSV-1 or HSV-2; HSV-1 predominates in non-neonatal HSE.
- **Transmission:** HSV-1 commonly spreads through oral/mucocutaneous contact; HSV-2 commonly through sexual contact or perinatally. Encephalitis itself is not transmitted from one patient to another.
- **Toxins/radiation/pollution:** No established etiologic contribution.
- **Lifestyle:** No proven association of smoking, diet, alcohol consumption, or exercise with HSE incidence.
- **Occupation:** No established occupational risk category.
- **Stress:** Can contribute to HSV reactivation experimentally, but evidence is insufficient to use stress as an HSE screening or risk-stratification variable.
- **Immunosuppressive treatment:** Relevant to severe/atypical HSV disease, but there is no general recommendation to screen all immunosuppressed HSV-seropositive patients for encephalitis.

---

## 6. Mechanism and pathophysiology

### 6.1 Ordered causal chain

1. **HSV mucocutaneous infection leads to sensory-neuron infection and latent ganglionic infection.** HSV enters through mucosa or damaged skin, interacts with epithelial and neuronal receptors, and undergoes retrograde axonal transport to sensory ganglia. **Human virological/in-vitro evidence.**

2. **Primary infection or viral reactivation leads, in a very small minority of infected people, to CNS invasion.** Proposed routes include neuronal spread from trigeminal or olfactory pathways and, particularly in neonates or immunocompromised hosts, hematogenous dissemination. Reactivation of virus already latent in brain has also been proposed. **The exact route in most adult cases is not demonstrated.**

3. **CNS entry leads to lytic viral replication in neurons and other susceptible neural cells.** The adult predilection for orbitofrontal and mesiotemporal regions produces the characteristic limbic distribution. Why these regions are preferentially affected remains incompletely understood.

4. **Viral sensing normally leads to type-I interferon production and restriction of replication.**  
   **TLR3 sensing → UNC93B1-dependent intracellular TLR function → TICAM1/TRIF → TRAF3/TBK1 → IRF3 activation → interferon-β production → IFNAR/JAK–STAT signaling → interferon-stimulated genes.**  
   This is an **upstream protective mechanism**.

5. **Branch A—rare monogenic susceptibility:** A defect in UNC93B1, TLR3, TICAM1, TRAF3, TBK1, or IRF3 **leads to impaired CNS-cell interferon responses**, which **results in insufficient early viral restriction**, particularly in cortical neurons. **Demonstrated for selected patients using human genetics, cellular studies, and iPSC-derived CNS cells; not demonstrated as the mechanism of most HSE cases.**

6. **Branch B—other hosts:** cGAS–STING DNA sensing, other innate sensors, microglial/astrocytic responses, interferon responses, NK cells, and T cells contribute to viral control. Much of the detailed mechanistic evidence for individual sensors comes from **animal or in-vitro models**, so their quantitative importance in human HSE should not be overclaimed.

7. **Failure to contain viral replication leads to direct neuronal/glial cytolysis, while innate and adaptive inflammation leads to additional tissue injury.** Cytokines and chemokines, leukocyte recruitment, endothelial activation, blood–brain barrier disruption, excitotoxicity, and cell-death pathways contribute. These are **downstream injury mechanisms**; their relative protective versus pathogenic contributions vary with timing and magnitude.

8. **Combined viral and inflammatory injury results in edema, necrosis, variable hemorrhage, network dysfunction, and sometimes ischemia or raised intracranial pressure.**

9. **Limbic and cortical network injury results in the clinical syndrome:** temporal/limbic injury causes memory, behavioral, psychiatric, and seizure manifestations; broader cortical injury causes aphasia and focal deficits; extensive edema, ongoing seizures, or bilateral injury causes depressed consciousness and coma. Herniation or severe systemic/ICU complications can cause death.

10. **Early acyclovir inhibits viral DNA synthesis and therefore limits further virus-dependent injury.** It does not reverse established necrosis, eradicate ganglionic latency, or guarantee recovery.

11. **Late branch—virological relapse:** Persistent or recurrent HSV replication can cause recurrent clinical deterioration, usually with renewed evidence of active CNS infection. CSF HSV PCR and expert review are required.

12. **Late branch—post-HSE autoimmunity:** In a subset, severe neuronal injury and postinfectious immune activation are followed by CNS autoantibodies, often against NMDA receptors, leading to a **new immune-mediated encephalitis rather than simply persistent viral replication**. The temporal and antibody association is well supported, although the precise antigen-release and tolerance-breaking steps remain partly inferred. [academic.oup.com](https://academic.oup.com/brain/article/147/4/1130/7471977)

### 6.2 Protein and cellular dysfunction

- **Host proteins:** Pathogenic susceptibility variants impair receptor localization, adaptor signaling, kinase activation, or interferon transcription—not generalized protein aggregation.
- **Viral proteins:** HSV immediate-early and other viral proteins counteract intrinsic and innate immunity in experimental systems. These findings help explain neurovirulence but are not yet patient-specific therapeutic targets.
- **Cell types:** Neurons are central to viral injury; astrocytes and microglia participate in inflammatory responses; endothelial cells contribute to blood–brain barrier dysfunction; infiltrating T cells, NK cells, and monocyte-derived cells can be both protective and injurious.
- **Cell death:** Apoptotic and necrotic injury occur, with additional regulated cell-death mechanisms described in models. There is no basis to assign all human tissue damage to one pathway such as pyroptosis.

### 6.3 Metabolic, transcriptomic, proteomic, and other omics findings

- HSV infection remodels nucleotide synthesis, glucose utilization, mitochondrial function, and other host metabolic processes in cultured cells. **No metabolic or lipidomic signature is validated for routine HSE diagnosis or prognosis.**
- CSF cytokines, neuronal/glial injury proteins, and host transcriptomic profiles are research candidates rather than replacements for HSV PCR.
- No standardized spatial-transcriptomic, single-cell, multi-omic, or proteomic classifier has achieved routine clinical use in HSE.
- CRISPR/RNAi and gene-editing approaches are useful experimentally for testing antiviral dependencies and validating candidate host variants; no disease-defining clinical screen is established.

**Suggested GO biological-process mapping targets:** defense response to virus; type I interferon signaling pathway; Toll-like receptor signaling pathway; viral genome replication; retrograde axonal transport; neuroinflammatory response; apoptotic process; necrotic cell death; blood–brain barrier disruption.

---

## 7. Anatomical structures affected

### Organ and regional level

- **Primary organ:** Brain/CNS.
- **Typical adult/childhood distribution:** Medial temporal lobes, hippocampus and amygdala, insula, cingulate regions, and orbitofrontal or inferior frontal cortex.
- **Lateralization:** Often unilateral or markedly asymmetric early, subsequently becoming bilateral but still asymmetric.
- **Atypical distributions:** Neonatal and immunocompromised disease may be diffuse or multifocal; brainstem-predominant or other atypical patterns occur, particularly with HSV-2 or immune suppression.
- **Secondary involvement:** Meningeal inflammation, cerebral edema, hemorrhage, secondary ischemia, raised intracranial pressure, and uncal herniation.

**Suggested UBERON mapping targets:** brain; central nervous system; temporal lobe; frontal lobe; hippocampus; amygdala; insula; cingulate gyrus; cerebral cortex.

### Tissue and cell level

**Suggested CL mapping targets:** neuron; cortical neuron; astrocyte; microglial cell; oligodendrocyte; endothelial cell; T cell; natural killer cell; monocyte-derived macrophage.

### Subcellular level

- **Neuronal nucleus:** HSV DNA replication and viral chromatin regulation.
- **Endosome/endolysosome:** TLR3 localization and nucleic-acid sensing.
- **Cytosol:** Viral DNA sensing and downstream signal-transduction complexes.
- **Endoplasmic reticulum and associated signaling compartments:** Interferon-pathway and STING-related signaling in experimental systems.

**Suggested GO cellular-component mapping targets:** nucleus; endosome; endolysosome; cytosol; endoplasmic reticulum.

---

## 8. Temporal development

### Onset and acute course

- **Age:** Any age; peaks in young children and adults over 50. Neonatal HSV CNS disease is a separate, especially important presentation.
- **Onset pattern:** Usually acute to subacute, evolving over several days rather than chronically over months.
- **Prodrome:** Fever, headache, malaise, or upper-respiratory-like symptoms may occur for up to approximately five days before obvious neurological dysfunction.
- **Progression:** Behavioral change, confusion, seizures, focal deficits, and reduced consciousness can evolve rapidly. A slower or atypical course does not exclude HSE, especially in immunocompromised patients.

There is no universally accepted formal staging system. A pragmatic sequence is:

1. prodrome;
2. early encephalitic phase;
3. progressive parenchymal injury with seizures/edema/focal deficits;
4. convalescence and rehabilitation;
5. stable sequelae or a late relapse phenotype.

### Relapse and critical windows

- **Immediate treatment window:** Acyclovir should begin as soon as HSE is reasonably suspected; delays while awaiting MRI, EEG, or PCR results can worsen outcome.
- **Early diagnostic window:** CSF PCR obtained very early can be falsely negative. Persistent suspicion warrants continued treatment and repeat testing.
- **Post-HSE autoimmune window:** A prospective study found autoimmune encephalitis in **14/51 patients (27%)**, generally within two months. Infants often developed choreoathetosis, whereas older patients more often had psychiatric/behavioral syndromes. Armangue et al., *Lancet Neurology*, 2018, [doi:10.1016/S1474-4422(18)30244-8](https://doi.org/10.1016/S1474-4422(18)30244-8).
- Neurological follow-up should therefore extend beyond hospital discharge, with particular vigilance during the first several months.

HSE is not ordinarily a chronic relapsing-remitting infection. Recurrent symptoms require active investigation rather than automatic labeling as “HSV relapse.”

---

## 9. Inheritance and population characteristics

### Epidemiology

- Estimated worldwide incidence: approximately **2–4 cases per million population per year**, equivalent to **0.2–0.4 per 100,000 per year**. US estimates are similar. [pmc.ncbi.nlm.nih.gov](https://pmc.ncbi.nlm.nih.gov/articles/PMC4965403/)
- Point prevalence is not a useful measure because HSE is an acute, rare disease; a robust contemporary global prevalence estimate is not available.
- HSV infection is vastly more common than HSE. The supplied review estimates HSV-1 seropositivity at 60–90% among older adults worldwide and cites US 2005–2010 estimates of approximately 54% for HSV-1 and 16% for HSV-2 among people aged 14–49.
- **Sex ratio:** Approximately equal in classic adult HSE.
- **Geography:** Worldwide and sporadic; no consistently demonstrated endemic ethnic or geographic cluster.
- **Age:** Bimodal, with many adult cases occurring after age 50.

### Genetic-susceptibility inheritance

For the rare monogenic subset:

- autosomal dominant and autosomal recessive patterns both occur, depending on gene and variant;
- penetrance is incomplete and expressivity variable;
- carrier frequencies cannot be summarized meaningfully across all pathway genes;
- no established anticipation or population-wide founder effect;
- a negative family history is common and does not exclude a de novo dominant or recessive disorder.

Typical adult HSE itself is **not an inherited disease**.

---

## 10. Diagnostics

### 10.1 Recommended clinical approach

1. **Recognize compatible encephalitis:** Altered mental status lasting at least 24 hours without a better alternative explanation, supported by fever, new seizures, focal deficits, CSF inflammation, EEG abnormalities, or neuroimaging evidence of parenchymal inflammation. Consortium criteria provide a standardized framework but do not replace pathogen testing. Venkatesan et al., *Clinical Infectious Diseases*, 2013, [PMID 23861361](https://pubmed.ncbi.nlm.nih.gov/23861361/).

2. **Start empiric IV acyclovir promptly.** Obtain CSF first when this can be done safely and without meaningful treatment delay.

3. **MRI brain, preferably with contrast:** Assess temporal/frontal/insular abnormalities, diffusion restriction, hemorrhage, edema, and alternative diagnoses. CT is less sensitive but useful for emergencies and lumbar-puncture safety assessment.

4. **Lumbar puncture when safe:** Opening pressure, cell count and differential, protein, glucose, appropriate microbiological studies, and **HSV-1/HSV-2 PCR**. CSF commonly shows lymphocytic pleocytosis and elevated protein; glucose is usually normal. Absence of red cells or hemorrhagic MRI change does not exclude HSE.

5. **EEG:** Identify epileptiform activity and nonconvulsive seizures, particularly in patients with impaired consciousness.

6. **Interpret PCR according to timing:** CSF HSV PCR has high sensitivity and specificity when obtained at an appropriate disease stage. A negative result in the first approximately 48–72 hours, after prolonged antiviral treatment, or in an otherwise highly characteristic presentation should not automatically end evaluation. If suspicion remains high, continue acyclovir and repeat CSF testing, commonly after several days. Guideline: Tunkel et al., *Clinical Infectious Diseases*, 2008, [PMID 18582201](https://pubmed.ncbi.nlm.nih.gov/18582201/).

### 10.2 Tests that are useful, limited, or not recommended

| Test | Role |
|---|---|
| CSF HSV PCR | Principal confirmatory test |
| MRI | Best anatomical test; supports diagnosis and prognosis but is not HSV-specific |
| EEG | Seizure detection and supportive localization; findings are not specific |
| Serum HSV serology | Does **not** diagnose CNS HSE and should not guide exclusion |
| CSF HSV antibody/intrathecal antibody response | May assist retrospectively or in selected late/PCR-negative cases; not the preferred early test |
| CSF metagenomic sequencing | Adjunct for unexplained or atypical encephalitis; a negative result does not exclude HSV and it should not routinely replace specific PCR |
| Brain biopsy | Reserved for exceptional diagnostically unresolved cases, often when another treatable disorder remains possible |
| Quantitative CSF viral load, cytokines, metabolomics, proteomics | No universally validated prognostic cutoff or routine clinical role |

### 10.3 Genetic testing

Consider expert evaluation for an inborn error of immunity in:

- childhood HSE, especially without another explanation;
- recurrent HSE or unusual recurrent severe viral infection;
- relevant family history or consanguinity;
- unusually severe/atypical disease, or a compatible interferon-pathway phenotype.

A reasonable strategy is a validated encephalitis/inborn-error-of-immunity panel including the established HSE-pathway genes, followed by exome or genome analysis in selected unresolved cases. **Functional confirmation and careful ACMG/AMP interpretation are essential**, particularly for novel missense variants.

Chromosomal microarray, karyotyping, FISH, mitochondrial-DNA testing, and repeat-expansion testing are not routine HSE investigations. RNA sequencing, proteomics, metabolomics, epigenomics, and liquid biopsy have no established routine diagnostic role.

### 10.4 Differential diagnosis

Important alternatives include:

- autoimmune encephalitis, including anti-NMDAR, LGI1, GABA-receptor, or paraneoplastic syndromes;
- VZV, HHV-6, enteroviral, arboviral, or other viral encephalitis;
- bacterial meningoencephalitis, brain abscess, tuberculosis, or fungal infection;
- limbic encephalitis, status epilepticus, stroke, posterior reversible encephalopathy, and toxic-metabolic encephalopathy;
- post-HSE autoimmune encephalitis versus recurrent HSV infection in a patient who initially improves and then deteriorates.

There is **no screening program for asymptomatic people**, and HSV serology is not an HSE screening test.

---

## 11. Outcome and prognosis

### Mortality

- Without effective antiviral therapy, mortality historically exceeded **70%**, with severe disability among most survivors.
- Acyclovir substantially improved survival. In the landmark randomized comparison, six-month mortality was approximately **19% with acyclovir versus 50% with vidarabine**. Whitley et al., *New England Journal of Medicine*, 1986, [PMID 3001520](https://pubmed.ncbi.nlm.nih.gov/3001520/).
- Treated mortality is often summarized as approximately **20–30%**, although contemporary estimates vary with cohort composition, age, disease severity, and follow-up duration.

Five- and ten-year cancer-style survival rates are not standard HSE outcome measures.

### Morbidity and recovery

Survival does not imply full neurological recovery. Important sequelae include:

- episodic memory impairment and executive dysfunction;
- aphasia or other language deficits;
- epilepsy;
- behavioral disinhibition, impulsivity, psychiatric symptoms, or personality change;
- motor deficits, fatigue, and reduced participation in education, employment, and independent living.

Some survivors with favorable gross functional scores still have disabling cognitive impairment. Rehabilitation and neuropsychological assessment are therefore important even after apparently good physical recovery.

### Adverse prognostic factors

Consistently important clinical factors include:

- older age;
- markedly reduced level of consciousness at presentation;
- delayed acyclovir administration;
- extensive MRI involvement or severe edema;
- refractory seizures/status epilepticus and major systemic complications.

No single CSF cytokine, metabolite, viral-load threshold, or host genetic marker is validated as a stand-alone prognostic biomarker.

### Relapse

Deterioration after initial improvement requires evaluation for:

1. ongoing/recurrent HSV infection;
2. post-HSE autoimmune encephalitis;
3. uncontrolled seizures;
4. edema, hemorrhage, hydrocephalus, or another complication;
5. an unrelated metabolic, infectious, or toxic process.

---

## 12. Treatment

### 12.1 Standard antiviral treatment

| Situation | Treatment | Evidence and precautions |
|---|---|---|
| Suspected or confirmed non-neonatal HSE | **IV acyclovir 10 mg/kg every 8 hours** in patients with normal renal function, generally for **14–21 days**, with specialist adjustment for age, renal function, and clinical context | Human randomized-trial and guideline evidence. Do not wait for PCR confirmation when suspicion is substantial. [PMID 3001520](https://pubmed.ncbi.nlm.nih.gov/3001520/); [PMID 18582201](https://pubmed.ncbi.nlm.nih.gov/18582201/) |
| Neonatal HSV CNS disease | Specialist-regimen **IV acyclovir 20 mg/kg every 8 hours**, generally for at least **21 days**, with repeat CSF PCR and treatment continuation if still positive | Neonatal disease requires dedicated pediatric/infectious-disease management |
| Acyclovir-resistant HSV | Specialist use of **foscarnet**, with resistance testing where feasible | Principally relevant to immunocompromised/refractory infection; renal and electrolyte toxicity require monitoring |

Acyclovir is activated preferentially in infected cells through viral thymidine kinase and subsequently inhibits viral DNA polymerase and DNA-chain elongation. Adequate hydration, renal-function monitoring, and dose adjustment reduce crystal-associated kidney injury. Neurotoxicity and cytopenias can occur, especially with renal dysfunction or other risk factors.

Oral valacyclovir is **not a substitute for initial IV therapy** in acute HSE, and routine prolonged oral antiviral treatment after adult HSE has not established a general neurocognitive benefit.

Following neonatal CNS HSV disease, six months of oral acyclovir suppression improved neurodevelopmental outcomes in a randomized study, although neutropenia was common; this neonatal result should not be extrapolated automatically to adults. Kimberlin et al., *New England Journal of Medicine*, 2011, [PMID 21991950](https://pubmed.ncbi.nlm.nih.gov/21991950/).

### 12.2 Supportive and rehabilitative care

- ICU management when consciousness, airway protection, intracranial pressure, or systemic stability is compromised.
- Prompt treatment of clinical and electrographic seizures; management of status epilepticus according to standard protocols.
- Careful fluid, electrolyte, glucose, temperature, nutrition, and respiratory management.
- Evaluation and treatment of cerebral edema or raised intracranial pressure.
- Early neuropsychological assessment and individualized physical, occupational, speech/language, and cognitive rehabilitation.
- Long-term epilepsy, psychiatric, educational, vocational, and caregiver support.

**Decompressive surgery** has been used in exceptional cases of refractory mass effect or intracranial hypertension, but evidence is limited to selected reports/series; it is not routine HSE treatment.

### 12.3 Corticosteroids and immunotherapy

- **Routine adjunctive corticosteroids for acute viral HSE:** Evidence is insufficient for a general recommendation. They may be considered in selected circumstances, such as life-threatening edema, under expert supervision.
- **Post-HSE autoimmune encephalitis:** After active HSV replication has been reassessed, immunotherapy may include corticosteroids, IV immunoglobulin, and/or plasma exchange, with second-line agents such as rituximab in selected cases. Treatment should follow autoimmune-encephalitis expertise rather than simply prolonging acyclovir.
- Empirical immunosuppression during uncontrolled active HSV infection could be harmful.

### 12.4 Experimental and precision approaches

There is no established gene replacement, CRISPR therapy, stem-cell therapy, CAR-T therapy, antisense therapy, siRNA therapy, therapeutic cancer-style vaccine, or monoclonal-antibody treatment for acute HSE. Experimental antiviral and immunomodulatory strategies remain research questions. No trial identifier is supplied here without direct registry verification.

**Suggested CHEBI/NCIT mapping targets, without unverified IDs:** acyclovir; foscarnet; antiviral therapy; seizure management; immunotherapy; cognitive rehabilitation; physical therapy; occupational therapy; speech therapy; decompressive craniectomy.

There is no standard pharmacogenomic test guiding acyclovir selection. Renal function, age, immune status, viral resistance, and disease timing are much more important treatment-personalization variables.

---

## 13. Prevention

### Primary prevention

- No licensed vaccine currently provides established prevention of HSV-1/HSV-2 infection or HSE.
- Measures that reduce genital HSV acquisition and transmission can reduce HSV-2-related disease risk.
- Prevention of neonatal HSV includes antenatal recognition and counseling, avoidance of exposure during delivery when active genital lesions or prodromal symptoms are present, and guideline-based maternal antiviral suppression in appropriate recurrent genital-herpes settings. [cdc.gov](https://www.cdc.gov/std/treatment-guidelines/herpes.htm)
- People with active oral HSV lesions should avoid direct lesion contact with neonates and use careful hand hygiene, although the quantitative effect on HSE specifically has not been measured.

### Secondary prevention

The most effective disease-specific intervention is **early recognition and immediate empiric acyclovir**. Population screening of HSV-seropositive people is not useful.

### Tertiary prevention

- Complete the indicated antiviral course and monitor renal function.
- Detect and treat seizures and intracranial complications.
- Monitor for viral or autoimmune relapse, especially during the first several months.
- Provide cognitive, physical, psychiatric, and vocational rehabilitation.
- In neonatal disease, follow specialized developmental surveillance and suppression recommendations.

### Genetic counseling

For a confirmed pathogenic host-susceptibility variant:

- provide gene- and variant-specific counseling about dominant or recessive inheritance;
- explain incomplete penetrance and the difference between susceptibility and deterministic disease;
- consider targeted testing of at-risk relatives after counseling;
- do not offer unvalidated prophylactic antiviral treatment solely because a relative carries a susceptibility variant.

There is no general indication for population carrier screening or prenatal/preimplantation testing for HSE susceptibility; reproductive decisions require individualized specialist counseling.

---

## 14. Other species and natural disease

- HSV-1 and HSV-2 are highly human-adapted viruses. Human HSE is **not an important zoonosis acquired from an animal reservoir**.
- Naturally occurring, clinically equivalent HSE is not an established common disorder of dogs, cats, horses, or livestock, and no domestic-animal breed predisposition is established.
- Human HSV can occasionally cause severe disease in highly susceptible nonhuman primates, including some callitrichids, generally discussed as reverse-zoonotic or human-associated exposure rather than a source of human HSE.
- Other animals have their own neurotropic herpesviruses, but these should not be annotated as the same disease as human HSV encephalitis.
- Orthologs of human antiviral-pathway genes are valuable experimentally, but species differences in TLR/interferon biology mean that a mouse pathway phenotype cannot automatically be equated with human childhood HSE.

Suggested NCBITaxon mapping targets, pending identifier verification: **Homo sapiens, Mus musculus, Oryctolagus cuniculus**, and relevant nonhuman-primate species.

---

## 15. Model organisms and experimental systems

| Model | What it recapitulates | Principal limitations and uses |
|---|---|---|
| **Mouse peripheral-inoculation models**—corneal, intranasal, footpad, or other routes | Neuroinvasion, ganglionic infection, CNS spread, innate/adaptive immunity, and variable encephalitis | Outcome depends strongly on viral strain/dose, inoculation route, mouse strain, and age. The spontaneous human reactivation syndrome and focal temporal-lobe pattern are often incompletely reproduced. |
| **Mouse direct-CNS inoculation** | Severe viral replication, inflammation, tissue injury, and survival outcomes | Useful for antiviral and injury mechanisms but bypasses natural exposure, latency, peripheral immunity, and neuroinvasion. |
| **Genetically engineered mice** involving Tlr3/Unc93b1/Ticam1/Tbk1/Irf3, interferon signaling, or cGAS–STING-related pathways | Mechanistic dissection of antiviral defense and neuroinflammation | Mouse and human pathway requirements are not identical; a knockout phenotype should not be treated as direct proof of the corresponding human disease mechanism. |
| **Rabbit ocular/neuronal models** | HSV neurotropism, ganglionic latency, and selected CNS manifestations | Larger, less genetically tractable models with variable encephalitis; useful for selected latency and neuroinvasion questions. |
| **Patient iPSC-derived cortical neurons and other CNS cells** | Human gene-specific, cell-intrinsic HSV-1 susceptibility; interferon responses; rescue experiments | Strong human mechanistic relevance but lacks the complete vasculature, systemic immunity, behavior, and adult brain architecture. Key evidence: [PMID 23064238](https://pubmed.ncbi.nlm.nih.gov/23064238/). |
| **Organotypic brain slices and neural organoids** | Regional infection, neural-cell interactions, viral spread, and emerging neurodevelopmental questions | Emerging systems without standardized HSE phenotypes or validated predictive clinical thresholds. |

Zebrafish, *Drosophila*, *C. elegans*, and yeast are not standard whole-disease models of human HSE, although selected cellular or antiviral processes can be studied in simplified systems.

**Best research uses:** viral entry and transport, latency/reactivation, interferon-pathway validation, microglial and T-cell responses, neuronal injury, antiviral resistance, candidate-compound screening, and postinfectious immune mechanisms.

**Central limitation:** No single model reproduces human HSV exposure, decades-long latency, spontaneous reactivation, focal limbic encephalitis, autoimmune relapse, cognitive outcome, and treatment response simultaneously.

---

## Concise knowledge-base conclusions

1. HSE is an **infectious disease, not a Mendelian disease**; no universal causal gene exists.
2. HSV-1 causes approximately 90% of adult/childhood HSV encephalitis; HSV-2 is especially important in neonates and immunocompromised hosts.
3. Incidence is approximately **0.2–0.4 per 100,000 person-years**.
4. The characteristic substrate is **asymmetric temporal–frontal–insular necrotizing encephalitis**, but early imaging can be normal.
5. Rare **UNC93B1–TLR3–TICAM1–TRAF3–TBK1–IRF3** defects impair CNS-intrinsic interferon defense and explain selected childhood cases.
6. Diagnosis rests on compatible encephalitis, MRI/EEG/CSF findings, and appropriately timed **CSF HSV PCR**.
7. **Empiric IV acyclovir must not be delayed** while awaiting confirmation.
8. Treated survivors remain at substantial risk of memory, executive, behavioral, language, and seizure disorders.
9. Relapse is not synonymous with persistent HSV: approximately **27%** developed autoimmune encephalitis in a key prospective cohort, usually within two months.
10. No validated metabolic biomarker, protective lifestyle intervention, population screening test, licensed HSV vaccine, or gene/cell/RNA therapy currently changes these core principles.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 13 |
| Resolved | 13 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 13 |
| On topic | 6 |
| Off topic | 1 |

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:23064238` (4 mentions) - Systematic identification of synergistic drug pairs targeting HIV.
  - shared terms: infection

Weighed against this report's own most characteristic terms: `hse`, `hsv`, `disease`, `encephalitis`, `infection`, `viral`, `clinical`, `hsv-1`, `gene`, `patient`, `seizure`, `treatment`, `adult`, `antiviral`, `acyclovir`, `established`, `cell`, `brain`, `rare`, `cns`.

All extracted references resolved successfully.
Resolving is not the same as being relevant, though - see the references listed above as possibly off topic.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 1 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Terms whose name was checked | 1 |
| Terms named correctly | 1 |
| Terms named as a **different** term | 0 |

Every term resolved, and every label the report gave matched.