---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-03T14:54:26.149891'
end_time: '2026-12-03T14:58:48.874916'
duration_seconds: 262.73
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Progressive Myoclonic Epilepsy Type 9
  mondo_id: MONDO:0014685
  category: Mendelian
  causal_genes: LMNB2
  omim_id: OMIM:616540
  synonyms: epilepsy, progressive myoclonic, type 9; EPM9; LMNB2 progressive myoclonic
    epilepsy; PME type 9; progressive myoclonic epilepsy caused by mutation in LMNB2;
    progressive myoclonic epilepsy due to LMNB2 deficiency; progressive myoclonus
    epilepsy type 9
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
  web_search_requests: 5
  num_turns: 12
  total_cost_usd: 0.9130011900000002
  session_id: 1a80702a-977d-4a9e-ac58-5cb3c4bd80fc
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 30
  retrieval_calls: 28
  assistant_text_blocks: 2
citation_count: 6
reference_validation:
  total_references: 15
  verified: 15
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 2
  quotes_valid: 1
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:25954030
  relevance_assessed: 15
  on_topic: 14
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 3
  verified: 1
  not_found: 0
  obsolete: 0
  unverifiable: 2
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 0
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0014685
    reported_labels:
    - MONDO
    ontology_label: progressive myoclonic epilepsy type 9
  unresolvable_prefixes:
  - OMIM
  - ORPHA
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Progressive Myoclonic Epilepsy Type 9
- **MONDO ID:** MONDO:0014685 (if available)
- **Causal gene(s):** LMNB2
- **OMIM:** OMIM:616540
- **Synonyms:** epilepsy, progressive myoclonic, type 9; EPM9; LMNB2 progressive myoclonic epilepsy; PME type 9; progressive myoclonic epilepsy caused by mutation in LMNB2; progressive myoclonic epilepsy due to LMNB2 deficiency; progressive myoclonus epilepsy type 9
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Progressive Myoclonic Epilepsy Type 9** covering all of the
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

Still gathering sources; next I'm pulling abstracts for the microcephaly, perinatal-lethal, and mouse-model papers.

# Progressive Myoclonic Epilepsy Type 9 (EPM9; LMNB2-related PME): Research Report

**How I scoped this:** The report covers the disease with MONDO:0014685 and OMIM:616540, caused by biallelic (autosomal recessive) variants in **LMNB2**, the gene for lamin B2. Other LMNB2 conditions are mentioned only as context for the same gene: dominant primary microcephaly, a perinatal-lethal brain malformation, and acquired partial lipodystrophy. They are not counted as EPM9.

**Limits of this report:**
- **Pages I could not read:** OMIM returned an error (HTTP 403). Orphanet and the PubMed web pages showed bot-check pages. The full text of Soleimanipour 2021 needed a login.
- **Where the facts come from:** NCBI E-utilities abstracts, the PMC full texts of PMID 25954030 and PMID 34466237, and secondary rare-disease sites.
- **Ontology terms:** HPO, GO, CL, UBERON and NCIT terms are given by **label only**. I did not look up their numeric IDs in this session, so they need mapping before they go into the knowledge base.
- **Quotes:** Quotes from papers are short excerpts from what I retrieved.

---

## 1. Disease Information

**Overview.** EPM9 is a very rare autosomal recessive progressive myoclonus epilepsy (PME) with early ataxia, caused by homozygous missense variants in **LMNB2**.
- **Gene:** LMNB2 sits on chromosome 19p13.3 and encodes lamin B2, a B-type nuclear lamin (an intermediate filament).
- **First description:** A consanguineous Arab family. The abstract calls it Palestinian Arab; the Methods call it Israeli Arab.
- **Course:** As in other PMEs, seizures respond to antiseizure drugs at first and later become refractory (Damiano et al., *Hum Mol Genet* 2015, **PMID 25954030**, PMC6281347).
- **Quote (abstract):** the paper describes PME as "a rare, often fatal syndrome, initially responsive to antiepileptic drugs which over time becomes refractory."

