---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-23T19:49:31.809401'
end_time: '2026-12-23T20:00:24.048048'
duration_seconds: 652.24
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Combined Oxidative Phosphorylation Deficiency 55
  mondo_id: MONDO:0859228
  category: Mendelian
  causal_genes: POLRMT
  omim_id: OMIM:619743
  synonyms: COXPD55; combined oxidative phosphorylation deficiency type 55; POLRMT-Related
    Mitochondrial Disease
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
  web_search_requests: 11
  num_turns: 31
  total_cost_usd: 2.3716081700000005
  session_id: 7896fe05-9518-42e9-825f-7096719a7d01
  stop_reason: end_turn
  permission_denials: 5
  denied_tools:
  - Bash
  - Read
  tool_calls: 81
  retrieval_calls: 76
  assistant_text_blocks: 18
citation_count: 13
reference_validation:
  total_references: 13
  verified: 12
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.077
  relevance_assessed: 12
  on_topic: 7
  unresolved_references:
  - DOI:10.1038/nature10435
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 66
  verified: 61
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 0
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0859228
    reported_labels:
    - Disease
    ontology_label: combined oxidative phosphorylation deficiency 55
  not_configured: 4
  not_configured_terms:
  - OMIM:619743
  - OMIM:601778
  - OMIM:609060
  - DOID:0070428
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Combined Oxidative Phosphorylation Deficiency 55
- **MONDO ID:** MONDO:0859228 (if available)
- **Causal gene(s):** POLRMT
- **OMIM:** OMIM:619743
- **Synonyms:** COXPD55; combined oxidative phosphorylation deficiency type 55; POLRMT-Related Mitochondrial Disease
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Combined Oxidative Phosphorylation Deficiency 55** covering all of the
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

I'll research this disease now. Let me start by loading the search tool and running initial queries.

Let me fetch the two primary papers in detail.

PMC is bot-blocked. Let me try alternative sources: Nature.com, Europe PMC, and PubMed.

Let me check the proxy README for how to fetch these sources.

Let me try the NCBI E-utilities API via curl, which returns structured data not behind reCAPTCHA.

Let me use the web-fetch agent on the eutils API endpoints, which aren't behind reCAPTCHA.

I have bibliographic data and abstracts. Now let me get fuller detail via the NCBI BioC full-text API (not CAPTCHA-gated) and the OMIM/gene resources.

Gene data confirmed. The full-text agent is running in the background. Let me gather more while it works.

HGNC:9200 and Ensembl ENSG00000099821 confirmed. Let me get the mitochondrial transcription pathway detail while the full-text agent finishes.

I have good mechanistic detail. Let me check on the background full-text agent.

There's an open-access PDF mirror. Let me fetch it for the full variant/phenotype tables.

The proxy refuses many hosts, but the BioC API worked. Let me continue gathering while that background agent runs — HPO/Orphanet annotations and ClinVar.

Let me check whether the background full-text agent has finished.

Let me get the MedGen/HPO annotations for COXPD55 via the eutils API (which worked before).

Excellent data. Let me check if the background full-text agent has completed.

Both URLs returned HTTP 200 and both were read. Neither failed.

**Read status**
- **PMC7893070 (Oláhová et al., 2021, Nat Commun, doi 10.1038/s41467-021-21279-0):** Read verbatim through the Methods section on in vitro transcription, which covers all results. The last ~30,000 characters (Methods tail, supplementary notes, references) were only summarised by the tool. The summary of that tail reported no results.
- **PMC12674971 (Fassad et al., 2026, Clin Genet, doi 10.1111/cge.70011):** Read fully verbatim. The c. (cDNA) nomenclature and allele-frequency details are in Supporting Information Table S1, which is not in this text.
- The tool's model-written summaries contained several errors where they conflicted with the verbatim tables. I used the verbatim text throughout and list the corrections at the end.

---

## Paper 1: Oláhová et al. 2021 (PMC7893070)

Eight patients from seven families. Reference transcript NM_005035.3 / NP_005026.3.

**1. Variants and inheritance (verbatim Table 1 and Results)**

| Patient (family, sex, ancestry) | Variants | Zygosity/inheritance as stated |
|---|---|---|
| P1 (F1, female, Dominican mixed) | c.1696C>T p.Pro566Ser; c.2608G>A p.Asp870Asn; c.3578C>T p.Ser1193Phe | Compound heterozygous (Fig. 2 legend). P566S and S1193F are in cis on the paternal allele; D870N is maternal. Table tags the set "(recessive)". |
| P2 (F2, female, N. European) | c.748C>G p.His250Asp; c.2225_2242del p.Pro742_Pro747del | In trans; recessive (Sanger-confirmed) |
| P3 (F3, male, British) | c.2641-1G>C (protein p.Gly881_Lys883del) | Single heterozygous variant; "dominant" per table. No second variant on WES or WGS. Segregation not possible. |
| P4 (F4, male, North American) | c.1832C>T p.Ser611Phe | De novo, dominant |
| P5 (F5, male, Iranian; consanguineous parents) | c.1923C>G p.Phe641Leu | Homozygous (recessive); parents heterozygous carriers |
| P6 (F6, female, N. European) | c.2775C>A p.Cys925* (maternal); c.2428C>T p.Pro810Ser (paternal) | Compound heterozygous; recessive |
| P7 (F7, male, Italian) and P8 (F7, male) | c.445C>T p.Gln149*; c.3037C>T p.Arg1013Cys | Recessive per table. Both probands carry both variants. An unaffected sibling carried only R1013C. |

- gnomAD frequencies from the text: P566S 2.0x10^-3; S1193F 1.61x10^-3; D870N 3.6x10^-3 (7 homozygotes); H250D 1.81x10^-4; Δ742–747 1.69x10^-4; splice variant 9.49x10^-6 (absent from 378 in-house controls); S611F absent; F641L 4.21x10^-6 (absent from Iranome); C925* 1.28x10^-4; P810S 1.46x10^-3 (4 homozygotes); Q149* 4.1x10^-6; R1013C absent.
- P3 RNA work (fibroblasts): the variant disrupts the intron 10 acceptor site and activates a cryptic site in exon 11, removing r.2641_2649. The result is an in-frame p.Gly881_Lys883del, and the transcript escapes NMD.
- The Methods state that the nonsense variants Cys925* and Glu149* were not expressed or analysed in vitro.

**2. Clinical phenotype (Results counts, n = 8)**
- Developmental delay (fine/gross motor, language, social, cognitive): 5
- Low BMI: 5
- Hypotonia: 4
- Short stature: 4
- Eye movement abnormalities: 4
- Gastrointestinal: 3
- Limb-girdle weakness: 3
- Electrolyte abnormalities: 3
- Facial weakness: 2
- Skeletal abnormalities: 2
- Dysmorphism: 2
- Renal dysfunction: 2
- Anaemia: 2
- Contractures: 1
- Neck ptosis: 1
- Sensorineural hearing loss: 1
- Epilepsy: 1
- Cardiac involvement: none ("conspicuously absent")
- Ataxia, failure to thrive, visual and brain MRI counts are not given as counts. Per-patient details:
  - **P1:** Genu varum at 1 y; proximal tubulopathy/Fanconi with hypophosphataemic rickets; stage 3 CKD; enuresis; white matter volume loss, mild ventriculomegaly, thin corpus callosum.
  - **P2:** Intellectual disability; high-frequency hearing loss; bilateral ptosis; left exotropia; constipation; FLAIR foci in frontal subcortical white matter; MRS lactate mildly raised in left insula and thalamus.
  - **P3:** Indolent PEO; bilateral ptosis; normal brain MRI. An uncle had reported PEO, never clinically confirmed.
  - **P4:** Global mild developmental delay; hypotonia; 20 words at 3.5 y; OFC 51 cm (75th centile); height 83 cm (<3rd); medullary nephrocalcinosis; low phosphate; renal hypomagnesaemia.
  - **P5:** Profound intellectual disability (IQ 20); microcephaly; severe global delay (head control 13 mo, sitting 4 y, walking 8 y); no speech; strabismus; generalised myopathy.
  - **P6:** Moderate intellectual disability; microcephaly; global delay; no speech; focal epilepsy; hypotonia; bilateral club foot; epicanthal folds; strabismus; hypotelorism; blue sclerae; dysmorphic ears; high palate; iron-deficiency anaemia and thrombocytopenia; secondary carnitine deficiency; MRI cavum (ventriculus) septi pellucidi.
  - **P7:** Predominant muscle weakness with atrophy; myopathic EMG.
  - **P8:** Proximal muscle weakness; right exotropia; myopathic EMG.
