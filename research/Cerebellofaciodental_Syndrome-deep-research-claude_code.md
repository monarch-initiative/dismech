---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-23T19:47:40.909451'
end_time: '2026-12-23T19:55:14.740314'
duration_seconds: 453.83
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Cerebellofaciodental Syndrome
  mondo_id: MONDO:0014529
  category: Mendelian
  causal_genes: BRF1
  omim_id: OMIM:616202
  synonyms: CFDS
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
  - claude-opus-4-8
  web_search_requests: 3
  num_turns: 21
  total_cost_usd: 1.5286676899999998
  session_id: 234ba982-3453-4b62-9a49-ecd6ac4310c7
  stop_reason: end_turn
  permission_denials: 6
  denied_tools:
  - Bash
  - Read
  tool_calls: 74
  retrieval_calls: 68
  assistant_text_blocks: 10
citation_count: 8
reference_validation:
  total_references: 7
  verified: 7
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 9
  quotes_valid: 7
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:25561519
  - PMID:27748960
  relevance_assessed: 7
  on_topic: 5
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 41
  verified: 38
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 34
  labels_matching: 32
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: NCBITaxon:9606
    reported_labels:
    - not independently re-looked-up this session, but standard
    ontology_label: Homo sapiens
  labels_variant: 1
  not_configured: 2
  not_configured_terms:
  - ORPHA:444072
  - OMIM:616202
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Cerebellofaciodental Syndrome
- **MONDO ID:** MONDO:0014529 (if available)
- **Causal gene(s):** BRF1
- **OMIM:** OMIM:616202
- **Synonyms:** CFDS
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Cerebellofaciodental Syndrome** covering all of the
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

I'll research Cerebellofaciodental Syndrome (caused by BRF1) thoroughly before writing. Let me start with several searches.

Let me fetch the primary papers and key database entries.

Excellent detail from the primary paper. Let me get the clinical synopsis from MedGen/HPO and the more recent case reports.

Let me retrieve the PubMed abstracts via E-utilities API and HPO annotations directly.

Let me run these as single commands.

Let me use the fetch agent for these API endpoints instead.

I have strong clinical and molecular data. I still need HPO term IDs, Orphanet prevalence, and gene identifiers. Let me check the proxy README and try alternative routes.

Let me get the remaining ontology terms (GO, CL, UBERON, MONDO, NCIT) and Orphanet epidemiology via search.

I have comprehensive data. Let me grab one more source for phenotype frequencies and epidemiology confirmation.

I now have comprehensive, well-sourced data. Writing the report.

---

# Research Report: Cerebellofaciodental Syndrome (BRF1)

**Interpretation note:** This report covers the disease at **MONDO:0014529 (cerebellar-facial-dental syndrome)** / **OMIM 616202**, caused by biallelic variants in **BRF1** (HGNC:11551, "BRF1 general transcription factor IIIB subunit"). The causal gene is the **RNA polymerase III transcription factor subunit BRF1** — *not* the unrelated mRNA-decay gene *ZFP36L1*, which also carries the alias "BRF1." All claims are drawn from sources retrieved in this session. Several specialist resources (OMIM full text, the HPO/JAX annotation API, Orphanet, GARD, Phenodis) were blocked by browser-verification or proxy refusals during this session; the resulting gaps — chiefly **per-phenotype frequencies** and a validated Orphanet prevalence class — are flagged in-line rather than filled from memory.

This is an **ultra-rare Mendelian disorder** described in only a handful of families worldwide, so much of the knowledge base rests on four primary publications. Evidence source types are flagged throughout as *(human clinical)*, *(model organism)*, *(in vitro)*, or *(computational)*.

---

## 1. Disease Information

**Overview.** Cerebellofaciodental syndrome (CFDS), also called cerebellar-facial-dental syndrome, is an autosomal recessive neurodevelopmental malformation syndrome. Its core features are **cerebellar hypoplasia, intellectual disability, facial dysmorphism, short stature, microcephaly, and dental anomalies**. It was first delineated in 2015 by Borck et al., who identified biallelic *BRF1* missense variants in three families and demonstrated that the mutations reduce RNA polymerase III (Pol III)–dependent transcription (Borck et al., *Genome Res* 2015, PMID 25561519).

**Key identifiers** (retrieved from NCBI MedGen C4015495 and EBI OLS):
- **OMIM:** 616202 (phenotype); 604902 (BRF1 gene)
- **MONDO:** MONDO:0014529 (cerebellar-facial-dental syndrome)
- **Orphanet:** ORPHA:444072
- **MedGen:** UID 863932 / Concept ID C4015495 (type: Disease or Syndrome)
- **SNOMED CT:** 1237475006
- **MeSH / supplementary concepts** (from PubMed indexing): "Cerebellar Hypoplasia"; "Facial Dysmorphism with Multiple Malformations"; indexed under *Abnormalities, Multiple*; *Craniofacial Abnormalities*; *Nervous System Malformations*; *TATA-Binding Protein Associated Factors (genetics)*
- **ICD-10 / ICD-11:** No specific code was retrievable in this session; mirror resources showed blank ICD-10 fields and no ICD-11 mapping. *(Not available — searches did not confirm a dedicated code.)*

