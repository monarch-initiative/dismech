---
provider: claude_code
model: claude-haiku-4-5-20251001, claude-opus-5[1m]
cached: false
start_time: '2026-12-30T02:02:56.706210'
end_time: '2026-12-30T02:20:39.805965'
duration_seconds: 1063.1
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Ossifying Fibromyxoid Tumor
  mondo_id: MONDO:0006330
  category: Cancer
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: OFMT; ossifying fibromyxoid neoplasm; ossifying fibromyxoid tumor (morphologic
    abnormality); ossifying fibromyxoid tumour (morphologic abnormality); ossifying
    fibromyxoma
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
  web_search_requests: 14
  num_turns: 100
  total_cost_usd: 6.107630500000003
  session_id: adc5047b-3768-4107-94cb-b016afeefd8e
  stop_reason: end_turn
  tool_calls: 99
  retrieval_calls: 99
  assistant_text_blocks: 4
citation_count: 36
reference_validation:
  total_references: 92
  verified: 92
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 92
  on_topic: 53
  off_topic: 2
  off_topic_references:
  - PMID:23142980
  - PMID:41531023
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 75
  verified: 60
  not_found: 0
  obsolete: 0
  unverifiable: 10
  confabulation_rate: 0.0
  labels_checked: 59
  labels_matching: 59
  not_configured: 5
  not_configured_terms:
  - DOID:2685
  - EFO:1000408
  - ORPHA:435329
  - ORPHA:2029
  - OMIA:000388
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Ossifying Fibromyxoid Tumor
- **MONDO ID:** MONDO:0006330 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** OFMT; ossifying fibromyxoid neoplasm; ossifying fibromyxoid tumor (morphologic abnormality); ossifying fibromyxoid tumour (morphologic abnormality); ossifying fibromyxoma
- **Category:** Cancer

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Ossifying Fibromyxoid Tumor** covering all of the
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

I'll research this comprehensively. Let me start by loading my search tools.

Let me retrieve the primary literature and ontology records in parallel.

PubMed's HTML is blocked; using the NCBI E-utilities API instead.

# Ossifying Fibromyxoid Tumor (MONDO:0006330) — Comprehensive Disease Characteristics Report

**Scope note / interpretation of ambiguity.** The template records "causal gene(s): not recorded." Retrieval in this session establishes that OFMT is a **fusion-driven somatic neoplasm**, and that the recurrent driver gene is **`HGNC:8919` (PHF1)** at 6p21.32, most often fused to *EP400*, with alternative partners (*MEAF6*, *TFE3*, *EPC1*, *TP53*, others) and an alternative, fusion-partner-independent group driven by *BCOR*/*BCORL1*/*SUZ12* rearrangements. There is **no germline Mendelian gene, no OMIM entry, and no Orphanet entry** for this disease that I could retrieve (searches below). All identifiers used are the ones supplied (MONDO:0006330), confirmed against MONDO/NCIT/MedGen. Sections where retrieval was insufficient are flagged explicitly rather than filled from memory.

---

## 1. Disease Information

### Overview

Ossifying fibromyxoid tumor (OFMT) is a rare soft-tissue neoplasm of **uncertain line of differentiation** and **intermediate (rarely metastasizing) biologic potential**. MONDO's definition, retrieved from the EBI Ontology Lookup Service, reads: *"A rare soft tissue tumor of uncertain lineage characterized by the presence of neoplastic spindle to round cells forming cords in a fibromyxoid stroma."* Metaplastic bone formation occurs and most patients present with painless subcutaneous masses ([MONDO:0006330, OLS4](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0006330); identical wording in [NCIT:C6582](https://www.ebi.ac.uk/ols4/api/ontologies/ncit/terms?obo_id=NCIT:C6582) and [MedGen 226846](https://www.ncbi.nlm.nih.gov/medgen/226846)).

The entity was defined in 1989 by Enzinger, Weiss and Liang at the AFIP: *"We describe 59 cases of a microscopically unique neoplasm that has not been previously reported… Until this issue is resolved, we prefer the descriptive and less committal designation of 'ossifying fibromyxoid tumor of soft parts.'"* (PMID 2476942; Am J Surg Pathol 1989;13(10):817–27; DOI 10.1097/00000478-198910000-00001).

Schneider, Fisher and Thway summarize the modern concept: OFMT is *"a soft tissue neoplasm of uncertain differentiation and intermediate (rarely metastasizing) biologic potential, with typical morphologic features, of an encapsulated, lobulated tumor comprising uniform polygonal cells within fibromyxoid stroma, which is surrounded by or contains metaplastic bone, classically as a peripheral rim of lamellar bone"* (PMID 26732302; Ann Diagn Pathol 2016;20:52–8; DOI 10.1016/j.anndiagpath.2015.11.002).

The most recent comprehensive review (PMID 41531320; Chatzopoulos K, Syrnioti A, Yakoub M, Linos K. *J Pathol Transl Med* 2026;60(1):6–19; DOI 10.4132/jptm.2025.10.02; published online 14 Jan 2026) states: *"Ossifying fibromyxoid tumor (OFMT) is a rare mesenchymal neoplasm first described in 1989. It typically arises in the superficial soft tissues of the extremities as a slow-growing, painless mass… Molecularly, most OFMTs harbor PHF1 rearrangements, commonly involving fusion partners such as EP400, MEAF6, or TFE3."*

### Key identifiers (all retrieved this session)

| Resource | Identifier |
|---|---|
| MONDO | `MONDO:0006330 (Ossifying fibromyxoid tumor)` |
| NCI Thesaurus | `NCIT:C6582 (Ossifying Fibromyxoid Tumor)` |
| NCIT (malignant variant) | `NCIT:C121774 (Malignant Ossifying Fibromyxoid Tumor)` |
| Disease Ontology | DOID:2685 |
| EFO | EFO:1000408 |
| ICD-O-3 | **8842/0** |
| MedGen | 226846 |
| UMLS CUI | C1266128 |
| SNOMED CT | 404076001 (MedGen also lists 128745002) |
| OncoTree | OFMT |
| ICD-11 | **2F7C & XH1DA7** — retrieved via secondary web indexes only, *not* directly from the WHO ICD-11 browser; treat as moderate confidence |
| OMIM | **None found.** No OMIM phenotype entry was retrieved for this disease. |
| Orphanet | **None found.** Targeted searches (including `site:orpha.net`) returned only *familial ossifying fibroma* (ORPHA:435329) and *multiple non-ossifying fibromatosis* (ORPHA:2029), not OFMT. |
| MeSH | **Not retrieved.** No dedicated MeSH descriptor was confirmed. |

A closely related MONDO sibling, `MONDO:0004529 (Non-Ossifying Fibromyxoid Tumor)`, exists for morphologically identical tumors lacking metaplastic bone (OLS4 search).

### Synonyms (MONDO/NCIT/MedGen, retrieved)

OFMT (abbreviation); ossifying fibromyxoid neoplasm; ossifying fibromyxoid tumour (UK spelling); ossifying fibromyxoma. Older literature also uses **"ossifying fibromyxoid tumor of soft parts"** (Enzinger 1989) and **"OFT"** (Miettinen 2008, PMID 18469710).

### Nature of the evidence base

Information for OFMT is **almost entirely derived from individual-patient sources** — institutional and consultation-file case series, single case reports, and molecular series — not from aggregated population registries. The three largest classical series are consultation/archival cohorts (n=59, n=70, n=104; PMIDs 2476942, 12657926, 18469710). There is **no EHR-derived, registry-derived or population-based incidence dataset** that I could retrieve; a targeted PubMed query combining OFMT with "incidence/epidemiology/prevalence/population-based" returned only 3 records, none of which were epidemiological studies of OFMT.

---

## 2. Etiology

### Disease causal factors

OFMT is a **somatic, fusion-driven mesenchymal neoplasm**. The initiating event is a balanced chromosomal rearrangement producing an in-frame chimeric gene that joins a chromatin-regulatory module to a Polycomb-pathway component.

The founding observation: *"cytogenetic analysis identified different structural rearrangements of chromosome band 6p21 in tumor cells from three cases of OFMT… Mapping of the 6p21 breakpoint by fluorescence in situ hybridization (FISH) indicated that the PHF1 gene was rearranged in all three cases. Further FISH, 5'-rapid amplification of cDNA ends, and RT-PCR analyses disclosed an EP400/PHF1 fusion transcript"* (Gebre-Medhin S *et al.*, PMID 22796436; Am J Pathol 2012;181(3):1069–77; DOI 10.1016/j.ajpath.2012.05.030). The same paper concludes: *"the results indicate that deregulation of PRC2 target genes is crucial for OFMT development."*

Antonescu *et al.* extended this: *"With these additional gene fusions, 33/39 (85%) of OFMTs demonstrated recurrent gene rearrangements… The most common abnormality is PHF1 gene rearrangement (80%), being present in benign, atypical and malignant lesions, with fusion to EP400 in 44% of cases"* (PMID 24285434; Genes Chromosomes Cancer 2014;53(2):183–93; DOI 10.1002/gcc.22132).

**No environmental, infectious, occupational or lifestyle cause has been identified or proposed in any source retrieved.** No chemical, radiation, or toxicant exposure has been linked to OFMT in the retrieved literature.

### Risk factors

**Genetic risk factors.** The only genetic lesions established are **somatic** structural rearrangements (Section 4). Specifically:
- No germline susceptibility variant, no familial clustering, and no cancer-predisposition syndrome association was found. A targeted PubMed search combining OFMT with "familial OR germline OR congenital OR pediatric" returned 12 records, none describing a familial or germline-predisposed case.
- No GWAS, PheGenI, or susceptibility-locus data exist for OFMT (searched; none retrieved).

**Demographic risk factors (the only reproducible ones).**
- **Male sex**: 38 M / 21 F (Enzinger 1989, PMID 2476942); 64 M / 40 F (Miettinen 2008, PMID 18469710); 29 M / 17 F (Graham 2011, PMID 21997683); 23 M / 18 F (Graham 2013, PMID 23887158). The 2026 review gives a male-to-female ratio of **1.5:1 to 1.7:1** (PMID 41531320).
- **Middle age**: median 49–55 years across series (see Section 9).

**Protective factors.** None identified. No genetic protective allele, dietary, lifestyle or chemopreventive factor has been described for OFMT in any source retrieved. gnomAD-type allele-frequency reasoning is **not applicable**, because the driver lesions are somatic fusions, not inherited variants.

**Gene–environment interactions.** **No data.** No CTD, PheGenI or GxE evidence for OFMT was retrieved.

---

## 3. Phenotypes

### Core presenting phenotype

The dominant clinical phenotype is a **long-standing, slow-growing, painless subcutaneous or deep soft-tissue mass**. The 2026 review states OFMT *"typically manifests as a long-existing, slow-growing, painless mass, with a median duration of ~4 years before patients seek medical attention"* (PMID 41531320). Enzinger's original description: *"It presented in most cases as a small, painless, well-circumscribed mass (median, 4 cm) in subcutis or muscle"* (PMID 2476942).

