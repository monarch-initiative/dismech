---
provider: claude_code
model: claude-fable-5, claude-haiku-5-5
cached: false
start_time: '2026-12-29T20:04:15.142594'
end_time: '2026-12-29T20:11:06.872064'
duration_seconds: 411.73
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Orofacial Cleft 13
  mondo_id: MONDO:0013466
  category: Developmental
  causal_genes: not recorded
  omim_id: OMIM:613857
  synonyms: OFC13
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
  web_search_requests: 9
  num_turns: 19
  total_cost_usd: 2.80943582
  session_id: 3f930266-acbc-4761-8e89-5a00410a980f
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 66
  retrieval_calls: 64
  assistant_text_blocks: 7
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
citation_count: 21
reference_validation:
  total_references: 14
  verified: 14
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 14
  on_topic: 4
  off_topic: 1
  off_topic_references:
  - PMC:PMC2739729
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 38
  verified: 33
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 33
  labels_matching: 33
  not_configured: 4
  not_configured_terms:
  - OMIM:613857
  - DOID:0080406
  - MGI:109419
  - MGI:3795251
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Orofacial Cleft 13
- **MONDO ID:** MONDO:0013466 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** OMIM:613857
- **Synonyms:** OFC13
- **Category:** Developmental

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Orofacial Cleft 13** covering all of the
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

I'll research Orofacial Cleft 13 (OFC13, MONDO:0013466, OMIM:613857). Let me start by loading the search tool and gathering sources.

The disease maps to chromosome 1p33 (near rs3827730). Let me retrieve the primary OMIM record and the mapping literature to pin down the gene/locus details.

The key paper appears to be at PMC3035709. Let me retrieve it to confirm the gene and mechanism.

Confirmed: OFC13 is caused by disruption of **FAF1** (Ghassibe-Sabbagh et al. 2011, PMID 21295280). Now I'll gather HPO annotations, HGNC/gene data, and ontology identifiers.

The sandbox blocks direct curl, so I'll use web-fetch agents for the database APIs, alongside more searches.

Nearly complete. Filling remaining gaps: NCIT/HP/MONDO term lookups, and general cleft-palate epidemiology/management context.

All research retrieved. Here is the comprehensive report.

---

# Disease Research Report: Orofacial Cleft 13 (OFC13)

