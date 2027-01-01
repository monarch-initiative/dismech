---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-22T04:18:45.543360'
end_time: '2026-12-22T04:25:52.970524'
duration_seconds: 427.43
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: WDR5-Related Neurodevelopmental Disorder
  mondo_id: MONDO:0700365
  category: Mendelian
  causal_genes: WDR5
  omim_id: not recorded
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
  - claude-opus-5-6
  web_search_requests: 9
  num_turns: 25
  total_cost_usd: 1.579758385
  session_id: 2bd5b3f0-3207-4098-844e-a84c99e0c96a
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 204
  retrieval_calls: 202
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
citation_count: 39
reference_validation:
  total_references: 23
  verified: 23
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 23
  on_topic: 11
  validator_version: 0.8.0
term_validation:
  total_terms: 92
  verified: 91
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 75
  labels_matching: 75
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** WDR5-Related Neurodevelopmental Disorder
- **MONDO ID:** MONDO:0700365 (if available)
- **Causal gene(s):** WDR5
- **OMIM:** not recorded
- **Synonyms:** not recorded
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **WDR5-Related Neurodevelopmental Disorder** covering all of the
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

I've got the full text of the key WDR5 cohort paper. I'm now running one last check on testing guidelines, bone and mouse model papers and supportive care, and then I'll write the report.

# WDR5-Related Neurodevelopmental Disorder: Disease Characteristics Report

**Scope.** This report covers MONDO:0700365 (WDR5-related neurodevelopmental disorder), the autosomal dominant disorder caused by heterozygous, usually de novo variants in **WDR5** (HGNC:12757 (WDR5)). It does not cover *WDR45*, a similarly named but different gene.

