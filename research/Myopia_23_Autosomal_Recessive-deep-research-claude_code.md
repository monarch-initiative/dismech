---
provider: claude_code
model: claude-fable-5, claude-haiku-5-5, claude-opus-5
cached: false
start_time: '2026-12-23T13:33:29.665082'
end_time: '2026-12-23T13:40:24.932125'
duration_seconds: 415.27
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: '"Myopia 23, Autosomal Recessive"'
  mondo_id: MONDO:0014183
  category: Mendelian
  causal_genes: LRPAP1
  omim_id: OMIM:615431
  synonyms: MYP23; myopia 23; LRPAP1-related high myopia; LRPAP1-related early-onset
    high myopia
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
  - claude-fable-5
  - claude-haiku-5-5
  - claude-opus-5
  web_search_requests: 10
  num_turns: 20
  total_cost_usd: 3.4716060399999997
  session_id: 60e535de-0e5f-4ea2-a0cd-fc30a71076a8
  stop_reason: end_turn
  tool_calls: 58
  retrieval_calls: 58
  assistant_text_blocks: 7
fell_back: true
requested_provider: falcon
provider_attempts:
- provider: falcon
  succeeded: false
  error_type: ProviderAuthError
  status_code: 403
  remedy: the API key is missing, invalid, or lacks access to this endpoint
  retryable: false
- provider: claude_code
  succeeded: true
citation_count: 18
reference_validation:
  total_references: 18
  verified: 18
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 9
  quotes_valid: 9
  relevance_assessed: 18
  on_topic: 12
  off_topic: 2
  off_topic_references:
  - PMC:PMC41979
  - PMC:PMC450198
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 28
  verified: 25
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 23
  labels_matching: 22
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: HP:0000505
    reported_labels:
    - not verified this session
    ontology_label: Visual impairment
  not_configured: 2
  not_configured_terms:
  - MGI:96829
  - MGI:1857214
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** "Myopia 23, Autosomal Recessive"
- **MONDO ID:** MONDO:0014183 (if available)
- **Causal gene(s):** LRPAP1
- **OMIM:** OMIM:615431
- **Synonyms:** MYP23; myopia 23; LRPAP1-related high myopia; LRPAP1-related early-onset high myopia
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **"Myopia 23, Autosomal Recessive"** covering all of the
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

I'll research this disease (MYP23, caused by LRPAP1) using web searches of OMIM, PubMed, and related resources. Let me load the search tool first.

I have the core picture. Now I'll fetch the key primary papers and run additional searches in parallel.

Core papers retrieved. Now I'll gather the remaining clinical cohorts, the retinal detachment natural-history study, model-organism data, and ontology identifiers.

Good progress. Now I'll fetch details on the retinal-detachment cohort paper, the Chinese cohort paper, HPO phenotype annotations, and verify ontology term IDs.

Nearly complete. Last round: the Jiang 2014 cohort citation, and any newer clinical literature.

I now have everything needed. Here is the comprehensive research report.

---

# Disease Research Report: Myopia 23, Autosomal Recessive (MYP23)

**MONDO:0014183 (myopia 23, autosomal recessive) · OMIM #615431 · Causal gene: LRPAP1 (HGNC:6701)**

*Scope note: all content below concerns the LRPAP1-associated recessive myopia defined by MONDO:0014183 / OMIM 615431. All identifiers and quotes in this report were retrieved during this research session; where a detail could not be retrieved, the section says so explicitly.*

---

## 1. Disease Information

**Overview.** Myopia 23, autosomal recessive (MYP23) is a rare, Mendelian, **nonsyndromic early-onset high ("extreme") myopia** caused by biallelic loss-of-function (frameshift/truncating) variants in **LRPAP1** (HGNC:6701), the gene encoding the LRP chaperone RAP (receptor-associated protein) at chromosome 4p16.3. It was delineated in 2013 by Aldahmesh et al., who identified "homozygous truncating variants in LRPAP1 and CTSH as the likely causal mutations" in consanguineous Saudi families with extreme myopia (spherical equivalent ≤ −17 D in childhood) ([Aldahmesh et al., Am J Hum Genet 2013;93(2):313–320; PMID 23830514; DOI 10.1016/j.ajhg.2013.06.002](https://pmc.ncbi.nlm.nih.gov/articles/PMC3738831/)). The phenotype combines very high axial myopia from early childhood with reduced best-corrected visual acuity, strabismus, and — in longitudinal follow-up — a high risk of childhood-onset rhegmatogenous retinal detachment (RRD) with proliferative vitreoretinopathy ([Magliyah et al., Ophthalmol Retina 2020;4(1):77–83; PMID 31607522; DOI 10.1016/j.oret.2019.08.005](https://lup.lub.lu.se/record/7fab0a2f-9f53-4731-90ef-96873281ca2c)).

**Identifiers** (verified this session):
- MONDO:0014183 (myopia 23, autosomal recessive) — label confirmed via EBI OLS4
- OMIM: #615431 (phenotype); gene-level OMIM 104225 for LRPAP1 ([MedGen C3809482](https://www.ncbi.nlm.nih.gov/medgen/C3809482))
- UMLS CUI: C3809482; MedGen UID 815812 ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/C3809482))
- GARD (NCATS): id 18198 (linked from MedGen)
- Orphanet, MeSH, SNOMED CT: no disease-specific codes listed on the MedGen record; I could not retrieve a dedicated Orphanet entry for MYP23 this session.
- ICD-10/ICD-11: no MYP23-specific code exists; clinically coded under degenerative/high myopia categories (no specific code retrieved this session).

