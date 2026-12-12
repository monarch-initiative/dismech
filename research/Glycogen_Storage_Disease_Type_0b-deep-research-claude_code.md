---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-10T14:26:57.478659'
end_time: '2026-12-10T14:32:01.040424'
duration_seconds: 303.56
template_file: templates/disease_pathophysiology_research.md
template_sha: f452f0a9c7e3536175154b9683c45663f686f283
template_variables:
  disease_name: Glycogen Storage Disease Type 0b
  mondo_id: MONDO:0012693
  category: Mendelian
  causal_genes: GYS1
  omim_id: OMIM:611556
  synonyms: GSD due to muscle and heart glycogen synthase deficiency; GSD type 0b;
    glycogen storage disease due to glycogen synthase deficiency of heart; glycogenosis
    due to muscle and heart glycogen synthase deficiency; glycogenosis type 0b; heart
    glycogen storage disease due to glycogen synthase deficiency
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
  web_search_requests: 4
  num_turns: 14
  total_cost_usd: 0.9905706049999999
  session_id: c2a46616-10ef-426f-90c4-55b96c031c2d
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 104
  retrieval_calls: 102
  assistant_text_blocks: 4
citation_count: 13
reference_validation:
  total_references: 18
  verified: 18
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 12
  quotes_valid: 11
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:19699667
  relevance_assessed: 18
  on_topic: 14
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 59
  verified: 55
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 45
  labels_matching: 43
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0012693
    reported_labels:
    - if available
    - glycogen storage disease due to muscle and heart glycogen synthase deficiency
    ontology_label: glycogen storage disease due to muscle and heart glycogen synthase
      deficiency
  labels_variant: 1
  not_configured: 3
  not_configured_terms:
  - OMIM:611556
  - ORPHA:137625
  - MGI:101805
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Glycogen Storage Disease Type 0b
- **MONDO ID:** MONDO:0012693 (if available)
- **Causal gene(s):** GYS1
- **OMIM:** OMIM:611556
- **Synonyms:** GSD due to muscle and heart glycogen synthase deficiency; GSD type 0b; glycogen storage disease due to glycogen synthase deficiency of heart; glycogenosis due to muscle and heart glycogen synthase deficiency; glycogenosis type 0b; heart glycogen storage disease due to glycogen synthase deficiency
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Glycogen Storage Disease Type 0b** covering all of the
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

I'm pulling the primary abstracts for the GYS1 papers and looking up ontology and identifier records. After that I'll write the report.

**(a) Quotes from the efetch result already retrieved** (line breaks in the source are collapsed to single spaces; each quote is under 125 characters)

**17928598** (Kollberg, NEJM 2007). 3 siblings, 1 family. No variant name beyond the stop mutation.
- "a homozygous stop mutation (R462-->ter) in the muscle glycogen synthase gene"
- "The oldest brother died from sudden cardiac arrest at the age of 10.5 years."
- "there was lack of glycogen, predominance of oxidative fibers, and mitochondrial proliferation"

**19699667** (Cameron, Mol Genet Metab 2009). 1 patient (8 years old), 1 family. Variant: homozygous two-base-pair deletion in exon 2 of GYS1.
- "A homozygous two base pair deletion was identified in exon 2 of GYS1"
- "collapsing during a bout of exercise, resulting in death"
- "indicative of mitochondrial proliferation and oxidative compensation"

**21958591** (Sukigara, Neuromuscul Disord 2012). 1 patient (a Japanese girl), family count not stated. No variant named.
- "caused by glycogen depletion in skeletal and cardiac muscles due to deficiency of glycogen synthase 1 (GYS1)"
- "until she died of cardiac arrest at age 12"
- "Muscle biopsy at age 11 years showed glycogen depletion in all muscle fibers."

**35641353** (Musumeci, Neuromuscul Disord 2022). 2 unrelated patients. Variants: c.678+1G>C (patient 1, splice donor) and c.630G>C, p.Asp145His (patient 2, exon 3).
- "a homozygous G to C substitution in the splice donor consensus site (c.678+1G>C) in patient1"
- "a homozygous missense variant c.630G>C in exon 3 (p. Asp145His) in patient 2"
- "no cardiac abnormalities and a quite benign disease course"

**40398079** (Llauradó, Mol Genet Metab 2025). 1 patient (56-year-old woman). Variant: c.678 + 1G > A, which causes exon 4 skipping and intron 4 retention.
- "(c.678 + 1G > A) in the GYS1 gene"
- "the variant caused skipping of exon 4 in half of the transcripts and retention of intron 4 in the remainder"
- "prompts a shift towards oxidative metabolism due to reduced glycogen levels"

**40536305** (Donoghue, Am J Med Genet A 2025). 10 individuals from 7 families. No variant named in the abstract.
- "We describe 10 individuals from seven families"
- "Muscle biopsies of affected living relatives demonstrated a paucity of glycogen staining."
- "to include adult survivors with myopathy and further describes the natural history of cardiac manifestations"

