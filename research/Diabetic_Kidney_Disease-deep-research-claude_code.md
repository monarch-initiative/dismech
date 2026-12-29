---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-04T03:28:07.315850'
end_time: '2026-12-04T03:31:26.548749'
duration_seconds: 199.23
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Diabetic Kidney Disease
  mondo_id: MONDO:0005016
  category: Complex
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: DKD; diabetic nephropathy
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
  web_search_requests: 32
  num_turns: 36
  total_cost_usd: 1.4032067000000001
  session_id: aace849b-b6b2-4613-8dd7-0613fb040ceb
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 35
  retrieval_calls: 33
  assistant_text_blocks: 2
fell_back: true
requested_provider: falcon
provider_attempts:
- provider: falcon
  succeeded: false
  error_type: ProviderNotConfiguredError
  remedy: the provider is not configured
  retryable: false
- provider: claude_code
  succeeded: true
citation_count: 15
reference_validation:
  total_references: 38
  verified: 38
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 5
  quotes_valid: 3
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:28522654
  - PMID:24356594
  quotes_not_checkable: 1
  relevance_assessed: 38
  on_topic: 33
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 1
  verified: 1
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 0
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0005016
    reported_labels:
    - MONDO
    ontology_label: diabetic kidney disease
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Diabetic Kidney Disease
- **MONDO ID:** MONDO:0005016 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** DKD; diabetic nephropathy
- **Category:** Complex

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Diabetic Kidney Disease** covering all of the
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

I've gathered the main trial, GWAS, pathology and epidemiology sources. Next I'm searching for genetics, mechanisms, mortality, animal models and coding identifiers, and then I'll write the report.

# Diabetic Kidney Disease (MONDO:0005016): Research Report

**How this report was scoped:** The disease is the common, multifactorial kidney complication of type 1 and type 2 diabetes. **It has no single causal gene; none was recorded, and none exists.** Genetic contribution is polygenic, and the strongest replicated common variant is a protective COL4A3 missense allele, rs55703767 (Salem et al., PMID 31537649).

**Method and limits:**
- Direct access to PubMed's programmatic interface was not available in this session. All sources were found by web search.
- PMIDs are given only where a retrieved record confirmed them. Where the search confirmed a paper but not its PMID, the report gives the DOI or journal citation and says the PMID is unverified.
- Ontology term IDs (HPO, GO, CL, UBERON, CHEBI, NCIT) were **not retrieved** this session. They are given as **term labels only**, and the IDs should be looked up before the knowledge base is populated.

---

## 1. Disease Information

