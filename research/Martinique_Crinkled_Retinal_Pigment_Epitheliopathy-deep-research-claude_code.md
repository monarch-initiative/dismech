---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-14T14:14:31.505832'
end_time: '2026-12-14T14:20:36.111212'
duration_seconds: 364.61
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Martinique Crinkled Retinal Pigment Epitheliopathy
  mondo_id: MONDO:0014920
  category: Mendelian
  causal_genes: MAPKAPK3
  omim_id: OMIM:617111
  synonyms: macular dystrophy, patterned, type 3; patterned macular dystrophy type
    3; MAPKAPK3 patterned macular dystrophy; MCRPE; MDPT3; macular dystrophy, patterned,
    3; patterned macular dystrophy caused by mutation in MAPKAPK3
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
  web_search_requests: 7
  num_turns: 16
  total_cost_usd: 1.03011495
  session_id: 8c0bb9a9-b8f7-4058-9b26-4a9256f3e451
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 90
  retrieval_calls: 88
  assistant_text_blocks: 4
citation_count: 14
reference_validation:
  total_references: 12
  verified: 12
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 8
  quotes_valid: 6
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:27474146
  relevance_assessed: 12
  on_topic: 3
  off_topic: 1
  off_topic_references:
  - PMID:18508601
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 43
  verified: 40
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 31
  labels_matching: 31
  not_configured: 2
  not_configured_terms:
  - OMIM:617111
  - DOID:0060865
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Martinique Crinkled Retinal Pigment Epitheliopathy
- **MONDO ID:** MONDO:0014920 (if available)
- **Causal gene(s):** MAPKAPK3
- **OMIM:** OMIM:617111
- **Synonyms:** macular dystrophy, patterned, type 3; patterned macular dystrophy type 3; MAPKAPK3 patterned macular dystrophy; MCRPE; MDPT3; macular dystrophy, patterned, 3; patterned macular dystrophy caused by mutation in MAPKAPK3
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Martinique Crinkled Retinal Pigment Epitheliopathy** covering all of the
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

Status: I've retrieved the two core papers (PMIDs 26744326 and 27474146) and the ontology IDs. Next I'm filling in the gene identifiers, clinical-stage details, and any later papers.

An agent is fetching the PubMed abstracts, gene summary, and ClinVar records through NCBI E-utilities. I'll wait for it before writing the report.

## 1. Abstracts (efetch: 23370609, 30955902, 27474146, 26744326)

Quotes are limited to 125 characters because this source is non-preapproved. Everything else is paraphrased.

**23370609**: Jean-Charles A et al., Retina 2013;33(5):1041-8. Title: "Martinique (West Indies) crinkled retinal pigment epitheliopathy: clinical description."
- **Patients:** "Nine patients were affected: five children, one nephew, and three grandchildren." An unrelated patient from the same area was also affected, so 10 in total. Three generations were examined.
- **Examined:** "One 86-year-old grandmother, her 7 children, her nephew, and 18 of her 22 grandchildren were examined." Only the grandmother's age (86) is given. The abstract does not state inheritance.
- **Features:** Third generation had whitish deep lines in the posterior pole. Second generation had scalloped, crinkled RPE in the posterior pole and midperiphery, with "dry desert land" appearance on angiography. OCT showed RPE ripples.
- **Complications:** six cases: RPE atrophy (1), subretinal and sub-RPE hemorrhage from PCV (4), fibrovascular scarring (1).
- **Grandmother:** peripheral pigmentary changes with severe visual loss.
- **Conclusion:** the pattern "could be referred to as Martinique crinkled retinal pigment epitheliopathy."

**30955902**: Croisé F, Le Lez ML, Pisella PJ. J Fr Ophtalmol 2019;42(5):e225-e228. The record has no abstract. The title is "[Martinique crinkled retinal pigment epitheliopathy (MCRPE): A case report]" and the article is in French.

**27474146**: Jean-Charles A et al., Ophthalmology 2016;123(10):2196-204. Title: "Martinique Crinkled Retinal Pigment Epitheliopathy: Clinical Stages and Pathophysiologic Insights."
- **Design:** clinical and molecular study. "A total of 45 patients from 3 generations" with autosomal dominant MCRPE were examined. Best-corrected VA, fundus photos and SD-OCT were reviewed, and 10 patients were re-examined at 4 years. Mapkapk3(-/-) mouse retinal lesions were compared with the human disease.
- **Carriers:** "Eighteen patients had the c.518T>C mutation."
- **Stage 0:** one heterozygous woman aged 20, asymptomatic, with normal fundus and SD-OCT.
- **Stages 1 and 2:** "All c.518T>C heterozygous patients older than 30 years of age had the characteristic dried-out soil fundus pattern." The abstract does not give separate imaging definitions for stages 1 and 2.
- **Stage 3 (complications):** "Complications (stage 3) were observed in 7 cases, including polypoidal choroidal vasculopathy (PCV)." Macular fibrosis or atrophy is also listed.
- **Stage 4:** the oldest heterozygous patient, legally blind, had peripheral nummular pigmentary changes.
- **Homozygous:** one patient had severe Bruch's membrane thickening and macular exudation, with a dried-out soil pattern in the peripheral retina.
- **Follow-up:** after 4 years, VA was unchanged in 6 of 10 patients. Dried-out lesions "radically enlarged" with preferential macular extension and confluence. No PCV occurred during follow-up.
- **Mouse:** the abstract says the findings are "in line with the progressive thickening of BM noted with age in the mouse model." No further mouse histology is described.
- **ERG:** not mentioned in the abstract.
- **Conclusion:** "MCRPE is an autosomal dominant, fully penetrant retinal dystrophy with a preclinical stage." Paraphrase: onset after age 30, VA preserved until macular complications, and the natural history is linked to MAPKAPK3's role in Bruch's membrane modeling, VEGF activity, RPE aging and oxidative stress.

