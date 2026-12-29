---
provider: claude_code
model: claude-haiku-4-5-20251001, claude-opus-5[1m]
cached: false
start_time: '2026-12-29T20:16:54.263178'
end_time: '2026-12-29T20:34:00.095975'
duration_seconds: 1025.83
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Intimal Sarcoma
  mondo_id: MONDO:0006255
  category: Cancer
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: pulmonary artery intimal sarcoma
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
  - claude-haiku-4-5-20251001
  - claude-opus-5[1m]
  web_search_requests: 16
  num_turns: 120
  total_cost_usd: 6.633037999999999
  session_id: 2fb94424-a7be-4fcb-a170-b6252fb08705
  stop_reason: end_turn
  tool_calls: 119
  retrieval_calls: 119
  assistant_text_blocks: 2
citation_count: 1
reference_validation:
  total_references: 46
  verified: 45
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.022
  relevance_assessed: 45
  on_topic: 33
  unresolved_references:
  - PMID:34312479
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 97
  verified: 80
  not_found: 0
  obsolete: 0
  unverifiable: 15
  confabulation_rate: 0.0
  labels_checked: 3
  labels_matching: 1
  labels_mismatched: 2
  mislabelled_terms:
  - term_id: HP:0002105
    reported_labels:
    - Mucosal/intimal surface disruption **leads to** **haemoptysis
    ontology_label: Hemoptysis
  - term_id: UBERON:0002523
    reported_labels:
    - mesenchymal/subendothelial precursor cell in the tunica intima
    - A **mesenchymal/subendothelial precursor cell in the tunica intima
    ontology_label: tunica intima
  not_configured: 2
  not_configured_terms:
  - EFO:1000305
  - MDM2:CEP12
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Intimal Sarcoma
- **MONDO ID:** MONDO:0006255 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** pulmonary artery intimal sarcoma
- **Category:** Cancer

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Intimal Sarcoma** covering all of the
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

I'll research intimal sarcoma now, starting with the core identifiers and molecular genetics.

**Scope note / interpretation:** MONDO:0006255 (intimal sarcoma) has no germline causal gene and no OMIM entry — it is a somatic adult cancer. The "causal gene" annotation for this entity is **MDM2 (HGNC:6973)**, which is somatically amplified at 12q13–15 in the large majority of cases and is the molecular hallmark used to define the entity; **MDM4 (HGNC:6974)** and **CDK6 (HGNC:1777)** amplifications occupy the same mutually exclusive slot in MDM2-non-amplified cases. The requested synonym "pulmonary artery intimal sarcoma" is the commonest anatomic subset (NCIT:C142825), and this report covers both the pulmonary-artery and the aortic/cardiac presentations under the single MONDO term. Where I could not retrieve evidence in this session (metabolomics, lipidomics, formal QoL instruments, veterinary ortholog disease, germline carrier frequencies), I say so explicitly rather than fill the gap.

---

# Intimal Sarcoma (MONDO:0006255) — Comprehensive Disease Report

---

## 1. Disease Information

### Overview

Intimal sarcoma is an ultra-rare, highly aggressive malignant mesenchymal neoplasm arising from the tunica intima of large elastic arteries — most often the pulmonary artery, less often the aorta, iliofemoral arteries, or the left atrial endocardium. The tumour grows as an intraluminal, polypoid or "casting" mass that obstructs the vessel lumen, which is why it clinically and radiologically counterfeits pulmonary thromboembolism.

The MONDO/NCIT definition retrieved in this session is: *"A malignant neoplasm arising from the large blood vessels. It is characterized by the presence of tumor cells that grow within the lumen of the blood vessels"* ([OLS4 / MONDO:0006255](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0006255)).

Koelsche et al. frame the entity molecularly: *"Undifferentiated mesenchymal tumors arising from the inner lining (intima) of large arteries are classified as intimal sarcomas (ISA) with MDM2 amplification as their molecular hallmark"* (Mod Pathol 2021;34:2122–2129; **PMID 34312479**; doi:10.1038/s41379-021-00874-y).

A 2026 review states it is *"an exceptionally rare and aggressive vascular malignancy"* that is frequently misdiagnosed (López Subires S, Amondarain Amenabar N, Valverde C. *Curr Opin Oncol* 2026;38(4):310–318; **PMID 42187516**; doi:10.1097/CCO.0000000000001246).

### Key identifiers

| Resource | Identifier | Source |
|---|---|---|
| Mondo | **MONDO:0006255** (intimal sarcoma) | [OLS4](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0006255) |
| NCI Thesaurus | **NCIT:C53677** (Intimal Sarcoma) | OLS4 |
| NCI Thesaurus (subtype) | **NCIT:C142825** (Pulmonary Artery Intimal Sarcoma) — *"A sarcoma arising from the arterial intima of pulmonary arteries"* | OLS4 |
| UMLS | C1708550 | MONDO xref |
| MedGen | 317791 | MONDO xref |
| EFO | EFO:1000305 | MONDO xref |
| GARD | 0024348 | MONDO xref |
| OncoTree | INTS | MONDO xref |
| ICD-O-3 | **9137/3** | Reported on the Pathology Outlines intimal sarcoma / PAIS topics (retrieved via search snippet; the page itself returned HTTP 429 in this session) |
| ICD-11 | 2C25.Y + XH36H7 (pulmonary artery site) | Same source and same caveat |
| OMIM | **None** — not a Mendelian disorder; no OMIM xref present in the MONDO record | OLS4 |
| Orphanet | **No ORPHA xref retrieved** in the MONDO record; I was unable to retrieve an Orphanet entry for this term in this session | — |
| MeSH | No MeSH xref present in the retrieved MONDO record | — |

### Synonyms and alternative names

- **INTS** (abbreviation recorded in MONDO)
- Pulmonary artery intimal sarcoma (PAIS / PIS / ISPA)
- Primary pulmonary artery sarcoma (PPAS) — an umbrella clinical term; 80.5% of pooled PPAS cases are histologically intimal sarcoma (Kashizaki F, et al. *Arch Bronconeumol* 2025;61:536–543; doi:10.1016/j.arbres.2024.12.012)
- Cardiac intimal sarcoma / left atrial undifferentiated pleomorphic sarcoma (now shown to be the same entity by methylation profiling — **PMID 34312479**)
- Aortic intimal sarcoma

### Data provenance

All content below derives from **aggregated disease-level resources and published human case series/cohorts**, not from EHR or individual-patient registries. The largest evidence units are: a 391-case pooled literature analysis (**PMID 27747013**), a 643-patient systematic review (Arch Bronconeumol 2025), a 100-case primary cardiac sarcoma series (**PMID 24625414**), a 72-patient multicentre treatment series (**PMID 31536651**), a 35-case methylation/CNV series (**PMID 34312479**), and a 42-sample genomic cohort (**PMID 39778225**).

---

## 2. Etiology

### Disease causal factors

Intimal sarcoma is a **sporadic somatic genomic disease**. The initiating and defining lesion is high-level amplification of an MDM2-pathway/cell-cycle oncogene locus on chromosome 12q, superimposed on a grossly complex karyotype. Koelsche et al.: *"All cases exhibited highly complex karyotypes with overlapping patterns between ISA and UPS. 29/35 cases showed mutually exclusive amplifications in the cell-cycle associated oncogenes MDM2 (25/35), MDM4 (2/35), and CDK6 (2/35)"* (**PMID 34312479**).

There is **no identified infectious agent, no established occupational or chemical exposure, and no identified germline predisposition gene for the common form.**

### Risk factors

**Genetic risk factors**

- **Somatic (the dominant mechanism):** MDM2 amplification is present in 71% (25/35) of ISA/cardiac UPS (**PMID 34312479**) and 80% of the CNV-high genomic subtype (**PMID 39778225**); reported ranges across series are 50–80%.
- **Germline mismatch-repair deficiency (Lynch syndrome) — a genuine but rare predisposition.** Two independent case reports link Lynch syndrome to pulmonary artery intimal sarcoma. Mounai et al.: *"To date, intimal sarcoma has not been reported in patients with Lynch syndrome (LS)… She had a germline missense variant of PMS2 (c.1399G>A, pV467I) which is classified as a variant of unknown significance… it exhibited microsatellite instability and a high tumor mutational burden (69 mutations/Mb)"* (*Case Rep Oncol* 2023;16:21–29; **PMID 36743879**). Nigi et al. report a 44-year-old man with two early-onset colorectal cancers whose *"Comprehensive genomic profiling… revealed a pathogenic germline MLH1 variant, confirming the diagnosis of Lynch syndrome"* (*Front Oncol* 2026; **PMID 42147218**). Consistently, 5/41 genomic samples (12%) formed an **MSI-H-like subtype defined by "MLH1 mutations or homozygous deletions"** (**PMID 39778225**), against a background rate of mismatch-repair deficiency of only ~2.1% across sarcomas generally (same paper).
- **No susceptibility loci, GWAS hits, modifier genes, or polygenic risk scores have been reported** — I retrieved no GWAS Catalog or ClinGen entries for this entity.

**Environmental risk factors**

- **Prior therapeutic radiation — plausible but unproven.** Ma et al. report a cardiac intimal sarcoma in a patient previously given 60 Gy for breast cancer and state that the *"precise risk factors for cardiac intimal sarcoma remain largely undefined"* and that *"radiotherapy cannot be excluded as a potential factor in the development of endocardial sarcoma in this patient, however, further cases are required"* (*Front Cardiovasc Med* 2025;12:1668911; doi:10.3389/fcvm.2025.1668911).
- **Age** is the main demographic risk factor: mean 52 ± 14 years (**PMID 27747013**) and 52.6 ± 13.1 years (Arch Bronconeumol 2025).
- **Tobacco appears irrelevant:** in the 643-patient pooled analysis, **81.5% were never-smokers** (Arch Bronconeumol 2025) — strong negative evidence against a smoking aetiology.
- **Sex:** no consistent effect (see §9).
- **No family-history signal** outside the Lynch cases above.

### Protective factors

**None identified.** I retrieved no genetic protective variants, no dietary/lifestyle protective exposures, and no gnomAD-based protective allele analyses for this disease. Given the somatic amplification mechanism and extreme rarity, no such studies are expected to exist.

### Gene–environment interactions

**No gene–environment interaction has been demonstrated.** The only biologically coherent candidate is germline MMR deficiency + background mutational processes producing the hypermutant MSI-H-like subtype (**PMID 36743879**, **PMID 39778225**), but this is a gene–gene/mutational-process interaction rather than a documented GxE effect. CTD/PheGenI contain no GxE annotations retrieved for this entity in this session.

---

## 3. Phenotypes

Frequencies below come from two large pooled analyses: Bandyopadhyay D, et al. *J Thorac Dis* 2016;8(9):2592–2601 (**PMID 27747013**, n = 391 primary pulmonary artery sarcoma) and Kashizaki F, et al. *Arch Bronconeumol* 2025;61:536–543 (n = 643, of which 80.5% intimal sarcoma).

### Symptoms (patient-reported)

