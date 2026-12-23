---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-23T22:27:27.361955'
end_time: '2026-12-23T22:41:51.839559'
duration_seconds: 864.48
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Traboulsi Syndrome
  mondo_id: MONDO:0011106
  category: Mendelian
  causal_genes: ASPH
  omim_id: OMIM:601552
  synonyms: FDLAB syndrome; facial dysmorphism-lens dislocation-anterior segment abnormalities-nontraumatic
    conjunctive cysts syndrome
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
  web_search_requests: 6
  num_turns: 1
  total_cost_usd: 3.6546673199999993
  session_id: ff2f7770-8a61-4e69-b94d-b0654475ed49
  stop_reason: end_turn
  tool_calls: 123
  retrieval_calls: 123
  assistant_text_blocks: 30
citation_count: 13
reference_validation:
  total_references: 27
  verified: 23
  not_found: 4
  unverifiable: 0
  confabulation_rate: 0.148
  quotes_checked: 3
  quotes_valid: 3
  relevance_assessed: 23
  on_topic: 18
  unresolved_references:
  - DOI:10.1016/j.ajhg.2014.04.002
  - DOI:10.1002/mgg3.1553
  - DOI:10.1080/13816810.2021.1923039
  - DOI:10.1080/13816810.2026.2635608
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 57
  verified: 45
  not_found: 0
  obsolete: 1
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 43
  labels_matching: 43
  obsolete_terms:
  - term_id: GO:0018193
    ontology_label: obsolete peptidyl-amino acid modification
  not_configured: 10
  not_configured_terms:
  - EXT_ID:41354343
  - EXT_ID:41871893
  - EXT_ID:38788814
  - EXT_ID:39336711
  - EXT_ID:35918038
  - EXT_ID:33251883
  - EXT_ID:37133842
  - EXT_ID:32174599
  - EXT_ID:24768550
  - OMIM:601552
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Traboulsi Syndrome
- **MONDO ID:** MONDO:0011106 (if available)
- **Causal gene(s):** ASPH
- **OMIM:** OMIM:601552
- **Synonyms:** FDLAB syndrome; facial dysmorphism-lens dislocation-anterior segment abnormalities-nontraumatic conjunctive cysts syndrome
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Traboulsi Syndrome** covering all of the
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

I'll research Traboulsi Syndrome systematically. Let me start with the core identifiers and foundational literature.

Let me retrieve the key primary sources in detail.

The fetches hit bot checks and proxy refusals. Let me check the proxy README for the recommended approach.

Let me try NCBI E-utilities and Europe PMC APIs, which are built for programmatic access.

Bash needs approval. Let me try the web-fetch agent on Europe PMC, which typically serves content to automated clients.

The Europe PMC REST API works well. Let me get full abstracts for the key papers and look up ontology terms and HPO annotations in parallel.

## PMID report (REST core format)

**Copyright limit:** Every record came from a non-preapproved source, so I cannot reproduce full abstracts verbatim. Below are complete paraphrases of each abstract, with exact quotes kept under 125 characters. Numbers, variant nomenclature, and counts are given exactly. For full wording, use the DOIs.

**PMID 24768550** was fetched earlier and is not re-fetched here. The abstract does not give c./p. nomenclature or a family count. It states only two homozygous mutations, one truncating and one missense, in "the affected families" (plural, consanguineous). The mouse finding is that Asph-knockout mice had a foreshortened snout, which the authors link to the human facial features.

### 1. PMID 41354343 (Hou et al. 2026)
- **Title:** "Structural and functional consequences of aspartate/asparagine-β-hydroxylase variants causing Traboulsi syndrome."
- **Authors:** Hou CX, Brasnett A, Rabe P, Schofield CJ, Brewitz L
- **Journal:** J Biol Chem, 2026 Feb; vol 302(2), article 111008
- **DOI:** 10.1016/j.jbc.2025.111008 · **PMCID:** PMC12816917 (open access, CC BY)
- **Variants studied:** R688Q, R735Q, R735W (the abstract calls these "clinically observed Traboulsi syndrome-associated" variants).
- **Enzyme activity:** Pathogenic active-site substitutions "substantially reduce, though do not ablate" EGF-domain hydroxylase activity compared with wild-type AspH.
- **Structure:** Crystal structures show the overall AspH fold is conserved. The preferred conformations of 2-oxoglutarate (2OG) bound to R735Q and R735W differ from wild-type.
- **Cosubstrates:** Screening of 2OG substitutes found that certain 2-oxoacids, "including naturally present metabolites," show enhanced catalytic efficiency for the variants compared with 2OG.
- **Therapeutic claim:** The authors propose rescue of impaired variant activity with 2-oxoacids or their precursors, as "proof of principle."
- **Not in the abstract:** Thermal stability, ER localization, a specific EGF-domain substrate list, and any FBN1 or Marfan mechanism. Marfan syndrome appears only as a keyword.
- **Patients/families:** None. This is a biochemical and structural study.

### 2. PMID 41871893 (Velamala et al. 2026)
- **Title:** "ASPH-related ectopia lentis revisited: genetic variability, clinical diversity, and evolving therapeutic approaches." (The HTML tags are stripped here.)
- **Authors:** Velamala IP, Verma A, Narula R, Chattannavar G, Senthil S
- **Journal:** Ophthalmic Genet, 2026 Aug; vol 47(4), pp 372-379
- **DOI:** 10.1080/13816810.2026.2635608
- **Design:** Seven unrelated individuals (14 eyes), with detailed ocular and systemic evaluation and whole-exome sequencing.
- **Demographics:** Mean age at presentation 22 years. Parental consanguinity in three individuals.
- **Phenotype:** All seven had progressive high myopia, ectopia lentis, and characteristic facial dysmorphism.
- **Lens and sclera:** Lens subluxation superior or superonasal in 11 of 14 eyes (78%), and posteriorly dislocated in 3 eyes (22%). Scleral thinning in 6 eyes (43%). One eye (7%) had a spontaneous filtering bleb.
- **Glaucoma:** Diagnosed in 7 of 14 eyes (50%). This is an eye count, not a patient count.
- **Surgery:** Lensectomy in 8 eyes (57%): 5 by clear corneal approach and 3 by pars plana lensectomy. Postoperative filtering blebs with hypotony developed in 2 of the 3 PPL eyes, and in none after clear corneal approach.
- **Cardiac:** Abnormalities in 5 of 7 individuals (71%). The abstract does not describe the types.
- **Genetics:** All individuals had biallelic pathogenic ASPH variants. Two variants were novel. No nomenclature is given in the abstract.
- **Management recommendations:** Early lensectomy through a clear corneal approach "minimizes scleral complications." Scleral surgery worsens filtering blebs. Cardiovascular involvement "necessitates regular systemic monitoring."

### 3. PMID 38788814 (Chen et al. 2024)
- **Title:** "Genotype-phenotype profile of global ASPH-associated ectopia lentis and clinical findings from a Chinese cohort."
- **Authors:** Chen ZX, Jia WN, Sun Y, Jiang YX
- **Journal:** Gene, 2024 Oct; vol 925, article 148600
- **DOI:** 10.1016/j.gene.2024.148600
- **Variants:** Novel missense c.2075G>A (p.G692D). Recurrent nonsense c.1126C>G (p.R376*). Both were found in two pedigrees from a Chinese ectopia lentis cohort.
- **Probands:** Both were 5-year-old boys with facial dysmorphism and bilateral anteriorly dislocated lenses.
- **Other ocular findings:** Microspherophakia, shallow anterior chamber, and narrow angle. No filtering blebs.
- **Cardiac:** "No cardiac involvements" were identified in these two probands. The genotype-phenotype analysis across the literature reports that "patients with cardiac involvements all harbored biallelic truncation variants." The abstract gives no count or percentage of cardiac cases.
- **Epidemiology:** The genotype-phenotype profile is "poorly understood due to the rarity of the condition." No case count is given.
- **Mechanism:** Single-cell RNA-seq shows ASPH co-expressed with FBN1, FBN2, and LTBP2 in non-pigmented ciliary epithelium. Modeling suggests p.G692D increases affinity for the cbEGF-like domain and destabilizes the calcium-binding motif.

### 4. PMID 39336711 (Ibarra-Ramírez et al. 2024)
- **Title:** "A New Case Report of Traboulsi Syndrome: A Literature Review and Insights Into Genotype-Phenotype Correlations."
- **Authors:** Ibarra-Ramírez M, Campos-Acevedo LD, Valenzuela-Lopez A, López-Villanueva LA, Fernandez-de-Luna M, Mohamed-Noriega J
- **Journal:** Genes (Basel), 2024 Aug; vol 15(9), article 1120
- **DOI:** 10.3390/genes15091120 · **PMCID:** PMC11431244 (CC BY)
- **Patient:** One 21-year-old Mexican male. Right-eye trauma while playing soccer.
- **Ocular:** Right-eye lens subluxation into the anterior chamber, with signs of a prior acute angle closure. Left-eye posterior and inferior subluxation with sectoral iris atrophy.
- **Variants:** NM_004318.3:c.1892G>A, p.Trp631* (pathogenic). Deletion of exons 20-21 (novel, likely pathogenic).
- **Phenotype:** Lens subluxation and dysmorphic facial features. No spontaneous filtering blebs, which the authors relate to variant type.
- **Firsts:** The first Traboulsi case reported in the Mexican population.
- **Not in the abstract:** Cardiac findings, literature case counts, and epidemiology figures.

