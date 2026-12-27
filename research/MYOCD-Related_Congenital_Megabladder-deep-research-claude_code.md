---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-26T21:19:40.613322'
end_time: '2026-12-26T21:29:59.661762'
duration_seconds: 619.05
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Congenital Megabladder
  mondo_id: MONDO:0032879
  category: Mendelian
  causal_genes: MYOCD
  omim_id: OMIM:618719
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
  web_search_requests: 10
  num_turns: 31
  total_cost_usd: 1.9001122999999995
  session_id: 1ab94d02-9743-47f9-aa6c-95f2b9ee591e
  stop_reason: end_turn
  permission_denials: 5
  denied_tools:
  - Bash
  - Write
  tool_calls: 182
  retrieval_calls: 177
  assistant_text_blocks: 5
citation_count: 48
reference_validation:
  total_references: 67
  verified: 57
  not_found: 10
  unverifiable: 0
  confabulation_rate: 0.149
  quotes_checked: 16
  quotes_valid: 16
  relevance_assessed: 57
  on_topic: 20
  off_topic: 1
  off_topic_references:
  - PMID:42956902
  unresolved_references:
  - DOI:10.1172/JCI33304
  - DOI:10.1002/pd.6425
  - DOI:10.1016/j.ejmg.2017.11.008
  - DOI:10.3389/fped.2025.1534192
  - DOI:10.1038/s41588-024-01669-y
  - DOI:10.1371/journal.pone.0139077
  - DOI:10.1152/ajprenal.00173.2018
  - DOI:10.1002/jcp.24333
  - DOI:10.1016/j.lfs.2026.124394
  - DOI:10.1016/j.lfs.2023.121470
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 72
  verified: 63
  not_found: 0
  obsolete: 0
  unverifiable: 7
  confabulation_rate: 0.0
  labels_checked: 53
  labels_matching: 53
  not_configured: 2
  not_configured_terms:
  - OMIM:618719
  - DOID:0112014
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Congenital Megabladder
- **MONDO ID:** MONDO:0032879 (if available)
- **Causal gene(s):** MYOCD
- **OMIM:** OMIM:618719
- **Synonyms:** not recorded
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Congenital Megabladder** covering all of the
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

Running a script isn't permitted here, so I'll try plain literal reads and the page-fetch agent, which is the sanctioned way to read pages.

## Summary

All four requests returned HTTP 200. Nothing failed, and no URL needed a retry. The efetch response was complete. The three searches were too long for one WebFetch call, so I read each in chunks. Every chunk is now covered, but some chunks came back as a model-extracted summary rather than verbatim text. Those hits are marked "summary only, unverified" below, and I have not presented their wording as exact quotes.

Hit counts reported by Europe PMC: search 1 = 28, search 2 = 14, search 3 = 37. My tallies reconcile to those totals. Only 3 hits from search 1 are confirmed as MYOCD papers by abstract text. Europe PMC matched the other hits on full text or other fields, and most abstracts do not mention MYOCD.

All quotes below come from non-preapproved sources and are kept under 125 characters.

## (A) efetch, 7 PMIDs (complete, verbatim)

1. **31513549**: Houweling AC et al. "Loss-of-function variants in myocardin cause congenital megabladder in humans and mice." J Clin Invest. 2019;129(12):5374-5380. DOI 10.1172/JCI128545.
   - "monoallelic loss-of-function variants in MYOCD caused congenital megabladder in males only"
   - "the finding of megabladder in 2 distinct mouse models with reduced Myocd activity"
2. **35005812**: Jordan P et al. "Targeted next-generation sequencing in a large series of fetuses with severe renal diseases." Hum Mutat. 2022;43(3):347-361. DOI 10.1002/humu.24324.
   - "Causative variants were identified in 22% of cases, greatly improving genetic counseling."
   - "one MYOCD heterozygous splicing variant identified in two male siblings with megabladder"
3. **27889224**: Taghavi K, Sharpe C, Stringer MD. "Fetal megacystis: A systematic review." J Pediatr Urol. 2017;13(1):7-15. DOI 10.1016/j.jpurol.2016.09.003. (No MYOCD mention in the abstract.)
   - "The most common underlying diagnosis is posterior urethral valves (57%)"
   - "Fetal megacystis has an estimated first-trimester prevalence of between 1:330 and 1:1670"
4. **30043466**: Fontanella F et al. "Fetal megacystis: a lot more than LUTO." Ultrasound Obstet Gynecol. 2019;53(6):779-787. DOI 10.1002/uog.19182. (No MYOCD mention.)
   - "the main cause of fetal megacystis is LUTO"
   - "Megacystis-microcolon-intestinal hypoperistalsis syndrome was diagnosed in five (1%) cases"
5. **11439182**: Wang D et al. "Activation of cardiac gene expression by myocardin, a transcriptional cofactor for serum response factor." Cell. 2001;105(7):851-62. DOI 10.1016/s0092-8674(01)00404-4. (Cardiac, not bladder.)
   - "Myocardin is the founding member of a class of muscle transcription factors"
   - "activates cardiac muscle promoters by associating with SRF"
6. **18188448**: Huang J et al. "Myocardin regulates expression of contractile genes in smooth muscle cells and is required for closure of the ductus arteriosus in mice." J Clin Invest. 2008;118(2):515-25. DOI 10.1172/JCI33304.
   - "died prior to postnatal day 3 from patent ductus arteriosus (PDA)"
   - "a cell autonomous block in expression of myocardin-regulated genes"
7. **31032239**: Woolf AS et al. "Congenital Disorders of the Human Urinary Tract: Recent Insights From Genetic and Molecular Studies." Front Pediatr. 2019;7:136. DOI 10.3389/fped.2019.00136. This is a review, and the abstract does not mention MYOCD.
   - "Human studies are beginning to indicate monogenic causes for some of these diseases."

## (B) Search 1: MYOCD AND (megabladder OR megacystis OR "prune belly"), 28 hits

**Verbatim, with abstract text:**
- **43021119**: Li G et al. "MYOCD-associated congenital megabladder: novel variants and insights into prenatal phenotypic diversity." BMC Pregnancy Childbirth, 2026. DOI 10.1186/s12884-026-09754-2. Quote: "Trio-ES identified four novel heterozygous variants in the MYOCD gene"
- **37594370**: Brar BK et al. "The utility of gene sequencing in identifying an underlying genetic disorder in prenatally suspected lower urinary tract obstruction." Prenat Diagn, 2024. DOI 10.1002/pd.6425. Quote: "Smooth muscle deficiencies involving the bladder wall and interfering with bladder emptying"
- **29174092**: Boghossian NS et al. "Rare copy number variants identified in prune belly syndrome." Eur J Med Genet, 2018. DOI 10.1016/j.ejmg.2017.11.008. Quote: "a 1.34 Mb deletion including the MYOCD gene"
- **34016542**: Lopes RI et al. "Modern management of and update on prune belly syndrome." J Pediatr Urol, 2021. DOI 10.1016/j.jpurol.2021.04.010. Review. Quote: "mutations in known genes that regulate embryonic genitourinary myogenesis have been identified"
- **40123672**: Beaman GM et al. "Case Report: Prolonged survival in Schinzel-Giedion syndrome featuring megaureter and de novo SETBP1 mutation." Front Pediatr, 2025. DOI 10.3389/fped.2025.1534192. Quote: "No SETBP1 gene variants were detected in eight further cases of megaureter." This does not involve MYOCD.
- **38378865**: Xiao F et al. "Functional dissection of human cardiac enhancers and noncoding de novo variants in congenital heart disease." Nat Genet, 2024. DOI 10.1038/s41588-024-01669-y. No MYOCD or bladder content in the visible abstract.
- **40328884**: Ruß AK et al. "Genome-wide association study of post COVID-19 syndrome in a population-based cohort in Germany." Sci Rep, 2025. DOI 10.1038/s41598-025-00945-z. No MYOCD or bladder content. Likely a false-positive match.
- **30444878**: PLoS Genet, 2018, DOI 10.1371/journal.pgen.1007755. The record is cut off, so the title and first author are not confirmed (the summary gives "Nanda V"). The visible abstract is about LMOD1 and coronary artery disease, with no MYOCD mention.

