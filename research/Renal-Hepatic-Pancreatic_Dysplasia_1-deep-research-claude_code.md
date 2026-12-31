---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-10T15:57:00.108696'
end_time: '2026-12-10T16:03:06.709413'
duration_seconds: 366.6
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Renal-Hepatic-Pancreatic Dysplasia 1
  mondo_id: MONDO:0008833
  category: Mendelian
  causal_genes: NPHP3
  omim_id: OMIM:208540
  synonyms: renal-hepatic-pancreatic dysplasia type 1; NPHP3 renal-hepatic-pancreatic
    dysplasia; renal-hepatic-pancreatic dysplasia caused by mutation in NPHP3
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
  web_search_requests: 6
  num_turns: 1
  total_cost_usd: 1.05425704
  session_id: 66407cbf-dfa5-4616-90b3-3a429da9f885
  stop_reason: end_turn
  tool_calls: 107
  retrieval_calls: 107
  assistant_text_blocks: 12
citation_count: 28
reference_validation:
  total_references: 21
  verified: 21
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 1
  quotes_valid: 1
  relevance_assessed: 21
  on_topic: 13
  validator_version: 0.8.0
term_validation:
  total_terms: 76
  verified: 73
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 68
  labels_matching: 64
  labels_variant: 4
  not_configured: 2
  not_configured_terms:
  - EXT_ID:36253741
  - ORPHA:294415
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Renal-Hepatic-Pancreatic Dysplasia 1
- **MONDO ID:** MONDO:0008833 (if available)
- **Causal gene(s):** NPHP3
- **OMIM:** OMIM:208540
- **Synonyms:** renal-hepatic-pancreatic dysplasia type 1; NPHP3 renal-hepatic-pancreatic dysplasia; renal-hepatic-pancreatic dysplasia caused by mutation in NPHP3
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Renal-Hepatic-Pancreatic Dysplasia 1** covering all of the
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

I'm moving to web search because PubMed's direct query tool was blocked. Next I'll find the primary NPHP3 / renal-hepatic-pancreatic dysplasia papers.

I'll run the OLS4 searches in batches, starting with the HP terms.

I've started two background lookups: one is pulling abstracts for the main case reports, and the other is checking ontology term IDs. I'll write the report once both return.

The batch response was cut off after 5 of the 13 records, and the rest came back as a model-written summary that also contradicts the verbatim text. I'll fetch the 8 unread PMIDs individually, using the template you gave.

I'm still waiting on the two background lookups (case-report abstracts and ontology IDs). The report will follow when they finish.

The HP exact-match pass is done. "Ductal plate malformation" returned nothing, so I'm retrying it without exact=true alongside the MONDO terms.

Next batch: UBERON, NCBITaxon, NCIT, CHEBI, and the HGNC/NPHP3 lookups.

Two individual fetches timed out (32714619 and 23686967). A timeout allows one retry, so I'll retry those two.

All 69 queries resolved, with one fallback (Ductal plate malformation). Every ID below appears in the OLS4 or genenames responses. Unless noted, the label matched the query exactly.

**HP** (ontology=hp)

| Query | CURIE | Label | Note |
|---|---|---|---|
| Multicystic kidney dysplasia | HP:0000003 | Multicystic kidney dysplasia | |
| Hepatic fibrosis | HP:0001395 | Hepatic fibrosis | |
| Pancreatic fibrosis | HP:0100732 | Pancreatic fibrosis | |
| Pancreatic cysts | HP:0001737 | Pancreatic cysts | |
| Situs inversus totalis | HP:0001696 | Situs inversus totalis | |
| Polydactyly | HP:0010442 | Polydactyly | |
| Postaxial polydactyly | HP:0100259 | Postaxial polydactyly | |
| Potter facies | HP:0002009 | Potter facies | |
| Pulmonary hypoplasia | HP:0002089 | Pulmonary hypoplasia | |
| Oligohydramnios | HP:0001562 | Oligohydramnios | |
| Dandy-Walker malformation | HP:0001305 | Dandy-Walker malformation | |
| Abnormal heart morphology | HP:0001627 | Abnormal heart morphology | |
| Polymicrogyria | HP:0002126 | Polymicrogyria | |
| Stage 5 chronic kidney disease | HP:0003774 | Stage 5 chronic kidney disease | |
| Enlarged kidney | HP:0000105 | Enlarged kidney | |
| Biliary tract abnormality | HP:0001080 | Biliary tract abnormality | |
| Hepatic cysts | HP:0001407 | Hepatic cysts | |
| Neonatal death | HP:0003811 | Neonatal death | |
| Autosomal recessive inheritance | HP:0000007 | Autosomal recessive inheritance | |
| Intrahepatic cholestasis | HP:0001406 | Intrahepatic cholestasis | |
| Renal cyst | HP:0000107 | Renal cyst | |
| Bile duct proliferation | HP:0001408 | Bile duct proliferation | |
| Hypoplastic pancreas | HP:0002594 | Pancreatic hypoplasia | Matched via exact synonym "Hypoplastic pancreas"; the label is different |
| Preauricular pit | HP:0004467 | Preauricular pit | |
| Chronic kidney disease | HP:0012622 | Chronic kidney disease | |
| Ductal plate malformation | HP:0006563 | Malformation of the hepatic ductal plate | No exact match; found without exact=true. Next hit: HP:0025519 "Multiple biliary hamartomas" |
| Jaundice | HP:0000952 | Jaundice | |
| Polyuria | HP:0000103 | Polyuria | |
| Failure to thrive | HP:0001508 | Failure to thrive | |

**MONDO**

| Query | CURIE | Label | Note |
|---|---|---|---|
| renal-hepatic-pancreatic dysplasia 1 | MONDO:0008833 | renal-hepatic-pancreatic dysplasia 1 | |
| renal-hepatic-pancreatic dysplasia | MONDO:0017417 | renal-hepatic-pancreatic dysplasia | |
| nephronophthisis 3 | MONDO:0011456 | nephronophthisis 3 | |
| Meckel syndrome, type 7 | MONDO:0009966 | NPHP3-related Meckel-like syndrome | Matched via exact synonym "Meckel syndrome type 7" (no comma) |

