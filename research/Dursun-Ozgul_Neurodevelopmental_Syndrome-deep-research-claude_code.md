---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-24T08:32:39.246144'
end_time: '2026-12-24T08:43:02.749682'
duration_seconds: 623.5
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Dursun-Ozgul Neurodevelopmental Syndrome
  mondo_id: MONDO:0979898
  category: Mendelian
  causal_genes: ELFN1
  omim_id: OMIM:621344
  synonyms: not recorded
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
  web_search_requests: 5
  num_turns: 20
  total_cost_usd: 1.61636472
  session_id: 90c7d937-4e38-4e95-80fb-45556a50b7a3
  stop_reason: end_turn
  permission_denials: 4
  denied_tools:
  - Bash
  - Read
  tool_calls: 46
  retrieval_calls: 42
  assistant_text_blocks: 10
citation_count: 11
reference_validation:
  total_references: 21
  verified: 17
  not_found: 4
  unverifiable: 0
  confabulation_rate: 0.19
  quotes_checked: 2
  quotes_valid: 1
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:30940718
  relevance_assessed: 17
  on_topic: 4
  unresolved_references:
  - DOI:10.1016/j.ejmg.2021.104340
  - DOI:10.1016/j.gim.2025.101506
  - DOI:10.1038/ncomms5501
  - DOI:10.1523/JNEUROSCI.1021-21.2021
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 16
  verified: 12
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 11
  labels_matching: 11
  not_configured: 3
  not_configured_terms:
  - MEDGEN:1896188
  - OMIM:621344
  - UMLS:C6065959
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Dursun-Ozgul Neurodevelopmental Syndrome
- **MONDO ID:** MONDO:0979898 (if available)
- **Causal gene(s):** ELFN1
- **OMIM:** OMIM:621344
- **Synonyms:** not recorded
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Dursun-Ozgul Neurodevelopmental Syndrome** covering all of the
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

I'll research this disease systematically. Let me start by loading the search tools and running initial queries.

The key source is a 2025 Genetics in Medicine paper. Let me retrieve the primary sources in parallel.

The proxy refused several fetches. Let me check the proxy README for the correct approach.

Let me try API-based sources via curl, which often work better through the proxy. First, let me find the paper via Europe PMC.

Curl needs interactive approval which isn't available. Let me use the web-fetch agent on hosts likely to work, and gather more via WebSearch.

I have the PMID (40576023) and PMCID (PMC12260708). The EBI host worked. Let me get the full text via EBI's REST API and the abstract, plus find the original reports.

I have the abstract and the 2021 original report. Let me retry the full text (the 500 may be transient) and gather the ELFN1 functional biology background and the 2021 paper's abstract.

I have strong functional and clinical-overview data. Let me make one more attempt at the full-text clinical detail and gather ontology/model-organism data (Monarch/HPO, ZFIN, MGI).

The UniProt data is excellent. Let me make a final attempt at the clinical full-text detail and get the MONDO term definition/synonyms via EBI OLS (which works).

I was unable to retrieve the full text of the pivotal 2025 paper (it is not open-access, and the publisher/PMC/Europe PMC HTML hosts were blocked by the proxy), so per-patient clinical counts and the complete variant table could not be obtained; I have flagged those gaps. I retrieved the paper's abstract, the 2021 original report, the ELFN1 functional literature, UniProt/GO annotations, and the MONDO record. The report follows.

---

# Dursun-Ozgul Neurodevelopmental Syndrome (DONDS) — Research Report

**Scope note / disambiguation:** This report concerns **Dursun-Ozgul neurodevelopmental syndrome** (DONDS), `MONDO:0979898`, OMIM phenotype **#621344**, an autosomal recessive neurodevelopmental disorder caused by biallelic (homozygous) loss-of-function variants in **`HGNC:33154` (ELFN1)** — *extracellular leucine-rich repeat and fibronectin type III domain-containing protein 1*. The gene's own OMIM entry is *614964*; do not confuse the gene MIM number with the phenotype MIM number (several aggregators list "ELFN1 deficiency, OMIM 614964," which is the gene, not the disease). The disease name derives from the authors of the first report, Dursun and Özgül (European Journal of Medical Genetics, 2021). The causal gene throughout is **ELFN1** on chromosome 7p22.

**Evidence base and limitations:** The disease is defined by two primary human reports plus a decade of mouse/molecular work on the ELFN1 protein:
- **Dursun et al., 2021** (Eur J Med Genet; DOI 10.1016/j.ejmg.2021.104340; PMID reported by Europe PMC metadata as 34509675, moderate confidence — not verified against PubMed directly) — the index family of 3 siblings.
- **Dore et al., 2025** (*Genetics in Medicine* 27(9):101506; PMID **40576023**; PMCID PMC12260708; DOI 10.1016/j.gim.2025.101506) — the cohort/mechanism paper that establishes the disease. This paper is **not open-access**; I retrieved its abstract and metadata but **not its full text**, so individual-level phenotype frequencies, the complete variant list, MRI/EEG detail, and the model-organism methods below the abstract level could not be sourced and are marked as such.

