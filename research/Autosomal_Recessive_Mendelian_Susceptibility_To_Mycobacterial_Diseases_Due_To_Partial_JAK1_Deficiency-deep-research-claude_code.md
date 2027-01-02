---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-29T14:51:24.042946'
end_time: '2026-12-29T14:55:50.544020'
duration_seconds: 266.5
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Autosomal Recessive Mendelian Susceptibility To Mycobacterial Diseases
    Due To Partial JAK1 Deficiency
  mondo_id: MONDO:0035548
  category: Mendelian
  causal_genes: JAK1
  omim_id: not recorded
  synonyms: Autosomal recessive MSMD due to partial JAK1 deficiency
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
  web_search_requests: 15
  num_turns: 1
  total_cost_usd: 1.2588632
  session_id: 7dca61db-64c0-43f5-a741-140ab3e7f744
  stop_reason: end_turn
  tool_calls: 84
  retrieval_calls: 84
  assistant_text_blocks: 14
citation_count: 16
reference_validation:
  total_references: 9
  verified: 9
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 9
  on_topic: 6
  validator_version: 0.8.0
term_validation:
  total_terms: 60
  verified: 59
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 52
  labels_matching: 49
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: UBERON:0002371
    reported_labels:
    - bone marrow
    - bone marrow, implied by the haematological findings
    ontology_label: bone marrow
  labels_variant: 2
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Autosomal Recessive Mendelian Susceptibility To Mycobacterial Diseases Due To Partial JAK1 Deficiency
- **MONDO ID:** MONDO:0035548 (if available)
- **Causal gene(s):** JAK1
- **OMIM:** not recorded
- **Synonyms:** Autosomal recessive MSMD due to partial JAK1 deficiency
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Autosomal Recessive Mendelian Susceptibility To Mycobacterial Diseases Due To Partial JAK1 Deficiency** covering all of the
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

I'm reading the two main papers (Eletto 2016 and Daza-Cajigal 2022) for clinical and mechanistic detail.

I've started two background readers on the primary papers. Meanwhile I'm checking the identifiers.

The fetched text stops partway through, and the model-extracted summary for the rest contradicts the verbatim text I did read. I'll read on from the cut point to check the remaining sections.

The first fetch cut off partway through the Results, and the rest came back as a model summary. I'll read on from that offset to get the verbatim Discussion and remaining Methods.

I'll run the OLS4 searches in batches, starting with the HP queries.

## Report: Daza-Cajigal et al. 2022, Front Immunol 13:888427 (PMC9501714)

I read https://pmc.ncbi.nlm.nih.gov/articles/PMC9501714/ in two passes (offset 0 and offset 39942). The fetch tool returns the text verbatim only up to about character 79,884, and the rest of the page (reference list and site navigation) was summarized, not read verbatim. Quotes below are kept under 125 characters per the reporting rules for non-preapproved sources. Figure values, Supplemental Methods, and the Supplementary PDF were not accessible, so exact numbers are unavailable.

### (1) Abstract

Quoted fragments (the full abstract is longer than the quote limit):
- Purpose: JAK1 "mediates signaling from multiple cytokine receptors, including interferon alpha/beta and gamma."
- Methods: "We investigated the role of partial JAK1 deficiency using patient cells and cell models generated with lentiviral vectors expressing shRNA."
- Results: "Partial JAK1 deficiency impairs IFN-γ-dependent responses in multiple cell types including THP-1 macrophages"
- Results: "In THP-1 myeloid cells, partial JAK1 deficiency reduced phagosome acidification and apoptosis"
- Results: "control of viral infection was impaired only in patient EBV-B cells and surprisingly intact in patient primary dermal fibroblasts."
- Conclusion: "partial JAK1 deficiency predominantly affects susceptibility to mycobacterial infection"

### (2) Patient clinical details

The paper reports one patient (autosomal recessive partial JAK1 deficiency, described previously in ref. 16, Eletto et al., Nat Commun 2016).
- Genetics: two germline homozygous missense mutations in the JAK1 pseudokinase domain, with a hypomorphic effect and slightly reduced JAK1 protein (Introduction, Discussion).
- Infections: "recurrent atypical mycobacterial disease was the dominant clinical phenotype" (Introduction). Flat forehead warts, presumed HPV-related, were not virologically sampled.
- Viral history (Discussion): "severe viral infections were absent into adulthood." Measles, mumps and rubella vaccine strains, and wild-type CMV, EBV and VZV, were "tolerated normally... without serious clinical disease."
- Not reported in the accessible text: age, sex, siblings, family history, cancer, specific treatment, and outcome. Ref. 16 would be the place to check these; I did not fetch it.

### (3) Methods

- **Cell types:**
  - THP-1 monocytic cell line (ATCC TIB-202), with shRNA JAK1 knockdown (KD) and scrambled control (Sc). PMA-differentiated (10 ng/ml, 48 h) to macrophages.
  - EBV-transformed B cells (EBV-B) from patient and healthy controls, derived from PBMCs.
  - Primary dermal fibroblasts from patient and controls.
  - Primary monocytes or monocyte-derived macrophages: not used. The paper states "patient blood was not accessible," so THP-1 was the myeloid model.
- **shRNA knockdown:** Four JAK1 hairpins were tested; three of four substantially reduced JAK1 mRNA. Hairpin #3 was used. Western blot showed "25-30% JAK1 protein expression" relative to control, i.e., a 70-75% reduction (Discussion: "expression of JAK1 protein was reduced by 70-75%"). The KD model is described as not fully recapitulating the patient's variants, which "preserved expression of mutant JAK protein that had reduced signaling function."
- **Mycobacterial species:** BCG only (BCG-mCherry for flow cytometry and microscopy; BCG-lux labelled with pHrodo for acidification). No M. tuberculosis or M. avium experiments are described. Salmonella Typhimurium was used as a second intracellular pathogen.
- **Infection parameters:** THP-1 macrophages were primed with IFN-γ (50 ng/ml, 18 h) before infection. BCG MOI was 20:1 for flow cytometry and 10:1 for CFU and apoptosis. CFU were read at day 3 (BCG) or 24 h (Salmonella).
- **Viral assays:** PIV5 and PIV5ΔC on fibroblasts (plaque assay), HSV-1 on fibroblasts, and VSV on EBV-B cells. The method details are in the Supplemental Methods, which were not accessible.
- **Statistics:** GraphPad Prism 5.01; one-way ANOVA, Wilcoxon signed-rank, and Mann-Whitney tests; mean ± SEM; p < 0.05 significant.

### (4) IFN-γ vs IFN-α signaling and bacterial outcomes

No exact values, fold-changes, or p-values appear in the accessible text. Significance statements and figure descriptions only.

**STAT1 phosphorylation (flow cytometry):**
- THP-1 JAK1-KD: "significant decrease in STAT1 phosphorylation following IFN-γ stimulation" vs Sc (p < 0.05; n = 4).
- THP-1 IFN-α: STAT1 phosphorylation "was not significantly reduced" (Figures 1C–D).
- Patient fibroblasts and EBV-B cells: significantly reduced pSTAT1 after IFN-γ, "albeit to a lesser degree" than in fibroblasts from a complete IFN-γR-deficient patient (Figure S3B).
- Patient EBV-B cells: reduced pSTAT1 after IFN-α, "albeit to a lesser degree than that seen in IFNAR-deficiency" (Figures S6A–B).

