---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-05T06:01:47.001040'
end_time: '2026-12-05T06:06:01.427554'
duration_seconds: 254.43
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Premature Ovarian Failure 23
  mondo_id: MONDO:0958035
  category: Mendelian
  causal_genes: MEIOB
  omim_id: OMIM:620686
  synonyms: POF23; MEIOB-related premature ovarian insufficiency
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
  web_search_requests: 14
  num_turns: 24
  total_cost_usd: 1.1437659900000001
  session_id: 688fdf69-43bb-41fb-97fc-37831347d33c
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 38
  retrieval_calls: 36
  assistant_text_blocks: 2
citation_count: 16
reference_validation:
  total_references: 15
  verified: 15
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 3
  quotes_valid: 2
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMC:PMC13714545
  relevance_assessed: 15
  on_topic: 13
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 2
  verified: 1
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 0
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0958035
    reported_labels:
    - listed on MedGen
    ontology_label: premature ovarian failure 23
  unresolvable_prefixes:
  - OMIM
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Premature Ovarian Failure 23
- **MONDO ID:** MONDO:0958035 (if available)
- **Causal gene(s):** MEIOB
- **OMIM:** OMIM:620686
- **Synonyms:** POF23; MEIOB-related premature ovarian insufficiency
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Premature Ovarian Failure 23** covering all of the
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

I'm still gathering primary sources. Next I'm pulling the full text of the key MEIOB papers so I can get exact quotes and variant details.

# Premature Ovarian Failure 23 (POF23; MEIOB-related POI): research report

**Scope.** This report covers the disease with MONDO:0958035 / OMIM:620686, caused by **biallelic MEIOB variants (16p13.3)**. MEIOB is the meiosis-specific, OB-fold–containing ssDNA-binding protein; its OMIM gene entry is 617670. Do not confuse it with *MEIOSIN*, which is a different POI gene. "MEIOB-related POI" here includes every published woman with biallelic MEIOB loss of function and POI or diminished ovarian reserve.

**How the sources were checked.** PubMed eutils and OMIM pages could not be fetched: OMIM returned 403 and PubMed returned a bot-check page. The facts below come from full texts read on PMC, the NCBI MedGen record, and search-result abstracts. Each section says where something could not be retrieved.

**Ontology IDs.** HP, GO, CL, UBERON, NCIT and CHEBI terms are given **by label only**. I could not retrieve their numeric IDs in this session, so they need to be looked up before curation.

---

## 1. Disease information

