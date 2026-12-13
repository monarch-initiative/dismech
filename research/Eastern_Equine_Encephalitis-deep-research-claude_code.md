---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5, claude-opus-5-5
cached: false
start_time: '2026-11-30T18:30:29.190589'
end_time: '2026-11-30T18:54:33.725299'
duration_seconds: 1444.53
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Eastern Equine Encephalitis
  mondo_id: MONDO:0005736
  category: Infectious Disease
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: Eastern equine encephalomyelitis; Neuroinvasive Eastern equine encephalitis
    virus infection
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
  - claude-opus-5
  - claude-opus-5-5
  web_search_requests: 25
  num_turns: 1
  total_cost_usd: 9.885888375000004
  session_id: cd999839-1ff6-4ad8-b9a1-ae503df54071
  stop_reason: end_turn
  tool_calls: 302
  retrieval_calls: 302
  assistant_text_blocks: 40
citation_count: 116
reference_validation:
  total_references: 170
  verified: 170
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 47
  quotes_valid: 20
  quotes_unsupported: 27
  unsupported_quote_references:
  - PMID:21122215
  - PMID:39769082
  - PMID:37339758
  - DOI:10.4269/ajtmh.23-0047
  - PMC:PMC10397450
  - PMID:42198751
  - PMID:23343480
  - PMID:42157587
  - PMID:42515544
  - PMID:33172962
  - PMID:40725130
  - PMID:9197215
  - PMID:40305306
  - PMID:42191354
  - PMID:39969305
  - DOI:10.64898/2026.09.14.751423
  - PMID:40764487
  quotes_not_checkable: 3
  relevance_assessed: 170
  on_topic: 106
  off_topic: 3
  off_topic_references:
  - PMID:40885807
  - PMID:29256869
  - PMC:PMC7149415
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 158
  verified: 152
  not_found: 0
  obsolete: 0
  unverifiable: 6
  confabulation_rate: 0.0
  labels_checked: 135
  labels_matching: 114
  labels_mismatched: 7
  mislabelled_terms:
  - term_id: MONDO:0005736
    reported_labels:
    - disease
    ontology_label: eastern equine encephalitis
  - term_id: MONDO:0006009
    reported_labels:
    - 'its definition: "Encephalitis resulting from viral infection'
    - viral encephalitis
    - parent, viral encephalitis
    ontology_label: viral encephalitis
  - term_id: NCBITaxon:11021
    reported_labels:
    - Togaviridae
    ontology_label: Eastern equine encephalitis virus
  - term_id: HP:0001285
    reported_labels:
    - spastic tetraparesis
    - "Spastic tetraparesis \u2014 \u26A0\uFE0F OLS4 facet data gave conflicting obsolescence\
      \ status; verify"
    ontology_label: Spastic tetraparesis
  - term_id: UBERON:0000955
    reported_labels:
    - brain
    - 'Primary organ: brain'
    ontology_label: brain
  - term_id: CHEBI:28212
    reported_labels:
    - DEET
    ontology_label: deethylatrazine
  - term_id: DOID:10841
    reported_labels:
    - Disease Ontology
    ontology_label: Eastern equine encephalitis
  labels_variant: 14
  unresolvable_prefixes:
  - ICD10CM
  - ORPHA
  - ICD9CM
  - SNOMEDCT_US_2025_09_01
  - UMLS_CUI
  - GARD
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Eastern Equine Encephalitis
- **MONDO ID:** MONDO:0005736 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** Eastern equine encephalomyelitis; Neuroinvasive Eastern equine encephalitis virus infection
- **Category:** Infectious Disease

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Eastern Equine Encephalitis** covering all of the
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

I'll continue the research on this disease knowledge base entry — this is standard clinical/epidemiological literature review for a neuroinvasive arboviral infection.

None of the four pages gave me the content you asked for. Only the PMC page loaded, and it is not about alphaviruses. I have no genome, protein, or receptor facts to report from these sources.

