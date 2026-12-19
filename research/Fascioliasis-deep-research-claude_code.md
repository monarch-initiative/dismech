---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-15T18:20:42.727672'
end_time: '2026-12-15T18:25:14.121336'
duration_seconds: 271.39
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Fascioliasis
  mondo_id: MONDO:0004668
  category: Infectious Disease
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: Fasciolosis; infection by fasciola; sheep liver fluke infection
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
  web_search_requests: 20
  num_turns: 3
  total_cost_usd: 1.4697470650000004
  session_id: 8319159d-8046-484a-93c7-df2dd7f8eec1
  stop_reason: end_turn
  tool_calls: 185
  retrieval_calls: 185
  assistant_text_blocks: 21
citation_count: 39
reference_validation:
  total_references: 45
  verified: 44
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.022
  quotes_checked: 1
  quotes_valid: 0
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMC:PMC5880117
  relevance_assessed: 44
  on_topic: 27
  unresolved_references:
  - PMC:PMC7078123
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 96
  verified: 94
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 87
  labels_matching: 76
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: GO:0005576
    reported_labels:
    - extracellular region
    - Subcellular level:** the main relevant compartment is extracellular
    ontology_label: extracellular region
  labels_variant: 10
  not_configured: 2
  not_configured_terms:
  - DOID:885
  - OMIA:001273
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Fascioliasis
- **MONDO ID:** MONDO:0004668 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** Fasciolosis; infection by fasciola; sheep liver fluke infection
- **Category:** Infectious Disease

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Fascioliasis** covering all of the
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

I'm collecting sources on fascioliasis. Next I'll confirm PMIDs and ontology IDs, then write the report.

I'll look up each paper in PubMed, starting with E-utilities searches by title.

I'll run the OLS4 searches in batches, starting with the MONDO terms and the first set of HP terms.

The first searches returned candidate PMIDs. Next I'll pull summaries for them, retry the rate-limited search, and run broader searches for the papers that returned nothing.

The first batch found MONDO:0004668 and several HP terms. Two HP terms returned zero exact matches, so I'll retry those without exact matching and continue with the rest of the HP list.

Most HP terms resolved. Still open: the IgE and gamma-glutamyltransferase terms, which need fallback searches. Next I'll check the GO terms, plus fallbacks for the two HP misses.

GO terms are mostly resolved; "immunoglobulin E production" had no exact match, but "regulation of immunoglobulin production" did. Next are the CL terms.

I have PMIDs, titles, journals and years for most papers. Next I'll fetch the abstract text to pull the verbatim sentences, and run two more searches for the papers still unmatched.

CL terms are resolved. Next are the UBERON terms.

UBERON is done. Next are the CHEBI drug terms.

Both background lookups are still running: one is confirming PMIDs and abstract quotes, the other is checking ontology IDs. I'll write the report when they come back.

CHEBI is done. Next are the NCBITaxon organism names.

Most of the table is verified now. Two items are still open: the Bolivia paper (PMID 10450437) needs its title and abstract, and the Cwiklinski genome search got a 429, so I'll retry it once with a journal filter.

NCBITaxon is done. The last set is the NCIT terms.

The Cwiklinski search returned one candidate, 25887684. I'll check its record before reporting it.

Most terms are resolved. The NCIT "Sphincterotomy" search returned zero exact matches, so I'll try a non-exact query for it before reporting.

All 18 papers were found in PubMed. Four need a note: #9 and #14 have their own mismatches, #17 has a wrong journal, and #4 has no abstract.

| # | PMID | PubMed title / journal / year | Verbatim abstract sentence | Notes |
|---|---|---|---|---|
| 1 | 29991363 | Human fascioliasis infection sources, their diversity, incidence factors, analytical methods and prevention measures. Parasitology, 2018 | "Ingestion of freshwater wild plants is the main source, with watercress and secondarily other vegetables involved." | Erratum is PMID 32052720 (2020). |
| 2 | 33273878 | Human Fascioliasis: Current Epidemiological Status and Strategies for Diagnosis, Treatment, and Control. Res Rep Trop Med, 2020 | "Fascioliasis is an emerging infection around the world with an uncertain burden." | Matches. |
| 3 | 26808543 | Treatment Failure after Multiple Courses of Triclabendazole among Patients with Fascioliasis in Cusco, Peru: A Case Series. PLoS Negl Trop Dis, 2016 | "We found that repeated triclabendazole courses were not effective against fascioliasis in this group of people." | PubMed title has a subtitle. |
| 4 | 22607719 | Apparent triclabendazole-resistant human Fasciola hepatica infection, the Netherlands. Emerg Infect Dis, 2012 | NO ABSTRACT (letter) | Matches; no abstract to quote. |
| 5 | 27049013 | Current Threat of Triclabendazole Resistance in Fasciola hepatica. Trends Parasitol, 2016 | "widespread resistance to the drug greatly compromises fluke control in livestock and humans" (mid-sentence fragment) | Matches. |
| 6 | 31638149 | Triclabendazole in the treatment of human fascioliasis: a review. Trans R Soc Trop Med Hyg, 2019 | "demonstrated that triclabendazole has high efficacy in the treatment of human fascioliasis in adults and children" (fragment) | Matches. |
| 7 | 15618151 | Thioredoxin peroxidase secreted by Fasciola hepatica induces the alternative activation of macrophages. Infect Immun, 2005 | "this recombinant TPx directly converts RAW 264.7 macrophages to an alternatively activated phenotype" (fragment) | Matches. |
| 8 | 19622408 | Chapter 2. Fasciola, lymnaeids and human fascioliasis, with a global overview on disease transmission, epidemiology, evolutionary genetics, molecular epidemiology and control. Adv Parasitol, 2009 | "Studies have shown that human fascioliasis presents marked heterogeneity" (fragment) | Matches; PubMed title is longer. |
| 9 | 10450437 | High endemicity of human fascioliasis between Lake Titicaca and La Paz valley, Bolivia. Trans R Soc Trop Med Hyg, 1999 (Mar-Apr) | "The global prevalence was 15.4%, with local prevalences ranging from 0% to 68.2%." | Journal is Trans R Soc Trop Med Hyg, not Trop Med Int Health. Authors: Esteban JG, Flores A, Angles R, Mas-Coma S. |
| 10 | 25887684 | The Fasciola hepatica genome: gene duplication and polymorphism reveals adaptation to the host environment and the capacity for rapid evolution. Genome Biol, 2015 | Not quoted (no sentence needed) | Matches; PubMed title is longer. Found on a retry. |
| 11 | 22108757 | Global burden of human food-borne trematodiasis: a systematic review and meta-analysis. Lancet Infect Dis, 2012 | "Taken together, we estimate that the global burden of food-borne trematodiasis was 665,352 DALYs" | Matches (Fürst T, Keiser J, Utzinger J). |
| 12 | 22403322 | Burden of Fasciola hepatica Infection among children from Paucartambo in Cusco, Peru. Am J Trop Med Hyg, 2012 | "Fascioliasis was independently associated with anemia (adjusted odds ratio = 3.01 [1.10-8.23])." | Author is Lopez M, not Marcos. Matches the anemia requirement. |
| 13 | 17488926 | Evaluation of Fas2-ELISA for the serological detection of Fasciola hepatica infection in humans. Am J Trop Med Hyg, 2007 | "The overall sensitivity of Fas2-ELISA was 92.4%, the specificity 83.6%, and the negative predictive value 97.2%." | Matches (Espinoza JR first). |
| 14 | 13678633 | Fasciola hepatica cathepsin L-like proteases: biology, function, and potential in the development of first generation liver fluke vaccines. Int J Parasitol, 2003 | "these enzymes can induce protection, ranging from 33 to 79%, to experimental challenge" (fragment) | Matches (Dalton JP first). |
| 15 | 15357080 | An ultrasensitive capture ELISA for detection of Fasciola hepatica coproantigens in sheep and cattle using a new monoclonal antibody (MM3). J Parasitol, 2004 | "The assay detected 100% of sheep with 1 fluke, 100% of cattle with 2 flukes" (fragment) | First author is Mezo M, not Ubeira. Ubeira FM is the last author. |
| 16 | 28984428 | Fasciola and fasciolosis in ruminants in Europe: Identifying research needs. Transbound Emerg Dis, 2018 | "In Europe, F. hepatica is mostly associated with disease in sheep, cattle and goats." | First author is Beesley NJ. Hodgkinson JE is a co-author. |
| 17 | 25287722 | Fascioliasis: a worldwide parasitic disease of importance in travel medicine. Travel Med Infect Dis, 2014 | "Triclabendazole is the drug of choice at present, although the spread of resistance to this drug is challenging." | Journal is Travel Med Infect Dis, not Trop Biomed. |
| 18 | 18725803 | Update on hepatobiliary flukes: fascioliasis, opisthorchiasis and clonorchiasis. Curr Opin Infect Dis, 2008 | "Highly effective antiparasitic treatment is available for all flukes." | Matches (Marcos LA, Terashima A, Gotuzzo E). |

