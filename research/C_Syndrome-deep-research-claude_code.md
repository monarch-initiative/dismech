---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-03T14:54:27.391025'
end_time: '2026-12-03T14:57:30.603905'
duration_seconds: 183.21
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: C Syndrome
  mondo_id: MONDO:0008893
  category: Mendelian
  causal_genes: CD96
  omim_id: OMIM:211750
  synonyms: OTCS; Opitz C trigonocephaly; Opitz trigonocephaly C syndrome; Opitz trigonocephaly
    syndrome; trigonocephaly C syndrome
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
  num_turns: 14
  total_cost_usd: 0.7359097100000002
  session_id: f3f8971c-7e6e-4312-9f25-922581e16c14
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 22
  retrieval_calls: 20
  assistant_text_blocks: 4
citation_count: 13
reference_validation:
  total_references: 20
  verified: 20
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 13
  quotes_valid: 13
  relevance_assessed: 20
  on_topic: 11
  validator_version: 0.8.0
term_validation:
  total_terms: 36
  verified: 33
  not_found: 0
  obsolete: 0
  unverifiable: 3
  confabulation_rate: 0.0
  labels_checked: 9
  labels_matching: 3
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0008893
    reported_labels:
    - MONDO
    ontology_label: C syndrome
  labels_variant: 5
  unresolvable_prefixes:
  - OMIM
  - ORPHA
  - MGI
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** C Syndrome
- **MONDO ID:** MONDO:0008893 (if available)
- **Causal gene(s):** CD96
- **OMIM:** OMIM:211750
- **Synonyms:** OTCS; Opitz C trigonocephaly; Opitz trigonocephaly C syndrome; Opitz trigonocephaly syndrome; trigonocephaly C syndrome
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **C Syndrome** covering all of the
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

Let me try PubMed E-utilities directly.

**Abstracts (efetch):** The efetch call succeeded (HTTP 200, text/plain). This fills the abstract gaps from my earlier report for 17847009, 28281571 and 17162528. The source is marked non-preapproved, so I've kept every quote under 125 characters and paraphrased the rest instead of reproducing full abstracts.

**The PMC full text (PMC2227933) was not read.** The page returned HTTP 200 with a "Checking your browser - reCAPTCHA" challenge (176 characters) instead of the article. This is a permanent block for this fetch, so retrying would fail the same way. I did not try other URLs for the same article. As a result, I have nothing on the clinical features of the two patients, breakpoint details, embryonic CD96 expression, the adhesion/growth/T280M localization assays, or inheritance and screening beyond what the abstract says.

**Records (PMID, citation, key points):**

1. **17847009**, Kaname T et al., Am J Hum Genet 2007 Oct;81(4):835-41.
   - Quote: "the TACTILE gene for CD96 ... was disrupted at the 3q13.3 breakpoint" (in a C syndrome patient with t(3;18)(q13.13;q12.1)).
   - Screening: nine karyotypically normal patients with C or C-like syndrome. One had a missense mutation, 839C→T (T280M), in exon 6, and it was "not found among 420 unaffected Japanese individuals."
   - Function: "Cells with mutated CD96 protein (T280M) lost adhesion and growth activities in vitro."

2. **28281571**, Urreizti R et al., Sci Rep 2017;7:44138.
   - Quote: "revealed a de novo nonsense mutation, p.Q638*, in the MAGEL2 gene" (19-year-old girl, P7).
   - Quote: "We sequenced MAGEL2 in nine additional OTCS patients and no mutations were found."
   - Also: "Different patterns of inheritance and genetic heterogeneity are known in this syndrome."

3. **17162528**, Opitz JM et al., Fetal Pediatr Pathol 2006 Jul-Aug;25(4):211-31.
   - Quote: "suggest that the CS is a heterogeneous genetic disorder, predominantly sporadic."
   - Also mentions "familial cases (at times with consanguinity)" and possible autosomal dominant mutations with germinal mosaicism, or an autosomal recessive genocopy.

4. **26768331**, Urreizti R et al., Am J Med Genet A 2016;170A(1):24-31.
   - Cohort of 11 (including 2 sibs; 10 with OTCS, 1 with BOS).
   - Quote: "in 10 of 11, the disease (OTCS or BOS) cannot be explained by small changes in CD96 or ASXL1."
   - The one BOS case had a de novo ASXL1 mutation (c.2100dupT).

