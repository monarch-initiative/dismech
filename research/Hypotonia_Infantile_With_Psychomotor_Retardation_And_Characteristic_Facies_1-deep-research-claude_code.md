---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-23T03:48:44.602579'
end_time: '2026-12-23T03:56:24.154377'
duration_seconds: 459.55
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Hypotonia, Infantile, with Psychomotor Retardation and Characteristic
    Facies 1
  mondo_id: MONDO:0024567
  category: Mendelian
  causal_genes: NALCN
  omim_id: OMIM:615419
  synonyms: NALCN hypotonia, infantile, with psychomotor retardation and characteristic
    facies; hypotonia, infantile, with psychomotor retardation and characteristic
    facies caused by mutation in NALCN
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
  web_search_requests: 6
  num_turns: 33
  total_cost_usd: 2.1524210450000005
  session_id: de3273af-b20e-46e0-83c5-48b6bc171d60
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 244
  retrieval_calls: 242
  assistant_text_blocks: 3
citation_count: 51
reference_validation:
  total_references: 47
  verified: 46
  not_found: 0
  unverifiable: 1
  confabulation_rate: 0.0
  quotes_checked: 15
  quotes_valid: 14
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:23749988
  relevance_assessed: 46
  on_topic: 25
  off_topic: 2
  off_topic_references:
  - PMID:37339878
  - PMID:20714347
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 100
  verified: 98
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 81
  labels_matching: 80
  labels_variant: 1
  not_configured: 1
  not_configured_terms:
  - ORPHA:371364
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Hypotonia, Infantile, with Psychomotor Retardation and Characteristic Facies 1
- **MONDO ID:** MONDO:0024567 (if available)
- **Causal gene(s):** NALCN
- **OMIM:** OMIM:615419
- **Synonyms:** NALCN hypotonia, infantile, with psychomotor retardation and characteristic facies; hypotonia, infantile, with psychomotor retardation and characteristic facies caused by mutation in NALCN
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Hypotonia, Infantile, with Psychomotor Retardation and Characteristic Facies 1** covering all of the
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

## Report: Vecchio et al., Front Genet 2024;15:1477940 (PMC11668739)

**Source:** Vecchio D, et al. "Widening the infantile hypotonia with psychomotor retardation and characteristic Facies-1 Syndrome's clinical and molecular spectrum through NALCN in-silico structural analysis." PMID 39722796, DOI 10.3389/fgene.2024.1477940, CC BY.

**URL read:** https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11668739 (read at offsets 0, 39916, 79832, and 139916). The body text (abstract through conclusion) was read verbatim. Supplementary Tables S1 and S2 and the figures are not in the fetched text. I did not read the Europe PMC alternative.

**Caveat on the tool output:** Several of the tool's "model-extracted summaries" were wrong. One said the abstract was missing, but the verbatim XML contains it. Another put cryptorchidism in patient 4, but the verbatim Table 1 places it in patient 5. The figures below come from the verbatim text.

### New patients (all male, N = 5, from 4 families)

| Pt | Age | Variant(s) (NM_052867.4) | Zygosity | Consanguinity | ACMG (as stated) |
|---|---|---|---|---|---|
| 1 | 3 y 5 m | c.2563C>T p.(Arg855Ter) + c.2889+2T>A (splicing) | Compound het, trio WES | No | Both "Pathogenic" |
| 2 | 8 y 9 m | c.2524C>T p.(Arg842Ter) | Homozygous | Not stated | "Pathogenic" |
| 3 | 1 y | c.4250G>A p.(Cys1417Tyr) | Homozygous, trio WES | Yes (third-degree) | VUS |
| 4 | 3 y 8 m | c.4291dupT p.(Tyr1431LeufsTer27) | Homozygous, trio WES | Yes (Moroccan family) | "Likely pathogenic" |
| 5 | 13 y | c.4291dupT p.(Tyr1431LeufsTer27) | Homozygous, trio WES | Table: yes; text silent | "Likely pathogenic" |

Only c.2563C>T (Arg855Ter) was previously reported (Karimi et al. 2020). The other four variants are new. The paper's ACMG wording is somewhat ambiguous for the splicing variant, which the Results call "Pathogenic" in one paragraph. ClinVar entries: Arg842Ter "Likely pathogenic", Arg855Ter "Pathogenic". gnomAD AF: Arg842Ter 0.000007435, Arg855Ter 0.0000254, Cys1417Tyr 0.000003424. The frameshift is absent from gnomAD.

**Patient narratives (verbatim-based):**
- **Pt 1:** Born by C-section at 38 weeks, 2,300 g (−2.5 SD), OFC 35 cm. Severe FTT and a suprasellar cyst (32 × 18 mm) led to endoscopic third ventriculostomy. Pathology showed a benign arachnoid cyst. Suspected diencephalic syndrome. Post-op iatrogenic hypoadrenalism treated with hydrocortisone. Polysomnography showed periodic breathing with desaturations and normal CO2. Urinary Glc4 was 6–15 MoM on 6 of 7 samples, normal (4 MoM) on the last. Leptin 0.06–0.57 ng/mL, rising to 1.18 after surgery. Partial T and B lymphocyte defects and reduced NK activity. Recurrent pneumonia. Orchidopexy at 2 y. Cheneau brace. At 2 y 6 m: height 85.5 cm (−2 SD), weight 8.5 kg (−3 SD), OFC 48 cm (−1 SD). Echo, renal US, audiology and EEG normal.
- **Pt 2:** IUGR. Hypotonia, plagiocephaly, feeding difficulties at birth. Epilepsy from about 6 months, EEG burst-suppression then pre-hypsarrhythmia, now drug-resistant. Choreoathetosis of upper limbs, thigh hypertrophy, hyperreflexia, no gait or language. NG feeding 6 months to 2 years. Right hip dislocation. Scoliosis 43° Cobb, braced. Polygraph at 3 y 9 m showed severe central hypoventilation with constant periodic breathing and central apnea. NIV at 4 y 5 m was not tolerated, and parents stopped it. Strabismus and optic nerve hypoplasia. Glc4 on dried urine spot normal (1.3 MoM). MRI normal.
- **Pt 3:** Third-degree consanguinity. Delayed milestones, feeding problems, poor weight gain, two pneumonia admissions. Limb hypotonia. Hypoplastic corpus callosum. EEG normal. Physiotherapy and occupational therapy.
- **Pt 4:** Born at 37 weeks, 2,670 g. One neonatal hypoglycemia episode. Feeding difficulties and FTT, NG then G tube. Severe hypotonia, global amyotrophy, severe constipation. Thin corpus callosum. Spasms at 8 months, long-term EEG with generalized spike-waves. At 2 y: mild desaturation sleep apnea without alveolar hypoventilation. Esotropia and absent pursuit movements. Now controlled on valproate, vigabatrin and clonazepam.
- **Pt 5:** Born at term, 2,450 g. Severe hypotonia, lower-limb hypertonia, choreic movements. Epileptic encephalopathy (absence and atonic crises), treated with valproate, phenobarbital, clonazepam, then lamotrigine. MRI normal. Inguinal hernia and cryptorchidism repaired at 2 y. Good eye contact, no language or gait, uses a wheelchair. Strabismus. Gastrostomy removed at 2 y. Eats blended food. Pica, scoliosis, severe constipation.

