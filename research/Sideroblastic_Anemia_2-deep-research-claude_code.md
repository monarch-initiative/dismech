---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-28T17:51:26.510857'
end_time: '2026-12-28T17:56:19.400569'
duration_seconds: 292.89
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Sideroblastic Anemia 2
  mondo_id: MONDO:0008785
  category: Mendelian
  causal_genes: SLC25A38
  omim_id: OMIM:205950
  synonyms: SIDBA2; anemia, sideroblastic, 2, pyridoxine-refractory; SLC25A38 congenital
    sideroblastic anemia; SLC25A38-CSA; autosomal recessive pyridoxine-refractory
    sideroblastic anemia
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
  web_search_requests: 6
  num_turns: 14
  total_cost_usd: 1.0032592999999999
  session_id: 899ce198-3fa1-4170-b5de-bc99b7302fb7
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 120
  retrieval_calls: 118
  assistant_text_blocks: 2
citation_count: 8
reference_validation:
  total_references: 25
  verified: 25
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 11
  quotes_valid: 11
  quotes_not_checkable: 2
  relevance_assessed: 25
  on_topic: 18
  validator_version: 0.8.0
term_validation:
  total_terms: 58
  verified: 38
  not_found: 0
  obsolete: 0
  unverifiable: 18
  confabulation_rate: 0.0
  labels_checked: 25
  labels_matching: 25
  not_configured: 2
  not_configured_terms:
  - OMIM:205950
  - ORPHA:260305
  service_unreachable: 17
  obsolescence_unchecked: 10
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Sideroblastic Anemia 2
- **MONDO ID:** MONDO:0008785 (if available)
- **Causal gene(s):** SLC25A38
- **OMIM:** OMIM:205950
- **Synonyms:** SIDBA2; anemia, sideroblastic, 2, pyridoxine-refractory; SLC25A38 congenital sideroblastic anemia; SLC25A38-CSA; autosomal recessive pyridoxine-refractory sideroblastic anemia
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Sideroblastic Anemia 2** covering all of the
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

Retrieved the main papers and database records. Now checking newer literature and looking up ontology term IDs.

# Sideroblastic Anemia 2 (SIDBA2; MONDO:0008785): research report

**Scope.** This report covers the disease defined by MONDO:0008785 / OMIM:205950. It is autosomal recessive, pyridoxine-refractory congenital sideroblastic anemia (CSA) caused by biallelic variants in **SLC25A38** (HGNC:26054; NCBI Gene 54977; OMIM gene 610819). SLC25A38 encodes the mitochondrial glycine carrier of erythroid cells. It does not cover X-linked ALAS2 sideroblastic anemia (SIDBA1) or the syndromic forms caused by ABCB7, PUS1, YARS2 and other genes.

**How sources were retrieved.** I searched the web, read full text from PMC, pulled abstracts from Europe PMC, and looked up ontology IDs through EBI OLS4. Several sources could not be reached:
- **OMIM:** blocked (HTTP 403).
- **Orphanet:** returned only a bot-check page.
- **PubMed pages:** returned a cookie wall.
- **Not queried:** ClinVar, gnomAD, ClinicalTrials.gov, MGI and ZFIN.

Wherever a fact depends on one of those resources, I say it was not retrieved. Every PMID, quote and ontology ID below was retrieved in this session. A few numbers came from a model-generated summary of text I could not read verbatim; these are marked **[unverified]**.

---

## 1. Disease information

**Overview.** SIDBA2 is a severe, non-syndromic, microcytic/hypochromic congenital sideroblastic anemia. It presents in the fetal, neonatal or infant period. It does not respond to pyridoxine, and most patients become transfusion-dependent with secondary iron overload.

The gene was found by positional cloning (Guernsey et al., *Nat Genet* 2009, PMID 19412178). The authors concluded that "SLC25A38 is important for the biosynthesis of heme in eukaryotes."