**Gene expression (RT-qPCR, THP-1):**
- IFN-γ: IRF1 and CIITA mRNA induction "significantly lower in the KD than Sc lines" (Figures 1E–F; n = 5). HLA-DR, CXCL10 and GAS/ISG panels were not reported in the accessible text.
- IFN-α (1000 IU/ml): OAS1 and MX1 induction "was preserved" (Figures 1G–H; n = 3).
- Surface IFNGR1 and IFNAR2 were comparable between KD and Sc (Figures S2A–D).

**Phagocytosis and bacterial survival:**
- Uptake at 4 h was similar in KD and Sc and largely unaffected by IFN-γ (Figures 2B–C).
- IFN-γ reduced mCherry-BCG signal in Sc at 24 and 72 h but had no significant effect in KD.
- CFU at day 3 (BCG): survival "was higher in KD lines" (Figure 2D; n = 6).
- Salmonella Typhimurium: "significantly higher bacterial survival" in KD than Sc (Figure 2E; n = 4).

**Phagosome acidification (pHrodo-BCG):**
- Baseline pHrodo signal was high in both lines. IFN-γ increased acidification in Sc, but "there was no increase in acidification in the KD cell line" (Figures 3A–B; n = 6).

**Apoptosis (annexin V/PI):**
- Baseline apoptosis was similar, and BCG alone did not significantly raise it at 5 days.
- IFN-γ pre-treatment induced apoptosis at 3 and 5 days in Sc, "an effect that was abrogated in KD cells" (Figures 3C–E; n = 4).

### (5) Viral susceptibility

- **Fibroblasts, PIV5 and PIV5ΔC (plaque size):** STAT2-deficient fibroblasts formed large plaques, while control and patient fibroblasts both prevented large plaque formation (Figure 4A).
- **Fibroblasts, PIV5 with exogenous IFN-α (immunostaining):** Patient fibroblasts achieved "comparable viral suppression" to controls (Figure 4B).
- **Fibroblasts, HSV-1:** Control of infection was seen at 24 h after exogenous IFN-α (Figure S7).
- **EBV-B cells, VSV:** Controls lowered viral titers at 24 and 48 h with IFN-α. Patient cells showed "no reduction in viral titers in the presence of IFN-α," and titers were comparable to STAT1-deficient EBV-B cells (Figure 4C).
- **Figure 4C legend discrepancy:** The legend says "Determination of VZV viral load," but the text says VSV. I read the legend text directly and it says VZV, so the virus identity is unclear.
- **Statistics for Figure 4C:** one-tailed Mann-Whitney, n = 3, with "*P < 0.05" as the threshold. No specific p-values are given.
- The authors conclude that viral susceptibility "varied according to cell type."

### (6) Discussion statements

- **Clinical phenotype:** "Although JAK1 is shared by both IFN-γ and IFN-α/β/λ signaling pathways, severe viral infections were absent into adulthood."
- **Other JAK1 patients:**
  - Autosomal dominant JAK1 gain-of-function (GOF) mutations were reported in "severe multisystem autoinflammatory disease" (Introduction, ref. 15, Gruber et al., Immunity 2020).
  - The authors say "the description of additional patients may broaden the phenotype of JAK1 deficiency in humans." They note this patient was "the first, and to date only, case of human inherited AR partial JAK1 deficiency" as of their 2016 report (Introduction).
  - In the Discussion, they call for "identification of additional patients with germline JAK1 deficiency, including perhaps patients with more common and milder forms."
  - Complete JAK1 deficiency: no human complete JAK1 deficiency case is discussed in the accessible text.
- **Mouse Jak1 knockout:** The Introduction states that defining JAK1's immune role "has been hampered by perinatal lethality in murine models of complete JAK1-deficiency as a result of neurological defects" (ref. 1, Rodig et al., Cell 1998). The Discussion does not revisit this.
- **Selective JAK1 inhibitors (filgotinib, upadacitinib):** Early trials "where herpes zoster viral infections and not mycobacterial disease predominate." The authors note filgotinib's IC50 values are "10 nM, 28 nM, 810 nM, and 116 nM for JAK1, JAK2, JAK3, TYK2, respectively," so it may inhibit other JAKs and could affect viral susceptibility.
- **Ruxolitinib:** "More extensive use of the JAK1/JAK2 inhibitor ruxolitinib is associated with a greater risk of mycobacterial infections (Mycobacterium tuberculosis and atypical mycobacterial infections)" in myelofibrosis and polycythemia vera (refs 64–65).
- **Tofacitinib:** Not mentioned anywhere in the article text I read.
- **Recommendation:** "suggest tuberculin skin testing and an IFN-γ release assay (IGRA) prior to the prescription of JAK1 inhibitors."
- **Limitations:** "Further work is required to determine what levels of residual JAK1 expression and signaling function are required to preserve immune competence against mycobacteria in vitro and, more importantly, in vivo."

### Notes on the fetch

- The tool's model-generated summary of the unreadable tail (after character 79,884) contained errors: it said the mouse knockout lethality was "not discussed" (it is in the Introduction), and it described a different Results section. I relied only on the verbatim text for the items above.
- Not in the accessible text: the Supplemental Methods, the Supplementary Figures (S1 knockdown blots, S4 microscopy, S5 apoptosis), the figure images, and reference 16 (Eletto et al., 2016), which holds the patient's clinical details.

URL read: https://pmc.ncbi.nlm.nih.gov/articles/PMC9501714/ (both passes).

# Eletto et al. 2016, Nat Commun 7:13992 (PMC5196432)

Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC5196432/ (read in two chunks, covering the abstract through the Methods and most of the references). The page is from a non-preapproved source, so I paraphrase almost everything and keep each quote under 125 characters. For the full abstract and exact wording, use the PMC link or the DOI, 10.1038/ncomms13992. The model-extracted summaries that came with the two chunks were wrong in places (for example, they said the abstract and case history were absent), so I relied on the verbatim text.

## (1) Abstract (paraphrased)

The abstract describes a patient with recurrent atypical mycobacterial infection and early-onset metastatic bladder carcinoma. Exome sequencing found two homozygous missense germline JAK1 variants, P733L and P832S. The patient's cells showed reduced JAK1 and STAT phosphorylation after cytokine stimulation, reduced induction of interferon-regulated genes, and dysregulated cytokine production, which the authors read as defects in several immune pathways including IFN-γ production. Reconstitution experiments attributed the impaired JAK1 function mainly to P733L. The authors also propose a phosphorylation-independent role for JAK1 in signal transduction, and they link JAK1 to protection against mycobacteria and possibly immune surveillance of cancer.

## (2) Clinical history

- **Sex and origin:** Male, of Pakistani descent. He was "the last of four children" born to a first-cousin consanguineous marriage. The three siblings were unaffected heterozygous carriers (see section 4).
- **Age at study:** Described as 22 years old in Results; the FACS figure legend says age 20. He died aged 23.
- **Onset:** Presented to paediatric immunology at age 3 with global developmental delay. Recurrent ear and chest infections began in the first year of life and required multiple admissions.
- **Vaccines:** BCG at birth, with no reported adverse event.
- **Viral and other infections:** Chickenpox at age 3, then one episode of shingles. Planar warts on the forehead, presumed fungal nail infections, and "severe Norwegian scabies."
- **Mycobacterial infection, phase 1 (age about 3):**
  - Skin tests: M. avium and M. intracellulare negative. M. tuberculosis, M. malmoense and M. scrofulaceum "all strongly positive."
  - Skeletal survey showed lytic and sclerotic lesions in long bones, vertebrae and facial bones, with cervical lymphadenopathy.
  - Bone biopsy was unremarkable and the lymph node was reactive. No pathogen was cultured from either.
  - Diagnosis was a clinical systemic atypical mycobacterial infection, since TB was not cultured and the course was indolent.
  - Treatment was isoniazid, ethambutol and ciprofloxacin, "as other agents were not tolerated." He improved over 12 months, with catch-up growth and residual vertebral collapse, read as resolving multifocal mycobacterial osteomyelitis.
