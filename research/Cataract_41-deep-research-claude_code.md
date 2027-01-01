---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-29T21:34:37.790585'
end_time: '2026-12-29T21:38:57.635007'
duration_seconds: 259.84
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Cataract 41
  mondo_id: MONDO:0007287
  category: Mendelian
  causal_genes: WFS1
  omim_id: OMIM:116400
  synonyms: CTRCT41; WFS1 early-onset non-syndromic cataract; cataract type 41; early-onset
    non-syndromic cataract caused by mutation in WFS1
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
  web_search_requests: 16
  num_turns: 24
  total_cost_usd: 1.2362065499999997
  session_id: 39e9f001-177a-4823-9105-05c421710d82
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 92
  retrieval_calls: 90
  assistant_text_blocks: 11
citation_count: 27
reference_validation:
  total_references: 34
  verified: 34
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 3
  quotes_valid: 3
  relevance_assessed: 34
  on_topic: 25
  validator_version: 0.8.0
term_validation:
  total_terms: 50
  verified: 43
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 35
  labels_matching: 35
  not_configured: 6
  not_configured_terms:
  - DOID:0110241
  - GARD:0018234
  - MEDGEN:811742
  - OMIM:116400
  - UMLS:C3805412
  - MGI:1328355
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Cataract 41
- **MONDO ID:** MONDO:0007287 (if available)
- **Causal gene(s):** WFS1
- **OMIM:** OMIM:116400
- **Synonyms:** CTRCT41; WFS1 early-onset non-syndromic cataract; cataract type 41; early-onset non-syndromic cataract caused by mutation in WFS1
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Cataract 41** covering all of the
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

Status: I have the core paper (Berry 2013) and the OMIM entry. Next I'm pulling related WFS1-cataract literature, model data, and ontology IDs.

I'll run the OLS4 searches in batches, starting with the MONDO terms.

I've started two background lookups: one for ontology IDs, one for GeneReviews and other WFS1 cataract case reports. Meanwhile I'm searching for epidemiology, treatment, and mouse model sources.

Batch 1 is back (MONDO, WFS1, and the first HP terms). Next, the remaining HP terms and the GO terms.

GO is done. Next are the CL, UBERON, NCIT, NCBITaxon and CHEBI lookups, plus a non-exact check for "Congenital nuclear cataract".

Most terms are resolved. Still open: the MONDO:0007287 xrefs, a few NCIT and CHEBI misses, and the mouse and zebrafish gene IDs. Fetching the MONDO term record and the fallback searches now.

Almost everything is resolved. One last check for the CHEBI calcium(2+) entry, which the exact search did not return.

Still waiting on the two background lookups (ontology IDs and GeneReviews/case reports). Further steps depend on them.

All requested lookups were run against OLS4, HGNC and mygene.info. Every term below was found as listed, except the items marked not found.

**MONDO**
- cataract 41: MONDO:0007287. The definition is "Any early-onset non-syndromic cataract in which the cause of the disease is a mutation in the WFS1 gene." Cross-references from the OLS4 term record: DOID:0110241, GARD:0018234, MEDGEN:811742, OMIM:116400, UMLS:C3805412. There is no Orphanet or MeSH xref on this term.
- Wolfram syndrome: MONDO:0018105
- early-onset non-syndromic cataract: MONDO:0011060 (the exact-label match; it has no exact synonyms, and the description is generic)
- WFS1-related disorder: MONDO:0700293
- Wolfram-like syndrome: MONDO:0013673 (the label as returned is "Wolfram-like syndrome")

**HP**
- Nuclear cataract: HP:0100018
- Congenital cataract: no term with this label. The exact-synonym match is HP:0000519, labelled "Developmental cataract" (exact synonym "Congenital cataract").
- Congenital nuclear cataract: not found (exact). The non-exact top hit is HP:0010698 "Nuclear pulverulent cataract", which is only a loose match.
- Cataract: HP:0000518
- Visual impairment: HP:0000505
- Nystagmus: HP:0000639
- Amblyopia: HP:0000646
- Autosomal dominant inheritance: HP:0000006
- Strabismus: HP:0000486
- Diabetes mellitus: HP:0000819
- Sensorineural hearing impairment: HP:0000407
- Optic atrophy: HP:0000648

**GO**
- endoplasmic reticulum membrane: GO:0005789
- endoplasmic reticulum unfolded protein response: GO:0030968
- lens development in camera-type eye: GO:0002088
- lens fiber cell differentiation: GO:0070306
- intracellular calcium ion homeostasis: GO:0006874
- negative regulation of endoplasmic reticulum stress-induced intrinsic apoptotic signaling pathway: GO:1902236 (the label as returned is "negative regulation of endoplasmic reticulum stress-induced intrinsic apoptotic signaling pathway")
- endoplasmic reticulum calcium ion homeostasis: GO:0032469
- protein maturation by protein folding: not found (exact); optional, so omitted
- ERAD pathway: GO:0036503

**CL**
- lens fiber cell: CL:0011004
- lens epithelial cell: CL:0002224

**UBERON**
- lens of camera-type eye: UBERON:0000965
- nucleus of lens: the exact-synonym match is UBERON:0000390, labelled "lens nucleus"
- eye: UBERON:0000970 (also UBERON:0000019 "camera-type eye" as a related match)
- lens fiber: UBERON:0002444
- embryonic nucleus of lens / fetal nucleus of lens: not found

**NCIT**
- Cataract Extraction: not found (exact or non-exact)
- Intraocular Lens Implantation: not found. "Intraocular Lens" returns NCIT:C49999, labelled "Intraocular Lens Implant Device", which has "Intraocular Lens" as an exact synonym.
- Genetic Counseling: NCIT:C15240
- Phacoemulsification: not found (exact or non-exact)
- Whole Exome Sequencing: NCIT:C101295