A 2021 cohort and review states: "Mutations in the mitochondrial glycine carrier SLC25A38 cause the most common recessive form of CSA" (Heeney et al., *Hum Mutat* 2021, PMID 34298585). An accompanying editorial described the disease as "a severe disease, not responsive to pyridoxine," with a course "very similar to that of thalassemia major" (Cazzola & Invernizzi, *Haematologica* 2011, PMID 21632840).

**Identifiers**

| Resource | ID | Note |
|---|---|---|
| MONDO | MONDO:0008785 (sideroblastic anemia 2) | Retrieved via OLS4 |
| OMIM (phenotype) | 205950 | Cited by UniProt Q96DW6 |
| OMIM (gene) | 610819 | Cited by UniProt |
| Orphanet | ORPHA:260305 ("Autosomal recessive sideroblastic anemia") | From UniProt's cross-reference only; Orphanet page not retrieved |
| ICD-10 / ICD-11 / MeSH | Not retrieved | Probably falls under the generic sideroblastic anemia codes; not checked |
| HPO (closest disease-level phenotype) | HP:0001924 (Sideroblastic anemia) | HP:0005522 (Pyridoxine-responsive sideroblastic anemia) is *not* appropriate, because this disease is pyridoxine-refractory |

**Synonyms**
- From MONDO: SIDBA2; pyridoxine refractory sideroblastic anemia/anaemia; sideroblastic anemia pyridoxine-refractory autosomal recessive.
- From UniProt: "Anemia, sideroblastic, 2, pyridoxine-refractory."
- Literature usage: SLC25A38-CSA; SLC25A38 congenital sideroblastic anemia.

**Data source type.** The information is aggregated from case series, cohorts and single case reports. There is no EHR-based or registry dataset.

## 2. Etiology

- **Cause.** Germline biallelic (homozygous or compound heterozygous) loss-of-function variants in *SLC25A38* (PMIDs 19412178, 21393332, 34298585).
- **Genetic risk factors**
  - Consanguinity and founder populations. Guernsey's families "derived from a local subpopulation isolate, consistent with a possible genetic founder effect" (PMID 21632840). Heeney et al. cite "Acadians from the Canadian Maritime Provinces" as a founder population (PMID 34298585).
  - Iranian families. Mehri et al. suggested SLC25A38 variants "could be a prevalent cause of congenital sideroblastic anemia (CSA) in the Iranian population" (PMID 29499877).
- **Possible modifier.** A 2026 case report described "a novel variant in the NLRP1 gene (p.V939M) identified in a patient" with SLC25A38-CSA and linked it to inflammasome activation and disease severity (PMID 42783502). This is a single case and should be treated as hypothesis-level.
- **Environmental risk factors.** None are known; the disease is monogenic.
- **Protective factors.** None identified, genetic or environmental.
- **Gene–environment interactions.**
  - Model systems suggest that glycine and folate availability affect the phenotype. Glycine rescued heme in *hem25*Δ yeast. Glycine plus folate, but not glycine alone, restored hemoglobin in zebrafish knockdowns (PMID 26821380).
  - This did not hold in humans. In three patients, glycine plus folate had "No significant impact... on transfusion requirements or any hematologic parameters" (PMID 27038157).
  - Iron loading from transfusions is an iatrogenic exposure that drives the main morbidity (see §11).

## 3. Phenotypes

Frequencies come from the Heeney cohort (n=31, PMID 34298585) unless stated otherwise.