### Literature totals (as stated in the text)
- Introduction and Abstract: 48 patients with IHPRF1 (26 unrelated, 22 related), 38 different NALCN variants, 33 families, all in homozygosity or compound heterozygosity.
- Discussion: 36 different variants in the literature (12 nonsense, 9 missense, 9 frameshift, 5 splicing, 1 synonymous). The 38 vs 36 discrepancy is in the source text.
- Origins by population are not given in the main text. They are presumably in Supplementary Table S2, which I could not read.

### Phenotype frequencies (Table 1; cohort N = 5, literature column as printed)

| Feature | Cohort | Literature |
|---|---|---|
| Parental consanguinity | 3/5 (60%) | 59 |
| Normal birth weight | 3/5 (60%) | 65 |
| Microcephaly | 1/5 (20%) | 58 |
| Dysmorphisms | 5/5 (100%) | – |
| Facial gestalt | 5/5 (100%) | 86 |
| Neonatal hypotonia | 3/5 (60%) | 83 |
| Hypotonia | 5/5 (100%) | 100 |
| Extremity hypertonia | 4/5 (80%) | 31 |
| Cognitive delay | 5/5 (100%) | 100 |
| Motor delay | 5/5 (100%) | 100 |
| Extrapyramidal movements | 4/5 (80%) | 59 |
| Epilepsy | 3/5 (60%) | 54 |
| Brain MRI abnormal | 3/5 (60%) | 23 |
| Feeding difficulty | 5/5 (100%) | 97 |
| Failure to thrive | 5/5 (100%) | 97 |
| Constipation | 4/5 (80%) | 92 |
| Scoliosis | 3/5 (60%) | – |
| Contractures | 2/5 (40%) | 25 |
| Hearing abnormality | 0/5 (0%) | 7 |
| Ophthalmological | 3/5 (60%) | 90 |
| Recurrent infections | 3/5 (60%) | 54 |
| Breathing abnormalities | 3/5 (60%) | 42 |
| Sleep disturbance | 2/5 (40%) | 62 |
| Cryptorchidism | 2/5 (40%) | 44 |

The literature column has no stated denominators. The table's own inconsistencies: Pt 5 is listed as having no ophthalmological features, yet the narrative reports strabismus. Pt 2 is listed with normal birth weight, yet the narrative reports IUGR. Pt 2's eye finding is "optic atrophy" in the table and "optic nerve hypoplasia" in the narrative.

### Facial features
- Triangular face: 5/5. Broad forehead: 3/5. Thin upper lip: 2/5. Bitemporal narrowing or flattening, large or low-set ears: individual reports only.
- Pt 1: triangular face, high forehead, large ears, mild convergent strabismus.
- Pt 2: plagiocephaly, low-set ears, thin upper lip (table).
- Pt 3: triangular face, prominent ears with smooth pinna, hypodontia.
- Pt 4: bitemporal flattening, wide forehead, triangular face.
- Pt 5: triangular face, thin upper lip.

### EEG, MRI, sleep
- **EEG:** Pt 2 burst-suppression then pre-hypsarrhythmia. Pt 4 generalized spike-waves at 8 months. Pt 1 and Pt 3 normal. Pt 5 not described in the text.
- **MRI:** Pt 1 suprasellar arachnoid cyst (benign). Pt 3 and Pt 4 hypoplastic or thin corpus callosum. Pt 2 and Pt 5 normal.
- **Sleep:** Pt 1 periodic breathing with desaturations, normal CO2. Pt 2 severe central hypoventilation with constant periodic breathing and apnea. Pt 4 mild central apneas without alveolar hypoventilation.

### Deaths
None reported. The oldest patient is 13 years old.

### Treatments
- **Pt 1:** Endoscopic third ventriculostomy. Hydrocortisone for iatrogenic hypoadrenalism. Nocturnal oxygen. Antibiotic prophylaxis for respiratory infections. Orchidopexy. Cheneau brace.
- **Pt 2:** NG feeding. Brace for scoliosis, surgery under consideration. NIV stopped at parental request.
- **Pt 3:** Physiotherapy and occupational therapy.
- **Pt 4:** NG then G tube. Valproate, vigabatrin, clonazepam.
- **Pt 5:** Valproate, phenobarbital, clonazepam, then lamotrigine. Gastrostomy removed at 2 y. Hernia and cryptorchidism repair at 2 y.

### Published IHPRF1 variants
The full list of 36/38 literature variants is in Supplementary Table S2, which was not in the fetched text. The main text names only two literature variants:
- c.3860G>T p.(Trp1287Leu), homozygous, three patients from one family (Al-Sayed 2013), likely milder.
- c.4281C>A p.(Phe1427Leu), compound het with a splicing variant, two siblings (Bramswig 2018). The text lists c.4281C>A twice, which is probably a typo for c.4103+2T>C.

The text also cites Karimi 2020 for Arg855Ter. Figure 3 plots the variants but is an image.

### In-silico and structural findings
- **Frameshift p.(Tyr1431LeufsTer27):** Premature stop 27 residues after Tyr1431. Loss of the cytoplasmic α-helical turns and part of DIV-S6, with "a putative disruption of the fundamental activation gate." Five indel predictors agreed on pathogenicity.
- **Nonsense Arg842Ter and Arg855Ter:** "both variants determine the complete loss of 2 out of 4 transmembrane domains." Conserved (phastCons = 1 for all). Seven of eight predictors call them deleterious.
- **Splicing c.2889+2T>A:** SpliceAI donor loss 1.00 at 2 bp, the more probable event. This retains 24 intronic nucleotides before a premature stop. Less likely exon 25 skipping (acceptor loss 0.32) would affect VSD3.
- **Missense p.(Cys1417Tyr):** Located in an extracellular soluble loop above the selectivity filter. Missense3D reports disruption of a Cys1417–Cys1405 disulfide bond. FoldX ΔΔG 10.9587 + 0.005 kcal/mol, "compatible with a highly destabilizing effect." MetaDome tolerance score 0.67. Predicted damaging by all 24 tools.
- **Mechanism (Discussion):** "LoF variants in IHPRF1 seem to cause hyperpolarization of the resting membrane potential." CLIFAHDD variants are mostly missense in S5–S6 and are mainly gain-of-function. Some CLIFAHDD variants may act as antimorphs.

