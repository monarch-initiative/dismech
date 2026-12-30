---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-30T17:50:38.522397'
end_time: '2026-12-30T17:59:42.892812'
duration_seconds: 544.37
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Pituitary Hormone Deficiency, Combined or Isolated, 8
  mondo_id: MONDO:0957208
  category: Mendelian
  causal_genes: ROBO1
  omim_id: OMIM:620303
  synonyms: CPHD8; ROBO1-associated pituitary stalk interruption syndrome; ROBO1 haploinsufficiency
    with hypopituitarism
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
  - claude-opus-5-6
  web_search_requests: 8
  num_turns: 42
  total_cost_usd: 2.02875869
  session_id: db29f19d-5cc7-4239-94f7-7269d23a0a6e
  stop_reason: end_turn
  permission_denials: 5
  denied_tools:
  - Bash
  - Write
  tool_calls: 175
  retrieval_calls: 170
  assistant_text_blocks: 2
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
citation_count: 32
reference_validation:
  total_references: 25
  verified: 24
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.04
  quotes_checked: 6
  quotes_valid: 4
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:30692597
  relevance_assessed: 24
  on_topic: 20
  unresolved_references:
  - PMID:29935878
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 69
  verified: 29
  not_found: 0
  obsolete: 0
  unverifiable: 35
  confabulation_rate: 0.0
  labels_checked: 25
  labels_matching: 25
  not_configured: 5
  not_configured_terms:
  - OMIM:620303
  - DOID:0061018
  - GARD:0026788
  - Orphanet:95494
  - MGI:1274781
  service_unreachable: 34
  obsolescence_unchecked: 2
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Pituitary Hormone Deficiency, Combined or Isolated, 8
- **MONDO ID:** MONDO:0957208 (if available)
- **Causal gene(s):** ROBO1
- **OMIM:** OMIM:620303
- **Synonyms:** CPHD8; ROBO1-associated pituitary stalk interruption syndrome; ROBO1 haploinsufficiency with hypopituitarism
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Pituitary Hormone Deficiency, Combined or Isolated, 8** covering all of the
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

# Markopoulou et al. 2025: compound heterozygous ROBO1 in a neonate with congenital hypopituitarism

**Sources read:** https://www.degruyterbrill.com/document/doi/10.1515/jpem-2025-0086/html (full text, read in three segments). The PubMed page https://pubmed.ncbi.nlm.nih.gov/40884218/ returned HTTP 203 with a browser-cookie check and no article content, so it was blocked. The WebFetch summaries of the De Gruyter page were unreliable (one said Table 3 was absent), so everything below comes from the verbatim text. Quotes are kept short per the source rules.

**Citation:** Markopoulou P, Sertedaki A, Nikaina E, Binou M, Farakla I, Siahanidou T, Kanaka-Gantenbein C. J Pediatr Endocrinol Metab 2025;38(11):1224-1236. doi:10.1515/jpem-2025-0086

## 1. The index case

- **Patient:** Male (46,XY) neonate, second child of non-consanguineous Greek parents. Caesarean at 37 weeks. Birth weight 3,220 g (appropriate for gestational age), length 49 cm, head circumference 36.5 cm. Prenatal ultrasound showed only micrognathia.
- **Dysmorphism and midline findings:**
  - Cleft palate, bilateral cleft lip, micrognathia, highly arched eyebrows, sunken nasal bridge.
  - Low-set ears with bilateral preauricular appendages and multiple accessory auricles.
  - Bilateral syndactyly of toes 4 and 5.
  - Micropenis (0.7 cm), bilaterally palpable small testes (<1 mL), subcoronal hypospadias.
  - Midline liver on abdominal ultrasound.
- **Presentation:** Hypoglycaemia (plasma glucose 5 mg/dL) with cyanosis, desaturation and apnoea shortly after admission.
- **Hormones (Table 1, patient vs reference):**

| Hormone | Patient | Reference |
|---|---|---|
| GH | <0.05 | 5–40 ng/mL |
| IGF-1 | <0.25 | 15–129 ng/mL |
| Cortisol | 0.062 | 6.24–18 μg/dL |
| ACTH | <5 | 7–63 pg/mL |
| TSH | 6.67 | 0.5–5 μIU/mL |
| FT4 | 0.63 | 0.8–1.8 ng/dL |
| LH | <0.10 | <1.4 mIU/mL |
| FSH | <0.10 | <2.4 mIU/mL |
| Total testosterone | <0.20 | 0.75–4 ng/mL |
| 17-OH progesterone | 1.08 | 1.4–16.8 ng/mL |
| Prolactin | 0.93 | 5–20 ng/mL |

  The text states "multiple pituitary hormone deficiencies, including central hypothyroidism" (secondary adrenal insufficiency, hypogonadotropic hypogonadism, GH deficiency). Prolactin is below the stated range in Table 1, but the text does not mention it.
- **MRI (Figure 2):**
  - Neonatal sagittal T1: hypoplastic anterior pituitary; stalk and posterior pituitary bright spot normal.
  - Neonatal axial T2: lateral ventricles normal.
  - Age 9 months: enlarged lateral and third ventricles, fourth ventricle normal.
- **Other workup:** Echocardiography and renal ultrasound normal. Ophthalmology normal. TEOAE and ABR "repeatedly abnormal". Severe developmental delay.
- **Treatment:**
  - Hydrocortisone and levothyroxine. Hypoglycaemia "did not recur during follow-up".
  - Testosterone during mini-puberty.
  - Surgical cleft lip and palate repair. Gastrostomy for feeding difficulties and poor sucking.
  - Recombinant GH from age 1 year, "due to persistent growth failure" with confirmed GH deficiency.
- **Outcome:** Reported at age 32 months, still on GH. Severe developmental delay and abnormal hearing. No further outcome is documented.
- **Parents and family:**
  - Both parents and the female sibling had normal stature, no gonadotropic deficiency, normal thyroid function and no dysmorphic features.
  - The father carries the paternal NOTCH3, GPR161 and ROBO1 Val1253Met variants and has no pituitary features.
  - The mother carries the maternal ROBO1 Ala972Thr variant.
  - The sibling's genotype is not reported.
  - Parents gave written consent for testing, participation and publication.

**Genetics (exome sequencing, Twist Human Core Exome, GRCh37; Sanger confirmation; ACMG classification):**

