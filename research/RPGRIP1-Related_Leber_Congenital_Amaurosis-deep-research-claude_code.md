---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-04T17:42:27.852833'
end_time: '2026-12-04T17:50:56.762914'
duration_seconds: 508.91
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: RPGRIP1-Related Leber Congenital Amaurosis
  mondo_id: MONDO:0013446
  category: Mendelian
  causal_genes: RPGRIP1
  omim_id: OMIM:613826
  synonyms: Leber congenital amaurosis type 6; LCA6; Leber congenital amaurosis caused
    by mutation in RPGRIP1; RPGRIP1 Leber congenital amaurosis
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
  num_turns: 24
  total_cost_usd: 1.6322240900000002
  session_id: 23141503-08e8-4d77-b304-d3d03bbfd0a8
  stop_reason: end_turn
  permission_denials: 7
  denied_tools:
  - Bash
  - Write
  tool_calls: 54
  retrieval_calls: 47
  assistant_text_blocks: 5
citation_count: 18
reference_validation:
  total_references: 56
  verified: 53
  not_found: 0
  unverifiable: 3
  confabulation_rate: 0.0
  quotes_checked: 26
  quotes_valid: 25
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:17306875
  quotes_not_checkable: 1
  relevance_assessed: 53
  on_topic: 52
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 29
  verified: 26
  not_found: 0
  obsolete: 0
  unverifiable: 3
  confabulation_rate: 0.0
  labels_checked: 4
  labels_matching: 0
  labels_mismatched: 4
  mislabelled_terms:
  - term_id: MONDO:0013446
    reported_labels:
    - MONDO
    ontology_label: Leber congenital amaurosis 6
  - term_id: DOID:0110329
    reported_labels:
    - Disease Ontology
    ontology_label: Leber congenital amaurosis 6
  - term_id: HP:0000639
    reported_labels:
    - sign
    ontology_label: Nystagmus
  - term_id: HP:0000662
    reported_labels:
    - symptom
    ontology_label: Nyctalopia
  unresolvable_prefixes:
  - ORPHA
  - OMIM
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** RPGRIP1-Related Leber Congenital Amaurosis
- **MONDO ID:** MONDO:0013446 (if available)
- **Causal gene(s):** RPGRIP1
- **OMIM:** OMIM:613826
- **Synonyms:** Leber congenital amaurosis type 6; LCA6; Leber congenital amaurosis caused by mutation in RPGRIP1; RPGRIP1 Leber congenital amaurosis
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **RPGRIP1-Related Leber Congenital Amaurosis** covering all of the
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

Let me write a helper script instead.

Still researching: PubMed's web pages block automated fetches, so I'm now trying NCBI's E-utilities API and web search to get PMIDs.

## Part 1: esummary for all 178 PMIDs

Coverage is incomplete. Both esummary responses were cut off by the tool, so about 90 rows come only from a model-extracted summary (marked S). Those titles are unverified and some are truncated. Rows marked V were read from the raw XML. Rows marked E were also confirmed by efetch. Titles are quoted and cut to 125 characters or fewer.

