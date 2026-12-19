---
provider: claude_code
model: claude-fable-5-2, claude-haiku-5-5
cached: false
start_time: '2026-12-10T19:08:45.027434'
end_time: '2026-12-10T19:18:27.527519'
duration_seconds: 582.5
template_file: templates/disease_pathophysiology_research.md
template_sha: f452f0a9c7e3536175154b9683c45663f686f283
template_variables:
  disease_name: Mandibuloacral Dysplasia Type A
  mondo_id: MONDO:0009557
  category: Mendelian
  causal_genes: LMNA
  omim_id: OMIM:248370
  synonyms: MADA; MAD-A; LMNA-related mandibuloacral dysplasia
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
  - claude-fable-5-2
  - claude-haiku-5-5
  web_search_requests: 17
  num_turns: 30
  total_cost_usd: 3.467319385
  session_id: 55871571-4c6d-43ab-bcca-25b6160d5623
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 247
  retrieval_calls: 245
  assistant_text_blocks: 6
citation_count: 22
reference_validation:
  total_references: 65
  verified: 65
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 24
  quotes_valid: 24
  relevance_assessed: 65
  on_topic: 56
  validator_version: 0.8.0
term_validation:
  total_terms: 145
  verified: 136
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 127
  labels_matching: 102
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: NCIT:C16164
    reported_labels:
    - Dietary Modification (low fat diet)
    ontology_label: Low Fat, High Fiber Diet
  labels_variant: 24
  not_configured: 8
  not_configured_terms:
  - EXT_ID:34680903
  - ORPHA:90153
  - ORPHA:2457
  - DOID:0081128
  - OMIM:248370
  - OMIA:002796
  - OMIA:001213
  - MGI:96794
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Mandibuloacral Dysplasia Type A
- **MONDO ID:** MONDO:0009557 (if available)
- **Causal gene(s):** LMNA
- **OMIM:** OMIM:248370
- **Synonyms:** MADA; MAD-A; LMNA-related mandibuloacral dysplasia
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Mandibuloacral Dysplasia Type A** covering all of the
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

All requested concepts were queried against the OLS4 search API (about 150 requests, each `https://www.ebi.ac.uk/ols4/api/search?q=...&ontology=...&exact=false&rows=5&fieldList=obo_id,label`, with `exact=true` for a few checks). Labels are shown exactly as the API returned them. Rows marked "closest" have no label that matches the requested concept exactly, so check them before use.

**HP**

| concept | obo_id | exact label |
|---|---|---|
| Mandibular hypoplasia / Micrognathia | HP:0000347 | Micrognathia |
| Hypoplasia of the clavicle | HP:0000894 | Short clavicles (closest; no exact match) |
| Acroosteolysis | HP:0001870 | Acroosteolysis of distal phalanges (feet) (partial) |
| Osteolysis of distal phalanges | HP:0009839 | Osteolytic defects of the distal phalanges of the hand (closest) |
| Lipodystrophy | HP:0009125 | Lipodystrophy |
| Partial lipodystrophy | not found | not found |
| Loss of subcutaneous adipose tissue in limbs | HP:0003635 | Loss of subcutaneous adipose tissue in limbs |
| Increased truncal adipose tissue | HP:0009003 | Increased subcutaneous truncal adipose tissue |
| Increased facial adipose tissue | HP:0000287 | Increased facial adipose tissue |
| Insulin resistance | HP:0000855 | Insulin resistance |
| Diabetes mellitus | HP:0000819 | Diabetes mellitus |
| Hyperinsulinemia | HP:0000842 | Hyperinsulinemia |
| Hypertriglyceridemia | HP:0002155 | Hypertriglyceridemia |
| Decreased HDL cholesterol | HP:0003233 | Decreased circulating HDL-C concentration (closest) |
| Mottled pigmentation | HP:0001070 | Mottled pigmentation |
| Hyperpigmentation of the skin | HP:0000953 | Hyperpigmentation of the skin |
| Atrophic skin | HP:0004334 | Dermal atrophy (closest; no exact match) |
| Thin skin | HP:0000963 | Thin skin |
| Alopecia | HP:0001596 | Alopecia |
| Sparse hair | HP:0008070 | Sparse hair |
| Flexion contracture | HP:0001371 | Flexion contracture |
| Joint contracture | HP:0034392 | Joint contracture |
| Joint stiffness | HP:0001387 | Joint stiffness |
| Short stature | HP:0004322 | Short stature |
| Delayed closure of cranial sutures | HP:0000270 | Delayed cranial suture closure (closest) |
| Wide cranial sutures | HP:0010537 | Wide cranial sutures |
| Wormian bones | HP:0002645 | Wormian bones |
| Dental crowding | HP:0000678 | Dental crowding |
| Bird-like facies | HP:0000320 | Bird-like facies |
| Beaked nose / Convex nasal ridge | HP:0000444 | Convex nasal ridge |
| Prominent eyes / Proptosis | HP:0000520 | Proptosis |
| Premature loss of teeth | HP:0006323 | Premature loss of primary teeth (closest; no exact match) |
| Osteoporosis | HP:0000939 | Osteoporosis |
| Hepatic steatosis | HP:0001397 | Hepatic steatosis |
| Acanthosis nigricans | HP:0000956 | Acanthosis nigricans |
| Hypogonadism | HP:0000135 | Hypogonadism |
| Delayed puberty | HP:0000823 | Delayed puberty |
| Progeroid facial appearance | HP:0005328 | Progeroid facial appearance |
| Premature graying of hair | HP:0002216 | Premature graying of hair |
| Cardiac valve calcification | HP:0005146 | Cardiac valve calcification |
| Short distal phalanx of finger | HP:0009882 | Short distal phalanx of finger |
| Bulbous finger tips / Nail dysplasia | HP:0002164 | Nail dysplasia (bulbous finger tips not found) |
| High-pitched voice | HP:0001620 | Abnormally high-pitched voice |
| Postnatal growth retardation | HP:0008897 | Postnatal growth retardation |
| Calcinosis cutis | HP:0025520 | Calcinosis cutis |
| Sclerodermatous skin | HP:0100324 | Scleroderma (closest; no exact match) |
| Autosomal recessive inheritance | HP:0000007 | Autosomal recessive inheritance |

**GO**

| concept | obo_id | exact label |
|---|---|---|
| nuclear envelope organization | GO:0006998 | nuclear envelope organization |
| nuclear lamina | GO:0005652 | nuclear lamina |
| nuclear envelope | GO:0005635 | nuclear envelope |
| lamin filament | GO:0005638 | lamin filament |
| protein farnesylation | GO:0018343 | protein farnesylation |
| prelamin A processing (via "CAAX-box protein processing") | GO:0071586 | CAAX-box protein processing |
| heterochromatin organization | GO:0070828 | heterochromatin organization |
| osteoclast differentiation | GO:0030316 | osteoclast differentiation |
| fat cell differentiation | GO:0045444 | fat cell differentiation |
| cellular senescence | GO:0090398 | cellular senescence |
| DNA damage response | GO:0006974 | DNA damage response |
| TOR signaling | GO:0031929 | TOR signaling |
| TGF-beta receptor signaling pathway | GO:0007179 | transforming growth factor beta receptor signaling pathway |
| bone resorption | GO:0045453 | bone resorption |
| nucleus | GO:0005634 | nucleus |

**CL**

| concept | obo_id | exact label |
|---|---|---|
| fibroblast | CL:0000057 | fibroblast |
| osteoblast | CL:0000062 | osteoblast |
| osteoclast | CL:0000092 | osteoclast |
| adipocyte (fat cell) | CL:0000136 | adipocyte |
| preadipocyte | CL:0002334 | preadipocyte |
| mesenchymal stem cell | CL:0000134 | mesenchymal stem cell |
| vascular smooth muscle cell | CL:0000359 | vascular associated smooth muscle cell (closest) |
| keratinocyte | CL:0000312 | keratinocyte |

**UBERON**

| concept | obo_id | exact label |
|---|---|---|
| mandible | UBERON:0001684 | mandible |
| clavicle | UBERON:0001105 | clavicle bone (closest; no exact match) |
| distal phalanx of manus | UBERON:0003865 | distal phalanx of manus |
| distal phalanx | UBERON:0004300 | distal phalanx |
| adipose tissue | UBERON:0001013 | adipose tissue |
| subcutaneous adipose tissue | UBERON:0002190 | subcutaneous adipose tissue |
| skin of body | UBERON:0002097 | skin of body |
| bone tissue / skeletal system | UBERON:0002481 / UBERON:0001434 | bone tissue / skeletal system |
| cranial suture | UBERON:0003685 | cranial suture |
| tooth | not found | not found (exact-match query returned "calcareous tooth", which is not a match) |
| heart valve | UBERON:0000946 | cardiac valve (closest) |
| liver | UBERON:0002107 | liver |
| hair follicle | UBERON:0002073 | hair follicle |
| joint (skeletal joint) | UBERON:0000982 | skeletal joint |

**CHEBI**

| concept | obo_id | exact label |
|---|---|---|
| metreleptin | CHEBI:752900 | metreleptin |
| leptin | CHEBI:81571 | Leptin |
| metformin | CHEBI:6801 | metformin |
| lonafarnib | CHEBI:47097 | lonafarnib |
| sirolimus (rapamycin) | CHEBI:9168 | sirolimus |
| everolimus | CHEBI:68478 | everolimus |
| pravastatin | CHEBI:63618 | pravastatin |
| zoledronic acid | CHEBI:46557 | zoledronic acid |
| alendronic acid | CHEBI:2567 | alendronic acid |
| triglyceride | CHEBI:17855 | triglyceride |
| fenofibrate | CHEBI:5001 | fenofibrate |
| pioglitazone | CHEBI:8228 | pioglitazone |
| insulin | CHEBI:145810 | insulin |
| chloroquine | CHEBI:3638 | chloroquine |
| trichostatin A | CHEBI:46024 | trichostatin A |
| mevinolin (lovastatin) | CHEBI:40303 | lovastatin (the label "mevinolin" was not returned) |

**NCIT**

| concept | obo_id | exact label |
|---|---|---|
| Metreleptin | NCIT:C170171 | Metreleptin |
| Metformin | NCIT:C61612 | Metformin |
| Lonafarnib | NCIT:C1829 | Lonafarnib |
| Sirolimus | NCIT:C1212 | Sirolimus |
| Everolimus | NCIT:C48387 | Everolimus |
| Pravastatin | NCIT:C62070 | Pravastatin |
| Zoledronic Acid | NCIT:C1699 | Zoledronic Acid |
| Fenofibrate | NCIT:C29047 | Fenofibrate |
| Pioglitazone | NCIT:C71633 | Pioglitazone |
| Insulin (therapeutic) | NCIT:C2271 | Insulin |
| Genetic Counseling | NCIT:C15240 | Genetic Counseling |
| Physical Therapy | NCIT:C15302 | Physical Therapy |
| Orthodontic procedure | NCIT:C64248 | Orthodontic Treatment (closest) |
| Mandibular distraction osteogenesis / Orthognathic surgery | not found | not found |
| Dietary Modification (low fat diet) | NCIT:C16164 | Low Fat, High Fiber Diet (closest) |
| Bisphosphonate | NCIT:C198585 | Bisphosphonate Therapy (closest) |
| Heart valve replacement | NCIT:C197789 | Presence of Other Heart-Valve Replacement (closest) |

