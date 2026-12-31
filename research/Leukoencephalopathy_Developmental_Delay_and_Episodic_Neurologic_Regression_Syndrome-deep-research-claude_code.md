---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-04T14:02:00.145596'
end_time: '2026-12-04T14:05:32.054856'
duration_seconds: 211.91
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Leukoencephalopathy, Developmental Delay, and Episodic Neurologic
    Regression Syndrome
  mondo_id: MONDO:0030035
  category: Mendelian
  causal_genes: EIF2AK2
  omim_id: OMIM:618877
  synonyms: LEUDEN; Leuden Syndrome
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
  web_search_requests: 20
  num_turns: 29
  total_cost_usd: 1.2898367200000003
  session_id: 4bd15e64-958a-4e5f-862f-494ce21250fc
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  - Read
  tool_calls: 39
  retrieval_calls: 36
  assistant_text_blocks: 3
citation_count: 29
reference_validation:
  total_references: 19
  verified: 13
  not_found: 0
  unverifiable: 6
  confabulation_rate: 0.0
  quotes_checked: 3
  quotes_valid: 2
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:32197074
  quotes_not_checkable: 2
  relevance_assessed: 13
  on_topic: 7
  off_topic: 1
  off_topic_references:
  - PMID:38798458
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
  - term_id: MONDO:0030035
    reported_labels:
    - MONDO
    ontology_label: leukoencephalopathy, developmental delay, and episodic neurologic
      regression syndrome
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Leukoencephalopathy, Developmental Delay, and Episodic Neurologic Regression Syndrome
- **MONDO ID:** MONDO:0030035 (if available)
- **Causal gene(s):** EIF2AK2
- **OMIM:** OMIM:618877
- **Synonyms:** LEUDEN; Leuden Syndrome
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Leukoencephalopathy, Developmental Delay, and Episodic Neurologic Regression Syndrome** covering all of the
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

Status: I've found the core papers (Mao 2020, the dystonia work, and later case reports). Next I'm reading the full texts to pull out phenotype frequencies, variant lists and mechanism details.

Status: I've got the main literature, including the 2025–2026 reports. Now I'm checking the zebrafish model, mouse knockout and basic PKR biology, and then I'll write the report.

# LEUDEN syndrome (*EIF2AK2*-related leukoencephalopathy, developmental delay and episodic neurologic regression): research report

**How this report was made and what limits it.** This report covers MONDO:0030035 / OMIM #618877. The causal gene is ***EIF2AK2***, which encodes the kinase PKR. Full-text sources (PMC, OMIM, Orphanet, publisher sites) could not be fetched in this session because the proxy refused every connection. All findings below therefore come from web-search excerpts of abstracts, indexes and secondary pages.

- **Quotes:** these are short abstract-level excerpts. Check them against the source before using them as exact quotes.
- **Identifiers:** PMIDs are given only where one surfaced in a retrieved record.
- **Ontology terms:** given by label only. I did not retrieve their HPO, GO, CL, UBERON, CHEBI or NCIT IDs, so look them up before entering them.
- **Gaps:** sections with no retrievable evidence say so.

---

## 1. Disease information

