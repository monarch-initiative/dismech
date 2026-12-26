---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-25T18:31:28.887800'
end_time: '2026-12-25T18:34:49.929922'
duration_seconds: 201.04
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: COL5A1-Related Multifocal Fibromuscular Dysplasia
  mondo_id: MONDO:0859151
  category: Genetic
  causal_genes: COL5A1
  omim_id: OMIM:619329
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
  - claude-opus-5-5
  web_search_requests: 8
  num_turns: 16
  total_cost_usd: 0.9355882600000002
  session_id: 4ff12720-93fb-4028-b48e-2cd1c19821ad
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  - Write
  tool_calls: 86
  retrieval_calls: 83
  assistant_text_blocks: 2
citation_count: 14
reference_validation:
  total_references: 12
  verified: 12
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 5
  quotes_valid: 4
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:35234813
  relevance_assessed: 12
  on_topic: 7
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 53
  verified: 51
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 37
  labels_matching: 34
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: UBERON:0002522
    reported_labels:
    - Defective extracellular matrix in the arterial tunica media
    - Tissue:** tunica media
    ontology_label: tunica media
  labels_variant: 2
  not_configured: 1
  not_configured_terms:
  - MGI:3687258
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** COL5A1-Related Multifocal Fibromuscular Dysplasia
- **MONDO ID:** MONDO:0859151 (if available)
- **Causal gene(s):** COL5A1
- **OMIM:** OMIM:619329
- **Synonyms:** not recorded
- **Category:** Genetic

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **COL5A1-Related Multifocal Fibromuscular Dysplasia** covering all of the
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

Gathered the main paper (Richer 2020), the MedGen/KEGG/UniProt entries, and the ontology IDs. Now running a few searches for follow-up studies, FMD clinical context and mouse models.

