---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-10T14:26:57.474205'
end_time: '2026-12-10T14:32:46.523813'
duration_seconds: 349.05
template_file: templates/disease_pathophysiology_research.md
template_sha: f452f0a9c7e3536175154b9683c45663f686f283
template_variables:
  disease_name: Glycogen Storage Disease Type 0a
  mondo_id: MONDO:0009414
  category: Mendelian
  causal_genes: GYS2
  omim_id: OMIM:240600
  synonyms: glycogen synthase deficiency; GSD due to hepatic glycogen synthase deficiency;
    GSD type 0a; glycogen storage disease due to glycogen synthase deficiency of liver;
    glycogen storage disease due to hepatic glycogen synthase deficiency; glycogen
    storage disease due to liver glycogen synthase deficiency; glycogenosis type 0a;
    liver glycogen storage disease due to glycogen synthase deficiency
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
  web_search_requests: 11
  num_turns: 20
  total_cost_usd: 1.1849131400000001
  session_id: 7d6963d6-991f-45e0-8858-20ab2895a9ce
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 115
  retrieval_calls: 113
  assistant_text_blocks: 2
citation_count: 3
reference_validation:
  total_references: 18
  verified: 18
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 1
  quotes_valid: 1
  relevance_assessed: 18
  on_topic: 16
  validator_version: 0.8.0
term_validation:
  total_terms: 52
  verified: 48
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 37
  labels_matching: 36
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0009414
    reported_labels:
    - if available
    - glycogen storage disorder due to hepatic glycogen synthase deficiency
    ontology_label: glycogen storage disorder due to hepatic glycogen synthase deficiency
  not_configured: 3
  not_configured_terms:
  - OMIM:240600
  - ORPHA:2089
  - MGI:2385254
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Glycogen Storage Disease Type 0a
- **MONDO ID:** MONDO:0009414 (if available)
- **Causal gene(s):** GYS2
- **OMIM:** OMIM:240600
- **Synonyms:** glycogen synthase deficiency; GSD due to hepatic glycogen synthase deficiency; GSD type 0a; glycogen storage disease due to glycogen synthase deficiency of liver; glycogen storage disease due to hepatic glycogen synthase deficiency; glycogen storage disease due to liver glycogen synthase deficiency; glycogenosis type 0a; liver glycogen storage disease due to glycogen synthase deficiency
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Glycogen Storage Disease Type 0a** covering all of the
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

Still researching — PubMed and some databases blocked page fetches, so I'm pulling abstracts through Europe PMC instead.

**Scope:** This report covers MONDO:0009414 (glycogen storage disorder due to hepatic glycogen synthase deficiency), OMIM:240600. The causal gene is **GYS2**, HGNC:4707 (GYS2), which encodes liver glycogen synthase. It does not cover GSD 0b, which is muscle and heart glycogen synthase deficiency caused by GYS1.

**Retrieval limits:** PubMed, OMIM, Orphanet (orpha.net), UniProt, HGNC REST, and several PMC full-text pages either blocked automated access or refused the connection through the proxy. Bibliographic data and short abstract quotes (each under 125 characters) came from the Europe PMC REST API. Ontology IDs came from the EBI OLS4 API. ClinVar, gnomAD, ClinicalTrials.gov, OMIA and MGI were not queried directly, and sections that depend on them say so.

---

## 1. Disease Information

**Overview.** GSD 0a is a rare autosomal recessive disorder of hepatic glycogen synthesis caused by biallelic pathogenic variants in **GYS2**. Without liver glycogen synthase, the liver cannot store glycogen after meals. This causes:
- fasting ketotic hypoglycemia;
- after meals, high blood glucose and high blood lactate.

Unlike most hepatic GSDs, the liver is usually not enlarged.

- Weinstein et al. 2006 (PMID 16337419): *"Patients with GSD0 typically have fasting ketotic hypoglycemia without prominent muscle symptoms."*
- Iijima et al. 2021, a review of 33 patients (PMID 33489759): *"All patients had a combination of fasting ketotic hypoglycemia and postprandial hyperglycemia/hyperlactatemia."*

**Identifiers**

| Resource | ID | Source |
|---|---|---|
| MONDO | MONDO:0009414 (glycogen storage disorder due to hepatic glycogen synthase deficiency) | OLS4 |
| OMIM | 240600 | MedGen C1855861 |
| Orphanet | ORPHA:2089 | MedGen; PhenoDis mirror |
| MedGen/UMLS | C1855861 | https://www.ncbi.nlm.nih.gov/medgen/C1855861 |
| ICD-10 / ICD-11 / MeSH | Not retrieved (Orphanet and MeSH were not reachable) | — |

