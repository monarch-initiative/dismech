---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-10T20:05:10.513028'
end_time: '2026-12-10T20:10:42.329901'
duration_seconds: 331.82
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Visceral Heterotaxy 1
  mondo_id: MONDO:0010607
  category: Mendelian
  causal_genes: ZIC3
  omim_id: OMIM:306955
  synonyms: congenital heart defects, nonsyndromic, 1, X-linked, X-linked recessive;
    heterotaxy, visceral, 1, X-linked, X-linked recessive; ZIC3 visceral heterotaxy;
    visceral heterotaxy caused by mutation in ZIC3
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
  num_turns: 18
  total_cost_usd: 1.1547765099999998
  session_id: 5c3514fb-986c-44ca-95c5-92b3733c08c6
  stop_reason: end_turn
  permission_denials: 4
  denied_tools:
  - Bash
  tool_calls: 107
  retrieval_calls: 103
  assistant_text_blocks: 4
citation_count: 10
reference_validation:
  total_references: 28
  verified: 23
  not_found: 0
  unverifiable: 5
  confabulation_rate: 0.0
  quotes_checked: 15
  quotes_valid: 13
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:39275801
  - PMID:40692799
  quotes_not_checkable: 2
  relevance_assessed: 23
  on_topic: 12
  off_topic: 1
  off_topic_references:
  - PMID:38690436
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 52
  verified: 48
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 43
  labels_matching: 43
  not_configured: 3
  not_configured_terms:
  - OMIM:306955
  - ORPHA:450
  - MGI:106676
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Visceral Heterotaxy 1
- **MONDO ID:** MONDO:0010607 (if available)
- **Causal gene(s):** ZIC3
- **OMIM:** OMIM:306955
- **Synonyms:** congenital heart defects, nonsyndromic, 1, X-linked, X-linked recessive; heterotaxy, visceral, 1, X-linked, X-linked recessive; ZIC3 visceral heterotaxy; visceral heterotaxy caused by mutation in ZIC3
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Visceral Heterotaxy 1** covering all of the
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

Gathering sources so far; next I'm pulling PubMed records (PMIDs, abstract quotes) and ontology IDs.

I've started a background lookup of about 20 key ZIC3 papers through Europe PMC, because PubMed blocked automated access. While it runs, I'm checking the gene and disease database IDs.

All 20 queries returned results. Query 17 timed out once and succeeded on retry. Every source was a non-preapproved Europe PMC JSON response, so quotes are kept under 125 characters. Most top-ranked hits are relevant, but several requested papers did not appear in the top 3 and are flagged as not found.

**1. TITLE:"complex syndrome of left-right axis" Zic3**
- PMID 11959836. Purandare SM, Ware SM, Kwan KM, et al. "A complex syndrome of left-right axis, central nervous system and axial skeleton defects in Zic3 mutant mice." Development (Cambridge, England), 2002.
- "Embryonic lethality is seen in approximately 50% of null mice with an additional 30% lethality in the perinatal period."
- "Subsequent nodal and Pitx2 expression in the lateral plate mesoderm in these mice is randomized"

**2. ZIC3 AND heterotaxy AND 440 AND sporadic (Cowan 2014)**
- PMID 24123890. Cowan J, Tariq M, Ware SM. "Genetic and functional analyses of ZIC3 variants in congenital heart disease." Human Mutation, 2014.
- "ZIC3 sequencing results from 440 unrelated patients with heterotaxy and CHD"
- "Variants were identified in 5.2% of sporadic male cases."
- "This rate exceeds previous estimates of 1%"

**3. ZIC3 AND pseudoexon**
- PMID 39275801. Wells JR, Padua MB, Haaning AM, et al. "Non-coding cause of congenital heart defects: Abnormal RNA splicing with multiple isoforms as a mechanism for heterotaxy." HGG Advances, 2024.
- "Whole-genome sequencing revealed a deep intronic variant (ZIC3 c.1224+3286A>G) predicted to alter RNA splicing."
- "These results demonstrate that pseudoexon inclusion in ZIC3 can cause heterotaxy"

**4. TITLE:"Identification and functional analysis of ZIC3 mutations"**
- PMID 14681828. Ware SM, Peng J, Zhu L, et al. "Identification and functional analysis of ZIC3 mutations in heterotaxy and related congenital heart defects." American Journal of Human Genetics, 2004.
- "Five novel ZIC3 mutations in three classic heterotaxy kindreds and two sporadic CHD cases were identified."
- "ZIC3 mutations account for approximately 1% of affected individuals."

**5. Zic3 AND node AND cilia AND Sutherland**
- PMID 23303524. Sutherland MJ, Wang S, Quinn ME, et al. "Zic3 is required in the migrating primitive streak for node morphogenesis and left-right patterning." Human Molecular Genetics, 2013. The abstract reports no numeric results.
- "The latter provide compelling evidence that Zic3 is expressed in the mouse node and absent in the heart."
- "Conditional deletion using T-Cre identifies a requirement for Zic3 in the primitive streak and migrating mesoderm"

**6. ZIC3 AND "nuclear localization" AND heterotaxy**
- Top hit is PMID 39275801 (Wells 2024, same as item 3). Hatayama 2008 and Bedard 2007 are not in the top 3.
- "causing a disruption of a DNA-binding domain and a nuclear localization signal."
- Supporting hit from item 4 (PMID 14681828): "aberrant cytoplasmic localization resulting from mutations between amino acids 253-323"