**MONDO**

| concept | obo_id | exact label |
|---|---|---|
| mandibuloacral dysplasia with type A lipodystrophy | MONDO:0009557 | mandibuloacral dysplasia with type A lipodystrophy |
| mandibuloacral dysplasia with type B lipodystrophy | MONDO:0012074 | mandibuloacral dysplasia with type B lipodystrophy |
| Hutchinson-Gilford progeria syndrome | MONDO:0008310 | Hutchinson-Gilford progeria syndrome |
| familial partial lipodystrophy type 2 (Dunnigan) | MONDO:0007906 | familial partial lipodystrophy, Dunnigan type |
| atypical Werner syndrome | MONDO:0019321 | atypical Werner syndrome |
| mandibuloacral dysplasia | MONDO:0016584 | mandibuloacral dysplasia |

**NCBITaxon**

| concept | obo_id | exact label |
|---|---|---|
| Homo sapiens | NCBITaxon:9606 | Homo sapiens |
| Mus musculus | NCBITaxon:10090 | Mus musculus |
| Danio rerio | NCBITaxon:7955 | Danio rerio |

**HGNC**

| concept | obo_id | exact label |
|---|---|---|
| LMNA | hgnc:6636 | LMNA |
| ZMPSTE24 | hgnc:12877 | ZMPSTE24 |

Caveats:
- The `exact=true` parameter did not behave as strict exact matching in my checks (the "tooth" query returned "calcareous tooth"), so I took exact labels from the ranked results rather than relying on that flag.
- Several concepts have only partial or closest matches (marked above); the caller should decide whether those are acceptable.
- The HGNC identifiers are returned in lowercase form (`hgnc:6636`), as the API gave them.

Identifiers, ontology terms and variant data are in; I'm still waiting on the PubMed abstract batch and filling gaps with targeted searches.

Searched 106 PubMed hits (esearch count 106, all retrieved); efetch worked, so I did not use the fallback URL.

**Verification key:** [V] = quote seen verbatim in fetched text. [S] = from the fetch tool's model-extracted summary, not verbatim. Batches 1 to 3 were cut at about 39.6k characters and the rest was summarized, so every [S] item needs checking against PubMed. [T] = title or no abstract only. Quotes are trimmed to fragments of 125 characters or fewer because PubMed is a non-preapproved source. Titles are shortened.

**Corrections to the brief**
- Al-Haggar 2012 (PMID 22549407) is R527**L** (p.Arg527Leu), not R527C.
- The "focal segmental glomerulosclerosis" paper is Agarwal 2006 (PMID 17152860), which concerns ZMPSTE24 (MAD-B), not LMNA. The LMNA Agarwal paper is 2008 (PMID 18796515).
- Cao & Hegele 2003 is not among the 106 PMIDs.

**A. MADA / LMNA R527H and other MADA-causing variants**
- 12075506 | Novelli G 2002 | Am J Hum Genet 71(2):426-31 | MAD is caused by a mutation in LMNA-encoding lamin A/C | [V] "identified a homozygous missense mutation (R527H) that was shared by all affected patients"
- 12788894 | Simha V 2003 | J Clin Endocrinol Metab 88(6):2821-4 | Genetic and phenotypic heterogeneity in MAD-associated lipodystrophy | [V] "Affected patients from two pedigrees with type A lipodystrophy had the homozygous R527H mutation in LMNA"
- 14627682 | Shen JJ 2003 | J Med Genet 40(11):854-7 | MAD caused by homozygosity for R527H in lamin A/C | [T] title only; no abstract in record
- 15998779 | Garg A 2005 | J Clin Endocrinol Metab 90(9):5259-64 | Novel homozygous Ala529Val LMNA mutation, Turkish MAD | [V] "two homozygous missense LMNA mutations involving the arginine 527 and alanine 529 residues cause MAD"; haplotype [V] "revealed a common haplotype spanning 2.5 kb around the mutated nucleotide"
- 19764019 | Garavelli L 2009 | Am J Med Genet A 149A(10):2258-64 | MADA in childhood | [V] "homozygous for the recurrent missense mutation, c.1580G>A, (p.R527H) in exon 9 of the LMNA gene"
- 18796515 | Agarwal AK 2008 | J Clin Endocrinol Metab 93(12):4617-23 | Novel homozygous Arg527Cys LMNA mutation, severe MAD and progeria | [T] title verbatim; abstract cut off, no quote seen
- 17848409 | Lombardi F 2007 | J Clin Endocrinol Metab | Compound heterozygosity for LMNA (R527H/V440M) | [S] "We identified a patient compound heterozygote for the p.R527H and p.V440M alleles."
- 17935239 | Kosho T 2007 | Am J Med Genet A | MAD and a novel LMNA mutation | [S] "Mutation analysis identified a homozygous missense mutation (1585G > A) in exon 9 of the LMNA gene". Check this against the paper, since the brief expects A529V.
- 18348272 | Zirn B 2008 | Am J Med Genet A | Homozygous LMNA R471C, MAD/progeria/rigid spine dystrophy | [S] "The p.R471C homozygous LMNA mutation causes a severe phenotype of the MAD spectrum."
- 18554282 | Lombardi F 2008 | Clin Genet | Increased MMP-9 in MADA | [S] "only the 82 kDa active enzyme forms of MMP-9 are significantly higher in MADA sera"
- 18604166 | di Masi A 2008 | Cell Cycle | R527H increases radiosensitivity | [S] title and quote from summary
- 21419220 | Avnet S 2011 | Biochim Biophys Acta 1812(7):711-8 | MADA osteoblasts induce osteoclasts (osteolysis) | [V] "TGFbeta 2 appears as a major player in the osteolytic process that affects mandibuloacral dysplasia type A patients"
- 22706480 | Camozzi D 2012 | Histochem Cell Biol 138(4):643-51 | Altered chromatin and SUN2 in MAD, rescued by drugs | [V] "Treatment with statins partially rescues proper SUN2 organization"
- 22549407 | Al-Haggar M 2012 | Eur J Hum Genet 20(11):1134-40 | Novel homozygous p.Arg527Leu LMNA, Egyptian families | [V] founder: "suggesting the presence of a founder effect in this area"; carrier frequency [V] "up to 1.12% of inhabitants of Northeast Egypt"
- 23775434 | Al-Haggar M 2013 | J Clin Pathol | Skin ultrastructure in Egyptian MAD, R527L | [T] title only (summary); no quote
- 25286833 | Luo DQ 2014 | BMC Pediatr | MADA progeria, homozygous LMNA family, southern China | [S] "The same homozygous mutation of c.1579C > T of LMNA gene led to MADA associated progeria"
- 25823658 | Evangelisti C 2015 | Oncotarget | Lamin A modulates TGFbeta 2 in osteoblast-like cells | [S] "wild-type lamin A negatively modulates TGFbeta 2 levels in osteoblast-like U2-OS cells"
- 25324471 | Cenni V 2014 | Aging (Albany NY) | Rapamycin rescues MAD cells | [S] "treatment with rapamycin efficiently and selectively triggers lysosomal degradation of farnesylated prelamin A"
- 24639906 | Bai S 2014 | Case Rep Genet | MAD with LMNA mutation and uniparental disomy | [S] "Both MAD and HGPS can be caused by mutations in the LMNA gene."
- 23497705 | Xiong Z 2013 | J Med Case Rep | HGPS-like skeletal changes, siblings, R527C | [S] "A homozygous mutation R527C was identified in the affected siblings, and both parents were heterozygous"
- 24793088 | Slimani S 2014 | Joint Bone Spine | "Mandibuloacral dysplasia" | [T] title only
- 27100822 | Ozer L 2016 | Clin Dysmorphol 25(3):91-7 | MAD and LMNA A529V in Turkish patients | [V] "MAD patients with type A lipodystrophy (MADA) have been reported to have LMNA R527H, A529V, or A529T mutations"
- 26602028 | Yassaee VR 2016 | Gene | Novel homozygous LMNA p.Met540Ile causes MADA | [S] "Molecular analysis ascertained a homozygous mutation c.1620G>A (p.M540I) in the proband"
- 30901896 | Perepelina K 2019 | Cells 8(3):266 | LMNA R527C/R471C and Notch/osteogenesis in four cell types | [V] "R527C had a stronger influence on the proosteogenic phenotype"
- 33422685 | Sakka R (summary) 2021 | Eur J Med Genet | Five Tunisian MADA patients, R527H | [S] "homozygous c.1580G > A; p. (Arg527His) mutation in LMNA gene"
- 34680903 | Jéru I 2021 | Genes (Basel) | MADA: additional cases and disease characteristics | [S] "This work raises the number of reported MADA families"
- 34504925 | Doanh LH 2021 | JAAD Case Rep | Vietnamese girl, homozygous c.1579C>T LMNA | [T] title in record; no abstract
- 40826873 | He S 2025 | Indian J Dermatol Venereol Leprol | Homozygous LMNA c.1579C>T, pediatric MADA | [T] no abstract
- 33458588 | D'Apice MR 2020 | Acta Myologica | Transgenic mouse expressing R527H lamin A | [S] "the presence of 527His Prelamin A accumulation is further linked to the appearance of mild progeroid features" (mouse model)
- 31857427 | Patni N 2020 | J Med Genet | Homozygous LMNA p.Arg545His lipodystrophy | [S] "disease-causing homozygous p.Arg545His LMNA variant in the affected subjects"
- 33038109 | Turkyilmaz A 2021 | Clin Dysmorphol | LMNA variants, one MAD patient | [S] "The pleiotropic effect of LMNA variants can result in heterogeneous phenotypes."
- 36304657 | Muralidharan S 2022 | Indian Dermatol Online J | HGPS-like heterozygous LMNA with MAD features | [T] no abstract in record
- 37427980 | He L 2023 | Hum Mol Genet 32(19):2872-86 | miR-311 MSC senescence, MADA iPSC (R527C) | [V] "from MADA patients with homozygous LMNA p.R527C mutation"
- 37408186 | Hartinger R 2023 | Cells | Baricitinib + FTI in progeria and lipodystrophic laminopathies (MADB) | [S] "Bar treatment improves adipogenesis and lipid droplet formation in HGPS, FPLD2, and MADB"
- 38050983 | Odinammadu KO 2023 | Nucleus | FTI in MAD-B and LMNA R644C | [V] "neither R644C patient cell line shows a prelamin A processing defect"
- 39567511 | Jin W 2024 | Nat Commun 15:10046 | MADA iPSC-MSCs, chromatin and stem cell aging | [V] "Using iPSCs derived from a male MAD patient carrying homozygous LMNA p.R527C"
- 38808865 | Carvalho AA 2024 | Rev Paul Pediatr | Severe MADA, R527C, Brazil | [V] "This is the sixth family identified with this mutation described in the literature."
- 40459373 | Manav Yiğit Z 2026 | J Clin Res Pediatr Endocrinol | LMNA founder variant, Turkish MAD cohort | [V] "identified a common founder mutation in the LMNA gene among the cohort"
- 42763606 | Arany ES 2026 | Case Rep Genet | Homozygous LMNA p.Arg527Cys, later-onset siblings | [V] "these siblings demonstrated a notably delayed onset of clinical symptoms."
- 41357091 | Guo Y 2025 | Front Cardiovasc Med | Severe valve calcification, MADA with homozygous E262G | [V] "both affected brothers carried a homozygous missense mutation, c.785A > G (p.Glu262Gly)"