| Gene | Variant | Origin | Status | ACMG |
|---|---|---|---|---|
| ROBO1 (NM_002941) | c.2914G>A p.(Ala972Thr), exon 22 | Maternal | Previously reported (Calloni 2017) | VUS (PM2, BP4) |
| ROBO1 (NM_002941) | c.3757G>A p.(Val1253Met), exon 26 | Paternal | Described as novel | VUS (PM2) |
| NOTCH3 (NM_000435) | c.1505C>T p.(Ser502Phe) | Paternal | Novel | VUS (PM2, PM1, PP2) |
| GPR161 (NM_001375883.1) | c.1117C>T p.(His373Tyr) | Paternal | Novel | VUS (PM2) |

CNV analysis showed nothing relevant.

## 2. Literature review (ROBO1 patients in the paper's Tables 3 and 4)

The authors searched PubMed. The paper's tables list 18 previously reported patients: 13 with PSIS (Table 3) and 5 with CH without PSIS (Table 4). The table gives no explicit inheritance field, so the family history is shown instead.

**Table 3: PSIS (n=13).** MRI is not tabulated for these patients.

| # (ref) | Sex, age, ethnicity | Variant (as listed) | Zygosity as listed | Hormones | Extra-pituitary | Family history |
|---|---|---|---|---|---|---|
| 1 (Bashamboo 2017) | M, 2.6 y, French | c.2928_2929delG p.Ala977GInfs*40 | One allele listed | GH | Hypermetropia, strabismus | Twin (see #2) |
| 2 (Bashamboo) | F, 2.6 y, French | c.2928_2929delG p.Ala977GInfs*40 | One allele listed | GH | Hypermetropia, strabismus, white perimacular granulations | Twin |
| 3 (Bashamboo) | M, 1 y, French | c.3450G>T p.Tyr1114Ter* | One allele listed | GH | Ptosis | None |
| 4 (Bashamboo) | F, 3.9 y, French | c.719G>C p.Cys240Ser | One allele listed | GH, TSH | Strabismus; cardiomyopathy | Paternal aunt (#5) with CPHD; paternal grandfather short stature |
| 5 (Bashamboo) | F, 27.7 y, French | c.719G>C p.Cys240Ser | One allele listed | GH, TSH, ACTH, FSH, LH | None | Paternal niece is #4 |
| 6 (Dateki 2019) | M, 18 mo, Japanese | c.1342+1G>A (splice) | Homozygous | GH, TSH, ACTH, FSH, LH, PRL | Micropenis, cryptorchidism, hypotonia, developmental delay, intellectual disability, hearing loss, strabismus, dysmorphic face (broad forehead, micrognathia, broad philtrum, arched eyebrows) | Consanguineous parents |
| 7 (Liu 2020) | M, 4 y, Chinese | c.1690C>T p.Pro564Ser | One allele listed | GH, TSH, ACTH | Strabismus; hyponatraemia | Mother and maternal grandmother short stature |
| 8 (Martinez-Mayer 2024) | M, age N/A, Argentinian | c.1463G>A p.Trp488* | One allele listed | GH | None | None |
| 9 (Martinez-Mayer) | M, age N/A, Argentinian | c.4510C>T p.Arg1504* | One allele listed | GH, TSH, ACTH, FSH, LH | Optic nerve hypoplasia, blindness | None |
| 10 (Martinez-Mayer) | M, age N/A, Argentinian | c.730A>G p.Asn244Asp | One allele listed | GH | None | None |
| 11 (Martinez-Mayer) | M, age N/A, Argentinian | c.4821G>A p.Met1607Ile | One allele listed | GH, TSH, ACTH, FSH, LH | None | None |
| 12 (Martinez-Mayer) | F, age N/A, Argentinian | c.2647C>T p.Gln883* | One allele listed | GH, TSH, ACTH, FSH, LH | None | Twin |
| 13 (Misgar 2024) | M, 2.7 y, Kashmiri | c.4852del p.Glu1618AsnfsTer5 | One allele listed | GH, TSH, ACTH; diabetes insipidus | Blue sclera; prominent forehead, mid-facial hypoplasia; neonatal hypoglycaemia and hyperbilirubinaemia | None |

**Table 4: CH without PSIS (n=5).**

| # (ref) | Sex, age, ethnicity | Variant (as listed) | Zygosity | Hormones | MRI | Extra-pituitary | Family history |
|---|---|---|---|---|---|---|---|
| 14 (Scala 2019) | F, 4.5 y, Italian | 343.7 kb deletion of 3p12.3 including ROBO1 | One allele (deletion) listed; zygosity not stated | GH, PRL | Anterior pituitary hypoplasia; duplicated pituitary stalk | Short stature, developmental delay, dysmorphic face, ASD, hypoglycaemia | Father affected (facial features, anterior pituitary hypoplasia, ectopic posterior lobe) |
| 15 (Woodring 2021) | M, 9 d, White | c.107G>T p.Arg36Met + c.4610G>A p.Gly1537Glu | Compound heterozygous | GH, ACTH | Corpus callosum dysgenesis/hypoplasia; hydrocephalus; absent septum pellucidum; Probst bundles | Short stature; bilateral renal cortical cysts, proteinuria, grade 3 VUR; hypospadias, retractile testes; triangular face, long philtrum | None |
| 16 (Martinez-Mayer) | F, age N/A, Argentinian | c.2647C>T p.Gln883* | One allele listed | GH | Ectopic or absent posterior pituitary (see caveat) | Short stature | Twin |
| 17 (Martinez-Mayer) | M, age N/A, Argentinian | c.1529dupT p.Gln511fs | One allele listed | GH | None listed | Short stature | None |
| 18 (Martinez-Mayer) | M, age N/A, Argentinian | c.234T>G p.Ile78Met | One allele listed | GH | None listed | Short stature | None |

**Aggregate counts (n=18 previously reported; index case excluded):**

- **Zygosity:** 1 homozygous (6%, #6), 1 compound heterozygous (6%, #15), 16 with one allele listed (89%). Zygosity is not stated for the 16.
- **Variant class:** 10 truncating or splice (56%); 7 missense-containing (39%, including #15 with two missense alleles); 1 deletion (6%). In PSIS alone, 8 of 13 were truncating or splice (62%) and 5 of 13 missense (38%). In the CH group, 2 of 5 were missense, 2 truncating and 1 deletion.
- **Anterior pituitary hormone deficits:**
  - GH: 18/18 (100%).
  - TSH: 8/18 (44%).
  - ACTH: 8/18 (44%).
  - FSH/LH: 5/18 (28%).
  - PRL: 2/18 (11%).
  - Posterior pituitary (diabetes insipidus): 1/18 (6%).
- **Extra-pituitary features:**
  - Short stature: 18/18 (100%).
  - Any ocular finding: 8/18 (44%). Strabismus: 5/18.
  - Dysmorphic facial features: 4/18.
  - Developmental delay: 2/18. Intellectual disability: 1/18. Hypotonia: 1/18.
  - Hearing loss: 1/18.
  - Cardiac (cardiomyopathy or ASD): 2/18.
  - Renal or urinary: 1/18.
  - Genital: micropenis 1/12 assessable; cryptorchidism 1/12 assessable; hypospadias 1/18.
  - Neonatal hypoglycaemia: 2/18.
- **MRI (Table 4 only, n=5):** Anterior pituitary hypoplasia 1; stalk duplication 1; corpus callosum dysgenesis 1; hydrocephalus 1; absent septum pellucidum 1; ectopic or absent posterior pituitary 1 (ambiguous, see below). No patient had a thin or absent stalk or pontine/midbrain hypoplasia.

**Caveats I found in the tables:**
- The MRI rows in Table 4 are garbled. The "ectopic or absent posterior pituitary" positive falls in the third (Martinez-Mayer female) column, yet the Scala title and family-history cell both describe an ectopic posterior lobe. I could not resolve the column alignment. The "intrasellar arachnoidocele" row is also ambiguous.
- Patient #16 (Table 4, female, c.2647C>T, twin) may be the same individual as #12 (Table 3, female, c.2647C>T, twin). The hormone lists differ (GH only vs five hormones), so they may be twin siblings. This is my inference, not the authors' statement.
- Table 2 gives dbSNP rs768909585 for ROBO1 Val1253Met, yet the text calls it novel.

**Other ROBO1 cases mentioned in the text but not in the tables:**
- The Calloni 2017 compound heterozygote, with global developmental delay, intellectual disability, spastic diplegia and ataxia, and no CH signs. Its variants are written as p.Ala927Thr (NM_133631.3, c.2779G>A) and p.Ser699Asn (c.2096G>A).
- A monoallelic variant in early-onset epileptic encephalopathy, and Huang 2022 (ref 35), are cited but not tabulated.

## 3. Mechanism discussion (verbatim)

- **Variant location:** "Both ROBO1 variants identified in our patient are located on the CCO and CC1 segments of the ROBO1 intracellular domain." The novel Val1253Met lies in the cytoplasmic tail, and "may play a key role in downstream signaling". The authors state "further functional studies are required".
- **Notch crosstalk:** "ROBO1 enhances Hes1, a key component of the NOTCH pathway". "ROBO1 and ROBO2 receptors upregulate the NOTCH ligands, Jag1 and Jag2, while down-regulating Dll1 expression."
- **GPR161:** "a direct interaction between ROBO/SLIT signaling and GPR161 has not been described". Via Sonic Hedgehog, any link is speculative.
- **Genotype-phenotype:** "patients with PSIS predominantly carry nonsense or frameshift variants", and CH cases "more commonly harbor missense variants". "The vast majority of these missense variants are currently classified as VUS." In Table 4 the missense count is 2 of 5, so the CH claim rests mainly on the index case and the authors' broader literature.
- **Inheritance:** "The majority of the reported ROBO1 variants are inherited in an autosomal dominant manner." For this case, "the compound heterozygosity points towards an autosomal recessive inheritance".
- **Variable expression:** "extremely variable phenotypes among family members exhibiting incomplete penetrance". Monozygotic twins with identical variants differed, suggesting modifier alleles.
- **Novel features:** "our patient exhibits craniofacial dysmorphisms, not previously reported in ROBO1-related cases". The ventricular enlargement and midline liver are "described here for the first time in association with ROBO1 variants".
- **Oligogenic model:** The NOTCH3 and GPR161 variants "may exert a modifying or synergistic effect on the phenotype". Against pathogenicity, the father "does not exhibit any pituitary characteristics". The authors call ROBO1 "the primary and most likely pathogenic finding".
- **Limitations:** No dedicated section. The text says "Further functional and segregation studies are necessary", and the VUS interpretation is uncertain. This is a single patient.
- **Conclusion:** "Our case together with previously reported patients, support ROBO1 as a potential causative gene in CH." The authors recommend ROBO1 testing for CH with midline abnormalities.

## 4. Discrepancies to check against the original

- The Ala972Thr variant appears as NM_002941 c.2914G>A in the Results, but as NM_133631.3 c.2779G>A p.(Ala927Thr) in the Discussion. The authors do not reconcile these.
- Table 1 prolactin (0.93 ng/mL) is below the stated reference range, and the text does not address it.
- The Discussion says both variants are in the intracellular domain. Table 2 lists dbSNP IDs for the variants the text calls novel.

# Pituitary Hormone Deficiency, Combined or Isolated, 8 (CPHD8): research report

**Causal gene and scope.** This report covers MONDO:0957208 / OMIM:620303, caused by variants in **ROBO1** (HGNC:10249, chromosome 3p12.3). I followed those identifiers and treated heterozygous ROBO1-related pituitary disease as the core entity. Biallelic ROBO1 disease is reported separately where it overlaps.

**Evidence limits**
- The literature is small: case reports, a few exome cohorts and one endocrine-focused mouse study.
- The OMIM entry, gnomAD and the PanelApp pages could not be opened. OMIM content comes via MedGen, and PanelApp content via search extracts.
- I read Dateki 2019 in full. Most of Bashamboo 2017, Markopoulou 2025, Liu 2020 and Kirk 2026 was retrieved as page text.
- Items marked † come from machine-extracted page summaries or search extracts, not text I could check word for word.
- Short quotations other than Dateki's should be string-matched against PubMed before being loaded as exact quotes.

---

## 1. Disease information

**Overview.** CPHD8 is an autosomal dominant developmental disorder in which one or more pituitary hormones are deficient.
- Growth hormone (GH) deficiency with short stature is the core finding. TSH, ACTH and LH/FSH deficiency are variable, and central diabetes insipidus is rare ([MedGen C5830375](https://www.ncbi.nlm.nih.gov/medgen/C5830375)).
- Many patients are diagnosed with pituitary stalk interruption syndrome (PSIS): a thin or absent stalk, an absent or ectopic posterior pituitary, and anterior pituitary hypoplasia. The triad may be incomplete (MedGen).

| Resource | Identifier |
|---|---|
| MONDO | MONDO:0957208 (pituitary hormone deficiency, combined or isolated, 8) |
| OMIM | 620303 (phenotype); 602430 (gene) |
| Other cross-references | DOID:0061018; GARD:0026788; MedGen 1841011; UMLS C5830375 |
| Parent | MONDO:0013099 (combined pituitary hormone deficiencies, genetic form), which carries Orphanet:95494 and SNOMED CT 718182008 |
| Related | MONDO:0019828 (pituitary stalk interruption syndrome); MONDO:0957210 (neurooculorenal syndrome) |

- **Codes not found:** the MONDO record lists no Orphanet or SNOMED code for CPHD8 itself. I retrieved no disease-specific ICD-10, ICD-11 or MeSH code.
- **Synonyms:** CPHD8 is the only synonym in MedGen. The other names in the request are descriptive.
- **Data origin:** aggregated resources (OMIM, MedGen, MONDO) built on individual case reports and cohorts, not health-record data.

---

## 2. Etiology

**Primary cause.** Germline heterozygous ROBO1 variants, most convincingly loss-of-function variants.
- Bashamboo et al. sequenced 25 PSIS cases and found ROBO1 variants in five patients from three families. They concluded that "mutations in ROBO1 contribute to PSIS and associated ocular anomalies" ([PMID 28402530](https://pubmed.ncbi.nlm.nih.gov/28402530/)).
- Scala et al. found a 343.7 kb deletion of 3p12.3 including ROBO1 in an affected girl and her affected father, supporting haploinsufficiency ([PMID 30530901](https://pubmed.ncbi.nlm.nih.gov/30530901/)).

**Strength of the gene–disease link.** It is credible but not settled.
- Genomics England PanelApp rates ROBO1 amber (moderate), while PanelApp Australia rates it green (high)† ([UK](https://panelapp.genomicsengland.co.uk/panels/483/gene/ROBO1), [Australia](https://panelapp-aus.org/panels/3236/gene/ROBO1/)).
- Unaffected carriers are common in the published families (section 9).

**Genetic risk and modifiers**
- Expressivity probably depends on other loci. Dateki et al. suggest "expressivity depending on other genetic and environmental factors" ([PMID 30692597](https://pubmed.ncbi.nlm.nih.gov/30692597/)).
- No modifier gene has been proven. NOTCH3 and GPR161 variants of uncertain significance (VUS) were proposed as modifiers in one neonate, but the unaffected father carried both ([PMID 40884218](https://pubmed.ncbi.nlm.nih.gov/40884218/)).

**Environmental, protective and gene–environment factors**
- None is established for CPHD8.
- In 78 patients with ectopic posterior pituitary, breech presentation was more frequent in variant-positive patients (5/15 vs 1/63, P = 0.003). This covers all genes, not ROBO1 alone ([PMID 36042976](https://pubmed.ncbi.nlm.nih.gov/36042976/)). Breech birth may be a consequence of fetal hypopituitarism rather than a cause; that is my inference.
- I found no protective variants or exposures.

---

## 3. Phenotypes

**How the frequencies were derived.** I pooled 16 reported heterozygous patients with usable hormone data:
- five from Bashamboo ([28402530](https://pubmed.ncbi.nlm.nih.gov/28402530/))
- eight from Martinez-Mayer† ([38717911](https://pubmed.ncbi.nlm.nih.gov/38717911/))
- one each from Liu ([31448886](https://pubmed.ncbi.nlm.nih.gov/31448886/)), Misgar ([38444307](https://pubmed.ncbi.nlm.nih.gov/38444307/)) and Scala ([30530901](https://pubmed.ncbi.nlm.nih.gov/30530901/))

Hormone details for Misgar and Scala come from the review tables in [PMID 40884218](https://pubmed.ncbi.nlm.nih.gov/40884218/). These counts are my own calculation. Patients were found because of pituitary disease, so the figures overstate frequency among all carriers. Three of the eight Martinez-Mayer patients carry only VUS.

### Endocrine and imaging features

| Phenotype | Frequency | Onset, severity, course | HPO term |
|---|---|---|---|
| GH deficiency | 16/16 | Congenital; childhood recognition; lifelong | HP:0000824 (Decreased response to growth hormone stimulation test) |
| Isolated GH deficiency | 8/16 | May progress to combined deficiency | as above |
| Short stature | Near universal in cases | −2 to −5 SD in Bashamboo | HP:0004322 (Short stature) |
| Low IGF-1 | 5/5 in Bashamboo (−2.2 to −5.5 SD) | Laboratory abnormality | HP:0030353 (Decreased circulating insulin-like growth factor 1 concentration) |
| TSH deficiency | 7/16 (44%) | Variable | HP:0011787 (Central hypothyroidism) |
| ACTH deficiency | 6/16 (38%) | Potentially life-threatening | HP:0002920 (Decreased circulating ACTH concentration) |
| LH/FSH deficiency | 4/16 (25%); underestimated in prepubertal children | Micropenis or absent puberty | HP:0000044 (Hypogonadotropic hypogonadism) |
| Prolactin deficiency | 1/16 | Laboratory abnormality | HP:0008202 (Reduced circulating prolactin concentration) |
| Central diabetes insipidus | 1/16 | Rare | HP:0000863 (Central diabetes insipidus) |
| Anterior pituitary hypoplasia | 5/5 in Bashamboo | Congenital, structural | HP:0010627 (Anterior pituitary hypoplasia) |
| Ectopic posterior pituitary | Common; "absent" in 4/5 and ectopic in 1/5 in Bashamboo's table | Congenital | HP:0011755 (Ectopic posterior pituitary) |
| Interrupted or absent stalk | 5/5 in Bashamboo | Congenital | HP:0034978 (Interrupted pituitary stalk); HP:0034976 (Absent pituitary stalk) |
| Duplicated stalk | One patient (Scala) | Congenital | No HPO term found |

### Extra-pituitary features (heterozygous patients)

| Phenotype | Frequency | HPO term |
|---|---|---|
| Strabismus | 4/16 | HP:0000486 (Strabismus) |
| Hypermetropia | 2/16 (twins) | HP:0000540 (Hypermetropia) |
| Ptosis | 1/16 | HP:0000508 (Ptosis) |
| Optic nerve hypoplasia with blindness | 1/16 | HP:0000609 (Optic nerve hypoplasia) |
| Neonatal hypoglycemia | At least 2/16 (Bashamboo patient 2; Misgar) | HP:0001998 (Neonatal hypoglycemia) |
| Hyponatremia | 1/16 (Na 117 mmol/L, with seizures) | HP:0002902 (Hyponatremia) |

- Transient cardiomyopathy (Bashamboo patient 4) and an atrial septal defect with developmental delay (Scala) are single observations.
- A 2023 conference abstract describes a 13-year-old boy with PSIS, bicuspid aortic valve, vascular ring and renal dysplasia. His heterozygous intronic variant (c.1343-56G>C) is of unknown pathogenicity ([ESPE P1-156](https://abstracts.eurospe.org/hrp/0097/hrp0097p1-156)).

### Biallelic patients: broader and usually more severe

Dateki's homozygous patient had GH, TSH, prolactin, LH, FSH and ACTH deficiency. He also had:
- HP:0001249 (Intellectual disability)
- HP:0000407 (Sensorineural hearing impairment)
- HP:0000054 (Micropenis) and HP:0000028 (Cryptorchidism)
- HP:0002908 (Conjugated hyperbilirubinemia)
- HP:0002079 (Hypoplasia of the corpus callosum)

These features should not be annotated as typical of heterozygous CPHD8.

**Quality of life.** I found no EQ-5D, SF-36 or PROMIS data for CPHD8. The burdens that can be inferred are daily hormone replacement, adrenal-crisis risk, short stature and visual problems.

---

## 4. Genetic and molecular information

**Gene.** ROBO1, roundabout guidance receptor 1: HGNC:10249, NCBI Gene 6091, Ensembl ENSG00000169855, UniProt Q9Y6N7, OMIM 602430 ([HGNC](https://rest.genenames.org/fetch/symbol/ROBO1)).

### Reported heterozygous variants (NM_002941)

| Variant | Type | Phenotype | Notes | Source |
|---|---|---|---|---|
| c.2928_2929delG, p.Ala977Glnfs*40 | Frameshift | Isolated GH deficiency, PSIS, eye anomalies (twins) | Unaffected father carries it | 28402530 |
| c.3450G>T, p.Tyr1114Ter | Nonsense | Isolated GH deficiency, PSIS, ptosis | Unaffected mother carries it; also printed as p.Tyr1150Ter, which fits c.3450 | 28402530 |
| c.719G>C, p.Cys240Ser | Missense, second Ig domain | GH/TSH deficiency (child); complete anterior deficiency (aunt) | ClinVar: conflicting classifications | 28402530 |
| c.1690C>T, p.Pro564Ser | Missense | GH, TSH, ACTH deficiency, PSIS | Mother has thin stalk and small anterior lobe; ClinVar: VUS | 31448886 |
| 343.7 kb deletion at 3p12.3 | Copy-number loss | Pituitary hypoplasia, stalk duplication | Affected father | 30530901 |
| c.4852del, p.Glu1618Asnfs*5 | Frameshift | Combined deficiency plus diabetes insipidus | – | 38444307, 40884218 |
| c.2647C>T, p.Gln883* | Nonsense | Discordant identical twins: combined vs isolated GH deficiency | De novo† | 38717911 |
| c.1463G>A, p.Trp488* | Nonsense | Isolated GH deficiency, PSIS† | – | 38717911 |
| c.1529dupT, p.Gln511fs | Frameshift | Isolated GH deficiency† | – | 38717911 |
| c.4510C>T, p.Arg1504* | Nonsense | Combined deficiency, optic nerve hypoplasia† | – | 38717911 |
| p.Ile78Met; p.Asn244Asp; p.Met1607Ile | Missense | Isolated or combined deficiency† | VUS† | 38717911 |

Silva et al. reported four more ROBO1 cases: p.S18*, p.R1427C, p.M1229I and p.Q1227H ([36042976](https://pubmed.ncbi.nlm.nih.gov/36042976/)). One case was homozygous. The maximum population frequencies of p.Q1227H (0.004) and p.M1229I (0.0015) are high for a rare dominant disorder, so I would not treat these two as established causes.

**ClinVar.** A search for ROBO1 with this disease name returned seven records:

| Record | Variant | Classification |
|---|---|---|
| VCV004081917 | p.Gln1539Ter | Pathogenic (no assertion criteria) |
| VCV005019103 | p.Arg404Ter | Likely pathogenic |
| VCV004854049 | p.Arg1532fs | Likely pathogenic |
| VCV004849509 | p.His118fs | Likely pathogenic |
| VCV002692578 | c.2440_2442+4del | Likely pathogenic |
| VCV000995978 | p.Pro564Ser | Uncertain significance |
| VCV000978578 | p.Cys240Ser | Conflicting |

**Population frequency**
- Bashamboo's variants were absent from dbSNP138, ExAC, 1000 Genomes and 512 control men.
- However, heterozygous ROBO1 loss-of-function variants "are described in the ExAC database" (PMID 30692597). Rarity and predicted truncation alone therefore do not prove causality.
- gnomAD constraint values could not be retrieved.

**Origin and consequence**
- All reported variants are germline.
- The proposed effect is loss of function through haploinsufficiency. Nonsense-mediated decay is predicted, not demonstrated. I found no functional assay of any CPHD8 missense variant.
- A de novo p.D422G variant causing epileptic encephalopathy appeared neomorphic in *Drosophila*, so not all ROBO1 variants act by simple loss ([PMID 35348658](https://pubmed.ncbi.nlm.nih.gov/35348658/)).

**Genotype–phenotype.** Markopoulou et al. state that "patients with PSIS predominantly carry nonsense or frameshift variants". Numbers are too small for clinical prediction.

**Epigenetics and chromosomal changes.** No epigenetic data were found. The 3p12.3 microdeletion is the only structural lesion I found.

---

## 5. Environmental information

No toxin, lifestyle factor, occupational exposure or infectious agent has been linked to CPHD8. Infectious causes are not applicable to this germline disorder.

---

## 6. Mechanism and pathophysiology

### Causal chain

1. A heterozygous ROBO1 truncation, deletion or missense variant **leads to** reduced functional ROBO1 receptor. *Deletion supports this; mRNA decay is predicted only.*
2. Reduced receptor **results in** weaker Slit–ROBO signaling in the developing forebrain. *Inferred for patients; the axon-guidance role is demonstrated in animals.*
3. Weaker signaling **leads to** abnormal axon guidance, after which the pathway may branch:
   - **3a. Hypothalamo-pituitary branch.** Impaired growth of magnocellular axons from the paraventricular and supraoptic nuclei **results in** a poorly formed stalk and ectopic posterior lobe. *Hypothesis.*
   - **3b. Notch/Hes1 branch.** Altered ROBO1 signaling **may lead to** reduced Hes1 activity and impaired pituitary growth. *Hypothesis.*
   - **3c. Visual branch.** Misguided retinal or oculomotor axons **may result in** strabismus or optic nerve hypoplasia. *Inferred.*
   - **3d. Commissural branch, mainly biallelic disease.** Misrouted axons **result in** callosal and brainstem abnormalities. *Callosal defects demonstrated in knockout mice.*
4. Disturbed contact between oral and neural ectoderm **leads to** anterior pituitary hypoplasia. *Hypothesis.*
5. Pituitary hypoplasia and loss of hypothalamic input **result in** deficiency of GH, then variably TSH, ACTH and LH/FSH. *The hormone deficits are observed; the link to loss of input is inferred.*
6. Hormone deficiency **leads to** growth failure, hypoglycemia, hypothyroidism, adrenal insufficiency and hypogonadism.

### Evidence for the key steps

- **Mechanism is unresolved.** Dateki et al. write that the "pathological mechanisms of invisible stalk and pituitary dysfunction in patients with ROBO1 mutations remain obscure". They propose steps 3a and 4 as a hypothesis.
- **Developmental gap.** Bashamboo et al. noted that Robo1's role in mouse posterior pituitary development "has not been investigated".
- **Hes1 link.** Hes1-deficient mice have "anterior lobe hypoplasia" ([PMID 17367776](https://pubmed.ncbi.nlm.nih.gov/17367776/)). Whether CPHD8 variants alter Hes1 has not been tested.
- **Axon guidance (mouse).** Robo1 knockouts have axon pathfinding and cortical interneuron migration defects ([PMID 16690755](https://pubmed.ncbi.nlm.nih.gov/16690755/)).
- **Protein domain (computational).** Cys240Ser lies in the second Ig domain, and the authors suggest it could disturb SLIT2 binding.

### Ontology suggestions

- **GO processes and components:** GO:0035385 (Roundabout signaling pathway); GO:0007411 (axon guidance); GO:0016199 (axon midline choice point recognition); GO:0001764 (neuron migration); GO:0021983 (pituitary gland development); GO:0071666 (Slit-Robo signaling complex)
- **Cell types:** CL:0002312 (somatotroph); CL:0000476 (thyrotroph); CL:0002309 (corticotroph); CL:0000437 (gonadtroph, spelled this way in the ontology); CL:0011003 (magnocellular neurosecretory cell)

**Metabolic, immune and omics evidence.** Metabolic effects are secondary to hormone loss. I found no evidence of immune involvement, and no patient transcriptomic, proteomic, metabolomic, single-cell, spatial or CRISPR-screen data for CPHD8.

---

## 7. Anatomical structures affected

| Level | Structure |
|---|---|
| Primary organ | UBERON:0000007 (pituitary gland) |
| Pituitary parts | UBERON:0002196 (adenohypophysis); UBERON:0002198 (neurohypophysis); UBERON:0002434 (pituitary stalk) |
| Likely developmental sites | UBERON:0001898 (hypothalamus); UBERON:0005356 (Rathke's pouch) |
| Secondary, mainly biallelic | UBERON:0002336 (corpus callosum); pons, midbrain, kidney |
| Subcellular | GO:0005886 (plasma membrane); GO:0030424 (axon) |

The endocrine system is primary, and the visual system is the most frequent extra-endocrine site. The pituitary defect is midline. Eye findings can be unilateral, such as left ptosis or right strabismus.

---

## 8. Temporal development

- **Onset:** the malformation is congenital, but recognition varies. Bashamboo's patients were evaluated between 1.0 and 27.7 years.
- **Presentation:** either acute neonatal or childhood hypoglycemia, or insidious growth failure.
- **Course:** chronic and lifelong. No formal staging exists.
- **Progression:** in a 2026 PSIS cohort (n = 31, not ROBO1-specific), new hormone deficits appeared during follow-up in 30.0% of systemic-onset and 38.1% of growth-predominant patients ([PMID 42865853](https://pubmed.ncbi.nlm.nih.gov/42865853/)).
- **Remission:** none reported, and none expected for a structural defect.
- **Critical periods:** embryonic pituitary formation; the neonatal period, for hypoglycemia and cortisol deficiency; the first three years, for thyroid-dependent brain development†; and the years before epiphyseal fusion, for growth.

---

## 9. Inheritance and population

**Epidemiology**
- No prevalence or incidence figure exists for CPHD8.
- PSIS overall is usually estimated at 0.5 per 100,000 live births ([PMID 40539145](https://pubmed.ncbi.nlm.nih.gov/40539145/)). One review prints 0.5 per 1,000,000† ([PMC11374187](https://pmc.ncbi.nlm.nih.gov/articles/PMC11374187/)).
- Congenital hypopituitarism overall is estimated at 1 in 4,000 to 1 in 10,000 ([PMID 33634051](https://pubmed.ncbi.nlm.nih.gov/33634051/)).

**ROBO1 yield in cohorts**

| Cohort | ROBO1 yield | Source |
|---|---|---|
| PSIS, France | 5/25 patients (three families) | 28402530 |
| Ectopic posterior pituitary | 4/78 | 36042976 |
| Congenital hypopituitarism, Argentina | 7/137 families†; most prevalent affected gene | 38717911 |
| Combined deficiency, Korea | One of five genes that together explained 19.2% of 26 tested; ROBO1 count not given | [39778407](https://pubmed.ncbi.nlm.nih.gov/39778407/) |

**Genetics**
- **Inheritance:** HP:0000006 (Autosomal dominant inheritance). A biallelic, more severe form also occurs.
- **Penetrance:** HP:0003829 (Typified by incomplete penetrance). Phenotypically normal parents carried the variant in Bashamboo's twin and sporadic families and in Dateki's family. No numerical estimate exists.
- **Subclinical disease:** some apparently unaffected carriers may have undetected findings. Liu's carrier mother was 146 cm tall with a thin stalk and small anterior lobe.
- **Expressivity:** highly variable, even between identical twins†.
- **Consanguinity:** relevant to biallelic disease; Dateki's parents were first cousins.
- **Not reported:** anticipation, founder effects, germline mosaicism and carrier frequency.

**Demographics.** Cases come from French, Italian, Chinese, Kashmiri, Argentinian and Japanese families, with no evident ethnic clustering. My pooled heterozygous series has 10 males and 6 females. PSIS overall shows male predominance (33 boys, 19 girls in [PMID 33270637](https://pubmed.ncbi.nlm.nih.gov/33270637/)).

---

## 10. Diagnostics

**Laboratory tests**
- Measure IGF-1, stimulated GH, free T4 with TSH, cortisol with ACTH, LH/FSH with sex steroids, prolactin, sodium and glucose. Add paired serum and urine osmolality if polyuria is present.
- Neonates need a different approach: "dynamic tests of GH secretion cannot be performed in the neonatal period" (PMID 33634051). That review accepts a random GH of 5 ng/mL or less in the first week, together with another deficiency or the imaging triad†.
- Example (Liu): cortisol 0.55 µg/dL, peak GH 0.3 ng/mL, IGF-1 25 ng/mL, free T4 8.6 pmol/L.

**Imaging.** Pituitary NCIT:C16809 (Magnetic Resonance Imaging) is central; thin 2–3 mm T1 and T2 slices are advised†. In a 51-patient PSIS cohort, multiple deficiency occurred in 18/23 with an absent stalk, 3/8 with an interrupted stalk and 2/20 with a thin stalk ([PMID 42892598](https://pubmed.ncbi.nlm.nih.gov/42892598/)).

**Other assessments.** Biopsy and electrophysiology have no routine role. Eye examination is justified by the reported anomalies. Hearing, renal and cardiac assessment is reasonable when features suggest it or variants are biallelic (my recommendation).

**Genetic testing (suggested approach)**
1. Use a hypopituitarism panel containing ROBO1, or NCIT:C101295 (Whole Exome Sequencing), preferably as a trio.
2. Include copy-number analysis or microarray, because a ROBO1 deletion has caused disease.
3. Consider genome sequencing if negative. I found no CPHD8-specific yield data.
4. Classify missense variants cautiously, and image or hormonally test carrier parents before calling them unaffected.

Mitochondrial and repeat-expansion testing have no specific role. There are no omics-based diagnostics and no formal CPHD8 criteria.

**Differential diagnosis**

| Condition | Distinguishing point |
|---|---|
| PROP1- or POU1F1-related deficiency | Usually non-syndromic |
| HESX1, SOX2, OTX2, GLI2, LHX3, LHX4 and similar | Usually syndromic; separated by sequencing |
| Neurooculorenal syndrome (biallelic ROBO1) | Kidney, brain, eye and heart anomalies |
| Acquired hypopituitarism | Tumor, trauma, infiltration or radiation history |

**Screening.** No CPHD8 newborn screening exists. Cascade testing of relatives is reasonable, with incomplete penetrance explained.

---

## 11. Outcome and prognosis

- **Survival:** no CPHD8 survival, life-expectancy or mortality data were found. Untreated ACTH deficiency is a recognized potential cause of neonatal death†.
- **Growth:** in an adult PSIS cohort of 14, 11 had received childhood GH and "13 of 14 patients reached their calculated target height" ([PMID 43003121](https://pubmed.ncbi.nlm.nih.gov/43003121/)). This is not ROBO1-specific.
- **Long-term morbidity:** in the same cohort, 10 had fatty liver disease, 10 had dyslipidemia and 4 had low bone density.
- **Complications:** hypoglycemia, seizures, hyponatremia, adrenal crisis, cholestasis and infertility.
- **Cholestasis:** in congenital hypopituitarism, liver injury resolved in all children after a median of 6 months of replacement ([PMID 29935878](https://pubmed.ncbi.nlm.nih.gov/29935878/)).
- **Neurodevelopment:** Dateki's table lists no developmental delay in Bashamboo's five heterozygous patients. Dateki's homozygous patient could not speak meaningful words or sit alone at age 5.
- **Prognostic factors (inferred):** ACTH deficiency, delayed diagnosis, absent stalk and biallelic genotype. No validated biomarker exists.

---

## 12. Treatment

Treatment is hormone replacement, NCIT:C15599 (Hormone Replacement Therapy). It corrects deficits but not the malformation. Doses below are from a neonatal review ([PMID 33634051](https://pubmed.ncbi.nlm.nih.gov/33634051/))† and must be checked against current guidance.

| Deficit | Treatment | Details |
|---|---|---|
| ACTH | NCIT:C555 (Therapeutic Hydrocortisone); CHEBI:17650 (cortisol) | 9–12 mg/m²/day in 3–4 doses; double or triple during illness |
| TSH | NCIT:C62080 (Levothyroxine); CHEBI:18332 (L-thyroxine) | 10–15 µg/kg/day in neonates; monitor free T4, not TSH |
| GH | NCIT:C837 (Somatropin) | 0.16–0.24 mg/kg/week; may unmask cortisol or thyroid deficiency |
| Vasopressin | NCIT:C61701 (Desmopressin); CHEBI:4450 (desmopressin) | Low starting dose; overtreatment is more dangerous than undertreatment |
| LH/FSH, male infants | NCIT:C2299 (Testosterone) | 25 mg IM every 4 weeks for 3 months for micropenis |

**Sequence.** Exclude or treat cortisol deficiency before starting levothyroxine: "Before starting treatment with LT4, it is extremely important to exclude cortisol deficiency"†. For acute hypoglycemia, the same review says cortisol deficiency "should be excluded" promptly.

**Outcomes in ROBO1 patients**
- Liu's patient had "a good response" to saline and hydrocortisone, then began levothyroxine and GH.
- In Markopoulou's neonate, hypoglycemia did not recur on hydrocortisone and levothyroxine.
- No ROBO1-specific GH response series was found.

**Adult care.** The Endocrine Society guideline covers adult replacement ([PMID 27736313](https://pubmed.ncbi.nlm.nih.gov/27736313/)); its full text was not accessible to me.

**Other approaches**
- Surgery is limited to associated problems such as strabismus, cryptorchidism or cleft. Developmental, visual and hearing support should follow need.
- I found no gene, cell, RNA, targeted or immune therapy for CPHD8, and no genotype-guided or pharmacogenomic recommendation. ClinicalTrials.gov was not searched directly.

---

## 13. Prevention

- **Primary:** none known. Vaccines, behavioral changes and environmental measures do not prevent this disorder.
- **Secondary:** early testing of infants with hypoglycemia, prolonged jaundice, micropenis or midline defects, and evaluation of relatives.
- **Tertiary:** stress-dose steroid education, regular reassessment for new hormone deficits, and growth, bone and metabolic monitoring.
- **Counseling:** NCIT:C15240 (Genetic Counseling). Each child of a heterozygous carrier has a 50% chance of inheriting the variant, but the chance of disease is lower and cannot be quantified. If both parents carry variants, discuss the 25% risk of biallelic disease.
- **Reproductive testing:** technically possible for a confirmed pathogenic variant, but prediction of severity is poor.

---

## 14. Other species and natural disease

| Species | Gene | NCBI Gene ID |
|---|---|---|
| NCBITaxon:10090 (Mus musculus) | Robo1 | 19876 |
| Rattus norvegicus | Robo1 | 58946 |
| Danio rerio | robo1 | 30769 |

- I found no naturally occurring ROBO1-related pituitary disease in animals. OMIA was not searched directly, so this is not a confirmed absence.
- Slit–Robo axon guidance is conserved: flies lacking *robo1* show "very severe midline crossing defects", partly rescued by wild-type cDNA (PMID 35348658).
- Zoonotic transmission is not applicable.

---

## 15. Model organisms

MGI lists no curated CPHD8 mouse model ("Models (0)"; [MGI disease page](https://www.informatics.jax.org/disease/OMIM:620303)). It does list 28 Robo1 alleles ([MGI:1274781](https://www.informatics.jax.org/marker/MGI:1274781)).

| Model | Findings | Relevance |
|---|---|---|
| Robo1 knockout, exon 5 deletion ([16690755](https://pubmed.ncbi.nlm.nih.gov/16690755/)) | Death at birth; callosal and hippocampal commissure defects | Models brain wiring; pituitary not studied |
| Robo1 knockout, mixed B6/129S background ([42678668](https://pubmed.ncbi.nlm.nih.gov/42678668/)) | Survive birth; growth failure by 3 weeks; median survival 172 days; low GH and IGF-1 at 23 days | Closest endocrine model |
| ENU-induced Robo1 mutant (MGI) | Craniofacial and cardiac anomalies, polycystic kidneys | Resembles biallelic disease |
| *Drosophila robo1* null and human-variant models ([35348658](https://pubmed.ncbi.nlm.nih.gov/35348658/)) | Midline crossing defects; variant-specific effects | Useful for testing variants |

**How well the 2026 mouse matches CPHD8.** The match is partial.
- **Similar:** postnatal growth failure with early low GH and IGF-1.
- **Different:** pituitary histology showed "no overt differences between genotypes", no stalk defect was reported, GH was modestly higher by 2 months, and IGF-1 no longer differed.
- **Dosage mismatch:** heterozygous mice were similar in size to wild type, whereas human disease is usually heterozygous.
- **Other limits:** small samples (survival analysis: 6 wild type, 5 knockout). Early hair graying and lung changes suggest wider effects that could themselves lower GH.

**Most useful missing models:** conditional hypothalamic or pituitary Robo1 knockouts, patient-variant knock-ins and human hypothalamic–pituitary organoids.

---

## Key uncertainties for curation

1. **Penetrance is incomplete and unmeasured.** Record it qualitatively.
2. **Missense evidence is weak.** p.Pro564Ser is a VUS and p.Cys240Ser is conflicting in ClinVar.
3. **The mechanism from ROBO1 loss to stalk interruption is inferred,** not demonstrated.
4. **Keep heterozygous and biallelic phenotypes separate.** Biallelic truncating or mixed variants cause syndromic kidney and urinary tract anomalies ([PMID 35227688](https://pubmed.ncbi.nlm.nih.gov/35227688/)). One compound heterozygote had severe neurodevelopmental disease ([PMID 28286008](https://pubmed.ncbi.nlm.nih.gov/28286008/)) with no pituitary abnormality according to Dateki.
5. **Source errors to avoid copying:**
   - Dateki calls c.1342+1G>A a splice-acceptor variant, but the +1 position is a splice donor.
   - Dateki's table omits the gonadotropin deficiency that Bashamboo reports for patient 5.
   - Misgar's patient is 2.9 years old in the abstract but 2.7 in the later review.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 25 |
| Resolved | 24 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 6 |
| Quoted claims found in source | 4 |
| Quoted claims **not** found in source | 2 |
| References weighed for topical relevance | 24 |
| On topic | 20 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `PMID:29935878` (3 mentions) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:30692597` *(abstract only)*: "expressivity depending on other genetic and environmental factors"
  - closest text in source: "The genetic causes of combined pituitary hormone deficiency remain elusive in most patients"
- `PMID:30692597` *(abstract only)*: "are described in the ExAC database"
  - closest text in source: "Recently, incompletely penetrant heterozygous mutations in ROBO1 have been described in patients with pituitary stalk interruption syndrome"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 69 |
| Resolved | 29 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 35 |
| Not in the configured ontologies | 5 |
| Terms whose name was checked | 25 |
| Terms named correctly | 25 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:620303` (3 mentions)
- `DOID:0061018` (1 mention)
- `GARD:0026788` (1 mention)
- `Orphanet:95494` (1 mention)
- `MGI:1274781` (3 mentions)

### Terms the ontology service could not be reached for

34 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `MONDO:0013099` (1 mention)
- `GO:0007411` (1 mention)
- `GO:0001764` (1 mention)
- `GO:0021983` (1 mention)
- `GO:0071666` (1 mention)
- `CL:0002312` (1 mention)
- `CL:0000476` (1 mention)
- `CL:0002309` (1 mention)
- `CL:0000437` (1 mention)
- `CL:0011003` (1 mention)
- `UBERON:0000007` (1 mention)
- `UBERON:0002196` (1 mention)
- `UBERON:0002198` (1 mention)
- `UBERON:0002434` (1 mention)
- `UBERON:0001898` (1 mention)
- `UBERON:0005356` (1 mention)
- `UBERON:0002336` (1 mention)
- `GO:0005886` (1 mention)
- `GO:0030424` (1 mention)
- `HP:0000006` (1 mention)
- `HP:0003829` (1 mention)
- `NCIT:C16809` (1 mention)
- `NCIT:C101295` (1 mention)
- `NCIT:C15599` (1 mention)
- `NCIT:C555` (1 mention)
- `CHEBI:17650` (1 mention)
- `NCIT:C62080` (1 mention)
- `CHEBI:18332` (1 mention)
- `NCIT:C837` (1 mention)
- `NCIT:C61701` (1 mention)
- `CHEBI:4450` (1 mention)
- `NCIT:C2299` (1 mention)
- `NCIT:C15240` (1 mention)
- `NCBITaxon:10090` (1 mention)

### Terms whose obsolescence could not be checked

2 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `GO:0035385` (1 mention)
- `GO:0016199` (1 mention)

29 of 69 terms resolved to a current term; the rest could not be looked up either way.