**Identifiers**

| Resource | ID | Source |
|---|---|---|
| MONDO | MONDO:0014685 | [NIH GARD JSON](https://rarediseases.info.nih.gov/assets/singles/17801.json) |
| OMIM (phenotype) | 616540 | Template (OMIM page not readable here) |
| Orphanet | ORPHA:457265 ("Progressive myoclonic epilepsy type 9") | [GARD JSON](https://rarediseases.info.nih.gov/assets/singles/17801.json) |
| GARD | 17801 | Same as above |
| ICD-10 / ICD-11 / MeSH | Not retrieved. Likely falls under generic PME / epilepsy codes; needs verification | — |

**Synonyms:** EPM9; PME type 9; progressive myoclonus epilepsy type 9; LMNB2-related progressive myoclonic epilepsy; "progressive myoclonus epilepsy with early ataxia" (title of PMID 25954030).

**Type of evidence:** All knowledge comes from individual patient and family case reports. Only about 4 to 5 patients in 3 families have been published (Section 9). There are no registries and no electronic health record cohorts.

---

## 2. Etiology

**Cause:** Germline, biallelic (homozygous) missense variants in LMNB2. All reported variants cluster at residues His157 and Arg158 in coil 1B of the α-helical rod domain:
- PMID 25954030
- Farajzadeh Valilou et al., *Clin Case Rep* 2021, **PMID 34466237**
- Soleimanipour et al., *Acta Neurol Belg* 2022, **PMID 33783721**

**Genetic risk factors**
- **Parental consanguinity:** present in every reported family (Palestinian/Israeli Arab and Iranian).
- **Inbreeding coefficient:** one paper reported F = 9.375% for the parents (PMID 34466237).

**Environmental risk factors:** None have been described. Not applicable for this monogenic disease.

**Protective factors and modifier genes:** None reported.

**Gene–environment interactions:** None reported. CTD has no relevant data.

---

## 3. Phenotypes

Frequencies use n = 5 reported patients:
- the 2 sisters in PMID 25954030;
- 1 boy in PMID 34466237;
- 1–2 patients in PMID 33783721. The abstract says 1 proband; Table 1 of PMID 34466237 lists 2 Soleimanipour patients.

The numbers are therefore approximate.

| Phenotype (suggested HPO label) | Type | Onset | Course / severity | Frequency | Evidence |
|---|---|---|---|---|---|
| Myoclonus / action myoclonus ("Action myoclonus"; "Myoclonic seizure") | Sign | 18 months to ~7 years | Progressive, becomes drug-resistant; severe in the limbs and bulbar muscles | 5/5 | 25954030; 34466237; 33783721 |
| Generalized tonic-clonic seizures ("Bilateral tonic-clonic seizure") | Sign | 6.5–9 years | About monthly in adolescence (proband) | 2/2 sisters; not stated for the others | 25954030 |
| Progressive ataxia / gait disturbance ("Progressive gait ataxia") | Sign | 15 months to 9 years; often precedes or accompanies seizures ("early ataxia") | Progressive; wheelchair by 10 years (proband) | 3/3 with details | 25954030; 34466237 |
| Intention tremor; dysarthria (slurred speech) | Sign | Early childhood | Progressive | 1/1 (boy) | 34466237 |
| Cognition: normal (proband) vs developmental delay and low but stable intellect (sister) ("Global developmental delay"; "Intellectual disability, mild") | Neuro / behavioral | Childhood | Variable | Normal 1/2; impaired 1/2 | 25954030 |
| Scoliosis | Physical | Childhood | — | 2/2 sisters | 25954030 |
| Generalized muscle wasting/atrophy; reduced subcutaneous fat ("Generalized amyotrophy"; "Reduced subcutaneous adipose tissue") | Physical | Childhood | — | 2/2 sisters (fat loss in both; muscle wasting in proband) | 25954030 |
| Low weight (18 kg at 9 y) ("Decreased body weight") | Physical | — | — | 1 | 25954030 |
| Minor anomalies: short thumbs, curved digits, small tongue | Physical | Congenital | — | 1 (sister) | 25954030 |
| Brain malformations: corpus callosum agenesis, ventriculomegaly, interhemispheric cyst, simplified frontal gyration | Imaging | Congenital (MRI at 18 mo) | — | 1/2 sisters (proband's MRI at 9 y normal) | 25954030 |
| Cerebral and cerebellar atrophy | Imaging | — | Progressive | Iranian proband | 33783721 |
| EEG: generalized epileptiform discharges / high-voltage sharp waves ("Generalized epileptiform discharges") | Lab / EEG | — | — | 2 reports | 34466237; 33783721 |
| Status epilepticus leading to death | Sign / outcome | 20 years | — | 1 (proband) | 25954030 |

**Quality of life:** No EQ-5D, SF-36 or disease-specific QoL data exist. The functional impact is severe:
- the proband needed a wheelchair by age 10;
- the younger sister went to a special school;
- the boy had intractable myoclonus by age 5 (PMIDs 25954030, 34466237).

---

## 4. Genetic / Molecular Information

**Causal gene:** LMNB2 (lamin B2), chromosome 19p13.3, reference transcript NM_032737.
- Damiano et al. note that residue numbering moved up by 20 under the newer reference. His157 was previously numbered His137 (PMID 25954030).
- The HGNC ID, NCBI Gene ID and gene OMIM number were not retrieved in this session.

**Pathogenic variants in EPM9**

| Variant (NM_032737) | Protein change | Zygosity | Population data | Classification | Report |
|---|---|---|---|---|---|
| c.469C>T | p.His157Tyr | Homozygous | Absent in 104 Arab and 282 blood-bank controls, ExAC, EVS and 1000 Genomes | PolyPhen-2 0.823; SIFT 0 | PMID 25954030; also listed among the Soleimanipour patients in Table 1 of 34466237 |
| c.472C>T | p.Arg158Trp | Homozygous | — | In-silico damaging | PMID 33783721 |
| c.473G>T | p.Arg158Leu | Homozygous | gnomAD: 1 allele (AF 0.000004038) | "classified as pathogenic based on ACMG guidelines" (criteria not stated) | PMID 34466237 |

- **Variant class:** All are missense changes in conserved residues of coil 1B of the rod domain. His157 is conserved from frog to human (PMID 25954030).
- **ClinVar:** Classifications were not retrieved.
- **Origin:** Germline only. Not applicable to somatic or COSMIC data.

**Functional effect (in vitro):** Recombinant p.His157Tyr lamin B2 assembled lengthwise along the filament axis normally, but failed to form ordered paracrystalline arrays with the 24.5-nm repeat; instead it formed irregular networks.
- Quote from PMID 25954030: "a distinct defect in the assembly of highly ordered fibrous arrays."
- This points to a qualitative assembly defect (a hypomorphic or altered-function allele) rather than complete loss of protein. That reading is inferred from the assay; no patient tissue was studied.

**Allelic disorders (context, not EPM9)**
- **Heterozygous dominant rod-domain variants** in LMNB1/LMNB2 cause **primary microcephaly**. There were 13 individuals across both genes, and recurrent variants were de novo in 9 (Parry et al., *Genet Med* 2021, **PMID 33033404**).
  - Quote: "We identify dominant pathogenic variants in LMNB1 and LMNB2 as a genetic cause of primary microcephaly."
- **Homozygous LMNB2 loss-of-function** caused major brain malformation and perinatal death in 2 related newborns. Their fibroblasts had no lamin B2, more lamin B1, and changed α-tubulin and vimentin organisation (Desgrouas et al., *J Med Genet* 2025, **PMID 40011009**).
  - Interpretation: complete loss of function gives a more severe phenotype than the PME-causing missense alleles.
- **Heterozygous variants and acquired partial lipodystrophy:**
  - PMID 16826530 (p.R215Q, p.A407T and others; combined frequency 0.222 in patients vs 0.0018 in controls, P = 2.1×10⁻⁷).
  - PMID 22768673 (p.Y232H).
  - PMID 35011612: p.Arg234Trp with premature fibroblast senescence.
  - The loss of subcutaneous fat in the EPM9 sisters may overlap with this lipodystrophy phenotype. That link is speculative.

**Modifier genes, epigenetics, chromosomal abnormalities:** None reported for EPM9.

---

## 5. Environmental Information

No environmental, lifestyle or infectious factors are known. This section is not applicable.

---

## 6. Mechanism / Pathophysiology

**Causal chain**
1. Germline homozygous missense variants in LMNB2 (p.His157Tyr, p.Arg158Trp/Leu) in coil 1B of the rod domain **lead to** an abnormal lamin B2 protein. *(Shown genetically: PMIDs 25954030, 33783721, 34466237.)*
2. The altered rod domain **results in** faulty higher-order assembly of lamin B2: normal lengthwise assembly, but no ordered paracrystalline arrays. *(Shown in vitro with negative-stain electron microscopy, PMID 25954030. Predicted to disturb the coiled coil by stacking aromatic residues.)*
3. A faulty lamin B2 meshwork **is expected to lead to** a disorganised nuclear lamina in neurons. *(Inferred; not tested in patient neurons.)*
4. Lamina defects **impair** nuclear movement (nucleokinesis) and **lead to** abnormal neuronal migration during brain development. *(Inferred from mice: Lmnb2-null mice show "lissencephaly-like" defects in cortical and cerebellar layering, PMID 20145110. The authors of PMID 25954030 propose this mechanism.)*
   - **Branch 4a (structural):** Developmental cortical and callosal malformations, as in one sister (corpus callosum agenesis, simplified gyration), **lead to** a hyperexcitable cortex. *(Inferred.)*
   - **Branch 4b (cerebellar):** Abnormal cerebellar development or degeneration, with cerebellar atrophy in the Iranian proband (PMID 33783721), **leads to** early progressive ataxia. *(Inferred.)*
   - **Branch 4c (speculative):** Loss of lamin B2's proposed role in axonal mitochondria, which PMID 25954030 mentions, **may contribute to** neurodegeneration. *(Hypothesis only.)*
5. Network hyperexcitability and progressive neural dysfunction **result in** cortical myoclonus, generalized tonic-clonic seizures and generalized epileptiform EEG discharges. Over time the disease becomes refractory to treatment, with ataxia, dysarthria, wheelchair dependence, and possibly death from status epilepticus. *(Clinical observation.)*

**Supporting detail**
- **Cellular processes (suggested GO labels):** nuclear envelope organization; nuclear lamina / intermediate filament assembly ("intermediate filament organization"); neuron migration; cerebral cortex development; cerebellar cortex formation; nucleokinesis-related "nuclear migration".
  - Mouse data: lamin B2 deficiency gives elongated neuronal nuclei, and forebrain loss of both lamin B1 and B2 gives complete cortical atrophy (Coffinier et al., *Mol Biol Cell* 2011, **PMID 21976703**). Quote: "both lamin B1 and lamin B2 are essential for brain development."
  - Lamins B1 and B2 are not redundant: "We conclude that lamins B1 and B2 have unique roles in the developing brain" (Lee et al. 2014, **PMID 24672053**).
- **Senescence (allelic lipodystrophy variant):** p.Arg234Trp caused nuclear shape abnormalities and premature senescence in fibroblasts, and LMNB2 knockdown by siRNA reduced these defects (PMID 35011612). Whether this applies to EPM9 is unknown.
- **Cytoskeleton:** Fibroblasts with no lamin B2 showed changes in tubulin and vimentin (PMID 40011009).
- **Cell types (suggested CL labels):** neuron; cerebral cortex neuron / migrating neuron; Purkinje cell and cerebellar granule cell (inferred from the ataxia and atrophy); neural progenitor (radial glial cell); fibroblast (used for patient-cell studies).
- **Not reported:** metabolic, immune, proteomic, transcriptomic, single-cell, spatial or CRISPR-screen data for EPM9.

---

## 7. Anatomical Structures Affected

- **Organ and system level:** Brain (cerebral cortex, cerebellum, corpus callosum), within the nervous system. Musculoskeletal involvement is secondary (scoliosis, muscle wasting). Adipose tissue may be involved (reduced subcutaneous fat; PMID 25954030).
- **Suggested UBERON labels:** brain; cerebral cortex; cerebellum; corpus callosum; lateral ventricle; vertebral column; skeletal muscle tissue; subcutaneous adipose tissue.
- **Tissue and cell level:** Nervous tissue, specifically neurons and neuronal migration (inferred from mice).
- **Subcellular level (suggested GO cellular-component labels):** nuclear lamina; nuclear envelope; nuclear inner membrane; intermediate filament. Mitochondrion is a hypothesis only.
- **Lateralization:** Bilateral and generalized: generalized EEG discharges and diffuse atrophy (PMID 33783721). One sister had a left-sided interhemispheric cyst.

---

## 8. Temporal Development

- **Onset:** Childhood, ranging from 15 months (gait unsteadiness) and 18 months (myoclonus) in the boy (PMID 34466237) to about 6–7 years in the sisters (PMID 25954030).
  - Onset is insidious, after normal early development in most patients.
  - One sister had delays before the seizures started (first words at 20 months).
- **Progression:** Steady and progressive over several years:
  - myoclonus, then tonic-clonic seizures and gait decline, then wheelchair dependence and drug resistance by about 9–10 years (proband);
  - death from status epilepticus at 20 years.
- **Stages:** No formal staging exists.
- **Remission:** None reported. The boy improved briefly on Synacthen (ACTH) and then worsened (PMID 34466237).
- **Critical periods:** Not defined. The mouse data suggest that the underlying lesion is prenatal (neuronal migration).

---

## 9. Inheritance and Population

- **Inheritance:** Autosomal recessive.
  - Linkage to 19p13.3 had a maximum LOD score of 2.49 (PMID 25954030).
  - In the Iranian family, the parents were heterozygous and the variant co-segregated with disease (PMID 34466237).
- **Penetrance and expressivity:**
  - Penetrance appears complete in homozygotes, but the data are too few to be sure.
  - Expressivity varies within a family: cognition was normal in one sister and impaired in the other, and the MRI was normal in one and showed malformations in the other (PMID 25954030).
- **Anticipation and germline mosaicism:** Neither has been reported, and anticipation is not expected for missense variants.
- **Consanguinity:** Present in all reported families.
- **Founder effects:** Not established. p.His157Tyr has been reported in an Arab family and, according to Table 1 of PMID 34466237, in a Soleimanipour patient. That needs checking.
- **Prevalence:** Fewer than 1 in 1,000,000. Only about 3 families and about 4–5 patients are published.
  - Screening of 87 more PME cases and 47 cortical-malformation cases found no other LMNB2 variants (PMID 25954030).
- **Carrier frequency:** Not established. c.473G>T has gnomAD AF 0.000004038.
- **Geography and populations:** Middle East (Palestinian/Israeli Arab, Iranian).
- **Sex:** 3 female, 1 male reported.
- **Age distribution:** Children to young adults.

---

## 10. Diagnostics

**Clinical and laboratory work-up (from case reports)**
- **EEG:** generalized epileptiform discharges and high-voltage sharp waves (PMIDs 34466237, 33783721).
- **MRI:** may be normal early (PMIDs 25954030, 34466237), or show malformations or cerebral/cerebellar atrophy (PMIDs 25954030, 33783721).
- **Other tests:** Nerve conduction, EMG and metabolic work-up were normal in the boy (PMID 34466237).
- **Biomarkers:** None are specific.
- **Research use:** Lamin B2 immunostaining of fibroblasts has shown absent protein in the loss-of-function form (PMID 40011009). It has not been used diagnostically in EPM9.

**Genetic testing**
- **Exome sequencing** made the diagnosis in PMID 34466237.
- **Linkage plus candidate-gene sequencing** made it in PMID 25954030. The proband also had exome sequencing.
- **Panels:** LMNB2 is on the Genomics England PanelApp "Early onset or syndromic epilepsy" panel ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/402/gene/LMNB2/)).
- **Recommended approach:** a PME or epilepsy gene panel, or exome/genome sequencing.
- **Repeat testing for differentials:** The CSTB repeat expansion (EPM1, Unverricht–Lundborg) should be excluded, as was done in PMID 25954030. Exome and panel tests miss this expansion, so it needs dedicated repeat testing.
- **Not useful:** Chromosomal microarray, karyotype, FISH and mtDNA testing play no role in EPM9 itself, but mtDNA testing helps exclude MERRF.

**Differential diagnosis:** other PMEs:
- Unverricht–Lundborg disease (CSTB), which has preserved cognition like the EPM9 proband;
- Lafora disease;
- neuronal ceroid lipofuscinoses;
- MERRF;
- sialidosis;
- action myoclonus–renal failure syndrome;
- SMA-PME (ASAH1).

These came from general PME knowledge plus the ASAH1 report found in this session (PMID 37280710). A dedicated review comparing them was not retrieved.

**Screening:** No newborn or population screening exists. Carrier or cascade testing is possible in families with a known variant.

---

## 11. Outcome / Prognosis

- **Survival:** No survival statistics exist. One patient died at 20 of status epilepticus, and no autopsy was done (PMID 25954030).
- **Morbidity and disability:**
  - refractory myoclonus;
  - wheelchair dependence by about age 10;
  - dysarthria;
  - scoliosis;
  - low weight;
  - variable intellectual disability.
- **Quality of life:** No measures have been published.
- **Complications:** Status epilepticus, falls, scoliosis, cachexia or low weight.
- **Recovery:** None documented.
- **Prognostic factors and biomarkers:** None defined. Allelic data suggest that complete loss of function is more severe (perinatal lethal; PMID 40011009) than the missense PME alleles.

---

## 12. Treatment

- **No disease-specific therapy exists.** Treatment is symptomatic.
- **Antiseizure drugs:** Initially effective and later ineffective. The specific drugs were not named in the retrieved texts (PMID 25954030).
- **Reported in the boy (PMID 34466237):**
  - ACTH (Synacthen), with initial improvement;
  - IVIg;
  - pulse prednisolone;
  - ketogenic diet;
  - multiple antiseizure drugs, all followed by worsening.
- **Suggested NCIT labels:** Anticonvulsant / antiepileptic agent; Corticotropin; Immune globulin (IVIG); Prednisolone; Ketogenic diet; Physical therapy; Occupational therapy; Speech therapy; Genetic counseling.
- **Pharmacogenomics:** Nothing specific to this disease.
- **Advanced therapies:** None. No gene, cell or RNA therapy, and no trials. A ClinicalTrials.gov search was not run.
- **Supportive care:** Mobility aids, scoliosis management, nutrition, and rehabilitation. This is inferred from the phenotype; there are no published protocols.

---

## 13. Prevention

- **Primary prevention:** None besides reproductive genetic options.
- **Genetic counseling:** For carrier parents, the recurrence risk is 25% per pregnancy (standard autosomal recessive genetics). Carrier testing for relatives, prenatal diagnosis and preimplantation testing are possible once the familial variants are known. Counseling matters especially in consanguineous families.
- **Tertiary prevention:** Prevent and treat status epilepticus, falls and scoliosis.
- **Not applicable:** vaccination, environmental and public health measures.

---

## 14. Other Species / Natural Disease

- No naturally occurring LMNB2-related disease in animals was found. An OMIA search was not run.
- B-type lamins are conserved; His157 is conserved from frog to human (PMID 25954030).
- Ortholog Gene IDs were not retrieved.
- Zoonotic potential: not applicable.

---

## 15. Model Organisms

| Model | Type | Phenotype | Recapitulation and limits | PMID |
|---|---|---|---|---|
| *Lmnb2* knockout mouse | Constitutive knockout | Abnormal cortical layering and cerebellar development from defective neuronal migration. Quote: "an essential function for lamin B2 in neuronal migration and brain development" | Models the developmental-migration branch. A null allele (closer to PMID 40011009) does not reproduce the missense PME or seizures | 20145110 |
| Forebrain conditional *Lmnb1*/*Lmnb2* knockouts | Conditional knockout | *Lmnb2* loss gives elongated neuronal nuclei; double knockout gives complete cortical atrophy | Neurodevelopmental; no epilepsy phenotype reported | 21976703 |
| Reciprocal knock-in (*Lmnb2*^B1/B1^) | Knock-in | Neuronal layering defects; one lamin cannot replace the other | Shows non-redundancy | 24672053 |
| Recombinant p.His157Tyr lamin B2 | In vitro | Defective paracrystal assembly | Molecular defect only | 25954030 |
| Patient fibroblasts (LMNB2 LoF; p.Arg234Trp) | Primary cells | Absent lamin B2 or senescence | Not EPM9 alleles | 40011009; 35011612 |

**Gaps:** There is no knock-in mouse, zebrafish or iPSC-neuron model carrying an EPM9 missense allele. Such models are needed to test the neuronal-migration and epileptogenesis hypotheses.

---

### Key references
- PMID 25954030: Damiano JA et al. *Hum Mol Genet* 2015;24:4483-90 (gene discovery). https://pmc.ncbi.nlm.nih.gov/articles/PMC6281347
- PMID 34466237: Farajzadeh Valilou S et al. *Clin Case Rep* 2021 (c.473G>T). https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8381754/
- PMID 33783721: Soleimanipour F et al. *Acta Neurol Belg* 2022;122:659-67 (c.472C>T). https://link.springer.com/article/10.1007/s13760-021-01650-0
- PMID 33033404: Parry DA et al. *Genet Med* 2021;23:408-14 (dominant microcephaly).
- PMID 40011009: Desgrouas C et al. *J Med Genet* 2025;62:345-9 (homozygous loss of function, perinatal lethal).
- PMID 16826530: Hegele RA et al. *Am J Hum Genet* 2006 (acquired partial lipodystrophy).
- PMID 22768673: Gao J et al. *J Pediatr Endocrinol Metab* 2012 (acquired partial lipodystrophy, p.Y232H).
- PMID 35011612: Varlet AA et al. *Cells* 2021 (p.Arg234Trp, senescence).
- PMID 20145110: Coffinier C et al. *PNAS* 2010 (*Lmnb2* knockout mouse).
- PMID 21976703: Coffinier C et al. *Mol Biol Cell* 2011 (forebrain conditional knockouts).
- PMID 24672053: Lee JM et al. *Mol Biol Cell* 2014 (reciprocal knock-in mice).
- PMID 37280710: SMA-PME (ASAH1) report, *Ital J Pediatr* 2023 (differential diagnosis).
- Identifiers: [NIH GARD](https://rarediseases.info.nih.gov/assets/singles/17801.json); [NORD/MONDO](https://rarediseases.org/mondo-disease/progressive-myoclonic-epilepsy-type-9/); [PanelApp LMNB2](https://panelapp.genomicsengland.co.uk/panels/402/gene/LMNB2/)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 15 |
| Resolved | 15 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 2 |
| Quoted claims found in source | 1 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 15 |
| On topic | 14 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:25954030` *(abstract only)*: "progressive myoclonus epilepsy with early ataxia"
  - closest text in source: "We studied a consanguineous Palestinian Arab family segregating an autosomal recessive progressive myoclonus epilepsy (PME) with early ataxia"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 3 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 2 |
| Terms whose name was checked | 1 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0014685` (2 mentions) - the report calls it "MONDO"; MONDO calls it **progressive myoclonic epilepsy type 9**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `ORPHA`.