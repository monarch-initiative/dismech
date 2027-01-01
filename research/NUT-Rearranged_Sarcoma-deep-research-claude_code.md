---
provider: claude_code
model: claude-haiku-4-5-20251001, claude-opus-5[1m]
cached: false
start_time: '2026-12-29T21:48:11.845537'
end_time: '2026-12-29T22:09:20.699906'
duration_seconds: 1268.85
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: NUT-Rearranged Sarcoma
  mondo_id: ''
  category: Cancer
  causal_genes: not recorded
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
  - claude-haiku-4-5-20251001
  - claude-opus-5[1m]
  web_search_requests: 5
  num_turns: 92
  total_cost_usd: 6.824043000000003
  session_id: 635e8ee7-4b96-42ab-afd4-cf0830ca5278
  stop_reason: end_turn
  permission_denials: 1
  denied_tools:
  - Bash
  tool_calls: 91
  retrieval_calls: 90
  assistant_text_blocks: 5
citation_count: 54
reference_validation:
  total_references: 68
  verified: 68
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 86
  quotes_valid: 55
  quotes_unsupported: 31
  unsupported_quote_references:
  - PMID:42771852
  - PMC:PMC8628659
  - PMID:37119804
  - DOI:10.1093/genetics/iyad083
  - PMID:37082775
  - DOI:10.1111/cts.13535
  - PMID:37442637
  - PMID:36690674
  - DOI:10.1038/s41467-023-36063-5
  - PMID:26220994
  - DOI:10.1101/gad.267583.115
  - PMID:32243828
  - PMID:40517816
  - PMID:42292444
  - PMID:40070529
  - PMID:40819508
  - PMID:30552129
  - PMID:38946048
  - PMID:39921028
  - PMID:40965047
  - PMID:39985394
  relevance_assessed: 68
  on_topic: 46
  off_topic: 1
  off_topic_references:
  - PMID:33574760
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 44
  verified: 33
  not_found: 0
  obsolete: 0
  unverifiable: 11
  confabulation_rate: 0.0
  labels_checked: 32
  labels_matching: 32
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** NUT-Rearranged Sarcoma
- **MONDO ID:**  (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** not recorded
- **Category:** Cancer

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **NUT-Rearranged Sarcoma** covering all of the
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

I'll research this systematically. Let me start by loading the search tools.

I'll research NUT-rearranged sarcoma systematically, starting with identifiers and the core literature.

Let me try NCBI E-utilities for reliable PubMed access.

Europe PMC works well for verbatim abstracts. Let me gather the core literature in parallel.

# NUT-Rearranged Sarcoma — Comprehensive Disease Research Report

**Prepared:** 29 December 2026 · **Target entity:** NUT-rearranged sarcoma (NUTM1-rearranged sarcoma) · **Category:** Cancer (malignant mesenchymal neoplasm)

---

## Scope and Interpretation (read first)

No MONDO identifier or causal gene was supplied in the template. Based on retrieval in this session, the disease is defined by somatic rearrangement of **NUTM1** (`HGNC:29919 (NUTM1)`; NUT midline carcinoma family member 1; previous symbol C15orf55; aliases NUT, FAM22H; locus 15q14; Entrez Gene 256646; Ensembl ENSG00000184507; OMIM 608963; UniProt Q86Y26) — confirmed via the HGNC REST API (https://rest.genenames.org/fetch/symbol/NUTM1) and NCBI Gene eSummary for GeneID 256646. A minority of cases instead involve the paralogues **NUTM2A** (`HGNC:23438 (NUTM2A)`), **NUTM2B** (`HGNC:23445 (NUTM2B)`) or NUTM2G, which is why the 2026 WHO name uses "NUT-rearranged" rather than "NUTM1-rearranged" ([PMID 39921028](https://pubmed.ncbi.nlm.nih.gov/39921028/)).

Three interpretive decisions, stated because they materially shape the report:

1. **Primary entity.** I treat "NUT-rearranged sarcoma" as the **newly recognized WHO 2026 (STB6) entity** under *tumours of uncertain differentiation*, whose fusion partners are predominantly the **MAD/MAX-network transcription factor family** (MXD4, MXI1, MGA, MXD1) ([PMID 42839882](https://pubmed.ncbi.nlm.nih.gov/42839882/); [PMID 40609381](https://pubmed.ncbi.nlm.nih.gov/40609381/)).
2. **CIC::NUTM1 sarcoma is covered but flagged as a separate entity.** Tumours with CIC::NUTM1 fusions are classified as a molecular variant of **CIC-rearranged sarcoma** (`MONDO:0956989 (CIC-rearranged sarcoma)`), not of NUT-rearranged sarcoma, despite also being NUT-positive. They are included below with explicit labelling because the literature frequently pools them ([PMID 42693277](https://pubmed.ncbi.nlm.nih.gov/42693277/); [PMID 40070529](https://pubmed.ncbi.nlm.nih.gov/40070529/)).
3. **NUT carcinoma is used only for contrast.** `MONDO:0005563 (nut midline carcinoma)` is a distinct, epithelial/squamous entity driven chiefly by BRD4/BRD3/NSD3 fusions. Where NUT carcinoma data are cited (mechanism, BET-inhibitor pharmacology), this is stated explicitly, because extrapolation from carcinoma to sarcoma is **not** supported for therapy.

**Retrieval limitations:** omim.org and pathologyoutlines.com returned HTTP 403/429 to direct fetch in this session; where I report content from Pathology Outlines it reached me only via search-engine extraction and is labelled as such. Several sections (protective factors, gene–environment interaction, QoL instruments, veterinary disease, carrier frequency) returned **no retrievable data** and are marked as such rather than filled from memory.

---

## 1. Disease Information

### Overview

NUT-rearranged sarcoma is an **aggressive malignant mesenchymal neoplasm of uncertain differentiation** defined by gene fusions involving a NUT-family gene, most commonly NUTM1 at 15q14. The 2026 WHO Classification of Tumours of Soft Tissue and Bone, 6th edition (STB6), includes it for the first time as a named entity, defining it verbatim as:

> "NUT-rearranged sarcoma is an aggressive malignant mesenchymal neoplasm characterized by heterogeneous morphology … and gene fusions involving *NUTM1*."
> — STB6 summary, [PMID 42839882](https://pubmed.ncbi.nlm.nih.gov/42839882/) / [PMC13742349](https://pmc.ncbi.nlm.nih.gov/articles/PMC13742349/)

The STB6 key-features table characterizes it as:

> "NUT-rearranged sarcoma | Malignant | Uncertain differentiation | NUT family (mainly *NUTM1*) rearrangement (various partners) | Heterogeneous: pure or mixed population of round-epithelioid-spindle cells with monomorphic nuclei; arranged in sheets, nests or fascicles; variable collagenous-myxoid stroma, NUT positive | Highly aggressive"
> — [PMC13742349](https://pmc.ncbi.nlm.nih.gov/articles/PMC13742349/)

The 2025 *Seminars in Diagnostic Pathology* review summarizes the entity concept:

> "NUT-rearranged sarcoma is an emerging group of soft tissue sarcomas defined by NUT rearrangement. It is distinct from NUT carcinoma. These sarcomas show a predilection for somatic soft tissue, the thoracic region, the gastrointestinal tract, and body cavities, and affect a wide age range. Histologically, they display one or multiple growth patterns within the tumor, including fibrosarcomatous, round cell, epithelioid/rhabdoid, and hyalinized/nested patterns. Tumor cells invariably express NUT (with the exception of tumors harboring NUTM2) and may have aberrant expression of other markers. Molecularly, NUT-rearranged sarcoma typically involves genes in the MAD transcription family. … While BET inhibitors are effective in NUT carcinoma, they may not be effective in NUT-rearranged sarcoma."
> — Seminars in Diagnostic Pathology 2025, [PMID 40609381](https://pubmed.ncbi.nlm.nih.gov/40609381/), DOI 10.1016/j.semdp.2025.150941

### Key identifiers

| Resource | Identifier | Status |
|---|---|---|
| MONDO | **No dedicated term exists** | Nearest broader class is `MONDO:0005089 (sarcoma)`. Verified via EBI OLS4 query of the `mondo` ontology (29 Dec 2026): a search for "NUT carcinoma" returns only `MONDO:0005563 (nut midline carcinoma)`; no sarcoma-specific NUT term is returned. A curation request is open at monarch-initiative/dismech issue #19565. |
| Related MONDO | `MONDO:0005563 (nut midline carcinoma)` | Distinct carcinoma entity, not this disease |
| Related MONDO | `MONDO:0956989 (CIC-rearranged sarcoma)` | Parent class for the CIC::NUTM1 variant |
| Causal gene | `HGNC:29919 (NUTM1)` | 15q14; Entrez 256646; Ensembl ENSG00000184507 |
| Gene OMIM | 608963 (NUTM1 gene entry) | From HGNC cross-reference; omim.org itself returned HTTP 403 in this session |
| Disease OMIM | **None retrievable** | No OMIM phenotype MIM for the sarcoma entity was identified |
| Orphanet | **Not retrieved** | No Orphanet ORPHAcode for the sarcoma entity was found in this session |
| ICD-O | Reported as **8800/3** (sarcoma, NOS) | From Pathology Outlines content surfaced via search; the STB6 text I retrieved does **not** state an ICD-O code for this entity, so treat as unverified |
| ICD-11 | **Not retrieved** | No dedicated ICD-11 code identified |
| WHO classification | STB6 (2026), soft tissue chapter, *tumours of uncertain differentiation* | [PMID 42839882](https://pubmed.ncbi.nlm.nih.gov/42839882/) |

### Synonyms and alternative names

- **NUT-rearranged sarcoma** (WHO 2026 preferred term)
- **NUTM1-rearranged sarcoma** (predominant literature term, 2019–2025)
- **MAD::NUT fusion sarcoma** — proposed class name encompassing NUTM1, NUTM2A and NUTM2G fusions ([PMID 39921028](https://pubmed.ncbi.nlm.nih.gov/39921028/))
- **NUT sarcoma** ([PMID 40070529](https://pubmed.ncbi.nlm.nih.gov/40070529/))
- Site-qualified variants in the literature: *NUTM1-rearranged colorectal sarcoma* ([PMID 33714983](https://pubmed.ncbi.nlm.nih.gov/33714983/)); *NUTM1/NUTM2B-rearranged intra-abdominal sarcoma* ([PMID 40517816](https://pubmed.ncbi.nlm.nih.gov/40517816/)); *MGA::NUTM1 fusion sarcoma* ([PMID 37442637](https://pubmed.ncbi.nlm.nih.gov/37442637/))

### Source of information

All data in this report derive from **aggregated disease-level resources**: published case series, single-institution cohorts, pooled literature reviews, ontology APIs, and gene/protein databases. **No EHR-derived or registry-derived individual-patient datasets exist for this entity.** The 2025 comprehensive review explicitly "advocates for the establishment of a NUT sarcoma registry" ([PMID 40070529](https://pubmed.ncbi.nlm.nih.gov/40070529/)), confirming that no such registry exists. (By contrast, NUT *carcinoma* has the NMC Registry, www.NMCRegistry.org — [PMID 30362654](https://pubmed.ncbi.nlm.nih.gov/30362654/).)

---

## 2. Etiology

### Disease causal factors

The disease is caused by a **somatic, clonal, balanced-type chromosomal rearrangement** that juxtaposes a partner gene to NUTM1 (or NUTM2A/NUTM2B/NUTM2G), producing an in-frame chimeric transcription-regulatory oncoprotein. This is a **single-driver, fusion-defined malignancy**: whole-genome sequencing of two MGA-NUTM1 spindle cell sarcomas found the fusion "in the absence of other significant somatic mutations" ([PMID 30552129](https://pubmed.ncbi.nlm.nih.gov/30552129/), Diolaiti et al., *Cold Spring Harb Mol Case Stud* 2018, DOI 10.1101/mcs.a003194).

Evidence type: human tumour genomics (WGS, RNA-seq, FISH); supported by zebrafish functional modelling for the CIC::NUTM1 variant ([PMID 41575738](https://pubmed.ncbi.nlm.nih.gov/41575738/)).

### Risk factors

**Genetic risk factors.** None identified. There is:
- **No reported germline predisposition** to NUT-rearranged sarcoma in any retrieved source.
- **No reported familial clustering**, no susceptibility loci, no GWAS data. (I searched Europe PMC for NUTM1 + sarcoma across all years; no germline or heritability study was returned.)
- **No established modifier genes.** One case report described co-occurring somatic TP53, CCND2 and PIK3CD alterations in an aggressive MGA::NUTM1 sarcoma, with the authors hypothesizing "that aggressive cases harbor second-hit tumor suppressor mutations" ([PMID 42771852](https://pubmed.ncbi.nlm.nih.gov/42771852/), *Am J Clin Pathol* 2026). This is a single-case hypothesis, not an established modifier.
- One CIC::NUTM1 CNS case carried a concurrent **PMS2 frameshift** mutation ([PMID 40255429](https://pubmed.ncbi.nlm.nih.gov/40255429/), *Front Oncol* 2025); causal significance unknown.

**Environmental risk factors.** None identified. For the closely related NUT carcinoma, the review literature states plainly that "no predisposing factors have been identified" ([PMC8628659](https://pmc.ncbi.nlm.nih.gov/articles/PMC8628659/)). No retrieved source links NUT-rearranged sarcoma to tobacco, alcohol, radiation, occupational exposure, infection, or diet. Demographic associations that do exist:
- **Sex:** a marked female predominance in the MAD::NUT intra-abdominal/peritoneal group — 10 of 11 patients female ([PMID 39921028](https://pubmed.ncbi.nlm.nih.gov/39921028/)); 5 of 5 female in the intra-abdominal ESR1-overexpressing series ([PMID 40517816](https://pubmed.ncbi.nlm.nih.gov/40517816/)); 4 of 5 female in the colorectal series ([PMID 33714983](https://pubmed.ncbi.nlm.nih.gov/33714983/)); 6 of 8 female in the AJSP series ([PMID 38946048](https://pubmed.ncbi.nlm.nih.gov/38946048/)). Across all 63 pooled cases, however, the sex ratio is near unity (M:F 1:1.03 — [PMID 40070529](https://pubmed.ncbi.nlm.nih.gov/40070529/)), implying the female excess is subtype- and site-specific rather than disease-wide.
- **Age:** wide range (1–67 years in the MAD::NUT series), with median around 40–51 years for MAD-family sarcomas, versus median 8 years for the CIC::NUTM1 variant.

### Protective factors

**No data.** No genetic protective variants, no dietary, lifestyle or exposure-based protective factors have been reported for this disease. Searches of the retrieved literature returned nothing on this topic. Given a single somatic driver event of unknown cause, protective-factor research has not been attempted.

### Gene–environment interactions

**No data.** No GxE study for NUTM1-rearranged neoplasia was retrieved. One mechanistic observation is relevant and worth recording, though it concerns **cell state rather than environment**: in a human stem cell model, BRD4-NUT megadomains formed at "dissimilar patterns when comparing cells in the pluripotent state with the same cell line following induction along a mesodermal lineage," leading the authors to conclude that "initial cell state [is] the critical factor in the locations of BRD4-NUT megadomains" ([PMID 37119804](https://pubmed.ncbi.nlm.nih.gov/37119804/), *Genetics* 2023, DOI 10.1093/genetics/iyad083). This provides the most plausible explanation for why the *same* gene family produces carcinoma in one context and sarcoma in another — the cell of origin, not an exposure, determines phenotype.

---

## 3. Phenotypes

This is a solid tumour; "phenotypes" are mass-effect, site-specific and metastatic manifestations rather than a syndromic constellation. **No HPO annotation set exists for this disease**; the terms below are my suggestions, each looked up in HPO via the EBI OLS4 API.

### Clinical signs and symptoms

| Phenotype | HPO term | Onset | Severity | Progression | Frequency | Evidence |
|---|---|---|---|---|---|---|
| Sarcoma (the neoplasm itself) | `HP:0100242 (Sarcoma)` | Adult (MAD-family); childhood (CIC::NUTM1) | Severe | Rapidly progressive | 100% (definitional) | [PMID 42839882](https://pubmed.ncbi.nlm.nih.gov/42839882/) |
| Abdominal/pelvic mass | `HP:0031500 (Abdominal mass)` | Adult | Moderate–severe | Progressive | Common — colon, abdomen, jejunum, mesentery in 5/8 cases | [PMID 38946048](https://pubmed.ncbi.nlm.nih.gov/38946048/); [PMID 40287277](https://pubmed.ncbi.nlm.nih.gov/40287277/) |
| Abdominal pain | `HP:0002027 (Abdominal pain)` | Adult | Moderate | Progressive | Reported as presenting symptom | [PMID 35441831](https://pubmed.ncbi.nlm.nih.gov/35441831/) ("A 48-year-old female presented with progressive abdominal pain") |
| Metastasis at presentation | — (no HPO term retrieved) | At diagnosis | Severe | Progressive | **6/8 (75%)** in AJSP series; **4/5 (80%)** in colorectal series; **8/11 (73%)** multifocal in MAD::NUT series | [PMID 38946048](https://pubmed.ncbi.nlm.nih.gov/38946048/); [PMID 33714983](https://pubmed.ncbi.nlm.nih.gov/33714983/); [PMID 39921028](https://pubmed.ncbi.nlm.nih.gov/39921028/) |
| Pleural effusion (malignant) | `HP:0002202 (Pleural effusion)` | At progression | Moderate–severe | Progressive | Documented in a disseminated MXI1::NUTM1 case | [PMID 35441831](https://pubmed.ncbi.nlm.nih.gov/35441831/) |
| Peritoneal dissemination / ascites | `HP:0001541 (Ascites)` | Variable | Severe | Progressive | **6/11 (55%)** had disseminated peritoneal tumours | [PMID 39921028](https://pubmed.ncbi.nlm.nih.gov/39921028/) |
| Respiratory symptoms / lung masses | — (see UBERON below) | Adult | Moderate | Progressive | Pulmonary primaries documented | [PMID 40819508](https://pubmed.ncbi.nlm.nih.gov/40819508/); [PMID 41001035](https://pubmed.ncbi.nlm.nih.gov/41001035/) |
| Abnormal uterine bleeding | — | Postmenopausal | Moderate | Progressive | Reported in a NUTM1-rearranged uterine tumour | [PMID 41590214](https://pubmed.ncbi.nlm.nih.gov/41590214/) |

Plausible but **not specifically documented** in the retrieved NUT-sarcoma literature (listed for completeness, do not annotate as observed): `HP:0005214 (Intestinal obstruction)`, `HP:0002239 (Gastrointestinal hemorrhage)`, `HP:0001824 (Weight loss)`.

### Laboratory and imaging abnormalities

- **18F-FDG PET/CT:** a pulmonary NUTM1-rearranged sarcoma showed "a size of 8.6×6.7 cm, an SUVmax of 17.6 and a Ki of 0.0668 ml/g/min" on combined dynamic and static imaging ([PMID 41001035](https://pubmed.ncbi.nlm.nih.gov/41001035/), *Front Oncol* 2025). High FDG avidity is expected but is non-specific.
- **No disease-specific serum biomarker, enzyme assay, or circulating analyte has been described.** No LOINC-codable disease-specific test exists.

### Behavioural phenotypes

**Not applicable.** No behavioural or neuropsychiatric phenotype is associated with this disease. (CNS-located CIC::NUTM1 tumours may cause focal neurological deficits by mass effect — [PMID 40255429](https://pubmed.ncbi.nlm.nih.gov/40255429/) — but these are not disease-intrinsic behavioural phenotypes.)

### Quality of life impact

**No data.** No EQ-5D, SF-36, PROMIS or disease-specific QoL instrument has been applied to NUT-rearranged sarcoma in any retrieved publication. Given median survival of 14 months with a majority metastatic at presentation ([PMID 40070529](https://pubmed.ncbi.nlm.nih.gov/40070529/)), QoL burden is inferentially high but formally unmeasured. This is a genuine evidence gap, not an omission.

---

## 4. Genetic / Molecular Information

### Causal genes

**NUTM1** — `HGNC:29919 (NUTM1)`, "NUT midline carcinoma family member 1"; chromosome 15q14; genomic coordinates chr15:34,343,314–34,357,734 on NC_000015.10 (GRCh38); 8 exons; RefSeq NM_175741; UniProt Q86Y26 (1,132 aa). (HGNC REST API; NCBI Gene eSummary GeneID 256646.)

**Normal NUTM1 function.** UniProt Q86Y26 records tissue specificity as "Specifically expressed in testis" and function as "Plays a role in the regulation of proliferation. Regulates TERT expression by modulating SP1 binding to TERT promoter binding sites." The 2023 pediatric review adds that the naïve NUTM1 protein "is mostly restricted to the germ cells of the testis and is related to spermatogenesis," while noting that "[m]any questions about both the function of the naïve NUTM1 protein … and the oncogenic mechanisms of the various NUTM1 fusions … are still unanswered" ([PMID 37082775](https://pubmed.ncbi.nlm.nih.gov/37082775/), *Clin Transl Sci* 2023, DOI 10.1111/cts.13535). This testis-restricted expression is the basis for NUT immunohistochemistry's near-perfect specificity in somatic tissue.

**Paralogues used as fusion 3′ partners:** `HGNC:23438 (NUTM2A)`, `HGNC:23445 (NUTM2B)`, and NUTM2G ([PMID 39921028](https://pubmed.ncbi.nlm.nih.gov/39921028/); [PMID 40517816](https://pubmed.ncbi.nlm.nih.gov/40517816/)).

### Fusion partners (5′ partners) and their normal function

The defining feature of the sarcoma group — as opposed to NUT carcinoma — is that the 5′ partner is a **MAX-network transcriptional repressor**, i.e. a physiological MYC antagonist, rather than a bromodomain reader.

| Partner | HGNC | UniProt | Normal function (UniProt, verbatim) | Sarcoma association |
|---|---|---|---|---|
| **MXD4** | `HGNC:13906 (MXD4)` | Q14582 | "Transcriptional repressor. Binds with MAX to form a sequence-specific DNA-binding protein complex which recognizes the core sequence 5'-CAC[GA]TG-3'. Antagonizes MYC transcriptional activity by competing for MAX and suppresses MYC dependent cell transformation" | Colorectal, intra-abdominal, penile |
| **MXI1** | `HGNC:7534 (MXI1)` | P50539 | "Transcriptional repressor. MXI1 binds with MAX to form a sequence-specific DNA-binding protein complex which recognizes the core sequence 5'-CAC[GA]TG-3'. MXI1 thus antagonizes MYC transcriptional activity by competing for MAX" | Intra-abdominal, gastro-oesophageal |
| **MGA** | `HGNC:14010 (MGA)` | Q8IWI9 (3,065 aa) | "Functions as a dual-specificity transcription factor, regulating the expression of both MAX-network and T-box family target genes… Suppresses transcriptional activation by MYC and inhibits MYC-dependent cell transformation. Function activated by heterodimerization with MAX." | Soft tissue, chest wall, pelvis, lung, mesentery, dura |
| **MXD1** | `HGNC:6761 (MXD1)` | — | MAX-network repressor | Bladder |
| **CIC** | `HGNC:14214 (CIC)` | — | Capicua transcriptional repressor (HMG-box) | CIC-rearranged sarcoma variant (separate entity) |
| **BRD4** | `HGNC:13575 (BRD4)` | — | BET bromodomain reader | Predominantly carcinoma; rare sarcoma/renal |
| **BRD3** | `HGNC:1104 (BRD3)` | — | BET bromodomain reader | Predominantly carcinoma |
| **NSD3** | `HGNC:12767 (NSD3)` | — | Histone methyltransferase | Predominantly carcinoma |
| **MBNL2** | — (not looked up) | — | — | Single pulmonary spindle cell sarcoma, [PMID 40819508](https://pubmed.ncbi.nlm.nih.gov/40819508/) |

### Distribution of fusion partners in NUT sarcoma

The largest pooled analysis (63 cases) reports:

> "The most prevalent *NUT* partner genes were the *MAD* family in 52% of patients (33 of 63 patients, including *MGA* [*n* = 12], *MXD4* [*n* = 12], *MXD1* [*n* = 2], and *MXI1* [*n* = 7]), *CIC* in 30% of patients (*n* = 19), and bromodomain (BRD) proteins in 8% of patients (*n* = 5 patients total, including *BRD4* [*n* = 4] and *BRD3* [*n* = 1])."
> — Torrado et al., *J Immunother Precis Oncol* 2025, [PMID 40070529](https://pubmed.ncbi.nlm.nih.gov/40070529/), DOI 10.36401/jipo-24-28

This inverts the NUT **carcinoma** distribution, where BRD4 accounts for 78% and BRD3 15% ([PMID 32328562](https://pubmed.ncbi.nlm.nih.gov/32328562/)) — the single most useful molecular discriminator between the two diseases.

### Breakpoint architecture (specific nomenclature)

- **MXD4::NUTM1** (colorectal): "breakpoints: MXD4 exon 5, NUTM1 exons 2 or 3" ([PMID 33714983](https://pubmed.ncbi.nlm.nih.gov/33714983/))
- **MGA::NUTM1**: "MGA exons 21–22 and NUTM1 exon 3" ([PMID 37442637](https://pubmed.ncbi.nlm.nih.gov/37442637/)); an earlier WGS study found the fusion protein "predicted to retain nearly the entire protein sequence of both MGA (exons 1-22) and NUTM1 (exons 3-8)" ([PMID 30552129](https://pubmed.ncbi.nlm.nih.gov/30552129/))
- **CIC::NUTM1**: "CIC exons 16-18 and NUTM1 exons 5-6" ([PMID 42693277](https://pubmed.ncbi.nlm.nih.gov/42693277/))
- **MBNL2::NUTM1**: "in-frame fusion between MBNL2 (exon 7) and NUTM1 (exon 3)" ([PMID 40819508](https://pubmed.ncbi.nlm.nih.gov/40819508/))

The consistent retention of **NUTM1 exons 2/3 through 8** means the fusion preserves the NUT transactivation domains that bind p300 — the functional core of the oncoprotein (see §6).

### Variant classification, origin and population frequency

| Attribute | Status |
|---|---|
| **Somatic vs germline** | **Exclusively somatic.** No germline NUTM1 rearrangement has been reported in any retrieved source. |
| **Variant type/class** | **Structural variant** — balanced-type reciprocal chromosomal translocation / complex rearrangement producing an in-frame fusion transcript. Not an SNV/indel class. |
| **ACMG/AMP classification** | **Not applicable.** ACMG/AMP germline criteria do not apply. Under the AMP/ASCO/CAP somatic framework these fusions are Tier I (diagnostic, entity-defining); no ClinVar germline classification exists. |
| **Allele frequency (gnomAD, 1000G, TOPMed)** | **Not applicable / zero.** Somatic fusions do not appear in germline population databases. |
| **Functional consequence** | **Gain of function / neomorphic.** The chimera acquires a function neither parent protein has (see §6). Simultaneously, one allele of a MYC-antagonist tumour suppressor (MXD4/MXI1/MGA) is disrupted — a possible concurrent loss-of-function contribution, though this has **not been experimentally demonstrated** in sarcoma models. |

Supporting quote on neomorphic/distinct function: "CIC::NUTM1 drives a transcriptional program distinct from that of CIC::DUX4 because of a C-terminal NUTM1 functional domain" ([PMID 41575738](https://pubmed.ncbi.nlm.nih.gov/41575738/), *Mol Cancer Res* 2026, zebrafish + structure-function).

### Modifier genes

No validated modifiers. Co-occurring somatic alterations reported in individual cases only: TP53, CCND2, PIK3CD ([PMID 42771852](https://pubmed.ncbi.nlm.nih.gov/42771852/)); PMS2 ([PMID 40255429](https://pubmed.ncbi.nlm.nih.gov/40255429/)). Notably, two MGA-NUTM1 sarcomas analysed by WGS had the fusion "in the absence of other significant somatic mutations" ([PMID 30552129](https://pubmed.ncbi.nlm.nih.gov/30552129/)), consistent with a genomically quiet, fusion-driven tumour.

### Epigenetic information

This is a **primarily epigenetic disease**, and the epigenome is also diagnostically informative:

- **DNA methylation profiling separates the sarcoma from NUT carcinoma.** In the AJSP series: "DNA-based methylation profiling performed in 2 cases revealed distinct methylation cluster differing from those of NUT carcinoma and undifferentiated small round cell and spindle cell sarcomas" ([PMID 38946048](https://pubmed.ncbi.nlm.nih.gov/38946048/)).
- **Transcriptomic clustering agrees.** "Gene expression profiling demonstrated sarcomas with MXD4/MXI1::NUTM1/NUTM2A/NUTM2G fusions clustered separately from NUT carcinoma" ([PMID 39921028](https://pubmed.ncbi.nlm.nih.gov/39921028/)).
- **Sub-group resolution within the sarcoma family.** "The hierarchical clustering dendrogram displayed a greater separation of NUTM1/NUMT2B intra-abdominal-rearranged sarcomas from NUTM1-rearranged carcinomas and NUTM1-rearranged porocarcinomas, from MGA::NUTM1 sarcomas and NUTM1-rearranged endometrial stromal sarcomas" ([PMID 40517816](https://pubmed.ncbi.nlm.nih.gov/40517816/)).
- **Histone hyperacetylation** is the core lesion — see §6. Relevant GO terms: `GO:0004402 (histone acetyltransferase activity)`, `GO:0006325 (chromatin organization)`.

### Chromosomal abnormalities

A **balanced or near-balanced rearrangement involving 15q14** is the signature event. Specific translocations named for NUT carcinoma (and thus for contrast only) in UniProt Q86Y26's disease annotation are t(15;19)(q14;p13) producing BRD4-NUTM1 and t(15;9)(q14;q34) producing BRD3-NUTM1. Karyotypes for the MAD-family sarcoma fusions are not consistently reported; detection is by FISH and RNA sequencing rather than conventional cytogenetics. One study found "complex rearrangements resulting in a *MGA-NUTM1* fusion gene" on WGS ([PMID 30552129](https://pubmed.ncbi.nlm.nih.gov/30552129/)), so not all events are simple reciprocal translocations.

---

## 5. Environmental Information

- **Environmental factors:** None identified. No toxicant, radiation, pollutant or occupational exposure has been linked to NUT-rearranged sarcoma in any retrieved source. No CTD or TOXNET association was found.
- **Lifestyle factors:** None identified. No smoking, diet, alcohol or physical-activity association reported.
- **Infectious agents:** **Not applicable.** No pathogen is implicated in NUT-rearranged sarcoma. (Note for disambiguation: one *treatment* study used an oncolytic herpes simplex virus, T-VEC, in NUT **carcinoma** cell lines — [PMID 38793657](https://pubmed.ncbi.nlm.nih.gov/38793657/) — this is a therapeutic agent, not an aetiological agent.)

This section is genuinely empty rather than under-researched: a single somatic fusion of unknown provenance, in an ultra-rare tumour with ~63 reported cases, has not supported epidemiological exposure analysis.

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain

**Important caveat on evidence provenance:** steps 3–7 are demonstrated chiefly in **BRD4-NUT NUT carcinoma** models (cell lines, stem-cell systems, structural biology), and are **inferred by homology** for MAD-family sarcoma fusions, which retain the identical NUT p300-binding region but lack the BET bromodomains. I flag each inferred step explicitly. The chromatin-targeting mechanism (step 2) is the step where carcinoma and sarcoma most plausibly diverge, and it is the least established for sarcoma.

1. **A somatic chromosomal rearrangement at 15q14 fuses a MAX-network repressor gene (MXD4, MXI1, MGA; less often MXD1) to NUTM1 (or NUTM2A/2B/2G)** in a mesenchymal progenitor cell, *leading to* constitutive expression of an in-frame chimeric protein that retains the partner's DNA-binding/dimerization region and NUTM1 exons ~2/3–8. *Demonstrated* in human tumours by WGS, RNA-seq and FISH ([PMID 30552129](https://pubmed.ncbi.nlm.nih.gov/30552129/); [PMID 33714983](https://pubmed.ncbi.nlm.nih.gov/33714983/); [PMID 38946048](https://pubmed.ncbi.nlm.nih.gov/38946048/)).

2. **The partner moiety targets the chimera to chromatin.** *Branch point.* In NUT carcinoma, "chromatin-targeting tandem bromodomains of BRD4" recruit the fusion to acetylated histones ([PMID 34285087](https://pubmed.ncbi.nlm.nih.gov/34285087/)). In MAD-family sarcoma the targeting is instead presumed to occur via **MAX heterodimerization and E-box (5'-CAC[GA]TG-3') DNA binding** — MXD4 and MXI1 "[bind] with MAX to form a sequence-specific DNA-binding protein complex which recognizes the core sequence 5'-CAC[GA]TG-3'" (UniProt Q14582, P50539), and MGA "[b]inds to 5'-AATTTCACACCTAGGTGTGAAATT-3' core sequence and seems to regulate MYC-MAX target genes" (UniProt Q8IWI9). **This step is inferred, not demonstrated**, for the sarcoma fusions; it is the principal mechanistic gap in the field.

3. **The retained NUT moiety recruits and allosterically activates the histone acetyltransferase p300/CBP**, *resulting in* local histone hyperacetylation. *Demonstrated* structurally: "BRD4-NUT contains two transactivation domains (TADs) in NUT that bind to the TAZ2 domain in p300. Our NMR structures reveal that NUT TADs adopt amphipathic helices when bound to the four-helical bundle TAZ2 domain… The TAD/TAZ2 bipartite binding in BRD4-NUT/p300 triggers allosteric activation of p300" ([PMID 36690674](https://pubmed.ncbi.nlm.nih.gov/36690674/), *Nat Commun* 2023, DOI 10.1038/s41467-023-36063-5). Because the NUT TADs lie within the retained exons, this step is **the best-supported shared mechanism** between carcinoma and sarcoma fusions. GO: `GO:0004402 (histone acetyltransferase activity)`.

4. **p300-mediated acetylation of adjacent nucleosomes recruits further fusion protein, establishing a feed-forward loop** that *leads to* propagation of acetylation across megabase-scale chromatin. *Demonstrated*: "These 'megadomains' appear to be the result of aberrant, feed-forward loops of acetylation and binding of acetylated histones that drive transcription of underlying DNA… Megadomains appear to originate from select pre-existing enhancers that progressively broaden but are ultimately delimited by topologically associating domain (TAD) boundaries" ([PMID 26220994](https://pubmed.ncbi.nlm.nih.gov/26220994/), Alekseyenko et al., *Genes Dev* 2015, DOI 10.1101/gad.267583.115). Megadomains number ~100 per genome and "reach up to 2 Mb in size." For MAD-family fusions lacking a bromodomain, the acetyl-reading arm of this loop is **unexplained** and presumably occurs via recruited wild-type BRD4 — *inferred*.

5. **Hyperacetylated megadomains nucleate a phase-separated nuclear condensate** containing transcriptional machinery, *resulting in* aberrant transcription. *Demonstrated*: "The NUT protein forms liquid-like droplets in-vitro that are enhanced by TAZ2 binding… acetylation-driven liquid-like condensation on chromatin that comprise histone H3 lysine 27 and 18 acetylation and transcription proteins BRD4L/S, CDK9, MED1, and RNA polymerase II" ([PMID 36690674](https://pubmed.ncbi.nlm.nih.gov/36690674/)). Independently, hyperacetylation "[impacts] chromosome folding by forming a nuclear subcompartment" ([PMID 32243828](https://pubmed.ncbi.nlm.nih.gov/32243828/), *Mol Cell* 2020). GO: `GO:0006325 (chromatin organization)`.

6. **Megadomains drive sustained transcription of pro-proliferative, anti-differentiation genes — chiefly MYC, and also SOX2 and TP63** — *leading to* a locked undifferentiated state. *Demonstrated* in carcinoma: "the cMYC and TP63 regions are targeted in all NMCs tested and play functional roles in tumor growth" ([PMID 26220994](https://pubmed.ncbi.nlm.nih.gov/26220994/)); "knockdown of *MYC* in NUT carcinoma cell lines induced tumor cell differentiation" and "forced *MYC* expression reversed tumor cell differentiation" ([PMC8628659](https://pmc.ncbi.nlm.nih.gov/articles/PMC8628659/)). *Strongly inferred for sarcoma* with a notable mechanistic irony: the 5′ partners are physiological MYC *antagonists*, so the fusion plausibly converts a MYC brake into a MYC accelerator at MAX-network target loci. **This specific prediction has not been experimentally tested in MAD::NUT sarcoma.**

7. **Blocked differentiation plus unchecked proliferation** *results in* a high-grade, primitive mesenchymal tumour. "These non-kinase fusions are thought to cause epigenetic reprogramming, thereby promoting proliferation, and hindering the differentiation of cancer cells" ([PMID 37082775](https://pubmed.ncbi.nlm.nih.gov/37082775/)). GO: `GO:0030154 (cell differentiation)`.

8. **The tumour grows locally with an infiltrative pattern and disseminates early**, *leading to* the clinical presentation of a rapidly enlarging mass with metastases at diagnosis in 55–80% of patients ([PMID 38946048](https://pubmed.ncbi.nlm.nih.gov/38946048/); [PMID 33714983](https://pubmed.ncbi.nlm.nih.gov/33714983/); [PMID 39921028](https://pubmed.ncbi.nlm.nih.gov/39921028/)). Infiltrative growth was seen in "7/7 assessable tumors" ([PMID 39921028](https://pubmed.ncbi.nlm.nih.gov/39921028/)).

**Branch — therapeutic divergence.** In NUT carcinoma, step 2 depends on the BRD4 bromodomain, which BET inhibitors displace. In MAD-family sarcoma it does not, which is the mechanistic rationale for the field's caution: "as novel fusion partners like MGA and MXD4 may not be susceptible to targeted therapy with bromodomain inhibitors, detecting the NUTM1 rearrangement may not be enough, and identifying the specific fusion partner may become necessary" ([PMID 30723300](https://pubmed.ncbi.nlm.nih.gov/30723300/)). Step 3 (p300 recruitment) is retained in both, which is why p300/CBP HAT inhibition and HDAC inhibition are mechanistically more transferable than BET inhibition.

**Branch — a parallel, oestrogen-driven axis in intra-abdominal tumours.** Intra-abdominal NUTM1/NUTM2B sarcomas show significantly elevated ESR1: "all cases were positive for estrogen receptors… *ESR1* expression was significantly higher in NUTM1/NUMT2B-rearranged intra-abdominal sarcomas" ([PMID 40517816](https://pubmed.ncbi.nlm.nih.gov/40517816/)). Whether this is a downstream megadomain target or a lineage marker of the cell of origin is **unresolved**; it is nevertheless the most concrete therapeutic hypothesis currently available for that subgroup, and it aligns with that subgroup's 100% female sex distribution.

### Mechanism categories (checklist coverage)

- **Molecular pathways:** MYC/MAX/MAD network transcriptional regulation (steps 2, 6); p300/CBP acetyltransferase signalling (step 3); RNA Pol II transcriptional elongation via CDK9/MED1 (step 5); EMT via ALX1/Snail signalling, demonstrated in carcinoma — "resulting ALX1/Snail signaling and epithelial-to-mesenchymal transition" ([PMID 36690674](https://pubmed.ncbi.nlm.nih.gov/36690674/)). No canonical Wnt/MAPK/mTOR/PI3K driver has been implicated. The pathway lesion is **transcriptional/epigenetic, not kinase-signalling** — which is why no kinase inhibitor is a rational targeted agent here.
- **Cellular processes:** blocked differentiation; unchecked proliferation; cell-cycle dysregulation (CDKN1A is a repressed, non-megadomain-associated gene restored by HDAC inhibition — [PMID 34285087](https://pubmed.ncbi.nlm.nih.gov/34285087/)); evasion of apoptosis (A-485 "strongly induced squamous differentiation, cell cycle arrest and apoptosis" — [PMID 32366905](https://pubmed.ncbi.nlm.nih.gov/32366905/)).
- **Protein dysfunction:** neomorphic gain of function by domain fusion; no misfolding or aggregation. The chimera's pathogenicity is entirely interaction-based (p300 TAZ2 engagement) and condensate-forming, not conformational disease.
- **Metabolic changes:** **no data.** No metabolomic or energy-metabolism study of NUT-rearranged sarcoma was retrieved. (An unrelated finding — MXD4 suppressing ACSL4-mediated ferroptosis in lung adenocarcinoma, [PMID 41998662](https://pubmed.ncbi.nlm.nih.gov/41998662/) — concerns wild-type MXD4 and should **not** be annotated to this disease.)
- **Immune system involvement:** no autoimmunity or immunodeficiency. The immune microenvironment of NUT **carcinoma** is characterized as "cold": "PD-L1 was predominantly negative (76.92%), with high expression being uncommon (6.41%)… tumors were uniformly MSS and generally low in TMB" ([PMID 42292444](https://pubmed.ncbi.nlm.nih.gov/42292444/), *Front Immunol* 2026). **No equivalent immune-profiling data exist for the sarcoma.**
- **Tissue damage mechanisms:** destructive infiltrative growth and replacement of normal tissue; tumour necrosis (1/8 in [PMID 38946048](https://pubmed.ncbi.nlm.nih.gov/38946048/); 2/5 in [PMID 33714983](https://pubmed.ncbi.nlm.nih.gov/33714983/); frequent in CIC::NUTM1 — [PMID 42693277](https://pubmed.ncbi.nlm.nih.gov/42693277/)). No fibrosis, oxidative-stress or ischaemia mechanism described.
- **Biochemical abnormalities:** no enzyme deficiency, receptor defect or ion-channel lesion. The biochemical abnormality is **excess, mistargeted lysine acetyltransferase activity**.

### Molecular profiling

- **Transcriptomics:** RNA-seq is both the diagnostic test and the research modality. Expression clustering separates MAD::NUT sarcoma from NUT carcinoma ([PMID 39921028](https://pubmed.ncbi.nlm.nih.gov/39921028/)) and separates intra-abdominal NUTM1/NUTM2B sarcoma from all other neoplasms by UMAP ([PMID 40517816](https://pubmed.ncbi.nlm.nih.gov/40517816/)).
- **Epigenomics:** methylation arrays give a distinct cluster ([PMID 38946048](https://pubmed.ncbi.nlm.nih.gov/38946048/)); ChIP-seq defines megadomains in carcinoma models ([PMID 26220994](https://pubmed.ncbi.nlm.nih.gov/26220994/)).
- **Proteomics / metabolomics / lipidomics / single-cell / spatial transcriptomics:** **no data retrieved for this entity.** No PRIDE, MetaboLights, LIPID MAPS, Human Cell Atlas or spatial dataset specific to NUT-rearranged sarcoma was identified. These are genuine gaps.
- **Functional genomics screens:** no DepMap or CRISPR screen specific to NUT-rearranged sarcoma. A chemical (not genetic) high-throughput screen was performed in NUT carcinoma: "we developed a high-throughput small-molecule screen to identify inhibitors of transcriptional activation by NUT. In this dCAS9-based GFP-reporter assay, the strongest hits were diverse histone deacetylase (HDAC) inhibitors" ([PMID 34285087](https://pubmed.ncbi.nlm.nih.gov/34285087/)).

### Suggested ontology terms for mechanism

- Biological process: `GO:0004402 (histone acetyltransferase activity)` (strictly a molecular function), `GO:0006325 (chromatin organization)`, `GO:0030154 (cell differentiation)`
- Cell type: `CL:0008019 (mesenchymal cell)` — the presumed lineage of origin, though the precise progenitor is **unknown** (the cell of origin is likewise unknown for NUT carcinoma: "The cell of origin is unknown" — [PMID 30362654](https://pubmed.ncbi.nlm.nih.gov/30362654/))

---

## 7. Anatomical Structures Affected

### Organ level — primary sites

NUT-rearranged sarcoma is **not midline-restricted**, unlike NUT carcinoma. WHO STB6 records a "predilection for somatic soft tissue, the thoracic region, the gastrointestinal tract, and body cavities" ([PMID 40609381](https://pubmed.ncbi.nlm.nih.gov/40609381/)).

Documented primary sites, with UBERON terms where retrieved:

| Site | UBERON | Evidence |
|---|---|---|
| Colon (cecum, ascending, descending, sigmoid, ileocecal valve) | `UBERON:0001155 (colon)` | [PMID 33714983](https://pubmed.ncbi.nlm.nih.gov/33714983/) (5 cases); [PMID 38946048](https://pubmed.ncbi.nlm.nih.gov/38946048/) (2 cases); [PMID 40517816](https://pubmed.ncbi.nlm.nih.gov/40517816/) |
| Peritoneum / peritoneal cavity | `UBERON:0002358 (peritoneum)` | [PMID 39921028](https://pubmed.ncbi.nlm.nih.gov/39921028/) — 6/11 disseminated peritoneal tumours |
| Jejunum | `UBERON:0002115 (jejunum)` | [PMID 38946048](https://pubmed.ncbi.nlm.nih.gov/38946048/) |
| Lung | `UBERON:0002048 (lung)` | [PMID 35388715](https://pubmed.ncbi.nlm.nih.gov/35388715/); [PMID 40819508](https://pubmed.ncbi.nlm.nih.gov/40819508/); [PMID 41001035](https://pubmed.ncbi.nlm.nih.gov/41001035/) |
| Oesophagus | `UBERON:0001043 (esophagus)` | [PMID 38946048](https://pubmed.ncbi.nlm.nih.gov/38946048/) |
| Mesentery | `UBERON:0002095 (mesentery)` | [PMID 40287277](https://pubmed.ncbi.nlm.nih.gov/40287277/) |
| Deep somatic soft tissue, chest wall, pelvis | — | [PMID 37442637](https://pubmed.ncbi.nlm.nih.gov/37442637/) |
| Infraorbital region / orbit | — | [PMID 38946048](https://pubmed.ncbi.nlm.nih.gov/38946048/); [PMID 39921028](https://pubmed.ncbi.nlm.nih.gov/39921028/) |
| Genitourinary tract (kidney, bladder, penis) | — | [PMID 35430756](https://pubmed.ncbi.nlm.nih.gov/35430756/) |
| Vesicouterine ligament | — | [PMID 40517816](https://pubmed.ncbi.nlm.nih.gov/40517816/) |
| Pancreas | — | [PMID 40965047](https://pubmed.ncbi.nlm.nih.gov/40965047/) |
| Dura | — | [PMC8628659](https://pmc.ncbi.nlm.nih.gov/articles/PMC8628659/) |
| Paraspinal soft tissue, head/neck soft tissue, meninges, finger *(CIC::NUTM1 variant)* | — | [PMID 42693277](https://pubmed.ncbi.nlm.nih.gov/42693277/) |

### Secondary organ involvement (metastatic sites)

- **Liver** — 4/5 patients in the colorectal series ([PMID 33714983](https://pubmed.ncbi.nlm.nih.gov/33714983/))
- **Lymph nodes** — 3/5 ([PMID 33714983](https://pubmed.ncbi.nlm.nih.gov/33714983/))
- **Peritoneum** — disseminated in 6/11 ([PMID 39921028](https://pubmed.ncbi.nlm.nih.gov/39921028/))
- **Pleura / pleural fluid** ([PMID 35441831](https://pubmed.ncbi.nlm.nih.gov/35441831/)); **pericardium** ([PMID 39921028](https://pubmed.ncbi.nlm.nih.gov/39921028/))
- **Soft tissue** (e.g. midclavicular soft tissue metastasis — [PMID 38595053](https://pubmed.ncbi.nlm.nih.gov/38595053/))
- **Lung, bone** — per Pathology Outlines summary (not directly verified)

### Body systems involved

Digestive, respiratory, musculoskeletal/soft tissue, genitourinary, and serosal/body-cavity compartments. **Not characteristically**: cardiovascular, endocrine, haematopoietic. The nervous system is involved essentially only via the CIC::NUTM1 variant, which "typically localize[s] to the central nervous system (brain/spinal cord)" ([PMID 41575738](https://pubmed.ncbi.nlm.nih.gov/41575738/)).

### Tissue and cell level

- **Tissue type:** connective/mesenchymal tissue. In GI primaries the tumour characteristically arises **in the submucosa**: "the lesions arose in the submucosa, infiltrating into the mucosa and muscularis propria" ([PMID 33714983](https://pubmed.ncbi.nlm.nih.gov/33714983/)) — a diagnostically important localization, since it distinguishes the tumour from mucosa-based colorectal carcinoma.
- **Cell population:** `CL:0008019 (mesenchymal cell)`. The precise progenitor is **unknown**. Note that aberrant keratin expression occurs in a minority (2/8 pancytokeratin-positive — [PMID 38946048](https://pubmed.ncbi.nlm.nih.gov/38946048/); 3/7 keratin-positive — [PMID 39921028](https://pubmed.ncbi.nlm.nih.gov/39921028/)), which does **not** indicate epithelial origin but is a frequent cause of misdiagnosis as carcinoma.

### Subcellular level

The fusion oncoprotein acts in the **nucleus**, on chromatin, where it forms discrete foci/condensates: "BRD4-NUT forms distinctive nuclear foci in patient tumors, which we found correlate with ~100 unprecedented, hyperacetylated expanses of chromatin" ([PMID 26220994](https://pubmed.ncbi.nlm.nih.gov/26220994/)). The diagnostic correlate is the characteristic **speckled nuclear staining** pattern on NUT IHC: "strong nuclear reactivity in ≥50% of tumor cells" appearing "in a speckled pattern. The speckles correspond to megadomains formed by chromatin and histones" ([PMC8628659](https://pmc.ncbi.nlm.nih.gov/articles/PMC8628659/)). Wild-type NUTM1 is "[l]ocated in cytoplasm and nucleus" (NCBI Gene 256646, Alliance of Genome Resources, Oct 2026).

### Localization and lateralization

Typically **unilateral and solitary at the primary site**, but with a striking tendency to multifocality in the intra-abdominal subgroup: "Eight (73%) patients presented with multifocal disease, including 6 with disseminated peritoneal tumors; 3 (27%) presented with solitary colonic, pulmonary, or orbital masses" ([PMID 39921028](https://pubmed.ncbi.nlm.nih.gov/39921028/)).

---

## 8. Temporal Development

### Onset

- **Typical age:** wide. Pooled across 63 cases, "NUT sarcoma… tends to manifest at a relatively young age (median age of 40 years)" ([PMID 40070529](https://pubmed.ncbi.nlm.nih.gov/40070529/)). The MAD::NUT series gives "median age: 48 years; range: 1-67 years" ([PMID 39921028](https://pubmed.ncbi.nlm.nih.gov/39921028/)); the AJSP series "age ranging from 24 to 64 years (mean: 51 y; median: 56 y)" ([PMID 38946048](https://pubmed.ncbi.nlm.nih.gov/38946048/)); the colorectal series "38 to 67 years of age (median 51 years)" ([PMID 33714983](https://pubmed.ncbi.nlm.nih.gov/33714983/)).
- **Bimodal distribution** is reported for MGA::NUTM1 specifically — "bimodal age distribution, variable anatomical distribution, and frequent metastasis" across 17 cases ([PMID 42771852](https://pubmed.ncbi.nlm.nih.gov/42771852/)); consistent with MGA::NUTM1 cases in children ([PMID 37442637](https://pubmed.ncbi.nlm.nih.gov/37442637/): ages 10–28) and a pediatric low-grade case ([PMID 39921028](https://pubmed.ncbi.nlm.nih.gov/39921028/)).
- **The CIC::NUTM1 variant is distinctly pediatric:** "median age of 8 years (range 2-15)" ([PMID 42693277](https://pubmed.ncbi.nlm.nih.gov/42693277/)).
- **Not congenital**, though a 1-year-old was included in the MAD::NUT series ([PMID 39921028](https://pubmed.ncbi.nlm.nih.gov/39921028/)).
- **Onset pattern:** subacute to rapid. Masses are typically substantial at detection — 1–10.5 cm (median 5.5) in one series ([PMID 38946048](https://pubmed.ncbi.nlm.nih.gov/38946048/)); 2.5–20 cm (median 7) in another ([PMID 33714983](https://pubmed.ncbi.nlm.nih.gov/33714983/)).

### Progression

- **Stage at diagnosis — a key and somewhat counterintuitive finding.** Pooled data: "Although 60% of NUT sarcomas (38 of 63 patients) are diagnosed in early stages, half of these patients (19 of 38 patients) experienced relapse despite curative-intent surgery" ([PMID 40070529](https://pubmed.ncbi.nlm.nih.gov/40070529/)). Individual series skew more advanced (6/8 metastatic at diagnosis — [PMID 38946048](https://pubmed.ncbi.nlm.nih.gov/38946048/)), likely reflecting referral bias at tertiary centres. **The practical implication: early stage does not confer safety.**
- **No disease-specific staging system exists.** Generic AJCC soft-tissue sarcoma staging is used by default. No validated grading scheme for this entity was retrieved; mitotic counts are modest (1–15/10 HPF, median 5 — [PMID 38946048](https://pubmed.ncbi.nlm.nih.gov/38946048/); 1–14/10 HPF, median 5 — [PMID 33714983](https://pubmed.ncbi.nlm.nih.gov/33714983/); 5–12/10 HPF — [PMID 37442637](https://pubmed.ncbi.nlm.nih.gov/37442637/)), which **understates** biological aggressiveness and is itself a diagnostic trap.
- **Progression rate:** generally rapid but genuinely variable. At the fast end, "[t]hree patients experienced disease progression despite chemotherapy, resulting in death within 1 to 8 months from diagnosis" ([PMID 40517816](https://pubmed.ncbi.nlm.nih.gov/40517816/)). At the slow end, one patient was "alive with no evidence of disease at 8.2 years" ([PMID 39921028](https://pubmed.ncbi.nlm.nih.gov/39921028/)), and across 17 MGA::NUTM1 cases "survival rates vary widely, from 1 month to 15 years" ([PMID 42771852](https://pubmed.ncbi.nlm.nih.gov/42771852/)).
- **Course pattern:** progressive, not episodic or relapsing-remitting. Relapse after resection is the dominant pattern.
- **Duration:** not self-limited; lifelong/terminal in most.
- **A cautionary case on morphology–behaviour discordance:** a pulmonary MBNL2::NUTM1 tumour showed "spindle cell proliferation with mild atypia," yet "PET-CT revealed widespread metastasis despite the tumor's low-grade morphology" ([PMID 40819508](https://pubmed.ncbi.nlm.nih.gov/40819508/)).

### Patterns

- **Remission:** treatment-induced only; no spontaneous remission reported. Durable remissions after aggressive local therapy are documented but uncommon — in the two original MGA-NUTM1 cases, "[i]n contrast to typical cases of NC, these cases were successfully treated with aggressive local control measures (surgery and radiation) and both patients remain alive without disease" ([PMID 30552129](https://pubmed.ncbi.nlm.nih.gov/30552129/)).
- **Critical period for intervention:** the window for complete surgical resection before dissemination. Given that half of early-stage patients relapse after curative-intent surgery ([PMID 40070529](https://pubmed.ncbi.nlm.nih.gov/40070529/)), surgery alone appears insufficient, but no adjuvant strategy has been validated.

---

## 9. Inheritance and Population

### Epidemiology

**Prevalence and incidence are not established.** No population-based incidence or prevalence estimate exists for NUT-rearranged sarcoma in any retrieved source — no SEER, GBD, Orphanet or national registry figure. The entity is characterized only by cumulative case counts:

- **~63 cases** total in the world literature as of the 2025 pooled review ([PMID 40070529](https://pubmed.ncbi.nlm.nih.gov/40070529/)) — the best available denominator.
- **<20 cases** of the CIC::NUTM1 variant reported globally before 2026 ([PMID 43146686](https://pubmed.ncbi.nlm.nih.gov/43146686/)), with 8 more added by [PMID 42693277](https://pubmed.ncbi.nlm.nih.gov/42693277/) (21 cases pooled for survival).
- Described in the 2025 review as "an ultra-rare subset" of soft tissue sarcomas ([PMID 40070529](https://pubmed.ncbi.nlm.nih.gov/40070529/)).

The true incidence is **almost certainly underestimated**, for a documented reason: the diagnosis requires NUT IHC or RNA-seq to be performed on tumours that would otherwise be signed out as undifferentiated sarcoma. Hence the consistent recommendation that "NUT immunohistochemistry should be included in the diagnostic approach of monotonous undifferentiated small round, epithelioid to high-grade spindle cell malignancies that difficult to classify by conventional means" ([PMID 38946048](https://pubmed.ncbi.nlm.nih.gov/38946048/)). The analogous argument has been made forcefully for NUT carcinoma, where "the incidence likely exceeds that of Ewing sarcoma" yet the disease "is incorrectly perceived as 'impossibly rare'" ([PMID 35417004](https://pubmed.ncbi.nlm.nih.gov/35417004/), *Clin Cancer Res* 2022).

### Genetic etiology parameters

For a **somatic, non-heritable fusion-driven cancer**, most of the template's inherited-disease parameters are not applicable. Recorded explicitly so the knowledge base does not carry empty or misleading fields:

| Parameter | Status |
|---|---|
| Inheritance pattern | **Not applicable** — somatic, sporadic. No AD/AR/X-linked/mitochondrial/polygenic pattern. |
| Penetrance | **Not applicable** — no germline allele to penetrate. |
| Expressivity | **Not applicable** as a germline concept. Phenotypic variability is substantial but is a function of **fusion partner and anatomic site**, not of allelic expressivity. |
| Genetic anticipation | **Not applicable** — not a repeat-expansion disorder. |
| Germline mosaicism | **Not applicable / not reported.** |
| Founder effects | **Not applicable** — no germline founder variant. |
| Consanguinity | **No role.** |
| Carrier frequency | **Not applicable** — no carrier state exists. |

### Population demographics

- **Sex ratio (overall):** essentially 1:1 — "a slightly higher incidence among women (male-to-female ratio of 1:1.03)" ([PMID 40070529](https://pubmed.ncbi.nlm.nih.gov/40070529/)).
- **Sex ratio (intra-abdominal/peritoneal subgroup):** strongly female. 10/11 ([PMID 39921028](https://pubmed.ncbi.nlm.nih.gov/39921028/)); 5/5 ([PMID 40517816](https://pubmed.ncbi.nlm.nih.gov/40517816/)); 4/5 ([PMID 33714983](https://pubmed.ncbi.nlm.nih.gov/33714983/)); 6/8 ([PMID 38946048](https://pubmed.ncbi.nlm.nih.gov/38946048/)). This co-occurs with ESR1 overexpression in that subgroup ([PMID 40517816](https://pubmed.ncbi.nlm.nih.gov/40517816/)) — a correlation worth flagging, though causality is unestablished.
- **Sex ratio (MGA::NUTM1 soft tissue subgroup):** all three patients male in one series ([PMID 37442637](https://pubmed.ncbi.nlm.nih.gov/37442637/)); a female case is also reported ([PMID 42771852](https://pubmed.ncbi.nlm.nih.gov/42771852/)). Numbers are too small for inference.
- **Ethnic/geographic distribution:** no population predilection identified. Cases are reported from China, the USA, France, Italy, Switzerland, India, Japan and elsewhere, reflecting where molecular pathology is available rather than true geographic variation. **No variant-specific geographic distribution exists** (somatic events have none).
- **Age distribution:** bimodal overall — a pediatric peak driven largely by CIC::NUTM1 (median 8 y) and some MGA::NUTM1 cases, and an adult peak in the 40s–50s for MXD4/MXI1-driven intra-abdominal tumours.

---

## 10. Diagnostics

### The diagnostic problem

Diagnosis is a two-step pattern-recognition and confirmation problem, and the central message of the literature is that the tumour **will be missed unless NUT is deliberately tested for**. Documented misdiagnoses include synovial sarcoma (TLE1-positive — [PMID 42771852](https://pubmed.ncbi.nlm.nih.gov/42771852/)), spinal schwannoma ([PMID 43146686](https://pubmed.ncbi.nlm.nih.gov/43146686/)), undifferentiated endometrial sarcoma ([PMID 41590214](https://pubmed.ncbi.nlm.nih.gov/41590214/)), and generic "malignant undifferentiated spindled and epithelioid neoplasm" ([PMID 38595053](https://pubmed.ncbi.nlm.nih.gov/38595053/)).

### Biopsy, histopathology and immunohistochemistry

**Microscopic features (pooled from the main series):**
- Monomorphic round, epithelioid and/or spindle cells, pure or admixed, in sheets, nests or intersecting fascicles ([PMID 42839882](https://pubmed.ncbi.nlm.nih.gov/42839882/); [PMID 38946048](https://pubmed.ncbi.nlm.nih.gov/38946048/))
- Four recognized growth patterns: "fibrosarcomatous, round cell, epithelioid/rhabdoid, and hyalinized/nested" ([PMID 40609381](https://pubmed.ncbi.nlm.nih.gov/40609381/))
- **Rhabdoid morphology** in 4/8 ([PMID 38946048](https://pubmed.ncbi.nlm.nih.gov/38946048/)) and 7/9 (78%) ([PMID 39921028](https://pubmed.ncbi.nlm.nih.gov/39921028/))
- **Stromal hyalinization**, sometimes highly characteristic: "MGA::NUTM1 sarcoma often exhibits hyalinized stroma with amianthoid fibre-like collagen or collagen rosettes in the presence of monotonous round, epithelioid, or spindle cell morphology" ([PMID 37442637](https://pubmed.ncbi.nlm.nih.gov/37442637/)); "foci of hyalinized to vaguely osteoid-like matrix" in colorectal cases ([PMID 33714983](https://pubmed.ncbi.nlm.nih.gov/33714983/))
- Less common: pronounced nuclear convolutions (2/8), focally myxoid stroma (1/8), osteoclast-like giant cells (1/8), necrosis (1/8) ([PMID 38946048](https://pubmed.ncbi.nlm.nih.gov/38946048/))
- Low-to-moderate mitotic activity (see §8) — a trap, because it does not reflect clinical aggressiveness

**Immunohistochemistry — positive:**
- **NUT (clone C52B1 / C52): the essential marker.** "[A]ll tumors showed diffuse and strong nuclear staining of NUT protein" ([PMID 38946048](https://pubmed.ncbi.nlm.nih.gov/38946048/)); "uniform nuclear NUT expression" ([PMID 33714983](https://pubmed.ncbi.nlm.nih.gov/33714983/)); characteristic speckled pattern ([PMC8628659](https://pmc.ncbi.nlm.nih.gov/articles/PMC8628659/)). Per Pathology Outlines (search-extracted, not directly verified): staining intensity in sarcoma is "less than that seen in NUT carcinomas."
- **Variable/aberrant, each a potential misdiagnosis trigger:** pancytokeratin AE1/AE3 (2/8), CK18 (1/8), CD99 (3/8), NKX2.2 (2/8), cyclin D1 (2/8), desmin (2/8), BCOR (2/8), S100 (1/8), TLE1 (1/8), synaptophysin (1/8) ([PMID 38946048](https://pubmed.ncbi.nlm.nih.gov/38946048/)); desmin 3/7 and keratins 3/7 ([PMID 39921028](https://pubmed.ncbi.nlm.nih.gov/39921028/))
- **Oestrogen receptor:** positive in all intra-abdominal NUTM1/NUTM2B cases ([PMID 40517816](https://pubmed.ncbi.nlm.nih.gov/40517816/)) — both a diagnostic clue and a therapeutic lead

**Immunohistochemistry — negative / retained:**
- p63 (0/6), CD34 (0/5), S-100 (0/5) in the MAD::NUT series ([PMID 39921028](https://pubmed.ncbi.nlm.nih.gov/39921028/))
- KIT/DOG1 negative; **SMARCB1/SMARCA4 retained** ([PMID 33714983](https://pubmed.ncbi.nlm.nih.gov/33714983/)) — essential for excluding rhabdoid tumour and SMARCA4-deficient sarcoma, since rhabdoid morphology is common here

**NUT IHC performance (validated in NUT carcinoma, the only quantitative data available):**
> "IHC staining had a sensitivity of 87%, a specificity of 100%, a negative predictive value of 99%, and a positive predictive value of 100%."
> — Haack et al., *Am J Surg Pathol* 2009, [PMID 19363441](https://pubmed.ncbi.nlm.nih.gov/19363441/), DOI 10.1097/PAS.0b013e318198d666 (rabbit monoclonal C52, 1,068 tissue samples, FISH reference standard)

The same study notes a specific false-positive pitfall: "Weak NUT immunoreactivity appeared in 64% of dysgerminomas, consistent with normal germ cell expression."

**Two critical IHC limitations for this entity:**
1. **NUTM2-rearranged sarcomas are NUT-IHC-negative or weak.** "Immunohistochemistry demonstrated NUTM1 expression in NUTM1-rearranged sarcomas (5/5), and weak and no expression in NUTM2A- and NUTM2G-rearranged sarcomas, respectively… NUTM1 immunohistochemistry does not reliably detect NUTM2A/NUTM2G-rearranged sarcomas" ([PMID 39921028](https://pubmed.ncbi.nlm.nih.gov/39921028/)). **A negative NUT stain does not exclude the entity.**
2. "Focal NUT stain (as low as 10%), weak stain, or negative stain may occur despite increased *NUTM1* mRNA levels, particularly in NUT-variant tumors" ([PMC8628659](https://pmc.ncbi.nlm.nih.gov/articles/PMC8628659/)).

### Cytology

Described in pleural fluid ([PMID 35441831](https://pubmed.ncbi.nlm.nih.gov/35441831/)), FNA of soft tissue metastasis from colonic MXD4::NUTM1 ([PMID 38595053](https://pubmed.ncbi.nlm.nih.gov/38595053/)), and pancreatic FNA ([PMID 40965047](https://pubmed.ncbi.nlm.nih.gov/40965047/)). Features: "singly scattered to clustered epithelioid to rhabdoid tumor cells with centrally to eccentrically located nuclei, prominent nucleoli, and moderate eosinophilic cytoplasm" ([PMID 38595053](https://pubmed.ncbi.nlm.nih.gov/38595053/)). The pancreatic paper emphasizes "maximizing the tissue for ancillary studies… and the need for orthogonal testing when results are discordant and unexpected" ([PMID 40965047](https://pubmed.ncbi.nlm.nih.gov/40965047/)).

### Genetic testing

**Recommended approach (synthesized from the series):**
1. **NUT IHC** as the screening test on any difficult-to-classify monomorphic round/epithelioid/spindle cell malignancy ([PMID 38946048](https://pubmed.ncbi.nlm.nih.gov/38946048/)).
2. **RNA sequencing / targeted fusion panel** as the confirmatory and partner-identifying test. This is the single most important test, because **partner identity carries therapeutic implications** — "detecting the NUTM1 rearrangement may not be enough, and identifying the specific fusion partner may become necessary" ([PMID 30723300](https://pubmed.ncbi.nlm.nih.gov/30723300/)). RNA-seq also detects NUTM2A/2B/2G fusions missed by IHC.
3. **FISH (NUTM1 break-apart)** as an alternative confirmatory test. Note its imperfect sensitivity: 7 of 8 tumours were FISH-positive in the AJSP series ([PMID 38946048](https://pubmed.ncbi.nlm.nih.gov/38946048/)), and FISH missed two cryptic BRD4-NUT fusions detected by IHC in the Haack validation ([PMID 19363441](https://pubmed.ncbi.nlm.nih.gov/19363441/)). For the related CIC-rearranged sarcomas, "[a]pparent false-negative rates were 20% (3 of 15) for CIC FISH, 14% (2 of 14) for transcriptome sequencing, and 14% (2 of 14) for methylation array analysis" ([PMID 39985394](https://pubmed.ncbi.nlm.nih.gov/39985394/)).
4. **DNA methylation profiling** as an emerging adjunct: "DNA-based methylation profiling might provide a promising tool in the epigenetic classification of undifferentiated sarcomas" ([PMID 38946048](https://pubmed.ncbi.nlm.nih.gov/38946048/)).

**Modalities with no role here** (recorded to prevent inappropriate ordering): germline WGS/WES, chromosomal microarray, karyotyping as a primary test, mitochondrial DNA testing, repeat expansion testing, carrier screening, prenatal testing. These are not applicable to a somatic fusion-defined sarcoma. WGS has been used as a **research** tool ([PMID 30552129](https://pubmed.ncbi.nlm.nih.gov/30552129/)) but is not a clinical requirement.

**Liquid biopsy:** no data for this entity.

### Imaging

No disease-specific imaging signature. CT and 18F-FDG PET/CT are used for detection and staging; one pulmonary case showed SUVmax 17.6 ([PMID 41001035](https://pubmed.ncbi.nlm.nih.gov/41001035/)). PET/CT is particularly valuable because morphologically low-grade tumours may already be widely metastatic ([PMID 40819508](https://pubmed.ncbi.nlm.nih.gov/40819508/)).

### Clinical criteria

**No formal consensus diagnostic criteria (no DSM/ICD-style checklist) exist beyond the WHO STB6 entity definition.** Per Pathology Outlines (search-extracted), "[e]vidence of NUTM1 rearrangement is an essential diagnostic criterion." In practice the criteria are: (a) a malignant mesenchymal neoplasm not classifiable as a specific entity, plus (b) demonstration of a NUT-family rearrangement by IHC and/or molecular testing.

### Differential diagnosis

| Mimic | Distinguishing feature |
|---|---|
| **NUT carcinoma** | Squamous differentiation, p63/p40 and keratin diffusely positive, BRD4/BRD3/NSD3 partner, midline/thoracic site. Sarcoma: MAD-family partner, separate methylation and expression cluster ([PMID 39921028](https://pubmed.ncbi.nlm.nih.gov/39921028/); [PMID 38946048](https://pubmed.ncbi.nlm.nih.gov/38946048/)) |
| **Synovial sarcoma** | TLE1 positivity is shared and misleading ([PMID 42771852](https://pubmed.ncbi.nlm.nih.gov/42771852/)). Use SS18::SSX and SSX-C-terminus immunostains, "highly sensitive and specific for synovial sarcoma" (Pathology Outlines, search-extracted) |
| **CIC-rearranged sarcoma (CIC::DUX4)** | DUX4 IHC positive; CIC::NUTM1 cases are "DUX4 … negative in all tested cases (0/6)" and NUT-positive ([PMID 42693277](https://pubmed.ncbi.nlm.nih.gov/42693277/)) |
| **Ewing sarcoma / round cell sarcomas** | CD99 and NKX2.2 can be positive in NUT sarcoma (3/8 and 2/8 — [PMID 38946048](https://pubmed.ncbi.nlm.nih.gov/38946048/)); requires EWSR1/FET-ETS testing |
| **GIST** | KIT/DOG1 negative in NUT sarcoma ([PMID 33714983](https://pubmed.ncbi.nlm.nih.gov/33714983/)) |
| **Rhabdoid tumour / SMARCA4-deficient sarcoma** | SMARCB1 and SMARCA4 are **retained** ([PMID 33714983](https://pubmed.ncbi.nlm.nih.gov/33714983/); [PMID 38595053](https://pubmed.ncbi.nlm.nih.gov/38595053/)) |
| **BCOR-rearranged sarcoma** | BCOR IHC positive in 2/8 NUT sarcomas ([PMID 38946048](https://pubmed.ncbi.nlm.nih.gov/38946048/)); needs molecular resolution |
| **Germ cell tumour** | "germ cell tumors can be focally NUT positive without *NUTM1* gene rearrangement" ([PMC8628659](https://pmc.ncbi.nlm.nih.gov/articles/PMC8628659/)); 64% of dysgerminomas show weak NUT ([PMID 19363441](https://pubmed.ncbi.nlm.nih.gov/19363441/)). A NUT-carcinoma case with ZNF532-NUTM1 expressed CD30 and PLAP and mimicked germ cell tumour ([PMID 34232599](https://pubmed.ncbi.nlm.nih.gov/34232599/)) |
| **Schwannoma / nerve sheath tumour** | S100 positive in a minority of NUT sarcomas; a CIC::NUTM1 case presented as a "spinal schwannoma" ([PMID 43146686](https://pubmed.ncbi.nlm.nih.gov/43146686/)); an NSD3::NUTM1 sarcoma mimicked MPNST ([PMC11351216](https://pmc.ncbi.nlm.nih.gov/articles/PMC11351216/)) |
| **Colorectal carcinoma / sarcomatoid carcinoma** | NUT sarcoma arises in **submucosa**, not mucosa, and shows "an unusual combination of fibrosarcomatous, epithelioid to rhabdoid and hyalinized morphologies" ([PMID 33714983](https://pubmed.ncbi.nlm.nih.gov/33714983/)) |

### Screening

**No screening is applicable.** There is no asymptomatic screening test, no newborn screening, no carrier screening, and no cascade screening, because the disease is somatic, sporadic, ultra-rare and has no precursor lesion. The only "screening" that matters is **diagnostic screening of already-biopsied undifferentiated tumours by NUT IHC** — which is arguably the single highest-yield intervention in this disease, since it converts an unclassifiable diagnosis into a defined entity.

---

## 11. Outcome / Prognosis

### Survival and mortality

**No SEER, registry or population-based survival data exist.** All figures are pooled case-series estimates and should be read with that limitation.

| Metric | Value | Cohort | Source |
|---|---|---|---|
| **Median overall survival** | **14 months** | 21 evaluable of 63 pooled NUT sarcoma cases | [PMID 40070529](https://pubmed.ncbi.nlm.nih.gov/40070529/) |
| Median survival, MXD4/MXI1-rearranged | **1.3 years** (range 5 months – 4.8 years) | 4 of 7 who died of disease | [PMID 39921028](https://pubmed.ncbi.nlm.nih.gov/39921028/) |
| Death within 1–8 months of diagnosis | 3 of 5 patients | Intra-abdominal NUTM1/NUTM2B | [PMID 40517816](https://pubmed.ncbi.nlm.nih.gov/40517816/) |
| Survival range, MGA::NUTM1 | 1 month – 15 years | 17 pooled cases | [PMID 42771852](https://pubmed.ncbi.nlm.nih.gov/42771852/) |
| **CIC::NUTM1 variant — median OS** | **17 months**; median PFS **9 months** | 21 pooled cases; "without statistically significant survival difference compared to deep-seated CIC::DUX4 sarcoma" | [PMID 42693277](https://pubmed.ncbi.nlm.nih.gov/42693277/) |
| Overall survival (secondary source) | 13.4 months | — | Pathology Outlines, surfaced via search; **not directly verified** |

**No 5-year or 10-year survival rate has been published.** Follow-up in the primary series is short (4–24 months in [PMID 38946048](https://pubmed.ncbi.nlm.nih.gov/38946048/); median 1.8 years in [PMID 39921028](https://pubmed.ncbi.nlm.nih.gov/39921028/)), so published medians likely **overstate** long-term survival through incomplete follow-up.

**For contrast, NUT carcinoma** has a median OS of 6.5 months across 141 registry patients, with anatomic-site/genotype risk groups of 36.5, 10 and 4.4 months ([PMID 32328562](https://pubmed.ncbi.nlm.nih.gov/32328562/), *JNCI Cancer Spectr* 2020). NUT sarcoma thus appears **somewhat less lethal than NUT carcinoma but still highly aggressive** — a difference consistent with the non-BRD4 partner and non-thoracic site both being favourable in the carcinoma risk model.

### Morbidity and function

- **Complications:** metastatic disease (liver, lymph node, lung, bone, peritoneum, pleura, pericardium), malignant effusions, bowel obstruction/bleeding from GI primaries, and treatment toxicity.
- **Disability outcomes:** no ICF-coded or quantified disability data.
- **Quality of life measures:** **no data** — no EQ-5D, SF-36 or PROMIS study has been performed in this disease.

### Disease course

- **Relapse after curative-intent surgery is the defining clinical problem:** 19 of 38 early-stage patients relapsed despite curative-intent surgery ([PMID 40070529](https://pubmed.ncbi.nlm.nih.gov/40070529/)).
- **Recovery potential:** long-term disease-free survival is documented but uncommon — both original MGA-NUTM1 patients "remain alive without disease" after surgery and radiation ([PMID 30552129](https://pubmed.ncbi.nlm.nih.gov/30552129/)); one MAD::NUT patient was alive with no evidence of disease at 8.2 years ([PMID 39921028](https://pubmed.ncbi.nlm.nih.gov/39921028/)); three of eight patients remained recurrence-free at 4, 6 and 12 months ([PMID 38946048](https://pubmed.ncbi.nlm.nih.gov/38946048/)).

### Prognostic factors

**No validated multivariable prognostic model exists for this disease.** Candidate factors, each with the strength of evidence stated:

1. **Fusion partner** — the most-discussed factor. MGA::NUTM1 "might represent a distinctive subset," including a pediatric low-grade CD34/S-100-coexpressing tumour and an adult case with "lower grade myxoid spindle cell regions, microcystic spaces, and S-100 expression" ([PMID 39921028](https://pubmed.ncbi.nlm.nih.gov/39921028/)). *Evidence: descriptive, small-n; not statistically validated.*
2. **Resectability / localized disease** — only patients achieving complete local control have been reported disease-free long-term ([PMID 30552129](https://pubmed.ncbi.nlm.nih.gov/30552129/)). *Evidence: anecdotal.*
3. **Metastasis at presentation** — present in 55–80%, and uniformly associated with poor outcome. *Evidence: consistent across series.*
4. **Second-hit tumour suppressor mutations** — hypothesized: "the authors hypothesize that aggressive cases harbor second-hit tumor suppressor mutations" ([PMID 42771852](https://pubmed.ncbi.nlm.nih.gov/42771852/)). *Evidence: single-case hypothesis only.*
5. **Not prognostic:** mitotic rate and histologic grade appear decoupled from behaviour (§8).

**Prognostic biomarkers:** none validated. **ESR1 overexpression** is best regarded as a predictive/therapeutic hypothesis rather than a prognostic marker ([PMID 40517816](https://pubmed.ncbi.nlm.nih.gov/40517816/)).

---

## 12. Treatment

**There is no standard of care, no clinical practice guideline, and no completed prospective trial specific to NUT-rearranged sarcoma.** Everything below is derived from retrospective pooled experience or extrapolated from NUT carcinoma, and should be labelled as such in any knowledge base entry.

### Surgical and interventional

**Complete surgical resection is the only modality associated with long-term disease-free survival.** `NCIT:C158758 (Resection)`. The two original MGA-NUTM1 cases "were successfully treated with aggressive local control measures (surgery and radiation) and both patients remain alive without disease" ([PMID 30552129](https://pubmed.ncbi.nlm.nih.gov/30552129/)). The important qualifier: surgery alone fails in roughly half of early-stage patients ([PMID 40070529](https://pubmed.ncbi.nlm.nih.gov/40070529/)).

**Radiotherapy** — `NCIT:C15313 (Radiation Therapy)` — has been used for local control in combination with surgery ([PMID 30552129](https://pubmed.ncbi.nlm.nih.gov/30552129/)). No dose or fractionation evidence exists for the sarcoma.

### Pharmacotherapy — cytotoxic chemotherapy

**Response rates are poor.** The pooled review found that "among 21 patients who received systemic therapy, only three patients receiving chemotherapy showed disease control, as defined by response or stability of the disease" ([PMID 40070529](https://pubmed.ncbi.nlm.nih.gov/40070529/)) — a disease control rate of roughly 14%.

The same review nonetheless gives the only concrete frontline recommendation available:

> "In the absence of clinical trials, the results from this review suggest that trabectedin-based or ifosfamide-based regimens, particularly in combination with doxorubicin, may offer a reasonable approach as frontline therapy for NUT sarcomas."
> — [PMID 40070529](https://pubmed.ncbi.nlm.nih.gov/40070529/)

| Agent | NCIT term | Mechanism | Evidence |
|---|---|---|---|
| Trabectedin | `NCIT:C1691 (Trabectedin)` | DNA minor-groove binder; active in translocation-associated sarcomas | Recommended by pooled review ([PMID 40070529](https://pubmed.ncbi.nlm.nih.gov/40070529/)) |
| Ifosfamide | `NCIT:C564 (Ifosfamide)` | Alkylating agent | Recommended ([PMID 40070529](https://pubmed.ncbi.nlm.nih.gov/40070529/)); ifosfamide-based regimens also used in NUT carcinoma of lung ([PMID 34176698](https://pubmed.ncbi.nlm.nih.gov/34176698/)) |
| Doxorubicin | `NCIT:C456 (Doxorubicin)` | Anthracycline/topoisomerase II | Recommended in combination ([PMID 40070529](https://pubmed.ncbi.nlm.nih.gov/40070529/)) |
| Etoposide | `NCIT:C491 (Etoposide)` | Topoisomerase II | Part of ICE regimen used in an MXI1::NUTM1 sarcoma — initial response then progression ([PMID 35441831](https://pubmed.ncbi.nlm.nih.gov/35441831/)) |
| Carboplatin | — (not looked up) | Platinum | ICE regimen, same case ([PMID 35441831](https://pubmed.ncbi.nlm.nih.gov/35441831/)) |

### Targeted therapy — BET inhibitors, with an explicit caution

`NCIT:C128462 (BET Inhibitor)`

**The central therapeutic caveat of this disease:** BET inhibitors are the rational targeted therapy for *BRD4-NUT* NUT carcinoma, but the sarcoma's MAD-family fusions **lack a bromodomain**, so there is no BET-binding moiety to displace. Two independent statements make this explicit:

> "While BET inhibitors are effective in NUT carcinoma, they may not be effective in NUT-rearranged sarcoma."
> — [PMID 40609381](https://pubmed.ncbi.nlm.nih.gov/40609381/)

> "[A]s novel fusion partners like MGA and MXD4 may not be susceptible to targeted therapy with bromodomain inhibitors, detecting the NUTM1 rearrangement may not be enough, and identifying the specific fusion partner may become necessary."
> — [PMID 30723300](https://pubmed.ncbi.nlm.nih.gov/30723300/)

For reference, BET-inhibitor performance in NUT **carcinoma** (phase 1 molibresib/GSK525762, NCT02308020): "Among 19 patients with NC, four achieved either confirmed or unconfirmed partial response, eight had stable disease as best response, and four were progression-free for more than 6 months," with an RP2D of 80 mg once daily and dose-limiting grade 4 thrombocytopenia at 60–100 mg ([PMID 32328561](https://pubmed.ncbi.nlm.nih.gov/32328561/), *JNCI Cancer Spectr* 2020). Even in carcinoma the benefit is modest and non-durable: "Twenty to thirty percent of NUT carcinoma patients treated with BETi showed partial and complete response or disease stabilization… However, all patients relapsed" ([PMC8628659](https://pmc.ncbi.nlm.nih.gov/articles/PMC8628659/)).

### Mechanistically transferable targets (preclinical, NUT carcinoma models)

Because the **p300-recruitment step is retained** in MAD-family fusions (§6, step 3), agents acting downstream of chromatin targeting are more plausibly transferable than BET inhibitors. All evidence below is **in vitro / xenograft in NUT carcinoma**, not sarcoma:

- **p300/CBP HAT inhibition (A-485):** "A-485 inhibited p300-mediated histone acetylation, leading to disruption of BRD4-NUT binding to hyperacetylated megadomains. Consistently, BRD4-NUT megadomain-associated genes MYC, CCAT1 and TP63 were downregulated by A-485. A-485 strongly induced squamous differentiation, cell cycle arrest and apoptosis. Combined inhibition of p300/CBP and BET showed synergistic effects." Notably, "In contrast to JQ1, A-485 was selectively potent in NMC compared to other cell lines tested" ([PMID 32366905](https://pubmed.ncbi.nlm.nih.gov/32366905/), *Oncogene* 2020).
- **HDAC inhibition:** `NCIT:C1796 (Vorinostat)`. A chemical screen found that "the strongest hits were diverse histone deacetylase (HDAC) inhibitors," with panobinostat and IRBM6 repressing MYC and SOX2, upregulating JUN, FOS and CDKN1A, depleting BRD4-NUT from megadomains, and showing xenograft suppression "comparable with that of bromodomain inhibition," with combination improving "both survival and growth suppression" ([PMID 34285087](https://pubmed.ncbi.nlm.nih.gov/34285087/), *Mol Cancer Res* 2021).
- **Dual BET/p300 agents:** "NEO2734, a single agent targeting both BRD4 and p300, has shown a greater tumor suppression effect than single BET inhibitor treatment" ([PMC8628659](https://pmc.ncbi.nlm.nih.gov/articles/PMC8628659/)); clinically, `NCIT:C190126 (BET/CBP/p300 Inhibitor EP31670)` is in trial (NCT05488548).
- **Dual HDAC/PI3K:** "CUDC-907 showed greater tumor suppression than BETi and was associated with increased survival in a tumor xenograft mouse model" ([PMC8628659](https://pmc.ncbi.nlm.nih.gov/articles/PMC8628659/)).
- **CDK9 inhibition:** acts "by altering the RNA polymerase II occupancy… underlying their additive effects when used simultaneously" with BET inhibitors ([PMC8628659](https://pmc.ncbi.nlm.nih.gov/articles/PMC8628659/)). Relatedly, co-targeting CDK2 and CDK9 "inhibits MYC oncogenic programs and has anti-tumor effects in CIC-rearranged sarcoma," tested in patient-derived cell lines and xenografts "from tumors harboring CIC::DUX4 and CIC::NUTM1 fusions" ([PMID 42972022](https://pubmed.ncbi.nlm.nih.gov/42972022/), *Commun Med* 2026) — **the single most directly relevant preclinical therapeutic result for any NUTM1-fusion sarcoma.**

### Endocrine therapy — a subgroup-specific hypothesis

For intra-abdominal NUTM1/NUTM2B sarcoma, uniform ER positivity and significantly elevated ESR1 led the authors to propose that this is "characterized by its overexpression of estrogen receptors, which could be an indication for another therapeutic option" ([PMID 40517816](https://pubmed.ncbi.nlm.nih.gov/40517816/)). **Untested clinically**, but testable and low-toxicity — worth flagging for the female-predominant intra-abdominal subgroup.

### Immunotherapy

**No data in NUT-rearranged sarcoma.** In NUT carcinoma the microenvironment is immunologically cold (PD-L1 negative in 77%, MSS, low TMB — [PMID 42292444](https://pubmed.ncbi.nlm.nih.gov/42292444/)), arguing against checkpoint monotherapy, though a phase 2 of cemiplimab in NUT carcinoma is recruiting (NCT07050186). A retrospective sarcoma study of cabozantinib ± checkpoint inhibition reported a clinical benefit rate of 47.6% across 31 histologic subtypes but did not analyse NUT sarcoma separately ([PMID 43020951](https://pubmed.ncbi.nlm.nih.gov/43020951/)).

### Gene therapy, cell therapy, RNA therapeutics

**None exist** for this disease. No CAR-T, no gene editing, no ASO/siRNA programme targeting NUT fusions was retrieved.

### Experimental treatments / clinical trials

**No trial specifically enrolls NUT-rearranged sarcoma.** All NUT-indexed trials on ClinicalTrials.gov (API query, 29 Dec 2026) specify NUT *carcinoma*. Patients with NUT sarcoma would need either a basket/rare-tumour protocol or a general sarcoma trial.

| NCT | Title (abbrev.) | Phase | Status | Intervention |
|---|---|---|---|---|
| NCT05019716 | ZEN003694 added to chemotherapy for NUT carcinoma | 1/2 | Recruiting | ZEN-3694 + chemotherapy |
| NCT05372640 | Combination trial for metastatic/unresectable cancers | 1 | Recruiting | Abemaciclib + ZEN-3694 |
| NCT07050186 | Cemiplimab for metastatic/unresectable NUT carcinoma | 2 | Recruiting | Cemiplimab |
| NCT05488548 | Dual BET and CBP/p300 inhibitor in advanced solid tumours | 1 | Unknown | EP31670 |
| NCT07863765 | Enfortumab vedotin for thyroid cancers and NUT carcinoma | 2 | Not yet recruiting | Enfortumab vedotin |
| NCT07072143 | International study on pediatric patients with rare tumours | N/A | Recruiting | Observational |
| NCT03739827 | Natural history and biospecimen acquisition for rare solid tumours | N/A | Recruiting | Observational |
| NCT02516553 | BI 894999 first-in-human | 1 | Completed | BI 894999 (BET) |
| NCT02307240 | CUDC-907 in advanced/relapsed solid tumours | 1 | Completed | CUDC-907 (HDAC/PI3K) |
| NCT02259114 | Birabresib dose-finding | 1 | Completed | Birabresib (OTX-015) |
| NCT01587703 / NCT02308020 | GSK525762 (molibresib) in NUT midline carcinoma | 1 | Completed | Molibresib |
| NCT04116359 | Molibresib + cisplatin/etoposide for NUT carcinoma | 1/2 | **Withdrawn** | — |

Observational protocols NCT07072143 and NCT03739827 are the most realistic enrollment routes for a NUT sarcoma patient today.

### Adverse events

BET-inhibitor class toxicity (from NUT carcinoma and pan-tumour data): "exposure-dependent thrombocytopenia" is the class-defining and dose-limiting toxicity, with "the most common and severe (grade ≥3) hematological adverse events… thrombocytopenia, anemia, and neutropenia" and non-haematological "diarrhea, nausea, fatigue, dysgeusia, and decreased appetite" ([PMID 33574760](https://pubmed.ncbi.nlm.nih.gov/33574760/), *Front Pharmacol* 2020). In the molibresib phase 1, thrombocytopenia occurred in 51% ([PMID 32328561](https://pubmed.ncbi.nlm.nih.gov/32328561/)). This narrow therapeutic window is a recognized limitation: BET inhibitors are "only modestly effective in a minority of cases," with "a narrow therapeutic window" ([PMID 35417004](https://pubmed.ncbi.nlm.nih.gov/35417004/)).

### Pharmacogenomics

**No data.** No PharmGKB/CPIC annotation applies to this disease beyond generic chemotherapy pharmacogenomics (e.g. anthracycline and ifosfamide metabolism), which is not disease-specific.

### Treatment algorithm (synthesized; not a guideline)

1. **Establish the diagnosis molecularly, including the fusion partner** — this is a treatment decision, not just a classification exercise ([PMID 30723300](https://pubmed.ncbi.nlm.nih.gov/30723300/)).
2. **Complete surgical resection** if localized ([PMID 30552129](https://pubmed.ncbi.nlm.nih.gov/30552129/)).
3. **Consider radiotherapy** for local control ([PMID 30552129](https://pubmed.ncbi.nlm.nih.gov/30552129/)).
4. **Systemic therapy for advanced/metastatic disease:** trabectedin-based or ifosfamide-based ± doxorubicin ([PMID 40070529](https://pubmed.ncbi.nlm.nih.gov/40070529/)), acknowledging a ~14% disease control rate.
5. **Enroll on a trial wherever possible**; the field's own stated priority is "the need for clinical trials to advance drug development for this rare disease" ([PMID 40070529](https://pubmed.ncbi.nlm.nih.gov/40070529/)).
6. **Do not assume BET-inhibitor benefit** on the basis of NUT positivity alone ([PMID 40609381](https://pubmed.ncbi.nlm.nih.gov/40609381/)).
7. **In ER-positive intra-abdominal tumours**, consider endocrine therapy as an investigational option ([PMID 40517816](https://pubmed.ncbi.nlm.nih.gov/40517816/)).

---

## 13. Prevention

**No prevention is possible or indicated at any level**, and this is a substantive finding rather than a gap in searching: the disease arises from a sporadic somatic rearrangement with no identified cause, no germline component, no precursor lesion, no infectious trigger, and no modifiable risk factor.

| Prevention level | Status |
|---|---|
| **Primary prevention** | Not possible. No modifiable risk factor identified (§2, §5). No vaccination applicable. |
| **Secondary prevention (screening)** | Not applicable at population level — no screening test, no precursor, prevalence far too low for any screening programme to be justified. The only meaningful early-detection measure is **diagnostic**: applying NUT IHC to undifferentiated sarcomas already under the microscope ([PMID 38946048](https://pubmed.ncbi.nlm.nih.gov/38946048/)). |
| **Tertiary prevention** | Surveillance imaging after resection is rational given a ~50% relapse rate in early-stage disease ([PMID 40070529](https://pubmed.ncbi.nlm.nih.gov/40070529/)), but **no evidence-based surveillance protocol exists** for this entity. |
| **Immunization** | Not applicable. |
| **Genetic screening / carrier screening / PGD / prenatal testing** | **Not applicable** — somatic, non-heritable. |
| **Risk stratification** | No validated model (§11). |
| **Behavioural interventions** | None identified. |
| **Genetic counselling** | **Not indicated for inherited risk.** Counselling has a role only in explaining that the fusion is somatic and confers **no risk to relatives and no risk to future offspring** — a reassurance that matters, since patients commonly assume otherwise when told their cancer is "genetic." |
| **Public health / environmental interventions** | Not applicable. |
| **Prophylaxis** | No preventive medication or procedure. |

---

## 14. Other Species / Natural Disease

- **Taxonomy:** The disease as characterized is described **only in humans**, `NCBITaxon:9606` (Homo sapiens). *(I report this CURIE from the NCBI Taxonomy identifier for humans; it was not separately looked up via an ontology API in this session, so treat the label-form CURIE as provisional.)*
- **Breed:** Not applicable — no VBO-codable breed association, since no natural animal disease is described.
- **Orthologous genes:** NCBI Gene for human NUTM1 (GeneID 256646) cites the Alliance of Genome Resources for its functional annotation, implying model-organism ortholog curation exists; however, **I did not retrieve specific ortholog Gene IDs** for mouse, rat or zebrafish NUTM1 in this session and will not state them from memory.
- **Natural disease in other species:** **No naturally occurring NUT-rearranged sarcoma has been reported in any species.** No OMIA entry, veterinary case report, or companion-animal/wildlife description was retrieved. The disease appears to have **no veterinary relevance**.
- **Comparative pathology:** No cross-species comparison exists for the sarcoma. The nearest relevant finding is that the mechanism can be recapitulated in a non-mammalian vertebrate: genetic zebrafish models expressing synthetic CIC::NUTM1 showed that it "drives a transcriptional program distinct from that of CIC::DUX4 because of a C-terminal NUTM1 functional domain" ([PMID 41575738](https://pubmed.ncbi.nlm.nih.gov/41575738/)), demonstrating that the NUTM1 transactivation function is conserved enough to operate in fish.
- **Evolutionary conservation:** The p300/CBP acetyltransferase machinery and the MYC/MAX/MAD network are deeply conserved across metazoans, so the downstream mechanism is in principle conserved; NUTM1 itself is a rapidly evolving, testis-restricted gene (UniProt Q86Y26) and its conservation has **not been characterized** in any retrieved source.
- **Zoonotic potential / cross-species susceptibility:** **Not applicable** — this is a somatic genetic cancer, not transmissible.

---

## 15. Model Organisms

**This is the single largest gap in the field: there is no published animal model, cell line, or organoid of MAD-family NUT-rearranged sarcoma.** My searches of Europe PMC for NUTM1/NUT carcinoma combined with mouse, zebrafish, transgenic, xenograft and PDX terms returned no genetically engineered animal model of any NUT fusion in a mesenchymal context, and no named NUT sarcoma cell line.

### What exists

| Model | Type | Fusion | Findings | Limitations | Source |
|---|---|---|---|---|---|
| **Zebrafish, synthetic CIC::NUTM1** | Genetic, in vivo vertebrate | CIC::NUTM1 | Validated in structure-function studies; showed partner-specific transcriptional output attributable to "a C-terminal NUTM1 functional domain" | Models the CIC variant (separate entity), not MAD-family sarcoma; zebrafish stroma/immune context differs from human | [PMID 41575738](https://pubmed.ncbi.nlm.nih.gov/41575738/), *Mol Cancer Res* 2026 |
| **Patient-derived cell lines + matched xenografts, CIC::NUTM1** | In vitro + PDX | CIC::DUX4 and CIC::NUTM1 | Used to show CDK2/CDK9 co-targeting inhibits MYC programs; "xenograft studies performed in 7-week-old female NSG mice" | CIC variant only; immunodeficient host | [PMID 42972022](https://pubmed.ncbi.nlm.nih.gov/42972022/), *Commun Med* 2026 |
| **Human stem cell model expressing BRD4-NUT** | In vitro, induced | BRD4-NUT | Demonstrated that megadomain locations depend on initial cell state (pluripotent vs mesoderm-induced) | Carcinoma fusion; ectopic expression, not a tumour model | [PMID 37119804](https://pubmed.ncbi.nlm.nih.gov/37119804/), *Genetics* 2023 |
| **NUT carcinoma cell lines + nude mouse xenografts** | In vitro + xenograft | BRD4-NUT | Platform for JQ1 and all subsequent BET/HDAC/p300 inhibitor testing | Carcinoma, not sarcoma; **the core reason therapeutic extrapolation fails** | [PMID 20871596](https://pubmed.ncbi.nlm.nih.gov/20871596/); [PMID 34285087](https://pubmed.ncbi.nlm.nih.gov/34285087/); [PMID 32366905](https://pubmed.ncbi.nlm.nih.gov/32366905/) |

### What does not exist

- **No knockout, knock-in, conditional, transgenic or humanized mouse** expressing MXD4::NUTM1, MXI1::NUTM1 or MGA::NUTM1 in a mesenchymal lineage. No MGI/IMPC/KOMP/IMSR/MMRRC/EMMA resource for this disease was identified.
- **No established NUT sarcoma cell line** (no Cellosaurus entry retrieved).
- **No PDX, organoid or iPSC-derived model** of MAD-family NUT sarcoma.
- **No induced (chemical, surgical, environmental) model** — and none is conceivable, since no environmental cause is known.
- **No invertebrate (Drosophila, C. elegans) or yeast model.**

### Why this matters, and what a model would need

The field's own stated priority is mechanistic: "Studies to elucidate the mechanism of tumorigenesis of novel fusion partners are needed" ([PMID 30723300](https://pubmed.ncbi.nlm.nih.gov/30723300/)). The specific unanswered question a model must address is **step 2 of the causal chain** (§6): how a bromodomain-less MAD::NUT chimera is targeted to chromatin, and whether it forms megadomains at all. Until that is resolved in an experimental system, the therapeutic strategy for this disease will remain extrapolation from a biologically different tumour — which is precisely the situation the clinical literature warns against ([PMID 40609381](https://pubmed.ncbi.nlm.nih.gov/40609381/)).

Given the ESR1 finding ([PMID 40517816](https://pubmed.ncbi.nlm.nih.gov/40517816/)) and the pediatric/adult bimodality, a lineage-conditional mouse expressing MXD4::NUTM1 or MGA::NUTM1 in mesenchymal progenitors, plus derivation of a patient-derived line from a peritoneal case, would be the two highest-value additions.

---

## Appendix A — Consolidated Ontology Term Suggestions

All CURIEs below were looked up in this session (EBI OLS4, HGNC REST, UniProt REST, NCBI Gene) unless annotated otherwise.

**MONDO** — `MONDO:0005089 (sarcoma)` (nearest available broader class; **no dedicated term exists for this disease**); `MONDO:0005563 (nut midline carcinoma)` (related, distinct); `MONDO:0956989 (CIC-rearranged sarcoma)` (parent of the CIC::NUTM1 variant)

**HGNC** — `HGNC:29919 (NUTM1)` (causal gene); `HGNC:13906 (MXD4)`; `HGNC:7534 (MXI1)`; `HGNC:14010 (MGA)`; `HGNC:6761 (MXD1)`; `HGNC:23438 (NUTM2A)`; `HGNC:23445 (NUTM2B)`; `HGNC:14214 (CIC)`; `HGNC:13575 (BRD4)`; `HGNC:1104 (BRD3)`; `HGNC:12767 (NSD3)`

**HP** — `HP:0100242 (Sarcoma)`; `HP:0031500 (Abdominal mass)`; `HP:0002027 (Abdominal pain)`; `HP:0002202 (Pleural effusion)`; `HP:0001541 (Ascites)`. Looked up but **not documented** in this disease's literature, listed for completeness only: `HP:0005214 (Intestinal obstruction)`; `HP:0002239 (Gastrointestinal hemorrhage)`; `HP:0001824 (Weight loss)`

**GO** — `GO:0004402 (histone acetyltransferase activity)`; `GO:0006325 (chromatin organization)`; `GO:0030154 (cell differentiation)`

**CL** — `CL:0008019 (mesenchymal cell)`

**UBERON** — `UBERON:0001155 (colon)`; `UBERON:0002115 (jejunum)`; `UBERON:0002048 (lung)`; `UBERON:0002358 (peritoneum)`; `UBERON:0001043 (esophagus)`; `UBERON:0002095 (mesentery)`

**NCIT** — `NCIT:C1691 (Trabectedin)`; `NCIT:C564 (Ifosfamide)`; `NCIT:C456 (Doxorubicin)`; `NCIT:C491 (Etoposide)`; `NCIT:C1796 (Vorinostat)`; `NCIT:C15313 (Radiation Therapy)`; `NCIT:C158758 (Resection)`; `NCIT:C128462 (BET Inhibitor)`; `NCIT:C190126 (BET/CBP/p300 Inhibitor EP31670)`; `NCIT:C148415 (BET Inhibitor ABBV-744)`; `NCIT:C112500 (BET Inhibitor RO6870810)`

**CHEBI** — **No CHEBI terms are provided.** I did not query ChEBI in this session and will not supply identifiers from memory.

---

## Appendix B — Evidence Register (key citations by type)

**Human clinical — defining case series**
- [PMID 30723300](https://pubmed.ncbi.nlm.nih.gov/30723300/) Stevens TM et al. *Mod Pathol* 2019;DOI 10.1038/s41379-019-0206-z — 26 NUTM1-rearranged neoplasms; first MGA and MXD4 partners
- [PMID 30552129](https://pubmed.ncbi.nlm.nih.gov/30552129/) Diolaiti D et al. *Cold Spring Harb Mol Case Stud* 2018;DOI 10.1101/mcs.a003194 — MGA-NUTM1 spindle cell sarcoma, WGS
- [PMID 33714983](https://pubmed.ncbi.nlm.nih.gov/33714983/) Van Treeck BJ et al. *Mod Pathol* 2021;DOI 10.1038/s41379-021-00792-z — 5 colorectal MXD4-NUTM1 sarcomas
- [PMID 37442637](https://pubmed.ncbi.nlm.nih.gov/37442637/) *Histopathology* 2023;DOI 10.1111/his.15004 — 3 MGA::NUTM1 sarcomas
- [PMID 38946048](https://pubmed.ncbi.nlm.nih.gov/38946048/) Zhu P et al. *Am J Surg Pathol* 2024;DOI 10.1097/PAS.0000000000002254 — 8 cases, methylation profiling
- [PMID 39921028](https://pubmed.ncbi.nlm.nih.gov/39921028/) *Mod Pathol* 2025;DOI 10.1016/j.modpat.2025.100729 — MAD::NUT fusion sarcoma class, 11 tumours
- [PMID 40517816](https://pubmed.ncbi.nlm.nih.gov/40517816/) Alsugair Z et al. *Mod Pathol* 2025;DOI 10.1016/j.modpat.2025.100816 — intra-abdominal, ESR1
- [PMID 42693277](https://pubmed.ncbi.nlm.nih.gov/42693277/) Malik F et al. *Virchows Arch* 2026;DOI 10.1007/s00428-026-04701-0 — CIC::NUTM1, 8 cases
- [PMID 35430756](https://pubmed.ncbi.nlm.nih.gov/35430756/) *Genes Chromosomes Cancer* 2022 — 6 genitourinary cases
- [PMID 42771852](https://pubmed.ncbi.nlm.nih.gov/42771852/) *Am J Clin Pathol* 2026 — MGA::NUTM1, 17-case review

**Human clinical — pooled reviews and classification**
- [PMID 42839882](https://pubmed.ncbi.nlm.nih.gov/42839882/) WHO STB6, *Am J Surg Pathol* 2026 / [PMC13742349](https://pmc.ncbi.nlm.nih.gov/articles/PMC13742349/)
- [PMID 40609381](https://pubmed.ncbi.nlm.nih.gov/40609381/) *Semin Diagn Pathol* 2025;DOI 10.1016/j.semdp.2025.150941
- [PMID 40070529](https://pubmed.ncbi.nlm.nih.gov/40070529/) Torrado C et al. *J Immunother Precis Oncol* 2025;DOI 10.36401/jipo-24-28 — 63-case pooled analysis
- [PMID 41807226](https://pubmed.ncbi.nlm.nih.gov/41807226/); [PMID 39304199](https://pubmed.ncbi.nlm.nih.gov/39304199/); [PMID 34958510](https://pubmed.ncbi.nlm.nih.gov/34958510/); [PMID 32060986](https://pubmed.ncbi.nlm.nih.gov/32060986/); [PMID 37082775](https://pubmed.ncbi.nlm.nih.gov/37082775/); [PMC8628659](https://pmc.ncbi.nlm.nih.gov/articles/PMC8628659/)

**Mechanism — in vitro / structural**
- [PMID 26220994](https://pubmed.ncbi.nlm.nih.gov/26220994/) Alekseyenko AA et al. *Genes Dev* 2015 — megadomains
- [PMID 36690674](https://pubmed.ncbi.nlm.nih.gov/36690674/) *Nat Commun* 2023 — NUT TAD/p300 TAZ2 NMR structures, condensates
- [PMID 37119804](https://pubmed.ncbi.nlm.nih.gov/37119804/) *Genetics* 2023 — cell-state-dependent targeting
- [PMID 32243828](https://pubmed.ncbi.nlm.nih.gov/32243828/) *Mol Cell* 2020 — hyperacetylated nuclear subcompartment
- [PMID 34285087](https://pubmed.ncbi.nlm.nih.gov/34285087/) *Mol Cancer Res* 2021 — HDAC inhibitor screen
- [PMID 32366905](https://pubmed.ncbi.nlm.nih.gov/32366905/) *Oncogene* 2020 — A-485 p300/CBP HAT inhibition

**Diagnostics**
- [PMID 19363441](https://pubmed.ncbi.nlm.nih.gov/19363441/) Haack H et al. *Am J Surg Pathol* 2009 — NUT IHC validation (87%/100%)
- [PMID 38595053](https://pubmed.ncbi.nlm.nih.gov/38595053/); [PMID 35441831](https://pubmed.ncbi.nlm.nih.gov/35441831/); [PMID 40965047](https://pubmed.ncbi.nlm.nih.gov/40965047/) — cytology
- [PMID 41001035](https://pubmed.ncbi.nlm.nih.gov/41001035/) — PET/CT

**Therapeutics**
- [PMID 32328561](https://pubmed.ncbi.nlm.nih.gov/32328561/) molibresib phase 1 (NCT02308020)
- [PMID 32328562](https://pubmed.ncbi.nlm.nih.gov/32328562/) NUT carcinoma prognostic model, 124 patients
- [PMID 35417004](https://pubmed.ncbi.nlm.nih.gov/35417004/) First International Symposium on NUT Carcinoma
- [PMID 33574760](https://pubmed.ncbi.nlm.nih.gov/33574760/) BET inhibitor safety across trials
- [PMID 42972022](https://pubmed.ncbi.nlm.nih.gov/42972022/) CDK2/CDK9 co-targeting in CIC-rearranged sarcoma

**Model organism**
- [PMID 41575738](https://pubmed.ncbi.nlm.nih.gov/41575738/) zebrafish CIC::NUTM1

**Database APIs queried (29 Dec 2026):** HGNC REST (rest.genenames.org); UniProt REST (rest.uniprot.org); NCBI E-utilities (eutils.ncbi.nlm.nih.gov); Europe PMC REST (ebi.ac.uk/europepmc/webservices/rest); EBI OLS4 (ebi.ac.uk/ols4/api); ClinicalTrials.gov API v2.

---

## Appendix C — Explicit Evidence Gaps

Recorded so the knowledge base distinguishes "absent" from "unsearched":

1. **No MONDO term** for NUT-rearranged sarcoma; no Orphanet code; no OMIM phenotype entry; ICD-O code unverified.
2. **No incidence or prevalence estimate**; no registry; total literature ≈63 cases.
3. **No prospective clinical trial** enrolling this entity; no standard of care; no guideline.
4. **No animal model, cell line, PDX or organoid** of MAD-family NUT sarcoma.
5. **Mechanism step 2 (chromatin targeting by bromodomain-less MAD::NUT fusions) is unresolved** — the pivotal unanswered question.
6. **No proteomic, metabolomic, lipidomic, single-cell or spatial data.**
7. **No QoL, disability, or patient-reported outcome data.**
8. **No validated prognostic model or biomarker.**
9. **No immune microenvironment characterization** of the sarcoma (carcinoma data only).
10. **No functional genomics screen** (CRISPR/RNAi) in this entity.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 68 |
| Resolved | 68 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 86 |
| Quoted claims found in source | 55 |
| Quoted claims **not** found in source | 31 |
| References weighed for topical relevance | 68 |
| On topic | 46 |
| Off topic | 1 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

29 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:42771852` *(abstract only)*: "that aggressive cases harbor second-hit tumor suppressor mutations"
  - closest text in source: "Because survival in the reported MGA::NUTM1 fusion sarcomas varies widely, we hypothesized that more aggressive cases harbor second-hit alterations in the tumor suppressor genes (eg, our case had TP53 missense mutations)"
- `PMC:PMC8628659` *(abstract only)*: "no predisposing factors have been identified"
  - closest text in source: "Although initially identified in a group of lethal midline carcinomas in which NUT forms fusion proteins with bromodomain proteins, NUTM1-rearrangement has since been identified in tumors at non-midline locations, with non-bromodomain partners and with varied morphology"
- `PMID:37119804`: "initial cell state [is] the critical factor in the locations of BRD4-NUT megadomains"
  - closest text in source: "Thus, our work implicates initial cell state as the critical factor in the locations of BRD4-NUT megadomains"
- `DOI:10.1093/genetics/iyad083` *(abstract only)*: "initial cell state [is] the critical factor in the locations of BRD4-NUT megadomains"
  - closest text in source: "Thus, our work implicates initial cell state as the critical factor in the locations of BRD4-NUT megadomains"
- `PMID:37082775` *(abstract only)*: "[m]any questions about both the function of the naïve NUTM1 protein … and the oncogenic mechanisms of the various NUTM1 fusions … are still unanswered"
  - closest text in source: "Many questions about both the function of the naïve NUTM1 protein, which is mostly restricted to the germ cells of the testis and is related to spermatogenesis and the oncogenic mechanisms of the various NUTM1 fusions in both adult and pediatric cancer, are still unanswered"
- `DOI:10.1111/cts.13535` *(abstract only)*: "[m]any questions about both the function of the naïve NUTM1 protein … and the oncogenic mechanisms of the various NUTM1 fusions … are still unanswered"
  - closest text in source: "Many questions about both the function of the naïve NUTM1 protein, which is mostly restricted to the germ cells of the testis and is related to spermatogenesis and the oncogenic mechanisms of the various NUTM1 fusions in both adult and pediatric cancer, are still unanswered"
- `PMID:37442637` *(abstract only)*: "MGA exons 21–22 and NUTM1 exon 3"
  - closest text in source: "The genetic breakpoints were MGA exon 21, MGA exon 22, and NUTM1 exon 3"
- `PMID:36690674` *(abstract only)*: "BRD4-NUT contains two transactivation domains (TADs) in NUT that bind to the TAZ2 domain in p300. Our NMR structures reveal that NUT TADs adopt amphipathic helices when bound to the four-helical bundle TAZ2 domain… The TAD/TAZ2 bipartite binding in BRD4-NUT/p300 triggers allosteric activation of p300"
  - closest text in source: "Our NMR structures reveal that NUT TADs adopt amphipathic helices when bound to the four-helical bundle TAZ2 domain"
- `DOI:10.1038/s41467-023-36063-5` *(abstract only)*: "BRD4-NUT contains two transactivation domains (TADs) in NUT that bind to the TAZ2 domain in p300. Our NMR structures reveal that NUT TADs adopt amphipathic helices when bound to the four-helical bundle TAZ2 domain… The TAD/TAZ2 bipartite binding in BRD4-NUT/p300 triggers allosteric activation of p300"
  - closest text in source: "Our NMR structures reveal that NUT TADs adopt amphipathic helices when bound to the four-helical bundle TAZ2 domain"
- `PMID:26220994` *(abstract only)*: "These 'megadomains' appear to be the result of aberrant, feed-forward loops of acetylation and binding of acetylated histones that drive transcription of underlying DNA… Megadomains appear to originate from select pre-existing enhancers that progressively broaden but are ultimately delimited by topologically associating domain (TAD) boundaries"
  - closest text in source: "These "megadomains" appear to be the result of aberrant, feed-forward loops of acetylation and binding of acetylated histones that drive transcription of underlying DNA in NMC patient cells and naïve cells induced to express BRD4-NUT"
- `DOI:10.1101/gad.267583.115` *(abstract only)*: "These 'megadomains' appear to be the result of aberrant, feed-forward loops of acetylation and binding of acetylated histones that drive transcription of underlying DNA… Megadomains appear to originate from select pre-existing enhancers that progressively broaden but are ultimately delimited by topologically associating domain (TAD) boundaries"
  - closest text in source: "These “megadomains” appear to be the result of aberrant, feed-forward loops of acetylation and binding of acetylated histones that drive transcription of underlying DNA in NMC patient cells and naïve cells induced to express BRD4-NUT"
- `PMID:36690674` *(abstract only)*: "The NUT protein forms liquid-like droplets in-vitro that are enhanced by TAZ2 binding… acetylation-driven liquid-like condensation on chromatin that comprise histone H3 lysine 27 and 18 acetylation and transcription proteins BRD4L/S, CDK9, MED1, and RNA polymerase II"
  - closest text in source: "The TAD/TAZ2 bipartite binding in BRD4-NUT/p300 triggers allosteric activation of p300 and acetylation-driven liquid-like condensation on chromatin that comprise histone H3 lysine 27 and 18 acetylation and transcription proteins BRD4L/S, CDK9, MED1, and RNA polymerase II"
- `PMID:32243828` *(abstract only)*: "[impacts] chromosome folding by forming a nuclear subcompartment"
  - closest text in source: "These hyperacetylated "megadomains" are formed by the BRD4-NUT fusion oncoprotein, interact both within and between chromosomes, and form a specific nuclear subcompartment that has elevated gene activity with respect to other subcompartments"
- `PMC:PMC8628659` *(abstract only)*: "forced *MYC* expression reversed tumor cell differentiation"
  - closest text in source: "The pathogenesis is believed to be altered expression of oncogenes or tumor suppressor genes by NUT-mediated genome-wide histone modification"
- `PMID:40517816` *(abstract only)*: "all cases were positive for estrogen receptors… *ESR1* expression was significantly higher in NUTM1/NUMT2B-rearranged intra-abdominal sarcomas"
  - closest text in source: "ESR1 expression was significantly higher in NUTM1/NUMT2B-rearranged intra-abdominal sarcomas"
- `PMID:42292444`: "PD-L1 was predominantly negative (76.92%), with high expression being uncommon (6.41%)… tumors were uniformly MSS and generally low in TMB"
  - closest text in source: "In the immune-biomarker subset, PD-L1 was predominantly negative (76.92%), with high expression being uncommon (6.41%)"
- `PMC:PMC8628659` *(abstract only)*: "in a speckled pattern. The speckles correspond to megadomains formed by chromatin and histones"
  - Text part not found as substring: 'in a speckled pattern. The speckles correspond to megadomains formed by chromatin and histones' (note: only abstract available for PMID:34898574, full text may contain this excerpt)
- `PMID:40070529` *(abstract only)*: "NUT sarcoma… tends to manifest at a relatively young age (median age of 40 years)"
  - closest text in source: "Our review reveals that NUT sarcoma exhibits a slightly higher incidence among women (male-to-female ratio of 1:1.03) and tends to manifest at a relatively young age (median age of 40 years)"
- `PMID:40517816` *(abstract only)*: "[t]hree patients experienced disease progression despite chemotherapy, resulting in death within 1 to 8 months from diagnosis"
  - closest text in source: "Three patients experienced disease progression despite chemotherapy, resulting in death within 1 to 8 months from diagnosis"
- `PMID:40819508` *(abstract only)*: "PET-CT revealed widespread metastasis despite the tumor's low-grade morphology"
  - closest text in source: "PET-CT(Positron emission tomography-computed tomography) revealed widespread metastasis despite the tumor's low-grade morphology"
- `PMID:30552129` *(abstract only)*: "[i]n contrast to typical cases of NC, these cases were successfully treated with aggressive local control measures (surgery and radiation) and both patients remain alive without disease"
  - closest text in source: "In contrast to typical cases of NC, these cases were successfully treated with aggressive local control measures (surgery and radiation) and both patients remain alive without disease"
- `PMID:38946048` *(abstract only)*: "[A]ll tumors showed diffuse and strong nuclear staining of NUT protein"
  - closest text in source: "By immunohistochemistry, all tumors showed diffuse and strong nuclear staining of NUT protein, with variable expression of pancytokeratin (AE1/AE3) (2/8), CK18 (1/8), CD99 (3/8), NKX2.2 (2/8), cyclin D1 (2/8), desmin (2/8), BCOR (2/8), S100 (1/8), TLE1 (1/8), and synaptophysin (1/8)"
- `PMID:39921028` *(abstract only)*: "Immunohistochemistry demonstrated NUTM1 expression in NUTM1-rearranged sarcomas (5/5), and weak and no expression in NUTM2A- and NUTM2G-rearranged sarcomas, respectively… NUTM1 immunohistochemistry does not reliably detect NUTM2A/NUTM2G-rearranged sarcomas"
  - closest text in source: "Immunohistochemistry demonstrated NUTM1 expression in NUTM1-rearranged sarcomas (5/5), and weak and no expression in NUTM2A- and NUTM2G-rearranged sarcomas, respectively"
- `PMC:PMC8628659` *(abstract only)*: "Focal NUT stain (as low as 10%), weak stain, or negative stain may occur despite increased *NUTM1* mRNA levels, particularly in NUT-variant tumors"
  - closest text in source: "Although initially identified in a group of lethal midline carcinomas in which NUT forms fusion proteins with bromodomain proteins, NUTM1-rearrangement has since been identified in tumors at non-midline locations, with non-bromodomain partners and with varied morphology"
- `PMID:40965047` *(abstract only)*: "maximizing the tissue for ancillary studies… and the need for orthogonal testing when results are discordant and unexpected"
  - closest text in source: "Finally, it highlights the importance of molecular cytopathology for patient care in complex and rare fusion-driven entities and the need for orthogonal testing when results are discordant and unexpected."
- `PMID:39985394` *(abstract only)*: "[a]pparent false-negative rates were 20% (3 of 15) for CIC FISH, 14% (2 of 14) for transcriptome sequencing, and 14% (2 of 14) for methylation array analysis"
  - closest text in source: "Apparent false-negative rates were 20% (3 of 15) for CIC FISH, 14% (2 of 14) for transcriptome sequencing, and 14% (2 of 14) for methylation array analysis"
- `PMC:PMC8628659` *(abstract only)*: "germ cell tumors can be focally NUT positive without *NUTM1* gene rearrangement"
  - closest text in source: "Although initially identified in a group of lethal midline carcinomas in which NUT forms fusion proteins with bromodomain proteins, NUTM1-rearrangement has since been identified in tumors at non-midline locations, with non-bromodomain partners and with varied morphology"
- `PMID:42771852` *(abstract only)*: "the authors hypothesize that aggressive cases harbor second-hit tumor suppressor mutations"
  - closest text in source: "Because survival in the reported MGA::NUTM1 fusion sarcomas varies widely, we hypothesized that more aggressive cases harbor second-hit alterations in the tumor suppressor genes (eg, our case had TP53 missense mutations)"
- `PMC:PMC8628659` *(abstract only)*: "Twenty to thirty percent of NUT carcinoma patients treated with BETi showed partial and complete response or disease stabilization… However, all patients relapsed"
  - closest text in source: "Although initially identified in a group of lethal midline carcinomas in which NUT forms fusion proteins with bromodomain proteins, NUTM1-rearrangement has since been identified in tumors at non-midline locations, with non-bromodomain partners and with varied morphology"
- `PMC:PMC8628659` *(abstract only)*: "NEO2734, a single agent targeting both BRD4 and p300, has shown a greater tumor suppression effect than single BET inhibitor treatment"
  - closest text in source: "The pathogenesis is believed to be altered expression of oncogenes or tumor suppressor genes by NUT-mediated genome-wide histone modification"
- `PMC:PMC8628659` *(abstract only)*: "CUDC-907 showed greater tumor suppression than BETi and was associated with increased survival in a tumor xenograft mouse model"
  - closest text in source: "The histologic features of these tumors have also expanded to include sarcoma, skin adnexal tumors, and hematologic malignancies that harbor various fusion partners and are associated with markedly different clinical courses varying from benign to malignant"

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:33574760` (5 mentions) - Safety and Efficacy of Bromodomain and Extra-Terminal Inhibitors for the Treatment of Hematological Malignancies and Solid Tumors: A Systematic Study of Clinical Trials.
  - shared terms: gene, patient

Weighed against this report's own most characteristic terms: `nut`, `sarcoma`, `nutm1`, `carcinoma`, `disease`, `fusion`, `tumour`, `cell`, `cic`, `gene`, `exist`, `nut-rearranged`, `patient`, `mga`, `somatic`, `partner`, `entity`, `variant`, `model`, `mad`.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 44 |
| Resolved | 33 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 11 |
| Terms whose name was checked | 32 |
| Terms named correctly | 32 |
| Terms named as a **different** term | 0 |

33 of 44 terms resolved to a current term; the rest could not be looked up either way.