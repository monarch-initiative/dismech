---
provider: claude_code
model: claude-haiku-5-5, claude-sonnet-5
cached: false
start_time: '2026-12-15T22:34:51.701064'
end_time: '2026-12-15T22:41:56.781770'
duration_seconds: 425.08
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Ververi-Brady Syndrome 2
  mondo_id: MONDO:0980726
  category: Mendelian
  causal_genes: SEPHS1
  omim_id: OMIM:621325
  synonyms: VEBRAS2; VBS2; SEPHS1-related neurodevelopmental disorder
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
  - claude-sonnet-5
  web_search_requests: 24
  num_turns: 39
  total_cost_usd: 1.28323111
  session_id: d0b3ac6d-540c-4f68-aa58-b9e6aa955c27
  stop_reason: end_turn
  permission_denials: 6
  denied_tools:
  - Bash
  - Read
  tool_calls: 81
  retrieval_calls: 75
  assistant_text_blocks: 2
citation_count: 2
reference_validation:
  total_references: 6
  verified: 5
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.167
  quotes_checked: 4
  quotes_valid: 0
  quotes_unsupported: 4
  unsupported_quote_references:
  - PMID:38531365
  relevance_assessed: 5
  on_topic: 2
  unresolved_references:
  - DOI:10.3390/ijms222111647
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 32
  verified: 29
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 21
  labels_matching: 17
  labels_mismatched: 3
  mislabelled_terms:
  - term_id: HP:0000824
    reported_labels:
    - Growth hormone deficiency
    ontology_label: Decreased response to growth hormone stimulation test
  - term_id: CL:0000540
    reported_labels:
    - neuron, as the broader lineage
    - Tissue/cell level:** Neurons
    ontology_label: neuron
  - term_id: UBERON:0000955
    reported_labels:
    - Localization/UBERON terms:** Brain
    ontology_label: brain
  labels_variant: 1
  not_configured: 2
  not_configured_terms:
  - OMIM:621325
  - ORPHA:580940
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Ververi-Brady Syndrome 2
- **MONDO ID:** MONDO:0980726 (if available)
- **Causal gene(s):** SEPHS1
- **OMIM:** OMIM:621325
- **Synonyms:** VEBRAS2; VBS2; SEPHS1-related neurodevelopmental disorder
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Ververi-Brady Syndrome 2** covering all of the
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

I'll research this disease directly using web search and fetch tools, prioritizing primary literature and authoritative databases. Let me start by loading the necessary tools and searching for key sources.

# Ververi-Brady Syndrome 2 (SEPHS1-Related Neurodevelopmental Disorder) — Research Report

