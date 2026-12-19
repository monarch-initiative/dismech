---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-06T15:39:46.330180'
end_time: '2026-12-06T15:41:50.112846'
duration_seconds: 123.78
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Radiation Proctitis
  mondo_id: MONDO:0019084
  category: Complex
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: radiation-induced proctitis; radiation proctopathy; chronic radiation
    proctitis; pelvic radiation disease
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
  web_search_requests: 18
  num_turns: 23
  total_cost_usd: 1.0250977000000003
  session_id: dd59467b-d697-471a-a369-1a375a801c5e
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 22
  retrieval_calls: 19
  assistant_text_blocks: 2
citation_count: 38
reference_validation:
  total_references: 33
  verified: 33
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 4
  quotes_valid: 0
  quotes_unsupported: 4
  unsupported_quote_references:
  - PMID:34788934
  - PMC:PMC8831406
  - PMC:PMC4575375
  - PMC:PMC3952553
  quotes_not_checkable: 1
  relevance_assessed: 33
  on_topic: 26
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 30
  verified: 28
  not_found: 2
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.067
  labels_checked: 6
  labels_matching: 2
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0019084
    reported_labels:
    - MONDO
    ontology_label: radiation proctitis
  labels_variant: 3
  unresolved_terms:
  - HP:0100567
  - GO:0090763
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Radiation Proctitis
- **MONDO ID:** MONDO:0019084 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** radiation-induced proctitis; radiation proctopathy; chronic radiation proctitis; pelvic radiation disease
- **Category:** Complex

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Radiation Proctitis** covering all of the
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

Searching for the remaining evidence: trial results, epidemiology, mechanisms, prevention, and ontology codes.

**Scope:** This report covers radiation proctitis (MONDO:0019084, as given). It is a **complex disease caused by the environment, not by a gene**. The cause is ionizing radiation to the rectum, usually during pelvic radiotherapy. **No causal gene exists.** "Causal gene(s): not recorded" is correct. Some germline variants change susceptibility; these are described in §2 and §4.

**Limits of this report:** My PubMed E-utilities calls were blocked, so all evidence below comes from web search results. I have only cited PMIDs that appeared in what I retrieved. Where none appeared, I give the URL or DOI. I could not open most full texts, so the quoted passages are text from search results or abstracts, not checked full-text quotes. I could not confirm the MONDO ID, MeSH or Orphanet identifiers.

---

## 1. Disease information

