---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-26T21:19:42.606574'
end_time: '2026-12-26T21:30:59.347647'
duration_seconds: 676.74
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Infantile Liver Failure Syndrome 3
  mondo_id: MONDO:0032844
  category: Mendelian
  causal_genes: RINT1
  omim_id: OMIM:618641
  synonyms: not recorded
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
  num_turns: 25
  total_cost_usd: 1.9490838350000002
  session_id: 961f1a40-ea84-4a5c-b8bb-823799d788ea
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 184
  retrieval_calls: 182
  assistant_text_blocks: 5
citation_count: 60
reference_validation:
  total_references: 42
  verified: 38
  not_found: 4
  unverifiable: 0
  confabulation_rate: 0.095
  quotes_checked: 11
  quotes_valid: 9
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:42938340
  relevance_assessed: 38
  on_topic: 21
  unresolved_references:
  - DOI:10.1002/jimd.12707
  - DOI:10.1007/s12098-024-05230-x
  - DOI:10.1172/JCI162836
  - DOI:10.1186/s40246-025-00827-5
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 97
  verified: 86
  not_found: 0
  obsolete: 0
  unverifiable: 5
  confabulation_rate: 0.0
  labels_checked: 78
  labels_matching: 76
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0032844
    reported_labels:
    - OLS4
    - infantile liver failure syndrome 3; ILFS3; OMIM 618641
    - infantile liver failure syndrome 3
    ontology_label: infantile liver failure syndrome 3
  labels_variant: 1
  not_configured: 6
  not_configured_terms:
  - MEDGEN:1684678
  - MIM:618641
  - OMIM:618641
  - NCBIGene:60561
  - MGI:1916233
  - SGD:S000003113
  service_unreachable: 4
  obsolescence_unchecked: 6
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Infantile Liver Failure Syndrome 3
- **MONDO ID:** MONDO:0032844 (if available)
- **Causal gene(s):** RINT1
- **OMIM:** OMIM:618641
- **Synonyms:** not recorded
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Infantile Liver Failure Syndrome 3** covering all of the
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

All seven requests are answered. Two OMIM pages returned 403, and the ClinVar count does not reflect the clinical-significance filter. Details are below.

## 1. PubMed (RINT1)

esearch returned 65 PMIDs (count 65, all returned). The esummary page was longer than one fetch. I read PMIDs 42805854 through 27544226 (34 records) verbatim. The remaining 31 records (27530925 through 11096100) come from a model-extracted summary of the page, so those rows are marked with `*`. Titles over 125 characters are truncated with "…".

| PMID | Year | Journal | Title |
|---|---|---|---|
| 42805854 | 2026 | Clin Genitourin Cancer | "Perioperative and Clinicopathologic Outcomes of Patients with Young-Onset Renal Cell Carcinoma." |
| 42072025 | 2026 | Animals (Basel) | "Transcriptional and Alternative Splicing Regulation of Autophagy and Vesicle Transport Pathways in Large Yellow Croaker Cells During Megalocytivirus Infection." |
| 41740833 | 2026 | Cancer Lett | "BRIP1-mediated RINT1 acetylation and NF-κB activation promote DNA repair and immunosuppressive…" |
| 41632183 | 2026 | J Cell Biol | "NRZ complex facilitates virus infection via enhancing ER-LD contacts." |
| 41457280 | 2026 | Clin Transl Med | "RNF39 promotes colorectal cancer progression by driving RINT1 degradation and suppressing ER stress-induced apoptosis." |
| 41159810 | 2025 | Liver Int | "Phenotype and Long-Term Outcome in Recurrent Paediatric Acute Liver Failure: Systematic Review and…" |
| 41158795 | 2025 | Front Pediatr | "Recurrent fever-associated acute liver failure and cranial dysmorphism in children caused by RINT1 gene mutations: a…" |
| 41127022 | 2025 | Front Oncol | "Unraveling the role of coagulation-related genes in esophageal squamous cell carcinoma: development of a prognostic…" |
| 41057908 | 2025 | Hum Genomics | "Recurrent acute liver failure and neutropenia caused by a novel homozygous RINT1 variant: a brief report of…" |
| 40940405 | 2026 | J Hum Genet | "Functional analysis of novel and recurrent RINT1 variants in patients with infantile liver dysfunction." |
| 40762441 | 2025 | FASEB J | "Cytokine-Induced Cytotoxicity and Extracellular Matrix Abnormalities in Hepatocytes Derived From RAD50-Interacting…" |
| 39831988 | 2025 | Surg Today | "Germline variants detected by multigene panel testing in patients with suspected hereditary breast cancer." |
| 39186236 | 2024 | Indian J Pediatr | "Fever Triggered Recurrent Acute Liver Failure due to RINT1 Deficiency." |
| 38990652 | 2024 | J Clin Invest | "Biallelic variants in RINT1 present as early-onset pure hereditary spastic paraplegia." |
| 38279772 | 2025 | J Inherit Metab Dis | "Disorders of vesicular trafficking presenting with recurrent acute liver failure: NBAS, RINT1, and SCYL1 deficiency." |
| 37463447 | 2023 | J Clin Invest | "RINT1 deficiency disrupts lipid metabolism and underlies a complex hereditary spastic paraplegia." |
| 35309086 | 2022 | Ther Adv Med Oncol | "Platinum-based chemotherapy for pancreatic cancer: impact of mutations in the homologous recombination…" |
| 34953275 | 2022 | Ecotoxicol Environ Saf | "miR-6769b-5p targets CCND-1 to regulate proliferation in cadmium-treated placental trophoblasts: Association with…" |
| 33760868 | 2021 | PLoS Pathog | "Legionella hijacks the host Golgi-to-ER retrograde pathway for the association of Legionella-containing vacuole with the ER." |
| 33531371 | 2021 | Cancer Res | "RINT1 Regulates SUMOylation and the DNA Damage Response to Preserve Cellular Homeostasis in Pancreatic Cancer." |
| 33099839 | 2021 | Genes Chromosomes Cancer | "Analysis of 11 candidate genes in 849 adult patients with suspected hereditary cancer predisposition." |
| 32956753 | 2021 | Biochim Biophys Acta Gen Subj | "The N-terminus region of Drp1, a Rint1 family protein is essential for cell survival and its interaction with…" |
| 32850831 | 2020 | Front Cell Dev Biol | "RINT1 Loss Impairs Retinogenesis Through TRP53-Mediated Apoptosis." |
| 32754874 | 2022 | Mol Cell Biochem | "RETRACTED ARTICLE: RINT1 is a new suppression target to reduce colon cancer cell growth, migration and…" (retraction) |
| 32328626 | 2020 | J Cell Biol | "ER arrival sites associate with ER exit sites to create bidirectional transport portals." |
| 31204009 | 2019 | Am J Hum Genet | "RINT1 Bi-allelic Variations Cause Infantile-Onset Recurrent Acute Liver Failure and Skeletal Abnormalities." |
| 30947698 | 2019 | BMC Cancer | "Identification of candidate cancer predisposing variants by performing whole-exome sequencing on index…" |
| 30480765 | 2019 | Cancer | "Aneuploid acute myeloid leukemia exhibits a signature of genomic alterations in the cell cycle and protein…" |
| 29513218 | 2018 | Elife | "TANGO1 builds a machine for collagen export by recruiting and spatially organizing COPII, tethers and membranes." |
| 29367353 | 2018 | J Cell Biol | "Rab18 promotes lipid droplet (LD) growth by tethering the ER to LDs through SNARE and NRZ interactions." |
| 28264000 | 2017 | PLoS One | "Evaluation of Rint1 as a modifier of intestinal tumorigenesis and cancer risk." |
| 28031358 | 2017 | J Virol | "Association of Human Papillomavirus 16 E2 with Rad50-Interacting Protein 1 Enhances Viral DNA Replication." |
| 27821299 | 2016 | Clin Neurol Neurosurg | "Biomarkers related with seizure risk in glioma patients: A systematic review." |
| 27544226 | 2016 | Breast Cancer Res Treat | "Reevaluation of RINT1 as a breast cancer predisposition gene." |
| 27530925* | 2016 | Biochem Biophys Res Commun | "RINT-1 interacts with MSP58 within nucleoli and plays a role in ribosomal gene transcription." |
| 27367497* | 2016 | Autophagy | "RINT1 functions as a multitasking protein at the crossroads between genomic stability, ER homeostasis, and autophagy." |
| 26787654* | 2016 | J Med Genet | "Multigene testing of moderate-risk genes: be mindful of the missense." |
| 26383973* | 2016 | Cell Death Differ | "Rint1 inactivation triggers genomic instability, ER stress and autophagy inhibition in the brain." |
| 25364732* | 2014 | Front Cell Dev Biol | "Moonlighting functions of the NRZ (mammalian Dsl1) complex." |
| 25304616* | 2015 | J Cancer Res Clin Oncol | "Expression of RINT1 predicts seizure occurrence and outcomes in patients with low-grade gliomas." |
| 25269894* | 2014 | DNA Repair (Amst) | "Fission yeast Drp1 is an essential protein required for recovery from DNA damage and chromosome segregation." |
| 25050558* | 2014 | Cancer Discov | "Rare mutations in RINT1 predispose carriers to breast and Lynch syndrome-spectrum cancers." |
| 25002613* | 2014 | Cancer Discov | "BluepRINT for moderate-to-low penetrance cancer susceptibility genes needed: breast cancer and beyond." |
| 24246972* | 2014 | Autophagy | "The intersection of Golgi-ER retrograde and autophagic trafficking." |
| 24118572* | 2013 | Plant J | "MAG2 and three MAG2-INTERACTING PROTEINs form an ER-localized complex to facilitate storage protein transport in…" |
| 24056303* | 2013 | Nat Cell Biol | "PtdIns(3)P-bound UVRAG coordinates Golgi-ER retrograde and Atg9 transport by differential interactions with the…" |
| 23885118* | 2013 | Mol Biol Cell | "A new role for RINT-1 in SNARE complex assembly at the trans-Golgi network in coordination with the COG complex." |
| 23634235* | 2013 | Oxid Med Cell Longev | "Gamma-tocotrienol modulated gene expression in senescent human diploid fibroblasts as revealed by microarray analysis." |
| 23074196* | 2012 | Neuro Oncol | "Integrative functional genomics identifies RINT1 as a novel GBM oncogene." |
| 22685323* | 2012 | J Cell Sci | "The Drosophila RZZ complex - roles in membrane trafficking and cytokinesis." |
| 22335553* | 2012 | Traffic | "Electron tomography reveals Rab6 is essential to the trafficking of trans-Golgi clathrin and COPI-coated vesicles and…" |
| 20874747* | 2010 | Respirology | "The opening interrupter technique for respiratory resistance measurements in children." |
| 20462495* | 2010 | Structure | "Structural analysis of the RZZ complex reveals common ancestry with multisubunit vesicle tethering machinery." |
| 20462487* | 2010 | Structure | "RZZ finds its ancestral roots." |
| 20219702* | 2010 | Eur J Med Genet | "3.2 Mb microdeletion in chromosome 7 bands q22.2-q22.3 associated with overgrowth and delayed bone age." |
| 19603527* | 2009 | Genes Chromosomes Cancer | "Identifying the molecular signature of the interstitial deletion 7q subgroup of uterine leiomyomata using a paired analysis." |
| 19369418* | 2009 | Mol Biol Cell | "Identification of the neuroblastoma-amplified gene product as a component of the syntaxin 18 complex implicated in…" |
| 18782227* | 2008 | Genes Cells | "N-terminal region of ZW10 serves not only as a determinant for localization but also as a link with dynein function." |
| 17699596* | 2007 | Mol Biol Cell | "Rab6 regulates both ZW10/RINT-1 and conserved oligomeric Golgi complex-dependent Golgi trafficking and homeostasis." |
| 17560939* | 2007 | Biochem Biophys Res Commun | "Correlation of Golgi localization of ZW10 and centrosomal accumulation of dynactin." |
| 17470549* | 2007 | Mol Cell Biol | "RINT-1 serves as a tumor suppressor and maintains Golgi dynamics and centrosome integrity for cell survival." |
| 16600870* | 2006 | Mol Cell | "The Rb-related p130 protein controls telomere lengthening through an interaction with a Rad50-interacting protein, RINT-1." |
| 16571679* | 2006 | Mol Biol Cell | "RINT-1 regulates the localization and entry of ZW10 to the syntaxin 18 complex." |
| 15029241* | 2004 | EMBO J | "Implication of ZW10 in membrane trafficking between the endoplasmic reticulum and Golgi." |
| 11096100* | 2001 | J Biol Chem | "RINT-1, a novel Rad50-interacting protein, participates in radiation-induced G(2)/M checkpoint control." |

