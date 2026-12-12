---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-02T23:04:29.985862'
end_time: '2026-12-02T23:11:20.009076'
duration_seconds: 410.02
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: CCDC88A-Related PEHO-Like Syndrome
  mondo_id: MONDO:0020495
  category: Mendelian
  causal_genes: CCDC88A
  omim_id: OMIM:617507
  synonyms: PEHO syndrome-like; progressive encephalopathy with edema, hypsarrhythmia,
    and optic atrophy-like syndrome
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
  web_search_requests: 12
  num_turns: 22
  total_cost_usd: 1.1227155
  session_id: 88064e5a-2995-47fc-a42c-fa08490df302
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 41
  retrieval_calls: 39
  assistant_text_blocks: 15
citation_count: 23
reference_validation:
  total_references: 19
  verified: 19
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 7
  quotes_valid: 6
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMC:PMC2651282
  quotes_not_checkable: 1
  relevance_assessed: 19
  on_topic: 11
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 89
  verified: 83
  not_found: 0
  obsolete: 0
  unverifiable: 6
  confabulation_rate: 0.0
  labels_checked: 34
  labels_matching: 23
  labels_mismatched: 2
  mislabelled_terms:
  - term_id: GO:0038084
    reported_labels:
    - VEGF-mediated angiogenesis
    ontology_label: vascular endothelial growth factor signaling pathway
  - term_id: UBERON:0002081
    reported_labels:
    - lateral ventricles
    ontology_label: cardiac atrium
  labels_variant: 9
  unresolvable_prefixes:
  - EXT_ID
  - OMIM
  service_unreachable: 3
  obsolescence_unchecked: 2
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** CCDC88A-Related PEHO-Like Syndrome
- **MONDO ID:** MONDO:0020495 (if available)
- **Causal gene(s):** CCDC88A
- **OMIM:** OMIM:617507
- **Synonyms:** PEHO syndrome-like; progressive encephalopathy with edema, hypsarrhythmia, and optic atrophy-like syndrome
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **CCDC88A-Related PEHO-Like Syndrome** covering all of the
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

The server redirected to the same article on the PMC host, so I'll fetch that address.

The server redirected to the same article on the current PMC host, so I'll fetch that address.

I could not read the paper. The PMC server redirected to `https://pmc.ncbi.nlm.nih.gov/articles/PMC4806221/`, which returned HTTP 200 but only a browser-verification page ("Checking your browser - reCAPTCHA"). The page contains no article text, so I have no PMID, DOI, abstract, patient data, variant data, or mouse data to report.

- Original URL: https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4806221/ (301 redirect)
- Final URL read: https://pmc.ncbi.nlm.nih.gov/articles/PMC4806221/ (200, reCAPTCHA interstitial)

This is a bot-check block, not a transient error, so retrying the same URL will likely return the same page. I did not try other mirrors or variants. If you need the paper, you could open the PMC link in a browser, or give me the Brain journal or Europe PMC text if you have it. I can then extract the requested fields from that text.

The NCBI page redirected to the PMC host with the same article path, so I'll follow that.

I could not read the article. The NCBI PMC server redirected the original URL to `https://pmc.ncbi.nlm.nih.gov/articles/PMC11437638/` (301). That address returned HTTP 200, but the body is only a browser-verification interstitial ("Checking your browser - reCAPTCHA"), not the article.

I did not try to get around the check. Retrying or using a variant URL would most likely hit the same challenge, so I stopped there.

What I could not obtain: PMID, DOI, authors, abstract, patient details, variants (cDNA, protein, transcript, ACMG class), the table of prior CCDC88A cases (including Nahorski 2016 and Abdulkareem 2018), and the mechanism and differential-diagnosis discussion. None of these are verified from this page.

Options to get the content:
- Open the PMC link in a normal browser, which may pass the check, and paste the text or the relevant sections here.
- Use the article's DOI or PubMed page for the abstract and metadata, if those are accessible.
- Use the Europe PMC REST API or the NCBI E-utilities for the metadata and abstract, if you can run a command-line request through your own environment.

I could not read the article. Fetching https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12278729/ returned a 301 redirect to https://pmc.ncbi.nlm.nih.gov/articles/PMC12278729/. That address returned HTTP 200, but the body is a "Checking your browser - reCAPTCHA" interstitial (176 characters), not the article. No title, authors, DOI, abstract, patient data, variants, or citations were retrieved, so I have nothing to report from the paper.

Sending the same URL again would most likely hit the same challenge. I did not try other mirrors or routes to get around it. If you can access the page in a browser, or give me a different source such as the full text from the journal site or Europe PMC, I can fetch that and extract the items you listed.

Pages read: https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12278729/ (redirected), https://pmc.ncbi.nlm.nih.gov/articles/PMC12278729/ (reCAPTCHA interstitial).

PMC pages are blocked by a captcha, so I'm getting the same papers from other copies: Europe PMC and the publisher sites.

The Europe PMC full-text XML loaded (HTTP 200), so I did not need the search fallback. The first 39,914 of 80,147 characters are verbatim article text. The rest was returned only as a model-written summary, and that summary conflicts with the verbatim text in places. I rely on the verbatim portion below and flag the summary-only items.

Final URL read: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4806221/fullTextXML

Quotes are kept under 125 characters because the source is non-preapproved.

**1. Identifiers and abstract**
- PMID: 26917597 (verbatim XML metadata; the summary wrongly said it was absent)
- DOI: 10.1093/brain/aww014
- Title: "CCDC88A mutations cause PEHO-like syndrome in humans and mouse." Brain 2016; 139(4):1036-1044.
- Abstract: the full abstract exceeds the quote limit, so I give its key sentences. It states that "a homozygous frame-shift deletion in CCDC88A (c.2313delT, p.Leu772*ter)" was found, and that "Analysis of cDNA extracted from patient lymphocytes unexpectedly failed to show non-sense mediated decay." It also says the mutation "produces a truncated protein lacking the crucial C-terminal half of CCDC88A (girdin)." On the mouse, it states "These mice had mesial-temporal lobe epilepsy, microcephaly and corpus callosum deficiency." Full text is at the DOI.

