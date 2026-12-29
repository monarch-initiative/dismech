---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-04T12:06:23.703503'
end_time: '2026-12-04T12:11:19.239403'
duration_seconds: 295.54
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Spinocerebellar Ataxia, Autosomal Recessive, With Axonal Neuropathy
    1
  mondo_id: MONDO:0011801
  category: Mendelian
  causal_genes: TDP1
  omim_id: OMIM:607250
  synonyms: spinocerebellar ataxia type 1 with axonal neuropathy; SCAN1; Spinocerebellar
    Ataxia with Axonal Neuropathy
provider_config:
  timeout: 1800
  max_retries: 3
  parameters:
    allowed_domains: []
    claude_executable: /home/user/dismech/tmp/research-shims/claude-max-turns-25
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
  web_search_requests: 18
  num_turns: 26
  total_cost_usd: 1.1940373800000001
  session_id: be584743-90d7-4b7f-92f5-e7428c964771
  stop_reason: end_turn
  permission_denials: 4
  denied_tools:
  - Bash
  - Write
  tool_calls: 40
  retrieval_calls: 36
  assistant_text_blocks: 3
citation_count: 5
reference_validation:
  total_references: 15
  verified: 14
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.067
  relevance_assessed: 14
  on_topic: 13
  unresolved_references:
  - DOI:10.1007/s11033-024-10085-8
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 56
  verified: 53
  not_found: 0
  obsolete: 1
  unverifiable: 2
  confabulation_rate: 0.0
  labels_checked: 15
  labels_matching: 6
  labels_mismatched: 3
  mislabelled_terms:
  - term_id: MONDO:0011801
    reported_labels:
    - MONDO
    ontology_label: spinocerebellar ataxia, autosomal recessive, with axonal neuropathy
      1
  - term_id: DOID:0090115
    reported_labels:
    - Disease Ontology
    ontology_label: spinocerebellar ataxia with axonal neuropathy 1
  - term_id: HP:0001250
    reported_labels:
    - Seizures (adult-onset generalized tonic-clonic)
    ontology_label: Seizure
  labels_variant: 6
  obsolete_terms:
  - term_id: HP:0002370
    ontology_label: obsolete Poor coordination
    replaced_by: HP:0002311
  unresolvable_prefixes:
  - ORPHA
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Spinocerebellar Ataxia, Autosomal Recessive, With Axonal Neuropathy 1
- **MONDO ID:** MONDO:0011801 (if available)
- **Causal gene(s):** TDP1
- **OMIM:** OMIM:607250
- **Synonyms:** spinocerebellar ataxia type 1 with axonal neuropathy; SCAN1; Spinocerebellar Ataxia with Axonal Neuropathy
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Spinocerebellar Ataxia, Autosomal Recessive, With Axonal Neuropathy 1** covering all of the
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

Let me write a script file instead.

I'm checking a few last citations: the model-organism papers and the 2024–2025 case reports. After that I'll write the report.

# Research Report: Spinocerebellar Ataxia, Autosomal Recessive, With Axonal Neuropathy 1 (SCAN1; MONDO:0011801; OMIM #607250)

**Scope:** This report covers the disease caused by biallelic variants in **TDP1** (tyrosyl-DNA phosphodiesterase 1; NCBI Gene 55775; 14q32.11; OMIM *607198). It does not cover SCAN2/AOA2 (SETX) or SCAN3 (COA7), and it does not cover SCA1 (ATXN1), which has a similar name but is a different disease.

**Method limits:** Direct PubMed and E-utilities access was blocked during this run, so I could not retrieve full abstracts verbatim. The quotes below are limited to sentences retrieved from PMC full-text pages (PMC2080798, PMC1351008) or from GeneReviews, OMIM and MedGen mirrors. Elsewhere I paraphrase and flag it. I did not retrieve gnomAD frequencies, ClinVar classifications, ClinicalTrials.gov records, ICD codes or MeSH IDs, and those gaps are marked where they matter.

---

## 1. Disease Information