**Synonyms.** MONDO lists these as exact synonyms:
- glycogen storage disease type 0a; GSD type 0a; glycogenosis type 0a;
- glycogen storage disease due to liver glycogen synthase deficiency.

Related synonyms include GSD0A, liver GSD 0, and hepatic glycogen synthase deficiency. MedGen also lists "LIVER GLYCOGEN SYNTHASE DEFICIENCY".

**Source of information.** Everything here comes from aggregated disease-level resources and published case reports or case series. No EHR-level data were used.

**History.** The deficiency was first described in identical twins. Aynsley-Green, Williamson & Gitzelmann (1977, Arch Dis Child; PMC1544763) reported a 9-year-old girl. They proposed that some children labelled with "ketotic hypoglycaemia" may in fact have this disorder.

## 2. Etiology

- **Cause.** The disease is purely genetic: biallelic germline loss-of-function variants in GYS2. Orho et al. 1998 (PMID 9691087): *"the results demonstrate that GSD-0 is caused by different mutations in the GYS2 gene."*
- **Genetic risk factors.**
  - The main risk factor is having heterozygous carrier parents, with or without consanguinity.
  - Homozygous cases often come from consanguineous families. For example, a Polish patient was homozygous for p.Phe574Leu (PMID 26937415), and Turkish families have been reported (PMID 28245189).
  - No susceptibility loci, GWAS signals or modifier genes have been reported.
- **Environmental and precipitating factors.** These do not cause the disease, but they bring out symptoms:
  - prolonged fasting, such as weaning from overnight feeds in late infancy (PMID 26937415);
  - intercurrent illness or reduced intake (an inference from the fasting physiology, not a measured risk factor).
- **Protective factors.**
  - Frequent meals, a high-protein diet, and bedtime uncooked cornstarch prevent hypoglycemia (PMIDs 26937415, 28245189, 35725468).
  - No protective genetic variants are known.
- **Gene–environment interaction.**
  - Symptoms depend on fasting length. When fasting is avoided, GYS2-deficient individuals may stay mildly symptomatic or asymptomatic. Asymptomatic or oligosymptomatic affected siblings have been described (Springer DOI 10.1007/BF01957905; MedlinePlus).
  - Carbohydrate-rich meals worsen the high glucose and lactate after meals.
  - No CTD entries were retrieved.

## 3. Phenotypes

| Phenotype | HPO term | Type | Onset / course | Frequency (source) |
|---|---|---|---|---|
| Fasting ketotic hypoglycemia | HP:0012734 (Ketotic hypoglycemia); HP:0003162 (Fasting hypoglycemia) | Lab / sign | Late infancy to early childhood; episodic with fasting | Essentially 100% of the 33-patient review (PMID 33489759) |
| Hypoglycemia | HP:0001943 (Hypoglycemia) | Lab | Episodic | Cardinal |
| Hyperketonemia / ketonuria | HP:0410175 (Hyperketonemia); HP:0002919 (Ketonuria) | Lab | Fasting | Cardinal; e.g., β-hydroxybutyrate 4.41 mmol/L after an 8 h fast (PMID 26937415) |
| Postprandial hyperglycemia, glucosuria | HP:0011998 (Postprandial hyperglycemia) | Lab | After meals | Common; can be the presenting finding and be mistaken for diabetes (PMID 12072888) |
| Postprandial hyperlactatemia | HP:0002151 (Increased circulating lactate concentration) | Lab | After meals | Common (PMID 33489759). Lactate is normal during fasting, which distinguishes this from GSD I (PMID 26937415) |
| Hepatic steatosis | HP:0001397 (Hepatic steatosis) | Imaging / pathology | Childhood | 73% (PMID 33489759) |
| Hepatomegaly | HP:0002240 (Hepatomegaly) | Sign | — | 12% (PMID 33489759); generally absent (PMIDs 16337419, 35725468) |
| Seizures (hypoglycemic) | HP:0001250 (Seizure) | Sign | Episodic | Rare (PMID 26937415) |
| Short stature / mild growth delay | HP:0004322 (Short stature) | Sign | Childhood; improves with diet | "some children may have a mild growth delay" (PMID 26937415); frequency not quantified |
| Lethargy, pallor, nausea, vomiting, fatigue | HP:0001254 (Lethargy); HP:0000980 (Pallor); HP:0002018 (Nausea); HP:0002013 (Vomiting); HP:0012378 (Fatigue) | Symptoms | Morning or fasting | Qualitative (MedGen/MedlinePlus) |
| Abnormal (reduced) hepatic glycogen | HP:0500030 (Abnormal hepatic glycogen storage) | Biopsy | — | Historical diagnostic hallmark |
| Elevated transaminases | HP:0002910 (Elevated circulating hepatic transaminase concentration) | Lab | — | Reported variably; not quantified in retrieved sources |
| Hypertriglyceridemia, osteopenia | HP:0002155 (Hypertriglyceridemia); HP:0000938 (Osteopenia) | Lab / imaging | — | Described across liver GSDs in general (PMID 35725468); not quantified for GSD 0a |

