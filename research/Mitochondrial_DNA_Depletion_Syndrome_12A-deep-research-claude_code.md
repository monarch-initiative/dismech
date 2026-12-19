---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-04T01:04:54.096983'
end_time: '2026-12-04T01:08:11.182261'
duration_seconds: 197.09
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Mitochondrial DNA Depletion Syndrome 12A (Cardiomyopathic Type)
  mondo_id: MONDO:0014959
  category: Mendelian
  causal_genes: SLC25A4
  omim_id: OMIM:617184
  synonyms: mitochondrial DNA depletion syndrome 12A (cardiomyopathic type) AD; mitochondrial
    DNA depletion syndrome 12a (cardiomyopathic type), autosomal dominant; MTDPS12A;
    MTDPS12A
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
  web_search_requests: 20
  num_turns: 26
  total_cost_usd: 1.119745855
  session_id: a2f35b3c-c034-43ab-b124-dee466a8e633
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 32
  retrieval_calls: 30
  assistant_text_blocks: 2
citation_count: 28
reference_validation:
  total_references: 18
  verified: 7
  not_found: 1
  unverifiable: 10
  confabulation_rate: 0.125
  quotes_checked: 4
  quotes_valid: 4
  quotes_not_checkable: 2
  relevance_assessed: 7
  on_topic: 5
  unresolved_references:
  - DOI:10.1038/ng0797-226
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 38
  verified: 33
  not_found: 0
  obsolete: 2
  unverifiable: 3
  confabulation_rate: 0.0
  labels_checked: 9
  labels_matching: 3
  labels_mismatched: 2
  mislabelled_terms:
  - term_id: DOID:0080130
    reported_labels:
    - Disease Ontology
    ontology_label: mitochondrial DNA depletion syndrome 12a
  - term_id: CHEBI:46245
    reported_labels:
    - 'empirical "mitochondrial cocktails": coenzyme Q10'
    ontology_label: coenzyme Q10
  labels_variant: 4
  obsolete_terms:
  - term_id: GO:0000002
    ontology_label: obsolete mitochondrial genome maintenance
  - term_id: GO:0006626
    ontology_label: obsolete protein targeting to mitochondrion
    replaced_by: GO:0070585
  unresolvable_prefixes:
  - OMIM
  service_unreachable: 1
  obsolescence_unchecked: 1
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Mitochondrial DNA Depletion Syndrome 12A (Cardiomyopathic Type)
- **MONDO ID:** MONDO:0014959 (if available)
- **Causal gene(s):** SLC25A4
- **OMIM:** OMIM:617184
- **Synonyms:** mitochondrial DNA depletion syndrome 12A (cardiomyopathic type) AD; mitochondrial DNA depletion syndrome 12a (cardiomyopathic type), autosomal dominant; MTDPS12A; MTDPS12A
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Mitochondrial DNA Depletion Syndrome 12A (Cardiomyopathic Type)** covering all of the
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

Still researching: I've confirmed the main paper (Thompson 2016) and the related case reports. Next I'm reading the full texts for clinical and functional detail.

I've finished the searches and am writing up the report from what I could retrieve.

**Scope of this report:** It covers MONDO:0014959 / OMIM #617184, the autosomal dominant form of the disease, which is caused by heterozygous, mostly de novo variants in **SLC25A4** (also called ANT1 or AAC1). Two neighbouring entries are related but separate: MTDPS12B (OMIM #615418, autosomal recessive, MONDO:0014175) and adPEO2 (OMIM #609283). They are mentioned only for comparison.

**Retrieval limits:** The page-fetch proxy refused PMC, OMIM, MedGen and Thieme pages, and PubMed returned a browser check. All evidence below therefore comes from web-search abstracts and snippets. Some details could not be checked against full text: per-patient values, the cardiac imaging type, and exact mtDNA copy-number percentages. Those gaps are marked where they apply. I list a PMID only when it appeared in a retrieved result.