---

## 1. Disease Information

**Overview.** DONDS is a rare, autosomal recessive neurodevelopmental disorder characterized by **developmental delay/intellectual disability, epilepsy, and movement disorders**, caused by biallelic loss of function of the synaptic adhesion molecule ELFN1. The defining abstract statement: *"Clinical features include varying degrees of developmental delay/intellectual disability, epilepsy, and movement disorders"* and the authors *"establish ELFN1 deficiency as the cause of a distinct, rare neurodevelopmental disorder"* (Dore et al., 2025, PMID 40576023). The index report additionally emphasized **developmental and epileptic encephalopathy with joint laxity, autistic features, pyramidal signs, and dysmorphic features** (Dursun et al., 2021, PMID 34509675).

**Key identifiers (retrieved this session):**
- MONDO: `MONDO:0979898` (Dursun-Ozgul neurodevelopmental syndrome) — label confirmed via EBI OLS4; the OLS record carries **no definition and no synonyms**.
- OMIM phenotype: **621344** (DURSUN-OZGUL NEURODEVELOPMENTAL SYNDROME; DONDS); equivalent per MONDO xref.
- MedGen: **C... / CUI 1896188** (MEDGEN:1896188).
- UMLS: **C6065959**.
- Gene OMIM: 614964 (ELFN1).
- Orphanet / ICD-10 / ICD-11 / MeSH disease-specific codes: **not retrieved** — no Orphanet xref is present in the MONDO record, and I could not confirm an ICD or MeSH disease code. (The Dore paper is MeSH-indexed under the general terms *Epilepsy*, *Neurodevelopmental Disorders*, and *Nerve Tissue Proteins/deficiency/genetics*, per Europe PMC — these are not disease-specific codes for DONDS.)

**Synonyms / alternative names:** "ELFN1 deficiency"; "ELFN1-related neurodevelopmental disorder with epilepsy"; "developmental and epileptic encephalopathy with joint laxity (ELFN1-related)" are used in the literature (Dore et al., 2025; Dursun et al., 2021). The template's "not recorded" is consistent with the empty MONDO synonym field.

**Data provenance:** Aggregated disease-level knowledge derived from individual patient reports (n=3 in 2021; 8 new + 6 previously reported = **14 total individuals** in 2025) combined with model-organism and in vitro mechanistic data. This is not an EHR-derived or registry-derived entity; it is a case-series–defined Mendelian disorder.

---

## 2. Etiology

**Primary cause (genetic).** Biallelic (homozygous) loss-of-function variants in **ELFN1**. All affected individuals reported to date are **homozygous**, consistent with autosomal recessive inheritance; in the index family parents and three healthy siblings were heterozygous carriers (Dursun et al., 2021, PMID 34509675). The 2025 cohort comprised *"8 newly identified individuals from 5 unrelated families, all carrying homozygous ELFN1 variants, including frameshift and in-frame deletions"* (Dore et al., 2025, PMID 40576023).

**Genetic risk factors.** The disorder is monogenic; the causal variants are themselves the risk factor. **Consanguinity** is a major contributor — the index family was consanguineous, and homozygosity for rare variants is typical of recessive disease in consanguineous or founder settings. No susceptibility loci or modifier genes have been established for DONDS (not reported). ELFN1 is also implicated as a **susceptibility/association gene** for common neuropsychiatric traits (ADHD, epilepsy, restless legs, PTSD) through the Elfn1–mGluR7 axis, but those are distinct from the recessive Mendelian disease (reviewed in the Elfn1–mGluR7 literature; Frontiers in Neural Circuits 2021).

**Environmental risk factors / protective factors / gene–environment interactions.** **Not reported.** No environmental, lifestyle, infectious, or dietary risk or protective factors have been described for this Mendelian disorder; no gene–environment interaction data exist. (Mechanistically, Elfn1-dependent synapses are recruited by *high-frequency activity*, so sensory stimulation can trigger seizures in the mouse model — see §6 — but this is a disease-mechanism feature, not an environmental risk factor in the epidemiological sense.)

---

## 3. Phenotypes

**Important caveat:** Because the 2025 full text was inaccessible, I cannot give reliable per-phenotype frequencies across the 14-patient cohort. The counts below are limited to what appears in the abstracts and the 2021 index report. I have **not retrieved verified HPO term IDs** (the Monarch/HPO API was blocked), so HPO identifiers are **not supplied** rather than guessed; phenotype labels are given so a curator can map them.