**Verbatim but truncated:**
- **41981708**: de Santa Barbara P et al. "International Forum on Visceral Myopathy 2024: Advances in the Knowledge of the Disease." Neurogastroenterol Motil, 2026. DOI 10.1111/nmo.70317. Abstract not visible.

**Confirmed by efetch (see A):** 31513549, 35005812, 31032239.

**Summary only, unverified (no quotes):**
- 38184690, Amado NG, Nat Commun, 2024, PIEZO1 mutations in prune belly syndrome
- 41249932, Sivaprasad R, BMC Genomics, 2025, androgen-dependent transcriptome in genital tissue
- 39420202, Kesdiren E, Eur J Hum Genet, 2025, TSHZ3 variants in CAKUT
- 33729000, Hashmi SK, Am J Physiol GI, 2021, visceral myopathy review
- 34631626, Talluri S, Front Pediatr, 2021, 16p11.2 duplication in prune belly syndrome
- 38197329, Mann EA, Dev Growth Differ, 2024, Tcf21 and bladder size
- 34539433, Liu L, Front Physiol, 2021, MRTF and muscarinic M3 receptor
- 37650948, Viti F, Dig Dis Sci, 2023, visceral myopathy forum meeting report
- 40778044, Costigan CS, Front Urol, 2023, ureteropelvic junction obstruction review
- 35044299, Dinsmore CJ, eLife, 2022, neural crest and SRF cofactors
- 36124557, Chan MMY, eLife, 2022, TBX5 and PTK7 in posterior urethral valves
- 23308271, DeSouza KR, PLoS One, 2013, Sonic Hedgehog in bladder development
- 41367618, Yu D, Front Genet, 2025, trio exome sequencing in fetal anomalies
- 29700293, Jorgensen BG, Cell Death Dis, 2018, DNMT1 in smooth muscle
- 33424621, Sun J, Front Physiol, 2020, myosin light chain and smooth muscle contraction
- 31043074, Wong D, ATVB, 2019, smooth muscle cells in coronary artery disease review

## (B) Search 2: TITLE:megabladder OR (ABSTRACT:"mgb" AND megabladder), 14 hits

The query has an operator-precedence problem. The TITLE:megabladder clause is not restricted by the AND. None of these hits is a MYOCD paper; they concern the megabladder (Mgb) transgenic mouse.

**Verbatim, with abstract text:**
- **26401845**: Becknell B et al. "Urine Stasis Predisposes to Urinary Tract Infection by an Opportunistic Uropathogen in the Megabladder (Mgb) Mouse." PLoS One, 2015. DOI 10.1371/journal.pone.0139077. Quote: "Mgb-/- mice develop spontaneous bacteriuria (42%) and struvite bladder stones (31%) by 8 weeks"
- **24276861**: McHugh KM. "Megabladder mouse model of congenital obstructive nephropathy: genetic etiology and renal adaptation." Pediatr Nephrol, 2014. Review. DOI 10.1007/s00467-013-2658-6. Quote: "Studies in our laboratory have characterized a unique mutant mouse line that develops in utero megabladder"
- **20736884**: Ingraham SE et al. "Pathogenesis of renal injury in the megabladder mouse: a genetic model of congenital obstructive nephropathy." Pediatr Res, 2010. DOI 10.1203/pdr.0b013e3181f82f15. Quote: "mgb-/- mice are born with pathologic changes in kidney development"
- **18069694**: Singh S et al. "Transcriptional profiling of the megabladder mouse: a unique model of bladder dysmorphogenesis." Dev Dyn, 2008. DOI 10.1002/dvdy.21391. Quote: "develop lower urinary tract obstruction in utero due to a lack of bladder smooth muscle differentiation"
- **27384406**: Wilhide ME et al. "Renal epithelial miR-205 expression correlates with disease severity in a mouse model of congenital obstructive nephropathy." Pediatr Res, 2016. DOI 10.1038/pr.2016.121. Quote: "Expression of miR-205 is progressively increased in the adult mgb(-/-) mouse with worsening severity of hydronephrosis."

**Verbatim but truncated:**
- **29897287**: Jackson AR et al. "The uroplakin plaque promotes renal structural integrity during congenital and acquired urinary tract obstruction." Am J Physiol Renal, 2018. DOI 10.1152/ajprenal.00173.2018. Abstract not visible.

**Summary only, unverified (no quotes):**
- 17202422, Singh S, JASN, 2007, transgenic megabladder line
- 30015886, Xin G, Mol Med Rep, 2018, bioinformatics in congenital obstructive nephropathy
- 23308271, DeSouza KR, PLoS One, 2013 (also in search 1)
- 23523293, Becknell B, Urology, 2013, struvite urolithiasis in urinary diversion
- 22639280, Carpenter AR, Methods Mol Biol, 2012, ultrasound imaging of murine kidney
- 24023768, Becknell B, PLoS One, 2013, renal adaptation in the mouse model
- 27115886, Carpenter AR, Pediatr Nephrol, 2017, renal urothelium review
- 22275180, Carpenter A, Dev Dyn, 2012, 3D morphometry of bladder development

## (B) Search 3: TITLE:myocardin AND mice/mouse AND (bladder OR ductus arteriosus OR heart failure OR knockout), 37 hits

Many hits concern MRTF-A or MRTF-B (myocardin-related transcription factors), which the TITLE:myocardin term also matches. Those are not MYOCD papers.

**Verbatim, with abstract text:**
- **42275094**: Doja J et al. "Spatial expression of myocardin protein in normal and disease states." Am J Physiol Cell Physiol, 2026. DOI 10.1152/ajpcell.00061.2026. Quotes: "Western blotting studies documented the highest MYOCD protein expression in aorta, bladder, and uterus"; "with low or undetectable expression in all other tissues of the rat, including heart"
- **23359472**: Imamura M et al. "Myocardin and microRNA-1 modulate bladder activity through connexin 43 expression during post-natal development." J Cell Physiol, 2013. DOI 10.1002/jcp.24333. Quotes: "MYOCD down-regulated GJA1 expression through miR-1 up-regulation"; "Myocardin heterozygous-knockout mice exhibited reduced expression of Myocd mRNA"
- **20385216**: Imamura M et al. "Expression and functional activity of four myocardin isoforms." Gene, 2010. DOI 10.1016/j.gene.2010.03.012. Quote: "dominant expression of Myocd exon 2a (Myocd_v3) in smooth muscle cell (SMC)-rich tissues (aorta and bladder)"
- **19850880**: Huang J et al. "Myocardin is required for cardiomyocyte survival and maintenance of heart function." PNAS, 2009. DOI 10.1073/pnas.0910749106. Quote: "Mice harboring a cardiomyocyte-restricted null mutation in the myocardin gene (Myocd)"
- **21357509**: Hoofnagle MH et al. "Myocardin is differentially required for the development of smooth muscle cells and cardiomyocytes." Am J Physiol Heart Circ Physiol, 2011. DOI 10.1152/ajpheart.01192.2010. Quote: "myocardin is essential for development of visceral SMCs and ventricular myocytes"
- **24855642**: Madonna R et al. "Co-activation of nuclear factor-κB and myocardin/serum response factor conveys the hypertrophy signal of high insulin levels in cardiac myoblasts." J Biol Chem, 2014. DOI 10.1074/jbc.m113.540559. Quote: "myocardin may act as a nuclear effector of insulin, promoting cardiac hypertrophy"
- **24068960**: Wystub K et al. "miR-1/133a clusters cooperatively specify the cardiomyogenic lineage by adjustment of myocardin levels during embryonic heart development." PLoS Genet, 2013. DOI 10.1371/journal.pgen.1003793. Quote: "released suppression of the transcriptional co-activator myocardin"
- **26386146**: Mokalled MH et al. "Myocardin-related transcription factors are required for cardiac development and function." Dev Biol, 2015. DOI 10.1016/j.ydbio.2015.09.006. Quote: "either MRTF-A or MRTF-B is dispensable for cardiac development and function"
- **41990912**: Luo Y et al. "Myocardin-related transcription factor A contributes to diabetic nephropathy by activating integrin β2 in macrophages." Life Sci, 2026. DOI 10.1016/j.lfs.2026.124394. MRTF-A, not MYOCD. Quote: "MRTF-A activated integrin β2 (Itgb2) transcription in macrophages exposed to high glucose treatment"
- **36758668**: Liu L et al. "Myocardin-related transcription factor A, regulated by serum response factor, contributes to diabetic cardiomyopathy in mice." Life Sci, 2023. DOI 10.1016/j.lfs.2023.121470. MRTF-A. Quote: "MRTF-A was up-regulated in the hearts of mice with diabetic cardiomyopathy"
- **38505620**: Yuan W et al. "Myocardin reverses insulin resistance and ameliorates cardiomyopathy by increasing IRS-1 expression in a murine model of lipodystrophy..." Theranostics, 2024. DOI 10.7150/thno.93192. Quote: "Myocardin expression was also reduced in high fat diet-induced diabetic cardiomyopathy"

