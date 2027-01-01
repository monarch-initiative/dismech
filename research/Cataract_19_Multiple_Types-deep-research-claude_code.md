---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-24T00:14:42.327267'
end_time: '2026-12-24T00:19:48.472190'
duration_seconds: 306.15
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Cataract 19 Multiple Types
  mondo_id: MONDO:0014111
  category: Mendelian
  causal_genes: LIM2
  omim_id: OMIM:615277
  synonyms: cataract type 19; CTRCT19; LIM2 early-onset non-syndromic cataract; early-onset
    non-syndromic cataract caused by mutation in LIM2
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
  web_search_requests: 15
  num_turns: 25
  total_cost_usd: 1.4852333399999997
  session_id: b2fa34eb-2eed-43a7-92a4-ef0ba9ddd32c
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  - Read
  tool_calls: 33
  retrieval_calls: 30
  assistant_text_blocks: 7
citation_count: 28
reference_validation:
  total_references: 12
  verified: 12
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 12
  on_topic: 10
  validator_version: 0.8.0
term_validation:
  total_terms: 14
  verified: 10
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 10
  labels_matching: 9
  labels_variant: 1
  not_configured: 3
  not_configured_terms:
  - DOID:0110263
  - MGI:104698
  - MGI:5304394
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Cataract 19 Multiple Types
- **MONDO ID:** MONDO:0014111 (if available)
- **Causal gene(s):** LIM2
- **OMIM:** OMIM:615277
- **Synonyms:** cataract type 19; CTRCT19; LIM2 early-onset non-syndromic cataract; early-onset non-syndromic cataract caused by mutation in LIM2
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Cataract 19 Multiple Types** covering all of the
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

I'll research this disease now. Let me start by loading the search tool and gathering sources.

The fetches are being blocked. Let me check the proxy README for the correct approach.

WebFetch to PMC is blocked and curl needs approval I can't get. Let me try Europe PMC (different host) and gather facts via search.

I have good PMIDs now. Let me gather the dominant variant paper details, ontology IDs, and remaining facts.

Let me gather the mouse model details, remaining ontology IDs, and confirm MONDO/gnomAD.

Let me confirm a couple of remaining ontology IDs and the C51R mouse model.

I now have enough well-sourced material to write the report. A few fetch routes (PMC full text, Europe PMC, MGI, the UCL PDF) were blocked by the proxy and curl required an approval unavailable in this non-interactive run, so some details rest on search-engine snippets and secondary database pages rather than full-text reads; I flag those cases in-line.

---

# Cataract 19, Multiple Types (CTRCT19) — Research Report

**Interpretation note:** This report concerns the LIM2-related cataract designated *Cataract 19, multiple types* (CTRCT19), MONDO:0014111 (cataract 19 multiple types), OMIM 615277, caused by variants in **LIM2** (lens intrinsic membrane protein 2, also called MP19). Several unrelated "cataract N" serial disorders exist; all content below was selected against the LIM2 / 615277 / MONDO:0014111 identifier set. Because of fetch restrictions in this session (PMC, Europe PMC, MGI and a publisher PDF were refused by the network proxy), the deepest-level primary details are drawn from indexed abstracts, MedGen/GTR/Disease Ontology database records, and search snippets; where I could not open the primary full text I say so.

---

## 1. Disease Information