| Phenotype | HPO | Type | Onset / frequency / severity |
|---|---|---|---|
| Sideroblastic anemia; ring sideroblasts in marrow | HP:0001924 (Sideroblastic anemia); HP:0004864 (Elevated bone marrow ring sideroblast count) | Lab / pathology | Defining feature, ~100% |
| Microcytic anemia | HP:0001935 (Microcytic anemia); HP:0025066 (Decreased mean corpuscular volume) | Lab | Universal. "severe, non-syndromic, microcytic/hypochromic" (PMID 21393332). Example: MCV 57 fL and Hb 3.3 g/dL at 2.5 months (PMID 30214775) |
| Hypochromic anemia | HP:0001931 (Hypochromic anemia) | Lab | Universal (PMID 21393332) |
| Pyridoxine refractoriness | Not available as an HPO term | Treatment response | "In 20 of 20 patients for whom oral pyridoxine was prescribed, there was no improvement in the hemoglobin" (PMID 34298585) |
| Hydrops fetalis | HP:0001789 (Hydrops fetalis) | Clinical sign | 2/31 (~6%) presented in utero |
| Neonatal / infantile onset | HP:0003623 (Neonatal onset); HP:0003593 (Infantile onset) | Onset | Neonatal 16/31 (52%); infancy 10/31 (32%); one at age 4 and one at age 14 |
| Pallor | HP:0000980 (Pallor) | Sign | "pale since birth" (PMID 30214775) |
| Transfusion dependence | No HPO term found | Clinical | Most patients. One patient did not need regular transfusion until age 20 (PMID 21393332), showing some variability |
| Secondary iron overload / raised ferritin | HP:0003281 (Increased circulating ferritin concentration); HP:0012463 (Elevated transferrin saturation) | Lab | "All patients surviving early childhood have developed secondary iron overload and have required chelation" (PMID 34298585). Ferritin 1700 ng/mL by 15 months, liver iron 5.3 mg/g dry weight (PMID 30214775) |
| Cardiomyopathy (iron-related) | HP:0001638 (Cardiomyopathy) | Complication | 1/31 died at age 18 of cardiomyopathy (PMID 34298585) |
| Hepatosplenomegaly | HP:0001433 (Hepatosplenomegaly) | Sign | Expected in transfusion-dependent anemia; frequency not retrieved |
| Vacuolated marrow precursors (can mimic Pearson syndrome) | No HPO term | Pathology | Case report, PMID 38604808 (no abstract available) |

**Quality of life.** No EQ-5D, SF-36 or other quality-of-life studies were found. The burden is expected to resemble thalassemia major (lifelong transfusions and chelation; PMID 21632840), but that comparison is inferred.

## 4. Genetic and molecular information

**Gene and protein**
- Gene: *SLC25A38*, HGNC:26054, Ensembl ENSG00000144659, RefSeq NM_017875.4 / NP_060345.2, MANE Select ENST00000650617.1.
- Protein: UniProt Q96DW6, "Mitochondrial glycine transporter," 304 amino acids. It is a multi-pass protein of the "Mitochondrion inner membrane" and is "Preferentially expressed in erythroid cells."
- UniProt also notes a separate pro-apoptotic function.

**Variants reported in retrieved sources.** All are germline. The heterogeneous loss-of-function types (nonsense, frameshift, splice and missense) fit a loss-of-function mechanism.

| Variant | Type | Source |
|---|---|---|
| c.832C>T p.(Arg278*) | Nonsense | PMID 34298585; homozygous in a Hispanic child, PMID 30214775 |
| c.324_325del p.(Tyr109Leufs*43) | Frameshift; recurrent | PMIDs 21393332, 34298585 |
| c.349C>T p.(Arg117*) | Nonsense; recurrent | PMIDs 21393332, 34298585 |
| c.276+1G>A; c.457-1G>T | Splice | PMID 34298585 |
| c.625G>C p.(Asp209His) | Missense, predicted to affect splicing | PMID 21393332; UniProt (rs146864395) |
| p.Gln56Lys, p.Arg134Cys, p.Ile147Asn, p.Arg187Gln, p.Pro190Arg, p.Gly228Val, p.Arg278Gly | Missense | PMID 21393332 |
| p.Gly130Glu, p.Arg134His, p.Arg187Pro (rs121918331) | Missense | UniProt, citing PMID 19412178 |
| c.482_485del p.(Ile161Thrfs*4) | Frameshift; reclassified from likely pathogenic to pathogenic | PMID 41714435 (Iran, 2026) |
| c.587T>C p.(Leu196Pro) | Missense, homozygous | Tunisian pediatric series, *Ann Hematol* 2025 (PMID not retrieved) |
| Two novel frameshifts plus one known missense | — | Four Iranian families with 18 individuals (PMID 29499877) |

