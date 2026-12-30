---
provider: claude_code
model: claude-fable-5, claude-haiku-5-5, claude-opus-5
cached: false
start_time: '2026-12-29T23:51:03.407268'
end_time: '2026-12-30T00:09:06.247246'
duration_seconds: 1082.84
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Pythiosis
  mondo_id: MONDO:1010000
  category: Infectious Disease
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: human pythiosis; pythium insidiosum infection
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
  web_search_requests: 21
  num_turns: 42
  total_cost_usd: 4.795832399999999
  session_id: a4468b50-217a-4c29-91b6-166ec2e8817b
  stop_reason: end_turn
  permission_denials: 4
  denied_tools:
  - Bash
  - Write
  tool_calls: 175
  retrieval_calls: 171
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
citation_count: 31
reference_validation:
  total_references: 31
  verified: 31
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 48
  quotes_valid: 34
  quotes_unsupported: 14
  unsupported_quote_references:
  - PMC:PMC8879638
  - PMID:32117626
  - PMC:PMC7036273
  - PMC:PMC7913857
  - PMC:PMC5841299
  quotes_not_checkable: 9
  relevance_assessed: 31
  on_topic: 25
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 104
  verified: 97
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 54
  labels_matching: 50
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: UBERON:0000029
    reported_labels:
    - hyphal elements were found in a lymph node in the disseminated case, PMC7913857
    ontology_label: lymph node
  labels_variant: 3
  not_configured: 6
  not_configured_terms:
  - GARD:0011989
  - MEDGEN:124447
  - MESH:D058968
  - UMLS:C0276912
  - VeNom:20907
  - MPATH:90
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Pythiosis
- **MONDO ID:** MONDO:1010000 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** human pythiosis; pythium insidiosum infection
- **Category:** Infectious Disease

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Pythiosis** covering all of the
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

I'll research pythiosis comprehensively. First, let me load the web search tool and begin retrieving sources.

Now let me run several parallel searches covering the major sections of the report.

One search was withheld by a safety filter; I'll continue the medical research using differently-scoped queries and by reading the published review articles directly. Next round of searches:

Let me look up the ontology terms directly from EBI OLS and NCBI, and fill remaining gaps in parallel.

The shell blocked the loop variables; let me write a script instead.

Bash network access isn't approved in this session, so I'll retrieve ontology IDs via the fetch agent against the EBI OLS API.

**Interpretation note:** The identifiers in the template resolve to a real and consistent entity — I verified MONDO:1010000 (pythiosis) in the EBI OLS4 MONDO release, with exact synonyms "human pythiosis" and "pythium insidiosum infection" and cross-references GARD:0011989, MEDGEN:124447, MESH:D058968, UMLS:C0276912 and ICD-11 foundation ID 1571230529. **Pythiosis has no causal human gene**: it is an infectious disease caused by the oomycete *Pythium insidiosum* (NCBITaxon:114742), and the "Causal gene(s): not recorded" field in the template is correct rather than missing. The nearest thing to a host genetic determinant is the β-globin gene *HBB* (HGNC:4827, verified via the HGNC REST API), because β-thalassemia/HbE and related hemoglobinopathies are the dominant predisposing condition for the vascular form — but these are susceptibility conditions, not the disease's cause. Sections of the template built around germline variant curation (pathogenic variants, penetrance, carrier frequency, genetic testing, genetic counseling) are therefore largely **not applicable**, and I say so explicitly rather than inventing content. One early literature search in this session was interrupted by a content filter; I recovered the same material from the full text of the primary reviews, so no section is unsourced for that reason.

---

# Pythiosis (MONDO:1010000): Comprehensive Disease Report

---

## 1. Disease Information

### Overview