**Core phenotype domains (all from Dore et al. 2025 abstract, PMID 40576023, unless noted):**

| Phenotype | Characteristics | Evidence |
|---|---|---|
| **Developmental delay / intellectual disability** | "Varying degrees"; onset in infancy/early childhood; severity variable | Dore 2025; Dursun 2021 |
| **Epilepsy / seizures** | Present in **12 of the described patients, including all patients with biallelic ELFN1 deletions** (per secondary summaries of the 2025 paper); the index family had developmental and **epileptic encephalopathy** (severe, early-onset) | Dursun 2021 (PMID 34509675); Dore 2025 |
| **Movement disorders** | Named as a core domain; specific subtypes (e.g., dystonia, ataxia, stereotypies) not retrievable from abstract | Dore 2025 |
| **Joint laxity / hypermobility** | "Most striking feature," noted in infancy in all 3 index siblings | Dursun 2021 |
| **Autistic features / behavioral problems** | Autistic features (2021); ADHD, autism, self-injurious behavior reported in the cohort (per secondary summary) | Dursun 2021; Dore 2025 |
| **Pyramidal signs** | Reported in index siblings | Dursun 2021 |
| **Dysmorphic features** | Present in index siblings; specific features not retrieved | Dursun 2021 |

**Phenotype types:** neurodevelopmental/cognitive (DD/ID), neurological signs (seizures, pyramidal signs, movement abnormalities), behavioral (autism, ADHD-like, self-injury), musculoskeletal/connective-tissue (joint laxity), and morphological (dysmorphism). **Laboratory abnormalities:** none specific reported.

**Age of onset:** neonatal–infantile to early childhood (joint laxity noted in infancy; epileptic encephalopathy early-onset). **Progression:** encephalopathic/epileptic course in the most severe (index) family; overall severity described as variable ("varying degrees"). **Quality-of-life data:** none formally measured (no EQ-5D/SF-36/PROMIS studies exist for this ultra-rare disease).

**HPO mapping (labels only; IDs to be verified by curator):** intellectual disability; global developmental delay; seizure/epileptic encephalopathy; abnormal involuntary movements; joint hypermobility; autistic behavior; attention deficit hyperactivity disorder; self-injurious behavior; hyperreflexia/pyramidal signs; facial dysmorphism. *(HPO identifiers were not retrievable this session.)*

---

## 4. Genetic / Molecular Information

**Causal gene.** **ELFN1** (`HGNC:33154`; NCBI Gene 392617; Ensembl **ENSG00000225968**; UniProt **P0C7U0**; gene OMIM 614964). Protein also named "protein phosphatase 1 regulatory subunit 28" (**PPP1R28**) (UniProt P0C7U0). Chromosome **7** (band 7p22 per the disease literature; precise Ensembl coordinates/band not retrievable this session as Ensembl REST was blocked).

**Pathogenic variants reported (verified this session):**
- **c.42_49delGGCCGCCA; p.(Ala15Profs*241)** — homozygous frameshift in the **signal-peptide region**; index family of 3 siblings; segregated recessively (homozygous in affected, heterozygous in unaffected parents and 3 healthy sibs). Variant type: **frameshift / loss of function** (Dursun et al., 2021, PMID 34509675).
- **p.Pro50His (c.149C>A; P50H)** — classified **likely pathogenic** for DONDS in UniProt's disease-variant annotation (originally reported as a missense VUS in an intellectual-disability cohort, then reclassified in the disease context). **Missense** (UniProt P0C7U0; Dore et al., 2025).
- **Val159 deletion (in-frame, p.Val159del-type)** — classified **uncertain significance** in UniProt's DONDS annotation. **In-frame deletion** (UniProt P0C7U0).
- The 2025 cohort additionally includes further **homozygous frameshift and in-frame deletion** variants across 5 families; the complete table (HGVS, per family, NM_ transcript) is in the full text, which I could not access. ClinVar Miner lists **6 variants** submitted for "Dursun-Ozgul neurodevelopmental syndrome" (ClinVar Miner, variants-by-condition page).

**Variant classification (ACMG/AMP):** reported variants range from pathogenic/likely pathogenic (frameshift, missense p.Pro50His) to VUS (in-frame Val159del) (UniProt P0C7U0; ClinVar). **Allele frequency:** all are rare/private; population frequency in gnomAD not retrieved this session, but consistent with ultra-rare recessive alleles.

**Functional consequence:** **loss of function.** Mechanistically the variants *"disrupt ELFN1 protein trafficking to the cell surface, resulting in loss of function"* (Dore et al., 2025, PMID 40576023); the signal-peptide frameshift additionally abolishes/severely reduces ELFN1 expression (reduced expression in patient fibroblasts, per secondary summaries). This is a **loss-of-function/haploinsufficiency-type** mechanism manifesting only in the biallelic state.

