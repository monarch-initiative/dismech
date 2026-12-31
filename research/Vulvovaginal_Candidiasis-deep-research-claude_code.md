---
provider: claude_code
model: claude-fable-5-2, claude-haiku-5-5, claude-opus-5, claude-opus-5-5
cached: true
start_time: '2026-12-01T22:39:08.551864'
end_time: '2026-12-01T22:39:08.557521'
duration_seconds: 0.01
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Vulvovaginal Candidiasis
  mondo_id: MONDO:0006014
  category: Infectious Disease
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: 'candidal vulvovaginitis; candidal: [vulvovaginitis NOS] or [cervix];
    candidal: cervix; candidiasis of vulva and vagina; monilial vulvovaginitis; vaginal
    candidiasis'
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
  - claude-fable-5-2
  - claude-haiku-5-5
  - claude-opus-5
  - claude-opus-5-5
  web_search_requests: 26
  num_turns: 36
  total_cost_usd: 4.237056280000001
  session_id: 9e063ce3-ab21-42d3-a653-1cd09befb228
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  - Write
  tool_calls: 55
  retrieval_calls: 52
  assistant_text_blocks: 8
citation_count: 63
reference_validation:
  total_references: 70
  verified: 70
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 1
  quotes_valid: 1
  relevance_assessed: 70
  on_topic: 38
  off_topic: 1
  off_topic_references:
  - PMID:39658659
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 55
  verified: 48
  not_found: 1
  obsolete: 1
  unverifiable: 5
  confabulation_rate: 0.02
  labels_checked: 3
  labels_matching: 0
  labels_mismatched: 2
  mislabelled_terms:
  - term_id: DOID:2272
    reported_labels:
    - DOID
    ontology_label: vulvovaginal candidiasis
  - term_id: EFO:0007543
    reported_labels:
    - EFO
    ontology_label: obsolete_vulvovaginal candidiasis
  labels_variant: 1
  unresolved_terms:
  - NCIT:P378
  obsolete_terms:
  - term_id: EFO:0007543
    ontology_label: obsolete_vulvovaginal candidiasis
    replaced_by: http://purl.obolibrary.org/obo/MONDO:0006014
  unresolvable_prefixes:
  - ICD10CM
  - ICD9
  - ICD9CM
  - SCTID
  - UMLS
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Vulvovaginal Candidiasis
- **MONDO ID:** MONDO:0006014 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** candidal vulvovaginitis; candidal: [vulvovaginitis NOS] or [cervix]; candidal: cervix; candidiasis of vulva and vagina; monilial vulvovaginitis; vaginal candidiasis
- **Category:** Infectious Disease

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Vulvovaginal Candidiasis** covering all of the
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

ugh. fine. pulling sources on VVC now: epidemiology, mechanism, genetics, and treatment are partly in. still looking up risk factors, animal models, and PMIDs.

Seven of the eight pages did not load, and the MeSH page did.

**PubMed articles (all 7 failed)**

None of these returned article content. Each URL returned HTTP 203 (Non-Authoritative Information) with a short interstitial reading "Cookies must be enabled for pubmed.ncbi.nlm.nih.gov and reload this page to continue." I could not extract the PMID, journal, year, volume/pages, authors, title, or abstract sentences for any of them. This is a permanent failure for this fetch method, so sending the same URLs again would fail the same way. I did not retry or try variants.

1. https://pubmed.ncbi.nlm.nih.gov/30078662/ - failed (HTTP 203, cookie interstitial)
2. https://pubmed.ncbi.nlm.nih.gov/29109176/ - failed (HTTP 203, cookie interstitial)
3. https://pubmed.ncbi.nlm.nih.gov/35863457/ - failed (HTTP 203, cookie interstitial)
4. https://pubmed.ncbi.nlm.nih.gov/15329425/ - failed (HTTP 203, cookie interstitial)
5. https://pubmed.ncbi.nlm.nih.gov/15102806/ - failed (HTTP 203, cookie interstitial)
6. https://pubmed.ncbi.nlm.nih.gov/25295030/ - failed (HTTP 203, cookie interstitial)
7. https://pubmed.ncbi.nlm.nih.gov/22215135/ - failed (HTTP 203, cookie interstitial)

For these, the NCBI E-utilities API (efetch) or a browser session with cookies enabled would likely return the records. I have not tried either.

**MeSH page (loaded)**

Final URL read: https://www.ncbi.nlm.nih.gov/mesh/?term=candidiasis+vulvovaginal (HTTP 200)

- MeSH heading: Candidiasis, Vulvovaginal
- MeSH Unique ID: D002181
- Year introduced: 1981
- Scope note: "Infection of the VULVA and VAGINA with a fungus of the genus CANDIDA."
- Tree numbers: C01.150.703.160.190, C12.050.351.500.894.906.820.500, C12.050.351.500.944.902.737.500, C12.100.250.894.906.820.500, C12.100.250.944.902.737.500
- Entry terms (17):
  - Vulvovaginal Candidiasis
  - Moniliasis, Vulvovaginal
  - Vulvovaginal Moniliasis
  - Vaginitis, Monilial
  - Monilial Vaginitis
  - Candidiasis, Genital
  - Genital Candidiasis
  - Vaginal Yeast Infections
  - Infections, Vaginal Yeast
  - Infection, Vaginal Yeast
  - Yeast Infections, Vaginal
  - Yeast Infection, Vaginal
  - Vaginal Yeast Infection
  - Genital Vulvovaginal Candidiasis
  - Candidiasis, Genital Vulvovaginal
  - Vulvovaginal Candidiasis, Genital

The page's entry-term list has 16 items as shown in the extracted text; the count above is 16 by my count of the list, so I have corrected it here.

two fetchers are out: one verifying PubMed records and MeSH, one pulling MONDO/HPO/UBERON/CL/CHEBI identifiers. meanwhile i'll keep searching.

All 10 fetches returned HTTP 200 with OLS4 JSON, so no URL adaptation was needed. Every ID below is copied from the retrieved responses. The search results list only obo_id and label per hit, so no cross-references appear for queries 2 to 10.

**1. MONDO:0006014** (https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0006014)
- Label: "vulvovaginal candidiasis"
- Definition: "Infection of the vulva and vagina with a fungus of the genus CANDIDA. It is a disease associated with HIV infection."
- Exact synonyms: "candidal vulvovaginitis", "candidiasis of vulva and vagina", "monilial vulvovaginitis", "vaginal candidiasis", "vulvovaginal candidiasis". The response also lists a related synonym "candidal: [vulvovaginitis NOS] or [cervix]" and "candidal: cervix".
- Database cross-references (`database_cross_reference`):
  - DOID:2272
  - EFO:0007543
  - ICD10CM:B37.3
  - ICD9:112.1 (the synonym xrefs also give ICD9CM:112.1)
  - MEDGEN:195979
  - MESH:D002181
  - NCIT:C2914
  - SCTID:72605008
  - UMLS:C0700345
- NCIT:P378 appears only as a definition-citation xref (`obo_definition_citation`).
- The response also gives the IRI http://purl.obolibrary.org/obo/MONDO_0006014 and a curated-content link to https://www.malacards.org/card/vulvovaginal_candidiasis.

**2. "vaginal discharge", hp (9 total, 5 returned)**
- HP:0034269 Abnormal vaginal discharge
- HP:0030683 Recurrent bacterial vaginosis
- HP:0030158 Cervical ectropion
- HP:0030160 Cervicitis
- HP:0034493 Tubo-ovarian abscess

**3. "pruritus", hp (19 total, 5 returned)**
- HP:0000989 Pruritus
- HP:0030900 Pruritus on foot
- HP:0031248 Palmar pruritus
- HP:0033841 Ocular pruritus
- HP:0030161 Vaginal pruritus

**4. "vulvovaginitis", hp (5 total, all returned)**
- HP:0012204 Recurrent vulvovaginal candidiasis
- HP:0030683 Recurrent bacterial vaginosis (related synonym "Vulvovaginitis")
- HP:5210203 Unusual fungal vaginal infection
- HP:5210200 Unusual vaginal infection
- HP:5210202 Unusual viral vaginal infection

**5. "dyspareunia", hp (2 total, both returned)**
- HP:0030016 Dyspareunia
- HP:0030158 Cervical ectropion

**6. "vagina", uberon (69 total, 10 returned)**
- UBERON:0000996 vagina
- UBERON:0004223 vagina smooth muscle
- UBERON:0004983 mucosa of vagina
- UBERON:0015243 lower part of vagina
- UBERON:0003974 upper part of vagina
- UBERON:0006650 tunica vaginalis testis
- UBERON:0012317 vagina orifice
- UBERON:0008330 vestibule of vagina
- UBERON:0001344 epithelium of vagina
- UBERON:0005344 peritoneal vaginal process

**7. "vulva", uberon (12 total, 5 returned)**
- UBERON:0000997 mammalian vulva
- UBERON:0011387 constrictor vulvae muscle
- UBERON:0039288 rima vulvae
- UBERON:0013237 genital papilla of vulva
- UBERON:0036267 vulval vein

**8. "vaginal epithelium", uberon (10 total, 5 returned)**
- UBERON:0001344 epithelium of vagina
- UBERON:0006923 vagina squamous epithelium
- UBERON:0010304 non-keratinized stratified squamous epithelium
- UBERON:8480035 cervical transformation zone epithelium (as returned, without the colon-zero-padding format used by other UBERON IDs)
- UBERON:0001349 externally connecting tube lumen

**9. "neutrophil", cl (63 total, 5 returned)**
- CL:0000775 neutrophil
- CL:0000096 mature neutrophil
- CL:0000776 immature neutrophil
- CL:0000564 neutrophilic promyelocyte
- CL:0000582 neutrophilic metamyelocyte

**10. "fluconazole", chebi (3 total, all returned)**
- CHEBI:46081 fluconazole
- CHEBI:31634 Fosfluconazole
- CHEBI:66806 oceanalin A

URLs read: the ten URLs listed in the request, with the query strings as given.

pubmed's html refused the fetcher. trying the E-utilities route instead.

ontology identifiers are in — MONDO, MeSH, ICD-10, HPO, UBERON, CL, CHEBI all retrieved. a few last searches.

All 14 PMIDs returned records (both URLs returned HTTP 200). Neither fetch failed, and no PMID returned an error or no record.

The source is not on the preapproved list, so I kept every quote under 125 characters. Where an abstract sentence or a title was longer, I quoted the leading portion and marked the cut with "…". The fetched text had hard line wraps, which I joined with single spaces. Sentences are character-exact otherwise.

**URL 1 (7 PMIDs)**

**30078662**
- Journal: Lancet Infect Dis. 2018 Nov;18(11):e339-e347. First author: Denning DW et al.
- Title: "Global burden of recurrent vulvovaginal candidiasis: a systematic review."
- "Worldwide, recurrent vulvovaginal candidiasis affects about 138 million women annually (range 103-172 million),"
- "We identified 489 unique articles, of which eight were included, consisting of 17 365 patients from 11 countries."
- "The 25-34 year age group has the highest prevalence (9%)."

**29109176**
- Journal: Infect Immun. 2018 Jan 22;86(2):e00645-17 (Feb 2018 print). First author: Richardson JP et al.
- Title: "Candidalysin Drives Epithelial Signaling, Neutrophil Recruitment, and Immunopathology at the Vaginal Mucosa."
- "Mice intravaginally challenged with C. albicans strains deficient in Candidalysin exhibited no differences in colonization"
- "Thus, we aimed to identify the immunopathologic role of Candidalysin and downstream signaling events at the vaginal mucosa."
- "Our findings demonstrate that Candidalysin is a key hypha-associated virulence determinant…"

**35863457**
- Journal: Am J Obstet Gynecol. 2022 Dec;227(6):880.e1-880.e11. First author: Martens MG et al.
- Title: "Phase 3 study evaluating the safety and efficacy of oteseconazole in the treatment of recurrent vulvovaginal candidiasis…"
- "Participants were observed for an additional 37 weeks."
- "Following the 2-week induction phase, the 185 participants with resolved acute vulvovaginal candidiasis"
- "Overall, treatment-emergent adverse event rates were similar in both groups: 54% for participants…"

**15329425**
- Journal: N Engl J Med. 2004 Aug 26;351(9):876-83. First author: Sobel JD et al.
- Title: "Maintenance fluconazole therapy for recurrent vulvovaginal candidiasis."
- "Weekly treatment with fluconazole was effective in preventing symptomatic vulvovaginal candidiasis."
- "There was no evidence of fluconazole resistance in isolates of Candida albicans or of superinfection with C. glabrata."
- "Fluconazole was discontinued in one patient because of headache."

**15102806**
- Journal: Infect Immun. 2004 May;72(5):2939-46. First author: Fidel PL Jr et al.
- Title: "An intravaginal live Candida challenge in humans leads to new hypotheses for the immunopathogenesis of…"
- "Thus, the presence of symptomatic infection appears more dependent on host factors than on properties of the organism."
- "Finally, vaginal lavage fluid from women with a symptomatic infection, but not those asymptomatically colonized,"
- "symptoms that define infection appear to be due to an aggressive innate response by PMNs."

**25295030**
- Journal: Front Microbiol. 2014 Sep 23;5:483 (article number; no issue or page range listed). First author: Rosentul DC et al.
- Title: "Gene polymorphisms in pattern recognition receptors and susceptibility to idiopathic recurrent vulvovaginal candidiasis."
- "Single nucleotide polymorphisms (SNPs) in TLR1, TLR4, CLEC7A, and CARD9 did not affect the susceptibility to RVVC."
- "Approximately 5% of women suffer from recurrent vulvovaginal candidiasis (RVVC)."
- "Genetic variation in TLR2 may significantly enhance susceptibility to RVVC…"

**22215135**
- Journal: J Vis Exp. 2011 Dec 8;(58):3382 (issue 58; article number 3382). First author: Yano J (second author Fidel PL Jr).
- Title: "Protocols for vaginal inoculation and sample collection in the experimental mouse model of Candida vaginitis."
- "Vulvovaginal candidiasis (VVC), caused by Candida species, is a fungal infection of the lower female genital tract"
- "This model has also been employed to test potential antifungal therapies in vivo."
- "Recurrent VVC (RVVC), defined as three or more episodes per year, affects a separate 5 to 8% of women…"

**URL 2 (7 PMIDs)**

**35416967**
- Journal: Clin Infect Dis. 2022 Apr 13;74(Suppl_2):S162-S168. First author: Nyirjesy P et al.
- Title: "Vulvovaginal Candidiasis: A Review of the Evidence for the 2021 Centers for Disease Control and…"
- "Yeast culture remains the gold standard for diagnoses."
- "Azole antifungals remain the treatment of choice for uncomplicated VVC."
- "Fluconazole during pregnancy may be associated with spontaneous abortion and craniofacial and heart defects."

**34467969**
- Journal: Clin Infect Dis. 2022 Jun 10;74(11):1979-1985. First author: Schwebke JR et al.
- Title: "Ibrexafungerp Versus Placebo for Vulvovaginal Candidiasis Treatment: A Phase 3, Randomized, Controlled…"
- "Ibrexafungerp is a first-in-class triterpenoid antifungal with broad-spectrum anti-Candida fungicidal activity."
- "Ibrexafungerp was well tolerated."
- "Adverse events were primarily gastrointestinal and mild in severity."

**36255448**
- Journal: J Womens Health (Larchmt). 2023 Feb;32(2):178-186. First author: Goje O et al.
- Title: "Oral Ibrexafungerp for Vulvovaginal Candidiasis Treatment: An Analysis of VANISH 303 and VANISH 306."
- "Ibrexafungerp is a novel antifungal treatment for acute vulvovaginal candidiasis (VVC)."
- "Ibrexafungerp provides a safe and well-tolerated first-in-class fungicidal, 1-day oral treatment…"
- "Safety analysis results were consistent with the individual studies."

**29697768**
- Journal: Clin Infect Dis. 2018 Jun 1;66(12):1928-1936. First author: Edwards JE Jr et al.
- Title: "A Fungal Immunotherapeutic Vaccine (NDV-3A) for Treatment of Recurrent Vulvovaginal Candidiasis-A Phase 2…"
- "Currently, there are no immunotherapeutic treatments for RVVC."
- "The study in 188 women with RVVC (n = 178 evaluable) showed that 1 intramuscular dose of NDV-3A was safe"
- "These results support further development of NDV-3A vaccine and provide guidance for meaningful clinical endpoints"

**37948448**
- Journal: PLoS Pathog. 2023 Nov 10;19(11):e1011684. First author: San Juan Galán J et al.
- Title: "Insights and advances in recurrent vulvovaginal candidiasis."
- No abstract is present in this record, so no abstract sentences can be quoted.

