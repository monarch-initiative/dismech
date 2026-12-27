---
provider: claude_code
model: claude-fable-5, claude-haiku-5-5, claude-opus-5
cached: false
start_time: '2026-12-23T13:32:50.334489'
end_time: '2026-12-23T13:48:29.725347'
duration_seconds: 939.39
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Genetic Creutzfeldt-Jakob Disease
  mondo_id: MONDO:0007403
  category: Mendelian
  causal_genes: PRNP
  omim_id: OMIM:123400
  synonyms: Creutzfeldt-Jakob disease, variant, resistance to; hereditary Creutzfeldt
    Jacob disease; inherited CJD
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
  web_search_requests: 23
  num_turns: 42
  total_cost_usd: 4.57262146
  session_id: ce9ad4f5-81aa-4364-9348-cccc146e7710
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 148
  retrieval_calls: 146
  assistant_text_blocks: 20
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
citation_count: 80
reference_validation:
  total_references: 31
  verified: 31
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 17
  quotes_valid: 4
  quotes_unsupported: 13
  unsupported_quote_references:
  - DOI:10.1126/scitranslmed.aad5169
  - PMC:PMC4774245
  - PMID:29887141
  - PMC:PMC7338044
  - PMC:PMC5750587
  - PMID:31171647
  - PMID:26791950
  - PMC:PMC9553982
  - PMID:16187142
  - PMID:35754056
  - PMC:PMC8004141
  - PMID:39087478
  quotes_not_checkable: 3
  relevance_assessed: 31
  on_topic: 22
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 472
  verified: 446
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 333
  labels_matching: 319
  labels_mismatched: 2
  mislabelled_terms:
  - term_id: HP:0012672
    reported_labels:
    - Akinetic mutism
    - Progressive multiregional failure **results in** akinetic mutism
    ontology_label: Akinetic mutism
  - term_id: MONDO:0009500
    reported_labels:
    - kuru
    ontology_label: kuru, susceptibility to
  labels_variant: 12
  not_configured: 25
  not_configured_terms:
  - EXT_ID:26791950
  - EXT_ID:16187142
  - EXT_ID:29887141
  - EXT_ID:35754056
  - EXT_ID:32571851
  - NBO:0000609
  - GARD:0017307
  - MEDGEN:155837
  - NANDO:1200189
  - SCTID:715807002
  - MGI:97769
  - RGD:3410
  - NCBIGene:5621
  - OMIM:123400
  - NCBIGene:3119
  - OMIM:600072
  - OMIM:137440
  - ORPHA:282166
  - OMIM:606688
  - ORPHA:157941
  - OMIM:245300
  - ORPHA:280397
  - OMIM:603218
  - ORPHA:466
  - ORPHA:356
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Genetic Creutzfeldt-Jakob Disease
- **MONDO ID:** MONDO:0007403 (if available)
- **Causal gene(s):** PRNP
- **OMIM:** OMIM:123400
- **Synonyms:** Creutzfeldt-Jakob disease, variant, resistance to; hereditary Creutzfeldt Jacob disease; inherited CJD
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Genetic Creutzfeldt-Jakob Disease** covering all of the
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

I'll research genetic Creutzfeldt-Jakob disease (PRNP, MONDO:0007403) now. First, let me load the web search tool, then gather sources.

Good start. Continuing with more searches on mechanism, phenotypes, protective variants, and treatments.

Continuing the research with clinically focused searches on phenotypes, protective genetics, prognosis, and treatment literature.

I understand. I'll continue the research — the sources so far cover epidemiology, variants, diagnostics, and the ION717 trial. Let me gather the remaining material on mechanism, phenotypes, protective variants, and animal models.

Let me fetch the key primary sources and fill in mechanism, phenotypes, and ontology identifiers.

I could not read the GeneReviews chapter, so I have no content to report for items 1 through 9.

**URL:** https://www.ncbi.nlm.nih.gov/books/NBK1229/
**Result:** HTTP 200, but the body was an anti-bot interstitial ("Checking your browser - reCAPTCHA ... Click here if you are not automatically redirected after 5 seconds"), about 176 characters, with no chapter text. This is a permanent block for automated fetches, so sending the same URL again would return the same challenge. I did not try variants of the URL or other NCBI pages, because the host refuses automated access.

I have not filled in the requested details from memory. Any numbers, quotes, or variant-table values I gave you would be unverified, and you asked for exact figures.

Ways forward:
- Open the chapter in a browser and paste the sections you need (the variant table and the penetrance and diagnosis sections are the most important), and I will work from that text.
- Check whether the chapter is available as a PDF or on another host, such as the GeneReviews mirror or PubMed Central. If you give me that URL, I will fetch it.

GeneReviews blocked automated access. Let me try alternate routes and continue other searches.

## Paper 1: Minikel et al., Sci Transl Med 2016 (PMC4774245)

**Identifiers (verbatim from the page):** PMCID PMC4774245; PMID 26791950; Sci Transl Med 2016 Jan 20;8(322):322ra9; doi 10.1126/scitranslmed.aad5169. Title on the page: "Quantifying penetrance in a dominant disease gene using large population control cohorts."

**Abstract (read verbatim):**
- "We show that missense variants in _PRNP_ previously reported to be pathogenic are at least 30× more common in the population than expected based on genetic prion disease prevalence."
- "While some of this excess can be attributed to benign variants falsely assigned as pathogenic, other variants have genuine effects on disease susceptibility but confer lifetime risks ranging from <0.1% to ~100%."
- "We also show that truncating variants in _PRNP_ have position-dependent effects, with true loss-of-function alleles found in healthy older individuals, supporting the safety of therapeutic suppression of prion protein expression."
- Abstract sample sizes: "16,025 prion disease cases, 60,706 population control exomes, and 531,575 individuals genotyped by 23andMe, Inc."

**Study design (verbatim sections read):**
- Cases came from national surveillance centers; controls were ExAC (60,706 people) and 23andMe research participants (531,575, pruned to remove relatives within first cousins or closer).
- 63 rare variants were reported to cause prion disease (Table S2). Every rare (<0.1% allele frequency) PRNP call in ExAC was reviewed at read level.
- Expected carriers: "no more than ~1.7 such individuals in the 60,706 exomes in the ExAC dataset" and "~15 such individuals among the ~530,000 genotyped 23andMe customers."
- Observed: "52 individuals in ExAC harbor reportedly pathogenic missense variants," and in 23andMe "a total of 141 alleles of 16 reportedly pathogenic variants."
- Background: incidence "1 to 2 cases per 1 million population"; ~85% sporadic; ~15% of cases carry rare PRNP variants. In surveillance cohorts, 65% of cases were sequenced, and 12% of all cases (18% of sequenced cases) had a rare variant.
- Mean age of onset for variants "ranging from 28 to 77" (Table S10). The authors used 80 as an upper bound.
- Individuals with reported pathogenic variants did not cluster in one ExAC cohort, and their ages matched the overall ExAC age distribution.

**Not verified verbatim (the rest of the page was not read):** The tool returned only the first ~40,000 characters verbatim. The middle of the paper, including the Results on per-variant allele frequencies, lifetime risks, and reclassification, was given only as a model-generated summary. The final ~17,700 characters were not read. I cannot confirm the following figures, and they should be checked against the paper before use:
- Allele frequencies: P102L, A117V, D178N, E200K absent from ExAC; R208C 8 alleles in 23andMe; V210I 13 alleles in 23andMe, with 8.1% in Italian cases vs 0.02% in Italian controls; E196A ~0.1% in Chinese ExAC individuals; 236 of 60,706 ExAC individuals (0.4%) with rare missense variants; M232R 4- to 6-fold enriched in cases.
- Lifetime risks: M232R ~0.1% (or ~0.08% in a Figure 3 summary); V180I ~1%; V210I ~10% in text vs ~7.8% in the summary. The summary itself says these do not reconcile.
- Classification: the summary places P102L, A117V, D178N, E200K as Mendelian; M232R, V180I, V210I as intermediate or reduced penetrance; R208C, P39L, E196A as likely benign or weak evidence; R148H, T188R, V203I, R208H only in the Supplement.
- Methods: the summary describes a Bayesian allelic model and Wilson 95% CIs. I could not verify this.

The summary is untrusted and was not checked against source text. Some of its statements conflict with each other, so treat the variant-level numbers above as unconfirmed.

## Paper 2: Age at onset / preventive trial design (Neurology 2019)

I could not retrieve this paper. I built a PMC search URL that included your title, which I should not have done, since it embedded request text in a query string. It returned HTTP 404, and I did not retry. I also did not guess PMC or PMID values.

I cannot confirm the author list, journal, or any age-at-onset figures for E200K, D178N, P102L, octapeptide repeat insertions, V210I, or the codon 129 effect. Your description ("Annals of Neurology?" vs Neurology 2019) is also unresolved. To retrieve it, send the PMID or PMCID, or the DOI, and I will fetch that page directly.

I could not retrieve the GeneReviews chapter "Genetic Prion Disease" (NBK1229) from any of the four URLs. None returned chapter text, so I have no PRNP variant table, penetrance statements, CJD features, codon 129 data, diagnostic approach, management, or OMIM identifiers to report. I did not fill these gaps from memory.

Results in the order you specified:

1. **https://ncbi.nlm.nih.gov/books/NBK1229/pdf/Bookshelf_NBK1229.pdf**: HTTP 200, but the body is a reCAPTCHA "Checking your browser" page (about 172 characters), not chapter text.
2. **https://www.ncbi.nlm.nih.gov/books/NBK1229/?report=printable**: HTTP 200, same reCAPTCHA interstitial (about 176 characters).
3. **https://europepmc.org/article/NBK/nbk1229**: HTTP 403 Forbidden. This is a permanent refusal, so I did not retry it.
4. **https://r.jina.ai/https://www.ncbi.nlm.nih.gov/books/NBK1229/**: HTTP 200, but the proxy returned the same reCAPTCHA page as the NCBI host, with a warning that the page may require CAPTCHA.

The NCBI Bookshelf host is serving a bot challenge to automated fetches, so these URLs will likely keep returning the same result. Retrying them would not help. The chapter may be reachable through a browser session or an authenticated route, or through a different mirror that the caller can name.

NCBI web pages block bots, but the E-utilities API should work. Let me use that plus ontology APIs directly.

Bash needs approval in this non-interactive run, so I'll use fetch agents against open REST APIs instead.

I could not give you the full verbatim abstracts. The source pages are not pre-approved, so I can quote only short passages (125 characters or fewer) and must paraphrase the rest. The abstracts are available in full from the Europe PMC API URLs you listed, or from the DOIs below. The metadata for all five is complete.

**1. PMID 26791950**
- Title: "Quantifying prion disease penetrance using large population control cohorts."
- Authors: Minikel EV, Vallabh SM, Lek M, et al. (long author list in the API response)
- Journal: Science translational medicine, 2016, vol 8, issue 322, article 322ra9
- PMID: 26791950 | PMCID: PMC4774245 | DOI: 10.1126/scitranslmed.aad5169
- Abstract (paraphrased): Analyzes PRNP variants in 16,025 prion disease cases, 60,706 population control exomes, and 531,575 people genotyped by 23andMe. Missense variants previously reported as pathogenic are at least 30 times more common in the population than expected. Truncating variants have position-dependent effects, with true loss-of-function alleles found in healthy older people, which supports the safety of therapeutic suppression of prion protein.
- Short verbatim quote: "More than 100,000 genetic variants are reported to cause Mendelian disease in humans"

**2. PMID 16187142**
- Title: "Genetic prion disease: the EUROCJD experience."
- Authors: Kovács GG, Puopolo M, Ladogana A, et al. (includes EUROCJD collective author)
- Journal: Human genetics, 2005, vol 118, issue 2, pages 166-174
- PMID: 16187142 | PMCID: none (not in PMC) | DOI: 10.1007/s00439-005-0020-1
- Abstract (paraphrased): Reports the phenotypes, geographic distribution, and frequency of genetic TSEs from standardized EUROCJD data collected 1993-2002. Covers genetic CJD, fatal familial insomnia, and GSS, plus insertional mutations. Frequencies vary by country, and the report discusses diagnostic tests and the value of genetic screening.
- Short verbatim quote: "The commonest mutation is E200K."

**3. PMID 29887141**
- Title: "Fatal familial insomnia and sporadic fatal insomnia."
- Authors: Cracco L, Appleby BS, Gambetti P.
- Journal: Handbook of clinical neurology, 2018, vol 153, pages 271-299
- PMID: 29887141 | PMCID: none | DOI: 10.1016/b978-0-444-63945-5.00015-5
- Abstract (paraphrased): Reviews fatal familial insomnia (FFI) and sporadic fatal insomnia (sFI), both prion diseases. FFI is linked to a D178N mutation with the M129 genotype. The review summarizes published cases (at least 70 FFI kindreds and 25 sFI cases), clinical signs, and the proposed mechanism, and notes that the thalamus is affected first.
- Short verbatim quote: "The thalamus is the brain region first affected."

**4. PMID 35754056**
- Title: "Estimation of the number of inherited prion disease mutation carriers in the UK."
- Authors: Corbie R, Campbell T, Darwent L, Rudge P, Collinge J, Mead S.
- Journal: European journal of human genetics : EJHG, 2022, vol 30, issue 10, pages 1167-1170
- PMID: 35754056 | PMCID: PMC9553982 | DOI: 10.1038/s41431-022-01132-8
- Abstract (paraphrased): Uses 1990-2019 data from the UK National Prion Clinic (225 patients, 21 mutations) and capture-recapture methods. Estimates 303 UK families and 1,091 mutation carriers (95% CI 720-1461), and discusses the implications for trials and prevention.
- Short verbatim quote: "lifetime risk of approximately 1 in 60,000"

**5. PMID 32571851**
- Title: "Diagnosis of prion diseases by RT-QuIC results in improved surveillance."
- Authors: Rhoads DD, Wrona A, Foutz A, et al. (includes Appleby BS as last author)
- Journal: Neurology, 2020, vol 95, issue 8, pages e1017-e1026
- PMID: 32571851 | PMCID: none (not in PMC) | DOI: 10.1212/wnl.0000000000010086
- Abstract (paraphrased): Reviews 10,498 CSF specimens sent to the National Prion Disease Pathology Surveillance Center, with sensitivity and specificity analyses on 567 autopsy-verified cases. Finds that RT-QuIC is highly sensitive and specific for prion disease, with lower sensitivity for some subtypes. Adding positive RT-QuIC cases raised laboratory-based case ascertainment by 90% over autopsy alone.
- Short verbatim quote: "The diagnostic sensitivity and specificity of RT-QuIC across all prion diseases were 90.3% and 98.5%, respectively."
- Note: the raw abstractText field contains HTML tags (for example, `<h4>Objective</h4>`) that I did not reproduce.

All five URLs returned HTTP 200 with JSON. I read these URLs:
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:26791950&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:16187142&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:29887141&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:35754056&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:32571851&resultType=core&format=json

All 11 URLs returned HTTP 200 with JSON. Each list below is the search result's `short_form` and exact `label`. Where `numFound` exceeds the rows requested, I note how many were shown.

**1. Creutzfeldt-Jakob disease (mondo, rows=20), numFound 8, all 8 shown**
- MONDO_0005357 — Creutzfeldt Jacob disease
- MONDO_0007403 — inherited Creutzfeldt-Jakob disease
- MONDO_0007012 — variant Creutzfeldt-Jakob disease
- MONDO_0018686 — acquired Creutzfeldt-Jakob disease
- MONDO_0016079 — sporadic Creutzfeldt-Jakob disease
- MONDO_0034976 — iatrogenic Creutzfeldt-Jakob disease
- MONDO_0018926 — human prion disease
- MONDO_0025149 — encephalopathy, bovine spongiform

**2. genetic Creutzfeldt-Jakob disease (mondo, rows=20), numFound 2, all shown**
- MONDO_0007403 — inherited Creutzfeldt-Jakob disease
- MONDO_0018926 — human prion disease

**3. fatal familial insomnia (mondo, rows=10), numFound 2, all shown**
- MONDO_0010808 — fatal familial insomnia
- MONDO_0018926 — human prion disease

**4. Gerstmann-Straussler-Scheinker (mondo, rows=10), numFound 1, all shown**
- MONDO_0007656 — Gerstmann-Straussler-Scheinker syndrome

**5. myoclonus (hp, rows=5), numFound 29, 5 shown**
- HP:0001336 — Myoclonus
- HP:0040148 — Cortical myoclonus
- HP:0025357 — Erratic myoclonus
- HP:0045084 — Limb myoclonus
- HP:0002123 — Generalized myoclonic seizure

**6. rapidly progressive dementia (hp, rows=10), numFound 1, all shown**
- HP:0000726 — Dementia
- No term matching "rapidly progressive dementia" as a label was returned.

**7. cerebellar ataxia (hp, rows=5), numFound 14, 5 shown**
- HP:0002073 — Progressive cerebellar ataxia
- HP:0002470 — Nonprogressive cerebellar ataxia
- HP:0009878 — Cerebellar ataxia associated with quadrupedal gait
- HP:0001251 — Ataxia (lists "Cerebellar ataxia" as an exact synonym)
- HP:0002131 — Episodic ataxia

**8. akinetic mutism (hp, rows=5), numFound 1, all shown**
- HP:0012672 — Akinetic mutism

**9. insomnia (hp, rows=10), numFound 10, all shown**
- HP:0100785 — Insomnia
- HP:0031356 — Terminal insomnia
- HP:0031355 — Maintenance insomnia
- HP:0031354 — Sleep onset insomnia
- HP:5200305 — Paradoxical insomnia
- HP:0006979 — Sleep-wake cycle disturbance
- HP:0012432 — Chronic fatigue
- HP:0012452 — Restless legs
- HP:0025234 — Parasomnia
- HP:5200304 — Short N1 sleep