| Phenotype | HPO term | Frequency | Onset / course |
|---|---|---|---|
| Dyspnoea (often exertional first, then at rest) | **HP:0002094** (Dyspnea); **HP:0002875** (Exertional dyspnea) | **74%** (288/391, PMID 27747013); 65.2% (Arch Bronconeumol 2025) | Adult-onset, subacute, **progressive** |
| Chest pain (incl. pleuritic) | **HP:0100749** (Chest pain); **HP:0033771** (Pleuritic chest pain) | **31%** (123/391); 31.4% | Subacute, progressive |
| Cough | **HP:0012735** (Cough) | **23%** (89/391); 34.6% | Persistent |
| Haemoptysis | **HP:0002105** (Hemoptysis) | **15%** (57/391); 19.5% | Episodic; may be the presenting alarm symptom |
| Weight loss | **HP:0001824** (Weight loss) | **10%** (41/391) | Progressive, constitutional |
| Fatigue | **HP:0012378** (Fatigue) | **10%** (38/391) | Progressive |
| Syncope | **HP:0001279** (Syncope) | Reported but not quantified in retrieved pooled data | Episodic; reflects outflow obstruction |

### Clinical signs (examiner-detected)

| Phenotype | HPO term | Frequency / note |
|---|---|---|
| Systolic murmur | **HP:0031664** (Systolic heart murmur); parent **HP:0030148** (Heart murmur) | **24.4%** (Arch Bronconeumol 2025) |
| Diastolic murmur, accentuated P2, right-sided S4 | **HP:0031668** (Diastolic heart murmur) | Described in the index case of Alizadehasl A, et al. *Clin Case Rep* 2024;12(11):e9580 (**PMID 39563855**) |
| Hypoxaemia | — (no HP term retrieved for this exact concept) | **22.0%** (Arch Bronconeumol 2025) |
| Tachypnoea | — (not retrieved) | **22.0%** (Arch Bronconeumol 2025) |
| Pulmonary arterial hypertension | **HP:0002092** (Pulmonary arterial hypertension) | A core haemodynamic consequence of luminal obstruction (PathologyOutlines PAIS topic, via search snippet; mechanism corroborated by Koelsche and the case literature) |
| Right ventricular failure / cor pulmonale | **HP:0001708** (Right ventricular failure); **HP:0001648** (Cor pulmonale) | Late; the usual terminal mechanism. RVEF 30% in the Alizadehasl index case |
| Pleural effusion | **HP:0002202** (Pleural effusion) | Common in case reports; not quantified in retrieved pooled series |
| Peripheral arterial embolism (aortic/left-atrial tumours) | — (no retrieved HP term) | Presenting feature in the aortic/cardiac form; recurrent lower-extremity arterial emboli were the presentation in Ma et al. 2025 |

### Laboratory abnormalities

| Phenotype | Frequency | Source |
|---|---|---|
| Elevated D-dimer | **41.0%** | Arch Bronconeumol 2025 |
| Elevated BNP / NT-proBNP | **13.8%** | Arch Bronconeumol 2025 |
| Elevated troponin | Case-level (0.2 ng/mL) | **PMID 39563855** |

The elevated D-dimer is a **diagnostic trap**, not a disease-specific marker: it pushes clinicians toward the pulmonary-embolism misdiagnosis.

### Tumour-level phenotype

- **HP:0100242** (Sarcoma) — the generic neoplastic phenotype term applicable to this entity.

### Severity, progression, and frequency summary

- **Age of onset:** adult; mean 52 years. Reported range in reviews is extremely wide — *"onset ranges from 2 months to 89 years"* (**PMID 39563855**) and 13–86 years (Atahan C, et al. *Strahlenther Onkol* 2024;200:725–729; **PMID 38866999**).
- **Severity:** uniformly **severe**. Essentially all patients are symptomatic by diagnosis, and untreated median survival is ~1.5 months (**PMID 38866999**).
- **Progression:** **progressive**, not episodic or relapsing — with the caveat that haemoptysis and syncope occur episodically on a progressive substrate.
- **Diagnostic latency:** median 100 days (IQR 30–210) from symptom onset to diagnosis (**PMID 27747013**); median 12.8 weeks (IQR 8–24) (Arch Bronconeumol 2025).

### Quality-of-life impact

**No disease-specific EQ-5D, SF-36, or PROMIS data for intimal sarcoma were retrievable in this session.** Functional impact must be inferred from phenotype: progressive dyspnoea with right-heart failure imposes NYHA functional-class limitation (the Alizadehasl index case was NYHA FC II at presentation, **PMID 39563855**); definitive surgery requires sternotomy with cardiopulmonary bypass and sometimes deep hypothermic circulatory arrest, and may include pneumonectomy (20.4% of operated patients, Arch Bronconeumol 2025), with lasting exercise limitation. This is a **gap in the literature**, not an omission here.

---

## 4. Genetic / Molecular Information

### Causal genes (all somatic)

| Gene | HGNC | Locus | Alteration | Frequency | Source |
|---|---|---|---|---|---|
| **MDM2** | **HGNC:6973** | 12q15 | High-level amplification | **71%** (25/35); 80% of CNV-H subtype; 100% (5/5) in a small immunogenomic series | PMID 34312479; PMID 39778225; *Front Immunol* 2026 (PMID 41853258) |
| **MDM4** | **HGNC:6974** | 1q32 | Amplification, **mutually exclusive with MDM2** | 6% (2/35) | PMID 34312479 |
| **CDK6** | **HGNC:1777** | 7q21 | Amplification, **mutually exclusive with MDM2** | 6% (2/35) | PMID 34312479 |

The mutual exclusivity is the key structural insight: all three alterations converge on release of the G1/S checkpoint, so one suffices.

### Co-amplified / co-altered genes

| Gene | HGNC | Frequency (Koelsche n=35) | Other evidence |
|---|---|---|---|
| **PDGFRA** | HGNC:8803 | **60%** (21/35) | 11/13 in Van Dievel (PMID 28501860); 81% in the Atahan review; 20% mutated in Wang 2025 |
| **CDK4** | HGNC:1773 | **43%** (15/35) | 27% (Wang 2025, PMID 41246336); frequent in CNV-H subtype |
| **TERT** | HGNC:11730 | **31%** (11/35) | — |
| **HDAC9** | HGNC:14065 | **26%** (9/35) | — |
| **CCND1** | HGNC:1582 | **11%** (4/35) | — |
| **CDKN2A/CDKN2B** | HGNC:1787 / HGNC:1788 | **Deleted in 29%** (10/35) | 81% of IS had CDK4 gain or CDKN2A/B loss vs 6% of angiosarcoma (p<0.001) — PMID 41246336 |
| **EGFR** | HGNC:3236 | — | 3/13 amplified (PMID 28501860); ~70–76% nuclear/protein expression reported; EGFR coactivation demonstrated functionally (PMID 20685895) |
| **MYC, MYCN, MET** | — | 1/35 each (sporadic) | PMID 34312479 |
| **TP53** | HGNC:11998 | Mutations rare and **mutually exclusive with MDM2/HMGA2** | 2/31 (6%) in IS vs 15/35 (43%) in angiosarcoma, p<0.001 (PMID 41246336); PMID 39778225 |
| **MLH1** | HGNC:7127 | Mutation/homozygous deletion in all 5 MSI-H-like cases | PMID 39778225 |
| **CD274** (PD-L1) | HGNC:17635 | Amplified 2/5 | PMID 41853258 |
| **HMGA2** | HGNC:5009 | Co-amplified within the 12q amplicon | PMID 39778225 |
| **CPM, SLC35E3** | — (not looked up) | **100% (5/5)** co-amplified with MDM2 | PMID 41853258 |

### Variant classification, type, and origin

- **Variant class:** predominantly **structural — high-level focal gene amplification** (chromosome 12q13–15 amplicon containing MDM2/CDK4/HMGA2, plus 4q12 containing PDGFRA/KIT/KDR), together with homozygous deletions (CDKN2A/B). Point mutations are a minor contributor except in the MSI-H-like subtype.
- **Somatic vs germline:** **Somatic in essentially all cases.** The only germline findings reported are Lynch-syndrome MMR variants in two case reports — a pathogenic *MLH1* variant (**PMID 42147218**) and a *PMS2* c.1399G>A p.(Val467Ile) **VUS** (**PMID 36743879**).
- **ACMG/AMP classification:** not applicable to somatic amplifications (AMP/ASCO/CAP tiering applies instead). The Atahan case reported a *TFG::ADGRG7* fusion classified **Tier III (clinically insignificant)** (**PMID 38866999**).
- **Population allele frequencies (gnomAD/1000G):** **not applicable** — somatic copy-number events have no population allele frequency. The germline *PMS2* VUS frequency was not retrieved.
- **Functional consequences:** **gain of function / increased gene dosage** for MDM2, MDM4, CDK6, CDK4, PDGFRA, TERT, CCND1; **loss of function** for CDKN2A/B (deletion) and MLH1 (MSI-H-like subtype).

### Modifier genes

No formal modifier genes are established. Two candidate response modifiers emerged from the milademetan trial: **amplified *TWIST1* correlated with antitumour activity (p = 0.028)** and **CDKN2A loss** was also associated with activity (Koyama T, et al. *Cancer Discov* 2023;13:1814–1825; **PMID 37369013**, reported in the companion ASCO abstract *J Clin Oncol* 2023;41(16_suppl):11544).

### Epigenetic information

Intimal sarcoma has a **distinct, diagnostically usable DNA methylation class**. Koelsche et al.: *"Interestingly, DNA methylation profiling (t-SNE) revealed an overlap of ISA and cardiac UPS. This 'ISA' methylation signature was distinct from potential histologic and molecular mimics"* (**PMID 34312479**). This is the single most important epigenetic finding for this entity: it reclassified left-atrial "undifferentiated pleomorphic sarcoma" as the cardiac analogue of intimal sarcoma. *"the genetic and epigenetic concordance of ISAs and UPS of the left atrium further supports a shared pathogenesis and common classification."*

No ENCODE/Roadmap/DiseaseMeth histone or chromatin studies specific to intimal sarcoma were retrieved. **HDAC9 amplification (26%)** is a chromatin-regulatory alteration of unknown functional consequence in this tumour.

### Chromosomal abnormalities

*"All cases exhibited highly complex karyotypes"* (**PMID 34312479**). Documented recurrent large-scale events:
- Gains/amplification of **12q13–14/12q15** (MDM2, CDK4, HMGA2) — described as *"Gains of 12q13–14 and [MDM2 overexpression] are frequent findings"* (**PMID 39563855**)
- **Chromosome 4 (4q12) KDR/KIT/PDGFRA locus** enriched in IS vs angiosarcoma (p<0.001) (**PMID 41246336**)
- **9p21 CDKN2A/B** homozygous deletion
- Markedly higher global CNV burden than comparator sarcomas: 268 CNVs in 31 IS vs 65 in 35 angiosarcomas (**PMID 41246336**)

No recurrent balanced translocation defines this entity (contrast with synovial sarcoma or Ewing sarcoma).

---

## 5. Environmental Information

- **Environmental factors:** None established. I retrieved no CTD, EPA, or TOXNET association for intimal sarcoma. The only candidate exposure in the retrieved literature is **prior therapeutic ionising radiation**, explicitly described as unproven (*Front Cardiovasc Med* 2025;12:1668911).
- **Lifestyle factors:** **Smoking is not implicated** — 81.5% of 643 pooled PPAS patients were never-smokers (Arch Bronconeumol 2025). No diet, alcohol, or exercise associations were retrievable.
- **Infectious agents:** **None.** No viral, bacterial, fungal, or parasitic association has been reported for intimal sarcoma. Not applicable to this disease.

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain (initiating lesion → clinical manifestation)

