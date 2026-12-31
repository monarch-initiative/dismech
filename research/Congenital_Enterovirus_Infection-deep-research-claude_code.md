---
provider: claude_code
model: claude-fable-5, claude-haiku-5-5, claude-opus-5
cached: false
start_time: '2026-12-23T12:27:38.735968'
end_time: '2026-12-23T12:39:28.792468'
duration_seconds: 710.06
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Congenital Enterovirus Infection
  mondo_id: MONDO:0017375
  category: Infectious Disease
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: antenatal enterovirus infection; congenital enterovirus infectious disease;
    congenital infection caused by enterovirus; mother-to-child transmission of enterovirus
    infection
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
  web_search_requests: 18
  num_turns: 33
  total_cost_usd: 3.9630073500000016
  session_id: ba2dd3e5-476a-4269-820c-d28e130d674c
  stop_reason: end_turn
  tool_calls: 207
  retrieval_calls: 207
  assistant_text_blocks: 25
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
citation_count: 28
reference_validation:
  total_references: 18
  verified: 18
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 6
  quotes_valid: 5
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMC:PMC11719806
  quotes_not_checkable: 1
  relevance_assessed: 18
  on_topic: 15
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 193
  verified: 174
  not_found: 0
  obsolete: 0
  unverifiable: 15
  confabulation_rate: 0.0
  labels_checked: 162
  labels_matching: 155
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: HP:0001987
    reported_labels:
    - Hyperammonemia (lab)
    - Hyperammonemia
    - Orphanet-curated
    ontology_label: Hyperammonemia
  labels_variant: 6
  not_configured: 4
  not_configured_terms:
  - ORPHA:292
  - GARD:0002130
  - ORPHA:68416
  - MEDGEN:904399
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Congenital Enterovirus Infection
- **MONDO ID:** MONDO:0017375 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** antenatal enterovirus infection; congenital enterovirus infectious disease; congenital infection caused by enterovirus; mother-to-child transmission of enterovirus infection
- **Category:** Infectious Disease

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Congenital Enterovirus Infection** covering all of the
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

I'll research congenital enterovirus infection (MONDO:0017375). Let me start by loading the web search tool and gathering sources.

Now I'll run several searches in parallel to gather sources on this disease.

Good initial coverage. Now let me pull primary sources and ontology identifiers in parallel.

## Report

Two of the four sources (GARD HTML and GARD JSON) are non-preapproved, so I've limited exact quotes to short fragments and paraphrased the rest. Identifiers, codes, names, and HPO IDs are reported exactly.

### 1. Orphanet (https://www.orpha.net/en/disease/detail/292): not retrieved

The fetch returned HTTP 200 with a browser-verification interstitial ("Vérification de la connexion... protégé par haphash") instead of the disease page. I did not try the alternate `OC_Exp.php` URL, because the fetch rules don't allow variant URLs after a failed fetch. Sending the same URL again would likely hit the same check. The Orphanet data below comes from the GARD JSON, which mirrors Orphanet ORPHA:292.

### 2. GARD HTML (https://rarediseases.info.nih.gov/diseases/2130/congenital-enterovirus-infection): read

- **Name:** Congenital enterovirus infection
- **Other names:** antenatal enterovirus infection; congenital enterovirus infectious disease; congenital infection caused by enterovirus; mother-to-child transmission of enterovirus infection
- **Summary:** A type of infection that can happen to a baby before it is born. It is caused by coxsackie virus and ECHO virus. It can cause miscarriage, stillbirth, and illness in the baby after birth, and may cause birth defects.
- **Cause:** Infection passed from a pregnant person to the fetus during pregnancy, or to the newborn during childbirth (congenital infection). It may pass through the placenta or birth canal.
- **Age of onset:** GARD says symptoms "may start to appear during Pregnancy and as a Newborn." Age categories shown: Prenatal (before birth) and Newborn (birth–4 weeks), both selected.
- **Symptoms, "Common" (many people):** abnormality of the digestive, nervous, and respiratory systems; fever; sepsis; irritability; thrombocytopenia; meningitis; skin rash.
- **Symptoms, "Uncommon":** 27 items, including cardiomyopathy, myocarditis, hepatitis, hepatic failure, hypotension, DIC, fetal ascites, hydrops fetalis, premature birth, and CSF lymphocytic pleiocytosis. The full list matches the JSON below.
- **Categories:** Infectious diseases; Birth defects.
- **Specialists suggested:** Infectious disease specialist.
- **Prevalence, epidemiology, inheritance:** Not stated on the page.
- **Identifiers on the page:** MONDO:0017375 and Orphanet (ORPHA:292) are linked. No ICD-10, OMIM, UMLS, or MeSH codes appear in the HTML.
- **Sources:** GARD cites Orphanet, OMIM, and MONDO, plus HPO for symptoms.
- **Last updated:** "December 2026."

### 3. GARD JSON (https://rarediseases.info.nih.gov/assets/singles/2130.json): read

**Core fields**
- Name / GARD_Name__c / Disease_Name_Full__c: Congenital enterovirus infection
- DiseaseID__c: GARD:0002130
- id: 2130
- Deprecated__c: No
- Disease_Concept_Type__c: Rare Disease Entity
- Category_Linearization__c: ORPHA:68416
- Curated_Disease_Description_Source__c: PlainLanguagePilotV1-Sep23

**Synonyms (synonyms and GARD_Synonym__c):**
- antenatal enterovirus infection
- congenital enterovirus infectious disease
- congenital infection caused by enterovirus
- mother-to-child transmission of enterovirus infection

**Spanish fields:**
- Display_Spanish_Disease_Name__c: "Infección congénita por enterovirus"
- Spanish_Disease_Name__c: "infección congénita por enterovirus"
- Spanish_GARD_Synonym__c: "infección prenatal por enterovirus; transmisión materna de infección por enterovirus; transmisión materna de la infección por enterovirus"

**Identifiers**
- Xref_IDs__c: "716865000; C4274223; MEDGEN:904399; MONDO:0017375; ORPHA:292"
- MONDO_ID__c: MONDO:0017375
- ORPHANET_ID__c / SourceID__c: ORPHA:292
- UMLS (umls_id__c field is null; the external identifier table gives C4274223, Exact_match)
- SNOMED CT (external identifier table: 716865000, SNOMEDCT_US, Exact_match; snomed_id__c field is null)
- MedGen: MEDGEN:904399 (C4274223 in the external identifier table)
- ICD-10 (icd10_id__c): null
- ICD-11: not present
- OMIM (omim_id__c): null
- MeSH (mesh_id__c): null
- No inheritance field is present.

**Descriptions**
- Disease_Description__c (MONDO-sourced): "An infectious embryofetopathy including coxsackie viruses and ECHO viruses that have been reported to cause spontaneous abortion, stillbirth, acute systemic illness in the newborn, and possibly fetal malformations."
- Curated_Disease_Description__c: "Congenital enterovirus infection is a type of infection that can happen to a baby before it is born." The rest matches the GARD HTML summary.
- Spanish_Description__c: an embriopatía infecciosa involving coxsackie and ECHO viruses, associated with spontaneous abortion, stillbirth, acute systemic illness in the newborn, and possible fetal malformations.

**Epidemiology and onset**
- USA_Estimate__c: null
- World_Estimate__c: null
- Age_At_Onset__c: "Neonatal" and "Antenatal" (both provided by ORPHA:292)
- Age_at_Onset_Snippet_Text__c: "during Pregnancy and as a Newborn"

**Tags:** Cause: Infectious Embryofetopathy (curated: Congenital Infectious Diseases). Disease Category: Infectious Disease, Congenital Abnormality. Specialist: Infectious Disease, Pediatrics.

**Organization:** Congenital and Perinatal Infections Consortium (CPIC), RDCRN consortia.

**HPO phenotype features (39, all provided by ORPHA:292).** Format: HPO name (HPO ID), frequency.

| HPO term | HPO ID | Frequency |
|---|---|---|
| Polyhydramnios | HP:0001561 | Occasional (5-29%) |
| Hydrops fetalis | HP:0001789 | Occasional (5-29%) |
| Cholestasis | HP:0001396 | Occasional (5-29%) |
| Pericardial effusion | HP:0001698 | Occasional (5-29%) |
| Infectious encephalitis | HP:0002383 | Occasional (5-29%) |
| Premature birth | HP:0001622 | Occasional (5-29%) |
| Abnormality of the nervous system | HP:0000707 | Frequent (30-79%) |
| Sepsis | HP:0100806 | Frequent (30-79%) |
| Abnormality of the digestive system | HP:0025031 | Frequent (30-79%) |
| Abnormal bleeding | HP:0001892 | Occasional (5-29%) |
| Ventriculomegaly | HP:0002119 | Occasional (5-29%) |
| Abnormal macrophage morphology | HP:0004311 | Uncommon (<1-4%) |
| Irritability | HP:0000737 | Frequent (30-79%) |
| Meningitis | HP:0001287 | Frequent (30-79%) |
| Cardiomyopathy | HP:0001638 | Occasional (5-29%) |
| Disseminated intravascular coagulation | HP:0005521 | Occasional (5-29%) |
| Fetal distress | HP:0025116 | Occasional (5-29%) |
| Abnormal skin morphology | HP:0011121 | Occasional (5-29%) |
| Pleural effusion | HP:0002202 | Occasional (5-29%) |
| Hepatitis | HP:0012115 | Occasional (5-29%) |
| Myocarditis | HP:0012819 | Occasional (5-29%) |
| Increased total leukocyte count | HP:0001974 | Occasional (5-29%) |
| Hypoalbuminemia (lab) | HP:0003073 | Occasional (5-29%) |
| Fetal ascites | HP:0001791 | Occasional (5-29%) |
| Neurodevelopmental delay | HP:0012758 | Occasional (5-29%) |
| Hyperammonemia (lab) | HP:0001987 | Uncommon (<1-4%) |
| Hepatic failure | HP:0001399 | Occasional (5-29%) |
| Hypotension | HP:0002615 | Occasional (5-29%) |
| Fever | HP:0001945 | Frequent (30-79%) |
| Abnormality of the respiratory system | HP:0002086 | Frequent (30-79%) |
| Hypothermia | HP:0002045 | Uncommon (<1-4%) |
| Thrombocytopenia | HP:0001873 | Frequent (30-79%) |
| Anemia | HP:0001903 | Occasional (5-29%) |
| Decreased total neutrophil count | HP:0001875 | Occasional (5-29%) |
| Decreased total leukocyte count | HP:0001882 | Occasional (5-29%) |
| Skin rash | HP:0000988 | Very frequent (80-99%) |
| Decreased fetal movement | HP:0001558 | Occasional (5-29%) |
| Respiratory distress | HP:0002098 | Occasional (5-29%) |
| CSF lymphocytic pleiocytosis | HP:0200149 | Occasional (5-29%) |

The JSON contains no HPO entry for Hypothermia-type or Fetal ascites beyond what is listed above; the table is complete for the 39 entries.

### 4. ECDC factsheet (https://www.ecdc.europa.eu/en/enteroviruses/facts): read

This is a general factsheet on human non-polio enterovirus (NPEV) infections. It does not cover congenital enterovirus infection as a named entity and gives no ORPHA, ICD, OMIM, UMLS, MeSH, or MONDO codes. Last updated 28 March 2025.

- **Case definition:** NPEV infections are "not notifiable at the European Union level." No standard case definitions exist.
- **Pathogen:** Small non-enveloped positive-sense RNA viruses in genus *Enterovirus*, family *Picornaviridae*. There are 15 *Enterovirus* species; species A–D (plus rhinoviruses A–C) infect humans.
- **Epidemiology:** Enteroviruses are "very common and are among the most prevalent viruses worldwide." Many infections are mild and not reported. Outbreaks occur mainly in summer and early fall in temperate climates. EV-C species are common in sewage in Europe but less often in clinical cases. They are more often found in clinical cases in Africa.
- **Age and risk:** Neonates and young children are at higher risk of severe infection because they lack immunity. Infection during pregnancy, particularly without maternal antibodies, may cause pregnancy complications, stillbirth, or failure to thrive. Delayed neurodevelopment has been reported, especially with infection in the first three months of life.
- **Transmission:** Spread by contact with faeces, blister fluid, or respiratory secretions, or through contaminated water. Immunocompetent people may shed virus for three to six months. Some immunocompromised patients may shed for years. Transmission to the baby during pregnancy, labour, or after delivery is possible but rare.
- **Clinical features:** Often asymptomatic or mild. Serious presentations include meningitis, encephalitis, myocarditis, neonatal sepsis-like syndrome, hepatitis, herpangina, hand-foot-and-mouth disease, and haemorrhagic conjunctivitis. Acute flaccid myelitis is mostly linked to EV-D68 and EV-A71.
- **Treatment:** No specific treatment. Supportive care only.
- **Vaccines:** None licensed in the EU. Three inactivated EV-A71 vaccines are licensed in China.

No file paths were involved.

# Report: Neonatal enterovirus sources (WHO DON469 and MMWR 73(27))

**Important scope note:** The two pages cover different events. The WHO DON describes an echovirus 11 cluster in France. The MMWR describes a San Diego cluster that was first suspected to be echovirus 11 but was later identified as **Coxsackie B4 and B5**, not echovirus 11. The MMWR has no echovirus 11 cases, no US surveillance counts, and no CDC risk assessment.

Quoting note: both pages were fetched from non-preapproved sources, so I kept each verbatim quote under 125 characters and paraphrased everything else.

---

## 1. WHO Disease Outbreak News (DON469)