**Overall burden and recurrence**
- As of 2021, 69 families and 36 causative variants had been described (PMID 34298585).
- Kannengiesser et al. found biallelic variants in 11 of 24 ALAS2-negative, pyridoxine-refractory probands. They concluded that "Missense mutations are shown to be of importance as are mutations that affect protein production" (PMID 21393332).
- **[unverified]** c.324_325del or c.349C>T may account for about one-third of families (PMID 34298585).

**Not retrieved:** ACMG classifications from ClinVar or ClinGen, and gnomAD allele or carrier frequencies. These should be pulled directly.

**Other genetic layers**
- Modifier genes: only the single NLRP1 case (PMID 42783502).
- Epigenetics: no data.
- Chromosomal abnormalities: none reported. A known locus coordinate was not retrieved.

## 5. Environmental information

There are no environmental, lifestyle or infectious causes; the disease is monogenic. The relevant non-genetic factor is transfusional iron loading, which causes much of the morbidity. Glycine and folate supply modify the phenotype in models only (PMID 26821380).

## 6. Mechanism and pathophysiology

**Causal chain**
1. Biallelic loss-of-function *SLC25A38* variants **lead to** absent or non-functional SLC25A38 in the inner mitochondrial membrane of erythroid precursors. The loss-of-function mechanism is inferred from the variant spectrum.
2. Loss of the carrier **results in** less glycine imported into the mitochondrial matrix.
   - In yeast *hem25*Δ, intramitochondrial glycine fell by about 70% (0.64 vs 2.17 nmol/mg protein). Human SLC25A38 complemented the defect.
   - Transport kinetics: Km 0.75 mM, with a very narrow substrate specificity "virtually confined to glycine."
   - Source: Lunetti et al., *J Biol Chem* 2016, PMID 27476175, which concludes that "Hem25p and its human orthologue SLC25A38 are the main mitochondrial glycine transporters required for heme synthesis." Evidence is in vitro and yeast.
3. Low matrix glycine **limits** the first, ALAS-catalysed step of heme synthesis (glycine + succinyl-CoA → 5-aminolevulinate). Mitochondrial ALA fell from 0.4 to 0.04 nmol/mg (PMID 27476175), and heme fell by 50% in *hem25*Δ yeast (PMID 26821380).
4. Reduced heme synthesis **leads to** less protoporphyrin IX available to incorporate iron. Iron imported into erythroblast mitochondria therefore accumulates as mitochondrial iron deposits, seen as **ring sideroblasts**. This step is inferred from general CSA biology; I retrieved no SLC25A38-specific ultrastructural study.
5. Heme deficiency **results in** less hemoglobin per cell (hypochromia, microcytosis) and ineffective erythropoiesis, which **causes** severe congenital anemia. In zebrafish, knockdown of both *slc25a38a* and *slc25a38b* gave a "50% decrease in hemoglobin level" (PMID 26821380).
6. Branch to complications:
   - **6a.** Anemia **requires** chronic red cell transfusion, which **leads to** secondary iron overload in the liver and heart, and in turn to cardiomyopathy and death (one patient at age 18; PMID 34298585).
   - **6b.** Ineffective erythropoiesis may add to iron overload by increasing intestinal iron absorption. This is inferred and was not shown for this disease.
   - **6c.** Severe anemia in utero **results in** hydrops fetalis (2/31 patients).