**Interpretation note:** The target disease is **Orofacial Cleft 13** (MONDO:0013466 (orofacial cleft 13), OMIM:613857). The template records "causal gene: not recorded," but the primary literature retrieved in this session establishes that OFC13 is defined by disruption of **FAF1** (HGNC:3578 (Fas associated factor 1)), identified through a familial translocation t(1;2)(p34;q33) interrupting *FAF1* in a family with cleft palate/Pierre Robin sequence, plus association of the intragenic SNP rs3827730 with cleft palate only (Ghassibe-Sabbagh et al., *Am J Hum Genet* 2011; **PMID: 21295280**, DOI: 10.1016/j.ajhg.2011.01.003, [PMC3035709](https://pmc.ncbi.nlm.nih.gov/articles/PMC3035709/)). The direct OMIM entry (omim.org returned HTTP 403 to automated access) and MalaCards could not be retrieved this session; where OMIM full text would be needed, this is flagged.

---

## 1. Disease Information

**Overview.** Orofacial cleft 13 (OFC13) is a rare, autosomal dominant, nonsyndromic-to-minimally-syndromic orofacial clefting condition characterized principally by **cleft of the soft/secondary palate**, described in a single multigenerational family in which a balanced translocation t(1;2)(p34;q33) disrupts the *FAF1* gene, with supporting population-level association of *FAF1* variation with cleft palate only (CPO) ([PMC3035709](https://pmc.ncbi.nlm.nih.gov/articles/PMC3035709/), PMID: 21295280). The reported proband was "a 4-year-old European boy with Pierre Robin sequence" with cleft of the secondary palate, micro/retrognathia, microstomia, malar hypoplasia, and oligodontia; his father and paternal aunt were similarly affected. The [Disease Ontology](https://disease-ontology.org/term/DOID:0080406) defines it as an orofacial cleft with autosomal dominant inheritance linked to variation in the chromosome 1p33 region near SNP rs3827730.

**Identifiers** (all retrieved this session):
| Resource | ID |
|---|---|
| OMIM (phenotype) | 613857 ([MedGen record](https://ncbi.nlm.nih.gov/medgen/462572)) |
| MONDO | MONDO:0013466 (orofacial cleft 13) — exact synonyms "OFC13", "orofacial cleft 13" (OLS4) |
| Disease Ontology | DOID:0080406 ([disease-ontology.org](https://disease-ontology.org/term/DOID:0080406)) |
| MedGen / UMLS | MedGen UID 462572; Concept ID C3151222 ([GTR conditions page](https://https.ncbi.nlm.nih.gov/gtr/conditions/C3151222)) |
| Parent term | MONDO:0000358 (orofacial cleft) |
| Orphanet / ICD-10 / ICD-11 / MeSH | No dedicated identifiers were retrieved this session; OFC13 appears to lack its own Orphanet entry and would be coded under general cleft-palate rubrics. |

**Synonyms:** OFC13; "orofacial cleft 13". MedGen lists the synonym OFC13 only.

**Data provenance:** All clinical information is **aggregated disease-level** (OMIM/MedGen/HPO curation) deriving from a **single published family (3 affected individuals)** plus case–control/trio association cohorts — not from EHR-level patient data. HPO frequency annotations are literally "3/3" (the three family members), per the [JAX HPO annotation API](https://ontology.jax.org/api/network/annotation/OMIM:613857).

---

## 2. Etiology

**Disease causal factors.** OFC13 is genetic. The defining lesion is **haploinsufficiency of FAF1** (HGNC:3578): a familial balanced translocation 46,XY,t(1;2)(p34;q33) whose 1p breakpoint "interrupts FAF1 within its first intron"; the 2q33 breakpoint region contains no genes and was judged unlikely to contribute. Affymetrix 50K SNP array showed no copy-number change, and the proband's lymphocytes showed lowered FAF1 expression versus controls (PMID: 21295280). The abstract concludes: *"Our findings therefore identify FAF1 as a regulator of CNC [cranial neural crest] differentiation"* and show it predisposes humans to cleft palate.

**Genetic risk factors.**
- **rs3827730** (intragenic *FAF1* SNP; risk allele T). The TT genotype conferred RR 2.72 (95% CI 1.49–4.98, p=0.001) for CPO in the Belgian cohort; combined European cohorts (1,656 individuals incl. Iowa; 596 affected): TDT p=0.0003, RR 1.47 (1.17–1.86). Direct quote from the paper: *"The TT genotype of rs3827730 in the child was associated with an overall 1.47-fold increased risk of CPO."* The total study base was 7,597 individuals from 2,530 trios (PMID: 21295280). Replication was inconsistent: no significant association in Iowa (RR 1.23, p=0.57), Germany (RR 1.17, p=0.62), the Netherlands (RR 1.02), Texas European-descent CL/P (TDT p=0.38), Texas Mexican-Hispanic CL/P (p=0.14), or a small Philippine CPO sample (p=0.52); significant in Italy (RR 2.04, p=0.034) and Eurocran/Italcleft (RR 1.38, p=0.036).
- Rare coding variants (p.Pro177Ser, p.Arg275Trp, synonymous p.Val220Val) were found in a screen of 228 cleft individuals (including 34 with Pierre Robin sequence) but **none was significantly associated** with clefting (PMID: 21295280).
- Family history: autosomal dominant transmission in the index family (father → son; aunt affected).
- No independent replication cohort for *FAF1* beyond the original authors' analysis was found in this session's searches; a later genome-wide study of nonsyndromic CPO identified a *GRHL3* missense variant as its principal finding and listed FAF1 only among prior candidate genes ([PMC4833215](https://pmc.ncbi.nlm.nih.gov/articles/PMC4833215)). Treat the FAF1–OFC13 gene-disease relationship as supported chiefly by one group's multi-pronged study.

**Environmental risk factors** (from the general nonsyndromic orofacial cleft literature; no OFC13-specific exposure data exist):
- Maternal **smoking**: a 2021 systematic review/meta-analysis of 16 studies reported a summary OR of ~1.42 for CL/P with a population attributable fraction of ~4% ([SAGE/Cleft Palate Craniofac J](https://journals.sagepub.com/doi/10.1177/10556656211040015); see also [pubmed 34569861](https://www.pubmed.gov/34569861/)). Passive smoke exposure also raised oral cleft risk in a large international population-based study (active maternal smoking OR 1.27; PMID: 27045073).
- CHEBI:27470 (folic acid) deficiency/non-supplementation (see Protective Factors).

**Protective factors.**
- *Genetic:* none reported for OFC13.
- *Environmental:* maternal **folic acid**/multivitamin use was inversely associated with CL/P (pooled OR ~0.70–0.75) in meta-analyses ([PMC3745533](https://pmc.ncbi.nlm.nih.gov/articles/PMC3745533); [Nature/EJHC article](https://www.nature.com/articles/6401292)), though the reviews caution that folate's effect cannot be cleanly separated from other nutrients, and a CPO-specific pooled estimate was not found.

**Gene–environment interactions.** No GxE data specific to *FAF1*/OFC13 were retrieved. GxE interactions (e.g., variant × maternal smoking) are documented for other cleft loci but were not assessed in the FAF1 paper.

---

## 3. Phenotypes

All annotations derive from the single reported family (PMID: 21295280), curated by HPO ([JAX annotation API for OMIM:613857](https://ontology.jax.org/api/network/annotation/OMIM:613857)). All are congenital, structural, physical manifestations (clinical signs); there are no laboratory or behavioral phenotypes.

| Phenotype | HPO term | Frequency | Onset | Severity/course |
|---|---|---|---|---|
| Cleft soft palate | HP:0000185 (Cleft soft palate) | 3/3 affected | Congenital (defect arises between ~7th–12th gestational week per [MedGen](https://ncbi.nlm.nih.gov/medgen/462572)) | Structural; stable; surgically correctable |
| Retrognathia | HP:0000278 (Retrognathia) | 3/3 | Congenital | Part of Pierre Robin presentation |
| Micrognathia | HP:0000347 (Micrognathia) | 3/3 | Congenital | Part of Pierre Robin presentation |
| Malar flattening | HP:0000272 (Malar flattening) | 3/3 | Congenital | Mild dysmorphism |
| Oligodontia | HP:0000677 (Oligodontia) | frequency not annotated | Evident in childhood dentition | Requires dental management |
| Inheritance annotation | HP:0000006 (Autosomal dominant inheritance) | — | — | — |

The proband also had **microstomia** and presented clinically as **Pierre Robin sequence** (HP:0000201 (Pierre-Robin sequence)) — the triad context in which micrognathia displaces the tongue and prevents palatal shelf fusion. The HPO disease record itself does not annotate microstomia or PRS as terms.

**Quality-of-life impact** (extrapolated from cleft palate/PRS literature, not OFC13-specific): neonatal feeding difficulty and upper-airway obstruction (PRS infants: prone positioning used in ~92%, with nasopharyngeal airways or tracheostomy in refractory cases, per a 2022 Cleft Palate-Craniofacial J series cited in search results); velopharyngeal insufficiency and hypernasal speech requiring speech therapy; conductive hearing issues from Eustachian dysfunction; dental rehabilitation needs from oligodontia. Systematic outcome evaluations in Robin sequence are lacking (PMID: 21464188: "systematic evaluations of treatments and clinical outcomes for children with RS are lacking").

---

## 4. Genetic/Molecular Information

**Causal gene: FAF1** (retrieved from [HGNC REST](https://rest.genenames.org/fetch/symbol/FAF1)):
- HGNC:3578 (Fas associated factor 1); location **1p32.3** (HGNC) — note the paper describes the translocation band as 1p34 and the Disease Ontology says 1p33; these refer to the same locus under different banding resolutions/assemblies. Flag for curation: record gene location as 1p32.3 per current HGNC.
- NCBI Gene ID 11124; Ensembl ENSG00000185104; UniProt Q9UNN5; OMIM gene 604460.
- Aliases: CGI-03, hFAF1, UBXD12, UBXN3A; "TNFRSF6-associated factor 1", "UBX domain protein 3A".

**Pathogenic variation in OFC13:**
- **Structural variant (germline):** balanced reciprocal translocation t(1;2)(p34;q33) with the 1p breakpoint in *FAF1* intron 1 → predicted **loss of function / haploinsufficiency**; reduced *FAF1* mRNA confirmed in proband lymphocytes (PMID: 21295280). Variant class: chromosomal translocation / gene disruption. Germline, inherited (father and son both carried 46,XY,t(1;2)(p34;q33)).
- **Susceptibility SNP:** rs3827730, risk allele T, recessive-model risk genotype TT (RR 1.47 combined; details in §2). One cohort report noted T-allele enrichment of ~75% of alleles in CPO patients vs ~60% in CL/P patients (search-result snippet from the association literature). No gnomAD allele-frequency lookup for rs3827730 was retrieved this session.
- **Coding variants:** p.Pro177Ser, p.Arg275Trp, p.Val220Val (synonymous) found in patients but not statistically associated — effectively VUS (PMID: 21295280). No ClinVar classifications for FAF1-cleft variants were retrieved this session; notably, the HPO/MedGen records list **no gene association** for OMIM:613857, suggesting the OMIM gene–phenotype link may be provisional (the OMIM entry itself could not be read to confirm a "?" designation).
- **Functional consequence:** loss of function (reduced expression), demonstrated also in sporadic patients: FAF1 expression in lymphocytes was significantly lower in CPO (p=0.0015) and CL/P (p=0.01) patients than controls (values from model-extracted portion of PMC3035709 — verify against full text).

**Modifier genes:** none established. The incomplete penetrance of rs3827730 effects across populations implies modifiers, but none identified.

**Epigenetics:** no OFC13-specific epigenetic data retrieved.

**Chromosomal abnormalities:** the t(1;2)(p34;q33) translocation itself (above); no CNVs at the locus in 140 cleft patients screened (per association-literature snippet), and no CNVs on 50K array in the index family.

---

## 5. Environmental Information

No OFC13-specific environmental factors are documented. For nonsyndromic cleft palate generally (applicable as background risk modifiers): maternal active and passive tobacco smoke exposure increases oral cleft risk (OR ~1.27–1.42; PMID: 27045073; [2021 meta-analysis](https://journals.sagepub.com/doi/10.1177/10556656211040015)); folic acid/multivitamin use is protective (OR ~0.70–0.75; [PMC3745533](https://pmc.ncbi.nlm.nih.gov/articles/PMC3745533)). **Infectious agents: not applicable** — no pathogen is implicated.

---

## 6. Mechanism / Pathophysiology

**Causal chain** (numbered; evidentiary status marked):

1. Heterozygous disruption of *FAF1* (translocation through intron 1, or risk-allele effects at rs3827730) **leads to** reduced FAF1 mRNA/protein dosage. [Demonstrated in patient lymphocytes, PMID: 21295280.]
2. Reduced FAF1 **results in** impaired differentiation of cranial neural crest cells (CL:0011012 (neural crest cell); UBERON:0003099 (cranial neural crest)) into chondrogenic lineages. [Demonstrated in zebrafish morphants: cranial neural crest cells fail to differentiate; migration markers (dlx2, sox10, crestin, foxd3, snail1b) were unchanged while differentiation markers were lost — i.e., the defect is in differentiation, not migration.]
3. Failed chondrogenic differentiation **results in** loss of sox9a and col2a1 expression and defective pharyngeal cartilage (GO:0014033 (neural crest cell differentiation); GO:0002062 (chondrocyte differentiation); CL:0000138 (chondrocyte); UBERON:0002539 (pharyngeal arch)). [Demonstrated: *"knockdown leads to pharyngeal cartilage defects and jaw abnormality"*; rescued by 200 pg zebrafish faf1 mRNA.]
4. In humans, deficient first-pharyngeal-arch skeletogenesis **leads to** mandibular hypoplasia (micrognathia/retrognathia; UBERON:0001684 (mandible)) and malar hypoplasia. [Inferred by cross-species extrapolation from zebrafish jaw cartilage phenotype to the human family's phenotype.]
5. Micrognathia **leads to** (in the Pierre Robin mechanism) posterior tongue displacement, which mechanically **prevents** elevation/fusion of the secondary palatal shelves (UBERON:0005619 (secondary palatal shelf); UBERON:0001716 (secondary palate)) during gestational weeks 7–12, **resulting in** cleft of the soft palate (UBERON:0001733 (soft palate)). [Inferred — classical PRS mechanism; the family presented as PRS. A direct intrinsic role of FAF1 in palatal shelves was not studied.]
6. Branch (molecular, hypothetical): FAF1 normally inhibits NF-κB (reported to block nuclear translocation of RelA/p65, per the [Menges et al. 2009 FAF1 review](https://pmc.ncbi.nlm.nih.gov/articles/PMC2739729)); FAF1 loss **may lead to** de-repressed NF-κB signaling (GO:0007249 (canonical NF-kappaB signal transduction)), which **may lower** SOX9/COL2A1 expression in chondrogenic precursors. [Explicitly labeled hypothetical in the paper's discussion; IKK-deficient and Irf6-null mice are cited as context.]
7. Branch (apoptosis, largely excluded as primary mechanism in fish): FAF1 is a pro-apoptotic Fas-signaling protein (potentiates Fas/CD95-mediated apoptosis via FADD and caspase-8 interactions; GO:0006915 (apoptotic process)), but zebrafish morphant phenotypes **persisted with p53 morpholino co-injection**, arguing the cartilage defect is not simply apoptotic. [Demonstrated in the model.]

**Protein function context** (from the [FAF1 review, PMC2739729](https://pmc.ncbi.nlm.nih.gov/articles/PMC2739729) and [Wikipedia/GeneCards summaries](https://en.wikipedia.org/wiki/FAF1)): FAF1 is a multidomain UBX-family adaptor (GO:0043130 (ubiquitin binding)) implicated in Fas-mediated apoptosis potentiation (its pro-apoptotic activity maps to the UB2 domain, separable from Fas binding), NF-κB inhibition, and ubiquitin/proteasome processes including ERAD (GO:0097466 (ubiquitin-dependent glycoprotein ERAD pathway) is the closest curated GO process). In OFC13 the relevant consequence is **loss of function**, not misfolding/aggregation.

**Molecular profiling / advanced technologies:** no transcriptomic, proteomic, metabolomic, single-cell, or spatial datasets specific to OFC13 were retrieved. Metabolic changes and immune involvement: not reported.

---

## 7. Anatomical Structures Affected

- **Primary organ/sites:** secondary palate — specifically the soft palate (UBERON:0001733 (soft palate); UBERON:0001716 (secondary palate); UBERON:0007375 (roof of mouth)); mandible (UBERON:0001684 (mandible)); malar/midface region; dentition (oligodontia).
- **Secondary involvement (clinical, PRS-type):** upper airway (obstruction from glossoptosis in micrognathic infants), middle ear/Eustachian function, speech apparatus (velopharyngeal insufficiency) — from the PRS/cleft management literature (PMID: 25046788; PMID: 37453893), not separately documented in the OFC13 family.
- **Body systems:** craniofacial skeletal, digestive (oral cavity/feeding), respiratory (neonatal airway), auditory.
- **Tissue/cell level:** cranial neural crest (UBERON:0003099 (cranial neural crest)) derivatives; neural crest cells (CL:0011012 (neural crest cell)) failing chondrocyte differentiation (CL:0000138 (chondrocyte)); pharyngeal arch cartilages in the zebrafish model (UBERON:0002539 (pharyngeal arch)), with strongest faf1 expression in mandibular and hyoid arches at 56 hpf.
- **Subcellular:** no disease-specific compartment pathology; FAF1 functions in cytoplasmic/nuclear signaling complexes (Fas DISC, NF-κB pathway) per the FAF1 review.
- **Lateralization:** cleft soft palate is a midline defect; no lateralization data reported.

---

## 8. Temporal Development

- **Onset:** congenital. The palatal defect arises during embryogenesis — MedGen notes soft palate clefting reflects a developmental defect between the **7th and 12th week of pregnancy** ([MedGen 462572](https://ncbi.nlm.nih.gov/medgen/462572)).
- **Onset pattern:** structural malformation present at birth; detected neonatally (cleft, micrognathia, possible airway/feeding problems) with dental anomalies (oligodontia) apparent as dentition develops.
- **Progression:** non-progressive/stable structural defect. Functional sequelae (speech, hearing, dental) evolve through childhood but the anatomic lesion does not progress. Mandibular "catch-up growth" is described in general Robin sequence literature; no OFC13-specific natural-history data exist.
- **Disease course:** chronic lifelong anatomy requiring staged correction; no remission concept applies.
- **Critical periods:** gestational weeks ~7–12 for palatogenesis (window for any preventive exposure modification); infancy for airway/feeding management; ~7–21 months typical window reported for palate repair in Robin-sequence patients (reported repair ages 7.28–20.6 months; PMID: 37453893); preschool years for speech intervention.

---

## 9. Inheritance and Population

- **Inheritance:** autosomal dominant (HP:0000006 (Autosomal dominant inheritance), annotated from PMID: 21295280; Disease Ontology concurs).
- **Penetrance/expressivity:** in the single family, the translocation segregated with phenotype in all three known carriers (apparently complete penetrance; n too small to generalize). The rs3827730 susceptibility allele is common and acts with **low penetrance** (RR ~1.5) under an apparently recessive (TT) model — OFC13 thus spans a Mendelian family and a polygenic-susceptibility signal. Expressivity in the family included variable combinations of cleft, micrognathia, and dental anomalies (3/3 for core features per HPO).
- **Anticipation, germline mosaicism, founder effects, consanguinity:** none reported.
- **Carrier frequency:** not applicable (dominant); population frequency of rs3827730-T was not retrieved from gnomAD this session (noted as ~60–75% of alleles in the studied patient groups, i.e., a common variant).
- **Epidemiology:** OFC13 as a Mendelian entity is known from **one family**; no prevalence/incidence estimates exist. Background epidemiology of its phenotype, cleft palate only: isolated CP is ~33% of oral clefts, affecting roughly **1–25 per 10,000 newborns** worldwide ([PMC4955481](https://pmc.ncbi.nlm.nih.gov/articles/PMC4955481) and related reviews); CPO shows a **female excess** (isolated CP prevalence in males ≈ two-thirds that of females; a population-based registry counted 97 male vs 152 female CPO live births — [Nature Sci Rep 2021](https://www.nature.com/articles/s41598-021-87229-4.pdf)). One hypothesis holds the female palate closes ~1 week later, extending vulnerability. The rs3827730 association was strongest in Belgian and Italian cohorts and absent in Philippine and US-Hispanic samples (PMID: 21295280) — population specificity of the susceptibility signal.

---

## 10. Diagnostics

- **Clinical examination:** neonatal inspection/palpation of the palate (soft-palate clefts and submucous clefts are missed more easily than lip clefts); assessment for Robin triad (micrognathia, glossoptosis, airway obstruction). Prenatal ultrasound can detect micrognathia; soft-palate-only clefts are difficult to see prenatally (general cleft literature; no OFC13-specific protocol).
- **Laboratory tests/biomarkers:** none specific. Reduced FAF1 lymphocyte expression was a research finding (qPCR vs ACTB; PMID: 21295280), not a validated diagnostic biomarker.
- **Imaging:** standard craniofacial assessment; no OFC13-specific imaging markers.
- **Genetic testing** (approach inferred from how the entity was found; no GTR panel listing for FAF1 was retrieved):
  - **Karyotyping** detected the defining t(1;2)(p34;q33) — relevant for familial cleft/PRS with apparently balanced rearrangement.
  - **Chromosomal microarray (CMA):** first-line for syndromic clefting; note CMA was *normal* in the OFC13 family (balanced translocation, no CNV), illustrating that CMA alone misses this mechanism.
  - **WES/WGS or cleft gene panels:** reasonable for familial CPO/PRS; whether commercial panels include *FAF1* was not verified this session. Sequencing of *FAF1* has low established yield (coding screen of 228 patients found no clearly pathogenic point mutations; PMID: 21295280).
  - FISH/breakpoint mapping to confirm gene disruption in translocation carriers (used in the original study via multiplex PCR/breakpoint cloning).
- **Differential diagnosis:** other causes of cleft soft palate ± Robin sequence — isolated Pierre Robin sequence (MONDO:0009869 (isolated Pierre-Robin syndrome)); *GRHL3*-related CPO (Van der Woude spectrum / nonsyndromic CPO per the 2016 genome-wide study, [PMC4833215](https://pmc.ncbi.nlm.nih.gov/articles/PMC4833215)); *IRF6*-related clefting; *SOX9*/*KCNJ2*-region (campomelic/PRS-associated) disorders; 22q11.2 deletion (velopharyngeal anomalies); Stickler syndrome (PRS + ocular/skeletal findings). Distinguishing OFC13 features: dominant transmission with oligodontia and malar flattening, and a detectable 1p rearrangement in the original family.
- **Screening:** no newborn or carrier screening applies; cascade karyotype/FISH testing is logical within a translocation family (standard genetic-counseling practice; no OFC13-specific guideline retrieved).

---

## 11. Outcome / Prognosis

No OFC13-specific outcome data exist (single family; the proband was reported at age 4, his father and aunt as adults — compatible with normal survival). From the general cleft palate / Robin sequence literature:

- **Survival/mortality:** isolated cleft palate is compatible with normal life expectancy after repair; mortality risk concentrates in the neonatal airway-obstruction period for Robin-sequence presentations (perioperative review, PMID: 25046788). No quantitative survival figures were retrieved.
- **Morbidity:** feeding difficulty in infancy; obstructive apnea (PRS); velopharyngeal insufficiency/hypernasality after repair; otitis media with effusion and conductive hearing loss; dental anomalies (oligodontia here) requiring prosthodontics/orthodontics; possible secondary surgeries. A 2023 review notes "disputes exist on the treatment protocol and prognosis" in PRS cleft care and that "palatoplasty and postoperative oedema would further narrow the airway," requiring close monitoring (PMID: 37453893).
- **Recovery potential:** good with multidisciplinary cleft-team care; most children achieve intelligible speech, though a subset needs secondary velopharyngeal surgery (general cleft literature; outcome syntheses for RS specifically are lacking, PMID: 21464188).
- **Prognostic factors:** severity of neonatal airway compromise, associated anomalies, timing/quality of repair (PMID: 37453893; PMID: 25046788). No molecular prognostic biomarkers.

---

## 12. Treatment

There is no FAF1-targeted therapy; management is the standard multidisciplinary pathway for cleft soft palate / Robin sequence.

- **Neonatal airway/feeding (PRS presentations):** prone positioning (used in ~92% in one nonsyndromic RS series), nasopharyngeal airway, specialized feeding; escalation to tongue-lip adhesion, mandibular distraction osteogenesis, or tracheostomy in severe obstruction (PMID: 25046788; PMID: 27563606 — a 266-case protocol series; 2022 Cleft Palate-Craniofacial J series). NCIT:C122608 (Tympanostomy Tube) placement is commonly combined with cleft surgery for middle-ear effusion (general practice).
- **Surgery:** palatoplasty / cleft palate repair — NCIT:C168380 (Palatorrhaphy) — with reported repair ages in PRS cohorts of **7.3–20.6 months**; technique selection and timing remain debated, and postoperative airway narrowing warrants monitoring (PMID: 37453893).
- **Rehabilitative/supportive:** speech-language therapy — NCIT:C159273 (Speech Language Therapy); audiology surveillance; orthodontic and prosthodontic management of oligodontia (implants/prostheses in adolescence); psychosocial support.
- **Pharmacotherapy / gene, cell, RNA, targeted, immunotherapies:** none exist or are in trials for OFC13; no FAF1-related interventional trials were identified in this session's searches (a targeted ClinicalTrials.gov query was not run; none surfaced in literature searches).
- **Genetic counseling:** NCIT:C15240 (Genetic Counseling) — essential given 50% transmission risk for translocation carriers plus the risk of unbalanced segregants in t(1;2) carriers (standard cytogenetic counseling; OFC13 family data show balanced-form transmission).
- **Pharmacogenomics:** not applicable.

---

## 13. Prevention

- **Primary prevention:** no OFC13-specific measure. General orofacial-cleft risk reduction: preconception/periconceptional folic acid (CHEBI:27470 (folic acid)) and multivitamin use (pooled OR ~0.70–0.75 for CL/P; [PMC3745533](https://pmc.ncbi.nlm.nih.gov/articles/PMC3745533)); maternal smoking cessation and avoidance of passive smoke (PMID: 27045073; [2021 meta-analysis](https://journals.sagepub.com/doi/10.1177/10556656211040015)). Whether these modify risk in FAF1-haploinsufficient pregnancies is unknown.
- **Secondary prevention:** prenatal ultrasound assessment (micrognathia detectable; palate views limited); in a known translocation family, prenatal karyotype/FISH or preimplantation genetic testing for the rearrangement is feasible (standard practice for familial translocations; no OFC13-specific guideline retrieved).
- **Tertiary prevention:** early airway/feeding management to prevent hypoxia and failure to thrive; timely palatoplasty and speech therapy to prevent entrenched velopharyngeal insufficiency; ear disease surveillance to prevent hearing-related speech/language delay (PMID: 37453893; PMID: 25046788).
- **Immunization/public health/prophylaxis:** not applicable beyond general maternal-health measures.

---

## 14. Other Species / Natural Disease

- **No naturally occurring FAF1-driven orofacial cleft is documented in animals** in the sources retrieved (no OMIA search result surfaced; OMIA was not directly queried — gap noted).
- **Orthologs:** mouse *Faf1* — MGI:109419 ([MGI marker page](https://www.informatics.jax.org/marker/MGI:109419); [IMPC gene page](https://mousephenotype.org/data/genes/MGI:109419)); zebrafish *faf1* (studied in NCBITaxon:7955 (Danio rerio); PMID: 21295280). Human NCBITaxon:9606 (Homo sapiens); mouse NCBITaxon:10090 (Mus musculus). NCBI Gene ID for human FAF1: 11124 (HGNC). Mouse/zebrafish NCBI Gene IDs were not retrieved this session.
- **Evolutionary conservation:** the 2011 paper's title asserts FAF1 "Has Conserved Function in Zebrafish"; zebrafish faf1 knockdown reproduces craniofacial cartilage/jaw defects rescued by faf1 mRNA — strong evidence the chondrogenic role is conserved across vertebrates (PMID: 21295280).
- **Zoonotic/transmission considerations:** not applicable (non-infectious).

---

## 15. Model Organisms

- **Zebrafish (primary disease model):** morpholino knockdown (faf1-MO-ATG and faf1-MO-Splice) in Danio rerio produced **pharyngeal cartilage defects and jaw abnormality** with loss of sox9a and col2a1 in cranial neural crest; phenotype persisted under p53-MO co-injection (not apoptosis-driven) and was **rescued by 200 pg faf1 mRNA** (PMID: 21295280). *Recapitulation:* models the mandibular/pharyngeal skeletal hypoplasia (micrognathia analog) well; *limitation:* zebrafish lack a mammalian secondary palate, so cleft soft palate itself cannot be modeled, and morpholino knockdown is transient.
- **Mouse:** a gene-trap *Faf1* allele (vector in intron 7, frameshift/premature termination; 129/Sv background; allele record [MGI:3795251](https://www.informatics.jax.org/allele/MGI:3795251)) causes **lethality of Faf1(GT/GT) embryos near the 2-cell stage**, attributed to depletion of maternal FAF1 (embryonic Faf1 mRNA appreciable from the 4-cell stage) — Adham et al., *Mol Hum Reprod* 2008, PMID: 18303090. A 2017 *Reproduction* study (Peng et al.) reported combined NLRP2 and FAF1 deficiency blocks early mouse embryogenesis. *Implication:* complete knockout dies far too early to model palatogenesis; **no conditional/heterozygous craniofacial mouse model of Faf1 was retrieved** — heterozygote craniofacial phenotyping (e.g., via [IMPC](https://mousephenotype.org/data/genes/MGI:109419)) is a gap worth checking at source.
- **Cellular/in vitro:** patient lymphocytes/lymphoblasts used for expression studies (PMID: 21295280); no iPSC or organoid models retrieved.
- **Resources:** MGI (gene MGI:109419; allele MGI:3795251), IMPC, ZFIN (hosts the [DOID:0080406 term record](https://zfin.org/action/ontology/term-detail/DOID:0080406)).

---

## Key Evidence Base (retrieved this session)

1. **Ghassibe-Sabbagh M, et al.** "FAF1, a Gene that Is Disrupted in Cleft Palate and Has Conserved Function in Zebrafish." *Am J Hum Genet* 2011;88(2):150–161. **PMID: 21295280**; DOI: 10.1016/j.ajhg.2011.01.003. — Defining paper for OFC13 (translocation, association, zebrafish model). Key quotes: *"the locus is strongly associated with cleft palate and shows an increased relative risk"*; *"Our findings therefore identify FAF1 as a regulator of CNC differentiation"*; *"The TT genotype of rs3827730 in the child was associated with an overall 1.47-fold increased risk of CPO."*
2. **Adham IM, et al.** Faf1 gene-trap mouse, 2-cell-stage lethality. *Mol Hum Reprod* 2008. **PMID: 18303090**.
3. **Menges CW, Altomare DA, Testa JR.** FAF1 functions review (apoptosis, NF-κB, ubiquitin). 2009. [PMC2739729](https://pmc.ncbi.nlm.nih.gov/articles/PMC2739729).
4. **Leslie EJ, et al. (2016)** genome-wide CPO study identifying GRHL3 (FAF1 cited as prior candidate). [PMC4833215](https://pmc.ncbi.nlm.nih.gov/articles/PMC4833215).
5. PRS/cleft management: **PMID: 37453893** (BJOMS 2023 review); **PMID: 25046788** (Anesth Analg 2014); **PMID: 21464188** (Pediatrics 2011); **PMID: 27563606** (Bütow 2016).
6. Environmental epidemiology: **PMID: 27045073** (passive smoking); [2021 smoking meta-analysis](https://journals.sagepub.com/doi/10.1177/10556656211040015) / [pubmed 34569861](https://www.pubmed.gov/34569861/); folate meta-analyses [PMC3745533](https://pmc.ncbi.nlm.nih.gov/articles/PMC3745533), [Nature EJHG](https://www.nature.com/articles/6401292).
7. Database records: [MedGen 462572](https://ncbi.nlm.nih.gov/medgen/462572); [GTR C3151222](https://https.ncbi.nlm.nih.gov/gtr/conditions/C3151222); [Disease Ontology DOID:0080406](https://disease-ontology.org/term/DOID:0080406); [JAX HPO annotations for OMIM:613857](https://ontology.jax.org/api/network/annotation/OMIM:613857); [HGNC FAF1](https://rest.genenames.org/fetch/symbol/FAF1); [MGI disease page](https://www.informatics.jax.org/disease/OMIM:613857); [IMPC Faf1](https://mousephenotype.org/data/genes/MGI:109419); [ZFIN DOID record](https://zfin.org/action/ontology/term-detail/DOID:0080406); [GeneCards OFC13 locus stub](https://www.genecards.org/card/OFC13); [Wikipedia FAF1](https://en.wikipedia.org/wiki/FAF1).

**Known gaps (not retrievable this session):** the OMIM 613857 full text (403 to automated access — the provisional "?" status of the FAF1–OFC13 relationship could not be confirmed); Orphanet/ICD/MeSH codes; gnomAD frequency for rs3827730; ClinVar entries for FAF1; GTR panel content; OMIA records. Portions of PMC3035709 beyond its first ~40k characters (patient expression p-values, coding-variant details, NF-κB discussion) came from a model-extracted summary of the page rather than verbatim text and should be verified against the full paper before database entry.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 14 |
| Resolved | 14 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 14 |
| On topic | 4 |
| Off topic | 1 |

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMC:PMC2739729` (6 mentions) - FAS-associated factor 1 (FAF1): diverse functions and implications for oncogenesis.
  - shared terms: faf1

Weighed against this report's own most characteristic terms: `cleft`, `palate`, `faf1`, `family`, `ofc13`, `disease`, `gene`, `translocation`, `robin`, `session`, `patient`, `rs3827730`, `soft`, `ofc13-specific`, `sequence`, `risk`, `prs`, `airway`, `micrognathia`, `expression`.

All extracted references resolved successfully.
Resolving is not the same as being relevant, though - see the references listed above as possibly off topic.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 38 |
| Resolved | 33 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 4 |
| Terms whose name was checked | 33 |
| Terms named correctly | 33 |
| Terms named as a **different** term | 0 |

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HGNC:3578` - called "Fas associated factor 1", "haploinsufficiency of FAF1"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:613857` (11 mentions)
- `DOID:0080406` (10 mentions)
- `MGI:109419` (8 mentions)
- `MGI:3795251` (4 mentions)

33 of 38 terms resolved to a current term; the rest could not be looked up either way.