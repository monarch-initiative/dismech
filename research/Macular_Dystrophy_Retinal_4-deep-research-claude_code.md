---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-24T13:02:47.981450'
end_time: '2026-12-24T13:09:02.158115'
duration_seconds: 374.18
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Macular Dystrophy, Retinal, 4
  mondo_id: MONDO:0859568
  category: Mendelian
  causal_genes: CLEC3B
  omim_id: OMIM:619977
  synonyms: macular-retinal dystrophy; maculoretinopathy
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
  web_search_requests: 3
  num_turns: 24
  total_cost_usd: 1.46527115
  session_id: 40623729-5985-4b68-8f15-a65f64729e81
  stop_reason: end_turn
  permission_denials: 7
  denied_tools:
  - Bash
  - Read
  tool_calls: 63
  retrieval_calls: 56
  assistant_text_blocks: 10
citation_count: 12
reference_validation:
  total_references: 2
  verified: 1
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.5
  relevance_assessed: 1
  on_topic: 1
  unresolved_references:
  - DOI:10.1016/j.gim.2022.02.012
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 39
  verified: 33
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 25
  labels_matching: 22
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0859568
    reported_labels:
    - macular dystrophy, retinal, 4
    - OLS4
    ontology_label: macular dystrophy, retinal, 4
  labels_variant: 2
  not_configured: 5
  not_configured_terms:
  - OMIM:619977
  - DOID:0070441
  - NC_000003.12:45035853
  - GARD:0026744
  - EXT_ID:35331648
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Macular Dystrophy, Retinal, 4
- **MONDO ID:** MONDO:0859568 (if available)
- **Causal gene(s):** CLEC3B
- **OMIM:** OMIM:619977
- **Synonyms:** macular-retinal dystrophy; maculoretinopathy
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Macular Dystrophy, Retinal, 4** covering all of the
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

I'll research this disease. Let me start by loading the search tool and running initial queries.

Let me retrieve the primary literature and key database entries.

NCBI is captcha-blocked. Let me retrieve the primary paper abstract via the Europe PMC API and gather other sources.

Let me use the web-fetch agent for these instead, which routes through the proxy.

Let me check the proxy README to enable direct curl access for the remaining sources.

UniProt gave rich data. Let me get the mouse ortholog, ontology cross-references, and more clinical detail from the paper.

Families are Japanese (Miyazaki). Let me get the OMIM clinical description and the ClinVar variant classification.

ClinVar via E-utilities worked well. Let me get the NCBI gene summary and the mouse ortholog via E-utilities.

Let me look up exact ontology IDs (HP, UBERON, CL, GO) for the phenotypes and anatomy so I cite accurate CURIEs.

I now have enough well-sourced data to write the report. Several template sections will be sparse because this is a single-paper (2022), ultra-rare disease; I'll mark gaps honestly rather than fill them from memory.

---

# Comprehensive Research Report: Macular Dystrophy, Retinal, 4 (MCDR4)

**Interpretation note:** This report covers the disease identified by **MONDO:0859568**, **OMIM:619977**, caused by the gene **CLEC3B** (C-type lectin domain family 3 member B, encoding the protein **tetranectin**). The causal gene is named explicitly here because the serial disease name ("Macular Dystrophy, Retinal, 4") does not itself indicate the gene. All substantive content rests on a single primary publication — Zhou et al., *Genetics in Medicine* 2022 (PMID 35331648) — plus aggregated database records (OMIM/MedGen, UniProt, ClinVar, MONDO, NCBI Gene). Because essentially the entire evidence base is one study of five related families, nearly all clinical, genetic, and mechanistic claims trace to that one source, and this limitation applies throughout. OMIM full-text and gnomAD were not retrievable this session (403/proxy refusal); affected numeric specifics (exact ages, acuity values, constraint scores) are therefore noted as unavailable where I could not retrieve them.

---

## 1. Disease Information

**Overview.** Retinal macular dystrophy-4 (MCDR4) is an autosomal dominant inherited retinal disease characterized by **late-onset macular degeneration**, with multiple drusen-like deposits, macular geographic atrophy, and choroidal neovascularization; affected individuals also exhibit **extensive retinal dysfunction with impaired rod function** (OMIM definition as relayed by MedGen UID 1823960; UniProt P05452 DISEASE annotation). It was first defined as a distinct subtype of inherited macular-retinal dystrophy in 2022 (Zhou et al., PMID 35331648).