- Not reported: ataxia, failure to thrive, cardiac findings.

**3. Onset, course, survival (Table 1)**
- P1: 1 y, alive at 16 y. P2: birth, alive at 19 y. P3: 28 y (adult-onset PEO), alive at 57 y. P4: 10 mo, alive at 3 y. P5: 1 y, alive at 10 y. P6: birth, alive at 14 y. P7: "early" with 40s, alive at 59 y. P8: "early" with 40s, alive at 72 y.
- No deaths reported. All patients were alive at last follow-up.

**4. Biochemistry and laboratory**
- **Fibroblast respiratory chain:** P1 and P2 showed mild combined CI+CIII defects.
- **Muscle respiratory chain:** P1 showed CI deficiency with milder CIII loss. P2 showed CI+CIII defect, with CIV and CII+CIII normal. P3 showed mild CI and CIV defects. P7 had normal respiratory chain enzymes and CoQ10. P4, P5 and P6 were not tested.
- **Lactate:** P1 elevated. P2 normal lactate and pyruvate. P4 2.4–3.8 mmol/L (ref 0.7–2.1). P6 lactate/pyruvate ratio 70 (ref <25). CSF not reported.
- **CK:** P4 normal. P7 873 U/L (ref 175). P8 307 U/L.
- **Muscle histology:** P1 increased neutral lipid. P2 mitochondrial aggregates on EM, otherwise normal. P3 mosaic COX deficiency (~25% COX-deficient fibres) with some ragged-red fibres. P7 type 2 predominance, rare nuclear bags, some COX-deficient fibres, EM crystalline inclusions.
- **mtDNA in muscle:** P1 normal. P2 no copy-number change and no single or multiple deletions. P3 no point mutations, copy-number abnormality or rearrangements.
- **mtDNA in fibroblasts:** Mild depletion in P3 (Southern blot and qPCR). No significant depletion or deletions in P1, P2 or P6.
- **Mitochondrial transcripts (fibroblast RT-qPCR, six OXPHOS-related transcripts):** P1 31–66%, P2 46–70%, P6 42–68% of wild type (modest). P3 5–34% in the text, 5–32% in the figure legend (severe).
- **OXPHOS protein (fibroblasts):** Western blot shows reduced NDUFB8 (CI), UQCRC2 (CIII) and COXII (CIV) in P1 and P3, normal in P2 and P6. BN-PAGE shows a slight CIV assembly defect in P1, a very mild CI decrease in P2, and a combined CI/CIII/CIV assembly defect in P3.

**5. Mechanism and function**
- **Domains:** Four main domains are described: N-terminal extension ("tether helix", binds TFAM), PPR, N-terminal domain (intercalating hairpin, contacts TFB2M), and C-terminal domain. The Discussion later refers to variants across "three" domains.
- **Variant mapping and structure (in silico, PDBs 6ERQ, 4BOC, 3SPA; PyMol and UCSF Chimera):**
  - P566S sits between helices β14 and β15 and kinks β15. D870 forms a salt bridge with R882. S1193 is surface-exposed.
  - H250D lies near the TFAM binding site and interacts with Y264 and D289. Δ742–747 lies near promoter DNA.
  - Δ881–883 is in the palm; the loop is H-bonded to an adjacent helix. The region is conserved in T7 RNA polymerase.
  - S611F is on the intercalating hairpin, H-bonded to TFB2M E391. It sits near TEFM and DNA in the elongation complex.
  - F641L fills a hydrophobic pocket.
  - P810S is about 7 Å from the DNA template, in a conserved proline cluster.
  - R1013C is on helix Y in the active site. R1013 forms a salt bridge with E1016 and an H-bond with Q992.
  - Authors predicted all variants could impair initiation or elongation.
- **In vitro (recombinant MBP-tagged POLRMT, residues 1–42 removed):**
  - Thermal stability (DSF) was relatively unaffected.
  - Linear LSP template with TFAM and TFB2M: most single mutants severely reduced. P566S/S1193F, H250D and F641L were mildly reduced (46–60% of wild type).
  - Patient combinations, linear template: P1, P2, P4 and P5 at 36–68%; P3, P6 and P7/8 at 3–13%. Supercoiled template with TEFM showed a similar pattern.
  - Single-nucleotide incorporation (no TFAM/TFB2M): all combinations reduced. P1, P3, P4 and P5 mild; P2, P6 and P7/8 severe.
  - OriL primer synthesis: reduced in all combinations, most severely P2, P6 and P7/8.
  - P3 showed severe run-off defect with only mild single-nucleotide defect. Authors propose a dominant-negative effect, with loss of G881 reducing flexibility needed to switch between initiation and elongation.
- **Interactions:** H250D with TFAM; S611F with TFB2M (E391) and TEFM; no further TFAM/TFB2M binding assays reported.
- **Effect on mtDNA-encoded OXPHOS:** Reduced mtDNA-transcript levels and reduced COXII protein in P1 and P3. Authors conclude the variants act mainly on transcript levels rather than mtDNA replication. Nucleoid size and distribution appeared normal, though not quantified.

**6. Inheritance, genotype–phenotype, treatment, prognosis, prevalence**
- **Inheritance:** Both recessive and dominant variants are reported. The Discussion says there is "no clear distinction" between autosomal recessive and autosomal dominant disease.
- **Genotype–phenotype:** No formal correlation. Authors suggest the combined effects across domains may reflect severity and spectrum. P3's dominant variant is proposed to explain its stronger molecular defects and adult-onset PEO.
- **Treatment:** Not discussed.
- **Prognosis:** Authors state that complete loss of mitochondrial transcription would be "incompatible with life." This is a comment on in vitro results, not a patient prognosis.
- **Prevalence:** Not quantified. The conclusion says defects in the mitochondrial transcription machinery "may be more prevalent than previously thought."

**Internal inconsistencies in paper 1**
- The Abstract says patient fibroblasts show "no mtDNA deletions or copy number abnormalities." The Results report mild mtDNA depletion in P3 fibroblasts.
- The domain count is four in the Introduction and figure legend, three in the Discussion.
- Typos: "P556S" (should be P566S) and "F641F" (should be F641L).
- Muscle biopsies are "four patients" in the Results but five in the Methods.

---

## Paper 2: Fassad et al. 2026 (PMC12674971)

Six new families (six new patients). The authors also include a previously reported sister, giving 14 patients from 12 families across both papers. Transcript NM_005035.4 (abstract). Text gives only p. nomenclature.

**1. Variants and inheritance (Table 1)**

| Patient (sex, ancestry) | Variants | Zygosity/inheritance |
|---|---|---|
| P1 (male, Kurdish, consanguineous) | p.(Glu1056Lys) | Homozygous, recessive |
| Family 2: sister (female; previously reported) | p.(Pro810Ser); p.(Cys925*) | Compound heterozygous, recessive |
| P2 (male, Caucasian) | p.(Pro810Ser); p.(Cys925*) | Compound heterozygous, recessive |
| P3 (female, Caucasian) | p.(Pro647Leu) | De novo, monoallelic |
| P4 (female, Caucasian) | p.(Pro294Leu); p.(Gly619Ser) | Compound heterozygous, recessive |
| P5 (male, South Asian, consanguineous) | p.(Phe813Ser) | Homozygous, recessive |
| P6 (female, Caucasian) | p.(Asp870Asn); p.(Gln921Glu) | Compound heterozygous, recessive |

- The Family 2 sister's variants and features match Oláhová's Patient 6. This cross-reference is my inference, not an explicit statement.
- D870N is also in Oláhová's Family 1, paired there with a different variant. The authors say D870N and P810S are both homozygous in gnomAD.
- The text says "All patients harboured segregating, bi-allelic variants with the exception of P3."

