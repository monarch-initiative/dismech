---
provider: claude_code
model: claude-haiku-4-5-20251001, claude-opus-5[1m]
cached: false
start_time: '2026-12-05T22:16:49.141156'
end_time: '2026-12-05T22:32:14.392947'
duration_seconds: 925.25
template_file: templates/disease_pathophysiology_research.md
template_sha: f452f0a9c7e3536175154b9683c45663f686f283
template_variables:
  disease_name: Undifferentiated Pleomorphic Sarcoma
  mondo_id: MONDO:0002142
  category: ''
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: MFH; Storiform-pleomorphic MFH; Storiform-pleomorphic fibrous histiocytoma;
    Storiform-pleomorphic malignant fibrous histiocytoma; UPS; Unclassified Pleomorphic
    sarcoma (formerly "MFH"); Unclassified Pleomorphic sarcoma (formerly "malignant
    fibrous histiocytoma"); adult malignant fibrous histiocytoma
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
  web_search_requests: 39
  num_turns: 84
  total_cost_usd: 6.04024
  session_id: c1e2bb61-166f-4e22-9879-ebc1ec74d0bd
  stop_reason: end_turn
  tool_calls: 83
  retrieval_calls: 83
  assistant_text_blocks: 2
citation_count: 101
reference_validation:
  total_references: 75
  verified: 75
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 7
  quotes_valid: 3
  quotes_unsupported: 4
  unsupported_quote_references:
  - PMID:40656315
  - PMC:PMC12250404
  - PMC:PMC4918696
  - PMC:PMC8778814
  quotes_not_checkable: 1
  relevance_assessed: 75
  on_topic: 46
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 28
  verified: 26
  not_found: 0
  obsolete: 1
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 18
  labels_matching: 13
  labels_mismatched: 3
  mislabelled_terms:
  - term_id: MONDO:0002142
    reported_labels:
    - MONDO
    ontology_label: undifferentiated pleomorphic sarcoma
  - term_id: DOID:1907
    reported_labels:
    - DOID
    ontology_label: malignant fibrous histiocytoma
  - term_id: EFO:1001972
    reported_labels:
    - EFO
    ontology_label: obsolete_undifferentiated pleomorphic sarcoma
  labels_variant: 2
  obsolete_terms:
  - term_id: EFO:1001972
    ontology_label: obsolete_undifferentiated pleomorphic sarcoma
    replaced_by: http://purl.obolibrary.org/obo/MONDO:0002142
  unresolvable_prefixes:
  - ORPHA
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Undifferentiated Pleomorphic Sarcoma
- **MONDO ID:** MONDO:0002142 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** MFH; Storiform-pleomorphic MFH; Storiform-pleomorphic fibrous histiocytoma; Storiform-pleomorphic malignant fibrous histiocytoma; UPS; Unclassified Pleomorphic sarcoma (formerly "MFH"); Unclassified Pleomorphic sarcoma (formerly "malignant fibrous histiocytoma"); adult malignant fibrous histiocytoma
- **Category:** 

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Undifferentiated Pleomorphic Sarcoma** covering all of the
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

I'll research this systematically, starting with core identifiers and classification.

# Undifferentiated Pleomorphic Sarcoma (MONDO:0002142) — Comprehensive Disease Characteristics Report

**Interpretation note (stated up front, per instruction):** The template lists "Causal gene(s): not recorded." This is correct and is not a gap in the template — **undifferentiated pleomorphic sarcoma (UPS) has no causal germline gene.** It is a sporadic somatic malignancy, defined by *absence* of a defining molecular driver, and the Monarch Initiative entry for MONDO:0002142 explicitly returns **no gene associations** ([Monarch API, MONDO:0002142](https://api-v3.monarchinitiative.org/v3/api/entity/MONDO:0002142)). The gene most recurrently *somatically* altered is **TP53** (~66–69% of tumours), followed by **ATRX** and **RB1**; the principal *germline* predisposition gene is also **TP53** (Li-Fraumeni syndrome). Where this report names "the gene," it means TP53 in that dual somatic/germline sense. Every identifier below was retrieved in this session; sections with thin retrieval are flagged as such.

---

## 1. Disease Information

### Overview

UPS is a high-grade soft-tissue (and, less commonly, bone) sarcoma that **lacks any demonstrable line of differentiation** after exhaustive immunohistochemical and molecular work-up. It is the modern replacement term for "malignant fibrous histiocytoma" (MFH).

MONDO definition (verbatim, [EBI OLS4, MONDO:0002142](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0002142)):
> "An undifferentiated soft tissue sarcoma characterized by the presence of a pleomorphic malignant cellular infiltrate."

Orphanet definition (verbatim, [Orphadata API, ORPHA:2023](https://api.orphadata.com/rd-cross-referencing/orphacodes/2023?lang=en)):
> "An aggressive sarcoma of soft tissues or bone that can arise from any part of the body, clinically presenting as swelling, mass, pain, pathological fracture and occasional systemic features and is characterized by high local recurrence and significant metastasis."

In the **2020 WHO Classification of Soft Tissue Tumours**, UPS sits within "tumours of uncertain differentiation," where undifferentiated/unclassified tumours were merged ([Pathologica 2021;113:70-84, PMID 33179614](https://pubmed.ncbi.nlm.nih.gov/33179614/?dopt=Abstract); [Eur J Radiol WHO 2020 update](https://www.ejradiology.com/article/S0720-048X(21)00418-6/fulltext)). The undifferentiated sarcoma family is morphologically subdivided into **spindle cell, pleomorphic, round cell, epithelioid, and NOS** variants. UPS is explicitly a **diagnosis of exclusion**, made only after liposarcoma, leiomyosarcoma, rhabdomyosarcoma, MPNST and dedifferentiated liposarcoma have been excluded ([Cureus 2025;17(6):e85786, PMID 40656315](https://pmc.ncbi.nlm.nih.gov/articles/PMC12250404/)).

### Key identifiers (all retrieved)

| Resource | Identifier |
|---|---|
| MONDO | **MONDO:0002142** |
| Orphanet | **ORPHA:2023** (exact mapping to MONDO) |
| MeSH | **D051677** (exact mapping) |
| UMLS | **C0334463** (exact mapping) |
| ICD-10 | **C49.9** — mapping type *NTBT* (UPS is narrower than the target code) |
| ICD-9 | 171.9 |
| ICD-O (as xref'd by MONDO) | **8830/3** |
| NCIT | **C4247**, **C114541** |
| SNOMED CT | **443439001** |
| DOID | **DOID:1907** |
| EFO | EFO:1001972 |
| GARD | 0006963 / 6963 |
| MedGen | 87248 |
| OMIM | **None** — no OMIM entry returned by MONDO or Orphanet |
| ICD-11 | **Not returned** in the Orphanet cross-reference dataset retrieved |

> **Coding caveat with practical consequence:** the US SEER program has **no designated histology code for UPS**, forcing epidemiologists to approximate it with combinations of ICD-O-3 codes 8830 (MFH), 8810/8811/8813/8840 (fibrosarcoma variants) and 8800 (sarcoma NOS) ([Sarcoma 2024, PMID 39502684, DOI 10.1155/2024/6735002](https://pmc.ncbi.nlm.nih.gov/articles/PMC11537747/)). Any registry-derived UPS statistic must be read against the code set used.

### Synonyms (confirmed in MONDO/Orphanet)
Malignant fibrous histiocytoma (MFH); adult/adult-type MFH; storiform-pleomorphic MFH; storiform-pleomorphic fibrous histiocytoma; unclassified pleomorphic sarcoma; **fibroxanthosarcoma**; UPS; adult undifferentiated pleomorphic sarcoma.

### Information provenance
Disease-level aggregated resources (MONDO, Orphanet, WHO classification, SEER registry) plus institutional case series and trial cohorts. There is **no EHR-derived individual-patient resource** specific to UPS retrieved in this session. Note that Monarch's phenotype annotations for MONDO:0002142 are curated disease-level annotations, not patient-level data.

---

## 2. Etiology

### 2.1 Disease causal factors

UPS is a **somatic, genomically chaotic neoplasm** with no single initiating driver. The TCGA Sarcoma analysis states it directly ([Cell 2017;171(4):950-965.e28, PMID 29100075, PMC5693358](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:%2210.1016/j.cell.2017.10.014%22&resultType=core&format=json)):

> "...unlike most epithelial malignancies, these sarcomas (excepting synovial sarcoma) are characterized predominantly by copy-number changes, with low mutational loads and only a few genes (TP53, ATRX, RB1) highly recurrently mutated across sarcoma types."

Two broad etiologic routes are documented:

1. **De novo (primary) UPS** — sporadic, age-associated, arising on a background of early TP53/RB1 inactivation followed by whole-genome duplication (see §6).
2. **Secondary UPS** — arising after therapeutic ionizing radiation or in a predisposed host. One recent review states that **"approximately 30% are secondary to previous radiation therapy or pre-existing conditions"** and that "secondary UPS typically has a worse prognosis compared to the primary counterpart" ([Cureus 2025, PMID 40656315](https://pmc.ncbi.nlm.nih.gov/articles/PMC12250404/)).

### 2.2 Risk factors

**Genetic (germline) risk factors**

- **Germline *TP53* — Li-Fraumeni syndrome (heritable TP53-related cancer syndrome).** Lifetime cancer risk ≥70% in men and ≥90% in women; soft-tissue sarcoma occurs in ~27% of patients, and UPS is among the component sarcomas ([SEOM TP53 guideline 2022, PMC10425559](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10425559/); [GeneReviews, Li-Fraumeni Syndrome](https://www.ncbi.nlm.nih.gov/books/NBK1311/)). A UPS cell line (NCC-UPS4-C1) has been established directly from an LFS patient ([PMID 35118583](https://pubmed.ncbi.nlm.nih.gov/35118583)).
- **Germline *RB1* — hereditary retinoblastoma.** Pooled standardised incidence ratio for soft-tissue sarcoma in retinoblastoma survivors is **202.93 (95% CI 114.10–360.93)** ([systematic review/meta-analysis, PMID 38606112](https://pubmed.ncbi.nlm.nih.gov/38606112)). Leiomyosarcoma predominates, but the RB1 pathway is also the second most recurrently inactivated locus in sporadic UPS.
- **Susceptibility loci / modifier genes:** **No GWAS-derived UPS susceptibility loci were retrieved.** I could not identify a GWAS Catalog entry specific to UPS; this is a genuine evidence gap, not an omission.

**Environmental / acquired risk factors**

- **Therapeutic ionising radiation** is the best-established exogenous cause. Radiation-induced sarcoma after breast radiotherapy occurs at roughly **0.3% over 15 years** (reported range 0.008–0.48%); one single-institution cohort of 2,700 irradiated breast cancer patients reported **~0.11%**. **UPS and angiosarcoma are the most commonly reported RIS histotypes.** Latency is long and variable — documented cases at 7 years and at 25 years post-radiotherapy ([Diagn Pathol 2024, DOI 10.1186/s13000-024-01534-w](https://diagnosticpathology.biomedcentral.com/articles/10.1186/s13000-024-01534-w); [Cureus RIS review, PMC12782614](https://pmc.ncbi.nlm.nih.gov/articles/PMC12782614/)). Mechanistically attributed to radiation-induced double-strand DNA breaks and consequent genomic instability.
- **Alkylating chemotherapy** — named alongside ionising radiation as an established STS risk factor ([occupational STS review, PMC8364027](https://pmc.ncbi.nlm.nih.gov/articles/PMC8364027)).
- **Chemical/occupational exposures (STS-level, not UPS-specific):** vinyl chloride monomer — pooled risk ratio **2.23** for non-hepatic STS (19.23 for hepatic angiosarcoma); phenoxy herbicides — odds ratio up to **10.3**; dioxins, particularly **2,3,7,8-TCDD**, associated with increased STS mortality ([Br J Ind Med, PMC1968417](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC1968417/); [Acta Oncol review](https://www.tandfonline.com/doi/full/10.1080/02841860701753697)). **CHEBI candidates:** vinyl chloride, 2,3,7,8-tetrachlorodibenzo-p-dioxin, 2,4-dichlorophenoxyacetic acid (CHEBI IDs not retrieved in this session).
- **Age** — incidence "grew linearly with increasing age"; most tumours arise in the **6th–7th decades** ([SEER analysis PMID 39502684](https://pmc.ncbi.nlm.nih.gov/articles/PMC11537747/)).
- **Sex** — male incidence rates significantly exceed female rates in SEER (same source); institutional series show 60:40 M:F ([Cancer Manag Res 2019;11:10001-10009, PMID 31819633](https://pmc.ncbi.nlm.nih.gov/articles/PMC6885560/)). One review reports "no significant gender predilection," so the effect is modest.

### 2.3 Protective factors

**No genetic protective variants and no validated environmental protective factors for UPS were retrieved.** I searched gnomAD-adjacent and nutrition/lifestyle framings and found nothing UPS-specific. This section should be recorded as "not established."

One *prognostic* (not preventive) protective signal is worth separating out: tumours with **raised mutational burden and immune infiltration have better outcomes** (§6, §11), but this is a host–tumour interaction, not a risk-reducing exposure.

### 2.4 Gene–environment interactions

- The clearest GxE axis is **germline TP53 (or RB1) deficiency × ionising radiation**. In LFS, "the pediatric sarcomas associated with TP53 germline mutations have numerous genetic alterations permitted by ineffective protection of the integrity of the genome" ([Li-Fraumeni review, PMC4918696](https://pmc.ncbi.nlm.nih.gov/articles/PMC4918696/)) — i.e., radiation-induced double-strand breaks are not resolved by p53-dependent checkpoint/apoptotic responses, so radiotherapy carries amplified second-sarcoma risk in these hosts. This is the biological basis for avoiding radiotherapy where feasible in LFS and hereditary retinoblastoma.
- **No CTD- or PheGenI-curated UPS-specific GxE dataset was retrieved.**

---

## 3. Phenotypes

### 3.1 Curated disease-level phenotype annotations

The Monarch Initiative lists **nine** phenotype associations for MONDO:0002142 ([Monarch API](https://api-v3.monarchinitiative.org/v3/api/entity/MONDO:0002142)): soft tissue sarcoma; abnormal musculature; abnormal peritoneum morphology; upper limb abnormalities; lower limb abnormalities; fever; weight loss; anorexia; fatigue.

### 3.2 Phenotype table

| Phenotype | Type | HPO term | Onset / severity / course | Frequency | QoL impact |
|---|---|---|---|---|---|
| **Soft-tissue sarcoma** (enlarging deep soft-tissue mass) | Clinical sign / physical manifestation | **HP:0030448 — Soft tissue sarcoma** (parent **HP:0100242 — Sarcoma**) (IDs retrieved from [OLS4 HPO](https://www.ebi.ac.uk/ols4/api/search?q=sarcoma&ontology=hp&rows=30&format=json)) | Adult onset, typically >50 y; insidious then progressive | ~100% (defining) | Dominant driver of disability; limb masses impair gait and limb use |
| **Painless → painful swelling/mass** | Symptom | No UPS-specific HPO term retrieved; Orphanet definition cites "swelling, mass, pain" | Subacute-to-chronic; progressive | Very common | Pain limits ADLs; Cureus case describes "three months of growth and increasing pain" |
| **Abnormality of limbs (upper/lower)** | Physical manifestation | Monarch lists "upper limb abnormalities" / "lower limb abnormalities"; specific HP IDs **not retrieved** | Adult | Extremities = 55% of cases | Functional limb loss; limb-salvage surgery + flap reconstruction |
| **Abnormal musculature** | Physical manifestation | Monarch label; HP ID **not retrieved** | Adult | Deep intramuscular origin is the majority pattern | Muscle resection → measurable strength/function deficit |
| **Abnormal peritoneum morphology** (retroperitoneal/intra-abdominal disease) | Clinical sign | Monarch label; HP ID **not retrieved** | Adult | Retroperitoneum ~9% of cases | Late presentation, large tumours, organ sacrifice (e.g. nephrectomy) |
| **Pathological fracture** (bone UPS) | Clinical sign | HPO term not retrieved; cited in Orphanet definition | Adult | Minority (UPS of bone) | Acute immobility, surgical emergency |
| **Fatigue** | Symptom (constitutional) | **HP:0012378 — Fatigue** ([OLS4](https://www.ebi.ac.uk/ols4/api/search?q=fatigue&ontology=hp&rows=10&format=json)) | Later/advanced disease | "Occasional systemic features" (Orphanet) | Major contributor to reduced global QoL |
| **Fever** | Symptom | Monarch label; HP ID **not retrieved** | Advanced/large tumours | Occasional | Systemic illness burden |
| **Weight loss / anorexia** | Symptom | Monarch labels; HP IDs **not retrieved** | Advanced disease | Occasional | Nutritional decline, treatment tolerance |
| **Haemorrhage into tumour** | Clinical sign | No HPO term retrieved | Acute, episodic | Uncommon | Documented as a presentation of biceps femoris UPS ([PMC8418958](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8418958/)) |

**Honest limitation:** HPO IDs for fever, weight loss, anorexia, abnormal musculature, abnormal peritoneum morphology and the limb terms could not be retrieved in this session (the OLS4 multi-term query syntax returned empty result sets), so I have deliberately not supplied IDs from memory. The labels above are exactly as Monarch returns them and can be resolved against hpo.jax.org when populating the knowledge base.

### 3.3 Quality of life

No UPS-specific QoL instrument data was retrieved. At the **extremity-STS level**: mean **TESS** (Toronto Extremity Salvage Score) **81.7 ± 17**, with **63.2% of living patients scoring in the "excellent" 80–100 band**; TESS lower-limb scores correlate strongly with EORTC **QLQ-C30** physical (r = 0.74), role (r = 0.63) and social functioning (r = 0.62); a TESS threshold of **≥80** has been proposed for identifying at-risk patients ([Semin Radiat Oncol 2025, PMID 40812216](https://pubmed.ncbi.nlm.nih.gov/40812216/)). Separate series report mean QLQ-C30 global scores of 60 ± 24 and, in long-term survivors, MSTS 82.4 / QLQ-C30 79.8 ([PMC8460521](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8460521/)). The spread (60 vs 79.8) tracks time since treatment and demographic factors rather than histology.

---

## 4. Genetic / Molecular Information

### 4.1 Causal genes

**None in the Mendelian sense.** No causal gene is recorded in MONDO, Monarch, or Orphanet for MONDO:0002142, and there is no OMIM entry. UPS is defined by *genomic complexity without a defining driver*: the Cancers 2025 review states it is "the most morphologically and genetically heterogeneous form of soft tissue sarcoma," and that "owing to this extensive genetic heterogeneity, no UPS-specific therapeutic targets have yet been validated" ([Cancers 2025;17(22):3613, PMID 41300979, DOI 10.3390/cancers17223613](https://pmc.ncbi.nlm.nih.gov/articles/PMC12651473/)).

### 4.2 Recurrently altered genes (all **somatic**)

| Gene | HGNC symbol | Frequency | Variant class | Functional consequence |
|---|---|---|---|---|
| **TP53** | TP53 | **66–69%** (Zheng 2019); **~68%**, with LOH co-occurring in 63% (Steele 2019); 29% in UPS *of bone* (Ali 2019) | Missense, truncating, deletion + LOH | Loss of function (some missense are dominant-negative/GOF) |
| **ATRX** | ATRX | **31–38%** (Zheng 2019); **loss in 20–30%** (Cancers 2025); recurrent driver (Steele 2019) | Truncating, rearrangement (5/9 ATRX-rearranged samples showed chromothripsis) | Loss of function → ALT phenotype |
| **RB1** | RB1 | **25–31%** (Zheng 2019); 88% of RB1 events co-occur with LOH (Steele 2019) | Deletion, truncating | Loss of function → G1/S checkpoint failure |
| **CDKN2A** | CDKN2A | Recurrent mutation and deletion | Deletion/mutation | Loss of function → CDK4/6-RB axis release |
| **PTEN** | PTEN | **Truncating events in 10/52 (19%)** (Steele 2019); co-mutated with TP53 in **66.7%** of UPS vs 43.4% of other STS (Buchakjian 2017) | Truncating, deletion | Loss of function → PI3K/AKT/mTOR activation |
| **ATM** | ATM | Recurrent (Cancers 2025) | Inactivating | DNA damage response loss |
| **KMT2C** | KMT2C | **16%** (Zheng 2019) | Mutation | Chromatin/enhancer regulation loss |
| **MEN1** | MEN1 | **4/68 (6%)** — first report in sarcomas (Steele 2019) | Mutation | Loss of function |
| **MBD4** | MBD4 | Biallelic inactivation in 1 hypermutator — first in sarcoma (Steele 2019) | Biallelic inactivating | Base-excision repair failure → hypermutation |
| **IL7R** | IL7R | Amplification in **19%** (Zheng 2019) | CN gain | Gain of function (JAK/STAT) |
| **H3F3A, DOT1L** | H3-3A, DOT1L | Chromatin-remodelling genes mutated in **5/14 (36%)** of UPS of bone (Ali 2019) | Mutation | Epigenetic dysregulation |
| Others reported as drivers | ZFHX3, CSMD3, TRIO, CLTC, PDGFRB, ALK, PTCH1, RET | Variable | Mixed | ([Front Genet 2023;14:1109491, PMID 36873946](https://pmc.ncbi.nlm.nih.gov/articles/PMC9978151/)) |

**Variant classification (ACMG/AMP):** ACMG/AMP germline criteria are **not applicable** to the somatic events above; the appropriate framework is **AMP/ASCO/CAP tiering** for somatic variants. Germline TP53 variants in LFS families are classified under ACMG/AMP and curated in ClinVar/ClinGen — but that is the LFS entry, not MONDO:0002142. **Population allele frequencies (gnomAD) are not meaningful for these somatic events.**

**Somatic vs germline:** essentially **all** UPS-defining alterations are somatic. The germline contribution is confined to predisposition syndromes (TP53/LFS, RB1/hereditary retinoblastoma) — see §2.2.

### 4.3 Fusions (uncommon but present)

- **NTRK fusions** (TMTC–NTRK3, DCTN1–NTRK1, SARM1–NTRK1) — TRK-inhibitor actionable ([Cancers 2025, PMID 41300979](https://pmc.ncbi.nlm.nih.gov/articles/PMC12651473/)).
- **PRDM10 fusions** in ~5% of cases, associated with low-grade disease (same source).
- In UPS of bone: **8 somatic fusions** by RNA-seq, including **CLTC–VMP1** and **FARP1–STK24** ([J Pathol 2019;247(2):166-176, PMID 30281149](https://pubmed.ncbi.nlm.nih.gov/30281149/)).
- A novel **SPECC1L::TERT** fusion has been reported in oral UPS ([PMC12294534](https://pmc.ncbi.nlm.nih.gov/articles/PMC12294534/)).

### 4.4 Chromosomal abnormalities (a defining feature)

- **Complex karyotype with marked aneuploidy.** Chromosome counts range from **22 to 180** (near-haploid to hypo-octaploid); copy-number variations range from 2 to 168 per tumour ([Front Genet 2023, PMID 36873946](https://pmc.ncbi.nlm.nih.gov/articles/PMC9978151/)). Recurrent translocations reported include t(1;2), t(1;3), t(5;10), t(10;11).
- **Whole-genome duplication (WGD):** **≥1 WGD event in 89%** of undifferentiated sarcomas and **≥2 events in 19%**, against an average of ~37% across other cancer types ([Cancer Cell 2019;35(3):441-456.e8, PMID 30889380, PMC6428691](https://pmc.ncbi.nlm.nih.gov/articles/PMC6428691/)).
- **Pseudohaploidisation:** **27%** (14 tumours) showed >50% genome-wide LOH; three tumours exceeded **90% LOH** (near-genome-scale haploidy) — same source.
- **Chromothripsis:** reported in **25/38** undifferentiated sarcoma samples, averaging **4.3 chromosomes** affected (range 1–13); in polyploid giant cancer cells isolated from eight pleomorphic sarcomas, clonal chromothripsis-like events were found in 20–83% of PGCCs ([PGCC genomic landscape study, PMC13792744](https://pmc.ncbi.nlm.nih.gov/articles/PMC13792744)).
- **Recurrent arm-level events:** **deletion of 13q, particularly 13q14–21, is the single most frequent copy-number alteration in UPS**; additional gains at 1p, 5p, 7q, 17q, 20q and losses at 9p, 10q, 11q, 13q, 16q ([Cancers 2025, PMID 41300979](https://pmc.ncbi.nlm.nih.gov/articles/PMC12651473/)).
- **Focal CN events:** gains at **JUN, EGFR, CDK6**; losses at **WNT8B, RB1, PTEN** (Cancers 2025 and [Mol Oncol 2025, DOI 10.1002/1878-0261.70059](https://febs.onlinelibrary.wiley.com/doi/full/10.1002/1878-0261.70059)). On recurrence, new amplifications appear in **CDK6, FGF10, RICTOR** ([Cancer Genomics Proteomics 2019;16(3):221-228, PMID 31018952](https://pmc.ncbi.nlm.nih.gov/articles/PMC6542646/)).
- **Rearrangement and copy-number signatures:** five rearrangement signatures (USARC.RS1–5) and seven copy-number signatures (CNS1–7), with CNS7 (single WGD retaining heterozygosity) present in 67% of samples (Steele 2019).

### 4.5 Epigenetics

- **Methylation class:** "undifferentiated (pleomorphic) sarcoma, myxofibrosarcoma and a fraction of pleomorphic liposarcoma form a methylation class, providing evidence that these sarcoma subtypes fall into a morphologic continuum of a single entity" — from the DKFZ sarcoma methylation classifier ([Koelsche et al., Nat Commun 2021;12:498](https://www.nature.com/articles/s41467-020-20603-4)). In clinical validation of 426 independent sarcoma samples, **75% matched an established methylation class** at a score cut-off ≥0.9.
- **Histone marks:** myxofibrosarcoma, UPS and liposarcoma PDX models all show **over-methylated H3K4me3 and H3K9me3** relative to normal muscle ([PMC8569816](https://pmc.ncbi.nlm.nih.gov/articles/PMC8569816/)).
- **DNMT3B** is overexpressed and linked to adverse outcome in UPS ([Cancers 2025, PMID 41300979](https://pmc.ncbi.nlm.nih.gov/articles/PMC12651473/)).
- Methylation around **ITGA10** and **PPP2R2B** elements has been identified as an upstream regulator of Akt/mTOR signalling in this group.

### 4.6 Modifier genes
No validated severity-modifier genes were retrieved. The closest functional analogues are **prognostic** markers (AMPD2, DNMT3B, PRMT6, COL6A3, EGFR, p53 overexpression) described in §11.

---

## 5. Environmental Information

- **Environmental factors:** therapeutic **ionising radiation** (strongest, see §2.2); alkylating chemotherapy; occupational **vinyl chloride**, **phenoxy herbicides/chlorophenols**, and **dioxins (TCDD)** at the soft-tissue-sarcoma level. The radiation mechanism is explicitly stated as "double-stranded DNA damage caused by radiation, leading to genomic instability" ([Diagn Pathol 2024](https://diagnosticpathology.biomedcentral.com/articles/10.1186/s13000-024-01534-w)).
- **Lifestyle factors:** **No evidence retrieved** linking smoking, alcohol, diet, obesity or exercise to UPS risk. Record as not established.
- **Infectious agents:** **Not applicable.** No bacterial, viral, fungal or parasitic agent is implicated in UPS. (Contrast with Kaposi sarcoma/HHV-8 — HHV-8 immunostaining is in fact used as an *exclusion* marker in the UPS diagnostic panel, [Cureus 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12250404/).)

---

## 6. Mechanism / Pathophysiology

### 6.1 Ordered causal chain

**Branch A — sporadic (de novo) UPS, the dominant pathway**

1. An **early inactivating hit in *TP53* or *RB1*** (usually point mutation plus LOH, in a mesenchymal progenitor) **removes** the G1/S checkpoint and p53-dependent apoptotic response. *Demonstrated* — mutational timing models place these events before genome duplication (Steele 2019).
2. Loss of checkpoint control **permits** tolerance of mitotic errors; anaphase mis-segregation **leads to** large-scale loss of heterozygosity (in 27% of tumours, >50% of the genome). *Demonstrated by ploidy deconvolution; the mitotic mechanism itself is inferred.*
3. The resulting unstable, LOH-laden (sometimes near-haploid) genome is **rescued and stabilised by whole-genome duplication** — the central event, present in **89%** of tumours. *Demonstrated.* Steele et al.: "We identified whole genome duplication as a prevalent and pernicious force in USARC tumorigenesis."
4. In parallel or alternatively, **chromosomal micronucleation leads to chromothripsis** (25/38 samples; mean 4.3 chromosomes), generating massive clustered rearrangements in one catastrophic event. *Demonstrated.*
5. WGD and chromothripsis together **produce** the recurrent copy-number landscape: **13q14–21 deletion** (most frequent), **RB1/PTEN/CDKN2A loss**, and **JUN/EGFR/CDK6 gain**. *Demonstrated.*
6. **ATRX loss (20–30%) results in** failure of H3.3 chromatin deposition at telomeres, **causing alternative lengthening of telomeres (ALT)** — which **confers** replicative immortality without telomerase. *Demonstrated in this tumour family;* UPS "harbour early TP53 or RB1 mutations, whose unstable genomes are stabilised by whole genome doubling and show alternative lengthening of telomeres."
7. **PTEN truncation (19%) and NF1/STK11/TSC1 loss result in** constitutive **PI3K–AKT–mTOR** signalling; **CDK6/CCND1 gain plus CDKN2A/RB1 loss result in** unrestrained **cell-cycle entry**; **KRAS/PDGFRA/PDGFRB/KIT activation leads to** **RAS–MAPK** output. *Demonstrated at the genomic level; pathway activation partly inferred.*
8. **YAP1/WWTR1(TAZ) activation (Hippo pathway deregulation, reported in 50–60% of sarcomas) promotes** migration, invasion and VEGF/NF-κB output. *Demonstrated in model systems.*
9. The resulting cell is a **mesenchymal progenitor arrested in an undifferentiated state** — single-cell transcriptomics shows "UPS originates from mesenchymal stem cells (MSCs) and features undifferentiated subclusters." **This differentiation block is what produces the defining histology**: pleomorphic spindle-to-epithelioid cells with no lineage marker. *Demonstrated by scRNA-seq trajectory analysis.*
10. Tumour cells **recruit and polarise macrophages**, which **secrete TGF-β and IL-6**, **reinforcing** immune evasion and stromal remodelling; abundant **EGFR and VEGFR ligand–receptor interactions** drive autocrine/paracrine growth and angiogenesis. *Demonstrated by ligand–receptor inference + IHC (EGFR positive in 73%, 48/66).*
11. Infiltrative growth through fascia and muscle, plus neovascularisation, **leads to** the clinical mass, pain, and **haematogenous dissemination to lung** (lung = dominant metastatic site). *Demonstrated clinically.*

**Branch B — radiation-induced (secondary) UPS**

1'. Therapeutic ionising radiation **causes** clustered double-strand DNA breaks in in-field mesenchymal cells.
2'. Misrepair **produces** the same TP53-centred instability, **converging on step 2 above** after a latency of years to decades (7–25 years documented).

**Branch C — germline-predisposed UPS**

1''. A germline *TP53* (LFS) or *RB1* variant **means step 1 is already half-complete at conception**; a single somatic second hit **accelerates entry into** the chain at step 2. Radiation exposure in such a host **multiplies** this effect (the GxE interaction of §2.4).

**Branch D — hypermutator variant (~13–15% of tumours)**

1'''. Mismatch-repair deficiency (5 samples) or **biallelic MBD4 inactivation** (1 sample) **causes** a raised SNV burden, which **generates neoantigens**, which **leads to** interferon-γ-response and antigen-presentation gene expression, **associated with superior progression-free survival** — and, clinically, with checkpoint-inhibitor sensitivity. Steele et al.: *"15% of tumors exhibited raised mutational burdens that correlated with gene expression signatures of immune infiltration, and good prognosis."*

### 6.2 Component detail

**Molecular pathways (KEGG/Reactome-level):** cell cycle (TP53, RB1, CDKN2A, CDKN2B, CDK6, CDK8, CCND1); **PI3K–AKT–mTOR** (PTEN, NF1, STK11, TSC1, RICTOR, PIK3CA, AKT); **RAS–MAPK** (KRAS, PDGFRA/B, KIT); **Hippo/YAP1–TAZ**; **JAK–STAT** (phospho-STAT3 detected in **59.7%** of samples); **Hedgehog** and **Notch** (maintaining stem-like features); **Wnt** (inactivation associated with poor differentiation); **TGF-β**; **VEGF/angiogenesis** ([Cancers 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12651473/); [Front Genet 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC9978151/)).

**Suggested GO biological process terms:** cell cycle checkpoint signalling; DNA damage response, signal transduction by p53 class mediator; **telomere maintenance via recombination** (ALT) — related retrieved GO terms include GO:0048239 (negative regulation of DNA recombination at telomere), GO:0032211/GO:0032212 (regulation of telomere maintenance via telomerase), GO:1904357/GO:1904358 (regulation of telomere maintenance via telomere lengthening) ([OLS4 GO](https://www.ebi.ac.uk/ols4/api/search?q=telomere&ontology=go&rows=15&format=json)); mitotic chromosome segregation; epithelial-to-mesenchymal-like migration; macrophage activation; angiogenesis.

**Cellular processes:** cell-cycle dysregulation; apoptosis evasion; mitotic error/aneuploidy tolerance; replicative immortalisation via ALT; **polyploid giant cancer cell formation** (a documented reservoir of chromothriptic subclones); chronic macrophage-mediated inflammation.

**Protein dysfunction:** p53 — loss of function with **protein overexpression on IHC**, which is itself "associated with the recurrence, metastasis and poor prognosis" (Front Genet 2023); ATRX — loss of the ATRX/DAXX H3.3 chaperone complex at heterochromatin/telomeres; RB1 — loss of E2F sequestration; PTEN — loss of lipid phosphatase activity.

**Metabolic changes:** **No UPS-specific metabolomic study was retrieved.** The nearest evidence is sarcoma-wide: functional genomic screening identified **asparagine synthetase (ASNS) silencing as the strongest inhibitor of sarcoma growth**, nominating asparagine dependence as a metabolic vulnerability ([PMC4715014](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4715014/)). Treat as sarcoma-level, not UPS-validated.

**Immune system involvement:** UPS is among the **most immune-infiltrated sarcoma subtypes**. The sarcoma immune classification (SIC) defines five classes, with **class E characterised by B-cell-rich tertiary lymphoid structures** showing the best survival and the highest response to PD-1 blockade ([Petitprez et al., Nature 2020;577:556-560, PMID 31942077](https://www.nature.com/articles/s41586-019-1906-8)). "B cells are the strongest prognostic factor even in the context of high or low CD8+ T cells and cytotoxic contents"; responders had higher B-cell/TLS density and more memory B cells and plasma cells. Reported PD-L1 positivity in UPS ranges **23–73%** (MFS 16–35.6%); median TMB is low at **~2.2–2.5 mutations/Mb** ([Curr Treat Options Oncol 2025, PMID 40888855, DOI 10.1007/s11864-025-01349-x](https://pmc.ncbi.nlm.nih.gov/articles/PMC12511195/)).

**Tissue damage mechanisms:** direct infiltrative destruction of muscle, fascia and neurovascular structures (nerve invasion was the single most common structure involved, 12/27 cases in the Chen series); intratumoural **necrosis** (a scored component of FNCLCC grade); **haemorrhage**; pathological fracture in bone UPS.

**Biochemical abnormalities:** no enzyme deficiency, receptor channelopathy or metabolite marker defines UPS. The one biochemical oddity retrieved is **elevated FGF23 expression in UPS of bone**, proposed as a diagnostic IHC biomarker ([J Pathol 2019, PMID 30281149](https://pubmed.ncbi.nlm.nih.gov/30281149/); [Genes 2024;15(2):242](https://www.mdpi.com/2073-4425/15/2/242)).

### 6.3 Molecular profiling

**Transcriptomics / single-cell** — [Lu Y et al., *Oncogene* 2024;43:1801-1814, PMID 38459120, DOI 10.1038/s41388-024-03001-8](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE:%22Single-cell%20landscape%20of%20undifferentiated%20pleomorphic%20sarcoma%22&resultType=core&format=json). Abstract, verbatim excerpts:
> "...eight major cell clusters were identified through the RNA sequencing of 79,569 individual cells of UPS. UPS originates from mesenchymal stem cells (MSCs) and features undifferentiated subclusters."
> "...the fused cells were innovatively detected by expressing both monocyte/macrophage markers and other subcluster-associated genes."
> "...cellular interactions with epidermal growth factor receptor (EGFR) and vascular endothelial growth factor receptor (VEGFR) were abundant. Furthermore, 73% of patients with UPS (48/66) showed positive EGFR expression, which was associated with a poor prognosis. EGFR blockade with cetuximab inhibited tumor growth in a patient-derived xenograft model."

**Proteomics** — [Zheng B et al., *Genome Medicine* 2026, PMID 41862993, PMC13127049, DOI 10.1186/s13073-026-01626-w](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE:%22Proteomic%20landscape%20analysis%20of%20undifferentiated%20pleomorphic%20sarcoma%22&resultType=core&format=json). TMT proteomics on **80 UPS tumours and 28 matched adjacent non-tumour muscle** samples. Verbatim:
> "The UPS cohort was stratified into three molecular subtypes S-I, S-II, and S-III. S-I was characterized by the high expression of spliceosome-related proteins and protumor cytokines, and was associated with the lowest overall rate of survival. S-II was characterized with the highest ImmuneScore. S-III with the highest StromaScore had the best outcomes. Protein-based disease classification was better than the recommended AJCC staging system for UPS. PRMT6 protein was overexpressed, and associated with adverse outcomes. PRMT6 inhibitor significantly inhibited tumor growth in two patient-derived xenograft models... PAWR was negatively associated with UPS recurrence. Additionally, CD163 was a negative predictive marker for lung metastasis."
CD163⁺ macrophages displayed a phagocytic phenotype (CD163, MRC1, MERTK, C1QB high), enriched for endocytosis, phagocytosis and lysosome programmes.

**Spatial transcriptomics** — combined single-cell + spatial profiling identified **COL6A3** as expressed throughout UPS tumour specimens, with higher expression correlating with poorer overall and metastasis-free survival ([Mol Cancer 2024, DOI 10.1186/s12943-024-02168-8](https://molecular-cancer.biomedcentral.com/articles/10.1186/s12943-024-02168-8) — full text could not be fetched; abstract-level claim via search index).

**Comparative scRNA-seq of MFS vs UPS** (5 + 5 tumours) has been published, supporting the single-entity continuum ([Med Sci 2026, DOI 10.3390/medsci14010077](https://doi.org/10.3390/medsci14010077)).

**Functional genomics** — a tailored **in vivo CRISPR/Cas9 screen in mice** identified **BAP1** as a potent tumour suppressor whose mutation, combined with Trp53 loss, drives UPS formation ([PMID 42378032](https://pubmed.ncbi.nlm.nih.gov/42378032/)). **Metabolomics and lipidomics: no UPS-specific datasets retrieved.**

### 6.4 Cell types involved (Cell Ontology)

| Role | CL term (retrieved) |
|---|---|
| Putative cell of origin | **CL:0000134 — mesenchymal stem cell**; **CL:0008019 — mesenchymal cell** ([OLS4 CL](https://www.ebi.ac.uk/ols4/api/search?q=mesenchymal&ontology=cl&rows=12&format=json)) |
| Dominant TME effector | **CL:0000235 — macrophage**; **CL:0000890 — M2 macrophage**; **CL:0000863 — M1 macrophage** ([OLS4 CL](https://www.ebi.ac.uk/ols4/api/search?q=macrophage&ontology=cl&rows=12&format=json)) — CD163⁺ TAMs are the lung-metastasis-relevant subset |
| Favourable immune compartment | B cell / plasma cell within tertiary lymphoid structures (CL IDs not retrieved) |
| Cytotoxic compartment | CD8⁺ αβ T cell (CL ID not retrieved) |

---

## 7. Anatomical Structures Affected

### Organ level

- **Primary sites** (institutional series, n=100; [Cancer Manag Res 2019, PMID 31819633](https://pmc.ncbi.nlm.nih.gov/articles/PMC6885560/)): **extremities 55%**, **trunk 35%**, **retroperitoneum 9%**, other 1%. Within extremities, the **thigh** is the single most common site, followed by upper arm ([Cureus 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12250404/)).
- "The overwhelming majority originate from **deep soft tissue structures**" rather than bone (Cureus 2025).
- **Reported rarer primaries** (case-report-level, all retrieved): heart/intracardiac, anterior mediastinum, breast, adrenal gland, mandible and oral cavity, ethmoid sinus, intraventricular (CNS), chest wall.
- **Secondary organ involvement:** **lung is the dominant metastatic site** — 14 of 25 metastatic patients in the Chen series; "all patients with high-grade soft tissue sarcomas, including UPS, require staging with a chest CT scan due to the high propensity for pulmonary metastases."
- **Body systems:** musculoskeletal (primary), respiratory (metastatic), peripheral nervous (invasion — nerve was the most commonly invaded structure, 12/27), cardiovascular (hypervascular tumours; intracardiac primaries), gastrointestinal/genitourinary (retroperitoneal disease requiring nephrectomy).

### UBERON terms (retrieved)

- **UBERON:0003693 — retroperitoneal space**; UBERON:0010411 — retroperitoneal fat pad; UBERON:0035371 — retroperitoneal lymph node ([OLS4 UBERON](https://www.ebi.ac.uk/ols4/api/search?q=retroperitoneal&ontology=uberon&rows=12&format=json))
- Thigh/upper-leg structures: **UBERON:0000376 — hindlimb stylopod**; UBERON:0004252 — hindlimb stylopod muscle; UBERON:0001377 — quadriceps femoris; UBERON:0004262 — upper leg skin; UBERON:0000981 — femur ([OLS4 UBERON](https://www.ebi.ac.uk/ols4/api/search?q=thigh&ontology=uberon&rows=12&format=json))
- UBERON IDs for *connective tissue*, *skeletal muscle tissue*, *lung* and *subcutaneous tissue* were **not retrieved** (multi-term query failure) and are deliberately not supplied from memory.

### Tissue and cell level

Connective tissue and skeletal muscle of deep soft-tissue compartments; subcutaneous tissue in the superficial variant; bone (UPS of bone, a distinct and rarer presentation with its own genomic profile). Cell populations: undifferentiated mesenchymal/MSC-derived tumour cells, CD163⁺ and M2-polarised tumour-associated macrophages, B cells/plasma cells in TLS, CD8⁺ T cells, endothelial cells (VEGFR-rich interactions), and **polyploid giant cancer cells**.

### Subcellular level

**Nucleus** (chromosome missegregation, chromothripsis, WGD); **chromosome, telomeric region** (ATRX loss → ALT); **mitotic spindle/centrosome** (inferred, from the anaphase mis-segregation model); plasma membrane receptor tyrosine kinases (EGFR, VEGFR, PDGFRA/B, KIT); lysosome/phagosome (enriched in CD163⁺ TAMs). GO Cellular Component IDs were not retrieved and are not supplied.

### Localisation / lateralisation

Characteristically a **solitary, unilateral, deep mass**; no lateralisation preference was retrieved. Multifocality is exceptional (one canine case report describes multiple UPS with extradural involvement). Radiation-induced UPS is **localised to the prior radiotherapy field** by definition — a de facto anatomical signature.

---

## 8. Temporal Development

### Onset
- **Age:** adult-onset, "most commonly during the sixth and seventh decades of life"; "typically occurs in individuals older than 50"; SEER shows incidence rising **linearly with age**. Institutional median age **58.5 years (range 15–85)**. UPS is rare but not absent in adolescents.
- **Onset pattern:** **insidious to subacute**. Classic history is a painless enlarging deep mass that becomes painful — in the Cureus case, progressive enlargement over three months, initially misdiagnosed as haematoma. This misdiagnosis-as-haematoma pattern is a recognised diagnostic trap.
- Radiation-induced UPS: onset after a **latency of ~7–25+ years** from radiotherapy.

### Progression
- **Staging:** **AJCC 8th edition** for trunk/extremity STS, which adopted **FNCLCC grading** (differentiation + mitotic activity + necrosis; grade 1 = low, grades 2–3 = high). **T1 ≤5 cm; T2 >5–10 cm; T3 >10–15 cm; T4 >15 cm.** Stage grouping: G1/GX T1 = IA; G1/GX T2–T4 = IB; G2/G3 T1 = II; G2/G3 T2 = IIIA; G2/G3 T3–T4 = IIIB; **N1 or M1 = Stage IV** ([Pathology Outlines, Soft Tissue Staging](https://www.pathologyoutlines.com/topic/softtissuestaging.html); [JJCO 2019;49(2):103](https://academic.oup.com/jjco/article/49/2/103/5179391)).
- In practice UPS presents late and high-grade: in the Chen series **54% were stage III/IV** and 55/100 were FNCLCC G3.
- **Progression rate:** rapid for a solid tumour. One review states metastasis is present at diagnosis in **30–50%** of cases ([Cureus 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12250404/)) — this is higher than registry-based series suggest and likely reflects referral-centre case mix; I flag the discrepancy rather than reconciling it.
- **Course:** **progressive**, not episodic or relapsing-remitting. Disease-free intervals after resection are followed by local recurrence (40% in Chen et al.) and/or distant relapse (25%, lung-predominant).
- **Duration:** not self-limiting. Either cured by complete resection or progressive to death; survivors carry permanent functional sequelae.

### Patterns
- **Remission is treatment-induced only.** No spontaneous regression is documented.
- **Critical intervention window:** the period between first presentation and definitive surgery. Two retrieved facts define it: (i) an R0 wide excision by a sarcoma-trained surgeon is the single modifiable determinant of local control (ESMO 2021); (ii) adding neoadjuvant pembrolizumab to preoperative radiotherapy improves 2-year DFS (68% vs 52%, SU2C-SARC032) — i.e. the preoperative window is now a therapeutic opportunity, not merely a logistical delay. Biopsy before definitive surgery (never excisional "shelling out") is essential; the Cureus case illustrates the harm of treating a sarcoma as a haematoma.
- **Surveillance window:** recurrences cluster in the first 2–3 years, driving the NCCN schedule in §10/§13.

---

## 9. Inheritance and Population

### Epidemiology

**Incidence (US SEER 2000–2020, 22 registries; [Sarcoma 2024, PMID 39502684, DOI 10.1155/2024/6735002](https://pmc.ncbi.nlm.nih.gov/articles/PMC11537747/)):**

| Definition (ICD-O-3 codes) | Crude incidence (2016–2020, /100,000) | Age-adjusted | % of all STS |
|---|---|---|---|
| **1** — MFH only (8830) | 0.06 | **0.05** | 1.8% |
| **2** — + fibrosarcoma variants (8810, 8811, 8813, 8840) | 0.38 | **0.34** | 11.2% |
| **3** — + sarcoma NOS (8800) | 0.67 | **0.61** | 20.0% |

**Trends 2000 → 2020** (stable 2000–2004 then steeply declining): Definition 1, 0.51 → 0.04; Definition 2, 0.69 → 0.33; Definition 3, 0.97 → 0.55 per 100,000. **Interpretation matters here:** this decline almost certainly reflects **diagnostic reclassification** — as immunohistochemistry and molecular testing reassign former "MFH" cases to specific sarcoma types — rather than a true fall in disease burden. The authors' own conclusion is that the lack of designated UPS codes complicates estimation and that improved diagnostic guidelines need broader implementation.

**Relative frequency:** UPS accounts for **5–10% of adult soft-tissue sarcomas** (multiple reviews), is described as the **4th most common STS subtype**, and in one SEER tabulation was the **second most prevalent STS after leiomyosarcoma, at 17.1% of 26,758 cases**. UPS accounts for roughly **1% of all malignancies** ([Cureus 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12250404/)). **Prevalence (point prevalence per 100,000) was not retrievable** — Orphanet's retrieved record contains no prevalence class.

### For genetic etiology
- **Inheritance pattern: not applicable.** UPS is a somatic, non-heritable neoplasm. There is no OMIM entry, no inheritance annotation in the retrieved Orphanet record, and no gene association in Monarch.
- **Penetrance, expressivity, anticipation, germline mosaicism, consanguinity, carrier frequency, founder effects: all not applicable** to MONDO:0002142 itself. These parameters belong to the predisposition syndromes (Li-Fraumeni / heritable TP53-related cancer syndrome; hereditary retinoblastoma) for which UPS is a component tumour. In LFS the relevant figure is a lifetime cancer risk ≥70% (men) / ≥90% (women), with STS in ~27%.

### Population demographics
- **Sex ratio:** male-predominant. "Male incidence rates were significantly higher than female incidence rates" (SEER); institutional series 60:40 (M:F ≈ **1.5:1**). One review reports no significant gender predilection — so the effect is real but modest.
- **Race/ethnicity:** in SEER, "White males being affected more frequently than Black males."
- **Age distribution:** incidence increases linearly with age; peak 6th–7th decades; median 58.5 years in a 100-patient series (range 15–85).
- **Geographic distribution:** **No endemic clustering was retrieved.** UPS is reported worldwide. Apparent geographic variation in reported incidence is dominated by coding and diagnostic-practice differences (see the three-definition problem above).
- **Geographic distribution of specific variants:** not applicable (somatic).

---

## 10. Diagnostics

### Clinical tests

**Biopsy and histopathology (the diagnostic cornerstone).** Core-needle or incisional biopsy before definitive surgery. Microscopy shows **pleomorphic spindle-to-epithelioid cells in a storiform or fascicular growth pattern**, with "irregular and hyperchromatic nuclei, and atypical mitoses," and — critically — **no osteoid or cartilage matrix production** ([Cureus 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12250404/)). For UPS **of bone**, the WHO essential criteria are: compatible imaging; pleomorphic spindle/epithelioid cells in storiform or fascicular pattern; no malignant cartilage or bone produced by tumour cells; no specific line of differentiation ([Pathology Outlines, bone UPS](https://www.pathologyoutlines.com/topic/boneMFH.html?mobile=off)).

**Immunohistochemistry — an exclusion panel, not a confirmation panel.**
- *Typically positive:* **vimentin** (diffuse, strong); **CD10** commonly positive. Neither is specific.
- *Must be negative (exclusionary):* **desmin, smooth muscle actin, h-caldesmon** (excludes leiomyosarcoma/pleomorphic rhabdomyosarcoma); **S100, SOX10** (excludes melanoma, MPNST, liposarcoma); **pancytokeratin** (excludes sarcomatoid carcinoma); **CD34, nuclear STAT6** (excludes solitary fibrous tumour); **CD31, ERG** (excludes angiosarcoma); **CD45, PAX5, MUM1, CD138** (excludes haematolymphoid); **HHV8** (excludes Kaposi); **ALK1**, **SATB2**.
- **MDM2 and CDK4** are usually negative; **MDM2 amplification (by FISH) points to dedifferentiated liposarcoma rather than UPS** — the single most important molecular discriminator, especially for intra-abdominal/retroperitoneal and intrathoracic tumours.
- In UPS of bone, **FGF23** is a candidate positive diagnostic marker ([Genes 2024;15(2):242](https://www.mdpi.com/2073-4425/15/2/242)).

**Imaging.**
- **MRI** is mandatory for extremity lesions: a large, often well-circumscribed, heterogeneous soft-tissue mass; **T1 intermediate/iso-intense to muscle, T2 high signal**, with variable enhancement reflecting necrosis, haemorrhage or myxoid change. "Osteolytic features, cortical destruction, and calcifications are uncommon unless secondary local bone invasion has occurred." Diffusion-weighted and subtraction sequences distinguish viable tumour from haemorrhagic/necrotic areas ([Cureus 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12250404/)).
- **CT:** large, irregular, hypoattenuating masses — the primary modality for retroperitoneal/intracavitary disease.
- **Chest CT is mandatory for staging** in all high-grade STS (class I NCCN recommendation).
- **¹⁸F-FDG PET/CT:** selective — identifies metabolically active/necrotic regions of high-grade sarcoma, assesses systemic burden, suspected multifocality, and treatment response; not routine ([PMC6086048](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6086048/)).
- **Angiography** may show hypervascularity (anterior tibial artery feeders in the Cureus case).

**Laboratory tests and biomarkers.** There is **no diagnostic blood test, serum biomarker, or circulating marker for UPS.** No FDA-cleared biomarker was retrieved. Constitutional findings (fever, weight loss) are non-specific. **Functional tests and electrophysiology have no diagnostic role.**

### Genetic / molecular testing

- **Recommended approach:** molecular testing in UPS is used **to exclude specific entities**, not to confirm UPS. The essential tests are **MDM2/CDK4 FISH** (dedifferentiated liposarcoma) and fusion testing where morphology raises a translocation-associated sarcoma.
- **DNA methylation profiling** is the most consequential recent addition: the DKFZ sarcoma classifier assigns 75% of clinical sarcoma samples to an established methylation class at score ≥0.9 ([Koelsche et al., Nat Commun 2021;12:498](https://www.nature.com/articles/s41467-020-20603-4); independent validation [PMID 33949149](https://pubmed.ncbi.nlm.nih.gov/33949149/); [Charité real-world experience, PMC9667620](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9667620/)). Because UPS/MFS/some pleomorphic liposarcoma share one methylation class, the classifier **cannot separate UPS from MFS** — which is itself the biological finding.
- **Targeted NGS panels** (e.g. 466-gene panel) detect TP53/ATRX/RB1 and identify targetable alterations in a minority ([PMID 31018952](https://pmc.ncbi.nlm.nih.gov/articles/PMC6542646/)). **RNA-seq/fusion panels** detect the rare NTRK and PRDM10 fusions — clinically important because NTRK fusions are drug-actionable.
- **WES/WGS:** research-grade, not routine clinical practice for UPS.
- **Karyotyping / chromosomal microarray:** will show complex, non-recurrent aneuploidy — informative for confirming genomic complexity (versus a simple-karyotype sarcoma) but not diagnostic of UPS per se.
- **Germline testing:** indicated when family or personal history suggests **Li-Fraumeni syndrome** (germline TP53) or hereditary retinoblastoma (germline RB1) — per the GENTURIS component of the ESMO–EURACAN–**GENTURIS** guideline ([Ann Oncol 2021;32(11):1348-1365, PMID 34303806](https://pubmed.ncbi.nlm.nih.gov/34303806/?otool=bibsys)).
- **Mitochondrial DNA testing and repeat-expansion testing: not applicable.**
- **Liquid biopsy:** no validated UPS application retrieved.

### Clinical criteria and differential diagnosis

**Diagnostic criteria:** WHO 2020 — a high-grade pleomorphic sarcoma with **no identifiable line of differentiation after adequate sampling and comprehensive IHC/molecular work-up**. "Definitive diagnosis relies on a process of exclusion, necessitating adequate tissue sampling and comprehensive immunohistochemical analysis."

**Differential diagnosis** (with the distinguishing feature):

| Alternative | Distinguishing feature |
|---|---|
| Dedifferentiated liposarcoma | **MDM2/CDK4 amplification and IHC positivity** |
| Pleomorphic leiomyosarcoma | Desmin, SMA, h-caldesmon positive |
| Pleomorphic rhabdomyosarcoma | Desmin, myogenin, MyoD1 positive |
| Pleomorphic liposarcoma | Lipoblasts; shares methylation class with UPS |
| MPNST | S100/SOX10 (patchy), H3K27me3 loss, NF1 context |
| Sarcomatoid carcinoma | Pancytokeratin positive |
| Melanoma | S100/SOX10/HMB45 positive |
| Angiosarcoma | CD31, ERG positive |
| Solitary fibrous tumour | CD34, nuclear STAT6 positive |
| Osteosarcoma | Malignant osteoid produced by tumour cells; SATB2 |
| Myxofibrosarcoma | Myxoid stroma, curvilinear vessels — but **molecularly indistinguishable** from UPS |
| Atypical fibroxanthoma / pleomorphic dermal sarcoma | Superficial/dermal, similar methylation and CN phenotype ([PMC6375211](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6375211/)) |
| **Haematoma / abscess / AVM** | The clinical, not pathological, trap — explicitly the misdiagnosis in the Cureus case |

### Screening
**No population screening exists or is recommended for UPS.** It is too rare and lacks a screening-amenable precursor. Screening applies only to **predisposed individuals**: LFS surveillance protocols and retinoblastoma-survivor follow-up (see §13).

---

## 11. Outcome / Prognosis

### Survival and mortality

Reported survival varies substantially with cohort composition and the definition used — I give the retrieved figures with their sources rather than averaging them:

| Source | Cohort | Survival |
|---|---|---|
| [Cancer Manag Res 2019, n=100, PMID 31819633](https://pmc.ncbi.nlm.nih.gov/articles/PMC6885560/) | Large institution; 54% stage III/IV; 48% recurrent at presentation | **5-yr OS 53%**; 5-yr local-recurrence-free survival 55%; 5-yr metastasis-free survival 70% |
| [Cureus 2025, PMID 40656315](https://pmc.ncbi.nlm.nih.gov/articles/PMC12250404/) | Review | **38.3% 5-yr; 30.5% 10-yr** |
| SEER-based reviews (via [nomogram literature](https://pmc.ncbi.nlm.nih.gov/articles/PMC8377322/)) | Registry | 5-yr OS range **53–68%**; one SEER tabulation 76% (1131/1487); an Italian series 71% (319/450) |

The spread (38% to 76%) is real and reflects stage mix, primary vs recurrent presentation, and — importantly — whether low-grade "sarcoma NOS" cases are swept into the UPS definition. **For a knowledge base, the defensible statement is: 5-year overall survival approximately 50–70% for resected localised disease, substantially worse for recurrent, large, deep, retroperitoneal, or metastatic disease.**

**Mortality is predominantly disease-specific**, driven by pulmonary metastasis. No UPS-specific GBD/CDC mortality figures were retrieved.

### Disease course and complications
- **Local recurrence: 40%** in the Chen series; reported ranges of 13–42% (and 19–31% in other summaries) across the literature.
- **Distant metastasis: 25%** in the Chen series (lung in 14/25); reported ranges 31–35%.
- **Metastasis at diagnosis: 30–50%** per the Cureus review (flagged above as likely referral-biased).
- Complications: wound complications after preoperative radiotherapy (quantified as significantly higher than postoperative RT in the randomised trial); nerve sacrifice and permanent neurological deficit; limb functional loss; need for free-flap reconstruction and skin grafting; organ loss in retroperitoneal disease (e.g. total nephrectomy); pathological fracture in bone UPS; intratumoural haemorrhage.
- **Recovery potential:** complete R0 excision of a localised tumour offers cure. Untreated or incompletely excised disease progresses relentlessly. Rehabilitation recovers substantial but not complete function (TESS ~82 mean).

### Prognostic factors (independent, multivariate — Chen et al. 2019)
- **Overall survival:** tumour presentation (primary vs recurrent), tumour size, structures involved.
- **Local recurrence:** age, resection quality (R0 vs R1/R2), tumour grade.
- **Metastasis:** tumour depth.

Additional retrieved prognostic factors: age >60 (adverse outcomes, mortality, local recurrence); size >5 cm (recurrence) and >7 cm (mortality); extension beyond subcutaneous fat (higher recurrence and lymphovascular metastatic potential); secondary (radiation-induced) UPS worse than primary ([Cureus 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12250404/)); infiltrative growth pattern; positive margins; high TAM infiltration (unless PD-L1⁺); TP53 mutation with p53 overexpression; elevated HIF-1α ([Front Genet 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC9978151/)).

### Prognostic biomarkers (molecular)
- **Favourable:** raised mutational burden with interferon-γ/antigen-presentation signature (~15% of tumours, better PFS, Steele 2019); **B-cell-rich TLS / sarcoma immune class E** (Petitprez, Nature 2020); proteomic subtype **S-III** (highest StromaScore); **PAWR** (inversely associated with recurrence); **CD163** (negative predictive marker for lung metastasis); phospho-STAT3.
- **Adverse:** **EGFR positivity (73%, 48/66)**; **PRMT6** overexpression; **COL6A3** high expression; **AMPD2** high expression; **DNMT3B** overexpression; proteomic subtype **S-I** (spliceosome/pro-tumour cytokine high, worst OS).
- **Prognostic models:** **Sarculator** extremity-STS nomogram — C-indices **0.72 (5-yr OS)** and **0.73 (10-yr OS)**, 0.72 for distant metastasis cumulative incidence, in a nine-institution US validation of resected primary extremity STS ([Ann Surg Oncol 2022, PMID 35015183](https://pubmed.ncbi.nlm.nih.gov/35015183/)). UPS-specific SEER nomograms report AUCs of **0.785/0.795** (3-/5-yr OS, training) and **0.814/0.812** (validation), outperforming AJCC staging ([PMID 34405711](https://pubmed.ncbi.nlm.nih.gov/34405711/); [PMID 36109828](https://pubmed.ncbi.nlm.nih.gov/36109828/)). The Genome Medicine proteomic classifier likewise "was better than the recommended AJCC staging system for UPS."

---

## 12. Treatment

### 12.1 Surgery — the curative modality

**Wide en-bloc excision with R0 margins, performed by a sarcoma-trained surgeon**, is the standard for all localised adult-type STS ([ESMO–EURACAN–GENTURIS 2021, Ann Oncol 32:1348-1365, PMID 34303806](https://www.annalsofoncology.org/article/S0923-7534(21)02184-0/fulltext)). Limb-sparing surgery is achievable in most extremity cases; margin width recommendations in the UPS literature range from 2–10 mm minimum negative margin, with some series favouring ≥2.5 cm. Reconstruction (free flap, skin graft) is frequently required. *NCIT clinical-intervention terms: surgical resection / wide local excision (specific NCIT IDs not retrieved).*

### 12.2 Radiotherapy

Perioperative external-beam radiotherapy is standard for high-grade deep extremity tumours. The defining randomised evidence: **preoperative versus postoperative radiotherapy** ([O'Sullivan et al., Lancet 2002;359:2235-41, PMID 12103287](https://pubmed.ncbi.nlm.nih.gov/12103287/)) — preoperative RT carries a **greater risk of wound complications**, while overall survival was slightly better with preoperative treatment; the choice "should take into account the timing of surgery and radiotherapy, and the size and anatomical site of the tumour." Contemporary preoperative dosing used in trials is **50 Gy in 25 fractions**. *Note the iatrogenic loop: radiotherapy both treats UPS and causes a minority of UPS (§2.2).*

Emerging: **DNA methylation and copy-number profiling to predict radiotherapy response** in myxofibrosarcoma/undifferentiated STS ([PMID 41610211](https://pubmed.ncbi.nlm.nih.gov/41610211/)).

### 12.3 Systemic chemotherapy

| Regimen | Evidence | Outcome |
|---|---|---|
| **Doxorubicin** (± ifosfamide), first line | [EORTC 62012, Lancet Oncol 2014](https://www.thelancet.com/journals/lanonc/article/PIIS1470-2045(14)70063-4/fulltext); 455 patients, 38 hospitals, 10 countries | Median OS **12.8 mo (doxorubicin) vs 14.3 mo (dox+ifosfamide)**, HR 0.83, **p=0.076 (NS)**; median PFS **4.6 vs 7.4 mo**, HR 0.74, p=0.003. Conclusion: combination **not** supported "unless the specific goal is tumour shrinkage" |
| **Neoadjuvant epirubicin + ifosfamide** vs histotype-tailored (gemcitabine+docetaxel for UPS) | **ISG-STS 1001** (Gronchi et al.), ISG/GEIS/FSG/PSG, phase 3 | Standard regimen **superior**: 5-yr OS **75.7% vs 65.9%, p=0.02**. **Gemcitabine–docetaxel is therefore NOT the preferred neoadjuvant regimen for UPS** |
| **Gemcitabine + docetaxel**, later line | SARC002 and retrospective series | UPS ORR **23.1%** (SARC002); combination vs gemcitabine alone 16% vs 8%; retrospective UPS ORR 15.0% (3/20); with bevacizumab, UPS 45% (5/11) |
| **Pazopanib** (multi-TKI), ≥2nd line, non-adipocytic | [PALETTE, Lancet 2012](https://www.thelancet.com/journals/lanonc/article/PIIS1470-2045(14)70063-4/fulltext) / [EORTC summary](https://www.eortc.org/blog/2012/05/16/targeted-therapy-with-pazopanib-prolongs-progression-free-survival-in-advanced-soft-tissue-sarcoma-the-lancet/) | Median PFS **4.6 vs 1.6 mo** (HR 0.31, p<0.0001); OS 12.5 vs 10.7 mo (HR 0.86, **p=0.25, NS**). UPS is eligible (non-adipocytic) |
| **Trabectedin** | FDA-approved 23 Oct 2015 | **Only for liposarcoma/leiomyosarcoma** after an anthracycline — **UPS is not within the FDA label**, though ESMO lists trabectedin as an option in later lines for advanced STS |
| **Eribulin** | FDA 2016 | **Liposarcoma only** — not UPS |
| **Anlotinib** | Reported in [Front Genet 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC9978151/) | Refractory UPS: 12-week PFS rate **58%**, median PFS **4.1 mo**, median OS **11 mo** |
| **Olaratumab + doxorubicin** | **ANNOUNCE, JAMA 2020;323(13):1266-1276** | **Negative** — no OS benefit; accelerated approval withdrawn, drug removed from market. Include as a cautionary precedent against single-arm phase 2 extrapolation in sarcoma |

*NCIT terms retrieved:* **NCIT:C456 — Doxorubicin**; NCIT:C1326 — Doxorubicin Hydrochloride ([OLS4 NCIT](https://www.ebi.ac.uk/ols4/api/search?q=doxorubicin&ontology=ncit&rows=12&format=json)); **NCIT:C106432 — Pembrolizumab** ([OLS4 NCIT](https://www.ebi.ac.uk/ols4/api/search?q=pembrolizumab&ontology=ncit&rows=8&format=json)). NCIT IDs for ifosfamide, gemcitabine, docetaxel, pazopanib, trabectedin, nivolumab and ipilimumab were **not retrieved** and are not supplied from memory.

### 12.4 Immunotherapy — the area of greatest change, and where UPS is an outlier

UPS is **one of the most checkpoint-responsive sarcoma subtypes**. Retrieved trial data:

| Trial | Regimen | UPS result |
|---|---|---|
| **SARC028** (NCT02301039), phase 2, [Lancet Oncol 2017](https://www.thelancet.com/journals/lanonc/article/PIIS1470-2045(17)30624-1/abstract) | Pembrolizumab monotherapy | **4/10 (40%) objective response** in the original cohort — highest of any subtype (vs liposarcoma 2/10, synovial 1/10; overall STS 7/40 = 18%). **Expanded cohort: 23% ORR (9/40)** |
| **Alliance A091401**, phase 2 | Nivolumab vs nivolumab + ipilimumab | Overall ORR 5% (nivo) vs 16% (combo). **UPS: 28.6% with combo vs 7.7% with nivo alone** (one report); the 2025 review tabulates UPS combo ORR at **16.6%** and nivolumab monotherapy UPS/MFS ORR at **0%** — figures differ by cohort/analysis and both are reported here |
| **PEMBROSARC**, TLS-selected cohort | Pembrolizumab + cyclophosphamide | **30% ORR overall in TLS-selected STS vs 2.4% unselected** — but **0% in the UPS/MFS subset** of that cohort |
| **SAINT**, phase I/II | Nivolumab + ipilimumab + trabectedin | **UPS 22.2%; MFS 50%** |
| Liu et al., phase 2 | Sintilimab + doxorubicin + ifosfamide | **UPS 65% ORR (13/20)** |
| Livingston et al., phase 2 | Pembrolizumab + doxorubicin | **UPS 100% (4/4 partial responses)** — very small n |
| Roland et al. (NCT03307616), phase 2 | Nivolumab ± ipilimumab + radiotherapy | 20% imaging response but **89% pathological response** |
| Cho et al., phase 2 | Durvalumab + pazopanib | **UPS 75% ORR (3 PR)**; B-cell infiltration correlated |
| **SU2C-SARC032** (NCT03092323), **randomised phase 2, [Lancet 2024;404(10467):2053-2064](https://clinicaltrials.gov/study/NCT03092323)** | Neoadjuvant pembrolizumab + 50 Gy/25 fx RT + surgery vs RT + surgery, stage III extremity UPS/dedifferentiated liposarcoma; **143 randomised** | **2-year DFS 68% vs 52%** — improved DFS. **Grade ≥3 AEs 56% vs 31%** |

**Biomarkers for ICI in UPS** ([Curr Treat Options Oncol 2025, PMID 40888855](https://pmc.ncbi.nlm.nih.gov/articles/PMC12511195/)): TMB is low (~2.2–2.5 mut/Mb) and "does not appear to be a clinically useful biomarker"; PD-L1 positivity (23–73% in UPS) correlates with response (p=0.02) but "alone does not appear to be a clinically useful biomarker"; **TLS is the most promising single biomarker** yet performed poorly in the UPS/MFS subset of PEMBROSARC; a machine-learning **"Sarcoma Ecotype 3" (SE3)** signature outperformed PD-L1 and TLS individually. The review's conclusion is that **"singular biomarkers such as TLS may prove inadequate"** and panels are needed. Ongoing: **NCT06422806**, phase 3 pembrolizumab + doxorubicin vs doxorubicin.

### 12.5 Targeted and investigational therapies

- **ABBV-085** — anti-**LRRC15** antibody–drug conjugate (humanised IgG1 + MMAE via valine–citrulline linker). First-in-human phase 1: 85 enrolled, 45 at the 3.6 mg/kg expansion dose including **10 UPS**; **20% ORR** in the osteosarcoma/UPS group, 4 confirmed partial responses, median duration of response **8 months (range 4–15)**; safe and tolerable at 3.6 mg/kg q14d ([Clin Cancer Res 2021;27(13):3556](https://aacrjournals.org/clincancerres/article/27/13/3556/671467/First-in-Human-Phase-I-Study-of-ABBV-085-an)).
- **NTRK inhibitors** — standard of care for the rare **NTRK-rearranged** UPS; ESMO notes they "can also be considered preoperatively, when cytoreduction can improve morbidity and function."
- **EGFR blockade (cetuximab)** — inhibited tumour growth in a UPS patient-derived xenograft; rational given 73% EGFR positivity (Oncogene 2024). **Preclinical only.**
- **PRMT6 inhibition** — significantly inhibited growth in two UPS PDX models (Genome Medicine 2026). **Preclinical.**
- **Other preclinical leads** (Cancers 2025): SKP2 inhibition via pevonedistat; HSP90 inhibition; dual PI3K/mTOR plus anti-IGF1R; endosialin/CD248 (ontuxizumab); PLOD2 (HIF-1α-dependent); NTSR1; FGF23 antibodies; PI3K/mTOR agents BKM120, BEZ235.
- **Cell therapy:** CAR-T directed at EGFR and IGF1R, plus TCR-T and TIL approaches, are at preclinical/early-trial stage (trials NCT04052334, NCT03725605 cited in the Front Genet review). **No approved cell or gene therapy exists for UPS.**
- **Gene therapy / RNA therapeutics: none in clinical use or trial for UPS** in anything retrieved.

### 12.6 Pharmacogenomics
No UPS-specific pharmacogenomic guidance was retrieved. The relevant general considerations (anthracycline cardiotoxicity pharmacogenetics, DPYD, UGT1A1) are not UPS-specific and I found no CPIC/PharmGKB UPS entry.

### 12.7 Supportive, rehabilitative and treatment strategy

- **Supportive care:** pain control, wound management after preoperative RT, nutritional support, management of chemotherapy toxicity. No UPS-specific guideline retrieved.
- **Rehabilitation:** physiotherapy and occupational therapy after limb-salvage surgery — the TESS/QLQ-C30 data in §3.3 indicate most patients regain good function, with a TESS threshold ≥80 proposed to trigger early intervention in those falling below.
- **Treatment algorithm (synthesised from retrieved guidelines):** biopsy → MRI (primary) + chest CT (staging) → multidisciplinary sarcoma centre review → localised disease: ± neoadjuvant anthracycline+ifosfamide and/or preoperative RT (consider adding pembrolizumab per SU2C-SARC032 for stage III extremity UPS) → wide R0 excision → adjuvant RT if not given preoperatively → surveillance. Advanced/metastatic: anthracycline-based first line → pazopanib or gemcitabine–docetaxel or ICI-containing combination in later lines; NTRK inhibitor if fusion-positive.
- **Combination therapy** is where the field is moving: ICI + radiotherapy and ICI + chemotherapy show the strongest UPS signals; ICI monotherapy is less reliable.
- **Personalised medicine:** currently limited to (i) NTRK fusion detection, (ii) immune-microenvironment stratification (TLS/SE3/sarcoma immune class), and (iii) emerging proteomic (S-I/II/III) and methylation classification. The Cancers 2025 review is blunt: **immune checkpoint inhibitors "are the only validated targeted therapy for UPS."**

---

## 13. Prevention

- **Primary prevention:** **none exists for sporadic UPS.** There are no modifiable lifestyle risk factors established (§5), no vaccine, and no chemoprophylaxis. The only genuinely preventive levers retrieved are (a) **minimising unnecessary therapeutic radiation exposure**, particularly in hosts with germline TP53 or RB1 defects, and (b) **occupational control of vinyl chloride, phenoxy herbicide and dioxin exposure** — both of which are STS-level, population-scale measures rather than UPS-specific programmes.
- **Immunisation: not applicable** — no infectious etiology.
- **Secondary prevention / screening:** **no population screening programme exists or is justified** — UPS is far too rare (age-adjusted incidence ≤0.61/100,000 even on the most inclusive definition) and has no detectable precursor lesion. The practical secondary-prevention measure is **clinical vigilance for an enlarging deep soft-tissue mass**, with referral to a sarcoma centre before any surgical intervention — the Cureus case (three months of growth managed as a haematoma) is the archetype of what goes wrong without it.
- **Surveillance of treated patients (tertiary prevention)** — per NCCN-aligned practice: stage I tumours, physical examination every **3–6 months for 2 years, then annually**; **stage II–IV, every 2–6 months for 2–3 years, then every 6 months for 2 years, then annually**, with chest imaging given the pulmonary metastatic propensity.
- **Genetic screening and counselling:** indicated for suspected **Li-Fraumeni syndrome** — germline TP53 testing, cascade testing of relatives, and enrolment in LFS surveillance; and for hereditary retinoblastoma survivors, who carry an STS SIR of ~203 and in whom second non-ocular malignancy is the leading cause of death. The ESMO guideline is co-badged with **GENTURIS**, the European genetic tumour-risk syndromes network, reflecting this. Prenatal/preimplantation testing is a consideration for known germline TP53 or RB1 variants — a family-planning discussion belonging to the predisposition syndrome, not to UPS as such.
- **Risk stratification for prevention:** no validated UPS risk-prediction model for unaffected individuals was retrieved. (Sarculator and the SEER nomograms are *prognostic* for affected patients, not *predictive* of incidence.)

---

## 14. Other Species / Natural Disease

- **Taxonomy:** UPS/MFH "are a group of soft tissue sarcomas reported in several species including **humans, dogs, and cats**" ([Vet Sci 2022;9(1):3, PMC8778814](https://pmc.ncbi.nlm.nih.gov/articles/PMC8778814/)). *NCBI Taxon IDs were not retrieved in this session and are not supplied from memory.*
- **Breed predisposition (dog):** although no formal breed predisposition is established, **Flat-Coated Retrievers, Rottweilers and Golden Retrievers** are frequently reported. Flat-Coated Retrievers appear at increased risk of soft-tissue sarcoma generally, with **undifferentiated round cell or spindle cell sarcomas accounting for ~59% of sarcomas in the breed** ([Morris JS et al., Vet Pathol 2002;39(4):473, PMID 12126150](https://pubmed.ncbi.nlm.nih.gov/12126150/)). *VBO identifiers were not retrieved.*
- **Natural disease and veterinary relevance:** canine MFH/UPS is "a malignant pleocellular neoplasm thought to arise from primitive mesenchymal cells"; in the Flat-Coated Retriever "MFH seems to be part of a spectrum of tumors with varying proportions of characteristic cell types and morphologic features," comprising "non-cohesive, disorganized pleomorphic cells with various amounts of eosinophilic cytoplasm." A documented canine case presented as **multiple UPS with extradural involvement in a 7-year-old Labrador Retriever**. A feline case of **primary sublingual S100-positive UPS** was diagnosed using comprehensive exclusionary immunohistochemistry ([PMID 42944132](https://pubmed.ncbi.nlm.nih.gov/42944132/)) — notable because it shows the same "diagnosis of exclusion" logic operating in veterinary pathology.
- **Comparative pathology:** the shared features across species are the pleomorphic, lineage-negative morphology and the exclusionary diagnostic approach. **OMIA-curated entries and orthologous NCBI Gene IDs for TP53/ATRX/RB1 in dog and cat were not retrieved in this session** and are flagged as a gap for knowledge-base population.
- **Evolutionary conservation of mechanism:** demonstrated indirectly and strongly — a **cross-species genomic analysis formally identified a mouse soft-tissue sarcoma model as corresponding to human UPS/MFH** ([PMID 19956606](https://pubmed.ncbi.nlm.nih.gov/19956606)), and "genomic alterations present in human malignant fibrous histiocytoma (MFH) are conserved in the LSL-Kras^G12D; p53^Flox/Flox mouse model."
- **Zoonotic potential / cross-species transmission: none.** UPS is a non-transmissible somatic neoplasm.

---

## 15. Model Organisms

### Genetically engineered mouse models (the principal systems)

**1. KP model — LSL-Kras^G12D/+; Trp53^flox/flox with intramuscular Cre**
[Kirsch DG, Dinulescu DM, Miller JB et al. "A spatially and temporally restricted mouse model of soft tissue sarcoma." *Nat Med* 2007;13:992-997, PMID 17676052](https://www.nature.com/articles/nm1602).
- **Induction:** localised delivery of Cre recombinase into hindlimb muscle simultaneously activates oncogenic Kras^G12D and deletes both Trp53 alleles — giving spatial and temporal control.
- **Phenotype:** high-grade, poorly differentiated primary soft-tissue sarcoma.
- **Recapitulation:** formally validated by cross-species genomic analysis as corresponding to human **UPS/MFH** (PMID 19956606) — one of the better-authenticated genotype-to-histotype mappings in sarcoma modelling.
- **Caveat:** KRAS activation is *not* a frequent event in human UPS, so the model recapitulates the histology and genomic complexity more faithfully than the initiating genotype.

**2. Trp53^fl/fl; Pten^fl/fl with adenoviral Cre and bioluminescence**
[Buchakjian MR, Merritt NM, Moose DL, Dupuy AJ, Tanas MR, Henry MD. *PLoS One* 2017;12(8):e0183469, PMID 28841687](https://pmc.ncbi.nlm.nih.gov/articles/PMC5571905/).
- **Induction:** subcutaneous or intramuscular Ad-Cre injection; "results in viral infection and gene recombination with 100% penetrance within the first 24 hours following injection," with a co-activated luciferase reporter for in vivo tracking.
- **Phenotype recapitulation:** **93% of tumours were invasive pleomorphic sarcomas** (the remaining one showed rhabdomyosarcomatous differentiation); variable smooth-muscle marker immunoreactivity; **keratin and S100 negative** — mirroring the human exclusionary IHC profile.
- **Latency:** ~**10 weeks** (subcutaneous), ~**11 weeks** (intramuscular) to palpability; bioluminescence detects tumours "well in advance of detection by palpation."
- **Human relevance quantified:** "Co-mutation of TP53 and PTEN occurs more frequently (**66.7%**; n = 21) in UPS as compared to all other soft tissue sarcomas (**43.4%**; n = 221)."
- **Immunological fidelity:** **71% of tumours expressed PD-L1** and **64% contained lymphocytic infiltrates** — making this model usable for immunotherapy studies, which matters given UPS's ICI responsiveness.
- **Key limitation: "No obvious metastases were detected by BLI in any of the experimental animals,"** even after primary tumour resection to extend observation. Since **lung metastasis is the dominant cause of death in human UPS**, this model cannot study the clinically decisive step.

**3. In vivo CRISPR/Cas9 screening model**
A tailored in vivo CRISPR screen in mice systematically identified tumour suppressors whose mutation, combined with Trp53 loss, drives UPS formation — nominating **BAP1** as a potent soft-tissue sarcoma tumour suppressor ([PMID 42378032](https://pubmed.ncbi.nlm.nih.gov/42378032/)).

**4. Other induced models**
Carcinogen-induced (e.g. 3-methylcholanthrene) and radiation-induced mouse sarcomas have been compared with genetically engineered models at the mutational level ([JCI Insight, "Mutational landscape in genetically engineered, carcinogen-induced, and radiation-induced mouse sarcoma"](https://insight.jci.org/articles/view/128698)) — the radiation-induced model is the natural counterpart to human radiation-induced UPS.

### Cell lines and xenografts

- **Cellosaurus returns 66 human UPS/MFH-derived cell lines** ([Cellosaurus search](https://www.cellosaurus.org/search?input=undifferentiated+pleomorphic+sarcoma)). Retrieved exemplars with accessions: **COMA (CVCL_M813)**, **FU-MFH-1 (CVCL_M816)**, **FU-MFH-2 (CVCL_M817)**, the **Shef-UPS series (CVCL_C8V9–CVCL_C8VI)**, and the **STSAR series** (STSAR-5 through STSAR-210).
- **NCC-UPS4-C1** — a UPS line established from a **Li-Fraumeni syndrome** patient ([PMID 35118583](https://pubmed.ncbi.nlm.nih.gov/35118583)), uniquely useful for studying the germline-TP53 route.
- **Patient-derived xenografts (PDX)** are the workhorse for therapeutic testing: used to demonstrate **cetuximab** activity (Oncogene 2024) and **PRMT6 inhibitor** activity in two independent models (Genome Medicine 2026); also used for the histone-methylation studies ([PMC8569816](https://pmc.ncbi.nlm.nih.gov/articles/PMC8569816/)). A genomics-led drug-testing study in UPS models has been published ([Mol Oncol 2025, DOI 10.1002/1878-0261.70059](https://febs.onlinelibrary.wiley.com/doi/full/10.1002/1878-0261.70059)).
- **Primary cell populations** from individual tumours (e.g. mandibular UPS, [PMID 32652895](https://pubmed.ncbi.nlm.nih.gov/32652895/)) have been molecularly characterised.

### Model limitations (collectively)

1. **Metastasis is poorly modelled** — the Trp53/Pten model produces none, yet lung metastasis drives human mortality.
2. **The initiating genotype is artificial** — defined two-gene knockouts cannot reproduce the hallmark human process of whole-genome duplication plus chromothripsis plus near-haploidisation (§6), which is a stochastic catastrophe rather than a programmed lesion. **No model retrieved recapitulates the WGD/chromothripsis evolutionary pathways of Steele et al.**
3. **ALT and ATRX loss** are not represented in the standard models.
4. **Tumour heterogeneity and the human immune microenvironment** (TLS, B-cell classes) are only partially captured, though PD-L1 and lymphocyte infiltration in the Trp53/Pten model are a genuine strength.
5. **Invertebrate, zebrafish, Drosophila, C. elegans, yeast, organoid and iPSC models of UPS: none retrieved.** This is a real gap — the available model repertoire is almost entirely mouse plus human cell lines/PDX.

### Resources
Cellosaurus (cell lines, 66 UPS entries, verified); MGI/IMSR/KOMP for the Kras/Trp53/Pten floxed alleles; cBioPortal study **`sarc_tcga_pub`** and the GDC **TCGA-SARC** publication page for the primary human genomic data ([cBioPortal](https://frontend.cbioportal.org/study/summary?id=sarc_tcga_pub); [GDC TCGA-SARC](https://gdc.cancer.gov/publication-tag/tcga-sarc)); **EGA dataset EGAD00001004162** for the Steele et al. undifferentiated sarcoma genomes; **CNCB-NGDC BioProject PRJCA016051** for UPS single-cell data.

---

## Summary of evidence gaps (explicit, for knowledge-base curation)

| Section | Gap |
|---|---|
| 1 | ICD-11 code not returned by Orphanet cross-reference API; ICD-O 8802/3 (the current WHO UPS code) not independently verified — MONDO xrefs the legacy 8830/3 |
| 2 | No GWAS susceptibility loci; no protective genetic or environmental factors; no CTD/PheGenI UPS-specific GxE dataset |
| 3 | HPO IDs for fever, weight loss, anorexia, abnormal musculature, abnormal peritoneum morphology, limb abnormality terms not retrieved (OLS4 multi-term queries returned empty); no UPS-specific QoL instrument data |
| 4 | gnomAD allele frequencies not applicable (somatic); no validated modifier genes |
| 5 | No lifestyle risk factors established; infectious etiology not applicable |
| 6 | No UPS metabolomics or lipidomics; GO Cellular Component and most GO BP IDs not retrieved |
| 7 | UBERON IDs for connective tissue, skeletal muscle tissue, lung, subcutaneous tissue not retrieved |
| 9 | No point-prevalence figure; no Orphanet prevalence class; no endemic geographic data |
| 10 | No diagnostic serum biomarker, no liquid biopsy application |
| 11 | 5-year survival estimates range 38–76% across sources — definitional, not resolvable from retrieved data |
| 12 | No UPS pharmacogenomics; NCIT IDs retrieved only for doxorubicin and pembrolizumab |
| 14 | No OMIA entries, NCBI Taxon IDs or VBO breed IDs retrieved |
| 15 | No non-mammalian, organoid or iPSC models; no model recapitulating WGD/chromothripsis |

---

## Sources

- [Monarch Initiative — MONDO:0002142](https://monarchinitiative.org/MONDO:0002142) and [Monarch API entity record](https://api-v3.monarchinitiative.org/v3/api/entity/MONDO:0002142)
- [EBI OLS4 — MONDO:0002142 term record](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0002142)
- [Orphadata API — ORPHA:2023 cross-references](https://api.orphadata.com/rd-cross-referencing/orphacodes/2023?lang=en) · [Orphanet disease page](https://www.orpha.net/en/disease/detail/2023)
- [EBI OLS4 — HPO sarcoma terms](https://www.ebi.ac.uk/ols4/api/search?q=sarcoma&ontology=hp&rows=30&format=json) · [HPO fatigue](https://www.ebi.ac.uk/ols4/api/search?q=fatigue&ontology=hp&rows=10&format=json) · [CL macrophage](https://www.ebi.ac.uk/ols4/api/search?q=macrophage&ontology=cl&rows=12&format=json) · [CL mesenchymal](https://www.ebi.ac.uk/ols4/api/search?q=mesenchymal&ontology=cl&rows=12&format=json) · [UBERON thigh](https://www.ebi.ac.uk/ols4/api/search?q=thigh&ontology=uberon&rows=12&format=json) · [UBERON retroperitoneal](https://www.ebi.ac.uk/ols4/api/search?q=retroperitoneal&ontology=uberon&rows=12&format=json) · [GO telomere](https://www.ebi.ac.uk/ols4/api/search?q=telomere&ontology=go&rows=15&format=json) · [NCIT doxorubicin](https://www.ebi.ac.uk/ols4/api/search?q=doxorubicin&ontology=ncit&rows=12&format=json) · [NCIT pembrolizumab](https://www.ebi.ac.uk/ols4/api/search?q=pembrolizumab&ontology=ncit&rows=8&format=json)
- [Incidence of UPS in the United States, *Sarcoma* 2024, PMID 39502684](https://pmc.ncbi.nlm.nih.gov/articles/PMC11537747/)
- [TCGA, Comprehensive and Integrated Genomic Characterization of Adult Soft Tissue Sarcomas, *Cell* 2017, PMID 29100075](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:%2210.1016/j.cell.2017.10.014%22&resultType=core&format=json) · [cBioPortal sarc_tcga_pub](https://frontend.cbioportal.org/study/summary?id=sarc_tcga_pub) · [GDC TCGA-SARC](https://gdc.cancer.gov/publication-tag/tcga-sarc)
- [Steele CD et al., Undifferentiated Sarcomas Develop through Distinct Evolutionary Pathways, *Cancer Cell* 2019, PMID 30889380](https://pmc.ncbi.nlm.nih.gov/articles/PMC6428691/) · [EGA dataset EGAD00001004162](https://ega-archive.org/datasets/EGAD00001004162)
- [Lesovaya EA et al., Genetic Heterogeneity of UPS: Is There Potential for Targeted Therapy?, *Cancers* 2025, PMID 41300979](https://pmc.ncbi.nlm.nih.gov/articles/PMC12651473/)
- [Zheng B et al., Pathogenic and Targetable Genetic Alterations in Resected Recurrent UPS, *Cancer Genomics Proteomics* 2019, PMID 31018952](https://pmc.ncbi.nlm.nih.gov/articles/PMC6542646/)
- [Ali NM et al., Genomic and transcriptomic characterisation of UPS of bone, *J Pathol* 2019, PMID 30281149](https://pubmed.ncbi.nlm.nih.gov/30281149/) · [FGF23 as diagnostic marker, *Genes* 2024](https://www.mdpi.com/2073-4425/15/2/242)
- [Lu Y et al., Single-cell landscape of UPS, *Oncogene* 2024, PMID 38459120](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE:%22Single-cell%20landscape%20of%20undifferentiated%20pleomorphic%20sarcoma%22&resultType=core&format=json)
- [Zheng B et al., Proteomic landscape analysis of UPS, *Genome Medicine* 2026, PMID 41862993](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE:%22Proteomic%20landscape%20analysis%20of%20undifferentiated%20pleomorphic%20sarcoma%22&resultType=core&format=json)
- [COL6A3 single-cell and spatial transcriptomics, *Molecular Cancer* 2024](https://molecular-cancer.biomedcentral.com/articles/10.1186/s12943-024-02168-8)
- [Koelsche C et al., Sarcoma classification by DNA methylation profiling, *Nat Commun* 2021;12:498](https://www.nature.com/articles/s41467-020-20603-4) · [DKFZ classifier validation, PMID 33949149](https://pubmed.ncbi.nlm.nih.gov/33949149/) · [Charité experience, PMC9667620](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9667620/)
- [Sun H et al., Current research and management of UPS/myxofibrosarcoma, *Front Genet* 2023, PMID 36873946](https://pmc.ncbi.nlm.nih.gov/articles/PMC9978151/)
- [Eaton KW et al., UPS: A Diagnosis of Exclusion, *Cureus* 2025, PMID 40656315](https://pmc.ncbi.nlm.nih.gov/articles/PMC12250404/)
- [Chen S et al., UPS: Long-Term Follow-Up from a Large Institution, *Cancer Manag Res* 2019, PMID 31819633](https://pmc.ncbi.nlm.nih.gov/articles/PMC6885560/)
- [Wu JT et al., Immunotherapy in UPS and Myxofibrosarcoma, *Curr Treat Options Oncol* 2025, PMID 40888855](https://pmc.ncbi.nlm.nih.gov/articles/PMC12511195/)
- [Petitprez F et al., B cells are associated with survival and immunotherapy response in sarcoma, *Nature* 2020;577:556-560, PMID 31942077](https://www.nature.com/articles/s41586-019-1906-8) · [Companion Nature paper on TLS](https://www.nature.com/articles/s41586-019-1922-8)
- [SARC028 (Tawbi et al.), *Lancet Oncol* 2017](https://www.thelancet.com/journals/lanonc/article/PIIS1470-2045(17)30624-1/abstract) · [NCT02301039](https://clinicaltrials.gov/study/NCT02301039) · [SARC028 correlative analyses](https://dx.doi.org/10.1158/1078-0432.CCR-19-1824)
- [SU2C-SARC032, NCT03092323](https://clinicaltrials.gov/study/NCT03092323) · [ASCO Post summary of the *Lancet* 2024 report](https://ascopost.com/news/november-2024/addition-of-pembrolizumab-to-radiation-therapy-and-surgery-in-stage-iii-soft-tissue-sarcoma-of-the-extremity/)
- [Alliance A091401, *Lancet Oncol* 2018](https://www.sciencedirect.com/science/article/abs/pii/S1470204518300068) · [expansion cohorts, JCO 2020](https://ascopubs.org/doi/10.1200/JCO.2020.38.15_suppl.11511)
- [ESMO–EURACAN–GENTURIS soft tissue and visceral sarcomas CPG, *Ann Oncol* 2021;32:1348-1365, PMID 34303806](https://www.annalsofoncology.org/article/S0923-7534(21)02184-0/fulltext)
- [O'Sullivan B et al., Preoperative versus postoperative radiotherapy, *Lancet* 2002, PMID 12103287](https://pubmed.ncbi.nlm.nih.gov/12103287/)
- [EORTC 62012, *Lancet Oncol* 2014](https://www.thelancet.com/journals/lanonc/article/PIIS1470-2045(14)70063-4/fulltext) · [ASCO Post summary](https://ascopost.com/issues/december-15-2012/no-survival-advantage-for-combination-chemotherapy-in-advanced-soft-tissue-sarcoma.aspx)
- [ISG-STS 1001 (Gronchi et al.), NCT01710176](https://clinicaltrials.gov/study/NCT01710176) · [ASCO Post summary](https://ascopost.com/articles/2020/06-june/standard-vs-histology-tailored-neoadjuvant-chemotherapy-for-high-risk-soft-tissue-sarcoma/)
- [PALETTE pazopanib, *Lancet* 2012](https://www.thelancet.com/journals/lanonc/article/PIIS1470-2045(14)70063-4/fulltext) · [EORTC summary](https://www.eortc.org/blog/2012/05/16/targeted-therapy-with-pazopanib-prolongs-progression-free-survival-in-advanced-soft-tissue-sarcoma-the-lancet/)
- [ANNOUNCE olaratumab, *JAMA* 2020;323:1266-1276](https://jamanetwork.com/journals/jama/fullarticle/2764181) · [Olaratumab's failure in soft tissue sarcoma, PMID 34349891](https://pubmed.ncbi.nlm.nih.gov/34349891/)
- [ABBV-085 first-in-human phase I, *Clin Cancer Res* 2021;27:3556](https://aacrjournals.org/clincancerres/article/27/13/3556/671467/First-in-Human-Phase-I-Study-of-ABBV-085-an) · [LRRC15 targeting in STS, *Cancers* 2020](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7140027/)
- [FDA approval summary: trabectedin](https://doi.org/10.1158/1078-0432.ccr-17-0898) · [Gemcitabine and docetaxel in metastatic sarcoma, *Oncologist*](https://academic.oup.com/oncolo/article/12/8/999/6397138)
- [AJCC 8th edition staging — Pathology Outlines](https://www.pathologyoutlines.com/topic/softtissuestaging.html) · [JCOG review of AJCC 8th, *Jpn J Clin Oncol* 2019](https://academic.oup.com/jjco/article/49/2/103/5179391) · [CAP soft tissue protocol](https://documents.cap.org/protocols/Soft.Tissue_4.1.0.0.REL_CAPCP.pdf)
- [WHO 2020 Classification of Soft Tissue Tumours: news and perspectives, PMID 33179614](https://pubmed.ncbi.nlm.nih.gov/33179614/?dopt=Abstract) · [WHO 2020 update for radiologists, *Eur J Radiol*](https://www.ejradiology.com/article/S0720-048X(21)00418-6/fulltext) · [Pathology Outlines, UPS of bone](https://www.pathologyoutlines.com/topic/boneMFH.html?mobile=off)
- [Radiotherapy-induced UPS following breast cancer, *Diagn Pathol* 2024](https://diagnosticpathology.biomedcentral.com/articles/10.1186/s13000-024-01534-w) · [Radiation-induced breast sarcoma review, PMC12782614](https://pmc.ncbi.nlm.nih.gov/articles/PMC12782614/) · [Radiation-induced sarcoma retrospective series, PMID 40201139](https://pubmed.ncbi.nlm.nih.gov/40201139/)
- [SEOM clinical guideline on heritable TP53-related cancer syndrome 2022, PMC10425559](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10425559/) · [Li-Fraumeni Syndrome, GeneReviews](https://www.ncbi.nlm.nih.gov/books/NBK1311/) · [NCC-UPS4-C1 LFS cell line, PMID 35118583](https://pubmed.ncbi.nlm.nih.gov/35118583)
- [Second primary cancers in retinoblastoma: systematic review and meta-analysis, PMID 38606112](https://pubmed.ncbi.nlm.nih.gov/38606112) · [Sarcomas in hereditary retinoblastoma, *Clin Sarcoma Res*](https://clinicalsarcomaresearch.biomedcentral.com/articles/10.1186/2045-3329-2-15)
- [Phenoxy herbicides, chlorophenols and STS, PMC1968417](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC1968417/) · [Pesticides, STS and NHL, *Acta Oncol*](https://www.tandfonline.com/doi/full/10.1080/02841860701753697) · [Occupational STS systematic review, PMC8364027](https://pmc.ncbi.nlm.nih.gov/articles/PMC8364027)
- [Sarculator/MSKCC multi-institutional nomogram validation, PMID 35015183](https://pubmed.ncbi.nlm.nih.gov/35015183/) · [SEER UPS nomogram, PMID 34405711](https://pubmed.ncbi.nlm.nih.gov/34405711/) · [SEER UPS prognostic nomogram, PMID 36109828](https://pubmed.ncbi.nlm.nih.gov/36109828/)
- [Kirsch DG et al., A spatially and temporally restricted mouse model of soft tissue sarcoma, *Nat Med* 2007, PMID 17676052](https://www.nature.com/articles/nm1602) · [Cross-species genomic analysis identifies mouse model as UPS/MFH, PMID 19956606](https://pubmed.ncbi.nlm.nih.gov/19956606)
- [Buchakjian MR et al., Trp53fl/fl Ptenfl/fl mouse model of UPS, *PLoS One* 2017, PMID 28841687](https://pmc.ncbi.nlm.nih.gov/articles/PMC5571905/) · [Mutational landscape in GEM, carcinogen- and radiation-induced mouse sarcoma, *JCI Insight*](https://insight.jci.org/articles/view/128698)
- [Tailored in vivo CRISPR screen identifies BAP1, PMID 42378032](https://pubmed.ncbi.nlm.nih.gov/42378032/) · [Asparagine dependence as a metabolic vulnerability in sarcoma, PMC4715014](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4715014/)
- [Cellosaurus — UPS/MFH cell lines](https://www.cellosaurus.org/search?input=undifferentiated+pleomorphic+sarcoma)
- [Morris JS et al., MFH in Flat-Coated Retrievers, *Vet Pathol* 2002, PMID 12126150](https://pubmed.ncbi.nlm.nih.gov/12126150/) · [Multiple canine UPS with extradural involvement, *Vet Sci* 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC8778814/) · [Feline sublingual S100-positive UPS, PMID 42944132](https://pubmed.ncbi.nlm.nih.gov/42944132/)
- [Functional outcomes and HRQoL after radiotherapy in extremity STS, PMID 40812216](https://pubmed.ncbi.nlm.nih.gov/40812216/) · [Lower extremity STS functional outcome and QoL, PMC8460521](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8460521/)
- [Polyploid giant cancer cells in UPS — genomic landscape, PMC13792744](https://pmc.ncbi.nlm.nih.gov/articles/PMC13792744) · [Histone over-methylation in STS PDX models, PMC8569816](https://pmc.ncbi.nlm.nih.gov/articles/PMC8569816/) · [AFX/PDS methylation and CN profiling, PMC6375211](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6375211/)
- [Genomics-led drug testing in UPS models, *Mol Oncol* 2025](https://febs.onlinelibrary.wiley.com/doi/full/10.1002/1878-0261.70059) · [scRNA-seq comparison of MFS and UPS, *Med Sci* 2026](https://doi.org/10.3390/medsci14010077) · [Radiotherapy response prediction by methylation/CN profiling, PMID 41610211](https://pubmed.ncbi.nlm.nih.gov/41610211/)
- [FDG PET-CT audit across sarcoma subtypes, PMC6086048](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6086048/) · [Oral UPS with SPECC1L::TERT fusion, PMC12294534](https://pmc.ncbi.nlm.nih.gov/articles/PMC12294534/) · [Primary UPS of biceps femoris with haemorrhage, PMC8418958](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8418958/)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 75 |
| Resolved | 75 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 7 |
| Quoted claims found in source | 3 |
| Quoted claims **not** found in source | 4 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 75 |
| On topic | 46 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:40656315` *(abstract only)*: "secondary UPS typically has a worse prognosis compared to the primary counterpart"
  - closest text in source: "A biopsy was performed revealing pleomorphic cells consistent with an undifferentiated pleomorphic sarcoma (UPS)"
- `PMC:PMC12250404` *(abstract only)*: "secondary UPS typically has a worse prognosis compared to the primary counterpart"
  - closest text in source: "A biopsy was performed revealing pleomorphic cells consistent with an undifferentiated pleomorphic sarcoma (UPS)"
- `PMC:PMC4918696` *(abstract only)*: "the pediatric sarcomas associated with TP53 germline mutations have numerous genetic alterations permitted by ineffective protection of the integrity of the genome"
  - closest text in source: "Multiple types of sarcomas have been reported in association with LFS; this review article will focus on the most frequently encountered pediatric sarcomas associated with TP53 mutations."
- `PMC:PMC8778814` *(abstract only)*: "are a group of soft tissue sarcomas reported in several species including **humans, dogs, and cats**"
  - closest text in source: "On computed tomography and magnetic resonance imaging examination, masses were found in several regions including the lung, right kidney, and peritoneum"

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.1186/s13000-024-01534-w`: "double-stranded DNA damage caused by radiation, leading to genomic instability"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 28 |
| Resolved | 26 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 1 |
| Unverifiable | 1 |
| Terms whose name was checked | 18 |
| Terms named correctly | 13 |
| Terms named as a **different** term | 3 |
| Terms whose name is worth a second look | 2 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0002142` (21 mentions) - the report calls it "MONDO"; MONDO calls it **undifferentiated pleomorphic sarcoma**
- `DOID:1907` (1 mention) - the report calls it "DOID"; DOID calls it **malignant fibrous histiocytoma**
- `EFO:1001972` (1 mention) - the report calls it "EFO"; EFO calls it **obsolete_undifferentiated pleomorphic sarcoma**

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `EFO:1001972` (obsolete_undifferentiated pleomorphic sarcoma) (1 mention) - replaced by `http://purl.obolibrary.org/obo/MONDO:0002142`

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `GO:0032212` (1 mention) - the report calls it "regulation of telomere maintenance via telomerase"; GO calls it **positive regulation of telomere maintenance via telomerase**, and lists "stimulation of telomere maintenance via telomerase" among its other names
- `GO:1904358` (1 mention) - the report calls it "regulation of telomere maintenance via telomere lengthening"; GO calls it **positive regulation of telomere maintenance via telomere lengthening**, and lists "upregulation of telomere maintenance via telomere lengthening" among its other names

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `ORPHA`.
