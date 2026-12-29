---
provider: claude_code
model: claude-haiku-4-5-20251001, claude-opus-5[1m]
cached: false
start_time: '2026-12-05T18:43:18.645872'
end_time: '2026-12-05T19:04:06.070172'
duration_seconds: 1247.42
template_file: templates/disease_pathophysiology_research.md
template_sha: f452f0a9c7e3536175154b9683c45663f686f283
template_variables:
  disease_name: Tenosynovial Giant Cell Tumor
  mondo_id: MONDO:0002522
  category: Cancer
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: fibrous histiocytoma of tendon sheath; giant cell neoplasm of Tenosynovium;
    giant cell neoplasm of tendon sheath; giant cell neoplasm of the Tenosynovium;
    giant cell tumor of Tenosynovium; giant cell tumor of tendon sheath; giant cell
    tumor of the Tenosynovium; giant cell tumour of the Tenosynovium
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
  - claude-haiku-4-5-20251001
  - claude-opus-5[1m]
  web_search_requests: 41
  num_turns: 113
  total_cost_usd: 9.125076499999995
  session_id: bcf2f182-24d1-411d-8010-72c190f1d911
  stop_reason: end_turn
  permission_denials: 1
  denied_tools:
  - Bash
  tool_calls: 107
  retrieval_calls: 106
  assistant_text_blocks: 3
citation_count: 85
reference_validation:
  total_references: 73
  verified: 71
  not_found: 2
  unverifiable: 0
  confabulation_rate: 0.027
  quotes_checked: 11
  quotes_valid: 5
  quotes_unsupported: 6
  unsupported_quote_references:
  - PMID:40392406
  - PMC:PMC12328534
  - PMID:35265077
  - PMID:40126353
  relevance_assessed: 71
  on_topic: 56
  unresolved_references:
  - DOI:10.1016/j.ejso.2024.01.005
  - DOI:10.1302/0301-620X.108B.BJJ-2026-0394
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 37
  verified: 33
  not_found: 0
  obsolete: 1
  unverifiable: 3
  confabulation_rate: 0.0
  labels_checked: 6
  labels_matching: 2
  labels_mismatched: 4
  mislabelled_terms:
  - term_id: MONDO:0002522
    reported_labels:
    - if available
    - Mondo
    - EBI OLS4
    ontology_label: tenosynovial giant cell tumor
  - term_id: NCIT:C3402
    reported_labels:
    - NCI Thesaurus
    ontology_label: Tenosynovial Giant Cell Tumor
  - term_id: DOID:314
    reported_labels:
    - Disease Ontology
    ontology_label: tenosynovial giant cell tumor
  - term_id: EFO:1000562
    reported_labels:
    - EFO
    ontology_label: obsolete_Tenosynovial Giant Cell Tumor
  obsolete_terms:
  - term_id: EFO:1000562
    ontology_label: obsolete_Tenosynovial Giant Cell Tumor
    replaced_by: http://purl.obolibrary.org/obo/MONDO:0002522
  unresolvable_prefixes:
  - ORPHA
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Tenosynovial Giant Cell Tumor
- **MONDO ID:** MONDO:0002522 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** fibrous histiocytoma of tendon sheath; giant cell neoplasm of Tenosynovium; giant cell neoplasm of tendon sheath; giant cell neoplasm of the Tenosynovium; giant cell tumor of Tenosynovium; giant cell tumor of tendon sheath; giant cell tumor of the Tenosynovium; giant cell tumour of the Tenosynovium
- **Category:** Cancer

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Tenosynovial Giant Cell Tumor** covering all of the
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


## Output

I'll research this systematically, starting with core identifiers and the molecular basis.

Excellent epidemiological data. Now the therapeutics.

**Interpretation note:** The template lists "Causal gene(s): not recorded." Tenosynovial giant cell tumour (TGCT) is a **somatic, non-Mendelian neoplasm**; its driver gene is **CSF1** (colony stimulating factor 1; HGNC:2432; NCBI Gene 1435; 1p13.3), which is recurrently rearranged — classically to **COL6A3** (2q37.3) via t(1;2)(p13;q37) — in a small subpopulation of lesional cells. There is no OMIM-style germline gene for this disease, and MONDO:0002522 carries no OMIM cross-reference. Sections that ask about inheritance, penetrance, carrier frequency, consanguinity and germline testing are therefore answered as "not applicable," with the reasons stated.

---

# Tenosynovial Giant Cell Tumour (MONDO:0002522) — Comprehensive Disease Report

*Compiled 5 December 2026. All factual statements below were retrieved during this session; sections where retrieval failed or where no data exist are explicitly flagged.*

---

## 1. Disease Information

### 1.1 Overview

Tenosynovial giant cell tumour is a rare, locally aggressive but histologically benign neoplasm arising from the synovial lining of joints, bursae and tendon sheaths. The Mondo Disease Ontology defines it as:

> "A tumor usually arising in the synovium of joints, bursa or tendon sheath. It is characterized by the presence of mononuclear cells, multinucleated osteoclast-like giant cells, hemosiderin-laden macrophages, foam cells, and an inflammatory infiltrate. According to the growth pattern, it is classified as localized or diffuse."
> — [MONDO:0002522, EBI OLS4](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0002522)

The MeSH scope note is concordant:

