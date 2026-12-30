---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-18T20:36:30.206305'
end_time: '2026-12-18T20:41:33.771551'
duration_seconds: 303.57
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Hereditary Plasma Platelet-Activating Factor Acetylhydrolase Deficiency
  mondo_id: MONDO:0013663
  category: Genetic
  causal_genes: PLA2G7
  omim_id: OMIM:614278
  synonyms: platelet-activating factor acetylhydrolase deficiency (disease)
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
  - claude-opus-5-5
  web_search_requests: 6
  num_turns: 13
  total_cost_usd: 0.9947104050000001
  session_id: 25e737c5-22b7-43dd-ada5-3fad67207fe0
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 83
  retrieval_calls: 81
  assistant_text_blocks: 4
citation_count: 21
reference_validation:
  total_references: 37
  verified: 37
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 18
  quotes_valid: 16
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:27940953
  - PMID:25874928
  relevance_assessed: 37
  on_topic: 23
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 46
  verified: 44
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 35
  labels_matching: 17
  labels_mismatched: 16
  mislabelled_terms:
  - term_id: GO:0003847
    reported_labels:
    - exact
    ontology_label: 1-alkyl-2-acetylglycerophosphocholine esterase activity
  - term_id: GO:0046469
    reported_labels:
    - exact
    - platelet activating factor metabolic process
    ontology_label: platelet activating factor metabolic process
  - term_id: GO:0009395
    reported_labels:
    - exact
    - phospholipid catabolic process
    ontology_label: phospholipid catabolic process
  - term_id: GO:0006954
    reported_labels:
    - exact
    - inflammatory response
    ontology_label: inflammatory response
  - term_id: GO:0034362
    reported_labels:
    - exact
    ontology_label: low-density lipoprotein particle
  - term_id: GO:0034364
    reported_labels:
    - exact
    ontology_label: high-density lipoprotein particle
  - term_id: GO:0034440
    reported_labels:
    - exact
    - lipid oxidation
    ontology_label: lipid oxidation
  - term_id: UBERON:0001969
    reported_labels:
    - exact
    - blood plasma
    ontology_label: blood plasma
  - term_id: UBERON:0002048
    reported_labels:
    - exact
    - lung
    ontology_label: lung
  - term_id: UBERON:0002185
    reported_labels:
    - exact
    - bronchus
    ontology_label: bronchus
  - term_id: UBERON:0000955
    reported_labels:
    - exact
    - brain
    ontology_label: brain
  - term_id: UBERON:0002107
    reported_labels:
    - exact
    - liver
    ontology_label: liver
  - term_id: CHEBI:60479
    reported_labels:
    - exact
    - lysophosphatidylcholine
    ontology_label: lysophosphatidylcholine
  - term_id: CHEBI:747911
    reported_labels:
    - exact
    - darapladib
    ontology_label: darapladib
  - term_id: NCBITaxon:9606
    reported_labels:
    - exact
    - Homo sapiens
    ontology_label: Homo sapiens
  - term_id: NCBITaxon:10090
    reported_labels:
    - exact
    - Mus musculus
    ontology_label: Mus musculus
  labels_variant: 2
  not_configured: 1
  not_configured_terms:
  - MGI:1351327
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Hereditary Plasma Platelet-Activating Factor Acetylhydrolase Deficiency
- **MONDO ID:** MONDO:0013663 (if available)
- **Causal gene(s):** PLA2G7
- **OMIM:** OMIM:614278
- **Synonyms:** platelet-activating factor acetylhydrolase deficiency (disease)
- **Category:** Genetic

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Hereditary Plasma Platelet-Activating Factor Acetylhydrolase Deficiency** covering all of the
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

I'm collecting key primary papers on the PLA2G7 V279F loss-of-function variant. Next I'll pull the PubMed abstracts and identifiers, then write the report.

## Follow-up: targeted PubMed searches and identifier lookups

Searches used `retmax=5`. The efetch results below are verbatim unless marked as summary-only. For the batch that was truncated, the tool returned a model-extracted summary for the last part, so I have marked those records as summary-only and unverified.

### Searches (item number, query, count, IDs)

1. **Miwa[au] AND acetylhydrolase AND asthmatic children**: 2 hits. 2589978, 3198761
2. **Yamada[au] AND acetylhydrolase AND (coronary OR myocardial) AND G994**: 5 hits. 11501940, 10781653, 9799208, 9472966, 9245731
3. **Hiramoto[au] AND acetylhydrolase AND stroke**: 2 hits. 9759612, 9412624
4. **Kruse[au] AND acetylhydrolase AND atopy**: 1 hit. 10733466
5. **Polfus[au] AND PLA2G7**: 2 hits. 29169030, 27940953
6. **STABILITY darapladib White 2014 N Engl J Med** and **darapladib stable coronary heart disease N Engl J Med**: both return 1 hit, 24678955
7. **darapladib SOLID-TIMI 52 JAMA**: 2 hits. 29710336, 25173516
8. **Jang[au] AND V279F AND Korean**: 3 hits. 21490708, 20080080, 16787988
9. **Q281R acetylhydrolase**: 0 hits. The Q281R paper (9245731, below) was found only through the Yamada search, using the wording "Gln281-->Arg".
10. **Henderson[au] AND Lp-PLA2 AND airway**: 2 hits. 10934081, 10706731. **Lp-PLA2 deficient mice necrotizing enterocolitis**: 1 hit, 20531249. The Lp-PLA2 term maps to the rPAF-AH/Lp-PLA2 concept, so these are mostly rPAF-AH studies.
11. **Lp-PLA2 deficient mice myocardial infarction bone marrow**: 1 hit, 26232205
12. **PAF acetylhydrolase deficiency Japanese prevalence (Kawasaki OR lupus OR sepsis)**: 1 hit, 16027700

### Efetch records

**Miwa (item 1)**
- **2589978** | Miyake T, Miwa M | 1989 | Arerugi | "[Influence of theophylline and corticosteroid preparations on serum PAF acetylhydrolase activity in asthmatic children]" (Japanese-language article; bracketed title is the translation)
  - Quote: "PAF AH in asthmatic children is very stable"