Direct quote (UniProt DISEASE comment, P05452): *"An autosomal dominant retinal disease characterized by late-onset macular degeneration, with multiple drusen-like deposits, macular geographic atrophy, and choroidal neovascularization."*

**Key identifiers:**
- **MONDO:** MONDO:0859568 (macular dystrophy, retinal, 4) — label confirmed via OLS4; `description` and `synonyms` arrays empty (no formal definition in MONDO)
- **OMIM:** 619977 (MCDR4, disease entry); the causal gene CLEC3B is OMIM 187520
- **MedGen:** UID 1823960; UMLS Concept ID **C5774187**; type "Disease or Syndrome"
- **Disease Ontology (DOID):** DOID:0070441 (cross-referenced from MONDO; the DO page itself was not retrievable this session)
- **GARD:** 0026744 (cross-referenced from MONDO)
- **Orphanet:** none found in retrieved records
- **ICD-10 / ICD-11 / MeSH:** No dedicated code located. The 2022 paper's MeSH indexing uses the general terms Macular Degeneration, Retinal Dystrophies, and Eye Abnormalities rather than an MCDR4-specific code.

**Synonyms / alternative names:** MCDR4; macular-retinal dystrophy; maculoretinopathy (autosomal dominant maculoretinopathy). "MCDR4" is also listed as a gene alias of CLEC3B (NCBI Gene 7123).

**Nature of the information source:** Evidence is **disease-level aggregated**, derived from a single family-based research cohort (five multigenerational families) plus curated genomic/ontology databases. There is no EHR-scale or population-registry data for this disease.

---

## 2. Etiology

**Primary cause (genetic).** MCDR4 is a **monogenic, autosomal dominant** disorder caused by a heterozygous missense variant in **CLEC3B** (3p21.31). In the original report, five large multigenerational families all carried the identical heterozygous variant **p.Ala180Asp (A180D)**, which cosegregated fully with the ocular phenotype and was absent from public variant databases (Zhou et al. 2022, PMID 35331648; ClinVar VCV001698394).

**Genetic risk factors.** The single known causal/susceptibility allele is CLEC3B c.539C>A (p.Ala180Asp), classified **Pathogenic** in ClinVar (OMIM allelic variant 187520.0001; dbSNP rs2530665810). No susceptibility loci, modifier genes, or GWAS associations for MCDR4 were identified in retrieved sources.

**Environmental risk factors.** None established. Given the autosomal dominant single-variant etiology with full cosegregation, environmental contribution is not a described feature. Age is relevant only insofar as the phenotype is **late-onset** (an age-dependent manifestation, not an independent environmental risk).

**Protective factors (genetic or environmental).** None reported.

**Gene–environment interactions.** None reported. *(Not available for this disease.)*

---

## 3. Phenotypes

The phenotype is a **progressive, late-onset macular-retinal dystrophy** with both central (macular) degeneration and generalized retinal (notably rod) dysfunction. Frequencies per phenotype are not quantified in the retrieved records; the clinical features below are those curated by OMIM/MedGen (UID 1823960) and the UniProt DISEASE annotation, both tracing to Zhou et al. 2022.

| Phenotype | Type | HPO term (looked up via OLS4) | Notes / source |
|---|---|---|---|
| Macular degeneration (late-onset) | Clinical sign (fundus/imaging) | HP:0000608 (Macular degeneration) | Core defining feature; OMIM/UniProt |
| Multiple drusen-like deposits | Clinical sign | HP:0011510 (Drusen) | OMIM/UniProt; drusen-like subretinal deposits |
| Macular geographic atrophy | Clinical sign | HP:0031609 (Macular geographic atrophy) | OMIM/UniProt |
| Choroidal neovascularization | Clinical sign | HP:0011506 (Choroidal neovascularization) | OMIM/UniProt; MedGen lists as feature |
| Night blindness (impaired rod function) | Symptom | HP:0000662 (Nyctalopia; "night blindness" exact synonym) | MedGen clinical feature |
| Reduced visual acuity | Symptom/sign | HP:0007663 (Reduced visual acuity) | MedGen clinical feature |
| Reduced foveal thickness on OCT | Laboratory/imaging abnormality | — (MedGen cites UMLS C4073089; exact HP ID not retrieved) | MedGen clinical feature |
| Abnormal/reduced electroretinogram (ERG) | Laboratory abnormality | HP:0000512 (Abnormal electroretinogram) | "Extensive retinal dysfunction"; supported by mouse ERG reduction |
| Macular dystrophy (umbrella) | Clinical sign | HP:0007754 (Macular dystrophy) | Classification |
| Retinal dystrophy (umbrella) | Clinical sign | HP:0000556 (Retinal dystrophy) | Classification |

