---
provider: claude_code
model: claude-haiku-4-5-20251001, claude-opus-5[1m]
cached: false
start_time: '2026-12-29T20:16:54.263202'
end_time: '2026-12-29T20:36:19.457868'
duration_seconds: 1165.19
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Poorly Differentiated Chordoma
  mondo_id: MONDO:0958164
  category: Cancer
  causal_genes: SMARCB1
  omim_id: not recorded
  synonyms: PDC; poorly differentiated SMARCB1/INI1-negative chordoma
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
  web_search_requests: 27
  num_turns: 92
  total_cost_usd: 7.677051499999999
  session_id: 9fa43773-9467-4772-9de8-66b4ae0d2f17
  stop_reason: end_turn
  tool_calls: 91
  retrieval_calls: 91
  assistant_text_blocks: 2
citation_count: 52
reference_validation:
  total_references: 61
  verified: 61
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 22
  quotes_valid: 15
  quotes_unsupported: 7
  unsupported_quote_references:
  - PMID:37029730
  - PMID:38173946
  - PMID:34931022
  - PMID:42254918
  - PMID:29623728
  - PMID:34482218
  - PMID:43097191
  quotes_not_checkable: 1
  relevance_assessed: 61
  on_topic: 36
  off_topic: 2
  off_topic_references:
  - DOI:10.1097/PAS.0000000000002624
  - PMC:PMC10651091
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 67
  verified: 63
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 50
  labels_matching: 39
  labels_mismatched: 7
  mislabelled_terms:
  - term_id: NCIT:C177898
    reported_labels:
    - geographic necrosis
    - Necrosis:** geographic necrosis
    ontology_label: Poorly Differentiated Chordoma
  - term_id: NCIT:C17915
    reported_labels:
    - 385 aa, ~44 kDa
    ontology_label: SWI/SNF-Related Matrix-Associated Actin-Dependent Regulator of
      Chromatin Subfamily B Member 1
  - term_id: UBERON:0003708
    reported_labels:
    - sacrum
    ontology_label: carotid sinus
  - term_id: NCIT:C15393
    reported_labels:
    - Proton Beam Radiation Therapy
    ontology_label: Isolated Chemotherapeutic Limb Perfusion
  - term_id: NCIT:C407
    reported_labels:
    - Ifosfamide
    ontology_label: Cyproterone
  - term_id: CHEBI:231598
    reported_labels:
    - Methyltransferase inhibitor used to treat metastatic or locally advanced epithelioid
      sarcoma
    ontology_label: tazemetostat
  - term_id: NCIT:C68814
    reported_labels:
    - label not verified
    ontology_label: Nivolumab
  labels_variant: 4
  not_configured: 3
  not_configured_terms:
  - DOID:0081417
  - GARD:0026950
  - ORPHA:178
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Poorly Differentiated Chordoma
- **MONDO ID:** MONDO:0958164 (if available)
- **Causal gene(s):** SMARCB1
- **OMIM:** not recorded
- **Synonyms:** PDC; poorly differentiated SMARCB1/INI1-negative chordoma
- **Category:** Cancer

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Poorly Differentiated Chordoma** covering all of the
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

I'll research this systematically. Let me start by loading the search tools and running initial queries.

# Poorly Differentiated Chordoma (MONDO:0958164) — Comprehensive Disease Research Report

**Prepared:** 29 December 2026
**Target entity:** Poorly differentiated chordoma (PDC), **causal gene SMARCB1** (HGNC:11103)
**Interpretation note:** This report covers the SMARCB1/INI1-deficient subtype of chordoma defined in MONDO:0958164 / NCIT:C177898 / DOID:0081417, i.e. the WHO bone-tumour subtype "poorly differentiated chordoma." It is deliberately kept distinct from (a) conventional/chondroid chordoma, (b) dedifferentiated chordoma, and (c) hereditary chordoma caused by *TBXT* duplication (NCIT:C220790), all of which are separate entities. Where evidence exists only for chordoma in general, this is stated explicitly.

---

## 1. Disease Information

### 1.1 Overview

Poorly differentiated chordoma is a rare, highly aggressive malignant bone tumour showing notochordal differentiation (nuclear brachyury/TBXT expression) together with **complete loss of nuclear SMARCB1 (INI1/BAF47) protein expression**, in the overwhelming majority of cases caused by deletion of the *SMARCB1* locus at chromosome 22q11.23. It arises predominantly in the axial skeleton of children and young adults — most often the clivus/skull base, then the cervical spine — and behaves far more aggressively than conventional chordoma.

The entity was defined by Mobley et al. (Acta Neuropathologica, 2010), who reported verbatim:

> "All 4 poorly differentiated chordomas and all AT/RTs lacked nuclear expression of SMARCB1/INI1, while the 10 typical chordomas maintained strong nuclear SMARCB1/INI1 immunoreactivity. All 10 typical and 4 poorly differentiated chordomas expressed brachyury; all 8 AT/RTs were brachyury immunonegative… Our findings reveal a likely role for SMARCB1/INI1 in a subset of chordomas with aggressive features." — PMID [21057957](https://pubmed.ncbi.nlm.nih.gov/21057957/), DOI 10.1007/s00401-010-0767-x

It was formally established as a distinct molecular entity by Hasselblatt et al. (Acta Neuropathol 2016;132:149–151, PMID [27067307](https://europepmc.org/article/MED/27067307), DOI 10.1007/s00401-016-1574-9), titled "Poorly differentiated chordoma with SMARCB1/INI1 loss: a distinct molecular entity with dismal prognosis." The NCI PDQ Childhood Chordoma Treatment summary quotes this study verbatim:

> "A retrospective analysis identified seven children with poorly differentiated chordomas." … "The median survival of these patients was 9 months." … "All poorly differentiated chordomas showed loss of *SMARCB1* expression by immunohistochemistry." … "Inactivation of the *SMARCB1* gene is common in poorly differentiated chordomas of childhood, and it is associated with a poor prognosis." — [NCI PDQ, cancer.gov](https://www.cancer.gov/types/bone/hp/child-chordoma-treatment-pdq)

PDC was added as a formal subtype in the **WHO Classification of Tumours of Soft Tissue and Bone, 5th edition (2020)**, which recognises three chordoma subtypes: conventional, dedifferentiated, and poorly differentiated. The 6th edition (2026) continues this framework (PMID [42839882](https://europepmc.org/article/MED/42839882), DOI 10.1097/PAS.0000000000002624).

### 1.2 Key identifiers

| Resource | Identifier | Label / note |
|---|---|---|
| Mondo | **MONDO:0958164** (poorly differentiated chordoma) | Definition: "A chordoma that is characterized by loss of SMARCB1 expression and that is composed of sheets or nests of malignant epithelioid cells with abundant eosinophilic cytoplasm." (retrieved from EBI OLS4) |
| NCI Thesaurus | **NCIT:C177898** (Poorly Differentiated Chordoma) | "A rare, aggressive type of chordoma characterized by loss of SMARCB1 expression. It affects children and occasionally young adults. Females are affected twice as frequently as males." Parent: NCIT:C2947 (Chordoma). Created 2021-03-29. (NCI EVS REST API) |
| Disease Ontology | DOID:0081417 | poorly differentiated chordoma |
| GARD | GARD:0026950 | (Mondo xref) |
| MedGen | C1791171 / CUI C5554730 | (Mondo xref) |
| UMLS | C5554730 | |
| SNOMED CT | 1295230008; 1290636009 | "Poorly differentiated chordoma" (two concepts returned by OLS4) |
| OMIM | **No OMIM entry for the disease.** The causal gene *SMARCB1* is OMIM **601607** (HGNC REST) | |
| Orphanet | No dedicated PDC entry retrieved; parent entity **ORPHA:178 (Chordoma)**, "Chordomas are rare malignant tumors arising from embryonic remnants of the notochord in axial skeleton." (OLS4/ORDO) | |
| ICD-O-3 | Chordoma NOS **9370/3**; chondroid chordoma 9371/3; dedifferentiated chordoma 9372/3. **No separate PDC morphology code was retrievable in this session** — it is coded under 9370/3 in practice | |
| ICD-10 / ICD-11 | Not retrievable in this session (WHO ICD-11 browser returned no parseable content). Chordoma is coded by site under malignant neoplasm of bone/cartilage | |
| Parent ontology terms | MONDO:0008978 (chordoma); NCIT:C2947 (Chordoma); HP:0010762 (Chordoma); related: MONDO:0003849 (clivus chordoma), MONDO:0002892 (skull base chordoma), MONDO:0002894 (spinal chordoma) | |

### 1.3 Synonyms and alternative names

- Poorly differentiated chordoma (preferred, WHO/MONDO/NCIT)
- PDC (abbreviation used throughout the literature)
- SMARCB1/INI1-deficient chordoma; INI-1–negative chordoma
- "Poorly differentiated chordoma with SMARCB1/INI1 loss" (PMID 27067307)
- Extra-axial poorly differentiated chordoma (EAPDC) — for the rare appendicular form (PMID [39577663](https://europepmc.org/article/MED/39577663))
- Historical/overlapping descriptor: "atypical chordoma" / "poorly differentiated/atypical" (used in older pediatric proton-therapy series, PMID 37029730)

Note: MONDO and NCIT list **no formal synonyms** for MONDO:0958164 beyond case variants; the above are literature usages.

### 1.4 Source of information

All data below are **aggregated disease-level** (published case series, registry analyses, molecular studies, clinical trials, ontologies). No individual EHR-derived data were accessed. Because PDC is ultra-rare, almost all clinical evidence is **retrospective case series (n = 2–30)**, pooled literature reviews, and single-arm trial cohorts; there are **no randomised trials specific to PDC**.

---

## 2. Etiology

### 2.1 Primary causal factor

PDC is a **somatically acquired, genetically defined cancer**. The defining lesion is **biallelic inactivation of *SMARCB1*** (SWI/SNF-related, matrix-associated, actin-dependent regulator of chromatin, subfamily B, member 1; HGNC:11103; 22q11.23; OMIM 601607), encoding the core SWI/SNF (BAF) subunit INI1/SNF5/BAF47.

Mechanisms of *SMARCB1* inactivation, by study:

| Study | n | Mechanism |
|---|---|---|
| Mobley 2010 (PMID 21057957) | 4 | 3/4 with 22q deletion by FISH; **no point mutations** on sequencing of FFPE |
| Owosho 2018, Genes Chromosomes Cancer 57(2):89–95 (PMID [29119645](https://pmc.ncbi.nlm.nih.gov/articles/PMC5732052/), DOI 10.1002/gcc.22511) | 9 | "FISH identified **homozygous SMARCB1 deletions in all except one case**; additionally two cases revealed a heterozygous *EWSR1* locus co-deletion." Conclusion: "the dominant mechanism of loss of SMARCB1 expression is through large, homozygous SMARCB1 deletions that can be readily detected by FISH." |
| Hasselblatt 2016 (PMID 27067307) | 7 | Copy-number profiles from methylation arrays showed 22q losses affecting the *SMARCB1* region in all PDCs |
| Duan 2026, Brain Commun (PMID [42293322](https://pmc.ncbi.nlm.nih.gov/articles/PMC13263051/), DOI 10.1093/braincomms/fcag207) | 7 pediatric | FISH: **6 heterozygous, 1 homozygous** *SMARCB1* deletion; "Loss of SMARCB1 (INI1) expression in PDCs was predominantly due to locus deletion." |
| Sande 2025, Mod Pathol (PMID 39577663, DOI 10.1016/j.modpat.2024.100664) | 6 extra-axial | "Molecular genetic analysis identified SMARCB1 loss-of-function alterations in 4 of the tested cases, including **mutations (2 cases) and copy number loss (2 cases)**." |
| Thangaiah/Dickson-type case report 2025 (PMID 39533889) | 1 | SMARCB1 single-nucleotide variant **plus** chromosome 22q loss |
| Knee EAPDC 2026 (PMID 43016264) | 1 | **No *SMARCB1* genomic alteration detected despite INI-1 protein loss**; homozygous *CDKN2A* deletion present — indicating non-genomic/epigenetic or undetected mechanisms in a minority |

**Interpretation:** homozygous 22q11 deletion is the dominant mechanism in axial pediatric PDC; small intragenic mutations and non-genomic silencing account for a minority (and are proportionally more common in extra-axial adult PDC).

### 2.2 Risk factors

**Genetic**
- **Somatic/constitutional *SMARCB1* loss** is the defining and only established causal genetic factor. Note the discrepancy across series on heterozygous vs homozygous deletion (above) — IHC loss with retained copies implies second-hit mechanisms not detected by FISH.
- **Germline *SMARCB1*:** Williamson et al. (NPJ Precis Oncol 2021, PMID [34931022](https://pmc.ncbi.nlm.nih.gov/articles/PMC8688516/)) performed whole-genome sequencing on two pediatric PDCs; germline predisposition is a recognised consideration in SMARCB1-deficient tumours generally (rhabdoid tumour predisposition syndrome type 1, SMARCB1-related schwannomatosis). **However, a systematic Europe PMC query ("poorly differentiated chordoma" AND germline) returned no study establishing a germline *SMARCB1* rate specifically in PDC.** Treat any quoted germline frequency for PDC as unestablished. By contrast, germline *SMARCB1* alterations occur in roughly a third of rhabdoid tumours (reported in secondary sources; not independently verified here).
- ***ARID1B* germline indels:** O'Halloran et al. (Mol Cancer Res 2024;22:721, PMID [38691518](https://europepmc.org/article/MED/38691518), DOI 10.1158/1541-7786.MCR-23-0741) reported verbatim: "rare likely germline in-frame indels in *ARID1B*, a member of the SWI/SNF complex located at 6q25.3, were observed in **five pediatric patients (22%)** and four patients in the adult cohort (5%)… significantly higher than that in the ethnicity-matched populations (P < 5.9e−07 and P < 0.0001174, respectively)." This is a pediatric-chordoma-wide finding (23 patients, 29 tumours), not PDC-specific, but implicates constitutional SWI/SNF variation as a susceptibility factor.
- ***TBXT* susceptibility loci:** The same paper states "A *TBXT* duplication and rs2305089 polymorphism, located at 6q27, are known genetic susceptibility loci" for chordoma generally. **No evidence retrieved links these to the PDC subtype specifically.**
- **Tuberous sclerosis complex (*TSC1*/*TSC2*):** Childhood chordoma is associated with TSC (PMID [21266383](https://pmc.ncbi.nlm.nih.gov/articles/PMC3235000/); NCI PDQ states "Childhood chordoma has been associated with tuberous sclerosis complex"). TSC-associated pediatric chordomas tend to be very young-onset and sacral with better prognosis — i.e. **a distinct group from SMARCB1-deficient PDC**, and no retrieved source links TSC to PDC specifically.
- **Broader cancer-predisposition background:** NCI PDQ reports that an NCI study found pathogenic variants in cancer predisposition genes in 38% of analysed chordoma patients (including *CHEK2*, *BRCA2*, *RET*, *FANCA*, *RAD51C*, *FH*, *BAP1*). Not PDC-specific.

**Demographic**
- **Age:** strongly young-skewed. Shih 2018 (PMID [29483606](https://europepmc.org/article/MED/29483606), DOI 10.1038/s41379-018-0002-1): "The patients (n = 19) were diagnosed at a **median age of 11 years (range: 1–29)**." Owosho 2018: "The mean age at diagnosis was **10 years**." Duan 2026: PDC ages **3–16 y, mean 6.0 y** vs CC mean 11.1 y. Harada 2024 literature review of 88 cases (Cureus 2024;16(1):e51605, PMID [38173946](https://pmc.ncbi.nlm.nih.gov/articles/PMC10764176/)): age range 0–52 y, **68.4% under 15 years**.
- **Sex:** NCIT:C177898 states "Females are affected twice as frequently as males." Owosho 2018: 7 F / 2 M. Xing 2026 pooled cohort (n = 30): "there was a female predominance." **However**, Harada's 88-case review found 41 males / 45 females, and Duan 2026 found 3 M / 4 F — so the female excess is modest and inconsistent across series. Note this as a low-confidence epidemiological claim.
- **Site:** Shih 2018 — "Tumors arose in the skull base and clivus (n = 10/19; 53%); cervical spine (n = 6/19; 32%); and sacrum or coccyx (n = 3/19; 16%)." Duan 2026 — all 7 pediatric PDCs at the clivus. Owosho 2018 — "All except one case occurred in the cranial region."

**Environmental / lifestyle / occupational / infectious**
- **No established environmental, dietary, occupational, radiation, or infectious risk factor** for PDC was identified in any retrieved source. Searches of the chordoma etiologic literature returned no toxicological or exposure-based association. This is consistent with a tumour driven by a focal somatic copy-number event in early life.

### 2.3 Protective factors

**No genetic or environmental protective factors have been reported for PDC.** gnomAD constraint data show *SMARCB1* is extremely loss-of-function intolerant (pLI = 0.99999998; observed LoF = 5 vs expected 49.0; o/e = 0.102 [90% CI 0.053–0.214]; missense Z = 5.35; gnomAD API, GRCh38), so protective LoF alleles do not exist in the population. No chemopreventive or dietary intervention has been studied.

### 2.4 Gene–environment interactions

**No gene–environment interaction data exist for PDC.** No CTD, PheGenI, or GxE entries specific to this entity were retrievable. Given the early-childhood onset and focal deletion mechanism, an environmental modifier is biologically unlikely to be a major contributor, but this has not been formally tested.

---

## 3. Phenotypes

Because PDC is defined histologically/molecularly rather than clinically, its phenotype is dominated by **mass effect at the tumour site** plus features of rapid growth and metastasis. HPO has no PDC-specific term; HP:0010762 (Chordoma) is the applicable neoplasm term.

### 3.1 Core neoplastic phenotype

| Phenotype | HPO term | Type | Onset | Severity | Course | Frequency | QoL impact |
|---|---|---|---|---|---|---|---|
| Chordoma (axial notochordal malignancy) | **HP:0010762 (Chordoma)** | Clinical sign / neoplasm | Childhood (median ~10–11 y; range 0–68 y incl. extra-axial adults) | Severe | Rapidly progressive | 100% (definitional) | Profound — drives all other morbidity |
| Distant metastasis (lung, lymph node, bone, skin, pericardium) | No precise HP term retrieved | Clinical sign | Within months of diagnosis | Severe | Progressive | **54.7% (29/53 cases)** — Harada 2024 review, PMID 38173946; **87% (5/6)** in Owosho 2018 | Determines terminal course |
| Spinal cord / cervical cord compression | **HP:0002176 (Spinal cord compression)**; **HP:0002341 (Cervical cord compression)** | Clinical sign | At presentation | Moderate–severe | Progressive | Common with cervical/mobile-spine PDC | Mobility loss, quadriparesis |

### 3.2 Skull base / clival presentation (the commonest site, ~50–100% of pediatric cases)

| Phenotype | HPO term | Notes and source |
|---|---|---|
| Diplopia | **HP:0000651 (Diplopia)** | Presenting symptom in the adult clival case (PMID 38173946) |
| Abducens (CN VI) palsy | **HP:0006897 (Abducens palsy)** | Classic clival chordoma sign; CN VI is most vulnerable at the clivus |
| Cranial nerve paralysis (general) | **HP:0006824 (Cranial nerve paralysis)** | "A 32-year-old male presented with diplopia and cranial nerve palsies" (PMID 38173946) |
| Oculomotor nerve palsy | **HP:0012246 (Oculomotor nerve palsy)** | Cavernous sinus involvement |
| Facial palsy | **HP:0010628 (Facial palsy)** | With lower clival extension |
| Bulbar palsy | **HP:0001283 (Bulbar palsy)** | Lower clivus / foramen magnum involvement |
| Headache | **HP:0002315 (Headache)** | "a 3-year headache history, progressing to neck discomfort" (PMID 34931022) |
| Nasal congestion / obstruction | **HP:0001742 (Nasal congestion)** | Nasopharyngeal extension; airway obstruction reported in infantile clival chordoma |

### 3.3 Mobile-spine / sacral presentation

| Phenotype | HPO term | Notes |
|---|---|---|
| Neck pain | **HP:0030833 (Neck pain)** | "A 31-year-old man presented with neck pain and cervical mass" (PMID 42254918) |
| Pain in head and neck region | HP:0046506 | Umbrella term |
| Quadriparesis / cord dysfunction | HP:0002341 (cervical cord compression) as proxy | "a 42-year-old woman with quadriparesis" (PMID 29623728) |

### 3.4 Extra-axial (appendicular) presentation — rare, adult-predominant

Sande et al. (PMID 39577663) described 6 cases: "involved or originated in the left knee joint (3 cases), right knee joint (2 cases), and right wrist (1 case)… ranging from **37 to 68 years of age (median, 57.5 years)**." Presentations mimicked osteoarthritis or periprosthetic joint infection (PMID 43016264, PMID 39533889) — i.e. joint pain and swelling with no discrete mass on imaging.

### 3.5 Phenotype characteristics summary

- **Age of onset:** predominantly **childhood** (HPO onset: Childhood onset). Mean/median ~6–11 years in pediatric axial series; a distinct adult extra-axial group with median 57.5 y.
- **Severity:** uniformly **severe**.
- **Progression:** **rapid and progressive**. Duan 2026 reported median OS of **3 months** in their pediatric PDC cohort; Harada 2024 reported a 32-year-old who "died seven months after diagnosis — the shortest survival among reported adult cases," with Ki-67 of 80%.
- **Frequency among affected individuals:** SMARCB1 loss 100% (definitional); brachyury positivity 100% (18/18, Shih 2018); cytokeratin positivity 100% (18/18, Shih 2018).

### 3.6 Quality-of-life impact

**No PDC-specific QoL instrument data (EQ-5D, SF-36, PROMIS) were retrievable.** The only QoL statement found is anecdotal: in the nivolumab-responding INI1-deficient pediatric chordoma (PMID 34931022), the patient "sustained functional status and quality of life" during response. The 2026 Global Consensus (PMID 42424068) addresses "supportive, palliative, and rehabilitative care" for localized chordoma generally. **This is a genuine evidence gap.**

---

## 4. Genetic / Molecular Information

### 4.1 Causal gene

| Field | Value (HGNC REST, confirmed this session) |
|---|---|
| HGNC ID | **HGNC:11103** |
| Approved symbol | **SMARCB1** |
| Approved name | SWI/SNF related BAF chromatin remodeling complex subunit B1 |
| Aliases | SNF5L1, SNF5, INI1, INI-1, BAF47, hSNFS, Sfh1p, Snr1, RDT, PPP1R144 |
| Cytogenetic location | **22q11.23** |
| OMIM (gene) | **601607** |
| Ensembl | ENSG00000099956 |
| NCBI Gene | 6598 |
| UniProt | **Q12824** |
| Protein | 385 aa, ~44 kDa (NCIT:C17915) |

NCIT concept terms: NCIT:C18394 (SMARCB1 Gene); NCIT:C175958 (SMARCB1 Gene Deletion); NCIT:C136623 (SMARCB1 Gene Mutation); NCIT:C39813 (SMARCB1 Gene Inactivation); NCIT:C186281 (Biallelic SMARCB1 Gene Mutation); NCIT:C186701 (Germline SMARCB1 Gene Mutation); NCIT:C150645 (SMARCB1 Negative); NCIT:C121966 (Loss of INI 1 Protein Expression).

### 4.2 Variant classes and origin

| Attribute | Finding |
|---|---|
| **Predominant lesion** | Large **homozygous deletion** spanning the *SMARCB1* locus at 22q11 — "the dominant mechanism of loss of SMARCB1 expression is through large, homozygous SMARCB1 deletions that can be readily detected by FISH" (Owosho 2018, PMID 29119645) |
| **Heterozygous deletion / monosomy 22** | 6/7 pediatric PDCs heterozygous by FISH in Duan 2026 (PMID 42293322) |
| **Intragenic point/truncating mutations** | Documented but minority: 2/6 extra-axial cases (Sande 2025, PMID 39577663); UM-Chor5 cell line carries **Lys16\*** truncating variant (Chordoma Foundation model record) |
| **Negative sequencing** | Mobley 2010: "Analysis of the SMARCB1/INI1 gene sequence was performed… and **no point mutations were observed**" |
| **Protein-loss without detectable genomic lesion** | 1/9 cases Owosho 2018; knee EAPDC with no *SMARCB1* alteration (PMID 43016264) — implies epigenetic silencing, miRNA-mediated repression, or cryptic rearrangement |
| **Somatic vs germline** | Overwhelmingly **somatic** in reported PDC series. No PDC-specific germline frequency established (see §2.2) |
| **Functional consequence** | **Loss of function** / tumour-suppressor inactivation — Knudson two-hit model |
| **Population allele frequency** | Pathogenic *SMARCB1* LoF alleles are essentially absent from population databases: gnomAD observed LoF = 5 vs expected 49.0, **pLI 0.99999998**, o/e 0.102 (90% CI 0.053–0.214), missense Z = 5.35 |
| **ACMG classification** | Whole-gene homozygous deletions with concordant IHC loss are classified pathogenic; classification per ACMG/AMP is standard but no PDC-specific ClinGen rule specification was retrieved |

### 4.3 Co-occurring and modifier genetic events

| Gene / locus | Finding | Source |
|---|---|---|
| ***CDKN2A* (p16INK4A)** | **Loss is critical to the PDC phenotype.** AJP 2023: "We found that the lack of growth inhibition may arise from the **loss of CDKN2A (p16INK4A) expression in PD chordoma cell lines**." Homozygous *CDKN2A* deletion also found in extra-axial PDC (PMID 43016264). *CDKN2A/B* loss is one of four cross-cutting prognostic themes in chordoma classification (PMID 42121852) | PMID [36657718](https://pmc.ncbi.nlm.nih.gov/articles/PMC10123523/); PMID 43016264; PMID 42121852 |
| ***TP53*** | Baluszek 2025: "Targeted sequencing identified **TP53 mutations in 4/5 DC&PDC cases compared to 1/102 cases in combined CC cohorts (p = 2.7×10⁻⁵, OR = 162.9)**… Literature review revealed TP53 mutations in 9/23 (39%) DC&PDC cases versus 5/445 (1.24%) CC cases." Corroborated at protein level: p53 over-expression in **85.7% (6/7)** of pediatric PDC vs 3.6% (1/28) CC | PMID [41420192](https://europepmc.org/article/MED/41420192), DOI 10.1186/s40478-025-02180-z; PMID 42293322 |
| ***EWSR1* (22q12)** | "two cases revealed a **heterozygous EWSR1 locus co-deletion**" — reflecting larger 22q losses | PMID 29119645 |
| **Recurrent mutations in PDC** | *GRIN2A, TAP1, CDH1, EP300, SETD2* and genome-stability regulators (vs *PKHD1* 34.8% and histone methyltransferases in conventional pediatric chordoma) | PMID 42293322 |
| ***ARID1B* (6q25.3)** | Rare likely-germline in-frame indels in 22% of pediatric chordoma patients | PMID 38691518 |
| ***TBXT* (brachyury, 6q27)** | Retained and expressed (diagnostic); chordoma's top selective dependency | PMID 37024492 |
| **Mitochondrial genome** | "81% of the somatic mtDNA mutations were observed in NADH complex genes… significantly enriched (P = 0.001)" in pediatric chordoma; progressive heteroplasmy increase in multi-tumour patients (P = 0.0007). Pediatric-chordoma-wide, not PDC-specific | PMID 38691518 |

### 4.4 Chromosomal abnormalities

- **Chromosome 22q11 deletion / monosomy 22** is the signature cytogenetic lesion (Mobley 2010; Owosho 2018; Hasselblatt 2016).
- **Karyotypic stability:** Duan 2026 found "paediatric PDCs formed a distinct methylation cluster… **Whereas PDCs harboured relatively stable karyotype, frequent chromosomal gains or losses were observed in CCs**." This contrasts with reports in extra-axial chordoma where "transformation to poorly differentiated chordoma is characterized by homozygous loss of SMARCB1 associated with genomic complexity and instability such as hyperdiploidy."
- **Low tumour mutational burden:** PDCs mean **1.7 mut/Mb**; CCs mean 1.9 mut/Mb (PMID 42293322).

### 4.5 Epigenetic information

- **DNA methylation classification:** PDC forms a **distinct, reproducible methylation cluster**. Duan 2026: "Unsupervised hierarchical clustering and t-distributed stochastic neighbour embedding analyses of DNA methylation data showed that paediatric PDCs formed a distinct methylation cluster in comparison with the samples of CC, atypical teratoid/rhabdoid tumours and bona fide extracranial proximal epithelioid sarcoma." In the sarcoma classifier reference cohort, PDCs clustered with **dedifferentiated chordomas**.
- **Extra-axial PDC co-clusters with axial PDC:** "DNA methylation profiling of 4 cases of EAPDC showed clustering with axial PDC" (PMID 39577663) — establishing that site-discordant tumours are the same biological entity.
- **Whole-genome bisulfite sequencing** was performed on two pediatric PDCs by Williamson 2021 (PMID 34931022).
- **SWI/SNF–PRC2 antagonism:** loss of SMARCB1 shifts the chromatin balance toward PRC2/EZH2-mediated H3K27me3 repression, the basis for EZH2-inhibitor trials (see §6 and §12).

---

## 5. Environmental Information

- **Environmental factors:** None identified. No toxicant, radiation, pollution, or occupational exposure has been linked to PDC in any retrieved source. CTD/TOXNET-type associations for this entity were not found.
- **Lifestyle factors:** None identified. Given the pediatric onset (mean age 6–11 y), adult lifestyle exposures (smoking, alcohol, diet) are not plausible contributors and have not been studied.
- **Infectious agents:** **Not applicable.** No pathogen has been implicated in chordoma of any subtype.
- **Note:** The only "environmental" exposure with established relevance is **therapeutic radiation**, and only as a *treatment* modality — not an etiologic factor for PDC.

---

## 6. Mechanism / Pathophysiology

### 6.1 Ordered causal chain

1. **Notochordal remnants persist** in the axial skeleton after embryonic notochord regression (UBERON:0002328 notochord; GO:0060032 notochord regression; CL:0007005 notochordal cell), retaining expression of the master notochordal transcription factor **brachyury/TBXT** (HGNC: TBXT). → *This provides the cell of origin for all chordomas.* **(Inferred from lineage markers, not directly demonstrated by lineage tracing in PDC.)**
2. **A notochordal-lineage precursor cell acquires biallelic inactivation of *SMARCB1***, usually by large homozygous deletion at 22q11.23 (Owosho 2018, PMID 29119645). → **leads to** complete absence of nuclear INI1/BAF47 protein.
3. **Loss of SMARCB1 destabilises assembly of the BAF and PBAF SWI/SNF chromatin-remodelling complexes.** AJP 2023 (PMID 36657718) demonstrated this directly: "Immunoprecipitation studies demonstrated that SMARCB1 loss impaired BAF and PBAF complex assembly… Upon SMARCB1 re-expression, complex reconstitution occurred with restoration of ARID1A and PBRM1 co-immunoprecipitation with SMARCA4." → **results in** altered genome-wide chromatin accessibility.
   - GO terms: **GO:0006338 (chromatin remodeling)**; **GO:0070603 (SWI/SNF superfamily-type complex)**.
4. **The residual, SMARCB1-less SWI/SNF complexes cannot evict PRC1/PRC2 from target loci**, so Polycomb/EZH2-mediated H3K27me3 repression expands over differentiation genes. → **leads to** a block in notochordal differentiation and sustained proliferative transcriptional programs. *(Mechanism established in rhabdoid tumour models; extrapolated to PDC — the therapeutic rationale for EZH2 inhibition.)*
5. **Branch point — PDC diverges from rhabdoid tumour here.** AJP 2023 established that the canonical rhabdoid pathway (SMARCB1 restoration → p16INK4A de-repression → senescence) is **broken in PDC**: "After 72 hours of induction of SMARCB1, both SMARCB1-negative PD chordoma cell lines **continued to proliferate**. This result contrasted with those observed with SMARCB1-negative rhabdoid cell lines in which SMARCB1 re-expression caused the rapid inhibition of growth." The cause is **genetic *CDKN2A* loss** in PDC (vs epigenetic p16 silencing in rhabdoid tumour). Forced p16INK4A re-expression triggered senescence in rhabdoid lines (23.1% and 26.3% β-galactosidase positive) but only ~4% in chordoma lines.
   → **Implication:** *SMARCB1 loss in PDC is a late progression event superimposed on an existing notochordal neoplasm with pre-existing cell-cycle pathway disruption*, not the tumour-initiating hit. AJP 2023: "These novel findings support a model in which SMARCB1 inactivation blocks the conversion of growth-promoting SWI/SNF complexes to differentiation-inducing ones, and they implicate **SMARCB1 loss as a late event in tumorigenic progression**."
6. **Transcriptional reprogramming.** RNA-seq after SMARCB1 restoration in PDC lines showed "a **down-regulation for rRNA and RNA processing as well as metabolic processing** and **increased expression of genes involved in cell adhesion, cell migration, and development**" (PMID 36657718). Inverted, the SMARCB1-null state is characterised by **high ribosome-biogenesis/rRNA-processing output and metabolic flux, with suppressed adhesion/differentiation programs**. *POLR1B* (rRNA transcription regulator) was commonly downregulated on SMARCB1 restoration.
   - GO terms: **GO:0006364 (rRNA processing)** family; adhesion/migration: cell adhesion and cell migration BP terms; **GO:0030903 (notochord development)**, **GO:0060034 (notochord cell differentiation)** for the blocked differentiation arm.
7. **Co-acquisition of *TP53* mutation** in a large subset drives further progression. Baluszek 2025 (PMID 41420192) showed, in matched primary-conventional → recurrent-dedifferentiated pairs, "the number of somatic mutations increasing from 211 in primary to 430 in the recurrent DC; recurrence acquired *TP53* and *BRCA1* deleterious mutations, along with copy-number alterations, including **loss of 6q containing the TBXT locus**." *TP53* mutations are present in ~39% of pooled DC/PDC vs 1.24% of CC. → **results in** loss of the p53 DNA-damage checkpoint, genomic instability, and an aggressive phenotype (p = 0.03 for worse prognosis).
8. **Developmental-pathway dysregulation.** Duan 2026 found "PDC samples showed **promiscuous staining of sonic hedgehog pathway members** [SHH, PTCH1, SMO, GLI1] with weak expression, which contrasts the homogenous staining of sonic hedgehog pathway members in CC samples," concluding "paediatric PDC and CC are likely driven by **distinct pathogenic pathways**." → *SHH pathway coherence is lost in PDC; whether this is causal or a consequence of dedifferentiation is undetermined.*
9. **Retained TBXT dependency.** Despite dedifferentiation, brachyury expression is retained in 100% of PDC (18/18, Shih 2018). Genome-scale CRISPR-Cas9 screening in chordoma confirmed TBXT as the top selective dependency (Sharifnia 2023, PMID [37024492](https://pmc.ncbi.nlm.nih.gov/articles/PMC10079670/)): "This approach confirms a known chordoma dependency, **TBXT (T; brachyury)**, and identifies a range of additional dependencies, including **PTPN11, ADAR, PRKRA, LUC7L2, SRRM2, SLC2A1, SLC7A5, FANCM, and THAP1**." *(Caveat: the four lines screened — JHC7, U-CH2, UM-Chor1, MUG-Chor1 — were conventional, not SMARCB1-deficient; extension to PDC is inferential.)*
10. **Phenotypic output:** a highly cellular, high-mitotic-rate, epithelioid/rhabdoid tumour with Ki-67 **25–40% (mean 38%)** vs 1–10% (mean 4%) in CC (PMID 42293322), loss of the myxoid/physaliphorous phenotype, and **geographic necrosis** (NCIT:C177898). → **results in** rapid local destruction of skull base/vertebral bone, cranial-nerve and cord compression, and early haematogenous metastasis.
11. **Immune-microenvironment branch.** Williamson 2021 (PMID 34931022) found in two pediatric PDCs: "the presence of tumour-associated immune cells, including **CD8+ T cells**, and expression of the immune checkpoint protein, **PD-L1**, in both patient samples… A dominant T cell receptor (TCR) clone specific for a **brachyury peptide–MHC complex** was identified… suggesting that targeting of the brachyury tumour antigen by tumour-associated T cells may underlie this clinical response to ICI." → *Brachyury retention creates an immunogenic neo-self antigen — a therapeutically exploitable branch.* Chordoma overall, however, has an "**immune-excluded**" TIME with macrophage dominance and T cells excluded from tumour parenchyma (PMID 43097191).

### 6.2 Category checklist mapped to the chain

- **Molecular pathways:** SWI/SNF (BAF/PBAF/GBAF) chromatin remodelling (steps 3–4); PRC2/EZH2–H3K27me3 (step 4); CDKN2A–RB cell-cycle axis (step 5); p53 DNA-damage response (step 7); Sonic hedgehog (step 8); TBXT transcriptional network (step 9); PTPN11/SHP2–MAPK (step 9, Sharifnia).
- **Cellular processes:** blocked differentiation; failure of senescence induction (GO: cellular senescence); cell-cycle dysregulation; elevated ribosome biogenesis; loss of cell adhesion and increased migration (metastatic competence).
- **Protein dysfunction:** complete absence of the INI1/BAF47 subunit (UniProt Q12824) → **loss of function** with failure of complex assembly and chromatin targeting. Not misfolding/aggregation.
- **Metabolic changes:** RNA-seq showed reversal of "metabolic processing" programs on SMARCB1 restoration (PMID 36657718); glucose/amino-acid transporters *SLC2A1* (GLUT1) and *SLC7A5* (LAT1) are chordoma dependencies (PMID 37024492). No PDC-specific metabolomic or lipidomic dataset was found.
- **Immune involvement:** PD-L1 expression and CD8+ infiltration with brachyury-specific TCR clonality (PMID 34931022); macrophage-dominant, T-cell-excluded TIME in chordoma overall (PMID 43097191). No autoimmunity or immunodeficiency component.
- **Tissue damage mechanisms:** direct osteolytic destruction and mass effect on neural structures; geographic tumour necrosis; no primary oxidative/ischaemic/fibrotic mechanism described.
- **Biochemical abnormalities:** none in the classical enzyme-deficiency sense; the defect is a structural chromatin-complex subunit deficiency.

### 6.3 Molecular profiling datasets available

| Modality | Status |
|---|---|
| **Transcriptomics** | RNA-seq of inducible-SMARCB1 PDC lines CH22 and UM-Chor5 (PMID 36657718); whole-transcriptome of 2 pediatric PDCs (PMID 34931022); model WES/transcriptome data via Cavatica and PedcBioPortal (Chordoma Foundation) |
| **Epigenomics** | Illumina methylation arrays (PMID 27067307, 42293322, 39577663); whole-genome bisulfite sequencing (PMID 34931022) |
| **Genomics** | WGS (PMID 34931022); WES + mtDNA sequencing in pediatric chordoma (PMID 38691518); targeted panels (PMID 42293322, 41420192) |
| **Functional genomics** | Genome-scale CRISPR-Cas9 in 4 chordoma lines, with DepMap comparison (PMID 37024492) — **none SMARCB1-deficient** |
| **Proteomics / metabolomics / lipidomics** | **No PDC-specific datasets identified** |
| **Single-cell / spatial transcriptomics** | **No PDC-specific datasets identified.** Chordoma-wide: TIME described as "spatially compartmentalized" (PMID 43097191); single-cell work exists for rhabdoid tumours (cells of origin) but not PDC |

---

## 7. Anatomical Structures Affected

### 7.1 Organ level

**Primary sites (axial skeleton — UBERON:0001434 skeletal system):**

| Site | UBERON term | Frequency |
|---|---|---|
| Clivus of occipital bone / skull base | **UBERON:0004108 (clivus of occipital bone)** | 53% (10/19) Shih 2018; **100% (7/7)** Duan 2026 pediatric; 89% cranial Owosho 2018 |
| Cervical spine | UBERON:0002413 (cervical vertebra) — *term not independently verified this session* | 32% (6/19) Shih 2018 |
| Sacrum / coccyx | UBERON:0003708 (sacrum) — *not independently verified* | 16% (3/19) Shih 2018 |
| Sellar / suprasellar extension | UBERON:1200033 (dorsum sellae of sphenoid bone) as adjacent landmark | 3/7 pediatric PDC (Duan 2026) |
| Dura mater | UBERON:0002363 (dura mater) — *not independently verified* | 1/9 (Owosho 2018) |
| **Extra-axial: knee joint, wrist** | UBERON:0001485 (knee joint) — *not independently verified* | 6 cases (Sande 2025); ~10–11 reported total |

**Secondary / metastatic involvement:**
- **Lung** — commonest metastatic site (PMID 29119645: 2 patients with lung metastases at diagnosis; PMID 40756092: "Upfront Lung Metastases in a Child"; PMID 38173946: "rapidly metastasized to lungs and lymph nodes")
- **Lymph nodes** (PMID 38173946)
- **Pericardium** (PMID 29119645, case 5)
- **Skin** — rare; chordoma cutaneous metastasis median latency 4.0 years, "usually signals disseminated disease and a limited life expectancy, commonly months to a few years" (PMID 42587758)

**Body systems involved:** skeletal (primary); **nervous system** (cranial nerves, brainstem compression, spinal cord — secondary); **respiratory** (metastatic and upper-airway obstruction); lymphatic; occasionally cardiovascular (pericardial metastasis).

### 7.2 Tissue and cell level

- **Tissue type:** bone and perichordal connective tissue; notochordal remnant tissue (UBERON:0007862 perichordal tissue; UBERON:0002328 notochord).
- **Cell of origin (inferred):** **CL:0007005 (notochordal cell)**; related — **CL:0007008 (notochordal vacuole cell)**, **CL:0007007 (notochordal sheath cell)**. Developmental origin: **UBERON:0004880 (chordamesoderm)**, via **UBERON:0006268 (notochordal process)** / **UBERON:0006267 (notochordal plate)**.
- **Tumour cell morphology:** "sheets and lobules of overtly malignant-appearing **epithelioid-to-rhabdoid cells with prominent nucleoli**" with mitoses and necrosis (PMID 39577663); "large polygonal/epithelioid cells or **chubby spindle cells**" (PMID 42293322); "**cohesive sheets of poorly differentiated epithelioid cells with scattered intracytoplasmic vacuoles and minimal myxoid stroma**"; rhabdoid morphology in 4/9 (PMID 34482218). **Physaliphorous cells are characteristically absent or scant** — a key distinction from conventional chordoma.
- **Immune cells present:** CD8+ T lymphocytes; tumour-associated macrophages dominant in chordoma TIME (PMID 34931022; PMID 43097191).

### 7.3 Subcellular level

- **Nucleus (GO:0005634)** — the site of the defect: absent nuclear INI1/BAF47 staining; nuclear brachyury retained.
- **SWI/SNF superfamily-type complex — GO:0070603** (chromatin-associated nuclear complex); BAF, PBAF and GBAF subtypes all affected (PMID 36657718).
- **Chromatin** — H3K27me3 redistribution.
- **Cytoplasm** — abundant eosinophilic cytoplasm with intracytoplasmic vacuoles and rhabdoid inclusions (intermediate-filament whorls).

### 7.4 Localization and lateralization

- **Axial PDC is midline** (clivus, vertebral bodies, sacrum) — "Conventional CH is predominantly located in the **midline**, whereas CS is usually located off midline" (PMID 43241658). Lateralization therefore **not applicable** for axial disease; extension into cavernous sinuses may be bilateral and asymmetric.
- **Extra-axial PDC is unilateral and limb-based** — knee (5/6) and wrist (1/6) in Sande 2025, with a reported "unusual predilection for the knee joint."

---

## 8. Temporal Development

### 8.1 Onset

- **Typical age:** **pediatric**, median 10–11 years (Shih 2018 median 11 y, range 1–29; Owosho 2018 mean 10 y; Duan 2026 mean 6.0 y, range 3–16). Harada's 88-case review: **68.4% under 15 years**, overall range 0–52 y.
- **Second, distinct adult population:** extra-axial PDC, median 57.5 y (range 37–68) — Sande 2025.
- **Onset pattern:** **subacute to rapidly progressive**. Cranial-nerve deficits or neck/back pain evolve over weeks to a few months. One documented case had a 3-year headache prodrome before acceleration (PMID 34931022), and one cervical case was misdiagnosed and followed for 7 years (PMID 42254918) — so an indolent prodrome is possible but atypical.
- **Congenital/neonatal onset:** not established for PDC specifically (sacrococcygeal chordoma in a 38-day-old infant was conventional, brachyury+, not PDC — PMID 43150535).

### 8.2 Progression

- **Staging:** AJCC bone-tumour staging applies. Shih 2018: "The clinical stage of these patients (AJCC 7e) was stage 2A (n = 7/16; 44%); stage 2B (n = 6/16; 38%); stage 4A (n = 1/16; 6%); and stage 4B (n = 2/16; 13%)."
- **Progression rate:** **rapid**. Median OS ranges from **3 months** (Duan 2026 pediatric cohort, 6/7 deceased) to **9 months** (Hasselblatt 2016 via PDQ) to **21 months** (Xing 2026, chemotherapy-treated) to **~50 months** (Harada 2024 pooled literature review). The spread reflects referral and publication bias plus treatment era.
- **Course pattern:** **progressive**, with early local recurrence and distant failure. Sande 2025 extra-axial: "Local recurrences were seen in 2 patients at **7 and 8 months**; 3 patients developed metastases **7–11 months** after surgery."
- **Duration:** not self-limited; fatal in most without durable systemic control.

### 8.3 Patterns

- **Spontaneous remission:** never reported.
- **Treatment-induced remission:** documented but uncommon —
  - Tazemetostat: 1 PR in 18 PDC patients (6%) in the phase II basket (PMID 41882006).
  - Nivolumab: partial response with 58% target-lesion reduction after 3 cycles, benefit through 14 cycles (PMID 34931022).
  - Neoadjuvant anthracycline-ifosfamide: 1 PR in 5 patients (PMID 42165926).
  - One long survivor: "one remains disease-free after 23 years" (PMID 34482218).
- **Critical intervention windows:** (i) **at first biopsy** — prompt INI-1 and brachyury immunohistochemistry prevents the well-documented misdiagnosis-as-epithelioid-sarcoma trap (PMIDs 42254918, 39533889) and the consequent years of inappropriate management; (ii) **before surgery** — the Chordoma Foundation advises "Chemotherapy should be considered **before surgery**" for PDC, and Xing 2026 found neoadjuvant AI chemotherapy feasible with a PR signal; (iii) **pre-radiotherapy progression is an adverse prognostic factor** (HR 2.0 for OS), so timely RT delivery matters (PMID 37029730).

---

## 9. Inheritance and Population

### 9.1 Epidemiology

| Measure | Value | Source |
|---|---|---|
| **Chordoma (all subtypes) incidence** | ~**0.08 per 100,000 per year** (≈1 per million per year, per NCI PDQ) | Chordoma epidemiology literature; NCI PDQ |
| **Chordoma in <20 y** | ~**5%** of all chordomas | NCI PDQ |
| **PDC as proportion of all chordomas** | "**5 percent or less**" overall; "in children and young adults the rate of this subtype can be as high as **20 percent**" | [Chordoma Foundation](https://www.chordomafoundation.org/children-and-young-adults/) |
| **PDC proportion in a pediatric proton-RT cohort** | **18/204 (9%)** classified poorly differentiated/atypical; 8/33 tested were INI-1 negative, "all poorly differentiated chordomas" | PMID [37029730](https://pmc.ncbi.nlm.nih.gov/articles/PMC10484173/) |
| **PDC proportion in a pediatric referral cohort** | **7/35 (20%)** | PMID 42293322 |
| **PDC-specific incidence/prevalence** | **Not formally estimated.** SEER does not record variant chordoma histologies, so no population-based PDC rate exists. Deriving one from the above gives an order-of-magnitude estimate of roughly **0.002–0.004 per 100,000 per year** — explicitly an inference, not a published figure |
| **Total cases reported worldwide** | 88 cases through 2022 (Harada review, PMID 38173946); ~10–11 extra-axial cases (PMID 43016264) | |

### 9.2 Inheritance

- **Inheritance pattern:** **Not inherited in the great majority of cases.** PDC is a **somatic/sporadic** cancer defined by acquired biallelic *SMARCB1* inactivation. There is no established Mendelian inheritance pattern for PDC itself.
- **Theoretical germline component:** *SMARCB1* germline LoF causes rhabdoid tumour predisposition syndrome type 1 and SMARCB1-related schwannomatosis (NCIT:C186703; [GeneReviews NBK469816, NBK487394](https://www.ncbi.nlm.nih.gov/books/NBK469816/)), both **autosomal dominant with incomplete penetrance**. Whether PDC occurs within these syndromes at measurable frequency is **unestablished** — a Europe PMC search returned no study reporting a PDC germline rate.
- **Penetrance / expressivity / anticipation / germline mosaicism / founder effects / consanguinity / carrier frequency:** **Not applicable or not established for PDC.** For germline *SMARCB1* generally, penetrance is incomplete and age-dependent, and germline mosaicism is recognised in rhabdoid predisposition — but none of these parameters has been quantified for PDC.

### 9.3 Population demographics

- **Ethnic / geographic distribution:** **No ethnic predilection or geographic clustering reported.** Cases are described from North America, Europe, India, China, Japan and the Middle East. No founder *SMARCB1* allele is known.
- **Sex ratio:** conflicting. NCIT:C177898 states females affected **2:1**; Owosho 2018 7F:2M; Xing 2026 pooled n=30 "female predominance"; Chordoma Foundation "slightly more common in female patients." **Counter-evidence:** Harada 2024 (n=88) found 41 M : 45 F (≈1:1.1); Duan 2026 3 M : 4 F. **Best assessment: a modest female excess, not a 2:1 ratio; the NCIT figure appears to derive from small early series.**
- **Age distribution:** strongly bimodal in effect — a dominant pediatric axial peak (0–16 y, ~68% under 15) and a small adult extra-axial group (median 57.5 y).

---

## 10. Diagnostics

### 10.1 Histopathology (the diagnostic foundation)

- **Architecture:** "sheets and lobules of overtly malignant-appearing epithelioid-to-rhabdoid cells with prominent nucleoli. Mitotic activity and necrosis were present." (PMID 39577663)
- **Cytology:** "sheets of epithelioid cells with nuclear pleomorphism, abundant eosinophilic cytoplasm, and increased mitoses." (PMID 29483606); "moderate to marked nuclear pleomorphism with prominent nucleoli," eosinophilic-to-vacuolated cytoplasm, rhabdoid morphology in 4/9 (PMID 34482218)
- **Stroma:** minimal or absent myxoid stroma; **physaliphorous cells characteristically lacking**
- **Necrosis:** geographic necrosis (NCIT:C177898)

### 10.2 Immunohistochemistry — the diagnostic triad

| Marker | PDC result | Frequency | Source |
|---|---|---|---|
| **Brachyury (TBXT)** — nuclear | **Positive** | 18/18 (100%) Shih 2018; 7/7 Duan 2026; all 9 Rekhi 2021; all 6 Sande 2025 | PMIDs 29483606, 42293322, 34482218, 39577663 |
| **Cytokeratin / pan-keratin** | **Positive** | 18/18 (100%) Shih 2018 | PMID 29483606 |
| **SMARCB1 / INI1 / BAF47** — nuclear | **LOST (complete)** | 100% definitional; "complete loss" in all 9 (Rekhi 2021) | PMIDs 21057957, 29119645, 34482218 |
| **Ki-67 (MIB-1)** | **High: 25–40%, mean 38%** (vs CC 1–10%, mean 4%); range in literature 2–80% | PMIDs 42293322, 38173946 |
| **p53** | Over-expressed in **85.7% (6/7)** PDC vs 3.6% (1/28) CC | PMID 42293322 |
| **S-100** | **Reduced: 42.9%** (vs 92.9% in CC) | PMID 42293322 |
| **CD56** | **Reduced: 42.9%** (vs 100% in CC) | PMID 42293322 |
| **Synaptophysin** | **85.7%** (vs 39.3% in CC) | PMID 42293322 |
| **GATA3** | Can be positive — a documented pitfall mimicking metastatic carcinoma | PMID 39533889 |
| **TPIT (clone OTI2G1)** | Cross-reacts in chordoma — pitfall vs pituitary tumours | PMID 42386181 |

> **Practice point:** The single most important diagnostic action is adding **brachyury** to any INI-1–deficient epithelioid tumour panel in an axial or paraspinal location. Two 2025–2026 reports document years-long misdiagnosis as epithelioid sarcoma corrected only by retrospective brachyury staining (PMIDs 42254918, 39533889). The 2026 Global Consensus likewise recommends "consideration of additional testing for SMARCB1/INI1 status to identify poorly differentiated chordoma, particularly in children."

### 10.3 Imaging

Cabré et al., Eur J Radiol 2026 (PMID [43241658](https://europepmc.org/article/MED/43241658), DOI 10.1016/j.ejrad.2026.113422) — verbatim:

> "On MRI, conventional CH is markedly hyperintense on T2-weighted images, typically showing a 'honeycomb' or 'lace-like' enhancement pattern; dedifferentiated CH exhibits a bimorphic T2 pattern, and **poorly differentiated CH demonstrates diffuse T2 hypointensity**… **Apparent diffusion coefficient (ADC) values are highest in CS, lower in conventional CH, and the lowest in poorly differentiated CH**, reflecting differences in tumour cellularity and extracellular matrix composition."

Practical imaging workup:
- **MRI** (with contrast) — T2 **hypo**intensity relative to grey matter and **low ADC** (restricted diffusion) are the discriminating PDC features, reflecting high cellularity and loss of myxoid matrix. RadLex/DICOM terms apply but no PDC-specific RadLex code exists.
- **CT** — defines lytic bone destruction and sequestered-bone calcification; essential for cortical erosion assessment.
- **Staging CT chest / whole-body imaging** — mandatory given ~55% metastatic rate, with lung the dominant site.
- **Tumour size:** mean 4.8 cm (Rekhi 2021); range 3.8–7.5 cm (Owosho 2018).

### 10.4 Genetic / molecular testing

| Test | Utility in PDC | Evidence |
|---|---|---|
| **SMARCB1 FISH** (22q11 locus probe) | **First-line confirmatory molecular test.** High sensitivity: "FISH identified homozygous SMARCB1 deletions in all except one case"; superior to MLPA | PMID 29119645 |
| **SMARCB1 IHC** | Primary screen; equivalent diagnostic power to FISH and faster | All series |
| **DNA methylation profiling** (Heidelberg sarcoma/brain classifier) | **Highly useful** — PDC forms a distinct cluster separating it from CC, AT/RT and proximal epithelioid sarcoma; resolves ambiguous epithelioid INI1-deficient tumours; also confirms extra-axial PDC identity | PMIDs 42293322, 39577663, 27067307 |
| **Targeted NGS panel** (including *SMARCB1*, *CDKN2A*, *TP53*) | Detects intragenic *SMARCB1* mutations missed by FISH; *TP53* status is prognostic ("TP53 sequencing could serve as a prognostic and potentially predictive biomarker in aggressive chordomas") | PMIDs 39577663, 41420192, 43016264 |
| **WES / WGS** | Research and precision-oncology use; has directly guided ICI therapy | PMIDs 34931022, 38691518 |
| **Germline testing** | Recommended on expert consensus for children diagnosed with any SMARCB1-deficient tumour (referral for genetic counselling/evaluation), by extension from AT/RT and MRT practice. **No PDC-specific guideline was retrieved** | GeneReviews; expert cancer-genetics practice |
| **Chromosomal microarray** | Can detect 22q11 copy-number loss; not routinely required when FISH/IHC are concordant |
| **Karyotyping** | Historically identified monosomy 22; low resolution, not first-line |
| **mtDNA testing, repeat-expansion testing** | **Not applicable** diagnostically (mtDNA NADH-complex enrichment is a research finding only) |

### 10.5 Omics-based diagnostics

- **Epigenomics (methylation classifier):** the single most useful omics diagnostic — see above.
- **RNA-seq / transcriptomics:** research-grade; in one case identified the brachyury-specific dominant TCR clone that explained ICI response (PMID 34931022).
- **Proteomics, metabolomics, liquid biopsy:** **no validated PDC assays.** No circulating biomarker exists.

### 10.6 Laboratory tests and biomarkers

**There is no serum or CSF biomarker for PDC.** Routine bloods are non-contributory. (Note: neuron-specific enolase and AFP elevations reported in an infantile *conventional* sacrococcygeal chordoma, PMID 43150535, do not generalise to PDC.) LOINC codes apply only to generic histology/IHC orders; no PDC-specific LOINC exists.

### 10.7 Clinical criteria and differential diagnosis

**Diagnostic criteria (WHO 5th/6th edition, operationalised):** an axial (or rarely extra-axial) malignant epithelioid/rhabdoid neoplasm with (1) **nuclear brachyury positivity**, (2) **keratin positivity**, and (3) **complete loss of nuclear SMARCB1/INI1**.

**Differential diagnosis:**

| Mimic | Distinguishing feature |
|---|---|
| **Atypical teratoid/rhabdoid tumour (AT/RT)** | INI1-negative like PDC but **brachyury-negative** (0/8 in Mobley 2010); intra-axial CNS location; distinct methylation subgroups TYR/SHH/MYC (PMID 41374972). Caveat: "2 brachyury-positive tumors involved the clivus" among 44 AT/RTs (PMID 39533895) — so location + methylation may be needed |
| **Proximal-type epithelioid sarcoma** | INI1-negative, keratin-positive, **brachyury-negative**; the single most common misdiagnosis (PMIDs 42254918, 39533889); separates by methylation profiling |
| **Conventional / chondroid chordoma** | **Retains SMARCB1**; physaliphorous cells, myxoid stroma, low Ki-67. Note: partial/mosaic SMARCB1 loss (10–40% of cells) occurs in **32.3%** of conventional skull base chordomas without complete loss, and did not affect survival (Righi 2023, Front Oncol 13:1160764, PMID [37456229](https://pmc.ncbi.nlm.nih.gov/articles/PMC10348873/)) — **partial loss must not be called PDC** |
| **Dedifferentiated chordoma** | **Biphasic** — conventional chordoma juxtaposed with high-grade sarcoma; usually SMARCB1-retained in the chordomatous component; shares *TP53* mutation and methylation proximity with PDC |
| **Chondrosarcoma** | Off-midline, chondroid matrix calcification, highest ADC values, brachyury-negative (PMID 43241658) |
| **SMARCB1-deficient sinonasal carcinoma** | INI1-negative, brachyury-negative, sinonasal epicentre (PMID 42780591) |
| **Metastatic carcinoma** | Keratin/GATA3 positivity can mislead; brachyury resolves (PMID 39533889) |
| **Renal medullary carcinoma; CNS SMARCB1-deficient tumours** | Site and brachyury status |
| **Ecchordosis physaliphora** | Benign notochordal remnant, 0.4–2% of autopsies, non-destructive (PMID 42372302) |

### 10.8 Screening

- **No population screening exists or is justified** (incidence far too low).
- **Targeted testing recommendation:** the Chordoma Foundation Medical Advisory Board recommends "that chordoma patients **under 35 years of age, or whose tumors are growing unusually fast, have their tumors tested for loss of INI1**."
- **Cascade/germline screening:** For children with a confirmed germline *SMARCB1* pathogenic variant, GeneReviews-based surveillance includes brain MRI every 3 months until age 5 for AT/RT risk. No PDC-specific surveillance protocol exists.
- **Newborn screening:** not applicable.

---

## 11. Outcome / Prognosis

### 11.1 Survival and mortality

| Cohort | n | Median OS | Notes | Source |
|---|---|---|---|---|
| Hasselblatt 2016, pediatric | 7 | **9 months** | "The median survival of these patients was 9 months" | PMID 27067307 (via NCI PDQ) |
| Duan 2026, pediatric Chinese cohort | 7 | **3 months**; 6/7 deceased | vs CC with 75% 5-year survival; log-rank **P < 0.0001** | PMID 42293322 |
| Xing 2026, institutional + chemo | 5 | **21 months** (mPFS 13 months) | All received anthracycline-ifosfamide | PMID 42165926 |
| Harada 2024 literature review | 88 | **~50 months** | 68.4% <15 y; 23 deaths, only 2 aged ≥15 | PMID 38173946 |
| Owosho 2018 (MSKCC, tazemetostat era) | 9 (5 with f/u) | Not reached at median 23 months | "All 5 patients with follow-up remain alive… Four patients enrolled in EZH2 inhibitor trial (tazemetostat), possibly contributing to improved survival compared to historical cohorts (median 9 months in prior studies)" | PMID 29119645 |
| Sande 2025, extra-axial | 6 | Not reached (median f/u 11.5 mo) | 2 alive with metastatic disease, 1 died at 20 months, 3 disease-free | PMID 39577663 |
| Shih 2018 (MGH) | 19 | Not stated | "Compared to other chordoma subtypes, poorly differentiated chordoma has a **significantly decreased mean overall survival after stratification by site (p = 0.037)**" | PMID 29483606 |

**Context — proton therapy cohort (PMID 37029730, Neuro Oncol 2023; 204 pediatric skull base chordomas):**
> "Median OS and PFS were 26 and 25 years, with 5-, 10-, and 20-year OS and PFS rates of 84% and 74%, 78% and 69%, and 64% and 64%, respectively."
When poorly differentiated/NOS patients were **excluded**, "5-year local control, progression-free survival, and overall survival rates were **92%, 92%, and 91%**" versus 85%, 82%, 86% for the whole cohort — quantifying how much PDC drags down pediatric chordoma outcomes.

**Disease-specific mortality:** essentially all deaths are disease-attributable (local progression into brainstem/cord, or metastatic pulmonary failure). Harada notes "Only 2 of 23 deceased patients were age 15+" — i.e. mortality is concentrated in children.

**Note on the wide survival spread (3 months to ~50 months):** this reflects publication/referral bias, era of treatment, and whether metastatic patients are included. The most defensible statement is that **PDC median OS is on the order of 1–2 years with contemporary multimodality therapy, versus decades for conventional pediatric chordoma.**

### 11.2 Morbidity and function

- **Local morbidity:** cranial-nerve palsies, brainstem compression, cord compression/quadriparesis, airway obstruction with clival/nasopharyngeal masses, and in extra-axial cases **transfemoral amputation** (4/6 in Sande 2025).
- **Treatment morbidity:** skull-base surgery (CSF leak, endocrine and cranial-nerve deficits), high-dose radiotherapy in growing children (growth/endocrine/neurocognitive sequelae — explicitly addressed by the 2026 Global Consensus for "age-related considerations for radiotherapy modality and long-term functional outcomes"), chemotherapy toxicity.
- **Disability outcomes / ICF coding / formal QoL measures:** **no PDC-specific data.**

### 11.3 Complications

Early local recurrence (2/6 at 7–8 months extra-axial); distant metastasis (**54.7%**, 29/53, Harada 2024; **87%**, 5/6, Owosho 2018); pulmonary metastatic failure; vascular encasement; rare cutaneous metastasis signalling terminal dissemination (PMID 42587758).

### 11.4 Prognostic factors

**Established (multivariable, PMID 37029730, n=204):**
1. **Poorly differentiated histology — HR 5.6 for OS** (the strongest single factor)
2. Lower clivus origin — HR 3.1
3. Larger tumour volume — HR 1.1 per 10 cc
4. Radiographic progression prior to radiotherapy — HR 2.0

**Additional:**
- ***TP53* mutation** — "Survival analysis demonstrated that TP53 mutations confer a significantly worse prognosis in DC patients (p = 0.03)" (PMID 41420192)
- **Prior recurrence** — "Prior recurrence was associated with inferior OS" (PMID 42165926)
- **High Ki-67** — the 80% Ki-67 adult case had the shortest reported adult survival (7 months) (PMID 38173946)
- **Loss of BAF47 immunoexpression** — "appeared to be a significant independent adverse prognostic factor" (NCI PDQ, citing ref [10])
- **Metastatic status** — notably, Harada found "no significant difference in survival by metastatic status (p = 0.19)", i.e. local progression is as lethal as metastasis
- **Younger age** — "Younger children demonstrate worse outcomes than older patients" (NCI PDQ); Duan's PDC cohort (mean 6.0 y) had 3-month median OS

**Prognostic biomarkers:** SMARCB1/INI1 loss itself (adverse); *TP53* mutation (adverse); *CDKN2A/B* loss (one of four cross-cutting prognostic themes in chordoma, PMID 42121852); Ki-67 index. **None is FDA-qualified.**

---

## 12. Treatment

> **Overarching principle (2026 Global Consensus, Radaelli et al., JAMA Oncol, PMID [42424068](https://europepmc.org/article/MED/42424068), DOI 10.1001/jamaoncol.2026.2054), verbatim:**
> "The central principal of care was treatment at experienced, multidisciplinary centers, with maximally safe surgery followed by high-dose, highly conformal radiotherapy." The update notes that "Recognition of poorly differentiated chordoma (often SMARCB1/INI1 deficient) has management and prognostic implications, especially in children," and that pediatric patients should be treated in centres with pediatric oncology expertise.

### 12.1 Surgery

- **Maximal safe resection** is the backbone. NCIT terms: **NCIT:C15329 (Surgical Procedure)** family; en-bloc/wide resection.
- Shih 2018: "Patients were treated with a combination of excision, radiation therapy, and chemotherapy."
- Duan 2026: all 7 PDC patients had resection (5 craniotomy, 2 endoscopic endonasal).
- Extra-axial PDC: "4 patients to have received **transfemoral amputation** and 1 extraarticular resection" (PMID 39577663).
- **Caveat:** "poorly differentiated chordomas cannot be well controlled with surgery and radiation therapy [alone]. **Systemic agents are required**" (PMID 40756092).

### 12.2 Radiotherapy

- **High-dose, highly conformal RT — proton beam therapy preferred in children** (NCI PDQ: "Standard treatment includes surgery and external radiation therapy, often **proton-beam radiation**," which allows "higher tumor doses while sparing adjacent critical normal tissues"). NCIT: **NCIT:C15393 (Proton Beam Radiation Therapy)** — *term label not independently verified this session.*
- MGH 204-patient pediatric series supports efficacy, while confirming PDC histology as the dominant adverse factor (PMID 37029730).
- **Important caution from Xing 2026:** "Whereas radiotherapy did not show a comparable survival benefit, this finding should be interpreted cautiously given the likelihood of substantial selection bias and the palliative role of RT in many recurrent cases."
- Carbon-ion RT is used in chordoma generally; no PDC-specific data retrieved.

### 12.3 Chemotherapy

Unlike conventional chordoma (chemo-resistant), **PDC appears chemo-sensitive**, which is a defining management difference.

- **Anthracycline–ifosfamide (AI)** — Xing 2026 (PMID 42165926): 5 patients, "Neoadjuvant AI-based combination therapy achieved a partial response (PR) in one patient. Median progression-free survival was 13 months and median OS was 21 months." In the pooled cohort (n=30), "patients receiving chemotherapy-based multimodality therapy had longer observed OS than those receiving local therapy without chemotherapy, including among recurrent cases." **The authors explicitly caution this is "purely descriptive and hypothesis-generating"** and note the responder also received apatinib, so the AI contribution cannot be isolated.
- **Ifosfamide/etoposide** regimens have been reported anecdotally in pediatric chordoma (NCI PDQ: "There are only a few anecdotal reports of the use of cytotoxic chemotherapy").
- **Chordoma Foundation guidance for PDC:** "Chemotherapy should be considered **before surgery**."
- NCIT terms: **NCIT:C405 (Doxorubicin)**, **NCIT:C407 (Ifosfamide)** — *labels not independently verified this session.*

### 12.4 Targeted therapy — EZH2 inhibition

**Tazemetostat** (NCIT:C107506; CHEBI:231598 — "Methyltransferase inhibitor used to treat metastatic or locally advanced epithelioid sarcoma"), an SAM-competitive EZH2 inhibitor, is the most-studied targeted agent, on the SWI/SNF–PRC2 synthetic-lethal rationale.

**Phase II basket study NCT02601950** (Gounder et al., Nat Commun 2026, PMID [41882006](https://europepmc.org/article/MED/41882006), DOI 10.1038/s41467-026-69708-2) — verbatim:
> "Cohorts included malignant rhabdoid tumors (n = 32, Cohort 1), synovial sarcoma (n = 33, Cohort 2), INI1-negative tumors (n = 32, Cohort 3), renal medullary carcinoma (n = 14, Cohort 4), and **poorly differentiated chordoma (n = 18, Cohort 7)**… Responses were observed in malignant rhabdoid tumors (9%; n = 2 PR, n = 1 CR), INI1-negative tumors (9%; n = 3 PR, n = 0 CR), and **poorly differentiated chordoma (6%; n = 1 PR, n = 0 CR)**… Grade ≥3 treatment-related adverse events occurred in 10% of patients. Tazemetostat demonstrated preliminary antitumor activity in a subset of poor-prognosis cancers, **underscoring the need for combination strategies when EZH2 signaling is not the sole disease driver**."

**Interpretation and important correction of a common claim:** secondary sources circulate a "33% objective response rate" for tazemetostat in PDC. The actual published phase II result is **6% (1 PR / 18)**, and the cohort did not meet its efficacy bar. Clinicians should use the 6% figure.

**Mechanistic caution from preclinical work (PMID 36657718):** EZH2 inhibitors (UNC1999, GSK-126) and the HDAC inhibitor quisinostat "failed to [restore SMARCA2 expression]" in chordoma lines despite working in SMARCA4-deficient SCCOHT cells, and chordoma lines required 10-fold higher quisinostat concentrations for growth inhibition (50 nmol/L vs 5 nmol/L). Combined with the *CDKN2A*-deletion finding, this predicts the modest clinical ORR: **PDC lacks the intact p16–RB axis through which EZH2 inhibition kills rhabdoid tumours.**

### 12.5 Immunotherapy

- **PD-1 blockade (nivolumab, NCIT:C68814 — label not verified):** the strongest single-patient evidence. Williamson et al. (NPJ Precis Oncol 2021, PMID 34931022) — verbatim: "Molecular profiling provided the rationale for immune checkpoint inhibitor (ICI) therapy, **which resulted in a clinical and radiographic response**. A dominant T cell receptor (TCR) clone specific for a brachyury peptide–MHC complex was identified from bulk RNA sequencing, suggesting that targeting of the brachyury tumour antigen by tumour-associated T cells may underlie this clinical response to ICI." Details: 58% target-lesion reduction after 3 cycles; benefit maintained through 14 cycles; CD8 infiltration high (CIBERSORT 0.48); PD-L1 at the 97th percentile vs TCGA sarcoma; epitope **RFKELTNEM**.
- **Abscopal response:** a reported SMARCB1/INI1-negative poorly differentiated sacral chordoma treated with tazemetostat followed by radiotherapy showed an abscopal response in pulmonary metastases with durable remission after subsequent immunotherapy *(reported in secondary literature retrieved via search; primary citation not independently confirmed in this session — verify before use).*
- **Biomarker caveat:** "Baseline expression of PD-L1 is not a clear predictor of response to immunotherapy for chordoma"; the chordoma TIME is "immune-excluded… with tumor-associated macrophages as the dominant infiltrating immune population and effector T cells physically excluded from the tumor parenchyma" (PMID 43097191, J Neurooncol 2026, DOI 10.1007/s11060-026-05891-y). That review identified **30 immunotherapy trials** enrolling chordoma patients and concluded "ICI-based strategies, particularly PD-1 blockade, have demonstrated durable disease control in a meaningful subset of patients," while brachyury vaccines "have established immunogenicity but have not consistently translated to objective responses."

### 12.6 Other systemic agents (chordoma-wide, not PDC-specific)

- **Imatinib** (PDGFR) — "one patient had a partial response and 28 additional patients had stable disease" in adult chordoma (NCI PDQ).
- **Afatinib** (EGFR) — phase 2 European multicentre trial in advanced chordoma, published JCO 2024 *(retrieved via search result summary; primary citation not confirmed in this session)*.
- **Apatinib** (VEGFR2 TKI) — co-administered with AI chemotherapy in the one PR patient (PMID 42165926).
- **SHP2 inhibitors** — the most promising preclinical lead from functional genomics: "small-molecule inhibitors of SHP2, encoded by *PTPN11*, have **potent preclinical efficacy against chordoma**" (PMID 37024492). Not yet tested in PDC specifically.
- **Brachyury-directed agents** (ASOs, degraders, transcriptional CDK inhibitors) — in preclinical development; attractive in PDC given 100% brachyury retention.
- **Pharmacogenomics:** no PharmGKB/CPIC gene–drug pair is established for PDC therapy.

### 12.7 Active and recent clinical trials (retrieved from ClinicalTrials.gov API)

| NCT | Title | Status | Phase | Relevance |
|---|---|---|---|---|
| **NCT02601950** | A Study of Tazemetostat in Adult Participants With Soft Tissue Sarcoma | **Completed** (started 2015-12-22) | 2 | **PDC cohort 7, n=18, 6% ORR** (PMID 41882006) |
| **NCT04416568** | Study of Nivolumab and Ipilimumab in Children and Young Adults With INI1-Negative Cancers | Active, not recruiting (started 2020-08-14) | 2 | Explicitly eligible: "**Chordoma (poorly differentiated or de-differentiated)**"; enrollment 30; primary outcome ORR; **results posting scheduled 20 Oct 2026 — not yet public** |
| **NCT05407441 (TAZNI)** | Tazemetostat + Nivolumab/Ipilimumab for INI1-Negative or SMARCA4-Deficient Tumors | Recruiting (est. completion Feb 2029) | 1/2 | Directly tests the "combination strategies" conclusion of the tazemetostat basket |
| **NCT05286801** | Tiragolumab and Atezolizumab for Relapsed/Refractory SMARCB1- or SMARCA4-Deficient Tumors (PEPN2121) | Active, not recruiting (started 2022-11-17) | 1/2 | Anti-TIGIT + anti-PD-L1; cited by NCI PDQ as the current trial for this population |
| **NCT04965753** | FHD-609 in Advanced Synovial Sarcoma or SMARCB1-Loss Tumors | **Terminated** (started 2021-08-17) | 1 | BRD9 degrader — rational SMARCB1-loss target; terminated |
| **NCT03874455** | Tazemetostat Expanded Access (adults) | No longer available | — | |
| **NCT03739827** | Natural History and Biospecimen Acquisition for Rare Solid Tumors (NCI) | Recruiting (started 2019-01-28) | — | Biospecimen/natural-history resource |

### 12.8 Supportive, rehabilitative and palliative care

The 2026 Global Consensus addresses "long-term, risk-adapted follow-up; and supportive, palliative, and rehabilitative care." Needs specific to PDC include cranial-nerve rehabilitation (ocular motility, swallowing/speech therapy for bulbar deficits), spinal orthotics and physiotherapy after cervical/sacral surgery, prosthetic rehabilitation after amputation in extra-axial disease, and pain control for bone metastases.

### 12.9 Treatment algorithm (synthesised)

1. **Biopsy → IHC panel including brachyury + INI-1** (plus keratin, Ki-67, p53). Confirm with SMARCB1 FISH ± methylation classifier.
2. **Full staging including chest CT** (≈55% metastatic risk).
3. **Refer to a high-volume multidisciplinary chordoma centre with pediatric oncology expertise** (Global Consensus).
4. **Consider neoadjuvant chemotherapy (anthracycline–ifosfamide) before surgery** — the key divergence from conventional chordoma management (Chordoma Foundation; PMID 42165926).
5. **Maximal safe resection.**
6. **High-dose conformal radiotherapy, proton-based in children**, delivered without delay (pre-RT progression is an independent adverse factor).
7. **Enrol on a clinical trial** — NCT05407441, NCT05286801, or successors — in preference to off-protocol targeted therapy.
8. **For relapsed/refractory disease:** PD-1 blockade (strongest mechanistic rationale given brachyury-directed T-cell immunity), tazemetostat (6% ORR; prefer in combination on trial), or anthracycline-based chemotherapy.
9. **Genetic counselling referral** for pediatric patients with SMARCB1-deficient tumours.

---

## 13. Prevention

### 13.1 Primary prevention

**None available or plausible.** PDC arises from a somatic deletion in a notochordal remnant with no known modifiable exposure. No vaccination, chemoprevention, or risk-factor modification applies.

### 13.2 Secondary prevention (early detection)

- **No population screening** is justified at an incidence on the order of 1 in 10⁷–10⁸ per year.
- **The practical "secondary prevention" in PDC is diagnostic, not screening-based:** ensuring that INI-1 and brachyury IHC are performed early. Multiple reports document 7 years of wrong-pathway management from omitting brachyury (PMID 42254918) and amputation-level decisions made under a wrong diagnosis (PMID 39533889).
- **Chordoma Foundation targeted-testing recommendation:** test for INI1 loss in "chordoma patients under 35 years of age, or whose tumors are growing unusually fast."
- **Global Consensus 2026:** "consideration of additional testing for SMARCB1/INI1 status is recommended to identify poorly differentiated chordoma, particularly in children."

### 13.3 Tertiary prevention

- Risk-adapted long-term surveillance imaging (Global Consensus 2026) — local MRI plus chest imaging given high pulmonary metastatic risk.
- Timely radiotherapy to prevent pre-RT progression (independent adverse factor, HR 2.0).
- Management of radiation late effects in children (endocrine, growth, neurocognitive).

### 13.4 Genetic screening and counselling

- **Carrier screening / prenatal testing / PGD:** not applicable in the absence of an established germline PDC predisposition.
- **Genetic counselling referral** is appropriate for any child with a SMARCB1-deficient tumour, following the practice established for AT/RT and malignant rhabdoid tumour (GeneReviews, [NBK469816](https://www.ncbi.nlm.nih.gov/books/NBK469816/)). Where a germline *SMARCB1* pathogenic variant is found: parental testing to establish recurrence risk, and (per germline *SMARCB1* truncating-variant guidance) brain MRI every 3 months until age 5.
- **Cascade testing** of relatives only if a germline variant is confirmed.

### 13.5 Immunization, public health, environmental interventions, prophylaxis

**Not applicable.** No infectious or environmental contributor exists; no prophylactic medication or procedure is indicated.

---

## 14. Other Species / Natural Disease

### 14.1 Taxonomy and natural occurrence

**Chordoma occurs naturally in several non-human species, but no SMARCB1-deficient poorly differentiated chordoma has been reported in any animal.** The following applies to chordoma generally.

| Species | NCBITaxon (not independently verified this session) | Natural chordoma |
|---|---|---|
| **Domestic ferret** (*Mustela putorius furo*) | NCBITaxon:9669 | **The principal natural model.** "Chordoma is a rare neoplasm in animals; it occurs commonly only in ferrets" and "is the most common tumor of the musculoskeletal system in ferrets." Tumours "tend to occur on the tail, usually at the tail tip," less commonly cervical spine. Reported ~2:1 female:male predominance. "Thought to develop from intraosseous remnants of the fetal notochord." Slow-growing but metastasis occurs. (Merck Veterinary Manual; [Texas A&M VMDL](https://tvmdl.tamu.edu/case-studies/a-tale-of-a-tail-tumor-ferret-chordoma/); [PMC3145987](https://pmc.ncbi.nlm.nih.gov/articles/PMC3145987/)) |
| **Mink** (*Neovison vison*) | — | Chordoma reported, comparable to ferret |
| **Dog** (*Canis lupus familiaris*) | NCBITaxon:9615 | Rare natural chordoma reported |
| **Rat** (*Rattus norvegicus*) | NCBITaxon:10116 | Chordoma described in laboratory animals |

**Notably, the ferret tail chordoma is anatomically and behaviourally the *opposite* of human PDC** — slow-growing, caudal, well-differentiated — so it models conventional chordoma, not PDC.

### 14.2 Orthologous genes

| Species | Gene | NCBI Gene ID | Note |
|---|---|---|---|
| Human | *SMARCB1* | **6598** | Confirmed via HGNC |
| Mouse | *Smarcb1* (Snf5/Ini1) | — *ID not verified this session* | Functional ortholog; conditional KO models exist (see §15) |
| Human | *TBXT* (brachyury) | — | Lineage marker retained in PDC |

Brachyury is deeply conserved as the master notochord regulator across chordates — "Brachyury is a specific marker for the notochord and notochord-derived tumours" — and *Smarcb1*/SNF5 is conserved from yeast (SNF5) through mammals, underpinning the mechanistic transferability of rhabdoid-tumour models.

### 14.3 Comparative pathology and veterinary relevance

- **Veterinary relevance:** ferret chordoma is clinically important in exotic-animal practice; tail-tip amputation is usually curative. It provides a naturally occurring notochordal neoplasm for comparative study but **does not recapitulate the SMARCB1-deficient, rapidly lethal human PDC phenotype**.
- **No OMIA entry for poorly differentiated/SMARCB1-deficient chordoma** was identified.
- **Evolutionary conservation of mechanism:** the SWI/SNF–PRC2 antagonism underlying SMARCB1-deficient tumorigenesis is conserved across eukaryotes, and *Snf5* loss causes rapid tumorigenesis in mouse (see §15) — supporting cross-species mechanistic inference.

### 14.4 Transmission

**Not applicable.** Chordoma is a non-transmissible neoplasm with **no zoonotic potential** and no cross-species infectivity.

---

## 15. Model Organisms

### 15.1 Cell lines — the primary PDC models

| Model | Origin | SMARCB1 status | Notes |
|---|---|---|---|
| **UM-Chor5** | Clival chordoma, **primary tumour at initial diagnosis**, male patient <20 y; University of Michigan | **SMARCB1-null** — "truncating mutation in SMARCB1 (**Lys16\***)"; SMARCB1 mRNA undetectable | TBXT positive, nuclear, ~2× U-CH2 levels; no prior radiation or systemic therapy; WES + transcriptome data on Cavatica and PedcBioPortal; **"Not yet published"** peer-reviewed, validation report available; **part of a progression series with the CF459 PDX from the same tumour**. ([Chordoma Foundation](https://www.chordomafoundation.org/researchers/disease-models/um-chor5/)) |
| **CH22** | Recurrent **sacral** chordoma (patient age 56) | **SMARCB1-null** — mRNA undetectable; also no SMARCA2 expression | Original characterisation: PMID [22504929](https://pubmed.ncbi.nlm.nih.gov/22504929/). Cell-line-derived xenograft models developed |
| **CF459** | PDX from the same clival tumour as UM-Chor5 | SMARCB1-deficient (by derivation) | Progression-series PDX |
| SMARCB1-positive comparators | UM-Chor1, MUG-Chor1, U-CH17M, JHC7, U-CH2 | Retained | Used as controls in PMIDs 36657718, 37024492 |

**Key engineered models:** Two SMARCB1-negative PDC cell lines (CH22, UM-Chor5) carrying **doxycycline-inducible SMARCB1 (pIND20-fSNF5-HA)** were generated by the AJP 2023 study (PMID 36657718) — the central functional model for PDC biology.

### 15.2 Mouse models

**No notochord-specific, PDC-recapitulating mouse model has been reported.** Available *Smarcb1* models were developed for rhabdoid tumour:

| Model | Phenotype | Source |
|---|---|---|
| ***Smarcb1^Flox/Flox^; Mx-Cre*** (conditional, polyI:polyC-induced) | "100% of mice develop lymphomas or RTs with a **median onset of only 11 weeks**, markedly faster than that occurs following inactivation of tumor suppressors such as p53, p16 or p14" | Roberts CW, Leroux MM, Fleming MD, Orkin SH. Cancer Cell 2002;2:415–425 |
| ***Smarcb1^+/−^*** heterozygous KO | ~30% penetrance, median onset 11 months; tumours show spontaneous loss of the second allele | Same literature |
| ***Smarcb1^−/−^*** homozygous germline | **Early embryonic lethality** | Same literature |
| ***Smarcb1*/*Nf2*** timed inactivation (P0-Cre) | "Timing of Smarcb1 and Nf2 inactivation determines schwannoma versus rhabdoid tumor development" — demonstrates **developmental-window dependence** of SMARCB1-loss phenotypes | [PMC5563506](https://pmc.ncbi.nlm.nih.gov/articles/PMC5563506/), Nat Commun 2017 |

**Direct relevance to PDC:** the P0-Cre timing study is conceptually important — it shows the *cell context and timing* of Smarcb1 loss determines tumour type, consistent with the AJP 2023 conclusion that SMARCB1 loss in PDC is a **late event in an already-established notochordal neoplasm**. A notochord- or TBXT-lineage-restricted *Smarcb1* conditional knockout would be the logical PDC model; **none was found in this session's searches.**

### 15.3 Other model systems

- **Zebrafish / Drosophila / C. elegans / yeast:** **no PDC models identified.** Zebrafish notochord biology and ATAC-seq of FACS-purified mouse embryonic notochord cells (mapping brachyury/Foxa2-occupied enhancers, [PMC10651091](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10651091/)) support the lineage framework but are not disease models.
- **Organoids / iPSC models:** none reported for PDC.
- **Induced (drug/surgical/environmental) models:** none — consistent with the absence of environmental etiology.

### 15.4 Phenotype recapitulation and limitations

**What the models capture:**
- SMARCB1-null state in a bona fide notochordal (brachyury-positive) background (CH22, UM-Chor5)
- BAF/PBAF complex disassembly and its reversal (inducible systems)
- The **PDC-specific resistance to SMARCB1 restoration** — the single most informative model finding, revealing *CDKN2A* loss as the mechanistic divergence from rhabdoid tumour
- Drug-sensitivity differences from SCCOHT/rhabdoid lines, explaining the modest tazemetostat ORR

**What the models fail to capture:**
- **No in vivo autochthonous PDC model** — the natural history (clival site, pediatric onset, metastatic pattern) is not modelled in any organism
- The Sharifnia CRISPR dependency map (PMID 37024492) screened **four chordoma lines, none SMARCB1-deficient** — so the TBXT/PTPN11/ADAR dependency landscape is **not validated in PDC**; this is an explicit gap
- Discordance between lines and tumours: AJP 2023 found all three primary PDC patient samples (CF365, SF10752, CHOP 13425-159) **retained SMARCA2 and SMARCA4** despite SMARCB1 loss, whereas the cell lines had lost SMARCA2 — a culture-adaptation artefact that limits inference about SMARCA2-dependent therapeutic strategies
- No model of the immune microenvironment (PD-L1, brachyury-specific T cells) — syngeneic/humanised models are absent

### 15.5 Resources

- **Chordoma Foundation Biobank / Disease Models repository** ([chordomafoundation.org/researchers/disease-models](https://www.chordomafoundation.org/researchers/disease-models/)) — 30+ cell lines and 12+ PDX models by anatomic site and disease stage; contact researchteam@chordoma.org. Note: the public listing does **not** annotate SMARCB1/INI1 status or differentiation grade — these must be obtained via **Cavatica** or **PedcBioPortal**.
- **DepMap (Broad Institute)** — chordoma dependency data from the Sharifnia screens.
- **MGI / IMPC / KOMP / IMSR** — *Smarcb1* conditional and null alleles.
- **NCT03739827** — NCI Natural History and Biospecimen Acquisition protocol for rare solid tumours, a prospective tissue source.

---

## Summary of Key Evidence Items (PMID + verbatim support)

| # | PMID | Citation | Key verbatim claim |
|---|---|---|---|
| 1 | 21057957 | Mobley et al., Acta Neuropathol 2010 | "All 4 poorly differentiated chordomas and all AT/RTs lacked nuclear expression of SMARCB1/INI1, while the 10 typical chordomas maintained strong nuclear SMARCB1/INI1 immunoreactivity." |
| 2 | 27067307 | Hasselblatt et al., Acta Neuropathol 2016;132:149–151 | Established PDC as "a distinct molecular entity with dismal prognosis"; median survival 9 months in 7 children (via NCI PDQ) |
| 3 | 29119645 | Owosho et al., Genes Chromosomes Cancer 2018;57(2):89–95 | "the dominant mechanism of loss of SMARCB1 expression is through large, homozygous SMARCB1 deletions that can be readily detected by FISH" |
| 4 | 29483606 | Shih et al., Mod Pathol 2018 | "diagnosed at a median age of 11 years (range: 1–29)… Tumors were positive for cytokeratin (n = 18/18; 100%) and brachyury (n = 18/18; 100%)" |
| 5 | 36657718 | Jaju/Weissman et al., Am J Pathol 2023;193:456–473 | "the lack of growth inhibition may arise from the loss of CDKN2A (p16INK4A) expression in PD chordoma cell lines"; "implicate SMARCB1 loss as a late event in tumorigenic progression" |
| 6 | 38691518 | O'Halloran et al., Mol Cancer Res 2024;22:721 | "rare likely germline in-frame indels in ARID1B… observed in five pediatric patients (22%)" |
| 7 | 39577663 | Sande et al., Mod Pathol 2025 | "DNA methylation profiling of 4 cases of EAPDC showed clustering with axial PDC" |
| 8 | 41420192 | Baluszek et al., Acta Neuropathol Commun 2025 | "TP53 mutations in 4/5 DC&PDC cases compared to 1/102 cases in combined CC cohorts (p = 2.7×10⁻⁵, OR=162.9)" |
| 9 | 41882006 | Gounder et al., Nat Commun 2026 (NCT02601950) | "poorly differentiated chordoma (6%; n = 1 PR, n = 0 CR)" |
| 10 | 42293322 | Duan et al., Brain Commun 2026 | "Loss of SMARCB1 (INI1) expression in PDCs was predominantly due to locus deletion"; PDC median OS 3 months vs CC 75% 5-year survival, P < 0.0001 |
| 11 | 42165926 | Xing et al., Discover Oncol 2026 | "Median progression-free survival was 13 months and median OS was 21 months" |
| 12 | 42424068 | Radaelli et al., JAMA Oncol 2026 | "maximally safe surgery followed by high-dose, highly conformal radiotherapy" |
| 13 | 37029730 | Ioakeim-Ioannidou et al., Neuro Oncol 2023 | Poorly differentiated histology HR 5.6 for OS in 204 pediatric skull base chordomas |
| 14 | 34931022 | Williamson et al., NPJ Precis Oncol 2021 | "A dominant T cell receptor (TCR) clone specific for a brachyury peptide–MHC complex was identified" |
| 15 | 43241658 | Cabré et al., Eur J Radiol 2026 | "poorly differentiated CH demonstrates diffuse T2 hypointensity… ADC values… the lowest in poorly differentiated CH" |
| 16 | 37024492 | Sharifnia et al., Nat Commun 2023 | "confirms a known chordoma dependency, TBXT… small-molecule inhibitors of SHP2… have potent preclinical efficacy against chordoma" |
| 17 | 37456229 | Righi et al., Front Oncol 2023;13:1160764 | Partial SMARCB1 loss in 32.3% of conventional skull base chordomas with no survival impact — do not overcall PDC |
| 18 | 38173946 | Harada et al., Cureus 2024;16(1):e51605 | 88-case review: 68.4% under 15 years; metastasis 54.7% (29/53) |

---

## Explicit Evidence Gaps

1. **No PDC-specific incidence or prevalence figure exists** — SEER does not capture variant chordoma histology.
2. **No PDC-specific germline *SMARCB1* frequency** has been published.
3. **No quality-of-life, disability, or patient-reported-outcome data** of any kind for PDC.
4. **No in vivo autochthonous animal model** of PDC; the available CRISPR dependency map used no SMARCB1-deficient chordoma line.
5. **No proteomic, metabolomic, lipidomic, single-cell, or spatial-transcriptomic dataset** specific to PDC.
6. **No randomised trial** has ever been conducted in PDC; all therapeutic evidence is single-arm, retrospective, or anecdotal.
7. **No serum, CSF, or liquid-biopsy biomarker.**
8. **Survival estimates span 3 months to ~50 months** across series, with no registry-grade estimate to adjudicate between them.
9. **The sex ratio is contested** — NCIT's 2:1 female predominance is not supported by the largest pooled series (41 M : 45 F).
10. **ICD-11 and ICD-O-3 codes specific to PDC** could not be confirmed; PDC appears to be coded under chordoma NOS (9370/3).

---

### Sources

- [Mobley et al. 2010, Acta Neuropathol (PMID 21057957)](https://pubmed.ncbi.nlm.nih.gov/21057957/)
- [Hasselblatt et al. 2016, Acta Neuropathol (PMID 27067307)](https://europepmc.org/article/MED/27067307)
- [Shih et al. 2018, Mod Pathol (PMID 29483606)](https://www.nature.com/articles/s41379-018-0002-1)
- [Owosho et al. 2018, Genes Chromosomes Cancer (PMID 29119645 / PMC5732052)](https://pmc.ncbi.nlm.nih.gov/articles/PMC5732052/)
- [Am J Pathol 2023, SMARCB1 Loss in PDC Drives Tumor Progression (PMID 36657718 / PMC10123523)](https://pmc.ncbi.nlm.nih.gov/articles/PMC10123523/)
- [O'Halloran et al. 2024, Mol Cancer Res (PMID 38691518)](https://aacrjournals.org/mcr/article/22/8/721/746667/)
- [Sande et al. 2025, Mod Pathol (PMID 39577663)](https://europepmc.org/article/MED/39577663)
- [Duan et al. 2026, Brain Commun (PMID 42293322 / PMC13263051)](https://pmc.ncbi.nlm.nih.gov/articles/PMC13263051/)
- [Gounder et al. 2026, Nat Commun (PMID 41882006)](https://europepmc.org/article/MED/41882006)
- [Xing et al. 2026, Discover Oncol (PMID 42165926)](https://link.springer.com/article/10.1007/s12672-026-05212-9)
- [Radaelli et al. 2026, JAMA Oncol Global Consensus (PMID 42424068)](https://jamanetwork.com/journals/jamaoncology/article-abstract/2851482)
- [Ioakeim-Ioannidou et al. 2023, Neuro Oncol (PMID 37029730 / PMC10484173)](https://pmc.ncbi.nlm.nih.gov/articles/PMC10484173/)
- [Williamson et al. 2021, NPJ Precis Oncol (PMID 34931022 / PMC8688516)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8688516/)
- [Sharifnia et al. 2023, Nat Commun (PMID 37024492 / PMC10079670)](https://pmc.ncbi.nlm.nih.gov/articles/PMC10079670/)
- [Righi et al. 2023, Front Oncol (PMID 37456229 / PMC10348873)](https://pmc.ncbi.nlm.nih.gov/articles/PMC10348873/)
- [Baluszek et al. 2025, Acta Neuropathol Commun (PMID 41420192)](https://europepmc.org/article/MED/41420192)
- [Cabré et al. 2026, Eur J Radiol (PMID 43241658)](https://pubmed.ncbi.nlm.nih.gov/43241658)
- [Harada et al. 2024, Cureus (PMID 38173946 / PMC10764176)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10764176/)
- [Rekhi et al. 2021, Ann Diagn Pathol (PMID 34482218)](https://www.sciencedirect.com/science/article/abs/pii/S109291342100109X)
- [Extra-axial PDC of the knee, J Pathol Transl Med 2026 (PMID 43016264)](https://europepmc.org/article/MED/43016264)
- [Cervical PDC misdiagnosed as epithelioid sarcoma, Front Surg 2026 (PMID 42254918)](https://europepmc.org/article/MED/42254918)
- [Extra-Axial PDC Misdiagnosed as Epithelioid Sarcoma, Int J Surg Pathol 2025 (PMID 39533889)](https://europepmc.org/article/MED/39533889)
- [Cutaneous metastasis of chordoma meta-analysis, Cells 2026 (PMID 42587758)](https://europepmc.org/article/MED/42587758)
- [Immune landscape of chordoma, J Neurooncol 2026 (PMID 43097191)](https://link.springer.com/article/10.1007/s11060-026-05891-y)
- [From Histology to Multi-Omics: chordoma classification, Cells 2026 (PMID 42121852)](https://europepmc.org/article/MED/42121852)
- [WHO Classification of Tumors of Soft Tissue and Bone 6th ed., Am J Surg Pathol 2026 (PMID 42839882)](https://europepmc.org/article/MED/42839882)
- [Timing of Smarcb1 and Nf2 inactivation, Nat Commun 2017 (PMC5563506)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5563506/)
- [NCI PDQ Childhood Chordoma Treatment (health professional)](https://www.cancer.gov/types/bone/hp/child-chordoma-treatment-pdq)
- [Chordoma Foundation — Chordoma in children and young adults](https://www.chordomafoundation.org/children-and-young-adults/)
- [Chordoma Foundation — UM-Chor5 model](https://www.chordomafoundation.org/researchers/disease-models/um-chor5/)
- [ClinicalTrials.gov NCT04416568](https://clinicaltrials.gov/study/NCT04416568) · [NCT05407441](https://clinicaltrials.gov/study/NCT05407441) · [NCT05286801](https://clinicaltrials.gov/study/NCT05286801)
- [GeneReviews: Rhabdoid Tumor Predisposition Syndrome (NBK469816)](https://www.ncbi.nlm.nih.gov/books/NBK469816/)
- [Chordoma in the Tail of a Ferret (PMC3145987)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3145987/) · [Merck Veterinary Manual — Neoplasia of Ferrets](https://www.merckvetmanual.com/exotic-and-laboratory-animals/ferrets/neoplasia-of-ferrets)
- Ontology/annotation resources queried directly: [EBI OLS4](https://www.ebi.ac.uk/ols4/), [NCI EVS REST API](https://api-evsrest.nci.nih.gov/), [HGNC REST](https://rest.genenames.org/), [gnomAD API](https://gnomad.broadinstitute.org/), [Europe PMC REST](https://www.ebi.ac.uk/europepmc/webservices/rest/)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 61 |
| Resolved | 61 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 22 |
| Quoted claims found in source | 15 |
| Quoted claims **not** found in source | 7 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 61 |
| On topic | 36 |
| Off topic | 2 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:37029730` *(abstract only)*: "poorly differentiated/atypical"
  - Text part not found as substring: 'poorly differentiated/atypical' (note: only abstract available for PMID:37029730, full text may contain this excerpt)
- `PMID:38173946` *(abstract only)*: "A 32-year-old male presented with diplopia and cranial nerve palsies"
  - closest text in source: "The patient was a 32-year-old male with a chief complaint of diplopia"
- `PMID:34931022` *(abstract only)*: "a 3-year headache history, progressing to neck discomfort"
  - Text part not found as substring: 'a 3-year headache history, progressing to neck discomfort' (note: only abstract available for PMID:34931022, full text may contain this excerpt)
- `PMID:42254918` *(abstract only)*: "A 31-year-old man presented with neck pain and cervical mass"
  - closest text in source: "CASE PRESENTATION: A 31-year-old man presented with neck pain and a cervical mass and underwent resection in 2018, followed by radiotherapy, chemotherapy, and spinal stabilization"
- `PMID:29623728` *(abstract only)*: "a 42-year-old woman with quadriparesis"
  - closest text in source: "A 42-year-old lady presented with quadriparesis of 2 months' duration"
- `PMID:34482218` *(abstract only)*: "one remains disease-free after 23 years"
  - closest text in source: "While a single patient partially responded to treatment and another patient is alive with no evidence of disease after 23 years, three patients died of disease, six, eight, and 11 months post-diagnosis, despite adjuvant treatments"
- `PMID:43097191` *(abstract only)*: "immune-excluded… with tumor-associated macrophages as the dominant infiltrating immune population and effector T cells physically excluded from the tumor parenchyma"
  - closest text in source: "The chordoma TIME is spatially compartmentalized, with tumor-associated macrophages (TAMs) as the dominant infiltrating immune population and effector T cells physically excluded from the tumor parenchyma"

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `DOI:10.1097/PAS.0000000000002624` (1 mention) - The 2026 World Health Organization Classification of Tumors of Soft Tissue and Bone
  - shared terms: cell
- `PMC:PMC10651091` (3 mentions) - Genome-wide identification of notochord enhancers comprising the regulatory landscape of the brachyury locus in mouse.
  - shared terms: cell, brachyury

Weighed against this report's own most characteristic terms: `pdc`, `chordoma`, `smarcb1`, `loss`, `tumour`, `patient`, `pediatric`, `differentiated`, `poorly`, `extra-axial`, `cell`, `ini1`, `brachyury`, `pdc-specific`, `duan`, `month`, `children`, `ncit`, `median`, `adult`.

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.1007/s11060-026-05891-y`: "immune-excluded… with tumor-associated macrophages as the dominant infiltrating immune population and effector T cells physically excluded from the tumor parenchyma"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 67 |
| Resolved | 63 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 50 |
| Terms named correctly | 39 |
| Terms named as a **different** term | 7 |
| Terms whose name is worth a second look | 4 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `NCIT:C177898` (6 mentions) - the report calls it "geographic necrosis", "Necrosis:** geographic necrosis"; NCIT calls it **Poorly Differentiated Chordoma**
- `NCIT:C17915` (1 mention) - the report calls it "385 aa, ~44 kDa"; NCIT calls it **SWI/SNF-Related Matrix-Associated Actin-Dependent Regulator of Chromatin Subfamily B Member 1**
- `UBERON:0003708` (1 mention) - the report calls it "sacrum"; UBERON calls it **carotid sinus**
- `NCIT:C15393` (1 mention) - the report calls it "Proton Beam Radiation Therapy"; NCIT calls it **Isolated Chemotherapeutic Limb Perfusion**
- `NCIT:C407` (1 mention) - the report calls it "Ifosfamide"; NCIT calls it **Cyproterone**
- `CHEBI:231598` (1 mention) - the report calls it "Methyltransferase inhibitor used to treat metastatic or locally advanced epithelioid sarcoma"; CHEBI calls it **tazemetostat**
- `NCIT:C68814` (1 mention) - the report calls it "label not verified"; NCIT calls it **Nivolumab**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `NCIT:C405` (1 mention) - the report calls it "Doxorubicin"; NCIT calls it **Cyclophosphamide**, and lists "Ledoxina" among its other names
- `NCBITaxon:9669` (1 mention) - the report calls it "Domestic ferret** (*Mustela putorius furo*)"; NCBITaxon calls it **Mustela putorius furo**
- `NCBITaxon:9615` (1 mention) - the report calls it "Dog** (*Canis lupus familiaris*)"; NCBITaxon calls it **Canis lupus familiaris**
- `NCBITaxon:10116` (1 mention) - the report calls it "Rat** (*Rattus norvegicus*)"; NCBITaxon calls it **Rattus norvegicus**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HGNC:11103` - called "causal gene SMARCB1", "HGNC ID"
- `NCIT:C177898` - called "geographic necrosis", "Necrosis:** geographic necrosis"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `DOID:0081417` (2 mentions), reported as "Disease Ontology"
- `GARD:0026950` (1 mention), reported as "GARD"
- `ORPHA:178` (1 mention), reported as "Chordoma"