- **3198761** | Miwa M | 1988 | J Clin Invest 82(6):1983-91 | "Characterization of serum platelet-activating factor (PAF) acetylhydrolase. Correlation between deficiency of serum PAF acetylhydrolase and respiratory symptoms in asthmatic children."
  - Quote: "deficiency in serum PAF acetylhydrolase might be one of the factors leading to severe respiratory symptoms"
  - Note: 32 deficient subjects were found among 816 healthy Japanese adults.

**Yamada (item 2)**
- **11501940** | Yamada Y | 2001 | J Hum Genet 46(8):436-41 | "Association of a G994 --> T (Val279 --> Phe) polymorphism of the plasma platelet-activating factor acetylhydrolase gene with myocardial damage in Japanese patients with nonfamilial hypertrophic cardiomyopathy."
  - Quote: "this polymorphism is unlikely to be a causative factor for this condition"
- **10781653** | Yamada Y | 2000 | Atherosclerosis 150(1):209-16 | "Correlations between plasma platelet-activating factor acetylhydrolase (PAF-AH) activity and PAF-AH genotype, age, and atherosclerosis in a Japanese population."
  - Quote: "may be one of the genetic determinants for atherosclerotic disease in the Japanese population"
- **9799208** | Ichihara S (Yamada Y is a coauthor) | 1998 | Circulation 98(18):1881-5 | "Association of a G994-->T missense mutation in the plasma platelet-activating factor acetylhydrolase gene with genetic susceptibility to nonfamilial dilated cardiomyopathy in Japanese."
  - Quote: "is associated with nonfamilial DCM in Japanese subjects"
- **9472966** | Yamada Y | 1998 | Metabolism 47(2):177-81 | "Identification of the G994--> T missense in exon 9 of the plasma platelet-activating factor acetylhydrolase gene as an independent risk factor for coronary artery disease in Japanese men."
  - Quote: "is an independent risk factor for CAD in Japanese men, especially low-risk individuals"
  - Note: 454 MI patients and 602 controls.
- **9245731** | Yamada Y | 1997 | Biochem Biophys Res Commun 236(3):772-5 | "Loss of activity of plasma platelet-activating factor acetylhydrolase due to a novel Gln281-->Arg mutation."
  - Quote: "the Gln281-->Arg substitution appears responsible for the loss of plasma PAF acetylhydrolase activity"
  - Note: this is the Q281R paper. It was missed by the Q281R search because the record uses the wording "Gln281-->Arg".

**Hiramoto (item 3)**
- **9759612** | Yoshida H (Hiramoto M is a coauthor) | 1998 | Thromb Haemost 80(3):372-5 | "A mutation in plasma platelet-activating factor acetylhydrolase (Val279Phe) is a genetic risk factor for cerebral hemorrhage but not for hypertension."
  - Quote: "PAF acetylhydrolase deficiency may be a genetic risk factor for vascular diseases"
  - Note: the prevalence was higher in brain hemorrhage patients than in controls.
- **9412624** | Hiramoto M | 1997 | Stroke 28(12):2417-20 | "A mutation in plasma platelet-activating factor acetylhydrolase (Val279-->Phe) is a genetic risk factor for stroke."
  - Quote: "plasma PAF acetylhydrolase deficiency may be a risk factor for stroke"

**Kruse (item 4)**
- **10733466** | Kruse S | 2000 | Am J Hum Genet 66(5):1522-30 | "The Ile198Thr and Ala379Val variants of plasmatic PAF-acetylhydrolase impair catalytical activities and are associated with atopy and asthma."
  - Quote: "two PAFAH variants seem to play a key role in atopic and asthmatic processes in Caucasian populations" (this is about 105 characters)

**Polfus (item 5)**
- **29169030** | Garg PK (Polfus LM is a coauthor) | 2018 | Atherosclerosis 268:12-18 | "Lipoprotein-associated phospholipase A(2) and risk of incident peripheral arterial disease: Findings from The Atherosclerosis Risk in Communities study (ARIC)."
  - Quote: "PLA2G7 variants were not associated with a lower risk of PAD in both white carriers"
- **27940953** | Gregson JM (Polfus LM is a coauthor) | 2017 | Eur J Prev Cardiol 24(5):492-504 | "Genetic invalidation of Lp-PLA(2) as a therapeutic target: Large-scale study of five functional Lp-PLA(2)-lowering alleles."
  - Quote: "none of a series of Lp-PLA(2)-lowering alleles was related to coronary heart disease risk"
  - Quote: "suggesting that Lp-PLA(2) is unlikely to be a causal risk factor"
  - Note: this is the Mendelian randomization study covering V279F and other PLA2G7 variants.

**Darapladib (items 6 and 7)**
- **24678955** | STABILITY Investigators; White HD (first author listed as the consortium) | 2014 | N Engl J Med 370(18):1702-11 | "Darapladib for preventing ischemic events in stable coronary heart disease."
  - Quote: "we randomly assigned 15,828 patients with stable coronary heart disease"
  - Quote: "darapladib did not significantly reduce the risk of the primary composite end point"
- **25173516** | O'Donoghue ML (first author) | 2014 | JAMA 312(10):1006-15 | "Effect of darapladib on major coronary events after an acute coronary syndrome: the SOLID-TIMI 52 randomized clinical trial."
  - **Summary-only, unverified:** the abstract was cut off in the verbatim text, so I cannot quote it verbatim. The summary offered "did not reduce the risk of major coronary events", which I could not check against the page.
- **29710336** | Bergmark BA | 2018 | JAMA Cardiol 3(6):473-480 | "Association of Fibroblast Growth Factor 23 With Recurrent Cardiovascular Events in Patients After an Acute Coronary Syndrome: A Secondary Analysis of a Randomized Clinical Trial."
  - Quote: "independently associated with an increased risk of CV death or heart failure hospitalization"
  - Note: this is a secondary FGF-23 analysis within SOLID-TIMI 52, not the primary trial report.

**Korean V279F (item 8), summary-only, unverified**