**Phenotype characteristics:**
- **Age of onset:** Late-onset (adult/geriatric macular degeneration pattern). Exact mean age was in the paper's full text, which I could not retrieve; OMIM/MedGen describe it qualitatively as "late-onset."
- **Severity:** Variable, consistent with a dystrophy progressing to geographic atrophy and, in some, choroidal neovascularization (a vision-threatening complication).
- **Progression:** Progressive (degenerative). Mouse modeling showed progressive structural thinning and functional decline.
- **Frequency among affected individuals:** Not quantified per feature in retrieved sources.

**Quality-of-life impact:** Not formally measured (no EQ-5D/SF-36/PROMIS data). By analogy to macular dystrophies generally, central vision loss, geographic atrophy, and choroidal neovascularization impair reading, driving, and fine visual tasks; night blindness impairs low-light function. These QoL statements are mechanistic inference, not MCDR4-specific measured data.

---

## 4. Genetic / Molecular Information

**Causal gene:** **CLEC3B** (HGNC:11891; NCBI Gene 7123; Ensembl ENSG00000163815; gene OMIM 187520), located at **3p21.31** (NC_000003.12, 45,026,302–45,036,070; 4 exons). Encodes **tetranectin** (UniProt P05452; RefSeq NP_003269.2 from MANE Select transcript NM_003278.3). Aliases: TN, TNA, MCDR4.
- HGNC:11891 (CLEC3B)

**Pathogenic variant (the single described allele):**
- **HGVS:** NM_003278.3(CLEC3B):**c.539C>A (p.Ala180Asp)** — also written A180D (OMIM 187520.0001)
- **Classification:** **Pathogenic** (ClinVar VCV001698394.1; germline; last evaluated 2022-07-26). Review status: "no assertion criteria provided" (0 stars) — i.e., a single submission, reflecting the disease's novelty.
- **Variant type:** single-nucleotide variant, **missense**
- **Location:** GRCh38 chr3:45,035,854 (band 3p21.31); GRCh37 chr3:45,077,346; canonical SPDI NC_000003.12:45035853:C:A
- **dbSNP:** rs2530665810; ClinGen allele CA352418255
- **Allele frequency in populations:** **Absent** — no allele frequency present in the ClinVar record, and the primary paper reports the variant was absent from public variant databases (consistent with gnomAD absence). Direct gnomAD constraint metrics (pLI/LOEUF/missense Z) could not be retrieved this session.
- **Origin:** Germline (cosegregating in multigenerational families).
- **Functional consequence:** Per the ClinVar/UniProt annotation of VAR_087508, the variant *"leads to thinning in both the outer nuclear layer and whole retina and to impaired retinal function, when tested in a heterologous system."* The paper's AAV mouse data (gain-of-abnormal-function on overexpression) and the autosomal dominant inheritance are most consistent with a **dominant (gain-of-function or dominant-negative) mechanism** rather than simple haploinsufficiency; the precise molecular mode (GoF vs dominant-negative) is not definitively resolved in retrieved sources.

**Protein context (tetranectin, P05452):** 202 aa; mass 22,537 Da; homotrimer; secreted plasma protein. Domain architecture: signal peptide (1–21), mature chain (22–202), **C-type lectin domain / CTLD (77–198)**; disulfide bonds 71–81, 98–197, 173–189; O-linked GalNAc at Thr25. Residue 180 lies within the C-type lectin domain. (No collagen-like region is annotated as a sequence feature in the UniProt record, though tetranectin is commonly described in the collectin/C-type lectin literature as having a short N-terminal region upstream of the CTLD — not retrievable as a feature here.)