Retrieval: PubMed E-utilities esearch, esummary and efetch (eutils.ncbi.nlm.nih.gov). Two requests returned HTTP 429 with Retry-After 2 and succeeded on the single retry. No PMIDs were left unverified.

All requested terms were queried against OLS4. Each row below is a search hit (exact label or exact synonym) unless marked otherwise. Where the OLS label differs from the requested term, the requested term is shown as a synonym. The `ontology=` filter was used for each query.

**MONDO**

| Term | CURIE | OLS label | Note |
|---|---|---|---|
| fascioliasis | MONDO:0004668 | fascioliasis | Confirmed |
| trematode infectious disease | NOT FOUND | — | No exact match. Non-exact hits were MONDO:0015254 "schistosomiasis" and MONDO:0005895 "paragonimiasis", which are not that term. |

**HP**

| Term | CURIE | OLS label | Note |
|---|---|---|---|
| Eosinophilia | HP:0001880 | Increased total eosinophil count | "Eosinophilia" is an exact synonym |
| Hepatomegaly | HP:0002240 | Hepatomegaly | |
| Abdominal pain | HP:0002027 | Abdominal pain | |
| Right upper quadrant pain / Pain in right upper quadrant | NOT FOUND | — | Exact and non-exact searches did not return it. Non-exact top hit HP:6000451 "Porcelain gallbladder" is not a match. |
| Fever | HP:0001945 | Fever | |
| Urticaria | HP:0001025 | Urticaria | |
| Anemia | HP:0001903 | Anemia | |
| Jaundice | HP:0000952 | Jaundice | |
| Elevated hepatic transaminase | HP:0002910 | Elevated circulating hepatic transaminase concentration | Found via non-exact search; "Elevated transaminases" is an exact synonym |
| Weight loss | HP:0001824 | Weight loss | |
| Cholangitis | HP:0030151 | Cholangitis | |
| Cholelithiasis | HP:0001081 | Cholelithiasis | |
| Pancreatitis | HP:0001733 | Pancreatitis | |
| Nausea | HP:0002018 | Nausea | |
| Diarrhea | HP:0002014 | Diarrhea | |
| Splenomegaly | HP:0001744 | Splenomegaly | |
| Hypoalbuminemia | HP:0003073 | Hypoalbuminemia | |
| Biliary tract obstruction / Biliary obstruction | HP:0005230 | Biliary tract obstruction | Exact match for the first form. "Biliary obstruction" was not searched separately. |
| Liver abscess | HP:0100523 | Liver abscess | |
| Increased serum IgE / Elevated circulating IgE | HP:0003212 | Increased circulating IgE concentration | "Elevated circulating IgE" returned NOT FOUND (exact). HP:0003212 is the closest term, found via "Increased serum IgE"; "Elevated serum IgE" is an exact synonym. |
| Elevated alkaline phosphatase | HP:0003155 | Elevated circulating alkaline phosphatase concentration | "Elevated alkaline phosphatase" is an exact synonym |
| Cough | HP:0012735 | Cough | |
| Hepatic fibrosis | HP:0001395 | Hepatic fibrosis | |
| Elevated gamma-glutamyltransferase | HP:0030948 | Elevated gamma-glutamyltransferase level | Exact search returned NOT FOUND. Found via non-exact search; "Elevated serum GGT" is an exact synonym. |

**GO**

| Term | CURIE | OLS label | Note |
|---|---|---|---|
| type 2 immune response | GO:0042092 | type 2 immune response | |
| macrophage activation | GO:0042116 | macrophage activation | |
| alternative macrophage activation | NOT FOUND | — | Exact search returned nothing. |
| eosinophil activation | GO:0043307 | eosinophil activation | |
| inflammatory response | GO:0006954 | inflammatory response | |
| immunoglobulin E production | NOT FOUND | — | Exact search returned nothing. |
| regulation of immunoglobulin production | GO:0002637 | regulation of immunoglobulin production | Closest match for the IgE production term |
| T-helper 2 cell differentiation | GO:0045064 | T-helper 2 cell differentiation | |
| collagen fibril organization | GO:0030199 | collagen fibril organization | |
| extracellular matrix organization | GO:0030198 | extracellular matrix organization | |
| proteolysis | GO:0006508 | proteolysis | |
| liver regeneration | GO:0097421 | liver regeneration | |
| wound healing | GO:0042060 | wound healing | |
| extracellular region | GO:0005576 | extracellular region | |

**CL**

| Term | CURIE | OLS label | Note |
|---|---|---|---|
| eosinophil | CL:0000771 | eosinophil | |
| macrophage | CL:0000235 | macrophage | |
| alternatively activated macrophage | CL:0000890 | M2 macrophage | "alternatively activated macrophage" is an exact synonym |
| hepatocyte | CL:0000182 | hepatocyte | |
| cholangiocyte / epithelial cell of bile duct | CL:1000488 | cholangiocyte | "epithelial cell of bile duct" is an exact synonym |
| hepatic stellate cell | CL:0000632 | hepatic stellate cell | |
| T-helper 2 cell | CL:0000546 | T-helper 2 cell | |
| regulatory T cell | CL:0000815 | regulatory T cell | |
| mast cell | CL:0000097 | mast cell | |
| Kupffer cell | CL:0000091 | Kupffer cell | |
| dendritic cell | CL:0000451 | dendritic cell | CL:0001056 "dendritic cell, human" is a separate, narrower term |

**UBERON**