1. A **mesenchymal/subendothelial precursor cell in the tunica intima** (UBERON:0002523) of a large elastic artery sustains **high-level focal amplification of MDM2 (HGNC:6973) at 12q15** — or, mutually exclusively, of **MDM4** or **CDK6** — on a background of a grossly complex, chromothriptic-appearing karyotype. *Demonstrated* (71%/6%/6%, **PMID 34312479**); the precursor cell identity is *inferred*, supported by the observation that pleomorphic sarcoma-like cells can be isolated from pulmonary endarterectomy tissue and are *"thought to originate from subendothelial-mesenchymal cells of the pulmonary vascular wall"* (**PMID 22641194**).
2. MDM2 overexpression **leads to** constitutive E3-ubiquitin-ligase–mediated ubiquitination and proteasomal degradation of wild-type p53 (**GO:0061630** ubiquitin protein ligase activity; **GO:0002039** p53 binding; **GO:0097371** MDM2/MDM4 family protein binding), which **results in** functional inactivation of p53 signalling (**GO:0072331** signal transduction by p53 class mediator) without TP53 mutation. This is why *TP53* mutation is rare and **mutually exclusive** with MDM2 amplification (**PMID 39778225**; **PMID 41246336**). Mechanistically stated by Tortorelli et al.: MDM2 *"plays a crucial role in regulating the activity of the tumor suppressor protein p53"* and by binding p53 *"facilitates degradation, enabling malignant cell growth"* (*Curr Opin Oncol* 2025;37:324–330; **PMID 40464483**).
3. In parallel, **co-amplification of CDK4 (43%) and CCND1 (11%) plus homozygous deletion of CDKN2A/CDKN2B (29%)** **leads to** unrestrained RB phosphorylation and **results in** loss of the G1/S restriction point (**GO:0000082** G1/S transition of mitotic cell cycle). Wang et al. quantify the convergence: *"25/31 (81%) IS patients harbored CDK4 copy number gains or CDKN2A/B losses"* (**PMID 41246336**). Steps 2 and 3 are **parallel arms of the same cell-cycle branch** — apoptotic/arrest failure (p53 arm) and proliferative drive (RB arm).
4. **Co-amplification and coactivation of PDGFRA (60%) and EGFR** **leads to** ligand-independent receptor tyrosine kinase signalling (**GO:0048008** platelet-derived growth factor receptor signaling pathway; **GO:0007173** epidermal growth factor receptor signaling pathway), which **results in** sustained downstream MAPK/PI3K-AKT mitogenic input. Demonstrated functionally: Dewaele et al. examined 21 intimal sarcomas and found that *"amplification of platelet-derived growth factor receptor α (PDGFRA) is a common finding in IS, which should be considered as a molecular hallmark"* with concurrent EGFR activation, and showed sensitivity of primary tumour cells to dasatinib (*Cancer Res* 2010;70:7304–7314; **PMID 20685895**). Their therapeutic corollary — *"targeting multiple RTKs and aberrant downstream effectors might be required to improve the therapeutic outcome"* — is the mechanistic explanation for single-agent TKI failure.
5. **TERT amplification (31%)** **leads to** telomerase reactivation (**GO:0007004** telomere maintenance via telomerase), which **results in** replicative immortality and permits continued proliferation despite the massive chromosomal instability. *Inferred from copy number*; direct telomerase-activity assays in intimal sarcoma were not retrieved.
6. Downstream transcriptional consequences branch by subtype. In the **CNV-high branch (~80% of tumours)**, *"Hallmark pathways up-regulated in the CNV-H subtype included Wnt β-catenin and Hedgehog signaling"* (**GO:0016055** Wnt signaling pathway; **GO:0007224** smoothened signaling pathway), which **leads to** immune exclusion and an **immune-desert tumour microenvironment** (6/8 tissues by AI-based TIL analysis) (**PMID 39778225**).
7. In the **MSI-H-like branch (~12%)**, biallelic **MLH1** loss **leads to** mismatch-repair failure (**GO:0006298** mismatch repair), which **results in** hypermutation, neoantigen load, and an **immune-inflamed** phenotype with tertiary lymphoid structures: *"Interferon-γ response, tumor necrosis factor-α signaling via nuclear factor-κB, interferon-α response, inflammatory response, and interleukin-6-Jak-Stat3 signaling were up-regulated"* (**PMID 39778225**). This branch **results in** checkpoint-inhibitor sensitivity (see §12).
8. The transformed intimal cell proliferates **along the subendothelial plane**, producing a polypoid/"casting" intraluminal mass that **spares the media early**, and **leads to** progressive mechanical obstruction of the arterial lumen. Immunohistochemically the cells are vimentin-positive and lineage-marker-negative, i.e. **undifferentiated**, with variable myofibroblastic (α-SMA) or heterologous (osteosarcomatous, chondroblastic, rhabdomyoblastic) differentiation — e.g. a *"intimal sarcoma with chondroblastic differentiation"* in Mercken et al. (*J Belg Soc Radiol* 2024; **PMID 39553744**).
9. Luminal obstruction **results in** increased pulmonary vascular resistance → **pulmonary arterial hypertension (HP:0002092)** → right ventricular pressure overload → **right ventricular failure (HP:0001708) / cor pulmonale (HP:0001648)**, and ventilation–perfusion mismatch → **dyspnoea (HP:0002094)** and **hypoxaemia**. Secondary thrombus accretion on the tumour surface **results in** the pulmonary-embolism phenocopy and elevated D-dimer (41%).
10. Mucosal/intimal surface disruption **leads to** **haemoptysis (HP:0002105)**; tumour invasion of adjacent lung and pleura **leads to** **chest pain (HP:0100749)** and **pleural effusion (HP:0002202)**; in aortic and left-atrial tumours, friable tumour fragments embolise distally and **result in** peripheral arterial embolic events — as in the canine analogue, where *"plump neoplastic spindle cells formed a plaque-like mass arising from the intima"* with thromboembolic infarcts (**PMID 18487494**).
11. Haematogenous dissemination **leads to** metastases, most often to lung (within the same vascular bed), then bone, brain, and liver (**PMID 38866999**; Arch Bronconeumol 2025).
12. Death **results from** right heart failure, massive haemoptysis, or metastatic burden; untreated median survival ~1.5 months (**PMID 38866999**).

### Cell types and biological processes

- **Cell of origin (inferred):** a subendothelial mesenchymal/myofibroblastic precursor — **CL:0000134** (mesenchymal stem cell), **CL:0000186** (myofibroblast cell), **CL:0000057** (fibroblast). Supporting evidence: *"the existence of myofibroblast-like cells in endarterectomized tissues has been demonstrated. At the 2nd passage of these myofibroblast-like cells, a pleomorphic cell type was isolated"* (**PMID 22641194**).
- **Not endothelial:** CD31 and ERG are negative in intimal sarcoma (**PMID 39563855**), excluding **CL:0000115** (endothelial cell) / **CL:0000071** (blood vessel endothelial cell) as the lineage — this is the key discriminator from angiosarcoma.
- **Smooth muscle differentiation is focal only:** α-SMA focal positivity; **CL:0000192** (smooth muscle cell) is a differentiation state, not the lineage.
- **Microenvironment cell types:** **CL:0000890** (M2 macrophage) and **CL:0000235** (macrophage) dominate (CD68+ median 70%, CD163+ median 80%, **PMID 41246336**; M2 prevalent in all 5 samples, **PMID 41853258**); CD8+ T cells present in 3/5 (**PMID 41853258**), median CD8+ 10% (**PMID 41246336**); naïve B cells present in all samples.

### Protein dysfunction

MDM2 protein is **overexpressed rather than structurally altered** — a dosage-driven gain of function. Nuclear MDM2 protein accumulation is the IHC correlate: *"all cases demonstrated nuclear mouse double minute 2 (MDM2) expression, a defining marker associated with gene amplification"* (Montañez-Aguirre AA, et al. *Arch Cardiol Mex* 2026; **PMID 42555972**). p53 is wild-type in sequence but **functionally depleted by accelerated degradation** — a pharmacologically reversible state, which is the entire rationale for MDM2–p53 antagonists. PDGFRA and EGFR are wild-type-sequence receptors rendered constitutively active by overexpression (**PMID 20685895**). p16 (CDKN2A) is lost by deletion in 29%, or paradoxically overexpressed where CDK4 is amplified with intact CDKN2A (**PMID 37108696**).

### Metabolic and biochemical abnormalities

**No metabolomic, lipidomic, or enzyme-deficiency data specific to intimal sarcoma were retrievable in this session** (no HMDB, MetaboLights, Metabolomics Workbench, or BRENDA entries found). There is no known enzyme deficiency, receptor loss, or ion-channel defect in this disease. This section is genuinely empty in the literature.

### Immune system involvement

Not autoimmune and not immunodeficiency-driven, but the immune microenvironment is mechanistically and therapeutically central:
- Gozzellino et al.: *"All the cases were characterized by an enriched immune infiltrate, associated with the expression of PD-L1, immune-related genes and pathways"* and *"They also showed PD-L1 expression along with a prevalence of CD4+ memory resting T-cells, M2 macrophages and different concentrations of naïve B-cells, CD8+ T-cells and monocytes"* (*Front Immunol* 2026;17:1723978; **PMID 41853258**; PMCID PMC12992065). Tumour Inflammation Signature scores ranged 4.52–7.43, most above the sarcoma cohort median of 6.90. TMB was low (0.80–1.53 mut/Mb).
- Wang et al. found PD-L1 positivity in 6/8 evaluable IS (3 with >50% tumour-cell staining) and a survival correlation with T-cell infiltration: patients surviving <12 months had median CD3+ density 7.5% vs 70% in those surviving >12 months (p = 0.029) (**PMID 41246336**).
- Ribeiro et al. hypothesise the mechanism of checkpoint response in MMR-proficient disease: *"We hypothesize that TME-related characteristics such as PD-L1 expression and the presence of tertiary lymphoid structures might explain this phenomenon"* (*Ther Adv Med Oncol* 2024;16:17588359241250158; **PMID 38745586**).

### Tissue damage mechanisms

Primary mechanism is **mechanical luminal obstruction → downstream ischaemia/perfusion loss** (DSA in Mercken et al. showed *"filiform patency of select branches with no flow to the left lung"*, **PMID 39553744**), plus **secondary thrombosis**, **tumour necrosis** (hypointense LGE areas on CMR, **PMID 39563855**), and **direct invasion** of the pulmonary valve, RVOT, and lung parenchyma. Oxidative-stress and fibrosis mechanisms specific to this tumour were not retrievable. One mechanistic in-vitro study implicates **matrix metalloproteinases** in the invasive behaviour of intimal-sarcoma-like cells derived from endarterectomy tissue (*PLoS One* 2014; **PMID 24489925**).

### Molecular profiling summary

| Modality | Findings | Evidence type |
|---|---|---|
| **Genomics / CNV** | MDM2/MDM4/CDK6 mutually exclusive amplification; PDGFRA, CDK4, TERT, HDAC9, CCND1 co-amplification; CDKN2A/B deletion; complex karyotype | Human tissue, EPIC array + WES + panels (PMID 34312479, 39778225, 41246336) |
| **Transcriptomics** | CNV-H: Wnt/β-catenin + Hedgehog up; MSI-H-like: IFN-γ, TNF-α/NF-κB, IFN-α, IL-6/JAK/STAT3 up. Immunoglobulin genes (IGHV3-30, IGHV1-18, IGKV3-15, IGLV3-21, IGHV3-15) overexpressed | RNA-seq, human tissue (PMID 39778225, 41853258) |
| **Epigenomics** | Distinct "ISA" DNA-methylation class shared with left-atrial UPS | Illumina EPIC array (PMID 34312479) |
| **Proteomics** | **No PRIDE/ProteomeXchange dataset retrieved.** Protein-level data limited to IHC panels | — |
| **Metabolomics / Lipidomics** | **None retrieved** | — |
| **Single-cell** | No intimal-sarcoma-specific single-cell atlas retrieved; a sarcoma single-cell profiling study of archival tissue exists (*Clin Cancer Res* 2024; **PMID 39083415**) but I did not confirm intimal sarcoma inclusion | — |
| **Spatial / AI pathology** | AI-powered TIL analysis assigning immune-desert vs immune-inflamed phenotypes and detecting tertiary lymphoid structures (Lunit, **PMID 39778225**) | Human tissue |
| **Multi-omics integration** | 42 samples across SNUH + AACR GENIE + MSKCC (**PMID 39778225**); 66 patients IS+AS with WES/panel/RNA-seq/IHC/FISH (**PMID 41246336**) | Human |
| **Functional genomics (CRISPR/RNAi)** | **No DepMap or CRISPR screen specific to intimal sarcoma retrieved** | — |

