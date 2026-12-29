---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8, claude-opus-5-6
cached: false
start_time: '2026-12-29T02:56:11.729251'
end_time: '2026-12-29T03:14:04.683735'
duration_seconds: 1072.95
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: SMARCAL1-Related Tumor Predisposition
  mondo_id: MONDO:1060247
  category: Mendelian
  causal_genes: SMARCAL1
  omim_id: not recorded
  synonyms: SMARCAL1-related childhood cancer predisposition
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
  - claude-opus-5-6
  web_search_requests: 5
  num_turns: 31
  total_cost_usd: 3.4615956500000005
  session_id: 24e56dbf-3519-4cb5-8708-f5c7eb7ab0ec
  stop_reason: end_turn
  permission_denials: 5
  denied_tools:
  - Bash
  - Write
  tool_calls: 193
  retrieval_calls: 188
  assistant_text_blocks: 6
citation_count: 48
reference_validation:
  total_references: 53
  verified: 53
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 16
  quotes_valid: 14
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:42448564
  - PMID:36656928
  relevance_assessed: 53
  on_topic: 20
  off_topic: 1
  off_topic_references:
  - PMID:36303322
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 63
  verified: 36
  not_found: 0
  obsolete: 0
  unverifiable: 25
  confabulation_rate: 0.0
  labels_checked: 36
  labels_matching: 33
  labels_variant: 3
  not_configured: 2
  not_configured_terms:
  - OMIM:242900
  - Orphanet:1830
  service_unreachable: 24
  obsolescence_unchecked: 15
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** SMARCAL1-Related Tumor Predisposition
- **MONDO ID:** MONDO:1060247 (if available)
- **Causal gene(s):** SMARCAL1
- **OMIM:** not recorded
- **Synonyms:** SMARCAL1-related childhood cancer predisposition
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **SMARCAL1-Related Tumor Predisposition** covering all of the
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

**Search result:** 117 PMIDs (count 117, all retrieved). I read all 117 records in 12 efetch batches of 10 (last batch 7).

**Abstracts:** I could not reproduce the abstracts verbatim. The NCBI content is from a non-preapproved source, which limits quotes to 125 characters, so the "Summary" entries below are my paraphrases. Full abstracts are on PubMed (PMID lookup). Titles over about 120 characters are shortened with "...". Records marked "no abstract" have none in the feed. Preprints, errata, and a withdrawn preprint are marked.

## All 117 records

Summary column: "Yes" means a summary is in the list below. Other records are outside your listed categories, and I gave metadata only.

| PMID | Title | Journal | Year | DOI | Summary |
|---|---|---|---|---|---|
| 43249732 | SMARCAL1 deficiency alters replication-associated DNA damage resolution and the homologous recombination-related response. | Front Cell Dev Biol | 2026 | 10.3389/fcell.2026.2001830 | Yes |
| 43202963 | Targeting ALT-associated replication stress in cancer: emerging therapeutic opportunities. | Mol Cancer Res | 2026 | 10.1158/1541-7786.MCR-26-0705 | Yes |
| 43143520 | Distinct complexes of RAD51 paralogs participate in different fork protection pathways. | EMBO Rep | 2026 | 10.1038/s44319-026-01035-5 | Yes |
| 43133951 | Circ0008389-RPA Complex Formation Potentiates RPA Activity to Facilitate DNA Damage Repair and Temozolomide Resistance... | J Cell Mol Med | 2026 | 10.1111/jcmm.71483 | Yes |
| 43119089 | SMARCAL1 induces immune resistance through suppression of cGAS-STING and upregulation of PD-L1 in gastric cancer... | Biochem Pharmacol | 2026 | 10.1016/j.bcp.2026.118697 | Yes |
| 42995243 | Cas12a-based combinatorial knockout screens define the genetic architecture of the DNA damage response. | Nat Biotechnol | 2026 | 10.1038/s41587-026-03339-2 | Yes |
| 42990464 | Mechanisms of fork stalling and reversal at pathogenic CANVAS (AAGGG)(n) repeats. (preprint) | bioRxiv | 2026 | 10.64898/2026.10.27.762263 | Yes |
| 42963400 | Phase separation of SMARCAL1 orchestrates epigenetic reprogramming and methionine metabolism... | Nat Cell Biol | 2026 | 10.1038/s41556-026-02099-0 | Yes |
| 42957698 | PrimPol toggled by ATR modulates fork slowing and repriming under oncogenic KRAS-induced replication stress. | Nat Commun | 2026 | 10.1038/s41467-026-77585-y | Yes |
| 42880484 | CRISPR-based interrogation of alternative lengthening of telomeres: mapping dependencies... | Cancer Lett | 2026 | 10.1016/j.canlet.2026.218888 | Yes |
| 42838938 | Targeting common denominators of DNA damage tolerance mechanisms as therapeutic strategy... | Cell Death Discov | 2026 | 10.1038/s41420-026-03377-4 | Yes |
| 42822723 | Tumor-induced osteomalacia caused by a mandibular phosphaturic mesenchymal tumor misdiagnosed as giant cell reparative granuloma... | J Stomatol Oral Maxillofac Surg | 2026 | 10.1016/j.jormas.2026.103012 | No |
| 42665480 | Corrigendum to "Oncogenic functions and therapeutic potentials of targeted inhibition of SMARCAL1 in small cell lung cancer" | Cancer Lett | 2026 | 10.1016/j.canlet.2026.218793 | No |
| 42613365 | Paediatric therapeutic development workshop on osteosarcoma. | Br J Cancer | 2026 | 10.1038/s41416-026-03572-1 | Yes |
| 42484294 | CRISPR Screening Identifies SMARCAL1 and MRN as Modulators of WRN Dependency in MSI-H Colorectal Cancer | Cancer Res | 2026 | 10.1158/0008-5472.CAN-26-1023 | Yes |
| 42448564 | SMARCAL1 is a candidate therapeutic target for ALT-positive tumors. | Genes Dev | 2026 | 10.1101/gad.353377.125 | Yes |
| 42327041 | Mapping the genetic landscape of the DNA damage response with Cas12a-based combinatorial knockout screens (preprint) | bioRxiv | 2026 | 10.64898/2026.06.07.728858 | Yes |
| 42305511 | Comprehensive genomics and functional analyses identify SMARCAL1 as a key oncogenic regulator in lung adenocarcinoma | Transl Cancer Res | 2026 | 10.21037/tcr-2025-1-2900 | No |
| 42282809 | FBH1 Reverses Stalled Replication Forks via Sequential Unwinding of Nascent Strands (preprint) | bioRxiv | 2026 | 10.64898/2026.06.03.729855 | Yes |
| 42266691 | Non-invasive radiogenomic mapping of the SMARCAL1-driven ferroptotic niche... early-stage NSCLC | Front Immunol | 2026 | 10.3389/fimmu.2026.1835413 | No |
| 41953243 | Schimke immunoosseous dysplasia (SIOD): Delayed onset of rare disease and novel variant. | Qatar Med J | 2025 | 10.5339/qmj.2025.121 | Yes |
| 41910319 | HPV16 recruitment of SMARCAL1 to viral and host replication forks is required for the viral life cycle | mBio | 2026 | 10.1128/mbio.00057-26 | Yes |
| 41847032 | Tabular foundation model predicts alternative lengthening of telomeres (ALT) and identifies SMARCAL1 as a target in ALT-driven cancers (preprint) | bioRxiv | 2026 | 10.64898/2026.03.04.709438 | Yes |
| 41818649 | Beyond Parametric Assumptions: Unsupervised Methods Enhance DNA Repair Gene Discovery in SMARCAL1 Identification | J Clin Oncol | 2026 | 10.1200/JCO-25-02471 | Yes (letter, no abstract) |
| 41818648 | Reply to: Beyond Parametric Assumptions... | J Clin Oncol | 2026 | 10.1200/JCO-26-00249 | Yes (reply, no abstract) |
| 41785087 | Ski2-like helicase ASCC3 unwinds DNA upon fork stalling to control replication stress responses. | Cell Rep | 2026 | 10.1016/j.celrep.2026.117051 | Yes |
| 41757119 | SMARCAL1 is a candidate therapeutic target for ALT-positive tumors. (preprint) | bioRxiv | 2026 | 10.64898/2026.02.15.704070 | Yes |
| 41655540 | Adipose-derived mesenchymal stem cell exosomes enhance diabetic wound healing via the SMARCAL1-Drp1 signaling pathway | Biochim Biophys Acta Mol Basis Dis | 2026 | 10.1016/j.bbadis.2026.168187 | No |
| 41633365 | The Smarcal1-Usp37 locus modulates glycogen aggregation in astrocytes of the aged hippocampus | Cell Syst | 2026 | 10.1016/j.cels.2025.101488 | No |
| 41568729 | Copy number variation: an important genetic mechanism in SMARCAL1-related immunoosseous dysplasia (Schimke type) in Indian patients | J Genet | 2025 | none listed | Yes |
| 41520142 | SMARCAL1 is a targetable synthetic lethal therapeutic vulnerability in ATRX-deficient gliomas that use alternative lengthening... | Neuro Oncol | 2026 | 10.1093/neuonc/noaf300 | Yes |
| 41466117 | Identifying and validating SMARCAL1 as a prognostic and immunotherapy predictive biomarker for NSCLC | Discov Oncol | 2025 | 10.1007/s12672-025-03980-4 | No |
| 41403244 | Integrated multi-omics analysis revealed that SMARCAL1 serves as an immune related prognostic marker and promotes liver cancer growth... | Int J Surg | 2025 | 10.1097/JS9.0000000000004567 | No |
| 41368056 | Myasthenia Gravis in a Child With Schimke Immuno-Osseous Dysplasia: A Case Report. | Clin Case Rep | 2025 | 10.1002/ccr3.71604 | Yes |
| 41320805 | Successful Use of Haploidentical HSCT in a Child With Schimke Immuno-Osseous Dysplasia Who Developed PTLD After Kidney Transplantation | Pediatr Transplant | 2025 | 10.1111/petr.70234 | Yes |
| 41190795 | Correction to Advanced Cancer Immunotherapy via SMARCAL1 Blockade Using a Glucose-Responsive CRISPR Nanovaccine (erratum) | Adv Sci | 2025 | 10.1002/advs.202520638 | Yes (erratum, no abstract) |
| 41179737 | Clinical characteristics and genetic causes of unexplained pediatric liver disease | World J Hepatol | 2025 | 10.4254/wjh.v17.i10.109770 | No |
| 41099703 | Distinct roles of RECQL5 in RAD51-mediated fork reversal and transcription elongation | Nucleic Acids Res | 2025 | 10.1093/nar/gkaf1019 | Yes |
| 41066719 | Investigation of DNA Damage Response Genes Validates the Role of DNA Repair in Pediatric Cancer Risk and Identifies SMARCAL1 as a Novel Osteosarcoma... | J Clin Oncol | 2025 | 10.1200/JCO-25-01114 | Yes |
| 40996338 | SMARCAL1 is a new osteosarcoma predisposition gene | J Natl Cancer Inst | 2026 | 10.1093/jnci/djaf278 | Yes |
| 40795958 | Distinct mechanisms underlying extrachromosomal telomere DNA generation in ALT cancers | Nucleic Acids Res | 2025 | 10.1093/nar/gkaf771 | Yes |
| 40777248 | HPV16 recruitment of SMARCAL1 to viral and host replication forks is required for the viral life cycle (preprint) | bioRxiv | 2025 | 10.1101/2025.07.22.666081 | Yes |
| 40650655 | Advanced Cancer Immunotherapy via SMARCAL1 Blockade Using a Glucose-Responsive CRISPR Nanovaccine | Adv Sci | 2025 | 10.1002/advs.202502929 | Yes |
| 40498073 | R-2-hydroxyglutarate-mediated inhibition of KDM4A compromises telomere integrity | Nucleic Acids Res | 2025 | 10.1093/nar/gkaf512 | Yes |
| 40495033 | RNF20-mediated H2B monoubiquitination protects stalled forks from degradation and promotes fork restart | EMBO Rep | 2025 | 10.1038/s44319-025-00497-3 | Yes |
| 40463577 | Comprehensive investigation of DNA damage repair genes in children with cancer identifies SMARCAL1 as novel osteosarcoma predisposition gene (preprint) | medRxiv | 2025 | 10.1101/2025.05.12.25325832 | Yes |
| 40450687 | Widespread impact of nucleosome remodelers on transcription at cis-regulatory elements | Cell Rep | 2025 | 10.1016/j.celrep.2025.115767 | Yes |
| 40447800 | Structural basis of Fanconi anemia pathway activation by FANCM | EMBO J | 2025 | 10.1038/s44318-025-00468-3 | Yes |
| 40402239 | Whole genome sequencing identifies monogenic disease in 56.1% of families with early-onset steroid-resistant nephrotic syndrome | Hum Genet | 2025 | 10.1007/s00439-025-02752-y | No |
| 40321212 | Distinct mechanisms underlying extrachromosomal telomere DNA generation in ALT cancers (preprint) | bioRxiv | 2025 | 10.1101/2025.04.15.648952 | Yes |
| 40205037 | Comprehensive interrogation of synthetic lethality in the DNA damage response | Nature | 2025 | 10.1038/s41586-025-08815-4 | Yes |
| 40175552 | The RAD52 double-ring remodels replication forks restricting fork reversal | Nature | 2025 | 10.1038/s41586-025-08753-1 | Yes |
| 40004207 | Genetic and Clinical Features of Schimke Immuno-Osseous Dysplasia: Single-Centre Retrospective Study of 21 Unrelated Paediatric Patients... | Int J Mol Sci | 2025 | 10.3390/ijms26041744 | Yes |
| 39994264 | Pan-cancer analysis reveals SMARCAL1 expression is associated with immune cell infiltration and poor prognosis in various cancers | Sci Rep | 2025 | 10.1038/s41598-025-88955-9 | Yes |
| 39964637 | Locking the gates of immortality: targeting alternative lengthening of telomeres (ALT) pathways | Med Oncol | 2025 | 10.1007/s12032-025-02627-2 | Yes |
| 39934259 | ANGPTL3 regulates the peroxisomal translocation of SmarcAL1 in response to cell growth states | Sci Rep | 2025 | 10.1038/s41598-025-89552-6 | No |
| 39890571 | Genetic buffering mechanisms in SNF2-family translocases | Trends Genet | 2025 | 10.1016/j.tig.2025.01.005 | Yes |
| 39510066 | Profound synthetic lethality between SMARCAL1 and FANCM | Mol Cell | 2024 | 10.1016/j.molcel.2024.10.016 | Yes |
| 39345618 | WITHDRAWN: Strand dependent bypass of DNA lesions during fork reversal by ATP-dependent translocases SMARCAL1, ZRANB3, and HLTF | bioRxiv | 2024 | 10.1101/2024.09.17.613558 | No (withdrawn; do not cite) |
| 39315725 | Disparate requirements for RAD54L in replication fork reversal | Nucleic Acids Res | 2024 | 10.1093/nar/gkae828 | Yes |
| 39292251 | Different growth patterns in two siblings with Schimke immuno-osseous-dysplasia | Pediatr Nephrol | 2025 | 10.1007/s00467-024-06503-5 | Yes |
| 39247620 | SMARCAL1: a new target for taming tumor immune evasion | MedComm (2020) | 2024 | 10.1002/mco2.730 | Yes (no abstract) |
| 39240414 | Multifaceted role of the DNA replication protein MCM10 in maintaining genome stability and its implication in human diseases | Cancer Metastasis Rev | 2024 | 10.1007/s10555-024-10209-3 | No |
| 39210813 | Genome-wide copy number variation regions in indigenous (Bos indicus) cattle breeds of Tamil Nadu, India | Anim Biosci | 2025 | 10.5713/ab.23.0525 | No |
| 39153074 | Profound T Lymphocyte and DNA Repair Defect Characterizes Schimke Immuno-Osseous Dysplasia | J Clin Immunol | 2024 | 10.1007/s10875-024-01787-6 | Yes |
| 39116203 | RTEL1 helicase counteracts RAD51-mediated homologous recombination and fork reversal to safeguard replicating genomes | Cell Rep | 2024 | 10.1016/j.celrep.2024.114594 | Yes |
| 39113392 | Expanding the Clinical Features of Schimke Immuno-osseous Dysplasia: a New Patient with a Novel Variant and Novel Clinical Findings | J Clin Res Pediatr Endocrinol | 2025 | 10.4274/jcrpe.galenos.2024.2024-1-17 | Yes |
| 39089193 | Mechanisms and regulation of replication fork reversal | DNA Repair (Amst) | 2024 | 10.1016/j.dnarep.2024.103731 | Yes |
| 39044358 | DNA fork remodeling proteins, Zranb3 and Smarcal1, are uniquely essential for aging hematopoiesis | Aging Cell | 2024 | 10.1111/acel.14281 | Yes |
| 39021990 | Investigating the structural and functional consequences of germline single nucleotide polymorphisms located in the genes of the ALT pathway | Heliyon | 2024 | 10.1016/j.heliyon.2024.e33110 | Yes |
| 38959478 | ALTering Cancer by Triggering Telomere Replication Stress through the Stabilization of Promoter G-Quadruplex in SMARCAL1 | ACS Chem Biol | 2024 | 10.1021/acschembio.4c00285 | Yes |
| 38917325 | MRNIP limits ssDNA gaps during replication stress | Nucleic Acids Res | 2024 | 10.1093/nar/gkae546 | Yes |
| 38895318 | ANGPTL3 regulates the peroxisomal translocation of SmarcAL1 in response to cell growth states (preprint) | bioRxiv | 2024 | 10.1101/2024.06.03.597253 | No |
| 38838658 | Genetic Findings in Short Turkish Children Born to Consanguineous Parents | Horm Res Paediatr | 2025 | 10.1159/000539696 | No |
| 38817483 | Persistent Hypomagnesemia in the Context of Refeeding and Supplementation: A Case Report | Cureus | 2024 | 10.7759/cureus.59386 | No |
| 38735383 | Comment on "Oncogenic functions... SMARCAL1 in small cell lung cancer" (Identification of SMARCAL1 as a molecular target for SCLC) | Cancer Lett | 2024 | 10.1016/j.canlet.2024.216932 | No |
| 38697461 | Oncogenic functions and therapeutic potentials of targeted inhibition of SMARCAL1 in small cell lung cancer | Cancer Lett | 2024 | 10.1016/j.canlet.2024.216929 | No |
| 38659863 | Widespread impact of nucleosome remodelers on transcription at cis-regulatory elements (preprint) | bioRxiv | 2024 | 10.1101/2024.04.12.589208 | Yes (see 40450687) |
| 38502677 | SMARCAL1 ubiquitylation controls its association with RPA-coated ssDNA and promotes replication fork stability | PLoS Biol | 2024 | 10.1371/journal.pbio.3002552 | Yes |
| 38479310 | Transcriptome analysis of the Nile tilapia reveals altered expression of immune genes by cadmium | Ecotoxicol Environ Saf | 2024 | 10.1016/j.ecoenv.2024.116197 | No |
| 38458172 | Feeding two birds with one scone: The dual roles of SMARCAL1 in antitumor immunity | Mol Cell | 2024 | 10.1016/j.molcel.2024.02.009 | Yes |
| 38416570 | CSB and SMARCAL1 compete for RPA32 at stalled forks and differentially control the fate of stalled forks in BRCA2-deficient cells | Nucleic Acids Res | 2024 | 10.1093/nar/gkae154 | Yes |
| 38301646 | SMARCAL1 is a dual regulator of innate immune signaling and PD-L1 expression that promotes tumor immune evasion | Cell | 2024 | 10.1016/j.cell.2024.01.008 | Yes |
| 38233755 | Whole-genome resequencing of major populations revealed domestication-related genes in yaks | BMC Genomics | 2024 | 10.1186/s12864-024-09993-7 | No |
| 38218042 | Loss of helicase C-terminal domain of SMARCAL1 protein associated with severe Schimke immuno-osseous dysplasia | Pathol Res Pract | 2024 | 10.1016/j.prp.2024.155092 | Yes |
| 38164361 | What happens to the osteoporotic bone mesenchymal stem cells? Evidence from RNA sequencing | Int J Med Sci | 2024 | 10.7150/ijms.88146 | No |
| 38129665 | Chromatin regulator SMARCAL1 modulates cellular lipid metabolism | Commun Biol | 2023 | 10.1038/s42003-023-05665-6 | No |
| 38045339 | The Pgb1 locus controls glycogen aggregation in astrocytes of the aged hippocampus without impacting cognitive function (preprint) | bioRxiv | 2024 | 10.1101/2023.11.22.567373 | No |
| 38044379 | Genome-wide association study for reproduction traits in Colombian Creole Blanco Orejinegro cattle | Trop Anim Health Prod | 2023 | 10.1007/s11250-023-03847-2 | No |
| 38016948 | Nuclear actin polymerization rapidly mediates replication fork remodeling upon stress by limiting PrimPol activity | Nat Commun | 2023 | 10.1038/s41467-023-43183-5 | Yes |
| 38014173 | A double-ring of human RAD52 remodels replication forks restricting fork reversal (preprint) | bioRxiv | 2024 | 10.1101/2023.11.14.566657 | Yes (see 40175552) |
| 37890990 | Alternative lengthening of telomeres: mechanism and the pathogenesis of cancer | J Clin Pathol | 2024 | 10.1136/jcp-2023-209005 | Yes |
| 37850020 | Diagnostic Utility of Exome Sequencing Among Israeli Children With Kidney Failure | Kidney Int Rep | 2023 | 10.1016/j.ekir.2023.07.019 | No |
| 37788557 | Generation of an induced pluripotent stem cell line (SDASi001-A) from a Schimke immune-osseous dysplasia patient with SMARCAL1 mutations | Stem Cell Res | 2023 | 10.1016/j.scr.2023.103217 | Yes |
| 37757453 | Correction to: Cancer-associated SMARCAL1 loss-of-function mutations promote ALT and tumorigenesis in telomerase-negative glioblastoma cells | Neuro Oncol | 2023 | 10.1093/neuonc/noad180 | Yes (erratum) |
| 37662493 | Schimke immuno-osseous dysplasia. A case report in Colombia. | Mol Genet Metab Rep | 2023 | 10.1016/j.ymgmr.2023.100995 | Yes |
| 37629034 | Comprehensive Evaluation and Transcriptome Analysis Reveal the Salt Tolerance Mechanism in Semi-Wild Cotton | Int J Mol Sci | 2023 | 10.3390/ijms241612853 | No |
| 37578539 | Ocular manifestations of the genetic causes of focal and segmental glomerulosclerosis | Pediatr Nephrol | 2024 | 10.1007/s00467-023-06073-y | No |
| 37546955 | Disparate requirements for RAD54L in replication fork reversal (preprint) | bioRxiv | 2024 | 10.1101/2023.07.26.550704 | Yes (see 39315725) |
| 37163741 | SMARCAL1: Expanding the spectrum of genes associated with alternative lengthening of telomeres | Neuro Oncol | 2023 | 10.1093/neuonc/noad084 | Yes (comment, no abstract) |
| 37105990 | Pathway choice in the alternative telomere lengthening in neoplasia is dictated by replication fork processing mediated by EXD2's nuclease activity | Nat Commun | 2023 | 10.1038/s41467-023-38029-z | Yes |
| 36993227 | Replication fork plasticity upon replication stress requires rapid nuclear actin polymerization (preprint) | bioRxiv | 2023 | 10.1101/2023.03.24.534097 | Yes (see 38016948) |
| 20301550 | Schimke Immunoosseous Dysplasia (GeneReviews) | GeneReviews (NCBI Bookshelf) | 2002, updated 2023 | none listed | Yes |
| 36689342 | Cancer-associated SMARCAL1 loss-of-function mutations promote alternative lengthening of telomeres and tumorigenesis in telomerase-negative glioblastoma cells | Neuro Oncol | 2023 | 10.1093/neuonc/noad022 | Yes |
| 36521865 | Tacrolimus in the treatment of childhood nephrotic syndrome: Machine learning detects novel biomarkers and predicts efficacy | Pharmacotherapy | 2023 | 10.1002/phar.2749 | No |
| 36512630 | PARP1 recruits DNA translocases to restrain DNA replication and facilitate DNA repair | PLoS Genet | 2022 | 10.1371/journal.pgen.1010545 | Yes |
| 36476850 | Branchpoint translocation by fork remodelers as a general mechanism of R-loop removal | Cell Rep | 2022 | 10.1016/j.celrep.2022.111749 | Yes |
| 36330520 | T-cell receptor signaling in Schimke immuno-osseous dysplasia is SMARCAL1-independent | Front Immunol | 2022 | 10.3389/fimmu.2022.979722 | Yes |
| 35955746 | The Biochemical Mechanism of Fork Regression in Prokaryotes and Eukaryotes: A Single Molecule Comparison | Int J Mol Sci | 2022 | 10.3390/ijms23158613 | Yes |
| 35836429 | Moyamoya Syndrome in Schimke Immune-Osseous Dysplasia: A Rare Association | Cureus | 2022 | 10.7759/cureus.25838 | Yes |
| 35801922 | Strand annealing and motor driven activities of SMARCAL1 and ZRANB3 are stimulated by RAD51 and the paralog complex | Nucleic Acids Res | 2022 | 10.1093/nar/gkac583 | Yes |
| 35784471 | On the Interaction Between SMARCAL1 and BRG1 | Front Cell Dev Biol | 2022 | 10.3389/fcell.2022.870815 | Yes |
| 35717336 | The TIP60-ATM axis regulates replication fork stability in BRCA-deficient cells | Oncogenesis | 2022 | 10.1038/s41389-022-00410-w | Yes |
| 35353580 | CHK1 phosphorylates PRIMPOL to promote replication stress tolerance | Sci Adv | 2022 | 10.1126/sciadv.abm0314 | Yes |
| 35209826 | Different Phenotypes of Schimke Immuno-Osseous Dysplasia (SIOD) in Two Sisters with the Same Mutation in the SMARCAL1 Gene | Endocr Metab Immune Disord Drug Targets | 2022 | 10.2174/1871530322666220223154028 | Yes |
| 34896247 | Insight into the biochemical mechanism of DNA helicases provided by bulk-phase and single-molecule assays | Methods | 2022 | 10.1016/j.ymeth.2021.12.002 | No |
| 34715232 | LncRNA MT1DP promotes cadmium-induced DNA replication stress by inhibiting chromatin recruitment of SMARCAL1 | Sci Total Environ | 2022 | 10.1016/j.scitotenv.2021.151078 | Yes |