**Somatic vs germline:** all variants are **germline**, inherited recessively.

**Modifier genes / epigenetics / chromosomal abnormalities:** none reported for DONDS. No methylation signature, no large structural/chromosomal abnormality described (the disease is caused by small intragenic variants, not CNVs/aneuploidy, in reported cases).

**Protein architecture (UniProt P0C7U0, retrieved this session):** 828-aa **single-pass type I membrane protein**: signal peptide 1–27; extracellular region 28–418 containing **leucine-rich repeats (LRR 1–5 at ~61–178, LRR6 ~318–342), an LRRCT cap (190–252), and a fibronectin type-III domain (312–399; Pfam Fn3_ELFN PF22986)**; transmembrane helix 419–439; cytoplasmic tail 440–828 (which contains the PP1-interacting activity). N-glycosylation at N59/N85/N90/N122/N210/N376; phosphoserines S461, S645. The cytoplasmic domain inhibits protein phosphatase 1 (interacts with PPP1CA).

**GO annotations (from UniProt P0C7U0, with GO IDs — verified this session):**
- Cellular component: `GO:0060076 (excitatory synapse)`, `GO:0098839 (postsynaptic density membrane)`, `GO:0005886 (plasma membrane)`, `GO:0030424 (axon)`, `GO:0030425 (dendrite)`, `GO:0016020 (membrane)`.
- Molecular function: `GO:0038023 (signaling receptor activity)`.
- Biological process: `GO:0050808 (synapse organization)`, `GO:0099560 (synaptic membrane adhesion)`, `GO:0007268 (chemical synaptic transmission)`, `GO:0045184 (establishment of protein localization)`.

---

## 5. Environmental Information

**Not applicable / not reported.** DONDS is a monogenic recessive disorder with no established environmental, lifestyle, toxic, occupational, or infectious contributors. No CTD, NHANES, or exposure-database associations specific to the disease were found. (The only environment-adjacent feature is mechanistic: sensory/high-frequency stimulation triggers seizures in Elfn1-null mice — see §6.)

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain (initiating lesion → clinical manifestation)

1. **Biallelic loss-of-function variant in ELFN1** (frameshift, in-frame deletion, or trafficking-disrupting missense) → **loss of functional cell-surface ELFN1 protein**. *Demonstrated:* variants *"disrupt ELFN1 protein trafficking to the cell surface, resulting in loss of function"* (Dore et al., 2025, PMID 40576023); signal-peptide frameshift severely reduces expression (patient fibroblasts).
2. Loss of surface ELFN1 on the **postsynaptic membrane of somatostatin-expressing (O-LM–type) interneurons** → **failure to recruit/retain presynaptic group III metabotropic glutamate receptor mGluR7 (and GluK2-containing kainate receptors) in trans** at excitatory (pyramidal→interneuron) synapses. *Demonstrated in mouse:* *"a transinteraction of Elfn1 and mGluR7 controls targeted interneuron synapse development"* (Tomioka et al., 2014, Nat Commun, PMID 25047565); ELFN1 is a selective trans-synaptic allosteric modulator of group III mGluRs (Dunn et al., 2018, PNAS, PMID 29686062); Elfn1 deletion removes mGluR7 and GluK2-KARs from the synapse (Stachniak et al., 2023, J Neurosci, PMID 37709538).
3. Loss of ELFN1-induced **constitutive (glutamate-independent) activation of mGluR7** → **loss of tonic suppression of presynaptic glutamate release / loss of the normal low initial release probability** at pyramidal→SST-interneuron synapses. *Demonstrated:* Elfn1 produces glutamate-independent activation of mGluR7 via presynaptic clustering, "establishing a tonic low release probability" (Stachniak et al., 2019, J Neurosci, PMID 30940718); Elfn1 is "a constitutive regulator of presynaptic release probability" (Stachniak et al., 2021, J Neurosci, PMID 34380763).
4. Altered release probability → **impaired frequency-dependent (facilitating) recruitment of somatostatin interneurons**, which normally require high-frequency input to engage feedback inhibition → **disinhibition of principal (excitatory) neurons / defective dendritic feedback inhibition**. *Demonstrated:* loss of these components "contributes to a decrease in sensory adaptation" and SST interneurons fail to be recruited appropriately (Stachniak 2019/2023).
5. Circuit-level excitation/inhibition imbalance in hippocampal and cortical microcircuits → **network hyperexcitability** → **seizures**; concurrent dysregulation of SST-interneuron, dopaminergic, and habenular circuits → **hyperactivity/ADHD-like behavior and motor abnormalities**. *Demonstrated in mouse:* Elfn1 loss causes **hyperactivity and sensory-triggered (audiogenic/absence-type) seizures** (Tomioka et al., 2014, PMID 25047565); reviewed links to ADHD/epilepsy (Frontiers in Neural Circuits, 2021).
6. In humans, the same disruption during brain development → **developmental delay/intellectual disability, epilepsy, movement disorders, autistic/behavioral features** (Dore et al., 2025, PMID 40576023). *Branch:* biallelic **deletions** appear to associate with the fully penetrant epilepsy end of the spectrum (all deletion patients had seizures, per secondary summary), suggesting a genotype–severity relationship (inferred; needs full-text confirmation).

