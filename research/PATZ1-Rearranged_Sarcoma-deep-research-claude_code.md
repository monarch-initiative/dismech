---
provider: claude_code
model: claude-haiku-4-5-20251001, claude-opus-5[1m]
cached: false
start_time: '2026-12-29T20:16:54.263178'
end_time: '2026-12-29T20:33:29.568755'
duration_seconds: 995.31
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: PATZ1-Rearranged Sarcoma
  mondo_id: MONDO:0958300
  category: Cancer
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: EWSR1-PATZ1-rearranged sarcoma; round cell sarcoma with EWSR1-PATZ1 gene
    fusion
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
  - claude-haiku-4-5-20251001
  - claude-opus-5[1m]
  web_search_requests: 12
  num_turns: 97
  total_cost_usd: 5.344186999999999
  session_id: 0a621336-4de8-4206-9a16-d5940622df8c
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 96
  retrieval_calls: 94
  assistant_text_blocks: 5
citation_count: 13
reference_validation:
  total_references: 42
  verified: 42
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 35
  quotes_valid: 27
  quotes_unsupported: 8
  unsupported_quote_references:
  - PMID:29186807
  - PMID:38007157
  - PMID:40787192
  - PMID:33012788
  - PMID:43079711
  - PMID:42307276
  relevance_assessed: 42
  on_topic: 27
  off_topic: 1
  off_topic_references:
  - PMID:38956197
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 45
  verified: 42
  not_found: 0
  obsolete: 0
  unverifiable: 2
  confabulation_rate: 0.0
  labels_checked: 19
  labels_matching: 18
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: NCIT:C17563
    reported_labels:
    - FISH, EWSR1 break-apart
    ontology_label: Fluorescence In Situ Hybridization
  not_configured: 1
  not_configured_terms:
  - MGI:1891832
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** PATZ1-Rearranged Sarcoma
- **MONDO ID:** MONDO:0958300 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** EWSR1-PATZ1-rearranged sarcoma; round cell sarcoma with EWSR1-PATZ1 gene fusion
- **Category:** Cancer

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **PATZ1-Rearranged Sarcoma** covering all of the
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

I'll research this systematically. Let me start by loading the web tools and searching the primary literature.

I'll research this now across the primary literature and ontology resources.

PubMed's HTML is blocked; let me use NCBI E-utilities instead.

Europe PMC works for verbatim abstracts. Let me get the full literature landscape.

**Interpretation note:** This report covers the soft-tissue sarcoma entity indexed as MONDO:0958300 — the tumour driven by somatic fusion of **PATZ1** (HGNC:13071) to **EWSR1** (HGNC:3508). It does **not** cover *PATZ1*-fused CNS neuroepithelial/glioneuronal tumours, which share the fusion but are a separate (and in WHO CNS5 still unlisted) entity; those are referenced only where they bear on mechanism or differential diagnosis. Where I could not retrieve a source for a requested item, I say so rather than filling the gap.

---

# PATZ1-Rearranged Sarcoma (MONDO:0958300) — Comprehensive Disease Report

## 1. Disease Information

### Overview