### 5. PMID 35918038 (Jones et al. 2022)
- **Title:** "Traboulsi syndrome caused by mutations in ASPH: An autosomal recessive disorder with overlapping features of Marfan syndrome."
- **Authors:** Jones G, Johnson K, Eason J, Hamilton M, Osio D, Kanani F, Baptista J, Suri M
- **Journal:** Eur J Med Genet, 2022 Oct; vol 65(10), article 104572
- **DOI:** 10.1016/j.ejmg.2022.104572
- **Cohort:** "We report seven further individuals from six unrelated families."
- **Phenotype:** Dislocated lenses, anterior segment abnormalities, and non-traumatic conjunctival cysts in some. Facial features include a flattened malar region and convex nasal ridge. Skeletal features were seen but "not consistent."
- **Cardiac and aortic:** Five individuals had aortic root dilatation, with childhood onset in some. One patient underwent aortic root repair at age 47 for severe aortic regurgitation and root dilatation. The abstract recommends: "We strongly recommend echocardiography surveillance for patients with Traboulsi syndrome."
- **Other:** Inguinal hernias were "commonly reported." One patient had mild factor VII deficiency.
- **Marfan link:** ASPH hydroxylates EGF-domain proteins, including coagulation factors and FBN1. The authors propose this explains the overlap with Marfan syndrome, and they call Traboulsi syndrome "an important differential diagnosis."
- **Variants:** None are named in the abstract.
- **Epidemiology:** The abstract gives no prevalence figure.

### 6. PMID 33251883 (Senthil et al. 2021)
- **Title:** "A novel mutation in the aspartate beta-hydroxylase (ASPH) gene is associated with a rare form of Traboulsi syndrome."
- **Authors:** Senthil S, Sharma S, Vishwakarma S, Kaur I
- **Journal:** Ophthalmic Genet, 2021 Feb; vol 42(1), pp 28-34
- **DOI:** 10.1080/13816810.2020.1836659
- **Patients:** Three clinically diagnosed patients, all with classical ocular and facial dysmorphic features. Two also had cardiac problems. The study used 350 controls.
- **Variants:** A novel homozygous c.1853T>A in exon 21, a nonsense variant found in two patients. It causes premature truncation to a 543-amino-acid protein. The third patient had a known pathogenic variant in exon 25, which the abstract does not name.
- **Novelty:** The exon 21 variant is absent from ExAC, dbSNP, and 1000 Genomes.
- **Cardiac:** Both patients with the novel variant had cardiac dysfunction. In silico analysis predicts an effect on calcium-binding activity, which the authors suggest explains the cardiac involvement.
- **Glaucoma and blebs:** The abstract does not report glaucoma or filtering-bleb results, though glaucoma appears as a keyword.
- **Rarity:** "Traboulsi syndrome is a rare autosomal recessive genetic disorder." No case count is given.

### 7. PMID 37133842 (Lima et al. 2023)
- **Title:** "Traboulsi syndrome without features of Marfan syndrome caused by a novel homozygous ASPH variant associated with a heterozygous FBN1 variant."
- **Authors:** Lima FL, Cronemberger S, Albuquerque ALB, Barbosa LF, Cunha FR, Veloso AW, Diniz-Filho A, Friedman E, De Marco L
- **Journal:** Ophthalmic Genet, 2023 Aug; vol 44(4), pp 366-370
- **DOI:** 10.1080/13816810.2023.2206888
- **Patient:** One 18-year-old Brazilian woman. The abstract does not state a family count.
- **Ocular:** High myopia (spherical equivalent -9.50 D right, -9.25 D left). Best-corrected acuity 20/60 right and 20/30 left. Superior-temporal cystic lesion (right) and nasal lesion (left). Flat anterior chamber with the lens touching the corneal endothelium on the right. Cup/disc ratio 0.7 suggesting glaucoma. IOP 10 mmHg in both eyes without medication.
- **Variants:** A novel splice-affecting homozygous pathogenic ASPH variant, c.1765-1G>A. A heterozygous FBN1 variant of uncertain significance, c.6832C>T.
- **Systemic workup:** Chest X-ray, echocardiogram, and abdominal ultrasound were done, but the abstract reports no results.
- **Marfan discussion:** The title asserts the absence of Marfan features. The abstract does not discuss Marfan criteria beyond that.

### 8. PMID 32174599 (Shanmugam et al. 2020)
- **Title:** "Recurrent unintentional filtering blebs after vitrectomy: A case report."
- **Authors:** Shanmugam PM, Sagar P, Konana VK, Simakurthy S, Ramanjulu R, Sheemar A, Divyansh Mishra KC
- **Journal:** Indian J Ophthalmol, 2020 Apr; vol 68(4), pp 660-662
- **DOI:** 10.4103/ijo.ijo_1249_19 · **PMCID:** PMC7210861 (CC BY-NC-SA)
- **Patient:** One woman. Lensectomy for microspherophakia, then pars plana vitrectomy for retinal detachment in the left eye. She developed recurrent filtering blebs at the sclerotomy sites.
- **Management:** Blebs were managed by suturing the sclerotomies.
- **Variant:** ASPH p.Arg688Gln only. No c. notation is given. The abstract says it was "not known to be associated with Traboulsi syndrome" but "it would be possible that p.Arg688Gln is a pathogenic variant."
- **Cross-reference:** The 2026 Hou paper lists R688Q as a clinically observed Traboulsi variant. The 2026 Alhemidan paper (c.2062C>T, p.(Arg688*)) changes the same residue by a different mutation.

### Verification notes
- Items from the earlier search summary are now verified. Jones 2022 is seven individuals from six families. Senthil 2021 is three patients, not three probands. The Lima and Shanmugam entries match.
- Europe PMC lists Lei 2021 (PMID 33217155) as 2021 Jan, with an e-pub of 2020-11-20. The earlier "2020" in the request refers to the online date.
- Lei 2021's abstract says Traboulsi syndrome "was only reported in 18 individuals to date," which is the only prevalence-type statement among the abstracts I read.

### URLs read (all REST core format, HTTP 200)
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:41354343&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:41871893&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:38788814&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:39336711&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:35918038&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:33251883&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:37133842&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:32174599&resultType=core&format=json
- Earlier, for PMID 24768550: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:24768550&resultType=core&format=json

I'll query the OLS4 and HPO REST APIs directly with curl. Let me start with several ontology groups in parallel.

Excellent detail. Let me get the comprehensive variant/patient table from the open-access 2024 review and the original 2014 variant nomenclature while the ontology agent runs.

Bash is denied. Let me use the WebFetch tool instead.

WebFetch is available. I'll query each term's OLS4 JSON endpoint. Starting with UBERON anatomy terms in parallel.

UBERON done. Now CL, GO, CHEBI, and HGNC/MONDO in parallel.

## Results

Ibarra-Ramírez full text was read partially. Patel full text failed with HTTP 500.

**Copyright limit:** Both sources are non-preapproved, so quotes are kept under 125 characters and the rest is paraphrased.

### 1. PMC11431244 (Ibarra-Ramírez 2024, Genes)

**Read coverage:** About 40,000 of 72,089 characters were read verbatim. The rest was truncated. The model summary of the rest was wrong on several points (it claimed the table header was missing, but the header is in the verbatim text), so I have not used it. The table's last row is cut off, and the rest of the text is unread. Re-fetching returns the same split.

**Patient totals:** The review states "Among the 28 documented cases," identifying 17 distinct variants: five missense, eight nonsense, two splice-site, one large deletion, and one synonymous. Four cases were compound heterozygous. The 28 figure is the paper's own count. Lei 2021 (PMID 33217155) gave an older figure of 18.

**Genotype-phenotype statements (verbatim text):**
- "85.7% of patients with missense mutations develop blebs," compared with "only 33% of patients with nonsense variants." The authors call this a correlation that "warrants a further detailed investigation."
- The authors "analyzed other characteristics... without finding any association that suggests a stronger genotype-phenotype correlation."
- Their stated limitation: "the small number of patients and the lack of detailed ophthalmological complication reports in all cases."
- "Limited ASPH variants have been identified without clear genotype-phenotype correlations."
- Cardiac involvement is not discussed in the text I read.

**Table of previously reported variants (verbatim rows, in the order printed).** Columns are Blebs and Lens subluxation, with + or − as printed. Rows marked "dup" are listed twice in the source.