**16306363** (Pederson BA 2005, Diabetes; mouse). MGSKO mice, a GYS1 knockout. No cardiac phenotype in the abstract.
- "MGSKO mice lack skeletal muscle glycogen due to disruption of the GYS1 gene"
- "MGSKO mice were 5-10% smaller than wild-type littermates with less body fat."
- "overall glucose tolerance is actually improved"

**26977394** (Xirouchaki, Mol Metab 2016; mouse). Adult, tamoxifen-inducible, muscle-specific gys1 KO.
- "gys1-KO mice showed ≥85% reduction in muscle gys1 mRNA and protein concentrations"
- "postprandial hyperglycaemia and hyperinsulinaemia and impaired glucose tolerance"
- "gys1-KO mice also exhibited markedly reduced exercise and endurance capacity."

**(b) Pederson BA 2004 identification**

Of the two PMIDs you asked about, **15282316** is Pederson BA, Chen H, Schroeder JM, Shou W, DePaoli-Roach AA, Roach PJ. "Abnormal cardiac development in the absence of heart glycogen." Mol Cell Biol. 2004 Aug;24(16):7179-87. PMID 15282316. DOI 10.1128/MCB.24.16.7179-7187.2004. PMCID PMC479719.

The esummary for 16144992 is Yang Z et al., Circulation 2005, "Danon disease as an underrecognized cause of hypertrophic cardiomyopathy in children." It is not relevant.

Abstract quotes for 15282316:
- "approximately 90% of GYS1-null animals died soon after birth due to impaired cardiac function"
- "Defects in cardiac development began between 11.5 and 14.5 dpc."
- "Glycogen synthase and glycogen were undetectable in cardiac muscle and skeletal muscle from the surviving null mice"

This is the correct PMID. Earlier I reported 15282306, which is a different paper (Boerner 2004), so that was a digit error in the request.

**(c) McCue 2008 search**

The esearch for "McCue GYS1 polysaccharide storage myopathy horse 2008" returned 4 hits: 19056269, 18822097, 18691366, 18358695. The top hit is **PMID 19056269**. The search result does not show the journal, so I cannot confirm it is the Genomics paper.

I have not fetched its abstract or given the variant R309H quotes. The efetch URL would have to embed that PMID, and I don't build URLs from IDs taken from page content. If you confirm 19056269, or give me the PMID you want, I will fetch the abstract and pull the two quotes about R309H.

**URLs read**
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=15282316,16144992
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=15282316&rettype=abstract&retmode=text
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=McCue+GYS1+polysaccharide+storage+myopathy+horse+2008

**Citations and quotes**

**19056269** (PMID 19056269), McCue ME, Valberg SJ, Jackson M, Borgia L, Lucio M, Mickelson JR. "Polysaccharide storage myopathy phenotype in quarter horse-related breeds is modified by the presence of an RYR1 mutation." Neuromuscul Disord. 2009 Jan;19(1):37-43. DOI 10.1016/j.nmd.2008.10.001.
- "with a dominant mutation in the skeletal muscle glycogen synthase (GYS1) gene" (GYS1 variant, Quarter Horse family)
- "horses with both the GYS1 and RYR1 mutations had a more severe clinical phenotype" (breeds and modifier)

This paper is about an RYR1 modifier, not the original GYS1 discovery. The abstract gives no R309H name.

**18358695** (PMID 18358695), McCue ME, Valberg SJ, Miller MB, Wade C, DiMauro S, Akman HO, Mickelson JR. "Glycogen synthase (GYS1) mutation causes a novel skeletal muscle glycogenosis." Genomics. 2008 May;91(5):458-66. DOI 10.1016/j.ygeno.2008.01.011. PMCID PMC2430182.
- "characterized by abnormal glycogen accumulation in skeletal muscle and muscle damage with exertion" (glycogen accumulation)
- "a mutation resulting in an arginine-to-histidine substitution in a highly conserved region of GS" (GYS1 variant)
- "identical by descent among horse breeds" (breeds)

The R309H name is not in this abstract. It describes an arginine-to-histidine substitution, and I could not confirm the R309H designation from the source. The Genomics paper is 18358695. My earlier top hit, 19056269, is the Neuromuscul Disord paper.

**Ontology labels**
- GO:0004373: "alpha-1,4-glucan glucosyltransferase (UDP-glucose donor) activity". Not obsolete. Other synonyms include "glycogen (starch) synthase activity".
- HP:0003128: "Lactic acidosis". Not obsolete.
- OLS search for "OMIA GYS1" (optional): 0 results (numFound 0).

**URLs read**
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=19056269,18358695&rettype=abstract&retmode=text
- https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0004373
- https://www.ebi.ac.uk/ols4/api/ontologies/hp/terms?obo_id=HP:0003128
- https://www.ebi.ac.uk/ols4/api/search?q=OMIA%20GYS1&rows=3