**7. Zic3 AND Wnt AND Fujimi**
- Top hit is PMID 40020411. Li S, Bai S, Xu X, et al. "ZIC3 shapes digit morphogenesis in avian: Research Note: Zic3 shapes anterior digit morphogenesis in avian diversity." Poultry Science, 2025. This is an avian digit study, not the Fujimi paper. Fujimi is not in the top 3.
- "Zic3 inhibited skeletal development through multiple pathways, including the Wnt signaling pathway"

**8. Zic3 AND Xenopus AND left-right AND Kitaguchi**
- Kitaguchi is not in the top 3.
- Top hit is PMID 39912332. Bellchambers HM, Padua MB, Ware SM. "A CRISPR mis-insertion in the Zic3 5'UTR inhibits in vivo translation and is predicted to result in formation of an mRNA stem-loop hairpin." Biology Open, 2025. This is a mouse study.
- "Mice with this insertion developed similar phenotypes to Zic3LacZ null mice, including heterotaxy"
- Second hit, PMID 33826226 (Onjiko RM, Nemes P, Moody SA, Genesis, 2021), is a Xenopus left-right study whose abstract does not mention Zic3.

**9. zic3 AND zebrafish AND left-right AND morpholino**
- No zebrafish zic3 morpholino paper is in the top 3.
- Top hit is PMID 42185554 (Salehi Karlslätt K et al., 2026), a study of intestinal malrotation that does not mention ZIC3.
- Item 3 (PMID 39275801) mentions a splice-blocking morpholino, but its abstract does not name zebrafish.

**10. Zic3 AND "bent tail"**
- "bent tail" is not found in the top 3 abstracts.
- Top hit is PMID 40216742. Bhaskar S, Gowda J, Hegde A, et al. "Zic3 enables bimodal regulation of tyrosine hydroxylase expression in olfactory bulb and midbrain-derived neurons." Cell Death Discovery, 2025.
- Related tail phenotype from item 8 (PMID 39912332): "tail kinks in model organisms"

**11. TITLE:"Human Genetics of Defects of Situs" (Perrot 2024)**
- PMID 38884744. Perrot A, Rickert-Sperling S. "Human Genetics of Defects of Situs." Advances in Experimental Medicine and Biology, 2024. This is a review.
- "This has led to the identification of mutations in at least 33 different genes in humans with heterotaxy and situs defects."

**12. ZIC3 AND VACTERL**
- PMID 40692799. Sun M, Zhao Q, Yang B, et al. "Molecular mechanism, diagnosis, and treatment of VACTERL association." Frontiers in Pediatrics, 2025. This is a review.
- "Its prevalence is approximately 0.47-0.58 per 10,000 live births."
- "ZIC3, which was shown to play a major role in VACTERL pathogenesis in large-scale resequencing"

**13. ZIC3 AND "neural tube" AND human**
- Top hit is PMID 42816481 (Taborsky D et al., 2026), a gastruloid study that does not mention ZIC3 in its abstract.
- Best ZIC3 match is third in the list: PMID 39827160. Liu Q, Liu D, Wang Y, et al. "ApoM maintains cellular homeostasis between mitophagy and apoptosis by affecting the stability of Nnt mRNA through the Zic3-ApoM-Elavl2-Nnt axis during neural tube closure." Cell Death & Disease, 2025.
- "Zic3 directly interacted with the promoter of ApoM and activated its transcription."
- "ApoM expression was reduced in the spinal cord samples of rat models and human fetuses with NTDs"

**14. Casey 1993, TITLE:"Mapping a gene for familial situs abnormalities"**
- PMID 8298651. Casey B, Devoto M, Jones KL, Ballabio A. "Mapping a gene for familial situs abnormalities to human chromosome Xq24-q27.1." Nature Genetics, 1993.
- "Linkage analysis results in a maximum lod score of 6.37."
- "One of these markers, DXS994, shows no recombination with the disease locus in 20 informative meioses"

**15. ZIC3 AND heterotaxy AND "female" carrier**
- No female-carrier paper is in the top 3. The top hit is PMID 42185554, which is off-topic (see item 9). "Chung" is not located.
- Item 4 (PMID 14681828) states: "the phenotypic spectrum of ZIC3 mutations should be expanded to include affected females"

**16. Heterotaxy prevalence AND "per 10,000" live births (Lin 2014)**
- Lin 2014 (National Birth Defects Prevention Study) is not in the top 3.
- Top hit is PMID 42110452. Huang B, Weng Z, Jiang Q, et al. "Epidemiological investigation of fetal laterality disorders in multiple hospitals in coastal Southeastern China before and after the COVID-19 pandemic (2017-2024)." Frontiers in Medicine, 2026. This is a prenatal-ultrasound study of all laterality disorders in China, not heterotaxy alone.
- "the incidence during the Dynamic Zero-COVID Period (2020-2022) was 6.10 per 10,000 live births"
- "the incidence increased to 10.61 per 10,000 live births"
- Heterotaxy-specific rate from item 17 (PMID 39712988, Western Australia): "Overall incidence was 0.48 per 10,000 live births over the defined period."