| Term | CURIE | OLS label | Note |
|---|---|---|---|
| liver | UBERON:0002107 | liver | |
| bile duct | UBERON:0002394 | bile duct | |
| intrahepatic bile duct | UBERON:0003704 | intrahepatic bile duct | |
| common bile duct | UBERON:0001174 | common bile duct | |
| gallbladder | UBERON:0002110 | gallbladder | |
| liver parenchyma | UBERON:0001280 | liver parenchyma | |
| small intestine | UBERON:0002108 | small intestine | |
| duodenum | UBERON:0002114 | duodenum | |
| peritoneal cavity | UBERON:0001179 | peritoneal cavity | |
| Glisson's capsule / liver capsule | UBERON:0016479 | capsule of liver | "glisson's capsule" and "liver capsule" are synonyms |
| pancreas | UBERON:0001264 | pancreas | |
| skin | UBERON:0002097 | skin of body | The exact synonym "skin" belongs to UBERON:0000014 "zone of skin". Choose the organ or zone as needed. |
| lung | UBERON:0002048 | lung | |
| brain | UBERON:0000955 | brain | |

**CHEBI**

| Term | CURIE | OLS label | Note |
|---|---|---|---|
| triclabendazole | CHEBI:94759 | 6-chloro-5-(2,3-dichlorophenoxy)-2-(methylthio)-1H-benzimidazole | "triclabendazole" is a synonym, not the label |
| nitazoxanide | CHEBI:94807 | acetic acid [2-[[(5-nitro-2-thiazolyl)amino]-oxomethyl]phenyl] ester | "Nitazoxanide" is a synonym, not the label |
| praziquantel | CHEBI:45267 | praziquantel | |
| bithionol | CHEBI:3131 | bithionol | |
| artesunate | CHEBI:63918 | artesunate | |
| emetine | CHEBI:4781 | emetine | |
| albendazole | CHEBI:16664 | albendazole | |
| prednisone | CHEBI:8382 | prednisone | |

**NCBITaxon**

| Term | CURIE | OLS label | Note |
|---|---|---|---|
| Fasciola hepatica | NCBITaxon:6192 | Fasciola hepatica | |
| Fasciola gigantica | NCBITaxon:46835 | Fasciola gigantica | |
| Fasciola | NCBITaxon:6191 | Fasciola | |
| Galba truncatula | NCBITaxon:401862 | Galba truncatula | |
| Lymnaeidae | NCBITaxon:6521 | Lymnaeidae | |
| Homo sapiens | NCBITaxon:9606 | Homo sapiens | |
| Ovis aries | NCBITaxon:9940 | Ovis aries | |
| Bos taurus | NCBITaxon:9913 | Bos taurus | |
| Nasturtium officinale | NCBITaxon:65948 | Nasturtium officinale | "watercress" is an exact synonym |
| Bubalus bubalis | NCBITaxon:89462 | Bubalus bubalis | |
| Capra hircus | NCBITaxon:9925 | Capra hircus | |

**NCIT**

| Term | CURIE | OLS label | Note |
|---|---|---|---|
| Fascioliasis | NCIT:C128387 | Fasciolosis | "Fascioliasis" is an exact synonym |
| Triclabendazole | NCIT:C75236 | Triclabendazole | |
| Nitazoxanide | NCIT:C47637 | Nitazoxanide | |
| Endoscopic Retrograde Cholangiopancreatography | NCIT:C16430 | Endoscopic Retrograde Cholangiopancreatography | "ERCP" is an exact synonym |
| Praziquantel | NCIT:C47683 | Praziquantel | |
| Bithionol | NCIT:C77030 | Bithionol | |
| Cholecystectomy | NCIT:C51676 | Cholecystectomy | |
| Sphincterotomy | NOT FOUND | — | Exact search returned nothing. Non-exact hits were NCIT:C220077 "Papilla of Vater Sphincterotomy" and NCIT:C220199 "Transduodenal Sphincterotomy". Neither is an exact match. |

**Summary of NOT FOUND (no exact label or synonym match):** trematode infectious disease (MONDO); Right upper quadrant pain (HP); alternative macrophage activation (GO); immunoglobulin E production (GO); Sphincterotomy (NCIT). Elevated circulating IgE (HP) and Elevated gamma-glutamyltransferase (HP) were also not matched exactly, but closest terms were found as listed above.

**Final URLs read:** all queries were to https://www.ebi.ac.uk/ols4/api/search (ontology-filtered, `exact=true` where noted), plus a few non-exact follow-ups for the terms above. All returned HTTP 200 JSON.

Most of the list is identified. Still open: the Ryan 2020 search (g) and the rat-model search (i) got 429s and get one retry each. I also need abstract text for five PMIDs.

All eight requested papers were found, except (d) and (h), which returned no PubMed hits. (i) also returned no hits, and (j) was skipped as the coordinator allowed. Four records differ from the coordinator's description, noted in the table.

| Req | PMID | PubMed title / journal / year | Verbatim abstract sentence | Notes |
|---|---|---|---|---|
| (a) | 12534412 | Double-blind, randomized, placebo-controlled study of nitazoxanide in the treatment of fascioliasis in adults and children from northern Peru. Aliment Pharmacol Ther, 2003 | "The parasite was eliminated in 18 of 30 (60%) adults completing the study who received nitazoxanide" (fragment) | First author Favennec L. Matches. |
| (b) | 31553716 | Evaluation of nitazoxanide treatment following triclabendazole failure in an outbreak of human fascioliasis in Upper Egypt. PLoS Negl Trop Dis, 2019 | "Nitazoxanide was partially effective in TCBZ failure in acute human fascioliasis in Upper Egypt." | First author is Ramadan HK; no "Zaki" author. Erratum is PMID 32555602 (2020). |
| (c) | 31507248 | Highlights of human ectopic fascioliasis: a systematic review. Infect Dis (Lond), 2019 | "we found 25 eligible articles containing 26 confirmed cases of EF" (fragment) | Matches (Taghipour A first). Title differs from the request. |
| (d) | NOT FOUND | — | — | One search on the title returned 0 hits. Sending the same query again would return the same result. |
| (e) | 9270738 | A population-based coprological study of human fascioliasis in a hyperendemic area of the Bolivian Altiplano. Trop Med Int Health, 1997 | "proved to be the highest known in the world by means of coprological techniques" (fragment) | Matches (Esteban JG first). |
| (f) | 27681524 | Association of Fasciola hepatica Infection with Liver Fibrosis, Cirrhosis, and Cancer: A Systematic Review. PLoS Negl Trop Dis, 2016 | "Globally these studies suggested the ability of F. hepatica to promote liver fibrosis and cirrhosis." | Matches (Machicado C first). |
| (g) | 32983184 | Fasciola hepatica-Derived Molecules as Regulators of the Host Immune Response. Front Immunol, 2020 | "HDMs are a conserved group of proteins initially discovered in the secretome of the liver fluke, Fasciola hepatica." | Matches (Ryan S first). Found on retry. |
| (h) | NOT FOUND | — | — | Two searches (title and a 2022 review filter) returned 0 hits. |
| (i) | NOT FOUND | — | — | Two Valero MA rat-model searches returned 0 hits. |
| (j) | Skipped | — | — | Requested as optional. The "Lopez-Aban" search returned 10 hits that I did not verify, so no paper is reported. |

Retrieval: PubMed E-utilities esearch, esummary and efetch. Three requests returned HTTP 429 (Retry-After 2) and were retried once each. Two succeeded, and (i) got zero hits on its retry.

# Fascioliasis (MONDO:0004668): disease characteristics report

**How the request was read.** Fascioliasis is an infection caused by a parasite. No human causal gene is recorded, and none exists. The disease is caused by the zoonotic liver flukes *Fasciola hepatica* (NCBITaxon:6192 (Fasciola hepatica)) and *Fasciola gigantica* (NCBITaxon:46835 (Fasciola gigantica)). The genetics sections below therefore cover the parasite's genome and host susceptibility instead of Mendelian variants.