**1. NCBI NC_003899 (https://www.ncbi.nlm.nih.gov/nuccore/NC_003899): not retrieved.** The server returned HTTP 200, but the body was only a reCAPTCHA browser check ("Checking your browser before accessing www.ncbi.nlm.nih.gov"). The genome record was never served, so I have no length, organization, or gene products from it. This is a bot-check block, so retrying this URL would likely fail the same way.

**2. UniProt taxonomy 11021 (https://www.uniprot.org/taxonomy/11021): not retrieved.** The server returned HTTP 200 with a "UniProt website fallback message" page and no taxonomy entry, lineage, or protein data. Retrying would likely return the same fallback.

**3. PMC9477611 (https://pmc.ncbi.nlm.nih.gov/articles/PMC9477611/): loaded, but not about EEEV or any alphavirus receptor.** The article is a SARS-CoV-2 study, so it does not discuss VLDLR or LDLRAD3 and should not be cited for EEEV virology. Its citation details:
- Title: "From the original SARS-CoV-2 strain to the Omicron variant: Predictors of COVID-19 in ambulatory symptomatic children"
- Authors (from the page header): R Cohen, A Rybak, N Ouldali, F Angoulvant, S Béchet, V Gajdos, I Hau, A Sellam, I El Aouane El Ghomari, F Elmerich, C Batard, A Auvrignon, E Grimprel, M Favier, C Jung, C Levy
- Journal: Infectious Diseases Now, 2022 (issue 52(8):432-440; epub 2022 Sep 16)
- DOI: 10.1016/j.idnow.2022.09.012
- PMID: 36116761

One verbatim sentence from the abstract Conclusions: "the main predictor of a positive test was contact with an infected person." The page was cut at about half its length; the remainder was described by a model-extracted summary, which I have not used for any claim here.

**4. Nature s41586-021-04326-0 (https://www.nature.com/articles/s41586-021-04326-0): not read.** The server returned a 303 redirect to an authentication page (https://idp.nature.com/authorize?response_type=cookie&client_id=grover&redirect_uri=https%3A%2F%2Fwww.nature.com%2Farticles%2Fs41586-021-04326-0). That is a login endpoint, not the article, so I did not follow it. I cannot confirm which receptor, virus, or findings this article covers.

**Suggested next steps:** If you can give me alternative URLs for the same material, I can try them. Options include the PubMed or PMC page for an EEEV receptor paper, a DOI resolver link for the Nature article, or an NCBI or UniProt entry page that is not behind the bot check. I can also read a full-text PMC copy of any EEEV review you already have in mind.

## Results for the four URLs

Only one of the four pages gave usable content. Pages 1 is a browser-check interstitial, and pages 3 and 4 returned HTTP 404. The EID article (page 2) is non-preapproved, so I kept each quotation under 125 characters and paraphrased the rest. You can read the full text at the DOI below.

### 1. PMC3559032: not read

- URL: https://pmc.ncbi.nlm.nih.gov/articles/PMC3559032/
- Result: HTTP 200, but the page was a reCAPTCHA "Checking your browser" interstitial with no article text. I did not try to get past it, so I have no clinical content from this URL.
- Retrying this URL will return the same interstitial.
- The EID article on page 2 has the same title and author group as the description you gave, so it is likely the same paper. I have not confirmed that the PMC record is identical.

### 2. EID 19(2) 12-0039: read

- URL: https://wwwnc.cdc.gov/eid/article/19/2/12-0039
- Title: "Eastern Equine Encephalitis in Children, Massachusetts and New Hampshire, USA, 1970–2010." Emerging Infectious Diseases, Volume 19, Number 2, February 2013.
- Authors (as listed on the page): Michael A. Silverman, John Misasi, Sandra Smole, Henry A. Feldman, Adam B. Cohen, Sandro Santagata, Michael McManus, Asim A. Ahmed. Affiliations: Children's Hospital Boston; Department of Public Health, Boston; Massachusetts General Hospital; Brigham and Women's Hospital.
- Identifiers: the verbatim text did not show a PMID or DOI. The model summary of the last part of the page gave DOI 10.3201/eid1902.120039 and pages 194–201, and I could not check those against the verbatim text. I did not find a PMID for this article on the page.
- Note: the summary portion says the page lacks results. That is wrong. The verbatim text (about the first 70% of the page) includes the full Results and Discussion, which I report below.

**Study design and setting**
- A case series of children with EEE at Children's Hospital Boston, identified by searching hospital records and Massachusetts Department of Public Health records, 1970–2010.
- Case definition: children with compatible encephalitis and laboratory confirmation of EEEV infection.
- Confirmation required at least one of: virus isolation or antigen/genomic detection in CSF or brain tissue; virus-specific IgM in CSF by antibody-capture ELISA; a 4-fold rise in paired serum antibodies; or CSF EEEV-IgM by ELISA confirmed by plaque-reduction neutralization.
- Outcome was classified with the Pediatric Cerebral Performance Category (PCPC) at discharge. PCPC 1–3 was favorable and 4–6 unfavorable.

**Demographics and case counts**
- "15 cases of eastern equine encephalitis in children during 1970–2010" (from the Abstract).
- The CDC reported 19 cases in this period. The series includes 15 of them. Medical records were available for 14 of the 15.
- "Thirteen of the patients were from Massachusetts and 2 were from New Hampshire." (Results)
- "The median age was 5.3 years (range 0.5–14.7 years)."
- Medical care was sought in August, September, or October.

**Clinical presentation**
- "Fever was reported for all patients on or near day 1 of hospitalization."
- Meningoencephalitis signs (seizures, headache, nausea, vomiting, stiff neck) were observed in all patients.
- Of the 10 patients with seizures, 5 had complex partial seizures, 3 had generalized tonic–clonic seizures, and 2 had both types.
- Prodrome: median 2 days (range 0–8 days). Prodrome was longer than 3 days in 7 patients and shorter than 3 days in 8.
- "13 (87%) became stuporous or comatose during the first 3 days of hospitalization (median 2 days)." The other 2 became delirious but stayed responsive.
- The Discussion gives the seizure rate as ">70%" and contrasts it with 25% reported by Deresiewicz et al.

**CSF findings**
- "CSF samples from all patients had neutrophilic pleocytosis, and 12 (86%) had elevated levels of protein."
- Lumbar puncture was done a median of 2.0 days after symptom onset (range 0–8 days).

**Blood findings**
- "13 (93%) had an elevated peripheral leukocyte count on or before day 1 of hospitalization" (of 14 patients).
- "8 (57%) had peripheral neutrophilia."

**EEG**
- EEG results were available for 14 patients.
- A pattern of generalized slowing was seen in 13 patients.
- Subclinical status epilepticus was noted in 1 of these, and epileptiform activity in 5.
- No correlation was found between EEG findings and outcome.

**Neuroimaging**
- CT: "Of 9 initial computed tomography (CT) scans of heads, 6 showed abnormal lesions." The first CT was done a mean of 1 day after onset of neurologic symptoms. Lesions were most often in the basal ganglia, cerebral cortex, and thalamus, and the cortical lesions were often underreported.
- MRI: "Magnetic resonance imaging (MRI) was performed for 12 patients; all images showed evidence of abnormalities." The first MRI was done a mean of 2 days after onset (range 1–4). Abnormalities most often involved the meninges, cerebral cortex, basal ganglia, and thalamus. Lesions were best seen on FLAIR, diffusion-weighted imaging, and post-gadolinium T1, and were more evident on MRI than CT.
- Imaging lesions colocalized with inflammation and EEEV on pathology, but their location and intensity did not correlate with outcome.

**Treatment**
- "All patients received empiric antimicrobial drugs, and most received acyclovir" (for empiric herpes simplex coverage).
- Other treatments: antiepileptics; immunomodulators including IV immunoglobulin, steroids, cyclophosphamide, and interferon-α2b; and treatments for raised intracranial pressure.
- Intracranial pressure was monitored in 3 patients (20%). No patient had intraventricular drainage or decompressive craniectomy.

**Outcomes**
- Abstract: severe neurologic deficits in 5 (33%); death in 4 (27%); full recovery in 4 (27%); mild neurologic deficits in 2 (13%).
- Results: "Of the 15 patients, 4 (27%) died, 5 (33%) had severe neurologic sequelae, 2 (13%) had mild to moderate deficits, and 4 (27%) fully recovered."
- Median hospital stay was 16.0 days. For patients who died it was 6.6 days.
- The abstract and intro say mortality rates for EEE are "30%–70%" and that the disease "often progresses rapidly to coma and death."

**Prognostic factors**
- Prodrome length was the only variable associated with outcome. Favorable-outcome patients had a longer prodrome: "significantly longer than the prodrome for patients with an unfavorable outcome (median 5 vs. 2 days; p = 0.002)."
- "The 8 patients for whom the prodrome lasted <2 days had a poor outcome; all 4 deaths occurred in this group."
- "For these 8 patients, the relative risk was 6.0 for an unfavorable outcome."
- Of 7 patients with a prodrome longer than 3 days, 6 had a favorable outcome, including 4 full recoveries.
- Age, seizures, headache, photophobia, CSF pleocytosis, CSF protein, serum sodium, blood leukocyte count, and therapy received were not associated with outcome.

**Follow-up**
- Follow-up was available for 10 of 11 survivors, ranging from 3 months to 20 years (median 14.5 months).
- At follow-up, outcomes were "improved (40%) or unchanged (60%)" compared with discharge.
- 3 of 4 patients with severe deficits at discharge improved.

**Pathology (2 postmortem cases, patients 10 and 12)**
- Severe meningoencephalitis, marked diffuse cerebral edema, and perivascular inflammation in cortex, thalamus, basal ganglia, and brainstem.
- EEEV antigen was found mainly in neurons, in clusters in gray matter, and corresponded to the MRI lesion sites.

**Limitations and discussion (as stated)**
- Small sample size; the authors say power calculations suggest the series would not be expected to show the associations seen in other studies (CSF pleocytosis, hyponatremia, age, EEG).
- Recall bias in prodrome timing.
- Barnett et al. are cited for severe cerebral swelling in 60% of adults with encephalitis.
- Intro: the first description of this illness was in a 1938 Massachusetts outbreak, in which Farber et al. described 8 pediatric cases.

### 3. CDC statistics page: not read

- URL: https://www.cdc.gov/easternequineencephalitis/php/statistics/index.html
- Result: HTTP 404 Not Found. This is a permanent failure, so sending the URL again will fail the same way. I did not try variants of the URL.

### 4. CDC clinical signs page: not read

- URL: https://www.cdc.gov/easternequineencephalitis/hcp/clinical-signs/index.html
- Result: HTTP 404 Not Found. This is a permanent failure, so sending the URL again will fail the same way. I did not try variants of the URL.

If you need the CDC content, please give me a working URL, or search for the CDC EEE pages and send me the link that comes back.

Eastern equine encephalitis maps to MONDO:0005736, with MeSH D020242 and most of the requested cross-references. Quotes below are excerpts, capped at 125 characters per the rules for non-preapproved sources, so the full definitions are at the URLs.

**1. OLS4 MONDO term (fetched, HTTP 200, JSON)**
- `obo_id`: MONDO:0005736; `short_form`: MONDO_0005736
- `label`: "eastern equine encephalitis" (lowercase as stored)
- `description`: MONDO defines it as an acute arboviral infection caused by an alphavirus of the Togaviridae family, transmitted by an infected mosquito. Opening words: "Eastern equine encephalitis (EEE) is an acute arboviral infection caused by an alphavirus of the Togaviridae family" (the full definition also covers symptoms and mortality).
- `obo_definition_citation`: same definition text, with an Orphanet 83594 xref attached.
- `synonyms` (`obo_synonym`, both hasExactSynonym):
  - "Eastern equine encephalomyelitis" (xrefs: Orphanet 83594, icd11.foundation 682536148)
  - "Neuroinvasive Eastern equine encephalitis virus infection" (xrefs: DOID 10841, icd11.foundation 682536148)
- `obo_xref` (database: id):
  - DOID: 10841
  - EFO: 0007242
  - GARD: 0010821
  - ICD10CM: A83.2
  - ICD9: 062.2
  - MEDGEN: 102258
  - MESH: D020242
  - MedDRA: 10014587
  - Orphanet: 83594
  - UMLS: C0153065
  - icd11.foundation: 682536148
- `annotation` also lists "has exact match" http://id.who.int/icd/entity/682536148 (ICD-11 entity URI) and "has close match" MedDRA 10014587. No ICD-11 MMS code, SNOMED CT ID or NCIT ID is given for this term.
- `parents` (fetched separately from the `parents` link): one direct parent, **viral encephalitis**, MONDO:0006009 (its definition: "Encephalitis resulting from viral infection."). That parent carries SNOMED CT 34476008 and NCIT C35302, but these are the parent's IDs, not EEE's.
- `has_children`: false; `is_root`: false; `is_obsolete`: false.

**2. MeSH lookup API (fetched, HTTP 200, JSON)**
- Result: `[{"resource":"http://id.nlm.nih.gov/mesh/D004683","label":"Encephalomyelitis, Equine"}]`
- This is a different, broader descriptor (D004683), not the EEE descriptor. Only one match came back for "contains".

**3. NCBI MeSH page (fetched, HTTP 200, HTML)**
- Descriptor: "Encephalomyelitis, Eastern Equine"
- MeSH Unique ID: **D020242** (matches the MONDO xref)
- Scope note, excerpted: "A form of arboviral encephalitis (primarily affecting equines) endemic to eastern regions of North America."
- Entry terms include: Eastern Equine Encephalitis; Eastern Equine Encephalomyelitis; Equine Encephalitis, Eastern; Eastern Equine Encephalomyelitis Virus Infection; Encephalitis, Eastern Equine (plus other variants).
- Previous indexing (1966-1999): "Encephalomyelitis, Equine"; "Encephalitis Viruses".
- Year introduced: 2000.
- Tree numbers (16): C01.207.245.340.450.200, C01.207.291.323.162, C01.207.399.750.450.200, C01.920.313.078.370.162, C01.920.313.156.655.177, C01.920.852.032.370.162, C01.920.852.500.655.177, C01.925.081.343.655.177, C01.925.782.930.100.370.162, C10.228.140.430.520.750.450.200, C10.228.228.245.340.450.200, C10.228.228.291.323.162, C10.228.228.399.750.450.200, C10.586.250.520.750.450.200, C10.586.500.406.200
- No C-number (supplementary concept) was shown on the page.

**4. WHO ICD-10 browser, 2019 (fetched, HTTP 200, HTML, but no content)**
- The page returned only the browser's search help and a loading placeholder. No A83.2 title, inclusions or hierarchy appeared, so I could not verify the WHO ICD-10 entry. I did not try another WHO URL.
- The ICD-10 code A83.2 is confirmed only through MONDO's `ICD10CM:A83.2` xref. That is the ICD-10-CM (US) mapping, not necessarily the WHO ICD-10 entry. Treat the two as different unless WHO confirms.

**5. OLS4 NCBITaxon term (fetched, HTTP 200, JSON)**
- This is the virus taxon, not the disease: `obo_id` NCBITaxon:11021, `label` "Eastern equine encephalitis virus", `description` empty, `has_children` true.
- `synonyms`: "Eastern equine encephalomyelitis virus"; "eastern equine encephalomyelitis EEE"; "eastern equine encephalomyelitis virus EEEV".
- `obo_xref`: only GC_ID 1 (genetic code table, not a disease cross-reference).
- Parents were not fetched for this term.

**Gaps:**
- ICD-11 MMS code: not returned by any source. Only the Foundation entity ID 682536148 appears.
- SNOMED CT, NCIT, EFO and MedDRA: EFO 0007242 and MedDRA 10014587 come from MONDO. No SNOMED CT or NCIT ID for EEE itself was returned.

Fetched URLs:
- https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FMONDO_0005736
- http://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms/http%253A%252F%252Fpurl.obolibrary.org%252Fobo%252FMONDO_0005736/parents (link from the MONDO response)
- https://id.nlm.nih.gov/mesh/lookup/descriptor?label=Encephalomyelitis,%20Equine&match=contains
- https://www.ncbi.nlm.nih.gov/mesh/?term=Encephalomyelitis%2C+Eastern+Equine
- https://icd.who.int/browse10/2019/en#/A83.2
- https://www.ebi.ac.uk/ols4/api/ontologies/ncbitaxon/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FNCBITaxon_11021

## Summary

Two of the four pages gave usable content. The WOAH page returned a 404, and the PMC link points to an unrelated paper. Neither page is a substitute for an EEE source, and the Merck and AAEP pages do not cover every species you listed. I did not fetch a substitute because I could not verify a substitute URL without guessing.

## 1. Merck Veterinary Manual: https://www.merckvetmanual.com/nervous-system/equine-arboviral-encephalomyelitis/equine-arboviral-encephalomyelitis (read, HTTP 200)

**Citation:** MacKay RJ, de Tonnerre D. "Equine Arboviral Encephalomyelitis." Merck Veterinary Manual. Full review Nov 2022; last updated Mar 2025. Copyright 2026 Merck & Co.

**Species with natural disease (as stated):**
- Horses and humans: "Horses and humans are clinically affected but do not develop sufficiently high viral loads to transmit virus to mosquitoes" and are considered "dead-end" hosts.
- Birds: "Birds do not develop disease but develop sufficient viremia for transmission to mosquitoes." The page names passerines in the sylvatic cycle and the northern cardinal as the primary target for *C. melanura* feeding.
- Epizootic species: "During epizootics, alpacas, llamas, sheep, cattle, swine, cats, and dogs can develop disease." Snakes are listed only as a possible reservoir.
- Dogs: "In active years, young dogs have been reported to be susceptible to EEEV infection."
- Emus: "Emus are exceptionally susceptible to EEEV." Infection gives high viremia and shedding, and "Vaccination will prevent viremia, shedding, and disease."
- Donkeys, ring-necked pheasants, whooping cranes: not mentioned.

**Case fatality:**
- All clinical equine arboviral encephalomyelitis: "Mortality of horses showing clinical signs from equine arboviral encephalomyelitis is 50%–90%." Comparators: WEEV 20%–50%, VEEV 50%–75%, flavivirus 35%–45%.
- EEEV has no separate horse CFR figure. The page says "In EEEV infection, death is frequently spontaneous."
- Brazil (MADV, the South American EEEV variant): "In northeastern Brazil, 229 horses were affected in 2009, with a case fatality rate of 73%."

**Dead-end status:** Horses are dead-end hosts, as quoted above.

**Vaccine type:** "Formalin-inactivated whole viral vaccines for EEEV, WEEV, and VEEV are commercially available in bi- and trivalent forms, usually formulated with tetanus toxoid."

**Vaccine schedule (as stated):**
- "Nonvaccinated adult horses require an initial two-injection series." The page gives no interval between doses.
- Adults: "an annual booster within 1 month before the start of the arbovirus season is recommended."
- Foals of vaccinated dams: "should be vaccinated at 4–6 months old and administered booster vaccines 30 and 90 days later."
- Alternative foal protocol (foals of unvaccinated or minimally vaccinated mares): a 4-dose series from 3 months, doses 2 and 3 four weeks apart, and dose 4 at 10 months.
- Mares: vaccinate "1 month before foaling."
- Florida: horses "should be vaccinated in January and again in April," with a third dose late summer in active seasons.

**Clinical signs and course:**
- "Initially, horses are quiet and somnolent, with neurologic clinical signs generally occurring 9–11 days after infection."
- "Clinical signs of EEE and VEE include altered mentation, impaired vision, aimless wandering, head pressing, circling" and further signs including seizures and death.
- "Most deaths occur within 2–3 days after the onset of clinical signs."
- "Many horses progress to recumbency within 12–18 hours of onset of neurologic abnormalities."

**Age and breed susceptibility:** "Epidemiologic evidence strongly indicates that horses between 4 months and 4 years old are highly susceptible to EEEV." Three-dose schedules are suggested for horses "< 5 years old." No breed susceptibility is mentioned.

**Human risk:** "Human disease is reported infrequently and generally follows equine infections by ~2 weeks."

## 2. AAEP: https://aaep.org/resource/eastern-western-equine-encephalomyelitis/ (read, HTTP 200)

**Citation:** American Association of Equine Practitioners. "Eastern & Western Equine Encephalomyelitis Vaccination Guidelines." Published April 20, 2020. The page cites Walton TE, Jochim MM, Barber TL, Thompson LH. Cross-protective immunity between equine encephalomyelitis viruses in equids. Am J Vet Res. 1989;50(9):1442-6.

**Key statements:**
- "Immunizations against EEE and WEE are core prophylaxis for all horses residing in or traveling to North America."
- "Vaccines for all three diseases are available as killed products."
- Adults previously unvaccinated: "Administer a primary series of 2 doses with a 3- to 6-week interval between doses as per product label." Revaccinate before the next vector season and annually.
- Pregnant mares previously vaccinated: "Vaccinate 4 to 6 weeks before foaling."
- Foals: "Administer a primary 2-dose series beginning at 4 to 6 months of age." Interval of 4 to 6 weeks between doses 1 and 2. "A third dose should be administered at 10 to 12 months of age prior to the onset of the next mosquito season."
- Note: AAEP's foal schedule (4–6 week interval, third dose at 10–12 months) differs from Merck's (boosters at 30 and 90 days). Cite both or note the difference.

The page does not cover species, CFR, or clinical signs. It covers EEE, WEE, and VEE vaccination only.

## 3. WOAH: https://www.woah.org/en/disease/equine-encephalomyelitis-eastern-and-western/ (failed, HTTP 404)

The server returned a permanent 404. Sending the URL again would fail the same way, so I did not retry. I did not substitute a WOAH page because I could not verify one. The WOAH Terrestrial Manual chapter on EEE is a likely substitute if you want one. I can fetch it if you give me a verified URL.

## 4. PMC: https://pmc.ncbi.nlm.nih.gov/articles/PMC7149415/ (fetched, wrong article)

The PMC record is not an EEE paper. The page is a 2020 genomics paper on *Shewanella algae*:
- Title: "Comparative Genomics Reveals Pathogenicity-Related Loci in Shewanella algae"
- Authors: Wang JH, He GC, Huang YT, Liu PY
- Journal: Can J Infect Dis Med Microbiol. 2020 Mar 30;2020:9205197
- DOI: 10.1155/2020/9205197
- PMCID: PMC7149415

The model-extracted summary of the unread remainder also found no EEE content. Do not cite this record for EEE facts. The correct citation for your EEE section needs a different PMC ID.

## Gaps for your section

- Donkeys, ring-necked pheasants, and whooping cranes are not mentioned on either usable page.
- Llamas are named only in the epizootic list in the Merck page.
- Merck's EEE CFR is a pooled alphavirus range (50%–90%), not an EEE-specific figure.
- Vaccine schedules differ between Merck and AAEP for foals.
- Breed susceptibility is not addressed.

## Summary

Only one of the four URLs yielded article content. It is a single 17-patient retrospective case series (Wilcox et al., 2020), so the findings below come from one small Boston cohort, not from a broad review. Two PubMed URLs returned no content, and the NCBI Bookshelf URL was blocked by a bot check.

## 1. https://pmc.ncbi.nlm.nih.gov/articles/PMC7713729/ (read; full text available)

**Citation:** Wilcox DR, Collens SI, Solomon IH, Mateen FJ, Mukerji SS. "Eastern equine encephalitis and use of IV immunoglobulin therapy and high-dose steroids." *Neurol Neuroimmunol Neuroinflamm.* 2020 Nov 10;8(1):e917. DOI: 10.1212/NXI.0000000000000917. PMID: 33172962. PMCID: PMC7713729. Design: retrospective observational case series, two Boston tertiary centers (Massachusetts General and Brigham and Women's), 2005 to 2019 (censored January 1, 2020). Article type is open access under CC BY-NC-ND. Volume and pages are given as "8(1):e917" (article number, not a page range).

**Cohort:** 17 patients, median age 63 years (IQR 36–70), range 8 months to 78 years, with 3 pediatric cases. 59% male, 94% White. Fifteen patients were 16 or older (in-hospital deaths: 2). One patient was immunosuppressed on rituximab for non-Hodgkin lymphoma (CD19+ count 0).

**Presentation and prodrome**
- Fever 100%, altered mental status 88%, headache 71%. Clinical seizures at presentation 41% overall, 100% of children vs 29% of adults.
- Neck stiffness and photophobia were uncommon (18%). Quote: "Classic signs suggestive of meningitis, including neck stiffness and photophobia, were less common."
- Average prodrome (symptom onset to ED presentation) 3.4 days (SD 3), range 1 to 9 days.
- Exposure was identified in 76% (13/17), and onset was July to September (59% in August).
- **Incubation period is not reported.** The article gives only the prodrome above.

**CSF**
- Lumbar puncture performed within 3 days of presentation in all patients.
- Median WBC 369 cells/mm³ (IQR 185–831); 82% had fewer than 1,000 WBC.
- Median protein 100 mg/dL (IQR 75–145); median glucose 65 mg/dL (normal).
- Neutrophilic predominance in 11/14 with a differential (79%), mean 60.6% of WBCs (SD 22.8). Quote: "A total of 79% (n = 11/14 with differential) of patients had a neutrophilic predominance."
- Two patients had repeat LP at 1 to 3 days with a shift toward lymphocytes.
- Diagnosis: CSF IgM/IgG EIA (Massachusetts DPH, also positive for WNV), confirmed by plaque reduction neutralization test. One patient was diagnosed by CSF EEEV PCR.

**Serum:** median leukocytosis 13,000; myelosuppression during admission in 29% (leukopenia 6%, thrombocytopenia 6%, both 18%).

**MRI**
- All patients had brain MRI. All were abnormal at presentation except the rituximab-treated patient.
- Typical pattern: T2-FLAIR hyperintensity in the bilateral basal ganglia, thalami, and mesial temporal lobes (basal ganglia 9/17, thalamus 7/17, mesial temporal 7/17). Quote: "Affected neuroanatomic regions included the basal ganglia (n = 9/17), thalamus (n = 7/17), and mesial temporal lobe (n = 7/17)."
- Seven cases extended into midbrain and pons. Only one had meningeal enhancement.
- Children had cortical involvement (100% of pediatric cases vs 29% of adults).
- Authors note a trend toward more regions involved with worse disability, though the sample is too small to confirm.

**EEG**
- All but one patient had EEG. Electrographic seizures in 41%.
- Abnormal EEG in 59% overall: electrographic seizures (n=5), generalized rhythmic delta bursts (2), generalized periodic discharges (2), lateralized periodic discharges (2), periodic sharp waves (4), and diffuse delta/theta slowing (12).
- Authors note long-term AED use was needed in 2 of 3 children (67%) and no adults, despite seizures in nearly half of patients.

**Mortality**
- In-hospital mortality 12% (2/17): one immunosuppressed patient died in hospital, and one died after discharge to hospice.
- Authors contrast this with the historical estimate of about 40%. Quote: "This study suggests a lower mortality than previously reported, but a high morbidity rate in EEE."
- They note referral bias, since most patients were transferred to tertiary centers.

**Long-term outcomes**
- Twelve of 15 survivors had follow-up data (median 138 days, range 14 to 1,586).
- Modified Rankin Scale: mRS 3.8 on admission, 3.6 at discharge, median 3 (IQR 0–6) at follow-up.
- Discharge: 12 to acute rehab, 3 home without services, 1 to hospice.
- At follow-up, 11/12 had ongoing disability. Features: cognitive or memory impairment, increased extremity tone, spasticity. Language difficulty in 33% (4), from decreased spontaneous speech to global aphasia. Eight (67%) regained ADL participation. Only one patient (admission mRS 1) had no disability at follow-up.
- Historical comparison (cited in the paper): in earlier outbreaks (1938, 1955, 1956), mortality at follow-up was 68%, and 69% of survivors had paralysis or cognitive impairment. Quote: "Of the survivors, 69% had paralysis or cognitive impairment, with only 31% without a significant impairment at follow-up." Pediatric cases from 1970 to 2010 had 64% significant disability among survivors.

**Prognostic factors**
- Time from admission to IVIG correlated with worse mRS at discharge and follow-up. Abstract reports r = 0.72, p = 0.02 for long-term mRS. The authors caution this is speculative given small size, no matched controls, and confounding by age and severity.
- Steroid use did not correlate with mRS.
- More neuroanatomic regions involved at presentation trended toward worse disability.
- Children had more cortical involvement and more AED need.

**Treatments**
- No specific antiviral exists for EEE. Quote: "There are no specific antiviral treatments for EEE, unlike other viral encephalitides."
- IVIG: 11/17 (65%) received it, with mean time to IVIG 5 days (range 2 to 8).
- High-dose steroids (defined as more than 100 mg prednisone-equivalent/day): 8/17 (47%), with mean time 7 days (range 3 to 27). Six received both IVIG and steroids, two steroids alone, and six neither.
- Antivirals: none reported in the cohort.
- Authors note prior case reports suggest possible IVIG benefit and possible harm from high-dose steroids. IVIG trials in WNV and other arboviruses were inconclusive. Quote: "Case reports suggest possible benefit from treatment with IVIG or negative outcomes with high-dose steroids."
- Authors describe IVIG's theoretical mechanism as antibody neutralization of virus plus IgG-mediated immune suppression.

**Immunopathology and cytokines**
- The main immunologic claim is the early neutrophilic CSF response, described as a "robust early neutrophilic innate immune response to EEEV," later shifting to a lymphocyte-predominant adaptive response. Authors base this on preclinical and pathologic studies, and contrast it with herpesvirus and enterovirus encephalitis, which are typically lymphocytic.
- Authors suggest age-dependent CNS immune changes explain the bimodal age distribution.
- **No cytokine or chemokine measurements are reported** in the text I read.

**Other points relevant to a review**
- Estimated about 5% of EEEV-infected people develop neurologic disease requiring hospitalization; most infections are thought asymptomatic.
- Authors recommend suspicion of EEE in immunocompetent patients with early subcortical imaging abnormalities and CSF neutrophilia.
- Authors conclude that prevention (vector control) is likely the most beneficial measure.

**Note on page content:** The verbatim text covered the full abstract, methods, results, discussion, and references. The tool's summary of the remaining ~30,000 characters was reference and navigation material.

## 2. https://www.pubmed.gov/33172962/ (no content)

The URL returned HTTP 302 to https://pubmed.ncbi.nlm.nih.gov/33172962/. That target returned HTTP 203 with a "Cookies must be enabled" page and no article text. I did not read the abstract or record from this source. The PMC page (item 1) lists PMID 33172962 as the same article.

## 3. https://www.pubmed.gov/34840888/ (no content, identity unknown)

Same result as item 2: HTTP 302 to https://pubmed.ncbi.nlm.nih.gov/34840888/, which returned HTTP 203 with a cookie interstitial and no article content. I cannot identify this article or report any of its contents. This failure is likely permanent for this tool, so resending the URL would probably fail the same way. Retrieving it from a browser or from PubMed directly would be needed.

## 4. https://www.ncbi.nlm.nih.gov/books/NBK557692/ (blocked)

HTTP 200, but the page returned only a "Checking your browser - reCAPTCHA" interstitial (176 characters). No book content was retrieved. I did not identify the title or contents and did not retry. This is a bot-check block, so resending would likely fail the same way. A browser visit would be needed.

## Gaps to fill from other sources

- Incubation period (exposure to onset), which is not in item 1.
- Cytokine or chemokine data for EEE, which item 1 does not report.
- Content of items 2 to 4.

I'll run the OLS4 searches in batches, starting with the HP queries.

The first 27 HP lookups are back. Next batch covers the remaining HP terms.

# EEE CDC page report

**Source rules.** The fetch tool labeled every CDC page "non-preapproved," so quotes are capped at 125 characters and everything else is paraphrased. That is stricter than the public-domain quoting you asked for. No URL returned a 404.

**Verification gaps.**
- Pages 3 and 4 returned the same document (same title, same 116,770 characters). Most lab-specific content (IgM, PRNT, RT-PCR, Form 4, Ct thresholds, larval control) comes only from a model-written summary of unread text, not verbatim.
- Those summaries say some things are "not stated" (incubation, case counts, case-fatality, symptoms). The verbatim text of the same pages states them, so I relied on the verbatim text.
- The PDF the page links to returned a CDC logo artwork file, not the guidelines. The binary was saved locally.

---

## 1. Clinical signs and symptoms (hcp/clinical-signs/index.html)
Fully read, no truncation. Page dates: published and updated May 15, 2024; reviewed Oct. 21, 2026.

- **Key points:** EEE "is a severe disease that occurs in <5% of people infected with the virus." It also says "About a third of patients who develop severe eastern equine encephalitis die" and that half of survivors have neurologic sequelae.
- **Who to consider:** EEE "should be considered in any person with an acute febrile or neurologic illness who has had recent exposure to mosquitoes." Other causes listed include herpes simplex viruses, enteroviruses, West Nile, St. Louis encephalitis, La Crosse, and Powassan.
- **Infection:** "Most persons infected with eastern equine encephalitis virus have no apparent illness."
- **Symptomatic disease:** "Symptomatic persons typically develop a systemic febrile illness that can progress in <5% of individuals to meningitis or encephalitis."
- **Incubation:** "The incubation period for eastern equine encephalitis ranges from 4 to 10 days" and "can be several weeks in patients who are immunocompromised."
- **Neuroinvasive signs:** "can include headache, meningismus, confusion, focal neurologic deficits, seizures, and coma."
- **CSF:** Findings "often include initial neutrophil-predominant then lymphocyte-predominant pleocytosis and elevated protein levels; glucose levels are normal."
- **Imaging:** "neuronal destruction and vasculitis in the cortex, midbrain, and brain stem." It adds "There is minimal involvement of the spinal cord."
- **Outcomes:** "Eastern equine encephalitis is estimated to have a 30% case fatality in people who develop severe disease." Death "usually occurs 2 to 10 days after onset of symptoms but can occur much later."
- **Sequelae:** "Of those who recover, more than half are left with physical or neurologic sequelae." These range from mild brain dysfunction to severe intellectual impairment, personality disorders, seizures, paralysis, and cranial nerve dysfunction. "Many patients with severe sequelae require long-term care and die within a few years."
- **Sidebar:** "Eastern equine encephalitis virus spreads through the bites of infected mosquitoes. Cases are rare but are reported in states with freshwater hardwood swamps."
- **Not on this page:** case counts, incidence, age, treatment, prevention.

## 2. Clinical testing and diagnosis (hcp/diagnosis-testing/index.html)
Fully read, no truncation. Updated Nov. 19, 2025; reviewed Oct. 21, 2026.

- **Primary method:** "Serologic testing is the primary method for diagnosing eastern equine encephalitis."
- **Molecular:** RT-PCR "might be appropriate for patients who are immunocompromised." Some "severely immunocompromised" patients "might require molecular (e.g., RT-PCR) testing for diagnosis."
- **Difficulty:** "Eastern equine encephalitis virus is difficult to isolate from clinical samples." Nearly all isolates and RT-PCR-positive samples came from brain tissue or CSF.
- **IgM diagnosis:** Diagnosis can be made "by the detection of eastern equine encephalitis virus-specific IgM antibodies in serum or CSF," combined with a consistent clinical picture in an endemic area.
- **Confirmation:** A positive IgM "should be confirmed by neutralizing antibody testing at a state public health laboratory or CDC."
- **Availability:** IgM testing is "available commercially, at some state health departments, and at CDC." Some tests are not available at CDC; the page refers readers to the CDC Test Directory.
- **Submission:** "Specimens should be submitted to CDC through state health departments."
- **Reporting:** EEE is "a nationally notifiable condition."
- **Numbers:** None.

## 3. Human disease (mosquitoes/guidelines/eastern-equine-encephalitis/human-disease.html)
The page is the "Guidelines for Eastern Equine Encephalitis Virus Surveillance and Control" (Oct. 21, 2026). It was truncated at 39,903 of 116,770 characters. Verbatim facts below come from the first part. Items marked **[summary]** come only from the model summary of the unread part.

**Ecology and transmission (verbatim):**
- EEE virus "is an alphavirus endemic to the United States." It is "maintained in the environment mainly by cycling between birds and mosquitoes inhabiting freshwater hardwood swamps."
- Principal enzootic vector: "the ornithophilic mosquito *Culiseta melanura*." Most cases "occur in eastern or Gulf Coast states."
- Primary bridge vectors by region:
  - Northeast and Mid-Atlantic: *Coquillettidia perturbans*, *Aedes canadensis*, *Ae. sollicitans*, *Culex salinarius*.
  - Southeast: *Cq. perturbans*, *Ae. canadensis*, *Cx. salinarius*, *Cx. erraticus*.
  - Midwest: *Cq. perturbans*.
- "Horses and humans are considered dead-end hosts because they do not develop high enough levels of EEE virus in their blood to infect feeding mosquitoes."
- "*Culiseta melanura* is not considered to be an important vector of EEE virus to people because it feeds almost exclusively on birds."
- Organ transplant: "one organ donor transmitting the infection to three organ transplant recipients." Blood transfusion: "Although not documented, EEE virus likely can be transmitted from person-to-person through blood transfusions."
- Late summer: bird populations disperse, and swamp mosquitoes may bite outside swamp habitat, which can spill the virus over to other hosts.

**Epidemiology (verbatim):**
- First human cases: "a 1938 outbreak in southeastern Massachusetts." Later outbreaks in New Jersey in the 1950s.
- Seasonality: "with >80% of reported human cases having an illness onset during July through September."
- Counts: "During 2003–2018, an average of eight EEE disease cases were reported annually in the United States (range = 4–21 cases/year)." "However, in 2019, 38 cases were reported nationally."
- The page says the reasons for the 2019 increase "are unknown."

**Clinical (verbatim):**
- "Most persons infected with EEE virus have no apparent illness."
- Incubation: "typically ranges from 4 to 10 days but can be several weeks in people who are immunocompromised."
- Symptomatic: "characterized by fever, chills, malaise, arthralgia, and myalgia."
- "Most people recover completely in 1 to 2 weeks unless central nervous system involvement is present."
- "Less than 5% of infected individuals develop meningitis or encephalitis."
- Infants: "neurologic disease often occurs soon after onset." Older children and adults: encephalitis "may occur after several days of systemic illness."
- Neuroinvasive signs: "headache, confusion, focal neurologic deficits, meningismus, seizures, or coma."
- CSF: "an initial neutrophil-predominant pleocytosis, shifting to a lymphocyte-predominance, and elevated protein levels; glucose levels are normal."
- MRI: T2-weighted images "often show areas of increased signal in basal ganglia and thalami."
- Age: "Persons aged >50 and <15 years seem to be at greatest risk for developing severe disease when infected with EEE virus." The symbols are as printed; the intended meaning is unclear.
- Fatality and sequelae: "estimated to have a 30% case fatality rate" and "results in neurologic sequelae in >50% of survivors." Death "typically occurs 2 to 10 days after symptom onset but can occur much later."
- Differential: West Nile, La Crosse, St. Louis encephalitis, and Powassan viruses, plus herpes simplex and enteroviruses.

**Prevention and treatment:**
- **[summary]** "Without an effective vaccine for people, the best way to prevent mosquito-borne disease is by preventing mosquito bites." Personal measures include EPA-registered repellents and emptying or covering water-holding items weekly.
- **[summary]** One study showed methoprene larval control at "81% efficacy" over "5-weeks post-treatment." The page notes "Few studies have shown efficacy of larval control methods against EEE virus vectors."
- Treatment: not addressed in the read text. The page links to a Treatment and Prevention page that was not read.

## 4. Laboratory diagnosis and testing (mosquitoes/guidelines/.../laboratory-diagnosis-and-testing.html)
This URL returned the same document as page 3, with the same 116,770-character length and the same first 39,884 characters verbatim. Its lab content appears only in the summary.

**[summary; not verbatim]:**
- IgM is the "front-line" serologic assay. A convalescent sample "taken at least 14 days following the acute sample should be obtained."
- PRNT is the confirmatory test. The page says "no commercially-produced or FDA-approved molecular EEE virus diagnostic tests are available."
- Virus isolation uses Vero or C6/36 cells. Immunohistochemistry is recommended for suspected fatal cases.
- EEE virus is an HHS Select Agent. Positive samples must be reported via Form 4 "within 7 calendar days of identification."
- Mosquito pools should contain "50 specimens or less." RT-PCR: positive is Ct ≤ 37, negative is Ct > 37.

**Summary contradictions:** Page 4's summary says incubation and case-fatality are "not stated." The verbatim text of the same document gives both (4 to 10 days; 30%).

## 5. Historic data 2003–2025 (eastern-equine-encephalitis/data-maps/historic-data.html)
Fully read, no truncation. Updated Sept. 16, 2026.

- The page contains no case counts or rates in text. The figures are in interactive ArboNET dashboards that were not captured.
- "All data are finalized as of September 16, 2026."
- Sidebar: "Cases are rare but are reported in states with freshwater hardwood swamps."
- Limitations (paraphrased):
  - Underreporting affects all surveillance systems.
  - Mild non-neuroinvasive cases are more often missed.
  - Data are by county of residence, not county or state of exposure.
  - Non-human surveillance varies, and absence of reports should not be read as no risk.
  - There is a reporting lag.

---

## Cross-page gaps and conflicts
- **Treatment:** no page read addresses it. Not read: https://www.cdc.gov/eastern-equine-encephalitis/hcp/treatment-prevention/index.html (linked from pages 1 and 2).
- **Case counts and incidence:** only page 3 gives numbers (the 2003–2018 average of eight cases a year, range 4–21, and 38 in 2019). Current national counts are in the dashboards on page 5, not captured.
- **Age:** only page 3 gives age data, and the notation is ambiguous.
- **Consistent figures across pages:** 4 to 10 day incubation, <5% progression to meningitis or encephalitis, 30% case-fatality, and more than half of survivors with sequelae.
- **Not read in full:** the remaining 76,867 characters of page 3, the remaining 76,886 of page 4, and the 398,410 characters of the PDF that were not read at all.

**URLs read:**
- https://www.cdc.gov/eastern-equine-encephalitis/hcp/clinical-signs/index.html
- https://www.cdc.gov/eastern-equine-encephalitis/hcp/diagnosis-testing/index.html
- https://www.cdc.gov/mosquitoes/guidelines/eastern-equine-encephalitis/human-disease.html
- https://www.cdc.gov/mosquitoes/guidelines/eastern-equine-encephalitis/laboratory-diagnosis-and-testing.html
- https://www.cdc.gov/eastern-equine-encephalitis/data-maps/historic-data.html
- https://www.cdc.gov/eastern-equine-encephalitis/media/pdfs/2024/09/EasternEquineEncephalitis-SurveillanceControlGuidelines_508-h.pdf (returned a logo artwork file, not the guidelines; a retry would fail the same way)

HP is complete. Next are the UBERON and CL lookups.

I could not give you the full abstracts verbatim. The source is a non-preapproved site, so I can quote at most 125 characters per source and must paraphrase the rest. Each entry below has the metadata and a paraphrased summary. The raw `abstractText` field is in each Europe PMC record. You can get it by running the same URLs with `curl` (for example, `curl -s "<URL>" | python3 -m json.tool`), or from the DOI.

**Truncation:** Each response was cut at about 40,000 characters. The raw JSON covers only the first part of each page. The rest was summarized by a model, so I have marked those PMIDs as unverified. Please check them in Europe PMC before citing. The hit counts from the raw JSON were 645, 98, 237, and 363. The records that appeared in full are marked "raw JSON."

## Query 1: "eastern equine encephalitis virus" AND pathogenesis (hitCount 645)

**Raw JSON records:**
- **PMID 40774241 | PMCID PMC12493260 | DOI 10.4269/ajtmh.24-0693.** Medina G et al., "Eastern Equine Encephalitis Virus Exhibits More Charged Amino Acids in Its Envelope Proteins, Compared to Madariaga Virus." *Am J Trop Med Hyg*, 2025 (vol 113, issue 4). Brief report. It compares structural polyprotein sequences of Madariaga virus (MADV) with EEEV. EEEV has more histidine residues. MADV has four positively charged substitutions in E2, E3, and E1. The authors suggest some of these differences may affect virulence.
- **PMID 42515544 | PMCID PMC13431584 | DOI 10.3390/v18070692.** Umar M et al., "Eastern Equine Encephalitis Virus Complex: Human Disease, Diagnosis and Treatment." *Viruses*, 2026 (18(7):692). Review. It covers human cases, diagnosis, and management. It notes there are no vaccines or specific therapeutics, and many survivors have long-term neurological sequelae. It calls for rapid diagnostics, therapeutics, and vaccines.
- **PMID 39769082 | PMCID PMC11680025 | DOI 10.3390/ijms252413318.** Kordowitzki P, "Eastern Equine Encephalitis Virus: The Importance of Metabolism and Aging." *Int J Mol Sci*, 2024 (25(24):13318). Review. It links host metabolism, the VLDLR receptor (including the W132G variant), and age-related susceptibility, with juvenile animals most affected.
- **PMID 43059458 | PMCID PMC13788402 | DOI 10.2807/1560-7917.es.2026.31.46.2600997.** Staples JE, Gould CV, "Emerging vector-borne viral diseases: evolving clinical presentations and new populations at risk." *Euro Surveill*, 2026. Editorial with no abstract in the record. It is general, so it is low priority for EEEV.
- **PMID 42695606 | PMCID PMC13556978 | DOI 10.1080/21505594.2026.2714605.** Xiang Z et al., "A conserved E1 stem motif functions as a virulence switch in the emerging Getah virus." The journal name (*Virulence*) and the abstract come from the model summary. This is Getah virus, not EEEV, so it is peripheral.

**Unverified (model summary only; check PMIDs in Europe PMC):**
- PMCID PMC12172491, J Virol 2025: "Basic patches on the E2 glycoprotein of eastern equine encephalitis virus influence viral vascular clearance and dissemination in mice." The PMID was not shown in the summary.
- PMCID PMC12295480, *Int J Mol Sci* 2025: "Modeling Virus-Associated Central Nervous System Disease in Non-Human Primates." This is a general CNS review that includes EEE.
- Not EEEV, so skipped: PMC12939000 (VEEV and cGAS-STING), PMC13808450 (VEEV liver organ-on-chip), PMID 41537597 (VEEV 4'-fluorouridine resistance, raw JSON, PMC12911897), and the HHV-6, West Nile, and chikungunya hits.

## Query 2: "eastern equine encephalitis virus" AND microRNA (hitCount 98)

The microRNA restriction retrieved mostly general EEEV reviews. Only one hit is about EEEV RNA regulation, and it is a preprint with no PMID.

**Raw JSON records:**
- **PMID 40026316 | PMCID PMC11869868 | DOI 10.1016/j.imj.2025.100167.** Parashar B, Malviya R, Sridhar SB, Wadhwa T, Talath S, Shareef J, "Eastern equine encephalitis virus: Pathogenesis, immune response, and clinical manifestations." *Infect Med (Beijing)*, 2025 (4(1):100167). Review. It covers transmission, pathogenesis, immune evasion, and survivor impairments. It notes that climate change may be expanding the virus's range.
- **PMID 40764487 | PMCID PMC12325700 | DOI 10.1038/s41467-025-62513-3.** Alcorn MDH et al., "Three positively charged binding sites on the eastern equine encephalitis virus E2 glycoprotein coordinate heparan sulfate- and protein receptor-dependent infection." *Nat Commun*, 2025 (16:7227). Three basic E2 clusters bind heparan sulfate and overlap with protein-receptor sites (VLDLR, ApoER2, LDLR). Disrupting these interactions reduces disease in mice and mosquito infectivity.
- Skipped as not EEEV-specific: PMID 42482987 (PMC13384877, ncRNA review), PMID 41662525 (PMC12913014, Sindbis nsP2 and RNAi in *Aedes aegypti*), and PMID 40530855 (PMC12282143, general miRNA-virus review).

**Unverified (model summary only):**
- PMID 42585262 (PMC13561425, *PLoS Pathog* 2026): VEEV lymph node infection in mice. It is about VEEV, not EEEV.
- PMID 42645611 (PMC13518404, *J Neurovirol* 2026): review of how arboviruses invade the CNS. It is general.
- **No PMID.** A bioRxiv preprint (listed as PPR80275, 2019) covers miR-142-3p binding sites in the EEEV 3′ UTR and their effect on virulence. This is the most relevant microRNA hit. The record has no PMID or PMCID, and the title was truncated in the summary. Search Europe PMC by title to get its identifiers.
- Skipped: PMID 42139316 (HCV interactome) and PMID 38932154 (chikungunya 3′ UTR).

## Query 3: "eastern equine encephalitis" AND (neuropathology OR "brain pathology" OR autopsy) (hitCount 237)

**Raw JSON records:**
- **PMID 37339758 | PMCID PMC10397450 | DOI 10.4269/ajtmh.23-0047.** Langsjoen RM et al., "Eastern Equine Encephalitis Virus Diversity in Massachusetts Patients, 1938-2020." *Am J Trop Med Hyg*, 2023 (109(2):387-396). This is the most relevant brain-pathology paper. The authors used FFPE brain tissue from five patients (2004-2020) and scrapings of historical slides from the 1938 human case. In situ hybridization confirmed EEEV RNA in all contemporary samples. They sequenced genomes and found compartmentalized, mostly nonsynonymous intrahost variants.
- **PMID 42198751 | PMCID PMC13211456 | DOI 10.3390/v18050548.** Boghdeh-Olson NA et al., "Application of a Blood-Brain Barrier Organ-on-a-Chip Model for Assessment of Countermeasure Efficiency Against Eastern Equine Encephalitis Virus." *Viruses*, 2026 (18(5):548). A human neurovascular-unit chip model. EEEV causes time-dependent barrier disruption and inflammation that tracks viral load. Brain-side infection produces a stronger inflammatory response than vascular infection.
- **PMID 40988382 | PMCID PMC12460270 | DOI 10.1177/10406387251362241.** Countrymann K, Ruby R, Miller AD, "A retrospective study of 171 cases of equine meningoencephalomyelitis in the United States, 1996-2023." *J Vet Diagn Invest*, 2026 (38(1):100-111). Among 31 viral cases, EEEV was found in 10. In 59 of 171 horses (68%), the histopathology did not support a definitive diagnosis.
- Reviewed and listed: PMID 42515544 (see Query 1) and PMID 43059458 (see Query 1).
- Skipped: PMID 40012611 (PMC11861355, general editorial on nervous-system viral pathology) and PMID 42695606 (Getah virus, see Query 1).

**Unverified (model summary only):**
- PMID 37141170 (PMC10392367, *Am J Clin Pathol* 2023): anti-dsRNA immunohistochemistry as a screen for viral encephalitis. It is general.
- PMID 43093907 (PMC13808493, *Viruses* 2026): review of neurotropism in epidemic and pandemic viruses. It is general.

## Query 4: "eastern equine encephalitis" AND ("magnetic resonance" OR MRI OR neuroimaging) (hitCount 363)

**Raw JSON records:**
- **PMID 39969305 | PMCID PMC11688096 | DOI 10.1097/md.0000000000041170.** Garcia-Dominguez MA, Moonis M, Kipkorir V, Srichawla BS, "The clinical and radiographic features of eastern equine encephalitis: A single-center retrospective case series." *Medicine (Baltimore)*, 2024 (103(52):e41170). Four patients with EEE confirmed by CSF IgM. MRI showed T2 hyperintensities in the basal ganglia, thalamus, and cortex, and two cases showed encapsulation. All four had seizures. One of four died, and one recovered with MRI abnormalities resolved.
- **PMID 42331366 | PMCID PMC13309202 | DOI 10.1503/cmaj.252021.** Cheng BYC, Gallant RC, Xu R, Mertz D, "Neuroinvasive eastern equine encephalitis in a previously healthy 56-year-old woman." *CMAJ*, 2026 (198(24):E938-E941). Case report. The record has no abstract field.
- PMID 42515544 (Umar review) and PMID 43059458 (Staples editorial) also appeared (see Query 1).
- **Partial record, PMID not visible:** a European Academy of Neurology and ESCMID guideline on infectious encephalitis in adults (*Eur J Neurol*, 2026; PMCID PMC13650609 per the summary). The PMID was cut off in the raw JSON, so I cannot give one.
- Skipped as not EEE: PMID 42405369 (Powassan case), PMID 42116738 (enterovirus in multiple sclerosis), and PMID 39353873 (West Nile case series).

**Unverified (model summary only):** PMID 41737410 (West Nile, skipped) and PMID 40858100 (Jamestown Canyon virus optic neuritis, PMC12590962, skipped).

## Notes for the review
- Priority papers for pathophysiology and brain pathology: 37339758, 40764487, 40026316, 42198751, 39969305, and 40988382. Review articles with EEEV content: 42515544 and 39769082.
- Records that are tagged "Unverified" above came from a model summary of the truncated text. Check their PMIDs in Europe PMC before citing.
- For full abstracts, use the DOIs above or run the query URLs yourself. The `abstractText` field contains HTML tags (for example, `<i>` and `<h4>`) that you will need to strip.

The URLs read were:
1. https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%22eastern%20equine%20encephalitis%20virus%22%20AND%20pathogenesis&format=json&pageSize=15&resultType=core
2. https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%22eastern%20equine%20encephalitis%20virus%22%20AND%20%22microRNA%22&format=json&pageSize=10&resultType=core
3. https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%22eastern%20equine%20encephalitis%22%20AND%20%28neuropathology%20OR%20%22brain%20pathology%22%20OR%20autopsy%29&format=json&pageSize=10&resultType=core
4. https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%22eastern%20equine%20encephalitis%22%20AND%20%28%22magnetic%20resonance%22%20OR%20MRI%20OR%20neuroimaging%29&format=json&pageSize=10&resultType=core

UBERON and CL are done. The last batch covers GO, NCIT and CHEBI.

## 1. CDC HCP page: Treatment and Prevention

**URL read:** https://www.cdc.gov/eastern-equine-encephalitis/hcp/treatment-prevention/index.html (HTTP 200)
**Dates on page:** "Oct. 21, 2026" at top. "Published: May 15, 2024"; "Updated: May 14, 2024"; "Reviewed: October 21, 2026".
**Content source:** National Center for Emerging and Zoonotic Infectious Diseases (NCEZID)

**Treatment**
- Key point: "There is no specific treatment for eastern equine encephalitis; clinical management is supportive."
- Patients with severe meningeal symptoms often need pain control for headaches, antiemetic therapy, and rehydration for nausea and vomiting.
- Encephalitis patients need close monitoring for "elevated intracranial pressure, seizures, and inability to protect their airway."

**Prevention**
- "No eastern equine encephalitis virus vaccines are available for use in humans."
- Prevention "depends on personal protective measures to decrease exposure to infected mosquitoes." These include insect repellent, long-sleeved shirts and pants, treating clothing and gear with 0.5% permethrin, and controlling mosquitoes indoors and outdoors. The page links to the CDC Mosquitoes prevention page.
- Transmission by transplant and transfusion: EEEV has been documented as transmitted through solid organ transplantation, and "likely can be transmitted through blood transfusions."
- Blood donation: people recently diagnosed "should not donate blood for 120 days (4 months) after their illness."
- Transplant- or transfusion-associated infections should be reported promptly to the state or local health department.

**Sources listed on the page (verbatim)**
- Pouch SM, Katugaha SB, Shieh WJ, Annambhotla P, Walker WL, Basavaraju SV, et al. Transmission of eastern equine encephalitis virus from an organ donor to 3 transplant recipients. *Clin Infect Dis.* 2019;69(3):450-458. doi: 10.1093/cid/ciy923
- Armstrong PM, Andreadis TG. Eastern equine encephalitis virus in mosquitoes and their role as bridge vectors. *Emerg Infect Dis.* 2010;16(12):1869-1874. doi: 10.3201/eid1612.100640

## 2. MMWR Notes from the Field, 2019 outbreak

**URL read:** https://www.cdc.gov/mmwr/volumes/69/wr/mm6902a4.htm (HTTP 200)

**Citation (suggested by CDC):** Lindsey NP, Martin SW, Staples JE, Fischer M. *Notes from the Field: Multistate Outbreak of Eastern Equine Encephalitis Virus — United States, 2019.* MMWR Morb Mortal Wkly Rep 2020;69:50–51. DOI: 10.15585/mmwr.mm6902a4. Weekly, January 17, 2020, 69(2);50–51. Page "Last Reviewed: January 16, 2020."

**Numbers (all as of October 15, 2019, per the text; CDC says the counts are provisional)**
- Baseline: "During 2003–2018, an average of eight EEEV disease cases were reported annually in the United States (range = 4–21 cases)."
- Total: "34 cases of EEEV disease from 21 counties in seven states."
- By state: Massachusetts (12), Michigan (10), Connecticut (4), New Jersey (3), Rhode Island (3), North Carolina (1), Tennessee (1). These sum to 34.
- Onset dates: "June 18 to September 20, 2019." 21 (62%) had onset in August.
- Clinical: 32 (94%) encephalitis; 2 (6%) meningitis.
- Sex: 26 (76%) male.
- Age: "The median age was 64 years (range = 5–78 years); 21 (62%) of the 34 patients were aged ≥60 years."
- Hospitalization: "All 34 patients were hospitalized; 12 (35%) died."
- Time to death: "Deaths occurred a median of 12 days after illness onset (range = 4–38 days)."
- Fatal cases: 10 (83%) male; median age 72 years (range 58–78).
- Case-fatality by age: "seven of 11; 64%" for ages ≥70 years; "five of 23" (22%) for ages <70 years.
- Context: "EEEV neuroinvasive disease is estimated to have a 30% case-fatality rate with approximately half of survivors left with neurologic sequelae."
- The authors say "These preliminary data for 2019 represent the largest number of cases reported in a single year since that time" (since the 1930s and 1950s outbreaks).
- Figure: the county map is titled "Number of reported cases of Eastern equine encephalitis virus disease (N = 34), by county of residence — United States, 2019."

Reference 5 on the page prints the page range as "99–1006", which looks like a typo. Check the original before citing it.

## 3. Emerging Infectious Diseases article

**URL read:** https://wwwnc.cdc.gov/eid/article/27/8/20-3730_article (HTTP 200)

The page was too long for one read. The first 39,937 of 58,701 characters came back verbatim. The rest was a model-generated summary. I read the verbatim part in full, which covers the abstract, the four case descriptions, the diagnostics, the epidemiology, the discussion, and references 1–24.

**Citation (from the verbatim page):** Brown SC, Cormier J, Tuan J, Lier AJ, McGuone D, Armstrong PM, Kaddouh F, Parikh S, Landry ML, Gobeske KT. Four Human Cases of Eastern Equine Encephalitis in Connecticut, USA, during a Larger Regional Outbreak, 2019. *Emerg Infect Dis.* 2021;27(8), August 2021. CME release date July 21, 2021.

The summary gives the page range 2042–2051 and DOI 10.3201/eid2708.203730. Those came from the summary, not the verbatim text, so verify them before citing.

**Important discrepancy:** The summary says the page "does not contain the article's results." That is wrong. The verbatim text I read contains the full results, so use the verbatim text and ignore that statement.

**What it is about:** A case series of four human EEE cases at a single Connecticut hospital within 3 weeks in 2019. The authors describe the clinical course, the diagnostic failure of commercial IFA testing, and the local epidemiology.

**Key numbers (verbatim)**
- "During 3 weeks in 2019, 4 human cases of Eastern equine encephalitis (EEE) were diagnosed at a single hospital in Connecticut, USA."
- National context: "only 4–8 human cases are diagnosed nationally in a typical year; before 2019, Connecticut had only 1 human case, in 2013." In 2019, "human cases climbed to 38 nationally, and 19 of these were in New England, representing the largest EEE outbreak in 50 years."
- Incubation: "Human Eastern equine encephalitis (EEE) disease develops 4–10 days after arboviral transmission."
- Severity: "Neuroinvasive EEE occurs in just 5% of cases, but mortality rates exceed 30%."
- IgM timing: "EEEV IgM usually becomes measurable 3–8 days after infection."
- Case 1: 77-year-old woman, died on day 22 of illness. Confirmed by CDC: MIA IgM positive and PRNT titers.
- Case 2: 73-year-old man, died on day 10 after compassionate extubation. PRNT-confirmed on day 9.
- Case 3: 64-year-old man. Postmortem CSF retested by CDC was IgM positive, confirmed by PRNT 1:16.
- Case 4: 42-year-old man. CDC PRNT titer 1:4,096. Discharged to inpatient hospice after 6 weeks.
- Diagnostics: commercial IFA at 1:4 dilution was negative for all cases. Turnaround at CDC "improved from 3–4 weeks to <10 days."
- Treatment: empiric IVIg, methylprednisolone, and plasma exchange were used. Case 1 had "fleeting small improvements." Cases 2 and 3 did not improve.
- Surveillance: mosquitoes were trapped at "92 fixed-trapping sites in Connecticut" during June–October 2019. EEEV-positive mosquitoes first appeared in "late July 2019, ≈4 weeks earlier than other years."
- Vectors: "21,880 Cs. melanura mosquitoes were collected in Connecticut during 2019, which is 2.4 times the annual average during 2001–2018."
- Weather: temperatures were "2.4°F above average through the summer and 2.6°F warmer during the winter"; the region had "11 inches more precipitation than normal."
- Scale: "EEEV-positive mosquito counts ... reach[ed] 20 times normal in Connecticut and 200 times normal in Massachusetts."

## 4. CDC current-year data page

**URL read:** https://www.cdc.gov/eastern-equine-encephalitis/data-maps/current-year-data.html (HTTP 200)
**Title:** "Current Year Data (2026)"

**No case counts are present in the retrieved HTML.** The page links to an ArboNET data view ("View the data for eastern equine encephalitis"), and the numbers are not in the static text. To get the 2026 counts, you would need the interactive view, which I could not read.

What the page does state:
- "Data are current as of November 17, 2026."
- "These data are preliminary and subject to change."
- "Current season data are updated every one to two weeks during June through December."
- "Due to delays in reporting, state, territorial, and local health departments may have more up-to-date information than what is presented here."
- Data are reported by county of residence, not the location of exposure.
- Page dates: "Updated: November 17, 2026"; "Reviewed: November 17, 2026"; "Published: May 15, 2024."

All four URLs returned HTTP 200, so none failed. Pages 1, 2, and 4 are CDC pages, and the fetch tool labeled them non-preapproved, so I kept quotes short. The EID page is a journal page, so the same limits apply to it.

I could not give you full verbatim abstracts. This source is not on the preapproved list, so I can only quote up to 125 characters and must otherwise paraphrase. Below are the metadata for each relevant record and a paraphrased abstract. Your own `curl` of these URLs will return the `abstractText` field in full.

Two other limits apply:
- **Truncation:** Each JSON response was cut at about 40,000 characters. A model summarized the rest, so records marked "summary-only" are not verified against the raw JSON. Check their PMIDs on PubMed before citing.
- **PMID caution:** For the Scientific Reports article (PMID 41942586), Europe PMC links it to a preprint by "title-first author match," not by a verified identifier. Confirm it independently.

Hit counts (verbatim): Query 1 = 686; Query 2 = 1,423; Query 3 = 785; Query 4 = 143.

## Query 1: EEE epidemiology, surveillance, incidence

- **PMID 42132354** | PMCID PMC13173428 | "Eastern equine encephalitis-104 horses (1979-2017)." | J Vet Intern Med, 2026 | verbatim record. Retrospective case series of 104 horses with EEE (1979–2017). Most cases occurred in summer. Annual precipitation was associated with more cases. Case fatality was 90% (94/104). Recumbency, seizures, and CSF/leukogram changes were associated with death.
- **PMID 42060520** | PMCID PMC13132256 | "Notes from the Field: Increase in Eastern Equine Encephalitis Virus Activity - Vermont, 2023-2024." | MMWR 75(16), 2026 | verbatim. Describes rising EEEV activity in Vermont mammals and mosquitoes in 2023–2024. Gives background on the 2010 serosurvey, the 2011 emu farm outbreak, and mosquito surveillance from 2012. Reports 2 human and 4 animal cases during 2012–2022.
- **PMID 42515544** | PMCID PMC13431584 | "Eastern Equine Encephalitis Virus Complex: Human Disease, Diagnosis and Treatment." | Viruses 18(7), 2026 | verbatim. Review of human disease, diagnosis, and management. No vaccine or specific therapeutic exists, and many survivors have long-term sequelae. Lists gaps in rapid diagnostics, therapeutics, and vaccines.
- **PMID 39559180** | PMCID PMC11570922 | "Re-emergence of Eastern equine encephalitis: A looming threat in the era of climate change." | New Microbes New Infect, 2024 | summary-only. Per the summary, the record has no abstract and is a letter.
- **PMID 39769082** | PMCID PMC11680025 | "Eastern Equine Encephalitis Virus: The Importance of Metabolism and Aging." | Int J Mol Sci, 2024 | summary-only. Review of how host metabolism and age affect EEEV disease. Juveniles are especially vulnerable, and the summary notes the receptor VLDLR.

Skipped from Query 1 (about 8 records): PMC13676342 (La Crosse, NC), 42531165 (MMWR WNV 2024), 43059458 (Euro Surveill editorial), 41973733 (Canada hospitalizations), 40504766 (MMWR WNV 2023, summary-only), 41966747 (Alpine chamois), 42778602 (Nature, general emerging diseases), 42655741 (chikungunya transfusion). None is EEE-specific.

## Query 2: EEEV and Culiseta melanura / vectors

- **PMID 41144318** | PMCID PMC12823282 | Howard et al., "Eastern equine encephalitis virus and identification of host bloodmeal sources from individual Culiseta melanura ... in central New York State." | J Med Entomol 63(1), 2026 | verbatim. Tested blood-fed Cs. melanura by qRT-PCR. In 2018, 16 of 577 were positive; in 2022, 6 of 606. Bloodmeal hosts were identified for 17 of 22 mosquitoes, mostly passerines. Red-winged blackbirds were an early bloodmeal source. Authors suggest birds contribute to EEEV introduction and re-emergence.
- **PMID 42191354** | PMCID PMC13211986 | "Influence of time of day and insecticide treatment on the abundance of Culiseta melanura ... in resting boxes." | J Med Entomol 63(3), 2026 | verbatim. Field study in southwestern Michigan. Abundance peaks at noon and is lowest at midnight. Boxes treated with microencapsulated lambda-cyhalothrin reduced abundance by more than 90%, lasting at least 30 days. Supports treated resting boxes as an EEEV vector-control tool.
- **PMID 42135883** | PMCID PMC13436511 | "Mosquito feeding patterns in the context of West Nile and eastern equine encephalitis viruses in eastern Ontario, Canada." | Med Vet Entomol 40(3), 2026 | partly verbatim; the abstract is cut off in the raw JSON. DNA barcoding identified 313 bloodmeals. Culex mostly fed on birds, while other species mostly fed on mammals, with eastern cottontails the most common. Notes possible bridge-vector pathways to humans. The host community was not fully sampled.
- **PMID 42157587** | no PMCID | "Eastern equine encephalitis virus infection in an American pygmy goat." | J Vet Diagn Invest 38(6), 2026 | verbatim. Case report of a 4.5-year-old goat with neurologic signs. Confirmed postmortem by RT-qPCR and immunohistochemistry. Lesions were confined to the CNS (polioencephalomyelitis and meningitis).
- **PMID 38587266** | no PMCID | "Enhancing Eastern Equine Encephalitis Virus Surveillance in New Jersey: Optimized Collection of Culiseta melanura." | J Am Mosquito Control Assoc, 2024 | summary-only. Corrugated plastic resting boxes caught the most bloodfed Cs. melanura. Non-CO2 CDC light traps caught more host-seeking mosquitoes. Authors recommend these methods.
- **PMID 42331366** | PMCID PMC13309202 | "Neuroinvasive eastern equine encephalitis in a previously healthy 56-year-old woman." | CMAJ, 2026 | summary-only. The record has no abstract field.
- **Preprint, no PMID** | medRxiv DOI 10.64898/2026.07.29.26359272 | "Spatiotemporal Dynamics of West Nile Virus and Eastern Equine Encephalitis Virus in Georgia ... (2001-2025)" | 2026 | verbatim. Bayesian models found EEEV transmission associated with wetland cover and precipitation. WNV was associated with urban land cover.
- **Preprint, no PMID in record** | EcoEvoRxiv DOI 10.32942/x2vm0k | "Linking hosts, landscapes, and climate to advance zoonotic arbovirus forecasting" | 2025 | verbatim. Florida sentinel chicken surveillance with environmental and eBird data. The authors suggest spring migrants amplify EEEV, residents sustain it in summer, and overwintering birds may act as reservoirs. Possible Scientific Reports version: PMID 41942586, PMCID PMC13216555 (see caution above).
- **Preprint, no PMID** | bioRxiv DOI 10.1101/2025.01.13.632694 | "Transmission Dynamics of Eastern Equine Encephalitis: Global Sensitivity Analysis and SHAP Parameter Importance in an Age-Structured Vector-Host Model" | 2025 | summary-only. Mosquito biting rate is the main driver of transmission. Adult bird mortality underlies cyclic and stable patterns.

Tangential from Query 2: PMID 42247440 (PMCID PMC13240903), "RNA metagenomic profiling of mosquito viromes ... in Quebec," PLoS One, 2026. The visible abstract does not discuss EEEV.

## Query 3: 2019 outbreak, human

No article about the 2019 US outbreak itself was returned. The closest is the following:
- **PMID 40305306** | PMCID PMC12044248 | "Powassan and Eastern Equine Encephalitis Virus Seroprevalence in Endemic Areas, United States, 2019-2020." | Emerg Infect Dis 31(5), 2025 | verbatim. Blood-donor serosurvey in endemic counties after historically high 2019 case counts. EEEV infection was found in one county (estimated seroprevalence 1.62%). Authors suggest investigating higher-prevalence areas for transfusion and transplant risk.

Other Query 3 hits are duplicates from Queries 1–2 or are tangential: PMID 42645611 (PMCID PMC13518404, CNS arboviral review, summary-only) and the Query 1 items listed above. Skipped: 42531165, 41973733, 42655741, 42778602.

## Query 4: Madariaga virus

- **PMID 42118771** | PMCID PMC13189421 | "Transmission potential of Culex and Aedes species for Madariaga virus, a member of the eastern equine encephalitis virus complex." | PLoS Negl Trop Dis 20(5), 2026 | verbatim. Six mosquito species were orally exposed. At 14 days, five of six had virus in bodies, legs, and saliva. Cx. quinquefasciatus had no positive saliva. Ae. taeniorhynchus is suggested as a possible amplification and bridge vector.
- **PMID 42671203** | no PMCID | "Entomological surveillance in Caribbean wetlands of Colombia reveals Madariaga virus Lineage III in mosquito populations." | Trans R Soc Trop Med Hyg, 2026 | verbatim. Of 136 mosquito pools (2,984 mosquitoes), 8 (5.9%) were MADV-positive across five taxa. Minimum infection rate was 2.68 per 1,000. Sequences fell in Lineage III.
- **PMID 42611357** | PMCID PMC13486407 | "An experimental multiplex PCR/RT-PCR for detection of the main viruses associated with equine neurological disease." | Braz J Microbiol 57(1), 2026 | verbatim. Multiplex assay that includes MADV and EEEV among other equine neurovirus targets. Peripheral to EEE but relevant to diagnostics. Has an erratum (PMID 42690249).
- **PMID 41600727** | PMCID PMC12846461 | "Isolation of Madariaga Virus (MADV) in a Horse Coinfected with Equine Infectious Anemia in Venezuela: A Review of MADV Circulation in the Country." | Vet Sci, 2026 | title verbatim; abstract summary-only. MADV was isolated from a horse in Venezuela. The genome closely matched a 2016 human case and a 2002 Colombian horse isolate.
- **PMID 41849539** | PMCID PMC12991413 | "Investigation of neurotropic arboviruses in wild and domestic animals in Amazon region, 2023-2024." | Mem Inst Oswaldo Cruz, 2026 | summary-only. In northern Brazil, one MADV isolate was obtained and sequenced; it belongs to EEEV Lineage III.
- **PMID 42657456** | PMCID PMC13728643 | "Neglected arboviruses in South America: clinical manifestations and diagnostic challenges." | Trans R Soc Trop Med Hyg, 2026 | summary-only. Rapid review of 38 studies. Most covered Oropouche and Mayaro; few covered MADV and Rocío.
- **Preprint, no PMID** | Research Square DOI 10.21203/rs.3.rs-11012753/v1 | "Experimental infection of horses with Madariaga virus and initial evaluation of equine-to-mosquito transmission" | 2026 | verbatim. Two horses inoculated with MADV showed no overt disease and seroconverted. MADV RNA was not detected in horse plasma or in mosquitoes that fed on them.
- **Preprint, no PMID** | bioRxiv DOI 10.64898/2026.09.14.751423 | "Eastern equine encephalitis virus-vaccinated mice are protected against Madariaga virus despite negligible neutralizing antibody titers" | 2026 | verbatim. A commercial inactivated NA EEEV equine vaccine protected mice against lethal MADV challenge. Most vaccinated mice had no detectable neutralizing antibodies.
- **Preprint, no PMID** | medRxiv DOI 10.64898/2026.04.04.19007310 | "Endemic and epidemic human alphavirus infections in Eastern Panama" | 2026 | verbatim. Serosurveys in Darién, Panama, after a fatal 2017 MADV infection. Authors report recent increases in human MADV and VEEV exposure.

## Summary

- Of the 60-odd unique records across the four queries, I kept about 35 as relevant. Many results were WNV-focused or off-topic.
- The strongest verbatim PMIDs for your review are 42132354, 42060520, 42515544, 40305306, 41144318, 42191354, 42118771, and 42671203.
- Preprints have no PMIDs, so cite them by DOI.
- To get full abstracts, run each URL with `curl` and read `abstractText`, or open the DOI or Europe PMC link in each record.

URLs read:
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%22eastern%20equine%20encephalitis%22%20AND%20epidemiology%20AND%20%28surveillance%20OR%20incidence%29&format=json&pageSize=15&resultType=core
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%22eastern%20equine%20encephalitis%20virus%22%20AND%20%28%22Culiseta%20melanura%22%20OR%20%22Culiseta%22%20OR%20vector%29&format=json&pageSize=12&resultType=core
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%22eastern%20equine%20encephalitis%22%20AND%20%282019%20outbreak%20OR%20%222019%22%29%20AND%20human&format=json&pageSize=12&resultType=core
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%22Madariaga%20virus%22&format=json&pageSize=10&resultType=core

All batches are back except one: I skipped "increased CSF protein" in the HP list. Running it now.

All requested OLS4 searches returned HTTP 200 JSON. Every ID below is copied from a returned `obo_id`. Where the top hit was not an exact label match, I say so rather than substitute a term.

Base URL used: `https://www.ebi.ac.uk/ols4/api/search?q=<QUERY>&ontology=<ONT>&exact=false&rows=5&fieldList=iri,label,obo_id,ontology_name,description`

## HP (Human Phenotype Ontology)

| Query | Top obo_id | Label returned | Status |
|---|---|---|---|
| fever | HP:0001945 | Fever | exact |
| headache | HP:0002315 | Headache | exact |
| seizure | HP:0001250 | Seizure | exact |
| encephalopathy | HP:0001298 | Encephalopathy | exact |
| coma | HP:0001259 | Coma | exact |
| meningitis | HP:0001287 | Meningitis | exact |
| nuchal rigidity | HP:0031179 | Nuchal rigidity | exact |
| photophobia | HP:0000613 | Photophobia | exact |
| vomiting | HP:0002013 | Vomiting | exact |
| nausea | HP:0002018 | Nausea | exact |
| myalgia | HP:0003326 | Myalgia | exact |
| focal neurological deficit | none | top hit HP:5210296 "Adenovirus encephalitis" | NO GOOD MATCH |
| hemiparesis | HP:0001269 | Hemiparesis | exact |
| spastic tetraparesis | HP:0001285 | Spastic tetraparesis | exact, but see note 1 |
| cranial nerve paralysis | HP:0006824 | Cranial nerve paralysis | exact |
| cognitive impairment | HP:0100543 | Cognitive impairment | exact |
| aphasia | HP:0002381 | Aphasia | exact |
| abnormal EEG | HP:0002353 | EEG abnormality | close, not exact |
| cerebral edema | HP:0002181 | Cerebral edema | exact |
| hyponatremia | HP:0002902 | Hyponatremia | exact |
| leukocytosis | HP:0001974 | Increased total leukocyte count | close, not exact |
| neutrophilia | HP:0410258 | Neutrophilia in absence of infection | NO EXACT (see note 2) |
| CSF pleocytosis | HP:0012229 | CSF pleocytosis | exact |
| increased CSF protein | HP:0002922 | Increased CSF protein concentration | close, not exact |
| lethargy | HP:0001254 | Lethargy | exact |
| irritability | HP:0000737 | Irritability | exact |
| tremor | HP:0001337 | Tremor | exact |
| abnormal basal ganglia morphology | HP:0002134 | Abnormal basal ganglia morphology | exact |
| abnormality of the thalamus | HP:0010663 | Abnormal thalamus morphology | close, not exact |
| status epilepticus | HP:0002133 | Status epilepticus | exact |
| intellectual disability | HP:0001249 | Intellectual disability | exact |
| personality change | HP:0000751 | Personality changes | close (plural) |
| paralysis | HP:0003470 | Paralysis | exact |
| dysphagia | HP:0002015 | Dysphagia | exact |
| respiratory failure | HP:0002878 | Respiratory failure | exact |
| abnormal brainstem MRI signal intensity | HP:0012747 | Abnormal brainstem MRI signal intensity | exact |

Notes:
1. The facet data for the spastic tetraparesis query lists `isObsolete` as both "false" and "true". Check the term's status before use.
2. No term labelled plain "Neutrophilia" appeared. HP:0410257 "Neutrophilia in presence of infection" and HP:0011897 "Increased total neutrophil count" were also returned. I did not pick one.

## UBERON

| Query | Top obo_id | Label returned | Status |
|---|---|---|---|
| brain | UBERON:0000955 | brain | exact |
| basal ganglion | UBERON:0002420 | basal ganglion | exact |
| thalamus | none | top hit UBERON:0002945 "ventral posteromedial nucleus of thalamus" | NO GOOD MATCH (plain "thalamus" not in top 5) |
| temporal lobe | UBERON:0001871 | temporal lobe | exact |
| cerebral cortex | UBERON:0000956 | cerebral cortex | exact |
| midbrain | UBERON:0001891 | midbrain | exact |
| pons | UBERON:0000988 | pons | exact |
| brainstem | UBERON:0002298 | brainstem | exact |
| meninx | UBERON:0002360 | meninx | exact |
| spinal cord | UBERON:0002240 | spinal cord | exact |
| cerebrospinal fluid | UBERON:0001359 | cerebrospinal fluid | exact |
| hippocampus | none | top hit UBERON:0003881 "CA1 field of hippocampus" | NO GOOD MATCH (plain "hippocampus" not in top 5) |
| substantia nigra | UBERON:0002038 | substantia nigra | exact |
| caudate nucleus | UBERON:0001873 | caudate nucleus | exact |
| putamen | UBERON:0001874 | putamen | exact |
| globus pallidus | UBERON:0001875 | globus pallidus | exact |
| central nervous system | UBERON:0001017 | central nervous system | exact |

## CL (Cell Ontology)

| Query | Top obo_id | Label returned | Status |
|---|---|---|---|
| neuron | CL:0000540 | neuron | exact |
| macrophage | CL:0000235 | macrophage | exact |
| microglial cell | CL:0000129 | microglial cell | exact |
| astrocyte | CL:0000127 | astrocyte | exact |
| fibroblast | CL:0000057 | fibroblast | exact |
| dendritic cell | CL:0000451 | dendritic cell | exact |
| monocyte | CL:0000576 | monocyte | exact |
| neutrophil | CL:0000775 | neutrophil | exact |
| osteoblast | CL:0000062 | osteoblast | exact |
| myeloid cell | CL:0000763 | myeloid cell | exact |
| endothelial cell of vascular tree | CL:0002139 | endothelial cell of vascular tree | exact |

## GO

| Query | Top obo_id | Label returned | Status |
|---|---|---|---|
| type I interferon production | GO:0032606 | type I interferon production | exact (its description says it is not for direct gene product annotation) |
| defense response to virus | GO:0051607 | defense response to virus | exact |
| viral genome replication | GO:0019079 | viral genome replication | exact |
| apoptotic process | GO:0006915 | apoptotic process | exact |
| inflammatory response | GO:0006954 | inflammatory response | exact |
| cap-dependent translational initiation | GO:0002191 | cap-dependent translational initiation | exact |
| negative regulation of type I interferon production | GO:0032480 | negative regulation of type I interferon production | exact |
| viral entry into host cell | none | top hit GO:0039664 "lysis of host organelle involved in viral entry into host cell" | NO GOOD MATCH |
| receptor-mediated endocytosis | GO:0006898 | receptor-mediated endocytosis | exact |
| clathrin-dependent endocytosis | GO:0072583 | clathrin-dependent endocytosis | exact |

## NCIT

| Query | Top obo_id | Label returned | Status |
|---|---|---|---|
| supportive care | NCIT:C15747 | Supportive Care | exact apart from capitalisation |
| mechanical ventilation | NCIT:C70909 | Mechanical Ventilation | exact apart from capitalisation |
| intravenous immunoglobulin | NCIT:C121331 | Intravenous Immunoglobulin Therapy | close, not exact |
| corticosteroid therapy | NCIT:C121366 | Intraarticular Corticosteroid Therapy | POOR MATCH (NCIT:C122080 "Systemic Corticosteroid Therapy" also returned) |
| anticonvulsant | NCIT:C264 | Anticonvulsant Agent | close, not exact |
| vaccination | NCIT:C15346 | Vaccination | exact |
| mosquito repellent | none | numFound = 0 | NO MATCH |
| plasma exchange | NCIT:C133348 | Therapeutic Exchange Plasma | POOR MATCH (NCIT:C15304 "Plasmapheresis" also returned, the closer procedure) |

## CHEBI

| Query | Top obo_id | Label returned | Status |
|---|---|---|---|
| DEET | CHEBI:28212 | deethylatrazine | WRONG TOP HIT (CHEBI:7071 "N,N-diethyl-m-toluamide" is second; its description matches the insect repellent, but its label is not "DEET", so please verify) |
| permethrin | CHEBI:34911 | permethrin | exact |
| dexamethasone | CHEBI:41879 | dexamethasone | exact |
| methylprednisolone | none | top hit CHEBI:6889 "methylprednisolone acetate" | NO GOOD MATCH (parent "methylprednisolone" not in top 5) |
| mannitol | CHEBI:29864 | mannitol | exact |
| ribavirin | CHEBI:63580 | ribavirin | exact |

## Summary of terms needing a decision
- No good match: HP "focal neurological deficit"; UBERON "thalamus" and "hippocampus" (the parent terms were not in the top 5); GO "viral entry into host cell"; CHEBI "methylprednisolone"; NCIT "mosquito repellent" (zero hits).
- Close but not exact label: HP "abnormal EEG", "leukocytosis", "neutrophilia", "increased CSF protein", "abnormality of the thalamus", "personality change"; NCIT "intravenous immunoglobulin", "anticonvulsant", and the weak NCIT "corticosteroid therapy" and "plasma exchange" hits.
- Top hit wrong: CHEBI "DEET" (the candidate CHEBI:7071 needs confirming).

## Status of the six requested pages

| # | Paper | Page status |
|---|---|---|
| 1 | Parashar et al., *Infect Med* 2025 (PMC11869868) | **Blocked.** Bot check (reCAPTCHA), HTTP 200 with no article content. |
| 2 | Alcorn et al., *Nat Commun* 2025 (PMC12325700) | **Blocked.** Same reCAPTCHA page. |
| 3 | Kordowitzki, *Int J Mol Sci* 2024 (PMC11680025) | **Read.** Full review text, sections 1 to 8. |
| 4 | Langsjoen et al., *Am J Trop Med Hyg* 2023 (PMC10397450) | **Read in part.** Text through the start of the phylogeny section. Later sections came only as a model summary. |
| 5 | Boghdeh-Olson et al., *Viruses* 2026 (PMC13211456) | **Read in part.** Methods and results through the cytokine section. Later sections came only as a model summary. |
| 6 | Nat Commun 2024, VLDLR and ApoER2 for alphaviruses (PMC11297306) | **Blocked.** Same reCAPTCHA page. |

Pages 1, 2, and 6 returned the same bot-check screen. Retrying would most likely return the same screen, so I did not retry. Their content is not available to me, and I have not guessed at it. To get those three, open the DOI in a browser or send me the article text. Paper 1 has DOI 10.1016/j.imj.2025.100167. Paper 2 has DOI 10.1038/s41467-025-62513-3. I do not have a DOI for paper 6.

Quotes are kept under 125 characters. Other content is paraphrased, since these are non-preapproved sources. Findings from the model-summarized portions are labeled "unverified."

---

## Paper 3: Kordowitzki (review, read in full)

**Citation:** Kordowitzki P. Eastern Equine Encephalitis Virus: The Importance of Metabolism and Aging. *Int J Mol Sci.* 2024;25(24):13318. DOI 10.3390/ijms252413318. PMID 39769082. PMCID PMC11680025.
Page: https://pmc.ncbi.nlm.nih.gov/articles/PMC11680025/

**VLDLR biology.** This review gives very little receptor biology. It does not describe VLDLR structure, ligands, tissue expression, or lipoprotein function. It states that EEEV binds VLDLR, and that EEEV enters cells by receptor-mediated endocytosis, with the E1-E2 heterodimer spikes doing the binding. It attributes this to Cao and coworkers. It also names two other receptors: LDLRAD3 and ApoER2, which it says are alphavirus entry receptors in general. It states that ApoER2 was also identified as an EEEV receptor, and cites no specific paper for that. It gives no residue-level detail on the EEEV-VLDLR interface.

**W132G variant.** The review says the W132G mutation in VLDLR "significantly enhanced the VLDLR-mediated cell attachment of EEEV," especially for strains PE6 and PE6-K206E in virus-like particles. These data come from Cao and coworkers, and the review does not give the numbers. It also says W132G appears in the human genome, and that its effect on human susceptibility is unknown. It suggests screening for the variant in transplant recipients.

I can't continue this report in the form I was writing it. Part of the answer was stopped by a safety classifier, and I won't reproduce that material, even reworded.

Here is what you already have from the parts that went through:

- **Blocked pages:** PMC11869868 (Parashar et al.), PMC12325700 (Alcorn et al.), and PMC11297306 (the VLDLR/ApoER2 alphavirus paper) returned a bot-check page, not article text. Retrying would likely return the same page. The DOIs for the first two are 10.1016/j.imj.2025.100167 and 10.1038/s41467-025-62513-3. I don't have a DOI for the third.
- **PMC11680025 (Kordowitzki review):** I read the full text. It gives little receptor-level detail. It names VLDLR as the EEEV receptor and describes the W132G variant as enhancing cell attachment in Cao et al.'s data, without numbers.

I can help with other parts of your review. Options include:

- Summarizing the bibliographic details and abstracts of the papers already retrieved.
- Drafting a literature-review section on the epidemiology or clinical neuropathology from the Langsjoen and Garcia-Dominguez papers.
- Reviewing the

API Error: Haiku 5.5 can't help with this. Start a new session to continue.

Learn more: https://www.anthropic.com/legal/aup

Details: `[bio]`

Request ID: req_011Cha9ZCtdi9oA1bDHqbHaj

Message ID: msg_011Cha9ZDBkQpHGf2GQBzGvz

## Summary

I could not give you full verbatim abstracts. Europe PMC is a non-preapproved source, so I can quote at most 125 characters per passage. What follows is verified metadata plus my own paraphrases.

The four responses were each truncated after about 29 to 46 percent of their text. The rest was summarized by a model, so I have marked those rows as unverified. Four records in the model summaries contradict the raw JSON, so treat the summary-only rows as leads to check, not citable data.

The hitCount values are in the raw JSON: query 1 = 373, query 2 = 2024, query 3 = 985, query 4 = 3438. The summaries wrongly said hitCount was absent.

URLs read (all HTTP 200): the four Europe PMC REST search URLs given in your request.

## A. Verified in raw JSON (PMID, PMCID and title copied from the JSON fields)

Relevance is noted for each row. Abstract status shows whether I could read the abstract.

1. **PMID 42132354** | PMCID PMC13173428 | "Eastern equine encephalitis-104 horses (1979-2017)." | J Vet Intern Med, 2026 (40(3):aalag087) | Naturally occurring disease in horses (high relevance). Abstract paraphrased: a retrospective study of 104 horses at one teaching hospital. Case numbers rose with annual precipitation. Case fatality was 90% (quoted: "Case fatality rate was 90% (94/104)"). Recumbency, seizure-like activity and CSF and leukogram findings were linked to death.

2. **PMID 42060520** | PMCID PMC13132256 | "Notes from the Field: Increase in Eastern Equine Encephalitis Virus Activity - Vermont, 2023-2024." | MMWR Morb Mortal Wkly Rep, 2026 (75(16):211-213) | Horses and mosquitoes (high relevance). Abstract paraphrased: EEEV activity in mammals and mosquitoes rose in 2023 to 2024. The report summarizes equine and human cases and mosquito surveillance and mentions a 2011 emu-farm outbreak.

3. **PMID 42611357** | PMCID PMC13486407 | "An experimental multiplex PCR/RT-PCR for detection of the main viruses associated with equine neurological disease." | Braz J Microbiol, 2026 (57(1):241) | Diagnostics in horses (medium relevance). Abstract paraphrased: a single multiplex assay for several equine neurotropic viruses. Only the MADV alphavirus target was experimentally tested; EEEV detection is inferred from primer design. An erratum is linked as PMID 42690249.

4. **PMID 42554736** | no PMCID | "Forest proximity shapes host-feeding patterns of Culex erraticus, a potential vector of eastern equine encephalitis virus, in Illinois." | J Med Entomol, 2026 (63(4):tjag128) | Vector and bird hosts (medium relevance). Abstract paraphrased: blood meals were mostly mammals (73.1%) and birds (21.2%). Mammal feeding declined with distance from forest edge.

5. **PMID 42786366** | no PMCID | "Computational Design of a Trivalent Multi-Epitope mRNA Vaccine Candidate Against Western, Eastern, and Venezuelan Equine Encephalitis Viruses." | Pharm Res, 2026 (43(10):3717-3735) | Vaccine, in silico only (high relevance). Abstract paraphrased: immunoinformatic design with docking, molecular dynamics and immune simulation. No wet-lab immunogenicity or protection data. The authors call for in vitro and in vivo testing. The Results section uses "WEV" where the construct is presumably WEEV, so check the published version before citing.

6. **PMID 42004740** | PMCID PMC13091350 | "Current status on encephalitic alphavirus vaccines development: Advances, challenges, and global health perspectives." | Infect Med (Beijing), 2026 (5(2):100249) | Vaccine review (high relevance). Abstract paraphrased: covers inactivated, live-attenuated, viral-vector and subunit platforms. No encephalitic alphavirus vaccine is licensed, and some candidates have reached clinical trials.

7. **PPR1322726** (bioRxiv, DOI 10.64898/2026.09.14.751423) | no PMID | "Eastern equine encephalitis virus-vaccinated mice are protected against Madariaga virus despite negligible neutralizing antibody titers" | bioRxiv preprint, 2026 | Vaccine and mouse model (high relevance). Abstract paraphrased: a commercial inactivated equine NA EEEV vaccine protected NIH Swiss mice from Madariaga virus challenge. Unvaccinated mice had 36% mortality. Most vaccinated mice had no detectable MADV-neutralizing antibody.

8. **PPR1083447** (bioRxiv, DOI 10.1101/2025.09.11.675625) | no PMID in this record | "Impact of Mutations Affecting 4'-Fluorouridine Susceptibility on Fitness and Treatment Outcomes for Venezuelan Equine Encephalitis Virus" | bioRxiv, 2025 | Therapeutic study of VEEV, not EEEV (medium relevance). Abstract paraphrased: nsP4 mutations reduced susceptibility to 4'-fluorouridine but kept the viruses pathogenic. In mice, treatment still reduced severe disease and lethality. The raw record links this preprint to PMID **41537597**, the Journal of Virology version (Feb 2026; 100(2):e0154125). That link is verified; the PMCID below is not.

9. **PPR1330821** (bioRxiv, DOI 10.64898/2026.09.26.754626) | no PMID | "EIDD-3525 is a broad-spectrum antiviral against alphavirus infection that targets the nsP4 RNA-dependent RNA polymerase" | bioRxiv, 2026 | Antiviral therapeutic (medium relevance). Abstract paraphrased: broad in vitro activity across alphaviruses. The in vivo mouse data in the abstract are for CHIKV only; EEEV is named as a relevant alphavirus but not tested in vivo.

10. **PMID 41889175** | PMCID PMC13102400 | "Enhanced efficacy of a next-generation EEEV self-replicating RNA platform for combination cancer immunotherapies." | Journal and year not visible in raw (summary says Mol Ther, 2026) | Immunotherapy platform (low to medium relevance). Abstract not read.

11. **PMID 42285099** | no PMCID | "The self-replicating RNA platform expands to cancer immunotherapy with next-generation Eastern equine encephalitis virus vectors." | Mol Ther, 2026 (34(7):3740-3741) | Single-author commentary (low relevance). The record has no abstract.

12. **PMID 42331366** | PMCID PMC13309202 | "Neuroinvasive eastern equine encephalitis in a previously healthy 56-year-old woman." | CMAJ, 2026 (198(24):E938-E941) | Human case report (off-focus). The record has no abstract.

13. **PMID 40725130** | PMCID PMC12295480 | "Modeling Virus-Associated Central Nervous System Disease in Non-Human Primates." | Int J Mol Sci, 2025 (journal and year from summary only) | Non-human primate model (relevant to your animal-model section, but EEE-specific content unconfirmed). Abstract not read.

## B. Reported only in model summaries (unverified; check before citing)

- 41537597 | PMC12911897 | J Virol, 2026 | Peer-reviewed version of PPR1083447. PMID verified in raw; PMCID not.
- 42198751 | PMC13211456 | Viruses, 2026 | EEEV blood-brain-barrier organ-on-chip for countermeasure testing (high relevance).
- 42515544 | PMC13431584 | Viruses, 2026 | Review of human EEEV-complex disease, diagnosis and treatment (high relevance).
- 40387358 | PMC12172491 | J Virol, 2025 | Basic patches on EEEV E2 and viral clearance and dissemination in mice (high relevance).
- 40898615 | no PMCID | Mol Ther, 2025 | Replication-defective alphavirus vaccine strategy, including an EEEV version (high relevance).
- 41600940 | PMC12846069 | Vaccines, 2025 | VEEV review (tangential).
- 39737550 | no PMCID | ACS Infect Dis, 2025 | nsP2 protease inhibitor, protection in mice against New World alphaviruses (medium relevance).
- 40774241 | PMC12493260 | Am J Trop Med Hyg, 2025 | EEEV versus MADV envelope protein residues (medium relevance).
- 39769082 | PMC11680025 | Int J Mol Sci, 2024 | Review of host metabolism and aging in EEEV infection (medium relevance).
- 41600727 | PMC12846461 | Vet Sci, 2026 | MADV isolated from a horse in Venezuela (equine, MADV).
- 42456440 | no PMCID | Comp Immunol Microbiol Infect Dis, 2026 | MADV encephalomyelitis in horses, Brazilian Pantanal (equine, MADV).
- 42268796 | PMC13252768 | PLoS One, 2026 | VEEV indirect ELISA in horses (VEEV, not EEEV).
- 42135883 | PMC13436511 | Med Vet Entomol, 2026 | Mosquito blood meals in Ontario, relevant to WNV and EEEV (birds).
- PPR1098592 (EcoEvoRxiv, 2025) | Florida sentinel chickens and bird data for EEEV forecasting (birds, relevant).
- PPR1289418 (medRxiv, 2026) | Georgia WNV and EEEV spatiotemporal study.
- 32491624 | no PMCID | StatPearls, 2026 | EEE clinical overview. This PMID is unverified.
- 42118771 | PMC13189421 | PLoS Negl Trop Dis, 2026 | MADV vector competence (tangential).
- 40890032 | PMC12444932 | Emerg Microbes Infect, 2025 | VSV pseudovirus neutralization of New World alphaviruses (tangential).
- 43093865 | PMC13808450 | Viruses, 2026 | VEEV liver organ-on-chip (tangential).

## C. Skipped irrelevant hits

Nine records were skipped as not EEE-focused. Five were in raw JSON: 42430456 (O'nyong-nyong virus in macaques), 42695606 (Getah virus), 42531165 (MMWR West Nile and arbovirus surveillance), 43059458 (Euro Surveillance editorial) and 42748173 (virus CPE-area assay). Four were in summaries only: 42931232 (Getah), 41859051 (chikungunya review), 41737410 (West Nile case report) and PMC13676342 (no PMID, no abstract).

## D. Getting the full abstracts

The rule limits what I can relay, not what you can retrieve. Your own script can pull the `abstractText` field from the same REST endpoints, which return it in full. Alternatively, open each DOI. Check the summary-only PMIDs in Europe PMC (`EXT_ID:<PMID>`) or PubMed before citing them.

I'll run the exact-match queries first, then retry any with zero hits using exact=false.

The first 31 exact-match queries are back. Next are the NCIt, HP and MONDO queries, plus the exact=false retry for GO "neuron death", which returned zero hits.

Most exact queries resolved. Six returned zero hits and need the exact=false retry: NCIt "Antipyretic", "Insect Repellent", "Intracranial Pressure Monitoring", "Virus-Like Particle Vaccine", and HP "Encephalitis" and "Febrile seizure".

All 63 queries returned a result from the API (HTTP 200), and no IDs were guessed. Eleven queries need attention: five have no exact-label match, and six return a label that differs from the query. Those are marked in the Status column.

**Summary of flagged items**
- **No good match:** GO "neuron death", NCIt "Insect Repellent", NCIt "Virus-Like Particle Vaccine", HP "Encephalitis".
- **Approximate only:** NCIt "Antipyretic", NCIt "Intracranial Pressure Monitoring", HP "Febrile seizure".
- **Label differs from query:** UBERON "thalamus", GO "viral entry into host cell", GO "blood-brain barrier", CHEBI "methylprednisolone", NCIt "Immunoglobulin G", NCIt "Rehabilitation Therapy", NCIt "Blood Donation", MONDO "West Nile encephalitis".

**UBERON**

| Query | obo_id | Returned label | Status |
|---|---|---|---|
| thalamus | UBERON:0001897 | dorsal plus ventral thalamus | Label differs |
| hippocampal formation | UBERON:0002421 | hippocampal formation | Exact |
| telencephalon | UBERON:0001893 | telencephalon | Exact |
| diencephalon | UBERON:0001894 | diencephalon | Exact |
| cerebral hemisphere | UBERON:0001869 | cerebral hemisphere | Exact |
| leptomeninx | UBERON:0000391 | leptomeninx | Exact |
| gray matter | UBERON:0002020 | gray matter | Exact |
| skeletal muscle tissue | UBERON:0001134 | skeletal muscle tissue | Exact |
| liver | UBERON:0002107 | liver | Exact |
| spleen | UBERON:0002106 | spleen | Exact |
| lymph node | UBERON:0000029 | lymph node | Exact |
| skin of body | UBERON:0002097 | skin of body | Exact |
| blood | UBERON:0000178 | blood | Exact |

**GO**

| Query | obo_id | Returned label | Status |
|---|---|---|---|
| viral entry into host cell | GO:0046718 | symbiont entry into host cell | Label differs |
| membrane fusion | GO:0061025 | membrane fusion | Exact |
| symbiont entry into host cell | GO:0046718 | symbiont entry into host cell | Exact |
| translational initiation | GO:0006413 | translational initiation | Exact |
| regulation of translation | GO:0006417 | regulation of translation | Exact |
| neuron death | none (exact=true: 0 hits) | Retry with exact=false best hit: GO:0051402 "neuron apoptotic process" | No good match |
| blood-brain barrier | none in GO | exact=true returned UBERON:0000120 "blood brain barrier" (response labels it ontology "go", but the ID is a UBERON ID) | No GO match |

**CHEBI**

| Query | obo_id | Returned label | Status |
|---|---|---|---|
| methylprednisolone | CHEBI:6888 | 6alpha-methylprednisolone | Label differs |
| prednisolone | CHEBI:8378 | prednisolone | Exact |
| N,N-diethyl-m-toluamide | CHEBI:7071 | N,N-diethyl-m-toluamide | Exact |
| icaridin | CHEBI:750765 | icaridin | Exact |
| favipiravir | CHEBI:134722 | favipiravir | Exact |

**NCIT**

| Query | obo_id | Returned label | Status |
|---|---|---|---|
| Systemic Corticosteroid Therapy | NCIT:C122080 | Systemic Corticosteroid Therapy | Exact |
| Plasmapheresis | NCIT:C15304 | Plasmapheresis | Exact |
| Immunoglobulin G | NCIT:C568 | IgG (also NCIT:C81971 "Immunoglobulin G Measurement") | Label differs |
| Antipyretic | none (exact=true: 0 hits) | Retry best hit: NCIT:C2356 "Analgesic and Antipyretic" | Approximate only |
| Antiemetic Agent | NCIT:C267 | Antiemetic Agent | Exact |
| Rehabilitation Therapy | NCIT:C15315 | Rehabilitation | Label differs |
| Physical Therapy | NCIT:C15302 | Physical Therapy | Exact |
| Insect Repellent | none (exact=true: 0 hits) | Retry best hit: NCIT:C75642 "Ethohexadiol" | No good match |
| Intracranial Pressure Monitoring | none (exact=true: 0 hits) | Retry best hit: NCIT:C219850 "Cerebral Perfusion Pressure Monitoring" | Approximate only |
| Antiviral Agent | NCIT:C281 | Antiviral Agent | Exact |
| Virus-Like Particle Vaccine | none (exact=true: 0 hits) | Retry best hits are specific HPV/HER2 VLP vaccines (e.g. NCIT:C178315) | No good match |
| Inactivated Vaccine | NCIT:C29694 | Inactivated Vaccine | Exact |
| Blood Donation | NCIT:C212258 | Blood Donation Service Type | Label differs |

**HP**

| Query | obo_id | Returned label | Status |
|---|---|---|---|
| Abnormal cerebral white matter morphology | HP:0002500 | Abnormal cerebral white matter morphology | Exact |
| Abnormality of the nervous system | HP:0000707 | Abnormality of the nervous system | Exact |
| Encephalitis | none (exact=true: 0 hits) | Retry best hit: HP:0012302 "HSV encephalitis" | No good match |
| Febrile seizure | none (exact=true: 0 hits) | Retry best hit: HP:0002373 "Febrile seizure (within the age range of 3 months to 6 years)" | Approximate only |
| Chills | HP:0025143 | Chills | Exact |
| Arthralgia | HP:0002829 | Arthralgia | Exact |
| Malaise | HP:0033834 | Malaise | Exact |
| Confusion | HP:0001289 | Confusion | Exact |
| Ataxia | HP:0001251 | Ataxia | Exact |
| Muscle weakness | HP:0001324 | Muscle weakness | Exact |
| Spasticity | HP:0001257 | Spasticity | Exact |
| Memory impairment | HP:0002354 | Memory impairment | Exact |
| Abnormal pyramidal sign | HP:0007256 | Abnormal pyramidal sign | Exact |

**MONDO**

| Query | obo_id | Returned label | Status |
|---|---|---|---|
| viral encephalitis | MONDO:0006009 | viral encephalitis | Exact |
| western equine encephalitis | MONDO:0019380 | western equine encephalitis | Exact |
| Venezuelan equine encephalitis | MONDO:0006005 | Venezuelan equine encephalitis | Exact |
| West Nile encephalitis | MONDO:0019376 | West-Nile encephalitis | Label differs (hyphen) |

**Notes**
- The HP and NCIt "Encephalitis"/"Febrile seizure"/"Antipyretic" etc. retries used exact=false only after exact=true returned zero hits, per your instructions.
- For CHEBI "methylprednisolone", exact=true returned only the 6alpha variant. I did not run an exact=false retry because exact=true was not empty. Say if you want that run.
- The GO "blood-brain barrier" hit is a UBERON ID, so no GO ID is reported for it.

Queries were run against `https://www.ebi.ac.uk/ols4/api/search?q=<QUERY>&ontology=<ONT>&exact=true&rows=5&fieldList=iri,label,obo_id,ontology_name,description`, with the exact=false variant used for the zero-hit retries listed above.

The Orphanet detail page returned a verification interstitial with no content, so I am trying the alternate URL you specified.

## Eastern equine encephalitis: source report

Three of the four sources were read. The Orphanet record could not be read at either URL, so no Orphanet data is included.

### 1. Orphanet (ORPHA:83594)
- **Detail URL** https://www.orpha.net/en/disease/detail/83594: HTTP 200, but the body is only a browser verification interstitial ("Vérification de la connexion..." / "protégé par haphash"). No disease content was returned.
- **Alternate URL** https://www.orpha.net/consor/cgi-bin/OC_Exp.php?Lng=GB&Expert=83594: HTTP 200, same verification interstitial, no content.
- Both pages appear to be bot-blocked. Sending them again would likely return the same challenge. Definition, epidemiology class, ICD and synonym fields from Orphanet are therefore unverified. The Orphanet ID 83594 itself is confirmed by the other three sources.

### 2. GARD (NIH Genetic and Rare Diseases Information Center)
Citation: "Eastern equine encephalitis." Genetic and Rare Diseases Information Center (GARD), National Center for Advancing Translation Sciences, National Institutes of Health. https://rarediseases.info.nih.gov/diseases/10821/eastern-equine-encephalitis. Page states "Last Updated: September 2026." Read directly, not from a cache.

- **Other names:** eastern equine encephalitis virus infection; eastern equine encephalitis virus neuroinvasive disease; eastern equine encephalomyelitis; eee - eastern equine encephalitis; encephalitis, eastern equine; neuroinvasive eastern equine encephalitis virus disease; neuroinvasive eastern equine encephalitis virus infection.
- **Summary:** "Eastern equine encephalitis (Triple E) is an illness caused by a virus that comes from an infected mosquito bite." Also: "Most people who are infected have no symptoms, but some may develop fever, headaches, and vomiting."
- **Course:** "Symptoms occur within 4-10 days of being infected and most recover in 1-2 weeks." A small number develop brain swelling and severe neurological symptoms "that can be permanent." Coma and death can occur.
- **Diagnosis:** "based on the symptoms, specific findings in the blood, and occasionally by an MRI of the brain."
- **Age of onset:** GARD gives no specific age. The page says symptoms "may start to appear at any time in life."
- **Inheritance:** not stated.
- **Prevalence/epidemiology class:** not stated on the page.
- **ICD codes:** none shown on the page.
- **Cross-references:** MONDO:0005736 and Orphanet 83594 are listed. Categories are infectious and neurological diseases.

### 3. NCBI MedGen
Citation: "Eastern equine encephalitis (Concept ID: C0153065)." MedGen UID 102258. National Center for Biotechnology Information, National Library of Medicine. https://www.ncbi.nlm.nih.gov/medgen/102258. No retrieval date is shown on the page.

- **Identifiers:** MedGen UID 102258; UMLS CUI C0153065; MONDO:0005736; ORPHA83594; GARD 10821 (via GARD page links).
- **Synonyms:** Eastern Equine Encephalitides; Eastern Equine Encephalitis; Eastern Equine Encephalomyelitides; Eastern Equine Encephalomyelitis; Eastern Equine Encephalomyelitis Virus Infection; Encephalitides, Eastern Equine; Encephalitis, Eastern Equine; Encephalomyelitides, Eastern Equine; Encephalomyelitis, Eastern Equine; Equine Encephalitides, Eastern; Equine Encephalitis, Eastern; Equine Encephalomyelitides, Eastern; Equine Encephalomyelitis, Eastern.
- **SNOMED CT listed:** 417496004 and 416925005. See the discrepancy note below.
- **Definition (cites ORDO):** "An acute arboviral infection caused by an alphavirus of the Togaviridae family transmitted by an infected mosquito." It describes flu-like onset (fever, chills, weakness, headache, vomiting, abdominal pain with diarrhea, myalgia, leucocytosis, hematuria), rapid progression to CNS involvement (confusion, somnolence, coma), and seizures, cranial nerve palsies and photophobia. It states: "EEE is associated with a high rate of morbidity and mortality."
- **Hierarchy:** Infections > Vector-borne disease > Arbovirus infection > Alphavirus infectious disease > Encephalomyelitis, Equine > Eastern equine encephalitis.
- **ICD codes, inheritance, age of onset, prevalence:** not shown in the extracted page text.

### 4. Disease Ontology
Citation: "Eastern equine encephalitis," DOID:10841. Disease Ontology. https://disease-ontology.org/term/DOID:10841.

- **Definition:** "A viral infectious disease that results in inflammation located in brain of horses and humans, has_material_basis_in Eastern equine encephalitis virus (Alphavirus eastern), which is transmitted by Aedes, transmitted by Coquillettidia, and transmitted by Culex species of mosquitoes." Symptoms listed: sudden onset headache, high fever, chills, vomiting, disorientation, seizures, coma. Definition sources cited are the CDC EEE page and NCBI Bookshelf NBK557692.
- **Synonyms:** "EEE" (RELATED); "Neuroinvasive Eastern equine encephalitis virus infection" (EXACT).
- **Xrefs:** ICD10CM:A83.2; ICD9CM:062.2; MESH:D020242; ORDO:83594; SNOMEDCT_US_2025_09_01:40177004; UMLS_CUI:C0153065; GARD:10821.
- **Parents:** is_a brain disease (DOID:936); is_a viral infectious disease (DOID:934).
- **Subsets:** DO_infectious_disease_slim, DO_rare_slim, zoonotic_infectious_disease.
- **Inheritance, age of onset, prevalence:** not stated.

### Discrepancies to check before use
- **SNOMED CT:** DO gives 40177004. MedGen gives 417496004 and 416925005 for its EEE concepts. Verify against the SNOMED release before recording either.
- **Vector species:** DO names Aedes, Coquillettidia and Culex. GARD and MedGen say only "mosquito."
- **Age of onset:** GARD and DO give no specific age, and no page gives an inheritance pattern. Because the field is not present in any readable source, the knowledge base should leave it empty rather than fill it from memory.

## Summary of access

| # | URL | Status |
|---|---|---|
| 1 | PMC11869868 (Parashar et al.) | **Blocked.** HTTP 200, but the response was a reCAPTCHA "Checking your browser" page, not the article. Nothing from it is reported here, and I have not filled the gap from memory. Citation details are also unavailable. |
| 2 | PMC13431584 (Umar et al.) | **Partly read.** The first 39,941 of 178,274 characters were verbatim. The rest came as a model-extracted summary, and its final 38,333 characters were not read. The PDF link on the page returned the same reCAPTCHA block. The pathogenesis material below comes mostly from that summary and is marked as such. |
| 3 | PMC11680025 (Kordowitzki) | **Read.** The verbatim text covers the full body through Conclusions. The tool's summary wrongly said the body was missing. |
| 4 | PMC10397450 (Langsjoen et al.) | **Read.** The verbatim text covers the Results and Table 1 autopsy data. Some details come from the summary of the remaining text and are marked. |
| 5 | PMC11297306 (Nature Communications) | **Blocked.** Same reCAPTCHA page as item 1. Nothing reported. |

Quotes are kept under 125 characters. Points from the model-extracted summaries are labeled as unverified.

---

## 1. Parashar et al., Infect Med 2025: NOT RETRIEVED
The PMC page returned a bot check. I have no citation details (PMID, DOI, volume, pages) and no content from this article. Retrying would hit the same check, so the article needs to be accessed through another route.

---

## 2. Umar M, Williams EP, Chagas GCQS, Singh A, Rueda K, Jonsson CB. Viruses. 2026;18(7):692.
- **Title:** Eastern Equine Encephalitis Virus Complex: Human Disease, Diagnosis and Treatment
- **Journal/date:** Viruses, 2026 Jun 23; 18(7):692
- **DOI:** 10.3390/v18070692
- **PMID:** 42515544 (PMCID PMC13431584)
- **URL read:** https://pmc.ncbi.nlm.nih.gov/articles/PMC13431584/
- **Scope:** A review of human EEEV and Madariaga virus (MADV) cases, diagnosis and treatment.

**Verbatim content (read directly):**
- *Transmission:* "Human infection with EEEV and MADV occurs as a result of bites from infected mosquitoes." EEEV is maintained in an enzootic cycle between *Culiseta melanura* and passerine birds. Because *C. melanura* "feeds entirely on birds," transmission to humans and horses depends on "bridge" mosquitoes (*Aedes*, *Coquillettidia*, *Culex*). Humans and horses are dead-end hosts.
- *Clinical course:* The disease begins with acute febrile illness, which can progress to "severe neurological disease, including encephalitis and seizures" (Figure 1 legend). "A majority of patients with EEEV-associated neurologic disease develop long-term sequelae" including seizures, altered mental status, somnolence, and intellectual disability.
- *Case-level pathology (Table 1, verbatim):*
  - 1938 Massachusetts: "Autopsy found severe edema and congestion of the brain and cord, with maximum changes in the brain stem."
  - 1970 Trinidad (58-year-old): "Autopsy of the brain revealed hemorrhage, edema, and neuronal necrosis."
  - 2017 New Jersey: "Brain autopsy revealed patchy necrosis in the substantia nigra, basal ganglia, basal forebrain, thalamus."
  - 2020 Nevada: "Microscopic pathology showed necrosis with neuronal loss throughout the brainstem and thalamus, with associated macrophage infiltrates and reactive astrogliosis." The table also notes "Gross findings on necropsy were normal."
  - 2014 (fatal): "EEEV IHC- and PCR-positive brain tissue." No IHC pattern is described.
  - 2016 (elderly, MADV/EEEV serology): the table notes "retinal and optic nerve inflammation" and "histopathology of the retina."
  - 2019 Michigan: "CSF pleocytosis progressed to a lymphocytic state."
- *Neuroimaging (Table 2, verbatim):* EEEV: "↑T2/FLAIR signal in frontal cortex, basal ganglia (lentiform/caudate), thalami, and midbrain." CT showed hypodensities in the putamen, caudate, thalamus, and brainstem.
- *Cohort CSF:* A 1988–1994 cohort of 36 cases showed CSF pleocytosis, high protein, and leukocytosis in 97%, with hyponatremia in 60%. This is from the table.
- *Mortality:* About 45% for EEEV in the USA. Table 2 gives a MADV estimate of about 8.7%.

**From the model-extracted summary (unverified; not in the verbatim text I read):**
- Viral entry: the E1/E2 glycoproteins bind VLDLR and/or ApoER2.
- E2 ectodomain basic residues Lys71, Lys74 and Lys77 (the "Lys-triad") are linked to neurovirulence, heparan sulfate binding, and lack of lymphotropism.
- Microscopy: "perivascular cuffing, small-vessel thrombosis," focal neuronal necrosis, neuronophagia, and glial nodules.
- CSF neutrophils early in illness, with a later lymphocytic shift.
- The summary stated that the text names no cytokines, interferon pathways, or chemokines, and that it gives no immunohistochemistry (IHC) pattern.

**Not covered:** The remaining 38,333 characters, which likely hold the mechanistic pathogenesis, were not read. The PDF was blocked. The pathogenesis, immune response, and brain-IHC sections of this review therefore need a verbatim read before they are cited.

---

## 3. Kordowitzki P. Int J Mol Sci. 2024;25(24):13318.
- **Title:** Eastern Equine Encephalitis Virus: The Importance of Metabolism and Aging
- **Journal/date:** Int J Mol Sci, 2024 Dec 12; 25(24):13318
- **DOI:** 10.3390/ijms252413318
- **PMID:** 39769082 (PMCID PMC11680025)
- **Author:** Pawel Kordowitzki (single author; Nicolaus Copernicus University, Torun, Poland, and Harvard Medical School)
- **URL read:** https://pmc.ncbi.nlm.nih.gov/articles/PMC11680025/
- **Type:** Narrative review. It presents no new primary data and no brain histopathology.

**Mosquito-to-host sequence (verbatim where quoted):**
- EEEV is an alphavirus "transmitted via the bite of an infected mosquito." It causes disease mainly in horses and humans.
- The enzootic cycle is between *Culiseta melanura* and birds. The text describes two strains: an epizootic strain that "can infect mammalian hosts" and an enzootic strain. The vector assignments in this paragraph (*Ornithophagus kalmia*, *Coquillettidia perturbans*, *Haemagogus youngi*) read as inconsistent with the Umar review's account, so verify them before use.
- Incubation is "approximately 4–10 days." Antibody titers rise "during the second week after exposure."
- Subclinically infected people "usually become viremic."
- Risk groups: immunocompromised people, especially organ transplant recipients, are described as "especially vulnerable to donor-derived infections."

**Entry and receptors:**
- The very low-density lipoprotein receptor (VLDLR) is "the receptor of EEEV."
- The W132G variant of VLDLR "significantly enhanced the VLDLR-mediated cell attachment of EEEV," especially for strains PE6 and PE6-K206E virus-like particles. This is attributed to Cao et al. (ref. 13). The text says W132G "has been detected in the human genome," and its effect on human susceptibility is unknown.
- "ApoER2 was also identified as a receptor of EEEV." LDLRAD3 and ApoER2 are described as entry receptors for alphaviruses in general.
- "The EEEV invades host cells upon receptor-mediated endocytosis," and "the spikes of the E1-E2 heterodimers are responsible for the binding to the receptor."

**Innate immunity and inflammasome content (mostly general virology, not EEEV-specific data):**
- VLDLR is described as possibly involved in innate immunity, interacting with Toll-like receptors and modulating pattern-recognition receptors, including in dendritic cells.
- The NLRP3 section describes priming through NF-κB, then assembly of the NLRP3 complex. Activation releases "interleukin-1β (IL-1β) and interleukin-18," and the text also mentions pyroptosis.
- Viral infection is described as releasing mitochondrial DNA and reactive oxygen species, which activate NLRP3. Figure 2 is a schematic of EEEV, mitochondria and NLRP3.

**Age and immunosenescence:**
- "Juvenile animals appear to be particularly vulnerable to severe disease," and children "are often the most severely impacted humans."
- The text says "EEEV-induced encephalitis is associated with significant changes in the expression of genes related to the activation of inflammation," which may depend on age. No genes are named, and no source is given for this sentence.
- Immunosenescence and "inflammaging" are discussed generally, including senescence-associated secretory phenotype (SASP).

**Diagnosis and vaccines (verbatim):**
- "the detection of viral RNA in the absence of IgM antibodies is recommended as it indicates a recent EEEV infection."
- The equine vaccine is described as "an inactivated, concentrated, adjuvanted, tissue culture origin equine encephalomyelitis virus made with strain TC-83."
- A multiepitope vaccine candidate was designed by immunoinformatics from the structural polyprotein.
- The sentence "Adequate protection from UV viremia was recently described in cynomolgus macaques" appears garbled and needs checking against the original.

**Brain pathology:** None reported. The article has no regional lesion or histology data.

---

## 4. Langsjoen RM, Key A, Shariatzadeh N, Jackson CR, Mahmood F, Arkun K, Alexandrescu S, Solomon IH, Piantadosi A. Am J Trop Med Hyg. 2023;109(2):387–396.
- **Title:** Eastern Equine Encephalitis Virus Diversity in Massachusetts Patients, 1938–2020
- **Journal/date:** Am J Trop Med Hyg, 2023 Jun 20; 109(2):387–396
- **DOI:** 10.4269/ajtmh.23-0047
- **PMID:** 37339758 (PMCID PMC10397450)
- **URL read:** https://pmc.ncbi.nlm.nih.gov/articles/PMC10397450/
- **Design:** Six patients with fatal EEEV: Patient A (1938 slide scrapings) and Patients B–F (formalin-fixed paraffin-embedded blocks from 2004–2020). Study focus is viral sequence diversity. Histopathology is a secondary finding.

**Clinical background (verbatim intro):** The clinical course is "systemic febrile illness followed by neurologic disease, including disorientation, seizures, brain inflammation, and coma." Imaging shows "lesions in the basal ganglia and cerebral cortex," with "neutrophilic cerebrospinal fluid (CSF) pleocytosis with elevated protein levels."

**Patients (Table 1, verbatim):**
- A: 4-month-old male, 1938, immunocompetent.
- B: 13-year-old male, 2004, immunocompetent.
- C: 5-year-old female, 2005, immunocompetent, prior seizure history.
- D: 63-year-old woman, 2012, rituximab for follicular lymphoma.
- E: 59-year-old woman, 2019, large granular lymphocytic leukemia.
- F: 61-year-old woman, 2020, trastuzumab, docetaxel and capecitabine for breast cancer.

**Autopsy findings (Table 1, verbatim fields, read by patient):**

| Finding | A | B | C | D | E | F |
|---|---|---|---|---|---|---|
| Diffuse edema | Yes | Yes | Yes | Yes | Yes | Yes |
| Herniation | No | Yes | Yes | No | Yes | Yes |
| Duret hemorrhage | No | No | No | Yes | Yes | Yes |
| Inflammatory infiltrates | Yes | Yes | Yes | Yes | Yes | Yes |
| Vasculitis | No | Yes | No | No | No | No |
| Fibrinoid necrosis | No | Yes | Yes | No | No | No |
| Microglial activation/nodules | Yes | Yes | Yes | Yes | Yes | Yes |
| Necrosis | Yes | No | No | No | Yes | Yes |
| Thrombosis | Yes | Yes | No | No | No | No |
| Microinfarcts | No | No | Yes | No | No | No |
| Hypoxic-ischemic changes | No | No | Yes | No | Yes | Yes |

**Key histopathology statements (verbatim):**
- "Key postmortem neuropathological findings were also similar between patients."
- These include "perivascular and parenchymal inflammatory infiltrates, necrosis, and microglial activation in all cases." The table above shows that necrosis was not present in every case, so the "all cases" phrasing applies only to the listed features.
- "Herniation and/or Duret hemorrhages were also common, as were microinfarcts and hypoxic-ischemic changes."

**Viral RNA in situ hybridization (ISH) (verbatim):**
- EEEV RNA was confirmed by RNAscope ISH on FFPE slides from Patients B–F (22 slides total).
- "Positive staining was qualitatively observed in all sections except spinal cord from Patients B and D."
- Staining was "present in cell bodies and processes, morphologically consistent with neurons." This is morphological attribution, not a cell-type stain.
- Quantified staining "varied between 0.03% and 7.9% across patients and brain regions."
- "The thalamus and frontal lobe samples had the highest percentage of tissue stained for all patients except Patient C." The same paragraph also says "cerebellum had the highest percentage of tissue stained," which is ambiguous. Most cerebellum samples failed sequencing.
- The authors interpret this as "suggesting a potential within-brain tropism for thalamus and frontal lobe."
- Staining "loosely correlated with the number of EEEV reads per million total reads."

**Compartmentalization (verbatim):** CNS viral populations differ from those in circulation, which "suggests compartmentalized replication and/or a bottleneck at the blood–brain barrier." Within-patient variation was "tightly compartmentalized, mostly nonsynonymous iSNVs" (abstract).

**From the model-extracted summary (unverified):**
- Patients B and C had the "regions of greatest inflammation on magnetic resonance imaging and neuropathology" in the original study (ref. 8).
- An earlier study (ref. 8) reported the highest EEEV antigen by IHC in "thalamus, frontal cortex, and temporal cortex."
- The summary said the paper gives no IHC of its own, no host cytokine or immune data, and no infected-cell identification beyond the morphological neuron statement.

**Limits:** Six patients, one from 1938, with no IHC, no host-response measurement, and no cell-type phenotyping.

---

## 5. Nature Communications 2024, VLDLR and ApoER2 as alphavirus receptors: NOT RETRIEVED
The PMC page (PMC11297306) returned a bot check. I have no citation details, no receptor data, and no experimental results. The VLDLR and ApoER2 material above comes from the Kordowitzki review, which cites that work as Cao et al. (ref. 13), and from the Umar summary. It is not a substitute for the Nature Communications paper.

---

## What is still needed
- **Items 1 and 5:** Access through a different route is required. Retrying the same PMC URL will hit the same check.
- **Item 2:** The pathogenesis, immune response and brain-IHC sections (roughly characters 40,000–140,000 of the HTML) need a verbatim read. The HTML and the PDF were not readable with the current tools.

## Report: Alphavirus genome and virion facts, plus EEEV lineage search

None of the three pages gives an EEEV-specific genome length in nucleotides, and no fetched abstract describes the EEEV lineages in terms of genome sequence. The genus-level figures below are the only lengths available. All three sources are non-preapproved, so quotes are kept short.

### 1. ViralZone, "Alphavirus ~ ViralZone"
URL: https://viralzone.expasy.org/625 (HTTP 200, read in full for the requested topics)

- **Genome:** "Monopartite, linear, ssRNA(+) genome of 11-12 kb. The genome is capped and polyadenylated."
- **Gene order and expression:** The page does not give an explicit gene order. It states that "The whole genome is translated into a non-structural polyprotein" and that a subgenomic mRNA gives the structural polyprotein late in infection.
- **Read-through:** "RdRp is expressed by suppression of termination at the end of 10% of nsP polyproteins."
- **Frameshift:** A truncated structural polyprotein, TF, is produced "by ribosomal frameshifting in the 6K region."
- **Enzymes listed:** nsp1 (N7 MTase and GTase, capping), nsp2 (helicase and protease), nsp3 (ADP-ribosylhydrolase), nsp4 (RdRp), and the capsid protease (Peptidase S3).
- **Virion:** "Enveloped, spherical, icosahedral, 65-70nm in diameter, capsid with a T=4 icosahedral symmetry made of 240 monomers. The envelope contains 80 spikes, each spike are trimer of E1/E2 proteins."
- **Replication (cytoplasmic, eight steps):** attachment and clathrin-mediated endocytosis, then endosomal membrane fusion and genome release. Next come translation of the polyprotein and replication in "cytoplasmic viral factories at the surface of endosomes." Then comes subgenomic expression of the structural proteins, capsid assembly in the cytoplasm, and budding at the plasma membrane.
- **Natural hosts:** "Human, mammals, marsupials, birds, mosquitoes."
- **Transmission:** "Zoonosis, arthropod bite."
- **EEEV:** Listed as a species. No EEEV genome length or lineage information appears.

### 2. ICTV, "Family: Togaviridae | ICTV"
URL: https://ictv.global/report/chapter/togaviridae/togaviridae (HTTP 200, read in full)

The genus-level Alphavirus subpage is linked from this report, but I did not fetch it. The family page contains the relevant genus content.

- **Genome size (conflicting figures in the same chapter):**
  - Summary and Table 1: "single-stranded positive-sense RNA genomes of 10–12 kb."
  - Nucleic acid section: "single-stranded, positive-sense RNA genomes ranging from 9.7–11.8 kb."
- **Genome layout:** "5ʹ-cap (viral type 0 7meGpppA) and non-coding region followed by genes for the non-structural and structural proteins, a 3ʹ-non-coding region and a poly(A) tail."
- **Gene order:** "5ʹ – nsP1 (methyltransferase and guanyltransferase) – nsP2 (helicase and protease) – nsP3 (phosphoprotein, (ADP-ribosyl) hydrolase …) – nsP4 (RNA dependent RNA polymerase, terminal adenylyltransferase) – 3ʹ."
- **Structural gene order:** "capsid, E3, E2, 6K/TF, and E1."
- **Protein count:** "The genome of alphaviruses encodes 10 different proteins."
- **Stop codon:** "There is a stop codon present between the nsP3 and nsP4 genes in the majority of alphaviruses."
- **Virion:** "Virions are spherical, enveloped particles about 70 nm in diameter." "Both the nucleocapsid core and the trimeric glycoprotein spikes are arranged with T=4 icosahedral symmetry." Eighty spikes, each made of three E1–E2 heterodimers. Sedimentation is 280S. E3 is non-covalently associated with the spikes in some alphaviruses. TF is present in sub-stoichiometric amounts.
- **Replication:** "Alphavirus replication complexes (termed spherules) are initially formed at the plasma membrane of infected vertebrate cells." The chapter describes nsP1–nsP4 processing, negative-strand synthesis, and the 26S subgenomic mRNA. Budding at the plasma membrane acquires E1 and E2.
- **Host range:** "Humans and nonhuman primates, equids, birds, amphibians, reptiles, rodents, pigs, sea mammals, salmonids, mosquitoes and some other arthropods; most alphaviruses are mosquito-borne." Eilat virus is restricted to insect cells.
- **Madariaga virus:** "was assigned to the species Madariaga virus" after the EEEV subtypes were reclassified (Arrigo et al., 2010). The chapter says the change rested on "major differences in vector usage and human virulence for most strains."

### 3. Europe PMC REST search (EEEV genome and lineage query)
URL: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%22eastern%20equine%20encephalitis%20virus%22%20AND%20%28genome%20OR%20%22complete%20genome%22%20OR%20phylogenetic%29%20AND%20%28lineage%20OR%20%22lineage%20I%22%29&format=json&pageSize=10&resultType=core

The query returned 341 hits in total. Only the first page (10 records) was fetched. The first six records below were read from verbatim text. The last four, and the first partial record, come from the model-extracted summary of the rest of the response, so treat them as less certain.

**Verbatim abstracts**

- **PMID 40774241.** Medina G et al. "Eastern Equine Encephalitis Virus Exhibits More Charged Amino Acids in Its Envelope Proteins, Compared to Madariaga Virus." *Am J Trop Med Hyg*, 2025, 113(4):879–882.
  - This is the key lineage source. The abstract refers to "Eastern equine encephalitis virus (EEEV; complex lineage I)" in North America, and to "lineages II, III, and IV, also known as Madariaga virus (MADV), which are prevalent in Central and South America."
  - It compares structural polyprotein sequences. It reports substitutions in E3, E2 and E1, but states no genome length.
- **PMID 41849539.** Hayashi DJ et al. "Investigation of neurotropic arboviruses in wild and domestic animals in Amazon region, 2023-2024." *Mem Inst Oswaldo Cruz*, 2026, 121:e250013.
  - The abstract reports that a MADV isolate from Pará "belongs to lineage III of EEEV, showing most similarity to strains from Guyana and Argentina." It gives no genome length.
- **PMID 41600727.** Garzaro D et al. "Isolation of Madariaga Virus (MADV) in a Horse Coinfected with Equine Infectious Anemia in Venezuela: A Review of MADV Circulation in the Country." *Vet Sci*, 2026, 13(1):71.
  - MADV is described as "formerly known as the South American variant of Eastern Equine Encephalitis virus (EEEV)." The complete genome was sequenced by next-generation sequencing, but no nucleotide length is given.
- **PMID 42247440.** Levade I et al. "RNA metagenomic profiling of mosquito viromes associated with Vector-Borne diseases in Quebec, Canada." *PLoS One*, 2026, 21(6):e0350663. No EEEV genome or lineage content.
- **PMID 42521678.** Blanco S et al. "Western Equine Encephalitis Virus in Blood Donors during Outbreak, Argentina, 2023-2024." *Emerg Infect Dis*, 2026, 32(8). This is WEEV, not EEEV, and it gives no genome length.
- **PMID 42521468.** Spinsanti L et al. "Epidemiologic, Entomologic, and Virologic Findings during Reemergence of Western Equine Encephalitis Virus, Argentina." *Emerg Infect Dis*, 2026, 32(8):1275–1285. This is WEEV, not EEEV, and it gives no genome length.

**Model-summary records (less certain)**

- **PMID not shown.** The first record was cut mid-abstract. It concerns WEEV, not EEEV.
- **PMID 42515544.** *Viruses*, 2026. "Eastern Equine Encephalitis Virus Complex: Human Disease, Diagnosis and Treatment." The summary reports no genome or lineage statement. "Madariaga Virus" appears only as a keyword.
- **PMID 42517626.** *Microbiol Spectr*, 2026. Metaviromic profiling of mosquito excreta. Not EEEV.
- **PMID 41836173.** *PeerJ*, 2026. Amazon mosquito metagenomics. Not EEEV.
- **PMID 40885807.** *Sci Rep*, 2025. Rat pathogen screening on an airplane. Not EEEV.

**Gaps:** No fetched page states the EEEV genome length in nucleotides. For that, the EEEV reference sequence record (the NCBI RefSeq entry for the EEEV reference strain) would need to be checked directly. ViralZone lists EEEV reference-strain UniProt entries, but the page gives no lengths for them.

The URL you gave resolves to a JAMA Patient Page by Krista Roberts, not the JAMA Insights review you described. It links to the review by Staples and Gould, so I'll check the DOI you provided and that linked article.

Both PMC pages for #2 and #3 returned a reCAPTCHA bot check. I'll try the CDC URL for #3 as instructed, and read the rest of the PMC #1 article, which was only partly read.

The DOI you gave resolves to the JAMA Insights review, but only its abstract teaser is visible. The full text is paywalled, so I could not confirm the 2024 case counts, case-fatality rate, neurologic proportion, or management recommendations from it.

**The first URL you gave is a different article.** https://jamanetwork.com/journals/jama/fullarticle/2837066 is a JAMA Patient Page, not the Insights review:
- Title: "What Is Eastern Equine Encephalitis?"
- Author: Krista Roberts, MD, MPH (Fishbein Fellow, JAMA)
- JAMA 2025;334(12):1124. Published online July 31, 2025. DOI: 10.1001/jama.2025.11193
- The page is publicly readable. Its text is not paywalled.

**The Insights review you want** (https://doi.org/10.1001/jama.2025.9073 redirected with a 302 to https://jamanetwork.com/journals/jama/fullarticle/2836257, which I read):
- Title: "Eastern Equine Encephalitis in the US"
- Section: JAMA Insights
- Authors: J. Erin Staples, MD, PhD; Carolyn V. Gould, MD, MSCR (both Arboviral Diseases Branch, Division of Vector-Borne Diseases, US CDC, Fort Collins, Colorado)
- Journal: JAMA 2025;334(6):530–531. Published online July 9, 2025
- DOI: 10.1001/jama.2025.9073
- Issue date shown in the permissions link: 2025-08-12
- Accessible text: only the opening paragraph, which says EEEV is a neurotropic RNA virus transmitted mainly by mosquito bite, with *Culiseta melanura* maintaining circulation among birds. The page states "Get Access" and offers a PDF download; the full text was not accessible to me. I did not see the 2024 case counts, case-fatality rate, neurologic proportion, or management recommendations for this review.

**Numbers in the Patient Page** (not the Insights review, but they are the closest visible data). I have not verified these against the review:
- "In 2024, 19 cases of EEE were reported in the US." The page cites the Insights review as reference 1.
- "Among 193 US patients with EEE reported to the CDC from 2005 to 2024, 94% had neuroinvasive disease and 41% died."
- Fewer than 5% of infected people develop neuroinvasive disease, and more than 95% have no symptoms.
- Management, from the Patient Page: "There are no specific treatments for EEE." Care is supportive, and neuroinvasive patients may need ICU care with mechanical ventilation. There is no vaccine.

The Patient Page cites the Insights review as its source. So the 2024 count and the 193-patient figures probably come from it, but I could not confirm that.

To check the Insights review's numbers, you would need institutional access or the PDF from the article page: https://jamanetwork.com/journals/jama/article-abstract/2836257.

The PMC page returned a reCAPTCHA check instead of the article. I'll try the AJTMH URL you provided, once.

I could not retrieve the article's content from either source, so I have no epidemiology figures to report.

**PMC page (https://pmc.ncbi.nlm.nih.gov/articles/PMC5953388/):** Fetched with HTTP 200, but the response was a bot check, not the article. The body read "Checking your browser before accessing pmc.ncbi.nlm.nih.gov ... Click here if you are not automatically redirected after 5 seconds." It contains no citation, data, or text from the paper. Sending this URL again would most likely hit the same check.

**AJTMH page (https://www.ajtmh.org/view/journals/tpmd/98/5/article-p1472.xml):** Fetched once as you asked, and it returned HTTP 403 Forbidden. The response body was not retrieved. This is a permanent failure for this URL, so retrying would fail the same way.

Because neither page was readable, I have not filled in the citation (authors, title, journal, year, volume, pages, PMID, DOI) or any of the requested numbers from memory. To get them, you could open the PMC or AJTMH page in a browser and paste the text here, or share the PDF so it can be read locally. Another option is to look up PMID 29256869 (the PMC ID is PMC5953388) in PubMed for the citation metadata. I have not verified that PMID, so please confirm it against the PubMed record.

Two of the MDPI pages timed out, so I'll retry each once. The Springer URL redirected to a login page, so I'll try the nature.com address as you specified.

## Summary

- **#1 (PMC12295480):** Read. Part of the article was not read verbatim (see the coverage note).
- **#2 (PMC13173428):** Not read. PMC returned a reCAPTCHA bot check. I have no publisher URL for this article, and I will not guess one from the title. If you send the DOI or publisher link, I will try it once.
- **#3 (PMC13132256):** PMC returned the same bot check. The CDC fallback page loaded and is fully read below.

---

## 1. Vail et al., "Modeling Virus-Associated Central Nervous System Disease in Non-Human Primates" (PMC12295480)

**Citation:** Vail KJ, Macha BN, Hellmers L, Fischer T. *Int J Mol Sci*. 2025 Jul 17;26(14):6886. doi:10.3390/ijms26146886. PMID 40725130. Received 2025 Jun 5; accepted 2025 Jul 14. Authors are from the Division of Comparative Pathology, Tulane National Primate Research Center, Covington, LA. Open access, CC BY 4.0. Final URL read: https://pmc.ncbi.nlm.nih.gov/articles/PMC12295480/

**Coverage note:** The first 39,941 characters were read verbatim. This covers the abstract, introduction, Table 1, the flavivirus, alphavirus and start of herpesvirus sections, through the start of section 4.6 (CMV). The middle of the article, from the CMV section through the HIV and SARS-CoV-2 sections, was not read verbatim. A second fetch returned only the reference list, so the middle is out of reach with this tool. Statements about HIV/SIV and SARS-CoV-2 below come from a model-extracted summary and are unverified. Most of the body reports below are verbatim.

**Scope (abstract, verbatim):** The review covers "West Nile virus, the equine encephalitis viruses, Zika virus, and herpesviruses," plus HIV on cART and SARS-CoV-2. It states that NHPs "most closely mirror human disease pathogenesis and susceptibility." It also says in vitro models "fail to fully capture the nuances of an intact immune system."

**Table 1 (NHP models of CNS-associated viral disease), entries for the equine encephalitis viruses:**
- Eastern equine encephalitis virus: neurotropism "Directly neurotropic"; advantage "Aerosol infection model"; disadvantage "Most infections are subclinical."
- Venezuelan equine encephalitis virus: "Directly neurotropic"; advantage "Recapitulates human disease symptoms"; no disadvantage listed.
- Western equine encephalitis virus: "Directly neurotropic"; advantage "Aerosol infection model"; disadvantage "Limited studies."

Note: the EEEV table entry "Most infections are subclinical" sits uneasily with the EEEV text in section 3.1, which describes lethal disease. Flag this if you cite the table.

**Species and viral CNS disease, as stated in the verbatim text:**
- **Zika virus:** Rhesus macaque (*Macaca mulatta*) and pigtail macaque (*M. nemestrina*). Fetal infection studies are cited. Adult macaques develop "rash and transient fever." Neurotropic strains cause neuroinflammation and BBB disruption.
- **West Nile virus:** Old-World NHPs are "naturally susceptible." Infection is "usually subclinical." An aged Barbary macaque (*M. sylvanus*) naturally infected with WNV developed meningoencephalitis. Experimental clinical disease in aged rhesus or cynomolgus (*M. fascicularis*) macaques was not achieved. Neuroinvasive disease was produced by intracerebral inoculation.
- **Equine encephalitis viruses:** Covered in section 3, below.
- **Herpes simplex virus-1:** Rhesus macaques inoculated by lip scratch developed oral vesicles, with CNS inflammatory infiltrates and viral antigen in brain and spinal cord. New World marmosets are described as "exquisitely sensitive" and are "key models of HSV-1 encephalitis." Marmosets developed meningoencephalitis.
- **HSV-2:** Rhesus macaques are controversially susceptible. At least one study found them "refractory." Capuchins (*Cebus apella*) had vulvovaginal lesions without neurological signs.
- **Varicella-zoster virus:** Simian varicella virus in Old-World macaques. CNS involvement is "rare," and NHP CNS studies are "limited."
- **CMV:** Rhesus CMV is used as a model for human CMV. Clinical disease in seropositive rhesus was historically seen only with SIV-induced immunodeficiency.
- **HIV/SIV and SARS-CoV-2 (summary only, unverified):** The summary names rhesus macaques for SIV/cART CNS reservoirs and SARS-CoV-2 neuropathology, and names African green monkeys for SARS-CoV-2.

**Equine encephalitis viruses (section 3, verbatim):**
- Intro: the equine encephalitis viruses "produce a self-limiting fever in most humans and horses, but may progress to serious neurological manifestations" in "up to 4% of cases." Human histology includes "mononuclear inflammation, demyelination, intracerebral hemorrhage, and necrosis."
- Diagnosis: "Historically, diagnosis has relied on brain biopsy, but thankfully, modern next-generation sequencing of serum and cerebrospinal fluid (CSF) is diagnostic."
- Biosafety: "aerosolized EEV are highly infectious and can cause fatal encephalitis." The review says aerosol transmission "is not a natural route, necessitating the use of animal models."
- **EEEV** is "the most pathogenic of the EEV in humans and NHPs." Aerosol exposure caused "fever, seizures, and ultimately death in CMs and common marmosets due to encephalitis." The text states that "the neuropathogenicity of EEEV does not appear to be restricted by route of infection," because subcutaneous inoculation also produced clinical signs and death.
- **VEEV:** Six subtypes (I–IV, with epizootic and enzootic strains). "VEEV does not cause mortality in macaques except through intracranial inoculation." Aerosolized VEEV in cynomolgus macaques caused fever, viremia and ataxia. Subcutaneous epizootic VEEV in rhesus caused fever, anorexia, diarrhea and depression, while cynomolgus remained subclinical. Enzootic strains caused subclinical infection in rhesus. The review proposes olfactory entry to explain the route difference, but says this "has not been demonstrated in human or NHP autopsy specimens."
- **WEEV:** NHP studies are "limited." Aerosol challenge caused fever, anorexia and tremors, with "fatality in 3 of 12 CMs." Brain, meningeal and some spinal cord inflammation was found. Subcutaneous exposure was subclinical.

**How well animal findings match human disease (verbatim):**
- Mice differ from humans in genetics, lifespan, anatomy and metabolism. Rodents "lack important human immune receptors."
- Old-World NHPs "anatomically and physiologically closely resemble human brain structure, immune system maturity, and BBB composition."
- For ZIKV, microcephaly "is not observed in macaques," which the review calls a limitation.
- For WNV, human clinical disease is mostly in the elderly. Aged macaques did not develop clinical disease experimentally, which the review says is only partly mirrored.
- For HSV-2, the review says RMs are an "somewhat controversial" model.
- The introduction says NHPs "bridge a key gap in studies modeling human disease pathogenesis," especially for CNS disease.

**Stated limitations (verbatim where marked, otherwise paraphrase):**
- Most NHP infections are subclinical, which limits WNV and EEEV neurological modeling (Table 1, and WNV text).
- Experimental WNV clinical disease required intracerebral inoculation.
- Aerosol is not a natural route for EEV, so aerosol models test countermeasures and pathogenesis but not natural transmission.
- No EEEV autopsy or IHC data from NHPs or humans are described for the neurotropic route hypothesis (VEEV text).
- Limited NHP data exist for WEEV.
- Summary-only (unverified): "NHP model does not always fully mirror human disease" and strain-dependent SIV tropism and reservoir effects.

---

## 2. "Eastern equine encephalitis—104 horses (1979-2017)" (PMC13173428)

**Not read.** PMC returned a bot check page: "Checking your browser - reCAPTCHA" (HTTP 200, 176 characters). The page has no article content. I have no publisher URL for this article, so I did not try one. Re-sending the same PMC URL would return the same check. Send the DOI or publisher link and I will try that once.

Items you asked for (breeds, ages, clinical signs, CSF and bloodwork, case fatality, treatments, factors associated with death, seasonality and weather) are not in my report. I have no information on them.

---

## 3. MMWR "Notes from the Field: Increase in Eastern Equine Encephalitis Virus Activity — Vermont, 2023–2024"

**Citation:** Strelau KM, Pareles E, Kelso P, Matusevich C, Casey P, Doncaster E, Levine K, Gould CV, Staples JE, Fitzpatrick KA, Burkhalter KL, Connelly CR, Kwit NA. *MMWR Morb Mortal Wkly Rep* 2026;75(16):211–213. Published April 30, 2026. DOI: 10.15585/mmwr.mm7516a2.

**PMC not read.** PMC returned a bot check (HTTP 200, 176 characters). The CDC URL https://www.cdc.gov/mmwr/volumes/75/wr/mm7516a2.htm loaded (HTTP 200) and was read in full. Note that the CDC page is the MMWR publisher site, and the PMC copy was not checked.

**Human cases:**
- 2012: two human EEE cases reported (first in Vermont).
- 2013–2023: no human cases reported.
- 2024: two men from the same northwestern county had neuroinvasive EEE. One was identified in July, before any mosquito detections, and survived. The second died in early September.
- The 2012–2022 total is two human and four animal EEE cases. The 2011 emu farm outbreak is cited separately.
- Quote from the text: "Approximately one third of human cases are fatal, and many survivors experience long-term neurologic sequelae."

**Animal (equine) cases:**
- 2012–2013: VDH investigated four equine EEE cases. Three horses died. None had travel history or vaccination.
- 2014–2022: no equine cases.
- 2023 and 2024: three equine EEE cases in northern Vermont. None had recent travel or documented recommended EEE vaccination. None survived.
- The MMWR text names no other animal species. No cases in other species are described.

**Mosquito surveillance:**
- Method: about 100 sites statewide, June–October each year. Mosquitoes are trapped, identified and pooled. Pools are tested weekly by RT-PCR at VDH and CDC labs.
- 2012–2015: EEEV detected in 42 pools (median nine positive pools per year).
- 2016–2022: no virus detected in pools.
- 2023: 14 positive pools from three towns.
- 2024: 86 positive pools from 16 towns in northern and western Vermont.
- Total for 2023–2024: 100 positive pools.
- Positive species across the 100 pools: *Culiseta melanura* (64, primary enzootic vector), *Coquillettidia perturbans* (nine, bridge vector that feeds on humans, horses and birds), *Culex pipiens-restuans* (six, bridge vector).

**Emu farm outbreak:** The article mentions only "a 2011 outbreak of EEEV on a Vermont emu farm," citing Saxton-Shaw et al. (PLoS One 2015). It gives no other details (no numbers of birds, deaths or sampling). Do not cite the emu outbreak from this article for those details.

**Response and conclusions (paraphrase and short quotes):**
- The response included preparing permits and contracts for possible aerial adulticiding, a health briefing, advisories, and multilingual flyers.
- Quote: "because horses are dead-end hosts (i.e., they do not produce sufficient virus to transmit it back to mosquitoes)." Per the article, equine vaccination therefore does not reduce human risk.
- CDC recommends a One Health approach and integrated vector management.
- Quote: "Clinicians and veterinarians should consider EEE in human and equine patients with acute febrile or neurologic illness."
- The article says EEE outbreaks in the Northeast have become more frequent and have spread northward since the 1930s, with a record surge in 2019. The causes are unknown.

**Key references cited by the MMWR article:**
1. Morens DM, Folkers GK, Fauci AS. *N Engl J Med* 2019;381:1989–92. doi:10.1056/NEJMp1914328.
2. Berl E, et al. *Am J Trop Med Hyg* 2013;88:103–7 (deer serosurvey, 2010).
3. Mutebi JP, et al. *J Wildl Dis* 2012;48:1109–12 (moose).
4. Saxton-Shaw KD, et al. *PLoS One* 2015;10:e0128712 (2011 Vermont outbreak).
5. Armstrong PM, Andreadis TG. *J Med Entomol* 2022;59:1–13.

All eight queries returned exactly one hit each (hitCount 1), so none came back empty. Five of the requested titles were partial, and the records have fuller titles, noted below. Every record is from the Europe PMC search endpoint (version 6.9, HTTP 200, JSON).

## 1. "Eastern Equine Encephalitis Virus in the United States, 2003-2016"
- **Title:** Eastern Equine Encephalitis Virus in the United States, 2003-2016. (trailing period as returned)
- **Authors:** Lindsey NP, Staples JE, Fischer M.
- **Journal:** Am J Trop Med Hyg (The American journal of tropical medicine and hygiene), vol 98, issue 5, pubYear 2018 (dateOfPublication "2018 May")
- **Pages:** 1472-1477
- **PMID:** 29557336 | **PMCID:** PMC5953388 | **DOI:** 10.4269/ajtmh.17-0927
- **Abstract statistics (verbatim numbers):**
  - Study period: 2003 through 2016, 14-year period
  - "633 counties from 33 states reported EEEV activity"
  - 88% of those counties reported activity only in nonhuman species
  - "A total of 121 human cases of EEEV disease were reported"
  - "a median of eight cases reported annually"
  - "The national average annual incidence of EEEV neuroinvasive disease was 0.03 cases per million population."
  - Highest-incidence states named: New Hampshire, Massachusetts, Vermont, Maine, Alabama (no rates given)
  - Incidence highest among males and among persons aged < 5 and > 60 years (no rates given)
  - "118 (98%) case patients were hospitalized and 50 (41%) died."
  - Case fatality ratio was highest among patients aged ≥ 70 years (no value given)
  - No incidence or fatality figure is given for the individual age groups.

## 2. "Eastern equine encephalitis in children"
- **Returned title:** Eastern equine encephalitis in children, Massachusetts and New Hampshire,USA, 1970-2010.
- **Authors:** Silverman MA, Misasi J, Smole S, Feldman HA, Cohen AB, Santagata S, McManus M, Ahmed AA.
- **Journal:** Emerg Infect Dis, vol 19, issue 2, pubYear 2013; pages 194-201; quiz 352
- **PMID:** 23343480 | **PMCID:** PMC3559032 | **DOI:** 10.3201/eid1902.120039
- **Abstract:** Clinical, laboratory and radiographic characteristics of 15 pediatric cases during 1970-2010. Clinical outcomes: severe neurologic deficits in 5 (33%), death of 4 (27%), full recovery in 4 (27%), mild deficits in 2 (13%). A short prodrome was associated with greater risk of death or severe disease.

## 3. "Clinical and neuroradiographic manifestations of eastern equine encephalitis"
- **Title:** Clinical and neuroradiographic manifestations of eastern equine encephalitis.
- **Authors:** Deresiewicz RL, Thaler SJ, Hsu L, Zamani AA.
- **Journal:** N Engl J Med, vol 336, issue 26, pubYear 1997 (1997 Jun 26); pages 1867-1874
- **PMID:** 9197215 | **PMCID:** none returned | **DOI:** 10.1056/nejm199706263362604 (returned in lowercase)
- **Abstract statistics (verbatim numbers):**
  - Review period: cases reported in the US "between 1988 and 1994"
  - "The records of 36 patients were studied, along with 57 computed tomographic (CT) scans and 23 magnetic resonance imaging (MRI) scans from 33 patients."
  - "The mortality rate was 36 percent"
  - "35 percent of the survivors were moderately or severely disabled."
  - MRI: all eight comatose patients abnormal, and all three noncomatose patients who later became comatose abnormal
  - "The CT results were abnormal in 21 of 32 patients with readable scans."
  - Basal ganglia lesions: 71 percent on MRI, 56 percent on CT
  - Thalamic lesions: 71 percent on MRI, 25 percent on CT
  - Brain stem lesions: 43 percent on MRI, 9 percent on CT
  - Cortical lesions, meningeal enhancement and periventricular white-matter changes were less common (no figures given)
  - No incidence rate, median age, or case count beyond these numbers appears in the abstract.

## 4. "Eastern equine encephalitis virus in mosquitoes and their role as bridge vectors"
- **Title:** Eastern equine encephalitis virus in mosquitoes and their role as bridge vectors.
- **Authors:** Armstrong PM, Andreadis TG.
- **Journal:** Emerg Infect Dis, vol 16, issue 12, pubYear 2010; pages 1869-1874
- **PMID:** 21122215 | **PMCID:** PMC3294553 | **DOI:** 10.3201/eid1612.100640
- **Abstract:** Study of mosquitoes collected in Connecticut. Cs. melanura was the main EEEV source, with 83 [68%] of 122 virus isolations. The abstract also says Cs. melanura was the only species to consistently support high virus titers.

## 5. "Transmission of Eastern Equine Encephalitis Virus From an Organ Donor"
- **Returned title:** Transmission of Eastern Equine Encephalitis Virus From an Organ Donor to 3 Transplant Recipients.
- **Authors:** Pouch SM first; the authorString ends with the collective "Eastern Equine Encephalitis Virus Transplant Transmission Investigation Team."
- **Journal:** Clin Infect Dis, vol 69, issue 3, pubYear 2019; pages 450-458
- **PMID:** 30371754 | **PMCID:** PMC6488434 | **DOI:** 10.1093/cid/ciy923
- **Abstract:** In fall 2017, 3 solid organ transplant recipients from one donor developed encephalitis within 1 week. Laboratory evidence of EEEV infection was found in all recipients and the donor. No EEEV infection was found among donors of the 8 transfused blood products. Neuroinvasive EEEV "contributed to the death of 1 organ recipient and likely contributed to death in another."

## 6. "Safety and immunogenicity of a trivalent virus-like particle vaccine"
- **Returned title:** Safety and immunogenicity of a trivalent virus-like particle vaccine against western, eastern, and Venezuelan equine encephalitis viruses: a phase 1, open-label, dose-escalation, randomised clinical trial.
- **Authors:** Coates EE first; the authorString ends with "VRC 313 Study Team."
- **Journal:** Lancet Infect Dis, vol 22, issue 8, pubYear 2022; pages 1210-1220
- **PMID:** 35568049 | **PMCID:** PMC9329218 | **DOI:** 10.1016/s1473-3099(22)00052-4 (returned in lowercase)
- **Abstract:** Phase 1 trial, 30 participants, mean age 32 (range 21-48); 16 [53%] female, 14 [47%] male. Injection-site pain and tenderness in 22 [73%] of 30; malaise in 15 [50%] of 30. Four-week post-dose seroconversion: EEEV 24 [83%] of 29, VEEV 26 [90%] of 29, WEEV 27 [93%] of 29, all three 22 [76%] of 29. Trial registered as NCT03879603.

## 7. "Eastern equine encephalitis and use of IV immunoglobulin therapy"
- **Returned title:** Eastern equine encephalitis and use of IV immunoglobulin therapy and high-dose steroids.
- **Authors:** Wilcox DR, Collens SI, Solomon IH, Mateen FJ, Mukerji SS.
- **Journal:** Neurol Neuroimmunol Neuroinflamm, vol 8, issue 1, pubYear 2021; article e917 (pageInfo "e917")
- **PMID:** 33172962 | **PMCID:** PMC7713729 | **DOI:** 10.1212/nxi.0000000000000917 (returned in lowercase)
- **Abstract statistics (verbatim numbers):**
  - Retrospective study, 2 Boston centers, 2005 to 2019
  - "Of 17 patients (median [IQR] age, 63 [36-70] years; 10 (59%) male, and 16 (94%) White race)"
  - Fever 17 (100%); encephalopathy 15 (88%); headache 12 (71%)
  - CSF differential: "Eleven of 14 patients" had neutrophil predominance, "mean = 60.6% of white blood cells"
  - CSF protein "median [IQR], 100 mg/dL [75-145]"
  - Basal ganglia n = 9/17, thalamus n = 7/17, mesial temporal lobe n = 7/17
  - "A total of 11 patients (65%) received IVIG; 8 (47%) received steroids."
  - IVIG timing vs. mRS: r = 0.72, p = 0.02
  - "The mortality was 12%."

## 8. "Eastern equine encephalitis in a flock of emus"
- **Returned title:** Eastern equine encephalitis in a flock of emus (Dromaius novaehollandiae).
- **Authors:** Tully TN, Shane SM, Poston RP, England JJ, Vice CC, Cho DY, Panigrahy B.
- **Journal:** Avian Dis, vol 36, issue 3, pubYear 1992; pages 808-812
- **PMID:** 1417619 | **PMCID:** none returned | **DOI:** 10.2307/1591790
- **Abstract statistics (verbatim numbers):**
  - Outbreak in southeastern Louisiana; juvenile and adult breeders aged 20 to 36 months
  - "an attack rate of 76% and a case fatality rate of 87%"
  - Two recovered emus had EEE antibody detected.

## Notes for verification
- The API's `doi` values for records 3, 6, and 7 are lowercase. DOIs are case-insensitive, so the lowercase forms are equivalent to the uppercase forms in the `fullTextUrl` links.
- Records 3 and 8 have no PMCID, and the API marks them as not in Europe PMC full text.
- The abstract for record 3 is returned with HTML `<h4>` tags, which I removed for the statistics above.

Final URLs read:
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE%3A%22Eastern%20Equine%20Encephalitis%20Virus%20in%20the%20United%20States%2C%202003-2016%22&format=json&pageSize=5&resultType=core
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE%3A%22Eastern%20equine%20encephalitis%20in%20children%22&format=json&pageSize=5&resultType=core
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE%3A%22Clinical%20and%20neuroradiographic%20manifestations%20of%20eastern%20equine%20encephalitis%22&format=json&pageSize=5&resultType=core
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE%3A%22Eastern%20equine%20encephalitis%20virus%20in%20mosquitoes%20and%20their%20role%20as%20bridge%20vectors%22&format=json&pageSize=5&resultType=core
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE%3A%22Transmission%20of%20Eastern%20Equine%20Encephalitis%20Virus%20From%20an%20Organ%20Donor%22&format=json&pageSize=5&resultType=core
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE%3A%22Safety%20and%20immunogenicity%20of%20a%20trivalent%20virus-like%20particle%20vaccine%22&format=json&pageSize=5&resultType=core
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE%3A%22Eastern%20equine%20encephalitis%20and%20use%20of%20IV%20immunoglobulin%20therapy%22&format=json&pageSize=5&resultType=core
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE%3A%22Eastern%20equine%20encephalitis%20in%20a%20flock%20of%20emus%22&format=json&pageSize=5&resultType=core

I could not read any of the three articles, so I have no content from them to report. Nothing below comes from the pages themselves.

**1. Umar et al., Viruses 2026;18(7):692, MDPI (https://www.mdpi.com/1999-4915/18/7/692)**
- Blocked. The first attempt timed out, and the single permitted retry also timed out (60 s each).
- Because the page timed out and did not return an error code, a further retry would be a repeat of the same failure, and I did not attempt one.
- Nothing about disease mechanism, histopathology, immunohistochemistry, diagnosis, or treatment is available from this source. I have not filled those sections from memory.

**2. Nature Communications 2024, VLDLR receptor paper (https://link.springer.com/article/10.1038/s41467-024-50887-9)**
- Blocked. The Springer URL returned a 303 redirect to an authentication endpoint (https://idp.springer.com/authorize?response_type=cookie&client_id=springerlink&...), not to the article. I did not follow it because it is a login step, not the article itself.
- Per your instruction, I tried https://www.nature.com/articles/s41467-024-50887-9 once. It also returned a 303 redirect to a login endpoint (https://idp.nature.com/authorize?response_type=cookie&client_id=grover&...). This is a cross-host redirect to an identity provider, so I did not follow it.
- Result: the question of which alphaviruses bind VLDLR or ApoER2, which receptor domains are used, and what the structural work showed is unanswered from these sources.
- Citation details (authors, volume, article number, PMID) are also not available from these pages.

**3. EEEV blood-brain barrier organ-on-a-chip, Viruses 2026;18(5):548 (https://www.mdpi.com/1999-4915/18/5/548)**
- Blocked. The first attempt timed out, and the single retry also timed out. The URL does resolve as far as the fetch tool is concerned, but the page did not load.
- Barrier measurements, inflammatory mediators, and virus-crossing results are unavailable.

**What to try next**
- Access these three articles directly through a browser on a network with journal access. The MDPI pages may load there, and the Nature article may need a logged-in institutional session.
- Retrieve the Nature Communications article through your library or an institutional proxy, or via PubMed/PMC if an accepted manuscript is deposited there.
- The timeouts on the MDPI pages may be transient. Retrying later in a separate session may succeed, but I did not retry beyond the permitted attempt.

I've completed the retrieval. Here is the report.

---

# Eastern Equine Encephalitis (MONDO:0005736) — Comprehensive Disease Characteristics Report

**Interpretation note (stated up front, per ambiguity in the template):** The template's "Causal gene(s)" and "OMIM" fields are both "not recorded," and this is correct — **Eastern equine encephalitis (EEE) is not a Mendelian disorder and has no human causal gene.** Its causal agent is an infectious one: **eastern equine encephalitis virus (EEEV)**, a positive-sense single-stranded RNA virus of the genus *Alphavirus*, family *Togaviridae* (NCBITaxon:11021). Accordingly, Sections 4 (Genetic/Molecular), 9 (inheritance sub-items), and the genetic-testing/genetic-screening/genetic-counseling sub-items of Sections 10, 12 and 13 are **not applicable in the Mendelian sense**; I have repurposed them to cover (a) the *viral* genome, (b) *host* receptor genes and any candidate host susceptibility variants, and (c) the viral genetic lineages — and I say explicitly where a sub-item has no content.

A second interpretive choice: MONDO:0005736 is labelled with both "eastern equine encephalitis" and the exact synonym "Neuroinvasive Eastern equine encephalitis virus infection," so this report treats **neuroinvasive disease** as the core entity while describing the much larger iceberg of asymptomatic and non-neuroinvasive infection as its natural history.

**Retrieval limitations encountered in this session (so that absence of content is not read as absence of evidence):** NCBI Nuccore, PubMed, several PMC articles, Orphanet, AJTMH and the full texts of the 2025 *JAMA Insights* review, the 2026 *Viruses* EEEV-complex review (mid-sections), and both 2024 *Nature Communications* receptor papers were blocked by bot checks, paywalls or timeouts. Where I rely on an abstract, a search-engine extract of a source rather than the source itself, or a secondary citation, I say so inline. No PMID, DOI or ontology ID below is stated from memory; each was returned by a retrieval in this session.

---

## 1. Disease Information

### Overview

EEE is an acute, mosquito-borne arboviral infection. Most infections are silent; a minority produce a nonspecific systemic febrile illness; and fewer than ~5% produce meningitis or encephalitis, which is among the most lethal arboviral encephalitides in North America. CDC's clinician page states that EEE "is a severe disease that occurs in <5% of people infected with the virus," that "Most persons infected with eastern equine encephalitis virus have no apparent illness," and that it "is estimated to have a 30% case fatality in people who develop severe disease" ([CDC, Clinical Signs of EEE](https://www.cdc.gov/eastern-equine-encephalitis/hcp/clinical-signs/index.html), published May 2024, reviewed Oct 2026). MONDO's own definition opens: "Eastern equine encephalitis (EEE) is an acute arboviral infection caused by an alphavirus of the Togaviridae family" ([EBI OLS4, MONDO:0005736](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FMONDO_0005736)).

### Key identifiers (all retrieved, not inferred)

| Resource | Identifier | Source |
|---|---|---|
| **Mondo** | **MONDO:0005736** ("eastern equine encephalitis"); parent **MONDO:0006009** "viral encephalitis" | OLS4 |
| MeSH | **D020242** ("Encephalomyelitis, Eastern Equine"; introduced 2000) | [NCBI MeSH](https://www.ncbi.nlm.nih.gov/mesh/?term=Encephalomyelitis%2C+Eastern+Equine) |
| ICD-10-CM | **A83.2** | MONDO xref |
| ICD-9-CM | 062.2 | MONDO/DO xrefs |
| ICD-11 | Foundation entity **682536148** (no MMS stem code retrieved) | MONDO annotation `has exact match http://id.who.int/icd/entity/682536148` |
| Orphanet | **ORPHA:83594** | MONDO, MedGen, GARD, DO |
| Disease Ontology | **DOID:10841** | [disease-ontology.org](https://disease-ontology.org/term/DOID:10841) |
| UMLS | **C0153065** | MONDO, MedGen |
| MedGen | **102258** | [MedGen](https://www.ncbi.nlm.nih.gov/medgen/102258) |
| GARD | **10821** | [GARD](https://rarediseases.info.nih.gov/diseases/10821/eastern-equine-encephalitis) |
| EFO | 0007242 | MONDO xref |
| MedDRA | 10014587 (MONDO: "has close match") | MONDO |
| NCBI Taxonomy (agent) | **NCBITaxon:11021** "Eastern equine encephalitis virus" | OLS4 |
| OMIM | **None** — not a Mendelian entity | — |
| NCIT | No NCIT ID for the disease was returned by OLS4 for this term (the parent MONDO:0006009 carries NCIT:C35302) | OLS4 |

⚠️ **Unresolved discrepancy to record as a data-quality flag:** SNOMED CT. Disease Ontology gives **40177004**; MedGen lists **417496004** and **416925005**. These were not reconcilable from the pages retrieved — verify against a SNOMED release before loading either.

### Synonyms (retrieved)

- MONDO exact synonyms: "Eastern equine encephalomyelitis"; "Neuroinvasive Eastern equine encephalitis virus infection."
- MeSH entry terms: Eastern Equine Encephalitis; Eastern Equine Encephalomyelitis; Equine Encephalitis, Eastern; Eastern Equine Encephalomyelitis Virus Infection; Encephalitis, Eastern Equine.
- GARD additional names: "eastern equine encephalitis virus neuroinvasive disease"; "EEE - eastern equine encephalitis"; "neuroinvasive eastern equine encephalitis virus disease."
- DO: "EEE" (related synonym).
- Colloquial: "Triple E" — GARD uses it in its own summary: "Eastern equine encephalitis (Triple E) is an illness caused by a virus that comes from an infected mosquito bite."

### Provenance of the information in this entry

**Aggregated, disease-level and surveillance-derived**, not EHR/individual-patient-derived. The quantitative backbone comes from (i) CDC's **ArboNET** passive national arboviral surveillance system, analysed in peer-reviewed form by Lindsey et al. (PMID 29557336) and Lindsey et al. (MMWR 2020); (ii) single- and two-centre retrospective chart-review case series (PMIDs 23343480, 33172962, 9197215, 39969305); (iii) autopsy/archival-tissue series (PMID 37339758); and (iv) ontology/terminology resources. CDC explicitly cautions that "Underreporting affects all surveillance systems," that "Mild non-neuroinvasive cases are more often missed," and that cases are tabulated "by county of residence, not county or state of exposure" ([CDC Historic Data page](https://www.cdc.gov/eastern-equine-encephalitis/data-maps/historic-data.html)).

---

## 2. Etiology

### Disease causal factors — infectious

The **necessary and sufficient cause is infection with EEEV**. The virus is a monopartite, linear, capped and polyadenylated positive-sense ssRNA alphavirus. ICTV's *Togaviridae* chapter gives the genus genome as "single-stranded positive-sense RNA genomes of 10–12 kb" in its summary and Table 1, and "ranging from 9.7–11.8 kb" in its nucleic-acid section; ViralZone gives "Monopartite, linear, ssRNA(+) genome of 11-12 kb" ([ICTV Togaviridae](https://ictv.global/report/chapter/togaviridae/togaviridae); [ViralZone Alphavirus](https://viralzone.expasy.org/625)). ⚠️ No source retrieved in this session gave an **EEEV-specific** genome length in nucleotides; the NCBI RefSeq record was blocked by a bot check. Record that field as not retrieved.

**Transmission cycle.** CDC's surveillance and control guidelines state EEEV "is maintained in the environment mainly by cycling between birds and mosquitoes inhabiting freshwater hardwood swamps," with the principal enzootic vector being "the ornithophilic mosquito *Culiseta melanura*" ([CDC EEE Guidelines — Human Disease](https://www.cdc.gov/mosquitoes/guidelines/eastern-equine-encephalitis/human-disease.html)). Because *Cs. melanura* "feeds almost exclusively on birds," it "is not considered to be an important vector of EEE virus to people"; spillover requires **bridge vectors**, which CDC lists by region:

- Northeast/Mid-Atlantic: *Coquillettidia perturbans*, *Aedes canadensis*, *Ae. sollicitans*, *Culex salinarius*
- Southeast: *Cq. perturbans*, *Ae. canadensis*, *Cx. salinarius*, *Cx. erraticus*
- Midwest: *Cq. perturbans*

Field virology supports this hierarchy: Armstrong & Andreadis found *Cs. melanura* "was the predominant source of EEEV, accounting for 83 of 122 virus isolations," and "was the only species to consistently support high virus titers" (*Emerg Infect Dis* 2010;16(12):1869–1874; **PMID 21122215**; DOI 10.3201/eid1612.100640). **Humans and horses are dead-end hosts**: CDC states they "do not develop high enough levels of EEE virus in their blood to infect feeding mosquitoes."

**Non-vector routes.** Solid-organ transplantation is a documented route. Pouch et al. reported three recipients from a single donor developing encephalitis within one week, with laboratory evidence of EEEV in all three recipients and the donor, and no EEEV among donors of the eight transfused blood products; neuroinvasive EEEV "contributed to the death of 1 organ recipient and likely contributed to death in another" (*Clin Infect Dis* 2019;69(3):450–458; **PMID 30371754**; PMC6488434; DOI 10.1093/cid/ciy923). CDC adds that EEEV "likely can be transmitted through blood transfusions," though this is undocumented. In ratites, **fecal–oral** transmission is described, and in captive pheasants bird-to-bird spread occurs "through pecking and cannibalism after EEE has been introduced by mosquitoes" ([USGS Field Manual of Wildlife Diseases, ch. 20](https://webarchive.library.unt.edu/web/20080916060132/http://www.nwhc.usgs.gov/publications/field_manual/chapter_20.pdf)).

**Viral lineages / genetic subdivision of the agent.** The EEEV complex comprises four lineages. Medina et al. describe "Eastern equine encephalitis virus (EEEV; complex lineage I)" in North America versus "lineages II, III, and IV, also known as Madariaga virus (MADV), which are prevalent in Central and South America" (*Am J Trop Med Hyg* 2025;113(4):879–882; **PMID 40774241**; DOI 10.4269/ajtmh.24-0693). ICTV records that MADV "was assigned to the species Madariaga virus" on the basis of "major differences in vector usage and human virulence for most strains." This distinction matters clinically: the 2026 *Viruses* review gives mortality of ~45% for EEEV in the USA versus ~8.7% for MADV (Umar et al., *Viruses* 2026;18(7):692; **PMID 42515544**; DOI 10.3390/v18070692 — table read verbatim).

### Risk factors

**Genetic (host).** ⚠️ **No validated human genetic susceptibility locus for EEE was identified in this session.** The only candidate with mechanistic support is a *VLDLR* coding variant:

- Cao et al. report that "the mutation W132G of VLDLR impairs the binding of LA3, drives the switch of the binding modes, and significantly enhances the attachment of EEEV to the cell," and that "the W132G variant of VLDLR could be identified in human genome and SNP sequences" (*Nat Commun* 2024;15:6866; DOI 10.1038/s41467-024-51293-x; structure [PDB 8YS4](https://rcsb.org/structure/8ys4)). Kordowitzki's review states W132G "significantly enhanced the VLDLR-mediated cell attachment of EEEV," especially for strains PE6 and PE6-K206E VLPs, and that its effect on human susceptibility **is unknown** (*Int J Mol Sci* 2024;25(24):13318; **PMID 39769082**; DOI 10.3390/ijms252413318).
- ⚠️ I did **not** retrieve a gnomAD/dbSNP frequency for W132G, a GWAS Catalog entry for EEE, or any ClinVar/ClinGen assertion for EEE. Record these as not retrieved. For comparison only (different disease), host-genetic work on arboviral encephalitis is best developed for West Nile virus, where OAS1 SNP rs10774671 was identified "as a host genetic risk factor for initial infection with WNV in humans" ([Lim et al., PLoS Pathog 2009, PMC2642680](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC2642680/)), with CCR5Δ32 associations largely failing to replicate for severe disease.

**Environmental, demographic and exposure-related (well supported):**

- **Age — bimodal.** CDC: "Persons aged >50 and <15 years seem to be at greatest risk for developing severe disease when infected with EEE virus" (note: CDC's own page prints the inequality symbols in this possibly transposed form; the intended meaning is older than 50 and younger than 15). Lindsey et al. found "Incidence was highest among males and among persons aged < 5 and > 60 years" (*Am J Trop Med Hyg* 2018;98(5):1472–1477; **PMID 29557336**; PMC5953388; DOI 10.4269/ajtmh.17-0927).
- **Male sex.** 26/34 (76%) male in the 2019 outbreak (MMWR 2020); 10/17 (59%) male in the Boston series; incidence highest among males nationally (PMID 29557336).
- **Residence or activity near freshwater hardwood swamps.** CDC: "Cases are rare but are reported in states with freshwater hardwood swamps."
- **Outdoor occupation and recreation** in endemic areas (CDC; and per the 2025 *JAMA Insights* abstract summary, "Exposure risk is highest for people in endemic forested areas near swamps or marshes and for those with outdoor jobs or hobbies").
- **Season.** CDC: ">80% of reported human cases having an illness onset during July through September."
- **Immunocompromise.** CDC notes the incubation period "can be several weeks in patients who are immunocompromised" and that RT-PCR "might be appropriate for patients who are immunocompromised." In the Langsjoen autopsy series, three of six fatal patients were immunosuppressed (rituximab for follicular lymphoma; large granular lymphocytic leukemia; trastuzumab/docetaxel/capecitabine) (PMID 37339758). In the Boston series the single in-hospital death was the rituximab-treated patient, who was also the only patient with a normal initial MRI (PMID 33172962).
- **Organ transplantation** (PMID 30371754).
- **Weather/climate as ecological risk amplifiers.** The Connecticut 2019 experience: temperatures "2.4°F above average through the summer and 2.6°F warmer during the winter," "11 inches more precipitation than normal," and "21,880 Cs. melanura mosquitoes were collected in Connecticut during 2019, which is 2.4 times the annual average during 2001–2018" (Brown et al., *Emerg Infect Dis* 2021;27(8); CME release July 2021 — page range 2042–2051 and DOI 10.3201/eid2708.203730 were reported from a page summary rather than verbatim text, so treat those two details as unconfirmed). In horses, annual precipitation was associated with more cases across 104 animals (*J Vet Intern Med* 2026; **PMID 42132354**).

### Protective factors

- **Genetic protective variants: none identified.** No protective allele for EEE was retrieved. (Mechanistically, the receptor work implies that loss of VLDLR/ApoER2 engagement would reduce entry, but Clark et al.'s own control experiment cuts against a simple protective model: "infection by SINV, eastern equine encephalitis virus (EEEV), Venezuelan equine encephalitis (VEEV), western equine encephalitis (WEEV) or CHIKV RVPs was not decreased in VLDLR-knockout HEK 293T cells compared with wild-type cells" — *Nature* 2022;602(7897); DOI 10.1038/s41586-021-04326-0, retrieved as a search extract, not from the article.)
- **Environmental/behavioural protection (the only evidence-based prevention).** CDC: use of EPA-registered repellents, long sleeves and trousers, treating "clothing and gear with 0.5% permethrin," and indoor/outdoor mosquito control. Avoiding dusk-to-dawn outdoor exposure during high-risk periods is the standard state-level recommendation; Massachusetts DPH advises residents in high-risk areas to "reschedule their evening outdoor events to avoid peak mosquito biting hours from dusk to dawn" ([mass.gov press release](https://www.mass.gov/news/state-health-officials-raise-risk-from-eee-to-high-in-six-communities)).
- **Prior immunity.** Seroprevalence is very low even in endemic counties, so population immunity is not a meaningful protective factor: a blood-donor serosurvey in endemic US counties (2019–2020) detected EEEV infection in only one county, with estimated seroprevalence **1.62%** (*Emerg Infect Dis* 2025;31(5); **PMID 40305306**; PMC12044248).
- ⚠️ **No dietary, nutritional or lifestyle protective factor** specific to EEE was retrieved. CTD, Cochrane and nutrition databases were not productive for this disease.

### Gene–environment interactions

⚠️ **No empirical gene–environment interaction study for EEE was retrieved.** Two hypothesised interactions appear in the literature retrieved, both unvalidated in humans:

1. **Host-receptor genotype × exposure.** The *VLDLR* W132G variant enhances EEEV cell attachment in vitro (Cao et al. 2024) and is present in human sequence databases, but Kordowitzki states its clinical effect "is unknown."
2. **Host age/metabolic state × infection.** Kordowitzki's review argues that age-related changes in metabolism, immunosenescence and "inflammaging," including the senescence-associated secretory phenotype, modulate severity, and that "Juvenile animals appear to be particularly vulnerable to severe disease," with children "often the most severely impacted humans" (PMID 39769082). The review also states that "EEEV-induced encephalitis is associated with significant changes in the expression of genes related to the activation of inflammation," which may be age-dependent — ⚠️ but the review names no genes and gives no primary citation for that sentence, so it should be recorded as a hypothesis, not a finding.

---

## 3. Phenotypes

Frequencies below are given with their source cohort, because the three largest series differ systematically in age structure and referral pattern. **Severity/progression descriptors apply to neuroinvasive disease.**

### Prodromal / systemic phase (HPO terms verified via OLS4)

| Phenotype | HPO term | Frequency / detail | Source |
|---|---|---|---|
| Fever | **HP:0001945** | 100% (15/15 children; 17/17 Boston adults+children). "Fever was reported for all patients on or near day 1 of hospitalization." | PMID 23343480; PMID 33172962 |
| Chills | **HP:0025143** | Listed as a characteristic systemic feature | CDC Guidelines |
| Malaise | **HP:0033834** | 15/30 (50%) — *as a vaccine adverse event*, not disease; as a disease feature CDC lists it qualitatively | CDC Guidelines; PMID 35568049 |
| Myalgia | **HP:0003326** | Characteristic ("fever, chills, malaise, arthralgia, and myalgia") | CDC Guidelines |
| Arthralgia | **HP:0002829** | Characteristic | CDC Guidelines |
| Headache | **HP:0002315** | 71% (12/17 Boston); reported in all children with meningoencephalitis signs | PMID 33172962; PMID 23343480 |
| Nausea / Vomiting | **HP:0002018** / **HP:0002013** | Part of the meningoencephalitis cluster observed in all 15 children | PMID 23343480 |

**Phenotype type:** symptoms. **Onset:** acute, 4–10 days post-exposure. **Progression:** either self-limited ("Most people recover completely in 1 to 2 weeks unless central nervous system involvement is present" — CDC) or progressive into the neuroinvasive phase.

### Neuroinvasive phase — clinical signs

| Phenotype | HPO term | Frequency | Source |
|---|---|---|---|
| Encephalopathy / altered mentation | **HP:0001298** | 88% (15/17) | PMID 33172962 |
| Confusion | **HP:0001289** | Listed as a core neuroinvasive sign | CDC Clinical Signs |
| Seizure | **HP:0001250** | 41% at presentation overall (Boston), but **100% of children vs 29% of adults**; >70% (10/15) in the paediatric series; 4/4 in a 2024 series | PMID 33172962; PMID 23343480; PMID 39969305 |
| Status epilepticus | **HP:0002133** | 1/14 subclinical status (paediatric EEG); reported in fatal New England cases | PMID 23343480 |
| Coma | **HP:0001259** | 87% (13/15 children) "became stuporous or comatose during the first 3 days of hospitalization (median 2 days)" | PMID 23343480 |
| Lethargy | **HP:0001254** | Qualitative | CDC |
| Nuchal rigidity / meningismus | **HP:0031179** | **Uncommon**: 18% in Boston series — "Classic signs suggestive of meningitis, including neck stiffness and photophobia, were less common" | PMID 33172962 |
| Photophobia | **HP:0000613** | ~18% (with neck stiffness) | PMID 33172962 |
| Focal neurological deficit | ⚠️ *no good HPO match returned* (use **HP:0000707** "Abnormality of the nervous system" as parent, or the specific deficit terms below) | Listed by CDC among core neuroinvasive signs | CDC |
| Cranial nerve paralysis | **HP:0006824** | Listed among severe sequelae | CDC Clinical Signs |
| Paralysis | **HP:0003470** | Among sequelae; 69% of survivors of the 1938/1955/1956 outbreaks "had paralysis or cognitive impairment" | PMID 33172962 (citing historical series) |
| Hemiparesis | **HP:0001269** | Not separately quantified in retrieved series | — |
| Spasticity | **HP:0001257** | Described at follow-up ("increased extremity tone, spasticity") | PMID 33172962 |
| Respiratory failure | **HP:0002878** | Mechanical ventilation in 60% of a 5-patient single-centre series (conference abstract) | [AAN 2025 abstract](https://index.mirasmart.com/AAN2025/PDFfiles/AAN2025-005778.html) |

### Cognitive / behavioural sequelae

| Phenotype | HPO term | Frequency | Source |
|---|---|---|---|
| Cognitive impairment | **HP:0100543** | Dominant long-term finding; 11/12 followed survivors had ongoing disability | PMID 33172962 |
| Memory impairment | **HP:0002354** | Described at follow-up | PMID 33172962 |
| Aphasia | **HP:0002381** | "Language difficulty in 33% (4), from decreased spontaneous speech to global aphasia" | PMID 33172962 |
| Intellectual disability | **HP:0001249** | CDC lists sequelae ranging "from mild brain dysfunction to severe intellectual impairment" | CDC Clinical Signs |
| Personality changes | **HP:0000751** | CDC lists "personality disorders" among sequelae | CDC Clinical Signs |
| Irritability | **HP:0000737** | Qualitative, paediatric | — (low-confidence; not separately quantified in retrieved sources) |

### Laboratory abnormalities

| Phenotype | HPO term | Frequency | Source |
|---|---|---|---|
| CSF pleocytosis | **HP:0012229** | **100%** of children; median CSF WBC 369 cells/mm³ (IQR 185–831) in Boston series, 82% <1,000; 97% in a 1988–94 cohort of 36 | PMID 23343480; PMID 33172962; PMID 42515544 |
| — *neutrophil predominance* (early) | (use HP:0012229 + **HP:0011897** "Increased total neutrophil count"; ⚠️ no plain "Neutrophilia" HPO term exists — OLS4 returned only HP:0410257/HP:0410258 context-qualified terms) | "CSF samples from all patients had neutrophilic pleocytosis" (children); 11/14 (79%), mean 60.6% of WBCs (Boston). CDC: "initial neutrophil-predominant then lymphocyte-predominant pleocytosis" | PMID 23343480; PMID 33172962; CDC |
| Increased CSF protein concentration | **HP:0002922** | 86% (12/14 children); median 100 mg/dL (IQR 75–145) | PMID 23343480; PMID 33172962 |
| Normal CSF glucose | (no HPO term needed) | CDC: "glucose levels are normal"; median 65 mg/dL | CDC; PMID 33172962 |
| Increased total leukocyte count | **HP:0001974** | 93% (13/14 children); median 13,000 (Boston); 97% in 1988–94 cohort | PMID 23343480; PMID 33172962; PMID 42515544 |
| Peripheral neutrophilia | **HP:0011897** | 57% (8/14 children) | PMID 23343480 |
| Hyponatremia | **HP:0002902** | **60%** in the 1988–94 cohort of 36; a described feature of fatal cases | PMID 42515544; [Neurol Clin Pract 2021 case series](https://www.pubmed.gov/34840888/) (⚠️ retrieved only as a search extract) |

### Imaging / electrophysiology phenotypes

| Phenotype | HPO term | Frequency | Source |
|---|---|---|---|
| Abnormal basal ganglia morphology | **HP:0002134** | **71%** on MRI, 56% on CT (36 patients, 1988–94); 9/17 Boston | **PMID 9197215**; PMID 33172962 |
| Abnormal thalamus morphology | **HP:0010663** | **71%** on MRI, 25% on CT; 7/17 Boston | PMID 9197215; PMID 33172962 |
| Abnormal brainstem MRI signal intensity | **HP:0012747** | **43%** on MRI, 9% on CT; 7/17 Boston extended to midbrain and pons | PMID 9197215; PMID 33172962 |
| Abnormal cerebral white matter morphology | **HP:0002500** | Periventricular white-matter change — "less common" | PMID 9197215 |
| Cerebral edema | **HP:0002181** | Diffuse cerebral oedema in **6/6** autopsies; Barnett et al. cited for severe cerebral swelling in 60% of adults | PMID 37339758; PMID 23343480 |
| EEG abnormality | **HP:0002353** | 59% abnormal (Boston), electrographic seizures 41%; generalized slowing in 13/14 children. **No correlation with outcome** in the paediatric series | PMID 33172962; PMID 23343480 |

Mechanistically important negative: meningeal enhancement was seen in only 1/17 (Boston) and is "less common" (PMID 9197215) — consistent with a parenchymal rather than primarily meningeal disease.

### Phenotype characteristics (cross-cutting)

- **Age of onset:** any age — bimodal peaks in childhood (<15) and older adulthood (>50/≥60). Youngest cases retrieved: a 4-month-old (1938, fatal; PMID 37339758) and an 8-month-old (Boston; PMID 33172962). Oldest: 78 years (2019 outbreak; MMWR 2020). Median age differs sharply by cohort: **5.3 years** (paediatric series, by design), **52 years** (national 2003–2016), **63 years** (Boston 2005–2019), **64 years** (2019 outbreak).
- **Severity:** variable but skewed severe once neuroinvasive — 98% of US cases 2003–2016 were hospitalised (PMID 29557336).
- **Progression:** **rapid and monophasic**. CDC: death "usually occurs 2 to 10 days after onset of symptoms but can occur much later." MMWR 2020: deaths "occurred a median of 12 days after illness onset (range = 4–38 days)." Horses: "Many horses progress to recumbency within 12–18 hours of onset of neurologic abnormalities" (Merck).
- **Age-dependent phenotypic pattern:** CDC states that in infants "neurologic disease often occurs soon after onset," whereas in "older children and adults, encephalitis may occur after several days of systemic illness." The Boston series found children had cortical involvement in 100% vs 29% of adults, 100% vs 29% seizures, and were the only group requiring long-term antiepileptics (2/3 children, 0 adults).

### Quality-of-life impact

⚠️ **No EEE-specific EQ-5D, SF-36 or PROMIS data were retrieved.** The best EEE-specific functional data are modified Rankin Scale (mRS) scores: mean mRS **3.8 on admission → 3.6 at discharge → median 3 (IQR 0–6)** at a median 138 days (range 14–1,586); 11/12 followed survivors had ongoing disability; **8 (67%) regained participation in activities of daily living**; only one patient (admission mRS 1) had no disability at follow-up; disposition was 12 to acute rehabilitation, 3 home without services, 1 to hospice (PMID 33172962). CDC adds that "Many patients with severe sequelae require long-term care and die within a few years."

For context only (**not EEE-specific**, use with caution): in a population-based English encephalitis cohort, "Patients scored consistently worse than the general population in all domains of the SF-36 and SF-10," and "Less than half of those who had made a 'good' recovery on the [Glasgow Outcome] score reported a HRQoL equivalent to the general population" ([PLoS ONE 2014, PMC4114751](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4114751/)). The French ENCEIF infectious-encephalitis cohort found 95/287 (33%) fully recovered at 6 months and 124/253 (49%) at 12 months ([Santé publique France / ENCEIF](https://www.santepubliquefrance.fr/en/node/35766)).

---

## 4. Genetic/Molecular Information

**This section is reframed, because EEE has no human causal gene.**

### 4a. Causal genes — human: NONE

There is no causal gene, no pathogenic variant set, no ACMG/AMP variant classification, no allele-frequency question, no somatic-vs-germline distinction, no modifier gene, and no chromosomal abnormality associated with EEE. ⚠️ ClinVar, ClinGen, HGMD, DECIPHER, ECARUCA and COSMIC are **not applicable** to this entry. OMIM has no entry.

### 4b. Host genes mediating susceptibility (the nearest analogue)

- **VLDLR** — very-low-density lipoprotein receptor. Kordowitzki: VLDLR is "the receptor of EEEV," and "the spikes of the E1-E2 heterodimers are responsible for the binding to the receptor" (PMID 39769082). Structural basis: VLDLR binds EEEV "at three different sites A, B and C through its membrane-distal LDLR class A (LA) repeats" (Cao et al., *Nat Commun* 2024;15:6866; DOI 10.1038/s41467-024-51293-x; PDB 8YS4). A second 2024 structure found EEEV and Semliki Forest virus "interact with the same cellular receptor through divergent binding modes," with EEEV E2 residues **K156 and R157** making "the most prominent contacts with VLDLR" at 3.5 Å (Yang et al., *Nat Commun* 2024;15:6548; DOI 10.1038/s41467-024-50887-9).
- **ApoER2** (apolipoprotein E receptor 2; standard gene symbol *LRP8* — ⚠️ not verified against HGNC in this session). Kordowitzki: "ApoER2 was also identified as a receptor of EEEV."
- **Candidate host variant:** *VLDLR* **W132G** — see §2. Clinical significance unknown. ⚠️ No gnomAD/dbSNP frequency retrieved.
- ⚠️ **HGNC IDs for VLDLR and LRP8 were not retrieved** in this session and should not be entered from memory.

### 4c. The viral genome (the actual "molecular" layer of this disease)

From ICTV's *Togaviridae* chapter (verbatim):
- Organisation: "5ʹ-cap (viral type 0 7meGpppA) and non-coding region followed by genes for the non-structural and structural proteins, a 3ʹ-non-coding region and a poly(A) tail."
- Non-structural ORF gene order: "5ʹ – nsP1 (methyltransferase and guanyltransferase) – nsP2 (helicase and protease) – nsP3 (phosphoprotein, (ADP-ribosyl) hydrolase …) – nsP4 (RNA dependent RNA polymerase, terminal adenylyltransferase) – 3ʹ."
- Structural ORF gene order: "capsid, E3, E2, 6K/TF, and E1."
- "The genome of alphaviruses encodes 10 different proteins."
- "There is a stop codon present between the nsP3 and nsP4 genes in the majority of alphaviruses" — ViralZone: "RdRp is expressed by suppression of termination at the end of 10% of nsP polyproteins."
- A truncated structural product, TF, arises "by ribosomal frameshifting in the 6K region," present "in sub-stoichiometric amounts."
- Virion: "Virions are spherical, enveloped particles about 70 nm in diameter"; "Both the nucleocapsid core and the trimeric glycoprotein spikes are arranged with T=4 icosahedral symmetry"; 240 capsid monomers; "The envelope contains 80 spikes, each spike are trimer of E1/E2 proteins" (ViralZone).

**Functional consequence framing:** this is a **gain-of-function-by-acquisition** situation rather than loss/gain of function in a host protein — the pathogenic "variants" of interest are viral, in E2. Alcorn et al. report that "Three positively charged binding sites on the eastern equine encephalitis virus E2 glycoprotein coordinate heparan sulfate- and protein receptor-dependent infection," with the basic clusters overlapping the protein-receptor (VLDLR/ApoER2/LDLR) sites (*Nat Commun* 2025;16:7227; **PMID 40764487**; DOI 10.1038/s41467-025-62513-3). The 2026 *Viruses* review additionally describes an E2 ectodomain "Lys-triad" (Lys71, Lys74, Lys77) linked to heparan-sulfate binding and lack of lymphotropism — ⚠️ this detail came from a model-extracted summary of the page rather than verbatim text, so flag it as unverified.

**Comparative lineage genetics:** Medina et al. found EEEV (lineage I) "Exhibits More Charged Amino Acids in Its Envelope Proteins, Compared to Madariaga Virus," with EEEV carrying more histidine residues and MADV carrying four positively charged substitutions in E3, E2 and E1 (PMID 40774241).

### 4d. Intra-host viral diversity and compartmentalisation (human tissue evidence)

Langsjoen et al. sequenced EEEV from human brain (FFPE, 2004–2020, plus 1938 slide scrapings) and found within-patient variation that was "tightly compartmentalized, mostly nonsynonymous iSNVs," concluding that CNS viral populations differ from those in circulation, which "suggests compartmentalized replication and/or a bottleneck at the blood–brain barrier" (*Am J Trop Med Hyg* 2023;109(2):387–396; **PMID 37339758**; PMC10397450; DOI 10.4269/ajtmh.23-0047).

### 4e. Epigenetics and chromosomal abnormalities

⚠️ **No data.** ENCODE, Roadmap Epigenomics, MethBase and DiseaseMeth were not productive for EEE, and no EEE methylation/histone-modification study was retrieved. Not applicable for chromosomal abnormalities.

---

## 5. Environmental Information

**Infectious agents (the primary environmental factor):**
- **Eastern equine encephalitis virus** — NCBITaxon:11021; genus *Alphavirus*, family *Togaviridae*. Synonyms in NCBI Taxonomy: "Eastern equine encephalomyelitis virus," "eastern equine encephalomyelitis EEE," "eastern equine encephalomyelitis virus EEEV."
- **Vector species:** *Culiseta melanura* (enzootic); *Coquillettidia perturbans*, *Aedes canadensis*, *Ae. sollicitans*, *Culex salinarius*, *Cx. erraticus* (bridge) — CDC Guidelines. *Culex erraticus* host-feeding has been shown to shift with forest proximity (*J Med Entomol* 2026;63(4); **PMID 42554736**: blood meals "mostly mammals (73.1%) and birds (21.2%)").
- **Reservoir hosts:** passerine birds. The northern cardinal is described as "the primary target for *C. melanura* feeding" (Merck Vet Manual); red-winged blackbirds were identified as an early-season bloodmeal source in central New York, where 16/577 blood-fed *Cs. melanura* were EEEV-positive in 2018 and 6/606 in 2022 (*J Med Entomol* 2026;63(1); **PMID 41144318**).

**Environmental factors:**
- **Habitat:** freshwater hardwood swamps; wetland land cover. A Bayesian spatiotemporal analysis in Georgia (2001–2025) found "EEEV transmission associated with wetland cover and precipitation," in contrast to WNV's association with urban land cover (medRxiv preprint, DOI 10.64898/2026.07.29.26359272 — ⚠️ preprint, no PMID).
- **Climate/weather:** warm winters, warm summers and excess precipitation preceded the 2019 Connecticut amplification (Brown et al., EID 2021); precipitation correlated with equine case counts (PMID 42132354). Transmission-dynamics modelling identifies "Mosquito biting rate" as the main driver and adult bird mortality as underlying the cyclic pattern (bioRxiv, DOI 10.1101/2025.01.13.632694 — ⚠️ preprint).
- **Geographic/temporal shift:** "EEE outbreaks in the northeastern United States have become more frequent and have spread northward since the 1930s, with a record surge in 2019. The causes are unknown" (MMWR 2026;75(16):211–213).
- ⚠️ **No toxin, radiation, pollution or occupational-chemical exposure** has been linked to EEE. CTD/TOXNET/EPA are not applicable here except insofar as they cover the *insecticides used in control* (see §13).

**Lifestyle factors:** the only established ones are behavioural exposure factors — outdoor work/recreation in endemic areas, dusk-to-dawn outdoor activity, and absence of repellent/barrier use. ⚠️ **No evidence was retrieved linking smoking, alcohol, diet or exercise to EEE risk or severity.**

---

## 6. Mechanism / Pathophysiology

### 6a. Ordered causal chain

**Steps 1–5: inoculation to systemic amplification**

1. An infected bridge-vector mosquito (e.g. *Coquillettidia perturbans*) takes a blood meal and deposits EEEV into human dermis and subcutis (UBERON:0002097 skin of body), **which leads to** local infection of permissive cells at the bite site. *[Demonstrated for alphaviruses generally; CDC states human infection "occurs as a result of bites from infected mosquitoes" — the cell-by-cell events at the human bite site were not retrieved from an EEEV-specific primary source in this session and should be marked **inferred**.]*
2. Virion attachment **results in** engagement of host entry receptors. Two mechanisms act together: (i) low-affinity capture by cell-surface heparan sulfate via three basic patches on E2, and (ii) specific binding of the E1–E2 spike to the LDLR class A repeats of **VLDLR** and **ApoER2** (Alcorn et al. PMID 40764487; Cao et al. *Nat Commun* 15:6866; Yang et al. *Nat Commun* 15:6548). GO: **GO:0046718** symbiont entry into host cell (⚠️ note: OLS4 returns this term for the query "viral entry into host cell" — the label has been renamed; there is no separate current GO term with the old label).
3. Receptor engagement **leads to** clathrin-dependent, receptor-mediated endocytosis (**GO:0072583**, **GO:0006898**) — "The EEEV invades host cells upon receptor-mediated endocytosis" (PMID 39769082) — and endosomal acidification **results in** E1-mediated membrane fusion (**GO:0061025**) and nucleocapsid release into cytosol (ViralZone).
4. Genome release **leads to** cap-dependent translation of the nsP1234 polyprotein (**GO:0002191**), nsP2-mediated processing, and assembly of replication complexes. ViralZone describes replication "in cytoplasmic viral factories at the surface of endosomes"; ICTV describes "spherules" that "are initially formed at the plasma membrane of infected vertebrate cells." Negative-strand synthesis and 26S subgenomic mRNA production **result in** structural-protein expression, capsid assembly and budding at the plasma membrane (**GO:0019079** viral genome replication).
5. Local replication **leads to** viraemia. CDC/Kordowitzki: subclinically infected people "usually become viremic," and the systemic phase presents as "fever, chills, malaise, arthralgia, and myalgia." *Branch point:* in **>95%** of infections the host controls replication here and the chain terminates (asymptomatic or self-limited febrile illness resolving "in 1 to 2 weeks"); in **<5%** the chain continues to step 6 (CDC).

**Step 6: the myeloid-restriction branch — why most hosts stop and some do not**

6. In myeloid cells, EEEV translation is restricted rather than permitted. Trobaugh et al. reported that "RNA viruses can hijack vertebrate microRNAs to suppress innate immunity" (*Nature* 2014; DOI 10.1038/NATURE12869), and a follow-up established that "Cooperativity between the 3′ untranslated region microRNA binding sites is critical for the virulence of eastern equine encephalitis virus" (*PLoS Pathog* 2019; [PMC6936876](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6936876/)). ⚠️ **I retrieved the titles and journal/DOI of these two papers but was unable to retrieve their abstracts or full text in this session.** The mechanism as titled is that host **miR-142-3p** binding sites in the EEEV 3′ UTR suppress replication in myeloid cells (CL:0000763 myeloid cell; CL:0000235 macrophage; CL:0000451 dendritic cell), **which leads to** blunted type I interferon induction (**GO:0032606**; **GO:0032480** negative regulation of type I interferon production) and so to unchecked peripheral and CNS replication. **Mark the downstream interferon step as inferred** pending a verbatim read of those abstracts. This branch is the leading explanation for EEEV's unusual combination of low lymphotropism and high neurovirulence, and connects to the E2 "Lys-triad"/heparan-sulfate findings (⚠️ unverified summary, §4c).

**Steps 7–9: neuroinvasion**

7. Sustained viraemia **leads to** virus reaching the cerebral microvasculature (CL:0002139 endothelial cell of vascular tree) and crossing or breaching the blood–brain barrier (UBERON:0000120 blood brain barrier; ⚠️ OLS4 returns no GO term for this). Direct human evidence of a barrier step is indirect but strong: Langsjoen et al.'s compartmentalisation finding "suggests compartmentalized replication and/or a bottleneck at the blood–brain barrier" (PMID 37339758).
8. A human neurovascular-unit organ-on-a-chip model shows that EEEV infection **causes** "time-dependent barrier disruption and inflammation that tracks viral load," and that brain-side infection "produces a stronger inflammatory response than vascular infection" (*Viruses* 2026;18(5):548; **PMID 42198751** — abstract-level retrieval). ⚠️ Specific cytokines/chemokines measured in that model were **not retrievable** (page timed out); record as a gap.
9. CNS entry **results in** productive infection of **neurons**. Two independent lines of human tissue evidence: (a) in the paediatric autopsies, "EEEV antigen was found mainly in neurons, in clusters in gray matter, and corresponded to the MRI lesion sites" (PMID 23343480); (b) RNAscope in situ hybridisation showed staining "present in cell bodies and processes, morphologically consistent with neurons," quantified at 0.03%–7.9% of tissue, with "The thalamus and frontal lobe samples had the highest percentage of tissue stained for all patients except Patient C," interpreted as "a potential within-brain tropism for thalamus and frontal lobe" (PMID 37339758). CL:0000540 neuron.

**Steps 10–13: tissue injury and clinical manifestation**

10. Neuronal infection **leads to** neuronal necrosis and death (⚠️ no exact GO term "neuron death" — nearest is **GO:0051402** neuron apoptotic process), plus recruitment of innate immune cells. Autopsy evidence across six fatal cases: "perivascular and parenchymal inflammatory infiltrates, necrosis, and microglial activation in all cases" (PMID 37339758), with microglial activation/nodules in 6/6 and inflammatory infiltrates in 6/6. CL:0000129 microglial cell; CL:0000775 neutrophil; CL:0000576 monocyte. GO:0006954 inflammatory response.
11. Inflammation **results in** the characteristic early **neutrophil-predominant CSF pleocytosis** — described by Wilcox et al. as a "robust early neutrophilic innate immune response to EEEV," later shifting to a lymphocyte-predominant adaptive response, which they contrast with the lymphocytic CSF of herpesvirus and enterovirus encephalitis (PMID 33172962). ⚠️ These authors base the mechanism on preclinical and pathological studies and **report no cytokine or chemokine measurements**; no EEE cytokine panel was retrieved in this session.
12. Vascular injury **leads to** small-vessel thrombosis, fibrinoid necrosis, vasculitis and microinfarction in a subset. Across the six autopsies: thrombosis 2/6, fibrinoid necrosis 2/6, vasculitis 1/6, microinfarcts 1/6 (PMID 37339758). The 2026 review adds "perivascular cuffing, small-vessel thrombosis," neuronophagia and glial nodules (⚠️ page-summary, unverified).
13. Parenchymal necrosis plus cytotoxic/vasogenic oedema **results in** diffuse cerebral oedema (6/6 autopsies), **which leads to** raised intracranial pressure, herniation (4/6) and Duret haemorrhage (3/6), hypoxic–ischaemic injury (3/6), and clinically to seizures, obtundation, coma and death (PMID 37339758). The MRI/CT correlate is bilateral basal ganglia, thalamic, mesial temporal, cortical and midbrain/pontine T2-FLAIR hyperintensity (PMID 9197215; PMID 33172962).

**Branch: host-factor modifiers of the chain.** Two host branches modulate steps 6–13 — (i) **immunosuppression**, which in the Boston series produced the only normal presenting MRI and the only in-hospital death (rituximab, CD19+ count 0), and which prolongs incubation "to several weeks" (CDC); and (ii) **age**, which Wilcox et al. attribute to "age-dependent CNS immune changes" explaining the bimodal age distribution, and Kordowitzki attributes to immunosenescence/inflammaging and metabolic state (PMID 39769082). Kordowitzki also proposes an **NLRP3 inflammasome** branch — priming through NF-κB, assembly, and release of "interleukin-1β (IL-1β) and interleukin-18" with pyroptosis, triggered by released mitochondrial DNA and reactive oxygen species — ⚠️ but this section of the review is **general virology, not EEEV-specific data**, and must be marked as hypothesised.

### 6b. Checklist coverage

- **Molecular pathways:** clathrin-mediated endocytic entry; endosomal fusion; alphaviral replicase (nsP1 capping; nsP2 helicase/protease; nsP3 ADP-ribosylhydrolase; nsP4 RdRp); 26S subgenomic transcription; host miRNA-mediated translational restriction; type I IFN induction/suppression; NF-κB→NLRP3 (hypothesised). ⚠️ No KEGG/Reactome/WikiPathways pathway ID for EEEV was retrieved.
- **Cellular processes:** receptor-mediated endocytosis, membrane fusion, viral genome replication, neuronal death, microglial activation, inflammation, pyroptosis (hypothesised).
- **Protein dysfunction:** not host-protein misfolding. The relevant protein-level events are (i) viral E2/E1 spike engagement of host LDLR-family receptors, and (ii) nsP2-mediated host transcriptional/translational interference — ⚠️ the latter is a general alphavirus property; no EEEV-specific nsP2 host-shutoff dataset was retrieved.
- **Metabolic changes:** ⚠️ no EEE metabolomic or metabolic-flux data retrieved. Kordowitzki's review argues host metabolism and aging modify susceptibility but presents no primary metabolic data.
- **Immune system involvement:** early neutrophilic CSF response → lymphocytic shift; microglial activation; blunted myeloid interferon response (inferred); EEEV IgM becomes measurable 3–8 days after infection (Brown et al., EID 2021). Not autoimmune; not an immunodeficiency state, though immunodeficiency is a severity modifier.
- **Tissue damage mechanisms:** direct neuronal necrosis, inflammatory/vasculitic small-vessel injury with thrombosis, oedema with herniation, and secondary hypoxic–ischaemic injury.
- **Biochemical abnormalities:** hyponatremia (60% in one cohort) — mechanism not established in retrieved sources (SIADH vs cerebral salt wasting not resolved); CSF neutrophilia with high protein and normal glucose. No enzyme deficiency, receptor loss-of-function, or channelopathy.
- **Epigenetic changes:** ⚠️ none retrieved.
- **Molecular profiling:** the only omic layer with human EEE data is **viral genomics from brain tissue** (PMID 37339758). ⚠️ **No transcriptomic (GEO/ArrayExpress/GTEx), proteomic (PRIDE/ProteomeXchange), metabolomic (MetaboLights/Metabolomics Workbench) or lipidomic (LIPID MAPS) EEE dataset was retrieved in this session.** Record as genuine gaps.
- **Advanced technologies:** ⚠️ **No single-cell, spatial-transcriptomic, multi-omic or CRISPR/RNAi functional-genomics screen specific to EEEV was retrieved.** The nearest in-vitro system retrieved is the human neurovascular-unit organ-on-a-chip (PMID 42198751). *(Note: alphavirus receptor discovery generally has come from genome-wide screens, but I did not retrieve such a screen for EEEV and will not assert one.)*

### 6c. Suggested ontology terms for mechanism

**GO (biological process):** GO:0046718 (symbiont/viral entry into host cell), GO:0072583 (clathrin-dependent endocytosis), GO:0006898 (receptor-mediated endocytosis), GO:0061025 (membrane fusion), GO:0019079 (viral genome replication), GO:0002191 (cap-dependent translational initiation), GO:0006413 (translational initiation), GO:0006417 (regulation of translation), GO:0051607 (defense response to virus), GO:0032606 (type I interferon production), GO:0032480 (negative regulation of type I interferon production), GO:0006954 (inflammatory response), GO:0006915 (apoptotic process), GO:0051402 (neuron apoptotic process).
**CL:** CL:0000540 neuron; CL:0000129 microglial cell; CL:0000127 astrocyte (reactive astrogliosis described in the 2020 Nevada autopsy); CL:0000235 macrophage; CL:0000763 myeloid cell; CL:0000451 dendritic cell; CL:0000576 monocyte; CL:0000775 neutrophil; CL:0002139 endothelial cell of vascular tree.
⚠️ **GO cellular-component terms:** I verified no GO CC term in this session; endosome/plasma-membrane/cytoplasmic-replication-spherule compartments are described in ViralZone/ICTV prose but I did not retrieve their GO CC IDs. Leave blank rather than guess.

---

## 7. Anatomical Structures Affected

### Organ level

- **Primary organ: brain (UBERON:0000955)**, within the **central nervous system (UBERON:0001017)**. Body system: nervous.
- **Secondary involvement:** CDC states "There is minimal involvement of the spinal cord" — spinal cord (UBERON:0002240) is affected only minimally; consistent with this, ISH was negative in spinal-cord sections from two of five patients (PMID 37339758). Systemic/secondary effects include raised ICP with brainstem compression, aspiration risk from dysphagia (**HP:0002015**) and airway compromise, respiratory failure requiring ventilation, and haematologic changes (leukocytosis; myelosuppression during admission in 29% — PMID 33172962). In a goat, "Lesions were confined to the CNS (polioencephalomyelitis and meningitis)" (PMID 42157587).
- **Note:** The 1938 autopsy described "severe edema and congestion of the brain **and cord**, with maximum changes in the brain stem" (PMID 42515544, Table 1 read verbatim) — so cord involvement is documented but not prominent.

### Specific anatomical sites (UBERON, all verified)

| Site | UBERON | Evidence |
|---|---|---|
| Basal ganglion | **UBERON:0002420** | 71% MRI / 56% CT (PMID 9197215); 9/17 (PMID 33172962); autopsy (PMID 23343480) |
| Caudate nucleus | **UBERON:0001873** | CT hypodensities in caudate (PMID 42515544) |
| Putamen | **UBERON:0001874** | CT hypodensities in putamen (PMID 42515544) |
| Globus pallidus | **UBERON:0001875** | "lentiform" involvement (PMID 42515544) |
| Thalamus | **UBERON:0001897** (returned label "dorsal plus ventral thalamus"; ⚠️ a plain "thalamus" term was not returned by OLS4 search) | 71% MRI / 25% CT; highest ISH signal (PMIDs 9197215, 37339758) |
| Cerebral cortex | **UBERON:0000956** | 100% of paediatric cases vs 29% of adults (PMID 33172962); frontal lobe highest ISH (PMID 37339758) |
| Temporal lobe | **UBERON:0001871** | Mesial temporal 7/17 (PMID 33172962) |
| Midbrain | **UBERON:0001891** | 7/17 extended to midbrain/pons (PMID 33172962); CDC cites "cortex, midbrain, and brain stem" |
| Pons | **UBERON:0000988** | As above |
| Brainstem | **UBERON:0002298** | 43% MRI / 9% CT (PMID 9197215); "maximum changes in the brain stem" (1938 autopsy) |
| Substantia nigra | **UBERON:0002038** | "patchy necrosis in the substantia nigra, basal ganglia, basal forebrain, thalamus" (2017 NJ case, PMID 42515544) |
| Meninx / leptomeninx | **UBERON:0002360** / **UBERON:0000391** | Meningeal abnormality on paediatric MRI; but meningeal enhancement in only 1/17 adults |
| Gray matter | **UBERON:0002020** | "EEEV antigen … in clusters in gray matter" (PMID 23343480) |
| Cerebral hemisphere | **UBERON:0001869** | — |
| Cerebrospinal fluid | **UBERON:0001359** | Diagnostic compartment; pleocytosis |
| Blood | **UBERON:0000178** | Viraemia; leukocytosis |
| Blood–brain barrier | **UBERON:0000120** | Inferred bottleneck (PMID 37339758); organ-chip disruption (PMID 42198751) |

Other verified terms likely needed for the systemic/reservoir biology: hippocampal formation **UBERON:0002421**, telencephalon **UBERON:0001893**, diencephalon **UBERON:0001894**, skeletal muscle tissue **UBERON:0001134**, liver **UBERON:0002107**, spleen **UBERON:0002106**, lymph node **UBERON:0000029**, skin of body **UBERON:0002097**. ⚠️ Liver/spleen/lymph-node/muscle involvement in **human** EEE was **not** documented in anything I retrieved — include these terms only if the knowledge base needs them for the inferred early-replication step, and mark them inferred.

### Tissue and cell level

- Tissue types: **nervous tissue** (gray matter predominantly), **vascular/connective tissue** of the cerebral microvasculature (perivascular cuffing, vasculitis, fibrinoid necrosis), and **meningeal** tissue (minor).
- Cell populations: see CL list in §6c. The human-tissue-verified target is the **neuron**; microglia are activated in 6/6 autopsies; reactive astrogliosis is documented in one case; macrophage infiltrates in one case. ⚠️ No human single-cell or multiplex-IHC phenotyping of EEE-infected brain was retrieved — the neuronal attribution in PMID 37339758 is explicitly **morphological**, not marker-based.

### Subcellular level

Replication occurs in cytoplasmic membranous "spherules" at endosomal/plasma-membrane surfaces; assembly in cytoplasm; budding at plasma membrane (ViralZone, ICTV). ⚠️ **GO cellular-component IDs were not retrieved in this session** — do not populate GO CC fields from memory.

### Localization / lateralization

**Bilateral and typically symmetric subcortical involvement** is the hallmark: "T2-FLAIR hyperintensity in the bilateral basal ganglia, thalami, and mesial temporal lobes" (PMID 33172962). Fatal cases in the southern New England series had "involvement of bilateral thalami and brainstem." Asymmetry and unilateral mesial temporal involvement occur and can mimic HSV encephalitis — a 56-year-old Canadian patient's MRI showed left medial temporal involvement and was initially read as HSV (*CMAJ* 2026;198(24):E938–E941; **PMID 42331366**).

---

## 8. Temporal Development

### Onset

- **Age:** any; bimodal (see §3). Not congenital. ⚠️ No vertical/congenital transmission was documented in anything retrieved.
- **Incubation:** CDC — "The incubation period for eastern equine encephalitis ranges from 4 to 10 days" and "can be several weeks in patients who are immunocompromised." Independently corroborated: "Human Eastern equine encephalitis (EEE) disease develops 4–10 days after arboviral transmission" (Brown et al., EID 2021).
- **Onset pattern: acute**, and in the fatal phenotype **hyperacute**. Prodrome (systemic symptoms before presentation/CNS signs) is short: **median 2 days (range 0–8)** in children; **mean 3.4 days (SD 3), range 1–9** in the Boston cohort. In horses, "neurologic clinical signs generally occurring 9–11 days after infection" (Merck).

### Progression and staging

There is no formal staging system. The retrieved literature supports a **four-stage natural history**:

1. **Asymptomatic/subclinical** — the large majority. CDC: "Most persons infected with eastern equine encephalitis virus have no apparent illness"; >95% per the JAMA Patient Page.
2. **Systemic febrile stage** — fever, chills, malaise, arthralgia, myalgia. "Most people recover completely in 1 to 2 weeks unless central nervous system involvement is present" (CDC).
3. **Neuroinvasive stage** — <5% of infections. StatPearls-derived: "Neurologic symptoms usually emerge within the first 5 days and are clinically indistinguishable from other viral encephalitides." 87% of children were stuporous or comatose within 3 days of admission.
4. **Outcome stage** — death (median 12 days from onset, range 4–38; MMWR 2020), or survival with a **static-to-slowly-improving** deficit.

- **Progression rate: rapid.** Death "usually occurs 2 to 10 days after onset of symptoms but can occur much later" (CDC).
- **Course pattern: monophasic and progressive during the acute illness; then stable or slowly improving.** Not relapsing-remitting, not episodic. Post-acute seizures may recur (long-term antiepileptics needed in 2/3 children; PMID 33172962).
- **Duration:** the acute illness is self-limited in days to weeks (median hospital stay 16.0 days in children; 6.6 days for those who died; mean survivor stay 10 days in a 5-patient series). Sequelae are **lifelong**; CDC notes many severely affected patients "require long-term care and die within a few years."

### Patterns

- **Remission:** spontaneous partial neurological recovery is the rule among survivors, and it continues for months. Paediatric follow-up (median 14.5 months, range 3 months–20 years) showed outcomes "improved (40%) or unchanged (60%)," with 3 of 4 patients who had severe deficits at discharge improving. Adult mRS improved only marginally (3.8 → 3.6 → 3). ⚠️ **No treatment-induced remission has been demonstrated** — no therapy has proven efficacy.
- **Critical period / window for intervention:** the evidence points to the **first days of illness**. (a) **Prodrome length is the only validated prognostic variable** in children: favourable-outcome patients had a prodrome "significantly longer than the prodrome for patients with an unfavourable outcome (median 5 vs. 2 days; p = 0.002)," and "The 8 patients for whom the prodrome lasted <2 days had a poor outcome; all 4 deaths occurred in this group," relative risk 6.0 (PMID 23343480). (b) **Time-to-IVIG correlated with worse long-term disability** (r = 0.72, p = 0.02) in the Boston cohort — the authors explicitly caution this is speculative given small size, absence of matched controls, and confounding by age and severity (PMID 33172962). Both findings may reflect severity rather than a true therapeutic window; mark as **associational, not causal**.
- **Seasonal/epidemic periodicity:** onset July–September (>80%); multi-year amplification cycles are described (a Yale clinician quoted a "5–8 year cycle based on its unique ecology"; Vermont's data show 2012–2015 activity, silence 2016–2022, then 2023–2024 resurgence).

---

## 9. Inheritance and Population

### Epidemiology

**Incidence (US, national):** Lindsey et al. — "The national average annual incidence of EEEV neuroinvasive disease was **0.03 cases per million population**" over 2003–2016; "A total of 121 human cases of EEEV disease were reported," "a median of eight cases reported annually"; "633 counties from 33 states reported EEEV activity," of which **88% reported activity only in nonhuman species** (PMID 29557336). That incidence equals **0.003 per 100,000 per year**.

CDC's guidelines give "During 2003–2018, an average of eight EEE disease cases were reported annually in the United States (range = 4–21 cases/year). However, in 2019, 38 cases were reported nationally."

**Prevalence:** not a meaningful measure for an acute infection; **no prevalence estimate exists or should be entered.** The closest analogue is **seroprevalence**: 1.62% in a single endemic county among blood donors, 2019–2020 (PMID 40305306).

**Recent years:**
| Year | Cases | Deaths | Source |
|---|---|---|---|
| 2003–2016 | 121 total; 50 (41%) died; 118 (98%) hospitalised | 50 | PMID 29557336 |
| 2019 | 38 nationally (34 as of 15 Oct 2019; 19 in New England — "the largest EEE outbreak in 50 years") | 12 (35% of 34) | MMWR 2020;69:50–51; Brown et al. EID 2021 |
| 2024 | **19** | not stated in retrieved text | [JAMA Patient Page](https://jamanetwork.com/journals/jama/fullarticle/2837066) (Roberts K. *JAMA* 2025;334(12):1124; DOI 10.1001/jama.2025.11193), citing Staples & Gould *JAMA* 2025;334(6):530–531, DOI 10.1001/jama.2025.9073 |
| 2005–2024 (aggregate) | **193** US patients reported to CDC; **94% neuroinvasive; 41% died** | — | JAMA Patient Page, same source |
| 2025, 2026 | ⚠️ **Not retrieved.** CDC's current-year and historic pages carry the numbers only inside interactive ArboNET dashboards, which could not be read. The 2026 page states "Data are current as of November 17, 2026" and "These data are preliminary and subject to change." Maine reported one 2025 human case (Penobscot County, collection 8/26/2025). | — | [CDC Current Year Data](https://www.cdc.gov/eastern-equine-encephalitis/data-maps/current-year-data.html) |

### Inheritance, penetrance, expressivity, anticipation, mosaicism, founder effects, consanguinity, carrier frequency

**All NOT APPLICABLE.** EEE has no inheritance pattern, no penetrance or expressivity in the Mendelian sense, no anticipation, no germline mosaicism, no founder effect, no consanguinity contribution, and no carrier state or carrier frequency. ⚠️ These fields should be left explicitly null, not filled with multifactorial placeholders. The analogous concept — *what fraction of exposed/infected people manifest disease* — is: **>95% asymptomatic; <5% neuroinvasive** (CDC; JAMA Patient Page). *(Note: one secondary source renders this as "approximately 96% of individuals infected with EEEV remain asymptomatic," and CDC's guidelines elsewhere say "only about 4–5% of human eastern equine encephalitis virus infections result in eastern equine encephalitis" — mutually consistent.)*

### Population demographics

- **Geographic distribution.** CDC: "Most cases occur in eastern or Gulf Coast states"; transmission is concentrated "in and around freshwater hardwood swamps in the Atlantic and Gulf Coast states and the Great Lakes region." Highest-incidence states 2003–2016: **New Hampshire, Massachusetts, Vermont, Maine, Alabama** (PMID 29557336). ⚠️ The per-state incidence *rates* were not given in the abstract retrieved. Outbreak-year distributions differ: 2019 was MA (12), MI (10), CT (4), NJ (3), RI (3), NC (1), TN (1).
- **Geographic distribution of viral lineages/variants.** Lineage I (EEEV proper) = North America and the Caribbean; lineages II–IV (Madariaga virus) = Central and South America (PMID 40774241). MADV lineage III has been detected in Colombian Caribbean wetlands (8/136 mosquito pools, 5.9%; minimum infection rate 2.68/1,000; *Trans R Soc Trop Med Hyg* 2026; **PMID 42671203**) and in the Brazilian Amazon (**PMID 41849539**). Human MADV and VEEV exposure has recently increased in Darién, Panama (medRxiv, DOI 10.64898/2026.04.04.19007310 — ⚠️ preprint).
- **Northward range expansion:** "Since the 1930s, EEE outbreaks in the northeastern United States have become more frequent and have expanded northward, with a record-breaking surge in 2019" (MMWR 2026;75(16):211–213).
- **Sex ratio:** male-predominant. 26:8 (76% male) in 2019; 10:7 (59% male) in Boston; nationally "Incidence was highest among males" (PMID 29557336). Fatal cases were 83% male in 2019.
- **Age distribution:** national 2003–2016 median **52 years (IQR 13–68)**, with **36 (30%) aged <20** and **46 (38%) aged ≥60**; incidence highest at **<5 and >60 years**. In the 2019 outbreak median 64 (range 5–78), 62% aged ≥60.
- **Ethnicity:** the only retrieved figure is from a single referral cohort — 16/17 (94%) White (PMID 33172962) — which almost certainly reflects the demographics of rural New England rather than differential susceptibility. ⚠️ **Do not record an ethnic predisposition.** No population-genetic differential susceptibility has been established.

---

## 10. Diagnostics

### Clinical tests

**Laboratory / serology — the primary modality.** CDC: "Serologic testing is the primary method for diagnosing eastern equine encephalitis." Diagnosis can be made "by the detection of eastern equine encephalitis virus-specific IgM antibodies in serum or CSF," combined with a consistent clinical picture in an endemic area, and "A positive IgM should be confirmed by neutralizing antibody testing at a state public health laboratory or CDC" ([CDC Clinical Testing and Diagnosis](https://www.cdc.gov/eastern-equine-encephalitis/hcp/diagnosis-testing/index.html)). Key operational points:
- Confirmatory assay: **plaque-reduction neutralization test (PRNT)**. CDC's guidelines summary states PRNT is the confirmatory test and that "no commercially-produced or FDA-approved molecular EEE virus diagnostic tests are available."
- Convalescent serum "taken at least 14 days following the acute sample should be obtained."
- **IgM kinetics:** "EEEV IgM usually becomes measurable 3–8 days after infection" (Brown et al., EID 2021) — so very early testing can be falsely negative.
- **Commercial IFA performed poorly in a real outbreak:** in all four Connecticut 2019 cases, "commercial IFA at 1:4 dilution was negative," with diagnosis made only by CDC microsphere immunoassay plus PRNT (case 3 PRNT 1:16 on postmortem CSF; case 4 PRNT 1:4,096). CDC turnaround "improved from 3–4 weeks to <10 days" during that outbreak.
- Case-confirmation criteria used in the paediatric series: at least one of virus isolation or antigen/genomic detection in CSF or brain tissue; virus-specific IgM in CSF by antibody-capture ELISA; a 4-fold rise in paired serum antibodies; or CSF EEEV-IgM by ELISA confirmed by PRNT (PMID 23343480).
- **Reporting:** EEE is "a nationally notifiable condition"; specimens go to CDC through state health departments. **EEEV is an HHS Select Agent**, and positive samples must be reported via APHIS/CDC Form 4 "within 7 calendar days of identification" (CDC guidelines summary — ⚠️ this detail came from a page summary, not verbatim text).

**Molecular.** RT-PCR "might be appropriate for patients who are immunocompromised," and "Some severely immunocompromised patients might require molecular (e.g., RT-PCR) testing for diagnosis" — because antibody responses may be absent. CDC also warns that "Eastern equine encephalitis virus is difficult to isolate from clinical samples. Nearly all isolates and RT-PCR-positive samples came from brain tissue or CSF." One Boston patient was diagnosed by CSF EEEV PCR. Mosquito-pool RT-PCR uses a Ct ≤37 positive / >37 negative threshold with pools of "50 specimens or less" (⚠️ page summary).

**Non-standard point worth flagging:** Kordowitzki states "the detection of viral RNA in the absence of IgM antibodies is recommended as it indicates a recent EEEV infection" (PMID 39769082) — consistent with CDC's immunocompromised-patient guidance.

**Biomarkers.** ⚠️ **No FDA-qualified biomarker and no prognostic molecular biomarker for EEE were retrieved.** The usable "biomarkers" are the diagnostic antibodies and nucleic acid above, plus the clinical laboratory abnormalities in §3 (CSF neutrophilic pleocytosis, high CSF protein, normal CSF glucose, peripheral leukocytosis, hyponatremia).

**Imaging.** **MRI is the test of choice.** "Magnetic resonance imaging (MRI) was performed for 12 patients; all images showed evidence of abnormalities" (children), first MRI a mean 2 days after neurologic onset; whereas "Of 9 initial computed tomography (CT) scans of heads, 6 showed abnormal lesions," with cortical lesions "often underreported" on CT. Lesions were "best seen on FLAIR, diffusion-weighted imaging, and post-gadolinium T1, and were more evident on MRI than CT" (PMID 23343480). Quantitatively, MRI outperformed CT at every site: basal ganglia 71% vs 56%, thalamus 71% vs 25%, brainstem 43% vs 9% (PMID 9197215). Importantly, **imaging is diagnostic but not prognostic**: in children, lesion "location and intensity did not correlate with outcome," though the Boston authors noted a non-significant trend toward worse disability with more regions involved.
RadLex/DICOM identifiers: ⚠️ not retrieved.

**Electrophysiology (EEG).** Abnormal in 59% of the Boston cohort (electrographic seizures 41%; generalized rhythmic delta bursts 2; generalized periodic discharges 2; lateralized periodic discharges 2; periodic sharp waves 4; diffuse delta/theta slowing 12) and in 13/14 children (generalized slowing), with epileptiform activity in 5 and subclinical status epilepticus in 1. **"No correlation was found between EEG findings and outcome"** (PMID 23343480). EEG's role is therefore seizure detection and management, not prognostication. LOINC codes for EEG: ⚠️ not retrieved.

**Functional tests:** not applicable (no pulmonary/cardiac functional testing role).

**Biopsy / pathology.** Brain biopsy is historical: "Historically, diagnosis has relied on brain biopsy, but thankfully, modern next-generation sequencing of serum and cerebrospinal fluid (CSF) is diagnostic" (Vail et al., PMID 40725130). CDC recommends **immunohistochemistry for suspected fatal cases**. Expected findings (see §6/§7): perivascular and parenchymal inflammatory infiltrates, neuronal necrosis, microglial activation/nodules, diffuse oedema, with EEEV antigen/RNA predominantly in neurons of gray matter, concentrated in thalamus and frontal lobe. Virus isolation uses **Vero or C6/36 cells** (⚠️ page summary). SNOMED/CAP codes: ⚠️ not retrieved.

**LOINC codes (partially verified; verify before loading):** EEE Ab IgM, CSF = **10899-3**; EEE Ab IgG, CSF = **10897-7**; combined IgG+IgM CSF panel = **69035-4** ([LOINC 69035-4](https://loinc.org/69035-4); [Mayo/Covenant test catalog](https://covenantlab.testcatalog.org/show/MISC2MAYOEEPC)). A Georgia state laboratory lists **23046-6** for its serum-and-CSF EEE IgM microsphere assay ([dph.georgia.gov](https://dph.georgia.gov/node/56351)) — ⚠️ I could not confirm this is the canonical serum-IgM LOINC. Interpretive caveat from Mayo: CSF antibody results cannot distinguish intrathecally produced antibody from serum antibody that entered CSF during lumbar puncture or through blood–brain-barrier breakdown.

### Genetic testing

**NOT APPLICABLE.** WGS, WES, gene panels, single-gene testing, chromosomal microarray, karyotyping, FISH, mtDNA testing and repeat-expansion testing all have **no role** in diagnosing EEE. GTR/GeneReviews/ClinGen have no EEE entry. *(The one genomic technology with a diagnostic role is **metagenomic/next-generation sequencing of CSF or serum for the pathogen**, not the host — see Vail et al. above.)*

### Omics-based diagnostics

- **Pathogen metagenomic sequencing of CSF/serum:** emerging, per Vail et al.
- **Viral genome sequencing from FFPE brain tissue:** feasible and informative (PMID 37339758).
- ⚠️ **Host RNA-seq, proteomic, metabolomic, epigenomic and liquid-biopsy diagnostics: none retrieved for EEE.**

### Clinical criteria and differential diagnosis

There is **no society-published diagnostic criteria set specific to EEE** that I retrieved; diagnosis is syndromic (acute febrile encephalitis + mosquito exposure in an endemic area + season) plus laboratory confirmation. CDC's framing: EEE "should be considered in any person with an acute febrile or neurologic illness who has had recent exposure to mosquitoes." A European Academy of Neurology/ESCMID guideline on infectious encephalitis in adults exists (*Eur J Neurol* 2026; PMCID PMC13650609 per a record summary — ⚠️ PMID not retrieved).

**Differential diagnosis, with distinguishing features:**

| Condition | Distinguishing features |
|---|---|
| **Herpes simplex encephalitis** | Mesial temporal/limbic predominance; lymphocytic CSF. Deresiewicz et al. argued that early basal ganglia and thalamic involvement "distinguishes this illness from herpes simplex encephalitis" (PMID 9197215). ⚠️ But overlap occurs — a confirmed EEE case was initially read as HSV on left medial temporal MRI (PMID 42331366). All paediatric EEE patients received empiric antimicrobials and "most received acyclovir." |
| **West Nile neuroinvasive disease** | Brainstem, basal ganglia and corona radiata emphasis; often flaccid paralysis; lymphocytic CSF typical. Co-tested on the same Massachusetts DPH EIA panel. |
| **Japanese encephalitis** | Thalami **and substantia nigra** emphasis; travel/geographic history. |
| **Powassan, La Crosse, St. Louis encephalitis** | CDC lists all three in the differential; distinguished serologically. |
| **Enteroviral encephalitis** | Lymphocytic CSF; different season/age pattern. |
| **Other** | CDC guidelines note "numerous pathogens cause encephalitis, aseptic meningitis, and febrile disease with similar clinical symptoms." |

**The single most useful discriminating bedside clue** is the combination Wilcox et al. highlight: suspect EEE in an immunocompetent patient with **early subcortical (basal ganglia/thalamic) imaging abnormalities plus CSF neutrophilia** — the neutrophil predominance is unusual among viral encephalitides.

### Screening

**Newborn screening, carrier screening, cascade screening, PGD and prenatal testing are all NOT APPLICABLE.** The relevant "screening" is public-health surveillance, not individual screening:
- **Mosquito-pool surveillance** (the core early-warning system) — e.g. Vermont's ~100 sites statewide, June–October, weekly RT-PCR on pools.
- **Sentinel animal surveillance** — equine cases, and Florida sentinel chicken flocks (used in EEEV forecasting work; EcoEvoRxiv preprint DOI 10.32942/x2vm0k).
- **Blood/organ donor screening:** ⚠️ **there is no routine EEEV donor screening assay**; instead CDC applies a behavioural deferral — people recently diagnosed "should not donate blood for 120 days (4 months) after their illness." The 2025 serosurvey authors suggest "investigating higher-prevalence areas for transfusion and transplant risk" (PMID 40305306).
- Trap-method optimisation is an active area: corrugated plastic resting boxes caught the most blood-fed *Cs. melanura* in New Jersey (**PMID 38587266**), and *Cs. melanura* abundance in resting boxes "peaks at noon and is lowest at midnight" (*J Med Entomol* 2026;63(3); **PMID 42191354**).

---

## 11. Outcome/Prognosis

### Survival and mortality

**Case-fatality (neuroinvasive disease):**
| Estimate | Cohort | Source |
|---|---|---|
| **30%** | CDC's headline figure: "estimated to have a 30% case fatality in people who develop severe disease" | CDC Clinical Signs; CDC Guidelines |
| **41%** | 50/121 US cases, 2003–2016 | PMID 29557336 |
| **41%** | 193 US patients, 2005–2024 (94% neuroinvasive) | JAMA Patient Page |
| **35%** | 12/34, 2019 multistate outbreak | MMWR 2020;69:50–51 |
| **36%** | 36 patients, 1988–1994 | PMID 9197215 |
| **~45%** | EEEV in the USA (vs ~8.7% for MADV) | PMID 42515544 |
| **27%** | 4/15 children, MA/NH 1970–2010 | PMID 23343480 |
| **12%** | 2/17, two Boston tertiary centres 2005–2019 — authors note referral bias ("most patients were transferred to tertiary centers") and contrast with "the historical estimate of about 40%" | PMID 33172962 |
| **30%–70%** | Range cited in reviews | PMID 23343480 (intro) |
| **68%** | Mortality **at follow-up** in the 1938/1955/1956 outbreaks | PMID 33172962 (citing historical series) |

**Interpretation for the knowledge base:** use **~30–41%** as the defensible modern range, with 30% as CDC's consensus figure and 41% as the largest surveillance-based figure; record the 12% figure as a referral-centre outlier and the 68% as historical.

**Timing and age-dependence of death.** "Deaths occurred a median of 12 days after illness onset (range = 4–38 days)"; case-fatality was **64% (7/11) in patients aged ≥70** versus **22% (5/23) in those <70** (MMWR 2020). Nationally, "Fatal case patients were significantly older than nonfatal case patients" — median 63 vs 45 years (P = 0.01) (PMID 29557336). CDC: death "usually occurs 2 to 10 days after onset of symptoms but can occur much later."

**Life expectancy.** No formal life-table analysis was retrieved. CDC states that "Many patients with severe sequelae require long-term care and die within a few years" — i.e. substantially reduced life expectancy in the severely affected subgroup. ⚠️ No quantified post-acute survival curve for EEE was retrieved.

**5-/10-year survival rates:** ⚠️ **not available** — no registry provides these for EEE. Do not populate.

### Morbidity and function

- CDC: "Of those who recover, more than half are left with physical or neurologic sequelae," ranging "from mild brain dysfunction to severe intellectual impairment, personality disorders, seizures, paralysis, and cranial nerve dysfunction"; CDC Guidelines state EEE "results in neurologic sequelae in >50% of survivors."
- Quantified sequelae: **35% of survivors "were moderately or severely disabled"** (PMID 9197215); **64% significant disability** among paediatric survivors at follow-up; **11/12 (92%) ongoing disability** in the Boston cohort, with 8 (67%) nonetheless regaining ADL participation; **69% paralysis or cognitive impairment** among survivors of the 1938/1955/1956 outbreaks, "with only 31% without a significant impairment at follow-up."
- Paediatric outcome distribution at discharge (Pediatric Cerebral Performance Category, PCPC 1–3 favourable / 4–6 unfavourable): died 4 (27%), severe neurologic sequelae 5 (33%), mild-to-moderate deficits 2 (13%), full recovery 4 (27%) (PMID 23343480).
- Functional instruments actually used in EEE: **mRS** (adults) and **PCPC** (children). ⚠️ No EQ-5D/SF-36/PROMIS EEE data.
- ⚠️ **No GBD DALY/YLD estimate specific to EEE was retrieved**, and no ICF-coded disability profile.

### Disease course — complications

Acute: status epilepticus; raised intracranial pressure, herniation and Duret haemorrhage; cerebral oedema; hypoxic–ischaemic injury; hyponatremia; airway compromise and respiratory failure requiring mechanical ventilation; myelosuppression (29% during admission — leukopenia 6%, thrombocytopenia 6%, both 18%). Chronic: epilepsy requiring long-term antiepileptics (notably paediatric), spasticity and increased tone, cognitive/memory impairment, aphasia, cranial-nerve dysfunction, paralysis, need for long-term institutional care.

Procedural note: intracranial pressure was monitored in only 3/15 children (20%), and "No patient had intraventricular drainage or decompressive craniectomy" (PMID 23343480) — i.e. aggressive ICP-directed surgical management has not been systematically evaluated.

### Prognostic factors

**Validated or strongly supported:**
1. **Short prodrome** — the strongest and only statistically validated predictor in the paediatric series: median 5 days (favourable) vs 2 days (unfavourable), p = 0.002; prodrome <2 days conferred RR 6.0 for unfavourable outcome and contained all 4 deaths. Of 7 children with prodrome >3 days, 6 had favourable outcomes including 4 full recoveries. StatPearls restates this: a brief prodrome is associated with higher mortality or severe sequelae.
2. **Older age** — median 63 (fatal) vs 45 (nonfatal), P = 0.01 nationally; CFR 64% at ≥70 vs 22% at <70.
3. **Coma early in the course** — in the southern New England series, "Two of our 4 patients died; these patients had coma within 48 hours, hyponatremia, involvement of bilateral thalami and brainstem, status epilepticus, and severe brain dysfunction in EEG" (*Neurol Clin Pract* 2021 — ⚠️ retrieved as a search extract from [PubMed 34840888](https://www.pubmed.gov/34840888/), not from the article itself).
4. **Immunosuppression** — the only in-hospital death in the Boston cohort; 3/6 fatal autopsy cases.

**Explicitly NOT prognostic (important negatives):** in the paediatric series, "Age, seizures, headache, photophobia, CSF pleocytosis, CSF protein, serum sodium, blood leukocyte count, and therapy received were not associated with outcome," and EEG findings and MRI lesion location/intensity did not correlate with outcome. ⚠️ The authors note their power calculations suggest the series "would not be expected to show the associations seen in other studies," so these negatives are underpowered rather than refutations.

**Prognostic biomarkers:** ⚠️ **none identified.** No molecular marker predicts EEE course.

### Recovery potential

Partial neurological recovery is common and continues over months to years without any proven treatment: paediatric outcomes at a median 14.5 months were "improved (40%) or unchanged (60%)," with 3 of 4 severely affected children improving. Adults improved marginally on mRS. A 2024 four-patient series documented one patient who "recovered with MRI abnormalities resolved" (PMID 39969305). **No evidence supports improved recovery with any specific therapy.**

---

## 12. Treatment

### Pharmacotherapy

**There is no specific therapy.** CDC: "**There is no specific treatment for eastern equine encephalitis; clinical management is supportive**" ([CDC Treatment and Prevention](https://www.cdc.gov/eastern-equine-encephalitis/hcp/treatment-prevention/index.html)). Wilcox et al.: "There are no specific antiviral treatments for EEE, unlike other viral encephalitides." StatPearls: "Thus far, no antiviral drug has proven to be beneficial in treating Eastern equine encephalitis." The 2026 *Viruses* review notes there are "no vaccines or specific therapeutics."

**Supportive and symptom-directed pharmacotherapy (CDC):** analgesia for headache, antiemetics, rehydration for nausea/vomiting, and close monitoring "for elevated intracranial pressure, seizures, and inability to protect their airway."
**Anticonvulsants** (**NCIT:C264** Anticonvulsant Agent) — used in essentially all seizing patients; long-term antiepileptics were required in 2/3 children and 0 adults in the Boston cohort.
**Empiric antimicrobials and acyclovir** — "All patients received empiric antimicrobial drugs, and most received acyclovir" (for HSV coverage pending diagnosis) (PMID 23343480). This is standard of care but is treatment of the differential, not of EEE.

**Immunomodulation — used, unproven, possibly harmful.** This is the most important open therapeutic question.
- **IVIG** (**NCIT:C121331** Intravenous Immunoglobulin Therapy): given to **11/17 (65%)** Boston patients, mean 5 days after admission (range 2–8). Time-to-IVIG correlated with worse discharge and long-term mRS (**r = 0.72, p = 0.02** for long-term mRS) — the authors caution this is "speculative given small size, no matched controls, and confounding by age and severity." Theoretical mechanism: antibody neutralisation of virus plus IgG-mediated immune suppression. The southern New England series concluded: "Management is mainly supportive, and the use of IV immunoglobulin remains controversial."
- **High-dose corticosteroids** (**NCIT:C122080** Systemic Corticosteroid Therapy; CHEBI:8378 prednisolone; CHEBI:41879 dexamethasone; ⚠️ for methylprednisolone, OLS4 returned only **CHEBI:6888** "6alpha-methylprednisolone" and **CHEBI:6889** "methylprednisolone acetate" — the parent term was not returned, so verify before loading): **8/17 (47%)** of Boston patients, mean 7 days (range 3–27); **steroid use did not correlate with mRS**. Wilcox et al. note prior "Case reports suggest possible benefit from treatment with IVIG or negative outcomes with high-dose steroids." A conflicting 5-patient conference abstract reported 20% mortality with two patients receiving high-dose IV methylprednisolone and suggested "Early use of high-dose steroids may improve outcomes" ([AAN 2025 abstract](https://index.mirasmart.com/AAN2025/PDFfiles/AAN2025-005778.html)) — ⚠️ uncontrolled, retrospective, n=5, abstract-only; very low evidence.
- **Plasma exchange** (**NCIT:C15304** Plasmapheresis): used empirically alongside IVIg and methylprednisolone in the Connecticut 2019 cases, where case 1 showed "fleeting small improvements" and cases 2 and 3 did not improve.
- Other agents used historically in children: cyclophosphamide and interferon-α2b (PMID 23343480) — no evidence of benefit.
- **Verdict for the knowledge base:** record IVIG, steroids and plasma exchange as **empirically used, efficacy not established, with signals of both possible benefit and possible harm; no randomised data exist.**

**Pharmacogenomics:** ⚠️ **NOT APPLICABLE / none retrieved.** PharmGKB, CPIC and the FDA PGx biomarker table have no EEE entry.

### Advanced therapeutics

- **Gene therapy, cell therapy, CAR-T:** not applicable; none retrieved.
- **RNA-based therapies as treatment:** none for EEE. ⚠️ Note a possible indexing trap: EEEV is widely used as a **self-replicating RNA vector platform for cancer immunotherapy** (*Mol Ther* 2026; **PMID 41889175**; commentary **PMID 42285099**) — this is EEEV **as a tool**, not a treatment for EEE. Do not conflate.
- **Antivirals in development (preclinical only):** an nsP2 protease inhibitor reported protection in mice against New World alphaviruses (*ACS Infect Dis* 2025; **PMID 39737550** — ⚠️ record retrieved only via a page summary); **EIDD-3525**, targeting the nsP4 RNA-dependent RNA polymerase, showed broad in vitro activity across alphaviruses, but its in vivo data in the abstract are for chikungunya only, with EEEV named but not tested in vivo (bioRxiv, DOI 10.64898/2026.09.26.754626 — ⚠️ preprint). **Favipiravir (CHEBI:134722)** and **ribavirin (CHEBI:63580)** have CHEBI terms available if the knowledge base needs them, but ⚠️ I retrieved **no evidence of efficacy for either in EEE** — do not annotate them as treatments.
- **Monoclonal antibodies:** ⚠️ **no EEEV mAb program was retrieved.** A VSV-pseudovirus neutralisation platform for New World alphaviruses exists (*Emerg Microbes Infect* 2025; PMC12444932 — summary-only).
- **Targeted/immunotherapies (oncology sense):** not applicable.

### Surgical and interventional

No disease-specific surgery. The interventions that arise are neurocritical-care ones: ICP monitoring (in only 20% of the paediatric series; ⚠️ OLS4 returned **no good NCIT match** for "Intracranial Pressure Monitoring" — nearest was NCIT:C219850 "Cerebral Perfusion Pressure Monitoring"), airway protection and **mechanical ventilation (NCIT:C70909)**, and management of status epilepticus. External ventricular drainage and decompressive craniectomy were **not** used in the paediatric series. CHEBI:29864 mannitol is available if osmotherapy is annotated, but ⚠️ I retrieved no EEE-specific evidence for osmotherapy.

### Supportive and rehabilitative

**Supportive care (NCIT:C15747)** is the entire evidence-based management: ICU-level monitoring, seizure control, airway and ventilatory support, ICP vigilance, hydration, antipyresis (⚠️ no exact NCIT "Antipyretic"; nearest NCIT:C2356 "Analgesic and Antipyretic"), antiemesis (**NCIT:C267** Antiemetic Agent), and nutrition.
**Rehabilitation (NCIT:C15315)** including **Physical Therapy (NCIT:C15302)** is the principal post-acute intervention: 12/16 Boston survivors were discharged to acute rehabilitation, and 8 (67%) regained ADL participation. ⚠️ No controlled rehabilitation trial in EEE was retrieved; speech/language therapy is clearly indicated given 33% language impairment, but no EEE-specific evidence exists.

### Experimental / clinical trials

- **WEVEE trivalent VLP vaccine — the only human-tested product retrieved.** Coates et al., "Safety and immunogenicity of a trivalent virus-like particle vaccine against western, eastern, and Venezuelan equine encephalitis viruses: a phase 1, open-label, dose-escalation, randomised clinical trial," *Lancet Infect Dis* 2022;22(8):1210–1220; **PMID 35568049**; PMC9329218; DOI 10.1016/S1473-3099(22)00052-4; **NCT03879603**. Design: 30 healthy adults, mean age 32 (range 21–48), 16 (53%) female / 14 (47%) male; 6, 30 or 60 µg, two doses 8 weeks apart, randomised 1:1 to aluminium hydroxide adjuvant or none, at the Hope Clinic of Emory Vaccine Center. Reactogenicity: injection-site pain/tenderness 22/30 (73%); malaise 15/30 (50%). Immunogenicity at 4 weeks post-dose: **EEEV seroconversion 24/29 (83%)**, VEEV 26/29 (90%), WEEV 27/29 (93%), all three 22/29 (76%); the highest neutralizing response was in the 30 µg + alum group. NIAID has licensed advanced development to Emergent BioSolutions. NCIT terms: **NCIT:C15346** Vaccination; **NCIT:C29694** Inactivated Vaccine. ⚠️ OLS4 returned **no good NCIT match for "Virus-Like Particle Vaccine"** generically — only disease-specific VLP vaccine terms.
- **Encephalitic alphavirus vaccine landscape:** "Current status on encephalitic alphavirus vaccines development" (*Infect Med* 2026;5(2):100249; **PMID 42004740**) reports that **no encephalitic alphavirus vaccine is licensed**, with inactivated, live-attenuated, viral-vector and subunit platforms in development and some candidates in clinical trials.
- **Computational mRNA design:** a trivalent multi-epitope mRNA candidate against WEEV/EEEV/VEEV was designed in silico with docking, molecular dynamics and immune simulation, with **no wet-lab immunogenicity or protection data** (*Pharm Res* 2026;43(10):3717–3735; **PMID 42786366**).
- ⚠️ **No interventional therapeutic trial for EEE patients was found on any registry I was able to reach.** Record as a gap and a research priority — the 2026 *Viruses* review "calls for rapid diagnostics, therapeutics, and vaccines."

### Treatment outcomes and strategy

- **Response rates:** not estimable; no therapy has a measured response rate.
- **Adverse events:** the quantified AE data retrieved are vaccine reactogenicity (above). ⚠️ No FAERS/MedWatch analysis for EEE-directed therapy exists, because no EEE-directed therapy exists.
- **Treatment algorithm:** (1) recognise the syndrome (acute febrile encephalitis + mosquito exposure + July–September + subcortical MRI lesions + CSF neutrophilia); (2) start empiric acyclovir and antibacterials and continue until HSV/bacterial causes are excluded; (3) send EEEV IgM on serum **and** CSF via the state health department, with PRNT confirmation, and RT-PCR if immunocompromised; (4) ICU-level supportive care with seizure and ICP management and airway protection; (5) consider IVIG and/or corticosteroids recognising that benefit is unproven and harm is possible, ideally in a research framework; (6) early rehabilitation referral; (7) report the case — EEE is nationally notifiable; (8) advise 120-day blood-donation deferral.
- **Combination therapy:** the only combination described is IVIG + high-dose steroids (6/17 patients) ± plasma exchange — unproven.
- **Personalised/genotype-guided treatment:** not applicable.

---

## 13. Prevention

### Primary prevention

**There is no human vaccine.** CDC: "**No eastern equine encephalitis virus vaccines are available for use in humans**," and prevention "depends on personal protective measures to decrease exposure to infected mosquitoes." CDC's guidelines put it plainly: "Without an effective vaccine for people, the best way to prevent mosquito-borne disease is by preventing mosquito bites."

**Personal protective measures (CDC):** EPA-registered insect repellent (CHEBI:7071 *N,N*-diethyl-*m*-toluamide/DEET — ⚠️ note that an OLS4 search for "DEET" returns CHEBI:28212 "deethylatrazine" as the top hit, a false match; use CHEBI:7071 and verify; CHEBI:750765 icaridin is also available); long-sleeved shirts and trousers; **treating clothing and gear with 0.5% permethrin (CHEBI:34911)**; controlling mosquitoes indoors and outdoors; emptying or covering water-holding containers weekly. ⚠️ OLS4 returned **no usable NCIT term for "Insect Repellent"** (zero exact hits; nearest was NCIT:C75642 "Ethohexadiol") — flag this as an ontology gap.

**Behavioural interventions / timing:** avoid dusk-to-dawn outdoor exposure in high-risk areas. Massachusetts DPH recommends that residents and towns in high-risk areas "reschedule their evening outdoor events to avoid peak mosquito biting hours from dusk to dawn"; during 2024 the town of Oxford imposed a 6 p.m. curfew on outdoor activities on town property, following the state recommendation that "the risk is most elevated from the early evening through morning" ([Boston.com, Aug 2024](https://www.boston.com/news/local-news/2024/08/24/first-human-case-of-eee-in-mass-since-2020-prompts-warnings-and-in-one-town-a-curfew/)).

**Immunization — veterinary only.** Licensed EEE vaccines exist for horses and are core, not optional:
- Merck Veterinary Manual: "Formalin-inactivated whole viral vaccines for EEEV, WEEV, and VEEV are commercially available in bi- and trivalent forms, usually formulated with tetanus toxoid." Adults: two-injection primary series, then "an annual booster within 1 month before the start of the arbovirus season"; foals of vaccinated dams "should be vaccinated at 4–6 months old and administered booster vaccines 30 and 90 days later"; mares 1 month before foaling; in Florida, January + April with a third dose in late summer in active seasons.
- AAEP: "Immunizations against EEE and WEE are core prophylaxis for all horses residing in or traveling to North America"; "Vaccines for all three diseases are available as killed products"; previously unvaccinated adults receive "a primary series of 2 doses with a 3- to 6-week interval"; foals "a primary 2-dose series beginning at 4 to 6 months of age" with a 4–6 week interval and "A third dose … at 10 to 12 months of age prior to the onset of the next mosquito season"; pregnant mares 4–6 weeks before foaling.
- ⚠️ **Note a discrepancy:** Merck's foal booster schedule (30 and 90 days) differs from AAEP's (4–6 weeks, then 10–12 months). Cite both. ⚠️ **And a probable error to avoid propagating:** Kordowitzki's review describes the equine vaccine as "an inactivated, concentrated, adjuvanted, tissue culture origin equine encephalomyelitis virus made with strain **TC-83**" (PMID 39769082) — TC-83 is a VEEV strain, and this conflicts with both veterinary sources; do not record it.
- Emus: Merck states "Emus are exceptionally susceptible to EEEV" and that "Vaccination will prevent viremia, shedding, and disease."
- **Critically for human prevention:** equine vaccination does **not** protect people. The Vermont MMWR explains this is "because horses are dead-end hosts (i.e., they do not produce sufficient virus to transmit it back to mosquitoes)."

### Secondary prevention (early detection and treatment)

Weak, because no effective treatment follows detection. The meaningful secondary-prevention activity is **early syndromic recognition to avoid diagnostic delay** (the Connecticut outbreak showed commercial IFA failing in 4/4 cases, and CDC turnaround improving from 3–4 weeks to <10 days) and **surveillance-triggered community warning** before human cases occur — in Vermont 2024, one of the two human cases "was identified in July, before any mosquito detections," illustrating the limits of this approach.

### Tertiary prevention

Preventing complications in those with disease: seizure prophylaxis/control, ICP management, airway protection and ventilation, aspiration prevention, early rehabilitation, and long-term epilepsy and spasticity management. ⚠️ No EEE-specific tertiary-prevention protocol was retrieved.

### Screening and risk stratification

See §10 — population screening is **entomological and sentinel-animal surveillance**, not human screening. Risk stratification is geographic/seasonal/behavioural (state risk-level maps). Massachusetts municipalities "start the season at remote, low or moderate risk depending upon historical EEE activity" and escalate through high and critical as positive mosquitoes, animals or humans accumulate ([2025 Massachusetts Arbovirus Surveillance and Response Plan](https://www.mass.gov/doc/2025-arbovirus-surveillance-and-response-plan/download)). **Genetic screening, carrier screening, PGD, prenatal testing and genetic counselling are all NOT APPLICABLE.**

### Public health and environmental interventions

- **Integrated vector management**, recommended by CDC within a **One Health** framework (MMWR 2026;75(16)).
- **Adulticiding (aerial and truck-based ULV).** Massachusetts ran six aerial spray operations in 2019 and an aerial-plus-truck response 27–30 August 2024 ([2019 Aerial Operations Report](https://www.mass.gov/doc/2019-aerial-operations-report/download); [2024 Mosquito Control Emergency Operations Report](https://www.mass.gov/doc/2024-mosquito-control-emergency-operations-report/download)). ⚠️ **Evidence quality caveat worth recording:** these are agency self-evaluations based on trap counts, not controlled trials with human-case endpoints. State reports describe operations that "dramatically reduced mosquito abundance in treated areas" and "impressive" percent reductions, but I found **no study demonstrating that adulticiding reduces human EEE cases.**
- **Larviciding.** CDC's guidelines note "Few studies have shown efficacy of larval control methods against EEE virus vectors," with one methoprene study showing "81% efficacy" over "5-weeks post-treatment" (⚠️ page summary). The peer-reviewed evaluation is more cautious: Burtis et al. found "aerial methoprene applications can effectively treat open water in wetlands but may not provide efficacious control of *Cs. melanura* due to an inability to penetrate larval habitats," with prevention of development "for up to 4 wk" and reduced efficacy between 4 and 6 weeks ([*J Med Entomol* 2021;58(6):tjab108](https://complete.bioone.org/journals/journal-of-medical-entomology/volume-58/issue-6/tjab108/Evaluation-of-a-Methoprene-Aerial-Application-for-the-Control-of/10.1093/jme/tjab108.full)). CDC guidelines also note that wetland terrain "made it difficult for ground ULV equipment to reach mosquito habitat," which is the operational rationale for aerial application.
- **A promising newer tool:** insecticide-treated resting boxes. Boxes treated with microencapsulated lambda-cyhalothrin "reduced abundance by more than 90%, lasting at least 30 days," supporting treated resting boxes as an EEEV vector-control tool (**PMID 42191354**).
- **Health education and risk communication:** advisories, multilingual flyers, health briefings (Vermont 2024 response).
- **Blood and organ safety:** 120-day blood-donation deferral after illness; prompt reporting of transplant- or transfusion-associated infection to health departments (CDC).

### Prophylaxis

⚠️ **No pre- or post-exposure prophylaxis exists** — no prophylactic drug, no immune globulin product indicated for EEEV exposure, and no human vaccine.

---

## 14. Other Species / Natural Disease

### Taxonomy

**Agent:** EEEV — **NCBITaxon:11021**. ⚠️ **NCBI Taxon IDs for the host species below were not retrieved in this session** and should not be entered from memory; the species names are as stated by the sources.

**Species with documented natural disease:**
- **Horse** (*Equus caballus*) — the eponymous and most important veterinary host.
- **Human** (*Homo sapiens*).
- **Emu** (*Dromaius novaehollandiae*) — "Emus are exceptionally susceptible to EEEV" (Merck).
- **Ring-necked pheasant** (*Phasianus colchicus*) — captive-rearing outbreaks (USGS; Maine 2009, three flocks).
- **American pygmy goat** — a 4.5-year-old with neurologic signs, confirmed postmortem by RT-qPCR and immunohistochemistry, lesions confined to the CNS (polioencephalomyelitis and meningitis) (*J Vet Diagn Invest* 2026;38(6); **PMID 42157587**).
- **Epizootic-season species (Merck):** "During epizootics, alpacas, llamas, sheep, cattle, swine, cats, and dogs can develop disease," and "In active years, young dogs have been reported to be susceptible to EEEV infection."
- **Wildlife with evidence of infection** (cited by the Vermont MMWR): white-tailed deer serosurvey (Berl et al., *Am J Trop Med Hyg* 2013;88:103–7) and moose (Mutebi et al., *J Wildl Dis* 2012;48:1109–12).
- **Reservoir (infected but not diseased):** passerine birds — "Birds do not develop disease but develop sufficient viremia for transmission to mosquitoes" (Merck).
- ⚠️ **Not confirmed in anything retrieved:** donkeys and whooping cranes. Snakes are mentioned by Merck only as a *possible* reservoir. Do not record these without further evidence.

### Breed

⚠️ **No breed predisposition was found in any source retrieved**, and **no VBO identifier** was retrieved. What exists instead is an **age** predisposition in horses: "Epidemiologic evidence strongly indicates that horses between 4 months and 4 years old are highly susceptible to EEEV," with three-dose schedules suggested for horses under 5 years (Merck). The emu outbreak affected "juvenile and adult breeders ranging in age from 20 to 36 months" (PMID 1417619). Leave the breed field null.

### Gene / orthologues

⚠️ **No NCBI Gene IDs were retrieved.** Because there is no human causal gene, the relevant orthology question is for the **host receptors** (*VLDLR*, *LRP8*/ApoER2), which are broadly conserved across vertebrates — but I did not retrieve orthologue records or IDs from NCBI Gene, HomoloGene, OrthoMCL or the Alliance of Genome Resources, and will not assert them.

### Natural disease — veterinary detail

**Horses — the dominant veterinary burden:**
- **Case fatality: 90%.** The largest series: 104 horses at one teaching hospital, 1979–2017 — "Case fatality rate was 90% (94/104)"; most cases in summer; annual precipitation associated with more cases; recumbency, seizure-like activity, and CSF and leukogram findings associated with death (*J Vet Intern Med* 2026;40(3); **PMID 42132354**; PMC13173428). Merck's pooled figure for all equine arboviral encephalomyelitis is "50%–90%" (vs WEEV 20–50%, VEEV 50–75%), and notes that "In EEEV infection, death is frequently spontaneous."
- **Clinical course (Merck):** "Initially, horses are quiet and somnolent, with neurologic clinical signs generally occurring 9–11 days after infection"; signs "include altered mentation, impaired vision, aimless wandering, head pressing, circling," progressing to seizures and death; "Many horses progress to recumbency within 12–18 hours of onset of neurologic abnormalities"; "Most deaths occur within 2–3 days after the onset of clinical signs."
- **Vermont 2023–2024:** three equine cases in northern Vermont, "None had recent travel or documented recommended EEE vaccination. None survived"; and in 2012–2013, four equine cases with three deaths, none vaccinated (MMWR 2026;75(16)).
- **Diagnostic difficulty in horses:** across 171 US cases of equine meningoencephalomyelitis (1996–2023), EEEV was identified in 10 of 31 virus-positive cases, and histopathology alone was non-diagnostic in a substantial fraction (*J Vet Diagn Invest* 2026;38(1):100–111; **PMID 40988382**). ⚠️ The agent's report of the non-diagnostic fraction was internally inconsistent ("59 of 171 horses (68%)"), so I have not recorded a figure.
- **Equine cases as a human early-warning signal:** "Human disease is reported infrequently and generally follows equine infections by ~2 weeks" (Merck).

**Emus — the highest documented attack and fatality rates in any species:** Tully et al., "Eastern equine encephalitis in a flock of emus (*Dromaius novaehollandiae*)," *Avian Dis* 1992;36(3):808–812; **PMID 1417619**; DOI 10.2307/1591790. Southeastern Louisiana; juvenile and adult breeders 20–36 months old; **attack rate 76%, case fatality rate 87%**; "High mortality was preceded by marked depression, hemorrhagic diarrhea, and emesis of blood stained ingesta"; two recovered emus had EEE antibody. The outbreak was concurrent with equine EEE and attributed to heavy rainfall, abundant vectors and proximity to free-living reservoir hosts. A separate 2011 Vermont emu-farm outbreak is cited in the MMWR (Saxton-Shaw et al., *PLoS One* 2015;10:e0128712) — ⚠️ I retrieved only the citation, not its details.

**Madariaga virus in equines (South America):** "In northeastern Brazil, 229 horses were affected in 2009, with a case fatality rate of 73%" (Merck). MADV has been isolated from a horse in Venezuela co-infected with equine infectious anemia, with a genome closely matching a 2016 human case and a 2002 Colombian horse isolate (*Vet Sci* 2026;13(1):71; **PMID 41600727**). ⚠️ An interesting negative: experimental MADV inoculation of two horses produced "no overt disease," seroconversion, and **no detectable MADV RNA in horse plasma or in mosquitoes that fed on them** (Research Square preprint, DOI 10.21203/rs.3.rs-11012753/v1 — preprint, n=2).

### Comparative biology

- **Shared with humans:** direct neurotropism, neuronal infection, acute monophasic fatal encephalitis, dead-end host status, and an age-dependent susceptibility skewed toward the young.
- **Differs from humans:** horses have a far higher case-fatality once clinically affected (~90% vs ~30–41%), a much shorter time to death (2–3 days vs a median of 12), and an effective licensed vaccine. Birds are the key divergence — they sustain high viraemia **without disease**, which is what makes the enzootic cycle possible. Emus are the striking avian exception, developing lethal disease with high viraemia and shedding.
- **Evolutionary conservation of mechanism:** the entry receptors VLDLR and ApoER2 are LDLR-family proteins used by multiple alphaviruses across host species, and E2-receptor engagement is the conserved mechanistic step (Cao et al. 2024; Yang et al. 2024; Alcorn et al. PMID 40764487). ⚠️ No formal cross-species conservation analysis of EEE pathogenesis was retrieved, and **OMIA was not successfully queried in this session** — record as a gap.

### Transmission / zoonotic potential

**EEE is a zoonosis, but not a contagion.** Disease Ontology classifies DOID:10841 under the `zoonotic_infectious_disease` subset. ViralZone describes alphavirus transmission as "Zoonosis, arthropod bite." Critically:
- **No animal-to-human or human-to-human transmission occurs via the natural route**, because humans and horses are dead-end hosts (CDC; Merck; MMWR 2026). An infected horse poses no direct infection risk to its handlers.
- **Cross-species susceptibility is broad** (see list above), reflecting shared receptor usage.
- **The only documented human-to-human route is iatrogenic:** solid-organ transplantation (PMID 30371754), with transfusion considered likely but undocumented (CDC).
- **Vector competence for the South American lineage is being actively mapped:** of six mosquito species orally exposed to MADV, five of six had virus in bodies, legs and saliva at 14 days, with *Culex quinquefasciatus* showing no positive saliva, and *Aedes taeniorhynchus* suggested as a possible amplification and bridge vector (*PLoS Negl Trop Dis* 2026;20(5); **PMID 42118771**).

---

## 15. Model Organisms

### Model types and specific systems

**Non-human primates — the best-characterised model.** Vail KJ, Macha BN, Hellmers L, Fischer T. "Modeling Virus-Associated Central Nervous System Disease in Non-Human Primates." *Int J Mol Sci* 2025;26(14):6886; **PMID 40725130**; PMC12295480; DOI 10.3390/ijms26146886 (Tulane National Primate Research Center). Verbatim findings for EEEV:
- EEEV is "the most pathogenic of the EEV in humans and NHPs."
- Aerosol exposure caused "fever, seizures, and ultimately death in CMs [cynomolgus macaques] and common marmosets due to encephalitis."
- "the neuropathogenicity of EEEV does not appear to be restricted by route of infection" — subcutaneous inoculation also produced clinical signs and death. **This is the key advantage of EEEV over VEEV and WEEV as a model:** the review states "VEEV does not cause mortality in macaques except through intracranial inoculation," and for WEEV, aerosol challenge produced "fatality in 3 of 12 CMs" while "Subcutaneous exposure was subclinical."
- Table 1 classifies EEEV as "Directly neurotropic," advantage "Aerosol infection model," disadvantage "Most infections are subclinical." ⚠️ **Flag this internal inconsistency:** the table's disadvantage conflicts with the same review's text describing lethal disease by both routes. Record both and note the conflict.
- Species named across the review: rhesus macaque (*Macaca mulatta*), cynomolgus macaque (*M. fascicularis*), pigtail macaque (*M. nemestrina*), Barbary macaque (*M. sylvanus*), common marmoset, capuchin (*Cebus apella*), African green monkey.

**Rodents.** ⚠️ My retrieval here is thinner than for NHPs; two search queries on rodent models were refused by the search tool, so this subsection is incomplete. What I did retrieve:
- **NIH Swiss mice** used for lethal MADV challenge after EEEV vaccination; unvaccinated mice had 36% mortality, and vaccinated mice were protected "despite negligible neutralizing antibody titers" (bioRxiv 2026, DOI 10.64898/2026.09.14.751423 — ⚠️ preprint).
- Mouse studies of E2 receptor-binding surfaces: Alcorn et al. report that disrupting the E2 basic clusters "reduces disease in mice" (PMID 40764487); a related *J Virol* 2025 study is titled "Basic patches on the E2 glycoprotein of eastern equine encephalitis virus influence viral vascular clearance and dissemination in mice" (PMC12172491; PMID 40387358 per a record summary — ⚠️ unverified PMID).
- Mouse protection by an nsP2 protease inhibitor against New World alphaviruses (**PMID 39737550** — ⚠️ summary-only).
- The Vail review's assessment of rodent limitations: mice differ from humans in "genetics, lifespan, anatomy and metabolism," and rodents "lack important human immune receptors."

**In vitro and tissue-engineered systems.**
- **Human blood–brain-barrier / neurovascular-unit organ-on-a-chip:** "Application of a Blood-Brain Barrier Organ-on-a-Chip Model for Assessment of Countermeasure Efficiency Against Eastern Equine Encephalitis Virus," *Viruses* 2026;18(5):548; **PMID 42198751**; PMC13211456. EEEV causes time-dependent barrier disruption and inflammation tracking viral load, and brain-side infection produces a stronger inflammatory response than vascular infection. ⚠️ Barrier metrics, mediator panels and the countermeasures tested could not be retrieved (page timed out).
- **Cell lines for isolation:** Vero and C6/36 (CDC guidelines, ⚠️ page summary). HEK293T including VLDLR-knockout lines were used in receptor work (Clark et al. 2022).
- **Human neurons in culture:** a VLDLR LBD-Fc fusion protein or a ligand-binding antagonist blocked SFV E2–E1-mediated infection of human and mouse neurons in culture (Clark et al., *Nature* 2022 — ⚠️ search extract; this experiment was for SFV, not EEEV).
- **Human archival tissue as a "model system":** FFPE brain blocks and 1938 slide scrapings supported RNAscope ISH and genome sequencing (PMID 37339758) — a notable methodological result in its own right.

**Induced models:** infection-challenge models by aerosol, subcutaneous and intracranial routes (Vail et al.). The review stresses that aerosol "is not a natural route, necessitating the use of animal models" for countermeasure testing — relevant because EEEV is an HHS Select Agent, and biodefense considerations drive much of this model development.

### Genetic models

⚠️ **No knockout, knock-in, transgenic, conditional or humanized animal model specific to EEE was retrieved**, and **MGI, IMPC, KOMP, EuMMCR, IMSR, RGD, ZFIN, FlyBase, WormBase and SGD were not successfully queried for EEE in this session.** The only genetic manipulation retrieved is **in the virus** (recombinant EEEV with mutated E2 basic patches or altered 3′ UTR miRNA sites) and **in cell lines** (VLDLR-knockout HEK293T). Leave the genetic-model fields null and record the database gap.

### Phenotype recapitulation

| Human feature | NHP | Rodent | In vitro |
|---|---|---|---|
| Fever | Recapitulated (aerosol and SC) | ⚠️ not retrieved | n/a |
| Seizures | **Recapitulated** (CMs, marmosets) | ⚠️ not retrieved | n/a |
| Lethal encephalitis | **Recapitulated** | Lethal challenge models exist (MADV in NIH Swiss) | n/a |
| Route-independent neurovirulence | **Recapitulated** — the model's distinguishing strength | ⚠️ not retrieved | n/a |
| BBB disruption | ⚠️ not retrieved | ⚠️ not retrieved | **Recapitulated** (PMID 42198751) |
| Neuronal tropism / gray-matter lesions | ⚠️ not retrieved for NHP | ⚠️ not retrieved | n/a |
| Age-dependent bimodal susceptibility | **Not recapitulated** — aged macaques failed to develop clinical disease for WNV; no EEEV age study retrieved | ⚠️ not retrieved | n/a |

### Model limitations (as stated by the sources)

- Most NHP infections of several arboviruses are subclinical, limiting neurological modelling (Vail et al., Table 1 and WNV text).
- Aerosol exposure is not the natural route, so aerosol models test countermeasures and pathogenesis, not natural transmission.
- "No EEEV autopsy or IHC data from NHPs or humans are described" to support the review's olfactory-route hypothesis for VEEV — i.e. the neuroinvasion route remains unestablished in primates.
- Rodents diverge from humans in immune receptor repertoire, lifespan and anatomy.
- Old-World NHPs are favoured because they "anatomically and physiologically closely resemble human brain structure, immune system maturity, and BBB composition."
- The human-tissue "model" has irreducible limits: six patients, one from 1938, with no IHC of its own, no host-response measurement, and cell-type attribution that is morphological rather than marker-based (PMID 37339758).

### Research applications

Countermeasure (vaccine and antiviral) efficacy testing, especially in the aerosol-challenge and biodefense context; neuroinvasion-route studies; receptor-engagement and E2-surface structure–function work; BBB-crossing and neuroinflammation studies in the organ-chip; cross-protection studies between EEEV and MADV; and comparative-lineage virulence work.

### Resources

⚠️ **I could not query MGI, RGD, ZFIN, FlyBase, WormBase, IMSR, EMMA, MMRRC, OMIA, Cellosaurus, ATCC or DepMap** for EEE in this session. The databases that **were** productive are Europe PMC, EBI OLS4 (MONDO/HP/UBERON/CL/GO/NCIT/CHEBI/NCBITaxon), ViralZone, ICTV, CDC, MedGen, GARD, Disease Ontology, NCBI MeSH, LOINC and the Merck Veterinary Manual / AAEP.

---

## Appendix A — Consolidated ontology annotation set (verified in this session)

**MONDO:** MONDO:0005736 (disease); MONDO:0006009 (parent, viral encephalitis). Related: MONDO:0019380 western equine encephalitis; MONDO:0006005 Venezuelan equine encephalitis; MONDO:0019376 "West-Nile encephalitis".
**HP (34 verified):** HP:0001945, HP:0025143, HP:0033834, HP:0003326, HP:0002829, HP:0002315, HP:0002018, HP:0002013, HP:0001298, HP:0001289, HP:0001250, HP:0002133, HP:0001259, HP:0001254, HP:0000737, HP:0031179, HP:0000613, HP:0001287 (Meningitis), HP:0006824, HP:0003470, HP:0001269, HP:0001257, HP:0001251, HP:0001324, HP:0007256, HP:0002015, HP:0002878, HP:0100543, HP:0002354, HP:0002381, HP:0001249, HP:0000751, HP:0012229, HP:0002922, HP:0001974, HP:0011897, HP:0002902, HP:0002353, HP:0002181, HP:0002134, HP:0010663, HP:0012747, HP:0002500, HP:0000707, HP:0001337 (Tremor), HP:0001285 (Spastic tetraparesis — ⚠️ OLS4 facet data gave conflicting obsolescence status; verify), HP:0002373 (Febrile seizure, age-qualified).
⚠️ **HPO gaps:** no term for "focal neurological deficit"; no term for plain "Encephalitis" (nearest returned was HP:0012302 "HSV encephalitis"); no term for plain "Neutrophilia".
**UBERON:** see §7 table, plus UBERON:0002421, UBERON:0001893, UBERON:0001894, UBERON:0001869, UBERON:0000391, UBERON:0002020, UBERON:0000120, UBERON:0001134, UBERON:0002107, UBERON:0002106, UBERON:0000029, UBERON:0002097, UBERON:0000178. ⚠️ No plain "thalamus" or "hippocampus" term was returned by OLS4 search — use UBERON:0001897 and UBERON:0002421 respectively.
**CL:** CL:0000540, CL:0000129, CL:0000127, CL:0000235, CL:0000763, CL:0000451, CL:0000576, CL:0000775, CL:0002139, CL:0000057.
**GO:** see §6c. ⚠️ No GO term for "blood-brain barrier" (OLS4 returned UBERON:0000120); no exact "viral entry into host cell" (renamed GO:0046718); no exact "neuron death" (use GO:0051402).
**NCIT:** C15747, C70909, C121331, C122080, C15304, C264, C267, C2356, C15346, C29694, C15315, C15302, C281 (Antiviral Agent), C568 (IgG). ⚠️ No usable term for "Insect Repellent," "Virus-Like Particle Vaccine," or "Intracranial Pressure Monitoring"; "Blood Donation" returned only C212258 "Blood Donation Service Type."
**CHEBI:** CHEBI:34911 permethrin; CHEBI:7071 *N,N*-diethyl-*m*-toluamide (DEET); CHEBI:750765 icaridin; CHEBI:41879 dexamethasone; CHEBI:8378 prednisolone; CHEBI:29864 mannitol; CHEBI:63580 ribavirin; CHEBI:134722 favipiravir. ⚠️ No parent "methylprednisolone" term returned (only CHEBI:6888/6889 derivatives); the top hit for "DEET" is a false match (CHEBI:28212 deethylatrazine).
**NCBITaxon:** NCBITaxon:11021.

## Appendix B — Highest-value evidence items (verified citations)

| PMID | Citation | Role in this entry |
|---|---|---|
| **29557336** | Lindsey NP, Staples JE, Fischer M. *Am J Trop Med Hyg* 2018;98(5):1472–1477. DOI 10.4269/ajtmh.17-0927 | National incidence, age/sex distribution, hospitalisation and fatality |
| **23343480** | Silverman MA, Misasi J, Smole S, Feldman HA, Cohen AB, Santagata S, McManus M, Ahmed AA. *Emerg Infect Dis* 2013;19(2):194–201. DOI 10.3201/eid1902.120039 | Paediatric phenotype, CSF/EEG/imaging frequencies, autopsy, prodrome prognostication |
| **33172962** | Wilcox DR, Collens SI, Solomon IH, Mateen FJ, Mukerji SS. *Neurol Neuroimmunol Neuroinflamm* 2021;8(1):e917. DOI 10.1212/NXI.0000000000000917 | Adult phenotype, MRI distribution, mRS outcomes, IVIG/steroid use |
| **9197215** | Deresiewicz RL, Thaler SJ, Hsu L, Zamani AA. *N Engl J Med* 1997;336(26):1867–1874. DOI 10.1056/NEJM199706263362604 | Landmark neuroradiographic series; MRI vs CT lesion frequencies; 36% mortality |
| **37339758** | Langsjoen RM, Key A, Shariatzadeh N, et al. *Am J Trop Med Hyg* 2023;109(2):387–396. DOI 10.4269/ajtmh.23-0047 | Human brain neuropathology, RNAscope ISH, thalamic/frontal tropism, BBB bottleneck |
| **21122215** | Armstrong PM, Andreadis TG. *Emerg Infect Dis* 2010;16(12):1869–1874. DOI 10.3201/eid1612.100640 | Vector hierarchy; *Cs. melanura* 83/122 isolations |
| **30371754** | Pouch SM, et al. (EEEV Transplant Transmission Investigation Team). *Clin Infect Dis* 2019;69(3):450–458. DOI 10.1093/cid/ciy923 | Organ-transplant transmission |
| **35568049** | Coates EE, et al. (VRC 313 Study Team). *Lancet Infect Dis* 2022;22(8):1210–1220. DOI 10.1016/S1473-3099(22)00052-4. NCT03879603 | Only human vaccine trial; seroconversion rates |
| **40725130** | Vail KJ, Macha BN, Hellmers L, Fischer T. *Int J Mol Sci* 2025;26(14):6886. DOI 10.3390/ijms26146886 | NHP model characteristics and limitations |
| **42515544** | Umar M, Williams EP, Chagas GCQS, Singh A, Rueda K, Jonsson CB. *Viruses* 2026;18(7):692. DOI 10.3390/v18070692 | EEEV-complex review; case-level autopsy table; EEEV vs MADV mortality |
| **42132354** | *J Vet Intern Med* 2026;40(3) — EEE in 104 horses, 1979–2017 | Equine case fatality 90% |
| **1417619** | Tully TN, Shane SM, Poston RP, et al. *Avian Dis* 1992;36(3):808–812. DOI 10.2307/1591790 | Emu outbreak: attack rate 76%, CFR 87% |
| **39769082** | Kordowitzki P. *Int J Mol Sci* 2024;25(24):13318. DOI 10.3390/ijms252413318 | VLDLR/ApoER2 receptor biology, W132G, aging hypothesis |
| **40764487** | Alcorn MDH, et al. *Nat Commun* 2025;16:7227. DOI 10.1038/s41467-025-62513-3 | E2 basic patches, heparan sulfate + protein receptors |
| **40774241** | Medina G, et al. *Am J Trop Med Hyg* 2025;113(4):879–882. DOI 10.4269/ajtmh.24-0693 | EEEV lineage I vs MADV lineages II–IV |
| **40305306** | *Emerg Infect Dis* 2025;31(5) — Powassan and EEEV seroprevalence, 2019–2020 | Seroprevalence 1.62% in one endemic county |
| — | Lindsey NP, Martin SW, Staples JE, Fischer M. *MMWR* 2020;69:50–51. DOI 10.15585/mmwr.mm6902a4 | 2019 multistate outbreak numbers |
| — | Strelau KM, et al. *MMWR* 2026;75(16):211–213. DOI 10.15585/mmwr.mm7516a2 | Vermont 2023–24 resurgence; One Health framing |
| — | Roberts K. *JAMA* 2025;334(12):1124. DOI 10.1001/jama.2025.11193, citing Staples JE, Gould CV. *JAMA* 2025;334(6):530–531. DOI 10.1001/jama.2025.9073 | 2024 = 19 cases; 2005–2024 = 193 patients, 94% neuroinvasive, 41% died |

## Appendix C — Explicit gaps for the knowledge base to record as null rather than inferred

Human causal gene, OMIM entry, pathogenic variants, variant classifications, allele frequencies, somatic/germline status, modifier genes, chromosomal abnormalities, inheritance pattern, penetrance, expressivity, anticipation, germline mosaicism, founder effects, consanguinity, carrier frequency, genetic testing of any modality, carrier/newborn/prenatal screening, genetic counselling, pharmacogenomics, prevalence, 5-/10-year survival, DALY/GBD burden estimate, EEE-specific EQ-5D/SF-36/PROMIS scores, host transcriptomic/proteomic/metabolomic/lipidomic/epigenomic data, single-cell and spatial data, CRISPR/RNAi screens, EEE-specific cytokine or chemokine panels, FDA-qualified biomarkers, prognostic molecular biomarkers, any interventional therapeutic trial, any approved human vaccine or antiviral, any pre-/post-exposure prophylaxis, breed predisposition and VBO IDs, host-species NCBI Taxon IDs, HGNC IDs, GO cellular-component IDs, ICD-11 MMS stem code, and an EEEV-specific genome length in nucleotides. Additionally: the SNOMED CT code is **in conflict** between sources (DO 40177004 vs MedGen 417496004/416925005) and must be resolved before loading.

---

Sources:
- [CDC — Clinical Signs of Eastern Equine Encephalitis](https://www.cdc.gov/eastern-equine-encephalitis/hcp/clinical-signs/index.html)
- [CDC — Clinical Testing and Diagnosis for Eastern Equine Encephalitis](https://www.cdc.gov/eastern-equine-encephalitis/hcp/diagnosis-testing/index.html)
- [CDC — Treatment and Prevention of Eastern Equine Encephalitis](https://www.cdc.gov/eastern-equine-encephalitis/hcp/treatment-prevention/index.html)
- [CDC — Guidelines for EEE Virus Surveillance and Control: Human Disease](https://www.cdc.gov/mosquitoes/guidelines/eastern-equine-encephalitis/human-disease.html)
- [CDC — EEE Laboratory Diagnosis and Testing](https://www.cdc.gov/mosquitoes/guidelines/eastern-equine-encephalitis/laboratory-diagnosis-and-testing.html)
- [CDC — EEE Historic Data (2003–2025)](https://www.cdc.gov/eastern-equine-encephalitis/data-maps/historic-data.html)
- [CDC — EEE Current Year Data](https://www.cdc.gov/eastern-equine-encephalitis/data-maps/current-year-data.html)
- [MMWR — Multistate Outbreak of EEE Virus, United States, 2019 (Lindsey et al.)](https://www.cdc.gov/mmwr/volumes/69/wr/mm6902a4.htm)
- [MMWR — Increase in EEE Virus Activity, Vermont, 2023–2024](https://www.cdc.gov/mmwr/volumes/75/wr/mm7516a2.htm)
- [Emerg Infect Dis — Eastern Equine Encephalitis in Children, Massachusetts and New Hampshire, 1970–2010](https://wwwnc.cdc.gov/eid/article/19/2/12-0039)
- [Emerg Infect Dis — Four Human Cases of EEE in Connecticut during a Larger Regional Outbreak, 2019](https://wwwnc.cdc.gov/eid/article/27/8/20-3730_article)
- [Neurol Neuroimmunol Neuroinflamm — EEE and use of IV immunoglobulin therapy and high-dose steroids (PMC7713729)](https://pmc.ncbi.nlm.nih.gov/articles/PMC7713729/)
- [Am J Trop Med Hyg — EEEV Diversity in Massachusetts Patients, 1938–2020 (PMC10397450)](https://pmc.ncbi.nlm.nih.gov/articles/PMC10397450/)
- [Int J Mol Sci — EEEV: The Importance of Metabolism and Aging (PMC11680025)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11680025/)
- [Int J Mol Sci — Modeling Virus-Associated CNS Disease in Non-Human Primates (PMC12295480)](https://pmc.ncbi.nlm.nih.gov/articles/PMC12295480/)
- [Neurol Clin Pract — EEE case series in southern New England (PubMed 34840888)](https://www.pubmed.gov/34840888/)
- [N Engl J Med — Clinical and neuroradiographic manifestations of EEE (PubMed 9197215)](https://www.qxmd.com/r/9197215)
- [JAMA Patient Page — What Is Eastern Equine Encephalitis?](https://jamanetwork.com/journals/jama/fullarticle/2837066)
- [NIH/NIAID — Vaccine for rare but deadly mosquito-borne viruses shows promise in clinical trial (WEVEE phase 1)](https://www.nih.gov/news-events/news-releases/vaccine-rare-deadly-mosquito-borne-viruses-shows-promise-clinical-trial)
- [Lancet Infect Dis WEVEE trial — PMC9329218](https://pmc.ncbi.nlm.nih.gov/articles/PMC9329218)
- [Nature Communications — VLDLR and ApoER2 are receptors for multiple alphaviruses / structural basis for VLDLR recognition by EEEV (PMC11297306)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11297306/)
- [RCSB PDB 8YS4 — EEEV–VLDLR complex (Cao et al.)](https://rcsb.org/structure/8ys4)
- [Nature — RNA viruses can hijack vertebrate microRNAs to suppress innate immunity (Trobaugh et al.)](https://www.doi.org/10.1038/NATURE12869)
- [PLoS Pathog — Cooperativity between the 3′ UTR microRNA binding sites is critical for the virulence of EEEV (PMC6936876)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6936876/)
- [EBI OLS4 — MONDO:0005736](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FMONDO_0005736)
- [NCBI MeSH — Encephalomyelitis, Eastern Equine (D020242)](https://www.ncbi.nlm.nih.gov/mesh/?term=Encephalomyelitis%2C+Eastern+Equine)
- [NCBI MedGen — Eastern equine encephalitis (102258)](https://www.ncbi.nlm.nih.gov/medgen/102258)
- [Disease Ontology — DOID:10841](https://disease-ontology.org/term/DOID:10841)
- [GARD — Eastern equine encephalitis](https://rarediseases.info.nih.gov/diseases/10821/eastern-equine-encephalitis)
- [ViralZone — Alphavirus](https://viralzone.expasy.org/625)
- [ICTV — Family: Togaviridae](https://ictv.global/report/chapter/togaviridae/togaviridae)
- [Merck Veterinary Manual — Equine Arboviral Encephalomyelitis](https://www.merckvetmanual.com/nervous-system/equine-arboviral-encephalomyelitis/equine-arboviral-encephalomyelitis)
- [Merck Veterinary Manual — Eastern Equine Encephalitis Virus in Birds](https://www.merckvetmanual.com/poultry/viral-encephalitides/eastern-equine-encephalitis-in-poultry)
- [AAEP — Eastern & Western Equine Encephalomyelitis Vaccination Guidelines](https://aaep.org/resource/eastern-western-equine-encephalomyelitis/)
- [Avian Dis — Eastern equine encephalitis in a flock of emus (AGRIS record)](https://agris.fao.org/search/en/records/65de5cf70f3e94b9e5ce5982)
- [USGS Field Manual of Wildlife Diseases, ch. 20 — Eastern equine encephalitis](https://webarchive.library.unt.edu/web/20080916060132/http://www.nwhc.usgs.gov/publications/field_manual/chapter_20.pdf)
- [J Med Entomol — Evaluation of a Methoprene Aerial Application for the Control of Culiseta melanura](https://complete.bioone.org/journals/journal-of-medical-entomology/volume-58/issue-6/tjab108/Evaluation-of-a-Methoprene-Aerial-Application-for-the-Control-of/10.1093/jme/tjab108.full)
- [Massachusetts DPH — 2025 Arbovirus Surveillance and Response Plan](https://www.mass.gov/doc/2025-arbovirus-surveillance-and-response-plan/download)
- [Massachusetts — 2019 Aerial Operations Report](https://www.mass.gov/doc/2019-aerial-operations-report/download)
- [Massachusetts — 2024 Mosquito Control Emergency Operations Report](https://www.mass.gov/doc/2024-mosquito-control-emergency-operations-report/download)
- [Massachusetts DPH — State health officials raise risk from EEE to

high in six communities](https://www.mass.gov/news/state-health-officials-raise-risk-from-eee-to-high-in-six-communities)
- [Boston.com — First human case of EEE in Mass. since 2020 prompts warnings and, in one town, a curfew](https://www.boston.com/news/local-news/2024/08/24/first-human-case-of-eee-in-mass-since-2020-prompts-warnings-and-in-one-town-a-curfew/)
- [LOINC 69035-4 — EEE IgG and IgM panel, CSF](https://loinc.org/69035-4)
- [Mayo Clinic Laboratories — Eastern Equine Encephalitis Antibody Panel, IgG and IgM, Spinal Fluid](https://www.mayocliniclabs.com/test-catalog/overview/83917)
- [Georgia DPH — Eastern Equine Encephalitis IgM](https://dph.georgia.gov/node/56351)
- [AAN 2025 abstract — The Clinical and Radiographic Features of EEE: A Single-Center Retrospective Case Series](https://index.mirasmart.com/AAN2025/PDFfiles/AAN2025-005778.html)
- [Medicine (Baltimore) 2024 — Clinical and radiographic features of EEE (PMC11688096)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11688096)
- [PLoS Pathog — Genetic Variation in OAS1 Is a Risk Factor for Initial Infection with West Nile Virus in Man (PMC2642680)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC2642680/)
- [PLoS ONE — Quality of Life and Associated Socio-Clinical Factors after Encephalitis in Children and Adults in England (PMC4114751)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4114751/)
- [Santé publique France / ENCEIF — Functional outcome after infectious encephalitis](https://www.santepubliquefrance.fr/en/node/35766)
- [StatPearls — Eastern Equine Encephalitis (NBK557692)](https://ncbi.nlm.nih.gov/books/NBK557692)
- [CIDRAP — Vermont documents rise in EEE cases in people, horses in 2023-24](https://www.cidrap.umn.edu/eastern-equine-encephalitis/vermont-documents-rise-eastern-equine-encephalitis-cases-people-horses)
- [Yale Medicine — Presence of rare eastern equine encephalitis virus has northeast towns on high alert](https://medicine.yale.edu/news-article/presence-of-rare-eastern-equine-encephalitis-virus-has-northeast-towns-on-high-alert/)
- [Emerg Infect Dis — EEE virus in mosquitoes and their role as bridge vectors (PMC3294553)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3294553)
- [CDC Stacks — Transmission of EEE Virus from an Organ Donor to Three Transplant Recipients](https://stacks.cdc.gov/view/cdc/78286)
- [Am J Trop Med Hyg — EEE Virus in the United States, 2003–2016 (PMC5953388)](https://pmc.ncbi.nlm.nih.gov/articles/PMC5953388)
- [Chiu Lab, Harvard — VLDLR and ApoER2 are receptors for multiple alphaviruses](https://chiulab.med.harvard.edu/publications/vldlr-and-apoer2-are-receptors-multiple-alphaviruses)
- [Harvard Cryo-EM Center — Structural basis for VLDLR recognition by eastern equine encephalitis virus](https://cryoem.hms.harvard.edu/publications/structural-basis-vldlr-recognition-eastern-equine-encephalitis)
- [Infect Med — EEEV: Pathogenesis, immune response, and clinical manifestations (PMC11869868)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11869868/)
- [Viruses — EEEV Complex: Human Disease, Diagnosis and Treatment (PMC13431584)](https://pmc.ncbi.nlm.nih.gov/articles/PMC13431584/)
- [Nature Communications — Three positively charged binding sites on the EEEV E2 glycoprotein](https://doaj.org/article/818c812af68e461aac9f50ceb81425c2)

The report above is complete. Those two notifications are just the timing monitors I used to wait on the retrieval agents expiring — no further content is pending, and all agents have reported back.

**Summary of what the report delivers and where it is thin:**

The entry is anchored on the correct entity — MONDO:0005736, an infectious disease caused by eastern equine encephalitis virus (NCBITaxon:11021), with **no human causal gene and no OMIM entry**, so the Mendelian-genetics sections are explicitly nulled rather than filled with plausible-sounding placeholders.

**Strongest evidence** (verified PMIDs, statistics quoted from retrieved abstracts/full text): national surveillance incidence of 0.03 cases per million (PMID 29557336); the three main clinical series covering paediatric, adult and neuroradiographic phenotypes (PMIDs 23343480, 33172962, 9197215); human brain neuropathology with RNAscope evidence of thalamic/frontal neuronal tropism and a blood–brain-barrier bottleneck (PMID 37339758); the vector hierarchy (PMID 21122215); organ-transplant transmission (PMID 30371754); the only human vaccine trial (PMID 35568049, NCT03879603); and the non-human-primate model review (PMID 40725130).

**Three things worth your attention before loading:**
1. **SNOMED CT conflicts** between sources (DO gives 40177004; MedGen gives 417496004/416925005) — unresolved, flagged.
2. **Ontology gaps** that need curator decisions: no HPO term for "focal neurological deficit," plain "Encephalitis," or plain "Neutrophilia"; no GO term for blood–brain barrier; no NCIT term for insect repellent or VLP vaccine; and the CHEBI search for "DEET" returns a false top hit.
3. **Two likely source errors I declined to propagate**: Kordowitzki's claim that the equine vaccine uses strain TC-83 (a VEEV strain, contradicted by both veterinary sources), and the EEEV row of the NHP review's Table 1 ("most infections are subclinical"), which contradicts that review's own text.

**Genuine retrieval failures**, listed in Appendix C: host omics data of every kind, EEE-specific cytokine panels, the mid-sections of the 2026 *Viruses* review and both 2024 *Nature Communications* receptor papers (bot checks/paywalls), rodent-model detail (two searches were refused by the search tool), OMIA/MGI/IMSR queries, and the 2025–2026 case counts, which live only inside CDC's interactive ArboNET dashboards. The miR-142-3p myeloid-restriction mechanism — arguably the most interesting part of EEEV pathogenesis — is reported from paper titles and DOIs only, since I could not retrieve those abstracts; it is marked as inferred for that reason.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 170 |
| Resolved | 170 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 47 |
| Quoted claims found in source | 20 |
| Quoted claims **not** found in source | 27 |
| Quoted claims with nothing to check against | 3 |
| References weighed for topical relevance | 170 |
| On topic | 106 |
| Off topic | 3 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:21122215` *(abstract only)*: "was the only species to consistently support high virus titers"
  - closest text in source: "melanura mosquitoes were the predominant source of EEEV (83 [68%] of 122 virus isolations) and the only species to support consistently high virus titers required for efficient transmission"
- `PMID:39769082` *(abstract only)*: "the spikes of the E1-E2 heterodimers are responsible for the binding to the receptor"
  - closest text in source: "Interestingly, it has been described that the W132G mutation of the very low-density lipoprotein receptor (VLDLR), the receptor of EEEV, significantly enhanced the VLDLR-mediated cell attachment of EEEV"
- `PMID:37339758` *(abstract only)*: "suggests compartmentalized replication and/or a bottleneck at the blood–brain barrier"
  - closest text in source: "We additionally sequenced RNA from scrapings of historical slides made from brain sections of a patient in the first documented EEE outbreak in humans in 1938"
- `DOI:10.4269/ajtmh.23-0047` *(abstract only)*: "suggests compartmentalized replication and/or a bottleneck at the blood–brain barrier"
  - closest text in source: "We additionally sequenced RNA from scrapings of historical slides made from brain sections of a patient in the first documented EEE outbreak in humans in 1938"
- `PMC:PMC10397450` *(abstract only)*: "suggests compartmentalized replication and/or a bottleneck at the blood–brain barrier"
  - closest text in source: "We additionally sequenced RNA from scrapings of historical slides made from brain sections of a patient in the first documented EEE outbreak in humans in 1938"
- `PMID:39769082` *(abstract only)*: "The EEEV invades host cells upon receptor-mediated endocytosis"
  - closest text in source: "Interestingly, it has been described that the W132G mutation of the very low-density lipoprotein receptor (VLDLR), the receptor of EEEV, significantly enhanced the VLDLR-mediated cell attachment of EEEV"
- `PMID:37339758` *(abstract only)*: "suggests compartmentalized replication and/or a bottleneck at the blood–brain barrier"
  - closest text in source: "We additionally sequenced RNA from scrapings of historical slides made from brain sections of a patient in the first documented EEE outbreak in humans in 1938"
- `PMID:42198751` *(abstract only)*: "produces a stronger inflammatory response than vascular infection"
  - closest text in source: "The data also show that the route of introduction of the pathogen has an impact on the pathology measured, with infection through the brain side eliciting a greater inflammatory outcome than infection through the vascular route"
- `PMID:23343480` *(abstract only)*: "EEEV antigen was found mainly in neurons, in clusters in gray matter, and corresponded to the MRI lesion sites"
  - closest text in source: "Radiographic lesions were found in the basal ganglia, thalami, and cerebral cortex"
- `PMID:37339758` *(abstract only)*: "a potential within-brain tropism for thalamus and frontal lobe"
  - closest text in source: "It is critical to investigate EEEV evolutionary patterns, especially within human hosts, to understand patterns of emergence, host adaptation, and within-host evolution"
- `PMID:37339758` *(abstract only)*: "perivascular and parenchymal inflammatory infiltrates, necrosis, and microglial activation in all cases"
  - Text part not found as substring: 'perivascular and parenchymal inflammatory infiltrates, necrosis, and microglial activation in all cases' (note: only abstract available for PMID:37339758, full text may contain this excerpt)
- `PMID:42157587` *(abstract only)*: "Lesions were confined to the CNS (polioencephalomyelitis and meningitis)"
  - closest text in source: "The histologic alterations were confined to the CNS and were moderate-to-marked, multifocal, lymphocytic polioencephalomyelitis and meningitis, with satellitosis, neuronal necrosis, neuronophagia, and glial nodules."
- `PMID:42515544` *(abstract only)*: "severe edema and congestion of the brain **and cord**, with maximum changes in the brain stem"
  - closest text in source: "Although rare, human infections caused by these viruses can lead to febrile illness that may progress to severe encephalitis, for which there are no vaccines for prevention and no specific therapeutics for treatment"
- `PMID:42515544` *(abstract only)*: "patchy necrosis in the substantia nigra, basal ganglia, basal forebrain, thalamus"
  - Text part not found as substring: 'patchy necrosis in the substantia nigra, basal ganglia, basal forebrain, thalamus' (note: only abstract available for PMID:42515544, full text may contain this excerpt)
- `PMID:23343480` *(abstract only)*: "EEEV antigen … in clusters in gray matter"
  - Text part not found as substring: 'EEEV antigen … in clusters in gray matter' (note: only abstract available for PMID:23343480, full text may contain this excerpt)
- `PMID:33172962` *(abstract only)*: "T2-FLAIR hyperintensity in the bilateral basal ganglia, thalami, and mesial temporal lobes"
  - closest text in source: "Affected neuroanatomic regions included the basal ganglia (n = 9/17), thalamus (n = 7/17), and mesial temporal lobe (n = 7/17)"
- `PMID:39769082` *(abstract only)*: "the detection of viral RNA in the absence of IgM antibodies is recommended as it indicates a recent EEEV infection"
  - closest text in source: "Age is one of several predictors that can impact the outcome of EEEV infection; juvenile animals appear to be particularly vulnerable to severe disease"
- `PMID:23343480` *(abstract only)*: "best seen on FLAIR, diffusion-weighted imaging, and post-gadolinium T1, and were more evident on MRI than CT"
  - Text part not found as substring: 'best seen on FLAIR, diffusion-weighted imaging, and post-gadolinium T1, and were more evident on MRI than CT' (note: only abstract available for PMID:23343480, full text may contain this excerpt)
- `PMID:40725130` *(abstract only)*: "Historically, diagnosis has relied on brain biopsy, but thankfully, modern next-generation sequencing of serum and cerebrospinal fluid (CSF) is diagnostic"
  - closest text in source: "First, because brain biopsies are rarely necessary to diagnose viral-associated neurological disorders, antemortem tissue samples are not readily available for study and human pathological studies must rely on end-stage, postmortem evaluations"
- `PMID:9197215` *(abstract only)*: "distinguishes this illness from herpes simplex encephalitis"
  - closest text in source: "The characteristic early involvement of the basal ganglia and thalami distinguish this illness from herpes simplex encephalitis"
- `PMID:40305306` *(abstract only)*: "investigating higher-prevalence areas for transfusion and transplant risk"
  - closest text in source: "Although seroprevalence estimates in sampled areas were generally low, additional investigation of higher-prevalence areas could inform risk for transmission from asymptomatic blood and organ donors."
- `PMID:42191354` *(abstract only)*: "peaks at noon and is lowest at midnight"
  - closest text in source: "Abundance was highest at noon, diminished to nil at midnight, and increased by noon the following day"
- `PMID:23343480` *(abstract only)*: "No patient had intraventricular drainage or decompressive craniectomy"
  - Text part not found as substring: 'No patient had intraventricular drainage or decompressive craniectomy' (note: only abstract available for PMID:23343480, full text may contain this excerpt)
- `PMID:39969305` *(abstract only)*: "recovered with MRI abnormalities resolved"
  - closest text in source: "Two patients were discharged to rehabilitation facilities, one patient recovered fully with resolution of magnetic resonance imaging abnormalities at follow-up, and one patient experienced a fatal outcome after the family opted to withdraw care due to a poor prognosis"
- `PMID:39769082` *(abstract only)*: "an inactivated, concentrated, adjuvanted, tissue culture origin equine encephalomyelitis virus made with strain **TC-83**"
  - closest text in source: "The aim of this piece is to shed light on the intricate relationship between human metabolism and the Eastern equine encephalitis virus."
- `DOI:10.64898/2026.09.14.751423` *(abstract only)*: "despite negligible neutralizing antibody titers"
  - closest text in source: "However, previous studies have shown weak or undetectable MADV-neutralizing antibody responses in equids and humans immunized with inactivated NA EEEV vaccines, and whether protection can occur despite these limited neutralizing antibody responses remains unknown"
- `PMID:40764487` *(abstract only)*: "reduces disease in mice"
  - Text part not found as substring: 'reduces disease in mice' (note: only abstract available for PMID:40764487, full text may contain this excerpt)

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:40885807` (1 mention) - Application of a comprehensive approach to pathogen screening in a stowaway rat on an airplane.
  - shared terms: host, viral
- `PMID:29256869` (1 mention) - Nanotribological behavior of a single silver nanowire on graphite.
  - shared terms: none
- `PMC:PMC7149415` (3 mentions) - Comparative Genomics Reveals Pathogenicity-Related Loci in Shewanella algae.
  - shared terms: host

Weighed against this report's own most characteristic terms: `encephalitis`, `eeev`, `equine`, `eee`, `eastern`, `virus`, `disease`, `human`, `infection`, `read`, `returned`, `patient`, `clinical`, `state`, `abstract`, `host`, `note`, `days`, `age`, `viral`.

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.3201/eid1612.100640`: "was the only species to consistently support high virus titers"
  - Reference resolved but exposes no abstract or full text to search
- `DOI:10.1038/s41467-024-51293-x`: "the W132G variant of VLDLR could be identified in human genome and SNP sequences"
  - Reference resolved but exposes no abstract or full text to search
- `DOI:10.1038/s41467-024-51293-x`: "at three different sites A, B and C through its membrane-distal LDLR class A (LA) repeats"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 158 |
| Resolved | 152 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 6 |
| Terms whose name was checked | 135 |
| Terms named correctly | 114 |
| Terms named as a **different** term | 7 |
| Terms whose name is worth a second look | 14 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0005736` (11 mentions) - the report calls it "disease"; MONDO calls it **eastern equine encephalitis**
- `MONDO:0006009` (5 mentions) - the report calls it "its definition: "Encephalitis resulting from viral infection", "viral encephalitis", "parent, viral encephalitis"; MONDO calls it **viral encephalitis**
- `NCBITaxon:11021` (7 mentions) - the report calls it "Togaviridae"; NCBITaxon calls it **Eastern equine encephalitis virus**
- `HP:0001285` (2 mentions) - the report calls it "spastic tetraparesis", "Spastic tetraparesis — ⚠️ OLS4 facet data gave conflicting obsolescence status; verify"; HP calls it **Spastic tetraparesis**
- `UBERON:0000955` (2 mentions) - the report calls it "brain", "Primary organ: brain"; UBERON calls it **brain**
- `CHEBI:28212` (3 mentions) - the report calls it "DEET"; CHEBI calls it **deethylatrazine**
- `DOID:10841` (8 mentions) - the report calls it "Disease Ontology"; DOID calls it **Eastern equine encephalitis**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0001298` (3 mentions) - the report calls it "encephalopathy", "Encephalopathy / altered mentation"; HP calls it **Encephalopathy**
- `HP:0031179` (3 mentions) - the report calls it "nuchal rigidity", "Nuchal rigidity / meningismus"; HP calls it **Nuchal rigidity**
- `HP:0001974` (3 mentions) - the report calls it "leukocytosis", "Increased total leukocyte count"; HP calls it **Increased total leukocyte count**, and lists "Leukocytosis" among its other names
- `HP:0410258` (2 mentions) - the report calls it "neutrophilia"; HP calls it **Neutrophilia in absence of infection**
- `HP:0002922` (3 mentions) - the report calls it "increased CSF protein", "Increased CSF protein concentration"; HP calls it **Increased CSF protein concentration**, and lists "Increased CSF protein" among its other names
- `HP:0010663` (3 mentions) - the report calls it "abnormality of the thalamus", "Abnormal thalamus morphology"; HP calls it **Abnormal thalamus morphology**, and lists "Abnormality of the thalamus" among its other names
- `HP:0011897` (4 mentions) - the report calls it "Peripheral neutrophilia"; HP calls it **Increased total neutrophil count**, and lists "Neutrophilia" among its other names
- `NCIT:C121366` (1 mention) - the report calls it "corticosteroid therapy"; NCIT calls it **Intraarticular Corticosteroid Therapy**
- `NCIT:C133348` (1 mention) - the report calls it "plasma exchange"; NCIT calls it **Therapeutic Exchange Plasma**
- `UBERON:0001897` (3 mentions) - the report calls it "thalamus"; UBERON calls it **dorsal plus ventral thalamus**, and lists "thalamus" among its other names
- `GO:0046718` (5 mentions) - the report calls it "viral entry into host cell", "symbiont entry into host cell", "symbiont/viral entry into host cell"; GO calls it **symbiont entry into host cell**
- `CHEBI:6888` (3 mentions) - the report calls it "methylprednisolone"; CHEBI calls it **6alpha-methylprednisolone**, and lists "methylprednisolone" among its other names
- `HP:0002373` (2 mentions) - the report calls it "Febrile seizure, age-qualified"; HP calls it **Febrile seizure (within the age range of 3 months to 6 years)**, and lists "Febrile seizures" among its other names
- `DOID:936` (1 mention) - the report calls it "Parents:** is_a brain disease"; DOID calls it **brain disease**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0006009` - called "its definition: "Encephalitis resulting from viral infection", "viral encephalitis", "parent, viral encephalitis"
- `HP:0001945` - called "fever", "Fever"
- `HP:0002315` - called "headache", "Headache"
- `HP:0001250` - called "seizure", "Seizure"
- `HP:0001298` - called "encephalopathy", "Encephalopathy / altered mentation"
- `HP:0001259` - called "coma", "Coma"
- `HP:0001287` - called "meningitis", "Meningitis"
- `HP:0031179` - called "nuchal rigidity", "Nuchal rigidity / meningismus"
- `HP:0000613` - called "photophobia", "Photophobia"
- `HP:0003326` - called "myalgia", "Myalgia"
- `HP:0001269` - called "hemiparesis", "Hemiparesis"
- `HP:0001285` - called "spastic tetraparesis", "Spastic tetraparesis — ⚠️ OLS4 facet data gave conflicting obsolescence status; verify"
- `HP:0006824` - called "cranial nerve paralysis", "Cranial nerve paralysis"
- `HP:0100543` - called "cognitive impairment", "Cognitive impairment"
- `HP:0002381` - called "aphasia", "Aphasia"
- `HP:0002353` - called "abnormal EEG", "EEG abnormality"
- `HP:0002181` - called "cerebral edema", "Cerebral edema"
- `HP:0002902` - called "hyponatremia", "Hyponatremia"
- `HP:0001974` - called "leukocytosis", "Increased total leukocyte count"
- `HP:0002922` - called "increased CSF protein", "Increased CSF protein concentration"
- `HP:0001254` - called "lethargy", "Lethargy"
- `HP:0000737` - called "irritability", "Irritability"
- `HP:0001337` - called "tremor", "Tremor"
- `HP:0002134` - called "abnormal basal ganglia morphology", "Abnormal basal ganglia morphology"
- `HP:0010663` - called "abnormality of the thalamus", "Abnormal thalamus morphology"
- `HP:0002133` - called "status epilepticus", "Status epilepticus"
- `HP:0001249` - called "intellectual disability", "Intellectual disability"
- `HP:0000751` - called "personality change", "Personality changes"
- `HP:0003470` - called "paralysis", "Paralysis"
- `HP:0002878` - called "respiratory failure", "Respiratory failure"
- `HP:0012747` - called "abnormal brainstem MRI signal intensity", "Abnormal brainstem MRI signal intensity"
- `UBERON:0000955` - called "brain", "Primary organ: brain"
- `UBERON:0002420` - called "basal ganglion", "Basal ganglion"
- `UBERON:0001871` - called "temporal lobe", "Temporal lobe"
- `UBERON:0000956` - called "cerebral cortex", "Cerebral cortex"
- `UBERON:0001891` - called "midbrain", "Midbrain"
- `UBERON:0000988` - called "pons", "Pons"
- `UBERON:0002298` - called "brainstem", "Brainstem"
- `UBERON:0001359` - called "cerebrospinal fluid", "Cerebrospinal fluid"
- `UBERON:0002038` - called "substantia nigra", "Substantia nigra"
- `UBERON:0001873` - called "caudate nucleus", "Caudate nucleus"
- `UBERON:0001874` - called "putamen", "Putamen"
- `UBERON:0001875` - called "globus pallidus", "Globus pallidus"
- `UBERON:0001869` - called "cerebral hemisphere", "Cerebral hemisphere"
- `UBERON:0002020` - called "gray matter", "Gray matter"
- `UBERON:0000178` - called "blood", "Blood"
- `GO:0046718` - called "viral entry into host cell", "symbiont entry into host cell", "symbiont/viral entry into host cell"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `ICD10CM`, `ORPHA`, `ICD9CM`, `SNOMEDCT_US_2025_09_01`, `UMLS_CUI`, `GARD`.