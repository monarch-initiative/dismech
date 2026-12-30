---
provider: claude_code
model: claude-fable-5, claude-haiku-5-5
cached: false
start_time: '2026-12-29T18:34:29.215553'
end_time: '2026-12-29T18:41:18.983574'
duration_seconds: 409.77
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Autosomal Recessive Nonsyndromic Hearing Loss 117
  mondo_id: MONDO:0030905
  category: Mendelian
  causal_genes: CLRN2
  omim_id: OMIM:619174
  synonyms: DFNB117; deafness, autosomal recessive 117; CLRN2-related nonsyndromic
    hearing loss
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
  - claude-fable-5
  - claude-haiku-5-5
  web_search_requests: 11
  num_turns: 18
  total_cost_usd: 2.9523187999999996
  session_id: b9da26fb-bf8a-4181-a00d-5cf9847ecf5b
  stop_reason: end_turn
  tool_calls: 59
  retrieval_calls: 59
  assistant_text_blocks: 3
fell_back: true
requested_provider: falcon
provider_attempts:
- provider: falcon
  succeeded: false
  error_type: ProviderAuthError
  status_code: 403
  remedy: the API key is missing, invalid, or lacks access to this endpoint
  retryable: false
- provider: claude_code
  succeeded: true
citation_count: 18
reference_validation:
  total_references: 9
  verified: 9
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 12
  quotes_valid: 12
  relevance_assessed: 9
  on_topic: 7
  validator_version: 0.8.0
term_validation:
  total_terms: 36
  verified: 31
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 28
  labels_matching: 28
  not_configured: 4
  not_configured_terms:
  - OMIM:619174
  - DOID:0070671
  - ORPHA:90636
  - MGI:3646230
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Autosomal Recessive Nonsyndromic Hearing Loss 117
- **MONDO ID:** MONDO:0030905 (if available)
- **Causal gene(s):** CLRN2
- **OMIM:** OMIM:619174
- **Synonyms:** DFNB117; deafness, autosomal recessive 117; CLRN2-related nonsyndromic hearing loss
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Autosomal Recessive Nonsyndromic Hearing Loss 117** covering all of the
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

I'll research CLRN2-related autosomal recessive nonsyndromic hearing loss (DFNB117). Let me load my search tool and start retrieving sources.