**2. Family (verbatim)**
- Ethnicity: "The family were ethnic white Caucasians." (The summary's "British origin" is not in the verbatim text.)
- Consanguinity: yes. "each set of parents were first cousins," in two related nuclear families.
- Number affected: three children (Patients 1, 2, 3). The parents were healthy.
- Sex and ages: not in the verbatim portion. Patient 1 is shown "at age 6 years" in the Figure 1 legend. Supplementary histories were not in the fetched text.

**3. Clinical features (Results text and Table 1)**
- Onset and hypotonia: all presented at birth with "microcephaly ... and moderately severe hypotonia." Microcephaly was -3 to -4 SD at birth and -5 to -6 SD by 3 years.
- Seizures: "All developed seizures associated with anoxia presenting at birth or by 1 month." These "progressed to flexion infantile spasms with hypsarrhythmia on EEG within the first year." Later they became "tonic/clonic by the third year," and status epilepticus occurred at least once in all three.
- Edema: Table 1 lists oedema of face and limbs as present in all three. The text says "Puffiness of the maxillary region ... and the dorsum of the hands and feet was present from birth."
- Vision: "All had moderate optic atrophy but otherwise a normal retina on fundoscopy." One had minor bilateral megalocornea. Table 1 records absent or early loss of visual fixation as present in all three.
- MRI: "widespread coarse pachygyria" (posterior worse), polymicrogyria in the sylvian fissures, dilated ventricles, hypoplastic corpus callosum, subependymal cysts, and hypoplastic pons. One child had a "small cerebellum" at 3 months.
- Dysmorphism: the text says "Excepting the microcephaly, they were not dysmorphic." Table 1 lists subtle dysmorphic features in all three, and Figure 1B shows characteristic faces. These conflict.
- Cognition and motor: "profound cognitive delay" and "severe motor delay," with central hypotonia and peripheral hypertonia. Kyphoscoliosis and hip flexion deformity developed in two by 3 years.
- Dysmyelination on MRI: no in Patients 1 and 2 (scanned in the first year, so not assessable). Yes in Patient 3.
- Death or current age: not in the verbatim portion. The Introduction says "most patients dying before 10 years," which is a general statement about PEHO.

**4. Variant nomenclature and molecular findings**
- cDNA: c.2313delT (frameshift). Protein: p.Leu772X, creating "a TAG stop codon at the site of the frameshift." Located in exon 15 (Figure 2 legend).
- Transcript: not stated in the verbatim portion. Mutation found by exome sequencing, confirmed by Sanger. Not in 1000 Genomes or ExAC, and not in ">200 ethnically matched control chromosomes."
- NMD: the authors expected NMD but "we were unexpectedly able to identify a reduced amount of full length mRNA, carrying the p.Leu772X in the lymphocytes of Patient 1." They also excluded abnormal splicing.
- Truncation: in HEK293 cells, wild-type HA-girdin ran at "∼250 kDa," while the mutant gave "a truncated product of around 105 kDa." The authors state the mutant "lacks the membrane binding and actin binding domains" (Figure 2 legend). They judge it "highly likely" to be a complete knockout, and say that producing the truncated protein in vivo is "the unlikely event."

**5. Mouse knockout (Ccdc88a)**
- Strain: the knockout was previously reported by Kitamura et al. 2008 and Asai et al. 2012. The study used a conditional Nestin-Cre knockout (Ccdc88a flox/flox; nes-Cre+) compared with wild-type/flox nes-Cre(-) controls.
- Epilepsy: "mesial-temporal lobe epilepsy," reported previously and "again found."
- Survival: "postnatal lethality," with mice "underweight at death" (Asai 2012).
- Microcephaly: cKO cerebrum projected area "was significantly smaller" than control at P21. Cerebellar area was similar.
- Corpus callosum: "a significant developmental defect in the caudal end of corpus callosum in knockout mice" at P0.
- Cortical layers: no polymicrogyria-like lesions. Layer markers showed no abnormal structure, "except that staining intensity of Ctip2 was slightly less in knockout mice."
- Optic nerve: no significant difference in cross-sectional area (P = 0.384).
- Hippocampus and neuronal migration: not in the verbatim portion, which stops in the Figure 3 legend. The verbatim text cites Asai 2012 for "neuronal migration defects which result in hypoplasia of the olfactory bulb, granule cell dispersion in the dentate gyrus."
- The summary's claim of "a minor (layer 5) cortical lamination defect" conflicts with the verbatim Ctip2 result, so I have not used it.

**6. Mechanistic findings**
- Girdin (CCDC88A) "has previously been demonstrated as a binding partner of Akt and to play essential roles in the migration of fibroblasts, endothelial cells, cancer cells and neuronal cells." These are cited from prior work.
- The C-terminal domain binds actin and Akt, along with Par-3, receptor tyrosine kinases, and Gαi3. The authors say the stop codon "lies downstream" of the guanine nucleotide exchange domain and membrane-binding region.
- The paper's own experiments in the verbatim portion test pathogenicity by protein size and expression only. They do not test Akt, actin, or migration directly. The summary's statements on those topics come from the cited work and are not verified here.

**Caveat on the summary:** the summary contains claims not found in the verbatim text, including "British origin," "early demise," "layer 5" lamination, and "nonsense mediated decay" as a conclusion. Treat any summary-only claim as unverified. The remaining text, including Methods details and Supplementary material, was not read.

The BMC URL redirects to Springer Link under the same DOI, so I'll fetch that address.

The Springer link redirects to an identity-provider login flow (`idp.springer.com`), not to the article, so I did not follow it. I'll try the Europe PMC fallback.

The Europe PMC result gives verbatim text for the first 39,913 of 96,368 characters, then a model-written summary of the rest. I'll read the remainder verbatim with the offset parameter so the ACMG, mechanism, and differential-diagnosis parts rest on page text, not the summary.

I read the article's full text on Europe PMC, but I could not reproduce the abstract verbatim. The Europe PMC page is from a non-preapproved source, which limits quotes to 125 characters each, so the abstract and title are paraphrased below. The text is also incomplete: the last part of the reference list was not readable verbatim, so the ACMG classification and the full list of prior cases could not be verified.

**Sources**
- Original PMC URL (`https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11437638/`): 301 to `https://pmc.ncbi.nlm.nih.gov/articles/PMC11437638/`, which returned an HTTP 200 browser-verification page, not the article.
- BMC URL (`https://ijponline.biomedcentral.com/articles/10.1186/s13052-024-01766-y`): 301 to `https://link.springer.com/article/10.1186/s13052-024-01766-y`, which returned 303 to an identity-provider login (`idp.springer.com`). I did not follow the login redirect.
- Europe PMC (`https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11437638/fullTextXML`): HTTP 200, the full XML. Verbatim text covered the first 79,826 of 96,368 characters. The final 16,542 characters came back only as a model-written summary, which I did not use for any finding.

**Metadata (verbatim from the XML)**
- PMID: 39334473
- DOI: 10.1186/s13052-024-01766-y
- PMCID: PMC11437638
- Journal: Italian Journal of Pediatrics (Ital J Pediatr) 2024;50:193, epub 27 Sep 2024. Received 18 Mar 2024, accepted 16 Sep 2024.
- Authors: Sorina-Mihaela Papuc, Adelina Glangher, Alina Erbescu, Oana Tarta Arsene, Aurora Arghir (corresponding), Magdalena Budisteanu. Papuc and Glangher contributed equally.
- Title: paraphrased, since the full title exceeds 125 characters. It describes a case report of a novel patient with a PEHO-like phenotype and CCDC88A pathogenic variants.

**Abstract (paraphrased)**
- Background: CCDC88A encodes the actin-binding protein Girdin. Biallelic protein-truncating variants have been linked to a PEHO-like syndrome. The authors say three consanguineous families with homozygous loss-of-function variants had been reported to date. Shared features include microcephaly, neonatal hypotonia, seizures, profound developmental delay, face and limb edema, and dysmorphic features.
- Case: a child from a nonconsanguineous family with profound global developmental delay, severe epilepsy, and brain malformations, including subcortical band heterotopia. Two heterozygous pathogenic variants in trans, affecting the coiled-coil and C-terminal domains.
- Conclusions: the authors compare their patient with previously reported CCDC88A patients and stress common phenotypes, including cortical malformations, that warrant screening of this gene.
- Keywords: epileptic encephalopathy; cortical brain malformations; novel biallelic variants; global developmental delay.

**Patient details (verbatim sections; quotes kept short)**
- Sex: boy. Age at report: two years, ten months.
- Ethnicity: not stated. The family is described as nonconsanguineous.
- Birth: full-term, birth weight 3120 g, Apgar 9. Prenatal ultrasound at 29 weeks showed ventriculomegaly.
- Dysmorphism at birth: hypertelorism, wide nasal root, micro retrognathia, short neck, micro-pupils, microcephaly. At two months: hypertelorism and epicanthus.
- Seizure onset: within the first hour of life, neonatal onset.
- Seizure types at onset, each brief (about 20 s): bilateral hypertonia with skin hyperemia, disorganized eye movements and masticatory automatisms; disorganized eye movements with masticatory automatisms; right-sided clonic facial movements.
- Seizure types at last evaluation: fixed gaze with oral automatisms (about 20 s), and bilateral clonic movements lasting seconds, sometimes following the first type.
- EEG: "alternating periods of hypsarrhythmia with suppression bursts."
- MRI (1.5T): superior frontoparietal lissencephaly, subcortical band heterotopia (double cortex), partial agenesis of the corpus callosum with filiform genum, and bilateral enlargement of the occipitotemporal lateral ventricles (colpocephaly).
- Edema: not reported for this patient. The discussion says the phenotype overlaps with prior patients "except for edema and optic nerve atrophy."
- Optic findings: "no eye fixation" at two months. Optic atrophy not reported.
- Microcephaly: OFC 35 cm (-2.8 SD) at two months; OFC 42 cm (-4.5 SD) at the last evaluation.
- Hypotonia: severe generalized hypotonia at two months; central hypotonia at last evaluation.
- Development: profound global developmental delay, with a mental age under one month at two months.
- Growth: at two months, weight 3400 g (-3 SD), height 58 cm. At last evaluation, weight 11 kg (-2.2 SD), height 82 cm (-2.1 SD). Feeding difficulties and failure to thrive.
- Treatments: phenobarbital, levetiracetam and valproic acid, with no seizure control. ACTH was not given because of recurrent respiratory infections. The family refused a ketogenic diet.

**Variants (verbatim)**
- Reference: NM_001135597.1 and NP_001129069.1.
- Variant 1: c.1942del, p.Ile648Ter. A single-nucleotide deletion in exon 15. Maternally inherited. Heterozygous.
- Variant 2: c.4158_4159dup, p.Pro1387LeufsTer12. A two-nucleotide duplication in exon 24. Paternally inherited. Heterozygous.
- The authors describe the variants as "deleterious" and say they are in trans.
- ClinVar accessions: VCV001365714.3 and VCV001435609.3.
- Testing: an Invitae 308-gene epilepsy NGS panel, plus array-CGH and Sanger confirmation. DCX sequencing and array-CGH found no relevant variants.
- ACMG classification and criteria: not stated in the verbatim text I read.

**Table of previously reported CCDC88A patients (verbatim Tables 1 and 2)**
- Nahorski et al. (PMID 26917597): patients 1–3, one family. Variant c.2313delT (p.Leu772Ter), homozygous, exon 15, coiled-coil domain. Seizure onset in the first weeks; complex focal seizures, generalized tonic-clonic seizures and infantile spasms; EEG hypsarrhythmia; no response to antiseizure drugs.
- Abdulkareem et al. (PMID 30392057): patients 4–5, two siblings from a Saudi family. Variant c.1292G>A (p.Trp431Ter), homozygous, exon 12, coiled-coil domain. Onset in the first weeks; seizure types and EEG not available; no response to antiseizure drugs. The body text cites this report as 2018, but the reference list gives Neurol Sci 2019;40(2):299–303.
- Issa et al. (PMID 37798908): patient 6, a girl from an Egyptian family. Variant c.1795_1798del (p.Thr599ValfsTe4 as printed), homozygous, exon 15, coiled-coil domain. Onset in the second month; no complex focal seizures; generalized tonic-clonic seizures and infantile spasms; generalized epileptogenic discharges; no response to antiseizure drugs.
- The discussion says all children were born to consanguineous parents, and that optic atrophy was seen in five of six patients.
- Duan et al.: not found in the verbatim reference list I read (references 1–18). The references after 18 were not readable verbatim, so this is unverified.

**Mechanism (verbatim discussion)**
- The authors say Nahorski et al. found the variant mRNA was present in the proband's blood and was not degraded by nonsense-mediated decay, but that expression was lower than in the parents.
- Cloning studies showed a truncated protein, which the authors call "the most likely mechanism of the disease."
- They conclude the C-terminal region is critical for normal Girdin function.
- Mouse data: Ccdc88a knockout animals show mesiotemporal lobe epilepsy, postnatal growth retardation and early lethality. Knockout brains showed microcephaly and corpus callosum anomalies.
- Girdin interacts with DISC1 and, with AKT1 and actin beta, forms a module for tangential migration of cortical interneurons. The authors also cite its role in cilia positioning (Nechipurenko et al.).

**Differential diagnosis (verbatim discussion)**
- The authors say PEHO-like syndrome should be distinguished from early-onset developmental and epileptic encephalopathies with neonatal onset, such as early-infantile DEE and infantile epileptic spasms syndrome.
- Genetic causes listed: SCN2A, SCN8A, KCNQ2, TSC1, TSC2, ARX, STXBP1, CDKL5, and whole-chromosome anomalies such as trisomy 21.
- Non-genetic causes they say they excluded: congenital infection (TORCH tests), metabolic disease (no malformations on MRI), and hypoxic-ischemic encephalopathy.
- A diagnostic workflow appears in Figure 3, which I could read only as its caption: "Diagnostic workflow of developmental and epileptic encephalopathies with early onset."
- ZNHIT3 is not mentioned in the verbatim text I read.

**Sections not read verbatim:** the last part of the reference list (after reference 18), the ACMG classification, and any text after the reference cutoff.

The full-text XML was cut off partway through, and the rest was a model summary. I'll read the unread sections verbatim, starting at the offset the tool reported and at the later offset it also gave.

The paper is Lehtonen J et al., Hum Mol Genet 2025 (the Europe PMC full text). Most requested fields are covered, but some parts were only available as a model summary or were cut off, and I flag those below. Quotes are kept under 125 characters, so I have paraphrased the abstract rather than reproducing it.

**Bibliographic**
- Title: "Genome sequencing reveals CCDC88A variants in malformations of cortical development and immune dysfunction."
- Authors: Lehtonen J, Hakonen AH, Hassinen A, Lurås SI, Kaustio M, Glumoff V, Hinrichsen F, Li W, Sulonen AM, Wickman S, Almusa H, Polso M, Palomäki M, Kivirikko S, Avela K, Heiskanen K, Pietiäinen V, Aittomäki K, Saarela J (corresponding author).
- Journal: Hum Mol Genet 2025 Jul;34(15):1294–1312. Received 2024 Apr 22, accepted 2025 Apr 22, published 2025 May 22.
- DOI 10.1093/hmg/ddaf081. PMID 40401444. PMCID PMC12278729.

**Abstract (paraphrased, short quotes only)**
- Goal: find the genetic cause in two siblings with malformations of cortical development (MCD), microcephaly, epilepsy, intellectual disability and infection susceptibility.
- Genome sequencing found a missense variant and an intragenic deletion (exons 14–16), compound heterozygous.
- Fibroblast work: girdin-deficient cells "proliferated faster and migrated slower than controls," and were smaller, with disrupted actin remodeling.
- CRISPR knockout in control fibroblasts reproduced these findings.
- Siblings had reduced monocytoid and plasmacytoid dendritic cells. Quote: "suggesting compromised immunity due to girdin deficiency."

**Patients**
- Two affected siblings, a brother (P1) and a sister (P2), born at term to non-consanguineous parents. The parents are described as Finnish in the affiliations and the summary, but the verbatim text cuts off at "non-consanguine."
- Ages from the verbatim text: P1 was 15 at the time of the infection count and was hospitalized at 6 years 2 months. P2 was 11 at the time of the infection count and developed inflammatory bowel disease at 8. P1's fibroblasts were taken at age five.
- Infections (verbatim): "over 30 infections requiring antibiotic treatment." P1 had 9 otitis media and at least 11 pneumonias. P2 had 18 otitis media and at least 6 pneumonias. P1 was hospitalized for 9 days with varicella zoster and adenovirus.
- Microcephaly: verbatim "postnatal onset microcephaly." The summary describes it as progressive.
- Seizures and onset ages come only from the model summary, not verbatim. The verbatim text says "severe epilepsy."
- Intellectual disability: verbatim "profound ID" and "profound psychomotor retardation" (discussion). The summary adds absent speech.
- MRI, verbatim: "absent or reduced gyration, dysgyria, and polymicrogyria," plus "hypoplasia of the pons, and a thin corpus callosum." The summary adds ventriculomegaly, intraventricular cysts, and bilateral parietal lesions in P1 at 7y11m.
- Optic atrophy is mentioned in the discussion, attributed to retrograde degeneration.
- Immune findings, verbatim: "reduced number of monocytoid and plasmacytoid dendritic cells." Also "a reduced percentage of regulatory T cells." IgG was elevated in P2. Vaccine response was poor. Treg suppression was normal.
- No dendritic cell or lymphocyte counts were in the text I could read. These are in Supplementary Tables S5 and S6, which I did not access.

**Variants**
- Missense: NM_001135597.1:c.929A>C, p.Asp310Ala, maternally inherited. The abstract cites NM_018084 for the same change, which is an inconsistency in the paper.
- Deletion: paternally inherited, exons 14–16, 9796 bp, NC_000002.11:g.55556194_55565990del, confirmed by capillary sequencing. The deletion's protein effect is p.Glu508*. Its transcript is not stated.
- Population data: absent from gnomAD v2.1.1 outside Finns, with MAF 0.0000924 in Finns. The in-silico scores are verbatim: "rejected substitutions scores were > 0.9609; 0.594; 29.6; and 5.26" (AlphaMissense, REVEL, CADD, GERP++).
- ACMG classification and criteria: not reported in the text I read.

**Functional studies**
- Western blot: full-length missense-allele girdin was about 50% of control levels, "corresponds to an expression level of a heterozygous allele." A faint truncated band of about 59 kDa was seen.
- RT-PCR: "nonsense-mediated decay was incomplete."
- Proliferation: P1 proliferated faster than all controls (P ≤ 0.0001 against the youngest control).
- Migration: "P1 fibroblasts migrated slower than any of the control fibroblasts."
- Cell size: smaller than all controls (mean 1558 vs 2149–2599 µm²; P ≤ 0.0001).
- Actin: longer and more extensive filaments. The discussion describes "the actin network is sparse with few crosslinks."
- Focal adhesions: about 0.7 per cell in P1 vs 1.2, 3.2 and 2.5 in controls.
- Endolysosomes: EEA1, LAMP1/2, LIMP and TfR accumulated perinuclearly. Vesicles were smaller and fewer.
- EGF stimulation raised TfR perinuclear accumulation by 9.1% in P1, against 5.3% and 4.7% in two controls.
- CRISPR knockout, in three control lines:
  - RT-qPCR knockdown was 90%, 74% and 91%. Protein reduction was 87%, 89% and 87%.
  - Proliferation increased. The discussion states the KO was "not as drastic" as in P1.
  - Knockouts lost lamellipodia and filopodia, with perinuclear vesicle accumulation.
  - The line GM08389 appears in the results, but the methods summary lists GM08398. This is an inconsistency.
  - Migration and cell size were not tested in the KO model.
- Akt/mTOR: not tested. The discussion only proposes that "our variants could negatively regulate the cell size through Akt/mTOR signaling."
- RNA-seq or transcriptomics: none in the sections I read. I did not read the full methods.

**Previously reported patients (intro and discussion)**
- Verbatim: "Homozygous truncating CCDC88A variants have been previously published in four families with variable details of phenotype description [26–29]."
- Ref 26: Nahorski MS et al. Brain 2016;139:1036–1044. "CCDC88A mutations cause PEHO-like syndrome in humans and mouse." Described as two consanguineous pedigrees with the first two refs. The discussion cites p.Leu772* from this work.
- Ref 27: Issa MY et al. Am J Med Genet A 2023;194:1–7. "Refining the phenotypic spectrum of CCDC88A-related PEHO-like syndrome." DOI 10.1002/ajmg.a.63425. Its variant is not named in the text I read.
- Ref 28: Abdulkareem AA et al. Neurol Sci 2019;40:299–303. "A novel homozygous nonsense mutation in CCDC88A gene cause PEHO-like syndrome in consanguineous Saudi family." The paper calls its clinical information "very little."
- Ref 29: Al-Kasbi G et al. Sci Rep 2022;12:1–12. An intellectual disability cohort of 118 Middle Eastern families. This paper also has "very little clinical information."
- Figure 1 legend lists earlier variants as p.(W431*), p.(T599Vfs*), p.(L772*) and c.2727+1G>a, with refs 26–29. The text does not say which variant belongs to which paper.
- The per-paper patient counts (Nahorski 3, Abdulkareem 2, Issa 1) and Table 1 come only from the model summary. Table 1 itself was not accessible.

**Gaps**
- Table 1 and the detailed clinical section between offsets 79826 and 139913 were only available as a model summary.
- Supplementary Tables S5 and S6 (immune counts) were not accessed.
- ACMG classification is not in the paper's text.

**URLs read**
- https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12278729/ (301 redirect)
- https://pmc.ncbi.nlm.nih.gov/articles/PMC12278729/ (reCAPTCHA interstitial, no content)
- https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12278729/fullTextXML (offsets 0, 39913 and 139913, with gaps as noted)
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:40401444&resultType=core&format=json (metadata)

# CCDC88A-related PEHO-like syndrome (PEHOL; OMIM:617507; MONDO:0020495): research report

**How this report was built and its limits.** The disease studied is the autosomal recessive PEHO-like syndrome caused by biallelic loss-of-function variants in **CCDC88A** (HGNC:25523; NCBI Gene 55704; chromosome 2p16.1). CCDC88A encodes **girdin**, also called GIV or APE. I did not research the classic Finnish PEHO syndrome (ZNHIT3) except as a differential diagnosis.

- **Sources read in full text (Europe PMC XML):** Nahorski 2016, Papuc 2024 and Lehtonen 2025. Parts of the Lehtonen paper (Table 1 and some clinical sections) came back only as a summary, and I flag those points.
- **Sources read as abstract or metadata only:** Issa 2023/24 and Abdulkareem 2019.
- **Gene background and mouse papers** are cited from abstracts and listings found by search.
- Direct NCBI/PMC access was blocked by a captcha and shell access to E-utilities was not permitted. PMIDs come from Europe PMC metadata or search results.
- **Quotes** are kept short because of source-reuse limits. Quoted fragments are verbatim.
- **Ontology IDs** (HPO, GO, CL, UBERON, CHEBI, NCIT) are my suggestions. They were not looked up in this session and should be checked before use.

---

## 1. Disease information

**Overview.** PEHO-like syndrome (PEHOL) is an ultra-rare, autosomal recessive developmental and epileptic encephalopathy. Its main features are:
- congenital or early postnatal microcephaly that gets worse over time;
- neonatal hypotonia;
- seizures starting in the newborn period or early infancy that progress to infantile spasms with hypsarrhythmia;
- profound developmental delay;
- puffiness (edema) of the face and limbs;
- optic atrophy or poor visual fixation;
- **malformations of cortical development**, such as pachygyria, polymicrogyria, lissencephaly or band heterotopia, together with corpus callosum hypoplasia and pontine hypoplasia.

The original report concluded that loss of CCDC88A is "a cause of the PEHO phenotype" (Nahorski et al., Brain 2016;139:1036–1044; PMID 26917597; DOI 10.1093/brain/aww014). The cortical malformations separate it from classic PEHO.

**Identifiers**

| Resource | ID |
|---|---|
| OMIM (phenotype) | 617507 "?PEHO syndrome-like" (the "?" means the gene–disease link was provisional at entry; [LOVD](https://databases.lovd.nl/shared/diseases/06468)) |
| MONDO | MONDO:0020495 ([GenCC](https://thegencc.org/genes/HGNC:25523)) |
| Orphanet | ORPHA:99807 "PEHO-like syndrome". This is a broad entity that is not specific to CCDC88A ([GenCC](https://search.thegencc.org/genes/HGNC:25523)) |
| MedGen | C1850056 ([MedGen](https://https.ncbi.nlm.nih.gov/medgen/C1850056)) |
| KEGG Disease | H02338 ([KEGG](https://www.kegg.jp/entry/H02338)) |
| ICD-10 / ICD-11 / MeSH | No specific code found. Possible parent codes are ICD-10 G40.4 or ICD-11 8A62 (epileptic encephalopathies); these are suggestions only and were not verified. |

**Synonyms:** PEHO syndrome-like; PEHOL; progressive encephalopathy with edema, hypsarrhythmia and optic atrophy-like syndrome; CCDC88A-related PEHO-like syndrome.

**Evidence base:** The information comes entirely from individual case reports and family studies (about 6–7 families). No registry or cohort data exist.

**Gene–disease validity (GenCC, CCDC88A):**
- Labcorp/Invitae: Strong, AR (2023-11-30)
- G2P: Moderate, AR (2025-07-02)
- Orphanet: Supportive, AR (2021-09-14)

([GenCC](https://thegencc.org/genes/HGNC:25523))

---

## 2. Etiology

**Cause.** The disease is fully genetic. It is caused by biallelic (homozygous or compound heterozygous) **loss-of-function variants in CCDC88A**: frameshift, nonsense, intragenic deletion, and in one case a missense variant in trans with a deletion (Section 4).

**Genetic risk factors**
- **Consanguinity:** the first three families were consanguineous.
  - Nahorski: "each set of parents were first cousins" (PMID 26917597).
  - Abdulkareem: consanguineous Saudi family (PMID 30392057).
  - Issa: "highly consanguineous couple" (PMID 37798908).
- Later families were non-consanguineous and compound heterozygous:
  - a Romanian(?) family in Papuc 2024 (PMID 39334473; ethnicity not stated);
  - a Finnish family in Lehtonen 2025 (PMID 40401444).

**Other factors**
- **Environmental risk factors:** none known.
- **Protective factors:** none known (genetic or environmental).
- **Modifier genes:** none known.
- **Gene–environment interactions:** none described.
- **Possible confounder:** in Nahorski, seizures were "associated with anoxia presenting at birth or by 1 month." This perinatal anoxia appears to be part of the disease presentation, not a separate cause.

---

## 3. Phenotypes

**Patients with confirmed molecular diagnoses reviewed:**
- Nahorski 2016: 3 patients.
- Abdulkareem 2019: 2 patients.
- Issa 2023/24: 1 patient, plus 5 deceased siblings with the same condition who were not genotyped.
- Papuc 2024: 1 patient.
- Lehtonen 2025: 2 patients.

Frequencies below are counts among the reported patients where I could retrieve them. Severity across the cohort is consistently severe to profound.

| Phenotype (suggested HPO) | Onset / course | Frequency and evidence |
|---|---|---|
| Microcephaly (HP:0000252); progressive microcephaly (HP:0000253) | Congenital or postnatal; progressive | All reported patients. Nahorski: −3 to −4 SD at birth, worsening to −5 to −6 SD by 3 years. Papuc: −2.8 SD at 2 months, −4.5 SD at about 2y10m. Issa: "postnatal microcephaly." Lehtonen: "postnatal onset microcephaly." |
| Neonatal hypotonia (HP:0001319); central hypotonia with peripheral hypertonia (HP:0001290 / HP:0001276) | Birth | Nahorski 3/3: "moderately severe hypotonia." Papuc: severe generalized hypotonia. |
| Seizures (HP:0001250), neonatal onset (HP:0032812) | Birth to 2 months | All patients. Nahorski: seizures "at birth or by 1 month." Papuc: onset in the first hour of life. Issa: second month. |
| Infantile spasms (HP:0012469) and hypsarrhythmia (HP:0002521) | First year | Nahorski: spasms "with hypsarrhythmia on EEG within the first year." Papuc: "alternating periods of hypsarrhythmia with suppression bursts." Issa: spasms with generalized epileptiform discharges. |
| Generalized tonic-clonic seizures (HP:0002069); status epilepticus (HP:0002133); focal seizures with automatisms (HP:0007359) | Third year onward | Nahorski: seizures became tonic-clonic by the third year, and status epilepticus occurred at least once in all 3. |
| Drug-resistant epilepsy (HP:0032106?) | Persistent | No response to antiseizure drugs in all patients tabulated by Papuc (PMID 39334473). |
| Profound global developmental delay or intellectual disability (HP:0001263; HP:0002187) | Infancy; static to progressive | All. Lehtonen: "profound ID." |
| Edema of face and limbs (HP:0000969; facial HP:0000282; dorsum of hands/feet HP:0010741 pedal edema) | From birth | Nahorski 3/3: "Puffiness of the maxillary region … and the dorsum of the hands and feet." Abdulkareem: "pedal edema." Absent in Papuc's patient and not mentioned for Lehtonen's. |
| Optic atrophy (HP:0000648); poor or absent visual fixation (HP:0007663-type, check) | Infancy | Nahorski 3/3: "moderate optic atrophy." Present in 5/6 of the patients reviewed by Papuc. Papuc's patient: "no eye fixation." Issa: "poor visual responsiveness." |
| Pachygyria (HP:0001302), polymicrogyria (HP:0002126), lissencephaly (HP:0001339), subcortical band heterotopia (HP:0032409, check) | Congenital | Nahorski: "widespread coarse pachygyria" (posterior worse) and sylvian polymicrogyria. Papuc: frontoparietal lissencephaly with band heterotopia. Issa: abnormal gyration with failure of insular opercularization. Lehtonen: "absent or reduced gyration, dysgyria, and polymicrogyria." |
| Corpus callosum hypoplasia or partial agenesis (HP:0002079 / HP:0001338) | Congenital | Nahorski, Papuc, Issa (hypogenesis) and Lehtonen ("thin corpus callosum"). |
| Ventriculomegaly or colpocephaly (HP:0002119 / HP:0030048) | Prenatal or congenital | Nahorski: dilated ventricles. Papuc: prenatal ventriculomegaly at 29 weeks and colpocephaly. Issa: colpocephaly. |
| Pontine or brainstem hypoplasia (HP:0012110) | Congenital | Nahorski, Issa and Lehtonen. |
| Cerebellar or vermis hypoplasia or atrophy (HP:0001321 / HP:0001320) | Variable | Nahorski: small cerebellum in 1 patient. Abdulkareem: "cerebellar atrophy." Issa: hypoplastic vermis. |
| Subependymal cysts (HP:0002418?); hypomyelination or dysmyelination (HP:0003429?) | Variable | Nahorski: subependymal cysts; dysmyelination in Patient 3. |
| Subtle dysmorphism: hypertelorism (HP:0000316), epicanthus (HP:0000286), micro- or retrognathia (HP:0000278), short neck (HP:0000470), wide nasal root | Birth | Papuc 1/1. Nahorski is internally inconsistent: the text says "not dysmorphic," while Table 1 lists subtle features. |
| Megalocornea (HP:0000485) | Birth | Nahorski 1/3. |
| Kyphoscoliosis (HP:0002751); hip flexion contracture | By 3 years; progressive | Nahorski 2/3. |
| Feeding difficulties and failure to thrive (HP:0011968; HP:0001508) | Infancy | Papuc. |
| Recurrent infections: otitis media (HP:0000403), pneumonia (HP:0006532); poor vaccine response; reduced plasmacytoid dendritic cells | Childhood | Lehtonen 2/2: ">30 infections requiring antibiotic treatment." Papuc: recurrent respiratory infections. |
| Inflammatory bowel disease (HP:0002037) | Age 8 | Lehtonen 1/2. |

**Quality of life:** No formal quality-of-life measures (EQ-5D, SF-36, PROMIS) have been reported. Patients are completely dependent, with drug-resistant epilepsy, feeding difficulty, visual impairment and orthopedic complications. Most of Issa's affected siblings died (Section 11).

---

## 4. Genetic and molecular information

**Gene.** CCDC88A, also called girdin, GIV or APE (HGNC:25523; NCBI Gene 55704; 2p16.1). The phenotype MIM is 617507; I did not retrieve the gene MIM number.

**Reported variants** (reference transcript NM_001135597.1 where stated)

| Variant | Type | Zygosity / family | Domain | Source |
|---|---|---|---|---|
| c.2313delT, p.Leu772* (exon 15) | Frameshift creating an immediate TAG stop | Homozygous; white Caucasian, consanguineous; 3 patients | Coiled-coil | PMID 26917597 |
| c.1292G>A, p.Trp431* (exon 12) | Nonsense | Homozygous; Saudi, consanguineous; 2 siblings | Coiled-coil | PMID 30392057 |
| c.1795_1798delACAA, p.Thr599ValfsTer4 (exon 15) | Frameshift | Homozygous; Egyptian, consanguineous; 1 patient (+5 deceased siblings) | Coiled-coil | PMID 37798908 |
| c.1942del, p.Ile648Ter (exon 15) (maternal) + c.4158_4159dup, p.Pro1387LeufsTer12 (exon 24) (paternal) | Frameshifts | Compound heterozygous; non-consanguineous; 1 patient. ClinVar VCV001365714 and VCV001435609 | Coiled-coil and C-terminal | PMID 39334473 |
| c.929A>C, p.Asp310Ala (maternal) + 9,796-bp deletion of exons 14–16, NC_000002.11:g.55556194_55565990del, predicted p.Glu508* (paternal) | Missense + intragenic deletion | Compound heterozygous; Finnish, non-consanguineous; 2 siblings | — | PMID 40401444 |
| c.2727+1G>A | Canonical splice-site | Listed among earlier variants in the Lehtonen Fig. 1 legend. Probably from Al-Kasbi et al. 2022 (Omani intellectual disability cohort, PMID 36344539), but I could not confirm the attribution. | — | PMID 40401444 |

**Classification and allele frequency**
- Lehtonen reports in-silico scores for p.Asp310Ala of AlphaMissense >0.96, REVEL 0.594, CADD 29.6 and GERP++ 5.26.
- p.Asp310Ala is absent from gnomAD v2.1.1 outside Finns, with MAF 0.0000924 in Finns.
- c.2313delT is absent from 1000 Genomes and ExAC and from more than 200 matched control chromosomes (PMID 26917597).
- c.1292G>A is absent from 100 controls (PMID 30392057).
- None of the papers I read state formal ACMG classifications. ClinVar records exist for the Papuc variants, but I did not retrieve their classification.

**Origin:** All variants are germline; somatic origin is not relevant here.

**Functional consequence: loss of function**
- Nahorski: lymphocyte cDNA "unexpectedly failed to show non-sense mediated decay." There was "a reduced amount of full length mRNA." When expressed, the mutant made a ~105 kDa product instead of the ~250 kDa wild type, and it "lacks the membrane binding and actin binding domains." The authors judged the variant "highly likely" to act as a complete knockout.
- Lehtonen: "nonsense-mediated decay was incomplete." Full-length protein from the missense allele was about 50% of control, and a faint ~59 kDa truncated band was seen.

**Modifiers, epigenetics and chromosomal abnormalities**
- No modifier genes are known.
- No epigenetic data exist.
- No chromosomal abnormalities have been reported other than the intragenic deletion. Array-CGH in the Papuc patient was normal.

---

## 5. Environmental information

There are no known environmental, lifestyle or infectious causes; this section does not apply. Note that Lehtonen describes infection susceptibility as a *consequence* of the disease (Section 6).

---

## 6. Mechanism and pathophysiology

### Causal chain

1. **Biallelic truncating, deletion or (rarely) missense CCDC88A variants** lead to loss of full-length girdin. In patient cells, mRNA is reduced but not abolished because NMD is incomplete. Any truncated product lacks the C-terminal half (PMID 26917597; PMID 40401444). *[Demonstrated in patient cells and in transfected cells.]*
2. Loss of the C-terminal region removes the **actin-binding domain, the phosphoinositide/membrane-binding region, the Akt phosphorylation site (Ser1416) and the Gαi guanine-nucleotide exchange factor (GEF) motif**. This leads to loss of the Akt–girdin–actin signaling link.
   - Girdin is an actin-binding Akt substrate needed for stress fiber and lamellipodia formation. "Akt phosphorylates serine at position 1416," and phosphorylated girdin collects at the leading edge of migrating cells (Enomoto et al., Dev Cell 2005;9:389–402; PMID not retrieved).
   - GIV is a nonreceptor GEF for Gαi "that regulates Akt signaling" (Garcia-Marcos et al., PNAS 2009;106:3178–3183; [PMC2651282](https://pmc.ncbi.nlm.nih.gov/articles/PMC2651282)).
   - *[Demonstrated in vitro; that this happens in patients is inferred.]*
3. These changes impair actin cytoskeletal remodeling, lamellipodia and filopodia formation, focal adhesions and directed cell migration.
   - Patient fibroblasts "proliferated faster and migrated slower than controls," were smaller, and had fewer focal adhesions (about 0.7 per cell vs 1.2–3.2 in controls).
   - Patient fibroblasts showed perinuclear accumulation of endolysosomes (EEA1, LAMP1/2, TfR).
   - CRISPR knockout fibroblasts lost lamellipodia and filopodia (PMID 40401444).
   - *[Demonstrated in human fibroblasts.]*
4. Disrupted migration of neurons and neuroblasts leads to **malformations of cortical development** (pachygyria, polymicrogyria, lissencephaly or band heterotopia), callosal hypoplasia and microcephaly.
   - Girdin knockout mice show granule cell dispersion and "overextended migration" in the dentate gyrus (Enomoto 2009, Neuron 63:774–787; PMID 19778507).
   - They also show defective neuroblast chain migration in the rostral migratory stream (Wang et al., J Neurosci 2011; PMID 21632933 as listed in search results) and olfactory bulb hypoplasia (Asai 2012, BBRC 426:533–538).
   - Papuc cites a module of girdin, AKT1 and β-actin in tangential migration of cortical interneurons, and girdin's interaction with DISC1.
   - Nestin-Cre conditional knockout mice have a smaller cerebrum and a caudal corpus callosum defect (PMID 26917597).
   - *[Neuronal migration defects demonstrated in mice. That they cause human cortical malformations is inferred; the mouse does not show polymicrogyria.]*
5. Cortical and hippocampal malformation leads to **epileptogenesis**: neonatal seizures, then infantile spasms with hypsarrhythmia, then drug-resistant tonic-clonic seizures. Knockout mice have "mesial-temporal lobe epilepsy" (PMID 26917597). *[Correlative.]*
6. Brain malformation and epileptic encephalopathy lead to **profound developmental delay, hypotonia and cortical visual impairment**. Lehtonen attributes optic atrophy to retrograde degeneration (*inferred*).
7. **Branch: immune system.** Girdin deficiency is associated with reduced monocytoid and plasmacytoid dendritic cells, fewer regulatory T cells and poor vaccine responses, which lead to recurrent infections ("suggesting compromised immunity due to girdin deficiency," PMID 40401444). *[Associative; 2 patients.]*
8. **Branch: blood vessels (mouse only).** Girdin is needed for VEGF-mediated postnatal angiogenesis; knockout mice show impaired vessel remodeling in the retina (Kitamura 2008, Nat Cell Biol 10:329–337; PMID 18264090). This has not been shown in patients. Whether the mechanism of the edema involves blood vessels or lymphatics is **unknown**.
9. **Branch: primary cilia (minor).** Papuc cites girdin's role in cilia positioning (Nechipurenko et al.); its relevance to the disease is unproven.

### Checklist of mechanism categories

**Pathways:**
- PI3K–Akt signaling (GO:0043491)
- heterotrimeric G-protein / Gαi signaling (GO:0007186)
- VEGF-mediated angiogenesis (GO:0038084)
- actin cytoskeleton organization (GO:0030036)

**Cellular processes:**
- neuron migration (GO:0001764)
- dentate gyrus development (GO:0021542)
- cell migration (GO:0016477)
- lamellipodium assembly (GO:0030032)
- regulation of cell size (GO:0008361)
- endosome organization (GO:0007032)
- angiogenesis (GO:0001525)

**Molecular functions:**
- actin binding (GO:0003779)
- guanyl-nucleotide exchange factor activity (GO:0005085)
- phosphatidylinositol-4-phosphate binding (GO:0070273)

**Cell types (CL):**
- neuron (CL:0000540)
- dentate gyrus granule cell (CL:2000089, check)
- neuroblast (CL:0000031)
- cortical interneuron (CL:0010011, check)
- fibroblast (CL:0000057)
- plasmacytoid dendritic cell (CL:0000784)
- regulatory T cell (CL:0000815)
- endothelial cell (CL:0000115)

**Metabolic, epigenetic and omics data:** None. No metabolomic, transcriptomic, single-cell or CRISPR-screen data are specific to this disease. RNA-seq was not reported in the sections I read.

---

## 7. Anatomical structures affected

**Organs**
- **Primary: brain** (UBERON:0000955)
  - cerebral cortex (UBERON:0000956)
  - corpus callosum (UBERON:0002336)
  - lateral ventricles (UBERON:0002081)
  - pons (UBERON:0000988)
  - cerebellum and vermis (UBERON:0002037)
  - in mice: dentate gyrus (UBERON:0001885) and olfactory bulb (UBERON:0002264)
- **Eye:** optic nerve (UBERON:0000941)
- **Secondary:**
  - skin and subcutaneous tissue of the face, hands and feet (edema)
  - spine (kyphoscoliosis)
  - immune system (recurrent infections)
  - gut (IBD, 1 patient)

**Body systems:** nervous system, visual system, immune system, musculoskeletal system.

**Subcellular localization (GO Cellular Component):**
- actin cytoskeleton (GO:0015629)
- lamellipodium (GO:0030027)
- leading edge (GO:0031252)
- plasma membrane (GO:0005886)
- early and late endosome / lysosome (GO:0005769 / GO:0005764); perinuclear accumulation seen in patient cells

**Laterality:** Findings are bilateral and diffuse. In Nahorski's patients the pachygyria was worse posteriorly; polymicrogyria was in the sylvian fissures.

---

## 8. Temporal development

**Onset:** Congenital or neonatal.
- Microcephaly, hypotonia and edema are present at birth.
- Seizures start between the first hour of life and 2 months.
- Prenatal ventriculomegaly was seen in one case at 29 weeks (PMID 39334473).

**Progression**
- The disease is progressive. Microcephaly worsens, going from −3 to −4 SD at birth to −5 to −6 SD by 3 years.
- Seizures evolve from neonatal seizures to infantile spasms with hypsarrhythmia in the first year, then to tonic-clonic seizures and status epilepticus by about age 3.
- Kyphoscoliosis develops by age 3.
- The course is lifelong.

**Remission and critical periods:** No remissions have been reported. The neonatal and infantile period is the window for epilepsy management.

---

## 9. Inheritance and population

- **Inheritance:** autosomal recessive (OMIM, Orphanet, GenCC).
- **Penetrance:** appears complete in biallelic individuals, but the numbers are very small.
- **Expressivity:** variable.
  - Edema and optic atrophy are absent in some patients (Papuc).
  - Immune features were described only in the Finnish siblings.
  - The phenotype "spectrum" was refined by Issa (PMID 37798908).
- **Anticipation and germline mosaicism:** none reported.
- **Founder effects:** none proven. The Finnish missense variant has a gnomAD MAF of 0.0000924 in Finns and is absent elsewhere.
- **Carrier frequency:** unknown.
- **Prevalence and incidence:** unknown. Fewer than 10 published families. Orphanet's prevalence class for ORPHA:99807 was not retrieved.
- **Populations reported:** white Caucasian (presumed European), Saudi, Egyptian, possibly Omani, Romanian (presumed; not stated), and Finnish.
- **Sex:** both sexes affected.

---

## 10. Diagnostics

**Genetic testing**
- **Exome sequencing** has been the main method: Nahorski, Abdulkareem and Issa.
- **Epilepsy gene panels** work if CCDC88A is included. Papuc used the Invitae 308-gene panel with Sanger confirmation.
- **Genome sequencing** was needed to find the 9.8-kb intragenic deletion in the Finnish family (PMID 40401444). Genome sequencing or copy-number analysis is therefore recommended when only one variant is found.
- **Chromosomal microarray** helps rule out alternative diagnoses (normal in Papuc).
- Karyotype, FISH, mtDNA and repeat-expansion testing have no specific role.

**Imaging (MRI)**
- pachygyria, polymicrogyria, lissencephaly or band heterotopia
- callosal hypoplasia
- pontine or cerebellar hypoplasia
- colpocephaly
- subependymal cysts

**EEG:** hypsarrhythmia, burst-suppression, generalized epileptiform discharges.

**Eye examination:** fundoscopy for optic atrophy; assessment of visual fixation.

**Immunology (suggested by Lehtonen)**
- dendritic cell subsets
- regulatory T cells
- immunoglobulins (IgG was elevated in one patient)
- vaccine responses

**Functional testing in research settings:** fibroblast migration and actin assays; RT-PCR showing reduced transcript.

**Laboratory exclusions (Papuc):** TORCH infection screen and metabolic screening.

**Diagnostic criteria:** No criteria are specific to CCDC88A. Classic PEHO criteria (Salonen/Somer) are the historical framework; I did not retrieve them in this session.

**Differential diagnosis**
- **Classic PEHO syndrome (ZNHIT3):** usually has cerebellar atrophy and no major cortical malformation. This distinction is my inference; I did not retrieve ZNHIT3 sources.
- **Early-infantile DEEs and infantile epileptic spasms syndrome** (Papuc lists SCN2A, SCN8A, KCNQ2, TSC1/2, ARX, STXBP1, CDKL5 and trisomy 21).
- **Lissencephaly and band-heterotopia genes:** DCX was excluded in the Papuc patient.
- **Congenital infection** and **hypoxic-ischemic encephalopathy.**

**Screening:** No newborn or population screening exists. Cascade carrier testing and prenatal or preimplantation testing are possible once familial variants are known.

---

## 11. Outcome and prognosis

**Mortality**
- **Issa:** the five affected siblings had died. The disorder is described as a "lethal epileptic encephalopathy" (PMID 37798908).
- **Nahorski:** for PEHO in general, "most patients dying before 10 years." This is a statement about classic PEHO, not about CCDC88A-specific data.
- **Mouse:** germline knockouts show complete postnatal lethality (Asai 2012).
- No survival statistics exist.

**Morbidity**
- profound intellectual and motor disability
- drug-resistant epilepsy
- visual impairment
- kyphoscoliosis and contractures
- failure to thrive
- recurrent infections and pneumonia
- IBD

**Oldest reported patients:** about 15 years (Lehtonen P1). **Recovery potential:** none reported.

**Prognostic factors and biomarkers:** none established.

---

## 12. Treatment

There is no disease-specific therapy. Care is symptomatic.

**Antiseizure medications**
- Phenobarbital (CHEBI:8069; NCIT suggestion "Phenobarbital"), levetiracetam (CHEBI:6437) and valproic acid (CHEBI:39867) were given "with no seizure control" in the Papuc patient.
- ACTH (NCIT "Corticotropin") was withheld because of respiratory infections.
- The family refused the ketogenic diet (NCIT "Ketogenic Diet").
- All patients tabulated by Papuc were drug-resistant (PMID 39334473).

**Supportive care**
- feeding support or gastrostomy for failure to thrive (my inference)
- physiotherapy and orthopedic care for scoliosis and contractures
- visual rehabilitation
- infection prophylaxis and immunology follow-up (suggested by Lehtonen's findings; no protocol exists)

**Other therapies**
- Gene, cell, RNA and targeted therapies: none.
- Pharmacogenomics: none.
- Clinical trials: none identified. A ClinicalTrials.gov search was not performed because of tool limits.

---

## 13. Prevention

- **Primary prevention:** genetic counseling for 25% recurrence risk; carrier testing of relatives; prenatal diagnosis or PGT-M once both familial variants are known.
- **Population carrier screening:** not established.
- **Tertiary prevention:**
  - seizure control
  - prevention of aspiration and infections (consider immunologic evaluation and vaccination-response testing per Lehtonen)
  - scoliosis monitoring
- **Vaccines, behavioral, environmental and public-health measures:** none specific.

---

## 14. Other species and natural disease

- **Naturally occurring animal disease:** none found. I did not search OMIA directly.
- **Ortholog:** mouse *Ccdc88a* (girdin), used in knockout studies. The NCBI Gene ID for the mouse gene was not retrieved.
- **Conservation:** the Gαi-binding GEF motif is described as "evolutionarily conserved" (PNAS 2009, PMC2651282).
- **Zoonotic potential:** not applicable.

---

## 15. Model organisms

| Model | Phenotype | Recapitulation | Source |
|---|---|---|---|
| Germline *Ccdc88a* (girdin) knockout mouse | Complete postnatal lethality, growth retardation, neuronal migration defects, olfactory bulb hypoplasia, dentate granule cell dispersion; impaired retinal vessel remodeling and angiogenesis | Partial: lethality, migration defects | Asai 2012 BBRC 426:533; Kitamura 2008 (PMID 18264090); Enomoto 2009 (PMID 19778507) |
| Nestin-Cre conditional knockout (*Ccdc88a*^fl/fl; nes-Cre) | Phenotype "almost identical" to the germline knockout. Mesial temporal lobe epilepsy, smaller cerebrum (microcephaly), caudal corpus callosum defect; cerebellum and optic nerve normal; no polymicrogyria; only slightly reduced Ctip2 | Good for microcephaly, epilepsy and callosal defects. Does **not** reproduce optic atrophy, cortical malformations or edema | PMID 26917597; Asai 2012 |
| Rostral migratory stream studies in girdin-deficient mice | Defective neuroblast chain migration, independent of Akt phosphorylation at S1416 | Mechanistic | Wang 2011 J Neurosci (PMID 21632933); [PMC5491307](https://pmc.ncbi.nlm.nih.gov/articles/PMC5491307) |
| Patient fibroblasts and CRISPR-knockout control fibroblasts | Faster proliferation, slower migration, small cells, actin disorganization, fewer focal adhesions, perinuclear endolysosomes. The knockout was "not as drastic" as the patient cells. | Cellular model | PMID 40401444 |

**Limitations:** Mice do not develop human-type gyral malformations (they are lissencephalic), optic atrophy or edema. No zebrafish, iPSC or organoid models were found.

**Resources:** MGI, IMPC and MMRRC were not queried.

---

## Key references

- Nahorski MS et al. Brain 2016;139:1036–44. PMID 26917597. https://pubmed.ncbi.nlm.nih.gov/26917597/
- Abdulkareem AA et al. Neurol Sci 2019;40:299–303. PMID 30392057. DOI 10.1007/s10072-018-3626-5
- Issa MY et al. Am J Med Genet A 2024;194:226–232 (epub Oct 2023). PMID 37798908. DOI 10.1002/ajmg.a.63425
- Papuc SM et al. Ital J Pediatr 2024;50:193. PMID 39334473. https://ijponline.biomedcentral.com/articles/10.1186/s13052-024-01766-y
- Lehtonen J et al. Hum Mol Genet 2025;34:1294–1312. PMID 40401444. https://pubmed.ncbi.nlm.nih.gov/40401444/
- Al-Kasbi G et al. Sci Rep 2022;12:18862. PMID 36344539 (CCDC88A involvement not confirmed by me)
- Enomoto A et al. Neuron 2009;63:774–87. PMID 19778507
- Kitamura T et al. Nat Cell Biol 2008;10:329–37. PMID 18264090
- Enomoto A et al. Dev Cell 2005;9:389–402 (PMID not retrieved)
- Garcia-Marcos M, Ghosh P, Farquhar MG. PNAS 2009;106:3178–83. PMC2651282
- Asai M et al. BBRC 2012;426:533–8 (PMID not retrieved)
- GenCC CCDC88A: https://thegencc.org/genes/HGNC:25523
- MedGen: https://https.ncbi.nlm.nih.gov/medgen/C1850056
- KEGG: https://www.kegg.jp/entry/H02338
- LOVD: https://databases.lovd.nl/shared/diseases/06468

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 19 |
| Resolved | 19 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 7 |
| Quoted claims found in source | 6 |
| Quoted claims **not** found in source | 1 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 19 |
| On topic | 11 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMC:PMC2651282` *(abstract only)*: "that regulates Akt signaling"
  - Text part not found as substring: 'that regulates Akt signaling' (note: only abstract available for PMID:19211784, full text may contain this excerpt)

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.1093/brain/aww014`: "a cause of the PEHO phenotype"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 89 |
| Resolved | 83 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 6 |
| Terms whose name was checked | 34 |
| Terms named correctly | 23 |
| Terms named as a **different** term | 2 |
| Terms whose name is worth a second look | 9 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `GO:0038084` (1 mention) - the report calls it "VEGF-mediated angiogenesis"; GO calls it **vascular endothelial growth factor signaling pathway**
- `UBERON:0002081` (1 mention) - the report calls it "lateral ventricles"; UBERON calls it **cardiac atrium**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0012110` (1 mention) - the report calls it "Pontine or brainstem hypoplasia"; HP calls it **Hypoplasia of the pons**, and lists "Pontine hypoplasia" among its other names
- `HP:0002037` (1 mention) - the report calls it "Inflammatory bowel disease"; HP calls it **Inflammation of the large intestine**, and lists "Inflammatory bowel disease" among its other names
- `GO:0043491` (1 mention) - the report calls it "PI3K–Akt signaling"; GO calls it **phosphatidylinositol 3-kinase/protein kinase B signal transduction**, and lists "AKT signaling" among its other names
- `GO:0007186` (1 mention) - the report calls it "heterotrimeric G-protein / Gαi signaling"; GO calls it **G protein-coupled receptor signaling pathway**, and lists "dimeric G-protein coupled receptor signaling pathway" among its other names
- `CL:0000031` (1 mention) - the report calls it "neuroblast"; CL calls it **neuroblast (sensu Vertebrata)**, and lists "neuroblast" among its other names
- `UBERON:0000955` (1 mention) - the report calls it "Primary: brain"; UBERON calls it **brain**
- `UBERON:0002037` (1 mention) - the report calls it "cerebellum and vermis"; UBERON calls it **cerebellum**
- `UBERON:0000941` (1 mention) - the report calls it "Eye:** optic nerve"; UBERON calls it **cranial nerve II**, and lists "optic nerve" among its other names
- `GO:0031252` (1 mention) - the report calls it "leading edge"; GO calls it **cell leading edge**

### Terms the ontology service could not be reached for

3 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `ORPHA:99807` (2 mentions)
- `HP:0001276` (1 mention)
- `GO:0030032` (1 mention)

### Terms whose obsolescence could not be checked

2 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `HP:0000252` (1 mention)
- `HP:0002069` (1 mention)

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `EXT_ID`, `OMIM`.