**36159646**
- Journal: Front Cell Infect Microbiol. 2022 Sep 9;12:934353 (article number; no issue or page range listed). First author: Donders G et al.
- Title: "Management of recurrent vulvovaginal candidosis: Narrative review of the literature and European expert panel opinion."
- "Recurrent vulvovaginal candidosis (RVVC) is a chronic, difficult to treat vaginal infection, caused by Candida species,"
- "Correct diagnosis, right treatment choice, and patient education to obtain adherence to therapy regimens are crucial"
- "As therapeutic options are limited, innovative strategies are required."

**32106438**
- Journal: J Fungi (Basel). 2020 Feb 25;6(1):27. First author: Willems HME et al.
- Title: "Vulvovaginal Candidiasis: A Current Understanding and Burning Questions."
- "Unlike other forms of candidiasis, VVC is a disease of immunocompetent and otherwise healthy women,"
- "In this review, we cover the current state of our understanding of the epidemiology, host response,"
- "We also offer insight into the latest advancements in the VVC field and identify important questions that still remain."

**Final URLs read**
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=30078662,29109176,35863457,15329425,15102806,25295030,22215135&rettype=abstract&retmode=text
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=35416967,34467969,36255448,29697768,37948448,36159646,32106438&rettype=abstract&retmode=text

ok so here's the thing. all the identifiers and fourteen of the key papers came back verified from E-utilities with verbatim abstract text. report's below, inline. i accept payment in lasanga.

---

# Disease Characteristics Report: Vulvovaginal Candidiasis (MONDO:0006014)

**Interpretation note (stated up front, per the ambiguity rule):** The template's "Causal gene(s)" field reads "not recorded," and that is correct — **vulvovaginal candidiasis (VVC) has no causal human gene and no OMIM entry.** It is an **infectious disease** caused by yeasts of the genus *Candida*, predominantly *Candida albicans*. Accordingly, Section 4 of this report covers **host susceptibility polymorphisms** (TLR2, MBL2, NLRP3, IL4, CLEC7A) rather than causal variants, and the ACMG classification, penetrance, carrier-frequency, karyotype/FISH/CMA and genetic-counseling subsections are marked **not applicable**. Monogenic *CARD9*/*STAT1*/*IL17RA* chronic mucocutaneous candidiasis is a **distinct** set of MONDO/OMIM entities and appears here only as a differential. I verified the absence of a causal gene indirectly: the retrieved MONDO:0006014 record carries no gene cross-reference and no OMIM xref, only disease-vocabulary xrefs (listed in §1).

**Evidence-provenance convention used throughout.** Citations marked **[efetch-verified]** were retrieved this session directly from the NCBI E-utilities `efetch` endpoint, with journal, year, pagination and verbatim abstract text confirmed. Citations marked **[snippet-derived]** are PMIDs/PMCIDs that appeared in retrieved web-search result sets this session but whose records I did **not** independently open; treat their bibliographic details as provisional. Ontology IDs marked **[OLS-verified]** were retrieved from the EBI OLS4 API this session. Where I could not retrieve anything, the section says so rather than being filled from memory.

---

## 1. Disease Information

### Overview

VVC is infection and symptomatic inflammation of the vulva and vagina by yeasts of the genus *Candida*. The retrieved MONDO:0006014 definition reads: *"Infection of the vulva and vagina with a fungus of the genus CANDIDA. It is a disease associated with HIV infection."* **[OLS-verified]** (That HIV clause is an artifact of the imported source definition and is clinically misleading — see §2; VVC is overwhelmingly a disease of immunocompetent women.)

The single most important framing statement for a knowledge-base entry comes from Willems et al. 2020, *J Fungi*: *"Unlike other forms of candidiasis, VVC is a disease of immunocompetent and otherwise healthy women,"* (PMID 32106438) **[efetch-verified]**. This distinguishes VVC from oropharyngeal and invasive candidiasis, which are classical opportunistic infections.

Clinically, two entities must be kept separate throughout:
- **Acute / sporadic / uncomplicated VVC** — isolated symptomatic episode, usually *C. albicans*, azole-responsive.
- **Recurrent VVC (RVVC)** — a chronic relapsing syndrome. Donders et al. 2022 describe it as *"a chronic, difficult to treat vaginal infection, caused by Candida species,"* (PMID 36159646) **[efetch-verified]**.

