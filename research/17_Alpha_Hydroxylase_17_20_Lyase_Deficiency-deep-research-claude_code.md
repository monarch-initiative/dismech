---
provider: claude_code
model: claude-fable-5-2, claude-haiku-5-5
cached: false
start_time: '2026-12-01T01:26:30.003845'
end_time: '2026-12-01T01:34:58.311341'
duration_seconds: 508.31
template_file: templates/disease_pathophysiology_research.md
template_sha: f452f0a9c7e3536175154b9683c45663f686f283
template_variables:
  disease_name: 17-Alpha-Hydroxylase/17,20-Lyase Deficiency
  mondo_id: MONDO:0008730
  category: Mendelian
  causal_genes: CYP17A1
  omim_id: OMIM:202110
  synonyms: CAH due to 17-alpha-hydroxylase deficiency; combined 17-hydroxylase/17,20-lyase
    deficiency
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
  web_search_requests: 8
  num_turns: 26
  total_cost_usd: 2.9655730350000002
  session_id: 2f44a6d6-e381-4b32-9a92-1f53c19c2f8d
  stop_reason: end_turn
  permission_denials: 4
  denied_tools:
  - Bash
  tool_calls: 203
  retrieval_calls: 196
  assistant_text_blocks: 1
citation_count: 14
reference_validation:
  total_references: 51
  verified: 51
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 26
  quotes_valid: 26
  relevance_assessed: 51
  on_topic: 45
  validator_version: 0.8.0
term_validation:
  total_terms: 100
  verified: 97
  not_found: 0
  obsolete: 0
  unverifiable: 3
  confabulation_rate: 0.0
  labels_checked: 27
  labels_matching: 10
  labels_mismatched: 3
  mislabelled_terms:
  - term_id: MONDO:0008730
    reported_labels:
    - if available
    ontology_label: congenital adrenal hyperplasia due to 17-alpha-hydroxylase deficiency
  - term_id: HP:0030349
    reported_labels:
    - Low androgens / testosterone
    ontology_label: Decreased circulating androgen concentration
  - term_id: HP:0031215
    reported_labels:
    - Low DHEA-S
    ontology_label: Decreased circulating dehydroepiandrosterone-sulfate concentration
  labels_variant: 14
  unresolvable_prefixes:
  - OMIM
  - MGI
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** 17-Alpha-Hydroxylase/17,20-Lyase Deficiency
- **MONDO ID:** MONDO:0008730 (if available)
- **Causal gene(s):** CYP17A1
- **OMIM:** OMIM:202110
- **Synonyms:** CAH due to 17-alpha-hydroxylase deficiency; combined 17-hydroxylase/17,20-lyase deficiency
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **17-Alpha-Hydroxylase/17,20-Lyase Deficiency** covering all of the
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

# 17-Alpha-Hydroxylase/17,20-Lyase Deficiency (CYP17A1; MONDO:0008730; OMIM:202110): Disease Characteristics Report

**Scope and method.** This report covers the autosomal recessive congenital adrenal hyperplasia caused by biallelic loss-of-function variants in **CYP17A1** (HGNC:2593). It follows the identifiers supplied (MONDO:0008730, OMIM:202110).

- **Sources.** Findings were retrieved in this session from PubMed (E-utilities), MedlinePlus Genetics, Monarch/Mondo, HGNC, UniProt, NCBI Gene, ClinVar and EBI OLS.
- **Quotes.** Quotes are short verbatim excerpts from PubMed abstracts. The retrieval tool capped excerpts at about 125 characters, so longer passages are paraphrased.
- **Failed retrievals.** Orphanet, ClinicalTrials.gov and OMIA could not be read (bot wall or API error). gnomAD, GTR and GeneReviews were not queried. Affected sections say so rather than filling from memory.
- **Evidence type.** Almost all clinical evidence is aggregated disease-level literature (case series, national cohorts, one meta-analysis of published cases), not EHR-derived individual patient data.

---

## 1. Disease Information

**Overview.** 17α-hydroxylase/17,20-lyase deficiency (17OHD) is a rare autosomal recessive form of congenital adrenal hyperplasia caused by pathogenic variants in **CYP17A1**. The gene encodes the single microsomal cytochrome P450 that performs both steroid 17α-hydroxylation and the 17,20-lyase reaction.