# Glycogen Storage Disease Type 0b (muscle and heart glycogen synthase deficiency, *GYS1*): knowledge-base research report

**How this report was built.** The disease researched is MONDO:0012693 (glycogen storage disease due to muscle and heart glycogen synthase deficiency), OMIM:611556. Its causal gene is ***GYS1*** (HGNC:4706), which encodes muscle glycogen synthase.

**Sources and their limits.** PubMed article pages and Orphanet blocked automated access. HGNC REST and MedlinePlus were refused by the network proxy. Claims rest on:
- PubMed E-utilities records and abstracts;
- OLS4 (the EBI Ontology Lookup Service) ontology records;
- search-engine snippets of secondary sources (KEGG, MedlinePlus, Duke Scholars, a White Rose repository review).

Abstract quotes are short excerpts under 125 characters, because full verbatim abstracts could not be reproduced. Where a section has no retrievable data, the report says so.

---

## 1. Disease information

**Overview.** GSD0b is an autosomal recessive glycogen storage disease. Biallelic loss-of-function variants in *GYS1* cause near-absent glycogen in skeletal and cardiac muscle.

- It was first described in 2007 in three siblings carrying a "homozygous stop mutation (R462-->ter) in the muscle glycogen synthase gene" (Kollberg et al., N Engl J Med 2007, PMID 17928598). The oldest brother "died from sudden cardiac arrest at the age of 10.5 years." The KEGG entry summarizes the younger brother's findings as "muscle fatigability, hypertrophic cardiomyopathy, and an abnormal heart rate and blood pressure while exercising" ([KEGG H01949](https://www.kegg.jp/entry/H01949)).
- The phenotype has since widened. It now runs from childhood exercise-induced sudden cardiac death to adult-onset myopathy without heart disease (Musumeci 2022, PMID 35641353; Llauradó 2025, PMID 40398079; Donoghue 2025, PMID 40536305).
- It is distinct from GSD0a (liver glycogen synthase, *GYS2*). GSD0a presents with fasting hypoglycaemia.

**Identifiers** (MONDO record via OLS4):

| Resource | ID |
|---|---|
| MONDO | MONDO:0012693 (glycogen storage disease due to muscle and heart glycogen synthase deficiency) |
| OMIM | 611556 |
| Orphanet | ORPHA:137625 |
| MeSH | C566917 |
| UMLS | C1969054 |
| SNOMED CT | 725027004 |
| MedGen | 409741 |
| GARD | 0010760 |
| NANDO | 2201152 |
| KEGG Disease | H01949 |
| ICD-10 / ICD-11 | Not retrieved; the MONDO record carries no ICD xref and Orphanet was inaccessible |

**Synonyms.** Synonyms listed in MONDO:
- Exact: GSD type 0b; glycogen storage disease type 0b; GSD due to muscle and heart glycogen synthase deficiency; glycogen storage disease due to glycogen synthase deficiency of heart; glycogenosis due to muscle and heart glycogen synthase deficiency; glycogenosis type 0b; heart glycogen storage disease due to glycogen synthase deficiency.
- Related: glycogen storage disease 0, muscle; glycogen storage disease type 0, muscle; GSD0B.

**Data provenance.** All knowledge comes from individual-patient case reports and small family series, about 15–20 patients in published abstracts. There is no registry, EHR cohort or aggregated epidemiological dataset.

**A note on the MONDO definition.** The MONDO definition text says "homozygous missense mutations." The primary report (PMID 17928598) describes a **stop (nonsense)** mutation, R462X. The primary source should take precedence.

---

## 2. Etiology

**Causal factors**
- **Genetic, monogenic:** biallelic pathogenic *GYS1* variants. These cause loss of muscle glycogen synthase activity, so glycogen cannot be synthesized in skeletal and cardiac muscle (PMID 17928598; PMID 19699667).

