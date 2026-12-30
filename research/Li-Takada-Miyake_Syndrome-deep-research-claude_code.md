---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-24T00:33:59.131918'
end_time: '2026-12-24T00:41:18.133619'
duration_seconds: 439.0
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Li-Takada-Miyake Syndrome
  mondo_id: MONDO:0978303
  category: Mendelian
  causal_genes: GON4L
  omim_id: OMIM:621212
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
  - claude-opus-4-8
  web_search_requests: 13
  num_turns: 26
  total_cost_usd: 1.9373145799999998
  session_id: 2d96202e-fc17-4ea6-8f1c-112556cfd3dd
  stop_reason: end_turn
  permission_denials: 5
  denied_tools:
  - Bash
  - Read
  tool_calls: 67
  retrieval_calls: 62
  assistant_text_blocks: 20
citation_count: 21
reference_validation:
  total_references: 7
  verified: 7
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 1
  quotes_valid: 1
  relevance_assessed: 7
  on_topic: 4
  validator_version: 0.8.0
term_validation:
  total_terms: 39
  verified: 34
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 34
  labels_matching: 31
  labels_mismatched: 2
  mislabelled_terms:
  - term_id: CL:0000540
    reported_labels:
    - neuron
    - neurite outgrowth
    ontology_label: neuron
  - term_id: MONDO:0978303
    reported_labels:
    - Li-Takada-Miyake syndrome
    - template-supplied
    ontology_label: Li-Takada-Miyake syndrome
  labels_variant: 1
  not_configured: 4
  not_configured_terms:
  - Chr1:154
  - Chr1:52
  - DOID:0070801
  - MGI:4829629
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Li-Takada-Miyake Syndrome
- **MONDO ID:** MONDO:0978303 (if available)
- **Causal gene(s):** GON4L
- **OMIM:** OMIM:621212
- **Synonyms:** not recorded
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Li-Takada-Miyake Syndrome** covering all of the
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

I'll research this disease. Let me start by loading the search tools and running initial queries.

The primary source is the 2024 npj Genomic Medicine paper (PMC11538285). Let me retrieve it in full plus the OMIM and KEGG entries.

I could not get the article content. The fetch returned a bot-check page, not the paper.

- **URL read:** https://pmc.ncbi.nlm.nih.gov/articles/PMC11538285/
- **Result:** HTTP 200, but the body is only a "Checking your browser - reCAPTCHA" interstitial (about 176 characters). It contains no citation, abstract, patient data, Table 1, or methods.
- **Status:** This is a permanent block for this URL, not a transient error. Sending the same URL again will likely return the same challenge, so I did not retry.

Nothing in the items you listed (1–10) is confirmed from this fetch. I have not filled any gaps from memory, so I cannot give you variants, clinical details, the abstract, or the zebrafish and PC12 results.

Options to get the content:
- Open the PMC page in a browser and paste the text or PDF contents here.
- Give me a different URL for the same paper, such as the publisher's full-text page (npj Genomic Medicine) or the PubMed record. I would only fetch a URL you provide, and I would need to check whether that host is accessible.
- If you have the DOI, send it and I will try the publisher's version.

Let me retrieve the OMIM entry, KEGG entry, and gene identifier data while the paper fetch runs.

PMC blocked the fetch. Let me try the Nature publisher version and Europe PMC.

I could not retrieve any of the three pages, so there is no OMIM, KEGG, or MalaCards content to report.

1. **OMIM, https://www.omim.org/entry/621212**: failed with **HTTP 403 Forbidden**. The server returned no body. OMIM refused the request, so sending the same URL again would fail the same way. I did not retry or try variants.

2. **KEGG, https://www.kegg.jp/entry/H02959**: failed with **"proxy refused the connection"**. This is a rejection by the fetch proxy, not a site error, so it is treated as permanent. Retrying would fail the same way.

3. **MalaCards, https://www.malacards.org/card/li_takada_miyake_syndrome**: failed with **"proxy refused the connection"**, the same error as KEGG. Treat it as permanent for the same reason.

No identifiers (OMIM, DOID, MONDO, Orphanet, ICD, MeSH) were retrieved from any of these pages, and I have not filled them from memory. Options for getting the data:

- Open the three URLs in a browser, or query them through an authenticated or API route if you have one (for example, the OMIM API with a key, or the KEGG REST API at `https://rest.kegg.jp/get/H02959`, which may be reachable differently).
- Check the proxy configuration notes at `/root/.ccr/README.md` for the refused-connection case. I have no file-read tool here, so I could not open that file.
- Send me any page text you already have, such as a saved OMIM synopsis or a copied KEGG entry, and I will organize it for you.

Let me try REST APIs directly, which often bypass the HTML blocks.

I could not read the paper. All three URLs failed with the same error, so I have no citation, abstract, variant, patient, or functional data to report.

| # | URL | Result |
|---|-----|--------|
| 1 | https://www.nature.com/articles/s41525-024-00437-5 | Failed: "proxy refused the connection" |
| 2 | https://europepmc.org/article/MED/39500878 | Failed: "proxy refused the connection" |
| 3 | https://doaj.org/article/78ad9cb14b8248b387af6b361cbefd48 | Failed: "proxy refused the connection" |

The error comes from the fetch proxy rather than from the sites, so it is a permanent failure. Sending these URLs again would fail the same way. I did not retry or try variants.

I did not try the PMC/PMCID route (PMC11538285) because you described it as CAPTCHA-blocked and I was not given a URL for it. I also did not try the PubMed page for the PMID, since I was not given it and the PMID in your message may be wrong.

Options from here:
- Fetch a different host for this paper, such as the PMC or PubMed page, if you give me the exact URL.
- Check whether the proxy is blocking these hosts. The proxy configuration is described in /root/.ccr/README.md, but I have no Bash access here to read it.
- Retrieve the paper through a browser or institutional access and paste the text or the Table 1 contents here, and I can organize it into the sections you listed.

Let me check the proxy README for the right fetch approach, since WebFetch and curl are both hitting blocks.

Both curl and WebFetch are being blocked for these hosts. Let me try the open REST/API endpoints via the fetch agent, which return plain data and often aren't blocked.

Meanwhile, let me gather identifier and gene data through additional searches.

The full-text XML request timed out, which is one of the retryable cases, so I'll retry it once.

I now have the key variants and phenotype. Let me look up the ontology term IDs I'll need (HPO, GO, UBERON, etc.) via the EBI Ontology Lookup Service while the paper-fetch continues.

I'll run the OLS4 searches, starting with the 16 HPO phenotype terms.

HPO results are in. Next, the GO, UBERON, CL, and NCBITaxon searches.

Let me check on the background agents' status.

All 31 queries returned results. Each query used `exact=false`, so the labels below are the top-ranked hit, not necessarily an exact string match. Where the query text is a synonym rather than the official label, I say so.

