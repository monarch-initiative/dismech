---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-11-30T18:47:41.833358'
end_time: '2026-11-30T19:06:47.177027'
duration_seconds: 1145.34
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: MAPK8IP3-Related Neurodevelopmental Disorder
  mondo_id: MONDO:0032755
  category: Mendelian
  causal_genes: MAPK8IP3
  omim_id: OMIM:618443
  synonyms: neurodevelopmental disorder with or without variable brain abnormalities;
    NEDBA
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
  web_search_requests: 13
  num_turns: 38
  total_cost_usd: 3.1925274950000007
  session_id: 4e2d9a18-4f24-438c-9080-c97d399f484c
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 210
  retrieval_calls: 208
  assistant_text_blocks: 2
citation_count: 16
reference_validation:
  total_references: 27
  verified: 27
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 18
  quotes_valid: 17
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:42227334
  relevance_assessed: 27
  on_topic: 14
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 108
  verified: 104
  not_found: 0
  obsolete: 0
  unverifiable: 4
  confabulation_rate: 0.0
  labels_checked: 28
  labels_matching: 8
  labels_mismatched: 3
  mislabelled_terms:
  - term_id: CL:0008039
    reported_labels:
    - biallelic SMA-like case
    ontology_label: lower motor neuron
  - term_id: UBERON:0000970
    reported_labels:
    - eye/visual system
    ontology_label: eye
  - term_id: GO:0048471
    reported_labels:
    - UniProt localizations; PMID 23633144
    ontology_label: perinuclear region of cytoplasm
  labels_variant: 17
  unresolvable_prefixes:
  - OMIM
  - MGI
  - RGD
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** MAPK8IP3-Related Neurodevelopmental Disorder
- **MONDO ID:** MONDO:0032755 (if available)
- **Causal gene(s):** MAPK8IP3
- **OMIM:** OMIM:618443
- **Synonyms:** neurodevelopmental disorder with or without variable brain abnormalities; NEDBA
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **MAPK8IP3-Related Neurodevelopmental Disorder** covering all of the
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

# MAPK8IP3-Related Neurodevelopmental Disorder (NEDBA; OMIM:618443; MONDO:0032755): Research Report