The efetch output for these three records was truncated, and the tool returned only a model-extracted summary for them. The bibliographic details below are therefore unverified, and I have no verbatim quotes.
- **21490708** | summary says Jang Y, 2011, PLoS One | summary title: "Carriage of the V279F null allele within the gene encoding Lp-PLA₂ is protective from coronary artery disease in South Korean males."
- **20080080** | summary says Paik JK, 2010, Clin Chim Acta | summary title: "Effects of V279F in the Lp-PLA(2) gene on markers of oxidative stress and inflammation in Koreans." Note: the first author differs from the Jang search term, so Jang is likely a non-first author here.
- **16787988** | summary says Jang Y, 2006, J Clin Endocrinol Metab | summary title: "The Val279Phe variant of the lipoprotein-associated phospholipase A2 gene is associated with catalytic activities and cardiovascular disease in Korean men."

**Henderson and NEC (item 10)**
- **10934081** | Henig NR (Henderson WR Jr is the senior author) | 2000 | Am J Respir Crit Care Med 162(2 Pt 1):523-7 | "Effect of recombinant human platelet-activating factor-acetylhydrolase on allergen-induced asthmatic responses."
  - Quote: "Treatment with rPAF-AH did not significantly reduce either the early- or late-asthmatic response"
  - Note: a human trial of 14 subjects. This is recombinant PAF-AH, not Lp-PLA2 deficiency.
- **10706731** | Henderson WR Jr | 2000 | J Immunol 164(6):3360-7 | "Recombinant human platelet-activating factor-acetylhydrolase inhibits airway inflammation and hyperreactivity in mouse asthma model."
  - Quote: "had a marked effect on late-phase pulmonary inflammation"
  - Note: a mouse study of administered recombinant enzyme, not a knockout.
- **20531249** | Lu J | 2010 | Pediatr Res 68(3):225-30 | "Dual roles of endogenous platelet-activating factor acetylhydrolase in a murine model of necrotizing enterocolitis."
  - Quote: "mortality rates were significantly lower in PAF-AH pups compared with wild-type controls"
  - Quote: "surviving PAF-AH animals were more susceptible to NEC development"
  - Note: this is a PAF-AH knockout mouse study.

**Myocardial infarction, bone marrow (item 11)**
- **26232205** | He S | 2015 | Circ Heart Fail 8(5):980-7 | "Lp-PLA2 Antagonizes Left Ventricular Healing After Myocardial Infarction by Impairing the Appearance of Reparative Macrophages."
  - Quote: "Lp-PLA2 augments the inflammatory response after MI and antagonizes healing"
  - Note: chimeric mice with Lp-PLA2-deficient bone marrow leukocytes.

**Kawasaki disease (item 12)**
- **16027700** | Minami T | 2005 | J Pediatr 147(1):78-83 | "A polymorphism in plasma platelet-activating factor acetylhydrolase is involved in resistance to immunoglobulin treatment in Kawasaki disease."
  - Quote: "is one of the factors for IVIG nonresponse in Japanese patients with acute KD"
  - Note: 76 Japanese children with KD and 112 controls. This is the only Kawasaki record in the search. Lupus and sepsis terms returned nothing additional.

### Identifiers

