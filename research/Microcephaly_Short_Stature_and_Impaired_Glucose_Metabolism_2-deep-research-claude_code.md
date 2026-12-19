---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-10T15:59:06.304904'
end_time: '2026-12-10T16:05:50.251160'
duration_seconds: 403.95
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Microcephaly, Short Stature, and Impaired Glucose Metabolism 2
  mondo_id: MONDO:0014785
  category: Mendelian
  causal_genes: PPP1R15B
  omim_id: OMIM:616817
  synonyms: microcephaly, short stature, and impaired glucose metabolism 2; MSSGM2;
    microcephaly, short stature, and impaired glucose metabolism type 2; MSSGM2; PPP1R15B
    microcephaly, short stature, and impaired glucose metabolism; microcephaly, short
    stature, and impaired glucose metabolism caused by mutation in PPP1R15B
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
  web_search_requests: 11
  num_turns: 23
  total_cost_usd: 1.1986893949999997
  session_id: de889c1a-8551-48d5-a4df-450e308b8571
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 122
  retrieval_calls: 120
  assistant_text_blocks: 2
citation_count: 11
reference_validation:
  total_references: 17
  verified: 17
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 1
  quotes_valid: 1
  relevance_assessed: 17
  on_topic: 8
  validator_version: 0.8.0
term_validation:
  total_terms: 68
  verified: 63
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 40
  labels_matching: 40
  not_configured: 4
  not_configured_terms:
  - ORPHA:391408
  - MGI:2444211
  - RGD:1307944
  - MGI:3833920
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Microcephaly, Short Stature, and Impaired Glucose Metabolism 2
- **MONDO ID:** MONDO:0014785 (if available)
- **Causal gene(s):** PPP1R15B
- **OMIM:** OMIM:616817
- **Synonyms:** microcephaly, short stature, and impaired glucose metabolism 2; MSSGM2; microcephaly, short stature, and impaired glucose metabolism type 2; MSSGM2; PPP1R15B microcephaly, short stature, and impaired glucose metabolism; microcephaly, short stature, and impaired glucose metabolism caused by mutation in PPP1R15B
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Microcephaly, Short Stature, and Impaired Glucose Metabolism 2** covering all of the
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

Still gathering sources: I have the 2015 index paper and a 2026 case report so far, and am now pulling the remaining primary papers and database entries.

**Interpretation:** This report covers MONDO:0014785 (microcephaly, short stature, and impaired glucose metabolism 2), OMIM 616817, the disease caused by **biallelic variants in *PPP1R15B*** (HGNC:14951). It does not cover MSSGM1, which is a separately numbered entry with a different causal gene; it appears only under differential diagnosis.

**Retrieval limits:**
- OMIM returned HTTP 403, and PubMed/PMC article pages returned bot-check pages.
- Bibliographic data and abstract content came from Europe PMC's REST API, web search snippets and the full text of one paper (Abdulkarim 2015, PMC4713904).
- Europe PMC's terms limited verbatim quotation to about 125 characters, so quotes below are short excerpts. Material not marked as a quote is paraphrased.
- Ontology identifiers were checked against EBI OLS4 in this session.

---

# Microcephaly, Short Stature, and Impaired Glucose Metabolism 2 (MSSGM2; *PPP1R15B*-related)

## 1. Disease Information

**Overview.** MSSGM2 is a very rare autosomal recessive syndrome caused by homozygous missense variants in ***PPP1R15B***. The gene encodes CReP, the constitutively expressed regulatory (non-catalytic) subunit of a protein phosphatase 1 (PP1) holoenzyme that dephosphorylates translation initiation factor eIF2α.
- The core features are microcephaly, short stature/growth failure and intellectual disability.
- Youth- or adult-onset, autoantibody-negative, insulin-requiring diabetes occurs in a subset of patients.
- Abdulkarim et al. (2015, *Diabetes*, PMID 26159176, DOI 10.2337/db15-0477) state: "we report the first homozygous mutation in the PPP1R15B gene" and "The R658C mutation decreases PP1 binding and eIF2α dephosphorylation and results in β-cell apoptosis."
- Kernohan et al. (2015, *Hum Mol Genet*, PMID 26307080, DOI 10.1093/hmg/ddv337) reported a second consanguineous family with the same p.Arg658Cys variant. Their title states the variant "is associated with severe microcephaly, short stature and intellectual disability."