The **joint laxity/connective-tissue** branch (prominent in the index family) is mechanistically less defined; a 2024 study characterized ELFN1 as an extracellular-matrix–associated protein (ScienceDirect, S0024320524004909), which may connect ELFN1 loss to a connective-tissue phenotype, but this causal link is **inferred, not demonstrated**.

### Supporting detail
- **Molecular pathway:** trans-synaptic **group III metabotropic glutamate receptor (mGluR4/6/7/8) signaling**, principally **mGluR7**, which couples to Gi/o and suppresses cAMP/adenylyl cyclase and presynaptic glutamate release (Dunn et al., 2018, PMID 29686062). Also **protein phosphatase 1 (PP1) inhibition** via the ELFN1 cytoplasmic tail (UniProt P0C7U0; ELFN1 = PPP1R28).
- **Cellular processes:** synapse organization/`GO:0050808`, synaptic adhesion/`GO:0099560`, target-specific synapse formation, presynaptic release regulation, feedback/feedforward inhibition.
- **Protein dysfunction:** loss of function via failed surface trafficking (not aggregation/gain-of-function).
- **Cell types involved:** somatostatin-expressing GABAergic interneurons, specifically **oriens–lacunosum-moleculare (O-LM) interneurons** in hippocampal CA1 stratum oriens and dentate gyrus hilus; VIP interneurons (Prox1-regulated Elfn1, Stachniak 2021, PMID 34380763); glutamatergic pyramidal cells as the presynaptic partner. *(Cell Ontology IDs not retrieved; "somatostatin-expressing interneuron" should be mapped by a curator.)*
- **Metabolic/immune/metabolomic/proteomic/single-cell/spatial data:** none specific to the human disease reported (not applicable).

---

## 7. Anatomical Structures Affected

- **Organ/system level:** central nervous system — primary. Body system: **nervous system** (cognitive, epileptic, motor domains). Musculoskeletal/connective tissue secondarily involved (joint laxity). No consistent primary involvement of other organs reported.
- **Brain regions (from ELFN1 localization studies):** **hippocampus** (CA1 **stratum oriens**, dentate gyrus **hilus**), cortex; ELFN1 also localizes to axons of the lateral interpeduncular nucleus and substantia nigra pars compacta (ResearchGate figure from Tomioka-lineage work) and habenular circuits (Frontiers in Neural Circuits, 2021). *(UBERON/NeuroNames IDs not retrieved this session.)*
- **Tissue/cell level:** nervous tissue; **GABAergic somatostatin interneurons** (postsynaptic ELFN1) and **glutamatergic pyramidal neurons** (presynaptic mGluR7).
- **Subcellular level (GO cellular component, from UniProt):** `GO:0060076 (excitatory synapse)`, `GO:0098839 (postsynaptic density membrane)`, `GO:0005886 (plasma membrane)`, dendrite `GO:0030425`, axon `GO:0030424`.
- **Lateralization:** not specifically characterized; CNS involvement is presumed bilateral/generalized.

---

## 8. Temporal Development

- **Onset:** congenital-to-infantile neurodevelopmental presentation; **joint laxity in infancy** and **early-onset epileptic encephalopathy** in the most severe (index) family (Dursun et al., 2021, PMID 34509675). Age range of the combined cohort spans roughly infancy to early adulthood (secondary summary: 10 months–21 years).
- **Progression/course:** chronic, lifelong neurodevelopmental disorder; severity "varying" across individuals (Dore et al., 2025). In the index family the course was an **epileptic encephalopathy** (severe). No defined staging system exists.
- **Remission / critical periods:** not characterized. Mechanistically, Elfn1-dependent interneuron synapse formation occurs during **postnatal development** ("Elfn1 protein increases during postnatal development"; Tomioka et al., 2014, PMID 25047565), implying an early developmental window — but no clinical intervention-window data exist.

---

## 9. Inheritance and Population