Year for 40940405 is the print date "2026 Jan" (epub 2025 Sep 12). Year for 34953275 is the print date "2022 Jan 15".

## 2. MONDO:0032844 (OLS4)

- **Label:** "infantile liver failure syndrome 3"
- **Synonyms:** ILFS3 (related synonym, type abbreviation)
- **Definition:** none in the record (description is empty)
- **Xrefs (from the OLS terms endpoint):**
  - OMIM: 618641
  - Orphanet: none listed
  - UMLS: C5231437
  - MeSH: none listed
  - GARD: 0016483
  - ICD: none listed
  - Also: MEDGEN:1684678
- **Subsets:** gard_rare, nord_rare, rare

## 3. HGNC / gene (rest.genenames.org)

- **HGNC ID:** HGNC:21876
- **Symbol / name:** RINT1, "RAD50 interactor 1" (status Approved)
- **Location:** 7q22.3
- **Entrez:** 60561
- **Ensembl:** ENSG00000135249
- **OMIM gene:** 610089
- **UniProt:** Q6NUQ1
- **MANE Select:** NM_021930.6 / ENST00000257700.7
- **Aliases:** FLJ11785, RINT-1

The genenames.org website was not fetched. The REST endpoint returned the data above.

## 4. OMIM entries (omim.org)

Both `https://omim.org/entry/618641` and `https://omim.org/entry/610089` returned HTTP 403, so no OMIM content was retrieved. This is a permanent refusal and retrying would fail the same way. The MIM numbers are confirmed by other sources: 618641 is the ILFS3 phenotype and 610089 is the RINT1 gene (UniProt and HGNC).

## 5. UniProt Q6NUQ1 (RINT1_HUMAN, reviewed, 792 aa, entry version 170)

- **Function (paraphrased):** Involved in membrane traffic between the Golgi and the ER, possibly through its role in the NRZ complex in SNARE assembly at the ER. May play a role in G2/M checkpoint control. Essential for telomere length control.
- **Subcellular location:** Cytoplasm; endoplasmic reticulum membrane. Peripheral membrane protein.
- **Subunit (paraphrased):** Component of the NRZ complex with NBAS and ZW10. Associates with the SNAREs STX18, USE1L, BNIP1 and SEC22B (the syntaxin 18 complex). Also interacts with UVRAG, RAD50 and RBL2.
- **Disease:** Infantile liver failure syndrome 3 (ILFS3, MIM:618641). Autosomal recessive. Recurrent acute liver failure often triggered by infection or fever, with vertebral body and femoral head skeletal anomalies.
- **Disease variants (UniProt FT lines):**
  - A368T (rs545894353)
  - L370P (rs1562849964)
  - deletion of residues 618–619 (VK)
- **Non-disease variants:** S40C, F668S, P759L.
- **GO terms (experimental or curated evidence):**
  - GO:0005829 cytosol (TAS)
  - GO:0070939 Dsl1/NZR complex (IDA)
  - GO:0005783 endoplasmic reticulum (IDA)
  - GO:0005789 endoplasmic reticulum membrane (IEA)
  - GO:0007095 mitotic G2 DNA damage checkpoint signaling (IMP)
  - GO:0060628 regulation of ER to Golgi vesicle-mediated transport (IMP)
  - GO:0006890 retrograde vesicle-mediated transport, Golgi to ER (IBA)
- **Other:** ComplexPortal CPX-6201 (NRZ tethering complex); Reactome R-HSA-6811434.

## 6. HPO annotations for OMIM:618641 (JAX, 21 terms)

Frequency is the case count from PMID:31204009 (for example 3/3). A blank means no frequency was given.

| HPO ID | Name | Frequency |
|---|---|---|
| HP:0003170 | Abnormal acetabulum morphology | 2/3 |
| HP:0001762 | Talipes equinovarus | 1/3 |
| HP:0010574 | Abnormality of the epiphysis of the femoral head | 3/3 |
| HP:0003593 | Infantile onset | (blank) |
| HP:0003819 | Death in childhood | 1/3 |
| HP:0001987 | Hyperammonemia | (blank) |
| HP:0001397 | Hepatic steatosis | 2/3 |
| HP:0002910 | Elevated circulating hepatic transaminase concentration | (blank) |
| HP:0002480 | Hepatic encephalopathy | (blank) |
| HP:0004322 | Short stature | (blank) |
| HP:0001744 | Splenomegaly | 2/3 |
| HP:0000007 | Autosomal recessive inheritance | (blank) |
| HP:0000952 | Jaundice | (blank) |
| HP:0012852 | Hepatic bridging fibrosis | 1/3 |
| HP:0001396 | Cholestasis | (blank) |
| HP:0006554 | Acute hepatic failure | (blank) |
| HP:0002240 | Hepatomegaly | 3/3 |
| HP:0008151 | Prolonged prothrombin time | 3/3 |
| HP:0000926 | Platyspondyly | 1/3 |
| HP:0008479 | Hypoplastic vertebral bodies | 3/3 |
| HP:0004568 | Beaking of vertebral bodies | 3/3 |

Gene link: NCBIGene:60561 (RINT1). Disease link: MONDO:0032844.

## 7. ClinVar count (RINT1 pathogenic or likely pathogenic)

The esearch count is **109**. This count is not filtered by clinical significance. The `[clinsig]` tag was not recognized, so the query was translated to `pathogenic[All Fields] OR "likely pathogenic"[All Fields]`, which matches far more than intended. Treat 109 as an upper bound that is not the requested count. Re-running the search with a valid ClinVar clinical-significance field tag would be needed to get the correct number. I did not construct a new query.

## URLs read

- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&retmode=json&retmax=100&term=RINT1
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&retmode=json&id=(the 65 PMIDs above)
- https://www.ebi.ac.uk/ols4/api/search?q=MONDO:0032844&ontology=mondo
- https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0032844
- https://rest.genenames.org/fetch/symbol/RINT1
- https://rest.uniprot.org/uniprotkb/Q6NUQ1.txt
- https://ontology.jax.org/api/network/annotation/OMIM:618641
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&retmode=json&retmax=200&term=RINT1[gene]+AND+(pathogenic[clinsig]+OR+"likely+pathogenic"[clinsig])

Failed: https://omim.org/entry/618641 and https://omim.org/entry/610089 (both HTTP 403, permanent).

## Summary

Both papers were retrieved. Both sources are non-preapproved, so I paraphrase most content and keep every quoted phrase under 125 characters. That means I cannot give the Launay abstract verbatim. The full-text sections I did read verbatim cover Results, Discussion, and part of Methods. Supplemental materials, Table 1 (an image), and most of the Launay Methods were not readable.

## 1. Launay et al., 2023 (RINT1 deficiency and complex HSP)

**Citation:** Launay N, Ruiz M, Planas-Serra L, Verdura E, Rodríguez-Palmero A, Schlüter A, Goicoechea L, Guilera C, Casas J, Campelo F, Jouanguy E, Casanova JL, Boespflug-Tanguy O, Vazquez Cancela M, Gutiérrez-Solana LG, Casasnovas C, Area-Gomez E, Pujol A. *J Clin Invest.* 2023;133(14):e162836. Published 17 July 2023 (received 17 June 2022, accepted 26 May 2023). Open access, CC BY 4.0.
- **PMID:** 37463447
- **DOI:** 10.1172/JCI162836

**Abstract (paraphrased; not verbatim because of the quote cap):** RINT1 is involved in ER-Golgi vesicle trafficking. The abstract opens with "Biallelic variants in RINT1 cause infantile-onset episodic acute liver failure (ALF)." The authors describe 3 people from 2 unrelated families with novel biallelic loss-of-function variants and early-onset spastic paraplegia, ataxia, optic nerve hypoplasia, and dysmorphic features. They report defective lipid-droplet biogenesis and lipid abnormalities in fibroblasts and plasma, including lower triglycerides and diglycerides, lower PC/PS ratios, and an inhibited Lands cycle. RINT1 variants also raised ROS, lowered ATP, depolarized mitochondria, produced aberrant cristae, and increased fission.

**Patients and genetics**
- **P1 and P2:** siblings in family A. Compound heterozygous for NM_021930.6 p.Arg519Ter (Chr7:105195558C>T, nonsense) and c.1672-1G>A (Chr7:105204179G>A, canonical splice).
- **P3:** family B, homozygous for c.1672-1G>C (Chr7:105204179G>C, canonical splice).
- **Sex, ancestry, consanguinity:** not in the readable text (in Table 1 or the Supplement).
- **gnomAD:** the text says "no homozygous-healthy individuals were present in the gnomAD database." Frequencies are in Supplemental Table 1, which I did not read.
- **Splicing:** patient RT-PCR showed one transcript population with "an in-frame deletion of 7 amino acids (p.Phe558_Gln564del)" in P1 and P3. It results from loss of the canonical acceptor and use of a secondary acceptor 21 bp inside exon 12. The authors suggest it may be a hypomorphic allele with residual function. The nonsense transcript is likely degraded by NMD.
- **Structure:** in silico modeling predicted that the deletion creates a helix bundle that may destabilize the protein.