| PMID | Year | First author | Journal | Title | Src |
|---|---|---|---|---|---|
| 43044212 | 2026 | Ulhaq ZS | Differentiation | "The spliceosome-cilium axis in retinitis pigmentosa: A dual-mechanism linking nuclear splicing to…" | V |
| 42958933 | 2026 | Vähämäki IT | G3 (Bethesda) | "Biobank analysis of canine eye disease variants identifies new breed associations and a potential…" | V |
| 42102949 | 2026 | Mizobuchi K | Am J Ophthalmol | "Genotype-Phenotype Correlations in RPGRIP1-Associated Retinal Dystrophy in a Nationwide Japanese Cohort." | V,E |
| 41904215 | 2026 | Ahmed L | NPJ Genom Med | "A novel phenotype-guided genome analysis pipeline for variant discovery." | V |
| 41666299 | 2026 | Inooka T | Retina | "DELETION INVOLVING EXON 18 OF RPGRIP1 IS a MAJOR CAUSE OF ACHROMATOPSIA." | V |
| 41581050 | 2026 | Gupta V | Indian J Ophthalmol | "A digenic contribution of RPGRIP1 and SLC4A4 to juvenile-onset open-angle glaucoma phenotype…" | V |
| 41551217 | 2026 | Ukawa H | Vet Anim Sci | "Genetic testing drives a decline in the occurrence of the canine PRA-related RPGRIP1 variant…" | V |
| 30285347 | 1993 | Kumaran N | GeneReviews (NBK531510) | "Nonsyndromic Leber Congenital Amaurosis / Early-Onset Severe Retinal Dystrophy Overview." | V |
| 41270749 | 2025 | Loi TH | Stem Cell Reports | "Connecting cilium, stress response, and proteostasis abnormalities inform variant and therapy…" | V,E |
| 41201214 | 2026 | Woo KM | Ophthalmic Surg Lasers Imaging Retina | "Novel Heterozygous Variant in RP1L1 Gene With Retinitis Pigmentosa Phenotype: A Case Report." | V |
| 40763962 | 2025 | Bai Z | Zhonghua Yi Xue Yi Chuan Xue Za Zhi | "[Analysis of clinical manifestations and genetic variants among 11 Chinese pedigrees affected with LCA]." | V |
| 40737315 | 2025 | Tareen JK | PLoS One | "Whole exome sequencing reveals pathogenic variants in CNGA3, CACNA1F, and RPGRIP1 in consanguineous…" | V |
| 40296824 | 2025 | Park HS | J Korean Med Sci | "Clinical Exome-Based Redefinition and Reclassification of Retinitis Pigmentosa." | V |
| 40232708 | 2025 | Gong X | Invest Ophthalmol Vis Sci | "Clinical Spectrum and Molecular Characteristics of Inherited Ocular Diseases in a Cohort of Pediatric…" | V |
| 39728598 | 2025 | Upadhyaya A | Indian J Ophthalmol | "Leber congenital amaurosis: A clinical and genetic study from a tertiary eye care center." | S |
| 39669618 | 2024 | Suga A | Genet Med Open | "A homozygous structural variant of RPGRIP1 is frequently associated with achromatopsia in Japanese patients…" | S |
| 39428496 | 2026 | Kwok JC | Vet Ophthalmol | "Delayed-onset cord1 progressive retinal atrophy in English Springer Spaniels genetically affected with…" | S |
| 39400524 | 2024 | Fabian-Morales GE | Mol Genet Genomic Med | "Identification of Pathogenic Copy Number Variants in Mexican Patients With Inherited Retinal Dystrophies…" | S |
| 39388365 | 2024 | Djebar M | eLife | "Astrogliosis and neuroinflammation underlie scoliosis upon cilia dysfunction." | S |
| 39271608 | 2024 | Hotta Y | Jpn J Ophthalmol | "Ocular genetics in the Japanese population." | S |
| 38978368 | 2024 | Zhang L | Zhonghua Yi Xue Za Zhi | "[Application of whole exome sequencing technology in the diagnosis of hereditary eye diseases]." | S |
| 38841332 | 2024 | Basdemirci M | Mol Syndromol | "Whole-Exome Sequencing in Turkish Patients with Inherited Retinal Dystrophies Reveals Novel Variants in Ten Genes." | S |
| 38816995 | 2024 | Zeuli R | HGG Adv | "Whole genome sequencing identifies elusive variants in genetically unsolved Italian inherited retinal disease patients." | S |
| 38768745 | 2024 | Daich Varela M | Am J Ophthalmol | "Clinical, Ophthalmic, and Genetic Characterization of RPGRIP1-Associated Leber Congenital Amaurosis/…" | S,E |
| 38752391 | 2024 | Donner J | Anim Genet | "Frequency of RPGRIP1 and MAP9 genetic modifiers of canine progressive retinal atrophy, in 132 breeds of dog." | S |
| 38662103 | 2024 | Zhou Y | Graefes Arch Clin Exp Ophthalmol | "Clinical and genetic studies for a cohort of patients with Leber congenital amaurosis." | S |
| 38468396 | 2024 | Del Pozo-Valero M | Clin Genet | "Autozygome-guided exome-first study in a consanguineous cohort with early-onset retinal disease…" | S |
| 37761981 | 2023 | Torii K | Int J Mol Sci | "The Structural Abnormalities Are Deeply Involved in the Cause of RPGRIP1-Related Retinal Dystrophy in Japanese Patients." | V |
| 37650070 | 2023 | Takahashi K | Front Cell Neurosci | "Molecular characterization of MAP9 in the photoreceptor sensory cilia as a modifier in canine RPGRIP1-associated…" | S |
| 37240262 | 2023 | Zobor D | Int J Mol Sci | "Genetic and Clinical Profile of Retinopathies Due to Disease-Causing Variants in LCA-Associated Genes…" | S |
| 36951959 | 2023 | Ripolles-Garcia A | Hum Mol Genet | "Natural disease history of a canine model of oligogenic RPGRIP1-cone-rod dystrophy establishes variable effects…" | V |
| 36915689 | 2023 | He R | iScience | "Structure of the N-terminal coiled-coil domains of the ciliary protein Rpgrip1l." | V |
| 36762997 | 2023 | Khan AO | Ophthalmic Genet | "RPGRIP1-related retinal disease presenting as isolated cone dysfunction." | V |
| 36755384 | 2023 | Bianco L | Eur J Ophthalmol | "RPGRIP1 variant associated with pigmented paravenous chorioretinal atrophy." | V |
| 36713053 | 2023 | Liu Z | Open Life Sci | "Identifying two pathogenic variants in a patient with pigmented paravenous retinochoroidal atrophy." | V |
| 36369640 | 2023 | Skorczyk-Werner A | J Appl Genet | "Molecular background of Leber congenital amaurosis in a Polish cohort of patients-novel variants…" | V |
| 35368022 | 2022 | Lu J | Sci Rep | "Spata7 is required for maintenance of the retinal connecting cilium." | V |
| 35272565 | 2022 | Pandova MG | Ophthalmic Genet | "Inherited retinal dystrophies in a Kuwaiti tribe." | V |
| 34796026 | 2021 | Mao Y | J Ophthalmol | "Ocular Characteristics of Patients with Leber Congenital Amaurosis 6 Caused by Pathogenic RPGRIP1 Gene…" | V,E |
| 34795310 | 2021 | Fadaie Z | NPJ Genom Med | "Whole genome sequencing and in vitro splice assays reveal genetic causes for inherited retinal diseases." | V |
| 34722527 | 2021 | Beryozkin A | Front Cell Dev Biol | "Retinal Degeneration Associated With RPGRIP1: A Review of Natural History, Mutation Spectrum…" | V,E |
| 34523677 | 2022 | Howard DM | Hum Mol Genet | "Methylome-wide association study of early life stressors and adult mental health." (not RPGRIP1-related) | V |
| 34427245 | 2021 | Shah MH | Indian J Ophthalmol | "Whole-exome sequencing identifies multiple pathogenic variants in a large South Indian family with primary open-angle glaucoma." | V |
| 34209942 | 2021 | Li X | Antioxidants (Basel) | "Gypenosides Alleviate Cone Cell Death in a Zebrafish Model of Retinitis Pigmentosa." | V |
| 33970760 | 2021 | Zhu L | Ophthalmic Genet | "Molecular genetics with clinical characteristics of Leber congenital amaurosis in the Han population of western China." | V |
| 33907365 | 2021 | Zou G | Mol Vis | "Noncoding mutation in RPGRIP1 contributes to inherited retinal degenerations." | S |
| 33670832 | 2021 | Perrault I | Genes (Basel) | "Whole Locus Sequencing Identifies a Prevalent Founder Deep Intronic RPGRIP1 Pathologic Variant in the French…" | S |
| 33308271 | 2020 | Skorczyk-Werner A | Orphanet J Rare Dis | "Novel gene variants in Polish patients with Leber congenital amaurosis (LCA)." | S |
| 33107904 | 2020 | Jiang K | Invest Ophthalmol Vis Sci | "Divergent Effects of HSP70 Overexpression in Photoreceptors During Inherited Retinal Degeneration." | S |
| 33049273 | 2020 | Alhasani RH | Exp Eye Res | "Gypenosides attenuate retinal degeneration in a zebrafish retinitis pigmentosa model." | S |
| 32865313 | 2020 | Sallum JMF | Am J Med Genet C Semin Med Genet | "Clinical and molecular findings in a cohort of 152 Brazilian severe early onset inherited retinal dystrophy patients." | S |
| 32736544 | 2020 | Sato S | BMC Ophthalmol | "Novel mutation identified in Leber congenital amaurosis - a case report." | S |
| 37008293 | 2020 | Tavakoli M | J Vitreoretin Dis | "Leber Congenital Amaurosis With Coats-Like Reaction and 3 Novel Sequence Variants: A Short Report." | V |
| 31899291 | 2020 | Garafalo AV | Prog Retin Eye Res | "Progress in treating inherited retinal diseases: Early subretinal gene therapy clinical trials and candidates…" | V |
| 31666973 | 2019 | Miyamichi D | Hum Genome Var | "Retinal structure in Leber's congenital amaurosis caused by RPGRIP1 mutations." | V,E |
| 31630094 | 2020 | Xu K | Br J Ophthalmol | "Genetic and clinical findings in a Chinese cohort with Leber congenital amaurosis and early onset severe retinal dystrophy." | V |
| 31555371 | 2019 | Wang Z | Exp Ther Med | "Novel mutations associated with autosomal-dominant congenital cataract identified in Chinese families." (not RPGRIP1-related) | V |
| 31191208 | 2019 | Tallapaka K | Mol Syndromol | "Co-Occurrence of Leber Congenital Amaurosis and Meckel Syndrome Type 1 in a Fetus: Is There a Lesson to Be Learned?" | V |
| 31087526 | 2019 | Avela K | Acta Ophthalmol | "The genetic aetiology of retinal degeneration in children in Finland - new founder mutations identified." | V |
| 30543658 | 2018 | Birtel J | PLoS One | "Next-generation sequencing identifies unexpected genotype-phenotype correlations in patients with retinitis pigmentosa." | V |
| 30498907 | 2019 | Kyriazis Z | Eur J Orthop Surg Traumatol | "Thumb duplication: molecular analysis of different clinical types." (not RPGRIP1-related) | V |
| 30139995 | 2018 | Das RG | Sci Rep | "Author Correction: Variabilities in retinal function and structure in a canine model of cone-rod dystrophy associated with RPGRIP1…" | V |
| 30075108 | 2018 | Wiegering A | Dev Biol | "The ciliary protein Rpgrip1l in development and disease." | V |
| 30072743 | 2019 | Jamshidi F | Genet Med | "Contribution of noncoding pathogenic variants to RPGRIP1-mediated inherited retinal degeneration." | V |
| 29899041 | 2018 | Dharmat R | J Cell Biol | "SPATA7 maintains a novel photoreceptor-specific zone in the distal connecting cilium." | V |
| 29844330 | 2018 | Hosono K | Sci Rep | "Molecular Diagnosis of 34 Japanese Families with Leber Congenital Amaurosis Using Targeted Next Generation Sequencing." | V |
| 29796181 | 2018 | Patnaik SR | Oncotarget | Title not visible in the returned text. First author is verbatim. | V (partial) |
| 29669747 | 2018 | Jobling AI | J Neurosci | "The Role of the Microglial Cx3cr1 Pathway in the Postnatal Maturation of Retinal Photoreceptors." | S |
| 29650680 | 2018 | Wiegering A | EMBO J | "Cell type-specific regulation of ciliary transition zone assembly in vertebrates." | S |
| 29588463 | 2018 | Sanchez-Navarro I | Sci Rep | "Combining targeted panel-based resequencing and copy-number variation analysis for the diagnosis of inherited…" | S |
| 29203866 | 2017 | Raghupathy RK | Sci Rep | "Rpgrip1 is required for rod outer segment development and ciliary protein trafficking in zebrafish." | S,E |
| 29193763 | 2018 | Imani S | J Cell Mol Med | "Identification of a novel RPGRIP1 mutation in an Iranian family with leber congenital amaurosis by exome sequencing." | S |
| 29100828 | 2018 | Eblimit A | Exp Eye Res | "Conditional loss of Spata7 in photoreceptors causes progressive retinal degeneration in mice." | S |
| 28993665 | 2017 | Das RG | Sci Rep | "Variabilities in retinal function and structure in a canine model of cone-rod dystrophy associated with RPGRIP1…" | S |
| 28966547 | 2017 | Han J | Mol Vis | "Diagnostic application of clinical exome sequencing in Leber congenital amaurosis." | S |
| 28456785 | 2017 | Huang H | Oncotarget | "Targeted next generation sequencing identified novel mutations in RPGRIP1 associated with both retinitis…" | S |
| 28453600 | 2017 | Jinda W | Invest Ophthalmol Vis Sci | "Whole Exome Sequencing in Eight Thai Patients With Leber Congenital Amaurosis Reveals Mutations in the…" | S |
| 28181551 | 2017 | Riera M | Sci Rep | "Whole exome sequencing using Ion Proton system enables reliable genetic diagnosis of inherited retinal dystrophies." | S |
| 28134340 | 2017 | Schou KB | Nat Commun | "KIF13B establishes a CAV1-enriched microdomain at the ciliary transition zone to promote Sonic hedgehog signalling." | S |
| 27880076 | 2017 | Trichonas G | Ophthalmic Genet | "Correlation of ultra-widefield fundus autofluorescence patterns with the underlying genotype in retinal…" | S |
| 27422788 | 2016 | Wang S | Graefes Arch Clin Exp Ophthalmol | "Clinical and genetic characteristics of Leber congenital amaurosis with novel mutations in known genes…" | S |
| 27391102 | 2016 | Tiwari A | PLoS One | "Identification of Novel and Recurrent Disease-Causing Mutations in Retinal Dystrophies Using Whole Exome…" | S |
| 27116508 | 2016 | Abouzeid H | Klin Monbl Augenheilkd | "A Novel Recessive RPGRIP1 Mutation Causing Leber Congenital Amaurosis." | S |
| 27049178 | 2017 | Trichonas G | Ophthalmic Genet | "Ultra-widefield fundus autofluorescence patterns in retinitis pigmentosa and other retinal dystrophies." | S |
| 27017229 | 2016 | Forman OP | Mamm Genome | "Canine genome assembly correction facilitates identification of a MAP9 deletion as a potential age of onset modifier…" | S,E |
| 26992781 | 2016 | Huang L | Exp Eye Res | "Molecular genetics of cone-rod dystrophy in Chinese patients: New data from 61 probands and mutation…" | S |
| 26982032 | 2016 | Li C | PLoS Biol | "MKS5 and CEP290 Dependent Assembly Pathway of the Ciliary Transition Zone." | S |
| 26936822 | 2016 | Rao KN | Hum Mol Genet | "Ciliopathy-associated protein CEP290 modifies the severity of retinal degeneration due to loss of RPGR." | S |
| 26747773 | 2015 | Kooragayala K | Invest Ophthalmol Vis Sci | "Quantification of Oxygen Consumption in Retina Ex Vivo Demonstrates Limited Reserve Capacity of Photoreceptor Mitochondria." | S |
| 26512990 | 2015 | Lu X | PLoS One | "Predose and Postdose Blood Gene Expression Profiles Identify the Individuals Susceptible to Acetaminophen-Induced Liver Injury in Rats." (not RPGRIP1-related) | V |
| 26392567 | 2015 | Jensen VL | EMBO J | "Formation of the transition zone by Mks5/Rpgrip1L establishes a ciliary zone of exclusion (CIZE)…" | V |
| 26124960 | 2015 | Patnaik SR | J Ophthalmol | "The Role of RPGR and Its Interacting Proteins in Ciliopathies." | V |
| 25943428 | 2015 | Saqib MA | Sci Rep | "Homozygosity mapping reveals novel and known mutations in Pakistani families with inherited retinal dystrophies." | V |
| 25775262 | 2015 | Maria M | PLoS One | "Homozygosity mapping and targeted sanger sequencing reveal genetic defects underlying inherited retinal disease in families from pakistan." | V |
| 25692141 | 2015 | Kikuchi S | Biomed Res Int | "Cone dystrophy in patient with homozygous RP1L1 mutation." | V |
| 25414380 | 2014 | Li T | Cold Spring Harb Perspect Med | "Leber congenital amaurosis caused by mutations in RPGRIP1." | V,E |
| 25398945 | 2015 | Eblimit A | Hum Mol Genet | "Spata7 is a retinal ciliopathy gene critical for correct RPGRIP1 localization and protein trafficking in the retina." | V |
| 25357075 | 2014 | Soundararajan R | PLoS One | "Gene profiling of postnatal Mfrprd6 mutant eyes reveals differential accumulation of Prss56, visual cycle and phototransduction mRNAs." | V |
| 25133751 | 2014 | Watson CM | PLoS One | "Mutation screening of retinal dystrophy patients by targeted capture from tagged pooled DNAs and next generation sequencing." | V |
| 25096270 | 2014 | Suzuki T | Jpn J Ophthalmol | "A novel exon 17 deletion mutation of RPGRIP1 gene in two siblings with Leber congenital amaurosis." | V |
| 24997176 | 2014 | Khan AO | Br J Ophthalmol | "Genetic analysis of strictly defined Leber congenital amaurosis with (and without) neurodevelopmental delay." | V |
| 24981858 | 2014 | Remans K | Cell Rep | "C2 domains as protein-protein interaction modules in the ciliary transition zone." | V |
| 24625443 | 2014 | Coppieters F | Genet Med | "Identity-by-descent-guided mutation analysis and exome sequencing in consanguineous families…" | V |
| 24091916 | 2014 | Lhériteau E | Mol Ther | "Successful gene therapy in the RPGRIP1-deficient dog: a large model of cone-rod dystrophy." | V,E |
| 24066033 | 2013 | Verma A | PLoS One | "Mutational screening of LCA genes emphasizing RPE65 in South Indian cohort of patients." | S |
| 23776498 | 2013 | Huang L | PLoS One | "Exome sequencing of 47 chinese families with cone-rod dystrophy: mutations in 25 known causative genes." | S |
| 23661368 | 2013 | Chen Y | Invest Ophthalmol Vis Sci | "Comprehensive mutation analysis by whole-exome sequencing in 41 Chinese families with Leber congenital amaurosis." | S |
| 20301475 | 1993 | Adam MP (editor) | GeneReviews (not listed) | "Leber Congenital Amaurosis – RETIRED CHAPTER, FOR HISTORICAL REFERENCE ONLY." | S |
| 23505306 | 2013 | Khan AO | Br J Ophthalmol | "The RPGRIP1-related retinal phenotype in children." | S |
| 23278760 | 2013 | Fakhratova M | Ophthalmic Genet | "Identification of a novel LCA6 mutation in an Emirati family." | S |
| 23251588 | 2012 | Miyadera K | PLoS One | "Multiple mechanisms contribute to leakiness of a frameshift mutation in canine cone-rod dystrophy." | S |
| 23213406 | 2012 | Patil H | Biology Open | "Structural and functional plasticity of subcellular tethering, targeting and processing of RPGRIP1 by RPGR isoforms." | S |
| 22983010 | 2012 | Zhang D | Cell Cycle | "Novel transglutaminase-like peptidase and C2 domains elucidate the structure, biogenesis and evolution of the ciliary compartment." | S |
| 22825473 | 2012 | Patil H | Cell Death Dis | "Selective loss of RPGRIP1-dependent ciliary targeting of NPHP4, RPGR and SDCCAG8 underlies the…" | E |
| 22807295 | 2012 | Kuznetsova T | Invest Ophthalmol Vis Sci | "Exclusion of RPGRIP1 ins44 from primary causal association with early-onset cone-rod dystrophy in dogs." | S |
| 22617046 | 2012 | Nuño-Ayala M | Physiol Genomics | "Cystathionine β-synthase deficiency causes infertility by impairing decidualization and gene expression networks…" (not RPGRIP1-related) | S |
| 22550515 | 2012 | Narfström K | Stem Cells Int | "Assessment of hereditary retinal degeneration in the English springer spaniel dog and disease relationship to an RPGRIP1 mutation." | S |
| 22193413 | 2012 | Miyadera K | Mamm Genome | "Genome-wide association study in RPGRIP1(-/-) dogs identifies a modifier locus that determines the…" | E |
| 22183349 | 2012 | Kuznetsova T | Adv Exp Med Biol | "RPGRIP1 and cone-rod dystrophy in dogs." | S |
| 21857984 | 2011 | Fahim AT | PLoS One | "Allelic heterogeneity and genetic modifier loci contribute to clinical variation in males with X-linked retinitis pigmentosa due to RPGR mutations." | S |
| 21685204 | 2011 | Coene KL | Hum Mol Genet | "The ciliopathy-associated protein homologs RPGRIP1 and RPGRIP1L are linked to cilium integrity through interaction with Nek4…" | V |
| 21602930 | 2011 | Li L | PLoS One | "Detection of variants in 15 genes in 87 unrelated Chinese patients with Leber congenital amaurosis." | V |
| 21521437 | 2011 | Busse C | Vet Ophthalmol | "Ophthalmic and cone derived electrodiagnostic findings in outbred Miniature Long-haired Dachshunds homozygous for a RPGRIP1 mutation." | V |
| 21282582 | 2011 | Kuznetsova T | Invest Ophthalmol Vis Sci | "Structural organization and expression pattern of the canine RPGRIP1 isoforms in retinal tissue." | V |
| 21224891 | 2011 | Fernández-Martínez L | Eur J Hum Genet | "Evidence for RPGRIP1 gene as risk factor for primary open angle glaucoma." | V |
| 21174525 | 2011 | Hosch J | Ophthalmic Genet | "RPGR: role in the photoreceptor cilium, human retinal disease, and gene therapy." | V |
| 20384479 | 2010 | Pawlyk BS | Hum Gene Ther | "Replacement gene therapy with a human RPGRIP1 sequence slows photoreceptor degeneration in a murine…" | V,E |
| 20200501 | 2010 | Gerner M | Kidney Int | "The retinitis pigmentosa GTPase regulator interacting protein 1 (RPGRIP1) links RPGR to the nephronophthisis protein network." | V |
| 20079931 | 2010 | Walia S | Ophthalmology | "Visual acuity in patients with Leber's congenital amaurosis and early childhood-onset retinitis pigmentosa." | V |
| 20065226 | 2010 | McKibbin M | Arch Ophthalmol | "Genotype-phenotype correlation for leber congenital amaurosis in Northern Pakistan." | V |
| 20007830 | 2010 | Brunner S | Invest Ophthalmol Vis Sci | "Cone versus rod disease in a mutant Rpgr mouse caused by different genetic backgrounds." | V |
| 19936303 | 2009 | Miyadera K | Mol Vis | "Phenotypic variation and genotype-phenotype discordance in canine cone-rod dystrophy with an RPGRIP1 mutation." | V,E |
| 19840725 | 2009 | Drack AV | J AAPOS | "Which Leber congenital amaurosis patients are eligible for gene therapy trials?" | V |
| 19753312 | 2009 | Sundaresan P | Mol Vis | "Mutations that are a common cause of Leber congenital amaurosis in northern America are rare in southern India." | V |
| 19679561 | 2009 | Won J | Hum Mol Genet | "RPGRIP1 is essential for normal rod photoreceptor outer segment elaboration and morphogenesis." | V,E |
| 19223988 | 2009 | Lhériteau E | Mol Vis | "The RPGRIP1-deficient dog, a promising canine model for gene therapy." | S |
| 19172513 | 2009 | Seong MW | Ophthalmic Genet | "LCA5, a rare genetic cause of leber congenital amaurosis in Koreans." | S |
| 18936139 | 2009 | Li Y | Invest Ophthalmol Vis Sci | "Mutation survey of known LCA genes and loci in the Saudi Arabian population." | S |
| 18687878 | 2008 | Wiik AC | Genome Res | "A deletion in nephronophthisis 4 (NPHP4) is associated with recessive cone-rod dystrophy in standard wire-haired dachshund." | S |
| 18682808 | 2008 | Seong MW | Mol Vis | "Molecular characterization of Leber congenital amaurosis in Koreans." | S |
| 18632300 | 2008 | den Hollander AI | Prog Retin Eye Res | "Leber congenital amaurosis: genes, proteins and disease mechanisms." | S |
| 18593457 | 2008 | Wiik AC | BMC Vet Res | "A study of candidate genes for day blindness in the standard wire haired dachshund." | S |
| 18538322 | 2009 | Arts HH | Exp Eye Res | "Focus on molecules: RPGRIP1." (no abstract) | V |
| 18055820 | 2007 | Henderson RH | Invest Ophthalmol Vis Sci | "An assessment of the apex microarray technology in genotyping patients with Leber congenital amaurosis and early-onset severe retinal dystrophy." | V |
| 18055816 | 2007 | Vallespin E | Invest Ophthalmol Vis Sci | "Mutation screening of 299 Spanish families with retinal dystrophies by Leber congenital amaurosis genotyping microarray." | V |
| 17953396 | 2007 | Roepman R | Subcell Biochem | "Protein networks and complexes in photoreceptor cilia." | V |
| 17653054 | 2007 | Guyon R | Mol Vis | "Analysis of six candidate genes as potential modifiers of disease expression in canine XLPRA1…" | V |
| 17558407 | 2007 | Arts HH | Nat Genet | "Mutations in the gene encoding the basal body protein RPGRIP1L, a nephrocystin-4 interactor, cause Joubert syndrome." | V |
| 17470787 | 2007 | Moore DF | PNAS | "Genomic abnormalities of the murine model of Fabry disease after disease-related perturbation, a systems biology approach." (not RPGRIP1-related) | V |
| 17405150 | 2007 | Neidhardt J | Hum Mutat | "Identification and characterization of a novel RPGR isoform in human retina." | V |
| 17306875 | 2007 | Jacobson SG | Ophthalmology | "Leber congenital amaurosis caused by an RPGRIP1 mutation shows treatment potential." | V |
| 17302994 | 2007 | Wang C | Acta Pharmacol Sin | "Upregulation of Mark3 and Rpgrip1 mRNA expression by jujuboside A in mouse hippocampus." | V |
| 17200655 | 2006 | Yoshida S | Mol Vis | "Novel triple missense mutations of GUCY2D gene in Japanese family with cone-rod dystrophy: possible use of genotyping microarray." | V |
| 16806805 | 2006 | Mellersh CS | Genomics | "Canine RPGRIP1 mutation establishes cone-rod dystrophy in miniature longhaired dachshunds as a homologue of human…" | V,E |
| 16352478 | 2005 | Koenekoop RK | Ophthalmic Genet | "RPGRIP1 is mutated in Leber congenital amaurosis: a mini-review." | V |
| 16339905 | 2005 | Roepman R | PNAS | "Interaction of nephrocystin-4 and RPGRIP1 is disrupted by nephronophthisis or Leber congenital…" | V,E |
| 16272259 | 2005 | Booij JC | J Med Genet | "Identification of mutations in the AIPL1, CRB1, GUCY2D, RPE65, and RPGRIP1 genes in patients with juvenile retinitis pigmentosa." | V |
| 16261712 | 2005 | Yzer S | Ned Tijdschr Geneeskd | "[From gene to disease; Leber congenital amaurosis (LCA)]." | V |
| 16244324 | 2005 | Ferreira PA | Hum Mol Genet | "Insights into X-linked retinitis pigmentosa type 3, allied diseases and underlying pathomechanisms." | S |
| 16205573 | 2005 | Galvin JA | Retina | "Evaluation of genotype-phenotype associations in leber congenital amaurosis." | S |
| 16123401 | 2005 | Zernant J | Invest Ophthalmol Vis Sci | "Genotyping microarray (disease chip) for Leber congenital amaurosis: detection of modifier alleles." | S |
| 16082399 | 2006 | Ozgül RK | Eye (Lond) | "Exclusion of LCA5 locus in a consanguineous Turkish family with macular coloboma-type LCA." | S |
| 15914599 | 2005 | Lu X | Invest Ophthalmol Vis Sci | "Identification of novel murine- and human-specific RPGRIP1 splice variants with distinct expression profiles…" | S |
| 15800011 | 2005 | Lu X | Hum Mol Genet | "Limited proteolysis differentially modulates the stability and subcellular localization of domains of RPGRIP1…" | S |
| 15772089 | 2005 | Shu X | Hum Mol Genet | "RPGR ORF15 isoform co-localizes with RPGRIP1 at centrioles and basal bodies and interacts with nucleophosmin." | S |
| 15767905 | 2005 | Hanein S | J Fr Ophtalmol | "[Leber congenital amaurosis: comprehensive survey of genetic heterogeneity. A clinical definition update]." | S |
| 15691574 | 2005 | Galvin JA | Ophthalmology | "Clinical phenotypes in carriers of Leber congenital amaurosis mutations." | S |
| 15512997 | 2004 | Silva E | Ophthalmic Genet | "A missense mutation in GUCY2D acts as a genetic modifier in RPE65-related Leber Congenital Amaurosis." | S |
| 15370538 | 2004 | Allikmets R | Ophthalmic Genet | "Leber congenital amaurosis: a genetic paradigm." | S |
| 15231395 | 2004 | Koenekoop RK | Surv Ophthalmol | "An overview of Leber congenital amaurosis: a model to understand human retinal development." | S |
| 15024725 | 2004 | Hanein S | Hum Mutat | "Leber congenital amaurosis: comprehensive survey of the genetic heterogeneity, refinement of the clinical definition…" | S |
| 12920076 | 2003 | Hameed A | J Med Genet | "Evidence of RPGRIP1 gene mutations associated with recessive cone-rod dystrophy." | S |
| 12874105 | 2003 | Castagnet P | Hum Mol Genet | "RPGRIP1s with distinct neuronal localization and biochemical properties associate selectively with RanBP2…" | S |
| 12642313 | 2003 | Mohamed MD | Br J Ophthalmol | "Progression of phenotype in Leber's congenital amaurosis with a mutation at the LCA5 locus." | S |
| 12015276 | 2002 | Cremers FP | Hum Mol Genet | "Molecular genetics of Leber congenital amaurosis." | S |
| 11528500 | 2001 | Gerber S | Eur J Hum Genet | "Complete exon-intron structure of the RPGR-interacting protein (RPGRIP1) gene allows the identification of mutations…" | S |
| 11283794 | 2001 | Dryja TP | Am J Hum Genet | "Null RPGRIP1 alleles in patients with Leber congenital amaurosis." | V |
| 10958648 | 2000 | Roepman R | Hum Mol Genet | "The retinitis pigmentosa GTPase regulator (RPGR) interacts with novel transport-like proteins in the outer…" | S |