- **Mycobacterial infection, phase 2 (age 16):**
  - Unexplained cardiomyopathy, raised ESR, and a mediastinal mass. Biopsies showed pleural and mediastinal fibrosis with macrophage infiltration, and no granulomas.
  - QuantiFERON-TB Gold was negative. M. gordonae was isolated from one sputum sample, with unclear relevance.
  - Treated empirically with rifampicin, ethambutol, clarithromycin and ciprofloxacin, with improvement. He kept a "permanent presumed fibrotic occlusion" of the right pulmonary vein.
  - Long-term prophylaxis with clarithromycin and ciprofloxacin, with no recurrence.
- **Bladder carcinoma (age 21 to 23):**
  - Significant anaemia, intermittent rectal bleeding, and a benign rectal polyp.
  - MRI showed bladder wall thickening, and cystoscopy an extensive fungating tumour. Biopsies of the tumour and a supraclavicular node showed high-grade metastatic transitional cell carcinoma.
  - Treated with cisplatin and gemcitabine. He died aged 23.
- **IFN-γ and HSCT:** Neither is mentioned as given in the text I read.

## (3) Laboratory findings (Table 1, abnormal values flagged in the paper)

| Test | Age 3y8m | Age 10y | Age 19y |
|---|---|---|---|
| WCC (×10⁹/l) | 26.8 (high) | 4.95 | 7.8 |
| Neutrophils | 17.78 (high) | 2.47 | 4.9 |
| Lymphocytes | 6.08 | 1.62 | 1.55 |
| CD3+ T cells | 49% (3.0) | 45%, 0.73 (flagged) | 29%, 0.45 (low) |
| CD19+ B cells | 45%, 2.7 (high) | 33%, 0.53 (high) | 40%, 0.62 (high) |
| CD16+CD56+ NK | 3% (0.2, low) | 20% | 28% |
| CD4+ | 28% (1.7) | 23% (0.37) | 16%, 0.25 (low) |
| CD8+ | 23% (1.4) | 16% (0.26) | 12%, 0.19 (low) |
| Naive CD4 (CD45RA+) | 12% (low) | not done | 43% (normal, CD27+ gated) |
| Naive CD8 (CD45RA+) | 9% (low) | not done | 24% (low, CD27+ gated) |
| IgG (g/l) | 38.8 (high) | 17.8 (high) | 11.9 (normal) |
| IgA (g/l) | 1.8 (high) | 1.00 | 0.9 |
| IgM (g/l) | 1.5 | 0.61 | 0.45 (low) |
| IgG1 / IgG2 | not done | 12.9 (high) / 0.82 (low) | not done |
| PHA stimulation index | 172 (normal) | 12.6 (low) | 3.32 (low) |
| Candida / PPD / CD3 stimulation | 17.6 (low) / 26.2 (low) | not done | CD3 3.2 (low) |

- Text: T and B cell numbers were normal at presentation, with reduced naive CD4 and CD8 cells. TREC levels and CDR3 spectratyping were normal. Specific antibody responses to tetanus, Hib and pneumococcal vaccines were normal. Karyotype, metabolic screen and radiosensitivity were normal.
- The paper calls the T lymphopenia "progressive" and IgG "persistently" high. Cytokine values appear only in figures, not as numbers in the text.

## (4) Variant nomenclature, segregation and population data

- **Variants:** JAK1 p.P733L (proline to leucine) and p.P832S (proline to serine). The text gives no cDNA (c.) notation and no rsIDs.
- **Discovery:** Exome data had 18,029 SNVs/indels, 230 very rare, and 5 homozygous. Three of the five were predicted benign and two (the JAK1 variants) probably damaging. No variants were found in known mycobacterial susceptibility genes or other JAK-STAT genes.
- **Validation:** Sanger sequencing confirmed both. Genotyping of 1,050 healthy people from 51 populations found no carriers of either variant.
- **Databases:**
  - ExAC (over 60,000 exomes): no p.P733L. p.P832S in four heterozygotes, "frequency=0.000033."
  - 1000 Genomes (April 2012 release) was used for filtering. The text gives no 1000G frequency for either variant.
- **Segregation:** Unaffected parents and all three siblings were heterozygous carriers of both variants. The parents' consanguinity is consistent with this.
- **Domain:** Both prolines lie in the pseudokinase (JH2) domain, and P733L maps to the β7–β8 loop near the JH1 interface. The authors note that the nearby activating F734L was found in T-ALL.

## (5) Functional findings

**Patient whole-blood STAT phosphorylation (FACS, 10 min stimulation, Fig. 2a):**
- pSTAT1 reduced after IFN-α, IFN-γ and IL-27.
- pSTAT3 reduced after IL-10 but not IL-6.
- pSTAT4 reduced after IFN-α.
- pSTAT5 reduced after IL-2.
- pSTAT6 reduced after IL-4.
- Magnitudes appear only in the figure, not in the text.
- Stimulation doses in Methods: IL-2 10⁵ U/ml, IL-4 1 µg/ml, IL-6 100 ng/ml, IL-10 500 ng/ml, IFN-γ 200 ng/ml, IFN-α 10⁶ U/ml, IL-27 500 ng/ml.

**Whole-blood cytokine production (24 h, Figs 2b to 2f):**
- IFN-γ was consistently low after PHA, PHA/IL-12, and PHA/IFN-α.
- IFN-γ after LPS/IL-12 and LPS/IFN-α was normal.
- IL-10 was low after PHA and PHA/IFN-α.
- IL-6 and TNF-α were increased after LPS.
- IL-12 was normal.

**Patient primary fibroblasts (IFN-α and IFN-γ):**
- IFN-α: pJAK1 "profoundly reduced," with reduced pSTAT1 and pSTAT2. pTYK2 "strongly reduced," while pJAK2 was "only slightly diminished" after IFN-γ.
- IFN-γ: reduced pSTAT1. pJAK2 was only slightly reduced.
- Time course: reduced pJAK1 and pSTAT1, with no change in the duration or steepness of activation. The authors read this as impaired phospho-transfer with normal basal kinetics.
- ISG induction was lower than in controls after IFN-α (15 h) and IFN-γ (8 h), by qPCR in triplicate. Fold values appear only in the figures.
- JAK1 protein was "slightly lower" in patient-derived variant expression than wild type.

**Reconstitution in U4A cells (overexpression) and patient fibroblasts:**
- P832S behaved like wild type. P733L/P832S lost phosphorylation completely, and P733L was either abolished or very strongly reduced.
- All four variants still mediated STAT1 and STAT2 phosphorylation.
- Lentiviral rescue of patient fibroblasts: wild type and P832S restored pSTAT1. P733L and P733L/P832S gave "significantly reduced" pSTAT1. The authors conclude the defect is "mostly caused by the P733L mutation."

**Phosphorylation-independent function:** Following interferon stimulation, P733L/P832S induced STAT1 and STAT2 phosphorylation without JAK1 phosphorylation. This may explain why the large pJAK1 defect in patient cells causes only modest STAT reduction.