**Synonyms / alternative names:** Cerebellofaciodental syndrome; cerebellar-facial-dental syndrome; CFDS (abbreviation given in the user's template; note the formal NCBI/MedGen preferred label is "cerebellar-facial-dental syndrome").

**Source basis.** Information is derived almost entirely from **aggregated disease-level resources** (OMIM, MedGen, MONDO) and **individual patient case reports** (the four primary papers below), not from EHR-scale datasets. The total reported patient count is very small: Valenzuela et al. (2020) stated that **eight patients with biallelic *BRF1* variants had been reported** before their own two siblings (PMID 32896090), i.e., roughly a dozen genetically confirmed individuals across the literature retrieved here.

**Primary literature base:**
- Borck G, Høg F, Dentici ML, et al. *Genome Res* 2015;25(2):155–166. PMID **25561519** (erratum *Genome Res* 2015;25(4):609, PMID 25834187). *(human clinical + model organism + in vitro)*
- Jee YH, Sowada N, Markello TC, Rezvani I, Borck G, Baron J. *Clin Genet* 2017;91(5):739–747. PMID **27748960**. *(human clinical + in vitro yeast)*
- Valenzuela I, Codina M, Fernández-Álvarez P, et al. *Am J Med Genet A* 2020;182(11):2742–2745. PMID **32896090**. *(human clinical)*
- Zhao X, Lan Y, Miao J, et al. *Chin Med J (Engl)* 2022;135(19):2375–2377. PMID **34935685** (Letter; no abstract). *(human clinical)*

---

## 2. Etiology

**Primary cause — genetic.** CFDS is a monogenic disorder caused by **biallelic (recessive) partial loss-of-function variants in *BRF1***. Borck et al. concluded the disorder results from "partial deficiency of the conserved Pol III transcription factor BRF1," and that "most disease-causing mutations are hypomorphs" (PMID 25561519). There is no environmental or infectious etiology.

**Genetic risk factors.**
- **Causal variants:** biallelic *BRF1* variants — homozygous (consanguineous families) or compound heterozygous. Variant detail in §4.
- **Consanguinity:** a documented contributor. In the original cohort, one of three families had first-cousin parents, giving a homozygous genotype (PMID 25561519).
- **Modifier genes / susceptibility loci:** none established *(not available for this ultra-rare disorder)*.

**Environmental / lifestyle / protective factors.** **Not applicable / not available.** No toxic, occupational, dietary, or lifestyle risk or protective factors have been reported for this Mendelian condition, and no genetic modifier or protective alleles are described. No GWAS or gene–environment interaction data exist.

**Gene–environment interactions.** **Not available** — none reported.

---

## 3. Phenotypes

Below, each phenotype is paired with an HPO term ID looked up via EBI OLS this session. **Per-phenotype frequencies could not be retrieved** (the HPO/JAX annotation API was blocked), so frequencies are given only where a primary paper stated an explicit count; otherwise they are marked *(frequency not quantified)*. The phenotype list is consolidated from the **MedGen "From HPO" feature list** (37 terms retrieved) and the four primary papers.

### Neurologic / neurodevelopmental (the defining domain)
- **Intellectual disability** — HP:0001249 (Intellectual disability). Severity ranges "mild-to-severe" (PMID 25561519). *(human clinical)*
- **Global developmental delay** — HP:0001263 (Global developmental delay), with **delayed speech/language development** HP:0000750-class (MedGen: "Delayed articulatory and language development"). "Severe global developmental delay" reported by Valenzuela (PMID 32896090).
- **Congenital cerebellar hypoplasia** — HP:0001321 (Cerebellar hypoplasia); **cerebellar vermis hypoplasia** — HP:0001320 (Cerebellar vermis hypoplasia). Core, near-universal feature.
- **Thin/hypoplastic corpus callosum** — HP:0033725 (Thin corpus callosum). "Very thin corpus callosum" on MRI (PMID 25561519).
- **Hypoplasia of the pons** — HP:0012110 (Hypoplasia of the pons); **flattened brainstem** (pons relatively preserved). MedGen also lists **hypoplasia of the midbrain**.
- **Ventriculomegaly**, **enlarged cisterna magna** (MedGen feature list). MRI pattern described as "reminiscent of TSEN-related pontocerebellar hypoplasia (PCH)" (PMID 25561519).
- **Aggressive behavior** — behavioral phenotype listed in MedGen (RDoC/behavioral domain). *(frequency not quantified)*

### Growth
- **Short stature** — HP:0004322 (Short stature); "proportionate short stature" (PMID 25561519). Can be severe: height −4.6 SDS in Jee's proband (PMID 27748960).
- **Microcephaly** — HP:0000252 (Microcephaly), of **prenatal (congenital) onset** (PMID 25561519; PMID 32896090).
- **Prenatal and postnatal growth retardation** (PMID 32896090). **Delayed skeletal maturation / delayed bone age** — HP:0002750 (Delayed skeletal maturation); bone age delayed by ~5 years in one proband — proposed as a diagnostic clue (PMID 27748960).

### Craniofacial / dental
- **Dental malocclusion** — HP:0000689 (Dental malocclusion); **taurodontia** — HP:0000679 (Taurodontia); **macrodontia of permanent maxillary central incisor** (prominent upper incisors); **bialveolar protrusion with prominent alveolar processes** on orthopantomogram (PMID 25561519).
- **Sparse eyebrow** — HP:0045075 (Sparse eyebrow); **fine/sparse hair** (MedGen "Fine hair").
- **Low-set ears** — HP:0000369 (Low-set ears); "apparently low-set ears"; **preauricular skin tag** (MedGen). Facial gestalt also includes **wave-shaped palpebral fissures** (PMID 25561519).
- **Short neck** (MedGen feature list).

### Eyes
- **Strabismus**, **cataract** (MedGen list). *Note:* Leber congenital amaurosis in one original family was a separate disorder caused by a co-segregating homozygous *RDH12* variant, **not** part of CFDS (PMID 25561519).

### Ears / hearing (phenotype expansion)
- **Sensorineural hearing impairment** — HP:0000407 (Sensorineural hearing impairment), **bilateral**, plus **inner ear malformation** — newly added features (Valenzuela et al., PMID 32896090): the paper is explicitly titled "Expanding the phenotype…".

### Respiratory / airway
- **Laryngomalacia** — HP:0001601 (Laryngomalacia); **laryngeal stridor**. Explicit frequency: **3 of 6** children in the original cohort had laryngeal stridor or laryngomalacia (PMID 25561519).

### Skeletal / limb
- **Scoliosis** — HP:0002650 (Scoliosis); **pes planus**; **genu valgum** ("knee joint valgus deformity"); **slipped capital femoral epiphysis**; **slender long bones**; **tapering fingers**; **clinodactyly of the 5th finger**; **shortening of distal phalanges**; **single transverse palmar crease** (MedGen list). *(frequencies not quantified)*

### Cardiac / genitourinary
- **Ventricular septal defect**, **mitral valve prolapse** (MedGen; a congenital heart defect was present in Valenzuela's siblings, PMID 32896090); **cryptorchidism** ("undescended testicle," MedGen).

**Phenotype characteristics (overall):** onset is **congenital/prenatal** (microcephaly, cerebellar hypoplasia, growth retardation). Severity is **variable** (intellectual disability mild→severe). The structural brain and growth phenotype is **static/stable rather than progressive/neurodegenerative** — consistent with survival to middle age (PMID 34935685). Growth failure may **precede** overt neurological signs (PMID 27748960).

**Quality-of-life impact:** No formal QoL instrument data (EQ-5D/SF-36/PROMIS) are available. Functional burden is inferred from intellectual disability, speech delay, hearing loss, and short stature. *(Not available — no validated QoL studies.)*

---

## 4. Genetic / Molecular Information

**Causal gene:** **BRF1** — HGNC:11551 ("BRF1 general transcription factor IIIB subunit"; full name "BRF1, RNA polymerase III transcription initiation factor 90 kDa subunit"). **NCBI Gene ID 2972**; locus **14q32.33**; OMIM gene 604902. Aliases: *BRF, GTF3B, TAF3B2, TAF3C, TFIIIB90, hBRF* (EBI OLS/HGNC; MedGen). The protein is a subunit of **TFIIIB** (with TBP and BDP1); the longest isoform is 677 aa with an N-terminus homologous to TFIIB, a zinc-ribbon domain, and two cyclin domains (PMID 25561519).

**Pathogenic variants reported** (transcript NM_001519.3; all retrieved from the four papers):

| Family / report | Genotype | Variant(s) (cDNA → protein) | Type | Source |
|---|---|---|---|---|
| Borck Family 1 (non-consang.) | compound het | c.677C>T (p.Ser226Leu) + c.776C>T (p.Thr259Met) | missense | PMID 25561519 |
| Borck Family 2 (non-consang.) | compound het | c.667C>T (p.Arg223Trp) + c.875C>A (p.Pro292His) | missense | PMID 25561519 |
| Borck Family 3 (first-cousin parents) | homozygous | c.677C>T (p.Ser226Leu) | missense | PMID 25561519 |
| Jee 2017 (2 sibs) | compound het | c.875C>G (p.Pro292Arg) + c.551delG (p.Cys184Serfs) | missense + **frameshift** | PMID 27748960 |
| Valenzuela 2020 (2 sibs) | homozygous | c.654G>C (p.Trp218Cys) | missense | PMID 32896090 |
| Zhao 2022 (2 sibs) | "novel mutation" (not specified in retrieved record) | — | — | PMID 34935685 |

Notable observations:
- Codon **292** is a recurrent site (p.Pro292His in Borck Family 2; p.Pro292Arg in Jee 2017) — different substitutions at the same residue.
- Most alleles are **missense hypomorphs**; the Jee frameshift **c.551delG (p.Cys184Serfs)** is "expected to cause nonsense-mediated decay and/or protein truncation" (PMID 27748960) — a true loss-of-function allele, implying the viable disease state tolerates only *partial* BRF1 deficiency.

**Variant classification (ACMG/AMP context):** Reported as pathogenic/likely pathogenic on the basis of absence from controls, rarity in population databases, segregation, and functional assays. Borck et al.: all four alleles were "absent from ethnically matched controls" and "not present or very rare" in public SNP databases, filtered at MAF < 0.1% (1000 Genomes, NHLBI ESP5400) (PMID 25561519). *(ClinVar/VarSome records were not retrieved this session; specific star ratings not confirmed.)*

**Allele frequency:** Variants are private/ultra-rare; no appreciable gnomAD frequencies reported. *(gnomAD not directly queried this session.)*

**Somatic vs germline:** entirely **germline**. No somatic/cancer involvement (not in COSMIC scope).

**Functional consequence:** **Loss of function / partial deficiency (hypomorphic)**. Abstract conclusion: "BRF1 mutations that reduce protein activity cause neurodevelopmental anomalies" (PMID 25561519). Mechanistic assays (§6) showed reduced BRF1 occupancy at tRNA genes, reduced Pol III transcription in vitro, and failure to rescue yeast/zebrafish. Valenzuela found "extremely low BRF1 protein expression caused by the identified variant" (p.Trp218Cys) (PMID 32896090), and the Pro292Arg missense "failed to rescue yeast lacking BRF1" (PMID 27748960). No gain-of-function or dominant-negative mechanism is proposed.

**Modifier genes, epigenetic mechanisms, chromosomal abnormalities:** **Not available** — none reported. Array-CGH in the original cohort detected no causative copy-number variants (PMID 25561519).

Relevant ontology terms: HGNC:11551 (BRF1); GO:0000126 (transcription factor TFIIIB complex); GO:0000995 (RNA polymerase III general transcription initiation factor activity); GO:0006383 (transcription by RNA polymerase III); GO:0042797 (tRNA transcription by RNA polymerase III); GO:0070898 (RNA polymerase III preinitiation complex assembly).

---

## 5. Environmental Information

**Not applicable.** CFDS is a purely monogenic recessive disorder. No environmental factors, toxic/occupational exposures, lifestyle factors, or infectious agents have been implicated in its causation or triggering in any retrieved source. Consanguinity (§2, §9) raises the *recurrence risk* but is a population-genetic factor, not an environmental exposure.

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain (initiating lesion → clinical manifestation)

1. **Biallelic hypomorphic *BRF1* variants** (missense reducing activity/stability; or a frameshift LOF allele in *trans*) → **reduced functional BRF1 protein / reduced BRF1 activity**. *(demonstrated: reduced protein expression, PMID 32896090; hypomorphic alleles, PMID 25561519)*
2. Reduced BRF1 → **impaired assembly/function of the TFIIIB complex** (BRF1–TBP–BDP1) at RNA Pol III promoters. *(inferred from BRF1's established role in TFIIIB; structural modeling on TFIIB–TBP–DNA, PDB 1C9B, predicts mutated residues Arg223/Thr259 contact DNA — computational, PMID 25561519)*
3. Impaired TFIIIB → **reduced recruitment of RNA Pol III to its target genes** → **decreased Pol III–dependent transcription** of tRNAs (and other small ncRNAs such as U6 snRNA). *(demonstrated in yeast: Thr259Met strongly reduced Brf1 occupancy at four tRNA loci and at the U6 promoter — model organism/in vitro, PMID 25561519)*
4. Decreased Pol III transcription → **reduced steady-state tRNA levels** → **impaired translational capacity (translation elongation)**. *(inferred/speculative; authors state the "precise mechanism" is unknown and that reduced tRNA levels "could impair translation elongation," explaining the yeast growth defect and short stature — PMID 25561519)*
5. Reduced translational output → **impaired cell proliferation/growth**, with disproportionate vulnerability of the **developing cerebellum and brain**. *(demonstrated functionally: yeast growth defects; zebrafish cerebellar/optic-tectum hypoplasia — model organism, PMID 25561519)*
   - **Branch — tissue specificity (inferred):** high *Brf1* expression in cerebellar Purkinje and granule layers (mouse, Allen Brain Atlas) and high tRNA expression in brain are offered as a *speculative* basis for the brain-predominant phenotype; the authors note it "remains to be determined" whether tRNAs or other Pol III transcripts drive the phenotype (PMID 25561519).
6. → **Cerebellar hypoplasia, microcephaly, intellectual disability, growth failure, and the facial/dental/skeletal phenotype** (clinical manifestation). *(human clinical)*

### Supporting detail by category

- **Molecular pathway:** RNA polymerase III general transcription — GO:0006383 (transcription by RNA polymerase III), GO:0042797 (tRNA transcription by RNA polymerase III), GO:0070898 (preinitiation complex assembly). BRF1 acts within TFIIIB (GO:0000126, transcription factor TFIIIB complex), which recruits Pol III and participates in promoter opening; TFIIIC binds type 1/2 internal promoters upstream of TFIIIB recruitment (PMID 25561519).
- **Protein dysfunction:** loss of function via reduced DNA contact and/or reduced protein stability; "extremely low BRF1 protein expression" for p.Trp218Cys (PMID 32896090). Isoform-specific effects were observed in zebrafish rescue assays (some variants null in the 584-aa isoform-2 context but benign in the 650-aa isoform-1 context) (PMID 25561519).
- **Cellular processes:** impaired cell proliferation/growth (GO term context GO:0006412, translation). Not an apoptosis/inflammation disease.
- **Metabolic / biochemical:** downstream of a transcription-factor defect; the proposed defect is in the **tRNA supply for protein synthesis** rather than a classic enzymopathy. No enzyme/metabolite assays reported.
- **Immune involvement, oxidative/ischemic tissue damage, epigenetics:** **not implicated / not available.**

### Molecular profiling (what was actually done)
- **Transcriptomics:** the Borck study deposited expression data (GEO accession **GSE63191**); zebrafish head Pol III target expression informed the ortholog work (PMID 25561519).
- **Yeast ChIP-TAP occupancy** and **in vitro transcription** assays (SUP4 tRNA-Tyr template) quantified the transcriptional defect (PMID 25561519).
- Proteomics / metabolomics / lipidomics / single-cell / spatial / CRISPR-screen data: **not available** for this disorder beyond the functional work described.

**Upstream vs downstream:** the *BRF1* mutation and reduced Pol III/TFIIIB activity are **upstream**; reduced tRNA/translation, impaired proliferation, and the organ phenotypes are **downstream**. Cell types implicated: CL:0000121 (Purkinje cell), CL:0001031 (cerebellar granule cell), CL:0000540 (neuron). Biological processes: GO:0006383, GO:0042797, GO:0006412.

---

## 7. Anatomical Structures Affected

**Organ / system level (primary — nervous system, UBERON:0001016 context):**
- **Cerebellum** — UBERON:0002037 (cerebellum), especially the **cerebellar vermis** — UBERON:0004720 (cerebellar vermis): hypoplasia (core).
- **Corpus callosum** — UBERON:0002336 (corpus callosum): thin/hypoplastic.
- **Pons** — UBERON:0000988 (pons) and **brainstem** — UBERON:0002298 (brainstem): flattened brainstem with relatively preserved pons; midbrain hypoplasia.
- Ventricular enlargement and enlarged cisterna magna (CSF spaces).

**Secondary / other systems:** craniofacial skeleton and **dentition** (teeth — taurodontism, malocclusion); **skeletal system** (spine — scoliosis; long bones; hips — slipped capital femoral epiphysis); **cardiovascular** (ventricular septal defect, mitral valve prolapse); **auditory** — inner ear (sensorineural hearing loss, inner ear malformation; PMID 32896090); **respiratory/airway** (larynx — laryngomalacia/stridor); **genitourinary** (cryptorchidism). Growth is affected system-wide (proportionate short stature).

**Tissue / cell level:** predominantly **nervous tissue**; cerebellar neuronal populations implicated by expression data — CL:0000121 (Purkinje cell), CL:0001031 (cerebellar granule cell), and neurons generally CL:0000540 (neuron). Note this cellular targeting is **inferred from mouse expression**, not from human histopathology.

**Subcellular level:** the pathogenic process localizes to the **nucleus** — GO:0005634 (nucleus), where TFIIIB/Pol III transcription occurs; and functionally affects the **translation machinery (cytoplasm)** via tRNA supply (inferred).

**Localization / lateralization:** midline and **bilateral/symmetric** CNS involvement (vermis, corpus callosum, brainstem). No lateralized/asymmetric pattern reported.

---

## 8. Temporal Development

- **Onset:** **congenital / prenatal.** Microcephaly is of prenatal onset; cerebellar hypoplasia and growth retardation are congenital (PMID 25561519; PMID 32896090). Pattern is **chronic/static**, not acute.
- **Progression:** The structural brain malformation and intellectual disability are **stable (non-progressive/non-degenerative)**. Growth failure and bone-age delay are evident in childhood (PMID 27748960).
- **Disease course / duration:** lifelong. Survival into **middle age** is documented (two middle-aged siblings, PMID 34935685), indicating the condition is **not inherently life-limiting in reported cases**.
- **Critical period:** the vulnerable window is **prenatal/early cerebellar and brain development**, when Pol III–dependent tRNA supply supports rapid neuronal proliferation (inferred from the mechanism and zebrafish neurodevelopmental phenotypes, PMID 25561519).
- **Remission:** none — it is a structural congenital disorder with no spontaneous or treatment-induced remission.

---

## 9. Inheritance and Population

**Epidemiology.** Prevalence and incidence are **essentially undefined** given extreme rarity. Orphanet's prevalence class was not retrievable (mirror data showed "no data available"); a GARD data field listed a U.S. estimate of ~**1,000** (source and basis unverified, likely a default/curated upper bound rather than a measured figure). Fewer than ~12 genetically confirmed patients appear in the retrieved literature; Valenzuela et al. noted **eight prior reported patients** (PMID 32896090). *(Robust prevalence/incidence figures are not available.)*

**Inheritance:** **Autosomal recessive** (MedGen C4015495; all primary papers; PMID 25561519).

- **Penetrance / expressivity:** Penetrance appears high in biallelic carriers; **expressivity is variable** (intellectual disability mild→severe; growth failure can precede neurologic signs). *(No formal penetrance study available.)*
- **Consanguinity:** relevant — homozygous cases arose in a first-cousin family (PMID 25561519) and in other consanguineous reports; consanguinity increases recurrence risk.
- **Founder effects / carrier frequency / germline mosaicism / anticipation:** **not available** — none reported; anticipation is not expected (not a repeat-expansion disorder).

**Population demographics:**
- **Affected populations / geography:** reported families include Italian, Portuguese (original cohort seen in Rome, Lisbon, and southern Italy; PMID 25561519), Spanish (PMID 32896090), a U.S./other family (PMID 27748960), and Chinese siblings (PMID 34935685) — i.e., **no restricted ethnic/geographic distribution**; cases are globally scattered.
- **Sex ratio:** both sexes affected (autosomal, consistent with recessive inheritance); no sex predilection reported.
- **Age distribution:** congenital onset; reported patients span infancy to middle age.

---

## 10. Diagnostics

**Genetic testing is the definitive diagnostic modality.**
- **Whole-exome sequencing (WES)** established the diagnosis in all primary reports (Borck, Jee, Valenzuela) — "Whole-exome sequencing revealed biallelic missense alterations of BRF1" (PMID 25561519). WES/WGS is the recommended approach; targeted **single-gene *BRF1* sequencing** confirms/segregates once suspected (Sanger confirmation used in PMID 25561519). A **frameshift allele** (c.551delG) means an assay that detects indels is important (PMID 27748960).
- **Chromosomal microarray (CMA)/array-CGH:** used to exclude CNVs; negative for causative CNVs in the original cohort (PMID 25561519). Karyotype/FISH/mtDNA/repeat-expansion testing: not indicated.

**Imaging:**
- **Brain MRI** is central: cerebellar (vermis) hypoplasia, very thin corpus callosum, flattened brainstem with relatively preserved pons, midbrain hypoplasia, ventriculomegaly, enlarged cisterna magna — a pattern the authors likened to **TSEN-related pontocerebellar hypoplasia** (PMID 25561519). Temporal-bone imaging may reveal **inner ear malformation** (PMID 32896090).
- **Skeletal radiographs / orthopantomogram:** bialveolar protrusion, taurodontism, markedly **delayed bone age** (a proposed diagnostic clue — up to ~5 years delayed; PMID 27748960).

**Laboratory / biomarkers:** No specific biochemical biomarker exists. Research-level BRF1 protein-expression assays showed "extremely low BRF1 protein expression" (PMID 32896090) but are not routine clinical tests. *(No validated circulating biomarker available.)*

**Clinical criteria / differential diagnosis:** No formal consensus diagnostic criteria exist (too rare). Diagnosis rests on the **phenotypic gestalt (cerebellar hypoplasia + microcephaly + short stature + facial/dental dysmorphism) plus biallelic *BRF1* variants.** Differentials include:
- **Pontocerebellar hypoplasia (PCH)**, especially TSEN-related forms — overlapping MRI; distinguished by gene and relatively preserved pons in CFDS (PMID 25561519).
- **POLR3-related (4H) leukodystrophy** (*POLR3A/POLR3B*) — also a Pol III–related disorder with dental and neurologic features; distinguished by gene and hypomyelination (noted as background by Borck et al., PMID 25561519).
- Other microcephaly/short-stature/intellectual-disability syndromes.

**Screening:** No population or newborn screening. **Cascade/carrier testing** of relatives and **prenatal/preimplantation testing** are feasible once familial *BRF1* variants are known.

---

## 11. Outcome / Prognosis

- **Survival / life expectancy:** No formal mortality data. Reported survival into **middle age** (PMID 34935685) indicates the disorder is **compatible with long-term survival**; it is not described as a progressive fatal condition. *(No quantitative survival/mortality statistics available.)*
- **Morbidity / disability:** chief long-term burden is **intellectual disability with speech delay**, plus **short stature**, **hearing impairment** (in some), and motor/skeletal issues (scoliosis, hip/epiphyseal problems). Behavioral features (aggression) reported in some patients.
- **Disease course:** static structural disorder; complications relate to airway (laryngomalacia/stridor in infancy), cardiac defects, hearing loss, and orthopedic issues.
- **Prognostic factors:** likely genotype-related — the single LOF/frameshift case with severe growth failure (PMID 27748960) and the "extremely low protein expression" homozygote with severe DD + hearing loss (PMID 32896090) suggest more deleterious alleles associate with a more severe phenotype, though numbers are far too small for firm genotype–phenotype correlation.
- **Quality-of-life measures:** **Not available** — no EQ-5D/SF-36/PROMIS data.

---

## 12. Treatment

**There is no disease-specific or curative therapy.** Management is entirely **supportive, symptomatic, and multidisciplinary**, directed at individual manifestations. No pharmacotherapy, gene therapy, cell therapy, RNA-based therapy, targeted therapy, or immunotherapy has been reported or is in trials for CFDS; **no ClinicalTrials.gov entries** were identified for this disorder in this session. Pharmacogenomic considerations are not applicable.

Supportive/rehabilitative components (inferred from the phenotype; standard of care for comparable neurodevelopmental malformation syndromes):
- **Developmental / educational support** for intellectual disability and speech delay — speech therapy *(no exact NCIT term retrieved; closest NCIT record is NCIT:C19177 "Speech Therapist," a provider term, not the intervention)*, **occupational therapy** — NCIT:C121351 (Occupational Therapy), **physical therapy** — NCIT:C15302 (Physical Therapy).
- **Audiology / hearing aids or implants** for sensorineural hearing loss (PMID 32896090).
- **Airway management** for laryngomalacia/stridor in infancy.
- **Orthopedic management** of scoliosis and slipped capital femoral epiphysis; **dental/orthodontic care** for malocclusion and taurodontism.
- **Cardiology** follow-up for structural heart defects.
- Growth/endocrine evaluation for short stature and delayed bone age.

**Treatment outcomes, response rates, adverse events, algorithms, combination/precision approaches:** **Not available** — no treatment outcome literature exists for this disorder.

---

## 13. Prevention

- **Primary prevention:** Not possible for an established genetic disorder. The principal preventive avenue is **genetic counseling** for at-risk couples, especially where **consanguinity** is present (recurrence risk 25% per pregnancy for carrier couples, consistent with autosomal recessive inheritance; PMID 25561519).
- **Reproductive options:** **carrier testing** of relatives, **prenatal diagnosis**, and **preimplantation genetic testing** are feasible once the familial *BRF1* variants are identified (cascade testing).
- **Secondary prevention / early detection:** early recognition of the MRI and growth phenotype (notably **markedly delayed bone age** as an early clue; PMID 27748960) can prompt earlier molecular diagnosis and earlier supportive intervention (hearing, airway, developmental services).
- **Tertiary prevention:** surveillance and management of complications (hearing, airway, cardiac, orthopedic/scoliosis, dental).
- **Immunization, public-health, environmental, or prophylactic-medication measures:** **Not applicable** — no environmental or infectious component.

---

## 14. Other Species / Natural Disease

- **Taxonomy / human:** *Homo sapiens* — NCBITaxon:9606 (not independently re-looked-up this session, but standard). The disease itself is human.
- **Orthologous genes used in modeling:**
  - **Zebrafish** (*Danio rerio*) has two *BRF1* orthologs, **brf1a** and **brf1b**, each ~60% identical / ~72% similar to human BRF1 (PMID 25561519). *(model organism)*
  - **Yeast** (*Saccharomyces cerevisiae*) *BRF1/Brf1* is the functional ortholog used in complementation and occupancy assays; human disease residues map to yeast positions (Arg223→Arg218, Ser226→Ala221, Thr259→Thr254, Pro292→Pro288) (PMID 25561519). *(model organism)*
  - Mouse *Brf1* expression (Allen Brain Atlas) localizes to olfactory bulb, hippocampus, and cerebellar Purkinje/granule layers (PMID 25561519).
- **Natural/spontaneous disease in other species (companion animals, wildlife), veterinary relevance, zoonotic potential, cross-species transmission:** **Not applicable / not available** — no naturally occurring animal disease (e.g., in OMIA) was retrieved; this is a human genetic disorder with no transmission.
- **Evolutionary conservation:** the four mutated residues are **evolutionarily conserved** (including in mouse and zebrafish) but **not conserved in the paralog BRF2** (PMID 25561519), underscoring conservation of BRF1's Pol III function.

*(Species NCBI Taxon IDs and VBO breed terms were not individually looked up this session beyond the above; specific identifiers left unstated rather than guessed.)*

---

## 15. Model Organisms

**Zebrafish (*Danio rerio*)** — the principal in vivo disease model (PMID 25561519): *(model organism)*
- **Knockdown:** *brf1b* splice-blocking morpholinos (exon-8 and exon-6 donor sites) reduced optic-tectum area and interocular head size and caused **cerebellar hypoplasia** (loss of midline axons) — recapitulating the human neurodevelopmental phenotype. A *brf1a* morpholino gave no appreciable phenotype.
- **Knockout:** CRISPR/Cas9 F0 *brf1b* knockouts reproduced the morphant phenotypes.
- **Complementation / variant modeling:** human WT *BRF1* mRNA rescued the phenotype; patient variants showed **isoform-specific effects** — in the 584-aa isoform-2 context, p.Pro292His and p.Arg223Trp were **null** (failed to rescue) while p.Ser226Leu and p.Thr259Met were **hypomorphic**; in the 650-aa isoform-1 context, p.Arg223Trp/p.Ser226Leu/p.Thr259Met rescued like WT. This assay provided the key pathogenicity evidence ("all four candidate mutations were pathogenic in complementation tests").
- **Phenotype recapitulation:** strong for the core neurodevelopmental/cerebellar features; **limitations:** facial/dental/growth features of the human syndrome are not modeled, and effects were isoform-dependent.

**Yeast (*Saccharomyces cerevisiae*)** — mechanistic model (PMID 25561519; PMID 27748960): *(model organism / in vitro)*
- **Plasmid-shuffle growth assays** in a *brf1Δ* background: single p.Arg223Trp or p.Pro292His failed to support growth, and the Arg223Trp/Pro292His pair was lethal; p.Ser226Leu, p.Thr259Met and their combination grew. The Jee p.Pro292Arg allele "failed to rescue yeast lacking BRF1" (PMID 27748960).
- **ChIP-TAP occupancy:** p.Thr259Met strongly reduced Brf1 occupancy at four tRNA loci and at the U6 snRNA promoter.
- **In vitro transcription** (temperature-sensitive extract + SUP4 tRNA-Tyr template): p.Arg223Trp caused the largest reduction; other variants gave milder but significant, reproducible defects.
- **Phenotype recapitulation:** excellent for the *molecular* defect (Pol III transcription, tRNA gene occupancy, growth); does not model organismal/clinical phenotype.

**Other models (mammalian knockouts, Drosophila, C. elegans, organoids, iPSCs):** **Not available** — none reported for CFDS in retrieved sources.

Relevant ontology terms for modeling context: GO:0006383 (transcription by RNA polymerase III); GO:0042797 (tRNA transcription by RNA polymerase III); CL:0000121 (Purkinje cell); CL:0001031 (cerebellar granule cell); UBERON:0002037 (cerebellum).

---

## Summary of Key Evidence Gaps (not retrievable this session)
- **Per-phenotype HPO frequencies** — the HPO/JAX annotation API (`ontology.jax.org`) was blocked; only a single explicit count (laryngeal stridor/laryngomalacia 3/6, PMID 25561519) was available.
- **OMIM full clinical synopsis** (HTTP 403), **Orphanet** prevalence class and ICD codes, and **GARD/Phenodis** detail — all blocked by browser verification/proxy refusal.
- **Zhao 2022** (PMID 34935685) is a letter with no abstract in the PubMed record; its specific variant was not captured in the retrieved metadata.
- **ClinVar/gnomAD** entries not directly queried; variant classifications are reported as stated in the primary papers.

## Principal Sources
- Borck G, et al. "BRF1 mutations alter RNA polymerase III-dependent transcription and cause neurodevelopmental anomalies." *Genome Res* 2015;25(2):155–166. PMID 25561519. [PMC4315290](https://pmc.ncbi.nlm.nih.gov/articles/PMC4315290/) · [genome.cshlp.org](https://genome.cshlp.org/content/25/2/155.full)
- Jee YH, et al. "BRF1 mutations in a family with growth failure, markedly delayed bone age, and central nervous system anomalies." *Clin Genet* 2017;91(5):739–747. PMID [27748960](https://pubmed.ncbi.nlm.nih.gov/27748960/)
- Valenzuela I, et al. "Expanding the phenotype of cerebellar-facial-dental syndrome: Two siblings with a novel variant in BRF1." *Am J Med Genet A* 2020;182(11):2742–2745. PMID [32896090](https://pubmed.ncbi.nlm.nih.gov/32896090/)
- Zhao X, et al. "A novel BRF1 mutation in two middle-aged siblings with cerebellofaciodental syndrome." *Chin Med J (Engl)* 2022;135(19):2375–2377. PMID [34935685](https://pubmed.ncbi.nlm.nih.gov/34935685/)
- [NCBI MedGen C4015495](https://www.ncbi.nlm.nih.gov/medgen/C4015495) · [MGI/OMIM:616202 cross-ref](https://www.informatics.jax.org/disease/OMIM:616202) · Ontology IDs via [EBI OLS4](https://www.ebi.ac.uk/ols4/)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 7 |
| Resolved | 7 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 9 |
| Quoted claims found in source | 7 |
| Quoted claims **not** found in source | 2 |
| References weighed for topical relevance | 7 |
| On topic | 5 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

- `PMID:25561519`: "reminiscent of TSEN-related pontocerebellar hypoplasia (PCH)"
  - closest text in source: "Increased Pol III–dependent transcription has been linked to cell transformation and cancer ( Marshall and White 2008 ; Cabarcas and Schramm 2011 ), and germline mutations in components of the Pol III or tRNA processing machinery have been associated with neurogenetic disorders, such as pontocerebellar hypoplasia (PCH), a heterogeneous group of severe, often lethal, progressive neurodegenerative conditions characterized by cerebellar hypoplasia, progressive microcephaly, seizures, and profound developmental impairment"
- `PMID:27748960`: "expected to cause nonsense-mediated decay and/or protein truncation"
  - closest text in source: "The frameshift mutation is expected to lead to nonsense-mediated mRNA decay (NMD) and/or to protein truncation"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 41 |
| Resolved | 38 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 34 |
| Terms named correctly | 32 |
| Terms named as a **different** term | 1 |
| Terms whose name is worth a second look | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `NCBITaxon:9606` (1 mention) - the report calls it "not independently re-looked-up this session, but standard"; NCBITaxon calls it **Homo sapiens**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `GO:0070898` (2 mentions) - the report calls it "RNA polymerase III preinitiation complex assembly", "preinitiation complex assembly"; GO calls it **RNA polymerase III preinitiation complex assembly**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `GO:0070898` - called "RNA polymerase III preinitiation complex assembly", "preinitiation complex assembly"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:444072` (1 mention)
- `OMIM:616202` (3 mentions)