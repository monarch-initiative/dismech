---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-30T17:50:36.783049'
end_time: '2026-12-30T18:00:25.002367'
duration_seconds: 588.22
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Pituitary Hormone Deficiency, Combined or Isolated, 7
  mondo_id: MONDO:0032569
  category: Mendelian
  causal_genes: RNPC3
  omim_id: OMIM:618160
  synonyms: CPHD7; RNPC3-related hypopituitarism; RNPC3 deficiency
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
  web_search_requests: 3
  num_turns: 33
  total_cost_usd: 2.270912835
  session_id: 0f7ff9de-6f0b-4120-b800-dc72f60dfc45
  stop_reason: end_turn
  permission_denials: 5
  denied_tools:
  - Bash
  - Write
  tool_calls: 230
  retrieval_calls: 225
  assistant_text_blocks: 4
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
  total_references: 40
  verified: 38
  not_found: 2
  unverifiable: 0
  confabulation_rate: 0.05
  quotes_checked: 4
  quotes_valid: 4
  relevance_assessed: 38
  on_topic: 17
  off_topic: 3
  off_topic_references:
  - PMID:38499487
  - PMID:19447915
  - PMC:PMC11039992
  unresolved_references:
  - DOI:10.1186/s12902-025-01980-7
  - DOI:10.1093/nar/gkae070
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 67
  verified: 13
  not_found: 0
  obsolete: 0
  unverifiable: 53
  confabulation_rate: 0.0
  labels_checked: 6
  labels_matching: 6
  not_configured: 1
  not_configured_terms:
  - OMIM:618160
  service_unreachable: 52
  obsolescence_unchecked: 7
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Pituitary Hormone Deficiency, Combined or Isolated, 7
- **MONDO ID:** MONDO:0032569 (if available)
- **Causal gene(s):** RNPC3
- **OMIM:** OMIM:618160
- **Synonyms:** CPHD7; RNPC3-related hypopituitarism; RNPC3 deficiency
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Pituitary Hormone Deficiency, Combined or Isolated, 7** covering all of the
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

The script file wasn't permitted, so I'll use direct lookups instead.

Direct network commands aren't permitted, so I'll read pages with the web-fetch tool and use search.

Nine PMIDs were fetched from Europe PMC, all HTTP 200. For the three PMIDs you named, I also fetched the PMC full text, reading it in chunks. The RNPC3 statements from full text are verbatim except where marked. Two of the articles have a ~80k-character span that I could only read as a model summary.

**1. PMID 42054264**
- Title: "Unraveling the Genetic Heterogeneity of Isolated Growth Hormone Deficiency: Insights from the GENHYPOPIT Cohort."
- First author: Aouchiche K. Journal: Horm Res Paediatr, 2026 (print Apr 2026). DOI 10.1159/000551700. PMCID PMC13290134 (open access).
- Abstract: 205 patients with isolated GHD (2017–2024), 23 (11.2%) with a P/LP variant. Mean age at diagnosis 3.9 y; 47% pituitary hypoplasia. 70% of variants in GH-secretion genes (39% GH1, 13% GHRHR, 18% GHSR). GLI2 13%, POU1F1 9%, HESX1 4%, SOX3 4%. 10 new P/LP variants; family analyses n=30; first reported GH1 mosaicism.
- RNPC3: not mentioned.
- Fragment: "Among 205 patients with IGHD, 23 (11.2%) had a pathogenic (P) or likely pathogenic (LP) variant."

**2. PMID 40598088**
- Title: "Progression from isolated growth hormone deficiency to a combined pituitary hormone deficiency in a cohort of paediatrics patients with pituitary morphology abnormalities on MRI."
- First author: Aguilar-Riera C. Journal: BMC Endocr Disord 2025;25:157. DOI 10.1186/s12902-025-01980-7. PMCID PMC12220797 (open access).
- Abstract: 30 patients (20 male), mean follow-up 11.3 ± 3.5 y. 24 IGHD (median follow-up 9.5 y), 6 CPHD (13.5 y). Median age at diagnosis 3.0 y in both groups. MRI: 16 anterior hypoplasia, 5 pituitary stalk interruption, 2 septo-optic dysplasia. NGS positive in 1 of 25 (GLI2). Exome inconclusive in 6; aCGH negative in 8. In CPHD, thyrotropin deficiency was most frequent (80%), then gonadotropin.
- RNPC3: not mentioned.
- Fragment: "Regular follow up of pituitary hormonal function in such patients is advisable due to the risk of new added deficiencies."

**3. PMID 39761998**
- Title: "Connecting genotype and phenotype in minor spliceosome diseases." First author: Norppa AJ. Journal: RNA 2025;31(3):284–299. DOI 10.1261/rna.080337.124. PMCID PMC11874965 (open access). Review.
- Abstract: no numeric results; it reviews minor spliceosome structure and minor spliceosomopathies. Body numbers: about 750 minor introns in about 700 genes, and at least 11 minor spliceosomopathies.
- RNPC3 statements (verbatim page text unless noted):
  - Section 2a: "PDCD7 also affects the higher-order di-snRNP formation by interacting with the RNPC3 protein."
  - Section 2b: "The other component, RBM41, is a recently identified paralog of RNPC3."
  - Section 3 intro: the text says "four" protein components, then lists five, RNPC3 among them, as having recessive loss-of-function disorders.
  - Table 1, RNPC3 row (congenital hypopituitarism, CH): growth hormone deficiency, growth restriction, pituitary hypoplasia, prolactin deficiency, hypothyroidism, ovarian insufficiency, mild microcephaly.
  - Section 3b: "Minor spliceosomopathy linked to the RNPC3 mutations P474T/R502X was originally described." It also says the condition "has now been renamed as congenital hypopituitarism (CH)."
  - Section 3b: "The majority of individuals with pathogenic RNPC3 mutations are compound heterozygous or homozygous." Heterozygotes carry a frameshift, nonsense, or splice mutation in the second allele.
  - Section 3b: "The most detailed experimental evidence is available for the P474T mutation." R502X "leads to RNPC3 mRNA decay by NMD." Other named missense variants: G148A, P162S, Y443C, L483F, F410V.
  - Section 5: in a mouse CH model, "the animals carrying RNPC3 disease mutations were found to be phenotypically normal."
  - Reference list (verbatim): ref. 81, "Expanding the phenotype of biallelic RNPC3 variants associated with growth hormone deficiency."
- U11/U12-65K: the review uses the name RNPC3 for this protein. I saw no separate U11/U12-65K patient statements.
- Coverage: verbatim for characters 0–79,832 and 139,916–179,832, which is the reference list. Characters 79,832–139,916 were read only as a model summary, which reported no further RNPC3 body statements. Characters 179,832–191,755 were summary only and are references.
- Fragments: "Presently, this group includes ten recessive congenital disorders caused by loss-of-function mutations"; "PDCD7 also affects the higher-order di-snRNP formation by interacting with the RNPC3 protein"; "the animals carrying RNPC3 disease mutations were found to be phenotypically normal".

