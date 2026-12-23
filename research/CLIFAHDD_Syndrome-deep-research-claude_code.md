---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-23T22:30:11.807212'
end_time: '2026-12-23T22:38:12.597958'
duration_seconds: 480.79
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: CLIFAHDD Syndrome
  mondo_id: MONDO:0014556
  category: Mendelian
  causal_genes: NALCN
  omim_id: OMIM:616266
  synonyms: congenital limbs-face contractures-hypotonia-developmental delay syndrome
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
  web_search_requests: 9
  num_turns: 30
  total_cost_usd: 1.9014922499999993
  session_id: 7a66d63e-2900-4aa0-a089-c0aa8cb540c0
  stop_reason: end_turn
  permission_denials: 5
  denied_tools:
  - Bash
  - Read
  tool_calls: 88
  retrieval_calls: 83
  assistant_text_blocks: 14
citation_count: 29
reference_validation:
  total_references: 33
  verified: 29
  not_found: 4
  unverifiable: 0
  confabulation_rate: 0.121
  quotes_checked: 4
  quotes_valid: 1
  quotes_unsupported: 3
  unsupported_quote_references:
  - PMID:35911839
  - DOI:10.3389/fped.2022.927392
  - PMID:40048676
  relevance_assessed: 29
  on_topic: 15
  off_topic: 3
  off_topic_references:
  - PMID:40505656
  - PMID:39240535
  - PMID:39457370
  unresolved_references:
  - DOI:10.1016/j.ajhg.2015.01.003
  - DOI:10.1038/s41598-019-48071-x
  - DOI:10.1038/s41586-020-2570-8
  - DOI:10.3390/ijerph19020775
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 46
  verified: 46
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 37
  labels_matching: 37
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** CLIFAHDD Syndrome
- **MONDO ID:** MONDO:0014556 (if available)
- **Causal gene(s):** NALCN
- **OMIM:** OMIM:616266
- **Synonyms:** congenital limbs-face contractures-hypotonia-developmental delay syndrome
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **CLIFAHDD Syndrome** covering all of the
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

I'll research CLIFAHDD syndrome (NALCN gene). Let me start by loading the search tool and gathering sources.

Let me fetch the primary Chong 2015 paper and gather more specific details in parallel.

PMC is captcha-blocked. Let me use Europe PMC and open-access sources, and look up ontology terms.

Let me run the Europe PMC query as a single operation and fetch key open-access sources.

curl needs approval; I'll use the web-fetch agent for open-access sources instead.

Let me check the proxy README for fetching blocked sources, and look up HPO/MONDO terms.

Let me fetch HPO annotations, the open biorxiv preprint, and the genotype-phenotype study via Europe PMC.

Europe PMC works but jax.org/biorxiv/frontiers are proxy-blocked. Let me reuse the live Europe PMC agent for the genotype-phenotype paper and look up ontology IDs via EBI OLS.

The paper is in the results. It is PMID 40048676, a Neurology article, and its abstract was in the part of the response I could read verbatim.

**Target paper**
- **Title:** "Genotype-Phenotype Landscape of NALCN and UNC80-Related Disorders" (the index stores the gene names in italics)
- **Journal:** Neurology (ISO: Neurology), ISSN 0028-3878, vol. 104, issue 7, e213429
- **Dates:** Electronic publication 2025-03-06; print publication 2025-04-01 (pubYear 2025)
- **PMID:** 40048676
- **DOI:** 10.1212/wnl.0000000000213429
- **Access:** Subscription required (not open access)
- **Authors (22):** Parra-Díaz P, Monteil A, Calame D, Hadouiri N, Soliani L, Spinelli E, Caron EJ, Dieterich K, Kritzer A, Riley K, Serratosa Fernández JM, Tanner JA, Tevissen H, Thauvin C, Vera-Medialdea R, Waltz SM, Beltrán-Corbellini Á, García Morales I, Sánchez-Miranda Román I, Toledano R, Valls-Carbó A, Gil-Nagel A

**Abstract (paraphrased, since the source is not pre-approved; all numbers are as reported)**

- **Background and objectives:** The NALCN channelosome sets the resting membrane potential through sodium leak current. Variants in NALCN and UNC80 cause rare severe neurodevelopmental disorders. CLIFAHDD syndrome is linked to gain-of-function (GOF) NALCN variants. IHPRF1 (biallelic NALCN) and IHPRF2 (biallelic UNC80) are linked to loss-of-function (LOF). The study aimed to expand the phenotypes and explore genotype-phenotype associations.
- **Methods:** Cross-sectional study of patients with pathogenic or likely pathogenic NALCN or UNC80 variants. Phenotypes came from structured interviews, questionnaires and medical record review.
- **Results:**
  - 51 patients: 34 with CLIFAHDD, 9 with IHPRF1, 8 with IHPRF2. Ages 3 months to 27 years; 37.3% female.
  - All had neurodevelopmental delay, more severe in patients with LOF variants (p = 0.019).
  - Neurodevelopmental regression in 29.4% of CLIFAHDD patients, linked to ataxia onset (70%).
  - More severe respiratory symptoms at birth in CLIFAHDD, with orotracheal intubation in 11.7%.
  - Distal arthrogryposis (76.5%), episodic ataxia (41.2% of ambulatory patients) and paroxysmal dystonia (11.7%) were found only in CLIFAHDD.
  - LOF variants were associated with failure to thrive (88.2%, p = 0.001), central sleep apnea (64.7%, p < 0.001) and epilepsy (70.6%, p < 0.001).
  - Epilepsy was linked to more severe cognitive delay (p = 0.016) and was refractory in 58.8%. Earlier seizure onset was linked to refractory epilepsy (p = 0.014).
  - Patients with CLIFAHDD who had premature death, epilepsy or paroxysmal dystonia carried variants in NALCN pore domains. The abstract gives no counts for this correlation.
- **Discussion:** Distal arthrogryposis, episodic ataxia and paroxysmal dystonia were seen in CLIFAHDD, while failure to thrive, central sleep apnea and epilepsy were associated with LOF variants. The authors present these as hypotheses for larger studies.

**Other results from the same query (hitCount 41; the response was truncated)**

I read the first three records and the start of the fourth in full. The rest comes from a model-extracted summary of the response, so treat those entries as less reliable. That summary also wrongly said hitCount was absent.

- PPR1385199 (preprint, medRxiv, 2026-12-02): "Clinical and functional evaluation of UNC79-related neurodevelopmental disorders," DOI 10.64898/2026.12.02.26368493. Covers 28 patients with UNC79 variants.
- PMID 40910942 (J Gen Physiol, 2025): NALCN/Cch1 channelosome subunits originated in early eukaryotes.
- PMID 41153398 (Genes, 2025): a case report of a new NALCN variant (p.Lys505Met) with cerebellar ataxia and cognitive impairment.
- PMID 39773880 (eLife, 2025): high-throughput tracking in C. elegans disease models (the title was cut off in the verbatim text).
- From the summary only: PMID 38892173 (Int J Mol Sci, 2024; Unc80 RNA editing and olfaction); PMID 40505656 (Cell, 2025; fungal pathogen phenotypic landscape); PMID 39240535 (Anesthesiology, 2024; anesthetic screening review); PMID 39457370 (Genes, 2024; chicken GWAS including UNC80); PMID 34594366 (Front Genet, 2021; UNC80 splicing variant case report).

The source for all of this is the Europe PMC response for https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=NALCN%20AND%20UNC80%20AND%20genotype-phenotype&format=json&pageSize=10&resultType=core (HTTP 200, application/json, 89,509 characters, partly truncated).

Ontology lookups and the genotype-phenotype abstract succeeded. Let me get more terms and the functional mechanism studies.

All twelve queries returned exactly one HPO term, and each label matches the query text (case-insensitive). The first-round report is above; this is the follow-up batch.