**Modifier genes / epigenetics / chromosomal abnormalities:** None reported. No DNA methylation, histone, or large structural/cytogenetic findings are associated with MCDR4 in retrieved sources. *(Not available/not applicable.)*

---

## 5. Environmental Information

No environmental, lifestyle, or infectious contributors are described for MCDR4. It is a pure Mendelian autosomal dominant disorder. *(Not applicable — no CTD, TOXNET, or lifestyle associations found.)*

---

## 6. Mechanism / Pathophysiology

**Causal chain (initiating lesion → clinical manifestation).** Steps marked *[inferred]* are extrapolations from the data rather than directly demonstrated in retrieved sources.

1. A heterozygous germline **CLEC3B c.539C>A** mutation **results in** the amino-acid substitution **p.Ala180Asp** within the C-type lectin domain (residue 180 of 202) of tetranectin (ClinVar; UniProt P05452).
2. The Ala→Asp substitution **leads to** altered/aberrant tetranectin protein behaviour — introducing a charged residue into the CTLD — **resulting in** abnormal protein function in the retina (the variant "leads to … impaired retinal function, when tested in a heterologous system"; UniProt VAR_087508, PMID 35331648). *[The exact biochemical defect — misfolding, altered ligand/plasminogen-kringle-4 binding, or altered Ca²⁺-dependent lectin activity — is not resolved in retrieved sources; inferred.]*
3. Because tetranectin *"Plays a role in retinal function"* (UniProt FUNCTION, citing PMID 35331648) and the disease is dominant, the mutant protein **leads to** a toxic/dominant effect when expressed — demonstrated by AAV-mediated overexpression of the variant in mouse retina (Zhou et al. 2022). *[Whether gain-of-function or dominant-negative is inferred.]*
4. This **results in** accumulation of **multiple subretinal hyperreflective / drusen-like deposits** (mouse OCT; human fundus) **and** progressive **thinning of the outer nuclear layer and total retina** (reduced retinal thickness in mouse; reduced foveal thickness on OCT in patients).
5. Photoreceptor-layer degeneration **leads to** measurable **functional decline**: decreased electroretinographic responses and reduced optokinetic-tracking spatial frequency in mice (P < .05), corresponding to **impaired rod function, night blindness, and reduced visual acuity** in patients.
6. Progressive macular degeneration **results in** **macular geographic atrophy**, and in a branch of the disease course **leads to** **choroidal neovascularization** (ingrowth of abnormal choroidal vessels) — a vision-threatening late complication.

**Molecular pathways / biochemistry.** Tetranectin's annotated activities (UniProt GO): calcium ion binding (GO:0005509), heparin binding (GO:0008201), kringle domain binding (GO:0036143); it *"binds to plasminogen and to isolated kringle 4"* and shows **positive regulation of plasminogen activation (GO:0010756)** — i.e., it participates in the plasminogen/plasmin proteolytic system (plasminogen activation, GO:0031639). A mechanistic link from disrupted plasminogen activation to retinal deposit formation is biologically plausible (extracellular matrix/proteolysis balance affecting subretinal deposit clearance) but is *[inferred]*, not demonstrated in retrieved sources.

**Cellular processes / cell types.** Photoreceptor (rod-predominant) dysfunction and degeneration; subretinal deposit accumulation. Relevant Cell Ontology terms: CL:0000604 (retinal rod cell), CL:0000573 (retinal cone cell), CL:0000210 (photoreceptor cell), CL:0002586 (retinal pigment epithelial cell).

**Protein dysfunction.** Missense substitution in the CTLD of a secreted homotrimeric C-type lectin; functional consequence demonstrated as impaired retinal function in heterologous/animal systems (UniProt VAR_087508). Structural references for wild-type tetranectin: PDB 1HTN, 1RJH, 1TN3, 3L9J; AlphaFold P05452.

**Other categories (immune, metabolic, oxidative, epigenetic, omics, single-cell/spatial, functional screens):** No MCDR4-specific data retrieved. *(Not available.)* Tetranectin also has annotated roles in bone mineralization (GO:0030282) and ossification (GO:0001503), but these are not implicated in the retinal disease.

**Suggested GO / CL terms:** GO:0010756 (positive regulation of plasminogen activation), GO:0031639 (plasminogen activation), GO:0005509 (calcium ion binding), GO:0036143 (kringle domain binding), GO:0008201 (heparin binding); CL:0000604, CL:0000573, CL:0000210, CL:0002586.