---

## 7. Anatomical Structures Affected

### Organ level

**Primary sites:**
- **Pulmonary artery** — **UBERON:0002012** (pulmonary artery); **UBERON:0002333** (pulmonary trunk); **UBERON:0001651** (right pulmonary artery); **UBERON:0001652** (left pulmonary artery). The pulmonary circulation is the dominant site; **the right main pulmonary artery is involved in 72.3% of cases, significantly more than the left (p = 0.04)** (Arch Bronconeumol 2025). Pathology Outlines reports ~67% of all intimal sarcomas arise in the pulmonary circulation (via search snippet; page not directly retrievable this session).
- **Heart** — **UBERON:0000948** (heart); **UBERON:0002079** (left cardiac atrium) is the characteristic cardiac site; **UBERON:0002080** (heart right ventricle) and **UBERON:0005953** (outflow part of right ventricle, i.e. RVOT); **UBERON:0002146** (pulmonary valve). Intimal sarcoma is the **most frequent primary cardiac sarcoma: 42 of 100 primary cardiac sarcomas** (**PMID 24625414**), and *"the most frequent primary malignancy of the heart and great vessels"* (**PMID 42555972**).
- **Aorta** — **UBERON:0000947** (aorta); in the Staats/Tavora/Burke series of 26 aortic–iliofemoral intimal sarcomas, *"Tumours occurred in the abdominal aorta (13), descending thoracic aorta (8), iliac or femoral arteries (4) and ascending aorta (1)"* — **UBERON:0001516** (abdominal aorta), **UBERON:0001514** (descending aorta), **UBERON:0001496** (ascending aorta) (*Pathology* 2014;46:596–603; **PMID 25393249**).
- **Renal artery** — rare; 1/35 in Koelsche et al.

**Secondary / metastatic involvement:** **UBERON:0002048** (lung) — the dominant metastatic bed; then bone, brain, and liver. Recurrence sites in 643 pooled patients: *primary lesion area 42.5%, bone 11.3%, brain 8.5%, liver 6.6%* (Arch Bronconeumol 2025). Distant metastases present in 23% at diagnosis in the 391-case analysis (**PMID 27747013**); the Atahan review cites distant metastasis in ~20–30% (**PMID 38866999**).

**Body systems:** **cardiovascular** (primary) and **respiratory** (primary functional consequence); **musculoskeletal** and **nervous** systems secondarily via metastasis.

### Tissue and cell level

- **Tissue:** **UBERON:0002523** (tunica intima) — specifically **UBERON:0005740** (tunica intima of artery); for aortic disease **UBERON:0003619** (aorta tunica intima). The tumour *arises from the intimal layer of elastic arteries, usually sparing the media* (Pathology Outlines PAIS topic, via search snippet; corroborated by the gross/microscopic descriptions in **PMID 39553744** and **PMID 39563855**).
- **Cell populations (tumour):** **CL:0000134** (mesenchymal stem cell) / **CL:0000186** (myofibroblast cell) / **CL:0000057** (fibroblast) as the inferred lineage. Explicitly **not** **CL:0000115** (endothelial cell).
- **Cell populations (microenvironment):** **CL:0000890** (M2 macrophage), **CL:0000863** (M1 macrophage), **CL:0000235** (macrophage), CD8+ and CD4+ memory T cells, naïve B cells (**PMID 41853258**, **PMID 41246336**).
- **Vascular wall context:** **UBERON:0005317** (pulmonary artery endothelium) is the surface the tumour grows beneath and along.

### Subcellular level

- **Nucleus** — the compartment in which diagnostic MDM2 protein accumulates (*"all cases demonstrated nuclear… MDM2 expression"*, **PMID 42555972**) and where MDM2–p53 complex formation and CDK4/CCND1–RB signalling operate. (GO cellular-component CURIE for nucleus was not looked up in this session and is therefore omitted rather than guessed.)
- **Cytoplasm** — site of vimentin intermediate filaments, the near-universal positive marker.
- **Plasma membrane** — site of PDGFRA and EGFR receptor tyrosine kinases.
- **Proteasome** — the effector of MDM2-mediated p53 degradation (inferred from the canonical MDM2 mechanism as stated in **PMID 40464483**).

### Localisation and laterality

- **Unilateral at origin in the pulmonary form, with a right-sided predominance** (right main PA 72.3%), extending **centrifugally** from the pulmonary trunk into one or both branch arteries, and proximally into the RVOT and pulmonary valve.
- **Bilateral extension defines Blackmon stage III** (16.0% of cases) (Arch Bronconeumol 2025).
- In the cardiac form, left-atrial with frequent mitral valve involvement; a dedicated report describes *"Radical surgery for a mitral valve intimal sarcoma"* (*Interact Cardiovasc Thorac Surg* 2022; **PMID 35348707**).

---

## 8. Temporal Development

### Onset

- **Age:** adult-onset. Mean 52 ± 14 years (**PMID 27747013**); mean 52.6 ± 13.1 years (Arch Bronconeumol 2025); median 50.5 years (**PMID 39778225**); mean 50.5 years (**PMID 41246336**); mean age 50 years in the 100-case cardiac sarcoma series (**PMID 24625414**). Aortic disease skews older: mean 63.6 years in men, 58.6 years in women (**PMID 25393249**).
- **Reported extremes:** 2 months to 89 years (**PMID 39563855**); 13–86 years (**PMID 38866999**). Paediatric cases exist but are exceptional.
- **Onset pattern:** **insidious/subacute.** Median symptom-to-diagnosis interval 100 days (IQR 30–210) (**PMID 27747013**) or 12.8 weeks (IQR 8–24) (Arch Bronconeumol 2025). A minority present acutely with syncope, massive haemoptysis, or peripheral embolism.

### Progression and staging

**Blackmon staging** (distribution in 643 pooled patients, Arch Bronconeumol 2025):

| Stage | Definition | Frequency |
|---|---|---|
| I | Tumour limited to main pulmonary artery | 34.4% |
| II | Main artery + one lung | 46.8% |
| III | Bilateral lung involvement | 16.0% |
| IV | Extrathoracic spread | 2.8% |

Note that **only 2.8% present with extrathoracic disease** — this is a locally obstructive, locally lethal tumour whose staging logic is anatomic extension rather than conventional AJCC soft-tissue-sarcoma T/N/M.

- **Progression rate:** **rapid.** Untreated median survival ~1.5 months (**PMID 38866999**). Every doubling of diagnostic delay increased odds of death by 46% (OR 1.46, 95% CI 1.21–1.82; p<0.001) (**PMID 27747013**) — time itself is a prognostic variable.
- **Disease course:** **relentlessly progressive**, never self-limited, never relapsing-remitting in the immunological sense. After resection the pattern becomes **recurrent-progressive**: local recurrence in *"nearly half of cases after resection"* (**PMID 38866999**).
- **Disease duration:** from diagnosis, typically **months to a few years**. Median OS 31 months with modern multimodal care (Arch Bronconeumol 2025); median survival 528 days (IQR 240–1,050) in the earlier 391-case cohort (**PMID 27747013**).

### Patterns

- **Spontaneous remission: never reported.** All remissions are treatment-induced.
- **Durable treatment-induced remissions do occur**, and are the most clinically important recent development: complete remission at 2.4 months sustained over 2 years with pembrolizumab in an MSI-H-like patient (**PMID 39778225**); >65 months of disease stability on ipilimumab+nivolumab then pembrolizumab in a Lynch-syndrome patient (**PMID 42147218**); >56 months of tumour control with chemotherapy + anlotinib + sintilimab (**PMID 41246336**); >15 months durable response in 2/10 (20%) on milademetan (**PMID 37369013**); longest reported survivor 102 months after surgery with adjuvant chemoradiotherapy (**PMID 38866999**).
- **Critical period for intervention:** the window before bilateral/extrathoracic extension. Because 47% are initially misdiagnosed as pulmonary embolism and 39% receive thrombolysis/anticoagulation (**PMID 27747013**), and because 70.6% are initially suspected of thromboembolism (Arch Bronconeumol 2025), the **single highest-yield intervention point is the moment a "PE" fails to respond to anticoagulation**.

---

## 9. Inheritance and Population

### Epidemiology

- **Incidence/prevalence:** No population-based incidence rate exists. Reported figures are proportional: intimal sarcoma *"accounts for only 0.001%–0.003% of tumors"* with *"approximately 400 documented cases in the literature"* as of ~2021 (**PMID 39563855**); the Atahan review cites 0.001–0.03% (**PMID 38866999**). Both reviews flag probable **underestimation due to misclassification as pulmonary embolism**. The 2025 systematic review assembled **643 patients from 264 studies published 2014–2023** (Arch Bronconeumol 2025), which gives a sense of the true global case flow (~64 published cases/year).
- **Among primary cardiac sarcomas it is the commonest subtype:** 42/100 (**PMID 24625414**); among primary pulmonary artery sarcomas it is 80.5% (Arch Bronconeumol 2025). I retrieved **no SEER-specific incidence estimate** for ICD-O 9137/3.
- Described in trial literature as an *"ultra-orphan, commonly fatal mesenchymal malignancy"* (Van Dievel J, et al. *Oncol Res Treat* 2017;40:353–359; **PMID 28501860**).

### Inheritance

- **Not a heritable disease.** Inheritance pattern: **none / somatic**. No AD, AR, X-linked, mitochondrial, or polygenic pattern applies. Penetrance, expressivity, anticipation, germline mosaicism, founder effects, consanguinity, and carrier frequency are **not applicable** to the sporadic form, and **no data were retrievable** for them.
- **The one heritable exception is Lynch syndrome** (AD, caused by germline MMR gene variants). Two reported cases: pathogenic germline *MLH1* (**PMID 42147218**) and a *PMS2* VUS (**PMID 36743879**). The penetrance of intimal sarcoma within Lynch syndrome is **unknown and presumably extremely low** — these are the only two reports retrieved, against a 12% MSI-H-like fraction in one genomic cohort (**PMID 39778225**) where germline status was not uniformly established.

### Population demographics

**Sex ratio — the published data genuinely conflict**, and I report them unreconciled:

| Source | n | Finding |
|---|---|---|
| Bandyopadhyay 2016 (**PMID 27747013**) | 391 PPAS | **55% male** |
| Kashizaki 2025 (Arch Bronconeumol) | 643 PPAS | **50.4% female** (essentially 1:1) |
| Park 2025 (**PMID 39778225**) | 38 IS | **67% female** |
| Wang 2025 (**PMID 41246336**) | 31 IS | **65% female** |
| Neuville 2014 (**PMID 24625414**) | 100 primary cardiac sarcoma | **65 women / 35 men** |
| Staats 2014 aortic (**PMID 25393249**) | 26 | **16 men / 10 women** |
| Alizadehasl 2024 review (**PMID 39563855**) | — | "Predominantly affects females"; a separate review cites a female:male ratio of 1.3:1 |

