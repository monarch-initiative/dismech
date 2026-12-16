---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-05T05:57:43.043298'
end_time: '2026-12-05T06:03:28.307654'
duration_seconds: 345.26
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Premature Ovarian Failure 17
  mondo_id: MONDO:0030870
  category: Mendelian
  causal_genes: XRCC2
  omim_id: OMIM:619146
  synonyms: POF17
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
  num_turns: 14
  total_cost_usd: 0.9310041450000001
  session_id: b1275f3e-565b-4a50-aed4-0ba7c295ada9
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 32
  retrieval_calls: 30
  assistant_text_blocks: 4
citation_count: 13
reference_validation:
  total_references: 24
  verified: 24
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 24
  on_topic: 10
  validator_version: 0.8.0
term_validation:
  total_terms: 32
  verified: 29
  not_found: 0
  obsolete: 0
  unverifiable: 3
  confabulation_rate: 0.0
  labels_checked: 5
  labels_matching: 1
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: UBERON:0000995
    reported_labels:
    - Secondary organs:** the uterus
    ontology_label: uterus
  labels_variant: 3
  unresolvable_prefixes:
  - OMIM
  service_unreachable: 1
  obsolescence_unchecked: 2
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Premature Ovarian Failure 17
- **MONDO ID:** MONDO:0030870 (if available)
- **Causal gene(s):** XRCC2
- **OMIM:** OMIM:619146
- **Synonyms:** POF17
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Premature Ovarian Failure 17** covering all of the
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


## Output

Try E-utilities via curl.

Meanwhile, more searches.

## Report

Abstracts could not be reproduced in full. The NCBI pages came back flagged as non-preapproved sources, so I limited quotes to under 125 characters and paraphrased the rest. The efetch URLs below return the full text if you need it.

### 1. esearch (PubMed, XRCC2 AND (ovarian OR azoospermia OR meiotic OR meiosis OR infertility), retmax=80)

Count: 87. Returned: 80. The 7 unreturned hits were not retrieved.

PMIDs, in the order returned:
42793752, 42327150, 42052925, 41526458, 41478437, 41413892, 41196948, 40670332, 40466561, 39420761, 39416194, 39359934, 39153434, 37344587, 37253112, 36099300, 35309086, 34794894, 34539898, 34097201, 34021944, 34003859, 33977503, 33832919, 33613593, 33099839, 32399118, 32393046, 32048394, 32006716, 30712190, 30551670, 30489636, 30319685, 30306255, 30042186, 29928469, 29729110, 29286075, 29255180, 28749098, 28646019, 28486781, 27863412, 27161866, 26898890, 26801223, 26400309, 26354865, 26353782, 26351136, 25918678, 25355640, 25260587, 24621646, 24599673, 24414483, 24139550, 24102485, 24005565, 23716468, 23630330, 23521529, 23300655, 23277402, 19360465, 19179424, 19127255, 18086758, 18036996, 17385316, 17141189, 17114795, 16798872, 16331887, 15924337, 15902993, 15734952, 15686518, 15657438

The search is broad. Several hits do not look XRCC2-specific (for example 29286075, a myelination expression paper, and 32393046, a microRNA review), so these need filtering.

### 2. esummary: PMID, first author, title, journal, year

The esummary response was about 217 KB. I read 0–39,200 and 139,200–178,400 verbatim. The rest came back only as a model-extracted summary, which I could not verify, and parts of that summary contradicted the verbatim text. Verbatim rows are marked V. Rows from the summary are marked S (unverified). Journal names are abbreviated.

