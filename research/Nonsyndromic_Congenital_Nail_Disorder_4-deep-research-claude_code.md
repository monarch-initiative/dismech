---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-04T00:39:30.797544'
end_time: '2026-12-04T00:45:26.803146'
duration_seconds: 356.01
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Nonsyndromic Congenital Nail Disorder 4
  mondo_id: MONDO:0008798
  category: Genetic
  causal_genes: RSPO4
  omim_id: OMIM:206800
  synonyms: nail disorder, nonsyndromic congenital, type 4; nonsyndromic congenital
    nail disorder type 4; RSPO4 isolated congenital anonychia; isolated congenital
    anonychia caused by mutation in RSPO4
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
  num_turns: 13
  total_cost_usd: 0.9847942500000001
  session_id: 337c081c-528d-459f-86ad-cd3ef2092fc5
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 25
  retrieval_calls: 23
  assistant_text_blocks: 3
citation_count: 17
reference_validation:
  total_references: 27
  verified: 27
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 5
  quotes_valid: 4
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:40620857
  relevance_assessed: 27
  on_topic: 19
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 27
  verified: 22
  not_found: 0
  obsolete: 0
  unverifiable: 5
  confabulation_rate: 0.0
  labels_checked: 3
  labels_matching: 1
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: DOID:0080082
    reported_labels:
    - Disease Ontology
    ontology_label: nonsyndromic congenital nail disorder 4
  labels_variant: 1
  unresolvable_prefixes:
  - EXT_ID
  - OMIM
  - ORPHA
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Nonsyndromic Congenital Nail Disorder 4
- **MONDO ID:** MONDO:0008798 (if available)
- **Causal gene(s):** RSPO4
- **OMIM:** OMIM:206800
- **Synonyms:** nail disorder, nonsyndromic congenital, type 4; nonsyndromic congenital nail disorder type 4; RSPO4 isolated congenital anonychia; isolated congenital anonychia caused by mutation in RSPO4
- **Category:** Genetic

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Nonsyndromic Congenital Nail Disorder 4** covering all of the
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

I'm collecting sources: so far I have the founding RSPO4 papers and recent case reports. Next I'll read the key full texts to get exact quotes and variant details.

Europe PMC returned all 15 records, but no single request covered them all. The 15-PMID query was truncated, so I re-fetched in smaller batches to get the full text. Every quote below is under 125 characters. Three records (38828627, 29122908, 28087452) have no abstract in Europe PMC, so for those I give only the title and MeSH/title hints.

## Per-PMID summaries

**1. PMID 41775803.** "High-throughput screening of small molecule Wnt/β-catenin activators for hair and nail growth." Abudureyimu G. Commun Biol, 2026.
- Screened 5,170 FDA-approved and natural compounds in HEK293 TCF/LEF reporter cells; nine activated Wnt signaling.
- Aminoacridine and proflavine raised RSPO3 and RSPO4 expression and suppressed WIF1.
- Quote: "aminoacridine and proflavine markedly upregulated RSPO3 and RSPO4 while suppressing WIF1."
- Mouse: aminoacridine plus minoxidil gave the strongest hair regrowth; proflavine and imidocarb enhanced nail elongation. These are drug-treatment experiments, not genetic models.
- No variants, zygosity, or receptor dependence reported.

**2. PMID 41737087.** "Isolated Congenital Hyponychia and Anonychia in a Neonate: A Rare Case." Tanti S. Cureus, 2026.
- Full-term male neonate with incomplete (hyponychia) and complete (anonychia) absence of fingernails and toenails, no other systemic abnormalities.
- Quote: "Isolated congenital hyponychia and anonychia are uncommon findings in neonates."
- Abstract says the condition may be inherited or caused by in utero teratogen exposure. No variant testing is reported.

**3. PMID 40620857.** "A novel variation in RSPO4 causing nonsyndromic congenital nail disorder-4 in a Chinese patient." Zhang Q. Front Pediatr, 2025.
- Whole-exome sequencing in the proband, Sanger-validated. Novel frameshift c.268dupA/p.Cys91fs*6, classified likely pathogenic under ACMG criteria.
- Quote: "A novel frameshift variant in the RSPO4 gene-c.268dupA/p.Cys91fs*6-was identified."
- Zygosity is not stated in the abstract. The disorder is described as autosomal recessive.
- Phenotype (from literature review): generalized nail dysplasia, without hair, dental, or skeletal abnormalities.
- Carrier nails are not reported.

**4. PMID 38828627.** "Diagnostic challenges in a family with dominant dystrophic epidermolysis bullosa and isolated hereditary nail disorder: paternal gonosomal mosaicism for COL7A1 variant and maternal RSPO4 variant." Öktem A. Clin Exp Dermatol, 2024.
- No abstract in Europe PMC. Only the title is available.
- From the title: a maternal RSPO4 variant in a family with an isolated nail disorder, alongside paternal gonosomal mosaicism for a COL7A1 variant. Zygosity and carrier phenotype are not available.