Individual cases document extraordinarily long histories: 20 years (thigh; PMID 42729329, Wang & Li, *Front Oncol* 2026, DOI 10.3389/fonc.2026.1880459), 20 years (hip, 20 × 16 cm; PMID 42516062, DOI 10.1177/00031348261468316), 30 years (small finger; PMID 42453478, DOI 10.1093/jscr/rjag573), and 10 years (back; PMID 40927155, DOI 10.4103/ijnm.ijnm_28_25).

### Phenotype table with suggested ontology terms

| Phenotype | Type | HPO suggestion | Onset / course | Frequency (source) |
|---|---|---|---|---|
| Painless subcutaneous mass/nodule | Clinical sign | `HP:0001482 (Subcutaneous nodule)`; `HP:0031459 (Soft tissue neoplasm)` | Adult; insidious, slowly progressive over years | Near-universal presenting feature (PMID 2476942; 41531320) |
| Soft-tissue neoplasm of a limb | Clinical sign | `HP:6000840 (Localized soft-tissue swelling on extremity)` | Adult | 40/59 extremity in Enzinger 1989 (PMID 2476942); 30/46 extremity in Graham 2011 (PMID 21997683) |
| Sarcoma / soft tissue sarcoma (malignant variant) | Clinical sign | `HP:0100242 (Sarcoma)`; `HP:0030448 (Soft tissue sarcoma)` | Adult | 15/46 (32%) malignant in Graham 2011 (PMID 21997683) |
| Metaplastic peripheral lamellar bone shell | Physical/pathologic manifestation | `HP:0011986 (Ectopic ossification)`; `HP:0011987 (Ectopic ossification in muscle tissue)` for intramuscular lesions | Present at diagnosis | 48/59 (81%) Enzinger 1989 (PMID 2476942); 44/70 (63%) Folpe & Weiss 2003 (PMID 12657926) |
| Pain / symptomatic mass | Symptom | `HP:0002653 (Bone pain)` only where bone is involved; general pain term not retrieved | Later in course; often with rapid enlargement | Minority; e.g. painful hypothenar mass (PMID 43180596) |
| Neurovascular compression (digit) | Clinical sign | — (no retrieved HP term) | Late, after decades | Case-level (PMID 42453478) |
| Spinal cord compression: paresthesia + leg weakness | Neurologic sign | — (no retrieved HP term) | Subacute, with extradural tumor | Rare; spinal OFMT (PMID 37218126) |
| Headache (intracranial OFMT) | Symptom | — | Subacute | Rare; single reported primary intracranial malignant case (PMID 34992905) |
| Skin ulceration over tumor | Clinical sign | `HP:0200036 (Skin nodule)` nearest retrieved | Very late | Rare (PMID 42729329) |
| Lytic bone destruction / primary bone OFMT | Radiologic sign | `HP:0010622 (Neoplasm of the skeletal system)` | At presentation | Exceptional; 2 cases (PMID 33179613) |
| Pulmonary metastasis | Clinical sign | `HP:0100526 (Neoplasm of the lung)`; `HP:0100606 (Neoplasm of the respiratory system)` | Late; months to 19 years | Lung is the dominant metastatic site (PMID 40151688) |
| **Tumor-induced osteomalacia** (paraneoplastic, FGF23) | Laboratory + clinical | `HP:0002749 (Osteomalacia)`; `HP:0002148 (Hypophosphatemia)`; `HP:0000117 (Renal phosphate wasting)`; `HP:0100036 (Pseudo-fractures)`; `HP:0033987 (Phosphaturic mesenchymal tumor)` as the related concept | Chronic, >20 years in one case | Rare; ≥2 reported cases (PMID 31423395; PMID 34221518) |

### Phenotype characteristics

- **Age of onset:** adult-onset. Range 14–79 y (Enzinger 1989, PMID 2476942); 14–83 y (Folpe & Weiss 2003, PMID 12657926); 21–81 y (Miettinen 2008, PMID 18469710). A head-and-neck systematic review records a range of **3 weeks to 88 years** with median 47 (PMID 40361436), so congenital/neonatal presentation is documented but exceptional.
- **Severity:** variable and tightly coupled to histologic grade. Typical OFMT behaves indolently; malignant OFMT behaves as a sarcoma.
- **Progression:** characteristically **very slow and insidious**, measured in years to decades, with occasional abrupt acceleration (rapid enlargement and ulceration after a 20-year plateau, PMID 42729329).
- **Frequency among affected individuals:** the mass itself is universal; ossification is present in 63–81%; S100 positivity in 60–94% (Section 10).

### Quality-of-life impact

**No formal QoL instrument data (EQ-5D, SF-36, PROMIS) exist for OFMT** — none was retrievable. Functional impact must be inferred from case-level reporting: difficulty sitting from a 20 × 16 cm hip mass (PMID 42516062); symptomatic neurovascular compression of a finger (PMID 42453478); leg weakness and arm paresthesia from extradural spinal disease, with death from sepsis 21 months after diagnosis (PMID 37218126); >20-year history of bone fractures and pain in tumor-induced osteomalacia, resolved by resection (PMID 34221518).

---

## 4. Genetic / Molecular Information

### Causal genes