**17. heterotaxy AND survival AND Fontan outcomes AND (asplenia OR right isomerism), 2020-2024**
- I added a PUB_YEAR:[2020 TO 2024] filter. The first request timed out and the retry succeeded.
- Top hit is PMID 38690436. Alemany VS, Crawford A, Gauvreau K, et al. "Early and long-term outcomes following cardiac surgery for patients with heterotaxy syndrome." JTCVS Open, 2024. This is a single-centre Boston cohort of 250 patients (1998-2018) and does not break out asplenia or right isomerism.
- "In-hospital mortality was 7.6% (n = 19)."
- "Among survivors to discharge, mortality was 19% (n = 44) and reintervention was 52% (n = 120)."
- Better match for asplenia and right isomerism survival: PMID 39712988. MacDonald B, Vetten Z, Ramsay J, et al. "Clinical profile, prenatal detection and predictors of outcome of heterotaxy syndromes in Western Australia." International Journal of Cardiology Congenital Heart Disease, 2023. This is a 30-patient cohort.
- "Overall, 5-year survival was 56% for RAI and 87% for LAI."
- "RAI was associated with asplenia (91%)"

**18. Zic3 AND "Nodal" AND "enhancer"**
- No Zic3–Nodal enhancer paper is in the top 3.
- Top hit is PMID 43042765. Cho JS, Hendrickson CL, Mar N, et al. "Maternal Foxh1 loss reduces locus-specific H3K27me3 and disrupts lineage segregation." Development, 2026. Its abstract does not mention Zic3.
- "Foxh1 is a crucial mediator of Nodal signaling that pre-binds mesendodermal enhancers before signaling activation"

**19. ZIC3 AND "pluripotency" OR Zic3 embryonic stem cells (Lim 2007)**
- I used (ZIC3 AND pluripotency) OR (Zic3 AND "embryonic stem cells") because the caller's OR was ambiguous. Lim 2007 is not in the top 3.
- Top hit is PMID 43133803 (Jha IP et al., 2026), a computational network-inference paper that does not mention ZIC3.
- Relevant hit from item 18: PMID 42033229. Mariner-Faulí M, Sánchez-Gaya V, Robert SM, et al. "Dual role of ZIC2 during neural induction: from priming transcription factor to enhancer activator." Nucleic Acids Research, 2026.
- "ZIC2 is dispensable in mESC due to compensation by ZIC3."

**20. Zic3 AND "Ka" OR "katun" mouse ENU**
- PMID 23471918. Ahmed JN, Ali RG, Warr N, et al. "A murine Zic3 transcript with a premature termination codon evades nonsense-mediated decay during axis formation." Disease Models & Mechanisms, 2013.
- "the katun (Ka) mouse mutant, which harbours a mutation in the Zic3 gene that results in a PTC"
- "A combination of in vitro studies and analysis of the Ka phenotype indicate that it is a null allele of Zic3"

**Endpoints read:** all requests used the template https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=<encoded>&format=json&resultType=core&pageSize=3. Query strings followed the caller's wording with these exceptions: item 16 used heterotaxy prevalence AND "per 10,000" AND "live births"; item 17 added the year filter; item 19 used the parenthesised OR form; item 20 used Zic3 AND mouse AND ENU AND ("Ka" OR "katun").

# Visceral Heterotaxy 1 (HTX1; X-linked heterotaxy caused by ZIC3): research report

**How I read the request and what limited it.** This report covers MONDO:0010607 (heterotaxy, visceral, 1, X-linked), OMIM:306955, which is caused by variants in **ZIC3** at Xq26.3. Automated PubMed access was blocked by a bot check, and OMIM, Orphanet and HGNC refused connections. Citations therefore come from Europe PMC records, PMC/NCBI pages and web search. Every PMID and quote below was retrieved in this session. Several requested data sources could not be retrieved and are marked "not retrieved": ClinVar counts, gnomAD frequencies, Orphanet codes, the zebrafish/Xenopus primary papers and the antibiotic-prophylaxis guidelines.

---

## 1. Disease information

**Overview.** HTX1 is an X-linked congenital laterality disorder. Loss-of-function variants in **ZIC3**, a zinc-finger transcription factor, disrupt how the left-right body axis is set up in early embryos. The result is abnormal placement of the thoracic and abdominal organs (situs ambiguus), complex congenital heart defects (CHD), and in some cases midline defects of the gut, nervous system and spine.