**Clinical features**
- **P1 and P3:** progressive complex spastic paraparesis with ataxia, nystagmus, poor visual acuity, and optic nerve hypoplasia. Dysmorphic features include low-set ears, strabismus, anteverted nose, high-arched palate, and wide forehead.
- **P1 MRI:** at 2 years, posterior periventricular hyperintensities and thinning of the corpus callosum. At 5 years, improvement in the periventricular signal and signs of cerebellar atrophy, plus optic chiasm atrophy. The authors judged the pattern "a progressive neuronal disorder rather than leukodystrophy."
- **P1 liver:** viral-infection-triggered ALF episodes at 10 years, with elevated AST and ALT.
- **P2:** ALF at 14 months, died of ALF "probably before the development of a neurological phenotype." Postmortem showed hepatic steatosis and proximal tubule vacuolization.
- **Labs:** only AST and ALT are reported in the readable text.
- **Outcomes and treatment:** none reported in the readable text.

**Functional results (fibroblasts; control n = 6 unless noted)**
- **NRZ complex:** RINT1, ZW10, and NBAS protein levels were significantly lower in P1 and P3. RINT1 showed less ER colocalization, and ZW10 moved to perinuclear areas.
- **Autophagy:** bafilomycin A1 raised LC3-II in controls but not in patient cells, indicating impaired flux. P1 had very low baseline LC3-II.
- **Golgi (GM130):** P1 had reduced Golgi volume, while P3 had an expanded Golgi. No change at 40 °C versus 37 °C.
- **Lipid droplets (Oil Red O):** more LDs per cell but smaller in size. RAB18 protein was higher, and RAB18-calnexin colocalization increased.
- **Neutral lipids (fibroblasts and plasma; controls n = 5–6):** TG and DG were decreased. The FC/CE ratio fell in fibroblasts, suggesting higher cholesterol esterification. Plasma FC and FC/CE were increased. DGAT2 mRNA was "drastically" reduced, while DGAT1 was not significantly different (patients n = 2, controls n = 4).
- **Phospholipids:** PC was about 1.8-fold higher in fibroblasts and about 3.3-fold higher in plasma. PE was about 6- to 10-fold higher, and PS about 4- to 8-fold higher. PC/PE and PC/PS ratios fell drastically. Lyso-PE and Lyso-PS were decreased.
- **Lyso ratios (mean ± SD, as reported):** fibroblast PE/Lyso-PE 14.03 ± 1.4 and 16.54 ± 1.4. Fibroblast PS/Lyso-PS 19.9 ± 2.1 and 14.2 ± 1.3. Plasma PE/Lyso-PE 30.2 ± 3.1 and 36.9 ± 0.5. Plasma PS/Lyso-PS 45.9 ± 3.3 and 32.5 ± 2.5.
- **Enzymes (patients n = 2, controls n = 4):** PCYT2 was markedly increased. PLA2G6 was "strongly downregulated." SREBP-1c and FASN were significantly increased.
- **Mitochondria:** MitoTracker and TOMM20 showed fragmented, rounder mitochondria. VDAC and complex III/IV levels were unchanged. TEM showed a high percentage of disorganized cristae. ATP was lower, depolarization higher, and ROS higher (controls n = 5). The text gives no numbers for these; they are in figures.
- **Fission:** the P-DRP1(S616)/P-DRP1(S637) ratio was higher at baseline and stayed higher during 16 h of glucose deprivation. MFN1, MFN2, and OPA1 were unchanged.
- **Starvation:** LDs increased in all cells, more so in patients, with more LD-mitochondria contacts.
- **Quantitative values:** Golgi, LD, and mitochondrial numbers and sizes are in figures; the text does not report them.

**Animal models:** none in the readable Results, Discussion, or early Methods. The later Methods were not readable verbatim.

**Clinical recommendations:** none explicit in the readable text. The Discussion says altered lipid metabolism "may also contribute to the liver failure." It also notes a "60% drop in PC/PE ratio, correlating with inhibition of the autophagy flux."

**Key Discussion points (verbatim fragments):** the authors "posit that the RAB18-NRZ complex perturbations" may contribute to the HSP phenotype. They also propose a convergent etiology with NBAS deficiency (optic atrophy, hypotonia, neurodevelopmental delay, liver failure).

## 2. Quiroz et al., 2024 (research letter, pure HSP)

**Citation:** Quiroz V, Planas-Serra L, Sveden A, Tam A, Kim HM, Zubair U, Resch D, Saffari A, Danzi MC, Züchner S, Chopra M, Schierbaum L, Pujol A, Eklund EA, Ebrahimi-Fakhari D. "Biallelic variants in RINT1 present as early-onset pure hereditary spastic paraplegia." *J Clin Invest.* 2024;134(17):e178919. Published 11 July 2024; electronic publication 3 September 2024. Research letter, CC BY 4.0.
- **PMID:** 38990652
- **DOI:** 10.1172/JCI178919
- **Abstract:** none (research letter).

**Patient (single individual, "P4" in the figure legend)**
- 4-year-old girl, referred at 2.5 years. Born after an uncomplicated pregnancy to nonconsanguineous, healthy parents of Swedish heritage. Family history unremarkable. No dysmorphic features.
- Normal early milestones. Progressive in-toeing and toe walking from about 15 months. Stopped walking at 18 months and regained assisted walking at 20 months.
- At 3.5 years: distal lower-limb spasticity (Modified Ashworth Scale 3 in gastrocnemius and soleus bilaterally), weakness, prominent pyramidal signs, and a spastic-ataxic gait. Needs ankle-foot orthoses.
- At 4 years: stable, with no speech or cognitive delay.
- Brain and spine MRI (including MR spectroscopy), liver function tests, and routine labs were normal. Clinical exome was nondiagnostic.
- Later: repeat liver tests and hepatic ultrasound normal. Ophthalmology (OCT and ERG) normal, though cortical visual impairment was a concern.

**Genetics**
- Research trio genome sequencing: compound heterozygous NM_021930.6 c.1501C>T (p.Arg501Ter) and c.1671_1671+2del (p.Val557del), in trans.
- gnomAD 4.0 minor allele frequencies: 1.098 × 10^-5 and 1.602 × 10^-5.
- The 3-bp deletion was previously reported in 2 individuals and classed as a VUS (ClinVar ID 224920).
- SpliceAI: donor loss 0.98 at 1 bp; donor gain 0.85 at -2 bp.
- RNA-seq confirmed loss of the Val557 codon. The nonsense transcript undergoes NMD. Residual mutant protein (p.Val557del) is expressed.
- The authors note this contrasts with the Launay variants.

**Functional results**
- RINT1 protein decreased, similar to the Launay patients.
- Western blot: NBAS, RINT1, and ZW10 were quantified against controls (n = 4); legend states significance levels.
- Plasma lipidomics (controls n = 6): reduced DAG and cholesteryl esters; elevated PC, PE, and PS; FC/CE ratio reduced; lysophospholipids decreased.
- The authors infer "a shift toward the use of diacylglycerols to synthesize phospholipids and an inhibition of the Lands cycle."

**Animal models:** none.

**Treatment and clinical recommendations (verbatim fragments)**
- Consider RINT1 in children with "pure and complex HSP," since many "might be initially misdiagnosed as having cerebral palsy."
- "A prompt diagnosis is important" for monitoring liver dysfunction during fever or infection, avoiding hepatotoxic agents, genetic counseling, and sibling monitoring.
- The proband will have annual ophthalmology and hepatology visits. Parents were taught liver-dysfunction symptoms and fever precautions.
- The intron 11 boundary may be a mutational hotspot (c.1671+2 and c.1672-1 in all reported cases).
- Future work: prospective natural-history studies (ClinicalTrials.gov NCT04712812).

## Sources and fetch status

- **Read verbatim:** Europe PMC PMC10348772 (Launay, characters 0 to about 79,800 of 182,346). The remainder was summarized and not read verbatim. Supplemental Table 1, Table 1, and the Supplemental Materials were not read.
- **Read verbatim:** jci.org/articles/view/178919 (Quiroz, full letter).
- **Read verbatim:** eutils efetch for PMC11364375 (Quiroz, XML with PMID and DOI). The Europe PMC REST URL for this article timed out twice, so I used the NCBI fallback you specified.
- **Failed:** insight.jci.org/articles/view/162836 timed out twice ("No data for 30s"), so it was not retrieved.
- **Partial, summary only:** jci.org/articles/view/162836 returned HTML with navigation and an author list. The abstract and body came back only as a model-generated summary, so I did not rely on it for numbers.
- **Unverified:** ClinVar accessions SCV003918810–12 appeared only in that model summary and were not seen in verbatim text.

Sending the Europe PMC PMC10348772 URL again would return the same split, so no further retrieval is needed for it.

## Results

Only one of the three sources was readable: the Europe PMC/NCBI full text of the review. The Europe PMC URL timed out on both attempts, the Wiley page returned 403, and the Springer letter returned 503 on both attempts, so I have no content from the letter.

Because the eutils fetch came from a non-preapproved source, quotes are limited to 125 characters, and I could not reproduce the abstract verbatim in full.

**URLs read:** https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11726157 (only the first 39,916 of 160,392 characters were verbatim. The rest was a model-extracted summary, and the final 20,476 characters were not read at all.)

**URLs that failed:**
- https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11726157/fullTextXML: timed out twice ("No data for 30s"). Sending it again will probably fail the same way, though the timeout may be transient.
- https://onlinelibrary.wiley.com/doi/10.1002/jimd.12707: HTTP 403 Forbidden. This is permanent.
- https://link.springer.com/article/10.1007/s12098-024-05230-x: HTTP 503 with Retry-After: 0 on both attempts. I stopped after one retry.

## Review: full citation (verbatim metadata)

Peters B, Dattner T, Schlieben LD, Sun T, Staufner C, Lenz D. "Disorders of vesicular trafficking presenting with recurrent acute liver failure: NBAS, RINT1, and SCYL1 deficiency." J Inherit Metab Dis. 2025;48(1):e12707.
- DOI: 10.1002/jimd.12707
- PMID: 38279772
- PMCID: PMC11726157
- Review article. Epub 27 Jan 2024; print issue January 2025.
- Received 15 Nov 2023, accepted 13 Dec 2023. CC BY-NC 4.0.
- Corresponding author: Dominic Lenz (Heidelberg).

## Review: abstract

I cannot give the full abstract verbatim under the 125-character limit. Short verbatim fragments:
- "These three disorders are characterized by liver crises triggered by febrile infections"
- "While the frequency and severity of liver crises in NBAS and RINT1‐associated disease decrease with age"
- "patients with SCYL1 variants present with a progressive, cholestatic course"
- "There are no specific biomarkers for these diseases"
- "an early and consequent implementation of an emergency protocol seems crucial for optimal therapeutic management"