**NCBITaxon**
- Homo sapiens: NCBITaxon:9606
- Mus musculus: NCBITaxon:10090
- Danio rerio: NCBITaxon:7955
- Rattus norvegicus: NCBITaxon:10116
- Drosophila melanogaster: NCBITaxon:7227

**CHEBI**
- calcium(2+): no exact-label hit. The non-exact top hit is CHEBI:29108, labelled "calcium(2+)". The exact search for "calcium" returned CHEBI:22984 "calcium atom" and CHEBI:29320 "calcium(0)", neither of which is the ion.

**HGNC: WFS1** (from rest.genenames.org; the server returned XML despite the JSON Accept header)
- HGNC ID: HGNC:12762
- Symbol and name: WFS1, "wolframin ER transmembrane glycoprotein"
- Entrez Gene ID: 7466
- Ensembl gene ID: ENSG00000109501
- UniProt ID: O76024
- Location: 4p16.1
- Also returned: OMIM 606201, Orphanet 120514, MGI:1328355

**Other species genes** (from mygene.info; not verified against the NCBI Gene page)
- Mouse Wfs1: Entrez Gene ID 22393 (Ensembl ENSMUSG00000039474)
- Zebrafish wfs1a: Entrez Gene ID 566876
- Zebrafish wfs1b: Entrez Gene ID 556580

URLs read:
- https://www.ebi.ac.uk/ols4/api/search (about 50 queries, exact and non-exact, across mondo, hp, go, cl, uberon, ncit, ncbitaxon, chebi)
- https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FMONDO_0007287
- https://rest.genenames.org/fetch/symbol/WFS1
- https://mygene.info/v3/query (mouse Wfs1; zebrafish wfs1a and wfs1b)

## Summary

Two of the three primary pages gave usable content. GeneReviews (item 1) was blocked by a reCAPTCHA interstitial, so its items are not covered. The De Franco 2017 paper (item 2) and the PanelApp entry (item 3) were read. The PubMed search gave all 19 results across two pages. The PMC page was cut off partway, and the part after the cut is a model-written summary, which I flag where it matters.

## 1. GeneReviews "WFS1 Spectrum Disorder" (NBK4144): not retrieved

- https://www.ncbi.nlm.nih.gov/books/NBK4144/ returned HTTP 200 with a "Checking your browser - reCAPTCHA" page and no book content. I did not retry or try alternate URLs.
- Nothing from the book's classification, cataract, prevalence, testing, management, surveillance, counseling, or de novo sections is confirmed.
- Only the PubMed record for the review (PMID 20301750, Barrett T et al., updated 2022 Dec 1) was seen. Its abstract snippet says "WFS1 spectrum disorder (WFS1-SD) comprises classic WFS1 spectrum disorder and nonclassic WFS1 spectrum disorder."
- To get the book content, someone would need to fetch it through another route.

## 2. De Franco 2017, Diabetes (PMC5482085)

- **PMID:** 28468959 (DOI 10.2337/db16-1296; Diabetes 2017 Jul;66(7):2044-2053).
- **Variants:** three heterozygous missense variants, per Table 1 and the Results:
  - p.Glu809Lys (c.2425G>A), in patients 1, 2 and 3
  - p.Glu830Ala (c.2489A>C), in patient 4
  - p.His313Tyr (c.937C>T), in patient 5
  - The model-written summary said only two of the three were named. The verbatim table names all three.
- **Cohort:** exome sequencing in one proband (patient 1), then a targeted screen of 311 patients with diabetes diagnosed before 12 months. Five patients in total. The abstract says "4/5 confirmed de novo." The Results say de novo in patients 1, 2, 4 and 5, and paternal inheritance was excluded in patient 3 with no maternal sample.
- **Cataract (Table 1 and Results):**
  - Patient 1: "Yes, congenital"
  - Patient 2: "Yes, congenital"
  - Patient 3: "Yes (age 2.5 years)"
  - Patient 4: "Yes, congenital"
  - Patient 5: "No"
  - The abstract reads "congenital cataracts (4/5)," while the table gives one cataract diagnosed at age 2.5 years, so "congenital" is 3 of 4 affected by the table.
  - Glaucoma was present in patients 2 and 4 ("Yes, congenital"). Optic atrophy was present in patients 2 and 3.
- **Other features:** sensorineural deafness in all five, diabetes diagnosed before 12 months in all five. The paper states they are "distinct from those described in patients with classic Wolfram syndrome."
- **Mechanism, in vitro:**
  - COS7 immunostaining: dominant and recessive mutants both showed "a punctate staining pattern in the ER," with the authors suggesting a tendency to misfold and aggregate.
  - HeLa detergent-insoluble assays: "formation of insoluble and high–molecular weight complexes was much more prominent" for disease variants.
  - Summary sentence in the abstract: the variants "tend to aggregate and induce robust endoplasmic reticulum stress."
  - ER stress readout: a luciferase reporter with an ERSE element from the rat GRP78 promoter (not BiP protein, ATF6 or XBP1 reporters). Values for p.Glu809Lys vs recessive p.Pro724Leu were 4.40 vs 3.41 untreated and 21.32 vs 13.44 with thapsigargin.
  - The page does not report BiP/GRP78 protein levels, ATF6 or XBP1 reporters, or UPR markers beyond the ERSE reporter.
- **Cited isolated cataract:** the introduction cites "isolated congenital nuclear cataracts" from one earlier report (reference 13, which the text does not name). Berry 2013 (PMID 23531866, below) is the likely match, but that is my inference.
- **De novo:** only the 4/5 figure in this 5-patient cohort is available. No population de novo rate is given in what I read.
- **Source status:** the text after about 40,000 characters was a model-written summary, and I have relied on verbatim text for the claims above.