| PMID | First author | Title | Journal | Year | Src |
|---|---|---|---|---|---|
| 42793752 | Koç A | MCPH1 and DNA Damage Response Pathway Genes as Candidate Susceptibility Loci in Hereditary Breast Cancer. | Diagnostics (Basel) | 2026 | V |
| 42327150 | Casadei S | Saturation Genome Editing reveals the functional impact of RAD51D and XRCC2 variants. | bioRxiv (preprint) | 2026 | V |
| 42052925 | Zhao S | Maize XRCC2 participates in somatic DNA repair and meiotic crossover formation. | Plant Physiol | 2026 | V |
| 41526458 | Al Assaad M | Whole genome sequencing approach to assess homologous recombination deficiency in a pan-cancer cohort. | Commun Med (Lond) | 2026 | V |
| 41478437 | Sistla HC | Integrated case-control and in silico analysis of DNA double-strand break repair gene variants (RAD51, XRCC2, XRCC3, XRCC4, and LIG4) for ovarian cancer susceptibility. | Gene | 2026 | V |
| 41413892 | Colas I | The RAD51 paralogue HvXRCC2 affects meiosis and recombination in barley. | J Exp Bot | 2026 | V |
| 41196948 | Greenhough LA | Cryo-electron microscopic visualization of RAD51 filament assembly and end-capping by XRCC3-RAD51C-RAD51D-XRCC2. | Science | 2026 | V |
| 40670332 | Rein HL | Comprehensive RAD51C ovarian cancer variant analysis uncouples homologous recombination and replicative functions. | Nat Commun | 2025 | V |
| 40466561 | Paknejad R | The association between XRCC2 and BCORL1 expression with sperm DNA fragmentation index in infertile men candidates undergoing intracytoplasmic sperm injection (ICSI). | Tissue Cell | 2025 | V |
| 39420761 | Emmenecker C | FIGL1 attenuates meiotic interhomolog repair and is counteracted by the RAD51 paralog XRCC2 and the chromosome axis protein ASY1 during meiosis. | New Phytol | 2024 | V |
| 39416194 | Thrasher JG | RAD51 Paralogs and RAD51 Paralog Complexes BCDX2 and CX3 Interact with BRCA2. | bioRxiv (preprint) | 2024 | V |
| 39359934 | Witham M | The role of RAD51 regulators and variants in primary ovarian insufficiency, endometriosis, and polycystic ovary syndrome. | NAR Mol Med | 2024 | V |
| 39153434 | Zhang P | c-Myc-XRCC2-FOS axis promotes the proliferation and the resistance to Doxorubicin of NSCLC. | Biomed Pharmacother | 2024 | V |
| 37344587 | Greenhough LA | Structure and function of the RAD51B-RAD51C-RAD51D-XRCC2 tumour suppressor. | Nature | 2023 | V |
| 25918678 | Pelttari LM | RAD51, XRCC3, and XRCC2 mutation screening in Finnish breast cancer families. | SpringerPlus | 2015 | V |
| 25355640 | Michalska MM | An association between the -41657 C/T polymorphism of X-ray repair cross-complementing 2 (XRCC2) gene and ovarian cancer. | Med Oncol | 2014 | V |
| 25260587 | Charlot F | RAD51B plays an essential role during somatic and meiotic recombination in Physcomitrella. | Nucleic Acids Res | 2014 | V |
| 24621646 | He Y | Impact of XRCC2 Arg188His polymorphism on cancer susceptibility: a meta-analysis. | PLoS One | 2014 | V |
| 24599673 | Shi S | The effect of RAD51 135 G>C and XRCC2 G>A (rs3218536) polymorphisms on ovarian cancer risk among Caucasians: a meta-analysis. | Tumour Biol | 2014 | V |
| 24414483 | Zhang Y | The Arg188His polymorphism in the XRCC2 gene and the risk of cancer. | Tumour Biol | 2014 | V |
| 24139550 | Golmard L | Germline mutation in the RAD51B gene confers predisposition to breast cancer. | BMC Cancer | 2013 | V |
| 24102485 | Wang Y | The Arabidopsis RAD51 paralogs RAD51B, RAD51D and XRCC2 play partially redundant roles in somatic DNA repair and gene regulation. | New Phytol | 2014 | V |
| 24005565 | Takata K | Human DNA helicase HELQ participates in DNA interstrand crosslink tolerance with ATR and RAD51 paralogs. | Nat Commun | 2013 | V |
| 23716468 | Pedersen BS | Copy neutral loss of heterozygosity is more frequent in older ovarian cancer patients. | Genes Chromosomes Cancer | 2013 | V |
| 23630330 | Ji G | Polymorphisms in double-strand breaks repair genes are associated with impaired fertility in Chinese population. | Reproduction | 2013 | V |
| 23521529 | Da Ines O | Effects of XRCC2 and RAD51B mutations on somatic and meiotic recombination in Arabidopsis thaliana. | Plant J | 2013 | V |
| 23300655 | Le Calvez-Kelm F | RAD51 and breast cancer susceptibility: no evidence for rare variant association in the Breast Cancer Family Registry study. | PLoS One | 2012 | V |
| 23277402 | Mohamed FZ | Role of DNA repair and cell cycle control genes in ovarian cancer susceptibility. | Mol Biol Rep | 2013 | V |
| 19360465 | Jakubowska A | BRCA1-associated breast and ovarian cancer risks in Poland: no association with commonly studied polymorphisms. | Breast Cancer Res Treat | 2010 | V |
| 26351136 | Pelttari LM (not verified) | Title not visible in verbatim text. | Fam Cancer | 2016 | partial |

Summary-only rows (S, unverified):