PATZ1-rearranged sarcoma is a very rare soft-tissue malignancy defined by an in-frame somatic gene fusion between **EWSR1** (HGNC:3508, *EWS RNA binding protein 1*, 22q12.2, OMIM 133450, Entrez 2130, ENSG00000182944, UniProt Q01844) and its causal partner **PATZ1** (HGNC:13071, *POZ/BTB and AT hook containing zinc finger 1*, 22q12.2, OMIM 605165, Entrez 23598, ENSG00000100105, UniProt Q9HBE1; previous symbol *ZNF278*; aliases MAZR, ZBTB19, ZSG, RIAZ, PATZ, dJ400N23) ([HGNC REST, PATZ1](https://rest.genenames.org/fetch/symbol/PATZ1); [HGNC REST, EWSR1](https://rest.genenames.org/fetch/symbol/EWSR1)). **PATZ1 is the defining causal gene of this entity**; EWSR1 is the promiscuous 5′ partner it recruits.

Both genes lie on the long arm of chromosome 22 within ~1 Mb of each other, so the fusion arises not by a conventional reciprocal translocation but by a **submicroscopic intrachromosomal rearrangement** — a point of major diagnostic consequence (Section 10).

The tumour shows **polyphenotypic differentiation**: a single neoplasm co-expresses skeletal-muscle, neural/Schwannian, glial and epithelial markers, a combination seen in essentially no other sarcoma. Morphology spans low- to high-grade, round to spindled.

> "Soft tissue sarcomas harboring EWSR1::PATZ1 are a recently recognized entity with variable morphology and a heterogeneous immunohistochemical profile." — Dehner et al., *Mod Pathol* 2024 (PMID 38043789)

> "Unified by a shared gene fusion, EWSR1-PATZ1 sarcomas otherwise appear to exhibit divergent morphology, a polyphenotypic immunoprofile, and variable clinical behavior posing challenges for precise classification." — Bridge et al., *Mod Pathol* 2019 (PMID 31189996)

### Key identifiers

| Resource | Identifier | Label / note |
|---|---|---|
| Mondo | **MONDO:0958300** (round cell sarcoma with EWSR1-PATZ1 gene fusion) | Def.: "A round cell sarcoma with EWSR1-non-ETS fusion that is characterized by the presence of EWSR1-PATZ1 gene fusion." ([OLS4](https://www.ebi.ac.uk/ols4/api/search?q=MONDO:0958300&ontology=mondo)) |
| NCI Thesaurus | **NCIT:C178461** (Round Cell Sarcoma with EWSR1-PATZ1 Gene Fusion) | Def.: "A group of rare round and spindle cell sarcomas characterized by the presence of EWSR1-PATZ1 gene fusion." ([OLS4/NCIT](https://www.ebi.ac.uk/ols4/api/search?q=PATZ1%20sarcoma&ontology=ncit)) |
| Parent category (NCIT) | **NCIT:C178459** (Round Cell Sarcoma with EWSR1-non-ETS Fusion) | "…characterized by the presence of EWSR1 or FUS fusions involving partners unrelated to the ETS gene family." |
| MedGen | UID 1791494 / CUI **C5555053** | Preferred name "Round cell sarcoma with EWSR1-PATZ1 gene fusion"; cross-references MONDO:0958300 ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/1791494)) |
| Causal gene | **HGNC:13071** (PATZ1) | 22q12.2; OMIM 605165 |
| Fusion partner | **HGNC:3508** (EWSR1) | 22q12.2; OMIM 133450 |
| Protein (NCIT) | **NCIT:C97878** (POZ-, AT Hook-, and Zinc Finger-Containing Protein 1); **NCIT:C97877** (PATZ1 wt Allele) | "…(687 aa, ~74 kDa) is encoded by the human PATZ1 gene"; wt allele "located in the vicinity of 22q12.2 and is approximately 20 kb in length" |
| Cytogenetic event (NCIT) | **NCIT:C37251** (t(1;22)(p36.1;q12)) | The karyotype reported in the index case (Mastrangelo 2000) |
| ICD-O | 9366/3 (assigned to the WHO-5 umbrella "round cell sarcoma with EWSR1-non-ETS fusions") | Retrieved only via secondary web sources; **I could not verify this directly against a WHO/ICD-O primary record in this session** |
| OMIM | **No OMIM phenotype MIM entry** — this is a somatic neoplasm, not a Mendelian disease. (Gene MIMs: PATZ1 605165; EWSR1 133450) |
| Orphanet | Not retrieved — orpha.net returned a bot-verification page, so no ORPHA code can be confirmed here |
| ICD-10 / ICD-11 / MeSH | No entity-specific code retrieved. Coding in practice falls under generic soft-tissue sarcoma codes |

### Synonyms

- PATZ1-rearranged sarcoma (WHO 2026, 6th edition term)
- Round cell sarcoma with EWSR1-PATZ1 gene fusion (MONDO/NCIT/MedGen preferred)
- EWSR1-PATZ1 sarcoma; EWSR1::PATZ1 sarcoma (MedGen synonyms)
- EWSR1-PATZ1 fusion sarcoma; EWSR1-PATZ1-rearranged sarcoma ("EPS", used by Michal et al.)
- "Ewing-like sarcoma" (historical/imprecise; PMID 33077252)

### Classification history — a 2026 change that matters

- **WHO 5th edition (2020)**: included within "round cell sarcoma with EWSR1-non-ETS fusions", one of four categories of undifferentiated small round cell sarcoma, alongside Ewing sarcoma, CIC-rearranged sarcoma and BCOR-altered sarcoma (Dehner, Lazar & Chrisinger, *Hum Pathol* 2024, PMID 38280658: "The WHO Classification of Soft Tissue and Bone Tumours currently recognizes four categories of undifferentiated small round cell sarcoma: Ewing sarcoma, round cell sarcoma with EWSR1-non-ETS fusions including NFATc2 and PATZ1, CIC-rearranged sarcoma, and sarcoma with BCOR genetic alterations.").
- **WHO 6th edition (2026)**: the umbrella category was **split**, and PATZ1-rearranged sarcoma was promoted to a standalone entity and **moved out of the round cell sarcoma chapter**:

> "The category round cell sarcomas with EWSR1-non-ETS fusions in the 5th edition has been split into NFATC2-rearranged sarcoma (included in this section) and PATZ1-rearranged sarcoma."
> "PATZ1-rearranged sarcoma was introduced into this section; this tumor was included within round cell sarcomas with EWSR1-non-ETS fusions in the 5th edition."
> "These tumors show more morphologic heterogeneity than round cell sarcomas, with round and spindle cell morphology, co-express myoepithelial and skeletal muscle markers, and are characterized by fusions involving EWSR1 and PATZ1."
> — Hornick et al., *Am J Surg Pathol* 2026;50(12):e48–e64 (PMID 42839882; [PMC13742349](https://pmc.ncbi.nlm.nih.gov/articles/PMC13742349))

PATZ1-rearranged sarcoma now sits in the **soft tissue "Tumours of uncertain differentiation"** chapter. The MONDO label ("round cell sarcoma with EWSR1-PATZ1 gene fusion") therefore reflects WHO-5 nomenclature and is one edition behind current WHO terminology.

### Information provenance

All disease-level content below derives from **aggregated published case series and reviews** (peer-reviewed primary literature) and from **ontology/terminology resources** (MONDO, NCIT, MedGen, HGNC, HPO, UBERON, CL, GO, CHEBI). **No EHR-derived or registry-level individual-patient data exist for this entity** — there is no disease registry, no SEER histology code, and no natural-history cohort. Every clinical number cited is a pooled count from small retrospective series (n = 3 to 17 patients each).

---

## 2. Etiology

### Primary causal factor

A **somatic, acquired, in-frame gene fusion joining EWSR1 to PATZ1**. This is the sole known initiating lesion; it is present in 100% of defining cases. In Michal et al.'s series, "By next-generation sequencing, all cases revealed EWSR1-PATZ1 gene fusion" (PMID 33012788).

The mechanism of fusion formation is unusual. Because *EWSR1* and *PATZ1* are neighbours on 22q12.2, the rearrangement is **intrachromosomal**:

> "We have cloned a novel gene located at 22q12 fused to EWS by a submicroscopic inversion of 22q in a small round cell sarcoma showing a translocation (t(1;22)(p36.1;q12)). … This is the first example of an intra-chromosomal rearrangement of chromosome 22, undetectable by cytogenetics, activating EWS in soft tissue sarcoma."
> — Mastrangelo et al., *Oncogene* 2000;19(33):3799–3804 (PMID 10949935)

In *PATZ1*-fused CNS tumours (the same fusion in a different anatomic context), the generative mechanism has been resolved further as **chromosome 22 chromothripsis** (NCIT:C129355, Chromothripsis):

> "The combined use of CMA and OGM enabled the identification of chromosome 22 chromothripsis in all cases suitable for the analyses, explaining the physical association of PATZ1 to EWSR1 or MN1."
> — Rossi et al., *Mod Pathol* 2024;37(2):100387 (PMID 38007157)

Alhalabi et al. similarly reported "recurrent MN1:PATZ1 or EWSR1:PATZ1 fusions related to (often extensive) copy number variations on chromosome 22, where PATZ1 and the two fusion partners are located" (*Acta Neuropathol* 2021;142:841–857, PMID 34417833). Whether chromothripsis is the generative mechanism in **soft-tissue** PATZ1-rearranged sarcoma specifically has not been demonstrated — this is an extrapolation from the CNS tumours and should be treated as inferred.

### Risk factors

**Genetic risk factors.** None identified.
- No germline predisposition syndrome has been reported in association with this tumour. The two detailed cases in Feldmann et al. were explicitly described as "two young adults (32–35 years old) **without cancer predisposition or risk factors**" (PMID 40575153 — note these were CNS neuroepithelial cases).
- No susceptibility loci, GWAS signals, or modifier genes have been published. I searched for and found **no GWAS Catalog, ClinGen, or PheGenI entries** for this entity.
- The fusion is **somatic only**; it has never been reported as a germline event.

**Environmental risk factors.** None identified. I found **no published study** examining radiation, chemical, occupational, or lifestyle exposure in relation to EWSR1::PATZ1 sarcoma. The literature consists entirely of descriptive case series with no exposure data collected. Age and sex distributions are described in Section 9, but these are descriptive demographics rather than demonstrated risk factors.

**Family history.** No familial clustering reported.

### Protective factors

**Genetic and environmental protective factors: none known.** No protective alleles, dietary factors, or preventive exposures have been studied. Given that the disease is defined by a single stochastic somatic rearrangement in a tumour of fewer than ~50 reported cases worldwide, no epidemiological study with sufficient power to detect protective factors is feasible or has been attempted.

### Gene–environment interactions

**Not applicable / no data.** No GxE studies exist. The disease model is a single sporadic somatic structural variant with no documented exogenous co-factor. No CTD entries linking chemical exposures to PATZ1 rearrangement were identified.

---

## 3. Phenotypes

The clinical phenotype is that of a **deep soft-tissue mass**, with downstream phenotypes determined by site and by whether the tumour metastasises. The disease has essentially no constitutional or syndromic phenotype.

### Primary presenting phenotypes

| Phenotype | HPO suggestion | Type | Frequency / evidence | Onset | Severity | Progression |
|---|---|---|---|---|---|---|
| Soft tissue sarcoma (the tumour itself) | **HP:0030448** (Soft tissue sarcoma); parent **HP:0100242** (Sarcoma); **HP:0002664** (Neoplasm) | Clinical sign / physical manifestation | 100% (definitional) | Childhood to late adulthood (age 5–81 y across reports) | Variable — low, intermediate and high grade all documented | Variable: indolent to rapidly metastatic |
| Abdominal wall mass | **HP:6000171** (Abdominal wall mass) — "An abnormal enlargement or swelling localized to the abdominal wall"; **HP:0031500** (Abdominal mass) | Physical manifestation | 5/9 (56%) in Michal 2021; 7 abdominal-wall cases collected in the Cureus review | Adult-predominant | Mild to moderate at presentation (often painless) | Slow, often long-standing |
| Chest wall / thoracic mass | No HPO term retrieved for "chest wall mass"; anatomically UBERON:0016403 (thoracic wall) | Physical manifestation | 3/9 (33%) in Michal 2021; Bridge 2019 reported "a strong predilection for chest wall primary site" | Any age | Variable | Slow |
| Pulmonary / pleural metastasis | No specific HPO term retrieved (HPO search for "metastatic" returned only HP:0200059, metastatic angiosarcoma — not applicable) | Clinical sign | 4/9 (44%) in Michal 2021 ("Four patients developed multifocal pleural or pulmonary metastasis"); 3/16 (19%) in Dehner 2024 | Months to years after diagnosis; 1 case metastatic at presentation | Severe | Progressive |
| Painless incidentally-discovered mass | — | Clinical presentation | At least 1 well-documented case found incidentally on CT performed for choledocholithiasis (PMID 40787192) | Adult | Mild | Static over years |

**Important caveat on presenting symptoms:** a general statement that patients "typically present with pain or a palpable mass" appeared in secondary web summaries, but I could not trace it to a primary source abstract in this session. What *is* directly sourced is that masses may be entirely asymptomatic and long-standing:

> "Given the long-standing, asymptomatic nature of the mass, the patient was managed with clinical surveillance and remains disease-free for three years post-excision."
> — Haddad et al., *Cureus* 2025;17(8):e89568 (PMID 40787192)

### Laboratory abnormalities

**None characteristic.** No disease-specific blood, urine, or serum biomarker has been described. There is no published LOINC-codable laboratory abnormality for this entity. Diagnosis rests entirely on tissue pathology and molecular testing (Section 10).

### Behavioural phenotypes

**Not applicable.** No DSM/RDoC-relevant phenotypes. (Seizures and headaches reported in the literature relate to *PATZ1*-fused **CNS** tumours, a distinct entity — PMID 40575153.)

### Quality of life

**No published QoL data.** No EQ-5D, SF-36, PROMIS, or disease-specific instrument has been applied to this entity in any retrieved study. Inferred (not measured) QoL impact by phenotype:

- *Localised resectable disease*: QoL impact is dominated by the surgery itself. Thoracoabdominal wall resection can require mesh reconstruction, with associated functional limitation; the literature does not quantify this.
- *Metastatic disease*: Michal's series documents patients alive with pleuropulmonary disease at 18 and 60 months, implying prolonged survivorship with disease burden, but again no instrument-based measurement was performed.
- *Diagnostic odyssey*: a measurable but unstudied burden. One patient "was initially misdiagnosed as synovial sarcoma and RMS on two occasions" before the correct diagnosis (Pasricha et al., *Int J Surg Pathol* 2026;34(8):2092–2096, PMID 42307276).

---

## 4. Genetic / Molecular Information

### Causal gene and fusion architecture

**PATZ1** (HGNC:13071) is the causal gene. It encodes a 687-aa, ~74 kDa POK-family (POZ domain Krüppel-like zinc finger) architectural transcription factor with, N-to-C: a **BTB/POZ transcriptional-repressor domain**, an **AT-hook** DNA-minor-groove-binding motif, and seven **C2H2 zinc fingers** at the C-terminus.

> "PATZ1 is a zinc finger protein, belonging to the POZ domain Krüppel-like zinc finger (POK) family of architectural transcription factors, first discovered in 2000 by three independent groups."
> — Fedele, Crescenzi & Cerchia, *Int J Mol Sci* 2017;18(12):2524 (PMID 29186807)

The fusion architecture, from the original cloning paper:

> "The gene, designated ZSG (Zinc finger Sarcoma Gene), is a putative Cys2-His2 zinc finger protein which contains a POZ transcriptional repressor-like domain at the N-terminus. The rearrangement involves intron 8 of EWS and exon 1 of ZSG creating a chimeric sequence containing the transactivation domain of EWS fused to zinc finger domain of ZSG. **This product lacks the transcriptional repressor domain at the N-terminus of ZSG.**"
> — Mastrangelo et al. 2000 (PMID 10949935)

And confirmed independently:

> "It matched with canonic EWSR1 fusion oncogene, juxtaposing the entire N-terminal transcriptional activation domain of EWSR1 gene and the C-terminal DNA binding domain of a transcription factor gene, PATZ1."
> — Siegfried et al., *Brain Pathol* 2019;29(1):53–62 (PMID 29679497)

### Breakpoint distribution (the largest molecularly annotated series)

From Dehner et al. 2024 (n = 17; PMID 38043789):

| Fusion | n | % |
|---|---|---|
| EWSR1 exon 8 :: PATZ1 exon 1 | 14/17 | 82% |
| EWSR1 exon 9 :: PATZ1 exon 1 | 2/17 | 12% |
| EWSR1 exon 7 :: PATZ1 exon 1 | 1/17 | 6% |

> "Fusion events included EWSR1 exon 8::PATZ1 exon 1 (14/17, 82%), EWSR1 exon 9::PATZ1 exon 1 (2/17, 12%), and EWSR1 exon 7::PATZ1 exon 1 (1/17, 6%)." (PMID 38043789)

**PATZ1 exon 1 is invariant as the 3′ breakpoint across all reported cases** — the variability is entirely on the EWSR1 side. Bridge et al. additionally characterised "a novel intronic pseudoexon sequence insertion" at the fusion junction in a subset (PMID 31189996), and the renal-cell-carcinoma literature describes "an in-frame fusion of exon 8 of EWSR1 and **intra-exonic** sequences of PATZ1 exon 1", i.e. the breakpoint can fall inside exon 1 rather than at its boundary.

### Variant classification, type, and origin

| Attribute | Value |
|---|---|
| Variant type/class | **Structural variant** — balanced-appearing intrachromosomal inversion of 22q12.2 producing an in-frame fusion transcript. Not a point mutation; ACMG/AMP sequence-variant rules do not apply |
| Classification framework | Somatic variant tiering (AMP/ASCO/CAP) rather than ACMG germline classification. The fusion is a **Tier I** diagnostic biomarker (defines the WHO entity) but, at present, carries **no Tier I/II therapeutic** evidence |
| Somatic vs germline | **Somatic, exclusively.** No germline cases reported |
| Allele frequency (gnomAD / 1000G / TOPMed) | **Not applicable** — somatic structural rearrangements are absent from population germline databases. The fusion has no population allele frequency |
| ClinVar | No ClinVar entry retrieved for the fusion as a disease-causing variant (consistent with it being somatic) |
| Functional consequence | **Gain of function / neomorphic.** Loss of the PATZ1 N-terminal BTB/POZ repressor and AT-hook, replaced by the EWSR1 transactivation domain, retaining PATZ1's C2H2 zinc-finger DNA-binding specificity. Net effect: a repressor is converted into an activator at PATZ1-bound loci — see Section 6 |

### Co-occurring somatic alterations — a genuinely unresolved discrepancy

The three largest series disagree sharply on the frequency of secondary cell-cycle lesions:

| Series | n | CDKN2A alteration | Other |
|---|---|---|---|
| Bridge et al. 2019 (PMID 31189996) | 11 | **71%** | "Secondary driver mutations in cell-cycle genes, and in particular CDKN2A (71%), are common in EWSR1-PATZ1 sarcomas in this series" |
| Michal et al. 2021 (PMID 33012788) | 9 | **3/6 tested (50%)** | CDKN2B deletion ×1; TP53 mutation ×1 |
| Dehner et al. 2024 (PMID 38043789) | 17 | **0** | "No evaluated tumor had alterations of CDKN2A/B and/or TP53, or MDM2 amplification" |

This is not a minor inconsistency — it is likely the single most important unresolved molecular question in the entity, because CDKN2A status has been invoked as the main candidate prognostic discriminator (Section 11). The most plausible reconciliation is referral bias: Bridge's and Michal's series were enriched for aggressive, metastasising tumours, whereas Dehner's cohort was dominated by small, completely resected, non-recurring tumours (median 4.7 cm; 14/16 disease-free). If so, CDKN2A loss marks a biologically distinct aggressive subset rather than being a universal second hit. **This has not been formally tested in any published study.**

Dehner's immunohistochemical surrogates agreed with their sequencing: p16 absent in only 1/4, p53 wild-type pattern in 3/3, and H3K27me3 retained in 9/9 (the last being relevant for excluding MPNST).

### Modifier genes

**None identified.** No modifier-gene study has been performed. CDKN2A/B loss is best characterised as a candidate secondary driver / prognostic modifier rather than a validated modifier gene.

### Epigenetic information

- **Soft-tissue PATZ1-rearranged sarcoma has no established DNA methylation class.** A reported case was explicitly "not classifiable using the Heidelberg Brain Tumor or sarcoma classifiers". This is a diagnostic gap: methylation profiling, which reliably resolves CIC- and BCOR-altered sarcomas, does not currently resolve this entity.
- By contrast, *PATZ1*-fused **CNS** tumours **do** form a distinct methylation class. Rossi et al. found "A single distinct methylation cluster encompassing both groups was identified by multidimensional scaling analysis" (PMID 38007157), and Zhao et al. refined this: "DNA methylation profiling of 15 cases identified two molecular subtypes, CNS-PATZ1-NET and CNS-PATZ1-SAC" (*Brain Pathol* 2026;36:e70169, PMID 43079711).
- **Mechanistic epigenetic link:** PATZ1 is known to act via chromatin. "PATZ1 plays a role in the early development of the mouse brain through recruitment of histone deacetylases", and as MAZR it "is a crucial repressor of CD8 gene expression at the CD4−/CD8− double-negative stage of T cell development, **by keeping the local chromatin in a condensed state**". Loss of the BTB/POZ domain in the fusion would be expected to abolish this co-repressor recruitment — an inference, not a demonstrated result in sarcoma.
- No ENCODE/Roadmap/DiseaseMeth dataset specific to this tumour exists.

### Chromosomal abnormalities

- **Cryptic inversion of 22q12.2** — the defining lesion. Critically, it is **cytogenetically invisible**: "undetectable by cytogenetics" (PMID 10949935). Conventional karyotyping is therefore useless.
- **Chromosome 22 chromothripsis** — demonstrated in *PATZ1*-fused CNS tumours (PMID 38007157; PMID 34417833); presumed but unproven in soft-tissue cases.
- The index case carried a visible t(1;22)(p36.1;q12) (**NCIT:C37251**) *in addition to* the cryptic 22q inversion — the translocation was a bystander, not the driver.
- Mastrangelo noted a second-allele event: "A rearrangement of the second ZSG allele was also found in tumor cells" — raising the possibility, never followed up, of biallelic *PATZ1* disruption.
- *CDKN2A/B* deletion at 9p21 in a subset (see table above).

---

## 5. Environmental Information

- **Environmental factors:** None identified. No toxicant, radiation, pollution, or occupational exposure has been linked to this sarcoma in any retrieved publication. No CTD/TOXNET entry exists for the entity.
- **Lifestyle factors:** None identified. No smoking, diet, alcohol, or exercise association has been studied.
- **Infectious agents:** **Not applicable.** No viral, bacterial, fungal, or parasitic agent has been implicated. Unlike some sarcomas (e.g. Kaposi sarcoma/HHV-8), there is no infectious hypothesis for PATZ1-rearranged sarcoma.

This section is genuinely empty rather than merely under-researched by me: with ~40–50 reported cases worldwide and no registry, no exposure-based epidemiology is possible.

---

## 6. Mechanism / Pathophysiology

### Causal chain, initiating lesion → clinical manifestation

1. **A somatic intrachromosomal rearrangement at 22q12.2 — an inversion, and in the CNS counterpart a chromothriptic shattering of chromosome 22 — physically juxtaposes *EWSR1* and *PATZ1***, which are near-neighbours on the same chromosome arm. *Demonstrated* for the inversion (PMID 10949935); *demonstrated for chromothripsis in CNS PATZ1 tumours only* (PMID 38007157), **inferred** for soft tissue.
   → This **results in** step 2.

2. **The rearrangement creates an in-frame chimeric transcript** joining *EWSR1* exon 7, 8 or 9 (exon 8 in 82%) to *PATZ1* exon 1. *Demonstrated* (PMID 38043789).
   → This **produces** step 3.

3. **The chimeric protein retains the entire EWSR1 N-terminal transcriptional activation domain and the entire PATZ1 C-terminal C2H2 zinc-finger DNA-binding domain, while deleting the PATZ1 N-terminal BTB/POZ repressor domain and the AT-hook.** *Demonstrated* at sequence level (PMID 10949935; PMID 29679497).
   → This **leads to** step 4.

4. **A transcription factor whose wild-type function is repression is converted into a constitutive activator at its own native binding sites.** The zinc fingers still select PATZ1 target promoters; the EWSR1 TAD now drives them. Mechanistically this is **gain of function at GO:0045944 (positive regulation of transcription by RNA polymerase II)** substituting for wild-type **GO:0000122 (negative regulation of transcription by RNA polymerase II)**, with DNA engagement via **GO:0003700 (DNA-binding transcription factor activity)** / **GO:0000981 (DNA-binding transcription factor activity, RNA polymerase II-specific)**. **This step is inferred from domain architecture, not demonstrated by reporter, ChIP, or knock-down experiments in a PATZ1-sarcoma model** — no such model exists (Section 15). Mastrangelo's framing — the product "lacks the transcriptional repressor domain" — and Siegfried's — "juxtaposing the entire N-terminal transcriptional activation domain of EWSR1 … and the C-terminal DNA binding domain … PATZ1" — are the evidentiary basis.
   → This **results in** step 5.

5. **De-repression / aberrant activation of PATZ1 target genes, including stemness and differentiation-blocking programmes.** The most specific sourced claim about PATZ1's relevant targets:

   > "PATZ1 protein belongs to the BTB-ZF … family. **It directly regulates Pou5f1 and Nanog and is essential to maintaining stemness by inhibiting neural differentiation.**" — Siegfried et al. 2019 (PMID 29679497)

   PATZ1 is more broadly "involved in a variety of biological processes (i.e., embryogenesis, stemness, apoptosis, senescence, proliferation, T-lymphocyte differentiation)" (PMID 29186807), and acts "as either a tumor suppressor or an oncogene" depending on context — the fusion plausibly locks it into the oncogenic mode. *Inferred for the fusion; demonstrated only for wild-type PATZ1.*
   → This **branches** into 6a and 6b.

6a. **Branch 1 — differentiation derangement.** A progenitor cell is held in a state permitting simultaneous activation of multiple, normally mutually exclusive, lineage programmes, producing the entity's hallmark **polyphenotypic immunophenotype**: skeletal-muscle (MyoD1, desmin, myogenin, PAX7), Schwannian/neural (S100, SOX10), glial (GFAP) and epithelial (keratin) markers in one tumour. *Demonstrated at the protein level* (PMID 38043789; PMID 33012788); the causal link to the fusion is *inferred*.

6b. **Branch 2 — cell-cycle escape (subset only).** In a subset of tumours, **secondary deletion of *CDKN2A* (and less often *CDKN2B*) or *TP53* mutation** removes the p16^INK4a^–RB and p53 checkpoints. *Demonstrated* in Bridge 2019 (71%) and Michal 2021 (3/6), but *absent* in Dehner 2024 (0/17). This branch is therefore **not obligatory** and appears to correlate with the aggressive subset.
   → 6a **leads to** step 7; 6b **modifies** step 8.

7. **Clonal expansion in deep soft tissue of the thoracoabdominal wall** produces a lobulated mass with a characteristic architecture — "uniform round to spindled cells, fibromyxoid matrix, fibrous bands, hyalinized vessels, and pseudoalveolar/microcystic spaces" (PMID 38043789). The abundant intratumoral fibrosis and long fibrous septa are a consistent, if mechanistically unexplained, feature.

8. **Clinical manifestation:** a slow-growing, often painless deep mass. Where branch 6b has occurred (or grade is high), the tumour acquires metastatic competence, with a strong and notable tropism for **pleura and lung** — "Four patients developed multifocal pleural or pulmonary metastasis" (PMID 33012788). Where it has not, the tumour may remain indolent for years, including a documented case stable and disease-free at 3 years after marginal excision alone (PMID 40787192).

**A candidate step 5-bis, from the CNS literature.** Alhalabi et al. found PATZ1-fused CNS tumours defined by "high expression of neural development markers such as **PAX2, GATA2 and IGF2**" (PMID 34417833). IGF2 upregulation would be mechanistically interesting (IGF axis is actionable in Ewing sarcoma), but this has **not been shown in soft-tissue PATZ1 sarcoma** and should not be assumed.

### Coverage of the mechanistic checklist

- **Molecular pathways.** No KEGG/Reactome/WikiPathways pathway has been mapped to this fusion. There is **no published evidence** implicating Wnt, MAPK, mTOR, or PI3K-AKT specifically in EWSR1::PATZ1 sarcoma. (By contrast, the sibling EWSR1::NFATc2 entity *has* been mapped — "Multiscale-omic assessment of EWSR1-NFATc2 fusion positive sarcomas identifies the mTOR pathway as a potential therapeutic target", *NPJ Precis Oncol* 2021, PMID 34021224. No equivalent study exists for PATZ1.) The proximate pathway is transcriptional dysregulation itself.
- **Cellular processes.** Implicated by extension from wild-type PATZ1 biology: stemness maintenance, blocked differentiation, proliferation, apoptosis and senescence control (PMID 29186807). Cell-cycle dysregulation where CDKN2A is lost. Inflammation is not a feature.
- **Protein dysfunction.** Not misfolding or aggregation — this is a **domain-swap neomorph**. Modular loss (BTB/POZ, AT-hook) plus modular gain (EWSR1 TAD) on a preserved DNA-binding scaffold. Structural data: UniProt Q9HBE1 (PATZ1), Q01844 (EWSR1); no experimental PDB structure of the fusion protein was retrieved.
- **Metabolic changes.** A 2025 review raises PATZ1 as a metabolic regulator: "It participates in the regulation of oncogenes and a range of biological processes, **including glucose and lipid metabolism**" and "differential expression of PATZ1 is associated with the prognosis of multiple cancers and systemic metabolic patterns" (Zheng, Chen & Su, *J Cancer Res Clin Oncol* 2025;151(9):254, PMID 40932507). **No metabolomic or lipidomic study of PATZ1-rearranged sarcoma has been performed**; this is a hypothesis imported from other cancers.
- **Immune system involvement.** No autoimmunity, immunodeficiency, or characterised immune microenvironment. Of note, wild-type PATZ1/MAZR has a defined role in CD4/CD8 T-cell lineage commitment, but no study has asked whether the fusion perturbs tumour immunity.
- **Tissue damage mechanisms.** Damage is by mass effect, local infiltration, and metastatic seeding — not oxidative stress, ischaemia, or autoimmune injury. Dense intratumoral fibrosis is a histological hallmark; its mechanism is unknown.
- **Biochemical abnormalities.** None. No enzyme deficiency, receptor defect, or channelopathy. No abnormal circulating metabolite.
- **Molecular profiling.**
  - *Transcriptomics:* Gene-expression profiling has been done only in the CNS counterpart, where "unsupervised clustering analysis of gene expression profiles revealed 2 distinct transcriptional subgroups correlating with the histologic phenotypes" and "genes implicated in **epithelial-mesenchymal transition and extracellular matrix composition** were enriched in the subgroup associated to the [sarcomatous] phenotype" (PMID 38007157). The EMT/ECM enrichment is suggestive for the soft-tissue tumours' fibrotic stroma but is a cross-entity inference.
  - *Proteomics, metabolomics, lipidomics:* **No studies.** No PRIDE/ProteomeXchange/MetaboLights dataset for this entity.
  - *Genomic structural features:* 22q12.2 inversion; chromosome 22 copy-number variation and chromothripsis (CNS); 9p21 deletion in a subset.
- **Advanced technologies.** **Single-cell analysis: none published. Spatial transcriptomics: none published. Multi-omics integration: none for soft-tissue PATZ1 sarcoma (done for EWSR1-NFATc2, PMID 34021224). CRISPR/RNAi functional screens: none.** The only drug screening reported anywhere in the PATZ1-fusion field used a *MN1::PATZ1* CNS cell line: "Drug screening performed on the MN1:PATZ1 fusion-bearing KS-1 brain tumor cell line revealed preliminary candidates for further study" (PMID 34417833) — a different fusion partner, a different tissue, and results described only as preliminary.

### Suggested ontology terms for mechanism

**Biological processes (GO):** GO:0045944 (positive regulation of transcription by RNA polymerase II) — gained; GO:0000122 (negative regulation of transcription by RNA polymerase II) — lost.
**Molecular functions (GO):** GO:0003700 (DNA-binding transcription factor activity); GO:0000981 (DNA-binding transcription factor activity, RNA polymerase II-specific).
**Cell types (CL):** CL:0000134 (mesenchymal stem cell) — putative cell of origin, **inferred, not demonstrated**; CL:0002573 (Schwann cell) and CL:0000594 (skeletal muscle satellite cell) — invoked by the tumour's marker expression as *differentiation programmes recapitulated*, not as proven origins.
**Cytogenetic event (NCIT):** NCIT:C129355 (Chromothripsis).

---

## 7. Anatomical Structures Affected

### Organ level

**Primary sites.** Deep soft tissues, with a striking and reproducible thoracoabdominal concentration across every series:

| Series | Thoracoabdominal | Other sites |
|---|---|---|
| Dehner 2024, n=17 (PMID 38043789) | 14 (82%) | lower extremities 2 (12%); tongue 1 (6%) |
| Michal 2021, n=9 (PMID 33012788) | abdominal wall 5, thorax 3 (89%) | back of neck 1 |
| Bridge 2019, n=11 (PMID 31189996) | "a strong predilection for chest wall primary site" | — |
| Tsuda 2020, n=3 (PMID 32362012) | — | all 3 extraskeletal; 2/3 limbs; one shoulder mass illustrated |

Reported sites outside the trunk include the **face** in a 5-year-old (PMID 33459994), the **pelvis** (PMID 38645952), and the **tongue** (PMID 38043789).

**A hard negative worth recording:** per WHO 6th edition sources, EWSR1::PATZ1 sarcomas "have never been reported in bone to date, occurring exclusively in soft tissue sites" — which is precisely why the 2026 classification moved the entity out of the "undifferentiated spindle and round cell sarcomas of **bone and soft tissue**" chapter.

**Secondary organ involvement.** Lung and pleura dominate metastatic spread ("multifocal pleural or pulmonary metastasis", PMID 33012788). Spinal metastasis has been documented in the sarcomatous *CNS* variant (PMID 38007157) but not, in the retrieved literature, for the soft-tissue entity.

**Body systems.** Musculoskeletal/connective tissue (primary); respiratory (metastatic). No endocrine, cardiovascular, digestive, or renal involvement intrinsic to the disease.

### Tissue and cell level

- **Tissue types affected:** connective/mesenchymal tissue of the deep soft-tissue compartment, frequently intramuscular (CT in one case showed "a well-circumscribed, heterogeneous **intramuscular** soft tissue mass", PMID 40787192).
- **Cell of origin: unknown.** This is an honest gap, not an omission. The polyphenotypic marker profile (myogenic + Schwannian + glial + epithelial) is incompatible with any single differentiated cell type, which is the main argument for a multipotent mesenchymal progenitor origin — but no lineage-tracing or single-cell study has been done.
- **Cell populations invoked (Cell Ontology):** CL:0000134 (mesenchymal stem cell) — hypothesised origin; CL:0002573 (Schwann cell) and CL:0000594 (skeletal muscle satellite cell) — lineage programmes recapitulated by marker expression. All three are *inferred*.

### Subcellular level

The fusion oncoprotein is a **nuclear transcription factor**; its pathological activity is at chromatin. Diagnostic PATZ1 immunohistochemistry reads out **nuclear** staining (PMID 42270011). No mitochondrial, ER, or lysosomal involvement is described. I did not retrieve specific GO Cellular Component identifiers in this session, so none are proposed rather than guessed.

### Localisation (UBERON) and lateralisation

- **UBERON:0003697** (abdominal wall) — commonest single site
- **UBERON:0006635** (anterior abdominal wall); **UBERON:0002461** (anterior abdominal wall muscle)
- **UBERON:0016403** (thoracic wall) — "The thoracic wall (or chest wall) is the boundary of the thoracic cavity…"
- **UBERON:0008713** (pectoral girdle and thoracic body wall skeletal muscle)
- **UBERON:0034929** (external soft tissue zone) — the deep-soft-tissue compartment generally
- **UBERON:0002048** (lung) and **UBERON:0000977** (pleura) — metastatic sites

**Lateralisation:** a solitary, unilateral primary mass. No bilateral or symmetric presentation is described; multifocality occurs only as metastatic pleuropulmonary disease.

---

## 8. Temporal Development

### Onset

- **Age of onset: very broad, adult-predominant, but spanning childhood to the ninth decade.** Michal: 10–81 years, mean 49 (PMID 33012788). Dehner: 15–71 years, median 50 (PMID 38043789). Tsuda: median 27, range 6–54 (PMID 32362012). Youngest reported: a **5-year-old boy** with a facial tumour (PMID 33459994). Bridge: "EWSR1-PATZ1-related sarcomas occur across a wide age range" (PMID 31189996).
- This broad distribution distinguishes the entity from Ewing sarcoma, which "peaked during adolescence"; non-Ewing small round cell sarcomas as a group "demonstrated a broader age distribution, including infantile cases" (Ali et al., *Front Oncol* 2026;16:1752091, PMID 42125688).
- **Onset pattern: insidious/chronic.** Masses are frequently long-standing and asymptomatic before detection, and at least one was found incidentally during imaging for an unrelated condition (PMID 40787192). Not congenital, not acute.

### Progression

- **Staging:** no entity-specific staging system. Generic AJCC soft-tissue sarcoma staging applies. Histological grade is assigned conventionally — Michal documented "low, intermediate, and high-grade sarcomas" within a single nine-case series (PMID 33012788).
- **Progression rate: highly variable, and this variability is the entity's defining clinical problem.** The same fusion yields tumours stable for years and tumours metastatic at presentation. Both extremes are documented in the retrieved primary literature:
  - Indolent: "the patient was managed with clinical surveillance and remains disease-free for three years post-excision" (PMID 40787192); "Two patients had no recurrence or metastasis 19 months after diagnosis" (PMID 33012788); 14/16 disease-free in Dehner's series.
  - Aggressive: "Four patients developed multifocal pleural or pulmonary metastasis" (PMID 33012788); one of Dehner's patients was metastatic at presentation and one died of disease at 13 months (PMID 38043789).
- **Course pattern: progressive when it progresses** — there is no relapsing-remitting or episodic behaviour. Tumour size at presentation spans 0.7–18 cm across series, consistent with a wide range of growth rates.
- **Duration:** chronic. Even in metastatic patients, prolonged survival is documented — "two patients were alive with disease at 18 and 60 months" (PMID 33012788).

### Patterns

- **Remission:** treatment-induced only, via complete surgical resection. **No spontaneous regression has been reported.** Notably, Dehner reported **no local recurrences** in 16 followed patients — complete excision appears locally curative.
- **Critical intervention window:** complete surgical resection at initial presentation. There is no evidence that any systemic therapy alters the natural history (Section 12), so the resection is the intervention that matters. A secondary critical window is **diagnostic**: because misdiagnosis as rhabdomyosarcoma or MPNST is common and would trigger inappropriate intensive chemotherapy (PMID 42307276), correct molecular classification before treatment planning is itself time-critical.
- **Follow-up adequacy caveat.** Median follow-up in the largest series is only 13.5 months (range 1–77) (PMID 38043789) and 38 months in Michal's (PMID 33012788). Dehner's own conclusion is explicitly hedged: "Although more long-term follow-up is needed, the prognosis of these very rare sarcomas may be more favorable than previously reported." Late metastasis is documented (lung metastases at 36 and 48 months in one reviewed case), so short-follow-up series systematically understate risk.

---

## 9. Inheritance and Population

### Epidemiology

**No incidence or prevalence figure exists for this entity.** There is no SEER histology code, no national registry capture, no Orphanet prevalence class retrieved, and no GBD estimate. Any "cases per 100,000" number would be fabricated. What can be stated is the **cumulative published case count**, assembled from the series I retrieved:

| Source | Cases | PMID |
|---|---|---|
| Mastrangelo et al. 2000 (index case) | 1 | 10949935 |
| Bridge et al. 2019 | 11 | 31189996 |
| Tsuda et al. 2020 (within a 240-patient round cell sarcoma cohort) | 3 | 32362012 |
| Michal et al. 2021 | 9 | 33012788 |
| Dehner et al. 2024 | 17 | 38043789 |
| Gildenberg et al. 2026 (IHC validation cohort) | 14 | 42270011 |
| Plus individual case reports (PMIDs 33077252, 33459994, 38645952, 40787192, 42307276 — ≥6 patients) | ≥6 | — |

Cases overlap between series (Dehner's and Gildenberg's cohorts share institutions and authors), so a defensible statement is that **the world literature comprises roughly 40–60 molecularly confirmed soft-tissue cases**. For context on rarity within sarcoma practice, Tsuda's consecutive series of 240 round cell sarcoma patients contained just **3 EWSR1-PATZ1 cases (1.25%)**, and a 90-case contemporary undifferentiated small round cell sarcoma cohort contained **none at all** (PMID 42125688).

### For genetic etiology

Every item in this subsection resolves to the same answer, and it is important for the knowledge base to record it explicitly rather than leave the fields blank:

| Item | Status |
|---|---|
| Inheritance pattern | **Not heritable.** Somatic, sporadic. Not AD, AR, X-linked, mitochondrial, or polygenic |
| Penetrance | Not applicable — no germline allele to be penetrant |
| Expressivity | Not applicable in the genetic sense. (Phenotypic *variability* of the somatic tumour is marked — see Sections 3, 8, 11) |
| Genetic anticipation | Not applicable — no repeat expansion, no vertical transmission |
| Germline mosaicism | Not reported; not applicable |
| Founder effects | None. A somatic structural rearrangement cannot have a founder haplotype |
| Consanguinity | No role |
| Carrier frequency | Not applicable |

### Population demographics

- **Sex ratio: inconsistent across series, trending male.** Dehner: **12 M : 5 F ≈ 2.4:1** (PMID 38043789). Michal: 4 M : 5 F ≈ 0.8:1 (PMID 33012788). Bridge: described as "a roughly equal gender distribution". Tsuda: 2 M : 1 F, "insufficient for statistical analysis". Pooling the three largest series gives roughly 18 M : 11 F — a modest male excess that is **not statistically established** given the numbers.
- **Affected populations / ethnicity:** no ethnic predilection reported, and the series are not stratified by ancestry. Cases have been published from North America, Europe (Czech Republic, France, Germany, Italy), the Middle East (Türkiye), East Asia (Hong Kong, Japan, China) and South Asia (India), indicating **global distribution without a documented geographic cluster**.
- **Geographic distribution of specific variants:** none — the EWSR1 exon 8::PATZ1 exon 1 breakpoint predominates in every population reported.
- **Age distribution:** see Section 8. Adult-predominant (medians 49–50 in the two largest soft-tissue series), with a long paediatric tail. This contrasts sharply with the *CNS* PATZ1-fused tumours, which are paediatric-predominant (73.7% children/adolescents, PMID 43079711; median age 12 in Rossi's series, PMID 38007157) — a genuine age difference between the two anatomic contexts of the same fusion.

---

## 10. Diagnostics

### The central diagnostic problem

Diagnosis is difficult for two compounding reasons: the morphology is non-specific, and **the standard molecular screen fails**.

> "PATZ1-rearranged sarcomas are diagnostically challenging due to their rather non-specific morphology and immunophenotype. … Identification of these tumors is further complicated by **the cryptic nature of the characteristic EWSR1::PATZ1 fusion, which generally makes fluorescence in situ hybridization analysis unreliable if rearrangement is not detected.** As a result, costly and time-intensive molecular assays are often currently necessary for definitive diagnosis."
> — Gildenberg et al., *Mod Pathol* 2026;39(8):101021 (PMID 42270011)

This is a direct consequence of the mechanism in Section 6, step 1: because the inversion is small and intrachromosomal, the two EWSR1 break-apart FISH probes remain close together and no split signal appears. A documented false negative:

> "fluorescent in-situ hybridization using EWSR1 breakapart probes was negative, requiring RNA sequencing confirmation … highlight[ing] the diagnostic challenge and potential pitfall of FISH study in EWSR1-PATZ1 sarcoma."
> — Yau et al., *Head Neck Pathol* 2021;15(4):1350–1358 (PMID 33459994)

**Practical consequence: a negative EWSR1 break-apart FISH does not exclude this diagnosis, and must not be used to do so.**

### Biopsy and pathology findings

**Histopathology** (from Dehner 2024, the most systematic description; PMID 38043789):

> "All cases showed typical features of EWSR1::PATZ1 sarcoma, including **uniform round to spindled cells, fibromyxoid matrix, fibrous bands, hyalinized vessels, and pseudoalveolar/microcystic spaces**. Unusual features, seen in a subset of cases, included degenerative-appearing nuclear atypia, epithelioid cytomorphology, mature fat, abundant rhabdomyoblasts, high mitotic activity, and foci with increased cellularity and nuclear atypia."

Gildenberg adds: "These tumors are characterized by bland, round-to-spindled cells within a fibromyxoid matrix with variable microcysts, fibrous septa, hyalinized vessels, and **cellular whorls**" (PMID 42270011). Michal emphasised the width of the spectrum: "low, intermediate, and high-grade sarcomas composed of a variable mixture of spindled, ovoid, epithelioid, and round cells were seen. The architectural and stromal features also varied, resulting in a broad morphologic spectrum" (PMID 33012788).

**Immunohistochemistry (NCIT:C17563 is FISH; IHC panel below).** Two independent series, which agree well:

| Marker | Dehner 2024 (n=17) | Michal 2021 (n=9) |
|---|---|---|
| Desmin | 16/17 (94%) | 7/9 |
| MyoD1 | 13/14 (93%) | 8/9 |
| Myogenin | 6/14 (43%) | — |
| GFAP | 10/10 (100%) | 7/8 |
| S100 protein | 15/17 (88%) | 7/9 |
| SOX10 | 7/13 (54%) | — |
| Keratin (AE1/3) | 10/17 (59%) | 4/9 |
| CD99 | 4/11 (36%) | — |
| PAX7 | — | 4/5 |
| H3K27me3 | retained 9/9 (100%) | — |
| p16 | absent 1/4 (25%) | — |
| p53 | wild type 3/3 (100%) | — |

The diagnostic signature is **co-expression of a myogenic marker with S100/SOX10/GFAP** — per WHO-aligned summaries, "Sarcomas with PATZ1 rearrangement show expression of at least one myogenic marker such as MYOD1, myogenin, PAX7 and/or desmin as well as co-expression of S100 protein or SOX10." Retained H3K27me3 is useful against MPNST; wild-type p53 and the usually-retained p16 are consistent with Dehner's finding of no TP53/CDKN2A alterations.

**A new surrogate marker (2026).** PATZ1 IHC itself:

> "IHC for PATZ1 was positive in 12/14 (86%) PATZ1-rearranged sarcomas. Of the remaining tumor types, 495 (95%) were negative for PATZ1. … In conclusion, PATZ1 IHC is **moderately sensitive and specific** for PATZ1-rearranged sarcomas, and it may be a helpful diagnostic marker for this challenging tumor. Although most tumors with morphologic overlap with PATZ1-rearranged sarcomas are negative for PATZ1 by IHC, expression in a subset of myoepithelial tumors and RMS represents a potential diagnostic pitfall."
> — Gildenberg et al. 2026 (PMID 42270011)

Pitfall frequencies from the same 533-tumour study: myoepithelial carcinoma 2/4 (50%), myoepithelioma 2/15 (13%), rhabdomyosarcoma 13/99 (13%), DSRCT 1/10 (10%), DFSP 1/10 (10%), myxoid liposarcoma 1/16 (6%), schwannoma 1/22 (5%), MPNST 3/70 (4%). PATZ1 IHC is therefore a **screening aid, not a substitute for sequencing**.

**A useful exclusionary marker.** PKC βII is strongly and diffusely positive in classic Ewing sarcoma but: "Undifferentiated round cell sarcomas (n=46), including BCOR-, CIC-, NFATC2-, NUTM1-, and **PATZ1 rearranged/fusion-sarcomas were negative**" (Lasota et al., *Am J Surg Pathol* 2025;49:800–806, PMID 40230184).

### Genetic testing

| Modality | Utility for this disease |
|---|---|
| **Targeted RNA fusion NGS (NCIT:C101293, Next Generation Sequencing; NCIT:C130177, Next Generation Targeted Sequencing)** | **The diagnostic gold standard.** Used to confirm all cases in every major series. Archer FusionPlex Sarcoma panel is one validated platform (PMID 42125688) |
| **RT-PCR + Sanger sequencing** | Confirmatory; used by Siegfried to verify the fusion after RNA-seq (PMID 29679497) |
| **FISH, EWSR1 break-apart (NCIT:C17563)** | **Unreliable — expect false negatives.** See above |
| **Karyotyping** | **Not useful.** The lesion is "undetectable by cytogenetics" (PMID 10949935) |
| **WGS** | Can detect the structural variant and is increasingly deployed in paediatric oncology ("Benefits for children with suspected cancer from routine whole-genome sequencing", *Nat Med* 2024, PMID 38956197), but RNA fusion panels remain the practical first-line |
| **WES** | Poorly suited — exome capture detects the breakpoint inefficiently and will miss the fusion transcript |
| **Chromosomal microarray (CMA)** | Detects chromosome 22 copy-number change/chromothripsis and CDKN2A deletion; used in the CNS series (PMID 38007157). Adjunct, not diagnostic |
| **Optical genome mapping (OGM)** | Resolved chromosome 22 chromothripsis in CNS PATZ1 tumours (PMID 38007157); promising but not routine |
| **Gene panels** | Any commercial sarcoma fusion panel that includes *PATZ1* as a 3′ partner. **Panels that list only EWSR1 fusion partners from the ETS family will miss this tumour** |
| **Single-gene testing / mtDNA / repeat expansion** | Not applicable |

### Omics-based diagnostics

- **RNA sequencing:** the essential assay (see above).
- **Epigenomics / methylation classifier:** **currently unhelpful for the soft-tissue entity** — a reported case was "not classifiable using the Heidelberg Brain Tumor or sarcoma classifiers". Contrast the CNS counterpart, which has a robust methylation class with calibrated scores of 0.92–0.95 reported in individual cases (PMID 40575153).
- **Proteomics, metabolomics, liquid biopsy:** no published application to this entity.

### Imaging

**No diagnostic imaging signature exists.** Reported findings in soft-tissue cases are non-specific: a "well-circumscribed, heterogeneous intramuscular soft tissue mass" on CT, which is "nonspecific and can mimic other abdominal wall lesions, such as desmoid tumors, hematoma, or metastasis" (PMID 40787192). MRI shows a variably enhancing soft-tissue mass. (Secondary sources describing lucent bone lesions with peripheral sclerosis and internal septations refer to *NFATC2*-rearranged sarcoma, which is bone-centred — **not** PATZ1-rearranged sarcoma, which has never been reported in bone.) Imaging of the *CNS* PATZ1 tumours is distinctive (periventricular, enhancing, cystic — PMID 39583630, PMID 38007157) but is irrelevant to the soft-tissue entity.

### Other clinical tests

**Laboratory tests, functional tests, electrophysiology: all non-contributory.** There is no serum biomarker, no enzyme assay, and no electrophysiological test with any role in diagnosis or monitoring.

### Clinical criteria and differential diagnosis

**Diagnostic criteria:** WHO Classification of Tumours of Soft Tissue and Bone (5th ed. 2020; 6th ed. 2026). STB6 refined criteria into "essential" and "desirable" tiers "considering different resource settings" (PMID 42839882). No DSM/ICD-style criteria apply.

**Differential diagnosis** (compiled from PMID 38043789, 33012788, 42307276, 40787192, 42270011):

| Entity | Distinguishing feature |
|---|---|
| **Rhabdomyosarcoma** | The most dangerous mimic — PATZ1 sarcomas express MyoD1/desmin/myogenin. Distinguished by S100/SOX10/GFAP co-expression (absent in RMS) and by fusion status. *Caution:* 13/99 RMS were PATZ1-IHC positive (PMID 42270011) |
| **Malignant peripheral nerve sheath tumour** | PATZ1 sarcomas retain H3K27me3 (9/9); MPNST typically shows loss. MPNST lacks MyoD1 |
| **Ewing sarcoma** | FET::ETS fusion; strong diffuse PKC βII (PATZ1 sarcomas negative, PMID 40230184); diffuse membranous CD99 (only 36% positive in PATZ1 sarcomas) |
| **Synovial sarcoma** | *SS18::SSX* fusion. One PATZ1 patient was misdiagnosed as synovial sarcoma (PMID 42307276) |
| **Desmoplastic small round cell tumour** | *EWSR1::WT1*; distinctive desmin dot-like pattern. Michal noted PATZ1 sarcomas can mimic DSRCT |
| **CIC-rearranged and BCOR-altered sarcomas** | Distinct fusions; DUX4 IHC for CIC::DUX4 (PMID 39381843) |
| **Myoepithelioma / myoepithelial carcinoma** | Overlapping marker profile *and* a PATZ1-IHC pitfall (2/4 myoepithelial carcinomas positive) |
| **Solitary fibrous tumour** | STAT6 nuclear expression; *NAB2::STAT6* |
| **Desmoid fibromatosis** | Radiological mimic of abdominal wall masses; nuclear β-catenin, *CTNNB1* mutation |

### Screening

**No screening is possible or indicated.** There is no asymptomatic at-risk population to screen: the disease arises from a sporadic somatic event with no germline predisposition, no newborn-screening target, no carrier state, and no cascade-testing rationale. Family members are not at elevated risk.

---

## 11. Outcome / Prognosis

### Survival and mortality

**No 5-year or 10-year survival rate can be quoted** — no series has sufficient follow-up or case numbers. What exists:

**Dehner et al. 2024 (n=16 with follow-up; median 13.5 months, range 1–77):**
> "Clinical follow-up (16 patients: median, 13.5 months; range, 1-77 months) showed distant metastases in 3 patients (1/3 at time of presentation) and **no local recurrences**. At the time of last follow-up, **14 patients were disease free, 1 was alive with disease, 1 was dead of disease (at 13 months)**, and 1 had an indeterminant pulmonary nodule." (PMID 38043789)

Crude disease-specific mortality in that cohort: **1/16 (6%)** at a median 13.5 months.

**Michal et al. 2021 (n=5 with follow-up; mean 38 months, range 18–60):**
> "Two patients had no recurrence or metastasis 19 months after diagnosis. Four patients developed multifocal pleural or pulmonary metastasis … One of the four patients was free of disease 60 months after diagnosis, two patients were alive with disease at 18 and 60 months, respectively." (PMID 33012788)

Metastatic rate in that cohort: **4/9 (44%)** — seven-fold higher than Dehner's 19%, reinforcing that the two cohorts sampled different ends of the biological spectrum.

**The two largest series reach opposite-leaning conclusions, and both say so explicitly:**
> "The uneventful outcome in some of our cases indicates that **a subset of EPS might follow a more indolent clinical course than previously appreciated**." — Michal 2021
> "Although more long-term follow-up is needed, **the prognosis of these very rare sarcomas may be more favorable than previously reported**." — Dehner 2024

Both statements are framed against an earlier assumption of aggressiveness. The honest current position is that **prognosis is genuinely bimodal and not yet predictable at diagnosis.**

**Life expectancy / mortality rate:** not estimable. No CDC, WHO, or GBD data exist for this entity.

### Morbidity and function

- **Morbidity** derives from the primary mass and its resection (thoracoabdominal wall reconstruction), and from pleuropulmonary metastatic disease. No ICF-coded disability data exist.
- **Quality of life measures:** **none published.** No EQ-5D, SF-36, or PROMIS data for this entity.

### Disease course and complications

- **Local recurrence appears rare after complete excision** — 0/16 in Dehner's series, a clinically important and reassuring finding.
- **Principal complication: pleuropulmonary metastasis**, which may be late (documented at 36 and 48 months post-treatment in one reviewed case).
- **Recovery potential:** complete surgical resection of localised disease appears curative in the majority. Dehner: "All but 1 patient received complete surgical resection", with 14/16 disease-free at last follow-up.

### Prognostic factors

**Candidate favourable factors** (from the Cureus literature review, PMID 40787192, attributing to Dehner 2024): "Non-infiltrative growth, low-grade spindle/round cell morphology, and a low mitotic count seem to be associated with a better prognosis."

**Candidate adverse factors:**
- **Secondary *CDKN2A* alteration** — "secondary driver mutations, particularly involving CDKN2A … correlat[e] with a poorer prognosis" (PMID 40787192, citing Bridge 2019 and Dehner 2024). This is the strongest candidate molecular prognostic marker, and the hypothesis is directly supported by the cohort contrast in Section 4: the series with 71% CDKN2A loss had frequent metastasis, the series with 0% had almost none.
- **Metastatic disease at presentation** — in the broader non-Ewing undifferentiated small round cell sarcoma population, "metastatic disease at presentation was the strongest adverse prognostic factor (p = 0.007)" (PMID 42125688). Not PATZ1-specific, but the most robust statistic available for this tumour class.
- **High-grade morphology / high mitotic activity**, by extension from general sarcoma grading.

**Prognostic biomarkers: none validated.** CDKN2A status is a hypothesis awaiting a cohort large enough to test it. No FDA-recognised prognostic biomarker exists.

**Important comparative data point.** Zhao et al. found that "CNS PATZ1-fused tumors showed **superior outcomes compared to peripheral sarcomas**" (PMID 43079711) — i.e. the same fusion is more dangerous in soft tissue than in brain, which argues that tissue context, not the fusion alone, governs behaviour.

---

## 12. Treatment

**There is no standard of care and no evidence-based treatment algorithm for this entity.** Every statement below must be read against that:

> "Due to the rare incidence and paucity of literature on this tumor, **the definite prognostic implications and therapeutic guidelines are lacking.**"
> — Pasricha et al., *Int J Surg Pathol* 2026 (PMID 42307276)

> "In general, local disease is managed via surgical resection; however, at present, **there is no standard therapy for locally advanced or metastatic disease.**"
> — Yagi et al., *Radiol Case Rep* 2024;19(7):2674–2678 (PMID 38645952)

### Surgery — the only intervention with demonstrated benefit

**Complete surgical resection** (NCIT:C64982, Therapeutic Surgical Procedure; NCIT:C154430, Definitive Surgical Resection) is the cornerstone. In Dehner's series, "All but 1 patient received complete surgical resection", and the result was **zero local recurrences in 16 patients** (PMID 38043789). Marginal excision was sufficient for at least one indolent tumour, disease-free at 3 years (PMID 40787192). Literature-review data on abdominal wall cases: surgery alone in 5/7, surgery plus radiation in 1/7, observation in 2/7 (PMID 40787192).

### Chemotherapy — ineffective on current evidence

**Chemotherapy** (NCIT:C15632). Dehner reported 7/17 patients received neoadjuvant chemo/radiotherapy. Michal's assessment is blunt and is the most direct sourced statement available:

> "Four patients developed multifocal pleural or pulmonary metastasis and were treated variably by surgery, radiotherapy, and chemotherapy. **The latter seemed to have little to no clinical benefit.**"
> — Michal et al. 2021 (PMID 33012788)

Where chemotherapy is given, it follows generic soft-tissue sarcoma practice rather than any PATZ1-specific protocol. Per ESMO–EURACAN–GENTURIS guidance for advanced soft-tissue sarcoma, **anthracycline-based therapy is first-line**, with **doxorubicin** (CHEBI:28748) alone or combined with **ifosfamide** (CHEBI:5864) or dacarbazine; gemcitabine–docetaxel or dacarbazine–gemcitabine are options after doxorubicin. These guidelines explicitly cover "round cell sarcoma with EWSR1-non-ETS fusion" within their scope — but as a default, not as evidence of efficacy in this entity. A practical caution: Ewing-type VDC/IE regimens are sometimes given when the tumour is misdiagnosed as Ewing sarcoma or RMS; there is no evidence they help, and they carry substantial toxicity.

### Radiotherapy

**Radiation therapy** (NCIT:C15313) is used adjuvantly in some cases, following generic sarcoma practice. Relevant modality terms: NCIT:C15751 (External Beam Radiation Therapy), NCIT:C16135 (Intensity-Modulated Radiation Therapy), NCIT:C16035 (3-Dimensional Conformal Radiation Therapy), NCIT:C66897 (Proton Beam Radiation Therapy).

**Carbon ion radiotherapy** (NCIT:C160816) — the only modality with a dedicated published report in this entity:

> "Here, we report our experience with a middle-aged male patient with pelvic EWSR1-PATZ1 fusion sarcoma who was treated with carbon ion radiotherapy and **maintained stable disease for 13 months**. The patient's clinical course suggests that carbon ion radiotherapy may be effective in patients with locally advanced EWSR1-PATZ1 fusion sarcoma."
> — Yagi et al. 2024 (PMID 38645952)

This is n = 1 with 13 months of stable disease — hypothesis-generating only.

### Active surveillance

A legitimate option for small, low-grade, completely excised tumours, supported by Dehner's zero local recurrence rate and by the documented 3-year disease-free surveillance case (PMID 40787192). Two of seven abdominal-wall cases in the pooled review were managed by observation. (I could not retrieve an NCIT identifier for "Watchful Waiting"/"Active Surveillance" in this session, so none is proposed.)

### Targeted therapy, immunotherapy, and advanced therapeutics

| Modality | Status |
|---|---|
| **Targeted therapy** | **None available.** The fusion product is a transcription factor — historically an undruggable target class. No OncoKB/My Cancer Genome actionable alteration is associated with EWSR1::PATZ1. The theoretical target set is limited to CDK4/6 inhibition where CDKN2A is lost (rationale only; the general sarcoma experience is reviewed in *JCO Precis Oncol* 2022, PMID 35108033 — no PATZ1 cases) |
| **Immunotherapy** | No reported use in this entity. No checkpoint-inhibitor data |
| **Gene therapy / RNA therapeutics / cell therapy** | **None.** No ASO, siRNA, CAR-T, or gene-editing programme targets this fusion |
| **Pharmacogenomics** | No PharmGKB/CPIC guidance specific to this disease. Standard sarcoma pharmacogenomics (e.g. anthracycline cardiotoxicity risk) applies generically |

**The closest thing to a drug lead anywhere in the PATZ1-fusion field** comes from the CNS literature and uses a *different* fusion partner: "Drug screening performed on the MN1:PATZ1 fusion-bearing KS-1 brain tumor cell line revealed preliminary candidates for further study" (PMID 34417833). Candidates were not named in the abstract, and this cannot be extrapolated to EWSR1::PATZ1 soft-tissue sarcoma.

### Experimental treatments / clinical trials

**No clinical trial exists for PATZ1-rearranged sarcoma.** A ClinicalTrials.gov API query for "PATZ1" returned a single study — **NCT07851636**, "Ultra-Rapid Profiling and Drug Screening for Treatment Selection in Patients With Relapsed or Recurrent Rare Brain Tumors" (recruiting; start October 2026; conditions include Rare CNS Tumor, BCOR ITD Sarcoma, CNS Sarcoma, Mesenchymal Tumor; intervention: Personalized Treatment Recommendation; phase: N/A). This is a **CNS** study and does not enrol soft-tissue sarcoma.

The realistic trial routes for a patient are therefore **histology-agnostic precision-oncology baskets and general advanced-sarcoma trials**. Relevant recent platform/registry work includes anlotinib in paediatric high-risk/refractory sarcoma (*EClinicalMedicine* 2025, PMID 40496885) and precision-medicine programmes for paediatric sarcoma (*JCO Precis Oncol* 2026, PMID 41533994) — neither reports PATZ1-specific results.

### Supportive and rehabilitative care

No entity-specific guidance exists. Standard sarcoma supportive care applies: perioperative pain management, abdominal/thoracic wall rehabilitation after resection and reconstruction, and nutritional support during chemotherapy. No published rehabilitation protocol addresses this tumour.

### Treatment outcomes and adverse events

- **Response rates:** no formal RECIST response rate has ever been reported. Chemotherapy benefit is characterised qualitatively as "little to no" (PMID 33012788). Carbon ion RT: 1 patient, stable disease 13 months.
- **Adverse events:** no entity-specific AE data. Toxicities are those of the generic regimens used (anthracycline cardiotoxicity, ifosfamide neuro- and nephrotoxicity, radiation-field morbidity). No FAERS signal specific to this disease.

### Treatment strategy — a pragmatic synthesis

Given the absence of guidelines, the defensible algorithm supported by the retrieved evidence is:

1. **Secure a molecular diagnosis before treating** (RNA fusion NGS, not FISH) — this prevents the documented harm of treating as RMS or synovial sarcoma (PMID 42307276).
2. **Complete surgical resection with negative margins** for localised disease — the only intervention with demonstrated local control (0/16 recurrences, PMID 38043789).
3. **Individualise adjuvant therapy by grade, size, infiltrative pattern and margin status**, recognising chemotherapy has no demonstrated benefit. For small, low-grade, completely excised tumours, surveillance alone is defensible.
4. **Long-term surveillance with chest imaging**, given late pleuropulmonary metastasis and the inadequacy of current follow-up data.
5. **For advanced/metastatic disease**: enrol in a basket or sarcoma trial where possible; otherwise generic anthracycline-based therapy, with carbon ion RT a consideration for unresectable local disease at centres with access.
6. **Request comprehensive genomic profiling including CDKN2A/B status** — both for prognostic information and to identify any incidental actionable alteration.

**Personalised medicine:** at present, "personalised" for this disease means accurate molecular *classification*, not molecularly guided *therapy*. The field's own stated priority is collaborative data pooling: the authors "emphasiz[e] the need for further large collaborative studies to establish optimal prognostic implications and management strategies for this rare entity" (PMID 42307276).

---

## 13. Prevention

**No prevention is possible for this disease, at any of the three classical levels.** This is a determinate conclusion from the etiology (Section 2), not a gap in my search.

- **Primary prevention:** **Not applicable.** The disease arises from a sporadic somatic structural rearrangement with no identified environmental, infectious, occupational, or lifestyle trigger. There is no modifiable risk factor to modify. No USPSTF, CDC, or WHO recommendation addresses it.
- **Secondary prevention (screening / early detection):** **Not applicable at population level.** No asymptomatic at-risk population can be defined, no biomarker exists for pre-clinical detection, and the disease is far too rare for any screening programme to achieve a tolerable positive predictive value. Early detection in practice means prompt imaging and biopsy of a persistent deep soft-tissue mass — standard sarcoma practice, not a screening programme.
- **Tertiary prevention (preventing complications in affected individuals):** **This is the only applicable level.** It consists of (a) complete surgical resection to prevent local recurrence, and (b) long-term surveillance imaging — with particular attention to the chest, given pleuropulmonary tropism and documented late metastasis.
- **Immunisation:** **Not applicable.** No infectious etiology, no vaccine target.
- **Genetic screening (carrier screening, PGD, prenatal testing):** **Not applicable.** The fusion is somatic; there is nothing heritable to screen for, and prenatal or preimplantation testing has no role.
- **Risk stratification:** no validated model. Candidate stratifiers for *prognosis after diagnosis* (grade, mitotic count, infiltrative growth, CDKN2A status — Section 11) are not risk-prediction tools for unaffected people.
- **Behavioural interventions / public health / environmental interventions:** **Not applicable.** No behavioural or environmental lever exists.
- **Genetic counselling:** **The clinically useful message is reassurance.** Because the fusion is somatic and sporadic, relatives of an affected individual are **not** at increased risk, and no cascade testing is warranted. This should be communicated explicitly, since patients frequently assume a "genetic" tumour diagnosis implies familial risk. No formal NSGC or ACMG guidance addresses this entity specifically.
- **Prophylaxis:** no preventive medication or procedure.

---

## 14. Other Species / Natural Disease

**No naturally occurring animal counterpart of PATZ1-rearranged sarcoma has been reported.** My searches of the veterinary and comparative literature returned no cases in any species.

| Item | Finding |
|---|---|
| **Taxonomy — species affected** | *Homo sapiens* only. No naturally occurring cases in companion animals, livestock, or wildlife identified |
| **Breed** | Not applicable — no animal disease, therefore no breed predisposition and no VBO identifier |
| **Orthologous genes** | Mouse ***Patz1***: MGI:1891832, NCBI Gene **56218**, chromosome 11 (Chr11:3,239,131–3,259,083, + strand). MGI records the human ortholog as *PATZ1* at chr22:31,325,804–31,346,605 ([MGI marker report](https://www.informatics.jax.org/marker/MGI:1891832)). No ortholog identifiers for other species were retrieved in this session |
| **Natural disease in other species** | **None reported.** No OMIA entry for a PATZ1-associated neoplasm was identified |
| **Veterinary relevance** | **None.** This disease has no veterinary importance |
| **Comparative pathology** | Cannot be assessed — there is no animal disease to compare. The *only* comparative dimension available is within humans: the same fusion produces a soft-tissue sarcoma (adult-predominant, thoracoabdominal, worse outcome) versus a CNS neuroepithelial/glioneuronal tumour (paediatric-predominant, periventricular, better outcome) — "CNS PATZ1-fused tumors showed superior outcomes compared to peripheral sarcomas" (PMID 43079711) — and a thyroid-like follicular renal cell carcinoma. This three-way tissue-context divergence from one fusion is the most informative comparative observation in the field |
| **Evolutionary conservation** | *Patz1* is conserved between mouse and human with a clear 1:1 ortholog relationship (MGI). The *mechanism* of disease — a fusion arising from the chance physical proximity of *EWSR1* and *PATZ1* on human 22q12.2 — depends on human-specific synteny and is **not expected to be conserved**, since the orthologs' genomic arrangement differs between species. This is a central reason no spontaneous animal model exists |
| **Zoonotic potential / cross-species transmission** | **Not applicable.** This is a sporadic somatic genetic neoplasm, not transmissible |

---

## 15. Model Organisms

**This is the single largest research gap for this disease: there is no model system of any kind for EWSR1::PATZ1 soft-tissue sarcoma.** My searches of Cellosaurus, MGI, and the primary literature returned nothing.

### What does not exist

| Model type | Status |
|---|---|
| **Genetically engineered mouse (knock-in of the fusion)** | **None.** No *Ewsr1::Patz1* knock-in, conditional, or transgenic mouse is reported in MGI or in the literature |
| **Patient-derived xenograft (PDX)** | **None reported** |
| **Cell line** | **None.** A Cellosaurus query for PATZ1 returned 16 entries, none carrying a PATZ1 fusion — only engineered constructs such as FRTL5-Ras-PATZ1 clones and HEK293 eGFP-PATZ1, i.e. overexpression systems, not fusion-driven tumour lines |
| **Organoid / iPSC model** | **None reported** |
| **Zebrafish, *Drosophila*, *C. elegans*, yeast** | **None reported** |
| **Induced (drug/surgical/environmental) models** | **None** — and none is conceivable given there is no known inducing exposure |

### The one related line in existence

**KS-1** — a brain tumour cell line bearing an **MN1::PATZ1** fusion, used for drug screening by Alhalabi et al.: "Drug screening performed on the MN1:PATZ1 fusion-bearing KS-1 brain tumor cell line revealed preliminary candidates for further study" (PMID 34417833). **This is a different 5′ partner (MN1, not EWSR1) in a different tissue (CNS, not soft tissue).** It is the nearest available tool but is not a model of this disease.

### What does exist: wild-type *Patz1* mouse models (informative for gene function, not for the tumour)

MGI records **57 mutations** at *Patz1* (MGI:1891832): 47 gene-trapped, 8 targeted knockouts, 2 endonuclease-mediated, with 53 lines available through IMSR. Reported null-allele phenotypes include embryonic/fetal lethality with partial penetrance, **exencephaly and nervous system abnormalities**, cardiovascular defects (outflow obstruction, transposition of the great arteries), postnatal growth retardation, and male and female infertility, with additional effects on cellular processes, immune function, haematopoiesis, metabolism and reproductive development.

Specific findings reported in the *Patz1* literature:
- "A significant number of Patz1−/− pups showed exencephaly and hypoproliferation of cells surrounding the brain ventricles, suggesting the involvement of PATZ1 in central nervous system development and possibly in neurogenesis."
- "Patz1-null mice show a dwarf phenotype likely due to defects in cell proliferation."
- "PATZ1/MAZR is a crucial repressor of CD8 gene expression at the CD4−/CD8− double-negative stage of T cell development, by keeping the local chromatin in a condensed state."
- "A significant number of both heterozygous and homozygous Patz1-knockout mice developed neoplastic lesions, including lymphomas, hepatocellular carcinomas, and rare tumors."

(These are retrieved from the MGI phenotype record and from the Fedele/Crescenzi/Cerchia review framework, PMID 29186807. The specific sentences above were returned as literature statements via search rather than from an abstract I fetched in full; they should be re-verified against the individual primary papers before being entered as evidence items with PMIDs.)

### Phenotype recapitulation and limitations

**Recapitulation: zero.** *Patz1* **knockout** mice model **loss** of PATZ1 function. The sarcoma is driven by a **gain-of-function neomorph** that retains PATZ1's DNA-binding domain while swapping its repressor domain for a strong activator. Mechanistically these are close to opposite perturbations. That *Patz1*-null mice develop lymphomas and hepatocellular carcinomas — tumour types with no relationship to this sarcoma — underlines the point: the knockout models PATZ1's tumour-suppressor face, while the fusion engages its oncogenic face.

**Limitations of the available models for this disease:**
- No model expresses the fusion protein.
- No model reproduces the thoracoabdominal soft-tissue localisation, the fibromyxoid/microcystic architecture, or the polyphenotypic immunophenotype that define the human tumour.
- No model can be used to test therapeutic hypotheses (e.g. CDK4/6 inhibition in CDKN2A-deleted tumours).
- The human-specific *EWSR1*–*PATZ1* genomic proximity on 22q12.2 that makes the fusion possible is not replicated by mouse synteny, so a spontaneous model will not arise; a conditional knock-in would have to be engineered deliberately.

### Research applications

With no disease model, the field is **purely observational**: case series, immunohistochemical marker validation, methylation and expression profiling of human tumour tissue. Every mechanistic statement in Section 6 downstream of the protein domain structure is an inference awaiting a model to test it.

### Resources

MGI (*Patz1*, MGI:1891832; 53 IMSR-available lines), IMSR, Cellosaurus (no fusion-positive line), DepMap (no EWSR1::PATZ1 line). The highest-value missing resource is a **conditional *Ewsr1::Patz1* knock-in mouse or a fusion-positive patient-derived model** — without one, the mechanism cannot be tested and no rational therapy can be developed.

---

## Summary of Evidence Sources

**Primary human clinical evidence (case series — the backbone of this report):**

| PMID | Citation | n | Contribution |
|---|---|---|---|
| 10949935 | Mastrangelo T, et al. *Oncogene* 2000;19(33):3799–3804. doi:10.1038/sj.onc.1203762 | 1 | Original cloning; fusion architecture; cryptic 22q inversion |
| 31189996 | Bridge JA, Sumegi J, Druta M, et al. *Mod Pathol* 2019;32(11):1593–1604. doi:10.1038/s41379-019-0301-1 | 11 | Chest wall predilection; CDKN2A 71%; pseudoexon insertion |
| 32362012 | Tsuda Y, Zhang L, Meyers P, et al. *Genes Chromosomes Cancer* 2020;59(9):525–534. doi:10.1002/gcc.22857 | 3 (of 240) | Relative frequency within round cell sarcoma; all extraskeletal |
| 33012788 | Michal M, Rubin BP, Agaimy A, et al. *Mod Pathol* 2021;34(4):770–785. doi:10.1038/s41379-020-00684-8 (correction: PMID 34112958) | 9 | Largest IHC/outcome characterisation; chemotherapy ineffective; indolent subset |
| 38043789 | Dehner CA, Torres-Mora J, Gupta S, et al. *Mod Pathol* 2024;37(2):100400. doi:10.1016/j.modpat.2023.100400 | 17 | Largest series; breakpoint distribution; no CDKN2A/TP53/MDM2; favourable outcomes |
| 42270011 | Gildenberg MS, Folpe AL, Charville GW, et al. *Mod Pathol* 2026;39(8):101021. doi:10.1016/j.modpat.2026.101021 | 14 (+519 controls) | PATZ1 IHC 86% sensitive, 95% specific; FISH unreliability |

**Case reports:** PMID 33077252 (*Ann Pathol* 2021); PMID 33459994 (*Head Neck Pathol* 2021, paediatric, FISH-negative); PMID 38645952 (*Radiol Case Rep* 2024, carbon ion RT); PMID 40787192 (*Cureus* 2025, indolent + literature review); PMID 42307276 (*Int J Surg Pathol* 2026, misdiagnosis).

**Reviews and classification:** PMID 42839882 (WHO STB6, 2026); PMID 38280658 (*Hum Pathol* 2024); PMID 38278606 (*Surg Pathol Clin* 2024); PMID 41093144 (*Mod Pathol* 2026); PMID 39576278 (*Virchows Arch* 2025); PMID 29186807 (PATZ1 biology, *Int J Mol Sci* 2017); PMID 40932507 (PATZ1 and metabolism, *J Cancer Res Clin Oncol* 2025).

**CNS *PATZ1*-fused tumours (separate entity, cited for mechanism and contrast):** PMID 29679497 (*Brain Pathol* 2019); PMID 34417833 (*Acta Neuropathol* 2021); PMID 38007157 (*Mod Pathol* 2024, chromothripsis); PMID 43079711 (*Brain Pathol* 2026, methylation subtypes); PMID 40575153 (*Front Oncol* 2025).

**Differential-diagnosis tools:** PMID 40230184 (PKC βII); PMID 39381843 (DUX4 IHC); PMID 42125688 (*Front Oncol* 2026, Ewing vs non-Ewing).

**Databases consulted:** MONDO/OLS4, NCI Thesaurus, MedGen, HGNC, HPO, UBERON, Cell Ontology, Gene Ontology, ChEBI, MGI, Cellosaurus, ClinicalTrials.gov, Europe PMC, NCBI E-utilities.

**Resources I attempted but could not retrieve in this session** (so no claims rest on them): PathologyOutlines (HTTP 429), Atlas of Genetics and Cytogenetics in Oncology (HTTP 403), Orphanet (bot-verification page), PubMed HTML interface (cookie wall — worked around via Europe PMC and E-utilities). Consequently, **Orphanet and ICD-11/MeSH identifiers for this entity remain unverified**, and the ICD-O code 9366/3 is reported only from secondary web sources.

---

## Principal Knowledge Gaps

For knowledge-base curation, these are the fields where "no data" is the accurate value rather than a search failure:

1. **No incidence or prevalence estimate** — no registry, no SEER code; ~40–60 published cases total.
2. **No functional/mechanistic study of the EWSR1::PATZ1 protein** in any system — the entire mechanism is inferred from domain architecture.
3. **No model organism, cell line, PDX, or organoid** bearing the fusion.
4. **Unresolved CDKN2A discrepancy** between series (71% vs 50% vs 0%) — likely the key to the bimodal prognosis, untested.
5. **No methylation class** for the soft-tissue entity (unlike its CNS counterpart and unlike CIC/BCOR sarcomas).
6. **No prospective trial, no targeted therapy, no validated prognostic biomarker.**
7. **No quality-of-life, disability, or patient-reported outcome data** of any kind.
8. **Follow-up is too short** (medians 13.5–38 months) to state survival rates, given documented metastasis at 36–48 months.

Sources:
- [Europe PMC REST API](https://www.ebi.ac.uk/europepmc/webservices/rest/) — verbatim abstracts for all cited PMIDs
- [MONDO:0958300 via EBI OLS4](https://www.ebi.ac.uk/ols4/api/search?q=MONDO:0958300&ontology=mondo)
- [MedGen C5555053](https://www.ncbi.nlm.nih.gov/medgen/1791494)
- [HGNC PATZ1](https://rest.genenames.org/fetch/symbol/PATZ1) · [HGNC EWSR1](https://rest.genenames.org/fetch/symbol/EWSR1)
- [WHO STB6, PMC13742349](https://pmc.ncbi.nlm.nih.gov/articles/PMC13742349)
- [Haddad et al., Cureus 2025, PMC12335334](https://pmc.ncbi.nlm.nih.gov/articles/PMC12335334/)
- [Tsuda et al., PMC7372700](https://pmc.ncbi.nlm.nih.gov/articles/PMC7372700/)
- [MGI Patz1 (MGI:1891832)](https://www.informatics.jax.org/marker/MGI:1891832)
- [Cellosaurus PATZ1 search](https://www.cellosaurus.org/search?query=PATZ1)
- [ClinicalTrials.gov API](https://clinicaltrials.gov/api/v2/studies?query.term=PATZ1)
- [EBI OLS4](https://www.ebi.ac.uk/ols4/) — HPO, UBERON, CL, GO, CHEBI, NCIT term lookups

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 42 |
| Resolved | 42 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 35 |
| Quoted claims found in source | 27 |
| Quoted claims **not** found in source | 8 |
| References weighed for topical relevance | 42 |
| On topic | 27 |
| Off topic | 1 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:29186807` *(abstract only)*: "involved in a variety of biological processes (i.e., embryogenesis, stemness, apoptosis, senescence, proliferation, T-lymphocyte differentiation)"
  - closest text in source: "Since that time accumulating evidences have shown its involvement in a variety of biological processes (i.e., embryogenesis, stemness, apoptosis, senescence, proliferation, T-lymphocyte differentiation) and human diseases"
- `PMID:38007157` *(abstract only)*: "genes implicated in **epithelial-mesenchymal transition and extracellular matrix composition** were enriched in the subgroup associated to the [sarcomatous] phenotype"
  - closest text in source: "Interestingly, genes implicated in epithelial-mesenchymal transition and extracellular matrix composition were enriched in the subgroup associated to the SM phenotype"
- `PMID:40787192` *(abstract only)*: "nonspecific and can mimic other abdominal wall lesions, such as desmoid tumors, hematoma, or metastasis"
  - closest text in source: "We report the case of a 57-year-old man presenting with a 6.5 cm right abdominal wall mass incidentally discovered on CT imaging performed for choledocholithiasis"
- `PMID:33012788` *(abstract only)*: "Two patients had no recurrence or metastasis 19 months after diagnosis. Four patients developed multifocal pleural or pulmonary metastasis … One of the four patients was free of disease 60 months after diagnosis, two patients were alive with disease at 18 and 60 months, respectively."
  - closest text in source: "One of the four patients was free of disease 60 months after diagnosis, two patients were alive with disease at 18 and 60 months, respectively"
- `PMID:40787192` *(abstract only)*: "secondary driver mutations, particularly involving CDKN2A … correlat[e] with a poorer prognosis"
  - Text part not found as substring: 'secondary driver mutations, particularly involving CDKN2A … correlat with a poorer prognosis' (note: only abstract available for PMID:40787192, full text may contain this excerpt)
- `PMID:43079711` *(abstract only)*: "CNS PATZ1-fused tumors showed **superior outcomes compared to peripheral sarcomas**"
  - closest text in source: "Survival analysis showed that CNS PATZ1-fused tumors, particularly CNS-PATZ1-NET, had better outcomes than peripheral PATZ1 sarcomas"
- `PMID:42307276` *(abstract only)*: "emphasiz[e] the need for further large collaborative studies to establish optimal prognostic implications and management strategies for this rare entity"
  - closest text in source: "These patients underscore the diagnostic challenges and therapeutic uncertainties surrounding EWSR1::PATZ1 fusion sarcomas, emphasizing the need for further large collaborative studies to establish optimal prognostic implications and management strategies for this rare entity."
- `PMID:43079711` *(abstract only)*: "CNS PATZ1-fused tumors showed superior outcomes compared to peripheral sarcomas"
  - closest text in source: "Survival analysis showed that CNS PATZ1-fused tumors, particularly CNS-PATZ1-NET, had better outcomes than peripheral PATZ1 sarcomas"

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:38956197` (1 mention) - Benefits for children with suspected cancer from routine whole-genome sequencing.
  - shared terms: patient, tumor

Weighed against this report's own most characteristic terms: `patz1`, `sarcoma`, `tumour`, `fusion`, `entity`, `disease`, `ewsr1`, `cell`, `soft-tissue`, `serie`, `dehner`, `cns`, `gene`, `sarcomas`, `patient`, `tumor`, `michal`, `exist`, `tissue`, `round`.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 45 |
| Resolved | 42 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 2 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 19 |
| Terms named correctly | 18 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `NCIT:C17563` (2 mentions) - the report calls it "FISH, EWSR1 break-apart"; NCIT calls it **Fluorescence In Situ Hybridization**

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `MGI:1891832` (7 mentions), reported as "Patz1"