**4. PMID 39417960**
- Title: "The molecular basis of hypoprolactinaemia." First author: Finn BP. Journal: Rev Endocr Metab Disord 2024;25(6):967–983. DOI 10.1007/s11154-024-09906-9. No PMCID; not in PMC, not open access, so no full-text fetch was made.
- Abstract (review): congenital hypopituitarism occurs at 1:4,000–10,000. PROP-1, POU1F1, and LHX3/4 account for most documented genetic causes. No mutations in the prolactin gene itself have been described to date.
- RNPC3: yes, in the abstract. It lists prolactin-pathway polymorphisms "ranging from RNA spliceosome mutations (RNPC3) to loss of function mutations in IGSF-1." This is literature context, not patient data.
- Fragments: "ranging from RNA spliceosome mutations (RNPC3) to loss of function mutations in IGSF-1"; "Congenital hypopituitarism occurs with an incidence of 1:4,000-10,000 cases".

**5. PMID 38499487**
- Title: "Distinct functions for the paralogous RBM41 and U11/U12-65K proteins in the minor spliceosome." First author: Norppa AJ. Journal: Nucleic Acids Res 2024;52(7):4037–4052. DOI 10.1093/nar/gkae070. PMCID PMC11039992 (open access).
- Abstract (no numbers): RBM41 is a novel minor spliceosome component and a paralog of U11/U12-65K. The C-terminal RRMs of both bind U12 and U6atac 3′ stem-loops with comparable affinity. RBM41 associates with DHX8 and Cajal bodies. RBM41 knockout cells are viable but show altered U12-type 3′ splice site usage.
- Body numbers: K_d for RBM41 RRM is 2.14 µM (U12) and 3.78 µM (U6atac). The 65K C-RRM is about 2-fold tighter (1.04 and 2.07 µM). 37 alternative splicing events in 26 genes after knockout, including about 3-fold enrichment of alternative 3′ss usage.
- RNPC3 statements:
  - Results (verbatim): "a paralog of the U11/U12-65K protein (RNPC3)".
  - Discussion (verbatim): "the U11/U12-65K P474T mutation associated with isolated growth hormone deficiency has been shown to reduce" the U11/U12 di-snRNP levels, owing to a folding defect in the C-RRM.
  - Discussion (verbatim): an 84C > U mutation "compromises the U12 3′-terminal stem-loop integrity" and "leads to early onset cerebellar ataxia."
  - Coverage: verbatim for characters 0–79,832 and 139,916 to the end, which is the reference list. Characters 79,832–139,916 were summary only. That summary says there is no RNPC3 patient content, but it also says P474T does not appear, which the verbatim Discussion contradicts. I relied on the verbatim text.
- Fragments: "RBM41 has no previously recognized cellular function but has been identified as a paralog of U11/U12-65K"; "Finally, while RBM41 knockout cells are viable, they show alterations in U12-type 3′ splice site usage."; "the U11/U12-65K P474T mutation associated with isolated growth hormone deficiency has been shown to reduce".

**6. PMID 27736313 (your GH / thyroid / glucocorticoid question)**
- Title: "Hormonal Replacement in Hypopituitarism in Adults: An Endocrine Society Clinical Practice Guideline." First author: Fleseriu M. Journal: J Clin Endocrinol Metab 2016;101(11):3888–3921. DOI 10.1210/jc.2016-2118. No PMCID; not in PMC. The record lists a free PDF via Unpaywall, which I did not fetch.
- Abstract: adult hypopituitarism guideline. GRADE method, six-expert Task Force, two commissioned systematic reviews.
- The abstract does not state any recommendation on growth hormone, thyroid replacement, or the order of glucocorticoid before thyroxine. The only related wording is that it addresses "specific therapeutic decisions to decrease the risk of co-morbidities due to hormonal over-replacement or under-replacement." The answer to your question would need the full text, which I have not read.
- RNPC3: not mentioned.
- Fragment: "this guideline addresses important clinical issues regarding the evaluation and management of hypopituitarism in adults."

**7. PMID 30266296**
- Title: "Screening a large pediatric cohort with GH deficiency for mutations in genes regulating pituitary development and GH secretion: Frequencies, phenotypes and growth outcomes." First author: Blum WF. Journal: EBioMedicine 2018;36:390–400. DOI 10.1016/j.ebiom.2018.09.026. PMCID PMC6197701 (open access).
- The Europe PMC record has no abstract text. It has keywords and MeSH only (genetics, pituitary, hypopituitarism, short stature, GHD). No numbers are available from the record, and I did not read the full text.
- RNPC3: not mentioned in the record.
- Fragment (title): "Screening a large pediatric cohort with GH deficiency for mutations in genes regulating pituitary development".

**8. PMID 27884013**
- Title: "Guidelines for Growth Hormone and Insulin-Like Growth Factor-I Treatment in Children and Adolescents: Growth Hormone Deficiency, Idiopathic Short Stature, and Primary Insulin-Like Growth Factor-I Deficiency." First author: Grimberg A (Pediatric Endocrine Society). Journal: Horm Res Paediatr 2016;86(6):361–397. DOI 10.1159/000452150. No PMCID; not in PMC. The record lists a free Karger PDF, which I did not fetch.
- Abstract: GRADE-based pediatric GH/IGF-I guideline covering GHD, ISS, and primary IGF-I deficiency. It adds recombinant IGF-I. No numbers.
- RNPC3: not mentioned.
- Fragment: "This guideline provides recommendations for the clinical management of children and adolescents with growth failure".

**9. PMID 32893467**
- Title: "Defective minor spliceosome mRNA processing results in isolated familial growth hormone deficiency." First author: Argente J. Journal: EMBO Mol Med 2020;12(9):e13133. DOI 10.15252/emmm.202013133. PMCID PMC7507420 (free in Europe PMC; not fetched).
- Europe PMC types this record as a "Published Erratum" / correction, with an "Erratum for" link to PMID 32462814. It has no abstract text, so I cannot summarise the findings from this record. There are no numbers, and RNPC3 is not named in the record.
- Fragment (title): "Defective minor spliceosome mRNA processing results in isolated familial growth hormone deficiency".

URLs read:
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=ext_id:{PMID}%20AND%20SRC:MED&format=json&resultType=core for each of the nine PMIDs
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11874965 at offsets 0, 39916, and 139916
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11039992 at offsets 0, 39916, and 139916

# Pituitary Hormone Deficiency, Combined or Isolated, 7 (CPHD7): Disease Characteristics Report

**Scope.** This report covers MONDO:0032569 (isolated growth hormone deficiency, type 5), OMIM 618160. It is caused by biallelic (autosomal recessive) variants in **RNPC3**, HGNC:18666 (RNPC3), at 1p21.1. RNPC3 encodes the U11/U12-65K protein of the minor spliceosome.