**Evidence base**
- Nearly all clinical knowledge comes from one case series of 11 people: Snijders Blok et al., *HGG Advances* 2023;4(1):100157, [PMID 36408368](https://pubmed.ncbi.nlm.nih.gov/36408368/), [open PDF](https://pure-oai.bham.ac.uk/ws/portalfiles/portal/211634873/1-s2.0-S2666247722000744-main.pdf). It is called "the index cohort" below.
- I read that article in full. I could not get its supplement (Table S1, per-patient data; Notes S1–S2).
- Most other papers were read as abstracts only.
- OMIM, the medRxiv full text and the ClinVar web pages blocked access. ClinVar data came through the NCBI API.
- Statements marked *inference* are mine, not a source's.

---

## 1. Disease Information

**Overview.** MONDO defines this as "A neurodevelopmental disorder caused by variation in the WDR5 gene", with speech and language delay, motor delay and/or intellectual disability. Hypotonia, epilepsy and behavioural abnormalities are also common ([OLS4/MONDO](https://www.ebi.ac.uk/ols4/api/search?q=MONDO:0700365&ontology=mondo)). WDR5 is a core subunit of COMPASS-family histone H3K4 methyltransferase complexes. The index paper adds it to a list of COMPASS-family disease genes that includes *KMT2A*, *KMT2B*, *KMT2C*, *KMT2D*, *KDM6A*, *SETD1A* and *SETD1B* (PMID 36408368).

| Resource | Identifier or status |
|---|---|
| MONDO | MONDO:0700365 (WDR5-related neurodevelopmental disorder); parent MONDO:0100500 (Mendelian neurodevelopmental disorder) ([OLS4](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0700365)) |
| Gene | HGNC:12757 (WDR5); NCBI Gene 11091; gene MIM 609012; 9q34.2; UniProt P61964; MANE transcript NM_017588.3 ([HGNC](https://rest.genenames.org/fetch/symbol/WDR5)) |
| OMIM phenotype number | None found. The OMIM page was inaccessible, so absence is unconfirmed |
| Orphanet | A search of the Orphanet ontology for "WDR5" returned nothing ([OLS4](https://www.ebi.ac.uk/ols4/api/search?q=WDR5&ontology=ordo)) |
| Gene2Phenotype | G2P03417; monoallelic autosomal; confidence "moderate"; mechanism "undetermined" ([G2P](https://www.ebi.ac.uk/gene2phenotype/api/search/?query=WDR5&type=gene)) |
| ICD-10/ICD-11, MeSH | Not searched; no disease-specific code identified |

**Synonyms.** MONDO lists none. ClinVar uses "WDR5-related neurodevelopmental delay" and "WDR5-related disorders" as condition names ([ClinVar](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=clinvar&retmode=json&id=3375461,3369045,3026292,2428925)).

**Gene–disease validity**
- PanelApp Australia: **Strong** for neurodevelopmental disorder (2025). G2P: **Moderate** (2023) ([GenCC](https://thegencc.org/genes/HGNC:12757)).
- Genomics England: **Green** on the Intellectual disability and DDG2P panels ([PanelApp](https://panelapp.genomicsengland.co.uk/api/v1/genes/WDR5/)).
- SFARI Gene: score S (syndromic) ([SFARI](https://gene.sfari.org/database/human-gene/WDR5)).
- ClinGen has curated only a *different* disease, MONDO:0005453 (congenital heart disease), as **Limited** on 8 July 2024 ([ClinGen](https://search.clinicalgenome.org/kb/genes/HGNC:12757)). This should not be read as a rating of the neurodevelopmental disorder.

**Source of information.** The data are aggregated from individual patients, collected through GeneMatcher, international collaborations and clinical exome or genome studies (PMID 36408368).

---

## 2. Etiology

**Cause.** The cause is genetic: heterozygous germline variants in *WDR5*. All variants in the index cohort were confirmed de novo and none were in gnomAD (PMID 36408368).

**Genetic risk factors.** The causal variant is the only established one. No modifier genes or susceptibility loci were found.

**Environmental risk factors, protective factors and gene–environment interactions.** No human evidence was found for any of these. One animal study is only indirectly related: embryonic exposure to thymol and p-cymene caused social deficits through KDM5 inhibition, and inhibiting MLL/WDR5 rescued them (He 2026, [PMID 43135206](https://pubmed.ncbi.nlm.nih.gov/43135206/)). It does not show an effect in people with *WDR5* variants.

---

## 3. Phenotypes

Unless stated, all counts are from the index cohort (N = 11; PMID 36408368). Percentages are my arithmetic, and with so few patients they are imprecise.

Key abstract quote: *"All individuals had neurodevelopmental disorders including speech/language delays (n = 11), intellectual disability (n = 9), epilepsy (n = 7), and autism spectrum disorder (n = 4). Additional phenotypic features included abnormal growth parameters (n = 7), heart anomalies (n = 2), and hearing loss (n = 2)."*

### Neurodevelopmental and neurological

| Phenotype | Frequency | Detail | HPO term |
|---|---|---|---|
| Speech/language delay | 11/11 (100%) | Universal; variable severity | HP:0000750 (Delayed speech and language development) |
| Nonverbal | 3/11 (27%) | Severe end of the spectrum | HP:0001344 (Absent speech) |
| Expressive or mixed language disorder | 3/11 (27%) | | HP:0002463 (Language impairment) |
| Nasal speech | 5/11 (45%) | Paper does not say hyper- or hyponasal; HPO's nearest match is the hypernasal term | HP:0001611 (Hypernasal speech) |
| Verbal dyspraxia | 1/11 (9%) | | HP:0011098 (Speech apraxia) |
| Persistent stuttering | 1/11 (9%) | | HP:0025268 (Stuttering) |
| Intellectual disability | 9/11 (82%) | Mild to moderate; borderline functioning also seen | HP:0001249 (Intellectual disability) |
| – moderate (IQ 35–50) | 6/11 (55%) | | HP:0002342 (Moderate intellectual disability) |
| – mild (IQ 50–70) | 3/11 (27%) | | HP:0001256 (Mild intellectual disability) |
| Motor delay | 10/11 (91%) | "All but one individual"; walking at roughly 12–40 months (read from Figure 1) | HP:0001270 (Motor delay) |
| Epilepsy | 7/11 (64%) | "Different forms" | HP:0001250 (Seizure) |
| EEG abnormality without epilepsy | About 1/11 (Figure 1 chart) | | HP:0002353 (EEG abnormality) |
| Hypotonia | 6/11 (55%) | | HP:0001252 (Hypotonia) |
| Ataxia | 2/11 (18%) | | HP:0001251 (Ataxia) |
| Autism spectrum disorder | 4/11 (36%) diagnosed | About 2 more had autistic features (Figure 1 chart) | HP:0000717 (Autism) |
| ADHD | 2/11 (18%) | | HP:0007018 (Attention deficit hyperactivity disorder) |

**Seizure types.** The earlier 10-person preprint reported epilepsy in 6/10, from absence seizures to refractory generalized myoclonic epilepsy ([medRxiv, 2021](https://www.medrxiv.org/content/10.1101/2021.11.01.21265518v1.full)). I saw this only in a search extract, not the full text. Candidate terms are HP:0002123 (Generalized myoclonic seizure) and HP:0011147 (Typical absence seizure); confirm the subtype before using the latter.

### Growth, skeletal, cardiac and other

| Phenotype | Frequency | Detail | HPO term |
|---|---|---|---|
| Abnormal growth parameters | 7/11 (64%) | No consistent direction; head size ranged from about −2 to +4 SD (Figure 1) | – |
| Generalized overgrowth | 2/11 (18%) | Individuals 2 and 6 | HP:0001548 (Overgrowth) |
| Scoliosis | About 3/11 (Figure 1 chart) | | HP:0002650 (Scoliosis) |
| Kyphosis with L5 hemivertebra | Subset; count not given | | HP:0002808 (Kyphosis); HP:0002937 (Hemivertebrae) |
| Bilateral clubfeet | Subset; count not given | | HP:0001762 (Talipes equinovarus) |
| Hemihypertrophy of one leg | Subset; count not given | | HP:0001528 (Hemihypertrophy) |
| Heart abnormality | 2/11 (18%); unknown in about 1 | | HP:0001627 (Abnormal heart morphology) |
| – arrhythmia with decompensated heart failure | 1/11 | Required surgery | HP:0011675 (Arrhythmia); HP:0001635 (Congestive heart failure) |
| – left ventricular noncompaction | 1/11 | | HP:0012817 (Noncompaction cardiomyopathy) |
| Conductive hearing loss | 2/11 (18%) | Individuals 4 and 11 only | HP:0000405 (Conductive hearing impairment) |
| Frequent infections | 4/11 (36%) | One had combined immunodeficiency "likely caused by" a *TNFRSF13B* variant, so it should not be attributed to *WDR5* | HP:0002719 (Recurrent infections) |

### Facial features (eight individuals pictured)

| Feature | Individuals | HPO term |
|---|---|---|
| Bulbous nasal tip | 2, 4, 10 | HP:0000414 (Bulbous nose) |
| Low-set, posteriorly rotated and/or dysplastic ears | 2, 4, 7, 10 | HP:0000369 (Low-set ears); HP:0000358 (Posteriorly rotated ears) |
| Thin upper lip | 4, 10, 11 | HP:0000219 (Thin upper lip vermilion) |
| Ptosis | 11 | HP:0000508 (Ptosis) |
| Severe micrognathia (tracheostomy in one) | 4, 11 | HP:0000347 (Micrognathia) |
| Small mouth | 4, 11 | HP:0000160 (Narrow mouth) |
| Down-slanting palpebral fissures | 4, 11 | HP:0000494 (Downslanted palpebral fissures) |

### Person with a splice variant (not counted in the 11)

A person with de novo c.742-2del had normal development at age 4 but multiple malformations (PMID 36408368):
- HP:0000175 (Cleft palate), acquired HP:0000252 (Microcephaly), and HP:0004322 (Short stature) at −2 SD
- HP:0002984 (Hypoplasia of the radius) and HP:0009777 (Absent thumb), both on the right
- T7 HP:0003316 (Butterfly vertebrae)
- Left ventricular noncompaction

**Quality of life.** No quality-of-life instrument has been applied to this disorder. Speech impairment, intellectual disability and drug-resistant epilepsy are likely the main burdens (*inference*).

---

## 4. Genetic and Molecular Information

### Index cohort variants (NM_017588.3; PMID 36408368)

| Variant | Individuals | Predicted structural effect |
|---|---|---|
| c.505C>G p.(Ala169Pro) | 1 | Affects interaction with KMT enzymes |
| c.586C>T p.(Arg196Cys) | 2 | Likely affects both KMT and RbBP5 |
| c.602C>T p.(Ala201Val) | 1 | Affects RbBP5 |
| **c.623C>T p.(Thr208Met)** | **5** (recurrent) | Affects RbBP5 |
| c.637G>A p.(Asp213Asn) | 1 | Affects interaction with KMT enzymes |
| c.734A>G p.(Lys245Arg) | 1 | Cannot be predicted |

- The article's discussion once writes individual 10's variant as "p.(Asp231Asn)". Its variant list and figures say p.(Asp213Asn), so this looks like a typographical error.
- All CADD scores were above 22. SIFT and PolyPhen-2 called only Ala169Pro, Arg196Cys and Thr208Met pathogenic.

### Other reported variants

| Variant | Context | Interpretation |
|---|---|---|
| c.742-2del (splice acceptor, exon 12) | De novo; malformations with normal development at age 4 | Authors call it likely pathogenic; mRNA effect untested (PMID 36408368) |
| p.(Lys7Gln) | De novo; conotruncal heart defect with right aortic arch | Unclear whether this is the same disorder (PMID 36408368, citing [PMID 23665959](https://pubmed.ncbi.nlm.nih.gov/23665959/)) |
| p.Trp59Arg, p.Ser171Leu | ClinVar, likely pathogenic, one submitter each | No published phenotype found |
| p.Pro224Gln, p.Ala2Val, p.Trp95Cys, p.Leu143Arg, p.Arg196His, p.Val153Met | De novo, from autism cohorts, listed by SFARI ([PMID 37393044](https://pubmed.ncbi.nlm.nih.gov/37393044/), [PMID 42463903](https://pubmed.ncbi.nlm.nih.gov/42463903/)) | Pathogenicity not established; neither abstract mentions *WDR5* |

**ClinVar.** There are 63 single-gene *WDR5* records, of which four are pathogenic or likely pathogenic ([ClinVar](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&retmax=300&retmode=json&term=WDR5[gene]+AND+single_gene[prop]+AND+(clinsig_pathogenic[prop]+OR+clinsig_likely_pathogenic[prop]))):
- p.Thr208Met: Pathogenic, two submitters, no conflicts (VCV003026292). One cites PS2, PM1, PM2, PS4:Moderate and PP2.
- p.Arg196Cys: Pathogenic, one submitter (VCV003369045).
- p.Trp59Arg: Likely pathogenic, one submitter (VCV003375461).
- p.Ser171Leu: Likely pathogenic, one submitter (VCV002428925).

**Constraint and population data**
- The index paper reports a loss-of-function observed/expected upper bound (LOEUF) of 0.124. ClinGen's page shows 0.05 with pLI 1. The gap probably reflects different gnomAD releases (*inference*).
- The authors knew of no truncating variants in published disease cohorts, gnomAD or TOPMed (PMID 36408368).

**Functional consequence.** This is unresolved.
- The authors favour a dominant-negative or gain-of-function mechanism.
- G2P lists the mechanism as "undetermined".
- Genomics England tags the gene as one where loss-of-function variants do not cause this phenotype.
- ClinGen's heart disease curation, based on different variants, suggests loss of function.

**Origin.** Germline. Somatic *WDR5* variants were not reviewed.

**Chromosomal abnormalities.** DECIPHER listed 11 heterozygous deletions that include *WDR5*. All exceed 3 Mb and remove many other genes, so *WDR5*'s own contribution is unclear (PMID 36408368).

**Epigenetic information.** No DNA methylation signature was found. The authors name histone and DNA methylation profiling as future work.

---

## 5. Environmental Information

No environmental, lifestyle or infectious contributors have been reported. Infectious agents are not applicable to a de novo monogenic disorder.

---

## 6. Mechanism and Pathophysiology

### Ordered causal chain

1. A **de novo heterozygous missense variant** in *WDR5* **leads to** a single amino-acid change within or beside WD40 repeats 4–5. *Demonstrated in patients (PMID 36408368).*
2. The change **results in** a stable, normally expressed, normally localized mutant protein, not protein loss. *Demonstrated in flies for all six variants and in HEK293T cells for three (PMID 36408368).*
3. The altered surface, between the WIN and WBM binding sites, **is predicted to disrupt** contact with RbBP5 and/or KMT2 enzymes for five of six variants. ***Computational only.*** A live-cell assay did not find a biologically significant loss of RbBP5 binding for the three variants tested.
4. Disturbed complex assembly or activity **would lead to** abnormal H3K4 methylation and/or histone acetylation at developmental genes. ***Inferred;*** not measured in patient cells.
5. Abnormal gene regulation **branches** into:
   - **5a. Cortex.** WDR5 deficiency **leads to** lower reelin-receptor expression, **which results in** faulty neuron migration, dendrite polarity and spines. *Shown by knockdown ([PMID 35672601](https://pubmed.ncbi.nlm.nih.gov/35672601/)).* This **may cause** intellectual disability, language impairment and autism (*inferred*).
   - **5b. Mature synapses.** Wdr5 loss in excitatory neurons **leads to** altered synapses and dysregulated learning-related genes, **which results in** impaired memory. *Shown in conditional knockout mice ([PMID 42809382](https://pubmed.ncbi.nlm.nih.gov/42809382/)).*
   - **5c. Excitability.** Neuronal WDR5 **drives** ARID5B expression, **which represses** GABA-A receptor subunits and **promotes** seizures. *Shown in a temporal lobe epilepsy model ([PMID 41510154](https://pubmed.ncbi.nlm.nih.gov/41510154/)).* The link to this disorder is *inferred*. Here *reducing* WDR5 was protective, so it would fit a gain-of-function variant better than loss of function.
   - **5d. Skeleton.** Altered Wdr5 dosage **changes** the pace of osteoblast and chondrocyte differentiation. *Shown in chick and mouse ([PMID 20533303](https://pubmed.ncbi.nlm.nih.gov/20533303/), [PMID 16730692](https://pubmed.ncbi.nlm.nih.gov/16730692/)).* The link to patients' skeletal findings is *inferred*.
   - **5e. Heart and laterality.** Wdr5 depletion **impairs** cilium formation, **which leads to** left-right patterning defects. *Shown in frog ([PMID 30377171](https://pubmed.ncbi.nlm.nih.gov/30377171/)).* Its relevance to patients' heart findings is *inferred*; the study was prompted by p.Lys7Gln, not by a variant from the index cohort.

### Evidence against simple loss of function

The authors write that stable expression plus the absence of truncating variants *"argues against a sole loss-of-function effect as the underlying pathogenic mechanism."* Their abstract concludes the results *"suggest that dominant-negative or gain-of-function mechanisms might be at play"* (PMID 36408368). Neither mechanism has been directly shown. This matters because most model data below come from knockdown or knockout, which may not mimic the human variants.

### Molecular function

- WDR5 is a 334-amino-acid scaffold protein. With RBBP5 and ASH2L it stimulates the methyltransferase activity of KMT2A–D and SETD1A/B ([UniProt P61964](https://rest.uniprot.org/uniprotkb/P61964.txt)).
- It belongs to several complexes: GO:0048188 (Set1C/COMPASS complex), GO:0044665 (MLL1/2 complex), GO:0044666 (MLL3/4 complex), GO:0044545 (NSL complex) and GO:0140672 (ATAC complex).
- Wysocka et al. (2005) showed that WDR5 binds methylated H3K4 and that *"WDR5 is essential for vertebrate development"* ([PMID 15960974](https://pubmed.ncbi.nlm.nih.gov/15960974/)).
- It has roles beyond chromatin. It supports apical actin in multiciliated cells ([PMID 30205038](https://pubmed.ncbi.nlm.nih.gov/30205038/)) and helps organize microtubules and the mitotic spindle ([PMID 39661677](https://pubmed.ncbi.nlm.nih.gov/39661677/)).
- In *C. elegans*, WDR-5 *"profoundly shapes gene expression through RBBP-5-independent mechanisms"* ([PMID 41882729](https://pubmed.ncbi.nlm.nih.gov/41882729/)).

### Links to other neurodevelopmental genes

- **ANKRD11** (KBG syndrome) recruits WDR5 to the *Setd5* promoter ([PMID 40520101](https://pubmed.ncbi.nlm.nih.gov/40520101/)).
- **ADNP** forms a proposed complex with WDR5 and HDAC2 ([PMID 41174994](https://pubmed.ncbi.nlm.nih.gov/41174994/)).
- **KMT2D:** modelling suggests a Kabuki-associated truncation disrupts its WDR5-binding motif ([PMID 42986493](https://pubmed.ncbi.nlm.nih.gov/42986493/)).
- **RNF220** degrades WDR5. In *Rnf220*+/− mice, abnormal hindbrain Hox expression was rescued by a WDR5 inhibitor or *Wdr5* ablation ([PMID 39526890](https://pubmed.ncbi.nlm.nih.gov/39526890/)).

### Suggested annotations

- **Molecular function:** GO:0042800 (histone H3K4 methyltransferase activity), as a contributing subunit
- **Biological process:** GO:0006338 (chromatin remodeling); GO:0006357 (regulation of transcription by RNA polymerase II); GO:0001764 (neuron migration); GO:0016358 (dendrite development); GO:0050808 (synapse organization); GO:0007613 (memory); GO:0060271 (cilium assembly); GO:0007368 (determination of left/right symmetry)
- **Cell types:** CL:0000598 (pyramidal neuron); CL:0011020 (neural progenitor cell); CL:0000062 (osteoblast); CL:0000138 (chondrocyte); CL:0005012 (multiciliated epithelial cell)

**Not available.** I found no patient transcriptomic, proteomic, metabolomic, single-cell or spatial data. No metabolic defect has been described, and there is no evidence of primary immune dysfunction.

---

## 7. Anatomical Structures Affected

| Level | Structures | Basis |
|---|---|---|
| Primary organ | UBERON:0000955 (brain) | Universal neurodevelopmental involvement (PMID 36408368) |
| Brain regions | UBERON:0000956 (cerebral cortex); UBERON:0002421 (hippocampal formation) | Mouse data only (PMIDs 35672601, 42809382) |
| Other organs | UBERON:0001130 (vertebral column); UBERON:0000948 (heart); UBERON:0001690 (ear) | Subsets of patients (PMID 36408368) |
| Subcellular | GO:0005634 (nucleus); GO:0000922 (spindle pole) | [UniProt](https://rest.uniprot.org/uniprotkb/P61964.txt) |

**Lateralization.** There is no consistent pattern. Clubfeet were bilateral, while leg hemihypertrophy was one-sided. The article text does not describe brain MRI findings.

---

## 8. Temporal Development

- **Onset:** Developmental, with delays in speech and walking in early childhood. Structural anomalies such as hemivertebra and clubfeet are congenital by nature. Age at seizure onset is not given in the article text.
- **Course:** No longitudinal study exists. The article does not describe regression. A chronic, non-progressive, lifelong course is the reasonable expectation (*inference*).
- **Age range:** The cohort includes both children and adults, judging from the published photographs.
- **Stages, remission and critical periods:** No human data. Impaired memory after *postnatal* deletion in mice suggests that WDR5 is also needed after birth (PMID 42809382).

---

## 9. Inheritance and Population

- **Prevalence and incidence:** Unknown. Eleven missense cases plus one splice case were in the index paper; later database entries add a few more. No valid population estimate can be derived.
- **Inheritance:** Autosomal dominant (monoallelic), almost always de novo so far.
- **Penetrance:** Unknown. Every reported carrier was found because they were affected, which biases any estimate.
- **Expressivity:** Highly variable. *"The variable expressivity of associated features and severity of symptoms is prominent"* (PMID 36408368). Among the five people with p.Thr208Met, cognition ranged from borderline to moderate disability, and growth from normal to generalized overgrowth.
- **Recurrence:** p.Thr208Met and p.Arg196Cys recur in unrelated people. As both are de novo, this points to repeated mutation, not a founder effect (*inference*).
- **Germline mosaicism:** None reported, though it cannot be excluded for a de novo disorder.
- **Anticipation, consanguinity and carrier frequency:** Not applicable to this pattern.
- **Sex ratio, ethnicity and geography:** The article text gives no sex ratio and no population enrichment.

---

## 10. Diagnostics

**Genetic testing.** Exome or genome sequencing is the practical route, because the features are nonspecific.
- The ACMG guideline says: *"We strongly recommend that ES/GS be considered as a first- or second-tier test for patients with CA/DD/ID"* (Manickam 2021, [PMID 34211152](https://pubmed.ncbi.nlm.nih.gov/34211152/)).
- **Trio testing** is especially useful because de novo status is key evidence (*inference*).
- **Gene panels:** *WDR5* is on Genomics England's Intellectual disability and DDG2P panels.
- **Chromosomal microarray** can find large 9q34 deletions but will miss the missense variants that define this disorder.
- **RNA studies** could clarify splice variants such as c.742-2del.
- Karyotype, FISH, mitochondrial and repeat-expansion testing have no specific role.

**Interpretation cautions (*inference*).** Missense variants in WD40 repeats 4–5 near residues 169–245 are the most convincing. Truncating variants should not be assumed to cause this disorder.

**Biomarkers and biopsy.** None are established.

**Suggested clinical assessment.** No published guideline exists. Based on reported features, reasonable steps are:
- EEG if seizures are suspected
- NCIT:C16525 (Echocardiography Test) and ECG
- Hearing test
- Spine examination
- Growth tracking
- Speech, cognitive and autism assessments

**Clinical criteria.** None exist. Diagnosis rests on a compatible phenotype plus a pathogenic or likely pathogenic variant.

**Differential diagnosis.** The table is a biology-based suggestion; I did not retrieve comparative clinical studies. Sequencing separates these conditions.

| Condition | Gene basis for overlap |
|---|---|
| MONDO:0016512 (Kabuki syndrome) | *KMT2D*, *KDM6A*: COMPASS family |
| MONDO:0011518 (Wiedemann-Steiner syndrome) | *KMT2A*: direct WDR5 partner |
| MONDO:0007846 (KBG syndrome) | *ANKRD11*: recruits WDR5 |
| MONDO:0012496 (Koolen-de Vries syndrome) | *KANSL1*: NSL complex, which contains WDR5 |
| *SETD1A*- and *SETD1B*-related disorders | COMPASS catalytic subunits |

**Screening.** No newborn or carrier screening exists or would be useful for a mostly de novo condition.

---

## 11. Outcome and Prognosis

- **Survival, life expectancy and mortality:** No data. Adults are included in the cohort.
- **Function:** Outcomes range from borderline cognition to moderate intellectual disability; 3/11 remained nonverbal.
- **Serious complications reported:** heart failure needing surgery (1), left ventricular noncompaction (1), and severe micrognathia needing tracheostomy (1) (PMID 36408368).
- **Prognostic factors:** None validated. The authors *"did not observe any clear genotype-phenotype correlation."*

---

## 12. Treatment

**No disease-specific treatment exists**, and I found no treatment-response data for this disorder. Management follows general practice for each symptom (*inference from phenotype*):

| Need | Intervention | NCIT term |
|---|---|---|
| Speech/language impairment | Speech therapy; communication aids if nonverbal | NCIT:C159273 (Speech Language Therapy) |
| Motor delay, hypotonia | Physical and occupational therapy | NCIT:C15302 (Physical Therapy); NCIT:C121351 (Occupational Therapy) |
| Epilepsy | Antiseizure drugs chosen by seizure type; no gene-specific preference | NCIT:C264 (Anticonvulsant Agent) |
| Autism, ADHD | Behavioural and educational support | NCIT:C15184 (Behavioral Intervention) |
| Learning | Individual educational support | NCIT:C159269 (Special Education) |
| Severe micrognathia with airway obstruction | Airway surgery | NCIT:C15341 (Tracheotomy) |
| Heart, spine, foot and hearing problems | Specialist care | – |

**Experimental and targeted therapy**
- WDR5 WIN-site inhibitors are being developed for **cancer**. A 2025 patent review noted *"the absence of safety or efficacy data in humans"* ([PMID 39706200](https://pubmed.ncbi.nlm.nih.gov/39706200/)). Brain-penetrant compounds are at the preclinical stage for glioblastoma ([PMID 42084925](https://pubmed.ncbi.nlm.nih.gov/42084925/)).
- They should not be considered for this disorder. The disease mechanism is unproven, WDR5 is essential for development, and the known variants are not near the WIN site.
- A ClinicalTrials.gov search for "WDR5" returned one study, an unrelated gastric cancer biomarker study (NCT07069842) ([ClinicalTrials.gov](https://clinicaltrials.gov/api/v2/studies?query.term=WDR5&pageSize=20&fields=NCTId,BriefTitle,OverallStatus,Condition)).
- No gene, cell or RNA therapy was found. If the mechanism proves dominant-negative or gain-of-function, simple gene replacement may not work, and allele-specific silencing would be a more logical approach (*inference*).

**Pharmacogenomics.** No data.

---

## 13. Prevention

- **Primary prevention:** None. De novo variants cannot currently be prevented.
- **Secondary prevention:** Early sequencing allows early therapy and checks for heart, hearing, spine and seizure problems.
- **Tertiary prevention:** Monitoring for seizures, scoliosis, heart disease and hearing loss. No published schedule exists.
- **Genetic counselling:** NCIT:C15240 (Genetic Counseling).
  - An affected person has a theoretical 50% chance of passing on the variant (standard autosomal dominant inheritance).
  - For parents of a child with a de novo variant, recurrence risk is generally low but not zero, because of possible germline mosaicism. No *WDR5*-specific figure exists.
  - Prenatal or preimplantation testing is technically possible once the family's variant is known.
- **Immunization, public health, behavioural and environmental measures:** No disease-specific role.

---

## 14. Other Species and Natural Disease

**Natural disease.** I found no report of naturally occurring *WDR5* disease in animals. OMIA was not searched directly. The disorder is not transmissible.

**Conservation.** Even *Trichoplax adhaerens*, a simple multicellular animal, has a protein about 90% similar to human WDR5 (PMID 36408368).

**Orthologs** (NCBI Gene)

| Species | Gene | Gene ID |
|---|---|---|
| NCBITaxon:10090 (Mus musculus) | *Wdr5* | 140858 |
| Rat | *Wdr5* | 362093 |
| Zebrafish | *wdr5* | 406372 |
| NCBITaxon:8364 (Xenopus tropicalis) | *wdr5* | 496891 |
| NCBITaxon:7227 (Drosophila melanogaster) | *wds* | 53428 |
| NCBITaxon:6239 (Caenorhabditis elegans) | *wdr-5.1* | 175474 |

---

## 15. Model Organisms

**No knock-in animal carrying a patient variant at the native locus was found.** This is the main gap in the field.

| Model | Key finding | Relevance and limits |
|---|---|---|
| Mouse, postnatal knockout in excitatory forebrain neurons (Wang 2026, PMID 42809382) | Impaired learning and memory; altered spines and synapses. *"these findings identify Wdr5 as a critical regulator of synaptic development and memory consolidation"* | Closest match for cognition. Loss of function, males only, starts after birth |
| Developing cortex, knockdown (Ka 2022, PMID 35672601) | Defective neuron migration and dendrite polarity | Supports a developmental role; not a human variant |
| Temporal lobe epilepsy model, WDR5 knockdown or inhibition (Gu 2026, PMID 41510154) | Reducing WDR5 was anti-epileptogenic | Relevant to seizures; models acquired epilepsy |
| Mouse, blood-specific knockout (Liu 2023, [PMID 37061728](https://pubmed.ncbi.nlm.nih.gov/37061728/)) | Embryonic lethality with defective red-cell formation | Shows WDR5 is essential; anaemia is not reported in patients |
| Mouse, osteoblast overexpression (Gori 2006, PMID 16730692) | Faster osteoblast differentiation | Shows dosage sensitivity of bone |
| Chick limb, knockdown (Zhu 2010, PMID 20533303) | Delayed bone formation, shortened skeletal elements | Partial parallel to skeletal findings |
| *Xenopus*, depletion (Kulkarni 2018, PMID 30377171) | Left-right patterning and cilia defects; H3K4-independent role | Relevant to p.Lys7Gln and heart disease |
| *Drosophila*, mushroom-body *wds* knockdown (PMID 36408368) | **No** short- or long-term memory deficit | Negative result; does not model a missense variant |
| *Drosophila* and HEK293T cells expressing human variants (PMID 36408368) | Normal protein level and localization | The only direct tests of patient variants |

**Resources.** The International Mouse Phenotyping Consortium has no *Wdr5* phenotype data. ES cells were produced, but null and CRISPR allele production is listed as withdrawn ([IMPC](https://www.ebi.ac.uk/mi/impc/solr/gene/select?q=marker_symbol:Wdr5&wt=json)).

---

## Key Conclusions and Gaps

**Well supported**
- De novo *WDR5* missense variants cause a neurodevelopmental disorder. Evidence includes a recurrent variant in five unrelated people and strong gene constraint.
- Speech/language delay is universal in the cohort. Motor delay, intellectual disability, epilepsy and hypotonia each affect more than half.

**Uncertain**
- The molecular mechanism. Predicted loss of RbBP5 binding was not confirmed in cells.
- Whether splice variants, p.Lys7Gln and the autism-cohort variants belong to the same disorder.
- Whether individuals 4 and 11, with distinct facial features and hearing loss, have an additional mechanism, as the authors suggest.

**Missing**
- Prevalence, penetrance, natural history, survival, quality-of-life and treatment data
- Patient-cell chromatin, RNA or methylation studies
- A patient-variant knock-in model

**Curation notes**
- Frequencies should be recorded as n/11 with PMID 36408368. Those marked "Figure 1 chart" were read from graphics and should be checked against Table S1.
- The 10-person preprint and the 11-person article overlap and must not be added together.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 23 |
| Resolved | 23 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 23 |
| On topic | 11 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 92 |
| Resolved | 91 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Terms whose name was checked | 75 |
| Terms named correctly | 75 |
| Terms named as a **different** term | 0 |

91 of 92 terms resolved to a current term; the rest could not be looked up either way.