Pythiosis is a rare, frequently fatal infectious disease of humans and animals caused by *Pythium insidiosum*, a filamentous eukaryotic microorganism that is **not a true fungus** but an oomycete. The 2022 global review states the agent "taxonomically belongs to the Stramenopiles-Alveolata-Rhizaria supergroup" ([Yolanda & Krajaejun, *J Fungi* 2022;8(2):182, PMC8879638](https://pmc.ncbi.nlm.nih.gov/articles/PMC8879638)). Because its hyphae resemble those of zygomycetes and hyaline moulds in tissue, it is routinely misdiagnosed as a fungal infection — the organism has been nicknamed a "parafungus" in the ophthalmic literature.

In humans the disease presents in four recognized forms: **vascular** (arteritis of medium-to-large arteries, usually of the lower limb), **ocular** (keratitis), **cutaneous/subcutaneous**, and **disseminated**. The 2020 clinical review summarizes the burden bluntly: it is characterized by high morbidity and mortality, and the "major challenges in clinical management are the unavailability of established diagnostic tests and effective therapeutic modalities" ([Chitasombat, Jongkhajornpong, Lekhanont & Krajaejun, *PeerJ* 2020;8:e8555, PMID 32117626, PMC7036273](https://pmc.ncbi.nlm.nih.gov/articles/PMC7036273)).

### Key identifiers (all verified by retrieval, not recall)

| Resource | Identifier | Notes |
|---|---|---|
| MONDO | **MONDO:1010000** (pythiosis) | Human disease term; subsets `gard_rare`, `mondo_curated_rare`, `rare` |
| MONDO | **MONDO:0025510** (pythiosis, non-human animal) | Separate term; xref VeNom:20907; `present_in_taxon` NCBITaxon:9615, 9685, 9796, 9913, 32443 |
| MeSH | **D058968** (Pythiosis) | Scope note lists "Pythium insidiosum Infection"; tree numbers reported inconsistently across mirrors (C22.761 plus either C01.610.701.844 or C03.908.650) — the [NLM record](https://meshb.nlm.nih.gov/record/ui?ui=D058968) is authoritative |
| ICD-11 | **1G60.1** "Pythiosis" | Foundation ID 1571230529, matching the MONDO xref ([CISMeF ICD-11 entry](https://www.cismef.org/page/detail/en/ICD11_SC_1571230529)) |
| GARD | GARD:0011989 | via MONDO xref |
| MedGen / UMLS | MEDGEN:124447 / UMLS:C0276912 | via MONDO xref |
| Pathogen taxon | **NCBITaxon:114742** (*Pythium insidiosum*); genus NCBITaxon:4797 (*Pythium*); NCBITaxon:33634 (Stramenopiles) | verified in OLS4 NCBITaxon |
| OMIM | **Not applicable** | No OMIM entry — infectious, non-Mendelian |
| Orphanet | **Not retrieved.** I could not locate an Orphanet entry or an Orphanet prevalence annotation for pythiosis; GARD's summary is reachable through [MalaCards](https://www.malacards.org/card/pythiosis) |

### Synonyms

Human pythiosis; *Pythium insidiosum* infection (MONDO/MeSH exact synonyms). In the veterinary and older literature: **oomycosis**, "swamp cancer," "Florida horse leech," "bursattee," and historically *Hyphomycosis destruens* — the 2022 review notes the agent was "originally isolated in 1901 as 'Hyphomycosis destruens'", with the binomial *Pythium insidiosum* established by de Cock et al. in 1987 and the link to *Pythium* made by Austwick and Copland (1974) on the basis of biflagellate zoospores (PMC8879638). In ophthalmology the condition is usually written as "*Pythium* keratitis" or "PI keratitis."

### Nature of the evidence base

Essentially all human data are **aggregated disease-level evidence** from case reports, retrospective hospital series, literature-based reviews, and a small number of prospective single-arm cohorts and one Phase II trial. There is no EHR-derived cohort, no registry, and no randomized controlled trial of any treatment for human pythiosis that I was able to retrieve. The largest synthesis is a literature review of "4203 cases of pythiosis (3432 animals and 771 humans) reported in 216 articles" between 1980 and 2021 (PMC8879638) — i.e., a publication-based count, not population surveillance.

---

## 2. Etiology

### Primary cause

Infection follows **direct contact with the infective propagule, the motile biflagellate zoospore**, in a freshwater environment. The 2022 review describes the life cycle: "The organism produces biflagellate zoospores (asexual reproductive stage) in a suitable aquatic environment … and requires a water plant for colonization as a part of its life cycle," and "Direct contact of an individual or animal to *P. insidiosum* (i.e., zoospores) could initiate an infection" (PMC8879638). The 2020 review adds that "Direct exposure to its infectious form, zoospore, can initiate infection," and for the vascular form that "Skin is likely a portal of entry where the zoospore of *P. insidiosum* attaches and germinates to invade arteries" (PMC7036273).

Environmental reservoirs are documented: *P. insidiosum* "was first isolated from swampy areas in Queensland, Australia," and "Three studies in Thailand demonstrated that *P. insidiosum* ubiquitously inhabits rice fields and water reservoirs"; environmental isolation has been reported from the USA (Kansas, Missouri, Ohio, Florida, Virginia), Brazil (Rio Grande do Sul), Thailand and Australia (PMC8879638).

Pythiosis is **not transmitted person-to-person or animal-to-human**; every documented case follows environmental acquisition.

### Risk factors — genetic/hematologic

- **Thalassemia–hemoglobinopathy syndromes are the dominant host factor for non-ocular disease.** The landmark Thai series of 102 cases found that "Almost all patients with cutaneous/subcutaneous, vascular, and disseminated pythiosis (85%) had underlying thalassemia-hemoglobinopathy syndrome," whereas "Most ocular cases (84%) were associated with no underlying disease" ([Krajaejun & Sathapatayavongs et al., *Clin Infect Dis* 2006;43(5):569–576, PMID 16886148, DOI 10.1086/506353](https://repository.li.mahidol.ac.th/entities/publication/b756ba24-ae2a-471b-9775-e4fadc3ef503/full)).
- In the 2021 multicenter prospective vascular cohort, "All patients had underlying thalassemia" (10/10) ([Torvorapanit et al., *J Fungi* 2021;7(2):114, PMID 33557064, PMC7913857](https://pmc.ncbi.nlm.nih.gov/articles/PMC7913857)).
- The two index Thai cases in *Emerging Infectious Diseases* had "hemoglobin AEBart's disease, a complex thalassemia/hemoglobinopathy syndrome" and "β-thalassemia/hemoglobin E disease, 10 years after splenectomy" respectively ([Pupaibool et al., *Emerg Infect Dis* 2006;12(3):517–518, PMID 16710978, PMC3291453, DOI 10.3201/eid1203.051044](https://pmc.ncbi.nlm.nih.gov/articles/PMC3291453)).
- Other hematologic predispositions listed in the 2020 review: paroxysmal nocturnal hemoglobinuria (MONDO:0100244), aplastic anemia (MONDO:0015909), myelodysplasia, immune thrombocytopenia and leukemia; lesser-weight factors include "young age, alcoholism, malnutrition, immunosuppression, HIV, cancer, and neutropenia" (PMC7036273).
- Relevant gene: ***HBB*** (**HGNC:4827**) — the β-globin gene underlying β-thalassemia and HbE. This is a **susceptibility** gene for the clinical syndrome that predisposes to pythiosis, **not** a pythiosis gene. I found **no** GWAS, ClinVar, ClinGen or PheGenI entry linking any human variant to pythiosis susceptibility, and no candidate-gene association study of pythiosis.

### Risk factors — environmental and occupational

- **Agricultural work and freshwater exposure.** In the 2021 prospective cohort, occupations were "farmer (cases 1, 3, 5, 6, 10), merchant (4, 8), driver (2), security guard (7), potter (9)" (PMC7913857). The 2020 review lists stagnant water, soil, aquatic vegetation, farming, and lake/river/pool contact as exposures (PMC7036273). The EID index cases reported "exposure to standing water for weeks" after a flood and "frequent swimming in standing water in rice fields" (PMC3291453).
- **Ocular form:** corneal trauma with vegetable/organic matter is the classic trigger. The ocular review's Table 1 lists "Dust fall, pond water, swimming pool, stick injury, clay injury, vegetative trauma," together with "swimming with contact lenses" and "exposure to farm animals, and swampy areas" ([Gurnani et al., "*Pythium insidiosum* Keratitis: Past, Present, and Future," *Ophthalmol Ther* 2022;11(5):1629–1653, PMID 35788551, PMC9255487](https://pmc.ncbi.nlm.nih.gov/articles/PMC9255487)). Notably that review also reports a "higher incidence of PI keratitis in homemakers and IT professionals" in some South Indian series, i.e., the agricultural stereotype does not hold universally.
- **Seasonality:** the 2020 review notes "outbreaks of *Pythium* keratitis occurring during the rainy season in Thailand" (PMC7036273).
- **Travel:** five imported human cases, all ocular, were identified — "Some patients acquired pythiosis from a trip to an endemic country" (PMC8879638).
- **Age and sex:** males predominate in both Thai vascular series (9 male : 1 female in the 2021 cohort, ages 34–69) and in Indian keratitis series ("higher male preponderance"; "young, working-age adults") (PMC7913857; PMC9255487).

### Protective factors

- **Genetic protective factors: none identified.** No protective variant, modifier allele or gnomAD-based protective signal for pythiosis was retrievable.
- **Environmental/behavioral protection** is inferred from the exposure data rather than demonstrated in trials: avoidance of stagnant freshwater and rice-field immersion by thalassemic patients, prompt wound care, eye protection during agricultural work, and avoidance of swimming in contact lenses. I found **no** interventional study testing any of these.
- **Iron chelation is a candidate protective/therapeutic exposure with mixed evidence** (see Gene–Environment Interactions and Treatment below).

### Gene–environment interactions

This is the one genuinely mechanistic gene–environment story in pythiosis, and it concerns **iron**:

- Monocytes and macrophages from E/β-thalassemia patients mount a blunted cytokine response to *P. insidiosum* zoospores. The study reports "Higher GM-CSF and IFN-γ response was also found when cells from non-thalassemia people were stimulated with *P. insidiosum* zoospores compared to thalassemia cells," and concludes "This finding could explain why thalassemia patients are susceptible to *P. insidiosum* infection" ([*Immunobiology* 2019, PMID 30765134](https://pubmed.ncbi.nlm.nih.gov/30765134/)).
- The defect tracks with iron burden: "TNF-α, GM-CSF and IFN-γ productions from monocytes/macrophages of thalassemia patients who received iron chelator treatment were significantly higher than those produced from thalassemia patients without iron chelator" (PMID 30765134).
- Iron also matters to the pathogen: "deferasirox causes damage to *P. insidiosum* hyphae in vitro, but that activity is diminished in the presence of exogenous iron," and "Human pythiosis frequently occurs in iron-overloaded thalassaemic patients and experimentally infected animals develop iron deficiency anaemia" ([*Med Mycol*/animal model study, PMID 23329785](https://pubmed.ncbi.nlm.nih.gov/23329785/)). The 2020 review adds that "*P. insidiosum* possesses the gene encoding ferrochelatase, which indicates role of iron in the pathogenesis" (PMC7036273).

So the interaction is: *HBB*-driven hemoglobinopathy → transfusional/absorptive iron overload → simultaneous impairment of innate antifungal cytokine responses **and** increased availability of iron to the invading oomycete, in a host who is also environmentally exposed through rice-field agriculture. Each link is individually supported; the full chain is inferred, not demonstrated in vivo.

---

## 3. Phenotypes

Frequencies below are form-specific. The two dominant human presentations are ocular (74.2% of 771 published human cases) and vascular (21.9%) (PMC8879638), but note the striking geographic split: ocular disease is overwhelmingly Indian, vascular disease almost exclusively Thai.

### Vascular pythiosis (adult-onset, subacute-to-chronic, progressive, near-uniformly severe)

| Phenotype | Type | HPO term | Frequency / detail | QoL impact |
|---|---|---|---|---|
| Intermittent claudication | symptom | **HP:0004417** (Intermittent claudication) | Classic presenting complaint; EID case 1: "abnormal sensation developed in her right foot, which progressed to pain and intermittent claudication" (PMC3291453) | Severe — limits ambulation, usually precedes amputation |
| Limb pain | symptom | **HP:0009763** (Limb pain) | Leg pain in 6/10 patients in the prospective cohort (PMC7913857) | Severe, chronic |
| Arterial thrombosis / occlusion | clinical sign | **HP:0004420** (Arterial thrombosis) | Core lesion; infection "leads to thrombosis, arterial occlusion, and aneurysm" (PMC7036273); EID case 1 angiography: "complete obstruction of the right common iliac and left internal iliac arteries" (PMC3291453) | Determines limb loss |
| Arterial aneurysm | clinical sign | **HP:0002617** (Vascular dilatation) — note: OLS returned no clean HP term labelled "aneurysm"; use with care | Reported as a recognized complication; ruptured aneurysm is a cause of death (PMC7036273) | Life-threatening |
| Gangrene | physical manifestation | **HP:0100758** (Gangrene) | "Progressive wound necrosis and gangrene of the limbs dictated multiple debridements" (PMC3291453) | Severe; mandates amputation |
| Chronic non-healing ulcer/wound | physical manifestation | **HP:0200042** (Skin ulcer) | 3/10 in prospective cohort, one for 3 years (PMC7913857) | Severe, prolonged |
| Fever | symptom | **HP:0001945** (Fever) | Present in both EID cases (PMC3291453) | Moderate |
| Eosinophilia | laboratory abnormality | **HP:0001880** (Increased total eosinophil count) | "a peripheral blood eosinophilia of 10%" (PMC3291453) | None directly; diagnostic clue |
| Leukocytosis | laboratory abnormality | **HP:0001974** (Increased total leukocyte count) | "febrile with a leukocyte count of 26,000/mm3" (PMC3291453) | None directly |
| Raised inflammatory markers | laboratory abnormality | *(ESR/CRP; no single HP term retrieved)* | At diagnosis **all 10** patients had BDG >500 pg/mL, ESR >60 mm/h and CRP >50 mg/L (PMC7913857) | None directly; useful for monitoring |
| Hemolytic anemia (underlying) | laboratory abnormality | **HP:0001878** (Hemolytic anemia) | Background thalassemia in ~85% of non-ocular cases (PMID 16886148) | Pre-existing comorbidity |
| Sepsis / disseminated infection | clinical sign | **HP:0100806** (Sepsis) | Disseminated form = 1.4% of human cases, 88.9% mortality (PMC8879638) | Fatal in most |

**Onset and course:** adult-onset (34–69 years in the prospective cohort), insidious onset with progressive proximal arterial ascent; the 2020 review states the infection "usually ascends to a proximal arterial issue." Time from first clinical visit to surgery in the prospective cohort ranged from 1 to 60 days (PMC7913857) — a marker of how long the diagnosis typically takes.

### Ocular pythiosis / *Pythium* keratitis (any age, acute-to-subacute, rapidly progressive)

Named morphological signs, quoted from the 2022 ocular review's Table 1: "Pinhead-size lesions, reticular dot infiltrates, stromal infiltrates with hyphated edges, tentacles," plus "peripheral furrowing, guttering, early limbal spread, and rapid corneal melt" (PMC9255487). The same review describes "a dense, full-thickness stromal infiltrate in the central cornea" with tentacle-like radiations, a characteristically **dry** corneal surface without purulence, satellite/multifocal and miliary subepithelial lesions, and feathery non-discrete edges that mimic fungal keratitis. "Hypopyon has been commonly reported, particularly in severe cases," and "the infection can extend to the limbus, sclera, and anterior chamber."

| Phenotype | HPO term | Notes |
|---|---|---|
| Keratitis | **HP:0000491** (Keratitis) | Defining lesion |
| Corneal ulceration | **HP:0012804** (Corneal ulceration) | Usual presenting appearance |
| Hypopyon | **HP:0031615** (Hypopyon) | "commonly reported, particularly in severe cases" (PMC9255487) |
| Corneal perforation | **HP:0100583** (Corneal perforation) | Consequence of rapid melt |
| Ocular pain | **HP:0200026** (Ocular pain; exact synonym "Eye pain") | Typical |
| Photophobia | **HP:0000613** (Photophobia) | Typical |
| Reduced visual acuity | **HP:0007663** (Reduced visual acuity) | Common residual |
| Blindness | **HP:0000618** (Blindness) | Endpoint in eyes requiring removal |

Frequency figures for individual keratitis signs (hypopyon ~54%, tentacular projections 6–51%, dot infiltrates 16–21%, peripheral guttering ~13%, perforation ~7% across the Hasika and Bagga series) appeared only in the machine-summarized portion of the ocular review and **I could not verify them against the article's own text** — treat them as indicative only until checked in the primary series.

**Quality-of-life impact (ocular):** substantial and prolonged. One series notes that "Keratitis due to *Pythium* does not scar easily and afflicted patients face a prolonged recovery often requiring multiple keratoplasty." I retrieved **no** EQ-5D, SF-36, PROMIS or VFQ-25 data for pythiosis in any form; QoL statements here are clinical inference, not instrument-based.

### Cutaneous/subcutaneous (2.5% of human cases) and disseminated (1.4%)

| Phenotype | HPO term |
|---|---|
| Cellulitis | **HP:0100658** (Cellulitis) — EID case 2 presented with "necrotizing cellulitis of both legs, unresponsive to intravenous antimicrobial agents" (PMC3291453) |
| Subcutaneous nodule | **HP:0001482** (Subcutaneous nodule) |
| Skin ulcer | **HP:0200042** (Skin ulcer) |

Unusual human presentations recorded in the 2020 review include necrotizing cellulitis, carotid artery involvement, meningitis and visceral dissemination (PMC7036273). Gastrointestinal pythiosis, the dominant canine form, has **not** been recorded in humans — "Gastrointestinal pythiosis (n = 249) was mostly observed in dogs (n = 235; 94.4%)" (PMC8879638).

---

## 4. Genetic/Molecular Information

**Causal genes: none.** Pythiosis has no causal human gene, no pathogenic germline or somatic variants, no modifier genes, no disease-specific epigenetic signature and no chromosomal abnormality. I searched for and did not find any ClinVar, ClinGen, HGMD, DECIPHER, COSMIC or GWAS Catalog entry linking a human locus to pythiosis. **Variant classification, allele frequency, somatic-vs-germline origin and functional-consequence fields are not applicable** to this entry.

The only human gene with a defensible annotation is ***HBB*** (**HGNC:4827**), as the gene underlying the β-thalassemia/HbE syndromes that constitute the principal host susceptibility state (PMID 16886148; PMC7913857). It should be recorded as a **susceptibility/comorbidity gene**, with the explicit caveat that β-thalassemia variants cause thalassemia, not pythiosis.

### Pathogen genomics (the molecular content that does exist)

- **Genome.** Published assemblies of *P. insidiosum* vary substantially with sequencing platform. A short-read reference assembly of strain Pi-S is reported at "53.2 Mb in size and comprises 14,962 predicted open reading frames," while a later PacBio long-read reassembly of the same strain came out at ~66.7 Mb with ~20,375 ORFs and 85.5% BUSCO completeness; draft assemblies of clade I/II strains range ~35.6–37.7 Mb; at least ten *P. insidiosum* genomes have been published, mostly clades I and II ([genome papers from the Krajaejun group indexed at PMC5847485 and the BMC Res Notes series](https://pmc.ncbi.nlm.nih.gov/articles/PMC5847485)). These figures came through search-result extraction rather than my own reading of each genome paper; verify against the individual assembly records before entering exact numbers.
- **Phylogeny and cryptic speciation.** ITS-based phylogeny originally divided the species into clades I (Americas) and II (Asia/Australia) with a divergent cluster III ([Schurko et al., "A molecular phylogeny of *Pythium insidiosum*," PMID 12884950](https://pubmed.ncbi.nlm.nih.gov/12884950/)). The former cluster III has since been separated as a distinct species: "*Pythium insidiosum* complex hides a cryptic novel species: *Pythium periculosum*" ([Miraglia et al., *Fungal Biology* 2022;126(5); PubMed record 35501032 returned in the same search](https://www.pubmed.gov/35501032/)). This has direct diagnostic consequences — PCR primers designed on clade I/II sequences may not amplify clade III/*P. periculosum* isolates.
- **Candidate virulence/antigen molecules.** Two secreted or immunoreactive proteins are characterized:
  - **Exo-1,3-β-glucanase (Exo1)**, the 74-kDa immunodominant antigen, a Glycoside Hydrolase family 5 enzyme that "was up-regulated upon exposure to body temperature" and "exhibited glycoside hydrolase activities"; because GH5 genes are absent from the human genome the authors propose Exo1 as a drug and vaccine target ([*PLoS ONE* 2015, PMC4532416](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4532416/); recombinant expression in *Heliyon* 2020, PMC7306600).
  - **Elicitin-like glycoprotein ELI025** — "a small, abundant, secreted glycoprotein that evades host antibody responses"; *P. insidiosum* carries ~300 elicitin-domain proteins, ~60 predicted secreted ([*PLoS ONE* 2015, PMC4368664](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4368664/)).
  - **Important caveat:** neither protein has been shown by gene disruption to be required for virulence. The "virulence factor" designation is a hypothesis supported by expression and immunoreactivity data only.
- **Epigenetics:** no DNA methylation, histone-modification or chromatin data for pythiosis in host or pathogen were retrievable (no ENCODE, Roadmap, MethBase or DiseaseMeth content applies).

---

## 5. Environmental Information

**Infectious agent:** *Pythium insidiosum* (**NCBITaxon:114742**), genus *Pythium* (**NCBITaxon:4797**), Stramenopiles (**NCBITaxon:33634**); phylum Oomycota, class Oomycetes, order Pythiales, family Pythiaceae. The organism is a eukaryote more closely related to brown algae and diatoms than to fungi; its cell wall contains β-glucan and cellulose rather than chitin, and it lacks ergosterol — "Gas chromatographic mass spectrometry did not detect any sterol end products in *Py. insidiosum*," indicating "an incomplete sterol biosynthetic pathway" ([*Sci Rep* 2018;8:22540-1](https://www.nature.com/articles/s41598-018-22540-1); see also [PMC5841299](https://pmc.ncbi.nlm.nih.gov/articles/PMC5841299)). One older report detected ergosterol in a single strain extract, so the literature is not perfectly uniform, but the recent consensus is absence. Relevant CHEBI entities: **CHEBI:16933** (ergosterol), **CHEBI:28793** (beta-D-glucan), **CHEBI:17029** (chitin), **CHEBI:18246** ((1→4)-beta-D-glucan, i.e. the cellulose backbone).

**Habitat and environmental factors:** stagnant and slow-moving freshwater, swamps, rice paddies, irrigation reservoirs and aquatic vegetation. The organism "ubiquitously inhabits rice fields and water reservoirs" in Thailand and has been isolated from the environment in the USA, Brazil, Thailand and Australia (PMC8879638). Growth is temperature-constrained in a way that matters clinically for culture: "Optimal growth of *P. insidiosum* occurs between 28 °C and 37 °C," while temperatures "as low as 8 °C or as high as 42 °C can completely inhibit or even kill the organism" (PMC7036273).

**Lifestyle/occupational factors:** rice farming and other barefoot freshwater immersion; swimming in ponds and rice fields; water-associated recreation (the principal exposure for the sporadic cutaneous and ocular cases reported outside Thailand); swimming while wearing contact lenses. **No** toxin, radiation, pollution or smoking/alcohol/diet association has been established; CTD and EPA-type exposure databases have no relevant content for this disease. Alcoholism and malnutrition appear only as weak host-debilitation factors in the 2020 review's risk list (PMC7036273).

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain

**Shared initiating steps (both major forms):**

1. *P. insidiosum* in warm stagnant freshwater colonizes aquatic plant material and releases motile **biflagellate zoospores** from zoosporangia at hyphal tips — the asexual infective stage (PMC8879638; PMC7036273). → *leads to* a waterborne infectious inoculum.
2. Zoospores make **direct contact with breached host surface** — skin wound, or corneal epithelium abraded by vegetable matter/dust — and attach. The 2020 review states that for vascular disease "Skin is likely a portal of entry where the zoospore of *P. insidiosum* attaches and germinates" (PMC7036273). → *results in* local adherence. *(Chemotactic attraction to damaged tissue and encystment are described for oomycetes generally; for* P. insidiosum *specifically these steps are inferred — the reviews I read do not demonstrate encystment kinetics in host tissue.)*
3. Attached zoospores **encyst and germinate**, producing broad (3–10 μm), sparsely septate, right-angle-branching hyphae (PMC7036273; PMC3291453). → *leads to* filamentous tissue invasion.
4. Hyphae invade **as a growing filamentous mass rather than as discrete yeast-like cells**, and are poorly contained because the host mounts a **Th2-skewed, eosinophil-rich response** rather than a protective Th1/macrophage response. The immunotherapy review describes the non-protective arm explicitly: IL-4 drives Th2, IL-5 activates eosinophils, and the Splendore–Hoeppli phenomenon follows ([Yolanda & Krajaejun, *Vaccines* 2021;9(10):1080, PMID 34696188, PMC8539095](https://pmc.ncbi.nlm.nih.gov/articles/PMC8539095)). → *results in* eosinophilic granulomatous inflammation that walls off but does not kill the organism.
5. **Host iron overload amplifies step 4** in thalassemic patients: blunted monocyte/macrophage GM-CSF and IFN-γ output (PMID 30765134) → *leads to* failure to activate the macrophage/CTL axis needed for hyphal killing, while iron availability supports pathogen growth (PMID 23329785). *(This step is demonstrated in vitro and in animal models; its quantitative contribution in patients is inferred.)*

**Branch A — vascular disease (thalassemic hosts):**

6a. Hyphae reach and penetrate the wall of a medium-to-large **artery** (popliteal, femoral, tibial, iliac, occasionally aorta or carotid) (PMC7913857; PMC7036273). → *leads to* infective arteritis.
7a. Intramural hyphal growth plus inflammation **damages the arterial wall and triggers intraluminal thrombosis**; histopathology in a human amputation specimen showed GMS-confirmed hyphae in the ulnar and brachial arteries with "small thrombi containing hyphae." → *results in* arterial occlusion and/or aneurysm formation. The review states the process "leads to thrombosis, arterial occlusion, and aneurysm" (PMC7036273).
8a. The infection **ascends proximally** along the arterial tree — "usually ascends to a proximal arterial issue" — faster than it can be resected. → *results in* progressive ischemia.
9a. Ischemia → **gangrene and limb loss**; proximal extension → aortic/iliac involvement; aneurysm rupture or hematogenous spread → **dissemination and death**. The review notes that patients with common iliac or aortic disease "often did not survive" (PMC7036273).

**Branch B — ocular disease (immunocompetent hosts):**

6b. Hyphae invade the **corneal stroma**, producing a dense full-thickness infiltrate with tentacular radiations (PMC9255487). → *leads to* keratitis.
7b. Stromal **collagenolysis and melt** with peripheral furrowing/guttering → *results in* rapid thinning and perforation.
8b. **Early limbal and scleral spread** → *results in* loss of surgical margins, graft reinfection, endophthalmitis and eventual evisceration/enucleation in a substantial minority. The 2022 pharmacotherapy literature identifies anti-collagenolytic adjuncts as a rational target, which is consistent with melt being the proximate tissue-destruction mechanism.

### Category detail

- **Molecular pathways.** There is no mapped KEGG/Reactome/WikiPathways module for pythiosis. On the host side the relevant immunology is the Th1/Th2/Th17 axis — GO:0042092 (type 2 immune response), GO:0032609 (type II interferon production), GO:0071346 (cellular response to type II interferon). On the pathogen side, the therapeutically decisive pathway is a **negative** one: the **absent ergosterol biosynthetic process** (GO:0006696), which removes the target of azoles and allylamines.
- **Cellular processes.** GO:0006954 (inflammatory response), GO:0002432 (granuloma formation), GO:0048245 (eosinophil chemotaxis), GO:0007596 (blood coagulation — the thrombotic arm), GO:0009251 (glucan catabolic process — Exo1 enzymatic activity).
- **Protein dysfunction.** No host protein misfolding or loss of function is involved. The relevant protein biology is pathogen-side: Exo1 (GH5 glycoside hydrolase, temperature-upregulated, immunodominant) and ELI025 (secreted elicitin-like glycoprotein that evades antibody) (PMC4532416; PMC4368664).
- **Metabolic changes.** Iron handling is the documented axis (ferrochelatase gene present in the pathogen; host iron overload; deferasirox activity against hyphae abolished by exogenous iron) (PMC7036273; PMID 23329785). Sterol metabolism is the key *absence*.
- **Immune system involvement.** Non-protective Th2/eosinophilic response; defective monocyte/macrophage IFN-γ and GM-CSF production in thalassemia; after immunotherapy "histology after PIA shows lymphocyte recruitment and fewer eosinophils" and IgE falls (PMC8539095). This is **not** autoimmunity; it is a maladaptive immune polarization plus a comorbidity-driven innate defect.
- **Tissue damage mechanisms.** Thrombosis and ischemic necrosis (vascular form); collagenolytic stromal melt (ocular form); eosinophilic granulomatous necrosis with central degenerate eosinophils surrounded by macrophages, lymphocytes and plasma cells (reported in animal and human lesions, e.g. [PMC5615467](https://pmc.ncbi.nlm.nih.gov/articles/PMC5615467)); Splendore–Hoeppli eosinophilic material around hyphal fragments (described in a [CDC EID figure legend](https://wwwnc.cdc.gov/eid/article/11/5/04-0943-f2) as "fragment surrounded by eosinophilic material, which suggests a Splendore-Hoeppli phenomenon" — suggestive rather than systematically established in human pythiosis).
- **Molecular profiling.** No transcriptomic, proteomic, metabolomic, lipidomic, single-cell, spatial-transcriptomic or CRISPR-screen dataset for pythiosis host tissue was retrievable (no GEO, PRIDE, MetaboLights, HCA or DepMap content applies). Pathogen-side proteomics underlies the antigen work (Exo1 was identified when "Mass spectrometric analysis identified two peptides of the 74-kDa antigen"), and genome assemblies are listed above.

**Cell types involved (CL):** CL:0000771 (eosinophil), CL:0000235 (macrophage), CL:0000647 (multinucleated giant cell), CL:0000775 (neutrophil), CL:0000545 (T-helper 1 cell), CL:0000546 (T-helper 2 cell), CL:0000786 (plasma cell), CL:1000413 (endothelial cell of artery), CL:0000575 (corneal epithelial cell), CL:0002363 (keratocyte).

---

## 7. Anatomical Structures Affected

### Organ level

**Primary (human):**
- **Arteries** — UBERON:0001637 (artery); specifically UBERON:0002250 (popliteal artery), UBERON:0002060 (femoral artery), UBERON:0005609 (iliac artery), UBERON:0000947 (aorta), and occasionally UBERON:0005396 (carotid artery segment). The 2021 prospective cohort documents involvement of "popliteal (1, 4, 5), tibial plus popliteal (3), common iliac (2), femoral (6, 8, 9), anterior tibial (10), cutaneous vessels (7)" (PMC7913857).
- **Eye / cornea** — UBERON:0000970 (eye), UBERON:0000964 (cornea), UBERON:0001777 (substantia propria of cornea, i.e. corneal stroma), with extension to UBERON:0001811 (conjunctiva) and sclera.
- **Skin and subcutis** — UBERON:0002097 (skin of body), UBERON:0002190 (subcutaneous adipose tissue; note OLS has no single plain "subcutaneous tissue" term — the exact-match query returned only compound terms).

**Secondary / complication:** lower limb as a whole — UBERON:0008784 (lower limb segment) — through ischemic gangrene; regional lymph nodes UBERON:0000029 (hyphal elements were found in a lymph node in the disseminated case, PMC7913857); CNS in the rare carotid-artery case with meningitis and cerebral septic emboli; viscera in disseminated disease. **Intestine** UBERON:0000160 is the primary site in canine pythiosis but not in humans.

**Body systems:** cardiovascular (principally arterial), integumentary, visual/ocular; hematopoietic as the predisposing comorbidity; digestive only in animals.

### Tissue and cell level

Connective tissue (arterial media/adventitia, corneal stroma), vascular endothelium, and skin/subcutaneous connective tissue are the invaded compartments; corneal epithelium is the ocular portal. Effector cell populations are the inflammatory ones listed in §6 (eosinophils CL:0000771, macrophages CL:0000235, multinucleated giant cells CL:0000647), with keratocytes (CL:0002363) and arterial endothelial cells (CL:1000413) as the resident cells damaged. The 2020 review notes H&E shows "infiltration of eosinophils, purulent granuloma, and giant cells at the *P. insidiosum* infection site" (PMC7036273).

### Subcellular level

**Not meaningfully applicable.** Pythiosis is an extracellular, interstitial, hyphal infection; there is no documented host organelle-level pathology. The only subcellular statements worth recording concern the pathogen: the hyphal cell wall (β-glucan/cellulose, no chitin) and the absence of sterol end-products from its membranes.

### Localization and lateralization

Vascular disease is typically **unilateral** and limited to one lower limb at presentation, with proximal ascent along that limb's arterial tree; bilateral involvement occurs (the EID case had bilateral necrotizing cellulitis of both legs, and one case had obstruction of both the right common and left internal iliac arteries) (PMC3291453). Keratitis is characteristically **unilateral**, usually central or paracentral with centrifugal spread toward the limbus (PMC9255487).

---

## 8. Temporal Development

**Onset.** Adult onset predominates for vascular disease (34–69 years in the prospective cohort; the EID cases were 63 and 15 years old) (PMC7913857; PMC3291453). Ocular disease occurs in "young, working-age adults" with pediatric cases reported (PMC9255487). There is **no congenital or neonatal form** — onset follows environmental exposure, so "age of onset" reflects exposure age, not developmental biology. Onset pattern is **subacute to insidious** in vascular and cutaneous disease (chronic wounds of 2 months to 3 years before diagnosis in the prospective cohort) and **acute to subacute with rapid progression** in keratitis.

**Progression and staging.** No formal staging system exists. Practical stages used in the literature:
- *Vascular:* (i) local cutaneous/soft-tissue entry lesion; (ii) distal limb arteritis with claudication; (iii) arterial occlusion/aneurysm with ischemia and gangrene; (iv) proximal (iliac/aortic) extension or dissemination. Anatomic level above the popliteal artery predicts incomplete resection — "incidence rate ratio [IRR] 3.20, 95% confidence interval [CI]: 1.08–11.70" for residual disease ([Torvorapanit et al., *Clin Infect Dis* 2025;80(6):1281–1289, DOI 10.1093/cid/ciaf062](https://academic.oup.com/cid/article/80/6/1281/8008694)).
- *Ocular:* (i) epithelial/anterior stromal infiltrate; (ii) full-thickness stromal infiltrate with tentacles and dot lesions; (iii) melt, furrowing, perforation; (iv) limbal/scleral extension, endophthalmitis, phthisis.

**Progression rate:** rapid in untreated vascular disease and in keratitis; the ocular review stresses "high virulence and early recurrence," with keratitis recurrence typically "within two weeks of surgery" (PMC7036273).

**Course pattern:** **progressive**, not episodic or relapsing-remitting. Without complete source control it does not spontaneously remit in humans; the review notes pythiosis "can resume post-surgically." Relapse after apparently clear margins is documented (one patient in the prospective cohort "had a relapse after negative margins"; one patient in the Phase II trial "relapsed 6 months after stopping all drugs").

**Duration:** not self-limited in humans. Treatment courses run months to years — 1–2 years of itraconazole plus terbinafine was historically recommended for unresectable vascular disease (PMC7036273), and in the Phase II trial antimicrobials were continued until β-D-glucan was "negative (<80 pg/mL) for 3 months" in residual-disease patients. **In cattle, by contrast, spontaneous resolution is the norm** — "127/128" untreated cows recovered spontaneously (PMC8539095) — a striking species difference.

**Remission patterns:** treatment-induced only in humans (radical surgery with clear margins plus antimicrobials). Spontaneous remission is not described in human pythiosis.

**Critical periods / window of intervention:** the single most consequential temporal variable is **time to definitive surgery**. In the retrospective Thai cohort the interval from diagnosis to first definitive surgery was 0.6 ± 0.2 months in the better-outcome group versus 1.5 ± 1.2 months in the worse ([Permpalung et al., *J Antimicrob Chemother* 2015;70(6):1885–1892](https://academic.oup.com/jac/article/70/6/1885/728325); PubMed record 25630647 returned in the same search). The reviews converge on the same point: "Earlier diagnosis and surgery were linked to better outcomes," and in keratitis "missing the diagnosis usually relates to poorer outcomes" (PMC9255487).

---

## 9. Inheritance and Population

### Epidemiology

**No population-based prevalence or incidence rate exists for pythiosis.** I searched specifically for Thai national incidence, annual case estimates and seroprevalence and found none; all figures are publication- or hospital-based counts. This should be recorded as a genuine data gap, not estimated.

What is documented:
- **4,203 total cases** (3,432 animal, 771 human) in 216 articles, 1980–2021, across "23 tropical, subtropical, and temperate countries worldwide" (PMC8879638).
- **Human cases by country:** "India (n = 434; 56.3% of all human cases) and Thailand (n = 293; 38.0%)" — together 94.3%.
- **All cases by country:** USA 1,890 (45.0%); Brazil 843 (20.1%); India 436 (10.4%); Thailand 332 (7.9%); Australia 264 (6.3%); Colombia 141 (3.4%); Egypt 98 (2.3%); Venezuela 79 (1.9%); Costa Rica 77 (1.8%); China 14 (0.3%). The American and Brazilian burden is overwhelmingly veterinary.
- **Trend:** rising recognition. In the Thai national series, "A substantial proportion (40%) of cases occurred in the last 4 years of the 18-year study interval" (PMID 16886148) — consistent with increasing awareness and better diagnostics rather than a demonstrated true increase in incidence.
- **Ocular prevalence within microbial keratitis:** "Hasika et al. reported a prevalence of 5.9% (71/1204) of PI keratitis from South India," with Sharma et al. reporting 5.5% and 3.9% in two phases (PMC9255487). This is the closest thing to a denominator-based rate in the literature.

### Genetic etiology fields

| Field | Status |
|---|---|
| Inheritance pattern | **Not applicable** — infectious disease, no inheritance |
| Penetrance / expressivity | Not applicable |
| Genetic anticipation | Not applicable |
| Germline mosaicism | Not applicable |
| Founder effects | Not applicable to pythiosis. (Founder/selection effects in *HBB* explain the high thalassemia carrier burden in Southeast Asia, which indirectly shapes where vascular pythiosis occurs, but this is a property of thalassemia, not pythiosis.) |
| Consanguinity | Not applicable |
| Carrier frequency | Not applicable |

### Population demographics

- **Geographic distribution:** human vascular disease is almost exclusively Thai — "Vascular pythiosis cases were almost exclusively discovered in Thailand (n = 168; 99.4%)" — while human ocular disease is concentrated in India — "Most ocular pythiosis cases (n = 547; 95.6%) were reported from India (n = 433; 75.7%) and Thailand (n = 114; 19.9%)" (PMC8879638). Animal disease is global, centered on the USA Gulf states and southern Brazil. The ocular review notes keratitis "was initially confined to Thailand, USA, China, and Australia" with later reports from Israel, Japan, Malaysia, India and elsewhere (PMC9255487).
- **Geographic distribution of pathogen genotypes:** clade I in the Americas, clade II in Asia/Australia, with the divergent former-cluster-III isolates (human cases in Thailand and the USA plus a US spectacled bear) now reassigned to *P. periculosum* (PMID 12884950; Miraglia et al. 2022).
- **Sex ratio:** male-predominant in both forms (9:1 in the 10-patient prospective vascular cohort; "higher male preponderance" in keratitis series) — most plausibly an exposure effect rather than a biological one (PMC7913857; PMC9255487).
- **Age distribution:** working-age adults predominate in both forms; pediatric cases occur (the 15-year-old EID case, and a pediatric keratitis patient who had a severe reaction to immunotherapy).
- **Affected populations:** populations with a high burden of thalassemia/HbE combined with rice-field agriculture (Thailand, and by extension mainland Southeast Asia) for vascular disease; agricultural and peri-urban populations of South India for keratitis.

---

## 10. Diagnostics

### Laboratory tests

- **Direct microscopy.** KOH wet mount shows broad, sparsely septate hyphae but "may not be specific" (PMC7036273). In corneal smears: "Broad sparsely septate ribbon-like hyaline filaments," branching at right angles, in contrast to fungi which branch at various angles (PMC9255487). KOH–calcofluor white in keratitis has "sensitivity between 79.3 and 96.5% and over 93% specificity"; trypan blue >75% sensitivity, 68% specificity; the iodine–sulfuric acid (IKI-H₂SO₄) stain, which exploits the cellulose cell wall, has specificity "close to 100%" (PMC9255487).
- **Culture.** Grows on Sabouraud dextrose, potato dextrose, corn meal and blood agar as flat yellow-to-white (or "flat colorless or light brown colony with fine radiations in the edges") colonies, radial growth ~5 mm/day, hyphae up to 10 μm, with recovery taking "up to 11 days" (PMC7036273; PMC9255487). **Temperature is critical** (28–37 °C optimal; killed at ≤8 °C or ≥42 °C), and specimens must be sent **without formalin**.
- **Zoospore induction = reference standard for phenotypic identification.** "Zoosporogenesis can be induced in an experienced laboratory by using sterile grass leaves and the induction solution," and "Culture positivity with zoospore induction gives a definitive diagnosis" (PMC7036273; PMC9255487).
- **Serology (systemic disease only).** In 37 patients and 248 controls: "ELISA (sensitivity, 100%; specificity, 100%) and ICT (sensitivity, 100%; specificity, 100%) outperform ID (sensitivity, 68%; specificity, 100%) and HA (sensitivity, 84%; specificity, 82%)." A second comparison of 28 patients and 80 controls gave ELISA 96% vs ICT 86% sensitivity. Turnaround: immunodiffusion ~24 h, ELISA 3–4 h, HA and ICT 30–60 min. **Critical limitation:** "the serological assays described here often fail to detect anti-*P. insidiosum* antibodies in patients with ocular pythiosis" (PMC7036273) — serology is useful for vascular/cutaneous disease and essentially useless for keratitis.
- **β-D-glucan (BDG).** Elevated and useful for monitoring, not for specific diagnosis: "Death patients had statistically significant higher levels of serum β-d-glucan, compared with survivors," but it "was not specific to *P. insidiosum*" (PMC7036273). In the prospective cohort all 10 patients had BDG >500 pg/mL at diagnosis, and BDG correlated with ESR (r = 0.65) and CRP (r = 0.60) (PMC7913857). In the Phase II trial BDG fell with treatment (OR 0.82 per week, 95% CI .77–.88, P < .001) and stayed higher in residual-disease patients (OR 4.29, 95% CI 1.55–11.92), and was used as the stopping rule.
- **Non-specific markers:** peripheral eosinophilia, leukocytosis, markedly elevated ESR and CRP.
- **LOINC/NCIT:** NCIT:C16553 (ELISA), NCIT:C17003 (Polymerase Chain Reaction). No pythiosis-specific LOINC codes were retrievable.

### Molecular diagnostics

PCR on tissue or corneal scraping is the practical gold standard. Targets and performance, from the 2020 and 2022 reviews:
- **rDNA ITS** — the common target, but "ITSpy1/ITSpy2 failed on some strains" (a genuine clinical risk given the clade III/*P. periculosum* divergence).
- **exo-1,3-β-glucanase (exo-1)** — primers Dx3/Dx4 gave "higher detection sensitivity than with ITSpy1 and ITSpy2 (100% vs. 91%)" with 100% specificity on 35 Thai strains; the real-time exo-1 assay (Pr77/Pr78) achieved "The detection sensitivity (100%) and specificity (100%)" (PMC7036273), reported at 100%/100% with 7.5 h turnaround in the ocular review.
- Ocular PCR formats: nested PCR ~90% sensitivity / 80% specificity; duplex PCR 91%/100%; **LAMP 100% sensitivity and 98% specificity** (PMC9255487).
- **MALDI-TOF MS** identifies isolates without pathogen-specific reagents, provided reference spectra are in the database; several commercial databases now include *P. insidiosum* profiles (PMC7036273).
- **Emerging (2025–2026, mostly reviews/expert opinion, not validated in clinical ocular specimens):** colorimetric LAMP, PinsEXO1-based assays, CRISPR-based detection, microfluidic point-of-care devices, metagenomic sequencing, and AI/deep-learning image analysis ([*Expert Rev Mol Diagn* 2026, PMID 42728037](https://pubmed.ncbi.nlm.nih.gov/42728037/); [*Expert Rev Med Devices* 2025;22(12)](https://www.tandfonline.com/doi/abs/10.1080/17434440.2025.2582616)).

### Histopathology and immunohistochemistry

Hyphae stain poorly with H&E — "*P. insidiosum* in tissues resembles agents of zygomycosis morphologically but, unlike the latter, rarely stains with hematoxylin and eosin" (PMC3291453) — and require **GMS** or **PAS**, which "may not differentiate *P. insidiosum* from other fungi" (PMC7036273). Immunostaining can cross-react with *Conidiobolus* and *Fusarium*, but the anti-elicitin monoclonal/polyclonal reagent against ELI025 performed well: "all 38 *P. insidiosum* samples were detected, but not 49 control samples of various fungi." Lesional pattern: eosinophilic/pyogranulomatous inflammation with central necrosis and degenerate eosinophils, surrounded by macrophages, lymphocytes and plasma cells. In animal work, histopathology alone found hyphae in 57.7% of samples versus 76.9% by nested PCR, so combining the two is recommended ([*Vet Sci* 2022;9(8):444](https://mdpi.com/2306-7381/9/8/444)).

### Imaging and functional tests

- **CT angiography** for vascular disease: in the prospective cohort it showed "thickening wall of the right common iliac artery" in one patient and excluded contralateral involvement in another (PMC7913857); conventional angiography demonstrated the arterial occlusions in the EID case. Angiography can be negative in purely soft-tissue disease ("Femoral angiography showed no abnormalities" in the necrotizing-cellulitis case).
- **In vivo confocal microscopy (IVCM)** for keratitis: hyphae identified in "95% of culture- or PCR-positive patients," but features overlap with *Aspergillus* and *Fusarium*; "Though it has a 95% sensitivity, it cannot differentiate PI from other FK" (PMC7036273; PMC9255487). Anterior-segment OCT is being explored for rapid noninvasive visualization of stromal patterns.
- **Intraoperative KOH frozen section** is used to guide surgical margins (PMC7036273) — effectively a functional/real-time diagnostic.
- Electrophysiology, pulmonary function and cardiac testing: **not applicable**.

### Genetic testing

**Not applicable.** WGS, WES, gene panels, single-gene testing, chromosomal microarray, karyotyping, FISH, mtDNA testing and repeat-expansion testing have **no role** in diagnosing pythiosis. Genetic testing is relevant only insofar as a patient's underlying thalassemia is characterized for its own management. The "sequencing" that matters here is **pathogen** sequencing (ITS/exo-1 amplicon sequencing for species confirmation, metagenomics for culture-negative cases).

### Clinical criteria and differential diagnosis

There is **no society-endorsed diagnostic criteria set**. The operational criteria used in Thai prospective studies require **at least 2 of 5**: compatible clinical presentation; culture of *P. insidiosum* with zoospore induction; positive *Pi*-specific ELISA; positive tissue PCR (ITS/COX2); sparsely septate hyphae on pathology (PMC7913857; the Phase II trial used 2 of 4).

**Differential diagnosis:**
- *Vascular form:* atherosclerotic peripheral arterial disease, thromboangiitis obliterans, mycotic (bacterial) aneurysm, vasculitis, deep fungal arteritis (*Aspergillus*, mucormycosis), necrotizing soft-tissue infection. Distinguishing features: thalassemic host, eosinophilia, high BDG, broad sparsely septate hyphae that do not stain with H&E, positive *Pi* serology.
- *Ocular form:* **filamentous fungal keratitis is the near-universal misdiagnosis**; also *Acanthamoeba*, bacterial and herpetic keratitis. Distinguishing features: tentacular projections, reticular dot infiltrates, peripheral furrowing/guttering, a dry non-purulent surface, early limbal spread, right-angle branching on smear, and rapid progression despite natamycin/voriconazole (PMC9255487).
- *Histologic mimics:* zygomycetes/mucormycosis, *Conidiobolus*, *Basidiobolus*, *Lagenidium* (in animals), *Fusarium*.

### Screening

**No screening program exists and none is indicated** — there is no asymptomatic carrier state, no newborn or carrier screening relevance, and no validated pre-symptomatic test. The nearest analogue is **heightened clinical suspicion** (not population screening) in thalassemic patients from endemic rice-farming areas presenting with limb ischemia or a chronic leg wound, and serologic testing in that setting.

---

## 11. Outcome/Prognosis

### Mortality

The global review gives the headline figures: "The mortality rate of pythiosis was 33.5% in animals, 12.8% in humans, and 28.1% overall" (outcome known for 1,497 of 4,203 cases). By human form (PMC8879638):

| Form | Mortality | n |
|---|---|---|
| **Disseminated** | **88.9%** | 8/9 |
| **Vascular** | **26.8%** | 41/153 |
| Cutaneous/subcutaneous | 13.3% | 2/15 |
| **Ocular** | **0.0%** | 0/220 — "none in patients with ocular pythiosis" |

Historical vascular mortality was considerably worse: "The mortality rate of vascular pythiosis ranged between 31% and 100%," with an earlier Thai cohort reporting 40% (PMC7036273). The direction of travel is favorable: in the biomarker-monitored prospective cohort "the mortality rate reduced to 10%, given that most patients had free surgical margin," and in the 2025 Phase II trial "the all-cause mortality rate was 15.7%" at 6 months (8/51), with the decisive split being residual disease: "Mortality in patients with residual disease was 31.5% compared to 6.25% for those without (P = .04)" (univariable Cox HR 5.73, 95% CI 1.15–28.54, P = .03). Note the 2025 publication's 15.7% differs from the 7.5% reported in the earlier 40-patient conference abstract of the same trial.

No 5-year or 10-year survival estimates, life-expectancy figures or GBD mortality data exist for pythiosis; SEER, CDC WONDER and WHO mortality databases have no pythiosis entry.

### Morbidity, disability and function

- **Limb loss dominates vascular morbidity.** In the 2021 prospective cohort, 8 of 10 patients had a major amputation: five above-knee, two below-knee, one hip disarticulation, plus one wide excision and one arterial ligation (PMC7913857). Older summaries report 78% amputation with 40% death in vascular disease. (Figures of ~86.8% amputation among vascular patients and ~56%/44% keratoplasty-vs-eye-removal among operated ocular patients appear in machine-summarized sections of the global review and **I could not verify them against the article text** — flag before use.)
- **Vision loss dominates ocular morbidity.** An individual-patient-data meta-analysis of **306 eyes from 34 studies** found therapeutic penetrating keratoplasty in "TPK (80%, 95%CI 70–87%)" and globe removal in "25% (95%CI 13–43)" ([*Curr Ophthalmol Rep* 2022, DOI 10.1007/s40135-022-00302-7](https://link.springer.com/article/10.1007/s40135-022-00302-7)). Historically "up to 90% of the cases required evisceration or enucleation"; a 2019 series of 46 eyes brought the evisceration rate to 15% with 55% recurrence after penetrating keratoplasty (PMC7036273). Ocular recurrence overall "could be as high as 45–75% of cases," typically within two weeks of surgery. Complications include graft reinfection, endophthalmitis, phthisis bulbi and anterior staphyloma.
- **ICF/disability and QoL instruments:** no EQ-5D, SF-36, PROMIS or ICF-coded data exist for pythiosis. Disability is inferred from amputation level and visual outcome.

### Complications

Arterial occlusion, aneurysm and rupture; limb gangrene requiring amputation; proximal extension to iliac/aortic vessels (historically near-uniformly fatal — such patients "often did not survive," and those managed with aneurysmectomy and bypass grafting "survived only few months"); hematogenous dissemination including to lymph nodes and viscera; carotid involvement with meningitis and cerebral septic emboli; post-surgical relapse even after negative margins; corneal perforation, endophthalmitis and loss of the globe; intercurrent bacterial sepsis (one Phase II trial death was ESBL *Klebsiella* bacteremia).

### Prognostic factors

1. **Completeness of surgical resection** — the single strongest factor. "Surgery with adequate surgical margins is a crucial determinant of survival in patients with vascular pythiosis" (JAC 2015). Free margins were achieved in 36/51 (70.6%) in the Phase II trial.
2. **Anatomic level** — lesions above the popliteal artery predict residual disease (IRR 3.20, 95% CI 1.08–11.70); aortoiliac involvement carries the worst outcome (mortality 61.9% with immunotherapy vs 88.2% without in one analysis, PMC8539095).
3. **Time to diagnosis and surgery** (see §8).
4. **Disease form** — disseminated ≫ vascular > cutaneous ≫ ocular for mortality; the reverse ranking applies for functional morbidity.
5. **Lesion size in keratitis** — infiltrates >6 mm respond poorly to medical therapy; with the topical linezolid/azithromycin regimen "there was 100% failure in eyes with larger lesions (>6 mm)" (PMC7036273).

### Prognostic biomarkers

**Serum β-D-glucan** and ***P. insidiosum*-specific antibody titre** are the two established monitoring biomarkers: a gradual fall in antibody titre with clinical improvement signals a good prognosis, higher BDG was associated with death, and BDG kinetics in the Phase II trial discriminated residual from resected disease and served as the treatment-duration rule. No validated molecular prognostic marker exists.

---

## 12. Treatment

**Overarching principle:** there is no proven standard of care derived from randomized evidence. Radical surgery with disease-free margins is the backbone; antimicrobials and immunotherapy are adjuncts whose evidence base is small, observational and Thailand/India-centric.

### Surgery and interventional management (the mainstay)

- **Vascular:** "Prompt radical surgery leading to amputation to achieve pathogen-free surgical margin is the mainstay." Suggested proximal resection is "5 cm above the site of the arterial lesion," guided by intraoperative KOH frozen sections. Procedures range through below-knee and above-knee amputation, hip disarticulation, hemipelvectomy, aneurysmectomy and arterial ligation (PMC7036273; PMC7913857). NCIT:C15179 (Amputation), NCIT:C51682 (Debridement).
- **Ocular:** "Early therapeutic penetrating keratoplasty with at least one mm clear margin is considered the gold standard" (PMC7036273); the ocular review concurs that "Therapeutic keratoplasty with good margin (1 mm) is mandated" for non-resolving disease or perforation. Adjuncts: single freeze–thaw cryotherapy at the limbus and 99.9% absolute alcohol applied beyond the graft–host junction. NCIT:C222070 (Penetrating Keratoplasty), NCIT:C210959 (Corneal Transplantation), NCIT:C48601 (Enucleation), NCIT:C198837 (Eye Enucleation), NCIT:C157848 (Eye Evisceration and Enucleation).

### Pharmacotherapy

**Antifungals — mechanistically handicapped and largely ineffective.** "Antifungals are generally ineffective against *P. insidiosum* as they do not target enzymes in the ergosterol biosynthetic pathway" (PMC7036273), and the ocular review states they are no longer recommended for keratitis for the same reason. In vitro, "amphotericin B had the highest MIC, followed in order by voriconazole, fluconazole, anidulafungin, caspofungin, itraconazole, and terbinafine"; "12.5% of Thai *P. insidiosum* strains had voriconazole MIC >4 mg/l, whereas approximately 70–80% of isolates had itraconazole MIC >1 mg/l." Synergy between itraconazole (or voriconazole) and terbinafine "could not be demonstrated in Thai *P. insidiosum* isolates," though terbinafine with caspofungin or fluconazole was synergistic against Brazilian isolates. Despite this, itraconazole remains in current combination regimens — including the successful Phase II trial — presumably for its activity at achievable tissue concentrations in some isolates rather than for ergosterol-pathway inhibition.
*NCIT:C1138 (Itraconazole), NCIT:C48019 (Terbinafine), NCIT:C1707 (Voriconazole), NCIT:C238 (Amphotericin B). CHEBI:6076, CHEBI:9448, CHEBI:2682, CHEBI:16933 (ergosterol).*

**Antibacterials targeting protein synthesis — the rational and now best-supported medical therapy.** Because the oomycete's biology differs from fungi, macrolides, tetracyclines and oxazolidinones are active. Reported MICs against Brazilian strains: "clarithromycin, azithromycin, minocycline, and doxycycline MICs of 0.5, 2, 2, and 4 mg/l, respectively," with in vitro synergy between a macrolide and a tetracycline; azithromycin "demonstrated potent *in vivo* activity in an experimental model of pythiosis" (PMC7036273). Two salvage patients "responded well to combination of doxycycline and clarithromycin or azithromycin," surviving up to 64 weeks.
*NCIT:C28844 (Azithromycin), NCIT:C1054 (Clarithromycin), NCIT:C29158 (Linezolid), NCIT:C61849 (Minocycline), NCIT:C457 (Doxycycline). CHEBI:2955, CHEBI:63607.*

**The current best vascular regimen (2025 Phase II trial, the strongest therapeutic evidence that exists):** after surgery, **azithromycin 500 mg daily + doxycycline 100 mg twice daily + itraconazole 200 mg three times daily**, continued for 6 months in those without residual disease and until BDG was "negative (<80 pg/mL) for 3 months" in those with residual disease. Conclusion: "The combination therapy of surgery, azithromycin, doxycycline, and itraconazole improves survival in patients with vascular pythiosis, including those with residual disease," and "This regimen is well tolerated and should be considered a standard of care, with further research needed for long-term outcomes" (CID 2025;80(6):1281–1289, DOI 10.1093/cid/ciaf062, TCTR20191217006). **Design caveat:** open-label, non-randomized, single-arm, n = 51.

**Ocular pharmacotherapy:** topical linezolid and topical/oral azithromycin are the contemporary first-line agents — "recent literature supports growing evidence for the use of antibacterials (linezolid and azithromycin) as the first-line drugs," with Loreto et al. favoring azithromycin and Bagga et al. linezolid. Evidence is mixed: a triple regimen of topical linezolid plus topical and oral azithromycin gave "a favorable, but not statistically significant, response" in 18 patients, with equal success and failure for lesions ≤6 mm and complete failure above 6 mm; another series saw all patients fail or worsen. In the 306-eye IPD meta-analysis both drugs were associated with fewer therapeutic keratoplasties after adjustment (azithromycin RR 0.80; linezolid RR 0.82), with the authors cautioning that findings "should be interpreted with caution given the biases inherent to observational studies." In a 69-eye series "55.1% resolved with medical treatment," 34.3% needed cyanoacrylate glue and 44.9% needed a therapeutic graft (PMC9255487).

**Historical and adjunct agents:** supersaturated potassium iodide (SSKI, ~1 mL orally three times daily for up to three months) for localized skin disease — effective in the EID case but stopped for side effects (NCIT:C47680, CHEBI:8346); iron chelation with deferasirox, which damaged hyphae in vitro and acted as an immunomodulator in rabbits but where "Iron chelation therapy did not appear to change the treatment outcome in vascular pythiosis" (NCIT:C48384, CHEBI:49005); miltefosine, reported as having potential anti-*Pythium* activity but not clinically established.

**Pharmacogenomics:** no CPIC guideline, PharmGKB annotation or FDA PGx biomarker applies to pythiosis therapy. The practically relevant drug-interaction/monitoring issues are itraconazole's CYP3A4 interactions and QTc effects (one trial patient developed asymptomatic QTc prolongation >480 ms attributed to azithromycin, itraconazole and hypokalemia) and doxycycline photosensitivity (one patient withdrew for severe onycholysis and photosensitivity rash).

### Immunotherapy

*P. insidiosum* antigen (PIA/PIV) immunotherapy, first used in humans in 1998, is prepared from crude extracts — either culture filtrate antigens precipitated with ether or acetone, or soluble antigens from hyphae ruptured by sonication/vortexing/homogenization — grown in liquid Sabouraud dextrose or nutrient broth at 37 °C for 5–10 days, inactivated with 0.02% thiomersal or 0.5% phenol. Human product is "generally prepared to the final concentration of 2 mg/mL," given subcutaneously at diagnosis and at 0.5, 1, 1.5, 3, 6 and 12 months; aggressive cases have received weekly dosing for up to 7 weeks (PMC8539095; PMC7036273). *NCIT:C15262 (Immunotherapy).*

**Mechanism:** proposed but unproven — "The mechanism of PIA action in pythiosis treatment is not clearly understood," with recovery "associated with switching Th2 to T helper-1 (Th1) mediated immunity," IFN-γ-driven macrophage and cytotoxic T cell activation, reduced eosinophils and falling IgE (PMC8539095). An earlier eight-patient study found shifts in serum IL-4/IL-5 toward IL-2 consistent with a Th2→Th1 switch, but a Thai thesis concluded the switch was hard to establish given small numbers, and one 2017 study questioned its specificity because multiply injected hosts developed Th1 responses to unrelated antigens.

**Efficacy — uncertain, and conflicting between sources:**
- Abstract-level claim: "Based on 967 documented human and animal (mainly horses) pythiosis cases, PIA immunotherapy reduced disease morbidity and mortality."
- Human vascular, Table 1: mortality **19.4% (21/108) with PIA vs 41.0% (16/39) without**; a different table in the same paper gives 29.9% (20/67) vs 42.1% (16/38).
- Human ocular: eye removed in **17/35 (48.6%) with PIA vs 47/133 (35.3%) without** — i.e., no benefit, and "PIA immunotherapy may not provide an advantage in a local *P. insidiosum* infection of the eye." A separate 10-eye series found it ineffective, with "Three of nine eye globes (33.33%) were saved."
- Horses: cure 69.9% (167/239) with PIA vs 73.5% (125/170) without — but among cured horses surgery was needed in 22.8% vs 75.2%, suggesting a surgery-sparing rather than survival effect. Dogs: 40.0% (6/15) vs 22.7% (17/75). Across all animals: 65.2% (176/270) vs 71.9% (271/377).
- The review's own verdict and the clinical reviews agree: "the efficacy remains inconclusive due to the small sample size" and "The role of immunotherapy remains inconclusive for both vascular and ocular pythiosis" (PMC7036273; JAC 2015). All comparisons are confounded by concurrent surgery and antimicrobials.

**Adverse events:** local swelling, redness, pruritus, rash and regional lymphadenopathy; notably, patients with a "marked inflammatory reaction" had more favorable outcomes. One pediatric patient had severe periorbital swelling with respiratory distress after the third dose. In horses, older formulations caused skin reaction or sterile abscess "in 30–70% of the horses."

### Advanced therapeutics

**Gene therapy, cell therapy, RNA-based therapy, molecularly targeted therapy and checkpoint immunotherapy: none exist and none are in development for pythiosis.** The only "targeted" concept in the literature is target-based drug discovery against pathogen-specific enzymes such as Exo1 (GH5 glycoside hydrolase, absent from the human genome) and elicitins.

### Supportive, rehabilitative and experimental

Supportive care centers on perioperative management of the underlying thalassemia (transfusion, iron chelation), wound care, analgesia and nutrition; after amputation, prosthetic fitting and physical/occupational rehabilitation; after keratoplasty, graft surveillance and visual rehabilitation. **Experimental/trial registrations retrieved:** TCTR20191217006 (the Phase II surgery + azithromycin + doxycycline + itraconazole trial). I found **no** open ClinicalTrials.gov NCT-registered interventional trial for pythiosis. Forward-looking directions named in 2025–2026 reviews include nanotechnology-based ocular drug delivery, anti-collagenolytic adjuncts, susceptibility-guided therapy and AI-assisted diagnosis — all aspirational at present.

### Treatment algorithm (synthesized from the retrieved sources)

1. **Suspect** pythiosis in a thalassemic patient from an endemic area with limb ischemia/chronic wound, or in any patient with keratitis showing tentacles, reticular dots or peripheral guttering, especially after vegetative trauma or freshwater exposure.
2. **Confirm** with ≥2 of: compatible clinical picture, culture with zoospore induction, *Pi*-specific ELISA (systemic disease only), tissue PCR (prefer exo-1 over ITS alone), sparsely septate hyphae on GMS/PAS. Send specimens unfixed.
3. **Operate early and radically** — amputation/resection ~5 cm proximal to the arterial lesion with intraoperative KOH margin assessment, or therapeutic penetrating keratoplasty with ≥1 mm clear margin plus cryotherapy/alcohol.
4. **Start combination antimicrobials**: for vascular disease, azithromycin + doxycycline + itraconazole; for keratitis, topical linezolid and topical/oral azithromycin.
5. **Consider PIA immunotherapy** in systemic disease (acknowledging inconclusive evidence); do not expect benefit in keratitis.
6. **Monitor** serum BDG and *Pi* antibody titre; treat residual-disease patients until BDG is negative for 3 months.
7. **Re-image and re-operate** for relapse, which can occur even after negative margins.

---

## 13. Prevention

**Primary prevention.** No vaccine and no established prophylaxis exist. The immunotherapy review is explicit: "a prophylactic approach to prevent the infection has yet to be developed," and PIA does **not** prevent infection — Santurio et al. "showed no difference in disease incidence between immunized and unimmunized horses," and recurrence occurred after cure with or without PIA, suggesting host immunity "may be inadequate in preventing another episode" (PMC8539095). The only available primary prevention is **exposure avoidance**, which follows logically from the epidemiology but has never been tested: counseling patients with thalassemia and other hemoglobinopathies in endemic regions to avoid wading, bathing and prolonged immersion in stagnant freshwater, rice paddies and flood water; protective footwear and prompt cleaning of skin wounds; eye protection during agricultural work; and avoiding swimming while wearing contact lenses (risk factors from PMC7036273 and PMC9255487).

**Immunization.** None available for humans or animals as a preventive. Development of a defined "protein subunit for preventing and treating pythiosis" is stated as a goal, with Exo1 and elicitins as the leading candidate antigens (PMC8539095; PMC4532416).

**Secondary prevention (early detection) is where the realistic gains lie.** Because outcome is dominated by time to radical surgery and by margin status, the practical interventions are (i) clinician education in endemic areas, since "health care professionals are unfamiliar with the disease, leading to underdiagnosis, delayed treatment, and poor prognosis" (PMID 16886148), (ii) availability of *Pi*-specific ELISA/ICT and exo-1 PCR in regional laboratories, and (iii) a low threshold for *Pythium*-directed testing in any "fungal" keratitis failing natamycin/voriconazole. There is **no population screening program**, and none would be justifiable given the absence of an asymptomatic phase.

**Tertiary prevention.** Achieving free surgical margins (the dominant survival determinant); BDG- and antibody-guided duration of antimicrobial therapy; surveillance for relapse, which may occur despite negative margins; adjunctive cryotherapy/alcohol at keratoplasty, reported to reduce ocular recurrence substantially; and management of the underlying hemoglobinopathy, including iron chelation, which is associated with better monocyte/macrophage cytokine responses (PMID 30765134).

**Genetic counseling.** Not applicable to pythiosis itself. Counseling for β-thalassemia/HbE — including carrier screening, prenatal diagnosis and preimplantation genetic testing — is standard care for the predisposing condition in endemic countries and will indirectly reduce the at-risk population over time, but it is thalassemia counseling, not pythiosis counseling, and no source frames it as pythiosis prevention.

**Public health and environmental interventions.** No vector control, sanitation or water-treatment intervention has been evaluated. The organism is ubiquitous in rice fields and water reservoirs in endemic regions, which makes environmental eradication implausible; health education of farming communities and thalassemia clinics is the only realistic public-health lever identified in the literature.

---

## 14. Other Species / Natural Disease

Pythiosis is fundamentally a **veterinary disease with a human spillover pattern** — 81.7% of all published cases are in animals (3,432 of 4,203) (PMC8879638). MONDO maintains a separate term for the animal disease, **MONDO:0025510** (pythiosis, non-human animal), annotated `present_in_taxon` NCBITaxon:9615, 9685, 9796, 9913 and 32443, with xref VeNom:20907.

### Species affected (verified NCBITaxon IDs) and their disease forms

| Species | NCBITaxon | Cases | Predominant form | Mortality |
|---|---|---|---|---|
| Horse (*Equus caballus*) | **9796** | 2,312 (55.0% of all cases) | Cutaneous/subcutaneous (2,267); 16 disseminated, 5 GI | Cutaneous 23.4% (167/713); equines overall 25.3% |
| Dog (*Canis lupus familiaris*) | **9615** | 664 (15.8%) | Cutaneous 421, **gastrointestinal 235**, disseminated 4 | Overall 83.9% (130/155); **GI 86.4% (102/118)** |
| Cattle (*Bos taurus*) | **9913** | 292 (7.0%) | Cutaneous 274 | Cutaneous **0.7% (1/135)** — near-universal spontaneous recovery |
| Sheep (*Ovis aries*) | **9940** | 86 (2.1%) | Cutaneous 81 | **71.7%** |
| Cat (*Felis catus*) | **9685** | 41 (1.0%) | Cutaneous 11, GI 4 | — |
| Others (~0.8%) | — | donkeys, mules, camels, bears, birds, goat, tiger, jaguar; invertebrates: shrimp, worm, mosquito larvae | Mostly cutaneous | — |
| Human (*Homo sapiens*) | **9606** | 771 (18.3%) | Ocular 74.2%, vascular 21.9% | 12.8% overall |

Source: PMC8879638, Table 3 and Table 4.

### Comparative pathology

The abstract states the species dichotomy crisply: "Vascular and ocular pythiosis were only observed in humans, whereas cutaneous/subcutaneous and gastrointestinal infections were predominant in animals." Animal disease overall is cutaneous in 89.8% (3,082/3,432), GI in 7.3% (249) and disseminated in 0.7% (25).

Form-by-species detail from veterinary sources ([Merck/MSD Veterinary Manual, "Oomycosis in Animals"](https://www.msdvetmanual.com/generalized-conditions/fungal-infections/oomycosis-in-animals)): horses develop cutaneous and subcutaneous disease and fibrosing, stenotic enteric lesions, with characteristic **"kunkers"** — yellow-gray necrotic mineralized masses within the lesions; dogs develop cutaneous, subcutaneous and GI disease, with GI predominating and presenting as "diarrhea, fever, anorexia, lethargy, and weight loss"; cattle and cats develop cutaneous and paranasal disease. Infection follows the organism entering wounds or the GI tract, and in horses "commonly follows wounds sustained while standing in water containing the pathogen." A 21-case comparative histopathology and immunohistochemistry study found GI and/or cutaneous lesions in dogs while cattle showed "multifocal to coalescing granulomas with surrounding fibrosis in the skin."

Three comparative points matter for the knowledge base:
1. **Humans uniquely get arteritis and keratitis**; animals essentially never do.
2. **Dogs uniquely get severe GI disease**, with the highest mortality of any host-form combination (86.4%).
3. **Cattle recover spontaneously** almost universally (127/128 untreated cows, PMC8539095), a species difference that is unexplained and would be mechanistically informative if investigated.

### Transmission and zoonotic potential

**Pythiosis is not zoonotic.** Both humans and animals acquire it independently from the same aquatic environmental source; no animal-to-human or human-to-human transmission has been reported. Cross-species susceptibility is broad — mammals, birds and even invertebrates — reflecting an opportunistic pathogen with no host specificity rather than a transmission chain.

### Orthologous genes

**Not applicable** — there is no causal gene to orthologize. For the susceptibility comorbidity, *HBB* orthologs exist across mammals, but no animal model of thalassemia-associated pythiosis susceptibility has been reported. **OMIA** has no entry I could retrieve for pythiosis, which is consistent with the disease being infectious rather than inherited.

### Veterinary importance

Substantial. Equine cutaneous pythiosis ("swamp cancer," "Florida horse leech," "bursattee") is a major economic problem in the US Gulf states, Brazil, Costa Rica, Colombia and Australia, and canine GI pythiosis is a highly lethal disease of young large-breed dogs. Veterinary management parallels human management: "Wide surgical resection is the main approach," with itraconazole, terbinafine and tapering prednisone for unresectable lesions, and "approximately 20% of dogs with pythiosis respond to longterm antifungal treatment"; "Definitive diagnosis of lagenidiosis and pythiosis is best made by culture and PCR identification," with an anti-*P. insidiosum* antibody ELISA available for dogs (Merck/MSD Veterinary Manual). PIA immunotherapy has been used in horses for four decades and is the one setting where a surgery-sparing benefit is suggested (surgery needed in 22.8% of cured immunized horses vs 75.2% of cured unimmunized horses, PMC8539095).

---

## 15. Model Organisms

Pythiosis models are **infection-challenge models in normal or chemically immunosuppressed animals** — there are no knockout, knock-in, transgenic, conditional or humanized genetic models, because there is no disease gene to engineer. The Alliance of Genome Resources, MGI, RGD, ZFIN, FlyBase and WormBase have no pythiosis models; IMPC/KOMP/IMSR are not applicable.

### Model systems retrieved

**Rabbit (*Oryctolagus cuniculus*, NCBITaxon:9986) — subcutaneous challenge model.** The established Brazilian model inoculates zoospores subcutaneously: "One milliliter of zoospores was inoculated subcutaneously into the coastal region of each rabbit, with an average of 17,500 viable mobile zoospores/mL of induction medium," producing subcutaneous nodules whose area is the primary readout. It has been used mainly to test immunotherapy schedules — "rabbits that developed lesions received four doses of immunotherapy at intervals of 14 days," and one study compared immunotherapy at 14-day intervals against "1 mg/kg per day of caspofungin during 20 consecutive days," with treatment starting 25 days after inoculation. Immune readouts include immunodiffusion, ELISA, Western blot, and lymphocyte NTPDase/E-ADA activity, which the authors interpret as evidence of a Th2→Th1 shift ([*Biomed Pharmacother* 2010, PMID 20970953](https://pubmed.ncbi.nlm.nih.gov/20970953/)). The rabbit model also reproduces the iron biology — infected animals "develop iron deficiency anaemia" — and was used to show deferasirox activity (PMID 23329785).

**Mouse (*Mus musculus*, NCBITaxon:10090) — chemically immunosuppressed disseminated model.** "Chemically induced disseminated pythiosis in BALB/c mice: A new experimental model for *Pythium insidiosum* infection" established disseminated disease after subcutaneous zoospore inoculation in cyclophosphamide-treated animals ([*PLoS ONE* 2017, PMC5438141](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5438141/)). A December 2025 animal study reported that azithromycin and doxycycline reduced organism burden in treated mice ([*Front Med* 2025](https://www.frontiersin.org/journals/medicine/articles/10.3389/fmed.2025.1629018/full)) — useful preclinical corroboration of the clinical regimen.

**Natural animal disease as the de facto model.** Horses and dogs with spontaneous pythiosis constitute the largest "model" population by far (2,312 and 664 published cases) and generated essentially all the immunotherapy outcome data.

**In vitro systems.** Broth microdilution MIC testing of clinical isolates (the source of the antifungal-versus-antibacterial susceptibility picture), hyphal damage assays (used for deferasirox), and human PBMC/monocyte-macrophage stimulation with live zoospores — the assay that demonstrated the thalassemic cytokine defect (PMID 30765134). Recombinant protein work in *E. coli* supports the Exo1 antigen/drug-target program (PMC7306600). No organoid, iPSC or 3D corneal model for *Pythium* keratitis was retrievable.

### Phenotype recapitulation and limitations

| Model | Recapitulates | Does not capture |
|---|---|---|
| Rabbit subcutaneous | Subcutaneous nodular lesion, eosinophilic granulomatous histology, antibody response, iron-deficiency anemia, response to immunotherapy | Human **vascular arteritis**; the immunotherapy review notes the rabbit model "shows atypical lesions" |
| BALB/c mouse (cyclophosphamide) | Dissemination, organism burden, drug efficacy readouts | Immunocompetent pathogenesis — the review cautions the model "requires cyclophosphamide"; does not model thalassemic iron overload |
| Natural equine/canine disease | Cutaneous kunker-forming lesions; canine GI disease; real-world immunotherapy outcomes | Human vascular and ocular forms, which occur in no animal |
| In vitro MIC/hyphal assays | Intrinsic drug susceptibility, sterol-pathway absence | Host immune contribution, tissue penetration, surgical margin biology |

**The central modeling gap:** no animal model reproduces human **vascular pythiosis** in a thalassemic, iron-overloaded host, and none reproduces *Pythium* keratitis. This is precisely why the therapeutic literature has had to advance through small single-arm human trials rather than preclinical efficacy studies, and it is the most consequential research gap for anyone building mechanistic hypotheses from this entry.

### Resources

No dedicated model-organism database covers pythiosis. Isolate and strain resources: CBS/Westerdijk culture collection strains (CBS 573.85, CBS 101555) and reference strains Pi-S, CR02, MTPI-04 appear in the genome and immunotherapy literature; sequenced genomes are deposited via NCBI/BMC Research Notes genome announcements.

---

## Summary of principal evidence sources

| Citation | Identifier | Evidence type |
|---|---|---|
| Krajaejun T, Sathapatayavongs B, et al. Clinical and epidemiological analyses of human pythiosis in Thailand. *Clin Infect Dis* 2006;43(5):569–576 | PMID 16886148; DOI 10.1086/506353 | Human clinical, retrospective multicenter (n=102) |
| Pupaibool J, et al. Human Pythiosis. *Emerg Infect Dis* 2006;12(3):517–518 | PMID 16710978; PMC3291453 | Human clinical, 2 cases |
| Permpalung N, et al. *J Antimicrob Chemother* 2015;70(6):1885–1892 | [OUP](https://academic.oup.com/jac/article/70/6/1885/728325) | Human clinical, retrospective (n=18) + in vitro |
| Chitasombat MN, Jongkhajornpong P, Lekhanont K, Krajaejun T. Recent update in diagnosis and treatment of human pythiosis. *PeerJ* 2020;8:e8555 | PMID 32117626; PMC7036273 | Narrative review |
| Torvorapanit P, et al. Clinical Outcomes of Radical Surgery and Antimicrobial Agents in Vascular Pythiosis. *J Fungi* 2021;7(2):114 | PMID 33557064; PMC7913857 | Human clinical, prospective multicenter (n=10) |
| Yolanda H, Krajaejun T. History and Perspective of Immunotherapy for Pythiosis. *Vaccines* 2021;9(10):1080 | PMID 34696188; PMC8539095 | Review + pooled outcome analysis (967 cases) |
| Yolanda H, Krajaejun T. Global Distribution and Clinical Features of Pythiosis in Humans and Animals. *J Fungi* 2022;8(2):182 | PMC8879638; DOI 10.3390/jof8020182 | Literature review (4,203 cases) |
| Gurnani B, Kaur K, Agarwal S, et al. *Pythium insidiosum* Keratitis: Past, Present, and Future. *Ophthalmol Ther* 2022;11(5):1629–1653 | PMID 35788551; PMC9255487 | Review |
| Torvorapanit P, et al. Improved Survival in Vascular Pythiosis… Phase II Trial. *Clin Infect Dis* 2025;80(6):1281–1289 | DOI 10.1093/cid/ciaf062; TCTR20191217006 | Human clinical, Phase II single-arm (n=51) |
| Defective cytokine production from monocytes/macrophages of E/β-thalassemia patients. *Immunobiology* 2019 | PMID 30765134 | Human in vitro |
| Iron chelation therapy as a treatment for *Pythium insidiosum* in an animal model | PMID 23329785 | Animal model + in vitro |
| Exo-1,3-β-glucanase (Exo1) characterization. *PLoS ONE* 2015 | PMC4532416 | Pathogen molecular |
| ELI025 elicitin-like glycoprotein. *PLoS ONE* 2015 | PMC4368664 | Pathogen molecular |
| Schurko A, et al. A molecular phylogeny of *Pythium insidiosum* | PMID 12884950 | Pathogen phylogenetics |
| Miraglia BM, et al. *Pythium insidiosum* complex hides a cryptic novel species: *Pythium periculosum*. *Fungal Biol* 2022;126(5) | PubMed record 35501032 | Pathogen taxonomy |
| Chemically induced disseminated pythiosis in BALB/c mice. *PLoS ONE* 2017 | PMC5438141 | Animal model |
| IPD meta-analysis of *Pythium* keratitis (306 eyes, 34 studies). *Curr Ophthalmol Rep* 2022 | DOI 10.1007/s40135-022-00302-7 | Human clinical meta-analysis |
| Merck/MSD Veterinary Manual, Oomycosis in Animals | [MSD](https://www.msdvetmanual.com/generalized-conditions/fungal-infections/oomycosis-in-animals) | Veterinary reference |

### Flagged reliability caveats for curation

1. **Unverified figures.** Amputation rates (~86.8% of vascular patients), keratoplasty-versus-eye-removal split among operated ocular cases, the thalassemia percentage in the 2022 global review, and per-sign frequencies in *Pythium* keratitis all came from machine-summarized sections rather than text I could read verbatim. Verify before entering.
2. **Internal inconsistencies in the sources themselves.** The 2022 global review lists Brazil as 843 cases in Table 1 and 842 in the text. The 2021 immunotherapy review reports two different human vascular mortality comparisons (19.4% vs 41.0%, and 29.9% vs 42.1%). The Phase II trial's 6-month mortality is 15.7% in the 2025 publication but 7.5% in its own 2023 conference abstract (40 patients). The 2021 prospective cohort describes one patient's second surgery as common iliac ligation in the text and external iliac in Table 1.
3. **Identifiers I could not retrieve:** the PMID for the 2025 CID trial; an Orphanet entry or prevalence figure; NCBI Taxonomy pages directly (blocked by reCAPTCHA — taxon IDs were instead verified through OLS4's NCBITaxon release); StatPearls "Pythium Keratitis" (blocked); the PeerJ publisher page (HTTP 403, read instead via PMC). HPO exact-match queries returned no term for "aneurysm" (only MPATH:90 and HP:0002617 Vascular dilatation) or "iron overload," and MONDO returned no exact match for "beta-thalassemia" — I have left those concepts without a term rather than guessing an ID.
4. **Evidence-grade warning for the whole entry:** every human therapeutic claim rests on case series, retrospective cohorts, single-arm prospective studies or observational meta-analysis. The 2025 Phase II trial is the highest-quality therapeutic evidence in existence for this disease and is still open-label, non-randomized and single-arm with 51 patients.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 31 |
| Resolved | 31 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 48 |
| Quoted claims found in source | 34 |
| Quoted claims **not** found in source | 14 |
| Quoted claims with nothing to check against | 9 |
| References weighed for topical relevance | 31 |
| On topic | 25 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

6 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMC:PMC8879638` *(abstract only)*: "taxonomically belongs to the Stramenopiles-Alveolata-Rhizaria supergroup"
  - Text part not found as substring: 'taxonomically belongs to the Stramenopiles-Alveolata-Rhizaria supergroup' (note: only abstract available for PMID:35205934, full text may contain this excerpt)
- `PMID:32117626`: "major challenges in clinical management are the unavailability of established diagnostic tests and effective therapeutic modalities"
  - closest text in source: "The major challenges in clinical management of pythiosis are the unavailability of established diagnostic tests and effective therapeutic modalities"
- `PMC:PMC7036273`: "major challenges in clinical management are the unavailability of established diagnostic tests and effective therapeutic modalities"
  - closest text in source: "The major challenges in clinical management of pythiosis are the unavailability of established diagnostic tests and effective therapeutic modalities"
- `PMC:PMC8879638` *(abstract only)*: "Direct contact of an individual or animal to *P. insidiosum* (i.e., zoospores) could initiate an infection"
  - closest text in source: "Mortality depended on host species and clinical forms: for example, none in patients with ocular pythiosis, 0.7% in cows with a cutaneous lesion, 26.8% in humans with vascular disease, 86.4% in dogs with gastrointestinal pathology, and 100% in several animals with disseminated infection"
- `PMC:PMC7036273`: "young age, alcoholism, malnutrition, immunosuppression, HIV, cancer, and neutropenia"
  - closest text in source: "Other hematologic disorders that predispose individuals to vascular pythiosis include paroxysmal nocturnal hemoglobinuria, aplastic anemia, myelodysplasia, idiopathic thrombocytopenic purpura, and leukemia ( Krajaejun et al., 2006b ), and to a lesser extent, young age, alcoholism, malnourishment, immunosuppression, HIV infection, cancer, and neutropenia ( Krajaejun et al., 2006b ; Pan et al., 2014 ; Shenep et al., 1998 ; Chitasombat et al., 2018a ; Hoffman, Cornish & Simonsen, 2011 ; Hilton et al., 2016 ; Kirzhner et al., 2015 ; Franco et al., 2010 ; Chitasombat et al., 2018b )"
- `PMC:PMC7913857` *(abstract only)*: "farmer (cases 1, 3, 5, 6, 10), merchant (4, 8), driver (2), security guard (7), potter (9)"
  - Text part not found as substring: 'farmer (cases 1, 3, 5, 6, 10), merchant (4, 8), driver (2), security guard (7), potter (9)' (note: only abstract available for PMID:33557064, full text may contain this excerpt)
- `PMC:PMC8879638` *(abstract only)*: "Gastrointestinal pythiosis (n = 249) was mostly observed in dogs (n = 235; 94.4%)"
  - closest text in source: "Vascular and ocular pythiosis were only observed in humans, whereas cutaneous/subcutaneous and gastrointestinal infections were predominant in animals"
- `PMC:PMC5841299`: "an incomplete sterol biosynthetic pathway"
  - closest text in source: "The proteins function as sterol carriers and act as ‘pathogen-associated molecular patterns’ in plants 30– 34"
- `PMC:PMC7913857` *(abstract only)*: "popliteal (1, 4, 5), tibial plus popliteal (3), common iliac (2), femoral (6, 8, 9), anterior tibial (10), cutaneous vessels (7)"
  - Text part not found as substring: 'popliteal (1, 4, 5), tibial plus popliteal (3), common iliac (2), femoral (6, 8, 9), anterior tibial (10), cutaneous vessels (7)' (note: only abstract available for PMID:33557064, full text may contain this excerpt)
- `PMC:PMC7036273`: "within two weeks of surgery"
  - closest text in source: "Recurrence after therapeutic penetrating keratoplasty could be as high as 45–75% of cases ( Anutarapongpan et al., 2018 ; Agarwal et al., 2019 ; Thanathanee et al., 2013 ; Agarwal et al., 2018 ), and occurs within the first two weeks after surgery ( Lekhanont et al., 2009 ; Thanathanee et al., 2013 )"
- `PMC:PMC8879638` *(abstract only)*: "Most ocular pythiosis cases (n = 547; 95.6%) were reported from India (n = 433; 75.7%) and Thailand (n = 114; 19.9%)"
  - closest text in source: "Strikingly, 94.3% of human cases were in India and Thailand, while 79.2% of affected animals were in the U.S.A"
- `PMC:PMC7036273`: "Culture positivity with zoospore induction gives a definitive diagnosis"
  - closest text in source: "Corneal scrapings should be subjected to clinical microbiology examination (i.e., fungal culture, polymerase chain reaction (PCR), and DNA sequencing; see the “Laboratory diagnosis” section) to establish a definitive diagnosis"
- `PMC:PMC7036273`: "Though it has a 95% sensitivity, it cannot differentiate PI from other FK"
  - closest text in source: "insidiosum, due to the high sensitivity and negative predictive value of the tests ( Keeratijarut et al., 2009 )"
- `PMC:PMC7036273`: "The role of immunotherapy remains inconclusive for both vascular and ocular pythiosis"
  - closest text in source: "While the role of therapy for ocular pythiosis (i.e., antimicrobial drugs and PIA) remains uncertain, early therapeutic penetrating keratoplasty with clear surgical margins is the gold standard for achieving global salvage"

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.1086/506353`: "Most ocular cases (84%) were associated with no underlying disease"
  - Reference resolved but exposes no abstract or full text to search
- `PMC:PMC3291453`: "frequent swimming in standing water in rice fields"
  - Reference resolved but exposes no abstract or full text to search
- `PMC:PMC3291453`: "abnormal sensation developed in her right foot, which progressed to pain and intermittent claudication"
  - Reference resolved but exposes no abstract or full text to search
- `PMC:PMC3291453`: "complete obstruction of the right common iliac and left internal iliac arteries"
  - Reference resolved but exposes no abstract or full text to search
- `PMC:PMC3291453`: "Progressive wound necrosis and gangrene of the limbs dictated multiple debridements"
  - Reference resolved but exposes no abstract or full text to search
- `PMC:PMC3291453`: "a peripheral blood eosinophilia of 10%"
  - Reference resolved but exposes no abstract or full text to search
- `PMC:PMC3291453`: "febrile with a leukocyte count of 26,000/mm3"
  - Reference resolved but exposes no abstract or full text to search
- `PMC:PMC3291453`: "necrotizing cellulitis of both legs, unresponsive to intravenous antimicrobial agents"
  - Reference resolved but exposes no abstract or full text to search
- `PMC:PMC3291453`: "*P. insidiosum* in tissues resembles agents of zygomycosis morphologically but, unlike the latter, rarely stains with hematoxylin and eosin"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 104 |
| Resolved | 97 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 6 |
| Terms whose name was checked | 54 |
| Terms named correctly | 50 |
| Terms named as a **different** term | 1 |
| Terms whose name is worth a second look | 3 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `UBERON:0000029` (1 mention) - the report calls it "hyphal elements were found in a lymph node in the disseminated case, PMC7913857"; UBERON calls it **lymph node**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `GO:0006696` (1 mention) - the report calls it "absent ergosterol biosynthetic process"; GO calls it **ergosterol biosynthetic process**
- `GO:0007596` (1 mention) - the report calls it "blood coagulation — the thrombotic arm"; GO calls it **blood coagulation**
- `GO:0009251` (1 mention) - the report calls it "glucan catabolic process — Exo1 enzymatic activity"; GO calls it **glucan catabolic process**

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `GARD:0011989` (2 mentions), reported as "GARD"
- `MEDGEN:124447` (2 mentions)
- `MESH:D058968` (1 mention)
- `UMLS:C0276912` (2 mentions)
- `VeNom:20907` (2 mentions)
- `MPATH:90` (1 mention)