**Overview.** SCAN1 is a very rare autosomal recessive neurodegenerative disorder caused by biallelic pathogenic variants in **TDP1**. GeneReviews (Salih, Takashima & Boerkoel; first posted 2007, updated 30 June 2022; PMID 20301284; NBK1105) describes it as "late-childhood-onset, slowly progressive cerebellar ataxia and distal sensorimotor axonal neuropathy". Gaze nystagmus and dysarthria follow the gait ataxia. Advanced disease brings steppage gait, pes cavus and eventually wheelchair dependence. Some patients have mild cognitive dysfunction. ([GeneReviews mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/a3492137cada35c1427e5783c176e4344e6cbb56/www.ncbi.nlm.nih.gov/books/NBK1105/index.html%3Freport=printable))

**Identifiers** (from [MedGen](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/16b4b23030b9c25e5a647a69ebd82dc9aecccaad/www.ncbi.nlm.nih.gov/medgen/1683470) and [OMIM](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/16b4b23030b9c25e5a647a69ebd82dc9aecccaad/www.ncbi.nlm.nih.gov/omim/607250) mirrors):

| Resource | ID |
|---|---|
| OMIM (phenotype) | #607250 |
| OMIM (gene) | *607198 (TDP1), allelic variant .0001 = H493R |
| MONDO | MONDO:0011801 |
| Orphanet | ORPHA:94124 |
| SNOMED CT | 765091006 |
| Disease Ontology | DOID:0090115 |
| UMLS / MedGen | C4759870 / 1683470 |
| GARD | 10000 |
| GeneReviews | NBK1105 (PMID 20301284) |
| ICD-10/ICD-11, MeSH | Not retrieved. No disease-specific MeSH descriptor was seen in MedGen. In ICD-10 it would likely fall under G11.x (hereditary ataxia), but this was not verified. |

**Synonyms:** SCAN1; spinocerebellar ataxia with axonal neuropathy type 1; TDP1-related spinocerebellar ataxia with axonal neuropathy (GeneReviews).

**Data source type:** The knowledge comes from aggregated case reports of a few consanguineous families (Saudi, Omani, Iranian, plus one Pakistani family with a SCAN1-like disease), curated in OMIM, GeneReviews and Orphanet. It does not come from EHR cohorts.

---

## 2. Etiology

- **Causal factor:** Genetic, monogenic, autosomal recessive. Biallelic **TDP1** variants cause the disease. Almost all reported patients are homozygous for **c.1478A>G, p.His493Arg (H493R)** (Takashima et al., *Nat Genet* 2002, PMID 12244316; Scott et al., *J Clin Neurosci* 2019, PMID 31182267; Mohammadi et al., *Pediatr Neurol* 2025, PMID 39848142).
- **Genetic risk factors:** Parental consanguinity, and Arab or Middle-Eastern ancestry where a founder haplotype exists (Scott 2019, PMID 31182267).
- **Environmental risk factors:** None are known to cause the disease. Exposure to genotoxic agents is a strong *iatrogenic* risk for people who already have it (see §5 and §12).
- **Protective factors:** None documented. In vitro, wild-type TDP1 can remove the trapped H493R protein from DNA, which explains why heterozygous carriers are unaffected (Interthal et al., *J Biol Chem* 2005, PMID 16141202): *"The ability of wt Tdp1 to remove the stalled mutant protein from the DNA likely explains the recessive nature of SCAN1."*
- **Gene–environment interaction:** This is the most relevant interaction. SCAN1 cells and Tdp1-deficient cells and mice are hypersensitive to topoisomerase I poisons (camptothecin and its derivatives) and to bleomycin (Hirano 2007, PMID 17948061; Interthal 2005 *EMBO J*, PMID 15920477). Endogenous oxidative DNA damage is the presumed "environmental" driver of damage in neurons (El-Khamisy 2005, PMID 15744309; Katyal 2007, PMID 17914460).

---

## 3. Phenotypes

Sources: OMIM clinical synopsis, GeneReviews and the MedGen HPO list. Frequencies are given as counts where reported. The original Saudi family had 9 affected members, of whom 3 were examined in detail (PMID 12244316). The Omani families had 4 patients (PMID 31182267). GeneReviews counts are inconsistent, giving 7 described patients in one place and 9 in the Saudi family alone in another.