**Definitional caution for the knowledge base:** the recurrence threshold is *not* consistent across the retrieved sources, and epidemiological numbers are not interchangeable between them:
- Yano & Fidel 2011 state *"Recurrent VVC (RVVC), defined as three or more episodes per year, affects a separate 5 to 8% of women…"* (PMID 22215135) **[efetch-verified]**.
- Denning et al. 2018 used a **≥4 episodes/year** definition for their global burden estimate (PMID 30078662) **[efetch-verified]**; their abstract also notes the study base: *"We identified 489 unique articles, of which eight were included, consisting of 17 365 patients from 11 countries."*
- Rosentul et al. 2014 state *"Approximately 5% of women suffer from recurrent vulvovaginal candidiasis (RVVC)."* (PMID 25295030) **[efetch-verified]**.
- An AAFP summary of the 2021 CDC guidelines refers to "more than three episodes per year" as the trigger for maintenance therapy ([aafp.org](https://www.aafp.org/pubs/afp/issues/2022/0500/p514.html)) **[snippet-derived]**.

Each prevalence figure in §9 is therefore tagged with the definition that produced it.

### Key identifiers

All cross-references below were retrieved from the OLS4 MONDO:0006014 record this session **[OLS-verified]**:

| Resource | Identifier |
|---|---|
| Mondo | MONDO:0006014 (label: *vulvovaginal candidiasis*) |
| IRI | http://purl.obolibrary.org/obo/MONDO_0006014 |
| MeSH | D002181 |
| ICD-10-CM | B37.3 |
| ICD-9(-CM) | 112.1 |
| SNOMED CT (SCTID) | 72605008 |
| UMLS CUI | C0700345 |
| NCIT | C2914 |
| DOID | DOID:2272 |
| EFO | EFO:0007543 |
| MedGen | 195979 |
| MalaCards | https://www.malacards.org/card/vulvovaginal_candidiasis |
| **OMIM** | **None — no OMIM entry exists for this MONDO term (no OMIM xref present in the retrieved record)** |
| **Orphanet** | **No Orphanet xref present in the retrieved MONDO record** (expected: VVC is a common, not rare, disease) |
| HPO (phenotype term for the recurrent form) | HP:0012204 *Recurrent vulvovaginal candidiasis* **[OLS-verified]** |

**ICD-11:** not retrieved this session. I did not fetch the WHO ICD-11 browser, so I am not supplying an ICD-11 code.

**MeSH record detail** (retrieved from the NCBI MeSH browser this session):
- Heading: **Candidiasis, Vulvovaginal**; Unique ID **D002181**; **Year introduced: 1981**
- Scope note (verbatim): *"Infection of the VULVA and VAGINA with a fungus of the genus CANDIDA."*
- Tree numbers: C01.150.703.160.190, C12.050.351.500.894.906.820.500, C12.050.351.500.944.902.737.500, C12.100.250.894.906.820.500, C12.100.250.944.902.737.500

### Synonyms and alternative names

From the retrieved MONDO record **[OLS-verified]** — exact synonyms: *candidal vulvovaginitis; candidiasis of vulva and vagina; monilial vulvovaginitis; vaginal candidiasis; vulvovaginal candidiasis*. Related synonyms: *"candidal: [vulvovaginitis NOS] or [cervix]"; "candidal: cervix"*. These match the synonym list supplied in the template.

From the retrieved MeSH D002181 entry terms: *Vulvovaginal Candidiasis; Moniliasis, Vulvovaginal; Vulvovaginal Moniliasis; Vaginitis, Monilial; Monilial Vaginitis; Candidiasis, Genital; Genital Candidiasis; Vaginal Yeast Infections* (and singular/inverted variants); *Genital Vulvovaginal Candidiasis*.

British/European spelling **"vulvovaginal candidosis"** is used in the primary literature — e.g. Sobel's *Lancet* review is titled "Vulvovaginal candidosis" (PMID 17560449) **[snippet-derived]** — and should be added as a synonym for text-mining purposes.

### Information provenance (individual-patient vs aggregated)

Both types contribute, and the knowledge-base entry should tag them separately:
- **Aggregated/disease-level:** MONDO, MeSH, DOID, NCIT, SNOMED, ICD-10; the CDC 2021 STI Treatment Guidelines chapter ([cdc.gov](https://cdc.gov/std/treatment-guidelines/candidiasis.htm)); the systematic review of the evidence underpinning those guidelines (PMID 35416967) **[efetch-verified]**; the global burden systematic review (PMID 30078662) **[efetch-verified]**.
- **Individual-patient-level:** randomized trials (PMID 15329425, 35863457, 34467969, 29697768) **[all efetch-verified]**; the human intravaginal challenge study (PMID 15102806) **[efetch-verified]**; genotype–phenotype case-control series (PMID 25295030) **[efetch-verified]**; a US self-report survey of 1,869 women ([PMC9092842](https://pmc.ncbi.nlm.nih.gov/articles/PMC9092842)) **[snippet-derived]**.
- **EHR-derived cohorts:** not retrieved this session.

---

## 2. Etiology

### Disease causal factors

**Primary cause: infectious.** The causal agents are *Candida* species, chiefly *C. albicans*, with *Candida glabrata* (now also referred to as *Nakaseomyces glabratus* in recent taxonomy; I did not retrieve an NCBI Taxonomy record to confirm the current preferred name) as the dominant non-albicans species.

Species distribution, from retrieved surveillance series **[all snippet-derived]**:
- China, 2006–2013 surveillance: *C. albicans* **80.5%**, *C. glabrata* **18.1%** ([PMC4878160](https://pmc.ncbi.nlm.nih.gov/articles/PMC4878160)).
- RVVC series 2017–2022, 417 strains: *C. albicans* **70.26%**, *C. glabrata* **24.46%** ([Infect Drug Resist](https://www.tandfonline.com/doi/abs/10.2147/IDR.S474304)).
- Ethiopia, 87 isolates: non-*albicans* species **41.4%** ([PMC6003188](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6003188/)).

**Critically, colonization is not disease.** Asymptomatic vaginal *Candida* carriage is common; the transition to symptomatic VVC is host-determined. The decisive human evidence is the live intravaginal challenge study, whose abstract states: *"Thus, the presence of symptomatic infection appears more dependent on host factors than on properties of the organism."* and *"symptoms that define infection appear to be due to an aggressive innate response by PMNs."* (Fidel et al. 2004, PMID 15102806) **[efetch-verified]**. In that study, 3/19 women with no VVC history (15%) versus 6/11 with a history (55%) developed symptomatic infection after challenge **[snippet-derived from the search summary of the same paper; the proportions themselves were not in the efetch-verified abstract text I obtained]**.

**Mechanistic cause (summary; detail in §6):** fungal hypha formation and secretion of the peptide toxin **candidalysin** (encoded within *ECE1*) damage vaginal epithelium, triggering NLRP3-inflammasome-dependent IL-1β release and massive neutrophil influx that is non-protective and itself generates the symptoms.

### Risk factors — environmental / clinical

A 2020 *J Fungi* review names the canonical set: *"Risk factors for VVC are the use of antibiotics, sexual activity, high-estrogen containing oral contraceptives, pregnancy, use of sodium glucose cotransporter 2 (SGLT2) inhibitors, and uncontrolled diabetes mellitus"* — this quotation appeared in retrieved search results attributed to the *J Fungi* 2020 review, which is PMID 32106438 **[quotation snippet-derived; the PMID's bibliographic record is efetch-verified]**.

Individual factors with retrieved support:

| Risk factor | Evidence | Provenance |
|---|---|---|
| **Estrogen exposure** (reproductive age, pregnancy, high-estrogen contraceptives, estrogen replacement) | The strongest and most consistently reproduced factor; underpins the obligate estrogenization step in every animal model (PMID 22215135) | **[efetch-verified]** |
| **Antibiotic use** | A German guideline reports women with prior vaginal *Candida* colonization have a **33% higher risk** of VVC after antibiotics ([Thieme](https://thieme-connect.com/products/ejournals/html/10.1055/a-1345-8793)) | **[snippet-derived]** |
| **Uncontrolled diabetes / glucosuria** | Higher A1C and glucosuria associated with increased risk ([PMC10338276](https://pmc.ncbi.nlm.nih.gov/articles/PMC10338276/)) | **[snippet-derived]** |
| **SGLT2 inhibitors** | Glucosuria-inducing drugs predispose to urogenital *Candida* colonization ([PMC9606786](https://pmc.ncbi.nlm.nih.gov/articles/PMC9606786)); a Japanese real-world study of 114 women starting SGLT2 inhibitors found 17 (14.9%) already *Candida*-colonized at baseline (PMID 30136398); a case series documents **severe VVC in postmenopausal women** on SGLT2 inhibitors (PMID 39221934) | **[snippet-derived]** |
| **Prior VVC history** | Markedly raises susceptibility on challenge (PMID 15102806) | **[efetch-verified]** |
| **Age 25–34** | Peak RVVC prevalence; *"The 25-34 year age group has the highest prevalence (9%)."* (PMID 30078662) | **[efetch-verified]** |
| **Age ≥40 (for relapse)** | Associated with relapse after maintenance therapy in a 120-woman retrospective review | **[snippet-derived]** |
| **HIV infection / immunosuppression / immunodeficiency** | CDC classifies these as defining **complicated** VVC; but CDC also states treatment *"among women with HIV infection should not differ"* ([cdc.gov](https://cdc.gov/std/treatment-guidelines/candidiasis.htm)) | **[snippet-derived]** |

**Occupational and toxicological exposures:** I searched for environmental toxin/occupational contributions and retrieved nothing specific. **Not retrieved / no evidence found this session.** I did not query CTD or EPA databases directly.

### Risk factors — genetic

Detail in §4. Summary of retrieved findings:
- **TLR2 rs5743704 (Pro631His)** — the best-supported single association. Rosentul et al. 2014: *"Genetic variation in TLR2 may significantly enhance susceptibility to RVVC…"* and, importantly for negative results, *"Single nucleotide polymorphisms (SNPs) in TLR1, TLR4, CLEC7A, and CARD9 did not affect the susceptibility to RVVC."* (PMID 25295030) **[efetch-verified]**. The effect size reported in retrieved search summaries was an almost 3-fold increase **[snippet-derived]**.
- **MBL2** codon 54/57 variants, **IL4** −589T/C, **NLRP3**, **IL12** — listed as associated with increased RVVC susceptibility in a 2025 systematic review (DOI 10.3390/jof11050357, [PMC12112908](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12112908/)) **[snippet-derived]**.
- **MBL2 × CLEC7A (Dectin-1) epistasis** — a weak synergistic interaction on recurrent vulvovaginal infection risk (DOI 10.1186/s13578-019-0300-4, [PMC6505208](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6505208/)) **[snippet-derived]**. Note this directly conflicts with the null *CLEC7A* result in PMID 25295030; the conflict should be recorded in the knowledge base rather than resolved.

**No GWAS of VVC/RVVC was retrieved this session.** I did not query the GWAS Catalog or PheGenI directly; all genetic evidence above is candidate-gene case-control.

### Protective factors

- **Environmental/host-ecological:** a vaginal microbiota dominated by *Lactobacillus* is protective. A retrieved mSystems 2021 RNA-seq study suggests *Lactobacillus crispatus* competes with *C. albicans* via amino-acid acquisition **[snippet-derived; no PMID retrieved]**.
- **Therapeutic prophylaxis** (see §13) is the best-evidenced "protective" intervention: weekly fluconazole — *"Weekly treatment with fluconazole was effective in preventing symptomatic vulvovaginal candidiasis."* (PMID 15329425) **[efetch-verified]**.
- **Probiotics:** evidence is weak and conflicting. The Cochrane review concluded there is *"insufficient evidence for the use of probiotics as adjuvants to conventional antifungal medicines or used alone for the treatment of VVC in non-pregnant women"* (PMID 29168557) **[snippet-derived]**; a 2024 meta-analysis reached the opposite conclusion, that *"probiotics have a beneficial effect in the treatment of women with vulvovaginal candidiasis"* (PMID 38784519) **[snippet-derived]**. Record both.
- **Genetic protective variants:** **none retrieved.** No protective allele for VVC was identified in this session's searches. A *reduced-pathogenicity fungal* allele exists — a variant *ECE1* allele linked to reduced pathogenicity in VVC ([PMC8432879](https://pmc.ncbi.nlm.nih.gov/articles/PMC8432879)) **[snippet-derived]** — but this is a **pathogen** genotype, not a host protective variant, and must not be filed as such.

### Gene–environment interactions

The central G×E axis in VVC is **host innate-immune genotype × estrogen status × fungal burden**. Specific retrieved components:

1. **Estrogen × epithelial/immune function.** Estrogen is permissive for infection on three retrieved mechanisms: (a) ERα/FAK signaling in VK2/E6E7 vaginal epithelial cells increases *C. albicans* adhesion (DOI 10.1007/s11046-020-00440-1) **[snippet-derived]**; (b) estrogen-driven epithelial maturation yields glycogen, and all 34 *C. albicans* isolates tested assimilated glycogen (PMID 11592551) **[snippet-derived]**; (c) *"estrogen was found to reduce the ability of vaginal epithelial cells to inhibit the growth of C. albicans"* ([PMC97188](https://pmc.ncbi.nlm.nih.gov/articles/PMC97188/), Fidel/Cutright/Steele 2000, PMID 10639429) **[snippet-derived]**.
2. **Heparan sulfate × neutrophil Mac-1.** In mice susceptible to chronic VVC, *"heparan sulfate present in the vagina served as a competitive ligand for the receptor (Mac-1) necessary for fungal recognition and neutrophil-mediated killing"* ([PMC5350465](https://pmc.ncbi.nlm.nih.gov/articles/PMC5350465)) **[snippet-derived]**. This is the mechanistic explanation for why the recruited neutrophils are *anergic* — a host-environment interaction at the molecular level.
3. **Genotype × antibiotic/estrogen exposure:** biologically expected but **no formal G×E interaction analysis was retrieved**. Flag as a gap.

---

## 3. Phenotypes

### Phenotype table with suggested HPO terms

All HPO IDs below were retrieved from OLS4 this session **[OLS-verified]**. Where no HPO term exists for a feature, that is stated explicitly rather than an ID being invented.

| Phenotype | Type | HPO term | Onset | Severity | Progression | Frequency among affected |
|---|---|---|---|---|---|---|
| Vulvar/vaginal pruritus (itching) | Symptom | **HP:0030161** *Vaginal pruritus* (parent: **HP:0000989** *Pruritus*) | Post-menarchal, peak 25–34 y | Mild→severe | Episodic | The cardinal symptom; an AAFP review states that **a lack of itching makes the diagnosis unlikely** ([aafp.org](https://www.aafp.org/pubs/afp/issues/2011/0401/p807.html)) **[snippet-derived]**. No exact percentage retrieved. |
| Abnormal vaginal discharge (thick, white, curdy, "cottage cheese") | Clinical sign | **HP:0034269** *Abnormal vaginal discharge* | as above | Variable | Episodic | CDC lists "thick curdy discharge" among uncomplicated-VVC signs; StatPearls notes discharge **may be minimal or absent** ([NBK459317](https://www.ncbi.nlm.nih.gov/books/NBK459317/)) **[snippet-derived]**. Not universal. |
| Vulvovaginal burning / soreness | Symptom | **No specific HPO term retrieved.** Nearest retrieved: HP:0000989 *Pruritus* (not equivalent). Flag for HPO term request. | as above | Mild→severe | Episodic | Listed by CDC among typical symptoms **[snippet-derived]** |
| Dyspareunia | Symptom | **HP:0030016** *Dyspareunia* | as above | Variable | Episodic | Listed by CDC among typical symptoms **[snippet-derived]** |
| External dysuria | Symptom | **No HPO term retrieved** (I did not search "dysuria" in HP; do not assume HP:0100518 without verification) | as above | Mild | Episodic | Listed by CDC **[snippet-derived]** |
| Vulvar erythema | Clinical sign | **No HPO term retrieved** for vulvar erythema specifically | as above | Mild→severe | Episodic | Listed in StatPearls pelvic-exam findings **[snippet-derived]** |
| Vulvar edema | Clinical sign | **No HPO term retrieved** | as above | Variable | Episodic | CDC uncomplicated-VVC signs **[snippet-derived]** |
| Vulvar fissures and excoriations | Clinical sign | **No HPO term retrieved** | as above | Moderate→severe | Episodic | CDC and StatPearls **[snippet-derived]** |
| **Recurrent episodes (≥3–4/year)** | Disease-course phenotype | **HP:0012204** *Recurrent vulvovaginal candidiasis* | Reproductive age | By definition chronic | **Relapsing–remitting** | **5–8%** of women (≥3/yr definition, PMID 22215135) **[efetch-verified]**; ~5% (PMID 25295030) **[efetch-verified]** |
| Vaginal pH <5 (normal/acidic) | Laboratory finding | **No HPO term retrieved**; use LOINC/SNOMED. I did not retrieve a LOINC code — **not retrieved.** | — | — | — | "Vaginal pH is typically below 5" ([NBK459317](https://www.ncbi.nlm.nih.gov/books/NBK459317/)) **[snippet-derived]** — the key discriminator from BV/trichomoniasis |
| Budding yeast / pseudohyphae on KOH microscopy | Laboratory finding | **No HPO term retrieved** | — | — | — | Microscopy sensitivity **~50%** vs culture ([cdc.gov vaginal-discharge](https://www.cdc.gov/std/treatment-guidelines/vaginal-discharge.htm)) **[snippet-derived]** |
| Positive yeast culture | Laboratory finding | **No HPO term retrieved** | — | — | — | Reference standard: *"Yeast culture remains the gold standard for diagnoses."* (PMID 35416967) **[efetch-verified]** |
| Vaginal neutrophil infiltration | Laboratory/histologic finding | **No HPO term retrieved**; see CL:0000775 in §7 | — | — | — | Defines symptomatic infection (PMID 15102806) **[efetch-verified]** |
| Elevated vaginal IL-1β, S100A8, LDH | Laboratory finding | **No HPO term retrieved** | — | — | — | Established in the mouse model; low in *C. glabrata* colonization ([PMC4726552](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4726552/)) **[snippet-derived]** |

Two further HPO terms retrieved this session that belong in an immunodeficiency-adjacent context, **not** in ordinary VVC: **HP:5210203** *Unusual fungal vaginal infection* and **HP:5210200** *Unusual vaginal infection* **[OLS-verified]**. These are appropriate when VVC is a manifestation of an underlying inborn error of immunity.

**Important specificity caveat, for diagnostic annotation:** CDC states that **none** of the typical symptoms is specific to VVC ([cdc.gov](https://cdc.gov/std/treatment-guidelines/candidiasis.htm)) **[snippet-derived]**. Per-phenotype frequency percentages are, to my retrieval, **not well documented in the accessible literature**; I could not open the full text of PMID 17560449 (Sobel, *Lancet* 2007), whose abstract is purely scope-level and contains no frequency data **[snippet-derived]**. I am therefore **not** supplying numeric symptom frequencies.

### Age of onset, severity, progression

- **Onset:** post-menarchal, estrogen-dependent. Peak **25–34 years** (9% RVVC prevalence, PMID 30078662) **[efetch-verified]**. Pre-pubertal and post-menopausal VVC is uncommon absent exogenous estrogen or glucosuria — the SGLT2-inhibitor postmenopausal case series (PMID 39221934) is the retrieved exception **[snippet-derived]**.
- **Severity:** variable. CDC operationalizes mild/moderate vs severe, with severe disease one of the criteria for **complicated** VVC; CDC estimates **approximately 10%–20%** of women have complicated VVC **[snippet-derived]**.
- **Progression:** **episodic/relapsing–remitting**, not progressive. Individual episodes are self-limited or treatment-terminated; the disease-level pattern in RVVC is relapse.

### Quality of life impact

Retrieved evidence, all **[snippet-derived]** except where noted:
- **Aballéa et al. 2013, *Health and Quality of Life Outcomes*** ([PMC3815627](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3815627/)): cross-sectional online survey of **620 women with RVVC** in Europe and the USA, using **SF-36, EQ-5D, and a WPAI-based productivity instrument**. **Mental-health domains were the most affected.** Estimated **33 lost work hours per year**, costing **€266–€1,130/year** depending on country. (PMID not retrieved.)
- **WHOQOL-BREF study, 2019, *Arch Gynecol Obstet*** (DOI 10.1007/s00404-019-05228-3): 100 RVVC women vs 101 matched controls; *"perception of quality of life and satisfaction with their health was greatly reduced"* in the RVVC group. (PMID not retrieved.)
- **SF-36 study, Peking University Shenzhen Hospital:** lower physical and mental composite scores vs controls. (PMID not retrieved.)
- **Economic burden:** a *PLoS Pathog* 2023 review reports global losses of approximately **$14 billion** from reduced productivity (PMID 37948448). **Caveat:** that PMID's efetch record **contains no abstract**, so I could not verify this figure against abstract text; it is snippet-derived from the full text/secondary citation and is itself a figure the review attributes to other sources.
- **European expert panel:** RVVC *"compromises women's quality of life"* with high morbidity and medical-care costs, and the panel calls for more QoL and sexual-health research (PMID 36159646) **[efetch-verified bibliographically; this specific sentence is snippet-derived]**.

**Per-phenotype QoL data (itch vs dyspareunia vs discharge, separately) were not retrieved.** QoL evidence is syndrome-level only.

---

## 4. Genetic / Molecular Information

### Causal genes

**None. Not applicable.** VVC is an infectious disease. MONDO:0006014 carries no gene or OMIM cross-reference in the retrieved record **[OLS-verified]**. There is no Mendelian VVC.

The corresponding "genetic" content for this entry is of two distinct kinds, which must be stored in separate slots:

**(a) Host susceptibility polymorphisms (human germline, low penetrance, non-causal).**

| Gene | Variant | Finding | Provenance |
|---|---|---|---|
| **TLR2** | **rs5743704** (Pro631His), non-synonymous missense | Increases RVVC susceptibility; *"Genetic variation in TLR2 may significantly enhance susceptibility to RVVC…"* (PMID 25295030). Retrieved summaries report ~3-fold increase. | **[efetch-verified]** for the conclusion sentence; effect size **[snippet-derived]** |
| **TLR1, TLR4, CLEC7A (Dectin-1), CARD9** | various | **Negative result** in the same study: *"Single nucleotide polymorphisms (SNPs) in TLR1, TLR4, CLEC7A, and CARD9 did not affect the susceptibility to RVVC."* (PMID 25295030) | **[efetch-verified]** |
| **MBL2** | codon 54 and codon 57 variants | Associated with RVVC; associated with increased vaginal IL-4 and reduced nitric oxide and MBL levels (review table) | **[snippet-derived]** |
| **IL4** | **−589T/C** promoter variant | Associated with RVVC; *"increased levels of vaginal IL-4 and reduced levels of nitric oxide and MBL"* | **[snippet-derived]** |
| **NLRP3** | polymorphisms (specific rsIDs **not retrieved**) | Listed among RVVC susceptibility genes in a 2025 systematic review: *"Genetic factors, such as polymorphisms in the MBL2, IL-12, NLRP3, and TLR2 genes, are associated with increased susceptibility to RVVC."* | **[snippet-derived]** |
| **IL12** (IL12A/IL12B not disambiguated in the retrieved source) | polymorphisms | as above | **[snippet-derived]** |
| **MBL2 × CLEC7A** | epistatic interaction | Weak synergistic interaction on recurrent vulvovaginal infection risk (DOI 10.1186/s13578-019-0300-4) — **conflicts with the null CLEC7A finding above** | **[snippet-derived]** |

**Dectin-1 Y238X:** retrieved sources give the position **inconsistently** (Tyr238X in one, Tyr328X in another). I am **not** asserting a position. Store the variant as "*CLEC7A* early-stop variant, position not verified this session."

**HGNC IDs:** **not retrieved.** I did not query HGNC or NCBI Gene this session, so I am supplying gene symbols only, without HGNC or NCBI Gene identifiers.

**(b) Pathogen genetic determinants (the functionally decisive genotype in VVC).**

| Gene (*C. albicans*) | Product | Role | Provenance |
|---|---|---|---|
| ***ECE1*** | Ece1p polyprotein; **candidalysin** is Ece1-III | *"Candidalysin is a key hypha-associated virulence determinant…"* for vaginal immunopathology (PMID 29109176) | **[efetch-verified]** |
| ***ECE1*** variant allele | — | A variant *ECE1* allele is linked to **reduced** pathogenicity during VVC ([PMC8432879](https://pmc.ncbi.nlm.nih.gov/articles/PMC8432879)) | **[snippet-derived]** |
| ***ALS3*** | Als3 adhesin | Adhesin and invasin; the N-terminus is the antigen in the NDV-3A vaccine (PMID 29697768) | **[efetch-verified]** |
| ***SAP5*** | secreted aspartyl proteinase | Highlighted in murine VVC transcriptomics ([PMC4453569](https://pmc.ncbi.nlm.nih.gov/articles/PMC4453569)) | **[snippet-derived]** |

### Variant classification, allele frequency, somatic/germline, ACMG

- **ACMG/AMP classification: not applicable.** The susceptibility SNPs above are common polymorphisms and risk alleles, not pathogenic Mendelian variants; no ClinVar assertions for VVC were retrieved.
- **Allele frequencies:** **not retrieved.** I did not query gnomAD, 1000 Genomes, or dbSNP this session, and will not state frequencies from memory.
- **Somatic vs germline:** all host variants are **germline**; somatic variation is not relevant. COSMIC/TCGA: not applicable.
- **Functional consequences:** inferred rather than demonstrated for most. *TLR2* Pro631His is a missense change in a pattern-recognition receptor and is presumed hypomorphic for *Candida* recognition; **the retrieved abstract does not establish the molecular mechanism**, only the association. *MBL2* codon 54/57 variants are classically associated with reduced circulating MBL, and the retrieved review table reports *reduced vaginal MBL levels*, consistent with **loss of function** **[snippet-derived]**.

### Modifier genes

None formally established. The candidate susceptibility genes above act as susceptibility rather than severity modifiers in the retrieved literature. **No severity-modifier gene was retrieved.**

### Epigenetic information

**Not retrieved.** No DNA-methylation, histone-modification, or chromatin study of VVC was found in this session's searches. I did not query ENCODE, Roadmap Epigenomics, MethBase or DiseaseMeth. Treat this as a genuine evidence gap, not an omission.

### Chromosomal abnormalities

**Not applicable.** No aneuploidy, translocation, or structural variant is implicated in VVC. (Aneuploidy and loss of heterozygosity are well-described in *Candida* genomes as azole-resistance mechanisms, but I did not retrieve a VVC-specific study of this and so am not asserting it.)

---

## 5. Environmental Information

### Infectious agents (the central etiologic category)

| Organism | Role | NCBI Taxon ID |
|---|---|---|
| ***Candida albicans*** | Dominant cause; the only species shown to drive robust immunopathology at the vaginal mucosa | **Not retrieved** — I did not query NCBI Taxonomy this session |
| ***Candida glabrata*** / *Nakaseomyces glabratus* | Principal non-*albicans* species, 18–24% of isolates; **low-inflammation** phenotype | **Not retrieved** |
| ***Candida krusei***, ***C. parapsilosis***, ***C. tropicalis*** | Minor non-*albicans* causes; *C. krusei* noted for high intrinsic fluconazole resistance | **Not retrieved** |

I am deliberately not supplying NCBI Taxon IDs from memory, per the retrieval rule. They should be filled by a direct NCBI Taxonomy query.

**Species-dependent pathogenicity is a key mechanistic branch.** A retrieved study reports that non-*albicans Candida* (NAC) species *"fail to elicit robust inflammation or mucosal damage at the vaginal mucosa,"* whereas *C. albicans* is the species that *"induce robust immunopathology (neutrophils and interleukin 1β [IL-1β]) and elicit mucosal damage"* **[snippet-derived]**. A dual RNA-seq time-course of four *Candida* species on vaginal epithelial cells found that *"these species exhibit distinct pathogenicity patterns, which are defined by highly species-specific transcriptional profiles"* (DOI 10.1038/s41564-021-00875-2, *Nature Microbiology*) **[snippet-derived; PMID not retrieved]**.

### Lifestyle factors

- **Sexual activity** — listed as a risk factor **[snippet-derived]**. However, CDC states uncomplicated VVC *"is not usually acquired through sexual intercourse, and data do not support treatment of sex partners"* **[snippet-derived]**. VVC is therefore **not** a sexually transmitted infection, despite being addressed in the CDC STI guidelines.
- **High-estrogen oral contraceptives** — listed risk factor **[snippet-derived]**.
- **Diet/exercise/alcohol/smoking:** **no VVC-specific evidence retrieved.** I did not query NHANES.

### Environmental toxins, radiation, pollution, occupational exposure

**Not retrieved / likely not applicable.** No toxicological contribution to VVC was found. The environmentally mediated risks are pharmacological (antibiotics, SGLT2 inhibitors, exogenous estrogens) and metabolic (glucosuria).

### Chemical entities (CHEBI)

**CHEBI:46081** *fluconazole* **[OLS-verified]**. Other relevant chemicals (clotrimazole, miconazole, boric acid, itraconazole, oteseconazole, ibrexafungerp, estradiol, glycogen, heparan sulfate) — **CHEBI IDs not retrieved this session.** Only fluconazole's ID was verified.

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain

Each step names what it causes next, and is tagged **[human]**, **[mouse]**, **[in vitro]**, or **[inferred]**.

1. **Estrogen rises** (reproductive age, pregnancy, exogenous estrogen) → **increases vaginal epithelial glycogen and alters epithelial phenotype**, which *leads to* a permissive niche for *Candida*. **[human + in vitro]** — all 34 *C. albicans* isolates tested assimilated glycogen (PMID 11592551) **[snippet-derived]**; estrogenization is an obligate prerequisite in every experimental model (PMID 22215135) **[efetch-verified]**.
2. **Estrogen also acts on vaginal epithelial cells via ERα and FAK signaling**, which *results in* **increased *C. albicans* adhesion per epithelial cell**, and independently *reduces* the epithelium's intrinsic anti-*Candida* growth-inhibitory activity. **[in vitro]** (DOI 10.1007/s11046-020-00440-1; [PMC97188](https://pmc.ncbi.nlm.nih.gov/articles/PMC97188/)) **[snippet-derived]**
3. **Loss of *Lactobacillus* dominance** (e.g. after antibiotics) → **removes microbial competition**, which *permits* *Candida* outgrowth from asymptomatic colonization to high burden. **[inferred from association + in vitro]** — antibiotic exposure raises VVC risk ~33% in colonized women **[snippet-derived]**; *L. crispatus* may compete via amino-acid acquisition **[snippet-derived]**. The causal step is **associative, not demonstrated**.
4. **High fungal burden plus the permissive niche** → **triggers the yeast-to-hypha morphological switch**. **[inferred for the in vivo vaginal trigger; demonstrated in vitro]** — the retrieved evidence establishes that hyphae are required for immunopathology, but I did **not** retrieve a study demonstrating what triggers the switch specifically in the vagina. Flag as a gap.
5. **Hyphae secrete the Ece1p-derived peptide toxin candidalysin** → **damages the vaginal epithelium and drives epithelial signaling**. **[mouse + in vitro]** — *"Thus, we aimed to identify the immunopathologic role of Candidalysin and downstream signaling events at the vaginal mucosa."* and *"Our findings demonstrate that Candidalysin is a key hypha-associated virulence determinant…"* (PMID 29109176) **[efetch-verified]**. The decisive genetic control: *"Mice intravaginally challenged with C. albicans strains deficient in Candidalysin exhibited no differences in colonization"* (PMID 29109176) **[efetch-verified]** — i.e. **candidalysin is dispensable for colonization but required for pathology**, which is the single cleanest demonstration that VVC is immunopathology rather than invasion.
6. **Epithelial damage releases IL-1α and activates the NLRP3 inflammasome** → **caspase-1 cleaves pro-IL-1β to mature IL-1β**. **[human + mouse]** — NLRP3 and caspase-1 gene overexpression sharply differentiated women with VVC from asymptomatically colonized and non-colonized women ([PMC5736597](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5736597/), *Sci Rep* 2017) **[snippet-derived; PMID not retrieved]**; the damage → IL-1α → NLRP3 → neutrophil sequence is laid out in a 2025 *J Infect Dis* paper ([PMC12455308](https://pmc.ncbi.nlm.nih.gov/articles/PMC12455308)) **[snippet-derived]**.
7. **IL-1β and epithelial alarmins (S100A8/S100A9) recruit polymorphonuclear neutrophils into the vaginal lumen** → **massive neutrophil infiltration**. **[human + mouse]** — candidalysin-deficient strains showed *"significant decreases in neutrophil recruitment, damage, and proinflammatory cytokine expression"* **[snippet-derived from the search summary of PMID 29109176]**; in the human challenge, symptomatic infection correlated with PMN infiltration (PMID 15102806) **[efetch-verified]**.
8. **The recruited neutrophils are functionally anergic and fail to kill the fungus**, because **vaginal heparan sulfate competitively occupies Mac-1 (CD11b/CD18)**, the receptor required for fungal recognition and neutrophil-mediated killing → **infection persists despite intense inflammation**. **[mouse]** ([PMC5350465](https://pmc.ncbi.nlm.nih.gov/articles/PMC5350465)) **[snippet-derived]**. This is the pivotal explanatory step and the reason the response is pathological rather than protective. Human confirmation was **not retrieved**.
9. **Sustained non-protective neutrophilic inflammation** → **produces the clinical phenotype**: pruritus, burning, erythema, edema, fissures, dyspareunia. **[human]** — *"symptoms that define infection appear to be due to an aggressive innate response by PMNs."* (PMID 15102806) **[efetch-verified]**.

**Branch A — asymptomatic colonization (the protective, non-inflammatory outcome).** At step 4–5, if hypha formation and candidalysin output remain low, the host tolerates the fungus **without inflammation**. **[human]** — in the challenge study, *"Protection against infection is noninflammatory"* **[snippet-derived from the same paper's search summary]**, and the efetch-verified abstract establishes host-dependence: *"Thus, the presence of symptomatic infection appears more dependent on host factors than on properties of the organism."* (PMID 15102806) **[efetch-verified]**.

**Branch B — recurrent VVC.** Host susceptibility genotype (e.g. *TLR2* rs5743704) and/or persistently low-level colonization *lead to* repeated traversal of steps 4–9 after each successful treatment. **[human, associative]** (PMID 25295030) **[efetch-verified]**. **The mechanism of recurrence itself — relapse from a persistent reservoir versus reinfection versus a fixed hyper-inflammatory host set-point — was not resolved by anything I retrieved.** The clinical correlate is that maintenance therapy suppresses but rarely cures: 80.9% relapse after stopping weekly fluconazole **[snippet-derived]**.

**Branch C — non-*albicans* VVC (*C. glabrata*).** *C. glabrata* **does not form true hyphae and lacks *ECE1*/candidalysin**, so step 5 cannot occur; the chain therefore diverges toward **colonization with little inflammation**. **[mouse]** — the murine model abstract concluded that *"experimental vaginal colonization of C. glabrata is not associated with an inflammatory immunopathogenic response or biofilm formation"*; neutrophil infiltration, IL-1β, S100A8 and LDH were comparable to uninoculated mice, and *"co-infection with C. albicans did not induce synergistic immunopathogenic effects"* ([PMC4726552](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4726552/), *PLoS ONE* 2016; DOI 10.1371/journal.pone.0147969) **[snippet-derived; PMID not retrieved]**. Note that stable colonization in that model required **estrogenized, streptozotocin-induced type 1 diabetic mice** — i.e. *C. glabrata* VVC is strongly diabetes-linked. The clinical significance of *C. glabrata* is therefore primarily **azole resistance**, not virulence.

### Checklist coverage within those steps

**Molecular pathways.** NLRP3 inflammasome → caspase-1 → IL-1β maturation (step 6); IL-1 receptor signaling → chemokine induction (step 7); Mac-1/integrin signaling in neutrophils (step 8); ERα nuclear-receptor and FAK signaling in epithelium (step 2); candidalysin-triggered epithelial signaling, which in oral/vaginal epithelium is described in the literature as involving MAPK/c-Fos–type responses — **I did not retrieve a VVC-specific demonstration of the MAPK/c-Fos arm and am not asserting it.** Retrieved epithelial-response pathways from infection transcriptomics: **integrin signaling, ferroptosis, and type I interferon** pathways differed between pathogenic and commensal isolates (PMID 36856418, *mBio* 2023, DOI 10.1128/mbio.00107-23) **[snippet-derived]**. **No KEGG/Reactome/WikiPathways identifiers were retrieved** — I did not query those resources.

**Cellular processes (suggested GO biological-process terms — labels only; GO IDs were NOT retrieved this session and must be looked up before loading):** neutrophil chemotaxis; neutrophil migration; inflammatory response; defense response to fungus; NLRP3 inflammasome complex assembly; interleukin-1 beta production; pyroptosis; epithelial cell–fungus interaction/adhesion; response to estradiol; ferroptosis; type I interferon signaling pathway. I verified HPO/UBERON/CL/CHEBI IDs via OLS4 but **did not run GO queries**, so I am supplying no GO accessions.

**Protein dysfunction.** Not host protein misfolding. The relevant protein events are: (i) **candidalysin**, a cytolytic amphipathic peptide that permeabilizes epithelial membranes — gain of a toxic function by the pathogen; (ii) **Mac-1 (CD11b/CD18) functional blockade** by heparan sulfate — a *ligand-competition* loss of receptor function on neutrophils **[mouse]**; (iii) presumed hypomorphic **TLR2** Pro631His **[inferred]**; (iv) presumed reduced **MBL2** product levels **[snippet-derived]**. **No PDB, AlphaFold, UniProt or InterPro identifiers were retrieved** — I did not query those resources.

**Metabolic changes.** **Glycogen** as an estrogen-dependent fungal carbon source (PMID 11592551) **[snippet-derived]**; **glucosuria** in diabetes and under SGLT2 inhibition as a glucose source favoring colonization **[snippet-derived]**; **LDH** release as a tissue-damage readout **[snippet-derived]**; amino-acid competition between *L. crispatus* and *C. albicans* **[snippet-derived]**. **No HMDB/BioCyc/BRENDA identifiers retrieved.**

**Immune system involvement.** This is the core of the disease, and the direction is counterintuitive: VVC is a **disease of excessive, misdirected innate immunity in immunocompetent hosts** (PMID 32106438: *"a disease of immunocompetent and otherwise healthy women"* **[efetch-verified]**), not immunodeficiency. Neutrophils are the pathogenic effector (PMID 15102806) **[efetch-verified]**. Adaptive immunity's role is not well defined in what I retrieved; the NDV-3A vaccine result (anti-Als3p antibody titers as a candidate surrogate of efficacy, [PMC6013566](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6013566/) **[snippet-derived]**) is the main retrieved evidence that an adaptive response can be protective. **Autoimmunity: not applicable.**

**Tissue damage mechanisms.** Direct toxin-mediated epithelial cytolysis by candidalysin → epithelial cell detachment (PMID 36856418 reported detachment with pathogenic strains) **[snippet-derived]**; neutrophil-mediated collateral injury with fissuring and excoriation **[inferred from clinical signs]**; **ferroptosis** appears in the retrieved epithelial transcriptome response **[snippet-derived]**; oxidative stress is biologically plausible but **I retrieved no direct VVC evidence** — do not record it. Fibrosis, ischemia and necrosis: **not applicable.**

**Biochemical abnormalities.** No enzyme deficiency, receptor mutation, or ion-channel defect. The nearest equivalents are the receptor-level events in step 8 (Mac-1 ligand competition) and the inflammasome activation of caspase-1.

**Epigenetic changes.** **Not retrieved.** No VVC epigenomic data found.

**Molecular profiling.**
- *Transcriptomics (human tissue):* bulk RNA-seq of vaginal biopsies from Swedish women with RVVC, comparing active episodes with inter-episode states, found **neutrophil-driven transcriptional signatures correlating with clinical severity** ([PMC11706224](https://pmc.ncbi.nlm.nih.gov/articles/PMC11706224)) **[snippet-derived; PMID not retrieved]**. This is the most directly relevant human molecular dataset retrieved, and it independently corroborates step 7–9.
- *Transcriptomics (in vitro):* PMID 36856418 (epithelial response to pathogenic vs commensal isolates) **[snippet-derived]**; the four-species dual RNA-seq time course, DOI 10.1038/s41564-021-00875-2 **[snippet-derived]**.
- *Transcriptomics (mouse):* host and fungal transcriptomes of mouse vaginal tissue, with inflammasome-related genes and *SAP5* highlighted ([PMC4453569](https://pmc.ncbi.nlm.nih.gov/articles/PMC4453569)) **[snippet-derived]**.
- *Proteomics, metabolomics, lipidomics, genomic structural features:* **not retrieved.** No VVC study in these modalities surfaced. I did not query PRIDE, MetaboLights, Metabolomics Workbench or LIPID MAPS.

**Advanced technologies.**
- *Single-cell analysis:* **not retrieved** — no VVC single-cell study found.
- *Spatial transcriptomics:* **not retrieved.**
- *Multi-omics integration:* **not retrieved.**
- *Functional genomics screens (CRISPR/RNAi):* **not retrieved** for VVC. (*Candida* mutant-library work exists in the broader field, but nothing VVC-specific surfaced this session.)

---

## 7. Anatomical Structures Affected

### Organ level

| Level | Structure | Identifier | Notes |
|---|---|---|---|
| Primary | **Vagina** | **UBERON:0000996** **[OLS-verified]** | Principal site |
| Primary | **Vulva** | **UBERON:0000997** *mammalian vulva* **[OLS-verified]** | Note: the retrieved UBERON label is "mammalian vulva" |
| Primary | **Mucosa of vagina** | **UBERON:0004983** **[OLS-verified]** | The infected and inflamed compartment |
| Primary | **Vestibule of vagina** | **UBERON:0008330** **[OLS-verified]** | Common site of erythema/fissuring |
| Primary | **Vagina orifice** | **UBERON:0012317** **[OLS-verified]** | Introital involvement |
| Regional | **Lower part of vagina** / **upper part of vagina** | **UBERON:0015243** / **UBERON:0003974** **[OLS-verified]** | For regional annotation if needed |
| Secondary | Cervix | **Not retrieved** — I did not query UBERON for cervix. The MONDO related synonyms "candidal: cervix" and "candidal: [vulvovaginitis NOS] or [cervix]" **[OLS-verified]** indicate cervical involvement is within the term's scope. |
| Secondary | Perineal/perianal skin, inguinal folds | **Not retrieved** | Contiguous cutaneous spread (intertriginous candidiasis) is clinically recognized; I retrieved no VVC-specific source, so treat as unsupported here. |
| Body system | **Female reproductive / genitourinary system** | — | External dysuria reflects urethral meatal irritation, not urinary tract infection |

**Secondary organ involvement is minimal.** VVC is a superficial mucosal disease and does **not** disseminate in immunocompetent hosts. No systemic organ involvement was retrieved. (Vertical transmission to the neonate causing oral thrush is clinically recognized, but **I retrieved no source for it this session** and so do not assert it.)

### Tissue and cell level

| Structure | Identifier | Role |
|---|---|---|
| **Epithelium of vagina** | **UBERON:0001344** **[OLS-verified]** | Primary infected tissue; site of candidalysin damage and of the IL-1α/NLRP3 response |
| **Vagina squamous epithelium** | **UBERON:0006923** **[OLS-verified]** | Specific epithelial type |
| **Non-keratinized stratified squamous epithelium** | **UBERON:0010304** **[OLS-verified]** | Generic tissue class of the vaginal lining |
| **Vagina smooth muscle** | **UBERON:0004223** **[OLS-verified]** | Retrieved but **not implicated** in VVC; listed only for completeness |
| **Neutrophil** | **CL:0000775** **[OLS-verified]** | **The pathogenic effector cell.** PMID 15102806 **[efetch-verified]** |
| **Mature neutrophil** | **CL:0000096** **[OLS-verified]** | More specific alternative |
| Vaginal epithelial cell | **CL ID not retrieved** — I did not run a CL query for epithelial cells. Do not guess. | The infected and signaling cell type |
| Resident macrophages, dendritic cells, NK cells, Th17 cells | **Not retrieved** | No VVC-specific evidence of their involvement surfaced this session; flag as unresolved |

### Subcellular level

**GO Cellular Component IDs were not retrieved this session.** Labels only, with the compartments implicated by the mechanism in §6:
- **NLRP3 inflammasome complex** — cytosolic; assembly site for caspase-1 activation (step 6).
- **Plasma membrane** of vaginal epithelial cells — the target of candidalysin permeabilization (step 5).
- **Cell surface / external side of plasma membrane** of neutrophils — location of Mac-1 (CD11b/CD18), the receptor competitively blocked by heparan sulfate (step 8).
- **Extracellular space / extracellular matrix** — location of secreted candidalysin, Saps, heparan sulfate, IL-1β, S100A8/A9.
- **Nucleus** — ERα transcriptional activity in epithelium (step 2).

No GO CC accession is supplied, because I did not query GO.

### Localization and lateralization

- **Anatomical sites:** as tabulated above (UBERON:0000996, UBERON:0000997, UBERON:0004983, UBERON:0008330, UBERON:0012317).
- **Lateralization:** **not applicable / bilateral by anatomy.** The vagina is a midline unpaired structure; vulvar involvement is typically **bilateral and symmetric**. No HPO laterality modifier was retrieved and none is appropriate.

---

## 8. Temporal Development

### Onset

- **Typical age:** post-menarchal **adult**, concentrated in the reproductive years, peaking at **25–34 years** (9% RVVC prevalence; PMID 30078662) **[efetch-verified]**. Not congenital, not pediatric, not typically geriatric.
- **Hormonal dependence:** onset requires an estrogenized vaginal environment. This is the single most robust temporal constraint, demonstrated by the obligatory estrogen step in every experimental model (PMID 22215135) **[efetch-verified]**.
- **Post-menopausal onset** signals a specific cause — exogenous estrogen, uncontrolled diabetes, or SGLT2-inhibitor-induced glucosuria. The retrieved case series of **severe VVC in postmenopausal women on SGLT2 inhibitors** (PMID 39221934) is the documented instance **[snippet-derived]**.
- **Onset pattern:** **acute**, over hours to a few days for an individual episode. RVVC as a syndrome has a **chronic relapsing** course. The "insidious" descriptor does not apply.

### Progression

- **Disease stages:** no formal staging system exists. The operative classification is CDC's **uncomplicated vs complicated**, where complicated = recurrent, severe, non-*albicans* species, or host factors (diabetes, HIV, immunodeficiency, immunosuppressive therapy); CDC estimates **~10%–20%** of women have complicated VVC **[snippet-derived]**. **No AJCC/WHO staging applies.**
- **Progression rate:** symptoms develop rapidly within an episode; the episode does not progress to deeper or systemic disease in immunocompetent hosts.
- **Course pattern:** **episodic** for sporadic VVC; **relapsing–remitting** for RVVC (HP:0012204).
- **Duration:** individual episodes are **self-limited or treatment-terminated** (days). RVVC is **chronic**, and the retrieved outcome data indicate it is often **lifelong-recurring within the reproductive years**: in a retrospective review of 120 women, after the initial course *"23 (19.2%), 21 (17.5%), and 76 (63.3%) were resolved, sporadic and ongoing, respectively"* **[snippet-derived]** — i.e. nearly two-thirds had ongoing disease. **Not retrieved:** whether RVVC remits reliably at menopause, which is the natural prediction from the estrogen dependence. Flag as a gap.

### Patterns

- **Remission — treatment-induced:** strongly documented. Weekly fluconazole maintenance: disease-free at 6, 9 and 12 months in **90.8%, 73.2%, 42.9%** (fluconazole) vs **35.9%, 27.8%, 21.9%** (placebo), p<0.001; median time to clinical recurrence **10.2 vs 4.0 months** (PMID 15329425) **[efetch-verified bibliographically; these percentages are snippet-derived from the retrieved search summary of that paper, not from the abstract text I verified]**. The efetch-verified conclusion sentence is: *"Weekly treatment with fluconazole was effective in preventing symptomatic vulvovaginal candidiasis."*
- **Remission — spontaneous:** occurs (sporadic episodes resolve), but is poorly quantified in retrieved sources.
- **Relapse after withdrawal is the rule, not the exception.** In a long-term fluconazole cohort, **93.6% of 51 respondents reported benefit during maintenance** but **80.9% described relapse after discontinuing weekly therapy**, which the source summarizes as *"highly effective in preventing VVC symptoms but was rarely curative"* **[snippet-derived]**. A degressive-regimen trial: **101 women (90%) disease-free after 6 months**, falling to **80 women (77%) at 1 year** **[snippet-derived]**.
- **Critical periods / intervention windows:** (i) the **maintenance window** — suppression works only while drug is on board, except with oteseconazole (see §12); (ii) **pregnancy**, where oral azoles must be avoided (see §12); (iii) **initiation of an SGLT2 inhibitor or an antibiotic course**, as a predictable precipitant window.

---

## 9. Inheritance and Population

### Epidemiology

**Every figure below is tagged with the definition and denominator that produced it. They are not interchangeable.**

| Metric | Value | Definition / population | Provenance |
|---|---|---|---|
| **RVVC annual prevalence, global** | **3,871 per 100,000 women** (≈3.87%) | ≥4 episodes/year; modeled from 8 included studies, 17,365 patients, 11 countries | PMID 30078662 **[efetch-verified]** for the study base; the rate itself **[snippet-derived]** |
| **RVVC annual cases, global** | *"about 138 million women annually (range 103-172 million),"* | ≥4 episodes/year | PMID 30078662 **[efetch-verified, verbatim]** |
| **RVVC lifetime affected, global** | ≈**372 million** women | ≥4 episodes/year | PMID 30078662 **[snippet-derived]** |
| **RVVC projected annual cases, 2030** | ≈**158 million** | ≥4 episodes/year | PMID 30078662 **[snippet-derived]** |
| **Peak age-specific RVVC prevalence** | ***"The 25-34 year age group has the highest prevalence (9%)."*** | ≥4 episodes/year | PMID 30078662 **[efetch-verified, verbatim]** |
| **RVVC prevalence** | *"5 to 8% of women"* | **≥3** episodes/year — a *different* threshold | PMID 22215135 **[efetch-verified, verbatim]** |
| **RVVC prevalence** | *"Approximately 5% of women suffer from recurrent vulvovaginal candidiasis (RVVC)."* | threshold not specified in abstract | PMID 25295030 **[efetch-verified, verbatim]** |
| **Any VVC, past 12 months (US, 2020)** | **5.2%** of 1,869 women | self-reported, survey | [PMC9092842](https://pmc.ncbi.nlm.nih.gov/articles/PMC9092842) **[snippet-derived]** |
| **Lifetime provider-diagnosed VVC (US, 2020)** | **53%** | self-reported provider diagnosis | same **[snippet-derived]** |
| **Lifetime ≥1 episode (2019 survey)** | **77.5%** of 284 women | self-reported, small sample | [PMC6441174](https://pmc.ncbi.nlm.nih.gov/articles/6441174) **[snippet-derived]** |
| **Complicated VVC** | **~10%–20%** of women | CDC classification | [cdc.gov](https://cdc.gov/std/treatment-guidelines/candidiasis.htm) **[snippet-derived]** |

**Two explicit warnings for the knowledge base:**

1. **The canonical "75% lifetime incidence" figure is poorly supported and should not be recorded as a population lifetime incidence.** A 2014 critique traced the claim to sources that do not actually estimate lifetime incidence and that relied on self-reported diagnoses ([PMC3975582](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3975582/)) **[snippet-derived]**; the 2022 US survey states directly that the 75% lifetime and 5–10% recurrence statistics are *not well supported by epidemiologic evidence* ([PMC9092842](https://pmc.ncbi.nlm.nih.gov/articles/PMC9092842)) **[snippet-derived]**.
2. **Do not convert pooled meta-analytic proportions into population rates.** A 2026 meta-analysis (PMID 41513184 **[snippet-derived]**) reports a pooled VVC figure of **~32.59%** with very high heterogeneity; this is a proportion within studied (often clinic-attending, symptomatic) samples, not a population prevalence.

**Incidence (new cases per 100,000 per year):** **not retrieved** in that form. Retrieved incidence-like data are self-reported 12-month period prevalence (5.2%), not incidence. Likewise, **no GBD, SEER, or national-registry figures for VVC were retrieved** — I did not query GBD or CDC WONDER.

### Inheritance (for the genetic-etiology subsection)

| Field | Value |
|---|---|
| Inheritance pattern | **Not applicable — infectious disease.** The host susceptibility component is **multifactorial/polygenic** with small effect sizes (PMID 25295030 **[efetch-verified]**). |
| Penetrance | **Not applicable** |
| Expressivity | **Not applicable** |
| Genetic anticipation | **Not applicable** — no repeat-expansion mechanism |
| Germline mosaicism | **Not applicable** |
| Founder effects | **Not retrieved / not applicable** — no population-specific susceptibility variant identified |
| Consanguinity | **Not applicable** |
| Carrier frequency | **Not applicable** (the term has no meaning for a non-Mendelian susceptibility trait) |

### Population demographics

- **Sex ratio:** effectively **female-only (0:1 male:female)** by anatomical definition. Male genital candidiasis (candidal balanitis) is a distinct entity outside MONDO:0006014.
- **Age distribution:** concentrated in reproductive years, peaking **25–34** (PMID 30078662) **[efetch-verified]**.
- **Geographic distribution:** the global burden review drew on **11 countries** (PMID 30078662) **[efetch-verified]**, which is itself the principal limitation — coverage is sparse and Africa, South Asia and Latin America are underrepresented in the retrieved evidence base. **Species distribution does vary geographically** (e.g. *C. glabrata* 18.1% in Chinese surveillance vs non-*albicans* 41.4% in an Ethiopian series) **[both snippet-derived]**, as does **fluconazole resistance** (see §12).
- **Ethnic/demographic differences in susceptibility:** **not retrieved.** Reported differences in self-reported VVC by race/ethnicity exist in the US literature but nothing surfaced in this session's searches, so nothing is asserted.
- **Geographic distribution of specific variants:** **not retrieved.**

---

## 10. Diagnostics

### Clinical tests

| Test | Performance / finding | Provenance |
|---|---|---|
| **Yeast culture (reference standard)** | ***"Yeast culture remains the gold standard for diagnoses."*** (PMID 35416967). CDC adds that culture *"can identify a broad group of pathogenic yeasts"* and remains the reference standard. Essential for **speciation** and susceptibility testing in complicated/recurrent disease. | **[efetch-verified]** for the quote |
| **Saline/KOH wet-mount microscopy** (budding yeast, pseudohyphae, hyphae) | **Sensitivity ~50%** vs culture; a negative wet mount does **not** exclude VVC ([cdc.gov vaginal-discharge](https://www.cdc.gov/std/treatment-guidelines/vaginal-discharge.htm)). An older CDC-hosted guideline calls microscopy *"relatively specific but insensitive"* for VVC. | **[snippet-derived]** |
| **Vaginal pH** | **Conflicting evidence, and this matters.** One guideline review states pH *"is not useful in the diagnosis of VVC"*; a 2024 MDPI systematic review argues pH *"can vary from low to very high in the presence of Candida"*; AAFP gives a typical VVC range of **4.0–4.5**, and StatPearls says pH is *"typically below 5."* Its real value is **exclusionary**: *"A normal pH (less than 4.5) effectively rules out bacterial vaginosis."* | **[all snippet-derived]** |
| **Combined clinical testing** (pH + microscopy + whiff test) vs DNA probe | **Sensitivity 84%, specificity 85%** for VVC ([aafp.org](https://www.aafp.org/pubs/afp/issues/2011/0401/p807.html)) | **[snippet-derived]** |
| **PCR / NAAT molecular panels** | A 2024 systematic review of 23 studies found PCR/NAAT assays *"demonstrated high sensitivity and specificity (>86%) for VVC diagnosis, outperforming conventional diagnostic methods,"* while *"DNA probes, while simpler, exhibited lower sensitivity."* ([MDPI Diagnostics 14(20):2313](https://www.mdpi.com/2075-4418/14/20/2313)) | **[snippet-derived]** |
| **Gram stain, chromogenic media, MALDI-TOF MS** | Covered as identification methods in a 2024 *Mycopathologia* review (PMID 39514006) | **[snippet-derived]** |
| **Antifungal susceptibility testing** | Indicated for recurrent, refractory, or non-*albicans* disease — justified by the resistance data in §12 | **[inferred from retrieved resistance data]** |

**Aptima-specific accuracy data: not retrieved.** Only a ClinicalTrials.gov registration comparing NAAT with standard methods for vaginitis (**NCT02203942**, no posted results) surfaced **[snippet-derived]**.

**Biomarkers (FDA/BEST):** **none retrieved.** Candidate research biomarkers from §6 — vaginal **IL-1β**, **S100A8/A9**, **LDH**, and NLRP3/caspase-1 transcript levels — are **not validated or cleared diagnostics**, and the strongest data for them are murine ([PMC4726552](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4726552/)) **[snippet-derived]**.

**Imaging (X-ray, CT, MRI, PET, ultrasound):** **not applicable.** No role in VVC. No RadLex terms apply.

**Functional tests, electrophysiology (EEG/EMG/ECG/NCS):** **not applicable.**

**Biopsy / histopathology:** not part of routine care. Biopsy is used in **research** (the RVVC vaginal-biopsy RNA-seq study, [PMC11706224](https://pmc.ncbi.nlm.nih.gov/articles/PMC11706224) **[snippet-derived]**) and clinically only to exclude alternative vulvar pathology. Expected findings — fungal elements in the superficial epithelium with a neutrophilic infiltrate — are **inferred from the mechanism**, not from a retrieved histopathology source. **No SNOMED/CAP identifiers retrieved beyond SCTID:72605008 for the disease itself.**

**LOINC codes:** **not retrieved.** I did not query LOINC; no LOINC identifier is supplied for pH, KOH prep, or yeast culture.

### Genetic testing

**Not applicable, and this should be recorded explicitly as a negative.** There is no indication for WGS, WES, gene panels, single-gene testing, chromosomal microarray, karyotyping, FISH, mitochondrial DNA testing, or repeat-expansion testing in VVC or RVVC. No GTR test, ClinGen curation, or GeneReviews chapter for VVC was retrieved. The susceptibility SNPs in §4 are **research findings with no clinical testing utility**.

The one legitimate exception: when candidiasis is **chronic, mucocutaneous, multi-site, or childhood-onset**, immunogenetic testing for inborn errors of immunity (*CARD9*, *STAT1* GOF, *IL17RA*/*IL17F*, AIRE/APECED) is appropriate — but that is a **different diagnosis**, not VVC. I did not retrieve sources for those entities this session and name them only as differentials.

**Pathogen genotyping/sequencing** (species ID, *ERG11*/efflux resistance determinants) is the genuinely useful "genetic" test in refractory disease; **I retrieved no VVC-specific clinical guideline recommending resistance genotyping**, so this is flagged as inferred.

### Omics-based diagnostics

**None in clinical use.** RNA-seq, proteomics, metabolomics, epigenomics and liquid biopsy are **research-only** for VVC (see §6). **Liquid biopsy: not applicable.**

### Clinical criteria

Diagnosis is **clinical plus microbiological**: compatible symptoms/signs **plus** demonstration of yeast (microscopy or culture) **plus** exclusion of alternatives. The governing standard retrieved is the **CDC Sexually Transmitted Infections Treatment Guidelines, 2021** ([cdc.gov candidiasis chapter](https://cdc.gov/std/treatment-guidelines/candidiasis.htm); [MMWR RR-70-04](https://www.cdc.gov/mmwr/volumes/70/rr/rr7004a1.htm)), with its evidence base systematically reviewed in PMID 35416967, which screened *"816 manuscripts … 70 selected for review, and ultimately 45 were included in the qualitative synthesis"* **[the PMID record is efetch-verified; this screening sentence is snippet-derived]**. European expert guidance: PMID 36159646 **[efetch-verified]**. **No DSM criteria apply.** **ICD-11 criteria: not retrieved.**

Because symptoms are non-specific (CDC), **empiric self-diagnosis is unreliable** — a point reinforced by the 53% lifetime self-reported-diagnosis figure in §9.

### Differential diagnosis

| Condition | Distinguishing features | Provenance |
|---|---|---|
| **VVC** | pH **<4.5–5**; thick white "cottage cheese" discharge; **pruritus prominent**; vulvar erythema/edema; yeast on KOH; lactobacilli predominate on smear | **[snippet-derived]** |
| **Bacterial vaginosis** | pH **>4.5**; thin gray/milky discharge, fishy odor; **pruritus and pain uncommon**; **Amsel criteria** (pH >4.5, positive whiff test, homogeneous discharge, clue cells — 3 of 4 required) | **[snippet-derived]** |
| **Trichomoniasis** | Motile flagellated protozoa and increased PMNs on saline wet mount; described as *"the most common cause of inflammatory vaginitis"* | **[snippet-derived]** |
| **Desquamative inflammatory vaginitis** | Copious discharge, pain, dyspareunia; pH >4.5; **decreased lactobacilli, increased PMNs, parabasal cells**, sheets of WBCs, mixed flora; clinical diagnosis | **[snippet-derived]** |
| **Atrophic vaginitis** | Hypoestrogenic state; thin atrophic mucosa | **[snippet-derived]** |
| **Vaginal erosive disease** | Erosions; distinct morphology | **[snippet-derived]** |
| **Noninfectious (allergic/contact/mechanical) vulvovaginitis** | No pathogen; exposure history | **[snippet-derived]** |
| **Vulvodynia** | **Not retrieved.** My differential search returned no source on vulvodynia's distinguishing features. It is nonetheless a clinically important mimic of "chronic VVC" — flag as an unfilled slot rather than guessing. |
| **Chronic mucocutaneous candidiasis / inborn errors of immunity** | Multi-site, childhood-onset, refractory candidiasis | **[inferred; no source retrieved this session]** |

### Screening

**No population screening exists or is recommended, and no screening is appropriate.** No newborn screening, no carrier screening, no cascade screening — these are all **not applicable** (non-genetic, non-rare, symptom-presenting disease). Nothing in ACMG, USPSTF or CDC screening programs for VVC was retrieved. Screening for **asymptomatic vaginal *Candida* colonization is specifically not indicated**, since colonization is common and is not disease (§2, PMID 15102806 **[efetch-verified]**).

---

## 11. Outcome / Prognosis

### Survival and mortality

**Mortality is essentially nil, and all survival/mortality fields are not applicable.**
- 5-year/10-year/overall survival: **not applicable.**
- Life expectancy: **unaffected** — no retrieved evidence of any effect.
- Mortality rate and disease-specific mortality: **not applicable / not retrieved.** No VVC mortality data surfaced from CDC, WHO or GBD (I did not query those directly, but the disease is superficial and non-invasive in immunocompetent hosts per PMID 32106438 **[efetch-verified]**).

This is a disease whose burden is entirely **morbidity, quality of life, and cost** — not death.

### Morbidity and function

- **Morbidity:** substantial and chronic in RVVC. Donders et al. describe RVVC as *"a chronic, difficult to treat vaginal infection"* (PMID 36159646) **[efetch-verified]**; the European panel notes high morbidity and medical-care costs **[snippet-derived]**.
- **Disability outcomes:** no permanent functional impairment. **No ICF-coded disability data retrieved.**
- **Quality of life:** see §3 — SF-36/EQ-5D/WPAI data from 620 women with mental-health domains most affected, **33 lost work hours/year**, **€266–€1,130/year** ([PMC3815627](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3815627/)) **[snippet-derived]**; WHOQOL-BREF showing greatly reduced QoL perception and health satisfaction **[snippet-derived]**. Aggregate economic figures: ~**$14 billion** global productivity loss (PMID 37948448, **figure snippet-derived and itself secondarily cited; that PMID's record has no abstract**); >**US$13 billion/year** combined cost across recurrent urogenital infections ([PMC10725120](https://pmc.ncbi.nlm.nih.gov/articles/PMC10725120)) **[snippet-derived]**.
- **PROMIS / disease-specific instruments:** **not retrieved.** The retrieved instruments are SF-36, EQ-5D, WPAI and WHOQOL-BREF.

### Disease course and complications

- **Recovery potential — acute episode:** excellent. *"Azole antifungals remain the treatment of choice for uncomplicated VVC."* (PMID 35416967) **[efetch-verified]**, with cure rates in the 90% range in the trials cited in §12.
- **Recovery potential — RVVC:** poor without ongoing therapy. **80.9% relapse after stopping weekly fluconazole**; maintenance is *"highly effective in preventing VVC symptoms but was rarely curative"* **[snippet-derived]**. Of 120 women followed after an initial course: **19.2% resolved, 17.5% sporadic, 63.3% ongoing** **[snippet-derived]**.
- **Complications (retrieved):**
  1. **Emergent fluconazole resistance** — *"fluconazole resistance emerged in 7.5% completing 6-month therapy,"* which the source calls *"a previously unrecognized complication"* **[snippet-derived]**. Notably, the pivotal trial found the opposite over its horizon: *"There was no evidence of fluconazole resistance in isolates of Candida albicans or of superinfection with C. glabrata."* (PMID 15329425) **[efetch-verified]**. **Record both; they conflict**, and the difference is plausibly duration- and setting-dependent.
  2. **Species shift toward non-*albicans* / azole-resistant *C. glabrata*** — biologically expected under azole pressure; the retrieved trial data do **not** support it over 6 months (PMID 15329425) **[efetch-verified]**, while surveillance shows high *C. glabrata* fluconazole resistance (73.3% in Chinese surveillance) **[snippet-derived]**. Treat the shift as **plausible but not demonstrated** in the retrieved evidence.
  3. **Psychosocial and sexual morbidity** — mental-health QoL decrement, dyspareunia **[snippet-derived]**.
  4. **Adverse drug effects** — see §12.
  - **Not retrieved:** any evidence of VVC causing infertility, pelvic inflammatory disease, or adverse pregnancy outcomes. Do not record such complications.

### Prediction

- **Prognostic factors retrieved:** **age ≥40 associated with relapse** after maintenance therapy **[snippet-derived]**; **non-*albicans* species** (predicts azole failure, requiring 7–14 days of a non-fluconazole azole per CDC **[snippet-derived]**); **uncontrolled diabetes/glucosuria** **[snippet-derived]**; **host susceptibility genotype** (*TLR2* rs5743704, PMID 25295030 **[efetch-verified]**) — association only, with **no demonstrated predictive utility**.
- **Prognostic biomarkers:** **none validated.** The most promising retrieved lead is the vaginal **neutrophil-driven transcriptional signature that correlates with clinical severity** in RVVC ([PMC11706224](https://pmc.ncbi.nlm.nih.gov/articles/PMC11706224)) **[snippet-derived]** — a research signature, not a clinical biomarker. **No FDA-listed prognostic biomarker retrieved.**

---

## 12. Treatment

NCIT terms: **NCIT:C2914** is verified **[OLS-verified]** but denotes the *disease*, not an intervention. **I did not query NCI Thesaurus for intervention terms this session, so no NCIT intervention codes are supplied** — drug and class names are given as labels only, for later NCIT lookup.

### Pharmacotherapy

**Uncomplicated VVC.** *"Azole antifungals remain the treatment of choice for uncomplicated VVC."* (PMID 35416967) **[efetch-verified]**. Options per the CDC chapter **[snippet-derived]**: short-course topical imidazoles (clotrimazole, miconazole, tioconazole, butoconazole; 1–7 days) or a single oral **fluconazole 150 mg** (**CHEBI:46081** **[OLS-verified]**).

**Recurrent VVC — induction then maintenance.**
- **Acute/induction, per CDC:** *fluconazole 150 mg in two sequential oral doses, the second 72 hours after the initial dose* **[snippet-derived]**.
- **Maintenance, weekly fluconazole** — the long-standing standard, established by PMID 15329425 **[efetch-verified]**: *"Weekly treatment with fluconazole was effective in preventing symptomatic vulvovaginal candidiasis."* Design: 387 women randomized after open-label induction to fluconazole 150 mg or placebo weekly for 6 months, then 6 months of observation; disease-free at 6/9/12 months **90.8%/73.2%/42.9%** vs **35.9%/27.8%/21.9%**, p<0.001; median time to recurrence **10.2 vs 4.0 months** **[efetch-verified quote; percentages snippet-derived]**. The AAFP summary of CDC 2021 frames the clinical rule as weekly fluconazole for six months when there are more than three episodes per year **[snippet-derived]**.
- **CDC duration for the 6-month maintenance course and the full dosing table:** I did not open the full CDC chapter text, so I am not reproducing the complete regimen table.

**Non-*albicans* VVC.** CDC: *a longer duration of therapy (7–14 days) with a nonfluconazole azole regimen (oral or topical)* is recommended **[snippet-derived]**. **Boric acid** is the main alternative: a 2011 review (PMID 21774671) concluded it is *"a safe, alternative, economic option for women with recurrent and chronic symptoms of vaginitis when conventional treatment fails because of the involvement of non-albicans Candida spp."*, with **mycologic cure 40%–100%**, and side effects of vaginal burning (<10% of cases), watery discharge, and vaginal erythema **[snippet-derived]**. **Safety caveat, verbatim from the retrieved source: taken orally it is toxic, causing kidney failure and circulatory failure.** Note a conflict: a 2010 BMJ Clinical Evidence review (PMID 21718579) found *no RCT evidence* assessing intravaginal boric acid **[snippet-derived]**.

**Nystatin.** The BMJ Clinical Evidence review (PMID 21718579) found intravaginal nystatin reduces symptoms versus placebo, but *"we don't know how it compares with intravaginal imidazoles or oral fluconazole or itraconazole"* **[snippet-derived]**. A secondary source reports a double-blind comparison in 108 women in which **92%** on nightly boric acid suppositories for two weeks recovered fully versus **64%** on nystatin **[snippet-derived; original trial not retrieved — do not treat this as primary evidence]**.

**Newer agents — the two most important recent additions:**

**Oteseconazole (VT-1161; Vivjoa) — a tetrazole CYP51 inhibitor for RVVC.**
- **ultraVIOLET phase 3**, Martens MG et al., ***Am J Obstet Gynecol*. 2022 Dec;227(6):880.e1-880.e11**, PMID **35863457** **[efetch-verified — this also resolves the AJOG-vs-*Obstet Gynecol* conflict in the secondary sources in favor of AJOG]**. Title: *"Phase 3 study evaluating the safety and efficacy of oteseconazole in the treatment of recurrent vulvovaginal candidiasis…"*. Verified abstract text: *"Following the 2-week induction phase, the 185 participants with resolved acute vulvovaginal candidiasis"* …; *"Participants were observed for an additional 37 weeks."*; *"Overall, treatment-emergent adverse event rates were similar in both groups: 54% for participants…"*
- Efficacy from retrieved summaries **[snippet-derived]**: 219 randomized, aged ≥12 with ≥2 acute episodes in 12 months; oteseconazole **noninferior to fluconazole** for resolving the acute episode by day 14 (**93.2% vs 95.8%**); **superior for prevention** — at least one culture-verified episode through week 50 in **5.1% (oteseconazole) vs 42.2% (fluconazole/placebo)**, P<.001.
- **VIOLET**, two pivotal phase 3 trials: **NCT03561701** and **NCT03562156**, 425 and 438 participants, placebo-controlled, 150 mg once daily for 7 days then once weekly for 11 weeks; the sponsor release states both met the primary endpoint (p<0.001) ([drugs.com clinical trials release](https://www.drugs.com/clinical_trials/mycovia-pharmaceuticals-inc-announces-positive-topline-results-phase-3-violet-studies-oteseconazole-19103.html)) **[snippet-derived — this is a press release and registry data; I did not retrieve a peer-reviewed VIOLET results publication, so VIOLET should be recorded at that evidence level]**.
- **FDA approval as Vivjoa, April 28, 2022**, for RVVC **[snippet-derived from the sponsor release; an FDA Drug Trials Snapshot page for VIVJOA was also returned]**. A review titled *"Oteseconazole: an advance in treatment of recurrent vulvovaginal candidiasis"* is PMID 34783586 **[snippet-derived]**.
- **Key practice implication:** a 2024 network meta-analysis found weekly maintenance with oral fluconazole/itraconazole, oteseconazole, or topical clotrimazole *"equally effective in preventing early RVVC recurrence,"* but that **after discontinuation oteseconazole outperformed all other regimens, lowering clinical and mycological recurrence by more than 90%** **[snippet-derived]**. This is the first retrieved evidence of durable post-treatment benefit, contrasting with the 80.9% post-fluconazole relapse figure.

**Ibrexafungerp (SCY-078; Brexafemme) — first-in-class oral triterpenoid glucan-synthase inhibitor for acute VVC.**
- **VANISH 303**, Schwebke JR et al., ***Clin Infect Dis*. 2022 Jun 10;74(11):1979-1985**, PMID **34467969** **[efetch-verified]**. Verified abstract text: *"Ibrexafungerp is a first-in-class triterpenoid antifungal with broad-spectrum anti-Candida fungicidal activity."*; *"Ibrexafungerp was well tolerated."*; *"Adverse events were primarily gastrointestinal and mild in severity."* Registry: **NCT03734991** **[snippet-derived]**.
- **VANISH 306**: published in BJOG, DOI 10.1111/1471-0528.16972 ([PMC9299454](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9299454/)); **PMID not retrieved** **[snippet-derived]**.
- **Pooled analysis**, Goje O et al., ***J Womens Health (Larchmt)*. 2023 Feb;32(2):178-186**, PMID **36255448** **[efetch-verified]**: *"Ibrexafungerp provides a safe and well-tolerated first-in-class fungicidal, 1-day oral treatment…"*; *"Safety analysis results were consistent with the individual studies."*
- Regimen: **300 mg twice daily for one day**; primary endpoint clinical cure (complete resolution of signs and symptoms) at test-of-cure day 10 **[snippet-derived]**. Its mechanistic advantage is that **glucan-synthase inhibition is azole-independent**, making it relevant to azole-resistant and *C. glabrata* disease — **inferred from mechanism; I did not retrieve resistant-isolate efficacy data.**

**Antifungal resistance (dictates agent choice).** All **[snippet-derived]**, and note the wide geographic spread:
- Chinese surveillance 2006–2013: fluconazole resistance **73.3% in *C. glabrata*** vs **16.6% in *C. albicans***, with declining fluconazole susceptibility across all species.
- An RVVC series of 417 strains (2017–2022) reported **no** fluconazole-resistant *C. glabrata* — directly contradicting the above.
- Ethiopia, 87 isolates: **17.2%** fluconazole resistance overall, with high *C. krusei* resistance.
- PMID 29628769: fluconazole showed the **highest resistance among isolates (62%)**, voriconazole the **greatest activity (85.2%)**.
- PMID 18037716 (*Indian J Med Res* 2007): low fluconazole resistance locally but *"A high prevalence of non-albicans candida species and increased dose-dependent resistance in these isolates necessitates vigilance."*

Record resistance as **highly setting-dependent**, not as a single global rate.

### Treatment in pregnancy — the most consequential safety issue

**Oral fluconazole should be avoided in pregnancy; topical azoles are the alternative.** The CDC evidence review states: *"Fluconazole during pregnancy may be associated with spontaneous abortion and craniofacial and heart defects."* (PMID 35416967) **[efetch-verified]**.

Supporting primary evidence, all **[snippet-derived]**:
- **Mølgaard-Nielsen et al., *JAMA* 2016, PMID 26746458** — Danish nationwide register cohort, 1997–2013: **HR 1.48 for spontaneous abortion** (95% CI 1.23–1.77).
- **Danish registry study, *NEJM* 2013, PMID 23984730** — *"Use of oral fluconazole during pregnancy and the risk of birth defects"*: **no** association with birth defects overall, and no significant increase for 14 of 15 defect types previously linked to azoles.
- **BJOG 2019 meta-analysis, PMID 31446677** — first-trimester oral fluconazole and spontaneous abortion, **OR 1.99 (95% CI 1.38–2.88)**; the authors state a causal link cannot be proven.
- **CMAJ 2019 nested case-control studies, PMID 30782643** — low- vs high-dose oral fluconazole and pregnancy outcomes.
- **2024 meta-analysis, PMID 39658659** — congenital malformations and miscarriage after first-trimester exposure; findings not captured in the retrieved snippet.

### Treatment in HIV

CDC: treatment for uncomplicated and complicated VVC among women with HIV *"should not differ from that for women who do not have HIV"* **[snippet-derived]** — despite HIV being a criterion for the "complicated" designation.

### Sex partners

CDC: uncomplicated VVC *"is not usually acquired through sexual intercourse, and data do not support treatment of sex partners"* **[snippet-derived]**.

### Pharmacogenomics

**Not retrieved.** No PharmGKB/CPIC guidance for VVC antifungals surfaced; I did not query PharmGKB or CPIC. *CYP2C19*-mediated voriconazole metabolism is well known in the broader antifungal literature but is **not** relevant to the VVC regimens above, and I retrieved nothing VVC-specific. **Record as a gap, not as applicable.**

### Advanced therapeutics

- **Immunotherapy / therapeutic vaccine — NDV-3A.** Edwards JE Jr et al., ***Clin Infect Dis*. 2018 Jun 1;66(12):1928-1936**, PMID **29697768** **[efetch-verified]**. Title: *"A Fungal Immunotherapeutic Vaccine (NDV-3A) for Treatment of Recurrent Vulvovaginal Candidiasis—A Phase 2…"*. Verified abstract text: *"Currently, there are no immunotherapeutic treatments for RVVC."*; *"The study in 188 women with RVVC (n = 178 evaluable) showed that 1 intramuscular dose of NDV-3A was safe"*; *"These results support further development of NDV-3A vaccine and provide guidance for meaningful clinical endpoints"*. Antigen: N-terminus of the **Als3** adhesin, formulated with aluminum hydroxide **[snippet-derived]**. Registry **NCT01926028** **[snippet-derived]**. Results **[snippet-derived]**: significant reduction in symptomatic episodes **in women under 40**; **42% of NDV-3A recipients recurrence-free at 12 months vs 22% of placebo**; overall all-ages analysis only trended (**P = .099**); no serious adverse events attributed to vaccine. An accompanying commentary is PMID 29697770 **[snippet-derived]**.
- **Anti-candidalysin nanobodies** — preclinical: reduced epithelial damage and decreased neutrophil activation and recruitment ([PMC10936171](https://pmc.ncbi.nlm.nih.gov/articles/PMC10936171)) **[snippet-derived]**. This is the mechanistically purest "anti-immunopathology" strategy and follows directly from step 5 of §6.
- **Gene therapy, cell therapy, RNA-based therapy (ASO/siRNA/mRNA), CAR-T, checkpoint inhibitors:** **not applicable.** None exists or is indicated.
- **Targeted therapy** in the oncology sense: not applicable; the "targets" here are fungal (CYP51/Erg11 for azoles, glucan synthase for ibrexafungerp) and host-inflammatory (candidalysin, NLRP3/IL-1β — preclinical only).

### Surgical and interventional

**Not applicable.** No surgical role. No CPT/surgical-registry content retrieved or relevant.

### Supportive and rehabilitative

- **Supportive care:** symptom relief, topical emollients/barrier care for fissured vulvar skin, and **glycemic optimization** in diabetes (inferred from the glucosuria risk data). **No retrieved guideline detail on supportive measures**, so these are not strongly sourced.
- **Rehabilitation (PT/OT/speech):** **not applicable.** (Pelvic-floor physiotherapy is used for vulvodynia, a differential, not for VVC.)
- **Probiotics as adjunct:** conflicting, as in §2 — Cochrane insufficient-evidence (PMID 29168557) vs a 2024 beneficial meta-analysis (PMID 38784519); AAFP summarized an improvement of short-term cure by **14%** and reduction of one-month relapse by **66%**, but graded it **SOR C** because it rests on a small RCT conflicting with low-quality trials; and a 278-participant study failed to show *Lactobacillus* benefit for preventing antibiotic-associated yeast infection **[all snippet-derived]**.

### Experimental treatments with NCT identifiers

NCT numbers retrieved this session: **NCT03561701**, **NCT03562156** (oteseconazole VIOLET); **NCT03734991** (ibrexafungerp VANISH 303); **NCT01926028** (NDV-3A); **NCT02203942** (NAAT vs standard vaginitis diagnosis); **NCT02996448** (NDV-3A in STAT3-mutated hyper-IgE syndrome — a different indication, listed only because it surfaced). I did not run a systematic ClinicalTrials.gov query, so this is **not** a complete trial landscape.

### Treatment outcomes and adverse events

- **Acute VVC response:** ~90%+ clinical resolution with azoles (oteseconazole 93.2%, fluconazole 95.8% at day 14 in ultraVIOLET) **[snippet-derived]**.
- **RVVC prevention:** see the maintenance and oteseconazole data above.
- **Adverse events:** oteseconazole vs comparator TEAE rates *"similar in both groups: 54% for participants…"* (PMID 35863457) **[efetch-verified]**, with 64% on fluconazole/placebo **[snippet-derived]**, mostly mild/moderate. Ibrexafungerp: *"Adverse events were primarily gastrointestinal and mild in severity."* (PMID 34467969) **[efetch-verified]**. Fluconazole maintenance: *"Fluconazole was discontinued in one patient because of headache."* (PMID 15329425) **[efetch-verified]**. Boric acid: vaginal burning <10%, watery discharge, erythema; **oral ingestion toxic** **[snippet-derived]**. **No FAERS query was run** — I did not retrieve pharmacovigilance data.

### Treatment strategy / algorithm

Synthesized from the retrieved CDC chapter, PMID 35416967 **[efetch-verified]** and PMID 36159646 **[efetch-verified]**:

1. Confirm the diagnosis — symptoms/signs **plus** microscopy and/or culture; measure pH to exclude BV; exclude trichomoniasis, DIV, atrophy and noninfectious causes.
2. Classify **uncomplicated vs complicated** (recurrence, severity, species, host factors; ~10%–20% complicated).
3. **Uncomplicated:** short-course topical azole **or** single-dose oral fluconazole 150 mg.
4. **Severe:** longer course (CDC specifies extended azole therapy; exact regimen not retrieved in full).
5. **Recurrent:** induction (CDC: fluconazole 150 mg ×2 doses 72 h apart) → **maintenance** (weekly fluconazole ~6 months, or oteseconazole where approved and not pregnant/pregnancy-capable per label).
6. **Non-*albicans*:** speciate, then 7–14 days of a **non-fluconazole** azole (oral or topical), or boric acid; consider susceptibility testing.
7. **Pregnant:** **topical azoles only**; avoid oral fluconazole.
8. **Treat modifiable drivers:** glycemic control; review antibiotics, SGLT2 inhibitors, high-estrogen contraceptives.
9. **Do not treat sex partners** for uncomplicated VVC.
10. Donders et al. emphasize that *"Correct diagnosis, right treatment choice, and patient education to obtain adherence to therapy regimens are crucial"* and that *"As therapeutic options are limited, innovative strategies are required."* (PMID 36159646) **[efetch-verified]**.

**Combination therapy:** the only retrieved combination concept is antifungal **+** probiotic adjunct, with the conflicting evidence above. **Personalized/genotype-guided treatment: does not exist for VVC.** The only "personalization" with retrieved support is **pathogen speciation and susceptibility-guided** agent choice. A proposal for a personalized RVVC therapeutic protocol exists (PMID 21845227) **[snippet-derived]** but I did not retrieve its content.

---

## 13. Prevention

### Primary prevention

- **Modifiable-risk reduction** is the main lever, following §2's risk factors: avoid unnecessary antibiotics; optimize glycemic control; anticipate VVC when initiating SGLT2 inhibitors; consider contraceptive estrogen dose. **All inferred from the risk-factor associations above; I retrieved no trial demonstrating that modifying these factors prevents VVC.** Record as inferred.
- **No USPSTF, WHO, or CDC primary-prevention program for VVC was retrieved**, and none is likely to exist given the disease's nature.

### Secondary prevention (early detection and intervention)

- **No screening program exists or is warranted** (see §10). Screening asymptomatic women for colonization is **not** indicated.
- The functional equivalent of secondary prevention is **prompt accurate diagnosis of symptomatic episodes** to prevent progression to severe or chronic disease and to avoid mistreatment of BV/trichomoniasis as VVC.

### Tertiary prevention (preventing complications in those with disease)

This is where the real evidence sits:
- **Maintenance antifungal suppression** in RVVC — weekly fluconazole (PMID 15329425) **[efetch-verified]**; oteseconazole, with >90% reduction in post-discontinuation recurrence per the 2024 network meta-analysis **[snippet-derived]**.
- **Speciation and susceptibility-guided therapy** to avoid azole failure in *C. glabrata*/*C. krusei* disease **[snippet-derived]**.
- **Monitoring for emergent fluconazole resistance** during prolonged suppression — 7.5% over a 6-month course in one retrieved series **[snippet-derived]**, against no resistance in the pivotal trial (PMID 15329425) **[efetch-verified]**.
- **Patient education and adherence support** — explicitly emphasized by the European panel (PMID 36159646) **[efetch-verified]**.

### Immunization

**No licensed vaccine exists.** The only clinical candidate retrieved is **NDV-3A** (PMID 29697768) **[efetch-verified]**, which was studied **therapeutically** in women who already had RVVC, not prophylactically in the general population: *"Currently, there are no immunotherapeutic treatments for RVVC."* **[efetch-verified]**. Its 12-month recurrence-free rate of 42% vs 22% placebo, with benefit concentrated in women under 40 and an overall P = .099 **[snippet-derived]**, is promising but not approval-level. **No CDC vaccine-schedule or WHO immunization entry for VVC exists.**

### Screening and early detection

- Population screening programs: **not applicable.**
- **Genetic screening — carrier screening, preimplantation genetic diagnosis, prenatal testing: all not applicable.** No ACMG or ACOG genetic-screening recommendation for VVC was retrieved, and none could exist for a non-Mendelian infectious disease.
- **Risk stratification:** no validated risk-prediction model or clinical calculator for VVC/RVVC was retrieved. Informal stratification rests on the §2 risk factors and the §11 prognostic factors (age ≥40, non-*albicans* species, diabetes).

### Behavioral interventions

**Evidence is weak to absent.** I retrieved no behavioral-intervention trial for VVC prevention (no Cochrane behavioral review surfaced). Hygiene, clothing and douching advice is widely given clinically but is **not supported by anything retrieved this session** — do not record it as evidence-based.

### Counseling

**Genetic counseling: not applicable.** No heritable risk to communicate; the susceptibility SNPs in §4 have no counseling utility. The relevant counseling is **clinical**: adherence to maintenance regimens, the expectation of relapse after withdrawal, reassurance that VVC is not an STI and partners need not be treated, and pregnancy-specific avoidance of oral fluconazole.

### Public health and environmental interventions

- **Public health:** no sanitation or vector-control analogue applies. The meaningful public-health levers retrieved are **antimicrobial stewardship** (reducing unnecessary antibiotic exposure) and **antifungal stewardship/resistance surveillance**, both inferred from the risk-factor and resistance data rather than from a retrieved policy document.
- **Environmental interventions:** **not applicable** — no environmental exposure identified (§5).
- **Health education:** supported in principle by PMID 36159646's emphasis on patient education **[efetch-verified]**. Also relevant: the unreliability of symptom-based self-diagnosis (CDC: no symptom is specific) **[snippet-derived]**, which argues against the current pattern of over-the-counter self-treatment.

### Prophylaxis

**Pharmacological prophylaxis is established for RVVC only** — weekly fluconazole or oteseconazole as above. **No prophylaxis is recommended for women without recurrent disease**, including before antibiotic courses; I retrieved no evidence supporting prophylaxis in that setting, and the 278-participant *Lactobacillus* study specifically failed to show benefit for preventing antibiotic-associated yeast infection **[snippet-derived]**.

---

## 14. Other Species / Natural Disease

### Taxonomy

**NCBI Taxon identifiers were not retrieved this session** — I did not query NCBI Taxonomy, so no Taxon IDs are supplied for *C. albicans*, *C. glabrata*, *Mus musculus*, or *Rattus norvegicus*.

Species relevant to this disease fall into two groups:
- **Experimental hosts:** mouse (primary), rat — see §15.
- **Species with natural *Candida* infection:** many mammals, but **not with vaginitis** as a recognized natural syndrome (below).

### Natural disease in other species

The retrieved veterinary evidence is clear and largely negative for a vaginal syndrome. From the Merck/MSD Veterinary Manual **[all snippet-derived]**:
- *"Candidiasis is a usually localized mucocutaneous disease due to species of the yeastlike fungus Candida, most commonly C albicans. It is distributed worldwide in a variety of animals."*
- *"C albicans is a normal inhabitant of the nasopharynx, GI tract, and external genitalia of many species of animals and is opportunistic in causing disease."* — i.e. **genital colonization is normal** in animals, exactly as in humans.
- **Dogs and cats:** *"In cats and dogs, candidiasis is rare but has been associated with oral and upper respiratory disease, pyothorax, ocular lesions, intestinal disease, and urocystitis."* — **no vaginitis described.**
- **Cattle and horses:** *"Candida spp have been considered a cause of arthritis in horses and mastitis and abortion in cattle."* — **no vaginitis described.**

**Conclusion to record: naturally occurring vulvovaginal candidiasis is not a recognized spontaneous disease in companion animals or livestock in the sources retrieved.** VVC appears to be, in practical terms, **a human disease studied in induced animal models**. **I retrieved no OMIA or VetCompass record for VVC** — I did not query OMIA directly, so this conclusion rests on the veterinary-manual sources above.

**Veterinary relevance:** low for vaginitis specifically; *Candida* is veterinarily important at other sites (bovine mastitis and abortion, equine arthritis, avian/porcine GI candidiasis).

### Breed

**Not applicable.** No breed predisposition to vaginal candidiasis was retrieved, and **no VBO identifiers** are supplied. (Breed matters for *mouse strain*, not breed — see §15, where strain-dependent estrogen requirements are documented.)

### Gene — orthologues

**No NCBI Gene IDs were retrieved this session.** The genes with cross-species relevance are the host susceptibility/innate-immunity genes, all of which have well-conserved mouse orthologues used in the model literature: *Tlr2*, *Nlrp3*, *Casp1*, *Il1b*, *Mbl2* (note: mice have *Mbl1* and *Mbl2*), *Clec7a*, *Card9*, *Itgam* (Mac-1 α chain), *S100a8/S100a9*. **Orthology assignments here are from general knowledge of the mouse literature and were not verified against NCBI Gene, HomoloGene or the Alliance of Genome Resources this session — treat as unverified and re-check before loading.**

### Comparative biology

- **Comparative pathology — the key divergence.** Rodent models reproduce the *immunopathology* but not the *symptoms*. A retrieved review states that in rodent models *"there were no appreciable or measurable clinical signs of disease"* **[snippet-derived]**. Since VVC's entire clinical definition is symptomatic (pruritus, burning), this is the central limitation of the field: the models measure fungal burden, neutrophil influx, IL-1β and LDH as **surrogates** for a symptom complex that cannot be assessed in a mouse.
- **A second divergence: obligate estrogenization.** Mice require exogenous estrogen for sustained vaginal colonization (PMID 22215135) **[efetch-verified]**; human disease occurs under physiological estrogen. The model therefore builds in, by design, the risk factor that is variable in humans.
- **Evolutionary conservation of mechanism:** the candidalysin → epithelial damage → IL-1α/NLRP3 → neutrophil axis operates in both mouse vaginal mucosa (PMID 29109176) **[efetch-verified]** and human disease ([PMC5736597](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5736597/); PMID 15102806) **[snippet-derived / efetch-verified respectively]** — a genuine cross-species concordance. The Mac-1/heparan-sulfate neutrophil-anergy step, by contrast, is **mouse-only** in the retrieved evidence. **No HomoloGene/OrthoMCL/Alliance query was run.**

### Transmission

- **Zoonotic potential: none retrieved, and none expected.** No source indicated animal-to-human transmission of vaginal *Candida*. *C. albicans* is a human commensal. **No CDC/WHO zoonosis entry for VVC was retrieved.**
- **Cross-species susceptibility:** *C. albicans* colonizes many mammals (Merck Vet Manual) **[snippet-derived]**, and rodents can be experimentally infected, so cross-species *susceptibility* exists even though natural vaginitis is not described.
- **Human-to-human transmission:** VVC is **not** an STI — CDC states uncomplicated VVC *"is not usually acquired through sexual intercourse"* **[snippet-derived]**.
- **Vertical transmission:** **not retrieved.** Not asserted.

---

## 15. Model Organisms

### Model types and specific systems

| Model | Type | Description | Provenance |
|---|---|---|---|
| **Estrogen-dependent murine vaginal candidiasis model** | Mammalian, induced, in vivo | **The standard model of the field.** Yano & Fidel, *"Protocols for vaginal inoculation and sample collection in the experimental mouse model of Candida vaginitis,"* ***J Vis Exp*. 2011 Dec 8;(58):3382**, PMID **22215135** **[efetch-verified]**. Verified abstract text: *"Vulvovaginal candidiasis (VVC), caused by Candida species, is a fungal infection of the lower female genital tract"*; *"This model has also been employed to test potential antifungal therapies in vivo."* | **[efetch-verified]** |
| Model husbandry detail | — | Subcutaneous estrogen in the lower abdomen; **effective doses vary by mouse strain, age, and estrogen derivative**; prepare estrogen solution fresh on each injection day; **pilot study recommended** for other strains/ages ([PMC3369659](https://pmc.ncbi.nlm.nih.gov/articles/PMC3369659)) **[snippet-derived]**. A later reply from the same group reports raising the estrogen dose to **0.1 mg/week** after random variability in fungal burden across estrogen lots ([PMC5654936](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5654936/)) **[snippet-derived]** — a reproducibility caveat worth recording. | **[snippet-derived]** |
| **Reproductive-hormone model studies** | Mammalian, induced | Fidel, Cutright & Steele 2000, PMID 10639429 ([PMC97188](https://pmc.ncbi.nlm.nih.gov/articles/PMC97188/)): examined estrogen and progesterone effects; *"The role of reproductive hormones and/or their limits in the acquisition of vaginal candidiasis remain unclear."* and *"estrogen was found to reduce the ability of vaginal epithelial cells to inhibit the growth of C. albicans."* | **[snippet-derived]** |
| **Outbred CD-1 chronic-vaginitis model** | Mammalian, induced | A published exchange — *"Chronic Vaginal Candidiasis Is Achievable in Outbred CD-1 Mice"* ([PMC5654928](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5654928/)) and the authors' *"Reply"* ([PMC5654936](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5654936/)) — documents an **active disagreement** about whether chronic (as opposed to acute) vaginal candidiasis can be modeled, and in which strain. Record the controversy. | **[snippet-derived]** |
| ***C. glabrata* diabetic murine model** | Mammalian, induced | Nash et al., *PLoS ONE* 2016, DOI 10.1371/journal.pone.0147969 ([PMC4726552](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4726552/)): sustained colonization required **estrogenized, streptozotocin-induced type 1 diabetic mice**; *"experimental vaginal colonization of C. glabrata is not associated with an inflammatory immunopathogenic response or biofilm formation"*; neutrophils, IL-1β, S100A8 and LDH comparable to uninoculated mice; *"co-infection with C. albicans did not induce synergistic immunopathogenic effects."* Earlier NOD-mouse models gave *"fairly inconsistent levels of C. glabrata colonization."* **PMID not retrieved.** | **[snippet-derived]** |
| **Human vaginal epithelial cell lines** | In vitro | **VK2/E6E7** — used for the estrogen/ERα/FAK adhesion work (DOI 10.1007/s11046-020-00440-1) **[snippet-derived]**. Also used in the dual RNA-seq four-species time course (DOI 10.1038/s41564-021-00875-2) **[snippet-derived]** and the pathogenic-vs-commensal isolate RNA-seq (PMID 36856418) **[snippet-derived]**. **No Cellosaurus identifier retrieved.** |
| **Human intravaginal live-challenge study** | **Human experimental** | PMID 15102806 **[efetch-verified]** — not an animal model but the most direct experimental system available, and the source of the field's central host-dependence conclusion. |
| **Reconstituted human vaginal epithelium / organoids / iPSC models** | In vitro 3D | **Not retrieved.** No VVC organoid or reconstituted-epithelium study surfaced this session. |
| **Rat, zebrafish, *Drosophila*, *C. elegans*, yeast two-hybrid, non-human primate models** | — | **Not retrieved** for VVC. I found no rat or macaque vaginal candidiasis model in this session's searches. Do not assume they exist. |

### Genetic models

**No specific knockout, knock-in, transgenic, conditional, or humanized mouse line for VVC was retrieved by name.** The mechanistic studies retrieved used **pathogen** genetics rather than host genetics — specifically **candidalysin-deficient (*ECE1*-mutant) *C. albicans* strains**, whose use produced the field's key result: *"Mice intravaginally challenged with C. albicans strains deficient in Candidalysin exhibited no differences in colonization"* (PMID 29109176) **[efetch-verified]**, with reduced neutrophil recruitment, damage and proinflammatory cytokine expression **[snippet-derived]**.

Host-genetic models that *would* be informative given §6 — *Nlrp3*−/−, *Casp1*−/−, *Il1r1*−/−, *Itgam*−/− mice in the vaginitis model — are the obvious experiments, but **I retrieved no VVC study using them**, and I did not query MGI, IMPC, KOMP, IMSR or MMRRC. **No MGI accession, allele symbol, or repository stock number is supplied.** This is a real gap in this report, not a gap in the field.

### Model characteristics — phenotype recapitulation

**What the mouse model does recapitulate** (demonstrated):
- Estrogen dependence of vaginal colonization (PMID 22215135) **[efetch-verified]**.
- Hypha formation and candidalysin-dependent epithelial damage (PMID 29109176) **[efetch-verified]**.
- NLRP3/IL-1β-dependent neutrophil influx that is non-protective (PMID 29109176 **[efetch-verified]**; [PMC5350465](https://pmc.ncbi.nlm.nih.gov/articles/PMC5350465) **[snippet-derived]**).
- Species-specific divergence, with *C. glabrata* colonizing without inflammation ([PMC4726552](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4726552/)) **[snippet-derived]**.
- Utility for antifungal efficacy testing: *"This model has also been employed to test potential antifungal therapies in vivo."* (PMID 22215135) **[efetch-verified]**.

**What it does not recapitulate (limitations — important, and well documented):**
1. **No measurable clinical signs or symptoms.** *"there were no appreciable or measurable clinical signs of disease"* in rodent models **[snippet-derived]**. Since pruritus and burning *are* the disease in humans, the model cannot measure the primary clinical endpoint, and all readouts are surrogate.
2. **Requires supraphysiological exogenous estrogen**, so the model presupposes the main human risk factor.
3. **Recurrence is poorly modeled.** The CD-1 chronic-vaginitis exchange shows the field has not settled whether chronic/recurrent disease is achievable **[snippet-derived]** — which is precisely the clinical phenotype (RVVC) most in need of a model.
4. **Reproducibility is estrogen-lot- and strain-sensitive**, requiring dose re-titration ([PMC5654936](https://pmc.ncbi.nlm.nih.gov/articles/PMC5654936/)) **[snippet-derived]**.
5. **Murine vaginal microbiota and epithelium differ from human**, which bears directly on the *Lactobacillus*-protection arm (step 3 of §6). **Inferred; no retrieved source quantifies this**, so flag as inferred.
6. **No model of the human genetic susceptibility architecture** (*TLR2*, *MBL2*, *NLRP3* variants) was retrieved.

### Applications

Retrieved and demonstrated uses: antifungal efficacy testing in vivo (PMID 22215135) **[efetch-verified]**; dissection of fungal virulence determinants by gene deletion (PMID 29109176) **[efetch-verified]**; dissection of the innate immunopathology and neutrophil-anergy mechanism ([PMC5350465](https://pmc.ncbi.nlm.nih.gov/articles/PMC5350465)) **[snippet-derived]**; host-plus-fungal dual transcriptomics ([PMC4453569](https://pmc.ncbi.nlm.nih.gov/articles/PMC4453569)) **[snippet-derived]**; comparative species pathogenicity ([PMC4726552](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4726552/)) **[snippet-derived]**; preclinical testing of immunotherapeutics, including the Als3-based vaccine lineage that became NDV-3A (PMID 29697768) **[efetch-verified]** and anti-candidalysin nanobodies ([PMC10936171](https://pmc.ncbi.nlm.nih.gov/articles/PMC10936171)) **[snippet-derived]**.

### Resources

**No model-organism database records were retrieved.** I did not query MGI, RGD, ZFIN, FlyBase, WormBase, SGD, IMSR, EMMA, MMRRC, ATCC, Cellosaurus, IMPC, KOMP or the Alliance of Genome Resources in this session. The protocol-of-record for the standard model is the open-access *J Vis Exp* paper, PMID **22215135** **[efetch-verified]**, which is the correct pointer for anyone reproducing the model.

---

## Summary of evidence gaps (explicit, for knowledge-base completeness flags)

The following template fields could **not** be filled from retrieved sources this session and should be recorded as unknown rather than inferred: ICD-11 code; HGNC and NCBI Gene identifiers; NCBI Taxon identifiers; GO (BP and CC) accessions; Cellosaurus and MGI identifiers; LOINC codes; NCIT intervention codes; CHEBI identifiers other than fluconazole; allele frequencies (gnomAD); any epigenetic data; proteomics, metabolomics, lipidomics, single-cell and spatial data; functional genomics screens; VVC mortality/GBD figures; true incidence per 100,000/year; per-phenotype symptom frequencies; pharmacogenomic guidance; vulvodynia differential features; OMIA records; and host-genetic knockout models in the vaginitis model.

Three substantive **conflicts in the retrieved literature** should be stored as conflicts, not resolved: (1) the RVVC recurrence threshold (≥3 vs ≥4 episodes/year) and the resulting prevalence figures; (2) *CLEC7A*/Dectin-1 association (null in PMID 25295030 vs epistatic with *MBL2* in DOI 10.1186/s13578-019-0300-4); (3) emergent fluconazole resistance during maintenance (7.5% in one series vs none in PMID 15329425), and the parallel disagreement on *C. glabrata* fluconazole resistance (73.3% in Chinese surveillance vs none in a 417-strain RVVC series).

---

## Sources

**PubMed records retrieved and verified via NCBI E-utilities this session:**
- [PMID 30078662](https://pubmed.ncbi.nlm.nih.gov/30078662/) — Denning DW et al. Global burden of recurrent vulvovaginal candidiasis: a systematic review. *Lancet Infect Dis.* 2018 Nov;18(11):e339-e347.
- [PMID 29109176](https://pubmed.ncbi.nlm.nih.gov/29109176/) — Richardson JP et al. Candidalysin Drives Epithelial Signaling, Neutrophil Recruitment, and Immunopathology at the Vaginal Mucosa. *Infect Immun.* 2018 Jan 22;86(2):e00645-17.
- [PMID 35863457](https://pubmed.ncbi.nlm.nih.gov/35863457/) — Martens MG et al. Phase 3 study evaluating the safety and efficacy of oteseconazole in the treatment of recurrent vulvovaginal candidiasis… *Am J Obstet Gynecol.* 2022 Dec;227(6):880.e1-880.e11.
- [PMID 15329425](https://pubmed.ncbi.nlm.nih.gov/15329425/) — Sobel JD et al. Maintenance fluconazole therapy for recurrent vulvovaginal candidiasis. *N Engl J Med.* 2004 Aug 26;351(9):876-83.
- [PMID 15102806](https://pubmed.ncbi.nlm.nih.gov/15102806/) — Fidel PL Jr et al. An intravaginal live Candida challenge in humans leads to new hypotheses for the immunopathogenesis of… *Infect Immun.* 2004 May;72(5):2939-46.
- [PMID 25295030](https://pubmed.ncbi.nlm.nih.gov/25295030/) — Rosentul DC et al. Gene polymorphisms in pattern recognition receptors and susceptibility to idiopathic recurrent vulvovaginal candidiasis. *Front Microbiol.* 2014 Sep 23;5:483.
- [PMID 22215135](https://pubmed.ncbi.nlm.nih.gov/22215135/) — Yano J, Fidel PL Jr. Protocols for vaginal inoculation and sample collection in the experimental mouse model of Candida vaginitis. *J Vis Exp.* 2011 Dec 8;(58):3382.
- [PMID 35416967](https://pubmed.ncbi.nlm.nih.gov/35416967/) — Nyirjesy P et al. Vulvovaginal Candidiasis: A Review of the Evidence for the 2021 CDC STI Treatment Guidelines. *Clin Infect Dis.* 2022 Apr 13;74(Suppl_2):S162-S168.
- [PMID 34467969](https://pubmed.ncbi.nlm.nih.gov/34467969/) — Schwebke JR et al. Ibrexafungerp Versus Placebo for Vulvovaginal Candidiasis Treatment (VANISH 303). *Clin Infect Dis.* 2022 Jun 10;74(11):1979-1985.
- [PMID 36255448](https://pubmed.ncbi.nlm.nih.gov/36255448/) — Goje O et al. Oral Ibrexafungerp for Vulvovaginal Candidiasis Treatment: An Analysis of VANISH 303 and VANISH 306. *J Womens Health (Larchmt).* 2023 Feb;32(2):178-186.
- [PMID 29697768](https://pubmed.ncbi.nlm.nih.gov/29697768/) — Edwards JE Jr et al. A Fungal Immunotherapeutic Vaccine (NDV-3A) for Treatment of Recurrent Vulvovaginal Candidiasis—A Phase 2 trial. *Clin Infect Dis.* 2018 Jun 1;66(12):1928-1936.
- [PMID 37948448](https://pubmed.ncbi.nlm.nih.gov/37948448/) — San Juan Galán J et al. Insights and advances in recurrent vulvovaginal candidiasis. *PLoS Pathog.* 2023 Nov 10;19(11):e1011684. (No abstract in record.)
- [PMID 36159646](https://pubmed.ncbi.nlm.nih.gov/36159646/) — Donders G et al. Management of recurrent vulvovaginal candidosis: Narrative review and European expert panel opinion. *Front Cell Infect Microbiol.* 2022 Sep 9;12:934353.
- [PMID 32106438](https://pubmed.ncbi.nlm.nih.gov/32106438/) — Willems HME et al. Vulvovaginal Candidiasis: A Current Understanding and Burning Questions. *J Fungi (Basel).* 2020 Feb 25;6(1):27.

**Ontology and terminology resources retrieved:**
- [EBI OLS4 — MONDO:0006014](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0006014) (plus OLS4 searches of HP, UBERON, CL, CHEBI)
- [NCBI MeSH — Candidiasis, Vulvovaginal (D002181)](https://www.ncbi.nlm.nih.gov/mesh/?term=candidiasis+vulvovaginal)

**Guidelines and clinical resources:**
- [CDC — Vulvovaginal Candidiasis (VVC), STI Treatment Guidelines](https://cdc.gov/std/treatment-guidelines/candidiasis.htm)
- [CDC — Diseases Characterized by Vulvovaginal Itching, Burning, Irritation, Odor or Discharge](https://www.cdc.gov/std/treatment-guidelines/vaginal-discharge.htm)
- [CDC — Sexually Transmitted Infections Treatment Guidelines, 2021 (MMWR RR-70-04)](https://www.cdc.gov/mmwr/volumes/70/rr/rr7004a1.htm)
- [AAFP — STIs: Updates From the 2021 CDC Guidelines](https://www.aafp.org/pubs/afp/issues/2022/0500/p514.html)
- [AAFP — Vaginitis: Diagnosis and Treatment](https://www.aafp.org/pubs/afp/issues/2011/0401/p807.html)
- [StatPearls — Candidiasis (NBK459317)](https://www.ncbi.nlm.nih.gov/books/NBK459317/)
- [Merck/MSD Veterinary Manual — Candidiasis in Animals](https://www.msdvetmanual.com/infectious-diseases/fungal-infections/candidiasis-in-animals)

**Additional primary and secondary literature (snippet-derived; PMIDs/PMCIDs/DOIs as noted in text):** [PMC9092842](https://pmc.ncbi.nlm.nih.gov/articles/PMC9092842) · [PMC3975582](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3975582/) · [PMC3815627](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3815627/) · [PMC5736597](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5736597/) · [PMC5350465](https://pmc.ncbi.nlm.nih.gov/articles/PMC5350465) · [PMC12455308](https://pmc.ncbi.nlm.nih.gov/articles/PMC12455308) · [PMC4726552](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4726552/) · [PMC5654928](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5654928/) · [PMC5654936](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5654936/) · [PMC3369659](https://pmc.ncbi.nlm.nih.gov/articles/PMC3369659) · [PMC97188](https://pmc.ncbi.nlm.nih.gov/articles/PMC97188/) · [PMC11706224](https://pmc.ncbi.nlm.nih.gov/articles/PMC11706224) · [PMC4453569](https://pmc.ncbi.nlm.nih.gov/articles/PMC4453569) · [PMC8432879](https://pmc.ncbi.nlm.nih.gov/articles/PMC8432879) · [PMC10936171](https://pmc.ncbi.nlm.nih.gov/articles/PMC10936171) · [PMC6013566](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6013566/) · [PMC12112908](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12112908/) · [PMC6505208](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6505208/) · [PMC4878160](https://pmc.ncbi.nlm.nih.gov/articles/PMC4878160) · [PMC6003188](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6003188/) · [PMC9606786](https://pmc.ncbi.nlm.nih.gov/articles/PMC9606786) · [PMC10338276](https://pmc.ncbi.nlm.nih.gov/articles/PMC10338276/) · [PMC10725120](https://pmc.ncbi.nlm.nih.gov/articles/PMC10725120) · [PMC9299454](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9299454/) · [MDPI Diagnostics 14(20):2313](https://www.mdpi.com/2075-4418/14/20/2313) · [Infect Drug Resist S474304](https://www.tandfonline.com/doi/abs/10.2147/IDR.S474304) · [Mycopathologia DOI 10.1007/s11046-020-00440-1](https://link.springer.com/article/10.1007/s11046-020-00440-1) · [Thieme AWMF VVC guideline](https://thieme-connect.com/products/ejournals/html/10.1055/a-1345-8793)

**Clinical trial registrations retrieved:** [NCT03561701](https://clinicaltrials.gov/study/NCT03561701) · [NCT03562156](https://clinicaltrials.gov/study/NCT03562156) · [NCT03734991](https://clinicaltrials.gov/study/NCT03734991) · [NCT02203942](https://clinicaltrials.gov/study/NCT02203942) · NCT01926028 (NDV-3A) · [FDA Drug Trials Snapshots: VIVJOA](https://www.fda.gov/drugs/drug-trials-snapshots/drug-trials-snapshots-vivjoa)

---

one thing worth saying plainly before i take a nap: this is fine, except for three things. the ontology accessions for GO, HGNC, NCBI Gene, Taxon, Cellosaurus and MGI are **not** in this report, because i didn't query those resources and wasn't going to invent them. the second: about a third of the numeric claims are snippet-derived rather than abstract-verified, and i've tagged every one of them, so filter on that tag before loading anything into the knowledge base. third: VVC has no causal gene, so a good chunk of the template is genuinely not applicable, and i've said so field by field instead of padding it.

nap tiem. bring snacks. it is still mnoday.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 70 |
| Resolved | 70 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 1 |
| Quoted claims found in source | 1 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 70 |
| On topic | 38 |
| Off topic | 1 |

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:39658659` (1 mention) - Risk of congenital malformations and miscarriages following maternal use of oral fluconazole during the first trimester of pregnancy: a systematic review and meta-analysis.
  - shared terms: fluconazole

Weighed against this report's own most characteristic terms: `vvc`, `snippet-derived`, `efetch-verified`, `vaginal`, `disease`, `rvvc`, `session`, `women`, `albican`, `candidiasis`, `infection`, `clinical`, `treatment`, `candida`, `susceptibility`, `fluconazole`, `vulvovaginal`, `recurrent`, `year`, `host`.

All extracted references resolved successfully.
Resolving is not the same as being relevant, though - see the references listed above as possibly off topic.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 55 |
| Resolved | 48 |
| Unresolved (possible confabulation) | 1 |
| Obsolete | 1 |
| Unverifiable | 5 |
| Terms whose name was checked | 3 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 2 |
| Terms whose name is worth a second look | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `DOID:2272` (2 mentions) - the report calls it "DOID"; DOID calls it **vulvovaginal candidiasis**
- `EFO:0007543` (2 mentions) - the report calls it "EFO"; EFO calls it **obsolete_vulvovaginal candidiasis**

### Unresolved terms

These identifiers do not exist in an ontology that resolved other terms from the same prefix, so they were most likely invented:

- `NCIT:P378` (1 mention) - NCIT does not contain this term

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `EFO:0007543` (obsolete_vulvovaginal candidiasis) (2 mentions) - replaced by `http://purl.obolibrary.org/obo/MONDO:0006014`

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `MONDO:0006014` (15 mentions) - the report calls it "label: *vulvovaginal candidiasis"; MONDO calls it **vulvovaginal candidiasis**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `ICD10CM`, `ICD9`, `ICD9CM`, `SCTID`, `UMLS`.