**COL5A1-Related Multifocal Fibromuscular Dysplasia (MONDO:0859151; OMIM #619329): Research Report**

**How I scoped this:** The disease is the one identified by MONDO:0859151 and OMIM #619329, labelled "fibromuscular dysplasia, multifocal" (FMDMF). Its causal gene is **COL5A1**, HGNC:2209 (collagen type V alpha 1 chain), at 9q34.3. As a monogenic entity it rests almost entirely on one study: Richer et al. 2020, *Arterioscler Thromb Vasc Biol* 40:2686–2699, PMID 32938213. Where the template asks about FMD in general (prevalence, the consensus diagnostic rules, GWAS loci), I say clearly that the data are for all FMD and not for the COL5A1 form.

**Research limits:**
- Direct PubMed queries were blocked in this environment. Evidence came from web search plus page fetches of PMC7953329, MedGen, KEGG, UniProt/ExPASy and the EBI OLS ontology API.
- The OMIM entry itself (the mirror) could not be fetched. OMIM wording is cited through MedGen, which reproduces OMIM's definition.
- Verbatim quotes from the Richer abstract were capped at about 125 characters by the fetch tool, so most content is paraphrased.

---

## 1. Disease Information

**Overview.** MedGen reproduces OMIM's definition: *"Multifocal fibromuscular dysplasia (FMDMF) is characterized histologically by medial fibroplasia and angiographically by multiple arterial stenoses with intervening mural dilations. Arterial tortuosity, macroaneurysms, dissections, and rupture may occur (summary by Richer et al., 2020)."* (MedGen C5543412; [mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/medgen/C5543412/index.html)).

KEGG describes it as "one form of dysplasia-associated arterial disease… A mutation in the COL5A1 gene, encoding collagen type V alpha 1 chain, has been reported in patients with FMDMF" ([KEGG H02719](https://www.kegg.jp/entry/H02719)).

**Identifiers**

| System | ID |
|---|---|
| MONDO | MONDO:0859151 (fibromuscular dysplasia, multifocal). Parent concept: MONDO:0006761 (fibromuscular dysplasia) |
| OMIM | #619329 (phenotype); *120215 (COL5A1 gene) |
| MedGen / UMLS | UID 1778238 / C5543412 |
| KEGG DISEASE | H02719 |
| ICD-11 | BD41.Y, per KEGG |
| Orphanet | No gene-specific entry found |
| MeSH | No gene-specific entry found |
| Gene | COL5A1, HGNC:2209; NCBI Gene 1289; UniProt P20908 |

**Synonyms.** "Fibromuscular dysplasia, multifocal"; FMDMF; "COL5A1-related multifocal FMD". The source study also calls the phenotype a COL5A1-associated "dysplasia-associated arterial disease (DAAD)" (PMID 32938213).

**Evidence base.** The disease is defined from individual patient case reports: four probands and one family. Supporting evidence comes from a cohort association analysis (264 mFMD exomes). There is no registry or EHR-scale data.

## 2. Etiology

**Causal factors.**
- The defining variant is heterozygous germline **COL5A1 NM_000093.3:c.1540G>A, p.(Gly514Ser)**, found in four unrelated probands with "aneurysms, dissections, tortuosity, and mFMD" in multiple arteries (PMID 32938213; [PMC7953329](https://pmc.ncbi.nlm.nih.gov/articles/PMC7953329)).
- The authors call it "the first recurring variant recognized to be associated with arterial dissections and mFMD".

**Genetic risk factors and modifiers.**
- In 264 mFMD patients, p.Gly514Ser plus six other rare, in-silico-deleterious COL5A1 missense variants were found in 7/264 (2.7%) and were associated with arterial dissection (86% vs 34%, p=0.005). The authors suggest these rarer variants "may act as disease modifiers" (PMID 32938213).
- **Polygenic background (all FMD, not COL5A1-specific):**
  - A GWAS meta-analysis of 1,556 FMD cases and 7,100 controls found loci at PHACTR1, LRP1, ATP2B1 and LIMA1, plus SLC24A3 from a transcriptome-wide analysis. SNP-based heritability was about 0.43 (Georges et al. 2021, PMID 34654805; [PMC8521585](https://pmc.ncbi.nlm.nih.gov/articles/PMC8521585)).
  - PHACTR1 rs9349379 had been reported earlier ([PMC5085032](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5085032/)).
  - Whether these common variants modify COL5A1 penetrance has not been studied.
- **Co-occurring variants in the probands:** FBN1 p.(Leu1405Arg) in proband 2, judged likely benign, and heterozygous TNXB p.(Tyr2258*) in proband 4 (PMC7953329).

**Environmental and demographic risk factors.**
- No environmental cause is documented for the COL5A1 form.
- In general FMD, about 83–91% of patients are female across US and European registries ([PMC8521585](https://pmc.ncbi.nlm.nih.gov/articles/PMC8521585)).
- The authors note hypothetical dissection risk from fluoroquinolones and calcium-channel blockers that "deserve note"; this is not shown.

**Protective factors and gene–environment interactions.** No data.

## 3. Phenotypes

Frequencies come from the four probands in PMID 32938213 (Tables 1a/1b) unless stated.

| Phenotype | Frequency | Onset / course | HPO |
|---|---|---|---|
| Fibromuscular dysplasia (multifocal "string of beads") | 3/4 probands (all 3 women; the man had none) | Adult; found in the 40s–60s | HP:0005313 (Arterial fibromuscular dysplasia) |
| Arterial tortuosity (cervical/intracranial ICA, CCA, vertebral) | 4/4 | Adult; most penetrant vascular sign | HP:0005116 (Arterial tortuosity) |
| Arterial dissection (iliac, celiac, ICA, coronary) | 3/4 had iliac dissection; 86% of the 7 cohort carriers | Acute events in adulthood | HP:0005294 (Arterial dissection); HP:0012158 (Carotid artery dissection); HP:0006702 (Coronary artery dissection) |
| Aneurysm (iliac, celiac, splenic, pulmonary artery, intracranial ICA) | 3–4/4 | Adult; 2 needed surgery | HP:0002617 (Vascular dilatation); HP:0004944 (Dilatation of the cerebral artery) |
| Renal artery FMD / stenosis | 2/4 | Adult | HP:0001920 (Renal artery stenosis) |
| Hypertension | 2/4; 71% of cohort carriers | Adult | HP:0000822 (Hypertension) |
| Migraine / headache | 3/4 | Adult | HP:0002315 (Headache) |
| Stroke (from carotid FMD and dissecting aneurysm) | Described in at least 1 proband | Acute | HP:0001297 (Stroke) |
| Myocardial infarction from spontaneous coronary artery dissection | At least 1 proband | Acute | HP:0006702 (Coronary artery dissection) |
| Joint hypermobility / subluxation (Beighton 2–9/9) | Variable; 5/9 in proband 2; 9/9 in a relative | Lifelong | HP:0001382 (Joint hypermobility) |
| Atrophic scars, wound dehiscence | 2/4 | Lifelong | HP:0001075 (Atrophic scars) |
| Hyperextensible, soft or doughy skin | 1/4 (proband 1, meets cEDS criteria) | Lifelong | HP:0000974 (Hyperextensible skin) |
| Easy bruising, translucent skin | 1/4 | Lifelong | HP:0000978 (Bruising susceptibility) |
| Pes planus, pectus excavatum, scoliosis, high palate, downslanted palpebral fissures, blue sclerae (in a relative) | Isolated cases | — | HPO lists only Pes planus, FMD and Pulmonary artery aneurysm for FMDMF ([MedGen](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/medgen/C5543412/index.html)) |

Presentations listed in the paper were:
- stroke from carotid FMD with dissecting aneurysm;
- acute leg and hip pain from a ruptured iliac dissecting aneurysm;
- myocardial infarction from SCAD;
- an incidental pulmonary artery aneurysm in a patient with hypertension on three drugs (PMC7953329).

**Quality of life.** No QoL data exist for this entity.

## 4. Genetic / Molecular Information

- **Gene:** COL5A1, HGNC:2209; OMIM *120215. It encodes the α1(V) chain of type V collagen (UniProt P20908, 1,838 aa). COL5A1 is also the main gene for classic EDS (MONDO:0007522, Ehlers-Danlos syndrome, classic type).
- **Defining variant:** c.1540G>A, p.(Gly514Ser).
  - Location: exon 12; GRCh37 chr9:137642433; dbSNP rs878853652; ClinVar Variation ID 236997.
  - Protein context: it removes "the penultimate glycine of the first triple helical repeat within the protein's interrupted collagenous region".
  - Population frequency: absent from gnomAD (n=125,748); 2 carriers in TOPMed.
  - In silico: CADD 32; all major predictors call it deleterious; COL5A1 pLI = 1.0.
  - Classification: **Likely pathogenic** (ACGS 2020/ACMG criteria PS4, PM1, PM2, PP3) (PMC7953329). UniProt lists it as VAR_085831, "In FMDMF", LP/P ([ExPASy](https://web.expasy.org/variant_pages/VAR_085831.html)).
- **Other rare variants in the mFMD cohort** (all classed VUS in Table 2):

| Variant | Exon / domain | gnomAD AF | CADD |
|---|---|---|---|
| p.Ala114Asp (c.341C>A) | 3, N-propeptide | 5.8e-4 | 34 |
| p.Gln123Glu (c.367C>G) | 3, N-propeptide | 2.1e-4 | — |
| p.Pro435Ala (c.1304C>T) | 8 | — | — |
| p.Arg611Trp (c.1831C>T) | 17, helix | 7.3e-5 | 35 |
| p.Pro1164Leu (c.3491C>T) | 44, helix | — | — |
| p.Pro1400Ser (c.4198C>T) | 54, helix | 1.1e-5 | — |

  ClinVar has some likely-benign submissions for several of these, notably c.341C>A (PMC7953329).
- **Origin:** germline, heterozygous.
- **Founder effect:** the four probands share a 160.1 kb haplotype carrying the variant (European, haplotype frequency about 0.4–0.7%; binomial P=1.77×10⁻⁸), with no close relatedness, which "supports the existence of a common founder" (PMID 32938213).
- **Functional consequence:** not determined experimentally. Because the variant is a glycine substitution in a collagenous Gly-X-Y region, a structural or dominant-negative effect is *inferred*. This contrasts with the haploinsufficiency that causes classic EDS. Medial COL5A1 immunostaining was decreased.
- **Epigenetics and chromosomal abnormalities:** none reported.

## 5. Environmental Information

No toxic, occupational, lifestyle or infectious causes are reported. The authors advise avoiding contact sports and controlling blood pressure closely, by analogy with vascular EDS (PMC7953329). Not applicable: infectious agents.

## 6. Mechanism / Pathophysiology

**Causal chain** (mostly inferred; the human histology is the only direct evidence):

1. Heterozygous COL5A1 p.Gly514Ser disrupts the Gly-X-Y repeat in the α1(V) collagenous region. This is predicted to destabilise the type V collagen trimer (GO:0005588, collagen type V trimer). *Inferred from in silico modelling: the residue moves "from a buried position… to an exposed region".*
2. Abnormal type V collagen, which regulates heterotypic type I/V fibril assembly, leads to altered collagen fibril organisation (GO:0030199). *Partly demonstrated: skin TEM showed "modestly larger collagen fibril diameters"; medial COL5A1 staining was reduced.*
3. Defective extracellular matrix in the arterial tunica media (UBERON:0002522) results in lower wall tensile strength. *Inferred, by analogy with the Col5a1+/− mouse, which has reduced aortic stiffness and breaking strength (MGI; Wenstrup et al. 2006, PMID 16492673, reported via secondary sources).*
4. The mechanically weak wall, under haemodynamic stretch, leads to maladaptive fibrotic remodelling by vascular smooth muscle cells. *This is a hypothesis stated by the authors.*
5. The remodelling shows up histologically as medial fibroplasia: "multifocally and irregularly increased medial collagen, smooth muscle cell disorganization and elastin fragmentation". There was no cystic medial degeneration or medial necrosis. *Demonstrated in iliac and ICA specimens, n=2.*
6. The pathway then branches:
   - **6a.** Alternating fibroplasia and mural dilatation produce multifocal stenoses (FMD beading). Renal artery involvement leads to hypertension, and cervical involvement leads to headache and stroke.
   - **6b.** A fragile wall leads to dissection and aneurysm (iliac, celiac, carotid, coronary), with rupture, ischaemia, stroke or MI.
   - **6c.** Tortuosity arises from altered wall mechanics.
7. **TGF-β signalling:** medial pSMAD2 was "minimally increased or equivalent", so there was no clear activation of the transforming growth factor beta receptor signaling pathway (GO:0007179) in end-stage tissue. This argues against a Loeys-Dietz-like mechanism.

**Cell types:**
- CL:0000359 (vascular associated smooth muscle cell) is the main cell affected.
- CL:0000057 (fibroblast) matters for skin features.

**GO processes:** GO:0030198 (extracellular matrix organization); GO:0005201 (extracellular matrix structural constituent).

**Omics:** No transcriptomic, proteomic, metabolomic or single-cell data exist for this entity.

## 7. Anatomical Structures Affected

- **Primary site:** medium-sized muscular arteries (UBERON:0001637, artery), specifically:
  - UBERON:0001532 (internal carotid artery)
  - UBERON:0001535 (vertebral artery)
  - UBERON:0001184 (renal artery)
  - UBERON:0005609 (iliac artery)
  - UBERON:0005616 (mesenteric artery); celiac and splenic arteries are also involved
  - UBERON:0001621 (coronary artery)
  - pulmonary artery
- **Aorta (UBERON:0000947):** aortic root z-scores ranged from −1.64 to 1.98, i.e. not dilated.
- **Tissue:** tunica media (UBERON:0002522). Skin and joints are involved in some patients.
- **Subcellular:** extracellular matrix; collagen type V trimer (GO:0005588).
- **Laterality:** multifocal and multi-territory; bilateral involvement is common (PMC7953329).
- **Secondary organs:** brain (stroke), heart (MI), kidney (renovascular hypertension).

## 8. Temporal Development

- **Onset:** adult. Vascular events were reported in the fourth and fifth decades, or "over 40 years" (PMC7953329). Connective-tissue features such as hypermobility can be present from youth; one daughter, aged 24, had tortuosity.
- **Pattern:** vascular disease develops insidiously, often found incidentally, punctuated by acute events (dissection, rupture).
- **Progression and stages:** there are no natural-history data. The authors suggest that vascular penetrance is best judged in middle age.
- **Remission:** not described.

## 9. Inheritance and Population

- **Inheritance:** autosomal dominant (HP:0000006, Autosomal dominant inheritance), per OMIM via MedGen and KEGG.
- **Penetrance and expressivity:** in Family 1, segregation "suggested complete penetrance for a phenotype overlapping with cEDS but incomplete penetrance of vascular phenotype". Cerebrocervical tortuosity was "more complete". Expressivity is variable: the proband's nephew had a Beighton score of 8/9 with no vascular disease (PMC7953329).
- **Anticipation, germline mosaicism, consanguinity, carrier frequency:** none reported or not applicable.
- **Founder effect:** a shared European haplotype; the probands were of central European ancestry.
- **Prevalence:** unknown. As a rough upper bound, rare deleterious COL5A1 variants were found in about 2.7% of a US mFMD cohort. For context, angiographic FMD in kidney-donor cohorts is about 3–6% ([PMC5085032](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5085032/); [PMC8521585](https://pmc.ncbi.nlm.nih.gov/articles/PMC8521585)).
- **Sex ratio:**
  - Probands: 3 women, 1 man.
  - Cohort: 97.3% female.
  - General FMD: 83–91% female.

## 10. Diagnostics

**Imaging.**
- FMD requires "at least one focal or multifocal arterial lesion" on imaging. Aneurysm, dissection or tortuosity alone is not sufficient (First International FMD Consensus, Gornik et al. 2019, PMID 30648921; J Hypertens version PMID 30640867).
- Modalities: CT angiography (NCIT:C202408), MR angiography (NCIT:C190557), catheter angiography, and duplex ultrasound.
- Imaging should cover the whole vascular tree, head to pelvis, because involvement is multi-territorial.

**Histopathology.** Medial fibroplasia, SMC disarray, elastin fragmentation, reduced medial COL5A1 staining, and no cystic medial degeneration (PMC7953329).

**Genetic testing.** The authors recommend considering COL5A1 testing:
- in patients with a vEDS phenotype and no COL3A1 variant;
- in patients with DAAD featuring cervical tortuosity plus FMD and aneurysm or dissection in other vascular beds, especially iliac and mesenteric (PMID 32938213).

Practical approach:
- Use a connective-tissue/aortopathy panel (COL3A1, COL5A1, COL5A2, FBN1, TGFBR1/2, SMAD3, ACTA2, etc.) or exome sequencing. In the cohort, carriers were screened negative for COL3A1, COL5A2, ACTA2, FBN1, TGFBR1/2, TGFB2/3, SMAD2/3/4/6, PRKG1 and LOX.
- CMA, karyotype, FISH, mtDNA and repeat-expansion testing are not relevant.

**Biomarkers and omics diagnostics.** None.

**Differential diagnosis:**
- vascular EDS (MONDO:0017314)
- classic EDS (MONDO:0007522)
- Loeys-Dietz syndrome (MONDO:0018954)
- Marfan syndrome (MONDO:0007947)
- sporadic or polygenic FMD
- SCAD from other collagen variants

Rare disruptive collagen-gene variants, including COL5A1, are enriched in SCAD (Zhao et al. 2022, *JAMA Cardiol*, PMID 35234813; [PMC8892371](https://pmc.ncbi.nlm.nih.gov/articles/PMC8892371)).

**Screening.** Cascade testing of relatives is implied by the dominant inheritance. The authors suggest FMD imaging at least once after age 40 in carriers.

## 11. Outcome / Prognosis

- **Survival, mortality and QoL:** no data.
- **Morbidity:** stroke, MI from SCAD, ruptured iliac dissecting aneurysm, and surgical repair (2/4 probands). Vascular friability was seen during surgery (PMC7953329).
- **Prognostic factors:** "No current clinical means to identify FMD patients at risk of dissection." Carrying a rare COL5A1 variant predicted more dissections and more dissected arterial territories (2.0 vs 0.51; p=0.016) and visceral dissection (42.9% vs 3.5%) (PMID 32938213).

## 12. Treatment

There are no trials specific to this disease. Management is extrapolated:
- **Surveillance and precautions:** "similar to those for vEDS". This means baseline and periodic arterial imaging, strict blood pressure control, careful pregnancy counselling, avoiding contact sports, and vEDS-style surgical precautions (PMC7953329).
- **Drugs:** the role of antiplatelet therapy, beta-blockers and ARBs "require study" (PMC7953329).
  - Candidate terms: NCIT:C1327 (Antiplatelet Agent); NCIT:C287 (Aspirin) / CHEBI:15365 (acetylsalicylic acid); NCIT:C270 (Antihypertensive Agent); NCIT:C29576 (Beta-Adrenergic Antagonist).
  - Celiprolol (NCIT:C79558; CHEBI:748072) is used in vEDS, but I found no data for COL5A1-FMD.
- **General FMD consensus:** antiplatelet therapy for most patients; antihypertensive therapy; percutaneous transluminal angioplasty (NCIT:C217465) without stenting for renal FMD with hypertension; repair of aneurysms or dissections (PMID 30648921). Endovascular or open surgery in COL5A1 carriers carries a theoretical extra risk because the tissue is fragile.
- **Genetic counselling:** NCIT:C15240 (Genetic Counseling).
- **Gene, cell or RNA therapies and trials:** none.
- **Pharmacogenomics:** none.

## 13. Prevention

- **Primary prevention:** none possible apart from reproductive options (prenatal or preimplantation testing for a known familial variant). This is theoretical; no guidance specific to this entity exists.
- **Secondary prevention:** cascade genetic testing of relatives, and whole-body arterial imaging of carriers at least once after 40.
- **Tertiary prevention:** blood pressure control, avoiding contact sports, teaching patients the symptoms of dissection, and avoiding unnecessary invasive procedures (PMC7953329).
- Immunisation and public-health measures are not applicable.

## 14. Other Species / Natural Disease

- No naturally occurring COL5A1-FMD has been reported in animals; no OMIA entry was found.
- The Gly514 sequence context is identical in human, mouse and rat ([ExPASy VAR_085831](https://web.expasy.org/variant_pages/VAR_085831.html)).
- Species: NCBITaxon:9606 (Homo sapiens); NCBITaxon:10090 (Mus musculus).

## 15. Model Organisms

- **No knock-in model of p.Gly514Ser exists.** The authors state: "As there is no existing in vivo animal model of FMD, new genetic models would be required" (PMC7953329).
- **Col5a1+/− (Col5a1+/Neo) mouse** (Wenstrup et al. 2006, *J Biol Chem* 281(18), PMID 16492673):
  - Design: targeted inactivation causing about a 50% reduction in Col5a1 mRNA and collagen V.
  - Phenotype: models classic EDS, with hyperextensible, weak skin and disrupted fibril assembly.
  - Aorta: decreased stiffness and breaking strength in ascending and descending aortas at 12 weeks (MGI allele record [MGI:3687258](https://www.informatics.jax.org/allele/genoview/MGI:3687258); [PMC9017971](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9017971/)).
  - Haploinsufficient Col5a1 and Col3a1 mice showed higher arterial dissection risk, "especially pronounced in females" (PMID 35234813).
  - **Limitations:** it models haploinsufficiency, not a glycine missense change, and medial fibroplasia or beading has not been reported.
- **Col5a2+/− mice:** reduced aortic tensile strength and increased compliance ([PMC4483463](https://pmc.ncbi.nlm.nih.gov/articles/PMC4483463)).
- **Other systems:** no zebrafish, iPSC or organoid models were found. Patient fibroblast studies have not been reported.

---

### Main evidence gaps
- The disease is defined by n=4 probands and n=7 cohort carriers, so its statistics are fragile.
- There are no functional studies of p.Gly514Ser.
- There are no natural-history, prevalence or treatment data.
- The OMIM clinical synopsis was not directly verified.
- No HPO terms were found for vertebral artery dissection, spontaneous coronary artery dissection or a generic "aneurysm". HP:0006702 (Coronary artery dissection) and HP:0002617 (Vascular dilatation) are the closest available.

**Sources:**
- [Richer et al. 2020, PMID 32938213](https://pubmed.ncbi.nlm.nih.gov/32938213/) / [PMC7953329](https://pmc.ncbi.nlm.nih.gov/articles/PMC7953329)
- [MedGen C5543412 mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/medgen/C5543412/index.html)
- [KEGG H02719](https://www.kegg.jp/entry/H02719)
- [ExPASy VAR_085831](https://web.expasy.org/variant_pages/VAR_085831.html)
- [Gornik et al. 2019 FMD consensus, PMID 30648921](https://pubmed.ncbi.nlm.nih.gov/30648921/)
- [Georges et al. 2021 FMD GWAS, PMID 34654805](https://pubmed.ncbi.nlm.nih.gov/34654805/) / [PMC8521585](https://pmc.ncbi.nlm.nih.gov/articles/PMC8521585)
- [PHACTR1 FMD study, PMC5085032](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5085032/)
- [Zhao et al. 2022 SCAD collagen variants, PMC8892371](https://pmc.ncbi.nlm.nih.gov/articles/PMC8892371)
- [MGI:3687258](https://www.informatics.jax.org/allele/genoview/MGI:3687258)
- [PMC9017971](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9017971/)
- [PMC4483463](https://pmc.ncbi.nlm.nih.gov/articles/PMC4483463)
- [Wenstrup 2006 record, PMID 16492673](https://metadb.riken.jp/metadb/db/mgi_rdf/http://rdf.ncbi.nlm.nih.gov/pubmed/16492673)
- EBI OLS4 API, used for the ontology CURIEs

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 12 |
| Resolved | 12 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 5 |
| Quoted claims found in source | 4 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 12 |
| On topic | 7 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:35234813` *(abstract only)*: "especially pronounced in females"
  - Text part not found as substring: 'especially pronounced in females' (note: only abstract available for PMID:35234813, full text may contain this excerpt)

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 53 |
| Resolved | 51 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 37 |
| Terms named correctly | 34 |
| Terms named as a **different** term | 1 |
| Terms whose name is worth a second look | 2 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `UBERON:0002522` (2 mentions) - the report calls it "Defective extracellular matrix in the arterial tunica media", "Tissue:** tunica media"; UBERON calls it **tunica media**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `MONDO:0007522` (2 mentions) - the report calls it "classic EDS"; MONDO calls it **Ehlers-Danlos syndrome, classic type**, and lists "classical EDS" among its other names
- `NCIT:C202408` (1 mention) - the report calls it "Modalities: CT angiography"; NCIT calls it **Computed Tomography Angiography**, and lists "CT ANGIOGRAPHY" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `UBERON:0002522` - called "Defective extracellular matrix in the arterial tunica media", "Tissue:** tunica media"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `MGI:3687258` (5 mentions)