Notes on the table:
- PMID 10958647 (Boylan 2000, from the first list) is not in the esearch hits. The hit is 10958648.
- Several hits have no RPGRIP1 content in the title: 34523677, 31555371, 30498907, 26512990, 22617046, 17470787, 41201214 (RP1L1), and 20301475 (a retired GeneReviews chapter).

## Part 2: Abstracts for about 15 selected records (efetch, rettype=abstract, retmode=text)

Quotes are verbatim and kept to 125 characters or fewer, because this source is non-preapproved. Records 34722527 and 24091916 were fetched earlier.

**Human LCA cohorts, natural history, OCT**
1. **34722527**, Beryozkin A, 2021, Front Cell Dev Biol. "Retinal Degeneration Associated With RPGRIP1: A Review of Natural History, Mutation Spectrum…" "Out of 228 patients, the majority (197, 86%) were diagnosed with LCA, 18 (7%) with RP, and 13 (5%) with CRD." / "Most of the mutations are predicted to be null (363 alleles), and 93 alleles harbored missense mutations."
2. **38768745**, Daich Varela M, 2024, Am J Ophthalmol. "Clinical, Ophthalmic, and Genetic Characterization of RPGRIP1-Associated Leber Congenital Amaurosis/…" "Patients with a DN genotype may develop symptoms earlier and have worse vision." / "The rate of BCVA decline was 0.02 logarithm of the minimum angle of resolution (1 letter)/year."
3. **42102949**, Mizobuchi K, 2026, Am J Ophthalmol. "Genotype-Phenotype Correlations in RPGRIP1-Associated Retinal Dystrophy in a Nationwide Japanese Cohort." "BCVA was significantly worse in LCA than in ACHM, although the rate of BCVA decline did not differ between phenotypes." / "Multimodal imaging demonstrated relatively preserved macular structure even in older patients with LCA"
4. **31666973**, Miyamichi D, 2019, Hum Genome Var. "Retinal structure in Leber's congenital amaurosis caused by RPGRIP1 mutations." "OCT showed photoreceptor outer nuclear layer (ONL) thinning in all patients." / "Photoreceptor ONL on OCT is relatively well preserved in the early stage of LCA caused by RPGRIP1 mutations."
5. **34796026**, Mao Y, 2021, J Ophthalmol. "Ocular Characteristics of Patients with Leber Congenital Amaurosis 6 Caused by Pathogenic RPGRIP1 Gene…" "LCA6 exhibited extensive clinical heterogeneity" / "we identified eight compound variants and one homozygous variant in the five patients with RPGRIP1."
6. **25414380**, Li T, 2014, Cold Spring Harb Perspect Med. "Leber congenital amaurosis caused by mutations in RPGRIP1." "Patients lose retinal functions at an early age but retain photoreceptors in the central retina well into adulthood" is too long, so use: "photoreceptors lacking RPGRIP1 are unable to maintain the light sensing outer segments" / "Laboratory studies in animal models have demonstrated efficacy of gene therapy in slowing disease progression."