**Identifiers**

| Resource | ID | Source |
|---|---|---|
| MONDO | MONDO:0014785 (microcephaly, short stature, and impaired glucose metabolism 2) | OLS4 |
| OMIM | 616817 (phenotype); 613257 (*PPP1R15B* gene) | MONDO xref; HGNC |
| MedGen / UMLS | MedGen 906140; UMLS C4225195 | MONDO xrefs; [MedGen](https://ncbi.nlm.nih.gov/medgen/C4225195) |
| GARD | 0018460 | MONDO xref |
| Orphanet | No disease-specific entry was retrieved. One secondary source maps it to an umbrella term, ORPHA:391408 ([dismech](https://dismech.monarchinitiative.org/pages/disorders/Microcephaly,_Short_Stature,_and_Impaired_Glucose_Metabolism_2.html)). This is **not verified** against Orphanet. | — |
| ICD-10 / ICD-11 / MeSH | No disease-specific code was found. | — |
| KEGG DISEASE | H01923 ("Microcephaly, short stature, and impaired glucose metabolism") groups the MSSGM entries ([KEGG](https://www.kegg.jp/entry/H01923)). | web |

**Synonyms:** MSSGM2; microcephaly, short stature, and impaired glucose metabolism type 2; PPP1R15B microcephaly, short stature, and impaired glucose metabolism; microcephaly, short stature, and impaired glucose metabolism caused by mutation in PPP1R15B (MONDO, via OLS4).

**Data provenance:** All knowledge comes from individual patient case reports, about 3–5 families in total. There are no registries or aggregated cohorts.

## 2. Etiology

- **Causal factor:** Germline biallelic *PPP1R15B* variants that reduce the phosphatase function of the PPP1R15B–PP1 holoenzyme toward eIF2α-P. This causes chronic over-activation of the integrated stress response (ISR).
  - Kernohan et al. found that patient cells have "greatly diminished levels of PPP1R15B-PPP1C interaction," with increased p-eIF2α and resistance to cellular stress (PMID 26307080; abstract content via Europe PMC).
- **Genetic risk factors:**
  - The recurrent variant p.Arg658Cys (c.1972G>A) was found in two unrelated consanguineous families (PMIDs 26159176, 26307080).
  - p.Arg658Leu (c.1973G>T) was found in a 2026 case (PMID 42992521).
  - p.Asn423Asp (homozygous) is reported in a patient with microcephaly, developmental delay and intellectual disability (Fatalska 2024, PMID 38159565).
  - Parental consanguinity is the main family-level risk factor.
- **Environmental risk factors:** None identified.
  - Inferred, not demonstrated in patients: in vitro, ER stressors and saturated fatty acids (palmitate) induce PPP1R15B. PPP1R15B silencing increases β-cell apoptosis under these stresses (PMID 26159176). Metabolic/ER stress could therefore plausibly add to β-cell loss.
- **Protective factors:** None known. No modifier or protective alleles have been reported.
- **Gene–environment interaction:** Only hypothetical, based on the β-cell data above. CTD/GWAS sources were not searched productively for this ultra-rare disorder.

## 3. Phenotypes

Sources:
- **P1/P2**: the Algerian siblings (Abdulkarim 2015, PMID 26159176; full text read).
- **K**: the Kernohan siblings (PMID 26307080; abstract and snippets only).
- **E**: the Turkish-authored 2026 case, p.Arg658Leu (Erden 2026, PMID 42992521; abstract only).
- **M**: the cirrhosis family (Mohammad 2016, PMID 27640355). This is compound heterozygous and probably a distinct phenotype (see §4).

Across about 7 reported individuals in 4 families with the microcephaly phenotype (P1, P2, K×2, E, plus the N423D patient), frequency is qualitative.

| Phenotype | HPO | Onset / course | Frequency | Evidence |
|---|---|---|---|---|
| Microcephaly | HP:0000252 (Microcephaly) | Congenital/early; static | All reported | P1 adult head circumference 46 cm (−4.0 SD); P2; K "severe microcephaly"; E; N423D patient |
| Short stature / growth failure | HP:0004322 (Short stature); HP:0008897 (Postnatal growth retardation) | From birth (small for gestational age) | All reported | P1 adult height 155 cm (−3.2 SD); P2 139 cm (−4.2 SD); K; E "postnatal growth failure" |
| Small for gestational age | HP:0001518 (Small for gestational age) | Prenatal | P1, P2 | PMID 26159176 |
| Intellectual disability | HP:0001249 (Intellectual disability); HP:0010864 (Severe intellectual disability) | Childhood; static | All reported | P1 functioned at a 5–6-year-old level at age 15, needed full daily assistance; K; E; N423D |
| Global/motor developmental delay | HP:0001263 (Global developmental delay) | Infancy | E, N423D | PMIDs 42992521, 38159565 |
| Diabetes mellitus (autoantibody-negative, insulin-treated) | HP:0000819 (Diabetes mellitus) | 9 y (E), 15 y (P1), 28 y (P2, with ketosis) | 3 of 5 well-described R658 patients. Not reported in Kernohan's abstract. | P1 HbA1c 13.0% at diagnosis; islet cell, GAD and IA2 antibodies negative; low C-peptide |
| Hypoglycemia (on insulin) and seizures | HP:0001943 (Hypoglycemia); HP:0001250 (Seizure) | Under treatment | P1 | PMID 26159176 |
| Low weight / low BMI | HP:0004325 (Decreased body weight) | Lifelong | P1, P2 | Weight −3.2 to −4.0 SD |
| Delayed puberty | HP:0000823 (Delayed puberty) | Adolescence | P1 | Reached Tanner 5 by 28 y |
| Cryptorchidism | HP:0000028 (Cryptorchidism) | Congenital | P1 | Right testis, surgically corrected |
| Sensorineural hearing loss | HP:0000407 (Sensorineural hearing impairment) | Childhood | P1 ("neurogenic deafness"), E (bilateral) | |
| Kyphoscoliosis / scoliosis | HP:0002751 (Kyphoscoliosis); HP:0002650 (Scoliosis) | Childhood–adolescence | P1, E | |
| Pectus excavatum | HP:0000767 (Pectus excavatum) | | P1 | |
| Oligodontia; hypoplastic teeth | HP:0000677 (Oligodontia); HP:0000685 (Hypoplasia of teeth) | | P1 (both), P2 (dental hypoplasia) | |
| Sparse hair | HP:0008070 (Sparse hair) | | P1 | |
| High-pitched voice | HP:0001620 (Abnormally high-pitched voice) | | P1, P2 | |
| White matter rarefaction, ventricular enlargement | HP:0012762 (Cerebral white matter atrophy); HP:0002119 (Ventriculomegaly) | MRI at 15 y | P1 | Quote: "MRI showed rarefaction of the white matter" |
| Brainstem/cord hypoplasia; delayed myelination | HP:0002365 (Hypoplasia of the brainstem); HP:0002143 (Abnormal spinal cord morphology); HP:0002188 (Delayed CNS myelination) | Childhood MRI | K | PMID 26307080 |
| Facial features: synophrys, long philtrum, prominent ears, prognathism | HP:0000664 (Synophrys); HP:0000343 (Long philtrum); HP:0000411 (Protruding ear); HP:0000303 (Mandibular prognathia) | | E (Fig. 1 legend) | |
| Infantile cirrhosis requiring liver transplant | (no HPO term looked up) | 7 and 22 months | M family only | PMID 27640355 |

**Quality of life:** No EQ-5D, SF-36 or other measures have been published. The functional burden is set by severe intellectual disability (P1 required full daily assistance) and by brittle insulin-treated diabetes with severe hypoglycemia.

## 4. Genetic / Molecular Information

**Gene:** *PPP1R15B*, HGNC:14951.
- Entrez Gene 84919; located at 1q32.1; OMIM 613257; Ensembl ENSG00000158615; UniProt Q5SWA1.
- MANE Select transcript NM_032833.5 / ENST00000367188.5. Alias FLJ14744; protein name CReP.
- Source: [HGNC REST](https://rest.genenames.org/fetch/symbol/PPP1R15B).

**Reported variants**

| Variant (NM_032833) | Type | Zygosity / families | Phenotype | Functional effect | Ref |
|---|---|---|---|---|---|
| c.1972G>A, p.Arg658Cys | Missense in the RVxF-ΦΦ-R PP1-binding motif | Homozygous. Algerian consanguineous sibship; second consanguineous family (Kernohan) | MSSGM2 ± diabetes | Reduced PP1 binding (co-IP); slower eIF2α-P dephosphorylation in vitro; higher basal p-eIF2α in patient cells | 26159176, 26307080 |
| c.1973G>T, p.Arg658Leu | Missense, same codon | Homozygous, 1 proband | Microcephaly, growth failure, ID, sensorineural hearing loss, diabetes at age 9 | Not described in the abstract | 42992521 |
| p.Asn423Asp | Missense next to substrate-recruiting helix H1 | Homozygous, 1 patient | Microcephaly, developmental delay, ID | Reduced eIF2 substrate recruitment and dephosphorylation | 38159565 |
| Compound heterozygous (specific variants not retrieved) | — | Nonconsanguineous European-ancestry siblings | Infantile cirrhosis, growth impairment, neurodevelopmental anomalies | Increased p-eIF2α | 27640355 |

**R658C details from Abdulkarim et al. (PMID 26159176):**
- R658 is "highly conserved between organisms, including viruses." In the PP1 co-crystal structure, R658 inserts into a PP1 pocket and forms an ionic bond with PP1 D71.
- In silico tools predicted it to be damaging; the named tools are in Supplementary Table 6, which was not retrieved.
- Filtering steps excluded variants with MAF ≥0.005 in ExAC, EVS and dbSNP, and excluded any variant seen homozygous in those databases. A numerical gnomAD frequency was not retrieved.
- Sanger sequencing of 50 similar patients and 22 monogenic-diabetes families found no further biallelic *PPP1R15B* variants.

**Other genetic features:**
- **ClinVar/ACMG classification:** not retrieved in this session.
- **Origin:** germline in every case.
- **Mechanism:** hypomorphic, partial loss of function. Complete loss of *Ppp1r15b* in mice causes perinatal death (see §15), which suggests that human viable alleles are hypomorphic. This is an inference.
- **Modifier genes, epigenetics, chromosomal abnormalities:** none reported. Genomics England PanelApp lists *PPP1R15B* on its severe microcephaly panel ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/162/gene/PPP1R15B)).

## 5. Environmental Information

No environmental, lifestyle or infectious contributors are known. This is a monogenic germline disorder.

## 6. Mechanism / Pathophysiology

**Causal chain:**
1. Biallelic *PPP1R15B* missense variants change either the PP1-docking motif (R658C/L) or the eIF2-recruiting region (N423D). This **leads to** destabilized PPP1R15B–PP1c holoenzyme or reduced substrate recruitment (PMIDs 26159176, 26307080, 38159565).
2. Reduced holophosphatase activity **results in** slower dephosphorylation of eIF2α at Ser51. Basal p-eIF2α rises in patient cells and in *PPP1R15B*-silenced β-cells (PMIDs 26307080, 26159176).
3. Persistent eIF2α-P **causes** chronic ISR activation: global translation is reduced and ATF4/ATF3-type stress transcription is induced.
   - ATF3 was induced in β-cells (26159176).
   - Impaired protein synthesis was shown in R658C knock-in mouse brain (Reineke 2026, PMID 41926581).
   - Patient cells show a compensatory but ineffective rise in PPP1R15B mRNA and protein (26307080).
4. **Branch A, brain:** Chronic ISR in neurons **leads to** impaired synaptic plasticity and long-term memory, which is the mouse-model basis for intellectual disability (41926581). Cell-type-specific responses differ; deleting ATF4 in GABAergic neurons worsened cognition (Torkenczy 2026, PMID 42446983).
   - **Inferred:** reduced protein synthesis during neurodevelopment contributes to microcephaly, brainstem/cord hypoplasia and delayed myelination. This is not directly demonstrated.
5. **Branch B, β-cell:** In β-cells the ISR **leads to** upregulation of the BH3-only proteins DP5 and PUMA. These activate the mitochondrial (intrinsic) apoptosis pathway, with cytochrome c release and cleavage of caspases 9 and 3. The result is β-cell apoptosis, under basal conditions and increased by ER or lipotoxic stress (in vitro; PMID 26159176).
   - Silencing also reduces insulin content by 20% and blunts glucose-stimulated insulin secretion.
   - **Inferred:** progressive β-cell loss **results in** insulin-deficient, autoantibody-negative diabetes in adolescence or adulthood.
6. **Branch C, growth/skeleton/blood:** *Ppp1r15b*−/− mice show growth retardation and impaired erythropoiesis. Both are rescued by the non-phosphorylatable Eif2a S51A allele (Harding 2009, PMID 19181853).
   - **Inferred:** short stature and skeletal anomalies are eIF2α-P-dependent growth effects.
   - The authors of PMID 26159176 propose that dysregulated eIF2α phosphorylation, whether excessive (PPP1R15B, IER3IP1) or deficient (EIF2AK3), "is detrimental to β-cells, neurons, and bone."
7. **Branch D, liver (compound heterozygous family):** Increased p-eIF2α **is associated with** infantile cirrhosis. The mechanism is undefined (PMID 27640355).

**Other mechanistic detail:**
- **Normal protein function:**
  - CReP is a constitutive eIF2α phosphatase subunit. Knocking it down raises p-eIF2α and protects cultured cells against oxidative stress (Jousse 2003, PMID 14638860).
  - The substrate-recruitment region is largely disordered. Short helices clamp trimeric eIF2 away from the phosphosite (PMID 38159565).
  - Raphin1 selectively inhibits the R15B–PP1c holoenzyme (Krzyzosiak 2018, PMID 30057111).
- **GO terms:**
  - GO:0006470 (protein dephosphorylation)
  - GO:0006446 (regulation of translational initiation)
  - GO:0140467 (integrated stress response signaling)
  - GO:0034976 (response to endoplasmic reticulum stress)
  - GO:0036499 (PERK-mediated unfolded protein response); PERK inhibition blocked PPP1R15B induction in INS-1E cells
  - GO:0097193 (intrinsic apoptotic signaling pathway)
  - GO:0030073 (insulin secretion)
  - GO:0007420 (brain development)
  - GO:0030218 (erythrocyte differentiation), from the mouse model
- **Cell types:**
  - CL:0000169 (type B pancreatic cell)
  - CL:0000540 (neuron)
  - CL:0000128 (oligodendrocyte); involvement is inferred from delayed myelination
  - CL:0000057 (fibroblast); patient cells
  - CL:0000765 (erythroblast); mouse
- **Immune involvement:** none reported. **Metabolic changes:** hyperglycemia, from insulin deficiency.
- **Molecular profiling:** single-cell RNA-seq and scATAC-seq brain atlas of R658C mice (PMID 42446983). No human omics data exist.

## 7. Anatomical Structures Affected

**Primary organs and tissues:**
- UBERON:0000955 (brain): microcephaly
- UBERON:0002437 (cerebral hemisphere white matter)
- UBERON:0002298 (brainstem)
- UBERON:0002240 (spinal cord)
- UBERON:0001264 (pancreas) / UBERON:0000006 (islet of Langerhans): diabetes
- UBERON:0001434 (skeletal system): short stature, kyphoscoliosis, pectus excavatum
- UBERON:0001846 (internal ear): sensorineural hearing loss
- Teeth and hair (ectodermal tissues)
- Liver, in the compound heterozygous family only

**Body systems:** nervous, endocrine, skeletal, auditory and integumentary/dental.

**Subcellular:**
- GO:0000164 (protein phosphatase type 1 complex)
- GO:0005783 (endoplasmic reticulum): PPP1R15B acts on ER-stress-regulated translation
- Mitochondria-mediated apoptosis

**Laterality:** bilateral and symmetric (hearing loss is bilateral in case E).

## 8. Temporal Development

- **Onset:**
  - Prenatal: small for gestational age.
  - Congenital/infantile: microcephaly and growth failure.
  - Childhood: intellectual disability becomes evident.
  - Diabetes: age 9 to 28 years.
- **Course:**
  - Neurodevelopmental features are static.
  - Diabetes is progressive and insulin-requiring. P1 still had detectable glucagon-stimulated C-peptide at 28 years, so residual β-cell function persisted.
  - The disease is lifelong. There are no remissions and no disease staging.
- **Critical periods:** fetal and early-childhood brain and somatic growth. A window for β-cell preservation before diabetes onset is inferred.

## 9. Inheritance and Population

- **Inheritance:** autosomal recessive (HP:0000007, Autosomal recessive inheritance). Variants segregated in the families, and unaffected relatives tested in the Algerian family were not homozygous.
- **Epidemiology:** prevalence <1/1,000,000, with about 5 families described worldwide (Algerian; Kernohan family, which OMIM reportedly describes as Canadian according to a search snippet; Erden 2026 proband; N423D patient; European-ancestry cirrhosis sibship). The 2026 report states: "To date, only three families with PPP1R15B variants have been reported" (PMID 42992521).
- **Population genetics:**
  - Consanguinity is present in most families.
  - Recurrence of codon 658 (R658C in two families, R658L in one) suggests a mutational hotspot. This is inferred.
  - No founder effect has been demonstrated, and carrier frequency is unknown.
- **Penetrance and expressivity:** penetrance appears complete for the neurodevelopmental and growth features. Expressivity is variable for diabetes: onset ranged from 9 to 28 years and diabetes was absent from the Kernohan abstract.
- **Sex ratio:** both sexes are affected.
- **Not reported:** anticipation and germline mosaicism.

## 10. Diagnostics

- **Clinical and laboratory work-up:**
  - Growth and head circumference SD scores
  - Fasting glucose and HbA1c (HbA1c was 13.0% at presentation in P1)
  - Islet autoantibodies (GAD, IA2, islet cell antibodies), which are negative
  - Fasting and stimulated C-peptide
  - GH stimulation and IGF-1 (normal in P1)
  - Audiometry; brain MRI (white matter rarefaction, brainstem/cord hypoplasia, delayed myelination); spine radiographs
  - Liver evaluation, given the cirrhosis report
- **Genetic testing:**
  - Exome sequencing (NCIT:C101295, Whole Exome Sequencing) identified every reported case.
  - Microcephaly and syndromic/monogenic-diabetes panels should include *PPP1R15B*; it is on the PanelApp severe microcephaly panel.
  - Genome sequencing is also appropriate.
  - CMA, karyotype, mtDNA and repeat testing are not relevant to the causal variants but are useful in differential work-up.
- **Research biomarkers:** functional assays of p-eIF2α and PPP1R15B–PP1 binding in fibroblasts. These are not clinically validated.
- **Differential diagnosis:**
  - MSSGM1 (*IER3IP1*): neonatal diabetes, microcephaly, epilepsy
  - Wolcott–Rallison syndrome (*EIF2AK3*): neonatal diabetes, epiphyseal dysplasia
  - MEHMO / *EIF2S3* eIF2-related neuroendocrinopathy (X-linked)
  - *DNAJC3*-related diabetes with neurodegeneration
  - Wolfram syndrome; primary microcephaly genes; Seckel-spectrum disorders
  - Reviewed in Di Pasquale 2025, PMID 40970566, and the "Monogenic and syndromic diabetes due to ER stress" review, PMID 32518033 (titles only retrieved)
- **Screening:** none is established. Cascade carrier testing within families is possible.

## 11. Outcome / Prognosis

- **Survival:** no data. P1 and P2 were alive at 28 and 31 years.
- **Morbidity:**
  - Severe, lifelong intellectual disability.
  - Insulin dependence. In P1 this was complicated by glucose variability, severe hypoglycemia and seizures.
  - Skeletal deformity and hearing loss.
  - In the compound heterozygous family, liver failure needing transplant at 7 and 22 months.
- **Prognostic factors and biomarkers:** none established.

## 12. Treatment

There is no disease-specific therapy. Management is supportive.

- **Insulin therapy:** NCIT:C2271 (Insulin); CHEBI:145810 (insulin).
  - P1 started at about 0.5 U/kg/day; P2 at about 0.7 U/kg/day.
  - Because residual C-peptide is preserved and severe hypoglycemia occurred, the authors suggest cautious dosing (PMID 26159176).
- **Supportive care:** hearing aids; orthopedic care for scoliosis; orchidopexy (performed in P1); special education and daily-living support; dental care.
- **Liver transplantation** for the cirrhosis phenotype (PMID 27640355).
- **Genetic counseling:** NCIT:C15240 (Genetic Counseling).
- **Experimental and preclinical only (no human trials):**
  - In R658C mice, deficits are "directly due to ISR activation," which makes the ISR a target. The viral PPP1R15B ortholog DP71L, a pan-ISR inhibitor, reversed cognitive deficits in other mouse models (PMID 41926581). Small-molecule ISR inhibitors such as ISRIB are mechanistically relevant but **untested** in MSSGM2.
  - Guanabenz (CHEBI:5553) and Sephin1/icerguastat (CHEBI:233229) target PPP1R15A and Raphin1 targets PPP1R15B. All of these would **raise** eIF2α-P and are mechanistically contraindicated. This is an inference.
- **ClinicalTrials.gov:** no trials were identified.
- **Pharmacogenomics:** none.

## 13. Prevention

- **Primary prevention:** carrier testing in consanguineous families, prenatal diagnosis and preimplantation genetic testing once the familial variants are known. Recurrence risk is 25% per pregnancy.
- **Secondary prevention:** proposed (not evidence-based) annual glucose/HbA1c screening for diagnosed patients, given diabetes onset as early as age 9; also early hearing assessment and spine surveillance.
- **Tertiary prevention:** hypoglycemia-avoiding insulin regimens.
- **Not applicable:** vaccines and public-health measures.

## 14. Other Species / Natural Disease

- No naturally occurring animal disease was found; OMIA was not searched successfully.
- Orthologs: mouse *Ppp1r15b* (MGI:2444211, NCBITaxon:10090, Mus musculus) and rat (RGD:1307944).
- R658 is conserved across organisms "including viruses" (PMID 26159176). The African swine fever virus protein DP71L is a functional viral mimic of PPP1R15 (PMID 41926581).

## 15. Model Organisms

| Model | Phenotype / recapitulation | Ref |
|---|---|---|
| *Ppp1r15b*−/− mouse (N-terminal deletion) | Survives gestation but shows severe growth retardation, impaired erythropoiesis and perinatal death. Rescued by Eif2a S51A, showing eIF2α-P dependence. Models the growth component; null is more severe than the human hypomorphic alleles. | Harding 2009, PMID 19181853 (MGI allele [MGI:3833920](https://www.informatics.jax.org/allele/MGI:3833920)) |
| *Ppp1r15a*/*Ppp1r15b* double knockout | Preimplantation lethal | 19181853 |
| *Ppp1r15b* R658C knock-in mouse | Destabilized PPP1R15B–PP1 complex, persistent ISR, impaired protein synthesis, long-term memory deficits. Models intellectual disability. Glucose and growth phenotypes were not reported in the retrieved abstracts. | Reineke 2026, PMID 41926581; Torkenczy 2026, PMID 42446983 |
| INS-1E rat β-cells and primary rat β-cells, *PPP1R15B* siRNA | Raised p-eIF2α, apoptosis via DP5/PUMA, impaired insulin secretion. Models diabetes. | 26159176 |
| HEK293T overexpression (R658C) | PP1-binding and dephosphorylation assays | 26159176 |
| Patient fibroblasts / cells | Raised p-eIF2α, stress resistance, compensatory PPP1R15B upregulation | 26307080 |

**Model limitations:** no model shows microcephaly or diabetes in a whole organism, and no zebrafish, *Drosophila* or iPSC models were identified.

---

### Key references
- PMID 26159176: Abdulkarim B … Julier C. *Diabetes* 2015;64:3951–62. https://pmc.ncbi.nlm.nih.gov/articles/PMC4713904
- PMID 26307080: Kernohan KD … Boycott KM. *Hum Mol Genet* 2015;24:6293–300. https://www.pubmed.gov/26307080/
- PMID 42992521: Erden D … Böber E. *Arch Endocrinol Metab* 2026;70(6):e260131. https://www.aem-sbem.com/article/a-rare-homozygous-ppp1r15b-variant-in-a-child-with-diabetes-microcephaly-and-growth-failure/
- PMID 38159565: Fatalska A … Bertolotti A. *Mol Cell* 2024. https://pubmed.ncbi.nlm.nih.gov/38159565/
- PMID 27640355: Mohammad S … Whitington PF. *J Pediatr* 2016;179:144–149.
- PMID 19181853: Harding HP … Ron D. *PNAS* 2009;106:1832–7. https://pmc.ncbi.nlm.nih.gov/articles/PMC2644123
- PMID 14638860: Jousse C … Ron D. *J Cell Biol* 2003.
- PMID 30057111: Krzyzosiak A … Bertolotti A. *Cell* 2018.
- PMID 41926581: Reineke LC … Costa-Mattioli M. *Science* 2026. PMID 42446983: Torkenczy K … Costa-Mattioli M. *PNAS* 2026.
- PMID 28951826: Cnop M et al. *Mol Metab* 2017 (review). PMID 40970566: Di Pasquale et al. *Clin Genet* 2025 (review).

**Not available in this run:** OMIM full text, a verified Orphanet ID, ClinVar classifications, gnomAD frequencies, Kernohan's full clinical tables, and the full texts of the Erden 2026 and Mohammad 2016 papers.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 17 |
| Resolved | 17 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 1 |
| Quoted claims found in source | 1 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 17 |
| On topic | 8 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 68 |
| Resolved | 63 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 4 |
| Terms whose name was checked | 40 |
| Terms named correctly | 40 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:391408` (1 mention)
- `MGI:2444211` (1 mention)
- `RGD:1307944` (1 mention)
- `MGI:3833920` (3 mentions)

63 of 68 terms resolved to a current term; the rest could not be looked up either way.