| Phenotype | HPO term | Onset / course | Frequency (reported) | Source |
|---|---|---|---|---|
| Cerebellar gait ataxia | HP:0001251 Ataxia; HP:0002066 Gait ataxia | 2nd decade (13–15 y); diagnostic range 13–27 y; slowly progressive | 7/7 | GeneReviews; PMIDs 12244316, 31182267 |
| Cerebellar atrophy (vermis) | HP:0001272 | Progressive | 3/3 Saudi; 4/4 Omani | OMIM; PMID 31182267 |
| Mild cerebral atrophy | HP:0002059 | — | 2/3 Saudi | OMIM |
| Peripheral axonal sensorimotor neuropathy | HP:0003477; HP:0007078 (decreased motor NCV per MedGen) | Follows ataxia; disabling | 7/7 | OMIM; PMID 31182267 |
| Areflexia / hyporeflexia | HP:0001284 / HP:0001265 | Reflexes lost in the 3rd decade | Common | GeneReviews |
| Distal sensory impairment (pain, touch, cold, vibration) | HP:0002936; HP:0002495; HP:0010871 | Later | Common | GeneReviews |
| Distal muscle weakness and atrophy, fasciculations | HP:0002460; HP:0003693 | Hands and feet; proximal strength preserved | Common | GeneReviews |
| Horizontal gaze-evoked nystagmus | HP:0000640 | After ataxia | Common | GeneReviews |
| Dysarthria | HP:0001260 | After ataxia | Common | GeneReviews; OMIM |
| Steppage gait | HP:0003376 | Advanced | Common | GeneReviews |
| Pes cavus | HP:0001761 | Advanced | Common | OMIM; GeneReviews |
| Dysphagia | HP:0002015 | Advanced | Not quantified | GeneReviews |
| Mild intellectual disability / executive dysfunction | HP:0001256; HP:0033051 | — | 3/4 Omani; Saudi patients had normal intelligence | PMID 31182267; OMIM |
| Seizures (adult-onset generalized tonic-clonic) | HP:0001250 | Adult | 1 patient | PMID 12244316 |
| Hypercholesterolemia | HP:0003124 | — | 3/3 Saudi (mild); 2/4 Omani | OMIM; PMID 31182267 |
| Hypoalbuminemia | HP:0003073 | — | 3/3 Saudi (borderline) | OMIM |
| Elevated serum α-fetoprotein | HP:0006254 | — | 3/4 Omani | PMID 31182267 |
| Loss of myelinated fibres on sural nerve biopsy | HP:0003380 | — | Reported | OMIM synopsis |
| Wheelchair dependence | HP:0002370 (or a functional term) | Early adulthood | Usual endpoint | GeneReviews; PMID 17948061 ("wheelchair-bound by early adulthood") |

**Negative features useful for diagnosis:** Oculomotor apraxia and extraneurological signs (for example telangiectasia) are absent (GeneReviews).

**Quality of life:** No QoL instrument data (EQ-5D, SF-36) have been published. The functional burden comes from progressive gait loss leading to wheelchair use, hand weakness and sensory loss limiting dexterity, dysarthria and dysphagia, and in some patients cognitive impairment.

---

## 4. Genetic / Molecular Information