**Primary driver: `HGNC:8919` (PHF1)** — PHD finger protein 1; cytoband **6p21.32**; Ensembl ENSG00000112511; NCBI Gene 5252; UniProt O43189; alias symbols **PCL1**, MTF2L2, TDRD19C ("polycomb-like 1", "tudor domain containing 19C") (retrieved from [HGNC REST](https://rest.genenames.org/fetch/symbol/PHF1) and NCBI Gene esummary). NCBI Gene summary for human PHF1: *"A polycomb group protein component of an H3K27-specific methyltransferase complex involved in homeotic gene repression. Also recruited to double-strand breaks."*

**No OMIM phenotype entry links PHF1 to OFMT** (none retrieved).

Fusion-partner and secondary genes, with HGNC IDs retrieved this session:

| Gene | HGNC ID | Role in OFMT |
|---|---|---|
| EP400 | HGNC:11958 | Most frequent PHF1 partner |
| MEAF6 | HGNC:25674 | PHF1 and SUZ12/BCOR partner |
| EPC1 | HGNC:19876 | PHF1, SUZ12, BMI1, PHC1 partner |
| TFE3 | HGNC:11752 | PHF1::TFE3 subset |
| BCOR | HGNC:20893 | ZC3H7B::BCOR, MEAF6::BCOR, BCOR-ITD |
| ZC3H7B | HGNC:30869 | ZC3H7B::BCOR |
| SUZ12 | HGNC:17101 | MEAF6::SUZ12, EPC1::SUZ12 |
| RB1 | HGNC:9884 | Progression-associated loss |
| SMARCB1 | HGNC:11103 | 22q loss, mosaic INI1 loss |

### Pathogenic variants — type, classification, origin

**Variant class: somatic balanced structural rearrangements producing in-frame gene fusions.** These are *not* SNVs/indels and **ACMG/AMP germline classification does not apply**; they are somatic driver fusions. There is **no allele frequency in gnomAD/1000 Genomes/TOPMed** for these lesions because they are acquired, tumor-restricted events.

**Frequency of PHF1 rearrangement by method and cohort:**

| Study | n | PHF1 rearranged | Notes |
|---|---|---|---|
| Gebre-Medhin 2012 (PMID 22796436) | 3 cytogenetic + 13 FISH | 3/3; then 4/4 typical, 2/3 atypical, 1/6 malignant | First description |
| Graham 2013 (PMID 23887158) | 41 | **20/41 (49%)** — 43% typical, 50% atypical, 52% malignant | FISH break-apart |
| Antonescu 2014 (PMID 24285434) | 39 | **PHF1 80%**; any recurrent rearrangement **85%** | EP400 partner in 44% |
| Hofvander 2020 (PMID 31932680) | 37 | fusion transcripts in **>80%** | RNA sequencing |
| Pozas 2025 (PMID 39809106) | 23 (NGS subset) | **83%** | Clinical cohort |

**Catalogue of fusions reported (all somatic):**

*PHF1 as one partner:*
- **EP400::PHF1 / PHF1::EP400** — the single commonest; ~44% of cases (PMID 24285434); ~40% (PMID 26732302). Breakpoint example: PHF1 intron 1 (PMID 33179613); a submandibular case with PHF1::EP400 confirmed by NGS (PMID 41068353).
- **MEAF6::PHF1** and **EPC1::PHF1** — first described by RNA-seq/FusionSeq (PMID 24285434); EPC1::PHF1 also in primary bone OFMT, PHF1 intron 1–EPC1 exon 10 (PMID 33179613).
- **PHF1::TFE3** — *"In two cases, RNA sequencing identified a fusion transcript composed of PHF1 exon 11 fused to TFE3 exon 3, whereas in a third case PHF1 exon 12 was fused to TFE3 exon 7"* (Suurmeijer AJH *et al.*, PMID 30920708; Genes Chromosomes Cancer 2019; DOI 10.1002/gcc.22755). Independently confirmed with PHF1 exon 12–TFE3 exon 7 (PMID 34560087).
- **TP53::PHF1** — three malignant cases (Bigot NJ *et al.*, PMID 40400416; Histopathology 2025;87(2):332–337; DOI 10.1111/his.15471 — published as a Letter, **no abstract available**).
- **PHF1::FOXR2**, **PHF1::HCFC1**, **CREBZF::PHF1**, **JAZF1::PHF1**, **FOXR1** — listed in the 2026 review (PMID 41531320).
- **AFF3::PHF1, PHF1::KLF15, PHF1::PRKAG1, CREBBP::PHF1** — novel, Klubíčková *et al.* (PMID 42302912).
- **BRD8::PHF1 / PHF1::BRD8** — reported in uterine mesenchymal neoplasms with OFMT-like morphology and ossification (PMID 40674753; PMID 33975123), illustrating the OFMT–endometrial stromal tumor molecular continuum.

*Non-PHF1 fusions:*
- **ZC3H7B::BCOR** — first in OFMT by Antonescu 2014 (PMID 24285434); *"ZC3H7B-BCOR and MEAF6-PHF1 fusions occurred predominantly in S100 protein-negative and malignant OFMT."* Exon-level variants reported: ZC3H7B ex10::BCOR ex6 (most common), ZC3H7B ex12::BCOR ex7, ZC3H7B ex12::BCOR ex6, plus a **ZC3H7A ex10::BCOR ex6** (PMID 40705064).
- **MEAF6::SUZ12** — *"both of these partner genes are involved in histone modification"* (Killian K *et al.*, PMID 33840146; Genes Chromosomes Cancer 2021; DOI 10.1002/gcc.22951).
- **EPC1::SUZ12, CREBBP::BCORL1, KDM2A::WWTR1, CSMD1::MEAF6, EPC1::PHC1** (PMID 41531320); **CSMD1-MEAF6** was novel in Hofvander 2020 (PMID 31932680).
- **EPC1::BMI1, MEAF6::BCOR, EP300::BCORL1** — novel in Klubíčková 2026 (PMID 42302912).
- **BCOR internal tandem duplication (ITD)** — a malignant pediatric OFMT (McEvoy MT *et al.*, PMID 36102745; Pediatr Blood Cancer 2023; DOI 10.1002/pbc.29972 — abstract not retrievable through E-utilities).

**Non-fusion somatic variants:** a recurrent/metastatic elbow OFMT carried *"a rare mutation in PIK3CA"* — **PIK3CA c.1624G>A** — identified by NGS at recurrence (PMID 41631183; Respir Med Case Rep 2026; DOI 10.1016/j.rmcr.2026.102375). This is a single case, not an established recurrent OFMT alteration.

**Functional consequence:** gain-of-function chimeric transcription/chromatin regulators (not loss of function of PHF1 per se). See Section 6.

### Modifier genes / progression-associated genes

- **RB1 loss** — *"loss of the RB1 gene was restricted to atypical/malignant OFMTs, occurring in one-third of the cases"* (Hofvander J *et al.*, PMID 31932680; Mod Pathol 2020; DOI 10.1038/s41379-020-0457-8).
- **SMARCB1 / 22q loss** — *"FISH showed INI-1 deletion in 5 of 7 (71%) cases… Loss of INI-1 or other genes on 22q is likely important in the pathogenesis of these rare tumors"* (Graham RP *et al.*, PMID 21997683; Am J Surg Pathol 2011;35(11):1615–25; DOI 10.1097/PAS.0b013e3182284a3f). Correspondingly, INI-1 was *"lost in mosaic pattern in 14 of 19, 74%"* by immunohistochemistry.

No classical disease-severity modifier gene in the Mendelian sense has been defined.

### Epigenetic information

Epigenetics is the **central mechanism**, not a secondary layer, in OFMT (Section 6). Two specific lines of evidence:

1. **DNA methylation profiling** — *"DNA methylation profiling distinguished ZC3H7B::BCOR-rearranged cases from other fusion-positive OFMT cases. The former group clustered closely with a subset of high-grade endometrial stromal sarcomas"* (Klubíčková N *et al.*, PMID 42302912; Mod Pathol 2026; DOI 10.1016/j.modpat.2026.101025). Methylation profiling was also applied to a case of late metastasis (PMID 41225763).
2. **Chromatin accessibility** — *"The genes showing differentially higher expression in fusion-expressing cells paralleled increased chromatin accessibility, as revealed by ATAC sequencing. Thus, the present study suggests that OFMT develops through gene fusions that have extensive epigenetic consequences"* (PMID 31932680).

I found **no ENCODE/Roadmap/DiseaseMeth entry specific to OFMT.**

### Chromosomal abnormalities

- **6p21 structural rearrangements** — the defining cytogenetic lesion; karyotypes in three index cases showed different structural rearrangements of 6p21, all mapping to PHF1 (PMID 22796436).
- **t(X;6)(p11;p21)** — the PHF1–TFE3 translocation; documented karyotypically in a related PHF1::TFE3 tumor as `46,Y,t(X;6)(p11;p21)` (PMID 31467228).
- **Hemizygous deletion of chromosome 22/22q** with SMARCB1 loss (PMID 21997683; PMID 41531320).
- **Complex karyotypes and extensive copy-number imbalance** in atypical/malignant lesions: *"Genomic imbalances showed a progression-related pattern, with more extensive copy number changes among atypical/malignant lesions than among typical OFMTs"* (PMID 31932680).

---

## 5. Environmental Information

- **Environmental factors:** **None identified.** No toxin, radiation, pollutant, or occupational exposure has been associated with OFMT in any retrieved source. No CTD or EPA linkage retrieved.
- **Lifestyle factors:** **None identified.** No smoking, diet, alcohol, or exercise association retrieved.
- **Infectious agents:** **Not applicable.** No infectious etiology. One case was *mistaken* for cutaneous tuberculosis because the superficial ossified shell caused sampling error and nonspecific acid-fast dye retention (PMID 42729329) — a diagnostic pitfall, not an etiologic association.

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain

**Step 1 — Initiating somatic rearrangement.** A balanced structural rearrangement, most often at **6p21.32**, occurs in a mesenchymal precursor cell → **results in** an in-frame chimeric gene, canonically **EP400::PHF1** (*demonstrated*: karyotype + FISH + 5′-RACE + RT-PCR, PMID 22796436; RNA-seq, PMID 24285434, 31932680).

**Step 2 — Physical merger of two antagonistic chromatin complexes.** The chimeric protein tethers a NuA4/TIP60-type acetyltransferase module to PRC2 → **leads to** assembly of a single "megacomplex." Demonstrated directly for EPC1-PHF1: *"The chimeric protein assembles a megacomplex harbouring both NuA4/TIP60 and PRC2 activities"* (Sudarshan D *et al.*, PMID 35710139; Genes Dev 2022; DOI 10.1101/gad.348982.121). Note the biochemical logic: *"While NuA4/TIP60 is a coactivator that acetylates chromatin and loads the H2A.Z histone variant, PHF1 is part of the Polycomb repressive complex 2 (PRC2) linked to transcriptional repression of key developmental genes through methylation of histone H3 on lysine 27."* Relevant GO terms: `GO:0035098 (ESC/E(Z) complex)` (the PRC2 complex term) and `GO:0035267 (NuA4 histone acetyltransferase complex)`.

**Step 3 — Mislocalization of chromatin marks.** The megacomplex → **leads to** genome-wide mislocalization of histone marks, *"in particular over an entire topologically associating domain including part of the HOXD cluster"* (PMID 35710139).

**Step 4 — Aberrant Polycomb-target gene expression.** Mark mislocalization → **results in** *"aberrant gene expression—most notably increased expression of PRC2 target genes"*, confirmed in patient samples of the related ESS (PMID 35710139). The authors generalize: *"most chromosomal translocations linked to these sarcomas use the same molecular oncogenic mechanism through a physical merge of NuA4/TIP60 and PRC2 complexes."*

**Step 5 — Opened chromatin and a distinct transcriptional program.** In OFMT tissue and in engineered fibroblasts, this → **results in** *"extensive transcriptional upregulation of genes in OFMT"*, recapitulated by EP400-PHF1, MEAF6-PHF1 and PHF1-TFE3 expression in fibroblast lines, *"suggesting that genes involved in, e.g., Wnt signaling and/or being regulated through trimethylation of lysine 27 in histone 3 (H3K27me3) are pivotal for OFMT development"*, with matching ATAC-seq accessibility gains (PMID 31932680). The gene-expression profile *"of OFMT was distinct from that of other soft tissue tumors."*

**Step 6 — Branch A: TFE3 activation.** Where the partner is *TFE3*, the fusion → **leads to** constitutive TFE3 overexpression: *"The PHF1-TFE3 fusions resulted in consistent protein TFE3 overexpression… adding OFMT as another tumor driven by TFE3 oncogenic activation pathway"* (PMID 30920708). This branch is enriched for aggressive behavior (all three malignant cases metastasized).

**Step 7 — Branch B: BCOR-family alteration.** Where the lesion is **ZC3H7B::BCOR** or **BCOR-ITD**, the chain diverges → **leads to** NTRK3 transcriptional upregulation and pan-Trk protein expression: *"ossifying fibromyxoid tumors with ZC3H7B-BCOR fusion (100%)"* showed cytoplasmic pan-Trk immunoreactivity and NTRK3 overexpression (Kao YC *et al.*, PMID 32034283; Mod Pathol 2020; DOI 10.1038/s41379-020-0495-2). This branch also carries a **distinct DNA-methylation class** clustering with high-grade endometrial stromal sarcoma, and distinct immunophenotype (cytokeratin-negative, myogenic-marker-negative, pan-Trk-positive) (PMID 42302912).

**Step 8 — Phenotypic output of the transformed cell.** The deregulated mesenchymal cell → **produces** uniform round-to-ovoid/epithelioid cells *"arranged in a cord- or nestlike pattern within a myxoid matrix"* with *"transitions toward hyaline fibrosis and focal osteoid formation"* (PMID 2476942), and an incomplete peripheral shell of lamellar bone. **Inference flag:** the specific mechanistic step linking the fusion to osteogenic/chondro-osseous metaplasia is **not demonstrated**. It is suggestive that MEAF6-PHF1 fusion has been reported in an endometrial stromal nodule *with* metaplastic bone, prompting the authors to note that *"the association between metaplastic bone formation and MEAF6-PHF1 fusion may not be limited to soft tissue tumors"* (PMID 32820570) — a correlation, not a demonstrated mechanism.

**Step 9 — Progression branch to malignancy.** Secondary genomic events accumulate → **lead to** atypical/malignant phenotype: progressive copy-number change, **RB1 loss in ~1/3 of atypical/malignant cases only** (PMID 31932680), **22q/SMARCB1 loss with mosaic INI1 loss** (PMID 21997683), and complex karyotypes (PMID 41531320). These → **result in** high cellularity, high nuclear grade and >2 MF/50 HPF, which Folpe & Weiss showed were *"significantly associated with the development of metastatic disease and local recurrence"* (p = 0.002, 0.001, 0.004 respectively; PMID 12657926).

**Step 10 — Clinical manifestation.** Local expansile growth → painless mass, pressure on overlying skin, occasional bone erosion; hematogenous dissemination in malignant variants → **lung metastasis** (PMID 40151688). *"Vascular invasion was seen in 8 cases (11%)"* (PMID 12657926).

**Step 11 — Rare paraneoplastic branch.** A minority of OFMTs secrete FGF23 → **causes** renal phosphate wasting → hypophosphatemia → osteomalacia and pseudofractures. Demonstrated clinically: a frontal-sinus OFMT with *"high serum levels of fibroblast growth factor 23 (FGF23)"* measured by ELISA, with *"complete clinical remission"* after resection (PMID 31423395); a recurrent frontal-sinus OFMT causing >20 years of fractures and pain, controlled by 60 Gy radiotherapy (PMID 34221518).

### Component detail against the checklist

- **Molecular pathways:** Polycomb/PRC2 H3K27 methylation axis (`GO:0140951 (histone H3K27 trimethyltransferase activity)`, `GO:0061628 (histone H3K27me3 reader activity)`); NuA4/TIP60 acetylation (`GO:0035267`, `GO:0062060 (NuA4 histone acetyltransferase complex binding)`); **Wnt signaling** implicated by expression profiling (PMID 31932680); **MiT/TFE3 transcriptional program** (PMID 30920708); **NTRK3** upregulation in the BCOR branch (PMID 32034283); **PI3K/AKT** in a single PIK3CA-mutant case (PMID 41631183). No KEGG/Reactome OFMT-specific pathway map was retrieved.
- **Protein dysfunction:** gain-of-function chimeras. Wild-type PHF1 function provides the mechanistic context: *"the Tudor domain of human PHF1 binds to histone H3 trimethylated at Lys36 (H3K36me3)… Binding of PHF1 to H3K36me3 inhibits the ability of the Polycomb PRC2 complex to methylate Lys27 of histone H3 in vitro and in vivo"* (Musselman CA *et al.*, PMID 23142980; Nat Struct Mol Biol 2012; DOI 10.1038/nsmb.2435; 1.9-Å crystal structure). Complementarily: *"Ectopically expressed PHF1 induced Tudor-dependent stabilization of PRC2 complexes on bulk chromatin and mediated spreading of PRC2 and H3K27me3 into H3K36me3-containing chromatin regions"* (Cai L *et al.*, PMID 23273982; Mol Cell 2013; DOI 10.1016/j.molcel.2012.11.026). UniProt O43189.
- **Cellular processes:** chromatin remodeling, transcriptional dysregulation, developmental gene (HOX) deregulation, and — downstream of RB1 loss — cell-cycle dysregulation in malignant variants.
- **Metabolic changes:** none described, except the systemic phosphate-wasting branch (Step 11).
- **Immune system involvement:** no autoimmune or immunodeficiency mechanism. Morphologically, *"pericapsular lymphocyte aggregates"* are common (PMID 41531320) — a descriptive feature, not a demonstrated pathogenic mechanism.
- **Tissue damage mechanisms:** mass effect, bone erosion, and *"central hemorrhagic infarction"* in some tumors (PMID 41531320); necrosis in 12/70 (17%) (PMID 12657926) and 11/104 (PMID 18469710).
- **Biochemical abnormalities:** hypophosphatemia and raised FGF23 in the TIO subset (PMID 31423395).
- **Transcriptomics:** gene-expression profiling on FFPE showed *"typical and malignant OFMTs to cluster together, distinct from schwannian tumors"* (PMID 21997683); RNA-seq-based profiling distinguished OFMT from other soft-tissue tumors (PMID 31932680). No GEO accession was retrieved.
- **Proteomics:** *"Proteomic study showed expression of various collagens, S-100 protein, and neuron-related proteins"*, leading to the conclusion of *"a 'scrambled' phenotype in OFMTs"* (PMID 21997683). No PRIDE/ProteomeXchange identifier retrieved.
- **Metabolomics / lipidomics:** **No data retrieved.**
- **Single-cell and spatial transcriptomics:** **No data retrieved** for OFMT.
- **Functional genomics screens (CRISPR/RNAi):** **No OFMT-specific DepMap or screen data retrieved.** The closest functional work is the fibroblast fusion-expression system of Hofvander 2020 (PMID 31932680) and the biochemical reconstitution of Sudarshan 2022 (PMID 35710139).

### Cell types and biological processes (ontology suggestions)

Lineage is formally **uncertain**; Graham 2011 concluded the phenotype is "scrambled," combining neural, Schwann-cell and cartilage-associated markers (PMID 21997683). Candidate CL terms, offered as hypotheses rather than established cell-of-origin: `CL:0000134 (mesenchymal stem cell)`, `CL:0007001 (skeletogenic cell)`, `CL:0002573 (Schwann cell)` (invoked by the historical neural hypothesis and S100/NFP/EAAT4 expression), `CL:0000062 (osteoblast)` and `CL:0007010 (preosteoblast)` for the metaplastic bone shell, and `CL:0000743 (hypertrophic chondrocyte)` for the chondroid-differentiated variant.

---

## 7. Anatomical Structures Affected

### Organ level

**Primary site — superficial and deep soft tissue, overwhelmingly of the limbs and trunk.**

| Series | Extremities | Trunk | Head & neck | Other |
|---|---|---|---|---|
| Enzinger 1989, n=59 (PMID 2476942) | 40 | 11 | 8 | — |
| Folpe & Weiss 2003, n=70 (PMID 12657926) | proximal extremities + trunk predominant | — | — | — |
| Graham 2011, n=46 (PMID 21997683) | 17 proximal + 13 distal | 5 | 9 | — |
| Graham 2013, n=41 (PMID 23887158) | upper and lower limbs | trunk | head and neck | — |

Enzinger specified the depth: *"a small, painless, well-circumscribed mass (median, 4 cm) in subcutis or muscle"* (PMID 2476942). Sbaraglia *et al.* restate it: *"It is typically located in the subcutis or in the skeletal muscles of the extremities, followed by trunk or head and neck"* (PMID 33179613).

**Unusual and visceral sites (all documented, all rare):**
- **Genitourinary tract** — kidney, ureter, perirenal soft tissue, penis; 4 molecularly confirmed cases, all male, 20–66 y: *"OFMTs… have not been reported to arise in visceral organs. We now report 4 molecularly confirmed cases of OFMT involving the genitourinary tract"* (Argani P *et al.*, PMID 37026814; Am J Surg Pathol 2023;47(6):709–716; DOI 10.1097/PAS.0000000000002036).
- **Primary bone** — rib and C5 vertebra (PMID 33179613).
- **Spine, extradural** — PMID 37218126; **paraspinal musculature and spinous processes** — PMID 40813495 (Skeletal Radiol 2026; DOI 10.1007/s00256-025-05012-2); paraspinal with spinal invasion — PMID 20801659.
- **Intracranial (brain parenchyma)** — right frontal lobe, first reported primary intracranial malignant OFMT (PMID 34992905).
- **Calvarium/skull with transcranial extension** — PMID 35855088.
- **Submandibular gland** — PMID 41068353.
- **Paranasal sinus (frontal sinus)** — PMID 31423395; PMID 34221518.
- **Hand/hypothenar eminence and finger** — PMID 43180596; PMID 42453478.
- **Retroperitoneum, breast** — listed in the 2026 review (PMID 41531320).

**Secondary organ involvement:** **lung** is the dominant metastatic target — *"Lung represents primary metastatic site, though thyroid involvement reported"* (PMID 41531320). A review of eight prior pulmonary-metastatic OFMTs found that *"approximately 20–60% of malignant OFMTs develop distant metastases, with lungs being the most common site"* (Ijiri K *et al.*, PMID 40151688; Cureus 2025;17(2):e79596; DOI 10.7759/cureus.79596). Craniospinal metastatic foci occurred in a spinal case (PMID 37218126); multiple soft-tissue metastases (thigh, gluteal region) occurred 19 years after a back primary (PMID 41225763).

**Body systems:** musculoskeletal/integumentary primarily; secondarily respiratory (metastases), nervous (compression and rare primary CNS sites), genitourinary (rare primary), and endocrine/skeletal via the FGF23 paraneoplastic branch.

### Suggested UBERON terms

`UBERON:0002072 (hypodermis)` — the subcutis, the canonical site; `UBERON:0002190 (subcutaneous adipose tissue)`; `UBERON:0013488 (panniculus adiposus)`; `UBERON:0011818 (superficial fascia)`; `UBERON:0002067 (dermis)`; `UBERON:0002199 (integument)`; `UBERON:0002101 (limb)` for the dominant anatomic region; `UBERON:0002048 (lung)` for the metastatic site.

### Tissue and cell level

Connective/soft tissue and skeletal muscle are the involved tissue compartments. The neoplastic population is *"uniform epithelioid cells embedded in a fibromyxoid matrix"* arranged in cords and nests (PMID 41531320); the accompanying osseous component is metaplastic lamellar (sometimes woven) bone. See Section 6 for CL suggestions; **no single cell of origin is established.**

### Subcellular level

The driver proteins are nuclear chromatin regulators. The applicable GO cellular-component concepts retrieved are `GO:0035098 (ESC/E(Z) complex)` and `GO:0035267 (NuA4 histone acetyltransferase complex)`; NCBI Gene additionally notes rat PHF1 is *"located in the centrosome, nucleoplasm, and double-strand break sites as part of the ESC/E(Z) complex."*

### Localization and lateralization

Lesions are **solitary and unilateral** in the overwhelming majority. Exceptions documented: **satellite nodules** (PMID 41531320; shown *not* to be a risk factor for recurrence, PMID 18469710); **multifocal** subcutaneous nodules of the back with Tc-99m MDP uptake (PMID 40927155); and a contralateral thigh lesion after three recurrences in Enzinger's series, *"presumably a metastasis"* (PMID 2476942).

---

## 8. Temporal Development

### Onset

- **Age:** adult-onset. Enzinger: *"The tumor almost exclusively affected adults (range 14-79 years)"* (PMID 2476942). Median 49 y (PMID 12657926), 50 y (PMID 18469710), 52 y (PMID 21997683), mean 55 y (PMID 23887158); the 2026 review gives median 50–52 y (PMID 41531320). Pediatric and even neonatal (3 weeks) cases exist but are exceptional (PMID 40361436).
- **Onset pattern:** **insidious and chronic**, with a median ~4-year symptom duration before presentation (PMID 41531320).

### Progression

- **Staging/grading.** The WHO (2020) framework places OFMT among **tumours of uncertain differentiation**, in the **intermediate, "rarely metastasizing"** category, and stratifies it into **typical, atypical and malignant** (per retrieved WHO-classification summaries; ICD-O 8842/0). The operative histologic criteria are those of **Folpe & Weiss (2003)**: *"OFMT with 1) high nuclear grade or 2) high cellularity and mitotic activity of >2 MF/50 HPF should be regarded as sarcomas with significant potential for metastasis and untoward outcome ('malignant OFMT')"* (PMID 12657926). AJCC staging has been applied ad hoc in a malignant case (stage IIIB, pT4 cN0 cM0; PMID 42516062), but there is no OFMT-specific staging system.
- **Grade distribution** in a referral cohort: typical 26/46 (57%), atypical 5/46 (11%), malignant 15/46 (32%) (PMID 21997683). Note this is consultation-file enriched; Graham 2013's cohort was deliberately malignant-weighted (21/41 malignant, PMID 23887158).
- **Progression rate:** slow. Miettinen: local recurrences *"usually 10 or more years after primary surgery"* (PMID 18469710).
- **Course pattern:** indolent-progressive, punctuated by late recurrence or late metastasis. The most striking documented interval is 19 years: *"The presence of late sequential metastases 19 years after initial resection of an OFMT, without any signs of malignancy after pathology review of the 2004 lesion"* (Ambros M *et al.*, PMID 41225763; Genes Chromosomes Cancer 2025; DOI 10.1002/gcc.70091).
- **Duration:** chronic/lifelong risk; this underpins the universal recommendation for prolonged surveillance.

### Patterns

- **Remission:** treatment-induced only; achieved by complete surgical excision. No spontaneous regression reported. Paraneoplastic TIO remits with tumor control (PMID 31423395; PMID 34221518).
- **Critical periods:** the single actionable window is **complete primary excision with clear margins**. Because recurrence and metastasis can appear a decade or more out, the authors of PMID 41225763 conclude: *"Comprehensive and prolonged postoperative follow-up is necessary to track local recurrences and metastases."*

---

## 9. Inheritance and Population

### Epidemiology

**No incidence or prevalence rate per 100,000 exists for OFMT in any source I could retrieve.** Orphanet has no entry; no SEER, GBD, CDC or national-registry figure was obtainable; a dedicated PubMed epidemiology query returned no epidemiological study of OFMT. What *is* retrievable is cumulative case-count framing:

- Folpe & Weiss (2003): *"Approximately 100 cases of OFMT have been reported"* (PMID 12657926).
- Miettinen (2008): *"The majority of reported cases (approximately 220) have pursued a benign clinical course"* (PMID 18469710).
- Secondary sources retrieved by web search describe over 300 reported cases, with fewer than 500 estimated by 2019 — **lower-confidence, secondary-literature framing**, not a primary count.
- Pozas *et al.* describe OFMT as *"an ultra-rare soft tissue sarcoma"*; their specialist sarcoma centre accrued only **23 patients across 31 years (1993–2024)** (PMID 39809106) — a useful practical denominator for rarity.

### Inheritance

**Not applicable in the Mendelian sense.** OFMT is a **sporadic, somatically acquired** neoplasm. Consequently:

- **Inheritance pattern:** none (somatic).
- **Penetrance / expressivity / anticipation / germline mosaicism / carrier frequency / consanguinity:** **not applicable**; no data exist and none should be asserted.
- **Founder effects:** none described.

### Population demographics

- **Sex ratio:** consistent male predominance. 38:21 (1.8:1) in Enzinger 1989 (PMID 2476942); 64:40 (1.6:1) in Miettinen 2008 (PMID 18469710); 29:17 (1.7:1) in Graham 2011 (PMID 21997683); 39:31 (1.3:1) in Folpe & Weiss 2003 (PMID 12657926); 23:18 (1.3:1) in Graham 2013 (PMID 23887158). The 2026 review summarizes **1.5:1 to 1.7:1** (PMID 41531320). In the head-and-neck systematic review, 63/99 (63.64%) were male (PMID 40361436). All four genitourinary OFMTs were male (PMID 37026814).
- **Age distribution:** unimodal, centered in the fifth-to-sixth decade; full range 3 weeks to 88 years across all reports.
- **Affected populations / ethnicity:** **no ethnic or ancestry predilection has been reported.** Cases are reported from North America, Europe and Asia (e.g., PMID 40151688, Japan; PMID 41355112, China; PMID 42302912, a multinational consortium), but no comparative population data exist.
- **Geographic distribution / variant geography:** **no data.** No evidence of regional clustering or geographically restricted fusion variants.

---

## 10. Diagnostics

### Diagnostic strategy overview

The 2026 review sets out a stepwise workflow (PMID 41531320): (1) morphology plus an initial panel of **S100, SOX10, desmin, SMA, broad-spectrum cytokeratin**; (2) classic morphology with S100/desmin positivity permits confident diagnosis; (3) atypical features → **PHF1 break-apart FISH** (positive in ~80–85%); (4) FISH-negative with high pretest probability → RT-PCR, targeted RNA sequencing, or broad NGS for rare fusions; (5) malignant cases lacking classic markers → comprehensive NGS.

### Biopsy / histopathology (the diagnostic cornerstone)

**Gross:** well-circumscribed, rubbery-to-firm masses with a glistening white cut surface and a peripheral hard ossified shell; median 3–5 cm, up to 21 cm; primarily subcutaneous (PMID 41531320). Size data: median 4.0 cm, range 1–14 cm (PMID 12657926); median 3 cm, range 0.7–17 cm (PMID 18469710); median 5.4 cm, range 1.0–21.0 cm (PMID 21997683).

**Microscopic:** multilobular architecture; uniform round-to-ovoid/epithelioid cells in cords and nests within a fibromyxoid matrix; pseudocapsule; peripheral rim of metaplastic lamellar bone; typically low mitotic activity; pericapsular lymphoid aggregates (PMID 2476942; 41531320). Mitotic range 0–40/50 HPF, median 2 (PMID 12657926); 0–41/50 HPF, median 2 (PMID 18469710).

**Morphologic variants** documented: chondroid differentiation with atypical binucleated cells; clear-cell morphology; collagen entrapment; lipoblastic differentiation; central hemorrhagic infarction; satellite nodules; prominent collagenous rosettes in a PHF1-TFE3 case (PMID 34560087); and **absent ossification** — *"a rare case of OFMT arising in the submandibular region without histological evidence of ossification"* (PMID 41068353).

**Immunohistochemistry** (per-marker frequencies, with source series):

| Marker | Folpe & Weiss 2003 (PMID 12657926) | Miettinen 2008 (PMID 18469710) | Graham 2011 (PMID 21997683) |
|---|---|---|---|
| S-100 protein | 33/55 (60%) | 67/71 (**94%**) | 30/41 (73%) |
| Desmin | 5/39 (13%) | occasional focal | 15/39 (38%) |
| Pancytokeratin / AE1-AE3 | 5/48 (10%) | occasional focal | 4/35 (11%) |
| EMA | — | — | 5/32 (16%) |
| SMA | 2/44 (5%) | — | 2/34 (6%) |
| Collagen II | 1/26 (4%) | — | — |
| GFAP | — | occasional focal | — |
| EAAT4 | — | — | 31/39 (80%) |
| MUC4 | — | — | 3/14 (21%) |
| Neurofilament protein | — | — | 8/10 (80%) |
| CD56 | — | — | 6/14 (43%) |
| INI-1 (SMARCB1) | — | — | mosaic loss 14/19 (74%) |

The marked S100 discrepancy (60% vs 94%) is methodological: Miettinen applied a strict morphologic definition and *"Tumors that lacked conventional morphology were excluded"* (PMID 18469710).

Additional markers from recent work: **INSM1** positive in 3/10 OFMTs (PMID 29327709); **MUC4** focal reactivity in 5/17 OFMTs (PMID 22982887) — relevant because MUC4 is the key LGFMS/SEF marker; **TFE3** strongly nuclear-positive in all PHF1-TFE3 cases, usable *"as a reliable screening tool"* (PMID 30920708); **pan-Trk** positive in 100% of ZC3H7B-BCOR OFMTs (PMID 32034283); **CD10** positive in a PHF1-TFE3 case (PMID 34560087). Consistently **negative**: HMB45, CD34, SOX10, PRAME (PMID 41531320); **H3K27me3 is retained**, distinguishing OFMT from MPNST (PMID 41531320). **GLI1** immunohistochemistry was negative in all 9 OFMTs tested (PMID 36693363).

**Malignancy-associated immunophenotypic shift:** *"attenuation or complete absence of S100 protein expression"* in malignant variants, with S100 retention in only 27% of non-PHF1-fusion cases (PMID 41531023 review, i.e. PMID 41531320). Concordantly, in the Suurmeijer PHF1-TFE3 series *"S100 expression was focally present in only one case"* of five (PMID 30920708), and all four genitourinary OFMTs were S100-negative (PMID 37026814).

### Imaging

- **Radiograph:** *"Plain radiographs typically reveal a non-specific soft tissue mass with an incomplete rim of ossification"* (Ideta S *et al.*, PMID 23599783; Oncol Lett 2013;5(4):1301–1304; DOI 10.3892/ol.2013.1170).
- **CT:** *"CT scans clearly demonstrate the presence of surrounding or intralesional ossification"* (PMID 23599783). A recent case describes a *"core-shell"* pattern — *"a well-defined soft tissue tumor core beneath a dense ossified layer"* — as the finding that resolved a misleading superficial biopsy (PMID 42729329).
- **MRI:** T1 **low to intermediate** signal; T2 **heterogeneous high signal with foci of low signal**; heterogeneous enhancement after contrast; ossified components **low signal on both T1 and T2** (PMID 23599783). OFMT belongs in the differential of T2-hypointense musculoskeletal masses (PMID 33651128).
- **Bone scintigraphy / Tc-99m MDP:** *"The ossific element of OFMT has osteoblastic activity that is detected on bone scintigraphy"* (PMID 23599783); extraosseous MDP uptake in multifocal atypical OFMT (PMID 40927155). PET-CT has been used for staging and recurrence detection (PMID 37218126; PMID 41225763).
- **Key caveat:** imaging is not diagnostic. *"[I]maging in OFMT is frequently nonspecific, and diagnosis ultimately depends on histopathologic and immunohistochemical evaluation"* (PMID 43180596).

RadLex/DICOM-coded OFMT descriptors were not retrieved.

### Molecular / genetic testing

**This is somatic tumor testing, not germline genetic testing.** No germline test, carrier test, or GTR-listed germline panel applies.

- **PHF1 break-apart FISH** — the first-line ancillary test. *"[W]e… suggest a role for PHF1 FISH in the diagnosis of morphologically challenging cases"* (PMID 23887158). Sensitivity is method- and cohort-dependent: 49% in Graham 2013 (PMID 23887158) vs 80% in Antonescu 2014 (PMID 24285434). Sbaraglia *et al.*: *"The demonstration of PHF1 gene rearrangements represents a fundamental ancillary diagnostic test when presented with challenging examples of OFMT"* (PMID 33179613). Quantitative example: PHF1 rearrangement in 68% of nuclei (70/102) (PMID 40151688).
- **Targeted RNA sequencing / fusion panels** — required for partner identification and for FISH-negative cases. The Illumina TruSight RNA Fusion Panel identified PHF1::TFE3 and EP400::PHF1 in genitourinary cases (PMID 37026814). *"Due to unusual clinical presentation, lack of S100 positivity, and only occasional bone formation, the correct diagnosis was challenging in the absence of molecular testing"* (PMID 37026814).
- **BCOR FISH has an important false-negative rate** in this context: *"in the two patients with AHR::BCOR and ZC3H7B::BCOR fusions, no BCOR rearrangement was observed using FISH"* (Cocchi S *et al.*, PMID 38422910; Pathol Res Pract 2024; DOI 10.1016/j.prp.2024.155209). RNA-based testing is therefore preferred for the BCOR branch.
- **DNA methylation profiling** — research-grade but discriminating; it separates ZC3H7B::BCOR cases as a distinct class (PMID 42302912).
- **WGS / WES / chromosomal microarray / karyotyping:** karyotyping was historically how the 6p21 lesion was found (PMID 22796436), and CNV analysis contributes to grading-related assessment (PMID 31932680; PMID 41225763), but **WES/WGS/CMA have no established routine diagnostic role** in OFMT and none was described as standard in any retrieved source. **Mitochondrial DNA testing and repeat-expansion testing are not applicable.**

### Omics-based diagnostics

Transcriptomics (RNA-seq fusion detection) is clinically actionable; proteomics and metabolomics are research-only (PMID 21997683); epigenomics (methylation classification) is emerging (PMID 42302912); **liquid biopsy has no reported role in OFMT** (none retrieved).

### Clinical criteria and differential diagnosis

There are no society "diagnostic criteria" documents for OFMT; diagnosis is histologic + molecular. The grading criteria are those of Folpe & Weiss (PMID 12657926), endorsed by Graham *et al.*: *"We conclude that malignant OFMTs exist and may be recognized by the previously proposed criteria of Folpe and Weiss"* (PMID 21997683).

**Differential diagnosis with distinguishing features** (PMID 41531320; PMID 26732302):

| Mimic | Distinguishing features |
|---|---|
| **Low-grade fibromyxoid sarcoma (LGFMS)** | Spindle cells, alternating hyalinized/myxoid zones, strong MUC4, S100-negative; *FUS::CREB3L2* or *EWSR1::CREB3L1*. Caution: a pediatric LGFMS mimicked OFMT *"including an almost complete rim of mature, metaplastic bone"* (PMID 25532939), and OFMT can be focally MUC4-positive (PMID 22982887) |
| **Sclerosing epithelioid fibrosarcoma (SEF)** | Deep, S100-negative, epithelioid cells in sclerotic stroma; MUC4 in 78% (PMID 22982887); *EWSR1::CREB3L1* |
| **YAP1::KMT2A-rearranged sarcoma** | Infiltrative, low mitotic rate but aggressive; MUC4-negative; ~50% recurred/metastasized (PMID 41531320) |
| **Schwannoma** | Strong diffuse S100, no ossification |
| **MPNST** | Deep, **loss of H3K27me3** (retained in OFMT) |
| **Extraskeletal myxoid chondrosarcoma** | *NR4A3* rearrangement; INSM1 in 90% (PMID 29327709) |
| **Extraskeletal osteosarcoma** | Marked nuclear atypia, S100-negative |
| **Soft-tissue myoepithelioma/myoepithelial carcinoma** | *EWSR1* rearrangement — but overlap is real: a malignant myoepithelial-differentiated tumor carried PHF1-TFE3 (PMID 34391181) |
| **Alveolar soft part sarcoma / PEComa** | Both TFE3-driven; ASPS has *ASPSCR1::TFE3*; morphology and myomelanocytic phenotype separate them (PMID 39593216) |
| **Solitary fibrous tumor** | *NAB2::STAT6*, STAT6 nuclear positivity (PMID 31879078) |
| **Ossifying fasciitis** | Reactive fibroblastic proliferation; SMA-positive, no OFMT fusion (PMID 42375497) |
| **Cutaneous tuberculosis** (pitfall) | Superficial ossification caused false-positive AFB staining (PMID 42729329) |

### Screening

**None exists and none is indicated.** There is no newborn screening, carrier screening, cascade screening, or population screening for OFMT — logically excluded by its sporadic somatic etiology.

---

## 11. Outcome / Prognosis

### Survival and mortality

No 5-/10-year survival rates derived from a registry exist. Outcome data come from cohorts:

- **Folpe & Weiss 2003** (n=70; follow-up 51 cases, mean 54 months, median 36, range 5–151): *"local recurrences in nine patients and metastases in eight patients. Currently, 41 patients are disease free, 6 are alive with disease, 4 are dead of disease, and 1 died of other causes"* (PMID 12657926).
- **Miettinen 2008** (n=104, strict morphologic definition; 41 living patients with follow-up): *"Local recurrences were documented in 9 of 41 (22%) living patients, usually 10 or more years after primary surgery, but there were no metastases… When OFT is strictly defined by the criteria noted above, there is potential for local recurrence, but there seems to be little or no risk for metastasis"* (PMID 18469710).
- **Graham 2011** (n=46; 27 with follow-up, median 55 months): *"Clinical follow-up… showed all patients with typical and atypical OFMT to be alive without disease. Adverse events, including 3 local recurrences, 3 metastases, and 3 deaths, were seen only in malignant OFMT"* (PMID 21997683).
- **Enzinger 1989** (n=59; follow-up 41): *"11 patients (27%) experienced one or more recurrences… None of the patients died of the tumor"* (PMID 2476942).
- **Pozas 2025** (n=23): 5 local recurrences, 4 metastatic (PMID 39809106).
- **Head & neck systematic review** (n=99): recurrence 9.09% (PMID 40361436).
- **ZC3H7A/B::BCOR subset** (n=7; follow-up in 4, mean 45 months): *"Three of four patients with available follow-up… died of disease, while one patient was alive with multiple bone metastases"* (PMID 40705064) — by a wide margin the worst reported outcome group.

**Metastasis rate in malignant OFMT:** *"Approximately 20-60% of malignant OFMTs develop distant metastases, with lungs being the most common site"* (PMID 40151688).

### Morbidity and function

No GBD, ICF or disability dataset exists for OFMT. Morbidity is driven by site and grade: local mass effect and functional impairment (hand/digit cases), neurological deficit (spinal/intracranial), metabolic bone disease (TIO branch), and the morbidity of repeated surgery. **No EQ-5D, SF-36 or PROMIS data were retrievable.**

### Complications

Local recurrence; distant metastasis (lung predominantly; also bone, regional nodes, craniospinal); surgical morbidity including amputation for large digital tumors (PMID 41531320); sarcomatous/osteosarcomatous transformation at recurrence (PMID 41531320); and death from treatment-related complication — in the spinal case, *"the patient eventually died of sepsis about 21 months after the initial tumor diagnosis"* (PMID 37218126).

### Prognostic factors

**Histologic (the best-validated).** Folpe & Weiss: *"The presence of high cellularity (p = 0.002), high nuclear grade (p = 0.001), or >2 MF/50 HPF (p = 0.004) were significantly associated with the development of metastatic disease and local recurrence. Infiltrative growth was also associated with increased risk of local recurrence (p = 0.03)"* (PMID 12657926).

Miettinen refined which features *do not* predict: *"A mitotic rate of >2 mitotic figures/50 HPFs was a risk factor for local recurrence, but necrosis, tumor size, the presence of satellite nodules, and positive margins were not"* (PMID 18469710).

**Molecular (emerging and increasingly important).**
- **ZC3H7B::BCOR is the strongest adverse molecular marker.** *"[T]umors with ZC3H7B::BCOR fusions were always classified as morphologically atypical or malignant and were associated with significantly higher recurrence and metastatic rates compared with other fusion groups, particularly EP400::PHF1"* (PMID 42302912).
- **Rare fusions in general predict aggression.** Of ~26 OFMTs with non-PHF1 fusions or uncommon PHF1 partners, *"18 tumors (69%) were classified as atypical or malignant"* (PMID 41531320). The TP53::PHF1 report is titled explicitly: *"report of three cases suggesting an association between rare fusions and malignant phenotypes"* (PMID 40400416).
- **PHF1::TFE3:** *"All three malignant OFMTs developed metastases, either regionally or to the lung. One patient died of disease 1 year after diagnosis"* (PMID 30920708).
- **RB1 loss** is restricted to atypical/malignant tumors (PMID 31932680).
- **PHF1 rearrangement status itself is NOT prognostic** — it occurs at similar rates in typical (43%), atypical (50%) and malignant (52%) tumors (PMID 23887158).
- **Vascular permeation / dense perivascular proliferation** served as prognostic indicators in a lung-metastatic case, though *"vascular invasion was detectable in only 22% of pulmonary metastatic cases"* (PMID 40151688).

**Critical prognostic caveat:** typical histology does not guarantee benign behavior. *"This case demonstrates the rare unpredictable potential of even typical OFMT to develop multiple soft tissue metastases after 19 years"* (PMID 41225763), and Folpe & Weiss noted that even non-malignant OFMT retains *"a risk, albeit very low, of metastasis."*

---

## 12. Treatment

### Surgical and interventional (the established standard)

**Complete surgical excision is the primary and usually curative treatment.** The head-and-neck systematic review states *"surgical excision with clear margins remains the primary treatment"*, with *"most cases… effectively managed through surgical intervention alone"*; local excision was used in 28.28% of 99 cases (PMID 40361436). The 2026 review describes *"local marginal or wide excision"*, with amputation rarely required for large digital tumors (PMID 41531320). In the EJC cohort, *"all patients [underwent] surgical resection of the primary tumor"* (PMID 39809106).

Re-excision for involved margins is routine practice in reported cases (PMID 39070435; PMID 42516062). Metastasectomy is used: a solitary 9-mm lung metastasis was resected with the patient disease-free at one year (PMID 40151688).

Suggested NCIT: `NCIT:C94441 (Wide Local Excision)`.

### Radiotherapy

Reserved for incompletely excised, recurrent, or aggressive lesions. In the head-and-neck review, *"Adjuvant therapies, mainly radiotherapy, were employed in 15.15%"* (PMID 40361436).

- **Post-operative fractionated stereotactic radiation therapy (FSRT)** for a malignant intracranial OFMT: *"Adjuvant FSRT appears to be a safe and efficacious approach for managing this rare intracranial disease presentation"* — the patient *"remains disease-free over 5½ years after resection"* (PMID 34992905).
- **Definitive-dose external beam RT (VMAT, 2 Gy × 30 = 60 Gy)** for recurrent frontal-sinus OFMT causing TIO: *"After five years from treatment, the patient is free from local tumor relapse, TIO progression, and radiation-induced side effects"* (PMID 34221518).
- **Counterpoint:** *"Routine adjuvant radiotherapy is not typically recommended; however, surveillance imaging is advised"* (PMID 35855088), and the role of adjuvant therapy is described as "controversial" (PMID 34992905). Adjuvant RT did not prevent progression in a spinal malignant case (PMID 37218126).

Suggested NCIT: `NCIT:C51987 (Adjuvant Radiation Therapy)`, `NCIT:C101642 (Adjuvant Radiotherapy)`.

### Pharmacotherapy / systemic therapy

**There is no standard systemic regimen and no prospective trial evidence.** The clearest statement comes from the largest clinical series: *"There is no prospective data to guide decision making with regards to systemic therapy, and doxorubicin-based regimens demonstrate limited efficacy. However, the potential role of epigenetic dysregulation in OFMT tumorigenesis opens exciting avenues for treatment. In this cohort, one patient exhibited a remarkably durable response to a combination of gemcitabine, which inhibits DNA methylation, and dacarbazine, following rapid tumour progression on doxorubicin"* (Pozas J *et al.*, PMID 39809106; Eur J Cancer 2025; DOI 10.1016/j.ejca.2025.115229).

| Agent | Class / mechanism | Evidence in OFMT | Ontology |
|---|---|---|---|
| Doxorubicin | Anthracycline; DNA intercalation, topoisomerase II inhibition | **Limited efficacy**; rapid progression on doxorubicin in the index responder case (PMID 39809106) | `CHEBI:28748 (doxorubicin)`; `NCIT:C456 (Doxorubicin)` |
| Gemcitabine + dacarbazine | Nucleoside analogue (with DNA-methylation-inhibitory effect) + alkylating agent | **"Remarkably durable response"** in 1 patient after doxorubicin failure (PMID 39809106) | `CHEBI:175901 (gemcitabine)`; `CHEBI:4305 (dacarbazine)` |
| Cabozantinib | Multi-targeted receptor tyrosine kinase inhibitor | *"Successful control of a PHF1::TFE3-rearranged metastatic malignant ossifying fibromyxoid tumor using cabozantinib"* — reported as a Letter (Lee H *et al.*, PMID 40532473; Eur J Cancer 2025; DOI 10.1016/j.ejca.2025.115559; **no abstract — title-level evidence only**) | `CHEBI:72317 (cabozantinib)`; `NCIT:C52200 (Cabozantinib)` |
| Alpelisib | α-specific PI3K (p110α) inhibitor | **Failed.** In a PIK3CA c.1624G>A mutant recurrent/metastatic OFMT, *"no clinical response was observed in the patient"* (PMID 41631183) | `CHEBI:231324 (alpelisib)` |

**Pharmacogenomics:** **no PharmGKB/CPIC data for OFMT** were retrieved; none exist.

### Targeted therapy — biologically rational but untested hypotheses

Two retrieved findings generate explicit, testable targets, both currently **unproven in OFMT**:

1. **TRK inhibition in the BCOR branch.** Pan-Trk/NTRK3 overexpression is present in 100% of ZC3H7B-BCOR OFMTs — but the authors state plainly: *"The therapeutic implication of this finding awaits further investigation"* (PMID 32034283). Importantly, this is **overexpression without an NTRK fusion**, so TRK-inhibitor sensitivity should not be assumed.
2. **Epigenetic therapy.** The PRC2/NuA4 megacomplex mechanism (PMID 35710139) and the gemcitabine/demethylation observation (PMID 39809106) point toward epigenetic agents, but no OFMT-specific epigenetic drug trial exists.

### Advanced therapeutics

**No gene therapy, cell therapy (CAR-T/stem cell transplant), RNA-based therapy, or immunotherapy has been reported in OFMT.** None was retrievable.

### Clinical trials

**There is no OFMT-specific interventional trial.** A ClinicalTrials.gov API query for the condition returned a single eligible trial, in which OFMT would be covered only as part of a broad non-rhabdomyosarcoma soft-tissue sarcoma population:

- **NCT06239272** — *"NRSTS2021, A Risk Adapted Study Evaluating Maintenance Pazopanib, Limited Margin, Dose-Escalated Radiation Therapy and Selinexor in Non-Rhabdomyosarcoma Soft Tissue Sarcoma."* Phase 1/2, **recruiting**; St. Jude Children's Research Hospital; estimated 139 participants aged 1–30; interventions: surgical resection, proton beam radiation therapy, pazopanib, ifosfamide, doxorubicin, selinexor (for high-risk patients); 43 listed sarcoma conditions.

### Treatment strategy and algorithm

A practical synthesis of the retrieved sources:
1. **Complete excision with clear margins** for all OFMT; re-excise if margins are involved.
2. **Risk-stratify by Folpe–Weiss grade and by fusion type** — ZC3H7B::BCOR and other rare fusions mark a higher-risk group (PMID 42302912).
3. **Consider adjuvant radiotherapy** for incompletely excised, recurrent, anatomically unresectable, or high-grade lesions (PMID 40361436; 34992905; 34221518) — not routinely (PMID 35855088).
4. **Systemic therapy only for metastatic/unresectable malignant disease**, individualized; doxorubicin is the conventional backbone despite limited efficacy.
5. **Multidisciplinary tumor board** input is emphasized repeatedly: *"Given the limited clinical experience with OFMT, multidisciplinary tumour boards are crucial for tailoring individualized treatment strategies"* (PMID 39809106); the head-and-neck review likewise calls for *"multidisciplinary care"* and *"molecular profiling for improved risk stratification and personalized follow-up protocols"* (PMID 40361436).
6. **Prolonged surveillance** — mandated by the 10-to-19-year recurrence/metastasis latency (PMID 18469710; PMID 41225763).

**Treatment response rates and adverse-event data:** no aggregate response-rate or FAERS data exist for OFMT; adverse events reported are the known toxicities of the individual agents, not OFMT-specific.

---

## 13. Prevention

Because OFMT arises from sporadic somatic rearrangement with no identified exogenous cause, **primary prevention is not possible and none is described.** Specifically:

- **Primary prevention:** none. No modifiable risk factor exists to target.
- **Immunization:** not applicable — no infectious etiology.
- **Population screening / newborn screening / genetic (carrier, prenatal, PGD) screening:** **not applicable and not recommended** — the driver lesions are somatic, not heritable.
- **Genetic counseling:** **not indicated** for OFMT. No familial risk has been demonstrated; patients and relatives can be reassured on the basis that all reported driver events are somatic fusions (PMID 22796436; 24285434; 31932680) and that no familial case was retrievable.
- **Public health / environmental interventions:** not applicable.
- **Prophylaxis:** none.

**Secondary and tertiary prevention are the only meaningful levels**, and they are real:

- **Secondary prevention** = early, complete excision of a slow-growing soft-tissue mass before malignant progression, plus accurate histologic/molecular diagnosis to avoid both under- and over-treatment. Schneider *et al.* frame the stakes precisely: *"Correct diagnosis is clinically important to ensure correct treatment and prognostication, both to avoid overdiagnosing OFMT as a malignant neoplasm such as osteosarcoma and also because of the propensity for aggressive behavior in a small number of OFMT"* (PMID 26732302).
- **Tertiary prevention** = long-term structured surveillance for recurrence and metastasis. *"Multidisciplinary tumor board review recommended structured long-term surveillance"* (PMID 43180596); *"Comprehensive and prolonged postoperative follow-up is necessary"* (PMID 41225763); *"recommending extended follow-up surveillance"* (PMID 40151688). Risk stratification for surveillance intensity should use Folpe–Weiss grade plus fusion type (PMID 42302912; PMID 40361436).

---

## 14. Other Species / Natural Disease

**No naturally occurring animal counterpart of OFMT has been reported.** Targeted searching of OMIA and the veterinary literature returned **no OMIA entry for ossifying fibromyxoid tumor** in any species. What exists in veterinary medicine are *different* fibro-osseous entities — ossifying fibroma (reported in horses, cats, goats, kudu, sheep, rabbits, dogs) and fibrodysplasia ossificans (cats, dogs, with *ACVR1* mutations as in human FOP, OMIA:000388-9685) — which are **not** OFMT and should not be conflated with it in a knowledge base.

**Orthologous genes (NCBI Gene, retrieved):**
- *Homo sapiens* **PHF1**, Gene ID **5252**, 6p21.32.
- *Mus musculus* **Phf1**, Gene ID **21652**, chromosome 17, 13.6 cM. NCBI summary: *"A polycomb-like protein family member that 'represses gene expression by catalyzing the trimethylation of histone H3 lysine 27' and regulates developmental genes. Primarily expressed in testis tissue."*
- *Rattus norvegicus* **Phf1**, Gene ID **294287**, 20p12. NCBI summary: *"Displays chromatin binding activity and participates in DNA repair-dependent chromatin remodeling… Orthologous to human PHF1."*

Candidate zebrafish/other-species IDs were returned by the Gene query (100334345, 116887652, 110337949, 110312522) but I did not verify their species or orthology assignments, so I do not assert them.

**Breed:** not applicable; no VBO term applies.

**Comparative pathology and evolutionary conservation:** the *mechanism* is deeply conserved even though the disease is not. The PRC2/Polycomb-like axis that OFMT fusions hijack is conserved from *Drosophila* (ESC, E(Z), CAF1, SU(Z)12) to mammals (EED, EZH2, SUZ12, RBBP4), as captured in the `GO:0035098 (ESC/E(Z) complex)` definition. Mouse Phf1 performs the same H3K27 trimethylation function as the human gene (NCBI Gene).

**Transmission / zoonotic potential / cross-species susceptibility:** **not applicable.** OFMT is a non-transmissible neoplasm.

---

## 15. Model Organisms

### Current state

**There is no animal model of OFMT, and no OFMT cell line.** Specifically:
- A Cellosaurus API query for "ossifying fibromyxoid" returned **zero cell lines**.
- No mouse, rat, zebrafish, *Drosophila* or *C. elegans* model of OFMT was retrievable; no fusion-knock-in mouse has been reported.
- No OFMT patient-derived xenograft was retrievable.

### Models that do exist — engineered cellular systems

The functional work in this disease has been done in **engineered human/mammalian cell systems expressing the fusion proteins**, not in whole animals:

1. **Fusion-expressing fibroblast lines (the principal disease model).** Hofvander *et al.* evaluated *"[t]he effects on gene expression and chromatin accessibility of three detected fusions (EP400-PHF1, MEAF6-PHF1, and PHF1-TFE3)… in fibroblasts."* The key validity claim: *"These findings were largely recapitulated in gene fusion-expressing fibroblast lines, suggesting that genes involved in, e.g., Wnt signaling and/or being regulated through trimethylation of lysine 27 in histone 3 (H3K27me3) are pivotal for OFMT development"* (PMID 31932680; Mod Pathol 2020; DOI 10.1038/s41379-020-0457-8).
   - **Phenotype recapitulation:** reproduces the *molecular* phenotype — transcriptional upregulation and matching ATAC-seq chromatin-accessibility gains.
   - **Limitations:** an in-vitro transcriptional/epigenomic model only. It does not reproduce tumor formation, the fibromyxoid matrix, the metaplastic bone shell, grade progression, or metastasis.
   - **Applications:** mechanism of fusion-driven epigenetic deregulation; candidate target-gene discovery; a platform for epigenetic drug testing.

2. **Biochemical/cell-biological reconstitution of the EPC1-PHF1 chimera.** Sudarshan *et al.* characterized the fusion protein's complexes, chromatin-mark distribution and transcriptional output, showing the NuA4/TIP60–PRC2 megacomplex and HOXD-TAD mark mislocalization, and validated the transcriptional consequence in **ESS patient samples**: *"the specific increased expression of PRC2 targets/HOX genes was also confirmed with ESS patient samples"* (PMID 35710139).
   - **Limitations:** the patient-sample validation was in endometrial stromal sarcoma, the fusion-sharing uterine counterpart, **not in OFMT tissue**; extension to OFMT is a reasonable but formally untested inference.

3. **Structural/biophysical models of wild-type PHF1.** The 1.9-Å Tudor–H3K36me3 crystal structure plus NMR (PMID 23142980) and the PCL-Tudor targeting work in murine pluripotent stem cells (PMID 23273982) supply the mechanistic baseline against which fusion gain-of-function is interpreted. UniProt O43189; AlphaFold/PDB entries were not individually retrieved in this session.

### What a knowledge-base entry should record as a gap

The absence of (a) any in-vivo OFMT model, (b) any OFMT cell line or PDX, and (c) any CRISPR/RNAi dependency screen in OFMT is itself a significant, citable feature of this disease's research landscape — it directly explains why systemic therapy remains empirical (PMID 39809106) and why promising targets such as NTRK3 overexpression remain, in the authors' own words, awaiting *"further investigation"* (PMID 32034283).

---

## Appendix A — Consolidated ontology term suggestions (all looked up in this session)

**MONDO:** `MONDO:0006330 (Ossifying fibromyxoid tumor)`; `MONDO:0004529 (Non-Ossifying Fibromyxoid Tumor)`

**NCIT:** `NCIT:C6582 (Ossifying Fibromyxoid Tumor)`; `NCIT:C121774 (Malignant Ossifying Fibromyxoid Tumor)`; `NCIT:C94441 (Wide Local Excision)`; `NCIT:C51987 (Adjuvant Radiation Therapy)`; `NCIT:C101642 (Adjuvant Radiotherapy)`; `NCIT:C456 (Doxorubicin)`; `NCIT:C52200 (Cabozantinib)`; `NCIT:C97938 (Cabozantinib S-malate)`

**HP:** `HP:0031459 (Soft tissue neoplasm)`; `HP:0100242 (Sarcoma)`; `HP:0030448 (Soft tissue sarcoma)`; `HP:0001482 (Subcutaneous nodule)`; `HP:0200036 (Skin nodule)`; `HP:6000840 (Localized soft-tissue swelling on extremity)`; `HP:0010622 (Neoplasm of the skeletal system)`; `HP:0011986 (Ectopic ossification)`; `HP:0011987 (Ectopic ossification in muscle tissue)`; `HP:0100526 (Neoplasm of the lung)`; `HP:0100606 (Neoplasm of the respiratory system)`; `HP:0002749 (Osteomalacia)`; `HP:0002148 (Hypophosphatemia)`; `HP:0000117 (Renal phosphate wasting)`; `HP:0100036 (Pseudo-fractures)`; `HP:0002653 (Bone pain)`; `HP:0033987 (Phosphaturic mesenchymal tumor)`. Differential-diagnosis terms: `HP:0002669 (Osteosarcoma)`; `HP:0100244 (Fibrosarcoma)`; `HP:0012218 (Alveolar soft part sarcoma)`; `HP:0100697 (Malignant peripheral nerve sheath tumor)`; `HP:0012570 (Synovial sarcoma)`

**GO:** `GO:0035098 (ESC/E(Z) complex)`; `GO:0035267 (NuA4 histone acetyltransferase complex)`; `GO:0062060 (NuA4 histone acetyltransferase complex binding)`; `GO:0032777 (Piccolo histone acetyltransferase complex)`; `GO:0140951 (histone H3K27 trimethyltransferase activity)`; `GO:0061628 (histone H3K27me3 reader activity)`

**CL (hypothesized lineage, not established):** `CL:0000134 (mesenchymal stem cell)`; `CL:0007001 (skeletogenic cell)`; `CL:0002573 (Schwann cell)`; `CL:0000062 (osteoblast)`; `CL:0007010 (preosteoblast)`; `CL:0000743 (hypertrophic chondrocyte)`; `CL:0002157 (endosteal cell)`

**UBERON:** `UBERON:0002072 (hypodermis)`; `UBERON:0002190 (subcutaneous adipose tissue)`; `UBERON:0013488 (panniculus adiposus)`; `UBERON:0011818 (superficial fascia)`; `UBERON:0002067 (dermis)`; `UBERON:0002199 (integument)`; `UBERON:0002101 (limb)`; `UBERON:0002048 (lung)`

**CHEBI:** `CHEBI:28748 (doxorubicin)`; `CHEBI:175901 (gemcitabine)`; `CHEBI:31647 (gemcitabine hydrochloride)`; `CHEBI:4305 (dacarbazine)`; `CHEBI:72317 (cabozantinib)`; `CHEBI:72319 (cabozantinib malate)`; `CHEBI:231324 (alpelisib)`

**HGNC:** `HGNC:8919 (PHF1)`; `HGNC:11958 (EP400)`; `HGNC:25674 (MEAF6)`; `HGNC:19876 (EPC1)`; `HGNC:11752 (TFE3)`; `HGNC:20893 (BCOR)`; `HGNC:30869 (ZC3H7B)`; `HGNC:17101 (SUZ12)`; `HGNC:9884 (RB1)`; `HGNC:11103 (SMARCB1)`

*No NCBITaxon CURIEs are offered: I did not look up NCBI Taxonomy identifiers in this session, and the taxonomy section is in any case negative (no natural animal disease).*

---

## Appendix B — Explicit evidence gaps

The following template fields have **no retrievable data** for OFMT and should be recorded as "no data" rather than left to inference:

1. Incidence and prevalence rates (no registry/Orphanet/SEER/GBD figure).
2. OMIM, Orphanet and MeSH identifiers.
3. Environmental, infectious, lifestyle and occupational risk factors; gene–environment interactions.
4. Genetic and environmental protective factors.
5. All inheritance parameters (penetrance, expressivity, anticipation, mosaicism, founder effects, carrier frequency, consanguinity) — not applicable, somatic disease.
6. Ethnic/geographic distribution and variant geography.
7. Formal quality-of-life instrument data (EQ-5D, SF-36, PROMIS).
8. Metabolomics and lipidomics signatures; single-cell and spatial transcriptomics; CRISPR/RNAi dependency screens; liquid biopsy.
9. Any animal model, cell line, or PDX of OFMT; any OMIA entry.
10. Prospective clinical trial data for any systemic therapy; treatment response rates; OFMT-specific adverse-event data; pharmacogenomic data.

---

## Sources

- [PHF1 rearrangements in ossifying fibromyxoid tumors of soft parts (PMID 23887158)](https://pubmed.ncbi.nlm.nih.gov/23887158/)
- [Recurrent rearrangement of the PHF1 gene in ossifying fibromyxoid tumors (PMID 22796436)](https://pubmed.ncbi.nlm.nih.gov/22796436/)
- [Novel ZC3H7B-BCOR, MEAF6-PHF1, and EPC1-PHF1 fusions in OFMT (PMID 24285434)](https://pubmed.ncbi.nlm.nih.gov/24285434/)
- [A comprehensive review of ossifying fibromyxoid tumor (J Pathol Transl Med 2026; PMID 41531320)](https://www.jpatholtm.org/journal/view.php?number=17187)
- [Ossifying fibromyxoid tumor of soft parts: clinicopathologic, proteomic, and genomic study (PMID 21997683)](https://pubmed.ncbi.nlm.nih.gov/21997683/)
- [Ossifying fibromyxoid tumor: morphology, genetics, and differential diagnosis (PMID 26732302)](https://pubmed.ncbi.nlm.nih.gov/26732302/)
- [Enzinger FM, Weiss SW, Liang CY 1989 (PMID 2476942)](https://pubmed.ncbi.nlm.nih.gov/2476942/)
- [Folpe & Weiss 2003, 70 cases with atypical and malignant variants (PMID 12657926)](https://pubmed.ncbi.nlm.nih.gov/12657926/)
- [Miettinen, Finnell, Fetsch 2008, 104 cases (PMID 18469710)](https://pubmed.ncbi.nlm.nih.gov/18469710/)
- [Klubíčková et al., ZC3H7B::BCOR subset as a distinct entity, Mod Pathol 2026 (PMID 42302912)](https://pubmed.ncbi.nlm.nih.gov/42302912/)
- [Hofvander et al., PHF1 fusions, gene expression and chromatin accessibility (PMID 31932680)](https://www.nature.com/articles/s41379-020-0457-8)
- [Sudarshan et al., NuA4/TIP60–PRC2 megacomplex, Genes Dev 2022 (PMID 35710139)](https://pubmed.ncbi.nlm.nih.gov/35710139/)
- [Suurmeijer et al., Novel recurrent PHF1-TFE3 fusions (PMID 30920708)](https://onlinelibrary.wiley.com/doi/abs/10.1002/gcc.22755)
- [Kao et al., NTRK3 overexpression in BCOR-altered tumors (PMID 32034283)](https://pubmed.ncbi.nlm.nih.gov/32034283/)
- [Argani et al., OFMT of the genitourinary tract (PMID 37026814)](https://pubmed.ncbi.nlm.nih.gov/37026814/)
- [Pozas et al., Ossifying fibromyxoid tumours: a case series, Eur J Cancer 2025 (PMID 39809106)](https://www.ejcancer.com/article/S0959-8049(25)00010-3/fulltext)
- [Lee et al., cabozantinib in PHF1::TFE3 metastatic OFMT (PMID 40532473)](https://pubmed.ncbi.nlm.nih.gov/40532473/)
- [Scalia et al., OFMT of head and neck systematic review, Cancers 2025 (PMID 40361436)](https://pmc.ncbi.nlm.nih.gov/articles/PMC12070831/)
- [Ijiri et al., malignant OFMT with lung metastasis, Cureus 2025 (PMID 40151688)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11947494/)
- [Ambros et al., metastatic OFMT after 19 years (PMID 41225763)](https://pubmed.ncbi.nlm.nih.gov/41225763/)
- [Rekhi et al., ZC3H7A/B::BCOR fibromyxoid sarcoma (PMID 40705064)](https://pubmed.ncbi.nlm.nih.gov/40705064/)
- [Killian et al., MEAF6-SUZ12 fusion (PMID 33840146)](https://pubmed.ncbi.nlm.nih.gov/33840146/)
- [Sbaraglia et al., primary malignant OFMT of bone (PMID 33179613)](https://pubmed.ncbi.nlm.nih.gov/33179613/)
- [Musselman et al., PHF1 Tudor–H3K36me3 structure (PMID 23142980)](https://www.nature.com/articles/nsmb.2435)
- [Cai et al., PCL Tudor mediates PRC2 targeting (PMID 23273982)](https://pubmed.ncbi.nlm.nih.gov/23273982/)
- [Ideta et al., imaging findings of OFMT (PMID 23599783)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3629270/)
- [Yu et al., PIK3CA-mutant OFMT unresponsive to alpelisib (PMID 41631183)](https://pubmed.ncbi.nlm.nih.gov/41631183/)
- [Rigante et al., oncogenic osteomalacia with elevated FGF23 (PMID 31423395)](https://pubmed.ncbi.nlm.nih.gov/31423395/)
- [Massaccesi et al., radiotherapy for TIO from intracranial fibromyxoid tumor (PMID 34221518)](https://pubmed.ncbi.nlm.nih.gov/34221518/)
- [Beyer et al., malignant intracranial OFMT treated with FSRT (PMID 34992905)](https://pubmed.ncbi.nlm.nih.gov/34992905/)
- [MONDO:0006330 record, EBI OLS4](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0006330)
- [NCIT:C6582 record, EBI OLS4](https://www.ebi.ac.uk/ols4/api/ontologies/ncit/terms?obo_id=NCIT:C6582)
- [MedGen 226846](https://www.ncbi.nlm.nih.gov/medgen/226846)
- [HGNC gene report for PHF1 (HGNC:8919)](https://rest.genenames.org/fetch/symbol/PHF1)
- [ClinicalTrials.gov NCT06239272 (NRSTS2021)](https://clinicaltrials.gov/api/v2/studies?query.cond=ossifying%20fibromyxoid%20tumor)
- [Cellosaurus search (no OFMT cell lines)](https://api.cellosaurus.org/search/cell-line?q=ossifying%20fibromyxoid)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 92 |
| Resolved | 92 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 92 |
| On topic | 53 |
| Off topic | 2 |

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:23142980` (3 mentions) - Molecular basis for H3K36me3 recognition by the Tudor domain of PHF1.
  - shared terms: phf1
- `PMID:41531023` (1 mention) - Structural instability impairs function of the UDP-xylose synthase 1 Ile181Asn variant associated with short-stature genetic syndrome in humans.
  - shared terms: none

Weighed against this report's own most characteristic terms: `ofmt`, `tumor`, `malignant`, `fusion`, `gene`, `bone`, `phf1`, `year`, `disease`, `exist`, `cell`, `patient`, `weiss`, `folpe`, `metastasis`, `fibromyxoid`, `rearrangement`, `primary`, `tfe3`, `clinical`.

All extracted references resolved successfully.
Resolving is not the same as being relevant, though - see the references listed above as possibly off topic.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 75 |
| Resolved | 60 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 10 |
| Not in the configured ontologies | 5 |
| Terms whose name was checked | 59 |
| Terms named correctly | 59 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `DOID:2685` (1 mention), reported as "Disease Ontology"
- `EFO:1000408` (1 mention), reported as "EFO"
- `ORPHA:435329` (1 mention)
- `ORPHA:2029` (1 mention)
- `OMIA:000388` (1 mention)

60 of 75 terms resolved to a current term; the rest could not be looked up either way.