| PMID | First author | Title | Journal | Year |
|---|---|---|---|---|
| 37253112 | Hu C | Functional and Clinical Characterization of Variants of Uncertain Significance Identifies a Hotspot for Inactivating Missense Variants in RAD51C. | Cancer Res | 2023 |
| 36099300 | Prakash R | Homologous recombination-deficient mutation cluster in tumor suppressor RAD51C identified by comprehensive analysis of cancer variants. | PNAS | 2022 |
| 35309086 | Emelyanova M | Platinum-based chemotherapy for pancreatic cancer: impact of mutations in the homologous recombination repair and Fanconi anemia genes. | Ther Adv Med Oncol | 2022 |
| 34794894 | França MM | Genetics of ovarian insufficiency and defects of folliculogenesis. | Best Pract Res Clin Endocrinol Metab | 2022 |
| 34539898 | Liu Y | Significant value of XRCC2 and XRCC9 expression in the prognosis of human ovarian carcinoma. | J Cancer | 2021 |
| 34097201 | Gowtham Kumar G | Association between RAD51, XRCC2 and XRCC3 gene polymorphisms and risk of ovarian cancer: a case control and an in silico study. | Mol Biol Rep | 2021 |
| 34021944 | Toh M | Homologous Recombination Deficiency: Cancer Predispositions and Treatment Implications. | Oncologist | 2021 |
| 34003859 | Hernandez Sanchez-Rebato M | RAD54 is essential for RAD51-mediated repair of meiotic DSB in Arabidopsis. | PLoS Genet | 2021 |
| 33977503 | Daum H | Fanconi Anemia Gene Variants in Patients with Gonadal Dysfunction. | Reprod Sci | 2022 |
| 33832919 | Sullivan MR | Long-term survival of an ovarian cancer patient harboring a RAD51C missense mutation. | Cold Spring Harb Mol Case Stud | 2021 |
| 33613593 | Raz A | Redistribution of Meiotic Crossovers Along Wheat Chromosomes by Virus-Induced Gene Silencing. | Front Plant Sci | 2020 |
| 33099839 | Cavaillé M | Analysis of 11 candidate genes in 849 adult patients with suspected hereditary cancer predisposition. | Genes Chromosomes Cancer | 2021 |
| 32399118 | Yuan C | Analysis of the association between the XRCC2 rs3218536 polymorphism and ovarian cancer risk. | Arch Med Sci | 2020 |
| 32393046 | Tumolo MR | The expression of microRNAs and exposure to environmental contaminants related to human health: a review. | Int J Environ Health Res | 2022 |
| 32048394 | Yang Y | FANCL gene mutations in premature ovarian insufficiency. | Hum Mutat | 2020 |
| 32006716 | Bayer FE | Drosophila Xrcc2 regulates DNA double-strand repair in somatic cells. | DNA Repair | 2020 |
| 30712190 | Smolarz B | Polymorphism of DNA Repair Genes via Homologous Recombination (HR) in Ovarian Cancer. | Pathol Oncol Res | 2019 |
| 30551670 | Sullivan MR | RAD-ical New Insights into RAD51 Regulation. | Genes | 2018 |
| 30319685 | Jiang S | Network Analysis of RAD51 Proteins in Metazoa and the Evolutionary Relationships With Their Archaeal Homologs. | Front Genet | 2018 |
| 30306255 | Bonache S | Multigene panel testing beyond BRCA1/2 in breast/ovarian cancer Spanish families and clinical actionability of findings. | J Cancer Res Clin Oncol | 2018 |
| 29928469 | Maksimenko J | High frequency of pathogenic non-founder germline mutations in BRCA1 and BRCA2 in families with breast and ovarian cancer in a founder population. | Hered Cancer Clin Pract | 2018 |
| 29286075 | Wu X | Genome expression profiling predicts the molecular mechanism of peripheral myelination. | Int J Mol Med | 2018 |
| 29255180 | Golmard L | Contribution of germline deleterious variants in the RAD51 paralogs to breast and ovarian cancers. | Eur J Hum Genet | 2017 |
| 28749098 | Kamali M | Association of XRCC2 rs3218536 Polymorphism with Susceptibility of Breast and Ovarian Cancer: A Systematic Review and Meta-Analysis. | Asian Pac J Cancer Prev | 2017 |
| 28646019 | Rivera B | Functionally Null RAD51D Missense Mutation Associates Strongly with Ovarian Carcinoma. | Cancer Res | 2017 |
| 28486781 | Lolas Hamameh S | Genomic analysis of inherited breast cancer among Palestinian women: Genetic heterogeneity and a founder mutation in TP53. | Int J Cancer | 2017 |
| 27863412 | Zhang W | Associations between XRCC2 rs3218536 and ERCC2 rs13181 polymorphisms and ovarian cancer. | Oncotarget | 2016 |
| 27161866 | Yard BD | RNF138 interacts with RAD51D and is required for DNA interstrand crosslink repair and maintaining chromosome integrity. | DNA Repair | 2016 |
| 26898890 | Caminsky NG | Prioritizing Variants in Complete Hereditary Breast and Ovarian Cancer Genes in Patients Lacking Known BRCA Mutations. | Hum Mutat | 2016 |
| 26801223 | Michalska MM | Association between single nucleotide polymorphisms (SNPs) of XRCC2 and XRCC3 homologous recombination repair genes and ovarian cancer in Polish women. | Exp Mol Pathol | 2016 |
| 26400309 | Zhai M | Arg188His polymorphism in the XRCC2 gene and the risk of ovarian cancer: a meta-analysis. | Genet Mol Res | 2015 |
| 26354865 | Somyajit K | Mammalian RAD51 paralogs protect nascent DNA at stalled forks and mediate replication restart. | Nucleic Acids Res | 2015 |
| 26353782 | Salim H | DKK1 is a potential novel mediator of cisplatin-refractoriness in non-small cell lung cancer cell lines. | BMC Cancer | 2015 |
| 19179424 | Viana-Pereira M | Analysis of microsatellite instability in medulloblastoma. | Neuro-oncology | 2009 |
| 19127255 | Pearce CL | Validating genetic risk associations for ovarian cancer through the international Ovarian Cancer Association Consortium. | Br J Cancer | 2009 |
| 18086758 | Beesley J | Association between single-nucleotide polymorphisms in hormone metabolism and DNA repair genes (title truncated in summary). | Cancer Epidemiol Biomarkers Prev | 2007 |
| 18036996 | Rossi P | Transcriptome analysis of differentiating spermatogonia stimulated with kit ligand. | Gene Expr Patterns | 2008 |
| 17385316 | Sultanova AN | [Cell phenotypes of a mutant in the gene encoding a Rad51 paralog in fission yeast]. | Genetika | 2007 |
| 17141189 | Danoy P | A naturally occurring genetic variant of human XRCC2 (R188H) confers increased resistance to cisplatin-induced DNA damage. | Biochem Biophys Res Commun | 2007 |
| 17114795 | Liu Y | Role of RAD51C and XRCC3 in genetic recombination and DNA repair. | J Biol Chem | 2007 |
| 16798872 | Lin Z | Origins and evolution of the recA/RAD51 gene family: evidence for ancient gene duplication and endosymbiotic gene transfer. | PNAS | 2006 |
| 16331887 | Zeidler M | The Polycomb group protein EZH2 impairs DNA repair in breast epithelial cells. | Neoplasia | 2005 |
| 15924337 | Auranen A | Polymorphisms in DNA repair genes and epithelial ovarian cancer risk. | Int J Cancer | 2005 |
| 15902993 | Kawabata M | Role of recA/RAD51 family proteins in mammals. | Acta Med Okayama | 2005 |
| 15734952 | Webb PM | Double-strand break repair gene polymorphisms and risk of breast or ovarian cancer. | Cancer Epidemiol Biomarkers Prev | 2005 |
| 15686518 | Bleuyard JY | Differing requirements for the Arabidopsis Rad51 paralogs in meiosis and DNA repair. | Plant J | 2005 |
| 15657438 | Hatanaka A | Similar effects of Brca2 truncation and Rad51 paralog deficiency on immunoglobulin V gene diversification (title truncated in summary). | Mol Cell Biol | 2005 |