- **Absent features:** hyperalaninemia, HP:0003348 (Hyperalaninemia), is characteristically absent. PMID 26937415 describes the disorder as *"without hyperalaninemia or hyperlactacidemia"* during fasting.
- **Severity:** highly variable, from asymptomatic siblings to seizures. Kamenets et al. 2020 (PMID 32395408): *"phenotypes of GSD 0 are more variable and less specific than the reported ones."*
- **Development:** *"GSD 0 has no impact on physical or mental development"* (PMID 26937415).
- **Quality of life:** no EQ-5D, SF-36 or disease-specific quality-of-life data were found. The burden is mainly from the meal schedule and nighttime cornstarch.

## 4. Genetic / Molecular Information

**Gene**
- GYS2, glycogen synthase 2 (liver), HGNC:4707 (GYS2). NCBI Gene 2998.
- Chromosome band: MedGen gives 12p12.1; Weinstein 2006 gives 12p12.2.
- 16 exons (PMC7808955 summary via search).
- UniProt P54840 could not be retrieved.

**Variants reported (all germline; inheritance is biallelic)**

| Variant | Type | Source |
|---|---|---|
| p.Arg246Ter (exon 5); reported elsewhere as c.736C>T (R243X) | Nonsense | PMIDs 9691087, 20051115, 28245189 |
| Intron 6 splice-donor variant (G+1T→CT, as described) | Splice | PMID 9691087 |
| p.Asn39Ser, p.Ala339Pro, p.His446Asp, p.Pro479Gln, p.Ser483Pro, p.Met491Arg | Missense; mutant enzymes had severely impaired activity in vitro | PMID 9691087 |
| c.966_967delGAinsC | Frameshift | PMID 20051115 |
| c.1720T>C p.Phe574Leu (NM_021957.3), homozygous | Missense | PMID 26937415 |
| c.1145G>A | Missense | PMID 28245189 |
| c.1827dupA p.His610fs; deletion of exons 8–10 | Frameshift; structural (CNV) | PMID 33489759 |
| c.214delC, c.845delT, c.1644C>A, c.205T>A, c.929G>T, c.1169G>C, c.1703C>A | Frameshift, nonsense and missense; novel | PMID 32395408 |

- **Variant spectrum:** about 27 distinct variants were known as of the 2021 review (PMID 33489759).
- **Mechanism:** loss of function.
- **Genotype–phenotype:** no correlation has been found (PMID 33489759).
- **Not retrieved:** ACMG classifications (ClinVar) and population allele frequencies (gnomAD).
- **Modifier genes and epigenetics:** none reported.
- **Chromosomal abnormalities:** none, apart from the intragenic exon 8–10 deletion.
- **Somatic origin:** not applicable.

## 5. Environmental Information

- No toxins, infections or occupational exposures cause GSD 0a.
- The relevant lifestyle factors are fasting length and the carbohydrate and protein content of meals (see Sections 2 and 12).
- No infectious agents are involved.

## 6. Mechanism / Pathophysiology