**U4C stable clones (IFN-α 100 ng/ml, IFN-γ 5 ng/ml, 15 min):**
- pJAK1 reduced with P733L/P832S and K908E, and abolished with ΨKinΔ and ΨKinΔ/K908E.
- IFN-α: pSTAT1 strongly reduced with K908E or KinΔ, but only slightly reduced with these under IFN-γ.
- ΨKinΔ (no pseudokinase domain) strongly reduced pSTAT1 with both cytokines.
- KinΔ/ΨKinΔ and ΨKinΔ/K908E abolished pSTAT1 completely.
- Conclusion: JAK1 needs its pseudokinase domain. For IFN-γ, a kinase-dead JAK1 with an intact pseudokinase domain still transmits signal. For IFN-α, both domains are required. The authors propose that JAK1's pseudokinase domain interacts with JAK2.

## (6) JAK1 knockout mice

The Discussion says: "JAK1-deficient mice are runted at birth and have severely reduced numbers of thymocytes, pre-B cells and mature T and B lymphocytes." It adds that these mice "died perinatally," and that the patient's disease was milder, probably because his deficiency is partial.

## Interpretive notes from the Discussion
- Impaired IL-2 signalling is proposed to explain T lymphopenia.
- Increased IL-6 is proposed to explain high IgG. Neither was measured directly.
- The authors suggest T lymphopenia, reduced T-cell IFN-γ, and impaired JAK1-STAT1 signalling together explain the mycobacterial susceptibility.
- The Discussion also raises tofacitinib-associated infections and cancers as relevant to JAK1 inhibition.

The HP and MONDO batch is back. Next I'll run the GO and CL queries.

Both paper reads are done. I'm now confirming a few PMIDs while the ontology lookup finishes.

GO and CL are done. Next are UBERON and NCBITaxon.

UBERON and NCBITaxon are done. The last batch is CHEBI and NCIT.

The ontology lookup is still running. I'll write the report once it returns.

All 59 queries returned results (no fetch failures). Every search used `https://www.ebi.ac.uk/ols4/api/search?q=<query>&ontology=<ont>&exact=false&rows=3`, with lowercase ontology IDs. "Not found" means no label matched exactly within the top 3 hits, so an exact label further down the list would be missed.

**HP**

| Query | CURIE | Exact label |
|---|---|---|
| Atypical mycobacterial infection | not found | not found (top hit HP:5210242 "Unusual mycobacterial skin infection") |
| Recurrent mycobacterial infections | HP:0011274 | Recurrent mycobacterial infections |
| Disseminated nontuberculous mycobacterial infection | HP:0032283 | Disseminated non-tuberculous mycobacterial infection (hyphen differs; your query is an exact synonym) |
| Bladder carcinoma | HP:0002862 | Bladder carcinoma |
| Global developmental delay | HP:0001263 | Global developmental delay |
| Cardiomyopathy | HP:0001638 | Cardiomyopathy |
| Recurrent viral infections | HP:0004429 | Recurrent viral infections |
| Autosomal recessive inheritance | HP:0000007 | Autosomal recessive inheritance |
| Lymphadenopathy | HP:0002716 | Lymphadenopathy |
| Decreased proportion of naive T cells | not found | not found (exact synonym of HP:0031397 "Decreased naive T cell proportion") |
| T lymphocytopenia | not found | not found (exact synonym of HP:0005403 "Decreased total T cell count") |
| Hepatosplenomegaly | HP:0001433 | Hepatosplenomegaly |
| Failure to thrive | HP:0001508 | Failure to thrive |
| Pneumonia | HP:0002090 | Pneumonia |
| Osteomyelitis | HP:0002754 | Osteomyelitis |

**MONDO**

| Query | CURIE | Exact label |
|---|---|---|
| Mendelian susceptibility to mycobacterial diseases | not found | not found (top hit MONDO:0017900, a longer IFNGR2-specific label) |
| MONDO:0035548 | MONDO:0035548 | autosomal recessive mendelian susceptibility to mycobacterial diseases due to partial jak1 deficiency |

**GO**

| Query | CURIE | Exact label |
|---|---|---|
| type II interferon-mediated signaling pathway | GO:0060333 | type II interferon-mediated signaling pathway |
| type I interferon-mediated signaling pathway | GO:0060337 | type I interferon-mediated signaling pathway |
| receptor signaling pathway via JAK-STAT | GO:0007259 | cell surface receptor signaling pathway via JAK-STAT (your query is an exact synonym) |
| protein tyrosine kinase activity | GO:0004713 | protein tyrosine kinase activity |
| phagosome acidification | GO:0090383 | phagosome acidification |
| defense response to bacterium | GO:0042742 | defense response to bacterium |
| interleukin-6-mediated signaling pathway | not found | not found (search returned 0 GO docs) |
| cytoplasm | GO:0005737 | cytoplasm |
| plasma membrane | GO:0005886 | plasma membrane |
| nucleus | GO:0005634 | nucleus |
| cytosol | GO:0005829 | cytosol |

**CL**

| Query | CURIE | Exact label |
|---|---|---|
| macrophage | CL:0000235 | macrophage |
| monocyte | CL:0000576 | monocyte |
| T cell | CL:0000084 | T cell |
| natural killer cell | CL:0000623 | natural killer cell |
| B cell | CL:0000236 | B cell |
| naive T cell | CL:0000898 | naive T cell |
| fibroblast | CL:0000057 | fibroblast |

**UBERON**

| Query | CURIE | Exact label |
|---|---|---|
| lung | UBERON:0002048 | lung |
| lymph node | UBERON:0000029 | lymph node |
| urinary bladder | UBERON:0001255 | urinary bladder |
| skin of body | UBERON:0002097 | skin of body |
| bone marrow | UBERON:0002371 | bone marrow |
| blood | UBERON:0000178 | blood |

**NCBITaxon**

| Query | CURIE | Exact label |
|---|---|---|
| Mycobacterium avium | NCBITaxon:1764 | Mycobacterium avium |
| Mycobacterium abscessus | not found | not found (top hit NCBITaxon:1091046 "Mycobacteroides abscessus subsp. bolletii BD") |
| Mycobacterium tuberculosis | NCBITaxon:1773 | Mycobacterium tuberculosis |
| Homo sapiens | NCBITaxon:9606 | Homo sapiens |
| Mus musculus | NCBITaxon:10090 | Mus musculus |
| Mycobacterium bovis BCG | not found | not found (top hit NCBITaxon:998091 "Mycobacterium tuberculosis variant bovis BCG str. ATCC 35740") |

**CHEBI**

| Query | CURIE | Exact label |
|---|---|---|
| ruxolitinib | CHEBI:66919 | ruxolitinib |
| tofacitinib | CHEBI:71200 | tofacitinib |
| clarithromycin | CHEBI:3732 | clarithromycin |
| ethambutol | CHEBI:4877 | ethambutol |
| rifampicin | CHEBI:28077 | rifampicin |
| interferon gamma | not found | not found (CHEBI:5939 is "Interferon gamma-1b", with "Interferon gamma" as a synonym) |

**NCIT**

| Query | CURIE | Exact label |
|---|---|---|
| Hematopoietic Stem Cell Transplantation | not found | not found (exact synonym of NCIT:C15431 "Hematopoietic Cell Transplantation") |
| Interferon Gamma-1b | NCIT:C100089 | Interferon Gamma-1b |
| Antimycobacterial agent | not found | not found (top hits NCIT:C125636 "Mycobacterium mucogenicum", NCIT:C142949 "Bedaquiline Fumarate") |
| Antibacterial Agent | NCIT:C52588 | Antibacterial Agent |
| Genetic Counseling | NCIT:C15240 | Genetic Counseling |
| Whole Exome Sequencing | NCIT:C101295 | Whole Exome Sequencing |

