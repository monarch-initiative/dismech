---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-04T19:51:35.863778'
end_time: '2026-12-04T19:55:33.140576'
duration_seconds: 237.28
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: CAMSAP1-related Neuronal Migration Disorder
  mondo_id: MONDO:0957217
  category: Mendelian
  causal_genes: CAMSAP1
  omim_id: OMIM:620316
  synonyms: CDCBM12; complex cortical dysplasia with other brain malformations 12;
    CAMSAP1-related lissencephaly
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
  web_search_requests: 9
  num_turns: 13
  total_cost_usd: 0.77787692
  session_id: 206a8e3d-f5a8-479b-ae41-0413b660ff99
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 13
  retrieval_calls: 11
  assistant_text_blocks: 2
citation_count: 20
reference_validation:
  total_references: 8
  verified: 8
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 7
  quotes_valid: 7
  relevance_assessed: 8
  on_topic: 2
  off_topic: 1
  off_topic_references:
  - PMC:PMC3008421
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 3
  verified: 2
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 2
  labels_matching: 0
  labels_mismatched: 2
  mislabelled_terms:
  - term_id: MONDO:0957217
    reported_labels:
    - MONDO
    ontology_label: cortical dysplasia, complex, with other brain malformations 12
  - term_id: DOID:0061141
    reported_labels:
    - Disease Ontology
    ontology_label: complex cortical dysplasia with other brain malformations 12
  unresolvable_prefixes:
  - OMIM
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** CAMSAP1-related Neuronal Migration Disorder
- **MONDO ID:** MONDO:0957217 (if available)
- **Causal gene(s):** CAMSAP1
- **OMIM:** OMIM:620316
- **Synonyms:** CDCBM12; complex cortical dysplasia with other brain malformations 12; CAMSAP1-related lissencephaly
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **CAMSAP1-related Neuronal Migration Disorder** covering all of the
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

I've gathered the main 2022 paper. Next I'm checking the mouse, structural and functional work on CAMSAP1, then I'll write the report.

# CAMSAP1-related Neuronal Migration Disorder (CDCBM12; MONDO:0957217; OMIM #620316): research report

**How this report was made:** This is the disease linked to MONDO:0957217 and OMIM #620316. It is caused by biallelic loss-of-function variants in **CAMSAP1** (calmodulin-regulated spectrin-associated protein 1, chromosome 9q34.3). It is not caused by the tubulin genes behind other numbered CDCBM entries, such as TUBB2B, TUBB3 or TUBG1.

**Limits of the evidence:**
- **One clinical paper.** As of this search, all published human data come from a single paper: Khalaf-Nazzal et al., *Am J Hum Genet* 2022, PMID 36283405, which reports 7 patients from 5 families. A search for 2023–2025 case reports found no further CAMSAP1 patients.
- **Partial full text.** Only about 40% of that article's full text could be read word-for-word. Points taken from the unreadable part are marked "unverified".
- **Short quotes.** Direct quotes are limited to short abstract or text fragments.
- **No ontology IDs.** Ontology IDs for HPO, GO, CL, UBERON and NCIT could not be looked up in this session (direct database access was not available). Terms are therefore given as **labels only** and should be mapped to IDs before entry.

---

## 1. Disease information

**Overview.** CDCBM12 is an autosomal recessive neuronal migration disorder. Its main features are:
- classic lissencephaly or pachygyria, worse at the back of the brain than the front;
- a severely underdeveloped or absent corpus callosum;
- malformed basal ganglia, hippocampus and midbrain, and a small, malformed cerebellum;
- primary microcephaly, severe to profound developmental delay, cortical visual impairment, early-onset seizures that do not respond to treatment, and a recognizable facial appearance.