**Title verbatim, abstract not verified:**
- **37615725**: Zhou Y et al. "SMYD2 regulates vascular smooth muscle cell phenotypic switching and intimal hyperplasia via interaction with myocardin." Cell Mol Life Sci, 2023. DOI 10.1007/s00018-023-04883-9. The abstract appeared only in the model summary: "SMYD2 ablation in VSMCs exacerbated neointima formation after vascular injury in vivo." Unverified.
- **32160132**: Behrmann A et al. "PTH/PTHrP Receptor Signaling Restricts Arterial Fibrosis in Diabetic LDLR-/- Mice by Inhibiting Myocardin-Related Transcription Factor Relays." Circ Res, 2020. DOI 10.1161/circresaha.119.316141. Abstract not visible.

**Confirmed elsewhere:** 31513549 (efetch, A) and 18188448 (efetch, A).

**Summary only, unverified (no quotes):**
- 33752236, Liu L, Cardiovasc Res, 2022, MRTF-A and integrin β2 in cardiac hypertrophy
- 34539433, Liu L, Front Physiol, 2021, MRTF and muscarinic M3 receptor
- 31564129, Sakaguchi T, Circulation, 2019, PKN and MRTF-A
- 35112472, Luo Y, IUBMB Life, 2022, KLHL38 and myocardin degradation
- 33779332, Zhang L, Hum Exp Toxicol, 2021, MRTF-A knockout in NASH mice
- 34694145, Dong K, Circulation, 2021, CARMN lncRNA binding myocardin
- 35913515, Liu L, Cell Mol Life Sci, 2022, myocardin and exon usage
- 30605348, Tucker T, Am J Respir Cell Mol Biol, 2019, myocardin in pleural mesothelial cells
- 29716942, Trembley MA, Circulation, 2018, MRTF and cardiomyocyte integrity
- 27385017, Cenik BK, Development, 2016, MRTFs in skeletal muscle
- 24248596, Zhang SM, Mol Cell Biol, 2014, IRF8 and myocardin
- 28739141, Wang Y, Kidney Int, 2018, AMPK/MRTF-A in renal fibrosis
- 25805819, Huang J, PNAS, 2015, myocardin in vascular and visceral smooth muscle
- 24144649, Jiang DS, Hypertension, 2014, IRF9 and myocardin
- 22843699, Pfisterer L, Cardiovasc Res, 2012, hypertension and myocardin
- 25100730, Yoshida T, J Biol Chem, 2014, KLF4 and myocardin
- 23103763, Minami T, EMBO J, 2012, MRTF-A and myocardin in vascular remodelling
- 19539331, Saha M, J Urol, 2009, myocardin splice variants in the bladder (record cut off)
- 20564193, Speer MY, J Cell Biochem, 2010, Runx2 versus myocardin
- 23817199, Xie WB, Circ Res, 2013, Smad2 and MRTFB
- 18511849, Petit MM, Circ Res, 2008, LPP promoter regulated by SRF/myocardin
- 12663482, Yoshida T, Circ Res, 2003, myocardin and CArG-dependent gene transcription

## Gaps and caveats

- No hits were lost to failed fetches. Every chunk of all three searches was read, but about 60 of the 79 identified hits (summary-only plus partly verbatim records) rest on the model summary. Those are unverified, and I have not treated their wording as exact quotes.
- Search 1's abstracts rarely mention MYOCD. Only 29174092 and the efetch papers do so explicitly. The remaining hits matched through full-text or other fields.
- None of the search-2 hits is about MYOCD. Their abstracts describe the Mgb mouse model, not Myocd variants.
- Several search-3 papers concern MRTF-A or MRTF-B. Only 42275094, 23359472, 20385216, and 31513549 explicitly address bladder MYOCD biology.
- URLs read (all HTTP 200):
  - https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&rettype=abstract&retmode=text&id=31513549,35005812,27889224,30043466,11439182,18188448,31032239
  - https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=MYOCD%20AND%20(megabladder%20OR%20megacystis%20OR%20%22prune%20belly%22)%20AND%20SRC:MED&format=json&resultType=core&pageSize=40 (read at offsets 0, 139794, and 279588)
  - https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=(TITLE:megabladder%20OR%20ABSTRACT:%22mgb%22%20AND%20megabladder)%20AND%20SRC:MED&format=json&resultType=core&pageSize=40
  - https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=(TITLE:myocardin%20AND%20(ABSTRACT:mice%20OR%20ABSTRACT:mouse)%20AND%20(ABSTRACT:bladder%20OR%20ABSTRACT:%22ductus%20arteriosus%22%20OR%20ABSTRACT:%22heart%20failure%22%20OR%20ABSTRACT:knockout))%20AND%20SRC:MED&format=json&resultType=core&pageSize=40 (read at offsets 0, 139671, and 279342)

I re-read the article with an offset read of the second half of the same URL. Everything below is verbatim article text. Nothing rests on the model summary anymore, and I did not find anything that is only in a summary. Quotes are under 125 characters.

**Case 2 (c.374del)**
- Table 1 (verbatim): "MYOCD (ENST00000425538.6), c.374del, p. Asn125Thrfs*9, heterozygous, paternal inheritance." ACMG: "Likely pathogenic" with "PVS1, PM2." Testing: "CMA, quad ES."
- Results (verbatim): "This paternally inherited variant was also present in the paternal uncle and paternal grandmother of the fetus."
- Father and grandmother: "the paternal grandmother and the father of the fetus were not clinically affected."
- Paternal uncle: not described as unaffected. The text says the family history was "significant for congenital megacystis, bilateral dilated ureters, and bilateral undescended testes in the paternal uncle." So the uncle is described as affected, though the text does not say he was tested for the variant clinically or how his findings were established.
- Imaging of carriers: no bladder or kidney imaging is reported for the father or grandmother. The uncle's findings are a family-history statement only, with no imaging modality given.
- Discussion (verbatim): "the fetus's father had the same loss of function mutation in MYOCD and was without any evidence of disease." The grandmother is described as "an unaffected paternal grandmother with the same heterozygous mutation in MYOCD."

**Fetal sex**
- The Discussion says: "both fetuses affected with variants in MYOCD were male." Neither Table 1 nor the Results gives sex per case.

**Outcomes**
- Case 1, Table 1: "NSVD at 32 weeks 5 days after undergoing serial amnioinfusions at another center." The Results text instead says "case 1 delivered in preterm labor at 32 weeks 5 days in the setting of preterm premature rupture of membranes." The table and text conflict on the mode of delivery. Neonatal course: "had an unknown postnatal course due to delivery occurring at an institution outside of the primary center."
- Case 2, Table 1: "Pregnancy termination at 18 weeks 3 days."

**Discussion paragraph on MYOCD (penetrance)**
- "pathogenic mutations in MYOCD can lead to smooth muscle dysfunction that results in megacystis."
- Houweling et al.: "7/8 males with heterozygous variants in MYOCD were stillborn." Also, "6 females with heterozygous variants in MYOCD were without any signs of genitourinary disease."
- "a strong sex-dependent phenotype was present."
- "reduced MYOCD activity was associated with a more severe phenotype in male mice when compared to female mice." This is a mouse finding.
- Penetrance: "The findings from our cohort reaffirm these genotype-phenotype correlations." Also, "incomplete penetrance that was independent of sex" in case 2, and "Incomplete penetrance was also observed in one family in the cohort described by Houweling et al."
- The authors theorize "allelic imbalance or redundancy with other transcription factors closely related to MYOCD" might explain it, citing Houweling et al.
- Key points box (verbatim): "Familial cases can demonstrate variable expressivity, incomplete penetrance, and sex-dependent phenotypes."