## 3. Genomics England PanelApp, panel 230, WFS1

- **Panel:** "Bilateral congenital or childhood onset cataracts." Gene rating: **Green** ("Green List (high evidence)").
- **Mode of inheritance:** "BOTH monoallelic and biallelic, autosomal or pseudoautosomal." Penetrance: "None."
- **Phenotype:** "?Cataract 41, 116400" (OMIM 606201).
- **Reviewer:** Ivone Leong, Genomics England curator, 28 Aug 2019, panel version 1.32. Submitted originally by Graeme Black. The review is the only one listed.
- **Reviewer comment:** "There are >3 unrelated cases of patients with WFS who also have congenital cataracts." Also "There is enough evidence for this gene to be green."
- **PMIDs cited:** 28468959, 21067485, 23531866, 21623599, 27217304, 23373429, 27468121, 28271591, 16151413. The page does not say what the last three (21623599, 27468121, 16151413) report.
- **Caveat:** this snapshot dates from 2019, so it may not reflect later evidence.

## PubMed search "WFS1 congenital cataract" (all 19 results, pages 1 and 2)

These are my own reading of the titles and snippets. "WFS1 finding" means what the snippet states.

Clearly relevant to WFS1 and cataract:
1. **Berry V et al., Eur J Hum Genet 2013**, PMID 23531866. "Wolfram gene (WFS1) mutation causes autosomal dominant congenital nuclear cataract in humans." Four-generation Irish family, linkage analysis, AD congenital nuclear cataract with a WFS1 mutation.
2. **Krutish A et al., Cold Spring Harb Mol Case Stud 2023**, PMID 36781206. "A novel WFS1 variant associated with isolated congenital cataracts." One male patient with congenital cataracts and subjective muscle weakness. The snippet does not give the variant.
3. **Berry V et al., BMJ Open Ophthalmol 2023**, PMID 37493686. "Multimorbidity due to novel pathogenic variants in the WFS1/RP1/NOD2 genes: autosomal dominant congenital lamellar cataract..." Five-generation British family with congenital cataract, retinitis pigmentosa and Crohn's. Exome sequencing. The specific WFS1 variant is not in the snippet.
4. **Przysiezny B et al., Ophthalmic Genet 2026**, PMID 41987496. "Hereditary cataract associated with a novel variant in WFS1." Heterozygous c.988_993del (p.Phe330_Phe331del). Proband with bilateral lamellar cataracts, sister with cerulean cataracts. Absent from ClinVar and gnomAD.
5. **Abu-El-Haija A et al., Am J Med Genet A 2021**, PMID 33179441. "Autosomal-dominant WFS1-related disorder-Report of a novel WFS1 variant..." Describes heterozygous dominant WFS1 disease including congenital cataracts. Family report.
6. **Scully KJ & Wolfsdorf JI, Horm Res Paediatr 2020**, PMID 33075784. Autosomal dominant WFS1 case with bilateral cataracts and congenital strabismus. Maternally inherited heterozygous variant (snippet truncated).
7. **Mets RB et al., Ophthalmic Genet 2010**, PMID 21067485. Two siblings with congenital or early childhood cataracts, diabetes insipidus, diabetes and deafness, consistent with Wolfram syndrome. "He is heterozygous for A684V in WFS1." The snippet does not say which sibling.
8. **Morikawa S et al., Pediatr Diabetes 2017**, PMID 28271591. An 11-month-old with insulin-dependent diabetes, congenital cataract and deafness. Title: "A novel heterozygous mutation of the WFS1 gene leading to constitutive endoplasmic reticulum stress is the cause of Wolfram syndrome."
9. **Chacón-Camacho O et al., Ophthalmic Genet 2013**, PMID 23373429. Family with a novel WFS1 deletion. Affected siblings had congenital cataract, glaucoma and optic atrophy.
10. **Prochazkova D et al., J Clin Res Pediatr Endocrinol 2016**, PMID 27217304. p.(Glu809Lys) in a boy with diabetes, Peters anomaly type 3 and psychomotor retardation. The snippet does not mention cataract.

Relevant to congenital cataract, with WFS1 not confirmed in the snippet:
- **Sheng D et al., Cureus 2023**, PMID 36843716. "Novel Mutations of PAX6 and WFS1 Associated With Congenital Cataract in a Chinese Family." The title names WFS1, so this is likely a WFS1 finding.
- **Rechsteiner D et al., JAMA Ophthalmol 2021**, PMID 34014271. Swiss cohort, 37 patients from 25 families with bilateral congenital cataract. WFS1 is not mentioned in the snippet.
- **Wang Z et al., Exp Ther Med 2019**, PMID 31555371. Novel mutations in Chinese families with autosomal dominant congenital cataract. The snippet lists other genes (EPHA2, PAX6, MYH9, CRYBA4) and then "WF..." (truncated), so WFS1 is unconfirmed.
- **Li B et al., J Ophthalmol 2020**, PMID 32148946. Chinese family with congenital cataract and iris coloboma. The snippet does not name the genes.
- **Türkyılmaz A et al., Int Ophthalmol 2023**, PMID 37592116. WES in Turkish families with non-syndromic congenital cataract. WFS1 is not mentioned in the snippet.

Not specific to cataract:
- **Grzybowska-Adamowicz J et al., Genes (Basel) 2024**, PMID 39766859. Wide range of WFS1-spectrum disorders. Cataract not in the snippet.
- **Astuti D et al., Hum Mutat 2017**, PMID 28432734. Locus-specific database for WFS1, CISD2, ALMS1 and SLC19A2. Not cataract-specific.
- **Barrett T et al., GeneReviews**, PMID 20301750. Discussed in item 1.
- **De Franco E et al.**, PMID 28468959. Item 2.