- **Inheritance:** **autosomal recessive** (`has_material_basis_in_germline_mutation_in` ELFN1, per the MONDO record; all reported patients homozygous; carrier parents unaffected — Dursun et al., 2021, PMID 34509675; Dore et al., 2025, PMID 40576023). Genomics England PanelApp rates ELFN1 **green (confirmed)** for intellectual disability and for genetic/early-onset epilepsy under **biallelic** inheritance.
- **Penetrance/expressivity:** appears high/complete in the biallelic state but with **variable expressivity** ("varying degrees" of DD/ID; variable seizure presence, possibly genotype-dependent — deletions more consistently epileptic). Formal penetrance estimates: not available.
- **Consanguinity:** a key contributor (index family consanguineous; homozygous variants across unrelated families suggest consanguineous/founder backgrounds).
- **Epidemiology:** **ultra-rare.** Only ~14 individuals from ≤11 families reported worldwide to date (3 in 2021 + 8 new + 6 previously reported in 2025). No prevalence/incidence estimate, no Orphanet prevalence class, retrieved. **Not available.**
- **Anticipation / germline mosaicism / founder effects / carrier frequency:** none reported; carrier frequency not estimated (gnomAD figures not retrieved).
- **Demographics / geography:** reported families include Turkish (index family) and additional unrelated families of unspecified ancestry; no established ethnic predilection beyond consanguineous-population enrichment. **Sex ratio:** autosomal recessive — expected 1:1; not formally reported. (Note: the first search flagged a Turkish-vs-Pakistani ancestry discrepancy for the index family across aggregators; the original paper is Turkish [Hacettepe University authors].)

---

## 10. Diagnostics

- **Primary diagnostic modality: genetic testing.** Diagnosis rests on identifying **biallelic (homozygous) pathogenic ELFN1 variants**, typically via **exome or genome sequencing** (how all reported cases were ascertained; Dore et al., 2025, PMID 40576023). ELFN1 is included on **epilepsy and intellectual-disability gene panels** (Genomics England PanelApp, biallelic). Single-gene testing/targeted variant confirmation and segregation (parental carrier testing) support classification (Dursun et al., 2021). Chromosomal microarray/karyotype/FISH are not expected to detect the small intragenic variants reported.
- **Functional/confirmatory assays (research):** reduced ELFN1 expression in patient-derived fibroblasts and cell-surface trafficking assays were used to establish pathogenicity (Dore et al., 2025); these are research tools, not routine clinical tests.
- **Supportive clinical workup:** **EEG** (to characterize epilepsy/epileptic encephalopathy), **brain MRI** (findings not retrievable from accessible sources), developmental/neuropsychological assessment. Specific biomarkers, imaging signatures, or laboratory abnormalities: **none established.**
- **Clinical criteria / differential diagnosis:** no formal diagnostic criteria. Differential includes other autosomal-recessive developmental and epileptic encephalopathies and syndromic intellectual-disability disorders with joint laxity; distinction is molecular (ELFN1 genotype).
- **Screening:** no newborn or population screening; **carrier/cascade screening** within affected consanguineous families is appropriate once a familial variant is known.

---

## 11. Outcome / Prognosis

- Prognosis is defined by a **chronic, lifelong neurodevelopmental disability** with variable severity. The severe end (index family) is a **developmental and epileptic encephalopathy** (Dursun et al., 2021, PMID 34509675); milder presentations with intellectual disability also occur (Dore et al., 2025, PMID 40576023).
- **Survival/mortality, life expectancy, disability outcomes, quality-of-life measures, recovery potential, prognostic biomarkers:** **not reported / not available** — the cohort is too small and too recently described for survival or outcome statistics. No disease-specific mortality or QoL data exist.
- **Prognostic factors (tentative, inferred):** biallelic **deletion** genotype may associate with more consistent epilepsy; this needs full-text confirmation.

---

## 12. Treatment

- **No disease-specific or disease-modifying therapy exists.** Management is **symptomatic and supportive**:
  - **Antiseizure/antiepileptic medications** for epilepsy (drug choice per seizure type; no ELFN1-specific regimen reported).
  - **Developmental/rehabilitative care** — physical, occupational, and speech therapy; special education for DD/ID; behavioral interventions for autism/ADHD/self-injury.
  - **Management of joint laxity** (physiotherapy, orthopedic surveillance) in affected individuals.
- **Advanced/targeted/experimental therapeutics:** none approved or in trials for DONDS (no ClinicalTrials.gov entries identified). A **mechanistically rational future target** is the **mGluR7 axis**: a 2025 study tested mGlu7 allosteric modulators in the context of ELFN1 (Lei et al., 2025, ACS Chem Neurosci, PMID 40689847), making group III mGluR pharmacology a plausible research direction — but this is **preclinical and not a treatment**.
- **Pharmacogenomics, surgery, immunotherapy, gene/cell/RNA therapy:** not applicable/not reported.
- **Treatment outcomes / response rates / adverse events:** not reported.
- *(NCIT intervention terms not retrieved this session; interventions are generic antiseizure therapy and neurodevelopmental rehabilitation.)*

