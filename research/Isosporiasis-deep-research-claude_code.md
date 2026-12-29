---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-10T15:21:24.500368'
end_time: '2026-12-10T15:25:40.435054'
duration_seconds: 255.93
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Isosporiasis
  mondo_id: MONDO:0018769
  category: Infectious Disease
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: Cystoisospora belli disease or disorder; Cystoisospora belli infectious
    disease; Cystoisospora belli caused disease or disorder; Isosporosis; cystoisosporiasis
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
  web_search_requests: 21
  num_turns: 27
  total_cost_usd: 1.2383796750000002
  session_id: 4a21139d-7fb2-410d-8540-3e5de6759827
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 98
  retrieval_calls: 95
  assistant_text_blocks: 2
citation_count: 31
reference_validation:
  total_references: 19
  verified: 18
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.053
  quotes_checked: 7
  quotes_valid: 4
  quotes_unsupported: 3
  unsupported_quote_references:
  - PMID:31303182
  quotes_not_checkable: 1
  relevance_assessed: 18
  on_topic: 14
  unresolved_references:
  - PMID:30285068
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 66
  verified: 64
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 50
  labels_matching: 47
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0018769
    reported_labels:
    - Disease Characteristics Report
    ontology_label: isosporiasis
  labels_variant: 2
  not_configured: 2
  not_configured_terms:
  - ORPHA:472
  - DOID:2112
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Isosporiasis
- **MONDO ID:** MONDO:0018769 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** Cystoisospora belli disease or disorder; Cystoisospora belli infectious disease; Cystoisospora belli caused disease or disorder; Isosporosis; cystoisosporiasis
- **Category:** Infectious Disease

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Isosporiasis** covering all of the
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

Searching literature now (treatment trials found); next, epidemiology, extraintestinal disease, genomics, and ontology IDs.

# Isosporiasis (Cystoisosporiasis), MONDO:0018769: Disease Characteristics Report

**How I read the request:** Isosporiasis is an infectious disease. It is caused by the coccidian protozoan *Cystoisospora belli* (formerly *Isospora belli*), NCBITaxon:482538 (Cystoisospora belli). **There is no human causal gene**; the template lists none, and none exists. The genetic sections (4 and 9) are therefore marked "not applicable" and filled with the relevant host-susceptibility information.