**Overview.** LEUDEN is an autosomal dominant neurodevelopmental disorder caused by heterozygous, mostly de novo, missense variants in ***EIF2AK2***.
- Global developmental delay is apparent in early childhood, and there are episodes of neurologic regression, often triggered by fever or infection ([MedGen C5394367 mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/bd92c530490f55ed2fd68cfd16ea8c327904c65c/www.ncbi.nlm.nih.gov/medgen/C5394367/index.html)).
- Brain MRI usually shows diffuse white-matter abnormalities: hypomyelination or delayed myelination ([MedGen](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/bd92c530490f55ed2fd68cfd16ea8c327904c65c/www.ncbi.nlm.nih.gov/medgen/C5394367/index.html)).
- The disorder was first described by Mao et al. in 2020 (PMID 32197074; [PubMed](https://pubmed.ncbi.nlm.nih.gov/32197074/)).

**Identifiers**

| Resource | ID | Source |
|---|---|---|
| OMIM (phenotype) | #618877 | [PMC7862097](https://pmc.ncbi.nlm.nih.gov/articles/PMC7862097) |
| OMIM (gene) | *176871 (*EIF2AK2*) | [OMIM](https://www.ncbi.nlm.nih.gov/omim/176871) |
| MONDO | MONDO:0030035 | [ClinVar Miner](https://clinvarminer.genetics.utah.edu/variants-by-mondo-condition/30035) |
| MedGen | C5394367 | [MedGen](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/bd92c530490f55ed2fd68cfd16ea8c327904c65c/www.ncbi.nlm.nih.gov/medgen/C5394367/index.html) |
| KEGG DISEASE | H02457 ("Developmental delay, leukoencephalopathy, and neurologic decompensation") | [KEGG](https://www.kegg.jp/entry/H02457) |
| LOVD disease | 06497 | [LOVD](https://databases.lovd.nl/shared/diseases/06497) |
| Orphanet, ICD-10/11, MeSH | Not found | No retrieved source gives a disease-specific code |

**Synonyms:** LEUDEN; LEUDEN syndrome; *EIF2AK2*-related neurodevelopmental disorder with leukoencephalopathy, developmental delay and episodic neurologic regression ([Calame 2021, PMID 33553620](https://neurology.org/doi/abs/10.1212/nxg.0000000000000539)). Mao et al. used "developmental delay, leukoencephalopathy, and neurologic decompensation".

**Source of the evidence.** Everything comes from aggregated case series and individual case reports. There are no EHR-scale or registry data.

## 2. Etiology

**Cause.** Heterozygous germline *EIF2AK2* missense variants, almost all de novo.
- Mao et al. "describe the identification of nine unrelated individuals with heterozygous de novo missense variants in EIF2AK1 (1/9) or EIF2AK2 (8/9)" (PMID 32197074; [Mao 2020, AJHG 106:570–583](https://www.cell.com/ajhg/fulltext/S0002-9297(20)30076-8)).
- The *EIF2AK1* case belongs to a separate entity. It is not part of MONDO:0030035.

**Genetic risk factors.**
- The only established risk factor is the pathogenic *EIF2AK2* variant.
- A 2026 case report adds a de novo 2p22.2 tetrasomy/trisomy that includes *EIF2AK2* in a child with global developmental delay. The authors suggest a dosage-dependent gain-of-function effect, but this is a hypothesis ([Frontiers in Pediatrics 2026, doi:10.3389/fped.2026.1755339](https://www.frontiersin.org/journals/pediatrics/articles/10.3389/fped.2026.1755339/full)).

**Environmental triggers (not causes).** Febrile illness and infection trigger decompensation. "Individuals with EIF2AK2 variants also exhibit neurological regression in the setting of febrile illness or infection" (PMID 32197074).

**Protective factors and gene–environment interaction.**
- No protective variants or modifier genes have been reported.
- The key interaction is that infection or fever acts on a mutant PKR, the kinase that senses viral double-stranded RNA, and this precipitates regression. This is inferred from clinical observation and PKR biology. It has not been tested experimentally in LEUDEN.

## 3. Phenotypes

**Frequencies.** These come from the Mao cohort. The bioRxiv preprint (n=8) reported ([bioRxiv 757039](https://www.biorxiv.org/content/10.1101/757039v1.full); [ResearchGate](https://www.researchgate.net/publication/335864992_De_novo_EIF2AK1_and_EIF2AK2_variants_are_associated_with_developmental_delay_leukoencephalopathy_and_neurologic_decompensation)):
- "white matter alterations (8/8), developmental delay (8/8)"
- ataxia (6/8), hypotonia (6/8), hypertonia (5/8), involuntary movements (3/8)

The published version (n=9) reports white-matter alterations 9/9, developmental delay 9/9, impaired language 9/9 and cognitive impairment 8/9 ([escholarship](https://escholarship.org/uc/item/3xx673sg)). Note that the published counts include the *EIF2AK1* patient.

| Phenotype (suggested HPO label) | Type | Onset / course | Frequency | Source |
|---|---|---|---|---|
| Global developmental delay | Sign | Infancy or early childhood; static baseline | 9/9 | PMID 32197074 |
| Leukodystrophy / CNS hypomyelination / delayed myelination | Imaging | Early childhood; can be severe | 9/9 | PMID 32197074; PMID 37284702 |
| Delayed speech and language development | Sign | Childhood | 9/9 | PMID 32197074 |
| Intellectual disability | Sign | Childhood | 8/9 | PMID 32197074 |
| Developmental regression (episodic, triggered by fever or infection) | Course feature | Childhood; episodic | Common in *EIF2AK2* cases, but not universal | PMID 32197074; [PMC10240855](https://pmc.ncbi.nlm.nih.gov/articles/PMC10240855) |
| Hypotonia (can evolve into spasticity) | Sign | Infancy | 6/8 | Preprint; PMID 37284702 |
| Hypertonia / spasticity | Sign | Childhood | 5/8 | Preprint |
| Ataxia | Sign | Childhood | 6/8 | Preprint |
| Involuntary movements / dystonia | Sign | Childhood | 3/8 | Preprint |
| Nystagmus (infantile, PMD-like) | Sign | Infancy | Case reports | PMID 37284702; PMID 33553620 |
| Seizures | Sign | Variable | "many"; not quantified | MedGen |
| Autistic behavior | Behavioral | Childhood | Reported comorbidity | [PMC10240855](https://pmc.ncbi.nlm.nih.gov/articles/PMC10240855) |
| Recurrent infections / possible specific antibody deficiency | Laboratory | Early childhood | Single case | [CIS 2025 abstract](https://rupress.org/jhi/article/1/CIS2025/CIS2025abstract.179/277578/Immunoglobulin-Replacement-Therapy-in-a-Child-with) |

**Quality of life.** No EQ-5D, SF-36 or other quality-of-life data exist. The main functional burdens are motor disability (ataxia, spasticity), language impairment and intellectual disability.

**Allelic dystonia phenotype.** Other *EIF2AK2* missense variants cause early-onset generalized dystonia, inherited dominantly, recessively or de novo. Some of those patients also have intellectual disability or spasticity (Kuipers 2021, PMID 33236446; [repub.eur.nl](https://repub.eur.nl/pub/132620)). The two presentations overlap clinically.

## 4. Genetic and molecular information

**Gene.** *EIF2AK2* (protein kinase R, PKR), a serine/threonine kinase.
- **Location:** chromosome 2p22.2 ([Frontiers 2026](https://www.frontiersin.org/journals/pediatrics/articles/10.3389/fped.2026.1755339/full)). One secondary summary of Calame said "2q22.2", which appears to be a typo.
- **Gene identifiers:** OMIM *176871. The HGNC and NCBI Gene IDs were not retrieved.
- **Function:** the EIF2AKs phosphorylate eIF2α (EIF2S1), "which then inhibits EIF2B activity" ([escholarship](https://escholarship.org/uc/item/3xx673sg)).

**Reported variants**

| Variant | Phenotype | Origin | Source |
|---|---|---|---|
| p.Met11Leu | LEUDEN (patient fibroblast line) | De novo | PMID 32197074 |
| p.Tyr133Phe | LEUDEN (patient fibroblast line) | De novo | PMID 32197074 |
| c.1382C>G p.Ser461Cys | LEUDEN; a separate case also treated with IVIG | De novo | PMID 32197074; CIS 2025 |
| c.290C>T p.Ser97Phe | LEUDEN, PMD-like | De novo | PMID 33553620 |
| c.326C>T p.Ala109Val | LEUDEN, PMD-like | De novo | PMID 33553620 |
| c.325G>T p.Ala109Ser (NM_001135651.3) | Hypomyelinating leukodystrophy, PMD-like; recurrent | De novo | PMID 37284702; [Russian report 2025](https://www.ped-perinatology.ru/jour/article/download/2315/1666) |
| p.Gly130Arg | Dystonia (allelic) | De novo or dominant; 9 patients in 3 families | PMID 33236446 |
| p.Gly138Ala | Dystonia (allelic) | — | PMID 33236446 |
| p.Asn32Thr | Dystonia (allelic) | Homozygous; consanguineous parents | PMID 33236446 |
| p.Pro31Arg | Dystonia (allelic) | — | [Dystonia review 2023](https://frontierspartnerships.org/articles/10.3389/dyst.2023.11718/full) |
| 2p22.2 tetrasomy/trisomy (13 genes, including *EIF2AK2*) | Global developmental delay | De novo | Frontiers 2026 |

- **Variant location:** variants cluster in the kinase domain or the dsRNA-binding domains ([humandiseasegenes.nl](https://humandiseasegenes.nl/eif2ak2)).
- **Population frequency:** the dystonia variants are absent from gnomAD (PMID 33236446). gnomAD data for the LEUDEN variants were not retrieved.
- **ClinVar:** a variant list exists under MONDO:0030035 ([ClinVar Miner](https://clinvarminer.genetics.utah.edu/variants-by-mondo-condition/30035)). Individual ACMG classifications were not retrieved. The IVIG abstract calls p.Ser461Cys "likely pathogenic".
- **Origin:** germline. No somatic disease role has been reported.
- **Panel curation:** Genomics England PanelApp rates *EIF2AK2* Green for "Inherited white matter disorders" and Amber for "Early onset or syndromic epilepsy" ([PanelApp 42](https://panelapp.genomicsengland.co.uk/panels/42/gene/EIF2AK2/); [PanelApp 402](https://panelapp.genomicsengland.co.uk/panels/402/gene/EIF2AK2/)).

**Functional consequence (disputed).**
- **LEUDEN variants (Mao):**
  - Patient fibroblasts showed reduced phospho-eIF2α with stable total PKR, and "ATF4 protein level … is significantly decreased in all three fibroblast cell lines."
  - Because PKR must dimerize, "the most likely pathogenic mechanism … is dominant-negative" (PMID 32197074; [ResearchGate](https://www.researchgate.net/publication/340045403_De_novo_EIF2AK1_and_EIF2AK2_Variants_Are_Associated_with_Developmental_Delay_Leukoencephalopathy_and_Neurologic_Decompensation)).
- **Dystonia variants (Kuipers):** these showed "prolonged phosphorylation of EIF2AK2 Thr446 and downstream target eIF2α-Ser51 … in response to poly(I:C)", which suggests gain of function (PMID 33236446; [Wiley](https://onlinelibrary.wiley.com/doi/10.1002/ana.25973)).
- **Reviews:** these note "disparate effects" across studies ([Dystonia 2023](https://frontierspartnerships.org/articles/10.3389/dyst.2023.11718/full)).

**Modifier genes, epigenetics, chromosomal abnormalities.** No modifier genes or epigenetic findings have been reported. The only chromosomal abnormality is the 2p22.2 copy-number gain above (one case).

## 5. Environmental information

- **Infectious triggers:** febrile illness and viral infection, with no specific pathogen identified (PMID 32197074; CIS 2025 abstract, "regressions followed viral infections").
- **Toxins and lifestyle:** none reported. CTD has no relevant entries.

## 6. Mechanism and pathophysiology

**Causal chain**

1. A heterozygous *EIF2AK2* missense variant (dsRNA-binding or kinase domain) **results in** an abnormal PKR protein. Demonstrated (PMID 32197074; PMID 33236446).
2. Abnormal PKR **leads to** disturbed phosphorylation of eIF2α at Ser51. Here the mechanism branches:
   - **2a.** LEUDEN variants reduce basal kinase activity and lower phospho-eIF2α and ATF4. This was shown in fibroblasts and cell lines (PMID 32197074). The proposed dominant-negative interference with the wild-type dimer is inferred, not demonstrated.
   - **2b.** Dystonia variants produce prolonged or excessive phospho-eIF2α after a dsRNA mimic (poly(I:C)). Demonstrated in fibroblasts (PMID 33236446).
3. Dysregulated phospho-eIF2α **leads to** an abnormal integrated stress response (ISR), through altered eIF2B (guanine-nucleotide exchange factor) activity, translational control and ATF4 output. Partly demonstrated.
4. ISR dysregulation in the brain, especially in myelinating glia, **results in** hypomyelination or abnormal white matter. This is inferred from the parallel with vanishing white matter disease (CACH/VWM, caused by *EIF2B* variants): the variants "cause a neurodevelopmental syndrome that may share phenotypic and pathogenic mechanisms with CACH/VWM" (PMID 32197074). It has not been shown directly in LEUDEN tissue.
5. Infection or fever produces dsRNA, interferon signaling and cellular stress, which activate PKR. In mutant cells this **leads to** a maladaptive stress response and acute neurologic decompensation or regression. Inferred.
6. Together, chronic white-matter dysfunction and dysregulated neuronal translation **result in** developmental delay, intellectual disability and motor signs (ataxia, spasticity, dystonia). Inferred.

**Supporting biology**
- **PKR in the immune response:** PKR is an interferon-induced sensor of dsRNA. *Pkr*-null mice have a reduced antiviral response to IFN-γ and poly(I:C) (Yang 1995, EMBO J, PMID 8557029; [PMC394734](https://pmc.ncbi.nlm.nih.gov/articles/PMC394734)).
- **PKR in neurons:** losing PKR boosts network excitability and memory through "IFN-γ-mediated selective reduction in GABAergic synaptic action" (Zhu 2011, Cell 147:1384; [PMC3569515](https://pmc.ncbi.nlm.nih.gov/articles/PMC3569515)).
- **eIF2α phosphorylation and movement:** changing phospho-eIF2α in either direction caused dystonia-like movements in *Drosophila*. ISRIB rescued longevity but not motor function (PMID 38798458; [PMC11118466](https://pmc.ncbi.nlm.nih.gov/articles/PMC11118466)).
- **Proposed infection–immune link:** a possible immune component (low IgG, suspected specific antibody deficiency) is reported in a single case (CIS 2025).

**Suggested GO and CL terms (labels only, IDs not retrieved)**
- **GO biological processes:** integrated stress response signaling; regulation of translational initiation in response to stress; negative regulation of viral genome replication / response to dsRNA; myelination; central nervous system myelination.
- **GO molecular function:** eIF2α kinase activity; double-stranded RNA binding.
- **CL cell types:** oligodendrocyte; astrocyte (inferred from VWM); neuron; GABAergic interneuron; fibroblast (experimental system).

**Molecular profiling.** No transcriptomic, proteomic, metabolomic, single-cell or CRISPR-screen data specific to LEUDEN were found.

## 7. Anatomical structures affected

- **Organ and system:** brain and central nervous system. The immune system may be involved (one case).
- **Sites (suggested UBERON labels):** cerebral white matter; central nervous system; cerebellum (inferred from ataxia).
- **Lateralization:** white-matter involvement is diffuse and symmetric. Calame et al. report PMD-like "diffuse, symmetric hypomyelination" ([PMC10240855](https://pmc.ncbi.nlm.nih.gov/articles/PMC10240855)).
- **Subcellular (suggested GO cellular component labels):** cytosol; ribosome (PKR acts on the translation-initiation machinery).

## 8. Temporal development

- **Onset:** infancy or early childhood. Infantile nystagmus and hypotonia can be the first signs. In one case, severe hypomyelination was seen on MRI at age 2 and the diagnosis came at age 5 (PMID 37284702).
- **Course:** a chronic developmental baseline with superimposed episodes of regression during febrile illness. Recovery after an episode is variable. One case had no fever-induced regression ([PMC10240855](https://pmc.ncbi.nlm.nih.gov/articles/PMC10240855)).
- **Disease length:** lifelong. No natural-history study, staging system or remission data exist.
- **Critical period:** febrile illnesses in early childhood (inferred).

## 9. Inheritance and population

- **Inheritance:** autosomal dominant, almost always de novo (OMIM #618877; PMID 32197074). The allelic dystonia phenotype can also be recessive (homozygous p.Asn32Thr) (PMID 33236446).
- **Penetrance:** appears complete for de novo LEUDEN variants, based on small numbers. In dystonia families, p.Gly130Arg segregated in 3 families.
- **Expressivity:** variable, ranging from PMD-like severe hypomyelination to milder delay, with or without regression.
- **Prevalence:** unknown and ultra-rare. About 10 LEUDEN individuals had been published by 2021–2023 ([PMC10240855](https://pmc.ncbi.nlm.nih.gov/articles/PMC10240855)), with more case reports since (2023–2026).
- **Population patterns:** no founder effects, carrier frequency or ethnic predilection reported. The reported LEUDEN cases skew male (both Calame patients and the IVIG case), but the numbers are too small to establish a sex ratio.
- **Recurrence:** germline mosaicism has not been reported. Because cases are de novo, recurrence risk is low but not zero.

## 10. Diagnostics

- **Genetic testing:** trio exome sequencing is the main route to diagnosis. It found every published LEUDEN case, including on reanalysis (PMID 33553620; PMID 32197074).
  - *EIF2AK2* is on Genomics England white-matter and epilepsy panels.
  - Chromosomal microarray or genome sequencing can detect 2p22.2 copy-number gains.
  - No biochemical biomarker exists.
- **Imaging:** brain MRI shows diffuse hypomyelination or delayed myelination.
- **Functional assays (research only):** phospho-eIF2α, ATF4 and the poly(I:C) response in fibroblasts.
- **Differential diagnosis:**
  - Pelizaeus-Merzbacher disease (*PLP1*) and other hypomyelinating leukodystrophies. Calame et al.: "a history of developmental regression with febrile illnesses" helps distinguish LEUDEN (PMID 33553620).
  - CACH/VWM (*EIF2B1–5*).
  - *EIF2AK1*-related disorder.
  - *EIF2AK2*/*PRKRA* (DYT16) dystonias.
- **Screening:** no newborn or carrier screening is available.

## 11. Outcome and prognosis

- No survival, mortality or life-expectancy data are available.
- Morbidity includes persistent developmental delay, intellectual disability (8/9) and motor disability.
- Regression episodes can cause stepwise loss of skills.
- No prognostic biomarkers have been identified.

## 12. Treatment

There is no disease-modifying therapy. Preclinical data suggest PKR inhibition, but no clinical trial exists ([Frontiers 2026](https://www.frontiersin.org/journals/pediatrics/articles/10.3389/fped.2026.1755339/full)).

**Reported or proposed interventions (suggested NCIT labels in brackets)**
- **Intravenous immunoglobulin [Immunoglobulin Therapy]:**
  - One child received monthly IVIG from age 4. Infections then fell in frequency and severity, and the child "showed neurological improvements without regression during viral illnesses."
  - The authors state "further studies are needed" (CIS 2025 abstract). This is single-case, low-level evidence.
- **Deep brain stimulation [Deep Brain Stimulation]:** partial response in *EIF2AK2* p.Gly130Arg dystonia (allelic phenotype) ([PMC8810423](https://pmc.ncbi.nlm.nih.gov/articles/PMC8810423)).
- **ISRIB and trazodone (preclinical only):** a 2026 *Metabolic Brain Disease* study reportedly found that the G130R variant causes hyperkinesis in zebrafish, partly rescued by trazodone, with a similar rescue from ISRIB. The authors conclude G130R has a gain-of-function effect ([Springer, doi:10.1007/s11011-026-02036-y](https://link.springer.com/article/10.1007/s11011-026-02036-y)). This is known only from a search snippet and was not confirmed on a second search.
- **Supportive care:** physical, occupational and speech therapy; anti-seizure medication when seizures occur; prompt management of fever and infection. This is general practice; no guidelines specific to LEUDEN exist.
- **Clinical trials, gene therapy, ASOs, pharmacogenomics:** none found.

## 13. Prevention

- **Primary prevention:** not applicable, since the disease is de novo.
- **Genetic counseling:** low recurrence risk. Prenatal or preimplantation testing is possible once the familial variant is known.
- **Tertiary prevention (inferred):** reducing febrile illness through vaccination, infection control and prompt antipyretic treatment, and possibly IVIG in children with an antibody deficiency (single case). This is the logical strategy, but there is no evidence for it.

## 14. Other species

- No naturally occurring disease has been reported. No OMIA entry was found.
- PKR is conserved across vertebrates. Orthologs include mouse *Eif2ak2* (*Pkr*) and zebrafish *eif2ak2* (zebrafish also has a related *pkz*; not retrieved). Their NCBI Gene IDs were not retrieved.
- No zoonotic relevance.

## 15. Model organisms

| Model | Phenotype | Fit to LEUDEN | Source |
|---|---|---|---|
| *Pkr*⁻/⁻ mouse (knockout) | Normal appearance; reduced IFN-γ / poly(I:C) antiviral response | Poor: no leukoencephalopathy reported | PMID 8557029 |
| *Pkr*⁻/⁻ mouse and PKR inhibitor in wild-type mice | More network excitability, better memory, larger L-LTP, via IFN-γ disinhibition | Neuronal role of PKR only | [PMC3569515](https://pmc.ncbi.nlm.nih.gov/articles/PMC3569515) |
| Zebrafish expressing *EIF2AK2* G130R (dystonia allele) | Hyperkinesis, rescued by trazodone or ISRIB | Movement phenotype only | Springer 2026 (snippet only) |
| *Drosophila* with altered phospho-eIF2α | Dystonia-like movements | ISR pathway model | PMID 38798458 |
| Patient fibroblasts | Altered phospho-eIF2α and ATF4 | Cellular mechanism | PMID 32197074; PMID 33236446 |
| *eif2b* zebrafish mutants (VWM) | Myelination defects, ISR activation | Pathway analog for white-matter disease | [eLife 56319](https://elifesciences.org/articles/56319) |

**Key gap:** no knock-in model of a LEUDEN-specific variant has been reported, and no model reproduces the leukoencephalopathy or the fever-triggered regression.

---

### Key references
- Mao D et al. Am J Hum Genet 2020;106:570–583. PMID 32197074. doi:10.1016/j.ajhg.2020.02.016
- Calame DG et al. Neurol Genet 2020/2021;7:e539. PMID 33553620
- Macintosh J et al. Child Neurol Open 2023. PMID 37284702. doi:10.1177/2329048X231176673
- Kuipers DJS et al. Ann Neurol 2021;89:485–497. PMID 33236446. doi:10.1002/ana.25973
- Yang YL et al. EMBO J 1995;14:6095–6106. PMID 8557029
- Zhu PJ et al. Cell 2011;147:1384–1396. [PMC3569515](https://pmc.ncbi.nlm.nih.gov/articles/PMC3569515)
- The role of PKR in dystonia (review). Dystonia 2023. doi:10.3389/dyst.2023.11718
- De novo tetrasomy/trisomy of 2p22.2 involving *EIF2AK2*. Front Pediatr 2026. doi:10.3389/fped.2026.1755339
- IVIG in LEUDEN. J Hum Immun, CIS 2025 abstract ([link](https://rupress.org/jhi/article/1/CIS2025/CIS2025abstract.179/277578/Immunoglobulin-Replacement-Therapy-in-a-Child-with))

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 19 |
| Resolved | 13 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 6 |
| Quoted claims checked | 3 |
| Quoted claims found in source | 2 |
| Quoted claims **not** found in source | 1 |
| Quoted claims with nothing to check against | 2 |
| References weighed for topical relevance | 13 |
| On topic | 7 |
| Off topic | 1 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:32197074` *(abstract only)*: "the most likely pathogenic mechanism … is dominant-negative"
  - closest text in source: "Our findings indicate that EIF2AK2 missense variants cause a neurodevelopmental syndrome that may share phenotypic and pathogenic mechanisms with CACH/VWM."

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:38798458` (2 mentions) - eIF2α phosphorylation evokes dystonia-like movements with D2-receptor and cholinergic origin and abnormal neuronal connectivity.
  - shared terms: dystonia

Weighed against this report's own most characteristic terms: `eif2ak2`, `regression`, `variant`, `pkr`, `leuden`, `developmental`, `dystonia`, `disease`, `delay`, `novo`, `infection`, `phenotype`, `hypomyelination`, `gene`, `illness`, `mao`, `found`, `abstract`, `calame`, `cis`.

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `PMC:PMC3569515`: "IFN-γ-mediated selective reduction in GABAergic synaptic action"
  - The PMC ID service was unreachable, so the quote was not checked
- `PMC:PMC10240855`: "diffuse, symmetric hypomyelination"
  - The PMC ID service was unreachable, so the quote was not checked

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

- `MONDO:0030035` (4 mentions) - the report calls it "MONDO"; MONDO calls it **leukoencephalopathy, developmental delay, and episodic neurologic regression syndrome**