A reasonable synthesis: **roughly equal overall, with a female skew in cardiac/molecularly-confirmed intimal sarcoma series and a male skew in aortic series.**

- **Ethnic/geographic distribution:** no ethnic predilection has been demonstrated. Case reports and series come from Europe, North America, Japan, Korea, and China; the molecular cohorts are Korean (SNUH), US (MSKCC, AACR GENIE), Chinese (Beijing), Italian, German, and French. **No geographic clustering, endemic area, or population-specific variant has been reported.**
- **Age distribution:** unimodal, peaking in the 5th–6th decades (see §8).
- **Smoking status:** 81.5% never-smokers (Arch Bronconeumol 2025).

---

## 10. Diagnostics

### Clinical/laboratory tests

- **D-dimer:** elevated in 41.0% — supportive of the *mis*diagnosis, not of the correct one (Arch Bronconeumol 2025). A normal D-dimer in a patient with a "PE-like" filling defect should raise suspicion (553 µg/L in the Mercken case, **PMID 39553744**).
- **BNP/NT-proBNP:** elevated in 13.8% (Arch Bronconeumol 2025); NT-proBNP 1350 pg/mL in the Alizadehasl index case.
- **Troponin:** may be elevated (0.2 ng/mL, **PMID 39563855**).
- **No specific serum biomarker, enzyme assay, or circulating tumour marker exists for intimal sarcoma.**

### Imaging

- **CT pulmonary angiography (the first-line test, abnormal in 100% of pooled cases):** the discriminating signs versus thromboembolism are an intraluminal mass forming **acute angles with the vessel wall**, the **"wall eclipsing" sign**, **broad intimal attachment**, **absence of vascular tapering**, a **convex lobulated contour**, **heterogeneous attenuation**, **intratumoral vessels/enhancement**, and sometimes **calcification** and **extravascular extension** (**PMID 39553744**; **PMID 39563855**).
- **18F-FDG PET/CT — the single best discriminator:** positive in **93.9%** of pooled cases with **median SUVmax 7.2 (IQR 5.8–10.3)** (Arch Bronconeumol 2025). Atahan et al.: *"PAIS typically exhibits a higher SUVmax compared to pulmonary thromboembolism, with a specificity of 97% when SUVmax exceeds 3.3"* (**PMID 38866999**). Caveat from the review literature: *"Low cellularity ISPA may show poor FDG uptake"* (**PMID 39563855**).
- **Cardiac MRI:** isointense on T1, hyperintense on STIR, mild perfusion, and *"Late gadolinium enhancement (LGE) images displayed scattered enhancements, along with hypointensity areas suggesting thrombosis or necrosis"* (**PMID 39563855**). Used in 22% of the 391-case cohort.
- **Echocardiography (TTE/TOE):** detects RVOT/main PA masses and quantifies obstruction and RV function (RVEF 30% in the index case, **PMID 39563855**); used in 12% of the 391 cases.
- **Digital subtraction angiography:** demonstrates flow loss (**PMID 39553744**).

### Tissue acquisition and histopathology

- **Surgery provides the definitive diagnosis in 72.2% of cases**; endovascular catheter-guided forceps biopsy in 12.3%; autopsy in 1.8%. **Procedure complication rate 12.5%, including grade 5 (fatal) events in 7.9%** (Arch Bronconeumol 2025) — a critical safety figure when weighing pre-operative biopsy. Intracardiac-echocardiography-guided endovascular biopsy has been reported (**PMID 42084571**), as has EBUS-guided needle aspiration (**PMID 39563855**).
- **Gross:** polypoid, gelatinous/"jelly-like" intraluminal mass casting the arterial lumen (**PMID 39563855**).
- **Microscopy:** *"cellular spindle cell mass with pleomorphic cells, characterized by hyperchromatic oval-to-spindle nuclei and poorly defined pink cytoplasm"*, often in a myxoid stroma, with *"marked cellular pleomorphism and high mitotic activity"* (**PMID 39563855**; **PMID 42555972**). Heterologous osteo-, chondro-, or rhabdomyo-sarcomatous differentiation occurs (**PMID 39553744**).

### Immunohistochemistry

| Marker | Result | Note |
|---|---|---|
| Vimentin | **Positive (strong)** | Near-universal |
| **MDM2 (nuclear)** | **Positive — the defining marker** | *"all cases demonstrated nuclear… MDM2 expression, a defining marker associated with gene amplification"* (**PMID 42555972**); *"MDM2 overexpression was immunohistochemically observed in all intimal sarcomas"* |
| CDK4, p16 | Often positive | p16 overexpression where CDKN2A intact + CDK4 amplified (**PMID 37108696**) |
| α-SMA, CD117, CD68, p53, bcl-2 | Focally positive | **PMID 39563855** |
| Ki-67 | 50% in index case; **range 5–80%** | **PMID 39563855**; 20% in the cardiac case of Ma 2025 |
| **CD31, ERG** | **Negative** | Excludes angiosarcoma |
| Cytokeratin | Usually negative — **but aberrant expression occurs** and is a documented pitfall (PMC12797611) | |
| S100, desmin, myogenin, CD34, calretinin | Negative | Excludes nerve-sheath, muscle, solitary fibrous tumour, mesothelioma |

### Molecular diagnostics

- **MDM2 FISH is the diagnostic anchor.** The conventional threshold is an **MDM2:CEP12 ratio ≥ 2.0** (some authors prefer >2.0 to avoid polysomy false positives; ratios between 2 and 3 constitute "low-level" amplification and a recognised diagnostic dilemma — *Low-Level MDM2 Amplification by FISH: An Institutional Experience With a Diagnostic Dilemma*, **PMID 39563528**). In the Mercken case, MDM2 amplification was found in **62% of nuclei**, with heterogeneous PDGFRA amplification (**PMID 39553744**).
- **Dual-colour in situ hybridisation (DISH)** and **silver ISH** are validated alternatives for rapid MDM2 assessment in soft tissue and bone tumours (**PMID 36692149**).
- **Important diagnostic caveat:** 6/35 cases (17%) in the Koelsche cohort had **no MDM2 amplification**; MDM4 or CDK6 amplification, or the shared methylation class, establishes the diagnosis in those (**PMID 34312479**). A negative MDM2 FISH does not exclude intimal sarcoma.
- **DNA methylation classification** is a research-grade but decisive tool for MDM2-negative and cardiac cases (**PMID 34312479**).
- **NGS panels / WES:** used to detect co-amplifications (CDK4, PDGFRA, TERT), CDKN2A/B loss, and — critically — **MSI status and TMB**, which are now actionable (**PMID 39778225**).
- **MSI/MMR IHC is recommended:** 12% of intimal sarcomas were MSI-H-like with MLH1 loss, versus ~2.1% MMR deficiency across sarcomas generally (**PMID 39778225**). Park et al. conclude *"evaluating the MSI status in intimal sarcoma is warranted."*
- **Germline testing:** indicated where MSI-H/MMR-deficient disease is found or personal/family history suggests Lynch syndrome (**PMID 42147218**, **PMID 36743879**).
- **Liquid biopsy:** demonstrated utility for resistance monitoring — *"acquired TP53 mutations"* detected in sequential liquid biopsies on milademetan (**PMID 37369013**).
- **WGS/WES, chromosomal microarray, karyotyping, mtDNA testing, repeat-expansion testing:** WES is used in research cohorts; **CMA, karyotype, mtDNA, and repeat-expansion testing have no established diagnostic role** in this disease.

### Clinical criteria and differential diagnosis

There are **no formal society diagnostic criteria** (no DSM/ICD-style criteria set). Diagnosis is histological + molecular. The differential to exclude:

| Mimic | Distinguishing feature |
|---|---|
| **Acute/chronic pulmonary thromboembolism** (the dominant trap — 47% misdiagnosed, 70.6% initially suspected) | Thrombus tapers, forms obtuse angles, is FDG-cold (SUVmax <3.3), lacks enhancement; responds to anticoagulation |
| **Chronic thromboembolic pulmonary hypertension (CTEPH)** | Overlapping endarterectomy specimens; myofibroblast-like cells recoverable from both (**PMID 22641194**) |
| **Angiosarcoma** | CD31/ERG positive, MDM2 non-amplified, TP53 mutated in 43% (**PMID 41246336**, **PMID 25393249**) |
| **Leiomyosarcoma** | Desmin/h-caldesmon positive, MDM2 non-amplified |
| **Undifferentiated pleomorphic sarcoma (extracardiac)** | MDM2 testing *"is mainly done to distinguish intimal sarcoma from UPS"*; left-atrial UPS is now reclassified as intimal sarcoma (**PMID 34312479**) |
| **Cardiac myxoma** | Benign, calretinin+, no MDM2 amplification |
| **Dedifferentiated liposarcoma** | Also MDM2/CDK4 amplified — distinguished by site and the absence of a well-differentiated liposarcoma component |
| **Takayasu arteritis** | Reported mimic (PMC3420614) |
| **Metastatic carcinoma / malignant triton tumour** | IHC lineage markers (**PMID 43191054**) |

### Screening

**No screening programme exists or is justified** — the disease is far too rare for population screening, there is no asymptomatic detectable phase, and no newborn or carrier screening applies. See §13.

---

## 11. Outcome / Prognosis

### Survival and mortality

| Metric | Value | Source |
|---|---|---|
| Median OS, modern pooled cohort (2014–2023) | **31 months** | Arch Bronconeumol 2025 (n=643) |
| Median survival, 391-case cohort | **528 days (IQR 240–1,050)** ≈ 17 months | **PMID 27747013** |
| Median survival, single-centre | **13 months** | **PMID 28501860** (n=13) |
| Untreated | **~1.5 months** | **PMID 38866999** |
| Any intervention | **~17 months** | **PMID 38866999** |
| **Multimodal vs single-modality** | **25 months vs 8 months** | MD Anderson data cited in **PMID 38866999** |
| Complete vs incomplete resection | **36 ± 20 vs 11 ± 3 months** | **PMID 27747013** |
| Mean survival post-surgery | ~11.6 months | **PMID 39563855** |
| Mortality during follow-up | **53%** (176/333) | **PMID 27747013** |
| 30-day post-operative mortality | **5.9%** | Arch Bronconeumol 2025 |
| Operative mortality (older series) | 13–20%; some series 0% | **PMID 38866999** |
| Longest reported survivor | **102 months** (surgery + adjuvant chemo + RT) | **PMID 38866999** |
| Median OS by genomic subtype | CNV-H **47.4 mo** vs MSI-H-like **83.8 mo** (p=0.49, NS) | **PMID 39778225** |

No 5-year or 10-year survival rate from a population registry was retrievable; SEER-specific survival for ICD-O 9137/3 was not found in this session.

### Morbidity, disability, quality of life

- **Morbidity drivers:** progressive exertional limitation and right heart failure; major cardiothoracic surgery with cardiopulmonary bypass ± deep hypothermic circulatory arrest; pneumonectomy in 20.4% of operated patients; reoperation in 5.2% (Arch Bronconeumol 2025).
- **No ICF disability coding, EQ-5D, SF-36, or PROMIS data specific to intimal sarcoma were retrievable.** This is a real evidence gap.

### Complications

