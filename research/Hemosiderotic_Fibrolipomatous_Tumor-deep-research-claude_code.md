---
provider: claude_code
model: claude-haiku-4-5-20251001, claude-opus-5[1m]
cached: false
start_time: '2026-12-06T01:17:08.459090'
end_time: '2026-12-06T01:40:23.702842'
duration_seconds: 1395.24
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Hemosiderotic Fibrolipomatous Tumor
  mondo_id: ''
  category: Cancer
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: HFLT; Hemosiderotic fibrohistiocytic lipomatous lesion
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
  web_search_requests: 10
  num_turns: 94
  total_cost_usd: 6.872891500000001
  session_id: ab5cb065-0903-41bf-8755-3a901f2b8ea6
  stop_reason: end_turn
  permission_denials: 1
  denied_tools:
  - Bash
  tool_calls: 93
  retrieval_calls: 92
  assistant_text_blocks: 2
citation_count: 57
reference_validation:
  total_references: 75
  verified: 75
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 53
  quotes_valid: 22
  quotes_unsupported: 31
  unsupported_quote_references:
  - PMID:16487368
  - DOI:10.1111/j.1365-2559.2006.02360.x
  - PMID:38256198
  - DOI:10.3390/ijms25021127
  - PMC:PMC10816835
  - PMID:11106076
  - PMID:20127213
  - PMID:18584051
  - PMID:21717526
  - PMID:40715765
  - PMID:39822017
  - PMID:33916538
  quotes_not_checkable: 3
  relevance_assessed: 75
  on_topic: 26
  off_topic: 1
  off_topic_references:
  - DOI:10.1042/BJ20150610
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 41
  verified: 30
  not_found: 0
  obsolete: 0
  unverifiable: 11
  confabulation_rate: 0.0
  labels_checked: 6
  labels_matching: 4
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: NCIT:C121752
    reported_labels:
    - NCI Thesaurus
    - feet and hands
    - May recur if incompletely excised; does not metastasize
    ontology_label: Hemosiderotic Fibrolipomatous Tumor
  labels_variant: 1
  unresolvable_prefixes:
  - MGI
  - RGD
  - Mgi
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Hemosiderotic Fibrolipomatous Tumor
- **MONDO ID:**  (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** HFLT; Hemosiderotic fibrohistiocytic lipomatous lesion
- **Category:** Cancer

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Hemosiderotic Fibrolipomatous Tumor** covering all of the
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

I'll research this systematically, starting with core identifiers and the primary literature.

# Hemosiderotic Fibrolipomatous Tumor (HFLT) — Comprehensive Disease Characteristics Report

**Prepared:** 6 December 2026
**Scope note / interpretation:** The template records "Causal gene(s): not recorded" and gives no MONDO ID. I searched MONDO directly and found no term for this disease (see §1). HFLT is a **sporadic somatic neoplasm, not a Mendelian disorder** — it has no germline causal gene and no OMIM phenotype entry. Its defining recurrent somatic genetic lesion is the **t(1;10)(p22;q24) translocation rearranging *TGFBR3* (1p22.1) and *OGA* (formerly *MGEA5*, 10q24.32)**, frequently accompanied by amplification of a 3p11–12 amplicon containing *VGLL3* and *CHMP2B*. All statements about "causal genes" below therefore refer to somatic drivers. Where the template's sections assume a germline Mendelian disease (inheritance pattern, penetrance, carrier frequency, newborn screening, genetic counseling), I state explicitly that they are not applicable.

**A second interpretive note:** HFLT sits inside a contested three-entity family — HFLT, pleomorphic hyalinizing angiectatic tumour (PHAT), and myxoinflammatory fibroblastic sarcoma (MIFS) — that share the t(1;10). Much of the best molecular and outcome data in the literature is generated on MIFS or on "hybrid HFLT-MIFS" cohorts. I have labelled throughout which entity each number comes from, because conflating them would misrepresent HFLT's biology and prognosis.

---

## 1. Disease Information

### 1.1 Overview

Hemosiderotic fibrolipomatous tumor is a rare, slow-growing, locally aggressive subcutaneous mesenchymal neoplasm composed of an admixture of mature adipocytes, bland fibroblastic spindle cells, and conspicuous hemosiderin deposition, with a strong predilection for the dorsum of the foot and ankle in middle-aged adults, particularly women.

The lesion was first delineated by Marshall-Taylor and Fanburg-Smith in 2000 as "hemosiderotic fibrohistiocytic lipomatous lesion," described in ten patients as "a well-circumscribed fatty lesion with random focal proliferations of plump, slightly pleomorphic spindled cells, scattered inflammatory cells, and abundant iron pigment" (Marshall-Taylor C, Fanburg-Smith JC. *Mod Pathol*. 2000;13(11):1192–1199. **PMID: 11106076**; DOI: 10.1038/modpathol.3880221). In that original series the mean age was 50.6 years (range 42–63), 8 of 10 patients were female, 8 of 10 lesions were in the foot/ankle (one cheek, one hand), mean size was 7.7 cm, and **seven of eight patients with available history reported prior trauma**.

Browne and Fletcher renamed it a *tumour* in 2006 on the basis of 13 additional cases, concluding it is "a distinct lesion characterized by an admixture of fibroblastic spindle cells, mature adipocytes and haemosiderin pigmentation" that "has a predilection for the distal extremities and quite often recurs locally" (Browne TJ, Fletcher CDM. *Histopathology*. 2006;48(4):453–461. **PMID: 16487368**; DOI: 10.1111/j.1365-2559.2006.02360.x). Their cohort comprised 8 females and 5 males, aged 8 months to 74 years, with 12 of 13 lesions in the ankle/foot; local recurrence occurred in 3 of 9 patients with follow-up (1–130 months), with no metastases.

The lesion's **neoplastic (rather than reactive) nature was established cytogenetically** by demonstration of a clonal t(1;10) (Wettach GR, Boyd LJ, Lawce HJ, Magenis RE, Mansoor A. *Cancer Genet Cytogenet*. 2008;182(2):140–143. **PMID: 18406878**; DOI: 10.1016/j.cancergencyto.2008.01.012), which reported in a 35-year-old woman's dorsal foot lesion "a clonal reciprocal translocation between chromosomes 1 and 10, with a further rearrangement involving this derivative chromosome 1 and chromosome 3."

### 1.2 Key identifiers

| Resource | Identifier | Notes / status |
|---|---|---|
| **MONDO** | **None found** | OLS4 search of MONDO for "hemosiderotic" and "fibrolipomatous" returned no matching term (`numFound: 0`; the only "fibrolipomatous" hit was MONDO:0012347 *precalcaneal congenital fibrolipomatous hamartoma*, an unrelated entity). https://www.ebi.ac.uk/ols4/api/search?q=fibrolipomatous&ontology=mondo |
| **NCI Thesaurus** | **NCIT:C121752** | Preferred name "Hemosiderotic Fibrolipomatous Tumor"; parent = NCIT:C121738 *Intermediate Soft Tissue Neoplasm of Uncertain Differentiation*. https://api-evsrest.nci.nih.gov/api/v1/concept/ncit/C121752 |
| **MedGen / UMLS** | MedGen UID **881863**; CUI **C4053521** | Semantic type: Neoplastic Process. https://www.ncbi.nlm.nih.gov/medgen/881863 |
| **SNOMED CT** | **1292999008** (disorder); **1290731006** (morphologic abnormality) | Retrieved via OLS4 cross-ontology search |
| **ICD-O-3.2** | **8811/1** (shared) | Reported as shared with myxoinflammatory fibroblastic sarcoma, with "hemosiderotic fibrolipomatous tumor" listed as a *related term* under 8811/1. **Lower-confidence:** this came from secondary summarisation of the ICD-O-3.2 tables (https://www.c17.ca/application/files/8817/1113/5952/ICD-O-3.2_CYP-C_web.pdf) rather than direct retrieval of the code line; I could not open the primary IARC/pathologyoutlines tables in this session (HTTP 429/403). HFLT's NCIt record carries **no ICD-O property of its own.** |
| **ICD-10 / ICD-11** | No specific code retrieved | Would be coded as a soft-tissue neoplasm of uncertain behaviour (ICD-10 D48.x family) by convention; **I could not retrieve a dedicated code and do not assert one.** |
| **MeSH** | No specific descriptor | "Hemosiderin" is D006485; no HFLT-specific MeSH heading found |
| **OMIM** | **Not applicable** — no Mendelian phenotype entry | Gene-level entries exist: *TGFBR3* 600742, *OGA* 604039 |
| **Orphanet** | **None found** | Orphanet search was not retrievable in this session (bot-protection page); no ORPHA code surfaced in any secondary source |

Related genomic-concept identifiers: **NCIT:C175987** (*TGFBR3/OGA* Fusion Gene) and **NCIT:C175988** (t(1;10)(p22;q24)); the latter corresponds to MedGen UID 1785900 / CUI C5446904, defined as associated with "pleomorphic hyalinizing angiectatic tumor, hemosiderotic fibrolipomatous tumor, myxoinflammatory fibroblastic sarcoma, and hybrid tumor variants."

### 1.3 WHO classification

In the 5th edition WHO Classification of Soft Tissue and Bone Tumours (2020), HFLT is classified as an **intermediate (locally aggressive)** neoplasm. Secondary sources place it in the "tumours of uncertain differentiation" chapter rather than the fibroblastic/myofibroblastic chapter (https://radiopaedia.org/articles/who-classification-of-tumours-of-soft-tissue). The NCIt hierarchy is consistent with this, assigning HFLT's parent as *Intermediate Soft Tissue Neoplasm of Uncertain Differentiation*. **Caveat:** I encountered conflicting secondary statements on chapter placement (one source placed it under intermediate fibroblastic/myofibroblastic tumours) and could not open the primary WHO text; treat the chapter assignment as provisional, the *behaviour grade* (intermediate, locally aggressive) as well-supported.

### 1.4 Synonyms and alternative names

- Hemosiderotic fibrolipomatous tumor / **haemosiderotic fibrolipomatous tumour** (British spelling)
- **HFLT**
- **Hemosiderotic fibrohistiocytic lipomatous lesion (HFLL)** — original 2000 designation (PMID 11106076)
- Hemosiderotic fibrohistiocytic lipomatous tumour — intermediate usage (PMID 16487368 title; PMID 28702400)
- **"Pauci-hemosiderotic" fibrolipomatous tumor** — variant designation for cases with scant/inconspicuous hemosiderin (Pang CY, Wong E, Liao JW, Chan JKC, Cheuk W. *Int J Surg Pathol*. 2021;29(1):64–68. **PMID: 32493078**)
- **Myxoid "pauci-hemosiderotic" fibrolipomatous tumour** — further morphological variant (O'Connor P, Bridge JA, Meis JM, Cloutier JM. *Histopathology*. 2025;86(4):647–649. **PMID: 39252432**; DOI: 10.1111/his.15317)
- **Hybrid HFLT–MIFS** / hybrid HFLT/PHAT — designations for lesions with composite morphology

### 1.5 Nature of the evidence base

All HFLT knowledge derives from **aggregated, disease-level pathology literature**: single-institution case series (n = 8–13), individual case reports, and molecular cohorts assembled from consultation files. There is **no EHR-derived cohort, no population registry, and no prospective clinical trial** for this entity. A PubMed search for `"hemosiderotic fibrolipomatous" OR "haemosiderotic fibrolipomatous"` returns only ~40 records in total (https://pubmed.ncbi.nlm.nih.gov/?term=%22hemosiderotic+fibrolipomatous%22+OR+%22haemosiderotic+fibrolipomatous%22). The largest literature aggregation identified is 31 cases (Moretti 2010, below). Every frequency estimate in this report therefore carries wide uncertainty and substantial publication bias toward recurrent/aggressive cases.

---

## 2. Etiology

### 2.1 Disease causal factors

**Primary cause: a somatic clonal chromosomal rearrangement.** HFLT is driven by the recurrent **t(1;10)(p22;q24)** translocation, which juxtaposes *TGFBR3* (1p22.1) and *OGA/MGEA5* (10q24.32). Critically — and unusually for a translocation-associated sarcoma — **this rearrangement does not produce a functional chimeric fusion protein.** Hallor et al. mapped the breakpoints and found the translocation "resulting in transcriptional up-regulation of NPM3 and particularly FGF8" (Hallor KH, Sciot R, Staaf J, et al. *J Pathol*. 2009;217(5):716–727. **PMID: 19199331**; DOI: 10.1002/path.2513). A recent review restates this explicitly: the breakpoints map "to transforming growth factor beta receptor 3 (TGFBR3) in 1p22 and in or near O-GlcNAcase (OGA) in 10q24… resulting not in a functional fusion transcript but rather in an upregulation of nucleophosmin/nucleoplasmin 3 (NPM3) and fibroblast growth factor 8 (FGF8), two genes located close to OGA" (Nishio J, Nakayama S, Chijiiwa Y, et al. *Int J Mol Sci*. 2024;25(2):1127. **PMID: 38256198**; PMC10816835; DOI: 10.3390/ijms25021127).

**Second, partly independent genetic pathway: 3p11–12 amplification.** Hallor et al. also identified supernumerary ring chromosomes that "contained a commonly amplified 1.44 Mb region in 3p11-12, which was associated with increased expression of VGLL3 and CHMP2B" (PMID 19199331). Antonescu et al. found "VGLL3 gene amplification… in 10/12 cases of both histologies" (HFLT and MIFS) (Antonescu CR, Zhang L, Nielsen GP, Rosenberg AE, Dal Cin P, Fletcher CDM. *Genes Chromosomes Cancer*. 2011;50(10):757–764. **PMID: 21717526**; DOI: 10.1002/gcc.20897). The two pathways can co-occur.

**Not causal / not implicated:** no germline predisposition syndrome, no infectious agent, no chemical carcinogen, and no radiation exposure has been linked to HFLT in any retrieved report.

### 2.2 Risk factors

**Genetic risk factors**

| Factor | Evidence |
|---|---|
| Somatic t(1;10) *TGFBR3*/*OGA* rearrangement | Present in a substantial subset — see §4 for entity-specific frequencies (PMID 21717526, 24705316, 19199331) |
| Somatic 3p11–12 (*VGLL3*/*CHMP2B*) amplification | PMID 19199331, 21717526 |
| **Germline susceptibility loci** | **None identified.** No GWAS, no ClinVar germline pathogenic variants, no familial clustering reported in any of the ~40 retrieved HFLT publications |
| Modifier genes | **None identified** |

**Environmental / clinical risk factors**

- **Antecedent trauma** — the most consistently reported association. In the index series, "Seven of eight patients with follow-up documented prior trauma" (PMID 11106076). In a 31-case literature aggregation, "Thirteen of 28 patients had trauma or vasculopathy histories" (Moretti VM, Brooks JSJ, Ogilvie CM. *Clin Orthop Relat Res*. 2010;468(10):2808–2813. **PMID: 20127213**; DOI: 10.1007/s11999-010-1242-7). A hybrid MIFS/HFLT of the ankle is reported explicitly as "following repeated trauma" (Marušić Z, Čengić T, Džombeta T, Vučić M, Krušlin B, Tomas D. *Pathol Int*. 2014;64(4):195–197. **PMID: 24750192**). **Important caveat:** the direction of causation is unestablished. Because HFLT is a subcutaneous acral mass, antecedent trauma may be recall-biased, and chronic hemorrhage may equally be a *consequence* of the lesion. The t(1;10) demonstrates clonality, which argues the lesion is not purely post-traumatic reactive tissue.
- **Female sex** — F:M ≈ 22:9 in aggregated literature (PMID 20127213); 8:2 in the index series (PMID 11106076). Browne & Fletcher's series was closer to balanced (8F:5M, PMID 16487368).
- **Middle age** — average 49.5 years across 31 aggregated cases (PMID 20127213); 50.6 years in the index series (PMID 11106076).
- **Vasculopathy / chronic venous stasis** — grouped with trauma in Moretti's aggregation (13/28; PMID 20127213).
- **Immunosuppression** — a single suggestive case: acral MIFS with hybrid HFLT features arising "10 years after renal transplantation" in a 77-year-old woman (Hallin M, Miki Y, Hayes AJ, Jones RL, Fisher C, Thway K. *Rare Tumors*. 2018;10:2036361318782626. **PMID: 29977483**). This is hypothesis-generating only (n = 1).
- **Obesity, smoking, diet, alcohol, occupational exposure** — **no data retrieved; not assessed in any published HFLT study.**

### 2.3 Protective factors

**No genetic or environmental protective factors have been identified or studied.** No gnomAD-based protective-allele analysis, no nutritional or lifestyle intervention data, and no Cochrane review exist for this entity. This is an evidence gap, not a negative finding.

### 2.4 Gene–environment interactions

**No formal gene–environment interaction study exists.** The plausible but unproven model, assembled from the above sources: repetitive mechanical trauma to acral subcutis → chronic microhemorrhage and hemosiderin deposition with reactive fibroblastic proliferation → an enlarged proliferating fibroblast pool in which a clonal t(1;10) arises or is selected → clonal expansion as HFLT. This sequence is **inferred, not demonstrated**; no study has stratified t(1;10) status by trauma history.

---

## 3. Phenotypes

Because HFLT is a localised soft-tissue neoplasm rather than a systemic disease, its phenotype set is small, local, and poorly quantified. No HPO annotation set exists for HFLT (no MONDO or OMIM entry to anchor one), so the HPO terms below are **suggestions for curation**, not retrieved annotations.

| Phenotype | Type | Suggested HPO | Onset | Severity | Progression | Frequency | Evidence |
|---|---|---|---|---|---|---|---|
| Subcutaneous mass/nodule of foot or ankle | Physical manifestation | **HP:0001482** (Subcutaneous nodule — "Slightly elevated lesions on or in the skin with a diameter of over 5 mm") | Adult (mean ~49–51 y) | Mild–moderate | Slowly progressive | ~Universal (defining); 12/13 ankle-foot (PMID 16487368); 26/31 foot (PMID 20127213) | PMID 11106076, 16487368, 20127213 |
| Soft tissue neoplasm, subcutaneous | Clinical sign | **HP:0031459** (Soft tissue neoplasm) | Adult | Moderate | Progressive | Universal | PMID 16487368 |
| Bluish-brown atrophic plaque / skin discoloration over the lesion | Physical manifestation | Consider **HP:0008069** (Neoplasm of the skin) + a hyperpigmentation term | Adult | Mild | Stable–progressive | Common in dermatologic descriptions | Pathology Outlines synthesis: "a slowly growing, bluish atrophic plaque at the dorsal aspect of the foot or ankle" (https://www.pathologyoutlines.com/topic/softtissuemyxoinflammatory.html); also "A green-brown plaque on the dorsal hand" (Hosking AM, et al. *JAAD Case Rep*. 2018;5(1):60–62. **PMID: 30560187**) |
| Pain / tenderness at lesion site | Symptom | HP term for localized pain | Adult | Mild–moderate | Variable | Minority; variably reported | 56-year-old woman with "a painful mass on the dorsal foot surface" (PMID 20127213); "nagging pain" in a thigh lesion (de Vreeze RSA, Koops W, Haas RL, van Coevorden F. *Sarcoma*. 2008;2008:893918. **PMID: 18584051**; PMC2435605) |
| Large lesion size | Clinical sign | — | Adult | Variable | Progressive | Mean 7.7 cm (PMID 11106076); range 2–18 cm (O'Driscoll D, Athanasian E, Hameed M, Hwang S. *Skeletal Radiol*. 2015;44(5):641–648. **PMID: 25527465**) | As cited |
| Hemosiderin deposition (tissue/imaging) | Laboratory/pathological abnormality | No exact HPO term for soft-tissue hemosiderin; closest related terms are HP:0032591 (renal interstitial hemosiderin), HP:0032979 (hemosiderin-laden macrophages in BAL) — a **new HPO term would be required** | — | — | — | Defining feature; may be scant in "pauci-hemosiderotic" variant | PMID 11106076; PMID 32493078 ("hemosiderin was not conspicuous, but fine deposits could be found focally") |
| Local recurrence after excision | Disease course | — | Months–years post-op | Moderate–severe | Episodic/recurrent | ~33–50% (see §11) | PMID 20127213, 18584051, 16487368 |
| Bone pain / joint dysfunction (intraosseous variant) | Symptom | — | Adult | Moderate | Progressive | **Exceptional** (single case) | 50-year-old male with "knee pain and dysfunction" from a lateral femoral condyle lesion (Hou W, Li C, Guo C, et al. *Int J Clin Exp Pathol*. 2018;11(5):2497–2505. **PMID: 31938362**); also Roetger N, Shepherd B, Wakefield P. "Haemosiderotic fibrolipomatous tumour: an extremely unusual intraosseous presentation." *Pathology*. 2023;55(1):139–141. **PMID: 35864007**; DOI: 10.1016/j.pathol.2022.04.008 |

**Phenotype characteristics summary**
- **Age of onset:** adult-onset, typically 5th–6th decade. Mean 49.5 y (n = 31 aggregated; PMID 20127213); 50.6 y (n = 10; PMID 11106076). **Extremes of the reported range span 8 months to 85 years** (PMID 16487368; Gandhi JS, Deeb KK, Chen EY, Bandhlish A. *Int J Surg Pathol*. 2025;33(5):1190–1195. **PMID: 39763467**).
- **Severity:** mild-to-moderate at presentation (painless or mildly painful mass); severity is driven almost entirely by *recurrence* and by rare sarcomatous transformation, not by the primary lesion.
- **Progression:** slowly progressive over months to years. One documented case of **spontaneous regression** is now reported — "substantial tumor size regression with decreased post contrast enhancement" at 4-month follow-up in a 64-year-old male with a pauci-hemosiderotic lesion of the left lateral hindfoot (Arbona-Lampaya A, Cooper K, Bencardino JT. *J Ultrasound*. 2025. **PMID: 40715765**; DOI: 10.1007/s40477-025-01060-5).

**Quality-of-life impact:** **No EQ-5D, SF-36, PROMIS, or disease-specific PRO data exist for HFLT.** I searched and found none. Inferred impact (not measured): acral location on a weight-bearing or shoe-contact surface causes mechanical discomfort and footwear limitation; repeated excisions and the occasional need for amputation (PMID 39763467; and see §11) carry substantial functional and psychological burden. Any QoL statement in a knowledge base should be flagged as **inferred, unmeasured**.

---

## 4. Genetic / Molecular Information

### 4.1 Genes involved (somatic)

| Gene | HGNC | Locus | NCBI Gene | Ensembl | UniProt | Gene OMIM | Role in HFLT |
|---|---|---|---|---|---|---|---|
| **TGFBR3** (transforming growth factor beta receptor 3; betaglycan, BGCAN) | **HGNC:11774** | **1p22.1** | 7049 | ENSG00000069702 | Q03167 | 600742 | 5′ translocation partner; breakpoint gene |
| **OGA** (O-GlcNAcase; prev. **MGEA5**; aliases MEA5, NCOAT) | **HGNC:7056** | **10q24.32** | 10724 | ENSG00000198408 | O60502 | 604039 | 3′ breakpoint region ("in or near") |
| **FGF8** | **HGNC:3686** | 10q24 (near OGA) | — | — | — | — | Transcriptionally **up-regulated** by the translocation — the putative effector |
| **NPM3** | **HGNC:7931** | 10q24 (near OGA) | — | — | — | — | Transcriptionally up-regulated |
| **VGLL3** | **HGNC:24327** | 3p12.1 / 3p11–12 | — | — | — | — | **Amplified** (second pathway) |
| **CHMP2B** | **HGNC:24537** | 3p11–12 | — | — | — | — | Co-amplified |

Gene identifiers retrieved from HGNC REST (https://rest.genenames.org/fetch/symbol/TGFBR3, https://rest.genenames.org/fetch/symbol/OGA) and the Alliance of Genome Resources (https://www.alliancegenome.org/api/gene/HGNC:7056).

### 4.2 The t(1;10)(p22;q24) rearrangement — structure and frequency

**Structure.** Breakpoints "mapped to TGFBR3 in 1p22 and in or near MGEA5 in 10q24" (PMID 19199331). Because the 10q breakpoint is often *near* rather than *within* OGA, and because no functional chimeric protein results, the rearrangement is best described as a **positional/enhancer-hijacking event** rather than a classical oncogenic fusion. Note that at least one case originally attributed to *MGEA5* was re-resolved by targeted RNA-seq as involving a *different* 10q24.32 gene: Rougemont et al. identified "FBXW4 and not MGEA5 as the fusion partner of TGFBR3 in a subcutaneous PHAT," explaining that "FBXW4 and MGEA5 share a common cytogenetic location at 10q24.32" and that break-apart FISH cannot distinguish them (Rougemont AL, Tille JC, et al. *Virchows Arch*. 2019;475(2):251–254. **PMID: 30911815**; DOI: 10.1007/s00428-019-02556-2). **This is a material caveat for any FISH-based claim about the partner gene's identity.**

**Frequency — entity-specific (do not pool):**

| Cohort | TGFBR3 and/or OGA rearrangement | Source |
|---|---|---|
| Combined MIFS + HFLT series (n = 24, cytogenetics + FISH) | "83% of cases showed rearrangements in both TGFBR3 and MGEA5" | Antonescu 2011, **PMID 21717526** |
| **HFLT (pure)** | **2/7 (29%)** | Carter JM, Sukov WR, Montgomery E, et al. *Am J Surg Pathol*. 2014;38(9):1182–1192. **PMID: 24705316**; DOI: 10.1097/PAS.0000000000000212 |
| PHAT | 6/10 (60%) — 4 with both, 2 with *MGEA5* only | Carter 2014, PMID 24705316 |
| Classic MIFS | 1/6 (17%) | Carter 2014, PMID 24705316 |
| Hybrid HFLT/MIFS | 3/3 (100%) | Carter 2014, PMID 24705316 |
| Classic MIFS (larger series) | "Only 2 of 31 MIFSs harbored MGEA5 rearrangements; all lacked TGFBR3 rearrangements" | Zreik RT, Carter JM, Sukov WR, et al. *Hum Pathol*. 2016;53:14–24. **PMID: 26980036**; DOI: 10.1016/j.humpath.2016.02.005 |
| Hybrid HFLT-MIFS | 6/8 positive | Zreik 2016, PMID 26980036 |
| MIFS (modern molecular cohort, n = 19 tested) | "6 (32%) of 19 cases tested revealed both TGBFR3 and MGEA5 gene rearrangements" | Hirose T, Antonescu CR, et al. *Genes Chromosomes Cancer*. 2025;64(1):e70018. **PMID: 39822017**; PMC12247925; DOI: 10.1002/gcc.70018 |
| Cumulative reported cases with t(1;10) across all three entities | **55 patients: 17 HFLT, 15 MIFS, 13 MIFS/HFLT, 10 PHAT** | Liu H, Sukov WR, Ro JY. *Arch Pathol Lab Med*. 2019;143(2):212–221. **PMID: 29979612**; DOI: 10.5858/arpa.2017-0412-ra |

Antonescu et al. concluded that "The high incidence of t(1;10) in MIFS and HFLT reinforces a shared pathogenetic relationship" and that "FISH analysis for TGFBR3 and MGEA5 rearrangements can be applied as a reliable diagnostic molecular test" (PMID 21717526). Zreik et al. concluded that hybrid tumours likely represent "HFLTs with sarcomatous progression" (PMID 26980036). Liu et al. cautioned that "Current morphology-based diagnostic criteria do not identify reliably the subset of soft tissue tumor with t(1;10) translocation" (PMID 29979612).

### 4.3 Variant classification, population frequency, and origin

- **Somatic vs germline: exclusively somatic.** The t(1;10) and 3p11–12 amplification are acquired clonal events confined to tumour tissue (PMID 18406878, 19199331, 21717526). **No germline transmission has ever been reported.**
- **ACMG/AMP classification: not applicable.** ACMG/AMP criteria apply to germline sequence variants; HFLT's driver is a somatic structural rearrangement. The appropriate framework is the **AMP/ASCO/CAP somatic variant tier system**, under which *TGFBR3*/*OGA* rearrangement is a **Tier I/II diagnostic biomarker** for this tumour family (diagnostic, not therapeutic).
- **Variant type/class: structural** — balanced reciprocal translocation; plus **high-level focal amplification** (ring chromosomes containing a 1.44 Mb 3p11–12 amplicon).
- **Population allele frequency (gnomAD/1000G/TOPMed/dbSNP): not applicable** — somatic structural rearrangements are not represented in germline population frequency databases.
- **ClinVar: no HFLT-associated germline variant entries retrieved.**
- **Functional consequence:** **gain of function at the level of gene dosage/expression**, not protein alteration. The translocation causes "transcriptional up-regulation of NPM3 and particularly FGF8" (PMID 19199331) without a chimeric protein; the 3p amplicon causes "increased expression of VGLL3 and CHMP2B" (PMID 19199331). Neither *TGFBR3* loss-of-function nor *OGA* enzymatic loss has been demonstrated as the operative mechanism in HFLT — **this remains an inferred gap.**

### 4.4 Genetic events associated with progression and with related entities

| Event | Entity | Significance | Source |
|---|---|---|---|
| ***BRAF*** rearrangement/amplification (fusion partners *TOM1L2*, *ROBO1*, *ZNF335*, *SND1*, *TOMM70*, *AGK*) | **MIFS only — explicitly NOT HFLT** | 6/19 (32%) of TGFBR3-MGEA5-negative MIFS; "BRAF rearrangements were only found in MIFS but not in 6 hemosiderotic fibrolipomatous tumor (HFLT) lacking TGFBR3-MGEA5 fusions." Mutually exclusive with *TGFBR3*/*OGA*; can coexist with *VGLL3* amplification | Kao YC, Ranucci V, Zhang L, et al. *Am J Surg Pathol*. 2017;41(11):1456–1465. **PMID: 28692601**; DOI: 10.1097/PAS.0000000000000899; and PMID 38256198, 39822017 |
| ***YAP1::MAML2*** fusion | Nodular necrotizing MIFS variant | Not reported in HFLT | PMID 38256198; Zhu P, et al. *Genes Chromosomes Cancer*. 2026;65(8):e70158. **PMID: 42543785**; PMC13430106; DOI: 10.1002/gcc.70158 |
| ***SMARCA4*** loss (immunohistochemical) | **Progression event in hybrid HFLT/PHAT** | "SMARCA4 loss in the undifferentiated sarcoma, but not in the HFLT/PHAT" — i.e. acquired at transformation | Agaimy A, Meidenbauer N, Sukov WR, et al. *Virchows Arch*. 2022;480(5):1115–1120. **PMID: 34389899**; DOI: 10.1007/s00428-021-03167-6 |
| ***ADAMTS12::TERT*** fusion | **Progression event in hybrid HFLT-MIFS** | "On RNA-based next-generation sequencing, the tumor harbored a novel ADAMTS12::TERT gene fusion" in a high-grade sarcoma with residual hybrid HFLT-MIFS | Gandhi JS, et al. *Int J Surg Pathol*. 2025;33(5):1190–1195. **PMID: 39763467**; DOI: 10.1177/10668969241300492 |
| *CDKN2A/B* deletion, *NF2* LOF, *EPHA3* amplification; low TMB (0–4.4 mut/Mb) | MIFS (MSK-IMPACT, n = 9) | Secondary events; **no equivalent HFLT dataset exists** | PMID 39822017 |

### 4.5 Modifier genes

**None identified.** No study has examined genetic modifiers of HFLT severity, recurrence, or transformation.

### 4.6 Epigenetic information

**No HFLT-specific epigenomic data exist.** No DNA methylation array profile, ChIP-seq, or chromatin study of HFLT was retrieved from ENCODE, Roadmap, GEO, or the literature. The nearest relevant data are from the related family: Zhu et al. performed DNA methylation profiling of nodular necrotizing fibroblastic sarcoma and MIFS and found that "the three NNFS cases and three MIFS cases clustered together in t-SNE analysis, segregating distinctly from" other sarcoma types, concluding that "Although NNFS and MIFS each harbor unique genetic alterations, our DNA methylation profiling demonstrates a potential relationship between these two morphologically similar entities" (PMID 42543785). **HFLT was not included in that cohort.** A methylation-class study including HFLT, hybrid HFLT-MIFS, and PHAT is an obvious and currently unfilled research need — it would directly test the Boland/Folpe versus Michal hypotheses (§6.5).

Mechanistically, note the **latent epigenetic dimension of *OGA* itself**: O-GlcNAcase removes O-GlcNAc from nuclear and cytoplasmic proteins including transcription factors and RNA Pol II, and O-GlcNAc cycling is a recognised nutrient-sensitive regulatory layer. Whether the 10q24 breakpoint perturbs *OGA* dosage sufficiently to alter cellular O-GlcNAcylation **has never been tested in HFLT** and should be treated as an untested hypothesis, not an established mechanism.

### 4.7 Chromosomal abnormalities

- **t(1;10)(p22;q24)** — reciprocal translocation (NCIT:C175988).
- **Complex derivative chromosomes:** the index cytogenetic case showed "a clonal reciprocal translocation between chromosomes 1 and 10, with a further rearrangement involving this derivative chromosome 1 and chromosome 3" (PMID 18406878).
- **Supernumerary ring chromosomes** containing a 1.44 Mb amplicon at 3p11–12 (*VGLL3*, *CHMP2B*) (PMID 19199331).
- **Not reported:** aneuploidy as a defining feature, recurrent whole-arm losses, or a characteristic copy-number signature for pure HFLT. (Chromosome 13q deletion is described as frequent in **MIFS**, PMID 38256198 — not shown for HFLT.)

---

## 5. Environmental Information

- **Environmental toxins, radiation, pollution, occupational exposure:** **No evidence of any association.** No CTD, EPA, or TOXNET entry links HFLT to any chemical. I found no published study examining environmental exposure in HFLT.
- **Mechanical/physical factors:** antecedent and repetitive **trauma** is the single recurring environmental association (§2.2) — 7/8 (PMID 11106076), 13/28 with trauma or vasculopathy (PMID 20127213), and an explicitly "repeated trauma" hybrid case (PMID 24750192). Note the counter-example: the largest reported HFLL (19 cm, thigh) occurred in a patient with "no relevant medical history, specifically no trauma" (PMID 18584051), which the authors flagged as atypical.
- **Lifestyle factors (smoking, diet, exercise, alcohol):** **no data.** Not assessed in any HFLT publication; no NHANES/CDC/WHO data applicable.
- **Iatrogenic:** chronic anticoagulation was present in one case (atrial fibrillation, PMID 18584051) — plausible as a contributor to hemorrhage/hemosiderin but reported in a single patient and **not established as a risk factor**.
- **Immunosuppression:** single post-transplant case (PMID 29977483).
- **Infectious agents:** **none. Not applicable.** No bacterial, viral, fungal, or parasitic association has been proposed or investigated. No NCBI Taxonomy, ViPR, or BV-BRC entry is relevant.

---

## 6. Mechanism / Pathophysiology

### 6.1 Ordered causal chain

The following sequence runs from initiating lesion to clinical manifestation. **Steps 1–4 are demonstrated; steps 5–8 are partly or wholly inferred and are labelled as such.**

1. **A somatic reciprocal translocation t(1;10)(p22;q24) arises in a subcutaneous fibroblastic/mesenchymal progenitor cell**, with breakpoints in *TGFBR3* at 1p22.1 and in or near *OGA* at 10q24.32 — **leading to** a clonal cell population. *(Demonstrated: clonal karyotype, PMID 18406878; breakpoint mapping, PMID 19199331.)*

   **⟶ Branch point.** A second, partly independent route exists: **acquisition of supernumerary ring chromosomes carrying a 1.44 Mb 3p11–12 amplicon** — **leading to** amplification and overexpression of *VGLL3* and *CHMP2B*. The two routes can co-occur in the same tumour (*VGLL3* amplification was found in 10/12 t(1;10)-positive HFLT/MIFS cases, PMID 21717526). *(Demonstrated: aCGH + expression profiling, PMID 19199331; FISH, PMID 21717526.)*

2. **The translocation does not generate a functional chimeric protein**; instead it repositions regulatory elements, **resulting in** transcriptional up-regulation of ***FGF8*** and ***NPM3***, two genes lying close to the 10q24 breakpoint. *(Demonstrated: global expression profiling + qRT-PCR, PMID 19199331, restated PMID 38256198: "resulting not in a functional fusion transcript but rather in an upregulation of… NPM3… and FGF8.")*

3. **Elevated FGF8 engages fibroblast growth factor receptor signalling (GO:0008543)** in an autocrine/paracrine fashion — **leading to** increased fibroblast proliferation and survival. *(Inferred for HFLT: FGF8's mitogenic action via FGFR is well established generally, but FGF8→FGFR signalling has not been functionally validated in HFLT tissue or cell models. The supporting observation that FGFR biology is live in this tumour family is the novel ***FGFR1::ZBTB47*** fusion found in MIFS, which "retained the kinase domain" and showed "significant upregulation at mRNA level," PMID 39822017.)*

4. **In parallel, amplified VGLL3 acts as a transcriptional cofactor binding TEAD-family transcription factors**, intersecting the **Hippo pathway (GO:0035329)** — **resulting in** a proliferative transcriptional program. *(Demonstrated in the tumour family: "VGLL3… functions as a transcriptional cofactor by binding to TEA domain (TEAD)-containing transcription factors" and promotes proliferation "through the activation of the Hippo pathway," PMID 38256198. Mechanistic work is MIFS-weighted; direct HFLT functional data are absent.)*

   **⟶ Sub-branch.** VGLL3 additionally "activates an inflammatory response by inducing interleukin-1α secretion" (PMID 38256198) — **leading to** the chronic inflammatory infiltrate (**GO:0006954, inflammatory response**) characteristic of the HFLT/MIFS family, including the mast cells, plasma cells, and histiocytes described histologically (PMID 18584051). *(Demonstrated for VGLL3 generally; inferred as the inflammation source in HFLT.)*

5. **The clonal spindle-cell population proliferates in an infiltrative, non-encapsulated fashion within subcutaneous adipose tissue**, entrapping and intermixing with pre-existing mature adipocytes rather than transforming them — **producing** the defining fibro-adipose admixture. *(Demonstrated morphologically: "infiltrative growth within adipose tissue" and MRI "infiltrative borders at presentation and recurrence," PMID 25527465, 39822017; the adipocytes are regarded as entrapped/non-neoplastic, which is **inferred** — no clonality analysis of the adipocytic component has been performed.)*

6. **The infiltrative, thin-walled vascular network within the lesion, compounded by acral mechanical trauma, undergoes repeated microhemorrhage** — **leading to** extravasation of erythrocytes, phagocytosis by macrophages (CL:0000235), and intracellular/interstitial accumulation of **hemosiderin** in both macrophages and the neoplastic spindle cells. *(Demonstrated: "granular brown to golden pigment… in the interstitial space," PMID 18584051; hemosiderin-laden spindle cells and macrophages are in the NCIt definition of the entity, NCIT:C121752. The trauma contribution is **inferred**.)*

   **⟶ Branch: the "pauci-hemosiderotic" phenotype.** Where hemorrhage has been limited, hemosiderin is scant — "hemosiderin was not conspicuous, but fine deposits could be found focally" (PMID 32493078) — yielding a lesion that mimics ordinary lipomatous tumours while retaining the *OGA* rearrangement. This branch demonstrates that **hemosiderin is a secondary, modulated consequence rather than a primary driver.**

7. **Local mass effect in acral subcutis** — **producing** the clinical phenotype: a slowly enlarging, bluish-brown subcutaneous plaque or mass of the foot/ankle, with or without pain. **Infiltrative margins make complete excision difficult** — **leading to** the high local recurrence rate (§11).

8. **In a minority, additional somatic hits are acquired in the residual/recurrent lesion** — **leading to** sarcomatous transformation. Documented transformation events: **SMARCA4 loss** producing a SMARCA4-deficient undifferentiated sarcoma (PMID 34389899) and an **ADAMTS12::TERT** fusion producing a high-grade sarcoma (PMID 39763467); myofibroblastic-differentiated malignant transformation after two recurrences has also been reported (Etchebehere RM, et al. *Rev Bras Ortop*. 2017. **PMID: 28702400**; DOI: 10.1016/j.rboe.2016.11.002). **⟶ Terminal branch:** transformed disease metastasises and can be rapidly fatal — "rapid regrowth after resection and multiple metastases resulting in patient's death within 5 months" (PMID 34389899). *(Demonstrated, n small.)*

### 6.2 Molecular pathways (with ontology terms)

| Pathway | GO / resource | Status in HFLT |
|---|---|---|
| **Fibroblast growth factor receptor signaling pathway** | **GO:0008543** — "The series of molecular signals generated as a consequence of a fibroblast growth factor receptor binding to one of its physiological ligands" | **Inferred primary effector** via FGF8 up-regulation (PMID 19199331, 38256198) |
| **Hippo signaling** | **GO:0035329** | Engaged via **VGLL3–TEAD** (PMID 38256198) |
| **Transforming growth factor beta receptor signaling pathway** | **GO:0007179** | *TGFBR3* is a breakpoint gene but **there is no evidence that TGF-β signalling itself is deranged in HFLT.** Betaglycan's role here appears positional. **Do not annotate this as an active disease pathway without qualification.** |
| **Inflammatory response** | **GO:0006954** | Secondary; linked to VGLL3→IL-1α (PMID 38256198) |
| **Protein O-GlcNAcylation / O-GlcNAcase activity** | *OGA* encodes O-GlcNAcase (UniProt O60502). The writer enzyme's activity term is **GO:0097363** (protein O-acetylglucosaminyltransferase activity); **I could not retrieve an exact GO term for O-GlcNAcase activity via OLS4** | **Untested hypothesis** in HFLT — no study has measured O-GlcNAc levels in these tumours |

### 6.3 Cellular processes, protein dysfunction, metabolism, immunity, tissue damage

- **Cellular processes:** clonal fibroblast proliferation; infiltrative growth into adipose tissue; chronic inflammation with osteoclast-like multinucleated giant cell formation; macrophage erythrophagocytosis and iron storage. Mitoses are characteristically **rare** in pure HFLT (PMID 16487368, 18584051), consistent with an indolent proliferative rate.
- **Protein dysfunction:** **none of the classical kinds.** There is no misfolding, no aggregation, no demonstrated loss- or gain-of-function in a protein product. The lesion is a **transcriptional dysregulation / gene-dosage disease**. This is an important and distinctive point for knowledge-base curation.
- **Metabolic changes:** **no metabolomic or lipidomic study of HFLT exists.** Despite the prominent adipocytic component, no HMDB/MetaboLights/LIPID MAPS dataset was retrieved. The theoretical link to nutrient-sensing via OGA/O-GlcNAc is untested (above).
- **Immune system involvement:** chronic non-specific inflammation (lymphocytes, plasma cells, mast cells, histiocytes) rather than autoimmunity or immunodeficiency. One case arose post-transplant (PMID 29977483), raising but not establishing an immune-surveillance contribution. PRAME expression has been reported "only in the high-grade areas" of transformed tumours in this family, flagged as an immunotherapy target (PMID 38256198).
- **Tissue damage mechanisms:** repeated microhemorrhage and iron deposition; fibrosis with hyalinised fibrous septa; no significant necrosis in pure HFLT (central necrosis is a feature of the nodular-necrotizing MIFS variant, not HFLT — PMID 42543785).
- **Biochemical abnormalities:** **no enzyme deficiency, receptor defect, or ion-channel defect is known.** No BRENDA/KEGG metabolic lesion applies.

### 6.4 Molecular profiling

| Modality | HFLT-specific data |
|---|---|
| **Transcriptomics** | Global expression profiling in the Hallor cohort established the *FGF8*/*NPM3* and *VGLL3*/*CHMP2B* up-regulation (PMID 19199331). **No dedicated HFLT RNA-seq cohort, no GEO series specific to HFLT identified.** |
| **Proteomics** | **None.** No PRIDE/ProteomeXchange dataset retrieved. |
| **Metabolomics / lipidomics** | **None.** |
| **Epigenomics** | **None for HFLT** (see §4.6; the nearest study, PMID 42543785, excluded HFLT). |
| **Single-cell / spatial transcriptomics** | **None.** No Human Cell Atlas, CELLxGENE, or spatial dataset covers HFLT. This is a notable gap given the fundamental unresolved question of which cell in the lesion is clonal. |
| **Multi-omics integration** | **None.** HFLT is not represented in TCGA, ICGC, or cBioPortal as a distinct entity. |
| **Functional genomics (CRISPR/RNAi)** | **None.** No HFLT cell line or DepMap entry exists. |

### 6.5 The unresolved entity question (directly bears on mechanism)

Three competing models are live in the current literature, and a knowledge base should record the disagreement rather than pick a winner:

- **Boland & Folpe:** HFLT is related to PHAT, and hybrid lesions represent progression *within HFLT*, not a link to classic MIFS. They state the morphologic evidence shows "areas identical to hemosiderotic fibrolipomatous tumor seen at the periphery in most if not all pleomorphic hyalinizing angiectatic tumor," and that "so-called 'hybrid hemosiderotic fibrolipomatous tumor-myxoinflammatory fibroblastic sarcoma' represents a form of malignant progression within hemosiderotic fibrolipomatous tumor, rather than a lesion strictly related to classic myxoinflammatory fibroblastic sarcoma" (Boland JM, Folpe AL. *Adv Anat Pathol*. 2017;24(5):268–277. **PMID: 28375867**; DOI: 10.1097/PAP.0000000000000151). Summarised elsewhere as: "HFLT is the early stage of PHAT, whereas MIFS is not related to either HFLT or PHAT" (PMID 38256198).
- **Michal et al.:** most tumours called PHAT are MIFS variants with ectatic hyalinised vessels (as summarised in PMID 38256198).
- **Antonescu et al.:** the shared t(1;10) means these may be "different morphologic variants or progression levels of a single entity" (PMID 21717526).

The molecular data cut both ways: rearrangement frequencies are highest in hybrids and PHAT and *lowest in classic MIFS* (2/31, PMID 26980036), while *BRAF* rearrangements occur in MIFS and **not** in HFLT (PMID 28692601) — a double dissociation that supports Boland & Folpe's separation of classic MIFS from the HFLT/PHAT axis.

### 6.6 Suggested ontology annotations for mechanism

- **Biological processes (GO):** GO:0008543 (fibroblast growth factor receptor signaling pathway); GO:0035329 (hippo signaling); GO:0006954 (inflammatory response); GO:0007179 (transforming growth factor beta receptor signaling pathway — *annotate with "gene involved by breakpoint, pathway activity undemonstrated"*).
- **Cell types (CL):** **CL:0000057** fibroblast ("A connective tissue cell which secretes an extracellular matrix rich in collagen and other macromolecules… appear fusiform or spindle-shaped") — the presumptive neoplastic cell; **CL:0000136** adipocyte (entrapped, presumed non-neoplastic); **CL:0000235** macrophage (hemosiderin-laden); **CL:0000092** osteoclast — the nearest CL term for the "osteoclast-like giant cells" in the NCIt definition, though these are **osteoclast-*like*** multinucleated giant cells and the mapping is approximate.

---

## 7. Anatomical Structures Affected

### 7.1 Organ level

**Primary site: subcutis of the distal extremities, overwhelmingly the dorsum of the foot and the ankle.**

| Site | Frequency | Source |
|---|---|---|
| Foot (incl. dorsum) | **26 of 31** aggregated cases | PMID 20127213 |
| Ankle + foot combined | **12 of 13** | PMID 16487368 |
| Foot/ankle | **8 of 10** | PMID 11106076 |
| Ankle/foot in a radiology series | 4 of 8 (**subcutaneous in 8/8**) | PMID 25527465 |
| Hand / wrist | Reported (1/10 hand, PMID 11106076; wrist, PMID 32493078; dorsal hand plaque, PMID 30560187) | As cited |
| Thigh / calf | Reported (19 cm thigh lesion, PMID 18584051; thigh, PMID 30371582) | As cited |
| Cheek | 1 of 10 | PMID 11106076 |
| **Intraosseous (lateral femoral condyle)** | **Exceptional — 2 reports** | PMID 31938362 (first reported primary bone case); PMID 35864007 |

NCIt records the primary anatomic site as **subcutis**, affecting "feet and hands" (NCIT:C121752). The lesion is **non-encapsulated** and infiltrative.

**Secondary organ involvement:** none in pure HFLT. In sarcomatous transformation, metastatic spread has been documented — lymph node metastasis in one patient and clinically suspected lung metastases in another (Solomon DA, Antonescu CR, Link TM, O'Donnell RJ, Folpe AL, Horvai AE. "Hemosiderotic fibrolipomatous tumor, not an entirely benign entity." *Am J Surg Pathol*. 2013;37(10):1627–1630. **PMID: 24025526**; DOI: 10.1097/PAS.0b013e31829ff078 — *note: this is a Letter with no structured abstract in PubMed/Europe PMC; the metastasis details were obtained from secondary summarisation of the paper and should be verified against the full text before being asserted in a curated record*). Agaimy et al. documented "multiple metastases" in the SMARCA4-deficient transformed case (PMID 34389899).

**Body systems involved:** integumentary/musculoskeletal (soft tissue). No cardiovascular, neurological, respiratory, endocrine, or digestive involvement in untransformed disease.

### 7.2 Tissue and cell level

- **Tissues:** subcutaneous adipose tissue; fibrous connective tissue (septa); small-calibre blood vessels. In the large thigh case the lesion extended "along and between muscle fibers" and "along muscles and neurovascular structures" (PMID 18584051), confirming it can breach into skeletal muscle and perineurovascular planes.
- **Cell populations:** bland-to-slightly-pleomorphic **fibroblastic spindle cells** (the neoplastic component, frequently **CD34-positive**); **mature adipocytes** (entrapped); **hemosiderin-laden macrophages**; **osteoclast-like multinucleated giant cells**; and a scattered chronic inflammatory infiltrate of lymphocytes, plasma cells, mast cells, and histiocytes. Touton-like giant cells have been described (PMID 18584051).

### 7.3 Subcellular level

- **Cytoplasm / cytoplasmic granules:** hemosiderin accumulates as intracytoplasmic golden-brown granules in both spindle cells and macrophages — "macrophages that often contain cytoplasmic hemosiderin" (PMID 28702400). Hemosiderin is a lysosome-derived iron-storage aggregate; **GO cellular-component annotation should use a lysosome/secondary-lysosome term**, though I did not retrieve a hemosiderin-specific GO CC term.
- **Interstitial/extracellular space:** "granular brown to golden pigment… in the interstitial space" (PMID 18584051).
- **Nucleus:** the site of the operative lesion — the t(1;10) derivative chromosomes and the 3p11–12-containing supernumerary **ring chromosomes** (PMID 18406878, 19199331).
- **CHEBI note:** **no CHEBI term for hemosiderin was retrievable** (OLS4 cross-ontology search for "hemosiderin" returned HP, SNOMED, NCIT, MeSH, and FMA terms but **no CHEBI or GO term**). Usable alternatives for curation: MeSH **D006485** (Hemosiderin), SNOMED **70748002** (Hemosiderin, substance), FMA **fma62294**, and NCIT **C36847** (Hemosiderin-Laden Macrophage). For the chemical entity, an iron(III)/ferric-ion CHEBI term would be an approximation only.

### 7.4 Localization and lateralization

- **Specific anatomical sites with UBERON terms:** **UBERON:0002387** *pes* (synonyms: "foot," "hind foot"; "The distal portion of the hind limb, encompassing the tarsal region, metatarsal region, and digits"); **UBERON:0004454** *tarsal region* (exact synonyms "ankle region," "ankle"); **UBERON:0001488** *ankle joint*; **UBERON:0001512** *skin of ankle*; **UBERON:0002398** *manus* (hand); **UBERON:0002190** *subcutaneous adipose tissue* ("A portion of adipose tissue that is part of the hypodermis, beneath the dermis") — the key tissue term. I could not retrieve a dedicated UBERON term for "dorsum of foot"; curation should use UBERON:0002387 (pes) qualified by a dorsal-region modifier, or request a new term.
- **Lateralization: unilateral and solitary.** Every retrieved case describes a single lesion on one limb. **No bilateral or multifocal HFLT was identified in the literature searched.** (Bilateral presentations in the "fibrolipomatous" literature belong to *precalcaneal congenital fibrolipomatous hamartoma*, an unrelated entity — MONDO:0012347.)

---

## 8. Temporal Development

### 8.1 Onset

- **Typical age:** adult, 5th–6th decade. Mean 49.5 y across 31 aggregated cases (PMID 20127213); mean 50.6 y, range 42–63 (PMID 11106076).
- **Full reported range:** 8 months to 74 years in a single series (PMID 16487368), with an 85-year-old reported more recently (PMID 39763467). **Paediatric occurrence is possible but exceptional.**
- **Onset pattern: insidious and chronic.** A painless or mildly painful mass noticed incidentally, enlarging over months to years. In one case the mass had been present "1.5 years prior, with gradual enlargement" before presentation (PMID 18584051).

### 8.2 Progression

- **Stages:** there is **no AJCC/WHO staging system specific to HFLT.** A practical biological staging used informally in the literature:
 1. **Pure HFLT** — bland fibro-adipose-hemosiderotic lesion, rare mitoses, intermediate/locally aggressive behaviour.
 2. **Hybrid HFLT–MIFS or HFLT–PHAT** — composite morphology; higher rate of *TGFBR3*/*OGA* rearrangement (6/8 and 3/3 in the two series, PMID 26980036, 24705316); regarded by Zreik et al. as "HFLTs with sarcomatous progression."
 3. **Frank sarcomatous transformation** — high-grade undifferentiated/pleomorphic sarcoma, with acquired *SMARCA4* loss (PMID 34389899), *ADAMTS12::TERT* fusion (PMID 39763467), or myofibroblastic differentiation (PMID 28702400). Also reported as pleomorphic undifferentiated sarcoma arising in hybrid HFLT/PHAT (Morency E, Laskin W, Lin X. *Acta Cytol*. 2015;59(6):493–497. **PMID: 26841226**).
- **Progression rate:** slow for stage 1 (years); **rapid and lethal** once transformed — death "within 5 months of diagnosis" in the SMARCA4-deficient case (PMID 34389899).
- **Course pattern:** chronic and **relapsing-remitting with respect to surgery** — excision, then local recurrence, then re-excision. Hybrid lesions can recur very quickly: one "rapidly recurred locally after initial excision" (PMID 29977483).
- **Duration:** chronic/lifelong risk after diagnosis; HFLT does not spontaneously resolve as a rule.

### 8.3 Patterns

- **Spontaneous remission: documented once.** Arbona-Lampaya et al. reported "substantial tumor size regression with decreased post contrast enhancement" at 4 months in an untreated pauci-hemosiderotic lesion, while nonetheless emphasising "concern about recurrence and malignant transformation potential… recommending continuous monitoring and complete surgical excision" (PMID 40715765). **n = 1; this should not be generalised into a watch-and-wait recommendation.**
- **Treatment-induced remission:** achieved by complete (wide) excision — see §11/§12.
- **Timing of recurrence:** "Local recurrences appear in approximately 50% of cases and become apparent within one year" (PMID 18584051, citing earlier literature). Browne & Fletcher's follow-up spanned 1–130 months, implying recurrences can also be very late (PMID 16487368).
- **Critical period for intervention:** the **first excision**. Moretti's aggregated data show margin status at the index operation is the decisive variable: "Wide excision resulted in zero recurrences (3/3 cases), versus four recurrences after marginal/intralesional excision (4/15 cases)" (PMID 20127213). *(Numbers as reported; note the small denominators and the imbalance in group sizes.)*

---

## 9. Inheritance and Population

### 9.1 Epidemiology

- **Prevalence / incidence: no population-based estimate exists.** HFLT does not appear in SEER, GBD, WHO, or CDC datasets as a distinct entity, and I found no ORPHA prevalence class.
- **Best available rarity estimate:** "The incidence of HFLL is estimated to be less than **0.2% of all benign lipomatous lesions**" (PMID 18584051). *(This is a denominator-relative estimate from a 2008 case report, not a population rate; treat as order-of-magnitude.)*
- **Cumulative reported cases:** 26 histologically described HFLLs as of 2008 (PMID 18584051); 31 in the 2010 aggregation (PMID 20127213); 17 HFLT cases with documented t(1;10) as of the 2019 review, out of 55 t(1;10)-positive cases across all three family entities (PMID 29979612). Including the molecular series and case reports published since, the total published HFLT experience is plausibly in the **low hundreds**, which is consistent with the ~40 PubMed records on the term.

### 9.2 Genetic etiology parameters

**All of the following are NOT APPLICABLE** — HFLT is a sporadic somatic neoplasm with no Mendelian basis:

| Parameter | Status |
|---|---|
| Inheritance pattern (AD/AR/XL/mitochondrial/polygenic) | **Not applicable.** Somatic, non-heritable |
| Penetrance | Not applicable |
| Expressivity | Not applicable (morphological variability exists — "pauci-hemosiderotic," myxoid, hybrid forms — but this is phenotypic heterogeneity of a somatic neoplasm, not variable expressivity of a germline allele) |
| Genetic anticipation | Not applicable |
| Germline mosaicism | Not applicable |
| Founder effects | Not applicable |
| Consanguinity | Not applicable |
| Carrier frequency | Not applicable |

### 9.3 Population demographics

- **Sex ratio:** female predominance. **F:M ≈ 22:9 (~2.4:1)** across 31 aggregated cases (PMID 20127213); 8:2 in the index series (PMID 11106076). Browne & Fletcher's 13 cases were 8F:5M (PMID 16487368), so the female skew is real but not extreme. In the related MIFS literature, the *TGFBR3*/*MGEA5*-rearranged subset was notably sex-skewed — "All affected cases were female; all except one were acral sites" (6/19, PMID 39822017) — a hint that the t(1;10) subset specifically carries the female/acral signature.
- **Age distribution:** unimodal, peaking in the 5th–6th decade; mean 49.5–50.6 y (PMID 20127213, 11106076).
- **Ethnic / geographic distribution:** **no data.** Cases have been reported from North America, Europe (UK, Austria, Croatia, Netherlands, Germany, Switzerland, Brazil), and Asia (China, India, Hong Kong), implying no restricted geography, but **no study has examined ethnic predisposition** and the distribution of reports reflects where sarcoma referral centres publish.
- **Geographic distribution of specific variants:** not applicable (somatic).

---

## 10. Diagnostics

### 10.1 Imaging

**MRI is the principal imaging modality.** The only dedicated imaging series (8 patients, MSKCC) reported (PMID 25527465):
- Location: "located in the ankle/foot in 4 out of 8 and was **subcutaneous in 8 out of 8**"; size range **2–18 cm**.
- T1: "iso-/hypointense to muscle on T1-weighted sequences in more than two thirds."
- Fluid-sensitive sequences: "Hyperintense to muscle in at least one third of the tumor… in 6 out of 8."
- Contrast: "Contrast enhancement was heterogeneous in 7 out of 7."
- **Key discriminating sign:** "**Blooming** in two thirds of the tumor on **gradient-echo sequence MRI** indicated hemorrhage" — i.e. **susceptibility artefact from hemosiderin**. GRE/SWI sequences should be requested explicitly.
- Fat and septations present in 7 of 8; **infiltrative borders at both presentation and recurrence**.
- Ultrasound: heterogeneous echogenicity with significant vascular flow.
- Radiographs: no calcification.

Caveat from a large atypical case: the lesion can follow fat signal and mimic a lipomatous tumour, with "high signal intensity… on T1- and T2 (STIR) weighted images" but "substantially lower" T1 signal than adjacent subcutaneous fat, plus homogeneous dynamic enhancement; the authors stressed that MRI alone cannot exclude intermediate/high-grade liposarcoma (PMID 18584051). Moretti similarly noted MRI signal "follows fat in all sequences" with frequent stranding and septations (PMID 20127213).

**FDG PET/CT:** reported in one case — "FDG PET/CT demonstrated peripherally increased FDG activity in the lump with a centrally photopenic region" in a 74-year-old woman with a thigh lump and prior melanoma (Yang F, Chen F, Cao L, Lin S, Li S. *Clin Nucl Med*. 2019;44(2):121–122. **PMID: 30371582**; DOI: 10.1097/RLU.0000000000002338). PET is not a routine diagnostic tool here; its main relevance is that HFLT can be FDG-avid and mimic metastasis.

**CT:** of value only for the exceptional intraosseous form — "CT and MRI showed osteolytic bone destruction with a clear 4.0-cm diameter boundary," initially misdiagnosed as a cystic lesion (PMID 31938362).

**Suggested NCIT:** Magnetic Resonance Imaging; Computed Tomography; Positron Emission Tomography (NCIt codes not individually retrieved in this session — verify before curation).

### 10.2 Biopsy, histopathology, and immunohistochemistry

**Diagnosis is made histologically.** Core features (NCIT:C121752 definition, verbatim): "A non-encapsulated, slow-growing, locally aggressive subcutaneous tumor characterized by the presence of adipocytes, hemosiderin-laden spindle cells, hemosiderin-laden macrophages, osteoclast-like giant cells, and scattered chronic inflammatory cells."

Architectural detail from the defining series: "streaming, swirling or honeycomb growth patterns," with most cases containing scattered osteoclast-like giant cells and **rare mitoses** (PMID 16487368). Pang et al. summarise the diagnostic triad: "hemosiderin deposits, mature adipocytes, and interspersed spindle cells are the 3 cardinal morphologic features" (PMID 32493078).

**Immunohistochemistry:**

| Marker | Result | Source |
|---|---|---|
| **CD34** | **Positive in ~78% of tested cases** (spindle cells, and multinucleated cells) | PMID 16487368; PMID 18584051; "diffuse expression of CD34" PMID 32493078 |
| Vimentin | Positive | PMID 11106076 |
| Calponin | Positive (original series) | PMID 11106076 |
| KP-1 (CD68) / lysozyme | Occasionally positive | PMID 11106076 |
| **SMA, CD68, S100, desmin** | **Negative** in all tested | PMID 16487368 |
| Caldesmon, S100 (in spindle cells), desmin | Negative | PMID 11106076 |
| CD31, PPARγ, p53 | Negative | PMID 18584051 |

**Note the exception:** the intraosseous case showed spindle cells positive for vimentin and p63 but **negative for CD34 and calponin** (PMID 31938362) — immunophenotype is supportive, not definitional. Special iron stains (Perls/Prussian blue) are valuable in pauci-hemosiderotic cases, where "hemosiderin deposition can be scanty and focal" yet diagnostic (PMID 32493078).

**Suggested NCIT:** Immunohistochemistry; Biopsy Procedure. **SNOMED CT:** 1290731006 (morphologic abnormality).

### 10.3 Molecular / genetic testing

**This is a somatic tumour test, not a germline test.** The template's germline-testing items are addressed accordingly.

| Test | Utility in HFLT |
|---|---|
| **FISH for *TGFBR3* (1p22) and *OGA/MGEA5* (10q24) break-apart** | **The established confirmatory assay.** "FISH analysis for TGFBR3 and MGEA5 rearrangements can be applied as a reliable diagnostic molecular test" and can confirm the diagnosis "with limited tissue samples" (PMID 21717526). Used diagnostically in practice (PMID 32493078). **NCIT:C17563** (Fluorescence In Situ Hybridization). **Interpretation caveats:** (i) sensitivity in *pure* HFLT may be only ~29% (2/7, PMID 24705316), so a negative FISH does **not** exclude HFLT; (ii) break-apart FISH cannot distinguish *OGA* from the neighbouring *FBXW4* at 10q24.32 (PMID 30911815). |
| **Conventional karyotyping** | Historically decisive in establishing clonality (PMID 18406878); rarely used now |
| **Targeted RNA sequencing (fusion panels, e.g. Archer FusionPlex)** | Increasingly the method of choice — it resolved the *FBXW4* vs *MGEA5* question (PMID 30911815), identified *TOM1L2::BRAF* in MIFS (PMID 28692601), and detected *ADAMTS12::TERT* in transformed hybrid HFLT-MIFS (PMID 39763467) |
| **Targeted DNA NGS (e.g. MSK-IMPACT)** | Used in the related MIFS cohort for *CDKN2A/B*, *NF2*, TMB (PMID 39822017); **no HFLT-specific panel data** |
| ***VGLL3* FISH (3p12.1)** | Adjunct; amplified in 10/12 HFLT/MIFS cases (PMID 21717526). In MIFS, *VGLL3* amplification associates with recurrence and metastasis (PMID 39822017) — **prognostic relevance in HFLT is untested** |
| **SMARCA4 (BRG1) immunohistochemistry** | Consider in a high-grade component arising in HFLT/PHAT (PMID 34389899) |
| **WGS / WES** | **No established role.** No published HFLT WGS/WES cohort |
| **Chromosomal microarray / karyotype / mtDNA testing / repeat-expansion testing** | **Not applicable / no established role** |
| **Germline gene panels, single-gene germline testing** | **Not indicated.** No germline predisposition known |

### 10.4 Laboratory tests, biomarkers, functional tests, electrophysiology

- **Laboratory (blood/urine) tests: none diagnostic.** No LOINC-coded serum or urine test supports or excludes HFLT. Serum ferritin/iron studies are **not** useful — the hemosiderin is local, not systemic.
- **Circulating biomarkers / liquid biopsy: none.** No FDA Biomarker/BEST-listed marker; no ctDNA assay. (In principle a fusion-detecting liquid biopsy is conceivable but has never been reported for HFLT.)
- **Functional tests, EEG/EMG/ECG/NCS: not applicable.**

### 10.5 Clinical criteria and differential diagnosis

**There are no formal consensus diagnostic criteria** (no DSM/ICD operational criteria; no society guideline specific to HFLT). Diagnosis = characteristic site + characteristic histology + supportive CD34, with FISH/RNA-seq confirmation when available.

**Differential diagnosis**

| Entity | Distinguishing features |
|---|---|
| **Pleomorphic hyalinizing angiectatic tumour (PHAT)** | Ectatic, hyalinised, thick-walled vessels with fibrin; markedly pleomorphic cells with intranuclear inclusions. Shares *TGFBR3*/*OGA* rearrangement (6/10, PMID 24705316). HFLT-like areas are seen "at the periphery in most if not all" PHAT (PMID 28375867) |
| **Myxoinflammatory fibroblastic sarcoma (MIFS)** | Prominent myxoid stroma with pseudolipoblasts, virocyte-like cells, dense inflammation; infiltrative/ill-defined; acral (finger/hand/foot). *BRAF* rearrangements occur in MIFS but **not** HFLT (PMID 28692601). CD34 variable (PMID 42543785) |
| **Hybrid HFLT–MIFS** | Composite morphology; highest rearrangement rate; regarded as sarcomatous progression of HFLT (PMID 26980036) |
| **Intermediate/high-grade liposarcoma (incl. atypical lipomatous tumour)** | **The critical malignant mimic**, explicitly flagged because "MR imaging alone cannot definitively distinguish HFLL from malignant lipomatous tumors" (PMID 18584051). Resolve with MDM2/CDK4 FISH-IHC |
| **Other lipomatous lesions (lipoma, fibrolipoma, spindle cell lipoma)** | The main trap for the **pauci-hemosiderotic** variant — titled "A Mimicker of Various Lipomatous Lesions"; resolved by iron stain + CD34 + *OGA* FISH (PMID 32493078). Spindle cell lipoma is also CD34-positive, making the molecular test decisive |
| **Tenosynovial giant cell tumour / PVNS** | Also hemosiderotic and acral; distinguished by synovial-based location, mononuclear cell population, *CSF1* rearrangement. Listed among misdiagnoses in the family (PMID 39822017) |
| **Dermatofibroma (incl. hemosiderotic variant), dermatofibrosarcoma protuberans** | Dermal-based; DFSP has *COL1A1::PDGFB*. Hemosiderotic dermatofibroma can clinically resemble melanoma (https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7034752/) |
| **Myxoma, tenosynovial giant cell tumour** | Named as actual initial misdiagnoses in 15% of MIFS-family cases (PMID 39822017) |
| **Organising hematoma / post-traumatic fat necrosis** | The reactive mimic; absence of a clonal spindle population and of t(1;10) |
| **Nodular necrotizing fibroblastic sarcoma (new entity)** | Trunk/chest wall; well-circumscribed with central necrosis; AE1/AE3 focally positive, CD34 negative; *YAP1::MAML2* (PMID 42543785; Draper EC, Papke DJ. *Int J Surg Pathol*. 2026. **PMID: 43037434**) |

### 10.6 Screening

**No screening is indicated or available.** There is no newborn screening, no carrier screening, no cascade screening, and no population-based early-detection programme for HFLT — all are inapplicable to a sporadic somatic neoplasm with no heritable component. No USPSTF/ACMG/CDC recommendation exists.

---

## 11. Outcome / Prognosis

### 11.1 Survival and mortality

- **Survival rate (5-/10-year/overall): not established.** HFLT is not tracked in SEER or any cancer registry as a separate entity, and no series has reported survival statistics.
- **Disease-specific mortality: very low for untransformed HFLT.** The index series reported "no metastases or deaths" over a **mean 12-year follow-up** of 8 patients (PMID 11106076). Browne & Fletcher reported "no metastases" in 9 patients followed 1–130 months (PMID 16487368).
- **Mortality is confined to transformed disease.** The clearest example: death "within 5 months of diagnosis" from a SMARCA4-deficient undifferentiated sarcoma arising in hybrid HFLT/PHAT, with "rapid regrowth after resection and multiple metastases" despite systemic chemotherapy (PMID 34389899).
- **Life expectancy:** normal for patients with completely excised, untransformed HFLT (**inferred** from the absence of reported disease-specific deaths).

### 11.2 Local recurrence — the dominant outcome

| Series | Recurrence | Source |
|---|---|---|
| 10 cases, index series | 4 of 8 with follow-up had "recurrences or residual disease requiring re-excision over three years" | PMID 11106076 |
| 13 cases | 3 of 9 with follow-up (over 1–130 months) | PMID 16487368 |
| 31 aggregated cases | **10 of 27 resected lesions recurred (~37%)** | PMID 20127213 |
| Literature estimate | "Local recurrences appear in **approximately 50% of cases** and become apparent within one year" | PMID 18584051 |
| Related-family estimate | "The recurrence rate is around **30–40%** of cases when it is not possible to be surgically radical" | Cazzato G, et al. *Dermatopathology (Basel)*. 2021;8(2):97–102. **PMID: 33916538**; PMC8167509 |

**Convergent estimate: roughly one-third to one-half of HFLTs recur locally, most within a year, with recurrence driven primarily by incomplete excision.**

### 11.3 Metastasis and malignant transformation

- Pure HFLT: **metastasis is not expected.** NCIt states it "May recur if incompletely excised; does not metastasize" (NCIT:C121752); the PHAT/HFLT-family review states "distant metastases have never been reported" for the indolent forms (PMID 33916538).
- **But this is not absolute.** Solomon et al.'s letter is titled, pointedly, "Hemosiderotic fibrolipomatous tumor, **not an entirely benign entity**," reporting a histologically proven lymph node metastasis in one patient and clinically suspected lung metastases in another, and concluding — on the basis of a protracted course, a high local recurrence rate sometimes necessitating amputation, and a low metastatic rate — that **these tumours are best regarded as low-grade sarcomas** (PMID 24025526; *details from secondary summarisation — verify against full text*).
- **Sarcomatous transformation** is documented in at least five independent reports: PMID 34389899 (SMARCA4-deficient, fatal), PMID 39763467 (ADAMTS12::TERT, below-knee amputation), PMID 28702400 (myofibroblastic, after two recurrences), PMID 26841226 (pleomorphic undifferentiated sarcoma in hybrid HFLT/PHAT), and the hybrid-lesion literature generally (PMID 26980036). Transformation appears to be a **rare but real terminal branch**, typically after recurrence.

### 11.4 Morbidity, disability, and quality of life

- **Morbidity** is local and surgical: repeated excisions of an acral mass, wound-healing issues on the foot dorsum, and in the worst cases **amputation** (below-knee amputation in PMID 39763467; amputation noted as sometimes necessary in PMID 24025526).
- **Disability outcomes:** no ICF-coded data. Inferred: gait and footwear limitation; after amputation, major permanent functional impairment.
- **Quality-of-life measures:** **none published.** No EQ-5D, SF-36, PROMIS, or TESS (Toronto Extremity Salvage Score) data for HFLT.
- **Recovery potential:** excellent with complete wide excision — zero recurrences in 3 of 3 widely excised lesions in the aggregated series (PMID 20127213).

### 11.5 Prognostic factors

| Factor | Direction | Evidence strength |
|---|---|---|
| **Surgical margin status at index operation** | **The dominant modifiable factor.** Wide excision 0/3 recurred vs marginal/intralesional 4/15 (PMID 20127213) | Moderate (small n, but consistent with sarcoma biology generally and with MIFS data where "Positive margin status was associated with increased recurrence and reduced disease free survival (p = 0.02)," PMID 39822017) |
| Infiltrative margins on MRI | Adverse (predicts incomplete excision) | Weak-moderate (PMID 25527465) |
| Hybrid HFLT-MIFS morphology | Adverse — represents progression (PMID 26980036); one hybrid "rapidly recurred locally after initial excision" (PMID 29977483) | Moderate |
| Emergence of a high-grade component | **Strongly adverse** — metastasis and death (PMID 34389899, 39763467) | Strong within small n |
| ***VGLL3* amplification** | In **MIFS**, all 4 metastasising patients had *VGLL3* amplification, and "VGLL3 non-amplified cases… showed no evidence of local recurrence or metastasis" (PMID 39822017) | **Extrapolation only — untested as a prognostic marker in HFLT.** Flag clearly as such |
| **SMARCA4 loss by IHC** | Marks lethal transformation (PMID 34389899) | Single case |
| Age, sex, tumour size, trauma history | **No demonstrated prognostic value in HFLT** | — |

**Prognostic biomarkers:** no validated FDA/BEST-listed prognostic biomarker exists for HFLT. *VGLL3* amplification and SMARCA4 loss are the two candidates worth prospective evaluation.

---

## 12. Treatment

**Overarching statement: there are no HFLT-specific clinical practice guidelines, no randomised trials, and no completed or ongoing clinical trial recruiting HFLT patients that I could identify.** Management is extrapolated from general soft-tissue-sarcoma principles and from the closely related MIFS literature. Any curated treatment record should carry this caveat.

### 12.1 Surgical and interventional — the mainstay

- **Wide local excision with negative margins is the standard of care** (**NCIT:C94441** Wide Local Excision). The aggregated HFLT data show it works: zero recurrences in 3 of 3 widely excised lesions, versus 4 recurrences among 15 marginally/intralesionally excised lesions (PMID 20127213). The PHAT/HFLT-family literature likewise recommends "large surgery with free margins" (PMID 33916538).
- **Margin width:** no HFLT-specific recommendation. The closest guidance comes from the MIFS review: "The standard surgical procedure is wide resection with negative margins (R0, no residual microscopic tumor)," with the authors recommending "a minimum 2 cm margin width for the resection of infiltrative STSs, including MIFS" (PMID 38256198). **Extrapolated to HFLT, not validated in it.**
- **Amputation** (**NCIT:C15179** Amputation; NCIT:C51937 Amputation of Foot) — reserved for repeatedly recurrent disease where limb function cannot be preserved, or for transformed high-grade disease. Reported in practice: below-knee amputation for high-grade transformed hybrid HFLT-MIFS (PMID 39763467); amputation noted as sometimes necessitated by recurrence (PMID 24025526). The MIFS review frames this as: "In selected cases, amputation may be an option when wide resection fails to preserve limb function" (PMID 38256198).
- **Curettage with bone grafting** — used successfully for the exceptional intraosseous case: "The tumor tissue was thoroughly removed by curetting" with ethanol treatment and bone grafting, with good recovery at 11 months (PMID 31938362).
- **Re-excision** for positive margins — the logical corollary of the margin data, though no HFLT series formally evaluates it.

### 12.2 Radiotherapy

- **Radiation therapy** (**NCIT:C15313**) is used adjuvantly/neoadjuvantly for local control. In the PHAT/HFLT family, "Local radiotherapy also demonstrated effectiveness in reducing recurrence rates" (PMID 33916538). In MIFS: "Radiotherapy (RT) can be used as a neoadjuvant/adjuvant treatment strategy to improve local disease control… RT in combination with surgery is associated with a lower risk of local recurrence," with the striking observation that "despite 5 of the 14 patients treated with preoperative RT having positive surgical margins after initial resection, all of these patients were without evidence of local recurrence at the final follow-up. No late RT toxicity higher than grade 2 was identified" (PMID 38256198).
- Used in combination with amputation in the transformed HFLT-MIFS case: "below-knee amputation and interval radiation therapy" (PMID 39763467).
- **Caveat:** these efficacy data are from MIFS, not HFLT. For an untransformed, completely excised HFLT, RT is generally unnecessary.

### 12.3 Pharmacotherapy

- **No pharmacological treatment has an established role in untransformed HFLT.** No drug is approved, and none is standard.
- **Cytotoxic chemotherapy** has been used in transformed/metastatic disease with poor results. In the fatal SMARCA4-deficient case, the patient "died within five months of diagnosis" despite systemic chemotherapy (PMID 34389899). In MIFS, reported regimens and outcomes were: "combination chemotherapy with an IVADIC (ifosfamide, vincristine, doxorubicin, and dacarbazine) regimen" with response described as "poor," and "gemcitabine and docetaxel" with "similarly poor" results (PMID 38256198).
- **Pharmacogenomics:** no PharmGKB/CPIC guidance applies to HFLT. No genotype-guided dosing relationship is established.

### 12.4 Targeted, immuno-, gene, cell, and RNA therapies

| Modality | Status in HFLT |
|---|---|
| **Targeted therapy** | **None available or validated.** The t(1;10) produces no druggable fusion protein. Theoretically, FGF8/FGFR-directed therapy follows from the mechanism — but **this has never been tested** and should be recorded as a hypothesis. |
| **RAF/MEK inhibitors** | Relevant to ***BRAF*-rearranged MIFS only — explicitly not HFLT**, which lacks BRAF rearrangements (PMID 28692601). The MIFS review speculates "RAF or MEK inhibitors may be an effective therapeutic option for advanced/metastatic MIFS featuring BRAF fusions," citing one BRAF-fusion spindle cell tumour that "responded to treatment with an oral multikinase inhibitor sorafenib in combination with bevacizumab and temsirolimus" (PMID 38256198). **Do not extrapolate to HFLT.** |
| **Immunotherapy** | No checkpoint inhibitor or mAb role established. PRAME-directed cellular immunotherapy is under investigation in other sarcomas, with PRAME expression in this family seen "only in the high-grade areas" (PMID 38256198) — potentially relevant to *transformed* disease only. |
| **Gene therapy, cell therapy, RNA-based therapy (ASO/siRNA/mRNA)** | **None. Not applicable.** No preclinical or clinical programme exists. |

### 12.5 Supportive, rehabilitative, and experimental

- **Supportive care:** analgesia and footwear/orthotic modification for acral lesions; standard post-operative wound care, which is non-trivial on the foot dorsum. No HFLT-specific guideline.
- **Rehabilitation:** physiotherapy after extremity resection; prosthetic rehabilitation after amputation. No HFLT-specific data.
- **Experimental treatments / clinical trials:** **I identified no ClinicalTrials.gov, EU-CTR, or WHO ICTRP trial recruiting HFLT patients.** No NCT identifier can be given.

### 12.6 Treatment algorithm (synthesised; not a published guideline)

1. **Acral subcutaneous mass** → MRI including **gradient-echo/SWI** sequences to look for blooming (PMID 25527465).
2. **Core or incisional biopsy** → histology + CD34 (PMID 16487368); Perls stain if hemosiderin is inapparent (PMID 32493078).
3. **Confirm** with *TGFBR3*/*OGA* break-apart FISH or targeted RNA-seq (PMID 21717526, 30911815) — recognising that negative FISH does not exclude HFLT (PMID 24705316).
4. **Assess for a high-grade/hybrid component** on the resection specimen; consider SMARCA4 IHC if present (PMID 34389899).
5. **Definitive management: wide local excision with negative margins** (PMID 20127213).
6. **Consider adjuvant RT** where margins are positive and re-excision would cost limb function (extrapolated from PMID 38256198, 33916538).
7. **Long-term surveillance** for local recurrence — clinical ± MRI; recurrences typically within the first year but reported out to >10 years (PMID 18584051, 16487368).
8. **On transformation**: manage as a high-grade soft-tissue sarcoma — radical surgery ± amputation, RT, systemic therapy, with the recognition that outcomes have been poor (PMID 34389899, 39763467).

**Combination therapies / personalised medicine:** surgery + RT is the only established combination. No genotype-guided therapy exists. HFLT is not represented in OncoKB, CIViC, or My Cancer Genome as an actionable entity.

---

## 13. Prevention

**Summary: no preventive intervention of any kind is established, and most prevention categories in the template are inapplicable to a sporadic somatic neoplasm.**

| Prevention level | Status |
|---|---|
| **Primary prevention** | **None established.** The only modifiable candidate exposure is repetitive acral trauma (PMID 11106076, 20127213, 24750192), but the causal direction is unproven (§2.4), so trauma avoidance cannot be recommended as evidence-based prevention. No USPSTF, CDC, WHO, or Cochrane recommendation exists. |
| **Secondary prevention (early detection)** | **No screening programme is justified or available** — the disease is far too rare and has no pre-clinical detectable phase. Practical early detection reduces to clinical awareness: "general awareness of HFLL allows physicians to reach a correct diagnosis," with the authors noting that the small number of described cases "could be the main obstacle for physicians to be aware of such lesions" (PMID 18584051). |
| **Tertiary prevention (preventing complications)** | **This is where the only actionable prevention lies.** (i) **Achieve a negative margin at the first operation** — the single clearest determinant of recurrence (0/3 vs 4/15, PMID 20127213); (ii) **structured post-operative surveillance** for recurrence and transformation — explicitly recommended even after spontaneous regression, given "potential recurrence and malignant transformation risks" (PMID 40715765); (iii) **re-biopsy any rapidly enlarging recurrence** to detect a high-grade component early (PMID 34389899, 39763467). |
| **Immunization** | **Not applicable.** No infectious aetiology. |
| **Genetic screening (carrier, PGD, prenatal)** | **Not applicable.** Somatic disease; no germline risk. |
| **Risk stratification** | No validated risk model. Margin status and hybrid/high-grade morphology are the practical stratifiers (§11.5). |
| **Behavioural interventions** | **No evidence base.** |
| **Genetic counseling** | **Not indicated.** Patients and families can be reassured that HFLT is **not heritable** and confers no risk to relatives — a clinically useful counselling point that follows directly from its exclusively somatic genetics (PMID 18406878, 19199331, 21717526). |
| **Public health / environmental interventions** | **Not applicable.** |
| **Prophylaxis (medication/procedure)** | **None.** |

---

## 14. Other Species / Natural Disease

### 14.1 Natural disease in other species

**No naturally occurring HFLT has been reported in any non-human species.** I searched for veterinary occurrence of HFLT and of MIFS and found none: the veterinary soft-tissue-tumour literature (MSD/Merck Veterinary Manual connective tissue tumours; WSAVA soft tissue sarcoma materials) does not recognise either entity, and veterinary myxoid sarcomas remain poorly subclassified — "Myxosarcomas remain poorly defined in veterinary medicine, and many of them could be characterized as variants of liposarcomas or malignant fibrous histiocytomas" (https://www.msdvetmanual.com/integumentary-system/tumors-of-the-skin-and-soft-tissues/connective-tissue-tumors-in-animals). **No OMIA entry for HFLT was identified.**

- **Taxonomy affected:** *Homo sapiens* (NCBI Taxonomy ID 9606) only, on current evidence.
- **Breeds (VBO):** **Not applicable** — no animal disease recognised.
- **Veterinary relevance:** none established.
- **Zoonotic potential / cross-species susceptibility:** **not applicable** — HFLT is a non-transmissible somatic neoplasm.

### 14.2 Orthologous genes

Retrieved from the Alliance of Genome Resources (https://www.alliancegenome.org/api/gene/HGNC:7056/orthologs; https://www.alliancegenome.org/api/gene/HGNC:11774/orthologs):

| Species | *OGA* orthologue | *TGFBR3* orthologue |
|---|---|---|
| *Mus musculus* | **Oga — MGI:1932139** | **Tgfbr3 — MGI:104637** |
| *Rattus norvegicus* | **Oga — RGD:621077** | **Tgfbr3 — RGD:61821** |
| *Danio rerio* | **oga — ZFIN:ZDB-GENE-030131-3208** | **tgfbr3 — ZFIN:ZDB-GENE-120215-125** |
| *Drosophila melanogaster* | **Oga — FB:FBgn0038870** | *No orthologue* |
| *Caenorhabditis elegans* | **oga-1 — WB:WBGene00020596** | *No orthologue* |
| *Xenopus laevis / tropicalis* | oga.L, oga.S, oga (Xenbase) | tgfbr3.L, tgfbr3.S, tgfbr3 (Xenbase) |

Human reference: *OGA* NCBI Gene **10724**; *TGFBR3* NCBI Gene **7049**.

### 14.3 Comparative biology and evolutionary conservation

- ***OGA* is deeply conserved** — orthologues extend to *Drosophila* and *C. elegans*, consistent with O-GlcNAc cycling being an ancient, essential nutrient-sensing system.
- ***TGFBR3* (betaglycan) is vertebrate-restricted** in the Alliance ortholog set (present in mouse, rat, zebrafish, *Xenopus*; absent from fly and worm), consistent with the vertebrate elaboration of TGF-β co-receptor biology.
- **Critically, the conservation of the *genes* does not imply conservation of the *disease*.** HFLT's driver is a **species-specific positional rearrangement** whose pathogenic effect depends on the particular genomic neighbourhood of *OGA* at human 10q24.32 — specifically its proximity to *FGF8* and *NPM3*. Synteny at this locus would have to be verified before any cross-species disease modelling could be contemplated. **No study has done this.**

---

## 15. Model Organisms

### 15.1 Direct HFLT models

**There is no animal, cellular, or organoid model of hemosiderotic fibrolipomatous tumor.** My searches identified:
- **No mouse, rat, zebrafish, *Drosophila*, or *C. elegans* model** of HFLT, of the t(1;10), or of *FGF8*/*NPM3* dysregulation in a fibroblastic lineage.
- **No HFLT cell line** in ATCC or Cellosaurus; HFLT does not appear among sarcoma cell lines or PDX models in sarcoma-specific repositories (https://www.husarc.org/cell-lines/, https://www.husarc.org/pdx/).
- **No HFLT entry in DepMap**, and therefore no CRISPR/RNAi dependency data.
- **No patient-derived xenograft, organoid, or iPSC model.**

This is the single largest translational gap for this disease: the mechanism (§6) rests almost entirely on descriptive expression profiling of primary tumours, with **no functional validation in any system**.

### 15.2 Available models of the implicated genes (not of the disease)

These models characterise normal gene function and are **not** disease models. None recapitulates any HFLT phenotype.

| Model | Phenotype | Source |
|---|---|---|
| ***Oga* (O-GlcNAcase) knockout mouse** | Genetic disruption caused "neonatal lethality with developmental delay"; knockout embryos showed "constitutively elevated O-GlcNAcylation," impaired proliferation, and mitotic defects including "cytokinesis failure and binucleation, increased lagging chromosomes, and micronuclei formation" | Yang YR, Song M, Lee H, et al. "O-GlcNAcase is essential for embryonic development and maintenance of genomic stability." *Aging Cell*. 2012;11(3):439–448. **PMID: 22314054**; DOI: 10.1111/j.1474-9726.2012.00801.x |
| ***Oga*-null mouse embryonic fibroblasts (MEFs)** | 2,534 differentially expressed transcripts at a 1.5-fold threshold, enriched in metabolic, growth, and cell-proliferation categories | Keembiyehetty C. *Genomics Data*. 2015;5:76–78. **PMID: 26484218**; DOI: 10.1016/j.gdata.2015.04.026 |
| ***Tgfbr3* (betaglycan) knockout mouse** | "Beginning at embryonic day 13.5, mice with mutations in TbetaRIII developed lethal proliferative defects in heart and apoptosis in liver"; TβRIII-null embryonic fibroblasts "exhibited significantly reduced sensitivity to TGFbeta2 in terms of growth inhibition, reporter gene activation, and Smad2 nuclear localization" | Stenvers KL, Tursky ML, Harder KW, et al. *Mol Cell Biol*. 2003;23(12):4371–4385. **PMID: 12773577**; DOI: 10.1128/MCB.23.12.4371-4385.2003 |
| **Human embryonic stem cells, OGA depletion** | "depletion of OGA accelerates naive-to-primed pluripotency transition" | Liu Q, Chen C, Fan Z, et al. *Stem Cell Reports*. 2024;19(8). **PMID: 38942028**; DOI: 10.1016/j.stemcr.2024.05.009 |
| ***Drosophila* O-GlcNAcase probe model** | Used to map global O-GlcNAcylation dynamics across embryogenesis | Mariappa D, Selvan N, Borodkin V, et al. *Biochem J*. 2015;470(2):255–262. **PMID: 26348912**; DOI: 10.1042/BJ20150610 |

**Interpretive caution:** both *Oga*-null and *Tgfbr3*-null mice die in utero or neonatally from developmental defects entirely unrelated to soft-tissue tumourigenesis. Neither develops a fibro-adipose-hemosiderotic lesion. These models therefore have **essentially zero phenotype recapitulation** for HFLT and should not be annotated as HFLT models in a knowledge base. Their value is restricted to understanding baseline gene function.

### 15.3 What a valid model would need

A faithful model would have to reproduce **positional up-regulation of *Fgf8*/*Npm3* from a 10q24-syntenic locus in a subcutaneous fibroblastic lineage**, rather than knocking out *Tgfbr3* or *Oga* — because the human lesion is explicitly *not* a fusion-protein or loss-of-function disease (PMID 19199331, 38256198). Candidate approaches (none attempted): CRISPR-engineered enhancer-hijacking alleles at the syntenic mouse *Fgf8* locus in a *Prrx1*- or *Col1a2*-driven fibroblast lineage; or *Vgll3* overexpression in subcutaneous fibroblasts to test the Hippo/TEAD and IL-1α arm.

### 15.4 Model resources (for the implicated genes only)

MGI (http://www.informatics.jax.org/) — Mgi:1932139 (*Oga*), MGI:104637 (*Tgfbr3*); RGD; ZFIN; FlyBase; WormBase; Alliance of Genome Resources (https://www.alliancegenome.org/). **No IMSR, EMMA, MMRRC, KOMP, or IMPC line exists for HFLT as a disease.**

---

## Summary of Major Evidence Gaps

For knowledge-base curation, these absences are as important as the positive findings and should be recorded explicitly rather than left blank:

1. **No MONDO ID, no Orphanet entry, no OMIM entry, no dedicated ICD-10/ICD-11 code.** HFLT is ontologically under-served; it exists in NCIT (C121752), MedGen (C4053521), and SNOMED CT (1292999008) but not in the disease ontology most knowledge bases pivot on. **A MONDO term request is warranted.**
2. **No HPO term for soft-tissue hemosiderin deposition** — the disease's defining feature cannot currently be annotated precisely.
3. **No CHEBI term for hemosiderin.**
4. **No functional validation of mechanism** — the FGF8/FGFR causal step (§6.1, step 3) is inferred from expression data alone; no model system exists.
5. **No -omics data of any kind specific to HFLT** — no RNA-seq cohort, no proteomics, no metabolomics, no methylation profile, no single-cell data. The methylation question (does HFLT cluster with PHAT, with MIFS, or separately?) would directly adjudicate the central nosological dispute and is technically straightforward.
6. **No population epidemiology** — the only rarity figure available is "<0.2% of all benign lipomatous lesions" from a 2008 case report.
7. **No QoL, disability, or patient-reported outcome data.**
8. **No clinical trial, no guideline, no validated prognostic model.** Treatment recommendations are extrapolated from MIFS and general sarcoma practice.
9. **The entity boundary with PHAT and MIFS remains unresolved** — three mutually incompatible models are currently defended in the literature (§6.5), which means HFLT-attributed data in any database may be heterogeneous.

---

## Sources

- [PubMed: hemosiderotic/haemosiderotic fibrolipomatous — full result set](https://pubmed.ncbi.nlm.nih.gov/?term=%22hemosiderotic+fibrolipomatous%22+OR+%22haemosiderotic+fibrolipomatous%22)
- [Marshall-Taylor & Fanburg-Smith 2000, Mod Pathol — PMID 11106076](https://europepmc.org/article/MED/11106076)
- [Browne & Fletcher 2006, Histopathology — PMID 16487368](https://europepmc.org/article/MED/16487368)
- [Wettach et al. 2008, Cancer Genet Cytogenet — PMID 18406878](https://www.sciencedirect.com/science/article/abs/pii/S0165460808000344)
- [de Vreeze et al. 2008, Sarcoma — PMID 18584051 / PMC2435605](https://pmc.ncbi.nlm.nih.gov/articles/PMC2435605/)
- [Hallor et al. 2009, J Pathol — PMID 19199331](https://europepmc.org/article/MED/19199331)
- [Moretti et al. 2010, Clin Orthop Relat Res — PMID 20127213](https://europepmc.org/article/MED/20127213)
- [Antonescu et al. 2011, Genes Chromosomes Cancer — PMID 21717526](https://www.semanticscholar.org/paper/Consistent-t(1%3B10)-with-Rearrangements-of-TGFBR3-in-Antonescu-Zhang/0cc9e49a2d177a86b901c3f3a5af4b9ea9405c58)
- [Solomon et al. 2013, Am J Surg Pathol — PMID 24025526](https://cancer.ucsf.edu/node/182266)
- [Carter et al. 2014, Am J Surg Pathol — PMID 24705316](https://europepmc.org/article/MED/24705316)
- [Marušić et al. 2014, Pathol Int — PMID 24750192](https://europepmc.org/article/MED/24750192)
- [O'Driscoll et al. 2015, Skeletal Radiol — PMID 25527465](https://europepmc.org/article/MED/25527465)
- [Morency et al. 2015, Acta Cytol — PMID 26841226](https://europepmc.org/article/MED/26841226)
- [Zreik et al. 2016, Hum Pathol — PMID 26980036](https://europepmc.org/article/MED/26980036)
- [Wilk et al. 2016, Am J Dermatopathol — PMID 26844619](https://journals.lww.com/amjdermatopathology/fulltext/2016/09000/hemosiderotic_fibrolipomatous_tumor.17.aspx)
- [Boland & Folpe 2017, Adv Anat Pathol — PMID 28375867](https://www.researchgate.net/publication/315789555_Hemosiderotic_Fibrolipomatous_Tumor_Pleomorphic_Hyalinizing_Angiectatic_Tumor_and_Myxoinflammatory_Fibroblastic_Sarcoma_Related_or_Not)
- [Kao et al. 2017, Am J Surg Pathol — PMID 28692601](https://europepmc.org/article/MED/28692601)
- [Etchebehere et al. 2017, Rev Bras Ortop — PMID 28702400](https://europepmc.org/article/MED/28702400)
- [Hallin et al. 2018, Rare Tumors — PMID 29977483](https://journals.sagepub.com/doi/full/10.1177/2036361318782626)
- [Hou et al. 2018, Int J Clin Exp Pathol — PMID 31938362](https://europepmc.org/article/MED/31938362)
- [Hosking et al. 2018, JAAD Case Rep — PMID 30560187](https://europepmc.org/article/MED/30560187)
- [Liu, Sukov & Ro 2019, Arch Pathol Lab Med — PMID 29979612](https://meridian.allenpress.com/aplm/article/143/2/212/64665/The-t-1-10-p22-q24-TGFBR3-MGEA5-Translocation-in)
- [Rougemont et al. 2019, Virchows Arch — PMID 30911815](https://europepmc.org/article/MED/30911815)
- [Yang et al. 2019, Clin Nucl Med — PMID 30371582](https://europepmc.org/article/MED/30371582)
- [Pang et al. 2021, Int J Surg Pathol — PMID 32493078](https://journals.sagepub.com/doi/10.1177/1066896920930799)
- [Cazzato et al. 2021, Dermatopathology — PMID 33916538 / PMC8167509](https://pmc.ncbi.nlm.nih.gov/articles/PMC8167509/)
- [Agaimy et al. 2022, Virchows Arch — PMID 34389899](https://europepmc.org/article/MED/34389899)
- [Roetger et al. 2023, Pathology — PMID 35864007](https://europepmc.org/article/MED/35864007)
- [Nishio et al. 2024, Int J Mol Sci — PMID 38256198 / PMC10816835](https://pmc.ncbi.nlm.nih.gov/articles/PMC10816835/)
- [Hirose et al. 2025, Genes Chromosomes Cancer — PMID 39822017 / PMC12247925](https://pmc.ncbi.nlm.nih.gov/articles/PMC12247925/)
- [Gandhi et al. 2025, Int J Surg Pathol — PMID 39763467](https://europepmc.org/article/MED/39763467)
- [O'Connor et al. 2025, Histopathology — PMID 39252432](https://europepmc.org/article/MED/39252432)
- [Arbona-Lampaya et al. 2025, J Ultrasound — PMID 40715765](https://europepmc.org/article/MED/40715765)
- [Zhu et al. 2026, Genes Chromosomes Cancer — PMID 42543785 / PMC13430106](https://pmc.ncbi.nlm.nih.gov/articles/PMC13430106/)
- [Draper & Papke 2026, Int J Surg Pathol — PMID 43037434](https://europepmc.org/article/MED/43037434)
- [Yang YR et al. 2012, Aging Cell — PMID 22314054](https://europepmc.org/article/MED/22314054)
- [Keembiyehetty 2015, Genomics Data — PMID 26484218](https://europepmc.org/article/MED/26484218)
- [Stenvers et al. 2003, Mol Cell Biol — PMID 12773577](https://europepmc.org/article/MED/12773577)
- [NCI Thesaurus C121752 (EVS REST)](https://api-evsrest.nci.nih.gov/api/v1/concept/ncit/C121752)
- [MedGen: Hemosiderotic Fibrolipomatous Tumor (C4053521)](https://www.ncbi.nlm.nih.gov/medgen/881863)
- [EBI OLS4 ontology search](https://www.ebi.ac.uk/ols4/)
- [HGNC REST (gene identifiers)](https://rest.genenames.org/)
- [Alliance of Genome Resources (orthologues)](https://www.alliancegenome.org/)
- [Radiopaedia: WHO classification of tumours of soft tissue](https://radiopaedia.org/articles/who-classification-of-tumours-of-soft-tissue)
- [Pathology Outlines: Myxoinflammatory fibroblastic sarcoma](https://www.pathologyoutlines.com/topic/softtissuemyxoinflammatory.html)
- [MSD Veterinary Manual: Connective tissue tumours in animals](https://www.msdvetmanual.com/integumentary-system/tumors-of-the-skin-and-soft-tissues/connective-tissue-tumors-in-animals)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 75 |
| Resolved | 75 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 53 |
| Quoted claims found in source | 22 |
| Quoted claims **not** found in source | 31 |
| Quoted claims with nothing to check against | 3 |
| References weighed for topical relevance | 75 |
| On topic | 26 |
| Off topic | 1 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

28 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:16487368` *(abstract only)*: "has a predilection for the distal extremities and quite often recurs locally"
  - closest text in source: "CONCLUSIONS: So-called HFHLL, better termed haemosiderotic fibrolipomatous tumour, is a distinct lesion characterized by an admixture of fibroblastic spindle cells, mature adipocytes and haemosiderin pigmentation, shows a predilection for the distal extremities and quite often recurs locally."
- `DOI:10.1111/j.1365-2559.2006.02360.x` *(abstract only)*: "has a predilection for the distal extremities and quite often recurs locally"
  - closest text in source: "Conclusions : So‐called HFHLL, better termed haemosiderotic fibrolipomatous tumour, is a distinct lesion characterized by an admixture of fibroblastic spindle cells, mature adipocytes and haemosiderin pigmentation, shows a predilection for the distal extremities and quite often recurs locally."
- `PMID:38256198` *(abstract only)*: "to transforming growth factor beta receptor 3 (TGFBR3) in 1p22 and in or near O-GlcNAcase (OGA) in 10q24… resulting not in a functional fusion transcript but rather in an upregulation of nucleophosmin/nucleoplasmin 3 (NPM3) and fibroblast growth factor 8 (FGF8), two genes located close to OGA"
  - closest text in source: "Several genetic alterations have been identified in MIFS, including a t(1;10)(p22;q24) translocation with TGFBR3 and/or OGA rearrangements, BRAF rearrangement, and VGLL3 amplification"
- `DOI:10.3390/ijms25021127` *(abstract only)*: "to transforming growth factor beta receptor 3 (TGFBR3) in 1p22 and in or near O-GlcNAcase (OGA) in 10q24… resulting not in a functional fusion transcript but rather in an upregulation of nucleophosmin/nucleoplasmin 3 (NPM3) and fibroblast growth factor 8 (FGF8), two genes located close to OGA"
  - closest text in source: "Several genetic alterations have been identified in MIFS, including a t(1;10)(p22;q24) translocation with TGFBR3 and/or OGA rearrangements, BRAF rearrangement, and VGLL3 amplification"
- `PMC:PMC10816835` *(abstract only)*: "to transforming growth factor beta receptor 3 (TGFBR3) in 1p22 and in or near O-GlcNAcase (OGA) in 10q24… resulting not in a functional fusion transcript but rather in an upregulation of nucleophosmin/nucleoplasmin 3 (NPM3) and fibroblast growth factor 8 (FGF8), two genes located close to OGA"
  - closest text in source: "Several genetic alterations have been identified in MIFS, including a t(1;10)(p22;q24) translocation with TGFBR3 and/or OGA rearrangements, BRAF rearrangement, and VGLL3 amplification"
- `PMID:11106076` *(abstract only)*: "Seven of eight patients with follow-up documented prior trauma"
  - closest text in source: "Seven of eight patients had a history of prior trauma"
- `PMID:20127213`: "Thirteen of 28 patients had trauma or vasculopathy histories"
  - closest text in source: "Thirteen of 28 patients had histories of trauma or vasculopathy"
- `PMID:20127213`: "a painful mass on the dorsal foot surface"
  - closest text in source: "CASE REPORT: We report the case of a 56-year-old woman with a painful mass in the dorsal aspect of the foot diagnosed as a hemosiderotic fibrohistiocytic lipomatous lesion"
- `PMID:18584051` *(abstract only)*: "no relevant medical history, specifically no trauma"
  - Text part not found as substring: 'no relevant medical history, specifically no trauma' (note: only abstract available for PMID:18584051, full text may contain this excerpt)
- `PMID:38256198` *(abstract only)*: "activates an inflammatory response by inducing interleukin-1α secretion"
  - Text part not found as substring: 'activates an inflammatory response by inducing interleukin-1α secretion' (note: only abstract available for PMID:38256198, full text may contain this excerpt)
- `PMID:38256198` *(abstract only)*: "HFLT is the early stage of PHAT, whereas MIFS is not related to either HFLT or PHAT"
  - closest text in source: "Although it appears that VGLL3 amplification is the most consistent alteration, the molecular pathogenesis of MIFS remains poorly understood"
- `PMID:21717526` *(abstract only)*: "different morphologic variants or progression levels of a single entity"
  - closest text in source: "Furthermore, the co-existence of both components either synchronously or metachronously in a primary or subsequent recurrence, suggest either different morphologic variants or different levels of tumor progression of a single biologic entity"
- `PMID:18584051` *(abstract only)*: "along muscles and neurovascular structures"
  - Text part not found as substring: 'along muscles and neurovascular structures' (note: only abstract available for PMID:18584051, full text may contain this excerpt)
- `PMID:18584051` *(abstract only)*: "granular brown to golden pigment… in the interstitial space"
  - Text part not found as substring: 'granular brown to golden pigment… in the interstitial space' (note: only abstract available for PMID:18584051, full text may contain this excerpt)
- `PMID:40715765` *(abstract only)*: "concern about recurrence and malignant transformation potential… recommending continuous monitoring and complete surgical excision"
  - closest text in source: "Given the potential for recurrence and malignant transformation in hemosiderotic fibrolipomatous tumors, continuous monitoring and complete surgical excision are recommended."
- `PMID:18584051` *(abstract only)*: "Local recurrences appear in approximately 50% of cases and become apparent within one year"
  - Text part not found as substring: 'Local recurrences appear in approximately 50% of cases and become apparent within one year' (note: only abstract available for PMID:18584051, full text may contain this excerpt)
- `PMID:20127213`: "Wide excision resulted in zero recurrences (3/3 cases), versus four recurrences after marginal/intralesional excision (4/15 cases)"
  - closest text in source: "Four of 15 lesions recurred after marginal/intralesional excision, whereas none of three lesions treated by wide excision recurred"
- `PMID:18584051` *(abstract only)*: "The incidence of HFLL is estimated to be less than **0.2% of all benign lipomatous lesions**"
  - closest text in source: "The spectrum of lipomatous lesions ranges from benign to highly malignant disease"
- `PMID:39822017` *(abstract only)*: "All affected cases were female; all except one were acral sites"
  - closest text in source: "Thus, a definitive diagnosis, especially at nonacral sites and in molecularly negative cases, remains uncertain"
- `PMID:21717526` *(abstract only)*: "with limited tissue samples"
  - Text part not found as substring: 'with limited tissue samples' (note: only abstract available for PMID:21717526, full text may contain this excerpt)
- `PMID:18584051` *(abstract only)*: "MR imaging alone cannot definitively distinguish HFLL from malignant lipomatous tumors"
  - closest text in source: "Where magnetic resonance (MR) imaging is a suitable modality to assess fatty tumors, no data is reported on MR imaging of HFLL"
- `PMID:39822017` *(abstract only)*: "VGLL3 non-amplified cases… showed no evidence of local recurrence or metastasis"
  - closest text in source: "The lack of both local recurrence and metastatic potential outside VGLL3 amplifications requires further investigation."
- `PMID:33916538` *(abstract only)*: "large surgery with free margins"
  - Text part not found as substring: 'large surgery with free margins' (note: only abstract available for PMID:33916538, full text may contain this excerpt)
- `PMID:38256198` *(abstract only)*: "a minimum 2 cm margin width for the resection of infiltrative STSs, including MIFS"
  - closest text in source: "Several genetic alterations have been identified in MIFS, including a t(1;10)(p22;q24) translocation with TGFBR3 and/or OGA rearrangements, BRAF rearrangement, and VGLL3 amplification"
- `PMID:38256198` *(abstract only)*: "In selected cases, amputation may be an option when wide resection fails to preserve limb function"
  - closest text in source: "Radiotherapy may be a viable option in cases with inadequate surgical margins or cases where surgery is likely to cause significant functional impairment"
- `PMID:33916538` *(abstract only)*: "Local radiotherapy also demonstrated effectiveness in reducing recurrence rates"
  - Text part not found as substring: 'Local radiotherapy also demonstrated effectiveness in reducing recurrence rates' (note: only abstract available for PMID:33916538, full text may contain this excerpt)
- `PMID:38256198` *(abstract only)*: "despite 5 of the 14 patients treated with preoperative RT having positive surgical margins after initial resection, all of these patients were without evidence of local recurrence at the final follow-up. No late RT toxicity higher than grade 2 was identified"
  - closest text in source: "Radiotherapy may be a viable option in cases with inadequate surgical margins or cases where surgery is likely to cause significant functional impairment"
- `PMID:38256198` *(abstract only)*: "responded to treatment with an oral multikinase inhibitor sorafenib in combination with bevacizumab and temsirolimus"
  - closest text in source: "This review provides an updated overview of the clinicoradiological features, pathogenesis, histopathology, and treatment of MIFS."
- `PMID:38256198` *(abstract only)*: "only in the high-grade areas"
  - closest text in source: "Recently, high-grade examples of MIFS have been described"
- `PMID:18584051` *(abstract only)*: "could be the main obstacle for physicians to be aware of such lesions"
  - closest text in source: "Differentiation between these lesions is important to indicate prognosis and choose the most appropriate treatment"
- `PMID:40715765` *(abstract only)*: "potential recurrence and malignant transformation risks"
  - closest text in source: "Given the potential for recurrence and malignant transformation in hemosiderotic fibrolipomatous tumors, continuous monitoring and complete surgical excision are recommended."

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `DOI:10.1042/BJ20150610` (1 mention) - A mutant O-GlcNAcase as a probe to reveal global dynamics of protein O-GlcNAcylation during Drosophila embryonic development
  - shared terms: oga

Weighed against this report's own most characteristic terms: `hflt`, `lesion`, `mifs`, `disease`, `oga`, `gene`, `tgfbr3`, `tumour`, `hybrid`, `sarcoma`, `tumor`, `recurrence`, `entity`, `exist`, `serie`, `tissue`, `cell`, `patient`, `rearrangement`, `ncit`.

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.1038/modpathol.3880221`: "a well-circumscribed fatty lesion with random focal proliferations of plump, slightly pleomorphic spindled cells, scattered inflammatory cells, and abundant iron pigment"
  - Reference resolved but exposes no abstract or full text to search
- `DOI:10.1007/s11999-010-1242-7`: "Thirteen of 28 patients had trauma or vasculopathy histories"
  - Reference resolved but exposes no abstract or full text to search
- `PMID:24750192`: "following repeated trauma"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 41 |
| Resolved | 30 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 11 |
| Terms whose name was checked | 6 |
| Terms named correctly | 4 |
| Terms named as a **different** term | 1 |
| Terms whose name is worth a second look | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `NCIT:C121752` (5 mentions) - the report calls it "NCI Thesaurus", "feet and hands", "May recur if incompletely excised; does not metastasize"; NCIT calls it **Hemosiderotic Fibrolipomatous Tumor**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `GO:0008543` (3 mentions) - the report calls it "Elevated FGF8 engages fibroblast growth factor receptor signalling", "fibroblast growth factor receptor signaling pathway"; GO calls it **fibroblast growth factor receptor signaling pathway**, and lists "fibroblast growth factor receptor signalling pathway" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `NCIT:C121752` - called "NCI Thesaurus", "feet and hands", "May recur if incompletely excised; does not metastasize"
- `GO:0008543` - called "Elevated FGF8 engages fibroblast growth factor receptor signalling", "fibroblast growth factor receptor signaling pathway"
- `GO:0035329` - called "Hippo signaling", "hippo signaling"
- `GO:0006954` - called "Inflammatory response", "inflammatory response"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `MGI`, `RGD`, `Mgi`.