**2. Clinical phenotype (Table 1, per patient)**
- **Motor development:** P1 global developmental delay with regression after a stroke-like episode at about 3 y 2 mo. Sister global developmental delay. P2 normal motor development. P3 gross motor delay. P4 cell garbled in source. P5 normal. P6 severe.
- **Intellectual:** P1 learning difficulties. Sister severe intellectual disability, no speech. P2 borderline. P3 normal. P4 moderate–severe, loss of expressive language. P5 speech delay with regression; autism spectrum diagnosis at 3 y 3 mo. P6 no eye contact, only some sounds at 19 mo.
- **Seizures:** P1 focal with secondary generalisation, responded to treatment. Sister focal, responded to treatment. P4 therapy-refractory from 2 y. P6 therapy-refractory from 7 weeks. P2, P3 and P5 none.
- **Hypotonia and movement:** P1 progressive dystonia with generalised dystonic spasms. Sister hypotonia. P2 weakness and cramps. P3 infantile hypotonia. P4 progressive dystonia, truncal hypotonia, secondary contractures. P5 early hypertonia, then hypotonia at 3 y 5 mo. P6 generalised hypotonia.
- **Growth:** Sister height −4 SD at 14 y, OFC −3.5 SD. P2 height −1 SD at 10 y. P3 normal (Z 0.78). P4 final height 147 cm with precocious puberty at 6 y. P5 tall (P98). P6 length and weight below 3rd centile at 19 mo.
- **Dysmorphism:** Sister epicanthal folds, strabismus, upturned nose, open-mouth appearance, high palate, dysmorphic ears, simian creases. P3 mild plagiocephaly. P4 secondary microcephaly, short stature, upturned nose, broad nasal tip, scoliosis. P5 large ears, broad mouth. P6 high arched palate, scoliosis. P1 and P2 none apparent.
- **Eyes:** P1 pale optic discs. Sister strabismus. P2 hyperopia. P6 nystagmus. P3, P4 and P5 normal. The table does not record ptosis or ophthalmoplegia for these new patients; those appear only in the Discussion for adults.
- **Brain MRI:** P1 loss of medial thalamic volume, abnormal myelination, cerebellar atrophy, occipito-parietal infarct. Sister cavum septum pellucidum. P2 normal at 10 y. P4 non-specific white matter and corpus callosum deficit. P6 polymicrogyria, corpus callosum agenesis, heterotopia, plexus cysts. P3 and P5 not done.
- **EEG:** P1 generalised slowing, no epileptiform discharges. P4 diffuse bitemporo-occipital delta, some rhythmic. Others unremarkable or not done.
- **GI and sleep:** P1 gastrostomy feeding and constipation. P3 dysphagia, gastrostomy, poor motility. P4 hypersalivation. P6 feeding difficulties. Sleep problems in sister, P4 and P5.
- **Behaviour:** P1 aggressive outbursts. Sister irritability. P2 fatigue and poor concentration. P4 alternating hyperactivity and apathy.
- Not reported in the fetched text: ataxia, hearing, cardiac findings, and failure-to-thrive counts.

**3. Onset, course, survival**
- Ages at first presentation: P1 4 mo; sister 8 mo; P2 7 y; P3 birth; P4 2 y; P5 18 mo; P6 7 wk.
- Ages at genetic diagnosis: P1 4 y; sister 14 y; P2 10 y; P3 2 y; P4 31 y; P5 3 y 11 mo; P6 3 mo.
- Most patients presented early. The Discussion describes some adults with bilateral ptosis, ophthalmoplegia or muscle weakness.
- The Discussion says three adult-onset patients were all male, including two siblings. This likely refers to Oláhová's P3, P7 and P8. That is my inference; the text does not name them.
- Sister vs brother (Family 2): sister had severe early delay and growth retardation. Brother presented at 7 y with borderline intellectual disability and weakness, normal motor milestones. The authors raise a possible sex-specific effect.
- Deaths and survival are not reported.

**4. Biochemistry and laboratory**
- **Serum lactate:** P1 3.84–4.50 mmol/L. Sister 2.4. P2 1.6. P4 normal. P6 0.8.
- **Other metabolic:** P1 metabolic acidosis. Sister non-specific organic aciduria, lactate/pyruvate ratio 70 (ref <25). P2 alanine 670.2 µmol/L (ref 152–547), organic acids normal. P4 serum alanine increased.
- **Muscle:** P1 slight increase of fine pink granules on Gomori trichrome, and 19% heteroplasmy for m.3242G>A. The text lists this but does not discuss it. P4 type I fibre predominance; normal pyruvate oxidation, ATP production rate and single OXPHOS enzyme activities.
- **Fibroblasts:** The Discussion reports mild combined CI+CIII deficiency in fibroblasts from the D870N patient. The patient is not named; likely Oláhová's P1, which carries D870N, but this is my inference.
- Not reported in paper 2: CIV, CSF lactate, mitochondrial transcript levels, mtDNA copy number or deletions.

**5. Mechanism and function**
- **Conservation:** All variant positions are conserved or semi-conserved across vertebrates and invertebrates. Two proline clusters in the centre of the enzyme are strongly conserved.
- **Domain distribution:** Most variants are in the C-terminal catalytic domain. The text says only two variants are in other domains, without naming them. The Discussion says fewer variants are in N-terminal and PPR domains.
- **Structural predictions (in silico, using 6ERP, 6ERQ, 5OLA and 4BOC structures):**
  - P647L (P3), P810S (P2) and F813S (P5) sit in the conserved proline cluster, within 6.0 Å of each other. F813S replaces a bulky hydrophobic residue with a small hydrophilic one, expected to reduce stability.
  - Q921E (P6) is next to catalytic residue D922, and near K991 and K1151. Authors expect a direct effect on catalysis.
  - E1056K (P1) disrupts an E1056–R1059 salt bridge. R1059 may then hinder translocation.
  - P294L (P4) is in the PPR domain, at a helix breaker. Authors expect it may merge two helices and alter PPR folding.
  - G619S (P4) is on the intercalating hairpin, which melts DNA and releases RNA. Glycine flexibility may matter.
  - D870N (P6) loses a salt bridge with R882 and may gain only a weaker H-bond.
  - G619, P810, D870, Q921 and E1056 are all H-bonded to other residues. The authors predict all variants are detrimental to initiation or elongation complexes.
- **Interactions:** No new TFAM/TFB2M binding data.
- **In vitro:** The Discussion cites Oläh oválá's data: D870N and P810S moderately reduce in vitro transcription.
- **OXPHOS/mtDNA effects:** Not studied in this paper beyond the D870N fibroblast result.

**6. Inheritance, genotype–phenotype, treatment, prognosis, prevalence**
- **Inheritance:** Both dominant and recessive patterns are reported. The authors state "no clear genotype/phenotype correlations" and suggest loss-of-function, gain-of-function or dominant-negative effects, with variable damage severity as contributors.
- **Variant interpretation:** D870N and P810S are common and homozygous in gnomAD, with low in silico pathogenicity scores. Structural analysis predicted destabilisation, which the authors suggest may indicate hypomorphic effects. They argue for gene-specific variant-interpretation guidelines.
- **Treatment, prognosis, prevalence:** Not stated in the fetched text.

---

## Corrections to the tool's summaries
Where the tool's summaries conflicted with the verbatim text, the verbatim text was used:
- Paper 1 P4 is de novo and dominant, not "not stated."
- Paper 1 P6 has a second variant, c.2775C>A p.Cys925*. Only P810S was listed in the summary.
- Paper 1 P7 and P8 both carry c.445C>T p.Gln149* plus R1013C, and are both in Family 7.
- Paper 1 P1 is explicitly described as compound heterozygous in the Fig. 2 legend.
- Paper 1 does contain per-feature counts (Results paragraph).
- Paper 2 has no c. nomenclature in the fetched text, and no treatment, prognosis or prevalence statements.

## URLs read
- https://www.ncbi.nlm.nih.gov/research/bionlp/RESTful/pmcoa.cgi/BioC_json/PMC7893070/unicode (three reads: base, plus two offset reads to 79,786 characters of 109,801)
- https://www.ncbi.nlm.nih.gov/research/bionlp/RESTful/pmcoa.cgi/BioC_json/PMC12674971/unicode (base read plus offset read to end, 53,223 characters)