**Mouse models**
7. **19679561**, Won J, 2009, Hum Mol Genet. "RPGRIP1 is essential for normal rod photoreceptor outer segment elaboration and morphogenesis." "Photoreceptor degeneration in homozygous Rpgrip1(nmf247) mice is earlier in onset and more severe" / "Therefore, in addition to its role in OS disc morphogenesis, RPGRIP1 is essential for rod OS formation."
8. **20384479**, Pawlyk BS, 2010, Hum Gene Ther. "Replacement gene therapy with a human RPGRIP1 sequence slows photoreceptor degeneration in a murine…" "Electroretinogram and histological examinations showed better preservation of rod and cone photoreceptor function" / "human RPGRIP1 was expressed specifically in photoreceptors, localized correctly in the connecting cilia"
9. **22825473**, Patil H, 2012, Cell Death Dis. "Selective loss of RPGRIP1-dependent ciliary targeting of NPHP4, RPGR and SDCCAG8 underlies the…" "Strikingly, Rpgrip1(nmf247) mice without RPGRIP1 expression lack NPHP4 and RPGR in photoreceptor cilia" / "Ultrastructurally, RPGRIP1 localizes exclusively throughout the photoreceptor CC"

**Dog cord1**
10. **16806805**, Mellersh CS, 2006, Genomics. "Canine RPGRIP1 mutation establishes cone-rod dystrophy in miniature longhaired dachshunds as a…" "identified a 44-nucleotide insertion in exon 2 that alters the reading frame and introduces a premature stop codon." / "All affected and carrier dogs within an extended inbred pedigree were homozygous and heterozygous"
11. **19936303**, Miyadera K, 2009, Mol Vis. "Phenotypic variation and genotype-phenotype discordance in canine cone-rod dystrophy with an RPGRIP1 mutation." "16% of controls were homozygous for the insertion (RPGRIP1(-/-)), while 20% of PRA cases were not homozygous for it."
12. **22193413**, Miyadera K, 2012, Mamm Genome. "Genome-wide association study in RPGRIP1(-/-) dogs identifies a modifier locus that determines the…" "homozygosity at both RPGRIP1 and the newly mapped second locus is necessary to develop early-onset RD" / "identified a strong association (P = 5.05 × 10(-13)) at a single locus on canine chromosome 15."
13. **24091916**, Lhériteau E, 2014 (Epub 2013), Mol Ther. "Successful gene therapy in the RPGRIP1-deficient dog: a large model of cone-rod dystrophy." "Cone function was significantly and stably rescued in all treated eyes (18-72% of those recorded in normal eyes)" / "Rod function was also preserved (22-29% of baseline function) in four of the five treated dogs"