Local recurrence in ~50% after resection; distant metastasis in 20–30% (**PMID 38866999**); right heart failure; massive haemoptysis; procedure-related mortality (grade 5 events in 7.9% of diagnostic procedures, Arch Bronconeumol 2025); anticoagulation/thrombolysis-related harm from the initial misdiagnosis (39% received it, **PMID 27747013**).

### Recovery potential

Cure is possible but uncommon, and requires **complete R0 resection**. Without resection, recovery potential is essentially nil. The durable responders described in §8 demonstrate that long-term disease control — not necessarily cure — is achievable in molecularly selected patients.

### Prognostic factors

| Factor | Direction | Evidence |
|---|---|---|
| **Complete surgical resection** | **Strongest favourable factor**; "complete resection showed significantly better median OS versus incomplete resection (p<0.001)" | Arch Bronconeumol 2025; **PMID 27747013** |
| **Diagnostic delay** | Adverse: *"For every doubling of time from symptom onset to diagnosis, the odds of death increased by 46% (OR: 1.46, 95% CI: 1.21–1.82; P<0.001)"* | **PMID 27747013** |
| **Chemotherapy use** | Favourable: *"Patients lacking treatment involving chemotherapy were over 2.5-times more likely to die during follow-up (OR: 2.66, 95% CI: 1.58–4.54)"*; median survival 2,100 vs 660 days | **PMID 27747013** |
| **Distant metastases at diagnosis** | Adverse: 2.3-fold increased odds of death | **PMID 27747013** |
| **Blackmon stage** | Higher stage adverse; chemotherapy benefit concentrated in stages III–IV | Arch Bronconeumol 2025 |
| **MDM2-positive status** | Favourable relative to MDM2-negative undifferentiated pleomorphic sarcoma of the heart | PMC10501235 (25-year single-institution cardiac sarcoma series) |
| **CD3+ T-cell infiltration density** | **Favourable prognostic biomarker:** median 7.5% in patients surviving <12 months vs 70% in those surviving >12 months (p = 0.029) | **PMID 41246336** |
| **MSI-H-like genomic subtype** | Numerically longer OS (83.8 vs 47.4 months) and predicts ICI benefit, though not statistically significant in a small cohort | **PMID 39778225** |
| **Amplified TWIST1 / CDKN2A loss** | Predictive of milademetan activity (p = 0.028 for TWIST1) | **PMID 37369013** |
| **Acquired TP53 mutation** | Predicts MDM2-inhibitor resistance | **PMID 37369013** |

---

## 12. Treatment

There is **no randomised trial evidence in intimal sarcoma**; the entire evidence base is retrospective series, single-arm phase Ib/II studies, and case reports. Treatment is extrapolated from soft-tissue sarcoma practice plus entity-specific molecular targeting.

### Surgery — the only potentially curative modality

- **Pulmonary endarterectomy (PEA)** under cardiopulmonary bypass via sternotomy, sometimes with deep hypothermic circulatory arrest, is the reference operation for pulmonary-artery disease, enabling resection of proximal, centrifugally extending tumour (**PMID 38866999**). Reconstruction uses pericardial patch or pulmonary homograft (**PMID 39563855**).
- **Procedure distribution among 411 operated pooled patients:** endarterectomy 50.7%, pulmonary artery plasty 21.7%, pneumonectomy 20.4% (Arch Bronconeumol 2025).
- Surgery was attempted in 81.4% of pooled patients and *"Extended OS across all stages"* (Arch Bronconeumol 2025).
- More radical approaches (right pneumonectomy, ex vivo lung autotransplantation, stapled bovine pericardial conduits) are reported for extensive disease (**PMID 39563855**); pneumonectomy under ECMO support has been used (**PMID 42147218**).
- Cardiac/left-atrial disease requires radical resection with serial patch repair of annulus and atrium (**PMID 35348707**). *"early and comprehensive surgical resection is essential for ensuring long-term survival"* (*Front Cardiovasc Med* 2025;12:1668911).
- NCIT terms: **NCIT:C52002** (Endarterectomy); **NCIT:C15305** (Pneumonectomy).

### Cytotoxic chemotherapy

The definitive dataset is Frezza AM, et al., *Cancer* 2020;126(1):98–104 (**PMID 31536651**), a World Sarcoma Network retrospective of **72 MDM2-positive intimal sarcoma patients from 17 reference centres**:

| Regimen | n | Real-world ORR | Median PFS |
|---|---|---|---|
| **Anthracycline-based** | 66 | **38%** (2 CR 4%, 17 PR 34%, 24 SD 48%, 7 PD 14% of 50 evaluable) | **7.7 months** (advanced); median RFS 14.6 months in localised disease |
| **Gemcitabine-based** | 26 | 8% | 3.2 months |
| **Pazopanib** | 12 | 8% | 3.7 months |

Critically for a tumour sitting in the heart and great vessels: *"no anthracycline-related cardiac toxicity occurred in 26 cardiac intimal sarcoma patients."* The authors conclude *"the prognosis in patients with InS remains poor, and new active drugs and treatment strategies are needed."*

- **Standard first-line:** doxorubicin ± ifosfamide. A representative adjuvant schedule: doxorubicin 60 mg/m² + ifosfamide 1800 mg/m² + mesna 2000 mg/m², six cycles at 21-day intervals (**PMID 38866999**).
- **Other reported regimens:** gemcitabine 1000 mg/m² (D1, D8) + docetaxel 75 mg/m² q3w × 4 (**PMID 39563855**); vinorelbine + cisplatin; doxorubicin + cisplatin + ifosfamide; epirubicin + ifosfamide (**PMID 38866999**, **PMID 39563855**).
- **Chemotherapy was used in 66.4% of pooled patients (60.1% adjuvant)** and improved OS in stages III–IV but not significantly in stages I–II (Arch Bronconeumol 2025).
- NCIT/CHEBI: **NCIT:C456** / **CHEBI:28748** (Doxorubicin); **NCIT:C564** / **CHEBI:5864** (Ifosfamide); **NCIT:C66876** / **CHEBI:175901** (Gemcitabine); **NCIT:C1526** / **CHEBI:755540** (Docetaxel).

### Radiotherapy

- Used in 27.2% of pooled patients, with adjuvant chemoradiotherapy in 61.4% of those (Arch Bronconeumol 2025).
- **Doses 50–66 Gy in conventional fractionation**; a representative adjuvant course was **60 Gy in 30 fractions by helical tomotherapy IMRT**, tolerated with only mild dysphagia (**PMID 38866999**).
- **Neoadjuvant RT** reported in two case reports for tumour downsizing; **reirradiation** at 24 Gy in 4 fractions for recurrence; **SBRT** for lung metastases (**PMID 38866999**, **PMID 39563855**).

### Targeted therapy

**MDM2–p53 antagonists — the mechanistically rational class:**

- **Milademetan (NCIT:C141432; milademetan tosylate NCIT:C107384)** — the only MDM2 inhibitor with a dedicated intimal-sarcoma trial. Koyama T, et al., open-label phase Ib/II **NCCH1806/MK004**, *Cancer Discov* 2023;13(8):1814–1825 (**PMID 37369013**): 11 enrolled, 10 efficacy-evaluable, dosed 260 mg orally once daily for 3 days every 14 days (twice per 28-day cycle). *"two patients (20%) showed durable responses for >15 months."* The Gozzellino review summarises: *"Two of the enrolled patients (n=10) presented stable disease for > 15 months, while one case who withdrew from the study showed 32.7% tumor shrinkage"* (**PMID 41853258**). Resistance mechanism: *"acquired TP53 mutations"* in serial liquid biopsies. Biomarkers of benefit: amplified *TWIST1* (p=0.028) and *CDKN2A* loss.
- **Brigimadlin (BI 907828)** — LoRusso P, et al., phase Ia first-in-human, *Cancer Discov* 2023 (doi:10.1158/2159-8290.CD-23-0153; PMID 37269344): 54 patients, MTD 60 mg and 45 mg on two schedules, **11.1% ORR and 74.1% disease control rate** overall with strongest activity in liposarcoma; nausea 74.1%, vomiting 51.9%. **Intimal sarcoma is not mentioned in this record** — I note this explicitly because brigimadlin is often cited loosely as an intimal-sarcoma drug. Its relevance here is class-level (MDM2-amplified, TP53-wild-type biology), not demonstrated.
- Class assessment: *"While preclinical studies showed promise, clinical trials have not demonstrated definitive benefits… further research is needed to optimize the translation of MDM2 inhibitors into the clinical setting"* (Tortorelli I, et al. *Curr Opin Oncol* 2025;37:324–330; **PMID 40464483**).

**Tyrosine kinase inhibitors:**
- **Pazopanib (NCIT:C74547 / CHEBI:71219)** — ORR 8%, median PFS 3.7 months (**PMID 31536651**); strong preclinical rationale: in the PIS-1 cell model, *"pazopanib treatment suppressed both cell proliferation in vitro and xenograft tumor growth"* (**PMID 30925179**).
- **Imatinib (NCIT:C62035 / CHEBI:45783)** — given to 4/13 patients at a single centre with no definitive disease control (**PMID 28501860**); minimal benefit (**PMID 38866999**).
- **Dasatinib** — active against primary intimal sarcoma cells in vitro (**PMID 20685895**); not clinically validated in this disease.
- **Anlotinib, apatinib (VEGFR2 inhibitor), sunitinib, regorafenib** — reported in case-level use (**PMID 39563855**, **PMID 41246336**, **PMID 41853258**).
- Dewaele's conclusion remains the governing principle: *"targeting multiple RTKs and aberrant downstream effectors might be required to improve the therapeutic outcome"* (**PMID 20685895**).

**CDK4/6 inhibitors:** Not yet trialled in intimal sarcoma but strongly supported by the 81% rate of CDK4 gain/CDKN2A-B loss. Wang et al.: *"Given the frequent cell cycle dysregulation and the observed PD-L1 expression in a subset of patients, CDK4/6 inhibitors and PD-1/PD-L1 inhibitors warrant further clinical investigation"* (**PMID 41246336**). Park et al. propose CDK4/6 inhibitors specifically for CNV-H patients (**PMID 39778225**). Candidate agents: **palbociclib (NCIT:C49176 / CHEBI:85993)**, ribociclib, abemaciclib.

### Immunotherapy

This is the most consequential recent development, and it splits by molecular subtype:

- **MSI-H / MMR-deficient (≈12%):** Park et al. report two pembrolizumab-treated MSI-H-like patients — SNU09 achieved complete remission, with *"nodules disappeared at the first response evaluation, 2.4 months"* after initiation and sustained 2-year remission; SNU13 had initial SD/PR then progression at 6.5 months (**PMID 39778225**). In Lynch syndrome, pembrolizumab produced heterogeneous metastatic responses (**PMID 36743879**) and ipilimumab+nivolumab then pembrolizumab gave *"sustained disease stability for over 65 months"* (**PMID 42147218**).
- **MMR-proficient, low-TMB disease also responds in some patients:** Ribeiro et al. *"report three cases of advanced InS patients experiencing partial response to pembrolizumab-based therapy despite low tumor mutational burden and absence of mismatch-repair deficiency"* (**PMID 38745586**).
- **PD-L1 expression is common:** 6/8 evaluable IS positive, 3/8 with >50% tumour-cell staining (**PMID 41246336**); PD-L1 expressed in all 5 cases of the Gozzellino series, highest where *CD274* was amplified (**PMID 41853258**). Sintilimab (anti-PD-1) produced >14 months progression-free adjuvant control in one patient and >56 months of tumour control in combination with chemotherapy and anlotinib in another (**PMID 41246336**).
- **Caution:** Gozzellino et al. warn that *"genetic alterations should be carefully considered prior to immunotherapy administration,"* given the association of MDM2/EGFR amplification with hyperprogression in other malignancies — though Wang et al. observed no hyperprogression in their MDM2-gained patients (**PMID 41246336**).
- NCIT: **NCIT:C106432** (Pembrolizumab).