**How to read the evidence**
- **Read in full or main text:** Akin 2022 and Bezen 2022.
- **Read as extracted full or partial text:** Argente 2014, Martos-Moreno 2018, Verberne 2020 and Norppa 2025.
- **Read as abstracts only:** Yamada 2021, Yavas Abali 2024, Norppa 2018, Netter 2009, Doggett 2018, Markmiller 2014 and Li 2024.
- **Not retrieved:** the OMIM entry (access refused) and any Orphanet record.
- **Pooled counts** marked "my tally" are my own additions across papers, not published figures.

## Summary

- **Core phenotype.** Severe postnatal growth failure from near-absent growth hormone (GH), usually with low prolactin and a small anterior pituitary. Thyroid-stimulating hormone (TSH) deficiency is variable. ACTH has been normal wherever it was reported.
- **Beyond the pituitary.** Ovarian insufficiency affects most females. Neuropathy, intellectual disability, congenital cataract, microcephaly and brain atrophy occur in some families.
- **Rarity.** I count 22 genotyped patients in 13 families (my tally).
- **Mechanism.** RNPC3 loss of function destabilises the U11/U12 di-snRNP and impairs splicing of U12-type introns. The link from there to each affected tissue is largely inferred.
- **Treatment.** Recombinant GH works well when taken regularly. No disease-modifying therapy or registered trial was found.

---

## 1. Disease information