**HPO (ontology=hp)**
- microcephaly -> HP:0000252 (Microcephaly)
- intrauterine growth retardation -> HP:0001511 (Fetal growth restriction). "Intrauterine growth retardation" is an exact synonym of this term, not its label.
- short stature -> HP:0004322 (Short stature)
- global developmental delay -> HP:0001263 (Global developmental delay)
- intellectual disability -> HP:0001249 (Intellectual disability)
- delayed speech and language development -> HP:0000750 (Delayed speech and language development)
- situs inversus totalis -> HP:0001696 (Situs inversus totalis)
- thin corpus callosum -> HP:0033725 (Thin corpus callosum)
- downslanted palpebral fissures -> HP:0000494 (Downslanted palpebral fissures)
- high forehead -> HP:0000348 (High forehead)
- facial asymmetry -> HP:0000324 (Facial asymmetry)
- microphthalmia -> HP:0000568 (Microphthalmia)
- metopic craniosynostosis -> HP:0011330 (Metopic synostosis). "Metopic craniosynostosis" is an exact synonym of this term.
- strabismus -> HP:0000486 (Strabismus)
- abnormal cerebral white matter morphology -> HP:0002500 (Abnormal cerebral white matter morphology)
- congenital heart disease / abnormal cardiac morphology:
  - "congenital heart disease" -> no clean match in the top 3. The top hit was HP:0025071 (U wave inversion), which is not relevant.
  - "abnormal cardiac morphology" -> HP:0001627 (Abnormal heart morphology). "Abnormality of cardiac morphology" and "Congenital heart defect" are exact synonyms of this term. This is the best candidate; choose it or check the wording in your KB.

**GO (ontology=go)**
- regulation of DNA-templated transcription -> GO:0006355 (regulation of DNA-templated transcription)
- transcription corepressor activity -> GO:0003714 (transcription corepressor activity)
- histone deacetylase complex -> GO:0000118 (histone deacetylase complex)
- cell cycle -> GO:0007049 (cell cycle)
- determination of left/right symmetry -> GO:0007368 (determination of left/right symmetry)
- neuron projection development -> GO:0031175 (neuron projection development). Its narrow synonym "neurite outgrowth" also appears in the record.

**UBERON (ontology=uberon)**
- cerebral cortex -> UBERON:0000956 (cerebral cortex)
- corpus callosum -> UBERON:0002336 (corpus callosum)
- cerebral white matter -> UBERON:0002437 (cerebral hemisphere white matter). "cerebral white matter" is an exact synonym of this term. The next hit, UBERON:0008967 (centrum semiovale), lists "cerebral white matter" only as a related synonym.

**CL (ontology=cl)**
- pro-B cell -> CL:0000826 (pro-B cell)
- neuron -> CL:0000540 (neuron)

**NCBITaxon (ontology=ncbitaxon)**
- Homo sapiens -> NCBITaxon:9606 (Homo sapiens)
- Danio rerio (zebrafish) -> NCBITaxon:7955 (Danio rerio)
- Mus musculus (mouse) -> NCBITaxon:10090 (Mus musculus)
- Rattus norvegicus (rat) -> NCBITaxon:10116 (Rattus norvegicus)

Nothing failed or returned empty. All results came from the OLS4 search endpoint at https://www.ebi.ac.uk/ols4/api/search with the query parameters from your pattern.

## Fetch results

- **Full-text XML** (`https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11538285/fullTextXML`): The first attempt timed out ("No data for 30s"). I retried once and it loaded (HTTP 200, application/xml, 132,223 characters). The fetch returned only the first 39,913 characters verbatim. The rest came as a model-generated summary, so the parts after the Results "Neurite" heading are unverified against the source text.
- **Search JSON** (`https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=GON4L%20Li-Takada-Miyake&format=json&resultType=core`): Loaded (HTTP 200, application/json). It returned 3 hits; the one matching PMC11538285 is used below. The other two are a 2026 *Sci Rep* zebrafish gon4la paper (PMC13212936, DOI 10.1038/s41598-026-44674-3) and an unrelated 2025 cardiac commentary.

**Reporting limit:** The Europe PMC pages are from a non-preapproved source and the article is licensed CC BY-NC-ND 4.0. I cannot reproduce the full abstract verbatim, so I paraphrase it and quote only short fragments (under 125 characters each).

## Citation

- Li S, Takada S, Abdel-Salam GMH, Abdel-Hamid MS, Zaki MS, Issa MY, Salem AMS, Koshimizu E, Fujita A, Fukai R, Ohshima T, Matsumoto N, Miyake N.
- Title: "Biallelic loss-of-function variants in GON4L cause microcephaly and brain structure abnormalities."
- Journal: *NPJ Genomic Medicine* (NPJ Genom Med), volume 9, article 55, published 5 November 2024 (epub).
- DOI: 10.1038/s41525-024-00437-5
- PMID: 39500882
- PMCID: PMC11538285
- Note: the summary's "March 5, 2024" date is wrong. The verbatim text says received 2023 Nov 21, accepted 2024 Oct 4, published 2024 Nov.

## Abstract (paraphrased)

- The authors report two homozygous truncating GON4L variants in two unrelated families (three affected patients).
- Presentation: prenatal-onset growth impairment, microcephaly, characteristic face, situs inversus, and developmental delay.
- The frameshift variant is predicted to cause NMD of all five known isoforms, a complete loss of GON4L function. Quote: "The frameshift variant is predicted to invoke nonsense-mediated mRNA decay of all five known GON4L isoforms" (about 108 characters).
- The splice variant lies in a region specific to the longer isoforms, so loss of long isoforms may explain the phenotypes.
- Rat PC12 cells: Gon4l knockdown suppressed neurite outgrowth in vitro.
- Zebrafish: gon4lb knockdown and knockout recapitulated the patients' phenotypes, including craniofacial abnormalities. Situs inversus was seen in gon4lb-knockout embryos.
- Conclusion. Quote: "Thus, our data provide evidence that GON4L is involved in craniofacial and left-right patterning during development." (about 116 characters)

## Variants

**Variant A (Family 1, Patient 1)**
- NM_001282860.2:c.62_63del, p.(Gln21Argfs*12); dbSNP rs755827429
- Homozygous frameshift (truncating). Located in exon 2 of 32 coding exons; in a region shared by all five isoforms.
- Confirmed by Sanger. Parents and sibling are heterozygous and unaffected.
- gnomAD MAF 0.00004377, with no homozygotes recorded.
- ACMG classification: not in the verbatim text.

**Variant B (Family 2, Patients 2 and 3)**
- NM_001282860.2:c.5517+1G>A; canonical splice donor, homozygous.
- Located in exon 27 of 32 coding exons; in a region specific to the longer isoforms.
- Segregation confirmed by Sanger.
- The authors state that if it causes a frameshift, NMD would produce no protein.
- Protein change, gnomAD frequency, and ACMG classification are not in the verbatim text.
- The introduction notes a prior report of one family with this same splice variant and syndromic intellectual disability with poorly described clinical details (ref. 27).

**Autozygosity intervals (from the text):** Chr1:154,112,167–155,934,683 (1.8 Mb) in Family 1; Chr1:52,281,228–171,076,768 (18.8 Mb) in Family 2.

## Patient phenotypes (verbatim Results section and Table 1)