---

## 13. Prevention

- **No primary prevention** (monogenic disorder). The relevant preventive measures are **reproductive/genetic**:
  - **Genetic counseling** for recessive 25% recurrence risk in carrier couples; especially relevant in **consanguineous families**.
  - **Carrier (cascade) testing** of relatives once a familial ELFN1 variant is identified.
  - **Prenatal diagnosis / preimplantation genetic testing (PGT-M)** feasible for families with known biallelic variants.
- **Secondary/tertiary prevention:** early identification and management of seizures and developmental needs; monitoring for complications (e.g., injury from seizures or self-injurious behavior). No immunization, public-health, or environmental intervention applies.

---

## 14. Other Species / Natural Disease

- **Orthologs:** mouse **Elfn1** and zebrafish **elfn1** are functional orthologs used to model the disease (Tomioka et al., 2014, PMID 25047565; Dore et al., 2025, PMID 40576023; zebrafish record ZFIN ZDB-PUB-250628-2). Precise MGI/ZFIN/NCBI gene IDs for the orthologs were **not retrievable** this session (MGI and NCBI were blocked). UniProt confirms a mouse ortholog exists but did not expose its ID.
- **Natural/spontaneous disease in other species (companion animals, wildlife), zoonotic potential, cross-species transmission:** **not applicable** — this is a human Mendelian disorder; no naturally occurring animal disease (OMIA) is described.
- **Evolutionary conservation:** the Elfn1–mGluR7 trans-synaptic mechanism is conserved across mammals and studied comparatively (e.g., Elfn1/Cbln4 expression in SST cells across turtle and songbird; Keijser & Sprekeler, 2023, Front Neural Circuits, PMID 37215503), indicating deep conservation of the interneuron-targeting mechanism.

---

## 15. Model Organisms

- **Mouse (Elfn1 knockout, Elfn1 −/−):** the principal model. Phenotype: **hyperactivity and sensory-triggered seizures**, impaired recruitment of mGluR7 to SST-interneuron synapses, and altered presynaptic plasticity (Tomioka et al., 2014, Nat Commun, PMID 25047565). Additional electrophysiology established Elfn1 as a constitutive regulator of presynaptic release probability and of frequency-dependent SST-interneuron recruitment (Stachniak et al., 2019, PMID 30940718; 2021, PMID 34380763; 2023, PMID 37709538). Secondary summaries of Dore 2025 add **subtle motor abnormalities, reduced thigmotaxis, and ADHD-like hyperactivity**. The mouse **recapitulates the epilepsy and hyperactivity/behavioral** aspects of the human disorder well.
- **Zebrafish (elfn1):** used in Dore et al., 2025 to model Elfn1 loss, demonstrating **motor activity abnormalities and seizure-related phenotypes** (ZFIN ZDB-PUB-250628-2; Dore et al., 2025, PMID 40576023). The exact allele/knockdown and quantitative phenotypes are in the full text, which I could not access.
- **In vitro/cellular models:** patient-derived **primary fibroblasts** (showing reduced ELFN1 expression) and **heterologous cell-surface trafficking assays** demonstrating the loss-of-function mechanism (Dore et al., 2025). HEK/neuronal co-culture systems were used in the foundational mGluR7 trans-synaptic work (Tomioka 2014; Dunn 2018, PMID 29686062; Stachniak series).
- **Model limitations:** mouse/zebrafish capture seizures and motor/behavioral phenotypes but cannot fully model human intellectual disability, language, or the dysmorphism/joint-laxity components; the joint-laxity phenotype in particular is not reported to be recapitulated.
- **Databases:** MGI (mouse Elfn1), ZFIN (zebrafish elfn1, record ZDB-PUB-250628-2) — specific accession IDs not retrieved this session.

---

## Key References (retrieved/verified this session)