7. A side branch involves folate. Glycine supply for heme depends partly on one-carbon (folate) metabolism; cytoplasmic Gly1 is the main glycine source in yeast. This is why folate was needed with glycine in zebrafish (PMID 26821380). Ymc1 may act as a secondary glycine importer in yeast. Neither finding translated into benefit in humans (PMID 27038157).

**Ontology mapping**
- GO biological process: GO:1904983 (glycine import into mitochondrion), upstream; GO:0006783 (heme biosynthetic process); GO:0030218 (erythrocyte differentiation); GO:0006879 (intracellular iron ion homeostasis), downstream.
- GO molecular function: GO:0015187 (glycine transmembrane transporter activity).
- GO cellular component: GO:0005743 (mitochondrial inner membrane).
- Cell types: CL:0000547 (proerythroblast) and CL:0000765 (erythroblast) as primary; CL:0000232 (erythrocyte) as downstream; CL:0000182 (hepatocyte) and CL:0000746 (cardiac muscle cell) as secondary targets of iron overload. There is no CL term for "sideroblast."
- Chemicals: CHEBI:15428 (glycine), CHEBI:15380 (succinyl-CoA), CHEBI:17549 (5-aminolevulinic acid), CHEBI:15430 (protoporphyrin), CHEBI:30413 (heme), CHEBI:29034 (iron(3+)), CHEBI:27470 (folic acid).

**Other mechanism categories.** I found no data on transcriptomics, proteomics, metabolomics, single-cell analysis or CRISPR screens. Immune involvement is limited to the NLRP1 case report (PMID 42783502).

## 7. Anatomical structures affected

- **Primary:** UBERON:0002371 (bone marrow), which contains the erythroid precursors; UBERON:0000178 (blood).
- **Secondary (iron overload):** UBERON:0002107 (liver) and UBERON:0000948 (heart), both documented (PMIDs 30214775, 34298585). UBERON:0002106 (spleen) is plausible, and UBERON:0000016 (endocrine pancreas) is at theoretical risk; neither is documented in the retrieved sources.
- **Subcellular:** GO:0005743 (mitochondrial inner membrane) in erythroid cells.
- **Lateralization:** not applicable, as the disease is systemic.

## 8. Temporal development

- **Onset:** congenital. Presentation is in utero (hydrops), neonatal (most patients), in infancy, or rarely in childhood (ages 4 and 14) (PMID 34298585).
- **Course:** chronic and lifelong. The anemia is stable but transfusion-dependent, and iron overload accumulates over time.
- **Remission:** none spontaneous. Remission occurs only with allogeneic HSCT.
- **Critical window:** early childhood. This is when iron overload begins, and when HSCT has been recommended ("should, therefore, be considered in young patients," PMID 21632840).

## 9. Inheritance and population

- **Inheritance:** HP:0000007 (Autosomal recessive inheritance).
- **Penetrance:** apparently complete in biallelic carriers. Parents who carry one variant are healthy (PMID 30214775).
- **Expressivity:** variable in age of onset and transfusion need; one patient was transfusion-free until age 20 (PMID 21393332).
- **Anticipation:** not applicable.
- **Germline mosaicism:** not reported.
- **Prevalence:** fewer than 70 reported families worldwide (PMID 34298585). Population prevalence and incidence are unknown, and the Orphanet prevalence was not retrieved.
- **Populations:** Acadian / Canadian Maritime founder population; Iran (PMIDs 29499877, 41714435); many other groups, including European, Hispanic, Middle Eastern, Asian and Tunisian patients (PMIDs 21393332, 30214775).
- **Sex ratio:** about 1:1 (16 male, 15 female; PMID 34298585).
- **Carrier frequency:** not retrieved from gnomAD.

## 10. Diagnostics

- **Laboratory**
  - Complete blood count with microcytic, hypochromic indices.
  - Peripheral smear.
  - Bone marrow aspirate with Perls (Prussian blue) stain to show ring sideroblasts.
  - Iron studies: ferritin and transferrin saturation.
  - Liver iron (MRI or biopsy) and cardiac MRI T2* to monitor overload. One case had liver iron 5.3 mg/g and normal cardiac T2* of 41.5 ms (PMID 30214775).