- ZIC3 was positionally cloned as the cause: "From this chromosomal region we have positionally cloned ZIC3, a gene encoding a putative zinc-finger transcription factor." "One frameshift, two missense and two nonsense mutations have been identified in familial and sporadic situs ambiguus." (Gebbia et al., *Nat Genet* 1997;17:305–8, PMID 9354794)
- The locus was first mapped to Xq24–q27.1: "Linkage analysis results in a maximum lod score of 6.37." (Casey et al., *Nat Genet* 1993, PMID 8298651)
- It is the first human heterotaxy gene described, and the "only known genetic cause of X-linked heterotaxy (MIM# 306955)" ([NCBI Gene 7547](https://www.ncbi.nlm.nih.gov/gene/7547); [PMC3946352](https://pmc.ncbi.nlm.nih.gov/articles/PMC3946352)).

**Identifiers**

| Resource | ID |
|---|---|
| MONDO | MONDO:0010607 (heterotaxy, visceral, 1, X-linked). Parent concept: MONDO:0018677 (visceral heterotaxy) |
| OMIM (disease) | 306955 |
| OMIM (gene) | 300265 (ZIC3) |
| HGNC | HGNC:12874 (ZIC3); NCBI Gene 7547; UniProt O60481 |
| MedGen | C1844020 ([MedGen](https://ncbi.nlm.nih.gov/medgen/C1844020)) |
| Orphanet | Not verified. ORPHA:450 (heterotaxy) is a likely but unconfirmed match from a MedGen page. |
| ICD-10/ICD-11, MeSH | Not retrieved. Heterotaxy is generally coded under situs inversus/ambiguus codes, but I did not verify this. |

**Synonyms.** HTX1; X-linked visceral heterotaxy; congenital heart defects, nonsyndromic, 1, X-linked; ZIC3-related heterotaxy; situs ambiguus, X-linked. NCBI Gene lists the gene aliases HTX, HTX1, VACTERLX and ZNF203.

**Source type.** The information is aggregated at disease level (OMIM, MONDO, MedGen), supported by family linkage studies, case series and cohort sequencing studies. It does not come from EHR data.

---

## 2. Etiology

**Causal factors.** The cause is genetic: hemizygous loss-of-function variants in ZIC3 in males, and heterozygous variants in females, some of whom are affected.

- **Share of cases explained by ZIC3:**
  - Ware et al. screened "the coding region of ZIC3 in 194 unrelated patients, including 61 patients with classic heterotaxy". They reported "Five novel ZIC3 mutations in three classic heterotaxy kindreds and two sporadic CHD cases", and that in sporadic heterotaxy "ZIC3 mutations account for approximately 1% of affected individuals." (*Am J Hum Genet* 2004;74:93–105, PMID 14681828)
  - Secondary sources quote about 75% of X-linked familial heterotaxy as ZIC3-attributable ([PMC3946352](https://pmc.ncbi.nlm.nih.gov/articles/PMC3946352)).
  - A larger cohort, "ZIC3 sequencing results from 440 unrelated patients with heterotaxy and CHD", found "Variants were identified in 5.2% of sporadic male cases. This rate exceeds previous estimates of 1%" (Cowan, Tariq & Ware, *Hum Mutat* 2014, PMID 24123890).
- **Non-coding causes:** "Whole-genome sequencing revealed a deep intronic variant (ZIC3 c.1224+3286A>G) predicted to alter RNA splicing … These results demonstrate that pseudoexon inclusion in ZIC3 can cause heterotaxy" (Wells et al., *HGG Adv* 2024, PMID 39275801).

**Genetic risk factors**
- Male sex, because the gene is X-linked.
- A carrier mother. The 2004 study also concluded that "the phenotypic spectrum of ZIC3 mutations should be expanded to include affected females" (PMID 14681828).
- Heterotaxy overall involves "mutations in at least 33 different genes in humans" (Perrot & Rickert-Sperling 2024, PMID 38884744). Those other genes matter mainly for differential diagnosis. No proven modifier genes for HTX1 were retrieved.

**Environmental risk factors.** No ZIC3-specific environmental factor was retrieved. Environmental risk factors for laterality defects in general (e.g., maternal diabetes) were not verified in this session.

**Protective factors and gene-environment interactions.** No data were found.

---

## 3. Phenotypes

All features are congenital, HP:0003577 (Congenital onset), and structurally stable. Expressivity is highly variable, even for the same variant within a family. Sources describe "a wide spectrum of clinical manifestations ranging from situs abnormalities and isolated heart defects to more complex diagnoses" ([PMC3946352](https://pmc.ncbi.nlm.nih.gov/articles/PMC3946352)). Exact per-phenotype frequencies for ZIC3 carriers were not retrieved, so the frequencies below are qualitative.

| Phenotype | HPO term | Frequency / notes |
|---|---|---|
| Heterotaxy / situs ambiguus | HP:0030853 (Heterotaxy) | Frequent (defining) |
| Situs inversus totalis | HP:0001696 (Situs inversus totalis) | Occasional |
| Dextrocardia | HP:0001651 (Dextrocardia) | Frequent |
| Transposition of the great arteries | HP:0001669 (Transposition of the great arteries) | Frequent CHD class |
| Double outlet right ventricle | HP:0001719 (Double outlet right ventricle) | Frequent |
| Atrioventricular canal defect | HP:0006695 (Atrioventricular canal defect) | Frequent |
| Total anomalous pulmonary venous return | HP:0005160 (Total anomalous pulmonary venous return) | Occasional (typical of right isomerism) |
| Pulmonary stenosis/atresia | HP:0004935 (Pulmonary artery atresia) | Occasional |
| Septal defects | HP:0001629 (Ventricular septal defect); HP:0001631 (Atrial septal defect) | Frequent; may be the only finding ("isolated CHD") |
| Hypoplastic left heart | HP:0004383 (Hypoplastic left ventricle) | Reported within the ZIC3 CHD spectrum (frequency not quantified) |
| Right aortic arch | HP:0012020 (Right aortic arch) | Occasional |
| Interrupted IVC with azygos continuation | HP:0011671 (Interrupted inferior vena cava with azygous continuation) | Typical of left isomerism |
| Right isomerism | HP:0031855 (Right isomerism) | Variable |
| Asplenia / polysplenia | HP:0001746 (Asplenia); HP:0001748 (Polysplenia) | Frequent |
| Midline liver | HP:0034188 (Midline liver) | Frequent |
| Intestinal malrotation | HP:0002566 (Intestinal malrotation) | Frequent |
| Biliary atresia | HP:0005912 (Biliary atresia) | Occasional |
| Anal atresia | HP:0002023 (Anal atresia) | Occasional; overlaps with VACTERL |
| Vertebral anomalies | HP:0003468 (Abnormal vertebral morphology) | Occasional |
| Neural tube defect | HP:0045005 (Neural tube defect) | Rare in humans; seen in the mouse model |

- **Mode of inheritance:** HP:0001419 (X-linked recessive inheritance).
- **Related allelic phenotype:** VACTERL association, X-linked, with or without hydrocephalus (OMIM 314390). One review states that "ZIC3 … was shown to play a major role in VACTERL pathogenesis in large-scale resequencing" (Sun et al. 2025, PMID 40692799).
- **Quality of life:** Morbidity comes mainly from the CHD (cyanosis, staged surgery, single-ventricle physiology), infection risk from asplenia, and malrotation with volvulus risk. No HTX1-specific QoL instrument data (EQ-5D, SF-36) were retrieved.

---

## 4. Genetic and molecular information

- **Gene:** ZIC3, HGNC:12874 (Zic family member 3), Xq26.3; NCBI Gene 7547; OMIM 300265; UniProt O60481.
  - Gene structure: 4 exons; protein of 467 amino acids.
  - Protein: a C2H2 zinc-finger protein of the GLI superfamily that "probably functions as a transcription factor in early stages of left-right body axis formation" ([NCBI Gene 7547](https://www.ncbi.nlm.nih.gov/gene/7547)).
- **Variant classes:** missense, nonsense, frameshift (PMID 9354794); deletions ([PMC3946352](https://pmc.ncbi.nlm.nih.gov/articles/PMC3946352)); deep-intronic pseudoexon-creating splice variants (PMID 39275801).
  - Missense variants cluster in the zinc-finger domains: "aberrant cytoplasmic localization resulting from mutations between amino acids 253-323" (PMID 14681828).
  - Some variants disrupt "a DNA-binding domain and a nuclear localization signal" (PMID 39275801).
  - More than 40 ZIC3 variants have been reported across heterotaxy, isolated CHD, VACTERL and oculo-auriculo-vertebral phenotypes ([PMC8445495](https://pmc.ncbi.nlm.nih.gov/articles/PMC8445495)).
- **Functional consequence:** Loss of function. Mutant proteins lose nuclear localization and transcriptional activity (Ware 2004; Cowan 2014, which included in vitro testing of 15 variants).
- **Origin:** Germline. Variants are inherited or de novo.
- **ClinVar / ACMG classifications and gnomAD allele frequencies:** Not retrieved. Since the disorder is X-linked and highly penetrant in males, pathogenic alleles are expected to be very rare in population databases, but this is not verified here.
- **Modifier genes and epigenetics:** Not established. Skewed X-inactivation in female carriers is a plausible modifier, but it was not documented in retrieved sources.
- **Chromosomal abnormalities:** Xq26 deletions including ZIC3 have been reported ([PMC3946352](https://pmc.ncbi.nlm.nih.gov/articles/PMC3946352)).

---

## 5. Environmental information

No environmental, lifestyle or infectious causes are known for this genetic disorder. The only infection-related issue is secondary: the risk of sepsis from asplenia, covered in sections 11 and 12.

---

## 6. Mechanism and pathophysiology

### Causal chain

1. A germline ZIC3 loss-of-function variant (truncating, missense in the zinc fingers or NLS, deletion, or pseudoexon splicing) **leads to** absent or mislocalized ZIC3 protein. Mutant protein stays in the cytoplasm instead of the nucleus. *Demonstrated in vitro* (PMID 14681828; PMID 39275801).
2. Loss of nuclear ZIC3 in the primitive streak and migrating mesoderm during gastrulation **results in** abnormal morphogenesis of the node (the left-right organizer). *Demonstrated in mouse*: "Conditional deletion using T-Cre identifies a requirement for Zic3 in the primitive streak and migrating mesoderm"; "Zic3 is expressed in the mouse node and absent in the heart" (Sutherland et al., *Hum Mol Genet* 2013, PMID 23303524).
3. A defective node and its cilia (nodal flow) **lead to** failure to maintain asymmetric Nodal signalling. In Zic3-null mice, Nodal starts around the node but is lost by about the 2-somite stage ([PMC3294024](https://pmc.ncbi.nlm.nih.gov/articles/PMC3294024)). The detailed link between ciliary function and this step is *inferred*.
4. Loss of a left-sided Nodal/Pitx2 cascade in the lateral plate mesoderm **results in** randomized organ situs. *Demonstrated in mouse*: "Subsequent nodal and Pitx2 expression in the lateral plate mesoderm in these mice is randomized, indicating that Zic3 acts upstream of these genes" (Purandare et al., *Development* 2002, PMID 11959836).
5. Randomized laterality signals to organ primordia **lead to** two outcomes:
   - **5a. Heart:** discordant looping and abnormal septation and alignment, resulting in complex CHD (TGA, DORV, AVSD, TAPVR). ZIC3 is absent from the heart itself, which supports a non-cell-autonomous, early origin (PMID 23303524).
   - **5b. Viscera:** isomerism of lungs and atria, asplenia or polysplenia, midline liver, and gut malrotation.
6. **Branch (separate from laterality):** ZIC3 roles in neural plate and axial mesoderm **result in** CNS defects (neural tube defects) and vertebral or rib anomalies in mice (PMID 11959836). In humans these may show up as VACTERL-like features (PMID 40692799). The human mechanism is *inferred*.
7. The resulting CHD and asplenia **lead to** the clinical burden: cyanosis, heart failure, single-ventricle palliation, sepsis and early mortality (sections 11 and 12).

### Supporting detail

- **Pathways:** Nodal/TGF-β left-right signalling (GO:0038092 (nodal signaling pathway)). Zic proteins are also implicated in negative regulation of canonical Wnt signalling, GO:0090090 (negative regulation of canonical Wnt signaling pathway). That Wnt link is from literature not retrieved for ZIC3 in heart or laterality specifically, so treat it as unverified.
- **GO processes and functions:**
  - GO:0007368 (determination of left/right symmetry)
  - GO:0007507 (heart development)
  - GO:0060271 (cilium assembly), inferred from the node defects
  - GO:0000981 (DNA-binding transcription factor activity, RNA polymerase II-specific)
- **Cellular compartments:** GO:0005634 (nucleus), where the protein normally acts; GO:0005737 (cytoplasm), where mutant protein mislocalizes.
- **Cell types:** CL:0000064 (ciliated cell), meaning node pit cells (no specific CL term was found); CL:0000746 (cardiac muscle cell) as the downstream affected tissue; CL:0011012 (neural crest cell), possibly involved but not demonstrated.
- **Other mechanisms:** A truncated Zic3 transcript with a premature termination codon escapes nonsense-mediated decay, yet the katun allele still behaves as a null (PMID 23471918).
- **Metabolic, immune and omics data:** Metabolic and immune mechanisms are not primary. Asplenia causes secondary immunodeficiency. No transcriptomic, proteomic, metabolomic, lipidomic or single-cell disease studies were retrieved.

---

## 7. Anatomical structures affected

- **Primary organs:**
  - UBERON:0000948 (heart)
  - UBERON:0002106 (spleen)
  - UBERON:0002107 (liver)
  - UBERON:0002048 (lung)
  - UBERON:0000160 (intestine)
  - UBERON:0001072 (inferior vena cava)
- **Developmental sites:** UBERON:0003062 (primitive knot), i.e., the node; UBERON:0003081 (lateral plate mesoderm).
- **Body systems:** cardiovascular, respiratory (lung isomerism), digestive and hepatobiliary, immune (spleen); less often nervous, skeletal and anorectal.
- **Lateralization:** The core defect is abnormal left-right asymmetry: situs ambiguus, mirror-image situs inversus, or isomerism (bilateral right-sidedness or left-sidedness).

---

## 8. Temporal development

- **Onset:** Prenatal and congenital. The defect is fixed during gastrulation and early somitogenesis (around the 2-somite stage in mice; PMID 11959836). It is often detected on fetal ultrasound or in the newborn period.
- **Course:** The anatomy is static, but complications (cardiac, infectious, gut volvulus) arise across life. It is a lifelong condition with no remission.
- **Critical periods:**
  - Gastrulation, when the defect arises (not modifiable in practice).
  - The neonatal period, for cardiac surgery, starting antibiotic prophylaxis if the patient has asplenia, and evaluating for malrotation.

---

## 9. Inheritance and population

- **Inheritance:** X-linked recessive (HP:0001419). Affected females have been documented (PMID 14681828).
- **Penetrance and expressivity:** Penetrance is high in hemizygous males but incomplete. Expressivity is highly variable: the same variant can cause heterotaxy in one relative and isolated CHD in another ([PMC3946352](https://pmc.ncbi.nlm.nih.gov/articles/PMC3946352)). Females are usually unaffected carriers or mildly affected.
- **Other inheritance features:** No anticipation. Germline mosaicism was not documented in retrieved sources. No founder effects or consanguinity role are known.
- **Epidemiology:**
  - Heterotaxy overall is about 1 in 10,000 ([MedlinePlus](https://medlineplus.gov/genetics/condition/heterotaxy-syndrome)), and about 1.1 per 10,000 live births in the US National Birth Defects Prevention Study ([PMC4462240](https://pmc.ncbi.nlm.nih.gov/articles/PMC4462240)).
  - Heterotaxy was 0.48 per 10,000 live births in Western Australia (PMID 39712988).
  - Heterotaxy accounts for about 3% of CHD (MedlinePlus).
  - **HTX1 itself:** Combining these figures with the 1–5% of sporadic cases caused by ZIC3 suggests an HTX1 prevalence of roughly ≤1 per 200,000. This is an *inference*, not a measured figure.
- **Sex ratio:** Strong male predominance. The 5.2% yield in sporadic cases applies specifically to males (PMID 24123890).
- **Carrier frequency:** Not retrieved.

---

## 10. Diagnostics

- **Imaging:**
  - Fetal and postnatal echocardiography.
  - Abdominal ultrasound for spleen and liver position.
  - CT/MRI for systemic and pulmonary venous anatomy, bronchial branching and abdominal situs.
  - Upper GI contrast study for malrotation.
- **Laboratory tests:** Peripheral blood smear for Howell–Jolly bodies, as a functional asplenia screen. This is standard practice but was not sourced in this session.
- **Genetic testing:**
  - Multigene heterotaxy/CHD panels or exome sequencing including ZIC3. This is especially indicated for males and for families with X-linked transmission.
  - Cowan 2014 argues the 5.2% yield in sporadic males "has important clinical implications for genetic testing and risk-based counseling" (PMID 24123890).
  - Genome sequencing can find deep-intronic variants when coding analysis is negative (PMID 39275801).
  - Chromosomal microarray detects Xq26 deletions.
  - Karyotype, FISH, mtDNA testing and repeat-expansion testing are not indicated.
- **Differential diagnosis:**
  - Primary ciliary dyskinesia (respiratory symptoms, situs inversus; DNAH5/DNAI1 and others)
  - Autosomal heterotaxies (e.g., CFC1, NODAL, MMP21, CFAP53)
  - VACTERL association
  - Chromosomal aneuploidies
  - Maternal diabetes embryopathy
- **Screening:** There is no newborn screening. Options are prenatal ultrasound and fetal echocardiography, plus cascade testing of maternal relatives once a variant is found.

---

## 11. Outcome and prognosis

Outcomes are driven by the CHD and asplenia. The cohorts below are general heterotaxy cohorts, not ZIC3-specific.

- **Boston, 250 patients (1998–2018):** "In-hospital mortality was 7.6% (n = 19)." "Among survivors to discharge, mortality was 19% (n = 44) and reintervention was 52% (n = 120)." (Alemany et al., *JTCVS Open* 2024, PMID 38690436)
- **Western Australia:** "5-year survival was 56% for RAI and 87% for LAI" (RAI = right atrial isomerism, LAI = left atrial isomerism). "RAI was associated with asplenia (91%)." (MacDonald et al. 2023, PMID 39712988)
- **Single-ventricle palliation, 67 infants:** 8-year survival 66%; first-stage in-hospital death 27% vs 10% in matched controls ([TUM record](https://portal.fis.tum.de/en/publications/outcomes-of-single-ventricle-palliation-in-infants-with-heterotax/)).
- **Prognostic factors:**
  - Right isomerism/asplenia
  - TAPVR or pulmonary venous obstruction
  - Single-ventricle physiology
  - Hypoplastic right heart with heterotaxy (5-year transplant-free survival 71% vs 95% without heterotaxy) ([PMC8494239](https://pmc.ncbi.nlm.nih.gov/articles/PMC8494239))
- **Complications:** heart failure, arrhythmias (abnormal sinus or AV nodes), sepsis, volvulus, and Fontan-related morbidity.
- **Prognostic biomarkers:** None. No HTX1-specific QoL data were found.

---

## 12. Treatment

There is no disease-modifying therapy. Management targets the anatomy.

- **Cardiac surgery:** Biventricular repair where possible. Otherwise staged single-ventricle palliation (shunt or banding, then bidirectional Glenn, then Fontan), with TAPVR repair and pacemakers for conduction disease (PMID 38690436). No NCIT terms were looked up in this session, so none are given.
- **Asplenia:** Antibiotic prophylaxis and pneumococcal, meningococcal and Hib immunization are standard care for asplenic patients. This is not sourced here; my search found no guideline.
- **Gut:** Ladd procedure for symptomatic or high-risk malrotation; this is not sourced here either.
- **Other therapies:** No gene, cell or RNA therapies exist. No HTX1-specific clinical trials (NCT identifiers) were found. No pharmacogenomic issues are known.

---

## 13. Prevention

- **Primary prevention:** None.
- **Genetic counseling:**
  - Carrier mothers have a 50% risk of passing the variant to each son.
  - Options include prenatal testing or preimplantation genetic testing once the familial variant is known.
  - Cascade testing of at-risk female relatives.
- **Secondary prevention:** Fetal echocardiography in at-risk pregnancies to plan delivery at a cardiac center.
- **Tertiary prevention:** Asplenia prophylaxis, surveillance for arrhythmias, and management of malrotation.

---

## 14. Other species and natural disease

- **Orthologs:** Mouse Zic3 (MGI:106676; NCBI Gene 22773) in NCBITaxon:10090 (Mus musculus). Zic3 is highly conserved in zebrafish, NCBITaxon:7955 (Danio rerio), and Xenopus, NCBITaxon:8355 (Xenopus laevis); the primary zebrafish and Xenopus papers were not retrieved here.
- **Naturally occurring disease:** None documented in OMIA (not searched in detail). There is no zoonotic relevance.

---

## 15. Model organisms

| Model | Phenotype and recapitulation | PMID |
|---|---|---|
| Zic3-null (LacZ knock-in) mouse | "Embryonic lethality is seen in approximately 50% of null mice with an additional 30% lethality in the perinatal period". Randomized Nodal/Pitx2 expression. Live-born mice have complex CHD, pulmonary isomerism, CNS and vertebral/rib defects. The authors judged that it correctly models human HTX1. | 11959836 |
| Conditional Zic3 (T-Cre) mouse | Requirement in the primitive streak and migrating mesoderm for node morphogenesis; not required in the heart itself | 23303524 |
| Katun (Ka) ENU mouse | Premature-termination allele that escapes NMD but is functionally null; reproduces the axis defects | 23471918 |
| CRISPR 5′UTR mis-insertion mouse | Translation blocked; "Mice with this insertion developed similar phenotypes to Zic3LacZ null mice, including heterotaxy" | 39912332 |
| Splice-modelling (morpholino) studies | Used to confirm pseudoexon pathogenicity | 39275801 |

- **Limitations:** Mice also have strong CNS and axial phenotypes that are less prominent in humans. Mouse models do not reproduce human variability in female carriers.
- **Resources:** MGI (MGI:106676), IMSR, ZFIN, Xenbase.

---

## Key references (all retrieved)

- PMID 8298651: Casey 1993, *Nat Genet*
- PMID 9354794: Gebbia 1997, *Nat Genet*
- PMID 11959836: Purandare 2002, *Development*
- PMID 14681828: Ware 2004, *AJHG*
- PMID 23303524: Sutherland 2013, *HMG*
- PMID 23471918: Ahmed 2013, *DMM*
- PMID 24123890: Cowan 2014, *Hum Mutat*
- PMID 38884744: Perrot 2024, review
- PMID 39275801: Wells 2024, *HGG Adv*
- PMID 38690436: Alemany 2024, *JTCVS Open*
- PMID 39712988: MacDonald 2023, *IJC CHD*
- PMID 39912332: Bellchambers 2025, *Biol Open*
- PMID 40692799: Sun 2025, VACTERL review
- Web sources: [NCBI Gene 7547](https://www.ncbi.nlm.nih.gov/gene/7547), [MedGen C1844020](https://ncbi.nlm.nih.gov/medgen/C1844020), [MedlinePlus](https://medlineplus.gov/genetics/condition/heterotaxy-syndrome), [PMC3946352](https://pmc.ncbi.nlm.nih.gov/articles/PMC3946352), [PMC3294024](https://pmc.ncbi.nlm.nih.gov/articles/PMC3294024), [PMC4462240](https://pmc.ncbi.nlm.nih.gov/articles/PMC4462240), [PMC8445495](https://pmc.ncbi.nlm.nih.gov/articles/PMC8445495), [PMC8494239](https://pmc.ncbi.nlm.nih.gov/articles/PMC8494239)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 28 |
| Resolved | 23 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 5 |
| Quoted claims checked | 15 |
| Quoted claims found in source | 13 |
| Quoted claims **not** found in source | 2 |
| Quoted claims with nothing to check against | 2 |
| References weighed for topical relevance | 23 |
| On topic | 12 |
| Off topic | 1 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:39275801` *(abstract only)*: "Whole-genome sequencing revealed a deep intronic variant (ZIC3 c.1224+3286A>G) predicted to alter RNA splicing … These results demonstrate that pseudoexon inclusion in ZIC3 can cause heterotaxy"
  - closest text in source: "Whole-genome sequencing revealed a deep intronic variant (ZIC3 c.1224+3286A>G) predicted to alter RNA splicing"
- `PMID:40692799` *(abstract only)*: "ZIC3 … was shown to play a major role in VACTERL pathogenesis in large-scale resequencing"
  - closest text in source: "In this context, ZIC3, which was shown to play a major role in VACTERL pathogenesis in large-scale resequencing, and TRAP1, which was associated with VACTERL pathogenesis in whole-exome resequencing, were highlighted"

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:38690436` (4 mentions) - Early and long-term outcomes following cardiac surgery for patients with heterotaxy syndrome.
  - shared terms: heterotaxy

Weighed against this report's own most characteristic terms: `zic3`, `heterotaxy`, `chd`, `defect`, `variant`, `asplenia`, `gene`, `heart`, `genetic`, `x-linked`, `malrotation`, `situs`, `human`, `carrier`, `isomerism`, `node`, `left-right`, `cause`, `female`, `found`.

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `PMC:PMC3946352`: "only known genetic cause of X-linked heterotaxy (MIM# 306955)"
  - The PMC ID service was unreachable, so the quote was not checked
- `PMC:PMC3946352`: "a wide spectrum of clinical manifestations ranging from situs abnormalities and isolated heart defects to more complex diagnoses"
  - The PMC ID service was unreachable, so the quote was not checked

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 52 |
| Resolved | 48 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 43 |
| Terms named correctly | 43 |
| Terms named as a **different** term | 0 |

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HGNC:12874` - called "ZIC3", "Zic family member 3"
- `HP:0001419` - called "X-linked recessive inheritance", "Inheritance:** X-linked recessive"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:306955` (1 mention)
- `ORPHA:450` (1 mention), reported as "heterotaxy"
- `MGI:106676` (2 mentions), reported as "Resources:** MGI"

48 of 52 terms resolved to a current term; the rest could not be looked up either way.