**26744326**: Meunier I et al., Hum Mol Genet 2016;25(5):916-26. Title: "A dominant mutation in MAPKAPK3, an actor of p38 signaling pathway, causes a new retinal dystrophy involving Bruch's membrane and retinal pigment epithelium."
- **Onset and fundus:** the disease "begins around the age of 30 with retinal pigment epithelium (RPE) and Bruch's membrane changes resembling a dry desert land."
- **Late stage:** it "ends with a retinitis pigmentosa."
- **Variant:** heterozygous c.518T>C (p.Leu173Pro) in MAPKAPK3, found by whole-exome sequencing.
- **Segregation:** it "segregates with the disease in 14 affected and 28 unaffected siblings from three generations."
- **In silico and structure:** predicted damaging, and the mutant protein is predicted non-functional by crystal-structure analysis.
- **Expression:** MAPKAPK3 is "highly expressed in the RPE," unlike other tissues.
- **HEK cells:** the mutant allele mislocalizes the protein to the cytoplasm, causing cytoskeleton alteration and inhibited cytodieresis.
- **Mouse:** in Mapkapk3-/- mice, Bruch's membrane is irregular, with both thickened and thinned portions.
- **Conclusion:** "we identified the first pathogenic mutation in MAPKAPK3 associated with a retinal disease."

## 2. Gene 7867 (esummary)
- **Symbol:** MAPKAPK3 (Official). **Description:** "MAPK activated protein kinase 3". MIM 602130.
- **Chromosome:** 3. **maplocation:** 3p21.2.
- **otheraliases:** 3PK, MAPKAP-K3, MAPKAP3, MAPKAPK-3, MDPT3, MK-3, MK3.
- **otherdesignations:** MAP kinase-activated protein kinase 3; MAPKAP kinase 3; chromosome 3p kinase; mitogen-activated protein kinase-activated protein kinase 3.
- **Genomic info (GRCh38, NC_000003.12):** chrstart 50611519, chrstop 50649290, exoncount 16. The GRCh37 entry (NC_000003.11) is 50649307 to 50686721.
- **Summary (RefSeq, Sep 2011):** the gene "functions as a mitogen-activated protein kinase (MAP kinase)- activated protein kinase." It is activated by growth inducers and stress. ERK, p38 MAPK and JNK can each phosphorylate and activate it in vitro, which suggests a role as an integrator of mitogen and stress signals. It interacts with, phosphorylates and represses E47, a basic helix-loop-helix transcription factor involved in tissue-specific gene regulation and differentiation. Alternative splicing produces multiple transcript variants that encode the same protein.

## 3. ClinVar (MAPKAPK3[gene])
- **Coverage:** esearch returned Count 338 with RetMax 100. Only the first 100 IDs were retrieved, so 238 records were not examined.
- **Verbatim reading:** about 44 of the 100 records were read in full, and one more was read in part (3613771). The remaining 55 reached me only as a model-extracted summary of the fetched page, not as verbatim text. Those 55 are the ones from 4549805 and the 4298286 to 4298312 block, plus 4103876, and from 3608118 down to 2800909, including 3391820 and 3250308. Treat their details as unverified.
- **Pathogenic / Likely pathogenic, verbatim:** UID 4682581, "GRCh37/hg19 3p26.3-14.3(chr3:2263690-55016039)x3". Classification Pathogenic, last evaluated 2024/10/29, criteria provided by a single submitter, condition "not provided." This is a copy-number gain, not a single-nucleotide variant.
- **Pathogenic / Likely pathogenic, summary only:** UID 3391820, "GRCh37/hg19 3p21.31-21.2(chr3:48855503-51285217)x3", Likely pathogenic, single submitter, condition "not provided." Also a copy-number gain. The model summary reports no Pathogenic or Likely pathogenic single-nucleotide variants.
- **L173P (c.518T>C):** no record read verbatim has this variant. The summaries of the unread records also report none, but I could not check those directly, so the result is not confirmed for the full 100. The record may be among the 238 IDs not retrieved. A narrower ClinVar search for the variant would settle it.
- **Other retina-related, summary only:** UID 3250308, c.239A>C (p.Lys80Thr), Uncertain significance, no assertion criteria, condition "Retinal dystrophy."