- **Genetic testing**
  - Single-gene or CSA panel testing (*ALAS2*, *SLC25A38*, *ABCB7*, *GLRX5*, *HSPA9*, *PUS1*, *YARS2*, *TRNT1*, mtDNA).
  - Whole exome sequencing (NCIT:C101295) has proven useful (PMIDs 29499877, 41714435; Tunisian series 2025).
  - In an Indian cohort study using comprehensive genomic analysis, "Congenital sideroblastic anemia was the most common diagnosis (14/23; 61%)" (PMID 38360212; not specific to SLC25A38).
  - Mitochondrial DNA testing helps exclude Pearson syndrome.
- **Differential diagnosis**
  - X-linked ALAS2 sideroblastic anemia, which often responds to pyridoxine.
  - Pearson syndrome (mtDNA deletion; marrow vacuoles can resemble SIDBA2, PMID 38604808).
  - ABCB7 (with ataxia), PUS1/YARS2 (myopathy and lactic acidosis), and TRNT1 (SIFD).
  - β-thalassemia major and iron-deficiency anemia, both of which are also microcytic.
  - A 2026 review proposes a diagnostic algorithm for inherited microcytic anemias (PMID 42751195).
- **Screening:** there is no newborn screening. Cascade carrier testing and prenatal or preimplantation testing are possible once familial variants are known.

## 11. Outcome and prognosis

- **Mortality:** In the Heeney cohort, one patient died at age 18 of iron-related cardiomyopathy and one at age 3 of sepsis (PMID 34298585). Formal survival statistics are not available.
- **Morbidity:** universal secondary iron overload in survivors of early childhood, with risk of cardiac and hepatic damage.
- **Recovery:** Allogeneic HSCT can be curative.
  - Kannengiesser et al.: two patients "successfully engrafted with a follow-up time of 3 years and 4 months" (PMID 21393332).
  - Kim et al.: a child was transfusion-free after HSCT, "remains healthy 5 years posttransplant," with Hb 12–14 g/dL (PMID 30214775).
  - Heeney et al. **[unverified]**: 9 HSCT recipients, all alive, 8 of 9 with full engraftment and 1 secondary graft failure (PMID 34298585).
- **Prognostic factors:** age at onset, transfusion burden, how well iron overload is controlled, and access to HSCT. These are inferred; no formal prognostic model exists.
- **Quality-of-life instruments:** no data.

## 12. Treatment

| Intervention | NCIT | Evidence |
|---|---|---|
| Chronic red cell transfusion | NCIT:C15409 (Packed Red Blood Cell Transfusion) | Standard of care (PMIDs 26821380, 34298585) |
| Iron chelation: deferasirox, deferoxamine, deferiprone | NCIT:C48384 (Deferasirox); NCIT:C416 (Deferoxamine). CHEBI:49005 (deferasirox); CHEBI:4356 (desferrioxamine B); CHEBI:68554 (deferiprone) | Required in all survivors of early childhood (PMID 34298585). Deferasirox used in the PMID 30214775 case |
| Allogeneic HSCT | NCIT:C46089 (Allogeneic Hematopoietic Stem Cell Transplantation) | The only cure. One reduced-toxicity regimen used busulfan, fludarabine and alemtuzumab with a matched-sibling marrow graft: engraftment day +17, 100% donor chimerism by day +30 (PMID 30214775). Also PMIDs 21393332, 21632840; preprint PPR798511 |
| Pyridoxine | NCIT:C62619 (Pyridoxine) | Not effective (0/20 responded, PMID 34298585). A transient response in two patients was reported in another study (PMID not retrieved). Not a long-term therapy |
| Glycine + folic acid | NCIT:C524 (Glycine); NCIT:C510 (Folic Acid) | Effective in zebrafish (PMID 26821380). No benefit in three patients (PMID 27038157) |
| Luspatercept | No NCIT ID retrieved | Two CSA patients, one with *ALAS2* and one with *SLC25A38* variants, were reported; the abstract snippet says they "became unresponsive" (PMID 38244303). Details not retrieved |
| Gene correction (experimental) | — | CRISPR/Cas9 correction in patient cells, "a transfection efficiency of 49.64% was achieved" (PMID 42870720); SLC25A38 editing in HEK293T cells (PMID 42634056). Preclinical only |