### Gene therapy, cell therapy, RNA-based therapy

**None reported for intimal sarcoma.** No gene therapy, CAR-T, stem-cell, ASO, siRNA, or mRNA approach has been described for this entity in any retrieved source. Not applicable at present.

### Pharmacogenomics

**No CPIC/PharmGKB guideline specific to intimal sarcoma was retrievable.** Standard sarcoma pharmacogenomic considerations (e.g. anthracycline cardiotoxicity) apply generically; notably, the Frezza series found **no anthracycline cardiotoxicity in 26 cardiac intimal sarcoma patients** (**PMID 31536651**), which is reassuring for the subgroup where it would be most feared.

### Supportive care and rehabilitation

Symptom-directed: oxygen, diuresis and right-heart-failure management, analgesia, and management of haemoptysis. Post-pneumonectomy/post-PEA pulmonary rehabilitation is standard thoracic practice. **No intimal-sarcoma-specific supportive-care or rehabilitation literature was retrievable.**

### Experimental treatments and clinical trials

A ClinicalTrials.gov query on condition "intimal sarcoma" returned **no intimal-sarcoma-specific trial**; only broad soft-tissue/bone sarcoma baskets that can enrol these patients:
- **NCT03277924** — Sunitinib and/or nivolumab plus chemotherapy in advanced soft tissue and bone sarcomas (phase 1/2, completed, start 2017-05-31).
- **NCT06239272** — NRSTS2021, risk-adapted study with maintenance pazopanib, limited-margin dose-escalated RT and selinexor in non-rhabdomyosarcoma soft tissue sarcoma (phase 1/2, recruiting, start 2024-03-27).
- **NCT02180867** — Preoperative RT ± chemotherapy or pazopanib in resectable NRSTS (phase 2/3, completed, start 2014-08-12).

The dedicated **NCCH1806/MK004** milademetan study (**PMID 37369013**) is the only intimal-sarcoma-specific interventional study retrieved; its NCT identifier was not returned in my searches.

### Treatment algorithm (synthesised from the retrieved evidence)

1. **Suspect it** — any "pulmonary embolism" that is FDG-avid (SUVmax >3.3), forms acute angles with the vessel wall, shows a wall-eclipsing sign, enhances, or fails to respond to anticoagulation.
2. **Confirm** — CTPA + FDG-PET/CT + CMR; tissue via surgery (preferred) or endovascular/ICE-guided biopsy, weighing the 12.5% procedural complication rate.
3. **Characterise** — MDM2 FISH/DISH; if negative, MDM4/CDK6 and methylation profiling; add NGS panel with **MSI/TMB and MMR IHC**; germline referral if MMR-deficient.
4. **Resect completely if at all possible** — PEA ± arterioplasty ± pneumonectomy; complete resection is the dominant survival determinant.
5. **Adjuvant anthracycline-based chemotherapy** (doxorubicin ± ifosfamide), the regimen class with 38% real-world ORR, plus **adjuvant RT 50–66 Gy** to the tumour bed for local control.
6. **At recurrence/advanced disease, stratify by genomics:**
   - MSI-H / MMR-deficient / Lynch → **anti-PD-1** (pembrolizumab; or ipilimumab+nivolumab)
   - PD-L1-high or TIL-rich MMR-proficient → anti-PD-1 is reasonable per case-series evidence
   - MDM2-amplified, TP53-wild-type → **MDM2 antagonist on trial** (milademetan class), with liquid-biopsy monitoring for acquired TP53 mutation
   - CDK4-amplified / CDKN2A-B-deleted → **CDK4/6 inhibitor on trial**
   - PDGFRA/KIT-altered → multi-TKI, with the caveat that single-agent TKIs have not achieved durable control
7. **Combination strategies** (chemotherapy + antiangiogenic + anti-PD-1, as in the >56-month responder) are supported only by case-level evidence.

---

## 13. Prevention

### Primary prevention

**None available.** There is no vaccine, no modifiable exposure of established causal relevance, and no chemoprevention. The disease arises from spontaneous somatic amplification events. Smoking cessation, diet, and exercise have **no demonstrated effect** on risk — and the 81.5% never-smoker rate argues the dominant soft-tissue-sarcoma lifestyle levers simply do not apply here.

The only theoretically actionable primary-prevention lever is **minimising unnecessary therapeutic thoracic irradiation**, and the radiation link is explicitly unproven (*Front Cardiovasc Med* 2025;12:1668911).

### Secondary prevention (early detection)

**No population screening programme exists or would be justified** at an incidence of 0.001–0.003% of tumours. The practical equivalent of secondary prevention in this disease is **diagnostic vigilance**: 47% of cases are initially misdiagnosed as PE and 39% are anticoagulated or thrombolysed (**PMID 27747013**); 70.6% are initially suspected of thromboembolism (Arch Bronconeumol 2025). Because each doubling of diagnostic delay raises odds of death by 46% (**PMID 27747013**), **systematically re-imaging anticoagulation-refractory "PE" with FDG-PET/CT is the highest-value preventive intervention available.**

### Tertiary prevention

- **Complete R0 resection** to prevent local recurrence (which affects ~50% post-resection).
- **Adjuvant chemotherapy and radiotherapy** (60.1% of chemo use is adjuvant; RT 50–66 Gy) to reduce local and distant failure (**PMID 38866999**; Arch Bronconeumol 2025).
- **Structured surveillance imaging** of the primary bed plus bone, brain, and liver, matching the observed recurrence distribution (42.5% / 11.3% / 8.5% / 6.6%).
- **Anthracyclines are safe in cardiac intimal sarcoma** — no cardiotoxicity in 26 patients (**PMID 31536651**) — so fear of cardiotoxicity should not be a reason to withhold the most active regimen.

### Immunization

**Not applicable** — no infectious aetiology.

### Genetic screening and counselling

- **No carrier screening, prenatal testing, or PGD applies** to the sporadic disease.
- **Lynch-syndrome evaluation is warranted** when a tumour is MSI-H or shows MMR-protein loss. Park et al.: *"evaluating the MSI status in intimal sarcoma is warranted"* (**PMID 39778225**). The two reported Lynch cases (**PMID 36743879**, **PMID 42147218**) establish that an intimal sarcoma can be the sentinel or a component tumour of a hereditary cancer syndrome. Where a pathogenic germline MMR variant is confirmed, standard **Lynch-syndrome cascade testing and surveillance (colonoscopy, endometrial, urothelial)** apply — those protocols are well established and are the real preventive yield from this finding, since intimal sarcoma itself cannot be screened for.
- **Risk stratification models for intimal sarcoma do not exist.**

### Public health and environmental interventions

**Not applicable.** No sanitation, vector-control, or environmental-remediation intervention is relevant.

### Prophylaxis

**No prophylactic medication or procedure exists.** Note a negative recommendation that matters: **empirical anticoagulation/thrombolysis for a presumed PE is actively harmful** when the lesion is an intimal sarcoma, exposing the patient to bleeding risk while the tumour progresses.

---

## 14. Other Species / Natural Disease

### Taxonomy

- **NCBITaxon:9606** (*Homo sapiens*) — the species in which this disease is defined and essentially exclusively described.
- **NCBITaxon:10090** (*Mus musculus*) — experimental host only (see §15).
- **NCBITaxon:9615** (*Canis lupus familiaris*) — single reported case of an analogous but **not identical** entity (below).

### Natural disease in other species

**No naturally occurring MDM2-amplified intimal sarcoma has been reported in any non-human species.** My PubMed search for intimal sarcoma combined with dog/canine/animal/veterinary terms returned 18 records, of which only one is a genuine naturally occurring animal vascular intimal tumour:

**Ranck RS, Linder KE, Haber MD, Meuten DJ. "Primary intimal aortic angiosarcoma in a dog." *Vet Pathol* 2008;45(3):361–364 (PMID 18487494; doi:10.1354/vp.45-3-361).** A 4-year-old spayed female German Shepherd presented with multi-organ thromboembolic disease; necropsy showed *"aneurysmal dilatation of the aorta"* with *"a friable, necrotic mass attached to the endothelial surface"*, and histology showed *"plump neoplastic spindle cells formed a plaque-like mass arising from the intima"* extending into the lumen with tumour cells within thromboembolic infarcts. IHC: vimentin+, CD31+, occasional factor VIII-related antigen+, cytokeratin− and SMA−, confirming **endothelial** origin. The authors note the human counterpart *"is a rare malignancy in humans"* and that this was the first canine report.

**Important interpretive caveat:** this canine tumour is an **intimal angiosarcoma (CD31-positive, endothelial)**, which in the human classification is a *differential diagnosis* of intimal sarcoma, not intimal sarcoma itself (which is CD31/ERG-negative). It is therefore a **phenotypic and anatomic analogue, not a molecular model** of MONDO:0006255. It does align with the human aortic series, where *"half of aortic intimal sarcomas are histologically undifferentiated and express endothelial and epithelial markers (epithelioid angiosarcoma)"* (**PMID 25393249**).

### Breed

The single canine report involved a **German Shepherd Dog**. No VBO identifier was looked up in this session, and n=1 supports no breed predisposition claim.

### Orthologous genes