Paraphrase: the abstract says the three RALF-causing vesicular trafficking disorders (NBAS, RINT1, SCYL1) have multisystem, variably expressed phenotypes. It describes the pathomechanism as reduced protein concentration and stability, impairing antegrade and retrograde transport. It also says there is no curative therapy, and that whole exome sequencing should be done in RALF of unknown cause. The full text is at the DOI above.

## RINT1: verbatim data from Table 1 (clinical phenotypes)

This table was in the verbatim part of the fetch.
- Liver: "PALF"
- Trigger: "Fever/infection"
- Median age at onset of liver crises: "12 months (n = 5, range: 8–120 months)"
- Mortality: "3 (n = 6)"
- Skeletal: "Short stature, vertebral body abnormalities, kyphosis, wormian bones"
- Nervous system: "Motor development delay, spastic paraparesis, ataxia, nystagmus, optic nerve hypoplasia, intellectual disability"
- Immune: blank
- Facial: "Wide forehead, low‐set ears, anteverted nose"
- Others: blank

Comparison, from the same table: NBAS ILFS2 mortality 7 (n = 36), NBAS SOPH mortality 4 (n = 28), CALFAN/SCYL1 mortality 0 (n = 23). NBAS ILFS2 median crisis onset 12 months (n = 26), SOPH 7 months (n = 12), SCYL1 12 months (n = 20).

Verbatim intro notes: NBAS has more than 160 published cases by 2023 and more than 70 distinct variants. Table 1 and Figure 2 were not reproduced as full data. Table S4 and the other supplementary tables were not retrieved.

## RINT1: content from the model-extracted summary (not verbatim, unverified)

The verbatim text ends at the NBAS section, so everything below comes from the summary. Check it against the source before relying on it.
- **Patients:** six reported in total, three described in 2019 (Cousin et al.) and three in 2023 (Launay et al.).
- **Variants:** the first three shared a splice variant causing exon skipping, each with a second missense or in-frame variant. The later three shared a homozygous in-frame deletion, or the deletion with a loss-of-function variant. No HGVS nomenclature is given in the text.
- **Liver:** five of six had fever-triggered acute liver failure. Two died, at 14 months and 3 years. This conflicts with Table 1 (see below).
- **Neurological:** the first three had normal development. The later three had motor delay, spastic paraplegia, ataxia, nystagmus and optic nerve hypoplasia.
- **Mechanism:** RINT1 forms the NRZ complex with NBAS and ZW10. The complex sits on the syntaxin-18 t-SNARE at the ER and is also needed for TANGO1-mediated COPII anterograde export. RINT1 binds UVRAG, linking retrograde transport to autophagy. RINT1-deficient fibroblasts showed Golgi abnormalities and impaired autophagy.
- **Fever:** in NBAS fibroblasts, 40 °C further reduced NBAS and p31 levels. For RINT1 cells, the protein decrease at higher temperature was a non-significant trend.
- **Differential diagnosis:** the text reportedly gives no formal list. It says the three diseases overlap clinically and that Wolcott–Rallison syndrome (EIF2AK3) is similar.
- **Biomarkers:** reportedly none are available. Mean peak ASAT/ALAT were 6,753/5,481 U/L for RINT1 (n = 5) and 13,359/9,146 U/L for NBAS (n = 32).
- **Antipyretics:** metamizole 8–16 mg/kg per dose, at least 6 hours apart, maximum 1,000 mg per dose. Ibuprofen to be avoided. The authors argue against paracetamol. NAC may be an option.
- **Glucose and lipid infusions:** reported as beneficial in individual NBAS cases only, not studied for RINT1.
- **Emergency protocol:** education of families and primary care teams, plus an emergency card.
- **Liver transplantation:** two RINT1 patients transplanted, with no further crises reported. It is described as a last resort for NBAS and RINT1.
- **Immunology:** no specific immunological recommendations in the text.
- **Prognosis:** liver function generally recovers between crises. Extrahepatic involvement persists. Whether crises decline with age for RINT1 cannot be determined from the data.

## Errors in the summary

- It says the title, abstract and introduction are missing. They are in the verbatim text.
- It says the text begins mid-sentence in Section 2.1. It does not; the verbatim part starts at the XML header and title.
- It reports two RINT1 deaths. Table 1 reports 3 deaths in n = 6.

The middle ~100,000 characters were summarized, not read verbatim. Reading the final 20,476 characters would require re-fetching the eutils URL at offset 139916.

## Springer letter (2024 RINT1)

Not retrieved. The page returned 503 on two attempts. No citation, PMID, DOI, abstract or patient details are available from this run. The letter may be retried later, or the caller could supply the text.

Checking the RINT1 sections of two reviews and a few identifiers, then I'll write the report.

# Infantile Liver Failure Syndrome 3 (RINT1 deficiency): Disease Characteristics Report

**Scope and evidence limits**
- This report covers MONDO:0032844 (infantile liver failure syndrome 3; ILFS3; OMIM 618641). It is caused by biallelic variants in ***RINT1*** (HGNC:21876). The similarly named syndromes 1 and 2 are caused by *LARS1* and *NBAS*.
- The evidence base is very small. I counted about 12 genotyped patients in the papers retrieved, so every frequency below is unstable.
- For the founding paper (Cousin 2019), only the abstract, database annotations and later summaries could be read. Its per-patient detail is therefore missing.
- OMIM pages, the Kumar 2024 letter, the Aoki 2026 full text, a ClinicalTrials.gov search and an Orphanet mapping could not be retrieved.
- Items marked † come from a machine-generated summary of a long article, not from text read directly. Check them before curation.
- Quotes are short extracts from abstracts unless noted.

---

## 1. Disease Information