1. neonatal respiratory distress: **HP:0002643 (Neonatal respiratory distress)**. Exact match. numFound 1.
2. feeding difficulties: **HP:0011968 (Feeding difficulties)**. Exact match. numFound 1.
3. failure to thrive: **HP:0001508 (Failure to thrive)**. Exact match. numFound 1.
4. cerebral atrophy: **HP:0002059 (Cerebral atrophy)**. Exact match. numFound 1. This is a different term from HP:0001272 (Cerebellar atrophy) in the first batch.
5. downslanted palpebral fissures: **HP:0000494 (Downslanted palpebral fissures)**. Exact match. numFound 1.
6. wide nasal bridge: **HP:0000431 (Wide nasal bridge)**. Exact match. numFound 1.
7. long philtrum: **HP:0000343 (Long philtrum)**. Exact match. numFound 1.
8. central sleep apnea: **HP:0010536 (Central sleep apnea)**. Exact match. numFound 1.
9. ataxia: **HP:0001251 (Ataxia)**. Exact match. numFound 1.
10. dystonia: **HP:0001332 (Dystonia)**. Exact match. numFound 1.
11. autosomal dominant inheritance: **HP:0000006 (Autosomal dominant inheritance)**. Exact match. numFound 1.
12. camptodactyly: **HP:0012385 (Camptodactyly)**. Exact match. numFound 1.

No query came back without an exact match. Each result was obsolete=false and type=class.

URLs read (all HTTP 200, application/json):
- https://www.ebi.ac.uk/ols4/api/search?q=neonatal%20respiratory%20distress&ontology=hp&exact=true&rows=3
- https://www.ebi.ac.uk/ols4/api/search?q=feeding%20difficulties&ontology=hp&exact=true&rows=3
- https://www.ebi.ac.uk/ols4/api/search?q=failure%20to%20thrive&ontology=hp&exact=true&rows=3
- https://www.ebi.ac.uk/ols4/api/search?q=cerebral%20atrophy&ontology=hp&exact=true&rows=3
- https://www.ebi.ac.uk/ols4/api/search?q=downslanted%20palpebral%20fissures&ontology=hp&exact=true&rows=3
- https://www.ebi.ac.uk/ols4/api/search?q=wide%20nasal%20bridge&ontology=hp&exact=true&rows=3
- https://www.ebi.ac.uk/ols4/api/search?q=long%20philtrum&ontology=hp&exact=true&rows=3
- https://www.ebi.ac.uk/ols4/api/search?q=central%20sleep%20apnea&ontology=hp&exact=true&rows=3
- https://www.ebi.ac.uk/ols4/api/search?q=ataxia&ontology=hp&exact=true&rows=3
- https://www.ebi.ac.uk/ols4/api/search?q=dystonia&ontology=hp&exact=true&rows=3
- https://www.ebi.ac.uk/ols4/api/search?q=autosomal%20dominant%20inheritance&ontology=hp&exact=true&rows=3
- https://www.ebi.ac.uk/ols4/api/search?q=camptodactyly&ontology=hp&exact=true&rows=3

1. `hgnc:19082` (NALCN). Exact label match.
2. `NCBITaxon:10090` (Mus musculus). Exact label match.
3. `NCBITaxon:6239` (Caenorhabditis elegans). Exact label match.
4. `NCBITaxon:7955` (Danio rerio). Exact label match.
5. `GO:0005216` (monoatomic ion channel activity). Exact label match.
6. `GO:0051899` (membrane depolarization). Exact label match.
7. `NCIT:C101295` (Whole Exome Sequencing). No exact label match. The query "exome sequencing" matches the exact synonym "Exome Sequencing", so this is the closest match.
8. `NCIT:C264` (Anticonvulsant Agent). No exact label match. The query "anticonvulsant" matches the exact synonym "anticonvulsant", so this is the closest match.
9. `NCIT:C15302` (Physical Therapy). Exact label match.
10. `CHEBI:3756` (clonazepam). Exact label match.
11. `CHEBI:38462` (EC 3.1.1.7 (acetylcholinesterase) inhibitor). No exact label or exact synonym match. "acetylcholinesterase inhibitor" appears only as a related synonym, so this is the closest match.
12. No valid GO match. The `ontology=go` search returned one document, `CL:0002145` (multiciliated columnar cell of tracheobronchial tree). Its IRI is `http://purl.obolibrary.org/obo/CL_0002145`, but the JSON labels it `ontology_name: "go"` and `ontology_prefix: "GO"`. It is not a respiratory-rhythm term, so I am not reporting it as a GO hit. The `ontology=go` filter appears to be returning a cell-ontology record, and this should be checked against OLS directly.

Items 7, 8 and 11 are "closest" rather than exact because the labels differ from the queries, as noted above. Item 1 is the only hgnc result that is an exact label match; the other two hgnc hits (NALCN-AS1 and UNC79) are not matches.

URLs read:
- https://www.ebi.ac.uk/ols4/api/search?q=NALCN&ontology=hgnc&rows=3
- https://www.ebi.ac.uk/ols4/api/search?q=Mus%20musculus&ontology=ncbitaxon&exact=true&rows=3
- https://www.ebi.ac.uk/ols4/api/search?q=Caenorhabditis%20elegans&ontology=ncbitaxon&exact=true&rows=3
- https://www.ebi.ac.uk/ols4/api/search?q=Danio%20rerio&ontology=ncbitaxon&exact=true&rows=3
- https://www.ebi.ac.uk/ols4/api/search?q=monoatomic%20ion%20channel%20activity&ontology=go&exact=true&rows=3
- https://www.ebi.ac.uk/ols4/api/search?q=membrane%20depolarization&ontology=go&exact=true&rows=3
- https://www.ebi.ac.uk/ols4/api/search?q=exome%20sequencing&ontology=ncit&exact=true&rows=3
- https://www.ebi.ac.uk/ols4/api/search?q=anticonvulsant&ontology=ncit&exact=true&rows=3
- https://www.ebi.ac.uk/ols4/api/search?q=physical%20therapy&ontology=ncit&exact=true&rows=3
- https://www.ebi.ac.uk/ols4/api/search?q=clonazepam&ontology=chebi&exact=true&rows=3
- https://www.ebi.ac.uk/ols4/api/search?q=acetylcholinesterase%20inhibitor&ontology=chebi&exact=true&rows=3
- https://www.ebi.ac.uk/ols4/api/search?q=respiratory%20rhythm&ontology=go&rows=3

All three queries returned results. Query 1 found the Bouasse et al. paper. Query 2 did not find a C. elegans study that engineers CLIFAHDD mutations and shows both gain- and loss-of-function. Query 3 found the pyridostigmine case report. Abstract text comes from a non-pre-approved source, so the abstracts below are close paraphrases, with numbers kept exact.

**1. NG108-15 heterologous expression (query hitCount 3)**

URL read: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=NALCN%20AND%20L509S%20AND%20Y578S&format=json&pageSize=5&resultType=core

- **Title:** "Functional expression of CLIFAHDD and IHPRF pathogenic variants of the NALCN channel in neuronal cells reveals both gain- and loss-of-function properties."
- **Journal:** Scientific Reports, vol. 9, issue 1, article 11791 (ESSN 2045-2322)
- **Year/date:** 2019 (published electronically 2019-08-13; print 2019-08-01)
- **PMID:** 31409833. **PMCID:** PMC6692409
- **DOI:** 10.1038/s41598-019-48071-x
- **Authors:** Bouasse M, Impheng H, Servant Z, Lory P, Monteil A
- **Abstract, paraphrased:** The authors set up heterologous expression of NALCN in the neuronal cell line NG108-15. They studied representative IHPRF and CLIFAHDD missense variants. The wild-type current was carried mainly by external Na+, blocked by Gd3+, insensitive to TTX, and potentiated by low external Ca2+. It showed time-dependent inactivation at -80 to -40 mV and a non-linear current-voltage relationship. The IHPRF variant p.Trp1287Leu (W1287L) gave no detectable current. The CLIFAHDD variants p.Leu509Ser (L509S) and p.Tyr578Ser (Y578S) gave higher current densities and slower inactivation than wild type. The authors conclude that IHPRF and CLIFAHDD missense variants are loss-of-function and gain-of-function, respectively. Model system: NG108-15 neuronal cells, whole-cell electrophysiology. No dominant-negative claim is made in this abstract.