**Overview.** Radiation proctitis is inflammation and damage of the rectal lining caused by radiation therapy. It is described as "one of the most common complications of radiation to the pelvis" (Dahiya et al., *Clin Endosc* 2021, PMID 34788934; https://pmc.ncbi.nlm.nih.gov/articles/PMC8831406).

There are two forms:
- **Acute:** during radiotherapy or within about 3 months, driven by injury to the epithelium (the lining cells).
- **Chronic (CRP):** "a relatively frequent late (after 3–6 months) side effect that affects 5–20% of cancer patients" (https://pmc.ncbi.nlm.nih.gov/articles/PMC4575375).

**Identifiers**

| System | ID | Status |
|---|---|---|
| ICD-10 / ICD-10-CM | **K62.7** Radiation proctitis. Code the cause with W88.- (radiation type) or Y84.2 (radiotherapy) | Retrieved (https://www.aapc.com/codes/icd-10-codes/K62.7; https://gesund.bund.de/en/icd-code-suche/k62-7) |
| ICD-11 | DB33.42 | From a third-party crosswalk only; not checked against WHO |
| MONDO | MONDO:0019084 | As given; not independently checked |
| MeSH | Probably Proctitis plus Radiation Injuries, as a combined concept | Not retrieved |
| OMIM / Orphanet | None expected for an acquired toxicity | Not applicable |

**Synonyms:** radiation proctopathy, radiation-induced proctitis, chronic radiation proctitis, hemorrhagic radiation proctitis, actinic proctitis, pelvic radiation disease. The term "proctopathy" is used because chronic disease is mainly vascular and fibrotic rather than inflammatory (Cochrane CD003455).

**Data source type:** Aggregated disease-level knowledge from clinical cohorts, trials and reviews.

## 2. Etiology

**Cause.** Ionizing radiation to the rectum. This is most often external-beam radiotherapy or brachytherapy for prostate, cervical, endometrial, rectal, anal or bladder cancer.
- In a Singapore series of 77 patients, the underlying cancers were gynecologic in 63.6%, prostate in 18.2% and colorectal in 15.6% (PMID 20505910).

**Treatment-related risk factors (dose and technique).** A QUANTEC-era review reports that "the volume of rectum receiving ≥60 Gy is consistently associated with the risk of Grade ≥2 rectal toxicity or rectal bleeding" (https://pmc.ncbi.nlm.nih.gov/articles/PMC3952553).
- V70 (the share of the rectum receiving at least 70 Gy) was the dose measure that stayed significant in multivariate analysis in one study.
- Suggested limits are V70 <25% and V75 <5%, and V70 <15% for patients who had prior abdominal or pelvic surgery.
- A 2024 study of the rectal wall proposed V70 ≤5%, ideally ≤1% (*Front Oncol* 2024, https://www.frontiersin.org/articles/10.3389/fonc.2024.1371384/full).

**Patient-related risk factors.** The same QUANTEC review lists: diabetes mellitus, hemorrhoids, inflammatory bowel disease, older age, androgen deprivation therapy, rectal size, prior abdominal surgery, and severe acute rectal toxicity (PMC3952553). My searches did not turn up evidence on anticoagulation as a risk factor.

**Genetic risk factors (polygenic, small effects).**
- A GWAS found a locus at **11q14.3** (rs7120482 and rs17630638) linked to rectal bleeding after prostate radiotherapy. Combined p values were 5.4×10⁻⁸ and 6.9×10⁻⁷ (PMID 23719583).
- The Radiogenomics Consortium meta-analysis pooled 6 GWAS (n=3,871 men of European ancestry). It found **rs17055178** associated with rectal bleeding (P=6.2×10⁻¹⁰) (Kerns et al., *JNCI* 2019, doi:10.1093/jnci/djz075; PMC7019089; the PMID appears to be 31095341 from a Weill Cornell listing).
- A high polygenic risk score for prostate cancer itself did **not** raise the risk of late radiotherapy toxicity (PMC5036513).

**Protective factors**
- **Environmental:** rectal spacers and image-guided, conformal techniques (see §13).
- **Genetic:** none identified.

**Gene–environment interaction.** All of the genetic risk only shows up after radiation exposure. Radiogenomic polygenic risk models are the main gene–environment framework, but none is validated for clinical use.

## 3. Phenotypes

Frequencies are mostly not standardized. Population studies report a prevalence range from 1% (bleeding) to 59% (anal bleeding for more than 12 months) (https://pmc.ncbi.nlm.nih.gov/articles/PMC10452492/).

| Phenotype | Suggested HPO term | Notes |
|---|---|---|
| Rectal bleeding / hematochezia | HP:0002573 Hematochezia | Most common chronic symptom; caused by telangiectasias |
| Diarrhea | HP:0002014 | Mainly acute |
| Tenesmus | HP:0410328 *(verify)* | Acute and chronic |
| Fecal urgency | HP:0012701 *(verify)* | |
| Fecal incontinence | HP:0002607 | Chronic; reduced rectal compliance |
| Mucus discharge | HP:0012702 *(verify)* | |
| Rectal pain | HP:0410357 *(verify)* | |
| Iron-deficiency anemia | HP:0001891 | From chronic bleeding |
| Rectal stricture | HP:0040131 *(verify)* | Late |
| Rectal ulcer / fistula (rectovaginal, rectourinary) | HP:0100567, HP:0000143 *(verify)* | Severe late complications |

**Quality of life.** About half of patients who have abdominal or pelvic radiation develop some chronic intestinal dysfunction (Hauer-Jensen et al., *Nat Rev Gastroenterol Hepatol* 2014; PMC4346191). The HOT2 trial measured burden with the IBDQ bowel and rectal-bleeding scores.

## 4. Genetic and molecular information

- **Causal genes, pathogenic variants, ClinVar classifications and chromosomal abnormalities:** none. This is an acquired injury.
- **Susceptibility SNPs:** rs7120482 and rs17630638 (11q14.3), and rs17055178 (see §2). These are germline common variants of small effect.
- **Somatic radiation damage:** p53 (gene *TP53*) signaling is central. Mice with p53 deleted only in endothelial cells were highly susceptible to delayed radiation enteropathy but not to the acute GI syndrome (PMC6776243).
- **Epigenetics:** no disease-specific data were retrieved.

## 5. Environmental information

- **Main exposure:** ionizing radiation — photons, protons or brachytherapy. It is the necessary cause.
- **Modifiers:** concurrent chemotherapy, androgen deprivation therapy and prior surgery (PMC3952553).
- **Infectious agents:** none are causal.
- **Microbiota (association only):** gut microbiota differences were linked to hemorrhage in 32 women with CRP, studied by 16S V4 sequencing (Liu et al., *Front Oncol* 2021; doi:10.3389/fonc.2021.637265). Mouse studies show microbial shifts that grow larger between 2 and 6 weeks after irradiation (PMC8573182).

## 6. Mechanism and pathophysiology

**Causal chain**
1. Radiation deposits energy in the rectal wall. This **leads to** DNA double-strand breaks and reactive oxygen species (demonstrated).
2. DNA damage **activates** the DNA damage response and p53 signaling. Bulk RNA-seq in mice shows this within 4 hours to 1 day after a single 25 Gy dose (BMC Genomics 2022, PMC9178886; GEO GSE198331).
3. **Branch A (acute):** crypt stem and progenitor cells die or stop dividing. This **results in** a breakdown of the epithelial barrier, mucosal inflammation and acute symptoms such as diarrhea and tenesmus (PMC1850827).
4. **Branch B (chronic):** endothelial cells are injured. This **leads to** loss of thromboresistance, more chemokine and adhesion-molecule expression, and thrombomodulin deficiency, which is kept going by cytokine feedback (PMC4172610). Endothelial p53 deletion is sufficient to make delayed injury worse (PMC6776243), which demonstrates the endothelium's role.
5. The vascular injury **results in** obliterative endarteritis, ischemia and chronic hypoxia. Hypoxia then drives fragile new vessels (telangiectasias). This step is inferred from histology and from the rationale for hyperbaric oxygen.
6. TGF-β1 signaling **promotes** fibroblast activation and endothelial-to-mesenchymal transition. In rats, raising TGF-β1 increased fibrosis-related gene expression in irradiated intestine (PMC3723823). In mice, genes for extracellular matrix organization and vessel development rise by weeks 2 to 8 (PMC9178886).
7. Fibrosis plus fragile vessels **result in** chronic bleeding, strictures, reduced rectal compliance and incontinence, and in severe cases ulceration and fistula.
8. Dysbiosis may **worsen** inflammation and bleeding. This is associative, not demonstrated as causal.

**Suggested GO terms:** DNA damage response (GO:0006974); intrinsic apoptotic signaling by p53 class mediator (GO:0072332); inflammatory response (GO:0006954); angiogenesis (GO:0001525); extracellular matrix organization (GO:0030198); transforming growth factor beta receptor signaling pathway (GO:0007179); endothelial to mesenchymal transition (GO:0090763).

**Suggested CL terms:** intestinal crypt stem cell (CL:0002250); enterocyte of colon (CL:0011108); endothelial cell (CL:0000115); fibroblast (CL:0000057); myofibroblast (CL:0000186); macrophage (CL:0000235).

**Omics:**
- Bulk RNA-seq in mice: GSE198331.
- No single-cell or spatial transcriptomic study specific to radiation proctitis was found.

## 7. Anatomical structures affected

- **Primary:** rectum (UBERON:0001052) — the rectal mucosa, submucosa and blood vessels.
- **Secondary:** sigmoid colon (UBERON:0001159), anal canal (UBERON:0000159), and nearby organs when fistulas form (vagina, bladder or urethra).
- **Body system:** digestive.
- **Subcellular:** nucleus (GO:0005634; DNA damage) and mitochondria (GO:0005739; reactive oxygen species).
- **Localization:** usually the anterior rectal wall next to the prostate or cervix target; not lateralized. This is a general clinical point, not specifically sourced.

## 8. Temporal development

- **Onset:** adults (it follows cancer radiotherapy).
  - Acute form: during treatment up to about 3 months.
  - Chronic form: after 3–6 months (PMC4575375). Late rectal injury usually appears within 3–4 years (PMC11125963).
- **Course:** the acute form usually resolves on its own. The chronic form is progressive or persistent and may recur or fluctuate. Severe acute toxicity predicts late toxicity (a "consequential late effect"; PMC3952553).
- **Grading:** CTCAE, RTOG/EORTC, LENT-SOMA. The Vienna Rectoscopy Score grades endoscopic findings (PMC8316904).

## 9. Population and inheritance

- **Inheritance:** not inherited; multifactorial and environmental.
- **Incidence:**
  - Chronic: about 5% in most series, but possibly up to 20–30% because of underdiagnosis (PMC4988305).
  - The true incidence is hard to define (StatPearls NBK537343).
- **Sex and age:** reflects who receives pelvic radiotherapy — men with prostate cancer, women with gynecologic cancers — mostly older adults.
- **Penetrance, anticipation, founder effects, carrier frequency:** not applicable.

## 10. Diagnostics

- **Clinical diagnosis:** history of pelvic radiation plus compatible symptoms. ASCRS recommends a disease-specific history and exam "emphasizing the degree and duration of bleeding" (Paquette et al., *Dis Colon Rectum* 2018; 61:1135–1140; doi:10.1097/DCR.0000000000001209).
- **Endoscopy (flexible sigmoidoscopy):** shows telangiectasias, pale or congested mucosa, friability, ulcers and strictures.
  - The Vienna Rectoscopy Score grades telangiectasia (0–3), congested mucosa (0–3), ulceration (0–4), stricture (0–4) and necrosis (0–1) (PMC8316904).
- **Histology:** acute crypt changes with eosinophils; chronic hyalinized, thickened vessels, atypical fibroblasts and fibrosis. No validated histologic grading system was found.
- **Laboratory tests:** blood count and iron studies (for anemia); stool tests to rule out infection.
- **Imaging:** MRI or CT for strictures and fistulas.
- **Differential diagnosis:** recurrent or second primary cancer, inflammatory bowel disease, infectious proctitis, ischemic colitis, hemorrhoids.
- **Genetic testing:** no clinical role. Radiogenomic risk scores are research-only.

## 11. Outcome and prognosis

- **Mortality:** rarely the direct cause of death. Severe cases can involve transfusion-dependent bleeding, perforation or fistula.
- **Morbidity:** chronic bleeding, anemia, incontinence and reduced quality of life. Prognostic factors are dose and volume, diabetes, inflammatory bowel disease and severe acute toxicity (PMC3952553).
- **Biomarkers:** none validated. Microbiota patterns linked to hemorrhage are exploratory (Liu 2021).

## 12. Treatment

**Evidence base.** The Cochrane review (van de Wetering et al. 2016, CD003455; PMC7173735) covered 16 RCTs with 993 participants. It found rectal sucralfate, metronidazole added to anti-inflammatory treatment, and hyperbaric oxygen "promising", but "quality of the evidence…was low or very low."

| Intervention | Suggested NCIT concept | Evidence |
|---|---|---|
| Sucralfate enemas | Sucralfate | Promising (Cochrane) |
| 4% formalin, topical | Formaldehyde / formalin | Better than sucralfate on symptom score; APC and formalin are "promising" (systematic review of 28 studies, n=2,392; eprints.whiterose.ac.uk/210237). Possibly better for severe disease (PMC4988305) |
| Argon plasma coagulation (APC) | Argon Plasma Coagulation | First-line endoscopic treatment for hemorrhagic disease (PMC8316904) |
| Hyperbaric oxygen | Hyperbaric Oxygenation | ASCRS recommends it to reduce bleeding (moderate-quality evidence). The HOT2 RCT (n=84, double-blind, sham-controlled) found "no significant differences" in IBDQ bowel score (*Lancet Oncol* 2016; 17:224–233; doi:10.1016/S1470-2045(15)00461-1) |
| Short-chain fatty acid enemas, mesalamine, ozone, metronidazole | — | Not recommended by ASCRS 2018 |
| Iron or transfusion | Supportive | For anemia |
| Surgery (diversion, resection) | Colostomy; Proctectomy | Kept for refractory disease, strictures or fistulas (PMC4988305) |

**Experimental treatments**
- Fecal microbiota transplantation for hemorrhagic proctopathy: **NCT06776029**, phase 2, n=20. Otherwise only case reports (PMC7523865).
- Mesenchymal stem cells: no trial was retrieved.

**Pharmacogenomics, gene therapy, targeted therapy:** none.

**Typical treatment sequence:** watch or use medical therapy (sucralfate) for mild bleeding → APC or formalin → hyperbaric oxygen → surgery (Weiner et al., PMID 27610010).

## 13. Prevention

- **Primary prevention:** limit rectal dose (QUANTEC limits, IMRT and image guidance).
- **Hydrogel rectal spacer (SpaceOAR):** a pivotal RCT of 222 men randomized 2:1 found:
  - The spacer cut rectal V70 from 12.4% to 3.3%.
  - At 3 years, grade ≥2 rectal toxicity was 0% with the spacer versus 5.7% without (PMID 29174940 review; https://www.osti.gov/biblio/22649887).
  - A meta-analysis of 1,011 men confirmed less rectal toxicity (PMC7301230).
- **Probiotics:** lowered radiation-induced diarrhea (RR 0.55, 95% CI 0.34–0.88; I²=87%) (PMC5456391). However, a trial sequential analysis suggests the effect may be due to random error (PMC6950027).
- **Not recommended:** ASCRS does not recommend omental flaps or tissue expanders routinely.
- **Genetic screening and vaccination:** not applicable. Radiogenomic risk stratification is investigational.

## 14. Other species

- **Dogs** (*Canis lupus familiaris*, NCBI Taxon 9615) get radiation colitis and proctitis after pelvic radiotherapy.
  - In 51 dogs, complications were more common with perineal tumors (P=0.04) and larger fields (P=0.04). The authors suggest fractions under 3 Gy (https://mountainscholar.org/handle/10217/80169).
  - Late toxicity occurs in up to 65% of dogs with perianal tumors after non-conformal radiotherapy using fractions of 3 Gy or more (PMC11125963).
- **Cats:** no data were found.
- **Zoonotic potential:** none.

## 15. Model organisms

- **Mouse:**
  - Single 25 Gy rectal dose; time course from 4 hours to 8 weeks recapitulates acute and chronic human features (PMC9178886; GSE198331).
  - High-dose-rate brachytherapy model of actinic proctitis (PMC8909144).
  - Endothelial p53 knockout model (PMC6776243).
- **Rat:**
  - TGF-β modulation models (PMC3723823).
  - Endoscopic scoring adapted from the Vienna Rectoscopy Score.
- **Dog:** models of colorectal ulceration after pelvic irradiation.
- **Limitations:** single high doses do not match fractionated clinical treatment; the course is compressed in time; and microbiota differ between species.
- **Resources:** MGI for the knockout lines, GEO for omics data.

---

**Sources:** [PMC8831406](https://pmc.ncbi.nlm.nih.gov/articles/PMC8831406) · [PMC4575375](https://pmc.ncbi.nlm.nih.gov/articles/PMC4575375) · [PMC4988305](https://pmc.ncbi.nlm.nih.gov/articles/PMC4988305) · [PMC8316904](https://pmc.ncbi.nlm.nih.gov/articles/PMC8316904/) · [StatPearls NBK537343](https://www.ncbi.nlm.nih.gov/books/NBK537343/) · [PMID 20505910](https://pubmed.ncbi.nlm.nih.gov/20505910/) · [PMC10452492](https://pmc.ncbi.nlm.nih.gov/articles/PMC10452492/) · [PMC3952553](https://pmc.ncbi.nlm.nih.gov/articles/PMC3952553) · [Front Oncol 2024](https://www.frontiersin.org/articles/10.3389/fonc.2024.1371384/full) · [PMID 23719583](https://pubmed.ncbi.nlm.nih.gov/23719583/) · [PMC7019089](https://pmc.ncbi.nlm.nih.gov/articles/PMC7019089) · [PMC5036513](https://pmc.ncbi.nlm.nih.gov/articles/PMC5036513) · [PMC4346191](https://pmc.ncbi.nlm.nih.gov/articles/PMC4346191) · [PMC1850827](https://pmc.ncbi.nlm.nih.gov/articles/PMC1850827) · [PMC4172610](https://pmc.ncbi.nlm.nih.gov/articles/PMC4172610) · [PMC3723823](https://pmc.ncbi.nlm.nih.gov/articles/PMC3723823) · [PMC6776243](https://pmc.ncbi.nlm.nih.gov/articles/PMC6776243) · [PMC9178886](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9178886/) · [GSE198331](https://omicsdi.org/dataset/geo/GSE198331) · [PMC8909144](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8909144/) · [Cochrane CD003455](https://pmc.ncbi.nlm.nih.gov/articles/PMC7173735) · [ASCRS guideline](https://guidelinecentral.com/guideline/9211) · [HOT2 / ICR](https://www.icr.ac.uk/news-archive/doubt-over-high-pressure-oxygen-for-radiotherapy-induced-gastrointestinal-symptoms) · [White Rose systematic review](https://eprints.whiterose.ac.uk/210237/9/1-s2.0-S0936655524000785-main.pdf) · [SpaceOAR review PMID 29174940](https://pubmed.ncbi.nlm.nih.gov/29174940/) · [SpaceOAR final results](https://www.osti.gov/biblio/22649887-continued-benefit-rectal-separation-prostate-radiation-therapy-final-results-ofaphase-iii-trial) · [PMC7301230](https://pmc.ncbi.nlm.nih.gov/articles/PMC7301230) · [PMC5456391](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5456391/) · [PMC6950027](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6950027/) · [Liu 2021 microbiota](https://www.frontiersin.org/journals/oncology/articles/10.3389/fonc.2021.637265/pdf) · [PMC8573182](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8573182/) · [NCT06776029](https://clinicaltrials.gov/study/NCT06776029) · [PMC7523865](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7523865/) · [Canine pelvic RT](https://mountainscholar.org/handle/10217/80169) · [PMC11125963](https://pmc.ncbi.nlm.nih.gov/articles/PMC11125963) · [ICD-10 K62.7](https://www.aapc.com/codes/icd-10-codes/K62.7)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 33 |
| Resolved | 33 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 4 |
| Quoted claims found in source | 0 |
| Quoted claims **not** found in source | 4 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 33 |
| On topic | 26 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:34788934` *(abstract only)*: "one of the most common complications of radiation to the pelvis"
  - closest text in source: "However, RT has numerous complications, the most common being radiation proctitis (RP)"
- `PMC:PMC8831406` *(abstract only)*: "one of the most common complications of radiation to the pelvis"
  - closest text in source: "However, RT has numerous complications, the most common being radiation proctitis (RP)"
- `PMC:PMC4575375` *(abstract only)*: "a relatively frequent late (after 3–6 months) side effect that affects 5–20% of cancer patients"
  - closest text in source: "RESULTS: CRP is a relatively frequent late side effect (5-20%) and mainly dependent on the dose and volume of irradiated rectum"
- `PMC:PMC3952553` *(abstract only)*: "the volume of rectum receiving ≥60 Gy is consistently associated with the risk of Grade ≥2 rectal toxicity or rectal bleeding"
  - closest text in source: "Third, the proportion of rectum receiving doses higher than a threshold, VDose, was computed for doses ranging from 5 to 85 Gy, and a multivariate Cox proportional hazards model was used to determine which of these parameters were significantly associated with time to Grade ≥ 2 late rectal toxicity"

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.1097/DCR.0000000000001209`: "emphasizing the degree and duration of bleeding"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 30 |
| Resolved | 28 |
| Unresolved (possible confabulation) | 2 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Terms whose name was checked | 6 |
| Terms named correctly | 2 |
| Terms named as a **different** term | 1 |
| Terms whose name is worth a second look | 3 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0019084` (2 mentions) - the report calls it "MONDO"; MONDO calls it **radiation proctitis**

### Unresolved terms

These identifiers do not exist in an ontology that resolved other terms from the same prefix, so they were most likely invented:

- `HP:0100567` (1 mention) - HP does not contain this term
- `GO:0090763` (1 mention) - GO does not contain this term

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0002607` (1 mention) - the report calls it "Fecal incontinence"; HP calls it **Bowel incontinence**, and lists "Fecal incontinence" among its other names
- `UBERON:0001052` (1 mention) - the report calls it "Primary:** rectum"; UBERON calls it **rectum**
- `UBERON:0001159` (1 mention) - the report calls it "Secondary:** sigmoid colon"; UBERON calls it **sigmoid colon**