The search is incomplete. I did not check the full text of any paper listed above, so the WFS1 findings in the "unconfirmed" group are not verified.

# Cataract 41 (CTRCT41; MONDO:0007287): research report

**How I read the request:** This report covers MONDO:0007287 (cataract 41) / OMIM:116400. Its causal gene is ***WFS1*** (wolframin ER transmembrane glycoprotein; HGNC:12762, 4p16.1). Cataract 41 is an autosomal dominant congenital nuclear cataract. OMIM bases the entry on a single Irish family with the heterozygous *WFS1* missense variant c.1385A>G (p.Glu462Gly). A handful of later reports describe heterozygous *WFS1* variants in people with cataract only. I bring in the wider dominant *WFS1* spectrum (cataract with diabetes and deafness) and recessive Wolfram syndrome only for context, and I label it as such each time.

**Limits on the sources:**
- GeneReviews (NBK4144) and ClinVar both returned reCAPTCHA pages, so I could not read them.
- My OMIM text comes from a mirror of OMIM pages, not omim.org.
- Unless I say otherwise, statements are based on abstracts or on PMC full text read in this session.

---

## 1. Disease information

**Overview.** OMIM:116400 describes the entry as "congenital nuclear cataract-41 (CTRCT41) … caused by heterozygous mutation in the WFS1 gene (606201) on chromosome 4p16. One such family has been reported." OMIM marks the phenotype–gene link as provisional ("?"). Its definitions:
- "Nuclear cataract refers to opacification within the embryonal and/or fetal nuclei of the lens."
- Childhood cataract is "the most common cause of childhood blindness in the world," with an incidence of 1–3 per 10,000 live births.

Source: [OMIM 116400 mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/16b4b23030b9c25e5a647a69ebd82dc9aecccaad/www.ncbi.nlm.nih.gov/omim/116400).

Mondo defines MONDO:0007287 (cataract 41) as "Any early-onset non-syndromic cataract in which the cause of the disease is a mutation in the WFS1 gene" (EBI OLS4).

**Identifiers**

| Resource | ID |
|---|---|
| MONDO | MONDO:0007287 (cataract 41). Parent concept: MONDO:0011060 (early-onset non-syndromic cataract) |
| OMIM | 116400 (phenotype); 606201 (*WFS1* gene) |
| DOID | DOID:0110241 |
| UMLS / MedGen | C3805412 / MedGen 811742 |
| GARD | 0018234 |
| Orphanet | Not retrieved: Mondo has no Orphanet cross-reference for this term. HGNC lists Orphanet 120514, which is the gene record, not this disease. |
| ICD-10 / ICD-11 / MeSH | No disease-specific code retrieved. Mondo has no MeSH cross-reference. |

**Synonyms.** CTRCT41; Cataract 41, congenital nuclear type (OMIM alternative title); cataract type 41; early-onset non-syndromic cataract caused by mutation in *WFS1*.

**Type of evidence.** All of it is disease-level, aggregated from published case and family reports. No EHR or registry data exist.

---

## 2. Etiology