**Risk factors**
- **Genetic:** homozygous or compound heterozygous *GYS1* loss-of-function variants. Several reported families are homozygous, which suggests consanguinity or founder background. However, consanguinity rates were not retrievable from the abstracts.
- **Environmental or triggering factors:** physical exertion is the main trigger for cardiac events.
  - Cameron 2009 patient: "collapsing during a bout of exercise, resulting in death" (PMID 19699667).
  - Sukigara 2012 patient: recurrent syncope with weakness and myalgia (title of PMID 21958591).
  - MedlinePlus GYS1 page: risk of cardiac arrest is increased "particularly after physical activity" ([MedlinePlus GYS1](https://medlineplus.gov/genetics/gene/gys1)).
- **Age and sex:** no sex bias is reported. Childhood is the highest-risk period for sudden death.

**Protective factors**
- No genetic protective or modifier alleles have been reported in humans.
- Some genotypes are associated with milder disease. These are splice-site c.678+1G>C/A and missense p.Asp145His, which occurred in adult-onset patients without cardiomyopathy (PMID 35641353; PMID 40398079). It is plausible, but unproven, that residual activity or partial correct splicing is protective. Llauradó found "skipping of exon 4 in half of the transcripts and retention of intron 4 in the remainder" (PMID 40398079).

**Gene–environment interaction**
- Exercise acts as the environmental trigger on a substrate-deficient myocardium. This interaction is inferred from case histories; it has not been tested formally.
- No CTD or GWAS gene–environment data exist for this disease.

---

## 3. Phenotypes

Frequencies are qualitative, because the published series are very small.

| Phenotype | HPO term | Type | Onset | Severity / course | Frequency (evidence) |
|---|---|---|---|---|---|
| Sudden cardiac death | HP:0001645 (Sudden cardiac death) | Clinical event | Childhood (8–12 y) | Fatal, exercise-related | Several index cases: ages 10.5, 8 and 12 (PMIDs 17928598, 19699667, 21958591) |
| Cardiac arrest | HP:0001695 (Cardiac arrest) | Sign | Childhood | Fatal or near-fatal | "died of cardiac arrest at age 12" (PMID 21958591) |
| Hypertrophic cardiomyopathy | HP:0001639 (Hypertrophic cardiomyopathy); see also HP:0001712 (Left ventricular hypertrophy) | Sign / imaging | Childhood | Progressive | Kollberg sibling; Donoghue describes the "natural history of cardiac manifestations" (PMID 40536305) |
| Abnormal heart rate and blood pressure response to exercise | No exact HPO term found | Functional test finding | Childhood | Exercise-related | Kollberg sibling (KEGG H01949) |
| Syncope (exertional) | HP:0001279 (Syncope) | Symptom | Childhood | Recurrent, episodic | Sukigara case (PMID 21958591) |
| Exercise intolerance / muscle fatigability | HP:0003546 (Exercise intolerance); HP:0009020 (Exercise-induced muscle fatigue); HP:0003473 (Fatigable weakness) | Symptom | Childhood–adult | Mild–moderate | Common (PMIDs 17928598, 35641353) |
| Muscle weakness and myopathy (adult-onset form) | HP:0001324 (Muscle weakness); HP:0003198 (Myopathy); HP:0003701 (Proximal muscle weakness), proximal distribution not confirmed | Sign | Adult | Slowly progressive, "quite benign" | Musumeci (2 patients), Llauradó (1 patient), Donoghue "adult survivors with myopathy" |
| Myalgia (exercise-induced) | HP:0003326 (Myalgia); HP:0003738 (Exercise-induced myalgia) | Symptom | Childhood–adult | Episodic | Sukigara case (PMID 21958591) |
| Absence or depletion of muscle glycogen | HP:0012269 (Abnormal muscle glycogen content) | Laboratory / biopsy finding | Any age | Defining finding | Universal: "glycogen depletion in all muscle fibers" (PMID 21958591); "paucity of glycogen staining" (PMID 40536305) |
| Oxidative (type 1) fibre predominance | HP:0003803 (Type 1 muscle fiber predominance) | Biopsy finding | — | — | "predominance of oxidative fibers" (PMID 17928598) |
| Mitochondrial proliferation in muscle | HP:0003200 (Ragged-red muscle fibers), whose exact synonym is "Mitochondrial proliferation in muscle tissue" | Biopsy finding | — | — | PMIDs 17928598 and 19699667 |

Other notes on phenotypes:
- **Asymptomatic affected sibling:** the Kollberg sister was asymptomatic but had low muscle glycogen (MONDO definition, from PMID 17928598).
- **Quality of life:** no EQ-5D, SF-36 or other quality-of-life data exist. Exercise restriction and fear of sudden death are the plausible drivers of impact, but this is not quantified.

---

## 4. Genetic and molecular information

**Causal gene**
- *GYS1*, glycogen synthase 1 (muscle); HGNC:4706 (via OLS4 identifiers.org link).
- The enzyme transfers glucose from UDP-glucose onto the non-reducing ends of glycogen: GO:0004373 (alpha-1,4-glucan glucosyltransferase (UDP-glucose donor) activity), whose synonym is "glycogen (starch) synthase activity". It takes part in GO:0005978 (glycogen biosynthetic process).
- Per MedlinePlus, the enzyme "is produced in most cells but is most abundant in heart (cardiac) muscle and muscles used for movement (skeletal muscles)" ([MedlinePlus GYS1](https://medlineplus.gov/genetics/gene/gys1)).
- The OMIM gene entry, chromosomal locus, and UniProt and Ensembl IDs could not be retrieved, because HGNC REST was refused.

**Reported pathogenic variants** (all germline, all biallelic):

| Variant | Type | Zygosity | Phenotype | Source |
|---|---|---|---|---|
| p.Arg462Ter (R462X) | Nonsense; predicted loss of function | Homozygous | Childhood sudden cardiac death, HCM, exercise intolerance | PMID 17928598 |
| Two-base-pair deletion, exon 2 | Frameshift | Homozygous | Sudden death during exercise at 8 y; diagnosable from fibroblasts | PMID 19699667 |
| Variant not given in abstract | — | — | Recurrent syncope, death at 12 y (Japanese) | PMID 21958591 |
| c.678+1G>C | Canonical splice donor | Homozygous | Adult myopathy, no cardiomyopathy | PMID 35641353 |
| c.630G>C, p.Asp145His (exon 3) | Missense | Homozygous | Adult myopathy, no cardiomyopathy | PMID 35641353 |
| c.678+1G>A | Splice donor; exon 4 skipping or intron 4 retention | Not stated in retrieved quote | Adult myopathy (56-year-old woman) | PMID 40398079 |
| Multiple variants (10 individuals, 7 families) | Not available from the abstract | — | Paediatric cardiac disease plus adult survivors | PMID 40536305 |

- **ACMG classification, ClinVar, gnomAD allele and carrier frequencies:** not retrieved.
- **Functional consequence:** loss of function, with absent glycogen synthesis. No gain-of-function or dominant-negative mechanism is reported in humans. (Contrast the dominant gain-of-function equine variant in §14.)
- **Somatic origin:** not applicable.
- **Modifier genes:** none reported in humans. In horses, an *RYR1* variant worsens *GYS1*-related myopathy (PMID 19056269).
- **Epigenetic findings and chromosomal abnormalities:** none reported.

---

## 5. Environmental information

- **Environmental factors and toxins:** none known.
- **Lifestyle:** strenuous or sustained exercise is the main precipitant of syncope and arrest (PMIDs 19699667, 21958591).
- **Infectious agents:** not applicable.

---

## 6. Mechanism and pathophysiology

### Causal chain

1. Biallelic *GYS1* loss-of-function variants (nonsense, frameshift, splice, missense) **lead to** absent or markedly reduced muscle glycogen synthase. This is demonstrated by absent glycogen synthase protein and activity in biopsies and fibroblasts (PMIDs 17928598, 19699667, 40398079).
2. Loss of GS activity **results in** failure to build glycogen from UDP-glucose (CHEBI:18066 (UDP-D-glucose)) in skeletal and cardiac muscle. Glycogen (CHEBI:28087 (glycogen)) is therefore nearly absent in muscle fibres, which is demonstrated on biopsy (PMIDs 21958591, 40536305).
3. Glycogen depletion **leads to** a compensatory shift to oxidative metabolism:
   - oxidative-fibre predominance and mitochondrial proliferation, demonstrated in human biopsy (PMIDs 17928598, 19699667);
   - "a shift towards oxidative metabolism due to reduced glycogen levels," demonstrated in patient muscle and cells (PMID 40398079).
4. **Branch A, skeletal muscle.** Without a glycogen buffer, energy supply fails during intense or anaerobic exercise. This **results in** fatigability, myalgia and exercise intolerance, and in some adults a slowly progressive myopathy. The step from energy failure to symptoms is inferred by analogy with other muscle glycogenoses and is supported by mouse data: muscle *Gys1* knockout "exhibited markedly reduced exercise and endurance capacity" (PMID 26977394).
5. **Branch B, heart.**
   - Lack of myocardial glycogen **leads to** an inability to meet acute energy demand during exertion. This **results in** abnormal heart rate and blood pressure responses, arrhythmia or syncope, and sudden cardiac arrest. Exertional triggering is clinically observed, but the arrhythmic mechanism is **inferred**, not demonstrated.
   - Hypertrophic cardiomyopathy develops in some patients. The mechanism is unknown; a compensatory or remodelling response is hypothesized.
6. **Developmental branch (mouse only).** In mice, absent heart glycogen **leads to** abnormal cardiac development between 11.5 and 14.5 dpc and perinatal death in about 90% of null animals (PMID 15282316). Whether this applies to human cardiac development is **unproven**.

### Checklist details

- **Pathways:** glycogen synthesis (GO:0005977 (glycogen metabolic process), GO:0005978 (glycogen biosynthetic process)) and glucose metabolism (GO:0006006 (glucose metabolic process)). Glycogen synthase is allosterically activated by D-glucose 6-phosphate (CHEBI:14314 (D-glucose 6-phosphate)), which comes from D-glucose (CHEBI:17634 (D-glucose)); this is standard biochemistry, not retrieved from a disease source. Insulin–GSK3 regulation of GS is upstream but not specifically studied in GSD0b.
- **Cellular processes:** compensatory mitochondrial biogenesis; fibre-type switching toward type I. Relevant GO terms: GO:0006936 (muscle contraction); GO:0007507 (heart development) (mouse).
- **Protein dysfunction:** loss of function. In-vitro or structural studies of missense variants such as p.Asp145His were not found.
- **Immune involvement:** none reported.
- **Tissue damage:** not well characterized. HCM is present in some patients, and Cameron reported histology "indicative of mitochondrial proliferation and oxidative compensation" (PMID 19699667).
- **Cell types:** CL:0000746 (cardiac muscle cell); CL:0008002 (skeletal muscle fiber); CL:0002211 (type I muscle cell); CL:0000057 (fibroblast), which serves as a diagnostic cell (PMID 19699667).
- **Omics, single-cell, spatial and CRISPR data:** none available for this disease.

---

## 7. Anatomical structures affected

- **Primary organs:**
  - UBERON:0000948 (heart), specifically UBERON:0002349 (myocardium) and UBERON:0002084 (heart left ventricle), the site of hypertrophy;
  - UBERON:0001134 (skeletal muscle tissue). Biopsies are typically taken from UBERON:0001377 (quadriceps femoris), but the biopsy site used in GSD0b reports was not confirmed.
- **Body systems:** cardiovascular and musculoskeletal.
- **Subcellular:** GO:0005829 (cytosol) and GO:0042587 (glycogen granule), where GS acts. Mitochondria show compensatory proliferation.
- **Laterality:** systemic and bilateral.

---

## 8. Temporal development

- **Onset:** childhood is typical for the cardiac form, with events at about 8–12 years (PMIDs 17928598, 19699667, 21958591). Adult onset occurs in the myopathic form (PMIDs 35641353, 40398079).
- **Onset pattern:** sudden collapse during exercise may be the first event. The Cameron patient died during exercise; whether that was the first symptom is not stated in the retrieved quote. Otherwise onset is insidious with fatigability.
- **Course:** lifelong.
  - Cardiac disease can progress; Donoghue describes the "natural history of cardiac manifestations" found through cascade testing (PMID 40536305).
  - The adult myopathic form has "a quite benign disease course" (PMID 35641353).
- **Remission:** none.
- **Critical period:** childhood and adolescence, during exertion.
- **Staging:** no formal disease staging exists.

---

## 9. Inheritance and population

- **Inheritance:** autosomal recessive, HP:0000007 (Autosomal recessive inheritance).
- **Penetrance and expressivity:** biochemical penetrance appears complete, since every genotyped affected person lacks muscle glycogen. Clinical expressivity is highly variable, even within a family: the Kollberg sister was asymptomatic while her brothers had sudden death or HCM.
- **No evidence found for:** anticipation, germline mosaicism or founder effects.
- **Prevalence:** unknown, and very rare. Only about 15–20 published patients were identified in this search (for example, 10 individuals from 7 families in PMID 40536305). Orphanet prevalence could not be retrieved.
- **Carrier frequency:** not retrieved.
- **Populations reported:**
  - Scandinavian family (Kollberg, Sweden-based group);
  - Japanese patient (PMID 21958591);
  - Italian adults (Musumeci, PMID 35641353);
  - Spanish patient (Llauradó, PMID 40398079);
  - families in Donoghue (PMID 40536305).

  The nationalities for Kollberg, Musumeci and Llauradó are inferred from author affiliations and were not verified.
- **Sex ratio:** both sexes are affected.

---

## 10. Diagnostics

- **Muscle biopsy** (NCIT:C51895 (Muscle Biopsy)) is the key test. Findings: near-absent PAS (periodic acid–Schiff) staining for glycogen, oxidative and type 1 fibre predominance, and mitochondrial proliferation (PMIDs 17928598, 21958591, 40536305). Biochemical GS activity can be measured in muscle.
- **Skin fibroblasts:** GS deficiency is "diagnosable from skin fibroblasts" (title, PMID 19699667), which allows post-mortem or less invasive diagnosis.
- **Cardiac evaluation:**
  - NCIT:C16525 (Echocardiography Test), for HCM and left ventricular hypertrophy;
  - NCIT:C38053 (Electrocardiography);
  - NCIT:C38064 (Holter Monitoring);
  - NCIT:C168192 (Exercise Cardiac Stress Test), which detects abnormal heart rate and blood pressure responses to exercise (PMID 17928598).
- **Laboratory tests:** serum creatine kinase (HP:0003236 (Elevated circulating creatine kinase activity)) and lactate response to exercise. Specific values were not retrieved.
- **Genetic testing:**
  - *GYS1* sequencing, as a single gene or within glycogen-storage and cardiomyopathy panels;
  - whole-exome sequencing (NCIT:C101295 (Whole Exome Sequencing)) and molecular autopsy after sudden death, which is how cascade-detected families arise (PMID 40536305);
  - RNA studies to confirm splice variants (PMID 40398079).
  - Chromosomal microarray, karyotype, FISH, mtDNA and repeat-expansion testing are not relevant.
- **Differential diagnosis:**
  - other glycogenoses: GSD V (McArdle) and GSD VII, where glycogen is normal or increased rather than absent; Pompe disease; PRKAG2 and Danon disease as glycogen-storage HCM;
  - GSD XV (*GYG1*), a distinct glycogenin defect;
  - mitochondrial myopathies, because of the mitochondrial proliferation on biopsy;
  - channelopathies such as CPVT and long QT (HP:0001657 (Prolonged QT interval)) in exertional sudden death.

  **Distinguishing feature:** muscle glycogen is absent on biopsy.
- **Screening:** there is no newborn screening. Cascade testing of siblings is recommended in practice; Donoghue identified individuals this way (PMID 40536305).
- **Clinical criteria:** no standardized diagnostic criteria were found.

---

## 11. Outcome and prognosis

- **Mortality:** sudden cardiac death in childhood occurs in a substantial share of reported index cases (at least 3 of the early published families: PMIDs 17928598, 19699667, 21958591). Survival statistics are unavailable.
- **Adult form:** survival into adulthood with myopathy and no cardiac disease is possible; the course is "quite benign" (PMID 35641353), with a patient aged 56 (PMID 40398079).
- **Prognostic factors:** genotype appears to matter. Truncating variants are seen in fatal paediatric cases and splice or missense variants in adult myopathy, but this pattern is inferred from few cases. Cardiac involvement (HCM, an abnormal exercise test) also signals higher risk.
- **Not available:** quality-of-life and disability data; prognostic biomarkers.

---

## 12. Treatment

No disease-specific therapy exists. Management is supportive and preventive, based on expert practice and case reports rather than trials.

- **Exercise restriction or avoidance of strenuous exertion.** This is inferred from the exertional mechanism. No NCIT term was found for exercise restriction.
- **Cardiac surveillance:** echocardiography, ECG, Holter monitoring and exercise testing, with NCIT terms as in §10.
- **Antiarrhythmic and heart-failure care:**
  - NCIT:C29576 (Beta-Adrenergic Antagonist) and NCIT:C93238 (Implantable Cardioverter-Defibrillator) for high-risk patients. Specific use in GSD0b was not documented in the retrieved abstracts; it follows standard HCM/arrhythmia care.
  - NCIT:C15246 (Heart Transplantation) for end-stage cardiomyopathy is theoretical; no reported GSD0b case was found.
- **Genetic counselling:** NCIT:C15240 (Genetic Counseling).
- **Advanced therapies:** no gene or RNA therapy targets GSD0b. Notably, *GYS1* is itself a *target* for **inhibition** in other diseases (Pompe and Lafora disease). Examples include antisense oligonucleotides (PMIDs 25350581, 40268518, 37700152), a small-molecule GYS1 inhibitor (PMID 39171753), and siRNA (PMID 39604266). This creates an on-target safety concern: such therapies could reproduce GSD0b-like cardiac risk. That concern is inferred, not shown in a retrieved source.
- **Clinical trials:** none for GSD0b.
- **Pharmacogenomics:** none.

---

## 13. Prevention

- **Primary prevention:** carrier testing and prenatal or preimplantation diagnosis in families with known variants (standard AR counselling).
- **Secondary prevention:** cascade genetic testing of siblings of probands, followed by cardiac screening. This identified presymptomatic individuals in PMID 40536305.
- **Tertiary prevention:** avoid strenuous exercise; regular cardiac monitoring; ICD for patients at high arrhythmic risk.
- **Not applicable:** vaccines, public-health and environmental measures.

---

## 14. Other species and natural disease

- **Horse,** NCBITaxon:9796 (Equus caballus): **Polysaccharide storage myopathy type 1** is caused by a *GYS1* missense variant.
  - The MONDO term is MONDO:1012649 (polysaccharide storage myopathy, type 1, horse).
  - McCue et al. (Genomics 2008, PMID 18358695) found "a mutation resulting in an arginine-to-histidine substitution in a highly conserved region of GS." The variant is "identical by descent among horse breeds." The disease is "characterized by abnormal glycogen accumulation in skeletal muscle and muscle damage with exertion."
  - Unlike human GSD0b, this is a **dominant gain-of-function** variant that causes glycogen **excess**. It is the mechanistic mirror image of the human disease.
  - It is modified by an *RYR1* variant: "horses with both the GYS1 and RYR1 mutations had a more severe clinical phenotype" in Quarter Horse-related breeds (PMID 19056269).
  - The "R309H" designation used in the literature could not be confirmed from the retrieved abstract.
- **Other species:** no natural loss-of-function *GYS1* disease was identified in other species.
- **Zoonotic potential:** none.

---

## 15. Model organisms

**Mouse (NCBITaxon:10090 (Mus musculus)) models**

1. **Constitutive *Gys1*-null (MGSKO)**, Pederson et al., Mol Cell Biol 2004 (PMID 15282316):
   - "approximately 90% of GYS1-null animals died soon after birth due to impaired cardiac function";
   - "Defects in cardiac development began between 11.5 and 14.5 dpc";
   - in survivors, "Glycogen synthase and glycogen were undetectable in cardiac muscle and skeletal muscle."
   - **Recapitulation:** it reproduces muscle and heart glycogen absence and cardiac vulnerability. **Limitation:** the embryonic cardiac developmental defect has not been documented in humans.
2. **Surviving MGSKO metabolic phenotype**, Pederson et al., Diabetes 2005 (PMID 16306363). The mice "lack skeletal muscle glycogen due to disruption of the GYS1 gene," "were 5-10% smaller than wild-type littermates," and "overall glucose tolerance is actually improved."
3. **Adult inducible muscle-specific *Gys1* knockout**, Xirouchaki et al., Mol Metab 2016 (PMID 26977394):
   - "≥85% reduction in muscle gys1 mRNA and protein";
   - impaired glucose tolerance;
   - "markedly reduced exercise and endurance capacity."
   - It models the skeletal-muscle exercise-intolerance branch.
4. **Inducible *Gys1* knockout and crosses with Lafora and adult polyglucosan body disease models** (PMIDs 33277363, 33034425). These are used for substrate-reduction research, not GSD0b phenotyping.

**Other model types**
- **Human cellular:** patient fibroblasts (PMID 19699667) and patient muscle and cell studies (PMID 40398079).
- **Not available:** zebrafish, Drosophila, iPSC-derived cardiomyocyte or organoid GSD0b models.
- **Resources:** the MGI *Gys1* marker page ([MGI:101805](https://www.informatics.jax.org/marker/MGI:101805)) appeared in search results; its MGI ID was not confirmed by a direct lookup.

---

## Key references (PMIDs retrieved this session)

| PMID | Study | Evidence type |
|---|---|---|
| 17928598 | Kollberg 2007, NEJM: first description, R462X | Human |
| 19699667 | Cameron 2009, Mol Genet Metab: exon 2 deletion, fibroblast diagnosis | Human |
| 21958591 | Sukigara 2012, Neuromuscul Disord: syncope, death at 12 | Human |
| 35641353 | Musumeci 2022, Neuromuscul Disord: adult myopathy without cardiomyopathy | Human |
| 40398079 | Llauradó 2025, Mol Genet Metab: c.678+1G>A splice consequences | Human / in vitro |
| 40536305 | Donoghue 2025, Am J Med Genet A: 10 individuals, 7 families | Human |
| 15282316 | Pederson 2004, Mol Cell Biol: *Gys1*-null cardiac development | Mouse |
| 16306363 | Pederson 2005, Diabetes: glucose metabolism in MGSKO | Mouse |
| 26977394 | Xirouchaki 2016, Mol Metab: inducible muscle *Gys1* knockout | Mouse |
| 18358695 | McCue 2008, Genomics: equine PSSM1 | Horse |
| 19056269 | McCue 2009, Neuromuscul Disord: *RYR1* modifier | Horse |

Supporting web sources: [KEGG H01949](https://www.kegg.jp/entry/H01949), [MedlinePlus GYS1](https://medlineplus.gov/genetics/gene/gys1), [Duke Scholars record of Donoghue 2025](https://scholars.duke.edu/publication/1680052), [White Rose review of cardiac GSD (Pinós et al.)](https://eprints.whiterose.ac.uk/id/eprint/227517/1/65655_2_merged_1743421687.pdf), [Pederson 2004 on PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC479719).

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 18 |
| Resolved | 18 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 12 |
| Quoted claims found in source | 11 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 18 |
| On topic | 14 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:19699667` *(abstract only)*: "diagnosable from skin fibroblasts"
  - Text part not found as substring: 'diagnosable from skin fibroblasts' (note: only abstract available for PMID:19699667, full text may contain this excerpt)

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 59 |
| Resolved | 55 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 45 |
| Terms named correctly | 43 |
| Terms named as a **different** term | 1 |
| Terms whose name is worth a second look | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0012693` (3 mentions) - the report calls it "if available", "glycogen storage disease due to muscle and heart glycogen synthase deficiency"; MONDO calls it **glycogen storage disease due to muscle and heart glycogen synthase deficiency**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `GO:0004373` (3 mentions) - the report calls it "alpha-1,4-glucan glucosyltransferase"; GO calls it **alpha-1,4-glucan glucosyltransferase (UDP-glucose donor) activity**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0012693` - called "if available", "glycogen storage disease due to muscle and heart glycogen synthase deficiency"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:611556` (2 mentions)
- `ORPHA:137625` (1 mention), reported as "Orphanet"
- `MGI:101805` (2 mentions)