**Corrections to my earlier report**
- Case 2 sex: my earlier report said sex was not stated. The Discussion does say both MYOCD fetuses were male.
- Testing recommendations: these now come from the verbatim Conclusion. The authors advise "molecular sequencing via either exome/genome sequencing or a gene panel approach, and chromosomal microarray." They also write that "an exact sequencing yield is impossible to determine based on our study."

**URL read**
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11808838 (first read, plus offset 39916 for the rest)

These answers come from the page text I already read. I did not re-fetch.

**(1) Family I father and paternal relatives, and the PP1 basis**
- The text says renal ultrasound was done on family members: "right renal pelvic dilatation (15 mm) in the father and a right renal cyst in the paternal grandfather." The father carries the variant as a "adult male carrier demonstrating only renal pelvic dilatation or renal cysts," in the discussion's words.
- The text does not say either relative was clinically examined beyond renal ultrasound, and it does not call them affected. Sanger testing confirmed the variant in the grandfather and the father.
- PP1 is listed as "PVS1 + PM2_Supporting + PP1" for c.1300C>T, but the text gives no explicit co-segregation rationale. The only segregation evidence stated is the proband, the father, and the grandfather, with the father and grandfather showing mild renal findings. Whether that meets PP1 is the authors' call, and the text does not justify it.

**(2) Fetal sex for Families II–IV**
- Stated only for Family I: "A male infant was delivered at 38 weeks."
- Family III's "healthy male infant (II-2)" is a later sibling who did not carry the variant, not the affected fetus.
- Sex of the affected fetuses in Families II, III, and IV is not stated in the text I read. Table S2 may have it, but I could not access it.

**(3) Short quotes (each under 125 characters)**
- Penetrance/sex: "16 of 17 MYOCD-related cases occurred in males" and "all documented female heterozygous LoF carriers (n = 11) have been clinically unaffected"
- Maternal vs paternal: "severe phenotypes were associated with maternal inheritance" and "paternally inherited variants were linked to considerably milder presentations"
- Haploinsufficiency: "MYOCD haploinsufficiency is well supported as the core pathogenic mechanism"
- Family II keyhole: "Ultrasound at 15 weeks showed an enlarged fetal bladder (LBD = 42 mm) with a 'keyhole' sign"
- Family II autopsy: "Fetal autopsy confirmed urethral obstruction, marked bladder dilation with thin mucosal and muscular layers"
- ClinGen score: "scored 12 points for genetic evidence and 2.0 points for experimental evidence (Table S3), totaling over 12 points"

**(4) Brar et al. 2024 (PMID 37594370) and Boghossian 2018**
- Neither appears in the text I read. Both are absent from the verbatim reference list (refs 1–9) and from the model-extracted summary of refs 10–14.
- The body text cites references only up to 14, and I read the body through the discussion and conclusions. I cannot confirm there are no references beyond 14, because the reference list after entry 9 was only summarized.

**(5) "17 affected individuals" wording and the 8:1 ratio**
- Exact wording: "A systematic literature review identified 17 affected individuals from nine families carrying nine distinct _MYOCD_ variants, including the four families described here (Fig. 3 and Table S2)."
- The 8:1 ratio appears twice, and both times it is about megabladder in general, not MYOCD:
  - Introduction: "Among these, fetal megabladder is rare but clinically significant, with an estimated first-trimester prevalence of 1:330-1:1670 and a notable male-to-female ratio of 8:1 [2]."
  - Discussion: "A striking feature of MGBL is its pronounced sex bias, with a male-to-female ratio of approximately 8:1 [2]."
- Both cite ref 2 (Taghavi et al. 2017, a systematic review of fetal megacystis). The MYOCD-specific figure is "16 of 17" males. The text does not state it as a ratio, but it works out to 16:1, which is my calculation and not the authors'.

# Congenital Megabladder (MONDO:0032879; OMIM:618719; causal gene *MYOCD*): Research Report

**Scope.** Congenital megabladder (MGBL) is researched here as the Mendelian disorder caused by variants in ***MYOCD*** (myocardin, HGNC:16067). It is distinct from the prenatal ultrasound finding "megabladder" or "megacystis", which has many causes.