CTRCT19 is an inherited, typically early-onset, **non-syndromic (isolated) lens opacity (cataract)** caused by mutations in the gene **LIM2**, which encodes the lens fiber membrane protein MP19. The clinical hallmark is phenotypic heterogeneity — the "multiple types" in the name — with reported morphologies including pulverulent, cortical pulverulent, nuclear, total, membranous, lamellar, sutural and posterior polar cataract, plus secondary ocular findings such as nystagmus, amblyopia and esotropia ([GTR C3809004](https://ncbi.nlm.nih.gov/gtr/conditions/C3809004); [rarediseases.org MONDO entry](https://rarediseases.org/mondo-disease/cataract-19-multiple-types/)).

**Key identifiers:**
- MONDO:0014111 (cataract 19 multiple types) ([rarediseases.org](https://rarediseases.org/mondo-disease/cataract-19-multiple-types/))
- OMIM: 615277 (phenotype CTRCT19); LIM2 gene MIM 154045 ([MedGen 815334](https://https.ncbi.nlm.nih.gov/medgen/815334); [Atlas of Genetics](https://atlasgeneticsoncology.org/gene/65268/lim2-(lens-intrinsic-membrane-protein-2)))
- MedGen concept: C3809004 ([GTR](https://ncbi.nlm.nih.gov/gtr/conditions/C3809004))
- Disease Ontology: DOID:0110263 ([disease-ontology.org](https://disease-ontology.org/term/DOID:0110263))
- ICD-10/ICD-11, MeSH, Orphanet: no CTRCT19-specific code was retrieved; these resources index congenital/infantile cataract broadly rather than this gene-specific subtype (not retrieved in this session).

**Synonyms:** CTRCT19; cataract 19; cataract type 19; LIM2 early-onset non-syndromic cataract; early-onset non-syndromic cataract caused by mutation in LIM2 ([Disease Ontology DOID:0110263](https://disease-ontology.org/term/DOID:0110263)).

**Information source type:** Disease-level aggregated resources (OMIM/MedGen/MONDO/DO) plus a small number of individual family case reports — **not** EHR-derived cohorts. This is an ultra-rare Mendelian condition known from a handful of families.

---

## 2. Etiology

**Primary cause — genetic.** CTRCT19 is monogenic: pathogenic variants in LIM2 (MP19). MedGen/MONDO define it as "any early-onset non-syndromic cataract in which the cause of the disease is a mutation in the LIM2 gene" ([rarediseases.org](https://rarediseases.org/mondo-disease/cataract-19-multiple-types/)).

**Genetic risk factors (causal variants):** Four human missense variants are reported across the literature (details and PMIDs in §4):
- c.313T>G, p.Phe105Val (recessive; Pras et al.) ([search synthesis citing PMID 11917274 / PMC447612](https://pmc.ncbi.nlm.nih.gov/articles/PMC447612))
- c.587G>A, p.Gly154Glu (recessive; Ponnam et al., PMID 18596884) ([PMC2442473](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC2442473/))
- c.233G>A, p.Gly78Asp (recessive; Irum et al., PMID 27814360) ([PMC5096708](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5096708/))
- c.388C>T, p.Arg130Cys (dominant; Berry et al. 2020/2022) ([UCL Discovery](https://discovery-pp.ucl.ac.uk/id/eprint/10095674); [PMC9612932](https://pmc.ncbi.nlm.nih.gov/articles/PMC9612932))

**Consanguinity / founder context:** The recessive forms have been reported in an inbred Iraqi-Jewish family (Pras, presenile cataract) and a consanguineous Pakistani family (Irum), consistent with autozygosity driving recessive disease ([search synthesis](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5096708/)).

**Environmental / lifestyle / infectious risk factors:** For CTRCT19 specifically, **none are established** — it is a primary genetic lens disorder. (Environmental cataractogens below in §5 are general cataract risk factors, not CTRCT19 causes.)

**Protective factors / gene–environment interactions:** No CTRCT19-specific protective alleles, modifier genes, or GxE interactions were retrieved. Not available for this disease.

---

## 3. Phenotypes

The defining feature is **intrafamilial and interfamilial variability in cataract morphology** — GTR explicitly notes "intrafamilial variability" and multiple cataract types ([GTR C3809004](https://ncbi.nlm.nih.gov/gtr/conditions/C3809004)). Reported cataract morphologies and suggested HPO terms:

| Phenotype | HPO term | Evidence / notes |
|---|---|---|
| Congenital cataract | HP:0000519 (congenital cataract) | Core manifestation of recessive and some dominant families ([LOVD phenotype table](https://databases.lovd.nl/shared/phenotypes/disease/05165)) |
| Pulverulent cataract | HP:0010693 (pulverulent cataract) | Dominant R130C British family — bilateral pulverulent ([Berry 2020, UCL](https://discovery-pp.ucl.ac.uk/id/eprint/10095674)) |
| Nuclear cataract | HP:0100018 (nuclear cataract) | Czech R130C individual; also listed among CTRCT19 types ([Berry 2020](https://discovery-pp.ucl.ac.uk/id/eprint/10095674); [GTR](https://ncbi.nlm.nih.gov/gtr/conditions/C3809004)) |
| Nuclear pulverulent cataract | HP:0010698 (nuclear pulverulent cataract) | Combined nuclear/pulverulent morphology reported |
| Lamellar/sutural cataract | HP:0010694 (lamellar pulverulent cataract) for lamellar pulverulent | Japanese R130C family had sutural/lamellar cataract ([PMC9612932](https://pmc.ncbi.nlm.nih.gov/articles/PMC9612932)) |
| Cortical/presenile cataract | (cortical pulverulent sits under HP:0007648 punctate cataract) | Pras family: AR presenile cortical cataract ([PMC447612](https://pmc.ncbi.nlm.nih.gov/articles/PMC447612)) |

**Secondary ocular phenotypes** reported for the CTRCT19 spectrum: nystagmus, amblyopia, esotropia ([rarediseases.org MONDO](https://rarediseases.org/mondo-disease/cataract-19-multiple-types/)). (HPO CURIEs for these were not individually looked up in this session, so I am not assigning them.)

**Phenotype characteristics:**
- **Age of onset:** Congenital / early-onset in most families; the Iraqi-Jewish AR family had a *presenile* (later, pre-senile cortical) cataract, showing the onset can range from birth to early adulthood ([PMC447612](https://pmc.ncbi.nlm.nih.gov/articles/PMC447612)).
- **Severity:** Variable — from faint/limited opacity to visually significant total cataract requiring surgery.
- **Progression:** Congenital lens opacities are generally stable-to-progressive; cortical/presenile forms progress with age.
- **Laterality:** Bilateral (e.g., "all affected family members in the British family had bilateral pulverulent cataract") ([Berry 2020 synthesis](https://discovery-pp.ucl.ac.uk/id/eprint/10095674)).
- **Frequency among affected:** In these small families, cataract is essentially fully expressed in carriers of the causal genotype (complete or near-complete penetrance in the dominant R130C families, by co-segregation).

**Quality-of-life impact:** Not measured with formal instruments (EQ-5D/SF-36) for CTRCT19 specifically. Clinically, bilateral congenital cataract without timely surgery causes deprivation amblyopia and permanent visual impairment; this is the principal QoL driver (general pediatric-cataract knowledge; no CTRCT19-specific QoL data retrieved).

---

## 4. Genetic / Molecular Information

**Causal gene:** **LIM2** — lens intrinsic membrane protein 2 / MP19.
- HGNC:6610 (LIM2) ([Atlas of Genetics](https://atlasgeneticsoncology.org/gene/65268/lim2-(lens-intrinsic-membrane-protein-2)))
- NCBI Gene 3982; Ensembl ENSG00000105370; UniProt P55344; gene MIM 154045; cytoband **19q13.41** ([Human Protein Atlas](https://www.proteinatlas.org/ENSG00000105370); [Atlas of Genetics](https://atlasgeneticsoncology.org/gene/65268/))
- Aliases: MP19, MP17, MP20, CTRCT19 ([GeneCards](https://genecards.org/card/LIM2))

**Pathogenic variants (all missense reported to date):**

| Variant (cDNA / protein) | Zygosity / inheritance | Population | Phenotype | Source |
|---|---|---|---|---|
| c.313T>G, p.Phe105Val | Homozygous / AR | Inbred Iraqi-Jewish family, 3 siblings | Presenile cortical cataract | Pras et al. ~2002, PMID 11917274 ([PMC447612](https://pmc.ncbi.nlm.nih.gov/articles/PMC447612)) |
| c.233G>A, p.Gly78Asp | Homozygous / AR | Consanguineous Pakistani family | Congenital cataract | Irum et al. 2016, PMID 27814360 ([PMC5096708](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5096708/)) |
| c.587G>A, p.Gly154Glu | Homozygous / AR | One family, 4 affected over 2 generations, consanguineous | Congenital cataract | Ponnam et al. 2008, PMID 18596884 ([PMC2442473](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC2442473/)) |
| c.388C>T, p.Arg130Cys (R130C) | Heterozygous / AD | British (4-generation) + Czech families; Japanese family | Pulverulent+nuclear (Europe); sutural/lamellar (Japan) | Berry et al. 2020 *Ophthalmic Genet* 41(2):131–134; 2022 43(5):622–626 ([UCL](https://discovery-pp.ucl.ac.uk/id/eprint/10095674); [PMC9612932](https://pmc.ncbi.nlm.nih.gov/articles/PMC9612932)) |

Direct quote (search synthesis of Irum et al.): *"only two missense mutations in LIM2 have been associated with autosomal recessive cataracts. Pras and colleagues reported the c.313T>G (p.F105V) mutation … and Ponnam and colleagues reported the c.587G>A (p.G154E) mutation"* ([search result citing PMID 27814360](https://pmc.ncbi.nlm.nih.gov/articles/PMC5096708/)). The Pakistani variant mapped by linkage with *"a two-point logarithm of odds (LOD) score of 3.25"* to 19q, identifying c.233G>A (p.G78D) ([search synthesis](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5096708/)).

**Variant classification (ACMG/ClinVar):** p.Arg130Cys is listed in ClinVar as **pathogenic** for a LIM2-related disorder ([ClinVar variation 625113](https://https.ncbi.nlm.nih.gov/clinvar/variation/625113)). The recessive variants were reported as novel/pathogenic by linkage, segregation, control-chromosome absence and in-silico prediction; I did not retrieve each variant's current ClinVar classification individually.

**Variant type/class:** All four are **missense** substitutions. No frameshift, nonsense, splice-site, or structural/chromosomal LIM2 variants were retrieved for this disease. **Somatic vs germline:** all germline.

**Functional consequences:**
- Recessive variants (F105V, G78D, G154E) are interpreted as **loss of function** of MP19. Ponnam et al.: *"The Gly154Glu mutation involves a non-conservative change that presumably results in loss of function of the MP19 protein"* ([search synthesis, PMC2442473](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC2442473/)).
- The dominant R130C, acting heterozygously with co-segregation, is more consistent with a **dominant-negative / gain-of-function** mechanism (by analogy with the dominant mouse To3 allele, which with knockouts being only mildly affected "points to a dominant or gain-of-function effect rather than simple loss of function … perhaps through a dominant negative mechanism") ([search synthesis](https://insight.jci.org/references/scholar/4129/B66)).

**Allele frequency:** Specific gnomAD/ExAC/1000 Genomes frequencies for each variant were not retrievable in this session. The recessive variants were reported as absent from control chromosomes (e.g., "absent from 192 control chromosomes" for the Pakistani variant) ([PMC5096708](https://pmc.ncbi.nlm.nih.gov/articles/PMC5096708/)); treat exact population frequencies as **not verified here**.

**Modifier genes / epigenetics / chromosomal abnormalities:** None reported for CTRCT19. Not applicable / not available.

---

## 5. Environmental Information

CTRCT19 is a primary genetic disorder; **no environmental, lifestyle, or infectious cause is established** for the LIM2-specific phenotype. General (non-CTRCT19) acquired-cataract risk factors — UV/radiation, corticosteroids, smoking, diabetes, trauma, congenital infections (e.g., rubella) — are context for cataract broadly, not for this Mendelian entry ([congenital cataract aetiology review, PMID 12084750](https://pubmed.ncbi.nlm.nih.gov/12084750/)). Not applicable for this gene-specific disease.

---

## 6. Mechanism / Pathophysiology

**Ordered causal chain (initiating lesion → clinical manifestation):**

1. A germline missense variant in **LIM2** (e.g., biallelic p.Gly78Asp/p.Phe105Val/p.Gly154Glu, or heterozygous p.Arg130Cys) alters the MP19 lens fiber membrane protein. *(demonstrated: variant identification + segregation)*
2. This **leads to** altered/lost MP19 function at the lens fiber-cell plasma membrane — MP19 normally localizes to the thick junctions between lens fiber cells and acts as a calmodulin receptor (GO:0005516 (calmodulin binding)) ([GeneCards/UniProt P55344](https://genecards.org/card/LIM2)). *(mechanism partly inferred; MP19's precise function "is still not fully settled")*
3. Impaired MP19 **results in** defective lens fiber cell–cell junctional organization and membrane architecture. *(inferred from localization + knockout data)*
4. This **leads to** disorganization of lens fibers and disruption of the highly ordered, transparent fiber-cell packing — in severe mouse models, "disorganization of lens fibers, and rupture of the lens capsule," and microphthalmia/microphakia ([Lim2 To3 / C51R mouse data](https://insight.jci.org/references/scholar/4129/B66); [Puk 2011, PMID 21617753](https://www.pubmed.gov/21617753/)).
5. Loss of lens transparency / altered refractive properties **results in** lens opacity (cataract) of variable morphology — pulverulent, nuclear, cortical, lamellar/sutural. *(demonstrated: mouse "altered refractive properties of the lens" and human cataract)*
6. Opacity **leads to** the clinical phenotype: reduced vision and, when congenital/bilateral and untreated, deprivation amblyopia, with secondary nystagmus/esotropia. *(clinical)*

**Branch point:** recessive LOF variants (steps 2–3 via haploinsufficiency-type loss when biallelic) vs the dominant R130C allele (likely dominant-negative poisoning of MP19 complexes even with one wild-type allele).

**Molecular / cellular detail:**
- **Protein dysfunction:** MP19 is a small (~173 aa) integral membrane protein of the **PMP-22/EMP/MP20 family**, located at lens fiber junctions; it binds calmodulin and galectin ([Abcam target page](https://www.abcam.com/en-us/targets/lim2/6088); [GeneCards](https://genecards.org/card/LIM2)). Topology is reported as 3–4 transmembrane helices (sources disagree; GeneCards lists three helices at ~67–87, 99–119, 141–161) ([GeneCards](https://genecards.org/card/LIM2)).
- **Cellular process:** lens fiber cell junctional communication / membrane organization; NCBI gene summary notes MP19 "may contribute to cell junctional organization" ([search synthesis](https://genecards.org/card/LIM2)).
- **Pathways / metabolic / immune involvement:** No defined signaling cascade (Wnt/MAPK/etc.), metabolic defect, or immune mechanism is implicated — this is a structural/membrane lens protein defect, not a metabolic or inflammatory cataract. Not applicable.
- **Omics / single-cell / functional-genomics data:** None specific to CTRCT19 were retrieved.

**Suggested ontology terms:** GO:0005516 (calmodulin binding); CL:0011004 (lens fiber cell); UBERON:0000965 (lens of camera-type eye). A GO cellular-component term for plasma membrane and a GO biological-process term for lens development were not individually verified in this session, so I am not assigning CURIEs for them.

---

## 7. Anatomical Structures Affected

- **Organ:** The eye lens — UBERON:0000965 (lens of camera-type eye) ([ontology entry](https://watson.zfin.org/action/ontology/term/UBERON:0000965)). Secondary effects on visual system (amblyopia, nystagmus, strabismus); in severe mouse models the whole globe (microphthalmia).
- **Tissue/cell:** Lens fiber cells — CL:0011004 (lens fiber cell) ([annotation record](https://pubannotation.org/docs/sourcedb/PMC/sourceid/149350/spans/28804-28820/annotations)). MP19 is "the second most abundant integral membrane protein present in the ocular lens fiber cells of vertebrates" ([search synthesis](https://wikipedia.com/wiki/LIM2)).
- **Subcellular:** Lens fiber-cell **plasma membrane / cell–cell junctions** (MP19 is an integral membrane / junctional protein) ([GeneCards](https://genecards.org/card/LIM2)). (GO cellular-component CURIE not verified here.)
- **Laterality:** **Bilateral** in reported families ([Berry 2020 synthesis](https://discovery-pp.ucl.ac.uk/id/eprint/10095674)).

---

## 8. Temporal Development

- **Onset:** Mostly **congenital / early-onset** (the disorder is defined as "early-onset non-syndromic cataract"); one AR family had a later, **presenile** cortical cataract, so onset spans birth to early adulthood ([rarediseases.org](https://rarediseases.org/mondo-disease/cataract-19-multiple-types/); [PMC447612](https://pmc.ncbi.nlm.nih.gov/articles/PMC447612)).
- **Onset pattern:** Insidious/chronic (developmental), not acute.
- **Progression:** Lens opacities are stable-to-slowly-progressive; cortical/presenile forms progress with age. No staging system (this is not a staged/cancerous disease).
- **Duration:** Lifelong structurally; definitively treated by surgical lens removal.
- **Critical period:** For congenital bilateral cataract, early surgery (generally within the first weeks–months of life) is the critical window to prevent irreversible deprivation amblyopia (general pediatric-cataract principle; no CTRCT19-specific trial data retrieved).

---

## 9. Inheritance and Population

**Epidemiology:** No CTRCT19-specific prevalence/incidence exists; it is ultra-rare, known from individual families. For context, congenital cataract overall has a **pooled prevalence of 4.24 per 10,000** (range 2.2–13.6/10,000) from a 2016 meta-analysis of ~8.3 million children ([PMID 27334676 / PMC4917826](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4917826/)); hereditary cases are estimated at ~8–25% of congenital cataract ([congenital cataract review](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4917826/)). LIM2 is a rare contributor within this group.

**Inheritance pattern:** **Both autosomal recessive and autosomal dominant** are documented — OMIM notes the condition can be AD or AR; GenCC curations list both, with the recessive assertion rated highest (e.g., G2P "DEFINITIVE, autosomal recessive"); Disease Ontology classifies it as autosomal recessive ([rarediseases.org / GenCC synthesis](https://rarediseases.org/mondo-disease/cataract-19-multiple-types/); [disease-ontology.org](https://disease-ontology.org/term/DOID:0110263)). Historically the first LIM2 variants were recessive; p.Arg130Cys is the first dominant one.

- **Penetrance:** Appears high/complete by co-segregation in the dominant R130C families; formal penetrance estimates not available.
- **Expressivity:** **Variable** — the same R130C allele produced pulverulent/nuclear cataract in European families but sutural/lamellar cataract in a Japanese family ([Berry 2020/2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9612932)).
- **Consanguinity:** Prominent in recessive families (inbred Iraqi-Jewish; consanguineous Pakistani) ([PMC447612](https://pmc.ncbi.nlm.nih.gov/articles/PMC447612); [PMC5096708](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5096708/)).
- **Anticipation, germline mosaicism, founder effects, carrier frequency:** Not reported / not available for CTRCT19.

**Population demographics:** Reported families are geographically diverse (Iraqi-Jewish, Pakistani, Indian [Ponnam], British, Czech, Japanese), indicating no single ancestral restriction; R130C is recurrent across European and Japanese populations ([PMC9612932](https://pmc.ncbi.nlm.nih.gov/articles/PMC9612932)). No sex bias expected (autosomal); age distribution reflects congenital onset. Specific variant geography: p.Arg130Cys appears recurrent/independent in Europe and Japan.

---

## 10. Diagnostics

- **Clinical exam:** Diagnosis is primarily by **slit-lamp biomicroscopy** documenting cataract morphology (pulverulent/nuclear/cortical/lamellar/sutural), plus red-reflex screening in neonates and visual-function assessment; axial length/biometry relevant where microphthalmos is suspected (general cataract practice; CTRCT19 families characterized by ophthalmic exam and WES).
- **Genetic testing:** The disorder is confirmed molecularly. Dominant and recessive families were solved with **whole-exome sequencing** plus **Sanger validation and segregation** (e.g., R130C: "whole exome sequencing, with Sanger sequencing used to validate the variant") ([Berry 2020 synthesis](https://discovery-pp.ucl.ac.uk/id/eprint/10095674)); recessive families used **linkage mapping to 19q13** then candidate/Sanger sequencing (LOD 3.25 in the Pakistani family) ([PMC5096708](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5096708/)). Appropriate modern approaches: **multigene congenital-cataract NGS panels** (LIM2 is included on such panels) or WES/WGS; single-gene LIM2 testing is reasonable only with a strong phenotype or known familial variant.
- CMA/karyotype/FISH/mtDNA/repeat-expansion testing: **not applicable** (no structural, mitochondrial, or repeat mechanism).
- **Biomarkers / imaging / omics diagnostics:** No blood/urine biomarker or omics test; diagnosis is clinical + genetic.
- **Differential diagnosis:** Other genetic non-syndromic cataracts (crystallins *CRYAA/CRYBB2/CRYGD*, connexins *GJA3/GJA8*, *MIP/AQP0*, *BFSP1/2*, *HSF4*, *PITX3*), and syndromic/metabolic cataracts (galactosemia, Lowe syndrome, chromosomal disorders) must be excluded; gene-specific testing distinguishes them ([congenital cataract genetics review](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4917826/)).
- **Screening:** Universal newborn red-reflex screening detects congenital cataract; **cascade testing** of the familial LIM2 variant identifies at-risk relatives.

---

## 11. Outcome / Prognosis

- **Survival/mortality:** CTRCT19 is **not life-threatening**; normal life expectancy. Not applicable for mortality statistics.
- **Visual prognosis:** Good with timely surgery; the principal morbidity is **visual impairment / deprivation amblyopia** if bilateral congenital cataract is not operated early. Secondary nystagmus, amblyopia, and esotropia are reported in the spectrum ([rarediseases.org](https://rarediseases.org/mondo-disease/cataract-19-multiple-types/)).
- **Complications:** Pediatric cataract surgery carries risks of secondary (after-)cataract/posterior capsule opacification, glaucoma, and refractive management challenges (general pediatric-cataract knowledge; no CTRCT19-specific outcome series retrieved).
- **Prognostic factors:** Laterality, age at surgery, density/visual-axis involvement, and amblyopia management drive outcome more than genotype. No molecular prognostic biomarker exists for CTRCT19.
- **Quality-of-life instruments:** Not applied to CTRCT19 specifically.

---

## 12. Treatment

**There is no gene-specific or pharmacologic therapy for CTRCT19.** Management is **surgical and rehabilitative**, identical to other inherited cataracts:

- **Surgery:** Lens extraction (± intraocular lens implantation). The MeSH concept is "Cataract Extraction" (D002387), defined as "the removal of a clouded crystalline lens from the eye" ([MeSH D002387](https://meshb.nlm.nih.gov/record/ui?ui=D002387)). In infants/toddlers, lensectomy with age-dependent IOL or aphakic correction is used; pediatric series exist for unilateral surgery and piggyback IOLs ([J AAPOS pediatric cataract studies, search synthesis](https://meshb.nlm.nih.gov/record/ui?ui=D002387)). *(I could not verify an NCIT CURIE for cataract extraction in this session, so I am not assigning one.)*
- **Visual rehabilitation:** Postoperative refractive correction (spectacles/contact lenses for aphakia) and **amblyopia therapy** (patching) — critical in congenital bilateral disease.
- **Pharmacotherapy / pharmacogenomics / gene, cell, RNA, targeted, immuno-therapies:** None approved or in trials for CTRCT19 — **not applicable / not available**.
- **Experimental:** No CTRCT19-specific clinical trials (NCT) were retrieved.

---

## 13. Prevention

- **Primary prevention:** Not possible for a monogenic lens defect; **genetic counseling and reproductive options** (prenatal diagnosis, preimplantation genetic testing) are the preventive tools where a familial LIM2 variant is known. For consanguineous recessive families, counseling on recurrence risk is central.
- **Secondary prevention:** **Newborn red-reflex screening** and early detection to enable timely surgery and prevent amblyopia; **cascade genetic testing** of relatives.
- **Tertiary prevention:** Amblyopia management and surgical-complication surveillance (glaucoma, posterior capsule opacification).
- **Immunization / public health / environmental interventions:** Not applicable (non-infectious, non-environmental genetic disease).

---

## 14. Other Species / Natural Disease

- **Orthologous gene:** Mouse **Lim2** — MGI:104698, NCBI Gene 233187, UniProt P56563 ([search synthesis](https://genecards.org/card/LIM2); [Ensembl ENSMUSG00000118560](https://www.ensembl.org/id/ENSMUSG00000118560)). Species: *Mus musculus* (NCBITaxon not individually verified here). MP19/MP20 is conserved across vertebrate lenses, where it is a highly abundant fiber-cell membrane protein ([search synthesis](https://wikipedia.com/wiki/LIM2)).
- **Naturally occurring / spontaneous models:** The mouse **To3 (Total opacity 3)** mutation is a spontaneous/classic dominant cataract allele of Lim2 ([search synthesis](https://insight.jci.org/references/scholar/4129/B66)).
- **Comparative pathology:** Both human and mouse LIM2/Lim2 defects cause lens opacity, supporting conserved MP19 function in lens transparency; the dominant mouse alleles additionally produce microphthalmia/microphakia and fiber disorganization, more severe than the human phenotype ([Puk 2011, PMID 21617753](https://www.pubmed.gov/21617753/)).
- **Zoonotic / cross-species transmission:** Not applicable (genetic disease).

---

## 15. Model Organisms

LIM2 disease biology is primarily modeled in **mouse** (*Mus musculus*):

1. **Lim2 knockout (null) — Shiels et al., 2007 (IOVS, "Refractive defects and cataracts in mice lacking lens intrinsic membrane protein-2").** A gene-trap "disrupted intron 3 of Lim2, effectively resulting in a null allele." Homozygotes "consistently developed faint, central pulverulent cataracts, while heterozygotes were indistinguishable from wild type," with altered lens refractive properties ([search synthesis](https://insight.jci.org/references/scholar/4129/B66)). *(PMID not verified in this session.)* — Shows recessive LOF yields a mild phenotype, consistent with human recessive LIM2 disease.

2. **To3 (Total opacity 3) — dominant allele, reported as Gly15Val.** "While both heterozygous and homozygous mutants had dense cataracts, homozygotes also had microphthalmia, disorganization of lens fibers, and rupture of the lens capsule." The contrast with the mild knockout "points to a dominant or gain-of-function effect … perhaps through a dominant negative mechanism" ([search synthesis](https://insight.jci.org/references/scholar/4129/B66)). (One source writes the substitution direction as V15G; direction is inconsistent across sources.)

3. **Lim2^C51R (allele Aca47) — Puk et al., 2011, *Mol Vis* 17:1164–1171, PMID 21617753.** An ENU-induced **semidominant** T→C missense swapping cysteine for arginine at position 51; mutant lenses and axial eye length were smaller ("microphakia"), homozygotes develop congenital lens opacities, proposed as a model for inherited human cataract; strain C57BL/6J-Lim2^Aca47/Ieg archived at EMMA ([PMC3102026 / PMID 21617753](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3102026/); [MGI allele MGI:5304394](https://www.informatics.jax.org/allele/MGI:5304394)).

**Model type:** mammalian in-vivo (mouse); genetic models include null/gene-trap, spontaneous dominant point mutant, and ENU semidominant missense. The Alliance of Genome Resources lists ~4 mouse models for the CTRCT19 disease term ([MONDO/Alliance synthesis](https://rarediseases.org/mondo-disease/cataract-19-multiple-types/)).

**Phenotype recapitulation:** Strong — mice reproduce the core human feature (lens opacity) and model both the recessive-LOF (mild, knockout) and dominant (severe, To3/C51R) mechanistic poles. **Limitations:** mouse dominant alleles show microphthalmia/microphakia and lens-capsule rupture more severe than typical human CTRCT19; the exact MP19 molecular function remains incompletely defined in any species ("functional studies of the LIM2 gene … should receive more attention") ([search synthesis](https://genecards.org/card/LIM2)). No zebrafish/Drosophila/cell-line/organoid CTRCT19 model was retrieved.

---

## Summary of verified ontology term suggestions
- MONDO:0014111 (cataract 19 multiple types)
- HGNC:6610 (LIM2)
- HP:0000519 (congenital cataract); HP:0010693 (pulverulent cataract); HP:0010698 (nuclear pulverulent cataract); HP:0010694 (lamellar pulverulent cataract); HP:0007648 (punctate cataract); HP:0100018 (nuclear cataract)
- UBERON:0000965 (lens of camera-type eye)
- CL:0011004 (lens fiber cell)
- GO:0005516 (calmodulin binding)

*(NCIT, CHEBI, and NCBITaxon CURIEs were not confirmed by lookup in this session and are therefore omitted rather than guessed.)*

---

### Evidence/source-quality notes
- **Human clinical (primary):** Pras et al. (PMID 11917274, p.Phe105Val), Ponnam et al. (PMID 18596884, p.Gly154Glu), Irum et al. (PMID 27814360, p.Gly78Asp), Berry et al. 2020/2022 (p.Arg130Cys; *Ophthalmic Genetics*). Full texts of these were **not openable** in this session (PMC/Europe PMC/publisher proxy refusals; curl required unavailable approval), so variant/phenotype specifics rest on indexed abstracts, database records, and search snippets — recommend verifying exact nomenclature and family details against the primary PDFs.
- **Model organism:** Shiels 2007 (IOVS, PMID not verified), Puk 2011 (PMID 21617753), To3 mouse literature.
- **Aggregated database:** OMIM 615277, MedGen C3809004, MONDO:0014111, DOID:0110263, GTR, GeneCards, Human Protein Atlas, ClinVar 625113.
- The **inheritance** of CTRCT19 is genuinely mixed in the literature (AR for the first three variants; AD for R130C); report both, as the source databases do.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 12 |
| Resolved | 12 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 12 |
| On topic | 10 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 14 |
| Resolved | 10 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 10 |
| Terms named correctly | 9 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 1 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0000519` (2 mentions) - the report calls it "congenital cataract"; HP calls it **Developmental cataract**, and lists "Cataract, congenital" among its other names

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `DOID:0110263` (7 mentions)
- `MGI:104698` (1 mention)
- `MGI:5304394` (3 mentions)

10 of 14 terms resolved to a current term; the rest could not be looked up either way.