**Overview.** Diabetic kidney disease (DKD) is chronic kidney disease caused by diabetes. A widely cited CJASN review describes its natural history as including "glomerular hyperfiltration, progressive albuminuria, declining GFR, and eventually ESRD" (Alicic, Rooney & Tuttle 2017, PMID 28522654; https://pmc.ncbi.nlm.nih.gov/articles/5718284).

The MONDO entry describes it as "a progressive kidney disorder caused by vascular damage to the glomerular capillaries, in patients with diabetes mellitus" (SAIL concept library, https://conceptlibrary.saildatabank.com/ontology/MONDO:0005016/).

**Identifiers**

| System | Identifier | Source |
|---|---|---|
| MONDO | MONDO:0005016 | SAIL concept library |
| MeSH | D003928, "Diabetic Nephropathies" (entry terms include "Diabetic Kidney Disease" and "Diabetic Nephropathy"); tree numbers C12.050.351.968.419.192, C12.200.777.419.192, C12.950.419.192, C19.246.099.875 | https://meshb.nlm.nih.gov/record/ui?ui=D003928 |
| ICD-10(-CM) | E10.21 (type 1 diabetes with diabetic nephropathy); E11.21 (type 2 diabetes with diabetic nephropathy). E10.22 and E11.22 code diabetes with diabetic CKD | CMS MS-DRG manual; VSAC value set |
| ICD-9 | 250.4x, 583.81 (MONDO cross-references) | SAIL |
| ICD-11 | KEGG maps it to GB61.Z (chronic kidney disease, unspecified). This is a broad, approximate mapping, not a diabetes-specific code | https://www.kegg.jp/entry/H01456 |
| KEGG DISEASE | H01456 | KEGG |
| OMIM / Orphanet | Not applicable or not recorded: this is a common complex disease, not a Mendelian entity | — |

**Synonyms:** diabetic nephropathy; DKD; diabetic glomerulosclerosis; Kimmelstiel–Wilson disease (classical pathological eponym). The term "DKD" is often used for clinical diagnosis based on albuminuria and/or reduced eGFR. "Diabetic nephropathy" is often reserved for the biopsy-proven lesion.

**Source of the data:** Mostly aggregated, disease-level evidence: cohorts (NHANES, UKPDS, DCCT/EDIC, Joslin), randomized trials, GWAS consortia and GBD. Biopsy series and single-cell studies add patient-level tissue data.

---

## 2. Etiology

### Causal factors
- **Primary cause:** chronic diabetes, either type 1 or type 2.
- **Mechanistic drivers:** hyperglycaemia, intraglomerular hypertension and hyperfiltration, systemic hypertension, and metabolic and inflammatory injury (see Section 6).
- **Share of people with diabetes affected:** The Nature Reviews Disease Primer estimates that "at least half of all patients with type 2 diabetes mellitus and one-third of those with type 1 diabetes" develop kidney disease, often with other contributing conditions (Thomas et al. 2015, PMID 27188921; https://www.nature.com/articles/nrdp201518).

### Genetic risk factors (polygenic)
- **Familial clustering.** In siblings of people with type 1 diabetes, nephropathy was present in 83% of diabetic siblings of probands with diabetic nephropathy, compared with 17% (2/12) of siblings of probands without nephropathy. The authors concluded that "diabetic nephropathy occurs in familial clusters" (Seaquist et al., NEJM 1989; 320:1161–5; DOI 10.1056/NEJM198905043201801; PMID not verified).
- **Type 1 diabetes GWAS** (Salem et al., JASN 2019, PMID 31537649; https://pmc.ncbi.nlm.nih.gov/articles/PMC6779347):
  - Up to 19,406 European-ancestry individuals with type 1 diabetes.
  - **16 DKD-associated loci.**
  - Top variant: rs55703767, "a common missense mutation in the collagen type IV alpha 3 chain (COL4A3) gene."
  - Its minor allele is **protective**, and carriers have thinner glomerular basement membranes.
  - The association was stronger in men and in people with poorer glycaemic control.
- **Type 2 diabetes GWAS** (van Zuydam et al., Diabetes 2018, PMID 29703844; https://pmc.ncbi.nlm.nih.gov/articles/PMC6014557):
  - Up to 40,340 people with diabetes.
  - Most earlier DKD signals did not replicate. The exceptions, **UMOD** and **PRKAG2**, are associated with eGFR rather than DKD status itself.
  - A novel signal near **GABRR1** was associated with microalbuminuria.
- **Interpretation:** Heritability is real, but individual loci explain little risk. Genetic architecture differs between type 1 and type 2 diabetes and between albuminuria and eGFR traits.

### Environmental and clinical risk factors
These come from the cited cohorts and reviews:
- Duration of diabetes.
- Poor glycaemic control. The DCCT/EDIC microalbuminuria effect "largely explained by group differences in mean DCCT HbA1c" (de Boer et al., PMID 24356594).
- Hypertension.
- Albuminuria itself.
- Male sex (for the COL4A3 association).
- Ethnicity (for example, the Pima Indian cohort; see Section 9).
- Smoking and diet. GBD 2021 analyses attribute part of the burden of CKD due to type 2 diabetes to dietary risks (PMC12133548).

### Protective factors
- **Genetic:** the COL4A3 rs55703767 minor allele (PMID 31537649).
- **Clinical:** intensive glycaemic control. In the 18-year EDIC follow-up there were 71 new microalbuminuria cases with intensive therapy versus 120 with conventional therapy (45% risk reduction), and later risks of macroalbuminuria and reduced eGFR were 61% and 44% lower (PMID 25043685; PMC6489116).
- **Organ-protective drugs:** RAS blockade, SGLT2 inhibitors and GLP-1 receptor agonists (see Section 12).

### Gene–environment interaction
The COL4A3 protective effect on DKD was **stronger in people with poorer glycaemic control** (PMID 31537649; editorial noted at https://www.eurekalert.org/pub_releases/2019-09/ason-cgv091319.php). This is a documented genotype × hyperglycaemia interaction. No other GxE interaction was retrieved this session.

---

## 3. Phenotypes

| Phenotype | Type | Onset / course | Frequency / data | Suggested HPO label (ID not retrieved) |
|---|---|---|---|---|
| Glomerular hyperfiltration | Laboratory / physiological | Early, often within the first years of diabetes; precedes albuminuria | Early stage in the natural history (PMID 28522654) | "Increased glomerular filtration rate" |
| Moderately increased albuminuria (microalbuminuria; UACR 30–300 mg/g) | Laboratory | Progressive | UKPDS type 2 diabetes cohort: 24.9% prevalence 10 years after diagnosis; incidence 2.0%/year (UKPDS 64) | "Microalbuminuria" |
| Severely increased albuminuria / proteinuria | Laboratory | Progressive | 5.3% at 10 years; 2.8%/year progression from microalbuminuria (UKPDS 64) | "Proteinuria"; "Nephrotic range proteinuria" |
| Reduced eGFR / CKD | Laboratory | Progressive | Macroalbuminuria to creatinine ≥175 µmol/L or RRT: 2.3%/year; 0.8% at 10 years (UKPDS 64) | "Decreased glomerular filtration rate"; "Chronic kidney disease" |
| Non-albuminuric DKD (reduced eGFR without albuminuria) | Laboratory | Variable | About 20–40% of people with type 2 diabetes and declining function; increasing over time (PMC9835813; meta-analysis PMC9203723) | "Decreased glomerular filtration rate" |
| Hypertension | Clinical sign | Accompanies progression | Common | "Hypertension" |
| Hyperkalaemia (disease- or drug-related) | Laboratory | Advanced CKD or on RAS/MR blockade | Drug-discontinuation rates in Section 12 | "Hyperkalemia" |
| Anaemia, oedema, uraemia | Clinical / laboratory | Advanced stages | Not quantified in retrieved sources | "Anemia"; "Edema"; "Uremia" |
| End-stage kidney disease | Clinical | Late | See Section 11 | "Stage 5 chronic kidney disease" |

**Severity and progression:** typically asymptomatic until late stages, and chronic, slowly progressive with variable rates.

**Quality of life:** No DKD-specific EQ-5D or SF-36 data were retrieved this session. The impact of dialysis and ESKD is well recognized clinically but was not supported by a retrieved source here.

---

## 4. Genetic / Molecular Information

- **Causal genes:** none. DKD is not monogenic. Monogenic kidney diseases in people with diabetes, such as Alport syndrome (COL4A3/4/5) or HNF1B disease, are differential diagnoses, not causes of DKD.
- **Susceptibility and protective variants:**
  - **COL4A3** rs55703767. Common missense variant; the minor allele is protective, with thinner GBM (PMID 31537649). No ACMG classification applies (risk variant). Population allele frequencies (gnomAD) were not retrieved this session.
  - **UMOD** and **PRKAG2** (eGFR-related loci) and **GABRR1** (microalbuminuria) (PMID 29703844).
- **Somatic vs germline:** germline common variants only. Somatic mutation is not relevant.
- **Epigenetics:** Gluck et al. (Nat Commun 2019, PMID 31165727) ran Illumina 450k methylation profiling of microdissected human kidney tubules. At genome-wide significance, methylation at 65 probes tracked kidney fibrosis, and 471 probes improved models of kidney-function decline; the authors concluded that kidney methylation differences "can be detected in DKD and may be functionally important." A blood-based epigenome-wide meta-analysis in type 1 diabetes has also been published (Smyth et al. 2022, PMC9780337).
- **Metabolic memory:** The persisting benefit of earlier glycaemic control in DCCT/EDIC (PMID 25043685) is often attributed to epigenetic memory. However, de Boer et al. showed that the microalbuminuria effect was largely explained by mean HbA1c differences (PMID 24356594).
- **Chromosomal abnormalities:** not applicable.

---

## 5. Environmental Information

- **Exposures:** No specific toxin or occupational causes were retrieved.
- **Lifestyle:** diet (GBD 2021 attributes part of the burden to dietary risks; PMC12133548, PMC12536608), smoking, obesity and physical inactivity, which act through type 2 diabetes and blood pressure. Only the dietary attribution was directly retrieved here.
- **Infectious agents:** not applicable.

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain
1. **Chronic hyperglycaemia** (the initiating exposure) **leads to** increased glucose flux through the polyol and hexosamine pathways, **PKC activation**, formation of **advanced glycation end products (AGEs)** and AGE–RAGE signalling, and **mitochondrial ROS overproduction**. Reviews: Badal & Danesh, PMID 24461730; Vallon & Komers, PMID 23733640; PMID 34307650.
2. **Branch A (haemodynamic).** Increased proximal tubular SGLT2-mediated sodium–glucose reabsorption **leads to** less sodium reaching the macula densa, reduced tubuloglomerular feedback and afferent vasodilation. Angiotensin II–driven efferent constriction adds to this. Together these **result in** intraglomerular hypertension and **hyperfiltration** (PMID 28522654).
   - *The SGLT2 and tubuloglomerular-feedback step is the accepted mechanism, but no primary source for it was retrieved this session. It is inferred from the clinical efficacy of SGLT2 inhibitors.*
3. **Branch B (metabolic and signalling).** ROS, PKC and angiotensin II **lead to** activation of **TGF-β/Smad/MAPK** signalling (PMID 24461730; PMID 34307650).
4. TGF-β and AGE crosslinking **lead to** extracellular matrix accumulation: **GBM thickening** and **mesangial expansion**.
   - Genetic support: the protective COL4A3 allele is associated with thinner GBM (PMID 31537649).
5. Haemodynamic stress and metabolic injury **lead to** **podocyte detachment and loss** and **reduced endothelial fenestration**, which **result in** albuminuria.
   - In Pima Indians with type 2 diabetes, "podocyte detachment and reduced glomerular capillary endothelial fenestration promote kidney disease" (Weil et al., Kidney Int 2012, PMID 22718189).
   - In earlier work, podocyte number per glomerulus was the strongest predictor of progression (Meyer et al., Diabetologia 1999; PMID not verified).
6. Albuminuria, tubular glucose and protein load, and hypoxia **lead to** tubular injury, together with **inflammation**: TNF pathway, JAK-STAT, and macrophage infiltration.
   - Circulating TNFR1 and TNFR2 are "very strong predictors of the subsequent progression to ESRD" (Niewczas et al., PMID 22266663).
   - JAK1/2 inhibition lowered albuminuria (PMID 29481660).
7. **Mineralocorticoid-receptor overactivation** contributes to inflammation and fibrosis.
   - Inferred from the benefit of the non-steroidal MR antagonist finerenone (PMID 33264825).
   - Single-nucleus RNA-seq shows altered mineralocorticoid-receptor and potassium-secretion programmes in distal nephron cells (PMID 31506348).
8. Steps 3–7 **result in** glomerulosclerosis (nodular Kimmelstiel–Wilson lesions), arteriolar hyalinosis, interstitial fibrosis and tubular atrophy (Tervaert classes I–IV; PMID 20167701).
9. These lesions **result in** progressive GFR decline and **ESKD**. In parallel, kidney disease **leads to** greatly increased cardiovascular risk and death (PMID 23620400 unverified; UKPDS 64).

### Molecular profiling and advanced technologies
- **Single-cell:** Wilson et al. (PNAS 2019, PMID 31506348) profiled 23,980 single-nucleus transcriptomes from 3 early DKD and 3 control kidneys. They found "cell-type-specific changes in ion transport, angiogenesis, and immune activation." Distal nephron cells shifted toward increased potassium secretion (Na⁺/K⁺-ATPase, WNK1, mineralocorticoid receptor, NEDD4L).
- **Epigenomics:** tubule methylation profiling (PMID 31165727; see Section 4).
- **Proteomic and inflammatory biomarkers:** TNFR1/TNFR2 (PMID 22266663).
- **Not retrieved:** spatial transcriptomics, lipidomics and CRISPR-screen data.

### Suggested GO and CL term labels (IDs not retrieved)
- **GO processes:** "response to hyperglycemia"; "transforming growth factor beta receptor signaling pathway"; "protein kinase C signaling"; "response to oxidative stress"; "extracellular matrix organization"; "inflammatory response"; "receptor signaling pathway via JAK-STAT"; "glomerular filtration"; "podocyte apoptotic process".
- **CL cell types:** "podocyte"; "glomerular endothelial cell"; "mesangial cell"; "kidney proximal convoluted tubule epithelial cell"; "kidney distal convoluted tubule epithelial cell"; "macrophage".

---

## 7. Anatomical Structures Affected

- **Primary organ:** kidney, affected bilaterally and diffusely.
  - Glomerulus: GBM, mesangium, podocytes, endothelium.
  - Tubulointerstitium.
  - Arterioles (afferent and efferent hyalinosis) (PMID 20167701).
- **Secondary involvement:** cardiovascular system. Cardiovascular death rates rise with each nephropathy stage, from 0.7%/year with no nephropathy to 12.1%/year with elevated creatinine or RRT (UKPDS 64). DKD often co-occurs with retinopathy and neuropathy; this was not quantified in retrieved sources.
- **Subcellular level:** mitochondria (ROS), extracellular matrix and basement membrane, podocyte slit diaphragm. GO CC labels: "mitochondrion", "basement membrane", "slit diaphragm".
- **UBERON labels (IDs not retrieved):** "kidney"; "renal glomerulus"; "glomerular basement membrane"; "glomerular mesangium"; "proximal convoluted tubule"; "renal interstitium"; "afferent arteriole".

---

## 8. Temporal Development

- **Onset:** adult; insidious and chronic.
  - Type 1 diabetes: typically after ≥5 years of diabetes. Screening starts at 5 years' duration (ADA Standards 2025; https://professional.diabetes.org/sites/dpro/files/2025-03/screeningandmanagingdrkd-0225.pdf).
  - Type 2 diabetes: may already be present at diagnosis, so screening starts at diagnosis.
- **Stages:**
  - Clinical: hyperfiltration → moderately increased albuminuria → severely increased albuminuria → declining eGFR → ESKD (PMID 28522654).
  - KDIGO staging uses GFR categories G1–G5 and albuminuria categories A1–A3.
  - Pathological: Tervaert classes. Class I is isolated GBM thickening with only mild, nonspecific light-microscopy changes; class IV is advanced glomerulosclerosis affecting more than 50% of glomeruli; tubulointerstitial and vascular lesions are scored separately. Interobserver ICC = 0.84 (PMID 20167701).
- **Progression rates (UKPDS 64, type 2 diabetes):** 2.0%/year to microalbuminuria; 2.8%/year to macroalbuminuria; 2.3%/year to renal impairment or RRT. "Individuals with macroalbuminuria were more likely to die in any year than to develop renal failure" (Adler et al., Kidney Int 2003; https://www.dtu.ox.ac.uk/Manuscripts/DTU028_Abstract.pdf; PMID not verified).
- **Course:** chronic and lifelong, progressive at a variable rate.
- **Remission:** Albuminuria can regress with treatment (RAS blockade, glycaemic control). Spontaneous regression was not quantified in retrieved sources.
- **Critical period:** early glycaemic control has lasting benefit (DCCT/EDIC, PMID 25043685).

---

## 9. Inheritance and Population

### Epidemiology
- **United States:**
  - About 38% of adults with diabetes have CKD; the estimate for type 1 diabetes is 49% (CDC, updated 2026; https://www.cdc.gov/kidney-disease/php/data-research).
  - The 2023 CDC fact sheet gives a rounded "1 in 3" (https://nccd.cdc.gov/ckd/documents/ckd_factsheet_2023.pdf).
  - NHANES 2017–March 2020: 37.0% CKD prevalence with diabetes versus 10.1% without.
  - NHANES III: kidney disease in 42.3% of people with type 2 diabetes versus 9.4% without (Afkarian et al., JASN 2013; PMC3559486).
- **Global (GBD 2021):** about 477,300 deaths and 11.28 million DALYs from CKD due to diabetes / diabetic nephropathy in 2021. The age-standardized death rate rose 37.8% since 1990 (PMC12420290; PMC12133548). These are secondary analyses of GBD data; the primary IHME estimates are authoritative.
- **Incidence per 100,000:** not retrieved this session.

### Inheritance
- **Pattern:** multifactorial / polygenic. Familial clustering is shown in sibling studies (Seaquist 1989).
- **Not applicable:** penetrance, anticipation, mosaicism, founder effects and carrier frequency.

### Population demographics
- **Higher-risk groups:** Pima Indians, studied extensively (PMID 22718189), and other ethnic minority groups. Quantified ethnic-disparity data were not retrieved this session.
- **Sex:** the COL4A3 association is stronger in men (PMID 31537649). Overall male:female ratios were not retrieved.

---

## 10. Diagnostics

### Screening and diagnostic tests
- **Screening schedule:** annual UACR and eGFR for everyone with type 2 diabetes and for people with type 1 diabetes of ≥5 years' duration. Once CKD is present, monitor 1–4 times per year depending on stage (ADA Standards of Care 2025; Diabetes Care 48(Suppl 1):S239).
- **CKD definition:** persistent eGFR <60 mL/min/1.73 m² and/or UACR ≥30 mg/g, confirmed on repeat testing (ADA–KDIGO consensus; https://kdigo.org/wp-content/uploads/2023/04/Diabetes-Management-in-Chronic-Kidney-Disease-Consensus-Report-by-the-ADA-and-KDIGO.pdf).
- **Laboratory tests:** UACR (spot urine), serum creatinine and cystatin C for eGFR, potassium, and HbA1c.
- **Biopsy:** not routine. It is used when the presentation is atypical.
  - Findings: GBM thickening, mesangial expansion, nodular (Kimmelstiel–Wilson) sclerosis, arteriolar hyalinosis.
  - Classification: Tervaert/RPS classes I–IV plus interstitial and vascular scores (PMID 20167701; differential diagnosis review PMC5337846).
- **Prognostic biomarkers:** TNFR1 and TNFR2 (PMID 22266663). Kidney methylation markers are research-only (PMID 31165727).
- **Genetic testing:** no role in diagnosing DKD itself. Sequencing (for example, COL4A3/4/5) may be considered to exclude a monogenic mimic.
- **Not applicable:** imaging beyond kidney ultrasound; electrophysiology.

### Differential diagnosis
- Non-diabetic kidney disease in a person with diabetes: IgA nephropathy, membranous nephropathy, FSGS, hypertensive nephrosclerosis, Alport syndrome, and others.
- Clues to a non-diabetic cause: absence of retinopathy, rapid eGFR loss, active urinary sediment, short diabetes duration (PMC5337846).

---

## 11. Outcome / Prognosis

- **Mortality:**
  - Standardized 10-year mortality: 7.7% with neither diabetes nor kidney disease; 11.5% with diabetes only; **31.1% with diabetes plus kidney disease** (Afkarian et al., JASN 2013;24:302–8, PMC3559486; PMID 23620400 not verified).
  - The authors concluded that "those with kidney disease predominantly account for the increased mortality observed in type 2 diabetes."
  - UKPDS 64: annual death rate of 19.2% once creatinine is elevated or RRT has started.
- **Prognostic factors:** albuminuria level, eGFR, HbA1c, blood pressure, and TNFR1/TNFR2 levels (PMID 22266663).
- **Non-albuminuric DKD:** lower risk of cardiovascular disease, ESKD and all-cause death than albuminuric DKD (meta-analysis, PMC9203723).
- **Complications:** ESKD requiring dialysis or transplant; cardiovascular disease, including heart failure; hyperkalaemia.
- **Quality-of-life instruments:** no DKD-specific data retrieved.

---

## 12. Treatment

Suggested NCIT term labels follow each treatment; NCIT IDs were not retrieved.

| Intervention | Evidence (retrieved) | NCIT-type label |
|---|---|---|
| ARBs: losartan, irbesartan | RENAAL (Brenner, NEJM 2001;345:861–9): 16% risk reduction in the primary endpoint, 25% in creatinine doubling, 28% in ESRD. IDNT (Lewis, NEJM 2001;345:851–60): irbesartan better than amlodipine and placebo; more hyperkalaemia. PMIDs not verified. | Angiotensin II receptor antagonist |
| SGLT2 inhibitors: canagliflozin, dapagliflozin, empagliflozin | **CREDENCE** (NEJM 2019;380:2295; NCT02065791): primary composite HR 0.70 (0.59–0.82), renal composite HR 0.66; no excess amputation or fracture. **DAPA-CKD** (NEJM 2020;383:1436): HR 0.64 (0.52–0.79) in type 2 diabetes (subgroup paper PMID 33338413). **EMPA-KIDNEY** (NEJM 2023;388:117): consistent by diabetes status; long-term follow-up PMID 39453837. KDIGO 2022 lowered the eGFR threshold for starting to ≥20. | Sodium-glucose co-transporter 2 inhibitor |
| Non-steroidal MRA: finerenone | **FIDELIO-DKD** (PMID 33264825): primary outcome 17.8% vs 21.1%, HR 0.82; discontinuation for hyperkalaemia 2.3% vs 0.9%. **FIDELITY** pooled analysis: CV composite HR 0.86. | Mineralocorticoid receptor antagonist |
| GLP-1 receptor agonist: semaglutide | **FLOW** (PMID 38914124): primary composite 18.7% vs 23.2%, HR 0.76 (0.66–0.88); eGFR slope 1.16 mL/min/1.73 m²/year less steep; all-cause death HR 0.80. Benefit was consistent with or without baseline SGLT2 inhibitor use. | Glucagon-like peptide-1 receptor agonist |
| Glycaemic control | DCCT/EDIC (PMID 25043685) | Glycemic control |
| Experimental: JAK1/2 inhibitor baricitinib | Phase 2 (PMID 29481660): 4 mg daily reduced UACR by 41% versus placebo at 24 weeks; anaemia 32% vs 3.7%. Effect on progression not established. | Janus kinase inhibitor |
| Kidney replacement: dialysis, kidney or kidney–pancreas transplant | Standard care for ESKD; not separately sourced here | Hemodialysis; Kidney transplantation |

### Treatment strategy
The KDIGO 2022 guideline and the ADA–KDIGO consensus define a layered approach:
1. Lifestyle measures and RAS blockade (for albuminuria or hypertension), plus metformin where eGFR allows. Statins are also part of this layer; this was not separately sourced here.
2. SGLT2 inhibitor if eGFR ≥20.
3. Add finerenone for residual albuminuria.
4. Add a GLP-1 receptor agonist for glycaemic and cardiovascular-kidney benefit.

Sources: https://kdigo.org/wp-content/uploads/2023/12/KDIGO-2022-Diabetes-Guideline.pdf; AJMC summary at https://ajmc.com/view/kdigo-2022-clinical-practice-guideline-management-updates-for-diabetes-ckd. The exact recommendation wording was not retrieved.

### Not applicable or not retrieved
- **Pharmacogenomics, gene therapy, cell therapy, RNA therapies:** no established role; nothing retrieved.
- **Ongoing trial NCT identifiers** beyond CREDENCE (NCT02065791): not retrieved.

---

## 13. Prevention

- **Primary prevention:** prevent diabetes; tight glycaemic and blood-pressure control (DCCT/EDIC).
- **Secondary prevention:** annual UACR and eGFR screening (ADA 2025). Start organ-protective therapy early.
- **Tertiary prevention:** prevent progression and cardiovascular events with RAS blockade, SGLT2 inhibitors, finerenone and GLP-1 receptor agonists (Section 12).
- **Risk stratification:** KDIGO GFR/albuminuria categories; research biomarkers such as TNFR1/2.
- **Not applicable:** vaccines and genetic counselling.

---

## 14. Other Species / Natural Disease

- **Cats (*Felis catus*):**
  - Glomerular lesions were frequent in one histology study, but their frequency did not differ between diabetic and control cats (2014; PMID 24565829).
  - Ultrastructural loss of endothelial fenestration and GBM thickening were reported in diabetic cats (2025; PMC12417099).
  - In one population, 44% of diabetic cats had CKD versus 11% of non-diabetic cats.
- **Dogs (*Canis familiaris*):** in 17 dogs with spontaneous diabetes, proteinuria occurred but no clinically important vascular complications over 2 years.
- **Overview:** "Diabetes and the kidney in human and veterinary medicine" (PMID 23522176). The evidence is limited and conflicting.
- **Not retrieved:** OMIA entry, breed predispositions, and NCBI Taxon and ortholog Gene IDs.
- **Zoonotic potential:** none.

---

## 15. Model Organisms

- **AMDCC guidance:** The Animal Models of Diabetic Complications Consortium set standards for validating murine diabetic nephropathy (review: Alpers & Hudkins 2011, PMID 21422926; Brosius et al., JASN 2009). Its key conclusion was that "standard mouse models of diabetes typically manifest only modest kidney abnormalities," whereas accelerated models carrying added genetic stressors recapitulate human disease more closely.
- **eNOS⁻/⁻ C57BLKS db/db mouse** (Zhao et al., JASN 2006; PMID not verified):
  - By 26 weeks: dramatic albuminuria, arteriolar hyalinosis, GBM thickening and mesangial expansion.
  - Described as "the most robust model of type II DN that has been described to date."
  - eNOS-deficiency review: PMID 25371905.
- **BTBR ob/ob (leptin-deficient) mouse:** shows early podocyte loss and mesangiolysis (PMID 21422926).
- **Other models:** streptozotocin-induced type 1 diabetes models and genetic type 2 diabetes models (Kitada et al. 2016, PMID 27881924).
- **Limitations:** no single model reproduces the full human disease, particularly progression to ESKD and the human-like glomerulosclerosis.
- **Not retrieved:** zebrafish, organoid and iPSC models; MGI/RGD identifiers.

---

## Evidence and verification notes

- **Verified PMIDs:**
  - Genetics, epigenetics and single-cell: 31537649, 29703844, 31165727, 31506348
  - Reviews, pathology and mechanisms: 27188921, 28522654, 20167701, 24461730, 23733640, 34307650
  - Cohorts and biomarkers: 25043685, 24356594, 22266663, 22718189
  - Trials: 38914124, 33264825, 33338413, 39453837, 29481660
  - Animal and veterinary: 21422926, 27881924, 25371905, 23522176, 24565829
- **Confirmed by journal citation or DOI but PMID unverified:** CREDENCE, DAPA-CKD main paper, EMPA-KIDNEY main paper, RENAAL, IDNT, Seaquist 1989, UKPDS 64, Afkarian 2013 (proposed PMID 23620400), Zhao 2006.
- **Ontology IDs** (HPO, GO, CL, UBERON, CHEBI, NCIT) must be resolved against the ontologies before ingestion. Only labels are given here.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 38 |
| Resolved | 38 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 5 |
| Quoted claims found in source | 3 |
| Quoted claims **not** found in source | 2 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 38 |
| On topic | 33 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:28522654` *(abstract only)*: "glomerular hyperfiltration, progressive albuminuria, declining GFR, and eventually ESRD"
  - closest text in source: "The natural history of diabetic kidney disease includes glomerular hyperfiltration, progressive albuminuria, declining GFR, and ultimately, ESRD"
- `PMID:24356594` *(abstract only)*: "largely explained by group differences in mean DCCT HbA1c"
  - closest text in source: "RESEARCH DESIGN AND METHODS In the DCCT, 1,441 participants with T1D were randomly assigned to INT or conventional diabetes therapy (CON) for a mean duration of 6.5 years"

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.1056/NEJM198905043201801`: "diabetic nephropathy occurs in familial clusters"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 1 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Terms whose name was checked | 1 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0005016` (4 mentions) - the report calls it "MONDO"; MONDO calls it **diabetic kidney disease**