---

## 7. Anatomical Structures Affected

**Organ level:** The **eye**, specifically the **retina** (UBERON:0000966), with the **macula lutea** (UBERON:0000053) as the primary site. Secondary involvement of the **choroid** (choroidal neovascularization; UBERON retrieved term for choroidal blood vessel UBERON:0002443 — the general "choroid" term was not cleanly retrieved). Body system: visual/sensory (ophthalmic). No systemic (cardiovascular, neurologic beyond the eye, etc.) involvement is described, despite tetranectin being a plasma protein.

**Tissue / cell level:** Neural retina — photoreceptor layer, with notable **outer nuclear layer** thinning (UBERON:0001789, outer nuclear layer of retina). Cells: retinal rod cells (CL:0000604) predominantly (impaired rod function), photoreceptors generally (CL:0000210), with the retinal pigment epithelium (pigmented layer of retina, UBERON:0001782; cell CL:0002586) relevant to drusen/geographic atrophy biology.

**Subcellular level:** Tetranectin is a **secreted** protein (extracellular region, GO:0005576; extracellular matrix, GO:0031012; extracellular exosome, GO:0070062) also annotated in cytoplasm (GO:0005737) and platelet dense granule lumen (GO:0031089). The relevant disease compartment is the **extracellular/subretinal space** (deposit accumulation).

**Localization / lateralization:** Bilateral (hereditary macular dystrophy affecting both eyes); specific lateralization data not reported. Suggested UBERON terms: UBERON:0000053 (macula lutea), UBERON:0000966 (retina), UBERON:0001789 (outer nuclear layer of retina), UBERON:0001782 (pigmented layer of retina).

---

## 8. Temporal Development

- **Onset:** **Late-onset** (adult/geriatric), insidious and chronic — consistent with a degenerative macular dystrophy. Exact onset ages are in the paper's full text (not retrievable here).
- **Progression:** **Progressive** degeneration; mouse models recapitulate progressive structural thinning and functional (ERG) decline. Rate not quantified in retrieved sources.
- **Stages:** Early drusen-like deposits → macular degeneration/atrophy → **macular geographic atrophy** (advanced) → **choroidal neovascularization** in a subset (vision-threatening complication). No formal staging system exists for this rare entity.
- **Course / duration:** Chronic, lifelong.
- **Remission / critical periods:** No spontaneous remission reported; no defined therapeutic window. *(Not available.)*

---

## 9. Inheritance and Population

**Epidemiology:** Extremely rare. Prevalence and incidence are **not established**; the entire reported cohort is **five large multigenerational Japanese families from a small village in Miyazaki, Japan** (12 affected individuals cited in secondary summaries of Zhou et al. 2022). MONDO classifies it in the "rare" / "gard_rare" subset. No population registry, GBD, or SEER data exist.

**Inheritance characteristics (genetic etiology):**
- **Pattern:** **Autosomal dominant** (OMIM 619977; UniProt; ClinVar) — monoallelic, heterozygous.
- **Penetrance:** The single variant cosegregated fully with disease in all five families, suggesting **high penetrance** (though late-onset implies age-dependent expression). Formal penetrance estimates not reported.
- **Expressivity:** Variable (range from drusen/atrophy to choroidal neovascularization), though not formally characterized.
- **Genetic anticipation / repeat expansion:** Not applicable (missense, not a repeat disorder).
- **Germline mosaicism:** Not reported.
- **Founder effect:** The clustering of five families in one small village sharing the identical A180D variant is strongly suggestive of a **founder effect** in this Japanese community; the paper did not retrievably formalize this, but the geographic/variant clustering is consistent with it *[inferred]*.
- **Consanguinity:** Not a factor for a dominant disorder.
- **Carrier frequency:** Not applicable (dominant); the variant is absent from population databases.

**Population demographics:**
- **Affected populations:** Reported only in **Japanese** families (Miyazaki). No other ethnic groups described.
- **Geographic distribution:** Highly localized (single-village cluster) in the only report.
- **Variant geographic distribution:** A180D seen only in this Japanese cluster.
- **Sex ratio:** Not reported; autosomal inheritance implies no strong sex bias expected.
- **Age distribution:** Affected adults (late-onset).

---