| Reference | Variant (as written) | Type | Exon | Blebs | Lens subluxation |
|---|---|---|---|---|---|
| Abarca Barriga 2018 | c.171G>A, p.W57* | Nonsense | 2 | + | + |
| Jones 2022 | c.1497_1500delGGCA, p.Lys499Asnfs*12 | Nonsense | 19 | − | − |
| Jones 2022 (dup) | same | Nonsense | 19 | − | + |
| Jones 2022 | c.1626G>A, p.Glu542= | Synonymous | 20 | − | + |
| Musleh 2023 | c.1695C>A, p.Tyr565* | Nonsense | 21 | − | + |
| Kulkarni 2019 (x2) | c.1695C>A, p.Tyr565* | Nonsense | 21 | − | + |
| Senthil 2020 (x2) | c.1853T>A, p.Leu618Gln | Missense | 21 | + | + |
| Patel 2014 | c.1852_1856delinsGGG, p.Ser589Glufs*18 | Nonsense | 22 | + | + |
| Chandran 2019 | c.1869_1873delGGACT, p.Asp624Glufs*13 | Nonsense | 22 | + | + |
| Lei 2020 | c.1910delA, p.Asn637Metfs*15 | Nonsense | 23 | − | + |
| Kulkarni 2019 | c.2127-2delA, p.? | Splicing | 24 | − | + |
| Shanmugam 2020 | c.2062C>G, p.Arg688Gln | Missense | 24 | + | − |
| Jones 2022 | c.2062C>T, p.Arg688* | Nonsense | 24 | + | + |
| Haddad 2001 (^) | c.2203C>T, p.Arg735Trp | Missense | 25 | − | − |
| Mansour 2013 (^) | c.2203C>T, p.Arg735Trp | Missense | 25 | + | + |
| Senthil 2020 | c.2246G>A, p.Ser749Asn | Missense | 25 | + | + |
| Senthil 2020 | c.2204G>A, p.Arg735Glu | Missense | 25 | + | + |
| Van Hoorde 2021 | c.2181_2183dup, p.Val727_Trp728ins* | Nonsense | 25 | − | + |
| Van Hoorde 2021 (dup) | same | Nonsense | 25 | + | + |
| Jones 2022 (x2) | c.2181_2183dupATG, p.Trp728* | Nonsense | 25 | − | + |

The table's last row is cut off. Zygosity is not given in the rows I read. The footnote (^) says these variants "were reported by Patel in 2014 from cases reported by Haddad and Mansour."

**Discrepancies to check against primary papers:**
- The table lists c.1853T>A as missense p.Leu618Gln. The Senthil abstract (PMID 33251883) calls the exon 21 variant a nonsense variant with premature truncation. The table also labels that paper "Senthil 2020," but it is dated 2021 (e-pub 2020).
- The table gives Shanmugam's variant as c.2062C>G. The Shanmugam abstract gives only p.Arg688Gln.

**The paper's own variant:** NM_004318.3:c.1892G>A, p.Trp631* (pathogenic), plus a deletion of exons 20-21 (novel, likely pathogenic). The text says "these variants have not been reported in the existing literature."

**Not covered:** The review's per-case phenotype details, the Lima 2023 row, and rows beyond the table's visible part.

### 2. PMC4067561 (Patel 2014, Am J Hum Genet)

**Full text:** https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4067561/fullTextXML returned HTTP 500. This is not one of the retry codes (502, 503, 504), so the failure is permanent. I did not retry it.

**Fallback:** I already have the core-format record for this paper from the earlier PMID 24768550 fetch (PMCID PMC4067561, same abstract). A new search would return the same record, so I did not re-run it. That abstract gives no c./p. nomenclature and no family count.

**What can be reported:**
- **Variants:** The only Patel variant strings I have come from Ibarra-Ramírez's table, which attributes them to Patel 2014: c.1852_1856delinsGGG, p.Ser589Glufs*18 (nonsense, exon 22, blebs and lens subluxation both +), and c.2203C>T, p.Arg735Trp (missense, exon 25, cited via Haddad 2001 and Mansour 2013). I could not check these against Patel's own text.
- **Abstract:** The paper identifies "two homozygous mutations," "truncating and missense," in consanguineous families. The abstract's "Asph-knockout mice had a foreshortened snout" finding is also in the abstract. Strain, method, and expression details are not in what I could read.
- **Not available:** Family and individual counts, the facial and ocular phenotype description, the knockout strain, and the EGF-domain discussion beyond the abstract.

### URLs read
- https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11431244/fullTextXML (partial, 40k of 72k characters, rest summarized and not relied on)
- https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4067561/fullTextXML (HTTP 500, not read)
- Earlier core record for PMC4067561: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:24768550&resultType=core&format=json

Now CHEBI, NCIT, HGNC, MONDO.

I have strong literature coverage. Let me gather epidemiology/classification identifiers while the ontology agent finishes.

Let me check whether the ontology agent has returned its results.

Lensectomy returned nothing in NCIT. Let me try alternate terms for it, and run all the HP phenotype queries.

The ontology agent is still working. Let me wait for it to complete.

Now Part B (HPO annotations) plus a verification query for aortic root dilatation.

The HPO annotation fetch hit a proxy refusal. Let me check the proxy README and retry.

The HPO/Monarch hosts are being refused by the proxy while EBI works. Let me try WebSearch as an alternate route to retrieve the annotation data.

Both HPO API endpoints and Monarch are blocked by the proxy. Let me test whether NCBI MedGen (which mirrors HPO annotations) is reachable as a fallback source.

NCBI is reachable but 1639327 was the wrong disease. Let me find the correct MedGen entry for Traboulsi syndrome, and also try the HPO-mirror sites that surfaced in search.

Found the correct MedGen UID 330396. Let me fetch it to get the clinical feature list.

MedGen gave a feature list but without HP IDs or frequencies, and its reliability is uncertain. Let me try the HPO-annotation mirror sites (which show HP IDs and frequencies) that appeared in search.

A GARD JSON on an NIH host carries HPO frequency categories. Let me fetch it.

NIH GARD host is also blocked; only ncbi.nlm.nih.gov and ebi.ac.uk are reachable. Let me try the NCBI GTR conditions page, which lists HPO features with identifiers and frequencies.

I have completed Part A fully and exhausted the reachable routes for Part B. Here are the results.

## PART A — OLS4 ontology lookups

### UBERON (anatomy)
- lens of camera-type eye → `UBERON:0000965 (lens of camera-type eye)`
- anterior segment of eyeball → `UBERON:0001801 (anterior segment of eyeball)`
- conjunctiva → `UBERON:0001811 (conjunctiva)`
- cornea → `UBERON:0000964 (cornea)`
- iris → `UBERON:0001769 (iris)`
- trabecular meshwork → `UBERON:0005969 (eye trabecular meshwork)` (no bare "trabecular meshwork"; this is the eye term)
- aorta → `UBERON:0000947 (aorta)`
- heart → `UBERON:0000948 (heart)`
- interventricular septum → `UBERON:0002094 (interventricular septum)`
- skull → `UBERON:0003129 (skull)`
- face → `UBERON:0001456 (face)`

### CL (cell)
- lens fiber cell → `CL:0011004 (lens fiber cell)`

### GO — biological process
- peptidyl-aspartic acid hydroxylation → `GO:0042264 (peptidyl-aspartic acid hydroxylation)`
- peptidyl-amino acid modification → not returned in top results for `peptidyl-amino acid modification` in GO (the exact term GO:0018193 "peptidyl-amino acid modification" exists but did not surface in the rows=5 search; top hits were unrelated biosynthetic terms). Flagging as not confirmed by this search.
- protein hydroxylation → `GO:0018126 (protein hydroxylation)`

### GO — molecular function
- peptide-aspartate beta-dioxygenase activity → best match `GO:0062101 (peptidyl-aspartic acid 3-dioxygenase activity)` (this is the current GO term for the ASPH enzyme activity, EC 1.14.11.16; "peptide-aspartate beta-dioxygenase" is its classical name)
- iron ion binding → `GO:0005506 (iron ion binding)`
- L-ascorbic acid binding → `GO:0031418 (L-ascorbic acid binding)`

### GO — cellular component
- endoplasmic reticulum → `GO:0005783 (endoplasmic reticulum)`
- endoplasmic reticulum lumen → `GO:0005788 (endoplasmic reticulum lumen)`
- sarcoplasmic reticulum → `GO:0016529 (sarcoplasmic reticulum)`

### CHEBI (chemical)
- 2-oxoglutaric acid → `CHEBI:30915 (2-oxoglutaric acid)` (note: the dianion cofactor form is `CHEBI:16810 (2-oxoglutarate(2-))`)
- L-ascorbic acid → `CHEBI:29073 (L-ascorbic acid)`
- iron(2+) → `CHEBI:29033 (iron(2+))`
- dioxygen → `CHEBI:15379 (dioxygen)`

### NCIT (interventions)
- Lensectomy → NOT FOUND. NCIT search returned 0 results for "Lensectomy", and alternate query "lens extraction" returned only unrelated concepts. No NCIT term identified.
- Contact Lens → `NCIT:C50031 (Contact Lens)`
- Intraocular Lens → best match `NCIT:C49999 (Intraocular Lens Implant Device)` (no plain "Intraocular Lens" concept returned)
- Echocardiography → `NCIT:C16525 (Echocardiography Test)`
- Genetic Testing → `NCIT:C15709 (Genetic Testing)`
- Trabeculectomy → `NCIT:C220170 (Surgical Construction of Filtration Bleb)` (returned as the match for "Trabeculectomy"; trabeculectomy is a synonym/narrower term)

### HGNC
- ASPH → `HGNC:757 (ASPH)` (returned as `hgnc:757`)

### MONDO
- Traboulsi syndrome → `MONDO:0011106 (facial dysmorphism-lens dislocation-anterior segment abnormalities-spontaneous filtering blebs syndrome)` — "Traboulsi syndrome" is a synonym of this concept.