5. **27874174**, Peña-Padilla C et al., Clin Genet 2017;91(4):640-646.
   - Infant with OTCS and ciliopathy features. Compound heterozygous IFT140 variants, one inherited from each parent.
   - Quote: "We provide the first description of an OTCS phenotype that appears to result from IFT140 mutations."

6. **29330474**, Urreizti R et al., Sci Rep 2018;8:694.
   - Quote: "a de novo splicing mutation in FOXP1 in a patient, initially diagnosed as C syndrome."
   - Mutation c.1428 + 1 G > A causes exon 16 skipping and a frameshift.

7. **16835930**, Chinen Y et al., Am J Med Genet A 2006;140(15):1655-7.
   - Quote: "a de novo balanced reciprocal translocation t(3;18)(q13.13q12.1)" in a boy.
   - Quote: "His phenotype is a mild form with mild developmental delay and no severe visceral anomalies."

8. **10405439**, Bohring A et al., Am J Med Genet 1999;85(5):438-46.
   - Quote: "We report on four unrelated cases of an Opitz trigonocephaly (C)-like syndrome."
   - Also reviews two similar published cases.

9. **21689463**, Travan L et al., J Med Case Rep 2011;5:222.
   - Quote: "OTCS is associated with a high mortality rate."
   - Single case: a Caucasian male baby who died at five months during craniofacial surgery.

10. **24658051**, Chan CJ et al., Nat Immunol 2014;15(5):431-8. Not in your original list, but included in the efetch call.
    - Quote: "CD96 competed with CD226 for CD155 binding and limited NK cell function by direct inhibition."
    - Cd96(-/-) mice showed hyperinflammatory LPS responses.

**URLs read:** https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=17847009,28281571,17162528,26768331,27874174,29330474,16835930,10405439,21689463,24658051&rettype=abstract&retmode=text

**URL that failed:** https://pmc.ncbi.nlm.nih.gov/articles/PMC2227933/ (HTTP 200 with reCAPTCHA challenge; not retried).

Gathering sources now. I have the main CD96 and C syndrome papers; next I'm checking the related ASXL1 work, the published mortality data, and CD96 gene and protein details before writing the report.

# C Syndrome (Opitz Trigonocephaly C Syndrome, OTCS): Research Report

**MONDO:0008893 · OMIM #211750 · Causal gene in scope: *CD96* (HGNC symbol CD96; NCBI Gene 10225; UniProt P40200)**

**How I scoped this report.** C syndrome is a congenital malformation syndrome: trigonocephaly, unusual facial features, variable psychomotor disability, loose skin, joint and limb anomalies, and anomalies of internal organs. The *CD96* gene (also called TACTILE) is the only gene linked to OTCS in OMIM and KEGG. That link rests on two patients from one 2007 study (Kaname et al., PMID 17847009). Since then, most tested OTCS patients have had normal *CD96*, and other genes have been proposed for individual patients. I follow the identifiers given (MONDO:0008893, OMIM:211750, *CD96*) and record the heterogeneity in the text.

**Limits of what I retrieved.**
- I read PubMed abstracts through NCBI E-utilities. I read KEGG H01008 directly.
- The PubMed article pages and the PMC full text of Kaname et al. 2007 were blocked by browser checks. Details that need the full text are marked as not retrieved.
- Several abstract quotes below are shortened fragments, because the fetch tool limited quote length.
- I did not access OMIM, Orphanet, ClinVar, gnomAD, ClinGen, MGI or HPO directly. HPO, GO, CL, UBERON and NCIT IDs are suggested terms from standard ontology use. They were not checked against the ontology browsers in this session, so check them before you load them.

---

## 1. Disease Information

