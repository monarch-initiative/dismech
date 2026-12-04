---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-03T22:49:55.056866'
end_time: '2026-12-03T22:54:20.009392'
duration_seconds: 264.95
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Hereditary Sensory Neuropathy Type 1F
  mondo_id: MONDO:0014286
  category: Mendelian
  causal_genes: ATL3
  omim_id: OMIM:615632
  synonyms: ATL3 hereditary sensory and autonomic neuropathy type 1; HSN1F; hereditary
    sensory and autonomic neuropathy type 1 caused by mutation in ATL3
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
  web_search_requests: 15
  num_turns: 22
  total_cost_usd: 0.953450505
  session_id: 3607a7ec-3bc8-41a3-a2ef-b1cfdb532564
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 31
  retrieval_calls: 29
  assistant_text_blocks: 2
citation_count: 11
reference_validation:
  total_references: 18
  verified: 18
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 18
  on_topic: 8
  validator_version: 0.8.0
term_validation:
  total_terms: 45
  verified: 44
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 23
  labels_matching: 15
  labels_mismatched: 3
  mislabelled_terms:
  - term_id: DOID:0070154
    reported_labels:
    - DOID
    ontology_label: hereditary sensory neuropathy type 1F
  - term_id: HP:0011012
    reported_labels:
    - no exact HPO; record as complication
    ontology_label: Abnormal circulating polysaccharide concentration
  - term_id: UBERON:0011088
    reported_labels:
    - sural nerve
    ontology_label: ligament of knee joint
  labels_variant: 5
  unresolvable_prefixes:
  - ORPHA
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Hereditary Sensory Neuropathy Type 1F
- **MONDO ID:** MONDO:0014286 (if available)
- **Causal gene(s):** ATL3
- **OMIM:** OMIM:615632
- **Synonyms:** ATL3 hereditary sensory and autonomic neuropathy type 1; HSN1F; hereditary sensory and autonomic neuropathy type 1 caused by mutation in ATL3
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Hereditary Sensory Neuropathy Type 1F** covering all of the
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

Status: I have the main ATL3 papers and their PMIDs. Next I'm pulling the abstracts from Europe PMC, because PubMed pages were blocked.

# Hereditary Sensory Neuropathy Type 1F (HSN1F; ATL3-related): Research Report

**Scope and caveats.** This report covers the disease with MONDO:0014286 and OMIM #615632. It is caused by heterozygous variants in **ATL3** (atlastin GTPase 3) on chromosome 11q13. It is not one of the other HSN1 subtypes, which have different genes (for example SPTLC1/2, RAB7A, DNMT1).

How the sources were gathered: automated access to the PubMed abstract pages was blocked. Bibliographic details for each PMID come from PubMed search listings. Content comes from search-result snippets, the original papers' highlights, and full-text reading of three open-access PMC articles. Abstract quotes are short excerpts taken from what was retrieved. Anything not retrieved is marked **Not found**.

---

## 1. Disease information