- **Pharmacogenomics:** none is specific to this disease.
- **Clinical trials:** I found no registered NCT trial; ClinicalTrials.gov was not queried directly.
- **Treatment strategy (synthesized from the sources above):** confirm the genotype → transfuse and chelate → monitor iron → consider early allogeneic HSCT when a suitable donor is available.

## 13. Prevention

- **Primary prevention:** genetic counseling (NCIT:C15240, Genetic Counseling) for consanguineous or founder-population families. Carrier, prenatal and preimplantation testing are possible once familial variants are known.
- **Secondary prevention:** early molecular diagnosis in infants with microcytic anemia who do not respond to pyridoxine.
- **Tertiary prevention:** chelation and monitoring of iron overload (MRI T2*, ferritin) to prevent cardiomyopathy and liver damage; infection prevention after HSCT.
- **Not applicable:** vaccines and public-health measures specific to this disease.

## 14. Other species and natural disease

- I found no naturally occurring animal disease; OMIA was not queried.
- Orthologs:
  - *S. cerevisiae* (NCBITaxon:4932): *HEM25*/YDL119c, which human SLC25A38 can replace (PMIDs 26821380, 27476175).
  - *Danio rerio* (NCBITaxon:7955): *slc25a38a* and *slc25a38b*. *slc25a38b* is expressed in the posterior blood island and in blood (PMID 26821380).
- The role of SLC25A38 in importing glycine for heme synthesis is conserved from yeast to vertebrates. Zoonotic potential: not applicable.

## 15. Model organisms

| Model | Type | Recapitulation | Source |
|---|---|---|---|
| Yeast *hem25*Δ | Knockout | Heme 50% lower; mitochondrial glycine about 70% lower; ALA about 10-fold lower; cytochrome b about 80% lower; rescued by glycine, ALA or human SLC25A38 | PMIDs 26821380, 27476175 |
| Zebrafish *slc25a38a*+*b* morphants | Morpholino knockdown | Anemia with 50% less hemoglobin; rescued by glycine + folate, not glycine or ALA alone | PMID 26821380; zebrafish knockdown anemia also in the original PMID 19412178 |
| Reconstituted liposomes / recombinant protein | In vitro | Glycine transport kinetics | PMID 27476175 |
| Patient cells, HEK293T | Cellular, CRISPR | Gene-correction feasibility | PMIDs 42870720, 42634056 |
| Mouse (NCBITaxon:10090) | — | I found no published *Slc25a38* knockout; MGI/IMPC were not queried | — |

**Limitations of the models.** Morpholinos are transient and can have off-target effects. Yeast has no erythroid lineage. No model captures iron overload or ring-sideroblast formation. The rescue seen in models did not carry over to patients (PMID 27038157).

---