### HP (phenotype)
- ectopia lentis → `HP:0001083 (Ectopia lentis)`
- lens subluxation → `HP:0001132 (Lens subluxation)`
- glaucoma → `HP:0000501 (Glaucoma)`
- megalocornea → `HP:0000485 (Megalocornea)`
- iris atrophy → `HP:0001089 (Iris atrophy)`
- spontaneous filtering bleb / filtering bleb → `HP:0020125 (Spontaneous conjunctival filtering bleb)`
- beaked nose → best match `HP:0000444 (Convex nasal ridge)` ("beaked nose" is a synonym; there is no distinct "beaked nose" HPO term)
- malar flattening → `HP:0000272 (Malar flattening)`
- micrognathia → `HP:0000347 (Micrognathia)`
- high palate → `HP:0000218 (High palate)`
- ventricular septal defect → `HP:0001629 (Ventricular septal defect)`
- aortic root dilatation → best match `HP:0002616 (Aortic root aneurysm)` ("dilatation of the aortic root" maps here as a synonym; no separate "aortic root dilatation" term was returned)
- pneumothorax → `HP:0002107 (Pneumothorax)`
- keratoconus → `HP:0000563 (Keratoconus)`

## PART B — HPO disease annotations (OMIM:601552)

FAILED to retrieve from the HPO API. Both requested endpoints — `https://ontology.jax.org/api/network/annotation/OMIM:601552` and `https://hpo.jax.org/api/hpo/disease/OMIM:601552` — were refused by the environment's outbound proxy ("proxy refused the connection"). The Monarch API (`api.monarchinitiative.org`) and the NIH GARD JSON host were likewise refused, and the NCBI GTR page returned a CAPTCHA. The proxy appears to allow `www.ebi.ac.uk` and `www.ncbi.nlm.nih.gov` but block the HPO/Monarch/GARD hosts, so I could not obtain the authoritative HP term list with frequency data.

Partial fallback (NOT from the HPO API — treat as unverified): The NCBI MedGen entry for this disease is UID 330396 / concept C1832167. Its clinical-features listing (HPO-sourced names, but MedGen exposes no HP IDs or frequencies in the rendered page, and the list appeared to intermix some related/differential terms such as "Homocystinuria" and "Arachnodactyly") included: spontaneous conjunctival filtering bleb, congenital ectopic lens, subluxation of lens, spherophakia, phacodonesis, microphthalmos, cataract, anterior synechiae, shallow anterior chamber of eye, atrophic iris, raised intraocular pressure, reduced visual acuity, severe/moderate myopia, visual impairment, malar flattening, convex nasal ridge, large/wide nose, downslanted palpebral fissures, long face, facial asymmetry, prominent nasal bridge, Byzantine-arch (high) palate, bifid uvula, congenital retrognathism, pectus excavatum, joint hypermobility, pes planus, and others.

Recommendation: to get the exact HP IDs + frequencies the entry needs, re-run the HPO API call from a network where `ontology.jax.org` is reachable, or add that host to the proxy allowlist. If you want, I can also map the fallback feature labels above to HP IDs using OLS4 (reachable here), but that would not carry the HPO frequency annotations.

I now have comprehensive sourced data. One background `sleep` is still winding down (harmless) and the HPO disease-annotation API was blocked by the proxy (noted in the report), but I have enough from primary literature and OLS ontology lookups to write the full report.

---

# Comprehensive Research Report: Traboulsi Syndrome (FDLAB Syndrome)

**MONDO:0011106** · **OMIM phenotype #601552** · **Causal gene: ASPH** (`HGNC:757 (ASPH)`, gene OMIM 600582)

> **Interpretation note / scope.** This report covers the autosomal-recessive disorder caused by biallelic variants in **ASPH** (aspartate/asparagine-β-hydroxylase), per the identifiers supplied. The causal gene named in this first paragraph is **ASPH**. Note a potential source of confusion: *ASPH* is also widely studied as an onco-fetal protein over-expressed in hepatocellular and other carcinomas — that oncology literature is a **different disease context** and is excluded here except where it informs protein function. Traboulsi syndrome is an ultra-rare Mendelian disease; the entire evidence base is case reports and small case series (≈28 documented patients as of 2024). There are **no** clinical trials, approved disease-specific drugs, randomized data, population prevalence figures, or animal "natural disease" reports. Sections requiring such data are marked *not available*.
>
> **Retrieval limitations this session:** Direct fetches of OMIM, Orphanet, EyeWiki, NORD, PubMed, and PMC HTML were blocked (bot-challenge / proxy refusal), as was the HPO disease-annotation API (`ontology.jax.org`, `api.monarchinitiative.org`). Primary-literature content was retrieved via the **Europe PMC REST API** (abstracts + one open-access full text), ontology terms via **EBI OLS4**, and supporting summaries via web search. Where a per-phenotype HPO frequency would normally come from the HPO annotation file, I could not retrieve it and say so.

---

## 1. Disease Information

**Overview.** Traboulsi syndrome, also designated by the acronym **FDLAB** (**F**acial **D**ysmorphism, **L**ens dislocation, **A**nterior-segment abnormalities, and spontaneous filtering **B**lebs), is a rare autosomal-recessive multisystem connective-tissue/ocular disorder caused by biallelic loss-of-function or hypomorphic variants in *ASPH*. The defining and near-constant feature is **ectopia lentis (lens dislocation)**, accompanied by a characteristic facial appearance (flat malar region, convex/beaked nasal ridge), anterior-segment anomalies, and in a subset of patients spontaneous conjunctival filtering blebs and cardiovascular (notably aortic root) involvement. The disease-defining paper is Patel et al., *"Mutations in ASPH cause facial dysmorphism, lens dislocation, anterior-segment abnormalities, and spontaneous filtering blebs, or Traboulsi syndrome"* (Am J Hum Genet 2014; **PMID 24768550**).

**Key identifiers (retrieved / supplied):**
- **MONDO:** `MONDO:0011106` — OLS4 label: *facial dysmorphism-lens dislocation-anterior segment abnormalities-spontaneous filtering blebs syndrome* ("Traboulsi syndrome" is a synonym) (EBI OLS4).
- **OMIM:** phenotype **#601552**; gene **600582** (ASPH) (LOVD/OLS cross-reference; Europe PMC search).
- **Gene:** `HGNC:757 (ASPH)` (OLS4/HGNC).
- **MedGen:** UID 330396 / concept **C1832167** (NCBI MedGen, retrieved via search).
- **Orphanet / ICD-10 / ICD-11 / MeSH:** A specific ORPHA number, ICD-11 code, and MeSH descriptor were **not retrievable** this session; I do not state them from memory.

**Synonyms / alternative names (retrieved):** FDLAB syndrome; facial dysmorphism–lens dislocation–anterior segment abnormalities–spontaneous filtering blebs syndrome; **Shawaf-Traboulsi syndrome** (per NORD, via search). The literature increasingly frames the condition as **"ASPH-related ectopia lentis"** (Velamala et al. 2026, **PMID 41871893**).

**Source type.** Information is derived from **aggregated individual-patient case reports/series** (human clinical) plus biochemical/structural and mouse-model studies — **not** from EHR or large registries.

---

## 2. Etiology

**Primary cause (genetic).** Biallelic (homozygous or compound-heterozygous) pathogenic variants in *ASPH*, inherited in an **autosomal-recessive** pattern. Patel et al. 2014 identified the gene by autozygosity mapping + whole-exome sequencing in consanguineous families, reporting "two homozygous mutations" (one truncating, one missense) predicted to severely impair enzyme function (**PMID 24768550**). No environmental or infectious cause is implicated.

**Genetic risk factors.**
- **Causal variants:** see §4. All reported disease alleles are in *ASPH*; no susceptibility loci or GWAS associations exist (the disease is monogenic/Mendelian).
- **Consanguinity** is a major contributing factor — most reported families are consanguineous (Patel 2014, Van Hoorde 2021 **PMID 34018898**, Senthil 2021 **PMID 33251883**; Velamala 2026 reported parental consanguinity in 3/7 individuals, **PMID 41871893**), consistent with a recessive disorder enriched in populations with high consanguinity.
- **Family history** of an affected sib or carrier parents is the relevant familial risk factor.
- **Modifier genes:** A possible digenic/modifier interaction with *FBN1* has been raised but not established — Lima et al. 2023 reported a patient with a homozygous *ASPH* splice variant **plus** a heterozygous *FBN1* variant of uncertain significance, *without* Marfan features (**PMID 37133842**). No confirmed modifier gene exists.

**Environmental / lifestyle / protective factors.** None identified. The only external factor documented is **ocular trauma precipitating acute presentation** of an already-dislocated lens (Ibarra-Ramírez 2024: a patient presented after right-eye trauma during soccer, with the subluxated lens in the anterior chamber, **PMID 39336711**). No protective variants (e.g., gnomAD data) or gene–environment interactions have been reported.

---

## 3. Phenotypes

Phenotype frequencies below are drawn from individual reports and the Ibarra-Ramírez 2024 literature review of 28 cases and the Velamala 2026 series (14 eyes); **authoritative HPO-annotation frequencies could not be retrieved** (HPO API blocked). Where a count is an *eye* count vs a *patient* count, this is stated.