**Overview.** OMIM/MedGen define POF23 as "characterized by female infertility due to reduction of ovarian reserve." After normal menarche, patients develop oligomenorrhea and then secondary amenorrhea (Caburet et al., 2019) ([MedGen C5882747](https://www.ncbi.nlm.nih.gov/medgen/C5882747)). The OMIM gene–phenotype table lists it as "16p13.3 Premature ovarian failure 23 AR 3 620686 MEIOB 617670" ([search result for OMIM 620686](https://https.ncbi.nlm.nih.gov/medgen/1845723)).

**Identifiers**

| Resource | ID |
|---|---|
| OMIM (phenotype) | 620686 |
| OMIM (gene MEIOB) | 617670 ([PMC7233647 table](https://pmc.ncbi.nlm.nih.gov/articles/PMC7233647/table/T2)) |
| MONDO | MONDO:0958035 (listed on MedGen) |
| MedGen / UMLS CUI | UID 1845723 / C5882747 |
| LOVD disease | #07136 ([LOVD](https://databases.lovd.nl/shared/diseases/07136)) |
| NCBI Gene | 254528 ([GTR](https://ncbi.nlm.nih.gov/gtr/genes/254528)) |
| Orphanet | No gene-specific entry found. It falls under the general POI concept. |
| ICD-10 / ICD-11 / MeSH | No specific code exists. Use the general POI concepts: ICD-10 E28.3 "primary ovarian failure" and MeSH "Primary Ovarian Insufficiency". These codes were not retrieved in this session. |
| HGNC ID | Not retrieved |

**Synonyms.** POF23; MEIOB-related premature ovarian insufficiency/failure; primary ovarian insufficiency due to MEIOB deficiency.

**Allelic male disorder.** Spermatogenic failure 22 (SPGF22, OMIM 617706) is "male infertility due to spermatocyte maturation arrest resulting in cryptozoospermia or azoospermia," and is autosomal recessive ([MedGen C4540179](https://ncbi.nlm.nih.gov/medgen/C4540179); [LOVD #06302](https://databases.lovd.nl/shared/diseases/06302)).

**Source of the evidence.** All of it comes from individual patients and families in case reports and cohort exome studies, aggregated in OMIM, MedGen and LOVD. There are no EHR-scale or registry data.

---

## 2. Etiology

### Causal factors
The disease is purely genetic: homozygous loss-of-function MEIOB variants. These include splice-site, frameshift and nonsense variants. Most have been found in consanguineous families:
- Caburet et al. 2019 (PMID 31000419; [PMC6491878](https://pmc.ncbi.nlm.nih.gov/articles/PMC6491878/)): a consanguineous Arab family in which the parents were double first cousins.
- Wang et al. 2022 (PMID 35991565; [PMC9388730](https://pmc.ncbi.nlm.nih.gov/articles/PMC9388730/)): consanguineous Han Chinese families.
- Rezaei et al. 2024 (PMID 39545410; [PMC11563684](https://pmc.ncbi.nlm.nih.gov/articles/PMC11563684/)): an Egyptian woman whose variant lay in a 3.5 Mb run of homozygosity.

### Risk factors
- **Genetic:** biallelic deleterious MEIOB variants, and parental consanguinity. Caburet et al. estimated from gnomAD (cumulative MAF 0.01349 across 149 predicted-damaging variants) that about **1 woman in 11,000** would be biallelic for damaging MEIOB variants (PMC6491878). This is a computational estimate, not an observed prevalence.
- **Environmental:** none described for MEIOB specifically.

### Protective factors and gene–environment interactions
No studies found for this disease.

---

## 3. Phenotypes

**HPO annotations on MedGen** (HP IDs were not shown on the page) ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/C5882747)):
- Female infertility
- Oligomenorrhea
- Secondary amenorrhea
- Reduced antral follicle count
- Elevated circulating FSH
- Decreased circulating anti-Müllerian hormone

**Patient-level data.** Seven published women: 2 sisters (Caburet), 3 women (Wang), 1 (Rezaei) and 1 (Almatrafi). The Caburet and Wang women have detailed data; the Rezaei and Almatrafi women have limited data.

| Phenotype (suggested HPO label) | Type | Onset / course | Evidence (frequency among the 5 detailed women) |
|---|---|---|---|
| Female infertility (primary or secondary) | Symptom | 20s | 5/5. Wang family I proband: "primary infertility" at 28; family II proband: infertile 2 years after marriage (PMC9388730). |
| Normal menarche / normal puberty | Negative finding | Menarche at 14–15 | Caburet III-11 at 14; Wang I proband at 15 with normal periods. |
| Oligomenorrhea | Sign | Teens–20s, progressive | Caburet III-11 at 16, III-10 at 24; Wang I proband. |
| Secondary amenorrhea | Sign | By 19 in Caburet III-11 | Menses returned on hormone replacement and stopped when it was withdrawn (PMC6491878). |
| Elevated circulating FSH | Lab | Rising with age | Caburet: 25.4 IU/L at 25 (III-10); 22.7 rising to 48.8 IU/L (III-11). Wang: 38.44 and 29.88 IU/L. |
| Elevated LH | Lab | — | 46.4 IU/L (Caburet III-11, age 30) |
| Low estradiol | Lab | — | 0.149 nmol/L (Caburet III-11) |
| Decreased AMH | Lab | Present by the 20s | 0.22; <0.1; 0.098; 0.4; 0.092 ng/mL. Rezaei: "2 times ≤0.2 ng/mL". |
| Reduced antral follicle count | Imaging | — | AFC 3 and 0 (Caburet). Wang: "a small follicle in the left ovary, and no follicles in the right"; family II: one follicle per ovary. |
| No response to gonadotropin stimulation | Clinical | — | High-dose gonadotropins gave no follicles in Caburet III-11. Three failed ICSI cycles in the Rezaei patient. |
| Hydatidiform mole (complete) | Pregnancy outcome | — | Caburet proband: molar pregnancy at 20. Rezaei proband: 1 complete hydatidiform mole. |
| Recurrent spontaneous abortion | Pregnancy outcome | — | Rezaei: "6 early MCs". Caburet proband: a very early spontaneous loss. |
| Uterine septum | Possibly incidental | — | Caburet proband only, surgically removed. Not established as part of the disease. |

Overall, the reported phenotype is **post-pubertal, progressive loss of ovarian reserve** in the 20s, with normal puberty and **no extragonadal features**. Two independent families also had molar pregnancy and/or early pregnancy loss before ovarian failure. This fits a recent cohort review's statement that biallelic MEIOB variants "consistently associate[d] … with … infertility, recurrent pregnancy loss including molar pregnancy and subsequent progression to POI" ([PMC13714545](https://pmc.ncbi.nlm.nih.gov/articles/PMC13714545); full text not accessible, quote taken from the search snippet).

**Quality of life.** No MEIOB-specific data. The main burdens are infertility and the effects of estrogen deficiency, as in general POI (see §11).

---

## 4. Genetic and molecular information

**Gene.** MEIOB (meiosis specific with OB-fold; alias C16orf73), at 16p13.3. NCBI Gene 254528; OMIM 617670. The protein has three OB-fold domains:
- OBCD2 (aa 167–272) binds ssDNA/RPA.
- OBCD3 (aa 294–450) is the SPATA22-interaction domain (Wang 2022, PMC9388730).

**Variants reported in women** (transcript NM_001163560)

| Variant | Class | Zygosity | Phenotype | Ref |
|---|---|---|---|---|
| c.1218G>A, last base of exon 12; p.Cys345Trpfs*8; chr16:g.1839255C>T (hg38); rs1010446295 | Splice → exon 12 skipping → frameshift | Hom | POI in 2 sisters, plus a molar pregnancy | PMID 31000419 |
| c.258_259del (p.C86fs) together with c.1072_1073del (p.M358fs), in cis | Frameshift | Hom | POI in 2 sisters | PMID 35991565 |
| c.814C>T, p.Arg272* | Nonsense | Hom | POI (Chinese); and 6 miscarriages, 1 complete mole and low AMH (Egyptian) | PMID 35991565; 39545410 |
| c.683-1G>A | Canonical splice | Hom | NOA and POI in one family (Wu et al. 2021) | Cited in PMC9388730; primary paper not retrieved |
| c.520G>A, p.Val174Met | Missense | Hom (per the search summary) | POI, Saudi | Almatrafi et al., Biomedicines 2024 ([PMC11048260](https://pmc.ncbi.nlm.nih.gov/articles/PMC11048260)). Variant details not verified in full text; treat as a VUS. |

**Variants reported only in men (SPGF22).** These come from Table 1 of Wang 2022:
- c.191A>T p.N64I (Gershoni 2017)
- c.1098del p.S366fs: "a novel homozygous frame-shift mutation … in three azoospermic patients from two different families", predicted to lack the C-terminal DNA-binding domain (Gershoni 2019, PMID 30838384)
- c.897_1431del (Krausz 2020)
- c.1118_1121del (Kherraf 2022)
- heterozygous missense variants in men with oligozoospermia (Cannarella 2021), which are of uncertain significance

**Classification and population frequency.** ClinVar/ACMG classifications were not retrieved. c.1218G>A has gnomAD MAF 0.000018, with 4 heterozygotes and 0 homozygotes, and is absent from the GME Middle Eastern Variome (PMC6491878).

**Origin and functional effect.**
- All variants are germline.
- They are loss of function. The c.1218G>A truncated protein is stable (no NMD was seen in leukocyte RNA), but it is "barely co-immunoprecipitated" with SPATA22 and does not reach DNA double-strand breaks (PMC6491878).
- The Wang 2022 mutants were all truncated. "MEIOB was not located in the nucleus when cells were transfected with the mutant constructs," and "all these variants lost the function of MEIOB" (PMC9388730).

**Other genetic layers.** No modifier genes, epigenetic data or chromosomal abnormalities are described. A normal 46,XY karyotype is reported for the men; the women's karyotypes are not reported.

---

## 5. Environmental information
None are known or applicable. No toxins, lifestyle factors or infectious agents have been implicated.

---

## 6. Mechanism and pathophysiology

**Causal chain**

1. A biallelic MEIOB LoF variant (splice, frameshift or nonsense) **results in** a truncated MEIOB missing OBCD3, or in no protein (human, in vitro: PMID 31000419, 35991565).
2. Truncated MEIOB **fails to** bind SPATA22 and fails to be recruited to RPA-coated ssDNA at DSBs (HeLa/HEK293/CHO assays). In mice, MEIOB and SPATA22 stabilise each other on chromatin, so loss of one **leads to** loss of the complex ([Luo 2013, PMID 24240703](https://pubmed.ncbi.nlm.nih.gov/24240703/); search-result abstract).
3. Without the MEIOB–SPATA22–RPA complex on resected ssDNA, the RAD51/DMC1 recombinase foci that load normally at leptotene **are not maintained** (~70% lost by mid-zygotene). MEIOB is "dispensable for the initial loading of recombinases" but "required to maintain a proper number of RAD51 and DMC1 foci beyond the zygotene stage" (Souquet 2013, PMID 24068956; mouse).
4. Failed stabilisation of strand invasion and second-end capture **results in** unrepaired DSBs (persistent γH2AX), failed homologous synapsis (incomplete SYCP1/SYCP3), and no crossovers (no MLH1 foci) (mouse).
5. The meiotic prophase checkpoint **triggers** oocyte apoptosis. In Meiob−/− female mice this rises from 18.5 dpc, with oocyte loss from 3 dpp and no germ cells by 10 dpp (Souquet 2013; these details are from a model-extracted summary and not verbatim-verified).
   - **Branch, human:** the human ovary is not completely depleted. Women reach normal menarche and have a few residual follicles, so in humans a small primordial follicle pool forms and is then exhausted early. This is *inferred* from patient AMH/AFC values, not demonstrated.
6. **Branch, inferred.** Oocytes that escape the checkpoint with meiosis I defects may produce empty or aneuploid eggs. This would explain early pregnancy loss and androgenetic complete hydatidiform moles. Rezaei et al. propose that defects in "meiotic synapsis and recombination" underlie androgenetic moles (PMID 39545410), but they did not genotype the mole from the MEIOB patient.
7. The depleted follicle pool **results in** low AMH and AFC, loss of estradiol/inhibin feedback, high FSH/LH, and oligo- then secondary amenorrhea and infertility (human clinical data).

**Detail by category**
- **Protein dysfunction:** MEIOB is an RPA1 paralog with ssDNA binding and 3′→5′ exonuclease activity (Luo 2013). MEIOB and SPATA22 form an obligate complex that interacts with RPA through OBCDs and compacts RPA-coated ssDNA (bioRxiv 358242, later published in *DNA Repair* 2021; [hal-03778079](https://hal.archives-ouvertes.fr/hal-03778079)).
- **Pathways:** meiotic homologous recombination and DSB repair. No signalling pathways (Wnt, MAPK, etc.) are implicated.
- **Expression:** mouse fetal ovary (12.5–15.5 dpc peak) and postnatal testis. In human fetal gonads, MEIOB is detected in the ovary only, from 14 weeks post-fertilization (Souquet 2013). The key window for the female disease is therefore **fetal prophase I**.
- **Immune, metabolic and epigenetic involvement:** none reported. There are no omics or single-cell data specific to this disease.
- **Suggested GO terms (labels):** reciprocal meiotic recombination; meiotic DNA double-strand break processing/repair; synaptonemal complex assembly; single-stranded DNA binding; 3′-5′ exonuclease activity; oocyte apoptotic process.
- **Suggested CL terms:** oocyte; primary oocyte; spermatocyte; granulosa cell (secondary).

---

## 7. Anatomical structures
- **Primary organ:** ovary, affected bilaterally (follicle depletion in both ovaries).
- **Secondary:** the hypothalamic–pituitary–gonadal axis (high gonadotropins), and the estrogen-dependent tissues (bone, cardiovascular system, urogenital tract) through hypoestrogenism. This is inferred from general POI and has not been documented in MEIOB patients. The uterus was normal on imaging (Caburet).
- **Body systems:** reproductive and endocrine.
- **Cells:** oocytes in primordial and antral follicles.
- **Subcellular:** nucleus, chromosome axes and meiotic recombination foci. Suggested GO CC labels: condensed nuclear chromosome; nucleus.
- **Suggested UBERON labels:** ovary; ovarian follicle; testis (male allelic disorder).

---

## 8. Temporal development
- **Onset:** the lesion is congenital (fetal meiosis), but symptoms start after puberty. Menarche is normal; oligomenorrhea begins at 16–24 and amenorrhea by about 19–28.
- **Course:** insidious and progressive (FSH rose from 22.7 to 48.8 IU/L in one patient) and lifelong. There are no formal stages.
- **Remission:** spontaneous remission has not been reported. Menses return only with HRT.
- **Critical window:** any residual oocytes exist only in the 20s, which matters for fertility preservation (see §12–13).

---

## 9. Inheritance and population
- **Inheritance:** autosomal recessive (OMIM). Heterozygous parents and an unaffected sister were fertile. Meiob+/− mice have no reproductive change.
- **Penetrance in women:** complete in all reported biallelic LoF women (n≈7). The phenotype varies from POI with residual follicles to recurrent loss or mole with low AMH.
- **Same genotype, different sex:** the same variant causes NOA in men (c.1072_1073del; c.683-1G>A).
- **Anticipation and germline mosaicism:** none reported.
- **Consanguinity:** present in nearly all families.
- **Founder effects:** none established. The same c.814C>T variant was found in a Chinese and an Egyptian patient, which suggests a recurrent variant rather than a founder.
- **Prevalence:** unknown, ultra-rare (fewer than 10 women published). POI overall affects about 1–3% of women under 40 (PMC6491878).
- **Populations reported:** Arab (Israel), Han Chinese, Egyptian, Saudi.
- **Sex:** this entry is female-only by definition. The allelic male disorder is SPGF22.

---

## 10. Diagnostics
- **Clinical criteria:** the ESHRE/ASRM/CRE-WHiRL/IMS 2024 guideline requires oligo/amenorrhea for at least 4 months and states that "only one elevated FSH >25 IU" is needed, with AMH as an adjunct if the diagnosis is uncertain (PMID 39660328 / 39647506; [ASRM PDF](https://asrm.org/globalassets/_asrm/practice-guidance/practice-guidelines/pdf/evidence-based-guideline-premature-ovarian-insufficiency.pdf)). The 4-month duration is standard guideline wording; only the FSH criterion was retrieved here.
- **Laboratory tests:** FSH, LH, estradiol, AMH and inhibin. Exclude other causes with TSH and prolactin (both normal in Caburet), karyotype, FMR1 premutation testing, and adrenal/thyroid autoantibodies.
- **Imaging:** transvaginal ultrasound to measure AFC.
- **Genetic testing:**
  - Exome sequencing or a POI gene panel. Large cohorts give a genetic diagnosis in 23.5% of 1,030 patients (Ke et al., *Nat Med* 2023, doi 10.1038/s41591-022-02194-3), with meiosis/HR genes making up the largest share. A 375-patient cohort reached a 29.3% yield (Heddar et al., *eBioMedicine* 2022;84:104246).
  - Make sure panels include MEIOB.
  - Splice variants need RNA work: a minigene assay or leukocyte "illegitimate" transcripts confirmed exon skipping for c.1218G>A.
  - CMA, FISH, mtDNA and repeat-expansion testing are not applicable to MEIOB itself, apart from FMR1 testing in the work-up of POI.
- **Differential diagnosis:**
  - Other meiotic POI genes: STAG3, SYCE1, MCM8/9, HFM1, MSH4, SPIDR and BRCA2. The closest phenocopy is SPATA22, the obligate partner.
  - Turner syndrome and FMR1 premutation.
  - Autoimmune and iatrogenic POI.
  - For the recurrent mole presentation: NLRP7/KHDC3L recurrent moles.
- **Screening:** no newborn screening. Carrier and cascade testing are possible in consanguineous families.

---

## 11. Outcome and prognosis
- **Survival:** no data. Life expectancy is not expected to be shortened beyond the general risks of POI. In POI overall, untreated estrogen deficiency raises cardiovascular and bone risks (ESHRE 2024). This has not been documented for MEIOB patients.
- **Morbidity:** infertility with essentially no response to stimulation; pregnancy loss and molar pregnancy, which carries a risk of gestational trophoblastic neoplasia; hypoestrogenic symptoms.
- **Recovery:** spontaneous recovery of ovarian function has not been reported.
- **Prognostic markers:** AMH and AFC show how much ovarian reserve is left. There are no validated MEIOB-specific markers.

---

## 12. Treatment
No disease-specific therapy exists. Management follows the general POI guideline (ESHRE 2024):
- **Hormone replacement therapy** (estradiol plus a progestogen) until the average age of natural menopause. This restored menses in Caburet III-11. A combined oral contraceptive is an alternative.
  - NCIT label: Hormone Replacement Therapy. CHEBI labels: estradiol; progesterone.
- **Fertility:**
  - Ovarian stimulation fails (no follicles after high-dose gonadotropins; 3 failed ICSI cycles).
  - **Oocyte donation with IVF** is the realistic option. NCIT label: In Vitro Fertilization.
  - Note: the partner of the man with MEIOB-related NOA conceived with donor sperm (PMC9388730).
- **Supportive care:** bone health (calcium, vitamin D, weight-bearing exercise) and psychological support.
- **Molar pregnancy:** suction evacuation and hCG surveillance.
- **Gene, cell and RNA therapies:** none. No MEIOB clinical trials were found. Pharmacogenomics is not applicable.

---

## 13. Prevention
- **Primary prevention:** carrier testing and genetic counselling in consanguineous families. Preimplantation or prenatal testing is possible once the familial variants are known.
- **Secondary prevention:** early genetic diagnosis of at-risk sisters (25% recurrence risk) while some ovarian reserve remains. This would allow **oocyte or embryo cryopreservation** in the late teens or early 20s, but its efficacy in MEIOB patients is unproven. Oocytes from these women may carry meiotic defects (see the mole and pregnancy-loss phenotype), which is a caveat inferred from the mechanism.
- **Tertiary prevention:** HRT to prevent osteoporosis and cardiovascular effects, and hCG follow-up after a mole.
- **Vaccines and public-health measures:** not applicable.

---

## 14. Other species and natural disease
No naturally occurring MEIOB disease is reported in animals; OMIA was not searched successfully. MEIOB is conserved across vertebrates as an RPA1 paralog that partners with SPATA22, and meiosis uses this pair alongside RPA, as it uses DMC1 alongside RAD51 (Souquet 2013). Ortholog Gene IDs were not retrieved.

---

## 15. Model organisms
- **Mouse Meiob knockout (Souquet 2013, PMID 24068956):**
  - Exons 2–8 were deleted, leaving no Meiob mRNA in adult testis.
  - Both sexes are sterile ("produced no offspring" over 4 months).
  - Meiocytes arrest at a "zygotene/pachytene-like stage", with persistent γH2AX and early loss of RAD51/DMC1 foci.
  - "no cell with complete synapsis" in testis; no MLH1 foci.
  - Female oocyte loss is perinatal (from 3 dpp; none by 10 dpp).
  - Heterozygotes are normal.
- **Independent knockout (Luo et al. 2013, *Nat Commun*, PMID 24240703):** "Meiob-null mouse mutants exhibit a failure in meiosis and sterility in both sexes." This paper also showed the MEIOB–SPATA22 interdependence.
- **Related model:** Spata22 knockouts give the same picture ([PMC3891831](https://pmc.ncbi.nlm.nih.gov/articles/PMC3891831)).
- **How well the mouse matches the human disease:** the mouse reproduces the meiotic defect and sterility, but its ovarian failure is more severe and earlier: no follicles survive in juveniles, whereas women have normal menarche and some residual follicles. This may reflect differences between species in checkpoint stringency or in hypomorphic residual activity (inferred).
- **Not available:** a knock-in mouse for a patient allele, human iPSC or ovarian organoid models.
- **Resources:** MGI and IMSR, which were not queried here.

---

## Main evidence items (PMIDs)

| Source | Evidence type | PMID / ID |
|---|---|---|
| Caburet et al. 2019, *EBioMedicine* 42:524 | Human genetics + in vitro; first POI family | 31000419 |
| Wang et al. 2022, *Front Genet* 13:936264 | Human genetics + in vitro; 3 Chinese families | 35991565 |
| Rezaei et al. 2024, *J Clin Invest* 134:e170669 | Human; recurrent mole and miscarriage | 39545410 |
| Gershoni et al. 2019, *Hum Reprod* 34:666 | Human male (SPGF22) | 30838384 |
| Souquet et al. 2013, *PLoS Genet* 9:e1003784 | Mouse KO, expression | 24068956 |
| Luo et al. 2013, *Nat Commun* | Biochemistry, mouse KO | 24240703 |
| ESHRE/ASRM 2024 POI guideline | Clinical guideline | 39660328 / 39647506 |
| Ke et al. 2023 *Nat Med*; Heddar et al. 2022 *eBioMedicine*; Almatrafi et al. 2024 *Biomedicines* | Cohort exome studies | PMIDs not retrieved; DOIs/PMC IDs given above |

**Gaps:**
- The OMIM full text, ClinVar classifications, HGNC ID and the numeric ontology IDs could not be retrieved.
- The Wu et al. 2021 primary paper and the Saudi variant details were not verified in full text.
- Mouse oocyte-loss timings come from a model-extracted summary rather than verbatim text.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 15 |
| Resolved | 15 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 3 |
| Quoted claims found in source | 2 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 15 |
| On topic | 13 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMC:PMC13714545` *(abstract only)*: "consistently associate[d] … with … infertility, recurrent pregnancy loss including molar pregnancy and subsequent progression to POI"
  - closest text in source: "Although next-generation sequencing (NGS) has expanded the list of POI-associated genes, most cases remain unexplained, and the clinical diagnostic value of gene panels is still insufficiently assessed"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 2 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Terms whose name was checked | 1 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0958035` (2 mentions) - the report calls it "listed on MedGen"; MONDO calls it **premature ovarian failure 23**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`.