- Mondo defines it as "A very rare form of congenital adrenal hyperplasia (CAH) characterized by glucocorticoid deficiency, hypergonadotrophic hypogonadism and severe hypokalemic hypertension." ([Monarch MONDO:0008730](https://api-v3.monarchinitiative.org/v3/api/entity/MONDO:0008730))
- It is "one of two hypertensive forms of congenital adrenal hyperplasia" (Kater & Biglieri 1994, PMID 8070426).
- Mechanistic summary from Auchus 2017 (PMID 26862015): "DOC causes hypertension and hypokalemia." and "Loss of 17,20-lyase activity precludes sex steroid synthesis and leads to sexual infantilism."
- The index description is Biglieri et al. 1966, "17-hydroxylation deficiency in man" (PMID 4288776; no abstract in PubMed).

**Identifiers**

| Resource | Identifier | Source |
|---|---|---|
| Mondo | MONDO:0008730, "congenital adrenal hyperplasia due to 17-alpha-hydroxylase deficiency" | Monarch/OLS |
| OMIM (phenotype) | 202110 (UniProt name: "Adrenal hyperplasia 5 (AH5)") | Monarch, UniProt P05093 |
| OMIM (gene) | 609300 | HGNC |
| Orphanet | 90793 (isolated 17,20-lyase deficiency is separate: Orphanet 90796) | Monarch, UniProt |
| ICD-9 | 277.6 | Monarch |
| ICD-11 foundation | 587903316 | Monarch |
| ICD-10 | E25.0 (secondary source only; no ICD-10 xref in Mondo) | [Rare Hematology News](https://rarehematologynews.com/?p=3377) |
| UMLS / MedGen | C0268285 / 82782 | Monarch, MedlinePlus |
| SNOMED CT | 124220008 | Monarch |
| GARD | 0001469 | Monarch |
| NANDO | 1200401; 2200373 | Monarch |
| MeSH | Parent descriptor "Adrenal Hyperplasia, Congenital" (NCBI MeSH UID 68000312); disease record UID 67538237 ("Adrenal hyperplasia, congenital, type 5"), which appears to be a supplementary concept | NCBI MeSH |
| Related Mondo | MONDO:0800378, "17,20-lyase deficiency, isolated" | OLS |

**Synonyms** ([MedlinePlus](https://medlineplus.gov/genetics/condition/17-alpha-hydroxylase-17-20-lyase-deficiency/); Mondo):
- 17-alpha-hydroxylase deficiency
- 17-alpha-hydroxylase-deficient congenital adrenal hyperplasia
- Adrenal hyperplasia V; congenital adrenal hyperplasia type 5
- Combined 17 alpha-hydroxylase/17,20-lyase deficiency
- CAH due to 17-alpha-hydroxylase deficiency
- Deficiency of steroid 17-alpha-monooxygenase

---

## 2. Etiology

**Causal factor.** The disease is monogenic. Biallelic germline loss-of-function variants in CYP17A1 (10q24.32) are the sole established cause. No environmental or infectious cause exists.

**Genetic risk factors**
- **Founder alleles** are the main determinant of regional risk: Brazil, China, Korea/Japan, eastern Turkey and Friesland/Mennonite populations (details in sections 4 and 9).
- **Consanguinity/homozygosity:** homozygous variants were present in 48.0% (n = 223) of 465 published patients (PMID 39500362).
- **Genotype severity:** p.Y329Kfs was associated with hypocortisolism (P < .05), combined hypokalemia and hypertension (P < .01) and disordered sexual development (P < .01) (PMID 39500362).

**Phenocopies at other loci** (differential diagnoses, not causes of MONDO:0008730):
- **POR:** "POR deficiency can masquerade clinically as isolated 17,20-lyase deficiency" (PMID 18559916).
- **CYB5A:** "truly isolated 17,20 lyase deficiency is observed only in individuals with inactivating CYB5A mutations" (PMID 22170710).
- **AKR1C2/AKR1C4:** the 1972 "17,20-lyase deficiency" cases were later found to carry variants in these genes (PMID 22072737). "17,20 Lyase deficiency should be considered a syndrome with multiple causes, and not a single disease."

**Modifiers.** In Brazil, identical inactive genotypes gave variable phenotypes, and the authors concluded that factors beyond CYP17 genotype contribute (PMID 14715827). No specific modifier gene was retrieved.

**Environmental risk, protective factors and gene–environment interactions.** None were identified in retrieved literature.
- Residual enzyme activity acts as a "protective" allele property: up to 14% of wild-type hydroxylase activity preserved cortisol reserve (PMID 34524979).
- A pharmacological phenocopy exists. Abiraterone with glucocorticoids is described as causing an acquired 17-hydroxylase deficiency (PMID 33509658; Auchus 2017, PMID 26862015 covers "genetic and pharmacologic" deficiency).
- It is plausible, but was not demonstrated in retrieved sources, that dietary sodium modulates blood pressure severity.

---

## 3. Phenotypes

Frequencies below come from the meta-analysis of 465 published cases (PMID 39500362) unless noted. That study had a mean age of 18.9 (SD 9.0) years; 52.5% were XY and only 6.4% were phenotypically male.

### Clinical phenotypes

| Phenotype | HPO | Frequency / detail | Onset; course |
|---|---|---|---|
| Hypertension (low-renin) | HP:0000822 | 57.0% (256/465); 65% at presentation in 97 Turkish children (PMID 39020240); 82.4% over 8.1 years in Korea (PMID 42093359) | Childhood to adolescence; chronic |
| Hypokalemia | HP:0002900 | 45.4% (211/465); 34% (Turkey); 58.8% at diagnosis (Korea) | Episodic or chronic; treatment-responsive |
| Muscle weakness / paralysis | HP:0001324; HP:0003768 | Case reports (PMID 22815032; PMID 38206738) | Episodic |
| Primary amenorrhea | HP:0000786 | 38.3% (178/465) | Adolescence |
| Delayed or absent puberty | HP:0000823 | Most common presenting complaint (PMID 39020240) | Adolescence |
| 46,XY DSD with female or atypical external genitalia | HP:0000037; HP:0000062 | Atypical genitalia 14.2% (66/465); most XY patients reared female | Congenital |
| Cryptorchidism | HP:0000028 | 15.3% (71/465) | Congenital |
| Micropenis, hypospadias (partial forms) | HP:0000054; HP:0000047 | Case-level (PMID 6086702; PMID 23291414) | Congenital |
| Absent pubic/axillary hair, breast hypoplasia | HP:0002555; HP:0002221; HP:0003187 | Typical of complete forms (PMID 16008859) | Adolescence |
| Secondary amenorrhea / oligomenorrhea (partial 46,XX) | HP:0000869; HP:0000876 | Partial forms (PMID 18645707; PMID 28225307) | Adult |
| Ovarian cysts (46,XX) | HP:0000138 | 72.7% of partial 46,XX probands (PMID 37088984) | Recurrent |
| Infertility | HP:0000789 | Near-universal without ART (PMID 16008859) | Adult |
| Low bone mineral density | HP:0004349; HP:0000939 | 46.2% (PMID 42093359); 4 of 8 on follow-up (PMID 28225307) | Progressive if untreated |
| Adrenal hyperplasia, masses, myelolipoma | HP:0008221 | Case reports (PMID 3878142; PMID 27853336; PMID 30614301) | Adult |
| Failure to thrive in infancy | HP:0001508 | Rare extreme phenotype, two siblings (PMID 34524979) | Infancy |
| Breast nodules / ductal ectasia | — | Single case plus review of 43 patients (PMID 41220582) | Adult |

### Laboratory phenotypes

| Finding | HPO | Evidence |
|---|---|---|
| Low cortisol | HP:0008163 | PMID 16008859; PMID 37032508 |
| Elevated ACTH | HP:0003154 | PMID 24140098 |
| Elevated corticosterone | HP:0032362 | PMID 6296744; PMID 8070426 |
| Elevated 11-deoxycorticosterone | No HPO term found in OLS | PMID 8070426; PMID 24140098 |
| Elevated progesterone | HP:0031216 | Present in all 14 partial 46,XX probands (PMID 37088984) |
| Suppressed renin | HP:0003351 | PMID 8070426 |
| Low aldosterone (usually) | HP:0004319 | PMID 8070426; exceptions below |
| Low androgens / testosterone | HP:0030349 | PMID 24140098 |
| Low DHEA-S | HP:0031215 | PMID 24140098 |
| Low estradiol | HP:0008214 | PMID 37032508 |
| Elevated FSH and LH | HP:0008232; HP:0011969; HP:0000815 | PMID 42093359 |
| Metabolic alkalosis | HP:0200114 | PMID 22815032 |

Notes on laboratory findings:
- **Progesterone as a marker:** "an elevation in serum progesterone levels is a highly sensitive indicator for diagnosing 17-OHD" (PMID 37088984).
- **Aldosterone exceptions:** basal hyperaldosteronism occurs in a few cases, mainly Japanese families (PMID 8070426), and an inappropriately elevated aldosterone has been reported (PMID 2264576).
- **Sex differences:** FSH was 54.2 vs 18.2 mIU/mL in 46,XY vs 46,XX, and hypokalemia 40.0% vs 85.7% (PMID 42093359).

**Partial versus complete deficiency**
- "Partial 17OHD present nonclassical clinical features, without hypertension and hypokalemia." (PMID 35043964)
- "Spontaneous sexual development occurred only in 46,XX females with partial deficiencies." (PMID 14715827)
- "the absence of primary amenorrhoea, hypertension or hypokalaemia cannot rule out suspicion for 17-OHD" (PMID 37088984)
- Among 14 partial 46,XX probands: primary amenorrhoea 15.4%, hypertension 42.9%, hypokalaemia 38.5% (PMID 37088984).

**Adrenal crisis.** A search-result summary of review literature (Auchus 2017, PMID 26862015, full text) states that corticosterone excess substitutes for cortisol, so few patients experience adrenal crises. This comes from a search summary, not a verified abstract quote.

**Quality of life.** No study using EQ-5D, SF-36 or disease-specific instruments was retrieved. Burden is inferred from infertility, lifelong hormone replacement, DSD and gender-assignment issues, long diagnostic delay, and glucocorticoid side effects (PMID 42993172).

---

## 4. Genetic / Molecular Information

**Causal gene: CYP17A1** ([HGNC](https://rest.genenames.org/fetch/symbol/CYP17A1); [UniProt P05093](https://rest.uniprot.org/uniprotkb/P05093.txt))
- HGNC:2593; cytochrome P450 family 17 subfamily A member 1; previous symbol CYP17; aliases P450C17, CPT7, S17AH.
- Location 10q24.32; "8 exons and 7 introns", single copy (PMID 8070426).
- NCBI Gene 1586; Ensembl ENSG00000148795; MANE transcript NM_000102.4.
- Protein: UniProt P05093, 508 aa, heme cofactor; EC 1.14.14.19 (17α-hydroxylase) and EC 1.14.14.32 (17,20-lyase); located in the endoplasmic reticulum / microsome membrane.

**Variant spectrum**
- ClinVar (queried this session) lists 646 CYP17A1 records, 182 of them pathogenic or likely pathogenic.
- UniProt annotates 30 natural variants as AH5, including P35L, F53del, R96W/Q, S106P, R347H/C, R358Q, H373L, W406L, F417C, R440H and R496C/H.
- Over 100 mutations are reported in reviews (search-result summary; not verified against an abstract).
- Classes: missense, in-frame deletions, frameshifts, nonsense, and large multi-exon deletions. All are germline loss-of-function (complete or partial). No somatic, gain-of-function or dominant-negative mechanism was found.

**Recurrent and founder variants**

| Variant | Population | Evidence | Function |
|---|---|---|---|
| c.985_987delinsAA (p.Y329Kfs) | China | 60.8% (28/46) of mutant alleles (PMID 25697092); found in 9/10 patients, allele frequency 70% (PMID 33547012); n = 86 worldwide (PMID 39500362) | "The enzymatic activities for both mutations were completely abolished." |
| c.1460_1469del (p.D487_F489del) | China | 21.7% (10/46) (PMID 25697092); n = 44 worldwide | Complete loss |
| p.W406R | Brazil (families of Spanish ancestry) | 50% of mutant alleles (PMID 14715827); n = 39 worldwide | Completely inactive in COS-7 cells and yeast microsomes |
| p.R362C | Brazil (families of Portuguese ancestry) | 32% of mutant alleles (PMID 14715827) | Completely inactive |
| p.H373L | Korea, Japan, China | "p.H373L was the most common mutation among these Korean patients" (PMID 24140098) | — |
| c.1118A>T | Korea | 55.9%, most frequent genotype (PMID 42093359) | — |
| p.F53/54del | Japan | Regional accumulation (PMID 10877510) | — |
| Exon 1–6 deletion | Eastern and southeastern Turkey | 42 of 97 cases homozygous (PMID 39020240); founder (PMID 36652930) | Null |
| 4-bp duplication, exon 8 | Friesland (Netherlands), Canadian Mennonites | PMID 1577471 | Frameshift of C-terminal 26 residues |

The position c.1118 falls in codon 373, so c.1118A>T is consistent with p.H373L. This mapping is my inference; the Korean abstract does not state the protein change.

**Partial-function alleles**
- p.R462S: 34.6% residual 17α-hydroxylase and 27.0% residual 17,20-lyase activity (PMID 25697092).
- p.N395D, p.R496C, p.I332T: associated with nonclassical phenotypes (PMID 35043964).
- p.T390R (PMID 23291414); p.T131P (PMID 37088984); p.F453S (PMID 36187111).
- p.I296T, p.R340H, p.R449H (PMID 34097983).
- p.Gly111Val, p.Ala398Glu, p.Ile371Thr: novel variants in a series with broad phenotypes (PMID 34524979).

**Lyase-predominant alleles.** p.R347H, p.R347C, p.R358Q and p.E305G are described in reviews (PMID 22072737; PMID 26862015). Detailed testing shows hydroxylase impairment in the CYP17A1 and POR cases (PMID 22170710).

**Structure.** Crystal structures of CYP17A1 with abiraterone and TOK-001 showed "Both of these inhibitors bind the haem iron, forming a 60° angle above the haem plane". The abstract also states that the structures explain many patient mutations (DeVore & Scott 2012, PMID 22266943).

**Not found or not applicable**
- **Population allele frequencies (gnomAD):** not retrieved.
- **Modifier genes:** none established.
- **Epigenetics:** no disease-specific data retrieved.
- **Chromosomal abnormalities:** none causal. Karyotype (46,XX vs 46,XY) determines the reproductive phenotype.

---

## 5. Environmental Information

No environmental, lifestyle or infectious causes apply. The only exogenous phenocopy retrieved is pharmacological CYP17A1 inhibition by abiraterone (PMID 33509658; PMID 26862015; PMID 22266943).

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain

1. **Biallelic CYP17A1 loss-of-function variants** result in absent or reduced 17α-hydroxylase and 17,20-lyase activity of the ER-membrane P450c17 enzyme. This is demonstrated in vitro for many alleles (COS-7, HEK293, yeast microsomes; PMID 14715827; PMID 25697092; PMID 34524979).
2. **Loss of 17α-hydroxylation** in the adrenal zona fasciculata leads to failure to convert pregnenolone and progesterone to their 17-hydroxy derivatives, which results in **cortisol deficiency** (human biochemical data; PMID 6296744: urine "revealed a striking absence of steroids with 17-oxygen function").
3. **Low cortisol** leads to loss of negative feedback on pituitary corticotrophs, which causes **ACTH hypersecretion** and adrenal hyperplasia (elevated ACTH: PMID 24140098; hyperplasia on CT: PMID 38206738).
4. **ACTH drive with the 17-hydroxylase block** shunts precursors into the 17-deoxy pathway, which causes overproduction of progesterone, 11-deoxycorticosterone (DOC) and corticosterone (PMID 8070426). The pathway then branches.
   - **4a. Mineralocorticoid branch.** DOC excess activates the mineralocorticoid receptor in the distal nephron. This leads to sodium retention and volume expansion, which results in **hypertension, hypokalemia and metabolic alkalosis**. "DOC causes hypertension and hypokalemia." (PMID 26862015). Volume expansion in turn causes **renin suppression and (usually) low aldosterone** (PMID 8070426). The receptor and collecting-duct step is standard physiology and is not stated in the retrieved abstracts (inferred).
   - **4b. Glucocorticoid-substitution branch.** High corticosterone provides glucocorticoid activity, which leads to rarity of adrenal crisis (review-level statement from a search summary of Auchus 2017). Exceptions exist, such as infant failure to thrive (PMID 34524979).
5. **Loss of 17,20-lyase activity** in adrenal zona reticularis, testicular Leydig cells and ovarian theca cells prevents formation of DHEA and androstenedione, which results in **androgen and estrogen deficiency** (PMID 26862015).
   - **5a. 46,XY fetus.** Absent fetal testosterone leads to failure of masculinisation of external genitalia, which results in female or atypical genitalia and undescended testes (PMID 39500362; mouse confirmation PMID 32472014). That Müllerian structures regress because AMH is intact is standard physiology and not sourced here (inferred).
   - **5b. Both karyotypes at puberty.** Sex steroid deficiency leads to absent secondary sexual characteristics and primary amenorrhea. Loss of gonadal feedback results in **hypergonadotropic hypogonadism** (PMID 16008859).
   - **5c. 46,XX partial forms.** Raised gonadotropins and progesterone with impaired folliculogenesis lead to recurrent ovarian cysts and oligo/amenorrhea (PMID 18645707; PMID 37088984). Persistently high progesterone results in an unreceptive endometrium and infertility (PMID 26647153).
   - **5d. Skeleton.** Chronic estrogen deficiency leads to low bone mineral density (PMID 42093359: low BMD 46.2%; a Korean cohort summary reports improvement with sex-hormone replacement).
6. **Long-term downstream effects.** Chronic hypertension may add cardiovascular risk. The human link is inferred; in mice, Cyp17a1 × Apoe double-knockout XY animals "developed more atherosclerotic lesions than Apoe KO male controls" (PMID 32472014).

### Supporting detail

- **Protein and cofactors.** CYP17A1 is a heme-thiolate P450 that receives electrons from P450 oxidoreductase (POR). Cytochrome b5 (CYB5A) is a second cofactor protein (PMID 26862015). POR G539R "retains 46% of normal capacity to support the 17alpha-hydroxylase activity" "but only 8% of the 17,20-lyase activity of P450c17" (PMID 18559916), showing the lyase reaction is more sensitive to electron-transfer defects. A review-level search summary adds that R347 and R358 lie at the redox-partner surface and that their substitution impairs POR/b5 interaction; this was not verified against an abstract.
- **Dose–response.** Lyase activity is "invariably decreased" in mutants, whereas hydroxylase activity retaining up to 14% of wild-type preserves cortisol reserve (PMID 34524979). The urinary corticosterone-to-cortisol metabolite ratio correlated with phenotype severity (PMID 34524979).
- **Pathways (labels only; pathway database IDs not retrieved).** Steroid hormone biosynthesis; glucocorticoid, mineralocorticoid, androgen and estrogen biosynthesis.
- **Immune, inflammatory and tissue-damage mechanisms.** None are primary.
- **Omics.** Diagnostic steroid metabolomics by urinary GC-MS and LC-MS/MS is established (PMID 34524979; PMID 6296744). An altered lipidomic profile is reported in knockout mice (PMID 32472014). No human transcriptomic, proteomic, single-cell, spatial or CRISPR-screen data were retrieved.

**Suggested GO terms**
- Molecular function: GO:0004508 steroid 17-alpha-monooxygenase activity; GO:0020037 heme binding.
- Biological process: GO:0034651 cortisol biosynthetic process; GO:0006704 glucocorticoid biosynthetic process; GO:0006702 androgen biosynthetic process; GO:0006703 estrogen biosynthetic process; GO:0006705 mineralocorticoid biosynthetic process; GO:0006694 steroid biosynthetic process; GO:0046661 male sex differentiation; GO:0030539 male genitalia development; GO:0003081 regulation of systemic arterial blood pressure by renin-angiotensin; GO:0055075 potassium ion homeostasis.
- Cellular component: GO:0005789 endoplasmic reticulum membrane.
- A GO term for 17,20-lyase ("17-alpha-hydroxyprogesterone aldolase activity") was not found in OLS under that label.

**Suggested CL terms**
- CL:0002136 type II cell of adrenal cortex (zona fasciculata).
- CL:0002137 type III cell of adrenal cortex (zona reticularis).
- CL:0000178 Leydig cell; CL:0000503 theca cell.
- CL:0002309 corticotroph; CL:0000437 gonadotroph (spelled "gonadtroph" in the CL label returned).
- CL:1001431 kidney collecting duct principal cell; CL:0000062 osteoblast.

**Suggested CHEBI terms**
- Accumulating: CHEBI:16973 11-deoxycorticosterone; CHEBI:16827 corticosterone; CHEBI:17026 progesterone; CHEBI:16581 pregnenolone.
- Deficient: CHEBI:17650 cortisol; CHEBI:17252 17alpha-hydroxyprogesterone; CHEBI:28750 17alpha-hydroxypregnenolone; CHEBI:28689 dehydroepiandrosterone; CHEBI:16422 androst-4-ene-3,17-dione; CHEBI:17347 testosterone; CHEBI:16469 17beta-estradiol.
- Other: CHEBI:27584 aldosterone; CHEBI:29103 potassium(1+).

---

## 7. Anatomical Structures Affected

- **Primary organs:** adrenal cortex (UBERON:0001235), specifically zona fasciculata (UBERON:0002054) and zona reticularis (UBERON:0002055); testis (UBERON:0000473); ovary (UBERON:0000992).
- **Secondary organs:**
  - adenohypophysis (UBERON:0002196): ACTH, LH and FSH hypersecretion
  - kidney / collecting duct (UBERON:0002113; UBERON:0001232): mineralocorticoid effect
  - external genitalia (UBERON:0004176)
  - uterus (UBERON:0000995)
  - mammary gland (UBERON:0001911)
  - bone tissue (UBERON:0002481)
  - cardiovascular system: hypertension
- **Body systems:** endocrine, reproductive, cardiovascular/renal, skeletal.
- **Subcellular:** endoplasmic reticulum membrane (GO:0005789).
- **Laterality:** bilateral. Adrenal hyperplasia is bilateral, and adrenal masses or myelolipomas may be unilateral (PMID 37032508: right adrenal mass 35 × 30 mm).

---

## 8. Temporal Development

- **Onset.** The enzymatic defect is congenital. 46,XY undervirilisation is present at birth, but recognition is typically in adolescence.
  - Mean age at admission 13.54 ± 4.71 years (PMID 39020240).
  - Median age at diagnosis 14.0 years, range 3.5–16.8 (PMID 36652930), and 16.4 years (PMID 42093359).
  - Mean age 18.9 years across published cases (PMID 39500362).
  - 46,XX patients with breast development were diagnosed later than 46,XY: "29.5 ± 11.5 vs. 19.8 ± 6.9 years, P = 0.0095" (PMID 41220582).
- **Earliest presentations.** Neonatal atypical genitalia with mild hypertension by 20 months (PMID 6086702); infant failure to thrive (PMID 34524979).
- **Course.** Chronic and lifelong with an insidious onset pattern. Hypertension and hypokalemia are treatment-responsive; hypogonadism is permanent. No spontaneous remission occurs.
- **Diagnostic delay.** Misdiagnosis as androgen insensitivity ("testicular feminization") for 16 years and primary aldosteronism for 5 years (PMID 2264576). One patient underwent ineffective bilateral adrenalectomy before diagnosis (PMID 37088984).
- **Critical windows.** (i) Fetal weeks of male genital differentiation, which is irreversible. (ii) Puberty, when sex-steroid replacement supports secondary sexual characteristics and bone mass. (iii) Early blood pressure control. The windows are inferred from cohort outcomes, not from trials.

---

## 9. Inheritance and Population

- **Inheritance:** autosomal recessive (MedlinePlus; PMID 8070426).
- **Carriers:** heterozygotes are clinically normal but "may be detected by slightly exaggerated responses" of 17-deoxysteroids to ACTH (PMID 8070426).
- **Penetrance and expressivity:** biochemical penetrance is effectively complete. Expressivity is variable, including between patients with identical inactive genotypes (PMID 14715827).
- **Anticipation and germline mosaicism:** not reported in retrieved sources.
- **Prevalence:**
  - "accounts for about 1 percent of congenital adrenal hyperplasia cases. It is estimated to occur in 1 in 1 million people worldwide." (MedlinePlus)
  - 1–9 per 1,000,000 (Orphanet class as relayed by a secondary site; the Orphanet page itself could not be read).
  - "about 500 published cases" (PMID 42993172).
  - One older review estimated that it "probably exists with twice the frequency of the 11 beta-hydroxylase deficiency" (PMID 8070426). This conflicts with the roughly 1% figure and is likely outdated.
- **Incidence and carrier frequency:** no population figures retrieved.
- **Founder effects and geography:** higher prevalence in Brazil, "two independent founder effects" per the search summary of PMID 14715827; China; Korea and Japan; eastern and southeastern Turkey; Friesland and Mennonites, where the authors suggest the duplication arose before Mennonite emigration (PMID 1577471).
- **Consanguinity:** 48.0% of published patients were homozygous (PMID 39500362).
- **Sex ratio:** both chromosomal sexes are affected equally, as expected for an autosomal trait (52.5% XY). Most patients are phenotypically female; only 6.4% were phenotypically male (PMID 39500362).

---

## 10. Diagnostics

**Laboratory profile**
- Low or low-normal cortisol with high ACTH.
- High DOC, corticosterone, 18-hydroxycorticosterone and progesterone.
- Low 17-hydroxyprogesterone, 11-deoxycortisol, DHEA-S, testosterone and estradiol.
- Suppressed renin, usually low aldosterone, hypokalemia.
- High LH and FSH (PMID 2264576; PMID 37032508; PMID 24140098).
- Exaggerated 17-deoxysteroid response to ACTH(1-24), suppressible by dexamethasone (PMID 6086702).

**Steroid profiling by mass spectrometry**
- Preferred over immunoassay. In one case radioimmunoassay results were not diagnostic, whereas GC-MS "clearly establish[ed] a total deficiency of 17 alpha-hydroxylase activity" (PMID 6296744).
- "Attenuation of 17α-hydroxylase activity is readily detected by urinary steroid profiling" (PMID 34524979).
- Markers: high C21:C19 ratio (PMID 6086702) and urinary corticosterone-to-cortisol metabolite ratio (PMID 34524979; PMID 8070426).

**Imaging**
- Adrenal CT or MRI: bilateral hyperplasia, nodules or myelolipoma.
- Pelvic ultrasound or MRI: absent uterus with intra-abdominal or inguinal testes in 46,XY; hypoplastic uterus and ovarian cysts in 46,XX.
- Bone densitometry (DXA).

**Genetic testing**
- Karyotype is essential, because most 46,XY patients are phenotypically female.
- CYP17A1 sequencing: single gene, DSD/CAH panel or exome.
- MLPA or other copy-number analysis is needed for large deletions, such as the Turkish exon 1–6 deletion found by MLPA after negative sequencing (PMID 36652930).
- Hot-spot screening is feasible in founder populations: exon 6 in China (PMID 33547012); "could be screened by a multiple genotyping method" in Japan (PMID 10877510).
- If CYP17A1 is negative, test POR and CYB5A (PMID 18559916; PMID 22170710).
- Not applicable: CMA, FISH, mitochondrial DNA and repeat-expansion testing. GTR panel listings were not retrieved.

**Diagnostic criteria.** No formal consensus criteria were retrieved. Diagnosis rests on the clinical triad plus steroid profile and molecular confirmation. "Patients presenting with disordered sexual development and hypertension should be investigated for 17-OHD." (PMID 39500362)

**Differential diagnosis**

| Condition | Distinguishing feature | Source |
|---|---|---|
| Primary aldosteronism | Aldosterone high; no hypogonadism | PMID 37032508; PMID 2264576 |
| Complete androgen insensitivity | Normal or high testosterone; normotensive | PMID 2264576 |
| 46,XY pure gonadal dysgenesis, premature ovarian failure, PCOS | No mineralocorticoid excess or progesterone elevation | PMID 18645707 |
| Turner syndrome | Karyotype | PMID 36652930 |
| POR deficiency | Combined 17,20-lyase and 21-hydroxylase deficiency on urinary GC-MS | PMID 18559916 |
| CYB5A deficiency | Normal mineralocorticoids and glucocorticoids; methemoglobin surveillance advised | PMID 22170710; PMID 33626548 |
| 11β-hydroxylase deficiency | The other hypertensive CAH; androgen excess rather than deficiency (general knowledge, not sourced) | PMID 8070426 for "two hypertensive forms" |
| Periodic paralysis | Normal blood pressure and puberty | PMID 22815032 |

**Screening.** Newborn screening based on 17-hydroxyprogesterone does not target 17OHD, where 17OHP is low; no retrieved source addresses this directly. Family (cascade) testing is practised (PMID 36652930: 15.3% of patients were identified by family screening). Prenatal diagnosis has been enabled in families with known variants (PMID 32820515).

---

## 11. Outcome / Prognosis

- **Survival and life expectancy.** No registry-based survival, mortality or life-expectancy data were retrieved. The condition is generally compatible with adult survival, with diagnosis often in the second to fourth decade.
- **Hypertension.** Persistent in many despite therapy.
  - 82.4% hypertensive over a median 8.1 years, with normal blood pressure on treatment in 57.1% (PMID 42093359).
  - Antihypertensives required in 57 (90%) of Turkish patients (PMID 39020240).
  - Five of 24 Chinese patients needed drugs beyond dexamethasone (PMID 16008859).
- **Hypokalemia.** "At diagnosis, 58.8% of the patients exhibited hypokalemia, resolved with treatment." (PMID 42093359)
- **Bone.** Low BMD in 46.2% (PMID 42093359); four of eight patients developed low BMD on long-term follow-up (PMID 28225307).
- **Growth.** Final height SDS 0.015 in 46,XX and −1.43 in 46,XY (37 patients; PMID 39020240).
- **Gonadal tumour risk in 46,XY.** Under 10% in 17OHD within a 292-patient DSD series, versus 15.41% overall and 23.33% in 46,XY pure gonadal dysgenesis (PMID 27862157). No malignancy in nine gonadectomised Korean XY patients (PMID 42093359).
- **Fertility.** Sex hormone replacement maintained adult female appearance without reproductive function (PMID 16008859). Live births are now reported with ART in 46,XX patients (section 12).
- **Other complications.** Adrenal myelolipoma (PMID 3878142; PMID 27853336); recurrent respiratory and urinary infections in 3 of 8 patients (PMID 28225307); glucocorticoid over-treatment complications (PMID 42993172); hypokalemic paralysis (PMID 38206738).
- **Prognostic factors.** Residual enzyme activity and genotype (PMID 34524979; PMID 39500362); karyotype; age at diagnosis; adherence. No validated prognostic biomarker was retrieved.

---

## 12. Treatment

No randomised trials were retrieved; evidence is from case series and cohorts. "about 500 published cases and limited established management guidance" (PMID 42993172). A ClinicalTrials.gov query failed, so no NCT identifiers can be given.

| Treatment | Purpose / mechanism | Evidence | NCIT |
|---|---|---|---|
| Glucocorticoid (dexamethasone, hydrocortisone, prednisone) | Suppresses ACTH, lowering DOC and corticosterone, which controls blood pressure and potassium | "small doses of dexamethasone (0.1 - 0.375 mg per day) could achieve good control of hypertension" (PMID 16008859); hydrocortisone universal in the Turkish cohort (PMID 39020240); "Use of glucocorticoid replacement resolved the patient's symptoms" (PMID 2264576) | Dexamethasone NCIT:C422; Prednisone NCIT:C770; Hydrocortisone (exact NCIT code not retrieved) |
| Mineralocorticoid receptor antagonist (spironolactone, eplerenone) | Blocks DOC action at the receptor; glucocorticoid-sparing | "Physiological hydrocortisone and/or monotherapy with mineralocorticoid receptor antagonists" reduced side effects; one patient "normalized her BP (115/75 mmHg) with no side effects" (PMID 42993172) | Spironolactone NCIT:C840; Eplerenone NCIT:C47513 |
| Other antihypertensives (e.g. amlodipine, amiloride) | Residual hypertension | PMID 38206738; PMID 16008859 | Amlodipine NCIT:C61635; Calcium Channel Blocker NCIT:C333; Amiloride NCIT:C61633 |
| Estrogen (with progestin in 46,XX with uterus) | Pubertal induction, maintenance, bone health | Pubertal replacement in 66 Turkish cases (PMID 39020240); estrogen in young adults (PMID 8070426); BMD improved with sex-hormone replacement (PMID 42093359 summary) | Therapeutic Estradiol NCIT:C478; Estrogen Replacement Therapy NCIT:C15231; Hormone Replacement Therapy NCIT:C15599 |
| Testosterone | 46,XY patients reared male | Not specifically evidenced in retrieved abstracts | Testosterone NCIT:C2299 |
| Gonadectomy of intra-abdominal testes | 46,XY reared female | Performed in 9 of 10 Korean XY patients, no malignancy (PMID 42093359); tumour risk under 10% (PMID 27862157) | Orchiectomy NCIT:C15288 |
| Assisted reproduction (46,XX) | Infertility | See below | In Vitro Fertilization NCIT:C16580 |
| Calcium / vitamin D | Bone support | PMID 38206738 | — |

**Treatment caveats**
- Oral contraceptives "are effective for artificial menstruation, but not for the correction of hormone deficiency." (PMID 18645707)
- Chronic dexamethasone (0.25 mg daily for 10 years) caused multiple glucocorticoid complications in one patient (PMID 42993172).
- Spironolactone side-effect data come from primary aldosteronism: gynecomastia in 6 of 20 males and menstrual upset or breast pain in 7 of 23 females (PMID 7792822).
- Adrenalectomy is ineffective (PMID 37088984).

**Assisted reproduction.** Elevated progesterone during stimulation impairs endometrial receptivity. The reported strategy is a freeze-all cycle, then adrenal and ovarian progesterone suppression (GnRH agonist plus dexamethasone), then an artificial-cycle frozen embryo transfer.
- First singleton live birth: "There were no previous reports of singleton live births from such women." Transfer followed "Once serum levels of P were < 1 ng/mL"; delivery was at 30 weeks 4 days (Bianchi et al. 2016, PMID 26647153).
- Progestin-primed ovarian stimulation (PPOS): "Two 46,XX females succeeded in pregnancy and delivery by combined PPOS" (PMID 35043964). "Considering the sustained elevated P4 level, PPOS is a feasible protocol for them in COH." (PMID 36187111)
- Full-term live birth (PMID 37542252).

**Advanced therapeutics.** No gene therapy, cell therapy, RNA therapy or immunotherapy was found in retrieved sources. Pharmacogenomics is not applicable.

**Practical algorithm (synthesised from the cohorts above; not a published guideline)**
1. Confirm the diagnosis: steroid profile, karyotype, CYP17A1 testing.
2. Use the lowest effective glucocorticoid dose, with or without a mineralocorticoid receptor antagonist, titrated to blood pressure, potassium and renin.
3. Add antihypertensives as needed.
4. Give sex-steroid replacement concordant with gender identity from pubertal age.
5. In 46,XY patients reared female, discuss gonadectomy.
6. Monitor bone density.
7. Refer 46,XX patients who want pregnancy to a centre experienced in ART.

---

## 13. Prevention

- **Primary prevention.** None for the genetic lesion. Genetic counselling (NCIT:C15240) applies, with a 25% recurrence risk for carrier couples. Carrier testing and prenatal or preimplantation diagnosis are possible where familial variants are known (PMID 32820515; PMID 33547012).
- **Secondary prevention.** Cascade testing of siblings (PMID 36652930). Evaluate for 17OHD in any adolescent with delayed puberty or primary amenorrhea plus hypertension or hypokalemia (PMID 39500362; PMID 22815032), and in apparent primary aldosteronism with hypogonadism (PMID 37032508). Founder-variant screening in high-prevalence populations.
- **Tertiary prevention.** Blood pressure and potassium control; avoiding glucocorticoid over-replacement (PMID 42993172); timely sex-steroid replacement and bone density surveillance (PMID 42093359); gonadal surveillance or gonadectomy in 46,XY (PMID 27862157).
- **Not applicable:** immunisation, environmental and public-health interventions. Newborn screening programmes do not specifically detect this condition (no source retrieved).

---

## 14. Other Species / Natural Disease

**Orthologs (NCBI Gene, retrieved this session)**

| Species | Taxon ID | Gene | NCBI Gene ID | Chromosome |
|---|---|---|---|---|
| Homo sapiens | 9606 | CYP17A1 | 1586 | 10 |
| Mus musculus | 10090 | Cyp17a1 | 13074 | 19 |
| Rattus norvegicus | 10116 | Cyp17a1 | 25146 | 1 |
| Danio rerio | 7955 | cyp17a1 | 399692 | 13 |
| Bos taurus | 9913 | CYP17A1 | 281739 | 26 |
| Sus scrofa | 9823 | CYP17A1 | 403330 | 14 |
| Canis lupus familiaris | 9615 | CYP17A1 | 477807 | 28 |

- **Naturally occurring disease.** The OMIA query failed, so I cannot confirm or exclude spontaneous CYP17A1 deficiency in domestic animals. No breed (VBO) associations were retrieved.
- **Comparative biology.** The enzyme is conserved across vertebrates. In rodents, corticosterone is the physiological glucocorticoid and the adrenal expresses little Cyp17a1; this is general knowledge and was not retrieved. The human cortisol-deficiency and ACTH-drive component is therefore poorly modelled in mice.
- **Zoonosis and transmission:** not applicable.

---

## 15. Model Organisms

| Model | Design | Key phenotype | Recapitulation and limits | PMID |
|---|---|---|---|---|
| Mouse, constitutive knockout | Targeted deletion of P450c17 | "P450c17(-/-) zygotes died by embryonic day 7, prior to gastrulation"; heterozygotes normal; DHEA or 17-OH-pregnenolone "failed to rescue" | Embryonic lethality has no human counterpart | 15169901 |
| Mouse, Cyp17a1 knockout (later line) | Viable, near-Mendelian ratios at 4–6 months | "All Cyp17a1 knockout (KO) mice were phenotypically female; however, 58% were Y chromosome-positive"; no testosterone in XY knockouts; progesterone accumulation in XX knockouts; elevated corticosterone; infertility; more atherosclerosis on an Apoe-null background | Good model of 46,XY DSD and sex-steroid deficiency | 32472014 |
| Zebrafish, cyp17a1 knockout (TALEN) | Loss of androgen and estrogen synthesis | Knockouts "were all fertile males with normal testis and spermatogenesis" but with impaired secondary sex characters and mating; rescued by testosterone or estradiol; testis hypertrophy with fshβ upregulation | Models sex-steroid dependence of sexual differentiation; no mineralocorticoid phenotype; teleost sex determination differs | 30202919 |
| Zebrafish, cyp17a1/ar/npgr compound mutants | Epistasis analysis | "knockout of cyp17a1 leads to accumulation of 17α,20β-dihydroxy-4-pregnen-3-one (DHP) and P4"; progestin/nPgr signalling restores spermatogenesis | Mechanistic | 35225789 |
| Zebrafish, cyp17a1/dmrt1/fancl | Sex-fate genetics | "compromised androgen and estrogen synthesis with increased progestin leads to all-male differentiation" | Mechanistic | 38451917 |
| Cellular, heterologous expression | COS-7, COS-1, HEK293, yeast microsomes | Quantifies residual hydroxylase and lyase activity per variant | Standard functional assay for variant classification | 14715827; 25697092; 34524979; 16176874 |
| Structural | Crystal structures with abiraterone and TOK-001 | Rationalises patient variants; guides lyase-selective inhibitor design | In vitro | 22266943 |
| Pharmacological | Abiraterone-induced CYP17A1 inhibition in humans | Acquired 17-hydroxylase deficiency | Adult-onset; no DSD | 33509658; 26862015 |

**Conflict between mouse lines.** The two knockout reports disagree: early embryonic lethality (2004) versus viable knockouts born at Mendelian ratios (2020). The retrieved abstracts do not explain the difference; allele design and strain background are plausible but unverified explanations.

**Model resources.** MGI lists Cyp17a1 as MGI:88586 (from a search-result URL). IMPC, ZFIN and RGD records were not retrieved.

---

## Key evidence items

| Claim | PMID | Evidence type | Quote |
|---|---|---|---|
| Phenotype frequencies | 39500362 | Human, meta-analysis | "Common clinical presentations were hypertension (57.0%, n = 256), hypokalemia (45.4% n = 211)" |
| Under-recognition | 39500362 | Human | "17-OHD is a rare, frequently misdiagnosed disease." |
| DOC mechanism | 26862015 | Review | "DOC causes hypertension and hypokalemia." |
| Chinese founder alleles | 25697092 | Human plus in vitro | "The c.985_987delinsAA/p.Y329Kfs and c.1460_1469del/p.D487_F489del mutations are prevalent in Chinese 17OHD patients." |
| Brazilian founder alleles | 14715827 | Human plus in vitro | "Of 7 novel CYP17 mutations, 2 (W406R and R362C) account for 50% and 32% of the mutant alleles, respectively." |
| Turkish founder deletion | 36652930 | Human | "Deletion in the CYP17A1 gene, including exons 1-6, is the founder mutation for Turkey's east and southeast regions." |
| Friesian/Mennonite allele | 1577471 | Human | "The mutation is a 4-base duplication within exon 8 of the CYP17 gene" |
| Residual activity and phenotype | 34524979 | Human plus in vitro | "mutant 17α-hydroxylase activity retained up to 14% of WT activity in the two patients with intact cortisol reserve" |
| Progesterone as marker | 37088984 | Human | "elevated serum progesterone was present in all patients" |
| Long-term outcome | 42093359 | Human cohort | "During a median follow-up of 8.1 years, 82.4% had hypertension" |
| Gonadectomy outcome | 42093359 | Human cohort | "Gonadectomy was performed in nine XY patients (90.0%), with no malignancies identified." |
| Fertility | 26647153 | Human case | "A successful live birth was achieved in a woman with 17-hydroxylase deficiency through IVF" |
| Mouse model | 32472014 | Model organism | "Plasma steroid analyses revealed a complete lack of testosterone in XY-KO mice" |
| Zebrafish model | 30202919 | Model organism | "This all-male phenotype of the cyp17a1-deficient fish could be restored with testosterone or estradiol treatment" |

---

## Gaps and limitations

- **Not retrieved:** the Orphanet page, ClinicalTrials.gov, OMIA, gnomAD allele and carrier frequencies, GTR panel listings, GeneReviews, and formal guideline documents.
- **No data found:** validated quality-of-life studies, mortality or survival statistics, epigenetic data, human omics beyond steroid metabolomics.
- **Identifiers:** the ICD-10 code (E25.0) rests on a secondary website. HPO terms for "elevated deoxycorticosterone" and "adrenal myelolipoma", a GO term for 17,20-lyase activity, and an exact NCIT code for hydrocortisone were not found in OLS.
- **Very recent records:** two 2026 records (PMID 42093359, PMID 42993172) are online-ahead-of-print abstracts.
- **Quote length:** all quotes are short abstract excerpts. Full-text claims attributed to "search summary" were not verified against the abstract.

## Sources

- PubMed records, each at `https://pubmed.ncbi.nlm.nih.gov/<PMID>/`: 39500362, 39020240, 34524979, 26862015, 25697092, 14715827, 22072737, 35043964, 42093359, 42993172, 36652930, 1577471, 24140098, 10877510, 33547012, 34097983, 23291414, 37088984, 18645707, 28225307, 16008859, 8070426, 4288776, 2264576, 37032508, 41220582, 22815032, 38206738, 6296744, 6086702, 32820515, 27862157, 3878142, 27853336, 30614301, 16176874, 26647153, 36187111, 37542252, 7792822, 33509658, 22266943, 22170710, 18559916, 33626548, 15169901, 32472014, 30202919, 35225789, 38451917, 2026124, 31636948.
- [MedlinePlus Genetics: 17 alpha-hydroxylase/17,20-lyase deficiency](https://medlineplus.gov/genetics/condition/17-alpha-hydroxylase-17-20-lyase-deficiency/) (last updated 2016-03-01)
- [Monarch Initiative: MONDO:0008730](https://api-v3.monarchinitiative.org/v3/api/entity/MONDO:0008730)
- [HGNC: CYP17A1](https://rest.genenames.org/fetch/symbol/CYP17A1)
- [UniProt P05093](https://rest.uniprot.org/uniprotkb/P05093.txt)
- NCBI Gene, ClinVar and MeSH via [E-utilities](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/)
- [EBI OLS4](https://www.ebi.ac.uk/ols4/) for HPO, GO, CL, UBERON, CHEBI, NCIT and MONDO terms
- [Rare Hematology News entry](https://rarehematologynews.com/?p=3377) (secondary source for ICD-10 and Orphanet prevalence class)
- Open-access full texts: [PMC4976049](https://pmc.ncbi.nlm.nih.gov/articles/PMC4976049), [PMC11913080](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11913080/), [PMC11316693](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11316693/), [PMC8558848](https://pmc.ncbi.nlm.nih.gov/articles/PMC8558848), [PMC7260244](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7260244/), [PMC10401783](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10401783/)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 51 |
| Resolved | 51 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 26 |
| Quoted claims found in source | 26 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 51 |
| On topic | 45 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 100 |
| Resolved | 97 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 3 |
| Terms whose name was checked | 27 |
| Terms named correctly | 10 |
| Terms named as a **different** term | 3 |
| Terms whose name is worth a second look | 14 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0008730` (9 mentions) - the report calls it "if available"; MONDO calls it **congenital adrenal hyperplasia due to 17-alpha-hydroxylase deficiency**
- `HP:0030349` (1 mention) - the report calls it "Low androgens / testosterone"; HP calls it **Decreased circulating androgen concentration**
- `HP:0031215` (1 mention) - the report calls it "Low DHEA-S"; HP calls it **Decreased circulating dehydroepiandrosterone-sulfate concentration**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0000822` (1 mention) - the report calls it "Hypertension (low-renin)"; HP calls it **Hypertension**
- `HP:0000823` (1 mention) - the report calls it "Delayed or absent puberty"; HP calls it **Delayed puberty**
- `HP:0000138` (1 mention) - the report calls it "Ovarian cysts (46,XX)"; HP calls it **Ovarian cyst**
- `HP:0008221` (1 mention) - the report calls it "Adrenal hyperplasia, masses, myelolipoma"; HP calls it **Adrenal hyperplasia**
- `HP:0001508` (1 mention) - the report calls it "Failure to thrive in infancy"; HP calls it **Failure to thrive**
- `HP:0008163` (1 mention) - the report calls it "Low cortisol"; HP calls it **Decreased circulating cortisol level**, and lists "Low blood cortisol level" among its other names
- `HP:0003154` (1 mention) - the report calls it "Elevated ACTH"; HP calls it **Increased circulating ACTH level**, and lists "Increased plasma ACTH" among its other names
- `HP:0032362` (1 mention) - the report calls it "Elevated corticosterone"; HP calls it **Increased circulating corticosterone level**
- `HP:0031216` (1 mention) - the report calls it "Elevated progesterone"; HP calls it **Increased circulating progesterone**
- `HP:0003351` (1 mention) - the report calls it "Suppressed renin"; HP calls it **Decreased circulating renin concentration**, and lists "Suppressed plasma renin activity" among its other names
- `HP:0004319` (1 mention) - the report calls it "Low aldosterone (usually)"; HP calls it **Decreased circulating aldosterone concentration**, and lists "Low blood aldosterone level" among its other names
- `HP:0008214` (1 mention) - the report calls it "Low estradiol"; HP calls it **Decreased serum estradiol**
- `GO:0005789` (2 mentions) - the report calls it "Subcellular:** endoplasmic reticulum membrane"; GO calls it **endoplasmic reticulum membrane**
- `UBERON:0001235` (1 mention) - the report calls it "Primary organs:** adrenal cortex"; UBERON calls it **adrenal cortex**, and lists "suprarenal cortex" among its other names

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `MGI`.
