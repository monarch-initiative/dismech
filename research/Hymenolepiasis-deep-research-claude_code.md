---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-11-29T18:31:28.982587'
end_time: '2026-11-29T18:35:15.574212'
duration_seconds: 226.59
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Hymenolepiasis
  mondo_id: MONDO:0005802
  category: Infectious Disease
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: dwarf tapeworm infection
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
  web_search_requests: 12
  num_turns: 20
  total_cost_usd: 0.84550875
  session_id: 6dd2c85c-acab-4957-a01a-6de905c046ea
  stop_reason: end_turn
  permission_denials: 5
  denied_tools:
  - Bash
  tool_calls: 28
  retrieval_calls: 22
  assistant_text_blocks: 3
citation_count: 29
reference_validation:
  total_references: 15
  verified: 15
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 2
  quotes_valid: 2
  relevance_assessed: 15
  on_topic: 10
  validator_version: 0.8.0
term_validation:
  total_terms: 34
  verified: 33
  not_found: 0
  obsolete: 1
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 15
  labels_matching: 0
  labels_mismatched: 12
  mislabelled_terms:
  - term_id: MONDO:0005802
    reported_labels:
    - given in the request; I did not check it independently
    ontology_label: hymenolepiasis
  - term_id: DOID:10074
    reported_labels:
    - Disease Ontology
    ontology_label: hymenolepiasis
  - term_id: HP:0002027
    reported_labels:
    - Symptom
    ontology_label: Abdominal pain
  - term_id: HP:0002014
    reported_labels:
    - Symptom
    ontology_label: Diarrhea
  - term_id: HP:0002039
    reported_labels:
    - Symptom
    ontology_label: Anorexia
  - term_id: HP:0012378
    reported_labels:
    - Symptom
    ontology_label: Fatigue
  - term_id: HP:0002315
    reported_labels:
    - Symptom
    ontology_label: Headache
  - term_id: HP:0410309
    reported_labels:
    - check this ID
    ontology_label: Alpha-aminoadipic aciduria
  - term_id: HP:0001903
    reported_labels:
    - Lab
    ontology_label: Anemia
  - term_id: HP:0001880
    reported_labels:
    - Lab
    ontology_label: Increased total eosinophil count
  - term_id: UBERON:0000029
    reported_labels:
    - Organs involved rarely:** lymph nodes
    ontology_label: lymph node
  - term_id: NCBITaxon:10090
    reported_labels:
    - Mus musculus
    - Natural hosts:** rodents, including *Mus musculus
    ontology_label: Mus musculus
  labels_variant: 3
  obsolete_terms:
  - term_id: CHEBI:8348
    ontology_label: CHEBI_8348
    replaced_by: CHEBI:258351
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Hymenolepiasis
- **MONDO ID:** MONDO:0005802 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** dwarf tapeworm infection
- **Category:** Infectious Disease

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Hymenolepiasis** covering all of the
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

Let me try PubMed E-utilities directly for PMIDs and abstracts.

Bash can't reach the network here, so I'm using web search instead. Next I'm collecting PMIDs for the main studies: the genome, the mouse model, meta-analyses and the Peru drug trial.

# Hymenolepiasis (dwarf tapeworm infection, MONDO:0005802): disease characteristics report

**How I interpreted the request and what limited it.** Hymenolepiasis is an infection, so it has no human causal gene. The cause is the cestode (tapeworm) *Hymenolepis nana*, and less often *H. diminuta*. The sections on genes, variants, inheritance, pharmacogenomics and genetic testing are marked not applicable. Shell access to PubMed was blocked in this run, so I gathered everything through web search and one web-fetch pass. PubMed returned a cookie wall for some records, so I could only take verbatim abstract quotes from a few of them. Where a statement rests on a secondary source (the CDC, the MSD/Merck Manual or a search-engine summary), the citation says so. I have not invented any PMIDs. Where I could not check an identifier, I say so.

---

## 1. Disease information