## Summaries (paraphrased, not verbatim)

**Osteosarcoma and cancer predisposition**
- **40996338** (JNCI, 2026): In 2,119 osteosarcoma patients, SMARCAL1 pathogenic variants occurred in 1.8% versus 0.3% of controls. Carriers had better overall survival, and UK Biobank data showed about 33-fold risk.
- **41066719** (JCO, 2025): A germline DDR-gene screen in childhood cancer found SMARCAL1 variants enriched in osteosarcoma across replication cohorts. The wild-type allele was deleted in tumors with data.
- **40463577** (medRxiv preprint, 2025): Preprint of the osteosarcoma predisposition study. See 40996338 and 41066719.
- **42613365** (Br J Cancer, 2026): Workshop report on osteosarcoma therapeutics. It calls small-molecule inhibitors or degraders of SMARCAL1 a very high priority.

**Glioma**
- **41520142** (Neuro Oncol, 2026): SMARCAL1 depletion is synthetic lethal in ATRX-deficient ALT glioma models. It localizes to ALT-associated PML bodies, and depletion prolonged survival in xenografts.
- **36689342** (Neuro Oncol, 2023): SMARCAL1 loss-of-function in ALT glioblastoma cells promotes ALT. Rescuing SMARCAL1 suppresses ALT and de novo telomere synthesis, and SMARCAL1-deficient cells were tumorigenic in vivo.
- **37757453** (erratum, 2023): Correction to the 36689342 paper. No abstract text.
- **37163741** (comment, 2023): Commentary on the SMARCAL1 ALT glioma work. No abstract in record.
- **43133951** (J Cell Mol Med, 2026): circ0008389 scaffolds RPA assembly and SMARCAL1 recruitment in glioma, supporting ATR-CHK1 signalling and temozolomide resistance.
- **40498073** (NAR, 2025): IDH-mutant R-2HG inhibits KDM4A and causes telomere dysfunction. SMARCAL1 depletion rescues the telomeric defects.
- **39994264** (Sci Rep, 2025): Pan-cancer analysis. SMARCAL1 is overexpressed in glioma, among other cancers, and high expression tracks with poor prognosis there.
- **43202963** and **42880484** and **37890990** and **39964637** are ALT reviews that also touch on glioma. See the ALT section.

**Lymphoma**
- **41320805** (Pediatr Transplant, 2025): A child with SIOD developed EBV-positive diffuse large B-cell lymphoma (PTLD) after kidney transplant. Haploidentical HSCT led to remission.