**Overview**
- KEGG H01008 describes C syndrome as "characterized by trigonocephaly and associated anomalies (unusual facies, psychomotor retardation, redundant skin, joint and limb abnormalities, visceral anomalies)" and attributes it to *CD96* mutations ([KEGG H01008](https://www.kegg.jp/entry/H01008)).
- Urreizti et al. 2017 describe OTCS as "a rare genetic disorder characterized by craniofacial anomalies, variable intellectual and psychomotor disability, and variable cardiac defects with a high mortality rate" (PMID 28281571).
- Opitz et al. 2006 call it "a rare multiple congenital anomalies/mental retardation syndrome" that is "beginning to attract attention because of its developmental and causal complexity" (PMID 17162528).

**Identifiers**

| Resource | ID | Source |
|---|---|---|
| OMIM | #211750 | given; KEGG |
| MONDO | MONDO:0008893 | given |
| Orphanet | ORPHA:1308 | search result citing an Orphanet mirror; Orphanet page not opened |
| ICD-11 | LD24.GY, under LD24 "Syndromes with skeletal anomalies as a major feature" | [KEGG](https://www.kegg.jp/entry/H01008) |
| MeSH | C537418 (Supplementary Concept) | [KEGG](https://www.kegg.jp/entry/H01008) |
| UMLS / GTR | C0796095 | [GTR](https://ncbi.nlm.nih.gov/gtr/conditions/C0796095) |
| KEGG Disease | H01008 | KEGG |

**Synonyms:** C syndrome; OTCS; Opitz C trigonocephaly; Opitz trigonocephaly C syndrome; Opitz trigonocephaly syndrome; trigonocephaly C syndrome; C-trigonocephaly syndrome.

**Related but separate entity.** "C-like syndrome", now Bohring-Opitz syndrome (BOS, OMIM #605039), is caused by *ASXL1*. Bohring et al. 1999 asked whether it was the "Severe end of Opitz trigonocephaly (C) syndrome or new syndrome?" (PMID 10405439). Hoischen et al. 2011 then found de novo *ASXL1* nonsense mutations in 7 of 13 people with a BOS phenotype ([Nat Genet 43:729](https://www.nature.com/articles/ng.868); PMID 21706002).

**Type of evidence:** almost all of it is aggregated case reports and small case series, about 60 reported cases since 1969 (PMID 28281571 and the citing literature). There are no EHR or registry cohorts.

---

## 2. Etiology

**Causal factors (genetic, and heterogeneous)**

*CD96*. Kaname et al. 2007 (PMID 17847009) reported two findings:
- In a patient with a de novo balanced t(3;18)(q13.13;q12.1), "the TACTILE gene for CD96 ... was disrupted at the 3q13.3 breakpoint". The patient was first described by Chinen et al. 2006 (PMID 16835930).
- Of nine karyotypically normal patients with C or C-like syndrome who were screened, one had a de novo missense variant, c.839C>T (p.Thr280Met), in exon 6. It was "not found among 420 unaffected Japanese individuals."

Other genes proposed for patients who carried an OTCS diagnosis (genocopies or misdiagnoses):
- **MAGEL2** (Schaaf-Yang syndrome gene). "a de novo nonsense mutation, p.Q638*, in the MAGEL2 gene" in a 19-year-old woman. "We sequenced MAGEL2 in nine additional OTCS patients and no mutations were found" (PMID 28281571).
- **IFT140** (ciliopathy gene). Compound heterozygous variants in an infant with OTCS and ciliopathy features: "We provide the first description of an OTCS phenotype that appears to result from IFT140 mutations" (PMID 27874174).
- **FOXP1.** "a de novo splicing mutation in FOXP1 in a patient, initially diagnosed as C syndrome", c.1428+1G>A, which causes exon 16 skipping and a frameshift (PMID 29330474).
- **Screening study.** *CD96* and *ASXL1* were screened in 11 patients: "in 10 of 11, the disease (OTCS or BOS) cannot be explained by small changes in CD96 or ASXL1". The eleventh had BOS with *ASXL1* c.2100dupT (PMID 26768331).
- **Overall view.** Opitz et al. 2006: "the CS is a heterogeneous genetic disorder, predominantly sporadic" (PMID 17162528). Urreizti 2017: "Different patterns of inheritance and genetic heterogeneity are known in this syndrome" (PMID 28281571).

**Risk factors**
- Genetic: de novo heterozygous *CD96* disruption, and the other genes above.
- Family history and consanguinity: Opitz 2006 notes "familial cases (at times with consanguinity)", consistent with autosomal recessive genocopies, or with autosomal dominant mutations plus germline mosaicism (PMID 17162528).
- No environmental risk factors have been reported.

**Protective factors and gene–environment interactions:** none reported. No GWAS, CTD or GxE data exist for this condition.

---

## 3. Phenotypes

Frequencies for the *CD96*-specific subtype cannot be estimated (n = 2). The features below are pooled across the clinical OTCS diagnosis.

| Phenotype | Suggested HPO | Onset | Notes / source |
|---|---|---|---|
| Trigonocephaly (premature fusion of the metopic suture) | HP:0000243; HP:0011330 | Congenital | Defining feature (KEGG; PMID 28281571) |
| Facial dysmorphism (unusual facies) | HP:0001999 | Congenital | KEGG |
| Intellectual disability / psychomotor delay, variable severity | HP:0001249; HP:0001263 | Infancy | Variable; the CD96 translocation patient had a "mild form with mild developmental delay" (PMID 16835930) |
| Redundant / loose skin | HP:0001582 | Congenital | KEGG |
| Joint abnormalities | HP:0001367 | Congenital | KEGG |
| Limb abnormalities | HP:0040064 | Congenital | KEGG; terminal transverse limb defects in one case report (PMID 3830973) |
| Congenital heart defects, variable | HP:0001627 | Congenital | PMID 28281571 |
| Visceral anomalies | HP:0002242 (abnormality of the intestine), plus organ-specific terms | Congenital | KEGG; renal and hepatic (Caroli) associations reported (PMID 10719681) |
| Hypotonia | HP:0001252 | Neonatal | From the OMIM summary as quoted in search results |
| Hearing loss | HP:0000365 | Childhood | Single case report (PMID 14651551) |
| Retinitis pigmentosa, kidney failure | HP:0000510; HP:0003774 | — | Single report (PMID 10719681) |
| Early death | HP:0003811 (neonatal death); HP:0001522 | Infancy | "high mortality rate" (PMID 21689463, 28281571) |

**Severity and course.** Severity ranges widely, from a mild form to a lethal one (PMID 16835930, 17162528). The malformations are congenital and static. Developmental disability persists.

**Quality of life.** No EQ-5D, SF-36 or other validated QoL data were found.

---

## 4. Genetic and Molecular Information

**Gene: *CD96*.** Chromosome 3q13.13–q13.2; UniProt P40200 ([NCBI Gene 10225](https://www.ncbi.nlm.nih.gov/gene/10225)).
- The protein is a type I transmembrane glycoprotein of the immunoglobulin superfamily (IgSF), also called TACTILE.
- Its ligand is CD155 (PVR), bound through the V-like D1 domain ([review PMC5966540](https://pmc.ncbi.nlm.nih.gov/articles/PMC5966540)).
- KEGG pathway: hsa04517, IgSF CAM signaling.

**Variants reported**

| Variant | Type | Origin | Evidence |
|---|---|---|---|
| t(3;18)(q13.13;q12.1) disrupting *CD96* | Balanced translocation, a structural variant. Secondary sources say the break is in exon 5 and probably causes loss of expression; I could not confirm this in the full text. | De novo, germline | PMID 16835930, 17847009 |
| c.839C>T p.(Thr280Met), exon 6 | Missense | De novo, germline, heterozygous | PMID 17847009; absent from 420 Japanese controls |

**Classification and frequency.**
- I did not retrieve ClinVar or ClinGen classifications. I found no ClinGen gene–disease validity curation; with only two patients, any curation would likely rate the evidence as limited.
- gnomAD allele frequency for p.Thr280Met was not retrieved.

**Functional consequence.** "Cells with mutated CD96 protein (T280M) lost adhesion and growth activities in vitro" (PMID 17847009). The authors propose loss of function, or possibly a dominant-negative effect, with heterozygous dominant action. Search summaries of OMIM's text say heterozygosity without copy-number change "is consistent with an autosomal dominant condition."

**Modifier genes and epigenetics:** none reported.

**Chromosomal abnormalities:** besides the t(3;18), the clinical OTCS diagnosis has been given to people with various chromosomal rearrangements; I did not retrieve the specific DECIPHER cases.

---

## 5. Environmental Information

No environmental, lifestyle or infectious factors have been implicated. Not applicable.

---

## 6. Mechanism / Pathophysiology

**Causal chain (for the *CD96* form). Most of it is inferred, as marked.**

1. A heterogeneous de novo germline *CD96* lesion (translocation disruption or p.Thr280Met) **leads to** loss of functional CD96 from one allele (demonstrated genetically, PMID 17847009).
2. Loss of CD96 function **results in** a defect in cell–cell adhesion and in cell growth. Shown in vitro: T280M cells "lost adhesion and growth activities" (PMID 17847009).
3. The adhesion and growth defect in embryonic tissues that express CD96 **is proposed to lead to** abnormal craniofacial and other organ development. This is inferred: the abstract says "CD96 mutations may cause a form of the C syndrome by interfering with cell adhesion and growth" (PMID 17847009). The embryonic expression data are in the full text, which I could not retrieve.
4. Abnormal development **results in** premature metopic suture fusion (trigonocephaly), facial dysmorphism, and limb, joint, skin, cardiac and visceral malformations, along with neurodevelopmental impairment. This step is inferred; no animal model reproduces it.

Branch, for other genotypes given an OTCS diagnosis: MAGEL2 truncation (ubiquitin-ligase and endosomal recycling regulation), IFT140 loss (primary cilia defect, a ciliopathy), and FOXP1 haploinsufficiency (transcriptional regulation). Each converges on an overlapping phenotype (PMID 28281571, 27874174, 29330474).

**Immune biology of CD96, and why it doesn't explain OTCS.**
- In immune cells, CD96 competes with CD226 (DNAM-1) for CD155. Chan et al. 2014: "CD96 competed with CD226 for CD155 binding and limited NK cell function by direct inhibition" (PMID 24658051).
- No immunodeficiency has been described in OTCS. The immune role of CD96 has not been linked to the malformations.

**Suggested GO terms:** cell adhesion (GO:0007155); cell-cell adhesion (GO:0098609); regulation of cell population proliferation (GO:0042127); natural killer cell mediated cytotoxicity (GO:0042267). Cellular component: plasma membrane (GO:0005886); cell surface (GO:0009986).

**Suggested CL terms:** natural killer cell (CL:0000623) and T cell (CL:0000084), the main sites of CD96 expression; cranial neural crest cell (CL:0000008), inferred.

**Omics, single-cell and CRISPR data:** none disease-specific.

---

## 7. Anatomical Structures Affected

**Organ level.** Primary sites are the skull (metopic suture, UBERON:0003685) and face (UBERON:0001456). Also involved: brain / CNS (UBERON:0000955), heart (UBERON:0000948), limbs (UBERON:0002101), joints (UBERON:0000982) and skin (UBERON:0002097). Kidney and liver are involved occasionally (PMID 10719681).

**Body systems:** craniofacial / skeletal, nervous, cardiovascular, integumentary, and sometimes renal and hepatobiliary.

**Cell level:** see the CL terms in Section 6.

**Subcellular:** plasma membrane / cell surface. CD96 is a type I membrane protein.

**Lateralization:** trigonocephaly is a midline defect. Other anomalies are usually bilateral or symmetric, but no systematic data exist.

---

## 8. Temporal Development

- **Onset:** congenital or prenatal (Orphanet mirror: antenatal or neonatal).
- **Course:** static malformations with lifelong developmental disability. No staging system exists.
- **Critical periods:** infancy carries the risk of early death and of complications around craniofacial surgery. Travan et al. 2011 describe an infant who died at five months during craniofacial surgery and state that "OTCS is associated with a high mortality rate" (PMID 21689463).
- **Remission:** not applicable.

---

## 9. Inheritance and Population

- **Prevalence:** Orphanet (via a mirror) gives "No data available". NORD estimates 1 in 800,000 to 1 in 1,000,000 ([NORD](https://rarediseases.org/rare-diseases/c-syndrome/)). About 60 cases have been reported.
- **Inheritance:**
  - The *CD96* form fits autosomal dominant de novo inheritance (PMID 17847009).
  - OMIM's entry number (2xxxxx) reflects an earlier autosomal recessive assignment.
  - Opitz 2006 lists sporadic, familial and consanguineous cases, with autosomal dominant plus germline mosaicism or autosomal recessive genocopies as possibilities (PMID 17162528).
  - The IFT140 case is autosomal recessive (PMID 27874174).
  - Orphanet lists inheritance as "Unknown".
- **Penetrance and expressivity:** expressivity varies widely. Penetrance is not determined.
- **Anticipation:** none.
- **Germline mosaicism:** proposed for familial cases (PMID 17162528).
- **Founder effects and carrier frequency:** none known.
- **Populations:** cases are reported worldwide. Both *CD96* patients were Japanese.
- **Sex ratio:** no data.

---

## 10. Diagnostics

**Clinical diagnosis.** Diagnosis is by recognizing the pattern of trigonocephaly plus the associated anomalies. There are no formal criteria.

**Imaging:**
- skull CT with 3D reconstruction to confirm metopic synostosis;
- brain MRI;
- echocardiography;
- renal and abdominal ultrasound.

These are standard workups and are not disease-specific; I found no guideline.

**Genetic testing:**
- *CD96* rarely explains OTCS (0 of 10 OTCS patients in PMID 26768331).
- Exome or genome sequencing is the practical first-tier test. It identified *MAGEL2*, *FOXP1* and *IFT140* diagnoses in patients first labelled OTCS (PMID 28281571, 29330474, 27874174).
- Chromosomal microarray or karyotype can detect rearrangements such as the t(3;18). A balanced translocation needs karyotype or genome sequencing, because microarray misses it.
- GTR lists the condition ([GTR C0796095](https://ncbi.nlm.nih.gov/gtr/conditions/C0796095)).

**Differential diagnosis:**
- Bohring-Opitz syndrome (*ASXL1*): more severe, with a characteristic "BOS posture" (PMID 10405439, 21706002).
- Schaaf-Yang syndrome (*MAGEL2*).
- FOXP1 syndrome.
- Ciliopathies (*IFT140*).
- Varadi-Papp syndrome / OFD VI (PMID 8256802, 8986276).
- Kabuki syndrome (PMID 15389716).
- Isolated metopic synostosis.
- Chromosomal deletions involving 9p and 11q (Jacobsen syndrome). These are standard differentials for trigonocephaly; I found no source for them in this session.

**Biomarkers, omics and screening:** none exist. The condition is not on newborn screening panels.

---

## 11. Outcome / Prognosis

- **Mortality:** described as high, with deaths in infancy (PMID 21689463, 28281571). Opitz et al. 2006 reviewed mortality and autopsy findings (PMID 17162528), but I could not retrieve quantitative survival figures.
- **Life expectancy:** variable. Survival into adolescence or adulthood is documented, for example the 19-year-old in PMID 28281571 (later reclassified as *MAGEL2*).
- **Morbidity:** intellectual disability, feeding problems and seizures are reported in the general literature but were not verified here. Sudden death, including during surgery, has been reported (PMID 21689463).
- **Prognostic factors:** severity of visceral and cardiac malformations, inferred. No biomarkers.
- **QoL data:** none.

---

## 12. Treatment

There is no disease-modifying therapy, no pharmacogenomics, and no gene, cell or RNA therapy. I found no clinical trials.

| Intervention | Suggested NCIT concept | Notes |
|---|---|---|
| Cranial vault remodeling for metopic synostosis | Craniofacial surgery / cranioplasty | Anesthesia risk; one intra-operative sudden death reported (PMID 21689463) |
| Cardiac surgery for congenital heart defects | Cardiac surgical procedure | As indicated |
| Physical, occupational and speech therapy; early intervention | Physical therapy (NCIT C15318, check ID); speech therapy | Supportive |
| Feeding and nutritional support; anticonvulsants if seizures | Supportive care | Symptomatic |
| Genetic counseling | Genetic counseling (NCIT C15502, check ID) | — |

Treatment response data and treatment algorithms are not available.

---

## 13. Prevention

- **Primary prevention:** not applicable, since most cases arise de novo.
- **Counseling:**
  - For a de novo *CD96* variant, recurrence risk is low, but germline mosaicism is possible (PMID 17162528).
  - For autosomal recessive genocopies such as *IFT140*, recurrence risk is 25%.
- **Prenatal options:** prenatal or preimplantation testing is possible once the familial variant is known. Prenatal ultrasound may detect trigonocephaly and malformations.
- **Tertiary prevention:** careful anesthetic and perioperative planning (PMID 21689463); cardiac and renal surveillance.
- **Vaccines and public-health measures:** not applicable.

---

## 14. Other Species / Natural Disease

- No naturally occurring animal equivalent is known. I did not query OMIA.
- **Orthologs:** mouse *Cd96* (MGI:1934368; [MGI](https://www.informatics.jax.org/marker/MGI:1934368)). The CD96–CD155 binding interface is conserved ([PMC5966540](https://pmc.ncbi.nlm.nih.gov/articles/PMC5966540)).
- **Zoonotic potential:** not applicable.

---

## 15. Model Organisms

- **Mouse *Cd96*-/- knockout** (Chan et al. 2014, PMID 24658051):
  - "Cd96(-/-) mice displayed hyperinflammatory responses to the bacterial product lipopolysaccharide (LPS) and resistance to carcinogenesis and experimental lung metastases."
  - Craniofacial or developmental defects were not reported.
  - So the model **does not reproduce** OTCS and is used mainly in immuno-oncology. Its main limitation is that it lacks trigonocephaly, malformations and neurodevelopmental phenotypes. This may reflect species differences, or it may suggest that heterozygous *CD96* loss alone does not explain OTCS.
- **Cell-based model:** cultured cells expressing CD96 p.Thr280Met showed loss of adhesion and growth (PMID 17847009).
- **Zebrafish, iPSC or organoid models:** none found.
- **Resources:** MGI, IMPC (not queried).

---

## Key evidence (PMIDs)
- **17847009**: Kaname 2007 *AJHG*. Identified *CD96*.
- **16835930**: Chinen 2006. The t(3;18) patient.
- **17162528**: Opitz 2006. Review of mortality and pathology; heterogeneity.
- **26768331**: Urreizti 2016. *CD96* and *ASXL1* screening in 11 patients.
- **28281571**: Urreizti 2017. *MAGEL2*.
- **29330474**: Urreizti 2018. *FOXP1*.
- **27874174**: Peña-Padilla 2017. *IFT140*.
- **10405439**: Bohring 1999. Bohring-Opitz syndrome.
- **21706002**: Hoischen 2011. *ASXL1* in Bohring-Opitz syndrome.
- **21689463**: Travan 2011. Intra-operative death.
- **24658051**: Chan 2014. *Cd96*-/- mouse.

**Sources:** [KEGG H01008](https://www.kegg.jp/entry/H01008) · [NORD](https://rarediseases.org/rare-diseases/c-syndrome/) · [GTR](https://ncbi.nlm.nih.gov/gtr/conditions/C0796095) · [NCBI Gene 10225](https://www.ncbi.nlm.nih.gov/gene/10225) · [MGI Cd96](https://www.informatics.jax.org/marker/MGI:1934368) · [CD96 review, PMC5966540](https://pmc.ncbi.nlm.nih.gov/articles/PMC5966540) · [Hoischen 2011, Nat Genet](https://www.nature.com/articles/ng.868) · [Chan 2014, Nat Immunol](https://www.nature.com/articles/ni.2850) · [Kaname 2007, PMC2227933](https://pmc.ncbi.nlm.nih.gov/articles/PMC2227933) (abstract only) · [MAGEL2 paper, PMC5345063](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5345063/) · [Travan 2011, PMC3141689](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3141689/) · PubMed E-utilities abstracts for the PMIDs listed above.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 20 |
| Resolved | 20 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 13 |
| Quoted claims found in source | 13 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 20 |
| On topic | 11 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 36 |
| Resolved | 33 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 3 |
| Terms whose name was checked | 9 |
| Terms named correctly | 3 |
| Terms named as a **different** term | 1 |
| Terms whose name is worth a second look | 5 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0008893` (3 mentions) - the report calls it "MONDO"; MONDO calls it **C syndrome**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0001999` (1 mention) - the report calls it "Facial dysmorphism (unusual facies)"; HP calls it **Abnormal facial shape**, and lists "Facial dysmorphism" among its other names
- `HP:0001367` (1 mention) - the report calls it "Joint abnormalities"; HP calls it **Abnormal joint morphology**, and lists "Abnormality of the joints" among its other names
- `HP:0040064` (1 mention) - the report calls it "Limb abnormalities"; HP calls it **Abnormality of limbs**, and lists "Limb anomaly" among its other names
- `HP:0001627` (1 mention) - the report calls it "Congenital heart defects, variable"; HP calls it **Abnormal heart morphology**, and lists "Congenital heart defects" among its other names
- `HP:0000365` (1 mention) - the report calls it "Hearing loss"; HP calls it **Hearing impairment**, and lists "Hearing loss" among its other names

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `ORPHA`, `MGI`.