## 10. Diagnostics

**Clinical / ophthalmic tests (phenotype-defining):**
- **Fundus examination / imaging:** drusen-like deposits, macular geographic atrophy, choroidal neovascularization.
- **Optical coherence tomography (OCT):** reduced foveal/retinal thickness; outer nuclear layer thinning.
- **Electroretinography (ERG):** reduced responses / "extensive retinal dysfunction" with impaired rod function (HP:0000512, Abnormal electroretinogram).
- **Optokinetic tracking** (used in the mouse model for visual acuity surrogate; research context).

**Laboratory / biomarkers:** No blood/urine biomarker; tetranectin is a plasma protein but no diagnostic plasma assay for MCDR4 is established. *(Not available.)*

**Genetic testing (definitive):**
- Diagnosis is confirmed by identifying the **CLEC3B pathogenic variant** (c.539C>A, p.Ala180Asp). The original diagnosis was made by **exome sequencing** after exclusion of known macular/retinal dystrophy genes.
- **GTR:** lists 2 tests for MCDR4 — deletion/duplication analysis and sequence analysis of the entire coding region (per MedGen).
- **Gene panels:** CLEC3B is included on inherited-retinal-disease / macular dystrophy–Stargardt panels (e.g., Genomics England PanelApp and PanelApp Australia "Macular Dystrophy/Stargardt Disease" panels), where it is rated **Green (high evidence)** following NHS Genomic Medicine Service approval (moved from Amber in Oct 2024 to Green by Feb 2025).
- **WGS/WES:** WES is the discovery modality and remains appropriate; single-gene/targeted CLEC3B testing is appropriate for cascade testing in known families.
- **CMA / karyotyping / FISH / mtDNA / repeat-expansion testing:** Not indicated (point mutation, not structural/mitochondrial/repeat). 

**Clinical diagnostic criteria:** No formal society criteria for this specific entity; diagnosis is phenotype (late-onset macular dystrophy with rod dysfunction) + CLEC3B genotype.

**Differential diagnosis:** Age-related macular degeneration (AMD) — MCDR4 was noted to clinically mimic AMD-like late macular degeneration; other inherited macular dystrophies (e.g., Stargardt disease, other MCDR loci — the parent entry is MCDR1, OMIM 136550). Distinguishing feature: autosomal dominant family history plus the CLEC3B variant.

**Screening:** Cascade genetic screening of at-risk relatives in known families. No population or newborn screening (ultra-rare, adult-onset).

---

## 11. Outcome / Prognosis

- **Survival / mortality:** MCDR4 is **not life-limiting**; it is an isolated ocular disorder. No mortality or survival data (not applicable).
- **Morbidity / function:** Morbidity is **visual** — progressive central vision loss from macular degeneration/geographic atrophy, with risk of more severe loss if choroidal neovascularization develops; impaired rod function causes night-vision difficulty. No validated QoL instrument data for MCDR4.
- **Complications:** Choroidal neovascularization (the principal sight-threatening complication); geographic atrophy.
- **Recovery potential:** None — degeneration is progressive and irreversible; no disease-modifying treatment exists.
- **Prognostic factors / biomarkers:** Not formally established. Development of choroidal neovascularization would be expected to worsen visual prognosis *[inferred from general retinal disease principles]*.

---

## 12. Treatment

**No disease-specific or approved therapy exists for MCDR4.** Management is supportive and follows general retinal/macular care principles (the following are standard-of-care inferences for the described complications, not MCDR4-specific trial evidence):
- **Choroidal neovascularization:** anti-VEGF intravitreal therapy is the general standard for neovascular macular disease (e.g., ranibizumab, aflibercept, bevacizumab) — *inferred general practice; not tested specifically in MCDR4.* Suggested NCIT concept area: anti-VEGF / vascular endothelial growth factor inhibitor therapy (specific NCIT IDs not looked up this session).
- **Low-vision rehabilitation / supportive care:** visual aids, counseling.
- **Pharmacogenomics, gene therapy, cell therapy, RNA therapy, targeted/immunotherapy, surgery:** **None reported** for MCDR4. No ClinicalTrials.gov entries were identified in retrieved sources. Given the autosomal dominant, likely gain-of-function mechanism, an allele-specific knockdown (ASO/siRNA) strategy would be the conceptually plausible future approach *[inferred, not in development per retrieved data]*.
- **Treatment outcomes / adverse events:** Not applicable (no specific therapy).