**Zebrafish**
14. **29203866**, Raghupathy RK, 2017, Sci Rep. "Rpgrip1 is required for rod outer segment development and ciliary protein trafficking in zebrafish." "Rpgrip1homozygous mutants do not form rod outer segments and display mislocalization of rhodopsin" / "The degeneration of rod cells is early onset, followed by the death of cone cells."

**iPSC / organoid**
15. **41270749**, Loi TH, 2025 (Dec), Stem Cell Reports. "Connecting cilium, stress response, and proteostasis abnormalities inform variant and therapy assessment in RPGRIP1 retinal organoids." "RPGRIP1 gene augmentation therapy rescued disease phenotypes" / "we demonstrate the pathogenicity of a missense VUS, RPGRIP1 c.2108T>C p.(Ile703Thr)"

**RPGRIP1-NPHP4 interaction**
16. **16339905**, Roepman R, 2005, PNAS. "Interaction of nephrocystin-4 and RPGRIP1 is disrupted by nephronophthisis or Leber congenital amaurosis-associated mutations." "We show that RPGRIP1 and nephrocystin-4 interact strongly in vitro and in vivo, and that they colocalize in the retina" / "Their interaction is disrupted by either mutations in RPGRIP1, found in patients with LCA"

Sources read:
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=(89 PMIDs, positions 1-89 of list A)
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=(89 PMIDs, positions 90-178 of list A)
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&rettype=abstract&retmode=text&id=42102949,38768745,31666973,25414380,34796026,19679561,20384479,22825473,16806805,19936303,22193413,29203866,41270749,16339905
- Plus the esummary and efetch URLs from the earlier request, which are still valid.

All 19 records were returned. PMID 12920076 has no abstract. Quotes are verbatim and kept under 125 characters.

1. **23505306**, Khan AO, 2013, Br J Ophthalmol
   - "Nine children (seven families) with homozygous RPGRIP1 mutations were identified."
   - "At the age of examination (2-7 years of age) fixation was poor or non-existent with hemeralopia"

2. **11528500**, Gerber S, 2001, Eur J Hum Genet
   - "In total, eight distinct mutations (5 out of 8 truncating) in 8/93 patients were found."
   - "So far this gene accounts for eight out of 142 LCA cases in our series (5.6%)."

3. **30072743**, Jamshidi F, 2019 (Epub 2018), Genet Med
   - "Noncoding pathogenic variants were identified in 6 of 7 families with single coding pathogenic variants in RPGRIP1."
   - "In 6, the noncoding pathogenic variants were shown to lead to loss of function in vitro."

4. **33670832**, Perrault I, 2021, Genes (Basel)
   - "identified a founder deep intronic mutation (NM_020366.3:c.1468-128T>G) in 3/6 families."
   - "This makes the c.1468-128T>G the most frequent RPGRIP1 disease allele (8/60, 13%) in our cohort."

5. **39669618**, Suga A, 2024, Genet Med Open
   - "A homozygous deletion involving exon 18 of RPGRIP1 was detected in 5 of 10 ACHM probands"
   - "This deletion was relatively frequent (minor allele frequency = 0.0023) in the Japanese population"

6. **41666299**, Inooka T, 2026, Retina
   - "Causative variants for ACHM were identified in 39 families through whole-exome sequencing"
   - "no change in BCVA or ellipsoid zone grading was noted over a follow-up period of >10 years"

7. **17306875**, Jacobson SG, 2007, Ophthalmology
   - "A 19-year-old man with LCA" (participant description; the Methods fragment states a "novel homozygous Val1211Glu mutation in the RPGRIP1 gene")
   - "Central retinal laminar architecture was preserved, and there was a measurable outer nuclear layer."

8. **12920076**, Hameed A, 2003, J Med Genet. No abstract in the record.

9. **20200501**, Gerner M, 2010, Kidney Int
   - "RPGR-interacting protein 1 was found to act as an adaptor connecting RPGR to nephrocystin-6"
   - "This interaction was abolished by truncating mutations (c.1107delA) of the interacting protein."

10. **21685204**, Coene KL, 2011, Hum Mol Genet
    - "we identified Nek4 serine/threonine kinase as a prominent component of both the RPGRIP1-"
    - "Down-regulation of NEK4 in ciliated cells led to a significant decrease in cilium assembly"

11. **25398945**, Eblimit A, 2015, Hum Mol Genet
    - "a substantial reduction of RPGRIP1 levels at the CC of photoreceptor cells is observed"
    - "Loss of Spata7 function in mice indeed results in a juvenile RP-like phenotype"

12. **37761981**, Torii K, 2023, Int J Mol Sci
    - "A previously reported 1339 bp deletion involving exon 18 was found in four cases"
    - "the deletion was relatively prevalent in the Japanese population (allele frequency: 0.002)"

13. **36951959**, Ripolles-Garcia A, 2023, Hum Mol Genet
    - "from 58 dogs including 44 RPGRIP1 mutants grouped according to the modifier status"
    - "RPGRIP1 mutants affected by both MAP9 and L3 modifiers exhibited the most severe phenotypes with rapid disease progression."

14. **38752391**, Donner J, 2024, Anim Genet
    - "both variants were genotyped in at least 50 dogs of 132 diverse breeds"
    - "The frequency of both variants exceeds 0.05 in a single breed only, the Miniature Longhaired Dachshund."

15. **33907365**, Zou G, 2021, Mol Vis
    - "WGS for 25 patients with unassigned IRD who carry a single mutation in RPGRIP1"
    - "a 2,890 bp deletion and two deep-intronic variants (c.2710+233G>A and c.1468-263G>C)"

16. **36762997**, Khan AO, 2023, Ophthalmic Genet
    - "Four individuals (two sibships from two unrelated families) had low vision, nystagmus"
    - "normal ERG scotopic tracings maintained at 12 and 21 years old"

17. **12874105**, Castagnet P, 2003, Hum Mol Genet
    - "High mass RPGRIP1 isoforms, p175/p150, enriched in the outer segment (OS) compartment of photoreceptors are identified."

18. **24997176**, Khan AO, 2014, Br J Ophthalmol
    - "11 in RPGRIP1, 5 in GUCY2D and 2 in RPE65."
    - "9/11 children with RPGRIP1 mutations harboured homozygous c.1007delA (p.Glu370Asnfs*5) mutation."

19. **22807295**, Kuznetsova T, 2012, Invest Ophthalmol Vis Sci
    - "Electroretinography demonstrated that cone responses were absent or present in cRPGRIP1(Ins/Ins) individuals."
    - "The extended haplotype spanning cRPGRIP1 was identical in cRPGRIP1(Ins/Ins) dogs with and without retinal degeneration."