### Differential diagnosis
- **Diencephalic syndrome (DS):** Suspected in Pt 1 (FTT with adequate caloric intake, suprasellar lesion, low leptin). The authors call DS a diagnosis of exclusion.
- **Glycogen storage and autophagy disorders:** Glc4 is elevated in Pompe disease and in Vici, Yunis-Varon and Danon syndromes.
- **CLIFAHDD:** The main alternative NALCN channelopathy (heterozygous, gain-of-function).

The authors suggest "Glc4 elevations may be considered as a DS biomarker." This rests on a single patient.

### Quotes (verbatim; the source is non-preapproved, so each is under 125 characters)
1. Abstract: "caused by homozygous or compound heterozygous truncating variants in NALCN gene"
2. Abstract: "To date 38 different NALCN variants have been retrieved from 33 different families"
3. Abstract: "We report on five new IHPRF1 patients from four different families"
4. Abstract: "By widening the functional spectrum of biallelic variants affecting the NALCN gene"
5. Results: "both variants determine the complete loss of 2 out of 4 transmembrane domains"
6. Results: "the missense p. (Cys1417Tyr) variant is located into one of these extracellular soluble loops"
7. Discussion: "LoF variants in IHPRF1 seem to cause hyperpolarization of the resting membrane potential"
8. Discussion: "confirming that the male sex worsens the phenotype in this disease."
9. Discussion: "Glc4 elevations may be considered as a DS biomarker"
10. Discussion: "seems to be milder compared with patients harboring truncating variants in NALCN"
11. Conclusion: "widen the pathogenic mechanism and functional spectrum of biallelic variants affecting the NALCN gene"

Research is nearly done: I'm checking the last few sources, then I'll write the report.

# Hypotonia, Infantile, with Psychomotor Retardation and Characteristic Facies 1 (IHPRF1; *NALCN*): Disease Characteristics Report

IHPRF1 is an autosomal recessive neurodevelopmental channelopathy. It is caused by biallelic, predominantly loss-of-function (LoF) variants in ***NALCN*** (sodium leak channel, non-selective), HGNC:19082 (NALCN). It is catalogued as MONDO:0024567 (hypotonia, infantile, with psychomotor retardation and characteristic facies 1) and OMIM 615419.

**Scope and evidence notes**
- This report covers the recessive *NALCN* disease only. The dominant *NALCN* disorder (CLIFAHDD), the *UNC80* disorder (IHPRF2) and the *TBCK* disorder (IHPRF3) appear only as comparators.
- I read the full text of Bramswig 2018, Karimi 2020 (main text) and Vecchio 2024 (main text, not its supplementary variant table). Bouasse 2019 was read only in part. Most other papers were read as PubMed abstracts, marked **[abstract]**.
- OMIM, Orphanet, ClinGen, gnomAD, UniProt, MGI, HPO annotation files and ClinicalTrials.gov could not be opened directly. Items that rest on a search-result summary are marked **[search summary]**.
- Quotes are short excerpts returned by a page-reading tool. Match them against PubMed before automated ingestion.

---

## 1. Disease Information