- **Overview.** HSN1F is an autosomal dominant sensory neuropathy that mainly affects the lower limbs. It is caused by heterozygous ATL3 variants on 11q13 (Disease Ontology DOID:0070154, https://disease-ontology.org/term/DOID:0070154; MedGen 816524). Sensory loss appears in the 2nd–3rd decade. It can lead to painless foot ulcers that heal poorly, osteomyelitis and amputation. OMIM's summary, relayed by DO, notes no autonomic involvement, spasticity or cognitive impairment. Later cases do describe mild autonomic signs (see §3).
- **The founding paper**, Kornak et al., *Brain* 2014;137:683–92 (PMID 24459106), describes "a family with sensory neuropathy with loss of pain perception and destruction of the pedal skeleton." It reports "a missense mutation in a highly conserved amino acid residue of atlastin GTPase 3 (ATL3)."
- **Identifiers**

| Resource | ID |
|---|---|
| OMIM | #615632 (gene *ATL3*: Not found) |
| MONDO | MONDO:0014286 (NORD's MONDO page: https://rarediseases.org/mondo-disease/neuropathy-hereditary-sensory-type-1f/) |
| DOID | DOID:0070154 |
| MedGen | 816524 |
| LOVD | disease #04037 (https://databases.lovd.nl/shared/diseases/04037) |
| Orphanet | No ATL3-specific code was found. The parent entry, ORPHA:36386 "Hereditary sensory and autonomic neuropathy type 1", is autosomal dominant per Orphanet (https://rarediseases.info.nih.gov/diseases/6635) |
| ICD-10 | G60.8 is the usual code for hereditary sensory neuropathies; not verified for this entity |
| ICD-11 / MeSH | MeSH covers it under "Hereditary Sensory and Autonomic Neuropathies"; no specific ICD-11 or MeSH entry was retrieved |

- **Synonyms:** HSN1F; HSN-1F; neuropathy, hereditary sensory, type IF; ATL3 hereditary sensory and autonomic neuropathy type 1; HSAN I (ATL3).
- **Type of evidence:** aggregated disease-level resources (OMIM, DO, PanelApp) plus case reports and family studies. There are no EHR or registry datasets.

## 2. Etiology

- **Cause:** monogenic. Heterozygous germline ATL3 variants act through a proposed **dominant-negative** mechanism (Kornak 2014, PMID 24459106: the mutant "disrupts the structure of the tubular endoplasmic reticulum, suggesting that the mutation exerts a dominant-negative effect").
- **Genetic risk factors (causal variants):**
  - p.Tyr192Cys (c.575A>G)
  - p.Pro338Arg (c.1013C>G)
  - p.Arg6Ter (c.16C>T)
  - a deletion of exons 11–12
  - Details are in §4.
- **Modifier genes:** none reported (**Not found**).
- **Environmental risk factors:** none causal. Mechanical trauma and infection of insensate feet drive ulcers, osteomyelitis and amputation. This is clinical inference shared with other HSN1 forms, not a study specific to ATL3.
- **Protective factors / gene–environment interactions:** none reported (**Not found**). CTD and GWAS Catalog have no ATL3–HSN entries that I retrieved.

## 3. Phenotypes

The cohort is very small. Mohammadi et al. 2023 (PMID 36856139) reviewed **11 previously reported HSN1F patients** and noted "substantial variability." Frequencies below are therefore qualitative.

| Phenotype | Suggested HPO | Evidence / characteristics |
|---|---|---|
| Distal sensory loss, lower limbs (pain/temperature > vibration) | HP:0003474 Sensory impairment; HP:0010831 Impaired proprioception (when present); HP:0007328 Impaired pain sensation | Seen in all reported patients. Onset typically ages 10–16 in the Brazilian family. Proband: pinprick and temperature reduced, vibration reduced distally (Cintra 2021, PMID 34090020) |
| Loss of pain perception / insensitivity | HP:0007021 Pain insensitivity | Kornak 2014: "loss of pain perception" |
| Recurrent painless foot ulcers | HP:0200042 Skin ulcer; HP:0033696 Foot ulcer (term ID not verified) | Very frequent: German, Spanish, Bosnian, Chinese and Brazilian families (Pyromali 2023, PMID 37371660) |
| Osteomyelitis | HP:0002754 Osteomyelitis | Reported in several families (Pyromali 2023 review) |
| Destruction of toe / foot bones (acro-osteolysis); neuropathic (Charcot) joints | HP:0003865 Acroosteolysis of distal phalanges (feet); HP:0001387 Joint stiffness (better: neuropathic arthropathy, HP:0100776) | Kornak 2014: "destruction of the pedal skeleton." Brazilian proband developed neuropathic joints |
| Amputation | HP:0011012 (no exact HPO; record as complication) | The Brazilian father lost both legs; possible thumb amputation in the brother (Cintra 2021) |
| Neuropathic pain | HP:0012532 Chronic pain / neuropathic pain | Brazilian family (Cintra 2021) |
| Hyporeflexia / areflexia of legs | HP:0002600 Hyporeflexia of lower limbs | "Sometimes absent reflexes" (Pyromali 2023). Deletion carrier had areflexia |
| Distal muscle weakness | HP:0009053 Distal lower limb muscle weakness | Mostly absent. Seen late in the course (Brazilian father) and in the Iranian p.Arg6* families (PMID 36856139) |
| Mild autonomic signs (erectile dysfunction, urinary retention, hyperhidrosis) | HP:0100639 Erectile dysfunction; HP:0000016 Urinary retention; HP:0000975 Hyperhidrosis | Occasional (Cintra 2021; Pyromali 2023) |
| Pes cavus | HP:0001761 Pes cavus | Deletion carrier (Pyromali 2023) |
| Atypical: hearing impairment; inability to sit or walk | HP:0000365 Hearing impairment | Single Iranian patient, described as "unusual features" (PMID 36856139) |

- **Upper limbs:** usually spared (Pyromali 2023). The Brazilian daughter had sensory loss in her hands.
- **Quality of life:** no EQ-5D, SF-36 or other quality-of-life study exists (**Not found**). The functional burden comes from ulcers, osteomyelitis, amputation and wheelchair dependence; the Brazilian father used a wheelchair.

## 4. Genetic and molecular information

- **Gene:** *ATL3*, atlastin GTPase 3, on 11q13. Reference transcript NM_015459.5 (Mohammadi 2023). HGNC, NCBI Gene and UniProt IDs were not retrieved (**Not verified**).
- **Protein:** an ER-shaping dynamin-like GTPase that mediates homotypic fusion of ER tubules. It is "more broadly expressed than ATL1," including in **dorsal root ganglion (DRG) neurons** and peripheral tissues (Pyromali 2023).

| Variant | Type | Families / origin | Classification | Key reference |
|---|---|---|---|---|
| c.575A>G p.Tyr192Cys (rs587777108 per PanelApp) | Missense, highly conserved residue | German 4-generation family; Spanish family (found by screening 115 HSAN patients), with a shared haplotype suggesting a **founder effect**; Brazilian family with 4 affected | Pathogenic in ClinVar (per Cintra 2021) | Kornak 2014, PMID 24459106; Cintra 2021, PMID 34090020 |
| c.1013C>G p.Pro338Arg | Missense | Bosnian family (Fischer 2014, PMID 24736309); Chinese family | Reported pathogenic; ClinVar status not retrieved | Fischer 2014, PMID 24736309; Xu 2019, PMID 30680846 ("previously reported c.C1013G (p.Pro338Arg)…first report…in Chinese patients") |
| c.16C>T p.Arg6Ter | Nonsense | Two Iranian families | Novel; classification not retrieved | Mohammadi 2023, PMID 36856139 |
| ~3.24 kb deletion of exons 11–12, c.(1036-861_1539+329del), p.(Ala346_Gln513del) | In-frame structural deletion with Alu-mediated breakpoints (likely non-allelic homologous recombination) | French patient with onset around age 66 | Candidate cause, likely VUS-level; absent from gnomAD-SV | Pyromali 2023, PMID 37371660 |

The Fischer 2014 letter has no abstract and its text was not retrieved. The attribution of p.Pro338Arg to it and to the Bosnian family comes from later papers that cite it (Pyromali 2023; Cintra 2021).

- **Population frequency:** p.Tyr192Cys is absent from gnomAD (Cintra 2021). gnomAD constraint (pLI/LOEUF) for ATL3 was not retrieved.
- **Origin:** all variants are germline and heterozygous. No somatic involvement.
- **Functional consequence:**
  - The missense variants are thought to act dominant-negatively, or as aberrant gain of function through excessive membrane tethering (§6).
  - The p.Arg6* nonsense variant and the in-frame deletion raise the possibility of haploinsufficiency or a different mechanism. No study has addressed this; **unresolved**.
- **Modifiers, epigenetics, chromosomal abnormalities:** none reported (**Not found**). The exon 11–12 deletion is the only structural variant described.
- **Gene curation:** Genomics England PanelApp rates ATL3 **green** on hereditary neuropathy and pain-syndrome panels. Australian PanelApp lists it as monoallelic autosomal (https://panelapp.genomicsengland.co.uk/panels/846/gene/ATL3).

## 5. Environmental information

There are no known environmental, lifestyle or infectious causes. Infection matters only as a secondary complication (ulcer → osteomyelitis); no specific organisms are reported. **Not applicable / Not found.**

## 6. Mechanism and pathophysiology

**Causal chain** (from cell-line, primary-neuron and patient-fibroblast studies; the link to patients' clinical features is inferred):

1. A heterozygous ATL3 missense variant (Y192C in the GTPase domain, P338R) produces mutant atlastin-3. The mutant **keeps its dimerization-dependent GTPase activity but cannot form the stable crossover dimer needed for membrane fusion** (Krols 2018, *Cell Rep* 23:2026, PMID 29768202; in vitro and HeLa cells).
2. This leads to **excessive ER membrane tethering**. The mutant proteins cause "excessive liposome tethering" in vitro and bundles of laterally attached ER tubules in cells (PMID 29768202). In the earliest study, mutant ATL3 "fails to localize to branch points" and disrupts the tubular ER (Kornak 2014, PMID 24459106). Because the mutant interferes with wild-type protein, the effect is dominant-negative.
3. The disordered ER network leads to several downstream defects (branch point):
   - **3a. ER–mitochondria contacts:** contact sites increase (nearly doubled with Y192C in HeLa cells, and also increased in patient fibroblasts). Phosphatidylserine and phosphatidylethanolamine transfer rise, mitochondrial Ca²⁺ uptake rises, and **mitochondrial motility falls**. The result is a **strong reduction of axonal mitochondria** in neurons, which appear retained in the soma (Krols 2019, *Hum Mol Genet* 28:615, PMID 30339187; HeLa, patient fibroblasts, mouse cortical neurons).
   - **3b. Secretory pathway:** Y192C reduces ER exit sites, delays ER-to-Golgi export, fragments the Golgi and deforms the nucleus. Patient fibroblasts have a less complex tubular ER and fewer autophagosomes (Behrendt 2019, *Cell Mol Life Sci*, PMID 30666337).
   - **3c. Defective ER-phagy:** ATL3 is a **tubular ER-phagy receptor** that binds GABARAP (not LC3) through two GABARAP-interaction motifs. Y192C and P338R disrupt GABARAP binding and impair ER-phagy (Chen 2019, *Curr Biol*, PMID 30773365; reviewed in *Autophagy* 2019, PMID 31032711).
   - **3d. Axonal exclusion:** Y192C and P338R are **kept out of distal axons by a selective barrier at the axon initial segment**. This reduces axonal autophagy, and ER deformation in the soma reduces axonal lysosomes. Actin depolymerization partly restores axonal entry (Behrendt 2021, *Neurobiol Dis* 155:105400, PMID 34019998; cultured neurons).
4. Together these lead to impaired axon growth and maintenance. Y192C neurons show axon-growth deficits (PMID 30666337), and the length-dependent degeneration of axons, longest first, is **inferred**.
5. Degeneration of distal sensory axons, mainly nociceptive and thermoceptive small fibers with some large-fiber loss, leads to distal sensory loss in a stocking distribution. The sural biopsy shows severe loss of myelinated fibers (Pyromali 2023). Nerve conduction ranges from normal (small-fiber pattern) to reduced sural sensory action potential amplitudes.
6. Loss of protective pain sensation leads to unnoticed trauma, then ulcers, osteomyelitis, toe and foot bone destruction (neuropathic arthropathy), and amputation. This is clinical; the inference is standard for HSN1.

Negative finding: ER stress does not appear to be the driver. BiP was not increased with mutant ATL3 (Xu 2019, PMID 30680846).

- **Pathways and GO terms (suggested):**
  - endoplasmic reticulum membrane fusion (GO:0016320)
  - endoplasmic reticulum tubular network organization (GO:0071786)
  - reticulophagy / ER-phagy (GO:0061709)
  - mitochondrion–ER membrane contact site (GO:0044233, CC)
  - axonal transport of mitochondrion (GO:0019896)
  - autophagosome assembly (GO:0000045)
  - ER to Golgi vesicle-mediated transport (GO:0006888)
  - GTPase activity (GO:0003924)
  - axonogenesis (GO:0007409)
- **Cell types (CL):**
  - sensory neuron (CL:0000101)
  - primary sensory neuron of dorsal root ganglion (CL:1001451)
  - nociceptor (CL:0008033 or equivalent; ID not verified)
  - Schwann cells: secondary demyelination–remyelination, inferred from the biopsy
- **Immune involvement, metabolomics, transcriptomics, single-cell, spatial and CRISPR screens:** none (**Not found**). The lipid finding is limited to increased PS and PE transfer at contact sites (PMID 30339187).

## 7. Anatomical structures affected

- **Primary:** peripheral nervous system, specifically sensory axons of the lower limbs:
  - peripheral nerve (UBERON:0001021)
  - sural nerve (UBERON:0011088)
  - dorsal root ganglion (UBERON:0000044)
- **Secondary:**
  - skin of foot (UBERON:0001513), from ulcers
  - bones of foot and toes (pedal digit bones; UBERON:0001466 pedal digit), from osteolysis and osteomyelitis
  - joints, from neuropathic arthropathy
  - occasionally genitourinary autonomic function
- **Subcellular (GO CC):**
  - ER tubular network (GO:0071782)
  - ER membrane (GO:0005789)
  - ER–mitochondria contact site (GO:0044233)
  - axon (GO:0030424)
  - axon initial segment (GO:0043194)
  - Golgi apparatus (GO:0005794)
  - autophagosome (GO:0005776)
- **Laterality:** bilateral and symmetric, distal, lower > upper limbs.

## 8. Temporal development

- **Onset:** insidious and chronic.
  - Usually 2nd–3rd decade (DO/OMIM).
  - Ages 10 and 16 in the Brazilian family (Cintra 2021).
  - Late onset, about age 66, in the deletion carrier (Pyromali 2023).
- **Course:** slowly progressive and lifelong. Complications such as ulcers, osteomyelitis, amputation and late weakness accumulate over decades; the Brazilian father was wheelchair-bound by age 69.
- **Stages:** no formal staging. There is no spontaneous remission.
- **Critical window:** the main opportunity is early diagnosis and foot protection before the first ulcer (clinical inference).

## 9. Inheritance and population

- **Inheritance:** autosomal dominant.
- **Penetrance:** complete segregation in the Kornak families (per abstract summary). Age-dependent penetrance is plausible given the onset range.
- **Expressivity:** variable, ranging from small-fiber-only disease with normal nerve conduction to amputations (Cintra 2021; Mohammadi 2023).
- **Anticipation:** not reported. Germline mosaicism and consanguinity have not been reported.
- **Prevalence:** unknown and extremely rare. About 11 patients were reported by 2023 (Mohammadi 2023). Families are known from Germany, Spain, Bosnia, China, Brazil, Iran and France.
- **Founder effect:** shared p.Tyr192Cys haplotype in the German and Spanish families (PanelApp curation).
- **Sex ratio:** no apparent bias. Carrier frequency is not applicable.
- In a large international CIP/HSAN cohort (Lischka 2023, *Brain*, PMID 37769650), ATL3 is grouped with "rarely recognized entities." Exact ATL3 counts were not retrieved.

## 10. Diagnostics

- **Clinical:** distal sensory examination with pinprick, temperature and vibration; foot inspection; X-ray or MRI of the feet for osteolysis and osteomyelitis. No specific imaging protocol is published.
- **Electrophysiology:**
  - May be **normal** in small-fiber-predominant cases (Cintra 2021).
  - Otherwise shows an axonal sensory neuropathy: reduced sensory amplitudes, slightly reduced sensory velocities (Bosnian and Chinese families), no motor involvement in the German family (Pyromali 2023).
  - The deletion carrier had low sural amplitude and low fibular and tibial motor amplitudes, with normal velocities.
  - When nerve conduction is normal, small-fiber tests (skin biopsy for intraepidermal nerve fiber density, quantitative sensory testing) are reasonable to add. This is inference; no ATL3-specific data exist.
- **Biopsy:** sural biopsy shows severe loss of myelinated fibers (large and small), thin myelin suggesting demyelination–remyelination, and dilated, non-interconnected ER (Pyromali 2023).
- **Biomarkers:** none.
- **Genetic testing:**
  - Hereditary neuropathy / HSAN NGS gene panels that include ATL3 (PanelApp green).
  - Exome or genome sequencing; whole-genome sequencing was used in the Brazilian cohort.
  - **Copy-number analysis** of panel data (e.g., CovCopCan) or of genome data, since an exonic deletion has been found.
  - Targeted single-variant testing for cascade screening.
  - Microarray, karyotype, FISH, mtDNA and repeat-expansion testing are not indicated.
- **Differential diagnosis:**
  - other HSAN1 genes: SPTLC1/SPTLC2 (both have elevated plasma 1-deoxysphingolipids, which ATL3 cases are not reported to have), RAB7A (CMT2B, more motor), DNMT1 (with hearing loss and dementia)
  - HSAN1E
  - ATL1 (HSN1D / SPG3A)
  - SCN9A/SCN11A congenital insensitivity to pain
  - recessive HSAN2–5
  - diabetic or leprous neuropathy, amyloidosis
- **Screening:** no newborn or population screening. Cascade testing of relatives is appropriate.

## 11. Outcome and prognosis

- **Survival:** no data. Life expectancy is presumably normal (inferred; no studies).
- **Morbidity:** chronic ulcers, osteomyelitis, bone destruction, amputations and wheelchair use (Cintra 2021; Kornak 2014).
- **Recovery:** the neuropathy does not recover.
- **Prognostic factors and quality-of-life data:** none published (**Not found**).

## 12. Treatment

There is no disease-modifying therapy, and there are no ATL3-specific clinical trials. No NCT entries were found. Management is supportive and follows HSAN care principles; there is no guideline specific to ATL3. Suggested NCIT intervention terms:

- **Foot care and offloading:** protective footwear, orthoses, daily inspection — Wound Care, Orthotic Device
- **Ulcer and osteomyelitis treatment:** antibiotics, debridement — Antibiotic Therapy, Debridement
- **Surgery:** amputation or reconstruction when needed — Amputation
- **Neuropathic pain management:** gabapentinoids, SNRIs, TCAs, extrapolated from general neuropathic pain care — Pain Management
- **Rehabilitation:** physical and occupational therapy, gait aids — Physical Therapy
- **Gene, RNA or cell therapy:** none. Proposed mechanistic targets are preclinical: actin depolymerization partly restored axonal entry of Y192C in vitro (PMID 34019998), and an allele-specific approach would fit a dominant-negative mechanism (speculative).
- **Pharmacogenomics:** not applicable.

## 13. Prevention

- **Primary:** genetic counselling (50% risk to offspring). Prenatal or preimplantation testing is possible once the familial variant is known.
- **Secondary:** cascade testing of relatives, and early sensory and foot examination in carriers.
- **Tertiary (the most important level):** foot protection, patient education, prompt treatment of wounds, and monitoring for osteomyelitis and Charcot joints to prevent amputation.
- **Vaccination and public health:** not applicable.

## 14. Other species

No naturally occurring ATL3 disease in animals was found (OMIA search not retrieved; **Not found**). Fish and flies have one atlastin isoform, while mammals have three (ATL1–3) (Behrendt 2019, PMC6420906). Orthologue Gene IDs were not retrieved. Not zoonotic.

## 15. Model organisms

- **In vivo:** no ATL3 knock-in or HSN1F animal model was found.
- **Cellular models:**
  - HeLa and COS-1 cells overexpressing ATL3-GFP (WT, Y192C, P338R) (PMID 29768202, 30339187)
  - **patient-derived skin fibroblasts** carrying Y192C (PMID 30339187, 30666337)
  - **primary mouse cortical neurons** (E15.5) expressing mutant ATL3 (PMID 30666337, 30339187, 34019998)
  - mammalian ATL knockout cell lines (Exp Cell Res 2016, PMID 27669642)
- **What the models reproduce:** ER tethering and collapse, contact-site and mitochondrial-distribution defects, ER-phagy and autophagy defects, and axon-growth defects.
- **Limitations:** overexpression systems, non-sensory (cortical) neurons, and no organism-level sensory or ulcer phenotype.
- **Gap:** iPSC-derived sensory neurons or a knock-in mouse would be the natural next models; none were found in the retrieved literature.

---

## Key references (PMIDs from PubMed listings)

- 24459106: Kornak U et al. *Brain* 2014. Y192C; dominant-negative ER disruption
- 24736309: Fischer D et al. *Brain* 2014 (letter). Novel missense; P338R per later citing papers
- 29768202: Krols M et al. *Cell Rep* 2018. Aberrant ER tethering
- 30339187: Krols M et al. *Hum Mol Genet* 2019. ER–mitochondria contacts, axonal mitochondria
- 30666337: Behrendt L et al. *Cell Mol Life Sci* 2019. Multiple ER pathways; axon growth
- 30680846: Xu H et al. *J Peripher Nerv Syst* 2019. Chinese family, P338R
- 30773365: Chen Q et al. *Curr Biol* 2019. ATL3 as ER-phagy receptor
- 31032711: *Autophagy* 2019. Commentary on ATL3 as ER-phagy receptor
- 34019998: Behrendt L et al. *Neurobiol Dis* 2021. Axon initial segment barrier; axonal autophagy
- 34090020: Cintra VP et al. *J Neurol Sci* 2021. Brazilian family, Y192C
- 36856139: Mohammadi S et al. *Ann Hum Genet* 2023. p.Arg6*, Iranian families
- 37371660: Pyromali I et al. *Biomedicines* 2023. Exon 11–12 deletion
- 37769650: Lischka A et al. *Brain* 2023. CIP/HSAN genetic landscape
- 27669642: *Exp Cell Res* 2016. Atlastin knockout cells

**Database pages used:** [Disease Ontology DOID:0070154](https://disease-ontology.org/term/DOID:0070154), [MedGen 816524](https://www.ncbi.nlm.nih.gov/medgen/816524), [PanelApp ATL3](https://panelapp.genomicsengland.co.uk/panels/846/gene/ATL3), [NORD/MONDO](https://rarediseases.org/mondo-disease/neuropathy-hereditary-sensory-type-1f/), [LOVD](https://databases.lovd.nl/shared/diseases/04037), [GARD HSAN1](https://rarediseases.info.nih.gov/diseases/6635/hereditary-sensory-and-autonomic-neuropathy-type-1).

**Open-access full texts read:** [PMC8325641](https://pmc.ncbi.nlm.nih.gov/articles/PMC8325641/), [PMC10295399](https://pmc.ncbi.nlm.nih.gov/articles/PMC10295399/), [PMC6360276](https://pmc.ncbi.nlm.nih.gov/articles/PMC6360276/), [PMC6420906](https://pmc.ncbi.nlm.nih.gov/articles/PMC6420906).

**Ontology IDs:** the HPO, GO, CL and UBERON IDs above are suggestions from memory and were not checked against the ontologies in this session. Check them before loading into the knowledge base.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 18 |
| Resolved | 18 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 18 |
| On topic | 8 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 45 |
| Resolved | 44 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Terms whose name was checked | 23 |
| Terms named correctly | 15 |
| Terms named as a **different** term | 3 |
| Terms whose name is worth a second look | 5 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `DOID:0070154` (6 mentions) - the report calls it "DOID"; DOID calls it **hereditary sensory neuropathy type 1F**
- `HP:0011012` (1 mention) - the report calls it "no exact HPO; record as complication"; HP calls it **Abnormal circulating polysaccharide concentration**
- `UBERON:0011088` (1 mention) - the report calls it "sural nerve"; UBERON calls it **ligament of knee joint**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `GO:0061709` (1 mention) - the report calls it "reticulophagy / ER-phagy"; GO calls it **reticulophagy**
- `GO:0044233` (2 mentions) - the report calls it "ER–mitochondria contact site"; GO calls it **mitochondria-associated endoplasmic reticulum membrane contact site**, and lists "ER-mitochondrion membrane contact site" among its other names
- `GO:0006888` (1 mention) - the report calls it "ER to Golgi vesicle-mediated transport"; GO calls it **endoplasmic reticulum to Golgi vesicle-mediated transport**, and lists "ER to Golgi vesicle-mediated transport" among its other names
- `CL:1001451` (1 mention) - the report calls it "primary sensory neuron of dorsal root ganglion"; CL calls it **sensory neuron of dorsal root ganglion**
- `GO:0005789` (1 mention) - the report calls it "ER membrane"; GO calls it **endoplasmic reticulum membrane**, and lists "ER membrane" among its other names

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `ORPHA`.