**5. PMID 39044464.** "The concept of onychodermis containing onychofibroblasts has histological (microanatomical), immunohistochemical as well as molecular basis." Shim J. J Cutan Pathol, 2024. Review.
- Quote: "onychofibroblasts within the onychodermis express the genes including RSPO4, MSX1, WIF-1, and BMP5."
- Single-cell RNA-seq and in situ hybridization localize RSPO4 to onychofibroblasts.
- States that a RSPO4 mutation causes anonychia congenita.
- Proposes that onychodermis is the counterpart of the follicular dermal papilla.
- No receptor or mouse data in the abstract.

**6. PMID 38887517.** "Integrating scRNA-seq and bulk RNA-seq to explore the differentiation mechanism of human nail stem cells mediated by onychofibroblasts." Fang X. Front Cell Dev Biol, 2024.
- Human onychofibroblasts were characterized as MSC-like and compared with control fibroblasts.
- Quote: "Integrated analysis identified BMP4 as a pivotal signal for OFs to participate in NSC differentiation."
- Acts through the TGF-beta pathway. RSPO4 is not mentioned in the abstract. No receptor or mouse data.

**7. PMID 34099859.** "Single-cell RNA sequencing of human nail unit defines RSPO4 onychofibroblasts and SPINK6 nail epithelium." Kim HJ. Commun Biol, 2021.
- Single-cell RNA-seq of 11,541 cells from four extra digits in polydactyly specimens.
- RSPO4 marks nail-specific mesenchyme (onychofibroblasts). SPINK6 marks nail keratinocytes.
- In situ hybridization localized RSPO4, MSX1, and WIF1 to onychofibroblasts. BMP-5 was also expressed there.
- Quote: "RSPO4+ onychofibroblasts were distributed at close proximity with LGR6+ nail matrix."
- Quote: "RSPO4 was overexpressed in the fibroblasts of onychomatricoma." Onychofibroblasts may contribute to onychomatricoma.
- No mouse data.

**8. PMID 32020155.** "Anonychia congenita in different generations of a single Saudi family." Bin Nooh DM. Saudi Med J, 2020.
- Three cases across generations of one family.
- Quote: "owing to an autosomal dominant or recessive inheritance." This is background, not a finding about this family.
- Notes overlap with other ectodermal or mesodermal malformations (e.g., epidermolysis bullosa-associated syndromes).
- No variants or zygosity reported in the abstract.

**9. PMID 29752411.** "Differential activities and mechanisms of the four R-spondins in potentiating Wnt/β-catenin signaling." Park S. J Biol Chem, 2018.
- Quote: "RSPO1-4 have differential dependence on LGRs in potentiating Wnt/β-catenin signaling."
- LGR4 knockout in HEK293 cells abolished the response to RSPO1 and RSPO4, and strongly reduced the response to RSPO3.
- RSPO2 kept robust activity with lower potency, and an RSPO2 mutant that does not bind LGR4 or LGR5 still potentiated signaling.
- RSPO2 raised Wnt receptor levels without LGRs, without affecting ZNRF3 endocytosis.
- Mouse: intestinal crypt growth in vivo.
- The abstract does not rank RSPO4 against the other R-spondins directly beyond the LGR4-dependence statement above.
- Also no RNF43 data beyond the ZNRF3 statements.

**10. PMID 29122908.** "Congenital non-syndromic anonychia totalis with acroosteolysis." Mian A. BMJ Case Rep, 2017.
- No abstract in Europe PMC. Only the title and MeSH terms are available.
- MeSH terms include acro-osteolysis, prenatal exposure delayed effects, and opioid analgesics (adverse effects). These are indexing terms, not findings.
- No variants reported in the available record.

**11. PMID 23439395.** "Frizzled6 deficiency disrupts the differentiation process of nail development." Cui CY. J Invest Dermatol, 2013.
- In Fzd6-/- mice, digit-tip gene expression profiles were compared with wild type.
- Quote: "Sixty-three genes encoding keratins (Krts), keratin-associated proteins, and transglutaminases" were downregulated.
- Krt86, Krt81, Krt34, Krt31, Krt6a, Krt6b, and Tgm1 were among these and were already linked to nail abnormalities.
- Dkk4 was reduced. Dkk4 transgenic mice showed a subtly modified claw phenotype.
- Conclusion: Fzd6-mediated Wnt signaling likely regulates nail and claw differentiation.
- No human variants in this paper.

**12. PMID 21665003.** "Mutations in Frizzled 6 cause isolated autosomal-recessive nail dysplasia." Fröjmark AS. Am J Hum Genet, 2011.
- Two consanguineous pedigrees with isolated nail dysplasia (claw-shaped nails, onychauxis, onycholysis), with autosomal recessive inheritance.
- Shared homozygous 800 kb region on chromosome 8. Eight genes in the region were examined.
- Quote: "homozygous nonsense and missense mutations in FZD(6)" were identified.
- The missense change shifted FZD6 from the membrane to lysosomes. Nonsense-homozygous fibroblasts responded abnormally to WNT-3A and WNT-5A.
- Mouse: Fzd6-/- mice showed malformed claws, mainly of the hind limbs. Fzd6 was transiently expressed in digital-tip epidermis at E16.5.

