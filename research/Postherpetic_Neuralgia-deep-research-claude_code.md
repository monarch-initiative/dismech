---
provider: claude_code
model: claude-fable-5, claude-haiku-5-5
cached: false
start_time: '2026-12-29T18:35:33.447064'
end_time: '2026-12-29T18:42:52.498023'
duration_seconds: 439.05
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Postherpetic Neuralgia
  mondo_id: MONDO:0041052
  category: Neurologic
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: PHN; post-herpetic neuralgia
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
  web_search_requests: 26
  num_turns: 29
  total_cost_usd: 3.71702515
  session_id: 0de02d92-b602-4603-8012-989248783282
  stop_reason: end_turn
  tool_calls: 86
  retrieval_calls: 86
  assistant_text_blocks: 5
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
citation_count: 90
reference_validation:
  total_references: 59
  verified: 59
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 3
  quotes_valid: 1
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMC:PMC5412850
  - PMC:PMC4685754
  relevance_assessed: 59
  on_topic: 33
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 55
  verified: 54
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 50
  labels_matching: 49
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: NCBITaxon:9544
    reported_labels:
    - Macaca mulatta
    - Simian varicella virus in macaques
    ontology_label: Macaca mulatta
  not_configured: 1
  not_configured_terms:
  - ORPHA:466673
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Postherpetic Neuralgia
- **MONDO ID:** MONDO:0041052 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** PHN; post-herpetic neuralgia
- **Category:** Neurologic

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Postherpetic Neuralgia** covering all of the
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

I'll research Postherpetic Neuralgia comprehensively. First, let me load the web search tool and begin retrieving sources.

Good progress. Now let me search for genetics, mechanisms detail, animal models, and epidemiology numbers.

Let me now search for identifiers/ontology terms, prevention evidence, quality-of-life data, and interventional treatments.

Now let me look up ontology terms via OLS and continue topic searches in parallel.

All research retrieved. Here is the comprehensive report.

---

# Disease Characteristics Research Report: Postherpetic Neuralgia