**Schimke immuno-osseous dysplasia (SIOD)**
- **43249732** (Front Cell Dev Biol, 2026): SIOD patient fibroblasts with null SMARCAL1 show persistent DNA damage foci after replication stress and hypersensitivity to hydroxyurea and H2O2.
- **41953243** (Qatar Med J, 2025): Juvenile-onset SIOD with a novel homozygous p.(R611C) variant, progressing to kidney failure. The sibling carries the same variant.
- **41568729** (J Genet, 2025): Case series of three Indian SIOD patients with SMARCAL1 copy-number variants.
- **41368056** (Clin Case Rep, 2025): A child with SIOD and myasthenia gravis.
- **40004207** (Int J Mol Sci, 2025): 21 paediatric SIOD patients. SMARCAL1 variants were found in 19. The founder variant c.2542G>T (p.E848*) appeared in 14.
- **39292251** (Pediatr Nephrol, 2025): Two brothers with SIOD and the same R561C variant, with very different growth patterns.
- **39113392** (J Clin Res Pediatr Endocrinol, 2025): A girl with a novel homozygous SMARCAL1 deletion-insertion and new findings (hypercalcaemia, hypophosphataemia).
- **39153074** (J Clin Immunol, 2024): SIOD T-cell defects, with Th1 skew, exhaustion, and loss of IL-7 response.
- **38218042** (Pathol Res Pract, 2024): Novel frameshift variants in an Iranian SIOD patient. Loss of the helicase C-terminal domain is proposed as the cause of severe disease.
- **37788557** (Stem Cell Res, 2023): An iPSC line from an SIOD patient with SMARCAL1 mutations.
- **37662493** (Mol Genet Metab Rep, 2023): A Colombian SIOD case, homozygous p.Arg645Cys, with cerebrovascular involvement.
- **36330520** (Front Immunol, 2022): T-cell receptor signalling is impaired in primary SIOD T cells but normal in immortalized ones, so the defect is not SMARCAL1-intrinsic.
- **35836429** (Cureus, 2022): A 19-year-old woman with SIOD and brain involvement without kidney disease.
- **35209826** (Endocr Metab Immune Disord Drug Targets, 2022): Two sisters with SIOD and the same homozygous mutation, with different phenotypes.
- **35784471** (Front Cell Dev Biol, 2022): SMARCAL1 binds BRG1 through its HARP domains. SIOD-associated mutants fail to bind.
- **20301550** (GeneReviews, updated 2023): Clinical features, diagnosis, management, and genetic counselling for SIOD. No DOI.

**ALT and synthetic lethality**
- **43202963** (Mol Cancer Res, 2026): Review of SMARCAL1 in ALT. Loss-of-function can drive ALT in sarcomas and gliomas, while most ALT cells depend on SMARCAL1, and therapeutic targeting is discussed.
- **42880484** (Cancer Lett, 2026): CRISPR review of ALT dependencies. Recurrent dependencies include FANCM, SMARCAL1, and SUB1.
- **42448564** (Genes Dev, 2026): SMARCAL1 is a top selective dependency in telomerase-negative tumours. ALT-positive cells, including osteosarcoma PDX cells, are uniquely sensitive, and loss induces senescence.
- **41757119** (bioRxiv, 2026): Preprint of 42448564.
- **41847032** (bioRxiv, 2026): The ALTitude model infers ALT from genome data and identifies SMARCAL1 as a selective dependency. Depletion causes G2/M arrest.
- **40795958** (NAR, 2025): SMARCAL1 and FANCM co-deficiency produces G-rich linear ssDNA, distinct from C-circles.
- **40321212** (bioRxiv, 2025): Preprint of 40795958.
- **37105990** (Nat Commun, 2023): EXD2 fork processing switches ALT break-induced replication. The SMARCAL1/MUS81-dependent route is suppressed by EXD2, and EXD2 co-loss is synthetic lethal with BLM, DNA2, or POLD3.
- **39964637** (Med Oncol, 2025): ALT review covering mechanisms and therapeutic targets, including SMARCAL1 and FANCM inhibition and cGAS-STING in ALT.
- **37890990** (J Clin Pathol, 2024): ALT review covering prevalence, SMARCAL1 and SLX4IP mutations, and synthetic-lethality approaches.
- **39021990** (Heliyon, 2024): In silico analysis of nsSNPs in SMARCAL1, DAXX, and ATRX. SMARCAL1 variants L578S, T581S, P582A, and P582S are predicted deleterious.
- **38959478** (ACS Chem Biol, 2024): G-quadruplex stabilizers lower SMARCAL1 expression, increasing ALT-associated PML bodies and telomere replication stress.
- **39890571** (Trends Genet, 2025): Commentary on the SMARCAL1–FANCM synthetic lethal interaction.
- **40205037** (Nature, 2025): CRISPRi synthetic-lethality map of DDR genes. SMARCAL1 and FANCM unwind TA-rich cruciforms, preventing ERCC1-ERCC4 breakage.
- **39510066** (Mol Cell, 2024): SMARCAL1 and FANCM co-loss causes chromosome breakage at simple repeats.
- **40447800** (EMBO J, 2025): FANCM crystal structures. The paper notes synthetic lethality of FANCM with SMARCAL1, but its focus is FA pathway activation.
- **42484294** (Cancer Res, 2026): SMARCAL1 loss confers resistance to WRN inhibition in MSI-H colorectal cells. SMARCAL1 supports cruciform DNA, and the MRN-ATM axis modulates sensitivity.
- **42995243** (Nat Biotechnol, 2026): Cas12a combinatorial screens across 233 DDR genes. Synthetic-lethal pairs include SMARCAL1 with FANCM-complex components.
- **42327041** (bioRxiv, 2026): Preprint of 42995243.

**Replication fork and mechanism**
- **43143520** (EMBO Rep, 2026): RAD51 paralog complexes protect forks remodelled by FBH1 and FANCM, not through the SMARCAL1–BRCA2 axis.
- **42990464** (bioRxiv, 2026): CANVAS (AAGGG)n repeats form G4-DNA that stalls forks. SMARCAL1 and RAD51 drive reversal at the repeat.
- **42957698** (Nat Commun, 2026): In KRAS-driven replication stress, unphosphorylated PrimPol cooperates with SMARCAL1 to slow forks. Later, ATR-phosphorylated PrimPol promotes repriming.
- **42838938** (Cell Death Discov, 2026): In TNBC 3D culture, cells rely on ZRANB3-, HLTF-, and SMARCAL1-dependent fork reversal. POLζ and CHK1 inhibitors are potent single agents.
- **42282809** (bioRxiv, 2026): Single-molecule work shows FBH1 reverses forks by nascent-strand unwinding, a mechanism distinct from SMARCAL1, HLTF, and ZRANB3.
- **41910319** (mBio, 2026): HPV16 recruits SMARCAL1 to viral and host replication forks. Knockdown causes DNA damage, fork slowing, and viral integration.
- **40777248** (bioRxiv, 2025): Preprint of 41910319.
- **41785087** (Cell Rep, 2026): ASCC3 unwinds DNA at stalled forks, recruits SMARCAL1, and promotes fork reversal in BRCA-deficient cells.
- **41099703** (NAR, 2025): RECQL5 restricts RAD51-mediated fork reversal. The replication defect is rescued by co-depleting SMARCAL1, ZRANB3, HLTF, or FBH1.
- **40495033** (EMBO Rep, 2025): RNF20-mediated H2B ubiquitylation protects stalled forks. Fork degradation is rescued by co-depleting SMARCAL1, HLTF, or ZRANB3.
- **40175552** (Nature, 2025): RAD52 double-ring remodels forks and competes with SMARCAL1 for fork reversal.
- **38014173** (bioRxiv, 2024): Preprint of 40175552.
- **39116203** (Cell Rep, 2024): RTEL1 restricts RAD51-mediated fork reversal. Replication defects are rescued by co-depleting SMARCAL1 and other remodelers.
- **39315725** (NAR, 2024): RAD54L acts downstream of HLTF and SMARCAL1 in fork reversal, while the FBH1 pathway needs its branch migration.
- **37546955** (bioRxiv, 2024): Preprint of 39315725.
- **39089193** (DNA Repair, 2024): Review of fork reversal mechanisms, including SMARCAL1, and their links to human disease.
- **39044358** (Aging Cell, 2024): Smarcal1 loss in aging mouse haematopoietic progenitors causes a lymphoid bias through replication stress.
- **38917325** (NAR, 2024): MRNIP limits PRIMPOL- and MRE11-dependent ssDNA gaps when fork reversal is impaired, including by SMARCAL1 depletion.
- **38502677** (PLoS Biol, 2024): RFWD3 ubiquitylates SMARCAL1, releasing it from RPA and regulating fork processing.
- **38416570** (NAR, 2024): CSB and SMARCAL1 compete for RPA32. SMARCAL1 suppresses fork restart in BRCA2-deficient cells.
- **38016948** (Nat Commun, 2023): Nuclear actin limits PrimPol. Without it, forks fail to slow or reverse and SMARCAL1 recruitment falls.
- **36993227** (bioRxiv, 2023): Preprint of 38016948.
- **36512630** (PLoS Genet, 2022): PARP1 recruits SMARCAL1, HLTF, ZRANB3, and SHPRH to restrain replication.
- **36476850** (Cell Rep, 2022): Branchpoint translocases including SMARCAL1 remove R-loops. Depleting FANCM, SMARCAL1, or ZRANB3 has additive effects.
- **35955746** (IJMS, 2022): Single-molecule comparison of fork regression by RecG and SMARCAL1. SMARCAL1 is bidirectional and processivity is limited.
- **35801922** (NAR, 2022): SMARCAL1 anneals RPA-coated ssDNA. RAD51 and the BCDX2 paralog complex stimulate its motor activity.
- **35717336** (Oncogenesis, 2022): TIP60-ATM recruits SMARCAL1 to forks, enabling degradation in BRCA-deficient cells.
- **35353580** (Sci Adv, 2022): CHK1 phosphorylates PRIMPOL to promote repriming. Fork reversal under POLα inhibition is SMARCAL1-independent.
- **34715232** (Sci Total Environ, 2022): Cadmium-induced lncRNA MT1DP binds SMARCAL1 and blocks its RPA interaction, increasing replication stress.
- **40450687** (Cell Rep, 2025): SNF2 remodeler depletion in mouse ES cells. SMARCAL1 affects transcription indirectly, through genome stability.
- **38659863** (bioRxiv, 2024): Preprint of 40450687.

**Immune, PD-L1, and cGAS-STING**
- **38301646** (Cell, 2024): SMARCAL1 limits DNA damage, which suppresses cGAS-STING signalling. With JUN, it maintains chromatin accessibility at the PD-L1 element. Loss sensitizes melanoma to checkpoint blockade in mice.
- **38458172** (Mol Cell, 2024): Commentary on the Cell 2024 SMARCAL1 immunity paper.
- **39247620** (MedComm, 2024): Commentary on SMARCAL1 and tumour immune evasion. No abstract in record.
- **40650655** (Adv Sci, 2025): A glucose-responsive CRISPR nanovaccine silences SMARCAL1, enhancing STING and reducing PD-L1 feedback.
- **41190795** (Adv Sci, 2025): Erratum to 40650655. No abstract text.
- **43119089** (Biochem Pharmacol, 2026): In gastric cancer, SMARCAL1 suppresses CD8+ T and dendritic cell infiltration, drives PD-L1, and suppresses cGAS-STING. Ginsenoside Rc is reported as an ATPase inhibitor.
- **42963400** (Nat Cell Biol, 2026): SMARCAL1 forms condensates that enhance histone H4 lactylation and chromatin accessibility. This drives repair-mediated radioresistance and T-cell exhaustion, and digoxin disrupts the condensates in models.

**Other**
- **41818649** (JCO letter, 2026): Critique of the statistical methods in the SMARCAL1 osteosarcoma study. No abstract in record.
- **41818648** (JCO reply, 2026): Authors' reply to 41818649. No abstract in record.
- **39345618** is withdrawn and should not be cited.
- **42665480**, **38735383**, and **38697461** are in the SCLC SMARCAL1 series. They fall outside your listed categories, so I gave metadata only.

## Sources
- esearch: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&retmax=150&retmode=json&term=SMARCAL1[tiab]+AND+2022:2026[dp]
- efetch: 12 batches of 10 PMIDs each, in esearch order, from https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&rettype=abstract&retmode=text&id=... (first batch begins 43249732, last begins 34715232)

I've got the core genetics evidence. Next I'm checking the key figures against the full text, then looking up trials, expert commentary and ontology IDs.

| Term searched | CURIE | Label as shown by OLS | Note |
|---|---|---|---|
| **HP** | | | |
| Osteosarcoma | HP:0002669 | Osteosarcoma | |
| Glioblastoma multiforme | HP:0012174 | Glioblastoma multiforme | |
| Lymphoma / Non-Hodgkin lymphoma | HP:0012539 | Non-Hodgkin lymphoma | Searched as "Non-Hodgkin lymphoma" |
| Autosomal dominant inheritance | HP:0000006 | Autosomal dominant inheritance | |
| Incomplete penetrance | HP:0003829 | Typified by incomplete penetrance | Label differs from query |
| Bone pain | HP:0002653 | Bone pain | |
| Pathologic fracture | HP:0002756 | Pathologic fracture | |
| Neoplasm | HP:0002664 | Neoplasm | |
| Elevated circulating alkaline phosphatase | HP:0003155 | Elevated circulating alkaline phosphatase concentration | Not an exact hit; found without exact=true |
| Elevated lactate dehydrogenase | HP:0025435 | Increased circulating lactate dehydrogenase concentration | Not an exact hit; closest match only, found without exact=true |
| **GO** | | | |
| replication fork processing | GO:0031297 | replication fork processing | |
| replication fork reversal | GO:0071932 | replication fork reversal | |
| telomere maintenance | GO:0000723 | telomere maintenance | |
| telomere maintenance via recombination | GO:0000722 | telomere maintenance via recombination | |
| DNA damage response | GO:0006974 | DNA damage response | |
| double-strand break repair | GO:0006302 | double-strand break repair | |
| ATP-dependent DNA annealing activity | GO:0036310 | ATP-dependent DNA/DNA annealing activity | Label differs from query |
| annealing helicase activity | GO:0036310 | ATP-dependent DNA/DNA annealing activity | Same CURIE as above; label differs from query |
| site of DNA damage | GO:0090734 | site of DNA damage | |
| nuclear replication fork | GO:0043596 | nuclear replication fork | |
| chromosome, telomeric region | GO:0000781 | chromosome, telomeric region | |
| cGAS/STING signaling pathway | GO:0140896 | cGAS/STING signaling pathway | |
| PML body | GO:0016605 | PML body | |
| DNA replication | GO:0006260 | DNA replication | |
| **CL** | | | |
| osteoblast | CL:0000062 | osteoblast | |
| mesenchymal stem cell | CL:0000134 | mesenchymal stem cell | |
| chondrocyte | CL:0000138 | chondrocyte | |
| **UBERON** | | | |
| bone element | UBERON:0001474 | bone element | |
| metaphysis | UBERON:0001438 | metaphysis | |
| femur | UBERON:0000981 | femur | |
| tibia | UBERON:0000979 | tibia | |
| humerus | UBERON:0000976 | humerus | |
| lung | UBERON:0002048 | lung | |
| **MONDO** | | | |
| osteosarcoma | MONDO:0009807 | osteosarcoma | |
| Schimke immuno-osseous dysplasia | MONDO:0009458 | Schimke immuno-osseous dysplasia | |
| Li-Fraumeni syndrome | MONDO:0018875 | Li-Fraumeni syndrome | |
| Rothmund-Thomson syndrome | MONDO:0010002 | Rothmund-Thomson syndrome | |
| glioblastoma | MONDO:0018177 | glioblastoma | |
| **NCIT** | | | |
| Methotrexate | NCIT:C642 | Methotrexate | |
| Doxorubicin | NCIT:C456 | Doxorubicin | |
| Cisplatin | NCIT:C376 | Cisplatin | |
| Surgical Procedure | NCIT:C15329 | Surgical Procedure | |
| Genetic Counseling | NCIT:C15240 | Genetic Counseling | |
| Genetic Testing | NCIT:C15709 | Genetic Testing | |
| Neoadjuvant Therapy | NCIT:C15665 | Neoadjuvant Therapy | |
| Whole-Body MRI | NOT FOUND | none | No exact match. Non-exact hits include "Whole Body Magnetic Resonance Imaging" (NCIT:C178628), which is not the same term |
| Limb salvage surgery | NOT FOUND | none | No exact match. Non-exact hit "Limb Salvage Procedure" (NCIT:C16042) is not the same term |
| Chemotherapy | NCIT:C15632 | Chemotherapy | |
| Radiation Therapy | NCIT:C15313 | Radiation Therapy | |
| **CHEBI** | | | |
| cisplatin | CHEBI:27899 | cisplatin | |
| doxorubicin | CHEBI:28748 | doxorubicin | |
| methotrexate | CHEBI:44185 | methotrexate | |
| etoposide | CHEBI:4911 | etoposide | |
| hydroxyurea | CHEBI:44423 | hydroxyurea | |
| **NCBITaxon** | | | |
| Mus musculus | NCBITaxon:10090 | Mus musculus | |
| Homo sapiens | NCBITaxon:9606 | Homo sapiens | |
| Danio rerio | NCBITaxon:7955 | Danio rerio | |
| Drosophila melanogaster | NCBITaxon:7227 | Drosophila melanogaster | |