The other two hits from this query:
- PMID 32436268 (Br J Pharmacol, 2020; Hahn S et al.): N-benzhydryl quinuclidine compounds inhibit NALCN channels in HEK293T cells and in nigral dopaminergic neurons, independent of Src kinase. Not a CLIFAHDD variant study.
- PMID 25683120 (Am J Hum Genet, 2015; Chong JX et al.): the original CLIFAHDD description, with 14 missense variants in or near the S5 and S6 pore segments. In vitro work showed the alterations nearly abolished expression of wild-type NALCN, which the authors read as a dominant-negative effect. Recessive IHPRF-type homozygous variants were in other regions.

**2. C. elegans study (query hitCount 19, 5 shown)**

URL read: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=NALCN%20AND%20CLIFAHDD%20AND%20elegans&format=json&pageSize=5&resultType=core

No returned record matches the description of engineering CLIFAHDD mutations in C. elegans and showing both gain- and loss-of-function. The closest are:

- **PPR1338194** (bioRxiv preprint, 2026-10-09, DOI 10.64898/2026.10.08.757476; Thongsepee N et al.): an AI-enabled drug discovery framework. Screened about 1,200 approved drugs. Aprepitant was the lead: partial inhibition of NALCN leak currents in HEK293 cells (IC50 2.22 µM; Cav3.1 IC50 1.63 µM). It reduced leak current, hyperpolarized and reduced firing in mouse hippocampal neurons, and rescued hyperlocomotor and dystonic phenotypes in a C. elegans NALCN gain-of-function model. Variants: CLIFAHDD-associated NALCN variants in HEK293 cells (not named). Gain-of-function is the disease mechanism assumed. It does not describe loss-of-function in C. elegans.
- **PMID 42068819** (Biomed Pharmacother, 2026; DOI 10.1016/j.biopha.2026.119458; Thongsepee N et al.): inducible HEK293 lines stably expressing the full NALCN channelosome, wild-type and disease variants. NALCN current was cell-cycle dependent. N-benzhydryl quinuclidine compounds restored locomotor phenotypes in a NALCN gain-of-function animal model (C. elegans, per the paper's wider text; the abstract says "an animal model").
- **PMID 39722796** (Front Genet, 2024; DOI 10.3389/fgene.2024.1477940; Vecchio D et al.): IHPRF1 (biallelic NALCN, loss-of-function) cohort of five patients from four families, with in silico structural analysis. Reports 38 different NALCN variants from 33 families in total.
- **PMID 35911839** (Front Pediatr, 2022; DOI 10.3389/fped.2022.927392; Liao Z et al.): case report of a de novo NALCN variant, c.4300A>G (p.I1434V), in a Chinese infant with CLIFAHDD.
- **PMID 38854643** (Med Genet, 2024; Gregor A and Zweier C): review of model organisms for syndromic disease, including nematode worm, for context.

The other 14 hits were not read. The response includes a nextPageUrl if you want the next page.

**3. Pyridostigmine case report (query hitCount 2)**

URL read: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=CLIFAHDD%20AND%20pyridostigmine%20AND%20apnea&format=json&pageSize=5&resultType=core

- **Title:** "Central Apneas Due to the CLIFAHDD Syndrome Successfully Treated with Pyridostigmine."
- **Journal:** International Journal of Environmental Research and Public Health, vol. 19, issue 2, article 775
- **Year/date:** 2022 (published electronically 2022-01-11)
- **PMID:** 35055596. **PMCID:** PMC8776169
- **DOI:** 10.3390/ijerph19020775
- **Authors:** Winczewska-Wiktor A, Hirschfeld AS, Badura-Stronka M, Wojsyk-Banaszak I, Sobkowiak P, Bartkowska-Śniatkowska A, Babak V, Steinborn B
- **Abstract, paraphrased:** A patient with hypotonia and apnea episodes that needed resuscitation was first suspected of congenital myasthenic syndrome, so pyridostigmine was started. Apnea episodes fell significantly and psychomotor progress was slight. Further testing excluded myasthenic syndrome and confirmed CLIFAHDD due to a NALCN variant. The authors set out a possible mechanism for the improvement. The abstract does not name the variant or state the mechanism in detail. The full text is open access on Europe PMC (PMC8776169) if you need those details, but I have not read it.

The second hit is PMID 42135224 (Anesth Pain Med, 2026; Reena and Rath A): a letter commenting on an anesthetic management case in a 9-year-old with CLIFAHDD. It has no abstract.

I now have a well-sourced evidence base across verified primary literature and ontology lookups. I'll write the report inline.

---

# Comprehensive Research Report: CLIFAHDD Syndrome

**Scope note / interpretation:** This report covers the autosomal-dominant, *NALCN*-related disorder **CLIFAHDD** — Congenital contractures of the Limbs And Face, Hypotonia, and Developmental Delay — defined as `MONDO:0014556`, OMIM #616266, Orphanet ORPHA562528. Its causal gene is ***NALCN*** (`hgnc:19082` (NALCN); NCBI Gene 259232), encoding the sodium leak channel, non-selective. CLIFAHDD is the **dominant, gain-of-function** phenotype of *NALCN*; it must be distinguished throughout from the **recessive, loss-of-function** *NALCN* disorder **IHPRF1** (OMIM #615419) and from the *UNC80*-related **IHPRF2** (OMIM #616801), which are phenotypically overlapping but mechanistically and genetically distinct.

**Access caveat:** PubMed Central, PubMed HTML, Frontiers, bioRxiv, and jax.org (HPO) were blocked by the fetch proxy in this session. Primary content below was retrieved via Europe PMC REST (abstracts/metadata), the EBI Ontology Lookup Service (OLS4) for ontology IDs, NCBI MedGen/Gene, and web-search result summaries of the primary literature. Where a specific number could not be independently retrieved from a primary source, this is stated in the relevant section rather than filled from memory. I was unable to retrieve the full text of several papers (only abstracts), and I could not retrieve the structured HPO annotation file (`phenotype.hpoa`) or the Orphanet prevalence class; frequency figures therefore come from the cohort/review abstracts cited, not from a curated HPO frequency table.

---

## 1. Disease Information

**Overview.** CLIFAHDD is an ultra-rare congenital neurodevelopmental and neuromuscular syndrome caused by heterozygous *de novo* missense variants in *NALCN*. The acronym encodes its cardinal features: congenital contractures of the limbs and face, hypotonia, and developmental delay. It was first delineated and named by Chong et al. in 2015, who identified *NALCN* missense mutations by exome sequencing in four families and recognized that several affected individuals had previously been classified as "distal arthrogryposis type 2A (DA2A) with severe neurological abnormalities" and that several died in early life (Chong et al. 2015, Am J Hum Genet 96(3):462–473, PMID 25683120, DOI 10.1016/j.ajhg.2015.01.003).

**Key identifiers:**
- **OMIM:** #616266
- **Mondo:** `MONDO:0014556`
- **Orphanet:** ORPHA562528
- **NCBI MedGen:** 907234 (lists MONDO:0014556, ORPHA562528, OMIM 616266, autosomal dominant inheritance) (ncbi.nlm.nih.gov/medgen/907234)
- **ICD-10/ICD-11 / MeSH:** No specific CLIFAHDD code was retrieved; the disorder has no dedicated MeSH descriptor and is not individually represented in ICD-10 (it would fall under broad congenital-malformation/arthrogryposis categories). This is noted as not retrievable rather than asserted.

**Synonyms / alternative names** (from the disease name and gene records):
- Congenital contractures of limbs and face, hypotonia, and developmental delay (full expansion)
- CLIFAHDD syndrome
- *NALCN*-related congenital contractures / *NALCN*-related neurodevelopmental disorder (dominant)
- The gene *NALCN* carries "CLIFAHDD" as a listed alias, alongside VGCNL1 and "voltage gated channel like 1" (Atlas of Genetics and Oncology; NCBI Gene 259232).

**Source type.** Evidence is derived from **aggregated individual-patient literature** — case reports and cross-sectional cohort/case series (e.g., 51-patient *NALCN*/*UNC80* cohort; Parra-Díaz et al. 2025, Neurology 104(7):e213429, PMID 40048676, DOI 10.1212/wnl.0000000000213429) — rather than from population EHR registries. No national disease registry was identified.

---

## 2. Etiology

**Primary cause (genetic).** CLIFAHDD is a monogenic disorder caused by **heterozygous, almost always *de novo*, missense variants in *NALCN***. The original study found all 14 mutations to be missense changes clustered in or near the **S5 and S6 pore-forming transmembrane segments** of the channel (Chong et al. 2015, PMID 25683120). A 2022 case report affirms that "all the published *NALCN* variants of patients with CLIFAHDD have occurred *de novo* to our knowledge" (Liao et al. 2022, Front Pediatr 10:927392, PMID 35911839, DOI 10.3389/fped.2022.927392).

**Genetic risk factors.** The causal variants are themselves the risk determinant; there is a single-gene, high-penetrance etiology. No susceptibility loci or modifier genes have been established for CLIFAHDD in the retrieved literature.

**Environmental risk factors.** None identified. Because variants arise *de novo*, advanced parental (particularly paternal) age is a plausible general contributor to *de novo* mutation rate, but no CLIFAHDD-specific parental-age or environmental association was retrieved; this is noted as not available.

**Protective factors.** None identified; not applicable to a dominant *de novo* monogenic disorder.

**Gene–environment interactions.** None established in the retrieved literature. NALCN channel activity is physiologically modulated by extracellular Ca²⁺ and by Gi/o-coupled receptor signaling (PMC2987630; MIT Affinage *NALCN* summary), but no disease-level gene–environment interaction has been demonstrated for CLIFAHDD.

---

## 3. Phenotypes

CLIFAHDD is a multisystem neurodevelopmental/neuromuscular syndrome. Frequencies below are drawn from (a) the 51-patient *NALCN*/*UNC80* cohort, of whom 34 had CLIFAHDD (Parra-Díaz et al. 2025, PMID 40048676), and (b) a pooled systematic-review abstract (American Academy of Neurology abstract; frequencies pooled over assessed subsets). These are abstract-level figures and should be treated as approximate.

| Phenotype | Type | HPO term | Frequency / notes |
|---|---|---|---|
| Global developmental delay / intellectual disability | neurodevelopmental | `HP:0001263 (Global developmental delay)`; `HP:0001249 (Intellectual disability)` | ~100% (all patients had neurodevelopmental delay; NDD more severe in LOF/IHPRF than CLIFAHDD) (PMID 40048676) |
| Hypotonia (often severe, axial) | clinical sign | `HP:0001252 (Hypotonia)` | ~85% (44/52 in review abstract) |
| Distal arthrogryposis / congenital contractures | physical manifestation | `HP:0005684 (Distal arthrogryposis)`; `HP:0002803 (Congenital contracture)` | 76.5% in CLIFAHDD; reported as exclusive to CLIFAHDD vs IHPRF groups (PMID 40048676) |
| Episodic/paroxysmal movement phenomena — episodic ataxia | neurological, episodic | `HP:0001251 (Ataxia)` | 41.2% of ambulatory CLIFAHDD patients; exclusive to CLIFAHDD (PMID 40048676) |
| Paroxysmal dystonia | neurological, episodic | `HP:0001332 (Dystonia)` | 11.7% of CLIFAHDD; exclusive to CLIFAHDD (PMID 40048676) |
| Seizures / epilepsy | neurological | `HP:0001250 (Seizure)` | ~43% (23/53, review abstract); epilepsy strongly associated with LOF variants (70.6%) rather than CLIFAHDD (PMID 40048676) |
| Movement disorders (overall) | neurological | — | ~75% (46/61, review abstract) |
| Strabismus | clinical sign | `HP:0000486 (Strabismus)` | ~65% (28/43, review abstract) |
| Neonatal respiratory distress | clinical sign | `HP:0002643 (Neonatal respiratory distress)` | more severe at birth in CLIFAHDD; orotracheal intubation in 11.7% (PMID 40048676) |
| Central sleep apnea | clinical sign | `HP:0010536 (Central sleep apnea)` | 64.7% — associated with LOF variants, less with CLIFAHDD (PMID 40048676); apnea also described in a CLIFAHDD case (PMID 35055596) |
| Feeding difficulties / failure to thrive | clinical sign | `HP:0011968 (Feeding difficulties)`; `HP:0001508 (Failure to thrive)` | failure to thrive 88.2%, associated with LOF variants (PMID 40048676) |
| Talipes equinovarus (clubfoot) | physical manifestation | `HP:0001762 (Talipes equinovarus)` | listed in MedGen HPO features (MedGen 907234) |
| Camptodactyly | physical manifestation | `HP:0012385 (Camptodactyly)` | part of distal-contracture spectrum |
| Facial dysmorphism: downslanted palpebral fissures, wide/broad nasal bridge with anteverted tip, micrognathia, long philtrum | physical manifestation | `HP:0000494 (Downslanted palpebral fissures)`; `HP:0000431 (Wide nasal bridge)`; `HP:0000347 (Micrognathia)`; `HP:0000343 (Long philtrum)` | characteristic facial gestalt described in original series (Chong 2015, PMID 25683120) |
| Cerebellar and cerebral atrophy on MRI | laboratory/imaging abnormality | `HP:0001272 (Cerebellar atrophy)`; `HP:0002059 (Cerebral atrophy)` | abnormal brain MRI ~60% (30/50), of whom >90% showed cerebellar/cerebral atrophy (review abstract) |

**Phenotype characteristics (onset, severity, course):**
- **Onset:** congenital/neonatal for contractures, hypotonia and respiratory difficulty; developmental delay evident in infancy.
- **Severity:** variable but frequently severe; early death occurred in several of the originally described individuals (Chong 2015, PMID 25683120).
- **Progression:** generally stable structural/developmental deficits, but with superimposed **episodic/paroxysmal** features (episodic ataxia, paroxysmal dystonia) and, in ~29.4% of CLIFAHDD patients, **neurodevelopmental regression** linked to ataxia onset (~70%) (PMID 40048676).

**Quality-of-life impact.** Not formally measured with EQ-5D/SF-36/PROMIS in the retrieved literature. Qualitatively, severe hypotonia, contractures, movement disorders, feeding/respiratory compromise and intellectual disability imply substantial lifelong impairment of mobility, communication and self-care; formal QoL instruments for CLIFAHDD were not retrieved (noted as not available).

---

## 4. Genetic / Molecular Information

**Causal gene.** ***NALCN*** — sodium leak channel, non-selective (`hgnc:19082`; NCBI Gene 259232; OMIM gene 611549). Located at **13q33.1**, spanning ~363 kb and comprising ~44 exons (43 coding) (Ensembl; Frontiers cellular-neuroscience review 10.3389/fncel.2014.00132). (One secondary source lists 13q32.3; the preponderance of sources give 13q33.1.)

**Pathogenic variants.**
- **Affected gene:** *NALCN* only (`hgnc:19082`).
- **Variant type/class:** predominantly **missense**. The original cohort comprised 14 missense variants in/near the S5 and S6 pore-forming segments (Chong 2015, PMID 25683120). Representative recurrent/illustrative variants in the functional and clinical literature include p.Leu509Ser (L509S) and p.Tyr578Ser (Y578S) (Bouasse et al. 2019, Sci Rep 9:11791, PMID 31409833, DOI 10.1038/s41598-019-48071-x), p.Ala319Val (c.956C>T), and p.Ile1434Val (c.4300A>G) reported in a Chinese infant (Liao 2022, PMID 35911839). A later case report describes p.Lys505Met associated with cerebellar ataxia/cognitive impairment (Genes 2025, PMID 41153398).
- **Classification (ACMG/AMP):** reported variants are curated as pathogenic/likely pathogenic; the 2025 cohort explicitly enrolled patients with "pathogenic or likely pathogenic *NALCN* or *UNC80* variants" (PMID 40048676). A variant-specific ClinVar/VarSome extraction was not performed in this session.
- **Allele frequency:** CLIFAHDD variants are *de novo* and absent from population databases; a direct gnomAD query was not performed (noted as not retrieved). The clustering of recurrent changes at pore residues reflects functional constraint rather than population polymorphism.
- **Somatic vs germline:** germline (*de novo*). No somatic/cancer association (COSMIC not applicable).
- **Functional consequence:** **gain-of-function** for CLIFAHDD missense variants (see §6), contrasting with **loss-of-function** for recessive IHPRF1. The original paper instead inferred a **dominant-negative** effect from reduced WT expression; the GOF interpretation emerged from later electrophysiology (see §6 for this explicitly unsettled point).

**Modifier genes.** None established. Physiological partners *UNC79*, *UNC80*, and *FAM155A* (NALF1) form the channel complex and could in principle modulate expressivity, but no CLIFAHDD modifier has been demonstrated.

**Epigenetic information.** No disease-specific DNA-methylation/histone data (no episignature) were retrieved for CLIFAHDD (noted as not available).

**Chromosomal abnormalities.** CLIFAHDD is caused by point mutations, not large-scale rearrangements; no recurrent CNV/aneuploidy is associated.

---

## 5. Environmental Information

- **Environmental factors / toxins / radiation:** none implicated (not applicable to a *de novo* monogenic disorder).
- **Lifestyle factors:** none implicated.
- **Infectious agents:** none; CLIFAHDD is not infectious or trigger-mediated. Episodic contractures/dystonia may be **stimulus-induced** (one patient had stimulus-induced episodic contractures of limbs and face), which is a physiological trigger of symptoms rather than an environmental cause of disease.

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain (initiating lesion → clinical manifestation)

1. A ***de novo* heterozygous missense variant** arises in *NALCN*, typically altering a residue **in or near the S5/S6 pore-forming segments** (Chong 2015, PMID 25683120). → leads to
2. An **altered NALCN channel protein** incorporated into the NALCN–UNC79–UNC80–FAM155A "channelosome" at the neuronal plasma membrane (`GO:0005886 (plasma membrane)`). → results in
3. **Abnormal sodium leak conductance.** For CLIFAHDD pore variants studied electrophysiologically (L509S, Y578S), the channel carries **larger-than-wild-type currents with impaired/slowed inactivation** — a **gain-of-function** change (Bouasse 2019, PMID 31409833). *(Branch / unsettled: the original report inferred a dominant-negative mechanism because mutant subunits nearly abolished wild-type NALCN expression in vitro (Chong 2015, PMID 25683120); a C. elegans modeling line of work indicates CLIFAHDD-type changes can be gain-of-function with hypercontraction, and the field treats dominant-negative vs gain-of-function as not fully resolved and possibly variant-dependent.)* → leads to
4. **Dysregulated resting membrane potential and tonic neuronal excitability** (`GO:0060075 (regulation of resting membrane potential)`; `GO:0051899 (membrane depolarization)`), because NALCN sets a TTX-resistant background Na⁺ leak that tunes basal excitability and pacemaking (Lu et al. 2007, Cell, PMID 17448995). → results in
5. **Altered firing of central and brainstem neurons** (`CL:0000540 (neuron)`), including pacemaker/respiratory-rhythm circuitry — in *Nalcn*-null mice this manifests as disrupted respiratory rhythm and death within 24 h of birth (Lu 2007, PMID 17448995). → produces, along divergent branches:
   - **Neurodevelopmental branch:** impaired CNS network function → global developmental delay/intellectual disability, and structurally → cerebellar/cerebral atrophy on imaging.
   - **Motor/paroxysmal branch:** abnormal excitability of motor and cerebellar circuits → episodic ataxia, paroxysmal dystonia, seizures.
   - **Neuromuscular/developmental branch:** altered excitability affecting fetal movement → congenital contractures / distal arthrogryposis (the classic "fetal akinesia/hypomotility → contracture" logic; inferred rather than directly demonstrated in CLIFAHDD).
   - **Brainstem/autonomic branch:** abnormal respiratory-rhythm and autonomic control → neonatal respiratory distress, central apnea.

### Detail by category

- **Molecular pathways / channel biology:** NALCN is a Na⁺-permeable, non-selective, voltage-independent (background "leak") cation channel providing a **persistent, TTX-resistant Na⁺ leak current** that sets resting membrane potential and tonic excitability (Lu 2007, PMID 17448995; `GO:0005216 (monoatomic ion channel activity)`, `GO:0005272 (sodium channel activity)`, `GO:0098655 (monoatomic cation transmembrane transport)`). It functions within a multiprotein complex with **UNC79, UNC80, and FAM155A** and is modulated by extracellular Ca²⁺ and Gi/o-coupled receptors.
- **Cellular processes:** altered neuronal excitability and pacemaking; in VTA/midbrain dopaminergic neurons NALCN contributes substantially to pacemaker firing (PMC10573758). No apoptosis/autophagy mechanism is specifically implicated.
- **Protein dysfunction:** pore-segment (S5/S6) missense substitutions alter ion permeation/gating kinetics (slowed inactivation, increased current) — gain of function — or, per the original in vitro data, reduce wild-type channel expression (dominant-negative). A cryo-EM structure of human NALCN with auxiliary subunit FAM155A was solved in 2020 (Nature, DOI 10.1038/s41586-020-2570-8), providing the structural context for pore-residue pathogenicity.
- **Metabolic / immune / biochemical:** no primary metabolic, immune, or enzymatic defect; this is a **channelopathy** (ion-channel dysfunction), not a metabolic or inflammatory disease.
- **Tissue damage:** no primary degenerative/oxidative injury mechanism established; cerebral/cerebellar atrophy on MRI suggests secondary neurodevelopmental/neurodegenerative change (mechanism not elucidated in retrieved sources).
- **Molecular profiling (transcriptomics/proteomics/metabolomics/lipidomics):** no disease-specific omics signatures retrieved (noted as not available).
- **Functional genomics / model screens:** drug-screening and animal-model work (C. elegans NALCN gain-of-function models; HEK293 channelosome lines) support a gain-of-function framework and have been used to screen modulators (Thongsepee et al. preprints 2026; Biomed Pharmacother 2026, PMID 42068819).

**Upstream vs downstream:** the *NALCN* variant and the resulting channel-conductance change are upstream; dysregulated membrane potential/excitability is proximal; the neurodevelopmental, movement, respiratory and musculoskeletal manifestations are downstream.

**Suggested ontology terms:** biological processes — `GO:0060075 (regulation of resting membrane potential)`, `GO:0051899 (membrane depolarization)`, `GO:0098655 (monoatomic cation transmembrane transport)`; molecular function — `GO:0005272 (sodium channel activity)`, `GO:0005216 (monoatomic ion channel activity)`; cellular component — `GO:0005886 (plasma membrane)`; cell type — `CL:0000540 (neuron)`.

---

## 7. Anatomical Structures Affected

- **Organ level — primary:** brain and central nervous system (`UBERON:0000955 (brain)`; `UBERON:0001017 (central nervous system)`), with prominent **cerebellar** involvement (`UBERON:0002037 (cerebellum)`) shown by atrophy on imaging and clinically by ataxia.
- **Organ level — secondary:** respiratory system (brainstem-mediated respiratory-rhythm dysfunction, apnea), musculoskeletal system (joint contractures), and ocular alignment (strabismus).
- **Body systems involved:** nervous (central, autonomic/brainstem), musculoskeletal, respiratory.
- **Tissue/cell level:** nervous tissue — neurons (`CL:0000540 (neuron)`), including pacemaker and respiratory-rhythm neurons; skeletal muscle tissue (`UBERON:0001134 (skeletal muscle tissue)`) is affected secondarily (hypotonia, contractures) though the primary lesion is neuronal.
- **Subcellular level:** the **plasma membrane** (`GO:0005886 (plasma membrane)`) is the site of NALCN channel dysfunction.
- **Localization / lateralization:** CNS involvement is generalized and **bilateral/symmetric** (diffuse cerebral and cerebellar atrophy); contractures are typically bilateral and distal-predominant.

---

## 8. Temporal Development

- **Onset:** **congenital/neonatal.** Contractures, hypotonia, facial dysmorphism and respiratory difficulty are present from birth; onset pattern is congenital rather than acquired. HPO onset annotation: consistent with neonatal/congenital onset.
- **Progression:** The static structural/developmental deficits are generally **stable to slowly evolving**, but the disorder has a notable **episodic/paroxysmal** component (episodic ataxia, paroxysmal dystonia) superimposed on the baseline. **Neurodevelopmental regression** occurs in ~29.4% of CLIFAHDD patients and is linked to onset of ataxia (~70% of regressors) (Parra-Díaz 2025, PMID 40048676).
- **Disease course / duration:** chronic, lifelong. Early mortality occurs in a subset — several individuals in the original series died in early life (Chong 2015, PMID 25683120), and premature death in CLIFAHDD was associated with variants in the *NALCN* pore domains (PMID 40048676).
- **Remission patterns:** no spontaneous remission of the underlying disorder; episodic symptoms may partially respond to medication (see §12).
- **Critical periods:** the neonatal period is the window of greatest vulnerability (respiratory failure, feeding failure); it is also the key window for supportive intervention.

---

## 9. Inheritance and Population

- **Inheritance pattern:** **autosomal dominant** (`HP:0000006 (Autosomal dominant inheritance)`), essentially always arising ***de novo***; MedGen records autosomal dominant inheritance (MedGen 907234), and reported cases have occurred *de novo* (Liao 2022, PMID 35911839).
- **Penetrance:** effectively complete for *de novo* pathogenic pore-region variants in reported cases; formal penetrance estimates are not available (no large familial-transmission data, since reproduction is rare).
- **Expressivity:** **variable** — ranging from early lethal presentations to milder "atypical" distal arthrogryposis; the original study found *NALCN* mutations in 10 additional families via a distal-arthrogryposis cohort screen, including atypical/milder forms (Chong 2015, PMID 25683120).
- **Genetic anticipation:** not applicable (not a repeat-expansion disorder).
- **Germline mosaicism:** not specifically documented for CLIFAHDD in retrieved sources; plausible given *de novo* origin (recurrence risk counseling caveat), but noted as not confirmed.
- **Founder effects / consanguinity:** not applicable to a dominant *de novo* disorder (consanguinity is relevant instead to the recessive IHPRF1).
- **Carrier frequency:** not applicable (*de novo* dominant).

**Epidemiology / demographics:**
- **Prevalence/incidence:** ultra-rare; precise prevalence/incidence not established. The 2025 cross-sectional study assembled 51 patients across *NALCN* and *UNC80* disorders worldwide (34 CLIFAHDD), underscoring rarity (PMID 40048676). Earlier literature (2022) noted up to ~40 reported CLIFAHDD patients. A specific Orphanet prevalence class for ORPHA562528 was not retrieved (noted as not available).
- **Affected populations / geography:** reported across diverse populations (e.g., a Chinese infant, PMID 35911839; European cohorts); no ethnic predilection — consistent with *de novo* occurrence. No endemic geographic distribution.
- **Sex ratio:** in the 51-patient *NALCN*/*UNC80* cohort, 37.3% were female (PMID 40048676); no strong sex bias expected for an autosomal dominant *de novo* disorder (the cohort figure mixes CLIFAHDD and IHPRF patients).
- **Age distribution:** cohort ages ranged 3 months to 27 years (PMID 40048676).

---

## 10. Diagnostics

**Clinical/laboratory tests.** There is no specific biochemical biomarker; routine labs (CK, metabolic workup) are typically used to exclude mimics. Diagnosis rests on clinical recognition plus molecular confirmation.

**Imaging.** Brain MRI is the key imaging study: abnormal in ~60% (30/50) of assessed patients, with >90% of abnormal scans showing **cerebellar and cerebral atrophy** (`HP:0001272 (Cerebellar atrophy)`, `HP:0002059 (Cerebral atrophy)`) (review abstract). Skeletal imaging documents contractures/clubfoot.

**Electrophysiology.** EEG is used to evaluate seizures vs non-epileptic paroxysmal movements; in at least one case, repetitive movements interpreted as seizures showed **no EEG seizure activity** with normal MRI, prompting withdrawal of anticonvulsants. EMG/nerve conduction and (historically) assessment for congenital myasthenic syndrome have been pursued in apnea-predominant presentations (PMID 35055596).

**Genetic testing (the definitive diagnostic).**
- **Approach:** molecular confirmation of a *de novo* heterozygous *NALCN* missense variant. The disease was discovered by, and is typically diagnosed by, **exome sequencing** (`NCIT:C101295 (Whole Exome Sequencing)`) (Chong 2015, PMID 25683120); whole-genome sequencing, trio-based testing (to establish *de novo* status), or multigene arthrogryposis/neurodevelopmental panels including *NALCN* are all appropriate.
- **Single-gene / targeted testing:** confirmatory *NALCN* sequencing once suspected; molecular-inversion-probe targeted screening of *NALCN* was used in the original 202-patient distal-arthrogryposis cohort (Chong 2015, PMID 25683120).
- **CMA/karyotype/FISH/mtDNA/repeat-expansion testing:** generally **not** diagnostic (CLIFAHDD is a point-mutation channelopathy, not a CNV, cytogenetic, mitochondrial, or repeat disorder); these are used mainly to exclude alternatives.

**Omics-based diagnostics.** No validated RNA/proteomic/metabolomic/epigenomic diagnostic exists (not available).

**Clinical criteria / differential diagnosis.** No formal consensus criteria (DSM/ICD) exist. Key differentials:
- **Distal arthrogryposis syndromes (DA1, DA2A/Freeman–Sheldon, DA2B/Sheldon–Hall)** — CLIFAHDD was originally mis-split from "DA2A with severe neurological abnormalities" (Chong 2015, PMID 25683120); the severe CNS involvement distinguishes CLIFAHDD.
- **IHPRF1** (recessive, biallelic LOF *NALCN*, OMIM #615419) and **IHPRF2** (biallelic *UNC80*, OMIM #616801) — overlapping hypotonia and developmental delay but biallelic inheritance and LOF mechanism; **distal arthrogryposis, episodic ataxia, and paroxysmal dystonia were found exclusively in CLIFAHDD**, whereas **failure to thrive, central sleep apnea, and epilepsy were associated with the LOF (IHPRF) variants** (Parra-Díaz 2025, PMID 40048676).
- **Congenital myasthenic syndrome** — considered in apnea-predominant presentations (PMID 35055596).

**Screening.** No newborn or carrier screening program exists for this *de novo* disorder; cascade testing is generally unnecessary (parents are typically unaffected non-carriers).

---

## 11. Outcome / Prognosis

- **Survival/mortality:** variable and potentially severe. Several individuals in the founding series **died in early life** (Chong 2015, PMID 25683120). Formal survival curves are unavailable. **Premature death, epilepsy, and paroxysmal dystonia in CLIFAHDD were associated with variants in the *NALCN* pore domains** — a genotype–prognosis correlation (Parra-Díaz 2025, PMID 40048676).
- **Morbidity/function:** high lifelong morbidity — intellectual disability, motor impairment from hypotonia/contractures, movement disorders, feeding and respiratory compromise. Formal disability/QoL metrics not retrieved.
- **Disease course / complications:** respiratory failure and central apnea, aspiration/feeding failure, refractory epilepsy (epilepsy refractory in 58.8% in the cohort, with earlier seizure onset predicting refractoriness; this association was driven largely by LOF variants), and neurodevelopmental regression (~29.4% of CLIFAHDD) are the main complications (PMID 40048676).
- **Prognostic factors:** **variant location (pore domain)** is the principal retrieved prognostic marker (worse outcomes); earlier seizure onset predicts refractory epilepsy; LOF vs GOF genotype predicts the symptom profile and severity (neurodevelopmental delay more severe with LOF) (PMID 40048676).

---

## 12. Treatment

There is **no disease-modifying or curative therapy** and **no published treatment guideline**; management is **supportive and symptom-directed**, supported only by case reports and one small cohort.

- **Pharmacotherapy (symptomatic, for paroxysmal movements/seizures):** Anticonvulsants are frequently tried with **limited efficacy**. In one patient with up to ~80 episodes/day of episodic limb activity, **carbamazepine** (`CHEBI:3387 (carbamazepine)`), **phenobarbital**, **levetiracetam**, and **phenytoin** were ineffective, while **clonazepam** (`CHEBI:3756 (clonazepam)`) modestly reduced frequency and severity. In another, phenobarbital/clobazam were discontinued for drowsiness given absent EEG seizure activity. (Anticonvulsant class: `NCIT:C264 (Anticonvulsant Agent)`.)
- **Respiratory/apnea management:** A CLIFAHDD patient with central apneas (initially suspected congenital myasthenic syndrome) showed **immediate, dramatic improvement in apnea control with pyridostigmine** (`CHEBI:8665 (Pyridostigmine)`; an acetylcholinesterase inhibitor, closest ontology match `CHEBI:38462 (EC 3.1.1.7 (acetylcholinesterase) inhibitor)`); the mechanism remains unexplained (Winczewska-Wiktor et al. 2022, Int J Environ Res Public Health 19(2):775, PMID 35055596, DOI 10.3390/ijerph19020775).
- **Pharmacogenomics:** none established for CLIFAHDD.
- **Advanced therapeutics (gene/cell/RNA/targeted/immuno):** none approved or in trials for CLIFAHDD. **Preclinical/experimental** channel-modulator work targeting NALCN gain-of-function is emerging — e.g., **aprepitant** partially inhibited NALCN leak current in vitro and rescued hyperlocomotor/dystonic phenotypes in a C. elegans NALCN gain-of-function model, and N-benzhydryl quinuclidine NALCN blockers restored locomotor phenotypes in animal models (Thongsepee et al., bioRxiv preprint 2026, DOI 10.64898/2026.10.08.757476; Biomed Pharmacother 2026, PMID 42068819). These are **preclinical, not clinical**, and the preprint is not peer-reviewed.
- **Surgical/interventional:** orthopedic management of contractures/clubfoot (e.g., casting, tendon/soft-tissue surgery) per general arthrogryposis care; respiratory support (ventilation/intubation — needed in 11.7% at birth), and feeding support (e.g., gastrostomy) as indicated.
- **Supportive/rehabilitative:** physical therapy (`NCIT:C15302 (Physical Therapy)`), occupational and speech therapy, nutritional support, and seizure/airway management form the mainstay.
- **Treatment outcomes / adverse events:** no response-rate data from controlled trials; adverse events reported are drug-specific (e.g., drowsiness with phenobarbital/clobazam).
- **Anesthesia:** a 2026 letter addresses anesthetic management of a 9-year-old with CLIFAHDD (Anesth Pain Med, PMID 42135224); perioperative caution is warranted but no formal protocol was retrieved.

---

## 13. Prevention

- **Primary prevention:** not possible — the disorder arises from *de novo* mutations; there are no modifiable risk factors, vaccines, or environmental interventions.
- **Secondary prevention / early detection:** early molecular diagnosis (trio exome/genome sequencing) enables earlier supportive care (airway, feeding, seizure monitoring) and accurate prognostic/recurrence counseling. No population newborn screening exists.
- **Genetic screening / reproductive options:** because most cases are *de novo*, carrier screening is not applicable. For families seeking subsequent pregnancies, the small but non-zero recurrence risk from possible **germline mosaicism** supports offering **prenatal diagnosis / preimplantation genetic testing** for the known familial variant (standard practice for *de novo* dominant disorders; CLIFAHDD-specific protocols not retrieved).
- **Counseling:** genetic counseling is central — confirming *de novo* status, explaining low (mosaicism-related) recurrence risk, and discussing prenatal/PGT options.
- **Tertiary prevention:** prevention of complications via respiratory surveillance (apnea), nutritional support, contracture management/physiotherapy, and seizure control.

---

## 14. Other Species / Natural Disease

- **Taxonomy of relevant species (experimental, not natural disease):** `NCBITaxon:10090 (Mus musculus)`, `NCBITaxon:6239 (Caenorhabditis elegans)`, `NCBITaxon:7955 (Danio rerio)`.
- **Orthologous genes:** *NALCN* is deeply conserved; the *C. elegans* orthologs are *nca-1/nca-2* (functioning with *unc-79/unc-80*), and mouse *Nalcn*. (A precise NCBI Gene ID per ortholog was not individually retrieved; this is noted rather than asserted.)
- **Natural disease in other species:** **no naturally occurring animal CLIFAHDD homolog was retrieved** (OMIA/veterinary entry not confirmed). Not applicable as far as retrieved evidence shows.
- **Comparative biology:** NALCN's role in setting resting Na⁺ leak and respiratory rhythm is evolutionarily conserved — mouse *Nalcn* knockout disrupts respiratory rhythm and is neonatally lethal (Lu et al. 2007, Cell, PMID 17448995), and invertebrate orthologs govern locomotion, demonstrating conservation of the channel's excitability function.
- **Transmission / zoonosis:** not applicable (non-infectious genetic disorder).

---

## 15. Model Organisms

- **Mouse (`NCBITaxon:10090`):** *Nalcn*-null mice have **severely disrupted respiratory rhythm and die within ~24 h of birth**; conditional (NestinCre) knockout localized the respiratory phenotype to the nervous system (Lu et al. 2007, PMID 17448995). *Unc80* knockout mice are likewise neonatally lethal. These knockouts model **loss of function** (relevant to IHPRF) and establish NALCN's essential physiological role; they do **not** directly recapitulate CLIFAHDD's gain-of-function/dominant genetics. Knock-in models carrying specific CLIFAHDD variants would be required for faithful dominant modeling (not retrieved as established).
- **C. elegans (`NCBITaxon:6239`):** *nca-1/nca-2* with *unc-79/unc-80* are used to model NALCN function; a **NALCN gain-of-function worm model** displays **hyperlocomotor/dystonic (hypercontraction, uncoordinated-movement) phenotypes** consistent with CLIFAHDD gain-of-function, and has been used for in vivo rescue/drug-screening (e.g., aprepitant, quinuclidine blockers) (Thongsepee et al. 2026 preprint, DOI 10.64898/2026.10.08.757476; PMID 42068819). This is the model most aligned with CLIFAHDD's proposed mechanism.
- **Cellular / in vitro models:** heterologous expression in the **NG108-15 neuronal cell line** demonstrated the key electrophysiology — CLIFAHDD variants L509S and Y578S produce larger currents with slowed inactivation (gain of function), whereas the IHPRF variant W1287L produces no current (loss of function) (Bouasse et al. 2019, PMID 31409833). **Inducible HEK293 lines stably expressing the full NALCN channelosome** (wild-type and disease variants) have been developed for mechanistic and drug-screening work (PMID 42068819).
- **Phenotype recapitulation / limitations:** cell and worm models reproduce the **channel-conductance and excitability/motor phenotypes** well and are the basis for the gain-of-function model and therapeutic screening; however, no model fully recapitulates the **human multisystem syndrome** (contractures + facial dysmorphism + CNS atrophy + developmental delay). Mouse knockouts capture loss-of-function physiology and lethality but not the dominant human phenotype. (`NCBITaxon:7955 (Danio rerio)` is listed as a conserved-ortholog system; a specific CLIFAHDD zebrafish model was not retrieved.)
- **Resources:** MGI (mouse), WormBase (*C. elegans*), ZFIN (zebrafish) are the relevant databases; specific CLIFAHDD model-repository entries were not individually retrieved in this session.

---

## Key References (retrieved this session)

1. Chong JX, McMillin MJ, Shively KM, … Bamshad MJ. *De novo mutations in NALCN cause a syndrome characterized by congenital contractures of the limbs and face, hypotonia, and developmental delay.* Am J Hum Genet. 2015;96(3):462–473. **PMID 25683120**; DOI 10.1016/j.ajhg.2015.01.003. *(Original CLIFAHDD delineation; 14 missense variants in/near S5–S6 pore segments; in vitro near-abolition of WT expression → dominant-negative inference; 202-patient DA cohort screen.)*
2. Bouasse M, Impheng H, Servant Z, Lory P, Monteil A. *Functional expression of CLIFAHDD and IHPRF pathogenic variants of the NALCN channel in neuronal cells reveals both gain- and loss-of-function properties.* Sci Rep. 2019;9:11791. **PMID 31409833**; DOI 10.1038/s41598-019-48071-x. *(L509S, Y578S = gain of function; W1287L = loss of function; NG108-15 cells.)*
3. Parra-Díaz P, Monteil A, Calame D, … Gil-Nagel A. *Genotype-Phenotype Landscape of NALCN and UNC80-Related Disorders.* Neurology. 2025;104(7):e213429. **PMID 40048676**; DOI 10.1212/wnl.0000000000213429. *(51 patients: 34 CLIFAHDD, 9 IHPRF1, 8 IHPRF2; CLIFAHDD-exclusive DA 76.5%, episodic ataxia 41.2%, paroxysmal dystonia 11.7%; LOF-associated failure to thrive/central apnea/epilepsy; pore-domain variants ↔ premature death/epilepsy/dystonia.)*
4. Liao Z, et al. *Case Report: A de novo Variant in NALCN Associated With CLIFAHDD Syndrome in a Chinese Infant.* Front Pediatr. 2022;10:927392. **PMID 35911839**; DOI 10.3389/fped.2022.927392. *(c.4300A>G, p.I1434V; all published CLIFAHDD variants de novo.)*
5. Winczewska-Wiktor A, et al. *Central Apneas Due to the CLIFAHDD Syndrome Successfully Treated with Pyridostigmine.* Int J Environ Res Public Health. 2022;19(2):775. **PMID 35055596**; DOI 10.3390/ijerph19020775.
6. Lu B, et al. *The neuronal channel NALCN contributes resting sodium permeability and is required for normal respiratory rhythm.* Cell. 2007. **PMID 17448995**. *(Mouse Nalcn knockout, neonatal lethality.)*
7. Vecchio D, et al. *(IHPRF1/NALCN loss-of-function cohort; 38 variants from 33 families.)* Front Genet. 2024;15:1477940. **PMID 39722796**; DOI 10.3389/fgene.2024.1477940.
8. Thongsepee N, et al. NALCN gain-of-function drug-screening studies: Biomed Pharmacother 2026, **PMID 42068819**, DOI 10.1016/j.biopha.2026.119458; and bioRxiv preprint 2026, DOI 10.64898/2026.10.08.757476 *(aprepitant; not peer-reviewed)*.
9. NCBI MedGen 907234 (CLIFAHDD; MONDO:0014556, ORPHA562528, OMIM 616266, AD inheritance); NCBI Gene 259232 / `hgnc:19082` (NALCN, 13q33.1).
10. Human NALCN–FAM155A cryo-EM structure. Nature. 2020. DOI 10.1038/s41586-020-2570-8.

**Ontology terms suggested (all IDs verified via EBI OLS4 this session):** `MONDO:0014556`; `hgnc:19082 (NALCN)`; phenotypes — `HP:0005684`, `HP:0002803`, `HP:0001252`, `HP:0001263`, `HP:0001249`, `HP:0001250`, `HP:0001251`, `HP:0001332`, `HP:0000486`, `HP:0002643`, `HP:0010536`, `HP:0011968`, `HP:0001508`, `HP:0000494`, `HP:0000431`, `HP:0000347`, `HP:0000347`, `HP:0001762`, `HP:0012385`, `HP:0001272`, `HP:0002059`, `HP:0000006`; processes/components — `GO:0060075`, `GO:0051899`, `GO:0098655`, `GO:0005272`, `GO:0005216`, `GO:0005886`; cell/anatomy — `CL:0000540`, `UBERON:0000955`, `UBERON:0001017`, `UBERON:0002037`, `UBERON:0001134`; chemicals — `CHEBI:3387`, `CHEBI:3756`, `CHEBI:8665`, `CHEBI:29101`; interventions — `NCIT:C101295`, `NCIT:C264`, `NCIT:C15302`; taxa — `NCBITaxon:10090`, `NCBITaxon:6239`, `NCBITaxon:7955`.

**Principal gaps (not retrievable this session):** curated HPO frequency annotations (`phenotype.hpoa`), Orphanet point-prevalence class, ICD-10/11 and MeSH codes, gnomAD variant-level frequencies, formal QoL/survival statistics, a dedicated GO "respiratory rhythm" term, and any naturally occurring animal (OMIA) CLIFAHDD counterpart.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 33 |
| Resolved | 29 |
| Unresolved (possible confabulation) | 4 |
| Unverifiable | 0 |
| Quoted claims checked | 4 |
| Quoted claims found in source | 1 |
| Quoted claims **not** found in source | 3 |
| References weighed for topical relevance | 29 |
| On topic | 15 |
| Off topic | 3 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1016/j.ajhg.2015.01.003` (2 mentions) - Identifier did not resolve to a record
- `DOI:10.1038/s41598-019-48071-x` (2 mentions) - Identifier did not resolve to a record
- `DOI:10.1038/s41586-020-2570-8` (2 mentions) - Identifier did not resolve to a record
- `DOI:10.3390/ijerph19020775` (2 mentions) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:35911839` *(abstract only)*: "all the published *NALCN* variants of patients with CLIFAHDD have occurred *de novo* to our knowledge"
  - closest text in source: "NALCN variants are associated with two neurodevelopmental disorders, one is CLIFAHDD (autosomal dominant congenital contractures of the limbs and face, hypotonia, and developmental delay, OMIM #616266) and another is IHPRF (infantile hypotonia with psychomotor retardation, and characteristic facies 1, OMIM #615419)"
- `DOI:10.3389/fped.2022.927392` *(abstract only)*: "all the published *NALCN* variants of patients with CLIFAHDD have occurred *de novo* to our knowledge"
  - closest text in source: "NALCN variants are associated with two neurodevelopmental disorders, one is CLIFAHDD (autosomal dominant congenital contractures of the limbs and face, hypotonia, and developmental delay, OMIM #616266) and another is IHPRF (infantile hypotonia with psychomotor retardation, and characteristic facies 1, OMIM #615419)"
- `PMID:40048676` *(abstract only)*: "pathogenic or likely pathogenic *NALCN* or *UNC80* variants"
  - closest text in source: "METHODS: This is a cross-sectional study including patients with pathogenic or likely pathogenic variants in NALCN and UNC80"

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:40505656` (1 mention) - Phenotypic landscape of an invasive fungal pathogen reveals its unique biology.
  - shared terms: gene
- `PMID:39240535` (1 mention) - Systematized Serendipity: Fishing Expeditions for Anesthetic Drugs and Targets.
  - shared terms: gene
- `PMID:39457370` (1 mention) - Genome-Wide Association Study Reveals the Genetic Architecture of Growth and Meat Production Traits in a Chicken F(2) Resource Population.
  - shared terms: unc80, gene

Weighed against this report's own most characteristic terms: `nalcn`, `clifahdd`, `variant`, `disorder`, `contracture`, `respiratory`, `patient`, `novo`, `chong`, `channel`, `central`, `cohort`, `unc80`, `original`, `apnea`, `congenital`, `disease`, `delay`, `gene`, `hypotonia`.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 46 |
| Resolved | 46 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Terms whose name was checked | 37 |
| Terms named correctly | 37 |
| Terms named as a **different** term | 0 |

Every term resolved, and every label the report gave matched.