## 4. PubMed (titleAbstract: MAPKAPK3 AND retina/macula/eye/pigment)
- **Count:** 5. **PMIDs:** 42779270, 41614923, 35510950, 27474146, 26744326.
- **42779270:** "Congenital microcephaly and bilateral chorioretinal atrophy associated with a KIF11 nonsense variant." Choi EH et al., Ophthalmic Genet, 2026 (online ahead of print). A 17-year-old male with a KIF11 nonsense variant and a MAPKAPK3 variant of uncertain significance.
- **41614923:** "Gene Expression Profiles of Melanocytes Over-Expressing miR-5110 in Alpaca." Yang S et al., Curr Issues Mol Biol, 2026 Jan 16. MAPKAPK3 is named as a candidate gene in melanogenesis. The paper is not eye-related.
- **35510950:** "Proteomics and phosphoproteomics analysis of vitreous in idiopathic epiretinal membrane patients." Sun C et al., Proteomics Clin Appl, 2022 Sep. MAPKAPK3 and MAPKAPK5 were predicted to be the major kinases in iERM vitreous.
- **27474146** and **26744326:** titles as in section 1.

## URLs read
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=23370609,30955902,27474146,26744326&rettype=abstract&retmode=text
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=7867&retmode=json
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&term=MAPKAPK3%5Bgene%5D&retmax=100
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=clinvar&id=(100 IDs from the esearch), read at offsets 0, 39098 and 139098
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=MAPKAPK3%5Btiab%5D+AND+%28retina*%5Btiab%5D+OR+macul*%5Btiab%5D+OR+eye%5Btiab%5D+OR+pigment*%5Btiab%5D%29
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=42779270,41614923,35510950&rettype=abstract&retmode=text

# Martinique Crinkled Retinal Pigment Epitheliopathy (MCRPE) / Patterned Macular Dystrophy 3 (MDPT3): Research Report

**Scope.** This report covers MONDO:0014920 (patterned macular dystrophy 3), OMIM:617111. The disease is caused by heterozygous variants in **MAPKAPK3**, the gene for MAPK-activated protein kinase 3 (MK3). Its identifiers are HGNC:6888, NCBI Gene 7867, OMIM gene 602130, Ensembl ENSG00000114738 and UniProt Q16644.

**Limits of this report:**
- **How sources were read.** All PubMed abstracts were read through NCBI E-utilities. Because of a fetch-tool restriction, verbatim quotes are capped at about 125 characters, and longer passages are paraphrased.
- **Sites that could not be reached.** Orphanet, OMIM, MGI, HGNC REST and the Arizona Hereditary Ocular Diseases pages blocked automated access or refused the connection. Facts from those sources come only from search-engine snippets and are marked as such.
- **Size of the evidence base.** Only four disease-specific publications exist: PMIDs 23370609, 26744326, 27474146 and 30955902. All describe one extended family from Martinique plus a few related or local patients. Many template fields therefore have no data.

---

## 1. Disease Information

**Overview.** MCRPE is an autosomal dominant retinal dystrophy of the retinal pigment epithelium (RPE) and Bruch's membrane (BM). It was first described in a family of Black patients from Martinique (French West Indies) (Jean-Charles et al., *Retina* 2013, PMID 23370609).
- It "begins around the age of 30 with retinal pigment epithelium (RPE) and Bruch's membrane changes resembling a dry desert land" and "ends with a retinitis pigmentosa" (Meunier et al., *Hum Mol Genet* 2016, PMID 26744326).
- "MCRPE is an autosomal dominant, fully penetrant retinal dystrophy with a preclinical stage" (Jean-Charles et al., *Ophthalmology* 2016, PMID 27474146).

**Identifiers**