**Causal chain**
1. Biallelic loss-of-function variants in GYS2 lead to absent or catalytically defective liver glycogen synthase (shown in vitro for the missense variants; PMID 9691087).
2. Hepatocytes then cannot convert UDP-glucose into glycogen after meals. Fed liver glycogen falls by about 95% in Gys2 knockout mice (PMID 20178984), and liver glycogen is low on biopsy in patients.
3. After meals, the branch splits:
   - 3a. Glucose that cannot be stored stays in the circulation, causing postprandial hyperglycemia and glucosuria (PMID 12072888).
   - 3b. Hepatic glucose is routed into glycolysis, causing postprandial hyperlactatemia (mechanism inferred in reviews).
   - 3c. Glucose is diverted to de novo lipogenesis, causing hepatic steatosis. This is shown in mice (*"loss of liver glycogen synthesis diverts glucose toward fat synthesis"*, PMID 28483921) and fits the 73% steatosis rate in patients (PMID 33489759).
4. During fasting, there is no glycogen reserve to break down, so the body depends early on gluconeogenesis. Mice show *"predisposition to the fasted state"* with increased gluconeogenesis (PMID 20178984).
5. Gluconeogenesis cannot keep up during longer fasts, so fasting hypoglycemia develops, with an exaggerated ketogenic response from fatty acid oxidation. This produces hyperketonemia and ketonuria.
6. Hypoglycemia with ketosis causes the symptoms: lethargy, pallor, nausea and vomiting, and occasionally seizures. Chronic metabolic stress probably contributes to mild growth delay (inferred).
7. In the mouse, an extra branch appears: hepatic insulin resistance, with reduced IRS1–Akt–GSK3 signaling in liver but not muscle, *without increased inflammatory markers* (PMID 28483921). Whether this happens in humans is unknown.

**Supporting detail**
- **Enzyme regulation:** glucose-6-phosphate (G6P) activates GYS2, which is essential for hepatic glycogen synthesis (Gys2 R582A knock-in mouse; PMID 23990365).
- **Cell type:** CL:0000182 (hepatocyte).
- **GO biological processes:** GO:0005978 (glycogen biosynthetic process), the primary defect. Downstream processes:
  - GO:0042593 (glucose homeostasis);
  - GO:0006094 (gluconeogenesis);
  - GO:0006096 (glycolytic process);
  - GO:0009749 (response to glucose).
- **GO molecular function:** a GO term for glycogen (starch) synthase activity was not found in OLS by exact label search, so none is assigned.
- **CHEBI entities:**
  - CHEBI:28087 (glycogen); CHEBI:46229 (UDP-alpha-D-glucose); CHEBI:17634 (D-glucose);
  - CHEBI:749277 (lactic acid); CHEBI:13705 (acetoacetate); CHEBI:20067 (3-hydroxybutyric acid);
  - CHEBI:17855 (triglyceride); CHEBI:16449 (alanine).
- **Immune involvement:** none (PMID 28483921 found no rise in inflammatory markers).
- **Omics:** no transcriptomic, proteomic, metabolomic, single-cell or CRISPR-screen studies of GSD 0a were found.

## 7. Anatomical Structures Affected

- **Primary organ:** UBERON:0002107 (liver), within the digestive and endocrine/metabolic systems.
- **Secondary effects:**
  - UBERON:0000955 (brain) is affected through neuroglycopenia and seizures.
  - Growth is affected.
  - UBERON:0001134 (skeletal muscle tissue) is not involved: muscle uses GYS1, and muscle symptoms are absent (PMID 16337419).
- **Cell:** CL:0000182 (hepatocyte).
- **Subcellular compartments:** GO:0005829 (cytosol); GO:0042587 (glycogen granule).
- **Lateralization:** not applicable (systemic metabolic disease).

## 8. Temporal Development

- **Onset:** usually late infancy, when overnight feeds stop (PMID 26937415). The mean onset was under 3.5 years (PMC7808955 review summary). Some patients are diagnosed late; one patient was diagnosed at 7 years.
- **Course:**
  - Lifelong, with fasting-dependent episodes.
  - Tolerance to fasting generally improves with age (inferred from the general GSD literature; not quantified for GSD 0a).
  - There are no formal stages.
- **Critical period:** infancy and early childhood, when hypoglycemic seizures are most likely and growth is most vulnerable.

## 9. Inheritance and Population

- **Inheritance:** HP:0000007 (Autosomal recessive inheritance) (PMIDs 9691087, 26937415).
- **Penetrance and expressivity:** expressivity is variable. Asymptomatic affected siblings suggest the disease may be clinically silent when fasting is limited.
- **Not reported:** anticipation and germline mosaicism.
- **Epidemiology:**
  - Fewer than 30 published cases as of 2015 (PMID 26937415; Orphanet prevalence entry, via the PhenoDis mirror).
  - 33 patients from 27 families by 2021 (PMID 33489759).
  - 7 GSD 0 cases among 93 Russian patients with hepatic GSDs (PMID 32395408).
  - Widely considered underdiagnosed: *"it is likely that GSD0 is underdiagnosed"* (PMID 12072888).