**13. PMID 35057601.** "Anonychia Congenita - Rare Inheritance of a Rare Disorder." Vasudha J. J Assoc Physicians India, 2022.
- Case: 32-year-old woman from a non-consanguineous marriage, with absent finger and toe nails since birth.
- Same presentation across four generations of her family.
- Quote: "suggesting an autosomal dominant inheritance."
- The background sentence says the disorder is "known to occur due to autosomal recessive inheritance of mutation in the R-spondin-4 gene." This conflicts with the family's pattern.
- No variant identified in the abstract.

**14. PMID 28247548.** "A novel mutation in the RSPO4 gene in a patient with autosomal recessive anonychia." Khalil S. Clin Exp Dermatol, 2017.
- 26-year-old man with anonychia of all 20 nails since birth.
- Quote: "we identified a novel nonsense mutation, c.164-165TC>AA."
- Described as the first RSPO4 mutation reported in a Lebanese population.
- Zygosity is not stated as homozygous in the abstract. The title says autosomal recessive.
- No carrier data.

**15. PMID 28087452.** "Congenital Anonychia and Uncombable Hair Syndrome: Coinheritance of Homozygous Mutations in RSPO4 and PADI3." Hsu CK. J Invest Dermatol, 2017. Letter.
- No abstract in Europe PMC. From the title: homozygous mutations in both RSPO4 and PADI3 in one case of anonychia with uncombable hair syndrome.
- Carrier nails are not reported.

## Answers to the specific questions

- **Variants:**
  - RSPO4 c.268dupA/p.Cys91fs*6 (40620857).
  - RSPO4 c.164-165TC>AA nonsense (28247548).
  - FZD6 homozygous nonsense and missense (21665003).
  - RSPO4 homozygous with PADI3 (28087452, title only).
  - RSPO4 maternal variant (38828627, title only).
- **Zygosity:** Homozygous is stated only in titles (28087452) or for FZD6 (21665003). The abstracts for 40620857 and 28247548 do not specify zygosity.
- **Inheritance:** Autosomal recessive for most RSPO4 and FZD6 cases. The 35057601 family suggests autosomal dominant. The 32020155 abstract gives both patterns as background.
- **Phenotypes:**
  - Hyponychia and anonychia in a neonate (41737087).
  - Generalized nail dysplasia without hair, dental, or skeletal abnormalities (40620857).
  - Anonychia in one family across generations (32020155, 35057601).
  - Isolated nail dysplasia with claw-shaped nails (21665003).
- **Carriers' nails:** No abstract reports the nails of heterozygous carriers.
- **RSPO4-expressing cells in human nail:** Onychofibroblasts (34099859, 39044464). The 34099859 abstract also names SPINK6 as a nail epithelial marker.
- **Relative RSPO potency and receptor dependence:** Only 29752411 addresses this. RSPO1 and RSPO4 require LGR4; RSPO3 is strongly impaired without it; RSPO2 is LGR-independent but less potent. RSPO4 is not ranked against the others by potency.
- **LGR4/5/6 and ZNRF3/RNF43:** LGR4 and LGR5 are covered in 29752411. LGR6 appears in 34099859 as the receptor near RSPO4+ onychofibroblasts. RNF43 is not covered by any abstract here.
- **Mouse models:**
  - Fzd6 knockout: malformed claws (21665003); altered claw keratin and differentiation gene expression (23439395).
  - Dkk4 transgenic: subtle claw change (23439395).
  - Intestinal crypt growth in vivo with RSPO2 (29752411).
  - Topical or systemic compound treatment: nail elongation with proflavine and imidocarb (41775803).
  - No Rspo4 knockout mouse is covered by these abstracts.

## Notes on method
- Verbatim abstracts came from the batch fetches. Batches 1 and 2 were complete, and the summary of the truncated first query is not needed.
- Abstracts are paraphrased and quotes are kept under 125 characters, per the non-preapproved source rule.

## URLs read
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:34099859%20OR%20EXT_ID:29752411%20OR%20EXT_ID:28087452%20OR%20EXT_ID:35057601%20OR%20EXT_ID:32020155%20OR%20EXT_ID:28247548%20OR%20EXT_ID:38828627%20OR%20EXT_ID:40620857%20OR%20EXT_ID:29122908%20OR%20EXT_ID:23439395%20OR%20EXT_ID:41775803%20OR%20EXT_ID:38887517%20OR%20EXT_ID:39044464%20OR%20EXT_ID:41737087%20OR%20EXT_ID:21665003&resultType=core&format=json&pageSize=25 (HTTP 200, truncated)
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:34099859%20OR%20EXT_ID:28087452%20OR%20EXT_ID:28247548%20OR%20EXT_ID:29122908%20OR%20EXT_ID:32020155&resultType=core&format=json&pageSize=25 (HTTP 200)
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:29752411%20OR%20EXT_ID:23439395%20OR%20EXT_ID:21665003%20OR%20EXT_ID:35057601&resultType=core&format=json&pageSize=25 (HTTP 200)