**Ophthalmic (the core, near-universal domain):**
- **Ectopia lentis / lens (sub)luxation** — `HP:0001083 (Ectopia lentis)`, `HP:0001132 (Lens subluxation)`. Essentially universal; the defining feature (Patel 2014; all series). Velamala 2026: lens subluxation superior/superonasal in **11/14 eyes (78%)**, posteriorly dislocated in **3/14 (22%)** (**PMID 41871893**). Direction is frequently superior/superonasal (contrast with homocystinuria's typical infero-nasal dislocation).
- **Spontaneous conjunctival filtering bleb** — `HP:0020125 (Spontaneous conjunctival filtering bleb)`. A hallmark but *not* universal; part of the FDLAB acronym. Review genotype correlation: present in **85.7% of patients with missense variants vs 33% with nonsense variants** (Ibarra-Ramírez 2024, **PMID 39336711**); Velamala 2026 reported a spontaneous bleb in only **1/14 eyes (7%)** (**PMID 41871893**). Recurrent unintentional filtering blebs at sclerotomy sites after vitrectomy were reported by Shanmugam 2020 (**PMID 32174599**).
- **Glaucoma / raised intraocular pressure** — `HP:0000501 (Glaucoma)`. Velamala 2026: **7/14 eyes (50%)** (**PMID 41871893**); glaucoma/angle-closure features reported in multiple cases.
- **Microspherophakia / spherophakia** (small spherical lens) — reported (Chen 2024 two 5-yr-old boys with microspherophakia, shallow anterior chamber, narrow angle, **PMID 38788814**).
- **High myopia** — Velamala 2026: progressive high myopia in all 7 (**PMID 41871893**); Lima 2023 spherical equivalent −9.50/−9.25 D (**PMID 37133842**).
- **Anterior-segment abnormalities:** shallow/flat anterior chamber, narrow angle, iris atrophy (`HP:0001089 (Iris atrophy)`), anterior synechiae, megalocornea (`HP:0000485 (Megalocornea)`), keratoconus/corneal thinning (`HP:0000563 (Keratoconus)`; Van Hoorde 2021), glaukomflecken (reported in a case per search).
- **Non-traumatic conjunctival cysts** (part of an alternative name) — Jones 2022 (**PMID 35918038**).
- **Reduced visual acuity** and, less commonly, **optic disc edema** (Khouri 2026, **PMID 42203680**) and **scleral thinning** (Velamala: 6/14 eyes, 43%).

**Craniofacial dysmorphism** — `UBERON:0001456 (face)`:
- **Malar flattening** — `HP:0000272 (Malar flattening)` (flat cheeks; Jones 2022).
- **Convex/"beaked" nasal ridge, large/wide nose** — `HP:0000444 (Convex nasal ridge)`.
- Additional reported features (MedGen/case reports): downslanted palpebral fissures, long face, facial asymmetry, prominent nasal bridge, high (Byzantine-arch) palate `HP:0000218 (High palate)`, bifid uvula, micrognathia/retrognathia `HP:0000347 (Micrognathia)`.

**Skeletal / connective tissue** (present but inconsistent — Jones 2022 explicitly noted skeletal features "not consistent"):
- Pectus excavatum, joint hypermobility, pes planus (MedGen listing), **inguinal hernias** (Jones 2022 "commonly reported"). These overlap with Marfan-spectrum connective-tissue disease.

**Cardiovascular** (an important, under-recognized domain):
- **Aortic root dilatation/aneurysm** — `HP:0002616 (Aortic root aneurysm)`. Jones 2022: **5/7 individuals**, some with childhood onset; one patient underwent **aortic root repair at age 47** for severe aortic regurgitation (**PMID 35918038**).
- **Ventricular septal defect** — `HP:0001629 (Ventricular septal defect)` (Lei 2021, **PMID 33217155**).
- General cardiac abnormalities: Velamala 2026 **5/7 individuals (71%)** (**PMID 41871893**); Senthil 2021 2/3 patients with cardiac dysfunction (**PMID 33251883**).

**Respiratory / other:** lung bullae and recurrent spontaneous **pneumothorax** — `HP:0002107 (Pneumothorax)` (Lei 2021, **PMID 33217155**); mild **factor VII deficiency** in one patient (Jones 2022, **PMID 35918038**) — mechanistically notable because coagulation factors are EGF-domain AspH substrates.

**Age of onset / severity / progression.** Congenital-to-childhood onset of ocular and facial features; ectopia lentis and dysmorphism are present from early life, with progressive myopia and lens displacement and a risk of secondary glaucoma over time. Severity is **variable** between and within families. Direct per-phenotype quality-of-life instrument data (EQ-5D/SF-36/PROMIS) are **not available**; the dominant QoL burden is visual (refractive error, lens displacement, glaucoma risk) requiring lifelong ophthalmic follow-up (Van Hoorde 2021 advised lifelong follow-up, **PMID 34018898**).

---

## 4. Genetic / Molecular Information

**Causal gene.** *ASPH* — aspartate β-hydroxylase / aspartate/asparagine-β-hydroxylase (AspH). `HGNC:757 (ASPH)`; gene OMIM 600582. The gene encodes an Fe(II)/2-oxoglutarate–dependent oxygenase (see §6). (Precise cytoband was not retrieved this session and is not stated from memory.)

**Pathogenic variants — compiled from the Ibarra-Ramírez 2024 open-access review table (PMC11431244, PMID 39336711) plus primary reports.** The review counted **28 documented cases** with **17 distinct variants**: *5 missense, 8 nonsense, 2 splice-site, 1 large deletion, 1 synonymous*; **4 cases were compound heterozygous** (the remainder homozygous). Reported alleles (variant strings as printed in the review / primary papers — note transcript references vary, chiefly NM_004318):

| Variant (c. / p.) | Type | Exon | Report (PMID where known) |
|---|---|---|---|
| c.171G>A, p.Trp57* | nonsense | 2 | Abarca Barriga 2018 |
| c.1126C>G, p.Arg376* | nonsense | — | Chen 2024 (**38788814**) |
| c.1497_1500del, p.Lys499Asnfs*12 | frameshift/nonsense | 19 | Jones 2022 (**35918038**) |
| c.1626G>A, p.Glu542= | synonymous (splice-affecting) | 20 | Jones 2022 (**35918038**) |
| c.1695C>A, p.Tyr565* | nonsense | 21 | Kulkarni 2019; Musleh 2023 |
| c.1765-1G>A | splice-site | intron | Lima 2023 (**37133842**) |
| c.1853T>A | nonsense (per Senthil) / listed p.Leu618Gln in review — *see discrepancy note* | 21 | Senthil 2021 (**33251883**) |
| c.1852_1856delinsGGG, p.Ser589Glufs*18 | frameshift | 22 | **Patel 2014 (24768550)** |
| c.1869_1873del, p.Asp624Glufs*13 | frameshift | 22 | Chandran 2019 |
| c.1892G>A, p.Trp631* (+ deletion of exons 20–21) | nonsense + CNV | 22 | Ibarra-Ramírez 2024 (**39336711**) |
| c.1910del, p.Asn637Metfs*15 | frameshift | 23 | Lei 2021 (**33217155**) |
| c.2062C>G, p.Arg688Gln | missense | 24 | Shanmugam 2020 (**32174599**) |
| c.2062C>T, p.Arg688* | nonsense | 24 | Jones 2022 (**35918038**); Alhemidan 2026 (Saudi family) |
| c.2075G>A, p.Gly692Asp | missense | — | Chen 2024 (**38788814**) |
| c.2127-2delA | splice-site | 24 | Kulkarni 2019 |
| c.2181_2183dup, p.(Val727_Trp728ins*) / p.Trp728* | duplication→stop | 25 | Van Hoorde 2021 (**34018898**); Jones 2022 (**35918038**) |
| c.2203C>T, p.Arg735Trp | missense | 25 | Patel 2014, from Haddad 2001 & Mansour 2013 (**24768550**) |
| c.2204G>A, p.Arg735Gln | missense | 25 | Senthil 2021 (**33251883**) |
| c.2246G>A, p.Ser749Asn | missense | 25 | Senthil 2021 (**33251883**) |

*Discrepancy flagged:* the review table labels Senthil's c.1853T>A as missense "p.Leu618Gln," whereas the Senthil 2021 abstract describes an exon-21 **nonsense** variant truncating the protein to 543 aa (**PMID 33251883**). Primary source should be verified before database entry. Variants cluster heavily in **exons 21–25**, which encode the catalytic (oxygenase) domain.

**Variant classification / origin.** Reported alleles are classified **pathogenic or likely pathogenic** (per the respective reports' ACMG/AMP assessments); novel alleles (e.g., Senthil's exon-21 variant) were absent from ExAC, dbSNP, and 1000 Genomes (**PMID 33251883**). All are **germline**; no somatic involvement (COSMIC entries for ASPH relate to the separate cancer-overexpression context, not this disease).

**Functional consequence.** Predominantly **loss of function** — truncating variants are predicted to delete the C-terminal oxygenase domain and/or trigger nonsense-mediated decay (Lei 2021, **PMID 33217155**); missense variants in the active site (R688Q, R735Q, R735W) **substantially reduce but do not ablate** catalytic activity (Hou et al. 2026, **PMID 41354343**).

**Epigenetics / chromosomal abnormalities.** No disease-specific epigenetic mechanism is established. The only structural/CNV event reported is the **deletion of exons 20–21** combined in trans with a point mutation (Ibarra-Ramírez 2024, **PMID 39336711**).

**Suggested ontology terms:** `HGNC:757 (ASPH)`; molecular function `GO:0062101 (peptidyl-aspartic acid 3-dioxygenase activity)`.

---

## 5. Environmental Information

No toxic, occupational, pollutant, lifestyle, or infectious factors contribute to Traboulsi syndrome — it is a monogenic recessive disorder. The only external modifier is **ocular trauma** acutely precipitating symptomatic presentation of an already-subluxated lens (Ibarra-Ramírez 2024, **PMID 39336711**). Infectious agents: **not applicable**.

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain (initiating lesion → clinical manifestation)

1. **Biallelic *ASPH* loss-of-function / hypomorphic variants** → loss or severe reduction of functional **AspH enzyme** (aspartate/asparagine-β-hydroxylase), an ER-resident Fe(II)/2-oxoglutarate–dependent oxygenase. *(Demonstrated: truncating alleles predicted NMD/domain loss — Lei 2021, PMID 33217155; active-site missense reduce activity — Hou 2026, PMID 41354343.)*
2. **Reduced AspH catalytic activity** → **impaired β-hydroxylation of conserved Asp/Asn residues in calcium-binding EGF-like domains (cbEGF)** of substrate extracellular/matrix proteins. AspH hydroxylation is 2-oxoglutarate–, Fe(II)–, O₂– and ascorbate-dependent. *(Demonstrated biochemically: Hou 2026 — variants "substantially reduce, though do not ablate" EGF-domain hydroxylase activity; altered 2OG binding conformation in R735Q/R735W crystal structures, PMID 41354343.)*
3. **Hypo-hydroxylation of cbEGF domains in matrix/structural substrates** — candidate substrates include **fibrillin-1 (FBN1)**, LTBP, Notch receptors, and coagulation factors — → **impaired cbEGF calcium binding and domain stability**, destabilizing microfibril/elastic-fiber assembly. *(Partly inferred: Chen 2024 modeling suggests the missense change destabilizes the calcium-binding motif and alters affinity for cbEGF; co-expression of ASPH with FBN1/FBN2/LTBP2 shown by scRNA-seq in non-pigmented ciliary epithelium, PMID 38788814.)* This branch explains the **mechanistic and clinical overlap with Marfan syndrome** (Jones 2022, **PMID 35918038**).
4. **Branch A — ocular zonule/ciliary matrix:** defective microfibrillar apparatus of the lens zonule → **zonular weakness → ectopia lentis / lens (sub)luxation**, the near-universal feature; secondary anterior-segment crowding → shallow anterior chamber, angle closure, **secondary glaucoma**, and anterior-segment remodeling → **spontaneous filtering blebs**. *(Inferred from substrate biology + clinical phenotype.)*
5. **Branch B — aortic/connective-tissue matrix:** defective fibrillin microfibrils in the aortic wall → **aortic root dilatation/aneurysm**, joint hypermobility, hernias, pectus, pneumothorax (lung bullae). *(Clinically demonstrated association; mechanism inferred — Jones 2022, Lei 2021.)*
6. **Branch C — coagulation:** hypo-hydroxylation of EGF-domain coagulation factors → occasional **factor VII deficiency** (Jones 2022, **PMID 35918038**). *(Mechanistically consistent; single-case.)*
7. **Branch D — craniofacial development:** loss of Asph in development → altered craniofacial morphogenesis → **facial dysmorphism**. *(Supported by model organism: Asph-knockout mice have a foreshortened snout mirroring the human facial phenotype — Patel 2014, PMID 24768550.)*
8. **Possible cardiac–calcium-handling branch:** the *ASPH* locus also encodes calcium-handling isoforms (junctin/junctate) implicated in cardiomyocyte SR calcium regulation; Senthil 2021 proposed that effects on calcium-binding activity underlie cardiac dysfunction, and Chen 2024 found **cardiac involvement associated specifically with biallelic truncating variants**. *(Inferred/hypothesis — PMID 33251883, PMID 38788814.)*

### Detail by category
- **Molecular pathway / enzymology:** Fe(II)/2-oxoglutarate–dependent dioxygenase; couples oxidative decarboxylation of 2-oxoglutarate to succinate + CO₂ with hydroxylation of substrate Asp/Asn (`GO:0042264 (peptidyl-aspartic acid hydroxylation)`, `GO:0018126 (protein hydroxylation)`; MF `GO:0062101 (peptidyl-aspartic acid 3-dioxygenase activity)`, `GO:0005506 (iron ion binding)`, `GO:0031418 (L-ascorbic acid binding)`). Cofactors/cosubstrates: `CHEBI:16810 (2-oxoglutarate(2-))` / `CHEBI:30915 (2-oxoglutaric acid)`, `CHEBI:29033 (iron(2+))`, `CHEBI:15379 (dioxygen)`, `CHEBI:29073 (L-ascorbic acid)`.
- **Protein dysfunction:** active-site substitutions (R688Q, R735Q, R735W) preserve the overall fold but alter cosubstrate binding and reduce turnover; truncations remove the C-terminal oxygenase domain (Hou 2026, **PMID 41354343**).
- **Subcellular localization:** endoplasmic reticulum — `GO:0005783 (endoplasmic reticulum)`, `GO:0005788 (endoplasmic reticulum lumen)`; calcium-handling isoforms associate with `GO:0016529 (sarcoplasmic reticulum)`.
- **Therapeutic-mechanism insight:** Hou 2026 showed certain **2-oxoacids (including naturally occurring metabolites)** act as more efficient cosubstrates for the mutant enzymes than 2OG, offering a *proof-of-principle* strategy to partially rescue residual activity (**PMID 41354343**).
- **Transcriptomics:** single-cell RNA-seq localized *ASPH* co-expression with *FBN1/FBN2/LTBP2* to **non-pigmented ciliary epithelium** (Chen 2024, **PMID 38788814**) — mechanistically linking the enzyme to the zonule-producing tissue.
- Proteomics / metabolomics / lipidomics / functional-genomics screens specific to this disease: **not available**.

**Suggested terms:** cell type `CL:0011004 (lens fiber cell)`; tissue/anatomy in §7.

---

## 7. Anatomical Structures Affected

**Organ / primary:**
- **Eye** — lens `UBERON:0000965 (lens of camera-type eye)`; anterior segment `UBERON:0001801 (anterior segment of eyeball)`; cornea `UBERON:0000964 (cornea)`; iris `UBERON:0001769 (iris)`; conjunctiva `UBERON:0001811 (conjunctiva)`; trabecular meshwork `UBERON:0005969 (eye trabecular meshwork)`. The lens zonule/ciliary apparatus is the key affected ocular structure (lens-producing **non-pigmented ciliary epithelium**, Chen 2024).
- **Face / skull** — `UBERON:0001456 (face)`, `UBERON:0003129 (skull)`.

**Secondary / systemic organ involvement:**
- **Cardiovascular** — aorta `UBERON:0000947 (aorta)` (aortic root), heart `UBERON:0000948 (heart)`, interventricular septum `UBERON:0002094 (interventricular septum)`.
- **Musculoskeletal/connective tissue** (chest wall, joints, inguinal region).
- **Respiratory** (lung — bullae/pneumothorax).
- **Hemostatic system** (coagulation factor deficiency, rare).

**Tissue / cell level:** connective-tissue extracellular matrix (fibrillin microfibrils/elastic fibers); ocular zonular fibers; lens fiber cells `CL:0011004 (lens fiber cell)`; non-pigmented ciliary epithelial cells.

**Subcellular:** `GO:0005783 (endoplasmic reticulum)` / `GO:0005788 (endoplasmic reticulum lumen)` (site of EGF-domain hydroxylation); `GO:0016529 (sarcoplasmic reticulum)` (calcium-handling isoforms, cardiac hypothesis).

**Localization / laterality:** ocular involvement is typically **bilateral** (though asymmetric, and acute presentations may be unilateral after trauma — Ibarra-Ramírez 2024). Lens displacement direction is frequently superior/superonasal (Velamala 2026, **PMID 41871893**).

---

## 8. Temporal Development

- **Onset:** **congenital to early childhood** for ocular (ectopia lentis, microspherophakia) and facial features; multiple probands diagnosed in early childhood (e.g., two 5-year-old boys, Chen 2024, **PMID 38788814**). Onset pattern is **chronic/insidious** for most features, with possible **acute** symptomatic episodes (trauma-induced anterior lens dislocation; acute angle closure).
- **Progression:** generally **slowly progressive** — progressive high myopia, progressive lens displacement, and rising risk of secondary glaucoma; aortic root dilatation can begin in childhood and progress (one patient needed aortic root repair at 47, Jones 2022, **PMID 35918038**).
- **Course / duration:** **chronic, lifelong.** No spontaneous remission; "remission" of individual complications is **treatment-induced** (e.g., post-lensectomy refractive rehabilitation).
- **Critical windows for intervention:** early lens management and lifelong ophthalmic surveillance; echocardiographic surveillance from childhood for aortic complications (Jones 2022; Velamala 2026).

---

## 9. Inheritance and Population

- **Inheritance pattern:** **Autosomal recessive** (`OMIM #601552`; LOVD; all primary reports).
- **Epidemiology:** **Ultra-rare.** No validated prevalence/incidence figure was retrievable. The literature quantifies the entire known cohort: Lei 2021 stated the condition "was only reported in 18 individuals to date" (**PMID 33217155**), and Ibarra-Ramírez 2024 counted **28 documented cases** worldwide (**PMID 39336711**). Subsequent 2024–2026 series (Chen; Velamala; Alhemidan; Khouri) add further individuals, so the cumulative total is modestly higher but still on the order of a few dozen.
- **Penetrance / expressivity:** Ocular penetrance appears high/complete; **expressivity is variable** (particularly systemic/cardiac and skeletal features) within and between families.
- **Consanguinity / founder effects:** Strongly associated with consanguinity; reported across Middle Eastern (Saudi, Lebanese), South Asian (Indian), East Asian (Chinese), European, and Latin American (Mexican, Brazilian) families. No formally established founder allele, though recurrent residues (e.g., Arg688, Arg735) suggest mutational hotspots in the catalytic domain.
- **Carrier frequency / gnomAD data:** specific carrier-frequency estimates **not retrieved**; novel alleles were absent from ExAC/1000 Genomes (Senthil 2021).
- **Sex ratio:** Both sexes affected (consistent with autosomal recessive); no established sex predilection.
- **Geographic distribution:** worldwide, enriched in consanguineous populations; no endemic clustering beyond that.
- **Anticipation / germline mosaicism:** not applicable / not reported (not a repeat-expansion disorder).

---

## 10. Diagnostics

**Clinical/ophthalmic workup:**
- **Slit-lamp examination** (ectopia lentis, microspherophakia, anterior-segment anomalies, iris atrophy, filtering blebs), **tonometry/gonioscopy** (glaucoma, angle status), **refraction** (high myopia), and anterior-segment/retinal imaging (Van Hoorde 2021 performed extensive ophthalmic imaging, **PMID 34018898**).
- **Facial dysmorphology assessment.**

**Cardiac / systemic evaluation:** **Echocardiography** `NCIT:C16525 (Echocardiography Test)` for aortic root dilatation — explicitly recommended: Jones 2022 "We strongly recommend echocardiography surveillance for patients with Traboulsi syndrome" (**PMID 35918038**); Velamala 2026 states cardiovascular involvement "necessitates regular systemic monitoring" (**PMID 41871893**). Chest imaging (bullae/pneumothorax; Lei 2021). Coagulation screen where bleeding suspected (factor VII).

**Genetic testing** `NCIT:C15709 (Genetic Testing)` — the confirmatory modality:
- **Whole-exome sequencing** has been the principal diagnostic/discovery tool (Patel 2014; Lei 2021; Velamala 2026). WGS not specifically required.
- **Single-gene / targeted *ASPH* analysis** and **ectopia-lentis gene panels** (including *FBN1, ADAMTSL4, LTBP2, ASPH*) are appropriate; the Guo 2024 ectopia-lentis cohort framework includes *ASPH*.
- **CNV/deletion detection** is needed — a multi-exon deletion (exons 20–21) has been reported (Ibarra-Ramírez 2024, **PMID 39336711**); exome/array/MLPA-type methods help detect it.
- Karyotyping, FISH, mtDNA, and repeat-expansion testing are **not applicable**.

**Clinical criteria / differential diagnosis.** No formal consensus diagnostic criteria exist; diagnosis rests on the characteristic phenotype (ectopia lentis + facial dysmorphism + anterior-segment anomalies ± filtering blebs) **confirmed by biallelic *ASPH* variants.** Key **differentials** (all causes of heritable ectopia lentis):
- **Marfan syndrome** (*FBN1*) — the most important differential given mechanistic/clinical overlap; Traboulsi is recessive, Marfan dominant (Jones 2022 calls Traboulsi "an important differential diagnosis," **PMID 35918038**).
- **Weill–Marchesani syndrome** (microspherophakia).
- **Homocystinuria** (*CBS*) — distinguish by metabolic testing and typically infero-nasal lens dislocation.
- **Isolated/autosomal-recessive ectopia lentis** (*ADAMTSL4, LTBP2*).

**Omics-based diagnostics / biomarkers:** No validated circulating biomarker; no FDA-listed biomarker. Diagnosis is clinical + molecular.

**Screening:** cascade/carrier testing of at-risk relatives once the familial variants are known; prenatal/preimplantation testing is feasible for known biallelic variants (general recessive-disease principle). No newborn-screening program exists.

---

## 11. Outcome / Prognosis

- **Survival / mortality:** No excess mortality is documented in the (small) literature; this is **not** a lethal disorder per se. The principal life-threatening risk is **aortic root dilatation/aneurysm** (potential for regurgitation/dissection if unmonitored) — one patient required aortic root repair at 47 (Jones 2022, **PMID 35918038**). Formal survival/life-expectancy figures are **not available**.
- **Morbidity / function:** Dominated by **visual morbidity** — refractive error, lens displacement, secondary glaucoma, and surgical complications — with risk of visual impairment if untreated. Systemic morbidity from aortic, pulmonary (pneumothorax), and connective-tissue features.
- **Recovery potential:** Ocular rehabilitation is generally **good with appropriate surgery and optical correction** — Van Hoorde 2021 reported good visual outcomes after clear lens extraction + gas-permeable contact lenses (**PMID 34018898**); Velamala 2026 found **clear-corneal lensectomy minimizes scleral complications** (**PMID 41871893**).
- **Prognostic factors:** **Variant type** is prognostically relevant — biallelic truncating variants associate with cardiac involvement (Chen 2024, **PMID 38788814**); missense variants associate with higher filtering-bleb frequency (Ibarra-Ramírez 2024, **PMID 39336711**). Glaucoma presence and surgical approach affect ocular outcome (Velamala 2026).
- Validated QoL/disability metrics: **not available**.

---

## 12. Treatment

*There is no disease-modifying drug and no approved therapy; management is symptomatic/surgical and surveillance-based.*

**Ophthalmic / surgical:**
- **Lens extraction / lensectomy** for symptomatic subluxation/dislocation. Approach matters: **clear-corneal lensectomy** is favored to minimize scleral complications/filtering blebs; **pars plana lensectomy** carried higher risk of post-op filtering bleb with hypotony (2/3 PPL eyes vs 0 clear-corneal in Velamala 2026, **PMID 41871893**). (No NCIT term for "lensectomy" was found in OLS4 this session; related device terms: `NCIT:C49999 (Intraocular Lens Implant Device)`.)
- **Optical rehabilitation:** aphakic correction, notably **gas-permeable contact lenses** `NCIT:C50031 (Contact Lens)` — effective with good visual outcomes (Van Hoorde 2021, **PMID 34018898**).
- **Glaucoma management** (medical/surgical) for raised IOP/secondary glaucoma.
- **Filtering-bleb management:** surgical suturing of sclerotomy sites for recurrent unintentional blebs (Shanmugam 2020, **PMID 32174599**); avoid scleral-based surgery where possible (Velamala 2026).

**Cardiovascular:** surveillance (echocardiography) with standard management of aortic root dilatation (medical therapy / aortic root repair when indicated — Jones 2022, **PMID 35918038**). Specific regimens follow general aortopathy guidelines (not disease-specific trials).

**Experimental / future directions:** Hou et al. 2026 provide **proof-of-principle** that supplementation with alternative **2-oxoacid cosubstrates (or their precursors)** could partially rescue residual activity of hypomorphic AspH variants — a potential but **unvalidated, pre-clinical** metabolic strategy (**PMID 41354343**). No gene therapy, cell therapy, RNA therapy, or targeted/immunotherapy exists. No clinical trials (ClinicalTrials.gov) are registered for this disease.

**Pharmacogenomics / personalized medicine:** genotype-guided counseling and surveillance (truncating → heightened cardiac vigilance; missense → bleb awareness), but no pharmacogenomic drug data.

**Suggested NCIT terms:** `NCIT:C16525 (Echocardiography Test)`, `NCIT:C50031 (Contact Lens)`, `NCIT:C49999 (Intraocular Lens Implant Device)`, `NCIT:C15709 (Genetic Testing)`, `NCIT:C220170 (Surgical Construction of Filtration Bleb)` (trabeculectomy/filtration surgery).

---

## 13. Prevention

- **Primary prevention:** none possible for the genetic disease itself. **Genetic counseling** and **carrier/cascade testing** in consanguineous and affected families allow informed reproductive choices; **prenatal diagnosis and preimplantation genetic testing** are feasible once biallelic variants are identified (general AR-disease approach). Counseling should address the 25% recurrence risk per pregnancy for carrier couples.
- **Secondary prevention (early detection):** early ophthalmic examination of at-risk children; identification of ectopia lentis warrants *ASPH* testing and systemic (cardiac) screening.
- **Tertiary prevention (complication avoidance):** **lifelong ophthalmic follow-up** (Van Hoorde 2021, **PMID 34018898**); **regular echocardiographic/cardiovascular surveillance** (Jones 2022 "strongly recommend echocardiography surveillance"; Velamala 2026, **PMIDs 35918038, 41871893**); protective eyewear against trauma; monitoring for glaucoma and pneumothorax.
- **Immunization / public-health / environmental interventions:** not applicable (non-infectious, non-environmental).

---

## 14. Other Species / Natural Disease

- **Model-relevant ortholog:** mouse *Asph* — Patel et al. 2014 reported that **Asph-knockout mice have a foreshortened snout**, paralleling the human facial dysmorphism, and that developmental *Asph* expression is consistent with a role in the syndrome (**PMID 24768550**).
- **Taxonomy / orthologs:** *ASPH* is conserved across vertebrates (human `HGNC:757 (ASPH)`; mouse *Asph*). Precise NCBI Gene IDs / NCBITaxon CURIEs and VBO breed terms were **not retrieved** this session and are not stated from memory.
- **Naturally occurring animal disease (OMIA / companion animals / wildlife):** **No naturally occurring Traboulsi-syndrome equivalent has been reported** in other species (not retrieved; none found). Veterinary/zoonotic relevance: **not applicable** (non-transmissible genetic disorder).
- **Comparative biology:** the enzyme's EGF-domain hydroxylase function is evolutionarily conserved, underpinning the mouse model's validity for the craniofacial phenotype.

---

## 15. Model Organisms

- **Mouse (*Mus musculus*):** the principal disease model. **Asph-knockout mice** recapitulate the **craniofacial** aspect (foreshortened snout) and were used to support causality (Patel 2014, **PMID 24768550**). Prior independent *Asph*-null mouse work (historically linked to the junctin/junctate calcium-handling isoforms and developmental/cardiac/skeletal phenotypes) is relevant background but was not re-retrieved here.
- **In vitro / biochemical & structural systems:** recombinant human AspH enzymology and **X-ray crystallography** of wild-type and Traboulsi variants (R688Q, R735Q, R735W), with cosubstrate-screening assays — the key mechanistic model system (Hou et al. 2026, **PMID 41354343**).
- **Cell / computational models:** single-cell RNA-seq of ocular tissue (ciliary epithelium) and in-silico structural modeling of variant effects on cbEGF calcium binding (Chen 2024, **PMID 38788814**); in-silico prediction of calcium-binding effects underlying cardiac involvement (Senthil 2021, **PMID 33251883**).
- **Phenotype recapitulation / limitations:** the mouse captures craniofacial features; **ectopia lentis** (the human-defining feature) is not well documented in the mouse model, a notable limitation. No zebrafish/Drosophila/C. elegans/organoid/iPSC disease models were retrieved.

---

## Key References (retrieved this session via Europe PMC)

1. Patel N, Khan AO, Mansour A, … Traboulsi EI, Alkuraya FS. *Mutations in ASPH cause … Traboulsi syndrome.* **Am J Hum Genet 2014;94(5):755–759.** PMID **24768550**; DOI 10.1016/j.ajhg.2014.04.002; PMC4067561. *(Gene-discovery; Asph-KO mouse.)*
2. Jones G, Johnson K, … Suri M. *Traboulsi syndrome caused by mutations in ASPH: autosomal recessive disorder with overlapping features of Marfan syndrome.* **Eur J Med Genet 2022;65(10):104572.** PMID **35918038**; DOI 10.1016/j.ejmg.2022.104572. *(7 individuals/6 families; aortic root dilatation 5/7; echocardiography recommendation.)*
3. Lei C, Guo T, … Luo H. *WES identified a novel homozygous ASPH frameshift variant … in a Chinese family.* **Mol Genet Genomic Med 2021;9(1):e1553.** PMID **33217155**; DOI 10.1002/mgg3.1553; PMC7963421. *(c.1910del; VSD, lung bullae, pneumothorax; "18 individuals to date.")*
4. Van Hoorde T, … Leroy BP. *Expanding the clinical spectrum and management of Traboulsi syndrome: two siblings homozygous for a novel ASPH variant.* **Ophthalmic Genet 2021;42(4):493–499.** PMID **34018898**; DOI 10.1080/13816810.2021.1923039.
5. Senthil S, Sharma S, Vishwakarma S, Kaur I. *A novel mutation in ASPH associated with a rare form of Traboulsi syndrome.* **Ophthalmic Genet 2021;42(1):28–34.** PMID **33251883**; DOI 10.1080/13816810.2020.1836659.
6. Chen ZX, Jia WN, Sun Y, Jiang YX. *Genotype–phenotype profile of global ASPH-associated ectopia lentis and a Chinese cohort.* **Gene 2024;925:148600.** PMID **38788814**; DOI 10.1016/j.gene.2024.148600. *(Cardiac ↔ biallelic truncating; scRNA-seq ASPH/FBN1/FBN2/LTBP2.)*
7. Ibarra-Ramírez M, … Mohamed-Noriega J. *A New Case Report of Traboulsi Syndrome: Literature Review and Genotype–Phenotype Correlations.* **Genes 2024;15(9):1120.** PMID **39336711**; DOI 10.3390/genes15091120; PMC11431244. *(28 documented cases; 17 variants; bleb genotype correlation.)*
8. Hou CX, Brasnett A, Rabe P, Schofield CJ, Brewitz L. *Structural and functional consequences of AspH variants causing Traboulsi syndrome.* **J Biol Chem 2026;302(2):111008.** PMID **41354343**; DOI 10.1016/j.jbc.2025.111008; PMC12816917. *(Enzymology/crystallography; 2-oxoacid rescue.)*
9. Velamala IP, Verma A, Narula R, Chattannavar G, Senthil S. *ASPH-related ectopia lentis revisited.* **Ophthalmic Genet 2026;47(4):372–379.** PMID **41871893**; DOI 10.1080/13816810.2026.2635608. *(7 individuals/14 eyes; glaucoma 50%, cardiac 71%; surgical approach.)*
10. Lima FL, … De Marco L. *Traboulsi syndrome without Marfan features … novel homozygous ASPH variant with heterozygous FBN1 variant.* **Ophthalmic Genet 2023;44(4):366–370.** PMID **37133842**; DOI 10.1080/13816810.2023.2206888.
11. Shanmugam PM, et al. *Recurrent unintentional filtering blebs after vitrectomy.* **Indian J Ophthalmol 2020;68(4):660–662.** PMID **32174599**; PMC7210861. *(p.Arg688Gln.)*

*Additional retrieved records (abstract-level): Alhemidan et al., Saudi J Ophthalmol 2026 (c.2062C>T, p.Arg688*; 3 children, Saudi family); Khouri et al., Ophthalmic Genet 2026, PMID 42203680 (US male, optic disc edema, exon-25 variant).*

**Ontology sources:** EBI OLS4 (UBERON, GO, CL, CHEBI, HP, NCIT, HGNC, MONDO). **Not retrievable this session (flagged in-text):** HPO disease-annotation frequencies (ontology.jax.org/Monarch blocked), Orphanet ORPHA number, ICD-10/11 codes, MeSH descriptor, and NCBI Gene/NCBITaxon CURIEs for orthologs.

The background `sleep` (a timing helper, now finished) was the only outstanding task — nothing further is needed. The comprehensive research report on **Traboulsi Syndrome (ASPH / FDLAB)** is complete and delivered above, covering all 15 sections with primary-literature citations (PMIDs) and ontology CURIEs.

A quick note on what I could and couldn't retrieve this session, since it affects a few sections:
- **Fully sourced via Europe PMC REST API:** all 11 key primary papers (2014 discovery through 2026 structural/clinical studies), including exact variant nomenclature, the 28-case literature tally, genotype–phenotype correlations (cardiac ↔ truncating variants; blebs ↔ missense), and the mechanistic enzymology.
- **Ontology terms via EBI OLS4:** MONDO, HGNC, HP, GO, UBERON, CL, CHEBI, NCIT IDs are confirmed lookups.
- **Blocked by the proxy/bot-challenges (flagged in-text, not filled from memory):** the HPO disease-annotation **frequency** file, and the Orphanet ORPHA number / ICD-10–11 codes / MeSH descriptor / NCBI Gene ortholog IDs. These are the only gaps, each marked *not available* in the relevant section rather than guessed.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 27 |
| Resolved | 23 |
| Unresolved (possible confabulation) | 4 |
| Unverifiable | 0 |
| Quoted claims checked | 3 |
| Quoted claims found in source | 3 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 23 |
| On topic | 18 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1016/j.ajhg.2014.04.002` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1002/mgg3.1553` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1080/13816810.2021.1923039` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1080/13816810.2026.2635608` (1 mention) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 57 |
| Resolved | 45 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 1 |
| Unverifiable | 1 |
| Not in the configured ontologies | 10 |
| Terms whose name was checked | 43 |
| Terms named correctly | 43 |
| Terms named as a **different** term | 0 |

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `GO:0018193` (obsolete peptidyl-amino acid modification) (1 mention)

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `EXT_ID:41354343` (2 mentions)
- `EXT_ID:41871893` (2 mentions)
- `EXT_ID:38788814` (2 mentions)
- `EXT_ID:39336711` (2 mentions)
- `EXT_ID:35918038` (2 mentions)
- `EXT_ID:33251883` (2 mentions)
- `EXT_ID:37133842` (2 mentions)
- `EXT_ID:32174599` (2 mentions)
- `EXT_ID:24768550` (3 mentions)
- `OMIM:601552` (5 mentions)

45 of 57 terms resolved to a current term; the rest could not be looked up either way.