**Evidence limits.**
- The human evidence is a few families: [Houweling 2019](https://pubmed.ncbi.nlm.nih.gov/31513549/), [Jordan 2022](https://pubmed.ncbi.nlm.nih.gov/35005812/), [Brar 2024](https://pubmed.ncbi.nlm.nih.gov/37594370/) and [Li 2026](https://pubmed.ncbi.nlm.nih.gov/43021119/). One further deletion was found in a prune belly cohort ([Boghossian 2018](https://pubmed.ncbi.nlm.nih.gov/29174092/)).
- Some sources could not be opened. OMIM is cited only from search excerpts. Jordan 2022 and most mouse papers were read as abstracts. GeneReviews and supplementary tables were not read.
- Statements borrowed from fetal megacystis, lower urinary tract obstruction (LUTO) or prune belly syndrome (PBS) cohorts are labelled as such. They are not *MYOCD*-specific.

**Key points**
- Heterozygous loss-of-function (LoF) variants mainly affect males. No heterozygous female carrier has been reported as clinically affected.
- Biallelic variants have been reported in one family. They affected both sexes and added cardiovascular defects.
- Penetrance is incomplete in males, and severity ranges from fetal death to mild renal findings.
- Two points in the 2026 literature need caution: the "ClinGen Definitive" label (section 4) and the maternal-inheritance severity hypothesis (section 9).

---

## 1. Disease Information

**Overview.** MGBL is an often lethal congenital disorder. The bladder is massively dilated and the smooth muscle in its wall is disrupted ([PMID 31513549](https://pubmed.ncbi.nlm.nih.gov/31513549/)). UniProt describes it as autosomal dominant, with 95% male predominance, incomplete penetrance and frequent in-utero death of affected males ([UniProt Q8IZQ8](https://www.uniprot.org/uniprotkb/Q8IZQ8/entry)).

| Resource | Identifier |
|---|---|
| Mondo | MONDO:0032879 (megabladder, congenital) |
| OMIM | [618719](https://omim.org/entry/618719) (phenotype); [606127](https://omim.org/entry/606127) (gene) |
| Disease Ontology / MedGen / UMLS | DOID:0112014 / 1684806 / C5231472 |
| Orphanet, ICD-10/11, MeSH | None listed among the Mondo cross-references; not separately searched |

Source for the cross-references: [OLS4 Mondo record](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0032879).

**Synonyms.** Mondo lists only the abbreviation MGBL. "Megabladder, congenital" is the inverted label. Reports also describe affected fetuses as having prune belly syndrome, and ClinVar lists PBS as an additional condition for two *MYOCD* variants ([ClinVar VCV000689480](https://www.ncbi.nlm.nih.gov/clinvar/variation/689480/)). PBS is a separate, broader entity: MONDO:0007032 (prune belly syndrome).

**Evidence type.** Everything here comes from published families and disease-level resources. No EHR-derived dataset was found.

---

## 2. Etiology

**Cause.** The cause is germline variation in *MYOCD*. The original abstract states that "monoallelic loss-of-function variants in MYOCD caused congenital megabladder in males only", whereas "biallelic variants were associated with disease in both sexes" ([PMID 31513549](https://pubmed.ncbi.nlm.nih.gov/31513549/)).

**Genetic risk factors**
- **Male sex** is the strongest known modifier of penetrance. In the 2026 review, "16 of 17 MYOCD-related cases occurred in males" ([PMC13761098](https://pmc.ncbi.nlm.nih.gov/articles/PMC13761098/)).
- **A second *MYOCD* hit** extends disease to females and to the cardiovascular system (one family, [PMID 31513549](https://pubmed.ncbi.nlm.nih.gov/31513549/)).
- **Modifier genes:** none established. Proposed explanations for non-penetrance are allelic imbalance and redundancy with MRTF-A. Both are speculative ([PMC6877301](https://pmc.ncbi.nlm.nih.gov/articles/PMC6877301/)).

**Environmental risk factors, environmental protective factors and gene-environment interactions.** None were found for this disease. Li et al. suggest that maternal angiotensin II might lower *MYOCD* expression, but say the idea "lacks direct functional evidence" ([PMC13761098](https://pmc.ncbi.nlm.nih.gov/articles/PMC13761098/)).

**Protective factors.** Female sex appears protective in heterozygotes. No protective variant was found.

---

## 3. Phenotypes

Frequencies are HPO annotations for OMIM:618719, all curated from PMID 31513549 ([JAX HPO API](https://ontology.jax.org/api/network/annotation/OMIM:618719)). The denominators are small. They may also count relatives whose genotype was not proven.

| Phenotype | HPO term | Frequency | Onset, severity, notes |
|---|---|---|---|
| Fetal megacystis | HP:0010956 (Fetal megacystis) | 13/14 | Antenatal; usually severe |
| Hyperechogenic kidneys | HP:0004719 (Hyperechogenic kidneys) | 2/14 | Prenatal |
| Glomerular cysts | HP:0100611 (Multiple glomerular cysts) | 1/14 | Autopsy |
| End-stage kidney disease | HP:0003774 (Stage 5 chronic kidney disease) | 1/14 | One survivor needed a transplant |
| Ventricular septal defect | HP:0001629 (Ventricular septal defect) | 2/14 | Biallelic family |
| Atrial septal defect | HP:0001631 (Atrial septal defect) | 1/14 | Biallelic female |
| Patent ductus arteriosus | HP:0001643 (Patent ductus arteriosus) | 1/14 | Biallelic female |
| Bicuspid aortic valve | HP:0001647 (Bicuspid aortic valve) | 1/14 | Biallelic female |
| LV noncompaction | HP:0011664 (Left ventricular noncompaction cardiomyopathy) | 1/14 | Biallelic female, documented at age 32 |

**Additional reported features**

| Phenotype | HPO term | Source |
|---|---|---|
| Hydronephrosis, including as an isolated mild presentation | HP:0000126 (Hydronephrosis) | [Li 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13761098/) |
| Dilated ureters | HP:0000072 (Hydroureter) | Li 2026; [Brar 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11808838/) |
| Low amniotic fluid | HP:0001562 (Oligohydramnios); HP:0025700 (Anhydramnios) | Li 2026; Brar 2024 |
| Renal dysplasia | HP:0000110 (Renal dysplasia) | Li 2026, family II autopsy |
| Pericardial effusion | HP:0001698 (Pericardial effusion) | Li 2026 family II; Brar 2024 case 1 |
| Bladder diverticulum | HP:0000015 (Bladder diverticulum) | [Houweling 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6877301/), biallelic female |
| Aortic root dilation (51 mm at age 32) | HP:0002616 (Aortic root aneurysm), nearest term | Houweling 2019, biallelic female |
| Fetal death | HP:0003826 (Stillbirth), nearest term | Houweling 2019; Li 2026 (death at 17 weeks) |

- **Single-case findings:** ascites, clubfoot and a dilated posterior urethra were each noted in one Brar 2024 case. In family A of Houweling 2019, the hindgut lacked its longitudinal muscle layer.
- **Laboratory abnormalities:** no disease-specific abnormality was found.
- **Progression:** prenatal enlargement can be rapid. In Li family II, longitudinal bladder diameter rose from 42 mm at 15 weeks to 66 mm at 18 weeks.
- **Quality of life:** no studies exist for *MYOCD* disease. Burden in survivors can only be inferred from kidney failure and cardiac disease in individual cases.

---

## 4. Genetic/Molecular Information

**Causal gene.** *MYOCD*, myocardin, HGNC:16067, 17p12, NCBI Gene 93649, OMIM 606127, UniProt Q8IZQ8. The MANE Select transcript is NM_001146312.3 ([HGNC](https://rest.genenames.org/fetch/symbol/MYOCD)).

**Reported variants (all germline)**

| Variant | Type | Zygosity / inheritance | Classification | Source |
|---|---|---|---|---|
| c.343C>T, p.(Arg115Ter) | Nonsense | Het; familial, carrier mother | ClinVar Pathogenic, no assertion criteria | Houweling, family B |
| c.1053_1054del, p.(Asn351fs) | Frameshift | Het; familial | ClinVar Pathogenic, no assertion criteria | Houweling, family D |
| p.(Ser229Glnfs*17) | Frameshift | Compound het; paternal | Not stated in the text read | Houweling, family A |
| p.(Glu530Gly) | Missense, leucine zipper | Compound het; maternal | UniProt: uncertain significance, decreased function | Houweling, family A |
| 420 kb deletion at 17p12, first two exons | Structural | Het; de novo | Not stated in the text read | Houweling, family C |
| Splice variant (not named in abstract) | Splice | Het; healthy mother | Causative per authors | Jordan 2022 |
| 373 kb deletion of all of *MYOCD* | Structural | De novo | Likely pathogenic | Brar 2024, case 1 |
| c.374del, p.(Asn125Thrfs*9) | Frameshift | Het; paternal | Likely pathogenic (PVS1, PM2) | Brar 2024, case 2 |
| c.1300C>T, p.(Gln434Ter) | Nonsense | Het; paternal | Pathogenic | Li 2026, family I |
| c.1125+1G>A | Canonical splice | Het; maternal | Pathogenic | Li 2026, family II |
| c.919C>T, p.(Gln307Ter) | Nonsense | Het; maternal | Pathogenic | Li 2026, family III |
| c.572del, p.(Gly191Valfs*42) | Frameshift | Het; maternal | Pathogenic | Li 2026, family IV |
| 1.34 Mb deletion including *MYOCD* | Structural | Inheritance unknown | Reported in a PBS cohort | Boghossian 2018 |

- **ClinVar:** a search limited to single-gene pathogenic records returned six variants, all listed for this disease. The four Li variants have one submitter with criteria ([ClinVar](https://www.ncbi.nlm.nih.gov/clinvar/?term=MYOCD%5Bgene%5D)).
- **Population frequency:** the four Li variants are absent from gnomAD ([PMC13761098](https://pmc.ncbi.nlm.nih.gov/articles/PMC13761098/)). Both family A variants were absent from "over 120,000 control exomes" ([PMC6877301](https://pmc.ncbi.nlm.nih.gov/articles/PMC6877301/)).
- **Constraint:** the ClinGen gene page shows pLI 1 and LOEUF 0.4 (gnomAD v4.0), consistent with LoF intolerance ([ClinGen](https://search.clinicalgenome.org/kb/genes/HGNC:16067)).
- **Functional consequence:** loss of function, with haploinsufficiency as the favoured mechanism. The two truncating variants tested failed to activate a *Tagln* reporter, and E530G had diminished activity ([PMC6877301](https://pmc.ncbi.nlm.nih.gov/articles/PMC6877301/)). Li et al. did no functional testing and call this "an important limitation".

> **Curation caution.** Li et al. scored *MYOCD*–MGBL as "Definitive" using the ClinGen *framework* (12 genetic plus 2.0 experimental points). The ClinGen gene page, when read for this report, said ClinGen "has not yet published curations for MYOCD". It displayed GenCC classifications of "Limited" (2) and "Strong" (2). The "Definitive" label should be recorded as the authors' own assessment, not a ClinGen expert-panel classification.

**Modifier genes and epigenetics.** None were established for this disease.

**Chromosomal abnormalities.** Submicroscopic 17p12 deletions are a recurrent mechanism (three reported, see table). No recurrent aneuploidy or translocation was found.

---

## 5. Environmental Information

No toxin, lifestyle factor or infectious agent was found to cause or trigger this disease. This section is otherwise not applicable.

---

## 6. Mechanism / Pathophysiology

### Causal chain

1. **A germline *MYOCD* LoF variant** *reduces* functional myocardin. *(Demonstrated in vitro for three variants; inferred for the others.)*
2. **Reduced myocardin** *weakens* serum response factor (SRF)-dependent transcription of contractile genes. *(Demonstrated in cells and mouse bladder.)*
3. **Loss of this programme** *leads to* deficient or disorganized bladder smooth muscle. *(Demonstrated in mice; seen in human histology and autopsy.)*
4. **A deficient detrusor** *results in* a distended bladder that empties poorly. *(Megabladder demonstrated; the emptying failure is largely inferred in humans.)*
5. **Urinary stasis and back-pressure** *lead to* hydroureter, hydronephrosis and renal maldevelopment. *(Shown in the megabladder mouse; consistent with human cystic glomeruli and renal dysplasia.)*
6. **Branch A, renal:** kidney damage *causes* low fetal urine output, *resulting in* oligohydramnios and fetal death, or kidney failure in survivors. *(The intermediate steps are inferred from general LUTO biology.)*
7. **Branch B, abdominal wall:** bladder distension *is thought to lead to* the prune belly phenotype. *(Inferred; not demonstrated.)*
8. **Branch C, cardiovascular (biallelic disease):** more severe myocardin loss *leads to* septal defects, patent ductus arteriosus, aortic dilation and cardiomyopathy. *(Human association in one family; supported by mouse models.)*

### Supporting detail

**Molecular function.** Myocardin "activates cardiac muscle promoters by associating with SRF" ([PMID 11439182](https://pubmed.ncbi.nlm.nih.gov/11439182/)). It binds CArG boxes as an SRF cofactor ([UniProt](https://www.uniprot.org/uniprotkb/Q8IZQ8/entry)). It is "sufficient for the establishment of a SMC-like contractile phenotype" ([PMID 18451334](https://pubmed.ncbi.nlm.nih.gov/18451334/), in vitro).

**Target genes.** Wild-type MYOCD induced *Tagln*, *Myh11*, *Cnn1*, *Mylk* and *Acta2* in fibroblasts. All three tested patient variants gave absent or significantly blunted responses ([PMC6877301](https://pmc.ncbi.nlm.nih.gov/articles/PMC6877301/)).

**Dosage threshold.** In mice, "a 70% to 80% reduction in Myocd mRNA in the bladder is sufficient to produce megabladder" ([PMC6877301](https://pmc.ncbi.nlm.nih.gov/articles/PMC6877301/)).

**Tissue selectivity.** In neonatal *Myocd*^mgb/–^ mice, bladder targets fell severely. Aorta and heart targets were near control levels, except aortic *Myh11* ([PMC6877301](https://pmc.ncbi.nlm.nih.gov/articles/PMC6877301/)). In chimeric mice, "myocardin is essential for development of visceral SMCs and ventricular myocytes" ([PMID 21357509](https://pubmed.ncbi.nlm.nih.gov/21357509/)).

**Male bias.** The mechanism is unknown. Differences in urethral and bladder development and sex hormones have been proposed but not tested ([PMC6877301](https://pmc.ncbi.nlm.nih.gov/articles/PMC6877301/)).

**Obstructive or non-obstructive?** This is unresolved in humans. Family A's male fetus had a patent distal urethra, but formal patency was not tested ([PMC6877301](https://pmc.ncbi.nlm.nih.gov/articles/PMC6877301/)). Li et al. reported urethral obstruction at two autopsies ([PMC13761098](https://pmc.ncbi.nlm.nih.gov/articles/PMC13761098/)).

**Bladder activity after birth.** In mice, "MYOCD down-regulated GJA1 expression through miR-1 up-regulation", linking myocardin to connexin 43 ([PMID 23359472](https://pubmed.ncbi.nlm.nih.gov/23359472/)).

**Molecular profiling.** Transcriptional profiling exists for the megabladder mouse ([PMID 18069694](https://pubmed.ncbi.nlm.nih.gov/18069694/)). Renal miR-205 rises with hydronephrosis severity in that model ([PMID 27384406](https://pubmed.ncbi.nlm.nih.gov/27384406/)).

**Not found.** No patient proteomic, metabolomic, single-cell, spatial or CRISPR-screen data were found. No primary metabolic or immune mechanism is described.

**Suggested terms**
- **Biological process:** GO:0051145 (smooth muscle cell differentiation); GO:0060157 (urinary bladder development); GO:0014832 (urinary bladder smooth muscle contraction); GO:0045944 (positive regulation of transcription by RNA polymerase II); GO:0097070 (ductus arteriosus closure); GO:0055007 (cardiac muscle cell differentiation)
- **Molecular function:** GO:0003713 (transcription coactivator activity)
- **Cell types:** CL:0002597 (smooth muscle cell of bladder); CL:0000359 (vascular associated smooth muscle cell); CL:0000746 (cardiac muscle cell)

---

## 7. Anatomical Structures Affected

| Level | Structure | Term |
|---|---|---|
| Primary organ | Bladder and its muscle | UBERON:0001255 (urinary bladder); UBERON:0000381 (urinary bladder detrusor smooth muscle) |
| Secondary, urinary | Ureters, renal pelvis, kidneys | UBERON:0000056 (ureter); UBERON:0001224 (renal pelvis); UBERON:0002113 (kidney) |
| Reported at autopsy | Urethra | UBERON:0000057 (urethra) |
| Biallelic disease | Heart, ductus arteriosus, aorta | UBERON:0000948 (heart); UBERON:0005440 (ductus arteriosus); UBERON:0000947 (aorta) |
| PBS presentation | Abdominal wall | UBERON:0003697 (abdominal wall) |
| One case | Hindgut muscle | UBERON:0001046 (hindgut) |
| Subcellular | Nucleus (site of myocardin) | GO:0005634 (nucleus) |

**Expression.** Human *MYOCD* is expressed in heart, aorta and bladder, and also in stomach, intestine, lung, placenta and uterus ([UniProt](https://www.uniprot.org/uniprotkb/Q8IZQ8/entry)). A 2026 rat study found the highest protein levels "in aorta, bladder, and uterus" ([PMID 42275094](https://pubmed.ncbi.nlm.nih.gov/42275094/)).

**Lateralization.** The bladder is a midline organ. Upper-tract dilation was usually bilateral. One infant had bilateral hydronephrosis prenatally but unilateral disease on day 5 ([PMC13761098](https://pmc.ncbi.nlm.nih.gov/articles/PMC13761098/)).

---

## 8. Temporal Development

- **Onset:** congenital, usually recognized prenatally. The earliest measurement in the 2026 series was at 13 weeks (bladder 15 mm). The mild case was referred at 25 weeks ([PMC13761098](https://pmc.ncbi.nlm.nih.gov/articles/PMC13761098/)).
- **Progression:** the bladder enlarged on serial scans in families II and IV. One Houweling survivor progressed to end-stage renal failure.
- **Staging:** no disease-specific staging system was found.
- **Remission:** no resolution of confirmed *MYOCD* megabladder was found. The mild family I case changed from bilateral to unilateral hydronephrosis.
- **Critical period:** in fetal LUTO generally, the risk of death depends on oligohydramnios or anhydramnios before 20 weeks ([ERKNet, PMID 35136187](https://pubmed.ncbi.nlm.nih.gov/35136187/)). In the mouse, the muscle defect is "apparent by embryonic day 15" ([PMID 17202422](https://pubmed.ncbi.nlm.nih.gov/17202422/)).

---

## 9. Inheritance and Population

**Prevalence.** Unknown for *MYOCD* disease. The widely quoted first-trimester prevalence "between 1:330 and 1:1670" is for fetal megacystis of any cause ([PMID 27889224](https://pubmed.ncbi.nlm.nih.gov/27889224/)). It should not be entered as the prevalence of this disease.

**Reported cases.** Li et al. count "17 affected individuals from nine families carrying nine distinct MYOCD variants". The two Brar 2024 cases and the Boghossian deletion were not among the references I could check, so the published total is probably slightly higher.

**Inheritance.** Autosomal dominant with predominantly male expression: HP:0000006 (Autosomal dominant inheritance); HP:0001475 (Male-limited expression); HP:0003829 (Typified by incomplete penetrance). Houweling et al. call it "a semidominant disorder" because biallelic loss is more extensive.

**Penetrance**
- **Heterozygous females:** "all documented female heterozygous LoF carriers (n = 11) have been clinically unaffected" ([PMC13761098](https://pmc.ncbi.nlm.nih.gov/articles/PMC13761098/)).
- **Heterozygous males:** high but incomplete. Houweling et al. state that "7 of 8 males proven to carry heterozygous loss-of-function MYOCD variants died before birth". This does not fully match their itemized pedigrees, in which one affected male survived to transplant and one male was healthy.
- **Unaffected transmitting father:** in Brar case 2, the father carried the variant "without any evidence of disease". The paternal uncle, also a carrier, had congenital megacystis, dilated ureters and undescended testes ([PMC11808838](https://pmc.ncbi.nlm.nih.gov/articles/PMC11808838/)).
- **Mild adult males:** in Li family I, the carrier father had renal pelvic dilatation (15 mm) and the carrier grandfather had a renal cyst.

**Parent of origin: treat as unproven.** Li et al. report that "severe phenotypes were associated with maternal inheritance" and that paternal variants were milder. Brar case 2 is a counterexample: a paternally inherited variant with severe megacystis and oligohydramnios, ending in termination. Ascertainment may also contribute (my inference). Healthy carrier mothers can transmit freely, whereas severely affected males rarely reach reproductive age.

**Sex ratio.** The *MYOCD*-specific figure is 16 of 17 male. The 8:1 ratio quoted by Li et al. is cited to a general megacystis review.

**Other items**
- **De novo:** documented for two deletions.
- **Consanguinity, founder effects, anticipation, germline mosaicism, carrier frequency:** no data found.
- **Geography:** the Li families were Chinese. No population enrichment has been shown.

---

## 10. Diagnostics

**Imaging.** Prenatal ultrasound is the main route to detection: NCIT:C222238 (Fetal Ultrasound Imaging). First-trimester megacystis is defined as a longitudinal bladder diameter of at least 7 mm. Later in pregnancy it is an enlarged bladder that does not empty over at least 40 minutes ([PMC13761098](https://pmc.ncbi.nlm.nih.gov/articles/PMC13761098/)). A "keyhole" sign does not exclude *MYOCD* disease, since family II had one.

**Pathology.** Reported findings are a bladder wall with "thin mucosal and muscular layers" (Li 2026), and disorganized smooth muscle bundles with cystic glomeruli (Houweling 2019).

**Genetic testing**
- **Recommended approach:** for suspected fetal LUTO, Brar et al. advise "molecular sequencing via either exome/genome sequencing or a gene panel approach, and chromosomal microarray" ([PMC11808838](https://pmc.ncbi.nlm.nih.gov/articles/PMC11808838/)).
- **Microarray:** detected both de novo deletions. NCIT:C198497 (Array-based Comparative Genomic Hybridization) is the nearest term.
- **Exome or genome sequencing:** all four Li families had normal karyotype and microarray and needed trio exome sequencing. NCIT:C101295 (Whole Exome Sequencing); NCIT:C101294 (Whole Genome Sequencing).
- **Panels:** check that *MYOCD* is included. A 76-patient visceral myopathy/PBS genome study used a virtual panel without it, so it could not detect these cases ([PMID 37288276](https://pubmed.ncbi.nlm.nih.gov/37288276/)).
- **RNA analysis:** targeted RNA sequencing validated the Jordan splice variant.
- **Yield:** in 100 fetuses with severe renal defects, causative variants were found in 22%, with *MYOCD* in one family ([PMID 35005812](https://pubmed.ncbi.nlm.nih.gov/35005812/)).
- **Not indicated by available evidence:** mitochondrial or repeat-expansion testing.

**Cardiac assessment.** Echocardiography is reasonable, especially with biallelic variants, given the reported defects. This is my inference, not a published guideline. NCIT:C16525 (Echocardiography Test).

**Biomarkers and diagnostic criteria.** No disease-specific biomarker or formal criteria were found.

**Differential diagnosis**

| Condition | Term | Distinguishing point |
|---|---|---|
| Posterior urethral valves | MONDO:0019640 (posterior urethral valve) | Most common underlying diagnosis in fetal megacystis (57%) ([PMID 27889224](https://pubmed.ncbi.nlm.nih.gov/27889224/)) |
| Fetal LUTO, other | MONDO:0018559 (fetal lower urinary tract obstruction) | Main cause of fetal megacystis ([PMID 30043466](https://pubmed.ncbi.nlm.nih.gov/30043466/)) |
| Megacystis-microcolon-intestinal hypoperistalsis syndrome | MONDO:0025986 (megacystis-microcolon-intestinal hypoperistalsis syndrome) | Bowel involvement by definition; about 1% of a 541-pregnancy cohort ([PMID 30043466](https://pubmed.ncbi.nlm.nih.gov/30043466/)) |
| Prune belly syndrome, other causes | MONDO:0007032 (prune belly syndrome) | Overlapping presentation; needs molecular separation |
| *ACTA2* disease | MONDO:0013452 (multisystemic smooth muscle dysfunction syndrome) | The R179H variant can include a prune-belly sequence ([Richer 2012](https://onlinelibrary.wiley.com/doi/10.1002/ajmg.a.35206)) |
| Chromosomal disorders | – | Trisomy 18 was the most common abnormal karyotype ([PMID 30043466](https://pubmed.ncbi.nlm.nih.gov/30043466/)) |

Other smooth muscle or bladder genes to consider are *ACTG2* (HGNC:145), *MYH11* (HGNC:7569), *MYLK* (HGNC:7590), *CHRM3* (HGNC:1952), *HPSE2* (HGNC:18374) and *LRIG2* (HGNC:20889) ([PMC13761098](https://pmc.ncbi.nlm.nih.gov/articles/PMC13761098/)).

**Screening.** No newborn screening programme was found. Cascade testing of relatives is logical, because healthy women and some healthy men carry the variant.

---

## 11. Outcome/Prognosis

- **Survival:** no survival curves or life expectancy figures exist. Many reported pregnancies ended in fetal death or termination, so natural survival cannot be estimated reliably.
- **Survivors:** the biallelic female was alive at 32 with cardiac and aortic disease. One heterozygous male received a kidney transplant ([PMC6877301](https://pmc.ncbi.nlm.nih.gov/articles/PMC6877301/)). One mildly affected male infant survived ([PMC13761098](https://pmc.ncbi.nlm.nih.gov/articles/PMC13761098/)).
- **Prognostic factors in *MYOCD* disease:** sex and number of affected alleles are supported by data. Parent of origin is not established.
- **Prognostic factors borrowed from general cohorts:** oligohydramnios or anhydramnios before 20 weeks ([PMID 35136187](https://pubmed.ncbi.nlm.nih.gov/35136187/)). In another prenatal megabladder cohort, pulmonary hypoplasia was the only factor linked to perinatal mortality ([PMID 35506779](https://pubmed.ncbi.nlm.nih.gov/35506779/)).

**Long-term outlook in PBS (not *MYOCD*-specific).** In a 64-patient series with 12.6 years' median follow-up, chronic kidney disease occurred in 48.4% and transplant in 17.2%. Nadir serum creatinine in infancy was "predictive of long-term outcomes" ([PMID 41719823](https://pubmed.ncbi.nlm.nih.gov/41719823/)).

---

## 12. Treatment

**No *MYOCD*-specific therapy was found.** No drug, gene, cell or RNA therapy was identified. A ClinicalTrials.gov search for "megabladder OR megacystis" returned no studies, and one for "MYOCD OR myocardin" returned two unrelated trials ([API query](https://clinicaltrials.gov/api/v2/studies?query.cond=megabladder+OR+megacystis)). Pharmacogenomic data are not available. Management is extrapolated from LUTO and PBS.

| Intervention | Evidence (population) | Term |
|---|---|---|
| Vesicoamniotic shunt | ERKNet: "should be offered in selected instances" (LUTO, [PMID 35136187](https://pubmed.ncbi.nlm.nih.gov/35136187/)). PLUTO trial: 28-day survival RR 1.88 (95% CI 0.71–4.96), with a "very low" chance of surviving with normal renal function ([PMID 23953766](https://pubmed.ncbi.nlm.nih.gov/23953766/)) | No suitable NCIT term found |
| Serial amnioinfusion | Used in one *MYOCD* deletion case; postnatal course unknown ([PMC11808838](https://pmc.ncbi.nlm.nih.gov/articles/PMC11808838/)) | Not looked up |
| Clean intermittent catheterization | Used in 35.9% (PBS, [PMID 41719823](https://pubmed.ncbi.nlm.nih.gov/41719823/)) | NCIT:C38045 (Catheterization) |
| Vesicostomy | Used in 23.4% (PBS, same series) | NCIT:C15218 (Cystostomy), nearest term |
| Kidney transplant | One *MYOCD* survivor. In PBS, 10-year graft survival was 69.8% vs 75.4% in controls, HR 1.08 (95% CI 0.69–1.69) ([PMID 42956902](https://pubmed.ncbi.nlm.nih.gov/42956902/)) | NCIT:C15265 (Kidney Transplantation) |
| Multidisciplinary supportive care | "PBS requires lifelong, multidisciplinary care" ([PMID 41719823](https://pubmed.ncbi.nlm.nih.gov/41719823/)) | NCIT:C15747 (Supportive Care) |

**Interpretation.** Shunting bypasses poor bladder emptying but would not correct absent detrusor muscle. Whether *MYOCD* fetuses benefit as much as those with urethral valves has not been studied. This is my inference.

---

## 13. Prevention

- **Primary prevention:** no environmental or behavioural measure is known. Immunization is not applicable.
- **Reproductive options:** a known familial variant makes prenatal diagnosis possible. In Li families III and IV, later pregnancies tested variant-negative and were normal. Preimplantation testing is a logical extension, but no report was found. NCIT:C52009 (Amniocentesis).
- **Genetic counselling:** NCIT:C15240 (Genetic Counseling). Suggested points, derived from the evidence above:
  - Each child of a heterozygous carrier has a 50% chance of inheriting the variant (standard autosomal dominant risk).
  - Risk of serious disease falls mainly on sons.
  - A healthy parent of either sex can be a carrier.
  - Severity cannot be predicted reliably from the variant.
- **Secondary prevention:** early targeted ultrasound in at-risk pregnancies is reasonable, but no protocol was found.
- **Tertiary prevention:** renal, bladder and, where relevant, cardiac follow-up, extrapolated from PBS and the biallelic case.

---

## 14. Other Species / Natural Disease

- **Natural disease:** no naturally occurring *MYOCD* disease in animals was identified. The OMIA search tool did not run successfully, so this is a gap and not a confirmed negative.
- **Orthologues:** mouse *Myocd*, NCBI Gene 214384, NCBITaxon:10090 (Mus musculus); rat *Myocd*, 246297, NCBITaxon:10116 (Rattus norvegicus); zebrafish *myocd*, 100331725, NCBITaxon:7955 (Danio rerio) ([NCBI Gene](https://www.ncbi.nlm.nih.gov/gene/?term=myocd%5Bsym%5D)).
- **Conservation:** the bladder requirement for myocardin is shared by humans and mice ([PMID 31513549](https://pubmed.ncbi.nlm.nih.gov/31513549/)). Identical bladder splice variants have also been observed in humans ([PMID 19539331](https://pubmed.ncbi.nlm.nih.gov/19539331/)).
- **Transmission:** not applicable; this is a genetic disorder.

---

## 15. Model Organisms

| Model | Key phenotype | Relevance and limits | Source |
|---|---|---|---|
| *Myocd*^ΔLZ/–^ (in-frame leucine zipper deletion over null) | Survives to birth; grossly dilated bladder with little or no smooth muscle | Closest engineered match; needs two altered alleles | [PMC6877301](https://pmc.ncbi.nlm.nih.gov/articles/PMC6877301/) |
| *Myocd*^mgb/–^ | Megabladder and patent ductus arteriosus | Models dosage and biallelic disease | [PMC6877301](https://pmc.ncbi.nlm.nih.gov/articles/PMC6877301/) |
| *mgb/mgb* (transgene insertion about 500 kb upstream of *Myocd*) | In-utero megabladder, hydroureteronephrosis, renal failure; males more severe | Best-studied renal model, but a regulatory lesion that also carries extra chromosome 16 copies | [PMID 17202422](https://pubmed.ncbi.nlm.nih.gov/17202422/); [PMC6877301](https://pmc.ncbi.nlm.nih.gov/articles/PMC6877301/) |
| *Myocd*^–/–^ | Embryos "die by embryonic day 10.5" | Too early to study the bladder | [PMID 12867591](https://pubmed.ncbi.nlm.nih.gov/12867591/) |
| Neural crest knockout | Death before postnatal day 3 from patent ductus arteriosus | Explains the ductal phenotype | [PMID 18188448](https://pubmed.ncbi.nlm.nih.gov/18188448/) |
| Inducible smooth muscle knockout | "remarkable dilation of the stomach, small intestine, bladder, and ureters"; arterial aneurysm and dissection | Shows a postnatal maintenance role | [PMID 25805819](https://pubmed.ncbi.nlm.nih.gov/25805819/) |
| Cardiomyocyte knockout | Dilated cardiomyopathy | Supports the cardiac branch | [PMID 19850880](https://pubmed.ncbi.nlm.nih.gov/19850880/) |
| Cell reporter and expression assays | Reduced activation by patient variants | Useful for classifying variants | [PMC6877301](https://pmc.ncbi.nlm.nih.gov/articles/PMC6877301/) |

**Main limitation.** Human males are affected by one LoF allele, whereas the mouse megabladder models need a larger reduction in *Myocd*. The mouse therefore reproduces the bladder pathology better than the human inheritance pattern.

**Applications**
- **Urinary diversion:** vesicostomy has been used as a "surgical rescue" in *mgb* mice ([PMID 20736884](https://pubmed.ncbi.nlm.nih.gov/20736884/)).
- **Infection and stasis:** "Mgb-/- mice develop spontaneous bacteriuria (42%) and struvite bladder stones (31%) by 8 weeks" ([PMID 26401845](https://pubmed.ncbi.nlm.nih.gov/26401845/)).

No patient iPSC or organoid model was found.

---

## Priority Knowledge Gaps

1. The cause of male-predominant penetrance.
2. Penetrance in heterozygous males, estimated without ascertainment bias.
3. Cardiovascular risk in heterozygous carriers. Some had normal heart imaging, but no systematic long-term evaluation was found.
4. Whether fetal intervention helps *MYOCD*-positive fetuses.
5. A published ClinGen expert curation.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 67 |
| Resolved | 57 |
| Unresolved (possible confabulation) | 10 |
| Unverifiable | 0 |
| Quoted claims checked | 16 |
| Quoted claims found in source | 16 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 57 |
| On topic | 20 |
| Off topic | 1 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1172/JCI33304` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1002/pd.6425` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1016/j.ejmg.2017.11.008` (1 mention) - Identifier did not resolve to a record
- `DOI:10.3389/fped.2025.1534192` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1038/s41588-024-01669-y` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1371/journal.pone.0139077` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1152/ajprenal.00173.2018` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1002/jcp.24333` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1016/j.lfs.2026.124394` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1016/j.lfs.2023.121470` (1 mention) - Identifier did not resolve to a record

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:42956902` (3 mentions) - Kidney Transplant Outcomes in Prune Belly Syndrome: A Retrospective Analysis of United Network for Organ Sharing Data.
  - shared terms: male, congenital

Weighed against this report's own most characteristic terms: `myocd`, `disease`, `bladder`, `variant`, `renal`, `muscle`, `found`, `megabladder`, `gene`, `fetal`, `smooth`, `male`, `family`, `myocardin`, `mouse`, `biallelic`, `congenital`, `abstract`, `cardiac`, `urinary`.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 72 |
| Resolved | 63 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 7 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 53 |
| Terms named correctly | 53 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:618719` (4 mentions)
- `DOID:0112014` (1 mention)

63 of 72 terms resolved to a current term; the rest could not be looked up either way.