The defining paper states that "bi-allelic CAMSAP1 loss-of-function variants cause a clinically recognizable, syndromic neuronal migration disorder" ([PMID 36283405; PMC9674946](https://pmc.ncbi.nlm.nih.gov/articles/PMC9674946/)). Before this report, "no human monogenic disorder has been associated with any of the CAMSAP genes" (same source).

**Identifiers**

| Resource | ID | Source |
|---|---|---|
| MONDO | MONDO:0957217 | [MedGen/Monarch](https://https.ncbi.nlm.nih.gov/medgen/1841043) |
| OMIM (phenotype) | #620316 | [MGI disease page](https://www.informatics.jax.org/disease/OMIM:620316) |
| OMIM (gene) | *613774 | [PanelApp Australia](https://panelapp-aus.org/panels/15/gene/CAMSAP1/) |
| Disease Ontology | DOID:0061141 | [Disease Ontology](https://disease-ontology.org/term/DOID:0061141) |
| MedGen | C5830407 | [MedGen mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/src/commit/16b4b23030b9c25e5a647a69ebd82dc9aecccaad/www.ncbi.nlm.nih.gov/medgen/C5830407/index.html) |
| Orphanet | No specific entry found. It probably falls under a broader lissencephaly grouping (not verified). | — |
| ICD-10 / ICD-11 / MeSH | No disease-specific codes. The broader category is lissencephaly (ICD-10 Q04.3, "other reduction deformities of brain"); this mapping comes from background knowledge and was not retrieved. | — |

**Synonyms:** CDCBM12; cortical dysplasia, complex, with other brain malformations 12; CAMSAP1-related lissencephaly; CAMSAP1-related neuronal migration disorder.

**Type of data:** All knowledge comes from detailed descriptions of individual patients in one multi-centre case series (exome sequencing plus retrospective review of records and MRI), gathered through international collaboration (GeneMatcher-type matching is likely but not confirmed). There are no registry or EHR-scale data.

## 2. Etiology

- **Cause:** Germline biallelic (homozygous or compound heterozygous) loss-of-function variants in CAMSAP1. Disease Ontology describes it as caused by "homozygous or compound heterozygous mutations in the CAMSAP1 gene on chromosome 9q34" ([DOID:0061141](https://disease-ontology.org/term/DOID:0061141)).
- **Genetic risk factors:**
  - Parents who both carry a heterozygous null allele.
  - Consanguinity: one family was an "extended Palestinian kinship" with a shared homozygous region of about 8 Mb. Another family was Turkish and homozygous for its variant (PMID 36283405).
  - One frameshift (c.2717_2738del) was found in two unrelated families, one Palestinian and one North American. This raises the possibility of a recurrent or older allele, though no founder analysis was reported.
- **Environmental risk factors:** None are known. The disorder is purely genetic.
- **Protective factors and gene–environment interactions:** None reported. There are no data on modifier genes.

## 3. Phenotypes

Frequencies below come from Table 1 of PMID 36283405 (n = 7). Onset is congenital or in infancy for all features. Severity is severe to profound. The course appears static rather than degenerative: these are developmental malformations.

| Phenotype (suggested HPO label) | Frequency | Onset / notes |
|---|---|---|
| Global developmental delay (profound or severe) | 7/7 (profound in 3, severe in 4) | Infancy. Absent speech is listed in MedGen/DO. |
| Lissencephaly / pachygyria, posterior-predominant gradient | 7/7 | Congenital, seen on MRI |
| Agenesis or severe hypoplasia of the corpus callosum | 7/7 | Congenital |
| Abnormal (dysplastic) basal ganglia | 7/7 | Congenital |
| Cerebellar hypoplasia | 7/7 (mild in 3) | Congenital |
| Enlarged posterior fossa | 2/7 | — |
| Enlarged third ventricle; midline interhemispheric cyst | 4/4 in the Figure 2 subset; cyst in 1 | — |
| Microcephaly (primary) | 5/7 had birth OFC recorded as "microcephaly". Families 4 and 5 had birth OFC −2.5 and −2.2 SD. Later OFC was −4.8 to −7.1 SD in 5 measured, but −0.2 SD in Family 4 at 6.4 y. | Congenital, getting worse over time |
| Seizures (refractory, infantile onset) | 6/7 in the table. The text says all three Family 1 patients had seizures, which conflicts with the table. | Onset 1–5 months. EEG: hypsarrhythmia or modified hypsarrhythmia (2), burst suppression (1), multifocal discharges (1). Infantile spasms and tonic seizures in Family 2. |
| Infantile spasms | At least 1/7, plus hypsarrhythmia in 2 | — |
| Cortical visual impairment | 6/6 assessed | Infancy |
| Feeding difficulties | 7/7. Gastrostomy in 2/7. | Infancy |
| Axial (central) hypotonia | 7/7 | Infancy |
| Increased muscle tone in the limbs (appendicular hypertonia) / spasticity | 5/7 had increased limb tone; hyperreflexia in most | — |
| Wide nasal bridge | 7/7 | Facial feature |
| Prominent Cupid's bow | 6/7 | — |
| Large, prominent ears | 6/7 | — |
| Prominent metopic ridge | 5/7 | — |
| High, narrow palate | 4/7 (2 unknown) | — |
| Clinodactyly | 2/7 | — |
| Cryptorchidism | 2/5 males | — |
| Scoliosis, femoral hernia, hyperopia/astigmatism | 1/7 each | — |

**Quality of life:** No QoL instrument data have been published. In practice there is complete dependence for daily activities: no speech, severe visual impairment, seizures that resist treatment, and feeding by tube in some patients (inferred from the phenotype).

## 4. Genetic and molecular information

- **Gene:** CAMSAP1 on 9q34.3 ([LOVD](https://databases.lovd.nl/shared/download/all/gene/CAMSAP1); [NCBI GTR gene 157922](https://ncbi.nlm.nih.gov/gtr/genes/157922)). It is one of three CAMSAP paralogs (CAMSAP1, CAMSAP2, CAMSAP3), which are "essential for the formation and maintenance of the minus end of non-centrosomal microtubules" (PMID 36283405).
- **Protein domains:** an N-terminal calponin-homology (CH) domain, coiled-coil regions, and a C-terminal **CKK domain** that recognizes microtubule minus ends ([Atherton 2017, PMID 28991265](https://pubmed.ncbi.nlm.nih.gov/28991265/)). HGNC and UniProt IDs were not retrieved.

**Reported pathogenic variants** (all germline, all predicted null; transcript NM_015447.4; PMID 36283405):

| Variant (cDNA; protein) | Type | Zygosity / family |
|---|---|---|
| c.2717_2738del; p.Gln906Leufs\*7 | Frameshift | Homozygous in Family 1 (3 patients). Compound heterozygous in Family 3. |
| c.1707dupT; p.Thr570Tyrfs\*17 | Frameshift | Compound heterozygous in Family 2, in trans with c.3130C>T |
| c.3130C>T; p.Gln1044\* | Nonsense | Family 2 |
| c.2638C>T; p.Gln880\* | Nonsense | Family 3 |
| c.1831A>T; p.Lys611\* | Nonsense | Homozygous in Family 4 |
| c.4193C>G; p.Ser1398\* | Nonsense | Homozygous in Family 5 |

- **Predicted effect:** loss of function through nonsense-mediated decay. The Family 1 variant is "predicted to cause a frameshift and premature termination, most likely resulting in nonsense-mediated decay" (PMID 36283405). No missense variants are established as pathogenic.
- **Population frequency and constraint:**
  - The study excluded candidate variants with frequency above 0.1% or more than one homozygote in gnomAD. Per-variant frequencies were not readable.
  - gnomAD loss-of-function constraint: 8 observed vs about 60.4 expected predicted-LoF variants, o/e = 0.132 ([GeneBe](https://genebe.net/gene/hg38/CAMSAP1)). This shows strong depletion of LoF variants.
  - Heterozygous carriers are nonetheless unaffected, consistent with recessive inheritance.
- **ACMG/ClinVar:** ClinVar lists about 240 CAMSAP1 variants, mostly missense variants of uncertain significance from "inborn genetic diseases" submissions, for example [p.Arg1097Trp](https://https.ncbi.nlm.nih.gov/clinvar/RCV002864464.2/) and [variation 2464999](https://ncbi.nlm.nih.gov/clinvar/variation/2464999). ACMG classifications for the published variants were not verified.
- **Gene–disease validity:** CAMSAP1 is on the PanelApp Australia Lissencephaly and Band Heterotopia panel ([link](https://panelapp-aus.org/panels/15/gene/CAMSAP1/)). Monarch rates the gene–disease evidence as "strong". A formal ClinGen curation was not found.
- **Modifier genes, epigenetics, chromosomal abnormalities:** None reported. Deletions at 9q34.3 that include CAMSAP1 could in principle unmask a recessive allele, but no such case was found.

## 5. Environmental information

Not applicable. No environmental, lifestyle or infectious factors are involved.

## 6. Mechanism and pathophysiology

**Causal chain**

1. Biallelic truncating CAMSAP1 variants **lead to** premature stop codons. This is predicted to cause nonsense-mediated decay and **result in** loss of CAMSAP1 protein (inferred, not shown at the protein level in patients; PMID 36283405).
2. Loss of CAMSAP1 **leads to** loss of capping and stabilization of non-centrosomal microtubule minus ends.
   - CAMSAP1 "binds transiently to the outermost microtubule ends, stabilizing them" without slowing tubulin addition, unlike CAMSAP2/3, which decorate the microtubule lattice (PMID 36283405).
   - The CKK domain recognizes the minus-end transition zone between curved protofilaments and the regular lattice ([PMID 28991265](https://pubmed.ncbi.nlm.nih.gov/28991265/); [Atherton 2019, PMC6868217](https://pmc.ncbi.nlm.nih.gov/articles/PMC6868217)).
3. Minus-end instability **results in** failure to break the "homeostatic" microtubule network. This normally sets up asymmetric microtubule distribution and neuronal polarity.
   - MARK2 kinase phosphorylates CAMSAP1 (the full text reports Ser1485), which changes how it binds microtubules and protects minus ends ([Zhou 2020 PNAS, PMID 32839317](https://pubmed.ncbi.nlm.nih.gov/32839317); [PMC7486724](https://pmc.ncbi.nlm.nih.gov/articles/7486724)).
   - This step is shown in mouse and in vitro experiments.
4. **The mechanism then branches:**
   - **4a. Neurons:** Cultured Camsap1-null neurons form multiple axons. In vivo, "the multipolar-bipolar transition and radial migration are blocked" (PMID 32839317). This **leads to** defective radial migration of cortical neurons and abnormal cortical layering, which corresponds to lissencephaly/pachygyria (human link inferred from the mouse data).
   - **4b. Neural progenitors:** Patient-derived neural rosettes show "abnormal morphology, decreased cell proliferation, and neuronal differentiation" changes (PMID 36283405). This **leads to** fewer neurons, which corresponds to primary microcephaly (inferred).
   - **4c. Axons:** Impaired axon specification and outgrowth (inferred from the polarity defect) probably **lead to** corpus callosum agenesis or hypoplasia and underdeveloped internal capsules.
   - **4d. Craniofacial tissue:** High Camsap1 expression in mouse facial structures (RNAScope; PMID 36283405) **leads to** the characteristic facial features (inferred).
5. A malformed cortex with abnormal layering and malformed deep grey matter **results in** epileptic encephalopathy (hypsarrhythmia, burst suppression), severe or profound developmental delay, cortical visual impairment, central hypotonia with limb hypertonia, and feeding difficulties.

**How the mechanism is classified:**
- The imaging combines a LIS1-like posterior-to-anterior gradient with tubulinopathy-like features: callosal, basal ganglia, midbrain and cerebellar dysplasia (PMID 36283405).
- MedGen therefore groups CDCBM12 with the tubulinopathies, which are disorders of microtubule biology.
- LIS1 (PAFAH1B1) acts through dynein, a minus-end-directed microtubule motor. The shared posterior gradient suggests the two disorders converge on minus-end and dynein-dependent movement of the nucleus during migration. This is a hypothesis, not demonstrated.

**Checklist categories:**
- **Molecular pathways:** microtubule cytoskeleton organization; regulation by the MARK/PAR-1 polarity kinase. Not involved: metabolic, immune, oxidative, epigenetic or classical signalling pathways such as Wnt or mTOR (none reported).
- **Suggested GO biological-process labels:** microtubule minus-end binding (molecular function); negative regulation of microtubule depolymerization; non-centrosomal microtubule organization; establishment of neuron polarity / axonogenesis; neuron migration; cerebral cortex radial glia-guided migration; neural precursor cell proliferation.
- **Suggested CL labels:** neuron (cortical excitatory / pyramidal neuron); neural progenitor cell / radial glial cell; neuroepithelial cell.
- **Omics and screens:** No patient transcriptomic, proteomic, single-cell or CRISPR-screen data specific to this disease were found.

## 7. Anatomical structures affected

- **Primary organ:** brain (central nervous system). Specific structures:
  - cerebral cortex, worst in the parieto-occipital (posterior) regions
  - corpus callosum
  - basal ganglia and thalamus (boundaries hard to see)
  - internal capsule (not visible in some patients)
  - hippocampus, midbrain, cerebellum
  - third ventricle and posterior fossa
- **Other structures:** craniofacial structures (dysmorphic features), the visual system (cortical visual impairment), and occasionally the testis (cryptorchidism) and spine (scoliosis).
- **Body systems:** nervous system (primary); musculoskeletal and gastrointestinal systems (secondary, through feeding problems).
- **Cells:** cortical neurons and neural progenitors (see Section 6).
- **Subcellular (suggested GO cellular-component labels):** microtubule minus end; microtubule cytoskeleton; axon / neuronal projection.
- **Laterality:** bilateral and symmetric, with a front-to-back gradient (posterior worse than anterior).

## 8. Temporal development

- **Onset:** Congenital. The malformations arise from prenatal neuronal migration defects. Microcephaly is often present at birth, and seizures start at 1–5 months (PMID 36283405).
- **Course:** The structural changes are static. Over time, microcephaly becomes more pronounced (OFC fell to between −4.8 and −7.1 SD) and the epilepsy stays refractory. There are no defined stages and no remission.
- **Critical period:** Mid-gestation corticogenesis, when neurons proliferate and migrate. After birth, early seizure control and nutrition are the windows where intervention matters.

## 9. Inheritance and population

- **Inheritance:** autosomal recessive.
- **Penetrance:** complete for biallelic null genotypes in reported families. Heterozygous parents are unaffected.
- **Expressivity:** fairly consistent. Possible variability: Family 4 had normal head size by 6.4 years, and one patient may not have had seizures.
- **Other genetic features:** no anticipation; no germline mosaicism reported. Consanguinity mattered in some families (the Palestinian kindred and the Turkish homozygote).
- **Prevalence:** unknown. Ultra-rare, with 7 published patients in 5 families.
- **Geography and ancestry:** Palestine, Turkey, North America (including Northern European ancestry).
- **Sex ratio:** 5 males to 2 females (too few patients to interpret).
- **Ages at report:** 0.3–5.5 years.
- **Carrier frequency:** not established. The LoF depletion in gnomAD (o/e 0.13) suggests a very low frequency of null alleles.

## 10. Diagnostics

- **Imaging:** Brain MRI is the key clue. Posterior-predominant agyria/pachygyria together with callosal agenesis or hypoplasia, dysplastic basal ganglia, cerebellar hypoplasia, an enlarged third ventricle and sometimes an interhemispheric cyst point toward CAMSAP1 or a tubulinopathy (PMID 36283405).
- **EEG:** hypsarrhythmia, modified hypsarrhythmia, burst suppression, or multifocal epileptiform discharges.
- **Laboratory tests and biomarkers:** none specific.
- **Genetic testing:**
  - Exome or genome sequencing is the established approach. All published diagnoses came from exome sequencing, combined with homozygosity mapping in the consanguinous family.
  - Multigene lissencephaly or malformation-of-cortical-development panels that include CAMSAP1 can also be used (for example PanelApp Australia's Lissencephaly and Band Heterotopia panel).
  - Chromosomal microarray helps only for detecting deletions in trans.
  - Karyotype, FISH, mtDNA and repeat-expansion testing are not indicated.
- **Clinical criteria:** No formal criteria exist. The diagnosis rests on biallelic pathogenic CAMSAP1 variants plus a compatible phenotype.
- **Differential diagnosis:**
  - **PAFAH1B1/LIS1** (posterior gradient, but usually a normal corpus callosum and no basal ganglia dysplasia).
  - **DCX** (anterior gradient, X-linked).
  - **Tubulinopathies:** TUBA1A, TUBB2B, TUBB3, TUBG1. These are usually de novo dominant; their MRI features overlap.
  - **RELN/VLDLR** (lissencephaly with cerebellar hypoplasia).
  - **ARX** (X-linked lissencephaly with abnormal genitalia).
  - **Other microtubule-associated genes:** for example KIF5C, KIF2A, DYNC1H1, and MACF1.
- **Screening:** no newborn screening. Carrier testing and cascade testing of relatives are possible once the familial variants are known.

## 11. Outcome and prognosis

- **Survival:** No systematic data. One patient (Family 5) is listed as deceased at 5.5 years; the cause could not be verified. The other six were alive at 0.3–5.5 years.
- **Mouse data:** Camsap1-null mice show increased perinatal mortality (PMID 36283405). Most surviving null mice died of seizures around weaning, P18–P21 (PMID 32839317). This hints at a risk of shortened life, but human life expectancy is unknown.
- **Morbidity:** profound intellectual and motor disability, no speech, seizures that resist treatment, cortical blindness, and dysphagia needing gastrostomy in some.
- **Likely complications:** aspiration, scoliosis, cryptorchidism. These are inferred from the phenotype; no complication-specific data were published.
- **Prognostic factors:** none established. Recovery is not expected.

## 12. Treatment

No disease-specific therapy exists. Management is supportive, and none of the following is validated for CDCBM12 specifically.

| Intervention (suggested NCIT-type label) | Evidence |
|---|---|
| Antiseizure medication | Used, but seizures were "refractory to treatment" (PMID 36283405). Specific drugs were not readable. For infantile spasms, standard options (ACTH/steroids, vigabatrin) follow general epilepsy practice, not CDCBM12-specific evidence. |
| Gastrostomy / enteral nutrition | Used in 2/7 patients (PMID 36283405) |
| Physical, occupational and speech/feeding therapy; vision services for cortical visual impairment | Standard supportive care (no disease-specific data) |
| Orthopedic care for scoliosis; orchiopexy for cryptorchidism | As needed (inferred) |

- **Pharmacogenomics:** none.
- **Gene, RNA, cell or targeted therapies:** none available.
- **Clinical trials:** no trials were found. ClinicalTrials.gov was not searched directly.

## 13. Prevention

- **Primary prevention:** not applicable beyond reproductive options.
- **Genetic counseling:** recurrence risk is 25% for each pregnancy of carrier parents. Options include carrier testing of relatives (especially in consanguineous kindreds), prenatal diagnosis, and preimplantation genetic testing for known familial variants.
- **Prenatal imaging:** fetal MRI might detect callosal agenesis or abnormal gyral development late in gestation. This is an inference; no CAMSAP1-specific prenatal data exist.
- **Tertiary prevention:** seizure control, nutrition support and orthopedic surveillance to limit complications.
- **Immunization and public health measures:** not applicable.

## 14. Other species and natural disease

- **Naturally occurring disease in animals:** none found (OMIA was not searched directly). No veterinary relevance and no zoonotic potential.
- **Conserved orthologs:**
  - mouse *Camsap1*
  - Drosophila *Patronin* (ssp4), the single fly CAMSAP family member, which "protects microtubule minus ends" against Kinesin-13 depolymerization (Goodwin & Vale 2010, [PMC3008421](https://pmc.ncbi.nlm.nih.gov/articles/PMC3008421))
  - *C. elegans* PTRN-1 ([Chuang et al. 2014, Cell Rep 9:874–883; PMC4250830](https://omicsdi.org/dataset/biostudies-literature/S-EPMC4250830))
  - The CKK domain is ancient: a CKK from *Naegleria gruberi* has the same fold but lacks minus-end specificity (PMC6868217).
- NCBI Taxon and Gene IDs for the orthologs were not retrieved.

## 15. Model organisms

| Model | Findings | Fit with the human disease |
|---|---|---|
| **Camsap1 knockout mouse** (Zhou et al. 2020, PMID 32839317) | Multiple axons in cultured neurons; blocked multipolar-to-bipolar transition and radial migration in vivo; smaller brain and body; most surviving mice died of seizures at P18–P21; "abnormal cortical lamination" (as cited in PMID 36283405) | Good fit for migration defects, microcephaly and epilepsy. Mice have a smooth (lissencephalic) cortex, so lissencephaly itself cannot be modelled. |
| **Camsap1-null mouse** (Khalaf-Nazzal 2022, PMID 36283405) | "Increased perinatal mortality". RNAScope shows high brain expression during neurogenesis and in the face. Allele details (reported as an IMPC CRISPR allele) and survival numbers were not verified. | Fits the expression pattern and lethality |
| **Patient iPSC-derived neural rosettes** (PMID 36283405) | Abnormal rosette morphology, reduced proliferation, altered neuronal differentiation | Human cellular model of the progenitor defect. Specific markers were not verified. |
| **In vitro reconstitution and cryo-EM** (PMID 28991265; PMC6868217) | Structural basis for CKK minus-end recognition (PDB 5M50, 6QVJ) | Explains the mechanism; useful for interpreting variants |
| **Drosophila Patronin / *C. elegans* ptrn-1** | Minus-end protection. ptrn-1 mutants have mostly normal axon outgrowth but impaired regeneration and more dynamic axonal microtubules (Chuang 2014). | Conserved biology, but not models of the malformation |

- **Limits of the models:** No gyrencephalic model (such as ferret) and no published cortical organoid model of CAMSAP1 loss were found. Brain organoids or ferret in utero electroporation would be logical next steps.
- **Resources:** MGI ([OMIM:620316 page](https://www.informatics.jax.org/disease/OMIM:620316)), IMPC/KOMP for *Camsap1* alleles, FlyBase (Patronin), WormBase (ptrn-1).

---

### Evidence summary

| PMID / ID | Type | Main contribution |
|---|---|---|
| 36283405 (PMC9674946) | Human clinical, mouse, iPSC | Defines the disease; variants; phenotype frequencies |
| 32839317 (PMC7486724) | Mouse, in vitro | Polarity and radial migration defect; MARK2 phosphorylation; seizure lethality |
| 28991265 | Structural (cryo-EM, crystallography) | Structural basis of CKK minus-end recognition |
| PMC6868217 (Nat Commun 2019) | Structural | Human CAMSAP1 CKK structure; evolution of the domain |
| PMC3008421; PMC4250830 | Invertebrate | Patronin / PTRN-1 minus-end protection; axon regeneration |

### Gaps to resolve before entry
- Map all term labels to HPO, GO, CL, UBERON and NCIT IDs.
- Verify, from the full text of PMID 36283405: per-variant gnomAD frequencies, ACMG classifications, the Family 5 cause of death, the seizure count (6/7 vs 7/7), mouse allele and survival numbers, and rosette markers.
- Check OMIM #620316 and Orphanet directly for any patients added after 2022.

Sources: [PMC9674946](https://pmc.ncbi.nlm.nih.gov/articles/PMC9674946/) · [PubMed 36283405](https://www.pubmed.gov/36283405/) · [PubMed 32839317](https://pubmed.ncbi.nlm.nih.gov/32839317) · [PMC7486724](https://pmc.ncbi.nlm.nih.gov/articles/7486724) · [PubMed 28991265](https://pubmed.ncbi.nlm.nih.gov/28991265/) · [PMC6868217](https://pmc.ncbi.nlm.nih.gov/articles/PMC6868217) · [RCSB 6QVJ](https://www.rcsb.org/structure/6QVJ) · [PMC3008421](https://pmc.ncbi.nlm.nih.gov/articles/PMC3008421) · [Chuang 2014 (OmicsDI)](https://omicsdi.org/dataset/biostudies-literature/S-EPMC4250830) · [Disease Ontology DOID:0061141](https://disease-ontology.org/term/DOID:0061141) · [MedGen 1841043](https://https.ncbi.nlm.nih.gov/medgen/1841043) · [MGI OMIM:620316](https://www.informatics.jax.org/disease/OMIM:620316) · [NCBI GTR CAMSAP1](https://ncbi.nlm.nih.gov/gtr/genes/157922) · [PanelApp Australia](https://panelapp-aus.org/panels/15/gene/CAMSAP1/) · [GeneBe CAMSAP1](https://genebe.net/gene/hg38/CAMSAP1) · [LOVD CAMSAP1](https://databases.lovd.nl/shared/download/all/gene/CAMSAP1) · [ClinVar 2464999](https://ncbi.nlm.nih.gov/clinvar/variation/2464999) · [UCAS news summary of Zhou 2020](https://news-en.ucas.ac.cn/index.php/research/2940-camsap1-breaks-the-homeostatic-microtubule-network-to-instruct-neuronal-polarity)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 8 |
| Resolved | 8 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 7 |
| Quoted claims found in source | 7 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 8 |
| On topic | 2 |
| Off topic | 1 |

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMC:PMC3008421` (6 mentions) - Patronin regulates the microtubule network by protecting microtubule minus ends.
  - shared terms: microtubule

Weighed against this report's own most characteristic terms: `camsap1`, `patient`, `seizure`, `variant`, `disease`, `family`, `found`, `gene`, `cortical`, `mouse`, `migration`, `lissencephaly`, `neuronal`, `feature`, `human`, `microtubule`, `label`, `cause`, `abnormal`, `allele`.

All extracted references resolved successfully.
Resolving is not the same as being relevant, though - see the references listed above as possibly off topic.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 3 |
| Resolved | 2 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Terms whose name was checked | 2 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 2 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0957217` (3 mentions) - the report calls it "MONDO"; MONDO calls it **cortical dysplasia, complex, with other brain malformations 12**
- `DOID:0061141` (7 mentions) - the report calls it "Disease Ontology"; DOID calls it **complex cortical dysplasia with other brain malformations 12**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`.