1. **Dore R, Chang CT, Declève A, … Martemyanov KA, Maroofian R.** ELFN1 deficiency: The mechanistic basis and phenotypic spectrum of a neurodevelopmental disorder with epilepsy. *Genet Med.* 2025 Sep;27(9):101506. PMID **40576023**; PMCID PMC12260708; DOI 10.1016/j.gim.2025.101506. [gimjournal.org](https://www.gimjournal.org/article/S1098-3600(25)00153-4/fulltext) *(abstract retrieved; full text not accessible — not open access)*
2. **Dursun A, Yalnizoglu D, Yilmaz DY, Oguz KK, Gülbakan B, Koşukcu C, Akar HT, Kahraman AB, Acar NV, Günbey C, Yildiz Y, Özgül RK.** Biallelic mutations in ELFN1 gene associated with developmental and epileptic encephalopathy and joint laxity. *Eur J Med Genet.* 2021 Nov;64(11):104340. PMID **34509675** (from Europe PMC metadata, moderate confidence); DOI 10.1016/j.ejmg.2021.104340. [ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/S1769721221002068)
3. **Tomioka NH, … Aruga J.** Elfn1 recruits presynaptic mGluR7 in trans and its loss results in seizures. *Nat Commun.* 2014;5:5501. PMID **25047565**; DOI 10.1038/ncomms5501. [nature.com](https://www.nature.com/articles/ncomms5501)
4. **Dunn HA, Patil DN, Cao Y, Orlandi C, Martemyanov KA.** Synaptic adhesion protein ELFN1 is a selective allosteric modulator of group III metabotropic glutamate receptors in trans. *PNAS.* 2018;115:5022–5027. PMID **29686062**; DOI 10.1073/pnas.1722498115. [pnas.org](https://www.pnas.org/doi/pdf/10.1073/pnas.1722498115)
5. **Stachniak TJ, et al.** Elfn1-Induced Constitutive Activation of mGluR7 Determines Frequency-Dependent Recruitment of Somatostatin Interneurons. *J Neurosci.* 2019. PMID **30940718**. [pmc](https://pmc.ncbi.nlm.nih.gov/articles/PMC6554623/)
6. **Stachniak TJ, et al.** *J Neurosci.* 2021;41(39):8150–8162. PMID **34380763**; PMCID PMC8482865; DOI 10.1523/JNEUROSCI.1021-21.2021.
7. **Stachniak TJ, et al.** *J Neurosci.* 2023. PMID **37709538**; PMCID PMC10601374; DOI 10.1523/JNEUROSCI.1461-22.2023.
8. **Lei et al.** mGlu7 allosteric modulators in the context of ELFN1. *ACS Chem Neurosci.* 2025. PMID **40689847**; PMCID PMC12333015; DOI 10.1021/acschemneuro.5c00174.
9. **UniProt P0C7U0** (ELFN1_HUMAN) — protein domains, subcellular localization, GO terms, DONDS disease variants. [EBI Proteins API]
10. **MONDO:0979898** — Dursun-Ozgul neurodevelopmental syndrome; xrefs OMIM:621344, MEDGEN:1896188, UMLS:C6065959. [EBI OLS4]
11. OMIM [#621344](https://omim.org/entry/621344) (phenotype) and [*614964](https://omim.org/entry/614964) (gene); [GeneCards ELFN1](https://www.genecards.org/card/ELFN1); [Genomics England PanelApp ELFN1](https://nhsgms-panelapp.genomicsengland.co.uk/entities/ELFN1); [ClinVar Miner](https://www.clinvarminer.org/variants-by-condition/Dursun-Ozgul%20neurodevelopmental%20syndrome); [ZFIN ZDB-PUB-250628-2](https://zfin.org/ZDB-PUB-250628-2). *(Abstract/aggregator-level only; OMIM/NCBI/ZFIN full pages were blocked by the proxy this session.)*

---

### Summary of data gaps (could not be retrieved this session)
- Full-text per-patient phenotype frequencies, complete variant table (HGVS/transcript/ACMG per family), and MRI/EEG specifics from Dore et al. 2025 (paper not open-access; publisher/PMC/Europe PMC HTML hosts proxy-blocked).
- Verified **HPO term IDs** (Monarch API blocked), **CL** cell-type IDs, **UBERON** anatomy IDs, and **Ensembl coordinates/cytogenetic band** (Ensembl REST blocked) — labels given for curator mapping.
- gnomAD carrier/allele-frequency and constraint metrics; Orphanet/ICD/MeSH disease-specific codes (no Orphanet xref in MONDO; none confirmed).
- MGI/ZFIN ortholog accession IDs and the quantitative zebrafish phenotype.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 21 |
| Resolved | 17 |
| Unresolved (possible confabulation) | 4 |
| Unverifiable | 0 |
| Quoted claims checked | 2 |
| Quoted claims found in source | 1 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 17 |
| On topic | 4 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1016/j.ejmg.2021.104340` (2 mentions) - Identifier did not resolve to a record
- `DOI:10.1016/j.gim.2025.101506` (2 mentions) - Identifier did not resolve to a record
- `DOI:10.1038/ncomms5501` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1523/JNEUROSCI.1021-21.2021` (1 mention) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:30940718` *(abstract only)*: "establishing a tonic low release probability"
  - closest text in source: "The resulting tonic suppression of synaptic release probability deviates from canonical autoreceptor function"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 16 |
| Resolved | 12 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 11 |
| Terms named correctly | 11 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `MEDGEN:1896188` (2 mentions), reported as "C... / CUI 1896188"
- `OMIM:621344` (1 mention)
- `UMLS:C6065959` (1 mention)

12 of 16 terms resolved to a current term; the rest could not be looked up either way.