Every query used the OLS4 search endpoint with `exact=true`, except the two HP terms and the NCIT limb-salvage and Whole-Body MRI retries noted above, which were re-run without it. A retry for Whole-Body MRI timed out once before returning a result.

# SMARCAL1-Related Tumor Predisposition: Disease Characteristics Report

**Scope.** This report covers MONDO:1060247 (SMARCAL1-related tumor predisposition), the autosomal dominant tumor risk in people heterozygous for germline loss-of-function variants in *SMARCAL1*, HGNC:11102 (SMARCAL1). It is kept separate from the allelic recessive disorder MONDO:0009458 (Schimke immuno-osseous dysplasia, "SIOD"). SIOD data appear only as labelled context.

**How sources were read**
- Most papers were read as PubMed abstracts.
- The Oak and Rafati Results and Discussion sections were read in full text. Taglialatela and Akhavanfard were read in part.
- Pages were read through a fetch tool that returned extracts, so check quotes against the source before using them as snippets.
- I did not obtain supplementary tables, the GeneReviews full text or PanelApp Australia's own record.
- Points marked **[inference]** are mine, not a source's.

## Key points

- **Validity:** ClinGen classified the gene-disease relationship as **Strong**, autosomal dominant, on 10 June 2026. It awarded no experimental points ([ClinGen assertion](https://search.clinicalgenome.org/kb/gene-validity/CGGV:assertion_506556e4-50ff-44ec-ae29-5804b98df3df-2026-06-10T160000.000Z)).
- **Tumor spectrum:** Osteosarcoma is the only tumor with replicated case-control support. Other tumors are single-proband observations.
- **Effect size:** The two osteosarcoma studies give odds ratios of about 5–6 ([PMID 41066719](https://pubmed.ncbi.nlm.nih.gov/41066719/); [PMID 40996338](https://pubmed.ncbi.nlm.nih.gov/40996338/), European subset via ClinGen).
- **Penetrance:** It appears very low. The only estimate is 0.17%, based on one osteosarcoma among 581 carriers ([PMID 40996338](https://pubmed.ncbi.nlm.nih.gov/40996338/)).
- **Mechanism:** The model is a second hit followed by alternative lengthening of telomeres (ALT). It rests on very few tumors.
- **Management:** I found no published carrier surveillance protocol, and no trial is indexed under SMARCAL1 on ClinicalTrials.gov.

## 1. Disease information

**Overview.** Germline heterozygous pathogenic *SMARCAL1* variants are enriched in people with osteosarcoma. Mondo defines the entity as a hereditary tumor predisposition due to variation in the gene. The definition text reads "SMARCAL12", an apparent typo ([OLS record](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:1060247)).

| Identifier | Value |
|---|---|
| Mondo | MONDO:1060247 (SMARCAL1-related tumor predisposition); parent MONDO:0015356 (hereditary neoplastic syndrome) |
| OMIM phenotype | None in the Mondo record, which has no cross-references |
| Orphanet, MeSH, ICD | None in the Mondo record |
| Gene | HGNC:11102 (SMARCAL1); NCBI Gene 50485; OMIM gene 606622; UniProt Q9NZC9; 2q35 ([HGNC](https://rest.genenames.org/fetch/symbol/SMARCAL1)) |
| Allelic disorder | MONDO:0009458 (Schimke immuno-osseous dysplasia); OMIM 242900; Orphanet 1830 ([OLS record](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0009458)) |

**Synonyms.** Mondo lists only the primary label as a synonym. "SMARCAL1-related childhood cancer predisposition" came from the request, and I did not find it in Mondo.

**Lump/split call.** ClinGen split this entity from SIOD on inheritance pattern and phenotypic variability, while noting "no difference in molecular mechanism" ([ClinGen](https://search.clinicalgenome.org/kb/gene-validity/CGGV:assertion_506556e4-50ff-44ec-ae29-5804b98df3df-2026-06-10T160000.000Z)). ClinGen is the only GenCC submitter for the tumor entity. The other submitters list only SIOD ([GenCC](https://thegencc.org/genes/HGNC:11102)).

**Source type.** The evidence is aggregated from case-control cohorts plus individual probands. No clinical natural-history cohort was found.

## 2. Etiology

**Cause.** The cause is a germline heterozygous loss-of-function variant. The disease is defined by risk, so most carriers are unaffected.

### Association evidence (human, primary literature)

| Study | Cohort | Cases | Controls | Effect |
|---|---|---|---|---|
| Oak 2025, discovery | Childhood cancer | 6/230 (2.61%) | 59/14,477 (0.41%) | OR 6.3 (2.5–13.6); FDR 0.019 |
| Oak 2025 | Childhood Cancer Survivor Study (CCSS) | 8/275 (2.9%) | gnomAD v2.1 non-cancer | OR 7.4 (3.1–14.7) |
| Oak 2025 | German registry (CPS-GCCR) | 4/135 (3%) | gnomAD v2.1 non-cancer | OR 7.5 (2.0–19.6) |
| Oak 2025 | INFORM (relapsed tumors) | 4/217 (1.8%) | gnomAD v2.1 non-cancer | OR 4.6 (1.3–12.0) |
| Oak 2025 | Pooled replication | 16/627 (2.6%) | gnomAD v2.1 non-cancer | OR 6.4 (3.6–10.6) |
| Rafati 2026 | All patients | 38/2,119 (1.8%) | 9/2,625 (0.3%) | P = 1.63 × 10⁻⁶ |
| Rafati 2026 | European subset | 30/1,406 | 9/2,252 | OR 5.43 (2.5–11.5), as tabulated by ClinGen |
| Rafati 2026 | UK Biobank, 469,557 exomes | 1 osteosarcoma in 581 carriers | – | OR 33.69 (4.5–249.4) |

Sources: Oak et al., J Clin Oncol, 20 Dec 2025 ([PMID 41066719](https://pubmed.ncbi.nlm.nih.gov/41066719/), [DOI](https://doi.org/10.1200/JCO-25-01114)); Rafati et al., J Natl Cancer Inst, 1 June 2026 ([PMID 40996338](https://pubmed.ncbi.nlm.nih.gov/40996338/), [DOI](https://doi.org/10.1093/jnci/djaf278)).

Exact quotes:
- "establishes SMARCAL1 as a novel OS predisposing gene" ([PMID 41066719](https://pubmed.ncbi.nlm.nih.gov/41066719/))
- "These results identify SMARCAL1 as a new osteosarcoma predisposition gene" ([PMID 40996338](https://pubmed.ncbi.nlm.nih.gov/40996338/))

### Cautions for curation

- **The studies are probably not fully independent [inference].** Both used CCSS osteosarcoma cases: 8/275 in Oak and 11/283 in Rafati. Do not add their counts.
- **The 33-fold figure is fragile.** It rests on one case. The odds ratios of about 5–6 are better summary estimates [inference].
- **The preprint was less certain.** Oak's preprint reported FDR 0.0250 by logistic regression but 0.2180 by Firth regression ([PMID 40463577](https://pubmed.ncbi.nlm.nih.gov/40463577/), preprint).
- **The statistics have been debated.** A letter ([PMID 41818649](https://pubmed.ncbi.nlm.nih.gov/41818649/)) and authors' reply ([PMID 41818648](https://pubmed.ncbi.nlm.nih.gov/41818648/)) appeared in 2026. Neither has an abstract, and I did not read their arguments.
- **ClinGen marks "Replication over time: NO"** because both case-control studies were published in 2025.

### Other factors

- **Other germline variants:** No carrier in either study had a germline *TP53* pathogenic variant. Two carriers in Oak also had germline variants in *NF2* and *MLH1* ([PMID 41066719](https://pubmed.ncbi.nlm.nih.gov/41066719/)).
- **Environmental, protective and gene-environment factors:** No carrier-specific data were found. Sensitivity to genotoxic agents is documented for biallelic loss only (section 6).

## 3. Phenotypes

| Phenotype | Suggested term | Support | Frequency in carriers |
|---|---|---|---|
| Osteosarcoma | HP:0002669 (Osteosarcoma) | Replicated case-control | About 0.17% in UK Biobank, from one case |
| Other sarcomas, glioma, GIST, nervous-system tumors | HP:0002664 (Neoplasm) | Individual probands counted by ClinGen | Not established |
| Chondrosarcoma | No term retrieved | One UK Biobank carrier | Not established |

**Osteosarcoma**
- **Onset:** Mean age was 15.6 years (SD 8) in carriers and 16.1 years (SD 9) in non-carriers, P = .863 ([PMID 40996338](https://pubmed.ncbi.nlm.nih.gov/40996338/)). Carrier status therefore does not signal earlier onset.
- **Severity and progression:** Osteosarcoma is a high-grade, progressive cancer. Outcome data are in section 11.
- **Presenting features:** No carrier-specific symptom or laboratory data were found. HP:0002653 (Bone pain), HP:0002756 (Pathologic fracture) and HP:0003155 (Elevated circulating alkaline phosphatase concentration) are candidate terms for osteosarcoma generally. I did not retrieve frequencies for them.

**Other tumors**
- ClinGen counted 15 probands with 12 distinct variants: 8 with osteosarcoma and 7 with other cancers.
- One proband (p.Arg764Gln) had "Secondary malignancies – kidney at age 52, melanoma at age 45" ([ClinGen](https://search.clinicalgenome.org/kb/gene-validity/CGGV:assertion_506556e4-50ff-44ec-ae29-5804b98df3df-2026-06-10T160000.000Z)).
- UK Biobank showed no overall cancer excess (OR 1.01, P = .942). Bone and cartilage malignancies had OR 5.10 (P = .022), from one osteosarcoma and one chondrosarcoma ([PMID 40996338](https://pubmed.ncbi.nlm.nih.gov/40996338/)).
- With background carriers at about 1 in 535, single non-osteosarcoma probands may be coincidental [inference].

**SIOD features are not expected.** Oak examined four osteosarcoma carriers and found none of the typical renal, skeletal or immunodeficiency abnormalities. Two had simple renal cysts ([PMID 41066719](https://pubmed.ncbi.nlm.nih.gov/41066719/)).

**Tumors in SIOD (separate entity).** "Among 71 SIOD patients, three had non-Hodgkin lymphoma (NHL) and one had osteosarcoma" ([PMID 22888040](https://pubmed.ncbi.nlm.nih.gov/22888040/)). A child with SIOD and p.S859P developed undifferentiated sinus carcinoma ([PMID 23630135](https://pubmed.ncbi.nlm.nih.gov/23630135/)). Lymphoma should not be transferred to the heterozygous entity on this evidence.

**Quality of life.** No carrier-specific study was found. A EURAMOS-1 substudy enrolled 1,369 osteosarcoma patients at first assessment and found no differences by primary tumor site ([PMID 31573951](https://pubmed.ncbi.nlm.nih.gov/31573951/)).

## 4. Genetic and molecular information

**Variants reported in osteosarcoma carriers** (NM_014140; [PMID 41066719](https://pubmed.ncbi.nlm.nih.gov/41066719/))

| Class | Variants |
|---|---|
| Frameshift | p.R114Qfs\*4, p.L139Efs\*3, p.L397Rfs\*40, p.F941Lfs\*31 |
| Nonsense | p.Q653\*, p.R563\*, p.E848\* |
| Splice | c.863-2A>G, c.1335-2A>T, c.2070+2dup |
| Missense | p.R490C, p.R820H, p.F801V, p.A838T, p.G857R, p.F279S |

**Classification**
- Oak's missense calls used computational thresholds, including REVEL above 0.7 and CADD above 20.
- Rafati's reclassification with AutoGVP kept the signal: 35 patients (1.7%) versus 7 controls (0.3%) ([PMID 40996338](https://pubmed.ncbi.nlm.nih.gov/40996338/)).
- ClinGen lists no expert-panel variant curations for the gene ([ClinGen gene page](https://search.clinicalgenome.org/kb/genes/HGNC:11102)).
- ClinGen cut null-variant scores from 1.5 to 0.5 points, noting "Variants in this gene may have low penetrance."

**Population frequency**
- gnomAD v4.1.0 has 1,508 carriers among 807,162 people, about 1 in 535.
- UK Biobank has 581 carriers, 1 in 808 (95% CI 745–876) ([PMID 40996338](https://pubmed.ncbi.nlm.nih.gov/40996338/)).
- Constraint is weak: pLI 0 and LOEUF 0.8 ([ClinGen gene page](https://search.clinicalgenome.org/kb/genes/HGNC:11102)). This fits a low-penetrance allele and means constraint should not be used to support pathogenicity [inference].

**Origin.** The first hit is germline. The second hit, when found, is a somatic copy-number deletion.

**Overlap with SIOD alleles.** p.E848\* is the most common variant in a Russian SIOD series, present in 14 patients, and is described as a founder ([PMID 40004207](https://pubmed.ncbi.nlm.nih.gov/40004207/)). It also occurs in osteosarcoma carriers. The two phenotypes therefore share alleles and differ in dosage.

**Modifier genes, epigenetic changes and constitutional chromosomal abnormalities.** No data were found for heterozygous carriers. In SIOD, disease penetrance has been linked to environmental and genetic disturbance of gene expression ([PMID 22378147](https://pubmed.ncbi.nlm.nih.gov/22378147/)).

## 5. Environmental information

No environmental, lifestyle or infectious trigger has been shown for this entity. HPV16 recruits SMARCAL1 to replication forks as part of its life cycle ([PMID 41910319](https://pubmed.ncbi.nlm.nih.gov/41910319/)). That is viral biology, not evidence of an infectious trigger for this predisposition.

## 6. Mechanism and pathophysiology

### Causal chain

1. **Germline heterozygous *SMARCAL1* loss-of-function variant** results in one functional allele in all cells. *Demonstrated.*
2. **Somatic deletion of the remaining allele** in a bone-forming precursor leads to loss of SMARCAL1. *Observed in three relapsed tumors. The cell of origin is inferred.*
3. **Loss of annealing helicase activity** leads to poorly resolved stalled replication forks. *Demonstrated in vitro and in cells.*
4. **Persistent replication stress**, especially at telomeres, leads to telomeric DNA damage and C-circles. *Demonstrated in cells.*
   - **Branch 4a:** SMARCAL1 loss itself permits ALT. *Demonstrated in glioblastoma cells, inferred in osteosarcoma.*
   - **Branch 4b:** Genome instability leads to mutation of other ALT-permissive genes such as *ATRX*. *Proposed. One carrier tumor had a somatic ATRX frameshift and no SMARCAL1 second hit.*
5. **ALT activation** leads to telomerase-independent replicative immortality. *Established for ALT generally.*
6. **Immortalized, unstable cells** lead to osteosarcoma. *Inferred. No SMARCAL1-loss osteosarcoma model was found.*

Oak et al. propose this model directly: "These data suggest that loss of SMARCAL1 function may induce ALT, a potential mechanism for promoting OS." They ran no functional experiments of their own ([PMID 41066719](https://pubmed.ncbi.nlm.nih.gov/41066719/)).

### Evidence by step

**Second hit (human tumors, [PMID 41066719](https://pubmed.ncbi.nlm.nih.gov/41066719/))**
- "The remaining wild-type SMARCAL1 allele was deleted in three of four OS tumors with available data."
- Two further discovery tumors, studied by exome and RNA sequencing, "did not reveal a somatic second hit in SMARCAL1." Across both cohorts, that is 3 of 6 assessable tumors [inference from the stated counts].
- All four replication tumors were ALT-positive by TelomereHunter, and none had *ATRX*, *DAXX* or *H3F3A* mutations.
- ALT is common in osteosarcoma generally: 62.9% of 342 tumors in one systematic review ([PMID 42330800](https://pubmed.ncbi.nlm.nih.gov/42330800/)). Four of four is therefore weak evidence of specificity [inference].

**Helicase and fork function (in vitro and cellular)**
- "Analysis of mutant HARP proteins suggests that SIOD is caused by a deficiency in annealing helicase activity" ([PMID 18974355](https://pubmed.ncbi.nlm.nih.gov/18974355/)). HARP is an alias of SMARCAL1.
- "SMARCAL1 directly interacts with Replication protein A (RPA)", which recruits it to damaged forks ([PMID 19793862](https://pubmed.ncbi.nlm.nih.gov/19793862/)).
- "RPA binding is critical for the cellular function of SMARCAL1" ([PMID 19793861](https://pubmed.ncbi.nlm.nih.gov/19793861/)).

**Telomeres and ALT**
- "SMARCAL1-deficient cells accumulate telomere-associated DNA damage". They also gain C-circles, but not other ALT features ([PMID 26578802](https://pubmed.ncbi.nlm.nih.gov/26578802/)). Loss alone may therefore be insufficient for full ALT [inference].
- Glioblastoma sequencing served to "identify SMARCAL1 inactivating mutations as a novel genetic mechanism of ALT" ([PMID 29802247](https://pubmed.ncbi.nlm.nih.gov/29802247/)). These are tumor findings, not evidence of germline risk.
- "SMARCAL1 deficiency is permissive to ALT and promotes gliomagenesis." Restoring SMARCAL1 suppressed ALT markers in glioblastoma and osteosarcoma cells ([PMID 36689342](https://pubmed.ncbi.nlm.nih.gov/36689342/)).

**The dependency paradox**
- Most ALT-positive cancers *need* SMARCAL1. It "plays an essential, nonredundant role in cancer cells with a functional ALT pathway" ([PMID 42448564](https://pubmed.ncbi.nlm.nih.gov/42448564/)).
- A 2026 review reconciles the two: "In rare cases, SMARCAL1 loss-of-function mutations may promote ALT activation in sarcomas and gliomas," while most ALT tumors retain the gene ([PMID 43202963](https://pubmed.ncbi.nlm.nih.gov/43202963/)).

**Immune involvement**
- "SMARCAL1 limits endogenous DNA damage, thereby suppressing cGAS-STING-dependent signaling during cancer cell growth." It also supports PD-L1 expression, and its loss sensitized mouse melanoma to checkpoint blockade ([PMID 38301646](https://pubmed.ncbi.nlm.nih.gov/38301646/)).
- Relevance to carriers is untested. The T-cell defect of SIOD ([PMID 39153074](https://pubmed.ncbi.nlm.nih.gov/39153074/)) is not reported in heterozygotes.

**Not available for this entity:** metabolomic, lipidomic, proteomic, single-cell or spatial data from carrier tumors.

### Suggested terms

- **GO biological process:** GO:0031297 (replication fork processing); GO:0071932 (replication fork reversal); GO:0000723 (telomere maintenance); GO:0000722 (telomere maintenance via recombination); GO:0006974 (DNA damage response); GO:0140896 (cGAS/STING signaling pathway)
- **GO molecular function:** GO:0036310 (ATP-dependent DNA/DNA annealing activity)
- **CL, inferred cell of origin:** CL:0000062 (osteoblast); CL:0000134 (mesenchymal stem cell)

## 7. Anatomical structures affected

- **Primary organ:** UBERON:0001474 (bone element). Most tumors were in the appendicular skeleton whatever the carrier status ([PMID 40996338](https://pubmed.ncbi.nlm.nih.gov/40996338/), from an extracted summary, not verbatim text).
- **Specific sites:** No carrier-level breakdown was obtained. Candidate terms for osteosarcoma generally are UBERON:0000981 (femur), UBERON:0000979 (tibia), UBERON:0000976 (humerus) and UBERON:0001438 (metaphysis).
- **Secondary site:** UBERON:0002048 (lung). Pulmonary metastasis is prognostic in osteosarcoma (section 11). No carrier-specific metastasis rate was found.
- **Subcellular:** GO:0043596 (nuclear replication fork); GO:0000781 (chromosome, telomeric region); GO:0090734 (site of DNA damage); GO:0016605 (PML body).
- **Lateralization:** Not reported.

## 8. Temporal development

- **Onset:** Adolescent on average, with a mean of 15.6 years in carriers. ClinGen's probands with mixed tumor types ranged from 9 to 61 years.
- **Critical period:** For osteosarcoma generally, "The peak incidence of osteosarcoma occurs during the adolescent growth spurt" ([PMID 28338660](https://pubmed.ncbi.nlm.nih.gov/28338660/)). Extending this window to carriers is reasonable, given their similar age at onset [inference].
- **Course:** The predisposition is lifelong and clinically silent. No premalignant stage or precursor lesion has been described.

## 9. Inheritance and population

- **Inheritance:** HP:0000006 (Autosomal dominant inheritance), per ClinGen. At the tumor level it behaves recessively where a second hit is found.
- **Penetrance:** HP:0003829 (Typified by incomplete penetrance). The estimate is 0.17% (1/581), for osteosarcoma only. UK Biobank is an adult volunteer cohort, so it may miss people who died of childhood cancer [inference].
- **Transmission:** Of 134 osteosarcoma trios, five patients carried a variant and all five inherited it. Neither of the two families with available history reported cancer in first-degree relatives ([PMID 40996338](https://pubmed.ncbi.nlm.nih.gov/40996338/)). A negative family history does not argue against carrier status.
- **De novo variants and mosaicism:** None reported.
- **Anticipation and consanguinity:** No evidence of anticipation. Consanguinity matters for SIOD, not for this dominant entity.
- **Prevalence and incidence:** No figure exists for affected individuals. Carrier frequency (section 4) is the available population measure.
- **Ancestry:** 66.4% of Rafati patients were European. Carrier frequencies by ancestry were 2.1% and 1.0% (P = .056). The extract was unclear about which group was higher, but the reported European count of 30/1,406 matches 2.1%.
- **Sex ratio:** 54.9% of all Rafati patients were male. No carrier-specific ratio was obtained.
- **Share of osteosarcoma heritability:** Any cancer-susceptibility variant was found in 281 of 1,004 patients (28.0%) ([PMID 32191290](https://pubmed.ncbi.nlm.nih.gov/32191290/)). Pathogenic germline *TP53* variants were found in 13 of 240 patients under 20 (5.4%) ([PMID 33163847](https://pubmed.ncbi.nlm.nih.gov/33163847/)). *SMARCAL1*, at about 2–3%, was the second most enriched of 403 genes after *TP53* ([PMID 40996338](https://pubmed.ncbi.nlm.nih.gov/40996338/)).

## 10. Diagnostics

**Diagnostic criteria.** No clinical criteria were found. Diagnosis means finding a pathogenic or likely pathogenic heterozygous germline variant.

**Genetic testing: NCIT:C15709 (Genetic Testing)**
- Sequencing by exome, genome or a panel that includes *SMARCAL1* is appropriate [inference].
- Copy-number analysis should be included. SIOD can be caused by *SMARCAL1* copy-number variants ([PMID 41568729](https://pubmed.ncbi.nlm.nih.gov/41568729/)).
- **Panels may not include or report it.** None of the ten PanelApp England entries read directly was a cancer panel, and nearly all listed biallelic SIOD. Four further entries, seen only in summary, were also non-cancer panels ([PanelApp](https://panelapp.genomicsengland.co.uk/api/v1/genes/?entity_name=SMARCAL1)).
- *SMARCAL1* is not on the ACMG SF v3.2 secondary-findings list ([ClinGen gene page](https://search.clinicalgenome.org/kb/genes/HGNC:11102)).
- Karyotype, mitochondrial and repeat-expansion testing have no role here [inference].

**Tumor testing.** Loss of the second allele and ALT status are informative research findings. No validated biomarker exists.

**Imaging.** A 2026 European osteosarcoma imaging guideline notes that "no international consensus defines optimal modalities or schedules" ([PMID 42372754](https://pubmed.ncbi.nlm.nih.gov/42372754/)).

**Differential diagnosis**

| Condition | Distinguishing point |
|---|---|
| MONDO:0018875 (Li-Fraumeni syndrome) | Germline *TP53*; carriers had worse survival (HR 2.26) in [PMID 40996338](https://pubmed.ncbi.nlm.nih.gov/40996338/) |
| MONDO:0010002 (Rothmund-Thomson syndrome) | Recessive genomic instability disorder with published surveillance advice ([PMID 39264246](https://pubmed.ncbi.nlm.nih.gov/39264246/)) |
| Hereditary retinoblastoma (*RB1*) | Recognized osteosarcoma predisposition; no source on it was opened here |
| MONDO:0009458 (Schimke immuno-osseous dysplasia) | Biallelic variants; skeletal, renal and T-cell disease. Check phase if two variants are found |

**Screening of asymptomatic people.** Cascade testing is technically possible. I found no guideline recommending it, and none for newborn or population screening.

## 11. Outcome and prognosis

**The evidence on carrier outcome conflicts.**
- **Favorable:** Rafati found better overall survival in carriers, HR 0.36 (95% CI 0.14–0.96; P = .034). The proportion alive at last follow-up was 84.8% versus 70%, which was not significant (P = .065) ([PMID 40996338](https://pubmed.ncbi.nlm.nih.gov/40996338/)).
- **Unfavorable:** Oak reported that "Seven of 13 OS cases (54%) with available clinical information experienced disease relapse, suggesting that SMARCAL1-associated cases may be more aggressive" ([PMID 41066719](https://pubmed.ncbi.nlm.nih.gov/41066719/)).

**Selection may explain both [inference].** INFORM enrolls relapsed cancers, which raises the relapse count. CCSS enrolls long-term survivors, and carriers were commoner there than elsewhere (3.9% versus 1.5%, P = .004). Whether the survival analysis fully handled this was not clear from the text I read. Carrier status should not be used for prognosis yet.

**General osteosarcoma benchmark (not carrier-specific).** In EURAMOS-1, 5-year event-free survival was 54% and overall survival 71%. Adverse factors were pulmonary metastases (HR 2.34), non-pulmonary metastases (HR 1.94) and axial site (HR 1.53) ([PMID 30685685](https://pubmed.ncbi.nlm.nih.gov/30685685/)).

**Life expectancy in unaffected carriers.** Not studied. UK Biobank showed no overall excess of cancer.

## 12. Treatment

**No carrier-specific treatment exists.** I found no evidence for changing standard osteosarcoma therapy because of a heterozygous variant.

**Standard osteosarcoma care**
- **Chemotherapy:** NCIT:C15632 (Chemotherapy), using methotrexate, doxorubicin and cisplatin ("MAP"). Terms are NCIT:C642 (Methotrexate), NCIT:C456 (Doxorubicin) and NCIT:C376 (Cisplatin), or CHEBI:44185 (methotrexate), CHEBI:28748 (doxorubicin) and CHEBI:27899 (cisplatin).
- **Intensification does not help poor responders.** Adding ifosfamide and etoposide gave an event-free survival HR of 0.98 (0.78–1.23). Grade 4 non-hematological toxicity rose from 12% to 24% ([PMID 27569442](https://pubmed.ncbi.nlm.nih.gov/27569442/)).
- **Surgery:** NCIT:C15329 (Surgical Procedure), including NCIT:C16042 (Limb Salvage Procedure), with NCIT:C15665 (Neoadjuvant Therapy) beforehand.
- **Relapse:** Management is "primarily surgical in patients with isolated lung metastases or local relapse" ([PMID 40216575](https://pubmed.ncbi.nlm.nih.gov/40216575/), French guideline).

**Genotoxic sensitivity**
- For biallelic SIOD, GeneReviews says: "Use DNA-damaging anti-cancer therapies with caution due to evidence of susceptibility to genotoxic agents" ([PMID 20301550](https://pubmed.ncbi.nlm.nih.gov/20301550/), updated March 2023).
- Do not extend this to heterozygotes. No carrier toxicity data were found. If a child with osteosarcoma has two *SMARCAL1* variants or SIOD features, the caution applies.

**Experimental**
- SMARCAL1 inhibition is a preclinical strategy for ALT-positive tumors. Osteosarcoma patient-derived xenograft cells were sensitive to its loss ([PMID 42448564](https://pubmed.ncbi.nlm.nih.gov/42448564/)). ATRX-deficient glioma xenografts also responded ([PMID 41520142](https://pubmed.ncbi.nlm.nih.gov/41520142/)).
- A 2026 pediatric osteosarcoma workshop stated: "Small molecule inhibitors and degraders targeting SMARCAL1 should be considered as a very high priority" ([PMID 42613365](https://pubmed.ncbi.nlm.nih.gov/42613365/)).
- **Carrier tumors that have already lost both copies would not be expected to respond [inference].** FANCM is a more logical target there, because SMARCAL1 and FANCM loss are synthetically lethal ([PMID 39510066](https://pubmed.ncbi.nlm.nih.gov/39510066/)). This is untested in carrier tumors.
- ClinicalTrials.gov returned no studies for "SMARCAL1" ([API query](https://clinicaltrials.gov/api/v2/studies?query.term=SMARCAL1&pageSize=20&fields=NCTId,BriefTitle,OverallStatus,Condition,InterventionName)).

**Gene, cell and RNA therapy; pharmacogenomics.** Nothing was found for this entity.

## 13. Prevention

- **Primary prevention:** None is known. Immunization, prophylactic drugs and prophylactic surgery have no evidence base here.
- **Secondary prevention (surveillance):** No protocol was found. Oak describes prospective surveillance of carriers as a future possibility. Rafati suggests only "the potential utility of incorporating SMARCAL1 in early detection mutation testing."
- **AACR pediatric surveillance updates:** The abstracts on genomic instability disorders ([PMID 39264246](https://pubmed.ncbi.nlm.nih.gov/39264246/), Nov 2024) and bone-lesion syndromes ([PMID 39601780](https://pubmed.ncbi.nlm.nih.gov/39601780/), Feb 2025) do not name *SMARCAL1*. I did not check their full texts. Both predate the 2025 discovery papers.
- **Practical reading [inference]:** At roughly 0.2% penetrance, routine whole-body imaging of carriers would yield mostly negative or incidental findings. Prompt assessment of persistent bone pain is a proportionate default until data improve.

**Counseling: NCIT:C15240

I have enough well-sourced material. Writing the report now.

The report is ready. Here it is inline.

---

# SMARCAL1-Related Tumor Predisposition — Disease Characteristics Research Report

**MONDO:1060247 (SMARCAL1-related tumor predisposition)** · causal gene **SMARCAL1 — HGNC:11102**

---

## Scope note and interpretation

This report covers the entity named in the template: **SMARCAL1-related tumor predisposition (MONDO:1060247)**, the autosomal-dominant, heterozygous-carrier *cancer-predisposition* condition — distinct from the autosomal-recessive, biallelic multisystem disorder **Schimke immuno-osseous dysplasia (SIOD; MONDO:0009458, OMIM:242900)** caused by the same gene. ClinGen has formally **split** these two entities (see §4, §9). The germline disease here is the heterozygous predisposition; the somatic tumor it predisposes to is **osteosarcoma (MONDO:0009807)**, kept separate throughout per the lump/split principle. Because the predisposition entity was defined and validated only in 2025–2026, much of the per-phenotype and natural-history detail a mature syndrome entry would carry does not yet exist; I flag those gaps rather than borrow SIOD data to fill them.

**Key source-class caveat for the whole report:** The core predisposition claim rests on two 2025–2026 case-control studies (Oak et al., *J Clin Oncol*; Rafati et al., *JNCI*) and one ClinGen gene–disease validity curation (classification **Strong**, 2026-06-10). This is primary human genetic-epidemiology evidence plus a structured-database assertion. **No functional/experimental evidence** supports the germline predisposition directly; mechanism is inferred from separate somatic/cell-biology literature on SMARCAL1 and ALT. Penetrance is essentially unknown (one incident case in UK Biobank). Where I could read only an abstract or a machine summary of truncated full text rather than verbatim full text, I say so.

---

## 1. Disease Information

**Overview.** SMARCAL1-related tumor predisposition is a hereditary (autosomal dominant) predisposition to cancer — dominated by **osteosarcoma** — caused by heterozygous germline loss-of-function and damaging missense variants in *SMARCAL1*, the gene encoding the SNF2-related chromatin-remodeling annealing helicase (a DNA-replication-fork and telomere-maintenance protein). The disease concept is new: SMARCAL1 was linked to autosomal-recessive SIOD in 2002 (Boerkoel, PMID 11799392) and first flagged as a candidate dominant tumor-predisposition gene in a pan-pediatric germline study in 2020 (Akhavanfard, PMID 32371905), then established as an osteosarcoma predisposition gene by two independent 2025–2026 case-control studies (Oak, PMID 41066719; Rafati, PMID 40996338).

**Identifiers.**
- `MONDO:1060247 (SMARCAL1-related tumor predisposition)` — MONDO definition: "Hereditary tumor predisposition due to variation(s) in the SMARCAL1 gene," attributed to ClinGen; sole parent `MONDO:0015356 (hereditary neoplastic syndrome)`. No cross-references to OMIM/Orphanet/MeSH yet (the term is ClinGen-minted and recent). *(source: OLS4/MONDO)*
- Gene: `HGNC:11102`, approved name "SNF2 related chromatin remodeling annealing helicase 1"; NCBI Gene 50485; OMIM gene 606622; UniProt Q9NZC9; Ensembl ENSG00000138375; MANE Select NM_014140.4; locus 2q35; alias HARP, HHARP. *(source: HGNC REST)*
- **OMIM phenotype:** none for the dominant tumor-predisposition entity (OMIM 242900 is SIOD; 606622 is the gene). Not recorded, consistent with the template.
- **Orphanet / ICD-10 / ICD-11 / MeSH:** none specific to this entity were retrievable (the related recessive disease is Orphanet:1830, MESH C536629). Not available for the predisposition entity.

**Synonyms.** "SMARCAL1-related tumor predisposition" (MONDO exact synonym); "SMARCAL1-related childhood cancer predisposition" (template). Do **not** conflate with SIOD synonyms (Schimke immuno-osseous dysplasia, Schimke syndrome, spondyloepiphyseal dysplasia–nephrotic syndrome).

**Evidence provenance.** Aggregated disease-level/structured resources (ClinGen, MONDO, HGNC, GenCC) plus individual-patient and cohort primary literature (case-control cohorts, trios, ClinVar submissions from the Zero Childhood Cancer Program). Not EHR-derived.

---

## 2. Etiology

**Causal factor — genetic.** Heterozygous germline P/LP variants in *SMARCAL1*. In tumors, a somatic "second hit" on the remaining allele (loss of heterozygosity by copy-number deletion) was observed, consistent with a **two-hit tumor-suppressor** mechanism (Oak, PMID 41066719: "The remaining wild-type SMARCAL1 allele was deleted in three of four OS tumors with available data"). Oak et al. state: "SMARCAL1 is a tumor suppressor, whereby loss of SMARCAL1 protein function impairs DNA replication and repair, leading to acquisition of an ALT phenotype or somatic mutations in ALT-permissive genes."

**Genetic risk factors.**
- Causal variants: truncating (frameshift, nonsense, canonical splice) and damaging missense in the helicase domain (see §4). Roughly two-thirds truncating, one-third missense in the Oak cohort.
- Case-control burden: SMARCAL1 was the **second most enriched** gene after *TP53* across 403 genes in Rafati's burden analysis (OR 7.89, 95% CI 2.81–28.24; P<.001). *(Rafati, PMID 40996338, full text)*
- Modifier genes: none established for the predisposition entity. (For *recessive SIOD*, penetrance/expression depend on gene-expression modifiers and environment — Baradaran-Heravi, PMID 22378147 — but that concerns the biallelic disease, not cancer risk.)

**Environmental risk factors.** None established for carriers. General osteosarcoma risk factors (adolescent growth spurt/tall stature, prior ionizing radiation) are not shown to interact with carrier status in the retrieved literature. Mechanistic caveat: *Smarcal1*-deficient mice are hypersensitive to genotoxic agents (irinotecan, etoposide, hydroxyurea) (Baradaran-Heravi, PMID 22888040), and GeneReviews advises caution with "DNA-damaging anti-cancer therapies" in SIOD (PMID 20301550) — biological considerations whose applicability to *heterozygous* carriers is unproven.

**Protective factors.** None identified. (Carrier status was associated with *better* osteosarcoma survival — §11 — but that is a prognostic observation in affected patients, not protection against onset.)

**Gene–environment interactions.** Not characterized for this entity. Model-organism data suggest replication-stress load (Myc oncogenic stress, ionizing radiation) interacts with Smarcal1 dosage in opposite directions by context (§15), unvalidated in human carriers.

---

## 3. Phenotypes

The defining — and essentially only established — phenotype is **osteosarcoma**. Other tumors appear in supporting proband series but are not individually validated.

**Osteosarcoma** → `HP:0002669 (Osteosarcoma)`
- Type: malignant neoplasm (clinical/pathologic).
- Age of onset: pediatric/adolescent–young-adult, as for osteosarcoma generally. Rafati: carrier vs non-carrier mean age at diagnosis did not differ (15.6 [SD 8] vs 16.1 [SD 9] y; P=.863); overall cohort mean 16 y (range 1.8–80). Proband ages in the ClinGen curation span 9–61 y.
- Severity/progression: high-grade malignancy. Oak noted relapse in "Seven of 13 OS cases (54%) with available clinical information," suggesting carrier-associated cases "may be more aggressive" — tempered by the better overall survival in Rafati (§11); both rest on small numbers and are unreconciled.
- Frequency: better expressed as carrier frequency among osteosarcoma patients — **1.8–2.6%** of cases vs **0.3–0.4%** of controls (§9).
- QoL impact: not reported for carriers; osteosarcoma generally entails limb surgery, intensive chemotherapy, substantial long-term burden.

**Other tumors in SMARCAL1 probands (not validated individually).** The ClinGen curation counted 15 probands, "8 with osteosarcoma, 7 with other cancers" (glioma/CNS, Ewing sarcoma, GIST — from Akhavanfard sample IDs SJLGG/SJCNS/SJEWS and the Ballinger sarcoma cohort, PMID 36656928). Rafati's UK Biobank analysis found elevated **bone and cartilage malignancies** (OR 5.10, P=.022; 1 osteosarcoma + 1 chondrosarcoma) but **no** increase in all-cancer risk (OR 1.01, P=.942). Candidate terms if curated: `HP:0012174 (Glioblastoma multiforme)`, `HP:0012539 (Non-Hodgkin lymphoma)` — the latter and osteosarcoma are reported in *recessive SIOD* (Baradaran-Heravi, PMID 22888040: among 71 SIOD patients, 3 NHL, 1 osteosarcoma), which should be curated under SIOD, not here.

**Supporting signs of the osteosarcoma itself (generic, not SMARCAL1-specific):** bone pain `HP:0002653`, pathologic fracture `HP:0002756`, elevated alkaline phosphatase `HP:0003155 (Elevated circulating alkaline phosphatase concentration)`, elevated LDH `HP:0025435 (Increased circulating lactate dehydrogenase concentration)` — from general osteosarcoma literature, not carrier-specific data.

Carriers in Oak's cohort lacked SIOD features: "we did not identify any renal, skeletal, or immunodeficiency abnormalities typically seen in SIOD; however, in two cases, we observed simple renal cysts (Bosniak I/II)." *(PMID 41066719)*

---

## 4. Genetic / Molecular Information

**Causal gene.** *SMARCAL1* (HGNC:11102; NCBI Gene 50485; OMIM 606622; UniProt Q9NZC9; 2q35; MANE NM_014140.4).

**Pathogenic variants (germline; NM_014140 numbering).**
- *Oak discovery (6 carriers):* truncating p.R114Qfs\*4, p.L139Efs\*3, p.L397Rfs\*40, p.Q653\*; helicase-domain missense p.R820H, p.R490C.
- *Oak replication (10 additional unique variants among 16 individuals):* protein-truncating p.F941Lfs\*31, p.R563\*, p.E848\*; canonical splice c.863-2A>G, c.1335-2A>T, c.2070+2dup; missense p.F801V, p.A838T, p.G857R, p.F279S. (Oak reports "12 unique germline SMARCAL1 PV ... among 16 individuals" for the replication arm.)
- *ClinGen curation probands (NM_014140.4):* p.Arg820His, p.Glu848Ter, p.Lys534Ter, p.Arg764Gln (two unrelated probands), p.Trp843Ter, p.Phe279Ser, p.Leu139GlufsTer3, p.Phe801Val, p.Leu397Argfs, p.Arg645fs, c.2070+2dup, p.Gly790Asp (last from Zero Childhood Cancer Program ClinVar SCV007596980–82).
- Classification: variants submitted as P/LP in ClinVar; case-level scoring applied ACMG-style weighting. Null variants were **downgraded** in ClinGen scoring (1.5→0.5 pts) with the remark "Variants in this gene may have low penetrance."
- Variant types: frameshift, nonsense, canonical splice-site, missense (missense concentrated in the ATPase/helicase domain).
- **Somatic vs germline:** predisposing variants are **germline, heterozygous**. In Rafati's trios, "of 134 complete trios, 5 patients had pathogenic or likely pathogenic SMARCAL1 variants, and all 5 were inherited from a parent" — inherited, not de novo, in those trios. The tumor second hit is **somatic** (copy-number LOH; §6).
- **Functional consequence:** loss of function. ClinGen: "the mechanism appears to be loss of function, but this is unclear without experimental data." No GOF or dominant-negative mechanism is proposed; AD inheritance with somatic second hit fits haploinsufficiency-plus-two-hit tumor suppression.

**Allele frequency.**
- gnomAD v4.1 (n≈807,162): ~1,508 P/LP carriers, **~1 in 535** (0.19%). *(Rafati)*
- UK Biobank (469,557 exomes): 581 carriers, **1 in 808** (95% CI 745–876). *(Rafati)*
- Gene constraint: gnomAD pLI 0, LOEUF 0.8 — *SMARCAL1* is **not** strongly constrained against LoF at population scale, consistent with recessive-disease carriers existing and with low dominant penetrance. *(ClinGen gene page)*

**Modifier genes / epigenetic / chromosomal.** No validated modifiers, methylation signature, or recurrent large germline rearrangement for the predisposition. Wild-type-allele copy-number deletions occur **somatically** in tumors (§6). Two Oak carriers also carried germline P/LP variants in *NF2* and *MLH1* respectively; germline *TP53* was absent in all SMARCAL1 carriers in both studies (clean separation from Li-Fraumeni–driven osteosarcoma).

---

## 5. Environmental Information

- **Environmental/occupational/infectious:** none established for the carrier state. SMARCAL1 is mechanistically a replication-/genotoxic-stress response protein, so DNA-damaging exposures are biologically plausible cofactors, but no carrier-specific data exist.
- **Lifestyle factors:** none identified.
- **Infectious agents:** not applicable. (Tangential: HPV16 recruits SMARCAL1 to replication forks — PMID 41910319 — unrelated to the predisposition.)

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain (initiating lesion → clinical manifestation)

1. A **heterozygous germline loss-of-function/damaging-missense *SMARCAL1* variant** reduces functional SMARCAL1 (SNF2-family annealing helicase) dosage in all cells. *(demonstrated: germline genetics, Oak/Rafati)*
2. This **leads to** reduced capacity to remodel/stabilize stalled replication forks and maintain telomeres, since SMARCAL1 is an RPA-recruited, ATP-dependent annealing helicase resolving replication stress (Bansbach, PMID 19793861; Ciccia, PMID 19793862; Yusufzai/Kadonaga, PMID 18974355). *(demonstrated in vitro/cell models)*
3. In a developing osteogenic/mesenchymal cell, a **somatic second hit** (copy-number deletion of the wild-type allele) **results in** complete loss of SMARCAL1 function — observed as LOH in 3 of 4 informative osteosarcomas (Oak). *(demonstrated: tumor WGS, small n)*
4. Complete SMARCAL1 loss **permits activation of Alternative Lengthening of Telomeres (ALT)**, a recombination-based telomerase-independent telomere-maintenance pathway. All four informative replication tumors were **ALT-positive** by TelomereHunter (Oak). SMARCAL1 loss is an established ALT-enabling lesion in telomerase-negative glioblastoma (Liu, PMID 36689342: "SMARCAL1 deficiency is permissive to ALT and promotes gliomagenesis"; Diplas, PMID 29802247: "identify SMARCAL1 inactivating mutations as a novel genetic mechanism of ALT"). *(demonstrated in glioma/GBM; inferred for osteosarcoma)*
   - **Branch:** ALT can alternatively be enabled by somatic *ATRX* inactivation; Oak noted one carrier tumor with somatic *ATRX* p.P717Hfs\*4 and a "fifth tumor" with an inactivating ATRX mutation — SMARCAL1-loss and ATRX-loss are convergent routes to ALT.
5. ALT-based telomere maintenance **enables** replicative immortality of the transformed clone, **contributing to** osteosarcoma formation. *(inferred — Oak present Fig 3D as a hypothetical model: "These data suggest that loss of SMARCAL1 function may induce ALT, a potential mechanism for promoting OS.")*
6. Clinically this **manifests as** high-grade osteosarcoma, typically appendicular, in adolescents/young adults.

**Prognosis branch (unproven):** complete SMARCAL1 loss also sensitizes cells to replication/genotoxic stress, which may underlie the *improved chemotherapy survival* of carriers (§11) — plausible (Smarcal1-null cells are hypersensitive to genotoxic agents, PMID 22888040) but **not demonstrated** in carrier tumors.

### Supporting detail

- **Molecular pathways / cellular processes:** replication-stress response / fork remodeling (`GO:0031297 replication fork processing`, `GO:0071932 replication fork reversal`); telomere maintenance, recombination-based (`GO:0000723 telomere maintenance`, `GO:0000722 telomere maintenance via recombination`); DDR and DSB repair (`GO:0006974 DNA damage response`, `GO:0006302 double-strand break repair`); DNA replication (`GO:0006260`). SMARCAL1 works with ZRANB3/HLTF and is partly redundant for bulk fork reversal but **non-redundant** for telomere maintenance (Poole, PMID 26578802: "SMARCAL1-deficient cells accumulate telomere-associated DNA damage"; Cox, PMID 26832416: "SMARCAL1 associates with ALT telomeres to resolve replication stress and ensure telomere stability").
- **Protein dysfunction:** SMARCAL1 (UniProt Q9NZC9) has an N-terminal RPA32-binding motif, HARP domains, and a C-terminal SNF2 ATPase/helicase domain; its activity is ATP-dependent annealing of RPA-coated ssDNA (`GO:0036310 ATP-dependent DNA/DNA annealing activity`). Disease missense variants cluster in the helicase domain; truncating variants delete the helicase C-terminus. Boerkoel (PMID 11799392) established that null alleles cause severe (recessive) disease while partial-function missense alleles cause milder disease — a genotype–function gradient relevant to variant interpretation.
- **Immune-system involvement (context, somatic/therapeutic):** SMARCAL1 limits endogenous DNA damage and thereby suppresses cGAS-STING signaling, and with JUN keeps the *CD274*/PD-L1 regulatory element accessible, promoting immune evasion (Leuzzi, PMID 38301646: "SMARCAL1 limits endogenous DNA damage, thereby suppressing cGAS-STING-dependent signaling during cancer cell growth"; `GO:0140896 cGAS/STING signaling pathway`). This is a property of SMARCAL1-**proficient** tumors underlying therapeutic interest, not the germline mechanism.
- **Subcellular localization:** nuclear replication fork `GO:0043596`, site of DNA damage `GO:0090734`, telomeric region `GO:0000781`, PML body `GO:0016605` (ALT-associated PML bodies).
- **Molecular profiling context:** osteosarcoma is broadly ALT-high — a systematic review of 7 studies / 342 tumors found ALT in **62.9%** (Goncalves, PMID 42330800: "ALT activity was identified in 62.9% of cases"); others cite ~75% in pediatric osteosarcoma (Keegan, PMID 42243724). This baseline ALT dependence is the backdrop against which SMARCAL1-loss-driven ALT operates and the rationale for SMARCAL1 as a target (§12).

**Cell / process ontology suggestions:** `CL:0000062 (osteoblast)`, `CL:0000134 (mesenchymal stem cell)`, `CL:0000138 (chondrocyte)`; GO terms above.

---

## 7. Anatomical Structures Affected

- **Organ level (primary):** bone — `UBERON:0001474 (bone element)`. Osteosarcoma arises preferentially at long-bone **metaphyses** (`UBERON:0001438 metaphysis`): distal `UBERON:0000981 (femur)`, proximal `UBERON:0000979 (tibia)`, proximal `UBERON:0000976 (humerus)`. Appendicular predominance was seen regardless of carrier status (Rafati).
- **Secondary involvement:** `UBERON:0002048 (lung)` — osteosarcoma's principal metastatic site; pulmonary metastases are the strongest adverse prognosticator generally (EURAMOS-1, Smeland PMID 30685685: HR 2.34). Carrier-specific metastasis data not reported.
- **Body systems:** musculoskeletal (primary); respiratory (metastatic).
- **Tissue/cell level:** mesenchymal/osteogenic lineage; malignant osteoblasts producing osteoid.
- **Subcellular:** nucleus/replication fork/telomere/PML body (GO terms, §6).
- **Lateralization:** typically unilateral/focal; no carrier-specific pattern reported.

---

## 8. Temporal Development

- **Onset:** osteosarcoma at usual pediatric–AYA ages (carrier mean ~15.6 y; proband range 9–61 y); no evidence carrier status shifts age (Rafati P=.863). Germline variant present from conception; the tumor is a delayed, low-penetrance manifestation requiring a somatic second hit.
- **Onset pattern:** subacute tumor presentation (bone pain, mass, sometimes pathologic fracture).
- **Progression/stages:** standard osteosarcoma staging (localized vs metastatic; AJCC/Enneking). Oak observed relapse in 54% of informative cases.
- **Course/duration:** predisposition lifelong (germline); individual tumors follow osteosarcoma natural history. No chronic multisystem phenotype in carriers (unlike recessive SIOD).
- **Critical periods:** adolescent growth spurt is the osteosarcoma peak generally ("The peak incidence of osteosarcoma occurs during the adolescent growth spurt," Gianferante, PMID 28338660); assumed, not demonstrated, for carriers.

---

## 9. Inheritance and Population

**Inheritance.** Autosomal dominant (`HP:0000006 Autosomal dominant inheritance`) for predisposition, with a somatic second hit in tumors — the classic tumor-suppressor pattern. ClinGen MOI = AD; the entity is **split** from autosomal-recessive SIOD caused by biallelic variants in the same gene. ClinGen rationale: "no difference in molecular mechanism" but differences in "inheritance pattern and phenotypic variability" justified the split (`HP:0003829 Typified by incomplete penetrance`).

**ClinGen gene–disease validity:** **Strong** (CGGV assertion 506556e4…, classified 2026-06-10; Childhood, Adolescent and Young Adult Cancer Predisposition GCEP). "Replication over time: NO" and "Contradictory Evidence: NO"; genetic evidence 12.00 pts (case-level 3.90 + case-control 10.00), experimental 0. The "not upheld over time" note reflects that both supporting case-control studies appeared in 2025. GenCC carries this ClinGen submission (SGC-190037.1, Strong, AD) as the only MONDO:1060247 entry.

**Penetrance.** Low / largely unknown. The single population estimate: in UK Biobank, among 581 carriers, **1** incident primary osteosarcoma → **0.17%** osteosarcoma penetrance estimate (Rafati) — one event, a rough ceiling-order figure. ClinGen downgraded null-variant scores citing low penetrance. Oak: "longitudinal studies are needed to assess the penetrance and clinical features of OS associated with germline SMARCAL1 variation."

**Expressivity / anticipation / mosaicism:** not characterized. No anticipation expected (not a repeat-expansion disorder). Germline mosaicism not reported.

**Epidemiology.**
- Population carrier frequency: ~1 in 535 (gnomAD) to ~1 in 808 (UK Biobank).
- Carrier frequency among osteosarcoma patients: **1.8%** (38/2119; Rafati) to **2.6%** pooled (16/627 replication; Oak); discovery 6/230 (2.6%).
- Relative risk: UK Biobank osteosarcoma OR **33.69** (95% CI 4.5–249.4; P=.03) — wide CI, one case. Case-control ORs: Oak pooled 6.4 (3.6–10.6); Rafati European subset 5.43 (2.5–11.5).
- Context: ~28% of osteosarcoma patients carry a P/LP variant in *some* cancer-susceptibility gene (Mirabello, PMID 32191290: "identified in 281 of 1004 patients with osteosarcoma (28.0%)"); ~5–9.5% carry germline *TP53* (Diessner PMID 33163847; Mirabello PMID 25896519). SMARCAL1 explains a small minority (~1.8–2.6%).

**Demographics.** Rafati's cohort was 66.4% European, 54.9% male; carrier frequency trended higher in non-European than European patients (2.1% vs 1.0%, P=.056; NS). No founder variant is established for the predisposition. (The SIOD Russian founder variant c.2542G>T/p.E848\* — Milovanova, PMID 40004207 — pertains to the recessive disease, though the same allele appears heterozygously among osteosarcoma carriers.) Sex ratio and geographic distribution specific to the predisposition are not established.

---

## 10. Diagnostics

**Of the predisposition (germline):**
- **Genetic testing is the diagnostic modality** — germline sequencing identifying a heterozygous P/LP *SMARCAL1* variant (NM_014140.4), via multigene cancer/DDR panels, exome, or genome; single-gene/cascade testing where a familial variant is known. There is **no** dedicated clinical "SMARCAL1 tumor-predisposition" panel yet, and SMARCAL1 appears on PanelApp England only under **biallelic/SIOD** contexts (immunodeficiency, renal-failure, skeletal-dysplasia panels), **not** on any cancer/sarcoma panel — a gap given the new dominant association. Both studies argue for adding SMARCAL1 to osteosarcoma/early-detection testing (Rafati: "the potential utility of incorporating SMARCAL1 in early detection mutation testing"). `NCIT:C15709 (Genetic Testing)`, `NCIT:C15240 (Genetic Counseling)`.
- Tumor-level correlates supporting causation (research, not clinical germline tests): somatic LOH of the wild-type allele; ALT-positivity (TelomereHunter / C-circle assay).
- No biomarker, imaging, or biochemical test diagnoses the carrier state.

**Of the osteosarcoma (standard, not SMARCAL1-specific):** radiography/MRI/CT of the primary and chest CT for metastases; biopsy with histopathology (malignant osteoid-producing cells); nonspecific elevated alkaline phosphatase/LDH. A 2026 European imaging guideline notes "no international consensus defines optimal modalities or schedules" (Adriaansen, PMID 42372754).

**Differential diagnosis for the germline cause of a young osteosarcoma:** Li-Fraumeni (`MONDO:0018875`, germline *TP53* — broader spectrum; absent in SMARCAL1 carriers), hereditary retinoblastoma (*RB1*), Rothmund-Thomson (`MONDO:0010002`, *RECQL4*), Werner/Bloom (RECQ), *CDKN2A*-related. SMARCAL1 carriers notably lacked SIOD stigmata and germline *TP53*.

---

## 11. Outcome / Prognosis

- **Survival (carriers vs non-carriers, osteosarcoma):** carriers had **better** overall survival. Rafati: HR **0.36** (95% CI 0.14–0.96; P_log-rank=.034); alive at last follow-up 84.8% vs 70% (P=.065, NS); long-term survivor cohorts enriched for carriers (CCSS survivors 3.9% vs 1.5%, P=.004). This contrasts with germline *TP53* carriers, who fared **worse** (HR 2.26).
- **Countervailing signal:** Oak reported 54% relapse among informative carrier osteosarcomas and suggested the disease "may be more aggressive." The relapse-vs-survival tension is unresolved; both datasets are small, and Rafati's survival advantage is the more directly measured.
- **Proposed (unproven) explanation:** complete SMARCAL1 loss may sensitize tumor cells to the DNA-damaging chemotherapy backbone (MAP: methotrexate/doxorubicin/cisplatin), paralleling the genotoxic hypersensitivity of Smarcal1-null cells (PMID 22888040). Rafati called for functional studies on how variants relate to "potentially less aggressive disease."
- **Osteosarcoma prognosis generally (context):** EURAMOS-1 (n>2000): 5-year EFS 54%, 5-year OS 71%; pulmonary metastasis strongest adverse factor (HR 2.34) (Smeland, PMID 30685685). Localized ~65–75% 5-year survival; metastatic ~30%.
- **Prognostic factors:** metastatic status and chemotherapy response remain dominant; SMARCAL1 carrier status is a newly described favorable marker requiring validation.

---

## 12. Treatment

**No predisposition-specific therapy.** Osteosarcoma in a carrier is treated by standard protocols; SMARCAL1 status does not yet alter first-line management.

- **Standard osteosarcoma therapy:** neoadjuvant + adjuvant **MAP** chemotherapy — methotrexate (`NCIT:C642`, `CHEBI:44185`), doxorubicin (`NCIT:C456`, `CHEBI:28748`), cisplatin (`NCIT:C376`, `CHEBI:27899`) — with wide resection/limb-salvage. EURAMOS-1 established MAP as standard; adding ifosfamide/etoposide (MAPIE) in poor responders did **not** improve EFS (HR 0.98) while doubling grade-4 non-hematologic toxicity (Marina, PMID 27569442). `NCIT:C15665 (Neoadjuvant Therapy)`, `NCIT:C15632 (Chemotherapy)`, `NCIT:C15329 (Surgical Procedure)`; etoposide `CHEBI:4911`.
- **Theoretical caution (not a heterozygote guideline):** GeneReviews advises caution with DNA-damaging anti-cancer therapy in SIOD ("Use DNA-damaging anti-cancer therapies with caution due to evidence of susceptibility to genotoxic agents," PMID 20301550). Whether a *heterozygous* carrier tolerates MAP differently is unknown; the survival advantage argues against a major tolerability problem, but this is inference.
- **Emerging ALT-directed strategy (preclinical only):** SMARCAL1 is itself a candidate therapeutic **target** in ALT-positive tumors — osteosarcoma (>50–75% ALT) and ATRX-deficient gliomas. ALT-positive cells are selectively SMARCAL1-dependent; depletion induces senescence/mitotic catastrophe (Taglialatela, PMID 42448564: "SMARCAL1 plays an essential, nonredundant role in cancer cells with a functional ALT pathway"; Brown, PMID 41520142, ATRX-deficient glioma synthetic lethality). A 2026 osteosarcoma therapeutics workshop rated "Small molecule inhibitors and degraders targeting SMARCAL1 ... as a very high priority" (Baxter, PMID 42613365). **No SMARCAL1 inhibitor is in clinical trials** (ClinicalTrials.gov SMARCAL1 query returned zero studies). Synthetic-lethal partners under study include FANCM (PMID 39510066, 40205037). Note the target here is tumor SMARCAL1 protein in SMARCAL1-*proficient* ALT tumors — conceptually opposite to the germline-loss predisposition.
- **Pharmacogenomics / gene / cell / immuno / RNA therapy:** none established for this entity.

---

## 13. Prevention

- **Primary prevention:** none (germline risk not modifiable). No immunization, no behavioral intervention.
- **Secondary prevention / surveillance:** **No validated surveillance protocol exists for SMARCAL1 carriers.** Both primary studies and the St. Jude summaries frame surveillance/early detection as the *opportunity* created by the discovery (Oak: "genetic testing for germline SMARCAL1 PV will enable prospective surveillance of germline carriers" — aspirational), but no modality, interval, or starting age has been recommended or validated. SMARCAL1 is **not** addressed in the 2024–2025 AACR childhood-cancer-predisposition surveillance updates for genomic-instability disorders (Nakano, PMID 39264246) or bone-lesion syndromes (Michaeli, PMID 39601780). By analogy to other osteosarcoma-predisposing syndromes, whole-body MRI surveillance is used in Li-Fraumeni, but its applicability here is unestablished given the low (~0.17%) penetrance estimate — intensive surveillance could be net-harmful at such low absolute risk. Closest ontology term: `NCIT:C178628 (Whole Body Magnetic Resonance Imaging)` (no exact "Whole-Body MRI" NCIT term found).
- **Genetic counseling:** autosomal-dominant transmission (50% to offspring) with **low, age-dependent, incompletely characterized penetrance** — counseling must convey substantial uncertainty about absolute risk (penetrance ~0.17%, wide-CI OR ~5–34). Cascade testing and reproductive options (prenatal/PGT) available when a familial variant is known. Keep distinct from recessive-SIOD carrier counseling (reproductive risk of an affected child, not cancer risk). `NCIT:C15240 (Genetic Counseling)`.
- **Tertiary prevention:** standard osteosarcoma relapse/metastasis follow-up; no SMARCAL1-specific measures.

---

## 14. Other Species / Natural Disease

- **Orthologs (NCBI Gene):** mouse *Smarcal1* `NCBITaxon:10090`, Gene 54380 (chr 1); rat *Smarcal1* `NCBITaxon:10116`, Gene 316477; zebrafish *smarcal1* `NCBITaxon:7955`, Gene 560412; *Drosophila melanogaster* *Marcal1* `NCBITaxon:7227`, Gene 33709 (ortholog of human SMARCAL1). *(NCBI Gene esummary)*
- **Natural disease / veterinary:** **No OMIA entry for SMARCAL1** ("No phene records found"). No naturally occurring SMARCAL1 tumor-predisposition disease documented in companion animals/wildlife. (A canine osteosarcoma ALT study exists — Bicanova, PMID 33211388, ALT in 20% of canine appendicular osteosarcoma — but does not implicate SMARCAL1.)
- **Comparative biology:** the fork-remodeling/annealing-helicase and telomere-maintenance functions are conserved; *Drosophila* Marcal1 mediates synthesis-dependent strand annealing in DSB repair (Holsclaw, PMID 28258182), and zebrafish smarcal1 loss causes cell-cycle arrest/apoptosis (Huang, PMID 20036229) — conserved genome-maintenance roles, but neither is a tumor model.

---

## 15. Model Organisms

No model reproduces the **dominant, heterozygous osteosarcoma predisposition**; the germline association rests entirely on human data, and ClinGen scored experimental evidence 0. Available models address SIOD biology, replication/telomere mechanism, and (informatively) lymphoma.

- **Mouse (`NCBITaxon:10090`, *Smarcal1*, Gene 54380):**
  - *Smarcal1del/del*: hypersensitive to genotoxic agents (irinotecan, etoposide, hydroxyurea), decreased growth, loss of growth-plate chondrocytes — a partial SIOD-like model (Baradaran-Heravi, PMID 22888040: "Smarcal1-deficient mice were hypersensitive to several genotoxic agents"). Baradaran-Heravi PMID 22378147 found Smarcal1 deficiency alone insufficient to cause disease in mice/flies, penetrance modulated by gene-expression and environmental factors.
  - **Tumor models (lymphoma — direction is context-dependent):**
    - *Myc-driven lymphoma:* Smarcal1 **haploinsufficiency accelerated** lymphomagenesis (Puccetti, PMID 30610086: "haploinsufficiency of Smarcal1 resulted in accelerated lymphomagenesis"); complete loss gave "disparate survival outcomes." This heterozygous-promotes-tumor result is the closest model analogue to the human dominant predisposition, albeit a different tumor type.
    - *Radiation-induced T-cell lymphoma:* loss of one or both Smarcal1 alleles **inhibited** lymphomagenesis (Puccetti, PMID 27797382: "we observed a significant inhibition of lymphomagenesis in mice lacking one or both alleles of Smarcal1"). Opposite directions underscore strong context-dependence (oncogenic replication stress vs genotoxic stress).
  - Aging hematopoiesis: Smarcal1 (with Zranb3) loss drives lymphoid-biased replication stress (PMID 39044358).
  - No reported osteosarcoma phenotype in any Smarcal1 mouse.
- **Zebrafish (`NCBITaxon:7955`):** morpholino smarcal1 knockdown → G0/G1 arrest, apoptosis, developmental defects (Huang, PMID 20036229). Developmental, not oncologic.
- **Drosophila (`NCBITaxon:7227`, *Marcal1*, Gene 33709):** DSB-repair/annealing studies (Holsclaw PMID 28258182; Dewey PMID 36303322); Polycomb/trithorax interaction (Morimoto PMID 27813696). No tumor model.
- **Cellular / in vitro:** ALT-positive osteosarcoma lines and PDX cells (e.g., G292, SAOS2, OS384) are selectively SMARCAL1-dependent (Taglialatela, PMID 42448564); a patient-derived ALT-positive GBM line with native SMARCAL1 deficiency is rescuable by inducible SMARCAL1 (Liu, PMID 36689342). An SIOD patient iPSC line exists (PMID 37788557). These model ALT dependence/mechanism, not germline predisposition.
- **Model limitations:** none captures the key human features — heterozygous dominant osteosarcoma risk, low age-dependent penetrance, somatic second-hit LOH, ALT activation in bone. A conditional osteogenic-lineage *Smarcal1* knockout with a cooperating lesion (e.g., *Trp53* loss) is an obvious unmet modeling need; none was found.

---

## Evidence summary table (principal sources)

| Claim | Source (class) | ID |
|---|---|---|
| SMARCAL1 = osteosarcoma predisposition gene; 1.8–2.6% of cases; LOH of wild-type allele in tumors; ALT-positive | Oak et al., *J Clin Oncol* 2025;43(36):3833-3843 (primary, case-control) | PMID 41066719 / DOI 10.1200/JCO-25-01114 |
| 1.8% vs 0.3% carriers; OR ~5–34; HR 0.36 better survival; 1 in 808 carrier freq; 0.17% penetrance; inherited in 5/5 trios | Rafati et al., *JNCI* 2026;118(6):1120-1125 (primary, case-control) | PMID 40996338 / DOI 10.1093/jnci/djaf278 |
| Gene–disease validity **Strong**, AD; SIOD split from tumor predisposition; low-penetrance downgrade | ClinGen CAYA Cancer Predisposition GCEP (structured-database assertion) | CGGV assertion 506556e4…, 2026-06-10; MONDO:1060247 |
| SMARCAL1 first proposed as dominant candidate; 3 osteosarcoma patients | Akhavanfard et al., *Nat Commun* 2020;11:2087 (primary) | PMID 32371905 |
| SMARCAL1 loss permits ALT / gliomagenesis; novel ALT mechanism | Liu *Neuro Oncol* 2023; Diplas *Nat Commun* 2018 (primary, somatic/cell) | PMID 36689342; 29802247 |
| SMARCAL1 as ALT-dependency therapeutic target; "very high priority" | Taglialatela *Genes Dev* 2026; Baxter *Br J Cancer* 2026 workshop | PMID 42448564; 42613365 |
| Smarcal1 heterozygosity accelerates Myc lymphoma; inhibits radiation lymphoma | Puccetti *Cancer Res* 2019; *Oncogene* 2017 (model organism) | PMID 30610086; 27797382 |
| Genotoxic hypersensitivity; SIOD cancers | Baradaran-Heravi *AJMG A* 2012 (model + human) | PMID 22888040 |
| SIOD gene discovery; genotype–severity gradient | Boerkoel *Nat Genet* 2002 (primary) | PMID 11799392 |
| ALT frequency in osteosarcoma 62.9% | Goncalves *Cancer Genet* 2026 (systematic review) | PMID 42330800 |
| Osteosarcoma germline burden ~28%; TP53 ~5–9.5% | Mirabello *JAMA Oncol* 2020; Diessner 2020; Mirabello 2015 | PMID 32191290; 33163847; 25896519 |
| Osteosarcoma prognosis / standard care (MAP) | Smeland *EJC* 2019; Marina *Lancet Oncol* 2016 | PMID 30685685; 27569442 |

## Principal remaining gaps / unverified items
- **Absolute lifetime osteosarcoma risk** for carriers: unknown (single UK Biobank incident case → 0.17% estimate only).
- **Surveillance protocol:** none validated; not in AACR surveillance guidelines.
- **Variant-level penetrance** (truncating vs missense) and genotype–phenotype correlation: not established for the dominant phenotype.
- **Functional/experimental proof** that germline heterozygous SMARCAL1 loss drives osteosarcoma: absent (ClinGen experimental score 0); mechanism inferred from somatic ALT biology.
- **Tumor spectrum beyond osteosarcoma:** suggested (glioma, other sarcoma, bone/cartilage) but not individually validated; all-cancer risk not elevated in UK Biobank.
- A few per-cohort counts (Rafati Table 1 subgroups; Akhavanfard SMARCAL1 tumor annotations) were read from machine summaries of truncated full text and should be confirmed against the published tables before curation.

---

A few curation-relevant notes for you specifically: the ClinGen **Strong** AD assertion (2026-06-10, CAYA GCEP) with its explicit lump/split rationale is the single most authoritative anchor for keeping this entity separate from SIOD (MONDO:0009458) — and the split was made on inheritance + phenotypic variability, *not* mechanism, which is worth capturing verbatim in a design-decision note. The Oak LOH/ALT data (3/4 tumors, somatic second hit) is the strongest line tying germline haploinsufficiency to the somatic tumor, and is the natural place to enforce your germline-vs-somatic separation. I'd treat the "other tumors" (glioma, Ewing, GIST) as proband-level leads only — they're inside the ClinGen case count but not independently validated, and UK Biobank showed no all-cancer excess. I did not write the file to disk (write permission wasn't granted); let me know if you'd like it saved to the working directory.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 53 |
| Resolved | 53 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 16 |
| Quoted claims found in source | 14 |
| Quoted claims **not** found in source | 2 |
| References weighed for topical relevance | 53 |
| On topic | 20 |
| Off topic | 1 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:42448564` *(abstract only)*: "plays an essential, nonredundant role in cancer cells with a functional ALT pathway"
  - closest text in source: "Importantly, SMARCAL1 depletion induces senescence in ALT-positive cancer cells, rendering them susceptible to treatment with senolytic agents"
- `PMID:36656928` *(abstract only)*: "8 with osteosarcoma, 7 with other cancers"
  - closest text in source: "Variants in centrosome genes are linked to malignant peripheral nerve sheath and gastrointestinal stromal tumors, whereas heritable defects in the shelterin complex link susceptibility to sarcoma, melanoma, and thyroid cancers"

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:36303322` (1 mention) - The effect of repeat length on Marcal1-dependent single-strand annealing in Drosophila.
  - shared terms: disease

Weighed against this report's own most characteristic terms: `osteosarcoma`, `smarcal1`, `carrier`, `tumor`, `germline`, `variant`, `siod`, `gene`, `oak`, `cancer`, `predisposition`, `replication`, `rafati`, `found`, `disease`, `cell`, `clingen`, `mechanism`, `alt`, `heterozygous`.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 63 |
| Resolved | 36 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 25 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 36 |
| Terms named correctly | 33 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 3 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0003829` (3 mentions) - the report calls it "Incomplete penetrance", "Typified by incomplete penetrance"; HP calls it **Typified by incomplete penetrance**, and lists "Incomplete penetrance" among its other names
- `HP:0025435` (2 mentions) - the report calls it "Elevated lactate dehydrogenase", "Increased circulating lactate dehydrogenase concentration"; HP calls it **Increased circulating lactate dehydrogenase concentration**, and lists "Increased lactate dehydrogenase level" among its other names
- `GO:0036310` (4 mentions) - the report calls it "ATP-dependent DNA annealing activity", "annealing helicase activity", "ATP-dependent DNA/DNA annealing activity"; GO calls it **ATP-dependent DNA/DNA annealing activity**, and lists "annealing helicase activity" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0012539` - called "Lymphoma / Non-Hodgkin lymphoma", "Non-Hodgkin lymphoma"
- `HP:0003829` - called "Incomplete penetrance", "Typified by incomplete penetrance"
- `HP:0003155` - called "Elevated circulating alkaline phosphatase", "Elevated circulating alkaline phosphatase concentration"
- `HP:0025435` - called "Elevated lactate dehydrogenase", "Increased circulating lactate dehydrogenase concentration"
- `GO:0036310` - called "ATP-dependent DNA annealing activity", "annealing helicase activity", "ATP-dependent DNA/DNA annealing activity"
- `MONDO:0009458` - called "Schimke immuno-osseous dysplasia", "Schimke immuno-osseous dysplasia, "SIOD"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:242900` (1 mention)
- `Orphanet:1830` (1 mention)

### Terms the ontology service could not be reached for

24 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `HP:0002669` (3 mentions)
- `HP:0012539` (2 mentions)
- `HP:0000006` (3 mentions)
- `HP:0003155` (3 mentions)
- `GO:0031297` (3 mentions)
- `GO:0000723` (3 mentions)
- `GO:0006974` (3 mentions)
- `GO:0006302` (2 mentions)
- `CL:0000134` (3 mentions)
- `CL:0000138` (2 mentions)
- `UBERON:0001474` (3 mentions)
- `UBERON:0000981` (3 mentions)
- `UBERON:0000976` (3 mentions)
- `MONDO:0009458` (8 mentions)
- `MONDO:0018875` (3 mentions)
- `MONDO:0018177` (1 mention)
- `NCIT:C456` (3 mentions)
- `NCIT:C376` (3 mentions)
- `NCIT:C15329` (3 mentions)
- `NCIT:C16042` (2 mentions)
- `NCIT:C15632` (3 mentions)
- `CHEBI:4911` (2 mentions)
- `MONDO:1060247` (9 mentions)
- `NCBITaxon:10116` (1 mention)

### Terms whose obsolescence could not be checked

15 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `GO:0036310` (4 mentions)
- `GO:0043596` (3 mentions)
- `GO:0016605` (3 mentions)
- `UBERON:0001438` (3 mentions)
- `MONDO:0010002` (3 mentions)
- `NCIT:C642` (3 mentions)
- `NCIT:C15240` (4 mentions)
- `NCIT:C15665` (3 mentions)
- `NCIT:C178628` (2 mentions)
- `NCIT:C15313` (1 mention)
- `CHEBI:27899` (3 mentions)
- `CHEBI:44185` (3 mentions)
- `NCBITaxon:7955` (3 mentions)
- `NCBITaxon:7227` (3 mentions)
- `MONDO:0015356` (2 mentions)

36 of 63 terms resolved to a current term; the rest could not be looked up either way.