I now have comprehensive primary-literature data. Let me look up the remaining ontology CURIEs (GO/UBERON/CL/CHEBI/NCIT) via the EBI OLS API so I can cite verified identifiers rather than guess them.

I now have comprehensive, source-verified data. Here is the report.

---

# Combined Oxidative Phosphorylation Deficiency 55 (COXPD55) — Disease Characteristics Research Report

> **Scope note / interpretation:** This report covers the Mendelian mitochondrial disorder **combined oxidative phosphorylation deficiency 55 (COXPD55)**, `MONDO:0859228`, `OMIM:619743`, caused by biallelic or (in some families) monoallelic/dominant variants in **POLRMT** (RNA polymerase mitochondrial; `HGNC:9200`, gene `OMIM:601778`). The disease serial number "55" does not name the gene; the identifiers above were used to anchor all research. Evidence is derived almost entirely from two **aggregated case series of individual patients** — Oláhová et al., *Nat Commun* 2021 (PMID 33602924) and Fassad et al., *Clin Genet* 2026 (PMID 40583167) — plus curated disease-level resources (OMIM/MedGen). The entire published cohort is small (≈14 patients from ≈12 families), so many template fields (cancer staging, zoonosis, screening programs, prevalence figures, QoL instruments) have **no disease-specific data**; these are flagged explicitly rather than filled from memory.