Sources read:
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&rettype=abstract&retmode=text&id=23505306,11528500,30072743,33670832,39669618,41666299,17306875,12920076,20200501,21685204,25398945,37761981,36951959,38752391,33907365,36762997,12874105,24997176,22807295

# RPGRIP1-related Leber congenital amaurosis (LCA6): research report

**Scope:** This report covers Leber congenital amaurosis 6 (LCA6; OMIM #613826; MONDO:0013446), caused by biallelic variants in **RPGRIP1** (RPGR-interacting protein 1; OMIM *605446; chromosome 14q11.2). It does not cover *RPGRIP1L*, a different gene that causes Joubert and Meckel syndromes (PMID 17558407, Arts 2007). Where a study describes RPGRIP1 cone-rod dystrophy (CRD), retinitis pigmentosa (RP) or achromatopsia, it is included as part of the allelic spectrum and labelled as such.

**Method and limits:**
- PubMed records came from the NCBI E-utilities API: a search for `RPGRIP1[tiab]` returned 178 records, and abstracts of about 40 relevant papers were fetched.
- The PubMed website, Orphanet, ClinicalTrials.gov and NCBI Gene pages blocked automated access or were refused by the proxy.
- The abstract quotes below are verbatim but shortened to about 125 characters or less.
- Ontology IDs marked † were **not retrieved in this session**. They are suggestions from general knowledge and should be checked before they go into the knowledge base.
- No data were retrieved for gnomAD allele frequencies, ClinVar classification counts, HGNC or Ensembl records, or QoL instruments. Those gaps are noted in the relevant sections.

---

## 1. Disease information

**Overview.** LCA6 is an autosomal recessive, early-onset severe retinal dystrophy. OMIM states that "LCA6 is caused by homozygous or compound heterozygous mutation in the RPGRIP1 gene" ([OMIM 613826 mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/613826)). A Cold Spring Harbor review summarises the disease: "photoreceptors lacking RPGRIP1 are unable to maintain the light sensing outer segments". It adds that patients lose retinal function early but keep central photoreceptors into adulthood (PMID 25414380, Li 2014).

**Share of LCA.**
- Dryja et al. found "recessive mutations involving both RPGRIP1 alleles in 3 (6%) patients" among 57 people with LCA (PMID 11283794, 2001).
- Gerber et al. reported that the gene "accounts for eight out of 142 LCA cases in our series (5.6%)" (PMID 11528500, 2001).
- The 228-patient review (PMID 34722527, Beryozkin 2021) states that mutations in this gene cause about 5% of LCA worldwide.

**Identifiers.**

| Resource | ID | Source |
|---|---|---|
| OMIM (phenotype) | #613826 LCA6 | OMIM mirror (above) |
| OMIM (gene) | *605446 RPGRIP1 | [OMIM 605446 mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/605446) |
| MONDO | MONDO:0013446 | as given in the brief |
| Disease Ontology | DOID:0110329 | [disease-ontology.org](https://disease-ontology.org/term/DOID:0110329) |
| MedGen | C1854260 | [MedGen](https://ncbi.nlm.nih.gov/medgen/C1854260) |
| Orphanet (parent group, LCA) | ORPHA:65 | [GARD](https://rarediseases.info.nih.gov/assets/singles/634.json) |
| ICD-10 | H35.5 (hereditary retinal dystrophy) | [Rare Hematology News aggregator](https://rarehematologynews.com/?p=4475) |
| NCBI Gene | 57096 | not retrieved (page blocked) |
| HGNC | HGNC:13436† | not retrieved |
| ICD-11, MeSH | not retrieved | — |

**Synonyms:** Leber congenital amaurosis type 6; LCA6; RPGRIP1-associated LCA; LCA caused by mutation in RPGRIP1.

**Evidence source:** Mostly aggregated, disease-level case series and cohorts, plus reviews that pool published cases. There is no EHR-derived data.

## 2. Etiology

**Cause.** The disease is genetic and Mendelian: biallelic loss-of-function variants in *RPGRIP1*.
- Dryja reported that "The mutations all create premature termination codons and are likely to be null alleles" (PMID 11283794).
- In the 228-patient review, "Most of the mutations are predicted to be null (363 alleles), and 93 alleles harbored missense mutations" (PMID 34722527).

**Genetic risk factors.**
- **Consanguinity and founder alleles** (see Section 9).
- **Hidden second alleles.** "Noncoding pathogenic variants were identified in 6 of 7 families with single coding pathogenic variants in RPGRIP1" (PMID 30072743, Jamshidi 2019). Whole-genome sequencing of 25 single-hit patients found "a 2,890 bp deletion and two deep-intronic variants (c.2710+233G>A and c.1468-263G>C)" (PMID 33907365, Zou 2021).

**Modifiers.**
- No human modifier gene has been established.
- In dogs, the *MAP9* deletion and the L3 locus strongly modify RPGRIP1 disease (Section 14).
- RPGRIP1 has also been reported as a risk factor for primary open-angle glaucoma (PMID 21224891). This is outside the LCA6 phenotype.

**Environmental, protective and gene–environment factors.** None identified in the literature retrieved. As a Mendelian retinal dystrophy, LCA6 has no known environmental causes or protective factors.

## 3. Phenotypes

**Cohort data.**
- **Pooled cohort (n=228; PMID 34722527):** "the majority (197, 86%) were diagnosed with LCA, 18 (7%) with RP, and 13 (5%) with CRD."
- **Khan 2013 (PMID 23505306):** "Nine children (seven families) with homozygous RPGRIP1 mutations". In these children, "At the age of examination (2-7 years of age) fixation was poor or non-existent with hemeralopia". The authors described a severe cone-rod LCA with an oculodigital sign ([BJO](https://bjo.bmj.com/content/97/6/760.full.pdf)).
- **Mao 2021, China (PMID 34796026):** Patients had congenital night blindness, nystagmus and severe visual impairment in infancy. The authors noted that "LCA6 exhibited extensive clinical heterogeneity" ([PMC8595035](https://pmc.ncbi.nlm.nih.gov/articles/PMC8595035)).

**Phenotype table.** Frequencies are qualitative unless stated.

| Phenotype | Type | HPO† | Onset | Severity / course | Frequency and evidence |
|---|---|---|---|---|---|
| Severe visual impairment / poor fixation | sign | HP:0001141 Severely reduced visual acuity | congenital/infancy | severe; early decline then slow | near-universal in LCA cases (PMID 23505306, 34796026) |
| Nystagmus | sign | HP:0000639 | infancy | persistent | common (PMID 34796026, 36762997) |
| Hemeralopia / photophobia | symptom | HP:0012047 Hemeralopia; HP:0000613 Photophobia | childhood | — | reported in Khan cohort (PMID 23505306) |
| Nyctalopia (night blindness) | symptom | HP:0000662 | congenital | — | Chinese cohort (PMID 34796026) |
| Cone-rod pattern of dysfunction | sign | HP:0000548 Cone/cone-rod dystrophy | infancy | severe | (PMID 23505306) |
| Extinguished or severely reduced ERG | lab/functional | HP:0000550 Undetectable electroretinogram | infancy | — | typical (OMIM) |
| Outer nuclear layer thinning on OCT, with relatively preserved central ONL | imaging | HP:0030586† (verify) | childhood onward | slowly progressive | "OCT showed photoreceptor outer nuclear layer (ONL) thinning in all patients" (PMID 31666973) |
| Oculodigital sign (eye poking) | behaviour | HP:0001181?† (verify) | infancy | — | reported (Khan 2013, BJO) |
| Isolated cone dysfunction / achromatopsia-like (allelic) | sign | HP:0011518 Dichromacy / HP:0001126?† | childhood | stable | "normal ERG scotopic tracings maintained at 12 and 21 years old" (PMID 36762997) |

**Disease course.**
- **Rate of decline:** In the NEI cohort (PMID 38768745, Daich Varela 2024), "The rate of BCVA decline was 0.02 logarithm of the minimum angle of resolution (1 letter)/year". In that cohort, "Patients with a DN genotype may develop symptoms earlier and have worse vision" (DN = double null).
- **Structure vs function:** In a Japanese cohort (PMID 42102949, 2026), "Multimodal imaging demonstrated relatively preserved macular structure even in older patients with LCA". In the same cohort, "BCVA was significantly worse in LCA than in ACHM".

**Quality of life.** No RPGRIP1-specific EQ-5D, SF-36 or other QoL data were retrieved. The impact is profound congenital visual disability.

## 4. Genetic and molecular information

**Gene.**
- *RPGRIP1*, OMIM *605446, located at 14q11.2 (OMIM mirror).
- Gerber et al. defined 24 coding exons (PMID 11528500).
- Early work: "The human RPGRIP gene was isolated and shown to be expressed in retina and testis" (PMID 10958647, Boylan 2000).
- Isoforms: "High mass RPGRIP1 isoforms, p175/p150, enriched in the outer segment (OS) compartment of photoreceptors are identified" (PMID 12874105, Castagnet 2003).

**Variant spectrum.**

| Variant | Type | Notes | PMID |
|---|---|---|---|
| c.1007delA (p.Glu370Asnfs*5) | frameshift | "9/11 children with RPGRIP1 mutations harboured homozygous c.1007delA"; Saudi founder | 24997176 |
| c.1107delA | frameshift | abolishes the RPGR–nephrocystin-6 adaptor interaction | 20200501 |
| c.1468-128T>G | deep intronic | French founder; "the most frequent RPGRIP1 disease allele (8/60, 13%)" | 33670832 |
| ~1.3 kb deletion involving exon 18 | structural | "found in four cases"; Japanese allele frequency 0.002; mainly associated with achromatopsia | 37761981, 39669618, 41666299 |
| c.2710+233G>A, c.1468-263G>C, 2,890 bp deletion | deep intronic / structural | second alleles in single-hit patients | 33907365 |
| p.Val1211Glu (homozygous) | missense | 19-year-old man with LCA and preserved central laminar architecture | 17306875 |
| c.2108T>C p.(Ile703Thr) | missense (VUS shown pathogenic in organoids) | functional reclassification | 41270749 |

**Variant class and consequence.**
- Most alleles are truncating null variants (frameshift, nonsense, splice) causing loss of function (PMID 34722527).
- Missense variants cluster in conserved domains and associate with milder CRD or RP ([PMC8551679](https://pmc.ncbi.nlm.nih.gov/articles/PMC8551679)).
- All variants are germline. No gain-of-function or dominant-negative mechanism has been reported.

**Allele frequencies.** The exon-18 deletion has a minor allele frequency of 0.0023 in the Japanese population (PMID 39669618). gnomAD and ClinVar data were not retrieved.

**Epigenetics and chromosomal abnormalities.** None reported. Copy-number and structural variants act as alleles, not as chromosomal abnormalities.

## 5. Environmental information

There are no known environmental, lifestyle or infectious contributors. None were identified in the retrieved literature.

## 6. Mechanism and pathophysiology

### Causal chain

1. **Biallelic loss-of-function *RPGRIP1* variants** (mostly null) **lead to** absent or defective RPGRIP1 protein (PMID 11283794, 34722527).
2. **Loss of RPGRIP1 removes a structural scaffold from the photoreceptor connecting cilium (transition zone).** RPGRIP1 "is stably associated with the ciliary axoneme independent of RPGR" and "is the only protein known to localize specifically in the photoreceptor connecting cilium" (PMID 11104772, Hong 2001; mouse/bovine). It "forms homodimer and elongated filaments via interactions involving its coiled-coil and C-terminal domains" (PMID 12651948, in vitro).
3. **Loss of the scaffold results in mislocalisation of its partner proteins:**
   - "RPGR is absent in the CC of photoreceptors lacking RPGRIP, but not vice versa" (PMID 12651948).
   - "Rpgrip1(nmf247) mice without RPGRIP1 expression lack NPHP4 and RPGR in photoreceptor cilia" (PMID 22825473). SDCCAG8 is also reduced.
   - RPGRIP1 "act[s] as an adaptor connecting RPGR to nephrocystin-6" (CEP290) (PMID 20200501).
   - Its interaction with nephrocystin-4 "is disrupted by either mutations in RPGRIP1, found in patients with LCA" (PMID 16339905).
   - It is linked to NEK4 kinase (PMID 21685204), and SPATA7 is needed to localise RPGRIP1 (PMID 25398945).
4. **Disrupted ciliary gating and trafficking leads to failed or aberrant outer segment disc morphogenesis.**
   - *Branch A (complete loss, nmf247 mouse):* no rod outer segments form at all: "RPGRIP1 is essential for rod OS formation" (PMID 19679561).
   - *Branch B (tm1Tili knockout):* outer segments form but have oversized, disorganised discs (PMID 12651948).
   - In zebrafish, outer segments fail to form and rhodopsin is mislocalised (PMID 29203866).
5. **Defective outer segments and protein mistrafficking lead to photoreceptor stress and cell death.**
   - Retinal organoids from patients show connecting-cilium, stress-response and proteostasis abnormalities (PMID 41270749, human iPSC).
   - The death pathway is not fully defined. Apoptosis is inferred, not demonstrated, in humans.
6. **Rods and cones are both lost,** with an early cone-predominant functional deficit in humans. In zebrafish, "degeneration of rod cells is early onset, followed by the death of cone cells" (PMID 29203866).
7. **Photoreceptor dysfunction leads to an extinguished ERG, severe congenital visual loss and nystagmus.** Central outer nuclear layer is relatively preserved for years, which creates a window for treatment (PMID 31666973, 17306875, 42102949).

### Checklist categories

- **Pathways:** ciliary transition-zone assembly and gating, and intraflagellar and ciliary protein trafficking. There is no classical signalling-pathway involvement.
- **Protein dysfunction:** loss of function, not misfolding.
  - Domain structure from general knowledge (not retrieved this session): coiled-coil N-terminus, C2 domains, and an RPGR-interacting domain (RID).
  - C2 domains act as interaction modules in the transition zone (PMID 24981858).
- **Metabolic, immune, epigenetic:** not reported as primary mechanisms.
- **Transcriptomics and proteomics:** no specific datasets retrieved. Proteomics identified NEK4 in RPGRIP1 complexes (PMID 21685204).
- **Organoids and iPSC:** "RPGRIP1 gene augmentation therapy rescued disease phenotypes" (PMID 41270749).

**Suggested terms†**

- **GO:**
  - photoreceptor connecting cilium GO:0032391
  - ciliary transition zone GO:0035869
  - photoreceptor outer segment GO:0001750
  - photoreceptor cell outer segment organization GO:0035845
  - protein localization to cilium GO:0061512
  - cilium assembly GO:0060271
- **CL:**
  - retinal rod cell CL:0000604
  - retinal cone cell CL:0000573
  - photoreceptor cell CL:0000210

## 7. Anatomical structures affected

- **Organ:**
  - Eye (UBERON:0000970†) and retina (UBERON:0000966†), bilateral.
  - The nervous system (sensory) is affected through the eye.
  - No syndromic organ involvement has been reported. Unlike CEP290 or NPHP genes, kidney involvement is not reported. The mouse kidney cilia were unaffected (PMID 22825473).
  - Keratoconus is described in LCA generally but was not specifically retrieved for RPGRIP1.
- **Tissue and cells:**
  - Photoreceptor layer and outer nuclear layer (UBERON:0001789†).
  - Rods and cones.
  - Testis expression exists (PMID 10958647), but no testis phenotype has been reported.
- **Subcellular:**
  - Connecting cilium (transition zone) and axoneme (PMID 11104772, 22825473).
  - Outer segment (PMID 12874105).
  - Centrioles and basal bodies, where it colocalises with RPGR ORF15 (PMID 15772089).
- **Laterality:** bilateral and symmetric.

## 8. Temporal development

- **Onset:** congenital or in infancy, gradual or insidious, with poor fixation and nystagmus in the first months (PMID 23505306, 34796026).
- **Progression:**
  - An early severe deficit is followed by relatively slow decline, about 1 ETDRS letter per year (PMID 38768745).
  - The Chinese cohort describes a stable, nonprogressive course after the initial rapid decline in visual function (PMC8595035).
  - The disease is lifelong.
- **Critical window:** Function and structure are dissociated: "Photoreceptor ONL on OCT is relatively well preserved in the early stage of LCA caused by RPGRIP1 mutations" (PMID 31666973). The Jacobson case report was titled "...shows treatment potential" (PMID 17306875). Together these suggest that early childhood, and possibly later life for the central retina, is the window for gene augmentation.
- **Remission:** none.

## 9. Inheritance and population

- **Inheritance:** autosomal recessive (OMIM). Penetrance appears complete for biallelic null genotypes in humans. Expressivity varies: LCA, CRD, RP and achromatopsia are all reported (PMID 34722527, 39669618). No anticipation has been reported.
- **Epidemiology:**
  - LCA overall: 1–9/100,000 according to the Orphanet-derived figure, versus 2–3/100,000 newborns according to GARD ([GARD](https://rarediseases.info.nih.gov/assets/singles/634.json); [MedlinePlus](https://medlineplus.gov/genetics/condition/leber-congenital-amaurosis)). These sources conflict.
  - RPGRIP1 accounts for about 5–6% of LCA (PMID 11283794, 11528500) and 8.8% in a Chinese series (PMC8595035).
  - Inferred LCA6 prevalence is therefore roughly 0.1–0.5 per 100,000. This is an estimate, not a measured figure.
- **Founder effects and consanguinity:**
  - Saudi Arabia: c.1007delA (PMID 24997176).
  - France: c.1468-128T>G (PMID 33670832).
  - Japan: exon-18 deletion (PMID 37761981, 39669618).
  - An Emirati family (PMID 23278760); Pakistani families (PMID 20065226, 25943428); Kuwaiti tribe (PMID 35272565).
  - Many probands come from consanguineous families (PMID 11528500).
- **Sex ratio:** no sex predilection is expected. The all-female Chinese series of 5 reflects chance (PMID 34796026).
- **Carrier frequency:** not retrieved (gnomAD unavailable).

## 10. Diagnostics

- **Clinical tests:**
  - Full-field ERG: extinguished or severely reduced, with cone involvement more than rod in younger children.
  - OCT: ONL thinning with relatively preserved foveal structure (PMID 31666973, 42102949).
  - Fundus autofluorescence: widefield FAF patterns have been described (PMID 27880076).
  - Fundus is often near-normal early.
  - There are no blood or tissue biomarkers.
- **Genetic testing:**
  - First-line testing is an inherited retinal dystrophy multigene panel or exome sequencing (for example, PMID 29844330, 28966547).
  - If only one allele is found, genome sequencing and in vitro splice assays are indicated. Deep-intronic and structural alleles are frequent (PMID 30072743, 33907365, 34795310).
  - CNV analysis is warranted for the exon-18 deletion (PMID 37761981).
  - Karyotype, FISH, mtDNA and repeat-expansion testing are not applicable.
  - Retinal organoids can resolve variants of uncertain significance in research settings (PMID 41270749).
  - GeneReviews covers this group in its nonsyndromic LCA/EOSRD overview (PMID 30285347).
- **Differential diagnosis:**
  - Other LCA genes: GUCY2D, RPE65, CEP290, CRB1, AIPL1, LCA5.
  - Achromatopsia (CNGA3/CNGB3).
  - Cone-rod dystrophy.
  - Syndromic ciliopathies such as Joubert (RPGRIP1L) and Senior–Løken.
  - In Saudi children, RPGRIP1 was the most frequent cause of strictly defined LCA, ahead of GUCY2D and RPE65 (PMID 24997176).
- **Screening:** No newborn screening exists. Cascade carrier testing applies in families.

## 11. Outcome and prognosis

- **Survival:** normal life expectancy is expected, since the disease is non-syndromic. No mortality data exist.
- **Morbidity:** lifelong severe low vision or blindness.
- **Prognostic factors:**
  - Genotype: double-null genotypes give earlier onset and worse vision (PMID 38768745). Missense genotypes give a milder CRD or RP picture (PMID 34722527).
  - Phenotype: achromatopsia-type disease from the exon-18 deletion is stable, with "no change in BCVA or ellipsoid zone grading ... over a follow-up period of >10 years" (PMID 41666299).
- **Recovery:** none without treatment.

## 12. Treatment

- **Approved treatments:** none. Voretigene neparvovec is specific to RPE65 and does not apply.
- **Supportive care:** low-vision aids, orientation and mobility training, educational support, and tinted lenses for photophobia. No RPGRIP1-specific guideline was retrieved.
- **Gene therapy (preclinical):**
  - **Mouse:** AAV delivery of human RPGRIP1. The protein "was expressed specifically in photoreceptors, localized correctly in the connecting cilia", giving "better preservation of rod and cone photoreceptor function" (PMID 20384479, Pawlyk 2010).
  - **Dog:** AAV5 or AAV8 Rpgrip1. "Cone function was significantly and stably rescued in all treated eyes (18-72% of those recorded in normal eyes)" and "Rod function was also preserved (22-29% of baseline function) in four of the five treated dogs" (PMID 24091916, Lhériteau 2014).
  - **Human retinal organoids:** gene augmentation rescued disease phenotypes (PMID 41270749).
  - **Industry:**
    - OT-004 (Ocugen) stabilised visual loss in a murine model ([BioWorld, 2023](https://www.bioworld.com/articles/697435-ot-004-delivers-rpgrip1-gene-and-stabilizes-visual-loss-in-murine-model)).
    - Odylia is developing an AAV vector. Clinical-grade vector production and toxicology studies come before any trial ([Fighting Blindness, Sept 2026](https://www.fightingblindness.org/news/leber-congenital-amaurosis-research-advances-861)).
- **Clinical trials:** no registered NCT trial for RPGRIP1 was found. ClinicalTrials.gov could not be queried directly, so this needs confirmation.
- **Pharmacogenomics:** not applicable.
- **NCIT suggestions†:** Gene Therapy (C15238); Adeno-Associated Virus Vector; Low Vision Rehabilitation; Genetic Counseling (C15237?†).

## 13. Prevention

- **Primary prevention:** none, other than reproductive options (carrier testing, prenatal or preimplantation diagnosis) for families with known variants.
- **Founder-population carrier screening:** relevant where consanguinity and founder alleles are common.
- **Genetic counselling:** 25% recurrence risk for carrier parents.
- **Tertiary prevention:** early low-vision rehabilitation, and preserving trial eligibility by confirming the molecular diagnosis.
- **Not applicable:** vaccination and environmental or public-health measures.

## 14. Other species and natural disease

- **Dog (*Canis lupus familiaris*, NCBITaxon:9615†): cone-rod dystrophy 1 (cord1) / progressive retinal atrophy.**
  - Cause: "a 44-nucleotide insertion in exon 2 that alters the reading frame and introduces a premature stop codon", found in Miniature Longhaired Dachshunds (PMID 16806805, Mellersh 2006).
  - Incomplete penetrance: "16% of controls were homozygous for the insertion ... while 20% of PRA cases were not homozygous" (PMID 19936303).
  - A modifier locus was mapped on CFA15 (P = 5.05 × 10⁻¹³) (PMID 22193413).
  - A "MAP9 deletion spanning approximately 22 kb [is] associated with early RD onset" (PMID 27017229).
  - Combined modifiers: "RPGRIP1 mutants affected by both MAP9 and L3 modifiers exhibited the most severe phenotypes" (PMID 36951959).
  - English Springer Spaniels also carry the variant, with variable or delayed onset (PMID 22550515, 39428496).
  - Across 132 breeds, "The frequency of both variants exceeds 0.05 in a single breed only, the Miniature Longhaired Dachshund" (PMID 38752391).
  - Genetic testing has reduced the variant's frequency (PMID 41551217).
  - Not zoonotic.
- **Related canine disease:** an *NPHP4* deletion causes cone-rod dystrophy in the Standard Wire-haired Dachshund (PMID 18687878). NPHP4 is an RPGRIP1 partner.

## 15. Model organisms

| Model | Genetics | Recapitulation | PMID |
|---|---|---|---|
| Mouse *Rpgrip1* tm1Tili (knockout) | targeted | outer segments form but have oversized, disorganised discs; RPGR lost from the connecting cilium; rapid degeneration | 12651948 |
| Mouse *Rpgrip1* nmf247 (ENU) | null | no rod outer segments; "Photoreceptor degeneration ... is earlier in onset and more severe"; NPHP4, RPGR and SDCCAG8 lost from cilia | 19679561, 22825473 |
| Dog cord1 (MLHD, *RPGRIP1* ins44) | natural | cone-rod dystrophy with modifier-dependent onset; large-eye model for gene therapy | 16806805, 24091916, 19223988 |
| Zebrafish *rpgrip1* (Q736X) | nonsense mutant | no rod outer segments, rhodopsin mislocalised, rods die then cones | 29203866 |
| Human iPSC retinal organoids | patient-derived | connecting-cilium, stress and proteostasis defects; rescued by gene augmentation; used to classify VUSs | 41270749 |

**Limitations:**
- Mice degenerate faster than humans and lack a macula.
- Canine penetrance depends on modifiers (PMID 22807295).
- Zebrafish lack the human cone-predominant fovea.

**Resources:** MGI (*Rpgrip1*; [informatics.jax.org](https://www.informatics.jax.org/disease/OMIM:613826)) and OMIA (canine cord1; not retrieved).

---

**Key references (PMIDs retrieved via NCBI E-utilities):** 11283794; 11528500; 34722527; 23505306; 24997176; 34796026; 38768745; 42102949; 31666973; 17306875; 25414380; 30072743; 33907365; 33670832; 37761981; 39669618; 41666299; 36762997; 10958647; 11104772; 12651948; 12874105; 16339905; 20200501; 21685204; 22825473; 25398945; 19679561; 20384479; 24091916; 29203866; 41270749; 16806805; 19936303; 22193413; 27017229; 36951959; 38752391; 22807295.

**Web sources:** [PMC8551679](https://pmc.ncbi.nlm.nih.gov/articles/PMC8551679) · [PMC8595035](https://pmc.ncbi.nlm.nih.gov/articles/PMC8595035) · [BJO 2013](https://bjo.bmj.com/content/97/6/760.full.pdf) · [OMIM 613826 mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/613826) · [OMIM 605446 mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/605446) · [MedGen C1854260](https://ncbi.nlm.nih.gov/medgen/C1854260) · [DOID:0110329](https://disease-ontology.org/term/DOID:0110329) · [GARD](https://rarediseases.info.nih.gov/assets/singles/634.json) · [MedlinePlus](https://medlineplus.gov/genetics/condition/leber-congenital-amaurosis) · [Rare Hematology News](https://rarehematologynews.com/?p=4475) · [BioWorld](https://www.bioworld.com/articles/697435-ot-004-delivers-rpgrip1-gene-and-stabilizes-visual-loss-in-murine-model) · [Fighting Blindness](https://www.fightingblindness.org/news/leber-congenital-amaurosis-research-advances-861) · [PubMed 24091916](https://pubmed.ncbi.nlm.nih.gov/24091916/) · [MGI](https://www.informatics.jax.org/disease/OMIM:613826) · [PMC4382728](https://pmc.ncbi.nlm.nih.gov/articles/PMC4382728)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 56 |
| Resolved | 53 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 3 |
| Quoted claims checked | 26 |
| Quoted claims found in source | 25 |
| Quoted claims **not** found in source | 1 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 53 |
| On topic | 52 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:17306875` *(abstract only)*: "...shows treatment potential"
  - Text part not found as substring: 'shows treatment potential' (note: only abstract available for PMID:17306875, full text may contain this excerpt)

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `PMC:PMC8595035`: "LCA6 exhibited extensive clinical heterogeneity"
  - The PMC ID service was unreachable, so the quote was not checked

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 29 |
| Resolved | 26 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 3 |
| Terms whose name was checked | 4 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 4 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0013446` (2 mentions) - the report calls it "MONDO"; MONDO calls it **Leber congenital amaurosis 6**
- `DOID:0110329` (5 mentions) - the report calls it "Disease Ontology"; DOID calls it **Leber congenital amaurosis 6**
- `HP:0000639` (1 mention) - the report calls it "sign"; HP calls it **Nystagmus**
- `HP:0000662` (1 mention) - the report calls it "symptom"; HP calls it **Nyctalopia**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `ORPHA`, `OMIM`.