# Autosomal recessive MSMD due to partial JAK1 deficiency (MONDO:0035548): research report

**How I scoped this:** The report covers MONDO:0035548 (autosomal recessive mendelian susceptibility to mycobacterial diseases due to partial jak1 deficiency), caused by biallelic hypomorphic variants in **JAK1** (HGNC:6190, Janus kinase 1). The whole disease entity rests on **one patient from one consanguineous family**, described by Eletto et al. 2016 (PMID 28008925) and studied further by Daza-Cajigal et al. 2022 (PMID 36159783). I did not find any later patients. I did not research the separate autosomal dominant JAK1 gain-of-function autoinflammatory disease, except where it helps with differential diagnosis.

**Evidence base and limits:**
- Every clinical frequency below is effectively 1/1 (one patient).
- I could not use PubMed E-utilities directly, because the shell's network access was blocked. PMIDs were confirmed from PMC, PubMed and DKNet records through web search.
- Ontology IDs were checked against EBI OLS4.
- A direct read of Orphanet, OMIM disease-entry pages and ClinVar records was not possible. Gaps are marked where they occur.

---

## 1. Disease information

**Overview.** This is an autosomal recessive inborn error of immunity. Biallelic hypomorphic germline JAK1 missense variants cause a partial loss of JAK1 function. The result is recurrent or disseminated atypical (non-tuberculous) mycobacterial disease, with relatively mild viral disease.