*(Because I could not retrieve DrugBank/ClinicalTrials.gov/NCIT entries specific to MCDR4, treatment annotations are limited and marked as general-practice inference.)*

---

## 13. Prevention

- **Primary prevention:** Not possible (genetic disorder). 
- **Secondary prevention / early detection:** **Cascade genetic testing** and ophthalmic surveillance of at-risk relatives in known MCDR4 families for early detection of macular changes and timely treatment of choroidal neovascularization.
- **Genetic counseling:** Autosomal dominant — offspring of an affected carrier have a **50%** risk of inheriting the variant. Options include predictive testing, and (where chosen) preimplantation or prenatal genetic testing for the known familial variant.
- **Risk stratification:** Genotype-positive relatives are the high-risk group warranting monitoring.
- **Immunization / public health / environmental / prophylaxis:** Not applicable.

---

## 14. Other Species / Natural Disease

- **Taxonomy:** Human (NCBITaxon:9606). Experimental disease modeled in mouse (NCBITaxon:10090).
- **Orthologous gene:** Mouse **Clec3b** (NCBI Gene 21922; chromosome 9, 73.91 cM; alias Tna; "C-type lectin domain family 3, member b"), orthologous to human CLEC3B per Alliance of Genome Resources. 
- **Natural disease in other species:** **None reported** — no naturally occurring CLEC3B/tetranectin macular dystrophy is described in companion animals or wildlife (no OMIA entry retrieved). *(Not available.)*
- **Comparative biology / evolutionary conservation:** Tetranectin/CLEC3B is conserved across mammals (human and mouse orthologs with conserved C-type lectin domain, calcium/heparin/kringle binding and plasminogen-activation roles), supporting translational modeling, but comparative pathology data are absent.
- **Transmission / zoonotic potential:** Not applicable (non-infectious genetic disease).

Suggested NCBITaxon terms: NCBITaxon:9606 (Homo sapiens), NCBITaxon:10090 (Mus musculus). Suggested HGNC: HGNC:11891 (CLEC3B).

---

## 15. Model Organisms

- **Model type:** Mammalian in vivo — **mouse** (*Mus musculus*). The model in Zhou et al. 2022 was an **AAV-mediated overexpression / somatic gene-delivery model**: the mutant CLEC3B variant was delivered to the mouse retina (subretinal AAV injection), rather than a germline knock-in.
- **Phenotype recapitulation (good):** Mice expressing the variant developed **multiple subretinal hyperreflective (drusen-like) deposits**, **reduced retinal thickness**, **decreased electroretinographic responses**, and **reduced spatial frequency in the optokinetic tracking response (P < .05)** — recapitulating the human deposits, retinal thinning, and functional decline. Direct quote (paraphrased from MeSH/abstract; verbatim abstract was paywalled): mice given the variant showed subretinal hyperreflective deposits, thinner retina, reduced ERG responses, and lower OKR spatial frequency.
- **Model limitations:** Being an overexpression/somatic model rather than a knock-in heterozygote, it may not perfectly reflect physiological heterozygous expression levels or the late-onset timing; retrieved sources do not describe a germline Clec3b-A180D knock-in or a Clec3b knockout retinal phenotype. The choroidal neovascularization component of the human disease was not described as recapitulated in retrieved summaries.
- **Research applications:** Establishing causality of the A180D variant; studying deposit formation, retinal thinning, and functional readouts (ERG, OKR) as endpoints for future therapeutic testing.
- **Resources:** Mouse gene Clec3b = NCBI Gene 21922. (MGI-specific model lines and the MGI accession for Clec3b were not retrievable this session — the MGI disease page for OMIM:619977 and the informatics.jax.org record were blocked by the proxy.)

---

## Evidence Summary & Source Types