Records 30489636, 30042186 and 29729110 were also confirmed by efetch (see step 3).

### 3. Abstracts for the XRCC2 POI, azoospermia and mouse-model papers

Efetch URLs read:
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=30489636,29729110&rettype=abstract&retmode=text
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=30042186,39359934,40466561&rettype=abstract&retmode=text

My first efetch call used 29729110 (a rice RAD51 paper) in place of 30042186. I corrected this in the second call.

**(a) PMID 30489636: "XRCC2 mutation causes premature ovarian insufficiency as well as non-obstructive azoospermia in humans." Clin Genet. 2019 Mar;95(3):442-443. DOI: 10.1111/cge.13475.** The fetched record contains no abstract. The authors are Zhang YX et al.

**(b) PMID 30042186: "XRCC2 mutation causes meiotic arrest, azoospermia and infertility." J Med Genet. 2018 Sep;55(9):628-636. DOI: 10.1136/jmedgenet-2017-105145. PMCID: PMC6119352.** Authors are Yang Y et al.
- Method: homozygosity mapping and exome sequencing in a consanguineous family, plus a CRISPR/Cas9 knock-in mouse.
- Findings: a homozygous c.41T>C (p.Leu14Pro) substitution in XRCC2. No recessive XRCC2 mutation in 127 men with non-obstructive azoospermia.
- Mouse model: the abstract states "The homozygotes survived and exhibited meiotic arrest, azoospermia, premature ovarian failure and infertility." This is the only mouse-model XRCC2 paper among the 80 hits.

**(c) PMID 39359934: "The role of RAD51 regulators and variants in primary ovarian insufficiency, endometriosis, and polycystic ovary syndrome." NAR Mol Med. 2024;1(4):ugae010. DOI: 10.1093/narmme/ugae010.** Review.
- Quote: "Variants were discovered in RAD51, and regulators including DMC1, RAD51B, SWS1, SPIDR, XRCC2 and BRCA2 linked with POI."
- It proposes DMC1 and RAD51B as POI biomarkers.

**(d) PMID 40466561: "The association between XRCC2 and BCORL1 expression with sperm DNA fragmentation index in infertile men candidates undergoing intracytoplasmic sperm injection (ICSI)." Tissue Cell. 2025 Oct;96:102982. DOI: 10.1016/j.tice.2025.102982.** Human male infertility, not POI, and expression rather than variants.
- Quote: "lowering of XRCC2 expression raises sperm DNA damage."

Other XRCC2-related hits in the list were not in scope: the plant papers (29729110, 41413892, 39420761, 42052925, 23521529), the cancer-association papers, and the structural papers. No other mouse-model XRCC2 paper appeared in the 80 hits.