**GO**

| Query | CURIE | Label | Note |
|---|---|---|---|
| cilium | GO:0005929 | cilium | |
| ciliary inversin compartment | GO:0097543 | ciliary inversin compartment | |
| non-motile cilium assembly | GO:1905515 | non-motile cilium assembly | |
| negative regulation of canonical Wnt signaling pathway | GO:0090090 | negative regulation of canonical Wnt signaling pathway | |
| determination of left/right symmetry | GO:0007368 | determination of left/right symmetry | |
| establishment of planar polarity | GO:0001736 | establishment of planar polarity | |
| kidney development | GO:0001822 | kidney development | |
| ciliary base | GO:0097546 | ciliary base | |

**CL**

| Query | CURIE | Label | Note |
|---|---|---|---|
| kidney epithelial cell | CL:0002518 | kidney epithelial cell | |
| cholangiocyte | CL:1000488 | cholangiocyte | |
| pancreatic ductal cell | CL:0002079 | pancreatic ductal cell | |
| epithelial cell of proximal tubule | CL:0002306 | epithelial cell of proximal tubule | |
| hepatic stellate cell | CL:0000632 | hepatic stellate cell | |
| kidney collecting duct cell | CL:1001225 | kidney collecting duct cell | |

**UBERON**

| Query | CURIE | Label | Note |
|---|---|---|---|
| kidney | UBERON:0002113 | kidney | |
| liver | UBERON:0002107 | liver | |
| pancreas | UBERON:0001264 | pancreas | |
| intrahepatic bile duct | UBERON:0003704 | intrahepatic bile duct | |
| pancreatic duct | UBERON:0007329 | pancreatic duct | Also returned UBERON:0001064 "ventral pancreatic duct" |
| renal tubule | UBERON:0009773 | renal tubule | Also returned UBERON:0001231 "nephron tubule" |
| heart | UBERON:0000948 | heart | |
| brain | UBERON:0000955 | brain | |
| lung | UBERON:0002048 | lung | |

**NCBITaxon**

| Query | CURIE | Label |
|---|---|---|
| Homo sapiens | NCBITaxon:9606 | Homo sapiens |
| Mus musculus | NCBITaxon:10090 | Mus musculus |
| Xenopus laevis | NCBITaxon:8355 | Xenopus laevis |
| Danio rerio | NCBITaxon:7955 | Danio rerio |

**NCIT**

| Query | CURIE | Label | Note |
|---|---|---|---|
| Kidney Transplantation | NCIT:C15265 | Kidney Transplantation | |
| Liver Transplantation | NCIT:C15271 | Liver Transplantation | |
| Dialysis | NCIT:C15221 | Dialysis | Also returned NCIT:C149433 "Dialysis Method of Administration" |
| Peritoneal Dialysis | NCIT:C15297 | Peritoneal Dialysis | |
| Genetic Counseling | NCIT:C15240 | Genetic Counseling | |
| Hemodialysis | NCIT:C15248 | Hemodialysis | Also returned NCIT:C38200 "Administration via Hemodialysis" |

**CHEBI**

| Query | CURIE | Label | Note |
|---|---|---|---|
| tolvaptan | CHEBI:32246 | tolvaptan | |
| methylprednisolone | CHEBI:6888 | 6alpha-methylprednisolone | Not an exact label match. It is a stereoisomer that matched through the related synonym "methylprednisolone". The parent methylprednisolone was not in these results and was not searched |

**HGNC**

| Query | ID | Label | Note |
|---|---|---|---|
| NPHP3 (OLS, hgnc) | hgnc:7907 | NPHP3 | Description: "nephrocystin 3" |

