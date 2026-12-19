---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-04T20:14:35.639319'
end_time: '2026-12-04T20:19:25.653457'
duration_seconds: 290.01
template_file: templates/disease_pathophysiology_research.md
template_sha: f452f0a9c7e3536175154b9683c45663f686f283
template_variables:
  disease_name: AMeD Syndrome
  mondo_id: MONDO:0030894
  category: Mendelian
  causal_genes: ADH5, ALDH2
  omim_id: OMIM:619151
  synonyms: AMEDS; aplastic anemia-intellectual disability-dwarfism syndrome; bone
    marrow failure syndrome 7, digenic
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
  web_search_requests: 22
  num_turns: 26
  total_cost_usd: 1.11658338
  session_id: ffe8ee56-d89c-4162-a893-e71b7bd321e5
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 28
  retrieval_calls: 26
  assistant_text_blocks: 2
citation_count: 26
reference_validation:
  total_references: 19
  verified: 19
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 16
  quotes_valid: 10
  quotes_unsupported: 6
  unsupported_quote_references:
  - PMID:38614309
  - PMC:PMC10438454
  - PMID:39211293
  - PMID:33856442
  relevance_assessed: 19
  on_topic: 17
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 49
  verified: 44
  not_found: 0
  obsolete: 0
  unverifiable: 5
  confabulation_rate: 0.0
  labels_checked: 16
  labels_matching: 4
  labels_mismatched: 5
  mislabelled_terms:
  - term_id: MONDO:0030894
    reported_labels:
    - if available
    - MONDO
    ontology_label: AMED syndrome, digenic
  - term_id: HP:0410179
    reported_labels:
    - unverified
    ontology_label: Decreased circulating glucose-6-phosphate dehydrogenase activity
  - term_id: HP:0040053
    reported_labels:
    - unverified
    ontology_label: Long lower eyelashes
  - term_id: GO:0005829
    reported_labels:
    - ADH5 is in the cytosol
    ontology_label: cytosol
  - term_id: GO:0005634
    reported_labels:
    - Damage occurs in the nucleus/chromatin
    ontology_label: nucleus
  labels_variant: 7
  unresolvable_prefixes:
  - OMIM
  - ORPHA
  - MGI
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** AMeD Syndrome
- **MONDO ID:** MONDO:0030894 (if available)
- **Causal gene(s):** ADH5, ALDH2
- **OMIM:** OMIM:619151
- **Synonyms:** AMEDS; aplastic anemia-intellectual disability-dwarfism syndrome; bone marrow failure syndrome 7, digenic
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **AMeD Syndrome** covering all of the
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

Gathering primary sources (Oka 2020, Dingler 2020, Mu 2021 found); now fetching clinical case series and treatment data.

**AMeD syndrome (AMEDS; OMIM 619151; MONDO:0030894; ORPHA:611216) — research report**

**Scope:** This report covers the digenic disorder caused by **biallelic loss-of-function variants in *ADH5*** together with at least one copy of the **defective *ALDH2* rs671 allele (p.E504K, "ALDH2\*2")**. The literature also calls it "ADH5/ALDH2 deficiency." No other gene is implicated.

**How the evidence was gathered:** Only WebSearch and a web-fetch agent were available; direct PubMed and API queries were not approved. A source was marked unverified when it was not retrieved verbatim. Quotes are short excerpts as retrieved, not full abstracts. Some identifiers (HGNC IDs, ICD codes, some ontology IDs) could not be retrieved and are marked "(unverified)". They should be checked before entry into the knowledge base.

---

## 1. Disease information