---

# Mitochondrial DNA Depletion Syndrome 12A (Cardiomyopathic Type), Autosomal Dominant (MTDPS12A)

## 1. Disease Information

**Overview.** MTDPS12A is a severe mitochondrial disease that starts in newborns. It is caused by heterozygous dominant variants in **SLC25A4** (4q35.1), the gene for the heart and skeletal-muscle ADP/ATP carrier AAC1 (ANT1).
- The MedGen and Disease Ontology summary, which derives from OMIM, states: "MTDPS12A is characterized by severe hypotonia due to mitochondrial dysfunction apparent at birth. Affected infants have respiratory insufficiency requiring mechanical ventilation and have poor or no motor development." Muscle shows mtDNA depletion and severe combined respiratory-chain deficiency. ([MedGen C4310676](https://https.ncbi.nlm.nih.gov/medgen/C4310676); [MGI/OMIM:617184](https://www.informatics.jax.org/disease/OMIM:617184); [DOID:0080130](https://disease-ontology.org/term/DOID:0080130))
- The defining study is Thompson et al. 2016 (*Am J Hum Genet* 99:860–876; **PMID 27693233**). Its abstract says: "All affected individuals presented at birth, were ventilator dependent and, where tested, revealed severe combined mitochondrial respiratory chain deficiencies associated with a marked loss of mitochondrial DNA copy number in skeletal muscle." ([PMC5065686](https://pmc.ncbi.nlm.nih.gov/articles/PMC5065686); [PubMed](https://pubmed.ncbi.nlm.nih.gov/27693233))

**Identifiers**

| System | ID |
|---|---|
| MONDO | MONDO:0014959 ([search result](https://https.ncbi.nlm.nih.gov/medgen/C4310676)) |
| OMIM | #617184 (phenotype); gene *103220 ([OMIM 103220](https://omim.org/entry/103220)) |
| MedGen / GTR | C4310676 ([GTR](https://ncbi.nlm.nih.gov/gtr/conditions/C4310676)) |
| Disease Ontology | DOID:0080130 |
| Orphanet | No subtype-specific ORPHA code was found. The umbrella entry "mtDNA depletion syndrome" is ORPHA:35698 ([search result](https://https.ncbi.nlm.nih.gov/medgen/C4310676)). |
| LOVD | Disease #06622 ([LOVD](https://databases.lovd.nl/shared/diseases/06622)) |
| ICD-10 / ICD-11 / MeSH | No specific code was retrieved. The usual fallbacks are ICD-10 E88.4 (mitochondrial metabolism disorders) and MeSH "Mitochondrial Diseases". These were not verified in this session. |

**Synonyms:** MTDPS12A; mitochondrial DNA depletion syndrome 12A (cardiomyopathic type), AD; SLC25A4-related de novo dominant early-onset mitochondrial disease.

**Data source type:** The evidence is aggregated disease-level resources (OMIM, MedGen, GTR, MONDO) built on case-level human clinical reports: a 7-proband WES cohort and single case reports. No EHR or registry cohorts exist.

## 2. Etiology

- **Causal factor:** Germline heterozygous missense variants in SLC25A4, usually de novo.
  - Thompson et al.: "An identical c.239G>A (p.Arg80His) mutation was present in four of the seven subjects, and the other three case subjects harbored the same c.703C>G (p.Arg235Gly) mutation" (PMID 27693233).
- **Genetic risk factors:** The only one is carrying a pathogenic dominant SLC25A4 allele. No GWAS or susceptibility loci are known.
- **Possible modifier:** mtDNA haplogroup. In the *recessive* disease, Strauss et al. 2013 (*PNAS* 110:3453–8; **PMID 23401503**) studied Mennonite patients with a homozygous c.523delC variant. Cardiomyopathy "segregated with maternal lineage and mtDNA haplogroup (U versus H)", and haplogroup U was linked to faster, more severe disease ([PubMed](https://pubmed.ncbi.nlm.nih.gov/23401503/)). Whether this applies to MTDPS12A is **untested**.
- **Environmental, protective and gene–environment factors:** None reported for this Mendelian, congenital disorder. No CTD or GxE data were found.

## 3. Phenotypes

Data come from about 9–10 reported severe cases: 7 in PMID 27693233, plus 34452803 and the Sanghvi 2022 case. Frequencies refer to the Thompson cohort unless noted.

| Phenotype | Suggested HPO | Type | Onset | Severity / course | Frequency | Source |
|---|---|---|---|---|---|---|
| Severe congenital hypotonia | HP:0001319 Neonatal hypotonia | Sign | Birth | Severe, persistent | ~All | MedGen; PMID 27693233 |
| Respiratory insufficiency needing mechanical ventilation | HP:0002093 Respiratory insufficiency; HP:0002878 Respiratory failure | Sign | Birth | Severe, ventilator-dependent | 7/7 | PMID 27693233 |
| Poor or absent motor development | HP:0001270 Motor delay | Sign | Infancy | Severe | Most | MedGen |
| Hypertrophic cardiomyopathy | HP:0001639 | Sign / imaging | Neonatal–infancy | Variable, often progressive | Frequent (exact n not retrieved) | MedGen/GTR ("characterized by hypertrophic cardiomyopathy"); Sanghvi 2022 |
| Lactic acidosis | HP:0003128 | Lab | Neonatal | — | Frequent | MedGen |
| Reduced complex I / III / IV activity | HP:0011923 / HP:0011924 / HP:0008347 (Decreased activity of mitochondrial complex IV) | Lab (muscle) | — | Severe combined | All tested | PMID 27693233; PMID 34452803 |
| Muscle mtDNA depletion | HP:0012524? (no exact term; "Mitochondrial DNA depletion" is suggested; verify) | Lab | — | Marked | All tested | PMID 27693233 |
| Epileptic encephalopathy (seizures) | HP:0200134; HP:0001250 | Sign | Childhood (case) | Progressive | 1 case | PMID 34452803 |
| Early death | HP:0003811 Neonatal death / HP:0001522 Death in infancy | Outcome | Neonatal–infancy | — | Frequent | Sanghvi 2022 |

**Milder end of the spectrum.** King et al. 2018 (*Neurol Genet* 4:e256; **PMID 30046662**) described a de novo p.Lys33Gln variant. The authors concluded that it "expands the clinical phenotype of de novo dominant SLC25A4 mutations to a childhood-onset, mild skeletal myopathy". The child had hypotonia and mild motor delay at age 2, with no cardiac, brain or extraocular involvement ([PMC6055355](https://pmc.ncbi.nlm.nih.gov/articles/PMC6055355)).
- Sources disagree on the nucleotide change: c.97A>T in the abstract versus c.97A>C. Verify before use.
- It is unclear whether OMIM files this case under #617184.

**Quality of life:** No EQ-5D, SF-36 or other formal QoL data exist. Mechanical ventilation from birth, absent motor milestones and early death mean a total impact on function. That is an inference from the clinical course.

## 4. Genetic / Molecular Information

- **Gene:** SLC25A4 (HGNC:10990, which was not re-verified here); OMIM *103220; 4q35.1.
  - It encodes ADP/ATP translocase 1 (AAC1/ANT1), the main isoform in heart and skeletal muscle ([Metagene](https://metagene.de/diseases/MITOCHONDRIALDNADEPLETIONSYNDROME12A(CARDIOMYOPATHICTYPE)AUTOSOMALDOMINANTMTDPS12A.html); [CISMeF](https://www.cismef.org/page/detail/en/MIM_PH_617184)).
- **Variants**

| Variant (NM_001151.3) | Type | Origin | Classification | Evidence |
|---|---|---|---|---|
| c.239G>A p.(Arg80His) | Missense | De novo (germline) | Listed as Pathogenic in ClinVar Miner; one LOVD entry says "likely pathogenic" | 4/7 Thompson probands ([ClinVar Miner](https://clinvarminer.genetics.utah.edu/variants-by-condition/Mitochondrial%20DNA%20depletion%20syndrome%2012A%20%28cardiomyopathic%20type%29%2C%20autosomal%20dominant/submitter/3/pathogenic); [LOVD](https://databases.lovd.nl/shared/variants/0001059164)); 1 Japanese case (PMID 34452803) |
| c.703C>G p.(Arg235Gly) | Missense | De novo | Pathogenic (ClinVar Miner) | 3/7 Thompson probands |
| c.97A>T/C p.(Lys33Gln) | Missense | De novo | — | Mild myopathy (PMID 30046662) |

- **Population frequency:** No gnomAD frequencies were retrieved. Because the variants are recurrent and de novo, they are expected to be absent or ultra-rare. **Not verified.**
- **Functional consequence:**
  - Thompson et al. found that "both recombinant AAC1 mutant proteins are severely impaired in ADP/ATP transport, affecting most likely the substrate binding and mechanics of the carrier, respectively" (PMID 27693233).
  - King et al. found that p.Lys33Gln removes a conserved salt bridge in the matrix network, and in vitro ADP/ATP exchange was abolished (PMID 30046662).
  - A yeast study found that heteroallelic strains (one wild-type and one mutant *aac2* allele) carrying the R80H- and R235G-equivalent changes were more affected than hemiallelic strains. The authors concluded that "the dominant trait of the two mutations is due to gain of function", not haploinsufficiency ([SGD reference](https://www.yeastgenome.org:443/reference/S000206197); the PMID could not be confirmed).
- **Allelic disorders:**
  - Recessive loss-of-function SLC25A4 variants cause childhood-onset myopathy with hypertrophic cardiomyopathy (MTDPS12B, #615418).
  - Dominant variants cause adult-onset PEO with multiple mtDNA deletions (#609283) ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/533/gene/SLC25A4/); [mini-review PMC6036827](https://pmc.ncbi.nlm.nih.gov/articles/PMC6036827)).
- **Modifier genes, epigenetics, chromosomal abnormalities:** None reported. The mtDNA haplogroup effect described in §2 applies to the recessive form only.

## 5. Environmental Information

No environmental, lifestyle or infectious causes or triggers have been reported. The disorder is purely genetic.

## 6. Mechanism / Pathophysiology

**Causal chain**
1. A heterozygous de novo SLC25A4 missense variant (R80H, R235G) **leads to** an AAC1 protein that is "severely impaired in ADP/ATP transport". R80H is predicted to affect substrate binding and R235G the carrier mechanics. *(Shown in vitro: PMID 27693233)*
2. The mutant AAC1 **acts dominantly** through gain of function rather than haploinsufficiency, so the wild-type allele does not compensate. *(Shown in a yeast model, SGD S000206197. The exact mechanism, such as dominant-negative interference or a toxic effect, is inferred, not proven in human cells.)*
   - **Branch, unproven for R80H and R235G:** other pathogenic ANT1/Aac2 missense variants clog the TOM/TIM22 import channels and cause general mitochondrial protein-import failure (Coyne et al., *eLife* 2023;12:e84330; [PMC10208645](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10208645/)). This was shown mainly for adPEO-type and engineered variants.
3. Loss of ADP/ATP exchange across the inner mitochondrial membrane **results in** less cytosolic ATP and less ADP supply to ATP synthase in high-energy tissues such as heart, skeletal muscle and diaphragm. *(Inferred from transport data and from the Ant1⁻/⁻ mouse, which shows a "severe defect in ADP-stimulated respiration".)*
4. The disturbed nucleotide balance **leads to** failure of mtDNA maintenance and marked mtDNA depletion in muscle. *(The depletion is shown in human muscle. How it arises, for example through dNTP or nucleotide-pool imbalance, is unproven. One review says it is unknown why some SLC25A4 variants cause depletion and others cause deletions: PMC6036827.)*
5. Depleted mtDNA **results in** fewer mtDNA-encoded subunits and combined deficiency of complexes I, III and IV (shown in human muscle: PMID 27693233; PMID 34452803).
6. The bioenergetic failure **leads to**:
   - lactic acidosis;
   - **(a)** skeletal and respiratory muscle weakness, giving congenital hypotonia and ventilator dependence;
   - **(b)** cardiomyocyte energy failure with compensatory mitochondrial proliferation, giving hypertrophic cardiomyopathy (seen in the mouse model, inferred in humans);
   - **(c)** in some patients, neuronal involvement with epileptic encephalopathy (PMID 34452803).
7. Respiratory and cardiac failure **result in** early death.

**Process and ontology checklist**
- **GO biological processes:**
  - GO:0140021 mitochondrial ADP transmembrane transport
  - GO:1990544 mitochondrial ATP transmembrane transport
  - GO:0000002 mitochondrial genome maintenance
  - GO:0006119 oxidative phosphorylation
  - GO:0006626 protein targeting to mitochondrion (clogging branch)
- **GO molecular function:** GO:0005471 ATP:ADP antiporter activity
- **Cell types:** CL:0000746 cardiac muscle cell; CL:0000188 cell of skeletal muscle; CL:0000540 neuron (in some cases)
- **Reactome / KEGG:** Mitochondrial ADP/ATP exchange, which is part of oxidative phosphorylation (KEGG hsa00190; not verified in this session).
- **Oxidative stress:** The Ant1-null mouse shows more mitochondrial oxidative stress (Esposito et al. 1999, *PNAS*; **PMID 10220377**; [PMC21775](https://pmc.ncbi.nlm.nih.gov/articles/PMC21775)).
- **Immune involvement, epigenetic changes, omics, single-cell or spatial data, CRISPR screens:** None reported for MTDPS12A.

## 7. Anatomical Structures Affected

- **Primary tissues:**
  - skeletal muscle (UBERON:0001134), including the diaphragm and respiratory muscles (UBERON:0001103)
  - heart and myocardium (UBERON:0000948, UBERON:0002349)
- **Secondary:** brain (UBERON:0000955), with epileptic encephalopathy in one case.
- **Body systems:** muscular, respiratory, cardiovascular, nervous.
- **Subcellular:**
  - mitochondrial inner membrane (GO:0005743)
  - mitochondrial nucleoid / mtDNA (GO:0042645)
  - respiratory chain complexes (GO:0098803)
- **Laterality:** Systemic and bilateral.

## 8. Temporal Development

- **Onset:** Congenital or neonatal. "All affected individuals presented at birth" (PMID 27693233).
  - Exception: the p.Lys33Gln case was childhood-onset and mild (PMID 30046662).
- **Course:**
  - Progressive. Most patients die in the neonatal or infant period (Sanghvi 2022 describes "premature death").
  - Some survive into childhood. The Japanese R80H patient was 4 years old and developed epileptic encephalopathy (PMID 34452803).
- **Disease stages and remission:** No formal staging exists, and no remission has been reported.
- **Critical period:** The neonatal period, when respiratory support is needed.

## 9. Inheritance and Population

- **Inheritance:** Autosomal dominant, in practice almost always **de novo** (PMID 27693233).
- **Penetrance:** Appears complete for R80H and R235G. This is based on small numbers.
- **Expressivity:** Variable across the de novo spectrum, from lethal neonatal disease to mild myopathy.
- **Anticipation:** Not applicable.
- **Germline mosaicism:** Not reported, but theoretically possible in de novo disorders. This should be addressed in recurrence counselling.
- **Founder effects and consanguinity:** None. The recurrent variants arose independently in different families.
- **Prevalence:** Unknown. It is ultra-rare, with fewer than about 15 published patients.
- **Sex ratio and geography:** No pattern. Cases have been reported from the UK and Europe (the Thompson cohort), Japan (PMID 34452803) and India (Sanghvi 2022).

## 10. Diagnostics

**Laboratory**
- Blood and CSF lactate are raised.
- Muscle biopsy shows:
  - combined complex I, III and IV deficiency;
  - mtDNA depletion by qPCR. In the Japanese case the mtDNA/nuclear DNA ratio was 14.6 ± 2.2% of control (PMID 34452803);
  - COX-deficient and ragged-blue fibres in the mild case (PMID 30046662).
- No mtDNA deletions have been reported in this form. That contrasts with adPEO (PMC6036827).

**Cardiac and neurological tests**
- Echocardiography for hypertrophic cardiomyopathy.
- ECG.
- EEG and brain MRI if seizures occur.

**Genetic testing**
- Trio exome or genome sequencing is the first-line test. All 7 Thompson probands were found by WES. Parental testing confirms de novo status.
- SLC25A4 is on mtDNA-maintenance and mitochondrial-disease panels, including Genomics England PanelApp panels 533 and 539 ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/539/gene/SLC25A4)).
- Muscle mtDNA copy-number testing supports the diagnosis.
- CMA, karyotype, FISH and repeat-expansion testing are not relevant.

**Differential diagnosis**
- Recessive SLC25A4 disease (MTDPS12B): later onset, mainly cardiac.
- Other mtDNA depletion syndromes, for example TK2, FBXL4, SUCLA2/SUCLG1 and RRM2B.
- Congenital myopathies and SMA type 0/1.
- Pompe disease (hypotonia plus hypertrophic cardiomyopathy).
- Congenital myasthenic syndromes.
- The GeneReviews mtDNA maintenance defects overview gives the wider framework ([NBK487393](https://https.ncbi.nlm.nih.gov/books/NBK487393/)).

**Screening:** No newborn or carrier screening exists. Carrier screening is not applicable because the variants are de novo.

## 11. Outcome / Prognosis

- Mortality is high in the neonatal and infant period. A review states that depletion due to SLC25A4 is "associated with congenital respiratory insufficiency requiring mechanical ventilation with poor prognosis in the majority of the cases", and is worse than the deletion phenotypes (PMC6036827).
- Survivors are profoundly disabled: dependent on ventilation, with no motor development, and possibly epileptic encephalopathy.
- No survival statistics or QoL measures are available.
- **Prognostic factors:**
  - Genotype: R80H and R235G are severe, while K33Q is mild.
  - Degree of muscle mtDNA depletion (inferred).

## 12. Treatment

- No disease-modifying therapy exists. No randomized or interventional trials specific to SLC25A4 were identified.
- **Supportive care (inferred standard care for mitochondrial disease; no MTDPS12A-specific outcome data):**
  - mechanical ventilation and tracheostomy (NCIT: Mechanical Ventilation)
  - management of cardiomyopathy and heart failure
  - anticonvulsants for seizures
  - nutritional support (gastrostomy)
  - empirical "mitochondrial cocktails": coenzyme Q10 (CHEBI:46245), riboflavin, L-carnitine
  - palliative care
- **Preclinical drug repurposing:** A yeast drug screen found compounds that "were effective in reducing mtDNA instability also in the heteroallelic strain carrying the R96H mutation equivalent to the more severe de novo dominant missense mutation R80H" ([PMC8701800](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8701800/)). The drug names were not retrieved.
- **Gene therapy:** None in trials. Because the alleles act dominantly through gain of function, allele-specific silencing (ASO or siRNA) would be the logical approach in theory. This is speculative.
- **Pharmacogenomics:** None reported. The general caution in mitochondrial disease about mitochondria-toxic drugs, such as valproate, applies.

## 13. Prevention

- **Primary prevention:** Not possible for de novo events.
- **Genetic counselling:** Recurrence risk is low but above the population baseline because of possible parental germline mosaicism. That is a general principle; no mosaicism has been reported for SLC25A4.
- **Prenatal testing:** Prenatal diagnosis or PGT can be offered in later pregnancies once the familial variant is known.
- **Tertiary prevention:** Cardiac surveillance, respiratory support and avoiding metabolic stressors.

## 14. Other Species / Natural Disease

- No naturally occurring animal disease was found (no OMIA entry was retrieved).
- **Orthologues:**
  - mouse *Slc25a4* (Ant1)
  - yeast *AAC2* (*PET9*), the functional homologue of human ANT1 ([SGD](https://www.yeastgenome.org:443/reference/S000206197))
  - NCBI Gene IDs were not retrieved.
- ADP/ATP carrier function and the salt-bridge transport mechanism are highly conserved ([Kunji reviews, PMC7611780 / PMC7611774](https://pmc.ncbi.nlm.nih.gov/articles/PMC7611774)).
- No zoonotic relevance.

## 15. Model Organisms

| Model | Type | Recapitulation | Source |
|---|---|---|---|
| *Ant1*⁻/⁻ mouse (Ant1tm2Mgr) | Knockout (loss of function) | Ragged-red fibres, "dramatic proliferation of mitochondria", severe defect in ADP-stimulated respiration, exercise intolerance, progressive hypertrophic cardiomyopathy. It models the **recessive** form more closely than MTDPS12A. | Graham et al. 1997 *Nat Genet* 16:226–234, doi:10.1038/ng0797-226 (PMID not retrieved); Esposito et al. 1999, PMID 10220377 |
| Yeast *aac2* heteroallelic strains with R80H/R235G equivalents (R96H for R80H) | Knock-in | OXPHOS defect and mtDNA instability (petite formation). Supports gain-of-function dominance; usable for drug screening. | SGD S000206197; PMC8701800 |
| ANT1 "super-clogger" knock-in mouse | Knock-in | Age-dependent dominant myopathy and neurodegeneration through import clogging. Variants differ from R80H/R235G. | Coyne et al. 2023, eLife 12:e84330 |
| *Lactococcus lactis* expressing mutant AAC1 | In vitro | Measures transport defects (R80H, R235G, K33Q) | PMID 27693233; PMID 30046662 |

**Limitations:**
- No mouse model carries R80H or R235G, so the neonatal mtDNA-depletion phenotype has not been modelled in a mammal.
- Yeast tolerates mtDNA loss and has no heart or muscle.

---

## Key references

- Thompson K, et al. Recurrent de novo dominant mutations in SLC25A4 cause severe early-onset mitochondrial disease and loss of mitochondrial DNA copy number. *Am J Hum Genet* 2016;99:860–876. **PMID 27693233**; [PMC5065686](https://pmc.ncbi.nlm.nih.gov/articles/PMC5065686). A correction notice is at [PMC5142113](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5142113/).
- King MS, et al. Expanding the phenotype of de novo SLC25A4-linked mitochondrial disease to include mild myopathy. *Neurol Genet* 2018;4:e256. **PMID 30046662**; [PMC6055355](https://pmc.ncbi.nlm.nih.gov/articles/PMC6055355).
- Mitochondrial DNA depletion syndrome with a mutation in SLC25A4 developing epileptic encephalopathy: a case report. *Brain Dev* 2021. **PMID 34452803**; doi:10.1016/j.braindev.2021.08.005 ([PubMed](https://pubmed.ncbi.nlm.nih.gov/34452803/)).
- Sanghvi KP. A variant in SLC25A4 leads to mitochondrial DNA-depletion syndrome-12A causing neonatal hypotonia and hypoventilation. *J Pediatr Neurol* 2022;20:37–40. doi:10.1055/s-0041-1722954 ([Thieme](https://thieme-connect.de/products/ejournals/html/10.1055/s-0041-1722954)).
- Strauss KA, et al. *PNAS* 2013;110:3453–8. **PMID 23401503**. Recessive form; haplogroup modifier.
- Graham BH, et al. *Nat Genet* 1997;16:226–234 ([doi](https://www.doi.org/10.1038/ng0797-226)). Esposito LA, et al. *PNAS* 1999. **PMID 10220377**.
- Coyne LP, et al. Mitochondrial protein import clogging as a mechanism of disease. *eLife* 2023;12:e84330 ([PMC10208645](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10208645/)).
- Yeast models of mtDNA-instability genes: [PMC8701800](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8701800/). Mini-review on SLC25A4 depletion versus deletions: [PMC6036827](https://pmc.ncbi.nlm.nih.gov/articles/PMC6036827). GeneReviews mtDNA maintenance defects: [NBK487393](https://https.ncbi.nlm.nih.gov/books/NBK487393/).
- A new SLC25A4 variant with myopathy and cardiomyopathy (*IJMS* 2026; [PMC13466473](https://pmc.ncbi.nlm.nih.gov/articles/PMC13466473/)) is from a consanguineous family and appears to be recessive, so it is not MTDPS12A.

**Gaps to fill from full text:**
- Per-patient cardiac findings and frequencies, and exact muscle mtDNA percentages, from Thompson 2016.
- The PMIDs for Graham 1997, Kaukonen 2000, Palmieri 2005 and the yeast R80H/R235G study.
- gnomAD frequencies and ClinVar review status.
- The HGNC ID.
- The yeast-screen drug names.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 18 |
| Resolved | 7 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 10 |
| Quoted claims checked | 4 |
| Quoted claims found in source | 4 |
| Quoted claims **not** found in source | 0 |
| Quoted claims with nothing to check against | 2 |
| References weighed for topical relevance | 7 |
| On topic | 5 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1038/ng0797-226` (1 mention) - Identifier did not resolve to a record

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `PMC:PMC5065686`: "All affected individuals presented at birth, were ventilator dependent and, where tested, revealed severe combined mitochondrial respiratory chain deficiencies associated with a marked loss of mitochondrial DNA copy number in skeletal muscle."
  - The PMC ID service was unreachable, so the quote was not checked
- `PMC:PMC8701800`: "were effective in reducing mtDNA instability also in the heteroallelic strain carrying the R96H mutation equivalent to the more severe de novo dominant missense mutation R80H"
  - The PMC ID service was unreachable, so the quote was not checked

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 38 |
| Resolved | 33 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 2 |
| Unverifiable | 3 |
| Terms whose name was checked | 9 |
| Terms named correctly | 3 |
| Terms named as a **different** term | 2 |
| Terms whose name is worth a second look | 4 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `DOID:0080130` (4 mentions) - the report calls it "Disease Ontology"; DOID calls it **mitochondrial DNA depletion syndrome 12a**
- `CHEBI:46245` (1 mention) - the report calls it "empirical "mitochondrial cocktails": coenzyme Q10"; CHEBI calls it **coenzyme Q10**

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `GO:0000002` (obsolete mitochondrial genome maintenance) (1 mention)
- `GO:0006626` (obsolete protein targeting to mitochondrion) (1 mention) - replaced by `GO:0070585`

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `UBERON:0001134` (1 mention) - the report calls it "skeletal muscle"; UBERON calls it **skeletal muscle tissue**, and lists "skeletal muscle" among its other names
- `UBERON:0000955` (1 mention) - the report calls it "Secondary:** brain"; UBERON calls it **brain**, and lists "the brain" among its other names
- `GO:0042645` (1 mention) - the report calls it "mitochondrial nucleoid / mtDNA"; GO calls it **mitochondrial nucleoid**
- `GO:0098803` (1 mention) - the report calls it "respiratory chain complexes"; GO calls it **respiratory chain complex**

### Terms the ontology service could not be reached for

1 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `ORPHA:35698` (1 mention)

### Terms whose obsolescence could not be checked

1 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `UBERON:0001103` (1 mention)

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`.