**Target:** Postherpetic neuralgia (PHN) — MONDO:0041052 (postherpetic neuralgia), confirmed by lookup in OLS and in NCBI MedGen ([MedGen 18589](https://ncbi.nlm.nih.gov/medgen/18589)).

**Interpretation note:** The template fields for causal gene and OMIM are "not recorded," and this is correct — PHN is **not a Mendelian disease and has no causal gene or OMIM entry**. It is an acquired, infection-triggered chronic neuropathic pain condition caused by reactivation of varicella-zoster virus — NCBITaxon:10335 (Human alphaherpesvirus 3) — from sensory ganglia, with multifactorial (age, immune, and polygenic) susceptibility. All sections below are written on that basis; genetic sections report susceptibility evidence rather than causal variants. All ontology identifiers in this report were looked up this session via the EBI Ontology Lookup Service or NCBI MedGen; where no verified term was found, none is given.

---

## 1. Disease Information

**Overview.** Postherpetic neuralgia is persistent dermatomal neuropathic pain following herpes zoster (shingles) — MONDO:0005609 (herpes zoster) — which is itself caused by reactivation of latent varicella-zoster virus (VZV) in sensory ganglia. The most common operational definition is pain persisting **≥90 days after rash onset**, though definitions in the literature range from 1 to 6 months, and reviewers note that "all definitions of postherpetic neuralgia are arbitrary" ([PMC5412850](https://pmc.ncbi.nlm.nih.gov/articles/PMC5412850); [AAFP Clinical Evidence Handbook, 2011](https://www.aafp.org/pubs/afp/issues/2011/0915/p690.html)). PHN is the most common complication of zoster and disproportionately affects older adults ([PMC2779987](https://pmc.ncbi.nlm.nih.gov/articles/PMC2779987)).

**Identifiers** (all retrieved this session):
| System | Identifier | Source |
|---|---|---|
| MONDO | MONDO:0041052 (postherpetic neuralgia) | OLS lookup; [MedGen 18589](https://ncbi.nlm.nih.gov/medgen/18589) |
| MeSH | D051474 ("Neuralgia, Postherpetic"; tree C10.668.829.600.550, C23.888.592.612.664.550) | [MeSH browser](https://meshb.nlm.nih.gov/record/ui?ui=D051474) |
| Orphanet | ORPHA:466673 | [MedGen 18589](https://ncbi.nlm.nih.gov/medgen/18589) |
| UMLS | C0032768 | MedGen |
| SNOMED CT | 2177002 | MedGen |
| ICD-10-CM | B02.29 ("Other postherpetic nervous system involvement", the billable US code used for PHN); the WHO neurology code G53.0 (postherpetic neuralgia) also appears in code references. Postherpetic polyneuropathy is separately coded B02.23 | [icdlist.com B02.29](https://icdlist.com/icd-10/B0229); [sprypt code reference](https://codes.sprypt.com/codes/B02.29) |
| ICD-11 | Not confirmed in retrieved sources — verify in the WHO ICD-11 browser | — |
| OMIM | None (not a Mendelian entity) | — |

**Synonyms:** PHN; post-herpetic neuralgia; postherpetic neuralgia; "Neuralgia, Postherpetic" (MeSH heading).

**Data provenance:** Information below is derived from aggregated disease-level resources (systematic reviews, Cochrane reviews, cohort studies, trial reports), not individual patient EHR data.

## 2. Etiology

**Causal factor.** PHN is caused by reactivation of latent VZV — NCBITaxon:10335 (Human alphaherpesvirus 3) — from dorsal root or cranial nerve ganglia. The landmark Gilden review states that "a declining cell-mediated immunity to varicella zoster virus (VZV) with advancing age or immunosuppression results in virus reactivation from latently infected human ganglia anywhere along the neuraxis," producing zoster and its complications including PHN (Gilden et al., PMID 19946620, [PMC2782836](https://pmc.ncbi.nlm.nih.gov/articles/PMC2782836); see also PMID 18657721, [PubMed](https://pubmed.ncbi.nlm.nih.gov/18657721/)). PHN itself arises from the neural injury and inflammation inflicted during the zoster episode (see §6).

**Risk factors for PHN among zoster patients** (human clinical evidence):
- **Older age** — the dominant, universally replicated risk factor. In UK general practice data, PHN developed in >20% of zoster patients aged 60–65, with little risk under age 50 ([AAFP 2011](https://www.aafp.org/pubs/afp/issues/2011/0915/p690.html)); the Icelandic long-term cohort found only 1.8% risk (all mild) in patients under 60 ([PMC1905461](https://pmc.ncbi.nlm.nih.gov/articles/PMC1905461)).
- **Severity features of acute zoster** — greater acute pain, greater rash severity, and prodromal pain were confirmed as risk factors in the 2016 Forbes systematic review/meta-analysis in *Pain* ([PMC4685754](https://pmc.ncbi.nlm.nih.gov/articles/PMC4685754)); earlier case-base work by Choo et al. examined patient, disease, and treatment factors at 1–2 months post-zoster (PMID 9183233, [PubMed](https://pubmed.ncbi.nlm.nih.gov/9183233/)); Dutch general-practice data also assessed risk indicators (Opstelten et al., PMID 12356697, [PubMed](https://pubmed.ncbi.nlm.nih.gov/12356697/)).
- **Ophthalmic (trigeminal V1) zoster** carries higher PHN risk than other dermatomes (trigeminal PHN review, PMID 38261232, per [Springer/Curr Pain Headache Rep](https://link.springer.com/content/pdf/10.1007/s11916-023-01209-z.pdf)).
- **Comorbidity signals:** the Forbes meta-analysis found single-study evidence for systemic lupus erythematosus, recent trauma, and personality-disorder symptoms, and **no** evidence for depression or cancer as PHN risk factors ([PMC4685754](https://pmc.ncbi.nlm.nih.gov/articles/PMC4685754)). A 2025 meta-analysis reported tumors, chronic kidney disease, and high viral load as independent risk factors ([PMC12521459](https://pmc.ncbi.nlm.nih.gov/articles/PMC12521459)).
- **Genetic risk factors:** see §4. Evidence is limited; HLA-B*44:03 is the most specific reported association.

**Protective factors:**
- **Vaccination (environmental/immunological, strongest evidence):** recombinant zoster vaccine (RZV, Shingrix) showed 97.2% efficacy against herpes zoster in adults ≥50 (ZOE-50) and 91.3% (95% CI 86.8–94.5) in pooled adults ≥70, with **88.8–91.2% efficacy against PHN** (ZOE-70 pooled analysis, PMID 27626517, [PubMed](https://pubmed.ncbi.nlm.nih.gov/27626517/); [NEJM PDF](https://sites.bu.edu/geriatricsfellowship/files/2017/02/zostersubunitNEJM.pdf); [NPS bulletin](https://www.nps.org.au/assets/AP/pdf/p173-Recombinant-varicella-zoster.pdf)). The earlier live zoster vaccine reduced PHN incidence by 66.5% and zoster incidence by 51.3% in the Shingles Prevention Study of 38,546 adults ≥60 (Oxman et al. 2005, [NEJM PDF](https://teams.semel.ucla.edu/sites/default/files/publications/June%202005%20-%20A%20Vaccine%20to%20Prevent%20Herpes%20Zoster.pdf); NCT00007501, [ClinicalTrials.gov](https://clinicaltrials.gov/study/NCT00007501); restated in Oxman & Levin, PMID 18419402, [PubMed](https://pubmed.ncbi.nlm.nih.gov/18419402/)).
- **Intact cell-mediated immunity** is the physiological protective factor against reactivation (PMID 19946620); nonhuman primate studies show CD4 T-cell depletion triggers varicella-virus reactivation (see §15).
- No genetic protective variants for PHN were identified in retrieved sources.

**Gene–environment interaction.** The central interaction is between host immunogenetics and age-related immune decline acting on a latent viral infection: immunosenescence or iatrogenic immunosuppression permits reactivation (PMID 19946620), while HLA class I variation (e.g., HLA-B*44:03) may shape whether ganglionic damage progresses to chronic pain ([Korean HLA study](https://eld.bl.uk/catalog/100037212872_0x000001)). No formal GxE studies (CTD/PheGenI-style) for PHN were retrieved.

## 3. Phenotypes

PHN is defined by a single core phenotype — chronic dermatomal neuropathic pain — with characteristic sensory sub-phenotypes and secondary behavioral/functional phenotypes. HPO terms below were verified via OLS this session.

| Phenotype | Type | HPO term | Characteristics / frequency | Evidence |
|---|---|---|---|---|
| Chronic dermatomal pain (burning, aching, throbbing; may be constant or paroxysmal/lancinating) | Symptom | HP:0012532 (Chronic pain); HP:6000040 (Neuropathic pain) | Defining feature, 100% by definition; adult/late-onset; severity variable, slowly improving in most | [PMC5412850](https://pmc.ncbi.nlm.nih.gov/articles/PMC5412850); Fields et al. 1998 ([DOAJ](https://doaj.org/article/a2bb80a93e70419c9080d191987db286)) |
| Mechanical (dynamic tactile) allodynia — pain from light touch, clothing | Clinical sign | HP:0012533 (Allodynia) | Very common; a hallmark sign; severity correlates inversely with cutaneous innervation loss in one quantitative study | [MedGen C0458247](https://ncbi.nlm.nih.gov/medgen/C0458247); Fields 1998; [PMC4523825](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4523825/) |
| Hyperalgesia | Clinical sign | HP:0012534 (Dysesthesia) — OLS lists "Hyperalgesia" as an exact synonym of this term; no standalone HP hyperalgesia term found | Common in "irritable nociceptor" subtype | Fields 1998 |
| Sensory loss in affected dermatome (thermal/tactile deficits) | Clinical sign | HP:0033748 (Hypoesthesia) | Common, especially in deafferentation subtype; QST-defined sensory profiles distinguish subgroups | Fields 1998; [PMC6344136](https://pmc.ncbi.nlm.nih.gov/articles/PMC6344136) |
| Paresthesia / dysesthesia | Symptom | HP:0003401 (Paresthesia); HP:0012534 (Dysesthesia) | Common accompaniment | PMID 18166461 ([PubMed](https://pubmed.ncbi.nlm.nih.gov/18166461/)) |
| Postherpetic itch | Symptom | HP:0000989 (Pruritus) | Recognized variant/accompaniment of PHN | PMID 18166461 |
| Hyperesthesia | Clinical sign | HP:0100963 (Hyperesthesia) | Variable | Fields 1998 |
| Sleep disturbance | Behavioral | HP:0100785 (Insomnia) | Sleep was among the highest ZBPI interference domains (mean 6.5/10 in PHN vs 4.9 in acute zoster) | [PMC3397124](https://pmc.ncbi.nlm.nih.gov/articles/PMC3397124); [Springer HRQoL](https://link.springer.com/doi/10.1186/1477-7525-12-92) |
| Depression/anxiety, reduced mood and enjoyment of life | Behavioral | HP:0000716 (Depression) | "Anxiety and depression, enjoyment of life, mood and sleep were most frequently affected during the postherpetic neuralgia period" | [PMC5762777](https://pmc.ncbi.nlm.nih.gov/articles/PMC5762777) |
| Appetite loss/weight loss (part of classic PHN morbidity in elderly) | Symptom | HP:0002039 (Anorexia) | Reported in burden-of-illness literature; frequency not quantified in retrieved sources | [PMC2779987](https://pmc.ncbi.nlm.nih.gov/articles/PMC2779987) |

**Onset/progression:** adult and predominantly late-onset (after zoster); pain is typically most severe early and improves slowly; course is chronic and gradually remitting in most, persistent in a minority (§8, §11). No laboratory-abnormality phenotypes define PHN; diagnosis is clinical.

**Quality-of-life impact.** In a European survey, the highest pain-interference scores in PHN were sleep (6.5), normal work (6.1), and mood (5.9), and 70% of employed PHN patients stopped working during the illness ([PMC3397124](https://pmc.ncbi.nlm.nih.gov/articles/PMC3397124)). A multicentre prospective cohort found "persistent pain and marked long-term reduction in health-related quality of life," with lower SF-12 physical and mental scores ([Health Qual Life Outcomes 2014](https://link.springer.com/content/pdf/10.1186/1477-7525-12-92.pdf)). Pain severity correlates with interference with daily activities ([PMC2905321](https://pmc.ncbi.nlm.nih.gov/articles/PMC2905321)). The Zoster Brief Pain Inventory (15 items; 4 severity + 7 interference domains scored 0–10) is the standard instrument ([PMC5762777](https://pmc.ncbi.nlm.nih.gov/articles/PMC5762777)).

## 4. Genetic / Molecular Information

**Causal genes: none.** PHN has no Mendelian causal gene, no OMIM entry, no pathogenic ClinVar variants, no chromosomal abnormalities, and germline/somatic classification is not applicable. The "genetics" of PHN is limited, small-sample susceptibility evidence:

- **HLA-B*44:03 (HLA class I):** a Korean study of 66 PHN patients vs 54 zoster-without-PHN patients and 235 controls found "only the frequency of HLA-B*44 was significantly increased in PHN patients compared to that in HZ patients and the change was due to HLA-B*44:03," suggesting this allele (or a linked MHC gene) influences progression from zoster to PHN rather than zoster susceptibility itself ([Korean HLA study](https://eld.bl.uk/catalog/100037212872_0x000001)). Earlier HLA–PHN work was done only in Japanese populations.
- **Japanese GWAS (small):** in 89 PHN patients vs 282 controls, *PRKCQ* was related to chronic pain susceptibility and an *ABCC4*-region variant (rs4773840) to PHN specifically; secondary analysis flagged *KIF1B*, *PRKCE*, and *CXCR4* as candidates ([PMC8822450](https://pmc.ncbi.nlm.nih.gov/articles/PMC8822450); [PMC article pmid/33685280](https://pmc.ncbi.nlm.nih.gov/articles/pmid/33685280)). I could not verify HGNC IDs for these genes this session, so none are given.
- **Zoster susceptibility (not PHN):** a 2015 study found HLA-region variation associated with susceptibility to herpes zoster, and an IL-10 promoter polymorphism study exists in Koreans ([MedlinePlus Genetics](https://medlineplus.gov/genetics/condition/shingles)).
- **Exploratory:** a FinnGen PHN analysis (144 cases) was explicitly exploratory; a Mendelian-randomization study implicated circulating inflammatory proteins including IL-18 ([Frontiers in Neurology 2024](https://frontiersin.org/journals/neurology/articles/10.3389/fneur.2024.1405694/pdf)).

All of this is small-sample, mostly East Asian, and unreplicated. **Modifier genes, epigenetic marks, and chromosomal abnormalities:** no established findings were retrieved; disease-level epigenetic data for PHN are not available in the sources found.

## 5. Environmental Information

- **Infectious agent (primary):** NCBITaxon:10335 (Human alphaherpesvirus 3) — varicella-zoster virus, a human alphaherpesvirus that establishes lifelong latency in sensory ganglia after primary infection (chickenpox) (PMID 19946620; PMID 18657721).
- **Immunosuppression:** iatrogenic immunosuppression and immunocompromising disease promote VZV reactivation (PMID 19946620); the 2025 meta-analysis adds tumors and chronic kidney disease as PHN risk factors ([PMC12521459](https://pmc.ncbi.nlm.nih.gov/articles/PMC12521459)).
- **Trauma:** recent trauma was associated with PHN in single-study evidence ([PMC4685754](https://pmc.ncbi.nlm.nih.gov/articles/PMC4685754)).
- **Lifestyle factors:** no robust lifestyle risk or protective factors (smoking, diet, exercise, alcohol) for PHN were identified in the retrieved literature; this section is genuinely sparse in the evidence base.
- **Toxins/occupational/radiation:** no established associations retrieved (experimentally, X- and gamma-irradiation reactivate simian varicella virus in macaques — model evidence only; [PMC6340024](https://pmc.ncbi.nlm.nih.gov/articles/PMC6340024)).

## 6. Mechanism / Pathophysiology

**Causal chain (initiating event → clinical manifestation):**

1. Primary VZV infection (varicella) **leads to** lifelong viral latency in dorsal root ganglia — UBERON:0000044 (dorsal root ganglion) — and trigeminal ganglia — UBERON:0001675 (trigeminal ganglion) (PMID 18657721).
2. Age-related decline in VZV-specific cell-mediated immunity (immunosenescence) or immunosuppression **results in** viral reactivation in the ganglion (PMID 19946620; demonstrated causally in macaques by CD4 T-cell depletion, [PMC4394654](https://pmc.ncbi.nlm.nih.gov/articles/PMC4394654)-adjacent SVV literature, §15).
3. Reactivated virus replicates in the ganglion and travels anterogradely along sensory axons to skin — UBERON:0002097 (skin of body) — **causing** ganglionitis, dermatomal rash, and acute neuritis (herpes zoster) (PMID 19946620; axonal transport to skin shown for SVV, PMID 35746639, [PubMed](https://pubmed.ncbi.nlm.nih.gov/35746639/)).
4. Viral cytopathology plus the inflammatory response **result in** hemorrhagic necrosis/cell loss, axon and myelin loss, and fibrosis in the sensory ganglion, and degeneration of peripheral afferents — demonstrated at autopsy: dorsal horn atrophy and ganglion cell/axon/myelin loss with fibrosis were found **only** in patients with persistent pain, not in zoster patients without pain (Watson et al. 1988, 1991; [1988 case record](https://bvbvf1.bib-bvb.de/vufind/PrimoRecord/cdi_proquest_miscellaneous_78456699); [1991 follow-up](https://scilit.net/publications/716b9d5ca93f3b2afd1545b89364e876)). Inflammatory infiltrates persist in affected human DRG years after rash ([Frontiers Microbiol 2019](https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2019.02117/pdf)). Zoster of a single ganglion damages up to five dorsal-horn segments, explaining pain beyond one dermatome ([Springer pathology chapter](https://rd.springer.com/chapter/10.1007/978-3-319-44348-5_12)).
5. Peripheral nerve injury **leads to** (branch A) **peripheral sensitization** — abnormally sensitized, spontaneously active unmyelinated C-nociceptors ("irritable nociceptors," typically with minimal sensory loss) — and/or (branch B) **deafferentation** — loss of C-fiber input with up to ~80% reduction of intraepidermal nerve-fiber density in affected skin ([PMC10578423](https://pmc.ncbi.nlm.nih.gov/articles/PMC10578423); Fields, Rowbotham & Baron 1998, [DOAJ](https://doaj.org/article/a2bb80a93e70419c9080d191987db286)).
6. Both branches **result in central sensitization** of dorsal-horn neurons — UBERON:0002256 (dorsal horn of spinal cord). In branch B, allodynia is proposed (inferred, not directly demonstrated in humans) to arise from "formation of new connections between nonnociceptive large diameter primary afferents and central pain transmission neurons"; in the most severe deafferentation cases, pain is attributed to "increased spontaneous activity in deafferented central neurons and/or reorganization of central connections" (Fields 1998). The mechanisms may coexist in one patient. A competing "ectopic pacemaker" hypothesis (Devor 2018) argues DRG ectopic firing better fits response latencies and nerve-block findings ([PMC6344138](https://pmc.ncbi.nlm.nih.gov/articles/PMC6344138)).
7. Spinal glial activation **sustains** central sensitization (model-organism evidence): in the rat VZV model, spinal astrocytes — CL:0000127 (astrocyte); GO:0048143 (astrocyte activation) — were dramatically activated at 2 weeks post-infection, and astrocyte inhibition (not microglial — CL:0000129 (microglial cell); GO:0001774 (microglial cell activation) — inhibition) attenuated allodynia and spinal sensitization ([PMC3182161](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3182161/)).
8. Chronic nociceptive drive **leads to** supraspinal structural/functional remodeling: reduced total gray-matter volume (512.9 ± 53.1 vs 565.3 ± 53.5 mL in one VBM cohort), changes in insula, middle frontal gyrus, cerebellum, parahippocampal gyrus, default-mode network disruption — partially **reversible** after 6 months of pain relief (anterior cingulate, frontal lobe, thalamus, temporal lobe) ([PMC10528961](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10528961/); [PMC7210030](https://pmc.ncbi.nlm.nih.gov/articles/PMC7210030); [J Pain Res 2020](https://www.dovepress.com/functional-and-structural-changes-in-postherpetic-neuralgia-brain-befo-peer-reviewed-article-JPR)). These imaging findings are from small, single-center studies.
9. The combined peripheral and central abnormalities **manifest clinically as** chronic spontaneous pain, allodynia, hyperalgesia, and sensory loss. Reviews emphasize the pathophysiology "may well be multifactorial," and mechanisms of spontaneous pain and allodynia "remain uncertain" (PMID 23109810, [PubMed](https://pubmed.ncbi.nlm.nih.gov/23109810/); PMID 18166461).

**Checklist detail.** *Cellular processes:* neuroinflammation — GO:0150076 (neuroinflammatory response); neuronal cell death in ganglia (GO:0006915 (apoptotic process) is the relevant process term; the autopsy literature describes necrosis and cell loss rather than confirmed apoptosis); demyelination (loss of GO:0042552 (myelination)) in nerve, root, and dorsal horn (Watson 1991). *Immune involvement:* persistent T-cell — CL:0000084 (T cell) — infiltrates in DRG years post-zoster; elevated Langerhans cell density and skin-homing memory T cells in PHN skin ([Frontiers Immunol 2026 study](https://www.frontiersin.org/journals/immunology/articles/10.3389/fimmu.2026.1813643/full)). *Protein/channel dysfunction:* a large cohort assessed cutaneous Nav1.7 alongside nerve-fiber loss ([record](https://heibib.ub.uni-heidelberg.de/search/Record/1898409536)); sensitized TRPV1⁺ nociceptors are the target of the capsaicin 8% patch (treatment-logic inference). *Skin pathology:* ophthalmic PHN shows reduced epidermal and dermal myelinated fiber density with **spared autonomic innervation** ([PMC4523825](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4523825/)); notably, a recent large bilateral-biopsy study found **no correlation** of intraepidermal nerve-fiber density with baseline pain and frequent contralateral fiber loss ([PMC10578423](https://pmc.ncbi.nlm.nih.gov/articles/PMC10578423)), so fiber loss is a marker of injury, not a linear pain predictor. *Emerging:* a 2025 mini-review explores gut microbiota/metabolite contributions (PMID 40129863, exploratory). *Omics:* no established human transcriptomic/proteomic/metabolomic PHN signatures were retrieved; ganglion transcriptome remodeling after reactivation is documented in the simian model ([PMC5559639](https://pmc.ncbi.nlm.nih.gov/articles/PMC5559639)).

## 7. Anatomical Structures Affected

- **Primary:** sensory ganglia — UBERON:0000044 (dorsal root ganglion), including UBERON:0002835 (thoracic dorsal root ganglion) (thoracic dermatomes are classically affected, e.g., Watson's T7–8 case), and UBERON:0001675 (trigeminal ganglion) (ophthalmic division; highest PHN risk); peripheral sensory nerves — UBERON:0000010 (peripheral nervous system); affected dermatomal skin — UBERON:0002097 (skin of body). (The UBERON term labeled "dermatome," UBERON:0004016, denotes the embryonic somite derivative, not the sensory skin zone; the sensory-zone concept maps to UBERON:0007121 (skin nerve field).)
- **Secondary/central:** spinal cord — UBERON:0002240 (spinal cord) — specifically UBERON:0002256 (dorsal horn of spinal cord), atrophic over up to five segments ipsilaterally in autopsied PHN cases (Watson 1988/1991); brain regions remodeled by chronic pain (insula, anterior cingulate, thalamus, frontal/temporal cortex — small-study imaging evidence, §6 step 8).
- **Body system:** nervous system (sensory); skin is the site of the antecedent rash and of residual scarring/sensory abnormality.
- **Cell level:** primary sensory neurons including nociceptors (no suitable generic CL term found in OLS this session — only regional DRG-neuron subtypes exist); satellite glia (no CL match found); spinal CL:0000127 (astrocyte) and CL:0000129 (microglial cell) (model evidence); epidermal CL:0000312 (keratinocyte) (site of VZV replication in skin) and infiltrating CL:0000084 (T cell).
- **Subcellular:** VZV latency involves the neuronal nucleus (viral genome maintenance); no PHN-specific subcellular compartment pathology beyond axon/myelin degeneration was retrieved — stated as a gap rather than filled from memory.
- **Lateralization:** strictly **unilateral** in typical cases, confined to the dermatome(s) of the affected ganglion — though biopsy studies show subclinical **contralateral** nerve-fiber loss ([PMC10578423](https://pmc.ncbi.nlm.nih.gov/articles/PMC10578423)).

## 8. Temporal Development

- **Onset:** geriatric predominance; PHN onset is continuous with (or shortly after) the acute zoster episode; by convention it is diagnosed when pain persists past 90 days from rash onset ([PMC5412850](https://pmc.ncbi.nlm.nih.gov/articles/PMC5412850)). Essentially never congenital/pediatric; rare under age 50.
- **Course:** chronic, slowly remitting. In an older-adult cohort (>60 y): 18% had mild pain and 6% moderate-severe pain at 3 months; at 1 year, 8% mild and 2% moderate; none severe after 12 months ([mdedge prognosis review](https://mdedge.com/content/what-prognosis-postherpetic-neuralgia); [MOspace](https://mospace.umsystem.edu/items/bb5481d8-3e62-4212-b7aa-5d5346b0f685)).
- **Long-term persistence:** once PHN has lasted >1 year, ~50% still have significant pain, and ~50% recover or achieve medication control at a median 2 years' follow-up ([AAFP 2011](https://www.aafp.org/pubs/afp/issues/2011/0915/p690.html)). About 2% of UK zoster patients had pain >5 years. In 7-year Icelandic follow-up of those with pain beyond 12 months: 7 resolved completely, 5 improved/mild, 1 had ongoing moderate pain ([PMC1905461](https://pmc.ncbi.nlm.nih.gov/articles/PMC1905461)).
- **Remission/recurrence:** remission is usually spontaneous and gradual; no recurrence was found among 183 patients whose pain had resolved by 1 year ([PMC1905461](https://pmc.ncbi.nlm.nih.gov/articles/PMC1905461)).
- **Critical period:** the acute zoster window (antivirals within 72 h of rash for acute disease; vaccination **before** zoster) is the main intervention window — though antivirals have not been shown to prevent PHN (§13).

## 9. Inheritance and Population

- **Inheritance pattern:** none — PHN is acquired/multifactorial. Penetrance, expressivity, anticipation, germline mosaicism, founder effects, consanguinity, and carrier frequency are **not applicable**. (Family history has been discussed as a risk factor for zoster itself, [NBK493198](https://www.ncbi.nlm.nih.gov/books/NBK493198/).)
- **Zoster incidence (the at-risk pool):** ~4–13 per 1,000 person-years depending on population and age: South Korea overall 10.4/1,000 PY (women 12.6, men 8.3) ([PMC5396250](https://pmc.ncbi.nlm.nih.gov/articles/PMC5396250)); US MarketScan 5.25 (women) vs 3.66 (men) ([PMC4248595](https://pmc.ncbi.nlm.nih.gov/articles/PMC4248595)); Madrid 5.95 vs 4.11; in adults ≥50, systematic review ranges 6.05–12.8 (women) vs 4.30–8.5 (men) ([BMC Infect Dis](https://link.springer.com/doi/10.1186/s12879-015-1262-8)); Japan SHEZ 12.8 vs 8.5, HR 1.5 ([J Epidemiol](https://www.jstage.jst.go.jp/article/jea/25/10/25_JE20140210/_article)). Age-specific zoster incidence is similar across North America, Europe, and Asia-Pacific ([PMC4067812](https://pmc.ncbi.nlm.nih.gov/articles/4067812)).
- **PHN proportion:** 5% to >30% of zoster cases develop PHN, the wide range reflecting definitions, populations, and vaccination status ([PMC7368161](https://pmc.ncbi.nlm.nih.gov/articles/PMC7368161); [PMC5412850](https://pmc.ncbi.nlm.nih.gov/articles/PMC5412850)); >20% of zoster patients aged 60–65 in UK data ([AAFP 2011](https://www.aafp.org/pubs/afp/issues/2011/0915/p690.html)). A widely cited "48% at one year in over-70s" figure is likely an overestimate from a referral-center cohort ([AAFP 2011](https://www.aafp.org/pubs/afp/issues/2011/0915/p690.html)).
- **Sex:** zoster is more common in women (≈1.2–1.5×), but in the Japanese SHEZ cohort "PHN incidence did not differ markedly between the sexes" ([J Epidemiol](https://www.jstage.jst.go.jp/article/jea/25/10/25_JE20140210/_article)).
- **Age distribution:** risk rises steeply after 50–60; PHN is rare and mild below 60 ([PMC1905461](https://pmc.ncbi.nlm.nih.gov/articles/PMC1905461)).
- **Geography/ethnicity:** no established PHN-specific geographic or ethnic prevalence differences retrieved; genetic association data are mostly East Asian (§4).

## 10. Diagnostics

PHN is a **clinical diagnosis**: unilateral dermatomal pain persisting ≥90 days after a documented zoster rash, usually with sensory signs (allodynia, hyperalgesia, hypoesthesia) in the same dermatome ([PMC5412850](https://pmc.ncbi.nlm.nih.gov/articles/PMC5412850); Feller et al., PMID 29359044). There are no standard confirmatory laboratory tests, imaging requirements, or society-codified diagnostic criteria beyond the temporal definition.

- **Clinical/sensory testing:** bedside sensory examination; **quantitative sensory testing (QST)** characterizes somatosensory profiles and mechanistic subtypes (irritable-nociceptor vs deafferentation patterns) ([PMC6344136](https://pmc.ncbi.nlm.nih.gov/articles/PMC6344136); Fields 1998) — research/phenotyping use rather than routine diagnosis.
- **Skin biopsy (research):** intraepidermal nerve-fiber density is reduced (historically up to 80% vs contralateral), but IENFD does not correlate with pain intensity and is not a diagnostic criterion ([PMC10578423](https://pmc.ncbi.nlm.nih.gov/articles/PMC10578423)).
- **Biomarkers:** none validated; candidate work includes cutaneous Nav1.7 assessment ([cohort record](https://heibib.ub.uni-heidelberg.de/search/Record/1898409536)) and circulating inflammatory proteins (MR study, §4).
- **Genetic testing:** **not indicated** — no WGS/WES/panel/karyotype/CMA/FISH/mtDNA/repeat testing has any role in PHN.
- **Imaging/electrophysiology:** research fMRI/VBM findings exist (§6) but are not diagnostic; routine imaging serves only to exclude other causes.
- **Differential diagnosis:** other dermatomal/neuropathic pain (e.g., radiculopathy), trigeminal neuralgia for facial cases — classical trigeminal neuralgia is distinguished by paroxysmal triggered attacks without the antecedent zoster rash (PMID 29359044, [PubMed](https://pubmed.ncbi.nlm.nih.gov/29359044/)); zoster sine herpete can complicate diagnosis where no rash was observed (Gilden review, PMID 19946620).
- **Screening:** not applicable for asymptomatic individuals; the relevant upstream program is zoster vaccination (§13).

## 11. Outcome / Prognosis

- **Mortality:** PHN is not directly fatal; no disease-specific mortality figures were retrieved and survival metrics are not the relevant outcome frame.
- **Morbidity:** substantial — among the most feared complications of zoster in the elderly, driving sleep loss, mood disorder, loss of work (70% of employed patients stopped working), social withdrawal, and long-term HRQoL reduction (§3 QoL data; [PMC3397124](https://pmc.ncbi.nlm.nih.gov/articles/PMC3397124); [HRQoL cohort](https://link.springer.com/doi/10.1186/1477-7525-12-92)).
- **Recovery potential:** most cases improve within the first year (§8 numbers); after 1 year of persistence, ~50% keep significant pain; a small minority (~2% of zoster cases) have pain >5 years ([AAFP 2011](https://www.aafp.org/pubs/afp/issues/2011/0915/p690.html); [PMC1905461](https://pmc.ncbi.nlm.nih.gov/articles/PMC1905461)).
- **Prognostic factors:** older age (strongest); severity of acute pain/rash and prodrome; ophthalmic location; comorbid immunocompromise ([PMC4685754](https://pmc.ncbi.nlm.nih.gov/articles/PMC4685754); PMID 38261232). No validated prognostic molecular biomarkers.
- **Complications:** chronic insomnia, depression/anxiety, functional disability; treatment-related adverse events (dizziness, somnolence, edema from gabapentinoids; §12).

## 12. Treatment

PHN management is symptomatic pharmacotherapy, escalating to topical, opioid, and interventional options. Only a minority of patients achieve good relief with any single drug: a Cochrane overview concluded NNTs of roughly 4–10 for ≥50% pain relief across antiepileptics, and "only a minority of people achieved acceptably good pain relief" (PMID 24217986, [PubMed](https://pubmed.ncbi.nlm.nih.gov/24217986/)).

**First-line systemic** ([Drugs & Aging 2012 review](https://link.springer.com/article/10.1007/s40266-012-0014-3); AAN practice parameter via [AAFP 2005](https://www.aafp.org/afp/2005/0215/p808)):
- **Gabapentinoids** — CHEBI:42797 (gabapentin) (NCIT:C1108 (Gabapentin)): Cochrane NNT 6.9 (95% CI 5.5–9.4) for ≥50% relief at ≥1,800 mg/day (7 studies, 2,031 participants, moderate certainty); harms: dizziness (NNH 8), somnolence (NNH 11), ataxia (NNH 13), edema (NNH 21) ([Cochrane CD007938 SoF table](https://pmc.ncbi.nlm.nih.gov/articles/PMC6452908/table/CD007938-tbl-0001); [AAFP summary](https://www.aafp.org/pubs/afp/issues/2015/1201/od1.html)). CHEBI:64356 (pregabalin): at 300 mg/day, 32% vs 13% achieved ≥50% relief, NNTB 5.3 (3.9–8.1); somnolence 32% vs 11%, dizziness 23% vs 8.6% (Cochrane 2019, PMID 30673120, [PubMed](https://pubmed.ncbi.nlm.nih.gov/30673120/)). Mechanism: α2δ calcium-channel ligands.
- **Tricyclic antidepressants** — CHEBI:2666 (amitriptyline), CHEBI:7640 (nortriptyline): amitriptyline, but not lorazepam, relieved PHN in a 1988 RCT; first shown effective in a 1982 placebo-controlled trial ([capsaicin/TCA search sources](https://pmc.ncbi.nlm.nih.gov/articles/PMC5038568)). Grouped as first-line in the 2012 review.
- **Topical lidocaine 5% patch** — CHEBI:6456 (lidocaine): first-line, faster onset than systemic first-line agents; a head-to-head trial vs pregabalin showed similar relief but formally failed its noninferiority criterion (PMID 22182397, [PubMed](https://pubmed.ncbi.nlm.nih.gov/22182397/)).

**Second/third-line:** opioids — CHEBI:7852 (oxycodone), CHEBI:17303 (morphine) — and CHEBI:9648 (tramadol); topical CHEBI:3374 (capsaicin) — the 8% patch gives ≥30–50% relief to ~10% more patients than control, NNT 10–12, moderate-quality evidence (Cochrane CD007393, [PMC6464756](https://pmc.ncbi.nlm.nih.gov/articles/PMC6464756); anchor trial NGX-4010, 402 patients, single 60-min application with sustained relief, PMID 18977178, [PubMed](https://pubmed.ncbi.nlm.nih.gov/18977178/)). CHEBI:36796 (duloxetine) is used for neuropathic pain generally (no PHN-specific NNT retrieved).

**Interventional** (NeuPSIG interventional recommendations, PMID 23748119, [PubMed](https://pubmed.ncbi.nlm.nih.gov/23748119/); 2019 systematic review of PHN RCTs, [aminer record](https://aminer.org/pub/5cf39e633a55aca1c4cb1371/interventional-treatments-for-postherpetic-neuralgia-a-systematic-review)): the 2019 review recommends **first** (balancing invasiveness/cost/safety) subcutaneous botulinum toxin A, subcutaneous triamcinolone, transcutaneous electrical nerve stimulation — NCIT:C21032 (Transcutaneous Electrical Nerve Stimulation) — peripheral nerve stimulation, and stellate ganglion block — NCIT:C157953 (Peripheral Nerve Block) is the nearest NCIT intervention term; **spinal cord stimulation** — NCIT:C21023 (Spinal Cord Stimulation) — for persistent severe pain (described elsewhere as established for pharmacoresistant PHN, [PMC8061658](https://pmc.ncbi.nlm.nih.gov/articles/PMC8061658), though RCT support is lacking per an evidence-based case report); **intrathecal methylprednisolone** carries safety concerns and its effectiveness is "controversial" ([Frontiers Pain Res 2024](https://www.frontiersin.org/journals/pain-research/articles/10.3389/fpain.2024.1485113/pdf)). The review concluded evidence is "insufficient for determining the single best interventional treatment." Overall strategy: NCIT:C201959 (Pain Management).

**Advanced/experimental:**
- **Crisugabalin (HSK16149)**, a selective α2δ ligand: Chinese Phase 3 RCT NCT05140863 (366 adults, 48 centers, 40/80 mg/day vs placebo, 12 weeks) met its primary endpoint with significant pain-score reduction and good tolerability; published JAMA Dermatology 2024 (PMID 39320907, [PubMed](https://pubmed.ncbi.nlm.nih.gov/39320907/); [HCPLive](https://hcplive.com/view/crisugabalin-provides-significant-pain-improvements-in-adults-with-postherpetic-neuralgia)).
- **EMA401** (angiotensin II type 2 receptor antagonist): Novartis EMPHENE dose-ranging study (EudraCT 2016-000280-16) completed; a Phase 2 study NCT02426411 was withdrawn; no outcome data retrieved ([EU CTR](https://www.clinicaltrialsregister.eu/ctr-search/trial/2016-000280-16/results)).
- **Gene-therapy-adjacent (preclinical only):** HSV-vector-delivered preproenkephalin reduced VZV-induced pain in the rat model ([PMC4324603](https://pmc.ncbi.nlm.nih.gov/articles/PMC4324603)).
- No approved gene, cell, RNA, or immunotherapy for PHN.

**Pharmacogenomics:** no PHN-specific CPIC/PharmGKB guidance retrieved (standard TCA CYP2D6 considerations would apply generically; not sourced this session, flagged as such).

## 13. Prevention

- **Primary prevention — vaccination (the decisive intervention):** RZV/Shingrix: 97.2% efficacy against zoster (≥50 y), 91.3% (≥70 y), **~89–91% against PHN**; protection against PHN appears to derive from preventing zoster itself — among vaccinated people who still developed zoster, PHN incidence was not reduced (PMID 27626517; [Healio summary](https://www.healio.com/clinical-guidance/vaccine-handbook/zoster/immunogenicity-efficacy-and-impact-vaccine-information); durability ~10 years in ZOSTER-049 follow-up, [GSK](https://medical.gsk.com/en-pm/therapy-areas/vaccines/disease-information/herpes-zoster/prevention-through-vaccination/)). Live zoster vaccine (historical): 66.5% PHN reduction, 51.3% zoster reduction (Oxman 2005, §2). Varicella vaccination of children shapes the future at-risk pool (background from zoster epidemiology reviews).
- **Secondary prevention (during acute zoster):** antivirals — CHEBI:2453 (acyclovir), CHEBI:4974 (famciclovir), CHEBI:35854 (valacyclovir) — given within 72 h treat acute zoster, but the Cochrane review (CD006866, 2014) found **oral acyclovir did not reduce PHN incidence** at 4 or 6 months, and one famciclovir trial (419 participants) showed no significant PHN reduction at either dose ([Cochrane CD006866](https://cochranelibrary.com/cdsr/doi/10.1002/14651858.CD006866.pub3/information); [Cochrane plain-language](https://www.cochrane.org/evidence/CD006866_antiviral-treatment-preventing-nerve-pain-after-shingles)).
- **Tertiary prevention:** early, adequate analgesia and the treatment ladder in §12 to limit chronification and complications (guideline-level practice; no RCT proof of chronification prevention retrieved).
- **Risk stratification:** target vaccination to adults ≥50 and immunocompromised adults (the populations in ZOE-50/70); beyond age, "evidence for vaccine-targetable risk factors was limited" ([PMC4685754](https://pmc.ncbi.nlm.nih.gov/articles/PMC4685754)).
- **Genetic counseling / screening:** not applicable.

## 14. Other Species / Natural Disease

PHN as a clinical entity is human — NCBITaxon:9606 (Homo sapiens) — because VZV is a human-restricted virus. The closest **natural** counterpart is simian varicella virus (SVV) disease in nonhuman primates:

- **SVV in macaques** — NCBITaxon:9544 (Macaca mulatta) and cynomolgus macaques — naturally causes a varicella-like primary infection, establishes ganglionic latency, and reactivates to produce zoster, paralleling human VZV biology ([PMC6340024](https://pmc.ncbi.nlm.nih.gov/articles/PMC6340024); skin pathogenesis during varicella and zoster: PMID 35746639). SVV epizootics are a recognized veterinary problem in primate colonies (the model literature arose from naturally occurring outbreaks).
- **Comparative pathology:** SVV zoster shows ganglionic T-cell infiltration (CD8 > CD4 around neurons, possibly CXCL10-mediated) paralleling human VZV reactivation ([PMC4577922](https://pmc.ncbi.nlm.nih.gov/articles/PMC4577922)-adjacent cynomolgus work), axonal transport of virus to skin, and long-lasting ganglion transcriptome remodeling after reactivation ([PMC5559639](https://pmc.ncbi.nlm.nih.gov/articles/PMC5559639)).
- **Zoonotic potential:** none established for VZV/SVV cross-species natural disease in the retrieved sources.
- OMIA/VBO entries: not applicable — no naturally occurring PHN-equivalent is recorded in companion animals in the sources retrieved; no VBO breed terms apply.

## 15. Model Organisms

- **Rat footpad VZV model** — NCBITaxon:10116 (Rattus norvegicus) — the principal PHN pain model: footpad VZV inoculation produces **mechanical allodynia lasting >60 days** (resolving by ~100 days), VZV-specific (HSV-1 and heat-inactivated VZV controls do not reproduce it), with mechanical and thermal hypersensitivity from 1–2 weeks post-injection ([PMC3946975](https://pmc.ncbi.nlm.nih.gov/articles/PMC3946975); Dalziel et al. original description per [Springer review](https://link.springer.com/content/pdf/10.1007/82_2021_240.pdf)). **Recapitulation:** chronic dermatomally-referred mechanical allodynia and spinal sensitization. **Limitations:** it is a primary-infection model — "there is no small-animal model of VZV latency or zoster-like rash," and the rat does not model reactivation ([Springer review](https://link.springer.com/content/pdf/10.1007/82_2021_240.pdf); [Frontiers Immunol 2023 review](https://www.frontiersin.org/journals/immunology/articles/10.3389/fimmu.2023.1026269/full)). **Applications:** spinal glial mechanisms (astrocyte dependence of allodynia, [PMC3182161](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3182161/)) and analgesic/gene-therapy testing (HSV-enkephalin vector, [PMC4324603](https://pmc.ncbi.nlm.nih.gov/articles/PMC4324603)).
- **Simian varicella virus in macaques** (NCBITaxon:9544) — the only model of the full latency–reactivation cycle: intrabronchial inoculation of rhesus macaques yields varicella, latency, and reactivation after X-irradiation, immunosuppression, or **CD4 T-cell depletion** (which placed VZV antigens in zoster rash and SVV DNA in lungs, nodes, and ganglia), establishing cellular immunity as the gatekeeper of reactivation ([PMC6340024](https://pmc.ncbi.nlm.nih.gov/articles/PMC6340024); [PMC3076597](https://pmc.ncbi.nlm.nih.gov/articles/PMC3076597); [PMC4394654](https://pmc.ncbi.nlm.nih.gov/articles/PMC4394654)). **Limitation:** models zoster biology and immunity rather than chronic PHN pain behavior.
- **Mouse** (NCBITaxon:10090): used in some HSV-1-based surrogate pain models noted alongside the rat VZV model ([Frontiers Immunol 2023](https://www.frontiersin.org/journals/immunology/articles/10.3389/fimmu.2023.1026269/full)); no VZV reactivation model exists.
- **Genetic models (knockout/transgenic):** not applicable as disease models, since PHN has no causal gene; no IMPC/MGI PHN model entries were sought for that reason.
- **In vitro/human cellular:** human ganglion post-mortem studies serve as the key human-tissue resource (§6); no established organoid/iPSC PHN model was retrieved.

---

## Key evidence summary (selected citations)

| Claim | Source |
|---|---|
| Declining VZV-specific cell-mediated immunity with age/immunosuppression causes reactivation | Gilden et al., PMID 19946620 ([PMC2782836](https://pmc.ncbi.nlm.nih.gov/articles/PMC2782836)) |
| Dorsal horn atrophy + ganglion cell/axon/myelin loss with fibrosis only in cases with persistent pain | Watson et al. 1991 ([record](https://scilit.net/publications/716b9d5ca93f3b2afd1545b89364e876)); 1988 index case ([record](https://bvbvf1.bib-bvb.de/vufind/PrimoRecord/cdi_proquest_miscellaneous_78456699)) |
| Three mechanistic subtypes (irritable nociceptor, deafferentation+allodynia, deafferentation+spontaneous pain), may coexist | Fields, Rowbotham & Baron 1998 ([DOAJ](https://doaj.org/article/a2bb80a93e70419c9080d191987db286)) |
| PHN in 5% to >30% of zoster; 90-day definition most common | [PMC7368161](https://pmc.ncbi.nlm.nih.gov/articles/PMC7368161); [PMC5412850](https://pmc.ncbi.nlm.nih.gov/articles/PMC5412850) |
| RZV ~89–91% efficacy vs PHN; live vaccine 66.5% | PMID 27626517; Oxman 2005 ([NEJM PDF](https://teams.semel.ucla.edu/sites/default/files/publications/June%202005%20-%20A%20Vaccine%20to%20Prevent%20Herpes%20Zoster.pdf)) |
| Acyclovir does not prevent PHN | Cochrane CD006866 ([Cochrane Library](https://cochranelibrary.com/cdsr/doi/10.1002/14651858.CD006866.pub3/information)) |
| Pregabalin NNTB 5.3; gabapentin NNT 6.9; capsaicin 8% NNT 10–12 | PMID 30673120; [CD007938 table](https://pmc.ncbi.nlm.nih.gov/articles/PMC6452908/table/CD007938-tbl-0001); [CD007393](https://pmc.ncbi.nlm.nih.gov/articles/PMC6464756) |
| HLA-B*44:03 associated with PHN vs zoster-without-PHN (Korean cohort) | [British Library record](https://eld.bl.uk/catalog/100037212872_0x000001) |
| Rat VZV footpad model: allodynia >60 days; astrocyte-dependent | [PMC3946975](https://pmc.ncbi.nlm.nih.gov/articles/PMC3946975); [PMC3182161](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3182161/) |

**Gaps explicitly noted:** no OMIM entry, causal gene, pathogenic variants, inheritance data, or genetic testing (not applicable); no validated diagnostic biomarkers; no established human epigenetic or multi-omics PHN signatures; ICD-11 code not confirmed this session; no PHN-specific pharmacogenomic guideline retrieved; lifestyle risk/protective factor evidence is essentially absent; genetic association findings are small-sample and unreplicated.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 59 |
| Resolved | 59 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 3 |
| Quoted claims found in source | 1 |
| Quoted claims **not** found in source | 2 |
| References weighed for topical relevance | 59 |
| On topic | 33 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMC:PMC5412850` *(abstract only)*: "all definitions of postherpetic neuralgia are arbitrary"
  - closest text in source: "The proportion of postherpetic neuralgia and other complications was 9.2% (38/412) and 26.5% (109/412), respectively"
- `PMC:PMC4685754` *(abstract only)*: "evidence for vaccine-targetable risk factors was limited"
  - closest text in source: "It has also identified a range of possible vaccine-targetable risk factors for postherpetic neuralgia; yet aside from age-associated risks, evidence regarding risk factors to inform zoster vaccination policy is currently limited."

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 55 |
| Resolved | 54 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 50 |
| Terms named correctly | 49 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `NCBITaxon:9544` (2 mentions) - the report calls it "Macaca mulatta", "Simian varicella virus in macaques"; NCBITaxon calls it **Macaca mulatta**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `NCBITaxon:9544` - called "Macaca mulatta", "Simian varicella virus in macaques"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:466673` (1 mention), reported as "Orphanet"