### Key references (all retrieved this session)
- Guernsey DL et al. *Nat Genet* 2009;41:651–3. PMID 19412178. doi:10.1038/ng.359
- Kannengiesser C et al. *Haematologica* 2011;96:808–13. PMID 21393332. https://pmc.ncbi.nlm.nih.gov/articles/PMC3105641
- Cazzola M, Invernizzi R. *Haematologica* 2011;96:789–92. PMID 21632840. https://pmc.ncbi.nlm.nih.gov/articles/PMC3105636
- Fernández-Murray JP et al. *PLoS Genet* 2016;12:e1005783. PMID 26821380. https://pmc.ncbi.nlm.nih.gov/articles/PMC4731144
- Lunetti P et al. *J Biol Chem* 2016;291:19746–59. PMID 27476175. https://pmc.ncbi.nlm.nih.gov/articles/PMC5025666
- LeBlanc MA et al. *Pediatr Blood Cancer* 2016;63:1307–9. PMID 27038157
- Mehri M et al. *Blood Cells Mol Dis* 2018;71:39–44. PMID 29499877
- Kim MH et al. *Clin Case Rep* 2018;6:1841–4. PMID 30214775. https://pmc.ncbi.nlm.nih.gov/articles/PMC6132150
- Heeney MM et al. *Hum Mutat* 2021;42:1367–83. PMID 34298585. https://pmc.ncbi.nlm.nih.gov/articles/PMC8511274
- Nayak AR et al. *Int J Lab Hematol* 2024. PMID 38604808
- Luspatercept in CSA, *Curr Res Transl Med* 2024. PMID 38244303
- Comprehensive genomic analysis of iron-related anemias, *J Mol Diagn* 2024. PMID 38360212
- Iranian c.482_485del case, *Ann Hematol* 2026. PMID 41714435
- NLRP1 modifier case, *J Pers Med* 2026. PMID 42783502
- CRISPR correction, *J Gene Med* 2026. PMID 42870720
- CRISPR editing in HEK293T, *J Appl Genet* 2026. PMID 42634056
- Inherited microcytic anemias review, *HemaSphere* 2026. PMID 42751195
- UniProt Q96DW6: https://www.uniprot.org/uniprotkb/Q96DW6/entry
- Tunisian series: https://link.springer.com/article/10.1007/s00277-026-06899-0

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 25 |
| Resolved | 25 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 11 |
| Quoted claims found in source | 11 |
| Quoted claims **not** found in source | 0 |
| Quoted claims with nothing to check against | 2 |
| References weighed for topical relevance | 25 |
| On topic | 18 |
| Off topic | 0 |

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `PMID:21632840`: "very similar to that of thalassemia major"
  - Reference resolved but exposes no abstract or full text to search
- `PMID:21632840`: "derived from a local subpopulation isolate, consistent with a possible genetic founder effect"
  - Reference resolved but exposes no abstract or full text to search

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 58 |
| Resolved | 38 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 18 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 25 |
| Terms named correctly | 25 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:205950` (1 mention)
- `ORPHA:260305` (1 mention), reported as "Autosomal recessive sideroblastic anemia"

### Terms the ontology service could not be reached for

17 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `MONDO:0008785` (3 mentions)
- `HP:0001924` (2 mentions)
- `HP:0005522` (1 mention)
- `HP:0001789` (1 mention)
- `HP:0001638` (1 mention)
- `GO:1904983` (1 mention)
- `GO:0015187` (1 mention)
- `CL:0000547` (1 mention)
- `CL:0000765` (1 mention)
- `CHEBI:15430` (1 mention)
- `CHEBI:29034` (1 mention)
- `HP:0000007` (1 mention)
- `NCIT:C15409` (1 mention)
- `CHEBI:68554` (1 mention)
- `NCIT:C46089` (1 mention)
- `NCIT:C510` (1 mention)
- `NCIT:C15240` (1 mention)

### Terms whose obsolescence could not be checked

10 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `HP:0004864` (1 mention)
- `HP:0003593` (1 mention)
- `GO:0006783` (1 mention)
- `CL:0000232` (1 mention)
- `CL:0000182` (1 mention)
- `CHEBI:27470` (1 mention)
- `NCIT:C62619` (1 mention)
- `NCIT:C524` (1 mention)
- `NCBITaxon:4932` (1 mention)
- `NCBITaxon:10090` (1 mention)

38 of 58 terms resolved to a current term; the rest could not be looked up either way.