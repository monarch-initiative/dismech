---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-30T23:35:23.124828'
end_time: '2026-12-30T23:40:37.430742'
duration_seconds: 314.31
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Autosomal Recessive Cutis Laxa Type 2C
  mondo_id: MONDO:0027462
  category: Mendelian
  causal_genes: ATP6V1E1
  omim_id: OMIM:617402
  synonyms: ARCL2C; ATP6V1E1-CDG; ATP6V1E1-related cutis laxa; cutis laxa, autosomal
    recessive, type IIC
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
  web_search_requests: 4
  num_turns: 15
  total_cost_usd: 1.06258107
  session_id: 22fb4878-5c9c-42de-b9f3-e277eb1675a1
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 69
  retrieval_calls: 67
  assistant_text_blocks: 1
citation_count: 5
reference_validation:
  total_references: 15
  verified: 15
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 8
  quotes_valid: 7
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:39402511
  quotes_not_checkable: 1
  relevance_assessed: 15
  on_topic: 8
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 86
  verified: 84
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 48
  labels_matching: 48
  not_configured: 1
  not_configured_terms:
  - OMIM:617402
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Autosomal Recessive Cutis Laxa Type 2C
- **MONDO ID:** MONDO:0027462 (if available)
- **Causal gene(s):** ATP6V1E1
- **OMIM:** OMIM:617402
- **Synonyms:** ARCL2C; ATP6V1E1-CDG; ATP6V1E1-related cutis laxa; cutis laxa, autosomal recessive, type IIC
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Autosomal Recessive Cutis Laxa Type 2C** covering all of the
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

# Autosomal Recessive Cutis Laxa Type 2C (ARCL2C; ATP6V1E1-related cutis laxa): research report

**Scope:** This report covers MONDO:0027462 (autosomal recessive cutis laxa type 2C) / OMIM:617402. It is caused by biallelic variants in **ATP6V1E1**, HGNC:857 (ATP6V1E1), which encodes the E1 subunit of the V1 domain of the vacuolar H⁺-ATPase (V-ATPase). It is a different disease from ARCL2A (*ATP6V0A2*) and ARCL2D (*ATP6V1A*).

**How the evidence was gathered, and its limits:** PubMed abstract pages and E-utilities were blocked in this session. The ATP6V1E1 literature is very small. PubMed returns 5 hits for "ATP6V1E1 cutis laxa": PMIDs 28065471, 32763190 (a 2020 correction to the 2017 paper), 27023906, 34143769 and 34807425.
- The full text of Van Damme et al. 2017 (PMID 28065471) was only partly readable. Table 1, the Methods and the abstract were read verbatim. Many Results and Discussion details came from a machine summary of the remaining text; these are marked **[summary-level, verify]**.
- Only the abstract of Alazami et al. 2016 (PMID 27023906) was available; the full text is behind a paywall.
- Quotes from abstracts are short fragments. Copyright limits on the source pages prevented reproducing whole abstracts.
- Orphanet blocked automated access, so no ORPHA code, ICD-10 or prevalence figure was obtained.
- Ontology IDs below were confirmed in EBI OLS4 or the HPO/JAX API during this session.

---

## 1. Disease information