**Synonyms.** MYP23 (only synonym listed in MedGen); also referred to in the literature as LRPAP1-related (early-onset/nonsyndromic) high myopia ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/C3809482); [PhenomeGene/HumanDiseaseGenes LRPAP1](https://humandiseasegenes.nl/lrpap1/professionals)).

**Data provenance.** All information below derives from aggregated disease-level resources (OMIM/MedGen, HPO, MGI) and published case series/cohorts (tens of patients worldwide), not from individual EHR data.

---

## 2. Etiology

**Causal factor.** Purely genetic: biallelic (homozygous reported to date) truncating variants in **LRPAP1**. In the discovery study, "homozygous truncating variants in LRPAP1 and CTSH [were identified] as the likely causal mutations," and immunoblotting showed "nearly complete loss of LRPAP1" protein in patient cells ([Aldahmesh 2013, PMID 23830514](https://pmc.ncbi.nlm.nih.gov/articles/PMC3738831/)). Note that CTSH is a separate candidate gene for a different family in that paper (OMIM assigns MYP23 to LRPAP1); the CTSH evidence was called "less robust" by the authors themselves.

**Genetic risk factors.** The three recurrent/reported frameshifts are c.605delA (p.Asn202Thrfs\*8), c.863_864del (p.Ile288Argfs\*118) — the most common, reported in ~10 patients — and c.199delC (p.Gln67Serfs\*8) ([Aldahmesh 2013](https://pmc.ncbi.nlm.nih.gov/articles/PMC3738831/); [Jiang et al., Invest Ophthalmol Vis Sci 2014;56(1):339–345, PMID 25525168](https://pmc.ncbi.nlm.nih.gov/articles/PMC4112430); [Liu et al., Cell Commun Signal 2022, PMID 36261846](https://pmc.ncbi.nlm.nih.gov/articles/PMC9580148/)). (The 2022 zebrafish paper cites the second variant as "c.605delT"; the original 2013 report gives c.605delA — the original nomenclature should be preferred.) **Consanguinity is the dominant epidemiologic risk factor**: all reported families are consanguineous or from populations with high consanguinity rates (Saudi Arabia, China) ([Aldahmesh 2013](https://pmc.ncbi.nlm.nih.gov/articles/PMC3738831/); [AlEissa, Magliyah et al., Genes 2025, DOI 10.3390/genes16070848](https://www.mdpi.com/2073-4425/16/7/848)).

**Environmental risk/protective factors.** None demonstrated for this Mendelian form. Unlike common school-age myopia (where near work and limited outdoor time are risk factors and outdoor exposure is protective), no published evidence retrieved this session addresses environmental modulation of MYP23; the phenotype appears fully genetically determined, with onset in infancy/early childhood before typical environmental exposures. Notably, Aldahmesh et al. sequenced LRPAP1 in 100 individuals with common myopia (≥ −6 D) and 100 controls and "could not find evidence for increased load of rare or common variants," arguing against a role for LRPAP1 in common, environmentally-modulated myopia ([PMID 23830514](https://pmc.ncbi.nlm.nih.gov/articles/PMC3738831/)).

**Gene–environment interactions.** Not documented for MYP23; no CTD or GxE data retrieved.

---

## 3. Phenotypes

HPO annotations for OMIM 615431 (from MedGen "From HPO" section, with CURIEs verified via OLS4):

| Phenotype | HPO term | Type | Onset / severity / frequency |
|---|---|---|---|
| High (severe/extreme) myopia | HP:0011003 (High myopia) | clinical sign | Onset in infancy/early childhood; **−14.5 to −27 D** at ages 2–16 in the discovery series; severe; present in **100%** of molecularly confirmed patients ([Aldahmesh 2013](https://pmc.ncbi.nlm.nih.gov/articles/PMC3738831/)) |
| Increased axial length of the globe | HP:0007800 (Increased axial length of the globe) | clinical sign/imaging | Extreme axial elongation: **29.6–37.65 mm** in children (normal adult ~24 mm); 100% where measured ([Aldahmesh 2013](https://pmc.ncbi.nlm.nih.gov/articles/PMC3738831/)) |
| Reduced visual acuity | HP:0007663 (Reduced visual acuity) | clinical sign | BCVA 20/60–20/100 in the discovery series despite correction; the authors attribute subnormal BCVA to possible "amblyopia and/or chorioretinal atrophy" ([Aldahmesh 2013](https://pmc.ncbi.nlm.nih.gov/articles/PMC3738831/)) |
| Visual impairment | HP:0000505 — *not verified this session; MedGen lists the label "Visual impairment" (UMLS C3665347) without an HP ID, so I give no CURIE* | symptom | Progresses to severe impairment/blindness in eyes with complicated retinal detachment ([Magliyah 2020](https://lup.lub.lu.se/record/7fab0a2f-9f53-4731-90ef-96873281ca2c)) |
| Strabismus (esotropia/exotropia) | HP:0000565 (Esotropia); HP:0000577 (Exotropia) | clinical sign | 6/8 LRPAP1 patients in the discovery series had esotropia, exotropia, or intermittent esotropia ([Aldahmesh 2013, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC3738831/)) |
| Rhegmatogenous retinal detachment | HP:0000541 (Retinal detachment) | complication | **5/12 children (42%; 6/24 eyes)** over mean 4.6 ± 1.9 y follow-up, at mean age **10.4 ± 1.0 years**; notably occurring "without any signs of vitreoretinal degeneration" ([Magliyah 2020, PMID 31607522](https://lup.lub.lu.se/record/7fab0a2f-9f53-4731-90ef-96873281ca2c)) |
| Chorioretinal atrophy | HP:0000533 (Chorioretinal atrophy) | clinical sign | Raised as probable contributor to subnormal BCVA in the discovery series (possibility, not quantified) ([Aldahmesh 2013](https://pmc.ncbi.nlm.nih.gov/articles/PMC3738831/)); listed as an associated risk by gene-disease summaries ([PhenomeGene](https://humandiseasegenes.nl/lrpap1/professionals)) |
| Amblyopia | HP:0000646 (Amblyopia) | clinical sign | Suggested contributor to reduced BCVA ([Aldahmesh 2013](https://pmc.ncbi.nlm.nih.gov/articles/PMC3738831/)) |

**Progression:** myopia and axial elongation are present from early childhood and severe at first exam; retinal detachment risk is cumulative through the first two decades. **Quality-of-life impact:** no formal QoL instruments (EQ-5D/SF-36/PROMIS) have been applied to MYP23 in any source retrieved; functionally, children carry severe refractive dependence, amblyopia risk, strabismus, and a substantial risk of surgical retinal disease and blindness (final acuities of 20/300–20/400 even in successfully reattached eyes; two eyes inoperable in the 2020 cohort) ([Magliyah 2020](https://lup.lub.lu.se/record/7fab0a2f-9f53-4731-90ef-96873281ca2c)).

**No systemic/extraocular phenotypes** have been reported; the disease is explicitly nonsyndromic, and the discovery paper notes the "lack of other Marfan features in the study individuals" despite the TGF-β mechanistic parallel ([Aldahmesh 2013](https://pmc.ncbi.nlm.nih.gov/articles/PMC3738831/)).

---

## 4. Genetic/Molecular Information

**Causal gene.** **LRPAP1** — HGNC:6701; NCBI Gene ID 4043; chromosome 4p16.3 (GRCh38 chr4:3,503,612–3,532,446); OMIM gene entry 104225; UniProt P30533; aliases RAP, A2MRAP, HBP44. Encodes a 357-amino-acid protein that acts as "a molecular chaperone for LDL receptor-related proteins that may regulate their ligand binding activity along the secretory pathway" ([NCBI Gene 4043](https://www.ncbi.nlm.nih.gov/gene/4043); [Human Protein Atlas P30533](https://www.proteinatlas.org/P30533)).

**Pathogenic variants** (all germline, all frameshift/truncating, all homozygous in affected individuals; reference transcript NM_002337.3):

| Variant | Protein | Families/patients | Population | Source |
|---|---|---|---|---|
| c.605delA | p.Asn202Thrfs\*8 | 1 family (2 affected in series) | Saudi | [Aldahmesh 2013, PMID 23830514](https://pmc.ncbi.nlm.nih.gov/articles/PMC3738831/) |
| c.863_864del | p.Ile288Argfs\*118 | Families 2–3 (2013) plus later families; ~10 patients total | Saudi; also reported in Chinese per later citation | [Aldahmesh 2013](https://pmc.ncbi.nlm.nih.gov/articles/PMC3738831/); tally in [Liu 2022, PMID 36261846](https://pmc.ncbi.nlm.nih.gov/articles/PMC9580148/) |
| c.199delC | p.Gln67Serfs\*8 | 1 consanguineous family (of 298 eoHM probands sequenced) | Chinese | [Jiang et al. 2014, IOVS 56(1):339–345, PMID 25525168](https://pmc.ncbi.nlm.nih.gov/articles/PMC4112430) |

Overall tally: "Three homozygous frameshift mutations in LRPAP1 … in 14 patients from 9 unrelated families" with early-onset high myopia ([Liu 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9580148/)).

**Classification and functional consequence.** The 2013 variants were absent from 210 in-house Saudi exomes, 1000 Genomes Phase 1, and ESP6500 ([Aldahmesh 2013](https://pmc.ncbi.nlm.nih.gov/articles/PMC3738831/)). Immunoblotting demonstrated "nearly complete loss of LRPAP1" protein in index cases — i.e., **loss of function** — with secondary "marked reduction in LRP1" and "more than 2-fold increase in TGF-β level" in patient cells ([Aldahmesh 2013](https://pmc.ncbi.nlm.nih.gov/articles/PMC3738831/)). The truncations remove or disrupt domain D4 (residues 217–323), which mediates LRP binding. A heterozygous missense variant (c.962G>A, p.Arg321His, rs140947105, ExAC MAF 0.00015) found in a Chinese high-myopia screen was judged non-causal (benign predictions; recessive gene, single allele) ([Feng et al., Sci Rep 2017;7:1120, PMID 28442722](https://pmc.ncbi.nlm.nih.gov/articles/PMC5430800/)). Gene-wide gnomAD carrier/constraint data were not retrieved this session.

**Modifier genes, epigenetics, chromosomal abnormalities.** None reported. **CTSH** (OMIM 116820) was proposed in the same 2013 paper as a second recessive extreme-myopia gene (one family, c.485_488del, ~90% transcript reduction; corresponds to a separate OMIM phenotype, not MYP23) ([Aldahmesh 2013](https://pmc.ncbi.nlm.nih.gov/articles/PMC3738831/)).

---

## 5. Environmental Information

Not applicable. No environmental, lifestyle, occupational, or infectious contributors to MYP23 have been reported in any source retrieved this session. The disease is monogenic with onset in infancy. (General myopia-environment literature — near work, outdoor time — pertains to common polygenic myopia, not this Mendelian entity.)

---

## 6. Mechanism / Pathophysiology

**Causal chain (numbered; evidence level noted per step):**

1. Biallelic frameshift mutations in *LRPAP1* **lead to** near-complete loss of RAP protein (demonstrated by immunoblot in patient cells; [Aldahmesh 2013, PMID 23830514](https://pmc.ncbi.nlm.nih.gov/articles/PMC3738831/)).
2. Loss of RAP — an ER-resident chaperone (GO:0005783 (endoplasmic reticulum); GO:0006457 (protein folding)) that "is required for the proper folding and export of the receptors from the endoplasmic reticulum by preventing the premature binding of co-expressed ligands" — **results in** misfolding/degradation and marked deficiency of LRP1 and related LDL-receptor-family receptors (demonstrated in patient cells and in RAP-knockout mice; [Aldahmesh 2013](https://pmc.ncbi.nlm.nih.gov/articles/PMC3738831/); [Willnow et al., PNAS 1995](https://pmc.ncbi.nlm.nih.gov/articles/PMC41979); [Willnow et al., EMBO J 1996](https://pmc.ncbi.nlm.nih.gov/articles/PMC450198)).
3. LRP1 deficiency **leads to** dysregulated (elevated) TGF-β: patient cells showed ">2-fold increase in TGF-β level" (demonstrated in patient cells; GO:0007179 (transforming growth factor beta receptor signaling pathway)) ([Aldahmesh 2013](https://pmc.ncbi.nlm.nih.gov/articles/PMC3738831/)). The LRP1→TGF-β link is supported by prior literature on Lrp1-deficient mice.
4. *Branch A (human/ECM hypothesis, inferred):* elevated TGF-β **is proposed to result in** abnormal extracellular-matrix remodeling in the developing eye (GO:0030198 (extracellular matrix organization); GO:0030199 (collagen fibril organization)), weakening the sclera (UBERON:0001773 (sclera)) — the authors' own wording: LRPAP1 deficiency "leads to deficiency of LRP1, which we propose leads to perturbation of TGF-β regulation and may result in abnormal ECM remodeling in the developing eye," drawing an explicit analogy to the TGF-β-driven myopia of Marfan syndrome ([Aldahmesh 2013](https://pmc.ncbi.nlm.nih.gov/articles/PMC3738831/)). **This step is inferred, not demonstrated in human sclera.**
5. *Branch B (zebrafish, demonstrated in model):* elevated TGF-β **induces** apoptosis (GO:0006915 (apoptotic process)) in ocular tissues — "mainly in choroid tissues" (UBERON:0001776 (optic choroid)) with lesser involvement of sclera and iris. In lrpap1-mutant zebrafish, "RNA sequencing and bioinformatics analysis indicated that apoptosis signaling was activated in mutant line"; "the treatment of wild-type embryos with a TGF-β agonist aggravated the degree of eyeball apoptosis" and "the use of a TGF-β inhibitor mitigated apoptosis in mutant embryos" ([Liu et al. 2022, PMID 36261846, DOI 10.1186/s12964-022-00970-9](https://pmc.ncbi.nlm.nih.gov/articles/PMC9580148/)).
6. Scleral ECM weakening (Branch A) and/or choroidal-scleral apoptosis (Branch B) **result in** disordered, thinner scleral collagen fibrils (shown by TEM in 3-month mutant zebrafish) and uncontrolled axial elongation of the globe ([Liu 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9580148/)).
7. Extreme axial elongation (29.6–37.7 mm) **causes** the image plane to fall in front of the retina (high myopia), and **causes** mechanical stretching of retina and choroid, **leading to** chorioretinal atrophy, retinal breaks, and childhood-onset rhegmatogenous retinal detachment with proliferative vitreoretinopathy ([Aldahmesh 2013](https://pmc.ncbi.nlm.nih.gov/articles/PMC3738831/); [Magliyah 2020](https://lup.lub.lu.se/record/7fab0a2f-9f53-4731-90ef-96873281ca2c)).

**Upstream vs downstream:** protein-folding failure in the ER (steps 1–2) is upstream; TGF-β dysregulation (step 3) is the pivotal signaling node; ECM remodeling/apoptosis (4–5) are intermediate tissue mechanisms; axial elongation and retinal complications (6–7) are downstream clinical manifestations. Transcriptomics evidence exists only in the zebrafish model (eye RNA-seq: 1,661 differentially expressed genes, 22 apoptosis-related; GSEA apoptosis NES 1.642, p = 0.010) ([Liu 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9580148/)). No human proteomics, metabolomics, lipidomics, single-cell, spatial, or CRISPR-screen data specific to MYP23 were found. Relevant cell types are presumed scleral fibroblasts (CL:0000057 (fibroblast)) for ECM remodeling, though no study has resolved cell types directly; immune involvement: none reported.

---

## 7. Anatomical Structures Affected

- **Primary organ:** the eye — UBERON:0000970 (eye); the disease is bilateral and nonsyndromic; no secondary organ systems involved.
- **Tissues:** sclera — UBERON:0001773 (sclera) (thinned, disordered collagen fibrils in the zebrafish model); choroid — UBERON:0001776 (optic choroid) (principal site of apoptosis in zebrafish; chorioretinal atrophy in patients); retina — UBERON:0000966 (retina) (detachment, atrophy) ([Liu 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9580148/); [Magliyah 2020](https://lup.lub.lu.se/record/7fab0a2f-9f53-4731-90ef-96873281ca2c)).
- **Cell/subcellular level:** the molecular lesion acts in the **endoplasmic reticulum** — GO:0005783 (endoplasmic reticulum) — where RAP chaperones LRP-family receptors ([Willnow 1996](https://pmc.ncbi.nlm.nih.gov/articles/PMC450198)). Candidate effector cells are scleral fibroblasts (CL:0000057 (fibroblast)), inferred rather than demonstrated.
- **Lateralization:** bilateral and roughly symmetric in all reported patients (paired axial lengths differ by <1 mm in the 2013 series) ([Aldahmesh 2013](https://pmc.ncbi.nlm.nih.gov/articles/PMC3738831/)).

---

## 8. Temporal Development

- **Onset:** infancy/early childhood ("early-onset high myopia"); extreme myopia documented as early as ages 1–2 years in the discovery series ([Aldahmesh 2013](https://pmc.ncbi.nlm.nih.gov/articles/PMC3738831/)). Onset pattern: congenital-to-infantile, insidious (detected via visual behavior/strabismus/refraction).
- **Progression:** chronic and lifelong. Axial length correlates with age within the 2013 series (29.6–31.6 mm at ages 4–7 vs 35.2–37.7 mm at ages 15–16), consistent with continued elongation through childhood ([Aldahmesh 2013, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC3738831/)). The key staged complication is RRD, clustering around **age ~10 years** (mean 10.4 ± 1.0 y), frequently complicated by proliferative vitreoretinopathy and redetachment ([Magliyah 2020](https://lup.lub.lu.se/record/7fab0a2f-9f53-4731-90ef-96873281ca2c)).
- **Patterns:** no remission; the critical intervention window is **early childhood through the second decade**, when prophylactic examination/laser may precede detachment — the cohort authors recommend "early childhood examination with additional close follow-up and prophylactic retinal laser" ([Magliyah 2020](https://lup.lub.lu.se/record/7fab0a2f-9f53-4731-90ef-96873281ca2c)).

---

## 9. Inheritance and Population

- **Inheritance:** autosomal recessive — HP:0000007 (Autosomal recessive inheritance); linkage LOD score of 7 to a single autozygous block at chr4:1,725,469–4,136,325 across families 1–3 ([Aldahmesh 2013](https://pmc.ncbi.nlm.nih.gov/articles/PMC3738831/)).
- **Penetrance/expressivity:** complete penetrance in all reported homozygotes (every genotyped homozygote is affected); expressivity relatively consistent (all have extreme myopia; RRD occurs in ~42% by adolescence). Heterozygous carriers (parents, sibs) are healthy ([Aldahmesh 2013](https://pmc.ncbi.nlm.nih.gov/articles/PMC3738831/); [Magliyah 2020](https://lup.lub.lu.se/record/7fab0a2f-9f53-4731-90ef-96873281ca2c)).
- **Anticipation / germline mosaicism:** not reported; not a repeat-expansion disorder.
- **Epidemiology:** extremely rare; no prevalence/incidence estimates exist — "The prevalence of LRPAP1-related conditions cannot be ascertained with precision due to the limited number of cases identified to date" ([PhenomeGene LRPAP1](https://humandiseasegenes.nl/lrpap1/professionals)). Roughly 14–26 molecularly confirmed patients are described across the retrieved literature (9 families tallied in 2022, plus the 12-child Saudi RRD cohort which overlaps the discovery families) ([Liu 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9580148/); [Magliyah 2020](https://lup.lub.lu.se/record/7fab0a2f-9f53-4731-90ef-96873281ca2c)).
- **Founder effect/geography:** c.863_864del recurs in multiple Saudi families sharing an autozygous haplotype, consistent with a founder allele ([Aldahmesh 2013](https://pmc.ncbi.nlm.nih.gov/articles/PMC3738831/)). Cases are concentrated in **Saudi Arabia and China**; a 2025 review attributes the regional burden of recessive nonsyndromic high myopia (LRPAP1, LEPREL1) to high consanguinity rates in Saudi Arabia ([AlEissa et al., Genes 2025, DOI 10.3390/genes16070848](https://www.mdpi.com/2073-4425/16/7/848)). In a large Chinese eoHM cohort (928 families, 2023), LRPAP1 accounted for only one family ([BMC Med Genomics 2023, DOI 10.1186/s12920-023-01665-x](https://pmc.ncbi.nlm.nih.gov/articles/PMC10579186)).
- **Consanguinity:** central — every reported family is consanguineous.
- **Carrier frequency:** unknown; the pathogenic alleles were absent from 1000 Genomes, ESP6500, and 210 Saudi exomes ([Aldahmesh 2013](https://pmc.ncbi.nlm.nih.gov/articles/PMC3738831/)). gnomAD-specific frequencies were not retrieved this session.
- **Sex ratio:** both sexes affected (discovery series: 4F/4M among LRPAP1 patients); 4 of 5 children developing RRD were male, an observation from a very small sample ([Magliyah 2020](https://lup.lub.lu.se/record/7fab0a2f-9f53-4731-90ef-96873281ca2c)).

---

## 10. Diagnostics

- **Clinical examination:** cycloplegic retinoscopy/refraction showing extreme myopia (−14.5 to −27 D reported); **ocular biometry (A-scan/optical biometry)** showing extreme axial elongation (29.6–37.7 mm in children); dilated fundus examination for chorioretinal atrophy and retinal breaks; serial retinal imaging for surveillance ([Aldahmesh 2013](https://pmc.ncbi.nlm.nih.gov/articles/PMC3738831/); [Magliyah 2020](https://lup.lub.lu.se/record/7fab0a2f-9f53-4731-90ef-96873281ca2c)). No disease-specific laboratory tests, biomarkers, electrophysiology, or biopsy findings are established; LRPAP1/LRP1 immunoblotting of patient fibroblasts was a research assay only ([Aldahmesh 2013](https://pmc.ncbi.nlm.nih.gov/articles/PMC3738831/)).
- **Genetic testing (confirmatory):** sequencing of LRPAP1 — via single-gene testing, high-myopia/eoHM gene panels, or exome sequencing. WES successfully identified causal variants in both the 2013 and 2014 studies; the NCBI Genetic Testing Registry lists 4 clinical tests for OMIM 615431 (per the MedGen record) ([MedGen C3809482](https://www.ncbi.nlm.nih.gov/medgen/C3809482)). CMA, karyotype, FISH, mtDNA and repeat-expansion testing are not relevant (point frameshifts only). Omics-based diagnostics: none in clinical use.
- **Diagnostic criteria:** no formal consensus criteria. Operational definition used in the literature: early-onset nonsyndromic high myopia (discovery threshold: spherical equivalent ≤ −17 D, not due to lens subluxation or known syndromes) plus biallelic LRPAP1 loss-of-function variants ([Aldahmesh 2013](https://pmc.ncbi.nlm.nih.gov/articles/PMC3738831/)).
- **Differential diagnosis:** Stickler syndrome and other COL2A1/COL11A1 vitreoretinopathies (the most common genetic causes in high-myopia-with-RRD cohorts; distinguished by vitreoretinal degeneration, systemic features) ([Frontiers in Genetics 2025 RRD cohort](https://www.frontiersin.org/journals/genetics/articles/10.3389/fgene.2025.1485874/epub)); Marfan syndrome (ectopia lentis, systemic features — absent in MYP23); LEPREL1(P3H2)-related recessive high myopia with giant retinal tears, which "mimic[s] the phenotype of ocular Stickler syndrome" ([Magliyah et al., LEPREL1 paper, Lund record](https://lup.lub.lu.se/record/e0e40e9d-8090-4f6f-9420-bd304d54b45c)); other eoHM genes (ARR3, ZNF644, SLC39A5, SCO2, CTSH) ([Jiang 2014, PMID 25525168](https://pmc.ncbi.nlm.nih.gov/articles/PMC4112430)). A diagnostic clue for LRPAP1 disease: recessive childhood RRD **"without any signs of vitreoretinal degeneration"** ([Magliyah 2020](https://lup.lub.lu.se/record/7fab0a2f-9f53-4731-90ef-96873281ca2c)).
- **Screening:** no population screening; targeted carrier testing and early ophthalmic screening of at-risk sibs in known families is implied by the natural-history data.

---

## 11. Outcome/Prognosis

- **Survival/mortality:** normal life expectancy; no disease-specific mortality reported (ocular-only disease).
- **Visual morbidity is the central outcome.** Visual acuity is subnormal from childhood (20/60–20/100) even with full correction ([Aldahmesh 2013](https://pmc.ncbi.nlm.nih.gov/articles/PMC3738831/)). In the longitudinal cohort: 42% of children developed RRD by ~age 10; **all 4 primarily repaired eyes redetached due to proliferative vitreoretinopathy**; 2 eyes were inoperable; durable reattachment (≥6 months) was eventually achieved in 3 of 4 operated eyes but with final acuity of only 20/300–20/400; the authors conclude that "recessive LRPAP1 mutations confer a high risk of childhood-onset RRD and PVR," which "may lead to blindness" ([Magliyah 2020, PMID 31607522](https://lup.lub.lu.se/record/7fab0a2f-9f53-4731-90ef-96873281ca2c)).
- **Prognostic factors:** presence/age of RRD and development of PVR dominate visual prognosis; RRD eyes had significantly worse acuity at presentation and final visit than non-RRD eyes (P < 0.001) ([Magliyah 2020](https://lup.lub.lu.se/record/7fab0a2f-9f53-4731-90ef-96873281ca2c)). No molecular prognostic biomarkers exist.
- **QoL measures:** no published EQ-5D/SF-36/PROMIS data for this disease (not available).

---

## 12. Treatment

There is **no disease-specific or disease-modifying therapy**; management is that of extreme axial myopia with intensified retinal surveillance.

- **Optical/supportive:** refractive correction (spectacles/contact lenses), amblyopia management, and strabismus care are implied by the phenotype (esotropia/exotropia in most patients; amblyopia contributing to subnormal BCVA) ([Aldahmesh 2013](https://pmc.ncbi.nlm.nih.gov/articles/PMC3738831/)). NCIT terms for these interventions were not looked up this session, so none are given.
- **Prophylactic retinal laser:** the key disease-specific recommendation — "early childhood examination with additional close follow-up and prophylactic retinal laser should be considered" ([Magliyah 2020](https://lup.lub.lu.se/record/7fab0a2f-9f53-4731-90ef-96873281ca2c)).
- **Surgery:** retinal reattachment surgery for RRD; outcomes are guarded (universal redetachment after primary repair due to PVR; eventual 75% anatomic reattachment among operated eyes) ([Magliyah 2020](https://lup.lub.lu.se/record/7fab0a2f-9f53-4731-90ef-96873281ca2c)).
- **Pharmacotherapy/pharmacogenomics:** none specific; no PharmGKB/CPIC entries apply. Whether low-dose atropine (used in common childhood myopia progression) helps this Mendelian form is untested — no trial or report retrieved.
- **Advanced therapeutics:** no gene therapy, cell therapy, RNA therapy, or targeted therapy exists or is in trials for MYP23; no NCT identifiers were found. The zebrafish finding that "the use of a TGF-β inhibitor mitigated apoptosis in mutant embryos" ([Liu 2022, PMID 36261846](https://pmc.ncbi.nlm.nih.gov/articles/PMC9580148/)) identifies TGF-β signaling as a *preclinical* therapeutic hypothesis only; no refractive rescue was demonstrated.
- **Treatment algorithm (synthesized from the cohort literature):** molecular confirmation → early and serial dilated retinal examination from diagnosis → consider prophylactic laser to retinal breaks/suspicious areas → low threshold for detachment surgery with PVR-aware techniques → lifelong myopia-complication surveillance.

---

## 13. Prevention

- **Primary prevention:** not possible for the genotype; **genetic counseling** in consanguineous families (25% recurrence risk per pregnancy for carrier couples) and, where acceptable, carrier testing, prenatal diagnosis, or preimplantation genetic testing for known familial variants (standard autosomal-recessive counseling; no MYP23-specific guideline retrieved).
- **Secondary prevention:** presymptomatic/early ophthalmic screening of children in affected families; the natural-history study's central message is prevention of detachment-related blindness via "early childhood examination with additional close follow-up and prophylactic retinal laser" ([Magliyah 2020](https://lup.lub.lu.se/record/7fab0a2f-9f53-4731-90ef-96873281ca2c)).
- **Tertiary prevention:** prompt detachment repair and PVR management to preserve residual vision; protective eyewear and avoidance of ocular trauma are standard high-myopia advice (general practice; no MYP23-specific source).
- **Immunization, behavioral/lifestyle, public-health measures:** not applicable.

---

## 14. Other Species / Natural Disease

- **No naturally occurring LRPAP1-deficiency disease** has been reported in companion animals or wildlife in the sources retrieved; no OMIA entry was found this session (not retrieved — stated as a gap rather than an absence).
- **Orthologs:** mouse *Lrpap1* — MGI:96829, chromosome 5, confirmed human ortholog ([MGI](https://www.informatics.jax.org/accession/MGI:96829)); zebrafish *lrpap1* (CRISPR-targeted in the 2022 model) ([Liu 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9580148/)). Species: NCBITaxon:9606 (Homo sapiens), NCBITaxon:10090 (Mus musculus), NCBITaxon:7955 (Danio rerio).
- **Comparative biology:** the RAP→LRP chaperone axis is conserved across vertebrates — RAP-deficient mice reproduce the biochemical lesion (reduced mature LRP1 in liver and brain) ([Willnow 1995, PNAS](https://pmc.ncbi.nlm.nih.gov/articles/PMC41979)), and zebrafish lrpap1 mutants reproduce both the biochemical (TGF-β elevation) and ocular (myopic shift, scleral collagen disorganization) phenotypes

The report cut off mid-sentence in section 14. Rather than regenerate the whole document, here are the remaining sections (14 continued, and 15) plus the source list, so the entry is complete.

**Section 14, continued — comparative biology and transmission**

The RAP→LRP chaperone relationship is conserved across vertebrates. RAP-deficient mice reproduce the core biochemical lesion, with reduced mature LRP in liver and brain ([Willnow et al., PNAS 1995](https://pmc.ncbi.nlm.nih.gov/articles/PMC41979)), and the MGI knockout allele record notes that the protein is undetectable by immunoblot of liver and brain in homozygotes ([MGI:1857214](https://www.informatics.jax.org/allele/MGI:1857214)). Zebrafish lrpap1 mutants reproduce both the biochemical change (elevated TGF-β1) and the ocular phenotype ([Liu et al. 2022, PMID 36261846](https://pmc.ncbi.nlm.nih.gov/articles/PMC9580148/)). There is no zoonotic potential or cross-species transmission — this is a germline monogenic disorder.

**Section 15 — Model Organisms**

The best-characterized model is the **zebrafish lrpap1 mutant** (NCBITaxon:7955 (Danio rerio)), made by CRISPR/Cas9 targeting of exon 1, yielding a frameshift (p.Lys35Asnfs\*3) confirmed by Sanger sequencing. Mutants showed a raised eye-axis/body-length ratio at 1 and 2 months, a myopic shift in relative refractive error at 2 months (−0.159 ± 0.083 versus 0.003 ± 0.049 in wild type) progressing at 3 months, markedly reduced Lrpap1 protein, elevated TGF-β1, and — on transmission electron microscopy at 3 months — scleral collagen fibrils that were "thinner and more disordered." Apoptosis was detected mainly in choroid, with smaller amounts in sclera and iris. Pharmacologic manipulation supported the mechanism: a TGF-β agonist aggravated apoptosis in wild-type eyes and an inhibitor mitigated it in mutants ([Liu et al., Cell Commun Signal 2022;20:162; PMID 36261846; DOI 10.1186/s12964-022-00970-9](https://pmc.ncbi.nlm.nih.gov/articles/PMC9580148/)). Limitations: mutants also had shorter body length and shorter absolute eye axial length at 1 month, so the myopic finding rests on the eye-to-body ratio rather than absolute elongation; no refractive or axial rescue experiment was reported, only an apoptosis rescue; and the authors hedge their conclusion as lrpap1 deficiency "could lead to myopia."

For **mouse** (NCBITaxon:10090 (Mus musculus)), a constitutive *Lrpap1* knockout exists (MGI:96829 gene; knockout allele MGI:1857214, made by inserting a neomycin cassette into the leader-peptide-encoding sequence), and it established the chaperone function — RAP "is required for the proper folding and export of the receptors from the endoplasmic reticulum (ER) by preventing the premature binding of co-expressed ligands" ([Willnow et al., EMBO J 1996](https://pmc.ncbi.nlm.nih.gov/articles/PMC450198)). I want to flag a discrepancy here for the knowledge base: the 2013 discovery abstract asserts that "deficiency of the murine ortholog results in markedly abnormal globes consistent with the observed human phenotype," but the mouse eye data actually shown in that paper are for *Ctsh*−/− ("*Ctsh*−/− eyes displayed markedly abnormal posterior chamber that assumes a '<' configuration"), and my searches found no published ocular/refractive phenotyping of *Lrpap1*−/− mice. The *Lrpap1* knockout is described elsewhere as having no gross abnormalities while being difficult to breed. **The mouse ocular claim should therefore be recorded as unverified.** A separate, related model worth noting is retina/RPE-specific *Lrp2* inactivation, which models congenital high myopia in mouse — a different LRP-family gene, not *Lrpap1*.

Available resources: MGI/IMSR for the mouse allele, the China Zebrafish Resource Center (founder line CZ921) for the zebrafish. Patient-derived fibroblast cultures were used for the human immunoblot work in 2013, but no immortalized line, iPSC, or organoid model for MYP23 was found. No invertebrate or in vitro functional-screen model exists.

**Two caveats that matter for the knowledge-base entry.** First, the mouse ocular phenotype attributed to *Lrpap1* in the 2013 abstract is not substantiated by retrievable data, as described above. Second, variant nomenclature differs between sources: the 2013 paper reports c.605delA (p.Asn202Thrfs\*8) while the 2022 paper cites the same variant as c.605delT — prefer the original report's nomenclature.

**Sources**

- [Aldahmesh et al., Mutations in LRPAP1 Are Associated with Severe Myopia in Humans, Am J Hum Genet 2013;93(2):313–320, PMID 23830514](https://pmc.ncbi.nlm.nih.gov/articles/PMC3738831/)
- [Magliyah et al., Rhegmatogenous Retinal Detachment in Nonsyndromic High Myopia Associated with Recessive Mutations in LRPAP1, Ophthalmol Retina 2020;4(1):77–83, PMID 31607522](https://lup.lub.lu.se/record/7fab0a2f-9f53-4731-90ef-96873281ca2c)
- [Liu et al., Lrpap1 deficiency leads to myopia through TGF-β-induced apoptosis in zebrafish, Cell Commun Signal 2022;20:162, PMID 36261846](https://pmc.ncbi.nlm.nih.gov/articles/PMC9580148/)
- [Jiang et al., Invest Ophthalmol Vis Sci 2014;56(1):339–345, PMID 25525168](https://pmc.ncbi.nlm.nih.gov/articles/PMC4112430)
- [Feng et al., Mutational screening of SLC39A5, LEPREL1 and LRPAP1 in a cohort of 187 high myopia patients, Sci Rep 2017;7:1120, PMID 28442722](https://pmc.ncbi.nlm.nih.gov/articles/PMC5430800/)
- [MedGen C3809482, Myopia 23, autosomal recessive](https://www.ncbi.nlm.nih.gov/medgen/C3809482)
- [NCBI Gene 4043 (LRPAP1)](https://www.ncbi.nlm.nih.gov/gene/4043) · [Human Protein Atlas P30533](https://www.proteinatlas.org/P30533)
- [MGI:96829 (mouse Lrpap1)](https://www.informatics.jax.org/accession/MGI:96829) · [MGI:1857214 (knockout allele)](https://www.informatics.jax.org/allele/MGI:1857214)
- [Willnow et al., PNAS 1995](https://pmc.ncbi.nlm.nih.gov/articles/PMC41979) · [Willnow et al., EMBO J 1996](https://pmc.ncbi.nlm.nih.gov/articles/PMC450198)
- [AlEissa, Magliyah et al., Genes 2025;16(7):848](https://www.mdpi.com/2073-4425/16/7/848)
- [BMC Med Genomics 2023, eoHM in 928 families](https://pmc.ncbi.nlm.nih.gov/articles/PMC10579186)
- [Frontiers in Genetics 2025, high myopia with rhegmatogenous retinal detachment](https://www.frontiersin.org/journals/genetics/articles/10.3389/fgene.2025.1485874/epub)
- [PhenomeGene / HumanDiseaseGenes, LRPAP1](https://humandiseasegenes.nl/lrpap1/professionals)
- Ontology CURIEs verified via the [EBI Ontology Lookup Service (OLS4)](https://www.ebi.ac.uk/ols4)

One gap worth noting: PubMed itself blocked automated access during this session (HTTP 203 cookie wall), so the Magliyah 2020 citation details and PMID come from the Lund University Publications record rather than from PubMed directly, and I could not run a PubMed-side sweep for 2023–2026 LRPAP1 papers. Orphanet, gnomAD, and OMIA were likewise not reachable, so the prevalence, carrier-frequency, and veterinary sections rest on secondary resources or are marked unavailable.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 18 |
| Resolved | 18 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 9 |
| Quoted claims found in source | 9 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 18 |
| On topic | 12 |
| Off topic | 2 |

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMC:PMC41979` (5 mentions) - Functional expression of low density lipoprotein receptor-related protein is controlled by receptor-associated protein in vivo.
  - shared terms: gene
- `PMC:PMC450198` (5 mentions) - RAP, a specialized chaperone, prevents ligand-induced ER retention and degradation of LDL receptor-related endocytic receptors.
  - shared terms: gene

Weighed against this report's own most characteristic terms: `myopia`, `aldahmesh`, `lrpap1`, `magliyah`, `myp23`, `patient`, `retinal`, `gene`, `cohort`, `detachment`, `disease`, `session`, `axial`, `childhood`, `phenotype`, `familie`, `recessive`, `liu`, `extreme`, `variant`.

All extracted references resolved successfully.
Resolving is not the same as being relevant, though - see the references listed above as possibly off topic.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 28 |
| Resolved | 25 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 23 |
| Terms named correctly | 22 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `HP:0000505` (1 mention) - the report calls it "not verified this session"; HP calls it **Visual impairment**

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `MGI:96829` (6 mentions), reported as "mouse Lrpap1"
- `MGI:1857214` (6 mentions), reported as "knockout allele"