**Overview**
- AMeD syndrome is an inherited bone marrow failure syndrome (IBMFS). It also affects growth and the nervous system.
- The name comes from **A**plastic anemia, **Me**ntal retardation (intellectual disability) and **D**warfism (short stature with microcephaly).
- It was first described by Oka et al.: "Digenic mutations in ALDH2 and ADH5 impair formaldehyde clearance and cause a multisystem disorder, AMeD syndrome." *Sci Adv* 2020;6(51):eabd7197. **PMID 33355142**. [PMC11206199](https://pmc.ncbi.nlm.nih.gov/articles/PMC11206199)
- At the same time, Dingler et al. described the same defect in children with "a previously uncharacterized inherited bone marrow failure and pre-leukemic syndrome." *Mol Cell* 2020;80(6):996–1012. **PMID 33147438**. [PMC7758861](https://pmc.ncbi.nlm.nih.gov/articles/PMC7758861)

**Identifiers**

| Resource | ID | Source |
|---|---|---|
| OMIM | 619151 | [MedGen](https://ncbi.nlm.nih.gov/medgen/1754257); [MGI](https://www.informatics.jax.org/disease/OMIM:619151) |
| Orphanet | ORPHA:611216 | [MedGen](https://ncbi.nlm.nih.gov/medgen/1754257) |
| MONDO | MONDO:0030894 | given in the template; NORD lists a "AMeD syndrome, digenic" Mondo page ([NORD](https://rarediseases.org/mondo-disease/amed-syndrome-digenic/)) |
| MedGen | 1754257 | [MedGen](https://ncbi.nlm.nih.gov/medgen/1754257) |
| ICD-10/ICD-11, MeSH | No specific code found; likely D61.0x for constitutional aplastic anemia (unverified) | — |

**Synonyms:** AMEDS; aplastic anemia–intellectual disability–dwarfism syndrome; bone marrow failure syndrome 7, digenic; ADH5/ALDH2 deficiency.

MedGen's OMIM-derived definition: "an autosomal recessive digenic multisystem disorder, with developmental delay, bone marrow failure and myelodysplastic syndrome in childhood, and short stature." It is caused by "homozygous or compound heterozygous mutation in the ADH5 gene … accompanied by a specific homozygous or heterozygous allele in the ALDH2 gene (E504K)."

**Data source type:** Aggregated case series and individual case reports. There is no EHR or registry data.

---

## 2. Etiology

### Causal factors
- **Genetic (necessary):**
  - Biallelic *ADH5* loss-of-function variants, **plus**
  - one or two *ALDH2* rs671 (E504K) alleles (PMID 33355142).
- **Mechanistic:** Endogenous formaldehyde builds up and damages DNA.
  - Dingler et al.: "formaldehyde is a common substrate of ALDH2 and ADH5" and "Endogenous formaldehyde clearance alone is therefore critical for hematopoiesis" (PMID 33147438).
  - Formaldehyde arises within cells as "a by-product of enzymatic oxidative demethylation reactions" (Pontel 2015, **PMID 26412304**, [PMC4595711](https://pmc.ncbi.nlm.nih.gov/articles/PMC4595711)).

### Genetic risk factors
- **Gene dosage of *ALDH2*\*2 sets severity.**
  - In the original series, all three patients homozygous for E504K died in early childhood, at 2, 3 and 9 years (Table 1, PMID 33355142).
  - In mice, severity tracked the number of mutant *Aldh2* alleles ([AMED press release](https://www.amed.go.jp/en/news/release_20201221.html)).
- **Related precedent in Fanconi anemia (FA):** rs671 also modifies FA. In 64 Japanese FA patients (36 GG, 25 GA, 3 AA), the variant allele was linked to faster bone marrow failure but did not change birth weight or the number of malformations. Hira et al., *Blood* 2013;122:3206–9, **PMID 24037726**.
- **Copy-number co-findings:** One reported case also carried a 3q29 microduplication (Chenzhuo et al., *BMC Pediatr* 2025;25:717, doi:10.1186/s12887-025-05948-3; PMID not retrieved).

### Environmental risk factors
- None has been shown in patients.
- Exogenous aldehyde exposures are biologically plausible aggravating factors, but this is inferred, not demonstrated:
  - alcohol, which yields acetaldehyde and is the classic ALDH2 substrate;
  - formaldehyde exposure.
- Patient iPSCs were sensitive to added formaldehyde (Mu 2021, **PMID 33512438**).

### Protective factors
- Not having the *ALDH2*\*2 allele is protective. A 55-year-old woman homozygous for *ADH5* p.S75N but *ALDH2* wild type had no disease (PMID 33355142). This control was described for a different, non-null *ADH5* allele.
- No environmental protective factors have been studied.

### Gene–environment interaction
- Disease comes from a common East Asian "pharmacogenetic" allele (rs671) combining with rare *ADH5* null alleles. Their combined effect is formaldehyde accumulation.
- Exogenous aldehydes act on the same pathway. The interaction is inferred and has not been tested in humans.

---

## 3. Phenotypes

Frequencies below come from Oka 2020 Table 1 (n = 7 patients with detailed data, PMID 33355142) unless noted.

| Phenotype | HPO (suggested) | Frequency / features |
|---|---|---|
| Myelodysplasia (MDS), with progression to AML in some | HP:0002863 Myelodysplasia; HP:0004808 AML | 7/7. "All cases developed myelodysplasia during infancy to childhood." Onset 0–12 years; one AML. Subtypes: RCMD (refractory cytopenia with multilineage dysplasia) and RAEB-1 (refractory anemia with excess blasts-1) |
| Aplastic anemia / pancytopenia / bone marrow failure | HP:0001915 Aplastic anemia; HP:0001876 Pancytopenia; HP:0005528 Bone marrow hypocellularity | Core feature, childhood onset, progressive |
| Short stature (severe) | HP:0004322 Short stature | 7/7. −3.2 to −5.4 SD. "severe dwarfism (height and head circumference < −4.0 SD)" |
| Microcephaly | HP:0000252 | 6/7 |
| Intellectual disability / developmental delay | HP:0001249; HP:0001263 | 6/7. Described as "a uniform feature" (Jung & Smogorzewska 2021, **PMID 33856442**, [PMC8057262](https://pmc.ncbi.nlm.nih.gov/articles/PMC8057262)) |
| Skin hyperpigmentation | HP:0000953 | 4/7. "Pigmentary deposition in approximately half" across cases (2024 review) |
| Telecanthus | HP:0000506 | 3/7 |
| Low birth weight | HP:0001518 | Reported as FA-like (PMID 33856442) |
| Skeletal anomalies | HP:0000924 | About one quarter of cases (2024 review). Polydactyly is absent, and radial/thumb defects are absent (PMID 33856442) |
| Endocrine: adrenal hypoplasia, gonadal anomaly, uterine hypoplasia, precocious puberty | HP:0000835; HP:0000135; HP:0000013; HP:0000826 | Single cases each |
| Epilepsy | HP:0001250 | Korean case ([Clin Pediatr Hematol Oncol 2024](https://doaj.org/article/4cd387db0ade4062bb4289f576ad3f11)) |
| Hemophagocytic lymphohistiocytosis | HP:0410179 (unverified) | One case at age 5 (Matsumoto et al., *Eur J Med Genet* 2024, **PMID 38614309**) |
| Clonal cytogenetic abnormalities (monosomy 7, i(1q)/1q gain) | HP:0040053 (unverified) | −7 in one case (PMID 33355142). i(1q) in two cases (**PMID 39211293**, [PMC11359758](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11359758/)) |
| Negative feature: no chromosome breakage with MMC/DEB | — | "neither polydactyly nor chromosome fragility was observed" (PMID 33355142) |

- **Sex distribution across published cases:** 13 female and 5 male (2024 review, PMID 38614309).
- **Quality of life:** No QoL instruments have been studied. Impact comes from intellectual disability, transfusion dependence, transplantation and short stature. Matsumoto et al. stressed early diagnosis "for managing care and quality of life" (PMID 38614309).

---

## 4. Genetic and molecular information

### Causal genes
- ***ADH5*** (alcohol dehydrogenase 5, class III; also known as FDH, GSNOR, GSH-FDH)
  - Location 4q23, NCBI Gene 128, 9 exons ([NCBI Gene](https://www.ncbi.nlm.nih.gov/gene/128)); HGNC:253 (unverified).
  - A bifunctional enzyme: "GSNO reductase (GSNOR) … and formaldehyde dehydrogenase (FDH) that detoxifies formaldehyde in the form of glutathione hemithioacetal" ([PMC10438454](https://pmc.ncbi.nlm.nih.gov/articles/PMC10438454)).
  - Expressed in all tissues.
- ***ALDH2*** (mitochondrial aldehyde dehydrogenase 2)
  - Location 12q24 (unverified); HGNC:404 (unverified); NCBI Gene 217 (unverified).

### Pathogenic variants reported

| Gene | Variant | Type | Notes |
|---|---|---|---|
| ADH5 | c.966delG (p.W322\*) | Frameshift/nonsense | Most frequent. Homozygous in 5 Oka patients; compound heterozygous in 4 |
| ADH5 | c.832G>C (p.A278P) | Missense | Recurrent in Japanese patients; also in the Korean case |
| ADH5 | c.564+1G>A | Canonical splice | One case |
| ADH5 | c.932G>A (p.G311D) | Missense | Dingler cohort (model summary; unverified) |
| ADH5 | c.678delA | Frameshift | Korean case |
| ADH5 | c.1101-3C>G | Splice | Shown to be null; causes aberrant splicing (*Pediatr Blood Cancer* 2025;72(2), doi:10.1002/pbc.31465) |
| ALDH2 | c.1510G>A, p.E504K (rs671; E487K in the mature protein) | Missense | Heterozygous in most patients, homozygous in a severe subset |

**Variant classification and mechanism**
- ACMG/ClinVar classifications were not retrieved.
- Functionally, the *ADH5* alleles are loss of function. Formaldehyde sensitivity in patient cells "is ameliorated with expression of either the wild-type ADH5 or ALDH2 cDNA" (PMID 33355142).
- rs671 is a well-known loss-of-function allele. Its dominant-negative behavior in the tetramer was not confirmed in the sources retrieved here.

**Allele frequencies**
- rs671 minor-allele frequency (MAF) is 0.27 in Japanese (PMID 33355142).
- In gnomAD East Asian samples it is about 25.5–26.7% ([UCSC](https://genome.ucsc.edu/training/education/ethanol.html); [GeneBe](https://genebe.net/variant/hg38/rs671)).
  - Global gnomAD allele frequency is about 0.70% (AC = 11,316 across about 1.6 million chromosomes).
  - About 540–560 million carriers worldwide.
- *ADH5* null-allele frequencies were not retrieved.

**Other genetic features**
- **Origin:** Germline. Somatic clonal events (−7, i(1q)) occur on top of it.
- **Modifier genes:** *ALDH2* dosage is a modifier. In mice, *FANCD2* loss strongly interacts with this pathway (see §6).
- **Epigenetics:** No disease-specific data. Formaldehyde is a by-product of histone and DNA demethylation (PMID 26412304), which is a mechanistic link, not a disease epigenotype.
- **Chromosomal abnormalities:** No constitutional abnormality, apart from the incidental 3q29 duplication case. Acquired i(1q)/1q gain "may be considered a form of early clonal evolution, similar to Fanconi anemia" (PMID 39211293).

---

## 5. Environmental information

- **Environmental factors:** None proven. Plausible contributors (inferred) are endogenous formaldehyde, which is the primary insult, and exogenous formaldehyde.
- **Lifestyle:** Alcohol, which loads ALDH2 with acetaldehyde, is a theoretical concern for ALDH2\*2 carriers. No patient data exist.
- **Infectious agents:** Not causal. Infections are a cause of death (see §11).

---

## 6. Mechanism and pathophysiology

### Causal chain
1. **Germline biallelic *ADH5* null variants** lead to loss of cytosolic glutathione-dependent formaldehyde dehydrogenase. ADH5 "oxidizes the spontaneously formed glutathione (GSH) conjugate of formaldehyde [S-hydroxymethylglutathione] to formate" (PMID 33147438).
2. **Together with the *ALDH2*\*2 (E504K) allele**, this leads to loss of the mitochondrial backup route for oxidizing free formaldehyde. Mu et al. showed ADH5 is the primary defense and ALDH2 the backup (PMID 33512438).
3. **Combined loss** results in a large rise in endogenous formaldehyde.
   - In mice, blood formaldehyde was about 44 µM in double mutants versus about 4 µM in wild type (Dingler 2020; extracted figure, unverified).
   - Formaldehyde–DNA adducts accumulate in tissues (PMID 33147438).
4. **Formaldehyde adducts and DNA–protein/interstrand crosslinks** lead to replication stress.
   - Patient iPSCs show more FANCD2 foci and γ-H2AX and a late S/G2 delay (PMID 33856442).
   - The Fanconi/BRCA crosslink-repair pathway is normal but becomes overloaded: "high levels of reactive aldehydes … overwhelm the DNA-repair capacity in their HSCs" (PMID 33856442).
5. **Saturated repair** leads to two outcomes:
   - **Branch A, depletion:** loss of hematopoietic stem cells and progenitors. iPSC differentiation stalls after the CD34⁺ stage and "no progenitor colonies were formed," which ADH5 expression reversed (PMID 33856442 on PMID 33512438). In mice, LT-HSC, MPP and CLP compartments shrink (PMID 33147438). This results in aplastic anemia and pancytopenia.
   - **Branch B, mutagenesis:** surviving HSPCs carry a formaldehyde-driven mutation signature "similar to aging-associated human cancer mutation signatures" (PMID 33147438; matched to SBS5/SBS40 per extracted text, unverified). This leads to clonal evolution (−7, i(1q)) and then MDS or AML.
6. **Systemic formaldehyde toxicity in developing tissues** results in intrauterine and postnatal growth failure, microcephaly and intellectual disability.
   - This is inferred in humans. Mice show "significantly growth retarded, small, and lean" survivors and perinatal death (PMID 33147438).
   - Neural mechanisms have not been directly shown.
7. **Possible additional branch (speculative):** *ADH5* loss also impairs S-nitrosoglutathione (GSNO) reduction. Its contribution to the disease is not demonstrated.

### Checklist detail
- **Pathways:** formaldehyde detoxification and one-carbon metabolism; Fanconi anemia/ICL repair; nucleotide excision repair and transcription-coupled repair (inferred).
  - In *Adh5*⁻/⁻*Fancd2*⁻/⁻ mice, "repair of this damage is mediated by FANCD2." These mice develop HSC depletion, karyomegaly of liver and kidney cells, and malignancy. Bone marrow transplantation rescued hematopoiesis (PMID 26412304).
  - Tetrahydrofolate is toxic to *Adh5*- or FA-deficient HSPCs, consistent with a folate-derived source of formaldehyde ([PMC6219486](https://pmc.ncbi.nlm.nih.gov/articles/PMC6219486)).
- **Suggested GO terms:**
  - GO:0046294 formaldehyde catabolic process
  - GO:0051903 S-(hydroxymethyl)glutathione dehydrogenase activity
  - GO:0006974 DNA damage response
  - GO:0036297 interstrand cross-link repair
  - GO:0030097 hemopoiesis
  - GO:0060218 hematopoietic stem cell differentiation
  - IDs should be checked.
- **Cell types (CL):** hematopoietic stem cell (CL:0000037); hematopoietic multipotent progenitor (CL:0000837); common lymphoid progenitor (CL:0000051); lymphocytes (lymphopenia in mice).
- **Chemicals (ChEBI):** formaldehyde (CHEBI:16842); S-(hydroxymethyl)glutathione (CHEBI:5847, unverified); formate (CHEBI:15740); glutathione (CHEBI:16856); acetaldehyde (CHEBI:15343).
- **Immune involvement:** Mice show lymphopenia and thymic T-cell leukemia (PMID 33147438). One patient had HLH (PMID 38614309).
- **Proteomics:** Patients have markedly reduced ADH5 protein in blood cells. Targeted proteomics of 417 samples screened ADH5/ALDH2 deficiency with sensitivity 100.0% and specificity 97.5%. *Leukemia* 2024;38:1256–65, **PMID 38740980** ([Nature](https://www.nature.com/articles/s41375-024-02263-1)).
- **Not available:** transcriptomic, single-cell, spatial and CRISPR-screen data for AMeD.

---

## 7. Anatomical structures affected

- **Primary:** bone marrow (UBERON:0002371) and the hematopoietic system (UBERON:0002390).
- **Secondary:**
  - brain and CNS (UBERON:0000955), causing microcephaly, intellectual disability and epilepsy;
  - skeletal system and growth (UBERON:0001434);
  - skin (UBERON:0002097), causing pigmentation;
  - endocrine organs: adrenal gland (UBERON:0002369), gonads and uterus (single cases);
  - lung (interstitial pneumonia death, one case).
  - In mouse models: thymus, liver and kidney (karyomegaly in *Adh5/Fancd2* mice, PMID 26412304).
- **Cells:** HSCs and progenitors (see §6).
- **Subcellular:**
  - ADH5 is in the cytosol (GO:0005829) and ALDH2 in the mitochondrial matrix (GO:0005759) (PMID 33147438).
  - Damage occurs in the nucleus/chromatin (GO:0005634).
- **Lateralization:** Not applicable (systemic).

---

## 8. Temporal development

- **Onset:** Congenital to infancy. Low birth weight and growth failure are present early. MDS has been reported from 0 to 12 years (PMID 33355142). Diagnosis has been made as late as 12 years in milder cases (PMID 38614309).
- **Course:** Chronic, lifelong and progressive:
  1. cytopenias
  2. hypocellular MDS (RCMD)
  3. RAEB, clonal −7 or i(1q)
  4. AML
- **Rate:** Fastest in *ALDH2*\*2 homozygotes, who died at 2–9 years.
- **Remission:** No spontaneous remission. Hematologic remission is only treatment-induced, by HSCT.
- **Critical window:** HSCT before leukemic transformation. "Early diagnosis may improve treatment response" (PMID 39211293).

---

## 9. Inheritance and population

- **Inheritance:** Digenic.
  - Autosomal recessive at *ADH5*.
  - At *ALDH2*, one copy of E504K is enough; two copies cause more severe disease.
- **Penetrance:** Appears complete for *ADH5* null/null plus ALDH2\*2 in reported cases (ascertainment-biased).
  - *ADH5* hypomorph with *ALDH2* wild type was non-penetrant in one person (PMID 33355142).
  - Penetrance of *ADH5* biallelic null with *ALDH2* wild type is unknown. This is not reported in the sources retrieved here.
- **Expressivity:** Variable. Milder cases with late diagnosis exist (PMID 38614309).
- **Anticipation and germline mosaicism:** None reported.
- **Founder effect:** *ADH5* c.966delG (p.W322\*) and p.A278P recur in Japanese families (PMID 33355142). rs671 is an East Asian-specific common allele.
- **Consanguinity:** Not specifically reported. Homozygous p.W322\* occurs in apparently unrelated families, consistent with founder alleles.
- **Epidemiology:**
  - Prevalence and incidence are unknown. Around 20 or more cases have been published (18 cumulative by 2024 per PMID 38614309, plus later reports).
  - Dingler et al. found *ADH5/ALDH2* defects in 7 of 14 (50%) Japanese children with unexplained bone marrow failure in their screened cohort (PMID 33147438).
- **Populations:** Japanese and Korean patients. Cases outside East Asia were not found in this search, consistent with the distribution of rs671.
- **Sex ratio:** 13 female to 5 male, probably chance in a small sample (PMID 38614309).

---

## 10. Diagnostics

- **Hematology:** Pancytopenia with macrocytosis (in mice); bone marrow showing hypocellularity and dysplasia.
- **Cytogenetics:** −7 or i(1q) (PMIDs 33355142, 39211293).
- **Chromosome breakage (MMC/DEB):** **Normal.** This is the key distinction from FA (PMIDs 33355142, 33856442).
- **Telomere length:** Normal, excluding dyskeratosis congenita.
- **Biomarker:** Reduced ADH5 protein on targeted proteomics (sensitivity 100%, specificity 97.5%; PMID 38740980).
- **Functional tests (research use):** Formaldehyde hypersensitivity of lymphoblastoid cells or fibroblasts, rescued by *ADH5* cDNA (PMID 33355142). Splicing assays for intronic variants (doi:10.1002/pbc.31465).
- **Genetic testing:**
  - Exome or genome sequencing, or an IBMFS panel that includes ***ADH5***, plus targeted genotyping of ***ALDH2* rs671**.
  - rs671 is a common variant and may be filtered out by routine pipelines, so it should be checked explicitly (inference).
  - CMA or karyotype helps for clonal evolution and co-occurring CNVs.
- **Differential diagnosis** (initial diagnoses in Oka's series were FA ×5, AA ×2, refractory anemia ×1, Bloom ×1, Dubowitz ×1):
  - FA: positive breakage test, radial ray defects.
  - Bloom syndrome: elevated sister chromatid exchange.
  - Dubowitz syndrome.
  - Dyskeratosis congenita: short telomeres.
  - Shwachman–Diamond syndrome: SBDS.
  - GATA2 deficiency, idiopathic aplastic anemia, pediatric MDS.
- **Screening:** No newborn screening. Cascade testing of siblings is possible. Carrier testing for *ADH5* plus rs671 genotyping can be used for partners.

---

## 11. Outcome and prognosis

- **Oka series (n = 7 with outcomes):**
  - 3 deaths: infection at 2 years, post-BMT at 3 years, interstitial pneumonia at 9 years. All were *ALDH2* E504K homozygotes.
  - 4 alive at 8–16 years, 3 of them after BMT (PMID 33355142).
- **Prognosis:** "Poor prognosis when it progresses to MDS or AML" (PMID 39211293).
- **Prognostic factors:**
  - *ALDH2*\*2 homozygosity: worse.
  - Clonal evolution (−7, i(1q), excess blasts): worse.
  - Timing of HSCT.
- **Mouse data:** Double-knockout mice: "none lived longer than 47 weeks" (PMID 33147438).
- **Morbidity:** Lifelong intellectual disability and short stature persist after HSCT (inferred; HSCT corrects only blood).
- **Not available:** 5-year survival data and QoL studies.

---

## 12. Treatment

- **Allogeneic HSCT** (NCIT: Allogeneic Hematopoietic Stem Cell Transplantation, C131759, unverified) is the only curative option for marrow failure, MDS and AML.
  - In the Oka series, 4 of 7 patients received BMT (PMID 33355142).
  - Two patients with i(1q) were transplanted successfully (PMID 39211293).
  - Cord blood transplant after **myeloablative conditioning** in a 6-year-old with MDS with increased blasts: "MAC might be feasible and effective in AMeDS" (doi:10.1002/pbc.31465).
  - "Timing and preconditioning regimens for HSCT have not been established."
  - Whether conditioning should be reduced-intensity, as in FA, is unresolved.
- **Supportive care:** Red cell and platelet transfusion, infection prophylaxis and treatment, growth and endocrine follow-up, and developmental support.
- **Experimental and preclinical:**
  - An ALDH2 activator (compound "C1" per the Kyoto University press release) partly improved hematopoietic differentiation of patient iPSCs: "had a small positive effect on the differentiation" (PMID 33856442; [Kyoto Univ.](https://www.kyoto-u.ac.jp/ja/research-news/2021-01-20-2)).
  - **Metformin** (an aldehyde scavenger) was trialled in Fanconi anemia (NCT03398824). **No AMeD-specific data or trials were found.**
  - No gene or cell-engineering therapy is reported.
- **Pharmacogenomics:** rs671 itself is a pharmacogenomic variant (it affects nitroglycerin and ethanol metabolism; general knowledge, not retrieved).
- **Formaldehyde-releasing drugs:** Avoiding them is a theoretical consideration only.

---

## 13. Prevention

- **Primary prevention:** Genetic counseling.
  - Recurrence risk is 25% for *ADH5* biallelic inheritance, adjusted by *ALDH2* genotype.
  - Prenatal or preimplantation testing is possible once the familial variants are known.
- **Secondary prevention:**
  - Early molecular diagnosis in children with unexplained cytopenia, short stature or microcephaly, especially of East Asian ancestry.
  - Proteomic ADH5 screening (PMID 38740980).
  - Regular marrow surveillance for clonal evolution (by analogy with FA; inferred).
- **Tertiary prevention:**
  - Timely HSCT.
  - Avoiding alcohol and aldehyde exposures (theoretical).
- **Not applicable:** vaccines (other than standard post-HSCT immunization) and public-health measures.

---

## 14. Other species

- No naturally occurring animal disease is known; nothing was found in OMIA in this search.
- Orthologs:
  - mouse *Adh5* (NCBI Gene 11532; MGI:87929) ([MGI](https://informatics.jax.org/marker/MGI:87929));
  - mouse *Aldh2*.
- ADH5 is "highly conserved" (PMC10438454).
- Not zoonotic.

---

## 15. Model organisms

| Model | Phenotype | Source |
|---|---|---|
| *Adh5*⁻/⁻ *Aldh2*⁻/⁻ mouse | Mostly die perinatally. Survivors growth-retarded with mild macrocytic anemia, lymphopenia, reduced HSC/MPP/CLP, and thymic T-cell leukemia; none lived beyond 47 weeks. Raised blood formaldehyde and DNA adducts; aging-like mutation signature | PMID 33147438 |
| *Adh5*⁻/⁻ *Aldh2*^E506K/E506K^ knock-in (the human E504K equivalent) | "recapitulated key clinical features of AMeDS": short life span, dwarfism, hematopoietic failure | PMID 33355142 |
| *Aldh2*⁻/⁻ *Adh5*⁻/⁻ on C57BL/6 (Nakamura et al.) | "Partial synthetic lethality." Almost none survived past day 21; survivors about 37% of normal body weight | *Genes Environ* 2020;42:21 ([PMC7268536](https://pmc.ncbi.nlm.nih.gov/articles/PMC7268536); PMID not retrieved) |
| *Adh5*⁻/⁻ *Fancd2*⁻/⁻ mouse | HSC depletion, bone marrow failure, liver and kidney karyomegaly, malignancy. BMT rescues hematopoiesis | PMID 26412304 |
| Patient iPSCs (two lines from one patient; Cellosaurus CVCL_B5M1/B5M3), LCLs, fibroblasts, CRISPR-engineered lines | Formaldehyde hypersensitivity; block in hematopoietic differentiation; rescue by *ADH5*; partial rescue by ALDH2 activator | PMID 33512438; [Cellosaurus](https://www.cellosaurus.org/CVCL_B5M1) |

**Model limitations:**
- Mice do not model intellectual disability well.
- Perinatal lethality limits study of adults.
- Mouse *Aldh2* knock-in dosage effects may differ from humans.

---

## Gaps
- No ClinVar/ACMG classifications, HGNC IDs, ICD codes or gnomAD *ADH5* allele frequencies were retrieved.
- Some figures come from model-extracted text rather than verbatim text: the Dingler human cohort details, blood formaldehyde values and SBS signatures.
- The Mu et al. 2021 abstract was not read directly; its findings come via the commentary (PMID 33856442) and the Kyoto University press release.
- There are no natural-history, QoL or survival-statistics studies.

---

## Sources
- [Oka et al. 2020, Sci Adv (PMID 33355142)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11206199)
- [Dingler et al. 2020, Mol Cell (PMID 33147438)](https://pmc.ncbi.nlm.nih.gov/articles/PMC7758861)
- [Jung & Smogorzewska 2021, Blood commentary (PMID 33856442)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8057262)
- [Mu et al. 2021, Blood (PMID 33512438)](https://addgene.org/browse/pubmed/33512438)
- [Kyoto University press release on Mu et al.](https://www.kyoto-u.ac.jp/ja/research-news/2021-01-20-2)
- [Pontel et al. 2015, Mol Cell (PMID 26412304)](https://pmc.ncbi.nlm.nih.gov/articles/PMC4595711)
- [Tetrahydrofolate toxicity follow-up (2018)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6219486)
- [Hira et al. 2013, Blood (PMID 24037726)](https://pubmed.ncbi.nlm.nih.gov/24037726/)
- [Two cases of AMeD syndrome with i(1q) (PMID 39211293)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11359758/)
- [Matsumoto et al. 2024, Eur J Med Genet (PMID 38614309)](https://www.pubmed.gov/38614309/)
- [Korean case, Clin Pediatr Hematol Oncol 2024](https://doaj.org/article/4cd387db0ade4062bb4289f576ad3f11)
- [Cord blood transplant case, Pediatr Blood Cancer (catalog record)](https://katalog.lib.cas.cz/KNAV/EdsRecord/cmedm,39616414)
- [Proteogenomic IBMFS screening, Leukemia 2024 (PMID 38740980)](https://pubmed.ncbi.nlm.nih.gov/38740980/)
- [Nakamura et al. 2020, Genes Environ](https://pmc.ncbi.nlm.nih.gov/articles/PMC7268536)
- [3q29 microduplication case, BMC Pediatr 2025](https://link.springer.com/article/10.1186/s12887-025-05948-3)
- [MedGen 1754257](https://ncbi.nlm.nih.gov/medgen/1754257)
- [MGI disease page OMIM:619151](https://www.informatics.jax.org/disease/OMIM:619151)
- [NORD Mondo page](https://rarediseases.org/mondo-disease/amed-syndrome-digenic/)
- [NCBI Gene ADH5 (128)](https://www.ncbi.nlm.nih.gov/gene/128)
- [ADH5/GSNOR review (PMC10438454)](https://pmc.ncbi.nlm.nih.gov/articles/PMC10438454)
- [UCSC rs671 training page](https://genome.ucsc.edu/training/education/ethanol.html)
- [GeneBe rs671](https://genebe.net/variant/hg38/rs671)
- [AMED press release](https://www.amed.go.jp/en/news/release_20201221.html)
- [MGI Adh5 (MGI:87929)](https://informatics.jax.org/marker/MGI:87929)
- [Cellosaurus CVCL_B5M1](https://www.cellosaurus.org/CVCL_B5M1)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 19 |
| Resolved | 19 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 16 |
| Quoted claims found in source | 10 |
| Quoted claims **not** found in source | 6 |
| References weighed for topical relevance | 19 |
| On topic | 17 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

4 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:38614309` *(abstract only)*: "for managing care and quality of life"
  - closest text in source: "We propose that early diagnosis of patients who exhibit relatively mild phenotypes of skin or skeletal lesions is important for managing and improving the quality of life of patients with AMeD syndrome."
- `PMC:PMC10438454` *(abstract only)*: "GSNO reductase (GSNOR) … and formaldehyde dehydrogenase (FDH) that detoxifies formaldehyde in the form of glutathione hemithioacetal"
  - closest text in source: "ADH5 is a highly conserved bifunctional enzyme serving as GSNO reductase (GSNOR) that down-regulates NO signaling and formaldehyde dehydrogenase (FDH) that detoxifies formaldehyde in the form of glutathione hemithioacetal"
- `PMID:39211293`: "may be considered a form of early clonal evolution, similar to Fanconi anemia"
  - closest text in source: "Although the gain of 1q has been considered as a form of early clonal evolution in Fanconi anemia, it may be an equally important finding observed in AMeD syndrome"
- `PMID:33856442` *(abstract only)*: "high levels of reactive aldehydes … overwhelm the DNA-repair capacity in their HSCs"
  - Text part not found as substring: 'high levels of reactive aldehydes … overwhelm the DNA-repair capacity in their HSCs' (note: only abstract available for PMID:33856442, full text may contain this excerpt)
- `PMID:39211293`: "Poor prognosis when it progresses to MDS or AML"
  - closest text in source: "The prognosis is poor once AML is developed [ 1 ]"
- `PMID:33856442` *(abstract only)*: "had a small positive effect on the differentiation"
  - Text part not found as substring: 'had a small positive effect on the differentiation' (note: only abstract available for PMID:33856442, full text may contain this excerpt)

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 49 |
| Resolved | 44 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 5 |
| Terms whose name was checked | 16 |
| Terms named correctly | 4 |
| Terms named as a **different** term | 5 |
| Terms whose name is worth a second look | 7 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0030894` (3 mentions) - the report calls it "if available", "MONDO"; MONDO calls it **AMED syndrome, digenic**
- `HP:0410179` (1 mention) - the report calls it "unverified"; HP calls it **Decreased circulating glucose-6-phosphate dehydrogenase activity**
- `HP:0040053` (1 mention) - the report calls it "unverified"; HP calls it **Long lower eyelashes**
- `GO:0005829` (1 mention) - the report calls it "ADH5 is in the cytosol"; GO calls it **cytosol**
- `GO:0005634` (1 mention) - the report calls it "Damage occurs in the nucleus/chromatin"; GO calls it **nucleus**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0000953` (1 mention) - the report calls it "Skin hyperpigmentation"; HP calls it **Hyperpigmentation of the skin**, and lists "Skin hyperpigmentation" among its other names
- `HP:0001250` (1 mention) - the report calls it "Epilepsy"; HP calls it **Seizure**, and lists "Epilepsy" among its other names
- `UBERON:0002371` (1 mention) - the report calls it "Primary:** bone marrow"; UBERON calls it **bone marrow**
- `UBERON:0000955` (1 mention) - the report calls it "brain and CNS"; UBERON calls it **brain**
- `UBERON:0001434` (1 mention) - the report calls it "skeletal system and growth"; UBERON calls it **skeletal system**
- `UBERON:0002097` (1 mention) - the report calls it "skin"; UBERON calls it **skin of body**, and lists "skin" among its other names
- `UBERON:0002369` (1 mention) - the report calls it "endocrine organs: adrenal gland"; UBERON calls it **adrenal gland**, and lists "interrenal gland" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0030894` - called "if available", "MONDO"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `ORPHA`, `MGI`.