**Scope.** This report covers the disease defined by MONDO:0032755 and OMIM:618443, *neurodevelopmental disorder with or without variable brain abnormalities* (NEDBA). It is caused by heterozygous variants in **MAPK8IP3** (HGNC:6884; NCBI Gene 23162; OMIM gene 605431), which encodes the motor adaptor JIP3. This is not the DLL1-linked NEDBAS (MONDO:0032877 / OMIM 618709), which has a similar name ([DrugMap DISFYEB6](https://drugmap.idrblab.net/data/disease/details/DISFYEB6); [MedGen C5231470](https://https.ncbi.nlm.nih.gov/gtr/conditions/C5231470)).

**How the sources were read.**
- PubMed and PMC pages blocked automated access, so abstracts and metadata come from the Europe PMC REST API.
- The full text of the founding paper (Platzer et al. 2019, PMID 30612693) could not be retrieved. Its per-feature counts (x/13) come from the HPO curation, which cites that paper ([JAX HPO API, OMIM:618443](https://ontology.jax.org/api/network/annotation/OMIM:618443)).
- Quoted passages are kept short (under 125 characters) because of a tool limit.
- Evidence types are tagged: **[H]** human clinical/genetic, **[MO]** model organism, **[IV]** in vitro/cellular, **[DB]** database/computational, **[PP]** preprint (not peer reviewed).

---

## 1. Disease Information

**Overview.** NEDBA is an autosomal dominant neurodevelopmental disorder. Nearly every affected person has global developmental delay and intellectual disability (mild to profound), and many have hypotonia, poor or absent speech, motor delay and, in some, spasticity. Brain anomalies vary: perisylvian polymicrogyria, cerebral and/or cerebellar atrophy, and hypoplasia or thinning of the corpus callosum [H].
- The founding study: "Using exome sequencing, we have identified de novo variants in MAPK8IP3 in 13 unrelated individuals" (PMID 30612693).
- A second group reported a core phenotype of "spastic diplegia, intellectual disability, cerebral atrophy, and corpus callosum hypoplasia" (PMID 30945334).
- UniProt's disease summary lists global developmental delay, impaired intellectual development, delayed walking, poor or absent speech, and variable brain anomalies ([UniProt Q9UPT6](https://rest.uniprot.org/uniprotkb/Q9UPT6.txt)) [DB].

**Identifiers.**

| Resource | Identifier | Source |
|---|---|---|
| MONDO | MONDO:0032755 ("neurodevelopmental disorder with or without variable brain abnormalities; NEDBA") | [OLS4](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0032755) |
| OMIM (phenotype) | 618443 | MONDO xref; [KEGG H02862](https://www.kegg.jp/entry/H02862) |
| OMIM (gene) | 605431 | [HGNC](https://rest.genenames.org/fetch/symbol/MAPK8IP3) |
| MedGen | 1675664 | MONDO xref |
| UMLS | C5193102 | MONDO xref |
| GARD | 0027941 | MONDO xref |
| KEGG Disease | H02862 (category "Congenital malformation"; network nt06541 "Cytoskeleton in neurons") | [KEGG](https://www.kegg.jp/entry/H02862) |
| ICD-11 | LD90.Y (KEGG mapping, under "Conditions with disorders of intellectual development as a relevant clinical feature") | KEGG |
| ICD-10 | No disease-specific code found | — |
| Orphanet | No ORPHA code found; MONDO lists no Orphanet xref | OLS4; web search |
| MeSH | No disease-specific descriptor; MONDO lists no MeSH xref | OLS4 |
| ClinGen | Gene–disease validity **Definitive**, autosomal dominant (Syndromic Disorders GCEP; approved 10/26/2021; evaluated 05/22/2022) | [ClinGen HGNC:6884](https://search.clinicalgenome.org/kb/genes/HGNC:6884); [GenCC](https://thegencc.org/submissions/GENCC_000102-HGNC_6884-MONDO_0032755-HP_0000006-GENCC_100001) |

**Synonyms.** NEDBA; MAPK8IP3-related neurodevelopmental disorder (NORD, ClinGen); "Intellectual Disability with Variable Brain Anomalies" (DDG2P label in PanelApp) ([NORD](https://rarediseases.org/rare-diseases/mapk8ip3-related-neurodevelopmental-disorder/); [PanelApp](https://panelapp.genomicsengland.co.uk/panels/entities/MAPK8IP3)).

**Data provenance.** All knowledge comes from published case series and cohorts, plus resources that aggregate them (OMIM, HPO, ClinGen, PanelApp, SFARI, NORD). No EHR-based or registry studies were found. The largest cohort is a 32-person single-network clinical study (PMID 40734308).

---

## 2. Etiology

**Primary cause [H].** Heterozygous pathogenic variants in MAPK8IP3, almost always de novo.
- In 27,232 exome-sequenced individuals, de novo MAPK8IP3 variants were significantly enriched (PMID 30612693).
- ClinGen: "Both missense variants located in functional domains and null variants, all of which are de novo, are implicated in disease." It also states "The mechanism of the disease is not yet established" ([GenCC/ClinGen](https://thegencc.org/submissions/GENCC_000102-HGNC_6884-MONDO_0032755-HP_0000006-GENCC_100001)).
- Inherited autosomal dominant transmission has now been described in one family: "This variant co-segregated with the neurological phenotype in an affected mother and her two children" (PMID 42027429).

**Genetic risk factors.**
- **Causal variant classes:** missense variants (62.5% in the 32-person cohort) and predicted loss-of-function (LOF) variants (34.4%) (PMID 40734308).
- **Recurrent hotspots:** p.Arg578Cys (c.1732C>T) and p.Arg1146Cys (c.3436C>T) (PMID 30945334).
- **Constraint:** gnomAD pLI 1.00, LOEUF 0.41, pHaplo 0.93 (quoted in PMID 42027429; pLI and LOEUF also shown on the [ClinGen gene page](https://search.clinicalgenome.org/kb/genes/HGNC:6884)) [DB].
- **Possible susceptibility or modifier roles (weak evidence):**
  - A MAPK8IP3 missense variant "perfectly co-segregated in a specific branch of the family" with OCD, together with a DLGAP1 deletion (Ormond et al. 2026, medRxiv PPR1265816) [PP].
  - MAPK8IP3 was named a "promising candidate gene" in an Austrian early-onset dementia exome cohort; the abstract names no specific variant (PMID 37330543) [H].
  - Inherited truncating MAPK8IP3 variants were found together with an ADAM23 frameshift and a TNRC6A variant in one person with focal epilepsy (PMID 40865352) [H].

**Environmental risk factors.** None reported. The disorder is monogenic.

**Protective factors.** None identified, genetic or environmental.

**Gene–environment interactions.** None reported. CTD and GxE resources were not specifically queried. There is no published evidence of GxE effects.

---

## 3. Phenotypes

**Onset:** infancy to early childhood (HPO HP:0003593 Infantile onset; HP:0011463 Childhood onset). **Course:** generally a static neurodevelopmental disorder; see §8 for caveats. **Severity:** variable. Missense carriers are more severe than LOF carriers (PMID 40734308).

| Phenotype (type) | Suggested HPO | Frequency / severity | Evidence |
|---|---|---|---|
| Global developmental delay (sign) | HP:0001263 | 13/13; universal | HPO←PMID 30612693; NORD |
| Intellectual disability (sign) | HP:0001249 | 13/13; mild to severe. Mean DAS-II GCA 62.5 ± 26.5 (n=32). In p.Arg578Cys/p.Arg1146Cys carriers: 30% moderate, 60% severe, 10% profound | PMID 30612693; 40734308; literature summary in PMID 42027429 |
| Delayed speech / poor or absent speech (sign) | HP:0000750; HP:0001344 | "all individuals, regardless of variant type, exhibited delays in language and gross motor function" | PMID PPR1285685 [PP]; UniProt/OMIM |
| Motor delay / delayed walking (sign) | HP:0001270; HP:0002194; HP:0031936 | Common. "Nearly all" eventually walk independently, but with slower gait speed and a wider base of support | PMID 40734308 |
| Inability to walk / wheelchair use (sign) | HP:0002540 | Mainly in the p.Arg578Cys/p.Arg1146Cys subgroup | HPO (OMIM); PMID 42027429 summary |
| Hypotonia (sign) | HP:0001252 | 9/13; "common" in the 32-person cohort | HPO←30612693; 40734308 |
| Spasticity / spastic diplegia (sign) | HP:0001257; HP:0001264 | Spasticity 4/13. Spastic diplegia is core in hotspot-missense carriers. One p.Cys20* carrier was classified as spastic diplegic CP | HPO←30612693; PMID 30945334; PMID 38168508 |
| Dystonia (sign) | HP:0001332 | Single p.Arg578Cys patient | PMID 40111412 |
| Ataxia / unsteady gait (sign) | HP:0001251; HP:0002317 | 2/13; 1/13 | HPO←30612693 |
| Generalized-onset seizures (symptom) | HP:0002197 | 4/13. In the literature summary, seizures occurred only in 6 individuals, all with missense variants; 4 of the 6 had p.Arg578Cys | HPO←30612693; PMID 42027429 |
| EEG abnormality (lab/electrophysiology) | HP:0002353 | Slow waves with spikes reported. As a group, the cohort trended toward a lower accentuated (peak) power frequency than typically developing controls | NORD; PMID 40734308 |
| Corpus callosum hypoplasia / thinning (imaging) | HP:0002079; HP:0033725 | 4/13; "Corpus callosum thinning was reported in 62.1%." | HPO←30612693; PMID 40734308 |
| Cerebral atrophy (imaging) | HP:0002059 | 3/13 | HPO←30612693 |
| Cerebellar atrophy (imaging) | HP:0001272 | 3/13 | HPO←30612693 |
| Perisylvian polymicrogyria (imaging) | HP:0012650 | 2/13; seen with recurrent missense variants | HPO←30612693; PMID 30612693 |
| Delayed myelination; cerebellar hypoplasia (imaging) | HP:0012448; HP:0001321 | Frequency not given (OMIM) | HPO |
| Microcephaly (sign) | HP:0000252 | 3/13; "common" in the 32-person cohort | HPO←30612693; 40734308 |
| Autistic behavior / ASD (behavior) | HP:0000729 | 2/13. ASD in 4 individuals per the literature summary. SFARI score 2S (11 of 14 reports are autism reports) | HPO←30612693; PMID 42027429; [SFARI](https://gene.sfari.org/database/human-gene/MAPK8IP3) |
| Attention deficit / hyperactivity (behavior) | HP:0007018; HP:0000752 | "Attention deficits" common (n=32) | PMID 40734308 |
| Compulsive behaviors; emotional lability (behavior) | HP:0000722; HP:0000712 | 1/13 each | HPO←30612693 |
| Strabismus (sign) | HP:0000486 | 1/13; "common" (n=32) | HPO; PMID 40734308 |
| Cerebral (cortical) visual impairment; nystagmus | HP:0100704; HP:0000639 | 2/13; 1/13 | HPO; NORD |
| Short stature; obesity; precocious puberty (growth/endocrine) | HP:0004322; HP:0001513; HP:0000826 | Short stature 2/13; obesity "very rare"; precocious puberty reported | HPO; NORD; PMID 38168508 (endocrine referral) |
| Scoliosis / kyphosis (skeletal) | HP:0002650; HP:0002808 | Scoliosis 4/26 (HPO); kyphosis 1/13 | HPO; NORD; PMID 38168508 |
| Facial features (round face, thin upper lip, prominent nasal bridge) | HP:0000311; HP:0000219; HP:0000426 | Mild and nonspecific | NORD; HPO |
| Gastroesophageal reflux; feeding difficulties | HP:0002020; HP:0011968 | GERD 1/13. NORD recommends feeding therapy | HPO; NORD |
| Specific learning disability (mild end of spectrum) | HP:0001328 | Mildly affected mother in the familial splice-variant pedigree | PMID 42027429 |

**Quality of life.** No study using EQ-5D, SF-36, PedsQL or a disease-specific QoL tool was found. The 32-person cohort measured cognition (DAS-II), gait and longitudinal adaptive functioning (PMID 40734308); the abstract does not give the adaptive-behaviour trajectories. Day-to-day impact can be inferred from the phenotypes: lifelong dependence in people with moderate to profound ID, reduced mobility in the spastic-diplegic subgroup, and communication limits from absent or poor speech.

---

## 4. Genetic / Molecular Information

**Gene.** MAPK8IP3 ("mitogen-activated protein kinase 8 interacting protein 3"). HGNC:6884; 16p13.3; NCBI Gene 23162; Ensembl ENSG00000138834; UniProt Q9UPT6. MANE Select transcript NM_001318852.2 / ENST00000610761.2. Aliases: JIP3, JSAP1, KIAA1066, syd ([HGNC](https://rest.genenames.org/fetch/symbol/MAPK8IP3)).

**Protein.** JIP3_HUMAN, 1,336 amino acids. Annotated regions ([UniProt](https://rest.uniprot.org/uniprotkb/Q9UPT6.txt)):

| Region | Residues |
|---|---|
| RH1 | 12–100 |
| Kinesin-binding | 50–80 |
| Coiled coils | 58–177; 440–554 |
| JNK-binding | 209–225 |
| Leucine-zipper-like (LZ) | 423–458 |
| NTRK2 interaction | 458–514 |
| RH2 | 520–594 |

Molecular partners:
- The RH1 domain binds the dynein light intermediate chain (DLIC) (PMID 35829703).
- The RH1 domain also binds the kinesin-1 heavy chain KIF5B through its CC4 coiled coil, at a surface separate from the DLIC site: "the KIF5B-binding surface on JIP3 differs from that of the DLIC" (PMID 42486258).

**Reported variants** (ACMG classes as stated by the source; most are de novo heterozygous):

| Variant | Type | Domain (from UniProt coordinates) | Notes / source |
|---|---|---|---|
| p.Glu27* (UniProt VAR_082608, "27–1336 missing"); "p.E27X" | Nonsense | Within RH1 | NEDBA (UniProt); human carriers and knock-in mice (PPR1285685) [PP] |
| UniProt VAR_082609 ("37–1336 missing") | Nonsense | RH1 | NEDBA (UniProt) |
| c.60C>A p.Cys20Ter (NM_001040439.1) | Nonsense | RH1 | Pathogenic; spastic diplegic "cryptogenic CP"; not maternally inherited (PMID 38168508) |
| c.2630-2_2630-1del → r.2630_2673del, p.Gly877Valfs*36 (NM_001318852.2) | Canonical splice-acceptor | C-terminal half | Likely pathogenic (PVS1, PM2_supporting); inherited through the maternal line. Aberrant splicing in about half of leukocyte transcripts; nonsense-mediated decay (NMD) not tested (PMID 42027429) |
| p.Leu444Pro | Missense | LZ (423–458) | Disease-associated in UniProt |
| c.1732C>T p.Arg578Cys | Missense (recurrent hotspot) | RH2 (520–594) | PMID 30945334; 40111412 (that abstract gives "c.1714C>T", which contradicts the standard c.1732C>T) |
| c.3436C>T p.Arg1146Cys | Missense (recurrent hotspot) | C-terminal (WD40-like region per Pfam) | PMID 30945334 |
| c.281A>G p.Tyr94Cys | Missense | RH1 | De novo; autism cohort (cited in PMID 40111412 intro) |
| c.1364A>G p.Glu455Gly | Missense | LZ | "Smith-Magenis-like" case (cited in PMID 40111412 intro) |
| p.Gly400Arg, p.Arg525Gln, p.His994Gln | Missense | — | Uncertain significance (UniProt) |

- **ClinGen 2021 snapshot:** "7 variants (including 4 missense, 2 nonsense, and 1 frameshift) have been reported in 9 probands in 2 publications" (GenCC).
- **SFARI:** 31 rare variants, 0 common variants.
- **Allele frequency:** pathogenic variants are not individually reported with gnomAD frequencies in the retrieved sources. The splice variant was filtered only at MAF >1% (PMID 42027429). p.Thr753Ala (rs2294619) is a benign polymorphism (UniProt).
- **Germline vs somatic:** all disease variants are germline. No somatic (COSMIC) relevance was found.

**Functional consequences (mixed and variant-dependent).**
- **Truncating variants:** loss of function is presumed (pLI 1). However, PMID 42027429 notes that "the absence of evidence for pre-mRNA degradation leaves open the possibility that haploinsufficiency... may not be the sole or fully penetrant mechanism." ClinGen has not curated dosage sensitivity (0 classifications).
- **p.Arg578Cys:** described as "a toxic gain-of-function mutation that altered the interactome of JIP3" (PMID 40111412) [IV].
- **Overexpression of mutant human JIP3** in zebrafish caused axonal varicosities, which is consistent with a dominant or gain effect (PMID 30945334) [MO].
- **C. elegans knock-ins:** "two of the six investigated human alterations led to a significantly elevated density of axonal lysosomes" and "five variants were associated with adverse locomotion." Reverse-engineering the variants back to wild type restored normal values (PMID 30612693) [MO].
- **Genotype–phenotype:** "Missense variants were associated with more severe symptoms than LOF variants" (PMID 40734308).

**Modifier genes.** None established. JIP4 (SPAG9) overlaps functionally with JIP3 in axonal lysosome transport (PMID 33788575), and JLP is redundant with JSAP1 in mice (PMID 25571974). Both are plausible modifiers, but this is inferred, not shown in patients.

**Epigenetics.** No disease-specific methylation signature or epigenetic data were found.

**Chromosomal abnormalities.** MAPK8IP3 lies at 16p13.3. SFARI lists a 16p13.3 deletion/duplication CNV region (73 reports), but these CNVs span many genes and are not specific to NEDBA. No translocations or other structural rearrangements affecting MAPK8IP3 were found.

**Biallelic phenotype (provisional, separate from OMIM:618443).** One infant had severe congenital neuronal-origin hypotonia mimicking lethal SMA. "Compound heterozygous rare variants (a splice and a missense) were detected in MAPK8IP3," inherited from healthy parents, with ">60% decrease in JIP3 expression" in muscle. The authors "suggest a novel autosomal recessive phenotype of a lower motor neuron disease caused by JIP3 deficiency" (PMID 37462082) [H].

---

## 5. Environmental Information

- **Environmental factors:** none known; not applicable to this monogenic disorder.
- **Lifestyle factors:** none known.
- **Infectious agents:** not applicable.

---

## 6. Mechanism / Pathophysiology

### Causal chain (initiating lesion → clinical manifestation)

1. **A germline heterozygous MAPK8IP3 variant** (mostly de novo) **leads to** a change in JIP3 dosage or function in neurons, where JIP3 is neuron-enriched: "expressed only in neurons" per PMID 12897243. *[H, demonstrated genetically; PMID 30612693, 30945334]*
   - **Branch A, truncating or splice variants** (p.Glu27*, p.Cys20*, p.Gly877Valfs*36) → predicted haploinsufficiency (loss of function). *Inferred* from constraint (pLI 1, LOEUF 0.41). NMD has not been shown (PMID 42027429).
   - **Branch B, recurrent missense variants** (p.Arg578Cys in RH2; p.Arg1146Cys; LZ variants) → altered interactions. For p.Arg578Cys this is a toxic gain of function: reduced co-precipitation with JIP4 and increased JIP3–KIF5B colocalization (PMID 40111412) *[IV, demonstrated for p.Arg578Cys only]*. This branch probably explains why missense carriers are more severe (PMID 40734308) *(inferred)*.
2. **Altered JIP3 results in** defective coupling of cargo to motors. Normally the RH1 domain links dynein–dynactin (through DLIC) and kinesin-1 (through KIF5B-CC4) to lysosomes and activated JNK (PMID 35829703; 42486258; 23468645). Loss of this coupling **leads to** reduced retrograde, dynein-driven transport of lysosomes and active JNK *[MO, zebrafish: "Jip3 is necessary for the retrograde transport of two distinct cargos, active JNK and lysosomes," PMID 23468645]*. It also leads to loss of the "organelle gatekeeper" function at the axon initial segment *[MO, C. elegans, PMID 23633144]*.
3. **Defective transport results in** focal accumulation of lysosomes in axonal swellings. This is shown in human iPSC-derived neurons ("loss of JIP3 results in the accumulation of axonal lysosomes," PMID 33788575), in mouse neurons (PMID 28784610) and in C. elegans patient knock-ins (PMID 30612693) *[IV/MO]*.
4. **Lysosome-filled swellings lead to** local disruption of the axonal cytoskeleton, including the periodic spectrin/F-actin/myosin II scaffold and microtubule organization (PMID 35013510) *[IV]*. In parallel:
   - **4a.** Somatic endolysosomal maturation is impaired: "Loss of JIP3 results in an expansion of immature lysosomes within neuronal soma" (PMID 42126962).
   - **4b.** Bulk endocytosis is reduced (PMID 35711470).
   - **4c.** Amyloidogenic APP processing increases, raising Aβ42 (PMID 33788575) *[IV]*.
5. **For gain-of-function missense variants (branch B),** JNK signalling is hyperactivated, which **results in** apoptosis. D1 dopamine-receptor signalling is uncoupled while D2 signalling is spared (PMID 40111412) *[IV]*. The mouse correlate is JNK/calpain-mediated axonal degeneration and neuron loss when kinesin-1 transport fails in Jsap1/Jlp double knockouts (PMID 25571974) *[MO]*.
6. **Impaired axon extension, guidance and maintenance leads to** defective formation of commissures and white-matter tracts. Jip3-/- mice "lack the telencephalic commissure" (PMID 12897243). In humans this corresponds to corpus callosum hypoplasia or thinning (4/13; 62.1%) *(cross-species link inferred)*. Neuronal loss or degeneration probably contributes to the cerebral and cerebellar atrophy *(inferred)*. Polymicrogyria points to an additional, unexplained effect on cortical development in some missense carriers *(mechanism unknown)*.
7. **Network-level dysfunction of cortex, corticospinal tracts and cerebellum results in** the clinical picture:
   - developmental delay and ID, speech impairment and ASD/ADHD features (cortical and callosal involvement)
   - spastic diplegia (corticospinal tract involvement; *inferred*)
   - ataxia (cerebellum)
   - seizures and EEG slowing (cortical hyperexcitability or malformation; *inferred*)
   - dystonia (possibly linked to disrupted D1 signalling in the p.Arg578Cys patient; *inferred*, PMID 40111412)

   Upstream events are steps 1–3; downstream events are steps 4–7.

### Mechanism details by category

- **Molecular pathways.**
  - JNK/MAPK cascade: JIP3 is a JNK scaffold (KEGG hsa04010 MAPK signaling; JNK-binding domain at residues 209–225).
  - Microtubule-motor transport: dynein–dynactin and kinesin-1. Disrupting the DCTN4–JIP3 complex "impairs lysosomal transport and dendritic development as well as synaptic development" (PMID 42378292).
  - RhoA/ROCK signalling is reduced in Jip3-/- brain (PMID 12897243).
- **Cellular processes.** Axonal transport of lysosomes, endolysosomal maturation, endocytosis, axon guidance and extension, and neuronal apoptosis. Review: "strong accumulations or dearth of lysosomes are both linked to altered neuronal health and functioning" (PMID 38905918).
- **Protein dysfunction.** Variant-dependent: loss of function (truncating) versus altered interactome or toxic gain of function (p.Arg578Cys). No aggregation or misfolding has been reported.
- **Metabolic changes, immune involvement, oxidative stress.** None reported.
- **Biochemical abnormalities.** Motor-adaptor dysfunction. No enzyme deficiency.
- **Epigenetics.** No data.
- **Molecular profiling.**
  - RNA-seq of leukocytes from the splice family showed aberrant splicing in about half of transcripts (proband 29/50; mother 23/52; sister 18/39) (PMID 42027429).
  - No GEO transcriptomic, proteomic, metabolomic or lipidomic disease datasets were found. An interactome shift for p.Arg578Cys was reported (PMID 40111412).
- **Advanced technologies.**
  - EM ultrastructure of JIP3-KO iNeurons (PMID 42126962).
  - STORM imaging and patient iPSC-derived neurons (PMID 40111412).
  - No single-cell, spatial or CRISPR-screen data specific to MAPK8IP3 disease were found.

**Suggested GO terms (IDs confirmed via OLS4).**
- **Biological process:** retrograde axonal transport GO:0008090; anterograde axonal transport GO:0008089; lysosome localization GO:0032418; lysosomal transport GO:0007041; lysosome organization GO:0007040; endocytosis GO:0006897; JNK cascade GO:0007254; axon guidance GO:0007411; axon extension GO:0048675; corpus callosum development GO:0022038; neuron apoptotic process GO:0051402.
- **Molecular function:** kinesin binding GO:0019894; dynein complex binding GO:0070840; JUN kinase binding GO:0008432.

**Suggested CL terms.** neuron CL:0000540; pyramidal neuron CL:0000598; glutamatergic neuron CL:0000679; upper motor neuron CL:0008048; lower motor neuron CL:0008039 (biallelic SMA-like case); Purkinje cell CL:0000121 and cerebellar granule cell CL:0001031 (cerebellar atrophy; inferred); neural progenitor cell CL:0011020.

---

## 7. Anatomical Structures Affected

- **Primary organ:** brain / central nervous system (UBERON:0000955; UBERON:0001017). Specific structures:
  - corpus callosum (UBERON:0002336)
  - cerebral cortex (UBERON:0000956), including the perisylvian cortex around the lateral sulcus (UBERON:0002721)
  - cerebellum (UBERON:0002037)
  - cerebral white matter (UBERON:0002316; delayed myelination)
  - corticospinal tract (UBERON:0002707; spasticity, inferred)
  - anterior commissure (UBERON:0000935; absent in Jip3-/- mice, PMID 12897243)
- **Secondary involvement:**
  - eye/visual system (UBERON:0000970): strabismus, nystagmus, cerebral visual impairment
  - vertebral column (UBERON:0001130): scoliosis, kyphosis
  - endocrine/growth: short stature, precocious puberty, obesity (rare)
  - GI: reflux, feeding difficulties
  - skeletal muscle (UBERON:0001134) and spinal cord (UBERON:0002240): lower motor neuron involvement only in the biallelic case (PMID 37462082)
- **Tissue and cell level:** nervous tissue; neurons (see the CL terms in §6).
- **Subcellular level (GO CC, confirmed):** axon GO:0030424; axon initial segment GO:0043194; growth cone GO:0030426; dendrite GO:0030425; lysosome GO:0005764; late endosome GO:0005770; Golgi apparatus GO:0005794; cytoplasmic vesicle GO:0031410; perinuclear region of cytoplasm GO:0048471 (UniProt localizations; PMID 23633144).
- **Lateralization:** brain findings are bilateral (spastic *diplegia*; perisylvian polymicrogyria reported as perisylvian, laterality not specified in retrieved abstracts). No asymmetric patterns were reported.

---

## 8. Temporal Development

- **Onset:** congenital or infantile neurodevelopmental onset, with delays recognized in infancy or early childhood (HPO HP:0003593, HP:0011463). The biallelic SMA-like case was congenital (PMID 37462082). Onset is insidious, developmental.
- **Progression:** no formal disease stages. Most features behave like a static neurodevelopmental encephalopathy: children acquire walking late and "nearly all" walk independently (PMID 40734308). Cerebral and cerebellar *atrophy* on MRI (3/13 each) and the neurodegeneration seen in animal models (PMID 25571974; 28784610) raise the possibility of a degenerative component in some genotypes. No human longitudinal imaging study confirming progression was found. The 32-person cohort assessed longitudinal adaptive functioning, but the retrieved abstract does not give the trajectory (PMID 40734308).
- **Duration:** lifelong. Reported ages range from 1.3 to 22.0 years (PMID 40734308), and an affected adult mother was described (PMID 42027429).
- **Remission:** none.
- **Critical periods:** early childhood, for therapies that build skills and for any future disease-modifying treatment. This is *inferred*; the n-Lorem ASO trial is treating a 5-year-old (see §12).

---

## 9. Inheritance and Population

- **Prevalence and incidence:** unknown. NORD reports fewer than 100 affected individuals in the published literature ([NORD](https://rarediseases.org/rare-diseases/mapk8ip3-related-neurodevelopmental-disorder/)). The largest series has 32 people (PMID 40734308).
- **Inheritance pattern:** autosomal dominant (HP:0000006; ClinGen Definitive). PanelApp lists the gene as monoallelic on all panels.
  - Most cases are de novo.
  - One three-generation family showed dominant transmission (PMID 42027429).
  - One proposed autosomal recessive phenotype (PMID 37462082) is not part of OMIM:618443.
- **Penetrance:** high for de novo missense and LOF variants. Some evidence suggests *incomplete penetrance or variable expressivity for some LOF alleles*:
  - The maternal grandmother in the splice family carries the variant but her childhood development is unknown (PMID 42027429).
  - In the biallelic case, the heterozygous parents were healthy (PMID 37462082).
  - Inherited truncating variants were found in a person with focal epilepsy (PMID 40865352).
  - PMID 42027429 cites "reports of asymptomatic carriers of loss-of-function variants."
- **Expressivity:** variable. Within one family the range ran "from mild specific learning difficulties to global developmental delay" (PMID 42027429). Missense carriers are more severe than LOF carriers (PMID 40734308).
- **Anticipation:** none; not a repeat disorder.
- **Germline mosaicism:** not demonstrated. Five individuals from four families with recurrent "de novo" variants (PMID 30945334) implies one multiplex family, which would fit parental germline mosaicism. The retrieved abstract does not say this; it is an inference.
- **Founder effects:** none. The recurrent missense variants arise de novo in different populations (Japanese cohort PMID 30945334; US/European cohorts PMID 30612693, 40734308; a Chinese family with a splice variant PMID 42027429).
- **Consanguinity:** not relevant for the dominant form.
- **Carrier frequency:** not applicable.
- **Demographics:** no ethnic predilection, sex ratio or geographic clustering reported. The affected individuals described are children and young adults (median age 7.5 years in the 32-person cohort).

---

## 10. Diagnostics

**Genetic testing (the primary diagnostic route).** "MAPK8IP3-related disorder is diagnosed with molecular genetic testing" (NORD).
- **Exome sequencing:** the discovery method and the first-line test (PMID 30612693, 30945334, 40734308).
- **Genome sequencing:** gave diagnoses in exome-negative children "due to newly described gene-disease relationship or variant reclassification (MAPK8IP3, CHD3)" (PMID 39031459). Reanalysis is therefore worthwhile.
- **Gene panels:** PanelApp Green (high evidence) on panels for intellectual disability, malformations of cortical development, childhood-onset hereditary spastic paraplegia, childhood-onset ataxia/cerebellar anomalies, fetal anomalies and DDG2P. Amber on hereditary neuropathy; red on adult-onset ataxia ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/entities/MAPK8IP3)). PanelApp Australia's cerebral palsy panel rates the gene green ([PanelApp-AUS](https://panelapp-aus.org/panels/73/gene/MAPK8IP3/)). In a CP exome cohort a MAPK8IP3 diagnosis was made in a patient classified as cryptogenic spastic diplegic CP (PMID 38168508).
- **RNA studies:** needed to confirm splice variants, e.g., leukocyte RNA-seq and RT-PCR with TA cloning (PMID 42027429).
- **Chromosomal microarray, karyotype, FISH, mitochondrial DNA testing, repeat-expansion testing:** of no specific value. CMA could detect 16p13.3 deletions but is not the recommended first-line test for this single-gene disorder (inferred).

**Imaging.** Brain MRI (NCIT:C16809) may show corpus callosum thinning or hypoplasia (62.1%), perisylvian polymicrogyria, cerebral or cerebellar atrophy, or delayed myelination. MRI can be normal, as in the splice-variant proband (PMID 42027429).

**Electrophysiology.** EEG (NCIT:C38054) may show slow waves with spikes (NORD). At the group level there was a trend toward a lower accentuated power frequency (PMID 40734308).

**Laboratory and pathology.** No biochemical biomarker exists. Muscle biopsy western blot showed reduced JIP3 in the biallelic case (PMID 37462082). No circulating, proteomic, metabolomic or epigenomic biomarker has been described.

**Clinical criteria.** No standardized diagnostic criteria. The diagnosis is molecular.

**Differential diagnosis.** Partly inferred; each item has a retrieved anchor:
- Cerebral palsy and CP-masquerading genetic conditions (PMID 38168508)
- Other causes of childhood-onset HSP (PanelApp HSP panel)
- Other genetic causes of polymicrogyria
- Spinal muscular atrophy, for the biallelic congenital hypotonia picture (PMID 37462082)
- Smith-Magenis syndrome (a "Smith-Magenis-like" MAPK8IP3 case; PMID 40111412 intro)
- Other motor-adaptor disorders, e.g., DCTN4-related ID (PMID 42378292) and KLC1-related dystonia (PMID 42372486, title only)

Distinguishing features are the MAPK8IP3 genotype together with callosal thinning, polymicrogyria or atrophy.

**Screening.** No newborn, carrier or population screening. Prenatal or preimplantation testing is possible in families with a known variant (see §13).

---

## 11. Outcome / Prognosis

- **Survival and mortality:** no survival or mortality data. No deaths were reported in the retrieved series. Life expectancy is unknown.
- **Morbidity and disability:** lifelong ID (mean DAS-II GCA 62.5 ± 26.5), communication impairment, motor disability and behavioural comorbidity (PMID 40734308).
  - Most people walk, but those with p.Arg578Cys/p.Arg1146Cys may have spastic diplegia with "wheelchair dependence" (literature summary in PMID 42027429).
  - Seizures have been reported only in missense carriers (PMID 42027429).
- **Complications:** epilepsy, scoliosis and kyphosis, visual impairment, feeding and reflux problems, endocrine issues (precocious puberty, short stature) (HPO; NORD; PMID 38168508).
- **Prognostic factors:**
  - Missense variants predict a more severe course than LOF variants (PMID 40734308).
  - The hotspot variants p.Arg578Cys and p.Arg1146Cys are linked to severe ID and spastic diplegia (PMID 30945334; 42027429).
  - Mildly affected familial carriers suggest that some splice/LOF alleles are milder (PMID 42027429).
- **Prognostic biomarkers:** none.
- **QoL measures:** none published.

---

## 12. Treatment

**Standard care is supportive** ([NORD](https://rarediseases.org/rare-diseases/mapk8ip3-related-neurodevelopmental-disorder/)): occupational, physical, speech and feeding therapies, plus genetic counselling. Treatment is symptom-driven.

| Intervention | NCIT | Evidence / status |
|---|---|---|
| Physical therapy | NCIT:C15302 | Standard supportive care (NORD) |
| Occupational therapy | NCIT:C121351 | Standard supportive care (NORD) |
| Speech/language therapy | No exact NCIT match found in OLS | Standard supportive care (NORD) |
| Anticonvulsant agents | NCIT:C264 | For seizures (general practice; no MAPK8IP3-specific efficacy data) |
| Genetic counselling | NCIT:C15240 | NORD |
| **Personalized antisense oligonucleotide nL-MAPK8-001** | NCIT:C1291 (ASOs); CHEBI:76720 | **NCT07197294**: n-Lorem Foundation with Columbia University. Phase 1/2, open-label, single participant (male, age 5). Active, not recruiting; started 2025-02-24; estimated primary completion 2027-02 ([ClinicalTrials.gov](https://clinicaltrials.gov/study/NCT07197294)). No outcomes published |
| Preclinical ASO rationale | — | A non-allele-selective phosphorothioate ASO producing "an 80% reduction of mutant JIP3 and a 60% reduction of WT JIP3" "was well tolerated by several types of cells in vitro" (PMID 40111412) [IV]. The n-Lorem perspective describes ASO work for "a TGOF mutation in... MAPK8IP3" (PMID 42227334; this quote came from a summary of the full text) |
| Levodopa (NCIT:C611; CHEBI:15765) and amantadine (NCIT:C61632; CHEBI:2618) | — | In JIP3-knockout zebrafish, repurposing guided by an AI tool "identified amantadine and levodopa as candidate therapies and rescued motor phenotypes" (Foksinska et al. 2025, bioRxiv PPR975420) [PP/MO]. No human data |

- **Pharmacogenomics:** none.
- **Gene, cell, targeted or immunotherapies:** none in development beyond the ASO.
- **Surgery:** no disease-specific surgery. Orthopaedic management of scoliosis or spasticity follows general principles (not specifically reported).
- **Treatment algorithm:** none published. A genotype-guided approach is emerging: knockdown with an ASO is being tried for the toxic gain-of-function missense variant p.Arg578Cys. The same approach would be inappropriate for haploinsufficient LOF alleles (inference from PMID 40111412 vs PMID 42027429).

---

## 13. Prevention

- **Primary prevention:** not applicable for de novo variants. No vaccines, behavioural measures, environmental measures or prophylaxis are relevant.
- **Genetic counselling** (NCIT:C15240):
  - Recurrence risk is low for de novo cases but not zero, because germline mosaicism is possible (inferred; see §9).
  - Recurrence risk is 50% per pregnancy for an affected or carrier parent in familial AD cases (PMID 42027429).
  - Counselling should cover variable expressivity and possible reduced penetrance of some LOF alleles (PMID 42027429; 37462082).
- **Reproductive options:** prenatal diagnosis or preimplantation genetic testing for a known familial variant (general practice; no disease-specific guidance found).
- **Secondary prevention:** early genetic diagnosis by exome or genome sequencing, so that early-intervention therapies and seizure, vision and orthopaedic surveillance can start promptly. In a CP cohort, a genetic diagnosis changed management in 28 of 30 patients (PMID 38168508).
- **Tertiary prevention:** surveillance for seizures, scoliosis, visual impairment, feeding problems and endocrine problems (HPO; NORD; PMID 38168508).
- **Public health:** not applicable.

---

## 14. Other Species / Natural Disease

- **Natural disease:** no naturally occurring MAPK8IP3 disorder was identified in companion animals, livestock or wildlife. A web search found no OMIA entry for MAPK8IP3 in dogs (NCBI Taxon 9615) or cattle (9913) ([OMIA](https://omia.org)). MAPK8IP3 appears only as a locus in livestock selection-signature studies (e.g., Swiss dairy cattle hoof and leg conformation, PMID 42402550), not as a disease gene.
- **Orthologs** (all one-to-one "best" orthologs per the [Alliance](https://www.alliancegenome.org/api/gene/HGNC:6884/orthologs)):

| Species | Gene | ID |
|---|---|---|
| Mouse | Mapk8ip3 | MGI:1353598 (NCBI Gene 30957) |
| Rat | Mapk8ip3 | RGD:1563691 |
| Zebrafish | mapk8ip3 | ZFIN:ZDB-GENE-090303-6 |
| *Xenopus tropicalis* | mapk8ip3 | XB-GENE-484825 |
| *Drosophila* | syd (Sunday driver) | FBgn0024187 |
| *C. elegans* | unc-16 | WBGene00006755 |

  NCBI Gene IDs for the non-mouse orthologs and NCBI Taxon IDs for the model species were not retrieved in this session.
- **Evolutionary conservation:** the JIP3 function as a motor adaptor that clears lysosomes from axons is conserved from nematodes to humans.
  - *C. elegans:* "accumulate Golgi, endosomes, and lysosomes at levels up to 10-fold higher than wild type" (PMID 23633144).
  - Zebrafish: "large axon terminal swellings that contained high levels of activated JNK and lysosomes" (PMID 23468645).
  - *Drosophila* Syd mediates kinesin-dependent axonal transport (PMID 11106729; summary only).
- **Zoonotic potential / transmission:** not applicable.

---

## 15. Model Organisms

| Model | Genetic type | Key phenotypes | Recapitulation / limitations | Source |
|---|---|---|---|---|
| Mouse Jip3-/- | Constitutive KO | "The Jip3-/- mice were unable to breathe and died shortly after birth"; absent telencephalic commissure; reduced RhoA/ROCK signalling | Models the call

The report stopped partway through Section 15 (Model Organisms). Sections 1–14 above are complete, but Section 15 and the reference list are missing. I can't regenerate that remaining part here, so treat this as an **incomplete report**.

The sources I used are cited inline throughout Sections 1–14 by PMID, preprint ID or database URL. A few limits apply to what is there:

- **No full text for the founding paper.** PubMed and PMC blocked automated access, so I read abstracts through the Europe PMC API. I never got the full text of Platzer et al. 2019 (PMID 30612693). The x/13 phenotype counts come from the HPO curation of that paper, not from the paper itself.
- **Quotes are short.** A tool limit kept direct quotes under 125 characters, so the "exact abstract quotes" are excerpts, not full sentences.
- **Unconfirmed autism figure.** A search summary said 31.3% of the 32-person Sudnawa cohort had autism, but I couldn't confirm it in the abstract, so I left it out of the report.
- **Preprints are not peer reviewed.** That covers the knock-in mouse study (Crowder 2026), the zebrafish drug-repurposing study (Foksinska 2025) and the OCD pedigree study (Ormond 2026).

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 27 |
| Resolved | 27 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 18 |
| Quoted claims found in source | 17 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 27 |
| On topic | 14 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:42227334` *(abstract only)*: "a TGOF mutation in... MAPK8IP3"
  - Text part not found as substring: 'a TGOF mutation in' (note: only abstract available for PMID:42227334, full text may contain this excerpt)

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 108 |
| Resolved | 104 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 4 |
| Terms whose name was checked | 28 |
| Terms named correctly | 8 |
| Terms named as a **different** term | 3 |
| Terms whose name is worth a second look | 17 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `CL:0008039` (1 mention) - the report calls it "biallelic SMA-like case"; CL calls it **lower motor neuron**
- `UBERON:0000970` (1 mention) - the report calls it "eye/visual system"; UBERON calls it **eye**
- `GO:0048471` (1 mention) - the report calls it "UniProt localizations; PMID 23633144"; GO calls it **perinuclear region of cytoplasm**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0001263` (1 mention) - the report calls it "Global developmental delay (sign)"; HP calls it **Global developmental delay**
- `HP:0001249` (1 mention) - the report calls it "Intellectual disability (sign)"; HP calls it **Intellectual disability**
- `HP:0002540` (1 mention) - the report calls it "Inability to walk / wheelchair use (sign)"; HP calls it **Inability to walk**
- `HP:0001252` (1 mention) - the report calls it "Hypotonia (sign)"; HP calls it **Hypotonia**
- `HP:0001332` (1 mention) - the report calls it "Dystonia (sign)"; HP calls it **Dystonia**
- `HP:0002197` (1 mention) - the report calls it "Generalized-onset seizures (symptom)"; HP calls it **Generalized-onset seizure**, and lists "Generalized-onset seizures" among its other names
- `HP:0002353` (1 mention) - the report calls it "EEG abnormality (lab/electrophysiology)"; HP calls it **EEG abnormality**, and lists "Abnormal electroencephalogram" among its other names
- `HP:0002059` (1 mention) - the report calls it "Cerebral atrophy (imaging)"; HP calls it **Cerebral atrophy**
- `HP:0001272` (1 mention) - the report calls it "Cerebellar atrophy (imaging)"; HP calls it **Cerebellar atrophy**
- `HP:0012650` (1 mention) - the report calls it "Perisylvian polymicrogyria (imaging)"; HP calls it **Perisylvian polymicrogyria**
- `HP:0000252` (1 mention) - the report calls it "Microcephaly (sign)"; HP calls it **Microcephaly**
- `HP:0000729` (1 mention) - the report calls it "Autistic behavior / ASD (behavior)"; HP calls it **Autistic behavior**, and lists "Autistic behaviors" among its other names
- `HP:0000486` (1 mention) - the report calls it "Strabismus (sign)"; HP calls it **Strabismus**
- `HP:0001328` (1 mention) - the report calls it "Specific learning disability (mild end of spectrum)"; HP calls it **Specific learning disability**
- `CL:0001031` (1 mention) - the report calls it "cerebellar atrophy; inferred"; CL calls it **cerebellar granule cell**
- `UBERON:0001134` (1 mention) - the report calls it "skeletal muscle"; UBERON calls it **skeletal muscle tissue**, and lists "skeletal muscle" among its other names
- `NCIT:C15240` (2 mentions) - the report calls it "Genetic counselling"; NCIT calls it **Genetic Counseling**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `MGI`, `RGD`.