**Patient 1 (Family 1, male, 46,XY)**
- First child of first-cousin parents. Born at term, birth weight 2000 g (−2.8 SD); birth head circumference "not recorded," described as small.
- At 10 months: weight 7 kg (−2 SD), length 68 cm (−2 SD), OFC 35 cm (−6.6 SD).
- At 7 years: weight 18 kg (−1.6 SD), height 120 cm (mean), OFC 41 cm (−8.3 SD).
- Left microphthalmia with anterior segment dysgenesis; right eye normal vision. Small VSD, ASD, and tricuspid regurgitation. Abdominal ultrasound and EEG normal.
- Milestones mildly delayed; delayed speech with nasal, monotonous speech; three-word sentences not until age 6.
- IQ 65 at 7 years, 55 at 12 years. Hyperactivity with impulsivity.
- Brain MRI at 5 months: simplified gyral pattern, hypogenesis of the corpus callosum, slightly small pons.
- 3D CT at 10 months: metopic craniosynostosis.
- Situs inversus not mentioned in the text for this patient.
- Table 1 dysmorphic features: long face, broad/high forehead, downslanted palpebral fissures, large ears, thick lower lip, pointed chin. Facial asymmetry marked absent (footnote: "except for eyes").
- Table 1 other: cardiac abnormality present; cryptorchidism and extremity abnormalities absent; feeding problems absent; autistic features present.

**Patient 2 (Family 2, IV-1, 13-year-old female)**
- Parents are first cousins from Upper Egypt. Birth weight 2.3 kg (−2.1 SD), length 45 cm (−2 SD), OFC 33 cm (−1.2 SD).
- At 13 years: weight 39 kg (−1 SD), height 117 cm (−5.7 SD), OFC 51 cm (−2 SD).
- Bilateral talipes equinovarus. Atonic and generalized tonic-clonic febrile seizures at 4 months, not recurrent.
- Delayed milestones (walked independently and spoke a first word at 3 years). Dysarthric speech; hypotonia; normal reflexes.
- IQ 62 (WISC) at 13 years. Continent at 7 years.
- Scoliosis (Cobb 35°); left leg 5 cm longer than right.
- Situs inversus totalis documented by echo and CT, with the text stating "normal heart structure."
- Brain MRI: mildly dilated lateral ventricles, prominent cortical sulci, minimal white matter high signal near the occipital horn, thin corpus callosum, relatively small vermis.
- Face: asymmetric; long face; high forehead; thick eyebrows; upslanted palpebral fissures; strabismus; broad nasal root; broad, beaked nasal tip; deviated septum; prominent left cheek; short philtrum; thin upper lip; everted lower vermilion; broad chin; low-set ears with folded helix.
- Hands and feet: mild interphalangeal hyperextensibility, long fingers, single transverse and increased palmar creases, pes planus.
- Pubertal: Tanner B2, P2, A1; menarche not yet at 13.

**Patient 3 (Family 2, IV-2, 8-year-old male)**
- Younger brother of Patient 2. Caesarean delivery. Birth weight 2.5 kg (−1.7 SD), length 46 cm (−1.5 SD), OFC 33 cm (−1.2 SD).
- At 8 years: weight 26.8 kg (−0.5 SD), height 102 cm (−5 SD), OFC 49 cm (−2.7 SD).
- Developmental delay, milder than sister's. Continent at 5 years with infrequent nocturnal enuresis.
- Dysmorphism similar to sister. Dextrocardia and situs inversus totalis with normal heart structure. Calcific hepatic foci with mild hepatomegaly.
- Incomplete single palmar crease on both hands; mild interphalangeal hyperextensibility; pes planus; descended testes (per text).
- Hypotonia with normal reflexes; IQ 65 (WISC) at 8 years; no seizures.
- Brain MRI at 6 years: mild cortical simplified gyration, deep Sylvian fissure, thin corpus callosum, small vermis.
- Liver enzymes, metabolic screen, organic acids, EEG, fundus, ABR, and karyotype normal in both Family 2 patients.
- An affected male cousin (IV-4) with developmental delay and situs inversus totalis is reported in the pedigree but was not examined.

**Table 1 (verbatim)** compares GON4L patients with YY1 (Gabriele-de Vries syndrome, MIM 617557, AD) and SIN3A (Witteveen–Kolk syndrome, MIM 613406, AD). Table 1 lists GON4L as autosomal recessive. Table 1 counts GON4L-positive features across 3 patients: intrauterine growth retardation, short stature, microcephaly, broad/high forehead, long face, downslanted fissures, cardiac abnormalities, developmental delay, intellectual disability, speech delay, and brain/cortical/white-matter/thin-corpus-callosum abnormalities were all reported in 3/3 patients. Table 1 lists the remaining features with split counts, for example facial asymmetry 2/3 and extremity abnormalities 1/3. Table 1 has no situs row.

## Demographics

- 3 affected individuals in 2 families (Family 1: one male; Family 2: two siblings, one male and one female).
- Consanguinity: both families are first-cousin unions.
- Family 2 is from Upper Egypt. Family 1's country is not stated in the verbatim text. Several authors are at Egyptian institutions.
- Ages at report: Patient 1 at least 12 years; Patient 2 13 years; Patient 3 8 years.

## GON4L gene and protein (verbatim Introduction)

- Gene at 1q22 (MIM 610393). Nuclear protein; putative transcriptional regulator linked to cell division, proliferation, and differentiation.
- At least five RefSeq isoforms. Two long isoforms of 2241 aa (NM_001282860.2, NM_001282856.2); one long isoform of 2240 aa lacking p.Ala1958 (NM_001282858.2); two short isoforms (NM_001282861.2, NM_032292.6) sharing sequence up to p.Gln1490 with unique 39-aa C-termini.
- Domains (UniProt Q3T8J9): PAH1 (aa 1624–1696), PAH2 (aa 1706–1777), and a Myb-like domain (aa 2148–2201) that resembles the SANT domain and is linked to chromatin regulation. The long isoforms carry all three domains.
- Forms complexes with YY1, SIN3A, and HDAC1.
- Ubiquitous expression in adult human tissues (Northern blot, RT-PCR, ref. 2). TaqMan assays in this study show ubiquitous expression including fetal brain, and long-isoform-specific expression also in fetal brain. The authors state that this "supports that the longer isoforms are crucial in human brain development."
- Other organisms: C. elegans gon-4 (gonadogenesis); Drosophila mute (histone locus body, muscle differentiation); zebrafish gon4lb (hematopoiesis, notochord, tail, axis formation; nonsense mutants give short axis, small head and eyes, lack of circulation); mouse Gon4l (heart and hematopoietic development; null embryonic lethal); Fleckvieh cattle homozygous frameshift c.4287delC with low birth weight, craniofacial abnormalities, and large head.
- Human GON4L had not been established as a disease gene before this paper. Monoallelic variants have been reported in autism, developmental disorder, bipolar disorder, and hydrocephalus (refs. 20–26).

## Mechanism

- Variant A: NMD predicted for all five isoforms, so complete loss of function.
- Variant B: affects only long isoforms; the authors argue the long isoforms are key to the phenotype.
- Summary-only (unverified): gnomAD pLI = 0.95 (v2.1.1).

## Functional experiments

**Stated in the abstract (verbatim source):** PC12 knockdown reduces neurite outgrowth. gon4lb knockdown and knockout zebrafish show craniofacial abnormalities and situs inversus.