**B. Cardiac, metabolic, and other lamin A/C disease papers (LMNA, not MADA)**
- 16278265 | Van Esch H 2006 | J Clin Endocrinol Metab 91(2):517-21 | LMNA S573L, arthropathy with tendinous calcinosis | [V] "The S573L homozygous LMNA mutation is associated with a novel phenotype"
- 29267953 | Hussain I 2018 | J Clin Endocrinol Metab 103(3):1005-14 | Recurrent LMNA p.T10I progeroid syndrome | [V] "Seven patients received metreleptin therapy for 0.5 to 16 years"; [V] "showing marked improvement in metabolic complications"
- 27334370 | Soria-Valles C 2016 | J Med Genet | Neonatal progeria, LMNA E55K/E55G | [V] "caused by lamin A/C missense mutations with effective prelamin A processing"
- 19875478 | Garg A 2009 | J Clin Endocrinol Metab 94(12):4971-83 | Atypical progeroid syndrome, heterozygous LMNA | [V] "APS patients have a few overlapping but some distinct clinical features as compared with HGPS and mandibuloacral dysplasia"
- 19283854 | McPherson E 2009 | Am J Med Genet A | Leu59Arg LMNA, ovarian failure and DCM | [V] "both were found to have the same heterozygous novel missense mutation c.176T>G"
- 17150192 | Nguyen D 2007 | Biochem Biophys Res Commun | Collagen expression, novel LMNA L59R | [S] "identified a novel heterozygous LMNA mutation, L59R, in a patient"
- 17459035 | Mazereeuw-Hautier J 2007 | Br J Dermatol | HGPS G608G, three patients | [S] "The LMNA p.G608G mutation results in a uniform phenotype through early to mid-childhood"
- 23804595 | Starke S 2013 | Aging (Albany NY) | Progeroid laminopathy, isodisomic LMNA R435C | [S] "LMNA p.R435C is not located at the cleavage site necessary for processing of prelamin A by ZMPSTE24"
- 22991222 | Doubaj Y 2012 | Am J Med Genet A | LMNA E138K, atypical progeria | [S] "The molecular studies showed the heterozygous mutation c.412G>A (p.Glu138Lys) of the LMNA gene."
- 25469153 | Villa F 2014 | Immunity & Ageing | G613A LMNA, lone AV block | [S] "the absence of DCM in our large, AVB-affected family is indicative of genotype-phenotype correlation"
- 12629077 | Caux F 2003 | J Clin Endocrinol Metab 88(6):2821? (see record) | Novel LMNA R133L, lipoatrophy, cardiomyopathy | [V] "exhibiting a previously undescribed heterozygous R133L LMNA mutation"
- 12854972 | MacLeod HM 2003 | BMC Med Genet | LMNA truncation, DCM with conduction disease | [V] "Mutations in the gene encoding lamin A/C can lead to significant cardiac conduction system disease"
- 22570643 | Kortüm F 2011 | Mol Syndromol | Hallermann-Streiff; LMNA R644C in one patient | [V] "we found no evidence that HSS is another laminopathy"
- 16809772 | Nitta RT 2006 | Mol Cell Biol | Lamin A/C stabilizes pRB; MAD R527H variant | [V] "a mutant associated with mandibuloacral dysplasia (MAD R527H)" failed to restore p16 responsiveness
- 16046620 | Filesi I 2005 | Physiol Genomics 23(2):150-8 | Nuclear envelope and chromatin in MADA | [V] "this mutation causes accumulation of the lamin A precursor protein"; [V] "become more severe in older patients"
- 15843404 | Capanni C 2005 | Hum Mol Genet 14(11):1489-502 | Pre-lamin A and SREBP1 in lipodystrophy (FPLD, MADA, WS) | [V] "pre-lamin A sequesters SREBP1 at the nuclear rim, thus decreasing the pool of active SREBP1"
- 15473259 | Amati F 2004 | Gene Expr 12(1):39-47 | Microarray of MADA (R527H) fibroblasts | [V] "this LMNA gene mutation has pleiotropic effects on a limited number of genes"
- 20581439 | Capanni C 2010 | Cell Cycle 9(13):2600-10 | Lamin A precursor induces BAF nuclear localization | [V] "accumulation of lamin A, non-farnesylated prelamin A and farnesylated carboxymethylated lamin A precursors induce BAF nuclear translocation" — lengthy; quote fragment [V] "induce BAF nuclear translocation"
- 19323649 | Capanni C 2009 | Biol Cell | Emerin-prelamin A interplay | [V] "emerin absence at the inner nuclear membrane leads to unprocessed" (abbrev.)
- 22103512 | Osorio FG 2011 | Biochem Soc Trans | Review, progeria mechanisms, MAD and RD | [V] "Progeroid laminopathies are accelerated aging syndromes caused by defects in nuclear envelope proteins."
- 17274801 | Meaburn KJ 2007 | Aging Cell | Laminopathy fibroblast genome organization and apoptosis | [S] title and quote from summary
- 17374881 | Hegele RA 2007 | J Lipid Res | Review, lipodystrophies | [S] "nuclear lamin A in FPLD type 2 and MAD type A"
- 21865368 | Garg A 2011 | J Clin Endocrinol Metab | Review, lipodystrophies | [V] "LMNA and ZMPSTE24 for autosomal recessive, mandibuloacral dysplasia-associated lipodystrophy"
- 15475483 | Taylor MR 2004 | J Biomol Screen | DHPLC LMNA screen in DCM | [V] "Heterozygous LMNA mutations were detected in 8% of the affected patients."
- 19122810 | Hanif M 2009 | PLoS One | Lamin expression during hair cycle, mouse; progerin mouse | [V] "the expression of progerin does not result in pronounced effects on hair cycling"
- 37885131 | Worman HJ 2023 | Nucleus | Review, prelamin A and ZMPSTE24 in aging; LmnaL648R mouse | [V] "a new mouse (LmnaL648R/L648R) that produces solely unprocessed prelamin A"
- 25482195 | Camozzi D 2014 | Nucleus | Review, lamin-dependent chromatin mechanisms | [S] "cause a heterogeneous group of diseases known as laminopathies"
- 23622360 | Bonne G 2013 | Handb Clin Neurol | Review, laminopathies | [S] "LMNA gene encoding lamins A and C, is responsible for autosomal forms"
- 39273270 | Díaz-López EJ 2024 | Int J Mol Sci | Review, lipodystrophic laminopathies | [V] "Lipodystrophic laminopathies are a group of ultra-rare disorders"
- 39125589 | Krüger P 2024 | Int J Mol Sci | Review, lipodystrophy in laminopathies, therapies | [V] "These therapies target the core dysfunctional lamin A protein"
- 42329128 | López-Vila C 2026 | Aging (Albany NY) | Life expectancy in classical laminopathic progeroid syndromes (IPD synthesis) | [V] "MAD-A had no deaths (n=31)"; median survival MAD-B 37.0 y (n=21) [V]
- 32446955 | Cenni V 2020 | Ageing Res Rev | Review, lamin A in ageing | [S] "we propose that lamin A acts as a sensor of cell intrinsic and environmental stress"
- 29208544 | Cenni V 2018 | Ageing Res Rev 42:1-13 | Review, MAD and physiological ageing | [V] "Mandibuloacral dysplasia (MAD) is a rare genetic condition characterized by bone abnormalities"
- 29854317 | Gargiuli C 2018 | Oncotarget | Review, lamins and bone disorders | [V] "Mandible, terminal phalanges and clavicles undergo osteolytic processes in progeroid laminopathies"
- 30781376 | Chiarini F 2019 | Int J Mol Sci | Review, mTOR in laminopathies (incl. MAD) | [V] "This review explores recent advances on mTOR involvement in progeroid and tissue-specific laminopathies"
- 27409638 | Harhouri K 2016 | Cells | Antisense progerin reduction; HGPS-like patients | [V] "preclinical proof of principle for the use of a personalized antisense approach"
- 32939435 | Hussain I 2020 | J Endocr Soc | LMNA p.R349W progeroid syndrome | [S] "heterozygous LMNA p.R349W variant in affected individuals has several distinct phenotypic features"
- 33859056 | Yukina M 2021 | Endocrinol Diabetes Metab Case Rep | APS, p.E262K LMNA | [S] "The clinical picture of the APS depends on a particular mutation in the LMNA gene"
- 12921235 | Gruenbaum Y 2003 | Int Rev Cytol | Review, nuclear lamina | [V] "Specific mutations in nuclear lamina genes cause a wide range of heritable human diseases."
- 15865282 | Sjakste N 2005 | Genetika | Review, nuclear matrix proteins | [V] "Most of them are due to mutations in the lamin A/C gene"

**C. ZMPSTE24 or other-gene papers that compare with LMNA (included)**
- 20550970 | Cunningham VJ 2010 | Bone | Skeletal phenotype, ZMPSTE24 MAD | [V] "MAD associated with ZMPSTE24 mutations has a more severe phenotype than that associated with LMNA mutations"
- 20814950 | Ahmad Z 2010 | Am J Med Genet A | Early-onset MAD, ZMPSTE24 | [V] "compared to MAD patients with LMNA mutations, those with ZMPSTE24 mutations develop manifestations earlier in life"
- 12913070 | Agarwal AK 2003 | Hum Mol Genet | ZMPSTE24 mutated in MAD | [V] "We studied four patients with MAD who had no mutations in the LMNA gene."
- 38544690 | Fu X 2024 | Front Endocrinol | Novel MTX2 splice variant, MAD in China | [V] "the homozygous c.1579C > T (p.R527C) mutation may be a hot spot mutation for MAD in the Chinese population"

**D. Skipped (ZMPSTE24, MAD-B, or other gene only)**
41877632, 39993161, 36927562, 35597529, 29794150, 29341437, 28050601, 27410998, 27120622, 24169522, 22718200, 21267004, 18435794, 17152860 (FSGS, ZMPSTE24), 18796515 is included above; 33618333 (POLD1), 32917887 (MTX2), 20631028 (MDP syndrome, neither gene).

**Not found in the retrieved set:** Cao & Hegele 2003; LMNA zebrafish papers; cardiac-valve papers beyond 41357091. The retrieved set contains only mouse models (33458588, 37885131, 19122810).

Fetched URLs:
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&retmax=120&term=mandibuloacral+dysplasia+AND+(LMNA+OR+lamin+OR+prelamin)&retmode=json
- Four efetch batches (30+30+30+16 PMIDs) at https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=...&rettype=abstract&retmode=text