**Scope:** This report covers Premature Ovarian Failure 17 (POF17; OMIM #619146; MONDO:0030870). It is caused by biallelic mutation in **XRCC2** (X-ray repair cross complementing 2; OMIM *600375; chromosome 7q36), a RAD51 paralog that works in homologous recombination. A related condition with a different name, Spermatogenic Failure 50 (SPGF50, OMIM #619145), is caused by the same XRCC2 variant.

**About the evidence:**
- The evidence is very thin: one woman from one consanguineous Chinese family. OMIM states that "one such patient has been reported" ([OMIM 619146 mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/619146)).
- Several resources could not be reached in this session: the OMIM full text, MGI, LOVD, the PubMed web pages, and the full text of the 2019 report.
- So the specific details for the patient (hormone values, age at amenorrhoea) were **not retrieved**.
- Wherever a section could not be supported, it says so. Background statements that are not specific to POF17 are labelled as such.

---

## 1. Disease Information

**Overview.** POF17 is an autosomal recessive form of primary ovarian insufficiency (POI). It is caused by a homozygous XRCC2 mutation.
- OMIM's summary describes early loss of menses after first menarche, with small ovaries and a small uterus ([OMIM 619146](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/619146); summary obtained through a search result).
- The defining report is Zhang YX et al., "XRCC2 mutation causes premature ovarian insufficiency as well as non-obstructive azoospermia in humans," *Clin Genet* 2019;95(3):442–443, **PMID 30489636**, DOI 10.1111/cge.13475. This is a letter with no abstract in PubMed.

**Identifiers**

| Resource | ID |
|---|---|
| OMIM (phenotype) | #619146 |
| OMIM (gene) | *600375 (XRCC2) |
| MONDO | MONDO:0030870 (as given in the brief) |
| Disease Ontology | DOID:0080874, "primary ovarian insufficiency 17" ([DO](https://disease-ontology.org/term/DOID:0080874)) |
| MedGen | C5436889 |
| LOVD | disease #05186 ([LOVD](https://databases.lovd.nl/shared/diseases/05186)) |
| ICD-10 (general POI) | E28.3 (primary ovarian failure). No code specific to POF17 |
| ICD-11 (general) | 5A61.0 (primary ovarian failure). No specific code |
| Orphanet | No entry specific to POF17 was found. It falls under the umbrella term for premature ovarian insufficiency |

The ICD-10 and ICD-11 codes are standard classification codes for POI in general and were not retrieved in this session.

**Synonyms:** POF17; premature ovarian failure 17; primary ovarian insufficiency 17; ovarian failure, premature, type 17.

**Source of evidence:** a single family-level case report, aggregated by OMIM, DO and MedGen. No EHR or registry data exist.

---

## 2. Etiology

**Causal factor (genetic, monogenic):**
- Homozygous XRCC2 c.41T>C, p.Leu14Pro (L14P), found by whole-exome sequencing.
- Affected people: a 29-year-old Chinese woman with POF and her 31-year-old brother, who had azoospermia.
- Their unaffected parents, who are first cousins, were both heterozygous ([OMIM 619146 summary of Zhang 2019, PMID 30489636](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/619146)).

**The same variant in a male-infertility family:**
- Yang et al. 2018 (*J Med Genet* 55:628–636, **PMID 30042186**, PMC6119352) first reported p.Leu14Pro in a consanguineous Tujia family from Hunan, China, with two azoospermic brothers.
- The abstract states: *"a 1 bp homozygous substitution (c.41T>C/p.Leu14Pro) on a RAD51 paralogue, namely, XRCC2"*.
- From the retrieved sources, it cannot be confirmed whether the 2019 POI patient belongs to this same pedigree.

**Risk factors**
- *Genetic:* biallelic pathogenic XRCC2 variants, and parental consanguinity (both families were consanguineous).
- A screen of 127 men with non-obstructive azoospermia found *"no XRCC2 recessive mutation"* (PMID 30042186). This suggests that biallelic XRCC2 variants are a rare cause of gonadal failure.
- A 2024 review lists XRCC2 among the RAD51 regulators with variants *"linked with POI"* (Witham et al., *NAR Mol Med* 2024, **PMID 39359934**).
- *Environmental:* no environmental risk factors specific to POF17 have been reported.

**Protective factors:** none reported. No genetic or environmental protective factors are known.

**Gene–environment interactions:** none documented for POF17.
- Inference only: as with other homologous-recombination genes, cells lacking XRCC2 are hypersensitive to γ-irradiation and crosslinking agents (see §6). Gonadotoxic chemotherapy or radiation could in theory worsen ovarian reserve loss in carriers or affected people. This has not been tested.
- In the L14P patient cells, however, chromosome breakage after mitomycin C (MMC) or cisplatin was similar to that of normal cells (PMID 30042186).

---

## 3. Phenotypes

All phenotypes come from one patient, so frequencies cannot be estimated. The patient is described as 1/1 affected.

| Phenotype | Type | Suggested HPO | Onset / course | Source |
|---|---|---|---|---|
| Premature ovarian insufficiency | clinical sign | HP:0008209 Premature ovarian insufficiency | adolescence or young adulthood; permanent | OMIM 619146; PMID 30489636 |
| Secondary amenorrhoea ("early loss of menses after first menarche") | symptom | HP:0000869 Secondary amenorrhea | after menarche | OMIM 619146 |
| Small ovaries | imaging sign | HP:0008724 Hypoplastic ovary (or HP:0000137 Abnormality of the ovary) | – | OMIM 619146 |
| Small uterus | imaging sign | HP:0000013 Hypoplasia of the uterus | – | OMIM 619146 |
| Female infertility | symptom | HP:0008222 Female infertility | adult | inferred from POF |
| Elevated FSH/LH (hypergonadotropic hypogonadism) | laboratory | HP:0000815 Hypergonadotropic hypogonadism | – | expected for POF; patient values **not retrieved** |

The HPO IDs are suggestions and were not individually verified in this session.

**Related phenotype in male relatives (SPGF50):**
- Non-obstructive azoospermia (HP:0011961) with meiotic arrest at zygotene.
- Small testes from about age 10–12, measuring about 9–11 mL in adulthood (PMID 30042186).

**Features that are absent:**
- No somatic, haematological or neurological features have been reported for the L14P variant.
- This contrasts with truncating biallelic XRCC2 variants, which cause Fanconi anaemia complementation group U (FANCU, OMIM 617247). That condition includes microcephaly and intellectual disability (Shamseldin et al. 2012, **PMID 22232082**; Park et al. 2016, **PMID 27208205**).

**Quality-of-life impact:** no data specific to POF17. For POI in general, the main burdens are infertility, the effects of oestrogen deficiency (vasomotor symptoms, bone loss) and psychological distress (general knowledge, not retrieved).

---

## 4. Genetic / Molecular Information

**Gene:**
- XRCC2; HGNC:12829 (from general knowledge, not verified in this session); OMIM *600375; 7q36.1.
- The protein is a RAD51 paralog and part of the BCDX2 complex (RAD51B–RAD51C–RAD51D–XRCC2).
- Cryo-EM work describes BCDX2 as a "tumour suppressor" complex (Greenhough et al., *Nature* 2023, **PMID 37344587**).
- Further cryo-EM work visualised *"RAD51 filament assembly and end-capping by XRCC3-RAD51C-RAD51D-XRCC2"* (Greenhough et al., *Science*, **PMID 41196948**).

**Pathogenic variant**

| Property | Value |
|---|---|
| HGVS | XRCC2 c.41T>C, p.(Leu14Pro); chr7:152357866 T>C (GRCh37) (PMID 30042186) |
| Type | missense. It lies close to the exon 2 splice site |
| Zygosity / origin | homozygous, germline, inherited from heterozygous parents |
| Conservation / in silico | Leu14 is *"highly conserved among different species"*. MutationTaster, PolyPhen-2, PROVEAN and SIFT all predict it damaging (PMID 30042186) |
| Population frequency | Below 1% in gnomAD, ExAC, ESP and 1000G (filter threshold). The exact allele frequency was not retrieved |
| ClinVar / ACMG classification | not retrieved |
| Functional consequence | hypomorphic (partial loss of function) |

**Evidence that L14P is hypomorphic:**
- In the knock-in mouse, about 30% of transcripts skip exon 2, giving the frameshift p.L14Vfs*20. About 70% of transcripts are normally spliced (PMID 30042186).
- Full-length protein was still detectable in patient lymphocytes and testis.
- Patient cells showed normal MMC and cisplatin breakage, which fits a reduced-function allele rather than a null one.

**Allelic spectrum of XRCC2 disorders:**
- Biallelic truncating variant R215X → FANCU (PMID 22232082; PMID 27208205).
- Heterozygous deleterious variants → reported breast cancer susceptibility (contested; e.g. PMID 25918678).
- Biallelic L14P → POF17 and SPGF50.

**Modifier genes, epigenetics, chromosomal abnormalities:** none reported for POF17.

---

## 5. Environmental Information

No environmental, lifestyle or infectious factors have been reported for POF17. It is a monogenic disease, and no infectious agent is involved.

---

## 6. Mechanism / Pathophysiology

**Causal chain** (each step is marked as demonstrated in humans [H], in mice [M], or inferred [Inf])

1. Homozygous XRCC2 c.41T>C (p.Leu14Pro) **leads to** partial mis-splicing (exon 2 skipping, about 30%) and a missense change at a conserved residue in the remaining protein [M; PMID 30042186].
2. This **results in** reduced XRCC2/BCDX2 function in homologous recombination. Mitotic DNA-damage responses are largely preserved, as shown by normal MMC and cisplatin breakage in patient cells [H, in vitro; PMID 30042186]. The step in which BCDX2 helps assemble RAD51 filaments is inferred from structural work [Inf; PMID 37344587, 41196948].
3. Faulty repair of programmed meiotic double-strand breaks (DSBs) and faulty synapsis **lead to** meiotic arrest in prophase I. Spermatocytes arrest at zygotene and pachytene in humans and mice [H, M; PMID 30042186]. The equivalent arrest in oocytes is inferred [Inf].
4. Branch:
   - **4a. Male:** arrested spermatocytes undergo apoptosis (TUNEL-positive) → no sperm → azoospermia (SPGF50) [H, M].
   - **4b. Female:** checkpoint-driven loss of oocytes during fetal or perinatal prophase I and/or speeded-up follicle depletion → reduced follicle pool → ovarian atrophy (small ovaries). In mice, the homozygotes showed *"premature ovarian failure and infertility"* [M; PMID 30042186]. That oocyte loss happens at this exact stage is inferred [Inf].
5. Follicle exhaustion **results in** loss of ovarian oestrogen and inhibin production → raised FSH and LH, secondary amenorrhoea after menarche, and a small uterus from oestrogen deficiency [H; OMIM 619146; hormonal mechanism Inf].
6. This **leads to** infertility and the long-term effects of hypoestrogenism [Inf].

**Details**
- **Pathways:** homologous recombination (KEGG hsa03440) and the Fanconi anaemia pathway (KEGG hsa03460). XRCC2 is classed as an FA gene (PMID 27208205). Meiosis is also involved.
- **Suggested GO terms:**
  - GO:0000724 double-strand break repair via homologous recombination
  - GO:0007131 reciprocal meiotic recombination
  - GO:0007129 homologous chromosome pairing at meiosis
  - GO:0001541 ovarian follicle development
  - GO:0048477 oogenesis
  - GO:0007283 spermatogenesis
  - GO:0000707 meiotic DNA recombinase assembly
- **Cell types (suggested CL terms):** CL:0000023 oocyte; CL:0000655 secondary/primary oocyte; CL:0000501 granulosa cell (secondary loss); CL:0000017 spermatocyte.
- **Protein dysfunction:** hypomorphic loss of function. There is no evidence of gain of function or dominant-negative action, and heterozygous parents are unaffected.
- **Immune, metabolic and epigenetic involvement:** none reported. No autoimmune mechanism is involved.
- **Omics, single-cell and CRISPR screens:** no data specific to POF17. A saturation genome-editing study of XRCC2 variants is available as a 2026 bioRxiv preprint (**PMID 42327150**). It could inform how L14P is classified, but its findings for L14P were not retrieved.

---

## 7. Anatomical Structures Affected

- **Primary organ:** the ovary (UBERON:0000992), affected on both sides.
- **Secondary organs:** the uterus (UBERON:0000995), which is hypoplastic. Bone is a presumed long-term target of oestrogen deficiency (inferred). In males, the testis is affected (UBERON:0000473).
- **Body systems:** reproductive and endocrine.
- **Tissue / cell:** ovarian follicles (UBERON:0001305), oocytes (CL:0000023), granulosa cells (CL:0000501).
- **Subcellular:** nucleus (GO:0005634); meiotic chromosome / synaptonemal complex (GO:0000795, inferred); Rad51B-Rad51C-Rad51D-XRCC2 complex (GO:0033063).
- **Lateralization:** bilateral in humans, as implied by POF.

---

## 8. Temporal Development

- **Onset:** after menarche. The patient had early loss of menses after first menarche and was diagnosed by age 29. The exact age at amenorrhoea was **not retrieved**.
- **Pattern:** insidious and progressive loss of follicles, ending in permanent ovarian failure. This is inferred from POI biology and the mouse data.
- **Stages, remission:** no staging system exists, and spontaneous remission has not been reported.
- **Critical period:** the main window is fertility preservation before follicles are exhausted (oocyte cryopreservation in sisters found presymptomatically). This is inferred, and the developmental loss of oocytes may already be largely complete before birth.

---

## 9. Inheritance and Population

- **Inheritance:** autosomal recessive (OMIM 619146).
- **Penetrance:** appears complete in homozygous females, based on 1/1 patients. Heterozygous carriers are unaffected (both parents).
- **Expressivity:** sex-dependent. The same genotype causes POI in females and azoospermia in males.
- **Anticipation, mosaicism:** not applicable or not reported.
- **Consanguinity:** both reported families are consanguineous (first-cousin parents).
- **Founder effect:** possible within Chinese (Tujia) populations, but this is unproven.
- **Prevalence:** unknown, with one patient worldwide. For context, POI overall affects roughly 1% of women under 40 (general figure, not retrieved in this session).
- **Carrier frequency:** not retrieved.
- **Geography / ethnicity:** China.
- **Sex:** POF17 by definition affects females. The male counterpart is SPGF50.

---

## 10. Diagnostics

**Clinical and laboratory tests (general POI work-up, adapted to POF17):**
- Serum FSH (raised, in the menopausal range on two occasions), LH and estradiol (low), AMH (low or undetectable), and inhibin B.
- Pelvic ultrasound to look for small ovaries, absent follicles and a small uterus.
- Karyotype, to exclude Turner syndrome and X-chromosome rearrangements.
- FMR1 CGG repeat testing (premutation).
- Adrenal and thyroid autoantibodies.

These recommendations are standard POI guidance from general knowledge; no guideline was retrieved this session.

**Genetic testing:**
- Exome sequencing found the causal variant in the index family (PMIDs 30042186, 30489636).
- A POI gene panel or exome that includes XRCC2 and the other HR/FA/meiosis genes is suitable for the work-up.
- Targeted single-variant testing (c.41T>C) suits cascade testing of siblings.
- No CMA, mitochondrial DNA or repeat-expansion testing is relevant to XRCC2 itself, beyond excluding other causes.

**Functional / supporting tests:**
- Mitomycin C or diepoxybutane chromosome breakage testing separates FANCU (truncating variants) from L14P, which gave normal breakage (PMID 30042186).

**Differential diagnosis:**
- Other monogenic POI: FMR1 premutation; BMP15; FIGLA; NOBOX; STAG3; SYCE1; MCM8/MCM9; HFM1; MSH4/5; FANCL/FANCM (*Hum Mutat* 2020, PMID 32048394); BRCA2.
- Turner syndrome.
- Autoimmune oophoritis.
- Iatrogenic POI (chemotherapy or radiotherapy).
- Galactosaemia.
- FANCU (syndromic, with microcephaly and intellectual disability).

**Screening:** no population or newborn screening exists. Cascade carrier testing is possible in families.

**Omics-based diagnostics:** not applicable.

---

## 11. Outcome / Prognosis

- **Survival:** no data. Nothing suggests reduced life expectancy for the L14P genotype. Unlike FANCU, L14P has not been linked to bone marrow failure or cancer.
- **Long-term risks of untreated POI (general, inferred):** osteoporosis, cardiovascular risk, and genitourinary syndrome.
- **Fertility:** with the patient's own oocytes, fertility is presumed absent once ovarian failure is established. Donor-oocyte IVF is the main route to pregnancy (inferred).
- **Prognostic biomarkers:** none specific. AMH and antral follicle count reflect the remaining ovarian reserve.
- **Cancer risk:** inference only. Heterozygous XRCC2 variants have been studied for breast and ovarian cancer risk with mixed results (e.g. PMID 25918678, 29255180). No cancer has been reported in L14P homozygotes.

---

## 12. Treatment

There is no disease-specific therapy. The approaches below are standard POI care from general knowledge, with no POF17-specific trial or guideline retrieved.

| Intervention | Purpose | Suggested NCIT term |
|---|---|---|
| Hormone replacement therapy (estradiol plus progestogen), continued to the usual age of natural menopause | Treat oestrogen deficiency; protect bone and the cardiovascular system; support uterine growth | Hormone Replacement Therapy (NCIT:C15445, unverified) |
| Combined oral contraceptive (alternative) | Hormone replacement | — |
| Donor-oocyte IVF | Fertility | In Vitro Fertilization; Oocyte Donation |
| Oocyte or ovarian-tissue cryopreservation, for presymptomatic homozygous relatives with residual reserve | Fertility preservation | Oocyte Cryopreservation |
| Calcium and vitamin D, bone densitometry | Bone health | — |
| Psychological support and genetic counselling | Supportive care | Genetic Counseling (NCIT:C17044, unverified) |

- **Gene, cell, RNA or targeted therapies:** none.
- **Clinical trials:** no XRCC2-specific trials were identified. ClinicalTrials.gov could not be reached in this session.
- **Pharmacogenomics:** not applicable.
- **Caution (inferred):** because XRCC2 has a role in DNA repair, the theoretical sensitivity to DNA-crosslinking chemotherapy should be kept in mind. L14P cells, however, showed normal cisplatin and MMC responses (PMID 30042186).

---

## 13. Prevention

- **Primary prevention:** not possible beyond reproductive genetic options.
- **Secondary prevention:** cascade testing of sisters of affected people, followed by AMH and FSH monitoring and early fertility preservation (inferred).
- **Genetic counselling:**
  - Each pregnancy of carrier parents has a 25% recurrence risk.
  - The male sibling phenotype (azoospermia) should be part of the discussion.
  - Consanguinity counselling.
  - Preimplantation or prenatal testing is feasible once the familial variant is known.
- **Vaccination, public health and environmental interventions:** not applicable.

---

## 14. Other Species / Natural Disease

- **Naturally occurring disease:** no XRCC2-related infertility was found in OMIA. OMIA was not directly queried.
- **Orthologs:** XRCC2 is conserved across mammals and plants.
  - Mouse: *Xrcc2*. Its NCBI Gene ID was not retrieved.
  - Plants: Arabidopsis (PMID 23521529; PMID 15686518), barley HvXRCC2 *"affects meiosis and recombination"* (PMID 41413892), and maize (PMID 42052925). These show that XRCC2's role in meiotic recombination is conserved across evolution.
  - Drosophila: Xrcc2 regulates somatic DSB repair (PMID 32006716).
- **Zoonotic potential:** not applicable.

---

## 15. Model Organisms

**1. Xrcc2 c.41T>C (p.Leu14Pro) knock-in mouse** (CRISPR/Cas9, C57BL/6; Yang et al. 2018, PMID 30042186)
- Homozygotes are viable, born at Mendelian ratios, and have normal body weight.
- Abstract: *"The homozygotes survived and exhibited meiotic arrest, azoospermia, premature ovarian failure and infertility."*
- **Males:** *"100% of homozygotes were infertile"*.
  - Testis weight at 90 days post partum (dpp) was about 27–38 mg, versus about 97–105 mg in wild type.
  - Spermatocytes arrest at zygotene and pachytene, with more apoptosis.
  - No sperm was seen from 7 to 180 dpp.
- **Females:** the abstract confirms premature ovarian failure and infertility.
  - Detailed figures were obtained only through a model-extracted summary of the full text and are **unverified**:
    - about 47% of homozygous females were infertile, with atrophic ovaries lacking follicles at 90 dpp
    - the rest had smaller litters
    - follicle-containing ovaries fell with age (about 50% at 90 dpp, about 20% at 180 dpp)
  - If these figures are accurate, they point to incomplete and progressive penetrance in female mice.
- **Recapitulation:** good for gonadal failure in both sexes. The model reproduces the exon-2 mis-splicing mechanism.
- **Limitations:** the female phenotype appears variable. Meiotic marker data for oocytes (SYCP3, γH2AX, RAD51/DMC1, MLH1) were not retrieved.

**2. Xrcc2-null mouse** (Deans et al. 2000, *EMBO J* 19:6675, **PMID 11118202**)
- Embryonic lethal from mid-gestation, with neurogenesis defects.
- Embryonic cells show *"genetic instability, revealed by a high level of chromosomal aberrations, and were sensitive to γ-rays"*.
- This shows that complete loss is incompatible with life, which explains why only hypomorphic alleles cause the isolated gonadal phenotype.

**3. Cellular models**
- Patient lymphocytes (L14P; PMID 30042186).
- FANCU patient fibroblasts complemented with wild-type XRCC2 (PMID 27208205).

**Resources:** MGI (OMIM:619146 page, not reachable this session), IMPC, MMRRC.

---

## Key References (retrieved PMIDs)
- **30489636**: Zhang YX et al. *Clin Genet* 2019;95:442–443. XRCC2 mutation causes POI and NOA (defining report for POF17).
- **30042186**: Yang Y et al. *J Med Genet* 2018;55:628–636 (PMC6119352). XRCC2 p.Leu14Pro; knock-in mouse.
- **11118202**: Deans B et al. *EMBO J* 2000. Xrcc2-null mouse.
- **22232082**: Shamseldin HE et al. *J Med Genet* 2012. XRCC2 R215X, novel Fanconi group.
- **27208205**: Park JY et al. *J Med Genet* 2016. XRCC2 is a Fanconi anaemia gene (FANCU).
- **39359934**: Witham M et al. *NAR Mol Med* 2024. RAD51 regulators in POI.
- **37344587**, **41196948**: Greenhough LA et al. BCDX2 structure and function.
- **42327150**: Casadei S et al. bioRxiv preprint (2026). Saturation genome editing of RAD51D and XRCC2.

**Sources:**
- [OMIM #619146 (mirror)](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/619146)
- [OMIM #619145 (mirror)](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/16b4b23030b9c25e5a647a69ebd82dc9aecccaad/www.ncbi.nlm.nih.gov/omim/619145)
- [OMIM *600375](https://https.ncbi.nlm.nih.gov/omim/600375)
- [OMIM #617247 FANCU (mirror)](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/617247)
- [Yang 2018 (PMC6119352)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6119352/)
- [Disease Ontology DOID:0080874](https://disease-ontology.org/term/DOID:0080874)
- [LOVD disease 05186](https://databases.lovd.nl/shared/diseases/05186)
- [MGI OMIM:619146](https://www.informatics.jax.org/disease/OMIM:619146)
- [Deans 2000 (PMC305908)](https://pmc.ncbi.nlm.nih.gov/articles/PMC305908)
- [Park 2016, J Med Genet](https://jmg.bmj.com/content/jmedgenet/53/10/672.full.pdf)
- [WES in POI (PMID 35066699)](https://pubmed.ncbi.nlm.nih.gov/35066699/)
- NCBI E-utilities (esearch/esummary/efetch) for PMIDs 30489636, 30042186, 39359934, 11118202, 22232082, 27208205

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 24 |
| Resolved | 24 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 24 |
| On topic | 10 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 32 |
| Resolved | 29 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 3 |
| Terms whose name was checked | 5 |
| Terms named correctly | 1 |
| Terms named as a **different** term | 1 |
| Terms whose name is worth a second look | 3 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `UBERON:0000995` (1 mention) - the report calls it "Secondary organs:** the uterus"; UBERON calls it **uterus**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `UBERON:0000992` (1 mention) - the report calls it "Primary organ:** the ovary"; UBERON calls it **ovary**, and lists "animal ovary" among its other names
- `UBERON:0001305` (1 mention) - the report calls it "Tissue / cell:** ovarian follicles"; UBERON calls it **ovarian follicle**
- `GO:0005634` (1 mention) - the report calls it "Subcellular:** nucleus"; GO calls it **nucleus**, and lists "cell nucleus" among its other names

### Terms the ontology service could not be reached for

1 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `MONDO:0030870` (2 mentions)

### Terms whose obsolescence could not be checked

2 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `HP:0000869` (1 mention)
- `HP:0008724` (1 mention)

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`.