- **Populations:** cases reported from Europe (including Swiss, Russian and Polish patients), Turkey, Japan, and elsewhere.
- **Not established:** founder variants, carrier frequency (gnomAD not retrieved), and sex ratio (no sex bias expected for an autosomal disorder).

## 10. Diagnostics

**Biochemical pattern**
- Fasting: hypoglycemia with high β-hydroxybutyrate and acetoacetate, and normal lactate and alanine.
- After meals: high glucose and lactate, which can be shown with a glucose or meal challenge.
- Glucagon response is poor when fasting (PMID 26937415).

**Other tests**
- Continuous glucose monitoring, NCIT:C159776 (Continuous Glucose Monitoring System), has been used to adjust cornstarch dosing (PMC7808955 summary).
- Liver biopsy, NCIT:C51677 (Liver Biopsy), shows reduced glycogen and low or absent glycogen synthase activity. It was historically required but has now been largely replaced by genetic testing.
- Ultrasound may show steatosis.

**Genetic testing**
- Weinstein 2006 (PMID 16337419): *"Mutation analysis of the GYS2 gene (12p12.2) is a non-invasive method for making this diagnosis."*
- Next-generation sequencing (NGS) panels for hepatic GSDs, sequenced as a group, are effective (PMID 32395408).
- Whole-exome and whole-genome sequencing also detect GYS2 variants.
- Copy-number analysis (deletion/duplication testing or MLPA) is needed to catch exon deletions (PMID 33489759).
- Karyotype, FISH, mitochondrial DNA testing and repeat-expansion testing are not relevant.

**Differential diagnosis**
- Idiopathic ketotic hypoglycemia (Aynsley-Green 1977, PMC1544763).
- GSD VI and GSD IX, which typically have hepatomegaly (PMID 35725468).
- GSD I, which has fasting lactic acidosis and hepatomegaly.
- Early type 1 diabetes or MODY, because of postprandial hyperglycemia and glucosuria (PMID 12072888).
- Disorders of ketone use, adrenal insufficiency, and growth hormone deficiency.

**Screening and diagnostic criteria**
- No newborn screening exists.
- Cascade testing of siblings is reasonable, given that asymptomatic sibs have been found.
- No standardized diagnostic criteria were found.

## 11. Outcome / Prognosis

- **Prognosis:** generally good with dietary treatment. *"GSD type 0, VI, IX and XI are usually known to be responsive to the nutritional treatment"* (PMID 35725468).
- **Development and growth:** normal cognitive development is typical. Growth improves with treatment (PMID 26937415).
- **Complications:** hypoglycemic seizures, with a theoretical risk of neurological injury if hypoglycemia is not recognized; hepatic steatosis; mild growth delay.
- **No data found:** mortality, survival, long-term natural history, quality-of-life measures, or prognostic biomarkers.

## 12. Treatment

**Diet** — NCIT:C15447 (Dietary Intervention):
- Frequent meals every 3–4 hours, with a late dinner and early breakfast.
- Protein supplementation, which supports gluconeogenesis and limits postprandial hyperglycemia and lactate.
- Uncooked cornstarch, 1–1.5 g/kg at bedtime (PMID 26937415; PMID 28245189). Uncooked cornstarch is CHEBI:753068 (starch, corn); no NCIT cornstarch term was found.
- Reviews also discuss extended-release waxy maize starch and dietary strategies across hepatic GSDs (PMIDs 26835382, 18667910).
- Avoiding excess simple sugars reduces hyperlactatemia (inferred from the mechanism).

**Monitoring:** home ketone and glucose monitoring, and CGM (NCIT:C159776 (Continuous Glucose Monitoring System)).

**Other therapies**
- No drug, gene, RNA, cell or surgical therapies exist or are reported for GSD 0a.
- Pharmacogenomics is not applicable.
- No GSD 0a-specific interventional trials were identified. A 2024 protocol, NCT07614139, covers CGM in inherited metabolic disorders prone to hypoglycemia, but it is unclear whether it includes GYS2 patients.

**Response:** the case reports show clinical control with diet. Examples:
- PMID 33489759: hypoglycemia controlled by diet.
- PMID 26937415: stable growth curve on therapy.