Excellent detail retrieved. Now I need to verify ontology term IDs (I'll only cite looked-up CURIEs), the Orphanet classification, and background epidemiology for nonsyndromic hearing loss.

All research retrieved. I now have the three primary papers (discovery, mouse model, gene therapy), gene identifiers, verified ontology terms, and epidemiological context. Writing the comprehensive report.

# Disease Characteristics Research Report: Autosomal Recessive Nonsyndromic Hearing Loss 117 (DFNB117; CLRN2-related)

**Scope note:** This report covers MONDO:0030905 (hearing loss, autosomal recessive 117), OMIM #619174, caused by biallelic variants in **CLRN2** (clarin 2; HGNC:33939). This is an ultra-rare, recently described (2021) Mendelian deafness locus with essentially one published human family plus strong animal-model literature; many template sections therefore have limited or no disease-specific data, and this is stated explicitly where it applies. A small number of details below (flagged inline) derive from machine-generated summaries of the full-text papers rather than verbatim text I read, and should be verified against the PDFs before database entry.

---

## 1. Disease Information

**Overview.** Autosomal recessive nonsyndromic hearing loss 117 (DFNB117) is a Mendelian, non-syndromic sensorineural hearing loss caused by biallelic loss-of-function variants in **CLRN2**, encoding the tetraspan membrane protein clarin 2. The disease was established by Vona et al. (2021), who studied "an extended consanguineous family with pre-lingual, moderate-to-profound autosomal recessive sensorineural hearing loss" of Iranian (Lurs) ancestry and concluded the work would "identify CLRN2 as a new deafness gene, which will impact future diagnosis and treatment for deaf patients" (Hum Genet 140:915–931; [PMID 33496845](https://pubmed.ncbi.nlm.nih.gov/33496845/); open access at [PMC8099798](https://pmc.ncbi.nlm.nih.gov/articles/PMC8099798); DOI [10.1007/s00439-020-02254-z](https://link.springer.com/article/10.1007/s00439-020-02254-z)). Hearing loss is the sole clinical feature; vision and balance are unaffected.

**Identifiers (all retrieved this session):**
- MONDO:0030905 (hearing loss, autosomal recessive 117) — label confirmed by direct OLS fetch; synonyms include "deafness, autosomal recessive 117" and "DFNB117"
- OMIM: #619174 (phenotype); gene MIM 618988 (CLRN2); mapped to 4p15.32, mapping key 3 (molecular basis known), autosomal recessive (per OMIM gene–phenotype tables mirrored in search results; [MGI disease page](https://www.informatics.jax.org/disease/OMIM:619174))
- Disease Ontology: DOID:0070671 (autosomal recessive nonsyndromic deafness 117), per the [MGI disease page](https://www.informatics.jax.org/disease/OMIM:619174)
- Orphanet: no DFNB117-specific entry was retrieved; the condition falls within the Orphanet group "Autosomal recessive non-syndromic sensorineural deafness type DFNB" (ORPHA:90636, ICD-10 H90.3, per an [Orphanet data mirror](https://iegext02.helmholtz-munich.de/phenodis/disease/show/7118))
- ICD-10: H90.3 (bilateral sensorineural hearing loss) via the ORPHA:90636 group entry
- Gene: CLRN2 — HGNC:33939 (clarin 2); NCBI Gene 645104; Ensembl ENSG00000249581; UniProt A0PK11 (per [NCBI GTR](https://ncbi.nlm.nih.gov/gtr/genes/645104), [GeneGlobe](https://geneglobe.qiagen.com/pf/knowledge/gene/ENSG00000249581), [Human Protein Atlas](https://www.proteinatlas.org/ENSG00000249581-CLRN2/summary/gene))

**Synonyms:** DFNB117; deafness, autosomal recessive 117; autosomal recessive nonsyndromic deafness 117; CLRN2-related nonsyndromic hearing loss.

**Data provenance:** All human clinical information is aggregated from the published literature (primarily one family in PMID 33496845), not from EHR-level patient data.

## 2. Etiology

**Causal factor.** Purely genetic: biallelic (homozygous) pathogenic variants in CLRN2. The founding report identified "a likely pathogenic missense variant in CLRN2 (c.494C>A, NM_001079827.2)" segregating with hearing loss in a consanguineous Iranian family ([PMID 33496845](https://pubmed.ncbi.nlm.nih.gov/33496845/)). The variant has a dual molecular effect: the missense change p.(Thr165Lys) at a highly conserved residue, plus aberrant splicing with intron 2 retention producing a premature stop, p.(Gly146Lysfs*26). The authors interpreted the net effect as a loss-of-function allele.

**Genetic risk factors.** Carrier (heterozygous) status for a pathogenic CLRN2 variant in both parents; consanguinity markedly increases risk of homozygosity (the index family was consanguineous). Heterozygous carriers in the family were unaffected ([PMC8099798](https://pmc.ncbi.nlm.nih.gov/articles/PMC8099798)). Of note for a possible milder/common-variant dimension: Dunbar et al. reported that common genetic variation at the human CLRN2 locus is associated with self-reported adult hearing difficulty in UK Biobank (EMBO Mol Med 2019; PMID 31448880; [PMC6728604](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6728604/)) — a susceptibility signal distinct from the Mendelian disease.

**Environmental risk/protective factors and gene–environment interactions.** None reported for DFNB117 specifically; no CTD or epidemiological data were retrieved. (General cochlear insults such as noise or ototoxic drugs would be expected to add to any sensorineural loss, but this is inference, not demonstrated for CLRN2.)

**Protective factors.** None reported. The gene-therapy work (Section 12) shows that restoring wild-type clarin-2 expression protects hearing in mice, implying residual/restored CLRN2 function is protective — a model-organism finding ([PMID 38243601](https://research.pasteur.fr/en/b/11QU)).

## 3. Phenotypes

The entire phenotype is auditory. From the index family (3 affected adults examined; details partly from a machine summary of [PMC8099798](https://pmc.ncbi.nlm.nih.gov/articles/PMC8099798) — verify against PDF):

| Phenotype | Details | Suggested HPO term |
|---|---|---|
| Sensorineural hearing loss | Core and only feature; "pre-lingual, moderate-to-profound autosomal recessive sensorineural hearing loss" (abstract, PMID 33496845) | HP:0000407 (Sensorineural hearing impairment) |
| Bilateral, symmetric loss | Both ears affected symmetrically; normal type-A tympanograms (middle ear normal) | HP:0008619 (Bilateral sensorineural hearing impairment) |
| Prelingual onset | Onset reported in early childhood (~2–3 years per full-text summary; the abstract says pre-lingual) | HP:0000399 (Prelingual sensorineural hearing impairment) |
| Moderate-to-profound severity | Speech recognition thresholds 75–80 dB in examined adults | HP:0012713 (Moderate hearing impairment); HP:0012714 (Severe hearing impairment); HP:0011476 (Profound sensorineural hearing impairment) |
| Downsloping/high-frequency-weighted audiogram | One affected individual had a downsloping audiogram; another slightly better high-frequency hearing (intrafamilial variability) | HP:0005101 (High-frequency hearing impairment) |
| Progression | Could not be determined in the human family (no serial audiograms; PMC8099798). Mouse data show clearly progressive loss (PMID 31448880), and Mendia et al. describe patients' phenotype as "post-lingual moderate to severe hearing loss" that is progressive ([PMID 38243601](https://research.pasteur.fr/en/b/11QU)) — see Section 8 on this onset discrepancy | HP:0000408 (Progressive sensorineural hearing impairment) — provisional |
| Normal vestibular function | "did not show signs of impaired balance" (full-text summary) | — |
| No visual impairment | "No other abnormalities, including potential vision deficit, were present" — explicitly distinguishing DFNB117 from CLRN1-related Usher syndrome type 3A | — |

Inheritance term: HP:0000007 (Autosomal recessive inheritance).

**Frequency among affected individuals:** with only one well-characterized family, hearing loss is 100% penetrant in reported homozygotes; frequencies for sub-features cannot be meaningfully estimated.

**Quality of life.** No DFNB117-specific QoL studies exist. Impact is that of prelingual/childhood bilateral moderate-to-profound hearing loss generally: speech and language development risk and communication disability if unmanaged (general ARNSHL context, [GeneReviews hereditary hearing loss overview](https://www.ncbi.nlm.nih.gov/books/NBK1434/); no disease-specific EQ-5D/SF-36 data retrieved).

## 4. Genetic/Molecular Information

**Causal gene.** CLRN2 (HGNC:33939), clarin 2; chromosome 4p15.32; NCBI Gene 645104; Ensembl ENSG00000249581; UniProt A0PK11. Encodes a 232-amino-acid (full-text summary figure) four-transmembrane-domain ("tetraspan") protein of the PMP-22/EMP/MP20/Claudin superfamily; paralogous to CLRN1 (~35% identity), whose variants cause Usher syndrome type 3A or nonsyndromic retinitis pigmentosa ([PMC8099798](https://pmc.ncbi.nlm.nih.gov/articles/PMC8099798); [GeneCards](https://www.genecards.org/card/CLRN2)).

**Pathogenic variant (the founding allele).**
- NM_001079827.2:c.494C>A, p.(Thr165Lys); homozygous in affected members of the Iranian family, identified within a 14.96-Mb homozygous interval at 4p15.32–p15.1 by homozygosity mapping + exome sequencing ([PMID 33496845](https://pubmed.ncbi.nlm.nih.gov/33496845/)).
- **Dual consequence:** missense substitution of a highly conserved threonine, **and** aberrant splicing with intron 2 retention generating p.(Gly146Lysfs*26) (premature stop after 26 aberrant residues). Minigene assays and RT-PCR/TA-cloning in patient samples indicated roughly 10–15% of transcripts carry the intron retention (full-text summary; verify in PDF). Net interpretation: loss-of-function allele.
- **Classification:** "likely pathogenic" in the abstract; ACMG criteria applied per the full-text summary were PM2, PP1_Strong, PP3 (summary-derived — verify). UniProt lists the variant as LP/P ([VAR_085237](https://web.expasy.org/variant_pages/VAR_085237.html)).
- **Population frequency:** absent from gnomAD, Greater Middle East Variome and Iranome; found in heterozygous state in 4 carriers among ~89,041 additional exomes/genomes screened (AF ≈ 2.24 × 10⁻⁵), with no homozygotes (full-text summary of PMC8099798). My searches did not surface a dedicated ClinVar variation accession for this variant; check ClinVar directly before database entry.
- **Origin:** germline in all reported cases; no somatic involvement (not applicable).

The Mendia et al. gene-therapy paper additionally tested constructs encoding CLRN2 T165K and G146Kfs*26 (and an 88:12 wild-type-like mix), reporting in its abstract that "mutated forms of CLRN2, identified in patients with post-lingual moderate to severe hearing loss, failed to prevent hearing loss" in the mouse model — in-vivo functional confirmation of pathogenicity ([PMID 38243601](https://pmc.ncbi.nlm.nih.gov/articles/PMC10928142)).

**Modifier genes, epigenetics, chromosomal abnormalities.** None reported for DFNB117. No structural variants are described; the disease is caused by a sequence-level variant.

## 5. Environmental Information

Not applicable as a cause: DFNB117 is monogenic. No environmental, lifestyle, or infectious contributors have been described for this disease in the retrieved literature; no CTD data were found.

## 6. Mechanism / Pathophysiology

**Causal chain (numbered; evidence class noted):**

1. Biallelic CLRN2 loss-of-function variants (e.g., c.494C>A) **lead to** reduced/absent functional clarin-2 protein — in the human allele via a combination of a destabilizing missense change (hypothesized by the authors to affect protein folding and membrane trafficking; Thr165 is also a conserved candidate phosphorylation site — hypothesis only) and partial intron-2-retaining transcripts encoding a truncated protein (human genetic + minigene evidence, [PMID 33496845](https://pubmed.ncbi.nlm.nih.gov/33496845/)).
2. Clarin-2 deficiency in cochlear hair cells **results in** failure to maintain the hair bundle: bundles form normally, but integrity is not sustained. Dunbar et al.: "clarin-2 is critical for maintaining normal bundle integrity and functioning" (mouse, [PMID 31448880 / PMC6728604](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6728604/)). In Clrn2^del629 mice at P28, bundle patterning is grossly normal but middle/short stereocilia rows are irregular and "many of the short row 'mechanotransducing' stereocilia are missing" (full-text summary of PMC8099798).
3. Loss of clarin-2 **abolishes/reduces mechanoelectrical transduction (MET)** in developing hair bundles, and **is followed by** selective, progressive loss of the transducing (short-row) stereocilia (mouse; Dunbar et al., PMC6728604). Whether stereocilia loss is downstream of the MET defect or a parallel structural effect "remains to be established" (Vona et al. discussion, summary-derived).
4. Hair-bundle/MET failure in inner and outer hair cells **results in** loss of cochlear amplification (reduced DPOAEs in mutant mice) and failed sound encoding; Clrn2-null mice additionally show impaired inner-hair-cell synaptic function (reduced resting capacitance and RRP exocytosis at P30) ([PMC10928142](https://pmc.ncbi.nlm.nih.gov/articles/PMC10928142)).
5. This **manifests as** elevated auditory thresholds progressing to severe–profound deafness: mouse ABR thresholds >80 dB SPL at 8–32 kHz (Clrn2^del629, P28–P32; PMC8099798 summary) and no detectable ABR by P30 in Clrn2⁻/⁻ (clarinet) mice (PMC10928142); in humans, moderate-to-profound sensorineural hearing loss (PMID 33496845).
6. Vestibular and retinal function are spared in humans and mice (no overt retinal deficits in clarinet mice; no vision/balance deficits in patients) — distinguishing CLRN2 disease from CLRN1/Usher 3A (PMID 31448880; PMID 33496845).

**Summary quote (abstract, Vona et al.):** "clarin 2, expressed in the inner ear hair cells, is essential for normal organization and maintenance of the auditory hair bundles."

**Molecular/cellular annotations:**
- Processes: GO:0007605 (sensory perception of sound); GO:0050910 (detection of mechanical stimulus involved in sensory perception of sound); GO:0060088 (auditory receptor cell stereocilium organization)
- Components: GO:0032420 (stereocilium); GO:0032421 (stereocilium bundle); GO:0005886 (plasma membrane) — clarin-2 is a tetraspan membrane protein; note that direct localization of endogenous clarin-2 in the inner ear "were unsuccessful" per Vona et al. (summary-derived), so subcellular placement in stereocilia is inferred
- Cell types: CL:0000589 (cochlear inner hair cell); CL:0000601 (cochlear outer hair cell); CL:4023120 (cochlea auditory hair cell). Mouse single-cell data at P1/P7: "Clrn2 transcripts are almost exclusively detectable only in inner and outer hair cell populations" (PMC8099798, summary-derived)

**Omics / advanced technologies.** Single-cell RNA-seq of mouse cochlea (above) is the main profiling evidence. No human transcriptomic, proteomic, metabolomic, or epigenomic disease data exist. No immune, metabolic, or inflammatory components are described.

## 7. Anatomical Structures Affected

- **Primary organ:** inner ear — UBERON:0001846 (internal ear); specifically the cochlea — UBERON:0001844 (cochlea) and its sensory epithelium, UBERON:0002227 (spiral organ of cochlea). No secondary organ involvement; the auditory system is the only system affected.
- **Cells:** CL:0000589 (cochlear inner hair cell), CL:0000601 (cochlear outer hair cell); both are affected in mouse models (Mendia et al. report stereocilia preservation in both IHC and OHC bundles after therapy, [PMC10928142](https://pmc.ncbi.nlm.nih.gov/articles/PMC10928142)).
- **Subcellular:** the stereocilium GO:0032420 (stereocilium) and hair bundle GO:0032421 (stereocilium bundle), with selective degeneration of the shortest, mechanotransducing stereocilia row (PMID 31448880); plasma membrane GO:0005886 (plasma membrane) as the protein's compartment.
- **Vestibular organs** (zebrafish expression highest in utricle, saccule, lagena — UBERON:0001853 (utricle of membranous labyrinth), UBERON:0001854 (saccule of membranous labyrinth); PMC8099798 summary) express the gene, yet human and mouse vestibular function is clinically spared.
- **Lateralization:** bilateral and symmetric (PMC8099798).

## 8. Temporal Development

- **Onset:** the index family was described as pre-lingual with onset in early childhood (~2–3 years, summary-derived; [PMID 33496845](https://pubmed.ncbi.nlm.nih.gov/33496845/)). Note an unresolved discrepancy: Mendia et al. (2024) characterize CLRN2 patients as having "post-lingual moderate to severe hearing loss" and frame the therapeutic opportunity around "post-lingual hearing impairment and age-related deafness associated with CLRN2 patient mutations" (abstract, [PMID 38243601](https://pmc.ncbi.nlm.nih.gov/articles/PMC10928142)); their full text (summary-derived, unverified) cites average onset after age 7. A knowledge base entry should record onset as childhood, variable (prelingual to early post-lingual), pending more families.
- **Progression:** demonstrably progressive in mouse models ("rapidly progressing severe to profound hearing loss" in Clrn2⁻/⁻ mice, PMC10928142; progressive, early-onset loss in clarinet mice, PMC6728604). Human progression could not be documented in the single family (no serial audiograms; PMC8099798) but the examined adults (ages ~29 and 44 at audiometry) had moderate-to-profound loss, consistent with progression to a severe end-stage.
- **Course:** chronic, lifelong; no remission. Sensorineural loss from hair-cell/stereocilia degeneration is not spontaneously reversible.
- **Critical period:** mouse gene-therapy data define a clear window: "Maximal hearing preservation was observed when Clrn2 was delivered prior to the loss of transducing stereocilia" (abstract, PMID 38243601) — i.e., intervention is most effective before stereocilia degeneration, a point the authors argue may be later (post-lingual) in humans than in mice.

## 9. Inheritance and Population

- **Inheritance:** autosomal recessive (HP:0000007); heterozygous carriers unaffected clinically and audiometrically (carrier V-1 examined; PMC8099798 figure legend, summary-derived).
- **Penetrance/expressivity:** complete penetrance in reported homozygotes; mild intrafamilial variability in audiogram shape. No anticipation, no germline mosaicism, no founder-effect analysis published.
- **Consanguinity:** central — the only well-characterized family is consanguineous Iranian (Lurs); expect enrichment in populations with high consanguinity.
- **Carrier frequency:** unknown; the founding variant's carrier rate in the discovery datasets was ~4/89,041 individuals (AF ≈ 2.24 × 10⁻⁵; summary-derived from PMC8099798), and the variant is absent from gnomAD/GME/Iranome.
- **Epidemiology:** no prevalence/incidence figures exist for DFNB117 — it is ultra-rare (one published family as of the searches run for this report; searches for additional families in 2023–2025 returned none). Context: permanent bilateral childhood hearing loss affects ~1.33 per 1,000 live births ([PMC5675031](https://pmc.ncbi.nlm.nih.gov/articles/PMC5675031/)); 75–80% of nonsyndromic genetic hearing loss is autosomal recessive ([MedlinePlus](https://medlineplus.gov/genetics/condition/nonsyndromic-hearing-loss)); ~50% of severe-to-profound ARNSHL is GJB2/DFNB1, with the remainder spread across >70 ARNSHL genes of which CLRN2 is one of the rarest.
- **Sex ratio / demographics:** no data; no sex effect expected for an autosomal recessive trait. Separately, common variation at CLRN2 is associated with adult self-reported hearing difficulty in UK Biobank (European-ancestry biobank; PMID 31448880).

## 10. Diagnostics

- **Audiological work-up (phenotype):** pure-tone audiometry (moderate-to-profound SNHL, possibly downsloping), speech recognition thresholds (75–80 dB in reported patients), normal type-A tympanometry (rules out conductive loss); in mice/translationally, ABR and DPOAE are the physiological readouts (PMC8099798; PMC10928142). Newborn hearing screening (OAE/ABR-based) would flag congenital-onset cases, though reported onset may post-date the newborn period.
- **Genetic testing (diagnostic gold standard):** exome sequencing, ideally with homozygosity mapping in consanguineous families, is how the disease was found (PMID 33496845). CLRN2 is listed in the [NCBI Genetic Testing Registry](https://ncbi.nlm.nih.gov/gtr/genes/645104) under DFNB117; in practice it is covered by comprehensive hereditary hearing-loss gene panels and WES/WGS. Single-gene testing is reasonable only with prior linkage evidence. Karyotype, CMA, FISH, mtDNA and repeat-expansion testing are not relevant (sequence-level variant disease). **Important interpretive caveat from the discovery paper:** apparently missense CLRN2 variants may also disrupt splicing, so RNA-level/minigene follow-up of candidate variants is warranted (PMID 33496845).
- **Biomarkers, imaging, biopsy, omics diagnostics:** none established; no laboratory abnormality exists outside audiology and genotype.
- **Differential diagnosis:** other ARNSHL loci (notably DFNB1/GJB2, which explains ~half of severe-profound ARNSHL — [GeneReviews NBK1434](https://www.ncbi.nlm.nih.gov/books/NBK1434/)); CLRN1-related Usher syndrome type 3A must be excluded by ophthalmologic/vestibular assessment, since the paralogous gene causes hearing loss **with** retinitis pigmentosa, whereas DFNB117 patients had no vision deficit (PMID 33496845).

## 11. Outcome / Prognosis

- **Survival/mortality:** normal life expectancy expected; no mortality attributable to isolated sensorineural hearing loss has been reported for DFNB117 (no disease-specific survival data exist; statement by absence of any contrary evidence in the retrieved literature).
- **Morbidity/function:** chronic bilateral moderate-to-profound hearing loss with its communication and developmental consequences; reported adults in the index family lived with moderate-to-profound loss (PMC8099798). No disease-specific QoL or disability outcome studies.
- **Complications/recovery:** no spontaneous recovery; hair-cell stereocilia loss is permanent in untreated animals (PMID 31448880).
- **Prognostic factors:** in mouse models, timing is everything — outcomes of intervention depend on treating "prior to the loss of transducing stereocilia" (PMID 38243601); by extension, residual transducing stereocilia at diagnosis is the key candidate prognostic biomarker for future therapy, though this is a model-organism inference.

## 12. Treatment

**No approved disease-specific therapy exists.** Current management is that of bilateral sensorineural hearing loss generally:
- **Hearing rehabilitation:** hearing aids — NCIT:C183182 (Hearing Aid) — for moderate loss; cochlear implantation — NCIT:C157820 (Cochlear Implant) — for severe-to-profound loss, per standard ARNSHL practice ([GeneReviews hereditary hearing loss overview](https://www.ncbi.nlm.nih.gov/books/NBK1434/)); no CLRN2-specific implant outcome series was retrieved.
- **Supportive:** speech/language therapy and educational support for childhood-onset loss (general practice; no disease-specific trials).

**Gene therapy (preclinical, the major development).** Mendia et al., *Molecular Therapy* 2024;32(3):800–817 ([PMID 38243601](https://research.pasteur.fr/en/b/11QU); [PMC10928142](https://pmc.ncbi.nlm.nih.gov/articles/PMC10928142); DOI 10.1016/j.ymthe.2024.01.021) performed gene supplementation in Clrn2⁻/⁻ (clarinet, p.Trp4*) mice — NCIT:C15238 (Gene Therapy) via an AAV vector, NCIT:C180569 (Adeno-Associated Virus Vector):
- Vector AAV9-PHP.eB, CMV promoter, IRES-GFP/WPRE cassette, delivered by round-window-membrane injection at P1 (later ages P5–P14 tested per full-text summary); IHC transduction 83–94%, OHC 53–72%.
- Either mouse Clrn2 or human CLRN2 wild-type cDNA preserved near-normal hearing: ABR ~35 ± 7 dB SPL at 15 kHz in treated mutants versus ≥89 ± 6 dB SPL in GFP controls at P30, with near-normal DPOAEs, preserved short-row stereocilia, normalized IHC exocytosis, and stability for 6 months of follow-up.
- Patient-derived mutant constructs (T165K; G146Kfs*26) did **not** rescue: "Conversely, mutated forms of CLRN2, identified in patients with post-lingual moderate to severe hearing loss, failed to prevent hearing loss."
- Therapeutic-window conclusion: "Maximal hearing preservation was observed when Clrn2 was delivered prior to the loss of transducing stereocilia," and "gene therapy is effective for the treatment of post-lingual hearing impairment and age-related deafness associated with CLRN2 patient mutations" (abstract).

**Clinical trials:** no CLRN2 human trials (no NCT identifiers) were found in my searches. Pharmacotherapy, cell therapy, RNA therapeutics, immunotherapy: none reported for this disease.

## 13. Prevention

- **Primary prevention:** not possible for the genetic lesion itself. Genetic counseling for carrier couples (25% recurrence risk per pregnancy) and awareness of consanguinity-associated risk; carrier screening, prenatal diagnosis and preimplantation genetic testing are technically feasible once the familial variant is known (standard autosomal recessive counseling; no CLRN2-specific guidelines were retrieved).
- **Secondary prevention:** newborn/early-childhood hearing screening to enable early amplification and language intervention; in the gene-therapy era, early molecular diagnosis may become critical because the mouse data indicate intervention works best before transducing stereocilia are lost (PMID 38243601).
- **Tertiary prevention:** timely fitting of hearing aids/cochlear implants to prevent language-development sequelae (general ARNSHL management, [NBK1434](https://www.ncbi.nlm.nih.gov/books/NBK1434/)).
- Vaccination, public-health, behavioral and prophylactic measures: not applicable.

## 14. Other Species / Natural Disease

- **Species with experimental disease models:** NCBITaxon:10090 (Mus musculus) and NCBITaxon:7955 (Danio rerio), versus the human disease in NCBITaxon:9606 (Homo sapiens). The mouse ortholog Clrn2 is NCBI Gene 624224 ([NCBI/GTR search context](https://ncbi.nlm.nih.gov/gtr/genes/645104); mouse marker page at [MGI:3646230](https://www.informatics.jax.org/marker/MGI:3646230) surfaced in the same search — verify the MGI accession before entry).
- **Naturally occurring disease in animals:** none retrieved; no OMIA entry for CLRN2 deafness surfaced in searches, and the mouse clarinet allele arose in an ENU mutagenesis screen (induced, not natural) (PMID 31448880). No veterinary case literature found.
- **Comparative biology:** the mechanism is strongly conserved — clarin-2 loss causes hair-bundle/MET failure and deafness in mouse and zebrafish, mirroring human hearing loss, with sparing of vision and balance across species (PMID 33496845; PMID 31448880). Zebrafish data are curated at [ZFIN (ZDB-PUB-210128-7)](https://zfin.org/ZDB-PUB-210128-7).
- **Zoonosis/transmission:** not applicable.

## 15. Model Organisms

**Mouse (three alleles, all recapitulating deafness):**
1. **Clrn2^clarinet (p.Trp4\*, c.12G>A)** — ENU-induced nonsense allele from the MRC Harwell forward-genetic screen; early-onset, progressive hearing loss; MET first lost in developing bundles, then selective progressive loss of transducing stereocilia; no overt retinal deficit (Dunbar et al., EMBO Mol Med 2019, [PMID 31448880 / PMC6728604](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6728604/)). Used as "Clrn2⁻/⁻" in the gene-therapy study: no detectable ABR at any tested frequency by P30 (thresholds >90 dB SPL) ([PMC10928142](https://pmc.ncbi.nlm.nih.gov/articles/PMC10928142)).
2. **Clrn2^del629 (exon 2 deletion, C57BL/6N)** — ABR thresholds >80 dB SPL at 8/16/32 kHz; reduced DPOAEs at P28; normal gross bundle patterning but missing short-row mechanotransducing stereocilia; heterozygotes normal (Vona et al. 2021, PMC8099798, partially summary-derived).
3. The gene-therapy cohorts were maintained on a Cdh23 ahl-protected background per the full-text summary (unverified detail; PMC10928142).

**Phenotype recapitulation and limitations:** mouse models reproduce the sensorineural, progressive, hair-cell-autonomous hearing loss and the nonsyndromic character (no retinal/vestibular disease). Main limitation: the murine time course is compressed (profound loss by P30), whereas human onset appears to be in childhood (prelingual to early post-lingual), so the human therapeutic window is argued — not shown — to be wider (PMID 38243601). Note also that MGI's disease page for OMIM:619174 currently links **no** mouse models to the disease term ([MGI](https://www.informatics.jax.org/disease/OMIM:619174)) — a curation gap, since published models exist.

**Zebrafish:** clrn2 is expressed from 18 hpf through larval stages and, in adults, highest in utricle/saccule/lagena; CRISPR crispants (~70% transcript reduction) show reduced sound-evoked responses, disrupted hair bundles and fewer hair cells (PMC8099798, summary-derived; curated at [ZFIN](https://zfin.org/ZDB-PUB-210128-7)).

**Applications:** mechanism of hair-bundle maintenance and MET; preclinical AAV gene-supplementation efficacy, durability, and therapeutic-window definition (PMID 38243601).

---

## Key Evidence Base (primary citations)

1. **Vona B, et al.** A biallelic variant in CLRN2 causes non-syndromic hearing loss in humans. *Hum Genet*. 2021;140(6):915–931. PMID [33496845](https://pubmed.ncbi.nlm.nih.gov/33496845/); [PMC8099798](https://pmc.ncbi.nlm.nih.gov/articles/PMC8099798); DOI [10.1007/s00439-020-02254-z](https://link.springer.com/article/10.1007/s00439-020-02254-z) — disease-defining report (human clinical + zebrafish + mouse).
2. **Dunbar LA, et al.** Clarin-2 is essential for hearing by maintaining stereocilia integrity and function. *EMBO Mol Med*. 2019;11(9):e10288. PMID 31448880; [PMC6728604](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6728604/) — mouse clarinet model, MET mechanism, UK Biobank association (model organism + human genetic-epidemiology).
3. **Mendia C, et al.** Clarin-2 gene supplementation durably preserves hearing in a model of progressive hearing loss. *Mol Ther*. 2024;32(3):800–817. PMID [38243601](https://research.pasteur.fr/en/b/11QU); [PMC10928142](https://pmc.ncbi.nlm.nih.gov/articles/PMC10928142) — preclinical AAV gene therapy (model organism).

**Database sources:** [NCBI GTR/Gene CLRN2](https://ncbi.nlm.nih.gov/gtr/genes/645104) · [GeneCards CLRN2](https://www.genecards.org/card/CLRN2) · [Human Protein Atlas](https://www.proteinatlas.org/ENSG00000249581-CLRN2/summary/gene) · [GeneGlobe/HGNC IDs](https://geneglobe.qiagen.com/pf/knowledge/gene/ENSG00000249581) · [MGI disease page OMIM:619174](https://www.informatics.jax.org/disease/OMIM:619174) · [UniProt variant VAR_085237](https://web.expasy.org/variant_pages/VAR_085237.html) · [ZFIN ZDB-PUB-210128-7](https://zfin.org/ZDB-PUB-210128-7) · [Orphanet ORPHA:90636 mirror](https://iegext02.helmholtz-munich.de/phenodis/disease/show/7118) · [GeneReviews NBK1434](https://www.ncbi.nlm.nih.gov/books/NBK1434/) · [MedlinePlus nonsyndromic hearing loss](https://medlineplus.gov/genetics/condition/nonsyndromic-hearing-loss) · [PMC5675031 (epidemiology)](https://pmc.ncbi.nlm.nih.gov/articles/PMC5675031/)

**Known gaps / items to verify before knowledge-base entry:** ClinVar accession for c.494C>A (not surfaced in searches); exact OMIM #619174 clinical-synopsis text (omim.org not fetched directly); individual patient ages/onset details, ACMG criteria codes, splicing percentages, protein length and Cdh23-background detail (all derived from machine summaries of the open-access full texts rather than verbatim text); whether any additional families have been published after the searches run here (none found through December 2026 searches).

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 9 |
| Resolved | 9 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 12 |
| Quoted claims found in source | 12 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 9 |
| On topic | 7 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 36 |
| Resolved | 31 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 4 |
| Terms whose name was checked | 28 |
| Terms named correctly | 28 |
| Terms named as a **different** term | 0 |

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0000007` - called "Autosomal recessive inheritance", "Inheritance:** autosomal recessive"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:619174` (7 mentions)
- `DOID:0070671` (1 mention), reported as "autosomal recessive nonsyndromic deafness 117"
- `ORPHA:90636` (3 mentions)
- `MGI:3646230` (3 mentions)

31 of 36 terms resolved to a current term; the rest could not be looked up either way.