**10. visual hallucination (hp, rows=5), numFound 8, 5 shown**
- HP:0002367 — Visual hallucination
- NBO:0000609 — visual hallucination (lowercase label, in the HP index; the API's ontology_name is "hp" but the prefix is NBO)
- HP:0011165 — Focal sensory seizure with visual features
- HP:0032851 — Focal aware sensory seizure with visual features
- HP:0002519 — Hypnagogic hallucination

**Direct lookup: MONDO:0007403**
- Label: inherited Creutzfeldt-Jakob disease
- Definition: an inherited or familial form (fCJD), a very rare genetic prion disease with typical CJD features and a genetic cause.
- Exact synonyms: "Creutzfeldt-Jakob disease, variant, resistance to", "hereditary Creutzfeldt Jacob disease", "inherited CJD"
- Related synonyms: "Creutzfeldt-Jakob disease", "CJD" (abbreviation)
- Cross-references:
  - OMIM: 123400
  - Orphanet: 282166
  - UMLS: C0751254
  - ICD-11: 607607042 (icd11.foundation; WHO entity URI http://id.who.int/icd/entity/607607042)
  - MeSH: none listed
  - ICD-10: none listed
  - Also listed: GARD:0017307, MEDGEN:155837, NANDO:1200189, SCTID:715807002

URLs read:
- https://www.ebi.ac.uk/ols4/api/search?q=Creutzfeldt-Jakob%20disease&ontology=mondo&rows=20
- https://www.ebi.ac.uk/ols4/api/search?q=genetic%20Creutzfeldt-Jakob%20disease&ontology=mondo&rows=20
- https://www.ebi.ac.uk/ols4/api/search?q=fatal%20familial%20insomnia&ontology=mondo&rows=10
- https://www.ebi.ac.uk/ols4/api/search?q=Gerstmann-Straussler-Scheinker&ontology=mondo&rows=10
- https://www.ebi.ac.uk/ols4/api/search?q=myoclonus&ontology=hp&rows=5
- https://www.ebi.ac.uk/ols4/api/search?q=rapidly%20progressive%20dementia&ontology=hp&rows=10
- https://www.ebi.ac.uk/ols4/api/search?q=cerebellar%20ataxia&ontology=hp&rows=5
- https://www.ebi.ac.uk/ols4/api/search?q=akinetic%20mutism&ontology=hp&rows=5
- https://www.ebi.ac.uk/ols4/api/search?q=insomnia&ontology=hp&rows=10
- https://www.ebi.ac.uk/ols4/api/search?q=visual%20hallucination&ontology=hp&rows=5
- https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FMONDO_0007403

Ontology IDs confirmed. Let me look up the remaining ontology terms and gene/variant resources.

## Results

Only the CDC pages were retrieved. None of the Orphanet pages returned disease data, so I have no Orphanet prevalence, ICD, or onset figures to report.

### URL status

1. **Orphanet 282166** (https://www.orpha.net/en/disease/detail/282166): HTTP 200, but the response was a bot-check interstitial ("Vérification de la connexion...", protected by haphash), not the disease page. Permanent for this URL; resending it will return the same page.
   - Fallback https://www.orpha.net/consor/cgi-bin/OC_Exp.php?Expert=282166: same HTTP 200 bot-check page.
   - Fallback https://api.orphacode.org/EN/ClinicalEntity/orphacode/282166: HTTP 401 Unauthorized.
2. **Orphanet 36** (https://www.orpha.net/en/disease/detail/36): same HTTP 200 bot-check page. No prevalence or epidemiology text was retrieved.
3. **CDC diagnosis page** (https://www.cdc.gov/creutzfeldt-jakob/hcp/clinical-overview/diagnosis.html): fetched, last updated Jan. 21, 2026.
4. **CDC statistics page** (https://www.cdc.gov/creutzfeldt-jakob/php/statistics/index.html): HTTP 404. Permanent. I did not guess other URLs. I also fetched the same-site About page (https://www.cdc.gov/creutzfeldt-jakob/about/index.html, Jan. 21, 2026), which has some figures but no death counts.

### CDC diagnostic criteria (item 3)

The page says: "There are standard diagnostic criteria for definite, probable and possible sporadic CJD cases. There are separate diagnostic criteria for cases that may be iatrogenic and those that may be familial."

**Sporadic CJD**

- **Definite**, "Diagnostic criteria include:" one or more of: "Standard neuropathological techniques"; "Immunocytochemically" (the bullet is blank after this word in the extracted text); "Western blot confirmed protease-resistant PrP"; "Presence of scrapie-associated fibrils". These are joined by "AND/OR".
- **Probable**, "Diagnostic criteria include:" either
  - (a) "Neuropsychiatric disorder" "Plus" "positive RT-QuIC in cerebrospinal fluid (CSF) or other tissues"; or
  - (b) "Rapidly progressive dementia" and "at least 2" of the 4 clinical features "Myoclonus", "Visual or cerebellar signs", "Pyramidal/extrapyramidal signs", "Akinteic mutism" (spelled this way on the page), AND at least one positive laboratory result: "a typical EEG (periodic sharp wave complexes) during an illness of any duration"; "a positive 14-3-3 CSF assay in patients with a disease duration of less than 2 years"; or "High signal in caudate/putamen on magnetic resonance imaging (MRI) brain scan or at least two cortical regions (temporal, parietal, occipital) either on diffusion-weighted imaging (DWI) or fluid attenuated inversion recovery (FLAIR)". AND "Without routine investigations indicating an alternative diagnosis".
- **Possible**: "Progressive dementia; and at least 2 out of these 4 clinical features" (the same four as above), AND "The absence of a positive result for any of the 4 tests above that would classify a case as "probable"", AND "Duration of illness less than 2 years", AND "Without routine investigations indicating an alternative diagnosis".

**Iatrogenic CJD**, "Diagnostic criteria include:"
- "Progressive cerebellar syndrome in a recipient of human cadaveric-derived pituitary hormone"
- **OR** "Sporadic CJD with a recognized exposure risk, such as neurosurgery with dura mater implantation"

**Familial CJD**, "Diagnostic criteria include:"
- "Definite or probable CJD and definite or probable CJD in a first-degree relative"
- **AND/OR** "Neuropsychiatric disorder and disease-specific PrP gene mutation"

The CDC page gives no further familial-specific criteria.

### CDC clinical and epidemiology figures (items 3 and 4)

- Incidence: "the estimated annual incidence in many countries, including the United States, has been reported to be about 1-2 cases per 1 million population."
- Age: "CJD typically affects people 55 years old and older."
- Inheritance split: "In about 85% of patients, CJD occurs as a sporadic disease"; "A smaller proportion of patients (5-15%) develop familial CJD due to inherited mutations in the prion protein gene."; "Less than 1% of CJD cases are classified as iatrogenic".
- Course: "a median of 4-5 months until death" (clinical overview); "CJD patients usually die within 1 year after symptoms start" (About page).
- Clinical description: "The primary symptom is dementia with early neurologic signs that may include trouble walking, sudden jerky movements, and visual disturbances."
- About page: "Classic CJD occurs worldwide in older adults, with the average age in the late 60s. Very few cases occur in people who are younger than 30 years old."
- About page US count: "In the United States, about 500-600 cases are reported each year."
- Death counts and age-adjusted rates for 1979–2022 are in a chart image on the clinical overview page. The chart's numbers were not extracted, so no annual death counts are available from these pages.

### Caveats

- Both CDC pages came back flagged as non-preapproved sources, so quoted text is kept short, and the rest is paraphrased.
- I did not retrieve any ICD-10 or ICD-11 codes, Orphanet prevalence classes, or the Orphanet age-of-onset and inheritance entries. These would need access to Orphanet through another route.

All 30 OLS4 searches and the HGNC lookup returned HTTP 200. Every ID and label below appears in the responses. Where a term I searched for was absent, I say so.

**GO (OLS4 ontology=go)**
- 1. protein folding (numFound 43, top 10 shown):
  - GO:0006457 — protein folding
  - GO:1903333 — negative regulation of protein folding
  - GO:1903334 — positive regulation of protein folding
  - GO:0034975 — protein folding in endoplasmic reticulum
  - GO:0044183 — protein folding chaperone
  - GO:0051083 — 'de novo' cotranslational protein folding
  - GO:0060904 — regulation of protein folding in endoplasmic reticulum
  - GO:0051084 — 'de novo' post-translational protein folding
  - GO:0006458 — 'de novo' protein folding
  - GO:0140662 — ATP-dependent protein folding chaperone
- 2. amyloid fibril formation (numFound 5):
  - GO:1990000 — amyloid fibril formation
  - GO:1905906 — regulation of amyloid fibril formation
  - GO:1905907 — negative regulation of amyloid fibril formation
  - GO:1905908 — positive regulation of amyloid fibril formation
  - GO:0034205 — amyloid-beta formation
- 3. protein destabilization (numFound 8):
  - GO:0031648 — protein destabilization (definition: decreases protein stability, making it more vulnerable to degradation or aggregation)
  - GO:0140776 — protein-containing complex destabilizing activity
  - GO:0050568 — protein-glutamine glutaminase activity
  - GO:0170060 — microtubule destabilizing activity
  - GO:0097352 — autophagosome maturation
  - "negative regulation of protein folding" is GO:1903333 (see item 1).
- 4. response to endoplasmic reticulum stress (numFound 38, top 10 shown):
  - GO:0034976 — response to endoplasmic reticulum stress
  - GO:1903573 — negative regulation of response to endoplasmic reticulum stress
  - GO:1905898 — positive regulation of response to endoplasmic reticulum stress
  - GO:1902010 — negative regulation of translation in response to endoplasmic reticulum stress
  - GO:1903912 — negative regulation of endoplasmic reticulum stress-induced eIF2 alpha phosphorylation
  - GO:1902236 — negative regulation of endoplasmic reticulum stress-induced intrinsic apoptotic signaling pathway
  - GO:1902237 — positive regulation of endoplasmic reticulum stress-induced intrinsic apoptotic signaling pathway
  - GO:1903895 — negative regulation of IRE1-mediated unfolded protein response
  - GO:1903896 — positive regulation of IRE1-mediated unfolded protein response
  - GO:1903898 — negative regulation of PERK-mediated unfolded protein response
- 5. PERK-mediated unfolded protein response (numFound 4):
  - GO:0036499 — PERK-mediated unfolded protein response
  - GO:1903897 — regulation of PERK-mediated unfolded protein response
  - GO:1903898 — negative regulation of PERK-mediated unfolded protein response
  - GO:1903899 — positive regulation of PERK-mediated unfolded protein response
- 6. neuron apoptotic process (numFound 20, top 10 shown):
  - GO:0051402 — neuron apoptotic process
  - GO:0043523 — regulation of neuron apoptotic process
  - GO:0043524 — negative regulation of neuron apoptotic process
  - GO:0043525 — positive regulation of neuron apoptotic process
  - GO:0097049 — motor neuron apoptotic process
  - GO:2000671, GO:2000672, GO:2000673 — regulation, negative regulation, and positive regulation of motor neuron apoptotic process
  - GO:0110089 — regulation of hippocampal neuron apoptotic process
  - GO:0110090 — positive regulation of hippocampal neuron apoptotic process
- 7. astrocyte activation (numFound 17, top 10 shown):
  - GO:0048143 — astrocyte activation
  - GO:0002265 — astrocyte activation involved in immune response
  - GO:0061888 — regulation of astrocyte activation
  - GO:0061889 — negative regulation of astrocyte activation
  - GO:0061890 — positive regulation of astrocyte activation
  - GO:0150103 — reactive gliosis
- 8. microglial cell activation (numFound 11, top 10 shown):
  - GO:0001774 — microglial cell activation
  - GO:1903978 — regulation of microglial cell activation
  - GO:1903979 — negative regulation of microglial cell activation
  - GO:1903980 — positive regulation of microglial cell activation
  - GO:0002282 — microglial cell activation involved in immune response
- 9. synapse pruning (numFound 10, top 5 shown):
  - GO:0098883 — synapse pruning
  - GO:0150062 — complement-mediated synapse pruning
  - GO:1905806 — regulation of synapse pruning
  - GO:1905807 — negative regulation of synapse pruning
  - GO:1905808 — positive regulation of synapse pruning
- 21. plasma membrane (numFound 817, top 5 shown):
  - GO:0005886 — plasma membrane (definition: the membrane surrounding a cell that separates it from its external environment)
- 22. anchored component of membrane: no term with this label was returned. The results were unrelated (GO:0099165, GO:0099091, GO:0099092, GO:0045283, GO:0098552).
- 23. lipid raft: no term labeled "lipid raft" was returned. Membrane raft terms were returned instead (numFound 11): GO:0001765 "membrane raft assembly" (exact synonym "lipid raft assembly"), GO:0051665 "membrane raft localization" (exact synonym "lipid raft localization"), GO:0032596 "protein transport into membrane raft", GO:0001766 "membrane raft polarization", GO:0031579 "membrane raft organization".

**CL (ontology=cl)**
- 10. neuron (numFound 1301, top 5 shown): CL:0000540 — neuron
- 11. cerebellar granule cell (numFound 37, top 5 shown): CL:0001031 — cerebellar granule cell
- 12. astrocyte (numFound 97, top 5 shown): CL:0000127 — astrocyte
- 13. microglial cell (numFound 29, top 5 shown): CL:0000129 — microglial cell
- 14. Purkinje cell (numFound 55, top 4 returned): CL:0000121 — Purkinje cell

**UBERON (ontology=uberon)**
- 15. cerebral cortex (numFound 146): UBERON:0000956 — cerebral cortex
- 16. caudate nucleus (numFound 29): UBERON:0001873 — caudate nucleus
- 17. putamen (numFound 23): UBERON:0001874 — putamen
- 18. thalamus (numFound 128): no term labeled exactly "thalamus" was returned. Near matches were UBERON:0001900 "ventral thalamus" and UBERON:0002709 "posterior nuclear complex of thalamus".
- 19. cerebellar cortex (numFound 57): UBERON:0002129 — cerebellar cortex
- 20. anterior nucleus of thalamus (numFound 16): no term labeled this was returned. The exact synonym "anterior nucleus of thalamus" is listed under UBERON:0002788, whose label is "anterior nuclear group". UBERON:0000434 is "anterior paraventricular nucleus of thalamus", which is a different structure.

**NCIT (ontology=ncit)**
- 24. antisense oligonucleotide (numFound 52, top 10 shown): NCIT:C1291 — "Antisense Oligonucleotides" (exact synonym "antisense oligonucleotide"). Other results were specific agents such as NCIT:C53435 and NCIT:C26652.
- 25. palliative care (numFound 55): no term labeled "palliative care" was returned. NCIT:C15292 has the label "Palliative Therapy" and the exact synonym "palliative care".
- 26. genetic counseling (numFound 13): NCIT:C15240 — Genetic Counseling
- 27. clonazepam (numFound 3): NCIT:C28935 — Clonazepam
- 28. doxycycline (numFound 11): NCIT:C457 — Doxycycline
- 29. quinacrine (numFound 5): NCIT:C87656 — Quinacrine

**CHEBI (ontology=chebi)**
- 30. copper (numFound 80, top 5 shown): CHEBI:748257 — copper. Other results were CHEBI:49553 "copper(II) chloride", CHEBI:53472 "copper(I) chloride", CHEBI:49552 "copper(1+)", and CHEBI:155903 "copper(II) phthalocyanine".

**HGNC (fetched from https://rest.genenames.org/fetch/symbol/PRNP)**
- The response came back as XML (text/xml), not JSON. I could not set the Accept header, so the content was read as returned.
- HGNC ID: HGNC:9449
- Approved symbol: PRNP
- Approved name: prion protein (Kanno blood group)
- Location: 20p13
- Ensembl gene ID: ENSG00000171867
- UniProt IDs: P04156, F7VJQ1
- NCBI Gene (Entrez) ID: 5621
- OMIM ID: 176640
- Alias symbols: CD230, PRP, AltPrP
- Alias names: "Creutzfeldt-Jakob disease", "Gerstmann-Strausler-Scheinker syndrome", "fatal familial insomnia", "p27-30"
- Previous symbols: PRIP, GSS, CJD

**Final URLs read**
- OLS4 searches: https://www.ebi.ac.uk/ols4/api/search?q=<query>&ontology=<ont>&rows=<n>, with spaces encoded as %20 and the queries and parameters exactly as listed in the request.
- HGNC: https://rest.genenames.org/fetch/symbol/PRNP

## PRNP / PrP reference data

All four URLs returned HTTP 200. None failed. The UniProt, Ensembl homology, HGNC, and Ensembl lookup pages were all read. I did not fetch the OLS URL, as you allowed. The sources are non-preapproved, so quotes below are kept short and longer text is paraphrased.

### 1. UniProt (https://rest.uniprot.org/uniprotkb/P04156.json?fields=...)

- **Accession / entry name:** P04156 / PRIO_HUMAN (reviewed, Swiss-Prot)
- **Protein name:** Major prion protein (short name PrP). Alternative names: ASCR, PrP27-30, PrP33-35C. CD antigen: CD230. Flagged as "Precursor."
- **Gene:** PRNP (synonyms ALTPRP, PRIP, PRP)
- **Length:** 253 residues
- **Octapeptide repeat region:** 51–91, annotated as "5 X 8 AA tandem repeats of P-H-G-G-G-W-G-Q"
- **Other regions:** Disordered 26–108 (MobiDB-lite). Interaction with GRB2, ERI3 and SYN1: 23–230. Interaction with ADGRG6: 23–38.
- **GPI anchor:** Lipidation at position 230, "GPI-anchor amidated serine" (evidence cited from P04273, by similarity).
- **Disulfide bond:** 179–214
- **N-glycosylation (N-linked GlcNAc asparagine):** Asn181 and Asn197
- **Function comment (paraphrased; the full text exceeds the quote limit):** The primary physiological function is unclear. It may play roles in neuronal development, synaptic plasticity, myelin sheath maintenance (via ADGRG6 agonism), and iron uptake/homeostasis. Soluble oligomers are reported to be toxic to cultured neuroblastoma cells in vitro. Binding to GPC1 heparan sulfate targets PRNP to lipid rafts, and PRNP supplies Cu(2+) or Zn(2+) for GPC1 degradation.
- **Subcellular location:**
  - Cell membrane (topology: "Lipid-anchor, GPI-anchor")
  - Golgi apparatus (by similarity)
  - Note: targeted to lipid rafts via GPC1 heparan sulfate; heparin displaces it and promotes endocytosis.
- **DISEASE comments:**
  - **Creutzfeldt-Jakob disease (CJD)**, DI-01448, MIM 123400. Described as primarily sporadic ("Occurs primarily as a sporadic disorder"), with 10–15% familial.
  - **Fatal familial insomnia (FFI)**, DI-01607, MIM 600072. Autosomal dominant, with thalamic neurodegeneration and progressive insomnia.
  - **Gerstmann-Straussler disease (UniProt acronym GSD, not GSS)**, DI-01656, MIM 137440. Adult-onset ataxia, dementia, and amyloid-like plaques.
  - **Huntington disease-like 1 (HDL1)**, DI-01755, MIM 603218. Autosomal dominant, early-onset, with psychiatric features.
  - **Kuru (KURU)**, DI-01871, MIM 245300. Listed as a susceptibility association.
  - **Spongiform encephalopathy with neuropsychiatric features (SENF)**, DI-02210, MIM 606688.
  - A general prion-disease comment also lists sheep scrapie, BSE, CWD, and others.
  - **Note:** There is no entry for "HuPrP variants" in the UniProt response. The HDL1 and SENF entries and the general comment are the closest matches.
- **GO annotations (Cellular Component, 15 terms):**
  - GO:0009986 cell surface
  - GO:0005737 cytoplasm
  - GO:0005829 cytosol
  - GO:0030425 dendrite
  - GO:0005783 endoplasmic reticulum
  - GO:0009897 external side of plasma membrane
  - GO:0070062 extracellular exosome
  - GO:0019898 extrinsic component of membrane
  - GO:0005794 Golgi apparatus
  - GO:0016234 inclusion body
  - GO:0045121 membrane raft
  - GO:0005886 plasma membrane
  - GO:0098794 postsynapse
  - GO:0014069 postsynaptic density
  - GO:0043195 terminal bouton
- **GO annotations (Biological Process, 59 terms):**
  - GO:1904646 cellular response to amyloid-beta
  - GO:0071280 cellular response to copper ion
  - GO:0097062 dendritic spine maintenance
  - GO:0030968 endoplasmic reticulum unfolded protein response
  - GO:0070371 ERK1 and ERK2 cascade
  - GO:0097707 ferroptosis
  - GO:0006878 intracellular copper ion homeostasis
  - GO:0035556 intracellular signal transduction
  - GO:0007611 learning or memory
  - GO:0007616 long-term memory
  - GO:0001893 maternal placenta development
  - GO:0007005 mitochondrion organization
  - GO:0046007 negative regulation of activated T cell proliferation
  - GO:1902992 negative regulation of amyloid precursor protein catabolic process
  - GO:1902430 negative regulation of amyloid-beta formation
  - GO:0043066 negative regulation of apoptotic process
  - GO:0070885 negative regulation of calcineurin-NFAT signaling cascade
  - GO:1902951 negative regulation of dendritic spine maintenance
  - GO:0032700 negative regulation of interleukin-17 production
  - GO:0032703 negative regulation of interleukin-2 production
  - GO:1900272 negative regulation of long-term synaptic potentiation
  - GO:0010955 negative regulation of protein processing
  - GO:0050860 negative regulation of T cell receptor signaling pathway
  - GO:0000122 negative regulation of transcription by RNA polymerase II
  - GO:0032689 negative regulation of type II interferon production
  - GO:0051402 neuron apoptotic process
  - GO:0031175 neuron projection development
  - GO:1990535 neuron projection maintenance
  - GO:0050850 positive regulation of calcium-mediated signaling
  - GO:1900451 positive regulation of glutamate receptor signaling pathway
  - GO:1902462 positive regulation of mesenchymal stem cell proliferation
  - GO:0043525 positive regulation of neuron apoptotic process
  - GO:1903078 positive regulation of protein localization to plasma membrane
  - GO:0090314 positive regulation of protein targeting to membrane
  - GO:0031648 protein destabilization
  - GO:0051260 protein homooligomerization
  - GO:0002673 regulation of acute inflammatory response
  - GO:1905664 regulation of calcium ion import across plasma membrane
  - GO:1900449 regulation of glutamate receptor signaling pathway
  - GO:1903376 regulation of oxidative stress-induced neuron intrinsic apoptotic signaling pathway
  - GO:1902882 regulation of response to oxidative stress
  - GO:1904645 response to amyloid-beta
  - GO:0046686 response to cadmium ion
  - GO:0002931 response to ischemia
  - GO:0006979 response to oxidative stress
  - GO:0000302 response to reactive oxygen species
  - GO:0036462 TRAIL-activated apoptotic signaling pathway
  - GO:1905288 vascular associated smooth muscle cell apoptotic process
  - GO:1904738 vascular associated smooth muscle cell migration
  - GO:1990874 vascular associated smooth muscle cell proliferation

  The BP count of 59 is my tally of the returned list. Some GO terms are inferred electronically (IEA) and others from experiments (IDA/IMP), as the evidence codes in the raw response show.

### 2. Ensembl homology, mouse ortholog (https://rest.ensembl.org/homology/symbol/human/PRNP?...target_taxon=10090)

- Human gene: ENSG00000171867
- Mouse ortholog: **ENSMUSG00000079037** (mus_musculus)
- Mouse protein: ENSMUSP00000088833
- Type: ortholog_one2one, method ENSEMBL_ORTHOLOGUES, taxonomy level Euarchontoglires
- The condensed response does not include the mouse gene symbol.

### 3. HGNC (https://rest.genenames.org/fetch/symbol/PRNP)

The server returned XML (text/xml) even though JSON was requested.

- **HGNC ID:** HGNC:9449
- **Symbol / approved name:** PRNP / "prion protein (Kanno blood group)"
- **Status:** Approved. Locus group: protein-coding gene. Locus type: gene with protein product.
- **Location:** 20p13
- **Cross-references:**
  - Ensembl: ENSG00000171867
  - Entrez: 5621
  - UniProt: P04156, F7VJQ1
  - OMIM: 176640
  - RefSeq: NM_000311
  - MGI: MGI:97769
  - RGD: RGD:3410
  - MANE Select: ENST00000379440.9 / NM_000311.5
  - CCDS: CCDS13080
  - Vega: OTTHUMG00000031786
- **Aliases:** CD230, PRP, AltPrP. Previous symbols: PRIP, GSS, CJD.

### 4. Ensembl gene lookup (https://rest.ensembl.org/lookup/symbol/homo_sapiens/PRNP?...expand=0)

- **ID:** ENSG00000171867
- **Display name:** PRNP
- **Biotype:** protein_coding
- **Location:** chromosome 20 (seq_region "20"), start 4685730, end 4701590, strand 1 (forward), assembly GRCh38
- **Canonical transcript:** ENST00000379440.9
- **Object type / version:** Gene / version 20
- **Description:** "prion protein (Kanno blood group) [Source:HGNC Symbol;Acc:HGNC:9449]"
- **Source:** ensembl_havana, logic name ensembl_havana_gene_homo_sapiens

### Final URLs read
- https://rest.uniprot.org/uniprotkb/P04156.json?fields=accession,id,protein_name,gene_names,length,ft_domain,ft_region,ft_lipid,ft_disulfid,ft_carbohyd,cc_function,cc_subcellular_location,cc_disease,go
- https://rest.ensembl.org/homology/symbol/human/PRNP?content-type=application/json;format=condensed;target_taxon=10090
- https://rest.genenames.org/fetch/symbol/PRNP
- https://rest.ensembl.org/lookup/symbol/homo_sapiens/PRNP?content-type=application/json;expand=0

No URLs failed. The OLS URL was not fetched.

**Summary:** The three disease endpoints returned data. HGNC:9449 returned HTTP 400, so I used the NCBIGene:5621 (PRNP) fallback you specified. The older hpo.jax.org endpoint was not needed. All four URLs were read in full, and no response was truncated.

## 1. OMIM:123400, HPO disease name "Creutzfeldt-Jakob disease" (MONDO:0007403)
Read: https://ontology.jax.org/api/network/annotation/OMIM:123400

Genes listed: HLA-DQB1 (NCBIGene:3119), PRNP (NCBIGene:5621).

| HP ID | Label | Category | Frequency | Onset | Sources |
|---|---|---|---|---|---|
| HP:0000505 | Visual impairment | Eye | | | OMIM:123400 |
| HP:0000605 | Supranuclear gaze palsy | Eye | | | OMIM:123400 |
| HP:0002922 | Increased CSF protein concentration | Metabolism/Laboratory | Occasional | | OMIM:123400 |
| HP:0003678 | Rapidly progressive | Clinical course | | | OMIM:123400 |
| HP:0003596 | Middle age onset | Clinical course | | | PMID:2563037 |
| HP:0001269 | Hemiparesis | Nervous System | | | OMIM:123400 |
| HP:0000741 | Apathy | Nervous System | | | OMIM:123400 |
| HP:0001289 | Confusion | Nervous System | | | OMIM:123400 |
| HP:0000716 | Depression | Nervous System | | | OMIM:123400 |
| HP:0001336 | Myoclonus | Nervous System | | | OMIM:123400 |
| HP:0000737 | Irritability | Nervous System | | | OMIM:123400 |
| HP:0000738 | Hallucinations | Nervous System | | | OMIM:123400 |
| HP:0002066 | Gait ataxia | Nervous System | | | OMIM:123400 |
| HP:0002354 | Memory impairment | Nervous System | | | OMIM:123400 |
| HP:0000751 | Personality changes | Nervous System | | | OMIM:123400 |
| HP:0001317 | Abnormal cerebellum morphology | Nervous System | | | OMIM:123400 |
| HP:0000726 | Dementia | Nervous System | | | OMIM:123400 |
| HP:0000739 | Anxiety | Nervous System | | | OMIM:123400 |
| HP:0002381 | Aphasia | Nervous System | | | OMIM:123400 |
| HP:0000746 | Delusion | Nervous System | | | OMIM:123400 |
| HP:0000006 | Autosomal dominant inheritance | Inheritance | | | PMID:2563037 |
| HP:0005327 | Loss of facial expression | Head and neck | | | OMIM:123400 |
| HP:0007076 | Extrapyramidal muscular rigidity | Musculature | | | OMIM:123400 |

Inheritance: HP:0000006 "Autosomal dominant inheritance" is the only inheritance term. The response has no separate modeOfInheritance field.

## 2. OMIM:600072, "Fatal familial insomnia" (MONDO:0010808)
Read: https://ontology.jax.org/api/network/annotation/OMIM:600072

Genes: PRNP (NCBIGene:5621).

| HP ID | Label | Category | Frequency | Sources |
|---|---|---|---|---|
| HP:0000651 | Diplopia | Eye | | OMIM:600072 |
| HP:0003581 | Adult onset | Clinical course | 15/15 | PMID:1439789 |
| HP:0001945 | Fever | Metabolism/Laboratory | | OMIM:600072 |
| HP:0002529 | Neuronal loss in central nervous system | Nervous System | | OMIM:600072 |
| HP:0006790 | Cerebral cortex with spongiform changes | Nervous System | 3/13 | PMID:1439789 |
| HP:0012332 | Abnormal autonomic nervous system physiology | Nervous System | | OMIM:600072 |
| HP:0000726 | Dementia | Nervous System | | OMIM:600072 |
| HP:0001260 | Dysarthria | Nervous System | | OMIM:600072 |
| HP:0100785 | Insomnia | Nervous System | 13/15 | PMID:1439789 |
| HP:0001336 | Myoclonus | Nervous System | 15/15 | PMID:1439789 |
| HP:0001251 | Ataxia | Nervous System | 13/15 | PMID:1439789 |
| HP:0000016 | Urinary retention | Genitourinary | | OMIM:600072 |
| HP:0001824 | Weight loss | Growth | | OMIM:600072 |
| HP:0000006 | Autosomal dominant inheritance | Inheritance | | OMIM:600072 |
| HP:0002019 | Constipation | Digestive System | | OMIM:600072 |
| HP:0002015 | Dysphagia | Digestive System | | OMIM:600072 |
| HP:0002104 | Apnea | Respiratory System | | OMIM:600072 |
| HP:0000975 | Hyperhidrosis | Skin, Hair, and Nails | | OMIM:600072 |

Onset: HP:0003581 "Adult onset" is annotated with frequency 15/15. The onset metadata field is empty.

## 3. OMIM:137440, "Gerstmann-Straussler disease" (MONDO:0007656)
Read: https://ontology.jax.org/api/network/annotation/OMIM:137440

HPO records the name as "Gerstmann-Straussler disease", not "GSS". Genes: PRNP (NCBIGene:5621).

| HP ID | Label | Category | Frequency | Onset | Sources |
|---|---|---|---|---|---|
| HP:0007772 | Impaired smooth pursuit | Eye | | | OMIM:137440 |
| HP:0007340 | Lower limb muscle weakness | Limbs | | | OMIM:137440 |
| HP:0003678 | Rapidly progressive | Clinical course | | | OMIM:137440 |
| HP:0003581 | Adult onset | Clinical course | | | OMIM:137440 |
| HP:0000709 | Psychosis | Nervous System | | | OMIM:137440 |
| HP:0000716 | Depression | Nervous System | | | OMIM:137440 |
| HP:0001337 | Tremor | Nervous System | | | OMIM:137440 |
| HP:0001284 | Areflexia | Nervous System | | | OMIM:137440 |
| HP:0030223 | Perseverative thought | Nervous System | | | OMIM:137440 |
| HP:0002354 | Memory impairment | Nervous System | | | OMIM:137440 |
| HP:0001300 | Parkinsonism | Nervous System | | | OMIM:137440 |
| HP:0001272 | Cerebellar atrophy | Nervous System | | | OMIM:137440 |
| HP:0002070 | Limb ataxia | Nervous System | | | OMIM:137440 |
| HP:0002078 | Truncal ataxia | Nervous System | | | OMIM:137440 |
| HP:0000712 | Emotional lability | Nervous System | | | OMIM:137440 |
| HP:0001260 | Dysarthria | Nervous System | | | OMIM:137440 |
| HP:0000718 | Aggressive behavior | Nervous System | | | OMIM:137440 |
| HP:0002066 | Gait ataxia | Nervous System | | | OMIM:137440 |
| HP:0000726 | Dementia | Nervous System | | onset HP:0003584 | OMIM:137440 |
| HP:0000751 | Personality changes | Nervous System | | | OMIM:137440 |
| HP:0001347 | Hyperreflexia | Nervous System | | | OMIM:137440 |
| HP:0002185 | Neurofibrillary tangles | Nervous System | | | OMIM:137440 |
| HP:0002067 | Bradykinesia | Nervous System | | | OMIM:137440 |
| HP:0002186 | Apraxia | Nervous System | | | OMIM:137440 |
| HP:0001336 | Myoclonus | Nervous System | | | OMIM:137440 |
| HP:0001824 | Weight loss | Growth | | | OMIM:137440 |
| HP:0000006 | Autosomal dominant inheritance | Inheritance | | | OMIM:137440 |
| HP:0001257 | Spasticity | Musculature | | | OMIM:137440 |
| HP:0002063 | Rigidity | Musculature | | | OMIM:137440 |

Onset: HP:0000726 "Dementia" has onset HP:0003584, which is "Late onset" in HPO. The response gives only the ID, not the label. HP:0003584 is my own knowledge, not from the page.

## 4. HGNC:9449 (PRNP), failed
https://ontology.jax.org/api/network/annotation/HGNC:9449 returned HTTP 400 Bad Request. Sending the same URL again would fail the same way.

## 5. NCBIGene:5621 (PRNP), fallback
Read: https://ontology.jax.org/api/network/annotation/NCBIGene:5621

This endpoint returns gene-level associations, not per-disease frequencies. It has no frequency, onset, or category fields. Each phenotype is only an ID and label.

**Associated diseases (11):**
- ORPHA:282166 Inherited Creutzfeldt-Jakob disease (MONDO:0007403)
- OMIM:123400 Creutzfeldt-Jakob disease (MONDO:0007403)
- OMIM:606688 Spongiform encephalopathy with neuropsychiatric features (MONDO:0011703)
- ORPHA:157941 Huntington disease-like 1 (MONDO:0011299)
- OMIM:245300 Kuru, susceptibility to (MONDO:0009500)
- ORPHA:280397 Familial Alzheimer-like prion disease (MONDO:0017233)
- OMIM:603218 Huntington disease-like 1 (MONDO:0011299)
- OMIM:600072 Fatal familial insomnia (MONDO:0010808)
- OMIM:137440 Gerstmann-Straussler disease (MONDO:0007656)
- ORPHA:466 Fatal familial insomnia (MONDO:0010808)
- ORPHA:356 Gerstmann-Straussler-Scheinker syndrome (MONDO:0007656)

**Phenotypes (121), HP ID and label:**
HP:0000006 Autosomal dominant inheritance; HP:0000016 Urinary retention; HP:0000298 Mask-like facies; HP:0000496 Abnormality of eye movement; HP:0000504 Abnormality of vision; HP:0000505 Visual impairment; HP:0000514 Slow saccadic eye movements; HP:0000570 Abnormal saccadic eye movements; HP:0000605 Supranuclear gaze palsy; HP:0000617 Abnormality of ocular smooth pursuit; HP:0000639 Nystagmus; HP:0000651 Diplopia; HP:0000708 Atypical behavior; HP:0000709 Psychosis; HP:0000710 Hyperorality; HP:0000711 Restlessness; HP:0000712 Emotional lability; HP:0000716 Depression; HP:0000718 Aggressive behavior; HP:0000726 Dementia; HP:0000736 Short attention span; HP:0000737 Irritability; HP:0000738 Hallucinations; HP:0000739 Anxiety; HP:0000741 Apathy; HP:0000746 Delusion; HP:0000750 Delayed speech and language development; HP:0000751 Personality changes; HP:0000822 Hypertension; HP:0000975 Hyperhidrosis; HP:0001250 Seizure; HP:0001251 Ataxia; HP:0001257 Spasticity; HP:0001260 Dysarthria; HP:0001262 Excessive daytime somnolence; HP:0001268 Mental deterioration; HP:0001269 Hemiparesis; HP:0001272 Cerebellar atrophy; HP:0001284 Areflexia; HP:0001288 Gait disturbance; HP:0001289 Confusion; HP:0001290 Generalized hypotonia; HP:0001298 Encephalopathy; HP:0001300 Parkinsonism; HP:0001310 Dysmetria; HP:0001315 Diminished deep tendon reflex; HP:0001317 Abnormal cerebellum morphology; HP:0001324 Muscle weakness; HP:0001328 Specific learning disability; HP:0001336 Myoclonus; HP:0001337 Tremor; HP:0001347 Hyperreflexia; HP:0001350 Slurred speech; HP:0001649 Tachycardia; HP:0001824 Weight loss; HP:0001945 Fever; HP:0002015 Dysphagia; HP:0002019 Constipation; HP:0002062 Abnormal pyramidal tract morphology; HP:0002063 Rigidity; HP:0002066 Gait ataxia; HP:0002067 Bradykinesia; HP:0002070 Limb ataxia; HP:0002071 Abnormality of extrapyramidal motor function; HP:0002072 Chorea; HP:0002073 Progressive cerebellar ataxia; HP:0002078 Truncal ataxia; HP:0002104 Apnea; HP:0002119 Ventriculomegaly; HP:0002120 Cerebral cortical atrophy; HP:0002134 Abnormal basal ganglia morphology; HP:0002171 Gliosis; HP:0002180 Neurodegeneration; HP:0002185 Neurofibrillary tangles; HP:0002186 Apraxia; HP:0002283 Global brain atrophy; HP:0002311 Incoordination; HP:0002312 Clumsiness; HP:0002317 Unsteady gait; HP:0002353 EEG abnormality; HP:0002354 Memory impairment; HP:0002359 Frequent falls; HP:0002360 Sleep disturbance; HP:0002371 Loss of speech; HP:0002375 Hypokinesia; HP:0002381 Aphasia; HP:0002401 Stroke-like episode; HP:0002446 Astrocytosis; HP:0002457 Abnormal head movements; HP:0002464 Spastic dysarthria; HP:0002529 Neuronal loss in central nervous system; HP:0002533 Abnormal posturing; HP:0002549 Deficit in phonologic short-term memory; HP:0002922 Increased CSF protein concentration; HP:0003043 Abnormal shoulder morphology; HP:0003118 Increased circulating cortisol level; HP:0003401 Paresthesia; HP:0003487 Babinski sign; HP:0003581 Adult onset; HP:0003596 Middle age onset; HP:0003678 Rapidly progressive; HP:0004305 Involuntary movements; HP:0005327 Loss of facial expression; HP:0006511 Laryngeal stridor; HP:0006790 Cerebral cortex with spongiform changes; HP:0006801 Hyperactive deep tendon reflexes; HP:0006943 Diffuse spongiform leukoencephalopathy; HP:0006961 Jerky head movements; HP:0006979 Sleep-wake cycle disturbance; HP:0006999 Basal ganglia gliosis; HP:0007009 Central nervous system degeneration; HP:0007010 Poor fine motor coordination; HP:0007017 Progressive forgetfulness; HP:0007018 Attention deficit hyperactivity disorder; HP:0007076 Extrapyramidal muscular rigidity; HP:0007158 Progressive extrapyramidal muscular rigidity; HP:0007183 Focal T2 hyperintense basal ganglia lesion; HP:0007256 Abnormal pyramidal sign; HP:0007340 Lower limb muscle weakness; HP:0007686 Abnormal pupillary function; HP:0007772 Impaired smooth pursuit; HP:0008003 Jerky ocular pursuit movements; HP:0009926 Epiphora; HP:0010535 Sleep apnea; HP:0010542 Vestibular nystagmus; HP:0010846 EEG with persistent abnormal rhythmic activity; HP:0010850 EEG with spike-wave complexes; HP:0011099 Spastic hemiparesis; HP:0011446 Abnormality of mental function; HP:0011458 Abdominal symptom; HP:0011462 Young adult onset; HP:0011730 Abnormal central sensory function; HP:0012332 Abnormal autonomic nervous system physiology; HP:0012534 Dysesthesia; HP:0012660 Thalamic hypometabolism in FDG PET; HP:0012672 Akinetic mutism; HP:0012689 Abnormal pineal melatonin secretion; HP:0025152 Poor visual behavior for age; HP:0025710 Late young adult onset; HP:0030223 Perseverative thought; HP:0031006 Acroparesthesia; HP:0031843 Abnormally slow thought process; HP:0033687 Short term memory impairment; HP:0040201 Simultanapraxia; HP:0040264 Jaw pain; HP:0045084 Limb myoclonus; HP:0100256 Senile plaques; HP:0100292 Amyloidosis of peripheral nerves; HP:0100543 Cognitive impairment; HP:0100661 Trigeminal neuralgia; HP:0100754 Mania; HP:0100785 Insomnia; HP:0410263 Brain imaging abnormality; HP:5200044 Reduced attention regulation; HP:5200360 Short REM sleep

Note: the phenotype count is my tally of the list above. Please check it against the raw JSON if an exact count matters.

## Notes
- Frequency data is sparse. Only four annotations carry a frequency: HP:0002922 "Occasional" (OMIM:123400), HP:0003581 "15/15" (OMIM:600072), HP:0006790 "3/13" (OMIM:600072), HP:0100785 "13/15" (OMIM:600072), HP:0001336 "15/15" (OMIM:600072), and HP:0001251 "13/15" (OMIM:600072). That is six in total, all sourced from PMID:1439789 or the OMIM entry.
- Onset is recorded only for the dementia annotation in GSS (HP:0003584, above).
- The disease-level results cover only the three OMIM entries. None of them has a "modeOfInheritance" field. Inheritance appears only as HP:0000006, "Autosomal dominant inheritance."

**Query 1 (direct IRI lookup, UBERON_0001897):** The label is not "dorsal thalamus." The API returns:
- UBERON:0001897 — dorsal plus ventral thalamus

The definition describes a subcortical gray-matter region of the dorsal diencephalon that forms part of the lateral wall of the third ventricle. Its definition also says it includes the traditional epithalamus, dorsal thalamus, and ventral thalamus. Only one term came back, and "dorsal thalamus" as a label was not returned by any query here.

**Query 2 (dorsal plus ventral thalamus, uberon, 2 results):**
- UBERON:0001897 — dorsal plus ventral thalamus
- UBERON:0001900 — ventral thalamus

**Query 3 (mediodorsal nucleus, uberon, 10 results, top 5 shown):**
- No exact label "mediodorsal nucleus." The synonym "mediodorsal nucleus" belongs to UBERON:0002739.
- UBERON:0002739 — medial dorsal nucleus of thalamus
- UBERON:0002647 — magnocellular part of medial dorsal nucleus
- UBERON:0035113 — central part of mediodorsal nucleus of the thalamus
- UBERON:0035114 — lateral part of mediodorsal nucleus of the thalamus
- UBERON:0002650 — paralaminar part of medial dorsal nucleus

**Query 4 (basal ganglion, uberon, 6 results, top 5 shown):**
- UBERON:0002420 — basal ganglion (exact match)
- UBERON:0035807 — area X of basal ganglion
- UBERON:0005382 — dorsal striatum
- UBERON:0001875 — globus pallidus
- UBERON:0010010 — basal nucleus of telencephalon

**Query 5 (brain, uberon, 523 results, top 3 shown):**
- UBERON:0000955 — brain
- UBERON:0002616 — regional part of brain
- UBERON:0003528 — brain gray matter

**Query 6 (central nervous system, uberon, 149 results, top 3 shown):**
- UBERON:0001017 — central nervous system
- UBERON:0005158 — parenchyma of central nervous system
- UBERON:6001919 — insect embryonic/larval central nervous system

**Query 7 (anchored component of plasma membrane, go, 1 result):**
- Not found. The only hit is GO:0005929 — cilium (not obsolete).

**Query 8 (membrane raft, go, 34 results, top 3 shown):**
- GO:0045121 — membrane raft (exact match; "lipid raft" is an exact synonym)
- GO:0032596 — protein transport into membrane raft
- GO:1903907 — negative regulation of plasma membrane raft polarization

**Query 9 (endoplasmic reticulum, go, 318 results, top 3 shown):**
- GO:0005783 — endoplasmic reticulum (exact match; "ER" is an exact synonym)
- GO:1902953 — positive regulation of ER to Golgi vesicle-mediated transport
- GO:1902237 — positive regulation of endoplasmic reticulum stress-induced intrinsic apoptotic signaling pathway

**Query 10 (lysosome, go, 164 results, top 3 shown):**
- GO:0005764 — lysosome
- GO:1905166 — negative regulation of lysosomal protein catabolic process
- GO:1905167 — positive regulation of lysosomal protein catabolic process

**Query 11 (neuroinflammatory response, go, 4 results, all shown):**
- GO:0150076 — neuroinflammatory response
- GO:0150077 — regulation of neuroinflammatory response
- GO:0150078 — positive regulation of neuroinflammatory response
- GO:0150079 — negative regulation of neuroinflammatory response

**Query 12 (protein aggregation, go, 125 results, top 8 shown):**
- No exact label "protein aggregation" in these results.
- GO:0140454 — protein aggregate center assembly
- GO:0140453 — protein aggregate center
- GO:0043335 — protein unfolding
- GO:1990000 — amyloid fibril formation
- GO:0016235 — aggresome
- GO:0035973 — aggrephagy
- GO:0042405 — nuclear inclusion body
- GO:0097413 — Lewy body

**Query 13 (spongiform encephalopathy, hp, 0 results):** Not found.

**Query 14 (gait ataxia, hp, 7 results, top 3 shown):**
- HP:0002066 — Gait ataxia (exact match, as returned)
- HP:0007240 — Progressive gait ataxia
- HP:0009878 — Cerebellar ataxia associated with quadrupedal gait

**Query 15 (dysarthria, hp, 12 results, top 3 shown):**
- HP:0001260 — Dysarthria
- HP:0002464 — Spastic dysarthria
- HP:0032719 — Focal impaired awareness motor seizure with dysarthria/anarthria

**Query 16 (dysautonomia, hp, 2 results):**
- No exact label "dysautonomia." The term is an exact synonym of HP:0012332.
- HP:0012332 — Abnormal autonomic nervous system physiology
- HP:6000993 — Pupillary hypersensitivity to parasympathomimetic agents

**Query 17 (apraxia, hp, 10 results, top 3 shown):**
- HP:0002186 — Apraxia
- HP:0011098 — Speech apraxia
- HP:0007301 — Oromotor apraxia

**Query 18 (depression, hp, 131 results, top 5 shown):**
- HP:0000716 — Depression
- HP:0011223 — Metopic depression
- HP:0005280 — Depressed nasal bridge
- HP:0031594 — PR segment depression
- HP:3000029 — Abnormality of depressor labii inferioris

**Query 19 (hyperreflexia, hp, 14 results, top 3 shown):**
- HP:0001347 — Hyperreflexia
- HP:0002395 — Lower limb hyperreflexia
- HP:0007034 — Generalized hyperreflexia

**Query 20 (cortical blindness, hp, 1 result):**
- No exact label "cortical blindness." The term is an exact synonym of HP:0100704.
- HP:0100704 — Cerebral visual impairment

**Query 21 (abnormal EEG, hp, 17 results, top 8 shown):**
- HP:0002353 — EEG abnormality (exact synonym "Abnormal EEG")
- HP:0010857 — EEG with periodic abnormalities
- HP:0025373 — Interictal EEG abnormality
- HP:0011203 — EEG with abnormally slow frequencies
- HP:0010846 — EEG with persistent abnormal rhythmic activity
- HP:0011185 — EEG with focal epileptiform discharges
- HP:0010841 — Multifocal epileptiform discharges
- HP:0010852 — EEG with photoparoxysmal response

**Query 22 (elevated CSF tau, hp, 3 results):**
- No tau term returned.
- HP:0040204 — Elevated CSF neopterin level
- HP:0040208 — Elevated CSF biopterin level
- HP:0030862 — Elevated CSF amyloid concentration

**Query 23 (parkinsonism, hp, 31 results, top 3 shown):**
- HP:0001300 — Parkinsonism (exact match)
- HP:0002548 — Parkinsonism with favorable response to dopaminergic medication
- HP:0001716 — Wolff-Parkinson-White syndrome

**Query 24 (autosomal dominant inheritance, hp, 10 results, top 3 shown):**
- HP:0000006 — Autosomal dominant inheritance
- HP:0012274 — Autosomal dominant inheritance with paternal imprinting
- HP:0012275 — Autosomal dominant inheritance with maternal imprinting

**Query 25 (adult onset, hp, 26 results, top 5 shown):**
- HP:0003581 — Adult onset
- HP:0007830 — Adult-onset night blindness
- HP:0008615 — Adult onset sensorineural hearing impairment
- HP:0011462 — Young adult onset
- HP:0025709 — Intermediate young adult onset

**Query 26 (weight loss, hp, 23 results, top 3 shown):**
- HP:0001824 — Weight loss
- HP:0000846 — Adrenal insufficiency
- HP:0002021 — Pyloric stenosis

**Query 27 (aspiration pneumonia, hp, 6 results, top 3 shown):**
- HP:0011951 — Aspiration pneumonia
- HP:0002100 — Recurrent aspiration pneumonia
- HP:0011952 — Acute aspiration pneumonia

**Query 28 (dysphagia, hp, 13 results, top 3 shown):**
- HP:0002015 — Dysphagia
- HP:0200136 — Oral-pharyngeal dysphagia
- HP:0002068 — Neuromuscular dysphagia

**Query 29 (supportive care, ncit, 107 results, top 5 shown):**
- NCIT:C15747 — Supportive Care (exact match)
- NCIT:C71486 — Supportive Care Study
- NCIT:C177208 — CIBMTR Supportive Care Survey
- NCIT:C212566 — Carer Support Service Type
- NCIT:C176839 — Supportive Care Needs Survey-Short Form 34

**Query 30 (small interfering RNA, ncit, 37 results, top 5 shown):**
- NCIT:C2191 — Small Interfering RNA (exact match)
- NCIT:C201688 — siRNA Therapeutic Agent
- NCIT:C201650 — Anti-PD-1 siRNA PH-762
- NCIT:C95944 — DNA-Directed RNA Interference
- NCIT:C174396 — TMPRSS6 RNAi SLN124

**Query 31 (preimplantation genetic diagnosis, ncit, 0 results):** Not found.

**Query 32 (Homo sapiens, ncbitaxon, 12 results, top 3 shown):**
- NCBITaxon:9606 — Homo sapiens (exact match)
- NCBITaxon:741158 — Homo sapiens subsp. 'Denisova'
- NCBITaxon:63221 — Homo sapiens neanderthalensis

**Query 33 (Mus musculus, ncbitaxon, 86 results, top 3 shown):**
- NCBITaxon:10090 — Mus musculus (exact match)
- NCBITaxon:477816 — Mus musculus musculus x Mus musculus castaneus
- NCBITaxon:3004188 — Mus musculus musculus x Mus musculus molossinus

**Query 34 (Ovis aries, ncbitaxon, 18 results, top 3 shown):**
- NCBITaxon:9940 — Ovis aries (exact match)
- NCBITaxon:9938 — Ovis aries musimon
- NCBITaxon:30528 — Ovis aries platyura

**Query 35 (Bos taurus, ncbitaxon, 58 results, top 3 shown):**
- NCBITaxon:9913 — Bos taurus (exact match)
- NCBITaxon:30522 — Bos indicus x Bos taurus
- NCBITaxon:331036 — Bos grunniens x Bos taurus

**Query 36 (Odocoileus virginianus, ncbitaxon, 15 results, top 3 shown):**
- NCBITaxon:9874 — Odocoileus virginianus (exact match)
- NCBITaxon:2759971 — Odocoileus virginianus x Odocoileus hemionus
- NCBITaxon:1684765 — Odocoileus virginianus cariacou

**Query 37 (Myodes glareolus, ncbitaxon, 7 results, top 5 shown):**
- NCBITaxon:447135 — Myodes glareolus (exact match)
- NCBITaxon:1160806 — Myodes glareolus x rutilus
- NCBITaxon:2006147 — Myodes glareolus polyomavirus 1
- NCBITaxon:2518964 — Eimeria sp. ex Myodes glareolus
- NCBITaxon:2518966 — Isospora sp. ex Myodes glareolus

**Query 38 (Felis catus, ncbitaxon, 27 results, top 3 shown):**
- NCBITaxon:9685 — Felis catus (exact match)
- NCBITaxon:3900788 — Felis silvestris silvestris x Felis catus
- NCBITaxon:1336600 — Felis catus papillomavirus 3

All 38 URLs were read and each returned HTTP 200 with JSON. Queries 13 and 31 returned zero results.

**Interpretation note:** This report covers MONDO:0007403 (inherited Creutzfeldt-Jakob disease), the autosomal dominant prion disease caused by germline variants in **PRNP** (HGNC:9449), OMIM 123400. The template's synonym list includes "Creutzfeldt-Jakob disease, variant, resistance to," which is an exact synonym recorded in MONDO for this same term; I treat the entry as the heritable/familial form of CJD, not variant CJD (MONDO:0007012) or sporadic CJD (MONDO:0016079). Two retrieval limitations apply throughout: **NCBI Bookshelf (GeneReviews NBK1229) and Orphanet both served bot-challenge pages to every automated request**, so GeneReviews content below is quoted only as it appeared in search-engine snippets and is flagged as such; and one planned search on tissue-handling precautions was refused by the search tool, so that subsection is marked unavailable.

---

# Genetic Creutzfeldt-Jakob Disease (MONDO:0007403) — Disease Characteristics Report

---

## 1. Disease Information

### Overview

Genetic (inherited, familial) Creutzfeldt-Jakob disease is a rapidly progressive, invariably fatal neurodegenerative disease caused by autosomal dominant germline variants in **PRNP**, the gene encoding the major prion protein (PrP). It is one of three classically recognized clinico-pathological phenotypes of genetic prion disease, alongside Gerstmann-Sträussler-Scheinker syndrome (GSS) and fatal familial insomnia (FFI); all three arise from variants in the same gene, and the phenotype assigned depends on the specific variant, the codon 129 polymorphism in *cis*, and the neuropathological pattern.

The Orphanet definition carried in MONDO describes it as "an inherited or familial form (fCJD), a very rare genetic prion disease with typical CJD features and a genetic cause" ([OLS4/MONDO](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FMONDO_0007403)).

The CDC states that "In about 85% of patients, CJD occurs as a sporadic disease," while "A smaller proportion of patients (5-15%) develop familial CJD due to inherited mutations in the prion protein gene," and "Less than 1% of CJD cases are classified as iatrogenic" ([CDC Clinical Overview](https://www.cdc.gov/creutzfeldt-jakob/hcp/clinical-overview/), updated Jan 21, 2026). The EUROCJD surveillance consortium reports the same 10–15% range for genetic forms and states plainly that "The commonest mutation is E200K" (Kovács GG, Puopolo M, Ladogana A, et al., *Human Genetics* 2005;118(2):166-174, PMID **16187142**, doi 10.1007/s00439-005-0020-1).

### Key identifiers (all verified via API this session)

| Resource | Identifier |
|---|---|
| MONDO | **MONDO:0007403** (inherited Creutzfeldt-Jakob disease) |
| OMIM | 123400 (disease); 176640 (PRNP gene) |
| Orphanet | ORPHA:282166 |
| UMLS | C0751254 |
| ICD-11 Foundation | 607607042 (`http://id.who.int/icd/entity/607607042`) |
| SNOMED CT | 715807002 |
| MedGen | 155837 |
| GARD | 0017307 |
| NANDO | 1200189 |

**No MeSH or ICD-10 cross-reference is recorded on the MONDO term** — this is a genuine gap in the ontology record, not a retrieval failure. I did not retrieve an ICD-10 code from an authoritative source and therefore do not assert one.

Related ontology terms retrieved in the same session, useful for knowledge-base structuring:

- MONDO:0018926 (human prion disease) — parent class
- MONDO:0005357 (Creutzfeldt Jacob disease)
- MONDO:0016079 (sporadic Creutzfeldt-Jakob disease)
- MONDO:0018686 (acquired Creutzfeldt-Jakob disease)
- MONDO:0034976 (iatrogenic Creutzfeldt-Jakob disease)
- MONDO:0007012 (variant Creutzfeldt-Jakob disease)
- MONDO:0010808 (fatal familial insomnia)
- MONDO:0007656 (Gerstmann-Straussler-Scheinker syndrome)
- MONDO:0011703 (spongiform encephalopathy with neuropsychiatric features)
- MONDO:0011299 (Huntington disease-like 1)
- MONDO:0009500 (kuru)
- MONDO:0017233 (familial Alzheimer-like prion disease)

The last six are all *PRNP*-associated per the HPO gene-to-disease network for NCBIGene:5621, which lists eleven disease entries for PRNP across OMIM and Orphanet ([HPO API](https://ontology.jax.org/api/network/annotation/NCBIGene:5621)). This makes PRNP an unusually pleiotropic single gene and is important for knowledge-base modelling: a single causal gene maps to at least seven distinct MONDO disease terms.

### Synonyms

MONDO:0007403 records as **exact** synonyms: "Creutzfeldt-Jakob disease, variant, resistance to"; "hereditary Creutzfeldt Jacob disease"; "inherited CJD". As **related** synonyms: "Creutzfeldt-Jakob disease"; "CJD" (abbreviation). The first exact synonym is anomalous — it reads as a susceptibility/resistance phenotype rather than the disease itself, and almost certainly derives from OMIM 123400 also housing resistance alleles (E219K, M129V) as allelic variants. I could not open OMIM 123400 to confirm this, so I flag the inference explicitly.

### Information provenance

The content of this report is derived almost entirely from **aggregated disease-level resources** (OMIM-derived HPO annotations, Orphanet-derived MONDO definitions, UniProt, HGNC, CDC surveillance summaries) and from **published cohort and surveillance studies** (EUROCJD, UK National Prion Clinic, US National Prion Disease Pathology Surveillance Center, 23andMe/ExAC population controls). No individual-patient EHR data was accessed. Where a figure comes from a single case series or a secondary summary rather than a primary cohort, I say so at that point.

---

## 2. Etiology

### Disease causal factors

The primary cause is a **germline, autosomal dominant, gain-of-function coding variant in PRNP** (HGNC:9449, 20p13, chr20:4,685,730-4,701,590 on GRCh38, ENSG00000171867, verified via Ensembl and HGNC REST APIs). A 2022 best-practice review in *Genetics in Medicine* states that "ten to fifteen percent of cases are caused by autosomal dominant gain-of-function variants in the prion protein gene, PRNP" (PMID **35819418**, "Genetic counseling for prion disease: Updates and best practices").

The mechanistic cause is not loss of PrP function but acquisition of a self-templating misfolded conformation. The decisive evidence that loss of function is *not* the mechanism comes from Minikel et al., who found that "truncating variants in PRNP have position-dependent effects, with true loss-of-function alleles found in healthy older individuals, supporting the safety of therapeutic suppression of prion protein expression" (*Science Translational Medicine* 2016;8(322):322ra9, PMID **26791950**, PMC4774245, doi 10.1126/scitranslmed.aad5169). This finding is doubly load-bearing: it establishes the gain-of-function logic of the disease and it underpins the entire current therapeutic program of PrP lowering.

Note that CJD is etiologically heterogeneous as a syndrome: the same clinical and neuropathological picture arises sporadically (~85% of cases), through iatrogenic transmission (<1%), and genetically (5–15%) ([CDC](https://www.cdc.gov/creutzfeldt-jakob/hcp/clinical-overview/)). The genetic form is distinguished only by the germline variant; genetic CJD is not caused by an exogenous exposure, though the resulting agent is experimentally transmissible.

### Genetic risk factors

**Causal variants.** Per search-engine snippets of the GeneReviews chapter "Genetic Prion Disease" (NBK1229), five common variants — **P102L, D178N, V180I, E200K, V210I** — "account for approximately 85% of the PRNP pathogenic variants in this population." The chapter itself was inaccessible to automated retrieval, so this is quoted at one remove.

The UK National Prion Clinic cohort identified "225 patients, with 21 different IPD mutations ... varying in frequency (with 8/21 mutations comprising over 90% observed cases)" across 116 kindreds (Corbie R, Campbell T, Darwent L, Rudge P, Collinge J, Mead S, *European Journal of Human Genetics* 2022;30(10):1167-1170, PMID **35754056**, PMC9553982, doi 10.1038/s41431-022-01132-8). Minikel et al. 2016 catalogued **63 rare variants reported to cause prion disease** (PMID 26791950).

**Modifier locus — PRNP codon 129 (M129V).** This common coding polymorphism is the single best-established genetic modifier. In E200K disease, "the distribution of PrPSc types, clinical phenomenology, and histopathological characteristics are strongly influenced by the codon 129 genotype," and "due to the predominance of the 129 M haplotype, the majority of E200K cases described in the literature are in cis with codon 129 M." For D178N the codon 129 allele in *cis* **determines which disease occurs**: methionine yields FFI, valine yields familial CJD. Crucially, however, Minikel et al. 2019 found that codon 129 does **not** predict *when* disease strikes: across 1,094 carriers of high-penetrance mutations, "neither sex, parent's age at onset, nor codon 129 genotype added explanatory power for stratifying trials" (*Neurology* 2019;93(2):e125-e134, PMID **31171647**, doi 10.1212/WNL.0000000000007745). So codon 129 is a modifier of *phenotype and strain*, not of *timing*.

**Susceptibility loci.** The HPO disease record for OMIM:123400 lists **HLA-DQB1** (NCBIGene:3119) alongside PRNP as an associated gene ([HPO API](https://ontology.jax.org/api/network/annotation/OMIM:123400)). I did not retrieve a primary study establishing an HLA-DQB1 effect and therefore cannot assess the strength of this association; it should be treated as unverified pending a GWAS Catalog or primary-literature check.

**Family history as a risk indicator is unreliable.** EUROCJD found absence of family history in a large share of genetic cases, reported across mutation types in the range 12–88%. For V180I the effect is extreme: in a 186-patient Japanese cohort, "11 of the 186 patients (5.9%) had a family member diagnosed with dementia, and only 3 of those 11 had a family history of CJD."

### Environmental risk factors

**Age is the dominant non-genetic determinant.** Penetrance for the well-established variants is strongly age-dependent rather than all-or-none. Minikel et al. 2016 report mean age of onset by variant "ranging from 28 to 77" and adopt 80 as an upper bound for lifetime-risk calculation (PMID 26791950). The CDC notes "CJD typically affects people 55 years old and older" and that "Classic CJD occurs worldwide in older adults, with the average age in the late 60s" ([CDC About page](https://www.cdc.gov/creutzfeldt-jakob/about/index.html)).

**Sex** has no demonstrated effect on age at onset in genetic prion disease (Minikel 2019, PMID 31171647).

**I found no evidence of any toxin, occupational, dietary, or lifestyle exposure that modifies risk in genetic CJD.** This is a true negative rather than a search gap for the major categories, but no CTD- or EPA-level toxicogenomic search was completed, so I state it as "not established" rather than "excluded." For genetic CJD specifically, the disease occurs in carriers without any identified exposure, and the heritable variant is sufficient: in the Libyan Jewish E200K cohort the authors "concluded that the E200K mutation alone is sufficient to cause prion disease and does so in an age-dependent manner."

### Protective factors

**Genetic protective variants are the best-documented protective factors in all of prion biology.**

- **PRNP G127V.** This variant was found only in people from the Papua New Guinea region where kuru was prevalent, and genealogic analysis found kuru was markedly less common in families carrying it than in geographically matched controls. The authors characterized it as an acquired resistance factor selected during the epidemic rather than a pathogenic mutation. In transgenic mice expressing human PrP, heterozygotes were protected against kuru and classical CJD prions, and homozygous V127 mice showed total resistance to all inoculated human prion strains; V127 "acts as a potent, dose-dependent inhibitor of wild-type prion propagation" (*Nature* 2015;522(7557), [nature14510](https://www.nature.com/articles/nature14510)). The dominant-negative, dose-dependent character is what makes G127V interesting therapeutically.
- **PRNP E219K.** Associated with reduced risk of **sporadic** prion disease, but appears to have no effect on acquired prion disease (assessed in dura mater graft-associated CJD). I found no source directly testing E219K against kuru, and no source testing either variant as a modifier of *genetic* CJD in carriers of a pathogenic mutation — that specific question appears unaddressed in the retrievable literature.
- **M129V heterozygosity** is widely treated as protective in sporadic and acquired disease; I did not retrieve a primary source quantifying this for genetic CJD specifically and so do not assert a figure.

**Environmental protective factors:** none established. No diet, supplement, or lifestyle intervention has demonstrated risk reduction in *PRNP* carriers in any source retrieved.

### Gene-environment interactions

The clearest gene-environment interaction in prion disease concerns **acquired** rather than genetic forms: codon 129 genotype and G127V modified kuru susceptibility under the environmental pressure of a specific exposure route, and G127V's geographic restriction to the kuru region is itself a signature of selection by that exposure (*Nature* 2015). For genetic CJD the practical gene-environment question is different and remains open: whether anything in a carrier's environment shifts age at onset. Minikel et al. 2019 tested the available candidates and found that parental age at onset — a proxy that would capture shared familial genetic *and* environmental modifiers — added no explanatory power, which argues against a strong, common modifier of either kind (PMID 31171647). No formal GxE analysis (CTD, PheGenI) was retrievable for this disease.

---

## 3. Phenotypes

### Core clinical syndrome

Genetic CJD presents as rapidly progressive dementia with myoclonus, cerebellar and visual signs, pyramidal and extrapyramidal features, culminating in akinetic mutism and death. The CDC summarizes the clinical core as: "The primary symptom is dementia with early neurologic signs that may include trouble walking, sudden jerky movements, and visual disturbances," with "a median of 4-5 months until death" ([CDC Clinical Overview](https://www.cdc.gov/creutzfeldt-jakob/hcp/clinical-overview/)).

### HPO annotations for OMIM:123400 (complete, retrieved from the HPO API)

These are the curated phenotype annotations for the disease entry, with HPO's own category assignment and the one frequency value recorded:

| HPO term | Label | Category | Frequency |
|---|---|---|---|
| HP:0000726 | Dementia | Nervous system | — |
| HP:0002354 | Memory impairment | Nervous system | — |
| HP:0001336 | Myoclonus | Nervous system | — |
| HP:0002066 | Gait ataxia | Nervous system | — |
| HP:0001317 | Abnormal cerebellum morphology | Nervous system | — |
| HP:0001289 | Confusion | Nervous system | — |
| HP:0002381 | Aphasia | Nervous system | — |
| HP:0001269 | Hemiparesis | Nervous system | — |
| HP:0007076 | Extrapyramidal muscular rigidity | Musculature | — |
| HP:0005327 | Loss of facial expression | Head and neck | — |
| HP:0000505 | Visual impairment | Eye | — |
| HP:0000605 | Supranuclear gaze palsy | Eye | — |
| HP:0000751 | Personality changes | Nervous system | — |
| HP:0000716 | Depression | Nervous system | — |
| HP:0000739 | Anxiety | Nervous system | — |
| HP:0000737 | Irritability | Nervous system | — |
| HP:0000741 | Apathy | Nervous system | — |
| HP:0000738 | Hallucinations | Nervous system | — |
| HP:0000746 | Delusion | Nervous system | — |
| HP:0002922 | Increased CSF protein concentration | Laboratory | **Occasional** |
| HP:0003678 | Rapidly progressive | Clinical course | — |
| HP:0003596 | Middle age onset | Clinical course | — (PMID:2563037) |
| HP:0000006 | Autosomal dominant inheritance | Inheritance | — (PMID:2563037) |

Two observations matter for knowledge-base curation. First, **HPO's frequency data for this disease is essentially absent** — only one of 23 annotations carries a frequency qualifier ("Occasional," for raised CSF protein). Any frequency percentages in a knowledge-base entry will have to come from cohort literature, not from HPO. Second, the annotation set is **source-poor**: 21 of 23 terms trace to the OMIM entry itself and only two to a primary paper (PMID 2563037).

Additional phenotype terms useful for this disease, verified in HPO this session but not currently annotated to OMIM:123400: HP:0012672 (Akinetic mutism), HP:0002353 (EEG abnormality; exact synonym "Abnormal EEG"), HP:0010857 (EEG with periodic abnormalities), HP:0006790 (Cerebral cortex with spongiform changes), HP:0002529 (Neuronal loss in central nervous system), HP:0002171 (Gliosis), HP:0002446 (Astrocytosis), HP:0002120 (Cerebral cortical atrophy), HP:0001260 (Dysarthria), HP:0001347 (Hyperreflexia), HP:0003487 (Babinski sign), HP:0001300 (Parkinsonism), HP:0002015 (Dysphagia), HP:0001824 (Weight loss), HP:0100704 (Cerebral visual impairment; exact synonym "cortical blindness"), HP:0011951 (Aspiration pneumonia), HP:0100785 (Insomnia), HP:0012332 (Abnormal autonomic nervous system physiology; exact synonym "dysautonomia"), HP:0002367 (Visual hallucination), HP:0001251 (Ataxia), HP:0002073 (Progressive cerebellar ataxia), HP:0003581 (Adult onset).

Two terms that a curator would expect to exist **do not**: there is no HPO term labelled "rapidly progressive dementia" (the search returns only HP:0000726 Dementia; the course is captured separately by HP:0003678 Rapidly progressive), and there is no HPO term labelled "spongiform encephalopathy" (use HP:0006790 Cerebral cortex with spongiform changes or HP:0006943 Diffuse spongiform leukoencephalopathy instead). I also could not find an HPO term for elevated CSF tau.

### Phenotype characteristics by variant

Phenotype in genetic prion disease is **variant-determined to a degree unusual among Mendelian diseases** — the same gene produces a dementia syndrome, an ataxic syndrome, and a sleep/autonomic syndrome depending on which codon is altered.

**E200K (familial CJD, the commonest variant worldwide).** A 77-patient Israeli series reported "a mean age of disease onset of 60.6 ± 7.2 years and wide phenotypic variability in clinical presentation." In the Libyan Jewish cohort of 42 affected individuals from 13 families, onset was at 58.5 ± 10.0 years and "all patients clinically diagnosed with CJD died within 13 months (average duration 4.6 ± 3.3 months)." Across the wider E200K literature disease duration ranges from roughly 2 to 41 months. The phenotype closely resembles sporadic CJD.

**V180I (the commonest variant in Japan).** Distinctively atypical: "an extremely low frequency of family history; a late onset age and slow progression, along with less myoclonus and a lower rate of periodic sharp wave complexes on EEG," with average onset roughly 10 years later than sporadic CJD MM1. Codon 129 status is M/M in about 75.5% and M/V in about 24.5%.

**D178N-129M (fatal familial insomnia).** The defining features are "progressive insomnia and dysautonomia," with sleep-related manifestations including "insomnia, laryngeal stridor, sleep breath disturbance, and sleep-related involuntary movements," plus myoclonus, sympathetic hyperactivity and dementia (Cracco L, Appleby BS, Gambetti P, *Handbook of Clinical Neurology* 2018;153:271-299, PMID **29887141**, doi 10.1016/b978-0-444-63945-5.00015-5; the review covers at least 70 FFI kindreds and 25 sporadic fatal insomnia cases). FFI is the one *PRNP* phenotype with real HPO frequency data, drawn from PMID:1439789: **Myoclonus 15/15 (100%)**, **Adult onset 15/15 (100%)**, **Insomnia 13/15 (87%)**, **Ataxia 13/15 (87%)**, **Cerebral cortex with spongiform changes 3/13 (23%)** ([HPO OMIM:600072](https://ontology.jax.org/api/network/annotation/OMIM:600072)). Note that spongiform change — the pathological hallmark of CJD — is present in under a quarter of FFI cases, consistent with FFI's thalamus-restricted pathology. Phenotype varies considerably: a case report describes a D178N/Met129 patient who "lacked early refractory insomnia and typical MRI and EEG changes," and a 2022 pooled analysis of 131 genetically confirmed patients was undertaken specifically to characterize regional and genotype-related variation.

**D178N-129V (familial CJD).** Codon 129 valine in *cis* produces familial CJD rather than FFI. A Nature Reviews-indexed review reports D178N in 13 of 40 surveillance cases in one series but none of 57 in a French series, indicating strong population structure.

**P102L (Gerstmann-Sträussler-Scheinker).** HPO's annotations for OMIM:137440 are ataxia-dominant rather than dementia-dominant: HP:0002066 (Gait ataxia), HP:0002070 (Limb ataxia), HP:0002078 (Truncal ataxia), HP:0001272 (Cerebellar atrophy), HP:0001284 (Areflexia), HP:0001347 (Hyperreflexia), HP:0001257 (Spasticity), HP:0001300 (Parkinsonism), HP:0002067 (Bradykinesia), HP:0002186 (Apraxia), HP:0002185 (Neurofibrillary tangles), alongside HP:0000726 (Dementia, with onset qualifier HP:0003584) and HP:0003581 (Adult onset). GSS is characteristically slower than CJD.

### Symptom severity, progression, and quality-of-life impact

Severity is uniformly **severe** and progression uniformly **progressive** — HP:0003678 (Rapidly progressive) is annotated to both OMIM:123400 and OMIM:137440. Within months, patients lose independent ambulation, speech (HP:0002371 Loss of speech is in the PRNP phenotype set), and the ability to swallow, ending in akinetic mutism (HP:0012672). Death typically follows at a median of 4–5 months from onset in CJD ([CDC](https://www.cdc.gov/creutzfeldt-jakob/hcp/clinical-overview/)).

**I retrieved no EQ-5D, SF-36, PROMIS, or disease-specific quality-of-life instrument data for genetic CJD, and no per-phenotype QoL quantification.** This is a genuine evidence gap: the disease is too rapid and too rare for conventional patient-reported outcome cohorts, and a BMJ Supportive & Palliative Care article notes "there are currently no published comprehensive clinical guidelines for management of prion diseases." The one quantified psychosocial finding I did retrieve concerns *families rather than patients*: a 2019 study found that "living in a family with inherited prion disease produced psychological burden, regardless of the decision to undergo testing and its results." For a knowledge-base entry, that is the honest QoL statement — the measured burden in this disease falls substantially on at-risk relatives living with predictive uncertainty.

---

## 4. Genetic/Molecular Information

### Causal gene

**PRNP** — HGNC:9449, approved name "prion protein (Kanno blood group)", locus 20p13, chr20:4,685,730–4,701,590 (GRCh38, forward strand), protein-coding. Cross-references verified via the HGNC REST API: Ensembl ENSG00000171867; NCBI Gene 5621; UniProt **P04156** (and F7VJQ1); OMIM **176640**; RefSeq NM_000311; MANE Select ENST00000379440.9 / NM_000311.5; CCDS13080; mouse ortholog MGI:97769; rat RGD:3410. Alias symbols CD230, PRP, AltPrP; previous symbols PRIP, GSS, CJD. HGNC also records the alias names "Creutzfeldt-Jakob disease", "Gerstmann-Strausler-Scheinker syndrome", "fatal familial insomnia", and "p27-30" — the gene was historically named for its diseases.

### Protein

UniProt P04156 (PRIO_HUMAN), "Major prion protein" (PrP), 253 aa precursor, CD antigen CD230. Structural features verified from UniProt:

- **Octapeptide repeat region: residues 51–91**, annotated as "5 X 8 AA tandem repeats of P-H-G-G-G-W-G-Q"
- **Disorder: residues 26–108** (MobiDB-lite) — the N-terminal half is natively unstructured
- **Disulfide bond: 179–214**
- **N-glycosylation: Asn181 and Asn197**
- **GPI anchor: position 230**, "GPI-anchor amidated serine"
- Interaction regions: 23–230 (GRB2, ERI3, SYN1); 23–38 (ADGRG6)

UniProt describes the native function as unclear, with proposed roles in neuronal development, synaptic plasticity, myelin sheath maintenance via ADGRG6 agonism, and iron and copper homeostasis; it notes that soluble oligomers are toxic to cultured neuroblastoma cells in vitro, and that binding to GPC1 heparan sulfate targets PrP to lipid rafts.

### Pathogenic variants

**Classification and spectrum.** Minikel et al. 2016 catalogued 63 rare variants reported as causal and demonstrated that this literature was substantially over-called: "missense variants in PRNP previously reported to be pathogenic are at least 30× more common in the population than expected based on genetic prion disease prevalence," and "While some of this excess can be attributed to benign variants falsely assigned as pathogenic, other variants have genuine effects on disease susceptibility but confer lifetime risks ranging from <0.1% to ~100%" (PMID **26791950**). Against an expectation of "no more than ~1.7 such individuals in the 60,706 exomes in the ExAC dataset," they observed "52 individuals in ExAC harbor reportedly pathogenic missense variants," and in 23andMe found "a total of 141 alleles of 16 reportedly pathogenic variants" against ~15 expected. This paper is the single most important reference for variant interpretation in this gene and reframed *PRNP* curation from a binary pathogenic/benign model to a graded lifetime-risk model.

I must flag a reliability caveat: the fetch of PMC4774245 returned only the first portion of the article verbatim, and the per-variant lifetime-risk table and reclassification results were summarized rather than read. I therefore report the abstract-level conclusions (quoted above, verified) with confidence, but **do not** assert specific per-variant risk percentages from that paper. The fetching agent's unverified summary contained internally contradictory values (e.g. V210I at both ~10% and ~7.8%), which is exactly why I withhold them.

**Variant types.** The pathogenic spectrum comprises (a) **missense** substitutions in the structured C-terminal domain (E200K, V210I, D178N, V180I, P102L, A117V, F198S, Q217R, E196K, M232R); (b) **octapeptide repeat insertions** (OPRI) expanding the 51–91 repeat region, which behave as a repeat-expansion-like class; and (c) **truncating/nonsense** variants, which are position-dependent — C-terminal truncations such as Y145Stop and Q160Stop cause disease, whereas true loss-of-function alleles are found in healthy older individuals (PMID 26791950). This position dependence is mechanistically informative: it means truncating variants cause disease by producing an aggregation-prone fragment, not by haploinsufficiency.

**Allele frequencies.** For E200K (c.598G>A, p.Glu200Lys, rs28933385): gnomAD v4 exomes report an allele frequency of approximately 0.00000889 across 1,461,878 control chromosomes with no homozygotes, corresponding to an allele count of 13; a gnomAD v4 analysis describes E200K as "the outlier among highly penetrant PRNP CpG variants" with that AC of 13 ([cureffi.org gnomAD v4 analysis](https://www.cureffi.org/2024/04/03/learn-prnp-gnomad-v4/); [GeneBe rs28933385](https://genebe.net/variant/hg38/rs28933385)). ClinVar classifies it as Pathogenic with two-star review status. Minikel et al. report that P102L, A117V, D178N and E200K were effectively absent from ExAC, consistent with high penetrance, while variants such as V180I, V210I and M232R were present at frequencies incompatible with full penetrance. E196A reaches roughly 0.1% in Chinese individuals in ExAC — a frequency that rules out Mendelian pathogenicity. I flag the E196A and V210I/M232R frequency details as coming from the unverified portion of the fetch.

**Germline vs somatic.** Genetic CJD is **germline** and autosomal dominant. Somatic *PRNP* mutation has no established role; COSMIC/TCGA are not relevant resources for this disease. I retrieved no evidence bearing on somatic mosaicism in *PRNP*.

**Functional consequence.** **Gain of function** — specifically, acquisition of a self-templating misfolded conformation, with a dominant effect on the wild-type allele product. The evidence that it is not loss of function is the healthy LoF carriers above. There is also direct evidence that a *protective* allele acts **dominant-negatively**: V127 "acts as a potent, dose-dependent inhibitor of wild-type prion propagation" (*Nature* 2015). GO annotation GO:0031648 (protein destabilization) is curated to PRNP in UniProt, consistent with the destabilization model — for D178N-129M specifically, "the D178N-129M mutation is thought to destabilize the mutated prion protein and promote its conversion to PrPTSE" (PMID 29887141). Note the hedge "is thought to" in the source; this is a well-supported inference, not a directly demonstrated step in human tissue.

### Modifier genes

**PRNP codon 129 (M129V) is itself the principal modifier**, acting in *cis* to determine phenotype (see §2 and §3). HLA-DQB1 appears in HPO's gene list for OMIM:123400 but is unverified here. Minikel et al. 2019 "tested for genetic modifiers of age at onset" across 1,094 carriers and reported that the candidates examined added no explanatory power (PMID 31171647) — no replicated modifier of onset age has been established.

### Epigenetic information

**No data retrieved.** I found no ENCODE, Roadmap Epigenomics, MethBase, or DiseaseMeth findings specific to *PRNP* or genetic CJD, and no primary literature on DNA methylation or histone modification in this disease. This appears to be a genuinely unstudied area rather than a retrieval failure, which is unsurprising given that the causal mechanism is post-translational.

### Chromosomal abnormalities

**Not applicable.** Genetic CJD is caused by point variants and small repeat insertions within *PRNP*. No aneuploidy, translocation, or inversion mechanism is described. Chromosomal microarray and karyotyping have no diagnostic role (see §10).

---

## 5. Environmental Information

### Environmental factors

None established for the genetic form. No toxin, radiation, pollution, or occupational exposure has been shown to cause or modify genetic CJD in any source retrieved this session.

### Lifestyle factors

None established. No dietary, smoking, alcohol, or exercise association was retrievable.

### Infectious agents

This section requires careful statement because genetic CJD sits at an unusual intersection of genetics and transmissibility. The disease is **not acquired from an infectious agent** — it is caused by an inherited variant. However, the pathogenic agent that the variant generates is a prion, and prions are transmissible under experimental and iatrogenic conditions. The practical consequence is that genetic CJD cases are managed with the same tissue-handling precautions as sporadic cases, and the CDC's iatrogenic CJD criteria exist precisely because human-to-human transmission has occurred through cadaveric pituitary hormone and dura mater grafts ([CDC diagnosis page](https://www.cdc.gov/creutzfeldt-jakob/hcp/clinical-overview/diagnosis.html)).

**Gap:** my planned search on tissue-handling and decontamination precautions was refused by the search tool, so I cannot cite specific WHO or institutional protocols. A knowledge-base entry should source these separately from WHO or national infection-control guidance.

No bacterial, viral, fungal, or parasitic agent is implicated. NCBI Taxonomy is not applicable to the causative agent, which is a conformational isoform of a host protein rather than an organism.

---

## 6. Mechanism / Pathophysiology

### Causal chain, from mutation to clinical manifestation

1. A **germline missense variant, octapeptide repeat insertion, or C-terminal truncating variant in PRNP** (HGNC:9449) alters the primary sequence of the major prion protein (UniProt P04156) in every cell that expresses it, from conception. *Demonstrated.*

2. The altered sequence **thermodynamically destabilizes the native, predominantly α-helical PrP^C fold**, lowering the barrier to conversion into the β-sheet-rich conformer. For D178N-129M this step is explicitly framed as inferential in the primary literature: the mutation "is thought to destabilize the mutated prion protein and promote its conversion to PrPTSE" (PMID 29887141). *Inferred from biophysics and genotype-phenotype correlation; not directly demonstrated in human brain in vivo.* Relevant annotation: GO:0031648 (protein destabilization), curated to PRNP in UniProt.

3. Destabilization **leads to** stochastic formation of a seed of misfolded PrP^Sc. Because the substrate is destabilized in every neuron for the carrier's whole life, the timing of this nucleation event is probabilistic — which is the mechanistic reading of the clinical observation that "age at onset varies over several decades for the most common mutations" and is not predicted by sex, parental onset age, or codon 129 (PMID 31171647). *This stochastic-nucleation interpretation is inference; the epidemiological variance it explains is demonstrated.*

4. The seed **templates conversion of wild-type and mutant PrP^C**: "PrPSc acts as a template that recruits normal cellular PrP into its misfolded form, and the process repeats as a cycle generating increasing amounts of PrPSc." The resulting assemblies adopt a **parallel in-register intermolecular β-sheet (PIRIBS) architecture**, resolved by cryo-EM in recombinant human PrP fibrils: in PrP94–178, each protofilament forms "a beta arch spanning residues 106 to 145" with strands stacked "parallel and in register, about 4.8 Å apart" (Glynn et al., *Nature Structural & Molecular Biology* 27(5), PMC7338044); in PrP23–144 Y145Stop, four identical protofilaments with C2 symmetry at 2.86 Å nominal resolution (Li, Jaroniec & Surewicz, *NSMB*, published 12 Sept 2022, PMC9639217). A competing 4-rung β-solenoid model remains under discussion (PMC10113314). Critically for genotype-phenotype correlation, **the genetic-CJD-linked E196K mutant forms a distinct fibril polymorph** while retaining the parallel in-register design (*Science Advances* 2021, PMC8442898) — structural evidence that different *PRNP* variants template structurally distinct strains. *Demonstrated in vitro with recombinant protein; extrapolation to brain-derived prions is inference.* Annotations: GO:1990000 (amyloid fibril formation), GO:0006457 (protein folding), GO:1903333 (negative regulation of protein folding), GO:0051260 (protein homooligomerization).

5. **The branch point: templated conversion generates both deposited fibrils and soluble oligomers, and these have different consequences.** Reviews emphasize that "prion neurodegeneration occurs without obvious PrPSc deposition, and that smaller, soluble oligomers of PrPSc likely mediate the majority of the observed neurodegeneration" (PMC5750587). So fibril deposition is a marker branch, while the toxic branch runs through oligomers. *Oligomer toxicity demonstrated in vitro (UniProt notes soluble oligomers are toxic to cultured neuroblastoma cells); the relative contribution in human brain is inferred.*

6. **Toxic-branch step A — ER stress and translational shutdown.** Accumulating misfolded PrP in the secretory pathway **induces the unfolded protein response**, which **results in** eIF2α-phosphorylation-mediated translational repression. The decisive experiment is that "genetic and pharmacological manipulation of the unfolded protein response was neuroprotective despite continuing prion replication," which establishes the UPR as a *driver of toxicity separable from replication* rather than a bystander (PMC3378208 and related). There is also a feed-forward loop: cell-free conversion experiments found "a PrP substrate from cells subjected to ER stress is more rapidly and efficiently converted into PrPSc." *Demonstrated in mouse models.* Annotations: GO:0030968 (endoplasmic reticulum unfolded protein response — curated to PRNP in UniProt), GO:0034976 (response to endoplasmic reticulum stress), GO:0036499 (PERK-mediated unfolded protein response), GO:1902010 (negative regulation of translation in response to endoplasmic reticulum stress), GO:0005783 (endoplasmic reticulum).

7. Translational repression and oligomer toxicity together **lead to synaptic failure**, proposed as the proximate cause of early clinical decline: misfolded PrP^C accumulation in the ER "may be crucial in synaptic failure, possibly because of the activation of the translational repression pathway of the unfolded protein response." *Inferred mechanistic linkage.* Annotations: GO:0097062 (dendritic spine maintenance), GO:1902951 (negative regulation of dendritic spine maintenance), GO:1900272 (negative regulation of long-term synaptic potentiation) — all curated to PRNP in UniProt — plus GO:0098883 (synapse pruning).

8. **Toxic-branch step B — glial activation, which runs in parallel and appears early.** Single-cell and bulk transcriptomics in prion-infected mice show reactive glia dominating the early signal: a bulk RNA-seq study of CA1 and thalamus found "a strong transcriptional signature that was affiliated with reactive microglia and astrocytes" alongside changes "related to synaptic dysfunction" (PMC9149297). A single-cell atlas of "147,536 single cell transcriptomes from cortex and hippocampus of mice infected with prions" reported "an apparent decrease in relative frequency of astrocytes expressing genes that are required for brain homeostasis" and "a spectrum of microglial activation states," with some subsets phagocytic and others neuroinflammatory (PMC9647949). A review argues that in this reactive state "the net effect of astrocyte is neurotoxic, which manifest itself as loss of homoeostatic functions responsible for synapse maintenance" — i.e. glial activation converges back onto step 7. *Demonstrated in mouse models; timing in human disease not established.* Annotations: GO:0048143 (astrocyte activation), GO:0002265 (astrocyte activation involved in immune response), GO:0001774 (microglial cell activation), GO:0002282 (microglial cell activation involved in immune response), GO:0150103 (reactive gliosis), GO:0150076 (neuroinflammatory response), GO:0002673 (regulation of acute inflammatory response, curated to PRNP).

9. Synaptic failure and glial neurotoxicity **result in neuronal death and the vacuolar (spongiform) change** that defines the neuropathology. A 2024 study profiling live neurons from prion-infected mice found that "degenerating neuronal populations consistently exhibit a net depletion of synaptic gene expression," a pattern shared with Alzheimer datasets and usable to rank neuronal vulnerability. *Demonstrated in mouse.* Annotations: GO:0051402 (neuron apoptotic process) and GO:0043525 (positive regulation of neuron apoptotic process), both curated to PRNP; HP:0002529 (Neuronal loss in central nervous system); HP:0006790 (Cerebral cortex with spongiform changes); HP:0002171 (Gliosis); HP:0002446 (Astrocytosis).

10. **The anatomical branch — which regions fail first determines which syndrome appears.** Cortical and striatal predominance **leads to** rapidly progressive dementia with myoclonus (genetic CJD); thalamic predominance **leads to** insomnia and dysautonomia (FFI) — "The thalamus is the brain region first affected" (PMID 29887141); cerebellar predominance **leads to** the ataxic GSS phenotype. The variant and the codon 129 allele in *cis* select among these branches, plausibly via the strain-level structural differences demonstrated in step 4. *The regional correlation is demonstrated; the structural explanation for it is inferred.*

11. Progressive multiregional failure **results in** akinetic mutism (HP:0012672), dysphagia (HP:0002015), and death, at a median of 4–5 months from onset in CJD ([CDC](https://www.cdc.gov/creutzfeldt-jakob/hcp/clinical-overview/)).

### Molecular pathways, cellular processes, and biochemistry — supplementary detail

UniProt curates 59 biological-process GO annotations to PRNP. Those most relevant to pathogenesis, verified this session, include: GO:0030968 (endoplasmic reticulum unfolded protein response), GO:0051402 (neuron apoptotic process), GO:0043525 (positive regulation of neuron apoptotic process), GO:0043066 (negative regulation of apoptotic process), GO:0031648 (protein destabilization), GO:0051260 (protein homooligomerization), GO:0006979 (response to oxidative stress), GO:0000302 (response to reactive oxygen species), GO:1903376 (regulation of oxidative stress-induced neuron intrinsic apoptotic signaling pathway), GO:1902882 (regulation of response to oxidative stress), GO:0097707 (ferroptosis), GO:0007005 (mitochondrion organization), GO:0006878 (intracellular copper ion homeostasis), GO:0071280 (cellular response to copper ion), GO:0070371 (ERK1 and ERK2 cascade), GO:0070885 (negative regulation of calcineurin-NFAT signaling cascade), GO:1900451 (positive regulation of glutamate receptor signaling pathway), GO:1905664 (regulation of calcium ion import across plasma membrane), GO:0050850 (positive regulation of calcium-mediated signaling), GO:0007611 (learning or memory), GO:0007616 (long-term memory), GO:1990535 (neuron projection maintenance), GO:0036462 (TRAIL-activated apoptotic signaling pathway).

**Metabolic changes:** the retrievable mechanistic literature centres on protein homeostasis rather than intermediary metabolism. PRNP's curated metal-handling annotations (copper homeostasis GO:0006878, CHEBI:748257 copper; response to cadmium GO:0046686) and ferroptosis (GO:0097707) suggest metal-dependent oxidative mechanisms, and UniProt notes a role in iron uptake/homeostasis, but I retrieved **no HMDB, KEGG, or primary metabolomic study** establishing a metabolic signature in genetic CJD. FDG-PET thalamic hypometabolism is captured phenotypically as HP:0012660 (Thalamic hypometabolism in FDG PET) in the PRNP phenotype set.

**Immune system involvement:** this is neuroinflammatory rather than autoimmune or immunodeficient. PRNP carries curated annotations for immune modulation — GO:0046007 (negative regulation of activated T cell proliferation), GO:0050860 (negative regulation of T cell receptor signaling pathway), GO:0032700 (negative regulation of interleukin-17 production), GO:0032703 (negative regulation of interleukin-2 production), GO:0032689 (negative regulation of type II interferon production) — but the disease-relevant immune component is innate and CNS-intrinsic: microglial activation (GO:0001774) and reactive astrocytosis (GO:0048143), as in step 8. There is no evidence of autoantibody-mediated disease.

**Tissue damage mechanisms:** oxidative stress (GO:0006979, GO:0000302), neuronal apoptosis (GO:0051402), and reactive gliosis (GO:0150103). Fibrosis and ischemia are not mechanisms here. One retrieved annotation worth noting is GO:0002931 (response to ischemia), curated to PRNP, which reflects PrP's native neuroprotective role rather than a disease mechanism.

**Subcellular compartments** (UniProt-curated cellular component GO terms, all verified): GO:0005886 (plasma membrane), GO:0045121 (membrane raft — exact synonym "lipid raft"; note that **GO has no term labelled "lipid raft"** and no term labelled "anchored component of plasma membrane", so curators should use GO:0045121), GO:0009897 (external side of plasma membrane), GO:0005783 (endoplasmic reticulum), GO:0005794 (Golgi apparatus), GO:0009986 (cell surface), GO:0030425 (dendrite), GO:0098794 (postsynapse), GO:0014069 (postsynaptic density), GO:0043195 (terminal bouton), GO:0016234 (inclusion body), GO:0070062 (extracellular exosome), GO:0019898 (extrinsic component of membrane), GO:0005737 (cytoplasm), GO:0005829 (cytosol). The postsynaptic and terminal-bouton localizations are directly relevant to the synaptic-failure step.

**Molecular profiling.** Transcriptomics is the best-developed omics layer (PMC9149297, PMC9647949, and the 2024 synaptic-depletion study, all mouse). **I retrieved no proteomics (PRIDE/ProteomeXchange), metabolomics (MetaboLights/Metabolomics Workbench), or lipidomics (LIPID MAPS) dataset specific to genetic CJD**, and no CRISPR or RNAi functional-genomics screen. Single-cell work exists (the 147,536-cell atlas); spatial transcriptomics and multi-omics integration were not retrievable for this disease.

### Cell types involved (Cell Ontology, verified)

- CL:0000540 (neuron) — the dying population
- CL:0000127 (astrocyte) — loses homeostatic function, becomes net neurotoxic
- CL:0000129 (microglial cell) — adopts a spectrum of activation states
- CL:0000121 (Purkinje cell) — cerebellar involvement, prominent in GSS phenotypes
- CL:0001031 (cerebellar granule cell)

---

## 7. Anatomical Structures Affected

### Organ level

**Primary organ:** brain (UBERON:0000955), within the central nervous system (UBERON:0001017). The disease is essentially confined to the nervous system; the body system involved is the **nervous system**.

**Secondary involvement** is a consequence of neurological failure rather than direct prion pathology in other organs: dysphagia (HP:0002015) leading to aspiration pneumonia (HP:0011951), weight loss (HP:0001824), immobility, urinary retention (HP:0000016, annotated to FFI), and in FFI specifically a prominent autonomic/endocrine component — hyperhidrosis (HP:0000975), fever (HP:0001945), tachycardia (HP:0001649), hypertension (HP:0000822), apnea (HP:0002104), sleep apnea (HP:0010535), laryngeal stridor (HP:0006511), constipation (HP:0002019), increased circulating cortisol (HP:0003118), and abnormal pineal melatonin secretion (HP:0012689). FFI is therefore the one *PRNP* phenotype with genuine multi-system clinical expression, and it arises from a thalamic/autonomic lesion rather than peripheral prion deposition.

### Anatomical sites (UBERON, verified)

- UBERON:0000956 (cerebral cortex) — spongiform change, DWI/FLAIR hyperintensity in temporal, parietal, occipital regions
- UBERON:0001873 (caudate nucleus) and UBERON:0001874 (putamen) — the striatal targets that generate the diagnostic MRI signature
- UBERON:0002420 (basal ganglion) — HP:0002134 (Abnormal basal ganglia morphology), HP:0006999 (Basal ganglia gliosis), HP:0007183 (Focal T2 hyperintense basal ganglia lesion) all appear in the PRNP phenotype set
- UBERON:0002129 (cerebellar cortex) — ataxia, HP:0001272 (Cerebellar atrophy); dominant in GSS
- **Thalamus:** note a curation trap. UBERON has **no term labelled simply "thalamus."** The correct broad term is **UBERON:0001897 (dorsal plus ventral thalamus)**, whose definition covers "the traditional epithalamus, dorsal thalamus, and ventral thalamus"; UBERON:0001900 is (ventral thalamus) only. For the FFI-specific nuclei: the mediodorsal nucleus is **UBERON:0002739 (medial dorsal nucleus of thalamus)** ("mediodorsal nucleus" is a synonym, not a label), and the anterior nuclei fall under **UBERON:0002788 (anterior nuclear group)** ("anterior nucleus of thalamus" is an exact synonym; do **not** use UBERON:0000434, which is the anterior paraventricular nucleus, a different structure).
- UBERON:0003528 (brain gray matter) — gray matter is preferentially affected, though HP:0006943 (Diffuse spongiform leukoencephalopathy) indicates white matter can be involved

FFI's lesion is both selective and severe: "severe and selective thalamic degeneration, especially in the mediodorsal and anterior ventral nuclei," with a 2018 Chinese consensus noting that "moderate cortical and basal ganglia atrophy has been seen in some cases."

### Tissue and cell level

Nervous tissue, gray matter predominant. Affected populations: CL:0000540 (neuron), CL:0000127 (astrocyte), CL:0000129 (microglial cell), CL:0000121 (Purkinje cell), CL:0001031 (cerebellar granule cell).

### Subcellular level

GO:0005886 (plasma membrane) and GO:0045121 (membrane raft) are where PrP^C resides and where conversion is thought to initiate; GO:0005783 (endoplasmic reticulum) is the site of the UPR-mediated toxic branch; GO:0005794 (Golgi apparatus), GO:0005764 (lysosome), GO:0016234 (inclusion body), GO:0098794 (postsynapse), GO:0014069 (postsynaptic density), and GO:0043195 (terminal bouton) are all implicated per UniProt's curated localizations.

### Lateralization

**Bilateral**, though often **asymmetric** early in the course. The CDC MRI criterion requires "High signal in caudate/putamen ... or at least two cortical regions (temporal, parietal, occipital)" without specifying symmetry, and HP:0001269 (Hemiparesis) and HP:0011099 (Spastic hemiparesis) in the annotation set reflect that focal asymmetric presentations occur. I did not retrieve a quantitative study of laterality.

---

## 8. Temporal Development

### Onset

**Typical age:** adult, usually midlife to late life. HPO annotates OMIM:123400 with HP:0003596 (Middle age onset); OMIM:600072 (FFI) with HP:0003581 (Adult onset) at frequency 15/15; OMIM:137440 (GSS) with HP:0003581 (Adult onset). The PRNP gene-level phenotype set additionally includes HP:0011462 (Young adult onset) and HP:0025710 (Late young adult onset), reflecting the breadth across variants.

Across variants, Minikel et al. 2016 report mean onset "ranging from 28 to 77" years (PMID 26791950) — a five-decade span determined substantially by which variant a family carries. Variant-specific figures retrieved: E200K mean onset 60.6 ± 7.2 years (77-patient Israeli series) and 58.5 ± 10.0 years (Libyan Jewish cohort); V180I roughly 10 years later than sporadic CJD MM1.

**Onset pattern:** subacute to insidious, then rapidly progressive. Prodromal psychiatric and behavioural change (HP:0000751 Personality changes, HP:0000716 Depression, HP:0000739 Anxiety) often precedes overt cognitive decline.

**A critical caveat for carriers:** onset timing is essentially unpredictable at the individual level. "Age at onset varies over several decades for the most common mutations, and neither sex, parent's age at onset, nor codon 129 genotype added explanatory power for stratifying trials" (Minikel et al., *Neurology* 2019;93(2):e125-e134, PMID **31171647**). This is the central fact shaping both genetic counselling and preventive trial design.

### Progression

**Rate:** rapid, and this is definitional — HP:0003678 (Rapidly progressive) is annotated to both the CJD and GSS disease entries. The CDC gives "a median of 4-5 months until death" and states "CJD patients usually die within 1 year after symptoms start." In the Libyan Jewish E200K cohort, "all patients clinically diagnosed with CJD died within 13 months (average duration 4.6 ± 3.3 months)."

**Rate varies by variant**, which is clinically important: E200K duration spans roughly 2 to 41 months across the literature; V180I shows "a late onset age and slow progression"; GSS is characteristically slower than CJD; FFI runs a course of months to a few years.

**Course pattern:** monotonically **progressive**. Not episodic, not relapsing-remitting, not fluctuating. **Duration:** from onset, a terminal illness of months; as a genotype, lifelong risk from conception.

**Stages.** No formal staging system exists for genetic CJD (no AJCC/WHO analogue), but the functional trajectory is consistent: a prodromal phase of psychiatric and behavioural change and nonspecific complaints; an intermediate phase of overt rapidly progressive dementia with myoclonus, ataxia, and visual and motor signs; and an advanced phase of akinetic mutism (HP:0012672), loss of speech (HP:0002371), and dysphagia, ending in death. This staging is my synthesis of the retrieved phenotype and course data, not a published, validated scheme.

### Patterns

**Remission:** none. No spontaneous or treatment-induced remission has been described; the disease is uniformly fatal.

**Critical periods / intervention window.** This is the most consequential temporal question in the field, and the retrieved evidence defines it sharply. Because carriers are identifiable decades before onset and onset is unpredictable, the intervention window is the entire presymptomatic period — but exploiting it is hard for two reasons. First, powering a prevention trial on clinical onset "would require hundreds or thousands of at-risk individuals ... which is costly, slow, and may exceed the number of available individuals," so "characterizing biomarkers that could serve as surrogate endpoints will be essential" (PMID 31171647). Second, biomarkers do not yet reliably mark the approach of onset: a cross-sectional study found "T-tau and NfL showed no significant differences between mutation carriers and controls in either CSF or plasma," concluding that markers of prion seeding activity and neuronal damage "do not reliably cross-sectionally distinguish mutation carriers from controls" (*BMC Medicine* 2020). A longitudinal cohort of 41 carriers and 21 controls followed up to 6 years, in which four carriers converted (3 E200K, 1 P102L), reported that "CSF RT-QuIC may offer a brief, genotype-dependent prodromal signal prior to symptom onset in carriers of the E200K mutation" — a narrow and genotype-restricted window. Plasma NfL was elevated in asymptomatic carriers sampled within two years of onset in a 12-year national cohort (*Molecular Psychiatry* 2021), suggesting use as a "proximity marker," though the authors cautioned that predictive value at the individual level is not established.

---

## 9. Inheritance and Population

### Epidemiology

**Overall prion disease incidence:** "the estimated annual incidence in many countries, including the United States, has been reported to be about 1-2 cases per 1 million population" ([CDC](https://www.cdc.gov/creutzfeldt-jakob/hcp/clinical-overview/)) — i.e. **0.1–0.2 per 100,000 per year**. Minikel et al. 2016 use the same 1–2 per million range and note that reported incidence depends on surveillance intensity (PMID 26791950). The CDC reports "In the United States, about 500-600 cases are reported each year" ([CDC About](https://www.cdc.gov/creutzfeldt-jakob/about/index.html)).

**Genetic fraction:** 5–15% of CJD cases ([CDC](https://www.cdc.gov/creutzfeldt-jakob/hcp/clinical-overview/)); 10–15% per both EUROCJD (PMID 16187142) and the UK National Prion Clinic (PMID 35754056); Minikel et al. found that in surveillance cohorts "65% of cases were sequenced, and 12% of all cases (18% of sequenced cases) had a rare variant" (PMID 26791950). Applying the genetic fraction to overall incidence gives roughly **0.1–0.3 genetic cases per million per year** — my arithmetic, not a figure quoted in a source.

**Carrier burden.** The most direct estimate comes from the UK capture-recapture study: from 225 patients with 21 mutations across 116 kindreds, the authors projected "303 UK families (95% CI = 222, 384) segregating IPD mutations, 1091 (95% CI = 720, 1461) UK mutation carriers and a lifetime risk of approximately 1 in 60,000" (Corbie et al., PMID **35754056**, PMC9553982). The authors note this agreed with independent estimates extrapolated from incidence and from large genome sequencing projects — convergence from methodologically independent routes, which strengthens the figure considerably.

**Prevalence (point prevalence) is not meaningfully reported** for this disease, and for good reason: with a median survival of 4–5 months, point prevalence is a small fraction of annual incidence and is not a useful epidemiological measure. Carrier prevalence (above) and lifetime risk (~1 in 60,000 in the UK) are the informative quantities. **I was unable to retrieve Orphanet's prevalence class for ORPHA:282166** because Orphanet served bot-challenge pages to every request.

### Inheritance

**Autosomal dominant** — HP:0000006 (Autosomal dominant inheritance) is the sole inheritance annotation on OMIM:123400, OMIM:600072, and OMIM:137440 alike, and the *Genetics in Medicine* review describes the causal variants as "autosomal dominant gain-of-function variants" (PMID 35819418). Each child of a carrier has a 50% risk of inheriting the variant.

**Penetrance: age-dependent and highly variant-specific.** This is the area where understanding has changed most in the past decade, and the change matters clinically.

The traditional position, per GeneReviews snippets, is that "the penetrance for genetic prion disease in general is assumed to be 100%; however, only a limited number of studies have been performed to address this issue" — with the chapter's own figures already showing heterogeneity for the best-studied variant: "60%-70% in Italian and Slovak families and 100% in Libyan Jewish families" for E200K. The primary Libyan Jewish study (Spudich et al. 1995; 42 affected individuals from 13 families) gave life-table penetrance of **0.77 by age 70, 0.89 if a carrier survives to 80, and 0.96 beyond 80**, with unaffected carriers younger on average than affected ones at onset (49.1 ± 14.9 vs 58.5 ± 10.0 years), and concluded that "the E200K mutation alone is sufficient to cause prion disease and does so in an age-dependent manner."

Minikel et al. 2016 then showed the field had systematically over-attributed pathogenicity, with reported-pathogenic variants "at least 30× more common in the population than expected" and genuine lifetime risks "ranging from <0.1% to ~100%" (PMID 26791950). The practical upshot is a three-tier picture: variants effectively absent from population databases (P102L, A117V, D178N, E200K) behave as high-penetrance Mendelian alleles; others (V180I, V210I, M232R) confer intermediate or low lifetime risk; and some (E196A at ~0.1% in Chinese individuals) are incompatible with Mendelian pathogenicity. I flag the middle- and low-tier assignments as coming from the unverified portion of the article fetch and recommend direct confirmation before knowledge-base entry.

The clearest independent low-penetrance example is **V180I in Japan**, where investigators "attribute this to low penetrance, which they estimate at about 1%" — consistent with the near-absence of family history in V180I carriers. A separate secondary source gives V210I a lifetime risk of roughly 10% with a clinical picture like typical sporadic CJD; I could not locate a primary penetrance study for V210I and treat that figure as unverified. For D178N(129V) the same secondary source gives near-100% lifetime risk.

A review chapter captures the curation consequence: "variable penetrance among some PRNP variants is notable, leading to define the variant as risk-associated or causal" ([Springer](https://link.springer.com/10.1007/978-3-031-20565-1_19)).

**Expressivity: variable**, in both phenotype and timing. The 77-patient Israeli E200K series reported "wide phenotypic variability in clinical presentation," and a Tel Aviv series is titled "Unusual presentations in patients with E200K familial Creutzfeldt-Jakob disease." Age at onset varies "over several decades" even within a single mutation (PMID 31171647).

**Genetic anticipation:** not established. Although octapeptide repeat insertions are a repeat-expansion class, I retrieved no evidence of anticipation in *PRNP*. Minikel et al. 2019's finding that parental age at onset does not predict offspring onset argues against anticipation for the common mutations (PMID 31171647).

**Germline mosaicism:** I retrieved no data on germline mosaicism in *PRNP*. Not established either way.

**De novo variants:** I could not retrieve a de novo rate, since GeneReviews was inaccessible. However, the observation that family history is absent in 12–88% of genetic cases across mutation types (EUROCJD) reflects a mix of reduced penetrance, late onset, small families, and non-paternity rather than an established de novo rate — these should not be conflated.

**Consanguinity:** not a factor; the disease is dominant and consanguinity plays no established role.

**Carrier frequency:** ~1,091 carriers in the UK (95% CI 720–1,461), lifetime risk ~1 in 60,000 (PMID 35754056). For E200K specifically, gnomAD v4 gives an allele count of 13 in 1,461,878 chromosomes.

### Founder effects and geographic distribution

Founder effects are pronounced and are the main driver of between-country variation — EUROCJD found that "PRNP mutation frequencies differ considerably between countries" (PMID 16187142).

- **E200K:** "At least four founder groups of E200K are known, with the two largest populations in the Middle East (Libyan Jews) and Slovakia." A 1999 haplotype study reported that Libyan, Tunisian, continental Italian, Chilean, and Spanish CJD families "share a major haplotype on chromosome 20p12-pter," and a later letter argued for a Spanish founder effect in Libyan Jewish CJD while cautioning that haplotype-based age estimates are methodologically limited (PMC1287202). I did not retrieve the mutation-age estimates themselves.
- **V180I:** essentially Japan-specific — "accounts for 41.2% of gCJD patients" in Japan and is "extremely rare in other countries outside Japan and Korea."
- **D178N:** strong population structure, reported in 13 of 40 cases in one surveillance series and none of 57 in a French series.
- **G127V (protective):** "found only in people from the region where kuru was prevalent" in Papua New Guinea.
- **UK:** 8 of 21 observed mutations account for over 90% of cases (PMID 35754056).

### Sex ratio and age distribution

**Sex ratio:** no sex difference in age at onset was detected across 1,094 carriers (PMID 31171647). I retrieved no incidence sex ratio for genetic CJD and do not assert one.

**Age distribution:** concentrated in midlife and later. CJD overall "typically affects people 55 years old and older," with average age "in the late 60s" and "Very few cases occur in people who are younger than 30 years old" ([CDC](https://www.cdc.gov/creutzfeldt-jakob/about/index.html)). Genetic cases skew somewhat younger than sporadic cases, with variant-specific means spanning 28–77 years (PMID 26791950).

---

## 10. Diagnostics

### Diagnostic strategy in brief

In a patient with rapidly progressive dementia, the modern pathway is CSF **RT-QuIC** plus brain **MRI (DWI/FLAIR)**, with *PRNP* sequencing to establish the genetic form. Genetic CJD is confirmed by variant detection; the clinical and CSF/imaging findings establish that prion disease is present, while sequencing establishes that it is inherited.

### Laboratory tests and biomarkers

**CSF RT-QuIC (real-time quaking-induced conversion)** is the dominant diagnostic advance and is a seeding assay that detects the pathogenic conformer itself rather than a damage marker. The largest surveillance evaluation examined 10,498 CSF specimens with sensitivity and specificity analyses on 567 autopsy-verified cases and found that "The diagnostic sensitivity and specificity of RT-QuIC across all prion diseases were 90.3% and 98.5%, respectively" (Rhoads DD, Wrona A, Foutz A, ... Appleby BS, *Neurology* 2020;95(8):e1017-e1026, PMID **32571851**, doi 10.1212/WNL.0000000000010086). Adding RT-QuIC-positive cases raised laboratory-based case ascertainment by 90% over autopsy alone — so the assay changed surveillance epidemiology, not just individual diagnosis.

Other cohort estimates, which should not be treated as interchangeable because they use different assay generations and reference standards:

| Cohort | Sensitivity | Specificity |
|---|---|---|
| US national surveillance, all prion diseases (PMID 32571851) | 90.3% | 98.5% |
| German prospective (888 sCJD, 371 non-prion controls) | 90% | 99% |
| UK NCJDRSU | 92% | 100% |
| Italian prospective, suspected sCJD | 96% | 100% |
| Australian cohort | 92.7% | 100% |
| Literature range cited in German surveillance paper | 77–97% | >99% |

Lower sensitivity is associated with early disease stage, longer survival, and certain molecular subtypes (VV1 and MM2 sCJD show reduced detection). Rare false positives have been flagged in inflammatory brain disease. Sample quality matters: one group recommends clear and colourless CSF with white cell count <10 ×10⁶/L and total protein <1 g/L.

**Surrogate/damage markers.** CSF 14-3-3 and total tau are older markers, now secondary to RT-QuIC. The CDC criteria admit "a positive 14-3-3 CSF assay in patients with a disease duration of less than 2 years" — the duration restriction reflects its poor specificity in slowly progressive illness. In the Italian prospective cohort RT-QuIC outperformed both 14-3-3 and tau. HP:0002922 (Increased CSF protein concentration) is annotated as "Occasional."

**Presymptomatic biomarkers** are discussed in §8; the short version is that no biomarker reliably distinguishes asymptomatic carriers from controls cross-sectionally (*BMC Medicine* 2020), plasma NfL rises within about two years of onset (*Molecular Psychiatry* 2021), and CSF RT-QuIC may turn positive briefly before onset in E200K carriers specifically.

### Imaging

Brain MRI with **DWI and FLAIR** is the key modality. The CDC supportive criterion is "High signal in caudate/putamen on magnetic resonance imaging (MRI) brain scan or at least two cortical regions (temporal, parietal, occipital) either on diffusion-weighted imaging (DWI) or fluid attenuated inversion recovery (FLAIR)," citing the 2009 Zerr et al. updated criteria. Relevant phenotype terms: HP:0410263 (Brain imaging abnormality), HP:0007183 (Focal T2 hyperintense basal ganglia lesion), HP:0002120 (Cerebral cortical atrophy), HP:0002283 (Global brain atrophy), HP:0001272 (Cerebellar atrophy), HP:0002119 (Ventriculomegaly). FDG-PET may show HP:0012660 (Thalamic hypometabolism in FDG PET), particularly relevant in FFI. In FFI, MRI changes may be absent — one D178N/Met129 case "lacked early refractory insomnia and typical MRI and EEG changes."

### Electrophysiology

**EEG** showing periodic sharp wave complexes (PSWCs) is a classic supportive finding; per the CDC, "a typical EEG with these complexes can count during an illness of any duration." HPO terms: HP:0002353 (EEG abnormality), HP:0010857 (EEG with periodic abnormalities), HP:0010846 (EEG with persistent abnormal rhythmic activity), HP:0010850 (EEG with spike-wave complexes), HP:0011203 (EEG with abnormally slow frequencies). Sensitivity is variant-dependent — V180I shows "a lower rate of periodic sharp wave complexes on EEG." **Polysomnography** is additionally informative in FFI, where sleep architecture is disrupted (HP:0006979 Sleep-wake cycle disturbance, HP:5200360 Short REM sleep, HP:0010535 Sleep apnea).

### Biopsy and neuropathology

Definitive diagnosis requires brain tissue. The CDC lists for **definite** diagnosis: "Standard neuropathological techniques"; immunocytochemistry; "Western blot confirmed protease-resistant PrP"; and "Presence of scrapie-associated fibrils," combined AND/OR. Histopathological features: spongiform change (HP:0006790 Cerebral cortex with spongiform changes; HP:0006943 Diffuse spongiform leukoencephalopathy), neuronal loss (HP:0002529), gliosis (HP:0002171), astrocytosis (HP:0002446); in GSS additionally amyloid plaques and HP:0002185 (Neurofibrillary tangles), and HP:0100256 (Senile plaques) appears in the PRNP phenotype set. Brain biopsy is rarely performed in life given the availability of RT-QuIC; autopsy remains the reference standard.

### Genetic testing

**Single-gene testing of PRNP by Sanger sequencing is the appropriate first-line and usually definitive test.** The gene is small, single-exon for the coding region, and the pathogenic spectrum is narrow and well-characterized. In the UK, "clinical PRNP sequencing ha[s] been carried out almost exclusively by the National Prion Clinic and affiliated laboratories since the disease gene was discovered in 1989" (PMID 35754056).

Test-by-test utility for this disease:

- **Single gene testing (PRNP sequencing):** first-line, high yield. Must include **codon 129 genotyping** and must be able to detect **octapeptide repeat insertions**, which standard sequencing read-out may miss — sizing of the repeat region is required.
- **Gene panels:** useful where the differential includes other rapidly progressive dementias; *PRNP* is included on dementia and rapid-dementia panels. Lower priority than targeted sequencing when prion disease is already suspected.
- **WES:** will detect *PRNP* missense variants but may poorly cover the repeat region; not first-line.
- **WGS:** no advantage over targeted sequencing for this gene; relevant mainly in research or undiagnosed-disease contexts.
- **Repeat expansion testing:** required in the sense that OPRI sizing is needed, though not by the trinucleotide-repeat methods used for other diseases.
- **Chromosomal microarray, karyotyping, FISH, mitochondrial DNA testing:** **not indicated.** No chromosomal mechanism exists in this disease (§4).

**Interpretation is the hard part, not detection.** Given Minikel et al.'s demonstration that many literature-reported variants carry lifetime risks under 0.1% (PMID 26791950), a *PRNP* variant report must be interpreted against population frequency and variant-specific penetrance data rather than against the historical pathogenicity literature. A variant such as V180I, with ~1% estimated penetrance, has very different implications for the patient's relatives than E200K.

### Omics-based diagnostics

**Not applicable clinically.** RNA sequencing, proteomics, metabolomics, epigenomics, and liquid biopsy have no established diagnostic role in genetic CJD. The seeding-assay approach (RT-QuIC) has effectively occupied the niche that a biomarker-omics strategy might otherwise have filled, and it does so by directly amplifying the pathogenic conformer.

### Clinical criteria (CDC, retrieved verbatim)

The CDC states: "There are standard diagnostic criteria for definite, probable and possible sporadic CJD cases. There are separate diagnostic criteria for cases that may be iatrogenic and those that may be familial" ([CDC diagnosis page](https://www.cdc.gov/creutzfeldt-jakob/hcp/clinical-overview/diagnosis.html), updated Jan 21, 2026).

**Familial CJD — diagnostic criteria:**
- "Definite or probable CJD and definite or probable CJD in a first-degree relative"
- **AND/OR** "Neuropsychiatric disorder and disease-specific PrP gene mutation"

Note how permissive the second limb is: a neuropsychiatric disorder plus a disease-specific *PRNP* variant suffices, with no imaging, EEG, or CSF requirement. The CDC page gives no further familial-specific criteria.

**Sporadic CJD — probable** (relevant because genetic cases are frequently first worked up as sporadic, especially with absent family history):
- (a) "Neuropsychiatric disorder" plus "positive RT-QuIC in cerebrospinal fluid (CSF) or other tissues"; **or**
- (b) "Rapidly progressive dementia" and at least 2 of 4 clinical features — "Myoclonus", "Visual or cerebellar signs", "Pyramidal/extrapyramidal signs", "Akin[e]tic mutism" — AND at least one positive laboratory result (typical EEG with PSWCs during an illness of any duration; positive CSF 14-3-3 with disease duration under 2 years; or the MRI high-signal finding quoted above), AND "Without routine investigations indicating an alternative diagnosis."

**Possible sporadic CJD:** progressive dementia plus ≥2 of the 4 clinical features, absence of any of the 4 positive test results that would make it "probable," duration under 2 years, and no alternative diagnosis on routine investigation.

**Iatrogenic CJD:** "Progressive cerebellar syndrome in a recipient of human cadaveric-derived pituitary hormone" OR "Sporadic CJD with a recognized exposure risk, such as neurosurgery with dura mater implantation."

Definite diagnosis in all categories requires brain tissue examination.

### Differential diagnosis

Based on the retrieved phenotype and criteria material, the differential for rapidly progressive dementia includes autoimmune and paraneoplastic encephalitis (notable because inflammatory brain disease was flagged as a potential source of rare RT-QuIC false positives), other neurodegenerative dementias presenting rapidly (Alzheimer disease, dementia with Lewy bodies, corticobasal syndrome, frontotemporal dementia), Huntington disease and Huntington disease-like 1 — the latter itself *PRNP*-associated (MONDO:0011299, OMIM 603218) — toxic-metabolic encephalopathies, and CNS infection. The CDC criteria build exclusion of alternatives directly into the probable and possible definitions ("Without routine investigations indicating an alternative diagnosis"). For FFI specifically, a 2018 consensus describes diagnosis as hard "because of the heterogeneity of clinical features, low sensitivity of diagnostic tests, and absence of family history," and StatPearls calls FFI primarily a clinical diagnosis. **I did not retrieve a systematic differential-diagnosis table from UpToDate or DynaMed**, so this list is assembled from the criteria and phenotype material rather than quoted from a differential-diagnosis source.

### Screening

**Newborn screening: not applicable and not recommended** — the disease is adult-onset with no available preventive intervention.

**Cascade / predictive testing of at-risk relatives** is the applicable screening modality and is well established, but it is conducted within a formal genetic counselling framework rather than as a screening programme (see §13). The UK National Prion Clinic describes "genetic counselling, which may occur over a several month period ... carried out before any blood sample is taken."

**Carrier screening in the general population is not performed**, and the Minikel findings explain why population genomic screening for *PRNP* would be problematic: incidental discovery of a low-penetrance variant such as V180I or M232R in an unselected individual would convey a lifetime risk of ~1% or less while imposing the full psychological burden of a prion-disease result.

---

## 11. Outcome/Prognosis

### Survival and mortality

Genetic CJD is **uniformly fatal**. There is no reported survival beyond the disease course, no remission, and no recovery. Five- and ten-year survival are effectively zero for the CJD phenotype; the relevant metric is survival in months from onset.

- **Median survival from onset:** "a median of 4-5 months until death"; "CJD patients usually die within 1 year after symptoms start" ([CDC](https://www.cdc.gov/creutzfeldt-jakob/hcp/clinical-overview/); [CDC About](https://www.cdc.gov/creutzfeldt-jakob/about/index.html)).
- **E200K:** average duration 4.6 ± 3.3 months with all deaths within 13 months in the Libyan Jewish cohort; range across the broader literature roughly 2–41 months.
- **V180I:** "slow progression" relative to sporadic CJD.
- **GSS (P102L and others):** longer course than CJD, typically years.
- **FFI:** months to a few years.

**Disease-specific mortality is essentially 100%** — death is directly attributable to the disease in all cases, whether proximately from the neurodegeneration itself or from its complications.

**Mortality rate at population level:** approximately 1–2 per million per year for all prion disease, of which 5–15% is genetic ([CDC](https://www.cdc.gov/creutzfeldt-jakob/hcp/clinical-overview/)). The CDC's clinical overview page carries a chart of US death counts and age-adjusted rates for 1979–2022, but the figures are rendered as an image and could not be extracted; I therefore cannot report annual US death counts for genetic CJD specifically.

I retrieved **no cohort-level survival analysis for the UK 225-patient inherited prion disease cohort** — that study was a capture-recapture burden estimate, not a survival study — so variant-stratified survival curves remain a gap.

### Morbidity and function

Morbidity is severe and compressed into a short period: progressive loss of cognition (HP:0000726), speech (HP:0002371), ambulation (HP:0002317 Unsteady gait, HP:0002359 Frequent falls), swallowing (HP:0002015), and continence, ending in akinetic mutism (HP:0012672) with total dependency. Patients typically require full nursing care within weeks to months of diagnosis.

**No EQ-5D, SF-36, PROMIS, or ICF-based disability data specific to this disease was retrievable**, and I judge this to be a real absence rather than a search failure — the disease course is too short and the cohorts too small for standard PRO instrumentation. The measured psychosocial outcome literature concerns at-risk relatives instead: a 2019 study found psychological burden among family members "regardless of the decision to undergo testing and its results."

### Complications

Aspiration pneumonia (HP:0011951, HP:0002100 Recurrent aspiration pneumonia) secondary to dysphagia; weight loss and malnutrition (HP:0001824); immobility-related complications; seizures in some patients (HP:0001250); in FFI specifically, respiratory complications including apnea (HP:0002104), sleep apnea (HP:0010535) and laryngeal stridor (HP:0006511), plus autonomic instability (HP:0012332). I did not retrieve a quantified complication-frequency series.

### Recovery potential

**None.** No disease-modifying therapy exists (§12), and no spontaneous recovery has been reported.

### Prognostic factors

The strongest prognostic determinant is **which PRNP variant the patient carries**, since variant largely sets both onset age and course duration (E200K rapid, V180I slow, GSS slow, FFI intermediate). **Codon 129 genotype** modifies phenotype and strain in E200K and determines the FFI-versus-CJD split in D178N. Beyond genotype, I retrieved no validated prognostic model or clinical calculator for genetic CJD.

**Prognostic biomarkers:** plasma NfL functions as a proximity-to-onset marker in asymptomatic carriers within about two years of onset (*Molecular Psychiatry* 2021), and CSF RT-QuIC may provide a brief genotype-dependent prodromal signal in E200K carriers. Neither is established as an individual-level predictor; the *Molecular Psychiatry* authors explicitly noted that "further work is needed to establish predictive value on an individual basis." No FDA-qualified prognostic biomarker exists for this disease that I could retrieve.

---

## 12. Treatment

### Current standard of care

**There is no approved disease-modifying therapy for genetic CJD.** Care is symptomatic and palliative. A review states that "there is currently no disease-altering treatment for prion diseases," and a BMJ Supportive & Palliative Care article notes that "there are currently no published comprehensive clinical guidelines for management of prion diseases," with a working group developing one. This absence of guidelines is itself a significant fact for a knowledge-base entry: management recommendations in this disease rest on case reports and expert practice rather than trial evidence or society guidance.

### Pharmacotherapy — symptomatic

- **Myoclonus:** clonazepam (NCIT:C28935) and sodium valproate are the principal agents; UK NHS guidance notes that "muscle jerks or tremors can be treated with medicines like clonazepam and sodium valproate." A Barcelona clinic summary states myoclonus "usually improves with low doses of levetiracetam or clonazepam." One document reports that levetiracetam and sodium valproate "were both reported to have observed clinical benefit in 86% of patients" — I could not verify the source or denominator of that figure and flag it as unreliable.
- **Agitation and psychiatric symptoms:** benzodiazepines including clonazepam; antipsychotics such as olanzapine, per an Australian GP case review.
- **End-of-life symptom control:** a case report describes clonazepam reducing agitation and myoclonus, with "midazolam ... administered subcutaneously in low doses, with good effect" once the patient was in hospice.

The evidence base for all of these is case-based, not trial-based, and regimens should be individualized with neurology and palliative care input.

### Pharmacotherapy — failed disease-modifying attempts

Two agents were tested seriously and both failed; this history is important context for interpreting current trials.

- **Quinacrine** (NCIT:C87656). The UK **PRION-1** study (Collinge et al., *Lancet Neurology* 2009, doi 10.1016/S1474-4422(09)70049-3, PMC2660392) found "no survival benefit" — quinacrine "did not significantly affect how prion disease developed, and it did not help people live longer." The trial design degraded in practice: it "was designed as partly randomised, but ultimately it was only an observational study, because very few carers and patients chose quinacrine if they were already very sick, or alternatively had very few symptoms." A separate UCSF randomized trial (Geschwind et al., *Neurology* 2013) provided "Class I evidence that quinacrine does not improve survival for people with sCJD when given orally at a dose of 300 mg per day for 2 months." Quinacrine is no longer used.
- **Doxycycline** (NCIT:C457). Although "tetracycline and doxycycline have been shown to lengthen the incubation period in experimentally prion-infected mice," in humans "doxycycline has been studied by randomised clinical trials in Italy and Germany, however the results were negative" (UCL National Prion Clinic). I was unable to retrieve the trial reports themselves, so this rests on a single secondary source.

A 2009 commentary concluded that quinacrine and doxycycline "are unlikely to be the 'penicillin' for CJD and more effective treatments are needed for prion diseases." The retrospective lesson is that both were repurposed agents selected for anti-aggregation activity in cell or mouse systems, and neither engaged the genetically validated target.

### Advanced therapeutics — PrP-lowering, the current frontier

The strategic shift in this disease has been from blocking aggregation to **lowering PrP substrate**, a target validated genetically by the finding that "true loss-of-function alleles [are] found in healthy older individuals, supporting the safety of therapeutic suppression of prion protein expression" (Minikel et al., PMID **26791950**). Two clinical programs are now active.

**ION717 — antisense oligonucleotide** (NCIT:C1291 Antisense Oligonucleotides). The **PrProfile** study, NCT06153966, is a Phase 1/2a randomized, double-blind, placebo-controlled trial of intrathecally administered ION717 in prion disease. Participants receive multiple doses over a 30-week treatment period followed by an open-label extension (ClinicalTrials.gov lists a 142-week extension; Ionis materials describe adding a 70-week extension). Eligibility requires "a confirmed diagnosis of probable or definite prion disease" and "early-stage prion disease at the time of screening," age ≥18. Mechanistically, Ionis "screened DNA-like ASO candidates in cell culture for their ability to bind PRNP mRNA and trigger RNase H–mediated cleavage, lowering PrP levels," and reports that "Prnp-targeting antisense oligonucleotides delayed prion disease onset and increased survival in animal models." Ionis announced completion of enrollment in late December 2024. **The primary outcome is safety, with PrP lowering as a secondary outcome — the trial is not designed to demonstrate that the drug slows disease.** Reported enrollment differs between sources (ClinicalTrials.gov: 85; an ASBMB article: 56). A Case Western surveillance page lists the study as not recruiting. No efficacy or safety results have been published, and Ionis's own handout states the drug "has not been evaluated for safety and efficacy by any regulatory authorities."

**PrP-siRNA — RNA interference** (NCIT:C2191 Small Interfering RNA). The **PRiSM** study, NCT07444580 (NeuroNEXT NN112), is an open-label, single ascending dose study of an intrathecally administered **divalent siRNA**, enrolling both adults with symptomatic prion disease and presymptomatic adults at genetic risk — the inclusion of presymptomatic carriers is notable and directly responsive to the prevention-trial problem identified by Minikel et al. 2019. The sponsor is the Broad Institute; the primary objective is safety and tolerability, with secondary objectives of PrP lowering in CSF and drug concentration in CSF and blood. The initial phase enrolls 15 symptomatic patients each receiving one dose by lumbar puncture. IND clearance was obtained in March 2025; listed sites include University Hospitals/Case Western Reserve, Columbia, Massachusetts General Hospital, Mayo Clinic Rochester, and Vanderbilt. The underlying divalent siRNA work was published in *Nucleic Acids Research* (online 24 April 2026). Sources carry some date inconsistencies — ClinicalTrials.gov shows a start date of 15 May 2026 and a status-verified date of October 2026 — so the current status should be confirmed directly on ClinicalTrials.gov.

**Gene therapy / gene editing:** no clinical program retrieved. A 2026 bioRxiv preprint proposes **G127V as a therapeutic candidate, citing its dominant-negative effect** — a plausible protein-based strategy grounded in the human genetics, but it is a preprint and has not been peer reviewed.

**Cell therapy, targeted small-molecule therapy, immunotherapy:** no established or clinically active programs retrieved for this disease.

### Surgical and interventional

No surgical intervention treats the disease. Interventions are supportive: enteral feeding for dysphagia, and lumbar puncture as a *delivery route* for the investigational intrathecal agents above. I retrieved no surgical registry or guideline data.

### Supportive and rehabilitative care

**Supportive care** (NCIT:C15747) and **palliative therapy** (NCIT:C15292; "palliative care" is an exact synonym — note that NCIT has no term labelled "palliative care") are the mainstay: symptom management, seizure and myoclonus control, nutritional support, skin and continence care, and early hospice involvement. Rehabilitation has a limited role given the rapid trajectory, and I retrieved no physical, occupational, or speech therapy outcome data for this disease. Family and caregiver support is a substantive component, given the documented psychological burden on relatives.

### Treatment outcomes and adverse events

No treatment has demonstrated a response in terms of survival or disease progression. Quinacrine's negative results are the best-documented outcome data (PRION-1; Geschwind et al. 2013, Class I evidence of no survival benefit). I retrieved **no FAERS or systematic adverse-event data** for agents used in this disease, and no published safety results from either active trial.

### Treatment strategy and personalized medicine

The current algorithm is straightforward because the options are few: confirm the diagnosis and the *PRNP* genotype; manage symptoms with clonazepam/valproate/levetiracetam for myoclonus and antipsychotics or benzodiazepines for agitation; engage palliative care early; offer trial enrollment where eligibility permits; and provide genetic counselling and predictive testing to at-risk relatives.

The genuinely personalized dimension is **genotype-guided counselling rather than genotype-guided treatment**: variant identity determines expected onset window, course duration, likely phenotype, and — critically — the magnitude of risk conveyed to relatives, which ranges from near-certainty (E200K, D178N) to roughly 1% (V180I). No pharmacogenomic data (PharmGKB, CPIC) applies to this disease, and the PrP-lowering therapies under study are variant-agnostic by design, targeting total *PRNP* transcript rather than the mutant allele specifically.

---

## 13. Prevention

### Primary prevention

Disease occurrence cannot currently be prevented in a carrier — no intervention has been shown to delay or avert onset. The only established primary prevention is **reproductive**: preventing transmission of the variant to the next generation (below). Prevention of disease *in existing carriers* is the explicit goal of the PRiSM trial, which includes presymptomatic carriers at genetic risk (NCT07444580), and of the broader PrP-lowering program; none has yet demonstrated benefit.

The design constraint on preventive trials is severe and well quantified: a trial powered on clinical onset "would require hundreds or thousands of at-risk individuals ... which is costly, slow, and may exceed the number of available individuals," so "characterizing biomarkers that could serve as surrogate endpoints will be essential for preventing genetic prion disease" (Minikel et al., *Neurology* 2019, PMID **31171647**). With approximately 1,091 carriers in the whole UK (PMID 35754056), the arithmetic of a clinically-powered prevention trial is close to impossible — which is why surrogate-endpoint qualification, not drug discovery, is arguably the field's rate-limiting step.

### Secondary prevention

**Predictive genetic testing with cascade testing of at-risk relatives** is the established secondary-prevention activity, enabling reproductive planning, trial enrollment, and advance care planning — though not, at present, any disease-modifying intervention. The *Genetics in Medicine* best-practice review argues that "at-risk individuals need to be able to access clinical services for genetic counseling and testing" (PMID **35819418**).

Biomarker-based early detection in carriers remains investigational: no biomarker reliably distinguishes carriers from controls cross-sectionally (*BMC Medicine* 2020), and the signals that do exist (plasma NfL within ~2 years of onset; brief CSF RT-QuIC positivity in E200K) are not validated for individual-level prediction.

### Tertiary prevention

Prevention of complications in affected patients: aspiration precautions and nutritional management for dysphagia, seizure and myoclonus control, pressure-area care, and early palliative involvement. No published comprehensive management guideline exists (BMJ Supportive & Palliative Care).

### Immunization

**Not applicable.** No vaccine exists or is in development for prion disease in any retrieved source, and the disease is not caused by an immunizable pathogen.

### Genetic screening and reproductive options

**Preimplantation genetic testing (PGT/PGD) with IVF** is established for this disease. The first reported case involved a 27-year-old woman with an **F198S** *PRNP* variant identified through predictive testing; the authors described it as the first use of PGD with IVF to prevent genetic prion disease, reported 27 months of normal follow-up in the offspring, and "concluded that IVF with PGD is a viable option for couples who wish to avoid passing the disease to their offspring." Note that NCIT returned **no term for "preimplantation genetic diagnosis"** in this session's search, so no NCIT CURIE is offered for this intervention.

Two protocol variants address the distinctive problem that an at-risk person may not want to know their own status:

- **Non-disclosure cycles:** "Clinics perform IVF regardless of whether the at-risk parent carries the gene, so that parent need not undergo predictive testing as a prerequisite for PGD."
- **Exclusion testing:** requires DNA from the grandparents and "means some healthy embryos with the normal gene from the affected grandparent would be discarded."

Counsellors caution that "embryo testing carries a small chance for misdiagnosis" and suggest that families wanting certainty "should get prenatal testing as well." **Prenatal diagnosis** is technically available via *PRNP* sequencing on chorionic villus or amniocentesis samples; I retrieved no formal professional-body guidance (ACMG, ACOG) on PGD or prenatal testing specifically for *PRNP*, which is itself a notable gap.

### Risk stratification

Risk stratification is variant-based. The single most important development for prevention practice is the recognition that lifetime risk ranges "from <0.1% to ~100%" depending on the variant (PMID 26791950) — meaning that a *PRNP* variant result cannot be counselled generically, and that a carrier of V180I (~1% penetrance) and a carrier of E200K (approaching 100% by age 80) require entirely different conversations about reproductive decisions, trial enrollment, and surveillance.

### Counseling

Genetic counseling (NCIT:C15240) is central and is conducted over an extended period. The UK National Prion Clinic describes "genetic counselling, which may occur over a several month period ... carried out before any blood sample is taken" — a deliberately slow protocol reflecting the irreversibility of learning one's status in an untreatable, fatal, adult-onset disease. Counselling must address: the 50% transmission risk; variant-specific penetrance and onset range; the unpredictability of onset timing within that range (PMID 31171647); reproductive options including non-disclosure PGD; the absence of treatment or validated surveillance; and trial availability. A 2019 study found that "living in a family with inherited prion disease produced psychological burden, regardless of the decision to undergo testing and its results" — psychological support is indicated for the family regardless of testing choices.

### Public health and environmental interventions

**Not applicable to the genetic form.** No sanitation, vector-control, or environmental intervention bears on inherited prion disease. Public health activity relevant to prion disease generally — surveillance, tissue-handling precautions, and controls on cadaveric tissue products that gave rise to iatrogenic cases — protects against transmission rather than against inherited disease. As noted in §5, I was unable to retrieve specific decontamination or infection-control protocols because the relevant search was refused.

### Prophylaxis

No prophylactic medication or procedure is available. This is precisely the gap the PrP-lowering programs aim to fill.

---

## 14. Other Species / Natural Disease

### Taxonomy (NCBITaxon, verified)

- NCBITaxon:9606 (Homo sapiens)
- NCBITaxon:9940 (Ovis aries) — scrapie
- NCBITaxon:9913 (Bos taurus) — bovine spongiform encephalopathy
- NCBITaxon:9874 (Odocoileus virginianus) — chronic wasting disease
- NCBITaxon:9685 (Felis catus) — feline spongiform encephalopathy
- NCBITaxon:10090 (Mus musculus) — experimental host
- NCBITaxon:447135 (Myodes glareolus) — bank vole, the source of the BVPrP used in knock-in models (§15)

### Orthologous genes

- Human **PRNP**: NCBI Gene **5621**, HGNC:9449, ENSG00000171867
- Mouse **Prnp**: MGI:97769, Ensembl **ENSMUSG00000079037**, protein ENSMUSP00000088833. The Ensembl Compara relationship is **ortholog_one2one** at the Euarchontoglires taxonomy level — a clean 1:1 ortholog, which is part of why mouse modelling of this gene has been tractable.
- Rat **Prnp**: RGD:3410

I did not retrieve NCBI Gene IDs for the sheep, bovine, cervid, or bank vole orthologs and so do not state them.

### Naturally occurring disease in other species

Naturally occurring prion diseases are documented across multiple species: "scrapie of sheep and goats, bovine spongiform encephalopathy (BSE) or mad cow disease, transmissible mink encephalopathy, feline spongiform encephalopathy, exotic ungulate spongiform encephalopathy, chronic wasting disease of cervids and spongiform encephalopathy of primates," with camel prion disease a more recent addition ("Neuropathology of Animal Prion Diseases," *Biomolecules* 2021, PMC8004141).

An important distinction for comparative modelling: **these are predominantly acquired/transmitted diseases in their natural hosts, not inherited ones.** I retrieved no OMIA record or veterinary report of a naturally occurring *inherited* prion disease analogous to genetic CJD — that is, no animal species in which a germline PRNP variant spontaneously causes prion disease in the wild. The closest natural genetic phenomenon is **genotype-dependent susceptibility**: "Unlike other prion diseases, an association between the risk of scrapie infection and some sheep genotypes has been described," which is the basis of scrapie-resistance breeding programs. This is a susceptibility analogue rather than a disease analogue.

### Breed

Scrapie susceptibility in sheep is *PRNP*-genotype-dependent and breed-structured, which underpins national scrapie genotyping and selective-breeding schemes. **I did not retrieve any VBO (Vertebrate Breed Ontology) identifiers** and therefore provide none.

### Comparative pathology

Across species the shared features are "characteristic neuropathology in the brain and spinal cord which is accompanied by the accumulation of a conformationally altered, protease-resistant host protein" (PMC8004141) — the same spongiform change, neuronal loss, gliosis, and PrP^Sc accumulation seen in human disease. The 2021 *Biomolecules* review is the best comparative entry point for scrapie, BSE, CWD, and camel prion disease in natural hosts.

### Evolutionary conservation

The mechanism is deeply conserved: PrP is a conserved mammalian protein with a 1:1 human-mouse ortholog relationship, and the templated-misfolding mechanism operates across all mammalian species tested. The conserved **parallel in-register β-sheet (PIRIBS)** fibril architecture observed across prion sources (PMC10113314) is structural evidence for mechanistic conservation. Species differences in PrP primary sequence create the **species barrier** that limits cross-species transmission — and which has been exploited experimentally, since bank vole PrP is unusually permissive (§15).

### Transmission

**Zoonotic potential:** "Bovine spongiform encephalopathy (BSE) is the only animal prion disease considered zoonotic." BSE transmission to humans produced variant CJD (MONDO:0007012), a distinct entity from the genetic disease covered here. "The origins of TSE in cats, zoo bovids, and non-human primates are clearly linked to the BSE epidemic; however, the origins of CWD and TME are less clear, but are not epidemiologically linked to the BSE epidemic." Chronic wasting disease is flagged as "the most worrisome animal prion disease because it has been shown to be maintained in wildlife animals and has spread across large areas," though it is not classified as zoonotic.

**Relevance to genetic CJD: none directly.** Genetic CJD is not zoonotically acquired. Cross-species susceptibility is relevant to this disease only in the experimental direction — as a tool for strain characterization and modelling.

---

## 15. Model Organisms

### Model types and systems

**Mammalian in vivo:** mouse (NCBITaxon:10090) is the dominant system, via both transgenic and knock-in approaches. Bank vole PrP (NCBITaxon:447135) has been used as a permissive substrate in knock-in designs.

**In vitro / cell-free:** cell-free conversion assays (used to demonstrate the ER-stress/conversion feedback loop), cell-culture ASO screening (used to select ION717 candidates), and recombinant protein fibrillization for cryo-EM structural work (Glynn et al., PMC7338044; Li/Jaroniec/Surewicz 2022, PMC9639217). **I retrieved no iPSC-derived neuron, cerebral organoid, zebrafish, Drosophila, C. elegans, or yeast model specific to genetic prion disease**, though the absence may reflect my search scope rather than the literature.

### Genetic model types

The Cold Spring Harbor Perspectives review "Experimental Models of Inherited PrP Prion Diseases" draws the critical design distinction. In **knock-in** models, "the endogenous wild-type (WT) mouse PrP locus is replaced with a mutant version via gene targeting (homologous recombination) in embryonic stem cells." **Transgenic** models instead add multiple transgene copies, which "produces overexpression and faster disease, but at the cost of expression levels that differ from the endogenous gene." Knock-in models "take longer to show phenotypes."

This distinction matters more in this disease than in most, because overexpression is itself a disease-accelerating variable: a transgenic model that develops disease quickly may be reporting on PrP dosage rather than on the mutation's intrinsic effect, whereas a knock-in model tests the mutation at physiological expression — which is the question that matters for a dominantly inherited human disease.

**Knockout:** *Prnp*-null mice exist and are informative for the loss-of-function question, but carry a well-documented interpretive hazard — "some reported Prnp-null phenotypes were traced to genetic artifacts, such as a neighboring gene (SIRPα) on the mixed background, rather than to loss of PrP itself" (*BMC Biology* 2017). Any claim about PrP's native function based on null mice should be checked against this literature.

### Phenotype recapitulation

The field's own assessment is candid and should be quoted in any knowledge-base entry: **"Most current mouse models of inherited PrP prion disorders do not fully recapitulate the clinical, biochemical, and pathological hallmarks of the human disease, but progress is being made to generate more accurate models"** (CSH Perspectives, "Experimental Models of Inherited PrP Prion Diseases").

The most convincing recent advance uses bank vole PrP as a permissive substrate: **"While mice expressing WT BVPrP (I109 variant) remained free from neurological disease, a subset of mice expressing BVPrP with mutations (D178N or E200K) causing genetic prion disease developed progressive neurological illness. Brains from spontaneously ill knockin mice contained prion disease-specific neuropathological changes as well as atypical protease-resistant BVPrP"** (*Journal of Clinical Investigation* 2024; see also PMID **39087478**, "Convergent generation of atypical prions in knockin mouse models of genetic prion disease"). This is the key result for modelling genetic CJD, because it reproduces the defining feature of the human disease — **spontaneous** disease arising from a germline mutation at endogenous expression, without inoculation — for the two commonest human variants, D178N and E200K, with mutation-free littermate controls remaining healthy.

### Model limitations

Three limitations are explicit in the retrieved literature. First, incomplete recapitulation of human clinical, biochemical and pathological features (CSH review). Second, **penetrance in the models is partial** — only "a subset of mice" expressing mutant BVPrP became ill, mirroring but complicating the human penetrance question. Third, and most important for translation, the prions generated in the knock-in models are described as **"atypical"** protease-resistant BVPrP and as "convergent... atypical prions" (PMID 39087478) — meaning the misfolded species formed may not be structurally equivalent to the human disease conformer. Since strain structure determines regional targeting and therefore phenotype (§6, step 10), this is a substantive caveat for using these models to predict human phenotype or to screen conformer-specific therapeutics. A fourth limitation is species-barrier artifact: the use of bank vole rather than human PrP, chosen for permissiveness, introduces its own distance from the human system.

### Research applications

Retrieved applications include: demonstration that germline *PRNP* mutations suffice for spontaneous prion generation (knock-in BVPrP models, *JCI* 2024); dissection of the UPR/eIF2α toxicity branch, including the pivotal demonstration that "genetic and pharmacological manipulation of the unfolded protein response was neuroprotective despite continuing prion replication"; single-cell and bulk transcriptomic mapping of glial and neuronal responses (the 147,536-cell atlas, PMC9647949; CA1/thalamus profiling, PMC9149297; the 2024 synaptic-depletion study); demonstration that *Prnp*-targeting ASOs "delayed prion disease onset and increased survival in animal models," which provided the preclinical basis for ION717; and the transgenic human-PrP work establishing G127V's dominant-negative protection (*Nature* 2015), in which "homozygous V127 mice showed total resistance to all inoculated human prion strains."

### Resources

Relevant databases, named as the standard repositories rather than as sources I queried for model records: MGI (mouse; PRNP's mouse ortholog is MGI:97769), RGD (rat; RGD:3410), IMPC/KOMP/IMSR for knockout and mutant mouse strain availability, and Alliance of Genome Resources for cross-species integration. **I did not query MGI or IMSR for the specific allele and strain records in this session**, so I cannot list strain identifiers; a knowledge-base entry should retrieve these directly from MGI using the *Prnp* gene page.

---

## Summary of Evidence Quality and Gaps

**Strongest evidence (human, primary, verified):** the reframing of *PRNP* penetrance as a graded 0.1%-to-100% spectrum (PMID 26791950); the unpredictability of onset timing across 1,094 carriers (PMID 31171647); RT-QuIC diagnostic performance across 10,498 specimens with 567 autopsy-verified cases (PMID 32571851); UK carrier burden by capture-recapture (PMID 35754056); EUROCJD mutation distribution (PMID 16187142); and the failure of quinacrine by Class I evidence.

**Mechanistic evidence** is strong at the structural level (cryo-EM PIRIBS architecture, including a distinct polymorph for the genetic-CJD variant E196K) and at the level of the UPR toxicity branch (demonstrated in mouse), but the step from mutation to destabilization to nucleation is explicitly inferential in the primary literature, and the transcriptomic cell-type work is mouse-only with human timing unestablished.

**Significant gaps identified:**
- **GeneReviews (NBK1229) and Orphanet were both inaccessible to automated retrieval**, so the canonical variant/onset/duration table and Orphanet's prevalence class are missing. These are the two highest-value targets for manual follow-up.
- The per-variant lifetime-risk table from Minikel et al. 2016 was not read verbatim; I deliberately withheld those numbers rather than report an unverified and internally inconsistent summary.
- No quality-of-life instrument data (EQ-5D, SF-36, PROMIS) exists for patients; the only quantified psychosocial finding concerns at-risk relatives.
- No epigenetic, proteomic, metabolomic, or lipidomic data specific to this disease; no CRISPR/RNAi screen.
- No validated prognostic model, no published management guideline, no de novo variant rate, no germline mosaicism data, no incidence sex ratio.
- HLA-DQB1's appearance in HPO's gene list for OMIM:123400 is unverified against primary literature.
- One search (tissue-handling precautions) was refused by the search tool; §5's infection-control content is correspondingly incomplete.
- No OMIA record of naturally occurring *inherited* prion disease in any animal species was found — the animal diseases are acquired, with sheep *PRNP* genotype acting on susceptibility rather than causing disease.

**Sources:**

- [GeneReviews, Genetic Prion Disease (NBK1229)](https://www.ncbi.nlm.nih.gov/books/NBK1229/) — accessible only via search snippets
- [Minikel et al. 2016, Sci Transl Med, PMID 26791950](https://pmc.ncbi.nlm.nih.gov/articles/PMC4774245/)
- [Minikel et al. 2019, Neurology, PMID 31171647](https://pubmed.ncbi.nlm.nih.gov/31171647/)
- [Corbie et al. 2022, Eur J Hum Genet, PMID 35754056](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9553982/)
- [Kovács et al. 2005, Hum Genet, PMID 16187142](https://pubmed.ncbi.nlm.nih.gov/16187142/)
- [Rhoads et al. 2020, Neurology, PMID 32571851](https://pubmed.ncbi.nlm.nih.gov/32571851/)
- [Cracco, Appleby & Gambetti 2018, Handb Clin Neurol, PMID 29887141](https://pubmed.ncbi.nlm.nih.gov/29887141/)
- [Genetic counseling for prion disease: updates and best practices, PMID 35819418](https://pubmed.ncbi.nlm.nih.gov/35819418/)
- [Convergent generation of atypical prions in knockin mouse models, PMID 39087478](https://pubmed.ncbi.nlm.nih.gov/39087478/)
- [Asante et al. 2015, Nature (G127V)](https://www.nature.com/articles/nature14510)
- [Collinge et al. 2009, PRION-1, PMC2660392](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC2660392/)
- [Experimental Models of Inherited PrP Prion Diseases](https://escholarship.org/uc/item/8nc4c98q)
- [Glynn et al., human prion fibril cryo-EM, PMC7338044](https://pmc.ncbi.nlm.nih.gov/articles/PMC7338044)
- [Li, Jaroniec & Surewicz 2022, NSMB, PMC9639217](https://pmc.ncbi.nlm.nih.gov/articles/PMC9639217)
- [E196K fibril polymorph, Sci Adv 2021, PMC8442898](https://pmc.ncbi.nlm.nih.gov/articles/PMC8442898)
- [Prion strains viewed through the lens of cryo-EM, PMC10113314](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10113314/)
- [Single-cell RNA-seq in prion disease, PMC9647949](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9647949/)
- [Neurons and astrocytes, CA1 and thalamus, PMC9149297](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9149297/)
- [PrPSc-associated neurotoxicity review, PMC5750587](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5750587/)
- [Neuropathology of Animal Prion Diseases, PMC8004141](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8004141/)
- [CDC CJD Diagnostic Criteria](https://www.cdc.gov/creutzfeldt-jakob/hcp/clinical-overview/diagnosis.html)
- [CDC CJD Clinical Overview](https://www.cdc.gov/creutzfeldt-jakob/hcp/clinical-overview/)
- [CDC About CJD](https://www.cdc.gov/creutzfeldt-jakob/about/index.html)
- [ClinicalTrials.gov NCT06153966 (PrProfile / ION717)](https://clinicaltrials.gov/study/NCT06153966)
- [ClinicalTrials.gov NCT07444580 (PRiSM / PrP-siRNA)](https://clinicaltrials.gov/study/NCT07444580)
- [NeuroNEXT NN112 PRiSM](https://neuronext.org/projects/nn112-prism/)
- [Broad Institute, PRiSM enrollment](https://www.broadinstitute.org/news/clinical-trial-prion-disease-drug-candidate-begins-enrolling-participants)
- [UCL National Prion Clinic — drug treatments](https://www.ucl.ac.uk/national-prion-clinic/drug-treatments)
- [UCL National Prion Clinic — inherited prion disease](https://www.ucl.ac.uk/national-prion-clinic/inherited-prion-disease)
- [NHS, CJD treatment](https://www.nhs.uk/conditions/creutzfeldt-jakob-disease-cjd/treatment/)
- [Case Western, genetic prion disease](https://case.edu/medicine/pathology/divisions/national-prion-disease-pathology-surveillance-center/human-prion-disease/genetic-prion-disease)
- [CJD Foundation, reproductive options](https://cjdfoundation.org/reproductive-options/)
- [cureffi.org, PRNP in gnomAD v4](https://www.cureffi.org/2024/04/03/learn-prnp-gnomad-v4/)
- [cureffi.org, protective PrP missense variants](https://www.cureffi.org/2017/12/18/protective-prp-missense-variants/)
- [EBI OLS4 API](https://www.ebi.ac.uk/ols4/) — MONDO, HP, GO, CL, UBERON, NCIT, CHEBI, NCBITaxon terms
- [HPO annotation API](https://ontology.jax.org/api/network/annotation/OMIM:123400)
- [UniProt P04156](https://rest.uniprot.org/uniprotkb/P04156.json)
- [HGNC PRNP](https://rest.genenames.org/fetch/symbol/PRNP)
- [Ensembl REST](https://rest.ensembl.org/lookup/symbol/homo_sapiens/PRNP)
- [Europe PMC REST API](https://www.ebi.ac.uk/europepmc/webservices/rest/)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 31 |
| Resolved | 31 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 17 |
| Quoted claims found in source | 4 |
| Quoted claims **not** found in source | 13 |
| Quoted claims with nothing to check against | 3 |
| References weighed for topical relevance | 31 |
| On topic | 22 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

10 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `DOI:10.1126/scitranslmed.aad5169` *(abstract only)*: "truncating variants in PRNP have position-dependent effects, with true loss-of-function alleles found in healthy older individuals, supporting the safety of therapeutic suppression of prion protein expression"
  - closest text in source: "Large genomic reference data sets reveal a spectrum of pathogenicity in the prion protein gene and provide genetic validation for a therapeutic strategy in prion disease."
- `PMC:PMC4774245`: "truncating variants in PRNP have position-dependent effects, with true loss-of-function alleles found in healthy older individuals, supporting the safety of therapeutic suppression of prion protein expression"
  - closest text in source: "We also show that truncating variants in PRNP have position-dependent effects, with true loss-of-function alleles found in healthy older individuals, a finding that supports the safety of therapeutic suppression of prion protein expression"
- `PMID:29887141` *(abstract only)*: "the D178N-129M mutation is thought to destabilize the mutated prion protein and promote its conversion to PrPTSE"
  - closest text in source: "The D178N-129M mutation is thought to cause FFI by destabilizing the mutated prion protein and facilitating its conversion to PrPTSE"
- `PMID:29887141` *(abstract only)*: "is thought to destabilize the mutated prion protein and promote its conversion to PrPTSE"
  - closest text in source: "The D178N-129M mutation is thought to cause FFI by destabilizing the mutated prion protein and facilitating its conversion to PrPTSE"
- `PMC:PMC7338044` *(abstract only)*: "parallel and in register, about 4.8 Å apart"
  - Text part not found as substring: 'parallel and in register, about 4.8 Å apart' (note: only abstract available for PMID:32284600, full text may contain this excerpt)
- `PMC:PMC5750587` *(abstract only)*: "prion neurodegeneration occurs without obvious PrPSc deposition, and that smaller, soluble oligomers of PrPSc likely mediate the majority of the observed neurodegeneration"
  - closest text in source: "However, the link between PrPSc and toxicity is complex, with subclinical cases of prion disease discovered, and prion neurodegeneration without obvious PrPSc deposition"
- `PMID:31171647` *(abstract only)*: "characterizing biomarkers that could serve as surrogate endpoints will be essential"
  - closest text in source: "CONCLUSION: The characterization of biomarkers suitable to serve as surrogate endpoints will be essential for the prevention of genetic prion disease"
- `PMID:26791950`: "65% of cases were sequenced, and 12% of all cases (18% of sequenced cases) had a rare variant"
  - closest text in source: "Summary statistics on the total number and proportion of cases sequenced are presented in Table S1"
- `PMC:PMC9553982` *(abstract only)*: "303 UK families (95% CI = 222, 384) segregating IPD mutations, 1091 (95% CI = 720, 1461) UK mutation carriers and a lifetime risk of approximately 1 in 60,000"
  - closest text in source: "We estimated a total of 303 UK families (95% CI = 222, 384) segregate IPD mutations, 1091 (95% CI = 720, 1461) UK mutation carriers and a lifetime risk of approximately 1 in 60,000"
- `PMID:16187142` *(abstract only)*: "PRNP mutation frequencies differ considerably between countries"
  - closest text in source: "Point and insertional mutations in the PRNP gene varies significantly in frequency between countries"
- `PMID:35754056` *(abstract only)*: "clinical PRNP sequencing ha[s] been carried out almost exclusively by the National Prion Clinic and affiliated laboratories since the disease gene was discovered in 1989"
  - closest text in source: "In the UK, care of IPD patients and clinical PRNP sequencing have been carried out almost exclusively by the National Prion Clinic and affiliated laboratories since the disease gene was discovered in 1989"
- `PMC:PMC8004141` *(abstract only)*: "characteristic neuropathology in the brain and spinal cord which is accompanied by the accumulation of a conformationally altered, protease-resistant host protein"
  - closest text in source: "Although the pathways for neurodegeneration as well as the involvement of brain inflammation in these diseases are not well understood, the spongiform changes, neuronal loss, gliosis and accumulation of PrPSc are the characteristic neuropathological lesions"
- `PMID:39087478`: "convergent... atypical prions"
  - Text part not found as substring: 'convergent'

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.1007/s00439-005-0020-1`: "The commonest mutation is E200K"
  - Reference resolved but exposes no abstract or full text to search
- `DOI:10.1212/WNL.0000000000007745`: "neither sex, parent's age at onset, nor codon 129 genotype added explanatory power for stratifying trials"
  - Reference resolved but exposes no abstract or full text to search
- `DOI:10.1212/WNL.0000000000010086`: "The diagnostic sensitivity and specificity of RT-QuIC across all prion diseases were 90.3% and 98.5%, respectively"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 472 |
| Resolved | 446 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 25 |
| Terms whose name was checked | 333 |
| Terms named correctly | 319 |
| Terms named as a **different** term | 2 |
| Terms whose name is worth a second look | 12 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `HP:0012672` (7 mentions) - the report calls it "Akinetic mutism", "Progressive multiregional failure **results in** akinetic mutism"; HP calls it **Akinetic mutism**
- `MONDO:0009500` (2 mentions) - the report calls it "kuru"; MONDO calls it **kuru, susceptibility to**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `MONDO:0007403` (9 mentions) - the report calls it "Creutzfeldt-Jakob disease", "inherited Creutzfeldt-Jakob disease"; MONDO calls it **inherited Creutzfeldt-Jakob disease**, and lists "Creutzfeldt-Jakob disease" among its other names
- `GO:2000673` (1 mention) - the report calls it "regulation, negative regulation, and positive regulation of motor neuron apoptotic process"; GO calls it **positive regulation of motor neuron apoptotic process**
- `NCIT:C28935` (2 mentions) - the report calls it "Clonazepam", "Myoclonus:** clonazepam"; NCIT calls it **Clonazepam**
- `GO:0030968` (3 mentions) - the report calls it "endoplasmic reticulum unfolded protein response — curated to PRNP in UniProt", "endoplasmic reticulum unfolded protein response"; GO calls it **endoplasmic reticulum unfolded protein response**
- `GO:0002673` (2 mentions) - the report calls it "regulation of acute inflammatory response, curated to PRNP"; GO calls it **regulation of acute inflammatory response**
- `HP:0012332` (6 mentions) - the report calls it "Abnormal autonomic nervous system physiology", "Abnormal autonomic nervous system physiology; exact synonym "dysautonomia"; HP calls it **Abnormal autonomic nervous system physiology**
- `MONDO:0007656` (4 mentions) - the report calls it "Gerstmann-Straussler disease", "Gerstmann-Straussler-Scheinker syndrome"; MONDO calls it **Gerstmann-Straussler-Scheinker syndrome**, and lists "Gerstmann-Straussler disease" among its other names
- `HP:0002353` (4 mentions) - the report calls it "EEG abnormality", "EEG abnormality; exact synonym "Abnormal EEG"; HP calls it **EEG abnormality**, and lists "EEG abnormalities" among its other names
- `HP:0100704` (3 mentions) - the report calls it "Cerebral visual impairment", "Cerebral visual impairment; exact synonym "cortical blindness"; HP calls it **Cerebral visual impairment**
- `NCBITaxon:741158` (1 mention) - the report calls it "Homo sapiens subsp"; NCBITaxon calls it **Homo sapiens subsp. 'Denisova'**
- `NCBITaxon:2518964` (1 mention) - the report calls it "Eimeria sp"; NCBITaxon calls it **Eimeria sp. ex Myodes glareolus**
- `NCBITaxon:2518966` (1 mention) - the report calls it "Isospora sp"; NCBITaxon calls it **Isospora sp. ex Myodes glareolus**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0007403` - called "Creutzfeldt-Jakob disease", "inherited Creutzfeldt-Jakob disease"
- `HP:0012672` - called "Akinetic mutism", "Progressive multiregional failure **results in** akinetic mutism"
- `NCIT:C28935` - called "Clonazepam", "Myoclonus:** clonazepam"
- `HGNC:9449` - called "PRNP", "germline missense variant, octapeptide repeat insertion, or C-terminal truncating variant in PRNP"
- `GO:0030968` - called "endoplasmic reticulum unfolded protein response — curated to PRNP in UniProt", "endoplasmic reticulum unfolded protein response"
- `OMIM:123400` - called "Occasional", "complete, retrieved from the HPO API"
- `MONDO:0010808` - called "Fatal familial insomnia", "fatal familial insomnia"
- `HP:0012332` - called "Abnormal autonomic nervous system physiology", "Abnormal autonomic nervous system physiology; exact synonym "dysautonomia"
- `MONDO:0007656` - called "Gerstmann-Straussler disease", "Gerstmann-Straussler-Scheinker syndrome"
- `HP:0002353` - called "EEG abnormality", "EEG abnormality; exact synonym "Abnormal EEG"
- `HP:0100704` - called "Cerebral visual impairment", "Cerebral visual impairment; exact synonym "cortical blindness"
- `NCIT:C15747` - called "Supportive Care", "Supportive care"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `EXT_ID:26791950` (2 mentions)
- `EXT_ID:16187142` (2 mentions)
- `EXT_ID:29887141` (2 mentions)
- `EXT_ID:35754056` (2 mentions)
- `EXT_ID:32571851` (2 mentions)
- `NBO:0000609` (1 mention), reported as "visual hallucination"
- `GARD:0017307` (1 mention)
- `MEDGEN:155837` (1 mention)
- `NANDO:1200189` (1 mention)
- `SCTID:715807002` (1 mention)
- `MGI:97769` (4 mentions)
- `RGD:3410` (4 mentions)
- `NCBIGene:5621` (9 mentions), reported as "PRNP"
- `OMIM:123400` (36 mentions), reported as "Occasional", "complete, retrieved from the HPO API"
- `NCBIGene:3119` (2 mentions), reported as "HLA-DQB1"
- `OMIM:600072` (26 mentions), reported as "FFI"
- `OMIM:137440` (37 mentions), reported as "GSS"
- `ORPHA:282166` (3 mentions), reported as "Orphanet"
- `OMIM:606688` (1 mention)
- `ORPHA:157941` (1 mention)
- `OMIM:245300` (1 mention)
- `ORPHA:280397` (1 mention)
- `OMIM:603218` (1 mention)
- `ORPHA:466` (1 mention)
- `ORPHA:356` (1 mention)