- The index patient also had global developmental delay, progressive T lymphopenia, cardiomyopathy and early-onset metastatic bladder carcinoma.
- Abstract of Eletto et al. 2016 (PMID 28008925; [PMC5196432](https://pmc.ncbi.nlm.nih.gov/articles/PMC5196432/)): *"Here, we study a patient with recurrent atypical mycobacterial infection and early-onset metastatic bladder carcinoma. Exome sequencing identified two homozygous missense germline mutations, P733L and P832S, in the JAK1 protein that mediates signalling from multiple cytokine receptors."*
- Orphanet's summary, as reproduced by [Global Genes](https://globalgenes.org/?p=614878), calls it a rare primary immunodeficiency with recurrent atypical mycobacterial infections, relatively minor viral infections, reduced expression of interferon-regulated genes and abnormal cytokine production. It also notes global developmental delay and a young-onset non-haematopoietic malignancy.

**Identifiers**

| Resource | Identifier |
|---|---|
| MONDO | MONDO:0035548 (autosomal recessive mendelian susceptibility to mycobacterial diseases due to partial jak1 deficiency), label confirmed in OLS4 |
| OMIM (disease) | None recorded. The gene entry is OMIM 147795 for JAK1 ([NCBI Gene 3716](https://www.ncbi.nlm.nih.gov/gene/3716)) |
| Orphanet | An Orphanet entry exists (summary reproduced at [Global Genes](https://globalgenes.org/?p=614878); [NORD/MONDO page](https://rarediseases.org/mondo-disease/autosomal-recessive-mendelian-susceptibility-to-mycobacterial-diseases-due-to-partial-jak1-deficiency/)). I could not retrieve the ORPHA number. "C5680361" appears on [MalaCards](https://www.malacards.org/card/mendelian_susceptibility_to_mycobacterial_diseases_due_to_partial_jak1_deficiency) and looks like a UMLS CUI, not an ORPHA code |
| SNOMED CT | Search returned concept 1279842008 ([Nictiz browser](https://terminologie.nictiz.nl/terminology/snomed/viewConcept/1279842008)). The label was not verified |
| ICD-10 / ICD-11 / MeSH | No disease-specific codes retrieved. It falls under the general categories for MSMD and primary immunodeficiency |

**Synonyms:** "Autosomal recessive MSMD due to partial JAK1 deficiency"; "Mendelian susceptibility to mycobacterial diseases due to partial JAK1 deficiency" (MalaCards).

**Source type:** All knowledge comes from one individual patient: the case report plus in vitro studies on that patient's cells. Aggregated resources (Orphanet, MONDO, MalaCards) are derived from the same case.

---

## 2. Etiology

**Causal factors**
- The cause is genetic: homozygous germline JAK1 p.P733L plus p.P832S, both on the same haplotype, in the pseudokinase (JH2) domain (PMID 28008925).
- Reconstitution work (PMID 28008925) shows *"impaired JAK1 function is mainly attributable to the effect of the P733L mutation."*
- The mechanism is partial loss of signalling from several cytokine receptors, most importantly IFN-γ (see §6).

**Genetic risk factors**
- Biallelic hypomorphic JAK1 alleles.
- Parental consanguinity: the parents were first cousins, of Pakistani descent (PMID 28008925).
- No modifier genes are known. Exome analysis found no variants in known MSMD genes or in other JAK-STAT genes (PMID 28008925).

**Environmental risk factors**
- The disease needs exposure to environmental mycobacteria. These are ubiquitous, and the source of exposure was not defined.
- The patient received BCG at birth with no reported adverse event (PMID 28008925). This differs from many other MSMD genotypes, where BCG disease is common.

**Protective factors:** None identified, genetic or environmental. Heterozygous carriers (both parents and three siblings) were unaffected (PMID 28008925).

**Gene–environment interaction:** Disease shows only when a genetic IFN-γ signalling defect meets mycobacterial exposure. There is also a pharmacological counterpart: JAK1/JAK2 inhibition with ruxolitinib *"is associated with a greater risk of mycobacterial infections (Mycobacterium tuberculosis and atypical mycobacterial infections)"* (Daza-Cajigal 2022, PMID 36159783). This supports the same pathway-level vulnerability. No CTD or GxE database entries were found.

---

## 3. Phenotypes

All from the single index patient (PMID 28008925 unless stated). Frequency is 1/1 for every item.

| Phenotype | HPO term | Onset / course | Notes |
|---|---|---|---|
| Recurrent atypical mycobacterial infection | HP:0011274 (Recurrent mycobacterial infections) | Childhood (about 3 years), recurred at 16 years | Multifocal disease responding to antimycobacterials |
| Disseminated / multifocal disease | HP:0032283 (Disseminated non-tuberculous mycobacterial infection) | Age about 3 | Lytic and sclerotic lesions of long bones, vertebrae and facial bones; vertebral collapse |
| Mycobacterial osteomyelitis | HP:0002754 (Osteomyelitis) | Age about 3 | "Resolving multifocal mycobacterial osteomyelitis" after 12 months of treatment |
| Cervical lymphadenopathy | HP:0002716 (Lymphadenopathy) | Age about 3 | Lymph node was reactive and culture-negative |
| Recurrent ear and chest infections | HP:0002090 (Pneumonia) is the closest term; chest infections were not specified as pneumonia | First year of life | Multiple admissions |
| Global developmental delay | HP:0001263 (Global developmental delay) | Presented at 3 years | Orphanet lists it as an associated feature |
| Cardiomyopathy | HP:0001638 (Cardiomyopathy) | 16 years | Unexplained; with mediastinal mass, pleural and mediastinal fibrosis, macrophage infiltration, no granulomas |
| Bladder carcinoma | HP:0002862 (Bladder carcinoma) | 21–23 years | High-grade metastatic transitional cell carcinoma; fatal at 23 |
| Viral / cutaneous infections | HP:0004429 (Recurrent viral infections) fits only partly | Childhood onward | Chickenpox (age 3), one episode of shingles, planar warts on the forehead. Severe Norwegian scabies and presumed fungal nail infections also occurred. Daza-Cajigal 2022: *"severe viral infections were absent into adulthood"* |
| Progressive T lymphopenia | HP:0005403 (Decreased total T cell count) | Progressive (CD3+ 0.45 ×10⁹/l at 19 years) | Lab abnormality |
| Reduced naive T cells | HP:0031397 (Decreased naive T cell proportion) | 3 years (naive CD4 12%, naive CD8 9%) | Lab abnormality |
| Hypergammaglobulinaemia (IgG 38.8 g/l at 3y8m) | No verified HP term | Normalised by 19 years | Lab abnormality; IgG2 was low at 10 years |
| Short stature / growth faltering | HP:0001508 (Failure to thrive) is approximate | Childhood | Catch-up growth followed antimycobacterial therapy |

- **Inheritance:** HP:0000007 (Autosomal recessive inheritance).
- **Quality of life:** No formal measures (EQ-5D, SF-36) exist. Morbidity included repeated admissions, long-term antimycobacterial prophylaxis, vertebral collapse, permanent fibrotic occlusion of the right pulmonary vein, and fatal malignancy.

---

## 4. Genetic and molecular information

**Gene:** JAK1, HGNC:6190 (Janus kinase 1); NCBI Gene 3716; OMIM 147795; chromosome 1p31.3 ([NCBI Gene](https://www.ncbi.nlm.nih.gov/gene/3716); [Atlas of Genetics and Cytogenetics in Oncology](https://atlasgeneticsoncology.org/gene/41031)).
- The protein is a 1154-amino-acid non-receptor tyrosine kinase with FERM, SH2, pseudokinase (JH2) and kinase (JH1) domains.
- [PanelApp](https://panelapp.genomicsengland.co.uk/panels/111/gene/JAK1) lists JAK1 with both AR (this disorder) and AD gain-of-function disorders.

**Pathogenic variants (PMID 28008925)**

| Variant | Type | Population data | Functional effect |
|---|---|---|---|
| p.P733L (Pro→Leu) | Missense, JH2 β7–β8 loop near the JH1 interface | Absent from ExAC (>60,000 exomes) | Principal hypomorphic allele: JAK1 auto-phosphorylation abolished or strongly reduced; STAT1 phosphorylation significantly reduced in rescue experiments |
| p.P832S (Pro→Ser) | Missense, JH2 | ExAC: four heterozygotes, frequency 0.000033 | Behaved like wild type on its own |

- Both variants are in cis and homozygous. Neither was found in 1,050 healthy controls from 51 populations.
- The paper gives no cDNA or rsID notation. ClinVar Miner lists *NM_002227.4(JAK1):c.2198C>T (p.Pro733Leu)* ([ClinVar Miner](https://clinvarminer.genetics.utah.edu/variants-by-condition/Autoinflammation%2C%20immune%20dysregulation%2C%20and%20eosinophilia/significance/any)), but I could not confirm its ClinVar classification or condition.
- No ACMG classification was retrieved.
- Origin is germline. Mechanism is hypomorphic loss of function (partial), not dominant negative: heterozygotes were healthy.

**Other categories**
- Modifier genes: none known.
- Epigenetics: no data.
- Chromosomal abnormalities: none; karyotype was normal (PMID 28008925).
- Somatic context: the nearby activating variant JAK1 F734L has been reported in T-ALL (cited in PMID 28008925).

---

## 5. Environmental information

- **Infectious agents:** environmental, non-tuberculous mycobacteria. No organism was cultured during the first episode.
  - Skin tests were strongly positive to *M. tuberculosis*, *M. malmoense* and *M. scrofulaceum* antigens, and negative to *M. avium* and *M. intracellulare* (PMID 28008925).
  - During the second episode, *M. gordonae* grew from one sputum sample, of uncertain relevance. QuantiFERON-TB Gold was negative.
  - The organism behind clinical disease was not identified. Relevant taxa include NCBITaxon:1764 (Mycobacterium avium) as an NTM reference and NCBITaxon:1773 (Mycobacterium tuberculosis).
- **Toxins, lifestyle and occupation:** no data. Whether any environmental factor contributed to the bladder carcinoma is unknown.

---

## 6. Mechanism and pathophysiology

**Causal chain** (human patient cells and cell-line models; inferred steps are marked)

1. Homozygous JAK1 P733L/P832S in the JH2 pseudokinase domain **leads to** a JAK1 protein that is expressed at slightly reduced levels but has markedly impaired auto- and trans-phosphorylation. This is a phospho-transfer defect with normal activation kinetics (PMID 28008925; patient fibroblasts, U4A/U4C reconstitution).
2. Impaired JAK1 activity **results in** reduced STAT phosphorylation downstream of several receptor families (patient whole blood, PMID 28008925):
   - pSTAT1 after IFN-α, IFN-γ and IL-27
   - pSTAT3 after IL-10, but not IL-6
   - pSTAT4 after IFN-α
   - pSTAT5 after IL-2
   - pSTAT6 after IL-4
   - STAT reduction is only partial because JAK1 retains some phosphorylation-independent scaffolding function for STAT activation.
3. **Branch A: the IFN-γ responder arm (myeloid cells).** Reduced IFN-γ → JAK1 → STAT1 signalling **leads to** weaker induction of IFN-γ target genes (IRF1, CIITA) in THP-1 macrophages. This in turn **results in** loss of IFN-γ-induced phagosome acidification and macrophage apoptosis, so intracellular BCG and *Salmonella* survive better (PMID 36159783; shRNA-knockdown THP-1, about 70–75% JAK1 reduction). Daza-Cajigal 2022: *"Partial JAK1 deficiency impairs IFN-γ-dependent responses in multiple cell types including THP-1 macrophages"*.
4. **Branch B: the IFN-γ producer arm (lymphocytes).** IFN-γ production by T cells after PHA and PHA/IL-12 stimulation was consistently low (PMID 28008925).
   - *Inferred:* reduced IL-2/γc–JAK1–STAT5 signalling **contributes to** progressive T lymphopenia and loss of naive T cells. This in turn **leads to** less IFN-γ from T cells. The authors propose this but did not prove it directly.
5. Branches A and B together **result in** failure of granuloma-independent macrophage control of mycobacteria. This presents clinically as recurrent or disseminated atypical mycobacterial disease (inferred clinically; supported in vitro).
6. **Branch C: the type I IFN arm.** The antiviral defect depends on cell type.
   - EBV-B cells failed to control virus with IFN-α.
   - Primary dermal fibroblasts controlled PIV5 and HSV-1 normally (PMID 36159783).
   - This **leads to** only mild clinical viral disease: varicella, zoster and warts.
7. **Branch D, speculative.** Altered cytokine balance shows as raised LPS-induced IL-6 and TNF-α and reduced IL-10. The authors *propose* IL-6 as a driver of hypergammaglobulinaemia. They also propose impaired JAK1-dependent cancer immune surveillance as a possible link to early-onset bladder carcinoma. Both are unproven, in a single patient (PMID 28008925).

**Detail and annotations**
- **Pathways:** GO:0060333 (type II interferon-mediated signaling pathway), the main one; GO:0060337 (type I interferon-mediated signaling pathway); GO:0007259 (cell surface receptor signaling pathway via JAK-STAT). Interleukin-2, -4, -10 and -27 signalling are also involved, but I found no exact GO match for IL-6 signalling.
- **Molecular function:** GO:0004713 (protein tyrosine kinase activity) is reduced. The JH2 domain is needed for signalling, and Eletto et al. propose that it interacts with JAK2 in IFN-γ signalling. For IFN-γ, kinase-dead JAK1 with an intact JH2 still signals; for IFN-α, both domains are needed (U4C experiments, PMID 28008925).
- **Cellular processes:** GO:0090383 (phagosome acidification) is impaired, and GO:0042742 (defense response to bacterium) is impaired. IFN-γ-induced apoptosis of infected macrophages is lost.
- **Cell types:**
  - CL:0000235 (macrophage) and CL:0000576 (monocyte): main effector defect, shown in THP-1 cells.
  - CL:0000084 (T cell) and CL:0000898 (naive T cell): reduced numbers and reduced IFN-γ production.
  - CL:0000623 (natural killer cell): low at age 3, later normal.
  - CL:0000236 (B cell): raised proportion.
  - CL:0000057 (fibroblast): reduced ISG induction, but antiviral control preserved.
- **Tissue damage:** mediastinal and pleural fibrosis with macrophage infiltration and no granulomas; lytic bone lesions.
- **Metabolic changes:** none described. A metabolic screen was normal.
- **Omics:** no transcriptomic, proteomic, metabolomic or single-cell datasets exist for this disease. Only qPCR of target genes was done.
- **Epigenetics:** no data.

---

## 7. Anatomical structures affected

- **Organ level:**
  - Immune system: UBERON:0000029 (lymph node), UBERON:0000178 (blood) and UBERON:0002371 (bone marrow, implied by the haematological findings).
  - Skeleton: multifocal osteomyelitis.
  - Lung and mediastinum: UBERON:0002048 (lung), with a mediastinal mass and pulmonary vein occlusion.
  - Heart: cardiomyopathy.
  - Urinary bladder: UBERON:0001255 (urinary bladder), the site of carcinoma.
  - Skin: UBERON:0002097 (skin of body), with warts, scabies and zoster.
- **Cell level:** see §6.
- **Subcellular:** JAK1 sits at cytokine receptors at GO:0005886 (plasma membrane) and in GO:0005829 (cytosol). STATs move to GO:0005634 (nucleus). The phagosome is the site of the acidification defect.
- **Lateralisation:** not applicable. Disease was multifocal.

---

## 8. Temporal development

- **Onset:** recurrent infections started in infancy. Mycobacterial disease appeared in early childhood (about 3 years), and developmental delay was noted at 3 years.
- **Course:**
  - Episodic infections, with long quiescent periods on treatment.
  - A second mycobacterial phase at 16 years, with cardiomyopathy and mediastinal disease.
  - T lymphopenia progressed over time.
  - Bladder cancer at 21 years, death at 23 (PMID 28008925).
- **Remission:** induced by treatment. There was a 12-month response in childhood, and no recurrence while on clarithromycin and ciprofloxacin prophylaxis.
- **Disease stages:** none defined.

---

## 9. Inheritance and population

- **Inheritance:** autosomal recessive. The two variants form one haplotype that segregates in the family: both parents and all three siblings are heterozygous and healthy (PMID 28008925).
- **Prevalence:** a single case reported worldwide. Daza-Cajigal 2022 says the patient *"remains the only reported individual"* with this disorder (PMID 36159783).
- **Penetrance and expressivity:** cannot be assessed.
- **Anticipation and mosaicism:** not applicable or not reported.
- **Founder effect, geography and ethnicity:** one consanguineous family of Pakistani descent. P733L is absent from ExAC; P832S has a frequency of 0.000033.
- **Carrier frequency:** unknown.
- **Sex ratio:** the one patient was male.
- **Consanguinity:** first-cousin parents. Consanguinity is a key enabling factor.

---

## 10. Diagnostics

**Laboratory tests used in the index case (PMID 28008925)**
- Full blood count and lymphocyte subsets (progressive CD3, CD4 and CD8 lymphopenia; high CD19).
- Naive T-cell phenotyping; immunoglobulins and IgG subclasses.
- Lymphocyte proliferation to PHA, Candida, PPD and anti-CD3 (reduced over time).
- TREC and CDR3 spectratyping (normal); vaccine antibody responses (normal).

**Functional and biomarker tests**
- Flow cytometric phospho-STAT assays in whole blood after IFN-γ, IFN-α, IL-2, IL-4, IL-10 and IL-27. A multi-cytokine pattern points to an upstream JAK defect rather than a single receptor.
- Whole-blood IFN-γ/IL-12 axis cytokine assays.
- ISG induction (qPCR) in fibroblasts.
- Western blot of JAK1 phosphorylation.

**Microbiology and imaging**
- Mycobacterial cultures and skin tests; IGRA (negative here).
- Skeletal survey (lytic and sclerotic lesions); MRI and cystoscopy for the bladder tumour.

**Biopsy findings**
- Reactive lymph node; unremarkable bone biopsy.
- Fibrosis with macrophage infiltration and no granulomas.
- High-grade transitional cell carcinoma.

**Genetic testing**
- Diagnosis was made by whole-exome sequencing, NCIT:C101295 (Whole Exome Sequencing), with Sanger confirmation.
- JAK1 should be on IEI and MSMD panels. PanelApp includes JAK1 in its primary immunodeficiency panel.
- CMA, karyotype, FISH, mtDNA and repeat-expansion testing have no role. Karyotype was normal.

**Clinical criteria:** none disease-specific. Diagnosis relies on the MSMD phenotype plus biallelic hypomorphic JAK1 variants with a proven functional defect.

**Differential diagnosis**
- Other AR/AD MSMD defects in IFNGR1, IFNGR2, IL12RB1, IL12B, STAT1, TYK2 and IRF8. These are distinguished by receptor expression and by whether the STAT defect is confined to one cytokine.
- JAK1 gain-of-function syndrome (AD autoinflammation, eosinophilia, atopy; Gruber et al. 2020, PMID 32750333): opposite phenotype.
- Combined immunodeficiencies, given the T lymphopenia.
- Acquired causes: anti-IFN-γ autoantibodies and JAK-inhibitor therapy.

**Screening:** no newborn screening (TREC was normal in this patient). Cascade carrier testing is possible within the family.

---

## 11. Outcome and prognosis

- **Survival:** the only patient died at 23 years of metastatic bladder carcinoma (PMID 28008925).
- **Mycobacterial disease:** controlled with combination antimycobacterials and long-term prophylaxis.
- **Morbidity:** vertebral collapse, fibrotic pulmonary vein occlusion, cardiomyopathy, developmental delay.
- **Prognostic factors and biomarkers:** cannot be established from n=1. Daza-Cajigal 2022 says further work is needed to define *"what levels of residual JAK1 expression and signaling function are required to preserve immune competence against mycobacteria"* (PMID 36159783).

---

## 12. Treatment

What was actually given (PMID 28008925), with verified CHEBI terms:

| Phase | Treatment |
|---|---|
| Childhood | Isoniazid, CHEBI:4877 (ethambutol) and ciprofloxacin, *"as other agents were not tolerated"*; improved over 12 months |
| Age 16 | CHEBI:28077 (rifampicin), ethambutol, CHEBI:3732 (clarithromycin) and ciprofloxacin; improved |
| Prophylaxis | Long-term clarithromycin plus ciprofloxacin, with no recurrence |
| Bladder cancer | Cisplatin and gemcitabine |

- Treatment classes: NCIT:C52588 (Antibacterial Agent) for the antimycobacterial combination.
- **Not given or not reported:** IFN-γ therapy, NCIT:C100089 (Interferon Gamma-1b), and haematopoietic stem cell transplantation, NCIT:C15431 (Hematopoietic Cell Transplantation).
  - Whether IFN-γ would help when the defect sits in the IFN-γ responder pathway is untested. It is plausible in theory for a partial defect, but there is no evidence.
  - HSCT is a theoretical option for MSMD with T-cell involvement, but there are no data for this disorder.
- **Gene, RNA and cell therapy:** none. No clinical trials found.
- **Pharmacogenomic caution:** JAK inhibitors, e.g. CHEBI:66919 (ruxolitinib) and CHEBI:71200 (tofacitinib), mimic this defect and should be avoided in carriers of hypomorphic JAK1 variants (inferred). Tofacitinib RA data:
  - 60 opportunistic infections among 5,671 subjects, with TB the most common, mainly in high-incidence regions.
  - Two pulmonary NTM cases.
  - Winthrop et al., Ann Rheum Dis 2016 ([PMC4893093](https://pmc.ncbi.nlm.nih.gov/articles/PMC4893093/)); PMID not confirmed in this session.

---

## 13. Prevention

- **Primary prevention:** none for the genetic lesion, apart from reproductive options.
- **Genetic counselling** (NCIT:C15240, Genetic Counseling): 25% recurrence risk for carrier couples. Carrier and cascade testing in relatives; prenatal or preimplantation testing is technically possible once the variants are known.
- **Tertiary prevention:** long-term macrolide plus fluoroquinolone prophylaxis prevented recurrence in the index patient. Early cancer surveillance is a reasonable but unvalidated precaution given the early bladder carcinoma.
- **Vaccination:** BCG was tolerated in this patient, but caution with live vaccines is reasonable for MSMD in general. MMR and wild-type herpesviruses were tolerated (PMID 36159783).
- **Iatrogenic analogue:** Daza-Cajigal 2022 recommends *"tuberculin skin testing and an IFN-γ release assay (IGRA) prior to the prescription of JAK1 inhibitors"* (PMID 36159783).

---

## 14. Other species and natural disease

- I found no naturally occurring JAK1-deficiency disease in animals; OMIA was not searched directly.
- The orthologous mouse gene *Jak1* is in NCBITaxon:10090 (Mus musculus). I did not retrieve its NCBI Gene ID.
- **Zoonotic potential:** none for the genetic disease. Environmental mycobacteria are acquired from the environment.

---

## 15. Model organisms

| Model | Findings | How well it recapitulates the disease |
|---|---|---|
| Mouse *Jak1*⁻/⁻ (Rodig et al. 1998, PMID 9590172) | Mice "are runted at birth, fail to nurse, and die perinatally"; no responses to class II cytokine receptors, γc cytokines or gp130 cytokines; 33-fold fewer thymocytes and 40-fold fewer mature B cells | Poor. Complete loss is lethal, so it cannot model partial deficiency or mycobacterial infection. Daza-Cajigal 2022 attributes the lethality to "neurological defects" |
| *Jak1* conditional knockout mouse ([PubMed 27671227](https://pubmed.ncbi.nlm.nih.gov/27671227/)) | Gets around the lethality | Not tested for mycobacterial susceptibility in the sources I retrieved |
| Human JAK1-deficient cell lines U4A/U4C (fibrosarcoma-derived) | Reconstitution with P733L, P832S, kinase-dead and ΔJH2 mutants (PMID 28008925) | Defines the variant-specific signalling defect |
| THP-1 shRNA JAK1 knockdown (about 25–30% residual protein) | Loss of IFN-γ-induced acidification and apoptosis, more BCG and *Salmonella* survival (PMID 36159783) | Good for the myeloid IFN-γ defect. Limitation: lowers protein amount rather than carrying the mutant protein |
| Patient EBV-B cells and dermal fibroblasts | Reduced pSTAT1 and ISGs; antiviral control depends on cell type (PMIDs 28008925, 36159783) | Most faithful, but patient blood is no longer available |

No zebrafish, fly or iPSC models of the patient's variants were found.

---

## Key references

- Eletto D, et al. Biallelic JAK1 mutations in immunodeficient patient with mycobacterial infection. *Nat Commun* 2016;7:13992. PMID 28008925; [PMC5196432](https://pmc.ncbi.nlm.nih.gov/articles/PMC5196432/). Human clinical and in vitro.
- Daza-Cajigal V, et al. Partial human Janus kinase 1 deficiency predominantly impairs responses to interferon gamma and intracellular control of mycobacteria. *Front Immunol* 2022;13:888427. PMID 36159783; [PMC9501714](https://pmc.ncbi.nlm.nih.gov/articles/PMC9501714/). In vitro.
- Rodig SJ, et al. Disruption of the Jak1 gene… *Cell* 1998;93:373–383. PMID 9590172 ([DKNet record](https://dknet.org/literature/pmid:9590172?rpKey=on)). Model organism.
- Gruber CN, et al. Complex autoinflammatory syndrome… JAK1. *Immunity* 2020. PMID 32750333; [PMC7398039](https://pmc.ncbi.nlm.nih.gov/articles/PMC7398039/). Differential diagnosis (gain of function).
- JAK-STAT and IEI review, *J Allergy Clin Immunol* 2024 ([jacionline](https://www.jacionline.org/article/S0091-6749(24)01022-4/fulltext)). PMID not retrieved.
- Winthrop KL, et al. Tuberculosis and other opportunistic infections in tofacitinib-treated RA. [PMC4893093](https://pmc.ncbi.nlm.nih.gov/articles/PMC4893093/). PMID not retrieved.
- Gene and disease resources: [NCBI Gene 3716](https://www.ncbi.nlm.nih.gov/gene/3716), [PanelApp JAK1](https://panelapp.genomicsengland.co.uk/panels/111/gene/JAK1), [NORD/MONDO](https://rarediseases.org/mondo-disease/autosomal-recessive-mendelian-susceptibility-to-mycobacterial-diseases-due-to-partial-jak1-deficiency/), [Global Genes/Orphanet summary](https://globalgenes.org/?p=614878), [MalaCards](https://www.malacards.org/card/mendelian_susceptibility_to_mycobacterial_diseases_due_to_partial_jak1_deficiency).

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 9 |
| Resolved | 9 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 9 |
| On topic | 6 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 60 |
| Resolved | 59 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Terms whose name was checked | 52 |
| Terms named correctly | 49 |
| Terms named as a **different** term | 1 |
| Terms whose name is worth a second look | 2 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `UBERON:0002371` (2 mentions) - the report calls it "bone marrow", "bone marrow, implied by the haematological findings"; UBERON calls it **bone marrow**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0032283` (2 mentions) - the report calls it "Disseminated nontuberculous mycobacterial infection", "Disseminated non-tuberculous mycobacterial infection"; HP calls it **Disseminated non-tuberculous mycobacterial infection**, and lists "Disseminated nontuberculous mycobacterial infection" among its other names
- `GO:0007259` (2 mentions) - the report calls it "receptor signaling pathway via JAK-STAT", "cell surface receptor signaling pathway via JAK-STAT"; GO calls it **cell surface receptor signaling pathway via JAK-STAT**, and lists "receptor signaling pathway via JAK-STAT" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0032283` - called "Disseminated nontuberculous mycobacterial infection", "Disseminated non-tuberculous mycobacterial infection"
- `GO:0007259` - called "receptor signaling pathway via JAK-STAT", "cell surface receptor signaling pathway via JAK-STAT"
- `UBERON:0002371` - called "bone marrow", "bone marrow, implied by the haematological findings"