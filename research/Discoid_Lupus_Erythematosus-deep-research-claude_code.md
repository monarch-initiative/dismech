---
provider: claude_code
model: claude-fable-5, claude-haiku-5-5
cached: false
start_time: '2026-12-23T14:34:19.019951'
end_time: '2026-12-23T14:39:56.542804'
duration_seconds: 337.52
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Discoid Lupus Erythematosus
  mondo_id: MONDO:0019558
  category: Complex
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: DLE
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
  web_search_requests: 29
  num_turns: 30
  total_cost_usd: 3.4870216000000007
  session_id: 09b473b1-685c-44ad-8150-288cca605b22
  stop_reason: end_turn
  tool_calls: 29
  retrieval_calls: 29
  assistant_text_blocks: 9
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
citation_count: 72
reference_validation:
  total_references: 40
  verified: 40
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 8
  quotes_valid: 2
  quotes_unsupported: 6
  unsupported_quote_references:
  - PMID:25827949
  - PMC:PMC7249746
  - DOI:10.3389/fmed.2022.915828
  - PMC:PMC7357847
  - PMC:PMC6309656
  quotes_not_checkable: 2
  relevance_assessed: 40
  on_topic: 29
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 20
  verified: 15
  not_found: 0
  obsolete: 0
  unverifiable: 3
  confabulation_rate: 0.0
  labels_checked: 13
  labels_matching: 13
  not_configured: 2
  not_configured_terms:
  - ORPHA:90281
  - ORPHA:535
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Discoid Lupus Erythematosus
- **MONDO ID:** MONDO:0019558 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** DLE
- **Category:** Complex

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Discoid Lupus Erythematosus** covering all of the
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

I'll research Discoid Lupus Erythematosus (MONDO:0019558) comprehensively. Let me start by loading the web search tool and running initial searches.

Now I'll run a batch of searches covering the major report sections.

Good progress. Next batch: identifiers, clinical features, natural history, environment, diagnosis, and animal models.

Now searching animal models, molecular profiling, complications, and detailed clinical features.

Now clinical phenotype details, quality of life, treatment guidelines, and epigenetics.

More searches: emerging therapies, mechanism detail, drug triggers, and ontology term lookups.

A few more lookups: ontology identifiers, prevention evidence, and gene identifiers.

One final batch of identifier lookups before writing the report.

# Research Report: Discoid Lupus Erythematosus (DLE)

**Target entity:** MONDO:0019558 (discoid lupus erythematosus) — researched as specified by the MONDO identifier.

**Interpretation note:** Per the template header, no causal gene is recorded for this disease, and that is consistent with everything retrieved in this session: discoid lupus erythematosus (DLE) is a **complex, polygenic/multifactorial autoimmune skin disease with no single causal gene**. The best-replicated susceptibility genes are **ITGAM** (HGNC:6149 (ITGAM)), **TYK2** (HGNC:12440 (TYK2)), and **IRF5** (HGNC:6120 (IRF5)), acting together with environmental triggers (ultraviolet light, cigarette smoking, certain drugs). Where the template requests Mendelian-style fields (causal variant, penetrance, carrier frequency), I note explicitly below that they do not apply. All specific claims below were retrieved during this session; sections where retrieval was thin are flagged as such.

---

## 1. Disease Information