**Verification of key identifiers (retrieved this session):** MedGen concept C5676915 / UID 1806598 confirms the preferred name, cytoband 19p13.3, OMIM 619743, MONDO:0859228, and gene POLRMT (NCBI Gene 5442) (NCBI MedGen eutils esummary, UID 1806598). HGNC:9200 / Ensembl ENSG00000099821 confirmed via GeneGlobe/HGNC symbol report ([geneglobe.qiagen.com](https://geneglobe.qiagen.com/us/knowledge/gene/ENSG00000099821)).

---

## 1. Disease Information

**Overview.** COXPD55 is a rare autosomal (recessive or dominant) mitochondrial disease of defective **mitochondrial transcription**. Per the OMIM summary text retrieved via MedGen: *"Combined oxidative phosphorylation deficiency-55 (COXPD55) is characterized by global developmental delay, hypotonia, short stature, and impaired intellectual development with speech disabilities in childhood. Indolent progressive external ophthalmoplegia phenotype has been described in 1 patient (summary by Olahova et al., 2021)"* (NCBI MedGen UID 1806598, quoting OMIM:619743). It belongs to the genetically heterogeneous family of combined oxidative phosphorylation deficiencies (reference disorder COXPD1, `OMIM:609060`, gene *GFM1*).

**Key identifiers (all retrieved this session):**
| Resource | Identifier |
|---|---|
| MONDO | `MONDO:0859228` (combined oxidative phosphorylation deficiency 55) |
| OMIM (disease) | 619743 (COXPD55) |
| OMIM (gene) | 601778 (POLRMT) |
| MedGen | C5676915 / UID 1806598 |
| Disease Ontology | DOID:0070428 ([disease-ontology.org](https://disease-ontology.org/term/DOID:0070428/owl)) |
| GTR condition | C5676915 ([ncbi GTR](https://www.ncbi.nlm.nih.gov/gtr/conditions/C5676915)) |
| HGNC (gene) | `HGNC:9200` (POLRMT) |
| Semantic type | Disease or Syndrome (T047) |

- **ICD-10 / ICD-11 / MeSH / Orphanet:** No COXPD55-specific code was found in the retrieved records; MedGen's esummary returned **no Orphanet cross-reference** and no ICD/MeSH mapping. These are **not available / not confirmed** for this specific subtype (it would fall under broad mitochondrial-disease rubrics, e.g., ICD-10 category for mitochondrial metabolism disorders, but no verified subtype code was retrieved).
- **Synonyms:** COXPD55; combined oxidative phosphorylation deficiency type 55; POLRMT-related mitochondrial disease (title term used by Fassad et al. 2026, PMID 40583167). Gene-level aliases: APOLMT, MTRNAP, MTRPOL, h-mtRPOL (NCBI Gene 5442).
- **Information source:** Primarily **individual-patient clinical/molecular data** aggregated into two peer-reviewed case series, overlaid on curated disease-level ontology/database entries (MedGen, OMIM, ClinVar).

---

## 2. Etiology

**Primary cause — genetic.** COXPD55 is a monogenic disorder caused by variants in *POLRMT*, which encodes the catalytic subunit of the mitochondrial RNA polymerase responsible for transcribing mitochondrial DNA (mtDNA). Oláhová et al. established causation by identifying *POLRMT* variants in 8 individuals from 7 families and demonstrating a transcription defect (PMID 33602924); Fassad et al. added 6 new families (PMID 40583167).

**Genetic risk factors / causal variants.** Both **recessive (biallelic)** and **dominant (monoallelic/de novo)** variants cause disease; see §4 for the full catalogue. gnomAD frequencies for individual alleles range from absent (e.g., p.Ser611Phe, p.Phe641Leu) to relatively common hypomorphic alleles that even occur homozygously in gnomAD — notably **p.Pro810Ser (c.2428C>T, ~1.46×10⁻³, 4 homozygotes)** and **p.Asp870Asn (c.2608G>A, ~3.6×10⁻³, 7 homozygotes)** (PMID 33602924; discussed further in PMID 40583167). The existence of healthy homozygotes for these alleles indicates they are **hypomorphic and require a second, more damaging allele in trans** to produce disease.

- **Modifier genes:** None identified. Fassad et al. explicitly report **"no clear genotype/phenotype correlations"** (PMID 40583167).
- **Consanguinity:** Contributory in recessive homozygous cases — e.g., consanguineous Iranian (p.Phe641Leu homozygous, PMID 33602924) and Kurdish/South Asian families (p.Glu1056Lys and p.Phe813Ser homozygous, PMID 40583167).
- **Sex:** A possible **sex-specific modifying effect** is raised but unproven — in Family 2, a sister had severe early-onset disease while her brother (same compound-het genotype) had milder, later presentation; and all three adult-onset (PEO/myopathy) patients across the literature were male (PMID 40583167). This is a hypothesis, not an established modifier.

**Environmental / lifestyle / infectious factors.** None established. No environmental, occupational, toxic, dietary, or infectious trigger has been reported; this is a constitutive genetic mitochondrial disorder. **Gene–environment interactions: no data.**

**Protective factors.** None identified. (No protective alleles or environmental protective factors reported for this disease.)

---

## 3. Phenotypes

Phenotype types span **developmental/neurological signs, physical/growth manifestations, laboratory abnormalities, and behavioral features.** Frequencies below are from Oláhová et al.'s explicit per-feature counts in their 8-patient cohort (PMID 33602924), supplemented by Fassad et al. (PMID 40583167). The curated MedGen HPO set (48 terms) is broader because it aggregates all reported features across patients.

**Core features and frequencies (Oláhová n=8, PMID 33602924):**
| Phenotype | n/8 | Suggested HPO term (verified this session) |
|---|---|---|
| Developmental delay (motor/language/cognitive) | 5 | `HP:0001263` (Global developmental delay) |
| Low BMI / poor growth | 5 | — |
| Hypotonia | 4 | `HP:0001252` (Decreased muscle tone) |
| Short stature | 4 | `HP:0004322` (Short stature) |
| Eye-movement abnormality (incl. ophthalmoplegia) | 4 | `HP:0000590` (Progressive external ophthalmoplegia) |
| Gastrointestinal | 3 | `HP:0002019` (Constipation) |
| Limb-girdle / proximal weakness | 3 | `HP:0003701` (Proximal muscle weakness) |
| Electrolyte abnormality | 3 | `HP:0002917` (Hypomagnesemia); `HP:0002148` (Hypophosphatemia) |
| Facial weakness | 2 | — |
| Skeletal abnormality | 2 | `HP:0001762` (Talipes equinovarus) |
| Dysmorphism | 2 | `HP:0000463` (Anteverted nostril); `HP:0000286` (Epicanthal fold) |
| Renal dysfunction | 2 | `HP:0000114` (Proximal tubulopathy); `HP:0001994` (Congenital Fanconi syndrome) |
| Anemia | 2 | `HP:0001903` (Anemia) |
| Contractures | 1 | — |
| Ptosis / neck | 1 | `HP:0001488` (Bilateral ptosis) |
| Sensorineural hearing loss | 1 | `HP:0005101` (High-frequency hearing impairment) |
| Epilepsy | 1 | `HP:0007359` (Focal onset epileptic seizure) |
| Cardiac involvement | 0 ("conspicuously absent") | — |

**Additional features (Fassad 2026 cohort, PMID 40583167):** intellectual disability/cognitive impairment (`HP:0001249`), absent speech (`HP:0001344`), delayed language (`HP:0000750`), seizures that were therapy-refractory in 2 patients, **progressive dystonia** (2 patients), a **stroke-like episode with regression** (P1), autism-spectrum diagnosis (P5), microcephaly (`HP:0000252`), scoliosis, and distinctive brain-MRI malformations (polymicrogyria, corpus callosum agenesis, heterotopia in P6).

**Other MedGen-curated HPO terms** (UID 1806598): `HP:0011344` (Severe global developmental delay), `HP:0001344` (Absent speech), `HP:0000252` (Microcephaly), `HP:0033725` (Thin corpus callosum), `HP:0002119` (Ventriculomegaly), `HP:0002151` (Increased circulating lactate concentration), `HP:0012707` (Elevated brain lactate level by MRS), `HP:0003236` (Elevated circulating creatine kinase activity), `HP:0003202` (Muscular atrophy), `HP:0010602` (Type II muscle fiber predominance), `HP:0000486` (Strabismus), `HP:0000577` (Exotropia), `HP:0001873` (Thrombocytopenic disorder), `HP:0004912` (Phosphopenic rickets), `HP:0012408` (Medullary nephrocalcinosis), `HP:0000592` (Blue sclerae), among others (full set of 48 terms in MedGen UID 1806598).

**Characteristics:**
- **Age of onset:** Predominantly **congenital/infantile to childhood** (birth to ~2 y in most; range in Fassad cohort: 7 weeks to 7 years at first presentation). A distinct **adult-onset** subgroup (28–40s) presents with isolated indolent PEO/myopathy (PMID 33602924; PMID 40583167).
- **Severity:** **Highly variable** — from borderline intellectual function with normal motor milestones to profound intellectual disability (IQ 20), microcephaly, and non-ambulation (PMID 33602924).
- **Progression:** Mostly **static/slowly progressive** developmental impairment; however **progressive dystonia** and **regression after a stroke-like episode** occurred in the Fassad cohort, and the adult PEO is described as **"indolent progressive"** (PMID 40583167; PMID 33602924).
- **Quality-of-life impact:** No formal QoL-instrument (EQ-5D/SF-36/PROMIS) data exist for COXPD55. Functional burden is inferred from clinical descriptions: gastrostomy feeding, non-verbal status, non-ambulation, refractory epilepsy, and CKD in individual patients indicate substantial impact in severe cases (PMID 33602924; PMID 40583167).

---

## 4. Genetic / Molecular Information

**Causal gene:** *POLRMT* (`HGNC:9200`; NCBI Gene 5442; gene `OMIM:601778`; Ensembl ENSG00000099821), 19p13.3, minus strand; canonical transcript **NM_005035.4** → protein **NP_005026.3, 1230 aa**, 21 exons (NCBI Gene 5442 eutils gene_table; reference transcript used by the disease papers). NCBI RefSeq function statement: *"This gene encodes a mitochondrial DNA-directed RNA polymerase… responsible for mitochondrial gene expression as well as for providing RNA primers for initiation of replication of the mitochondrial genome… more closely related to RNA polymerases of phage and mitochondrial polymerases of lower eukaryotes"* (NCBI Gene eSummary, Gene ID 5442).

**Pathogenic variants (full catalogue from the two case series):**

*Oláhová et al. 2021 (PMID 33602924), transcript NM_005035.3:*
| Family/Patient | Variant(s) | Zygosity / inheritance | gnomAD AF |
|---|---|---|---|
| F1/P1 | c.1696C>T p.Pro566Ser + c.3578C>T p.Ser1193Phe (in cis, paternal); c.2608G>A p.Asp870Asn (maternal) | compound het, recessive | 2.0×10⁻³ / 1.61×10⁻³ / 3.6×10⁻³ (7 hom) |
| F2/P2 | c.748C>G p.His250Asp; c.2225_2242del p.Pro742_Pro747del | compound het (in trans), recessive | 1.81×10⁻⁴ / 1.69×10⁻⁴ |
| F3/P3 | c.2641-1G>C → p.Gly881_Lys883del (splice, in-frame, escapes NMD) | single het, **dominant** | 9.49×10⁻⁶ |
| F4/P4 | c.1832C>T p.Ser611Phe | **de novo, dominant** | absent |
| F5/P5 | c.1923C>G p.Phe641Leu | homozygous, recessive (consanguineous) | 4.21×10⁻⁶ |
| F6/P6 | c.2775C>A p.Cys925* (maternal); c.2428C>T p.Pro810Ser (paternal) | compound het, recessive | 1.28×10⁻⁴ / 1.46×10⁻³ (4 hom) |
| F7/P7 & P8 | c.445C>T p.Gln149*; c.3037C>T p.Arg1013Cys | recessive (both sibs) | 4.1×10⁻⁶ / absent |

*Fassad et al. 2026 (PMID 40583167), transcript NM_005035.4 (protein-level given in text; cDNA in Supplementary Table S1 not retrieved):*
| Patient | Variant(s) | Zygosity / inheritance |
|---|---|---|
| P1 | p.(Glu1056Lys) | homozygous, recessive (consanguineous) |
| P2 | p.(Pro810Ser); p.(Cys925*) | compound het, recessive |
| P3 | p.(Pro647Leu) | **de novo, monoallelic** |
| P4 | p.(Pro294Leu); p.(Gly619Ser) | compound het, recessive |
| P5 | p.(Phe813Ser) | homozygous, recessive (consanguineous) |
| P6 | p.(Asp870Asn); p.(Gln921Glu) | compound het, recessive |
| Family 2 sister (prev. reported) | p.(Pro810Ser); p.(Cys925*) | compound het, recessive |

- **Variant classes:** Predominantly **missense**; also in-frame deletions (p.Pro742_Pro747del; p.Gly881_Lys883del), nonsense (p.Gln149*, p.Cys925*), and a splice-acceptor variant (c.2641-1G>C). **Most variants cluster in the C-terminal catalytic domain**, with two conserved central proline clusters repeatedly hit (p.Pro647Leu, p.Pro810Ser, p.Phe813Ser within 6 Å of one another) (PMID 40583167).
- **ACMG/ClinVar classification:** For the condition "Combined oxidative phosphorylation deficiency 55," ClinVar Miner lists **42 variants: 11 pathogenic, 5 likely pathogenic, 26 VUS, 2 likely benign**, all in *POLRMT*, from 13 submitters ([ClinVar Miner](https://clinvarminer.genetics.utah.edu/variants-by-condition/Combined%20oxidative%20phosphorylation%20deficiency%2055)).
- **Functional consequence:** A mixture — **loss-of-function/hypomorphic** (reduced transcription), with at least one variant (p.Gly881_Lys883del, P3) proposed to act by a **dominant-negative** mechanism; Fassad et al. invoke "loss-of-function, gain-of-function or dominant-negative effects" with variable damage severity (PMID 40583167; PMID 33602924).
- **Origin:** **Germline** (constitutional). No somatic/cancer role in this disease. (Separately, elevated POLRMT levels in cancers are reported in model work — PMC12534795 — but that is not COXPD55.)
- **Epigenetics / chromosomal abnormalities:** None reported. No methylation signature, and no large-scale rearrangements associated with COXPD55.

---

## 5. Environmental Information

**No environmental, lifestyle, or infectious factors** are implicated in COXPD55. It is a constitutive Mendelian mitochondrial-transcription disorder. No toxin, radiation, occupational exposure, dietary, or pathogen trigger has been reported in either case series (PMID 33602924; PMID 40583167). **Not applicable.**

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain (initiating lesion → clinical manifestation)

1. A germline *POLRMT* variant (biallelic hypomorphic, or a single dominant/de novo allele) **alters the mitochondrial RNA polymerase protein** — mapping mostly to the C-terminal catalytic domain, the intercalating hairpin, or (less often) the PPR/N-terminal domains (PMID 33602924; PMID 40583167). *[demonstrated by sequencing + in silico structural modeling onto PDB 6ERQ/4BOC/3SPA]*
2. The altered polymerase **impairs POLRMT-driven transcription of mtDNA** at the LSP/HSP promoters — reducing transcription initiation and/or elongation/processivity. *[demonstrated: recombinant in-vitro transcription assays showed variable but deleterious effects; patient combinations ranged 3–68% of wild-type activity]* → leads to
3. **Reduced steady-state levels of mitochondrial (OXPHOS-encoding) transcripts.** *[demonstrated: fibroblast RT-qPCR 31–70% of WT for most patients, 5–34% for the dominant P3]* → results in
4. **Decreased synthesis of the 13 mtDNA-encoded OXPHOS subunits** and **impaired assembly of respiratory complexes.** *[demonstrated: reduced NDUFB8 (CI), UQCRC2 (CIII), COXII (CIV) on Western/BN-PAGE in P1 and P3]* → leads to
5. A **combined respiratory-chain (OXPHOS) deficiency**, predominantly **complex I + complex III** (± CIV), i.e., impaired oxidative phosphorylation / mitochondrial ATP production. *[demonstrated: mild combined CI+CIII defect in fibroblasts/muscle; GO:0006119 oxidative phosphorylation]* → results in
6. **Cellular energy deficit**, with secondary **elevated lactate** (anaerobic shift) and impaired function of high-energy-demand tissues (brain, skeletal muscle, renal tubule). *[demonstrated: blood/brain lactate elevation; inferred for tissue selectivity]* → manifests as
7. **The clinical phenotype**: developmental delay, hypotonia, short stature, intellectual disability, myopathy/PEO, seizures, and tubulopathy (PMID 33602924; PMID 40583167).

**Branch point:** The *dominant* allele p.Gly881_Lys883del (P3) produces a **disproportionately severe run-off/elongation defect with only mild single-nucleotide-incorporation defect**, proposed to reduce the conformational flexibility needed to switch between initiation and elongation — a **dominant-negative** branch distinct from the recessive loss-of-function/hypomorphic branch (PMID 33602924).

### Supporting detail
- **Molecular pathway / cellular process:** Mitochondrial transcription — a single-subunit polymerase (POLRMT) requires **TFAM** (promoter binding/recruitment) and **TFB2M** (promoter melting) for initiation at the light- and heavy-strand promoters (LSP/HSP), and **TEFM** for processive elongation ([mitochondrial transcription reviews, PMC7939475/PMC6699104](https://pmc.ncbi.nlm.nih.gov/articles/PMC7939475)). Suggested GO terms (verified): `GO:0006390` (mitochondrial transcription), `GO:0006392` (transcription elongation by mitochondrial RNA polymerase — candidate), `GO:0140053` (mitochondrial gene expression), `GO:0006264` (mitochondrial DNA replication — POLRMT also primes mtDNA replication), `GO:0006119` (oxidative phosphorylation).
- **Protein dysfunction:** Variants perturb salt bridges/H-bonds (e.g., Asp870–Arg882; Glu1056–Arg1059), active-site residues (Arg1013 near catalytic site; Gln921 adjacent to catalytic Asp922), DNA-template-proximal proline clusters, and TFB2M/TEFM interaction surfaces (Ser611 on the intercalating hairpin, H-bonded to TFB2M Glu391) (PMID 33602924; PMID 40583167).
- **Structural context:** Human POLRMT comprises an N-terminal extension ("tether helix," binds TFAM), a PPR (pentatricopeptide-repeat) domain, an N-terminal domain (intercalating hairpin contacting TFB2M), and a T7-like C-terminal catalytic domain — defined by the 2011 crystal structure PDB **3SPA** ([Nature 2011, doi 10.1038/nature10435](https://www.nature.com/articles/nature10435)) and the elongation-complex structure ([PMID 24096365](https://pubmed.ncbi.nlm.nih.gov/24096365/)).
- **Metabolic / biochemical abnormality:** Combined OXPHOS enzyme deficiency (CI, CIII ± CIV); elevated lactate (`CHEBI:24996` lactate), elevated lactate/pyruvate ratio (up to 70; ref <25), elevated creatine kinase, organic aciduria, secondary carnitine deficiency (PMID 33602924; PMID 40583167).
- **Subcellular compartment:** Mitochondrion (`GO:0005739`), mitochondrial matrix (`GO:0005759`), mitochondrial nucleoid (`GO:0042645` — nucleoid size/distribution appeared qualitatively normal, PMID 33602924).
- **Transcriptomics/proteomics evidence:** Fibroblast RT-qPCR of mtDNA transcripts and Western/BN-PAGE of OXPHOS subunits constitute the molecular-profiling data (PMID 33602924). No single-cell, spatial, metabolomic, or CRISPR-screen data specific to COXPD55 were found.
- **Immune involvement:** None. **Tissue damage** is driven by **energy failure/oxidative-phosphorylation insufficiency**, not inflammation, ischemia, or fibrosis.
- **Cell types / GO-CL-UBERON suggestions:** neurons `CL:0000540`, skeletal muscle fibers `CL:0008002` (type II predominance noted); anatomy — brain `UBERON:0000955`, cerebral white matter `UBERON:0002437`, skeletal muscle tissue `UBERON:0001134`, kidney `UBERON:0002113`, corpus callosum `UBERON:0002336`.

---

## 7. Anatomical Structures Affected

- **Organ level — primary:** Brain (`UBERON:0000955`) and skeletal muscle (`UBERON:0001134`) are most consistently affected (neurodevelopmental impairment, hypotonia, myopathy, PEO). Kidney (`UBERON:0002113`) — renal tubulopathy/Fanconi syndrome, nephrocalcinosis, CKD stage 3 — in a subset (PMID 33602924).
- **Secondary / other systems:** eyes (extraocular muscles — ophthalmoplegia/ptosis, strabismus, optic disc pallor), hematologic (anemia, thrombocytopenia), gastrointestinal (dysmotility, feeding difficulty), skeletal (clubfoot, scoliosis, rickets), inner ear (sensorineural hearing loss in 1). **Cardiac involvement was conspicuously absent** in the human cohort (PMID 33602924) — notable given the severe cardiomyopathy of the mouse heart knockout (see §15).
- **Body systems:** nervous, musculoskeletal, renal/urinary, ophthalmologic, hematologic, gastrointestinal.
- **Tissue/cell level:** skeletal muscle fibers (`CL:0008002`; type II fiber predominance, COX-deficient fibers, rare ragged-red fibers, crystalline EM inclusions), neurons (`CL:0000540`), renal proximal tubule epithelium.
- **CNS localization (imaging):** cerebral white matter volume loss (`UBERON:0002437`), thin corpus callosum (`UBERON:0002336`), ventriculomegaly, cerebellar atrophy, thalamic volume loss, and malformations (polymicrogyria, corpus callosum agenesis, heterotopia in one patient) (PMID 33602924; PMID 40583167).
- **Subcellular:** mitochondrion (`GO:0005739`) / mitochondrial matrix (`GO:0005759`).
- **Lateralization:** Generally **bilateral/symmetric** (e.g., bilateral ptosis); one patient had a focal occipito-parietal infarct (unilateral). No consistent lateralization.

---

## 8. Temporal Development

- **Onset:** Bimodal. **Congenital-to-childhood** neurodevelopmental presentation is the rule (birth–~2 y in most; range 7 weeks–7 years at presentation in the Fassad cohort). A separate **adult-onset** form (28–40s) presents with indolent PEO/myopathy (PMID 33602924; PMID 40583167). Pattern is usually **insidious/chronic**; one patient had an **acute stroke-like episode** at ~3 y with regression (PMID 40583167).
- **Progression:** Most developmental impairment is **static or slowly progressive**; progressive **dystonia** and the adult **"indolent progressive"** PEO are exceptions. No validated staging system exists.
- **Duration / course:** **Chronic/lifelong.** All reported patients were **alive at last follow-up** (ages up to 72 y), and **no deaths** were reported in either series (PMID 33602924; PMID 40583167).
- **Remission:** None spontaneous. Seizures were treatment-responsive in some and refractory in others.
- **Critical periods:** Early childhood (neurodevelopment) is the window of greatest manifestation; no intervention window is defined (no disease-modifying therapy exists).

---

## 9. Inheritance and Population

- **Epidemiology:** **No prevalence or incidence figure is available.** COXPD55 is ultra-rare; the entire literature comprises ~14 patients from ~12 families (PMID 33602924; PMID 40583167). Oláhová et al. note defects in the mitochondrial-transcription machinery "may be more prevalent than previously thought," but give no estimate.
- **Inheritance pattern:** **Both autosomal recessive (biallelic) and autosomal dominant (monoallelic/de novo)**; the authors state there is **"no clear distinction"** between AR and AD disease (PMID 33602924). MedGen's inheritance field was empty; Genomics England's PanelApp lists the mode as both monoallelic and biallelic ([PanelApp POLRMT](https://panelapp.genomicsengland.co.uk/panels/112/gene/POLRMT/)).
- **Penetrance / expressivity:** **Variable expressivity** is marked (profound ID to borderline function with the same genotype across sibs). Penetrance of hypomorphic alleles (p.Pro810Ser, p.Asp870Asn) is clearly **incomplete** — healthy homozygotes exist in gnomAD (7 and 4 respectively), so these alleles are pathogenic only in combination with a more damaging second allele (PMID 33602924; PMID 40583167).
- **Anticipation / germline mosaicism:** Not reported / not applicable.
- **Consanguinity & founder effects:** Consanguinity underlies several homozygous recessive cases (Iranian, Kurdish, South Asian families). No specific founder haplotype described.
- **Carrier frequency:** Not formally estimated; the relatively high gnomAD frequency of hypomorphic alleles implies carriers are not rare.
- **Population demographics:** Reported families are ethnically diverse (Dominican/mixed, Northern European, British, North American, Iranian, Italian, Kurdish, South Asian, Caucasian). **No geographic clustering** established. **Sex ratio:** roughly balanced overall, but adult-onset PEO/myopathy cases were all male — a possible but unproven sex effect (PMID 40583167). **Age distribution:** affected individuals span infancy to the 8th decade.

---

## 10. Diagnostics

- **Biochemical/laboratory:** Elevated blood (and sometimes CSF/brain-MRS) **lactate**; elevated **lactate/pyruvate ratio**; elevated **creatine kinase** (up to 873 U/L); **organic aciduria**; electrolyte abnormalities (hypophosphatemia, hypomagnesemia) in renal-involved patients (PMID 33602924; PMID 40583167). Suggested LOINC-class concepts: lactate, CK, phosphate, magnesium (specific LOINC codes not retrieved).
- **Respiratory-chain enzymology (muscle/fibroblasts):** **Combined complex I + complex III deficiency** (± CIV) is the characteristic finding (mild). Some patients had normal enzyme activities, so a normal result does not exclude the diagnosis (PMID 33602924).
- **Muscle biopsy:** COX-deficient fibers, occasional ragged-red fibers, type II fiber predominance, crystalline mitochondrial inclusions on EM (PMID 33602924).
- **Neuroimaging (MRI/MRS):** white-matter volume loss, thin corpus callosum, ventriculomegaly, cerebellar/thalamic atrophy, elevated brain lactate by MRS (`HP:0012707`); cortical malformations in one case (PMID 33602924; PMID 40583167).
- **Molecular/mtDNA studies:** Fibroblast **RT-qPCR showing reduced mtDNA transcript levels** and **Western/BN-PAGE** of OXPHOS subunits are the discriminating functional tests. **mtDNA copy number is typically normal** (mild depletion only in the dominant P3), and there are generally **no mtDNA deletions** — distinguishing COXPD55 from mtDNA-maintenance disorders (PMID 33602924).
- **Genetic testing (diagnostic mainstay):** Diagnosis is established by **WES/WGS or NGS gene panels** that include *POLRMT*; Fassad et al. identified all cases by NGS + bioinformatics, several via GeneMatcher-style matchmaking (PMID 40583167). Single-gene *POLRMT* sequencing + deletion/duplication analysis is appropriate when the phenotype is suggestive. *POLRMT* is on Genomics England's mitochondrial/paediatric panels ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/112/gene/POLRMT/)). Note the need for **careful variant interpretation**: common hypomorphic missense alleles have low in-silico scores and gnomAD homozygotes, so standard ACMG filters may under-call them — Fassad et al. argue for **gene-specific interpretation guidelines** (PMID 40583167). CMA, karyotyping, FISH, and repeat-expansion testing are **not applicable**.
- **Clinical criteria / differential diagnosis:** No formal diagnostic criteria. Differential includes other mitochondrial combined-OXPHOS deficiencies (COXPD1–54), mtDNA-maintenance/depletion syndromes and POLG disease (distinguished by absence of mtDNA deletions/depletion), and other causes of PEO. Diagnosis rests on gene finding plus the transcription-defect signature.
- **Screening:** No newborn or population screening program exists. Cascade/carrier testing within affected families and prenatal/PGT-M are available for known familial variants (listed as a PGT-M condition by the UK HFEA, [hfea.gov.uk](https://www.hfea.gov.uk/pgt-m-conditions/combined-oxidative-phosphorylation-deficiency-55-coxpd55)).

---

## 11. Outcome / Prognosis

- **Survival/mortality:** **No deaths reported**; all patients alive at last follow-up (to age 72 y) in both series (PMID 33602924; PMID 40583167). No survival curves, life-expectancy, or mortality-rate data exist.
- **Morbidity/function:** Ranges from near-normal (borderline cognition, normal motor milestones) to severe lifelong disability (profound ID, non-verbal, non-ambulatory, gastrostomy-dependent, refractory epilepsy, CKD). Progressive dystonia and regression occurred in a minority (PMID 40583167).
- **Complications:** refractory seizures, chronic kidney disease (stage 3), feeding failure, hearing loss, scoliosis. No QoL-instrument data.
- **Prognostic factors:** Informal — earlier/more severe onset and more damaging biallelic genotypes (e.g., truncating + damaging missense combinations with the lowest in-vitro transcription activity, 3–13% of WT) correlate with more severe disease, while adult-onset is milder/organ-limited; but the authors stress **no formal genotype-phenotype correlation** (PMID 33602924; PMID 40583167).

---

## 12. Treatment

**There is no disease-specific or disease-modifying therapy for COXPD55.** Patient-oriented and clinical sources agree management is **supportive/symptomatic** ([HFEA](https://www.hfea.gov.uk/pgt-m-conditions/combined-oxidative-phosphorylation-deficiency-55-coxpd55); neither primary paper discusses treatment).

- **Pharmacotherapy:** No proven drug. By analogy with general mitochondrial-disease practice (not COXPD55-specific), supportive agents may include coenzyme Q10 (`NCIT:C916`; `CHEBI:46245` coenzyme Q10) and carnitine supplementation (one patient had secondary carnitine deficiency, PMID 33602924). **Anticonvulsants** (`NCIT:C264`, Anticonvulsant Agent) for seizures — with the usual mitochondrial-disease caution regarding valproate. These are symptomatic/empirical, not evidence-based for this disorder.
- **Supportive & rehabilitative care** (`NCIT:C15747` Supportive Care): management of epilepsy, dystonia, feeding (gastrostomy), nutrition, renal tubulopathy/CKD, orthopedic (scoliosis, clubfoot), ophthalmologic, and audiologic problems; **physical/occupational/speech therapy** (`NCIT:C15302` Physical Therapy) for developmental support.
- **Advanced/experimental therapeutics:** **None.** No gene therapy, RNA therapy, cell therapy, targeted or immunotherapy, and **no registered clinical trials** for COXPD55 were identified. Pharmacogenomics, surgical interventions, and personalized-medicine approaches: **not applicable / no data.**
- **Treatment outcomes:** No response-rate or adverse-event data specific to this disease.

---

## 13. Prevention

- **Primary prevention:** Not applicable (constitutive genetic disease; no modifiable environmental risk).
- **Genetic prevention / counseling:** The principal preventive avenues are **genetic counseling, carrier/cascade testing** for known familial variants, and **prenatal diagnosis / preimplantation genetic testing (PGT-M)** — COXPD55 is an approved PGT-M indication in the UK ([HFEA](https://www.hfea.gov.uk/pgt-m-conditions/combined-oxidative-phosphorylation-deficiency-55-coxpd55)). Counseling is complicated by the mixed AR/AD inheritance, incomplete penetrance of hypomorphic alleles, and possible de novo dominant variants.
- **Secondary/tertiary prevention:** No population screening. Tertiary prevention = proactive management of complications (seizures, CKD, nutrition, scoliosis).
- **Immunization / public-health / environmental / prophylaxis measures:** **Not applicable.**

---

## 14. Other Species / Natural Disease

- **Taxonomy / orthologs:** Human *POLRMT* (NCBI Gene 5442, `NCBITaxon:9606`) has a well-characterized mouse ortholog *Polrmt* (NCBI Gene available via Larsson-lab studies). Suggested species term: `NCBITaxon:10090` (Mus musculus) — *CURIE recalled context, not independently re-verified this session; treat as provisional.*
- **Naturally occurring disease in animals:** **None reported.** No OMIA entry or spontaneous veterinary disease for POLRMT deficiency was found. **Not applicable.**
- **Comparative biology:** POLRMT and the mitochondrial-transcription machinery are **evolutionarily conserved** from phage T7 RNA polymerase (the catalytic domain is T7-like) through yeast (Rpo41) to vertebrates; Fassad et al. note disease-variant positions are conserved/semi-conserved across vertebrates and invertebrates (PMID 40583167; structural basis in [Nature 2011, nature10435](https://www.nature.com/articles/nature10435)).
- **Zoonosis / cross-species transmission:** **Not applicable** (genetic, non-transmissible).

---

## 15. Model Organisms

- **Mouse (*Polrmt*) — the principal model** (Larsson lab):
  - **Whole-body knockout is embryonic lethal** (loss of mitochondrial transcription is incompatible with life), consistent with the Oláhová authors' statement that complete loss of mitochondrial transcription would be lethal (PMID 33602924; mouse data in [Kühl et al. 2016, PMC4975551](https://pmc.ncbi.nlm.nih.gov/articles/PMC4975551)).
  - **Heart/tissue-specific conditional knockout** causes severe mitochondrial dysfunction and **dilated cardiomyopathy** with a lifespan under ~6 weeks; a key finding was that, under limiting POLRMT, **RNA-primer synthesis for mtDNA replication is prioritized over gene-expression transcription** ([Kühl et al. 2016, PMC4975551](https://pmc.ncbi.nlm.nih.gov/articles/PMC4975551); [Kühl et al. 2017 eLife, PMC5703644](https://pmc.ncbi.nlm.nih.gov/articles/PMC5703644)). *(These mouse facts are drawn from database/article summaries retrieved via web search, not full-text verification.)*
  - **Phenotype recapitulation / limitation:** The mouse models demonstrate the core mechanism (transcription failure → OXPHOS deficiency) but recapitulate human disease **imperfectly** — notably the mouse heart KO produces lethal cardiomyopathy, whereas **cardiac involvement was conspicuously absent in human COXPD55 patients** (PMID 33602924). This reflects the complete loss-of-function in the KO versus **hypomorphic/partial** defects in patients.
- **In vitro / biochemical models:** **Recombinant human POLRMT** reconstituted transcription assays (with TFAM, TFB2M, TEFM on LSP/supercoiled templates) were the key functional system used to prove variant pathogenicity — the primary "model" for this disease (PMID 33602924). **Patient-derived dermal fibroblasts** served as the cellular model (transcript, OXPHOS protein, assembly, mtDNA studies).
- **Structural models:** PDB 3SPA (crystal structure) and elongation-complex structures used for in-silico variant mapping (PMID 24096365; [nature10435](https://www.nature.com/articles/nature10435)).
- **Other organisms (zebrafish, Drosophila, C. elegans, yeast, organoids, iPSCs):** No COXPD55-specific disease models identified, though yeast Rpo41 and the conserved machinery inform mechanism.

---

## Summary of verified ontology terms used

| Type | CURIE(s) |
|---|---|
| Disease | `MONDO:0859228` |
| Gene | `HGNC:9200` (POLRMT) |
| Phenotype (HP) | `HP:0001263`, `HP:0001252`, `HP:0004322`, `HP:0000590`, `HP:0001249`, `HP:0001344`, `HP:0000750`, `HP:0001488`, `HP:0007359`, `HP:0000252`, `HP:0033725`, `HP:0002119`, `HP:0002151`, `HP:0012707`, `HP:0003236`, `HP:0002917`, `HP:0002148`, `HP:0000114`, `HP:0001994`, `HP:0001903`, `HP:0001873`, `HP:0000486`, `HP:0005101`, `HP:0010602`, `HP:0003202` (and others in MedGen UID 1806598) |
| Process/Component (GO) | `GO:0006390`, `GO:0006392`, `GO:0140053`, `GO:0006264`, `GO:0006119`, `GO:0005739`, `GO:0005759`, `GO:0042645`, `GO:0006351` |
| Anatomy (UBERON) | `UBERON:0000955`, `UBERON:0002437`, `UBERON:0001134`, `UBERON:0002113`, `UBERON:0002336` |
| Cell (CL) | `CL:0000540`, `CL:0008002` |
| Chemical (CHEBI) | `CHEBI:24996` (lactate), `CHEBI:46245` (coenzyme Q10), `CHEBI:16389` (ubiquinones) |
| Intervention (NCIT) | `NCIT:C916`, `NCIT:C15302`, `NCIT:C264`, `NCIT:C15747` |

## Primary sources
- **Oláhová M, Peter B, Szilagyi Z, et al.** "POLRMT mutations impair mitochondrial transcription causing neurological disease." *Nat Commun.* 2021 Feb 18;12(1):1135. **PMID 33602924**; PMC7893070; doi:10.1038/s41467-021-21279-0.
- **Fassad MR, Valenzuela S, Oláhová M, et al.** "Expanding the Genetic and Phenotypic Spectrum of POLRMT-Related Mitochondrial Disease." *Clin Genet.* 2026 Jan;109(1):167–175 (epub 2025 Jun 29). **PMID 40583167**; PMC12674971; doi:10.1111/cge.70011.
- Mouse models: Kühl et al. 2016 ([PMC4975551](https://pmc.ncbi.nlm.nih.gov/articles/PMC4975551)); Kühl et al. 2017 eLife ([PMC5703644](https://pmc.ncbi.nlm.nih.gov/articles/PMC5703644)).
- Structure: Ringel et al. *Nature* 2011, doi:10.1038/nature10435 (PDB 3SPA); mtRNAP elongation complex, [PMID 24096365](https://pubmed.ncbi.nlm.nih.gov/24096365/).
- Database records: NCBI MedGen UID 1806598 (C5676915); NCBI Gene 5442; HGNC:9200 / Ensembl ENSG00000099821; [ClinVar Miner](https://clinvarminer.genetics.utah.edu/variants-by-condition/Combined%20oxidative%20phosphorylation%20deficiency%2055); [HFEA PGT-M](https://www.hfea.gov.uk/pgt-m-conditions/combined-oxidative-phosphorylation-deficiency-55-coxpd55); [Genomics England PanelApp](https://panelapp.genomicsengland.co.uk/panels/112/gene/POLRMT/).

**Data gaps (no disease-specific evidence retrieved):** prevalence/incidence figures; ICD/MeSH/Orphanet codes for the specific subtype; formal QoL, survival, and penetrance statistics; any environmental/infectious etiology; cancer/somatic involvement; clinical trials or approved therapies; non-mammalian or veterinary disease models.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 13 |
| Resolved | 12 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| References weighed for topical relevance | 12 |
| On topic | 7 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1038/nature10435` (2 mentions) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 66 |
| Resolved | 61 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 4 |
| Terms whose name was checked | 1 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0859228` (4 mentions) - the report calls it "Disease"; MONDO calls it **combined oxidative phosphorylation deficiency 55**

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:619743` (2 mentions)
- `OMIM:601778` (2 mentions)
- `OMIM:609060` (1 mention)
- `DOID:0070428` (3 mentions)