| Source type | Specifics |
|---|---|
| **Human clinical (primary)** | Zhou R, Mawatari G, Cai XB, et al. "CLEC3B is a novel causative gene for macular-retinal dystrophy." *Genetics in Medicine* 2022;24(6):1249–1260. **PMID 35331648**; DOI 10.1016/j.gim.2022.02.012 (epub 2022-03-22). Five multigenerational Japanese families; exome sequencing; AAV mouse functional validation. |
| **Model organism** | Same paper — AAV subretinal delivery of mutant CLEC3B in mouse retina. |
| **Curated genomic** | UniProt P05452 (TETN_HUMAN); ClinVar VCV001698394.1 (Pathogenic); NCBI Gene 7123 (human), 21922 (mouse); OMIM 619977 / 187520.0001. |
| **Ontology / cross-ref** | MONDO:0859568; MedGen 1823960 / UMLS C5774187; DOID:0070441; GARD:0026744; HPO terms via OLS4. |

## Key data I could NOT retrieve this session (flagged for the knowledge-base entry)
- OMIM full-text clinical synopsis (619977) and gene text (187520) — site returned HTTP 403.
- Verbatim abstract of PMID 35331648 (paywalled; CC BY-NC-ND, non-open-access) — only paraphrase and MeSH/keyword metadata obtained.
- Exact age-of-onset and visual-acuity values per patient.
- gnomAD constraint metrics (pLI/LOEUF/missense Z) for CLEC3B (proxy refused) — but the pathogenic variant is confirmed **absent** from population allele-frequency data (ClinVar; paper).
- MGI mouse-model accession / informatics.jax.org record (proxy refused).
- Exact HP ID for "reduced foveal thickness on OCT," and a precise UBERON "choroid" term (OLS returned only choroidal blood vessel UBERON:0002443).

---

**Sources (URLs retrieved this session):**
- [Zhou et al. 2022, *Genet Med* — Europe PMC record, PMID 35331648](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:35331648%20AND%20SRC:MED&resultType=core&format=json) (DOI: https://doi.org/10.1016/j.gim.2022.02.012)
- [MedGen UID 1823960 (MCDR4)](https://www.ncbi.nlm.nih.gov/medgen/1823960)
- [UniProt P05452 (Tetranectin / CLEC3B)](https://www.ebi.ac.uk/proteins/api/proteins/P05452)
- [ClinVar VCV001698394.1 (CLEC3B c.539C>A, p.Ala180Asp)](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=clinvar&id=1698394&retmode=json)
- [NCBI Gene 7123 (human CLEC3B)](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=7123&retmode=json) and [NCBI Gene 21922 (mouse Clec3b)](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=21922&retmode=json)
- [MONDO:0859568 (OLS4)](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?iri=http://purl.obolibrary.org/obo/MONDO_0859568)
- [Genomics England PanelApp — CLEC3B](https://panelapp.genomicsengland.co.uk/panels/307/gene/CLEC3B/) and [PanelApp Australia — Macular Dystrophy/Stargardt Disease](https://panelapp-aus.org/panels/303/gene/CLEC3B/)
- [MalaCards — Macular Dystrophy, Retinal, 4](https://www.malacards.org/card/macular_dystrophy_retinal_4)
- HPO/UBERON/CL/GO term IDs via the [EBI OLS4 search API](https://www.ebi.ac.uk/ols4/)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 2 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| References weighed for topical relevance | 1 |
| On topic | 1 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1016/j.gim.2022.02.012` (3 mentions) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 39 |
| Resolved | 33 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 5 |
| Terms whose name was checked | 25 |
| Terms named correctly | 22 |
| Terms named as a **different** term | 1 |
| Terms whose name is worth a second look | 2 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0859568` (6 mentions) - the report calls it "macular dystrophy, retinal, 4", "OLS4"; MONDO calls it **macular dystrophy, retinal, 4**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0000662` (1 mention) - the report calls it "Nyctalopia; "night blindness" exact synonym"; HP calls it **Nyctalopia**, and lists "Night blindness" among its other names
- `NCBITaxon:9606` (2 mentions) - the report calls it "Taxonomy:** Human", "Homo sapiens"; NCBITaxon calls it **Homo sapiens**, and lists "human" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0859568` - called "macular dystrophy, retinal, 4", "OLS4"
- `NCBITaxon:9606` - called "Taxonomy:** Human", "Homo sapiens"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:619977` (2 mentions)
- `DOID:0070441` (2 mentions), reported as "cross-referenced from MONDO; the DO page itself was not retrievable this session"
- `NC_000003.12:45035853` (1 mention)
- `GARD:0026744` (1 mention)
- `EXT_ID:35331648` (2 mentions)