**Overview.** Hymenolepiasis is an intestinal infection with tapeworms of the genus *Hymenolepis*. *H. nana* (dwarf tapeworm) causes most human cases, and *H. diminuta* (rat tapeworm) causes some.
- *H. nana* is the only human tapeworm that can finish its whole life cycle inside one host, with no intermediate host needed. Its eggs are infective as soon as they are passed, and internal autoinfection lets an infection last for years even though each adult worm lives only about 4–6 weeks ([CDC DPDx](https://www.cdc.gov/dpdx/hymenolepiasis/index.html); [CDC About](https://cdc.gov/hymenolepis/about/index.html)).
- Most infections cause no symptoms. Heavy infections can cause abdominal pain, diarrhoea, anorexia, weakness, headache and anal itching (pruritus ani) ([MSD Manual](https://www.msdmanuals.com/professional/infectious-diseases/cestodes-tapeworms/hymenolepis-nana-dwarf-tapeworm-infection)).

**Identifiers**

| System | ID | Source |
|---|---|---|
| MONDO | MONDO:0005802 (given in the request; I did not check it independently) | — |
| Disease Ontology | DOID:10074 | [MGI](https://www.informatics.jax.org/disease/DOID:10074) |
| MeSH | D006925, "Hymenolepiasis"; tree number C01.610.335.190.519 | [MeSH](https://meshb.nlm.nih.gov/record/ui?ui=D006925) |
| ICD-10 / ICD-10-CM | B71.0 | [AAPC](https://www.aapc.com/codes/icd-10-codes/B71.0); [gesund.bund.de](https://gesund.bund.de/en/icd-code-suche/b71-0) |
| ICD-11 | 1F74 (from KEGG and a Disease Ontology-linked dataset; not confirmed in the WHO browser) | [KEGG H01138](https://www.kegg.jp/entry/H01138+-ja) |
| KEGG DISEASE | H01138 | same |
| UMLS / MedGen | C0020413 | [MedGen](https://ncbi.nlm.nih.gov/medgen/C0020413) |
| OMIM / Orphanet | None. This is an infection, not a Mendelian disorder. | — |

**Synonyms:** dwarf tapeworm infection; *Hymenolepis nana* infection; hymenolepiasis nana; rat tapeworm infection (when caused by *H. diminuta*).

**Type of evidence:** The information comes from disease-level resources (CDC, MeSH, clinical manuals), aggregated surveys and meta-analyses, and individual case reports. None of it comes from EHR data.

## 2. Etiology

- **Cause.** Infection with *Hymenolepis nana*, NCBITaxon:102285. I did not retrieve this taxon ID in this session; please verify it. *H. diminuta* is a rare alternative cause.
- **How people become infected:**
  - **Swallowing eggs directly.** This happens by the faecal–oral or person-to-person route.
  - **Internal autoinfection.** Eggs release their embryo (the hexacanth oncosphere) in the gut, and it burrows into a villus there ([CDC DPDx](https://www.cdc.gov/dpdx/hymenolepiasis/index.html)).
  - **Eating infected arthropods.** These are insects carrying the cysticercoid larval stage. This route is required for *H. diminuta*, which commonly uses *Tribolium* grain beetles in cereals ([CDC DPDx](https://www.cdc.gov/dpdx/hymenolepiasis/index.html)).
- **Environmental risk factors:**
  - Young age (children).
  - Poverty and poor hygiene, and the presence of fleas ([MSD Manual](https://www.msdmanuals.com/professional/infectious-diseases/cestodes-tapeworms/hymenolepis-nana-dwarf-tapeworm-infection)).
  - Crowded institutions.
  - Contact with rodents. Rodent reservoirs carry high infection rates: pooled prevalence in Iranian rodents was 13%, compared with 1.2% in humans ([PMID 33260017](https://pubmed.ncbi.nlm.nih.gov/33260017/)).
  - Rodent-contaminated food. Ecuadorian paediatric cases were linked to rodents and contaminated powdered milk (case series retrieved through search, [PMC10243089](https://pmc.ncbi.nlm.nih.gov/articles/PMC10243089)).
  - Immunosuppression, such as HIV. It allows heavy proliferation and, in one reported case, malignant transformation of the parasite ([PMID 26535513](https://pubmed.ncbi.nlm.nih.gov/26535513/)).
- **Genetic risk and protective factors in humans:** none reported. No GWAS or candidate-gene associations were found.
- **Protective factors:** sanitation, hand hygiene, rodent and insect control, and protecting stored food. Acquired immunity limits reinfection in mouse models (see section 15).
- **Gene–environment interaction:** no human data. In mice, host strain affects how quickly the infection is cleared (see section 15).

## 3. Phenotypes

These come mainly from clinical manuals, the CDC and cross-sectional studies. No reliable frequencies exist for individual symptoms. Most infections cause no symptoms, and morbidity rises with the worm burden; heavy infection is defined as more than 500 eggs per gram of stool (EPG).

| Phenotype | Type | Suggested HPO | Notes / source |
|---|---|---|---|
| No symptoms | — | — | Most infections ([CDC](https://www.cdc.gov/dpdx/hymenolepiasis/index.html)) |
| Abdominal pain, cramping | Symptom | HP:0002027 | Heavy infection ([MSD](https://www.msdmanuals.com/professional/infectious-diseases/cestodes-tapeworms/hymenolepis-nana-dwarf-tapeworm-infection)) |
| Diarrhoea | Symptom | HP:0002014 | Heavy infection ([CDC](https://www.cdc.gov/dpdx/hymenolepiasis/index.html)) |
| Anorexia | Symptom | HP:0002039 | ([CDC](https://www.cdc.gov/dpdx/hymenolepiasis/index.html)) |
| Weakness, fatigue | Symptom | HP:0012378 | ([CDC](https://www.cdc.gov/dpdx/hymenolepiasis/index.html)) |
| Headache | Symptom | HP:0002315 | ([CDC](https://www.cdc.gov/dpdx/hymenolepiasis/index.html)) |
| Anal itching (pruritus ani) | Symptom | HP:0410309 (check this ID) | ([MSD](https://www.msdmanuals.com/professional/infectious-diseases/cestodes-tapeworms/hymenolepis-nana-dwarf-tapeworm-infection)) |
| Nausea, vomiting, flatulence, weight loss, urticaria, irritability, reduced growth | Symptoms and signs | HP:0002018, HP:0002013, HP:0001824, HP:0001025, HP:0001510 | Heavy infection in children; secondary summary ([search summary](https://pmc.ncbi.nlm.nih.gov/articles/PMC6283498)) |
| Anaemia | Lab | HP:0001903 | In the Bolivian Chaco, *H. nana* was associated with anaemia: OR 2.9 (95% CI 1.5–5.7), P = 0.002 ([PMC6283498](https://pmc.ncbi.nlm.nih.gov/articles/PMC6283498); PMID not retrieved) |
| Eosinophilia | Lab | HP:0001880 | Mild or inconsistent; reported in Ecuadorian and Gambian children ([PMC10243089](https://pmc.ncbi.nlm.nih.gov/articles/PMC10243089); [PMC7680930](https://pmc.ncbi.nlm.nih.gov/articles/PMC7680930/)) |
| Tumour-like masses in lymph nodes and lungs (from transformed parasite cells) | Sign (rare; HIV) | HP:0002716 (lymphadenopathy); HP:0100526 (lung neoplasm) | Single case ([PMID 26535513](https://pubmed.ncbi.nlm.nih.gov/26535513/)) |

- **Onset:** mainly in childhood.
- **Severity:** usually mild, and rises with the worm burden.
- **Course:** can persist for a long time because of autoinfection.
- **Quality of life:** no EQ-5D or SF-36 data were found. The burden is mainly gastrointestinal discomfort, possible effects on nutrition and growth in children, and anaemia.

## 4. Genetic and molecular information

**Human side:** not applicable. There are no causal genes, pathogenic variants, modifier genes, epigenetic findings or chromosomal abnormalities in the human host.

**Pathogen genetics:**
- **Cryptic species question.** Nuclear and mitochondrial phylogenies support the idea that human and rodent *H. nana* form a cryptic species complex: Macnish et al., *Parasitology* 2002 ([PMID 12553576](https://pubmed.ncbi.nlm.nih.gov/?term=Hymenolepis+nana+cryptic+species+complex+rodent+human)).
- **Regional genetic variation.** Sequences of three mitochondrial genes show variation among isolates from different regions of China: Cheng et al. 2016 ([PMID 26642941](https://pubmed.ncbi.nlm.nih.gov/?term=Hymenolepis+nana+cryptic+species+complex+rodent+human)).
- **Reference genome from a related species.** The rodent model tapeworm *H. microstoma* was sequenced alongside *Echinococcus* and *Taenia solium*. The genomes are 115–141 Mb. They show "extensive gene losses, including 34 homeobox families and several determinants of stem cell fate", along with specialised detoxification and a metabolism that relies on nutrients scavenged from the host (Tsai et al., *Nature* 2013, [PMID 23485966](https://pubmed.ncbi.nlm.nih.gov/23485966/)).
- **Somatic mutations in the parasite.** In the HIV case, deep sequencing found "*H. nana* structural genomic variants that are compatible with mutations described in cancer" ([PMID 26535513](https://pubmed.ncbi.nlm.nih.gov/26535513/); wording from search summaries of the abstract).

## 5. Environmental information

- **Infectious agents:** *Hymenolepis nana* (main cause) and *H. diminuta* (occasional).
  - *H. diminuta* has been documented in 1,561 published human infection records from 80 countries (Panti-May et al., *Parasitol Res* 2020;119:1997–2004, [PMID 32211990](https://pesquisa.bvsalud.org/infofrontera/resource/en/mdl-32211990), PMID taken from a MEDLINE accession).
- **Reservoirs and intermediate hosts:** rodents (*Rattus*, *Mus*) and arthropods (fleas, grain beetles).
- **Lifestyle:** poor hand hygiene, crowding, and stored food that rodents or insects can reach.
- **Toxins and occupational exposures:** none relevant.

## 6. Mechanism and pathophysiology

**Causal chain**
1. Eggs are swallowed (from faeces, a person or a contaminated surface), or an infected arthropod carrying cysticercoids is swallowed. Either leads to oncospheres hatching in the small intestine ([CDC](https://www.cdc.gov/dpdx/hymenolepiasis/index.html)).
2. Each oncosphere burrows into an intestinal villus and develops there into a cysticercoid. This is shown for *H. nana*; *H. diminuta* skips the tissue stage.
3. The cysticercoid comes back out into the lumen, attaches with its scolex, and grows into an adult worm in the ileum ([CDC](https://www.cdc.gov/dpdx/hymenolepiasis/index.html)).
4. Adult worms release eggs. Some hatch inside the gut (internal autoinfection), which starts new generations without leaving the host. This leads to a growing worm burden and a long-lasting infection ([CDC](https://www.cdc.gov/dpdx/hymenolepiasis/index.html); [MSD](https://www.msdmanuals.com/professional/infectious-diseases/cestodes-tapeworms/hymenolepis-nana-dwarf-tapeworm-infection)).
5. A heavy burden is thought to cause damage to the villi, mucosal inflammation, and competition for nutrients. This produces abdominal pain, diarrhoea and anorexia, and possibly anaemia or slowed growth. The mucosal-damage-to-symptom step is inferred from clinical association, not shown experimentally in humans.
6. The host's type 2 mucosal immune response builds up. This includes tuft cells, IL-13, mast cells and eosinophils, and it leads to clearance of the worms and resistance to reinfection. This is shown in mice: a delayed mast-cell and eosinophil response goes with a longer infection, and adult worms and their excretory–secretory products act through tuft cells/IL-13 and FOXM1 signalling ([PMC11899370](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11899370/), 2025).
   - **Branch, immunosuppressed host (for example HIV/AIDS):** weak immunity allows unchecked larval proliferation and invasion. In one case, it is proposed that somatic mutations built up in the parasite's stem cells (germinative cells). This led to malignant transformation, invasive parasite cell masses in lymph nodes and lungs, and the patient's death ([PMID 26535513](https://pubmed.ncbi.nlm.nih.gov/26535513/)). The causal mechanism is proposed, not proven, and has not been replicated.

**Suggested ontology terms (I did not check these IDs against the ontology releases):**
- **GO:** type 2 immune response (GO:0042092); mast cell activation (GO:0045576); eosinophil migration (GO:0072677); interleukin-13 production (GO:0032616).
- **CL:** intestinal tuft cell (CL:0019032); mast cell (CL:0000097); eosinophil (CL:0000771); enterocyte (CL:0000584); goblet cell (CL:0000160).

**Molecular profiling:** no human omics, single-cell or spatial data were found.

## 7. Anatomy affected

- **Main sites:** small intestine (UBERON:0002108), especially the ileum (UBERON:0002116), and the intestinal villi (UBERON:0001213).
- **Body system:** digestive.
- **Tissue and cells:** intestinal epithelium; oncospheres invade the lamina propria of the villi.
- **Organs involved rarely:** lymph nodes (UBERON:0000029) and lungs (UBERON:0002048), seen only in the malignant-transformation case ([PMID 26535513](https://pubmed.ncbi.nlm.nih.gov/26535513/)).
- **Lateralisation:** not applicable.

## 8. Timing and course

- **Onset:** mainly in childhood. Onset is gradual, or there are no symptoms at all.
- **Duration:** individual adult worms live about 4–6 weeks, but autoinfection can keep the infection going for years ([CDC](https://www.cdc.gov/dpdx/hymenolepiasis/index.html)).
- **Remission:** happens with treatment. Spontaneous clearance is plausible through acquired immunity, as seen in mice.
- **Staging:** no formal stages. Worm burden (EPG) serves as an informal severity measure.

## 9. Epidemiology and population

- **Distribution:** worldwide. It is often called the most common human tapeworm, especially in young children, and is more common in warm, resource-poor regions.
- **Schoolchildren worldwide:** across 98 studies (80,871 children), pooled *H. nana* prevalence was **3.03% (95% CI 2.35–3.78%)**, I² = 97 (Badri et al., *BMC Public Health* 2025, [PMID 40830461](https://pmc.ncbi.nlm.nih.gov/articles/PMC12366209/), Table 3). The same review gives an overall helminth prevalence: "The global prevalence of helminthic parasites was 20.6% (17.2–24.3%)."
- **Iran:** "The overall pooled prevalence estimate of H. nana in humans included 1.2 % (95 % CI = 1.0-1.4%)", including 2.2% in schoolchildren. In rodents it was 13%, highest in *Rattus* (19.6%) (Goudarzi et al. 2021, [PMID 33260017](https://pubmed.ncbi.nlm.nih.gov/33260017/)).
- **Incidence:** no reliable figures. GBD does not report hymenolepiasis separately.
- **Sex ratio:** no consistent difference reported.
- **Inheritance, penetrance, founder effects, carrier frequency:** not applicable.

## 10. Diagnostics

- **Standard test:** stool microscopy (ova and parasite examination) to find the eggs.
  - *H. nana* eggs are oval and 30–50 µm ([CDC DPDx](https://www.cdc.gov/dpdx/hymenolepiasis/index.html)).
  - *H. diminuta* eggs are larger.
  - Concentration methods and repeated samples improve sensitivity.
- **Measuring burden:** egg counts by Kato-Katz (EPG).
- **Molecular tests:** PCR and sequencing to identify the species and genotype ([PMID 12553576](https://pubmed.ncbi.nlm.nih.gov/?term=Hymenolepis+nana+cryptic+species+complex+rodent+human); [PMID 26642941](https://pubmed.ncbi.nlm.nih.gov/?term=Hymenolepis+nana+cryptic+species+complex+rodent+human)).
  - A pan-eukaryotic PCR on a tissue biopsy identified *H. nana* in the malignant-transformation case ([PMID 26535513](https://pubmed.ncbi.nlm.nih.gov/26535513/)).
- **Supporting blood tests:** complete blood count to look for eosinophilia or anaemia.
- **Imaging:** not routine.
- **Human genetic testing and omics:** not applicable.
- **Differential diagnosis:**
  - *H. diminuta*: larger eggs and no polar filaments.
  - *Dipylidium caninum*, *Taenia* spp.
  - Giardiasis and other causes of diarrhoea.
  - Other soil-transmitted helminths.
- **Confirming cure:** repeat a stool test about 1 month after treatment ([Merck Manual](https://www.merckmanuals.com/professional/infectious-diseases/cestodes-tapeworms/hymenolepis-nana-dwarf-tapeworm-infection)).
- **Screening:** in practice, school and community stool surveys, plus targeted screening of immunocompromised people.

## 11. Prognosis

- **General outlook:** excellent with treatment. The infection is rarely fatal.
- **Morbidity:** gastrointestinal symptoms. In children there are possible links to anaemia (OR 2.9, [PMC6283498](https://pmc.ncbi.nlm.nih.gov/articles/PMC6283498)) and to slower growth, though the growth evidence is mixed.
- **Rare severe outcome:** in HIV/AIDS, malignant transformation of the parasite with invasive masses. The patient died, of renal failure according to [Nature news](https://www.nature.com/articles/nature.2015.18726) ([PMID 26535513](https://pubmed.ncbi.nlm.nih.gov/26535513/)).
- **Factors that worsen prognosis:** heavy worm burden, immunosuppression, and reinfection in the household or institution.
- **Biomarkers that predict outcome:** none identified.

## 12. Treatment

- **First line:** praziquantel (NCIT C62066; CHEBI:8348; I did not check these IDs), 25 mg/kg as a single dose ([CDC Clinical Care](https://www.cdc.gov/hymenolepis/hcp/clinical-care/); [Merck](https://www.merckmanuals.com/professional/infectious-diseases/cestodes-tapeworms/hymenolepis-nana-dwarf-tapeworm-infection)).
  - It acts by increasing calcium permeability of the tegument (the worm's outer surface), which leads to spastic paralysis of the worm.
  - Cure rate in a 1978 Korean study: 96.8%, with 99.8% egg reduction ([BVS record](https://search.bvsalud.org/portal/resource/en/wpr-66927); PMID not retrieved).
- **Alternatives:**
  - **Nitazoxanide.** Paediatric dosing: 100 mg twice daily for 3 days at ages 12–47 months; 200 mg twice daily for 3 days at ages 4–11 years ([CDC](https://www.cdc.gov/hymenolepis/hcp/clinical-care/)).
  - **Niclosamide.** Not available in the US.
  - **Albendazole.** Less effective.
- **Comparative trial (Peru, children).** Nitazoxanide cured 82% (32/39) of hymenolepiasis cases versus 96% for praziquantel, and "Each of the drugs produced egg reduction rates in excess of 98%" (Juan et al., *Trans R Soc Trop Med Hyg* 2002;96:193–6, [PMID 12055813](https://pubmed.ncbi.nlm.nih.gov/12055813/)).
- **Re-treatment:** some clinicians repeat the dose because praziquantel may not kill cysticercoids still inside the villi. This is common practice, but I did not retrieve a source for it in this session.
- **Not applicable:** pharmacogenomics, gene, cell and RNA therapies, immunotherapy, and surgery. Supportive care means hydration and treating anaemia.
- **Trials:** no registered NCT trials specific to hymenolepiasis were retrieved.

## 13. Prevention

- **Primary prevention:**
  - Hand hygiene and sanitation.
  - Rodent and insect control.
  - Protecting stored grain and cereals.
  - Health education in schools and institutions ([CDC](https://cdc.gov/hymenolepis/about/index.html)).
- **Secondary prevention:** stool screening, and treating household and institutional contacts.
- **Tertiary prevention:** screening and treating immunocompromised patients to prevent heavy infection or invasive disease.
- **Vaccine:** none.
- **Genetic counselling:** not applicable.
- **Mass drug administration:** praziquantel MDA for schistosomiasis may incidentally reduce *H. nana*. This is inferred, not sourced in this session.

## 14. Other species and natural infection

- **Natural hosts:** rodents, including *Mus musculus* (NCBITaxon:10090) and *Rattus* spp. Pooled rodent prevalence in Iran was 13% ([PMID 33260017](https://pubmed.ncbi.nlm.nih.gov/33260017/)).
- **Intermediate hosts:** arthropods, including fleas and *Tribolium* beetles.
- **Zoonotic potential:** recognised, though how far it matters for human disease is debated because of the cryptic species complex ([PMID 12553576](https://pubmed.ncbi.nlm.nih.gov/?term=Hymenolepis+nana+cryptic+species+complex+rodent+human)).
  - Thompson 2015, "Neglected zoonotic helminths: *Hymenolepis nana*, *Echinococcus canadensis* and *Ancylostoma ceylanicum*", *Clin Microbiol Infect* 21:426–432 ([Murdoch portal](https://researchportal.murdoch.edu.au/esploro/outputs/journalArticle/Neglected-zoonotic-helminths-Hymenolepis-nana-Echinococcus/991005545325007891); PMID not retrieved).
- **Not applicable:** OMIA entries, breed predispositions (VBO) and orthologous host genes.

## 15. Model organisms

- **Mouse (*Mus musculus*):** the natural host, and the main model for the full direct life cycle, including autoinfection.
  - Autoinfection from cysticercoids was shown experimentally by Heyneman in 1961 ([JAX Mouseion](https://mouseion.jax.org/ssbb1961/1053)).
  - **Strain differences:** a 1989 comparison found slower clearance in C3H mice, linked to delayed recruitment of mucosal mast cells and eosinophils ([Springer](https://link.springer.com/article/10.1007/BF00930974); PMID not retrieved).
  - **Mechanism:** tuft cell/IL-13 and FOXM1 pathways respond to adult worms and their excretory–secretory products ([PMC11899370](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11899370/), 2025).
  - **Immunosuppressed mice:** show abnormal larval development ([Cambridge](https://cambridge.org/core/journals/journal-of-helminthology/article/abs/abnormal-development-of-hymenolepis-nana-larvae-in-immunosuppressed-mice/48F43D31B79D5C9B8902528027097325)). This is relevant to the human HIV case.
- ***H. microstoma* in mice:** a laboratory model with a sequenced genome ([PMID 23485966](https://pubmed.ncbi.nlm.nih.gov/23485966/)).
- ***H. diminuta* in rats and mice:** a model for helminth immunomodulation. In mice it induces a Th2 response and protects against DNBS-induced colitis ([PMC9991351](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9991351/)). This is a different species from *H. nana*.
- **Limitations:**
  - Mouse strains differ in susceptibility.
  - Whether rodent and human strains are the same species is uncertain.
  - Malignant transformation has not been reproduced in any model.
- **Genetic models:** no models that genetically engineer the disease exist. Immune knockout mice (for example IL-4/IL-13 or STAT6) are applicable in principle, but I did not retrieve any studies using them here.

---

### Evidence gaps
- PMIDs not retrieved: Thompson 2015; the 1989 study of mast cells and eosinophils by mouse strain; the Bolivian anaemia study; the 1978 praziquantel study.
- Not confirmed independently: the ICD-11 code (1F74) and the HPO, GO, CL, UBERON, NCIT and CHEBI IDs suggested above.
- No QoL or GBD data specific to hymenolepiasis were found.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 15 |
| Resolved | 15 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 2 |
| Quoted claims found in source | 2 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 15 |
| On topic | 10 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 34 |
| Resolved | 33 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 1 |
| Unverifiable | 0 |
| Terms whose name was checked | 15 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 12 |
| Terms whose name is worth a second look | 3 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0005802` (2 mentions) - the report calls it "given in the request; I did not check it independently"; MONDO calls it **hymenolepiasis**
- `DOID:10074` (3 mentions) - the report calls it "Disease Ontology"; DOID calls it **hymenolepiasis**
- `HP:0002027` (1 mention) - the report calls it "Symptom"; HP calls it **Abdominal pain**
- `HP:0002014` (1 mention) - the report calls it "Symptom"; HP calls it **Diarrhea**
- `HP:0002039` (1 mention) - the report calls it "Symptom"; HP calls it **Anorexia**
- `HP:0012378` (1 mention) - the report calls it "Symptom"; HP calls it **Fatigue**
- `HP:0002315` (1 mention) - the report calls it "Symptom"; HP calls it **Headache**
- `HP:0410309` (1 mention) - the report calls it "check this ID"; HP calls it **Alpha-aminoadipic aciduria**
- `HP:0001903` (1 mention) - the report calls it "Lab"; HP calls it **Anemia**
- `HP:0001880` (1 mention) - the report calls it "Lab"; HP calls it **Increased total eosinophil count**
- `UBERON:0000029` (1 mention) - the report calls it "Organs involved rarely:** lymph nodes"; UBERON calls it **lymph node**
- `NCBITaxon:10090` (1 mention) - the report calls it "Mus musculus", "Natural hosts:** rodents, including *Mus musculus"; NCBITaxon calls it **Mus musculus**

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `CHEBI:8348` (CHEBI_8348) (1 mention) - replaced by `CHEBI:258351`

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `GO:0042092` (1 mention) - the report calls it "GO:** type 2 immune response"; GO calls it **type 2 immune response**
- `CL:0019032` (1 mention) - the report calls it "CL:** intestinal tuft cell"; CL calls it **mature intestinal tuft cell**, and lists "intestinal tuft cell" among its other names
- `UBERON:0002108` (1 mention) - the report calls it "Main sites:** small intestine"; UBERON calls it **small intestine**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `NCBITaxon:10090` - called "Mus musculus", "Natural hosts:** rodents, including *Mus musculus"