- **Gene:** TDP1, tyrosyl-DNA phosphodiesterase 1 (NCBI Gene 55775; OMIM 607198; UniProt Q9NUW8; HGNC:18884, ID not re-verified this session). It is a phospholipase D–superfamily enzyme with two HKN catalytic motifs. **His263** is the nucleophile that forms a transient phosphohistidine (phosphoamide) intermediate with DNA. **His493** acts as the general acid/base that resolves that intermediate (Interthal 2005 JBC, PMID 16141202).
- **Pathogenic variants:**
  - **c.1478A>G, p.His493Arg (H493R)**, OMIM 607198.0001; UniProt VAR_017144 ([ExPASy](https://web.expasy.org/variant_pages/VAR_017144.html)). Missense, homozygous, germline. Found in Saudi, Omani and Iranian families. In Takashima 2002 it was identified by genome-wide linkage mapping plus candidate-gene analysis, and modelling predicted disruption of the active site (PMID 12244316). The enzyme activity is reduced about 25-fold rather than abolished (PMID 16141202), and UniProt notes the "accumulation of covalent complexes between TDP1 and DNA".
  - **c.1432C>T, p.His478Tyr**, exon 13 (g.89991982C>T). Homozygous in one consanguineous Pakistani female with an earlier, "congenital" onset. It was found by whole-exome sequencing and confirmed by Sanger segregation (*Mol Biol Rep* 2024, DOI 10.1007/s11033-024-10085-8, PMC11584435; PMID not retrieved). Mohammadi 2025 suggests this may be a "SCAN1-like disorder or even a novel phenotype".
- **ACMG/ClinVar classification:** Not retrieved this session. OMIM marks the gene–phenotype link as *provisional*, because evidence rests on essentially one recurrent variant. GeneReviews states that sequence analysis detects all reported variants and that no deletions or duplications have been reported.
- **Allele frequency (gnomAD):** Not retrieved. The variant is expected to be extremely rare outside Arab populations.
- **Functional consequence:** This is the key nuance. H493R is not a simple loss-of-function allele. It behaves as a **recessive neomorphic (partial gain-of-function)** allele: the mutant enzyme becomes covalently trapped on DNA (Hirano et al., *EMBO J* 2007, PMID 17948061): *"suggests that SCAN1 arises from the recessive neomorphic mutation H493R."* Geraud et al. (*Cell Rep* 2024, 43:114214, PMID 38761375) likewise conclude that a gain of function of mutated TDP1, which prevents repair of double-strand breaks (DSBs), contributes more than loss of TDP1 activity itself.
- **Modifier genes:** None proven in humans. **TDP2** acts as a backup for removing TOP1 cleavage complexes, and mice lacking both Tdp1 and Tdp2 are more sensitive to TOP1 poisons than Tdp1-null mice (search summary of mouse literature). In SCAN1 cells, the TDP2 backup pathway is blocked by the mutant TDP1 (PMID 38761375).
- **Epigenetic information / chromosomal abnormalities:** None reported. Geraud 2024 found altered genome-wide R-loop distribution and gene expression in CRISPR-engineered SCAN1 cells.
- **Somatic vs germline:** Germline only.

---

## 5. Environmental Information

- **Environmental factors:** None causal. Clinically important *aggravating* exposures, inferred from cellular and mouse data, are camptothecins (topotecan, irinotecan), bleomycin and ionizing radiation. GeneReviews warns these are likely "extremely harmful and possibly fatal" in SCAN1.
- **Lifestyle factors:** None documented.
- **Infectious agents:** Not applicable.

---

## 6. Mechanism / Pathophysiology

### Causal chain

1. **Biallelic TDP1 c.1478A>G (H493R)** replaces the general acid/base His493 in the second HKN catalytic motif (PMID 12244316; PMID 16141202).
2. This **leads to** a defect in the second catalytic step. The TDP1–DNA 3′-phosphohistidyl intermediate forms through His263 but is hydrolysed only slowly, so activity is about 25-fold lower and **the mutant TDP1 becomes covalently trapped on DNA**. This is demonstrated in vitro and in SCAN1 lymphoblastoid cells after camptothecin treatment (PMIDs 15920477, 16141202, 17948061).
3. In parallel, **TDP1 fails to hydrolyse 3′-phosphotyrosyl bonds** left by abortive topoisomerase I cleavage complexes (TOP1cc) and fails to process 3′-blocking ends from oxidative damage. This **results in** unrepaired chromosomal **single-strand breaks (SSBs)**. El-Khamisy et al. (*Nature* 2005, PMID 15744309) showed TDP1 is needed for replication-independent SSB repair and works within XRCC1–DNA ligase IIIα SSB-repair complexes, which are catalytically inactive in SCAN1 cells.
4. **Branch A, transcription-coupled.** TOP1ccs blocking transcription are removed abortively in SCAN1 cells. This **leads to** accumulation of TOP1cc, altered R-loops, and **transcriptional DSBs in G1 cells**, with TDP2-dependent backup repair blocked by the mutant protein (PMID 38761375; human cell lines). A 2024 bioRxiv follow-up (not peer-reviewed in the retrieved form) reports the same in quiescent cells, with genome rearrangements and cell death.
5. **Branch B, possible mitochondrial contribution.** TDP1 also acts in mitochondria, and GeneReviews cites possible mitochondrial dysfunction (PMIDs 29523818, 31226795, not independently retrieved). This branch is *inferred*.
6. Post-mitotic neurons cannot dilute damage through replication and rely on SSB repair. Persistent breaks **are inferred to lead to** transcriptional interference and gradual neuronal dysfunction and loss. Supporting evidence: Tdp1⁻/⁻ cerebellar granule neurons and astrocytes cannot repair TOP1-linked or oxidative SSBs, and Tdp1⁻/⁻ mice develop **age-dependent progressive cerebellar atrophy** (Katyal et al., *EMBO J* 2007, PMID 17914460).
7. This **results in** degeneration of cerebellar cortex (clinically gait ataxia, nystagmus, dysarthria; on MRI vermian atrophy) and **length-dependent degeneration of peripheral sensory and motor axons** (distal axonal sensorimotor neuropathy, areflexia, distal wasting, pes cavus).
8. **Systemic markers** (hypoalbuminemia, hypercholesterolemia, raised AFP) arise by unknown mechanisms. They are shared with AOA1 (APTX) and AOA2 (SETX), which suggests a common consequence of SSB-repair defects, possibly in hepatocytes. This is *inferred*.

### Checklist detail
- **Pathways:** DNA single-strand break repair (Reactome "Base excision repair"); TOP1cc processing; TDP2-dependent backup; transcription-coupled DSB repair.
- **Suggested GO terms:** GO:0000012 single strand break repair; GO:0006281 DNA repair; GO:0017005 3′-tyrosyl-DNA phosphodiesterase activity; GO:0006302 double-strand break repair; GO:0006979 response to oxidative stress; GO:0070301? (avoid); GO:0043504 mitochondrial DNA repair.
- **Protein dysfunction:** Catalytic slowing plus covalent trapping (neomorph). No aggregation is reported.
- **Immune involvement:** None reported. Unlike ataxia-telangiectasia, there is no immunodeficiency.
- **Cell types (CL):** cerebellar granule cell (CL:0001031), Purkinje cell (CL:0000121; inferred), astrocyte (CL:0000127; mouse data), primary sensory neuron / dorsal root ganglion neuron (CL:0000531), motor neuron (CL:0000100), Schwann cell–myelinated axon unit (nerve biopsy shows loss of myelinated fibres), hepatocyte (CL:0000182; inferred for lab abnormalities).
- **Omics:** CRISPR SCAN1 cell models show altered transcription and R-loop maps (PMID 38761375). No patient transcriptomic, proteomic, metabolomic or single-cell datasets were found.

---

## 7. Anatomical Structures Affected

- **Primary:** cerebellum (UBERON:0002037), especially the cerebellar vermis (UBERON:0004720); peripheral nerves, notably the sural nerve (UBERON:0001323) and distal limb nerves (UBERON:0001021).
- **Secondary:** cerebral cortex (mild atrophy in 2/3 patients; UBERON:0000956); foot (pes cavus; UBERON:0002387); distal limb skeletal muscle (neurogenic atrophy); liver (inferred from albumin and AFP; UBERON:0002107).
- **Systems:** nervous (central and peripheral) and musculoskeletal (secondary).
- **Subcellular (GO CC):** nucleus/chromosome (GO:0005634, GO:0005694); mitochondrion (GO:0005739; TDP1 is present there).
- **Lateralization:** bilateral and symmetric, length-dependent distal distribution.

---

## 8. Temporal Development

- **Onset:** Insidious, in late childhood or adolescence. Gait ataxia starts at 13–15 years, with a diagnostic range of 13–27 years (GeneReviews). OMIM says the 1st–2nd decade. The Pakistani p.His478Tyr patient had a reported congenital onset.
- **Progression:** Slowly progressive and lifelong, with no remission. Sequence: gait ataxia → nystagmus and dysarthria → distal weakness and sensory loss → areflexia (3rd decade) → steppage gait, pes cavus, dysphagia → wheelchair dependence in early adulthood (GeneReviews; PMID 17948061).
- **Critical periods:** Any exposure to genotoxic chemotherapy or radiation at any age. No therapeutic window has been defined.

---

## 9. Inheritance and Population

- **Inheritance:** Autosomal recessive (OMIM; Orphanet). Heterozygous carriers are asymptomatic (PMID 16141202).
- **Penetrance and expressivity:** Penetrance appears complete in homozygotes. Expressivity varies, for example in cognition and laboratory abnormalities, with "some clinical heterogeneity" even among H493R families (Mohammadi 2025, PMID 39848142).
- **Anticipation and germline mosaicism:** Not reported, and not expected for a point mutation.
- **Founder effect:** A shared homozygous haplotype in the Omani families suggests a founder in the Arab population (PMID 31182267). The Saudi family was not haplotyped.
- **Consanguinity:** Present in all reported families.
- **Prevalence:** "Very rare" (GeneReviews). Orphanet-derived data list "no data available". Reported families as of 2025: one Saudi family (9 affected), two Omani families (4 affected), one Iranian family (the "fifth family totally"; PMID 39848142), and one Pakistani family with p.His478Tyr. In Mohammadi's systematic review, 16 TDP1 variants in 20 families were linked to various disorders, of which 4–5 families had SCAN1.
- **Sex ratio:** Both sexes are affected. Numbers are too small to estimate a ratio.
- **Carrier frequency:** Not available (gnomAD not retrieved).

---

## 10. Diagnostics

- **Clinical criteria:** No consensus criteria have been published. GeneReviews lists suggestive findings: onset at 13–27 years, gait ataxia followed by dysarthria, distal sensorimotor axonal neuropathy, possible mild cognitive impairment, and *no* oculomotor apraxia or extraneurological features.
- **Laboratory:** Serum albumin (mildly low), cholesterol (raised), α-fetoprotein (raised). These support the diagnosis but are not specific.
- **Imaging:** Brain MRI shows cerebellar atrophy, particularly of the vermis, with or without mild cerebral atrophy.
- **Electrophysiology:** NCS and EMG show distal axonal sensorimotor neuropathy.
- **Biopsy:** Sural nerve shows loss of myelinated fibres.
- **Research functional assay:** Camptothecin hypersensitivity and TDP1–DNA covalent complex accumulation in lymphoblastoid cells (PMIDs 15920477, 17948061). This is not a clinical test.
- **Genetic testing:** Diagnosis is established by biallelic pathogenic or likely-pathogenic TDP1 variants. GeneReviews recommends an ataxia multigene panel or exome/genome sequencing. Targeted testing for c.1478A>G is reasonable in Arab families. TDP1 appears on Genomics England PanelApp panels (for example "Hereditary neuropathy or pain disorder"; [PanelApp](https://panelapp.genomicsengland.co.uk/panels/846/gene/TDP1)). CMA, karyotype, FISH, mtDNA and repeat-expansion tests are **not** diagnostic for SCAN1. Repeat-expansion testing (FXN for Friedreich ataxia, RFC1/CANVAS, SCA repeats) helps exclude mimics.
- **Differential diagnosis** (GeneReviews Table 2):
  - **AOA1 (APTX):** shares low albumin and high cholesterol, but has oculomotor apraxia in about 80%.
  - **AOA2 (SETX):** raised AFP and oculomotor apraxia.
  - **Ataxia-telangiectasia (ATM):** earlier onset, telangiectasia, immunodeficiency, high AFP.
  - **SCAN3 (COA7):** "clinically similar to SCAN1".
  - **AOA4 (PNKP); MRE11-related; XRCC1-related ataxia.**
  - **Friedreich ataxia (FXN); POLG disorders; Refsum (PHYH); cerebrotendinous xanthomatosis (CYP27A1); PHARC (ABHD12); ERCC4/ERCC6; SLC52A2; ARSACS (SACS).**
  - **Ataxia with vitamin E deficiency (TTPA):** treatable, so exclude early.
- **Screening:** No newborn screening. Cascade carrier testing, prenatal diagnosis and preimplantation testing are possible once the familial variants are known.

---

## 11. Outcome / Prognosis

- **Survival / life expectancy:** No data. No early deaths attributable to SCAN1 were reported in the retrieved literature.
- **Morbidity:** Progressive disability, with wheelchair dependence by early adulthood, dysphagia (aspiration risk, inferred), and hand dysfunction.
- **Complications:** Dysphagia; falls; foot deformity; possibly severe toxicity from genotoxic therapy.
- **Recovery:** None. No disease-modifying therapy exists.
- **Prognostic factors and biomarkers:** None validated.

---

## 12. Treatment

GeneReviews states there is no cure and that care is supportive.

| Intervention | Notes | Suggested NCIT term |
|---|---|---|
| Multidisciplinary neurological care with ataxia scoring (SARA) | Baseline and surveillance | Neurological examination (NCIT concept, verify) |
| Physical therapy | Maintains mobility and an active lifestyle | Physical Therapy (NCIT C17286, ID unverified) |
| Occupational therapy, mobility aids, orthoses for pes cavus and foot drop | Function and fall prevention | Occupational Therapy; Orthotic Device |
| Speech-language therapy, swallow evaluation | Dysarthria and dysphagia | Speech Therapy |
| Genetic counselling | Family planning | Genetic Counseling (NCIT C17003, ID unverified) |
| **Avoidance** of camptothecins (topotecan, irinotecan), bleomycin and ionizing radiation | Based on cellular and mouse hypersensitivity; GeneReviews says "likely" extremely harmful | — |

- **Pharmacogenomics:** Patients with SCAN1 (biallelic TDP1 variants) should be treated as likely hypersensitive to TOP1 poisons. There is no CPIC guideline.
- **Gene, RNA, cell and targeted therapy:** None reported. Because the disease mechanism is a neomorphic trapped enzyme, simple gene replacement may be insufficient without suppressing the mutant allele. This is an inference from PMIDs 16141202 and 38761375.
- **Clinical trials:** ClinicalTrials.gov was not searched successfully, and no SCAN1-specific trials were found.

---

## 13. Prevention

- **Primary:** Carrier testing in at-risk families, especially consanguineous Arab families; prenatal and preimplantation genetic testing. Each sibling of an affected child has a 25% chance of being affected, a 50% chance of being a carrier, and a 25% chance of being unaffected and not a carrier (GeneReviews).
- **Secondary:** Early genetic diagnosis of symptomatic siblings.
- **Tertiary:** Avoid genotoxic agents; prevent falls; manage dysphagia.
- **Immunization, public health and prophylaxis:** Not applicable.

---

## 14. Other Species / Natural Disease

- No naturally occurring animal SCAN1 was found (OMIA not searched successfully).
- **Orthologues:** mouse *Tdp1* (*Mus musculus*, NCBITaxon:10090), *Drosophila glaikit* (*gkt*, NCBITaxon:7227), *S. cerevisiae* TDP1 (NCBITaxon:4932; the SCAN1-equivalent residue is H432R). The catalytic HKN histidines are conserved from yeast to human (PMID 12244316).
- No zoonotic relevance.

---

## 15. Model Organisms

| Model | Phenotype / recapitulation | Source |
|---|---|---|
| **Tdp1⁻/⁻ mouse** (Hirano 2007) | *"Tdp1−/− mice are indistinguishable from wild-type mice, physically, histologically, behaviorally, and electrophysiologically"*. They are hypersensitive to camptothecin and bleomycin but not etoposide. The authors conclude that SCAN1 etiology is more complex than loss of function. | PMID 17948061 (PMC2080798) |
| **Tdp1⁻/⁻ mouse** (Katyal 2007) | Age-dependent progressive cerebellar atrophy; neurons and astrocytes defective in repair of TOP1-linked and oxidative SSBs; hypoalbuminemia reported in a secondary summary. No ataxia or neuropathy. | PMID 17914460 |
| **Tdp1/Tdp2 double knockout mouse** | Greater sensitivity to TOP1 poisons than Tdp1 single knockout. | Secondary summary (Zeng et al., not PMID-verified) |
| **SCAN1 patient lymphoblastoid cells** | Camptothecin hypersensitivity; covalent TDP1–DNA intermediates; defective SSB repair. | PMIDs 15920477, 15744309, 17948061 |
| **CRISPR-Cas9 SCAN1 (H493R) human cell lines** | TOP1cc accumulation, altered R-loops, G1 transcriptional DSBs, blocked TDP2 backup repair. | PMID 38761375 |
| ***Drosophila glaikit*** | Neural loss of gkt gives shortened lifespan and reduced climbing, rescued by neuronal human TDP1 (Guo et al., *PNAS* 2014). | PMC4226126 (PMID likely 25331878, unverified) |
| **Yeast Tdp1 H432R** | Enhanced camptothecin sensitivity; the H432R analog is only mildly toxic compared with H432N. | SGD reference S000123908 |

**Limitations:** No mouse model reproduces ataxia or neuropathy. An H493R knock-in mouse was not found in the retrieved literature. Cellular models capture the DNA-repair phenotype but not the cell-type selectivity in the nervous system. Resources: MGI (Tdp1), FlyBase (gkt), SGD (TDP1).

---

## Key citations (PMIDs)
- 12244316: Takashima et al., *Nat Genet* 2002 (discovery of TDP1 H493R)
- 15744309: El-Khamisy et al., *Nature* 2005 (SSB repair defect; TDP1–Lig3α)
- 15920477: Interthal et al., *EMBO J* 2005 (H493R accumulates the enzyme–DNA intermediate)
- 16141202: Interthal et al., *J Biol Chem* 2005 (His263 phosphoamide intermediate; explains recessivity)
- 17948061: Hirano et al., *EMBO J* 2007 (Tdp1⁻/⁻ mouse; recessive neomorph)
- 17914460: Katyal et al., *EMBO J* 2007 (neuronal SSB repair; cerebellar atrophy)
- 31182267: Scott et al., *J Clin Neurosci* 2019 (Omani families; cognitive deficits; founder)
- 38761375: Geraud et al., *Cell Rep* 2024 (transcriptional DSBs; gain of function)
- 39848142: Mohammadi et al., *Pediatr Neurol* 2025 (Iranian family; systematic review)
- 20301284: GeneReviews NBK1105
- Pakistani p.His478Tyr: *Mol Biol Rep* 2024, DOI 10.1007/s11033-024-10085-8 (PMC11584435)

**Gaps to fill from primary databases:** verbatim abstracts (PubMed was inaccessible), ClinVar and ACMG classification, gnomAD frequency of c.1478A>G, ICD and MeSH codes, OMIA, ClinicalTrials.gov, and the HGNC/NCIT IDs marked unverified above.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 15 |
| Resolved | 14 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| References weighed for topical relevance | 14 |
| On topic | 13 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1007/s11033-024-10085-8` (2 mentions) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 56 |
| Resolved | 53 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 1 |
| Unverifiable | 2 |
| Terms whose name was checked | 15 |
| Terms named correctly | 6 |
| Terms named as a **different** term | 3 |
| Terms whose name is worth a second look | 6 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0011801` (2 mentions) - the report calls it "MONDO"; MONDO calls it **spinocerebellar ataxia, autosomal recessive, with axonal neuropathy 1**
- `DOID:0090115` (1 mention) - the report calls it "Disease Ontology"; DOID calls it **spinocerebellar ataxia with axonal neuropathy 1**
- `HP:0001250` (1 mention) - the report calls it "Seizures (adult-onset generalized tonic-clonic)"; HP calls it **Seizure**

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `HP:0002370` (obsolete Poor coordination) (1 mention) - replaced by `HP:0002311`

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0001272` (1 mention) - the report calls it "Cerebellar atrophy (vermis)"; HP calls it **Cerebellar atrophy**
- `HP:0002059` (1 mention) - the report calls it "Mild cerebral atrophy"; HP calls it **Cerebral atrophy**
- `HP:0000640` (1 mention) - the report calls it "Horizontal gaze-evoked nystagmus"; HP calls it **Gaze-evoked nystagmus**
- `HP:0006254` (1 mention) - the report calls it "Elevated serum α-fetoprotein"; HP calls it **Elevated circulating alpha-fetoprotein concentration**, and lists "Increased serum alpha-fetoprotein" among its other names
- `HP:0003380` (1 mention) - the report calls it "Loss of myelinated fibres on sural nerve biopsy"; HP calls it **Decreased number of peripheral myelinated nerve fibers**, and lists "Loss of myelinated fibres" among its other names
- `UBERON:0002037` (1 mention) - the report calls it "Primary:** cerebellum"; UBERON calls it **cerebellum**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `ORPHA`.