**Causal gene confirmed: SEPHS1.** Ververi-Brady syndrome 2 (VERBRAS2, OMIM #621325) is caused by heterozygous, almost always de novo, missense variants in **SEPHS1** (selenophosphate synthetase 1; HGNC:19685, NCBI Gene ID 22929, chromosome 10p13, Ensembl ENSG00000086475) [MalaCards VERBRAS2](https://www.malacards.org/card/ververi_brady_syndrome_2); [Mullegama et al. 2024, PMID 38531365](https://pubmed.ncbi.nlm.nih.gov/38531365/). This is **not** the same disorder as the original "Ververi-Brady syndrome" (now retrospectively VERBRAS1, OMIM #617982), which is caused by **QRICH1** — the shared eponym makes these two genetically distinct disorders easy to confuse, and this report addresses only the SEPHS1-linked disorder (VERBRAS2) per the MONDO:0980726/OMIM:621325/SEPHS1 identifiers given. The disease was defined by a single primary genetics paper in 2024; almost everything known about it traces back to that report and the OMIM entry derived from it.

---

## 1. Disease Information

**Overview:** VERBRAS2 is an ultra-rare, autosomal dominant neurodevelopmental syndrome first delineated in 2024, characterized by developmental delay/intellectual disability, poor growth and feeding problems, hypotonia, and dysmorphic facial features, with variable involvement of other organ systems (endocrine, respiratory, cardiac, GI) [PMID 38531365]. As of the most recent OMIM/MalaCards curation (cited as "last curated August 2025" in MalaCards), only **nine patients from eight families** have been reported in the literature [MalaCards VERBRAS2](https://www.malacards.org/card/ververi_brady_syndrome_2).

**Key identifiers:**
- OMIM: #621325 (VERBRAS2) — distinguish from #617982 (VERBRAS1, QRICH1)
- MONDO: MONDO:0980726 (as supplied; the pre-split parent term MONDO:0060707 covers "Ververi-Brady syndrome" broadly, which per search results is being split into subtype terms for VERBRAS1/QRICH1 and VERBRAS2/SEPHS1)
- Gene: SEPHS1, HGNC:19685, NCBI Gene 22929, Ensembl ENSG00000086475
- No distinct Orphanet or ICD-10/ICD-11 code for VERBRAS2 specifically was found in available searches; the only Orphanet number located (ORPHA:580940) and MedGen CUI (1647785) in search results are tied to the combined/parent "Ververi-Brady syndrome" concept rather than confirmed as VERBRAS2-specific — this should be verified directly against a current MONDO/Orphanet release before use.
- No dedicated GeneReviews chapter was found for SEPHS1/VERBRAS2 in these searches.

**Synonyms:** VEBRAS2, VBS2, SEPHS1-related neurodevelopmental disorder (per task); OMIM/MalaCards use "Ververi-Brady Syndrome 2 (VERBRAS2)."

**Evidence source type:** All clinical information derives from a single aggregated case-series publication of individual patients identified through clinical exome sequencing at genetics centers in the US and Canada (not a large registry or EHR-derived cohort) — this is primary literature of pooled individual-patient data, not population/registry-level aggregation [PMID 38531365].

---

## 2. Etiology

**Disease Causal Factors:** Entirely genetic/Mendelian. All reported cases result from heterozygous missense variants in exon 9 of SEPHS1, located in or near the region encoding the AIR-synthase-related, C-terminal domain of the protein [PMID 38531365]. No environmental, infectious, or other mechanistic causes have been reported — this is a monogenic disorder.

**Risk Factors:**
- *Genetic:* All disease-causing variants identified to date cluster at two codons in exon 9 — Arg371 (p.Arg371Trp, p.Arg371Gln, p.Arg371Gly; 8 of 9 patients) and Trp352 (p.Trp352Gly; 1 patient) — a striking mutational "hotspot" pattern [PMID 38531365]. There is no known susceptibility-locus or polygenic risk-factor literature for this specific disorder (it is caused by rare de novo variants, not common variation).
- *Environmental:* None reported for the Mendelian disease itself. (Separately, common SEPHS1 polymorphisms have been examined for association with selenium levels and inflammatory bowel disease risk in population genetics, discussed under Section 5 below — this is unrelated to VERBRAS2 and should not be conflated with it.)

**Protective Factors:** None identified in the literature for this disorder; no protective variants or environmental protective factors have been reported for VERBRAS2 specifically.

**Gene-Environment Interactions:** Not studied for VERBRAS2. The cellular/functional work on the causal variants was performed in standard culture conditions with and without induced oxidative stress (tert-butyl hydroperoxide, tBHP) in neuroblastoma cells, showing the variant effect on redox handling is stress-dependent — but this is a cell-biology experiment, not a human gene-environment epidemiological finding [PMID 38531365].

---

## 3. Phenotypes

The founding publication reports no formalized HPO annotation table in the fetched portion of the text, so phenotype frequencies below are drawn directly from the paper's narrative counts (denominators in parentheses; one of 9 individuals died at 2 days of age and is excluded from several denominators, giving n=8 for many features) [PMID 38531365]:

| Phenotype | Frequency / detail | Suggested HPO term |
|---|---|---|
| Developmental delay | 8/8 (100%) of survivors; "the most consistent feature observed in our cohort" | HP:0001263 (Global developmental delay) |
| Intellectual disability (known or suspected) | 5/8 | HP:0001249 (Intellectual disability) |
| Hypotonia / muscle weakness | "all but one affected individual" | HP:0001252 (Hypotonia) |
| Poor growth (height *and* weight) | 5/9 | HP:0004322 (Short stature) |
| Feeding difficulties | 6/9 (4 with poor growth + 2 of typical size); tube feeding required in 3 | HP:0011968 (Feeding difficulties) |
| Dysmorphic facial features | 7/9 ("multiple facial dysmorphisms"; specifics in a supplementary table not retrieved) | HP:0001999 (Abnormal facial shape — carries the synonym "dysmorphic facial features") |
| ADHD | 2/9 | HP:0007018 (Attention deficit hyperactivity disorder) |
| Obsessive-compulsive disorder | 1/9 | *(no HPO term looked up)* |
| Seizures (petit mal) | 1/9 | HP:0001250 (Seizure) |
| Brain MRI abnormality | 0/5 studied had a major malformation | *(not applicable — negative finding)* |
| Growth hormone deficiency | 2/9 | HP:0000824 (Growth hormone deficiency) |
| Congenital hypocalcemia | 2/9 (sibling pair) | *(not looked up)* |
| Hashimoto's thyroiditis | 1/9 | *(not looked up)* |
| Obstructive sleep apnea | 3/9 | HP:0002870 (Obstructive sleep apnea) |
| Laryngomalacia | 2/9 | HP:0001601 (Laryngomalacia) |
| Recurrent pneumonia / asthma | 2/9 each | *(not looked up)* |
| Constipation | 3/9 | *(not looked up)* |
| Anorectal malformation | 1/9 | *(not looked up)* |
| Myopia | 2/9; strabismus, astigmatism, ptosis, congenital entropion each in 1 | HP:0000486 (Strabismus) |
| Cardiac/vascular anomaly | 3/9 (aberrant right subclavian artery in 1; persistent pulmonary hypertension of the newborn in sibling pair) | *(PPHN term not looked up)* |

**Age of onset:** Infancy/early childhood (congenital in some — e.g., PPHN, hypocalcemia, anorectal malformation were present at birth) [MalaCards VERBRAS2].
**Severity/progression:** Described as "variable" by OMIM/MalaCards; the paper notes "remarkably strong clinical overlap" despite phenotypic variability, but no formal severity scale or staging exists. One individual died neonatally (day 2) from PPHN — whether this reflects the SEPHS1 variant, a co-occurring secondary genetic finding (see Section 4), or both is not resolved in the paper.
**Quality of life impact:** Not formally assessed (no EQ-5D/SF-36/disease-specific QOL data found); impact is clinically inferred from the need for tube feeding (3/9), special education/developmental support (implied by developmental delay and ID), and chronic medical management (endocrine, respiratory, GI).

---

## 4. Genetic/Molecular Information

**Causal gene:** SEPHS1 (HGNC:19685, NCBI Gene 22929, OMIM gene entry not separately retrieved in this session). Transcript reference: NM_012247.4 [PMID 38531365].

**Pathogenic variants (all heterozygous missense, all ACMG "Pathogenic"):**

| Individual(s) | cDNA (NM_012247.4) | Protein | Inheritance | ACMG criteria applied | gnomAD AC |
|---|---|---|---|---|---|
| 1, 2 | c.1111C>T | p.Arg371Trp | De novo | PM2, PP3 | 0 |
| 3 | c.1111C>T | p.Arg371Trp | Unknown (parental testing unavailable) | PM2, PP3 | 0 |
| 4, 5, 6 | c.1112G>A | p.Arg371Gln | De novo | PS2, PM2, BP4 | 0 |
| 7, 8 (siblings) | c.1111C>G | p.Arg371Gly | De novo (both sibs — suggests possible parental germline mosaicism) | PS2, PM2, PP3 | 0 |
| 9 | c.1054T>G | p.Trp352Gly | De novo | PS2, PM2, PS3, PP3 | 0 |

[PMID 38531365] "Here, we report nine individuals from eight families with developmental delay, growth and feeding problems, hypotonia, and dysmorphic features, all with heterozygous missense variants in SEPHS1." "Eight of these individuals had a recurrent variant at amino acid position 371 of SEPHS1 (p.Arg371Trp, p.Arg371Gln, and p.Arg371Gly); seven of these variants were known to be de novo."

- **Variant type/class:** All missense; none are nonsense, frameshift, splice-site, or structural. All fall within exon 9.
- **Allele frequency:** All four variants are absent from gnomAD (allele count = 0) [PMID 38531365]. A secondary aggregator (GeneBe) lists p.Arg371Trp in ClinVar as VariationID 1343383, Pathogenic, submitted by GeneDx with criteria PM2/PP3, 1-star "criteria provided, single submitter" — consistent with but not identical to the primary paper's own submission numbers (ClinVar SCV002103293.1 for Arg371Trp, SCV002103294.2 for Arg371Gly, SCV002103295.1 for Arg371Gln, SCV002103296.1 for Trp352Gly, per the paper).
- **Somatic vs. germline:** All germline (de novo or of unknown/suspected germline mosaic origin); no somatic cases reported.
- **In silico predictions:** PROVEAN scores −3.75 (Arg371Trp), −1.15 (Arg371Gln), −3.65 (Arg371Gly), −10.49 (Trp352Gly), all against a deleteriousness cutoff of 2.5 [PMID 38531365].
- **Gene constraint:** The paper reports a missense Z-score of 3.24 and pLI of 0.98, "suggest[ing] haploinsufficiency is a possible mechanism" even though functional data point toward gain-of-function (see Section 6) [PMID 38531365]. A secondary tool (GeneBe) separately reports a gnomAD-derived LoF observed/expected ratio of 0.06 for SEPHS1, consistent with strong loss-of-function constraint — this is a secondary-source figure and was not independently verified against the gnomAD browser directly (gnomAD web access failed during this research session).
- **Conservation:** Trp352 and Arg371 are "highly conserved from human to frog" [PMID 38531365].
- **Modifier genes:** None established. In several individuals, additional variants of uncertain significance in unrelated genes were found incidentally (not modifiers, but potential confounders): a de novo SRCAP nonsense VUS (p.Ser1278*) in individual 7 (the neonatal death); a heteroplasmic MT-TL2 variant and heterozygous RAPSN VUS in individual 9; a chr13q14.1 copy-number gain VUS in individual 3; a maternally inherited chr3p25.3 gain VUS in individual 6.
- **Epigenetic information / Chromosomal abnormalities:** None reported for SEPHS1/VERBRAS2 itself; the disorder is caused by point missense variants, not structural or epigenetic lesions. (Separately, see Section 5 regarding the unrelated 10p contiguous-deletion/HDR-syndrome region, which lies near but should not be conflated with SEPHS1.)

---

## 5. Environmental Information

No environmental, lifestyle, or infectious causal factors are established for VERBRAS2 — it is a fully genetic, de novo Mendelian disorder. One tangential, non-causal point surfaced in searches: common SEPHS1 polymorphisms (rs17529609, rs7901303) have been examined in unrelated association studies for selenium status and Crohn's disease risk, but a 2008 BMC Genomics study reported a "lack of association between SEPHS1 polymorphisms and autoimmune inflammatory diseases, including Crohn's disease and ulcerative colitis" — these studies concern common variation and inflammatory bowel disease, are unrelated to the rare de novo missense variants that cause VERBRAS2, and should not be presented as risk/protective factors for this syndrome.

---

## 6. Mechanism / Pathophysiology

**Causal chain (synthesized from Mullegama et al. 2024 and supporting model-organism literature; steps 4–6 are explicitly inferred/analogical rather than directly demonstrated in humans):**

1. A de novo (or germline-mosaic) heterozygous missense variant arises in exon 9 of SEPHS1, affecting the C-terminal "AIR synthase-related protein" domain — most often at Arg371 (solvent-exposed, away from the dimer interface and active site) or at Trp352 (buried in a hydrophobic pocket) [PMID 38531365].
2. **Branch A (Trp352Gly):** This substitution causes local structural distortion of the C-terminal domain, lowering the enzyme's thermal stability by ~10 °C (Tycho NT.6 assay) and altering protease sensitivity, i.e., leads to partial protein misfolding/destabilization, while the protein remains dimeric [PMID 38531365].
   **Branch B (Arg371Trp/Gln/Gly):** These substitutions do *not* measurably destabilize folding or oligomeric state (protein remains an ~85 kDa dimer by native PAGE/SEC-MALS); the authors infer (not directly demonstrated) that they instead alter protein–protein interactions of SEPHS1 with cellular redox-regulating partners, since Arg371 sits away from catalytic and dimerization surfaces [PMID 38531365].
3. Both branches converge on altered enzymatic behavior: in an ATPase activity assay, p.Arg371Trp shows a hypomorphic ~30% ATP consumption versus ~50–60% for wild-type and the other three variants — this leads to abnormal biochemical output from the variant enzyme [PMID 38531365].
4. This abnormal enzyme activity/altered protein interaction leads to dysregulated cellular redox (ROS) homeostasis: under basal conditions there is no difference from wild-type, but under induced oxidative stress (tBHP), cells expressing Trp352Gly, Arg371Gly, or Arg371Trp show *reduced* ROS accumulation relative to wild-type (Arg371Trp strongest effect; Arg371Gln only marginal) — demonstrated in SH-SY5Y neuroblastoma cells by CellROX/flow cytometry [PMID 38531365].
5. This altered redox state is accompanied by transcriptional upregulation of antioxidant/selenoprotein genes GPX1, GPX4, MSRB1, SELENOW, SOD3, and TXNRD1 (but not GSTA4, GSTO1, PRDX1, or SELENOT), leading to a cellular antioxidant-adapted state [PMID 38531365].
6. This redox/transcriptional adaptation leads to enhanced cell proliferation (alamarBlue assay in SH-SY5Y cells: Trp352Gly, Arg371Gly, and Arg371Trp increase proliferation, strongest for Arg371Trp; Arg371Gln ≈ wild-type) — the authors conclude: "our findings provided evidence that the identified SEPHS1 variants enhance cell proliferation by modulating ROS homeostasis," and propose the variants "most likely act through a gain-of-function mechanism" [PMID 38531365].
7. **Inferred, not directly demonstrated in this study:** dysregulated redox signaling and proliferation during embryonic/postnatal development is proposed to disrupt normal neurodevelopmental, growth, and craniofacial morphogenesis programs, producing the clinical phenotype of developmental delay/intellectual disability, hypotonia, poor growth/feeding, and dysmorphic facial features. This step draws analogically on complete *Sephs1* loss-of-function data in mice and flies (below), even though the human disease variants are heterozygous missense and proposed to act via gain-of-function rather than loss-of-function — the authors themselves flag the gene's high constraint scores (missense Z=3.24, pLI=0.98) as also compatible with haploinsufficiency, so the precise dominant mechanism in vivo in humans remains unresolved.

**Supporting model-organism mechanistic data (not from human tissue, cited to show plausibility of redox-dysregulation mechanism):**
- Complete *Sephs1* knockout in mice is embryonic lethal: "Sephs1 knockout mice embryos showed gradual increases in reactive oxygen species (ROS) resulting in growth retardation, structural brain abnormalities, and disrupted cardiac development" [PMID 38531365, citing prior mouse work]. A dedicated follow-up study (Bang et al., *Int J Mol Sci* 2021;22(21):11647, PMCID PMC8583877, DOI 10.3390/ijms222111647) found embryos show size differences from wild-type beginning at E7.5, delayed head-fold formation, altered coagulation and retinoic acid signaling pathways, DNA damage/apoptosis markers appearing only by E9.5, and complete resorption by E14.5.
- In mouse 2H11 endothelial cells, *Sephs1* knockout causes constitutive oxidative stress via increased xanthine oxidase and NADPH oxidase activity and decreased SOD1/SOD3, impairing nitric oxide signaling and endothelial function ("Constitutive Oxidative Stress by SEPHS1 Deficiency Induces Endothelial Cell Dysfunction," *Int J Mol Sci* 2021, PMCID PMC8584027).
- In *Drosophila*, a null mutation in the SEPHS1 ortholog *selD/sps1* (allele *selD^ptuf*) impairs selenoprotein biosynthesis, causes a ROS burst, and triggers caspase-dependent apoptosis via the Dmp53/Reaper pathway, with larval lethality rescuable by overexpression of the apoptosis inhibitor DIAP1 (Morey, Corominas & Serras, *J Cell Sci* 2003;116(22):4597–4604, DOI 10.1242/jcs.00783).

**Molecular pathway context:** SEPHS1 is paralogous to SEPHS2. "SEPHS2 catalyzes SeP [selenophosphate] synthesis" from selenide and ATP, feeding into selenocysteine (Sec) biosynthesis via SEPSECS; SEPHS1 lacks the catalytic selenocysteine/cysteine residue present in SEPHS2 and "does not directly participate in generating SeP" [PMID 38531365]. SEPHS1's precise independent biochemical activity remains incompletely defined; a 2022 review ("SEPHS1: Its Evolution, Function and Roles in Development and Diseases," PMCID PMC9648052) concludes SEPHS1 likely lost ancestral selenophosphate-synthesis activity while retaining or gaining another function, persisting even in species lacking SEPHS2/the full Sec machinery, consistent with a role in redox regulation distinct from canonical selenocysteine synthesis.

**Relevant GO terms (looked up via EBI OLS):**
- GO:0016260 (L-selenocysteine biosynthetic process) — pathway context, though SEPHS1 itself does not perform the terminal catalytic step
- GO:0006979 (response to oxidative stress)
- GO:0072593 (reactive oxygen species metabolic process)
- GO:0008283 (cell population proliferation)

**Cell types/tissues implicated:** SH-SY5Y neuronal/neuroblastoma cells (functional assays) — CL:0000540 (neuron, as the broader lineage); mouse 2H11 endothelial cells; SEPHS1 "is highly expressed in hepatocytes [CL:0000182] and thyroid glandular cells [CL:0002258]" per the primary paper [PMID 38531365].

**Anatomical/subcellular localization:** Not detailed in the retrieved text beyond tissue expression (liver UBERON:0002107, thyroid gland UBERON:0002046, brain UBERON:0000955 implicated via phenotype). No GO Cellular Component term was retrieved for SEPHS1 subcellular localization in this session.

**Chemical entities:** CHEBI:16144 (selenophosphate), CHEBI:9093 (selenocysteine; the stereospecific CHEBI:16633, L-selenocysteine, also exists), CHEBI:26523 (reactive oxygen species), CHEBI:16240 (hydrogen peroxide).

---

## 7. Anatomical Structures Affected

- **Organ level:** Primary — central nervous system (developmental delay/ID, hypotonia, seizures); growth/metabolic (poor growth, feeding difficulties); craniofacial structures (dysmorphism). Secondary/variable — endocrine (thyroid, parathyroid, pituitary/GH axis), respiratory (upper airway/laryngomalacia, OSA, recurrent pneumonia, asthma), cardiovascular (aberrant subclavian artery, PPHN), gastrointestinal (constipation, anorectal malformation), ophthalmologic (myopia, strabismus, ptosis).
- **Tissue/cell level:** Neurons (CL:0000540), hepatocytes (CL:0000182), and thyroid follicular cells (CL:0002258) are specifically noted as having high SEPHS1 expression [PMID 38531365]; functional disease modeling used SH-SY5Y neuronal-lineage cells.
- **Subcellular level:** Not characterized in the retrieved literature for this disorder specifically.
- **Localization/UBERON terms:** Brain (UBERON:0000955), liver (UBERON:0002107), thyroid gland (UBERON:0002046). No lateralization pattern is described — findings reported (e.g., aberrant right subclavian artery) are generally sporadic/non-bilateral anatomic variants rather than a syndromic laterality defect.

---

## 8. Temporal Development

- **Onset:** Infancy to early childhood, per MalaCards/OMIM characterization ("onset in infancy or early childhood") [MalaCards VERBRAS2]; several features are congenital (PPHN, hypocalcemia, anorectal malformation).
- **Progression:** Described qualitatively as "variable." No staged natural-history model exists given the small number of reported cases and short literature history (single primary report, 2024).
- **Course:** The cohort's age range spans 2 days to 16 years at last evaluation, implying the condition is chronic/lifelong for survivors, with developmental delay persisting through adolescence in at least one individual (age 16) [PMID 38531365]. No remission has been reported.
- **Critical periods:** Not established; by analogy to the mouse model, the proposed redox-dysregulation mechanism is most active during early embryonic/gastrulation stages (E6.5–E9.5 in mice), but this has not been shown to apply directly to human developmental timing.

---

## 9. Inheritance and Population

- **Epidemiology:** No population prevalence or incidence estimate exists; this is an ultra-rare disorder with only 9 reported individuals from 8 families as of the single founding publication/subsequent OMIM-MalaCards curation [MalaCards VERBRAS2]. No registry, SEER, or GBD data exist.
- **Inheritance pattern:** Autosomal dominant, with de novo origin in the large majority of cases (confirmed de novo in 7 of 9 individuals; parental testing unavailable for one; the sibling pair sharing the same variant suggests possible parental germline mosaicism rather than simple independent de novo events) [PMID 38531365; MalaCards VERBRAS2].
- **Penetrance/expressivity:** Not formally calculated given the small, all-de-novo cohort; expressivity is described as variable (OMIM/MalaCards characterize it as "a variable neurodevelopmental condition"). No instance of parent-to-child transmission has been reported, so true penetrance in a transmitting parent cannot yet be assessed.
- **Genetic anticipation:** Not applicable/not reported (not a repeat-expansion disorder).
- **Germline mosaicism:** Suspected in one family (the affected sibling pair, both carrying the identical de novo p.Arg371Gly variant) [PMID 38531365].
- **Founder effects / consanguinity / carrier frequency:** None reported; consistent with a disorder driven entirely by independent de novo mutation rather than inherited transmission or population founder variants.
- **Population demographics:** Patients were ascertained through clinical genetics centers in the United States and Canada; no specific ethnic or geographic enrichment has been reported. Sex distribution in the reported cohort: 5 females, 4 males [PMID 38531365]. No broader sex-ratio inference can be drawn from 9 cases.

---

## 10. Diagnostics

- **Clinical tests:** No disease-specific biomarker or lab test exists. Reported laboratory findings in affected individuals were incidental to their broader workup (e.g., elevated vitamin B6 in one individual, Hashimoto's thyroiditis labs in another) rather than diagnostic markers of VERBRAS2 itself [PMID 38531365].
- **Imaging:** Brain MRI was performed in 5/9 individuals; none showed a major structural malformation [PMID 38531365]. Echocardiography was performed in several; findings included one aberrant right subclavian artery and PPHN in the sibling pair, with normal echocardiograms in three individuals.
- **Genetic testing:** All reported cases were identified via clinical exome sequencing (ES) at diagnostic laboratories (GeneDx for 7/9 individuals; a pediatric academic center for one; the Care4Rare Canada consortium via GeneMatcher-based matchmaking for one) [PMID 38531365]. There is no SEPHS1-specific single-gene test, targeted panel, or GTR-listed assay identified in this research; given the disorder's recent delineation (2024) and small case count, whole-exome or whole-genome sequencing (not a single-gene or small panel test) is the de facto diagnostic approach, interpreted with ACMG/AMP variant-classification criteria as used in the primary report (PM2, PP3, PS2, BP4, PS3 were applied across the reported variants).
- **Clinical criteria:** No published formal diagnostic criteria (e.g., a consensus clinical scoring system) exist yet for VERBRAS2 — diagnosis currently rests on identification of a qualifying heterozygous SEPHS1 exon 9 missense variant (most often at Arg371 or Trp352) in an individual with compatible developmental, growth, and dysmorphic features.
- **Differential diagnosis:** Must be distinguished from VERBRAS1 (OMIM #617982, QRICH1-related), which despite the shared "Ververi-Brady syndrome" name arises from a different gene; per KEGG's description of the QRICH1-linked disorder, that condition features "mild developmental delay, mildly impaired intellectual development and speech delay, and mild dysmorphic facial features," with HPO-coded features including scoliosis, microcephaly, wide mouth, bulbous nose, upslanted palpebral fissures, and autism spectrum disorder — overlapping developmental-delay/dysmorphism themes but a genetically unrelated and separately molecularly confirmed condition. Broader differential diagnosis would include other syndromic causes of developmental delay with hypotonia, growth failure, and dysmorphism (not specifically enumerated in the retrieved literature).
- **Screening:** No newborn, carrier, or prenatal screening program exists for this ultra-rare, essentially always-de-novo disorder.

---

## 11. Outcome/Prognosis

- **Survival/mortality:** One of nine reported individuals died at 2 days of age from persistent pulmonary hypertension of the newborn; this individual also carried a de novo SRCAP nonsense variant of uncertain significance, so causal attribution to the SEPHS1 variant alone is not established [PMID 38531365]. No formal survival statistics (5-/10-year survival) exist given the tiny cohort.
- **Morbidity/function:** Developmental delay and, in roughly five of eight survivors, intellectual disability, represent the dominant functional morbidity; hypotonia affecting nearly all survivors likely contributes to motor and feeding morbidity (tube feeding required in 3/9). No formal disability or QOL instrument data (ICF, PROMIS, SF-36, EQ-5D) were found.
- **Complications:** Documented complications/comorbidities include growth hormone deficiency, congenital hypocalcemia, Hashimoto's thyroiditis, obstructive sleep apnea, laryngomalacia, recurrent pneumonia, asthma, anorectal malformation, and structural cardiovascular anomalies (see Section 3 table).
- **Prognostic factors:** None formally established; the paper notes strong clinical overlap across the recurrent Arg371 variants, while the single Trp352Gly case is the only one shown to directly destabilize the SEPHS1 protein — whether this distinguishes prognosis is not addressed.

---

## 12. Treatment

No disease-specific pharmacological, gene, cell, or targeted therapy exists for VERBRAS2 — this is expected for a condition delineated only in 2024 from 9 patients. The primary publication states that "suggestions for clinical care based on the medical and developmental histories of our cohort can be found in the supplemental note," but that supplemental material could not be retrieved in this research session, so its specific recommendations cannot be quoted here. Based on the reported phenotype spectrum, management described in the cohort was entirely supportive/symptomatic and organ-system-specific (e.g., tube feeding for feeding difficulties/failure to thrive, growth hormone replacement where GH deficiency was diagnosed, standard management of OSA/laryngomalacia, and routine endocrine/cardiac surveillance) rather than being part of a published, disease-specific treatment algorithm — this inference is based on the clinical features reported, not on an explicit treatment-outcomes study, and should be flagged as such in any knowledge-base entry. No ClinicalTrials.gov interventional trials, NCIT-coded intervention terms, pharmacogenomic data, or FAERS adverse-event data specific to SEPHS1/VERBRAS2 were found in this research.

---

## 13. Prevention

No primary, secondary, or tertiary prevention strategy exists, because the disorder arises from de novo mutation with no identified environmental trigger and (with one possible exception of suspected germline mosaicism in one family) no established recurrence-risk-informing inheritance pattern. Standard de novo-dominant genetic counseling principles (low empiric recurrence risk for future pregnancies, but not zero, given the demonstrated possibility of parental germline mosaicism in at least one reported family) would apply, though no condition-specific counseling guideline was found in the literature retrieved. No newborn screening, carrier screening, or prenatal testing program exists or would be expected to exist for such an ultra-rare, non-carrier-based, de novo dominant condition.

---

## 14. Other Species / Natural Disease

No naturally occurring SEPHS1-related disease has been reported in non-human species (companion animals, livestock, or wildlife) in any source retrieved — no OMIA entry was identified. All non-human data come from engineered laboratory models (see Section 15), not spontaneous/natural disease. SEPHS1 has an evolutionarily conserved ortholog in Drosophila melanogaster (selD/sps1) and in mouse (Sephs1); no zebrafish Sephs1 mutant studies were found in this search.

---

## 15. Model Organisms

| Model | Type | Key phenotype | Citation |
|---|---|---|---|
| Mouse, *Sephs1*−/− (systemic knockout) | Genetic, germline knockout | Embryonic lethal; underdeveloped embryos from E7.5, delayed head-fold formation, abnormal organ morphogenesis, DNA damage/apoptosis markers by E9.5, complete resorption by E14.5; altered coagulation and retinoic acid signaling pathways | Bang et al., *Int J Mol Sci* 2021;22(21):11647, PMCID PMC8583877, DOI 10.3390/ijms222111647 |
| Mouse 2H11 endothelial cell line, *Sephs1* knockout | Cellular/in vitro genetic model | Constitutive superoxide accumulation via increased xanthine oxidase/NADPH oxidase activity and decreased SOD1/SOD3; impaired NO signaling and endothelial dysfunction | *Int J Mol Sci* 2021, PMCID PMC8584027 |
| Mouse F9 embryonal carcinoma cells, SPS1 loss | Cellular/in vitro | Hydrogen peroxide accumulation; reversed by overexpression of GLRX1 | Cited within PMID 38531365's discussion (primary source not independently retrieved) |
| *Drosophila melanogaster*, *selD/sps1* null (*selD^ptuf* allele) | Invertebrate genetic knockout | Impaired selenoprotein biosynthesis, ROS burst, caspase-dependent apoptosis via Dmp53/Reaper pathway, larval (third-instar) lethality; rescued by DIAP1 overexpression; also dominantly suppresses Ras/MAPK eye/wing phenotypes (earlier Morey et al. 2001 work) | Morey, Corominas & Serras, *J Cell Sci* 2003;116(22):4597–4604, DOI 10.1242/jcs.00783 |
| Human SH-SY5Y neuroblastoma cells transfected with patient variants | Cellular, patient-variant overexpression | Increased proliferation and blunted stress-induced ROS accumulation for Trp352Gly, Arg371Gly, Arg371Trp (not Arg371Gln); upregulation of GPX1, GPX4, MSRB1, SELENOW, SOD3, TXNRD1 | PMID 38531365 (primary disease paper itself) |

**Model limitations:** All animal/cellular models to date represent complete loss-of-function (knockout) of Sephs1/selD, whereas the human VERBRAS2 variants are heterozygous missense changes that the primary paper interprets as probable gain-of-function — meaning no existing animal model directly recapitulates the proposed disease mechanism, and the mouse/fly phenotypes (embryonic/larval lethality from oxidative stress) are cited only as supportive evidence that SEPHS1 loss generally dysregulates ROS homeostasis during development, not as a validated disease model of VERBRAS2 itself. No knock-in mouse or other model carrying a patient-specific variant (e.g., p.Arg371Trp) has been reported.

---

## Summary of Key Uncertainties and Gaps

- **MONDO:0980726** could not be independently confirmed as the live, current identifier for VERBRAS2 in this session (search results point to an active MONDO proposal to split the parent term MONDO:0060707 into VERBRAS1/VERBRAS2 subtypes, but I could not verify the final assigned ID); it is used here per the task's instruction, not independently verified.
- The OMIM entry (omim.org/entry/621325) could not be directly fetched (HTTP 403) in this session; all OMIM-sourced content here is via secondary aggregators (MalaCards, GeneCards) that cite OMIM, not the primary OMIM text itself.
- gnomAD, UniProt, NCBI Gene, and ClinVar web pages could not be directly fetched (proxy/bot-check failures); gene constraint and variant data are instead drawn from the primary AJHG paper itself and from the secondary tool GeneBe, which should be cross-checked against gnomAD/ClinVar directly before being entered into a production knowledge base.
- The paper's supplemental materials (Table S1 detailed dysmorphology list, Figure S2, and the clinical-care supplemental note) were not retrieved, leaving gaps in granular facial-dysmorphism descriptors and specific clinical-management recommendations.
- PMIDs for the two model-organism papers (Bang et al. 2021 mouse study; Morey et al. 2003 Drosophila study) could not be confirmed with certainty from available sources; they are cited here by PMCID/DOI instead.
- No Orphanet number, ICD-10/ICD-11 code, or GeneReviews chapter specific to VERBRAS2 was located.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 6 |
| Resolved | 5 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 4 |
| Quoted claims found in source | 0 |
| Quoted claims **not** found in source | 4 |
| References weighed for topical relevance | 5 |
| On topic | 2 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.3390/ijms222111647` (2 mentions) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:38531365` *(abstract only)*: "highly conserved from human to frog"
  - closest text in source: "Our study supports the hypothesis that SEPHS1 plays a critical role during human development and provides a basis for further investigation into the molecular mechanisms employed by SEPHS1"
- `PMID:38531365` *(abstract only)*: "most likely act through a gain-of-function mechanism"
  - closest text in source: "Structural modeling and biochemical assays were used to understand the effect of these variants on SEPHS1 function"
- `PMID:38531365` *(abstract only)*: "Sephs1 knockout mice embryos showed gradual increases in reactive oxygen species (ROS) resulting in growth retardation, structural brain abnormalities, and disrupted cardiac development"
  - closest text in source: "In neuronal SH-SY5Y cells, we assessed the impact of SEPHS1 variants on cell proliferation and ROS production and investigated the mRNA expression levels of genes encoding stress-related selenoproteins"
- `PMID:38531365` *(abstract only)*: "does not directly participate in generating SeP"
  - Text part not found as substring: 'does not directly participate in generating SeP' (note: only abstract available for PMID:38531365, full text may contain this excerpt)

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 32 |
| Resolved | 29 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 21 |
| Terms named correctly | 17 |
| Terms named as a **different** term | 3 |
| Terms whose name is worth a second look | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `HP:0000824` (1 mention) - the report calls it "Growth hormone deficiency"; HP calls it **Decreased response to growth hormone stimulation test**
- `CL:0000540` (2 mentions) - the report calls it "neuron, as the broader lineage", "Tissue/cell level:** Neurons"; CL calls it **neuron**
- `UBERON:0000955` (2 mentions) - the report calls it "Localization/UBERON terms:** Brain"; UBERON calls it **brain**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0001999` (1 mention) - the report calls it "Abnormal facial shape — carries the synonym "dysmorphic facial features"; HP calls it **Abnormal facial shape**, and lists "Dysmorphic facial features" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `CL:0000540` - called "neuron, as the broader lineage", "Tissue/cell level:** Neurons"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:621325` (1 mention)
- `ORPHA:580940` (1 mention)