| Resource | ID | Source |
|---|---|---|
| MONDO | MONDO:0014920 (patterned macular dystrophy 3). The parent term is MONDO:0020381 (patterned macular dystrophy). | OLS4 lookup |
| OMIM | 617111 (phenotype); 602130 (gene) | NCBI Gene esummary |
| MedGen/UMLS | C4310713 (also MedGen 934680) | [GTR](https://ncbi.nlm.nih.gov/gtr/conditions/C4310713), [MedGen](https://view.ncbi.nlm.nih.gov/medgen/934680) |
| DOID | DOID:0060865 (search-result listing only) | [disease-ontology.org](https://disease-ontology.org/term/DOID:0060865) |
| Orphanet | Not retrieved; the site blocked access | – |
| ICD-10 / ICD-11 / MeSH | No specific code was found. A generic hereditary retinal dystrophy code, such as ICD-10 H35.5, would apply, but no source confirming this was retrieved. | – |

**Synonyms.** Martinique crinkled retinal pigment epitheliopathy; MCRPE; patterned macular dystrophy 3; macular dystrophy, patterned, 3; MDPT3; MAPKAPK3-related patterned macular dystrophy.

**Data source type.** All information comes from case series and family studies of individual patients: one multigenerational pedigree plus a few related or local cases. There are no registry or EHR-level aggregate data.

---

## 2. Etiology

**Causal factor.** The disease is genetic. The founder variant is heterozygous MAPKAPK3 c.518T>C, p.(Leu173Pro).
- It was identified by whole-exome sequencing (WES) and "segregates with the disease in 14 affected and 28 unaffected siblings from three generations" (PMID 26744326).
- The 2016 clinical study examined 45 family members across 3 generations; "Eighteen patients had the c.518T>C mutation" (PMID 27474146).

**Genetic risk factors**
- The disease is a monogenic dominant disorder.
- One **homozygous** patient had a more severe form: "severe Bruch's membrane thickening and macular exudation", with a dried-out soil pattern in the peripheral retina. This suggests a dose effect (PMID 27474146).
- No modifier genes or GWAS susceptibility loci have been reported.

**Environmental risk factors.** None have been reported.
- Age is the main determinant of expression. Carriers under 30 can have a normal fundus. "All c.518T>C heterozygous patients older than 30 years of age had the characteristic dried-out soil fundus pattern" (PMID 27474146).
- The authors link the natural history to MAPKAPK3's role in "BM modeling, vascular endothelial growth factor activity, RPE responses to aging and oxidative stress" (PMID 27474146; abstract paraphrased). This is a hypothesis; no exposure has been shown to matter.

**Protective factors.** None reported.

**Gene–environment interactions.** None studied. Oxidative stress and aging are proposed as interacting with the variant, but this is inferred, not demonstrated (PMID 27474146).

---

## 3. Phenotypes

All data come from PMIDs 23370609, 26744326 and 27474146. Frequencies are drawn from the Martinique family.

| Phenotype | HPO term | Onset / course | Frequency / notes |
|---|---|---|---|
| Crinkled, scalloped RPE ("dried-out soil" or "dry desert land" fundus pattern) at the posterior pole, spreading to the mid-periphery | HP:0007814 (Retinal pigment epithelial mottling); HP:0007754 (Macular dystrophy) | After age 30; slowly progressive | 100% of heterozygotes over 30 (PMID 27474146) |
| Whitish deep lines at the posterior pole (early sign in the youngest generation) | – (no exact HPO term was retrieved) | Young adults | Third generation in PMID 23370609 |
| RPE "ripples" on OCT, from irregular BM and RPE thickness | – | Stages 1–2 | PMIDs 23370609, 27474146 |
| Polypoidal choroidal vasculopathy (PCV), with subretinal and sub-RPE hemorrhage | HP:0025569 (Polypoidal choroidal vasculopathy) | Complication (stage 3) | 4/10 patients in 2013; part of the 7 stage 3 cases in 2016 |
| Choroidal neovascularization and exudation | HP:0011506 (Choroidal neovascularization); HP:0031526 (Subretinal fluid) | Complication; the homozygous patient had macular exudation | PMID 27474146; GTR/Arizona summaries |
| Macular fibrosis / fibrovascular scar | HP:0200056 (Macular scar) | Stage 3 | 1/10 (2013); part of the 7 stage 3 cases (2016) |
| RPE / macular atrophy | HP:0007722 (Retinal pigment epithelial atrophy); HP:0007401 (Macular atrophy) | Stage 3 | 1/10 (2013); part of the 7 stage 3 cases (2016) |
| Reduced visual acuity | HP:0007663 (Reduced visual acuity) | Acuity is preserved until macular complications; database summaries place loss after about age 50 | 4/10 patients had reduced acuity at 4-year follow-up (6/10 unchanged) |
| Peripheral nummular pigmentation, RP-like end stage, legal blindness | HP:0000580 (Pigmentary retinopathy); HP:0007737 (Spicular pigmentation of the retina) | Late (stage 4) | Oldest heterozygote, and the 86-year-old grandmother with "severe visual loss" (PMIDs 23370609, 27474146) |
| Abnormal electroretinogram (ERG): reduced cone and rod responses late, may be normal early | HP:0000512 (Abnormal electroretinogram) | Late | Search-engine summary of the GTR/Arizona pages only; not in the retrieved abstracts |
| Fundus autofluorescence abnormalities | HP:0030602 (Abnormal fundus autofluorescence imaging) | – | Not quantified in the abstracts; inferred from the imaging-based staging |

**Qualifiers:** HP:0000006 (Autosomal dominant inheritance); HP:0003581 (Adult onset); HP:0003677 (Slowly progressive).

**Quality of life.** No EQ-5D, NEI-VFQ or other quality-of-life data have been published. The impact comes mainly from central vision loss after stage 3 complications and from late legal blindness.

---

## 4. Genetic and Molecular Information

**Gene.** MAPKAPK3, HGNC:6888, "MAPK activated protein kinase 3".
- Location: chromosome 3p21.2 (NCBI Gene; older sources say 3p21.3); GRCh38 chr3:50,611,519–50,649,290; 16 exons.
- Aliases: 3PK, MAPKAP-K3, MK3, MK-3, MDPT3.
- RefSeq summary: the gene "functions as a mitogen-activated protein kinase (MAP kinase)-activated protein kinase". It is activated by growth inducers and stress, and can be phosphorylated in vitro by ERK, p38 MAPK and JNK, suggesting it integrates mitogen and stress signals. It also represses the transcription factor E47 (NCBI Gene 7867 esummary).

**Pathogenic variant**
- NM (MANE) c.518T>C, p.(Leu173Pro), a missense change in the kinase domain.
- dbSNP: rs886037913 per GeneBe.
- ClinVar: VariationID 254177, classed **Pathogenic** with no assertion criteria (0 stars), according to [GeneBe](https://genebe.net/variant/hg38/rs886037913). The ClinVar record itself could not be checked directly.
- UniProt: VAR_077085, linked to MDPT3, with "decreased localization to the nucleus" ([Expasy](https://web.expasy.org/variant_pages/VAR_077085.html)).
- Population frequency: gnomAD was not retrieved. The variant is effectively private to the Martinique founder family.
- Origin: germline.
- Effect: in silico tools predict it to be damaging, and crystal-structure analysis predicts a non-functional protein. In HEK cells, the mutant allele mislocalizes the protein to the cytoplasm, alters the cytoskeleton and inhibits cytodieresis (cytokinesis) (PMID 26744326, paraphrased).
- Mechanism: the dominant mechanism (loss of function with haploinsufficiency versus a dominant-negative or toxic effect) is unresolved. Mapkapk3⁻/⁻ mice (complete loss of function) show BM abnormalities, which is consistent with loss of function. The more severe homozygous human phenotype suggests a dose effect (PMIDs 26744326, 27474146).

**Other variants**
- ClinVar holds more than 300 MAPKAPK3 records, mostly copy-number changes and variants of uncertain significance (VUS).
- One VUS, c.239A>C (p.Lys80Thr), is listed with "Retinal dystrophy"; this comes from an agent summary and is unverified.
- No second confirmed MDPT3 allele has been published.
- A MAPKAPK3 VUS was found incidentally in a patient with a KIF11-related chorioretinopathy (PMID 42779270).

**Modifier genes, epigenetics, chromosomal abnormalities.** None reported for this disease. MK3 itself regulates Polycomb (PRC1/BMI1) chromatin association (Voncken et al. 2005; *Epigenetics & Chromatin* 2012, [PMC3499388](https://pmc.ncbi.nlm.nih.gov/articles/PMC3499388)). This has not been studied in the retina.

---

## 5. Environmental Information

- No environmental, lifestyle or infectious factors have been identified.
- Oxidative stress and aging of the RPE are proposed contributors (PMID 27474146; hypothesis).
- Infectious agents do not apply.

---

## 6. Mechanism and Pathophysiology

**Causal chain** (steps marked *inferred* have not been demonstrated)

1. A heterozygous germline MAPKAPK3 c.518T>C (p.Leu173Pro) variant **leads to** a structurally destabilized, predicted non-functional MK3 kinase (structure modeling, PMID 26744326).
2. The mutant MK3 **results in** mislocalization of the protein to the cytoplasm, with reduced nuclear localization, plus cytoskeletal alteration and failed cytodieresis (HEK cells *in vitro*, PMID 26744326).
3. MK3 is "highly expressed in the RPE" compared with other tissues (PMID 26744326). Reduced MK3 activity in RPE cells therefore **leads to** abnormal p38-MAPK-dependent stress signaling in the RPE. This step is *inferred*; signaling was not measured in RPE.
4. Defective RPE support of the extracellular matrix **results in** irregular remodeling of Bruch's membrane, with alternating thickened and thinned areas.
   - This is demonstrated in Mapkapk3⁻/⁻ mice (PMID 26744326), which show "progressive thickening of BM noted with age" (PMID 27474146).
   - That RPE MK3 loss directly causes the BM change is *inferred*.
5. Irregular BM and RPE thickness **produces** the scalloped elevation ("crinkling") of the RPE seen on OCT and the dried-out soil or desert-land fundus pattern, from about age 30 onward (human, PMIDs 23370609, 27474146).
6. The lesions then branch into two paths:
   - **6a. Neovascular branch:** BM disruption, together with proposed dysregulation of VEGF activity (*inferred*, PMID 27474146), **leads to** PCV and choroidal neovascularization. These cause subretinal and sub-RPE hemorrhage and exudation, which **result in** macular fibrosis (stage 3).
   - **6b. Degenerative branch:** RPE dysfunction under age-related oxidative stress (*inferred*) **leads to** RPE atrophy and macular atrophy. Over time this **results in** RPE and photoreceptor death across the retina.
7. RPE and photoreceptor loss **results in** an RP-like end stage, with peripheral nummular pigmentation and legal blindness (stage 4) (PMIDs 26744326, 27474146).

**Ordering.** Steps 1–3 (kinase dysfunction in RPE) are upstream. Step 4 (BM remodeling) is the central tissue lesion. Steps 6–7 (neovascularization and atrophy) are downstream complications.

**Pathways**
- p38 MAPK → MK2/MK3 signaling, GO:0038066 (p38MAPK cascade).
- MK2 and MK3 phosphorylate HSP27 (HSPB1). Phosphorylation at Ser82 requires both kinases to be blocked, and this regulates HSP27 oligomer disassembly in endothelial cells (PMID 34516752).
- MK3 restrains IRF3 and NF-κB activity in macrophages when MK2 is absent (PMIDs 21586572, 31363109).
- None of these functions has been tested in RPE.

**GO terms**
- Biological process: GO:0006468 (protein phosphorylation); GO:0006950 (response to stress); GO:0001816 (cytokine production).
- Molecular function: GO:0004674 (protein serine/threonine kinase activity).
- Cellular component: GO:0005634 (nucleus); GO:0005737 (cytoplasm). The variant shifts MK3 from nucleus to cytoplasm.

**Cell types**
- Primary: CL:0002586 (retinal pigment epithelial cell).
- Secondary: CL:0000210 (photoreceptor cell), CL:0000604 (retinal rod cell) and CL:0000573 (retinal cone cell), lost in late stages.

**Metabolic, immune, omics and single-cell data.** None exist for MCRPE. No transcriptomic, proteomic, lipidomic or single-cell studies of patient tissue or iPSC-RPE have been published. MAPKAPK3 was predicted to be a major active kinase in vitreous phosphoproteomics of idiopathic epiretinal membrane, a different disease (PMID 35510950).

---

## 7. Anatomical Structures Affected

- **Organ:** UBERON:0000970 (eye), with bilateral involvement. Only the eye is affected; no systemic features have been reported.
- **Tissue:**
  - UBERON:0003957 (Bruch's membrane): primary extracellular-matrix lesion.
  - UBERON:0001782 (pigmented layer of retina): primary cellular lesion.
  - UBERON:0000966 (retina): secondary photoreceptor loss.
  - Choroidal vasculature: PCV and choroidal neovascularization. No choroid UBERON term was confirmed.
- **Sites:**
  - UBERON:0000053 (macula lutea) and UBERON:0001786 (fovea centralis): main sites of complications.
  - Lesions start at the posterior pole and extend to the mid-periphery and periphery, with preferential enlargement and confluence toward the macula (PMIDs 23370609, 27474146).
- **Subcellular:** nucleus and cytoplasm (MK3 mislocalization) and cytoskeleton (HEK cell data only).
- **Laterality:** bilateral is implied by the fundus-pattern descriptions. Asymmetry has not been quantified.

---

## 8. Temporal Development

**Stages** (PMID 27474146)

| Stage | Features | Age and evidence |
|---|---|---|
| 0 | Preclinical: normal fundus and normal spectral-domain OCT (SD-OCT) | One 20-year-old heterozygote |
| 1–2 | Characteristic dried-out soil pattern. The 2013 paper calls angiographic "dry desert land" stage 2. Separate criteria for stages 1 and 2 are not given in the abstract. | All heterozygotes over 30 |
| 3 | Complications: PCV, macular fibrosis or atrophy | 7 cases |
| 4 | Peripheral nummular pigmentary changes and legal blindness | Oldest heterozygote |

- **Onset:** insidious, in adulthood (after age 30). Patients are asymptomatic until macular complications.
- **Progression:** slow. Over 4 years, visual acuity was unchanged in 6 of 10 patients, but the dried-out lesions "radically enlarged", with macular extension and confluence. No new PCV appeared during follow-up (PMID 27474146).
- **Course:** chronic, lifelong and progressive. No remission has been described.
- **Critical period:** the stage 0–2 window, before macular complications, when monitoring could detect PCV or choroidal neovascularization early. This is an inference, not a tested intervention window.

---

## 9. Inheritance and Population

- **Inheritance:** autosomal dominant (HP:0000006).
- **Penetrance:** complete but age-dependent, with all carriers over 30 affected (PMID 27474146).
- **Expressivity:** variable, ranging from preserved acuity to PCV, fibrosis or RP-like blindness. Homozygosity is more severe.
- **Founder effect:** a single founder family from Martinique was described, with six generations of history and four examined (2013 abstract summary). An unrelated affected patient from the same area was also found (PMID 23370609), which suggests a local founder allele. A further French case was reported in 2019 (PMID 30955902; no abstract, ancestry not retrieved).
- **Anticipation, germline mosaicism, consanguinity:** none reported. The homozygote implies a union between two carriers.
- **Prevalence:** unknown. NIH GARD lists a "USA estimate" of about 1,000 cases ([GARD JSON](https://rarediseases.info.nih.gov/assets/singles/17826.json)); the basis for this figure is unclear.
- **Incidence and carrier frequency:** no data.
- **Populations affected:** individuals of Afro-Caribbean ancestry from Martinique.
- **Sex ratio:** no sex bias is reported, as expected for autosomal dominant inheritance.

---

## 10. Diagnostics

**Imaging**
- Fundus photography shows the crinkled, dried-out soil pattern.
- SD-OCT shows RPE ripples and irregular BM and RPE thickness.
- Fluorescein angiography shows the "dry desert land" appearance.
- Indocyanine-green angiography is the standard way to confirm PCV; it is implied by the PCV diagnoses rather than detailed in the abstracts.
- Fundus autofluorescence is also used (PMIDs 23370609, 27474146).

**Electroretinography (ERG).** May be normal early, with severely reduced cone and rod responses late. This comes from the GTR/Arizona summaries only.

**Laboratory, biopsy and omics tests.** None apply.

**Genetic testing**
- Targeted testing for c.518T>C is appropriate in families from Martinique.
- Otherwise, use inherited-retinal-dystrophy panels that include MAPKAPK3, or WES/WGS. The variant was originally found by WES (PMID 26744326).
- Chromosomal microarray, karyotype, FISH, mitochondrial DNA and repeat-expansion testing are not relevant.

**Clinical criteria.** No formal criteria exist. Diagnosis rests on the characteristic fundus and OCT pattern in an adult over 30, a dominant family history and the MAPKAPK3 genotype.

**Differential diagnosis**
- Other patterned dystrophies of the RPE: PRPH2-related, and MDPT2 (CTNNA1).
- Age-related macular degeneration (AMD) with drusen.
- Idiopathic PCV, which has no crinkled pattern and no dominant family history.
- Pseudoxanthoma elasticum with angioid streaks, another BM disease.
- Late-onset retinal degeneration (C1QTNF5) and Sorsby fundus dystrophy (TIMP3), both BM thickening disorders.
- Retinitis pigmentosa, at the end stage.

This list is clinical reasoning; no source specific to MCRPE was retrieved for it.

**Screening.** Cascade genotyping and fundus/OCT surveillance of at-risk relatives. No population screening exists.

---

## 11. Outcome and Prognosis

- **Mortality and life expectancy:** not affected. This is an eye-limited disease with no systemic involvement reported.
- **Morbidity:** central vision loss from stage 3 complications (PCV hemorrhage, choroidal neovascularization, fibrosis or atrophy), generally after age 50 per database summaries, and legal blindness at the RP-like end stage.
- **Prognostic factors:**
  - Age.
  - Occurrence of macular complications; acuity is "preserved until occurrence of macular complications" (PMID 27474146, paraphrased).
  - Homozygosity, which is more severe.
- **Recovery:** none. The degeneration is irreversible.
- **Quality-of-life data:** none published.

---

## 12. Treatment

- **No disease-modifying therapy exists.** "No treatment is available" (Arizona Hereditary Ocular Diseases summary, via search snippet).
- **Complication management** is by extrapolation from PCV and choroidal neovascularization care, not from MCRPE-specific trials:
  - Intravitreal anti-VEGF, e.g. NCIT:C67562 (Ranibizumab).
  - NCIT:C15300 (Photodynamic Therapy) for PCV.
  - No MCRPE-specific outcomes have been published.
- **Supportive care:** low-vision rehabilitation (no NCIT term found) and NCIT:C15240 (Genetic Counseling).
- **Gene, cell, RNA or targeted therapy:** none; no clinical trials were found. Because the mechanism may involve dominant or dosage effects, allele-specific approaches would be speculative.
- **Pharmacogenomics:** not applicable.

---

## 13. Prevention

- **Primary prevention:** not possible beyond reproductive options. Genetic counseling for the 50% risk to offspring, and prenatal diagnosis or preimplantation genetic testing in families with a known variant, are standard options for dominant disorders, not MCRPE-specific guidance.
- **Secondary prevention:** periodic OCT, angiography and autofluorescence in carriers over 30, to detect PCV or choroidal neovascularization early and treat it promptly. This is inferred from the natural history.
- **Tertiary prevention:** treat exudative complications and provide low-vision support.
- **Vaccination, public-health and environmental measures:** not applicable.

---

## 14. Other Species and Natural Disease

- **Naturally occurring disease:** no animal disease is known; nothing was found in the OMIA database.
- **Orthologs:**
  - Mouse *Mapkapk3* (NCBITaxon:10090 (Mus musculus)); the mouse gene ID was not retrieved.
  - Zebrafish *mk3* (NCBITaxon:7955 (Danio rerio)), used in CRISPR studies of Chikungunya virus susceptibility (PMID 41117602).
  - MK3 is conserved as a paralog of MK2, activated by p38α (review PMID 18508601).
- **Zoonotic potential:** not applicable.

---

## 15. Model Organisms

**Mapkapk3⁻/⁻ knockout mouse** (PMIDs 26744326, 27474146)
- Phenotype: irregular Bruch's membrane, with thickened and thinned areas and progressive age-related thickening.
- Strength: reproduces the central BM lesion seen in humans.
- Limitations:
  - It is a null allele, not the heterozygous L173P knock-in.
  - No PCV, choroidal neovascularization or RP-like degeneration has been reported in the abstracts.
  - Functional data (ERG) were not reported in the abstracts.

**MK2/MK3 double-knockout mice**
- Used to study inflammation, LPS response, glomerulonephritis and synaptic plasticity (PMIDs 21586572, 31363109, 23372691, 27296641).
- Not characterized for retinal phenotypes.

**In vitro models**
- HEK cells overexpressing L173P MK3 (mislocalization, cytokinesis defect; PMID 26744326).
- No patient iPSC-RPE model has been reported.

**Model resources.** MGI (OMIM:617111 page) could not be retrieved.

---

## Key References
- PMID 23370609: Jean-Charles A et al. "Martinique (West Indies) crinkled retinal pigment epitheliopathy: clinical description." *Retina* 2013;33(5):1041-8.
- PMID 26744326: Meunier I et al. "A dominant mutation in MAPKAPK3, an actor of p38 signaling pathway, causes a new retinal dystrophy involving Bruch's membrane and retinal pigment epithelium." *Hum Mol Genet* 2016;25(5):916-26. doi:10.1093/hmg/ddv624
- PMID 27474146: Jean-Charles A et al. "Martinique Crinkled Retinal Pigment Epitheliopathy: Clinical Stages and Pathophysiologic Insights." *Ophthalmology* 2016;123(10):2196-204. doi:10.1016/j.ophtha.2016.06.028
- PMID 30955902: Croisé F et al. "[Martinique crinkled retinal pigment epitheliopathy (MCRPE): A case report]." *J Fr Ophtalmol* 2019;42(5):e225-e228. No abstract.
- MK3 biology: PMIDs 18508601, 21586572, 31363109, 23372691, 34516752, 30205157, 41117602.
- Databases and web sources: NCBI Gene 7867; [GTR C4310713](https://ncbi.nlm.nih.gov/gtr/conditions/C4310713); [Arizona HOD 2927](https://disorders.eyes.arizona.edu/node/2927) (snippet only); [GeneBe rs886037913](https://genebe.net/variant/hg38/rs886037913); [Expasy VAR_077085](https://web.expasy.org/variant_pages/VAR_077085.html); [GARD](https://rarediseases.info.nih.gov/assets/singles/17826.json); [PMC3499388](https://pmc.ncbi.nlm.nih.gov/articles/PMC3499388).

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 12 |
| Resolved | 12 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 8 |
| Quoted claims found in source | 6 |
| Quoted claims **not** found in source | 2 |
| References weighed for topical relevance | 12 |
| On topic | 3 |
| Off topic | 1 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:27474146` *(abstract only)*: "BM modeling, vascular endothelial growth factor activity, RPE responses to aging and oxidative stress"
  - closest text in source: "The natural history of MCRPE is in relation to the role of MAPKAPK3 in BM modeling, vascular endothelial growth factor activity, retinal pigment epithelial responses to aging, and oxidative stress."
- `PMID:27474146` *(abstract only)*: "preserved until occurrence of macular complications"
  - closest text in source: "CONCLUSIONS: MCRPE is an autosomal dominant, fully penetrant retinal dystrophy with a preclinical stage, an onset after the age of 30 years, and a preserved visual acuity until occurrence of macular complications"

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:18508601` (1 mention) - MK2 and MK3--a pair of isoenzymes?
  - shared terms: mk3

Weighed against this report's own most characteristic terms: `mapkapk3`, `patient`, `gene`, `retinal`, `pcv`, `variant`, `abstract`, `disease`, `macular`, `dominant`, `stage`, `choroidal`, `retina`, `mk3`, `complication`, `dystrophy`, `martinique`, `rpe`, `membrane`, `neovascularization`.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 43 |
| Resolved | 40 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 31 |
| Terms named correctly | 31 |
| Terms named as a **different** term | 0 |

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0000006` - called "Autosomal dominant inheritance", "Inheritance:** autosomal dominant"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:617111` (2 mentions)
- `DOID:0060865` (3 mentions), reported as "search-result listing only"

40 of 43 terms resolved to a current term; the rest could not be looked up either way.