**Note on scope:** I researched the disease defined by the identifiers given: MONDO:0008798 / OMIM:206800, caused by biallelic variants in **RSPO4**. I did not cover syndromic anonychia or the autosomal-dominant anonychia families with no gene identified, except as differential diagnoses. PubMed and PMC pages blocked automated access, so I took abstract content and bibliographic data from the Europe PMC REST API. Most abstract text is paraphrased, with exact quotes kept short. I did not retrieve ICD codes, MeSH IDs, HGNC/NCBI identifiers for human RSPO4, ClinVar, gnomAD, or MGI/IMPC records in this session. Those are marked "not retrieved — verify".

# Nonsyndromic Congenital Nail Disorder 4 (NDNC4; RSPO4-related isolated congenital anonychia/hyponychia)

## 1. Disease Information

**Overview.** NDNC4 is a rare, autosomal recessive, isolated (nonsyndromic) ectodermal disorder. Affected people have absent nails (anonychia) or severely underdeveloped nails (hyponychia) on all fingers and toes from birth. It is caused by homozygous or compound heterozygous loss-of-function variants in **RSPO4** (R-spondin 4, chromosome 20p13). RSPO4 encodes a secreted protein that amplifies canonical Wnt/β-catenin signalling.
- The first RSPO4 report, in eight affected families, describes anonychia and hyponychia congenita as rare autosomal recessive conditions and identified "homozygous or compound heterozygous mutations in the gene encoding R-spondin 4 (RSPO4)" (Blaydon et al., *Nat Genet* 2006;38:1245-7, PMID 17041604, https://pubmed.ncbi.nlm.nih.gov/17041604/).
- In a large non-consanguineous German family, linkage to 20p13 led to a frameshift and a missense variant in RSPO4 exon 2. The authors called RSPO4 the first gene implicated in an isolated, nonsyndromic nail disorder (Bergmann et al., *Am J Hum Genet* 2006;79:1105-9, PMID 17186469).
- A 2025 review describes NDNC4 as "a rare autosomal recessive condition characterized by severe hypoplasia or complete absence of fingernails and toenails" (Zhang et al., *Front Pediatr* 2025;13:1592954, PMID 40620857, doi:10.3389/fped.2025.1592954).

**Identifiers**

| Resource | ID | Source |
|---|---|---|
| MONDO | MONDO:0008798 (given in the template); MONDO:0019211 is the broader "isolated congenital anonychia" | Template; MedGen/Monarch via search |
| OMIM | 206800 (MedGen also lists 610573, the RSPO4 gene entry) | MedGen C3277900 (https://ncbi.nlm.nih.gov/medgen/C3277900) |
| Orphanet | ORPHA:94150 (RSPO4-linked); ORPHA:79143 (isolated congenital anonychia, broader) | MedGen records (https://https.ncbi.nlm.nih.gov/medgen/120563) |
| KEGG Disease | H00683, Anonychia congenita | https://www.kegg.jp/entry/H00683 |
| Disease Ontology | DOID:0080082 | https://disease-ontology.org/term/DOID:0080082 |
| LOVD | Disease #01658 (NDNC4) | https://databases.lovd.nl/shared/diseases/01658 |
| ICD-10 / ICD-11 / MeSH | Not retrieved (verify; anonychia is usually coded under congenital malformations of the integument) | — |

**Synonyms:** anonychia congenita; congenital anonychia/hyponychia; nail disorder, nonsyndromic congenital, 4 (NDNC4); RSPO4-related isolated congenital anonychia (MedlinePlus, https://medlineplus.gov/genetics/condition/anonychia-congenita).

**Data provenance:** All available evidence is aggregated, disease-level evidence from family-based genetic case reports and case series (about 23 families worldwide). There are no EHR or registry cohorts.

## 2. Etiology

- **Cause:** Germline biallelic loss-of-function variants in RSPO4. Brüchle et al. call RSPO4 "the major gene in autosomal-recessive anonychia" and report that variants cluster in the furin-like cysteine-rich domains (*J Invest Dermatol* 2008;128:791-6, PMID 17914448).
- **Genetic risk factors:**
  - Parental consanguinity: 18 of 23 reported families were consanguineous, and 20 of 23 probands were homozygous (Zhang 2025, Table 1, PMID 40620857).
  - Being a child of two heterozygous carriers.
- **Other genes and differentials:** FZD6 causes a different recessive nail dysplasia (NDNC10) (Fröjmark et al., *AJHG* 2011, PMID 21665003).
- **Environmental risk factors:** None are established for the RSPO4 form. One neonatal case report mentions possible in utero teratogen exposure as a cause of isolated anonychia in general (Tanti et al., *Cureus* 2026, PMID 41737087). Another anonychia case is indexed with prenatal opioid exposure (Mian et al., *BMJ Case Rep* 2017, PMID 29122908; abstract not available). These are phenocopies, not RSPO4 disease.
- **Protective factors:** None known.
- **Modifier genes:** None known.
- **Gene–environment interactions:** None known.
- **Uncertain variant:** The c.3G>A (p.Met1Ile) start-codon variant was first reported as pathogenic (Ishii et al. 2008, PMID 17805348). It was later found homozygous in unaffected relatives and a control, and was proposed to be a polymorphism (Khan et al., *BMC Med Genet* 2012;13:120, PMID 23234511). Classify it with caution.

## 3. Phenotypes

| Phenotype | Suggested HPO | Type | Onset | Frequency | Notes / source |
|---|---|---|---|---|---|
| Anonychia (absent nail plates) | HP:0001798 Anonychia | Physical sign | Congenital | Very frequent; the core feature | "Absence of finger- and toenails" (Zhang 2025 Table 1) |
| Hyponychia / severe nail hypoplasia | HP:0001792 Small nail | Physical sign | Congenital | Frequent; in some families or digits instead of anonychia | Some families have only the nail bed or a reduced nail field (Zhang 2025; Khan 2012, PMID 23234511) |
| Fingernails affected | HP:0001804 Hypoplastic fingernail / HP:0001798 | Sign | Congenital | Usually all 20 nails | Khalil et al. 2017, PMID 28247548: "anonychia of all 20 nails" (paraphrase) |
| Toenails affected | HP:0001800 Hypoplastic toenail | Sign | Congenital | Usually involved | Zhang 2025 |
| Reduced nail field, swollen nail matrix area | HP:0001597 Abnormality of the nail | Sign | Congenital | Some families | Zhang 2025 Table 1 |
| Nail dystrophy (milder cases, e.g., toenails) | HP:0008404 Nail dystrophy | Sign | Congenital | Rare | F19 family (Zhang 2025) |

Features that are **absent**: the literature review found generalized nail dysplasia without hair, dental, or skeletal abnormalities, and states "Teeth and hair are typically normal" (Zhang 2025). Short stature and palmoplantar hyperhidrosis seen in one Chinese proband were judged non-specific.

- **Severity:** Variable, from total anonychia to hyponychia, sometimes within the same family.
- **Progression:** Stable and non-progressive.
- **Quality of life:** No QoL studies (EQ-5D, SF-36) exist. The likely impacts (cosmetic and psychosocial, fine-motor tasks such as picking up small objects, reduced fingertip protection) are inferred, not measured.

## 4. Genetic/Molecular Information

- **Gene:** RSPO4 (R-spondin 4), 20p13, OMIM *610573. Human HGNC and NCBI Gene IDs were not retrieved (verify). The protein has two N-terminal furin-like cysteine-rich domains (FU1, FU2) and a thrombospondin type 1 domain.
- **Variant spectrum:** 18 distinct variants in 23 families (NM_001029871.4), with a loss-of-function to missense ratio of 10:8 (Zhang 2025, Table 1).

| Variant | Class | Population | Ref |
|---|---|---|---|
| c.18C>A p.(Cys6*) | nonsense | Pakistani | Zhang Table 1 |
| c.-9_17del (start-codon deletion, 26 bp) | deletion | Pakistani | PMID 17805348 |
| c.79+1G>A | splice | Pakistani, Irish, Turkish | PMID 17041604 |
| c.80-1G>A | splice | Pakistani | PMID 17041604, 17805348 |
| c.95_110del p.(Gly32Alafs*189) | frameshift | Pakistani | PMID 17041604 |
| c.98dup p.(Asn34Glnfs*63) + c.218G>A p.(Cys73Tyr) | frameshift + missense (compound het) | German | PMID 17186469 |
| c.164_165delinsAA (TC>AA) p.(Phe55*) | nonsense | Lebanese | PMID 28247548 |
| c.178C>T p.(Arg60Trp) | missense | Pakistani | PMID 23234511 |
| c.190C>T p.(Arg64Cys) | missense | Turkish | PMID 17914448 |
| c.194A>G p.(Gln65Arg) | missense | Finnish | PMID 17041604 (Blaydon 2006, per Zhang Table 1 ref 2) |
| c.199G>C p.(Gly67Arg) | missense | Pakistani | Zhang Table 1 |
| c.268dupA p.(Cys91Metfs*6) | frameshift | Chinese | PMID 40620857 (ACMG: likely pathogenic) |
| c.269-1G>A | splice | Pakistani | PMID 17805348 |
| c.284G>T p.(Cys95Phe) | missense | English/Irish | PMID 17041604 |
| c.301C>T p.(Gln101*) | nonsense | Kazakh | PMID 17914448 |
| c.319T>C p.(Cys107Arg) | missense | Irish/English | PMID 17041604 |
| c.353G>A p.(Cys118Tyr) | missense (recurrent) | Pakistani | PMID 17041604, 23234511 |
| c.3G>A p.(Met1Ile) | start codon; likely polymorphism | Pakistani | PMID 17805348 vs 23234511 |

The table-to-reference mapping comes from Zhang 2025, Table 1, which has internal inconsistencies (e.g., an exon number and the family count). Verify each variant against ClinVar and LOVD.

- **Hotspot:** "almost all RSPO4 mutations detected so far affect the highly conserved exons 2 and 3", which encode the furin-like domains (Brüchle 2008, PMID 17914448, via search summary). Many missense variants replace conserved cysteines (Cys73, Cys95, Cys107, Cys118), which predicts disrupted disulfide folding of FU1/FU2.
- **Origin:** Germline only.
- **Functional effect:** Loss of function (biallelic, recessive). MedlinePlus says some variants disrupt furin-like domain structure and others truncate the protein before these domains (https://medlineplus.gov/genetics/gene/rspo4).
- **Allele frequencies, ClinVar classifications:** Not retrieved (verify in gnomAD and ClinVar).
- **Digenic or co-occurring findings:**
  - One patient had homozygous variants in both RSPO4 and PADI3, presenting as anonychia plus uncombable hair syndrome (Hsu et al., *J Invest Dermatol* 2017, PMID 28087452). This shows co-inheritance, not modification.
  - In one family, a maternal RSPO4 variant co-occurred with paternal gonosomal COL7A1 mosaicism (dominant dystrophic epidermolysis bullosa), which complicated diagnosis (Öktem et al., *Clin Exp Dermatol* 2024, PMID 38828627).
- **Modifier genes, epigenetics, chromosomal abnormalities:** None reported.

## 5. Environmental Information

There are no known environmental, lifestyle, or infectious contributors to RSPO4-related NDNC4. Teratogen-associated anonychia (see §2) is a phenocopy to consider in the differential diagnosis.

## 6. Mechanism / Pathophysiology

**Causal chain**
1. Biallelic RSPO4 loss-of-function variants (truncating, splice, or cysteine-substituting missense in FU1/FU2) **lead to** absent or misfolded R-spondin 4 that cannot engage its receptors. Demonstrated genetically; the protein-level effect is mostly **inferred** from domain location (PMID 17914448).
2. Loss of RSPO4 secreted by nail mesenchyme **results in** failure to potentiate canonical Wnt/β-catenin signalling. Normally, R-spondins bind LGR4/5/6 and neutralize the E3 ubiquitin ligases ZNRF3/RNF43, which stabilizes Frizzled/LRP6 at the cell surface. RSPO4 depends on LGR4: "LGR4 knockout completely abrogated" responses to RSPO1 and RSPO4 in HEK293 cells (Park et al., *J Biol Chem* 2018, PMID 29752411; in vitro evidence).
3. In the developing digit tip, Rspo4 is expressed only in mesenchyme beneath the nail-forming epithelium (mouse E14.5–E15.5; PMID 17805348, 17041604). In adult human nails it is expressed in **onychofibroblasts**, which sit "at close proximity with LGR6+ nail matrix" (Kim et al., *Commun Biol* 2021, PMID 34099859). Loss of this mesenchymal-to-epithelial paracrine signal **leads to** failed specification or induction of the nail field and nail matrix. This step is **inferred** from expression data and analogy; no Rspo4-null mouse data were retrieved.
4. Branch, downstream of Wnt: reduced Wnt/FZD6 signalling in the matrix epithelium **results in** failed differentiation of onychocytes and lack of hard-keratin (Krt86, Krt81, Krt31, Krt34) and transglutaminase expression. This is inferred from Fzd6⁻/⁻ mice (Cui et al., *J Invest Dermatol* 2013, PMID 23439395; Fröjmark 2011, PMID 21665003).
5. Absence or hypoplasia of the nail matrix and nail plate **results in** the clinical picture of congenital anonychia/hyponychia. Other ectodermal appendages are spared, which matches RSPO4's restricted expression.

**Checklist**
- **Pathway:** canonical Wnt/β-catenin. Suggested GO terms:
  - GO:0060070 canonical Wnt signaling pathway
  - GO:0090263 positive regulation of canonical Wnt signaling pathway
  - GO:0035878 nail development
- **Cell types (CL):**
  - Onychofibroblast / nail mesenchymal fibroblast: no specific CL term; use CL:0000057 fibroblast or CL:0002553 fibroblast of dermis
  - Nail matrix keratinocyte: CL:0000312 keratinocyte
  - Onychocyte: no specific CL term (verify)
- **Molecular profiling:** In human nail unit scRNA-seq, RSPO4 marks onychofibroblasts (co-expressed with MSX1, WIF1, BMP5), and SPINK6 marks nail epithelium (PMID 34099859; review PMID 39044464). In onychofibroblasts, BMP4/TGF-β signalling drives nail stem cell differentiation (Fang et al. 2024, PMID 38887517). RSPO4 is overexpressed in onychomatricoma fibroblasts (PMID 34099859).
- **Metabolic, immune, tissue-damage, and epigenetic mechanisms:** Not applicable or not reported.

## 7. Anatomical Structures Affected

- **Organ and system:** Nails only (integumentary system).
  - UBERON:0001705 nail
  - UBERON:0006003 fingernail and UBERON:0006004 toenail (verify IDs)
  - Nail matrix, nail bed, nail fold
- **Tissue and cells:** Digit-tip mesenchyme (onychodermis) and nail-matrix epithelium.
- **Subcellular:** RSPO4 is a secreted protein (GO:0005576 extracellular region). Its receptors (LGR4/6, ZNRF3/RNF43) are at the plasma membrane (GO:0005886).
- **Lateralization:** Bilateral and symmetric, typically affecting all 20 digits.

## 8. Temporal Development

- **Onset:** Congenital, present at birth (HP:0003577). The critical developmental window is fetal nail-field induction (in mouse, around E14.5–E15.5).
- **Course:** Stable and lifelong. There are no disease stages, no progression, and no remission.

## 9. Inheritance and Population

- **Inheritance:** Autosomal recessive (HP:0000007).
- **Penetrance:** Appears complete for biallelic pathogenic variants.
- **Expressivity:** Variable, from anonychia to hyponychia.
- **Carriers:** No consistent nail phenotype has been reported in heterozygotes. One Turkish family (F19) reportedly had nail changes in individuals heterozygous for c.79+1G>A. Zhang 2025 notes this conflicts with recessive inheritance and raises mosaicism; it is unresolved.
- **Anticipation:** None.
- **Founder effects:** Recurrent splice and p.Cys118Tyr variants in Pakistani families suggest founder alleles. This is inferred and has not been haplotype-proven in the retrieved sources.
- **Consanguinity:** Major role (18 of 23 families).
- **Prevalence:** Unknown. MedlinePlus: "a rare condition; its prevalence is unknown." About 23 RSPO4 families have been published (Zhang 2025).
- **Geography:** Pakistan (most families), Germany, Ireland, England, Finland, Turkey, Kazakhstan, Lebanon, and China.
- **Sex ratio:** No sex bias expected for an autosomal recessive disorder; no data.
- **AD anonychia families:** Some multigenerational families have apparent autosomal dominant anonychia with no gene identified (Bin Nooh 2020, PMID 32020155; Vasudha 2022, PMID 35057601). They should not be merged into NDNC4 without RSPO4 confirmation.

## 10. Diagnostics

- **Clinical diagnosis:** Congenital absent or hypoplastic nails on all digits, with no hair, tooth, sweat-gland, skeletal, or limb anomalies.
- **Laboratory tests, biomarkers, imaging:** No specific laboratory test or biomarker exists. Hand and foot radiographs can be used to exclude distal phalangeal or bone anomalies.
- **Genetic testing:**
  - Single-gene RSPO4 sequencing (small gene, 5 exons) or an ectodermal dysplasia/nail panel.
  - Exome sequencing is effective; it was used, with Sanger confirmation, for the 2025 Chinese case (PMID 40620857).
  - Check for splice and start-codon deletions; copy-number analysis if only one variant is found.
  - CMA, karyotype, mtDNA testing, and repeat-expansion testing are not indicated.
- **Differential diagnosis:**
  - Nail–patella syndrome (LMX1B)
  - Coffin–Siris syndrome (ARID1B and others; fifth-digit nail hypoplasia, intellectual disability)
  - DOOR syndrome
  - Ectodermal dysplasias
  - Epidermolysis bullosa (COL7A1; PMID 38828627)
  - FZD6 nail dysplasia (claw-shaped nails, onycholysis; PMID 21665003)
  - Anonychia with limb defects, e.g., with fibular hemimelia (PMID 42961594)
  - Teratogen exposure (warfarin, hydantoin, alcohol: classic but not retrieved here)
  - A survey of congenital nail disorders in suspected ectodermal dysplasia is available (PMID 36421794; not reviewed in detail).
- **Screening:** No newborn screening. Cascade carrier testing is possible in consanguineous families.

## 11. Outcome/Prognosis

- Life expectancy is normal, with no disease-specific mortality (inferred from the isolated nature of the disorder; no formal studies).
- Morbidity is limited to cosmetic, psychosocial, and minor functional effects. Nails do not recover.
- There are no prognostic biomarkers.

## 12. Treatment

- "There is currently no medical or surgical treatment available for NDNC4"; "artificial nails may be an option to improve appearance" (Zhang 2025, PMID 40620857).
- Supportive measures: cosmetic prostheses or artificial nails, fingertip protection, and psychosocial support. Suggested NCIT terms: Prosthesis; Genetic Counseling (NCIT C17021, verify).
- **Experimental (preclinical only):**
  - A screen for small-molecule Wnt activators found that aminoacridine and proflavine upregulate RSPO3/RSPO4. Proflavine and imidocarb enhanced nail elongation in mice (Abudureyimu et al., *Commun Biol* 2026, PMID 41775803).
  - Nail stem-like cells derived from iPSCs (PMID 38743670).
  - Not tested in patients.
- No trials (NCT), no gene therapy, and no pharmacogenomic relevance.

## 13. Prevention

- **Primary prevention:** Genetic counselling is central. Couples who are both carriers have a 25% recurrence risk per pregnancy, and the issue is relevant in consanguineous communities. Carrier testing, prenatal diagnosis, and PGT are technically possible once the familial variants are known. Their use for a non-life-limiting cosmetic condition raises ethical questions.
- **Vaccination, prophylaxis, public health measures:** Not applicable.

## 14. Other Species / Natural Disease

- **Orthologs:** Mouse Rspo4 (NCBI Gene 228770, https://www.ncbi.nlm.nih.gov/gene/228770), annotated as acting upstream of or within nail development (predicted). The RSPO family is conserved across Metazoa (PMID 40428299).
- **Naturally occurring disease:** I found no RSPO4-associated anonychia or claw disorder in animals. OMIA was not searched.

## 15. Model Organisms

- **Mouse expression data:** Rspo4 is expressed only in digit-tip mesenchyme beneath the nail epithelium (E14.5 and E15.5 in situ hybridization; PMID 17805348, 17041604).
- **Rspo4 knockout:** No published phenotype was retrieved in this session. Check MGI and IMPC directly.
- **Related models (pathway-level):**
  - Fzd6⁻/⁻ mice have malformed hind-limb claws and lose expression of hard keratins and Tgm1 (PMID 21665003, 23439395).
  - Dkk4 transgenic mice have subtle claw changes (PMID 23439395).
  - Conditional Rspo2 knockouts reportedly recapitulate anonychia (cited in Zhang 2025 refs 32–33; primary source not retrieved).
  - Ablating epithelial Wnt ligands disrupts digit-tip maintenance (PMID 27021406).
- **In vitro models:**
  - LGR4-knockout HEK293 cells for RSPO4 receptor dependence (PMID 29752411)
  - Human onychofibroblast cultures (PMID 38887517)
  - iPSC-derived Lgr6⁺ nail stem-like cells (PMID 38743670)
- **Limitations:** Mouse claws differ structurally from human nails, and the receptor redundancy among LGR4/5/6 in vivo is unclear.

## Sources

- Blaydon DC et al. Nat Genet 2006, PMID 17041604 — https://pubmed.ncbi.nlm.nih.gov/17041604/
- Bergmann C et al. Am J Hum Genet 2006, PMID 17186469 — https://pubmed.ncbi.nlm.nih.gov/17186469/
- Brüchle NO et al. J Invest Dermatol 2008, PMID 17914448 — https://pubmed.ncbi.nlm.nih.gov/17914448/
- Ishii Y et al. J Invest Dermatol 2008, PMID 17805348
- Khan TN et al. BMC Med Genet 2012, PMID 23234511 — https://pmc.ncbi.nlm.nih.gov/articles/PMC3532313
- Khalil S et al. Clin Exp Dermatol 2017, PMID 28247548
- Hsu CK et al. J Invest Dermatol 2017, PMID 28087452
- Park S et al. J Biol Chem 2018, PMID 29752411
- Kim HJ et al. Commun Biol 2021, PMID 34099859; Shim J 2024, PMID 39044464; Fang X 2024, PMID 38887517
- Öktem A et al. Clin Exp Dermatol 2024, PMID 38828627
- Zhang Q et al. Front Pediatr 2025, PMID 40620857 — https://www.frontiersin.org/articles/10.3389/fped.2025.1592954/full
- Fröjmark AS et al. AJHG 2011, PMID 21665003; Cui CY et al. JID 2013, PMID 23439395
- Abudureyimu G et al. Commun Biol 2026, PMID 41775803
- Bin Nooh 2020, PMID 32020155; Vasudha 2022, PMID 35057601; Tanti 2026, PMID 41737087; Mian 2017, PMID 29122908
- MedlinePlus: https://medlineplus.gov/genetics/condition/anonychia-congenita ; https://medlineplus.gov/genetics/gene/rspo4
- MedGen: https://ncbi.nlm.nih.gov/medgen/C3277900 ; KEGG H00683: https://www.kegg.jp/entry/H00683 ; DOID: https://disease-ontology.org/term/DOID:0080082 ; LOVD: https://databases.lovd.nl/shared/diseases/01658 ; MGI: https://www.informatics.jax.org/disease/OMIM:206800

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 27 |
| Resolved | 27 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 5 |
| Quoted claims found in source | 4 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 27 |
| On topic | 19 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:40620857` *(abstract only)*: "artificial nails may be an option to improve appearance"
  - Text part not found as substring: 'artificial nails may be an option to improve appearance' (note: only abstract available for PMID:40620857, full text may contain this excerpt)

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 27 |
| Resolved | 22 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 5 |
| Terms whose name was checked | 3 |
| Terms named correctly | 1 |
| Terms named as a **different** term | 1 |
| Terms whose name is worth a second look | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `DOID:0080082` (4 mentions) - the report calls it "Disease Ontology"; DOID calls it **nonsyndromic congenital nail disorder 4**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0003577` (1 mention) - the report calls it "Onset:** Congenital, present at birth"; HP calls it **Congenital onset**, and lists "Symptoms present at birth" among its other names

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `EXT_ID`, `OMIM`, `ORPHA`.