**Evidence and limits.** PMIDs and abstract quotes were checked through PubMed E-utilities. Ontology IDs were checked through EBI OLS4. Some claims rest on WHO, CDC or FDA pages, or on PMC articles whose PMID was not retrieved; those carry URLs instead. Where no evidence was found, the section says so.

---

## 1. Disease information

**Overview.** Fascioliasis is a food- and water-borne trematode zoonosis. People are infected by eating metacercariae (the encysted larval stage) attached to freshwater plants, or by drinking contaminated water. The illness has three phases:
- an incubation phase with no symptoms;
- an acute (hepatic or migratory) phase lasting 3–4 months;
- a chronic (biliary) phase.

WHO describes the acute phase as including "fever, abdominal pain, gastrointestinal disturbance, urticarial and respiratory symptoms" ([WHO fact sheet, foodborne trematode infections, 2021](https://www.who.int/news-room/fact-sheets/detail/foodborne-trematode-infections)). Caravedo & Cabada (PMID 33273878, 2020) write: *"Fascioliasis is an emerging infection around the world with an uncertain burden."*

**Identifiers**

| System | ID | Source |
|---|---|---|
| MONDO | MONDO:0004668 (fascioliasis) | OLS4 |
| NCIT | NCIT:C128387 (Fasciolosis) | OLS4 |
| ICD-10 | B66.3 Fascioliasis | [gesund.bund.de](https://gesund.bund.de/en/icd-code-suche/b66-3); [AAPC](https://aapc.com/codes/icd-10-codes/B66.3) |
| ICD-11 | **1F82** Fascioliasis (not 1F81) | [CISMeF](https://www.cismef.org/page/detail/en/ICD11_CA_656408831); [KEGG H01048](https://www.kegg.jp/entry/H01048) |
| MeSH | D005211 "Fascioliasis" | [MeSH](https://meshb.nlm.nih.gov/record/ui?ui=D005211) |
| DOID | DOID:885 | [MGI disease page](https://www.informatics.jax.org/disease/DOID:885) |
| KEGG Disease | H01048 | [KEGG](https://www.kegg.jp/entry/H01048) |
| OMIM / Orphanet | None found (a non-genetic infection; no Orphanet entry was retrieved) | — |

**Synonyms:** fasciolosis (the usual veterinary term); infection by *Fasciola*; sheep liver fluke infection; liver fluke disease (KEGG).

**Type of data.** This entry is built from aggregated disease-level sources: reviews, case series, surveillance and community surveys. No individual EHR data were used.

---

## 2. Etiology

### Causal factors
The disease is caused by infection with *Fasciola hepatica*, found worldwide, or *F. gigantica*, found in tropical Africa and Asia. Both belong to the genus NCBITaxon:6191 (Fasciola).

The life cycle runs through lymnaeid snails, NCBITaxon:6521 (Lymnaeidae). The main vector in the Andes is *Galba truncatula*, NCBITaxon:401862 (Galba truncatula) ([Frontiers Vet Sci 2020](https://frontiersin.org/articles/10.3389/fvets.2020.583204/full)).

### Risk factors (environmental and behavioural)
- **Eating wild freshwater plants, especially watercress** (NCBITaxon:65948 (Nasturtium officinale)). Mas-Coma et al. 2018 (PMID 29991363): *"Ingestion of freshwater wild plants is the main source, with watercress and secondarily other vegetables involved."* The same review lists other sources, including contaminated water and traditional dishes.
- **Living near livestock** in endemic areas, especially at high altitude in the Andes. In the Bolivian Altiplano the infection sits in a stable sheep and cattle reservoir: a survey of 1,202 sheep and 2,690 cattle described the area as stable for transmission ([Frontiers Vet Sci 2020](https://frontiersin.org/articles/10.3389/fvets.2020.583204/full)).
- **Age.** School-age children carry the highest burden in hyperendemic Andean areas. In Chijipata Alta, Bolivia, prevalence was 75.0% in children versus 41.7% in adults (Esteban et al. 1997, PMID 9270738).
- **Sex.** In the Northern Bolivian Altiplano, children and females are the most affected groups ([Frontiers Vet Sci 2020](https://frontiersin.org/articles/10.3389/fvets.2020.583204/full)).
- **Travel.** Fascioliasis matters in travel medicine (Ashrafi et al. 2014, PMID 25287722).

### Genetic risk factors (host)
- **Humans:** no human genetic susceptibility loci (HLA, GWAS or candidate genes) were found in this search. Not available.
- **Sheep:** Indonesian Thin Tail (ITT) sheep are strongly resistant to *F. gigantica* but not to *F. hepatica* (Roberts et al. 1997, [PubMed 9066053](https://pubmed.ncbi.nlm.nih.gov/9066053/)). Naive ITT sheep carried only 17% of the mature flukes recovered from St. Croix controls.
  - A segregating ITT × St Croix cross suggested *"a gene of large effect on resistance"* ([OMIA:001273-9940](https://omia.org/OMIA001273/9940/)).
  - The resistance is suppressed by dexamethasone, so it is immunologically based ([PMC5264428](https://pmc.ncbi.nlm.nih.gov/articles/PMC5264428)).
  - No causal gene has been identified.

### Protective factors
- Not eating raw aquatic vegetables, and drinking safe water (WHO fact sheet; PMID 29991363).
- In rats, a primary infection gives resistance to later challenge, even when the first infection was ended with drugs ([Edinburgh thesis review](https://era.ed.ac.uk/bitstreams/dc2b7d3e-174e-48cd-b559-7edcb2a3d521/download)). This is animal evidence only.
- No genetic protective variants are known in humans.

### Gene–environment interactions
No human data. The ITT sheep resistance applies only to *F. gigantica*, which shows that host genotype interacts with parasite species (PMID 9066053).

---

## 3. Phenotypes

The two phases are described in WHO and CDC material and in reviews (PMIDs 33273878, 18725803). Frequency estimates are qualitative unless stated.

| Phenotype | HPO term | Type | Phase and onset | Frequency and notes |
|---|---|---|---|---|
| Eosinophilia | HP:0001880 (Increased total eosinophil count) | Lab | Acute, more than chronic | Very frequent in the acute phase. WHO uses >500–1000/µL as a diagnostic cue. One Egyptian series reported 30–70% eosinophils in all patients ([PMC4497909](https://pmc.ncbi.nlm.nih.gov/articles/PMC4497909)). Less common in the chronic phase. |
| Fever | HP:0001945 (Fever) | Sign | Acute | Frequent (WHO; [PMC3375743](https://pmc.ncbi.nlm.nih.gov/articles/PMC3375743)) |
| Abdominal pain, mainly right upper quadrant | HP:0002027 (Abdominal pain) | Symptom | Both phases | Frequent. No HPO term for RUQ pain was found. |
| Hepatomegaly | HP:0002240 (Hepatomegaly) | Sign | Acute | Common ([PMC11671162](https://pmc.ncbi.nlm.nih.gov/articles/PMC11671162)) |
| Urticaria | HP:0001025 (Urticaria) | Sign | Acute | Occasional (WHO) |
| Cough and respiratory symptoms | HP:0012735 (Cough) | Symptom | Acute | Occasional (WHO) |
| Nausea, diarrhoea | HP:0002018 (Nausea); HP:0002014 (Diarrhea) | Symptom | Acute | Gastrointestinal upset (WHO) |
| Weight loss | HP:0001824 (Weight loss) | Sign | Acute/chronic | Variable |
| Liver lesions, eosinophilic "abscess" | HP:0100523 (Liver abscess) | Imaging/pathology | Acute | Hypodense, often subcapsular tortuous tracks on CT ([PMC4497909](https://pmc.ncbi.nlm.nih.gov/articles/PMC4497909); [PMC8223301](https://pmc.ncbi.nlm.nih.gov/articles/PMC8223301)) |
| Raised liver enzymes | HP:0002910 (Elevated circulating hepatic transaminase concentration); HP:0003155 (Elevated circulating alkaline phosphatase concentration); HP:0030948 (Elevated gamma-glutamyltransferase level) | Lab | Both phases | Variable |
| Raised IgE | HP:0003212 (Increased circulating IgE concentration) | Lab | Acute | Th2-type response; frequency not quantified |
| Anaemia | HP:0001903 (Anemia) | Lab | Chronic, children | Lopez et al. 2012 (PMID 22403322): *"Fascioliasis was independently associated with anemia (adjusted odds ratio = 3.01 [1.10-8.23])."* Not seen in every cohort ([PMC8592318](https://pmc.ncbi.nlm.nih.gov/articles/PMC8592318)). |
| Biliary obstruction, jaundice | HP:0005230 (Biliary tract obstruction); HP:0000952 (Jaundice) | Sign | Chronic | Less frequent; adult flukes sit in the ducts ([PMC6340658](https://pmc.ncbi.nlm.nih.gov/articles/PMC6340658)) |
| Cholangitis | HP:0030151 (Cholangitis) | Sign | Chronic | Occasional; can mimic cholangiocarcinoma |
| Cholelithiasis | HP:0001081 (Cholelithiasis) | Sign | Chronic | Occasional |
| Pancreatitis | HP:0001733 (Pancreatitis) | Sign | Chronic | Rare |
| Hepatic fibrosis | HP:0001395 (Hepatic fibrosis) | Pathology | Chronic | Machicado et al. 2016 (PMID 27681524): *"Globally these studies suggested the ability of F. hepatica to promote liver fibrosis and cirrhosis."* |
| Hypoalbuminemia, splenomegaly | HP:0003073 (Hypoalbuminemia); HP:0001744 (Splenomegaly) | Lab/sign | Chronic | Occasional; frequency not established |

**Age of onset.** Any age. Children carry the highest burden in the Andes (PMIDs 9270738, 22403322).

**Severity and progression.** Severity ranges from no symptoms to severe illness. Lopez et al. 2012 found subclinical infection common in children. The disease runs from an acute phase into a chronic phase that can last years.

**Quality of life.** No EQ-5D, SF-36 or other quality-of-life instrument data were found. The burden is expressed as morbidity and DALYs (see §11).

---

## 4. Genetic and molecular information

**Human causal genes, pathogenic variants, ClinVar classes, allele frequencies, somatic versus germline origin, chromosomal abnormalities:** not applicable. This is an infectious disease with no Mendelian human genetic cause, and no human modifier genes or epigenetic signatures have been reported.

**Parasite genome.** Cwiklinski et al. 2015 (PMID 25887684; [PMC4404566](https://pmc.ncbi.nlm.nih.gov/articles/PMC4404566)) report:
- a draft assembly of about 1.3 Gb, among the largest known pathogen genomes;
- at least 32% repetitive DNA, including a BovB LINE element present in at least 67,000 copies;
- 10 chromosome pairs;
- high polymorphism between UK isolates, which the authors link to "the capacity for rapid evolution".

**Parasite drug resistance genetics.** The mechanism of triclabendazole resistance is not settled. Candidates include tubulin changes, altered drug uptake or efflux, and altered drug metabolism, and the trait may be polygenic ([PMC7078123](https://pmc.ncbi.nlm.nih.gov/articles/PMC7078123); Kelley et al. 2016, PMID 27049013).

---

## 5. Environmental information

**Infectious agents.**
- *F. hepatica*, NCBITaxon:6192 (Fasciola hepatica)
- *F. gigantica*, NCBITaxon:46835 (Fasciola gigantica)
- Snail intermediate hosts: Lymnaeidae, e.g. NCBITaxon:401862 (Galba truncatula)

**Environmental and lifestyle factors.**
- Eating watercress and other wild aquatic plants raw (PMID 29991363).
- Drinking untreated surface water.
- Living at high altitude near livestock. The Bolivian hyperendemic zone lies at 3,820–4,100 m between Lake Titicaca and La Paz (PMID 10450437).
- Animal reservoirs: sheep (NCBITaxon:9940 (Ovis aries)), cattle (NCBITaxon:9913 (Bos taurus)), goats (NCBITaxon:9925 (Capra hircus)) and buffalo (NCBITaxon:89462 (Bubalus bubalis)).

Toxins, smoking and alcohol have no recognised role.

---

## 6. Mechanism and pathophysiology

### Causal chain
1. **Ingestion.** Metacercariae on watercress, other aquatic plants or in water are swallowed (PMID 29991363). This leads to step 2.
2. **Excystment.** Newly excysted juveniles emerge in the duodenum (UBERON:0002114 (duodenum)) and penetrate the intestinal wall ([Merck Manual](https://www.merckmanuals.com/professional/infectious-diseases/trematodes-flukes/fascioliasis); [PMC5880117](https://pmc.ncbi.nlm.nih.gov/articles/PMC5880117)). In mice, this crossing relies partly on host fibrinolysis: blocking fibrinolysis drug-wise reduced migration of the juveniles ([PMC12462368](https://pmc.ncbi.nlm.nih.gov/articles/PMC12462368); animal and in-vitro evidence).
3. **Migration to the liver.** Juveniles cross the peritoneal cavity (UBERON:0001179 (peritoneal cavity)) and penetrate the liver capsule (UBERON:0016479 (capsule of liver)), then tunnel through the liver parenchyma (UBERON:0001280 (liver parenchyma)) for weeks. This results in mechanical tissue destruction, haemorrhagic tracks and necrosis.
4. **Proteolysis.** Feeding and tunnelling depend on secreted cathepsin L cysteine proteases (GO:0006508 (proteolysis)). These degrade host tissue and immunoglobulins (Dalton et al. 2003, PMID 13678633). Linking this proteolysis directly to human tissue injury is inferred from animal and in-vitro work.
5. **Acute inflammation.** Tissue injury and parasite antigens lead to a Th2-skewed inflammatory response (GO:0042092 (type 2 immune response); GO:0045064 (T-helper 2 cell differentiation)). This results in blood and tissue eosinophilia (GO:0043307 (eosinophil activation); CL:0000771 (eosinophil)), raised IgE, fever and urticaria — the clinical acute phase.
   - **Branch A, immunomodulation.** Excretory-secretory molecules push macrophages toward an alternatively activated (M2) state (CL:0000890 (M2 macrophage)). Donnelly et al. 2005 (PMID 15618151) report that thioredoxin peroxidase *"directly converts RAW 264.7 macrophages to an alternatively activated phenotype"*, with high IL-10 and PGE2 and low IL-12. Helminth defence molecules and other secreted products also regulate host immunity (Ryan et al. 2020, PMID 32983184). This suppresses Th1 protective responses and favours parasite survival and chronic infection. The evidence is from in-vitro work and animal models.
   - **Branch B, ectopic migration.** Some juveniles wander to skin, eye, brain or lung, causing ectopic fascioliasis (Taghipour et al. 2019, PMID 31507248: *"we found 25 eligible articles containing 26 confirmed cases of EF"*).
6. **Biliary phase.** About 3–4 months after infection, flukes enter the bile ducts (UBERON:0002394 (bile duct)) and mature ([CDC DPDx](https://www.cdc.gov/dpdx/fascioliasis/)). Adults feed on blood and shed eggs into bile and then stool. This leads to:
   - cholangitis, duct hyperplasia, obstruction, gallstones and occasionally pancreatitis;
   - blood loss, which plausibly contributes to the anaemia seen in children (PMID 22403322). That anaemia link is associative and the mechanism is inferred.
7. **Chronic remodelling.** Persistent injury and repair (GO:0042060 (wound healing); GO:0030198 (extracellular matrix organization)) can lead to fibrosis. In animals and in some human studies this progresses to cirrhosis (PMID 27681524). The involvement of hepatic stellate cells (CL:0000632 (hepatic stellate cell)) is inferred.

### Coverage of the checklist
- **Cell types:** hepatocytes (CL:0000182 (hepatocyte)), cholangiocytes (CL:1000488 (cholangiocyte)), eosinophils, macrophages (CL:0000235 (macrophage)), Kupffer cells (CL:0000091 (Kupffer cell)), Th2 cells (CL:0000546 (T-helper 2 cell)), regulatory T cells (CL:0000815 (regulatory T cell)), mast cells (CL:0000097 (mast cell)) and dendritic cells (CL:0000451 (dendritic cell)). The last two are inferred from the Th2 and regulatory response literature.
- **Additional GO terms:** GO:0006954 (inflammatory response); GO:0042116 (macrophage activation); GO:0002637 (regulation of immunoglobulin production); GO:0030199 (collagen fibril organization); GO:0097421 (liver regeneration); GO:0005576 (extracellular region), for the secreted proteases.
- **Omics:**
  - Parasite RNA-seq plus proteomics of 21-day flukes from mouse liver showed growth-related and antioxidant programmes ([PMC7797711](https://pmc.ncbi.nlm.nih.gov/articles/PMC7797711)).
  - Early-stage secretome studies in mice found proteins "required for virulence and modulation of the host immune response" ([PMC5880117](https://pmc.ncbi.nlm.nih.gov/articles/PMC5880117)).
  - No human single-cell, spatial, metabolomic or lipidomic studies were found.
- **Epigenetics and CRISPR screens:** none found.

---

## 7. Anatomical structures affected

- **Primary organs:**
  - liver (UBERON:0002107 (liver)), including the parenchyma and capsule (UBERON:0001280, UBERON:0016479);
  - bile ducts (UBERON:0002394 (bile duct); UBERON:0003704 (intrahepatic bile duct); UBERON:0001174 (common bile duct)).
- **Transit sites:** duodenum and small intestine (UBERON:0002114; UBERON:0002108 (small intestine)); peritoneal cavity (UBERON:0001179).
- **Secondary organs:** gallbladder (UBERON:0002110 (gallbladder)); pancreas (UBERON:0001264 (pancreas)).
- **Ectopic sites** (PMID 31507248; [CDC](https://www.cdc.gov/parasites/fasciola/health_professionals/index.html)): skin and subcutaneous tissue (UBERON:0002097 (skin of body)), eye, brain (UBERON:0000955 (brain)) and lung (UBERON:0002048 (lung)). One case report describes brain and eye involvement with haemorrhages after eating a raw freshwater crab (Zhou et al. 2008, [PubMed 17707482](https://api-pubmed-ncbi.laibokeji.com/17707482), retrieved through a mirror).
- **Body systems:** digestive and hepatobiliary, immune and haematological.
- **Subcellular level:** the main relevant compartment is extracellular (GO:0005576), because the parasite secretes proteases and immunomodulators.
- **Lateralization:** the liver is a single organ. Lesions are often subcapsular and multiple ([PMC8223301](https://pmc.ncbi.nlm.nih.gov/articles/PMC8223301)).

---

## 8. Temporal development

- **Onset:** after an incubation period with no symptoms. The acute phase begins with juvenile migration and lasts 3–4 months (WHO).
- **Stages:**
  1. incubation;
  2. acute hepatic (migratory) phase;
  3. latent phase;
  4. chronic biliary (obstructive) phase.
- **Course:** chronic. Adult flukes can persist for years if untreated.
- **Remission:** after treatment. Triclabendazole is active against both immature and adult flukes (WHO). Spontaneous cure has not been well documented in the sources retrieved here.
- **Critical window:** treating early prevents advanced morbidity (WHO). In the acute phase, eggs are not yet in stool, so serology is needed for diagnosis (see §10).

---

## 9. Inheritance and population

- **Inheritance:** not applicable (an acquired infection).
- **Global burden:**
  - Older estimates are 2.4–17 million people infected ([Mas-Coma chapter, PubMed 31297760](https://pubmed.ncbi.nlm.nih.gov/31297760/); [WHO 2018 news item](https://www.who.int/news/item/26-07-2018-human-fascioliasis-review-provides-fresh-perspectives-on-infection-and-control)).
  - Fürst et al. gave an expert-opinion estimate of 2.6 million, cited by Caravedo & Cabada (PMID 33273878), who note the older figures date back more than 25 years.
  - Higher estimates reach about 50 million infected and 180 million at risk ([PMC11010171](https://pmc.ncbi.nlm.nih.gov/articles/PMC11010171)).
- **Hyperendemic foci:**
  - Bolivian Altiplano. Esteban et al. 1999 (PMID 10450437): *"The global prevalence was 15.4%, with local prevalences ranging from 0% to 68.2%."* Chijipata Alta showed 66.7% overall, 75% in children, *"the highest known in the world by means of coprological techniques"* (PMID 9270738). Local figures reach up to 72% by stool testing and 100% by serology ([Frontiers Vet Sci 2020](https://frontiersin.org/articles/10.3389/fvets.2020.583204/full)).
  - Peru: 10.3% of school children in Paucartambo, Cusco (PMID 22403322).
  - Egypt, Iran and other parts of Latin America and the Middle East (WHO).
  - Europe: sporadic human cases; mainly a disease of livestock (Beesley et al. 2018, PMID 28984428).
- **Sex and age:** children and females are most affected in the Altiplano.
- **Incidence:** per-100,000 incidence rates are not available.

---

## 10. Diagnostics

- **Stool microscopy:** finding eggs confirms infection, but only in the chronic phase (WHO).
- **Serology:**
  - Fas2-ELISA, Espinoza et al. 2007 (PMID 17488926): *"The overall sensitivity of Fas2-ELISA was 92.4%, the specificity 83.6%, and the negative predictive value 97.2%."* Useful in the acute phase.
  - Coproantigen MM3 capture ELISA, validated in livestock (Mezo et al. 2004, PMID 15357080): *"The assay detected 100% of sheep with 1 fluke, 100% of cattle with 2 flukes"*.
- **Laboratory:** eosinophil count above 500–1000/µL (WHO); liver enzymes; IgE.
- **Imaging:**
  - CT and ultrasound show multiple hypodense, tortuous subcapsular lesions in the acute phase ([PMC8223301](https://pmc.ncbi.nlm.nih.gov/articles/PMC8223301)).
  - In the biliary phase, flukes can be seen in the ducts.
  - ERCP (NCIT:C16430 (Endoscopic Retrograde Cholangiopancreatography)) is both diagnostic and therapeutic ([PMC6340658](https://pmc.ncbi.nlm.nih.gov/articles/PMC6340658)).
- **Biopsy:** eosinophilic abscess or granuloma, necrotic tracks ([PMC4497909](https://pmc.ncbi.nlm.nih.gov/articles/PMC4497909)).
- **Genetic testing of the human host** (WES, WGS, gene panels, CMA, karyotype, FISH, mtDNA, repeat expansion): not applicable. Molecular species identification of the parasite is used in research.
- **Differential diagnosis:**
  - pyogenic or amoebic liver abscess (amoebic abscess is usually single and without eosinophilia);
  - hepatic malignancy or cholangiocarcinoma;
  - other causes of eosinophilia, such as toxocariasis and schistosomiasis;
  - clonorchiasis or opisthorchiasis (PMID 18725803; [UAB Gorgas case](https://www.uab.edu/medicine/gorgas/cases-blog/2021/2021-case-8)).
- **Screening:** community stool and serology surveys in endemic areas ([WHO community diagnosis recommendations](https://www.who.int/teams/control-of-neglected-tropical-diseases/foodborne-trematode-infections/recommendations-for-community-diagnosis)). Not part of newborn or carrier screening.

---

## 11. Outcome and prognosis

- **Mortality:** low. WHO notes that morbidity, not mortality, dominates for foodborne trematode infections.
- **Burden:** WHO estimates about 2 million life-years lost to disability and death each year across all foodborne trematodiases. Fürst et al. 2012 (PMID 22108757): *"we estimate that the global burden of food-borne trematodiasis was 665,352 DALYs"* (2005, all foodborne trematodes combined). No fascioliasis-only figure was retrieved.
- **Complications:**
  - anaemia in children (PMID 22403322);
  - cholangitis, biliary obstruction and gallstones;
  - fibrosis or cirrhosis, mostly shown in animal data (PMID 27681524);
  - ectopic lesions, including rare brain haemorrhage (PMIDs 31507248, 17707482).
- **Recovery:** good after effective treatment. Prognosis is worse with treatment failure or resistance (§12).
- **Prognostic biomarkers:** none validated. Falling eosinophils and antibody levels, and egg clearance, are used to follow response.

---

## 12. Treatment

**Triclabendazole** (CHEBI:94759 (6-chloro-5-(2,3-dichlorophenoxy)-2-(methylthio)-1H-benzimidazole); NCIT:C75236 (Triclabendazole))
- A benzimidazole and the only drug WHO recommends; active against immature and adult flukes (WHO).
- FDA approved Egaten on 13 Feb 2019 for patients aged 6 and over, at 2 × 10 mg/kg taken 12 hours apart with food ([FDA Drug Trials Snapshot](https://www.fda.gov/drugs/drug-approvals-and-databases/drug-trials-snapshots-egaten); [DailyMed](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=5552884e-10ea-450c-9658-d3d4f33c946e)).
- Gandhi et al. 2019 (PMID 31638149): trials *"demonstrated that triclabendazole has high efficacy in the treatment of human fascioliasis in adults and children"*.
- A post-marketing study is listed as NCT04230148.

**Nitazoxanide** (CHEBI:94807 (acetic acid [2-[[(5-nitro-2-thiazolyl)amino]-oxomethyl]phenyl] ester); NCIT:C47637 (Nitazoxanide))
- In an RCT in Peru (Favennec et al. 2003, PMID 12534412), the parasite was eliminated in 18/30 adults (60%) and 14/35 children (40%), versus 1/8 adults and no children on placebo.
- After triclabendazole failure in Egypt (Ramadan et al. 2019, PMID 31553716): *"Nitazoxanide was partially effective in TCBZ failure"*, about 36.6% overall efficacy.

**Other drugs**
- Bithionol (CHEBI:3131 (bithionol); NCIT:C77030 (Bithionol)) is an older alternative.
- Praziquantel (CHEBI:45267 (praziquantel); NCIT:C47683 (Praziquantel)) is generally not recommended ([CDC](https://www.cdc.gov/liver-flukes/hcp/clinical-overview-fasciola/)).
- Artesunate (CHEBI:63918) and emetine (CHEBI:4781) have IDs available, but no efficacy evidence was retrieved in this search.

**Drug resistance**
- Human treatment failure is documented. Cabada et al. 2016 (PMID 26808543): *"repeated triclabendazole courses were not effective against fascioliasis in this group of people"* (Cusco, Peru).
- There is an apparent resistant case in a Dutch farmer (Winkelhagen et al. 2012, PMID 22607719).
- Kelley et al. 2016 (PMID 27049013): *"widespread resistance to the drug greatly compromises fluke control in livestock and humans"*.

**Interventional treatment**
- ERCP with sphincterotomy and balloon or basket extraction for biliary obstruction ([PMC6340658](https://pmc.ncbi.nlm.nih.gov/articles/PMC6340658)). No exact NCIT term for sphincterotomy was found.
- Cholecystectomy (NCIT:C51676 (Cholecystectomy)) in some cases with gallbladder involvement.

**Supportive care:** analgesia and treatment of anaemia. The use of corticosteroids such as prednisone (CHEBI:8382 (prednisone)) for severe allergic or ectopic reactions was not verified in this search.

**Pharmacogenomics, gene therapy, cell therapy, RNA therapy, immunotherapy:** none.

---

## 13. Prevention

- **Primary prevention:**
  - Do not eat raw watercress or other aquatic plants from areas grazed by livestock.
  - Use safe drinking water and food-hygiene education.
  - One Health measures: treat livestock, control snails and improve sanitation (WHO; PMID 29991363).
- **Secondary prevention:** community diagnosis and treatment in endemic areas (WHO). Children with eosinophilia or anaemia in endemic zones are a high-risk group (PMID 22403322).
- **Tertiary prevention:** prompt triclabendazole to prevent biliary and fibrotic complications, and monitoring for treatment failure.
- **Vaccines:** no human vaccine exists. Livestock candidates based on cathepsin L gave 33–79% protection (PMID 13678633: *"these enzymes can induce protection, ranging from 33 to 79%"*). Cattle efficacy of GST and cathepsin L1 averaged 43–48%, against a commercial threshold of about 60–70% ([PMC8878381](https://pmc.ncbi.nlm.nih.gov/articles/PMC8878381)).
- **Genetic counselling:** not applicable.

---

## 14. Other species and natural disease

- **Hosts:** sheep (NCBITaxon:9940), cattle (NCBITaxon:9913), goats (NCBITaxon:9925), buffalo (NCBITaxon:89462) and many other mammals; humans (NCBITaxon:9606 (Homo sapiens)) are accidental hosts.
  - Beesley et al. 2018 (PMID 28984428): *"In Europe, F. hepatica is mostly associated with disease in sheep, cattle and goats."*
- **Veterinary importance:**
  - more than 550–600 million ruminants infected;
  - about US$3–3.2 billion in losses a year, a mid-1990s estimate that is now dated ([PMC7078123](https://pmc.ncbi.nlm.nih.gov/articles/PMC7078123); [PMC11010171](https://pmc.ncbi.nlm.nih.gov/articles/PMC11010171));
  - losses come from deaths, condemned livers, and reduced milk, wool, meat output and fertility.
- **Comparative biology:**
  - sheep develop little protective immunity ([PMC8632118](https://pmc.ncbi.nlm.nih.gov/articles/PMC8632118));
  - rats acquire resistance after a first infection;
  - ITT sheep resist *F. gigantica* only (PMID 9066053; OMIA:001273-9940).
- **Breed:** Indonesian Thin Tail versus St Croix and Merino. No VBO IDs were looked up.
- **Orthologous genes:** not applicable.
- **Zoonotic transmission:** animals shed eggs, which develop in snails into metacercariae on plants, which humans then eat. There is no direct person-to-person spread.

---

## 15. Model organisms

- **Laboratory infection models:**
  - Mice: suitable for immunology but highly susceptible, with short survival. Kunming mice can also host *F. gigantica*.
  - Rats: Sprague-Dawley rats tolerate infection better and show acquired resistance ([PMC10090765](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10090765/), Parasitology 2022, animal-model review; PMID not retrieved).
  - Sheep and cattle: natural target-host models for vaccine and drug trials (PMIDs 13678633, 28984428).
- **What the models reproduce:**
  - liver migration tracks, eosinophilic inflammation, Th2 and M2 polarization (PMID 15618151), and fibrosis (PMID 27681524);
  - parasite growth programmes, studied with RNA-seq and proteomics ([PMC7797711](https://pmc.ncbi.nlm.nih.gov/articles/PMC7797711)).
- **Limitations:** mice die early and do not reproduce the chronic biliary disease well. Host susceptibility differs between species. Genetically engineered host models (knockout or humanized mice in MGI or IMPC) specific to fascioliasis were not found.
- **In-vitro models:** RAW 264.7 macrophages (PMID 15618151) and intestinal models of juvenile penetration ([PMC12462368](https://pmc.ncbi.nlm.nih.gov/articles/PMC12462368)).

---

## Key references (PMIDs checked in PubMed during this session)

| PMID | Reference |
|---|---|
| 29991363 | Mas-Coma et al., Parasitology 2018 (infection sources) |
| 19622408 | Mas-Coma et al., Adv Parasitol 2009 |
| 33273878 | Caravedo & Cabada 2020 |
| 10450437 | Esteban et al. 1999 (Bolivia) |
| 9270738 | Esteban et al. 1997 (Bolivia) |
| 22403322 | Lopez et al. 2012 (Peru, anaemia) |
| 22108757 | Fürst et al. 2012 (global burden) |
| 26808543 | Cabada et al. 2016 (triclabendazole failure) |
| 22607719 | Winkelhagen et al. 2012 (resistance, Netherlands) |
| 27049013 | Kelley et al. 2016 (resistance review) |
| 31638149 | Gandhi et al. 2019 (triclabendazole review) |
| 12534412 | Favennec et al. 2003 (nitazoxanide RCT) |
| 31553716 | Ramadan et al. 2019 (nitazoxanide after failure) |
| 15618151 | Donnelly et al. 2005 (thioredoxin peroxidase) |
| 32983184 | Ryan et al. 2020 (host-immune regulators) |
| 13678633 | Dalton et al. 2003 (cathepsin L) |
| 25887684 | Cwiklinski et al. 2015 (genome) |
| 17488926 | Espinoza et al. 2007 (Fas2-ELISA) |
| 15357080 | Mezo et al. 2004 (MM3 coproantigen ELISA) |
| 28984428 | Beesley et al. 2018 (Europe, ruminants) |
| 25287722 | Ashrafi et al. 2014 (travel medicine) |
| 18725803 | Marcos et al. 2008 (hepatobiliary flukes) |
| 31507248 | Taghipour et al. 2019 (ectopic fascioliasis) |
| 27681524 | Machicado et al. 2016 (fibrosis and cirrhosis) |

**Not confirmed by direct PubMed lookup:**
- PMID 9066053 (Roberts et al. 1997): taken from a PubMed URL in search results; the direct lookup returned no hit.
- PMID 17707482 (Zhou et al. 2008): taken from a PubMed mirror.
- PMID 31297760 (Mas-Coma chapter): taken from a PubMed URL in search results.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 45 |
| Resolved | 44 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 1 |
| Quoted claims found in source | 0 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 44 |
| On topic | 27 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `PMC:PMC7078123` (5 mentions) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMC:PMC5880117` *(abstract only)*: "required for virulence and modulation of the host immune response"
  - closest text in source: "Major proteins of the total NEJ secretome include proteases, protease inhibitors and anti-oxidants, and an array of immunomodulators that likely disarm host innate immune effector cells"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 96 |
| Resolved | 94 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 87 |
| Terms named correctly | 76 |
| Terms named as a **different** term | 1 |
| Terms whose name is worth a second look | 10 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `GO:0005576` (3 mentions) - the report calls it "extracellular region", "Subcellular level:** the main relevant compartment is extracellular"; GO calls it **extracellular region**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0001880` (2 mentions) - the report calls it "Eosinophilia", "Increased total eosinophil count"; HP calls it **Increased total eosinophil count**, and lists "Eosinophilia" among its other names
- `HP:0002910` (2 mentions) - the report calls it "Elevated hepatic transaminase"; HP calls it **Elevated circulating hepatic transaminase concentration**, and lists "Elevated transaminases" among its other names
- `HP:0003212` (3 mentions) - the report calls it "Increased serum IgE / Elevated circulating IgE", "Increased circulating IgE concentration"; HP calls it **Increased circulating IgE concentration**, and lists "Increased circulating IgE level" among its other names
- `HP:0030948` (2 mentions) - the report calls it "Elevated gamma-glutamyltransferase"; HP calls it **Elevated gamma-glutamyltransferase level**
- `CL:1000488` (2 mentions) - the report calls it "cholangiocyte / epithelial cell of bile duct", "cholangiocyte"; CL calls it **cholangiocyte**, and lists "epithelial cell of bile duct" among its other names
- `UBERON:0016479` (3 mentions) - the report calls it "Glisson's capsule / liver capsule", "capsule of liver"; UBERON calls it **capsule of liver**, and lists "glisson's capsule" among its other names
- `UBERON:0002097` (2 mentions) - the report calls it "skin", "skin of body"; UBERON calls it **skin of body**, and lists "skin" among its other names
- `CHEBI:94759` (2 mentions) - the report calls it "triclabendazole"; CHEBI calls it **6-chloro-5-(2,3-dichlorophenoxy)-2-(methylthio)-1H-benzimidazole**, and lists "Triclabendazole" among its other names
- `CHEBI:94807` (2 mentions) - the report calls it "nitazoxanide"; CHEBI calls it **acetic acid [2-[[(5-nitro-2-thiazolyl)amino]-oxomethyl]phenyl] ester**, and lists "Nitazoxanide" among its other names
- `NCBITaxon:9940` (3 mentions) - the report calls it "Ovis aries", "Hosts:** sheep"; NCBITaxon calls it **Ovis aries**, and lists "domestic sheep" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0001880` - called "Eosinophilia", "Increased total eosinophil count"
- `HP:0003212` - called "Increased serum IgE / Elevated circulating IgE", "Increased circulating IgE concentration"
- `GO:0005576` - called "extracellular region", "Subcellular level:** the main relevant compartment is extracellular"
- `CL:0000890` - called "alternatively activated macrophage", "M2 macrophage"
- `CL:1000488` - called "cholangiocyte / epithelial cell of bile duct", "cholangiocyte"
- `UBERON:0016479` - called "Glisson's capsule / liver capsule", "capsule of liver"
- `UBERON:0002097` - called "skin", "skin of body"
- `CHEBI:63918` - called "artesunate", "Artesunate"
- `NCBITaxon:9940` - called "Ovis aries", "Hosts:** sheep"
- `NCIT:C128387` - called "Fascioliasis", "Fasciolosis"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `DOID:885` (3 mentions), reported as "DOID"
- `OMIA:001273` (2 mentions)