*MDM2*, *CDK4*, *PDGFRA*, *CDKN2A*, and *TP53* are deeply conserved across mammals, and *Mdm2*/*Trp53* mouse orthologs underpin the entire MDM2–p53 field. **However, I did not retrieve NCBI Gene IDs for these orthologs in this session and therefore do not list them**, in keeping with the requirement not to state unverified identifiers.

### Comparative pathology and evolutionary conservation

- The **MDM2–p53 regulatory axis is one of the most conserved tumour-suppressor circuits in vertebrates**, which is why murine xenograft and PDX systems reproduce intimal sarcoma biology adequately (§15) even without a naturally occurring animal counterpart.
- **No OMIA entry for intimal sarcoma was retrievable**, and no comparative-pathology study of this entity across species exists in the retrieved literature.

### Transmission

**No zoonotic potential and no cross-species transmissibility.** Intimal sarcoma is a non-transmissible somatic neoplasm. Not applicable.

---

## 15. Model Organisms

### In vitro / cellular models

**PIS-1 — the only named intimal sarcoma cell line retrieved.** Sanada TJ, et al. "Characterization of pulmonary intimal sarcoma cells isolated from a surgical specimen: In vitro and in vivo study." *PLoS One* 2019;14(3):e0214654 (**PMID 30925179**; doi:10.1371/journal.pone.0214654). *"Pulmonary intimal sarcoma (PIS) constitutes a rare sarcoma originating from the intimal cells of pulmonary arteries."* PIS-1 cells were cultured from a resected specimen; they are **vimentin+, MDM2+, CD44+**, show **autonomous proliferation, anchorage-independent growth, and tumorigenicity in immunocompromised mice**, and *"highly expressed tyrosine kinase receptors"*. Pazopanib suppressed proliferation in vitro and xenograft growth in vivo — making PIS-1 the principal cell-based platform for TKI testing in this disease.

**Sarcoma-like cells (SCLs) from CTEPH endarterectomy tissue.** Jujo T, et al. *Int J Oncol* 2012;41(2):701–711 (**PMID 22641194**; doi:10.3892/ijo.2012.1493). SCLs isolated at the 2nd passage of myofibroblast-like cells from pulmonary endarterectomy specimens were *"hyperproliferative, anchorage-independent, invasive and serum-independent."* A follow-up study implicated **matrix metalloproteinases** in their invasive phenotype (*PLoS One* 2014; **PMID 24489925**).

**No iPSC or organoid model of intimal sarcoma was retrievable**, and no entry in Cellosaurus was confirmed in this session.

### Mouse models

**Xenograft model of pulmonary artery intimal sarcoma (the closest thing to a disease-specific in vivo model).** From the same SCL work (**PMID 22641194**): *"C.B-17/lcr-scid/scidJcl mice injected subcutaneously with SCLs developed solid, undifferentiated tumors at the site of injection, and those injected intravenously with SCLs via the tail vein developed tumors which grew along the intimal surface of the pulmonary vessels, thus, demonstrating the high tumorigenic potential of these cells."*

This is the key phenotype-recapitulation result in the field: **the intravenous route reproduces the defining anatomic behaviour — intimal growth along pulmonary vessels — not merely a subcutaneous tumour mass.** The authors state: *"A further investigation of this mouse model with SCLs may elucidate the mechanism(s) underlying the development of pulmonary intimal sarcoma."*

**Patient-derived xenografts (PDX):**
- Giner F, Machado I, Rubio-Martínez LA, et al. *Int J Mol Sci* 2023;24(8):7535 (**PMID 37108696**). Subcutaneous ~2 mm tumour fragments from a surgical specimen were implanted into **male nude mice**; tissue was held in RPMI 1640 with antibiotics at 37 °C for <6 h before transplantation, and mice were sacrificed at 15–20 mm tumour size. The xenograft *"showed cells presenting a spindle configuration with aggressive changes, such as major nuclear pleomorphism, high cellular density, and abundant mitosis."* Marker drift was observed: *"Interestingly, p16 expression lost intensity both in local recurrences and in the xenografted tumour"*, while PDGFRA, hTERT and pan-TRK gained expression and Ki-67 rose from 10% to 25%.
- Wang Y, Wozniak A, Cornillie J, Avilés P, Debiec-Rychter M, Sciot R, Schöffski P. *Int J Mol Sci* 2022;23:7454 (**PMID 35806460**; doi:10.3390/ijms23137454). Seven PDX models spanning *"five distinct histological subtypes of soft tissue sarcoma: dedifferentiated liposarcoma, leiomyosarcoma, undifferentiated sarcoma, intimal sarcoma and CIC-rearranged sarcoma"* were used to test plocabulin over 22 days against doxorubicin and controls; three subtypes showed *"extensive central necrosis, associated with significant tumour regression"* attributable to the drug's vascular-disrupting mechanism. This demonstrates that **an intimal sarcoma PDX exists in an established preclinical sarcoma platform** and is used for drug screening.

### Genetic models

**No knockout, knock-in, conditional, transgenic, or humanised genetically engineered mouse model of intimal sarcoma was retrievable.** There is no reported GEMM driving Mdm2 amplification in arterial intima. This is a substantive gap: all current in vivo work is **transplantation-based (xenograft/PDX), not autochthonous**, so the initiation step of the causal chain in §6 (step 1) has never been modelled experimentally.

### Induced models

**None reported.** No drug-induced, surgically induced, or radiation-induced animal model of intimal sarcoma was retrievable — notable given the speculative radiation-aetiology hypothesis, which therefore remains untested experimentally.

### Phenotype recapitulation and limitations

| Aspect | Recapitulated? |
|---|---|
| Spindle/pleomorphic undifferentiated histology | **Yes** — PDX shows it, with *increased* aggressiveness vs primary (**PMID 37108696**) |
| Intimal/intravascular growth pattern | **Yes, uniquely** in the IV-injected SCL/SCID model (**PMID 22641194**) |
| MDM2/CDK4 amplification and p16 status | **Partially** — primary tumour CDK4 amplification (13.6 copies) retained, but **p16 expression drifts in the xenograft** (**PMID 37108696**) |
| RTK (PDGFRA, hTERT, pan-TRK) expression | Present and even **gained** in xenograft — marker drift is a limitation for biomarker studies |
| Immune microenvironment (PD-L1, TILs, M2 macrophages, tertiary lymphoid structures) | **Not recapitulated** — all models are in immunodeficient hosts (nude, SCID), so the entire immuno-oncology arm of §6 and §12 **cannot be studied in any existing model** |
| Haemodynamic consequences (pulmonary hypertension, RV failure) | **Not recapitulated** — no model reproduces the clinical physiology |
| Spontaneous tumour initiation from normal intima | **Not modelled** — no GEMM |

### Research applications supported by current models

Drug screening (pazopanib, plocabulin, doxorubicin), invasion/MMP biology, histological and immunophenotypic drift under passage, and tumorigenicity assays. **Not supported:** immunotherapy mechanism studies, tumour-initiation studies, and physiological/haemodynamic studies.

### Model databases

No MGI, RGD, ZFIN, FlyBase, WormBase, IMSR, EMMA, or MMRRC entry specific to intimal sarcoma was retrievable in this session. The models above exist only as published laboratory resources, not as deposited, catalogued strains or lines.

---

## Evidence Summary Table (primary sources used, by evidence type)

| PMID / ID | Citation | Evidence type | What it establishes |
|---|---|---|---|
| **34312479** | Koelsche C, et al. *Mod Pathol* 2021;34:2122–9 | Human tissue, genomic + epigenomic (n=35) | MDM2/MDM4/CDK6 mutual exclusivity; co-amplifications; shared ISA/cardiac-UPS methylation class |
| **20685895** | Dewaele B, et al. *Cancer Res* 2010;70:7304–14 | Human tissue + in vitro (n=21) | PDGFRA amplification as hallmark; PDGFRA/EGFR coactivation; dasatinib sensitivity |
| **39778225** | Park C, et al. *ESMO Open* 2025;10:104097 | Human multi-omics (n=38 patients/42 samples) | CNV-H vs MSI-H-like subtypes; immune-desert vs immune-inflamed; pembrolizumab CR |
| **41246336** | Wang B, et al. *Front Immunol* 2025;16:1668537 | Human multi-omics (n=31 IS + 35 AS) | 81% cell-cycle dysregulation; PD-L1; CD3+ density as prognostic factor |
| **41853258** | Gozzellino L, et al. *Front Immunol* 2026;17:1723978 | Human genomic + immune (n=5) | 100% MDM2 + CPM + SLC35E3 co-amplification; TIS scores; immune infiltrate |
| **24625414** | Neuville A, et al. *Am J Surg Pathol* 2014;38:461–9 | Human clinicopathologic (n=100) | Intimal sarcoma = 42% of primary cardiac sarcomas; MDM2 amplification restricted to intimal sarcoma |
| **25393249** | Staats P, Tavora F, Burke AP. *Pathology* 2014;46:596–603 | Human clinicopathologic (n=26) | Aortic/iliofemoral distribution; half are undifferentiated/epithelioid angiosarcoma-like |
| **27747013** | Bandyopadhyay D, et al. *J Thorac Dis* 2016;8:2592–601 | Pooled human (n=391) | Symptom frequencies; 47% PE misdiagnosis; delay→mortality OR; chemotherapy OR |
| Arch Bronconeumol 2025;61:536–543 | Kashizaki F, et al. doi:10.1016/j.arbres.2024.12.012 | Systematic review (n=643, 264 studies) | Modern median OS 31 mo; Blackmon stage distribution; PET sensitivity; surgical mix |
| **31536651** | Frezza AM, et al. *Cancer* 2020;126:98–104 | Multicentre retrospective (n=72) | Anthracycline rwORR 38%, PFS 7.7 mo; gemcitabine and pazopanib 8% |
| **37369013** | Koyama T, et al. *Cancer Discov* 2023;13:1814–25 | Phase Ib/II trial (n=11) | Milademetan 20% durable responses; TP53 resistance mutations |
| **38745586** | Ribeiro MF, Demicco EG, Razak ARA. *Ther Adv Med Oncol* 2024;16 | Human case series (n=3) | Pembrolizumab PRs despite low TMB and MMR proficiency |
| **36743879** / **42147218** | Mounai Y 2023 / Nigi A 2026 | Human case reports | Lynch syndrome as a germline predisposition; durable ICI responses |
| **30925179** | Sanada TJ, et al. *PLoS One* 2019;14:e0214654 | In vitro + xenograft | PIS-1 cell line; pazopanib activity |
| **22641194** | Jujo T, et al. *Int J Oncol* 2012;41:701–11 | In vitro + mouse model | SCID mouse model reproducing intimal growth along pulmonary vessels |
| **37108696** | Giner F, et al. *Int J Mol Sci* 2023;24:7535 | PDX, nude mouse | Xenograft histology and marker drift |
| **35806460** | Wang Y, et al. *Int J Mol Sci* 2022;23:7454 | PDX drug screening | Intimal sarcoma PDX in a 5-subtype preclinical panel |
| **18487494** | Ranck RS, et al. *Vet Pathol* 2008;45:361–4 | Veterinary (canine, n=1) | Only reported naturally occurring animal aortic intimal tumour (angiosarcoma) |
| **42187516** / **40464483** | López Subires 2026 / Tortorelli 2025, *Curr Opin Oncol* | Narrative reviews | Current synthesis; MDM2-inhibitor class assessment |

---

## Explicit Gaps (no retrievable evidence in this session)

1. **Orphanet ORPHA number and MeSH descriptor** — no xref in MONDO; not independently retrievable.
2. **Population-based incidence** (SEER or national registry rate per 100,000) for ICD-O 9137/3.
3. **Metabolomics, lipidomics, and proteomics** datasets — no HMDB, MetaboLights, Metabolomics Workbench, PRIDE, or ProteomeXchange entries found.
4. **Formal quality-of-life instrument data** (EQ-5D, SF-36, PROMIS) and ICF disability coding.
5. **Functional genomics screens** (DepMap/CRISPR/RNAi) specific to intimal sarcoma.
6. **Genetically engineered mouse model** — none exists; all in vivo work is transplantation-based in immunodeficient hosts.
7. **An intimal-sarcoma-specific single-cell or spatial transcriptomic atlas.**
8. **OMIA entry / veterinary ortholog disease** — the one canine case is an intimal *angiosarcoma*, a different lineage.
9. **ICD-11 and ICD-O codes** were obtained from a Pathology Outlines search snippet only; the source page returned HTTP 429 and I could not verify them against the page body or against the ICD browser directly.
10. **5-year and 10-year survival rates** from any registry.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 46 |
| Resolved | 45 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| References weighed for topical relevance | 45 |
| On topic | 33 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `PMID:34312479` (17 mentions) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 97 |
| Resolved | 80 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 15 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 3 |
| Terms named correctly | 1 |
| Terms named as a **different** term | 2 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `HP:0002105` (2 mentions) - the report calls it "Mucosal/intimal surface disruption **leads to** **haemoptysis"; HP calls it **Hemoptysis**
- `UBERON:0002523` (2 mentions) - the report calls it "mesenchymal/subendothelial precursor cell in the tunica intima", "A **mesenchymal/subendothelial precursor cell in the tunica intima"; UBERON calls it **tunica intima**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `UBERON:0002523` - called "mesenchymal/subendothelial precursor cell in the tunica intima", "A **mesenchymal/subendothelial precursor cell in the tunica intima"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `EFO:1000305` (1 mention), reported as "EFO"
- `MDM2:CEP12` (1 mention)