**Method and limits:**
- I could not run direct PubMed or E-utilities queries in this session.
- PMIDs below come from indexed records I retrieved, such as PubMed or VIVO pages showing "pubid".
- Quoted sentences are taken from retrieved abstracts or snippets of those pages.
- The HIV.gov opportunistic-infection guideline page returned HTTP 403. Statements attributed to it come from search-index snippets only.
- Ontology CURIEs were looked up in EBI OLS4 during this session. MONDO:0018769 was confirmed through a MONDO concept record (https://conceptlibrary.saildatabank.com/api/v1/ontology/node/MONDO:0018769/), not through OLS, where an exact-ID search returned no hits.

---

## 1. Disease Information

**Overview.** Isosporiasis is an intestinal coccidiosis. The CDC describes the parasite this way: "The coccidian parasite, *Cystoisospora belli*, infects the epithelial cells of the small intestine, and is the least common of the three intestinal coccidia that infect humans" ([CDC DPDx, reviewed 3 Jun 2024](https://www.cdc.gov/dpdx/cystoisosporiasis/index.html)). The disease is mainly an opportunistic infection in people with HIV or other immunosuppression. In immunocompetent hosts it is self-limited.

**Identifiers:**

| System | ID | Source |
|---|---|---|
| MONDO | MONDO:0018769 (isosporiasis). Parent: coccidiosis (MONDO:0005707); leaf term | [SAIL concept library](https://conceptlibrary.saildatabank.com/api/v1/ontology/node/MONDO:0018769/) |
| ICD-10(-CM) | A07.3 Isosporiasis. Inclusion terms: intestinal coccidiosis, isosporosis, infection due to *Isospora belli* and *Isospora hominis* | [AAPC](https://www.aapc.com/codes/icd-10-codes/A07.3); [gesund.bund.de](https://gesund.bund.de/en/icd-code-suche/a07-3) |
| MeSH | D021865 (Isosporiasis), tree C01.610.752.250.410 | [MeSH](https://meshb.nlm.nih.gov/record/ui?ui=D021865) |
| Orphanet | ORPHA:472 | [GARD JSON](https://rarediseases.info.nih.gov/assets/singles/3033.json) |
| GARD | 0003033 | same |
| DOID | DOID:2112 | MONDO cross-reference |
| UMLS | C0311386 | MONDO cross-reference |
| NCIT | NCIT:C4076 (Isosporiasis) | OLS lookup |
| ICD-11 | Not retrieved in this session | — |

**Synonyms:** cystoisosporiasis; isosporosis; *Cystoisospora belli* infection or disease; *Isospora belli* infection; intestinal coccidiosis (ICD inclusion term).

**Source type:** This information comes from aggregated, disease-level resources: CDC, MONDO, ICD, reviews, and trials. It is not drawn from individual-level EHR data. The clinical numbers come from case series and small randomized trials.

---

## 2. Etiology

**Cause.** The disease is an infection with *C. belli* (Apicomplexa; Coccidia; family Sarcocystidae). The genus is NCBITaxon:242060 (Cystoisospora). Transmission is "by the fecal–oral route." After sporulated oocysts are ingested, "asexual and sexual stages are confined to the epithelium of intestines, bile ducts and gallbladder" (Dubey & Almeria 2019, PMID 31303182, [Cambridge](https://www.cambridge.org/core/journals/parasitology/article/cystoisospora-belli-infections-in-humans-the-past-100-years/9EC07F1AF9F26BA920A96101DA6433A3)).

**Risk factors:**
- **HIV/AIDS** is the main risk factor, especially advanced disease with low CD4 counts. Dubey & Almeria note that many cases "occur in people with HIV or in those on immunosuppressive therapy after organ transplant or cancer treatment" (PMID 31303182).
  - In Haiti, DeHovitz et al. found isosporiasis in "15 percent (20 of 131)" of patients with AIDS and diarrhea (NEJM 1986;315:87–90, PMID 3487730, [VIVO](https://vivo.weill.cornell.edu/display/pubid3487730)).
- **Solid-organ transplantation and immunosuppressive drugs.** Reports include renal transplant recipients; in one case the infection began 8 years after transplant (Özmen-Çapın et al., J Infect Dev Ctries 2021;15:599–602, PMID 33956664, [JIDC](https://jidc.org/index.php/journal/article/view/33956664)). Prolonged corticosteroid use is another reported setting ([Pol J Pathol 2016](https://www.termedia.pl/Cystoisosporiasis-related-human-acalculous-cholecystitis-the-need-for-increased-awareness,55,28764,1,1.html)).
- **HTLV-1 infection, adult T-cell leukemia/lymphoma and other lymphoproliferative disorders.** The evidence is case reports only.
  - A 1992 Japanese report observed that, of 9 lymphoproliferative cases with *I. belli* in Japan, 5 had ATL ([Rinsho Ketsueki](https://www.jstage.jst.go.jp/article/rinketsu/33/5/33_5_683/_article/-char/en)).
  - A 2012 case of severe *I. belli* diarrhea came before the diagnosis of HTLV-1-associated T-cell lymphoma ([PMC3431052](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3431052/)).
- **Geography and environment.** The disease occurs "worldwide, especially in tropical and subtropical areas." Outbreaks have been reported in institutionalized groups in the USA ([CDC DPDx](https://www.cdc.gov/dpdx/cystoisosporiasis/index.html)). Travel-acquired sporadic cases also occur ([Johns Hopkins ABX Guide](https://www.hopkinsguides.com/hopkins/view/Johns_Hopkins_ABX_Guide/540152/2/Cystoisospora_belli)).
- **Low-income settings and sub-Saharan Africa.** In the meta-analysis by Wang et al. 2018 (PMID 29316950), *Isospora* was more prevalent in sub-Saharan Africa and less prevalent in high-income countries.
- **Genetic risk factors:** No human susceptibility loci, GWAS hits, or ClinVar variants were found. Not applicable.

**Protective factors:**
- Immune competence and CD4 recovery on ART.
- TMP-SMX prophylaxis (see section 13).
- Sanitation and safe food and water.
- No genetic protective factors are reported.

**Gene–environment interactions:** None described. The relevant interaction is acquired: host immune status (HIV, HTLV-1, iatrogenic immunosuppression) combined with exposure.

---

## 3. Phenotypes

The CDC summary reads: "Infection causes acute, nonbloody diarrhea with crampy abdominal pain, which can last for weeks and result in malabsorption and weight loss." It also notes: "Eosinophilia may be present (differently from other protozoan infections)" ([CDC DPDx](https://www.cdc.gov/dpdx/cystoisosporiasis/index.html)). DeHovitz et al. (PMID 3487730) described chronic watery diarrhea and weight loss in AIDS that were "clinically indistinguishable" from cryptosporidiosis.

| Phenotype | HPO | Type | Frequency / characteristics | Source |
|---|---|---|---|---|
| Diarrhea (watery, nonbloody) | HP:0002014 (Diarrhea) | Symptom | Cardinal feature, nearly universal in symptomatic cases. Acute in immunocompetent hosts | CDC DPDx; MSD Manual |
| Chronic diarrhea | HP:0002028 (Chronic diarrhea) | Symptom | Typical in AIDS; lasts weeks to months, with frequent relapse | PMID 3487730; PMID 31303182 |
| Abdominal pain (crampy) | HP:0002027 (Abdominal pain) | Symptom | Common | CDC DPDx |
| Weight loss | HP:0001824 (Weight loss) | Sign | Common in chronic disease | CDC DPDx; PMID 3487730 |
| Malabsorption | HP:0002024 (Malabsorption) | Sign | Seen in prolonged disease | CDC DPDx |
| Steatorrhea | HP:0002570 (Steatorrhea) | Sign | Reported with malabsorption; frequency not retrieved | — |
| Fever | HP:0001945 (Fever) | Sign | Variable | [MSD Manual](https://www.msdmanuals.com/professional/infectious-diseases/intestinal-protozoa-and-microsporidia/cystoisosporiasis) |
| Nausea | HP:0002018 (Nausea) | Symptom | Variable | MSD Manual |
| Anorexia | HP:0002039 (Anorexia) | Symptom | Variable | MSD Manual |
| Malaise | HP:0033834 (Malaise) | Symptom | Variable | MSD Manual |
| Vomiting | HP:0002013 (Vomiting) | Symptom | Occasional | — |
| Dehydration | HP:0001944 (Dehydration) | Sign | Seen in severe or immunocompromised cases | CDC ("can be severe" in immunodepressed people, infants and children) |
| Eosinophilia | HP:0001880 (Increased total eosinophil count) | Lab | "Up to half of patients," per an HIV.gov snippet. A distinguishing feature among protozoan diarrheas | HIV.gov (snippet); CDC DPDx |
| Charcot-Leyden crystals in stool | No HPO term found | Lab | Seen; derived from eosinophils | MSD Manual |
| Cachexia | HP:0004326 (Cachexia) | Sign | Seen in end-stage AIDS. A fatal case followed "cachexia secondary to a chronic intestinal isosporiasis" | Michiels et al. 1994, Pathol Res Pract 190:1089 (PMID not retrieved) |
| Acalculous cholecystitis | HP:0001082 (Cholecystitis) | Sign | Rare; mainly AIDS. Immunocompetent cases are disputed (section 7) | PMID 31303182; PMID 30285068 |
| Villous atrophy | HP:0011473 (Villous atrophy) | Histology | Reported on biopsy; frequency not retrieved | — |
| Hypokalemia, hypoalbuminemia | HP:0002900 (Hypokalemia), HP:0003073 (Hypoalbuminemia) | Lab | Plausible results of chronic diarrhea and malabsorption; no frequency data retrieved | — |

**Onset:** Any age. In immunocompetent hosts, onset is acute and the illness is self-limited over days to weeks. In AIDS it is chronic and relapsing.

**Quality of life:** No EQ-5D or SF-36 data specific to isosporiasis were found. The illness can be prolonged and debilitating, with dehydration, cachexia, and wasting in advanced HIV.

---

## 4. Genetic/Molecular Information

**Not applicable for human causal genes.** There are no causal genes, pathogenic variants, modifier genes, epigenetic marks, or chromosomal abnormalities. HGNC, ClinVar, and gnomAD entries do not apply.

**Pathogen genomics:**
- I found no published *C. belli* whole-genome or organelle-genome paper with a retrievable PMID in this session.
- Comparative data exist for relatives: the *Cyclospora cayetanensis* apicoplast and mitochondrial genomes (34,155 and 6,229 bp; PMID 26152563), and genomic and transcriptomic studies of *Cystoisospora suis* ([PMC4851813](https://pmc.ncbi.nlm.nih.gov/articles/PMC4851813)).
- Ghanaian PLWH stool samples gave molecular (PCR) proof of *C. belli* ([PMC11944657](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11944657/)).

---

## 5. Environmental Information

- **Infectious agent:** *Cystoisospora belli*, NCBITaxon:482538. Humans are considered the only known natural host (see section 14).
- **Environmental stage:**
  - Oocysts are large (25–30 µm) and ellipsoidal ([CDC DPDx](https://www.cdc.gov/dpdx/cystoisosporiasis/index.html)).
  - They are excreted unsporulated, usually with one sporoblast. They sporulate outside the host into 2 sporocysts with 4 sporozoites each.
  - Because freshly passed oocysts are not infective, "direct person-to-person fecal-oral spread does not occur" ([MSD Manual](https://www.msdmanuals.com/professional/multimedia/image/cystoisospora-belli-life-cycle)).
- **Vehicles:** Food or water contaminated with mature oocysts.
- **Lifestyle factors:** Poor sanitation, institutional living, and travel to endemic tropical areas. No data on smoking, diet, or alcohol were found.

---

## 6. Mechanism / Pathophysiology

### Causal chain

1. **Ingestion** of food or water contaminated with *sporulated* oocysts, which needs prior environmental maturation **leads to** excystation in the small intestine and release of sporozoites (CDC DPDx).
2. **Sporozoite invasion** of small-intestinal epithelial cells (GO:0046718 symbiont entry into host cell), followed by development inside a parasitophorous vacuole (GO:0020003 symbiont-containing vacuole). This **results in** asexual multiplication (schizogony/merogony). Merozoites released from ruptured schizonts reinvade neighboring enterocytes (CDC DPDx).
3. **Repeated rounds of merogony** destroy epithelium and **lead to** villous blunting or atrophy, plus a mucosal inflammatory infiltrate. Eosinophils feature in this infiltrate (CL:0000771 eosinophil; GO:0043307 eosinophil activation). The link to diarrhea via loss of absorptive surface (GO:0050892 intestinal absorption) is *inferred* from histology and clinical malabsorption. No mechanistic study was retrieved.
4. **After at least about 1 week**, gametogony produces macro- and microgametes. Fertilization **results in** oocysts that are shed intermittently in stool (CDC DPDx). This explains the need for repeated stool examinations.
5. **Malabsorption and secretory/osmotic diarrhea** (inferred) **lead to** watery diarrhea, weight loss, steatorrhea, dehydration, and electrolyte loss.
6. **Branch A, immunocompetent host:** Adaptive immunity, presumably CD4 T-cell dependent (*inferred* from the strong association with low CD4 counts), **leads to** clearance and self-limited illness.
7. **Branch B, immunocompromised host** (AIDS, HTLV-1/ATL, transplant):
   - Failed control **leads to** persistent merogony and chronic diarrhea with wasting.
   - The parasite can extend into biliary and gallbladder epithelium (acalculous cholecystitis).
   - Monozoic (unizoite) tissue cysts form in the lamina propria and in extraintestinal sites: mesenteric and mediastinal lymph nodes, liver, and spleen (Michiels 1994; Restrepo et al., Am J Clin Pathol 1987;87:536–542; Lindsay et al. 1997, J Parasitol).
8. **Dormant tissue cysts are a *hypothesized* source of relapse.** Dubey & Almeria state that "relapses are common; the mechanism of relapse is unknown" (PMID 31303182). This **explains** why secondary prophylaxis is needed until immune reconstitution.

### Detail
- **Cell types:** CL:0019033 (enterocyte); CL:0002563 (intestinal epithelial cell); CL:1000415 (epithelial cell of gallbladder); CL:1000488 (cholangiocyte); CL:0000771 (eosinophil); CL:0000624 (CD4-positive, alpha-beta T cell), whose depletion is the permissive state; CL:0000235 (macrophage).
- **GO processes:** GO:0046718 (symbiont entry into host cell); GO:0020003 (symbiont-containing vacuole); GO:0006954 (inflammatory response); GO:0043307 (eosinophil activation); GO:0050892 (intestinal absorption).
- **Not available:** Molecular pathway, omics (transcriptomic, proteomic, metabolomic), single-cell, and CRISPR data were not found for *C. belli* infection.
- **Culture:** The Lindsay 2018 review notes that "four studies have examined development of sporozoites obtained from oocysts of *C. belli* in human and other mammalian cell cultures" ([Frontiers Vet Sci](https://www.frontiersin.org/journals/veterinary-science/articles/10.3389/fvets.2019.00361/full)). Their outcomes were not retrieved.

---

## 7. Anatomical Structures Affected

- **Primary:** UBERON:0002108 (small intestine), mainly UBERON:0002114 (duodenum) and UBERON:0002115 (jejunum), with UBERON:0002116 (ileum); UBERON:0001213 (intestinal villus); UBERON:0001238 (lamina propria of small intestine).
- **Secondary or biliary:** UBERON:0002110 (gallbladder); UBERON:0002394 (bile duct); occasionally UBERON:0001155 (colon), where the lamina propria of the large intestine holds tissue cysts (Lindsay 1997 review).
- **Extraintestinal, in immunosuppressed patients:** UBERON:0002509 (mesenteric lymph node), mediastinal lymph nodes, liver, and spleen.
  - In Michiels 1994, autopsy showed "a massive parasitic infection by *I. belli* of the small intestine, mesenteric and mediastinal lymph nodes and liver and spleen." The extraintestinal stage "corresponded to unizoite tissue cysts."
  - A Brazilian AIDS case had unizoic cysts in mesenteric nodes and gametocytes in gallbladder epithelium (PMID 12908043).
  - A parasitemia case has been reported ([Acta Parasitol, 10.1515/ap-2016-0023](https://dx.doi.org/10.1515/ap-2016-0023)).
- **Controversy over gallbladder findings in immunocompetent people:**
  - One study reported *C. belli* in 39/401 (9.7%) acalculous cholecystectomies, and in 6/22 (27.3%) fully submitted specimens. The authors proposed latent or commensal residence (Am J Clin Pathol 2019;151:100–107, PMID 30285068).
  - Later ultrastructural and PCR work found the inclusions were "condensed cytoplasm," with no *C. belli* DNA (PMID 31600399; [PMC6133732](https://pmc.ncbi.nlm.nih.gov/articles/PMC6133732)).
  - Dubey & Almeria note "misidentification of non-protozoal structures in the gallbladder" (PMID 31303182).
- **Subcellular:** Intracellular development inside the host epithelial cell, in a parasitophorous vacuole (GO:0020003).
- **Body system:** Digestive (hepatobiliary as secondary). Laterality is not applicable.

---

## 8. Temporal Development

- **Onset:** Acute, after a prepatent period of at least about 1 week to gametogony (CDC DPDx). It occurs at any age, and infants and children may have severe disease.
- **Course in immunocompetent hosts:** Self-limited over weeks. Symptomatic support is often enough (Johns Hopkins guide).
- **Course in AIDS:** Chronic, lasting months, and relapsing.
  - After TMP-SMX, "diarrhea stopped within two days," but "recurrent symptomatic isosporiasis developed in 47 percent" of patients (PMID 3487730).
  - In the Pape 1989 placebo arm, half the patients relapsed at a mean of 1.6 months (PMID 2927483).
- **Remission:** Usually treatment-induced. Durable remission depends on ART-driven CD4 recovery.
- **Critical window:** The period of CD4 <200 cells/µL, while the patient is on ART but not yet reconstituted. This is when secondary prophylaxis matters.

---

## 9. Inheritance and Population

**Genetic inheritance:** Not applicable. Penetrance, anticipation, founder effects, and carrier frequency do not apply.

**Epidemiology:**
- **Global, PLWH:** The Wang et al. 2018 meta-analysis (131 studies, PMID 29316950, [PMC5759777](https://pmc.ncbi.nlm.nih.gov/articles/PMC5759777)) gave a pooled prevalence of *Isospora* of **2.5%**. This rose to "5.0% (469/8570; 95% CI: 4.1–5.9%)" after excluding three influential studies. Prevalence was higher in low-income countries, sub-Saharan Africa, and patients with diarrhea.
- **Haiti, 1980s:** 15% of AIDS patients with diarrhea (PMID 3487730). None of 170 healthy household contacts were positive.
- **Ghana (2025 study):** 4.2% of HIV-positive patients versus 1.2% of controls ([PMC11944657](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11944657/)).
- **General population:** It is rare in high-income countries. Population-level incidence per 100,000 and GBD estimates were not found. Orphanet lists it as a rare disease (ORPHA:472).
- **Sex ratio and age distribution:** No reliable data retrieved. In practice the distribution follows the HIV-affected population, mostly adults.
- **Geography:** Tropical and subtropical regions, including the Caribbean, Latin America, Africa, and Southeast Asia (CDC DPDx; PMID 29316950).

---

## 10. Diagnostics

- **Stool microscopy is the standard test.**
  - Look for large (25–30 µm) ellipsoidal oocysts.
  - Oocysts stain with modified acid-fast stain and autofluoresce under UV light: "*Cystoisospora* will autofluoresce under ultraviolet (UV) microscopy."
  - Shedding can be intermittent and scant, so use repeated stool examinations and concentration methods (CDC DPDx). Collect at least 3 specimens (HIV.gov snippet).
- **Duodenal biopsy or string test (Enterotest):** Used if stools are negative (CDC DPDx). Histology shows intraepithelial stages on H&E.
- **PCR:** Use is growing, including multiplex panels and species-specific PCR (HIV.gov snippet; PMC11944657).
- **Supportive tests:**
  - Peripheral eosinophilia (HP:0001880).
  - Charcot-Leyden crystals in stool (MSD Manual).
  - HIV and HTLV-1 serology are recommended in any patient with cystoisosporiasis ([PMC3431052](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3431052/)).
- **Imaging:** Ultrasound or CT for suspected acalculous cholecystitis. No specific findings were retrieved.
- **Genetic, omics, or newborn testing:** Not applicable.
- **Differential diagnosis:**
  - Cryptosporidiosis (MONDO:0015474): oocysts 4–6 µm and no eosinophilia.
  - Cyclosporiasis (MONDO:0005725): oocysts 8–10 µm and autofluorescent. Its sporulated oocyst has 2 sporocysts with 2 sporozoites each (CDC DPDx Cyclospora).
  - Microsporidiosis, giardiasis, strongyloidiasis (another cause of eosinophilia), CMV and MAC enteritis, and HIV enteropathy.
- **Formal diagnostic criteria:** None beyond detecting the organism.

---

## 11. Outcome/Prognosis

- **Immunocompetent hosts:** Excellent; the illness is self-limited.
- **AIDS:** High relapse rates without prophylaxis (47% in PMID 3487730; 50% with placebo in PMID 2927483).
- **Mortality:** Deaths occur through wasting in untreated or uncontrolled immunosuppression. Examples are the Michiels 1994 fatal cachexia case and an Iranian HTLV-1 patient who died of malabsorption a year after treatment ([IJPA](https://ijpa.tums.ac.ir/index.php/ijpa/article/view/820)). Population mortality rates were not found.
- **Prognostic factors:** CD4 count and immune reconstitution on ART, underlying HTLV-1 or ATL, and adherence to prophylaxis.
- **Complications:** Dehydration, electrolyte disturbance, malabsorption and cachexia, acalculous cholecystitis, and disseminated extraintestinal cysts.
- **IRIS:** The HIV.gov snippet states that IRIS "has not been reported in association with treatment of isosporiasis."
- **QoL instruments:** No data.

---

## 12. Treatment

**First-line: trimethoprim-sulfamethoxazole.** NCIT:C909 (Trimethoprim-Sulfamethoxazole); CHEBI:45924 (trimethoprim) and CHEBI:9332 (sulfamethoxazole). The combination blocks folate synthesis sequentially: DHPS is inhibited by the sulfonamide and DHFR by trimethoprim.
- CDC lists TMP 160 mg/SMX 800 mg orally twice daily for 7–10 days, with longer duration or higher doses in HIV ([CDC Clinical Care](https://www.cdc.gov/cystoisospora/hcp/clinical-care/index.html)).
- Dubey & Almeria call TMP-SMX "the first-line agent and the preferred choice for secondary prophylaxis" (PMID 31303182).

**Trial evidence:**
- **DeHovitz 1986 (PMID 3487730):** On TMP-SMX, diarrhea ceased within 2 days, but 47% relapsed.
- **Pape 1989 (NEJM 320:1044, PMID 2927483):** 32 Haitian AIDS patients received a 10-day TMP-SMX course, then were randomized to weekly sulfadoxine 500 mg + pyrimethamine 25 mg, TMP-SMX 160/800 mg three times weekly, or placebo. All 22 patients on active prophylaxis stayed asymptomatic. Half of the placebo group relapsed.
- **Verdier 2000 (Ann Intern Med 132:885–888, PMID 10836915):**
  - Design: 42 HIV patients with *I. belli* or *Cyclospora* received TMP-SMX 160/800 mg or ciprofloxacin 500 mg twice daily for 7 days.
  - TMP-SMX arm: diarrhea stopped in 19/19, and 95% had negative stools at day 7.
  - Ciprofloxacin arm: diarrhea stopped in 87%, and 70% had negative stools.
  - Secondary prophylaxis: all TMP-SMX patients stayed disease-free, versus 15/16 on ciprofloxacin.
  - The authors judged ciprofloxacin "acceptable for patients who cannot tolerate" TMP-SMX.

**Alternatives:**
- **Pyrimethamine** (NCIT:C788; CHEBI:8673) with **leucovorin** (NCIT:C71631, Leucovorin; folinic acid is CHEBI:15640, 5-formyltetrahydrofolic acid) to prevent myelosuppression.
  - Supporting data: 75 mg/day pyrimethamine cured 2 sulfa-allergic AIDS patients, and 25 mg/day prevented recurrence (Ann Intern Med 1988;109:474–475, [Scilit](https://scilit.com/publications/4169331dd6ca3c7e1cf7a2d0ae6126f9)).
- **Ciprofloxacin** (NCIT:C375; CHEBI:100241), as second line.
- **Nitazoxanide** (NCIT:C47637; CHEBI:94807) has been listed as an alternative by HIV guidelines. Efficacy data were not retrieved.
- **Sulfadoxine-pyrimethamine** (CHEBI:9329, sulfadoxine), used for prophylaxis (PMID 2927483).

**Supportive and adjunct care:**
- Rehydration, electrolyte replacement, and nutritional support. In immunocompetent hosts, support alone is often enough.
- **ART** (NCIT:C94631, Antiretroviral Therapy) is the key long-term measure.
- Secondary prophylaxis can stop after CD4 ≥200 cells/µL for more than 6 months on ART (HIV.gov snippet).

**Not applicable:** Gene, cell, RNA, targeted, surgical, and pharmacogenomic therapies. The exception is cholecystectomy for acalculous cholecystitis, which is case-level only. No NCT trials were identified.

**Adverse events:** For TMP-SMX: sulfonamide hypersensitivity and cytopenias. For pyrimethamine: myelosuppression, hence leucovorin. Details were not retrieved from FAERS.

---

## 13. Prevention

- **Primary prevention:**
  - Avoid fecally contaminated food and water, and improve sanitation.
  - TMP-SMX given as *Pneumocystis* prophylaxis also protects. The HIV.gov snippet describes "a randomized, placebo-controlled trial" in which daily TMP-SMX 160/800 mg "was protective against cystoisosporiasis in people with early-stage HIV infection."
- **Secondary prevention:** Early stool testing in PLWH with diarrhea lasting more than 14 days. Wang et al. 2018 recommend routine surveillance in HIV-infected people (PMID 29316950).
- **Tertiary prevention:** Secondary prophylaxis with TMP-SMX (or sulfadoxine-pyrimethamine, pyrimethamine, or ciprofloxacin) until immune reconstitution, per PMID 2927483 and PMID 10836915. Plus ART.
- **Other measures:**
  - No vaccine exists.
  - Genetic counseling and screening are not applicable.
  - Test for HIV and HTLV-1 in diagnosed cases.

---

## 14. Other Species / Natural Disease

- *C. belli* is regarded as human-specific, and no natural animal reservoir is described. Lindsay, Dubey & Blagburn's review notes that "human intestinal isosporiasis is caused by *Isospora belli*" (Clin Microbiol Rev 1997;10:19–34, PMID 8993857, [PMC172913](https://pmc.ncbi.nlm.nih.gov/articles/PMC172913/)).
- No zoonotic potential has been documented.
- **Related veterinary *Cystoisospora* species:**
  - NCBITaxon:483139 (Cystoisospora suis), which causes neonatal porcine coccidiosis.
  - NCBITaxon:1662860 (Cystoisospora canis), which infects dogs.
  - *C. felis*, which infects cats.
  - These species also form monozoic tissue cysts in paratenic hosts. This comparative biology supports the tissue-cyst relapse hypothesis in humans (Lindsay 1997; [Frontiers Vet Sci 2019](https://www.frontiersin.org/journals/veterinary-science/articles/10.3389/fvets.2019.00361/full)).
  - Toltrazuril (CHEBI:93130) and diclazuril (CHEBI:748140) are used against these species in animals. They are not standard in humans.
- **Not applicable:** OMIA and breed data, and orthologous genes.

---

## 15. Model Organisms

- **No established animal model** of human *C. belli* infection was found. The human host restriction limits model development.
- **In vitro:** Sporozoites from *C. belli* oocysts have been studied in human and other mammalian cell cultures (4 studies, per the Lindsay review). Whether the full life cycle completes in vitro was not established in the sources retrieved.
- **Surrogate systems:**
  - *C. suis* in piglets and in porcine intestinal epithelial cell culture, which supports sexual stages.
  - *C. felis* and *C. canis* in Vero and MDCK cells and in their natural hosts.
  - Limitation: these are different species, and their host-specific biology may not reflect human disease.
- **Not applicable:** Genetic models (knockout, knock-in) and model-organism database entries (MGI, ZFIN, and others).

---

## Key Sources

- Dubey JP, Almeria S. *Cystoisospora belli* infections in humans: the past 100 years. *Parasitology* 2019;146:1490–1527. PMID 31303182. https://www.cambridge.org/core/journals/parasitology/article/cystoisospora-belli-infections-in-humans-the-past-100-years/9EC07F1AF9F26BA920A96101DA6433A3
- Lindsay DS, Dubey JP, Blagburn BL. *Clin Microbiol Rev* 1997;10:19–34. PMID 8993857. https://pmc.ncbi.nlm.nih.gov/articles/PMC172913/
- DeHovitz JA et al. *NEJM* 1986;315:87–90. PMID 3487730. https://vivo.weill.cornell.edu/display/pubid3487730
- Pape JW et al. *NEJM* 1989;320:1044–1047. PMID 2927483. https://vivo.weill.cornell.edu/display/pubid2927483
- Verdier RI et al. *Ann Intern Med* 2000;132:885–888. PMID 10836915. https://pubmed.ncbi.nlm.nih.gov/10836915
- Wang ZD et al. *Parasit Vectors* 2018;11:28. PMID 29316950. https://pmc.ncbi.nlm.nih.gov/articles/PMC5759777
- Am J Clin Pathol 2019;151:100–107 (gallbladder prevalence). PMID 30285068 (inferred from the MEDLINE ID mdl-30285068). https://profiles.wustl.edu/en/publications/unexpectedly-high-prevalence-of-cystoisospora-belli-infection-in-/
- Gallbladder mimics, ultrastructure and PCR. PMID 31600399. https://www.pubmed.gov/31600399/ ; PMC6133732
- Extraintestinal unizoic cysts in AIDS. PMID 12908043. https://pubmed.ncbi.nlm.nih.gov/12908043/
- Özmen-Çapın et al. *J Infect Dev Ctries* 2021. PMID 33956664. https://jidc.org/index.php/journal/article/view/33956664
- CDC DPDx, Cystoisosporiasis: https://www.cdc.gov/dpdx/cystoisosporiasis/index.html ; CDC Clinical Care: https://www.cdc.gov/cystoisospora/hcp/clinical-care/index.html
- HIV.gov OI Guidelines (snippets only; the page returned 403): https://clinicalinfo.hiv.gov/en/node/9233
- MSD Manual: https://www.msdmanuals.com/professional/infectious-diseases/intestinal-protozoa-and-microsporidia/cystoisosporiasis
- Johns Hopkins ABX Guide: https://www.hopkinsguides.com/hopkins/view/Johns_Hopkins_ABX_Guide/540152/2/Cystoisospora_belli
- HTLV-1 case report: https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3431052/
- GARD record: https://rarediseases.info.nih.gov/assets/singles/3033.json ; MeSH D021865: https://meshb.nlm.nih.gov/record/ui?ui=D021865

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 19 |
| Resolved | 18 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 7 |
| Quoted claims found in source | 4 |
| Quoted claims **not** found in source | 3 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 18 |
| On topic | 14 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `PMID:30285068` (3 mentions) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:31303182` *(abstract only)*: "asexual and sexual stages are confined to the epithelium of intestines, bile ducts and gallbladder"
  - closest text in source: "belli are confined to the epithelium of intestines, bile ducts and gallbladder"
- `PMID:31303182` *(abstract only)*: "occur in people with HIV or in those on immunosuppressive therapy after organ transplant or cancer treatment"
  - closest text in source: "belli infections have been reported in patients with HIV, and in patients undergoing immunosuppressive therapy for organ transplants or those treated for tumours worldwide"
- `PMID:31303182` *(abstract only)*: "the first-line agent and the preferred choice for secondary prophylaxis"
  - Text part not found as substring: 'the first-line agent and the preferred choice for secondary prophylaxis' (note: only abstract available for PMID:31303182, full text may contain this excerpt)

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.3389/fvets.2019.00361`: "four studies have examined development of sporozoites obtained from oocysts of *C. belli* in human and other mammalian cell cultures"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 66 |
| Resolved | 64 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 50 |
| Terms named correctly | 47 |
| Terms named as a **different** term | 1 |
| Terms whose name is worth a second look | 2 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0018769` (6 mentions) - the report calls it "Disease Characteristics Report"; MONDO calls it **isosporiasis**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0001880` (2 mentions) - the report calls it "Increased total eosinophil count", "Peripheral eosinophilia"; HP calls it **Increased total eosinophil count**, and lists "Eosinophilia" among its other names
- `CHEBI:93130` (1 mention) - the report calls it "Toltrazuril"; CHEBI calls it **1-methyl-3-[3-methyl-4-[4-(trifluoromethylthio)phenoxy]phenyl]-1,3,5-triazinane-2,4,6-trione**, and lists "Toltrazuril" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0001880` - called "Increased total eosinophil count", "Peripheral eosinophilia"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:472` (2 mentions), reported as "Orphanet"
- `DOID:2112` (1 mention), reported as "DOID"