The HGNC REST record (https://rest.genenames.org/fetch/symbol/NPHP3, JSON-compatible XML returned; the request asked for JSON, and the server sent text/xml) gives symbol NPHP3, hgnc_id HGNC:7907, name "nephrocystin 3", entrez_id 27031, ensembl_gene_id ENSG00000113971, omim_id 608002, and status Approved.

Pages read: the OLS4 search endpoint at https://www.ebi.ac.uk/ols4/api/search with the query and ontology parameters from your list, plus the HGNC REST URL above. The fallback query for Ductal plate malformation used the same endpoint without exact=true.

The ontology lookups are back, and all the IDs are confirmed. The case-report abstracts are still being fetched in the background.

All 13 records were retrieved. The batch URL was truncated, so I got the 5 records in its readable part directly and fetched the other 8 individually. Abstracts are summarized rather than reproduced in full, because this source is not pre-approved and I am limited to short quotes.

Two problems with the batch response: it was cut at about 45% of its text, and the model-written summary of the rest was unreliable. It said `hitCount` was missing (the raw JSON has `"hitCount":13`), called the first record truncated (it is complete), and gave records 2 to 9 without a verbatim source. I did not use that summary; the individual fetches below supersede it.

**Records (all 13 hits; each record's metadata comes from its own JSON)**

| PMID | First author | Journal | Year | Title |
|---|---|---|---|---|
| 42613169 | Rajput M | Gut | 2026 | Ciliogenic pancreatopathy reveals a link between ciliopathies and exocrine pancreatic disease. |
| 41898549 | Du X | Int J Mol Sci | 2026 | Renal Tubule-Specific Deletion of Nephrocystin 3 (Nphp3) Causes Infantile Nephronophthisis-like Phenotypes in Mice. |
| 36756677 | Gunther K | Mol Genet Genomic Med | 2023 | Renal-hepatic-pancreatic dysplasia type 2: Perinatal lethal condition or a multisystemic disorder with variable expressivity. |
| 36253741 | Zhu H | BMC Pediatr | 2022 | Renal-hepatic-pancreatic dysplasia-1 with a novel NPHP3 genotype: a case report and review of the literature. |
| 33129895 | Jordan P | Kidney International (per batch summary; not confirmed) | 2020 per DOI (not confirmed) | Bi-allelic pathogenic variations in DNAJB11 cause Ivemark II syndrome, a renal-hepatic-pancreatic dysplasia. |
| 32714619 | Sharma S | J Pediatr Genet | 2020 | Failure to Thrive, Jaundice, and Polyuria in Early Infancy: Common Presentation with an Uncommon Lethal Etiology. |
| 32341812 | Cagan Appak Y | J Pediatr Genet | 2020 | Renal-Hepatic-Pancreatic Dysplasia: An Ultra-Rare Ciliopathy with a Novel NPHP3 Genotype. |
| 30734414 | Inaguma Y | Pediatr Int | 2019 | Renal-hepatic-pancreatic dysplasia-1 diagnosed on comprehensive gene analysis. |
| 23686967 | Copelovitch L | Am J Med Genet A | 2013 | Renal-hepatic-pancreatic dysplasia: a sibship with skeletal and central nervous system anomalies and NPHP3 mutation. |
| 23438674 | Kapur RP | Pediatr Dev Pathol | 2013 | Placental mesenchymal dysplasia and fetal renal-hepatic-pancreatic dysplasia: androgenetic-biparental mosaicism and pathogenesis of an autosomal recessive disorder. |
| 17593545 | Schrader KA | Am J Med Genet A | 2007 | Renal-hepatic-pancreatic dysplasia: an autosomal recessive condition that is not linked to the PKHD1 gene on chromosome 6p21.1-p12. |
| 17605805 | Vankalakunti M | Diagn Pathol | 2007 | Renal-hepatic-pancreatic dysplasia syndrome (Ivemark's syndrome). |
| 12872122 | Olbrich H | Nat Genet | 2003 | Mutations in a novel gene, NPHP3, cause adolescent nephronophthisis, tapeto-retinal degeneration and hepatic fibrosis. |

**Abstract content (summarized, not verbatim)**

- **42613169 (Rajput, Gut 2026):** Pancreatic cysts have been described in ciliopathies, and the authors propose "ciliogenic pancreatopathy." In 341 paediatric-onset pancreatic-anomaly patients, HNF1B and NPHP3 mutations were found in patients with renal and pancreatic dysfunction. Nphp3 mutant mice show acinar atrophy, adipopancreatosis and moderate inflammation. Dixon-MRI showed higher pancreatic fat in HNF1B and NPHP3 patients. No individual HGVS variants are given in the abstract. The authors suggest patients with ciliopathy mutations, especially with kidney disease, be evaluated for this pancreatic condition, since exocrine insufficiency may affect renal function or kidney graft outcome.
- **41898549 (Du, IJMS 2026):** Renal tubule-specific Nphp3 knockout mice (Cdh16-Cre; Nphp3flox/flox) have a lifespan of 5 to 8 weeks, early cysts, progressive interstitial fibrosis and reduced kidney function. Tolvaptan and the MEK inhibitor CI-1040 reduced cyst growth. The outcome reported is mouse survival, not human outcome.
- **36756677 (Gunther, MGGM 2023):** A review of 17 published RHPD2 patients plus one new case. Thirteen died in the perinatal period (pregnancy to one year). Of four who lived past one year, one died at 5 years of renal failure and one at 30 months of liver and kidney failure. Two were alive at one year and 13 years. Two had transplantation, one with long-term survival.
- **36253741 (Zhu, BMC Pediatr 2022):** A male newborn with RHPD1 carried compound heterozygous NPHP3 variants: c.1761G > A (p.W587*) and c.69delC (p.Gly24Ala24*11, as written in the record). He died at 34 hours of life from respiratory insufficiency.
- **33129895 (Jordan, Kidney Int):** Biallelic DNAJB11 variants cause Ivemark II syndrome, a severe fetal disease. The abstract describes enlarged cystic kidneys, pancreatic and liver involvement, and elongated primary cilia. No NPHP3 variant is involved in this record.
- **32714619 (Sharma, 2020):** A 5-month-old girl from a consanguineous family had polyuria, failure to thrive, impaired renal function and neonatal hepatitis. Exome testing found homozygous NPHP3 c.1985+5G>A. The author notes diagnostic delay in the region.
- **32341812 (Cagan Appak, 2020):** A female infant had hepatomegaly, cholestasis and raised transaminases and carried a homozygous NPHP3 c.2975C>T variant, the first description of this genotype. The patient was being monitored for possible combined renal and liver transplantation.
- **30734414 (Inaguma, Pediatr Int 2019):** No abstract in the record. The title identifies RHPD1 diagnosed by comprehensive gene analysis.
- **23686967 (Copelovitch, 2013):** Five sibs: three with fatal RHPD, and two pregnancies ended in early abortion. Two survivors lived 15 and 58 days and had compound heterozygous novel NPHP3 frameshift variants (HGVS not given). Some sibs had skeletal and brain anomalies.
- **23438674 (Kapur, 2013):** A pregnancy with androgenetic-biparental mosaicism and placental mesenchymal dysplasia. The authors propose a paternally transmitted recessive mechanism. Coding-sequence analysis of NPHP3 found no mutations.
- **17593545 (Schrader, 2007):** No abstract in the record. The title states the condition is autosomal recessive and not linked to PKHD1.
- **17605805 (Vankalakunti, 2007):** Two unrelated stillborn cases with typical microscopic RHPD features; one also had lymphangiectasia. The authors recommend perinatal autopsy.
- **12872122 (Olbrich, Nat Genet 2003):** NPHP3 is identified as encoding a protein that interacts with nephrocystin. Mutations are described in families with isolated nephronophthisis and with hepatic fibrosis or tapetoretinal degeneration. A homozygous missense mutation in mouse Nphp3 is likely responsible for the pcy phenotype. No individual HGVS variant is given in the abstract.

**Gaps**
- Verbatim abstract text is not included, because this source is not pre-approved and the quote limit applies.
- For 33129895, the journal and year were not in the readable part of the batch response. The 2020 year is inferred from the DOI (10.1016/j.kint.2020.09.029), and "Kidney International" is taken from the unreliable batch summary. Both need confirmation.
- For 33129895 and 42613169, the first author and title were read from the verbatim batch text, and the other metadata for these two comes from the same text.

**URLs read**
- Batch: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:36253741%20OR%20EXT_ID:32341812%20OR%20EXT_ID:30734414%20OR%20EXT_ID:23686967%20OR%20EXT_ID:32714619%20OR%20EXT_ID:23438674%20OR%20EXT_ID:17593545%20OR%20EXT_ID:41898549%20OR%20EXT_ID:17605805%20OR%20EXT_ID:42613169%20OR%20EXT_ID:12872122%20OR%20EXT_ID:36756677%20OR%20EXT_ID:33129895&resultType=core&format=json&pageSize=25
- Individual, using the template you gave, for 32341812, 30734414, 23438674, 17593545, 17605805, 12872122, 32714619 and 23686967 (32714619 and 23686967 each needed one retry after a timeout).

# Renal-Hepatic-Pancreatic Dysplasia 1 (RHPD1; NPHP3-related): Research Report

**How this report was compiled.** This report is about MONDO:0008833 (renal-hepatic-pancreatic dysplasia 1), OMIM 208540, which is caused by **biallelic pathogenic variants in *NPHP3*** (HGNC:7907, "nephrocystin 3"). The sources were web search, Europe PMC metadata and abstracts, the PMC full text of two key papers, EBI OLS4 for ontology IDs, and the HGNC REST service.
- **Paraphrased evidence.** PubMed pages and some publisher pages blocked automated access. Most abstract content below is therefore paraphrased from Europe PMC or PMC records, not quoted.
- **Verbatim quotes.** Direct quotes appear only where the exact text was retrieved: Bergmann 2008 and Olbrich 2003.
- **No database queries.** ClinVar, gnomAD, CTD, GEO, ClinicalTrials.gov and OMIA were not queried directly. Sections that depend on them are marked as such.

---

## 1. Disease Information

**Overview.** RHPD1 is an autosomal recessive ciliopathy with three core lesions:
- cystic dysplasia of the kidneys;
- ductal plate malformation of the liver, with hepatic fibrosis;
- dysplasia or fibrosis of the pancreas, with cysts.

It is usually lethal in the perinatal period, but some children survive. Laterality defects and other congenital anomalies are often present. The first gene identified for RHPD was *NPHP3*.
- **Bergmann et al. 2008 ([PMID 18371931](https://pubmed.ncbi.nlm.nih.gov/18371931/); [PMC2427297](https://pmc.ncbi.nlm.nih.gov/articles/PMC2427297/)).** Reported *NPHP3* variants in RHPD and in Meckel-like fetuses.
- **Fiskerstrand et al. 2010, J Mol Diagn ([PMID 20007846](https://pmc.ncbi.nlm.nih.gov/articles/PMC2797727)).** Found the same gene independently in a consanguineous family, using SNP-array homozygosity mapping.

**Identifiers**
| Resource | ID |
|---|---|
| MONDO | MONDO:0008833 (renal-hepatic-pancreatic dysplasia 1). Parent group: MONDO:0017417 (renal-hepatic-pancreatic dysplasia) |
| OMIM | 208540 (phenotype); gene *NPHP3* is OMIM 608002 (from the HGNC record) |
| Orphanet | ORPHA:294415, "Renal-hepatic-pancreatic dysplasia" (Ivemark II). This is the group entry; see [MedGen](https://https.ncbi.nlm.nih.gov/medgen/382215) and [Phenodis](https://iegext02.helmholtz-munich.de/phenodis/disease/show/4055) |
| ICD-10 / ICD-11 / MeSH | No disease-specific code was retrieved, so none is given |

**Synonyms:** renal-hepatic-pancreatic dysplasia type 1; Ivemark II syndrome (shared with other genes in the RHPD group); NPHP3-related RHPD.

**Allelic and related entities**
- **Same gene (*NPHP3*):**
  - Nephronophthisis 3: MONDO:0011456 (nephronophthisis 3), OMIM 604387.
  - Meckel syndrome type 7: MONDO:0009966 (NPHP3-related Meckel-like syndrome), OMIM 267010. Source: [Genomics England PanelApp](https://panelapp.genomicsengland.co.uk/panels/150/gene/NPHP3/).
- **Other genes in the RHPD group (genetic heterogeneity):**
  - RHPD2 is caused by *NEK8* ([PMID 36756677](https://europepmc.org/abstract/MED/36756677)).
  - *DNAJB11* also causes Ivemark II syndrome (Jordan et al., [PMID 33129895](https://europepmc.org/abstract/MED/33129895)).

**Data source type.** All information comes from aggregated case reports, case series and disease-level resources (OMIM, Orphanet, MedGen). No EHR or registry cohorts exist.

## 2. Etiology

- **Cause.** The disease is purely genetic. It is caused by biallelic loss-of-function or hypomorphic *NPHP3* variants, inherited in an autosomal recessive pattern ([PMID 18371931](https://pubmed.ncbi.nlm.nih.gov/18371931/); [PMID 20007846](https://pmc.ncbi.nlm.nih.gov/articles/PMC2797727)).
- **Genetic risk factors**
  - Both parents must be carriers.
  - Consanguinity is common in reported families. Examples are the consanguineous Turkish family F806 (Bergmann 2008) and parents who were double fourth cousins (Fiskerstrand 2010).
  - Before *NPHP3* was identified, Schrader et al. 2007 showed the condition was autosomal recessive and not linked to *PKHD1* ([PMID 17593545](https://europepmc.org/abstract/MED/17593545)).
- **Severity spectrum.** Severity appears to follow allele severity across the *NPHP3* disease range.
  - In mice, a hypomorphic allele (*pcy*) causes cystic kidney disease only. Complete loss causes laterality defects and embryonic lethality (Bergmann 2008).
  - In humans, this implies that biallelic truncating variants produce the severe RHPD and Meckel-like end of the spectrum, while milder alleles produce juvenile or adolescent nephronophthisis. This is an **inference** from mouse and human genotype data, not a formally demonstrated genotype–phenotype rule.
- **Modifier genes, protective factors, environmental risk factors, gene–environment interactions.** None have been reported for RHPD1.
- **Non-*NPHP3* RHPD phenocopies.** Kapur et al. 2013 described fetal RHPD with placental mesenchymal dysplasia and androgenetic-biparental mosaicism, in which no *NPHP3* coding mutations were found ([PMID 23438674](https://europepmc.org/abstract/MED/23438674)).

## 3. Phenotypes

Frequencies are qualitative. The literature consists of fewer than about 20 molecularly confirmed *NPHP3*-RHPD cases across the reports cited here.

| Phenotype | HPO | Type / onset | Evidence |
|---|---|---|---|
| Cystic or multicystic dysplastic kidneys | HP:0000003 (Multicystic kidney dysplasia); HP:0000107 (Renal cyst); HP:0000105 (Enlarged kidney) | Sign; prenatal/congenital; near-universal | Bergmann 2008, families F806, F888; Fiskerstrand 2010 |
| Ductal plate malformation | HP:0006563 (Malformation of the hepatic ductal plate) | Histopathology; congenital; near-universal | Bergmann 2008; Fiskerstrand 2010 |
| Hepatic fibrosis or portal fibrosis | HP:0001395 (Hepatic fibrosis) | Congenital, progressive | Fiskerstrand 2010 (portal fibrosis with bile-duct paucity) |
| Pancreatic fibrosis, dysplasia or cysts | HP:0100732 (Pancreatic fibrosis); HP:0001737 (Pancreatic cysts) | Congenital | Bergmann 2008; Fiskerstrand 2010 |
| Liver cysts | HP:0001407 (Hepatic cysts) | Congenital | F888 (Bergmann 2008) |
| Situs inversus or heterotaxy | HP:0001696 (Situs inversus totalis) | Congenital; frequent | Bergmann 2008 (F960); Fiskerstrand 2010 (fetus) |
| Structural heart defects | HP:0001627 (Abnormal heart morphology) | Congenital; variable | Bergmann 2008 (F806 aortic stenosis; F888) |
| CNS malformations | HP:0001305 (Dandy-Walker malformation); HP:0002126 (Polymicrogyria) | Congenital; occasional | Bergmann 2008 (F806); Fiskerstrand 2010 (polymicrogyria of the cingulate gyri); Copelovitch 2013 ([PMID 23686967](https://europepmc.org/abstract/MED/23686967)) |
| Polydactyly | HP:0100259 (Postaxial polydactyly) | Congenital; occasional | Bergmann 2008 (F960) |
| Preauricular fistulas or pits | HP:0004467 (Preauricular pit) | Occasional | Bergmann 2008 (F960) |
| Skeletal anomalies | No term assigned | Occasional | Copelovitch 2013 |
| Oligohydramnios sequence | HP:0001562 (Oligohydramnios); HP:0002009 (Potter facies); HP:0002089 (Pulmonary hypoplasia) | Prenatal; severe | Fiskerstrand 2010, case 1 |
| Neonatal death | HP:0003811 (Neonatal death) | Neonatal; common | Fiskerstrand 2010 (death on day 1); Zhu 2022 (death at 34 hours, [PMID 36253741](https://europepmc.org/abstract/MED/36253741)) |
| Cholestasis, jaundice | HP:0001406 (Intrahepatic cholestasis); HP:0000952 (Jaundice) | Infantile | Cagan Appak 2020 ([PMID 32341812](https://europepmc.org/abstract/MED/32341812)); Sharma 2020 ([PMID 32714619](https://europepmc.org/abstract/MED/32714619)) |
| Polyuria, failure to thrive | HP:0000103 (Polyuria); HP:0001508 (Failure to thrive) | Infantile, in survivors | Sharma 2020 |
| Progressive CKD to ESKD | HP:0012622 (Chronic kidney disease); HP:0003774 (Stage 5 chronic kidney disease) | Childhood or adolescence, in survivors | Bergmann 2008: family F917, ESKD at 17; family F960 |
| Pancreatic hypoplasia or exocrine changes | HP:0002594 (Pancreatic hypoplasia) | Variable | Rajput 2026, Gut ([PMID 42613169](https://europepmc.org/abstract/MED/42613169)): increased pancreatic fat on Dixon-MRI in *NPHP3* patients |

**Quality of life.** No QoL instruments or data have been reported. The burden in survivors comes from dialysis or transplantation and from chronic liver disease.

## 4. Genetic and Molecular Information

**Gene.** *NPHP3*, HGNC:7907 (NPHP3). Chromosome 3q21–q22. NCBI Gene 27031; Ensembl ENSG00000113971.
- It encodes nephrocystin-3, a 1,330-amino-acid protein. Olbrich 2003 states: "Here we report the identification of NPHP3, encoding a novel 1,330-amino acid protein that interacts with nephrocystin" ([PMID 12872122](https://www.nature.com/articles/ng1216)).

**Reported RHPD1 and severe-spectrum variants**

| Variant (as reported) | Type | Zygosity | Phenotype | Source |
|---|---|---|---|---|
| c.2694-1_2del (written as c.2694-2_2694-1delAG in Fiskerstrand) | Splice acceptor, intron 19. A cryptic splice site inserts 19 bp and creates a premature stop | Homozygous | Meckel-like; RHPD | Bergmann 2008, F806 (Turkish); Fiskerstrand 2010 (Norwegian) |
| c.1729C>T, p.Arg577* | Nonsense | Homozygous | Perinatal-lethal RHPD with cardiac defects | Bergmann 2008, F888 |
| c.2918G>A, p.Arg973Gln + c.3340C>T, p.Gln1114* | Missense + nonsense | Compound heterozygous | RHPD; survivor had ESKD at 17 and combined liver–kidney transplant | Bergmann 2008, F917 (Swiss) |
| c.1985+5G>A | Splice donor, intron 13 | Homozygous | Glomerulocystic kidneys, situs inversus totalis, polydactyly; liver–kidney transplant at age 4 | Bergmann 2008, F960; also Sharma 2020 (infant from a consanguineous family) |
| c.1761G>A, p.Trp587* + c.69delC | Nonsense + frameshift | Compound heterozygous | Death at 34 hours | Zhu 2022 ([PMID 36253741](https://europepmc.org/abstract/MED/36253741)) |
| c.2975C>T | Missense | Homozygous | Infantile cholestasis | Cagan Appak 2020 |
| Two frameshift variants (HGVS not in abstract) | Frameshift | Compound heterozygous | Sibship with skeletal and CNS anomalies; survival 15 and 58 days | Copelovitch 2013 |

**Other variant properties**
- **Origin and mechanism.** All variants are germline. The functional consequence is loss of function or hypomorphism (Bergmann 2008).
- **Not retrieved.**
  - ACMG/ClinVar classifications.
  - gnomAD allele frequencies.
  - Somatic data. COSMIC is not relevant.
- **Modifiers, epigenetics, chromosomal abnormalities.** None reported. *NPHP3* deletions are described in adult-onset nephronophthisis ([PMID 38617907](https://europepmc.org/abstract/MED/38617907)), not in RHPD.
- **Possible recurrent allele.** The intron-19 acceptor deletion was found in two unrelated families, one Turkish and one Norwegian. Whether this reflects recurrence or a founder effect is **unknown**.

## 5. Environmental Information

There are no known environmental, lifestyle or infectious contributors. The disease is fully genetic. Not applicable.

## 6. Mechanism and Pathophysiology

**Causal chain**
1. **Biallelic *NPHP3* truncating, splice or missense variants** lead to absent or severely reduced nephrocystin-3.
   - Fiskerstrand 2010 showed this in human tissue: nephrocystin-3 immunostaining was absent or very weak in affected kidney tubules.
2. **Loss of nephrocystin-3 from the primary cilium's inversin compartment** disrupts the ciliary signaling complex it forms with inversin.
   - Bergmann 2008: "nephrocystin-3 directly interacts with inversin and can inhibit like inversin canonical Wnt signaling."
   - NPHP3 also binds nephrocystin-1 (Olbrich 2003).
3. **The mechanism then branches** (step 3a through the Wnt-PCP balance, step 3b at the embryonic node):
   - **3a. Wnt/PCP imbalance** results in loss of inhibition of canonical Wnt signaling and defective planar cell polarity.
     - Bergmann 2008: "nephrocystin-3 deficiency leads in Xenopus laevis to typical planar cell polarity defects." This is a model-organism finding, specifically convergent-extension defects.
   - **3b. Defective left–right patterning at the embryonic node.** *Nphp3* is expressed in the node (Olbrich 2003). Complete loss results in "situs inversus, congenital heart defects, and embryonic lethality in mice" (Bergmann 2008).
4. **Step 3a leads to abnormal tubulogenesis and duct morphogenesis.** The result is cystic dysplasia of the kidney, ductal plate malformation in the liver, and pancreatic ductal cysts. This link is **inferred** from shared ciliary-PCP models. Cilia are present, but mutant mouse tubules show elongated cilia (Bergmann 2008 data).
5. **Secondary steps.** Cyst-lining epithelium proliferates. In models, cyst growth depends on vasopressin/cAMP and MEK/ERK signaling:
   - V2 antagonists reduce cysts in *pcy* mice (Gattone 2003, [PMID 14502283](https://read.qxmd.com/read/14502283/inhibition-of-renal-cystic-disease-development-and-progression-by-a-vasopressin-v2-receptor-antagonist)).
   - Tolvaptan and CI-1040 reduce cysts in tubule-specific *Nphp3* knockout mice ([PMID 41898549](https://europepmc.org/abstract/MED/41898549)).
6. **Fibrosis.** Interstitial fibrosis in the kidney, and portal or periductal fibrosis in the liver and pancreas, lead to organ failure.
7. **Clinical outcome.** Large dysplastic kidneys cause oligohydramnios, which leads to pulmonary hypoplasia and perinatal death. Survivors develop ESKD, cholestatic liver disease and possible exocrine pancreatic changes.
   - Exocrine pancreatic changes in *Nphp3* mice include acinar atrophy, adipopancreatosis and inflammation (Rajput 2026).

**Ontology terms**
- **GO processes:** GO:0007368 (determination of left/right symmetry); GO:0090090 (negative regulation of canonical Wnt signaling pathway); GO:0001736 (establishment of planar polarity); GO:0001822 (kidney development); GO:1905515 (non-motile cilium assembly).
- **Cell types:** CL:0002518 (kidney epithelial cell); CL:1001225 (kidney collecting duct cell); CL:1000488 (cholangiocyte); CL:0002079 (pancreatic ductal cell); CL:0000632 (hepatic stellate cell, a fibrosis effector; **inferred**).
- **Immune involvement:** only secondary inflammation in mouse pancreas.

**Not available:** human omics, single-cell, spatial, metabolomic or CRISPR-screen data specific to RHPD1.

## 7. Anatomical Structures Affected

- **Primary organs:** UBERON:0002113 (kidney), UBERON:0002107 (liver; specifically UBERON:0003704, intrahepatic bile duct), UBERON:0001264 (pancreas; UBERON:0007329, pancreatic duct).
- **Secondary organs:**
  - UBERON:0000948 (heart): laterality and structural defects.
  - UBERON:0002048 (lung): hypoplasia secondary to oligohydramnios.
  - UBERON:0000955 (brain): Dandy-Walker malformation, polymicrogyria.
  - Limbs and skeleton.
- **Tissue:** ductal and tubular epithelia, with periductal fibrous stroma.
- **Subcellular:** GO:0005929 (cilium), GO:0097543 (ciliary inversin compartment), GO:0097546 (ciliary base).
- **Lateralization:** organ involvement is bilateral and symmetric. Body situs is often reversed.

## 8. Temporal Development

- **Onset.** Prenatal and congenital. Cystic kidneys and situs anomalies can be seen on fetal imaging. The 16-week fetus in Fiskerstrand 2010 already had the full triad.
- **Course.** The disease is lifelong and progressive.
  - The most severe form ends in fetal or neonatal death.
  - Survivors progress to ESKD in infancy, childhood or adolescence, with chronic cholestasis or fibrosis.
- **Remission.** None.
- **Critical period.** Embryonic patterning: node and ductal-plate remodeling.

## 9. Inheritance and Population

- **Inheritance.** Autosomal recessive, HP:0000007 (Autosomal recessive inheritance).
  - Penetrance appears complete for biallelic severe alleles.
  - Expressivity is markedly variable, ranging from Meckel-like fetuses to survivors with ESKD at 17 years.
  - No anticipation has been reported.
- **Prevalence.** Unknown. Orphanet lists no prevalence data ([Phenodis](https://iegext02.helmholtz-munich.de/phenodis/disease/show/4055)). The disease is ultra-rare; the title of Cagan Appak 2020 calls it "An Ultra-Rare Ciliopathy".
- **Populations reported:** Turkish, Cameroonian, Swiss, Vietnamese (Bergmann 2008); Norwegian (Fiskerstrand 2010); Chinese (Zhu 2022); Japanese (Inaguma 2019, [PMID 30734414](https://europepmc.org/abstract/MED/30734414)); and others.
- **Consanguinity.** A frequent feature of reported families.
- **Not available:** carrier frequency, sex ratio, germline mosaicism data.

## 10. Diagnostics

- **Imaging.**
  - Prenatal ultrasound or MRI shows enlarged echogenic or cystic kidneys, oligohydramnios, situs abnormalities, and sometimes hepatobiliary cysts ([PMID 15170806](https://europepmc.org/abstract/MED/15170806)).
  - Postnatal ultrasound shows the kidney and liver findings.
  - Dixon-MRI can quantify pancreatic fat (Rajput 2026).
- **Laboratory findings:**
  - creatinine and urea, with reduced eGFR;
  - polyuria and urinary concentrating defect;
  - cholestatic liver tests and raised transaminases;
  - glucose and exocrine pancreatic markers. Insulin-dependent diabetes has been reported in RHPD survivors in general ([NORD/Mondo summary](https://rarediseases.org/mondo-disease/renal-hepatic-pancreatic-dysplasia/)).
- **Pathology.** The defining findings are multicystic dysplastic kidneys with primitive ducts, ductal plate malformation with portal fibrosis, and pancreatic ductal cysts with fibrosis.
  - Perinatal autopsy is recommended (Vankalakunti 2007, [PMID 17605805](https://europepmc.org/abstract/MED/17605805)).
  - Loss of nephrocystin-3 on immunohistochemistry supports the diagnosis (Fiskerstrand 2010).
- **Genetic testing.**
  - First-line testing is a cystic kidney or ciliopathy gene panel, or exome/genome sequencing. *NPHP3* is on Genomics England's "Rare multisystem ciliopathy disorders" and "Renal and urinary tract disorders" panels ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/493/gene/NPHP3)).
  - Inaguma 2019 and Sharma 2020 both made the diagnosis by comprehensive gene or exome analysis.
  - Homozygosity mapping is useful in consanguineous families (Fiskerstrand 2010).
  - CMA, karyotype, FISH, mitochondrial DNA testing and repeat-expansion testing have no specific role. CMA may detect *NPHP3* deletions.
- **Differential diagnosis.**
  - RHPD2 (*NEK8*) and *DNAJB11*-related Ivemark II.
  - Meckel syndrome (other *MKS* genes).
  - ARPKD (*PKHD1*; excluded by linkage in Schrader 2007).
  - *HNF1B* disease, which also causes kidney and pancreas involvement (Rajput 2026).
  - Jeune and Bardet-Biedl syndromes, and placental mesenchymal dysplasia with mosaicism (Kapur 2013).
- **Diagnostic criteria and screening.** No formal criteria exist, and there is no newborn screening. Cascade carrier testing is possible once familial variants are known.

## 11. Outcome and Prognosis

- **Severe form.** Often fatal in the fetal or neonatal period, from pulmonary hypoplasia or respiratory insufficiency. Examples:
  - death on day 1 (Fiskerstrand 2010);
  - death at 34 hours (Zhu 2022);
  - two F888 boys died shortly after birth (Bergmann 2008);
  - sibs survived only 15 and 58 days (Copelovitch 2013).
- **Survivors.** They develop ESKD and liver disease that need transplantation. Both survivors with liver–kidney transplants were in Bergmann 2008:
  - F960: combined transplant at age 4, alive at 8.
  - F917: ESKD at 17, then combined transplant.
- **Not available:** survival statistics, life tables, QoL data.
- **Prognostic factors (inferred).** Truncating biallelic genotypes and oligohydramnios or pulmonary hypoplasia probably predict lethality.
- **Comparison with RHPD2.** For the *NEK8*-related disease, 13 of 18 patients died perinatally ([PMID 36756677](https://europepmc.org/abstract/MED/36756677)).

## 12. Treatment

There is no disease-specific therapy. Care is supportive and organ-replacement based.
- **Kidney replacement.** NCIT:C15221 (Dialysis), including NCIT:C15297 (Peritoneal Dialysis) and NCIT:C15248 (Hemodialysis).
- **Transplantation.** NCIT:C15265 (Kidney Transplantation). Combined with NCIT:C15271 (Liver Transplantation) when liver disease is significant (Bergmann 2008; Cagan Appak 2020).
- **Supportive care.**
  - Neonatal respiratory support.
  - Nutrition and treatment of polyuria.
  - Management of cholestasis and fat-soluble vitamins.
  - Management of CKD complications.
  - Evaluation of exocrine pancreatic function before transplant (suggested by Rajput 2026).
  - Insulin, if diabetes develops.
- **Preclinical only, with no human RHPD1 data.**
  - V2 receptor antagonists, CHEBI:32246 (tolvaptan): OPC31260 in *pcy* mice (Gattone 2003); tolvaptan in conditional *Nphp3* mice (PMID 41898549).
  - MEK inhibition.
  - Methylprednisolone (CHEBI:6888, 6alpha-methylprednisolone) and protein modification in *pcy* mice (Olbrich 2003).
- **Not found:** gene, RNA or cell therapies, pharmacogenomics, NCT trials.

## 13. Prevention

- **Primary.** Genetic counseling, NCIT:C15240 (Genetic Counseling): 25% recurrence risk for carrier couples. Options include prenatal diagnosis and preimplantation genetic testing (*NPHP3* PGT has been reported, [PMID 42714266](https://europepmc.org/abstract/MED/42714266)). Carrier testing for relatives is also available.
- **Secondary.** Fetal ultrasound in at-risk pregnancies.
- **Tertiary.** Monitoring kidney, liver and pancreas, and timely transplantation.
- **Not applicable:** vaccines, behavioral and public-health measures.

## 14. Other Species

- **Naturally occurring disease.** None has been reported (OMIA not queried).
- **Orthologs.**
  - Mouse *Nphp3*, NCBITaxon:10090 (Mus musculus). The *pcy* mouse is a spontaneous hypomorphic allele causing adolescent-nephronophthisis-like cystic kidneys (Olbrich 2003).
  - *Xenopus*, NCBITaxon:8355 (Xenopus laevis): knockdown experiments.
- **Conservation.** Nodal and renal expression and the Wnt/PCP role are conserved.

## 15. Model Organisms

| Model | Type | Recapitulation | Source |
|---|---|---|---|
| *pcy* mouse | Spontaneous hypomorph | Cystic kidney disease (nephronophthisis-like); no laterality defects | Olbrich 2003; Bergmann 2008 |
| *Nphp3*ko/ko mouse (IRES-LacZ-neo in exon 3) | Null knockout | Situs inversus or heterotaxy, heart defects, embryonic lethality. This is the severe end, close to RHPD and Meckel-like disease | Bergmann 2008 |
| *Nphp3*pcy/ko | Compound | Cystic kidneys plus situs reversal in a subset | Bergmann 2008 (from summarized full text) |
| Cdh16-Cre; *Nphp3*flox/flox | Conditional, kidney tubule | Infantile nephronophthisis-like disease: early cysts, fibrosis, death at 5–8 weeks; responds to tolvaptan and MEK inhibitor | [PMID 41898549](https://europepmc.org/abstract/MED/41898549) |
| *Nphp3* mutant pancreas | Mouse | Acinar atrophy, adipopancreatosis | Rajput 2026 |
| *Xenopus* morphants | Knockdown | Convergent-extension (PCP) defects | Bergmann 2008 |

**Limitations.** No single model reproduces the combined renal, hepatic and pancreatic dysplasia in a surviving animal. Null mice die in utero. Zebrafish, iPSC and organoid models specific to RHPD1 were not identified.

---

### Key references
- **[PMID 18371931](https://pubmed.ncbi.nlm.nih.gov/18371931/):** Bergmann C et al. Am J Hum Genet 2008;82:959–970. [Full text: PMC2427297](https://pmc.ncbi.nlm.nih.gov/articles/PMC2427297/).
- **[PMID 20007846](https://pmc.ncbi.nlm.nih.gov/articles/PMC2797727):** Fiskerstrand T et al. J Mol Diagn 2010;12:125–131.
- **[PMID 12872122](https://www.nature.com/articles/ng1216):** Olbrich H et al. Nat Genet 2003;34:455–459.
- **[PMID 23686967](https://europepmc.org/abstract/MED/23686967):** Copelovitch L et al. Am J Med Genet A 2013.
- **[PMID 36253741](https://europepmc.org/abstract/MED/36253741):** Zhu H et al. BMC Pediatr 2022.
- **[PMID 32341812](https://europepmc.org/abstract/MED/32341812):** Cagan Appak Y et al. J Pediatr Genet 2020.
- **[PMID 32714619](https://europepmc.org/abstract/MED/32714619):** Sharma S. J Pediatr Genet 2020.
- **[PMID 30734414](https://europepmc.org/abstract/MED/30734414):** Inaguma Y et al. Pediatr Int 2019.
- **[PMID 17593545](https://europepmc.org/abstract/MED/17593545):** Schrader KA et al. Am J Med Genet A 2007.
- **[PMID 17605805](https://europepmc.org/abstract/MED/17605805):** Vankalakunti M et al. Diagn Pathol 2007.
- **[PMID 23438674](https://europepmc.org/abstract/MED/23438674):** Kapur RP et al. Pediatr Dev Pathol 2013.
- **[PMID 33129895](https://europepmc.org/abstract/MED/33129895):** Jordan P et al. The journal (Kidney Int) and year (2020) are unconfirmed.
- **[PMID 36756677](https://europepmc.org/abstract/MED/36756677):** Gunther K et al. Mol Genet Genomic Med 2023.
- **[PMID 42613169](https://europepmc.org/abstract/MED/42613169):** Rajput M et al. Gut 2026.
- **[PMID 41898549](https://europepmc.org/abstract/MED/41898549):** Du X et al. Int J Mol Sci 2026.
- **[PMID 14502283](https://read.qxmd.com/read/14502283/inhibition-of-renal-cystic-disease-development-and-progression-by-a-vasopressin-v2-receptor-antagonist):** Gattone VH et al. Nat Med 2003;9:1323–1326.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 21 |
| Resolved | 21 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 1 |
| Quoted claims found in source | 1 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 21 |
| On topic | 13 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 76 |
| Resolved | 73 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 68 |
| Terms named correctly | 64 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 4 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0002594` (2 mentions) - the report calls it "Hypoplastic pancreas", "Pancreatic hypoplasia"; HP calls it **Pancreatic hypoplasia**, and lists "Hypoplastic pancreas" among its other names
- `HP:0006563` (2 mentions) - the report calls it "Ductal plate malformation", "Malformation of the hepatic ductal plate"; HP calls it **Malformation of the hepatic ductal plate**
- `CL:0000632` (2 mentions) - the report calls it "hepatic stellate cell", "hepatic stellate cell, a fibrosis effector; **inferred"; CL calls it **hepatic stellate cell**
- `CHEBI:6888` (2 mentions) - the report calls it "methylprednisolone"; CHEBI calls it **6alpha-methylprednisolone**, and lists "methylprednisolone" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0002594` - called "Hypoplastic pancreas", "Pancreatic hypoplasia"
- `HP:0006563` - called "Ductal plate malformation", "Malformation of the hepatic ductal plate"
- `MONDO:0009966` - called "Meckel syndrome, type 7", "NPHP3-related Meckel-like syndrome"
- `CL:0000632` - called "hepatic stellate cell", "hepatic stellate cell, a fibrosis effector; **inferred"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `EXT_ID:36253741` (2 mentions)
- `ORPHA:294415` (1 mention)

73 of 76 terms resolved to a current term; the rest could not be looked up either way.