- **HGNC** (from https://rest.genenames.org/fetch/symbol/PLA2G7): HGNC:9040, symbol PLA2G7, name "phospholipase A2 group VII". Also listed: Entrez 7941, Ensembl ENSG00000146070, UniProt Q13093, OMIM 601690, EC 3.1.1.4. Aliases: PAFAH, LDL-PLA2, Lp-PLA2.
- **MONDO** (from the OLS search): MONDO:0013663, label "platelet-activating factor acetylhydrolase deficiency" (exact match, the only result). IRI: http://purl.obolibrary.org/obo/MONDO_0013663. Exact synonym: "platelet-activating factor acetylhydrolase deficiency (disease)". Related synonym: "PAFAD".

### URLs read

- eutils esearch for each of items 1 to 12 and the alternates in items 6, 7, and 10 (all with retmax=5)
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=2589978,3198761,11501940,10781653,9799208,9472966,9245731,9759612,9412624,10733466&rettype=abstract&retmode=text
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=29169030,27940953,24678955,29710336,25173516,21490708,20080080,16787988&rettype=abstract&retmode=text (truncated; the last three records and 25173516 are summary-only)
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=10934081,10706731,20531249,26232205,16027700&rettype=abstract&retmode=text
- https://rest.genenames.org/fetch/symbol/PLA2G7
- https://www.ebi.ac.uk/ols4/api/search?q=platelet-activating%20factor%20acetylhydrolase%20deficiency&ontology=mondo

## OLS4, dbSNP, ClinVar, and mouse gene lookups

Every ID and label below was retrieved from the OLS4 search API with `exact=true`, unless marked otherwise. "Exact" means the returned label equals the query term. Where no exact label existed, the closest result is listed as such.

### HP

- **asthma**: HP:0002099, label "Asthma" (exact)
- **abnormality of the respiratory system**: HP:0002086, label "Abnormality of the respiratory system" (exact)
- **stroke**: HP:0001297, label "Stroke" (exact)
- **intracerebral hemorrhage**: HP:0001342, label "Cerebral hemorrhage". "Intracerebral hemorrhage" is an exact synonym, not the label. The "cerebral hemorrhage" query returned the same term.
- **myocardial infarction**: HP:0001658, label "Myocardial infarction" (exact)
- **dilated cardiomyopathy**: HP:0001644, label "Dilated cardiomyopathy" (exact)
- **atopy**: no HP result. Returned zero documents.
- **allergy**: HP:0012393, label "Allergy" (exact)
- **Autosomal recessive inheritance**: HP:0000007, label "Autosomal recessive inheritance" (exact)

### GO

- **1-alkyl-2-acetylglycerophosphocholine esterase activity**: GO:0003847 (exact)
- **platelet activating factor metabolic process**: GO:0046469 (exact)
- **phospholipid catabolic process**: GO:0009395 (exact)
- **inflammatory response**: GO:0006954 (exact)
- **extracellular space**: no GO result. Returned zero documents.
- **low-density lipoprotein particle**: GO:0034362 (exact)
- **high-density lipoprotein particle**: GO:0034364 (exact)
- **lipid oxidation**: GO:0034440 (exact)

### CL

- **macrophage**: CL:0000235, label "macrophage" (exact). The second result, CL:0000394 "plasmatocyte", is not an exact match.
- **monocyte**: CL:0000576, label "monocyte" (exact). The second result, CL:0001054 "CD14-positive monocyte", is not an exact match.
- **mast cell**: CL:0000097, label "mast cell" (exact)
- **platelet**: CL:0000233, label "platelet" (exact)
- **hepatocyte**: CL:0000182, label "hepatocyte" (exact)

### UBERON

- **blood plasma**: UBERON:0001969 (exact)
- **lung**: UBERON:0002048 (exact)
- **bronchus**: UBERON:0002185 (exact)
- **brain**: UBERON:0000955 (exact). The second result is an insect structure and is not relevant.
- **heart**: UBERON:0000948 (exact)
- **liver**: UBERON:0002107 (exact)

### CHEBI

- **platelet-activating factor**: no exact-label match. The closest results are CHEBI:52450 "2-O-acetyl-1-O-octadecyl-sn-glycero-3-phosphocholine", CHEBI:44811, CHEBI:36707 "2-acetyl-1-alkyl-sn-glycero-3-phosphocholine", and CHEBI:78103. CHEBI:36707 carries "platelet-activating factor" as a related synonym, and the query "1-O-alkyl-2-acetyl-sn-glycero-3-phosphocholine" is also a related synonym of it.
- **lysophosphatidylcholine**: CHEBI:60479 (exact)
- **darapladib**: CHEBI:747911 (exact)
- **acetate**: CHEBI:30089 (exact). The second result, CHEBI:47622 "acetate ester", is not an exact match.

### NCBITaxon

- **Homo sapiens**: NCBITaxon:9606 (exact)
- **Mus musculus**: NCBITaxon:10090 (exact)

### NCIT

- **darapladib**: NCIT:C72985, label "Darapladib" (exact)
- **genetic counseling**: NCIT:C15240, label "Genetic Counseling" (exact)
- **Corticosteroid**: NCIT:C2322, label "Corticosteroid" (exact). The second result, NCIT:C211 "Therapeutic Corticosteroid", is not an exact match.
- **Genetic Testing**: NCIT:C15709, label "Genetic Testing" (exact)

I did not query "inhaled corticosteroid" because the request accepted "Corticosteroid" as an alternative.

### dbSNP rs76863441 (PLA2G7 V279F)

Source: the eutils esummary for db=snp, id=76863441.
- Gene: PLA2G7 (Gene ID 7941). Function class: missense variant.
- HGVS: NM_005084.4:c.835G>T, NP_005075.3:p.Val279Phe. The genomic change is NC_000006.12:g.46709361C>A (GRCh38 chr6:46709361).
- Clinical significance listed by dbSNP: "risk-factor,benign,pathogenic".
- Global allele frequencies as listed. dbSNP reports the genomic-strand allele. PLA2G7 is on the minus strand, so the dbSNP "A" allele corresponds to the c.835T allele. The frequencies are given on dbSNP's strand and are not converted here:
  - 1000Genomes: A=0.016573 (n=83)
  - 1000Genomes_30X: A=0.014834
  - ExAC: A=0.004848
  - GnomAD_genomes: A=0.002708
  - TOPMED: A=0.002323
  - KOREAN: A=0.117406 (n=344)
  - Korea4K: A=0.120437 (n=871)
  - PAGE_STUDY: A=0.016709
  - TOMMO: A=0.185191 (n=14336)
  - Vietnamese: A=0.058632
  - ALFA: A=0.002487
  - Other studies with small counts are also listed in dbSNP's record, such as Estonian, Qatari, ALSPAC, and PRJEB37584. The SGDP_PRJ and Siberian entries report the C allele (the genomic reference), so they are not on the same allele as the rest.

### ClinVar

- **PLA2G7 search**: esearch db=clinvar, term=PLA2G7 returned 137 records.
- **V279F search**: esearch db=clinvar, term=PLA2G7+V279F returned 1 record, ID 7914.
- **ClinVar 7914**: accession VCV000007914.7, title "NM_005084.4(PLA2G7):c.835G>T (p.Val279Phe)", variant type single nucleotide variant, protein change V279F, molecular consequence missense.
  - Germline classification: "Benign", review status "criteria provided, single submitter", last evaluated 2020/02/24, trait "not provided". This is the only germline classification reported in the summary.
  - Allele frequencies in ClinVar: gnomAD 0.00131 and 0.00271, gnomAD exomes 0.00455, TOPMed 0.00232, ExAC 0.00485, 1000 Genomes 0.01657 (minor allele A).
  - Cross-references: dbSNP 76863441, OMIM 601690.0001, UniProt Q13093#VAR_004268, ClinGen CA119148.

### Mouse Pla2g7

- **NCBI Gene ID**: 27226. Symbol Pla2g7, name "phospholipase A2, group VII (platelet-activating factor acetylhydrolase, plasma)", chromosome 17, map location 17 19.74 cM, organism Mus musculus (taxid 10090).
- **MGI ID**: the NCBI Gene summary does not list an MGI ID. The HGNC record for the human gene cross-references the mouse ortholog as MGI:1351327. That value comes from HGNC, not from the MGI record, and I did not fetch the MGI page.

### URLs read

- https://www.ebi.ac.uk/ols4/api/search?q=<label>&ontology=<hp|go|cl|uberon|chebi|ncbitaxon|ncit>&exact=true, one call per term listed above, plus the HP "allergy" query
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=snp&id=76863441&retmode=json
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&term=PLA2G7&retmax=20
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&term=PLA2G7+V279F&retmax=20
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=clinvar&id=7914&retmode=json
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=gene&term=Pla2g7[sym]+AND+Mus+musculus[orgn]&retmax=5
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=27226&retmode=json

**Scope:** This report covers the disease at MONDO:0013663, platelet-activating factor acetylhydrolase deficiency, caused by loss-of-function variants in **PLA2G7**, HGNC:9040 (PLA2G7). It is a biochemical trait, not a classic disease: an autosomal recessive absence of the plasma enzyme PAF-AH, also called lipoprotein-associated phospholipase A2 (Lp-PLA2). The trait is mainly found in East Asian people. The literature treats it as a possible modifier of asthma severity and vascular risk, not as a disease that reliably causes symptoms.

**How the sources were gathered:** Citations are PubMed records pulled through NCBI E-utilities. Ontology IDs were confirmed through EBI OLS4, and variant data through dbSNP and ClinVar. Quotes are short verbatim excerpts from abstracts. Four records were read only as summaries, because the abstract text came back cut off; they are marked "summary-only" and no quotes are given for them. I did not retrieve Orphanet, ICD-10/11 or MeSH identifiers, so they are reported as "not retrieved."

---

# Hereditary plasma PAF acetylhydrolase deficiency (PLA2G7)

## 1. Disease information

**Overview.** Hereditary plasma PAF-AH deficiency is the inherited lack of activity of plasma PAF acetylhydrolase. This enzyme is encoded by **PLA2G7**, HGNC:9040 (PLA2G7), located at 6p12.3. It removes the sn-2 acetyl group from platelet-activating factor (PAF) and from oxidized phospholipids, which inactivates them.
- The founding work traced the inherited deficiency to "a point mutation in exon 9" (Stafforini 1996, PMID 8675689). That mutation is Val279Phe (V279F).
- Miwa et al. found 32 deficient people among 816 healthy Japanese adults (about 4%). They proposed that "deficiency in serum PAF acetylhydrolase might be one of the factors leading to severe respiratory symptoms" in asthmatic children (PMID 3198761).
- OMIM's clinical synopsis lists susceptibility to asthma as the main feature. Inheritance is autosomal recessive ([CISMeF/OMIM summary](https://www.cismef.org/page/detail/en/MIM_PH_614278); [MedGen C3280315](https://https.ncbi.nlm.nih.gov/medgen/C3280315?cmd=HTOff)).

**Identifiers**

| Resource | ID |
|---|---|
| MONDO | MONDO:0013663 (platelet-activating factor acetylhydrolase deficiency), confirmed in OLS |
| OMIM (phenotype) | 614278 (PAFAD) |
| OMIM (gene) | 601690; the V279F allelic variant is 601690.0001 |
| MedGen | C3280315 |
| LOVD | disease #03592 ([LOVD](https://databases.lovd.nl/shared/diseases/03592)) |
| Orphanet, ICD-10, ICD-11, MeSH | Not retrieved. No specific Orphanet or ICD entry was found. |

**Synonyms:** PAFAD; platelet-activating factor acetylhydrolase deficiency (disease); plasma PAF-AH deficiency; Lp-PLA2 deficiency; V279F (G994T) null homozygosity.

**Source of evidence:** Aggregated disease-level resources (OMIM, MONDO), plus population genetic-association and biochemical studies. There are essentially no individual case reports or EHR-based data.

## 2. Etiology

- **Cause:** Biallelic loss-of-function variants in PLA2G7.
  - **V279F (c.835G>T, also written G994T):** The main variant. A recombinant protein carrying it, expressed in *E. coli*, was inactive (PMID 8675689).
  - **Q281R (Gln281→Arg):** A second Japanese null variant; "the Gln281-->Arg substitution appears responsible for the loss of plasma PAF acetylhydrolase activity" (Yamada 1997, PMID 9245731).
  - **Other loss-of-function alleles:** In the consanguineous Pakistani PROMIS cohort, "Homozygosity for pLoF mutations at PLA2G7 was associated with absent enzymatic activity" (Saleheen 2017, PMID 28406212).
- **Genetic risk and modifier factors:**
  - Ile198Thr and Ala379Val reduce catalytic activity and "seem to play a key role in atopic and asthmatic processes in Caucasian populations" (Kruse 2000, PMID 10733466).
  - The PAF-AH gene was called "a modulating locus for the severity of asthma" (PMID 10194471).
  - R92H has been associated with coronary heart disease (CHD) in Chinese cohorts (PMIDs 25690150, 25034894, 35818585).
- **Environmental risk factors:** None are known to cause the deficiency. Exposures that act through PAF, such as allergens and inflammatory or infectious stimuli, are plausible triggers of the associated phenotypes, but this is inferred.
- **Protective effects of the deficiency (debated):**
  - A meta-analysis reported that the V279F "polymorphism in PLA2G7 gene has a protective effect for clinical atherosclerosis" (OR 0.88; Santoso 2017, PMID 29348973).
  - Korean data suggest that "lower Lp-PLA2 activity in PLA2G7 279F allele carriers might offer certain protection against hypertension" (PMID 28334001).
  - A Korean study reported V279F carriage as protective against coronary artery disease in men (Jang 2011, PMID 21490708; summary-only).
- **Gene–environment interactions:**
  - Overweight modified how V279F affected the link between age and systolic blood pressure (PMID 28334001).
  - Theophylline and corticosteroids did not change PAF-AH activity in asthmatic children: "PAF AH in asthmatic children is very stable" (PMID 2589978).
  - No curated gene–environment data are available (CTD was not queried).

## 3. Phenotypes

Most homozygous people appear healthy. The phenotypes below are associations with variable and conflicting evidence, not established disease features.

| Phenotype | HPO | Type | Evidence / frequency |
|---|---|---|---|
| Absent or reduced plasma PAF-AH activity | No HPO term retrieved (lab finding) | Laboratory | Seen in essentially 100% of homozygotes. "The FF subjects exhibited no appreciable enzyme activity" (PMID 25078067). Heterozygotes have about half the activity (PMID 27301456). |
| Asthma, more severe | HP:0002099 (Asthma) | Symptom/sign | Deficiency is more common in Japanese asthmatics, and severity is highest in homozygotes (PMID 10194471). Children with deficiency had severe respiratory symptoms (PMID 3198761). Onset: childhood or adulthood. Course: episodic. |
| Atopy / allergy | HP:0012393 (Allergy) | Sign | Linked to partial-function alleles in Caucasians (PMID 10733466) |
| Stroke | HP:0001297 (Stroke) | Sign | "plasma PAF acetylhydrolase deficiency may be a risk factor for stroke" (Hiramoto 1997, PMID 9412624). Adult onset. |
| Cerebral hemorrhage | HP:0001342 (Cerebral hemorrhage) | Sign | More common in Japanese patients with brain hemorrhage; no association with hypertension (PMID 9759612) |
| Myocardial infarction / CAD | HP:0001658 (Myocardial infarction) | Sign | Japanese men: risk factor, OR reported (PMID 9472966). Contradicted by Mendelian randomization (PMIDs 27301456, 27940953, 26775119). |
| Dilated cardiomyopathy | HP:0001644 (Dilated cardiomyopathy) | Sign | Single Japanese association study (PMID 9799208) |
| Nonresponse to IVIG in Kawasaki disease | No term retrieved | Treatment response | "one of the factors for IVIG nonresponse in Japanese patients with acute KD" (PMID 16027700) |
| Preeclampsia | No term retrieved | Sign | G994T associated with preeclampsia in Chinese women (PMID 32145524) |

- **Inheritance:** HP:0000007 (Autosomal recessive inheritance).
- **Quality of life:** No EQ-5D, SF-36 or other QoL data exist. Any impact would come from asthma severity or vascular events.

## 4. Genetic and molecular information

**Gene**
- PLA2G7, HGNC:9040 (PLA2G7), "phospholipase A2 group VII". Entrez 7941; Ensembl ENSG00000146070; UniProt Q13093; EC 3.1.1.4. Aliases: PAFAH, LDL-PLA2, Lp-PLA2 (from HGNC REST).
- The cDNA was cloned by Tjoelker et al., 1995, who showed that the recombinant enzyme "blocks inflammation in vivo" (PMID 7700381).

**Main variant: rs76863441**
- NM_005084.4:c.835G>T, NP_005075.3:p.Val279Phe; GRCh38 chr6:46709361 C>A.
- Missense, germline, loss of function (complete loss of activity; PMID 8675689).
- ClinVar VCV000007914 classifies it as **Benign**, criteria provided, single submitter, evaluated 2020-02-24. dbSNP lists the clinical significance as "risk-factor, benign, pathogenic."
- That mix fits a common null allele with little clinical effect. Under ACMG rules it would not count as a classic pathogenic variant.

**Population frequencies** (dbSNP, minor A allele, which equals c.835T)

| Population | Frequency |
|---|---|
| Japanese (ToMMo, n=14,336) | 0.185 |
| Korean (KRGDB) | 0.117 |
| Korean (Korea4K) | 0.120 |
| Vietnamese | 0.059 |
| 1000 Genomes overall | 0.0166 |
| gnomAD genomes | 0.0027 |
| TOPMed | 0.0023 |

At a frequency of 0.185, Hardy–Weinberg proportions predict about 3.4% homozygotes and about 30% heterozygotes in Japan. This is my own calculation, and it fits the roughly 4% deficiency rate observed (PMIDs 3198761, 10194471).

**Other variants:** Q281R (null; PMID 9245731); I198T and A379V (partial function; PMID 10733466); R92H (association signals); other pLoF alleles in Pakistani people (PMID 28406212).

**Modifier genes, epigenetics, chromosomal abnormalities:** None reported or retrieved.

## 5. Environmental information

- No toxin, lifestyle or infectious cause is known.
- Inferred modulators of the associated phenotypes include allergen exposure (asthma), and obesity and age (blood pressure; PMID 28334001).
- Infectious agents are not applicable as causes. Kawasaki disease, whose trigger is unknown, is linked to IVIG nonresponse in carriers (PMID 16027700).

## 6. Mechanism and pathophysiology

**Causal chain**

1. A biallelic PLA2G7 null variant (V279F or Q281R), located near the catalytic active site, **leads to** a catalytically inactive enzyme. This was shown in *E. coli* expression (PMID 8675689) and in mutant protein studies (PMID 9245731).
2. The inactive enzyme **results in** absent plasma PAF-AH activity (GO:0003847, 1-alkyl-2-acetylglycerophosphocholine esterase activity). The enzyme normally travels on LDL (GO:0034362, low-density lipoprotein particle) and HDL (GO:0034364, high-density lipoprotein particle). Human biochemical data show this (PMIDs 3198761, 25078067).
3. Loss of activity **leads to** slower breakdown of PAF, CHEBI:36707 (2-acetyl-1-alkyl-sn-glycero-3-phosphocholine), and of oxidized phospholipids, with less generation of lysophosphatidylcholine, CHEBI:60479 (lysophosphatidylcholine). This falls under GO:0046469 (platelet activating factor metabolic process) and GO:0009395 (phospholipid catabolic process). In the mouse, later PAF turnover was delayed in knockouts (web summary of the MGI/PMC literature; primary PMID not retrieved). In humans this step is **inferred**.
4. **Branch A, airway.** Persistent PAF activity **is inferred to lead to** stronger airway inflammation, through GO:0006954 (inflammatory response) involving CL:0000097 (mast cell), CL:0000235 (macrophage) and CL:0000233 (platelet). This **results in** more severe asthma (human association data: PMIDs 10194471, 3198761).
   - Caveat 1: Lp-PLA2-knockout C57BL/6 mice did not develop stronger airway inflammation (web-retrieved summary; primary PMID not confirmed).
   - Caveat 2: Recombinant PAF-AH did not reduce allergen-induced asthmatic responses in humans (PMID 10934081), although it reduced inflammation in a mouse asthma model (PMID 10706731).
5. **Branch B, vascular (contested).** Altered PAF and oxidized-phospholipid handling **was hypothesized to lead to** stroke, cerebral hemorrhage and CAD (PMIDs 9412624, 9759612, 9472966). The opposite effect was also proposed: since enzyme activity produces lysoPC and oxidized fatty acids, its loss might be atheroprotective (PMID 29348973).
   - Large Mendelian randomization studies found no causal effect: "none of a series of Lp-PLA(2)-lowering alleles was related to coronary heart disease risk" (PMID 27940953). "V279F was not associated with major vascular events" (PMID 27301456).
6. **Branch C, other tissues (mouse).** In knockout mice:
   - Lp-PLA2-deficient bone marrow improved healing after myocardial infarction (MI); "Lp-PLA2 augments the inflammatory response after MI and antagonizes healing" (PMID 26232205).
   - PAF-AH knockout pups had "dual roles" in necrotizing enterocolitis: lower mortality but more NEC in survivors (PMID 20531249).
   - "Pla2g7-deficient mice showed higher bone mass" (PMID 41372218).

**Cells and processes involved**
- Plasma PAF-AH is secreted mainly by CL:0000235 (macrophage) and CL:0000576 (monocyte). In mouse milk, macrophage VLDL receptor drives Pla2g7 expression and secretion (PMID 22910354).
- Other relevant terms: GO:0034440 (lipid oxidation) and GO:0006954 (inflammatory response).
- Omics: Korean V279F homozygotes showed changes in circulating intermediate metabolites (PMID 25078067). No transcriptomic, single-cell or CRISPR data were retrieved.

## 7. Anatomical structures affected

- **Primary site:** UBERON:0001969 (blood plasma), where the enzyme circulates.
- **Secondary sites (associations):**
  - UBERON:0002048 (lung) and UBERON:0002185 (bronchus): respiratory system, asthma
  - UBERON:0000955 (brain): stroke and hemorrhage
  - UBERON:0000948 (heart): MI and dilated cardiomyopathy
  - UBERON:0002107 (liver): secretory sources are discussed, but no hepatocyte (CL:0000182) data were retrieved
- **Cells:** CL:0000235 (macrophage), CL:0000576 (monocyte), CL:0000233 (platelet), CL:0000097 (mast cell).
- **Subcellular:** The enzyme is secreted and bound to lipoproteins (GO:0034362, GO:0034364). A GO term for extracellular space was not retrieved.
- **Laterality:** Not applicable (systemic).

## 8. Temporal development

- **Onset:** The enzyme defect is congenital and present from birth. Associated asthma begins in childhood or adulthood (PMIDs 3198761, 10194471). Vascular associations appear in adulthood.
- **Course:** The biochemical defect is stable and lifelong; enzyme activity is stable even under asthma medication (PMID 2589978). Asthma follows an episodic course. There is no staging system, and remission does not apply to the enzyme defect.

## 9. Inheritance and population

- **Inheritance:** Autosomal recessive (OMIM). Heterozygotes have intermediate activity, so the biochemical trait is codominant (PMIDs 27301456, 10194471).
- **Penetrance:** Biochemically complete. Clinical penetrance is low or uncertain; most homozygotes are healthy (inferred from population frequency and Mendelian randomization null results).
- **Expressivity:** Variable. Anticipation and germline mosaicism are not reported.
- **Prevalence:**
  - About 4% of Japanese people are deficient homozygotes (PMIDs 3198761, 10194471).
  - The allele is common in Korean and Chinese people: the China Kadoorie Biobank genotyped 91,428 participants (PMID 27301456).
  - Complete deficiency is rare in Caucasians.
- **Founder effect:** An East Asian founder allele is likely, given the frequency gradient across populations.
- **Consanguinity:** Homozygous pLoF people were identified in the Pakistani PROMIS cohort (PMID 28406212).
- **Sex ratio:** Not reported. As an autosomal trait, it is expected to be equal.

## 10. Diagnostics

- **Biochemical test:** Plasma or serum PAF-AH (Lp-PLA2) activity assay. Mass assays are also used, since homozygotes show no detectable mass ([J Hum Genet](https://www.nature.com/articles/jhg200450)).
- **Genetic testing:**
  - Targeted genotyping of rs76863441 (V279F) and Q281R, or single-gene PLA2G7 sequencing.
  - Exome sequencing identifies other pLoF alleles (PMID 28406212).
  - NCIT:C15709 (Genetic Testing).
  - CMA, karyotyping, FISH, mtDNA and repeat-expansion tests are not relevant.
- **Clinical criteria:** No formal criteria exist. Diagnosis is defined by absent activity plus biallelic null variants.
- **Differential diagnosis:** Acquired low Lp-PLA2 activity. Pharmacological inhibition (darapladib) is a known cause. Low LDL is a possible cause, but that is inferred.
- **Screening:** No newborn or carrier screening programs exist.

## 11. Outcome and prognosis

- Lifespan is expected to be normal.
  - Mendelian randomization in 91,428 Chinese adults found no association with major vascular or non-vascular disease (PMID 27301456).
  - A large five-allele study found no link to CHD (PMID 27940953).
  - No association with peripheral arterial disease was found in ARIC (PMID 29169030).
  - No support was found for a causal role in subclinical atherosclerosis in Japanese people (PMID 26775119).
- **Possible morbidity:** Asthma severity (PMID 10194471) and IVIG resistance in Kawasaki disease (PMID 16027700).
- No survival or QoL data exist.

## 12. Treatment

- **No specific therapy** exists, and none is indicated.
- **Asthma** is treated by standard guidelines, for example NCIT:C2322 (Corticosteroid). Medication does not change enzyme activity (PMID 2589978).
- **Recombinant PAF-AH (pafase):** Did not reduce early or late asthmatic responses in 14 human subjects (PMID 10934081).
- **Darapladib** (NCIT:C72985 (Darapladib), CHEBI:747911 (darapladib)) is a drug that copies the deficiency by inhibiting Lp-PLA2. It is not a treatment for it.
  - STABILITY trial (15,828 patients): "darapladib did not significantly reduce the risk of the primary composite end point" (PMID 24678955).
  - SOLID-TIMI 52 trial: no reduction in major coronary events (PMID 25173516; summary-only).
  - Pharmacogenetics: PLA2G7 null variants were not associated with drug response (PMID 28753643).
- Gene, cell and RNA therapies, and surgical options: not applicable or none.

## 13. Prevention

- Primary prevention is not applicable.
- Asthma control and standard vascular risk management are reasonable tertiary measures (inferred).
- Genetic counseling (NCIT:C15240 (Genetic Counseling)) can explain the 25% recurrence risk for carrier couples and the benign nature of the trait.
- There are no vaccines or prophylaxis.

## 14. Other species

- No naturally occurring animal disease was found; OMIA was not queried.
- The mouse ortholog is Pla2g7: NCBI Gene 27226, chromosome 17, in NCBITaxon:10090 (Mus musculus). Human is NCBITaxon:9606 (Homo sapiens).
- There is no zoonotic relevance.

## 15. Model organisms

- **Mouse knockout:** Pla2g7 knockout, MGI:1351327 ([MGI](https://www.informatics.jax.org/marker/MGI:1351327); allele Pla2g7tm1.1Ahac, exon 3 deleted; also IMPC phenotyping).
- **Phenotypes:**
  - No heightened airway inflammation or hyperresponsiveness after allergen challenge. This does **not** reproduce the human asthma link (web summary; primary PMID not retrieved).
  - Dual roles in necrotizing enterocolitis (PMID 20531249).
  - Improved left-ventricular healing after MI with deficient bone marrow (PMID 26232205).
  - No protection against autoimmune uveoretinitis: "Despite ablation of Lp-PLA2 enzyme activity in Lp-PLA2 KO mice… there was no reduction in disease severity" (PMID 25874928).
  - Higher bone mass (PMID 41372218).
  - Pla2g7 deficiency is described as extending lifespan and healthspan in mice (PMID 41974968).
- **Other models:** shRNA silencing in ApoE knockout mice (PMID 31053299) and pharmacological inhibition (PMID 33941654).
- **Limitations:**
  - Mouse plasma PAF-AH is carried mainly on HDL, which differs from humans; this is general knowledge, not retrieved here.
  - The airway phenotype does not match the human association.

---

### Evidence gaps

- There are no case series of clinically ascertained patients.
- Many early Japanese association studies have not replicated in larger Mendelian randomization analyses.
- No Orphanet or ICD codes were retrieved.
- Four records were read as summaries only: PMIDs 21490708, 20080080, 16787988 and 25173516.

**Sources:** PubMed records cited by PMID (pubmed.ncbi.nlm.nih.gov/PMID); [JCI 1999](https://pmc.ncbi.nlm.nih.gov/articles/PMC408260); [Millwood 2016](https://pmc.ncbi.nlm.nih.gov/articles/PMC5100610/); [MedGen](https://https.ncbi.nlm.nih.gov/medgen/C3280315?cmd=HTOff); [LOVD](https://databases.lovd.nl/shared/diseases/03592); [MGI](https://www.informatics.jax.org/marker/MGI:1351327); [IMPC](https://www.mousephenotype.org/data/genes/MGI:1351327); [J Hum Genet](https://www.nature.com/articles/jhg200450); dbSNP rs76863441; ClinVar VCV000007914; HGNC REST; EBI OLS4.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 37 |
| Resolved | 37 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 18 |
| Quoted claims found in source | 16 |
| Quoted claims **not** found in source | 2 |
| References weighed for topical relevance | 37 |
| On topic | 23 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:27940953` *(abstract only)*: "none of a series of Lp-PLA(2)-lowering alleles was related to coronary heart disease risk"
  - closest text in source: "Conclusions In a large-scale human genetic study, none of a series of Lp-PLA2-lowering alleles was related to coronary heart disease risk, suggesting that Lp-PLA2 is unlikely to be a causal risk factor."
- `PMID:25874928` *(abstract only)*: "Despite ablation of Lp-PLA2 enzyme activity in Lp-PLA2 KO mice… there was no reduction in disease severity"
  - closest text in source: "Despite ablation of Lp-PLA2 enzyme activity in Lp-PLA2 KO mice or wild-type mice treated with SB-435495, the number of infiltrating CD45+ cells in the retina was equivalent to control EAU animals, and there was no reduction in disease severity"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 46 |
| Resolved | 44 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 35 |
| Terms named correctly | 17 |
| Terms named as a **different** term | 16 |
| Terms whose name is worth a second look | 2 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `GO:0003847` (2 mentions) - the report calls it "exact"; GO calls it **1-alkyl-2-acetylglycerophosphocholine esterase activity**
- `GO:0046469` (2 mentions) - the report calls it "exact", "platelet activating factor metabolic process"; GO calls it **platelet activating factor metabolic process**
- `GO:0009395` (2 mentions) - the report calls it "exact", "phospholipid catabolic process"; GO calls it **phospholipid catabolic process**
- `GO:0006954` (3 mentions) - the report calls it "exact", "inflammatory response"; GO calls it **inflammatory response**
- `GO:0034362` (3 mentions) - the report calls it "exact"; GO calls it **low-density lipoprotein particle**
- `GO:0034364` (3 mentions) - the report calls it "exact"; GO calls it **high-density lipoprotein particle**
- `GO:0034440` (2 mentions) - the report calls it "exact", "lipid oxidation"; GO calls it **lipid oxidation**
- `UBERON:0001969` (2 mentions) - the report calls it "exact", "blood plasma"; UBERON calls it **blood plasma**
- `UBERON:0002048` (2 mentions) - the report calls it "exact", "lung"; UBERON calls it **lung**
- `UBERON:0002185` (2 mentions) - the report calls it "exact", "bronchus"; UBERON calls it **bronchus**
- `UBERON:0000955` (2 mentions) - the report calls it "exact", "brain"; UBERON calls it **brain**
- `UBERON:0002107` (2 mentions) - the report calls it "exact", "liver"; UBERON calls it **liver**
- `CHEBI:60479` (2 mentions) - the report calls it "exact", "lysophosphatidylcholine"; CHEBI calls it **lysophosphatidylcholine**
- `CHEBI:747911` (2 mentions) - the report calls it "exact", "darapladib"; CHEBI calls it **darapladib**
- `NCBITaxon:9606` (2 mentions) - the report calls it "exact", "Homo sapiens"; NCBITaxon calls it **Homo sapiens**
- `NCBITaxon:10090` (2 mentions) - the report calls it "exact", "Mus musculus"; NCBITaxon calls it **Mus musculus**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `UBERON:0000948` (2 mentions) - the report calls it "exact", "heart"; UBERON calls it **heart**
- `CHEBI:30089` (1 mention) - the report calls it "exact"; CHEBI calls it **acetate**, and lists "Azetat" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `GO:0046469` - called "exact", "platelet activating factor metabolic process"
- `GO:0009395` - called "exact", "phospholipid catabolic process"
- `GO:0006954` - called "exact", "inflammatory response"
- `GO:0034440` - called "exact", "lipid oxidation"
- `UBERON:0001969` - called "exact", "blood plasma"
- `UBERON:0002048` - called "exact", "lung"
- `UBERON:0002185` - called "exact", "bronchus"
- `UBERON:0000955` - called "exact", "brain"
- `UBERON:0000948` - called "exact", "heart"
- `UBERON:0002107` - called "exact", "liver"
- `CHEBI:60479` - called "exact", "lysophosphatidylcholine"
- `CHEBI:747911` - called "exact", "darapladib"
- `NCBITaxon:9606` - called "exact", "Homo sapiens"
- `NCBITaxon:10090` - called "exact", "Mus musculus"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `MGI:1351327` (7 mentions)