**Overview.** DLE is the most common form of chronic cutaneous lupus erythematosus (CCLE). It presents as well-demarcated, erythematous, scaly plaques, typically on sun-exposed skin of the face, ears, and scalp, which evolve into lesions with follicular plugging, atrophy, dyspigmentation, and permanent scarring; on the scalp it causes scarring (cicatricial) alopecia ([DermNet — discoid lupus erythematosus](https://dermnetnz.org/topics/discoid-lupus-erythematosus); [StatPearls: Discoid Lupus Erythematosus / NBK493145](https://www.ncbi.nlm.nih.gov/books/NBK493145); [JAAD Case Reports scalp DLE review, PMC11108793](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11108793/)). It may occur as skin-limited ("primary") DLE or as a cutaneous manifestation in patients with systemic lupus erythematosus (SLE); population studies find discoid lesions in roughly 12.4–15.0% of incident SLE cases ([Manhattan Lupus Surveillance Program, Lupus Sci Med 2019, PMC6827754](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6827754/)).

**Identifiers (retrieved this session):**
| Resource | Identifier |
|---|---|
| MONDO | MONDO:0019558 (discoid lupus erythematosus) |
| Orphanet | ORPHA:90281 (per the MONDO mapping and NCBI MedGen; note ORPHA:535 is the broader "cutaneous lupus erythematosus" and should not be used for DLE) ([SAIL Concept Library MONDO:0019558](https://conceptlibrary.saildatabank.com/ontology/MONDO:0019558/); [MedGen](https://ncbi.nlm.nih.gov/medgen/1811126)) |
| ICD-10-CM | L93.0 ([gesund.bund.de ICD code L93.0](https://gesund.bund.de/en/icd-code-suche/l93-0)) |
| MeSH | D008179 (per the MONDO mapping list) |
| GARD | 0019131 (per the MONDO mapping list) |
| MedGen | 1811126 / 7402 |
| OMIM | **No DLE-specific OMIM entry was confirmed in this session.** OMIM 152700 refers to systemic lupus erythematosus, not DLE; searches returned 152700 only in the SLE context, and MedGen shows no discoid-specific OMIM number. |

**Synonyms:** DLE; chronic discoid lupus erythematosus; discoid lupus; chronic cutaneous lupus erythematosus, discoid type (DLE is the most common CCLE subtype) ([Springer/Am J Clin Dermatol review](https://link.springer.com/10.1007/s40257-023-00774-8); [DermNet](https://dermnetnz.org/topics/discoid-lupus-erythematosus)).

**Data provenance:** Information below is from aggregated disease-level resources (registries, reviews, guidelines) and published cohort studies — not individual patient-level EHR data.

## 2. Etiology

**Causal framework.** DLE is an autoimmune interface dermatitis arising from interaction between polygenic susceptibility (interferon-pathway and immune-cell genes) and environmental triggers, chiefly ultraviolet radiation and smoking. StatPearls notes "the exact etiology of discoid lupus erythematosus (DLE) is not well understood" ([StatPearls](https://www.statpearls.com/articlelibrary/viewarticle/24528)).

**Genetic risk factors** (candidate-gene and small GWAS evidence; no large DLE-specific GWAS exists):
- **ITGAM** (HGNC:6149): a 2010 Finnish study of 177 DLE patients found ITGAM polymorphisms "confer higher risk of discoid cutaneous than of systemic lupus erythematosus" — i.e., the genetic effect was stronger for DLE than SLE and independent of systemic involvement ([PMID 21151989](https://pubmed.ncbi.nlm.nih.gov/21151989/); [PMC2996302](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC2996302/)). The coding variant rs1143679 (R77H) has separately been linked to discoid rash within SLE.
- **TYK2** (HGNC:12440): rs2304256 associated with DLE in 219 Finnish DLE/SCLE patients vs 356 controls — "P = 0.012, OR = 1.47, 95% CI = 1.01–1.98" ([Finnish candidate-gene study, PLoS ONE 2010, DOAJ record](https://doaj.org/article/16fcc0b3ff08405e98618d322d8e4736)).
- **IRF5** (HGNC:6120): rs10954213 "showed association with DLE (P = 0.017, OR = 1.40, 95% CI = 1.06–1.86)" in the same cohort; CTLA4 showed a similar pattern.
- A GWAS of 183 Central European CLE cases vs 1,288 controls implicated **MICA/MICB, MSH5, TRIM39/RPP21, and HLA-DQA1** in the MHC region; "TRIM39/RPP21 read through transcript is a known mediator of the interferon response, a central pathway involved in the pathogenesis of CLE and SLE" ([PMID 25827949](https://pubmed.ncbi.nlm.nih.gov/25827949/)).
- C1QA variants are associated mainly with subacute cutaneous (SCLE) rather than discoid lesions ([PMC4530484](https://pmc.ncbi.nlm.nih.gov/articles/PMC4530484)).

**Environmental risk factors:**
- **Cigarette smoking** — the strongest measured environmental association: a 2005 case-control study (57 DLE patients, 215 controls) found an adjusted odds ratio of **14.4**; an earlier study reported OR 12.2 ([case-control studies indexed via QxMD, PMID 16088157 and PMID 10228753 per the retrieved records](https://www.qxmd.com/r/16088157)). A Turkish series of 132 DLE cases found smoking history in 61.4% and chronic sun exposure in 42.4% ([Adv Dermatol Allergol retrospective study](https://termedia.pl/Clinic-experience-in-discoid-lupus-erythematosus-a-retrospective-study-of-132-cases,7,33525,0,0.html)).
- **Ultraviolet (UV) radiation** — regarded as the most common trigger; lesions favor photoexposed skin ([BMJ Best Practice topic 1138](https://bestpractice.bmj.com/topics/en-us/1138); [StatPearls](https://ncbi.nlm.nih.gov/books/NBK493145)).
- Demographics: female sex (~2–3:1), age 20–40, and African ancestry ([BMJ Best Practice](https://bestpractice.bmj.com/topics/en-us/1138); [Manhattan Lupus Surveillance Program](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6827754/)).
- Reported but less established: drugs, vitamin D deficiency, HIV infection, stress, infection, and trauma ([StatPearls](https://ncbi.nlm.nih.gov/books/NBK493145); [PCDS patient leaflet](https://www.pcds.org.uk/patient-info-leaflets/discoid-lupus-erythematosus)).

**Protective factors:** No genetic protective variants specific to DLE were retrieved this session. The main established protective measure is broad-spectrum photoprotection: in a randomized, vehicle-controlled, double-blind intraindividual trial in 25 photosensitive CLE patients, "no CLE-type eruptions appeared in the sunscreen-treated area in any of the 25 patients" under standardized UV provocation ([JAAD 2011 sunscreen trial; trials NCT00470912, NCT01146444](https://clinicaltrials.gov/study/NCT01146444)). No randomized evidence for vitamin D or smoking cessation as prevention was found.

**Gene–environment interaction:** Mechanistically plausible (UV-induced keratinocyte death feeding an interferon loop in genetically predisposed hosts; smoking "may contribute by promoting apoptosis, T-cell proliferation, and photosensitivity" per [StatPearls](https://ncbi.nlm.nih.gov/books/NBK493145)), but no formal GxE studies specific to DLE were retrieved.

## 3. Phenotypes

Ontology-anchored phenotype list (frequencies are from the sources cited; HPO IDs given only where retrieved this session):

| Phenotype | Type | Characteristics / frequency | Ontology term |
|---|---|---|---|
| Erythematous, scaly, well-demarcated discoid plaques | Clinical sign | Hallmark lesion; "typically well-demarcated inflammatory plaques turn into atrophy, dyspigmentation, scarring" ([PMC11108793](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11108793/)) | (no DLE-rash HPO ID retrieved this session) |
| Follicular plugging / patulous follicles | Clinical sign | Develops as lesions mature: "dilation of follicular openings occurs with a keratinous plug" ([StatPearls](https://www.statpearls.com/articlelibrary/viewarticle/24528)) | — |
| Scarring (cicatricial) alopecia of scalp | Clinical sign | Scalp involvement ranges from a few scattered lesions to most of the scalp; permanent once scarred ([PMC11108793](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11108793/)) | HP:0004552 (Scarring alopecia of scalp, per MedGen); HP:0001596 (Alopecia) |
| Cutaneous photosensitivity | Symptom/sign | UV exposure triggers/worsens lesions ([BMJ Best Practice](https://bestpractice.bmj.com/topics/en-us/1138)) | HP:0000992 (Cutaneous photosensitivity) |
| Dyspigmentation (hypo-/hyperpigmentation) | Clinical sign | Common in evolved lesions, especially prominent and distressing in darker skin; depigmented areas lose UV protection ([Patient.info](https://hi.patient.info/skin-conditions/discoid-lupus?lang=null)) | — |
| Skin atrophy and scarring | Clinical sign | Sequela of active lesions; chronic damage | — |
| Localized vs generalized distribution | Pattern | "Localised (above the neck in 80%) or generalised (above and below the neck in 20%)" ([DermNet](https://dermnetnz.org/topics/discoid-lupus-erythematosus)) | — |
| Positive ANA (subset) | Laboratory abnormality | ANA titers ≥1:320 mark risk of progression to severe SLE ([JAAD 2022, PMID 36156304](https://pubmed.ncbi.nlm.nih.gov/36156304/)) | — |

**Onset:** typically adult, peak 20–40 years; pediatric-onset occurs and carries high systemic risk ([BMJ Best Practice](https://bestpractice.bmj.com/topics/en-us/1138); [pediatric natural history study, PMID 25648823](https://pubmed.ncbi.nlm.nih.gov/25648823/)). **Severity/progression:** chronic, lesions progressive to scarring if untreated; disease activity can flare with UV exposure. 

**Quality of life:** In 157 CLE patients, "quality of life was severely impaired, particularly with respect to emotional well-being"; poor QoL correlated with female gender, generalized/severe disease, lesion distribution, and younger age ([Penn cohort, PMID 21397983](https://pmc.ncbi.nlm.nih.gov/articles/pmid/21397983)). In a DLE-specific study, higher CLASI activity scores, female gender, and current smoking correlated with worse SKINDEX-29+3 symptom scores; income under $10,000/year was associated with poorer QoL in some domains ([Teske et al., PMC5610920](https://pmc.ncbi.nlm.nih.gov/articles/PMC5610920)). Skin *damage* (scarring/dyspigmentation) correlates less consistently with QoL instruments than *activity* does ([PMID 24111880](https://pubmed.ncbi.nlm.nih.gov/24111880/); [PMC2829663](https://pmc.ncbi.nlm.nih.gov/articles/PMC2829663)).

## 4. Genetic/Molecular Information

- **Causal genes:** None — complex disease. Susceptibility loci: ITGAM (HGNC:6149), TYK2 (HGNC:12440), IRF5 (HGNC:6120), CTLA4, and MHC-region loci MICA/MICB, MSH5, TRIM39/RPP21, HLA-DQA1 (details and effect sizes in §2) ([PMID 21151989](https://pubmed.ncbi.nlm.nih.gov/21151989/); [PMID 25827949](https://pubmed.ncbi.nlm.nih.gov/25827949/)).
- **Pathogenic variants / ACMG classification / allele frequencies / somatic-vs-germline:** Not applicable — the associated variants are common germline susceptibility polymorphisms (e.g., TYK2 rs2304256, IRF5 rs10954213, ITGAM rs1143679), not ACMG-classifiable pathogenic variants. gnomAD frequencies were not retrieved this session.
- **Modifier genes:** Not formally established; skin phototype V–VI and high-titer ANA modify progression risk clinically ([PMID 36156304](https://pubmed.ncbi.nlm.nih.gov/36156304/)).
- **Epigenetics:** In naïve CD4+ T cells of SLE patients, "37 unique DMRs … contribute to the epigenetic susceptibility to … discoid rash," localized to genes mediating cell proliferation and apoptosis ([Lupus Sci Med 2015, PMC4577980](https://pmc.ncbi.nlm.nih.gov/articles/PMC4577980)); discoid-rash–specific hypomethylation was reported in RHOJ and in antigen-processing genes TAP1 and PSMB8 ([ACR abstract](https://acrabstracts.org/?p=13169)). IFI44L promoter methylation is significantly lower in SLE than in DLE and controls, proposed as a biomarker to distinguish DLE from SLE (26 SLE, 23 DLE, 6 controls) ([PMC7972957](https://pmc.ncbi.nlm.nih.gov/articles/PMC7972957)). No methylation profiling *within* discoid skin lesions was found — a stated gap.
- **Chromosomal abnormalities:** None associated; not applicable.

## 5. Environmental Information

- **Physical:** UV radiation (UVA/UVB) — principal exacerbating exposure; experimentally, standardized UV provocation induces lesions in photosensitive CLE patients, prevented by broad-spectrum sunscreen ([JAAD 2011 trial via Karger systematic review](https://karger.com/drm/article-split/242/1/86/935693/Treatment-of-Cutaneous-Lupus-Erythematosus-An)).
- **Lifestyle:** Cigarette smoking (OR 12–14; §2). Smoking additionally reduces antimalarial efficacy context is widely discussed, but that specific claim was not retrieved this session, so I do not assert it.
- **Chemical/drug triggers:** Drug-induced DLE-pattern lupus is rare but documented with fluoropyrimidines — "DLE (from capecitabine, systemic 5FU, tegafur, or UFT)" ([2020 case report/review, PMC7249746](https://pmc.ncbi.nlm.nih.gov/articles/PMC7249746)) — and with TNF inhibitors as "a very rare subtype of cutaneous lupus"; lesions generally resolve on drug discontinuation ([PMC3561694](https://pmc.ncbi.nlm.nih.gov/articles/PMC3561694)).
- **Infectious agents:** None causally established; HIV infection listed among reported triggers ([StatPearls](https://ncbi.nlm.nih.gov/books/NBK493145)).

## 6. Mechanism / Pathophysiology

**Causal chain (numbered; branch points shown):**

1. In a genetically susceptible host (interferon-pathway variants in TYK2/IRF5; ITGAM variants affecting myeloid-cell integrin function), **UV exposure, smoking, or other triggers lead to keratinocyte injury and death** in the epidermis ([StatPearls](https://ncbi.nlm.nih.gov/books/NBK493145); [PMID 25827949](https://pubmed.ncbi.nlm.nih.gov/25827949/)).
2. **Impaired clearance of dying cells leads to accumulation of self nucleic acids and secondary pro-inflammatory cell death**: "delayed degradation and clearance leads to secondary, more pro-inflammatory, forms of cell death such as necroptosis, which results in the release of cell debris" ([Frontiers in Medicine 2022 mini-review](https://www.frontiersin.org/journals/medicine/articles/10.3389/fmed.2022.915828/full)).
3. Accumulated nucleic acids, recognized by innate immune receptors (Toll-like receptors on pDCs and cytosolic sensors), **result in chronic hyperactivation of the type I interferon pathway** (GO:0060337 (type I interferon-mediated signaling pathway)) ([Yale J Biol Med 2020, PMC7087060](https://pmc.ncbi.nlm.nih.gov/articles/PMC7087060); [J Clin Med 2023, PMC9918007](https://pmc.ncbi.nlm.nih.gov/articles/PMC9918007)). Type I IFN is produced by plasmacytoid dendritic cells CL:0000784 (plasmacytoid dendritic cell) and keratinocytes CL:0000312 (keratinocyte) — though the centrality of pDCs "is now being questioned by new data" ([Frontiers 2022](https://www.frontiersin.org/journals/medicine/articles/10.3389/fmed.2022.915828/full)).
4. Interferon-stimulated keratinocytes **produce the chemokines CXCL9/CXCL10/CXCL11, which leads to recruitment of CXCR3+ Th1 and cytotoxic T cells** into the skin: "expression of IP10/CXCL10 in the epidermis links type I IFN signalling and recruitment of CXCR3+ T cells"; CXCR3 and its ligands are up-regulated in DLE lesional skin ([PMC3972874](https://pmc.ncbi.nlm.nih.gov/articles/PMC3972874); [Wenzel, Nat Rev Rheumatol 2019](https://www.nature.com/articles/s41584-019-0272-0.pdf)).
5. Recruited **CD8+ cytotoxic T cells kill basal keratinocytes**, producing the histologic hallmark **interface dermatitis** — "necroptotic keratinocytes and an epitheliotropic cytotoxic lymphocytic infiltrate at the dermo-epidermal junction"; DLE lesions show abundant TIA-1 and granzyme B ([PMC9196867](https://pmc.ncbi.nlm.nih.gov/articles/PMC9196867); Wenzel describes this as an "interferon-orchestrated anti-epidermal response", and earlier work tied scarring discoid lesions to skin-homing cytotoxic lymphocytes strongly expressing the interferon-induced protein MxA).
6. Keratinocyte death **feeds back into step 2** (more nucleic-acid debris → more IFN), creating a self-amplifying loop (inferred amplification loop, widely proposed in reviews rather than directly demonstrated).
7. **Branch A — chronicity and humoral involvement:** B cells accumulate — "found in highest numbers in chronic discoid lupus erythematosus" lesions ([Frontiers 2022](https://www.frontiersin.org/journals/medicine/articles/10.3389/fmed.2022.915828/full)); immunoglobulin/complement deposit at the dermo-epidermal junction (the "lupus band"). The DLE lesional cytokine milieu is Th1-biased: studies "describe a strong Th1 signature centered around an upregulation of IFNγ, especially for DLE lesions."
8. **Branch B — tissue destruction:** chronic periadnexal and deep dermal inflammation destroys hair follicles and dermal architecture, **resulting in** follicular plugging, atrophy, dyspigmentation, and permanent scarring/scarring alopecia (clinical manifestation) ([StatPearls](https://www.statpearls.com/articlelibrary/viewarticle/24528)).
9. **Branch C — malignant transformation (long-term):** chronic inflammation/scarring in long-standing lesions leads, in 2.3–3.3% of patients, to cutaneous squamous cell carcinoma with elevated recurrence/metastasis risk ([PMC6309656](https://pmc.ncbi.nlm.nih.gov/articles/PMC6309656); evidence on whether scarring per se or inflammation drives this is mixed — one mouse study found tumors "developed preferentially within the cutaneous lupus inflammation without scarring").

**Molecular profiling.** Single-cell RNA-seq of separated epidermis/dermis (4 controls, 5 DLE, 5 SLE) found "significantly higher proportions of T cells, B cells and NK cells in DLE than in SLE" and an expanded CCL20+ keratinocyte subset in lesional skin ([Zheng et al., Nat Commun 2022, PMC9722937](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9722937/)). scRNA-seq plus spatial transcriptomics of 7 CLE patients showed that "normal-appearing skin of lupus patients represents a type I interferon-rich, prelesional environment" skewing transcription in all major skin cell types ([Billi/Ma et al., Michigan; PMC9169615](https://pmc.ncbi.nlm.nih.gov/articles/PMC9169615)). Proteomics, metabolomics, and lipidomics signatures specific to DLE were **not retrieved** this session.

**Suggested ontology terms for mechanism:** GO:0060337 (type I interferon-mediated signaling pathway); GO:0140888 (interferon-mediated signaling pathway); CL:0000784 (plasmacytoid dendritic cell); CL:0000451 (dendritic cell); CL:0000312 (keratinocyte); CL:0000237 (keratinizing barrier epithelial cell). (GO terms for apoptosis/necroptosis and CL terms for CD8 T cells/B cells were not individually retrieved this session, so they are not given.)

## 7. Anatomical Structures Affected

- **Organ level:** Skin — UBERON:0002097 (skin of body) — is the primary and usually only organ affected in primary DLE. Preferential sites: face, ears, and scalp UBERON:0000403 (scalp); localized disease is confined above the neck in ~80%, generalized (above and below neck) in ~20% ([DermNet](https://dermnetnz.org/topics/discoid-lupus-erythematosus)). Mucosal (oral/lip) involvement occurs, and lip involvement is a listed risk factor for SCC ([PMC6309656](https://pmc.ncbi.nlm.nih.gov/articles/PMC6309656)). Secondary systemic involvement occurs only in the subset who progress to SLE (§8, §9).
- **Tissue level:** Epidermis — UBERON:0001003 (skin epidermis) — especially the basal layer and dermo-epidermal junction; dermis with characteristic deep periadnexal (perifollicular) infiltrates; hair follicles (destroyed, causing scarring alopecia) ([DermNet pathology page](https://dermnetnz.org/topics/discoid-lupus-erythematosus-pathology)).
- **Cell level:** basal keratinocytes CL:0000312 (keratinocyte) are the target of cytotoxic attack; effectors include CD8+ cytotoxic T cells, Th1 cells, B cells, NK cells, and plasmacytoid dendritic cells CL:0000784 (plasmacytoid dendritic cell) ([PMC9722937](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9722937/); [PMC9196867](https://pmc.ncbi.nlm.nih.gov/articles/PMC9196867)).
- **Subcellular:** No DLE-specific GO cellular-component findings were retrieved; innate nucleic-acid sensing involves endosomal TLRs in pDCs (reviews above), but I did not retrieve specific GO CC IDs this session.
- **Lateralization:** lesions are typically multifocal in photoexposed distribution; no systematic lateralization data retrieved.

## 8. Temporal Development

- **Onset:** usually between ages 20 and 40 ([BMJ Best Practice](https://bestpractice.bmj.com/topics/en-us/1138)); pediatric-onset DLE is recognized and carries higher systemic risk ([PMID 25648823](https://pubmed.ncbi.nlm.nih.gov/25648823/)). Onset is insidious/chronic.
- **Progression:** individual lesions progress from erythematous scaly plaque → follicular plugging → atrophy, dyspigmentation, scarring; "resolution of the active lesion results in atrophy and scarring" ([StatPearls](https://www.statpearls.com/articlelibrary/viewarticle/24528)). Disease course is chronic and relapsing, with UV-triggered flares (photosensitive seasonal pattern implied by trigger data; explicit seasonality data not retrieved).
- **Progression to SLE:** a systematic review found progression from cutaneous to systemic lupus "ranged between 0% to 42% in the adult studies and 0% to 31% in the pediatric groups," the spread reflecting differing populations, criteria, and follow-up ([Front Immunol 2022](https://www.frontiersin.org/journals/immunology/articles/10.3389/fimmu.2022.866319/pdf); see also the [2025 systematic review, PMC12577789](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12577789/)). DermNet gives ~5% for localized and ~15% for generalized DLE ([DermNet](https://dermnetnz.org/topics/discoid-lupus-erythematosus)); a commonly cited adult benchmark is ~25% cumulative risk over 25 years, mostly mild SLE. In pediatric DLE (n=40), "only 10 (29%) maintained skin-limited disease. The average age at progression to SLE was 11 years, with greatest risk in the first year after DLE diagnosis" ([PMID 25648823](https://pubmed.ncbi.nlm.nih.gov/25648823/)).
- **Critical periods:** the first year after DLE diagnosis is the window of highest systemic-progression risk (pediatric data above); early treatment of active lesions before scarring is the window to prevent permanent damage (inference from lesion natural history, stated in reviews).
- **Remission:** treatment-induced lesion clearance is achievable (e.g., CLASI responses in trials, §12); spontaneous remission rates were not retrieved.

## 9. Inheritance and Population

- **Epidemiology (primary DLE):** Manhattan Lupus Surveillance Program (2007–2009): prevalence **6.5 per 100,000** and incidence **0.8 per 100,000 person-years** (9.0 and 1.3 after capture–recapture adjustment). Prevalence by group: non-Latino Black 23.5, Latino 8.2, non-Latino white 1.8, non-Latino Asian 0.6 per 100,000; incidence highest in non-Latino Black residents (2.4). Women had roughly twice the prevalence and six times the incidence of men ([PMC6827754](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6827754/)). The Georgia Lupus Registry reported age-adjusted pDLE incidence of 3.7 per 100,000 person-years with a Black:white ratio of 5.3 and ~3× female excess (as summarized in the Manhattan paper).
- **Inheritance pattern:** multifactorial/polygenic. Not Mendelian; penetrance, expressivity, anticipation, germline mosaicism, founder effects, consanguinity, and carrier frequency are **not applicable** to DLE as an entity (no data retrieved suggesting otherwise).
- **Demographics:** female predominance; peak onset 20–40; markedly higher burden in people of African ancestry; worse scarring/dyspigmentation consequences in darker skin, including loss of photoprotection in depigmented lesions ([Patient.info](https://hi.patient.info/skin-conditions/discoid-lupus?lang=null)) and higher SCC metastasis/recurrence risk in that setting ([PMC9634882](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9634882/)).

## 10. Diagnostics

- **Clinical criteria:** "The diagnosis of DLE is primarily based on clinical features, although histological examination may be necessary to confirm the diagnosis" ([StatPearls](https://www.statpearls.com/articlelibrary/viewarticle/24528)). The German/European S2k guideline Part 1 covers classification, diagnosis, prevention, and activity scores ([AWMF 013-060; Worm et al. 2021](https://refubium.fu-berlin.de/bitstream/fub188/36991/1/2021_Worm_etal.pdf)). Disease activity/damage are quantified with **CLASI** (activity and damage scores), used as the primary endpoint in modern trials.
- **Biopsy/histopathology (key confirmatory test):** interface (vacuolar) dermatitis with apoptotic keratinocytes, superficial and **deep perivascular and periadnexal lymphocytic infiltrate**, follicular plugging, basement-membrane thickening; the deep/periadnexal component helps distinguish DLE from lichen planus ([DermNet pathology](https://dermnetnz.org/topics/discoid-lupus-erythematosus-pathology); [StatPearls](https://www.statpearls.com/point-of-care/24528)).
- **Direct immunofluorescence (DIF):** granular immunoglobulin and complement deposition along the dermo-epidermal junction ("lupus band"), also around follicles; positive in most active lesions. In one series, a diagnostic lupus band appeared in 68.5% of cases and histology+DIF together reached 85% yield ([BVSalud/Pakistani series](https://search.bvsalud.org/gim/resource/es/emr-137247); [Indian J Pathol Microbiol 2015](https://doaj.org/article/ee4c39f13c084238aa168c6e8e760cac)). DIF "does not replace routine histologic staining as the method of choice"; a band in non-lesional, sun-protected skin suggests systemic disease but has been largely supplanted by serology ([StatPearls](https://www.statpearls.com/point-of-care/24528)).
- **Laboratory work-up:** ANA and lupus serologies to screen for systemic disease; ANA ≥1:320 flags progression risk ([PMID 36156304](https://pubmed.ncbi.nlm.nih.gov/36156304/)). Trichoscopy of scalp DLE shows keratotic plugs, white scaling, and white scarring patches ([PMC11108793](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11108793/)).
- **Genetic testing:** **Not indicated** — no clinical genetic test exists for DLE (complex trait). WGS/WES/panels/CMA/karyotype/FISH/mtDNA/repeat testing are all not applicable.
- **Omics diagnostics:** investigational only; IFI44L promoter methylation proposed to distinguish DLE from SLE (§4).
- **Differential diagnosis:** lichen planus (lacks deep periadnexal infiltrate), other causes of scarring alopecia, and (for canine comparative work) pemphigus foliaceus; full differential lists were not exhaustively retrieved.

## 11. Outcome / Prognosis

- **Mortality:** Primary DLE itself is not typically fatal; no DLE-specific mortality rates were retrieved. Mortality risk attaches mainly to progression to SLE and to SCC arising in chronic lesions.
- **Morbidity:** permanent scarring, scarring alopecia, and dyspigmentation are the dominant long-term harms; disfigurement drives severe QoL impairment, "particularly with respect to emotional well-being" ([PMID 21397983](https://pmc.ncbi.nlm.nih.gov/articles/pmid/21397983)).
- **Complications:** (1) progression to SLE — 0–42% across studies, highest early and in young patients, phototype V–VI, and ANA ≥1:320 ([Front Immunol 2022](https://www.frontiersin.org/journals/immunology/articles/10.3389/fimmu.2022.866319/pdf); [PMID 36156304](https://pubmed.ncbi.nlm.nih.gov/36156304/)); (2) **cutaneous squamous cell carcinoma in 2.3–3.3%** of DLE patients, with "substantially higher rates of recurrence and metastasis compared to sporadic SCC"; reported SCC risk factors include male sex, early onset, refractory disease, lip involvement, and tobacco use; risk and metastasis are disproportionate in darker-skinned patients ([PMC6309656](https://pmc.ncbi.nlm.nih.gov/articles/PMC6309656); [PMC9634882](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9634882/)).
- **Prognostic factors:** age <25 at diagnosis, phototype V–VI, ANA ≥1:320 (systemic progression); generalized distribution (~15% vs ~5% SLE risk); worse outcome reported when DLE is associated with Raynaud phenomenon, chilblains, and alopecia ([Patient.info](https://hi.patient.info/skin-conditions/discoid-lupus?lang=null)).
- **Recovery potential:** active inflammation is reversible with treatment; established scarring and follicle loss are permanent.

## 12. Treatment

No drug is FDA-approved specifically for CLE/DLE; "no specific FDA-approved medications for CLE itself have yet been approved" — corticosteroids and hydroxychloroquine approvals are for SLE ([Dove Press 2026 review](https://www.dovepress.com/therapeutic-approaches-for-cutaneous-lupus-erythematosus-a-changing-la-peer-reviewed-fulltext-article-JIR); [PMC7357847](https://pmc.ncbi.nlm.nih.gov/articles/PMC7357847)).

- **First line, topical/local:** high-potency topical corticosteroids (guideline-recommended first for localized disease), topical calcineurin inhibitors as steroid-sparing options; intralesional corticosteroids for refractory plaques (European S2k guideline, [EDF S2k summary](https://boris.unibe.ch/110219); full second-line algorithm text was not retrieved — see caveat below).
- **First line, systemic:** **antimalarials** — hydroxychloroquine CHEBI:5801 (hydroxychloroquine) preferred over chloroquine CHEBI:3638 (chloroquine); the S2k guideline recommends antimalarials "as first-line and long-term systemic treatment in all CLE patients with severe and/or widespread skin lesions," with systemic corticosteroids "first-line treatment in highly active and/or severe CLE" ([EDF/German S2k guideline, AWMF 013-060](https://register.awmf.org/assets/guideline_bkp/013-060l_S2k_Kutaner_Lupus_erythematodes_2020-06-verlaengert.pdf); [Worm et al. Part 2, DOI 10.1111/ddg.14491](https://refubium.fu-berlin.de/handle/fub188/36991)). "Antimalarials remain the first-line systemic treatment, but many patients do not respond" ([PMC7357847](https://pmc.ncbi.nlm.nih.gov/articles/PMC7357847)).
- **Second line / refractory:** methotrexate, retinoids, dapsone, thalidomide/lenalidomide and mycophenolate are discussed in the therapeutic literature, but the retrieved guideline snippets did not show their formal recommendation text, so I cite them only as commonly used options per reviews ([Dove Press 2026](https://www.dovepress.com/therapeutic-approaches-for-cutaneous-lupus-erythematosus-a-changing-la-peer-reviewed-fulltext-article-JIR)) — **verify against S2k Part 2 full text before KB entry.**
- **Biologics / targeted therapy (investigational for CLE):**
  - **Anifrolumab** (anti–type I IFN receptor, approved for SLE): case series show benefit in refractory cutaneous disease including DLE, and in patients *without* SLE ([PMC10292022](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10292022/); [PMC11722611](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11722611/)); a 2026 review reports favorable cutaneous responses "particularly in subacute and discoid disease," with herpes zoster more frequent on anifrolumab (3.8% vs 1.1%); a dedicated Phase III CLE trial is ongoing ([Tandf/JIR 2026](https://www.tandfonline.com/doi/abs/10.2147/JIR.S547944)).
  - **Litifilimab (BIIB059)** — humanized IgG1 anti-BDCA2 antibody targeting plasmacytoid dendritic cells: in the phase 2 **LILAC** trial (NCT02847598, published in NEJM), higher proportions achieved CLASI-20/50/70/90 responses vs placebo; the phase 2/3 **AMETHYST** trial (NCT05531565) met its Part A primary endpoint at week 16, with 27.2% achieving clear/almost-clear skin at week 52 ([Biogen/ClinicalTrials.gov](https://classic.clinicaltrials.gov/ct2/show/NCT05531565); [Dermatology Times](https://www.dermatologytimes.com/view/litifilimab-demonstrates-durable-skin-clearance-through-52-weeks-in-cutaneous-lupus)). Not approved.
  - **Topical ruxolitinib 1.5% cream** (JAK inhibitor) is in a DLE trial using CLASI-A, DLQI and CLEQoL endpoints (NCT06261021) ([ClinicalTrials.gov](https://clinicaltrials.gov/study/NCT06261021)).
- **Supportive:** strict photoprotection (broad-spectrum sunscreen — see §13), smoking cessation counseling, camouflage/cosmetic support; surgical/hair-restoration approaches for burned-out scarring were not specifically retrieved.
- **Pharmacogenomics:** no DLE-specific PGx guidance retrieved.
- NCIT intervention term IDs were not looked up this session, so none are given.

## 13. Prevention

- **Primary prevention:** not established for the population; in at-risk/affected individuals, trigger avoidance is key.
- **Secondary/tertiary prevention:** (1) **Photoprotection** — in a randomized, vehicle-controlled, double-blind intraindividual trial (25 patients), broad-spectrum sunscreen completely prevented UV-provoked CLE lesions; a systematic review found all four sunscreen studies "demonstrated that sunscreens were efficacious in preventing the onset of lupus erythematosus or LE-like lesions" ([Karger systematic review](https://karger.com/drm/article-split/242/1/86/935693/Treatment-of-Cutaneous-Lupus-Erythematosus-An); [NCT00470912](https://clinicaltrials.gov/study/NCT00470912), [NCT01146444](https://clinicaltrials.gov/study/NCT01146444)). Real-world adherence is incomplete: in a UTSW CLE registry survey, 41.0% reported sunscreen use, 55.2% hats ([PMC3657339](https://pmc.ncbi.nlm.nih.gov/articles/PMC3657339)). (2) **Smoking cessation** — rational given OR 12–14 for smoking, but randomized prevention evidence was not found. (3) **Early treatment** of active lesions to prevent irreversible scarring; **regular skin examinations** of chronic lesions for SCC surveillance — "healthcare providers should be aware of the increased cancer risk in DLE patients, emphasizing the importance of regular skin examinations and sun protection" ([PMC6309656](https://pmc.ncbi.nlm.nih.gov/articles/PMC6309656)). (4) **Monitoring for systemic progression** (serologies, symptoms), especially in the first year after diagnosis and in high-risk groups (§8).
- Immunization strategies, genetic screening, and genetic counseling are **not applicable** (no vaccine relevance; not a Mendelian disease).

## 14. Other Species / Natural Disease

- **Canine DLE** is a well-recognized naturally occurring counterpart in dogs (NCBI Taxonomy ID for dog not looked up this session, so no NCBITaxon CURIE is given). It is "the second most common autoimmune skin disease reported in dogs," typically confined to the **nasal planum** (also muzzle, periocular skin, pinnae, lips) with depigmentation, erythema, scaling progressing to erosions/ulcers/crusts and loss of the cobblestone nasal architecture; sunlight worsens lesions ([Univ. of Minnesota open veterinary dermatology text](https://open.lib.umn.edu/animaldermatology2/chapter/facial-discoid-lupus-erythematosus-dogs-and-cats/); [VCA](https://vcahospitals.com/know-your-pet/discoid-cutaneous-lupus-erythematosus); [2023 Guatemala case report, PMC10951629](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10951629/)).
- **Breeds predisposed:** collies, Shetland sheepdogs, German shepherds, Siberian huskies, with a genetic predisposition noted among collie breeds ([Veterinary Partner/VIN](https://veterinarypartner.vin.com/doc/?id=4952581)). VBO identifiers were not looked up.
- **Comparative pathology:** key similarity — photosensitive, skin-limited lupus with interface pathology diagnosed by biopsy (ANA testing "is not a useful test for the diagnosis" in dogs); key difference — canine DLE "does not progress to systemic lupus erythematosus in dogs," unlike the human disease. Canine treatment: topical/oral glucocorticoids, cyclosporine or topical tacrolimus, oclacitinib (anecdotal), and sun avoidance ([UMN text](https://open.lib.umn.edu/animaldermatology2/chapter/facial-discoid-lupus-erythematosus-dogs-and-cats/); [VCA](https://vcahospitals.com/know-your-pet/discoid-cutaneous-lupus-erythematosus)).
- **Zoonotic transmission:** not applicable (non-infectious autoimmune disease).
- OMIA entries and ortholog gene IDs were not retrieved this session.

## 15. Model Organisms

- **MRL/MpJ-Fas^lpr (MRL/lpr) mouse** — the principal spontaneous model with cutaneous disease: skin lesions occur with ~80% incidence via a chronic, leukocyte-dependent inflammatory process; histology "resembles the verrucoid variant of discoid lupus, with interface vacuolar changes and apoptotic keratinocytes," and lupus-band immunodeposits form at the dermo-epidermal junction ([PMC2607048](https://pmc.ncbi.nlm.nih.gov/articles/PMC2607048); [PMC2926650](https://pmc.ncbi.nlm.nih.gov/articles/PMC2926650)). **Limitations:** disease "is highly variable, is colony dependent, lacks a number of the key features of human CLE, and takes 6 months or more to develop"; "no single animal-based model has been found to ideally mimic DLE" ([US patent 8497279 discussion](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/8497279)).
- **UV-induced mechanism studies:** UVB induces lupus-band deposition in MRL-Fas^lpr but not lupus-resistant BALB/c mice, via a **CSF-1–dependent macrophage mechanism** (CSF-1-deficient MRL-Fas^lpr mice did not develop lesions) ([PMC2607048](https://pmc.ncbi.nlm.nih.gov/articles/PMC2607048)).
- **Other models:** aged MRL/n mice (lacking *lpr*) develop milder spontaneous skin lesions proposed to model some cutaneous lupus; tape-stripped (NZB×NZW)F1 mice and a rapidly inducible TLR9-deficient model are used as alternatives ([PMC6025993](https://pmc.ncbi.nlm.nih.gov/articles/PMC6025993)). A mouse cutaneous-lupus model was also used to study SCC development within inflamed lesions (§11).
- **Applications:** dissecting UV-triggered immune-complex deposition, interferon-driven interface inflammation, and candidate topical therapies. **Phenotype recapitulation is partial:** interface dermatitis and lupus band are reproduced; scarring discoid morphology, photo-distribution, and human-type chronicity are inconsistently captured.
- Human iPSC/organoid or skin-explant DLE models and specific MGI allele records were not retrieved this session.

---

## Key caveats for knowledge-base curation

1. **No OMIM entry** specific to DLE was confirmed; do not populate OMIM 152700 (that is SLE).
2. Genetic-association evidence comes from small, mostly Finnish/Central European cohorts; a 2022 review explicitly calls for larger, more diverse GWAS ([Frontiers Med 2022](https://www.frontiersin.org/journals/medicine/articles/10.3389/fmed.2022.916011/epub)).
3. SLE-progression figures vary enormously (0–42%) by cohort and criteria; record the range with the stratifiers (localized ~5%, generalized ~15%, pediatric higher, first year highest risk).
4. The second-line systemic therapy recommendations (methotrexate, thalidomide, retinoids) should be verified against the full S2k Part 2 guideline text (DOI 10.1111/ddg.14491); the retrieved snippets confirmed only the antimalarial/corticosteroid recommendations.
5. Several requested ontology IDs (NCIT treatment terms, NCBITaxon for dog, additional HP/GO/CL terms, HGNC IDs beyond TYK2/IRF5/ITGAM) were not looked up this session and are deliberately omitted rather than guessed; the CURIEs given in-text were each verified against retrieved database pages.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 40 |
| Resolved | 40 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 8 |
| Quoted claims found in source | 2 |
| Quoted claims **not** found in source | 6 |
| Quoted claims with nothing to check against | 2 |
| References weighed for topical relevance | 40 |
| On topic | 29 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:25827949` *(abstract only)*: "TRIM39/RPP21 read through transcript is a known mediator of the interferon response, a central pathway involved in the pathogenesis of CLE and SLE"
  - closest text in source: "For example, TRIM39/RPP21 read through transcript is a known mediator of the interferon response, a central pathway involved in the pathogenesis of CLE and systemic lupus erythematosus (SLE)"
- `PMC:PMC7249746` *(abstract only)*: "DLE (from capecitabine, systemic 5FU, tegafur, or UFT)"
  - closest text in source: "Systemic fluorouracil agents include not only 5-fluorouracil (5FU), but also capecitabine, tegafur, and uracil/tegafur (UFT)"
- `DOI:10.3389/fmed.2022.915828` *(abstract only)*: "delayed degradation and clearance leads to secondary, more pro-inflammatory, forms of cell death such as necroptosis, which results in the release of cell debris"
  - Text part not found as substring: 'delayed degradation and clearance leads to secondary, more pro-inflammatory, forms of cell death such as necroptosis, which results in the release of cell debris' (note: only abstract available for DOI:10.3389/fmed.2022.915828, full text may contain this excerpt)
- `DOI:10.3389/fmed.2022.915828` *(abstract only)*: "is now being questioned by new data"
  - Text part not found as substring: 'is now being questioned by new data' (note: only abstract available for DOI:10.3389/fmed.2022.915828, full text may contain this excerpt)
- `PMC:PMC7357847` *(abstract only)*: "Antimalarials remain the first-line systemic treatment, but many patients do not respond"
  - closest text in source: "Rituximab and Belimumab have efficacy in patients with systemic lupus erythematosus and severe active CLE"
- `PMC:PMC6309656` *(abstract only)*: "healthcare providers should be aware of the increased cancer risk in DLE patients, emphasizing the importance of regular skin examinations and sun protection"
  - closest text in source: "Therefore, discoid lupus inflammation promotes skin cancer in high-risk DLE patients, and blocking the inflammation may be critical for preventing this life-threatening complication of DLE."

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `PMC:PMC11108793`: "typically well-demarcated inflammatory plaques turn into atrophy, dyspigmentation, scarring"
  - Reference resolved but exposes no abstract or full text to search
- `DOI:10.1111/ddg.14491`: "first-line treatment in highly active and/or severe CLE"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 20 |
| Resolved | 15 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 3 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 13 |
| Terms named correctly | 13 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:90281` (1 mention)
- `ORPHA:535` (1 mention)

15 of 20 terms resolved to a current term; the rest could not be looked up either way.