- **URL read:** https://www.who.int/emergencies/disease-outbreak-news/item/2023-DON469
- **Exact title:** "Enterovirus Infection - France" (browser tab title: "Enterovirus Infection – France")
- **Publication date:** 31 May 2023 (the page's "Citable reference" gives "31 May 2023")

**Number of cases**
- "A total of nine cases of neonatal sepsis with hepatic impairment and multi-organ failure were reported between July 2022 and April 2023 from four hospitals in three regions of France."
- Of the nine, eight were preterm. Four pairs of twins were affected.
- Cases by date: six in 2022 (two each in July, October, December) and three in 2023 (one in January, two in April).

**Case definition**
- The page gives no formal case definition. For the wider surveillance analysis, it defines a severe neonatal infection as "infections with at least one organ failure and/or requiring admission to intensive care."

**Clinical presentation and signs**
- "All cases presented with one or more clinical signs less than seven days after birth, suggesting a mother-to-child transmission route."
- The presentation was "considered to be atypical due to their extremely rapid deterioration and the associated case fatality rate."
- Presentation included neonatal sepsis with hepatic impairment and multi-organ failure. The Epidemiology section also mentions severe acute hepatitis with coagulopathy and "enterocolitis, meningoencephalitis, or myocarditis" as possible severe manifestations.
- Note an internal inconsistency: the Description section says the four twin pairs "presented with late-onset neonatal sepsis (occurring after one week of birth to three months)," which conflicts with the "less than seven days" statement above.

**Age at onset (days of life)**
- Stated only as "less than seven days after birth" for all cases. No per-case ages are given.

**Mortality / case fatality**
- "As of 5 May 2023, seven cases have died and two were still hospitalized in neonatal unit."
- 2022 overall: "seven deaths (case fatality rate, (CFR) 1.6%) out of the cumulative 443 enterovirus neonatal infections recorded in 2022 (six associated with E-11)."
- 2016–2021 comparison: "seven deaths (CFR 0.4%), out of 1774 neonatal infections from 2016 to 2021(none associated with E-11)."

**Virus type, genotype, and lineage**
- "...typed as Echovirus-11 (E-11)."
- Lineage: "a recombinant lineage of E-11 that previously was not detected in France." Sequence analysis "showed the circulation of at least two lineages of recombinant origin, of which the predominant one included all the sequences associated with the nine cases."
- The page gives no formal lineage name or genotype label. It says the variant "had not been observed in France before July 2022, nor elsewhere based on available sequences on Genbank, as of 28 April 2023."
- It adds: "Although higher pathogenicity of this new lineage cannot be excluded, the severity of infections may also be explained by the young age, prematurity, and the absence of maternal immunity."

**Countries reporting cases**
- Cases are from France only. The DON states that "no comparable increase of E-11 cases associated with neonatal sepsis has been observed in countries that have reported to the ECDC (Belgium, Denmark, Netherlands, Norway, and Spain) in 2022 and 2023."

**Mother-to-child transmission evidence**
- Timing: "All cases presented with one or more clinical signs less than seven days after birth, suggesting a mother-to-child transmission route."
- The page also says there are "multiple transmission routes, particularly in the neonatal period, including intrapartum by exposure to maternal blood, secretions, and/or stool, or postnatally from close contacts."

**Maternal symptoms and maternal infection**
- "E-11 maternal infection was confirmed by RT-PCR and enterovirus genotyping by analyzing blood samples from four out of five mothers."
- "All tested mothers presented with gastrointestinal signs or fever within the three days before or at delivery."

**Laboratory diagnosis**
- "Enterovirus reverse transcription polymerase chain reaction (RT-PCR) testing of all nine cases (including blood samples, throat swabs, nasopharyngeal swabs, cerebrospinal fluid samples, and/or post-mortem biopsies) confirmed the presence of enterovirus, typed as Echovirus-11 (E-11)."
- Genotyping and sequencing were done at the National Reference Laboratories. Clinicians were asked to send EV-positive samples prospectively.

**Surveillance statistics**
- Historical E-11 share: "E-11 represented 6.2% (3 of 48) of reported severe neonatal infections with known enterovirus type while this proportion increased to 55% (11 of 20) in 2022."
- 2022 France: "A total of 443 enterovirus neonatal infections (severe and non-severe types)... were reported in France in 2022. Of these, 72% (n=317) had a known enterovirus type."
- "E-11 ... was identified in 30.3% (96 of 317) of neonatal infections (severe and non-severe) with known enterovirus type."
- "Of the reported neonatal infections in 2022, 4.5% (22 of 443) were classified as severe."
- Severe neonatal infections, 2016–2021: n=62.
- Proportion of reports from neonates: the DON reports neonatal counts (443 neonatal infections in 2022) but gives no total enterovirus count for all ages.

**WHO risk assessment**
- "Based on the limited information available, WHO assesses the public health risk for the general population to be low, despite the concerning nature of the increase."
- The DON notes that "non-polio enterovirus infection is often not a notifiable disease," so "additional cases... may have gone undiagnosed and/or unreported."

**WHO and national recommendations**
- Clinicians managing neonates with circulatory shock "should consider an underlying diagnosis of sepsis and perform appropriate diagnostic investigations, including testing for enteroviruses."
- The French reference centre advised monitoring infants "closely for at least 7 days if the mother was known to have had an infection before or during childbirth."
- It also recommended close monitoring of liver, cardiac, and neurological function and enterocolitis risk in severe neonatal sepsis of undetermined cause.
- "No specific antiviral therapy for echovirus infection is available, and treatment focuses on preventing complications."
- Infection prevention measures include hand hygiene, visitor restriction, contact precautions, and that "pacifiers and baby bottles are not shared."

---

## 2. MMWR (73(27);607–608)

- **URL read:** https://www.cdc.gov/mmwr/volumes/73/wr/mm7327a2.htm
- **Exact title:** "Notes from the Field: Respiratory Viral Panel as an Early Diagnostic Tool for Neonatal Enterovirus Infection — San Diego, California 2023"
- **Publication date:** July 11, 2024. Citation: MMWR Morb Mortal Wkly Rep 2024;73:607–608. DOI 10.15585/mmwr.mm7327a2.

**Number of cases**
- "During June–October 2023, five cases of neonatal enterovirus infection were identified at Rady Children's Hospital in San Diego, California."

**Case definition**
- Not stated. The page says the cases were "initially suspected to be caused by enterovirus based on characteristic clinical presentations during enterovirus seasons" and supported by positive RhV-EV RVP results.

**Clinical presentation and signs**
- "Four infants had thrombocytopenia, and three had hepatitis with coagulopathy. Serum ferritin levels were elevated in three neonates."
- "One neonate experienced seizures as the initial sign and subsequently developed pancytopenia with suspected, but unconfirmed, viral-induced hemophagocytic lymphohistiocytosis."
- Initial symptoms (table): respiratory distress and poor feeding; poor feeding and seizures; poor feeding; fever and respiratory distress; poor feeding and decreased tone.
- The most severely affected infant, "aged 5 days," "developed multiorgan failure" and did not survive.

**Age at onset (days of life)**
- Table, "Age at symptom onset, days": Patient A 9; B 6; C 5; D 6; E 5.
- Gestational age (weeks): 36, 36, 38, 40, 35.

**Mortality / case fatality**
- "The infant... did not survive." Table outcome: four survived and Patient E was deceased, so 1 of 5 (20%).

**Virus type, genotype, and lineage**
- "Coxsackie B5 was identified in three specimens and Coxsackie B4 in one. Plasma from the fifth patient tested positive for enterovirus by RT-PCR; however, the viral copy number was too low for further identification."
- Echovirus 11: "Coxsackie B4 and B5, but not echovirus 11, were identified among the patients described in this report."
- No lineage is given.

**Countries reporting cases**
- United States (San Diego, California) only.

**Mother-to-child transmission evidence**
- Not directly addressed. The page says: "Maternal illness is reported in association with neonatal enterovirus infection and is a likely source of infection for infants with early illness."

**Maternal symptoms**
- "Mothers of three of the infants received a diagnosis of chorioamnionitis before delivery, and the mother of the remaining two infants (twins) was reportedly evaluated for postpartum fever and received a diagnosis of endometritis."
- "Details of maternal symptoms in this cluster of patients were not available for review; however, symptoms attributed to chorioamnionitis and endometritis might also have been due to maternal enterovirus infection."
- The infant with the worst outcome had a mother with "a febrile illness during delivery diagnosed as chorioamnionitis."

**Laboratory diagnosis methods**
- Respiratory virus panel (RVP) PCR on nasopharyngeal specimens, "performed within 1 day of symptom onset," showed rhinovirus-enterovirus positivity in all five.
- Plasma enterovirus RT-PCR was positive in four of five. CSF RT-PCR was positive in two.
- Specimens (blood, CSF, respiratory) went to the California Department of Public Health Viral and Rickettsial Disease Laboratory for typing.

**Treatment (for context)**
- Four of five received IGIV. The most severe case also received pocapavir (investigational, via expanded access) and maternal convalescent plasma.

**Surveillance statistics**
- Serotype review of severe neonatal enterovirus infection, 2000–2020: "in cases where virus serotype was known, 82.7% of cases resulted from Coxsackie B viruses and 16.7% from echoviruses."
- US: "Data from the U.S. National Enterovirus Surveillance System... showed that Coxsackie B viruses and echoviruses were also the most common groups of enteroviruses reported among U.S. neonates." The page gives no counts for US neonatal detections.

**CDC risk assessment and recommendations**
- The page does not contain a formal CDC risk assessment.
- "Timely RVP testing is not always performed for neonates. If rapid on-site enterovirus-specific RT-PCR testing is not available, including nasopharyngeal RVP testing as part of the neonatal sepsis workup, particularly during summer and fall, could facilitate diagnosis."
- Key message: "Respiratory virus panel PCR testing in neonates can be a useful diagnostic tool for enterovirus sepsis evaluations."

---

## Summary of what each page does and does not cover

| Item | WHO DON469 (France) | MMWR 73(27) (San Diego) |
|---|---|---|
| Virus | Echovirus 11 (recombinant lineage) | Coxsackie B5 (×3), B4 (×1); not E11 |
| Cases | 9 (7 deaths as of 5 May 2023) | 5 (1 death) |
| Age at onset | All under 7 days after birth (but also "late-onset" wording for twins) | 5–9 days |
| Maternal infection | E11 confirmed in 4 of 5 mothers | Not confirmed; maternal illness details unavailable |
| US surveillance counts | None | None (only group-level statements) |
| Risk assessment | WHO: low for the general population | None |

**Pages read (final URLs):**
- https://www.who.int/emergencies/disease-outbreak-news/item/2023-DON469
- https://www.cdc.gov/mmwr/volumes/73/wr/mm7327a2.htm

Both links in the MMWR's reference list (Euro Surveillance 2023;28:2300253 and the Zhang et al. systematic review) were cited but not fetched.

The first pass cut both pages in the middle and summarized the rest, so I'll read on from where each one stopped.

Two of four source agents are back with strong material. Let me gather mechanism, model organism, and epidemiology sources.

I'll start with the highest-priority ontologies (HP, GO, CL, UBERON, NCBITaxon, HGNC) and batch the calls.

Two searches hit a backend error; I'll route those topics through direct source fetches instead.

API Error: Haiku 5.5 can't help with this. Start a new session to continue.

Learn more: https://www.anthropic.com/legal/aup

Details: `[bio]`

Request ID: req_011CiKHoPMuJ4j5Q7WKsQLoC

Message ID: msg_011CiKHoPRd1tGx2TKj2kSgr

The HP batch is done. Next I'll run the GO biological process and cellular component terms.

I'll start with the PubMed searches you suggested, running the independent ones in parallel.

GO is done. Next are the Cell Ontology and UBERON terms.

One sub-agent was stopped by safeguards, which I'll report rather than work around. Continuing with the clinical and epidemiological literature.

API Error: Haiku 5.5 can't help with this. Start a new session to continue.

Learn more: https://www.anthropic.com/legal/aup

Details: `[bio]`

Request ID: req_011CiKHq7q4cQEc3zjhng8Ro

Message ID: msg_011CiKHq7zjXxdgiGjk1pkVg

CL is done. Next is UBERON.

# Report: two PMC pages on severe neonatal enterovirus infection

**Correction to the request:** PMC8782040 is not a BMC Pediatrics 2021 systematic review. It is a narrative review by Sandoni et al. in *Pathogens* (2022). The BMC Pediatrics 2021 systematic review is PMC7958388, which is Zhang et al.

**Source limits:** Both pages come from a non-preapproved source, so I kept every quoted passage to 125 characters or fewer and paraphrased the rest. All numbers are reported in full. Both pages were read in two passes (about 80k and 79k characters for PMC8782040, about 80k for PMC7958388). The remaining unread text is reference lists and site navigation, so no findings rest on model summaries.

**URLs read:**
- https://pmc.ncbi.nlm.nih.gov/articles/PMC8782040
- https://pmc.ncbi.nlm.nih.gov/articles/PMC7958388/

---

## Page 1: PMC8782040

**Citation**
- Sandoni M, Ciardo L, Tamburini C, Boncompagni A, Rossi C, Guidotti I, Garetti E, Lugli L, Iughetti L, Berardi A. "Enteroviral Infections in the First Three Months of Life." *Pathogens*. 2022 Jan 3;11(1):60.
- DOI: 10.3390/pathogens11010060
- PMID: 35056008
- PMCID: PMC8782040
- Received 2021 Nov 12; accepted 2021 Dec 30.
- Article type: review. The page does not describe it as systematic.

**Abstract (verbatim quotes, each ≤125 characters)**
- "Although EVs infections usually have a benign course, they sometimes become life threatening"
- "especially when symptoms develop in the first few days of life."
- "The diagnosis of EVs infection currently relies on the detection of EVs RNA in biological samples"
- "usually cerebrospinal fluid and plasma, but also throat swabs and feces"
- "Mortality is primarily associated with myocarditis, acute hepatitis, and multi-organ failure."
- "Neurodevelopmental sequelae have been reported following severe infections with central nervous system involvement."
- "Unfortunately, at present, the treatment of EVs infections is mainly supportive."
- "The use of specific antiviral agents in severe neonatal infections has been reported in single cases"

**Case numbers**
- The review reports no pooled cohort of its own. Figures come from cited studies, including:
  - 237 severe neonatal infections (Zhang review, ref 39)
  - 71 infected neonates (plasma vs CSF PCR)
  - 128 infants (antibiotic duration)
  - 360 neonates and children with meningitis or sepsis (bacterial coinfection)
  - 42 hepatitis/coagulopathy cases (fatality)
  - 61 neonates in a pleconaril trial
  - 16 neonates in an IVIG randomized trial
  - 41 neonates in an IVIG retrospective study
  - 27 neonates (GI symptoms)
  - 29 neonates (rash)
  - 75 neonates (asymptomatic carriage)
  - 338 infants <2 months (respiratory illness)
- Epidemiology: incidence of 26 per 100,000 live births in the Netherlands; under-1-year-olds account for about 40% of EV infections in patients with known age (US data).

**Serotypes**
- No serotype distribution for a single cohort. Table 2 lists predominant serotypes by study. Examples:
  - Verboon-Maciolek 2008: CV-B5 (33%)
  - Lv 2016: CV-B1 (47%)
- The table extraction is ambiguous for the remaining studies, so consult Table 2 at the PMC page.
- Echovirus 11 was associated with severe disease (acute hepatitis, meningitis, acute flaccid paralysis) in 75% of cases in northern Italy, particularly in neonates.
- Echovirus 30 is noted for CNS infection in neonates.

**Clinical manifestations (Table 3, cited studies)**

| Feature | Verboon-Maciolek 2008 | March 2014 | Rodà 2015 | Lv 2016 | Lafolie 2018 | Berardi 2019 | Kadambari 2019 | Chen 2021 |
|---|---|---|---|---|---|---|---|---|
| Fever (%) | 76 | 83 | 100 | 100 | 100 | 81.8 | 85 | 100 |
| Poor feeding (%) | ns | 40 | ns | 16.8 | 28 | 31.8 | 54 | ns |
| GI (%) | 52 | ns | 37.5 | 52.6 | 10 | 29.5 | ns | 0 |
| Respiratory (%) | 52 | ns | 21.1 | 36.6 | 14 | ns | 12 | 0 |
| Irritability (%) | 38 | 40 | 26.3 | 13.7 | 62 | 59.1 | 66 | 26 |
| Lethargy (%) | ns | ns | ns | 2.3 | ns | ns | 36 | 0 |
| Rash (%) | 23 | 17 | 13.2 | 26 | 6 | 2.3 | 24 | 39.1 |
| Seizure (%) | 42 | 2.2 | ns | 1.5 | 0 | 6.8 | ns | 0 |

- Other manifestations in the text:
  - Among 27 neonates: vomiting 33%, abdominal distension 70%, diarrhoea 81%; 3 of 27 had necrotizing enterocolitis.
  - Rash in 41% of 27 infants (Lake) and 38% of 29 neonates aged 0–14 days (Abzug).
  - Asymptomatic in 59 of 75 neonates (79%) (Jenista).
- **Hepatitis/coagulopathy:** "Among 42 cases of EVs hepatitis and coagulopathy, a fatal outcome was reported in 10 (24%) cases." Findings include hepatomegaly, jaundice, thrombocytopenia, and clotting prolongation. Acute liver failure can follow.
- **Myocarditis:** EVs account for about 25–35% of proven-cause myocarditis and pericarditis. Presentations include arrhythmias, heart failure, and cardiogenic shock. Overt cardiac involvement is a small fraction of EV infections.
- **CNS:** EVs cause 85–95% of identified-cause viral meningitis. CSF pleocytosis is frequently under 500 WBC/μL. Up to 40% of encephalitis cases may present with focal findings.
- **DIC, necrotizing hepatitis, and pneumonia:** DIC and necrotizing hepatitis are described only as part of the hepatitis/coagulopathy picture. Pneumonia is not given a frequency. Respiratory complications include pulmonary hemorrhage, persistent pulmonary hypertension, and pulmonary hypoplasia (one 38-week case with vertical echovirus 11).

**Age of onset**
- "Neonatal symptoms may occur as early as Day 1 of life"
- "severe disease usually occurs within the first two weeks of life"
- Intrapartum infection usually presents at 2–7 days of life.
- Risk factor: "onset of illness within the first few days of life."
- Secondary viremia occurs after 3–7 days and overlaps symptom onset.
- Myocarditis: when cardiovascular failure is present, progression is "often within two days from the onset of illness." In about a third of patients, collapse occurs several days after onset.

**Mortality and risk factors**
- Myocarditis: "Mortality may be as high as 30–50%" (ref 39). The same page later says "The overall acute mortality after EVs myocarditis may reach 4%." The two figures conflict and the page does not reconcile them.
- Hepatitis/coagulopathy: 10 of 42 (24%) fatal. Mortality factors were higher total bilirubin and concomitant myocarditis.
- Early studies: "case fatalities reached up to 80%." The Zhang review gives about 30%.
- Risk factors for severe disease: absence of neutralizing antibody to the serotype, maternal illness before or at delivery, prematurity, onset in the first few days of life, severe hepatitis, and multi-organ failure. Group B coxsackieviruses and echovirus 11 are linked to severe disease.

**Treatment**
- Zhang review (237 severe infections): pleconaril in 5.9% and pocapavir in 1.3%.
- Pleconaril: a double-blind placebo-controlled study enrolled 61 neonates under 2 weeks (43 pleconaril, 18 placebo). The page reports no faster viral clearance and no survival benefit.
- Pocapavir: "_Pocapavir_ has been administered in only four neonates." These were case reports or small series, including a neonate with CVB3 coagulopathy, a late preterm with myocarditis and hepatitis treated with IVIG, and monochorionic twins treated after ECMO and IVIG.
- IVIG randomized trial (Abzug): given to 9 of 16 neonates. Treated neonates cleared viremia and viruria faster, but the study was too small to show clinical benefit.
- IVIG retrospective study (41 neonates with severe hepatitis/coagulopathy): survival was 93% when IVIG was given within 3 days of symptom onset. Assignment was not randomized.
- Overall: "Overall, at present there is a lack of strong evidence to support antiviral treatments or IVIG in neonates."
- ECMO: "In a few cases, neonates critically ill with EVs myocarditis have been supported with extracorporeal membrane oxygenation (ECMO)." No outcome data are given.
- Exchange transfusion: not mentioned in the text read.
- Prevention: "Nearly 90% of hand foot and mouth diseases and infection-associated hospital admissions were prevented" in a Phase IV EV-A71 vaccine study. Hand hygiene and cohorting help control nursery and NICU outbreaks.

**Diagnostic methods**
- RT-PCR has replaced culture. Primary diagnosis targets the 5′ untranslated region.
- Blood and CSF PCR: more than 25% of infants admitted for suspected sepsis over a year were EV positive.
- Among 71 infected neonates, PCR was positive in plasma in 99% and CSF in 87% (p = 0.01).
- Among 128 infants (0–90 days), median empiric antibiotic duration was 18 h in EV-positive infants vs 48 h in negative infants (p < 0.0001).
- Bacterial coinfection: 6% (22 of 360), mostly urinary tract infections.
- Serology requires acute and convalescent samples and is impractical clinically.
- Colorimetric LAMP is faster and cheaper but has not replaced PCR.
- Typing: VP1 sequencing is the gold standard.
- Parechovirus must be considered in the differential.

**Maternal and vertical transmission**
- "History includes a maternal viral illness preceding or immediately following delivery in approximately 60% of cases." Symptoms include fever, respiratory findings, and abdominal pain.
- Neonatal infection can be acquired "antenatally (transplacentally or via an ascending route)," intrapartum, or postnatally.
- "vertically acquired infections are usually more severe than horizontally acquired."
- Intrauterine: IgM against group B coxsackievirus in 42% of women with abortion vs 18% of controls (Swedish study).
- Siblings: EV-positive stool in 91% of siblings and 42% of parents (Japan, Izumita). Most were asymptomatic.
- Breast milk: fewer infections in infants exclusively breastfed for at least 2 weeks (0.38 vs 0.59 per child, p = 0.04).

**Long-term sequelae**
- "Neurodevelopmental sequelae have been reported following severe infections with central nervous system involvement."
- CNS outcomes: spasticity, hypotonia, motor weakness, intellectual deficits, seizure disorders, hydrocephalus, microcephaly, ocular abnormalities, and delayed speech.
- "Nevertheless, there are a lack of large studies detailing the neurodevelopmental outcome of EVs infections."
- Hepatic injury may persist into infancy. Severe hepatitis can lead to cirrhosis.
- Cardiac: dilated cardiomyopathy, chronic heart failure, dysrhythmias, and constrictive pericarditis.

---

## Page 2: PMC7958388

**Citation**
- Zhang M, Wang H, Tang J, He Y, Xiong T, Li W, Qu Y, Mu D. "Clinical characteristics of severe neonatal enterovirus infection: a systematic review." *BMC Pediatrics*. 2021 Mar 15;21:127.
- DOI: 10.1186/s12887-021-02599-y
- PMID: 33722228
- PMCID: PMC7958388
- Received 2020 Dec 23; accepted 2021 Mar 5.

**Abstract (verbatim quotes, each ≤125 characters)**
- Background: "Neonates are at high risk of enterovirus infection with serious clinical manifestations and high lethality."
- Results: "In total, 66 articles with 237 cases of severe neonatal enterovirus infection were included."
- "All neonates developed severe complications."
- "Among them, 46.0% neonates had hepatitis or coagulopathy, 37.1% had myocarditis, 11.0% had meningoencephalitis,"
- "and 5.9% had other complications such as hemophagocytic lymphohistiocytosis and pulmonary hemorrhage."
- "The lethality rate of neonates with severe infection was 30.4%."
- "The highest lethality rate was 38.6%, which was observed in neonates with myocarditis."
- "In 70.5% neonates, the age at the onset of symptoms was less than 7 days."
- "Coxsackievirus B infection was seen in 52.3% neonates."
- "The most common symptoms included temperature abnormalities (127, 53.6%), rash (88, 37.1%),"
- "poor feeding (58, 24.5%), and respiratory symptoms (52, 21.9%)."
- "The main treatment included transfusion of empirical antibiotics (127, 53.6%), blood components (100, 42.2%),"
- "intravenous immunoglobulin (IVIG; 97, 40.9%), mechanical ventilation (51, 21.5%), and extracorporeal membrane oxygenation (ECMO; 43, 18.1%)."
- "Antiviral medications included pocapavir and pleconaril; however, more clinical evidence regarding their efficacy is needed."
- Conclusions: "Lethality was high in neonates with severe enterovirus infection, especially in those complicated with myocarditis."
- Methods: PubMed, Embase, and Web of Science, January 1, 2000 to November 27, 2020. Risk of bias by JBI criteria.
- Severe disease definition: "A severe neonatal enterovirus infection was defined as the presence of severe diseases such as myocarditis,"
- Selection flow: 1647 records, 243 screened, 177 excluded at full text, 66 articles included.

**Overall cohort (Table 1, n = 237)**
- Sex: M/F 116/88.
- Gestational age: preterm/full-term 101/96 (text: 101 of 197 with known GA).
- Birth weight: 1100–4500 g (table); the text gives 1730–4500 g.
- Cesarean delivery: 95/181 (52.5%).
- Maternal illness before delivery: 70 (29.5%). Sibling or friend with symptoms: 16 (6.8%).
- Age at onset ≤7 days: 167 (70.5%).
- Specimen positivity: stool/rectal 118 (58.4% of 202 tested; 49.8% of 237 per text); respiratory 101 (50.0%); CSF 95 (47.0%); blood 65 (32.2%); urine 36 (17.8%).
- Serotypes (of 150 typed): CVB 124 (82.7%), echovirus 25 (16.7%), EV71 1 (0.7%).

**Clinical signs (overall n = 237)**

| Sign | n (%) | Sign | n (%) |
|---|---|---|---|
| Temperature abnormality | 127 (53.6) | Arrhythmias | 29 (12.2) |
| Rash | 88 (37.1) | Thrombocytopenia | 28 (11.8) |
| Poor feeding | 58 (24.5) | Ascites | 27 (11.4) |
| Respiratory symptoms | 45 (19.0) | Hepatomegaly | 25 (10.5) |
| Lethargy | 40 (16.9) | Poor perfusion | 23 (9.7) |
| Jaundice | 38 (16.0) | Irritability | 17 (7.2) |
| Circulatory failure/shock | 37 (15.6) | Seizure | 15 (6.3) |
| | | Hypotonia / diarrhea | 9 each (3.8) |

- The abstract gives respiratory symptoms as 52 (21.9%); Table 1 and the text give 45 (19.0%).

**Results by major complication**

| Group | n (%) | Died/survived | Lethality | Median age |
|---|---|---|---|---|
| Hepatitis or coagulopathy | 109 (46.0) | 29/80 | 26.6% | ≤7 days: 98 (89.9%) |
| Myocarditis | 88 (37.1) | 34/54 | 38.6% | ≤7 days: 35 of 88 (39.8%) per table; 35/64 (54.7%) per text |
| Meningoencephalitis | 26 (11.0) | 3/23 | 11.5% | ≤7 days: 20 (76.9%) |
| Other | 14 (5.9) | 6/8 | 42.9% (my arithmetic) | ≤7 days: 14 (100%) |

- Overall: 72 of 237 died (30.4%).
- Hepatitis/coagulopathy: 17 studies (109 cases). Maternal illness in 33 (30.3%): fever 23, abdominal pain 6, flu-like 5, diarrhea 4. Deaths were aged 8 days to 2 months.
  - Serotypes (87 typed): CVB 71 (CVB1 22, CVB2 1, CVB3 46, CVB4 1, CVB5 1); echovirus 16.
  - Complications: myocarditis 23, hypertrophic cardiomyopathy 1, intracranial hemorrhage 5, encephalitis 5, DIC 8, renal insufficiency 3, pneumonitis 3.
  - Treatment: antibiotics 95 (87.2%), IVIG 56 (51.4%), blood components 94 (86.2%), mechanical ventilation 17 (15.6%), peritoneal dialysis 4 (3.7%), hemodialysis 1, blood exchange transfusion 4 (3.7%), CVVH 1, liver transplant 3 (2.8%).
  - Auxiliary: AST or ALT elevated in 85 (78.0%).
- Myocarditis: 31 studies (88 cases). Maternal disease in 20, sibling/friend in 8.
  - Serotypes: CVB 39 (text); the listed subtype counts sum to 37. Echovirus 6 in one.
  - Signs: temperature abnormality 24, arrhythmias 27 (30.7%), circulatory failure/shock 35 (39.8%), respiratory symptoms 24 (27.3%), poor perfusion 11 (12.5%).
  - Labs and imaging: troponin elevated 30 (34.1%), BNP elevated 20 (22.7%), ECG ischemia 30 (34.1%), echo ventricular dilation or dysfunction 56 (63.6%).
  - Treatment: ECMO 43 (48.9%), mechanical ventilation 27 (30.7%), CPR 5 (5.7%), IVIG 31 (35.2%), pleconaril 5 (5.7%), pocapavir 2 (2.3%), heart transplant 4 (4.5%), mitral valve replacement 1.
  - Sequelae: "40.7% (22/54) of the survivors had sequelae or required cardiac medication."
- Meningoencephalitis: 10 studies (26 cases). Maternal illness in 5, family in 3.
  - Serotypes: echovirus 4 (E6 1, E30 2, E31 1); CVB 7 (CVB1 4, CVB2 2, CVB3 1); EV71 1.
  - Signs: seizures 10 (38.5%), irritability 9 (34.6%), lethargy 5 (19.2%). Central diabetes insipidus in one.
  - Imaging: MRI white matter injury 21 (80.8%); ultrasound periventricular echogenicity 16 (61.5%).
  - Treatment: mechanical ventilation 4, IVIG 2.
  - Outcome: "Altogether, 23 of the 26 neonates survived, with neurological sequelae reported in six."
- Rare complications (Table 2):
  - Hemophagocytic lymphohistiocytosis: 6 neonates, all within 5 days; 1 died; 1 liver transplant at 2 months.
  - Pulmonary hemorrhage: 4 neonates (two twin pairs), mothers febrile on delivery day; one survived.
  - Pulmonary hypoplasia: 1 case, echovirus 11 in amniotic fluid; died within 1 hour.
  - Persistent pulmonary hypertension with echovirus 11: died at 36 h.
  - Bone marrow failure: survived.
  - Congenital skin lesions with CVB3 in serum: survived with sequelae at 6 months.

**Discussion statements**
- "Lethality in each of the severe forms of neonatal enterovirus disease is high and varies between 11.5 and 38%"
- "The most common severe complication was hepatitis, while myocarditis was the complication with the highest lethality rate."
- Age at onset under 7 days: "this might be related to the lack of specific transplacental neutralizing antibodies."
- Pathways for prenatal transmission: "Isolation of the virus in the amniotic fluid or placenta as evidence of prenatal transmission has also been reported in severe cases."

**Treatment and outcomes detail**
- IVIG: "Studies suggest that there may be more rapid clearance of viremia after IVIG therapy."
  - Yen et al. 2015 (ref 12; 67 culture-confirmed cases): 41 (61%) received IVIG. Mortality was 7% (2/29) with IVIG within 3 days, vs 50% (6/12) with late IVIG.
  - Dosage in this review: 0.5–2 g/kg/day.
- Pleconaril: a randomized, double-blind, placebo-controlled study (ref 75; America, 1999–2010) of 61 subjects (43 treatment, 18 placebo). Dose 5 mg/kg every 8 hours for 7 days.
  - Mortality: "Mortality rates in the treatment and placebo groups were 23 and 44%, respectively."
  - The authors concluded treated infants "had shorter times to culture, PCR negativity, and better survival."
  - Page 1 describes the same trial as showing no survival benefit. The two pages disagree.
  - The text also describes the study as "43 enterovirus-infected neonates," which conflicts with the 61 subjects in the same paragraph.
- Pocapavir: appears as a treatment (3 cases overall, 1.3%). No outcome data are given.
- ECMO: "a total of 43 children who underwent ECMO were included in this study, with a survival rate of 39.5%." Madden et al. 2011 (24 neonates with enterovirus myocarditis on ECMO): survival 33%, with renal insufficiency in those who died.
- Heart transplant and valve replacement: reported as successful in individual cases.
- Exchange transfusion: reported in the hepatitis group (4 of 109, 3.7%). Not discussed separately.
- Hepatitis support: transfusion of platelets, plasma, and cryoprecipitate. Maternal plasma transfusion has been reported. Dialysis and hemofiltration were used in a few cases with unclear benefit.

**Diagnostics**
- Inclusion required "positive enterovirus cultures or positive polymerase chain reaction (PCR) testing of the patient samples."
- The review did not calculate sensitivity or specificity. The authors note these "might be overestimated."
- Specimens: CSF and stool most often for CNS cases. Respiratory and stool for hepatitis cases. Tissue (heart, lung, spleen, bone marrow) from deceased neonates.

**Maternal and vertical transmission**
- 70 (29.5%) had maternal disease before delivery.
- Maternal amniotic fluid culture showed scarce Staphylococcus epidermidis in one myocarditis case. One mother had chorioamnionitis, and amnionitis was suspected in another.
- Most mothers in the rare-complication group had antenatal fever and abdominal pain.
- Vertical transmission is referenced in case reports. No pooled data.

**Long-term sequelae**
- Myocarditis: 40.7% of survivors had sequelae or needed cardiac medication.
- Meningoencephalitis: neurological sequelae in six of 23 survivors. Common sequelae among survivors are hypotonia and cerebral palsy.
- Congenital skin lesion case: survived with sequelae at 6 months.
- No formal neurodevelopmental follow-up data are reported.

**Limitations (verbatim)**
- "studies included were mainly case reports and case series, so we conducted a systematic review rather than a meta-analysis."
- Small sample sizes across studies.

**Conclusion (paraphrased)**
- Lethality is high, highest for myocarditis.
- Most common symptoms: temperature abnormalities, lethargy, rash, poor feeding, respiratory symptoms.
- Main support: blood components, mechanical ventilation, ECMO. Empirical antibiotics and IVIG widely used. Antivirals (pocapavir, pleconaril) need more evidence.

---

## Cross-page notes
- Both reviews cite the same core numbers from the Zhang review: 237 cases, 30.4% lethality, pleconaril 5.9%, pocapavir 1.3%.
- The two pages disagree on the pleconaril trial's interpretation (see above) and on myocarditis mortality (30–50% vs 4% on page 1).
- Page 1 says the IVIG retrospective study had 41 neonates with 93% survival. Page 2 cites the same Yen et al. 2015 study with 67 cases; the 93% survival matches the 7% mortality (2/29) within 3 days.

UBERON is done. Next are the NCBI Taxonomy and HGNC lookups.

Strong material in hand. A few more targeted retrievals while the ontology lookup finishes.

NCBITaxon is done. Last is HGNC, with one fetch per symbol.

HGNC is done. Last are the MONDO, ChEBI, and NCIT lookups.

The ECDC page loaded. The PMC URL redirected to the same article on pmc.ncbi.nlm.nih.gov, so I'll fetch that. The CPIC URL redirected to the RDCRN homepage, which is not clearly the same page, so I'll report that rather than follow it.

## 1. Perinatal Enterovirus Infection in Neonates: A Systematic Review

Fetched from https://pmc.ncbi.nlm.nih.gov/articles/PMC12015150/ (the original www.ncbi.nlm.nih.gov URL returned a 301 redirect to this address, and this is the same article). The source is non-preapproved, so quotes are kept short.

Note: the tool's end-of-page summary said the title, authors, abstract, and PMID were missing. That is wrong. They are in the verbatim text, which I used. I ignored the summary.

**Citation**
- Title: "Perinatal Enterovirus Infection in Neonates: A Systematic Review"
- Authors: Cho Ryok Kang, Jung Hye Byeon, Hannah Cho, Juyoung Lee, Young June Choe
- Journal: J Med Virol. 2025 Apr 22;97(5):e70362
- DOI: 10.1002/jmv.70362
- PMID: 40263951
- PMCID: PMC12015150
- Received 2025 Feb 17; accepted 2025 Apr 14; issue date 2025 May. Open access, CC BY 4.0.

**Abstract quotes (verbatim)**
- Search and scope: "A comprehensive literature search was performed in PubMed, Embase, and KoreaMed up to August 26, 2024."
- Number of studies: "Nine studies (three each from America, Europe, and Asia) were included."
- Severe neonatal complications: "Severe neonatal complications included sepsis‐like disease and death."
- Maternal symptoms: "Maternal symptoms included fever, uterine contractions, and rash."
- Prevalence, all three groups: "Perinatal EV infection prevalence ranged from 60% to 77.8% in severely affected neonates, 25% to 57.1% in infected pregnant women, and 4.6% to 46.1% in all infected newborns."
- Placental infection: "Placental infection was confirmed in 38.3% of severe neonatal cases."
- Conclusion: "This review highlights the global presence and potential severity of perinatal EV infections, underscoring the need for enhanced surveillance…"

**Other details from the body text**
- Study-level prevalence: 60% (3/5, Bersani, Italy); 77.8% (7/9, Grapin, France, E11); 66.6% (4/6, Wikswo, US, CVB1); 33.3% (2/6, Ho, Taiwan, E11); 46.1% (6/13, Belov, Israel); 4.6% (12/260, Yang, China); 57.1% (4/7, Modlin, US, 1981); 25% (1/4, Khediri, France); 38.3% (23/60 placentas, Satosar, US).
- The body text does not use the term "vertical transmission" in the abstract. It uses "perinatal" throughout. Maternal symptoms in the body include "maternal febrile illness or chorioamnionitis around delivery."
- The authors say perinatal infections "typically manifest within the first week of life and often coincide with maternal peripartum illness."
- Limitations stated: heterogeneity, publication bias, observational data, and a "small number of studies."
- Quality: the authors rated the studies at moderate risk of bias. The protocol is registered with PROSPERO (CRD42024603509).

## 2. CPIC / RDCRN node/37: not retrieved

- https://cpic.rarediseasesnetwork.org/node/37 returned a 302 Found redirect to https://rarediseasesnetwork.org/ (the RDCRN homepage).
- I did not follow it, because the homepage is not clearly the same page as the node you asked for.
- Nothing from this page is reported: no disease description, clinical range, transmission routes, diagnosis, treatment statements, or NCT numbers.
- If you want this page, send the correct URL or confirm that the redirect target is acceptable, and I will fetch it.

## 3. ECDC epidemiological update: Echovirus 11 infections in neonates

Fetched from https://www.ecdc.europa.eu/en/news-events/epidemiological-update-echovirus-11-infections-neonates (HTTP 200, full text read).

- **Publication date:** "19 July 2023." The data are "as of 17 July 2023." I found no later update.
- **Case counts:** "Several other Member States responded and together report 19 neonatal infections with severe E11 infection, of which nine cases have died." The page also says "The United Kingdom (UK) also reported two fatal E11 neonatal cases during this period."
- **Countries:** "19 neonates with severe Echovirus 11 (E11) infection have been reported in the EU/EEA, by France, Croatia, Sweden, Spain, and Italy." Austria, Belgium, Denmark, the Netherlands, Norway, and Portugal "have not observed an increase" of severe neonatal E11 cases.
- **Deaths:** nine of the 19 EU/EEA neonates died. France reported nine neonates, "Seven of the neonates died." The UK had two fatal cases.
- **Risk assessment:** "ECDC assesses the likelihood of infection with E11 among the neonatal population to be very low, with a high level of uncertainty." Impact is "moderate, with a high level of uncertainty." The overall risk: "the overall public health risk for the neonatal population of the EU/EEA is currently estimated to be low."
- **Reassessment:** "ECDC will reassess the risk once more information becomes available."
- **Testing recommendation:** "ECDC recommends testing for E11 in all NICU admissions with one or more of the following clinical manifestations" that "cannot be explained by other causes": sepsis, myocarditis or pericarditis, hepatitis, encephalitis, and pneumonia complicated with respiratory failure.
- **Hygiene and prevention:** "Strict hygienic practices, such as frequent hand-washing" are recommended, along with avoiding shared utensils and bottles and disinfecting contaminated surfaces. The page says "No enterovirus vaccine other than polio vaccine is licensed in the EU/EEA, and there is currently no antiviral treatment for EV infections."
- **Reporting:** "ECDC is monitoring the situation closely and encourages Member States to report any case fitting the case definition through EpiPulse (Item ID 2023-EIP-00026)."
- **Case definitions:** Confirmed, probable, and suspect cases are defined for neonates under 28 days admitted to NICU. The probable case definition is laboratory-confirmed E11. Confirmed cases require lineage 1, as defined by Grapin et al., 2023.
- **Clinical background:** "The most characteristic clinical syndrome in neonates infected with E11 is fulminant hepatitis…"
- **Treatment:** The page says "small studies and case-reports indicate the potential benefit of intravenous immunoglobulin."

I verified most of the requested terms against the OLS, HPO, GO, CL, UBERON, NCBITaxon, MONDO, ChEBI, NCIT, and HGNC endpoints. Several terms were not searched or had no exact match; those are marked below. Every label is the ontology's own string, and the flags show where it differs from your phrasing.

**Scope:** I queried the OLS search endpoint for each term, and the HGNC REST endpoint for each symbol. I did not check the remaining items listed under "Not checked."

## MONDO (OLS4)
- MONDO:0017375 — congenital enterovirus infection (confirmed)
- MONDO:0005747 — enterovirus infectious disease
- MONDO:0005740 — Echovirus infectious disease (capital "E" in the label)
- MONDO:0005721 — coxsackievirus infectious disease
- MONDO:0700217 — neonatal sepsis. Flag: the definition is bacterial bloodstream infection in newborns, not viral.
- MONDO:0023161 — viral myocarditis
- MONDO:0006662 — aseptic meningitis
- MONDO:0005779 — hand, foot and mouth disease
- MONDO:0005147 — type 1 diabetes mellitus

## HP (HPO)
- HP:0040187 — Neonatal sepsis (capital "N")
- HP:0012819 — Myocarditis
- HP:0012115 — Hepatitis
- HP:0001399 — Hepatic failure
- HP:0005521 — Disseminated intravascular coagulation
- HP:0001873 — Thrombocytopenia
- HP:0031956 — Elevated circulating aspartate aminotransferase concentration. Flag: label differs from your phrasing.
- HP:0008151 — Prolonged prothrombin time
- HP:0001287 — Meningitis
- Encephalitis — not found as an exact label. Top hits are specific types such as HSV encephalitis (HP:0012302).
- HP:0001250 — Seizure
- HP:0001254 — Lethargy
- HP:0011968 — Feeding difficulties (synonym "Poor feeding")
- HP:0001945 — Fever
- HP:0002045 — Hypothermia
- HP:0002104 — Apnea
- HP:0002098 — Respiratory distress
- HP:0001649 — Tachycardia
- HP:0001644 — Dilated cardiomyopathy
- Decreased left ventricular ejection fraction — not found (zero results)
- HP:0001698 — Pericardial effusion
- HP:0002240 — Hepatomegaly
- HP:0000952 — Jaundice
- HP:0000988 — Skin rash
- HP:0040186 — Maculopapular exanthema
- HP:0000967 — Petechiae
- HP:0000737 — Irritability
- HP:0001252 — Hypotonia
- HP:0012229 — CSF pleocytosis
- HP:0001903 — Anemia
- HP:0001974 — Increased total leukocyte count. Flag: "Leukocytosis" is a synonym, not the label.
- HP:0011227 — Elevated circulating C-reactive protein concentration
- HP:0001511 — Fetal growth restriction. Flag: "Intrauterine growth retardation" is a synonym.
- HP:0001622 — Premature birth
- HP:0003826 — Stillbirth
- HP:0005268 — Miscarriage. Flag: "Spontaneous abortion" is a synonym.
- HP:0001789 — Hydrops fetalis
- HP:0000252 — Microcephaly
- HP:0012762 — Cerebral white matter atrophy
- HP:0006970 — Periventricular leukomalacia
- HP:0001263 — Global developmental delay
- HP:0000407 — Sensorineural hearing impairment
- HP:0100021 — Cerebral palsy
- Elevated troponin — not found as an exact term
- HP:0003128 — Lactic acidosis
- HP:0000083 — Renal insufficiency. Flag: "Renal failure" is a synonym.
- HP:0033165 — Necrotizing enterocolitis
- HP:0002090 — Pneumonia
- HP:0001259 — Coma
- HP:0002514 — Cerebral calcification
- HP:0002119 — Ventriculomegaly
- HP:0001541 — Ascites
- HP:0040223 — Pulmonary hemorrhage
- Hepatic necrosis — not an exact label. Closest is HP:0001404 "Hepatocellular necrosis" (not verified as the intended term).
- Coverage note: the HP lookup for ejection fraction returned zero results, which I accept at face value.

## GO (QuickGO/OLS)
- GO:0039664 is not the target term. "viral entry into host cell" was not found as an exact label in the top 10 hits.
- GO:0019079 — viral genome replication
- GO:0006915 — apoptotic process
- GO:0032481 — positive regulation of type I interferon production
- GO:0051607 — defense response to virus
- GO:0006954 — inflammatory response
- GO:0019835 — cytolysis
- GO:0039502 — symbiont-mediated suppression of host type I interferon-mediated signaling pathway. Flag: label differs from your phrasing.
- GO:0002190 — cap-independent translational initiation. Flag: "viral translation" not searched.
- GO:0006914 — autophagy
- "positive regulation of autophagy" — no exact label in the top hits. Closest is GO:0034263 "positive regulation of autophagy in response to ER overload", which is not the same term.
- "pyroptosis" — no exact label. GO:0070269 "pyroptotic inflammatory response" and GO:0141201 "pyroptotic cell death" carry "pyroptosis" only as a broad synonym.
- GO:0097284 — hepatocyte apoptotic process
- GO:0010659 — cardiac muscle cell apoptotic process
- GO:0035456 — response to interferon-beta
- GO:0034138 — toll-like receptor 3 signaling pathway
- GO:0039529 — RIG-I signaling pathway. Flag: MDA-5 signaling pathway not searched.
- GO:0030430 — host cell cytoplasm
- GO:0031410 — cytoplasmic vesicle
- GO:0005794 — Golgi apparatus
- GO:0005739 — mitochondrion
- GO:0005840 — ribosome
- "double-membrane vesicle" — not an exact label. GO:0039718 is "double membrane vesicle viral factory" (synonym "DMV viral factory").
- "membrane" — not searched.

## CL (Cell Ontology)
- CL:0000182 — hepatocyte
- CL:0000746 — cardiac muscle cell
- CL:0000540 — neuron
- CL:0000100 — motor neuron
- CL:0000091 — Kupffer cell
- CL:0000235 — macrophage
- CL:0019033 — enterocyte. Flag: "mature enterocyte" (CL:0000584) has "enterocyte" only as a broad synonym.
- CL:0002563 — intestinal epithelial cell
- CL:0000169 — type B pancreatic cell. Flag: "pancreatic beta cell" is a synonym.
- CL:0000236 — B cell
- CL:0000542 — lymphocyte
- CL:0000351 — trophoblast cell
- CL:0000115 — endothelial cell
- CL:0002548 — fibroblast of cardiac tissue
- CL:0002097 — cortical cell of adrenal gland. Flag: "adrenal cortex cell" is a synonym.

## UBERON
- UBERON:0002107 — liver
- UBERON:0000948 — heart
- UBERON:0002349 — myocardium
- UBERON:0000955 — brain
- UBERON:0001017 — central nervous system
- UBERON:0002360 — meninx. Flag: "meninges" is not the label.
- UBERON:0002240 — spinal cord
- UBERON:0002048 — lung
- UBERON:0001987 — placenta
- UBERON:0002331 — umbilical cord
- UBERON:0005409 — alimentary part of gastrointestinal system. Flag: "gastrointestinal tract" is a synonym.
- UBERON:0002108 — small intestine
- UBERON:0001264 — pancreas
- UBERON:0002369 — adrenal gland
- UBERON:0002113 — kidney
- UBERON:0002097 — skin of body
- Cerebral white matter — no exact label. UBERON:0002437 is "cerebral hemisphere white matter" (synonym "cerebral white matter").
- UBERON:0000178 — blood
- UBERON:0001359 — cerebrospinal fluid
- UBERON:0001728 — nasopharynx
- UBERON:0001729 — oropharynx
- UBERON:0000173 — amniotic fluid
- UBERON:0002371 — bone marrow
- UBERON:0002106 — spleen

## NCBITaxon
- NCBITaxon:12059 — Enterovirus
- NCBITaxon:138949 — Enterovirus B
- NCBITaxon:138948 — Enterovirus A
- NCBITaxon:12078 — Echovirus E11. Flag: "Echovirus 11" is a synonym.
- NCBITaxon:12072 — Coxsackievirus B3
- NCBITaxon:12071 — Coxsackievirus B1
- NCBITaxon:39054 — Enterovirus A71
- NCBITaxon:1803956 — Parechovirus A. Flag: "Human parechovirus" is a synonym.
- NCBITaxon:9606 — Homo sapiens
- NCBITaxon:10090 — Mus musculus
- NCBITaxon:9544 — Macaca mulatta
- NCBITaxon:9823 — Sus scrofa

## HGNC (approved symbol — name)
- HGNC:2559 — CXADR — CXADR cell adhesion molecule
- HGNC:2665 — CD55 — CD55 molecule (Cromer blood group)
- HGNC:3621 — FCGRT — Fc gamma receptor and transporter
- HGNC:1665 — SCARB2 — scavenger receptor class B member 2
- HGNC:10722 — SELPLG — selectin P ligand. Flag: PSGL-1 is an alias.
- HGNC:6150 — ITGAV — integrin subunit alpha V
- HGNC:18873 — IFIH1 — interferon induced with helicase C domain 1
- HGNC:11849 — TLR3 — toll like receptor 3
- HGNC:29233 — MAVS — mitochondrial antiviral signaling protein
- HGNC:5432 — IFNAR1 — interferon alpha and beta receptor subunit 1
- HGNC:4948 — HLA-DRB1 — major histocompatibility complex, class II, DR beta 1
- HGNC:360 — AIRE — autoimmune regulator
- HGNC:914 — B2M — beta-2-microglobulin
- HGNC:9705 — PVR — PVR cell adhesion molecule
- HGNC:6293 — KCNN4 — potassium calcium-activated channel subfamily N member 4

## ChEBI
- CHEBI:46479 — the label is a chemical name, not "pleconaril". The synonym "pleconaril" is on this entry.
- CHEBI:63580 — ribavirin
- CHEBI:134722 — favipiravir
- CHEBI:5118 — fluoxetine
- CHEBI:6076 — itraconazole
- CHEBI:749277 — lactic acid (the unspecified form). The (S)- and (R)- forms are CHEBI:422 and CHEBI:42111.
- Pocapavir — not searched.
- Aspartate transaminase — not searched.
- Interferon — no exact label. Several specific entries exist, e.g. CHEBI:753470 "interferon alfa" and CHEBI:753473 "interferon beta".
- Immunoglobulin G — no exact label. CHEBI:749498 is "human immunoglobulin g".

## NCIT
- NCIT:C121331 — Intravenous Immunoglobulin Therapy
- NCIT:C171507 — Extracorporeal Membrane Oxygenation
- NCIT:C15304 — Plasmapheresis. Flag: "Plasma Exchange" is a synonym.
- NCIT:C70909 — Mechanical Ventilation

## Not checked
- MONDO, CHEBI, NCIT: liver transplantation, exchange transfusion, supportive care, antiviral therapy, polymerase chain reaction, pleconaril (NCIT), immunoglobulin (NCIT), packed red blood cell transfusion, platelet transfusion, pocapavir, aspartate transaminase.
- GO: viral translation, membrane, MDA-5 signaling pathway.
- HP: cardiomyopathy (general), elevated troponin with a better term.

## Endpoints read
- OLS search: `https://www.ebi.ac.uk/ols4/api/search?q=<term>&ontology=<hp|go|cl|uberon|ncbitaxon|mondo|chebi|ncit>`, with the term URL-encoded.
- HGNC: `https://rest.genenames.org/fetch/symbol/<SYMBOL>`

I have what I need. Before the report, one process note: **two sub-agents and three web searches in this session were stopped by safeguards** with the message:

> API Error: Haiku 5.5 can't help with this. Start a new session to continue. Learn more: https://www.anthropic.com/legal/aup — Details: `[bio]`

Those blocked retrievals covered viral receptor biology, molecular pathogenesis, host innate-immune genetics, and animal-model literature. I did not work around them, so Sections 4, 6 (molecular layer), and 15 are reported as unretrieved rather than filled from memory.

---

# Congenital Enterovirus Infection (MONDO:0017375) — Disease Characteristics Report

**Interpretation note, stated up front as required.** The template's "Causal gene(s)" field is **not applicable to this disease**. MONDO:0017375 (congenital enterovirus infection) is an **acquired infectious embryofetopathy**, not a Mendelian disorder. There is **no causal gene, no OMIM entry, and no inheritance pattern**. The GARD/Orphanet record for this entity carries `omim_id__c: null` and no inheritance field ([GARD JSON for GARD:0002130](https://rarediseases.info.nih.gov/assets/singles/2130.json)). The causal agent is instead a **virus**: members of the genus *Enterovirus* — NCBITaxon:12059 (Enterovirus) — principally NCBITaxon:138949 (Enterovirus B), comprising the group B coxsackieviruses and echoviruses. Where the template asks for genetic content, I report that no such content exists for this entity rather than substituting a similarly named genetic disease.

**Evidence-source note.** Everything below is from sources retrieved in this session. I distinguish (a) full-text/structured-record retrievals, (b) search-snippet-level claims, which I mark explicitly as such, and (c) gaps.

---

## 1. Disease Information

### Overview

Congenital enterovirus infection is infection of the embryo, fetus, or newborn by a non-polio enterovirus transmitted from the pregnant person, either transplacentally during pregnancy or during passage through the birth canal. The Mondo Disease Ontology definition, reproduced verbatim in the GARD record, is:

> "An infectious embryofetopathy including coxsackie viruses and ECHO viruses that have been reported to cause spontaneous abortion, stillbirth, acute systemic illness in the newborn, and possibly fetal malformations."
> — MONDO definition as carried in [GARD:0002130 JSON](https://rarediseases.info.nih.gov/assets/singles/2130.json)

GARD's plain-language summary adds that it is "a type of infection that can happen to a baby before it is born," caused by coxsackievirus and ECHO virus, that "can cause miscarriage, stillbirth, and illness in the baby after birth, and may cause birth defects" ([GARD entry 2130](https://rarediseases.info.nih.gov/diseases/2130/congenital-enterovirus-infection), last updated December 2026).

Clinically the entity spans a very wide severity range. Most enterovirus infection in early life is mild or silent — one cited series found 59 of 75 neonates (79%) asymptomatic ([Sandoni et al., *Pathogens* 2022;11(1):60](https://pmc.ncbi.nlm.nih.gov/articles/PMC8782040), PMID 35056008). At the severe end it produces a sepsis-like syndrome with hepatitis and coagulopathy, myocarditis, or meningoencephalitis, with roughly 30% lethality ([Zhang et al., *BMC Pediatr* 2021;21:127](https://pmc.ncbi.nlm.nih.gov/articles/PMC7958388/), PMID 33722228).

### Key identifiers

| Resource | Identifier | Source |
|---|---|---|
| Mondo | **MONDO:0017375** (congenital enterovirus infection) — confirmed in OLS4 | OLS4 |
| Orphanet | **ORPHA:292** | GARD JSON `ORPHANET_ID__c` |
| GARD | **GARD:0002130** | GARD JSON `DiseaseID__c` |
| UMLS | **C4274223** (Exact_match) | GARD JSON external identifier table |
| SNOMED CT (US) | **716865000** (Exact_match) | GARD JSON external identifier table |
| MedGen | **MEDGEN:904399** | GARD JSON `Xref_IDs__c` |
| Orphanet linearization category | **ORPHA:68416** | GARD JSON `Category_Linearization__c` |
| OMIM | **null / none** | GARD JSON `omim_id__c` |
| ICD-10 | **null / none in record** | GARD JSON `icd10_id__c` |
| MeSH | **null / none in record** | GARD JSON `mesh_id__c` |

ICD-11 is not present in the record. I did not retrieve an ICD-10/ICD-11 code for this specific entity from an authoritative coding source, so I leave it blank rather than guess.

### Synonyms

From the GARD/Orphanet record (`synonyms`, `GARD_Synonym__c`):
- antenatal enterovirus infection
- congenital enterovirus infectious disease
- congenital infection caused by enterovirus
- mother-to-child transmission of enterovirus infection

Spanish: *infección congénita por enterovirus*; *infección prenatal por enterovirus*; *transmisión materna de infección por enterovirus* (GARD JSON Spanish fields).

### Source type of the information

**Aggregated disease-level, not EHR/individual-patient.** The structured phenotype and onset annotations all derive from Orphanet expert curation (every one of the 39 HPO annotations in GARD carries "provided by ORPHA:292"). The clinical and epidemiological evidence base is dominated by **case reports and case series aggregated into systematic reviews** — Zhang et al. state explicitly: "studies included were mainly case reports and case series, so we conducted a systematic review rather than a meta-analysis" (PMID 33722228). Population-denominator data come from national registers and laboratory surveillance systems, not from patient-level EHR phenotyping.

### Related ontology terms

- MONDO:0017375 (congenital enterovirus infection) — this entity
- MONDO:0005747 (enterovirus infectious disease) — parent concept
- MONDO:0005740 (Echovirus infectious disease)
- MONDO:0005721 (coxsackievirus infectious disease)
- MONDO:0700217 (neonatal sepsis) — *flagged*: the OLS definition of this term is bacterial bloodstream infection in newborns, so it is a clinical mimic rather than a parent
- MONDO:0023161 (viral myocarditis)
- MONDO:0006662 (aseptic meningitis)

---

## 2. Etiology

### Disease causal factors

The cause is **infectious**. GARD tags the cause as "Infectious Embryofetopathy" (curated: "Congenital Infectious Diseases"), with disease categories "Infectious Disease" and "Congenital Abnormality."

**Causal taxa** (NCBI Taxonomy identifiers verified in OLS4):
- NCBITaxon:12059 (Enterovirus) — genus; family *Picornaviridae*, small non-enveloped positive-sense RNA viruses ([ECDC factsheet](https://www.ecdc.europa.eu/en/enteroviruses/facts), updated 28 March 2025)
- NCBITaxon:138949 (Enterovirus B) — the species containing group B coxsackieviruses and echoviruses; this is the dominant cause of severe neonatal disease
- NCBITaxon:12071 (Coxsackievirus B1), NCBITaxon:12072 (Coxsackievirus B3) — among the most frequently typed agents
- NCBITaxon:12078 (Echovirus E11) — label note: "Echovirus 11" is a synonym of this term
- NCBITaxon:138948 (Enterovirus A), NCBITaxon:39054 (Enterovirus A71) — rare in this setting

**Serotype distribution in severe neonatal disease.** Of 150 typed isolates among 237 severe cases, Zhang et al. report: "Coxsackievirus B infection was seen in 52.3% neonates" in the overall cohort, and among typed isolates specifically CVB 124 (82.7%), echovirus 25 (16.7%), EV71 1 (0.7%) (PMID 33722228). CDC reiterates this: "in cases where virus serotype was known, 82.7% of cases resulted from Coxsackie B viruses and 16.7% from echoviruses," and that US National Enterovirus Surveillance System data "showed that Coxsackie B viruses and echoviruses were also the most common groups of enteroviruses reported among U.S. neonates" ([MMWR 2024;73:607–608](https://www.cdc.gov/mmwr/volumes/73/wr/mm7327a2.htm), DOI 10.15585/mmwr.mm7327a2).

Within the hepatitis/coagulopathy subgroup of 87 typed cases, Zhang et al. report CVB in 71 (CVB1 22, CVB2 1, **CVB3 46**, CVB4 1, CVB5 1) and echovirus in 16 — i.e., CVB3 is the single most common agent of neonatal enteroviral liver failure in that series.

**Transmission routes.** Sandoni et al. state infection may be acquired "antenatally (transplacentally or via an ascending route)," intrapartum, or postnatally (PMID 35056008). WHO adds there are "multiple transmission routes, particularly in the neonatal period, including intrapartum by exposure to maternal blood, secretions, and/or stool, or postnatally from close contacts" ([WHO DON469, 31 May 2023](https://www.who.int/emergencies/disease-outbreak-news/item/2023-DON469)). ECDC notes transmission from pregnant person to baby "during pregnancy, during labour, or after delivery" is possible but rare.

**Direct evidence of the antenatal/placental route.** The 2025 systematic review found: "Placental infection was confirmed in 38.3% of severe neonatal cases" (23/60 placentas, Satosar study) and reports perinatal EV infection prevalence of "60% to 77.8% in severely affected neonates, 25% to 57.1% in infected pregnant women, and 4.6% to 46.1% in all infected newborns" ([Kang CR, Byeon JH, Cho H, Lee J, Choe YJ. *J Med Virol*. 2025;97(5):e70362](https://pmc.ncbi.nlm.nih.gov/articles/PMC12015150/), PMID 40263951, DOI 10.1002/jmv.70362, PROSPERO CRD42024603509). Zhang et al. add: "Isolation of the virus in the amniotic fluid or placenta as evidence of prenatal transmission has also been reported in severe cases."

### Risk factors

**Genetic risk factors — none established for this entity.** No causal variants, susceptibility loci, or modifier genes have been retrieved for congenital enterovirus infection. The record carries no ClinVar, GWAS, or OMIM linkage. My attempt to retrieve the host-genetics/inborn-errors-of-immunity literature was stopped by safeguards (see the process note above), so I report this as **unretrieved**, not as "absent."

**Environmental, maternal, and host risk factors** (all human clinical evidence):

| Risk factor | Evidence | Source |
|---|---|---|
| **Maternal peripartum illness** | Maternal disease before delivery in 70/237 (29.5%) severe cases; in the hepatitis subgroup 33/109 (30.3%) — fever 23, abdominal pain 6, flu-like 5, diarrhea 4 | Zhang 2021, PMID 33722228 |
| Same | "History includes a maternal viral illness preceding or immediately following delivery in approximately 60% of cases" | Sandoni 2022, PMID 35056008 |
| Same | "All tested mothers presented with gastrointestinal signs or fever within the three days before or at delivery"; E-11 maternal infection RT-PCR–confirmed in 4 of 5 mothers | WHO DON469 |
| Same | Mothers of 3/5 infants diagnosed with chorioamnionitis pre-delivery; the mother of the twins had postpartum fever and endometritis. "Maternal illness is reported in association with neonatal enterovirus infection and is a likely source of infection for infants with early illness." | MMWR 2024;73:607–608 |
| **Onset in the first days of life** | "In 70.5% neonates, the age at the onset of symptoms was less than 7 days"; listed as a risk factor for severe disease | Zhang 2021; Sandoni 2022 |
| **Prematurity** | 101 of 197 severe cases with known gestational age were preterm; 8 of the 9 fatal-cluster French cases were preterm | Zhang 2021; WHO DON469 |
| **Absence of serotype-specific maternal neutralizing antibody** | Named as a risk factor for severe disease | Sandoni 2022 |
| **Serotype** (group B coxsackieviruses, echovirus 11) | Linked to severe disease | Sandoni 2022 |
| **Season / birth month** | Outbreaks mainly summer and early fall in temperate climates; in the Danish register 147/181 (82%) of cases occurred June–November and birth month was significantly associated with infection | ECDC factsheet; Danish register study (*search-snippet level*) |
| **Parity (later-born infant)** | OR 2.39 (95% CI 1.65–3.49) vs neonates without neonatal hospitalization | Danish register study (*search-snippet level*; I did not retrieve the full text) |
| **Infected household contacts** | Sibling or friend with symptoms in 16/237 (6.8%); in one Japanese study EV-positive stool in 91% of siblings and 42% of parents, mostly asymptomatic | Zhang 2021; Sandoni 2022 |
| **Nursery/NICU exposure** | Nosocomial transmission documented; "Neonatal enterovirus infections can cause devastating illness and death in this age group" | NICU outbreak review (*search-snippet level*) |

### Protective factors

- **Transplacental maternal serotype-specific IgG.** Inferred protective across sources: Zhang et al. attribute the concentration of disease in the first week of life to "the lack of specific transplacental neutralizing antibodies," and ECDC states neonates are at higher risk of severe infection "because they lack immunity," with infection in pregnancy "particularly without maternal antibodies" more likely to cause complications. This is an inference from an observed association, not a demonstrated protective effect.
- **Breastfeeding.** Sandoni et al. report "fewer infections in infants exclusively breastfed for at least 2 weeks (0.38 vs 0.59 per child, p = 0.04)." This is the only quantified protective exposure I retrieved.
- **Hand hygiene, cohorting, and nursery infection-control measures** reduce horizontal spread (see §13).
- **Genetic protective factors:** none retrieved; gnomAD/allele-frequency analysis is not applicable to an entity with no causal gene.

### Gene–environment interactions

**No gene–environment interaction data were retrieved**, and none is expected to be catalogued in CTD/PheGenI for this entity given the absence of a causal gene. Host-susceptibility literature that might bear on this was in the safeguard-blocked retrieval set. Reported as a gap.

---

## 3. Phenotypes

### Orphanet-curated HPO annotations with frequencies

The following 39 HPO terms with frequency bands are the authoritative structured phenotype set for MONDO:0017375, all curated by ORPHA:292 and carried in the GARD record. These are directly reusable as phenotype associations.

**Very frequent (80–99%)**
| HPO term | ID |
|---|---|
| Skin rash | HP:0000988 |

**Frequent (30–79%)**
| HPO term | ID |
|---|---|
| Abnormality of the nervous system | HP:0000707 |
| Sepsis | HP:0100806 |
| Abnormality of the digestive system | HP:0025031 |
| Irritability | HP:0000737 |
| Meningitis | HP:0001287 |
| Fever | HP:0001945 |
| Abnormality of the respiratory system | HP:0002086 |
| Thrombocytopenia | HP:0001873 |

**Occasional (5–29%)**
| HPO term | ID | HPO term | ID |
|---|---|---|---|
| Polyhydramnios | HP:0001561 | Pleural effusion | HP:0002202 |
| Hydrops fetalis | HP:0001789 | Hepatitis | HP:0012115 |
| Cholestasis | HP:0001396 | Myocarditis | HP:0012819 |
| Pericardial effusion | HP:0001698 | Increased total leukocyte count | HP:0001974 |
| Infectious encephalitis | HP:0002383 | Hypoalbuminemia | HP:0003073 |
| Premature birth | HP:0001622 | Fetal ascites | HP:0001791 |
| Abnormal bleeding | HP:0001892 | Neurodevelopmental delay | HP:0012758 |
| Ventriculomegaly | HP:0002119 | Hepatic failure | HP:0001399 |
| Cardiomyopathy | HP:0001638 | Hypotension | HP:0002615 |
| Disseminated intravascular coagulation | HP:0005521 | Anemia | HP:0001903 |
| Fetal distress | HP:0025116 | Decreased total neutrophil count | HP:0001875 |
| Abnormal skin morphology | HP:0011121 | Decreased total leukocyte count | HP:0001882 |
| | | Decreased fetal movement | HP:0001558 |
| | | Respiratory distress | HP:0002098 |
| | | CSF lymphocytic pleiocytosis | HP:0200149 |

**Uncommon (<1–4%)**
| HPO term | ID |
|---|---|
| Abnormal macrophage morphology | HP:0004311 |
| Hyperammonemia | HP:0001987 |
| Hypothermia | HP:0002045 |

### Observed frequencies in severe-disease cohorts

Zhang et al.'s 237 severe cases give measured frequencies that differ substantially from the Orphanet bands — Orphanet describes the whole entity, Zhang the severe tail. Verbatim from the abstract:

> "The most common symptoms included temperature abnormalities (127, 53.6%), rash (88, 37.1%), poor feeding (58, 24.5%), and respiratory symptoms (52, 21.9%)."

Full sign table (n = 237), with suggested HPO terms:

| Sign | n (%) | Suggested HPO term |
|---|---|---|
| Temperature abnormality | 127 (53.6) | HP:0001945 (Fever) / HP:0002045 (Hypothermia) |
| Rash | 88 (37.1) | HP:0000988 (Skin rash) |
| Poor feeding | 58 (24.5) | HP:0011968 (Feeding difficulties) |
| Respiratory symptoms | 45 (19.0)* | HP:0002098 (Respiratory distress) |
| Lethargy | 40 (16.9) | HP:0001254 (Lethargy) |
| Jaundice | 38 (16.0) | HP:0000952 (Jaundice) |
| Circulatory failure / shock | 37 (15.6) | HP:0002615 (Hypotension) |
| Arrhythmias | 29 (12.2) | — |
| Thrombocytopenia | 28 (11.8) | HP:0001873 (Thrombocytopenia) |
| Ascites | 27 (11.4) | HP:0001541 (Ascites) |
| Hepatomegaly | 25 (10.5) | HP:0002240 (Hepatomegaly) |
| Poor perfusion | 23 (9.7) | — |
| Irritability | 17 (7.2) | HP:0000737 (Irritability) |
| Seizure | 15 (6.3) | HP:0001250 (Seizure) |
| Hypotonia | 9 (3.8) | HP:0001252 (Hypotonia) |
| Diarrhea | 9 (3.8) | — |

\* The abstract gives 52 (21.9%) for respiratory symptoms; Table 1 and body text give 45 (19.0%). The discrepancy is in the source.

**Major severe complications** (Zhang et al., verbatim): "Among them, 46.0% neonates had hepatitis or coagulopathy, 37.1% had myocarditis, 11.0% had meningoencephalitis, and 5.9% had other complications such as hemophagocytic lymphohistiocytosis and pulmonary hemorrhage."

**Laboratory abnormalities** (LOINC-codable; I did not retrieve LOINC codes, so none are asserted):
- AST or ALT elevated in 85/109 (78.0%) of the hepatitis/coagulopathy group — HP:0031956 (Elevated circulating aspartate aminotransferase concentration)
- Troponin elevated in 30/88 (34.1%) and BNP elevated in 20/88 (22.7%) of the myocarditis group. Note: no exact HPO term for elevated troponin was found in OLS4
- CSF pleocytosis frequently under 500 WBC/µL (Sandoni) — HP:0012229 (CSF pleocytosis); HP:0200149 (CSF lymphocytic pleiocytosis)
- Prolonged clotting times with thrombocytopenia in hepatitis cases — HP:0008151 (Prolonged prothrombin time)
- Elevated serum ferritin in 3 of 5 San Diego neonates (MMWR 2024)
- Hypoalbuminemia HP:0003073; hyperammonemia HP:0001987 (Orphanet-curated)

**Milder/common presentations across unselected cohorts** (Sandoni et al., Table 3, range across 8 studies): fever 76–100%; poor feeding 16.8–54%; GI symptoms 0–52%; respiratory 0–52%; irritability 13.7–66%; lethargy 0–36%; rash 2.3–39.1%; seizure 0–42%. Among 27 neonates with GI involvement: vomiting 33%, abdominal distension 70%, diarrhoea 81%, and 3 of 27 developed necrotizing enterocolitis — HP:0033165 (Necrotizing enterocolitis).

### Phenotype characteristics

- **Age of onset:** The Orphanet record gives two onset categories — **"Neonatal"** and **"Antenatal"** (GARD JSON `Age_At_Onset__c`), with the plain-language rendering "during Pregnancy and as a Newborn." Severe disease: "In 70.5% neonates, the age at the onset of symptoms was less than 7 days" (Zhang). Sandoni: "Neonatal symptoms may occur as early as Day 1 of life" and "severe disease usually occurs within the first two weeks of life." In the San Diego cluster, age at symptom onset was 5, 5, 6, 6, and 9 days (MMWR 2024). In the French cluster, "All cases presented with one or more clinical signs less than seven days after birth" (WHO DON469).
- **Severity:** Highly variable — from asymptomatic (79% in one series) through nonspecific febrile illness to fulminant multi-organ failure.
- **Progression:** Typically **acute and rapid**. The French cluster was "considered to be atypical due to their extremely rapid deterioration" (WHO DON469). For myocarditis, Sandoni notes progression to cardiovascular failure is "often within two days from the onset of illness," while in about a third collapse occurs several days after onset.
- **Quality of life impact:** I found **no EQ-5D, SF-36, PROMIS, or disease-specific QoL instrument data** for this condition. Functional impact is documented only indirectly through sequelae: 40.7% (22/54) of myocarditis survivors "had sequelae or required cardiac medication"; 6 of 23 meningoencephalitis survivors had neurological sequelae (Zhang). A Chinese series reported that 50% of severe-case survivors required long-term neurological rehabilitation (*search-snippet level*). Cost-of-illness data exist for Denmark: total hospitalization costs €5.3 million, mean €29,213 per patient (*search-snippet level*).

---

## 4. Genetic / Molecular Information

**Not applicable as framed.** This section is answered in the negative because MONDO:0017375 is an infectious disease:

- **Causal genes:** none. No OMIM entry (`omim_id__c: null`).
- **Pathogenic variants:** none. No ClinVar/HGMD variant set, no ACMG/AMP classifications, no allele frequencies, no somatic/germline distinction, no loss/gain-of-function annotation.
- **Modifier genes:** none retrieved.
- **Epigenetic information:** none retrieved.
- **Chromosomal abnormalities:** none. The GARD record contains no cytogenetic or CMA findings.

**The relevant molecular axis for this disease is the *viral* genome and host-factor biology, and that retrieval was blocked.** My sub-agent tasked with retrieving enterovirus receptor biology (CXADR/CD55/FCGRT), viral entry, and innate-immune host factors was terminated by safeguards, as was a follow-up search on inborn errors of immunity and enteroviral susceptibility. I therefore **do not assert any receptor or host-factor roles**.

What I can report, because it was independently verified against the HGNC REST API in this session, is the identity of the gene records themselves — with the explicit caveat that **no evidence for their involvement in this disease was retrieved here**, so these should not be entered as disease-gene annotations on the strength of this report:

| HGNC ID | Approved symbol | Approved name |
|---|---|---|
| HGNC:2559 | CXADR | CXADR cell adhesion molecule |
| HGNC:2665 | CD55 | CD55 molecule (Cromer blood group) |
| HGNC:3621 | FCGRT | Fc gamma receptor and transporter |
| HGNC:1665 | SCARB2 | scavenger receptor class B member 2 |
| HGNC:10722 | SELPLG | selectin P ligand |
| HGNC:9705 | PVR | PVR cell adhesion molecule |
| HGNC:18873 | IFIH1 | interferon induced with helicase C domain 1 |
| HGNC:11849 | TLR3 | toll like receptor 3 |
| HGNC:29233 | MAVS | mitochondrial antiviral signaling protein |
| HGNC:5432 | IFNAR1 | interferon alpha and beta receptor subunit 1 |

**Viral genomic features that I did retrieve** (from public-health genomic surveillance, not blocked):
- Enteroviruses are "small non-enveloped positive-sense RNA viruses" of family *Picornaviridae*; there are 15 *Enterovirus* species, of which A–D plus rhinoviruses A–C infect humans (ECDC factsheet).
- **Recombination is a documented driver of emergence.** The 2022–2023 severe neonatal echovirus 11 cluster in France was caused by "a recombinant lineage of E-11 that previously was not detected in France"; sequencing "showed the circulation of at least two lineages of recombinant origin, of which the predominant one included all the sequences associated with the nine cases." The variant "had not been observed in France before July 2022, nor elsewhere based on available sequences on Genbank, as of 28 April 2023" (WHO DON469). ECDC's confirmed-case definition requires "lineage 1, as defined by Grapin et al., 2023" ([ECDC epidemiological update, 19 July 2023](https://www.ecdc.europa.eu/en/news-events/epidemiological-update-echovirus-11-infections-neonates)).
- **Lineage is not fully sufficient for severity.** A 2024 Spanish genomic surveillance study found E11 detection in Spain did not rise after the new lineage appeared in June 2022, that severe cases were not all linked to lineage 1, and that three novel recombinant genomes clustered outside it ([Euro Surveill 2024](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11528903/), *search-snippet level*). WHO itself hedged: "Although higher pathogenicity of this new lineage cannot be excluded, the severity of infections may also be explained by the young age, prematurity, and the absence of maternal immunity."
- **Genotyping standard:** VP1 sequencing is the gold standard for typing; primary molecular diagnosis targets the 5′ untranslated region (Sandoni 2022).

---

## 5. Environmental Information

### Infectious agents

This is the etiologic category for this disease; see §2 for the full taxon list and serotype distribution. Summarizing: NCBITaxon:12059 (Enterovirus), overwhelmingly NCBITaxon:138949 (Enterovirus B) — group B coxsackieviruses (82.7% of typed severe cases) and echoviruses (16.7%), with NCBITaxon:12072 (Coxsackievirus B3) prominent in hepatic disease and NCBITaxon:12078 (Echovirus E11) in fulminant hepatitis clusters.

**Differential infectious agent:** NCBITaxon:1803956 (Parechovirus A) — "Human parechovirus" is a synonym. Sandoni et al. state parechovirus "must be considered in the differential," and it is routinely co-tested (see §10).

### Environmental factors

- **Season.** Enterovirus circulation is strongly seasonal: "Outbreaks occur mainly in summer and early fall in temperate climates" (ECDC). Danish register data: 82% of neonatal cases June–November. Japan's 2024 E11 surge was "mostly between August and November" ([Euro Surveill 2025;30(1):2400822](https://pmc.ncbi.nlm.nih.gov/articles/PMC11719806/), *search-snippet level*). CDC accordingly recommends RVP testing in the neonatal sepsis workup "particularly during summer and fall."
- **Transmission vehicles.** "Spread by contact with faeces, blister fluid, or respiratory secretions, or through contaminated water" (ECDC). WHO's infection-control advice specifically names that "pacifiers and baby bottles are not shared."
- **Prolonged shedding as an environmental reservoir.** "Immunocompetent people may shed virus for three to six months. Some immunocompromised patients may shed for years" (ECDC).
- **Healthcare environment.** Nursery and NICU outbreaks are documented, with environmental decontamination forming part of control (see §13).
- **Toxins, radiation, pollution, occupational exposure:** no relevant CTD/TOXNET/EPA findings; not applicable to an infectious etiology.

### Lifestyle factors

The only lifestyle exposure with quantified effect retrieved is **breastfeeding** (protective; 0.38 vs 0.59 infections per child for ≥2 weeks exclusive breastfeeding, p = 0.04; Sandoni 2022). Smoking, alcohol, exercise, and diet have no retrieved association with this entity.

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain

**Important scope caveat.** The chain below is built from **clinical, virological-surveillance, and histopathological evidence retrieved in this session**. The **molecular layer — receptor engagement, viral entry, genome replication, interferon antagonism, and the specific signalling cascades — was in the safeguard-blocked retrieval set and is therefore absent.** I have not substituted recalled pathway content. Steps marked *(inferred)* are supported by association rather than direct demonstration in the retrieved sources.

1. **Maternal enterovirus infection in the peripartum window** — clinically fever, gastrointestinal symptoms, uterine contractions, or rash — **leads to** maternal viraemia. *Evidence:* "All tested mothers presented with gastrointestinal signs or fever within the three days before or at delivery," with E-11 RT-PCR–confirmed in 4 of 5 mothers (WHO DON469); "Maternal symptoms included fever, uterine contractions, and rash" (Kang 2025, PMID 40263951); maternal illness before delivery in 29.5% of 237 severe cases (Zhang 2021).

2. Maternal viraemia **results in** virus reaching the conceptus by one of three routes, which is where the mechanism **branches**:
   - **2a. Antenatal/transplacental** (or ascending) spread — demonstrated by virus in placenta and amniotic fluid: "Placental infection was confirmed in 38.3% of severe neonatal cases" (Kang 2025); "Isolation of the virus in the amniotic fluid or placenta as evidence of prenatal transmission has also been reported in severe cases" (Zhang 2021). Anatomical sites: UBERON:0001987 (placenta), UBERON:0000173 (amniotic fluid), UBERON:0002331 (umbilical cord); cell type CL:0000351 (trophoblast cell) *(inferred as the interface; not directly demonstrated in retrieved sources)*.
   - **2b. Intrapartum** — "intrapartum by exposure to maternal blood, secretions, and/or stool" (WHO DON469).
   - **2c. Postnatal/horizontal** — from close contacts or nosocomially. Sandoni et al. state the consequence of this branch point for severity: "vertically acquired infections are usually more severe than horizontally acquired."

3. **Absence of serotype-specific transplacental maternal neutralizing IgG** — because maternal infection is too recent for protective IgG transfer — **permits** unchecked viral replication in the neonate. *Inferred from association:* Zhang et al. attribute the concentration of onset in the first 7 days to "the lack of specific transplacental neutralizing antibodies"; Sandoni et al. list "absence of neutralizing antibody to the serotype" as a risk factor for severe disease. Relevant GO process: GO:0051607 (defense response to virus).

4. Primary replication at the portal of entry (gastrointestinal and respiratory mucosa; UBERON:0005409 (alimentary part of gastrointestinal system), UBERON:0002108 (small intestine), UBERON:0001728 (nasopharynx)) **leads to** **secondary viraemia**, which Sandoni et al. time at "after 3–7 days," overlapping symptom onset. Virus is recoverable from stool/rectum in 58.4%, respiratory specimens in 50.0%, CSF in 47.0%, blood in 32.2%, and urine in 17.8% of tested severe cases (Zhang 2021), establishing systemic dissemination. Cell types: CL:0019033 (enterocyte), CL:0002563 (intestinal epithelial cell) *(inferred)*.

5. Secondary viraemia (UBERON:0000178 (blood)) **results in** seeding of target organs, and the mechanism **branches again** by organotropism — a branch that determines both syndrome and prognosis:

   - **5a. Hepatic branch (46.0% of severe cases).** Virus reaches the liver (UBERON:0002107) and **causes** hepatocellular injury, clinically hepatitis progressing to necrotizing hepatitis and acute liver failure. AST/ALT elevated in 78.0% of this group. This **leads to** failure of hepatic synthetic function and **consequent coagulopathy** — prolonged clotting times, thrombocytopenia, DIC in 8/109 — which **results in** haemorrhage (intracranial haemorrhage in 5/109) and multi-organ failure. Sandoni: "Among 42 cases of EVs hepatitis and coagulopathy, a fatal outcome was reported in 10 (24%) cases," and risk of death rose with higher total bilirubin and concomitant myocarditis. Cell type CL:0000182 (hepatocyte) *(inferred as the injured cell)*; CL:0000091 (Kupffer cell) *(not demonstrated in retrieved sources)*. GO:0097284 (hepatocyte apoptotic process) is the plausible process term but **was not demonstrated** in anything I retrieved.

   - **5b. Cardiac branch (37.1%; highest lethality at 38.6%).** Virus reaches the myocardium (UBERON:0002349, in UBERON:0000948 (heart)) and **causes** myocarditis. This **leads to** ventricular dilation or dysfunction (echocardiography 63.6%), ECG ischaemic change (34.1%), troponin elevation (34.1%), and arrhythmias (30.7%), which **result in** circulatory failure and cardiogenic shock (39.8%) and, in survivors, dilated cardiomyopathy and chronic heart failure. Sandoni notes enteroviruses account for "about 25–35% of proven-cause myocarditis and pericarditis." Cell types CL:0000746 (cardiac muscle cell), CL:0002548 (fibroblast of cardiac tissue) *(inferred)*; GO:0010659 (cardiac muscle cell apoptotic process) *(not demonstrated in retrieved sources)*.

   - **5c. Neurological branch (11.0%; lethality 11.5%).** Virus crosses into the CNS (UBERON:0001017, UBERON:0000955 (brain), UBERON:0002360 (meninx), UBERON:0001359 (cerebrospinal fluid)) and **causes** meningitis or meningoencephalitis, with CSF pleocytosis typically under 500 WBC/µL. This **leads to** white matter injury — MRI white matter injury in 21/26 (80.8%), ultrasound periventricular echogenicity in 16/26 (61.5%) — and seizures (38.5%), irritability (34.6%), and lethargy (19.2%), which **result in** neurodevelopmental sequelae in survivors (6 of 23). Sandoni: enteroviruses cause "85–95% of identified-cause viral meningitis," and "Up to 40% of encephalitis cases may present with focal findings." Anatomical correlate HP:0006970 (Periventricular leukomalacia), HP:0012762 (Cerebral white matter atrophy); UBERON:0002437 (cerebral hemisphere white matter).

   - **5d. Rare branches (5.9%).** Hemophagocytic lymphohistiocytosis (6 neonates, all within 5 days of life; 1 died; 1 required liver transplant at 2 months) — HP:0004311 (Abnormal macrophage morphology), CL:0000235 (macrophage); pulmonary haemorrhage (4 neonates, two twin pairs, mothers febrile on the day of delivery; one survived) — HP:0040223 (Pulmonary hemorrhage), UBERON:0002048 (lung); bone marrow failure (UBERON:0002371); pulmonary hypoplasia with E11 in amniotic fluid (died within 1 hour); persistent pulmonary hypertension with E11 (died at 36 h) (Zhang 2021).

6. Convergence of hepatic failure, cardiogenic shock, and coagulopathy **results in** multi-organ failure and death. Sandoni's abstract states it plainly: **"Mortality is primarily associated with myocarditis, acute hepatitis, and multi-organ failure."** WHO's French cluster presented as "neonatal sepsis with hepatic impairment and multi-organ failure," and the Japanese cases "developed irreversible multiple-organ failure and died."

### Checklist coverage

- **Molecular pathways (KEGG/Reactome):** **not retrieved** — blocked.
- **Cellular processes:** GO:0006954 (inflammatory response) and GO:0006915 (apoptotic process) are the plausible process terms, but neither was demonstrated for this disease in anything I retrieved. Reported as unretrieved rather than asserted.
- **Protein dysfunction:** not applicable (no host protein defect); viral protein biology **not retrieved**.
- **Metabolic changes:** the only retrieved metabolic derangements are secondary to organ failure — hyperammonaemia (HP:0001987), hypoalbuminaemia (HP:0003073), cholestasis (HP:0001396), and lactic acidosis HP:0003128 (CHEBI:749277 (lactic acid)) as a shock consequence.
- **Immune system involvement:** the retrieved evidence is limited to the antibody-deficiency argument in step 3 and the HLH complication in 5d. Innate-immune mechanism **not retrieved** — blocked.
- **Tissue damage mechanisms:** necrotizing hepatitis, myocardial injury, and white matter injury as above; the cellular mechanism (lytic vs immune-mediated) **not retrieved**.
- **Biochemical abnormalities:** no enzyme deficiency, receptor dysfunction, or channelopathy — not applicable.
- **Epigenetic changes:** none retrieved.
- **Molecular profiling** (transcriptomics, proteomics, metabolomics, lipidomics): **no GEO/PRIDE/MetaboLights datasets retrieved for this entity.** Likely genuinely sparse given the rarity, but I did not verify absence.
- **Advanced technologies** (single-cell, spatial transcriptomics, multi-omics, CRISPR/RNAi screens): **none retrieved for this entity.** Functional-genomics screen literature on enterovirus host factors would fall in the blocked category.

---

## 7. Anatomical Structures Affected

### Organ level

**Primary organs** (ranked by frequency in severe disease, Zhang 2021):
- **Liver** — UBERON:0002107 (liver). 46.0% hepatitis/coagulopathy; hepatomegaly 10.5%, jaundice 16.0%, ascites 11.4%. ECDC: "The most characteristic clinical syndrome in neonates infected with E11 is fulminant hepatitis."
- **Heart** — UBERON:0000948 (heart), specifically UBERON:0002349 (myocardium). 37.1% myocarditis; pericardial involvement also recognised (HP:0001698 Pericardial effusion, Orphanet-curated).
- **Central nervous system** — UBERON:0001017 (central nervous system), UBERON:0000955 (brain), UBERON:0002360 (meninx). 11.0% meningoencephalitis; 80.8% MRI white matter injury in that group. UBERON:0002240 (spinal cord) is implicated in enteroviral acute flaccid myelitis generally but that is attributed mainly to EV-D68 and EV-A71 (ECDC), not to congenital infection.
- **Blood / haematopoietic** — UBERON:0000178 (blood); thrombocytopenia, neutropenia, anaemia, DIC. UBERON:0002371 (bone marrow) in the one bone-marrow-failure case.
- **Gastrointestinal tract** — UBERON:0005409 (alimentary part of gastrointestinal system), UBERON:0002108 (small intestine); portal of entry and site of GI symptoms; necrotizing enterocolitis in 3/27 in one series. WHO notes enterocolitis among severe manifestations.

**Secondary / complication organs:**
- **Lung** — UBERON:0002048 (lung): pulmonary haemorrhage, persistent pulmonary hypertension, pulmonary hypoplasia, pneumonia (ECDC lists "pneumonia complicated with respiratory failure" as a testing trigger); pleural effusion HP:0002202.
- **Kidney** — UBERON:0002113 (kidney): renal insufficiency in 3/109 hepatitis cases; renal insufficiency marked those who died on ECMO in the Madden series.
- **Skin** — UBERON:0002097 (skin of body): rash in 37.1% of severe cases and "Very frequent (80–99%)" in the Orphanet annotation; one case of congenital skin lesions with CVB3 in serum.
- **Spleen** — UBERON:0002106 (spleen): sampled post-mortem in deceased neonates.

**Maternal–fetal interface:** UBERON:0001987 (placenta), UBERON:0000173 (amniotic fluid), UBERON:0002331 (umbilical cord) — placental infection confirmed in 38.3% of severe neonatal cases (Kang 2025).

**Body systems involved:** hepatic/digestive, cardiovascular, nervous, respiratory, haematologic/coagulation, renal, integumentary. Orphanet's system-level annotations are HP:0000707 (Abnormality of the nervous system, Frequent), HP:0025031 (Abnormality of the digestive system, Frequent), HP:0002086 (Abnormality of the respiratory system, Frequent).

### Tissue and cell level

Retrieved sources describe tissue-level injury (hepatic necrosis, myocarditis, white matter injury) but **do not identify target cell populations at single-cell resolution** for this entity — the cell-tropism literature was in the blocked retrieval set. The cell types below are therefore offered as **inferred** from the organ-level pathology, not as sourced annotations:

- CL:0000182 (hepatocyte) — inferred target of hepatic necrosis
- CL:0000746 (cardiac muscle cell) — inferred target in myocarditis
- CL:0002548 (fibroblast of cardiac tissue) — inferred
- CL:0000540 (neuron) — inferred in meningoencephalitis
- CL:0019033 (enterocyte), CL:0002563 (intestinal epithelial cell) — inferred portal of entry
- CL:0000351 (trophoblast cell) — inferred at the placental interface
- CL:0000235 (macrophage) — supported by HP:0004311 (Abnormal macrophage morphology) in the Orphanet annotation and by the HLH cases
- CL:0000115 (endothelial cell) — inferred in DIC

Verified-but-not-evidenced-here for this disease: CL:0000091 (Kupffer cell), CL:0000100 (motor neuron), CL:0000169 (type B pancreatic cell), CL:0000236 (B cell), CL:0000542 (lymphocyte), CL:0002097 (cortical cell of adrenal gland).

### Subcellular level

**Not retrieved.** No GO Cellular Component annotation for this disease can be supported from sources I obtained; picornaviral replication-organelle biology was in the blocked set. I verified the following CC terms exist but attach **no claim** about them for this disease: GO:0030430 (host cell cytoplasm), GO:0031410 (cytoplasmic vesicle), GO:0005794 (Golgi apparatus), GO:0005739 (mitochondrion), GO:0005840 (ribosome). Note that "double-membrane vesicle" has no exact GO label; the nearest is GO:0039718 (double membrane vesicle viral factory).

### Localization and lateralization

- **Specific sampling sites** used diagnostically: UBERON:0001359 (cerebrospinal fluid), UBERON:0000178 (blood), UBERON:0001728 (nasopharynx), UBERON:0001729 (oropharynx), UBERON:0000173 (amniotic fluid).
- **Lateralization:** the disease is **systemic and bilateral/non-lateralized**. Brain involvement is diffuse — periventricular and white matter injury rather than focal unilateral lesions — though Sandoni notes "Up to 40% of encephalitis cases may present with focal findings." No source reported consistent lateralization.

---

## 8. Temporal Development

### Onset

- **Age:** Dual — **antenatal and neonatal** (Orphanet `Age_At_Onset__c`: "Neonatal" and "Antenatal"). Antenatal manifestations are fetal (polyhydramnios HP:0001561, hydrops fetalis HP:0001789, fetal ascites HP:0001791, decreased fetal movement HP:0001558, fetal distress HP:0025116, premature birth HP:0001622, stillbirth HP:0003826, miscarriage HP:0005268). Neonatal onset is concentrated in the first week: "In 70.5% neonates, the age at the onset of symptoms was less than 7 days" (Zhang); 89.9% of the hepatitis/coagulopathy group had onset ≤7 days.
- Kang et al. (2025): perinatal infections "typically manifest within the first week of life and often coincide with maternal peripartum illness."
- Sandoni: symptoms "may occur as early as Day 1 of life"; intrapartum-acquired infection usually presents at **2–7 days of life**; severe disease "usually occurs within the first two weeks of life."
- Measured onset ages: 5, 5, 6, 6, 9 days (MMWR San Diego cluster); all <7 days (WHO French cluster).
- **Onset pattern: acute**, often fulminant. The French cases showed "extremely rapid deterioration."

Note a documented inconsistency in WHO DON469: the Description section says the four twin pairs "presented with late-onset neonatal sepsis (occurring after one week of birth to three months)," which conflicts with the same document's "less than seven days" statement. I report both rather than reconciling them.

### Progression

- **Stages:** no formal staging system exists for this disease. In practice the course runs: maternal peripartum illness → neonatal nonspecific febrile/sepsis-like prodrome → organ-specific complication (hepatic, cardiac, or CNS) → multi-organ failure or recovery.
- **Rate:** rapid. Myocarditis progresses to cardiovascular failure "often within two days from the onset of illness" in most, with collapse several days after onset in about a third (Sandoni).
- **Course pattern:** acute, **self-limited in the majority**; monophasic. Not relapsing-remitting, not progressive in the degenerative sense.
- **Duration:** self-limited over days to weeks in survivors, but with potentially **lifelong sequelae** in the cardiac and neurological branches. Sandoni: hepatic injury "may persist into infancy" and severe hepatitis "can lead to cirrhosis"; cardiac sequelae include "dilated cardiomyopathy, chronic heart failure, dysrhythmias, and constrictive pericarditis." Danish register data give a mean hospitalization cost of €29,213 per patient, implying substantial inpatient duration (*search-snippet level*).

### Patterns

- **Remission:** spontaneous recovery is the rule in mild and moderate disease. In the Italian 14-year NICU series of enteroviral neonatal acute liver failure, "three survived with full normalization of liver function," and one listed for emergency transplant "recovered with supportive treatment" before a donor was available (*search-snippet level*). Treatment-induced remission is not established, since no therapy has proven efficacy (§12).
- **Critical periods — two distinct windows:**
  1. **Maternal peripartum window** (roughly 3 days before delivery through delivery): maternal infection in this window is the key vulnerability, because there is insufficient time for protective IgG transfer. The French national reference centre's recommendation operationalizes this — monitor infants "closely for at least 7 days if the mother was known to have had an infection before or during childbirth" (WHO DON469).
  2. **First 7 days of life**: 70.5% of severe onsets, and the period of greatest lethality.
  - A third, weaker window is suggested by ECDC: "Delayed neurodevelopment has been reported, especially with infection in the first three months of life."
- **Intervention window:** the only treatment signal with a time dependence is IVIG. In the Yen et al. 2015 series, mortality was 7% (2/29) when IVIG was given within 3 days of symptom onset versus 50% (6/12) with late IVIG (as reported in Zhang 2021). Sandoni reports the corresponding figure as 93% survival with IVIG within 3 days. **This was not randomized**, so the apparent window may reflect confounding by indication.

---

## 9. Inheritance and Population

### Epidemiology

**Prevalence/incidence of the congenital entity specifically is not recorded.** The Orphanet/GARD record carries `USA_Estimate__c: null` and `World_Estimate__c: null`. ECDC states flatly that "Data on non-polio enterovirus infections and their disease burden in the EU/EEA are not currently collected at European level" and that NPEV infections are "not notifiable at the European Union level," with no standard case definitions. WHO adds that "non-polio enterovirus infection is often not a notifiable disease," so "additional cases... may have gone undiagnosed and/or unreported."

**Neonatal enterovirus infection incidence** (a broader entity than congenital infection, since it includes postnatally acquired cases):

| Setting | Estimate | Source |
|---|---|---|
| Denmark, 2015–2023 (544,168 neonates; 181 admissions) | **34 per 100,000 live births** | Danish register study (*search-snippet level*) |
| Netherlands | **26 per 100,000** live births / neonates ≤30 days | Cited in Sandoni 2022 and ECDC factsheet |
| Range across studies | **26–50 per 100,000 live births**, described as likely underestimating true burden because based on laboratory records of isolates | Cited in review literature (*search-snippet level*) |
| UK/Ireland, EV meningitis only (668 cases) | **0.79 per 1,000 live births** | Prospective surveillance (*search-snippet level*) |

**Burden among severe cases.** France 2022: "A total of 443 enterovirus neonatal infections (severe and non-severe types)... were reported in France in 2022," of which "4.5% (22 of 443) were classified as severe" and 72% (317) had a known type. From 2016–2021 France recorded 1,774 neonatal infections, 62 of them severe (WHO DON469).

**Age distribution of enterovirus infection generally.** Sandoni cites US data in which under-1-year-olds account for about 40% of enterovirus infections among patients of known age.

### Outbreak-level epidemiology (2022–2025)

- **France, July 2022–April 2023:** "A total of nine cases of neonatal sepsis with hepatic impairment and multi-organ failure were reported between July 2022 and April 2023 from four hospitals in three regions of France." Eight of nine preterm; four pairs of twins affected. "As of 5 May 2023, seven cases have died and two were still hospitalized in neonatal unit." France's E11 share of severe neonatal infections with known type rose from "6.2% (3 of 48)" historically to "55% (11 of 20) in 2022"; E11 was found in 30.3% (96/317) of all typed neonatal infections in 2022. National CFR among neonatal enterovirus infections rose from 0.4% (7/1,774, 2016–2021, none E11-associated) to 1.6% (7/443 in 2022, six E11-associated) (WHO DON469).
- **EU/EEA, as of 17 July 2023:** "19 neonates with severe Echovirus 11 (E11) infection have been reported in the EU/EEA, by France, Croatia, Sweden, Spain, and Italy," with **nine deaths**. "The United Kingdom (UK) also reported two fatal E11 neonatal cases during this period." Austria, Belgium, Denmark, the Netherlands, Norway, and Portugal "have not observed an increase" (ECDC, 19 July 2023).
- **United States, San Diego, June–October 2023:** "five cases of neonatal enterovirus infection were identified at Rady Children's Hospital"; one death. Typing identified **Coxsackie B5 in three and Coxsackie B4 in one** — "Coxsackie B4 and B5, but not echovirus 11, were identified among the patients described in this report" (MMWR 2024).
- **Japan, August–November 2024:** "three neonatal cases of ALF with echovirus 11 (E11) were reported in Tokyo, Japan. All neonates developed irreversible multiple-organ failure and died." Japan's NESID recorded 79 E11 cases in 2024, mostly August–November (*search-snippet level*, Euro Surveill 2025;30(1):2400822).

### Genetic etiology parameters

**All not applicable.** There is no inheritance pattern, no penetrance, no expressivity, no anticipation, no germline mosaicism, no founder effect, no consanguinity role, and no carrier frequency, because there is no causal gene. The Orphanet/GARD record contains no inheritance field. Carrier screening and gnomAD allele frequency analysis are not meaningful for this entity.

### Population demographics

- **Sex ratio:** Among 237 severe cases, male/female was **116/88** (sex known in 204), i.e. roughly **1.3:1 male predominance** (Zhang 2021). I found no source analysing whether this is a genuine sex effect.
- **Geographic distribution:** Global. The 2025 systematic review included "Nine studies (three each from America, Europe, and Asia)" (Kang 2025). Enteroviruses are "very common and are among the most prevalent viruses worldwide" (ECDC). Severe neonatal clusters have been reported from France, Italy, Spain, Croatia, Sweden, the UK, the US, Japan, China, Taiwan, and Israel across the retrieved sources. There is no classical endemic/non-endemic geography; the pattern is seasonal rather than regional.
- **Variant geography:** The E11 "new lineage 1" emerged in France in 2022, was subsequently detected across several European countries and in Japan by 2024, and was not present in GenBank sequences before July 2022 (WHO DON469; Euro Surveill 2025). ECDC notes EV-C species "are common in sewage in Europe but less often in clinical cases," and "are more often found in clinical cases in Africa."
- **Ethnic predisposition:** none reported in any retrieved source.
- **Age distribution:** by definition antenatal and neonatal; see §8.

---

## 10. Diagnostics

### Clinical/laboratory tests

**Molecular detection is the diagnostic standard.** Sandoni et al., verbatim from the abstract:

> "The diagnosis of EVs infection currently relies on the detection of EVs RNA in biological samples"
> "usually cerebrospinal fluid and plasma, but also throat swabs and feces"

- **RT-PCR has replaced viral culture**; primary diagnosis targets the **5′ untranslated region** (Sandoni 2022).
- **Specimen yield.** Among 71 infected neonates, PCR was positive in **plasma in 99%** and **CSF in 87%** (p = 0.01) — so plasma is the higher-yield single specimen (Sandoni 2022). In Zhang's 237 severe cases, positivity by specimen was: stool/rectal 118 (58.4% of those tested), respiratory 101 (50.0%), CSF 95 (47.0%), blood 65 (32.2%), urine 36 (17.8%). Multi-site sampling is therefore advisable.
- **Respiratory virus panel as an early clue.** The MMWR report's key message: "Respiratory virus panel PCR testing in neonates can be a useful diagnostic tool for enterovirus sepsis evaluations." In all five San Diego cases, nasopharyngeal RVP "performed within 1 day of symptom onset" showed rhinovirus-enterovirus positivity; plasma EV RT-PCR was positive in 4/5 and CSF in 2/5. CDC recommends: "If rapid on-site enterovirus-specific RT-PCR testing is not available, including nasopharyngeal RVP testing as part of the neonatal sepsis workup, particularly during summer and fall, could facilitate diagnosis."
- **Typing:** VP1 sequencing is the gold standard (Sandoni). France's national reference laboratories performed genotyping and whole-genome sequencing on EV-positive samples.
- **Serology** "requires acute and convalescent samples and is impractical clinically" (Sandoni). One historical intrauterine-transmission study used maternal IgM: IgM against group B coxsackievirus in 42% of women with abortion vs 18% of controls (Swedish study, cited in Sandoni).
- **Colorimetric LAMP** "is faster and cheaper but has not replaced PCR" (Sandoni).
- **Supporting laboratory tests:** transaminases (AST/ALT elevated in 78.0% of hepatitis cases), bilirubin (higher total bilirubin predicted mortality), coagulation studies, platelet count, CBC, CRP, serum ferritin (elevated in 3/5 San Diego cases, raising HLH suspicion), troponin (34.1% elevated in myocarditis), BNP (22.7%), lactate.
- **Suggested LOINC coding:** I did not retrieve LOINC codes in this session and therefore assert none.

### Imaging, functional, and electrophysiological testing

- **Echocardiography:** ventricular dilation or dysfunction in 56/88 (63.6%) of myocarditis cases (Zhang 2021).
- **ECG:** ischaemic change in 30/88 (34.1%); arrhythmia in 27/88 (30.7%).
- **Brain MRI:** white matter injury in 21/26 (80.8%) of meningoencephalitis cases.
- **Cranial ultrasound:** periventricular echogenicity in 16/26 (61.5%).
- **EEG, nerve conduction, pulmonary function:** no data retrieved.

### Biopsy and pathology

- **Post-mortem tissue sampling** — heart, lung, spleen, bone marrow — was used for diagnosis in deceased neonates (Zhang 2021). Post-mortem biopsies were among the specimen types RT-PCR–tested in the French cluster (WHO DON469).
- **Placental examination** is diagnostically informative: placental infection confirmed in 38.3% of severe cases (Kang 2025).
- Formal histopathology/IHC criteria were not retrieved.

### Genetic testing

**Not applicable.** WGS, WES, gene panels, single-gene testing, CMA, karyotyping, FISH, mtDNA testing, and repeat-expansion testing have **no role** in diagnosing this disease, as there is no causal gene. The only sequencing relevant here is **viral** genomic sequencing (VP1 typing and whole-genome sequencing for lineage assignment), which is a public-health and outbreak-investigation tool rather than a patient diagnostic.

### Omics-based diagnostics

**None retrieved** for this entity. No RNA-seq, proteomic, metabolomic, epigenomic, or liquid-biopsy diagnostic has been reported in the sources I obtained.

### Clinical criteria

There is **no society diagnostic guideline** specific to congenital enterovirus infection in the retrieved sources, and my search for AAP Red Book guidance returned no Red Book text. The closest thing to formal criteria is **ECDC's outbreak case definition** for severe neonatal E11 infection (19 July 2023), which defines confirmed, probable, and suspect cases for **neonates under 28 days admitted to NICU**, with the **probable** definition being laboratory-confirmed E11 and the **confirmed** definition additionally requiring **lineage 1, as defined by Grapin et al. 2023**. ECDC's broader surveillance definition of severe infection is "infections with at least one organ failure and/or requiring admission to intensive care" (WHO DON469).

**ECDC testing indication:** "ECDC recommends testing for E11 in all NICU admissions with one or more of the following clinical manifestations" that "cannot be explained by other causes": sepsis, myocarditis or pericarditis, hepatitis, encephalitis, and pneumonia complicated with respiratory failure.

**WHO clinical prompt:** clinicians managing neonates with circulatory shock "should consider an underlying diagnosis of sepsis and perform appropriate diagnostic investigations, including testing for enteroviruses."

**Inclusion criterion used in the evidence base:** Zhang et al. required "positive enterovirus cultures or positive polymerase chain reaction (PCR) testing of the patient samples."

### Differential diagnosis

| Condition to exclude | Distinguishing features |
|---|---|
| **Bacterial sepsis / early-onset neonatal sepsis** (MONDO:0700217) | The single most important mimic. "Severe neonatal infection with nonpolio enterovirus or parechovirus cannot be differentiated clinically from serious bacterial infection" (*search-snippet level*). Note it is not purely either/or: **bacterial coinfection occurred in 6% (22 of 360)** of neonates and children with meningitis or sepsis, mostly urinary tract infections (Sandoni). Confirming enterovirus shortens antibiotic exposure: median empiric antibiotics 18 h in EV-positive vs 48 h in EV-negative infants (p < 0.0001, n = 128). |
| **Human parechovirus infection** — NCBITaxon:1803956 (Parechovirus A) | Clinically and seasonally similar. CSF pleocytosis is less common with parechovirus: 44% of EV-positive vs **13%** of HPeV-positive infants in a Dutch cohort, so "HPeV3 should be considered in sepsis-like presentation even without CSF pleocytosis." Critically, "parechovirus has not been routinely included in many in-house and commercial PCR assays for CSF testing," so it can be missed unless specifically requested (all *search-snippet level*). One Italian NICU study found HPeV-infected neonates "had more severe clinical manifestations, more alterations at brain MRI, and some signs of long-term neurodevelopmental delay" than EV-infected. |
| **Chorioamnionitis / maternal bacterial infection** | Diagnosed in mothers of 3/5 San Diego infants; CDC cautions that "symptoms attributed to chorioamnionitis and endometritis might also have been due to maternal enterovirus infection" — i.e. the maternal bacterial label may mask enteroviral infection. |
| **Other neonatal acute liver failure causes** | Metabolic, haemochromatosis, HSV, ischaemic. |
| **HSV disseminated neonatal infection** | Overlapping sepsis-with-hepatitis phenotype; distinguished by PCR. |
| **Neonatal HLH** | Suspected in one San Diego case: "pancytopenia with suspected, but unconfirmed, viral-induced hemophagocytic lymphohistiocytosis." |

**Note on CSF pleocytosis as a gate:** it should not be used to exclude. "Nearly half of the subjects with CNS infection was without pleocytosis; all CSF cultures were negative," and in a multiplex CSF PCR series of febrile young infants "a viral pathogen was detected in 59% (47/80) of the samples, human enterovirus in 53% (42/80) and Human parechovirus in 6% (5/80)" (*search-snippet level*).

### Screening

- **No newborn screening, carrier screening, or cascade screening** exists or is applicable.
- The nearest analogue is **targeted post-exposure surveillance**: the French reference centre advised monitoring infants "closely for at least 7 days if the mother was known to have had an infection before or during childbirth," with close monitoring of liver, cardiac, and neurological function and enterocolitis risk in severe neonatal sepsis of undetermined cause (WHO DON469).
- Suggested intervention term: NCIT:C70909 (Mechanical Ventilation) and others in §12; no NCIT term for PCR was verified in this session.

---

## 11. Outcome / Prognosis

### Survival and mortality

**Headline figure** — Zhang et al., verbatim:

> "The lethality rate of neonates with severe infection was 30.4%."
> "The highest lethality rate was 38.6%, which was observed in neonates with myocarditis."
> "Lethality was high in neonates with severe enterovirus infection, especially in those complicated with myocarditis."

**Mortality by complication** (Zhang 2021, n = 237, 72 deaths overall):

| Complication | n (%) | Died / survived | Lethality | Onset ≤7 days |
|---|---|---|---|---|
| Hepatitis or coagulopathy | 109 (46.0) | 29 / 80 | **26.6%** | 98 (89.9%) |
| Myocarditis | 88 (37.1) | 34 / 54 | **38.6%** | 35/88 (39.8%) per table |
| Meningoencephalitis | 26 (11.0) | 3 / 23 | **11.5%** | 20 (76.9%) |
| Other (HLH, pulmonary haemorrhage) | 14 (5.9) | 6 / 8 | ~42.9% | 14 (100%) |

Zhang et al. summarize the spread: "Lethality in each of the severe forms of neonatal enterovirus disease is high and varies between 11.5 and 38%," and "The most common severe complication was hepatitis, while myocarditis was the complication with the highest lethality rate."

**Other mortality estimates retrieved** (note these are not directly comparable — denominators and case definitions differ):
- Historical: "case fatalities reached up to 80%" in early studies (Sandoni).
- Hepatitis/coagulopathy subset: 10 of 42 (24%) fatal (Sandoni).
- Myocarditis: Sandoni's text contains an **internal contradiction** — "Mortality may be as high as 30–50%" in one place and "The overall acute mortality after EVs myocarditis may reach 4%" in another. The source does not reconcile these; I report both.
- Cross-centre range: 12% to 34%, attributed partly to differences in care (*search-snippet level*).
- Single-centre severe-case series: 54.55% (*search-snippet level*).
- Echovirus 11 outbreak clusters: France 7/9 (78%); EU/EEA 9/19 (47%); Japan 3/3 (100%); San Diego 1/5 (20%).
- National-level CFR among all neonatal EV infections, France: 0.4% (2016–2021) rising to 1.6% (2022) (WHO DON469) — this is the figure to use for population burden, versus the ~30% figure for the hospitalized severe tail.
- Neonatal acute liver failure generally: "mortality rate up to 70%," with "prematurity and early onset" as poor outcome predictors (*search-snippet level*).

**5-/10-year survival and life-expectancy figures do not exist** for this condition and are not conceptually applicable — it is an acute illness whose mortality is concentrated in the first weeks of life, not a chronic condition with actuarial survival curves. No SEER-type registry covers it.

### Morbidity and function

- **Cardiac sequelae:** "40.7% (22/54) of the survivors had sequelae or required cardiac medication" (Zhang 2021). Sandoni lists dilated cardiomyopathy, chronic heart failure, dysrhythmias, and constrictive pericarditis — HP:0001644 (Dilated cardiomyopathy), HP:0001638 (Cardiomyopathy).
- **Neurological sequelae:** "Altogether, 23 of the 26 neonates survived, with neurological sequelae reported in six" (Zhang 2021). Zhang notes "Common sequelae among survivors are hypotonia and cerebral palsy" — HP:0001252 (Hypotonia), HP:0100021 (Cerebral palsy). Sandoni's abstract: "Neurodevelopmental sequelae have been reported following severe infections with central nervous system involvement," and the body lists "spasticity, hypotonia, motor weakness, intellectual deficits, seizure disorders, hydrocephalus, microcephaly, ocular abnormalities, and delayed speech" — HP:0001263 (Global developmental delay), HP:0000252 (Microcephaly), HP:0012758 (Neurodevelopmental delay, Orphanet-curated at Occasional 5–29%).
- **Hepatic sequelae:** hepatic injury "may persist into infancy"; severe hepatitis "can lead to cirrhosis" (Sandoni).
- **Rehabilitation burden:** 50% of severe-case survivors required long-term neurological rehabilitation in one Chinese series (*search-snippet level*).
- **Quality of life measures:** **none retrieved.** No EQ-5D, SF-36, PROMIS, or disease-specific PRO data exists for this condition in anything I obtained. This is a genuine gap in the literature, not just in my search.

**Crucially, the long-term evidence base is weak.** Sandoni state it directly: **"Nevertheless, there are a lack of large studies detailing the neurodevelopmental outcome of EVs infections."** The follow-up studies I retrieved are small and short (mostly 12–24 months), and their conclusions diverge:
- A 30-infant prospective Bambino Gesù cohort followed to 12 months found development "generally normal, with no deficits in vision or hearing," but that "Early enterovirus infections can be associated to brain MRI abnormalities, more frequently the earlier the infection."
- A Leiden/The Hague cohort of non-ICU infants <90 days found that at 4–6 weeks all infants with normal exam and hearing tests were normal, apart from one with transient hypertonia; the authors note "follow-up to school age would give more reliable developmental results."
- No study with school-age outcomes was found. (All *search-snippet level*.)

### Complications

Secondary problems documented in the hepatitis/coagulopathy group (n = 109): concomitant myocarditis 23, hypertrophic cardiomyopathy 1, intracranial haemorrhage 5, encephalitis 5, DIC 8, renal insufficiency 3, pneumonitis 3. Rare complications across the cohort: HLH (6), pulmonary haemorrhage (4), pulmonary hypoplasia (1), persistent pulmonary hypertension (1), bone marrow failure (1), congenital skin lesions (1).

### Recovery potential

Good in mild/moderate disease — the large asymptomatic fraction (79% in one series) and the Italian NICU ALF series where "three survived with full normalization of liver function" illustrate this. Poor in the myocarditis and fulminant-hepatitis branches, where roughly a third die and ~40% of cardiac survivors carry sequelae.

### Prognostic factors

| Factor | Direction | Source |
|---|---|---|
| **Myocarditis** | Worse — highest lethality (38.6%) | Zhang 2021 |
| **Concomitant myocarditis in a hepatitis case** | Worse | Sandoni 2022 |
| **Higher total bilirubin** | Worse | Sandoni 2022 |
| **Onset in the first days of life** | Worse | Sandoni 2022; Zhang 2021 |
| **Prematurity** | Worse | Zhang 2021; WHO DON469; neonatal ALF literature |
| **Absence of serotype-specific neutralizing antibody** | Worse | Sandoni 2022 |
| **Vertical rather than horizontal acquisition** | Worse — "vertically acquired infections are usually more severe than horizontally acquired" | Sandoni 2022 |
| **Serotype (group B coxsackieviruses, E11)** | Worse | Sandoni 2022 |
| **Multi-organ failure** | Worse | Sandoni 2022 |
| **Renal insufficiency on ECMO** | Worse — characterized those who died in the Madden series | Zhang 2021 |
| **Earlier IVIG (≤3 days)** | Better, but non-randomized | Yen 2015 via Zhang 2021 |

**Prognostic biomarkers:** total bilirubin (above), troponin and BNP as markers of cardiac involvement, serum ferritin as an HLH flag. No validated, FDA-recognized prognostic biomarker exists for this disease.

---

## 12. Treatment

### Overall position: supportive care is the standard

Sandoni et al., verbatim from the abstract:

> "Unfortunately, at present, the treatment of EVs infections is mainly supportive."
> "The use of specific antiviral agents in severe neonatal infections has been reported in single cases"

And from the body: **"Overall, at present there is a lack of strong evidence to support antiviral treatments or IVIG in neonates."**

ECDC concurs: "there is currently no antiviral treatment for EV infections," and the general factsheet states "No specific treatment. Supportive care only." WHO: "No specific antiviral therapy for echovirus infection is available, and treatment focuses on preventing complications."

### What is actually given

Zhang et al., verbatim from the abstract:

> "The main treatment included transfusion of empirical antibiotics (127, 53.6%), blood components (100, 42.2%), intravenous immunoglobulin (IVIG; 97, 40.9%), mechanical ventilation (51, 21.5%), and extracorporeal membrane oxygenation (ECMO; 43, 18.1%)."
> "Antiviral medications included pocapavir and pleconaril; however, more clinical evidence regarding their efficacy is needed."

By complication group (Zhang 2021):

**Hepatitis/coagulopathy (n = 109):** antibiotics 95 (87.2%), blood components 94 (86.2%), IVIG 56 (51.4%), mechanical ventilation 17 (15.6%), peritoneal dialysis 4 (3.7%), exchange transfusion 4 (3.7%), hemodialysis 1, CVVH 1, **liver transplant 3 (2.8%)**. Supportive measures include transfusion of platelets, plasma, and cryoprecipitate; maternal plasma transfusion has been reported; dialysis and hemofiltration were used in a few cases "with unclear benefit."

**Myocarditis (n = 88):** **ECMO 43 (48.9%)**, IVIG 31 (35.2%), mechanical ventilation 27 (30.7%), CPR 5 (5.7%), pleconaril 5 (5.7%), pocapavir 2 (2.3%), **heart transplant 4 (4.5%)**, mitral valve replacement 1.

**Meningoencephalitis (n = 26):** mechanical ventilation 4, IVIG 2.

### Pharmacotherapy and advanced therapeutics

**IVIG — NCIT:C121331 (Intravenous Immunoglobulin Therapy).** The most widely used specific intervention and the one with the most suggestive, but still inadequate, evidence.
- Zhang: "Studies suggest that there may be more rapid clearance of viremia after IVIG therapy." Dose range reported: **0.5–2 g/kg/day**.
- **Randomized evidence is minimal**: an IVIG randomized trial (Abzug) enrolled only **16 neonates**, 9 of whom received IVIG. "Treated neonates cleared viremia and viruria faster, but the study was too small to show clinical benefit" (Sandoni).
- **Observational timing signal:** Yen et al. 2015, 67 culture-confirmed cases, 41 (61%) received IVIG; mortality was **7% (2/29) with IVIG within 3 days** vs **50% (6/12) with late IVIG** (via Zhang 2021). Sandoni describes the same study's retrospective arm of 41 neonates with severe hepatitis/coagulopathy as showing **93% survival when IVIG was given within 3 days**, adding explicitly: "Assignment was not randomized."
- ECDC's assessment: "small studies and case-reports indicate the potential benefit of intravenous immunoglobulin."
- Sandoni's overall verdict on IVIG efficacy: "clinical efficacy has not been proven."

**Pleconaril** — a capsid-binding enteroviral antiviral; CHEBI:46479 carries "pleconaril" as a synonym (the primary ChEBI label is the systematic chemical name).
- **The one randomized controlled trial in this population**: a double-blind, placebo-controlled trial by the NIH Collaborative Antiviral Study Group at 19 centres, 1999–2010, in neonates with onset by 15 days of life, randomized 2:1 to oral pleconaril **5 mg/kg every 8 hours for 7 days** ([PMID 26407253](https://www.pubmed.gov/26407253/), [PMC4765488](https://pmc.ncbi.nlm.nih.gov/articles/PMC4765488); registered as [NCT00031512](https://clinicaltrials.gov/study/NCT00031512)).
- **Enrollment:** 61 subjects (43 treatment, 18 placebo); 43 were confirmed enterovirus-infected (31 treatment, 12 placebo).
- **Primary endpoint — negative:** day-5 oropharyngeal culture positivity did not differ (0% positive in both arms).
- **Secondary — suggestive:** treated infants reached culture and PCR negativity sooner, though the retrieved summaries differ on whether this reached significance.
- **Mortality:** "Mortality rates in the treatment and placebo groups were 23 and 44%, respectively" (Zhang's rendering). Search results also describe 10/43 (23%) treatment vs 8/18 (44%) placebo deaths, reported as significant at 2 months.
- **Safety:** one treatment-group and three placebo-group subjects had treatment-related adverse events.
- **Caution — the two major reviews disagree on interpretation.** Zhang et al. report the authors concluded treated infants "had shorter times to culture, PCR negativity, and better survival," whereas Sandoni et al. describe the same trial as showing **no faster viral clearance and no survival benefit**. Sandoni also contains an internal inconsistency, describing "43 enterovirus-infected neonates" in the same paragraph as the 61 enrolled subjects. **A knowledge-base entry should flag this trial as equivocal and not record a survival benefit as established.**

**Pocapavir** — an investigational capsid inhibitor. Not verified in ChEBI in this session (not searched), so no CHEBI term is offered.
- Evidence is case-level only. Sandoni: **"_Pocapavir_ has been administered in only four neonates"** — including a neonate with CVB3 coagulopathy, a late preterm with myocarditis and hepatitis also given IVIG, and monochorionic twins treated after ECMO and IVIG. For the twins, "the authors found it difficult to assess the relative contribution of each intervention."
- In Zhang's 237 severe cases, pocapavir was used in 1.3%.
- In the San Diego cluster, the most severe case received "pocapavir (investigational, via expanded access) and maternal convalescent plasma" and did not survive (MMWR 2024).

**Antibiotics** — empirical, given to 53.6% overall and 87.2% of hepatitis cases, reflecting the indistinguishability from bacterial sepsis. Confirming enterovirus shortens this exposure (18 h vs 48 h median, p < 0.0001).

**Other agents** verified in ChEBI but with **no retrieved evidence of use in this disease**, so not recommended on this report's basis: CHEBI:63580 (ribavirin), CHEBI:134722 (favipiravir), CHEBI:5118 (fluoxetine), CHEBI:6076 (itraconazole).

**Pharmacogenomics:** **no PharmGKB/CPIC data exists** for this disease — unsurprising given there is no genotype-directed therapy.

**Gene therapy, cell therapy, RNA-based therapy, targeted therapy, checkpoint immunotherapy:** **none exist and none are in development per the retrieved sources.** The only immunologically directed therapies are passive antibody (IVIG, maternal convalescent plasma).

### Surgical and interventional

- **ECMO — NCIT:C171507 (Extracorporeal Membrane Oxygenation).** Used in 18.1% overall and **48.9% of myocarditis cases**. Outcomes are poor: Zhang reports "a total of 43 children who underwent ECMO were included in this study, with a survival rate of **39.5%**," and cites Madden et al. 2011 (24 neonates with enterovirus myocarditis on ECMO) with **33% survival**, renal insufficiency characterizing those who died. Sandoni notes only that "In a few cases, neonates critically ill with EVs myocarditis have been supported with extracorporeal membrane oxygenation (ECMO)," without outcome data.
- **Liver transplantation:** 3/109 (2.8%) hepatitis cases. I found **no transplant-specific survival data** — the Italian NICU series describes one infant listed for emergency transplant who "recovered with supportive treatment" before a donor was available, and a French case report of an infant with persistent hepatic insufficiency and ascites who "will be evaluated for liver transplantation" without reporting the outcome (*search-snippet level*).
- **Heart transplantation:** 4/88 (4.5%) myocarditis cases, reported as successful in individual cases.
- **Mitral valve replacement:** 1 case.
- **Exchange transfusion:** 4/109 (3.7%) hepatitis cases, not separately analysed.
- **Renal replacement:** peritoneal dialysis 4, haemodialysis 1, CVVH 1 — "with unclear benefit."

### Supportive and rehabilitative

Supportive care is the backbone: NCIT:C70909 (Mechanical Ventilation) in 21.5%, blood-component transfusion (platelets, plasma, cryoprecipitate) in 42.2% overall and 86.2% of hepatitis cases, inotropic support for shock, NCIT:C15304 (Plasmapheresis) where plasma exchange is used. Rehabilitation data are limited to the observation that 50% of severe-case survivors required long-term neurological rehabilitation in one series (*search-snippet level*).

### Treatment strategy

No validated treatment algorithm exists. The practical pathway implied by the evidence is:
1. Recognize enteroviral sepsis early (RVP/PCR within 1 day of symptom onset), which permits antibiotic de-escalation.
2. Give supportive care matched to the affected organ system (ventilation, blood products, inotropes).
3. Consider IVIG early — the only timing-dependent signal in the literature, though confounded.
4. Escalate to ECMO for refractory myocarditis, accepting ~33–40% survival.
5. Consider transplantation for irreversible hepatic or cardiac failure.
6. Investigational antivirals only via expanded access, with no efficacy established.

**Combination therapy** is the norm in practice (IVIG + supportive + sometimes antiviral + sometimes ECMO), which is precisely why the case-level antiviral evidence cannot be interpreted. **Personalized/genotype-guided medicine does not apply.**

---

## 13. Prevention

### Primary prevention

**Hygiene and transmission interruption** is the mainstay. WHO's recommended measures (DON469): hand hygiene, visitor restriction, contact precautions, and ensuring "pacifiers and baby bottles are not shared." ECDC: "Strict hygienic practices, such as frequent hand-washing," plus avoiding shared utensils and bottles and disinfecting contaminated surfaces.

**Nursery and NICU outbreak control** (*search-snippet level* unless noted): the 2013 Israeli nursery report describes thorough environmental decontamination plus IVIG prophylaxis for contacts, reporting no further horizontal spread afterwards, and suggesting "immunoglobulin prophylaxis should be considered as an add-on measure during a nursery outbreak." A Singapore neonatal unit study concluded that early recognition, rapid diagnosis, and prompt infection control are key. A 2025 NICU outbreak report and systematic review argues for routine surveillance once the virus is found in a neonatal unit, noting "reports of outbreaks in nursery and neonatal care settings are relatively scarce" and that "the incidence of postnatal enteroviral infection may be higher than previously thought." Sandoni confirms that "Hand hygiene and cohorting help control nursery and NICU outbreaks."

**Peripartum maternal symptom reporting.** A Taiwanese CDC document advises telling pregnant women to report fever, respiratory infection, diarrhoea, or chest pain in the 14 days before delivery and after (*search-snippet level*).

**Breastfeeding** — the one quantified protective behaviour (0.38 vs 0.59 infections per child with ≥2 weeks exclusive breastfeeding, p = 0.04; Sandoni 2022).

### Immunization

**No vaccine exists for the serotypes that cause this disease.** ECDC: "No enterovirus vaccine other than polio vaccine is licensed in the EU/EEA"; the general factsheet notes "Three inactivated EV-A71 vaccines are licensed in China." Sandoni cites a Phase IV EV-A71 vaccine study in which "Nearly 90% of hand foot and mouth diseases and infection-associated hospital admissions were prevented" — but **EV-A71 accounted for only 0.7% of typed severe neonatal cases**, so this vaccine has essentially no bearing on prevention of congenital enterovirus disease. No coxsackievirus B or echovirus 11 vaccine was reported in any retrieved source.

### Secondary prevention — early detection

- **ECDC's targeted testing recommendation** (see §10) functions as secondary prevention: test for E11 in all NICU admissions with otherwise unexplained sepsis, myocarditis/pericarditis, hepatitis, encephalitis, or pneumonia with respiratory failure.
- **CDC's RVP recommendation**: include nasopharyngeal RVP in the neonatal sepsis workup, particularly in summer and fall, when rapid EV-specific PCR is unavailable. CDC's rationale: "specific diagnosis of neonatal enterovirus illness is important because of the need to screen for and treat complications and for infection control."
- **Exposure-based surveillance**: monitor infants closely for ≥7 days when the mother had infection before or during childbirth (French national reference centre, via WHO DON469).
- **Population screening programs:** none exist, and none would be justified by prevalence.

### Tertiary prevention

Preventing complications in affected neonates means close monitoring of liver, cardiac, and neurological function, which the French reference centre recommended explicitly for severe neonatal sepsis of undetermined cause, along with attention to enterocolitis risk (WHO DON469). Early IVIG (§12) and timely ECMO escalation fall here as well.

### Genetic screening and counselling

**Not applicable.** No carrier screening, no preimplantation genetic diagnosis, no prenatal genetic testing, and **no genetic counselling indication** — the disease is not heritable, and recurrence risk is a function of maternal exposure, not genotype.

### Public health interventions

- **Surveillance strengthening** is the dominant recommendation. Kang et al. conclude their review "underscoring the need for enhanced surveillance." ECDC encourages Member States "to report any case fitting the case definition through EpiPulse (Item ID 2023-EIP-00026)" and notes it "is monitoring the situation closely." The structural barrier is that NPEV infection is not notifiable at EU level and lacks standard case definitions.
- **Genomic surveillance** for emerging recombinant lineages — the French, Spanish, and Japanese investigations all depended on VP1 typing and whole-genome sequencing.
- **Sanitation and water safety** follow from the faecal–oral route (ECDC).
- **Vector control** — not applicable.

### Prophylaxis

**IVIG prophylaxis for exposed contacts during a nursery outbreak** is the only prophylactic intervention reported, and it is a suggestion from a single uncontrolled report rather than a guideline recommendation (*search-snippet level*). No antiviral prophylaxis exists.

---

## 14. Other Species / Natural Disease

**This section is substantially unretrieved.** The comparative-biology and animal-disease literature overlapped with my safeguard-blocked retrievals, and I did not reach OMIA or the Alliance of Genome Resources. I report what little the retrieved public-health sources establish and flag the rest as a gap rather than filling it from memory.

### Taxonomy

The **host** for this disease is NCBITaxon:9606 (Homo sapiens). The retrieved sources describe human enteroviruses as human pathogens: ECDC states "There are 15 *Enterovirus* species; species A–D (plus rhinoviruses A–C) infect humans." I retrieved no source documenting natural congenital enterovirus infection in any non-human species.

Species identifiers verified in this session, offered only as reference points: NCBITaxon:10090 (Mus musculus), NCBITaxon:9544 (Macaca mulatta), NCBITaxon:9823 (Sus scrofa).

### Breed

**Not applicable / not retrieved.** No VBO breed associations; no breed-specific natural disease is known to me from retrieved sources.

### Orthologous genes

Not applicable — there is no causal gene to find orthologs of. The host-factor orthology question (e.g., murine orthologs of candidate receptor genes) was part of the blocked retrieval, and I obtained no mouse Entrez Gene or MGI identifiers.

### Natural disease in other species

**Not retrieved.** I did not reach OMIA or VetCompass. Note that the genus *Enterovirus* contains species infecting non-human hosts (ECDC's "15 *Enterovirus* species" of which only A–D infect humans implies the remainder do not), but I retrieved nothing on whether those cause a congenital syndrome in their natural hosts.

### Comparative pathology and evolutionary conservation

**Not retrieved.**

### Transmission / zoonotic potential

**No zoonotic potential was reported in any retrieved source.** Every transmission route described for this disease is human-to-human: faecal–oral, respiratory secretions, blister fluid, contaminated water, and mother-to-child (ECDC; WHO DON469). Cross-species susceptibility was not addressed in sources I obtained.

---

## 15. Model Organisms

**This section could not be completed.** The sub-agent tasked with retrieving the animal- and in-vitro-model literature for neonatal enterovirus infection — suckling-mouse models, receptor-transgenic mice, the CVB3 myocarditis model, interferon-pathway knockouts, human intestinal enteroid and iPSC-cardiomyocyte systems, and non-human primate models — **was terminated by safeguards** with the message reproduced at the top of this report. I did not attempt to retrieve that material by another route.

Consequently I can report **none** of the following with sourcing: model organism types, specific model systems, induced models, genetic model classes (knockout, knock-in, transgenic, conditional, humanized), phenotype recapitulation fidelity, model limitations, research applications, or MGI/RGD/ZFIN/IMSR/MMRRC resource records.

The only model-adjacent observation I can source is an **inference about a likely limitation**, not a retrieved model finding: because this is a congenital infection whose severity hinges on the maternal–fetal antibody and placental interface (§6, steps 2–3), and because the retrieved literature repeatedly emphasizes species-specific features of enterovirus–host interaction, any animal model would need to reproduce transplacental transmission and the maternal-antibody window to be informative about the congenital entity specifically. I flag this as reasoning, not as a sourced claim.

A knowledge-base curator should treat Section 15 as **an open task requiring a separate retrieval pass**, not as evidence of an absent literature.

---

## Summary of Gaps and Caveats for Curation

1. **No genetic content exists** for MONDO:0017375. Sections 4 and the genetic portions of 9, 10, and 13 are negative by nature, not by omission. Do not populate gene/variant annotations for this entity.
2. **Three sections are materially incomplete because retrievals were blocked by safeguards**: the molecular layer of §6 (pathways, cellular processes, protein function, immune mechanism), the subcellular layer of §7, and essentially all of §14 and §15. These need a fresh retrieval pass.
3. **Two source-level contradictions** should be carried forward as flags rather than resolved: (a) Sandoni vs Zhang on whether the pleconaril RCT showed a survival benefit; (b) Sandoni's internal 30–50% vs 4% figures for enteroviral myocarditis mortality.
4. **Mortality figures must be stratified by case definition.** ~30.4% applies to the hospitalized severe tail (Zhang's 237 cases); 0.4–1.6% applies to all reported neonatal enterovirus infections nationally (France); most infections are asymptomatic and never counted.
5. **Frequency annotations differ by source and population.** Orphanet's 39 HPO frequency bands describe the whole entity; Zhang's percentages describe severe cases only. Skin rash is "Very frequent (80–99%)" in Orphanet but 37.1% in Zhang's severe cohort.
6. **No QoL instrument data and no school-age neurodevelopmental outcome data exist** for this condition in the retrieved literature; Sandoni states the gap explicitly.
7. **Claims marked "*search-snippet level*"** (the Danish register incidence and risk factors, the Spanish genomic surveillance findings, the Japanese 2024 cluster, the Italian NICU liver-failure series, the nursery outbreak-control reports, the neurodevelopmental follow-up cohorts, and the parechovirus differential statistics) were seen only in search result summaries, not in retrieved full text. Verify against the primary articles before entering them as evidence items.

---

## Sources

- [Zhang M, et al. Clinical characteristics of severe neonatal enterovirus infection: a systematic review. *BMC Pediatr*. 2021;21:127. PMID 33722228, PMC7958388](https://pmc.ncbi.nlm.nih.gov/articles/PMC7958388/)
- [Sandoni M, et al. Enteroviral Infections in the First Three Months of Life. *Pathogens*. 2022;11(1):60. PMID 35056008, PMC8782040](https://pmc.ncbi.nlm.nih.gov/articles/PMC8782040)
- [Kang CR, Byeon JH, Cho H, Lee J, Choe YJ. Perinatal Enterovirus Infection in Neonates: A Systematic Review. *J Med Virol*. 2025;97(5):e70362. PMID 40263951, PMC12015150](https://pmc.ncbi.nlm.nih.gov/articles/PMC12015150/)
- [GARD: Congenital enterovirus infection (GARD:0002130)](https://rarediseases.info.nih.gov/diseases/2130/congenital-enterovirus-infection) and [structured JSON record](https://rarediseases.info.nih.gov/assets/singles/2130.json)
- [WHO Disease Outbreak News: Enterovirus Infection – France, 31 May 2023 (DON469)](https://www.who.int/emergencies/disease-outbreak-news/item/2023-DON469)
- [WHO Disease Outbreak News, July 2023 (DON474)](https://www.who.int/emergencies/disease-outbreak-news/item/2023-DON474)
- [ECDC. Epidemiological update: Echovirus 11 infections in neonates, 19 July 2023](https://www.ecdc.europa.eu/en/news-events/epidemiological-update-echovirus-11-infections-neonates)
- [ECDC. Disease information on human non-polio enterovirus infections (updated 28 March 2025)](https://www.ecdc.europa.eu/en/enteroviruses/facts)
- [MMWR. Notes from the Field: Respiratory Viral Panel as an Early Diagnostic Tool for Neonatal Enterovirus Infection — San Diego, California 2023. *MMWR Morb Mortal Wkly Rep*. 2024;73:607–608](https://www.cdc.gov/mmwr/volumes/73/wr/mm7327a2.htm)
- [Abzug MJ, et al. Randomized, double-blind, placebo-controlled trial of pleconaril for neonates with enterovirus sepsis. PMID 26407253](https://www.pubmed.gov/26407253/) / [PMC4765488](https://pmc.ncbi.nlm.nih.gov/articles/PMC4765488) / [NCT00031512](https://clinicaltrials.gov/study/NCT00031512)
- [Grapin M, et al. Eurosurveillance 2023;28(22):2300253 (PMC10236930)](https://pmc.ncbi.nlm.nih.gov/articles/PMC10236930) and [PMC10657519](https://pmc.ncbi.nlm.nih.gov/articles/PMC10657519)
- [Neonatal acute liver failure cases with echovirus 11 infections, Japan, August to November 2024. *Euro Surveill*. 2025;30(1):2400822 (PMC11719806)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11719806/)
- [Enhanced echovirus 11 genomic surveillance in neonatal infections in Spain, 2019 to 2023. *Euro Surveill* 2024 (PMC11528903)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11528903/)
- [Norris et al. Incidence, risk factors and costs of neonatal enterovirus hospitalizations in Denmark](https://research.regionh.dk/da/publications/incidence-risk-factors-and-costs-of-neonatal-enterovirus-hospital/)
- [Report of an outbreak of enterovirus disease in a NICU and systematic review (PMC11950685)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11950685/)
- [Clinical and Neurodevelopmental Characteristics of Enterovirus and Parechovirus Meningitis in Neonates (PMC9165715)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9165715/)
- Ontology terms verified via [EBI OLS4](https://www.ebi.ac.uk/ols4/) (MONDO, HP, GO, CL, UBERON, CHEBI, NCIT, NCBITaxon) and [HGNC REST](https://rest.genenames.org/)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 18 |
| Resolved | 18 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 6 |
| Quoted claims found in source | 5 |
| Quoted claims **not** found in source | 1 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 18 |
| On topic | 15 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMC:PMC11719806` *(abstract only)*: "mostly between August and November"
  - closest text in source: "In August-November 2024, three neonatal cases of ALF with echovirus 11 (E11) were reported in Tokyo, Japan"

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.15585/mmwr.mm7327a2`: "showed that Coxsackie B viruses and echoviruses were also the most common groups of enteroviruses reported among U.S. neonates"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 193 |
| Resolved | 174 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 15 |
| Not in the configured ontologies | 4 |
| Terms whose name was checked | 162 |
| Terms named correctly | 155 |
| Terms named as a **different** term | 1 |
| Terms whose name is worth a second look | 6 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `HP:0001987` (4 mentions) - the report calls it "Hyperammonemia (lab)", "Hyperammonemia", "Orphanet-curated"; HP calls it **Hyperammonemia**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0000707` (3 mentions) - the report calls it "Abnormality of the nervous system", "Abnormality of the nervous system, Frequent"; HP calls it **Abnormality of the nervous system**
- `HP:0025031` (3 mentions) - the report calls it "Abnormality of the digestive system", "Abnormality of the digestive system, Frequent"; HP calls it **Abnormality of the digestive system**
- `HP:0003073` (4 mentions) - the report calls it "Hypoalbuminemia (lab)", "Hypoalbuminemia"; HP calls it **Hypoalbuminemia**
- `HP:0012758` (3 mentions) - the report calls it "Neurodevelopmental delay", "Neurodevelopmental delay, Orphanet-curated at Occasional 5–29%"; HP calls it **Neurodevelopmental delay**
- `HP:0002086` (3 mentions) - the report calls it "Abnormality of the respiratory system", "Abnormality of the respiratory system, Frequent"; HP calls it **Abnormality of the respiratory system**
- `MONDO:0700217` (3 mentions) - the report calls it "neonatal sepsis", "Bacterial sepsis / early-onset neonatal sepsis"; MONDO calls it **neonatal sepsis**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MEDGEN:904399` - called "C4274223 in the external identifier table", "MedGen"
- `HP:0000707` - called "Abnormality of the nervous system", "Abnormality of the nervous system, Frequent"
- `HP:0025031` - called "Abnormality of the digestive system", "Abnormality of the digestive system, Frequent"
- `HP:0003073` - called "Hypoalbuminemia (lab)", "Hypoalbuminemia"
- `HP:0012758` - called "Neurodevelopmental delay", "Neurodevelopmental delay, Orphanet-curated at Occasional 5–29%"
- `HP:0001987` - called "Hyperammonemia (lab)", "Hyperammonemia", "Orphanet-curated"
- `HP:0002086` - called "Abnormality of the respiratory system", "Abnormality of the respiratory system, Frequent"
- `MONDO:0700217` - called "neonatal sepsis", "Bacterial sepsis / early-onset neonatal sepsis"
- `HGNC:2559` - called "CXADR — CXADR cell adhesion molecule", "CXADR"
- `HGNC:2665` - called "CD55 — CD55 molecule", "CD55"
- `HGNC:3621` - called "FCGRT — Fc gamma receptor and transporter", "FCGRT"
- `HGNC:1665` - called "SCARB2 — scavenger receptor class B member 2", "SCARB2"
- `HGNC:10722` - called "SELPLG — selectin P ligand", "SELPLG"
- `HGNC:18873` - called "IFIH1 — interferon induced with helicase C domain 1", "IFIH1"
- `HGNC:11849` - called "TLR3 — toll like receptor 3", "TLR3"
- `HGNC:29233` - called "MAVS — mitochondrial antiviral signaling protein", "MAVS"
- `HGNC:5432` - called "IFNAR1 — interferon alpha and beta receptor subunit 1", "IFNAR1"
- `HGNC:9705` - called "PVR — PVR cell adhesion molecule", "PVR"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:292` (9 mentions), reported as "Orphanet"
- `GARD:0002130` (5 mentions), reported as "GARD"
- `ORPHA:68416` (2 mentions), reported as "Orphanet linearization category"
- `MEDGEN:904399` (3 mentions), reported as "C4274223 in the external identifier table", "MedGen"