No response rates have been published.

## 13. Prevention

- **Primary prevention:** NCIT:C15240 (Genetic Counseling) for families, with a 25% recurrence risk per pregnancy. Carrier testing and prenatal or preimplantation diagnosis are possible once the familial variants are known.
- **Secondary prevention:** early recognition in children with ketotic hypoglycemia or unexplained glucosuria (PMIDs 12072888, 16337419), and testing of siblings.
- **Tertiary prevention:** avoiding fasting, giving bedtime cornstarch, and having sick-day plans to prevent seizures.
- **Not applicable:** vaccines and public-health interventions.

## 14. Other Species / Natural Disease

- No naturally occurring GYS2 deficiency in animals was found. OMIA was not queried, so the absence is not confirmed.
- GYS2 orthologs exist in vertebrates, for example mouse Gys2 (MGI:2385254).
- There is no zoonotic relevance.

## 15. Model Organisms

**Liver-specific Gys2 knockout (LGSKO) mouse, NCBITaxon:10090 (Mus musculus)** — made with Cre/loxP (PMID 20178984):
- Fed liver glycogen is about 95% lower.
- *"They have mild hypoglycemia but dispose glucose less well in a glucose tolerance test."*
- *"This mouse model mimics the pathophysiology of glycogen storage disease 0 patients."*
- Later work showed hepatic insulin resistance and steatosis, with lipogenesis increased by 40% in hepatocytes (PMID 28483921).

**Gys2 R582A knock-in mouse**, which cannot be activated by G6P (PMID 23990365):
- Mice were modestly glucose intolerant, with less glycogen accumulation after feeding.
- The model is useful for studying enzyme regulation rather than complete enzyme deficiency.

**IMPC Gys2 tm1a(KOMP)Wtsi allele** (mousephenotype.org, MGI:2385254): lists decreased circulating glucose.

**Limitations of the models**
- Human growth delay and the strong ketotic phenotype are not fully characterized in mice.
- Mice have a faster metabolic rate and fast differently from children.

**Not found:** rat, zebrafish, iPSC or organoid models of GSD 0a.

---

## Key references
- Orho M et al., J Clin Invest 1998 — PMID 9691087
- Bachrach BE et al., J Pediatr 2002 — PMID 12072888
- Weinstein DA et al., Mol Genet Metab 2006 — PMID 16337419
- Soggia AP et al., BMC Med Genet 2010 — PMID 20051115
- Irimia JM et al., J Biol Chem 2010 — PMID 20178984
- von Wilamowitz-Moellendorff A et al., Diabetes 2013 — PMID 23990365
- Szymańska E et al., Mol Genet Metab Rep 2015 — PMID 26937415
- Bhattacharya K, Transl Pediatr 2015 — PMID 26835382
- Kasapkara ÇS et al., J Pediatr Endocrinol Metab 2017 — PMID 28245189
- Irimia JM et al., J Biol Chem 2017 — PMID 28483921
- Kamenets EA et al., JIMD Rep 2020 — PMID 32395408
- Iijima H et al., Mol Genet Metab Rep 2021 — PMID 33489759
- Massese M et al., Orphanet J Rare Dis 2022 — PMID 35725468
- Heller S et al., 2008 — PMID 18667910
- Wolfsdorf JI, 1999 — PMID 10609121
- Aynsley-Green A et al., Arch Dis Child 1977 — PMC1544763
- MedGen C1855861: https://www.ncbi.nlm.nih.gov/medgen/C1855861
- MedlinePlus: https://medlineplus.gov/genetics/condition/glycogen-storage-disease-type-0
- IMPC Gys2: https://mousephenotype.org/data/genes/MGI:2385254

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 18 |
| Resolved | 18 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 1 |
| Quoted claims found in source | 1 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 18 |
| On topic | 16 |
| Off topic | 0 |

All extracted references resolved successfully.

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
| Terms whose name was checked | 37 |
| Terms named correctly | 36 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0009414` (3 mentions) - the report calls it "if available", "glycogen storage disorder due to hepatic glycogen synthase deficiency"; MONDO calls it **glycogen storage disorder due to hepatic glycogen synthase deficiency**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0009414` - called "if available", "glycogen storage disorder due to hepatic glycogen synthase deficiency"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:240600` (2 mentions)
- `ORPHA:2089` (1 mention), reported as "Orphanet"
- `MGI:2385254` (3 mentions)