> "A tumor arising in the SYNOVIAL MEMBRANE; SYNOVIAL BURSA; or TENDON sheath. It is characterized by OSTEOCLAST-like GIANT CELLS; FOAM CELLS; pigmented HEMOSIDERIN-laden MACROPHAGES and inflammatory infiltrate. It is classified either as diffuse or localized tenosynovitis."
> — [MeSH D000070779](https://www.ncbi.nlm.nih.gov/mesh/?term=Giant+Cell+Tumor+of+Tendon+Sheath)

Two clinical subtypes are recognised by the WHO Classification of Soft Tissue and Bone Tumours (2013 and 2020 editions): **localized type** (historically "giant cell tumour of tendon sheath", "nodular tenosynovitis", "localized PVNS") and **diffuse type** (historically "pigmented villonodular synovitis", PVNS). A third, exceptionally rare **malignant** category exists. The Dutch nationwide study describes the subtypes thus:

> "2 types are distinguished: localized, either digits or extremity, and diffuse lesions."
> — [Mastboom et al., *Acta Orthop* 2017;88(6):688–694](https://actaorthop.org/actao/article/download/9750/13407/43214), DOI 10.1080/17453674.2017.1361126

A conceptually important framing comes from an immunology review, which places TGCT between inflammatory arthritis and sarcoma:

> "TGCT shows clinical, histological and genetic similarities with RA but affecting a single joint. However, the monoclonality of some synoviocytes, the presence of translocations and rare metastases also suggest a neoplastic disease, with some features common with sarcoma. TGCT is more probably in an intermediate situation between an inflammatory and a neoplastic process, with a main involvement of the proinflammatory cytokine CSF-1/CSF1R signaling axis."
> — Robert M, Farese H, Miossec P. *Front Immunol* 2022;13:820046. PMID **35265077**; DOI 10.3389/fimmu.2022.820046 ([PMC8899011](https://pmc.ncbi.nlm.nih.gov/articles/PMC8899011/))

### 1.2 Key identifiers

| Resource | Identifier | Source |
|---|---|---|
| Mondo | **MONDO:0002522** | [OLS4](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0002522) |
| MeSH | **D000070779** (introduced 2017); tree numbers C04.557.450.565.380.690, C05.550.870.445, C05.651.869.762 | [NCBI MeSH](https://www.ncbi.nlm.nih.gov/mesh/?term=Giant+Cell+Tumor+of+Tendon+Sheath) |
| NCI Thesaurus | **NCIT:C3402** | OLS4 xref (above) |
| UMLS | **C1318543** | OLS4 xref |
| SNOMED CT | **310605004** | OLS4 xref |
| Disease Ontology | **DOID:314** | OLS4 xref |
| EFO | **EFO:1000562** | OLS4 xref |
| MedGen | **232927** | OLS4 xref |
| NORD | **1327** | OLS4 xref |
| ICD-9-CM | **727.89** | OLS4 xref |
| ICD-O-3 | **9252/0** (localized), **9252/1** (diffuse), **9252/3** (malignant) | OLS4 xref; [WHO 2020 soft-tissue classification](https://www.pathologyoutlines.com/topic/softtissuewhoclassification.html) |
| ICD-10-CM | **M12.2** Villonodular synovitis (pigmented), with site subcodes M12.21–M12.29 | [ICD10Data M12.2](https://www.icd10data.com/ICD10CM/Codes/M00-M99/M05-M14/M12-/M12.2) |
| ICD-11 | **XH6911** (TGCT, localized), **XH52J9** (TGCT, diffuse), **XH5AQ9** (malignant TGCT), with stem codes 2F7Z / 2D4Y | [Pathology Outlines TGCT topics](https://www.pathologyoutlines.com/topic/softtissuegctlocal.html) (secondary source; the WHO ICD-11 browser was not directly retrievable in this session) |
| Orphanet | **ORPHA:66627** ("Tenosynovial giant cell tumor") | [Orphanet disease 66627](https://www.orpha.net/en/disease/detail/66627) — *the Orphanet page itself returned a bot-protection interstitial; the ORPHA number and a prevalence class of 1–5/10,000 were obtained from search-engine extraction and should be re-verified against Orphadata before ingestion* |
| OMIM | **None identified.** MONDO:0002522 carries no OMIM cross-reference, and a direct OMIM query returned HTTP 403. This is consistent with TGCT being a somatic neoplasm. |

### 1.3 Synonyms

From MeSH entry terms and MONDO synonyms: fibrous histiocytoma of tendon sheath; giant cell tumor of tendon sheath (GCTTS); tenosynovial giant cell neoplasm; tendon sheath giant cell tumor; nodular tenosynovitis; localized nodular tenosynovitis; localized giant cell tumor of the tendon sheath; localized pigmented villonodular synovitis; pigmented villonodular synovitis (PVNS, for the diffuse intra-articular form); synovitis (villo)nodularis pigmentosa (SVP); diffuse-type giant cell tumour (D-TGCT); giant cell tumour of tenosynovium. Sources: [MeSH D000070779](https://www.ncbi.nlm.nih.gov/mesh/?term=Giant+Cell+Tumor+of+Tendon+Sheath); [OLS4 MONDO](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0002522); [Mastboom 2017](https://actaorthop.org/actao/article/download/9750/13407/43214).

### 1.4 Information provenance

The content of this report derives from **aggregated disease-level resources** (ontologies, WHO classification, FDA labels) and from **published human clinical cohorts** — notably a nationwide pathology-registry study (PALGA, the Netherlands; n = 4,503 reports), an international retrospective surgical cohort (n = 966), a prospective multinational observational registry (TOPP; n = 166), and four randomised placebo-controlled phase 3 trials. No individual-patient EHR data were accessed.

---

## 2. Etiology

### 2.1 Primary causal factor — a somatic CSF1 rearrangement with a paracrine "landscape effect"

The initiating lesion is a **somatic structural rearrangement of CSF1 (1p13)**, most classically **t(1;2)(p13;q37)** fusing CSF1 to **COL6A3** (2q37). The landmark study:

> "CSF1 is fused to COL6A3 (2q35)" … the translocation is present "in a minority of the intratumoral cells, leading to CSF1 expression only in these cells" … producing a **"tumor-landscaping effect"** in which neoplastic cells overexpressing CSF1 attract non-neoplastic CSF1R-expressing cells that constitute the bulk of the mass.
> — West RB, Rubin BP, Miller MA, … van de Rijn M. "A landscape effect in tenosynovial giant-cell tumor from activation of CSF1 expression by a translocation in a minority of tumor cells." *Proc Natl Acad Sci USA* 2006;103(3):690–695. PMID **16407111**; DOI 10.1073/pnas.0507321103

Only **2–16 %** of intralesional cells carry the translocation; the remainder are recruited, non-neoplastic cells ([Robert et al., *Front Immunol* 2022, PMID 35265077](https://pmc.ncbi.nlm.nih.gov/articles/PMC8899011/)).

The fusion breakpoint architecture matters mechanistically: breakpoints fall **downstream of CSF1 exon 5**, so the CSF1R-binding amino-terminus is retained while the 3′ regulatory region is lost:

> "the breakpoints in CSF1 appeared downstream of exon 5," meaning the amino-terminal portion interacting with CSF1R was absent [in the fusion partner's contribution], making the pathogenic mechanism unclear [at the time].
> — Möller E, et al. "Molecular identification of COL6A3-CSF1 fusion transcripts in tenosynovial giant cell tumors." *Genes Chromosomes Cancer* 2008;47(1):21–25. PMID **17918257**; DOI 10.1002/gcc.20501

This was later resolved: rearrangements converge on **deletion of CSF1 exon 9**, a negative regulatory element in the 3′ region, de-repressing CSF1 expression:

> "CSF1 fusion genes consistently resulted in deletion of exon 9, a negative regulator of CSF1 expression."
> — Tsuda Y, et al. "Massively parallel sequencing of tenosynovial giant cell tumors reveals novel CSF1 fusion transcripts and novel somatic CBL mutations." *Int J Cancer* 2019;145(12):3276–3284. PMID **31107544**; DOI 10.1002/ijc.32421

### 2.2 Genetic risk factors

- **Somatic driver alterations** (not inherited risk alleles): CSF1 rearrangement is detectable by FISH in **76 %** of TGCT, while CSF1 protein expression is present in essentially all cases ([Mastboom MJL, Hoek DM, Bovée JVMG, van de Sande MAJ, Szuhai K. *Histopathology* 2019;74(2):332–340](https://onlinelibrary.wiley.com/doi/10.1111/his.13744)). Importantly, that study found **no correlation** between CSF1 expression or rearrangement and clinical subtype or local recurrence.
- **Co-occurring somatic mutations:** CBL missense mutations in **12/34 (35 %)** of TSGCT, co-occurring with CSF1 fusions in 6/18 (33 %) — i.e. not mutually exclusive (Tsuda 2019, PMID 31107544).
- **Recurrent aneuploidy:** trisomy 5 and trisomy 7, plus balanced and unbalanced translocations involving 1p11–13, 2q35–37 and 16q22–24, are the most frequent karyotypic findings ([Nilsson M, et al., *Molecular cytogenetic characterization of tenosynovial giant cell tumors*, PMID 15548367](https://pubmed.ncbi.nlm.nih.gov/15548367/), via search extraction; trisomy 7 reported in ~56 % of tumours).
- **No germline susceptibility locus, GWAS signal, or familial predisposition gene was retrieved.** Searches of the literature returned the explicit statement that *"there are no environmental, genetic, occupational, lifestyle, demographic or regional risk factors that have been conclusively shown to be involved with the development of these tumors"* ([NORD TGCT page](https://rarediseases.org/rare-diseases/tenosynovial-giant-cell-tumor/); [DoveMed/Apollo clinical summaries](https://www.apollohospitals.com/diseases-and-conditions/tenosynovial-giant-cell-tumor)). I found **no GWAS Catalog, ClinGen, PheGenI or gnomAD entries** relevant to TGCT predisposition.

### 2.3 Environmental risk factors

- **Trauma:** the association is inconsistent and unproven. Reported frequencies of antecedent trauma range from **as low as 5 % to as high as 50 %** of cases across series ([NORD](https://rarediseases.org/rare-diseases/tenosynovial-giant-cell-tumor/)). No causal relationship is established.
- **Age and sex** are the only reproducible demographic associations (see §9).
- **No toxin, radiation, pollution or occupational exposure** has been linked to TGCT. A CTD/TOXNET-specific search was not productive; I found no toxicogenomic association.

### 2.4 Protective factors

**No genetic or environmental protective factors have been described.** No gnomAD protective-variant analysis, dietary factor, or lifestyle exposure reducing TGCT risk was retrievable. This section should be recorded as "no data."

### 2.5 Gene–environment interactions

**None documented.** The cause of the initiating t(1;2) translocation is unknown; it "may occur randomly, for no apparent reason" ([NORD](https://rarediseases.org/rare-diseases/tenosynovial-giant-cell-tumor/)).

---

## 3. Phenotypes

### 3.1 Core clinical phenotype

The disease is essentially **monoarticular**. Presenting features, from the prospective TOPP registry (n = 166 diffuse-type patients, 12 European + 2 US tertiary sarcoma centres) and clinical reviews, are pain, swelling, stiffness, limited range of motion, warmth, and mechanical "locking"/"catching".

> "Patients indicated for treatment reported more impairment compared to patients indicated for watchful waiting: worst stiffness NRS 5.16/3.44, worst pain NRS 6.13/5.03, PROMIS-PF 39.48/43.85, and EQ-5D VAS 66.54/71.85."
> — Gelderblom H, et al. "The diffuse-type tenosynovial giant cell tumor (dt-TGCT) patient journey: a prospective multicenter study." *Orphanet J Rare Dis* 2021;16:1. PMID **33926503**; DOI 10.1186/s13023-021-01820-6 ([PMC8086070](https://pmc.ncbi.nlm.nih.gov/articles/PMC8086070/))

In that cohort, **93.4 %** reported at least one complaint at baseline, and the **median interval from symptom onset to diagnosis was 16.9 months**.

### 3.2 Phenotype table with suggested HPO terms

All HPO identifiers below were verified against the HPO API ([ontology.jax.org](https://ontology.jax.org/api/hp/search?q=joint%20swelling&limit=15)).

| Phenotype | Type | HPO term | Onset / severity / course | Frequency | QoL impact |
|---|---|---|---|---|---|
| Joint pain (knee, ankle, hip, hand) | Symptom | **HP:0002829** Arthralgia | Adult onset (median ~40s); variable severity; chronic-progressive in diffuse type | Worst-pain NRS 5.0–6.5 in TOPP registry; a dominant complaint | Primary driver of impairment; BPI worst-pain used as a trial endpoint (MOTION, MANEUVER) |
| Joint swelling / soft-tissue mass | Clinical sign | **HP:0001386** Joint swelling | Insidious; progressive | Very common (localized type presents as a painless nodule in digits) | Moderate; cosmetic and mechanical |
| Joint stiffness | Symptom | **HP:0001387** Joint stiffness | Chronic | Worst-stiffness NRS 3.44 (surveillance) to 5.16 (treatment-indicated) | Captured by "worst stiffness NRS," a key secondary endpoint in MOTION and MANEUVER |
| Reduced range of motion | Clinical sign | **HP:0001376** Limitation of joint mobility; knee-specific **HP:0010501** Limitation of knee mobility; ankle **HP:0010505** | Progressive in diffuse type | Common | Active ROM is a validated secondary endpoint in the phase 3 trials |
| Joint effusion | Clinical sign | **HP:6001020** Knee joint effusion; **HP:0032063** Ankle joint effusion | Episodic/fluctuating | Frequent in diffuse intra-articular disease | Moderate |
| Haemorrhagic/haemosiderotic joint fluid | Lab/imaging abnormality | **HP:0005261** Joint hemorrhage (closest available) | — | Characteristic of diffuse type ("rust-coloured" synovium) | Diagnostic rather than functional |
| Synovial proliferation/inflammation | Pathological sign | **HP:0100769** Synovitis | Chronic, progressive | Defining | — |
| Secondary osteoarthritis / osteochondral destruction | Complication | No single exact HPO term retrieved; closest ancestor **HP:0011729** Abnormality of joint mobility | Late; progressive, often irreversible | **33 %** had osteochondral destruction at first examination; **31 %** progressed during follow-up (n = 80) | Severe; drives arthroplasty |

Source for destruction frequencies:

> "Eighty surgically treated patients with intra-articular tumors (knee: 49, ankle and foot: 12, hip: 10, others: 9) were included… The 5-year local recurrence free survival rate was 71.4%. Diffuse type … (P = 0.023) and knee location (P = 0.002) were independent risk factors for local recurrence."
> — Nakayama R, et al. "Tumor location and type affect local recurrence and joint damage in tenosynovial giant cell tumor: a multi-center study." *Sci Rep* 2021;11:17384. PMID **34462509**; DOI 10.1038/s41598-021-96795-6 ([PMC8405684](https://pmc.ncbi.nlm.nih.gov/articles/PMC8405684/))

### 3.3 Behavioural and laboratory phenotypes

- **Behavioural changes:** none intrinsic to the disease. No DSM/RDoC-relevant phenotype exists. Psychosocial consequences are secondary to chronic pain and disability.
- **Laboratory abnormalities:** TGCT has **no diagnostic blood biomarker**. Laboratory abnormalities encountered clinically are predominantly **treatment-emergent** (hepatic transaminase elevation, cholesterol elevation, neutropenia, CPK elevation — see §12). Synovial fluid may be serosanguineous/brown.

### 3.4 Quality-of-life impact

The TOPP registry demonstrated major functional and socioeconomic burden: **55.9 %** of patients had visited a medical specialist ≥5 times, **56.9 %** had missed work in the preceding 24 months, and **11.6 %** "changed employment status or retired prematurely due to disease burden" (PMID 33926503). A 2025 targeted literature review concluded that TGCT "has a high economic and humanistic burden, particularly for diffuse-type TGCT patients," and that health-state utilities, QoL and physical function are all negatively affected ([Future Oncol 2025;21(18), PMID 40545745](https://pubmed.ncbi.nlm.nih.gov/40545745/), DOI 10.1080/14796694.2025.2520744). A 2025 review summarising the TOPP registry notes that health-related QoL "was lower than that of the general population and similar to that of patients with chronic illnesses or other rare diseases, such as cystic fibrosis or hemophilia" ([Curr Oncol Rep 2025, PMID 40392406](https://pmc.ncbi.nlm.nih.gov/articles/PMC12328534/)).

**Instruments in routine use:** PROMIS Physical Function (PROMIS-PF), EQ-5D (index and VAS), Brief Pain Inventory (BPI) worst pain item, worst-stiffness numeric rating scale (NRS), and active range of motion.

---

## 4. Genetic / Molecular Information

### 4.1 Causal and recurrently altered genes

| Gene | HGNC | NCBI Gene | Locus | Role in TGCT |
|---|---|---|---|---|
| **CSF1** | **HGNC:2432** ([genenames.org](https://rest.genenames.org/search/CSF1)) | **1435** | **1p13.3** | Driver; 5′ partner in fusions; 3′/exon-9 loss → overexpression |
| **COL6A3** | HGNC:2213 (not independently verified this session) | **1293** | **2q37.3** | Classical 3′ fusion partner (provides a strong constitutive promoter/stabilising 3′ end) |
| **CSF1R** | — | **1436** | **5q32** | Receptor on recruited macrophages; therapeutic target; *not* expressed by the neoplastic cells |
| **CBL** | — | **867** | **11q23.3** | Recurrent somatic missense mutations (35 %); E3 ubiquitin ligase, negative regulator of RTK signalling |

Gene annotations from [NCBI Gene esummary](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=1435,1436,1293,867&retmode=json): CSF1 encodes "a cytokine controlling macrophage production, differentiation, and function"; CSF1R encodes the receptor "mediating most if not all of the biological effects" of CSF1; CBL is "a RING finger E3 ubiquitin ligase functioning as a negative regulator of signal transduction."

### 4.2 Fusion-partner spectrum (all somatic)

| Fusion | Frequency / notes | Source |
|---|---|---|
| **CSF1::COL6A3** | Canonical; t(1;2)(p13;q37); detected in ~1/3 of cases by RT-PCR | PMID 17918257; PMID 16407111 |
| **CSF1::VCAM1, CSF1::FN1, CSF1::CDH1** | Novel fusions; CSF1 fusions overall in **13/18 (72 %)** by RNA-seq | PMID 31107544 |
| **CSF1::FN1 (×2), CSF1::CD101 (×2), CSF1::COL6A3, CSF1::PRG4, CSF1::TNC, CSF1::CDH17** | 8 CSF1-involving fusions among 41 RNA-sequenced TGCT | [Front Oncol 2022;12:1012527, PMID 36439507](https://pmc.ncbi.nlm.nih.gov/articles/PMC9691341/) |
| **Non-CSF1 fusions: HMGA2::NCOR2 (×4), FN1::PRG4, FN1::NUBP1** | 6/41 cases; HMGA2::NCOR2 cases clustered separately by expression, "suggesting distinct tumor entities" | PMID 36439507 |
| **CSF1::S100A10, CSF1::CD63, CSF1::CD96, CSF1–endogenous retroviral element** | Reported in individual case series/reports | [PMC4027927](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4027927/); [PMID 34657489](https://pubmed.ncbi.nlm.nih.gov/34657489/); [PMC10108088](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10108088/) |

Verbatim from the molecular-spectrum study:

> "RNAseq analysis showed significant higher CSF1 and CSF1-R expression than a control panel of 2642 solid tumors. RNA sequencing revealed fusion transcripts in 14 patients including 6 not involving CSF1 and some previously unreported fusions. … This study reported molecular heterogeneity in TGCT, contrasting with the clinical and pathological homogeneity and the ubiquitous high CSF1 and CSF1R expression levels."
> — *Front Oncol* 2022;12:1012527. PMID 36439507; DOI 10.3389/fonc.2022.1012527

### 4.3 Variant classification, origin and functional consequence

- **Origin: somatic.** All driver events are acquired in synovial lining cells. There is no germline component, so **ACMG/AMP germline classification (pathogenic / likely pathogenic / VUS) does not apply**; these are oncogenic structural variants best curated under somatic frameworks (COSMIC/OncoKB/ClinGen somatic). I did not retrieve TGCT-specific COSMIC or cBioPortal entries in this session.
- **Variant class:** balanced and unbalanced **translocations/structural rearrangements** (not point mutations) for CSF1; **missense** for CBL; **aneuploidy** (trisomy 5, 7).
- **Functional consequence:** **gain of function by deregulated overexpression** — the fusion removes the CSF1 3′ negative regulatory region (exon 9), producing constitutive, high-level CSF1 secretion. This is a *cis*-regulatory gain rather than an altered-protein gain. CBL mutations cause **loss of negative regulation** of receptor tyrosine kinase signalling; "mutations of CBL in TGCT have been connected with prolonged phosphorylation of JAK2, which results in increased cell proliferation," and CBL-mutant cases showed elevated JAK2 expression, nominating JAK2 inhibition as a candidate target (PMID 31107544).
- **Allele frequency in population databases:** **not applicable** — somatic structural variants are absent from gnomAD/1000 Genomes/TOPMed.

### 4.4 Modifier genes

**None established.** Notably, the strongest candidate modifier hypothesis — that CSF1 expression level or rearrangement status modifies aggressiveness — was **tested and rejected**: "No correlation between CSF1 expression or rearrangement with clinical subtype and local recurrence was detected" ([Mastboom et al., *Histopathology* 2019;74:332–340](https://onlinelibrary.wiley.com/doi/10.1111/his.13744)).

### 4.5 Epigenetic information

**No TGCT-specific DNA-methylation, histone-modification or chromatin study was retrievable.** ENCODE/Roadmap/DiseaseMeth contain no TGCT-specific dataset that I could locate. Record as "no data."

### 4.6 Chromosomal abnormalities

- **t(1;2)(p13;q37)** — CSF1–COL6A3 (defining).
- Also reported: **t(1;17)(p13;p13)** with trisomy 5 in a diffuse-type case ([*In Vivo* 2014;28(5):949](https://iv.iiarjournals.org/content/28/5/949)).
- **Trisomy 7** (~56 %) and **trisomy 5**; translocations involving 1p11–13, 2q35–37, 16q22–24 (PMID 15548367, via search extraction).
- In malignant TGCT, **unbalanced CSF1 locus rearrangement** was demonstrated in 2 of 10 cases (PMID 30206409).

---

## 5. Environmental Information

- **Environmental factors:** none established. No toxin, radiation or pollution association retrieved.
- **Lifestyle factors:** none established (no smoking, diet, alcohol or exercise association retrieved).
- **Occupational/mechanical:** repetitive joint trauma or irritation has been *proposed* as a contributor, but the reported antecedent-trauma rate varies between 5 % and 50 % across series, and no causal link exists ([NORD](https://rarediseases.org/rare-diseases/tenosynovial-giant-cell-tumor/)).
- **Infectious agents:** **not applicable.** No bacterial, viral, fungal or parasitic aetiology has been proposed. (Of note, the *differential* diagnosis includes tuberculous synovitis — [NORD](https://rarediseases.org/rare-diseases/tenosynovial-giant-cell-tumor/) — but this is a mimic, not a cause.)

---

## 6. Mechanism / Pathophysiology

### 6.1 Ordered causal chain

**Step 1.** A **somatic structural rearrangement at CSF1 (1p13.3)** — most often t(1;2)(p13;q37) joining CSF1 to COL6A3 (2q37.3), but also to FN1, CD101, PRG4, TNC, CDH17, VCAM1, CDH1, S100A10 — occurs in a **single synovial lining cell** (type B synoviocyte lineage). *Initiating event; demonstrated* (PMID 16407111; PMID 36439507).

**Step 2.** The rearrangement **deletes CSF1 exon 9 / the 3′ regulatory region**, which normally destabilises the transcript, **which results in** loss of post-transcriptional negative regulation. *Demonstrated across fusion types* (PMID 31107544: "CSF1 fusion genes consistently resulted in deletion of exon 9, a negative regulator of CSF1 expression").

**Step 3.** Loss of 3′ repression **leads to** constitutive, high-level **CSF1 (M-CSF) transcription and secretion** by the clone and its progeny — which remain a **minority (2–16 %)** of all cells in the lesion. *Demonstrated* (PMID 16407111; PMID 35265077).

**Step 4.** Secreted CSF1 **binds CSF1R (5q32)** on circulating monocytes and tissue macrophages — a paracrine signal, because **the neoplastic cells themselves do not express CSF1R**. *Demonstrated by single-cell RNA-seq*: "the neoplastic cells themselves do not express CSF1R" (van IJzendoorn DGP, et al., *Clin Cancer Res* 2022;28(22):4934–4946; PMID **36007098**; DOI 10.1158/1078-0432.CCR-22-1898).

**Step 5.** CSF1R ligation activates the **macrophage colony-stimulating factor signalling pathway** (GO:0038145), **which causes** massive chemotactic recruitment, survival and proliferation of CSF1R⁺ mononuclear phagocytes into the synovium — the **"tumour landscaping effect."** *Demonstrated in vivo*: anti-CSF1 antibody "significantly inhibits host macrophage infiltration into this tumor" in a renal-subcapsular xenograft ([Cheng H, et al., PMID **20981142**](https://pmc.ncbi.nlm.nih.gov/articles/PMC2957133/)).

**Step 6 (branch A — mass formation).** Accumulated macrophages, foam cells (lipid-laden macrophages), haemosiderin-laden macrophages and reactive stroma **produce** the bulk of the villonodular synovial mass. *Demonstrated* (MONDO/MeSH definitions; PMID 16407111).

**Step 6 (branch B — osteoclastogenesis).** Within the lesion, **CSF1 together with RANKL** drives fusion of CD14⁺ monocytes into **osteoclast-like multinucleated giant cells**, **which leads to** lacunar bone resorption. "CSF-1 and RANKL expressed at high levels, allow osteoclast-like multinucleated cell accumulation resulting in bone resorption and joint destruction" (PMID 35265077). CD14⁻ monocytes *support* osteoclast formation via RANKL and CSF-1 expression rather than differentiating themselves.

**Step 6 (branch C — inflammatory amplification).** Recruited cells secrete **TNFα, IL-6, IL-1**, which "stimulate synoviocyte hyperproliferation and aggressiveness" and induce **matrix metalloproteinases**, **leading to** cartilage degradation. *Demonstrated, with mechanistic analogy to rheumatoid synovium* (PMID 35265077). Single-cell work has resolved an **IL1B⁺CCL20⁺ macrophage** subpopulation "enriched in pathways pertinent to inflammation activation, M1 polarization, and invasion" (PMID 40126353).

**Step 7 (diffuse-type–specific branch; partly inferred).** In diffuse-type disease, a distinct tumour-cell cluster signals through **COL6A3–(ITGAV + ITGB8)** to drive differentiation of CD34⁺ fibroblasts into **MMP3⁺** or **APOE⁺ fibroblasts**; APOE⁺ fibroblasts then activate IL1B⁺CCL20⁺ macrophages via the **CXCL12/CXCR4 axis**; MMP3⁺ fibroblasts and these macrophages "participated in local aggression of D-TGCT." *Computationally inferred from ligand–receptor analysis of scRNA-seq, with marker validation* — Xie et al., *Adv Sci* 2025;12:e2415835; PMID **40126353**; DOI 10.1002/advs.202415835 ([PMC12244509](https://pmc.ncbi.nlm.nih.gov/articles/PMC12244509/)).

**Step 8.** Repeated bleeding into the lesion **deposits haemosiderin**, producing the characteristic rust-coloured, "pigmented" macroscopic appearance and the MRI blooming artefact. *Demonstrated* (MeSH scope note; imaging literature, §10).

**Step 9.** Progressive synovial mass + osteoclastic resorption + MMP-mediated cartilage loss **result in** the clinical phenotype: pain, swelling, stiffness, restricted motion, subchondral cysts/erosions and **secondary osteoarthritis**, with high local recurrence after incomplete excision. *Demonstrated* (PMID 34462509; PMID 31029509).

**Therapeutic corollary.** Because the mass is maintained by paracrine CSF1→CSF1R signalling in *bystander* cells, **blocking CSF1R collapses the lesion without killing the neoplastic clone** — explaining both the high objective response rates of CSF1R inhibitors and the recurrence seen on discontinuation (§12).

**Resistance corollary (inferred).** Since neoplastic cells lack CSF1R but express **platelet-derived growth factor receptor**, they are predicted to be intrinsically insensitive to CSF1R inhibition — a mechanism-based explanation for residual disease and a nominated alternative target (PMID 36007098).

### 6.2 Component detail against the checklist

| Category | Findings | Suggested ontology terms |
|---|---|---|
| **Molecular pathways** | CSF1/CSF1R (M-CSF) receptor tyrosine-kinase signalling; downstream PI3K-AKT/MAPK (canonical for CSF1R, not TGCT-specifically profiled in retrieved sources); RANK/RANKL osteoclastogenesis; CXCL12/CXCR4 chemotaxis; integrin αVβ8–collagen VI adhesion signalling; JAK2 (in CBL-mutant cases) | **GO:0038145** macrophage colony-stimulating factor signaling pathway; **GO:0005011** macrophage colony-stimulating factor receptor activity; Reactome **R-HSA-9680350** "Signaling by CSF1 (M-CSF) in myeloid cells" ([Reactome](https://reactome.org/ContentService/search/query?query=CSF1R&species=Homo%20sapiens&cluster=true)) |
| **Cellular processes** | Monocyte/macrophage chemotaxis and survival; macrophage fusion into osteoclast-like giant cells; synoviocyte hyperproliferation; chronic inflammation; foam-cell formation; apoptosis induction by CSF1R blockade | **GO:0002941** synoviocyte proliferation |
| **Protein dysfunction** | No misfolding or structural protein defect. The lesion is driven by **quantitative overexpression of structurally normal CSF1** (the fusion protein retains the CSF1R-binding N-terminus). CBL mutants lose E3-ligase-mediated receptor downregulation (gain-of-signalling by loss of negative regulation) | — |
| **Metabolic changes** | Not characterised. Foam cells indicate local lipid handling by macrophages, but **no metabolomic or lipidomic study of TGCT was retrieved** (HMDB/MetaboLights/LIPID MAPS searches unproductive) | — |
| **Immune involvement** | Central. Massive macrophage/monocyte infiltration; TNFα, IL-6, IL-1 production; T and B lymphocytes, mast cells, cDC2 present but minor. Not autoimmune; not immunodeficiency — a **cytokine-driven chronic inflammatory landscape** | — |
| **Tissue damage** | Osteoclastic lacunar bone resorption; MMP-mediated cartilage degradation; haemosiderin deposition; subchondral cyst/erosion formation; fibrosis after repeated surgery | — |
| **Biochemical abnormalities** | No enzyme deficiency, receptor defect or channelopathy. The defect is cytokine over-secretion | — |
| **Epigenetic changes** | **No data retrieved** | — |

### 6.3 Molecular profiling

- **Transcriptomics (bulk):** TGCT shows significantly higher CSF1 *and* CSF1R expression than a 2,642-tumour solid-tumour control panel; unsupervised clustering separates CSF1/FN1-rearranged tumours from an HMGA2::NCOR2 group (PMID 36439507).
- **Single-cell RNA-seq (study 1):** 18,788 cells from 3 TGCT and 2 giant-cell-tumour-of-bone samples; identified **two recurrent neoplastic cell populations**; nominated **GFPT2** as a marker highlighting the neoplastic cells; showed neoplastic cells lack CSF1R but express PDGFR (PMID 36007098).
- **Single-cell RNA-seq (study 2):** 123,970 cells across diffuse- and localized-type lesions; 10 major cell types — "macrophages (Mφs), proliferating macrophages (pro-Mφs), osteoclasts (OCs), type 2 conventional dendritic cells (cDC2s), mast cells (MCs), B lymphocytes (B-lyms), T lymphocytes (T-lyms), endothelial cells (ECs), fibroblasts (Fbs), and smooth-muscle cells (SMCs)"; seven macrophage subpopulations; tumour cells of fibroblastic origin confirmed by CNV inference; **ROR1** as a general tumour-cell marker and **PRKD1** marking an invasive subset; a recurrence-prediction rule ("ROR1⁺ rate >56.40 % and PRKD1⁺ rate >42.11 %") with **AUC 0.8415** (PMID 40126353).
- **Microarray + scRNA-seq integration:** 22 Seurat clusters annotated to 10 cell types; TGCT contains more osteoclasts than control synovium, with diagnostic discriminative value ([*J Orthop Surg Res* 2023;18:... DOI 10.1186/s13018-023-04279-2](https://josr-online.biomedcentral.com/articles/10.1186/s13018-023-04279-2)).
- **Very recent (2026) methodological work:** "Fusion evidence supports computational attribution of neoplastic and microenvironmental states in tenosynovial giant cell tumor" uses CSF1-fusion-bearing reads as ground-truth anchors to separate neoplastic from microenvironmental expression programmes; biological replication is limited to three patients ([ResearchGate record](https://www.researchgate.net/publication/417269372_Fusion_evidence_supports_computational_attribution_of_neoplastic_and_microenvironmental_states_in_tenosynovial_giant_cell_tumor); peer-reviewed venue/PMID not confirmed in this session — flag as preliminary).
- **Proteomics / metabolomics / lipidomics / spatial transcriptomics / CRISPR screens:** **no TGCT-specific datasets retrieved.** PRIDE, MetaboLights, DepMap and spatial-omics searches were unproductive. Record as "no data."

---

## 7. Anatomical Structures Affected

### 7.1 Organ / system level

- **Primary system:** musculoskeletal. Specifically the **synovial membrane of synovial joints** (**UBERON:0002018**), the **synovial membrane of synovial tendon sheath** (**UBERON:0011233**), the **tendon sheath** (**UBERON:0000304**), the **synovial bursa** (**UBERON:0003668**), the **synovial joint** itself (**UBERON:0002217**), the **layer of synovial tissue** (**UBERON:0007616**) and **synovial fluid** (**UBERON:0001090**). All verified via [OLS4 UBERON](https://www.ebi.ac.uk/ols4/api/search?q=synovial%20membrane&ontology=uberon&rows=10).
- **Secondary organ involvement:** adjacent **bone** (erosions, subchondral cysts, osteochondral destruction) and **articular cartilage** (secondary osteoarthritis). Extra-articular extension into adjacent soft tissue and, rarely, muscle. In malignant TGCT, **lung** and **regional lymph nodes** are the metastatic sites (PMID 30206409).
- **Not involved:** cardiovascular, respiratory (except malignant metastasis), digestive, endocrine, nervous systems.

### 7.2 Anatomical site distribution (quantitative)

From the Dutch nationwide registry (n = 1,323 clinically evaluated extremity cases + 2,815 digit cases; [Mastboom 2017](https://actaorthop.org/actao/article/download/9750/13407/43214)):

| Site | Localized-extremity TGCT | Diffuse TGCT |
|---|---|---|
| **Knee** | **46 %** | **64 %** |
| Hip | 1 % | 9 % |
| Ankle | 5 % | 10 % |
| Hand/wrist | 24 % (hand) / 12 % (wrist) | 2 % / 5 % |
| Foot | 6 % | 4 % |
| Shoulder | 1 % | 3 % |
| Elbow | 2 % | 2 % |
| Other | 3 % | 1 % |

- **Localized type overwhelmingly affects the digits**: 2,815 of 4,138 TGCT cases (68 %) in the Dutch registry were digital. "TGCT affected digits 3 and 7 times more often compared with localized-extremity and diffuse TGCT, respectively."
- **Rare sites:** temporomandibular joint (<130 cases ever documented for diffuse type; ~1.8 cases per million annually — [PMC4330020](https://pmc.ncbi.nlm.nih.gov/articles/PMC4330020/), [PMID 27888510](https://pubmed.ncbi.nlm.nih.gov/27888510)), cervical and other spinal levels ([PMC7821702](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7821702/)), retropharynx, infratemporal fossa, intramuscular.

### 7.3 Tissue and cell level

- **Tissue type:** connective tissue — specialised synovial lining (a modified mesenchymal/fibroblastic layer) and subsynovial stroma.
- **Neoplastic cell of origin:** **synoviocyte**. The malignant-TGCT study concluded that "the morphologic and immunohistochemical features of these tumors and the presence of CSF1 rearrangements support origin of malignant tenosynovial giant cell tumor from synoviocytes" (PMID 30206409). Single-cell CNV analysis places the tumour cells in the **fibroblast** compartment (PMID 40126353).
- **Suggested Cell Ontology terms** (verified via [OLS4 CL](https://www.ebi.ac.uk/ols4/api/search?q=synovial%20cell&ontology=cl&rows=10)):
  - **CL:0000214** synovial cell — neoplastic compartment
  - **CL:0002301** type B synovial cell ("a resident stromal cell located in the synovial membrane and responsible for the production of immune-related cytokines and chemokines") — closest match to the CSF1-rearranged clone
  - **CL:0002302** type A synovial cell (macrophage-like) — recruited compartment
  - Additional recruited populations (IDs not individually verified this session, flagged): macrophage, osteoclast, foam cell / haemosiderin-laden macrophage, conventional dendritic cell type 2, mast cell, T lymphocyte, B lymphocyte, endothelial cell, fibroblast, smooth muscle cell — all enumerated in PMID 40126353.

### 7.4 Subcellular level

No disease-defining subcellular compartment pathology. Relevant GO Cellular Component annotations would attach to the **plasma membrane** (CSF1R), the **extracellular region/extracellular space** (secreted CSF1, collagen VI), and **lysosomes/siderosomes** in haemosiderin-laden macrophages. I did not retrieve TGCT-specific subcellular studies; record as low-confidence/inferred.

### 7.5 Localization and lateralization

**Characteristically monoarticular and unilateral.** Multifocal and bilateral disease is rare. The lesion may be **intra-articular, extra-articular, or both** ("intra- and extra-articular" extension is explicitly documented on MRI in diffuse knee disease — [Mastboom 2017, Figure 3 legend](https://actaorthop.org/actao/article/download/9750/13407/43214)). Localized lesions are circumscribed, 0.5–4 cm, often lobulated; diffuse lesions are infiltrative with villous synovial projections.

---

## 8. Temporal Development

### 8.1 Onset

- **Typical age:** adult, young-to-middle-aged. Dutch nationwide medians: **digits 49 years (IQR 38–59), localized-extremity 45 years (IQR 34–56), diffuse 47 years (IQR 32–61)**; most new cases in the 40–49 and 50–59 decades ([Mastboom 2017](https://actaorthop.org/actao/article/download/9750/13407/43214)). TOPP registry mean age at disease onset **39 years** (PMID 33926503). Orphanet describes a peak "in the second to fourth decade of life."
- **Congenital/neonatal onset:** not reported. Paediatric disease is ultra-rare: incidence **<18 years = 1.30 per million (diffuse) and 2.86 per million (nodular)**; in an observational registry, paediatric median age at diagnosis **14.5 years (range 3–17)**, 67.2 % female, 73.0 % diffuse type, 83.6 % knee ([*Orphanet J Rare Dis* 2026, PMC12922283](https://pmc.ncbi.nlm.nih.gov/articles/PMC12922283/)).
- **Onset pattern: insidious and chronic.** Median symptom-to-diagnosis interval **16.9 months** (PMID 33926503).

### 8.2 Progression and course

- **Staging:** there is **no AJCC stage system** for TGCT (it is a benign/intermediate neoplasm). Staging is replaced by the **localized vs diffuse** dichotomy plus intra- vs extra-articular extent, and by the WHO ICD-O behaviour codes 9252/0, /1, /3.
- **Course:** chronic; locally progressive in diffuse type, indolent in localized type. The Dutch study: "Localized tumors are generally indolent, whereas diffuse tumors are locally aggressive." Secondary osteoarthritis develops over years and is irreversible.
- **Progression rate (natural history, treatment-naïve diffuse TGCT):** of 61 patients managed initially by active surveillance, **43 % remained stable, 21 % improved, 36 % worsened**; "almost two-thirds of the patients remained progression-free" ([*Eur J Surg Oncol* 2024, DOI 10.1016/j.ejso.2024.01.005](https://www.ejso.com/article/S0748-7983(24)00005-2/fulltext)).
- **Recurrence as the dominant temporal feature:** in 966 surgically treated diffuse-type patients, "recurrent disease developed in 425 (44%) of all 966 surgically treated cases"; among 445 treatment-naïve knee patients at tertiary centres, recurrence-free survival was **"62% (95% CI 59–65) at 3 years, 55% (51–58) at 5 years, and 40% (35–45) at 10 years"** — Mastboom MJL, et al., *Lancet Oncol* 2019;20(6):877–886; PMID **31029509**; DOI 10.1016/S1470-2045(19)30100-7.
- **Duration:** chronic, often lifelong in diffuse type; localized disease is usually cured by complete marginal excision.

### 8.3 Patterns

- **Spontaneous remission:** uncommon but documented — 21 % improved under active surveillance (EJSO 2024).
- **Treatment-induced remission:** high rates with CSF1R inhibition (see §12), but **responses depend on continued therapy**. In a phase 4 pexidartinib study, among 11 patients who discontinued, **54.5 % (6/11) developed progressive disease** during the treatment-free interval (median PFS 22.8 months), and 3 successfully restarted with stabilisation within 6 months ([Curr Oncol Rep 2025, PMID 40392406](https://pmc.ncbi.nlm.nih.gov/articles/PMC12328534/)).
- **Critical intervention window:** complete excision of localized disease at first presentation (reoperation-free survival 90 % at 2 y and 83 % at 5 y) versus diffuse disease (77 % and 49 %) ([Mastboom 2017](https://actaorthop.org/actao/article/download/9750/13407/43214)). Intervening before osteochondral destruction is established matters: progression of destruction was significantly associated with local recurrence (P = 0.040) and with destruction already present at initial examination (P = 0.029) (PMID 34462509).

---

## 9. Inheritance and Population

### 9.1 Epidemiology (primary source: Dutch nationwide PALGA registry, 2009–2013)

> "2,815 (68%) digits, 933 (23%) localized-extremity and 390 (9%) diffuse-type TGCT were identified. Dutch IR in digits, localized-extremity, and diffuse-type TGCT was 34, 11 and 5 per million person-years, respectively. … This first nationwide study and detailed analyses of IRs in TGCT estimated a worldwide IR in TGCT in digits, localized-extremity and diffuse TGCT of 29, 10, and 4 per million person-years, respectively. Recurrence rate in diffuse type is 2.6 times higher, compared to localized extremity. TGCT is still considered a rare disease; however, it is more common than previously understood."
> — [Mastboom MJL, et al. *Acta Orthop* 2017;88(6):688–694](https://actaorthop.org/actao/article/download/9750/13407/43214); DOI 10.1080/17453674.2017.1361126

| Metric | Value |
|---|---|
| Incidence, digits (NL) | **34 per million person-years** (95 % CI 33–35) = 3.4/100,000/yr |
| Incidence, localized-extremity (NL) | **11 per million person-years** (CI 11–12) |
| Incidence, diffuse (NL) | **5 per million person-years** (CI 4–5) |
| WHO-standardised worldwide IR | **29 / 10 / 4 per million person-years** (digits / localized-extremity / diffuse) |
| Pre-2017 estimate (single US county, 1980) | 9 (localized incl. digits) and 2 (diffuse) per million person-years — i.e. the 2017 study found a **5-fold higher** IR for localized and **2.6-fold higher** for diffuse |
| Absolute burden (NL, 2015) | 571 new digit cases, 189 localized-extremity, 79 diffuse |

**Prevalence:** the Dutch authors explicitly declined to estimate prevalence ("It seemed unfair to estimate TGCT prevalence rates … this assumes TGCT not to resolve and not to be cured"). A prevalence of **44 per 100,000 (localized) and 11 per 100,000 (diffuse)** is cited by [NORD](https://rarediseases.org/rare-diseases/tenosynovial-giant-cell-tumor/); Orphanet classes ORPHA:66627 at 1–5 per 10,000. **These prevalence figures should be treated as lower-confidence secondary estimates.**

**Malignant TGCT:** no incidence estimate exists; it is described as "extremely rare," with the largest single series comprising 10 cases (PMID 30206409).

### 9.2 Inheritance — not applicable

TGCT is a **sporadic somatic neoplasm**. Accordingly:

| Template field | Status |
|---|---|
| Inheritance pattern | **Not applicable** (somatic; no Mendelian transmission) |
| Penetrance | Not applicable |
| Expressivity | Not applicable |
| Genetic anticipation | Not applicable |
| Germline mosaicism | Not applicable; no reports retrieved |
| Founder effects | None; no population-specific variants |
| Consanguinity | No role |
| Carrier frequency | Not applicable |

No familial clustering, no germline predisposition syndrome, and no population genetics data for TGCT were retrievable.

### 9.3 Population demographics

- **Sex ratio:** approximately **1 male : 1.5 female** across all three TGCT groups in the Dutch nationwide study. Female IRs were slightly higher than male: digits 40 vs 27, localized-extremity 13 vs 9, diffuse 6 vs 4 per million person-years. "All 3 groups showed a female predilection." Age-standardised rates have also been reported as 0.76/100,000 (men) and 0.50/100,000 (women) in a related analysis — note the discrepancy in direction between these two framings; the within-study Dutch table is the more reliable figure. Earlier literature described "an equal sex distribution."
- **Age distribution:** majority of new cases in the **40–49 and 50–59** decades; very few cases under 20 (0–9 years: 13 digit cases, 6 localized-extremity, 2 diffuse over 5 years nationwide) ([Mastboom 2017 Table](https://actaorthop.org/actao/article/download/9750/13407/43214)).
- **Ethnic/geographic variation:** **none established.** The only nationwide incidence data are Dutch; the authors standardised to the WHO world population to produce global estimates. No endemic areas, no regional variant distribution.

---

## 10. Diagnostics

### 10.1 Imaging

**MRI is the reference modality.** NORD states MRI is "the preferred technique for the detection and characterization of TGCT."

- **Typical appearance:** low-to-intermediate signal on T1- and T2-weighted sequences; **"blooming artifact"** (magnetic susceptibility) on gradient-recalled echo (GRE/T2*) sequences due to haemosiderin.
- **Diagnostic performance caveat:** blooming is **not** universal — present in **86 % of diffuse** but only **27 % of nodular/localized** disease, with **40 % interobserver variability** in assessing blooming ([*Skeletal Radiol* 2021, DOI 10.1007/s00256-020-03694-4, "Limited usefulness of classic MR findings in the diagnosis of tenosynovial giant cell tumor"](https://link.springer.com/article/10.1007/s00256-020-03694-4)).
- Contrast-enhanced MRI defines intra- vs extra-articular extent and is used for **treatment-response assessment** (RECIST v1.1 and the TGCT-specific **tumour volume score, TVS**).
- Plain radiographs may show soft-tissue density, periarticular erosions and preserved joint space early; they are insensitive.
- Suggested RadLex/imaging annotation: MRI knee with and without contrast; GRE/T2* sequence; "blooming artefact."

### 10.2 Histopathology and immunohistochemistry (diagnostic gold standard)

**Microscopic features:** a mixed population of small histiocytoid mononuclear cells, larger epithelioid mononuclear cells (the neoplastic population), osteoclast-like multinucleated giant cells, foam cells, haemosiderin-laden macrophages and inflammatory infiltrate, within a collagenous/hyalinised stroma (localized type) or villous/multinodular synovium (diffuse type).

**Immunohistochemistry:**

| Marker | Pattern |
|---|---|
| **Clusterin** | Positive in the large mononuclear (neoplastic) cells; "a highly sensitive marker for tenosynovial giant cell tumors, which has diagnostic utility in challenging cases" |
| **D2-40 (podoplanin)** | Positive in large mononuclear cells |
| **Desmin** | Focal; "highlights the dendritic processes of the larger epithelioid cells"; reported positive in 45–80 % of cases |
| **CD68, CD163** | Strong, diffuse in the small histiocytoid cells and giant cells (recruited macrophage compartment) |
| **TRAP, calcitonin receptor** | Positive in osteoclast-like giant cells (PMID 35265077) |
| **RANKL** | Positive in large mononuclear cells in 8/10 malignant TGCT (PMID 30206409) |

Sources: [Pathology Outlines TGCT](https://www.pathologyoutlines.com/topic/softtissuegctlocal.html); [Modern Pathology 2019 malignant TGCT](https://www.modernpathology.org/article/S0893-3952(22)00132-6/fulltext).

**Diagnostic pitfalls:** TGCT lacking giant cells ([Ann Clin Lab Sci 2014;44:222](https://www.annclinlabsci.org/content/44/2/222.long)), hyalinised variants ([*Pathology* 2023](https://www.pathologyjournal.rcpa.edu.au/article/S0031-3025(23)00088-0/fulltext)), myxoid change, chondroid TGCT (TMJ), and infarcted TGCT ([PMID 42925967](https://pubmed.ncbi.nlm.nih.gov/42925967/)).

### 10.3 Molecular diagnostics

**CSF1 immunohistochemistry:**

> "CSF1 IHC effectively differentiates TSGCTs from histologically mimicking GCRTs and GCRT-like lesions." 50 of 65 TSGCT cases (77 %) showed CSF1 positivity — 35/44 localized (79.5 %), 15/20 diffuse (75 %) — while **non-TSGCT cases were uniformly negative**; FISH confirmed CSF1 rearrangement in 6/7 CSF1-positive cases.
> — *Diagn Pathol* 2022;17:86. PMID **36320082**; DOI 10.1186/s13000-022-01266-9 ([PMC9623913](https://pmc.ncbi.nlm.nih.gov/articles/PMC9623913/))

Derived performance: **sensitivity ~77 %, specificity ~100 %** against giant-cell-rich mimics.

**CSF1 break-apart FISH:** detects rearrangement in ~76 % of cases using a split-signal cut-off of **>2 %** of nuclei; quantification of CSF1-expressing cells is uninformative "due to the extensive intratumour heterogeneity" ([Mastboom et al., *Histopathology* 2019](https://onlinelibrary.wiley.com/doi/10.1111/his.13744)).

**RNA sequencing / targeted fusion panels:** detect the full fusion spectrum, including non-CSF1 fusions (HMGA2::NCOR2, FN1::PRG4, FN1::NUBP1) that FISH would miss (PMID 36439507). RNA-seq is the most sensitive single assay for CSF1 fusions (72 % detection; PMID 31107544).

### 10.4 Genetic testing — applicability

| Modality | Utility in TGCT |
|---|---|
| **Germline WGS / WES** | **No role.** No germline predisposition gene. |
| **Gene panels (germline)** | **No role.** |
| **Single-gene germline testing** | **No role.** |
| **Chromosomal microarray / karyotyping (constitutional)** | **No role.** |
| **Repeat expansion testing, mtDNA testing** | **Not applicable.** |
| **Tumour FISH (CSF1 break-apart)** | **Useful**, confirmatory in ambiguous cases |
| **Tumour RNA-seq / fusion panel** | **Most informative** molecular assay; detects CSF1 and non-CSF1 fusions |
| **Tumour karyotyping / CGH** | Research use; detects trisomy 5/7 and the t(1;2) |
| **Liquid biopsy** | **No data**; no validated circulating assay retrieved |

### 10.5 Laboratory tests and biomarkers

- **No diagnostic serum or urine biomarker exists.** No LOINC-coded TGCT-specific test was identified.
- **Monitoring laboratory tests are treatment-driven:** for pexidartinib, "Monitor liver tests prior to initiation of TURALIO and at specified intervals during treatment" ([TURALIO label, rev. 1/2025](https://www.accessdata.fda.gov/drugsatfda_docs/label/2025/211810s013lbl.pdf)). For vimseltinib, "Monitor liver tests, including AST, ALT, total bilirubin, direct bilirubin, ALP and gamma-glutamyl transferase (GGT), prior to initiation of ROMVIMZA, twice a month for the first two months and once every 3 months for the first year" ([ROMVIMZA label, DailyMed](https://dailymed.nlm.nih.gov/dailymed/fda/fdaDrugXsl.cfm?setid=f73c7a62-9601-4df0-810f-100f515d79ea&type=display)).
- **Prognostic/predictive molecular biomarkers (investigational):** ROR1 and PRKD1 immunopositivity rates for recurrence prediction (AUC 0.8415; PMID 40126353); GFPT2 as a neoplastic-cell marker (PMID 36007098).

### 10.6 Functional tests and electrophysiology

Not diagnostic. **Active and passive range of motion** goniometry is used as a standardised functional endpoint in phase 3 trials (a key secondary endpoint in ENLIVEN, MOTION and TANGENT). EEG/EMG/ECG/nerve conduction have no role.

### 10.7 Clinical criteria and differential diagnosis

There are no DSM/ICD-style operational criteria; diagnosis rests on **MRI + histopathology**, ideally reviewed in a sarcoma multidisciplinary team. An international modified Delphi consensus (Birmingham Orthopaedic Oncology Meeting, Cape Town, January 2026; 314 delegates from 59 countries; 21 statements, of which 2 reached unanimous and 18 strong consensus) is the most recent formal guidance ([*Bone Joint J* 2026;108-B(8):1045–1051, PMID 42261942](https://boneandjoint.org.uk/article/10.1302/0301-620X.108B.BJJ-2026-0394)). An earlier European consensus paper remains widely cited ([*Cancer Treat Rev* 2022, S0305-7372(22)00160-8](https://www.cancertreatmentreviews.com/article/S0305-7372(22)00160-8/fulltext) — full text returned HTTP 403 in this session).

**Differential diagnosis** (per [NORD](https://rarediseases.org/rare-diseases/tenosynovial-giant-cell-tumor/) and the CSF1-IHC study):
- Synovial haemangioma; synovial chondromatosis; meniscal tear; ganglion cyst
- Tuberculous synovitis; amyloid arthropathy (also hypointense synovium on T2 — distinguished by absent blooming); haemophilic arthropathy
- Rheumatoid arthritis (polyarticular, systemic, autoantibody-positive — TGCT is monoarticular with CD68⁺ macrophage predominance rather than CD4⁺ memory-T-cell predominance; PMID 35265077)
- Giant-cell-rich tumours of bone and soft tissue (giant cell tumour of bone, giant cell tumour of soft tissue, non-ossifying fibroma) — distinguished by **CSF1 IHC/FISH negativity**
- Deep benign fibrous histiocytoma; plexiform fibrohistiocytic tumour (same WHO "so-called fibrohistiocytic" family)
- **Malignant TGCT vs synovial sarcoma** — the malignant-TGCT series was deliberately titled "The True 'Synovial Sarcoma?'" to emphasise this distinction

### 10.8 Screening

**No screening programme exists or is indicated.** There is no newborn screening, carrier screening, or cascade screening role, because the disease is sporadic and somatic. Population cancer screening does not apply.

---

## 11. Outcome / Prognosis

### 11.1 Survival and mortality — benign TGCT

**Disease-specific mortality is essentially zero** for conventional (benign) TGCT. In the Dutch nationwide cohort, 8 of 1,323 patients died during the study window and were censored at death; none of the deaths were attributed to TGCT ([Mastboom 2017](https://actaorthop.org/actao/article/download/9750/13407/43214)). No 5-year or 10-year disease-specific survival rate is meaningful; **life expectancy is not reduced**. SEER does not track benign TGCT.

### 11.2 Survival and mortality — malignant TGCT

Malignant TGCT is a true sarcoma with poor outcome:

- In the 10-case series: mean age 52 years (range 26–72), 7 male / 3 female; "mitotic activity ranged from 2 to 34 mitoses per 10 HPF (mean 18/10 HPF)"; of 9 patients with follow-up, **3 died of disease, 3 developed metastases (lung, lymph nodes), 3 were disease-free**. They are "highly aggressive sarcomas with significant potential for locally destructive growth, distant metastases, and death from disease." — *Mod Pathol* 2019;32(2):242–251; PMID **30206409**; DOI 10.1038/s41379-018-0129-0
- In a 6-case series with targeted therapy, **all six patients died**, median survival **21.5 months** from diagnosis of malignant TSGCT ([*BMC Cancer* 2018;18:1296, PMID 30594158](https://pmc.ncbi.nlm.nih.gov/articles/PMC6311045/)). Reported mortality across the literature is **33–50 %**.

### 11.3 Morbidity and function

- **Recurrence** is the principal morbidity: 44 % overall in a 966-patient international surgical cohort; reoperation rate 9 % (localized-extremity) vs 23 % (diffuse) in the Dutch registry — "Recurrence rate in diffuse type is 2.6 times higher, compared to localized extremity."
- **Surgical complications:** 12 % of cases in the international cohort (PMID 31029509).
- **Joint destruction:** osteochondral destruction present in 33 % at first examination (90 % of hip cases, 18 % of knee cases) and progressing in 31 % (PMID 34462509).
- **Disability and work:** 56.9 % missed work; 11.6 % changed employment or retired prematurely (PMID 33926503).
- **QoL instruments:** PROMIS-PF (39.48 treated vs 43.85 surveillance, vs US general-population mean 50), EQ-5D VAS (66.54 vs 71.85), BPI worst pain, worst-stiffness NRS (PMID 33926503).

### 11.4 Complications

Secondary osteoarthritis; subchondral cysts and bone erosion; joint instability; need for arthroplasty (and subsequent revision — "recurrence is low after joint replacement but arthroplasties frequently require revision," [Curr Oncol Rep 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12328534/)); chronic pain; fibrosis and stiffness after repeated surgery; rarely, malignant transformation (primary malignant TGCT = benign TGCT coexisting with sarcoma; secondary = dedifferentiation of previously benign TGCT).

### 11.5 Prognostic factors

| Factor | Effect | Evidence |
|---|---|---|
| **Diffuse subtype** | ↑ local recurrence (P = 0.023); ↑ initial osteochondral destruction (P = 0.009); 2.6× higher recurrence vs localized-extremity | PMID 34462509; Mastboom 2017 |
| **Knee location** | ↑ local recurrence (P = 0.002); 5-yr LRFS 57.1 % (knee) vs 92.8 % (other joints) | PMID 34462509 |
| **Arthroscopic (vs open) synovectomy for diffuse disease** | ↑ recurrence: 58 % arthroscopic vs 36 % open vs 50 % combined in one series; a combined open/arthroscopic approach gave 9 % vs 62 % (arthroscopic) vs 64 % (open) in another | [van der Heijden et al., via systematic-review literature](https://esskajournals.onlinelibrary.wiley.com/doi/10.1002/jeo2.70169) |
| **Incomplete excision / positive margins** | ↑ recurrence | Consensus literature |
| **Osteochondral destruction at presentation** | ↑ progression of destruction (P = 0.029) | PMID 34462509 |
| **CSF1 expression level or rearrangement status** | **No prognostic value** | Mastboom *Histopathology* 2019 |
| **ROR1⁺ >56.40 % and PRKD1⁺ >42.11 %** | Predicts recurrence, AUC 0.8415 (investigational) | PMID 40126353 |

### 11.6 Recovery potential

Localized TGCT is usually **cured** by complete marginal excision (reoperation-free survival 90 % at 2 y, 83 % at 5 y). Diffuse TGCT is frequently **not curable by surgery** (reoperation-free survival 77 % at 2 y, 49 % at 5 y; 40 % 10-year RFS in the international cohort). CSF1R inhibitors produce durable radiological and functional responses but are **disease-controlling rather than curative**, with progression in >half of patients after discontinuation.

---

## 12. Treatment

### 12.1 Surgery — the primary modality

- **Localized TGCT:** complete marginal excision; generally curative. Systematic-review recurrence ~15 % for digital lesions (mean follow-up 37–79 months) and ~6 % arthroscopic / 4 % open for localized lesions around large joints ([Mastboom 2017 discussion](https://actaorthop.org/actao/article/download/9750/13407/43214)).
- **Diffuse TGCT:** extensive (often staged anterior + posterior) synovectomy when macroscopically complete resection is achievable without major morbidity. Average recurrence 40 % after arthroscopy and 14 % after open resection in earlier reviews; 20–50 % in recent summaries.
- **Initial treatment distribution (Dutch nationwide):** open resection in **65 % (localized)** and **49 % (diffuse)**; arthroscopic resection ~22 % and ~25 %; (tumour) prosthesis ~11 % and ~20 %; wait-and-see a small minority.
- **Arthroplasty** for end-stage joint destruction: low recurrence but high revision burden.
- **NCIT/ontology terms:** synovectomy — **MAXO:0001078**, MeSH **D000074402** ("Surgical removal of the SYNOVIAL MEMBRANE"), SNOMED **179394007** (arthroscopic synovectomy knee joint), **179709006** (total synovectomy of joint), **265204005** (partial synovectomy of joint) ([OLS4](https://www.ebi.ac.uk/ols4/api/search?q=synovectomy&rows=12)).

### 12.2 Active surveillance

Now an accepted first strategy for asymptomatic or mildly symptomatic treatment-naïve diffuse TGCT: 43 % stable, 21 % improved, 36 % worsened over a median ~28 months ([EJSO 2024](https://www.ejso.com/article/S0748-7983(24)00005-2/fulltext)). In the TOPP registry, watchful waiting was the baseline strategy in **48.8 %** of patients at tertiary centres (PMID 33926503).

### 12.3 Approved systemic therapy — CSF1R inhibitors

Three CSF1R inhibitors are now FDA-approved, all for the same clinical niche.

#### (a) Pexidartinib (TURALIO) — first-in-class, approved 2 August 2019

- **Mechanism (label §12.1, verbatim):** "Pexidartinib is a small molecule tyrosine kinase inhibitor that targets colony stimulating factor 1 receptor (CSF1R), KIT proto-oncogene receptor tyrosine kinase (KIT), and FMS-like tyrosine kinase 3 (FLT3) harboring an internal tandem duplication (ITD) mutation. Overexpression of the CSF1R ligand promotes cell proliferation and accumulation in the synovium." ([TURALIO label rev. 1/2025](https://www.accessdata.fda.gov/drugsatfda_docs/label/2025/211810s013lbl.pdf))
- **Indication (verbatim):** "TURALIO is a kinase inhibitor indicated for the treatment of adult patients with symptomatic tenosynovial giant cell tumor (TGCT) associated with severe morbidity or functional limitations and not amenable to improvement with surgery."
- **Dose:** "250 mg orally twice daily with a low-fat meal (approximately 11 to 14 grams of total fat)." Capsules 125 mg.
- **BOXED WARNING: HEPATOTOXICITY (verbatim):** "TURALIO can cause serious and potentially fatal liver injury, including vanishing bile duct syndrome. Monitor liver tests prior to initiation of TURALIO and at specified intervals during treatment. Withhold and dose reduce or permanently discontinue TURALIO based on severity of hepatotoxicity. Monitoring and prompt cessation of TURALIO may not eliminate the risk of serious and potentially fatal liver injury. TURALIO is available only through a restricted program called the TURALIO Risk Evaluation and Mitigation Strategy (REMS) Program."
- **Common adverse reactions (>20 %):** increased lactate dehydrogenase, increased AST, hair colour changes, fatigue, increased ALT, decreased neutrophils, increased cholesterol, decreased lymphocytes, eye oedema, decreased haemoglobin, rash, dysgeusia, decreased phosphate.
- **Pivotal trial (ENLIVEN, NCT02371369):** "The proportion of patients who achieved overall response was higher for pexidartinib than placebo at week 25 by RECIST (24 [39%] of 61 vs none of 59; p<0·0001)." — Tap WD, Gelderblom H, Palmerini E, et al. *Lancet* 2019;394(10197):478–487. PMID **31229240**; DOI 10.1016/S0140-6736(19)30764-0
- **Final long-term ENLIVEN results (verbatim):** "Overall, 91 patients received pexidartinib. With a median follow-up of 31.2 (range: 2-66) months, ORR was 60.4% and 68.1% by RECIST and TVS, respectively. Median DOR by RECIST was not reached (range: 0.03-63.4 months). … The most common grade 3/4 treatment-emergent adverse events were aspartate aminotransferase (AST) increase (9%), alanine aminotransferase (ALT) increase (10%), and hypertension (8%). Twenty-eight (31%) patients had AST or ALT ≥3 times the upper limit of normal (ULN); 17 (19%) patients had AST or ALT ≥5 times the ULN. No new safety signals were observed." — *The Oncologist* 2025;30(7):oyae345; DOI 10.1093/oncolo/oyae345 ([Oxford Academic](https://academic.oup.com/oncolo/article/30/7/oyae345/8186020))
- **Pain:** the primary pain endpoint was not met; an exploratory analysis showed modest benefit (≥50 % decrease, P = 0.02) ([*Clin Orthop Relat Res* 2022, PMC9750631](https://pmc.ncbi.nlm.nih.gov/articles/PMC9750631/)).
- **Real-world safety (tREMS programme, 451 patients):** 21 (4.7 %) met hepatic adverse-event criteria; median time on treatment 6 months; 78.3 % reported improvement in joint symptoms ([Curr Oncol Rep 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12328534/)).
- **NCIT terms:** **NCIT:C88303** Pexidartinib; **NCIT:C170314** Pexidartinib Hydrochloride; **NCIT:C188906** Pexidartinib Regimen ([OLS4 NCIT](https://www.ebi.ac.uk/ols4/api/search?q=pexidartinib&ontology=ncit&rows=10)).

#### (b) Vimseltinib (ROMVIMZA) — approved 14 February 2025

- **Mechanism (label, verbatim):** "Vimseltinib is a kinase inhibitor that inhibits colony-stimulating factor 1 receptor (CSF1R)." It is a **switch-control, highly selective** CSF1R inhibitor (no KIT/FLT3 activity), which is the basis for its differentiated hepatic profile.
- **Indication (verbatim):** "ROMVIMZA is indicated for treatment of adult patients with symptomatic tenosynovial giant cell tumor (TGCT) for which surgical resection will potentially cause worsening functional limitation or severe morbidity." ([DailyMed](https://dailymed.nlm.nih.gov/dailymed/fda/fdaDrugXsl.cfm?setid=f73c7a62-9601-4df0-810f-100f515d79ea&type=display))
- **Dose:** "30 mg orally taken twice weekly, with a minimum of 72 hours between doses," with or without food. Capsules 14 / 20 / 30 mg.
- **No boxed warning.** Liver monitoring is still required (AST, ALT, total and direct bilirubin, ALP, GGT at baseline, twice monthly for 2 months, then every 3 months for the first year).
- **Pivotal trial (MOTION, NCT05059262):** 123 patients randomised 2:1 (83 vimseltinib / 40 placebo), 35 sites in 13 countries. Primary endpoint ORR by independent radiological review, RECIST v1.1, week 25: **"40% versus 0%, difference, 40%; 95% confidence interval, 29% to 51%; p<0·0001."** All six key secondary endpoints favoured vimseltinib. "Most adverse events were mild-to-moderate grade 1-2, with no cholestatic hepatotoxicity observed." — *Lancet* 2024;403(10445):2709–2719. PMID **38843860**; DOI 10.1016/S0140-6736(24)00885-7 ([PMC11740396](https://pmc.ncbi.nlm.nih.gov/articles/PMC11740396/))
- **FDA efficacy summary:** median DOR not reached; **85 % of responders maintained response ≥6 months, 58 % ≥9 months**; significant improvements in active range of motion, patient-reported physical functioning and pain ([FDA approval notice, 14 Feb 2025](https://www.fda.gov/drugs/cancer-approvals/fda-approves-vimseltinib-symptomatic-tenosynovial-giant-cell-tumor)).
- **Adverse reactions (label, ≥20 %):** increased AST **92 %**, periorbital oedema **60 %**, fatigue **59 %**, rash **47 %**, increased cholesterol **43 %**, peripheral oedema **33 %**, face oedema **31 %**, decreased neutrophils **31 %**, decreased leukocytes **29 %**. Trial-reported grade 3/4: blood CPK increase 10 %, hypertension 5 %. Dose reductions 42 %, interruptions 53 %, 11 % discontinued by week 25.
- **Drug interactions:** avoid concurrent P-glycoprotein, BCRP and OCT2 substrates; if a P-gp substrate is necessary, "administer ROMVIMZA at least 4 hours before taking the P-gp substrate."
- **Long-term:** 2-year MOTION results show continued "robust and durable antitumour efficacy with a well-tolerated safety profile" ([ESMO 2025 abstract 2694P, *Ann Oncol*](https://www.annalsofoncology.org/article/S0923-7534(25)04225-5/fulltext); [*The Oncologist* 2026;31(11):oyag421](https://academic.oup.com/oncolo/article/31/11/oyag421/8943956)).
- **NCIT terms:** **NCIT:C175876** Vimseltinib; **NCIT:C214454** Vimseltinib Regimen.

#### (c) Pimicotinib (PIMJETMI, ABSK021) — approved in China 22 December 2025; FDA-approved 10 November 2026

- **Mechanism:** "a highly selective, potent, colony-stimulating factor-1 receptor inhibitor."
- **Pivotal trial (MANEUVER, NCT05804045):** international, randomised, placebo-controlled phase 3; 94 patients enrolled April 2023 – March 2024, randomised 2:1 to pimicotinib 50 mg once daily or placebo. **"ORR at week 25 was 54% (34 of 63) in the pimicotinib group and 3% (one of 31) in the placebo group."** "Pimicotinib showed robust antitumour activity with clinically meaningful improvements." — Xu H, Niu X, Ravi V, … Gelderblom H. *Lancet* 2026;407(10533):1072–1083. PMID **41796601**; DOI 10.1016/S0140-6736(25)02602-9
- **Supporting detail:** 58/63 (92.1 %) had tumour shrinkage; 1 complete response; TVS ≥50 % volume reduction in 61.9 % vs 3.2 %; low dose-reduction (5/63, 8 %) and discontinuation (1/63, 2 %) rates; "no evidence of cholestatic hepatotoxicity or drug-induced liver injury" ([EMD Serono release, 28 May 2025](https://www.emdserono.com/us-en/company/news/press-releases/phase-3-maneuver-pt-1-pimicotinib-data-28-05-2025.html)).
- **Longer follow-up:** at median 22.9 months, BIRC-assessed RECIST ORR **76.2 % (95 % CI 63.8–86.0)** among patients initially randomised to pimicotinib ([CTOS 2025 / OncLive](https://www.onclive.com/view/long-term-maneuver-trial-data-spotlight-durable-responses-with-pimicotinib-in-tgct)).
- **FDA approval (10 November 2026):** "for adults with symptomatic tenosynovial giant cell tumor (TGCT) for which surgical resection may cause worsening functional limitation or severe morbidity." ORR **56 % (95 % CI 42–68) vs 3.2 % (0.1–17)**; median DOR not reached; 32 responders (91 %) with DOR ≥6 months and 27 (77 %) ≥12 months. **Recommended dosage 50 mg orally once daily** with or without food. Most common adverse reactions (>20 %): pruritus, rash, face oedema, periorbital oedema, fatigue, nausea, headache, peripheral oedema. Fast track and breakthrough therapy designations granted. ([FDA approval page](https://www.fda.gov/drugs/cancer-approvals/fda-approves-pimicotinib-symptomatic-tenosynovial-giant-cell-tumor))
- **China:** first global approval, NMPA, 22 December 2025, following priority review and breakthrough therapy designation; first Chemical Drug Class 1 approved in China for TGCT ([EMD Group](https://www.emdgroup.com/en/news/pimicotinib-china-approval-22-12-2025.html); [OncLive](https://www.onclive.com/view/china-s-nmpa-approves-pimicotinib-for-symptomatic-tenosynovial-giant-cell-tumor)).
- **NCIT term:** not retrieved in this session (the OLS4 NCIT query returned no match for "pimicotinib"); flag for curation.

### 12.4 Immunotherapeutic / antibody approaches

- **Emactuzumab (RG7155)** — anti-CSF1R monoclonal antibody. Phase 1 (n = 28): **ORR 86 %** by RECIST including 2 complete responses at median 12 months; long-term phase 1 follow-up (n = 63): **ORR 71 %**, with 70 % and 64 % still in response at 1 and 2 years; significant QoL improvement on EQ-5D-3L. **Phase 3 TANGENT (NCT05417789)** met its primary endpoint: at month 6, **ORR 30 % (n = 27) vs 2 % (n = 1)** with placebo (difference 28 %; 95 % CI 16–39; P <.001); TVS ORR **54 % vs 7 %** (difference 48 %; 95 % CI 34–59; P <.001); serious AEs in 15 %, no fatal AEs. Notably, TANGENT used a **fixed 8-week treatment course** rather than continuous therapy. ([SynOx topline release, BioSpace](https://www.biospace.com/press-releases/synox-therapeutics-announces-positive-topline-results-from-the-phase-3-tangent-study-supporting-emactuzumab-as-a-differentiated-next-generation-treatment-for-patients-with-tenosynovial-giant-cell-tumor-tgct); [OncLive](https://www.onclive.com/view/emactuzumab-improves-orr-functional-outcomes-in-tenosynovial-giant-cell-tumor); [TANGENT design paper, PMC13436830](https://pmc.ncbi.nlm.nih.gov/articles/PMC13436830/))
- **Cabiralizumab** (anti-CSF1R mAb), phase 1/2, NCT02471716.
- **Lacnotuzumab** (anti-CSF1 mAb), phase 2, NCT01643850.
- **AMB-05X** (anti-CSF1R mAb, **intra-articular** administration) — phase 2 open-label, knee TGCT, 6 injections q2w over 12 weeks (NCT04731675, NCT04938180). Interim data: objective response **36 % by RECIST v1.1, 45 % by modified RECIST**; no serious adverse events; FDA **fast track designation** ([OncLive](https://www.onclive.com/view/fda-grants-fast-track-designation-to-amb-05x-in-tenosynovial-giant-cell-tumors); [ASCO 2023 TPS11585](https://ascopubs.org/doi/abs/10.1200/JCO.2023.41.16_suppl.TPS11585)). Intra-articular delivery is a strategy to avoid systemic CSF1R blockade toxicity.

### 12.5 Off-label small molecules

- **Imatinib mesylate:** retrospective series of 58 patients with locally advanced/recurrent disease — **ORR 31 %** by RECIST at median 52 months' follow-up; 59 % discontinued within 1 year. AEs: oedema/fluid retention 48 %, fatigue 50 %, nausea 34 %, rash 12 % ([*Sci Rep* 2019, DOI 10.1038/s41598-019-51211-y](https://www.nature.com/articles/s41598-019-51211-y); summarised in [Curr Oncol Rep 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12328534/)).
- **Nilotinib:** phase 2 (n = 56) — **93 % progression-free at 12 weeks but ORR only 6 %** (all partial) at 1 year; at median 102 months, ORR remained 6 % and 52 % had progressed (NCT01207492).
- **HMPL-653** (small-molecule CSF1R inhibitor), phase 1, NCT05277454.
- **Zaltoprofen** (NSAID / PPARγ activator), phase 2, UMIN000025901.

### 12.6 Radiotherapy

- **External beam radiotherapy and radiosynoviorthesis (⁹⁰Y)** have been used as surgical adjuncts in diffuse knee disease, with reported in-field recurrence of 8/89 (9 %) and functional gains (ROM 84.1 ± 16.2° → 110.4 ± 9.7°; SF-36 28.6 ± 7.4 → 77.4 ± 11.5) in selected series ([Acta Orthop, PMC3369151](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3369151/); [⁹⁰Y radiosynoviorthesis series, PMID 31721044](https://pubmed.ncbi.nlm.nih.gov/31721044/)).
- **However, contemporary expert opinion advises against it:** "Radiation therapy: Generally not recommended (concerns: early-onset arthritis, fibrosis, radiation-induced sarcoma)" ([Curr Oncol Rep 2025, PMID 40392406](https://pmc.ncbi.nlm.nih.gov/articles/PMC12328534/)); NORD concurs that radiation is "no longer recommended due to secondary sarcoma risks."

### 12.7 Supportive and rehabilitative care

Analgesia, intra-articular corticosteroid for symptomatic flares, physiotherapy to maintain range of motion, and pain-specialist input. The consensus literature emphasises a **multidisciplinary team (pathologists, radiologists, orthopaedic surgeons, oncologists, pain specialists)** and **shared decision-making** given heterogeneous presentation and treatment trade-offs ([Curr Oncol Rep 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12328534/)). Patient advocacy ([TGCT Support](https://www.tgctsupport.org/)) is explicitly recognised as part of the care pathway.

### 12.8 Pharmacogenomics

No germline pharmacogenomic marker is used to select TGCT therapy. The clinically actionable pharmacology is **drug-interaction** rather than genotype based:

**Pexidartinib** is metabolised by **CYP3A4** (oxidation) and **UGT1A4** (glucuronidation), with elimination 65 % faecal / 27 % urinary and t½ 26.6 h. Clinical interaction data (label §12.3):
- Rifampicin (strong CYP3A inducer) ↓ AUC₀₋ᴵⁿᶠ by **65 %**
- Itraconazole (strong CYP3A inhibitor) ↑ AUC₀₋ᴵⁿᶠ by **70 %**
- Probenecid (UGT inhibitor) ↑ AUC₀₋ᴵⁿᶠ by **60 %**
- Esomeprazole (PPI) ↓ Cmax by **55 %**, AUC₀₋ᴵⁿᶠ by **50 %** — PPIs should be avoided; use H₂ antagonists or antacids
- Pexidartinib ↓ midazolam (CYP3A substrate) AUC₀₋ᴵⁿᶠ by **59 %**; **can render hormonal contraceptives ineffective** — non-hormonal contraception is mandated
- In vitro: inhibits and induces CYP2B6; inhibits UGT1A1; inhibits MATE1, MATE2-K, OATP1B1, OATP1B3, OATP2B1
- Moderate hepatic impairment ↑ AUC by 43 %; mild–severe renal impairment ↑ AUC ~30 % — both require dose reduction

**Vimseltinib:** avoid co-administration with P-gp, BCRP and OCT2 substrates.

An explicit **CPIC/PharmGKB guideline for these agents was not retrieved**; record as absent.

### 12.9 Gene, cell and RNA therapies

**None exist and none are in clinical development for TGCT.** No gene therapy, CRISPR, CAR-T, stem-cell or ASO/siRNA/mRNA programme was identified in any search. This is mechanistically coherent: the therapeutic target is a secreted cytokine axis in recruited bystander cells, addressable pharmacologically.

### 12.10 Treatment algorithm (synthesised from consensus sources)

1. **Localized TGCT (digits or extremity)** → complete marginal excision. Generally curative; recurrence 4–15 %.
2. **Diffuse TGCT, asymptomatic or stable symptoms** → **active surveillance** with serial MRI (43 % stable, 21 % improve).
3. **Diffuse TGCT, symptomatic, resectable without major morbidity** → extensive synovectomy (open or combined open/arthroscopic preferred over arthroscopic alone).
4. **Diffuse TGCT, unresectable, or where "surgical resection will potentially cause worsening functional limitation or severe morbidity"** → **CSF1R inhibitor**: vimseltinib or pimicotinib (no boxed warning; simpler monitoring) or pexidartinib (REMS-restricted; NCCN category 1). Emactuzumab pending regulatory review.
5. **End-stage joint destruction** → arthroplasty (± tumour prosthesis).
6. **Recurrent/refractory** → re-operation, systemic therapy, or clinical trial. Off-label imatinib/nilotinib are historical options with inferior ORR.
7. **Malignant TGCT** → treat as a high-grade sarcoma: wide excision ± adjuvant therapy; prognosis poor.

Unresolved per the 2026 BOOM Delphi consensus: "systemic targeted therapies have a selective role in tenosynovial giant cell tumour … but uncertainties remain regarding optimal duration and long-term safety."

### 12.11 Suggested NCIT clinical-intervention terms

| Intervention | NCIT / other |
|---|---|
| Pexidartinib | **NCIT:C88303**; regimen **NCIT:C188906** |
| Pexidartinib hydrochloride | **NCIT:C170314** |
| Vimseltinib | **NCIT:C175876**; regimen **NCIT:C214454** |
| Pimicotinib | NCIT term not retrieved — flag |
| Emactuzumab, cabiralizumab, lacnotuzumab, AMB-05X | NCIT terms not retrieved in this session — flag |
| Synovectomy | **MAXO:0001078**; MeSH **D000074402**; SNOMED **179709006** (total), **265204005** (partial), **179394007** (arthroscopic, knee) |
| Imatinib / nilotinib | Standard NCIT drug terms exist but were not individually verified here |

---

## 13. Prevention

### 13.1 Primary prevention

**None possible.** The initiating event is a sporadic somatic translocation of unknown cause, with no identified modifiable exposure. No vaccination, chemoprophylaxis or risk-factor modification strategy exists or is plausible on current evidence.

### 13.2 Secondary prevention (early detection)

- **No population screening programme exists or is warranted** given the incidence (~29–34 per million person-years for the commonest subtype).
- The practical secondary-prevention goal is **shortening the diagnostic delay** (median 16.9 months, PMID 33926503) by raising awareness of monoarticular swelling/pain in young adults and by early MRI referral.
- **Centralisation of care** is an identified gap: "Only a minority (12%) of TGCT patients were primarily treated in a tertiary oncology center: 9% of localized type (excluding digits) and 18% of diffuse type" ([Mastboom 2017](https://actaorthop.org/actao/article/download/9750/13407/43214)). Referral to a sarcoma centre before the first operation is the single highest-yield system-level intervention.

### 13.3 Tertiary prevention (preventing complications)

This is where the evidence base is strongest:

- **Achieve complete excision at the first operation.** Recurrence risk is increased for diffuse disease and for arthroscopic-only synovectomy.
- **Prefer open or combined open/arthroscopic synovectomy** for diffuse knee disease.
- **Structured MRI surveillance** after resection of diffuse disease (recurrence can appear years later; local recurrence drives progression of osteochondral destruction, P = 0.040).
- **Intervene before osteochondral destruction is established** (destruction at baseline predicts further progression, P = 0.029).
- **Use systemic CSF1R inhibition to avoid mutilating repeat surgery** in unresectable disease — "multiple mutilating surgeries are often required for diffuse-type TGCT, with a continuous risk of recurrences."
- **Drug-safety tertiary prevention:** mandatory hepatic monitoring and the TURALIO REMS for pexidartinib; scheduled liver-panel monitoring for vimseltinib.

### 13.4 Immunisation, genetic screening, counselling, public health

- **Immunisation:** not applicable.
- **Genetic screening / carrier screening / PGD / prenatal testing:** **not applicable** — somatic disease, no germline risk.
- **Genetic counselling:** the only counselling message is reassurance that TGCT is **not heritable** and confers **no familial risk**; no NSGC/ACMG guidance exists for this condition.
- **Public-health and environmental interventions:** not applicable.
- **Prophylaxis:** no preventive medication or procedure.

---

## 14. Other Species / Natural Disease

### 14.1 Taxonomy and natural occurrence

TGCT-like lesions occur naturally in companion and wild animals, though they are rare and far less well characterised than the human disease.

| Species | NCBI Taxon | Evidence |
|---|---|---|
| **Dog** (*Canis lupus familiaris*) | 9615 | Benign giant cell tumour of tendon sheath in a 6-year-old neutered male Australian Shepherd (plantar proximal left metatarsus) — [Vet Clin Pathol 2014, PMID 24730372](https://pubmed.ncbi.nlm.nih.gov/24730372/); tarsal villonodular tenosynovitis in a dog — [*Ciência Rural*](https://www.scielo.br/j/cr/a/ZcwtkpwJb4BhJMP37Jq4bWk/?format=html&lang=en) |
| **Cat** (*Felis catus*) | 9685 | Three cases of synovioma "characterized by a distal site in the limbs, intimate attachment to tendon sheaths, proclivity to local recurrence without metastasis, and prominent tumour giant cells" |
| **European lynx** (*Lynx lynx*) | 29659 | Benign giant cell tumour of tendon sheaths — [PMID 15836443](https://pubmed.ncbi.nlm.nih.gov/15836443/) |
| **Horse** (*Equus caballus*) | 9796 | Reported in review literature (secondary source) |

*Taxon IDs are standard NCBI identifiers; I did not individually re-verify each against NCBI Taxonomy in this session — flag for curation.*

### 14.2 OMIA status

**No OMIA (Online Mendelian Inheritance in Animals) entry for tenosynovial giant cell tumour or giant cell tumour of tendon sheath was located.** This is expected: OMIA catalogues inherited disorders and traits, and animal TGCT — like the human disease — is a sporadic somatic neoplasm, not a Mendelian trait. Record as "no OMIA entry."

### 14.3 Orthologous genes

| Human gene | NCBI Gene (human) | Mouse ortholog | Note |
|---|---|---|---|
| CSF1 | 1435 | *Csf1* | The spontaneous **Csf1^op/op^ (osteopetrotic)** mouse is the classical loss-of-function model establishing CSF1's role in macrophage and osteoclast biology — the inverse of the TGCT lesion. *Mouse Gene ID not independently verified this session.* |
| CSF1R | 1436 | *Csf1r* | — |
| COL6A3 | 1293 | *Col6a3* | — |
| CBL | 867 | *Cbl* | — |

### 14.4 Comparative pathology and evolutionary conservation

Veterinary TGCT recapitulates the human lesion morphologically: fine-needle aspirates "contained numerous plump spindle cells and large multinucleated cells amongst a considerable amount of pink extracellular matrix," and these lesions are classified as TGCT "in which a minority of intratumoral cells express genes encoding cytokines for macrophages (macrophage colony-stimulating factor [CSF1])" ([eClinPath 2022 Case #1](https://eclinpath.com/2022-case-1/2/)). The CSF1/CSF1R axis is deeply conserved across mammals, which is why murine and canine macrophage biology have been informative for the human disease. **However, whether animal TGCT carries CSF1 rearrangements has not been demonstrated** in any source I retrieved — this is an open comparative-genomics question.

### 14.5 Transmission

**No zoonotic potential; no cross-species transmission.** TGCT is a non-transmissible somatic neoplasm.

---

## 15. Model Organisms

### 15.1 In vivo models

**(a) Renal subcapsular xenograft of primary human TGCT (NOD-SCID mice)** — the first practically useful preclinical model:
- Primary human TGCT tissue implanted under the renal capsule yielded viable human tumour tissue at 1–6 months.
- "Harvested grafts maintained characteristic features of the original tumors with respect to tumor morphology, CSF1 translocation status, CSF1, and macrophage CD163 expression."
- Therapeutic proof of concept: "An anti-CSF1 monoclonal antibody significantly inhibits host macrophage infiltration into this tumor," supporting clinical trials of humanised anti-CSF1/anti-CSF1R agents.
- Cheng H, et al. "Therapeutic Antibodies Targeting CSF1 Impede Macrophage Recruitment in a Xenograft Model of Tenosynovial Giant Cell Tumor." PMID **20981142**; [PMC2957133](https://pmc.ncbi.nlm.nih.gov/articles/PMC2957133/)

**(b) Patient-derived tumour xenograft (PDTX) + ex vivo explant platform (athymic mice)**:
> "Tenosynovial giant cell tumor (TGCT) is a locally aggressive tumor with colony-stimulating factor 1 receptor (CSF1R) signal expression. … **The 'take' rate of this model was 95% (19/20).**" CSF1R inhibitor administration (PLX3397/pexidartinib and the candidate WXFL11420306) "reduced tumor size, induced apoptosis, suppressed monocyte levels, and decreased CD163-positive cells within tumors," validated in parallel ex vivo patient-derived explant cultures. "Subrenal capsule supports the growth of TGCT tumor grafts, maintaining their original morphology and histology."
> — Tang F, Tie Y, Hong WQ, et al. *Ann Surg Oncol* 2021;28(11):6453–6463. PMID **33748895**; DOI 10.1245/s10434-021-09836-9

**(c) Relevant germline mouse genetics (not a TGCT model per se):** the *Csf1^op/op^* osteopetrotic mouse demonstrates the physiological requirement of CSF1 for macrophage and osteoclast development — the loss-of-function counterpart of TGCT's gain-of-expression lesion. *I did not retrieve an MGI record in this session; flag for verification against MGI/IMPC before curation.*

**(d) Genetically engineered TGCT models (knock-in CSF1::COL6A3, conditional CSF1 overexpression in synoviocytes):** **none were identified.** This is a genuine gap in the field — no transgenic, knock-in or conditional mouse model of the CSF1 fusion was retrievable from MGI, IMPC or the primary literature. All in vivo work uses patient-derived xenografts.

### 15.2 In vitro / cellular models

Cell lines annotated in Cellosaurus as derived from tenosynovial giant cell tumour ([Cellosaurus API](https://api.cellosaurus.org/search/cell-line?q=tenosynovial%20giant%20cell%20tumor&format=txt&rows=10)):

| Accession | Name | Species | Annotated disease |
|---|---|---|---|
| **CVCL_A9YZ** | **NCC-TGCT1-C1** | *Homo sapiens* | Malignant tenosynovial giant cell tumor |
| CVCL_C6ML | Si-TGCT-1 | *Homo sapiens* | Malignant tenosynovial giant cell tumor |
| CVCL_C6MM | Si-TGCT-2 | *Homo sapiens* | Malignant tenosynovial giant cell tumor |
| CVCL_C6MN | Si-TGCT-3 | *Homo sapiens* | Malignant tenosynovial giant cell tumor |
| CVCL_C6MP | Si-TGCT-4 | *Homo sapiens* | Malignant tenosynovial giant cell tumor |
| CVCL_JL58 | Giant Cell Tumor of Tendon Sheath Cell line | *Homo sapiens* | Malignant tenosynovial giant cell tumor |

NCC-TGCT1-C1 was established and characterised by the Japanese National Cancer Center ([ResearchGate record](https://www.researchgate.net/publication/344128778_Establishment_and_characterization_of_a_novel_cell_line_NCC-TGCT1-C1_derived_from_a_patient_with_tenosynovial_giant_cell_tumor)). **Ex vivo patient-derived explant cultures** (PMID 33748895) preserve the full cellular landscape and are arguably the most faithful in vitro system. **No TGCT organoid or iPSC model was retrieved.**

### 15.3 Phenotype recapitulation and limitations

| Feature | Xenograft/PDTX recapitulation |
|---|---|
| Tumour morphology, CSF1 translocation status, CSF1 and CD163 expression | **Preserved** |
| Response to CSF1R blockade (tumour shrinkage, apoptosis, macrophage depletion) | **Recapitulated** |
| **Host macrophage recruitment** | Partially — the recruited compartment is **murine**, not human, which confounds studies of human-specific immune biology and of human-targeted antibodies |
| **Anatomical context (intra-articular synovium, joint mechanics, bone/cartilage destruction)** | **Not recapitulated** — the renal subcapsular site provides vascular support but no joint environment, so osteochondral destruction, the principal human morbidity, cannot be modelled |
| **Natural history / spontaneous tumour initiation** | **Not modelled** — no autochthonous model exists |
| **Recurrence after surgical resection** | Not modelled |
| **Malignant transformation** | Not modelled (the available cell lines derive from already-malignant tumours) |

### 15.4 Research applications

Current models support: (i) pharmacological validation of CSF1/CSF1R-targeting agents (antibodies and small molecules); (ii) pharmacodynamic readouts (macrophage/CD163⁺ cell depletion, intratumoral apoptosis); (iii) candidate-drug screening via ex vivo explants; (iv) single-cell dissection of the neoplastic vs microenvironmental compartments using primary human tissue rather than models.

### 15.5 Model databases

MGI, IMPC, IMSR, RGD, ZFIN, FlyBase, WormBase and SGD contain **no TGCT-specific model**. The relevant resources are **Cellosaurus** (cell lines, above) and the primary literature for PDTX protocols. Invertebrate, zebrafish and yeast models are not applicable (the disease depends on a mammalian synovium and CSF1R⁺ monocyte compartment).

---

## Summary of Evidence Gaps (for knowledge-base flagging)

| Section | Gap |
|---|---|
| 1 | Orphanet record not directly retrievable (bot protection); ORPHA:66627 and its prevalence class should be re-verified via Orphadata. ICD-11 codes obtained from a secondary source. |
| 2 | No GWAS, ClinGen, CTD, or gene–environment interaction data exist. No protective factors known. |
| 4 | No epigenomic data. Somatic variants are not ACMG-classifiable; no COSMIC/OncoKB entry retrieved. |
| 6 | No proteomic, metabolomic, lipidomic, spatial-transcriptomic or functional-genomics (CRISPR/RNAi) data. Downstream CSF1R signalling (PI3K-AKT/MAPK) is assumed from canonical biology, not TGCT-specifically profiled. |
| 7 | Subcellular compartment involvement not studied; several CL IDs for recruited populations not individually verified. |
| 9 | Prevalence figures are secondary estimates; the primary nationwide study declined to compute prevalence. Note an unresolved directional discrepancy between the within-study female-predominant IRs and a separately reported male-predominant age-standardised rate. |
| 12 | NCIT identifiers missing for pimicotinib, emactuzumab, cabiralizumab, lacnotuzumab and AMB-05X. No CPIC/PharmGKB guideline. |
| 14 | No OMIA entry; CSF1 rearrangement status in animal TGCT never tested. NCBI Taxon IDs not individually re-verified. |
| 15 | No genetically engineered (knock-in/transgenic/conditional) mouse model of the CSF1 fusion exists; no organoid or iPSC model; MGI record for *Csf1^op/op^* not verified in this session. |

---

### Sources

[MONDO:0002522 (EBI OLS4)](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0002522) · [MeSH D000070779](https://www.ncbi.nlm.nih.gov/mesh/?term=Giant+Cell+Tumor+of+Tendon+Sheath) · [Orphanet ORPHA:66627](https://www.orpha.net/en/disease/detail/66627) · [ICD-10-CM M12.2](https://www.icd10data.com/ICD10CM/Codes/M00-M99/M05-M14/M12-/M12.2) · [WHO 2020 soft tissue classification (Pathology Outlines)](https://www.pathologyoutlines.com/topic/softtissuewhoclassification.html) · [Pathology Outlines — TGCT](https://www.pathologyoutlines.com/topic/softtissuegctlocal.html) · [Mastboom et al., *Acta Orthop* 2017;88:688–694](https://actaorthop.org/actao/article/download/9750/13407/43214) · [West et al., *PNAS* 2006 (PMID 16407111)](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=16407111&rettype=abstract&retmode=text) · [Möller et al., *Genes Chromosomes Cancer* 2008 (PMID 17918257)](https://pubmed.ncbi.nlm.nih.gov/17918257/) · [Tsuda et al., *Int J Cancer* 2019 (PMID 31107544)](https://onlinelibrary.wiley.com/doi/10.1002/ijc.32421) · [Mastboom et al., *Histopathology* 2019](https://onlinelibrary.wiley.com/doi/10.1111/his.13744) · [Vaz-Salgado / *Front Oncol* 2022;12:1012527 (PMID 36439507)](https://pmc.ncbi.nlm.nih.gov/articles/PMC9691341/) · [van IJzendoorn et al., *Clin Cancer Res* 2022 (PMID 36007098)](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=36007098&rettype=abstract&retmode=text) · [Xie et al., *Adv Sci* 2025 (PMID 40126353)](https://pmc.ncbi.nlm.nih.gov/articles/PMC12244509/) · [Robert et al., *Front Immunol* 2022 (PMID 35265077)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8899011/) · [Diagn Pathol 2022 CSF1 IHC (PMID 36320082)](https://pmc.ncbi.nlm.nih.gov/articles/PMC9623913/) · [Al-Ibraheemi et al., *Mod Pathol* 2019 (PMID 30206409)](https://pubmed.ncbi.nlm.nih.gov/30206409/) · [*BMC Cancer* 2018 malignant TSGCT (PMID 30594158)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6311045/) · [Mastboom et al., *Lancet Oncol* 2019 (PMID 31029509)](https://pubmed.ncbi.nlm.nih.gov/31029509/) · [Nakayama et al., *Sci Rep* 2021 (PMID 34462509)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8405684/) · [Gelderblom et al., *Orphanet J Rare Dis* 2021 (PMID 33926503)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8086070/) · [Active surveillance, *EJSO* 2024](https://www.ejso.com/article/S0748-7983(24)00005-2/fulltext) · [Tap et al., *Lancet* 2019 ENLIVEN (PMID 31229240)](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=31229240&rettype=abstract&retmode=text) · [ENLIVEN final results, *The Oncologist* 2025](https://academic.oup.com/oncolo/article/30/7/oyae345/8186020) · [Gelderblom et al., *Lancet* 2024 MOTION (PMID 38843860)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11740396/) · [Xu et al., *Lancet* 2026 MANEUVER (PMID 41796601)](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=41796601&rettype=abstract&retmode=text) · [TURALIO prescribing information, rev. 1/2025](https://www.accessdata.fda.gov/drugsatfda_docs/label/2025/211810s013lbl.pdf) · [ROMVIMZA prescribing information (DailyMed)](https://dailymed.nlm.nih.gov/dailymed/fda/fdaDrugXsl.cfm?setid=f73c7a62-9601-4df0-810f-100f515d79ea&type=display) · [FDA approves vimseltinib (14 Feb 2025)](https://www.fda.gov/drugs/cancer-approvals/fda-approves-vimseltinib-symptomatic-tenosynovial-giant-cell-tumor) · [FDA approves pimicotinib (10 Nov 2026)](https://www.fda.gov/drugs/cancer-approvals/fda-approves-pimicotinib-symptomatic-tenosynovial-giant-cell-tumor) · [NMPA approval of pimicotinib (22 Dec 2025)](https://www.emdgroup.com/en/news/pimicotinib-china-approval-22-12-2025.html) · [SynOx TANGENT topline results](https://www.biospace.com/press-releases/synox-therapeutics-announces-positive-topline-results-from-the-phase-3-tangent-study-supporting-emactuzumab-as-a-differentiated-next-generation-treatment-for-patients-with-tenosynovial-giant-cell-tumor-tgct) · [*Curr Oncol Rep* 2025 medical management review (PMID 40392406)](https://pmc.ncbi.nlm.nih.gov/articles/PMC12328534/) · [*Future Oncol* 2025 burden review (PMID 40545745)](https://pubmed.ncbi.nlm.nih.gov/40545745/) · [BOOM modified Delphi consensus, *Bone Joint J* 2026 (PMID 42261942)](https://boneandjoint.org.uk/article/10.1302/0301-620X.108B.BJJ-2026-0394) · [Cheng et al., anti-CSF1 xenograft (PMID 20981142)](https://pmc.ncbi.nlm.nih.gov/articles/PMC2957133/) · [Tang et al., *Ann Surg Oncol* 2021 PDTX (PMID 33748895)](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=33748895&rettype=abstract&retmode=text) · [Cellosaurus TGCT cell lines](https://api.cellosaurus.org/search/cell-line?q=tenosynovial%20giant%20cell%20tumor&format=txt&rows=10) · [NORD — Tenosynovial Giant Cell Tumor](https://rarediseases.org/rare-diseases/tenosynovial-giant-cell-tumor/) · [NCBI Gene (CSF1, CSF1R, COL6A3, CBL)](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=1435,1436,1293,867&retmode=json) · [HGNC CSF1](https://rest.genenames.org/search/CSF1) · [HPO API](https://ontology.jax.org/api/hp/search?q=joint%20swelling&limit=15) · [UBERON via OLS4](https://www.ebi.ac.uk/ols4/api/search?q=synovial%20membrane&ontology=uberon&rows=10) · [Cell Ontology via OLS4](https://www.ebi.ac.uk/ols4/api/search?q=synovial%20cell&ontology=cl&rows=10) · [NCIT via OLS4](https://www.ebi.ac.uk/ols4/api/search?q=pexidartinib&ontology=ncit&rows=10) · [Reactome CSF1R](https://reactome.org/ContentService/search/query?query=CSF1R&species=Homo%20sapiens&cluster=true) · [*Skeletal Radiol* 2021 MRI findings](https://link.springer.com/article/10.1007/s00256-020-03694-4) · [Paediatric TGCT registry (PMC12922283)](https://pmc.ncbi.nlm.nih.gov/articles/PMC12922283/) · [Canine GCTTS (PMID 24730372)](https://pubmed.ncbi.nlm.nih.gov/24730372/) · [European lynx GCTTS (PMID 15836443)](https://pubmed.ncbi.nlm.nih.gov/15836443/)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 73 |
| Resolved | 71 |
| Unresolved (possible confabulation) | 2 |
| Unverifiable | 0 |
| Quoted claims checked | 11 |
| Quoted claims found in source | 5 |
| Quoted claims **not** found in source | 6 |
| References weighed for topical relevance | 71 |
| On topic | 56 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1016/j.ejso.2024.01.005` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1302/0301-620X.108B.BJJ-2026-0394` (2 mentions) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:40392406` *(abstract only)*: "was lower than that of the general population and similar to that of patients with chronic illnesses or other rare diseases, such as cystic fibrosis or hemophilia"
  - closest text in source: "RECENT FINDINGS: Surgery is the primary treatment option for tenosynovial giant cell tumor (TGCT), but there is a high risk of recurrence and associated morbidity, particularly for patients with advanced D-TGCT"
- `PMC:PMC12328534` *(abstract only)*: "was lower than that of the general population and similar to that of patients with chronic illnesses or other rare diseases, such as cystic fibrosis or hemophilia"
  - closest text in source: "RECENT FINDINGS: Surgery is the primary treatment option for tenosynovial giant cell tumor (TGCT), but there is a high risk of recurrence and associated morbidity, particularly for patients with advanced D-TGCT"
- `PMID:35265077` *(abstract only)*: "CSF-1 and RANKL expressed at high levels, allow osteoclast-like multinucleated cell accumulation resulting in bone resorption and joint destruction"
  - closest text in source: "Rheumatoid arthritis (RA) is a chronic inflammatory disease that leads to joint destruction and bone erosion"
- `PMID:40126353` *(abstract only)*: "enriched in pathways pertinent to inflammation activation, M1 polarization, and invasion"
  - Text part not found as substring: 'enriched in pathways pertinent to inflammation activation, M1 polarization, and invasion' (note: only abstract available for PMID:40126353, full text may contain this excerpt)
- `PMID:40392406` *(abstract only)*: "Radiation therapy: Generally not recommended (concerns: early-onset arthritis, fibrosis, radiation-induced sarcoma)"
  - Text part not found as substring: 'Radiation therapy: Generally not recommended (concerns: early-onset arthritis, fibrosis, radiation-induced sarcoma)' (note: only abstract available for PMID:40392406, full text may contain this excerpt)
- `PMC:PMC12328534` *(abstract only)*: "Radiation therapy: Generally not recommended (concerns: early-onset arthritis, fibrosis, radiation-induced sarcoma)"
  - Text part not found as substring: 'Radiation therapy: Generally not recommended (concerns: early-onset arthritis, fibrosis, radiation-induced sarcoma)' (note: only abstract available for PMID:40392406, full text may contain this excerpt)

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 37 |
| Resolved | 33 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 1 |
| Unverifiable | 3 |
| Terms whose name was checked | 6 |
| Terms named correctly | 2 |
| Terms named as a **different** term | 4 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0002522` (11 mentions) - the report calls it "if available", "Mondo", "EBI OLS4"; MONDO calls it **tenosynovial giant cell tumor**
- `NCIT:C3402` (1 mention) - the report calls it "NCI Thesaurus"; NCIT calls it **Tenosynovial Giant Cell Tumor**
- `DOID:314` (1 mention) - the report calls it "Disease Ontology"; DOID calls it **tenosynovial giant cell tumor**
- `EFO:1000562` (1 mention) - the report calls it "EFO"; EFO calls it **obsolete_Tenosynovial Giant Cell Tumor**

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `EFO:1000562` (obsolete_Tenosynovial Giant Cell Tumor) (1 mention) - replaced by `http://purl.obolibrary.org/obo/MONDO:0002522`

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0002522` - called "if available", "Mondo", "EBI OLS4"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `ORPHA`.