**Overview.** MONDO and NORD define ARCL2C as an autosomal recessive cutis laxa type II, classic type, with cardiovascular involvement, caused by homozygous *ATP6V1E1* mutation on 22q11 (EBI OLS MONDO record; https://rarediseases.org/mondo-disease/autosomal-recessive-cutis-laxa-type-2c).

The defining paper found biallelic *ATP6V1E1* or *ATP6V1A* missense variants by whole-exome sequencing in five families with "mild to severe cutis laxa, dysmorphic facial features, and cardiopulmonary involvement" (Van Damme et al., *Am J Hum Genet* 2017;100(2):216–227, PMID 28065471, DOI 10.1016/j.ajhg.2016.12.010, PMC5294668). The authors' overall conclusion links "defective extracellular matrix assembly to faulty protein processing and cellular trafficking caused by genetic defects in the V-ATPase complex" (PMID 28065471).

Because protein glycosylation is abnormal (a type II transferrin pattern), the disease is also classed as a congenital disorder of glycosylation (ATP6V1E1-CDG). Jaeken & Péanne list ATP6V1E1 among the new CDG defects ("What is new in CDG?", *J Inherit Metab Dis* 2017, PMID 28484880; abstract seen only as a snippet). Together with ATP6V0A2, ATP6V1A and ATP6AP1 disease, it belongs to the "metabolic cutis laxa" group (PMID 29192153; PMID 33320377).

**Identifiers**

| Resource | Identifier |
|---|---|
| MONDO | MONDO:0027462 (autosomal recessive cutis laxa type 2C) |
| OMIM (phenotype) | 617402 ("Cutis laxa, autosomal recessive, type IIC") |
| OMIM (gene) | 108746 (ATP6V1E1) |
| HGNC | HGNC:857 (ATP6V1E1) |
| NCBI Gene | 529 |
| UniProt | P36543 |
| Ensembl | ENSG00000131100; MANE Select NM_001696.4 |
| Orphanet | Not retrieved (site blocked automated access) |
| ICD-10 / ICD-11 / MeSH | Not retrieved for this subtype. MedGen UID 784021 is the parent "Cutis laxa, autosomal recessive" (SNOMED CT 59451000; OMIM 219100) and is not ARCL2C-specific. |

**Synonyms (MONDO/NORD):** ARCL2C; autosomal recessive cutis laxa type IIC; cutis laxa, autosomal recessive, type 2C; cutis laxa, autosomal recessive, type IIC. Also used in the literature: ATP6V1E1-CDG; ATP6V1E1-related metabolic cutis laxa.

**Data provenance:** All knowledge comes from individual-patient case descriptions (about 4–6 affected individuals) that have been aggregated into OMIM, HPO and MONDO. There are no EHR-based or registry data.

---

## 2. Etiology

- **Cause:** The disease is monogenic and autosomal recessive, caused by biallelic (homozygous) missense variants in *ATP6V1E1* (PMID 28065471). Alazami et al. 2016 first proposed *ATP6V1E1* as a candidate gene, describing "a distinct syndrome of cutis laxa with marked facial features" in a Saudi-based cohort of 69 individuals from 40 families. They wrote that they "propose ATP6V1E1 and ATP6V0D2 (two subunits of vacuolar ATPase) as likely candidate genes" (PMID 27023906, abstract).
- **Genetic risk factors:** Biallelic pathogenic *ATP6V1E1* variants (see §4). Parental consanguinity is a plausible contributor because all reported genotypes are homozygous. However, consanguinity was not explicitly stated in the parts of PMID 28065471 that could be read.
- **Environmental risk factors:** None reported. Not applicable.
- **Protective factors (genetic or environmental):** None reported.
- **Gene–environment interactions:** None reported. CTD and GxE resources were not searched productively.

---

## 3. Phenotypes

**Frequency data.** The HPO annotation for OMIM:617402 (https://ontology.jax.org/api/network/annotation/OMIM:617402) lists 65 terms. Frequencies are given as case counts drawn from PMID 27023906 and PMID 28065471. Terms without a count come from OMIM only. Patient-level counts from Van Damme Table 1 cover the 4 ATP6V1E1 individuals (PI:1, PI:2, PII:1, PII:2).

**Onset and course.** HP:0003577 (Congenital onset) is recorded in 6/6 individuals. Severity ranges from a fetal or infantile lethal cardiac form (Family I) to survival into childhood (Family II, ages 9–10 years at last evaluation).

| Phenotype | HPO term | Frequency (source) | Notes |
|---|---|---|---|
| Cutis laxa | HP:0000973 (Cutis laxa) | 5/6 (HPO); generalized cutis laxa 3/4 (Table 1) | Congenital. Absent in the 21-week fetus. QoL impact: cosmetic and psychosocial. |
| Entropion | HP:0000621 (Entropion) | 6/6 | Risk to the cornea and eye |
| Hypertelorism | HP:0000316 (Hypertelorism) | 5/6 | |
| Small forehead | HP:0000350 (Small forehead) | 6/6 | |
| Convex nasal ridge | HP:0000444 (Convex nasal ridge) | 6/6 | |
| Triangular face | HP:0000325 (Triangular face) | 4/4 | |
| Pointed chin | HP:0000307 (Pointed chin) | 4/4 | |
| Wide nasal base | HP:0012810 (Wide nasal base) | 4/4 | |
| Low-set ears | HP:0000369 (Low-set ears) | 4/4 | |
| Premature sagging cheeks | HP:0034273 (Premature sagging cheeks) | 2/2 | Progeroid look |
| Periorbital fullness / blepharophimosis | HP:0000629 (Periorbital fullness); HP:0000581 (Blepharophimosis) | 2/2 each | |
| Long philtrum; anteverted nares; dental crowding | HP:0000343; HP:0000463; HP:0000678 | 2/2 each | |
| Median cleft palate / high palate | HP:0009099 (Median cleft palate) 2/2; HP:0000218 (High palate) | | |
| Strabismus / nystagmus | HP:0000486 (Strabismus) 2/2; HP:0000639 (Nystagmus) | | |
| Hypotonia | HP:0001252 (Hypotonia) | 3/3 | Motor impact. Gowers sign HP:0003391 1/2; muscle weakness HP:0001324 1/2. |
| Cardiac abnormality (all forms) | — | 3/4 (Table 1) | Main cause of early death (Family I) |
| Biventricular hypertrophy | HP:0200128 (Biventricular hypertrophy) | OMIM | Hypertrophic cardiomyopathy in PI:1 **[summary-level, verify]** |
| Thoracic aortic aneurysm/dilation | HP:0012727 (Thoracic aortic aneurysm) | 1/4 | PI:1 |
| Atrial septal defect; PFO; PDA | HP:0001631; HP:0001655 (1/2); HP:0011648 (1/2) | | |
| Valve disease | HP:0005180 (Tricuspid regurgitation) 1/2; HP:0001659 (Aortic regurgitation); HP:0001634 (Mitral valve prolapse) | | |
| Complete right bundle branch block | HP:0011712 | OMIM | |
| Prominent superficial veins | HP:0001015 | 2/2 | Thin skin |
| Spontaneous pneumothorax | HP:0002108 (Spontaneous pneumothorax) | 2/3 | Family II siblings; bilateral **[summary-level]** |
| Laryngomalacia | HP:0001601 | OMIM | |
| Hip dysplasia | HP:0001385 | 2/3 | |
| Kyphoscoliosis | HP:0002751 | 2/4 | |
| Marfanoid / disproportionate tall stature | HP:0001519 (Disproportionate tall stature) | 2/4 | Short stature HP:0004322 is also listed (OMIM), showing variability |
| Joint contracture / camptodactyly | HP:0034392 1/4; HP:0012385 1/2; HP:0006380 (Knee flexion contracture) | | |
| Joint hypermobility | HP:0001382 | OMIM | |
| Foot anomalies | HP:0001845 (Overlapping toe) 2/2; HP:0001762 (Talipes equinovarus); HP:0001763 (Pes planus) | | |
| Reduced subcutaneous fat; low weight | HP:0003758; HP:0004325 | OMIM | |
| Genitourinary | HP:0000028 (Cryptorchidism) 1/1; HP:0000054 (Micropenis) 1/2; HP:0000121 (Nephrocalcinosis) 1/2 | | Inguinal hernia in PII:2 **[summary-level]** |
| Pyloric stenosis | HP:0002021 | 1/2 | |
| Oligohydramnios | HP:0001562 | 1/2 | Prenatal |
| **Laboratory:** type II transferrin isoform profile | HP:0012301 (Type II transferrin isoform profile) | 2/2 tested | Family II |

**Cataract:** A search-engine summary of the ATP6V1A literature mentioned "sometimes congenital cataracts" for this disease group. Cataract is not among the HPO annotations for OMIM:617402, so it is not supported for ARCL2C specifically.

**Quality of life:** No QoL instrument data (EQ-5D, SF-36) exist for this disease.

---

## 4. Genetic and molecular information

- **Gene:** *ATP6V1E1*, "ATPase H+ transporting V1 subunit E1", on 22q11.21. HGNC:857; NCBI Gene 529; UniProt P36543; OMIM 108746. Aliases: P31, Vma4, ATP6E2. Previous symbols: ATP6E, ATP6V1E (HGNC REST).
- **Reported pathogenic variants** (transcript NM_001696.3; PMID 28065471, Table 1):

| Variant | Protein | Type | Zygosity | Family | Predicted structural effect |
|---|---|---|---|---|---|
| c.383T>C | p.Leu128Pro | Missense | Homozygous | Family I (Iranian; 2 affected: an infant and a fetus) | Disrupts a hydrophobic interaction with the B subunit **[summary-level]** |
| c.634C>T | p.Arg212Trp | Missense | Homozygous | Family II (Kuwaiti; 2 affected siblings aged 10 y and 9 y) | Predicted to break an intra-subunit salt bridge with Asp88 **[summary-level]** |

- **Prior report of p.Arg212Trp:** Van Damme et al. state this variant had already been reported as potentially pathogenic in one cutis laxa family (Alazami 2016) **[summary-level]**. Whether that family is the same as Family II could not be confirmed.
- **Classification:** ClinVar/ACMG classifications were not retrieved. Variants were confirmed by Sanger sequencing with segregation analysis (Methods, verbatim).
- **Allele frequency:** Both variants were reportedly absent from ExAC and in-house exomes **[summary-level]**. gnomAD values were not retrieved.
- **Origin:** Germline.
- **Functional consequence:** Partial loss of function (hypomorphic). Complexome profiling showed the variants "disturb either the assembly or the stability of the V-ATPase complex" (PMID 28065471). E1 mRNA and protein levels were reportedly normal in PI:1, but V1 sector abundance and fully assembled V-ATPase were markedly reduced **[summary-level]**.
- **Modifier genes:** None known.
- **Epigenetics:** No data.
- **Chromosomal abnormalities:** Copy-number gains that include ATP6V1E1 occur in the cat eye syndrome region of 22q11. For example, a 600-kb triplication amplified "CECR2, SLC25A18 and ATP6V1E1" (PMID 22395867; PMID 39402511). This is a different (dosage-gain) condition and not ARCL2C.

---

## 5. Environmental information

No environmental, lifestyle or infectious factors are known. ARCL2C is a purely genetic disorder.

---

## 6. Mechanism and pathophysiology

### Ordered causal chain

1. **Homozygous *ATP6V1E1* missense variant** (p.Leu128Pro or p.Arg212Trp) **leads to** an E1 subunit with altered contacts, either with subunit B or within E1 itself. This is computational evidence from structural modelling (PMID 28065471).
2. Defective E1 **results in** impaired assembly or stability of the V1 sector. Assembled V-ATPase in patient fibroblasts is markedly reduced while V0 is unchanged or increased. This is demonstrated in vitro by complexome profiling of patient fibroblasts (PMID 28065471).
3. Less functional V-ATPase **leads to** impaired acidification of intracellular organelles. In patient cells this is inferred (lysosomal pH was not measured in the human study). In zebrafish *atp6v1e1b* mutants, LysoTracker showed reduced acidification (PMID 34143769).
4. Loss of organelle pH homeostasis **leads to** disturbed Golgi structure and trafficking: Golgi swelling and fragmentation on TEM, and "delayed retrograde transport after brefeldin A treatment" (PMID 28065471, in vitro). In zebrafish there were fewer Golgi stacks and endolysosomal markers were altered: EEA1 and Rab5 increased, Rab7 and LAMP1 decreased (PMID 34143769).
5. **Branch A: glycosylation.** Golgi pH and trafficking defects **result in** incomplete N- and O-glycan processing. Patients showed a type II transferrin pattern and loss of one sialic acid on transferrin mass spectrometry (PMID 28065471; MS detail **[summary-level]**). Zebrafish showed increased oligomannose (Man9) N-glycans (PMID 34143769).
6. **Branch B: extracellular matrix.** Faulty processing and secretion of matrix proteins **leads to** reduced, fragmented elastic fibres and loosely packed collagen of variable diameter in the dermis (PMID 28065471, human skin TEM). The proposed mechanism is impaired tropoelastin secretion through secretory or acidified vesicles, by analogy with intracellular tropoelastin aggregation in ARCL2A. This is **inferred** **[summary-level]**. Zebrafish showed reduced *col1a1a*, *col1a2* and *elnb* expression and disorganised collagen fibrils (PMID 34143769). Disturbed glycosylation of fibrillin-1 is proposed to explain the Marfan-like features (inferred).
7. **Branch C: metabolism and signalling (model organism).** Loss of V-ATPase **leads to** changes in mTOR/S6K, AMPK and Wnt target genes, and in oxidative phosphorylation and sphingolipid and fatty acid metabolism, with defective mitochondrial respiration (PMID 34143769, zebrafish; the omics detail is **[summary-level]**).
8. The matrix defect **results in** the clinical picture: congenital cutis laxa and progeroid facies (dermis); aortic dilation, cardiac hypertrophy and valve disease (cardiovascular elastic tissue and cardiomyocytes); spontaneous pneumothorax (lung elastic tissue); hernias and hip dysplasia (connective tissue). The tissue-level steps are inferred from histology plus phenotype.

### Annotations

- **GO processes:** GO:0007035 (vacuolar acidification); GO:0007042 (lysosomal lumen acidification); GO:0007030 (Golgi organization); GO:0006890 (retrograde vesicle-mediated transport, Golgi to endoplasmic reticulum); GO:0006487 (protein N-linked glycosylation); GO:0048251 (elastic fiber assembly).
- **GO components:** GO:0033176 (proton-transporting V-type ATPase complex); GO:0033180 (proton-transporting V-type ATPase, V1 domain); GO:0005794 (Golgi apparatus); GO:0005764 (lysosome).
- **Cell types:** CL:0000057 (fibroblast) is the primary cell studied and the source of elastin and collagen. CL:0000746 (cardiac muscle cell) is inferred from the cardiomyopathy. CL:0000312 (keratinocyte) is suggested by the epidermal defects in zebrafish.
- **Chemicals:** CHEBI:15378 (hydron), the ion the V-ATPase pumps. CHEBI:48080 (brefeldin A) was used as the diagnostic and research probe.
- **Immune involvement:** None described.
- **Molecular profiling:**
  - Human: complexome profiling only (PMID 28065471).
  - Zebrafish transcriptome, metabolome and lipidome (PMID 34143769): changes in oxidative phosphorylation, sphingolipid, fatty acid and energy metabolism. The differentially expressed gene counts were roughly 112 up / 35 down in the hi577aTg line and 139 up / 29 down in the cmg78 line **[summary-level]**.
  - No single-cell, spatial transcriptomic or CRISPR-screen data exist.

---

## 7. Anatomical structures affected

- **Primary organs and tissues:**
  - UBERON:0002097 (skin of body) and UBERON:0002067 (dermis)
  - UBERON:0002521 (elastic tissue)
  - UBERON:0000948 (heart)
  - UBERON:0000947 (aorta)
  - UBERON:0002048 (lung)
- **Other involvement:** eye and eyelids (entropion, strabismus); skeleton (hip, spine); craniofacial structures; genitourinary tract (cryptorchidism, nephrocalcinosis); pylorus; skeletal muscle tone.
- **Body systems:** integumentary, cardiovascular, respiratory, musculoskeletal, nervous/neuromuscular (hypotonia) and genitourinary.
- **Subcellular compartments:** V-ATPase V1 domain, Golgi apparatus, lysosomes and endosomes. Giant autolysosomes were seen in PI:1 fibroblasts (Table 1).
- **Laterality:** Generalized and bilateral (for example, bilateral pneumothoraces **[summary-level]**).

---

## 8. Temporal development

- **Onset:** Congenital (6/6, HPO), with prenatal manifestations: oligohydramnios (1/2), and in PI:2 cardiac anomalies with increased nuchal thickness leading to termination at 21 weeks **[summary-level]**.
- **Course:** Chronic and lifelong.
  - In Family I the course was severe: infant death after several months of intensive care **[summary-level]**.
  - In Family II the course was more protracted, with pneumothoraces during childhood.
  - Improvement of the skin with age was absent in PII:2. The authors note that improvement over time is seen in *ATP6V1A* disease **[summary-level]**.
- **Staging, remission, critical periods:** None defined. The neonatal and infant cardiopulmonary period appears to be the period of highest risk (inferred).

---

## 9. Inheritance and population

- **Inheritance:** Autosomal recessive (HP:0000007).
- **Penetrance:** Appears complete in homozygotes; the numbers are very small.
- **Expressivity:** Variable, even within a family. For example, PII:1 had cardiac anomalies but PII:2 did not.
- **Anticipation, germline mosaicism:** Not reported or not applicable.
- **Epidemiology:** Prevalence is unknown and the disease is ultra-rare. About 4 published individuals (2 families) in PMID 28065471, plus the families in PMID 27023906; HPO denominators reach 6 individuals.
- **Populations:** Iranian, Kuwaiti and (from the cohort affiliation) Saudi/Middle Eastern families. All genotypes are homozygous, which suggests consanguinity or autozygosity. Consanguinity was not explicitly verified here.
- **Founder effects and carrier frequency:** Unknown.
- **Sex:** Both sexes are affected (3 female, 1 male in PMID 28065471).

---

## 10. Diagnostics

- **Clinical suspicion:** Congenital cutis laxa together with progeroid, triangular facies, entropion, hypotonia and cardiopulmonary involvement (pneumothorax, cardiomyopathy, aortic dilation).
- **Biochemical tests:**
  - Serum transferrin isoelectric focusing (NCIT:C16758, Isoelectric Focusing) shows a type II pattern: decreased tetrasialo- and increased di-/trisialotransferrin **[summary-level]**.
  - Transferrin mass spectrometry shows loss of one sialic acid (abnormal in Family II).
  - ApoCIII isoelectric focusing can assess O-glycosylation. Results are uncertain (reportedly normal in PII:1 **[summary-level]**).
- **Cellular tests (research use):**
  - Fibroblast brefeldin A Golgi-disassembly or retrograde transport assay: the number of cells retaining Golgi remnants was 2–3 times higher than in controls **[summary-level]**.
  - Golgi TEM; ICAM-1 staining (reduced in PI:1); complexome profiling.
- **Skin biopsy and TEM:** Reduced or near-absent, fragmented elastic fibres; loosely packed collagen of variable diameter; large vacuolar structures in PI:1 (PMID 28065471; details **[summary-level]**).
- **Imaging and functional tests:** Echocardiography (NCIT:C16525, Echocardiography Test) to assess hypertrophy, valve disease, septal defects and aortic dilation; ECG (right bundle branch block); chest imaging for pneumothorax; hip and spine radiographs; brain MRI (abnormal in 1 of the individuals assessed).
- **Genetic testing:**
  - Whole exome sequencing (NCIT:C101295, Whole Exome Sequencing) was how both families were solved. In Families I and III, targeted NGS of known cutis laxa genes was negative first (Methods, verbatim).
  - Testing should use a cutis laxa / CDG panel that includes *ATP6V1E1*, *ATP6V1A*, *ATP6V0A2* and *ATP6AP1*, or exome/genome sequencing. Sanger sequencing is used for cascade testing.
  - CMA, karyotype, FISH, mtDNA testing and repeat expansion testing are not indicated.
- **Differential diagnosis:**
  - ARCL2A (*ATP6V0A2*): cardiopulmonary involvement is rare; neurological involvement is variable.
  - ARCL2D (*ATP6V1A*): severe progeroid form with hypotonia (PMID 33320377).
  - ATP6AP1-CDG (PMID 29192153).
  - ARCL1 (*FBLN5*, *EFEMP2*, *LTBP4*).
  - *PYCR1* / *ALDH18A1* (ARCL2B / ARCL3).
  - Gerodermia osteodysplastica (*GORAB*).
  - Marfan syndrome (Marfanoid habitus and aortic dilation).
- **Screening:** No newborn screening exists. Carrier, cascade and prenatal or preimplantation testing are possible once familial variants are known.

---

## 11. Outcome and prognosis

- **Mortality:** In Family I, the infant PI:1 died after several months of intensive care, with hypertrophic cardiomyopathy and aortic dilation. The affected sibling pregnancy (PI:2) was terminated at 21 weeks because of cardiac anomalies **[summary-level]**. The Family II siblings were alive at 9–10 years.
- The authors highlight "potentially life-threatening cardiopulmonary complications" **[summary-level]**.
- **Survival statistics:** No survival rates or life-expectancy data exist.
- **Morbidity:** Recurrent or bilateral pneumothorax, cardiac disease, hypotonia, skeletal deformity (kyphoscoliosis, hip dysplasia), entropion and hernias.
- **Prognostic factors:** Early-onset cardiomyopathy or aortic involvement appears to predict a poor outcome (inferred from n=1–2). No biomarkers are known.

---

## 12. Treatment

No disease-specific or disease-modifying therapy exists, and no clinical trials were found. Management is supportive and extrapolated from general cutis laxa care rather than from ARCL2C-specific literature:

- **Cardiology:** Echocardiographic surveillance (NCIT:C16525, Echocardiography Test) and management of cardiomyopathy and aortic dilation.
- **Respiratory:** Management of pneumothorax.
- **Surgery:** Hernia repair, orthopaedic care for hips and spine, eyelid surgery for entropion, and possibly reconstructive skin surgery. No NCIT ID was confirmed for "plastic surgical procedure"; the closest retrieved term was NCIT:C157969 "Reconstructive Plastic Surgery".
- **Rehabilitation:** Physiotherapy for hypotonia.
- **Counseling:** Genetic counseling (NCIT:C15240, Genetic Counseling).
- **Preclinical:** In zebrafish *atp6v1e1b* mutants, ferric ammonium citrate did not improve survival (PMID 34143769). Fumonisin B1, HPA-12, nicotinic acid and Krebs-cycle metabolites reportedly did not rescue survival either **[summary-level, verify]**.
- **Gene, cell and RNA therapies; pharmacogenomics:** None.

---

## 13. Prevention

- **Primary prevention:** Genetic counseling for carrier couples (25% recurrence risk per pregnancy); prenatal diagnosis or PGT for known familial variants; carrier testing of relatives, which is especially relevant in consanguineous families.
- **Secondary prevention:** Early echocardiography and fetal ultrasound. PI:2 was detected by fetal cardiac anomaly plus increased nuchal thickness.
- **Tertiary prevention:** Cardiopulmonary surveillance. Avoiding activities that raise intrathoracic pressure is a general cutis laxa recommendation that is not ARCL2C-specific.
- **Immunization, public health and environmental measures:** Not applicable.

---

## 14. Other species and natural disease

- **Natural disease:** No naturally occurring *ATP6V1E1*-related cutis laxa was found in animals. OMIA was not searched successfully.
- **Orthologs:** Zebrafish (NCBITaxon:7955, *Danio rerio*) has two paralogs, *atp6v1e1a* and *atp6v1e1b*; disease modelling relies on *atp6v1e1b* (PMID 34143769). Mouse (NCBITaxon:10090, *Mus musculus*) *Atp6v1e1* exists; its NCBI Gene ID was not retrieved.
- **Conservation:** The V-ATPase subunit is highly conserved. Structural modelling in PMID 28065471 used the yeast V-ATPase structure (PDB 3J9T).
- **Zoonotic potential:** Not applicable.

---

## 15. Model organisms

**Zebrafish** (Pottie et al., *PLoS Genet* 2021;17(6):e1009603, PMID 34143769; the authors report that "loss of atp6v1e1b in zebrafish leads to early mortality").

- **Alleles:**
  - *atp6v1e1b^cmg78^*: an exon 5 indel causing nonsense-mediated decay (NMD).
  - *atp6v1e1b^hi577aTg^*: a retroviral 5′UTR insertion with residual protein.
  - *atp6v1e1a* exon 2 deletion: homozygotes are viable and normal, so this paralog serves as a control.
- **Phenotypes that match human disease:**
  - Early death: mutants fail to hatch and die at 3–5 dpf, or 8 dpf if manually dechorionated.
  - Craniofacial dysmorphism: maxillary and mandibular hypoplasia, shortened Meckel's cartilage and ceratohyal.
  - Hypotonia: impaired touch-evoked escape response.
  - Vascular and cardiac disease: dilated proximal ventral aorta, constricted aortic arches, and reduced stroke volume and cardiac output "indicative of cardiomyopathy".
  - Skin: epidermal detachment, disorganised collagen, folded basement membrane.
  - N-glycosylation defects.
- **Mechanistic findings:**
  - Reduced *col1a1a*, *col1a2* and *elnb* expression.
  - Fewer or dilated Golgi stacks.
  - Endolysosomal marker changes and reduced acidification.
  - mTOR/S6K, AMPK and Wnt pathway changes; downregulated HIF-1α targets.
  - Mitochondrial respiration defects and lipidome changes **[summary-level]**.
- **Limitations:** Larval lethality prevents study of the skin and elastic fibres at mature stages. Teleost elastin genes are duplicated. The model has paralog redundancy (only *e1b* is essential).

**Cellular models:** Patient dermal fibroblasts were used for complexome profiling, the brefeldin A assay, TEM and ICAM-1 staining (PMID 28065471).

**Mouse, iPSC and organoid models:** None specific to ARCL2C were found. The MGI/IMPC knockout status of *Atp6v1e1* was not retrieved.

---

## Key references

- Van Damme T, et al. Mutations in ATP6V1E1 or ATP6V1A cause autosomal-recessive cutis laxa. *Am J Hum Genet* 2017;100:216–227. PMID 28065471; PMC5294668. Correction: *Am J Hum Genet* 2020;107(2):374, PMID 32763190 (not read). https://pubmed.ncbi.nlm.nih.gov/28065471/
- Alazami AM, et al. Expanding the clinical and genetic heterogeneity of hereditary disorders of connective tissue. *Hum Genet* 2016;135:525–540. PMID 27023906.
- Pottie L, et al. Loss of zebrafish atp6v1e1b, a vacuolar ATPase subunit, results in ARCL 2C phenotypes. *PLoS Genet* 2021;17:e1009603. PMID 34143769. https://journals.plos.org/plosgenetics/article?id=10.1371/journal.pgen.1009603
- Beyens A, et al. Clinical and molecular delineation of cutis laxa syndromes. *Adv Exp Med Biol* 2021;1348:273–309. PMID 34807425 (content not read).
- Jaeken J, Péanne R. What is new in CDG? *J Inherit Metab Dis* 2017;40:569–586. PMID 28484880.
- ATP6V1A-related metabolic cutis laxa. *J Inherit Metab Dis* 2021;44:972–986. PMID 33320377; PMC8638669 (used for differential diagnosis).
- ATP6AP1-CDG and metabolic cutis laxa. *Eur J Hum Genet* 2018;26:618–621. PMID 29192153; PMC5945621.
- HPO annotations for OMIM:617402: https://ontology.jax.org/api/network/annotation/OMIM:617402
- MONDO/NORD record: https://rarediseases.org/mondo-disease/autosomal-recessive-cutis-laxa-type-2c
- HGNC: https://rest.genenames.org/fetch/symbol/ATP6V1E1

**Gaps to close before curation:**
- Verify the **[summary-level]** items (death details, transferrin mass spectrometry, TEM detail, complexome numbers) against the PDF or supplement of PMID 28065471 and its 2020 correction.
- Get the full text of PMID 27023906 for the Alazami family's variant and clinical details.
- Retrieve the Orphanet code and ICD codes, and ClinVar and gnomAD data for the two variants.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 15 |
| Resolved | 15 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 8 |
| Quoted claims found in source | 7 |
| Quoted claims **not** found in source | 1 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 15 |
| On topic | 8 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:39402511` *(abstract only)*: "CECR2, SLC25A18 and ATP6V1E1"
  - Text part not found as substring: 'CECR2, SLC25A18 and ATP6V1E1' (note: only abstract available for PMID:39402511, full text may contain this excerpt)

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.1016/j.ajhg.2016.12.010`: "mild to severe cutis laxa, dysmorphic facial features, and cardiopulmonary involvement"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 86 |
| Resolved | 84 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 48 |
| Terms named correctly | 48 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:617402` (7 mentions)

84 of 86 terms resolved to a current term; the rest could not be looked up either way.