**Primary cause.** A heterozygous germline *WFS1* variant. The founding report is Berry et al. 2013 (PMID 23531866; [PMC3831071](https://pmc.ncbi.nlm.nih.gov/articles/PMC3831071)):
- Genome-wide linkage in a four-generation Irish family mapped the locus to 4p16.1.
- The maximum two-point LOD score was 2.62 at D4S432 (θ=0). This is below the conventional significance threshold of 3.
- Sequencing *WFS1* found c.1385A>G (p.Glu462Gly) in exon 8.
- The authors call it the first *WFS1* mutation reported to cause isolated nuclear congenital cataract.

**Later reports of heterozygous *WFS1* variants with cataract and no clear syndrome**
- **c.1243G>T, de novo** (Krutish et al. 2023, PMID 36781206). Isolated congenital cataract; the patient also reported muscle weakness.
- **c.1235T>C** (Wang et al. 2019, PMID 31555371). One of six Chinese autosomal dominant congenital cataract families; the authors judged it pathogenic by bioinformatics. The protein change p.Val412Ala is my inference from the cDNA change.
- **c.2070_2079del (p.Cys690TrpfsTer17)** (Sheng et al. 2023, PMID 36843716). Co-inherited with PAX6 p.Ser74Asn in a Chinese family with congenital or nuclear cataract and nystagmus.
- **c.988_993del (p.Phe330_Phe331del)** (Przysiezny et al. 2026, PMID 41987496). Lamellar cataract in the proband, cerulean cataract in a sister.
- **Unspecified *WFS1* variant** (Berry et al. 2023, PMID 37493686). A five-generation British family with congenital lamellar cataract plus *RP1*/*NOD2* variants (multimorbidity).

**Risk factors**
- Genetic: carrying a pathogenic *WFS1* variant, or having an affected parent (autosomal dominant, 50% transmission risk).
- Environmental: no environmental risk factors have been reported for CTRCT41.

**Protective factors.** None reported.

**Gene–environment interactions.** None reported. No CTD or GxE data are specific to this entity.

---

## 3. Phenotypes

| Phenotype | HPO | Type | Onset / course | Frequency | Evidence |
|---|---|---|---|---|---|
| Nuclear cataract | HP:0100018 (Nuclear cataract) | Clinical sign | Congenital; course not described | 11/11 affected in the founding family | PMID 23531866 |
| Congenital cataract | HP:0000519 (Developmental cataract) | Clinical sign | Congenital | All reported cases | PMIDs 23531866, 36781206, 36843716 |
| Cataract (general) | HP:0000518 (Cataract) | Clinical sign | — | — | — |
| Nystagmus | HP:0000639 (Nystagmus) | Clinical sign | Childhood | Reported in the Sheng family (mother and proband), not in Berry 2013 | PMID 36843716 |
| Visual impairment / blindness | HP:0000505 (Visual impairment) | Symptom | Progressive in the Sheng family: mother lost left-eye vision by age 20 and right eye in her 30s | Variable | PMID 36843716 |

Phenotypes only in the broader dominant *WFS1* syndrome (not part of CTRCT41):
- Diabetes mellitus, HP:0000819 (Diabetes mellitus)
- Sensorineural hearing impairment, HP:0000407 (Sensorineural hearing impairment)
- Optic atrophy, HP:0000648 (Optic atrophy)
- Strabismus, HP:0000486 (Strabismus)

These are relevant for differential diagnosis and follow-up (PMID 28468959; PMID 33075784).

**Key negative findings**
- Berry 2013: "No other ocular or systemic features were identified in affected family members." The paper does not say whether hearing or glucose were formally tested.
- Sheng 2023: "No past histories of diabetes, hearing impairment, or neurological disorders were reported in any member."

**Severity and course.** Not systematically described. Visual acuity was not reported in Berry 2013. In Sheng 2023:
- Brother: 0.06 OD / 0.08 OS.
- Proband: 0.13 / 0.2 before lensectomy at age 2; she was later left with blindness and nystagmus.

**Quality of life.** No EQ-5D, SF-36 or other QoL data exist for CTRCT41. Amblyopia, HP:0000646 (Amblyopia), is a recognized risk of untreated congenital cataract in general, but I did not retrieve CTRCT41-specific data.

---

## 4. Genetic and molecular information

**Gene.** *WFS1*, HGNC:12762:
- Entrez Gene 7466; Ensembl ENSG00000109501; UniProt O76024; OMIM 606201; 4p16.1.
- 8 exons encoding an 890-amino-acid ER membrane protein with nine transmembrane segments (PMID 23531866).

**Variants**

| Variant (NM_006005) | Type | Zygosity / origin | Classification | Population frequency | Ref |
|---|---|---|---|---|---|
| c.1385A>G, p.Glu462Gly (exon 8) | Missense; Glu462 conserved across 8 species; cytoplasmic loop between TM4 and TM5 | Heterozygous, germline, segregating in 11 affected | Pathogenic for CTRCT41 per ClinVar RCV000077875 (from search snippet; record not opened) | Absent from 100 European controls, 1000 Genomes (2012) and dbSNP 135 | PMID 23531866 |
| c.1243G>T | Not confirmed (I did not open the full text) | De novo, heterozygous | Not retrieved | Not retrieved | PMID 36781206 |
| c.1235T>C | Missense (inferred) | Heterozygous, AD | "Pathogenic" (authors' bioinformatic assessment) | Not retrieved | PMID 31555371 |
| c.2070_2079del, p.Cys690TrpfsTer17 | Frameshift | Heterozygous, maternally inherited | Likely pathogenic (authors' ACMG call) | Not retrieved | PMID 36843716 |
| c.988_993del, p.Phe330_Phe331del | In-frame deletion | Heterozygous | Novel; absent from ClinVar and gnomAD | Absent | PMID 41987496 |

- Screening of 50 other unrelated autosomal dominant congenital cataract families found no further *WFS1* mutations (PMID 23531866).
- I could not query gnomAD or ClinVar directly.

**Functional consequence.** Not established for CTRCT41 variants. Berry et al. propose that p.Glu462Gly "possibly affects the protein–protein interaction relating to the lens." This is speculative, and no assay was done.

For comparison, the dominant syndromic missense variants (p.Glu809Lys, p.Glu830Ala, p.His313Tyr) "tend to aggregate and induce robust endoplasmic reticulum stress" in vitro (PMID 28468959; [PMC5482085](https://pmc.ncbi.nlm.nih.gov/articles/PMC5482085)). This is consistent with a toxic gain-of-function or dominant-negative effect. Whether the isolated-cataract variants behave the same way is unknown.

**Curated gene–disease validity.** Genomics England PanelApp, panel 230 ("Bilateral congenital or childhood onset cataracts"):
- Rated **Green**; mode of inheritance "BOTH monoallelic and biallelic."
- Reviewer comment: "There are >3 unrelated cases of patients with WFS who also have congenital cataracts" ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/230/gene/WFS1/), reviewed 2019).
- I did not retrieve a ClinGen curation.

**Modifier genes.** None established. The co-occurring *PAX6* variant in Sheng 2023 could modify the phenotype, but this is unresolved; the authors state "we are unable to specify the genetic contribution of WFS1 on cataracts."

**Epigenetics and chromosomal abnormalities.** None reported.

**Allelic disorders** (same gene, different phenotypes):
- Recessive Wolfram syndrome, MONDO:0018105 (Wolfram syndrome).
- Wolfram-like syndrome, MONDO:0013673 (Wolfram-like syndrome).
- The umbrella term WFS1-related disorder, MONDO:0700293 (WFS1-related disorder).
- Dominant neonatal diabetes with deafness and congenital cataract (PMID 28468959).

---

## 5. Environmental information

- No environmental, lifestyle or infectious factors have been reported for CTRCT41.
- Not applicable: infectious agents. Congenital rubella and other infectious cataract are differential diagnoses, not causes of this entity.

---

## 6. Mechanism and pathophysiology

**Ordered causal chain.** Steps 3–6 are largely inferred.

1. A heterozygous germline *WFS1* variant (e.g., p.Glu462Gly in the TM4–TM5 cytoplasmic loop) leads to an altered wolframin protein in the ER membrane. *Demonstrated genetically* (PMID 23531866).
2. Wolframin is expressed in the developing lens. *Demonstrated in mouse:*
   - "high-level expression" by immunostaining at E18.5 but not E12.5;
   - an ~100 kDa band in lens at P3 and P21.
   This places the protein in lens fibre cells while the embryonal and fetal nucleus is forming (PMID 23531866).
3. The mutant wolframin is predicted to disrupt protein–protein interactions and/or ER homeostasis in lens cells. *Inferred:* Berry et al. hypothesize, and propose roles in membrane trafficking, Ca²⁺ homeostasis and ER stress regulation.
4. **Branch A (ER-stress / UPR arm).** Normal wolframin suppresses ATF6α signalling by recruiting it to the E3 ligase HRD1 for proteasomal degradation (PMID 20160352). Dominant *WFS1* missense variants aggregate and raise ERSE-reporter activity (PMID 28468959). *Extrapolated:* the mutant protein may therefore lead to chronic UPR activation in lens fibre cells. This has not been demonstrated in lens.
5. **Branch B (Ca²⁺/trafficking arm).** Disturbed ER Ca²⁺ handling or membrane trafficking may impair fibre-cell differentiation and membrane protein delivery. *Hypothesis only.*
6. Either branch is proposed to result in abnormal maturation of nuclear fibre cells and loss of lens transparency, i.e., opacity of the embryonal and fetal nucleus. *Inferred.*
7. A congenital nuclear cataract leads to visual axis obstruction. Without early treatment this can result in visual impairment, nystagmus and amblyopia (clinical; PMIDs 23531866, 36843716).

**Checklist coverage**

*Pathways and cellular processes (suggested GO terms):*
- GO:0030968 (endoplasmic reticulum unfolded protein response)
- GO:0036503 (ERAD pathway): the HRD1/ATF6α link, PMID 20160352
- GO:0032469 (endoplasmic reticulum calcium ion homeostasis)
- GO:0006874 (intracellular calcium ion homeostasis)
- GO:1902236 (negative regulation of endoplasmic reticulum stress-induced intrinsic apoptotic signaling pathway)
- GO:0002088 (lens development in camera-type eye)
- GO:0070306 (lens fiber cell differentiation)

*Cell types:*
- CL:0011004 (lens fiber cell): primary
- CL:0002224 (lens epithelial cell): possible

*Protein dysfunction:* missense in a cytoplasmic loop; dominant syndromic variants form insoluble, high-molecular-weight complexes (PMID 28468959).

*Extra-lens evidence on WFS1 loss:*
- Wfs1-null mice show progressive β-cell loss and greater apoptosis under ER-stress inducers (Ishihara et al. 2004, PMID 15056606).
- WFS1-deficient islets show enhanced ER-stress signalling and impaired cell-cycle progression (PMID 16571599).

*Not reported:* immune involvement, metabolic, transcriptomic, proteomic, metabolomic, single-cell, spatial and CRISPR-screen data.

---

## 7. Anatomical structures affected

- **Organ:** UBERON:0000965 (lens of camera-type eye), within UBERON:0000970 (eye).
- **Site within the lens:** UBERON:0000390 (lens nucleus). The embryonal and fetal nuclei per OMIM; I found no separate UBERON terms for these.
- **Tissue:** UBERON:0002444 (lens fiber).
- **Cell:** CL:0011004 (lens fiber cell).
- **Subcellular:** GO:0005789 (endoplasmic reticulum membrane), where wolframin is located (PMID 23531866).
- **Body system:** visual system only. No secondary organ involvement has been reported in isolated CTRCT41.
- **Laterality:** bilateral in the reported families (Sheng 2023 explicitly bilateral; PMID 36843716).

---

## 8. Temporal development

- **Onset:** congenital (OMIM; PMID 23531866).
- **Pattern:** chronic; present from birth or infancy.
- **Progression:** not systematically studied. In one family, vision got worse over decades in untreated or aphakic eyes (PMID 36843716).
- **Duration:** lifelong lens defect; surgery removes the opacity.
- **Remission:** none spontaneous.
- **Critical period:** the visual development window in infancy, when amblyopia risk is highest. No CTRCT41-specific studies exist; general pediatric cataract trials such as IATS (NCT00212134) address timing of surgery and optical correction.

---

## 9. Inheritance and population

- **Inheritance:** autosomal dominant, HP:0000006 (Autosomal dominant inheritance) (OMIM; PMID 23531866). De novo occurrence is reported (PMID 36781206).
- **Penetrance:** in Berry 2013, linkage was modelled with full penetrance, and all 11 genotyped carriers were affected. In Sheng 2023, the variant segregated with cataract, but co-inheritance with *PAX6* complicates interpretation.
- **Expressivity:** variable morphology across reports (nuclear, lamellar, cerulean; PMIDs 23531866, 41987496). The phenotype also overlaps with syndromic dominant *WFS1* disease.
- **Not reported:** anticipation, germline mosaicism, founder effects, role of consanguinity.
- **Carrier frequency, prevalence and incidence:** unknown. The disease is ultra-rare, with about 5–6 families or individuals reported. For context, childhood cataract overall is 1–3 per 10,000 live births (OMIM).
- **Populations reported:** Irish, Chinese, British, a Canadian-published case (Krutish), and a Brazilian/other report (Przysiezny; country not confirmed).
- **Sex ratio:** no data.

---

## 10. Diagnostics

- **Clinical examination:** slit-lamp biomicroscopy showing nuclear (embryonal/fetal) lens opacity; red reflex testing; visual acuity; full ophthalmic exam including fundus (PMID 23531866).
- **Genetic testing:**
  - Multigene congenital-cataract panels: *WFS1* is Green on PanelApp panel 230.
  - Exome sequencing, NCIT:C101295 (Whole Exome Sequencing): used in Berry 2013, Krutish 2023 and Berry 2023.
  - Single-gene or Sanger testing for family cascade confirmation.
  - CMA, karyotype, FISH, mtDNA and repeat-expansion testing are not indicated.
- **Exclusion work-up once a *WFS1* variant is found** (my recommendation, based on the overlapping dominant syndrome, PMID 28468959, and Wolfram syndrome): screen for diabetes (glucose/HbA1c), hearing (audiometry) and optic atrophy (OCT/fundus). No guideline specific to CTRCT41 exists.
- **Biomarkers and omics:** none.
- **Differential diagnosis:**
  - Other autosomal dominant congenital cataract genes: crystallins, connexins, *EPHA2*, *MAF*, and others (>30–100 genes; Shiels & Hejtmancik, PMID 27334249).
  - Dominant *WFS1* syndrome: neonatal or infant diabetes, deafness, cataract, hypotonia (PMID 28468959).
  - Recessive Wolfram syndrome.
  - *PAX6*-related anterior segment disease.
  - Infectious and metabolic cataracts.
- **Screening:** no newborn genetic screening. Newborn red-reflex examination applies to congenital cataract generally. Cascade testing of at-risk relatives is appropriate.

---

## 11. Outcome and prognosis

- **Survival:** no effect on survival is reported for isolated CTRCT41.
- **Morbidity:** visual impairment, nystagmus and possible blindness if treatment is delayed. In Sheng 2023, the proband was left blind after lensectomy at age 2.
- **Complications** (data from general pediatric cataract surgery, not CTRCT41): in IATS (unilateral), glaucoma risk after cataract removal was 9% at 1 year, 17% at 5 years and 22% at 10 years (PMID 33331850). IATS 10-year visual outcomes: PMID 32077909.
- **Prognostic factors:** timing of surgery and amblyopia management (general). No molecular prognostic markers.
- **Risk of systemic progression:** whether carriers of "isolated-cataract" *WFS1* variants later develop diabetes, deafness or optic atrophy is unknown, because no longitudinal follow-up has been published.

---

## 12. Treatment

- **Surgical:** lensectomy or cataract extraction, with or without intraocular lens implantation. Linked term: NCIT:C49999 (Intraocular Lens Implant Device). No NCIT term for "Cataract Extraction" or "Phacoemulsification" was found in OLS. In Sheng 2023, the mother had extracapsular extraction without an IOL and the proband had lensectomy at age 2.
- **Supportive and rehabilitative:** aphakic or refractive correction, amblyopia therapy, low-vision services (general practice; nothing CTRCT41-specific retrieved).
- **Pharmacotherapy, pharmacogenomics, gene therapy, cell therapy, RNA-based or targeted therapy:** none.
- **Experimental:** for context only, ER-stress modulators such as GLP-1 agonists and ISR inhibitors have been tested in Wolfram models (PMIDs 30054673, 38321214). They have not been applied to cataract.
- **Clinical trials:** none specific to CTRCT41.
- **Counselling:** NCIT:C15240 (Genetic Counseling).

---

## 13. Prevention

- **Primary prevention:** not applicable beyond reproductive options. Options for families with a known variant include prenatal or preimplantation genetic testing; no CTRCT41-specific guidance exists.
- **Secondary prevention:** early detection by newborn red-reflex screening and prompt surgery to prevent amblyopia (general principle).
- **Tertiary prevention:** long-term glaucoma surveillance after pediatric cataract surgery (PMID 33331850); surveillance for systemic *WFS1* features (my recommendation, see Section 10).
- **Genetic counselling:** autosomal dominant, 50% recurrence risk for offspring of a carrier. De novo cases are possible (PMID 36781206).
- **Not applicable:** vaccination, behavioural or public health measures.

---

## 14. Other species and natural disease

- **OMIA:** I found no naturally occurring *WFS1*-related cataract in animals.
- **Orthologues:**
  - Mouse *Wfs1*: NCBI Gene 22393 (MGI:1328355), NCBITaxon:10090 (Mus musculus).
  - Zebrafish *wfs1a* (Gene 566876) and *wfs1b* (Gene 556580), NCBITaxon:7955 (Danio rerio).
  - Rat: NCBITaxon:10116 (Rattus norvegicus).
  - Gene IDs come from mygene.info and were not cross-checked on NCBI.
- **Conservation:** Glu462 is conserved in human, chimpanzee, monkey, mouse, rat, dog, cow and chicken (PMID 23531866).
- **Zoonotic potential:** not applicable.

---

## 15. Model organisms

No model reproduces CTRCT41. No lens or cataract phenotype was found in published *Wfs1* models.

| Model | Type | Phenotype | Recapitulates cataract? | Ref |
|---|---|---|---|---|
| *Wfs1* knockout mouse | Germline KO | Glucose intolerance or diabetes, progressive β-cell loss, ER-stress-induced apoptosis | Not reported | PMID 15056606; PMID 16571599 |
| β-cell conditional *Wfs1* KO mouse | Conditional | Diabetes from enhanced ER stress and apoptosis | Not applicable | PMID 16215705 |
| Wild-type mouse eye (expression) | Expression study | Wfs1 protein in lens at E18.5, P3, P21 | Expression only | PMID 23531866 |
| *Wfs1* exon-5 deletion rat | KO | Diabetes, optic nerve atrophy, medullary degeneration | Not reported | [PMC5579261](https://pmc.ncbi.nlm.nih.gov/articles/PMC5579261) |
| *wfs1a*/*wfs1b* mutant zebrafish | KO | Retinal ganglion cell loss, reduced optokinetic response, UPR upregulation; eye size normal | Not reported | [PMC8516871](https://pmc.ncbi.nlm.nih.gov/articles/PMC8516871) |
| Human iPSC β-cells (Wolfram) | Cellular | ER-stress β-cell dysfunction | Not applicable | PMID 24227685 |

**Gaps:** no knock-in of a cataract variant such as p.Glu462Gly, and no lens-specific KO or lens organoid model. Such models would be needed to test the ER-stress hypothesis in lens fibre cells.

**Resources:** MGI (MGI:1328355), ZFIN, IMPC.

---

## Key evidence quotes

- "No other ocular or systemic features were identified in affected family members." (Berry 2013, PMID 23531866)
- "One such family has been reported." (OMIM 116400)
- Dominant *WFS1* missense variants "tend to aggregate and induce robust endoplasmic reticulum stress." (De Franco 2017, PMID 28468959)
- "we are unable to specify the genetic contribution of WFS1 on cataracts" (Sheng 2023, PMID 36843716)
- "There are >3 unrelated cases of patients with WFS who also have congenital cataracts." (PanelApp panel 230)

## Caveats

- **Thin evidence.** The founding linkage evidence is modest (LOD 2.62), and OMIM still marks the association as provisional ("?").
- **No functional data.** No functional or lens-specific studies exist for the isolated-cataract variants. The mechanism in Section 6 is mostly extrapolated from β-cell and syndromic-variant work.
- **OMIM numbering inconsistency.** The OMIM allelic-variant number is inconsistent in the mirror: the text cites .0023 and the synopsis cites .0032.
- **Unread primary sources.** GeneReviews and ClinVar records could not be read (reCAPTCHA), so the ClinVar classification comes only from a search snippet.

## Sources

- [Berry et al. 2013, PMC3831071](https://pmc.ncbi.nlm.nih.gov/articles/PMC3831071) / [Nature EJHG](https://www.nature.com/articles/ejhg201352)
- [OMIM 116400 (mirror)](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/16b4b23030b9c25e5a647a69ebd82dc9aecccaad/www.ncbi.nlm.nih.gov/omim/116400)
- [MedGen C3805412](https://ncbi.nlm.nih.gov/medgen/C3805412)
- [ClinVar RCV000077875](https://ncbi.nlm.nih.gov/clinvar/RCV000077875)
- [De Franco et al. 2017, PMC5482085](https://pmc.ncbi.nlm.nih.gov/articles/PMC5482085)
- [Sheng et al. 2023, PMC9957680](https://pmc.ncbi.nlm.nih.gov/articles/PMC9957680)
- [Krutish et al. 2023, PubMed 36781206](https://www.pubmed.gov/36781206/)
- [Wang et al. 2019, Exp Ther Med](https://spandidos-publications.com/10.3892/etm.2019.7865)
- [Berry et al. 2023 BMJ Open Ophthalmol (UCL)](https://discovery.ucl.ac.uk/id/eprint/10173959/1/Michaelides_Multimorbidity%20due%20to%20novel%20pathogenic%20variants%20in%20the%20WFS1:RP1:NOD2%20genes_VoR.pdf)
- [PanelApp WFS1, panel 230](https://panelapp.genomicsengland.co.uk/panels/230/gene/WFS1/)
- [Ishihara et al. 2004, PMID 15056606](https://pubmed.ncbi.nlm.nih.gov/15056606/)
- [Yamada et al. 2006, PMID 16571599](https://pubmed.ncbi.nlm.nih.gov/16571599/)
- [Riggs et al. 2005, PMID 16215705](https://pubmed.ncbi.nlm.nih.gov/16215705/)
- [Fonseca et al. 2010, PMID 20160352](https://pubmed.ncbi.nlm.nih.gov/20160352/)
- [Plaas et al. 2017, rat model, PMC5579261](https://pmc.ncbi.nlm.nih.gov/articles/PMC5579261)
- [Zebrafish wfs1 model, PMC8516871](https://pmc.ncbi.nlm.nih.gov/articles/PMC8516871)
- [IATS glaucoma, PMID 33331850](https://pubmed.ncbi.nlm.nih.gov/33331850/)
- [IATS, NCT00212134](https://clinicaltrials.gov/study/NCT00212134)
- [Shiels & Hejtmancik 2017, PMC5538314](https://pmc.ncbi.nlm.nih.gov/articles/PMC5538314)
- [MGI disease page OMIM:116400](https://www.informatics.jax.org/disease/OMIM:116400)
- [Pharos: Cataract 41](https://pharos.nih.gov/idg/diseases/Cataract%2041)
- EBI OLS4 (MONDO, HP, GO, CL, UBERON, NCIT, NCBITaxon) and [HGNC REST](https://rest.genenames.org/fetch/symbol/WFS1)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 34 |
| Resolved | 34 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 3 |
| Quoted claims found in source | 3 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 34 |
| On topic | 25 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 50 |
| Resolved | 43 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 6 |
| Terms whose name was checked | 35 |
| Terms named correctly | 35 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `DOID:0110241` (2 mentions), reported as "DOID"
- `GARD:0018234` (1 mention)
- `MEDGEN:811742` (1 mention)
- `OMIM:116400` (6 mentions)
- `UMLS:C3805412` (1 mention)
- `MGI:1328355` (3 mentions), reported as "Mouse *Wfs1*: NCBI Gene 22393"

43 of 50 terms resolved to a current term; the rest could not be looked up either way.