**Overview.** The disorder was first described in three sisters "affected with severe isolated growth hormone deficiency and pituitary hypoplasia" ([PMID 24480542](https://pubmed.ncbi.nlm.nih.gov/24480542/), 2014). Later families showed wider pituitary and extra-pituitary involvement. A 2025 review notes that the condition is now called congenital hypopituitarism in the minor spliceosome literature ([PMID 39761998](https://pubmed.ncbi.nlm.nih.gov/39761998/)).

| Identifier | Value | Source |
|---|---|---|
| MONDO | MONDO:0032569 (isolated growth hormone deficiency, type 5) | OLS4 |
| OMIM phenotype / gene | 618160 / 618016 | [MedGen](https://www.ncbi.nlm.nih.gov/medgen/1648500); HGNC |
| MedGen / UMLS | 1648500 / C4748435 | [MedGen](https://www.ncbi.nlm.nih.gov/medgen/1648500) |
| Disease Ontology | 0061016 | [MGI](https://www.informatics.jax.org/disease/OMIM:618160) |
| GARD | 25704 | Linked from MedGen |
| Gene / protein | NCBI Gene 55599 / UniProt Q96LT9 | NCBI; [UniProt](https://rest.uniprot.org/uniprotkb/Q96LT9.json) |
| Orphanet, ICD-10/11, MeSH | No disease-specific code retrieved | – |

**Synonyms.** CPHD7; IGHD5 (former name); isolated growth hormone deficiency type 5 or type V; RNPC3-related hypopituitarism. Gene aliases are RBM40, SNRNP65, KIAA1839 and FLJ20008 (HGNC).

**Source of information.** The evidence comes from individual case reports and small family series, plus aggregated resources (OMIM, MedGen, HPO, ClinVar). It does not come from registries or EHR cohorts.

---

## 2. Etiology

**Cause.** Germline biallelic loss-of-function or hypomorphic RNPC3 variants cause the disease. Parents tested were unaffected heterozygotes ([PMID 24480542](https://pubmed.ncbi.nlm.nih.gov/24480542/); [PMID 34906446](https://pubmed.ncbi.nlm.nih.gov/34906446/)).

**Risk factors**
- **Family history.** Having two carrier parents is the main risk factor.
- **Consanguinity.** Five of nine pedigrees in the largest series were first-degree consanguineous ([PMID 34906446](https://pubmed.ncbi.nlm.nih.gov/34906446/)). The Y443C patient was born to second cousins ([PMID 35792517](https://pubmed.ncbi.nlm.nih.gov/35792517/)).
- **Sex.** Sex appears to change expression rather than risk. Ovarian insufficiency affects females, and some males have a milder growth course ([PMID 34906446](https://pubmed.ncbi.nlm.nih.gov/34906446/)).

**Not established.** I found no evidence for environmental risk factors, protective factors or gene–environment interactions. One plausible secondary influence is delayed thyroid treatment. Verberne et al. suggested that untreated congenital hypothyroidism might partly explain developmental delay in their family, because the island had no newborn screening ([PMID 32462814](https://pubmed.ncbi.nlm.nih.gov/32462814/)).

---

## 3. Phenotypes

### Patients reported (my tally)

| Report | Genotyped patients | Origin | Main features |
|---|---|---|---|
| Argente 2014; re-reported in Akin 2022 | 3 sisters | Romanian-origin, Spain | Severe GH deficiency; later ovarian insufficiency; neuropathy in 1 |
| Akin 2022, additional patients | 12 (8 families) | Turkish, Turkish-origin Macedonian, Russian, Albanian-origin Italian | Severe GH deficiency, low prolactin, variable TSH deficiency, ovarian insufficiency, neuropathy |
| Verberne 2020 | 3 siblings | Caribbean | GH, TSH and prolactin deficiency, cataract, developmental delay |
| Yamada 2021 | 1 | Not stated in the abstract | Severe microcephalic dwarfism, intellectual disability |
| Bezen 2022 | 1 | Turkey (reporting centre) | Extreme growth failure, brain atrophy |
| Yavas Abali 2024 | 2 siblings | Not stated in the abstract | Hypopituitarism with neuropathy |

This gives 22 patients (13 female, 9 male) in 13 families. Bezen et al. instead counted "20 patients from eight families" before their own case. Counts differ between papers, partly because the Spanish sisters and Macedonian brothers were reported more than once.

### Endocrine and growth features

| Feature | HPO term | Frequency and detail | Evidence |
|---|---|---|---|
| Severe GH deficiency | HP:0000824 (Decreased response to growth hormone stimulation test); HP:0034323 (Reduced circulating growth hormone concentration) | 15/15 in Akin; peak GH ≤0.6 ng/mL. IGF-1 and IGFBP-3 "almost undetectable" | [34906446](https://pubmed.ncbi.nlm.nih.gov/34906446/) |
| Postnatal growth failure | HP:0008850 (Severe postnatal growth retardation); HP:0003510 (Severe short stature) | 15/15; −4.1 to −8.9 SDS at presentation by the text (the table lists −9.6 for one sister). Birthweight normal | [34906446](https://pubmed.ncbi.nlm.nih.gov/34906446/) |
| Low prolactin | HP:0008202 (Reduced circulating prolactin concentration) | 10/12 measured in Akin (my count from Table 1, reference 3.5–25 ng/mL); 3/3 in Verberne | [34906446](https://pubmed.ncbi.nlm.nih.gov/34906446/); [32462814](https://pubmed.ncbi.nlm.nih.gov/32462814/) |
| Anterior pituitary hypoplasia | HP:0010627 (Anterior pituitary hypoplasia) | 13/15. Posterior pituitary was normally placed in all | [34906446](https://pubmed.ncbi.nlm.nih.gov/34906446/) |
| Central hypothyroidism | HP:0011787 (Central hypothyroidism) | Variable. Mild thyroid dysfunction in all Turkish patients, two needing levothyroxine; overt in 3/3 Verberne siblings | [34906446](https://pubmed.ncbi.nlm.nih.gov/34906446/); [32462814](https://pubmed.ncbi.nlm.nih.gov/32462814/) |
| Delayed bone age | HP:0002750 (Delayed skeletal maturation) | 3/3 in the first family; bone age 2 years at age 20 in the Y443C patient | [24480542](https://pubmed.ncbi.nlm.nih.gov/24480542/); [35792517](https://pubmed.ncbi.nlm.nih.gov/35792517/) |
| Central adiposity | HP:0001956 (Truncal obesity) | Qualitative | [32462814](https://pubmed.ncbi.nlm.nih.gov/32462814/) |

### Reproductive features

| Feature | HPO term | Frequency and detail | Evidence |
|---|---|---|---|
| Ovarian insufficiency | HP:0008209 (Premature ovarian insufficiency); HP:0000815 (Hypergonadotropic hypogonadism) | "eight of nine affected females" | [34906446](https://pubmed.ncbi.nlm.nih.gov/34906446/) |
| Raised FSH | HP:0008232 (Elevated circulating follicle stimulating hormone level) | Can appear before puberty (24.8 IU/L at age 8; 30.1 at age 3) | [34906446](https://pubmed.ncbi.nlm.nih.gov/34906446/) |
| Primary amenorrhoea | HP:0000786 (Primary amenorrhea) | No spontaneous menarche in the five Turkish girls | [34906446](https://pubmed.ncbi.nlm.nih.gov/34906446/) |
| Delayed puberty | HP:0000823 (Delayed puberty) | 3/3 in Verberne | [32462814](https://pubmed.ncbi.nlm.nih.gov/32462814/) |

- **Diagnostic certainty.** The 8/9 figure should be read with care. The authors say a definitive diagnosis "cannot be made as yet" in the 3-year-old Russian girl. One Spanish sister had regular cycles with only mildly raised gonadotropins ([PMID 34906446](https://pubmed.ncbi.nlm.nih.gov/34906446/)).
- **Conflicting pattern.** Two Verberne siblings were labelled *hypo*gonadotropic. Akin et al. point out that supporting biochemical data were not provided.
- **Males.** Five males completed normal puberty, and one fathered a healthy child ([PMID 34906446](https://pubmed.ncbi.nlm.nih.gov/34906446/)).

### Neurological, ocular and craniofacial features

| Feature | HPO term | Frequency and detail | Evidence |
|---|---|---|---|
| Peripheral neuropathy | HP:0009830 (Peripheral neuropathy); HP:0007178 (Motor polyneuropathy) | 4/15 in Akin (four pedigrees); 2/2 in Yavas Abali. Onset or recognition from age 5 to 22 years in Akin | [34906446](https://pubmed.ncbi.nlm.nih.gov/34906446/); [37463572](https://pubmed.ncbi.nlm.nih.gov/37463572/) |
| Raised CPK | HP:0003236 (Elevated circulating creatine kinase activity) | In all four Akin neuropathy patients | [34906446](https://pubmed.ncbi.nlm.nih.gov/34906446/) |
| Pes cavus | HP:0001761 (Pes cavus) | One patient, at 22 years | [34906446](https://pubmed.ncbi.nlm.nih.gov/34906446/) |
| Intellectual disability or developmental delay | HP:0001249 (Intellectual disability); HP:0001263 (Global developmental delay) | 3/3 Verberne; also Yamada, Bezen and the Yavas Abali proband. One mild case in Akin; development normal in the first family | [32462814](https://pubmed.ncbi.nlm.nih.gov/32462814/); [33650182](https://pubmed.ncbi.nlm.nih.gov/33650182/) |
| Congenital cataract | HP:0000519 (Developmental cataract) | 3/3 genotyped Verberne siblings, all operated | [32462814](https://pubmed.ncbi.nlm.nih.gov/32462814/) |
| Microcephaly | HP:0000252 (Microcephaly) | Mild in the first family; severe in Yamada; −17.03 SDS in Bezen | [24480542](https://pubmed.ncbi.nlm.nih.gov/24480542/); [35792517](https://pubmed.ncbi.nlm.nih.gov/35792517/) |
| Brain atrophy | HP:0002506 (Diffuse cerebral atrophy); HP:0001272 (Cerebellar atrophy) | One patient | [35792517](https://pubmed.ncbi.nlm.nih.gov/35792517/) |
| Spasticity | HP:0001257 (Spasticity) | One patient, with contractures and truncal hypotonia | [35792517](https://pubmed.ncbi.nlm.nih.gov/35792517/) |
| Seizures | HP:0001250 (Seizure) | One patient; responded to valproate | [34906446](https://pubmed.ncbi.nlm.nih.gov/34906446/) |
| Facial features | HP:0002007 (Frontal bossing); HP:0005280 (Depressed nasal bridge); HP:0000218 (High palate) | Frontal bossing 3/3 in the first family; slightly high palate in all Turkish patients | [24480542](https://pubmed.ncbi.nlm.nih.gov/24480542/); [34906446](https://pubmed.ncbi.nlm.nih.gov/34906446/) |

**Uncertain association.** Rapidly progressive glomerulonephritis occurred in one patient. The authors could not say whether it was causal or coincidental ([PMID 34906446](https://pubmed.ncbi.nlm.nih.gov/34906446/)).

**Quality of life.** No study using a formal instrument was found. Likely burdens, by inference, are short stature, daily injections, infertility, and disability in neurologically affected patients. One family declined further GH treatment partly because of the injection burden ([PMID 32462814](https://pubmed.ncbi.nlm.nih.gov/32462814/)).

**Annotation gap.** HPO currently lists only 11 terms for OMIM 618160, mostly from the first family. It has no entries for prolactin deficiency, ovarian insufficiency, hypothyroidism, cataract or neuropathy ([HPO](https://ontology.jax.org/api/network/annotation/OMIM:618160)).

---

## 4. Genetic and molecular information

### Protein

U11/U12-65K has two RNA recognition motifs (RRMs), at residues 27–102 and 420–503. Residues 1–257 are needed for PDCD7 interaction ([UniProt Q96LT9](https://rest.uniprot.org/uniprotkb/Q96LT9.json)). The C-terminal RRM binds hairpin III of U12 snRNA, bridging the U11 and U12 snRNPs ([PMID 19447915](https://pubmed.ncbi.nlm.nih.gov/19447915/)).

### Reported variants (NM_017619)

| Variant | Type | Context | Classification notes |
|---|---|---|---|
| c.1420C>A, p.Pro474Thr | Missense, RRM2 | Shared allele in all four compound-heterozygous Akin pedigrees | ClinVar pathogenic; gnomAD about 0.00001–0.00003 |
| c.1504C>T, p.Arg502Ter | Nonsense | With P474T in the first family | ClinVar pathogenic; gnomAD about 0.00001–0.00002 |
| c.1449A>T, p.Leu483Phe | Missense, RRM2 | Homozygous in five Turkish pedigrees | ClinVar pathogenic; absent from gnomAD v2.1.1 |
| c.613C>T, p.Arg205Ter | Nonsense | Akin series | ClinVar pathogenic, multiple submitters |
| c.1421del, p.Pro474fs | Frameshift | Akin series | ClinVar pathogenic |
| c.624+1G>T | Splice donor | ClinVar only; no clinical report confirmed | ClinVar pathogenic |
| c.259C>T, p.Gln87Ter | Nonsense | Verberne siblings | gnomAD 3.53E-5, African population only, no homozygotes |
| c.443G>C, p.Gly148Ala | Missense | Verberne siblings | **Conflict:** authors called it VUS; ClinVar lists pathogenic without assertion criteria |
| c.261dup, p.Leu88Thrfs*11 | Frameshift | Yamada patient | ClinVar pathogenic |
| c.1228T>G, p.Phe410Val | Missense | Yamada patient | Authors: likely pathogenic by ACMG |
| c.1328A>G, p.Tyr443Cys | Missense, RRM2 | Homozygous, Bezen patient | **VUS** by ACMG per the authors; absent from gnomAD |
| c.484C>T, p.Pro162Ser | Missense | Homozygous, Yavas Abali siblings | Classification not in the abstract |
| c.357_358dup, p.Arg120fs | Frameshift | ClinVar only (evaluated October 2026) | Pathogenic, single submitter with criteria |

Sources: [34906446](https://pubmed.ncbi.nlm.nih.gov/34906446/), [24480542](https://pubmed.ncbi.nlm.nih.gov/24480542/), [32462814](https://pubmed.ncbi.nlm.nih.gov/32462814/), [33650182](https://pubmed.ncbi.nlm.nih.gov/33650182/), [35792517](https://pubmed.ncbi.nlm.nih.gov/35792517/), [37463572](https://pubmed.ncbi.nlm.nih.gov/37463572/), and [ClinVar](https://www.ncbi.nlm.nih.gov/clinvar/?term=RNPC3%5Bgene%5D).

**Curation cautions**
- **P474T numbering.** The 2014 and 2018 papers print c.1320C>A. Codon 474 begins at c.1420, so c.1420C>A (used by ClinVar and Akin) is consistent with the protein change.
- **ClinVar evidence level.** My search returned 11 pathogenic records, but only two were submitted with assertion criteria. The search did not capture records labelled only "likely pathogenic".
- **PRMT6 confounder.** The Turkish L483F patients were also homozygous for PRMT6 p.P350R, about 4 Mb away. Mice with the PRMT6 variant had normal growth and pituitary GH content, which argues against a major effect, though only one line and few animals were assayed ([PMID 34906446](https://pubmed.ncbi.nlm.nih.gov/34906446/)).

**Functional class.** Loss of function. All variants are germline, and I found no complete biallelic null genotype. That fits the embryonic lethality of mouse knockouts (Section 15) and suggests that some residual function is needed for survival (inference).

**Genotype–phenotype.** No firm correlation exists. The reported missense changes G148A and P162S lie outside both RRMs, within the PDCD7-interaction region (my mapping onto UniProt coordinates). Both families had combined deficiency with extra-pituitary features, but the numbers are too small for a conclusion.

**Modifiers and chromosomal abnormalities.** None were identified as causes. Affected females tested in the Akin series were 46,XX.

**Epigenetics.** In flies and human cells, 65K/RNPC3 interacts with ANKRD11, an HDAC3 cofactor. Fly *65K* mutants showed altered histone acetylation and neural defects ([PMID 38837887](https://pubmed.ncbi.nlm.nih.gov/38837887/), 2024). Relevance to patients is untested.

---

## 5. Environmental information

No toxin, lifestyle factor or infectious agent has been implicated. This category does not apply to the primary cause.

---

## 6. Mechanism and pathophysiology

### Causal chain

1. **Biallelic RNPC3 variants** lead to reduced or defective 65K protein. *Demonstrated in patient cells.* The R502X transcript undergoes nonsense-mediated decay, though a nuclear-retained long-3′UTR isoform escapes it. P474T disrupts folding of the C-terminal RRM and lowers protein stability ([PMID 29255062](https://pubmed.ncbi.nlm.nih.gov/29255062/)).
2. **Defective 65K** results in weaker binding to U12 and U6atac snRNAs. *Demonstrated in vitro:* the variants "impair the binding of 65K to U12 and U6atac snRNAs" ([PMID 29255062](https://pubmed.ncbi.nlm.nih.gov/29255062/)).
3. **Weaker binding** leads to loss of the U11/U12 di-snRNP, the complex that recognises U12-type introns. *Demonstrated:* native gels showed nearly complete loss of functional di-snRNP in patient nuclear extracts ([PMID 24480542](https://pubmed.ncbi.nlm.nih.gov/24480542/)).
4. **Loss of the di-snRNP** causes mis-splicing of a subset of minor introns. *Demonstrated in patient blood-derived cells.* Outcomes include intron retention, exon skipping and use of cryptic U2-type sites.
5. **Mis-splicing** results in fewer or abnormal proteins. *Partly inferred.* Transcript defects were measured, but protein consequences largely were not.
6. **The pathway then branches by tissue:**
   - **6a. Pituitary.** Defective transcripts lead to impaired development or function of somatotrophs, lactotrophs and thyrotrophs, which results in GH, prolactin and TSH deficiency. *Inferred;* no patient pituitary tissue has been studied.
   - **6b. Ovary.** Mis-splicing of ovarian genes may lead to follicle depletion and ovarian insufficiency. *Hypothesised.* NUP107 and MCMBP are the named candidates.
   - **6c. Peripheral nerve.** Defective HARS1 and GARS1 splicing may lead to neuropathy. *Splicing defect demonstrated in blood cells; causal link speculative.*
   - **6d. Brain and lens.** Reduced splicing capacity may impair progenitor growth or survival, leading to microcephaly, atrophy and cataract. *Inferred by analogy with other minor spliceosome disorders.*
7. **GH deficiency** leads to low IGF-1, which results in growth failure, delayed bone age, low bone density and excess fat. *Supported by reversal with GH treatment* ([PMID 29866761](https://pubmed.ncbi.nlm.nih.gov/29866761/)).

### Supporting detail

**Scale of the splicing defect.** Minor introns make up about 0.35% of human introns, in roughly 700–800 genes ([PMID 32462814](https://pubmed.ncbi.nlm.nih.gov/32462814/)). In patient cells, 21 of 522 assessable genes had significantly reduced U12-type splicing efficiency. Aberrant products were 5–30% of spliced mRNA in tested genes ([PMID 24480542](https://pubmed.ncbi.nlm.nih.gov/24480542/)).

**Candidate pituitary targets.** "Defective transcripts include preprohormone convertases SPCS2 and SPCS3 and actin-related ARPC5L genes" ([PMID 24480542](https://pubmed.ncbi.nlm.nih.gov/24480542/)). About 30% of SPCS2 transcripts were aberrant in patients. These genes have not been tested directly for a role in GH deficiency.

**Why only some tissues?** This is unresolved. The original authors proposed that a mild general defect is tolerated in most tissues but not in developing somatotrophs.

**Developmental expression.** RNPC3 is expressed in human embryonic forebrain, hypothalamus and Rathke's pouch, and also in spinal cord and spinal ganglia. In mice it persists in the pituitary to 18.5 days, and in adult ovary it is found mainly in granulosa cells ([PMID 34906446](https://pubmed.ncbi.nlm.nih.gov/34906446/)).

**Paralogue.** RBM41 is a 65K paralogue that binds the same snRNA stem-loops but acts at a different stage ([PMID 38499487](https://pubmed.ncbi.nlm.nih.gov/38499487/), 2024). I found no evidence that it compensates in patients.

**Immune, metabolic and single-cell data.** No immunodeficiency has been reported in patients. In mice, B-cell deletion of Rnpc3 impairs germinal centre responses ([PMID 40170400](https://pubmed.ncbi.nlm.nih.gov/40170400/), 2025). No patient proteomic, metabolomic, single-cell or spatial data were found.

### Suggested terms

- **Biological process and function:** GO:0000398 (mRNA splicing, via spliceosome); GO:0030626 (U12 snRNA binding); GO:0030624 (U6atac snRNA binding); GO:0021984 (adenohypophysis development); GO:0030252 (growth hormone secretion); GO:0070459 (prolactin secretion); GO:0070460 (thyroid-stimulating hormone secretion); GO:0001541 (ovarian follicle development).
- **Cell types:** CL:0002312 (somatotroph); CL:0002311 (mammotroph); CL:0000476 (thyrotroph); CL:0000501 (granulosa cell); CL:0000023 (oocyte); CL:0000100 (motor neuron).

---

## 7. Anatomical structures affected

| Level | Structure | Term |
|---|---|---|
| Primary organ | Anterior pituitary | UBERON:0002196 (adenohypophysis) |
| Developmental origin | Rathke's pouch | UBERON:0005356 (Rathke's pouch) |
| Possible contributor | Hypothalamus | UBERON:0001898 (hypothalamus) |
| Females | Ovary | UBERON:0000992 (ovary) |
| Some patients | Peripheral nerve | UBERON:0001021 (nerve) |
| Some patients | Lens; cerebellum | UBERON:0000965 (lens of camera-type eye); UBERON:0002037 (cerebellum) |
| Subcellular | Nucleus; minor spliceosome | GO:0005634 (nucleus); GO:0005689 (U12-type spliceosomal complex); GO:0034693 (U11/U12 snRNP) |

**Laterality.** Reported cataract was bilateral in the ungenotyped Verberne sibling, demyelination was symmetric in one Spanish sister, and brain atrophy was symmetric in the Bezen patient.

---

## 8. Temporal development

- **Onset.** The defect is congenital. Birth size is typically normal, and growth failure appears in infancy or early childhood. Presentation in the Akin series ranged from 1.1 to 14 years.
- **Endocrine course.** Deficits are chronic and can accumulate. Central hypothyroidism was found at 14.5 years in one patient first seen at 3.2 years ([PMID 34906446](https://pubmed.ncbi.nlm.nih.gov/34906446/)).
- **Ovarian course.** Gonadotropins fell relatively at ages 3–6 years, then rose progressively.
- **Neuropathy.** It can emerge late, for example at 16 and 22 years.
- **Remission.** None is documented hormonally. Two brothers grew normally after stopping GH, yet peak GH on retesting stayed below 0.3 ng/mL ([PMID 34906446](https://pubmed.ncbi.nlm.nih.gov/34906446/)).
- **Key windows (inference).** Infancy matters for thyroid replacement and cataract surgery. Childhood matters for GH. The prepubertal years matter for ovarian assessment.

---

## 9. Inheritance and population

- **Inheritance.** HP:0000007 (Autosomal recessive inheritance).
- **Penetrance.** Pituitary disease appears complete in reported biallelic individuals, but ascertainment bias is strong. Extra-pituitary features show variable expression.
- **Prevalence.** Unknown for this disorder. For all congenital hypopituitarism, incidence is quoted as 1 in 4,000 to 1 in 10,000 ([PMID 33634051](https://pubmed.ncbi.nlm.nih.gov/33634051/)).
- **Contribution to GH deficiency.** Apparently very small.
  - The GENHYPOPIT abstract reported pathogenic or likely pathogenic variants in 23 of 205 patients (11.2%) and names no RNPC3 cases ([PMID 42054264](https://pubmed.ncbi.nlm.nih.gov/42054264/), 2026).
  - An earlier cohort found mutations in 92 of 917 patients (10%). RNPC3 is not in its gene table ([PMID 30266296](https://pubmed.ncbi.nlm.nih.gov/30266296/), 2018).
- **Possible founder effect.** L483F occurred in five families "living in geographically close areas in Turkey", within a shared homozygous region. This suggests a founder allele, but the authors' text does not formally establish one.
- **Recurrent allele.** P474T appears in Romanian-origin, Turkish-origin Macedonian, Russian and Albanian-origin families. A shared ancestral haplotype is possible but untested in what I read.
- **Sex ratio.** 13 female to 9 male (my tally), too few to interpret.
- **Anticipation and germline mosaicism.** Not reported.

---

## 10. Diagnostics

**When to suspect it.** Severe early GH deficiency with low prolactin, a small anterior pituitary, a normally placed posterior pituitary and intact ACTH is suggestive. Raised FSH in a girl, neuropathy, or congenital cataract strengthens the suspicion (synthesis of the case series above).

**Laboratory and imaging work-up**
- IGF-1, IGFBP-3 and GH stimulation testing.
- Free T4 with TSH. TSH can be normal despite central hypothyroidism; it was 4.1 mU/L with free T4 of 0.25 ng/dL in the Y443C patient ([PMID 35792517](https://pubmed.ncbi.nlm.nih.gov/35792517/)).
- Prolactin, morning cortisol and ACTH.
- FSH, LH and estradiol, with pelvic ultrasound in girls.
- Pituitary and brain MRI, and bone age.
- CPK and nerve conduction studies if gait, reflexes or foot shape are abnormal.
- Eye examination.

In neonates, dynamic GH testing is not feasible. Diagnosis can rest on growth data, MRI and low growth factors ([PMID 33634051](https://pubmed.ncbi.nlm.nih.gov/33634051/)).

**Genetic testing**
- **Exome sequencing:** NCIT:C101295 (Whole Exome Sequencing) identified the gene in the first family and in several later ones. Phase should be confirmed in the parents.
- **Panels:** RNPC3 is on the Genomics England and PanelApp Australia pituitary hormone deficiency panels. Search results described it as green (high evidence), but I could not open the pages to verify this.
- **RNA studies:** RNA-seq or RT-PCR for U12-type intron retention could help interpret missense VUS such as G148A and Y443C. This is a research approach, not a validated test.
- **Array and karyotype:** Useful to exclude other causes. A karyotype is relevant in girls with short stature and ovarian insufficiency.
- **Mitochondrial or repeat testing:** Not indicated for this diagnosis.

**Differential diagnosis**

| Condition | Distinguishing point |
|---|---|
| GH1 deletion | Can produce anti-GH antibodies on treatment; none were seen with RNPC3 ([29866761](https://pubmed.ncbi.nlm.nih.gov/29866761/)) |
| GHRHR deficiency | Another monogenic isolated GH deficiency; separated by gene testing |
| POU1F1 deficiency | Overlapping gene for combined pituitary deficiency; separated by gene testing |
| PROP1, LHX3 or LHX4 deficiency | Other combined deficiencies; separated by gene testing |
| RNU4ATAC disorders | Microcephalic primordial dwarfism from another minor spliceosome gene ([35792517](https://pubmed.ncbi.nlm.nih.gov/35792517/)) |
| Turner syndrome | Short stature with ovarian insufficiency; excluded by karyotype |

**Screening.** No disease-specific newborn screen exists. Cascade testing of siblings is reasonable once familial variants are known.

---

## 11. Outcome and prognosis

- **Survival.** No survival statistics exist. Adults are reported, including a man who fathered a child at 30.
- **Deaths.** The Y443C patient died at 21 of respiratory failure ([PMID 35792517](https://pubmed.ncbi.nlm.nih.gov/35792517/)). A Verberne sibling with cataract and hypotonia died at 3.5 months of presumed aspiration, but was not genotyped ([PMID 32462814](https://pubmed.ncbi.nlm.nih.gov/32462814/)).
- **Growth.** Good with adherent GH treatment (Section 12). Without treatment, stature stays extremely short in most patients.
- **Morbidity.** Infertility risk in females, progressive neuropathy in some, and lasting intellectual disability in the more severe families.
- **Prognostic factors.** None are validated. Early treatment and adherence appear to matter for height. Neurological involvement appears to mark a worse outlook (inference from few cases).

---

## 12. Treatment

### Growth hormone

NCIT:C837 (Somatropin); CHEBI:749556 (somatropin). The first family received 0.025–0.035 mg/kg/day by daily injection ([PMID 29866761](https://pubmed.ncbi.nlm.nih.gov/29866761/)).

| Patient | Start | Latest reported height |
|---|---|---|
| 1 | 15.5 y, −5.9 SDS | −2.2 SDS at year 4; 150.3 cm at age 20 |
| 2 | 8.1 y, −5.0 SDS | −0.7 SDS at 14.5 y |
| 3 | 6.0 y, −6.7 SDS | −1.9 SDS at 12.3 y |

- **Other benefits.** Lumbar bone density Z-scores improved in the first year. Body fat fell from 44.1% to 27.2% in patient 1.
- **Wider series.** "Growth responses to rhGH therapy were excellent in all patients." Ten regularly treated patients changed by 1.1 to 7.5 SDS over 1–9 years ([PMID 34906446](https://pubmed.ncbi.nlm.nih.gov/34906446/)).
- **Interruption.** One girl's growth fell to 0.5 cm/year during a 21-month break.
- **Poor response.** One Verberne sibling had "Almost no effect on growth" after a short course complicated by poor follow-up ([PMID 32462814](https://pubmed.ncbi.nlm.nih.gov/32462814/)).
- **Safety.** No anti-GH antibodies formed in the first family. No specific adverse events were described, but the numbers are very small.

### Other hormone replacement

- **Levothyroxine:** NCIT:C62080 (Levothyroxine); CHEBI:18332 (L-thyroxine), for central hypothyroidism. Cortisol deficiency should be excluded in congenital hypopituitarism ([PMID 33634051](https://pubmed.ncbi.nlm.nih.gov/33634051/)). ACTH was intact in reported RNPC3 patients.
- **Estrogen, then cyclic estrogen/progestagen:** NCIT:C15231 (Estrogen Replacement Therapy); CHEBI:23965 (estradiol). This produced normal breast development and regular withdrawal bleeding in the Turkish girls ([PMID 34906446](https://pubmed.ncbi.nlm.nih.gov/34906446/)).
- **Prolactin:** No replacement was described.

### Supportive care

Cataract surgery was performed in all three genotyped Verberne siblings. Special education, physiotherapy and neuropathy care follow general practice; no RNPC3-specific evidence exists.

### Experimental and advanced therapy

ClinicalTrials.gov returned no studies for "RNPC3" ([search](https://clinicaltrials.gov/search?term=RNPC3)). I found no gene, cell or RNA therapy and no pharmacogenomic guidance.

### Guidelines

None is specific to RNPC3. Applicable general guidelines, whose detailed recommendations I did not read, are:
- Paediatric GH treatment ([PMID 27884013](https://pubmed.ncbi.nlm.nih.gov/27884013/)).
- Adult hypopituitarism ([PMID 27736313](https://pubmed.ncbi.nlm.nih.gov/27736313/)).
- Premature ovarian insufficiency, 2024. It accepts a single FSH above 25 IU for diagnosis ([PMID 39660328](https://pubmed.ncbi.nlm.nih.gov/39660328/)). Whether this applies to prepubertal girls was not addressed in what I read.

### Suggested pathway (synthesis, not a published algorithm)

1. Confirm all pituitary axes and exclude cortisol deficiency.
2. Replace thyroid hormone if needed, and start GH.
3. Recheck thyroid function periodically, because deficits can appear later.
4. Track FSH in girls, and plan pubertal induction and early fertility counselling.
5. Examine nerves and eyes, and monitor development.

---

## 13. Prevention

- **Primary.** The disease cannot be prevented by lifestyle, vaccination or environmental measures. NCIT:C15240 (Genetic Counseling) applies: carrier couples have a 25% risk per pregnancy under standard recessive inheritance. Prenatal or preimplantation testing is technically possible when both variants are known, but I found no published RNPC3 use.
- **Secondary.** Early sibling testing and prompt hormone assessment. Primary TSH-based newborn screening may miss central hypothyroidism, because TSH can be normal (inference from patient data above).
- **Tertiary.** GH adherence, thyroid monitoring, estrogen replacement for bone health, and surveillance for neuropathy. In paediatric GH deficiency with abnormal pituitary MRI generally, regular follow-up is advised "due to the risk of new added deficiencies" ([PMID 40598088](https://pubmed.ncbi.nlm.nih.gov/40598088/), 2025).

---

## 14. Other species and natural disease

- **Natural disease.** I found no naturally occurring RNPC3 disease in animals, but did not search OMIA directly.
- **Orthologues.** Mouse *Rnpc3*, NCBI Gene 67225, NCBITaxon:10090 (Mus musculus). Zebrafish *rnpc3*, NCBI Gene 565672, NCBITaxon:7955 (Danio rerio).
- **Conservation.** Affected residues are widely conserved in vertebrates. The plant orthologue in *Arabidopsis* is also described as indispensable for minor splicing ([PMID 24606192](https://pubmed.ncbi.nlm.nih.gov/24606192/)).
- **Transmission.** Not applicable.

---

## 15. Model organisms

| Model | Findings | Fit to human disease |
|---|---|---|
| Mouse *Rnpc3* L483F knock-in ([34906446](https://pubmed.ncbi.nlm.nih.gov/34906446/)) | Female pituitary GH content reduced (43.4 vs 64.28, p=0.016; significant in one of two lines). Prolactin, LH and FSH unchanged. Ovaries and early fertility normal. Males normal | Partial and mild. No dwarfism or ovarian failure |
| Mouse *Rnpc3* knockout ([30254136](https://pubmed.ncbi.nlm.nih.gov/30254136/)) | "Homozygous Rnpc3-/- embryos died prior to blastocyst implantation". Heterozygotes normal | Shows the gene is essential and supports recessive inheritance |
| Mouse conditional adult deletion ([30254136](https://pubmed.ncbi.nlm.nih.gov/30254136/)) | Weight loss, leukopenia, gut epithelial degeneration; U12-type intron retention in all transcripts tested | More severe than patients; gut disease is not a reported human feature |
| Mouse activated-B-cell deletion ([40170400](https://pubmed.ncbi.nlm.nih.gov/40170400/)) | Impaired germinal centre response, more apoptosis | Mechanistic only |
| Zebrafish *caliban* ([24516132](https://pubmed.ncbi.nlm.nih.gov/24516132/)) | Recessive lethal point mutation; arrested digestive organ development; aberrant U11/U12 snRNPs | Good for splicing biology, not pituitary disease |
| Fly *65K* deletion ([38837887](https://pubmed.ncbi.nlm.nih.gov/38837887/)) | Altered histone acetylation, neural-related defects | Possible insight into neurological features |
| Patient lymphoblastoid and blood cells ([24480542](https://pubmed.ncbi.nlm.nih.gov/24480542/)) | Loss of di-snRNP, U12-type mis-splicing | Direct human evidence, but the wrong tissue |

**Limitations.** Mouse groups were small (4–7 animals per GH assay), and fertility was tested for only 10 weeks from 8 weeks of age. The authors note that the mice may have been too young to show ovarian disease. No human pituitary organoid or iPSC model was found.

---

## Key gaps and conflicts

1. **Tissue specificity is unexplained.** No affected human pituitary, ovary or nerve has been profiled.
2. **Some variants remain uncertain.** G148A and Y443C were VUS according to their reporting authors.
3. **The Y443C case is an outlier.** Its extreme phenotype (height −16.17 SDS, brain atrophy) came from a consanguineous family with a VUS and no functional testing. An additional unrecognised cause cannot be excluded.
4. **Is intellectual disability core?** Yamada et al. call it "a key feature", but most of the 15 patients in the largest series had none reported. It is better curated as variable.
5. **Disease naming lags the evidence.** The MONDO label still reads "isolated", although most patients with adequate testing also had low prolactin.
6. **Abstract-only sources.** Details from Yamada 2021 and Yavas Abali 2024 should be checked against full text before curation.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 40 |
| Resolved | 38 |
| Unresolved (possible confabulation) | 2 |
| Unverifiable | 0 |
| Quoted claims checked | 4 |
| Quoted claims found in source | 4 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 38 |
| On topic | 17 |
| Off topic | 3 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1186/s12902-025-01980-7` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1093/nar/gkae070` (1 mention) - Identifier did not resolve to a record

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:38499487` (4 mentions) - Distinct functions for the paralogous RBM41 and U11/U12-65K proteins in the minor spliceosome.
  - shared terms: none
- `PMID:19447915` (3 mentions) - Functional stabilization of an RNA recognition motif by a noncanonical N-terminal expansion.
  - shared terms: found
- `PMC:PMC11039992` (1 mention) - Distinct functions for the paralogous RBM41 and U11/U12-65K proteins in the minor spliceosome.
  - shared terms: none

Weighed against this report's own most characteristic terms: `patient`, `rnpc3`, `deficiency`, `pituitary`, `growth`, `hormone`, `ovarian`, `found`, `gene`, `prolactin`, `verberne`, `normal`, `sibling`, `variant`, `disease`, `family`, `neuropathy`, `congenital`, `insufficiency`, `cataract`.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 67 |
| Resolved | 13 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 53 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 6 |
| Terms named correctly | 6 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:618160` (4 mentions)

### Terms the ontology service could not be reached for

52 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `HP:0003510` (1 mention)
- `HP:0008232` (1 mention)
- `HP:0000786` (1 mention)
- `HP:0000823` (1 mention)
- `HP:0009830` (1 mention)
- `HP:0007178` (1 mention)
- `HP:0003236` (1 mention)
- `HP:0001761` (1 mention)
- `HP:0001263` (1 mention)
- `HP:0000519` (1 mention)
- `HP:0000252` (1 mention)
- `HP:0002506` (1 mention)
- `HP:0001272` (1 mention)
- `HP:0001257` (1 mention)
- `HP:0001250` (1 mention)
- `HP:0002007` (1 mention)
- `HP:0000218` (1 mention)
- `GO:0000398` (1 mention)
- `GO:0030626` (1 mention)
- `GO:0030624` (1 mention)
- `GO:0021984` (1 mention)
- `GO:0030252` (1 mention)
- `GO:0070459` (1 mention)
- `GO:0070460` (1 mention)
- `GO:0001541` (1 mention)
- `CL:0002312` (1 mention)
- `CL:0002311` (1 mention)
- `CL:0000476` (1 mention)
- `CL:0000501` (1 mention)
- `CL:0000023` (1 mention)
- `CL:0000100` (1 mention)
- `UBERON:0002196` (1 mention)
- `UBERON:0005356` (1 mention)
- `UBERON:0001898` (1 mention)
- `UBERON:0000992` (1 mention)
- `UBERON:0001021` (1 mention)
- `UBERON:0000965` (1 mention)
- `UBERON:0002037` (1 mention)
- `GO:0005634` (1 mention)
- `GO:0005689` (1 mention)
- `GO:0034693` (1 mention)
- `HP:0000007` (1 mention)
- `NCIT:C101295` (1 mention)
- `NCIT:C837` (1 mention)
- `CHEBI:749556` (1 mention)
- `NCIT:C62080` (1 mention)
- `CHEBI:18332` (1 mention)
- `NCIT:C15231` (1 mention)
- `CHEBI:23965` (1 mention)
- `NCIT:C15240` (1 mention)
- `NCBITaxon:10090` (1 mention)
- `NCBITaxon:7955` (1 mention)

### Terms whose obsolescence could not be checked

7 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `HP:0000824` (1 mention)
- `HP:0034323` (1 mention)
- `HP:0008850` (1 mention)
- `HP:0008202` (1 mention)
- `HP:0010627` (1 mention)
- `HP:0008209` (1 mention)
- `HP:0000815` (1 mention)

13 of 67 terms resolved to a current term; the rest could not be looked up either way.