The PubMed abstract batch is in; I'm waiting on one last fetch (the 2021 pooled-cohort review and targeted Europe PMC queries) before writing the report.

## What failed or was only partly read

- **Europe PMC full text (PMC8535562, fullTextXML):** timed out twice ("No data for 30s"). Not retrying.
- **HAL copy (hal-03369280v1):** returned an Anubis bot-challenge page ("Access Denied"), not the article. Permanent for this route.
- **MDPI HTML (https://www.mdpi.com/2073-4425/12/10/1508/htm):** the first 39,946 of 70,096 characters were read verbatim. This covers the abstract, Introduction, Methods, the three case reports, the literature-review paragraph, Discussion, and Table 1 caption. The remainder was model-summarized. The summary wrongly says the abstract and results are missing, which the verbatim text contradicts. Table 2 (the variant and feature table) is only available through that summary, which warns its column mapping was inferred. Its variant rows contain internal inconsistencies, so I have not used them as a verified list.
- **Europe PMC search responses:** each was read verbatim for roughly the first 40k characters, with the rest model-summarized. Summary-derived items are marked **[summary]** below and are lower confidence. Query 1 and the single-ID queries returned complete records. Hit counts: valve/cardiac 333, mouse 360, metreleptin/treatment 431, type A 2022–2026 140, prelamin/chromatin 421, renal 140+ (240), Turkish/founder 78. Most hits are general laminopathy papers, not MADA.

Quotes are kept to 125 characters or fewer because these sources are non-preapproved.

## PART A: Jéru et al. 2021, Genes 12(10):1508 (PMID 34680903)

**Abstract (verbatim):**
- "Here, we report three unrelated Egyptian patients with variable severity of MAD features."
- "homozygous c.1580G>T-p.Arg527Leu variant affecting the same amino acid" (also in the abstract's sentence on two additional patients)
- "This work raises the number of reported MADA families, argues for the presence of the founder effect in Egypt"
- "strengthens genotype–phenotype correlations"

**Total patients in the literature (verbatim):** "We identified 40 patients affected with MAD from 16 reports." With the 3 probands, the paper's Table 2 denominator is 43 (inferred; the summary's 43 matches the percentages below). The paper does not state a family count.

**Clinical feature frequencies (verbatim percentages; n/43 is my inference from the percentages and denominator 43):**
- Major features (>75%): "acro-osteolysis (100%), lipodystrophy (98%), mandibular hypoplasia (95%), clavicular hypoplasia (93%)"; "growth retardation (79%), and a beaked nose (77%)".
- 50–75%: "mottled skin pigmentation (72%), prominent cheeks (70%), prominent eyes (65%)"; dental crowding "63%" (typo in the source, no parenthesis).
- Alopecia: "Alopecia is a minor disease sign reported in only half of the patients so far."
- Not in the readable text: joint contractures, diabetes/insulin resistance, hypertriglyceridemia, delayed fontanelle closure, cardiac and renal involvement, and pooled short-stature numbers. The summary also did not supply them.
- Lipodystrophy type: "loss of subcutaneous fat in the extremities and normal or heightened presence of fatty tissue in the neck and trunk" (described as pattern type A).

**Age at onset and investigation (verbatim):**
- "usually between the first and second decade of life, with an average age at investigation of 11 years"
- "However, the age at onset of symptoms is usually earlier due to delay in diagnosis."
- "The first signs of MADA occur usually in early childhood and become more evident in the second decade of life"
- Probands: "The condition started at around the age of 14 years" (P1, woman, 27 y); "Since the age of 2 years" (P2, boy, 5 y); fever "at the age of 1 year" (P3, boy, 2 y), followed by hair loss.
- Pooled median/range of onset is not stated in the readable text.

**Sex ratio (verbatim):** "The male to female sex ratio was 20/23, consistent with the autosomal recessive disease inheritance mode." The paper does not say whether this includes the 3 probands, though 20+23=43 suggests it does.

**Variants:**
- Verbatim: "the most frequent is the homozygous c.1580G>A variant in exon 9 of the LMNA gene" (p.Arg527His).
- Probands: P1 homozygous c.1580G>A (p.Arg527His); P2 and P3 homozygous c.1580G>T (p.Arg527Leu). Parents of P2 are heterozygous.
- Less frequent variants: "show clustering in the C-terminal globular domain" (verbatim).
- The full variant list (cDNA, protein, zygosity) could not be verified from the readable text. See Part B for variants confirmed verbatim in other papers.

**Genotype–phenotype (verbatim):**
- "previously proposed genotype–phenotype correlation between this variant and more pronounced accelerated aging"
- "most previous research highlighted mild accelerated aging in MADA cases"
- Probands with p.Arg527Leu had "a severe form of MADA" and early onset.

**Founder effect (verbatim):** "consistent with a founder effect of this variant in this region." It cites Al-Haggar et al.: "up to 1.12% of inhabitants of Northeast Egypt might be heterozygous carriers of this mutation." The three families came from the Northwestern region of Egypt. Countries: the three probands are Egyptian; literature countries are mostly not stated in the readable text.

**Deaths, causes, life expectancy:** not reported in the readable text.

**Management (verbatim, only statement):** the disease "justifies careful clinical evaluation and multidisciplinary care."

**Other (verbatim):**
- "Thus, MADA is a laminopathy caused by homozygous and compound heterozygous LMNA mutations"
- "Severe forms of MADA associated with progeroid features were also described"
- Pathogenesis: "the accumulation of prelamin A" (intro, paraphrased in the paper)

## PART B: Europe PMC searches

**(1) EXT_ID:34680903:** the Jéru paper itself, 1 hit (Genes 2021; see Part A).

**(2) Valve/cardiac (333 hits):**
- PMID 41357091, Guo Y, 2025, *Front Cardiovasc Med*, "Severe cardiac valvular calcification in two Chinese brothers with mandibuloacral dysplasia type A: a case report." Quote: "severe, early-onset calcific valvular heart disease is not conventionally considered a typical feature of MADA." Homozygous "c.785A > G (p.Glu262Gly)".
- PMID 34317650, Stefanescu Schmidt AC, 2021, *JACC Case Rep*, "Transcatheter Aortic Valve Replacement in a Young Patient With Mandibuloacral Dysplasia." **[summary]** "presented with symptomatic severe aortic stenosis."
- PMID 41384904, Sterner RM, 2026, *JACC Case Rep*, "Autosomal-Recessive LMNA Dilated Cardiomyopathy." Not MADA. Quote: "first reported case of an autosomal-recessive laminopathy with primary dilated cardiomyopathy."

**(3) Mouse/zebrafish/transgenic (360 hits):**
- PMID 42131919, Wang Y, 2026, *Arterioscler Thromb Vasc Biol*, "Prelamin A in an Lmna L648R/L648R Mouse Model Does Not Promote Atherosclerosis or Vascular Smooth Muscle Loss." Quote: "prelamin A does not appear to cause vascular smooth muscle loss." Not a MADA-variant model.
- PMID 42011117, Lio C, 2026, *J Cell Sci*, "Farnesylated prelamin A induces fibroblast polarity defects in premature aging disorders by inhibiting nesprin-2-SUN2 LINC complex function." Quote: "retention of the farnesyl moiety in the tails of prelamin A or its variants is the common element." Cell-based, not MADA-specific.
- PMID 33458588, D'Apice MR, 2020, *Acta Myologica*, "Cutaneous and metabolic defects associated with nuclear abnormalities in a transgenic mouse model expressing R527H lamin A." **[summary]** "no difference in lifespan was observed in transgenic animals." The R527H transgenic mouse is the most relevant MADA mouse model found.

**(4) Metreleptin/leptin/bisphosphonate/treatment (431 hits):**
- PMID 41751861, Hwang M, 2026, *Int J Mol Sci*, "Familial Generalized and Partial Lipodystrophies Due to Rare Biallelic Variants in LMNA." Quotes: "She was treated with metreleptin with only partial improvement in metabolic parameters"; "due to a homozygous c.1750C>T (p.R584C) LMNA variant." Biallelic LMNA, not MADA.
- PMID 39125589, Krüger P, 2024, *Int J Mol Sci*, "Navigating Lipodystrophy: Insights from Laminopathies and Beyond." Quote: "a range of published therapeutic strategies, including gene editing, antisense oligonucleotides." Review.
- PMID 39273270, Díaz-López EJ, 2024, *Int J Mol Sci*, "Lipodystrophic Laminopathies: From Dunnigan Disease to Progeroid Syndromes." Quote: "The present review aims to gather the molecular basis of adipose tissue impairment in lipodystrophic laminopathies." Review.
- PMID 42296340, Shou X, 2026, *PNAS*, Drosophila MTX2 (MADaM). Not LMNA. Quote: "its mutations are associated with a progeroid syndrome, named mandibuloacral dysplasia associated to Mtx2 (MADaM)."

**(5) "type A" AND 2022–2026 (140 hits):**
- PMID 42763606, Arany ES, 2026, *Case Rep Genet*, "Expanding the Progeroid Laminopathy Spectrum: Clinical Variability and Later-Onset Phenotype in Homozygous LMNA c.1579C>T (p.Arg527Cys)..." Quotes: "Homozygous LMNA c.1579C>T p.(Arg527Cys) has previously been reported in seven families"; "these siblings demonstrated a notably delayed onset of clinical symptoms." Two Syrian siblings.
- PMID 40826873, He S, 2025, *Indian J Dermatol Venereol Leprol* (letter), "Homozygous LMNA c.1579C>T mutation manifesting as mandibuloacral dysplasia type A in a pediatric patient." No abstract.
- PMID 42329128, López-Vila C, 2026, *Aging (Albany NY)*, "Life expectancy and causes of death in classical laminopathic progeroid syndromes..." Quote: "MAD-A had no deaths (n=31)." Also: "MAD-B 37.0 (24-44; n=21)" (median survival for MADB). Main source for prognosis.
- PMID 38808865, Carvalho AA, 2024, *Rev Paul Pediatr*, "A rare LMNA missense mutation causing a severe phenotype of mandibuloacral dysplasia type A: a case report." **[summary]** "To report the case of a girl presenting a severe phenotype of mandibuloacral dysplasia type A (MADA)."

**(6) Prelamin/chromatin/osteoclast/Oct-1/SUN1 (421 hits):**
- PMID 39661729, Padhiar AA, 2025, *Adv Sci (Weinh)*, "MAM-STAT3-Driven Mitochondrial Ca+2 Upregulation Contributes to Immunosenescence in Type A Mandibuloacral Dysplasia Patients." Quotes: "MAD patients achieved inflammaging with different pro-inflammatory cytokines"; "Inflammaging is mitigated by various FDA-approved MAM-STAT3 upstream inhibitors"; "or by correcting R527C mutation with CRISPR/CAS9." Patient-derived iPSC-MSCs; Tocilizumab and CRISPR correction.
- PMID 42346079, Zhao G, 2026, *Cells*, "The Lamin Proteins in Nuclear Structure, Functions, and Laminopathies." Quote: "Pathogenic mutations of these proteins disrupt their functions through convergent mechanisms." Review.
- PMID 41632539, Li K, 2026, *JCI Insight*, "Stem cell-associated osteogenic deficiency causes craniofacial deformities with progeroid accumulation of prelamin A." **[summary]** "The L648R single-amino acid substitution blocks prelamin A maturation in mice, modeling a unique patient."

**(7) Single EXT_IDs:**
- 12075506, Novelli G, 2002, *Am J Hum Genet*, "Mandibuloacral dysplasia is caused by a mutation in LMNA-encoding lamin A/C." Quotes: "demonstrated linkage of MAD to chromosome 1q21"; "identified a homozygous missense mutation (R527H) that was shared by all affected patients." Original MADA discovery, five Italian consanguineous families.
- 17848409, Lombardi F, 2007, *J Clin Endocrinol Metab*, "Compound heterozygosity for mutations in LMNA in a patient with a myopathic and lipodystrophic MADA phenotype." Quotes: "Most Italian patients carry the same homozygous missense mutation (p.R527H)"; "a patient compound heterozygote for the p.R527H and p.V440M alleles."
- 12629077, Caux F, 2003, *J Clin Endocrinol Metab*, "A new clinical condition linked to a novel mutation in lamins A and C..." Not MADA. Quote: "exhibiting a previously undescribed heterozygous R133L LMNA mutation."
- 29208544, Cenni V, 2018, *Ageing Res Rev*, "Mandibuloacral dysplasia: A premature ageing disease with aspects of physiological ageing." Review. Quotes: "Mandibuloacral dysplasia (MAD) is a rare genetic condition characterized by bone abnormalities"; "A new form of mandibuloacral dysplasia has been recently associated with mutations in POLD1 gene" (MDPL).
- 22549407, Al-Haggar M, 2012, *Eur J Hum Genet*, "A novel homozygous p.Arg527Leu LMNA mutation in two unrelated Egyptian families causes overlapping MAD and progeria syndrome." Quotes: "All patients had the same, novel homozygous c.1580G>T LMNA mutation"; "suggesting the presence of a founder effect in this area." Onset at "2.5 (a girl from Family 1), 5, and 3 years."

**(8) Renal (glomerulosclerosis/renal/kidney, 240 hits):** no MADA-specific renal data in the readable text.
- PMID 42329128, López-Vila (see above): "renal complications in MAD-B (4/5)." MADB, not MADA.
- PMID 43034586, Pereira RZ, 2026, *Case Rep Endocrinol*, LMNA p.Arg349Trp (not MADA). Quote: "established proteinuric nephropathy."
- PMID 38250156, Li T, 2024, *Int J Biol Sci*, MTX2 podocyte injury. **[summary]** Not LMNA.

**(9) Turkish/founder/haplotype (78 hits):**
- PMID 40459373, Manav Yiğit Z, 2026 (epub 2025), *J Clin Res Pediatr Endocrinol*, "Founder Pathogenic Variant in LMNA with Diverse Phenotypic Manifestations in Mandibuloacral Dysplasia: Insights from a Turkish Cohort." Quotes: "Our findings identified a common founder mutation in the LMNA gene among the cohort"; "phenotypic expressivity varied significantly, with some individuals exhibiting classic MAD features." The visible abstract does not name the variant or haplotype.
- PMID 27100822, Ozer L, 2016, *Clin Dysmorphol*, MADA with LMNA A529V in Turkish patients. **[summary]** Not read verbatim. Related reference title in Jéru (verbatim): Garg 2005, "A novel homozygous Ala529Val LMNA mutation in Turkish patients with mandibuloacral dysplasia."
- PMID 31856865, Hitzert MM, 2019, *Orphanet J Rare Dis*, MADB founder variant in ZMPSTE24 (Suriname). **[summary]** Not LMNA.

## URLs read

- https://www.mdpi.com/2073-4425/12/10/1508/htm (partial, see above)
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:34680903&resultType=core&format=json&pageSize=25
- Europe PMC search (resultType=core, format=json, pageSize=25) for: `"mandibuloacral dysplasia" AND (valve OR cardiac OR calcification)`; `... AND (mouse OR zebrafish OR transgenic)`; `... AND (metreleptin OR leptin OR bisphosphonate OR treatment)`; `... AND "type A" AND PUB_YEAR:[2022 TO 2026]`; `... AND (prelamin OR chromatin OR osteoclast OR Oct-1 OR SUN1)`; `... AND (glomerulosclerosis OR renal OR kidney)`; `... AND LMNA AND (Turkish OR founder OR haplotype)`
- Europe PMC EXT_ID searches: 12075506, 17848409, 12629077, 29208544, 22549407

Sending these URLs again would fail the same way for the HAL and fullTextXML routes. The Europe PMC search URLs could be re-read at a later cursor offset to see the rest of the hits.

# Mandibuloacral Dysplasia Type A (MADA): Disease Characteristics Report

**Scope and method.** This report covers MONDO:0009557 (mandibuloacral dysplasia with type A lipodystrophy), OMIM 248370, caused by biallelic variants in **LMNA** (HGNC:6636). It does not cover MAD type B (ZMPSTE24), MDPL (POLD1) or MADaM (MTX2) except as comparators.

- **What was retrieved.** PubMed abstracts came through NCBI E-utilities and Europe PMC. Identifiers came from OLS, MedGen, an OMIM mirror, the HPO annotation API, ClinVar, gnomAD, ClinicalTrials.gov, OMIA and MGI.
- **What could not be retrieved.** Orphanet pages, PMC full texts and the full text of the 2026 survival study were blocked. Orphanet prevalence and ICD-10 codes are therefore not reported.
- **Quotes.** Quotes are short verbatim abstract fragments. Quotes marked † were relayed by a tool-generated summary of the fetched record, not read verbatim, and should be re-checked before curation.

---

## 1. Disease Information

**Overview.** MADA is an ultra-rare autosomal recessive progeroid laminopathy caused by homozygous or compound heterozygous LMNA variants. OMIM states it "is caused by homozygous or compound heterozygous mutation" in LMNA ([OMIM 248370 mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/f361c7df980b9223e271a590e77e0740726da779/www.ncbi.nlm.nih.gov/omim/248370)).

MedGen defines it by growth retardation, craniofacial anomalies with mandibular hypoplasia, progressive osteolysis of the distal phalanges and clavicles, and pigmentary skin changes. Type A lipodystrophy means "marked acral loss of fatty tissue" with normal or increased fat in the neck and trunk ([MedGen C5399785](https://www.ncbi.nlm.nih.gov/medgen/C5399785)).

**Identifiers** (from [OLS MONDO:0009557](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0009557), MedGen and OMIM):

| Resource | Identifier |
|---|---|
| MONDO | MONDO:0009557 (mandibuloacral dysplasia with type A lipodystrophy) |
| MONDO parents | MONDO:0016584 (mandibuloacral dysplasia); MONDO:0021106 (laminopathy) |
| OMIM | 248370; gene LMNA 150330 |
| Orphanet | ORPHA:90153 (parent group ORPHA:2457) |
| MeSH | C535705 |
| UMLS / MedGen | C5399785 / UID 1757618 |
| Disease Ontology | DOID:0081128 |
| GARD | 3374 |
| NCIt cross-reference | C123417 (label not retrieved) |
| ICD-11 foundation | 1756335062 |
| SNOMED CT | 1003431005 (MedGen, OMIM); 109419009 (MONDO xref) — sources disagree |
| ICD-10 | Not retrieved |

**Synonyms.** MADA; lipodystrophy, type A, associated with mandibuloacral dysplasia; craniomandibular dermatodysostosis; mandibuloacral dysostosis (MedGen, OMIM, [MedlinePlus](https://medlineplus.gov/genetics/condition/mandibuloacral-dysplasia/)).

**Data provenance.** All information is aggregated disease-level data from case reports, small series and one pooled literature cohort of 43 patients. No EHR-derived data were found.

---

## 2. Etiology

**Causal factor.** MADA is purely genetic: biallelic LMNA missense variants clustered in the C-terminal globular domain.

- Novelli 2002 (PMID 12075506): "identified a homozygous missense mutation (R527H) that was shared by all affected patients".
- Jéru 2021 (PMID 34680903): "the most frequent is the homozygous c.1580G>A variant in exon 9 of the LMNA gene"; rarer variants "show clustering in the C-terminal globular domain".

**Genetic risk factors.**
- **Parental consanguinity.** The original Italian families and most later families were consanguineous (PMID 12075506; PMID 38808865; PMID 41357091).
- **Founder alleles.** Italy, Egypt and Türkiye each have a reported founder allele (see section 9).
- **Allele-specific severity.** Arg527Cys, Arg527Leu and Arg471Cys are associated with earlier, more progeroid disease than Arg527His (see section 4).

**Environmental risk and protective factors.** None were identified in the retrieved literature. No protective variants or modifier alleles have been reported.

**Gene–environment interactions.** No human data exist. Patient cells carrying R527H show increased radiosensitivity in vitro (di Masi 2008, PMID 18604166†), which is a cellular observation without established clinical relevance.

---

## 3. Phenotypes

Frequencies are from the pooled cohort of 43 patients in [Jéru 2021](https://www.mdpi.com/2073-4425/12/10/1508/htm) (PMID 34680903) unless noted. "HPO n/N" values are from the [HPO annotation file for OMIM:248370](https://ontology.jax.org/api/network/annotation/OMIM:248370), which draws largely on Novelli 2002.

| Phenotype | Type | Frequency | Onset / course | HPO term |
|---|---|---|---|---|
| Acro-osteolysis | Skeletal sign (imaging) | 100% | Childhood; progressive | HP:0009839 (Osteolytic defects of the distal phalanges of the hand); HP:0001870 (Acroosteolysis of distal phalanges (feet)) |
| Lipodystrophy, partial (type A) | Physical sign | 98% | Around puberty, sometimes earlier; progressive | HP:0009125 (Lipodystrophy); HP:0003635 (Loss of subcutaneous adipose tissue in limbs) |
| Fat accumulation, face and neck | Physical sign | Listed by OMIM | Adolescence onward | HP:0000287 (Increased facial adipose tissue); HP:0000468 (Increased adipose tissue around the neck) |
| Mandibular hypoplasia | Craniofacial sign | 95% | Childhood; progressive | HP:0000347 (Micrognathia) |
| Clavicular hypoplasia or resorption | Skeletal sign | 93% | Childhood; progressive | HP:0000894 (Short clavicles); HP:0000905 (Progressive clavicular acroosteolysis) |
| Growth retardation | Growth | 79% | Postnatal | HP:0008897 (Postnatal growth retardation); HP:0004322 (Short stature) |
| Beaked nose | Facial sign | 77% | Childhood | HP:0000444 (Convex nasal ridge); HP:0000320 (Bird-like facies) |
| Mottled skin pigmentation | Skin sign | 72% | Childhood to adolescence | HP:0001070 (Mottled pigmentation) |
| Prominent cheeks | Facial sign | 70% | — | HP:0000293 (Full cheeks) |
| Prominent eyes | Facial sign | 65% | — | HP:0000520 (Proptosis) |
| Dental crowding | Dental sign | 63% | Childhood | HP:0000678 (Dental crowding) |
| Alopecia or sparse hair | Skin and hair | About half | Variable; early with Arg527Cys/Leu | HP:0001596 (Alopecia); HP:0002209 (Sparse scalp hair) |
| Skin atrophy | Skin sign | Listed by OMIM | Progressive | HP:0004334 (Dermal atrophy); HP:0000963 (Thin skin) |
| Joint stiffness and contractures | Musculoskeletal | HPO 9/9 | Progressive | HP:0001387 (Joint stiffness); HP:0001371 (Flexion contracture) |
| Delayed cranial suture closure; Wormian bones | Skeletal (imaging) | HPO 9/9; 1/1 | Infancy to childhood | HP:0000270 (Delayed cranial suture closure); HP:0002645 (Wormian bones) |
| Insulin resistance, impaired glucose tolerance, diabetes | Laboratory | IGT HPO 9/9; hyperglycaemia 0/9 | Adolescence to adulthood | HP:0000855 (Insulin resistance); HP:0000842 (Hyperinsulinemia); HP:0040270 (Impaired glucose tolerance); HP:0000831 (Insulin-resistant diabetes mellitus) |
| Dyslipidaemia | Laboratory | Listed by OMIM | Adolescence to adulthood | HP:0003077 (Hyperlipidemia); HP:0002155 (Hypertriglyceridemia) |
| Acanthosis nigricans | Skin sign | HPO 10/10 | With insulin resistance | HP:0000956 (Acanthosis nigricans) |
| Hepatomegaly | Sign | HPO 9/9 | — | HP:0002240 (Hepatomegaly) |
| Osteopenia | Imaging | HPO 1/1 | — | HP:0000938 (Osteopenia) |
| Premature tooth loss | Dental | Listed (PMID 12075506) | — | HP:0006480 (Spontaneous tooth loss) |
| Calcinosis | Sign | HPO 1/1 | — | HP:0003761 (Calcinosis) |
| Cardiac valve calcification | Cardiac sign | Rare; case reports | Adult | HP:0005146 (Cardiac valve calcification) |
| Progeroid appearance | Facial gestalt | Variable; marked with Arg527Cys/Leu | Childhood | HP:0005328 (Progeroid facial appearance) |

**Severity and course.** Features are progressive and variable. Filesi 2005 (PMID 16046620) noted that nuclear abnormalities "become more severe in older patients". Jéru 2021 states "most previous research highlighted mild accelerated aging in MADA cases". Phenotypic expressivity "varied significantly" within a single founder genotype in a Turkish cohort (PMID 40459373).

**Atypical features.** A myopathic and lipodystrophic phenotype occurred in a p.R527H/p.V440M compound heterozygote (PMID 17848409). Cardiac valve disease is not a classical feature: "severe, early-onset calcific valvular heart disease is not conventionally considered a typical feature of MADA" (PMID 41357091).

**Quality of life.** No instrument-based data (EQ-5D, SF-36, PROMIS) were found. Reported functional burden includes loss of ambulation from joint fixation and tracheostomy for airway obstruction in a severe Arg527Cys case ([Carvalho 2024](https://scielo.br/j/rpp/a/zPBt6xGLVMmBY4tr5b5CpTN/?lang=en), PMID 38808865).

**Behavioural phenotypes.** None are established. One Turkish patient had intellectual disability ([JCRPE 2026](https://jcrpe.org/articles/doi/jcrpe.galenos.2025.2025-3-27)); causality is unproven.

---

## 4. Genetic / Molecular Information

**Causal gene.** LMNA (HGNC:6636; NCBI Gene 4000; OMIM 150330; 1q22; MANE transcript NM_170707.4), encoding lamins A and C ([HGNC](https://rest.genenames.org/fetch/symbol/LMNA)).

**Reported MADA variants.** All are germline missense variants. ClinVar data were retrieved via E-utilities.

| Variant | Zygosity / population | ClinVar | Source |
|---|---|---|---|
| c.1580G>A p.Arg527His | Homozygous; Italian, Mexican-American, Tunisian, Egyptian and others | VCV000014499; conflicting classifications; MADA listed; rs57520892 | PMID 12075506; 12788894; 14627682; 19764019; 33422685† |
| c.1579C>T p.Arg527Cys | Homozygous; Chinese, Vietnamese, Brazilian, Syrian; severe or progeroid | VCV000014487; conflicting; MADA listed | PMID 18796515 (title); 25286833†; 38808865; 42763606 |
| c.1580G>T p.Arg527Leu | Homozygous; Egyptian; severe, early | VCV000919926; conflicting | PMID 22549407; 34680903 |
| c.1586C>T p.Ala529Val | Homozygous; Turkish | VCV000014513; uncertain significance | PMID 15998779; 27100822 |
| c.1585G>A p.Ala529Thr | Homozygous; Japanese patient | Not queried | PMID 17935239† |
| c.1411C>T p.Arg471Cys | Homozygous; MAD, progeria and rigid spine | VCV000014503; conflicting | PMID 18348272† |
| c.1620G>A p.Met540Ile | Homozygous | VCV000100690; pathogenic (single submitter) | PMID 26602028† |
| c.1626G>C p.Lys542Asn | Homozygous | VCV000014509; pathogenic (no criteria) | ClinVar only |
| p.Arg527His / p.Val440Met | Compound heterozygous; myopathic | — | PMID 17848409 |
| c.785A>G p.Glu262Gly | Homozygous; Chinese brothers; valve calcification | Not queried | PMID 41357091 |

The "conflicting" ClinVar status of Arg527His reflects a long trait list including cardiomyopathy submissions. Its pathogenicity for MADA in the homozygous state is supported by multiple independent families.

**Population frequency.** For Arg527His in [gnomAD v4](https://gnomad.broadinstitute.org/variant/1-156137204-G-A?dataset=gnomad_r4): exomes 35/1,446,066 and genomes 6/152,216. The combined frequency is about 2.6 × 10⁻⁵ (my calculation), mostly in non-Finnish European and admixed American groups.

**Functional consequence.** The variants are hypomorphic or structural recessive missense changes, not null alleles.
- R527H "causes accumulation of the lamin A precursor protein" in patient fibroblasts (PMID 16046620).
- The R527H lamin A mutant fails to support pRB/p16-mediated arrest (PMID 16809772).
- Garg 2005 (PMID 15998779): "two homozygous missense LMNA mutations involving the arginine 527 and alanine 529 residues cause MAD".

**Genotype–phenotype.** Arg527Leu and Arg527Cys give earlier, more severe progeroid disease (PMID 22549407; 34680903; 38808865). Later-onset Arg527Cys siblings have also been reported, with "a notably delayed onset of clinical symptoms" (PMID 42763606).

**Other categories.**
- **Modifier genes:** none identified.
- **Chromosomal abnormalities:** none. One case arose through uniparental disomy (PMID 24639906†).
- **Somatic variants:** not applicable.
- **Epigenetics:** disease-associated chromatin changes are described in section 6. No diagnostic methylation signature was found.

---

## 5. Environmental Information

No environmental, lifestyle or infectious causes were found. By extension from general lipodystrophy management, diet and activity plausibly modify the metabolic complications; no MADA-specific evidence was retrieved.

---

## 6. Mechanism / Pathophysiology

**Causal chain**

1. Biallelic C-terminal LMNA missense variants (for example p.Arg527His) alter the lamin A/C tail. This **leads to** impaired prelamin A maturation and accumulation of prelamin A at the nuclear envelope. *Demonstrated in patient fibroblasts*: "this mutation causes accumulation of the lamin A precursor protein" (PMID 16046620).
2. Prelamin A accumulation **results in** nuclear envelope dysmorphism and loss of peripheral heterochromatin. *Demonstrated*: about 10% of homozygous patient nuclei showed lobulation with honeycomb lamin A/C labelling ([Novelli 2002](https://pmc.ncbi.nlm.nih.gov/articles/PMC379176), reported via search summary), and a citing abstract reports altered HP1β and H3K9 methylation domains. SUN2 is mislocalised and "Treatment with statins partially rescues proper SUN2 organization" (PMID 22706480).
3. From here the mechanism branches by tissue.
   - **3a. Adipose.** Prelamin A **sequesters** the adipogenic transcription factor SREBP1: "pre-lamin A sequesters SREBP1 at the nuclear rim, thus decreasing the pool of active SREBP1" (PMID 15843404). This **leads to** impaired adipocyte differentiation and acral fat loss. The step from fat loss to insulin resistance and dyslipidaemia is *inferred* by analogy with other lipodystrophies.
   - **3b. Bone.** Mutant lamin A in osteoblasts fails to restrain TGFβ2. Wild-type lamin A "negatively modulates TGFbeta 2 levels in osteoblast-like U2-OS cells" whereas R527H does not (PMID 25823658†). Excess TGFβ2 **activates** Akt/mTOR and raises OPG and cathepsin K, which **drives** osteoclast differentiation and resorption: "TGFbeta 2 appears as a major player in the osteolytic process that affects mandibuloacral dysplasia type A patients" (PMID 21419220). This **results in** osteolysis of distal phalanges, clavicles and mandible. Serum TGFβ2 was elevated in four R527H patients ([Evangelisti 2015](https://pmc.ncbi.nlm.nih.gov/articles/PMC4480690)), and active MMP-9 was raised in MADA sera (PMID 18554282†).
   - **3c. Mesenchymal stem cells.** In patient iPSC-derived MSCs with Arg527Cys, reorganised lamina-associated domains and 3D chromatin disorganisation **lead to** premature senescence: "MAD-MSCs exhibit the highest similarity to senescent primary human MSCs" (PMID 39567511). Depleted mesenchymal renewal is an *inferred* contributor to skin, bone and fat atrophy.
   - **3d. Inflammation.** The same iPSC-MSC model showed that "MAD patients achieved inflammaging with different pro-inflammatory cytokines" through STAT3-driven mitochondrial Ca²⁺ upregulation (PMID 39661729). The clinical contribution is *inferred*.
4. Cell-cycle and genome-maintenance defects, namely failed pRB/p16 responsiveness (PMID 16809772) and radiosensitivity (PMID 18604166†), are *inferred* to add to the progeroid tissue decline.

**Upstream versus downstream.** The lamin A tail defect and prelamin A accumulation are upstream. Chromatin disorganisation, transcription factor sequestration and TGFβ2/mTOR signalling are intermediate. Osteolysis, lipodystrophy, metabolic syndrome and skin atrophy are downstream.

**Other molecular findings.**
- **BAF.** Lamin A precursors "induce BAF nuclear translocation" (PMID 20581439).
- **Transcriptomics.** A microarray of R527H fibroblasts found "this LMNA gene mutation has pleiotropic effects on a limited number of genes" (PMID 15473259).
- **Notch and osteogenesis.** In transduced cells "R527C had a stronger influence on the proosteogenic phenotype" (PMID 30901896).
- **Multi-omics.** The iPSC-MSC dataset (GEO GSE193694) integrates expression, lamina-association and Hi-C data (PMID 39567511). A miR-311-linked MSC senescence marker was reported in the same model (PMID 37427980).
- **Not found.** No single-cell, spatial, proteomic, lipidomic or CRISPR-screen studies specific to MADA were retrieved.

**Suggested ontology terms.**
- **GO process:** GO:0006998 (nuclear envelope organization); GO:0071586 (CAAX-box protein processing); GO:0018343 (protein farnesylation); GO:0070828 (heterochromatin organization); GO:0045444 (fat cell differentiation); GO:0030316 (osteoclast differentiation); GO:0045453 (bone resorption); GO:0007179 (transforming growth factor beta receptor signaling pathway); GO:0031929 (TOR signaling); GO:0090398 (cellular senescence); GO:0006974 (DNA damage response).
- **CL:** CL:0000057 (fibroblast); CL:0000062 (osteoblast); CL:0000092 (osteoclast); CL:0000136 (adipocyte); CL:0002334 (preadipocyte); CL:0000134 (mesenchymal stem cell).

---

## 7. Anatomical Structures Affected

- **Primary organs.** Skeleton, subcutaneous fat and skin: UBERON:0001684 (mandible); UBERON:0001105 (clavicle bone); UBERON:0003865 (distal phalanx of manus); UBERON:0004300 (distal phalanx); UBERON:0003685 (cranial suture); UBERON:0002190 (subcutaneous adipose tissue); UBERON:0002097 (skin of body); UBERON:0002073 (hair follicle); UBERON:0000982 (skeletal joint).
- **Secondary involvement.** UBERON:0002107 (liver), with hepatomegaly; UBERON:0000946 (cardiac valve), rarely; endocrine and metabolic systems.
- **Tissue and cell level.** Connective and mesenchymal tissues (see CL terms in section 6).
- **Subcellular.** GO:0005652 (nuclear lamina); GO:0005635 (nuclear envelope); GO:0005638 (lamin filament); GO:0005634 (nucleus).
- **Lateralisation.** Reports describe bilateral, acral-predominant involvement (for example "bilateral absence of the mandibular condyles", PMID 38808865).

---

## 8. Temporal Development

- **Onset.** Insidious, in childhood. Jéru 2021: "The first signs of MADA occur usually in early childhood and become more evident in the second decade of life", with an "average age at investigation of 11 years".
- **Early normal period.** Children often develop normally for the first 4 to 5 years ([NORD](https://rarediseases.org/rare-diseases/mandibuloacral-dysplasia/)).
- **Diagnosis in young children.** Arg527His has been diagnosed in young children (PMID 19764019).
- **Early severe alleles.** Arg527Leu patients presented at 2.5, 5 and 3 years (PMID 22549407). An Arg527Cys case had hair loss at 4 months (PMID 38808865).
- **Lipodystrophy.** Typically appears around puberty ([Hussain 2018 review context](https://pmc.ncbi.nlm.nih.gov/articles/PMC6283411), via search summary).
- **Course.** Chronic, lifelong and slowly progressive. No remission has been reported. Carvalho 2024 notes "a milder phenotype and slower disease progression is generally expected in MADA" compared with MADB and HGPS.
- **Critical windows.** None are formally defined. Peri-pubertal metabolic surveillance is a reasonable inference from the timing of lipodystrophy.

---

## 9. Inheritance and Population

- **Inheritance.** Autosomal recessive, HP:0000007 (Autosomal recessive inheritance) (PMID 12075506; PMID 12788894).
- **Penetrance and expressivity.** Penetrance is apparently complete in homozygotes; expressivity is variable. Heterozygous parents are reported as healthy in the retrieved reports.
- **Anticipation and germline mosaicism.** Neither has been reported.
- **Prevalence.** Unknown: "Mandibuloacral dysplasia is a rare condition; its prevalence is unknown" (MedlinePlus). Jéru 2021 identified "40 patients affected with MAD from 16 reports" and added 3, giving 43. A 2026 individual-patient synthesis included 31 MAD-A patients (PMID 42329128). Incidence is not available.
- **Sex ratio.** "The male to female sex ratio was 20/23" (PMID 34680903).
- **Founder effects.**
  - *Italy (Arg527His):* a shared haplotype in central Italian families, absent in 96 controls (Novelli 2002, via search summary). A Mexican-American Arg527His patient had a different haplotype, indicating recurrence (Shen 2003, PMID 14627682, via OMIM).
  - *Egypt (Arg527Leu):* "up to 1.12% of inhabitants of Northeast Egypt" may be carriers, "suggesting the presence of a founder effect in this area" (PMID 22549407).
  - *Türkiye:* Ala529Val carriers share "a common haplotype spanning 2.5 kb around the mutated nucleotide" (PMID 15998779). A 2026 cohort "identified a common founder mutation in the LMNA gene among the cohort" (PMID 40459373); the variant is not named in the abstract.
  - *China:* Arg527Cys "may be a hot spot mutation for MAD in the Chinese population" (PMID 38544690).
- **Carrier frequency.** For Arg527His, roughly 1 in 19,000 individuals globally (my estimate from gnomAD allele frequency); about 1% for Arg527Leu in Northeast Egypt.
- **Geographic distribution.** Reports come from Italy, Egypt, Tunisia, Türkiye, China, Vietnam, Japan, Brazil, Syria and the USA (PMIDs above).

---

## 10. Diagnostics

**Clinical and imaging.**
- **Radiographs.** Acro-osteolysis, clavicular hypoplasia or resorption, mandibular hypoplasia, delayed suture closure and Wormian bones.
- **Body composition.** Clinical examination shows acral fat loss with preserved or increased facial, neck and truncal fat. Use of DXA or MRI to document fat distribution is standard lipodystrophy practice; no MADA-specific citation was retrieved.

**Laboratory.** Fasting glucose and insulin, oral glucose tolerance test, lipid profile and liver enzymes. Research biomarkers are serum TGFβ2 (PMID 25823658) and active MMP-9 (PMID 18554282†); neither is clinically validated.

**Cardiac.** Echocardiography is reasonable given the valve calcification reports (PMID 41357091; PMID 34317650†).

**Pathology and cell biology.** Fibroblast nuclear lobulation and prelamin A accumulation (PMID 16046620). Skin ultrastructure has been described in Arg527Leu patients (PMID 23775434, title only).

**Genetic testing.**
- **First line.** LMNA sequencing, either single-gene or as part of a lipodystrophy, progeroid or skeletal dysplasia panel that includes ZMPSTE24, POLD1 and MTX2. Exon 9 hot-spot codons 527 and 529 account for most cases.
- **Exome or genome sequencing.** Appropriate for atypical presentations.
- **Not indicated.** Chromosomal microarray, karyotype, FISH, mitochondrial DNA and repeat-expansion testing. SNP array may reveal uniparental disomy (PMID 24639906†).

**Diagnostic criteria.** No formal consensus criteria were found. Diagnosis rests on the clinical triad of mandibular hypoplasia, acro-osteolysis or clavicular hypoplasia, and partial lipodystrophy, plus biallelic LMNA variants.

**Differential diagnosis.**
- MONDO:0012074 (mandibuloacral dysplasia with type B lipodystrophy): ZMPSTE24, generalised fat loss, earlier onset, renal disease. "MAD associated with ZMPSTE24 mutations has a more severe phenotype than that associated with LMNA mutations" (PMID 20550970).
- MONDO:0008310 (Hutchinson-Gilford progeria syndrome).
- MONDO:0007906 (familial partial lipodystrophy, Dunnigan type).
- MONDO:0019321 (atypical Werner syndrome), and atypical progeroid syndrome (PMID 19875478).
- MDPL (POLD1) and MADaM (MTX2) (PMID 29208544; PMID 38544690).
- Scleroderma, a reported initial misdiagnosis in a Turkish index patient (PMID 40459373).

**Screening.** Cascade carrier testing in families and founder populations. MADA is not on newborn screening panels.

---

## 11. Outcome / Prognosis

- **Survival.** In a 2026 systematic review with individual-patient data, "MAD-A had no deaths (n=31)", against a median survival of 37.0 years for MAD-B and 16.0 years for HGPS ([López-Vila 2026](https://www.aging-us.com/article/206389), PMID 42329128). A median survival for MADA therefore cannot be estimated. Adults aged 41 and 61 are documented (PMID 41357091; PMID 40459373).
- **Morbidity.** Progressive skeletal deformity, joint contractures, dental problems, and metabolic complications (diabetes, dyslipidaemia, hepatomegaly). Rare complications are severe aortic stenosis requiring intervention, and airway compromise from micrognathia.
- **Prognostic factors.** Genotype is the main one: Arg527Cys, Arg527Leu and Arg471Cys carry a worse course than Arg527His. No validated prognostic biomarkers exist.
- **Quality of life and disability.** No instrument-based data were found.
- **Recovery.** Skeletal and fat changes are not reversible with current care.

---

## 12. Treatment

No disease-modifying therapy is approved, and ClinicalTrials.gov lists no trials for mandibuloacral dysplasia ([query](https://clinicaltrials.gov/api/v2/studies?query.cond=mandibuloacral+dysplasia&pageSize=20)). A treatment systematic review concluded "Treatment recommendations are limited, and very few are variant-based" (PMID 33682723).

| Approach | Evidence in MADA | Ontology terms |
|---|---|---|
| Bisphosphonate (alendronate) | One Ala529Thr patient; clinical effect rated "small" (PMID 33682723, citing PMID 17935239) | CHEBI:2567 (alendronic acid); NCIT:C198585 (Bisphosphonate Therapy) |
| Metabolic management: metformin, insulin, fibrates, diet | Extrapolated from lipodystrophy practice; no MADA trial | CHEBI:6801 (metformin); NCIT:C61612 (Metformin); NCIT:C2271 (Insulin); CHEBI:5001 (fenofibrate); NCIT:C29047 (Fenofibrate) |
| Metreleptin | No MADA-specific data. In LMNA p.T10I progeroid syndrome, "Seven patients received metreleptin therapy for 0.5 to 16 years" with "marked improvement in metabolic complications" (PMID 29267953). A biallelic LMNA p.R584C patient had "only partial improvement" (PMID 41751861) | CHEBI:752900 (metreleptin); NCIT:C170171 (Metreleptin) |
| Transcatheter aortic valve implantation | A 41-year-old "successfully underwent transcatheter aortic valve implantation (TAVI)" (PMID 41357091); another young patient reported (PMID 34317650†) | — |
| Dental, orthodontic, airway and orthopaedic care; physiotherapy | Case-level; tracheostomy in a severe case (PMID 38808865) | NCIT:C64248 (Orthodontic Treatment); NCIT:C15302 (Physical Therapy) |
| Genetic counselling | Standard | NCIT:C15240 (Genetic Counseling) |

**Experimental (preclinical only).**
- **mTOR inhibition.** "treatment with rapamycin efficiently and selectively triggers lysosomal degradation of farnesylated prelamin A" in MADA cells (PMID 25324471†). Everolimus (RAD001) and TGFβ2-neutralising antibody reversed Akt/mTOR activation in osteoblast-like cells (PMID 25823658). Terms: CHEBI:9168 (sirolimus); NCIT:C1212 (Sirolimus); CHEBI:68478 (everolimus); NCIT:C48387 (Everolimus).
- **Statins.** Partial rescue of SUN2 and chromatin organisation in vitro (PMID 22706480). Term: CHEBI:40303 (lovastatin).
- **Farnesyltransferase inhibitor.** Lonafarnib improved MAD-B (ZMPSTE24) cells but "does not correct nuclear defects for cells with lamin A processing-proficient mutations" (PMID 38050983, via search summary), so benefit in MADA is not established. Lonafarnib trials and expanded access (NCT03895528, NCT00916747, NCT00879034, NCT00425607) cover HGPS and progeroid laminopathies and do not list MAD. Terms: CHEBI:47097 (lonafarnib); NCIT:C1829 (Lonafarnib).
- **Anti-inflammatory and gene correction.** In MADA iPSC-MSCs, inflammaging "is mitigated by various FDA-approved MAM-STAT3 upstream inhibitors" or "by correcting R527C mutation with CRISPR/CAS9" (PMID 39661729).
- **Reviews.** Gene editing and antisense strategies for lipodystrophic laminopathies are surveyed in PMID 39125589.

**Pharmacogenomics.** No data were found.

**Treatment algorithm.** None is published. Management is multidisciplinary: the disease "justifies careful clinical evaluation and multidisciplinary care" (PMID 34680903).

---

## 13. Prevention

- **Primary.** Genetic counselling for carrier couples (25% recurrence risk), carrier testing in families and founder communities, and prenatal or preimplantation testing once familial variants are known. These follow standard autosomal recessive practice; no MADA-specific guideline was retrieved.
- **Secondary.** Early molecular diagnosis in children with acro-osteolysis and mandibular hypoplasia (PMID 19764019).
- **Tertiary.** Periodic screening for glucose intolerance, dyslipidaemia and liver involvement; dental and orthopaedic follow-up; echocardiography. These are inferred from the reported complications.
- **Not applicable.** Immunisation, environmental and public-health interventions specific to MADA.

---

## 14. Other Species / Natural Disease

**Orthologues** (NCBI Gene).

| Species | Taxon | Gene ID |
|---|---|---|
| Human | NCBITaxon:9606 (Homo sapiens) | 4000 |
| Mouse | NCBITaxon:10090 (Mus musculus) | 16905 |
| Rat | — | 60374 |
| Zebrafish | NCBITaxon:7955 (Danio rerio) | 195815 |
| Dog | — | 480124 |

**Natural disease.** [OMIA](https://omia.org/results/?search_type=simple&query=LMNA) lists LMNA-related dilated cardiomyopathy in dog (OMIA:002796-9615) and crab-eating macaque (OMIA:002796-9541), and "premature senescence" in rabbit (OMIA:001213-9986) and pig (OMIA:001213-9823). No naturally occurring animal equivalent of MADA is recorded.

**Zoonosis and transmission.** Not applicable.

---

## 15. Model Organisms

- **Transgenic R527H mouse** (D'Apice 2020, PMID 33458588). This overexpression transgenic is not a knock-in.
  - *Findings:* "Bodyweight is slightly affected, while no difference in lifespan was observed in transgenic animals"; "Mild metabolic anomalies and thinning and loss of hairs from the back"; reduced hypodermis; fibroblast prelamin A accumulation.
  - *Recapitulation:* partial, covering skin, fat and mild metabolic features.
  - *Limitations:* no reported acro-osteolysis or mandibular phenotype.
- **Related prelamin A mice (not MADA alleles).** Lmna L648R/L648R mice produce only unprocessed prelamin A (PMID 37885131). In these mice "prelamin A does not appear to cause vascular smooth muscle loss" (PMID 42131919), and craniofacial osteogenic deficiency is reported (PMID 41632539†).
- **MGI.** The [Lmna marker page](https://www.informatics.jax.org/marker/MGI:96794) lists no mouse model annotated to MADA (DOID:0081128).
- **Cellular models.**
  - Patient fibroblasts (PMID 16046620; PMID 22706480).
  - Patient osteoblasts co-cultured with osteoclast precursors (PMID 21419220).
  - U2-OS cells expressing R527H (PMID 25823658).
  - Patient iPSC-derived MSCs with Arg527Cys (PMID 39567511; 37427980; 39661729).
- **Not found.** No zebrafish, Drosophila or organoid model specific to MADA-causing LMNA alleles.

---

## Evidence gaps

- Orphanet prevalence, ICD-10 mapping and the full variant table of the pooled cohort could not be retrieved.
- PMID 12768443 (Cao and Hegele 2003; R471C/R527C compound heterozygote later reclassified as MAD per OMIM) was matched by title only.
- No controlled treatment data, QoL data or natural-history registry exist for MADA.
- The "no deaths" survival finding rests on 31 published patients with unreported follow-up duration.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 65 |
| Resolved | 65 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 24 |
| Quoted claims found in source | 24 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 65 |
| On topic | 56 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 145 |
| Resolved | 136 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 8 |
| Terms whose name was checked | 127 |
| Terms named correctly | 102 |
| Terms named as a **different** term | 1 |
| Terms whose name is worth a second look | 24 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `NCIT:C16164` (1 mention) - the report calls it "Dietary Modification (low fat diet)"; NCIT calls it **Low Fat, High Fiber Diet**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0000347` (2 mentions) - the report calls it "Mandibular hypoplasia / Micrognathia", "Micrognathia"; HP calls it **Micrognathia**, and lists "Mandibular micrognathia" among its other names
- `HP:0000894` (2 mentions) - the report calls it "Hypoplasia of the clavicle"; HP calls it **Short clavicles**, and lists "Hypoplastic clavicles" among its other names
- `HP:0001870` (2 mentions) - the report calls it "Acroosteolysis"; HP calls it **Acroosteolysis of distal phalanges (feet)**
- `HP:0009839` (2 mentions) - the report calls it "Osteolysis of distal phalanges"; HP calls it **Osteolytic defects of the distal phalanges of the hand**, and lists "Acroosteolysis of distal phalanges" among its other names
- `HP:0009003` (1 mention) - the report calls it "Increased truncal adipose tissue"; HP calls it **Increased subcutaneous truncal adipose tissue**
- `HP:0004334` (2 mentions) - the report calls it "Atrophic skin"; HP calls it **Dermal atrophy**, and lists "Atrophic skin" among its other names
- `HP:0000270` (2 mentions) - the report calls it "Delayed closure of cranial sutures"; HP calls it **Delayed cranial suture closure**
- `HP:0000444` (2 mentions) - the report calls it "Beaked nose / Convex nasal ridge"; HP calls it **Convex nasal ridge**
- `HP:0000520` (2 mentions) - the report calls it "Prominent eyes / Proptosis", "Proptosis"; HP calls it **Proptosis**, and lists "Prominent eyes" among its other names
- `HP:0006323` (1 mention) - the report calls it "Premature loss of teeth"; HP calls it **Premature loss of primary teeth**, and lists "Premature loss of baby teeth" among its other names
- `HP:0002164` (1 mention) - the report calls it "Bulbous finger tips / Nail dysplasia"; HP calls it **Nail dysplasia**
- `HP:0100324` (1 mention) - the report calls it "Sclerodermatous skin"; HP calls it **Scleroderma**
- `GO:0071586` (2 mentions) - the report calls it "prelamin A processing (via "CAAX-box protein processing")", "CAAX-box protein processing"; GO calls it **CAAX-box protein processing**
- `GO:0007179` (2 mentions) - the report calls it "TGF-beta receptor signaling pathway", "transforming growth factor beta receptor signaling pathway"; GO calls it **transforming growth factor beta receptor signaling pathway**, and lists "TGF-beta receptor signaling pathway" among its other names
- `CL:0000136` (2 mentions) - the report calls it "adipocyte (fat cell)", "adipocyte"; CL calls it **adipocyte**, and lists "adipose cell" among its other names
- `CL:0000359` (1 mention) - the report calls it "vascular smooth muscle cell"; CL calls it **vascular associated smooth muscle cell**, and lists "vascular smooth muscle cell" among its other names
- `UBERON:0000946` (2 mentions) - the report calls it "heart valve", "cardiac valve"; UBERON calls it **cardiac valve**, and lists "heart valve" among its other names
- `CHEBI:9168` (2 mentions) - the report calls it "sirolimus (rapamycin)", "sirolimus"; CHEBI calls it **sirolimus**, and lists "sirolimusum" among its other names
- `CHEBI:40303` (2 mentions) - the report calls it "mevinolin (lovastatin)", "lovastatin"; CHEBI calls it **lovastatin**
- `NCIT:C2271` (2 mentions) - the report calls it "Insulin (therapeutic)"; NCIT calls it **Insulin**
- `NCIT:C64248` (2 mentions) - the report calls it "Orthodontic procedure"; NCIT calls it **Orthodontic Treatment**, and lists "Orthodon Procedure" among its other names
- `NCIT:C198585` (2 mentions) - the report calls it "Bisphosphonate"; NCIT calls it **Bisphosphonate Therapy**
- `NCIT:C197789` (1 mention) - the report calls it "Heart valve replacement"; NCIT calls it **Presence of Other Heart-Valve Replacement**
- `MONDO:0007906` (2 mentions) - the report calls it "familial partial lipodystrophy type 2 (Dunnigan)", "familial partial lipodystrophy, Dunnigan type"; MONDO calls it **familial partial lipodystrophy, Dunnigan type**, and lists "familial partial lipodystrophy type 2" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0000347` - called "Mandibular hypoplasia / Micrognathia", "Micrognathia"
- `HP:0000520` - called "Prominent eyes / Proptosis", "Proptosis"
- `GO:0071586` - called "prelamin A processing (via "CAAX-box protein processing")", "CAAX-box protein processing"
- `GO:0007179` - called "TGF-beta receptor signaling pathway", "transforming growth factor beta receptor signaling pathway"
- `CL:0000136` - called "adipocyte (fat cell)", "adipocyte"
- `UBERON:0001105` - called "clavicle", "clavicle bone"
- `UBERON:0000946` - called "heart valve", "cardiac valve"
- `UBERON:0000982` - called "joint (skeletal joint)", "skeletal joint"
- `CHEBI:9168` - called "sirolimus (rapamycin)", "sirolimus"
- `CHEBI:40303` - called "mevinolin (lovastatin)", "lovastatin"
- `MONDO:0007906` - called "familial partial lipodystrophy type 2 (Dunnigan)", "familial partial lipodystrophy, Dunnigan type"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `EXT_ID:34680903` (3 mentions)
- `ORPHA:90153` (1 mention)
- `ORPHA:2457` (1 mention)
- `DOID:0081128` (2 mentions), reported as "Disease Ontology"
- `OMIM:248370` (3 mentions)
- `OMIA:002796` (2 mentions)
- `OMIA:001213` (2 mentions)
- `MGI:96794` (2 mentions)