**Overview.** ILFS3 is an autosomal recessive, multisystem disorder of ER–Golgi vesicle trafficking caused by biallelic *RINT1* variants. The typical picture is recurrent acute liver failure (RALF) in infancy or early childhood. Fever or infection triggers the episodes, and skeletal abnormalities are often present.
- The founding report states: "We describe bi-allelic RINT1 alterations as the cause of a multisystem disorder including RALF and skeletal abnormalities." ([PMID:31204009](https://pubmed.ncbi.nlm.nih.gov/31204009/), 2019)
- Later reports added a neurological presentation with early-onset spastic paraplegia ([PMID:37463447](https://pubmed.ncbi.nlm.nih.gov/37463447/), 2023).
- One reported patient has had pure spastic paraplegia with normal liver tests ([PMID:38990652](https://pubmed.ncbi.nlm.nih.gov/38990652/), 2024).

**Identifiers**

| Resource | Identifier | Source |
|---|---|---|
| Mondo | MONDO:0032844 (infantile liver failure syndrome 3) | [OLS4](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0032844) |
| OMIM phenotype / gene | 618641 / 610089 | OLS4; [HGNC](https://rest.genenames.org/fetch/symbol/RINT1) |
| UMLS / GARD / MedGen | C5231437 / 0016483 / 1684678 | OLS4 |
| Orphanet, MeSH, ICD | None listed in the Mondo record | OLS4 |

**Orphanet caveat.** MGI cross-references the broader "infantile liver failure syndrome" to ORDO 370088 ([MGI](https://www.informatics.jax.org/marker/MGI:1916233)). I could not confirm that this applies to ILFS3 specifically.

**Synonyms.** Mondo lists only the abbreviation ILFS3. The literature also uses "RINT1 deficiency" and "RINT1-associated disease".

**Source type.** The data come from individual case reports, small family studies and a pooled individual-participant review. No registry or EHR cohort was found.

---

## 2. Etiology

**Cause.** The cause is germline biallelic *RINT1* variation with reduced RINT1 function ([PMID:31204009](https://pubmed.ncbi.nlm.nih.gov/31204009/)).

**Genetic risk factors**
- The main risk is having two carrier parents.
- Consanguinity was reported in one homozygous patient, whose parents are first cousins ([PMID:40762441](https://pubmed.ncbi.nlm.nih.gov/40762441/)).
- No modifier genes or GWAS loci were found.

**Environmental triggers**
- Fever and infection trigger liver crises: "ALF episodes are concomitant with fever/infection" ([PMID:31204009](https://pubmed.ncbi.nlm.nih.gov/31204009/)).
- In a pooled review, fever preceded presentation in 6/6 *RINT1* patients ([PMID:41159810](https://pubmed.ncbi.nlm.nih.gov/41159810/), 2025).
- Viral triggers may matter more than bacterial ones. One patient had a streptococcal infection without liver failure ([PMID:40762441](https://pubmed.ncbi.nlm.nih.gov/40762441/)). This is a single observation.

**Protective factors**
- No protective variants are known.
- Residual RINT1 function has been proposed as important. A 2026 review says findings "suggest that substantial residual RINT1 function may be required for survival" ([PMID:42938340](https://pubmed.ncbi.nlm.nih.gov/42938340/)).
- Fever control and glucose supply are advised, but no controlled data show that they protect.

**Gene–environment interaction.** This is a clear example: the genotype creates susceptibility, and febrile illness precipitates the crisis. Patient-derived hepatocyte-like cells support it, showing excess damage at 40 °C and after IL-1β or a viral mimic ([PMID:40762441](https://pubmed.ncbi.nlm.nih.gov/40762441/)).

---

## 3. Phenotypes

**Frequency sources**
- "HPOA" means HPO annotations for OMIM:618641, which count the three Cousin patients ([JAX HPO](https://ontology.jax.org/api/network/annotation/OMIM:618641)).
- "Sutton" is the pooled review of six *RINT1* patients ([PMID:41159810](https://pubmed.ncbi.nlm.nih.gov/41159810/)).

### Hepatic and metabolic (episodic, severe)

| Phenotype | HPO term | Frequency or detail |
|---|---|---|
| Acute liver failure, recurrent | HP:0006554 (Acute hepatic failure) | 5 of the first 6 patients ([PMID:38279772](https://pubmed.ncbi.nlm.nih.gov/38279772/)) |
| Fever as trigger | HP:0001945 (Fever) | 6/6 (Sutton) |
| Raised transaminases | HP:0002910 (Elevated circulating hepatic transaminase concentration) | Mean peak AST 6,753 and ALT 5,481 U/L, n=5 ([PMID:38279772](https://pubmed.ncbi.nlm.nih.gov/38279772/)) |
| Prolonged PT | HP:0008151 (Prolonged prothrombin time) | 3/3 (HPOA) |
| Hepatomegaly | HP:0002240 (Hepatomegaly) | 3/3 (HPOA) |
| Splenomegaly | HP:0001744 (Splenomegaly) | 2/3 (HPOA) |
| Steatosis | HP:0001397 (Hepatic steatosis) | 2/3 (HPOA) |
| Bridging fibrosis | HP:0012852 (Hepatic bridging fibrosis) | 1/3 (HPOA); also one Japanese-series patient ([PMID:40940405](https://pubmed.ncbi.nlm.nih.gov/40940405/)) |
| Hypoglycemia | HP:0001943 (Hypoglycemia) | 3/4 (Sutton) |
| Hyperammonemia | HP:0001987 (Hyperammonemia) | Reported, no frequency (HPOA) |
| Encephalopathy | HP:0002480 (Hepatic encephalopathy) | Reported, no frequency (HPOA) |
| Jaundice, cholestasis | HP:0000952 (Jaundice); HP:0001396 (Cholestasis) | Reported, no frequency (HPOA) |
| Vomiting, lethargy | HP:0002013 (Vomiting); HP:0001254 (Lethargy) | During crises in one patient ([PMID:41158795](https://pubmed.ncbi.nlm.nih.gov/41158795/)) |

### Skeletal and growth (persistent, variable)

| Phenotype | HPO term | Frequency or detail |
|---|---|---|
| Vertebral beaking | HP:0004568 (Beaking of vertebral bodies) | 3/3 (HPOA); L3–L5 in the Cui patient |
| Hypoplastic vertebrae | HP:0008479 (Hypoplastic vertebral bodies) | 3/3 (HPOA) |
| Femoral head epiphysis anomaly | HP:0010574 (Abnormality of the epiphysis of the femoral head) | 3/3 (HPOA) |
| Acetabular anomaly | HP:0003170 (Abnormal acetabulum morphology) | 2/3 (HPOA) |
| Platyspondyly | HP:0000926 (Platyspondyly) | 1/3 (HPOA) |
| Clubfoot | HP:0001762 (Talipes equinovarus) | 1/3 (HPOA) |
| Short stature | HP:0004322 (Short stature) | 2/6 (Sutton); 3/6 in another review ([PMID:38279772](https://pubmed.ncbi.nlm.nih.gov/38279772/)) |
| Lumbar kyphosis | HP:0008454 (Lumbar kyphosis) | Cui patient |
| Delayed bone age | HP:0002750 (Delayed skeletal maturation) | Cui patient |
| Brachycephaly-like skull | HP:0000248 (Brachycephaly) | Cui patient; true synostosis was excluded |
| Small for gestational age | HP:0001518 (Small for gestational age) | Cui patient (2.0 kg at 38 weeks) |

The Cui patient is described in [Front Pediatr 2025](https://www.frontiersin.org/journals/pediatrics/articles/10.3389/fped.2025.1698931/full) (PMID:41158795).

Skeletal disease is not universal. It was absent in a 21-year-old homozygous for p.Ala368Thr ([PMID:40762441](https://pubmed.ncbi.nlm.nih.gov/40762441/)) and in a girl homozygous for p.Ala479Pro ([PMID:41057908](https://pubmed.ncbi.nlm.nih.gov/41057908/)).

### Neurological and ocular (progressive or stable; mainly intron 11 boundary variants)

| Phenotype | HPO term | Detail |
|---|---|---|
| Spastic paraplegia | HP:0001258 (Spastic paraplegia) | Launay P1 and P3; Quiroz patient. Onset about 18 months to 3 years in the Launay patients |
| Ataxia | HP:0001251 (Ataxia) | Launay P1 and P3; spastic-ataxic gait in the Quiroz patient |
| Nystagmus | HP:0000639 (Nystagmus) | Launay P1 and P3 |
| Optic nerve hypoplasia | HP:0000609 (Optic nerve hypoplasia) | Launay P1 and P3 |
| Developmental delay | HP:0001263 (Global developmental delay) | 2/6 (Sutton); also the Cui patient |

Sources: [PMID:37463447](https://pubmed.ncbi.nlm.nih.gov/37463447/), [PMID:38990652](https://pubmed.ncbi.nlm.nih.gov/38990652/), [PMID:38279772](https://pubmed.ncbi.nlm.nih.gov/38279772/). All three Cousin patients had no neurological symptoms ([PMID:38279772](https://pubmed.ncbi.nlm.nih.gov/38279772/)).

### Hematological
Chronic neutropenia, HP:0001875 (Decreased total neutrophil count), was reported in one family. The proband's counts ranged from 400 to 1,500 cells/µL, both during and between episodes ([PMID:41057908](https://pubmed.ncbi.nlm.nih.gov/41057908/)). Whether it belongs to the *RINT1* phenotype needs independent confirmation.

### Quality of life
No EQ-5D, SF-36 or other formal measures were found. Functional effects are described only narratively:
- One child needed ankle-foot orthoses at 3.5 years ([PMID:38990652](https://pubmed.ncbi.nlm.nih.gov/38990652/)).
- Another could not sit or walk at 2.5 years ([PMID:41158795](https://pubmed.ncbi.nlm.nih.gov/41158795/)).

---

## 4. Genetic and Molecular Information

**Gene.** *RINT1* (HGNC:21876 (RINT1)), "RAD50 interactor 1", is at 7q22.3. NCBI Gene is 60561, Ensembl is ENSG00000135249 and MANE Select is NM_021930.6 ([HGNC](https://rest.genenames.org/fetch/symbol/RINT1)). The protein has 792 residues ([UniProt Q6NUQ1](https://rest.uniprot.org/uniprotkb/Q6NUQ1.txt)).

### Reported patient variants (NM_021930.6; all germline)

| Variant | Type | Patient(s) | Presentation | Source |
|---|---|---|---|---|
| c.1333+1G>A or G>T | Splice; exon 9 skipping, frameshift, NMD | 3 Cousin; 1 Aoki | RALF | [31204009](https://pubmed.ncbi.nlm.nih.gov/31204009/), [40940405](https://pubmed.ncbi.nlm.nih.gov/40940405/) |
| c.1102G>A, p.Ala368Thr | Missense | Cousin (compound het); Aoki/Zhang (homozygous) | RALF | [31204009](https://pubmed.ncbi.nlm.nih.gov/31204009/), [40762441](https://pubmed.ncbi.nlm.nih.gov/40762441/) |
| c.1109T>C, p.Leu370Pro | Missense | Cousin | RALF | [31204009](https://pubmed.ncbi.nlm.nih.gov/31204009/) |
| c.1853_1858del, p.Val618_Lys619del | In-frame deletion | Cousin | RALF | [31204009](https://pubmed.ncbi.nlm.nih.gov/31204009/) |
| c.662A>C, p.His221Pro | Missense | Aoki patient 1 | RALF | [40940405](https://pubmed.ncbi.nlm.nih.gov/40940405/) |
| c.1435G>C, p.Ala479Pro | Missense, homozygous | Nuzhnaya | RALF, neutropenia | [41057908](https://pubmed.ncbi.nlm.nih.gov/41057908/) |
| c.1672-1G>A with p.Arg519Ter | Splice + nonsense | Launay P1, P2 | Spastic paraplegia and ALF (P1); fatal ALF (P2) | [37463447](https://pubmed.ncbi.nlm.nih.gov/37463447/) |
| c.1672-1G>C, homozygous | Splice | Launay P3 | Spastic paraplegia | [37463447](https://pubmed.ncbi.nlm.nih.gov/37463447/) |
| c.1672-1G>T with exon 12–14 deletion | Splice + multi-exon deletion | Cui | Fatal RALF, skeletal, delay | [41158795](https://pubmed.ncbi.nlm.nih.gov/41158795/) |
| c.1501C>T, p.Arg501Ter with c.1671_1671+2del, p.Val557del | Nonsense + in-frame | Quiroz | Pure spastic paraplegia | [38990652](https://pubmed.ncbi.nlm.nih.gov/38990652/) |

**Curation cautions**
- *Likely duplicate.* The homozygous p.Ala368Thr patients in Aoki 2026 and Zhang 2025 are probably the same person. Genotype and biopsy findings match, and the papers share an author. This is my inference.
- *Unclear phase.* In the Cui family, the mother was heterozygous and the father had "no variant". The text calls the child compound heterozygous, but a figure legend says "hemizygous". Biparental inheritance is not clearly established.
- *Unread genotype.* The Kumar 2024 patient had compound heterozygous variants found by exome sequencing, but I could not retrieve which ones ([PMID:39186236](https://pubmed.ncbi.nlm.nih.gov/39186236/)).

**Splicing.** The c.1672-1 variants use an acceptor 21 bp inside exon 12. This gives "an in-frame deletion of 7 amino acids (p.Phe558_Gln564del)" (full text, [PMID:37463447](https://pubmed.ncbi.nlm.nih.gov/37463447/)). The intron 11 boundary has been proposed as a mutational hotspot ([PMID:38990652](https://pubmed.ncbi.nlm.nih.gov/38990652/)).

### Classification and population frequency

| Variant | ClinVar status | Frequency / in silico |
|---|---|---|
| p.Ala368Thr | Uncertain (2022 submission); also a 2019 Pathogenic entry without criteria | gnomAD exome AF 7.98×10⁻⁶; CADD 33 |
| p.Leu370Pro | Pathogenic, no assertion criteria | No gnomAD entry returned; CADD 27.7 |
| c.1333+1G>A | Conflicting | gnomAD exomes about 5×10⁻⁵ |
| c.1333+1G>T | Pathogenic, no assertion criteria | TOPMed about 1×10⁻⁵ |
| p.Val618_Lys619del | Uncertain (2017) | None listed |
| p.Arg519Ter | Conflicting | gnomAD exomes about 1–2×10⁻⁵ |
| p.Ala479Pro | Likely pathogenic (PM2, PP3, PM1, PP4; authors' call) | Absent from gnomAD v4.1.0 |
| p.Arg501Ter; p.Val557del | p.Val557del: earlier VUS | gnomAD v4.0 1.10×10⁻⁵; 1.60×10⁻⁵ |

Sources: [ClinVar via E-utilities](https://www.ncbi.nlm.nih.gov/clinvar/?term=RINT1%5Bgene%5D), [MyVariant.info](https://myvariant.info/v1/query?q=rs545894353&fields=gnomad_exome.af,cadd.phred,clinvar), PMID:41057908, PMID:38990652. Several ClinVar entries were read in summarized form†.

ClinVar searches for *RINT1* returned 53 records tagged pathogenic and 21 tagged likely pathogenic. These counts cover all conditions and may include large copy-number variants, so they are not ILFS3 counts.

**Functional consequence.** The effect is partial loss of function (hypomorphic).
- Patient fibroblasts show reduced RINT1 protein ([PMID:31204009](https://pubmed.ncbi.nlm.nih.gov/31204009/), [PMID:37463447](https://pubmed.ncbi.nlm.nih.gov/37463447/)).
- Genotyped patients generally carry at least one allele that could leave residual protein.
- Complete loss is lethal in mouse embryos ([PMID:17470549](https://pubmed.ncbi.nlm.nih.gov/17470549/)).

**Genotype–phenotype**
- Variants at the intron 11/exon 12 boundary cluster with neurological disease, and c.1333+1 variants cluster with liver and skeletal disease.
- One review says an association "seems likely" ([PMID:38279772](https://pubmed.ncbi.nlm.nih.gov/38279772/)). The pooled analysis could not establish one ([PMID:41159810](https://pubmed.ncbi.nlm.nih.gov/41159810/)).

**Heterozygous carriers and cancer**
- A 2014 study linked rare *RINT1* variants to breast cancer (OR 3.24, 95% CI 1.29–8.17) ([PMID:25050558](https://pubmed.ncbi.nlm.nih.gov/25050558/)).
- A larger study did not replicate it, with rare variants in 1.38% of cases and 1.43% of controls: "the results do not provide any support for RINT1 being a moderate-penetrance breast cancer susceptibility gene" ([PMID:27544226](https://pubmed.ncbi.nlm.nih.gov/27544226/)).

**Modifiers, epigenetics, chromosomal abnormalities.** No disease-specific data were found, apart from the exon 12–14 deletion above.

---

## 5. Environmental Information

- **Infectious agents:** Febrile infections act as triggers, not root causes. No single pathogen is implicated.
- **Toxins:** None is known to cause the disease. Avoiding hepatotoxic agents is advised ([PMID:38990652](https://pubmed.ncbi.nlm.nih.gov/38990652/)).
- **Lifestyle:** No evidence for diet, smoking or exercise. Avoiding fasting during illness is recommended by analogy with *NBAS* disease ([PMID:42938340](https://pubmed.ncbi.nlm.nih.gov/42938340/)).

---

## 6. Mechanism and Pathophysiology

### Ordered causal chain

1. **Biallelic *RINT1* variants** lead to reduced or unstable RINT1 protein. *Demonstrated in patient fibroblasts.*
2. **RINT1 loss** results in instability of the NRZ tether (NBAS–RINT1–ZW10). *Demonstrated in Launay P1 and P3, where ZW10 and NBAS were also reduced. NBAS and ZW10 were reportedly not reduced in the Cousin patients, so this step may depend on genotype.*
3. **NRZ impairment** leads to defective Golgi-to-ER retrograde transport and abnormal Golgi structure. *Golgi change is demonstrated in patient cells. The transport defect is supported by cell-line knockdown.* The pathway then branches:
   - **3a. Autophagy.** Loss of RINT1 function results in impaired autophagic flux. *Demonstrated in patient fibroblasts and mouse neurons.*
   - **3b. ER stress.** Trafficking failure leads to activation of the unfolded protein response. *Demonstrated in experimental models; not shown in patient liver.*
   - **3c. Lipids.** Loss of NRZ–RAB18 tethering leads to abnormal lipid droplets, low triglycerides and altered phospholipids. *Lipid changes demonstrated in patient cells and plasma; the causal link to RAB18–NRZ is inferred.*
   - **3d. Mitochondria.** Lipid change leads to fragmented mitochondria, low ATP and high ROS. *Findings demonstrated; their order is inferred.*
   - **3e. Matrix.** Impaired secretory transport leads to abnormal extracellular matrix. *Matrix changes seen in patient hepatocyte-like cells; the mechanism is inferred.*
4. **Fever, viral signals or IL-1β** act on these vulnerable cells and lead to hepatocyte injury. *Demonstrated in vitro as LDH release.*
5. **Hepatocyte injury (from 3a, 3b, 3d and 4)** results in transaminase surges, coagulopathy, hypoglycemia and hyperammonemia. *Clinical outcome observed; the link is inferred.*
6. **Resolution of the trigger** results in recovery, sometimes incomplete. **Repeated or severe injury** leads to fibrosis or death.
7. **Extrahepatic branches (all inferred):** 3a and 3e lead to vertebral and pelvic dysplasia. 3a, 3c and 3d lead to corticospinal and optic pathway disease.

### Supporting evidence

**Normal function**
- RINT1 is part of the NRZ complex, GO:0070939 (Dsl1/NZR complex), at the GO:0005789 (endoplasmic reticulum membrane) ([UniProt](https://rest.uniprot.org/uniprotkb/Q6NUQ1.txt)).
- It links ZW10 to the syntaxin 18 SNARE complex: "RINT-1 coordinates the localization and function of ZW10" ([PMID:16571679](https://pubmed.ncbi.nlm.nih.gov/16571679/), in vitro).
- NBAS (then called NAG) was later identified as part of the same complex ([PMID:19369418](https://pubmed.ncbi.nlm.nih.gov/19369418/)).
- Relevant processes are GO:0006890 (retrograde vesicle-mediated transport, Golgi to ER), GO:0060628 (regulation of ER to Golgi vesicle-mediated transport) and GO:0007030 (Golgi organization).

**Autophagy**
- "UVRAG interacts with RINT-1, and acts as an integral component of the RINT-1-containing ER tethering complex." Autophagy induction releases UVRAG, which then helps mobilize Atg9 ([PMID:24056303](https://pubmed.ncbi.nlm.nih.gov/24056303/), in vitro).
- Patient variants disrupted LC3-II turnover and interactions with tether and SNARE partners ([PMID:40940405](https://pubmed.ncbi.nlm.nih.gov/40940405/)).
- Terms: GO:0006914 (autophagy); GO:0097352 (autophagosome maturation).

**ER stress**
- The authors of the Japanese series concluded that loss of RINT1 function activates the unfolded protein response, impairs autophagy and disturbs lipid storage ([PMID:40940405](https://pubmed.ncbi.nlm.nih.gov/40940405/)).
- Terms: GO:0034976 (response to endoplasmic reticulum stress); GO:0030968 (endoplasmic reticulum unfolded protein response).

**Lipidomics** ([PMID:37463447](https://pubmed.ncbi.nlm.nih.gov/37463447/), patient fibroblasts and plasma)
- "pathogenic RINT1 variants induce defective lipid-droplet biogenesis and profound lipid abnormalities"
- CHEBI:17855 (triglyceride) and CHEBI:18035 (diglyceride) were decreased.
- CHEBI:64482 (phosphatidylcholine), CHEBI:16038 (phosphatidylethanolamine) and CHEBI:18303 (phosphatidyl-L-serine) were increased. PC/PE and PC/PS ratios fell.
- The pure spastic paraplegia patient showed a similar plasma pattern ([PMID:38990652](https://pubmed.ncbi.nlm.nih.gov/38990652/)).
- RAB18 normally binds NRZ to form ER–lipid droplet contacts ([PMID:29367353](https://pubmed.ncbi.nlm.nih.gov/29367353/)).
- Terms: GO:0140042 (lipid droplet formation); GO:0019432 (triglyceride biosynthetic process).

**Mitochondria.** Patient fibroblasts had fragmented mitochondria, disorganized cristae, lower ATP, higher ROS and a DRP1 phosphorylation pattern favoring fission ([PMID:37463447](https://pubmed.ncbi.nlm.nih.gov/37463447/)). One patient's liver biopsy showed giant and degenerating mitochondria ([PMID:40762441](https://pubmed.ncbi.nlm.nih.gov/40762441/)).

**Fever and innate immunity** ([PMID:40762441](https://pubmed.ncbi.nlm.nih.gov/40762441/), iPSC-derived hepatocyte-like cells)
- LDH release rose at 40 °C and after IL-1β or poly I:C, but not after LPS or CpG DNA.
- The authors conclude that "cytokine responses, particularly those triggered by viral infections, play a central role".
- Limits: one patient, no gene-corrected control and no rescue experiment.
- Heat does not explain everything. Golgi morphology did not change at 40 °C in fibroblasts ([PMID:37463447](https://pubmed.ncbi.nlm.nih.gov/37463447/)).

**Transcriptomics and matrix**
- "Transcriptome sequencing revealed dysregulated gene expression associated with the extracellular matrix (ECM)." Chondroitin sulfate, heparan sulfate and hyaluronan were abnormal ([PMID:40762441](https://pubmed.ncbi.nlm.nih.gov/40762441/)).
- Reported detail†: 2,962 genes up and 2,788 down, with reduced heparan sulfate sulfation and markedly reduced hyaluronan.
- Terms: GO:0030198 (extracellular matrix organization); CHEBI:28815 (heparan sulfate); CHEBI:16336 (hyaluronic acid).
- NRZ also supports collagen export: "Without the NRZ complex, the TANGO1 ring does not assemble" ([PMID:29513218](https://pubmed.ncbi.nlm.nih.gov/29513218/)). This is a plausible but untested route to the bone disease.

**Genome stability.** RINT1 binds RAD50 and supports the G2/M checkpoint, GO:0007095 (mitotic G2 DNA damage checkpoint signaling) ([PMID:11096100](https://pubmed.ncbi.nlm.nih.gov/11096100/)). No evidence was found that this drives ILFS3.

**Cell types**
- Shown or strongly implicated: CL:0000182 (hepatocyte).
- Used as patient model: CL:0000057 (fibroblast).
- Inferred: CL:0000540 (neuron), CL:0000138 (chondrocyte), CL:0000775 (neutrophil).
- Mildly increased CL:0000091 (Kupffer cell) numbers were seen on biopsy ([PMID:31204009](https://pubmed.ncbi.nlm.nih.gov/31204009/)).

**Not available.** No single-cell, spatial, epigenomic or patient-liver proteomic studies were found.

---

## 7. Anatomical Structures Affected

| Level | Structures |
|---|---|
| Primary organ | UBERON:0002107 (liver) |
| Skeletal | UBERON:0001130 (vertebral column); UBERON:0006767 (head of femur); UBERON:0001269 (acetabular part of hip bone) |
| Nervous system | UBERON:0002707 (corticospinal tract), inferred from spasticity; UBERON:0000941 (cranial nerve II); cerebellar atrophy and thin corpus callosum on MRI in one patient |
| Secondary | Kidney: hepatorenal syndrome in one patient; proximal tubule vacuolization at another's autopsy |
| Marrow | Neutrophil-lineage depletion in one patient |
| Subcellular | GO:0005783 (endoplasmic reticulum), GO:0005789 (endoplasmic reticulum membrane), Golgi, lipid droplets, mitochondria, autophagosomes |

Sources: [PMID:37463447](https://pubmed.ncbi.nlm.nih.gov/37463447/), [PMID:41158795](https://pubmed.ncbi.nlm.nih.gov/41158795/), [PMID:41057908](https://pubmed.ncbi.nlm.nih.gov/41057908/), [HPO](https://ontology.jax.org/api/network/annotation/OMIM:618641).

**Laterality.** Spasticity was bilateral in the Quiroz patient. No data show asymmetry.

---

## 8. Temporal Development

**Onset.** Liver crises begin acutely, usually in infancy.
- Median age was 12 months (n=5, range 8–120 months) in one review ([PMID:38279772](https://pubmed.ncbi.nlm.nih.gov/38279772/)).
- Median presentation was 9 months (7 months to 3 years) in another ([PMID:41159810](https://pubmed.ncbi.nlm.nih.gov/41159810/)).
- The earliest reported onset was 6 months ([PMID:40762441](https://pubmed.ncbi.nlm.nih.gov/40762441/)). The latest first crisis was at 10 years ([PMID:37463447](https://pubmed.ncbi.nlm.nih.gov/37463447/)).

**Course.** The liver disease is episodic with recovery between crises, although recovery can be incomplete. The number of episodes varies widely.
- One patient had more than 20 episodes, each resolving within a week ([PMID:40762441](https://pubmed.ncbi.nlm.nih.gov/40762441/)).
- Another progressed from liver injury at 9 and 19 months to fatal failure at 30 months ([PMID:41158795](https://pubmed.ncbi.nlm.nih.gov/41158795/)).

**Does it improve with age?** This is unsettled.
- The last flare occurred at a median age of 4.8 years in the pooled data ([PMID:41159810](https://pubmed.ncbi.nlm.nih.gov/41159810/)).
- The Peters review is inconsistent. It says crises seem to decrease with age, but also that the question "cannot be answered based on the existing data" for *RINT1* ([PMID:38279772](https://pubmed.ncbi.nlm.nih.gov/38279772/)).
- A 2026 review notes that the evidence is much stronger for *NBAS* ([PMID:42938340](https://pubmed.ncbi.nlm.nih.gov/42938340/)).

**Neurological course.** Spastic paraplegia appears at about 15 months to 3 years. It was progressive in the Launay patients and stable at age 4 in the Quiroz patient.

**Critical window.** The start of any febrile illness, particularly in early childhood.

---

## 9. Inheritance and Population

- **Inheritance:** HP:0000007 (Autosomal recessive inheritance).
- **Prevalence and incidence:** No estimate exists. The count in the retrieved reports is about 12 genotyped patients: Cousin 3, Launay 3, Quiroz 1, Kumar 1, Cui 1, Nuzhnaya 1, Aoki 2 (counting Zhang's patient once). Three more affected siblings were not genotyped.
- **Share of cases:** In a pooled RALF series, *RINT1* explained 6 of 168 patients (3.6%), against 111 for *NBAS* and 31 for *LARS1* ([PMID:41159810](https://pubmed.ncbi.nlm.nih.gov/41159810/)). This reflects published cases, not population frequency.
- **Penetrance:** It appears high for some *RINT1*-related disease, but liver penetrance is incomplete or age-dependent. By my count, 10 of 12 genotyped patients had liver crises.
- **Expressivity:** Highly variable, even between siblings (Launay P1 and P2).
- **Founder effect:** Possible in the Chuvash population. The proband had an 18.5 Mb run of homozygosity, and the shared ancestor was estimated at about 6.7 generations ago ([PMID:41057908](https://pubmed.ncbi.nlm.nih.gov/41057908/)). This rests on one family.
- **Sex ratio:** 3 of 6 were male ([PMID:41159810](https://pubmed.ncbi.nlm.nih.gov/41159810/)).
- **Geography:** Reports include patients from Japan, Xinjiang (China), Chuvashia (Russia) and India, and one of Swedish heritage.
- **Carrier frequency, mosaicism, anticipation:** No published data. Anticipation is not expected for this type of variant.

---

## 10. Diagnostics

**Laboratory tests during crises.** Check AST, ALT, bilirubin, PT/INR, glucose and ammonia. Values from the Cui patient illustrate the pattern ([PMID:41158795](https://pubmed.ncbi.nlm.nih.gov/41158795/)):

| Age (months) | Peak AST/ALT (U/L) | INR | Glucose (mmol/L) |
|---|---|---|---|
| 9 | 2461/1902 | 1.4 | 4.78 |
| 19 | 4161/7156 | 1.4 | 3.72 |
| 29 | 4867/1426 | 7.3 | 2.76 |
| 30 | 4438/17367 | 8.6 | 2.36 |

**Biomarkers.** "There are no specific biomarkers for these diseases" ([PMID:38279772](https://pubmed.ncbi.nlm.nih.gov/38279772/)). The lipid profile is a research finding only.

**Imaging**
- Spine and pelvis radiographs for vertebral beaking and hip changes.
- Liver ultrasound.
- Brain MRI if neurological signs are present. Launay P1 had periventricular signal change, a thin corpus callosum and later cerebellar atrophy. The Quiroz patient's MRI was normal.

**Biopsy.** Findings are nonspecific: fibrosis, steatosis or mildly increased Kupffer cells ([PMID:31204009](https://pubmed.ncbi.nlm.nih.gov/31204009/)).

**Genetic testing**
- First line is NCIT:C101295 (Whole Exome Sequencing) or a rapid panel including *NBAS*, *RINT1*, *SCYL1* and *LARS1* ([PMID:41159810](https://pubmed.ncbi.nlm.nih.gov/41159810/)).
- Testing during the first unexplained severe episode is proposed, rather than waiting for recurrence ([PMID:42938340](https://pubmed.ncbi.nlm.nih.gov/42938340/)).
- Exome sequencing gave a diagnosis in 37% (97/260) of indeterminate pediatric ALF and 64% of recurrent cases ([PMID:37976411](https://pubmed.ncbi.nlm.nih.gov/37976411/), 2024). These yields cover all genes.
- NCIT:C101294 (Whole Genome Sequencing) solved the Quiroz case after a nondiagnostic clinical exome.
- Copy-number analysis is worthwhile, given the exon 12–14 deletion.
- RNA studies help interpret intron 9 and intron 11 boundary variants.
- Karyotype, FISH, mitochondrial DNA and repeat-expansion testing have no specific role for confirming *RINT1*.

**Diagnostic criteria.** None are standardized. Normal bones do not exclude the diagnosis ([PMID:42938340](https://pubmed.ncbi.nlm.nih.gov/42938340/)).

**Differential diagnosis**

| Condition | Gene | Distinguishing points |
|---|---|---|
| MONDO:0014659 (infantile liver failure syndrome 2) | *NBAS* | Commonest cause of RALF; can include immune defects |
| MONDO:0013889 (short stature-optic atrophy-Pelger-Huët anomaly syndrome) | *NBAS* | Pelger–Huët cells, optic atrophy |
| MONDO:0014744 (acute infantile liver failure-cerebellar ataxia-peripheral sensory motor neuropathy syndrome) | *SCYL1* | Progressive cholestatic course |
| MONDO:0024568 (infantile liver failure syndrome 1) | *LARS1* | Aminoacyl-tRNA synthetase defect |
| Wolcott–Rallison syndrome | *EIF2AK3* | Clinically similar† |
| Other metabolic disease | *TRMU*, *DLD*, *OTC* | Mitochondrial or urea-cycle features |
| Cerebral palsy | – | Possible misdiagnosis of the spastic form |

Sources: [PMID:38279772](https://pubmed.ncbi.nlm.nih.gov/38279772/), [PMID:42938340](https://pubmed.ncbi.nlm.nih.gov/42938340/), [PMID:41159810](https://pubmed.ncbi.nlm.nih.gov/41159810/), [PMID:26286438](https://pubmed.ncbi.nlm.nih.gov/26286438/), [PMID:38990652](https://pubmed.ncbi.nlm.nih.gov/38990652/).

**Screening.** I found no newborn screening test. Siblings should be tested once the family variants are known.

---

## 11. Outcome and Prognosis

**Survival**
- Ten-year survival was 67% for *RINT1*, against 89% for *NBAS*, 100% for *SCYL1* and 64% for *LARS1* ([PMID:41159810](https://pubmed.ncbi.nlm.nih.gov/41159810/)). The *RINT1* figure rests on six patients.
- Two of the first six patients died of liver failure, at 14 months and 3 years ([PMID:38279772](https://pubmed.ncbi.nlm.nih.gov/38279772/)). That review's own table lists three deaths, an unexplained inconsistency.
- Later reports add the Cui patient's death at about 30 months. Three ungenotyped siblings also died: one of the Cui patient's at 19 months, and two of the Nuzhnaya proband's at 13 months and 8 years.
- Long survival is possible. One patient was alive at 21 with normal development ([PMID:40762441](https://pubmed.ncbi.nlm.nih.gov/40762441/)).
- Life expectancy cannot be estimated. The data "cannot support reliable estimates of age-specific mortality, recurrence, or transplant-free survival" ([PMID:42938340](https://pubmed.ncbi.nlm.nih.gov/42938340/), full text).

**Complications.** Reported complications are coagulopathy, encephalopathy, hepatorenal syndrome, HP:0100520 (Oliguria), liver fibrosis, and long-term motor or visual disability.

**Prognostic factors.** None are validated. Severe coagulopathy accompanied the fatal course in the Cui patient. The effect of genotype remains uncertain.

---

## 12. Treatment

No curative or disease-specific drug exists. Acute care follows *NBAS* practice and expert opinion ([PMID:42938340](https://pubmed.ncbi.nlm.nih.gov/42938340/), [PMID:38279772](https://pubmed.ncbi.nlm.nih.gov/38279772/)).

| Intervention | NCIT term | Evidence in ILFS3 |
|---|---|---|
| Early, aggressive fever control | NCIT:C2356 (Analgesic and Antipyretic) | Expert advice; no trial |
| IV glucose, avoid fasting | – | Expert advice, by analogy with *NBAS* |
| Lipid infusion | – | Individual *NBAS* cases only; not studied in *RINT1*† |
| N-acetylcysteine | NCIT:C200 (Acetylcysteine) | May be considered; not evaluated in *RINT1*. An *NBAS* study of 16 patients found only "a trend" toward milder crises ([PMID:42358045](https://pubmed.ncbi.nlm.nih.gov/42358045/), 2026) |
| Fresh frozen plasma | NCIT:C89783 (Fresh Frozen Plasma) | Used in the Cui patient |
| Vitamin K | NCIT:C943 (Vitamin K) | Did not correct coagulopathy in the Cui patient |
| Glycyrrhizin | – | One patient; episodes resolved within a week, causality unproven ([PMID:40762441](https://pubmed.ncbi.nlm.nih.gov/40762441/)) |
| G-CSF for neutropenia | NCIT:C26078 (Granulocyte Colony-Stimulating Factor) | "good response" in one patient ([PMID:41057908](https://pubmed.ncbi.nlm.nih.gov/41057908/)) |
| Liver transplantation | NCIT:C15271 (Liver Transplantation) | One or two patients; see below |
| Physical therapy, orthoses | NCIT:C15302 (Physical Therapy) | Orthoses used in the Quiroz patient. Physical therapy is a reasonable measure, not a sourced recommendation |

**Antipyretic choice.** The Peters review recommends metamizole 8–16 mg/kg per dose, at least 6 hours apart, maximum 1,000 mg per dose. It advises avoiding NCIT:C561 (Ibuprofen) because of bleeding risk, and argues against paracetamol ([PMID:38279772](https://pubmed.ncbi.nlm.nih.gov/38279772/)). This is one expert group's opinion covering the three trafficking disorders. Local drug availability and specialist advice should guide use.

**Liver transplantation**
- Reviews disagree on numbers. Peters counts two *RINT1* recipients, neither with further crises. Sutton counts one. Lipiński describes one at age 8. These probably overlap.
- Peters calls it "a treatment of last resort", since the disease may ease with age and extrahepatic features persist.
- Across all RALF genes, 18 of 168 patients were transplanted, with no recurrence reported ([PMID:41159810](https://pubmed.ncbi.nlm.nih.gov/41159810/)).

**Advanced and experimental therapy.** I found no gene, cell or RNA therapy for *RINT1*. The Quiroz letter cites a natural-history study, NCT04712812. My ClinicalTrials.gov query failed, so the absence of interventional trials is unconfirmed. No pharmacogenomic guidance was found.

---

## 13. Prevention

- **Primary:** NCIT:C15240 (Genetic Counseling) is central. Carrier couples have a 25% recurrence risk per pregnancy under recessive inheritance. The Cui family had a second affected child after no counseling, and the authors recommend early testing and prenatal diagnosis ([PMID:41158795](https://pubmed.ncbi.nlm.nih.gov/41158795/)).
- **Secondary:** Test siblings early, and sequence at the first unexplained febrile liver failure.
- **Tertiary:**
  - Provide a written emergency plan. "an early and consequent implementation of an emergency protocol seems crucial for optimal therapeutic management" ([PMID:38279772](https://pubmed.ncbi.nlm.nih.gov/38279772/)).
  - Teach families fever precautions, and avoid hepatotoxic drugs.
  - Arrange hepatology and ophthalmology review, including for patients with a purely neurological presentation ([PMID:38990652](https://pubmed.ncbi.nlm.nih.gov/38990652/)).
- **Immunization:** No *RINT1*-specific vaccine guidance was found. Reducing febrile infection is a logical goal, but it is untested.
- **Population measures:** Not applicable, given extreme rarity.

---

## 14. Other Species and Natural Disease

**Orthologs** ([Alliance](https://www.alliancegenome.org/api/gene/HGNC:21876/orthologs); NCBI Gene)

| Species | Gene | NCBI Gene ID |
|---|---|---|
| NCBITaxon:10090 (Mus musculus) | *Rint1* (MGI:1916233) | 72772 |
| NCBITaxon:10116 (Rattus norvegicus) | *Rint1* | 296750 |
| NCBITaxon:7955 (Danio rerio) | *rint1* | 562894 |
| NCBITaxon:7227 (Drosophila melanogaster) | *Rint1* | 38807 |
| Budding yeast | *TIP20* (SGD:S000003113) | Not retrieved |

- **Natural disease:** No naturally occurring animal disease or affected breed was found in these searches. OMIA was not queried directly.
- **Conservation:** The role in trafficking and autophagy is ancient. In yeast, "Tip20 functions downstream of Atg5 and upstream of Atg1, Atg9 and Atg14 in the autophagy pathway" ([PMID:30837368](https://pubmed.ncbi.nlm.nih.gov/30837368/)).
- **Transmission:** Not applicable to a genetic disorder.

---

## 15. Model Organisms

| Model | Key findings | Relevance to ILFS3 |
|---|---|---|
| Mouse, homozygous knockout | Embryonic lethal at E5–E6 ([PMID:17470549](https://pubmed.ncbi.nlm.nih.gov/17470549/)) | Shows the gene is essential; cannot model liver crises |
| Mouse, heterozygous | Tumors in about 81% in one study ([PMID:17470549](https://pubmed.ncbi.nlm.nih.gov/17470549/)). None on pure C57BL/6J in another ([PMID:28264000](https://pubmed.ncbi.nlm.nih.gov/28264000/)) | Conflicting; not a disease model |
| Mouse, neural progenitor knockout | "inactivation of Rint1 in neuroprogenitors led to death at birth"; ER stress and blocked autophagosome clearance ([PMID:26383973](https://pubmed.ncbi.nlm.nih.gov/26383973/)) | Supports the neurological branch |
| Mouse, retinal progenitor knockout | Ganglion cell loss, optic nerve malformation, blindness; rescued by *Trp53* loss ([PMID:32850831](https://pubmed.ncbi.nlm.nih.gov/32850831/)) | Parallels human optic nerve hypoplasia |
| *Drosophila*, fat-body knockdown | Tissue atrophy, fewer lipid droplets ([PMID:40940405](https://pubmed.ncbi.nlm.nih.gov/40940405/)) | Partial analog of liver and lipid defects |
| Patient iPSC hepatocyte-like cells | Injury with heat, IL-1β and poly I:C ([PMID:40762441](https://pubmed.ncbi.nlm.nih.gov/40762441/)) | Best model of triggered liver injury |
| Patient fibroblasts | NRZ, Golgi, autophagy, lipid and mitochondrial defects ([PMID:31204009](https://pubmed.ncbi.nlm.nih.gov/31204009/), [PMID:37463447](https://pubmed.ncbi.nlm.nih.gov/37463447/)) | Useful for variant testing |

**Main gap.** I found no hepatocyte-specific or patient-variant knock-in animal, and no model of the skeletal disease. MGI lists 13 mouse *Rint1* alleles ([MGI](https://www.informatics.jax.org/marker/MGI:1916233)).

---

## Key Uncertainties for Curators

1. **One disease or two?** The spastic paraplegia presentation may be a separate *RINT1* disorder or one end of a spectrum. Launay P1, with both liver failure and spastic paraplegia, favors a spectrum.
2. **Neutropenia** rests on one family. The pooled review found no hematological abnormality in its six *RINT1* patients.
3. **Osteogenesis imperfecta** should not be annotated. Sutton's text says half the cohort had it, but the paper's own table lists none.
4. **Variant classifications** in ClinVar lag behind the literature for several published alleles.
5. **HPO frequencies** reflect only the first three patients and overstate skeletal involvement compared with later reports.

---

## Principal References

| PMID | Citation | Evidence type |
|---|---|---|
| [31204009](https://doi.org/10.1016/j.ajhg.2019.05.011) | Cousin et al., *Am J Hum Genet*, Jul 2019 | Human clinical, in vitro |
| [37463447](https://doi.org/10.1172/JCI162836) | Launay et al., *J Clin Invest*, Jul 2023 | Human clinical, in vitro |
| [38990652](https://doi.org/10.1172/JCI178919) | Quiroz et al., *J Clin Invest*, 2024 | Human clinical, in vitro |
| [38279772](https://doi.org/10.1002/jimd.12707) | Peters et al., *J Inherit Metab Dis*, online Jan 2024 | Review |
| [39186236](https://doi.org/10.1007/s12098-024-05230-x) | Kumar et al., *Indian J Pediatr*, 2024 | Case letter (full text not read) |
| [40762441](https://doi.org/10.1096/fj.202500742R) | Zhang et al., *FASEB J*, Aug 2025 | In vitro, case detail |
| [40940405](https://doi.org/10.1038/s10038-025-01404-3) | Aoki et al., *J Hum Genet*, online Sep 2025 | Human, in vitro, *Drosophila* (abstract only) |
| [41057908](https://doi.org/10.1186/s40246-025-00827-5) | Nuzhnaya et al., *Hum Genomics*, Oct 2025 | Human clinical, computational |
| [41158795](https://doi.org/10.3389/fped.2025.1698931) | Cui et al., *Front Pediatr*, Oct 2025 | Human clinical |
| [41159810](https://doi.org/10.1111/liv.70412) | Sutton et al., *Liver Int*, Oct 2025 | Systematic review |
| [42938340](https://doi.org/10.3390/genes17101225) | Lipiński et al., *Genes*, Oct 2026 | Systematic review |
| [37976411](https://doi.org/10.1097/HEP.0000000000000684) | Lenz et al., *Hepatology*, 2024 | Human cohort |

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 42 |
| Resolved | 38 |
| Unresolved (possible confabulation) | 4 |
| Unverifiable | 0 |
| Quoted claims checked | 11 |
| Quoted claims found in source | 9 |
| Quoted claims **not** found in source | 2 |
| References weighed for topical relevance | 38 |
| On topic | 21 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1002/jimd.12707` (5 mentions) - Identifier did not resolve to a record
- `DOI:10.1007/s12098-024-05230-x` (4 mentions) - Identifier did not resolve to a record
- `DOI:10.1172/JCI162836` (2 mentions) - Identifier did not resolve to a record
- `DOI:10.1186/s40246-025-00827-5` (2 mentions) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:42938340` *(abstract only)*: "suggest that substantial residual RINT1 function may be required for survival"
  - closest text in source: "Reports were classified into two non-combinable evidence sets: strict RALF, requiring at least two documented pediatric acute liver failure episodes with recovery of liver synthetic function between episodes, and contextual disease-specific evidence used only to inform broader natural history, treatment, or transplantation"
- `PMID:42938340` *(abstract only)*: "cannot support reliable estimates of age-specific mortality, recurrence, or transplant-free survival"
  - closest text in source: "CONCLUSIONS: Genomic testing during a first unexplained severe episode is proposed to avoid waiting for recurrence, but most disorder-specific treatment and transplantation conclusions remain based on limited observational evidence and expert practice."

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 97 |
| Resolved | 86 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 5 |
| Not in the configured ontologies | 6 |
| Terms whose name was checked | 78 |
| Terms named correctly | 76 |
| Terms named as a **different** term | 1 |
| Terms whose name is worth a second look | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0032844` (9 mentions) - the report calls it "OLS4", "infantile liver failure syndrome 3; ILFS3; OMIM 618641", "infantile liver failure syndrome 3"; MONDO calls it **infantile liver failure syndrome 3**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `GO:0006890` (2 mentions) - the report calls it "retrograde vesicle-mediated transport, Golgi to ER"; GO calls it **retrograde vesicle-mediated transport, Golgi to endoplasmic reticulum**, and lists "retrograde vesicle-mediated transport, Golgi to ER" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0032844` - called "OLS4", "infantile liver failure syndrome 3; ILFS3; OMIM 618641", "infantile liver failure syndrome 3"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `MEDGEN:1684678` (1 mention)
- `MIM:618641` (1 mention)
- `OMIM:618641` (6 mentions), reported as "JAX, 21 terms"
- `NCBIGene:60561` (1 mention), reported as "RINT1"
- `MGI:1916233` (4 mentions), reported as "Rint1"
- `SGD:S000003113` (1 mention), reported as "TIP20"

### Terms the ontology service could not be reached for

4 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `CL:0000540` (1 mention)
- `CL:0000091` (1 mention)
- `UBERON:0001130` (1 mention)
- `MONDO:0014744` (1 mention)

### Terms whose obsolescence could not be checked

6 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `CL:0000775` (1 mention)
- `UBERON:0006767` (1 mention)
- `UBERON:0001269` (1 mention)
- `UBERON:0000941` (1 mention)
- `MONDO:0014659` (1 mention)
- `NCIT:C200` (1 mention)