**Overview.** MedGen, citing OMIM, describes "a severe autosomal recessive neurologic disorder with onset at birth or in early infancy", with very poor, if any, normal cognitive development ([MedGen 815784](https://www.ncbi.nlm.nih.gov/medgen/815784)). The first families were described as having subtle facial dysmorphism, variable hypotonia, speech impairment, chronic constipation and intellectual disability ([Al-Sayed 2013, PMID 24075186](https://pubmed.ncbi.nlm.nih.gov/24075186/)) [abstract].

**Identifiers**

| Resource | Identifier | Source |
|---|---|---|
| Mondo | MONDO:0024567; parent MONDO:0014176 (hypotonia, infantile, with psychomotor retardation and characteristic facies) | [OLS](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0024567) |
| OMIM | 615419 (disease); 611549 (*NALCN* gene) | OLS; [NCBI Gene 259232](https://www.ncbi.nlm.nih.gov/gene/259232) |
| Orphanet | 700336 (Mondo cross-reference) | OLS |
| UMLS / MedGen / GARD | C3809454 / 815784 / 0018457 | OLS |
| ICD-10, ICD-11, MeSH | No disease-specific code found | – |

*Orphanet discrepancy:* an Orphanet mirror lists ORPHA:371364, "Hypotonia-speech impairment-severe cognitive delay syndrome", against OMIM 615419, with a blank ICD-10 field ([PhenoDis](https://iegext02.helmholtz-munich.de/phenodis/disease/show/5539)) [search summary]. Mondo maps this disease to 700336. The older number may correspond to the broader parent group, but I could not confirm that.

**Synonyms.** IHPRF1; NALCN hypotonia, infantile, with psychomotor retardation and characteristic facies; and the "caused by mutation in NALCN" form (OLS). Two further names have been used in the literature:
- "Infantile neuroaxonal dystrophy with facial dysmorphism" ([Köroğlu 2013, PMID 23749988](https://pubmed.ncbi.nlm.nih.gov/23749988/)).
- "Autosomal-recessive NALCN channelopathies" ([Bramswig 2018, PMID 30167850](https://pubmed.ncbi.nlm.nih.gov/30167850/)).

**Data provenance.** The evidence is aggregated from published case reports, family studies and small cohorts, not from EHR data or a population registry.

---

## 2. Etiology

**Primary cause.** The cause is genetic: germline biallelic *NALCN* variants. Vecchio et al. describe IHPRF1 as "caused by homozygous or compound heterozygous truncating variants in NALCN gene" ([PMID 39722796](https://pubmed.ncbi.nlm.nih.gov/39722796/)). Missense and splice variants also occur (Section 4).

**Risk factors**
- **Consanguinity** is the main documented risk factor, reported in 59% of literature cases and 3/5 of a newer cohort (Vecchio 2024).
- **Uniparental isodisomy** is a rare route. One patient had partial maternal isodisomy of chromosome 13 unmasking c.2022_2023delAT ([Takenouchi 2018, PMID 29168298](https://pubmed.ncbi.nlm.nih.gov/29168298/)) [abstract].
- **Male sex** has been proposed to worsen severity.
  - Karimi et al. compared seven opposite-sex sibling pairs. The male was worse in five, and two showed no major difference ([PMID 32943903](https://pubmed.ncbi.nlm.nih.gov/32943903/)).
  - Vecchio et al. agree, but their five patients were all male. Treat this as a hypothesis.

**Environmental risk, protective factors and gene–environment interaction.** I found no published evidence for any of these. Clinically relevant triggers, such as respiratory infection, affect complications rather than causation.

---

## 3. Phenotypes

The best pooled denominators come from Bramswig 2018, Table 1 (16 new plus up to 19 published biallelic *NALCN* cases). Percentages are calculated from those counts.

| Phenotype | HPO term | Frequency (pooled) |
|---|---|---|
| Hypotonia | HP:0001252 (Hypotonia) | 35/35 (100%) |
| Neonatal hypotonia | HP:0001319 (Neonatal hypotonia) | 29/31 (94%) |
| Intellectual disability | HP:0001249 (Intellectual disability) | 35/35 (100%) |
| Severe intellectual disability | HP:0010864 (Severe intellectual disability) | 29/35 (83%) |
| Motor delay | HP:0001270 (Motor delay) | 35/35 (100%) |
| Speech impairment, often absent speech | HP:0001344 (Absent speech) | Impairment 35/35 (100%) |
| Feeding difficulties | HP:0011968 (Feeding difficulties) | 32/33 (97%) |
| Chronic constipation | HP:0002019 (Constipation) | 31/33 (94%) |
| Failure to thrive | HP:0001508 (Failure to thrive) | 24/30 (80%) |
| Low weight (BMI ≤15) | HP:0045082 (Decreased body mass index) | 19/23 (83%) |
| Strabismus | HP:0000486 (Strabismus) | 20/24 (83%) |
| Extrapyramidal/abnormal movements | HP:0100022 (Abnormality of movement) | 12/16 (75%) |
| Short stature | HP:0004322 (Short stature) | 13/19 (68%) |
| Microcephaly | HP:0000252 (Microcephaly) | 14/21 (67%) |
| Sleep difficulties | HP:0002360 (Sleep disturbance) | 14/21 (67%) |
| Seizures | HP:0001250 (Seizure) | 20/35 (57%) |
| Increased infections | HP:0002719 (Recurrent infections) | 9/16 (56%) |
| Breathing abnormalities | HP:0002793 (Abnormal pattern of respiration) | 11/23 (48%) |
| Hand flapping | HP:0000733 (Motor stereotypy) | 7/16 (44%) |
| Hypertonia, e.g. extremities | HP:0002509 (Limb hypertonia) | 4/18 (22%) |
| Contractures | HP:0034392 (Contracture of joint) | 4/18 (22%) |

**Other features (Vecchio 2024)**

| Phenotype | HPO term | Literature | New cohort |
|---|---|---|---|
| Cryptorchidism | HP:0000028 (Cryptorchidism) | 44% | 2/5 |
| Scoliosis | HP:0002650 (Scoliosis) | not given | 3/5 |
| Any brain MRI abnormality | – | 23% | 3/5 |
| Hearing abnormality | – | 7% | 0/5 |
| Characteristic facial gestalt | see below | 86% | 5/5 |

The literature percentages in that paper have no stated denominators.

**Facial features**
- MedGen lists HP:0000325 (Triangular face), HP:0011220 (Prominent forehead), HP:0000347 (Micrognathia), HP:0000400 (Macrotia), HP:0000369 (Low-set ears), HP:0000319 (Smooth philtrum) and HP:0000219 (Thin upper lip vermilion).
- *Conflict:* despite the disease name, Bramswig et al. found "no recognizable facial phenotype", only overlapping features. These included a long or triangular face, high forehead, fine hair and an open-mouth appearance. Vecchio et al. found a triangular face in 5/5. The face is supportive but not diagnostic.

**Less common or single-report features**
- HP:0004326 (Cachexia): [Gal 2016, PMID 26923739](https://pubmed.ncbi.nlm.nih.gov/26923739/); [Angius 2018, PMID 29399786](https://pubmed.ncbi.nlm.nih.gov/29399786/).
- HP:0000010 (Recurrent urinary tract infections), possibly from incomplete bladder emptying: [Tehrani Fateh 2023, PMID 37452996](https://pubmed.ncbi.nlm.nih.gov/37452996/).
- HP:0000268 (Dolichocephaly): [Ope 2020, PMID 32618095](https://pubmed.ncbi.nlm.nih.gov/32618095/).
- HP:0000768 (Pectus carinatum), HP:0003202 (Skeletal muscle atrophy) and HP:0001631 (Atrial septal defect): Karimi 2020.
- HP:0001266 (Choreoathetosis) and HP:0007110 (Central hypoventilation): Vecchio 2024, patient 2.
- HP:0000639 (Nystagmus) and HP:0000648 (Optic atrophy): MedGen.

**Characteristics by domain**

| Domain | Onset | Severity | Course |
|---|---|---|---|
| Hypotonia and development | Birth or early infancy | Usually severe; rarely mild | Lifelong; regression is listed by MedGen |
| Epilepsy | 5 months to 6 years in reported cases | Controlled to drug-resistant | Variable |
| Breathing | Infancy or childhood, mainly in sleep | Mild to life-threatening | Episodic or periodic |
| Growth | Often normal birth weight (18/26) | Moderate to severe | Postnatal decline |

Seizure ages come from Bramswig 2018, Angius 2018 and Vecchio 2024.

**Quality of life.** I found no EQ-5D, SF-36 or disease-specific quality-of-life study. Functional burden is inferred from reported non-ambulation, absent speech, tube feeding, wheelchair use and night-time monitoring.

---

## 4. Genetic / Molecular Information

**Gene.** *NALCN* (HGNC:19082; NCBI Gene 259232; OMIM 611549) lies on the minus strand at 13q32.3-q33.1 (GRCh38 chr13:101,053,776–101,417,179) ([NCBI Gene](https://www.ncbi.nlm.nih.gov/gene/259232)). The usual reference transcript is NM_052867.

**Variant spectrum**
- Vecchio et al. state: "To date 38 different NALCN variants have been retrieved from 33 different families". Their introduction counts 48 patients.
- Their discussion instead breaks down 36 variants: 12 nonsense, 9 missense, 9 frameshift, 5 splice and 1 synonymous. The paper does not explain the 38 versus 36 difference.

**Representative variants**

| Variant | Type | Evidence / classification | Source |
|---|---|---|---|
| c.3860G>T p.(Trp1287Leu) | Missense | Homozygous in one family; non-functional channel in vitro | PMID 24075186, 39722796, 31409833 |
| p.Gln642Ter (Q642X) | Nonsense | Homozygous; survival to adulthood | PMID 23749988 |
| c.2563C>T p.(Arg855Ter) | Nonsense | Pathogenic; gnomAD AF 0.0000254 | PMID 32943903, 39722796 |
| c.2524C>T p.(Arg842Ter) | Nonsense | Pathogenic (authors), likely pathogenic (ClinVar); AF 0.000007435 | PMID 39722796 |
| c.4291dupT p.(Tyr1431LeufsTer27) | Frameshift | Likely pathogenic; absent from gnomAD | PMID 39722796 |
| c.4250G>A p.(Cys1417Tyr) | Missense | VUS; AF 0.000003424 | PMID 39722796 |
| c.2889+2T>A | Splice | Pathogenic | PMID 39722796 |
| c.4281C>A p.(Phe1427Leu) with c.4103+2T>C | Missense + splice | Two brothers with mild disease | PMID 30167850 |
| p.Arg735Ter | Nonsense | Two siblings from Grenada | PMID 32618095 |
| c.3910C>T p.(Arg1304Ter) | Nonsense | Periodic breathing | [PMID 29968795](https://pubmed.ncbi.nlm.nih.gov/29968795/) |
| c.1434+1G>A; c.3269G>A p.(Trp1090Ter); c.2648G>T p.(Gly883Val) | Splice; nonsense; missense | Homozygous in three families | PMID 37452996 |
| c.1267-2A>G; c.2022_2023delAT | Splice; frameshift | Biallelic; maternal isodisomy | PMID 29168298 |

**ClinVar.** A property search returned 193 records under "pathogenic" and 120 under "likely pathogenic" for *NALCN*. These are raw counts. They may overlap, were not reviewed individually, and may include dominant CLIFAHDD variants and multigene deletions.

**Origin.** Variants are germline. I found no somatic disease mechanism for IHPRF1.

**Functional consequence: loss of function**
- In NG108-15 neuronal cells, "no detectable current was recorded with the IHPRF missense mutation p.Trp1287Leu (W1287L)", although the protein was expressed at a high level ([Bouasse 2019, PMID 31409833](https://pubmed.ncbi.nlm.nih.gov/31409833/)). This was the only IHPRF1 variant that study tested.
- For p.(Cys1417Tyr), modelling predicts loss of a Cys1417–Cys1405 disulfide bond and strong destabilization (ΔΔG about 10.96 kcal/mol) (Vecchio 2024; computational only).

**Genotype–phenotype.** Missense alleles may be milder. The clearest example is the Phe1427Leu family, in whom both brothers walked, at about 2 to 3 years. One had mild intellectual disability (Bramswig 2018).

**Modifier genes.** None are established.

**Epigenetics.** I found no disease-specific methylation or histone data.

**Chromosomal abnormalities.** Partial maternal uniparental isodisomy of chromosome 13 is documented (PMID 29168298). I found no recurrent cytogenetic abnormality.

---

## 5. Environmental Information

I found no evidence that toxins, lifestyle or infectious agents cause IHPRF1, so these fields are **not applicable**.

One exposure deserves caution. A child with the *dominant* *NALCN* disorder had "Sevoflurane sensitivity caused respiratory depression and cardiac arrest" ([Lozic 2016, PMID 27844033](https://pubmed.ncbi.nlm.nih.gov/27844033/)) [abstract]. Whether this extends to IHPRF1 is unknown, but anesthetic caution is reasonable given the central breathing instability.

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain

1. **Biallelic *NALCN* variants** (nonsense, frameshift, splice or missense) **lead to** absent, truncated or non-conducting channel. *Demonstrated in vitro for p.Trp1287Leu; predicted for most truncating alleles. Nonsense-mediated decay is proposed, not shown in patient tissue.*
2. Loss of the channel **results in** loss of the background Na⁺ leak current. *Demonstrated in mutant mouse hippocampal neurons (PMID 17448995).*
3. Reduced Na⁺ leak **causes** a more hyperpolarized resting membrane potential. *Demonstrated in animal neurons (PMID 27488637, 23522043); inferred in patients.*
4. Hyperpolarization **results in** reduced intrinsic excitability, pacemaking and neuropeptide responsiveness. *Demonstrated in animal neurons.*
5. The pathway then **branches** by circuit:
   - **5a. Brainstem respiratory circuits:** lower excitability **leads to** unstable rhythm and weaker CO₂ drive, which **results in** periodic breathing and central apnea. *Causal in mice; inferred in humans.*
   - **5b. Motor circuits:** reduced premotor and neuromuscular transmission **leads to** hypotonia and motor delay. *Demonstrated in* C. elegans*; inferred in humans.*
   - **5c. Cortical, hippocampal and basal ganglia circuits:** altered network activity **leads to** intellectual disability, absent speech and movement disorder. *Inferred.*
   - **5d. Epilepsy:** hypoexcitability must secondarily **cause** network hyperexcitability, for example through reduced inhibitory output. *Speculative; I found no direct demonstration.*
   - **5e. Gut pacemaking:** impaired depolarization of interstitial cells of Cajal **may lead to** constipation. *Inferred from mouse intestinal cells.*
   - **5f. Sleep and circadian circuits:** altered clock-neuron firing **may lead to** sleep disturbance. *Inferred from fly and mouse data.*
6. Feeding difficulty, hypotonia, apnea and infection **combine to cause** failure to thrive, respiratory complications and sometimes early death. *Clinical inference.*

### Supporting detail

**Channel and complex**
- NALCN "forms the background Na(+) leak conductance" ([Lu 2007, PMID 17448995](https://pubmed.ncbi.nlm.nih.gov/17448995/)).
- Robust function in heterologous cells "requires co-expression of UNC79, UNC80, and FAM155A" ([Chua 2020, PMID 32494638](https://pubmed.ncbi.nlm.nih.gov/32494638/)). The complex is voltage-modulated and blocked by physiological extracellular divalent cations.
- Structures exist for NALCN–FAM155A ([PMID 32698188](https://pubmed.ncbi.nlm.nih.gov/32698188/); [PMID 33273469](https://pubmed.ncbi.nlm.nih.gov/33273469/)) and for the full channelosome of about 1 MDa ([PMID 34929720](https://pubmed.ncbi.nlm.nih.gov/34929720/); [PMID 35550517](https://pubmed.ncbi.nlm.nih.gov/35550517/)).
- The shared complex explains the resemblance to *UNC80* disease. A patient *UNC80* variant "showed markedly decreased NALCN channel currents" ([Stray-Pedersen 2016, PMID 26708751](https://pubmed.ncbi.nlm.nih.gov/26708751/)).

**Signaling inputs**
- Substance P and neurotensin activate the NALCN–UNC80 complex. This does not require G-protein activation but "is dependent on Src family kinases" ([Lu 2009, PMID 19092807](https://pubmed.ncbi.nlm.nih.gov/19092807/)).
- Lowering extracellular Ca²⁺ activates the leak current, and this response is lost in *Nalcn* and *Unc79* knockout neurons ([Lu 2010, PMID 21040849](https://pubmed.ncbi.nlm.nih.gov/21040849/)).

**Respiratory circuits**
- In the retrotrapezoid nucleus, *Nalcn* knockdown hyperpolarized neurons, reduced firing and blunted CO₂-evoked breathing ([Shi 2016, PMID 27488637](https://pubmed.ncbi.nlm.nih.gov/27488637/)).
- In the preBötzinger complex, "one-third of mice lacking Nalcn in excitatory preBötC neurons died soon after birth". Survivors developed apneas as adults ([Yeh 2017, PMID 28392070](https://pubmed.ncbi.nlm.nih.gov/28392070/)).

**Motor circuits.** In *C. elegans*, "Loss of NCA activities leads to reduced synaptic transmission at neuromuscular junctions and frequent halting in locomotion" ([Yeh 2008, PMID 18336069](https://pubmed.ncbi.nlm.nih.gov/18336069/)).

**Gut.** "NALCN is involved in the SubP-induced depolarization of intestinal pacemaking activity" ([Kim 2012, PMID 22508057](https://pubmed.ncbi.nlm.nih.gov/22508057/)).

**Clock and sleep.** A NALCN-type conductance depolarizes fly clock neurons in the morning ([Flourakis 2015, PMID 26276633](https://pubmed.ncbi.nlm.nih.gov/26276633/)). It also regulates daytime firing in the mouse suprachiasmatic nucleus ([Yang 2023, PMID 37339878](https://pubmed.ncbi.nlm.nih.gov/37339878/)).

**Metabolic, immune and tissue-damage findings.** No primary defect is established. Vecchio 2024 reported single-patient observations: raised urinary Glc4, low leptin and partial T/B lymphocyte defects. That child also had a suprasellar arachnoid cyst and possible diencephalic syndrome, so the findings may not reflect *NALCN* loss.

**Molecular profiling.** I found no patient transcriptomic, proteomic, metabolomic, lipidomic, single-cell or spatial data for IHPRF1.

**Suggested terms**
- *Molecular function / process:* GO:0022840 (leak channel activity); GO:0005272 (sodium channel activity); GO:0035725 (sodium ion transmembrane transport); GO:0060075 (regulation of resting membrane potential); GO:0019228 (neuronal action potential); GO:0007268 (chemical synaptic transmission); GO:0007585 (respiratory gaseous exchange by respiratory system); GO:0007623 (circadian rhythm).
- *Cells:* CL:0000540 (neuron); CL:0002608 (hippocampal neuron); CL:0000700 (dopaminergic neuron); CL:0000100 (motor neuron), inferred; CL:0002088 (interstitial cell of Cajal), inferred.
- *Chemicals:* CHEBI:29101 (sodium(1+)); CHEBI:29108 (calcium(2+)).

---

## 7. Anatomical Structures Affected

| Level | Structures | Evidence |
|---|---|---|
| Primary organ | UBERON:0000955 (brain) | Human clinical |
| Respiratory control | UBERON:0002298 (brainstem); UBERON:0006007 (pre-Botzinger complex); UBERON:0009918 (retrotrapezoid nucleus) | Mouse; inferred in humans |
| Imaging changes | UBERON:0002336 (corpus callosum); UBERON:0000956 (cerebral cortex); UBERON:0002037 (cerebellum) | Human imaging, inconsistent |
| Sleep/circadian | UBERON:0002034 (suprachiasmatic nucleus) | Mouse |
| Secondary | UBERON:0000160 (intestine); skeletal muscle, spine, eyes, urinary tract | Human clinical |
| Subcellular | GO:0005886 (plasma membrane); GO:0034706 (sodium channel complex); GO:0030425 (dendrite) | In vitro / mouse |

- UNC80 is needed to localize the complex to dendrites ([Wie 2020, PMID 32620897](https://pubmed.ncbi.nlm.nih.gov/32620897/)).
- Involvement is generalized. I found no evidence of consistent lateralization.

---

## 8. Temporal Development

- **Onset:** congenital or early infantile, and usually evident from birth as hypotonia and poor feeding.
- **Pattern:** chronic and lifelong. Breathing abnormality is episodic, and epilepsy is variable.
- **Progression:** no formal staging exists. Most reports describe severe static impairment with accumulating complications such as scoliosis, undernutrition and infection. MedGen also lists developmental regression.
- **Duration:** some patients "have lived to adulthood", at around 20 years (PMID 23749988).
- **Remission:** none reported for the underlying disorder. Seizures and breathing can improve with treatment.
- **Critical period:** not defined in humans. Neonatal lethality in mice points to an early vulnerable window, but this is an inference.

---

## 9. Inheritance and Population

**Epidemiology**
- No prevalence or incidence estimate was found. The Orphanet mirror states that no data are available [search summary].
- The literature held 48 reported patients as of late 2024 (Vecchio 2024). The 2025 Neurology cohort added a series with nine IHPRF1 patients, and overlap with earlier reports is unknown ([Parra-Díaz 2025, PMID 40048676](https://pubmed.ncbi.nlm.nih.gov/40048676/)).

**Genetics**

| Item | Finding |
|---|---|
| Inheritance | HP:0000007 (Autosomal recessive inheritance) |
| Penetrance | No non-penetrant biallelic LoF case found; not formally estimated |
| Expressivity | Variable, from walking with mild disability to profound impairment |
| Anticipation | Not reported; no repeat-expansion mechanism |
| Germline mosaicism | Not reported for IHPRF1 |
| Founder effects | None proven |
| Carrier frequency | Not established; individual pathogenic alleles are very rare in gnomAD |

**Demographics.** Families have been reported from Saudi Arabia (treating center), Turkey, Sardinia, Grenada, Morocco and Afghanistan (living in Iran). This spread probably reflects consanguinity and ascertainment more than true regional prevalence.

**Sex ratio.** No reliable IHPRF1-specific figure was found. The 37.3% female figure in Parra-Díaz 2025 covers all three disorders studied.

---

## 10. Diagnostics

**Genetic testing (definitive)**
- Exome sequencing (NCIT:C101295 (Whole Exome Sequencing)) is the test used in most reports, ideally as a trio with Sanger confirmation.
- Homozygosity or uniparental disomy analysis adds value. Takenouchi et al. recommend routine homozygosity mapping from exome data (PMID 29168298).
- A hypotonia, epilepsy or neurodevelopmental panel is suitable if it includes *NALCN*, *UNC80* and *TBCK*. *(Inference.)*
- Genome sequencing and RNA studies can help with non-coding or uncertain splice variants. RT-PCR demonstrated an in-frame 24-bp deletion for one splice variant in Bramswig 2018.
- For missense VUS, a 2026 framework tested 19 *NALCN* variants with electrophysiology, stability predictions and conservation scores. It was "capable of distinguishing benign common variants from both gain-of-function and loss-of-function variants" ([Weidling 2026, PMID 42910508](https://pubmed.ncbi.nlm.nih.gov/42910508/)) [abstract].
- Microarray, karyotype, FISH, mitochondrial DNA and repeat testing are not specific for IHPRF1. They serve to exclude alternatives.

**Clinical tests**

| Test | Findings |
|---|---|
| NCIT:C114185 (Polysomnography) | Periodic breathing, central apnea, hypoventilation. Bramswig et al. recommend sleep studies for all monoallelic and biallelic carriers of *NALCN* variants |
| NCIT:C38054 (Electroencephalography) | Normal to severely abnormal: burst suppression, generalized spike-waves, hypsarrhythmia pattern |
| NCIT:C16809 (Magnetic Resonance Imaging) | Often normal; otherwise thin corpus callosum, cortical atrophy, mild myelination defect, cerebellar atrophy |
| Nerve conduction | Reduced motor conduction velocity is listed by MedGen |
| Laboratory | No validated biomarker |

**Diagnostic criteria.** No formal criteria were found. A practical trigger for testing is severe infantile hypotonia with developmental delay, constipation, poor growth and central breathing abnormality.

**Differential diagnosis**

| Condition | Distinguishing features |
|---|---|
| MONDO:0014777 (hypotonia, infantile, with psychomotor retardation and characteristic facies 2), *UNC80* | Very similar. Breathing abnormality was 0/12 in Bramswig 2018, versus 11/23 for *NALCN* |
| MONDO:0014823 (hypotonia, infantile, with psychomotor retardation and characteristic facies 3), *TBCK* | Separated by genotype |
| MONDO:0014556 (congenital contractures of the limbs and face, hypotonia, and developmental delay) | Heterozygous, usually de novo. Distal arthrogryposis in 76.5% (PMID 40048676) |
| *PLA2G6*-related infantile neuroaxonal dystrophy | Köroğlu's *NALCN* family did not link to *PLA2G6* and had facial dysmorphism |
| Crisponi/cold-induced sweating-like syndrome | Exome sequencing in such patients found *NALCN* variants ([Angius 2019, PMID 30859550](https://pubmed.ncbi.nlm.nih.gov/30859550/)) |
| MONDO:0008300 (Prader-Willi syndrome) | Consider in any neonatal hypotonia *(general inference; not from a retrieved IHPRF1 source)* |

*Caution on breathing as a discriminator:* Parra-Díaz 2025 reports central sleep apnea in 64.7% of a pooled LoF group containing both *NALCN* and *UNC80* patients. That appears to conflict with the 0/12 *UNC80* figure, so absent apnea should not be used to separate the two.

**Screening.** I found no newborn-screening program. Cascade testing suits relatives once the familial variants are known.

---

## 11. Outcome / Prognosis

- **Survival:** no survival curve, 5-year rate or life expectancy is published. Early death occurred in 4/35 (11%) pooled cases, and in 2/16 of the new Bramswig cohort, at about 5 years of age. One of those deaths involved a chest infection.
- **Sudden death:** an older affected sibling with p.Arg735Ter died suddenly of unknown cause. The authors warn that patients "potentially are at risk for cardiorespiratory arrest" (PMID 32618095).
- **Longer survival:** survival to about 20 years is documented (PMID 23749988).
- **Disability:** most patients have severe intellectual disability and little or no speech, and many never walk.
- **Complications:** epilepsy, central apnea or hypoventilation, undernutrition, scoliosis, hip dislocation, severe constipation, respiratory infection and urinary infection.

**LoF group data (Parra-Díaz 2025, [abstract]).** These figures pool nine IHPRF1 and eight IHPRF2 patients and are **not IHPRF1-specific**:
- Failure to thrive 88.2%, epilepsy 70.6% and central sleep apnea 64.7%.
- Epilepsy "was associated with more severe cognitive delays (p = 0.016) and was refractory in 58.8% of patients". The abstract does not make the denominator for 58.8% clear.
- Earlier seizure onset was associated with refractory epilepsy (p = 0.014).

**Possible prognostic factors:** truncating versus missense genotype, early seizures, severity of central breathing disorder, and possibly male sex. None is validated prospectively.

---

## 12. Treatment

**No disease-modifying therapy exists.** Care is supportive, and all evidence is from case reports or small series.

| Intervention | NCIT term | Evidence in IHPRF1 |
|---|---|---|
| Multidisciplinary support | NCIT:C15747 (Supportive Care) | Standard practice; no trials |
| Supplemental oxygen | NCIT:C94624 (Oxygen Therapy) | "Supplemental oxygen normalized the respiratory rhythm" in three children with compound heterozygous variants ([Campbell 2018, PMID 29610177](https://pubmed.ncbi.nlm.nih.gov/29610177/)) |
| Non-invasive ventilation | NCIT:C171457 (Non-Invasive Mechanical Ventilation) | Required during sleep in a 38-month-old with severe central apnea ([Maselli 2022, PMID 35808948](https://pubmed.ncbi.nlm.nih.gov/35808948/)); not tolerated by another child (Vecchio 2024) |
| Antiseizure drugs | NCIT:C264 (Anticonvulsant Agent) | Valproate, levetiracetam, lamotrigine, clobazam, topiramate, vigabatrin, clonazepam and phenobarbital used; mixed response |
| Ketogenic diet | NCIT:C173168 (Ketogenic Diet) | One patient "strongly benefitted" (Bramswig 2018) |
| Nutrition / tube feeding | NCIT:C15433 (Nutritional Support); NCIT:C52006 (Gastrostomy) | Several patients; one later had the tube removed |
| Constipation care | NCIT:C29697 (Laxative) | Symptomatic; no comparative data found |
| Rehabilitation | NCIT:C15302 (Physical Therapy); NCIT:C121351 (Occupational Therapy); NCIT:C159273 (Speech Language Therapy) | Physical and occupational therapy reported; speech therapy inferred |
| Orthopedic/surgical | – | Scoliosis bracing, orchidopexy, hernia repair |

Drug terms: CHEBI:39867 (valproic acid); CHEBI:6437 (levetiracetam).

**Experimental approaches: direction of effect matters**
- **Aprepitant** (CHEBI:499361 (aprepitant)) *inhibits* NALCN (IC₅₀ 2.22 μM) and is being developed for CLIFAHDD ([Thongsepee 2026, PMID 42926586](https://pubmed.ncbi.nlm.nih.gov/42926586/); preprint).
- A small Phase 1 trial in CLIFAHDD is registered as [NCT07845825](https://clinicaltrials.gov/study/NCT07845825), with about five participants [search summary].
- **An inhibitor would be expected to be unhelpful, and possibly harmful, in loss-of-function IHPRF1.** *(Mechanistic inference.)*
- **Pyridostigmine** (CHEBI:8665 (Pyridostigmine)) reduced apneas in one CLIFAHDD patient ([PMID 35055596](https://pubmed.ncbi.nlm.nih.gov/35055596/)). It has not been shown to work in IHPRF1.
- Channel activators would be the logical pharmacological aim, but progress is "hampered by the lack of specific drugs that can block or agonize NALCN currents" ([Monteil 2024, PMID 37615954](https://pubmed.ncbi.nlm.nih.gov/37615954/)).
- **Gene, RNA and cell therapy:** a PubMed search combining *NALCN* with antisense, gene therapy or gene replacement returned no results. I found no IHPRF1 interventional trial.

**Pharmacogenomics and treatment algorithms.** I found no specific guidance.

---

## 13. Prevention

- **Primary:** genetic counseling (NCIT:C15240 (Genetic Counseling)). For two carrier parents, recurrence risk is 25% per pregnancy under standard recessive inheritance. Uniparental isodisomy changes this estimate, so parental testing is essential.
- **Reproductive options:** preimplantation diagnosis has been used successfully. In one original family the mother delivered "healthy twins, a boy and a girl, with no symptoms of hypotonia" (PMID 24075186). Prenatal Sanger testing of a known familial variant has also been performed (PMID 32943903).
- **Secondary:** early exome sequencing in infants with unexplained hypotonia, followed by prompt sleep and seizure assessment.
- **Tertiary:** nocturnal respiratory monitoring, aspiration and infection prevention, nutrition, bowel care, scoliosis surveillance and careful anesthetic planning. *(Largely inferred from reported complications.)*
- **Immunization:** no disease-specific schedule was found. Routine respiratory vaccination is reasonable given the infection burden *(inference)*.
- **Population screening, public-health and environmental measures:** not applicable or not established.

---

## 14. Other Species / Natural Disease

I found no naturally occurring veterinary *NALCN* disease. OMIA could not be searched, so this is **not confirmed as absent**. No breed information is available. The disease is not infectious and has no zoonotic potential.

**Orthologs and conservation**

| Species | Gene |
|---|---|
| NCBITaxon:9606 (Homo sapiens) | *NALCN* |
| NCBITaxon:10090 (Mus musculus) | *Nalcn* (NCBI Gene 338370, top search hit; not individually verified) |
| NCBITaxon:7227 (Drosophila melanogaster) | *narrow abdomen* (*na*) |
| NCBITaxon:6239 (Caenorhabditis elegans) | *nca-1*, *nca-2* |

Function is strongly conserved. Mouse NLF-1 can substitute for the worm protein, and loss of either NLF-1 or NCA "leads to a reduced sodium leak current" ([Xie 2013, PMID 23522043](https://pubmed.ncbi.nlm.nih.gov/23522043/)).

---

## 15. Model Organisms

| Model | Key phenotype | Relevance to IHPRF1 | Source |
|---|---|---|---|
| *Nalcn* knockout mouse | "severely disrupted respiratory rhythm and die within 24 hours of birth" | Closest genetic match; models apnea, but more severe than most patients | PMID 17448995 |
| preBötC-specific knockout | Partial neonatal death, adult apneas | Isolates the breathing mechanism | PMID 28392070 |
| Retrotrapezoid knockdown | Reduced CO₂ response | Chemosensory drive | PMID 27488637 |
| LepRb-neuron knockout | Irregular breathing and central apneas | Breathing–metabolism link | [PMID 33176139](https://pubmed.ncbi.nlm.nih.gov/33176139/) |
| *Drd2*-neuron knockout | Altered locomotion and motivation in males only | Sex-dependent effects | [PMID 41673358](https://pubmed.ncbi.nlm.nih.gov/41673358/) |
| *Unc80* knockout / *Unc79* Lightweight mouse | Neonatal / perinatal lethality | Complex-level equivalence | PMID 32620897; [PMID 20714347](https://pubmed.ncbi.nlm.nih.gov/20714347/) |
| *Nalcn* missense mouse (**gain** of function) | Reduced REM sleep | Opposite direction; not an IHPRF1 model | [PMID 27806374](https://pubmed.ncbi.nlm.nih.gov/27806374/) |
| *Drosophila na*, *unc79*, *unc80* mutants | Circadian locomotor defects | Sleep–wake biology | [PMID 24223770](https://pubmed.ncbi.nlm.nih.gov/24223770/) |
| *C. elegans nca* mutants | Reduced synaptic transmission, halting | Motor phenotype; variant testing | PMID 18336069; [PMID 27558372](https://pubmed.ncbi.nlm.nih.gov/27558372/) |
| NG108-15 cells | W1287L abolishes current | Direct test of a patient variant | PMID 31409833 |

**Limitations**
- Early lethality in null mice prevents study of cognition, epilepsy, growth and constipation.
- I found no knock-in mouse carrying a human IHPRF1 allele, and no zebrafish disease model.
- Recently described iPSC lines come from CLIFAHDD patients, not IHPRF1 patients ([PMID 42981785](https://pubmed.ncbi.nlm.nih.gov/42981785/)).

---

## Key Evidence Gaps for Curation

1. **Prevalence, carrier frequency and survival:** no estimates found.
2. **Full variant list:** in Vecchio 2024 Supplementary Table S2, which I did not access.
3. **Founding phenotype detail:** the full text of Al-Sayed 2013 was unavailable, so patient-level counts are missing.
4. **Maselli 2022 review:** its table of 17 further children was unavailable and would improve the breathing frequencies.
5. **ClinGen gene–disease validity and HPO annotation frequencies:** not retrieved.
6. **Mechanism:** the route from neuronal hypoexcitability to epilepsy is unresolved, and few IHPRF1 alleles have been functionally tested.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 47 |
| Resolved | 46 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 1 |
| Quoted claims checked | 15 |
| Quoted claims found in source | 14 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 46 |
| On topic | 25 |
| Off topic | 2 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:23749988` *(abstract only)*: "Infantile neuroaxonal dystrophy with facial dysmorphism"
  - closest text in source: "BACKGROUND: Infantile neuroaxonal dystrophy (INAD) is a recessive disease that results in total neurological degeneration and death in childhood"

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:37339878` (3 mentions) - Effects of NALCN-Encoded Na(+) Leak Currents on the Repetitive Firing Properties of SCN Neurons Depend on K(+)-Driven Rhythmic Changes in Input Resistance.
  - shared terms: none
- `PMID:20714347` (3 mentions) - Conserved role of unc-79 in ethanol responses in lightweight mutant mice.
  - shared terms: none

Weighed against this report's own most characteristic terms: `patient`, `nalcn`, `variant`, `ihprf1`, `found`, `breathing`, `sleep`, `hypotonia`, `disease`, `respiratory`, `severe`, `missense`, `vecchio`, `abstract`, `central`, `epilepsy`, `constipation`, `infection`, `bramswig`, `disorder`.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 100 |
| Resolved | 98 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 81 |
| Terms named correctly | 80 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 1 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0034392` (1 mention) - the report calls it "Contracture of joint"; HP calls it **Joint contracture**, and lists "Contracture" among its other names

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:371364` (1 mention)

98 of 100 terms resolved to a current term; the rest could not be looked up either way.