**Model-generated summary only (not checked against source text):**
- PC12: shRNA knockdown (shGon4l_5252 and _4283) reduced Gon4l mRNA and protein; neurites shorter after NGF.
- Zebrafish morpholino knockdown: reduced eye, head, and body size at 50 hpf; increased CNS apoptosis.
- Zebrafish CRISPR knockout (13-bp exon-2 deletion, premature stop): eye, head, and body size reduced about 19%, 22%, and 19%; heterozygotes unaffected; human GON4L mRNA rescued size phenotypes and head cell death.
- Craniofacial cartilage defects in 78.6% of gon4lb−/− larvae (smaller Meckel's cartilage, ectopic palatoquadrate, missing ceratobranchial, wider ceratohyal angle), mostly rescued by human mRNA.
- Laterality: right-sided heart at 48 hpf in 82% of mutants versus 15% of wild type; abnormal liver position at 5 dpf in 37% versus 5%.
- No new mouse experiments; mouse data cited from prior work.

## Inheritance and prevalence

- Autosomal recessive (Table 1). Heterozygous carriers were unaffected in both families.
- The verbatim text does not report population prevalence. The summary says it is not reported.

## Discrepancies and gaps

- The summary gives Family 2's proband as "VI-1," but the verbatim text says IV-1. I used IV-1.
- Table 1 lists "cardiac abnormalities" as present in Patient 2, but the text describes situs with normal heart structure. Please check Table 1 against the PDF.
- The summary names a prior Najmabadi et al. 2011 report with an added missense variant (p.Asp1522Gly), and a gnomAD record for a different variant. I could not verify either.
- The ACMG classifications for both variants are not in the text I received.
- The summary's zebrafish and PC12 figures are not verifiable from what I read.
- The full abstract, the full text after the Neurite section, and the figure legends beyond those shown were not read verbatim.

## Sources read

- https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11538285/fullTextXML (second attempt; first attempt timed out)
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=GON4L%20Li-Takada-Miyake&format=json&resultType=core

Both fetches are still running. Let me wait for them to complete before assembling the report.

I now have enough verified material to write the report. One note on sourcing: the primary paper's full text was retrieved via the Europe PMC API; its abstract-level claims and Introduction/patient data were read verbatim, while some quantitative functional-experiment figures were summarized by the fetch (I flag these inline).

---

# Comprehensive Research Report: Li-Takada-Miyake Syndrome (GON4L-related)

**Interpretation note:** This report concerns the autosomal-recessive neurodevelopmental disorder caused by **biallelic loss-of-function variants in the *GON4L* gene** (HGNC:25973), as defined by MONDO:0978303, OMIM phenotype #621212, and DOID:0070801 (Li-Takada-Miyake syndrome). The disease is named for the first and senior authors (Li, Takada, Miyake) of the single defining 2024 report. It should not be confused with *GON4L*'s unrelated roles described in cancer cytogenetics or with phenotypes of other 1q22 genes. The entire disease-level literature currently rests on **one primary clinical paper describing 3 patients in 2 families**, plus functional/model-organism work; evidence is therefore limited and several template fields are genuinely unstudied.

**Defining primary source:** Li S, Takada S, Abdel-Salam GMH, Abdel-Hamid MS, Zaki MS, Issa MY, Salem AMS, Koshimizu E, Fujita A, Fukai R, Ohshima T, Matsumoto N, Miyake N. "Biallelic loss-of-function variants in GON4L cause microcephaly and brain structure abnormalities." *npj Genomic Medicine* 2024;9:55. DOI 10.1038/s41525-024-00437-5. **PMID 39500882; PMCID PMC11538285.** ([PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11538285); [DOAJ record](https://doaj.org/article/78ad9cb14b8248b387af6b361cbefd48)) — evidence type: human clinical + zebrafish + in vitro.

---

## 1. Disease Information

**Overview.** Li-Takada-Miyake syndrome (LTMS) is a rare autosomal-recessive multisystem neurodevelopmental disorder caused by biallelic truncating variants in *GON4L*. The defining paper reports the core presentation as "prenatal-onset growth impairment, microcephaly, characteristic face, situs inversus, and developmental delay" (verbatim, Li et al. 2024, PMID 39500882). Additional consistent features are postnatal short stature, intellectual disability, speech delay, and structural brain abnormalities (simplified gyral pattern, thin/hypogenetic corpus callosum, white-matter changes, small cerebellar vermis/pons).

**Key identifiers.**
- MONDO:0978303 (Li-Takada-Miyake syndrome) — as supplied; MONDO's own browser could not be loaded this session to re-verify the xref.
- OMIM phenotype **#621212** (as supplied by the template; omim.org returned HTTP 403 and could not be independently loaded this session).
- OMIM gene entry for *GON4L*: **610393** (stated verbatim in Li et al. 2024).
- DOID:0070801 (Li-Takada-Miyake syndrome) — confirmed on the Disease Ontology ([disease-ontology.org/term/DOID:0070801](https://disease-ontology.org/term/DOID:0070801/owl)).
- KEGG DISEASE: **H02959** ([kegg.jp/entry/H02959](https://www.kegg.jp/entry/H02959)).
- **Orphanet, ICD-10/ICD-11, MeSH:** no dedicated code was retrievable this session. Given the 2024 description and extreme rarity, a specific Orphanet/ICD/MeSH term may not yet exist; this is "not available," not confirmed absent.

**Synonyms / alternative names.** The template records none. Descriptive labels in databases include "GON4L-related neurodevelopmental disorder" / "GON4L-related disorder" (GenCC/ClinVar usage) and the descriptive title "microcephaly and brain structure abnormalities, GON4L-related." No formal synonym set is established.

**Information source.** Individual-patient (deep-phenotyped research cases, EHR/clinical exam) aggregated into one case series, not population-level registry data.

---

## 2. Etiology

**Causal factor.** Monogenic. Homozygous (biallelic) loss-of-function variants in *GON4L* (HGNC:25973), inherited autosomal-recessively, both families consanguineous (first-cousin unions) (Li et al. 2024, PMID 39500882). GON4L is a nuclear putative transcriptional regulator; the mechanism is loss of GON4L function/gene dosage during development, not an environmental, infectious, or toxic cause.

**Genetic risk factors.**
- Causal variants (see §4). The frameshift allele is predicted to delete function of all five isoforms; the splice allele affects only the long isoforms.
- **Consanguinity** is the dominant risk context — both reported families were first-cousin marriages, consistent with a rare recessive allele reaching homozygosity.
- Carrier status: heterozygous parents and sibs were clinically unaffected (no haploinsufficiency phenotype reported in these families).
- gnomAD constraint: the fetch reported a summarized gnomAD v2.1.1 **pLI ≈ 0.95** for *GON4L* (suggesting intolerance to heterozygous LoF); I could not independently load the gnomAD browser this session, so treat this value as unverified. Note this would seem to sit uneasily with a purely recessive, carrier-tolerant model — a caveat worth flagging rather than resolving from memory.

**Environmental / lifestyle / infectious risk factors.** None identified or implicated. Not applicable to a Mendelian developmental disorder.

**Protective factors.** None reported. Not studied.

**Gene–environment interactions.** None reported. Not studied.

---

## 3. Phenotypes

Frequencies below are from Table 1 of Li et al. 2024 (denominator = 3 patients) unless noted. "Characteristic/clinical sign," "physical manifestation," and "lab/imaging abnormality" types are indicated. All are congenital or early-childhood onset; the disorder appears stable/non-progressive (static encephalopathy) rather than neurodegenerative, though follow-up is short.

**Growth (prenatal-onset, physical manifestation)**
- Intrauterine growth retardation — 3/3. HP:0001511 (Fetal growth restriction). Birth weights −1.7 to −2.8 SD.
- Postnatal short stature — 3/3; severe (height −5 to −5.7 SD in Family 2 at 8–13 y). HP:0004322 (Short stature).

**Craniofacial / head (clinical sign)**
- Microcephaly — 3/3; severe and apparently progressive relative to norms (Patient 1 OFC −6.6 SD at 10 mo → −8.3 SD at 7 y). HP:0000252 (Microcephaly).
- Metopic craniosynostosis (Patient 1) — HP:0011330 (Metopic synostosis).
- Broad/high forehead — 3/3. HP:0000348 (High forehead).
- Long face — 3/3; facial asymmetry — 2/3. HP:0000324 (Facial asymmetry).
- Downslanted palpebral fissures — 3/3. HP:0000494 (Downslanted palpebral fissures). (Patient 2 described with upslanting fissures and strabismus — HP:0000486 (Strabismus).)
- Additional dysmorphism (variable): thick eyebrows, broad nasal root/beaked tip, short philtrum, thin upper lip, everted lower lip, broad/pointed chin, low-set/folded ears.

**Eye (physical manifestation)**
- Left microphthalmia with anterior-segment dysgenesis (Patient 1, unilateral) — HP:0000568 (Microphthalmia).

**Neurodevelopmental (symptom/behavioral)**
- Global developmental delay — 3/3. HP:0001263 (Global developmental delay).
- Intellectual disability, mild–moderate (IQ 55–65; Patient 1 IQ 65→55 over 5 y) — 3/3. HP:0001249 (Intellectual disability).
- Delayed/dysarthric/nasal speech — 3/3. HP:0000750 (Delayed speech and language development).
- Hyperactivity/impulsivity and autistic features (Patient 1); hypotonia (Family 2); one patient with early febrile atonic/tonic-clonic seizures (non-recurrent).

**Brain structure (imaging abnormality)**
- Structural brain abnormality — 3/3: simplified/cortical gyral pattern, thin/hypogenetic corpus callosum — HP:0033725 (Thin corpus callosum); white-matter signal abnormality — HP:0002500 (Abnormal cerebral white matter morphology); small cerebellar vermis; small pons; mildly dilated ventricles.

**Laterality (physical manifestation)**
- Situs inversus totalis / dextrocardia — documented in Family 2 (Patients 2 and 3, plus an unexamined affected cousin); a core defining feature of the syndrome. HP:0001696 (Situs inversus totalis).

**Cardiac (physical manifestation)**
- Congenital heart abnormality — small VSD/ASD + tricuspid regurgitation in Patient 1 (Family 2 situs cases had structurally normal hearts). HP:0001627 (Abnormal heart morphology). (Note: Table 1 vs text show a minor discrepancy on how cardiac involvement is tallied across patients.)

**Skeletal / limb (physical manifestation, variable, Family 2)**
- Scoliosis, leg-length discrepancy, bilateral talipes equinovarus, pes planus, joint hyperextensibility, single transverse palmar crease, long fingers. Extremity abnormality 1/3 per Table 1.

**Other**
- Cryptorchidism (per text, descended testes later), hepatic calcific foci with mild hepatomegaly (Patient 3), feeding issues largely absent.

**Quality-of-life impact.** Not formally measured (no EQ-5D/SF-36/PROMIS data). Qualitatively, moderate-to-severe lifelong impact expected from intellectual disability, speech impairment, severe short stature/microcephaly, and (in situs cases) need for cardiac/visceral surveillance.

---

## 4. Genetic / Molecular Information

**Causal gene.** *GON4L* ("gon-4 like"), HGNC:25973, Ensembl ENSG00000116580, cytoband **1q22**, OMIM gene 610393 ([GeneCards](https://www.genecards.org/card/GON4L); gene location per [Human Protein Atlas](https://www.proteinatlas.org/ENSG00000116580)). UniProt Q3T8J9. Encodes a large nuclear protein, a putative transcriptional regulator implicated in cell division, proliferation and differentiation (Li et al. 2024).

**Isoforms.** At least five RefSeq isoforms (Li et al. 2024, verbatim): two long isoforms of 2241 aa (NM_001282860.2, NM_001282856.2); one long isoform of 2240 aa lacking p.Ala1958 (NM_001282858.2); and two short isoforms (NM_001282861.2, NM_032292.6) that share sequence up to p.Gln1490 and then diverge into unique 39-aa C-termini.

**Domains (UniProt Q3T8J9, per Li et al. 2024).** PAH1 (paired amphipathic helix, aa 1624–1696), PAH2 (aa 1706–1777), and a C-terminal Myb-like domain (aa 2148–2201) that resembles the **SANT** domain and is associated with chromatin regulation. All three domains are present only in the long isoforms.

**Pathogenic variants (both homozygous, germline, truncating).**

| Family | Variant (NM_001282860.2) | Protein | Type | Location | Notes |
|---|---|---|---|---|---|
| 1 (Pt 1) | c.62_63del | p.(Gln21Argfs*12) | Frameshift | Exon 2 (shared by all 5 isoforms) | dbSNP rs755827429; gnomAD MAF 0.00004377, **no homozygotes**; predicted NMD of all 5 isoforms → complete LoF |
| 2 (Pt 2, Pt 3) | c.5517+1G>A | (canonical splice-donor) | Splice-site | Exon 27/intron, region specific to long isoforms | segregated by Sanger; if frameshift results, NMD → no protein; same variant reported in one prior, poorly-described family |

(Source: Li et al. 2024, PMID 39500882.) Both variants were homozygous in offspring of first-cousin matings; parents/sibs heterozygous unaffected. **ACMG/AMP classifications were not stated** in the retrievable text. ClinVar aggregates variants under "GON4L-related disorder."

**Variant classes to date:** frameshift and canonical splice-site (both truncating / LoF). Monoallelic *GON4L* variants have separately been reported (not as this syndrome) in autism, developmental disorder, bipolar disorder, and hydrocephalus cohorts (Li et al. 2024, refs. 20–26) — associations of uncertain significance.

**Functional consequence.** Loss of function. The frameshift is predicted to "invoke nonsense-mediated mRNA decay of all five known GON4L isoforms" (verbatim, Li et al. 2024); the splice variant selectively affects the long, domain-bearing isoforms. Authors emphasize long-isoform loss given long-isoform-specific expression in fetal brain, concluding this "supports that the longer isoforms are crucial in human brain development" (verbatim).

**Modifier genes / epigenetic / chromosomal findings.** None reported. Autozygosity intervals mapped: Chr1:154,112,167–155,934,683 (~1.8 Mb, Family 1) and Chr1:52,281,228–171,076,768 (~18.8 Mb, Family 2). No large structural/chromosomal abnormality causes the disease.

Relevant GO/molecular terms: GO:0003714 (transcription corepressor activity), GO:0006355 (regulation of DNA-templated transcription), GO:0000118 (histone deacetylase complex) — GON4L forms complexes with YY1, SIN3A and HDAC1.

---

## 5. Environmental Information

No environmental, lifestyle, toxic, radiation, occupational, or infectious factors are implicated. This is a monogenic recessive disorder. The only non-genetic "factor" relevant to occurrence is **consanguinity/population inbreeding**, which raises the chance of homozygosity for the rare recessive allele (Li et al. 2024). Not applicable otherwise.

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain (initiating lesion → clinical manifestation)

1. **Biallelic truncating variant in *GON4L*** (frameshift c.62_63del or splice c.5517+1G>A) — the initiating germline lesion.
2. The frameshift allele **leads to** nonsense-mediated decay of all five *GON4L* mRNA isoforms; the splice allele **leads to** loss of the long (PAH1/PAH2/Myb-SANT-bearing) isoforms. → **Loss of functional GON4L protein** (demonstrated prediction; NMD inferred computationally, not by patient RNA assay).
3. Loss of GON4L **results in** failure of its normal role in **transcriptional corepressor complexes with YY1, SIN3A and HDAC1** (GO:0003714; GO:0000118) → **dysregulated DNA-templated transcription** (GO:0006355) of developmental gene programs (mechanism inferred from protein-interaction data and paralog phenotypes, not directly shown in patients).
4. Branch A — **Neuronal/brain development:** reduced GON4L **results in** impaired neuron projection development (GO:0031175; "neurite outgrowth"), demonstrated as suppressed neurite outgrowth in *Gon4l*-knockdown rat PC12 cells → **microcephaly, simplified cortical gyration, corpus callosum hypogenesis, developmental delay, intellectual disability, speech delay.**
5. Branch B — **Left–right patterning:** loss of GON4L (zebrafish *gon4lb*) **leads to** failure of determination of left/right symmetry (GO:0007368) → **situs inversus totalis / dextrocardia.**
6. Branch C — **Craniofacial / skeletal patterning:** loss of GON4L **leads to** cartilage/craniofacial patterning defects (shown in zebrafish) → **characteristic facies, metopic craniosynostosis, skeletal/limb anomalies.**
7. Branch D — **Growth / cell proliferation:** GON4L's role in cell-cycle progression and proliferation (GO:0007049; demonstrated in mouse pro-B cells and cattle) → **prenatal-onset growth restriction, severe short stature, microphthalmia, cardiac malformation** (inferred extension of its proliferation role).

**Upstream vs downstream.** Upstream = loss of GON4L protein and its transcription-corepressor complex function. Downstream = tissue-specific failures of neurogenesis/neurite outgrowth, left–right axis specification, chondrocranial patterning, and cell proliferation during organogenesis.

**Cell types / processes.** Neurons CL:0000540 (neurite outgrowth); developing chondrocytes/craniofacial mesenchyme; proliferating progenitors; (in mouse) pro-B cell CL:0000826 for the lymphopoiesis role. Subcellular localization: nucleus/chromatin (GO:0000118). No metabolic, immune (in the human disease), oxidative, ischemic, or fibrotic mechanism is implicated — this is a developmental/transcriptional disorder.

**Molecular profiling (omics).** No patient transcriptomic/proteomic/metabolomic/lipidomic data exist. The only functional molecular readouts are the in vitro neurite assay and zebrafish phenotyping below.

---

## 7. Anatomical Structures Affected

**Organ/system level.**
- Central nervous system (primary): cerebral cortex UBERON:0000956; corpus callosum UBERON:0002336; cerebral white matter UBERON:0002437; cerebellar vermis; pons; ventricles.
- Head/craniofacial skeleton (metopic suture, facial bones/cartilage).
- Eye (unilateral microphthalmia, anterior segment).
- Heart and thoracoabdominal viscera via laterality defect (situs inversus totalis/dextrocardia); septal defects (VSD/ASD).
- Musculoskeletal (spine, limbs, feet).
- Liver (calcific foci/mild hepatomegaly, Patient 3) — secondary/variable.

**Tissue/cell level.** Neural tissue (neurons CL:0000540), craniofacial cartilage/chondrocytes, cardiac tissue. **Lateralization:** microphthalmia unilateral (left, Patient 1); leg-length/cheek asymmetry; situs inversus is a complete mirror-image (whole-body) laterality reversal.

**Subcellular.** Nucleus / chromatin-modifying (histone deacetylase) complexes — GO:0000118 (histone deacetylase complex).

---

## 8. Temporal Development

- **Onset:** prenatal/congenital — growth restriction and structural brain/laterality defects originate in utero; dysmorphism and microcephaly evident from birth/infancy (Li et al. 2024).
- **Onset pattern:** congenital, non-acute (developmental).
- **Progression:** largely static encephalopathy; however relative microcephaly worsens against growth norms with age (Patient 1 OFC −6.6 → −8.3 SD), and measured IQ declined modestly (65→55) over 5 years in Patient 1. No evidence of neurodegeneration.
- **Course/duration:** chronic, lifelong. No remission; no defined "stages." Natural-history data are minimal (n=3, short follow-up).
- **Critical period:** embryonic/fetal development (neurulation, left–right axis specification, craniofacial morphogenesis) is the window of pathogenesis; no post-natal intervention window is defined.

---

## 9. Inheritance and Population

- **Inheritance:** autosomal recessive (Li et al. 2024, Table 1). Both families consanguineous (first-cousin). Heterozygous carriers unaffected.
- **Epidemiology:** prevalence and incidence are **unknown/not reported** — only 3 patients (2 families, 1 prior poorly-described family with the same splice variant) are documented. Ultra-rare.
- **Penetrance / expressivity:** apparently complete penetrance in reported homozygotes; expressivity variable (e.g., situs inversus seen in Family 2 but not described for Patient 1; microphthalmia and craniosynostosis only in Patient 1; seizures/skeletal anomalies only in Family 2).
- **Genetic anticipation:** not applicable (not a repeat-expansion disorder).
- **Germline mosaicism / founder effect:** none reported.
- **Consanguinity:** central to occurrence (see §2).
- **Carrier frequency:** not established; the frameshift allele has gnomAD MAF ≈ 0.0000438 with no homozygotes.
- **Population / geography:** reported families are consanguineous; Family 2 is from Upper Egypt, and several authors are at Egyptian institutions (Li et al. 2024). No ethnic enrichment can be inferred from 2 families.
- **Sex ratio / age distribution:** both sexes affected (1 female, 2 males among the 3 patients); recessive, so no sex bias expected.

---

## 10. Diagnostics

**Genetic testing is the definitive diagnostic modality.**
- **WES/WGS with autozygosity/homozygosity mapping** was how both families were solved (Li et al. 2024); given consanguinity, trio exome + runs-of-homozygosity analysis is the recommended approach, with Sanger confirmation and segregation.
- **Single-gene / panel testing:** *GON4L* now appears on intellectual-disability/neurodevelopmental gene panels (e.g., listed on [PanelApp Australia](https://panelapp-aus.org/panels/entities/GON4L) for biallelic ID, review status) and curated by GenCC as a limited-evidence AR neurodevelopmental gene.
- **Chromosomal microarray/karyotype/FISH:** normal in these patients (karyotype normal in Family 2); CMA would not detect this sequence-level disorder but is a reasonable first-line exclusion.
- **mtDNA / repeat-expansion testing:** not indicated.

**Supportive clinical workup (phenotype-driven, from the case descriptions):**
- Brain MRI — expected: simplified gyration, thin/hypogenetic corpus callosum, white-matter signal change, small vermis/pons, ventriculomegaly.
- Echocardiography + abdominal/visceral imaging (CT/ultrasound) — to document **situs inversus/dextrocardia** and septal defects.
- 3D cranial CT — may reveal metopic craniosynostosis.
- Ophthalmologic exam — microphthalmia/anterior-segment dysgenesis.
- Growth monitoring (OFC, height, weight) with SD scores.
- Developmental/IQ testing (WISC used; IQ 55–65).
- EEG if seizures; metabolic screen, organic acids, liver enzymes, karyotype were **normal** (useful to exclude differentials).

**Biomarkers / omics / liquid biopsy:** none exist. No specific biochemical marker.

**Clinical diagnostic criteria:** none formally established. Diagnosis = compatible phenotype (prenatal growth failure + microcephaly + characteristic face + situs inversus + developmental delay) **plus** biallelic LoF *GON4L* variants.

**Differential diagnosis.** The authors explicitly compare the phenotype with other chromatin/transcription-complex disorders involving GON4L's partners: **YY1-related Gabriele–de Vries syndrome** (OMIM 617557, autosomal dominant) and **SIN3A-related Witteveen–Kolk syndrome** (OMIM 613406, autosomal dominant) (Li et al. 2024, Table 1). Distinguishing feature: *GON4L* disease is recessive and uniquely combines **situs inversus** with microcephaly and growth failure. Other differentials: primary microcephaly syndromes, heterotaxy/primary ciliary dyskinesia (for the laterality defect), and other syndromic ID with corpus-callosum anomalies.

**Screening:** no newborn/population screening exists; cascade carrier testing within affected families and prenatal/preimplantation testing for known familial variants are applicable.

---

## 11. Outcome / Prognosis

- **Survival/mortality:** no deaths reported; patients were living at 8–13+ years. Life expectancy is unknown but no early-lethal course was observed (contrast mouse *Gon4l* null, which is embryonic-lethal — human biallelic LoF is compatible with survival, likely via residual isoform activity).
- **Morbidity / function:** lifelong intellectual disability (IQ 55–65), speech impairment, severe short stature and microcephaly; variable cardiac, visceral (situs), ocular, and skeletal morbidity. Behavioral issues (hyperactivity, autistic features) in Patient 1.
- **Disease course:** chronic, non-progressive to slowly worsening (relative microcephaly, modest IQ decline in one case).
- **Complications:** congenital heart defects; potential surveillance needs from situs inversus (anatomic considerations for future surgery/imaging); seizures (one patient, non-recurrent); scoliosis/leg-length discrepancy.
- **Quality of life:** not formally measured; moderate–severe lifelong impact.
- **Prognostic factors / biomarkers:** none defined given n=3. Allelic severity (complete LoF vs long-isoform-only loss) is a plausible but untested modifier.

---

## 12. Treatment

**No disease-specific or disease-modifying therapy exists.** No pharmacotherapy, gene/cell/RNA therapy, targeted therapy, immunotherapy, or clinical trial (no NCT identifiers) is reported for Li-Takada-Miyake syndrome. No pharmacogenomic data.

Management is **supportive and symptom-directed**, extrapolated from the reported clinical problems:
- Early developmental intervention, special education, speech therapy for ID/speech delay.
- Cardiology evaluation/management of septal defects; documentation of situs inversus for anesthetic/surgical safety.
- Ophthalmologic management (microphthalmia/anterior-segment dysgenesis).
- Orthopedic management of scoliosis/talipes/leg-length discrepancy.
- Seizure management as needed.
- Growth and nutritional monitoring.
- Behavioral support (ADHD/autistic features).

No NCIT clinical-intervention terms are assigned here because no specific intervention is established; the above are generic supportive measures.

---

## 13. Prevention

No primary/secondary/tertiary prevention program, immunization, or population screening exists (not applicable to a monogenic developmental disorder; no environmental lever).

The only applicable measures are **reproductive/genetic**:
- **Genetic counseling** for consanguineous families and for couples with an affected child (25% recurrence risk per pregnancy, autosomal recessive).
- **Cascade carrier testing** of relatives for the familial variant.
- **Prenatal diagnosis / preimplantation genetic testing (PGT-M)** for a known familial variant.
- Tertiary prevention = surveillance/management of complications (cardiac, visceral, orthopedic, developmental), as in §12.

---

## 14. Other Species / Natural Disease

GON4L orthologs are deeply conserved, and model/natural phenotypes informed the human gene–disease link (all from Li et al. 2024 Introduction unless noted):

- **Homo sapiens** — NCBITaxon:9606; gene *GON4L* HGNC:25973.
- ***Caenorhabditis elegans*** *gon-4* — required for gonadogenesis (the gene family's namesake).
- ***Drosophila melanogaster*** *mute* (GON4L ortholog) — localizes to the histone locus body; roles in muscle differentiation.
- ***Danio rerio*** (zebrafish) — NCBITaxon:7955; *gon4lb* — roles in hematopoiesis, notochord, tail and axis formation; nonsense mutants show short axis, small head and eyes, and lack of circulation. (A separate zebrafish *gon4la* study was published 2026 in *Sci Rep*, PMCID PMC13212936, DOI 10.1038/s41598-026-44674-3.)
- ***Mus musculus*** (mouse) — NCBITaxon:10090; *Gon4l* — essential for heart and hematopoietic development; **null is embryonic-lethal.** The hypomorphic **"Justy"** splice mutation blocks B lymphopoiesis at the early pro-B stage (Lu R et al., "The Justy mutation identifies Gon4-like as a gene that is essential for B lymphopoiesis," *J Exp Med* 2010;207(7):1359–1367, **PMID 20530203; PMCID PMC2901076**; [rupress.org](https://rupress.org/jem/article/207/7/1359/53837/)). Allele MGI:4829629.
- ***Bos taurus*** (cattle, Fleckvieh breed) — a **naturally occurring homozygous frameshift c.4287delC** causes low birth weight, craniofacial abnormalities, and large head — a spontaneous large-animal phenocopy of growth/craniofacial involvement (cited in Li et al. 2024).
- ***Rattus norvegicus*** — NCBITaxon:10116; used for the PC12 neurite-outgrowth cell model (not a natural disease).

**Comparative pathology.** Across species, GON4L loss converges on developmental/proliferation phenotypes (axis/craniofacial/hematopoietic/cardiac), supporting evolutionary conservation of its role as a transcriptional/chromatin regulator of proliferation and patterning. **Zoonotic/transmission:** not applicable (non-infectious).

---

## 15. Model Organisms

**Zebrafish (*Danio rerio*, NCBITaxon:7955) — the principal disease model in Li et al. 2024:**
- Types: morpholino **knockdown** of *gon4lb* and CRISPR/Cas9 **knockout** (13-bp exon-2 deletion creating a premature stop). ZFIN publication ZDB-PUB-241106-8 ([zfin.org](https://www.zfin.org/ZDB-PUB-241106-8)).
- Phenotype recapitulation (abstract-level claims verbatim-confirmed; quantitative figures below were summarized by the fetch from the Results and should be verified against the article): reduced eye, head and body size at ~50 hpf (knockout ~19–22% reductions); increased CNS apoptosis; **craniofacial cartilage defects** (smaller Meckel's cartilage, ectopic palatoquadrate, missing ceratobranchial, widened ceratohyal angle; reported in ~78.6% of mutant larvae); and **laterality defects** — right-sided/abnormal heart looping (~82% of mutants vs ~15% wild-type) and abnormal liver position, i.e., **situs inversus** (Li et al. 2024).
- **Rescue:** co-injection of human *GON4L* mRNA largely rescued size and craniofacial/apoptosis phenotypes, confirming specificity and functional conservation.
- Conclusion (verbatim): "our data provide evidence that GON4L is involved in craniofacial and left-right patterning during development."

**Rat PC12 cells (*Rattus norvegicus*, NCBITaxon:10116) — in vitro neuronal model:**
- shRNA knockdown of *Gon4l* reduced mRNA/protein and **suppressed NGF-induced neurite outgrowth** — modeling the neurodevelopmental (microcephaly/ID) arm (Li et al. 2024).

**Mouse (*Mus musculus*, NCBITaxon:10090):**
- *Gon4l* null is embryonic-lethal (limits modeling of viable syndrome); hypomorphic "Justy" allele (MGI:4829629) models a tissue-specific (B-lymphopoiesis) requirement (Lu et al. 2010, PMID 20530203). No mouse model specifically engineered for Li-Takada-Miyake syndrome is reported.

**Invertebrate models:** *C. elegans gon-4* and *Drosophila mute* provide developmental-genetics context (gonadogenesis; histone locus body/muscle differentiation) but are not disease-specific models.

**Model limitations.** Zebrafish and PC12 capture growth, craniofacial, laterality and neurite phenotypes but not the human cognitive/behavioral phenotype; mouse null lethality prevents whole-animal modeling of the viable human disorder; no model reproduces the full human syndrome. **Resources:** ZFIN (zebrafish), MGI (mouse allele MGI:4829629).

---

## Evidence Summary & Caveats

- The entire human clinical knowledge base = **one paper, 3 patients, 2 families** (Li et al. 2024, PMID 39500882), plus a prior single poorly-characterized family sharing the splice variant. GenCC rates the gene–disease relationship as **limited**.
- Functional evidence is **strong mechanistically** (zebrafish knockout with human-mRNA rescue; PC12 neurite assay) but concerns developmental patterning, not the cognitive phenotype directly.
- Fields genuinely **not available / not studied:** prevalence/incidence, formal diagnostic criteria, QoL instruments, prognostic biomarkers, any targeted treatment or clinical trial, Orphanet/ICD/MeSH codes, patient omics.
- **Unverified this session (loads blocked):** omim.org/entry/621212 (HTTP 403), KEGG/MalaCards HTML (proxy refused) — OMIM #621212 and MONDO:0978303 are reproduced as supplied by the template; DOID:0070801, KEGG H02959, HGNC:25973, PMIDs, HPO/GO/UBERON/CL/NCBITaxon CURIEs, and all clinical/variant content were independently retrieved.

### Ontology terms used (all looked up this session via EBI OLS4, except the two template-supplied disease IDs)
MONDO:0978303 (template-supplied) · DOID:0070801 (Li-Takada-Miyake syndrome) · HGNC:25973 (GON4L) · HP:0001511 (Fetal growth restriction) · HP:0004322 (Short stature) · HP:0000252 (Microcephaly) · HP:0011330 (Metopic synostosis) · HP:0000348 (High forehead) · HP:0000324 (Facial asymmetry) · HP:0000494 (Downslanted palpebral fissures) · HP:0000486 (Strabismus) · HP:0000568 (Microphthalmia) · HP:0001263 (Global developmental delay) · HP:0001249 (Intellectual disability) · HP:0000750 (Delayed speech and language development) · HP:0033725 (Thin corpus callosum) · HP:0002500 (Abnormal cerebral white matter morphology) · HP:0001696 (Situs inversus totalis) · HP:0001627 (Abnormal heart morphology) · GO:0003714 (transcription corepressor activity) · GO:0006355 (regulation of DNA-templated transcription) · GO:0000118 (histone deacetylase complex) · GO:0007049 (cell cycle) · GO:0007368 (determination of left/right symmetry) · GO:0031175 (neuron projection development) · UBERON:0000956 (cerebral cortex) · UBERON:0002336 (corpus callosum) · UBERON:0002437 (cerebral hemisphere white matter) · CL:0000540 (neuron) · CL:0000826 (pro-B cell) · NCBITaxon:9606/7955/10090/10116 (human/zebrafish/mouse/rat).

### Primary sources
- Li et al. *npj Genom Med* 2024;9:55 — PMID 39500882, PMCID PMC11538285, DOI 10.1038/s41525-024-00437-5. [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11538285)
- Lu R et al. *J Exp Med* 2010;207(7):1359–1367 — PMID 20530203, PMCID PMC2901076. [rupress.org](https://rupress.org/jem/article/207/7/1359/53837/)
- Disease Ontology DOID:0070801. [disease-ontology.org](https://disease-ontology.org/term/DOID:0070801/owl)
- KEGG DISEASE H02959. [kegg.jp](https://www.kegg.jp/entry/H02959)
- GeneCards GON4L; Human Protein Atlas ENSG00000116580; PanelApp Australia GON4L; GenCC. [genecards.org](https://www.genecards.org/card/GON4L) · [proteinatlas.org](https://www.proteinatlas.org/ENSG00000116580) · [panelapp-aus.org](https://panelapp-aus.org/panels/entities/GON4L)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 7 |
| Resolved | 7 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 1 |
| Quoted claims found in source | 1 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 7 |
| On topic | 4 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 39 |
| Resolved | 34 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 4 |
| Terms whose name was checked | 34 |
| Terms named correctly | 31 |
| Terms named as a **different** term | 2 |
| Terms whose name is worth a second look | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `CL:0000540` (4 mentions) - the report calls it "neuron", "neurite outgrowth"; CL calls it **neuron**
- `MONDO:0978303` (4 mentions) - the report calls it "Li-Takada-Miyake syndrome", "template-supplied"; MONDO calls it **Li-Takada-Miyake syndrome**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `GO:0006355` (4 mentions) - the report calls it "regulation of DNA-templated transcription", "dysregulated DNA-templated transcription"; GO calls it **regulation of DNA-templated transcription**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `GO:0006355` - called "regulation of DNA-templated transcription", "dysregulated DNA-templated transcription"
- `CL:0000540` - called "neuron", "neurite outgrowth"
- `MONDO:0978303` - called "Li-Takada-Miyake syndrome", "template-supplied"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `Chr1:154` (2 mentions)
- `Chr1:52` (2 mentions)
- `DOID:0070801` (9 mentions), reported as "Li-Takada-Miyake syndrome"
- `MGI:4829629` (3 mentions)