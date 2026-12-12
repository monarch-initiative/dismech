---
provider: claude_code
model: not recorded
cached: false
start_time: '2026-12-10T18:55:35.102557'
end_time: '2026-12-10T19:03:35.408944'
duration_seconds: 480.31
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Familial Myoclonus 1
  mondo_id: MONDO:0100093
  category: Mendelian
  causal_genes: NOL3
  omim_id: OMIM:614937
  synonyms: FCM; MYOCL1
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
  - not recorded
  web_search_requests: 3
  num_turns: 16
  total_cost_usd: 2.23695107
  session_id: 8dd11b72-2c46-44e2-b067-643a31354ccf
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 109
  retrieval_calls: 106
  assistant_text_blocks: 3
citation_count: 16
reference_validation:
  total_references: 21
  verified: 21
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 14
  quotes_valid: 14
  relevance_assessed: 21
  on_topic: 10
  validator_version: 0.8.0
term_validation:
  total_terms: 62
  verified: 55
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 48
  labels_matching: 48
  not_configured: 6
  not_configured_terms:
  - MEDGEN:761667
  - UMLS:C3539916
  - GARD:0026043
  - ORPHA:319189
  - MGI:1925938
  - RGD:708558
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Familial Myoclonus 1
- **MONDO ID:** MONDO:0100093 (if available)
- **Causal gene(s):** NOL3
- **OMIM:** OMIM:614937
- **Synonyms:** FCM; MYOCL1
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Familial Myoclonus 1** covering all of the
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

Still gathering sources: the main PubMed/PMC pages blocked direct fetching, so I'm pulling the primary paper through the NCBI and Europe PMC APIs and verifying ontology terms next.

I fetched all four searches and the abstracts for every returned PMID, plus the citing-paper link lookup. The main negative result: none of the 11 citing papers reports a new NOL3 family, and the only NOL3-specific myoclonus paper (Macerollo 2014) has no abstract in PubMed, so its result is not available here.

**Gaps and caveats**
- I did not fetch PMID 22926851 itself, so I cannot say what that paper reported.
- The elink call returned 11 citing PMIDs. I did not verify that this list is complete.
- The neuron search (task 4) returned 29 PMIDs out of a total of 74. Records 15–25 of the efetch batch were cut off, and I only have a model-extracted summary of them. Quotes from those records are marked "(summary)".
- PubMed has no abstract for PMID 25138476 (Macerollo) or PMID 42214118 (Caputo).
- No abstract in any of the four searches mentions piracetam.
- "ARC" is ambiguous. In the neuron literature it usually means the activity-regulated cytoskeletal protein (Arc/Arg3.1), not the NOL3 gene product. Several task-4 hits are the former.

Final URLs read:
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/elink.fcgi?dbfrom=pubmed&linkname=pubmed_pubmed_citedin&id=22926851
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=(Nol3%20OR%20%22apoptosis%20repressor%20with%20caspase%20recruitment%20domain%22)%20AND%20(knockout%20OR%20%22deficient%20mice%22)&retmax=30
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=%22cortical%20myoclonus%22[Title]%20AND%20(treatment%20OR%20review)%20AND%202015:2026[dp]&retmax=30
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=NOL3%20AND%20(neuron%20OR%20brain%20OR%20hippocampus%20OR%20ischemia)&retmax=30
- Four efetch batches (abstract text) covering the PMIDs listed below.

---

## 1. Citing papers of PMID 22926851 (11 returned)

**NOL3 / myoclonus relevance**
- **25138476**, Macerollo A et al., *J Neurol* 2014, "Screening of mutations in NOL3 in a myoclonic syndromes series." This is the only NOL3-specific myoclonus paper in the set. The PubMed record has no abstract, so I cannot report its result. Full text (PMC4155162) would need to be fetched separately.
- **29416935**, van den Ende T et al., *Tremor Other Hyperkinet Mov* 2018, "Familial Cortical Myoclonic Tremor and Epilepsy, an Enigmatic Disorder: From Phenotypes to Pathophysiology and Genetics. A Systematic Review." Treatment: "Preferred treatment is with valproate (mind teratogenicity), levetiracetam, and/or clonazepam." No NOL3 mention in the abstract.
- **37021642**, Corbett MA et al., *Epilepsia* 2023, "Genetics of familial adult myoclonus epilepsy: From linkage studies to noncoding repeat expansions." Reviews repeat expansions in six genes ("discovery of noncoding TTTTA and inserted TTTCA pentanucleotide repeat expansions within six different genes"). NOL3 is not mentioned.
- **37565562**, Zhou B et al., *Mol Biol Evol* 2023, "Comparative Genomic Analysis Identifies Great-Ape-Specific Structural Variants and Their Evolutionary Relevance." NOL3 is one of the GSSV-regulated genes ("GSSV-regulated genes (such as NOL3) that potentially contribute to the altered brain development") in great apes. This is evolutionary and not disease-related.

**Not relevant** (no NOL3 or myoclonus content in the abstract): 42792888 (CTCF intellectual disability), 38359179 (antisocial personality rPTVs), 31788041 (ARC in cancer review), 30355503 (KMT2B dystonia), 25862482 (spinocerebellar ataxia genetics), 25748564 (placental EMID2 methylation), 25201102 (RNA-binding protein review).

**Additional NOL3 families or patients:** none found in the citing set.

**SCN8A familial myoclonus (PMID 29726066)**
- Wagnon JL et al., *Hum Mutat* 2018, "Partial loss-of-function of sodium channel SCN8A in familial isolated myoclonus."
- Novel heterozygous p.Pro1719Arg variant in a pedigree: "a small pedigree with five family members affected with autosomal dominant upper limb isolated myoclonus" (no seizures or cognitive impairment). Functional study showed greatly reduced Nav1.6 activity.
- "Hypomorphic alleles of Scn8a in the mouse are known to result in similar movement disorders."

**Mouse knockout data:** see task 2 below (PMID 31356897 is the only neurological Nol3-knockout paper found).

---

## 2. Nol3/ARC knockout mouse papers (esearch, 16 hits)

**Neurological phenotype: one paper.**
- **31356897**, Kronenberg G et al., *Neuroscience* 2019, "Reduced Hippocampal Neurogenesis in Mice Deficient in Apoptosis Repressor with Caspase Recruitment Domain (ARC)." This is the only neurological Nol3-knockout paper in the results. "the number of calretinin (CR)-positive immature postmitotic neurons are reduced in the hippocampus of ARC-/- mice." Also: "proliferation and survival of BrdU birth-dated cells are strongly reduced in the absence of ARC." Hippocampal BDNF protein was increased.

**Other Nol3/ARC knockout papers (non-neurological):**
- **16505176**, Donath S et al., *Circulation* 2006, "Apoptosis repressor with caspase recruitment domain is required for cardioprotection in response to biomechanical and ischemic stress." "ARC-deficient mice developed accelerated cardiomyopathy compared with littermate controls."
- **22082675**, Zaiman AL et al., *Circulation* 2011, "A critical role for the protein apoptosis repressor with caspase recruitment domain in hypoxia-induced pulmonary hypertension." "ARC-deficient mice exhibited diminished vascular remodeling."
- **22037876**, Medina-Ramirez CM et al., *Cancer Res* 2011, "Apoptosis inhibitor ARC promotes breast tumorigenesis, metastasis, and chemoresistance." Deletion of nol3 "decreased primary tumor burden."
- **17142834**, Foo RS et al., *J Biol Chem* 2007, "Ubiquitination and degradation of the anti-apoptotic protein ARC by MDM2." Background sentence: "The ARC knock-out mouse developed larger infarct in response to ischemia-reperfusion."
- **25596718**, Mitchell AS et al., *Apoptosis* 2015, "Functional, morphological, and apoptotic alterations in skeletal muscle of ARC deficient mice." "lower maximum tetanic force, as well as a shift towards a greater proportion of type II fibers in ARC KO mice."
- **27106802**, Magarin M et al., *J Mol Cell Cardiol* 2016, "Embryonic cardiomyocytes can orchestrate various cell protective mechanisms to survive mitochondrial stress." "adult cHccs(+/-),Arc(-/-) mice exhibit normal cardiac morphology and function."
- **26709830**, McKimpson WM et al., *PLoS One* 2015, "The Cell Death Inhibitor ARC Is Induced in a Tissue-Specific Manner by Deletion of the Tumor Suppressor Gene Men1..." "ARC is not required for tumor development in this syndrome."
- **32816906**, Wang Q et al., *Cancer Res* 2020, "ARC Is a Critical Protector against Inflammatory Bowel Disease (IBD) and IBD-Associated Colorectal Tumorigenesis." "ARC-deficient mice exhibited substantially higher susceptibility to dextran sulfate sodium (DSS)-induced IBD."
- **30970510**, Yingjie K et al., *Biomed Pharmacother* 2019, "Apoptosis repressor with caspase recruitment domain deficiency accelerates ischemia/reperfusion (I/R)-induced acute kidney injury..." "ARC deficiency markedly accelerated renal dysfunction."

**Hits that are not Nol3 knockouts:**
- 23072575 (fungal "NOL3" nitric oxide synthase-like gene).
- 22404904 (Arc/Arg3.1 and inducible BDNF knockout; not Nol3).
- 35414011 (rat ATXN1L knockout adenovirus, miR-142-3p/ATXN1L/HDAC3/NOL3 axis in cardiomyocytes).
- 23382383 (Foxo3a knockout and ARC transgenic mice, cardiac).
- 24440909 (in vivo ARC "depletion"; the abstract does not say knockout).
- 33667344 (ARC in diabetes; the abstract does not state a knockout).

**Myoclonus or motor phenotype in any Nol3 knockout:** none found.

---

## 3. Cortical myoclonus diagnosis and treatment reviews (esearch, 15 hits, plus one from task 1)

Most relevant reviews:
1. **37948946**, Latorre A et al., *Clin Neurophysiol* 2023, "Rethinking the neurophysiological concept of cortical myoclonus." Diagnosis: "These include the presence of giant somatosensory evoked potentials, enhanced long-latency reflexes." Also: "their application can be difficult in practice and, as a result, they are fulfilled only by a minority of patients." Covers giant SEP, LLR and EEG-jerk-locked discharges. C-reflex and back-averaging are not named in the abstract.
2. **39559741**, Canafoglia L et al., *Clin Neurophysiol Pract* 2024, "A Reappraisal on cortical myoclonus and brief Remarks on myoclonus of different Origins." "Neurophysiological techniques play a crucial role in accurately classifying myoclonic phenomena."
3. **32417917**, Latorre A et al., *Brain* 2020, "Unravelling the enigma of cortical tremor and other forms of cortical myoclonus." "Cortical tremor is considered a rhythmic variant of cortical myoclonus." Discusses FCMTE and cerebellar mechanisms.
4. **33841303**, Assenza G et al., *Front Neurol* 2021, "Perampanel Improves Cortical Myoclonus and Disability in Progressive Myoclonic Epilepsies..." Treatment: "Nine out of 11 individuals improved their disability related to the action myoclonus." No prospective trials were found.
5. **29416935** (van den Ende 2018, from task 1): treatment sentence quoted above (valproate, levetiracetam, clonazepam).

Other relevant papers:
- **24796722**, Goto M et al., *Brain Dev* 2015, "Episodic tremors representing cortical myoclonus are characteristic in Angelman syndrome due to UBE3A mutations." Treatment: "Levetiracetam therapy was effective in controlling the myoclonic events in 2 of the 3 patients."
- **31143451**, Sarrigiannis PG et al., *Cerebellum Ataxias* 2019, "Tremor after long term lithium treatment; is it cortical myoclonus?" Diagnosis: "JLA and/or CC suggested a cortical generator of the myoclonus in seven patients."
- **27940047**, Zutt R et al., *Clin Neurophysiol* 2017, "Myoclonus subtypes in tertiary referral center. Cortical myoclonus and functional jerks are common." "CM was characterized by an early age of onset, facial myoclonus, and provocation by action."
- **27523882**, Kobayashi Y et al., *Brain Dev* 2017, "A case of Dravet syndrome with cortical myoclonus indicated by jerk-locked back-averaging of electroencephalogram data." Diagnosis: "The discharges were disclosed through jerk-locked back-averaging of electroencephalogram (EEG) data."
- **42777511**, Reyes NGD et al., *Parkinsonism Relat Disord* 2026, "Cortical myoclonus as a common and clinically actionable movement disorder phenotype of 22q11.2 deletion syndrome." "All 16 met predefined criteria for highly probable cortical myoclonus." Changes in management followed neurophysiology in 9 of 12 patients with follow-up.
- **31401489**, Oi K et al., *Clin Neurophysiol* 2019, "Low-dose perampanel improves refractory cortical myoclonus by the dispersed and suppressed paroxysmal depolarization shifts in the sensorimotor cortex." "SEP, particularly P25 latency, can be used as a potential biomarker."
- **33066158**, Kim MJ et al., *Brain Sci* 2020 (globus pallidus DBS for post-hypoxic myoclonus). "The patient required low-frequency stimulation to show myoclonus improvement."
- **42214118**, Caputo D et al., *Clin Neurophysiol* 2026, "Neurophysiological characterization and targeted treatment of rhythmic cortical myoclonus in an SCN8A gain-of-function variant." No abstract in PubMed, so the treatment is unknown from this fetch.

Also in the results, not reviews: 37956080 (cerebellar tDCS physiology), 33756404 (perampanel MEG), 30270337 (single perampanel case report), 31401489 (above).

---

## 4. NOL3 / ARC in neurons (esearch, 29 of 74 hits returned)

**Most relevant:**
- **27221790**, Sohn EJ et al., *Int J Mol Med* 2016, "Tat-NOL3 protects against hippocampal neuronal cell death induced by oxidative stress through the regulation of apoptotic pathways." This is the only paper directly about NOL3 neuroprotection in ischemia. Tat-NOL3 "significantly protected against neuronal cell death in the CA1 region of the hippocampus" in a forebrain ischemia model. "Thus, we suggest that Tat-NOL3 represents a potential therapeutic agent for protection against ischemic brain injury."
- **31356897**, Kronenberg G et al., *Neuroscience* 2019 (see task 2). "ARC plays a critical cell-autonomous role in preventing cell death during adult granule cell neogenesis."
- **36652128**, Liu K et al., *Apoptosis* 2023, "A double-edged sword: role of apoptosis repressor with caspase recruitment domain (ARC) in tumorigenesis and ischaemia/reperfusion (I/R) injury." Review. "ARC is mainly reported to act as a cardioprotective factor during ischaemia‒reperfusion (I/R) injury." Neuron content is limited.
- **28035070**, Bhargava S et al., *Oncotarget* 2017 (RNA-binding proteins in glioblastoma). A four-gene NOL3 signature was prognostic, and "Silencing NOL3, SUCLG1 and HERC5 inhibited GSC maintenance."
- **31308798**, Zhou X et al., *Exp Neurobiol* 2019 (memantine in 3xTg-AD mice). "among which PCNT, ATAXIN2, TNIK, and NOL3 were up-regulated" in hippocampus.
- **36180995**, Galyamina AG et al., *Biochemistry (Mosc)* 2022 (chronic social defeat in mice). NOL3 was among eight genes whose hypothalamic expression most strongly correlated with other differentially expressed genes. Paraphrased, not quoted.
- **37565562** (see task 1): NOL3 as an ape-specific brain-regulated gene.

**Calcium and Thr149/CK2:**
- **23382383**, Lu D et al., *J Biol Chem* 2013, "Transcription factor Foxo3a prevents apoptosis by regulating calcium through the apoptosis repressor with caspase recruitment domain." This is cardiac, not neuronal. ARC "attenuates the release of calcium from the sarcoplasmic reticulum." This is the closest to "ARC calcium binding" found. Nothing on direct calcium binding.
- **23391179**, Wu L et al., *Avian Pathol* 2013, "Exogenous ARC down-regulates caspase-3 expression and inhibits apoptosis of broiler chicken cardiomyocytes exposed to hydrogen peroxide." The Thr149 CK2 quote is from the summary section, not verbatim: "threonine 149 phosphorylation by CK2 was required for exogenous ARC to exert an anti-apoptotic effect." Chicken cardiomyocytes, not neurons.
- **24277158**, Manohar S et al., *Neurotox Res* 2014 (cisplatin in hippocampus). From the summary section: "Nol3, an antiapoptotic gene, showed a significant increase in expression." Weak NOL3 content.

**Not NOL3-related** (the Arc/Arg3.1 activity gene, or NOL3 absent from the abstract): 38485841, 36652128's neighbours such as 22404904, 27262671, 25847024, 25392506, 24817271, 24069163, 23966708, 23425888, 23113797, 26552011, 26420751, 29274439, and several others. Papers using "Arc" in the neuron-activity sense are not NOL3 papers.

# Familial Myoclonus 1 (MYOCL1; Familial Cortical Myoclonus) — Disease Characteristics Report

**Scope and interpretation.** This report covers MONDO:0100093 (myoclonus, familial, 1), OMIM 614937, the autosomal dominant adult-onset cortical myoclonus attributed to a heterozygous variant in **NOL3** (HGNC:7869). It does not cover MYOCL2 (SCN8A, MONDO:0100092), familial adult myoclonic epilepsy (FAME/FCMTE) or myoclonus-dystonia.

**Retrieval limits.**
- OMIM, MalaCards and PubMed/PMC HTML pages blocked automated access. Content came from NCBI E-utilities (PubMed abstract and PMC full-text XML of the primary paper), Monarch, OLS, KEGG, ClinVar, UniProt, HGNC and NCBI Gene.
- OMIM's own text, the gnomAD browser, the ClinGen gene-validity site, GTR, ClinicalTrials.gov, MGI and OMIA were not retrieved or queried.
- The Supporting Information of the primary paper was not retrieved.
- Quotes are short verbatim excerpts. Those from PMID 22926851 are from its abstract or PMC full text, as labelled.

**Central caveat.** The entire human evidence base is one family (Russell et al. 2012, PMID 22926851). There is no independent replication, and ClinVar currently classifies the founding variant as *Uncertain significance*.

---

## 1. Disease Information

**Overview.** MYOCL1 is a very rare autosomal dominant movement disorder attributed to heterozygous mutation of **NOL3** (nucleolar protein 3, also called ARC, apoptosis repressor with CARD) on 16q22.1. It features adult-onset, slowly progressive, multifocal cortical myoclonus without seizures.

- MONDO defines it as "Familial cortical myoclonus caused by heterozygous mutation in the NOL3 gene on chromosome 16q22." ([OLS/Monarch MONDO:0100093](https://api-v3.monarchinitiative.org/v3/api/entity/MONDO:0100093))
- The founding paper concludes: "familial cortical myoclonus is a novel movement disorder that may be caused by mutation in NOL3." (PMID 22926851, abstract; [PMC3431191](https://pmc.ncbi.nlm.nih.gov/articles/PMC3431191))

**Identifiers**

| Resource | Identifier | Source |
|---|---|---|
| MONDO | MONDO:0100093 (myoclonus, familial, 1); parent MONDO:0013981 (myoclonus, familial) | Monarch/OLS |
| OMIM | 614937 (phenotype); 605235 (NOL3 gene); allelic variant 605235.0001 | ClinVar, UniProt, HGNC |
| MedGen / UMLS | MEDGEN:761667; UMLS:C3539916 (Monarch); ClinVar lists MedGen C6072259 | Monarch, ClinVar |
| GARD | GARD:0026043 | Monarch |
| Orphanet | ORPHA:319189 "familial cortical myoclonus" — seen only in web search results (GARD/Qeios), not on Orphanet itself; not an xref on the MONDO term | [GARD record](https://rarediseases.info.nih.gov/assets/singles/17444.json), [Qeios](https://www.qeios.com/read/3NYY9U/pdf) |
| ICD-11 | 8A06.0 (KEGG's mapping to myoclonic disorders; not disease-specific) | [KEGG H02789](https://www.kegg.jp/entry/H02789) |
| ICD-10, MeSH | No disease-specific code found in retrieved sources | — |
| UniProt disease | DI-03616 (MYOCL1) | UniProt O60936 |

**Synonyms.** FCM; MYOCL1; familial cortical myoclonus; "myoclonus, familial cortical" (broad synonym). The name "Familial Cortical Myoclonus (FCM)" was proposed by Russell et al.

**Data provenance.** Aggregated disease-level resources (MONDO, HPOA, UniProt, ClinVar) all derive from a single-pedigree clinical genetics study (11 affected individuals), not from EHR data.

---

## 2. Etiology

**Causal factor.** Genetic. The proposed cause is heterozygous NOL3 c.61G>C (p.Glu21Gln, E21Q), found in the only reported family (PMID 22926851).

**Genetic risk factors**
- **Linkage.** SNP identity-by-descent mapping gave three candidate regions, two of which were excluded by microsatellites. The third (16q21-22.1) was refined to a "5.57 Mb critical region"; "The peak pairwise LOD score was 4.54." (PMID 22926851, full text)
- **Sequencing.** Targeted capture and sequencing of the critical region (mean 634× coverage in one affected person) found E21Q as the only co-segregating, novel, nonsynonymous variant among seven candidates.
- **Other variant.** NOL3 c.238G>A (p.A80T) was found in 1 of 107 British patients with myoclonic syndromes. That patient had subcortical myoclonus and seizures, and "the pathogenic role of the detected variant remains uncertain." (Macerollo et al. 2014, PMID 25138476; [PMC4155162](https://pmc.ncbi.nlm.nih.gov/articles/PMC4155162))
- **Susceptibility loci, modifier genes, GWAS.** None reported.

**Environmental risk factors.** None are known to cause the disease. Symptoms in the family were "aggravated by fatigue, exertion, sleep deprivation, emotion, and hunger" (PMID 22926851, full text). Family history is the only established risk factor.

**Protective factors.** No genetic or environmental protective factors are reported. Five affected individuals said frequent small meals helped (anecdotal, same paper).

**Gene–environment interaction.** No formal data. Trigger modulation by sleep loss, hunger and exertion is the only observation.

---

## 3. Phenotypes

All frequencies are from the single pedigree (n=11; 7 male, 4 female), via the primary paper and the HPOA annotations served by Monarch.

| Phenotype | Type | Frequency | Onset / course | HPO term |
|---|---|---|---|---|
| Action-induced myoclonus | Sign | 11/11 | 2nd–7th decade; progressive | HP:0034360 (Action myoclonus) |
| Cortical origin of myoclonus | Electro-clinical | 9/9 tested had giant SSEPs | — | HP:0040148 (Cortical myoclonus); HP:0001336 (Myoclonus) |
| Giant cortical SSEPs | Electrophysiology | 9/9 tested | — | HP:0001312 (Giant somatosensory evoked potentials) |
| Touch/somatosensory-triggered jerks | Sign | 6/11 (Table 1) | — | No exact HP term verified |
| Recurrent falls without loss of consciousness | Sign | 8/11 | Provoked by sudden movement or uneven ground; injuries occurred | HP:0002359 (Frequent falls) |
| Insomnia / sleep-deprivation sensitivity | Symptom or trigger | 10/11 | — | HP:0100785 (Insomnia) |
| Mild cerebellar limb and gait ataxia | Sign | 4/11 | Late in course | HP:0001251 (Ataxia); HP:0002066 (Gait ataxia) |
| Speech disturbance | Sign | 3/11 | — | HP:0001260 (Dysarthria) — approximate; type of speech disturbance not specified |
| Action tremor | Sign | 1/11 | — | HP:0002345 (Action tremor) |
| Wheelchair dependence | Disability | "Older patients" (count not given) | Late | HP:0002505 (Loss of ambulation) |

**Notes on specific features**
- **Distribution.** "multifocal myoclonus in the face, arms and legs"; arms were involved in 11/11 and face in 4/11 (Table 1).
- **Triggers.** Jerks were triggered "by action, sudden movements, and/or by inadvertent somatosensory stimuli, but not by light, noise or startle."
- **Insomnia annotation.** HPOA records insomnia as a phenotype, but the Table 1 column lists it among triggers. Treat it as an aggravating factor rather than a confirmed symptom.
- **Pertinent negatives.** No seizures (HP:0001250 (Seizure) excluded); EEG "always normal with no epileptiform activity"; no cognitive decline apart from one person with multi-infarct dementia after strokes; no psychiatric illness.
- **Alcohol.** "Alcohol reportedly had no effect" in 9/11; one improved and one worsened.

**Onset, severity, progression.** Onset "ranged from the second to the seventh decade" (individual ages from 18 to the 60s), HP:0003581 (Adult onset). Myoclonus "became progressively more frequent and widespread over decades", HP:0003677 (Slowly progressive). The abstract calls it "disabling".

**Quality of life.** No formal instruments (EQ-5D, SF-36) were used. Functional impact comes from action myoclonus, injurious falls and late wheelchair dependence.

---

## 4. Genetic / Molecular Information

**Causal gene.** NOL3 — HGNC:7869 (NOL3); NCBI Gene 8996; Ensembl ENSG00000140939; UniProt O60936; OMIM 605235; 16q22.1; aliases ARC, NOP30, MYP, CARD2; MANE Select NM_001276309.3 ([HGNC](https://rest.genenames.org/fetch/symbol/NOL3)).

**Variants**

| Variant | Identifiers | ClinVar classification | Population data | Evidence |
|---|---|---|---|---|
| c.61G>C (p.Glu21Gln); reported on NM_001185058.1, ClinVar title NM_001276309.3 | VCV000039803; rs397514600; ClinGen CA130568; UniProt VAR_069731; GRCh38 chr16:67174230 | **Uncertain significance**, "criteria provided, multiple submitters, no conflicts", last evaluated 2025-08-28 | Absent from 1000 Genomes (1,094 genomes), 252 Sanger-sequenced controls and 4,246 genotyped controls (>10,000 chromosomes); no frequency listed in ClinVar | Segregation in one family; in vitro modification change (PMID 22926851) |
| c.238G>A (p.Ala80Thr) | rs780601409; UniProt VAR_072644 | Not established | Absent from 1000 Genomes and Exome Variant Server at the time | Single sporadic case with a different phenotype; PolyPhen-2 and MutationTaster damaging, SIFT tolerated (PMID 25138476) |
| c.383C>A (p.Pro128His) | VCV001033400 | Uncertain significance (2018), single submitter, condition MYOCL1 | — | No publication |

- **ClinVar overall.** The NOL3 gene query returned 122 records. Only about a third were reviewed individually. None of those was a pathogenic or likely pathogenic point variant; they were VUS or likely benign. One frameshift, c.489dup (p.Glu164fs), has conflicting classifications.
- **Variant class.** Missense; germline; heterozygous. No somatic role in this disease.
- **Functional consequence.** Unresolved. The authors argue against loss of function and favour gain of function: "it seems more plausible that NOL3 mutation causes FCM by a gain-of-function or neomorphic mechanism, although at this time the exact mechanistic link between NOL3 and neuronal hyperexcitability remains speculative." (PMID 22926851, full text)
  - Nol3 knockout mice "did not exhibit any overt motor phenotype including myoclonus."
  - "one neurologically normal human control subject harbors a heterozygous deletion spanning NOL3."
- **Gene–disease validity.** No ClinGen curation was retrieved. On the retrieved evidence (one family, a VUS classification, a negative 107-patient screen and five negative kindreds), the association is best regarded as limited and unreplicated. This is my assessment, not a ClinGen classification.
- **Modifier genes, epigenetics, chromosomal abnormalities.** None reported.

---

## 5. Environmental Information

- **Environmental causes, toxins, infectious agents.** Not applicable; none reported.
- **Lifestyle factors.** Sleep deprivation, fatigue, exertion, emotion and hunger aggravated symptoms. Alcohol had no consistent effect, unlike myoclonus-dystonia (PMID 22926851).

---

## 6. Mechanism / Pathophysiology

**Causal chain** (the evidence level is stated for each step)

1. A germline heterozygous NOL3 c.61G>C substitution replaces a fully conserved glutamate with glutamine at residue 21 in the N-terminal CARD domain (residues 4–95). *Demonstrated: human genetics, one family.*
2. This is predicted to alter the electrostatic surface potential of the CARD. *Computational: homology model on the Nod1 CARD, PDB 2DBD.*
3. This leads to altered post-translational modification of NOL3. A slower-migrating species was "~10-fold enriched" in E21Q-expressing HEK293 stable lines (four independent lines; P = 0.0078) and was also seen in COS7 cells. *Demonstrated in vitro in non-neuronal cells. The modification was not identified; the authors say "One possibility is that the E21Q mutation alters NOL3 phosphorylation" and "we cannot rule out other NOL3 post-translational modifications."*
4. The modified protein is hypothesised to act by a gain-of-function or neomorphic mechanism rather than haploinsufficiency. *Inferred from the normal knockout mice and the unaffected human deletion carrier.*
   - Branch (speculative): altered kinase or phosphatase binding. The authors note that "T149 is dephosphorylated by the phosphatase calcineurin" and that calcineurin-inhibitor neurotoxicity includes seizures.
   - Branch (Macerollo et al.): CARD variants "may alter the electrostatic surface potential of the NOL3 CARD domain and change its binding properties."
5. This is presumed to result in hyperexcitability of sensorimotor cortical neurons. *Inferred; no neuronal, iPSC or knock-in data exist. Macerollo et al. state that functional proof of this link is lacking.*
6. Cortical hyperexcitability is expressed as giant cortical SSEPs (P25–N33 of 20.3–79.1 µV in affected individuals against a "giant" threshold of >8.6 µV; 1.1 µV in an unaffected relative). *Demonstrated: human electrophysiology.*
7. This results in action- and touch-triggered multifocal cortical myoclonus, which leads to falls and gait disability. *Demonstrated clinically.*
8. Late mild cerebellar ataxia in 4/11 suggests cerebellar involvement. *Mechanism unknown. General cortical myoclonus reviews discuss cerebellar mechanisms (Latorre et al. 2020, PMID 32417917).*

**NOL3 protein biology (not disease-specific)**
- UniProt describes NOL3 as an apoptosis repressor that blocks extrinsic and intrinsic apoptosis, binds FAS/FADD, CASP8 and BAX, and acts as a cytosolic calcium buffer.
- Isoforms localise to the nucleolus, cytoplasm, mitochondrion and sarcoplasmic reticulum.
- NOL3 is "expressed in heart, skeletal muscle, and brain" (PMID 22926851).
- In heart tissue, ARC "attenuates the release of calcium from the sarcoplasmic reticulum" (Lu et al. 2013, PMID 23382383).
- ARC-deficient mice show that "proliferation and survival of BrdU birth-dated cells are strongly reduced in the absence of ARC" in hippocampus (Kronenberg et al. 2019, PMID 31356897).
- Tat-NOL3 "significantly protected against neuronal cell death in the CA1 region of the hippocampus" after ischaemia (Sohn et al. 2016, PMID 27221790).
- Whether apoptosis or calcium handling is relevant to MYOCL1 is unknown. No neurodegeneration or neuropathology has been documented.

**Suggested ontology terms**
- Annotated NOL3 functions: GO:0043066 (negative regulation of apoptotic process); GO:0005509 (calcium ion binding).
- Hypothesised disease processes: GO:0006468 (protein phosphorylation); GO:0042391 (regulation of membrane potential); GO:0019228 (neuronal action potential).
- Cell types (inferred): CL:0010012 (cerebral cortex neuron); CL:0000598 (pyramidal neuron); CL:0000121 (Purkinje cell) for the late ataxia, speculative.
- Chemical: CHEBI:29108 (calcium(2+)).

**Not available.** There are no disease-specific data on metabolism, immunity, tissue damage or epigenetics. No transcriptomic, proteomic, metabolomic, lipidomic, single-cell, spatial, multi-omic or functional-screen data exist for this disease.

---

## 7. Anatomical Structures Affected

- **Organ and system.** Central nervous system: UBERON:0000955 (brain). The physiology points to UBERON:0000956 (cerebral cortex), specifically UBERON:0008933 (primary somatosensory cortex) and UBERON:0001384 (primary motor cortex). UBERON:0002037 (cerebellum) is implicated clinically in a minority, late.
- **Other organs.** No cardiac or skeletal-muscle disease was reported in the family, despite NOL3 expression in those tissues.
- **Cells.** CL:0000540 (neuron); CL:0010012 (cerebral cortex neuron). Inferred, not shown.
- **Subcellular.** NOL3 localises to GO:0005829 (cytosol), GO:0005730 (nucleolus) and GO:0005739 (mitochondrion). The relevant compartment for the disease is unknown.
- **Body distribution.** Multifocal: arms 11/11, legs 9/11, face 4/11. Laterality was not described as asymmetric.
- **Imaging and pathology.** MRI and neuropathology findings were not in the retrieved main text.

---

## 8. Temporal Development

- **Onset.** Late teens to seventh decade; most cases between the third and sixth decades; insidious.
- **Progression.** Slow, over decades, with spread and increasing frequency of jerks; ataxia in some late in the course; wheelchair dependence in older patients. No formal staging exists.
- **Course.** Chronic and lifelong. No spontaneous remission was described. Day-to-day fluctuation follows the triggers.
- **Critical periods.** None defined.

---

## 9. Inheritance and Population

- **Epidemiology.** One family worldwide (11 affected); prevalence and incidence cannot be estimated. MONDO flags the disease as rare. Screening of 107 British myoclonus patients and 5 further kindreds found no E21Q carriers (PMIDs 25138476, 22926851).
- **Inheritance.** HP:0000006 (Autosomal dominant inheritance), across four generations.
- **Penetrance.** Appears high but age-dependent, and possibly incomplete. An asymptomatic 26-year-old was "predicted to be a carrier although incomplete penetrance is possible."
- **Expressivity.** Variable onset (18 to the 60s) and severity.
- **Anticipation.** Not claimed by the authors. Later generations in Table 1 tended to have earlier onset (generation II at 50 to the 60s; generation IV in the 20s). That may reflect ascertainment bias, and it is my observation, not the authors'.
- **Mosaicism and consanguinity.** Not reported.
- **Founder effect.** Not formally studied. The family is Canadian Mennonite, a founder population, so the variant is plausibly private to that lineage.
- **Carrier frequency.** Not applicable (dominant disorder).
- **Sex ratio.** 7 male to 4 female in a single family; not informative.

---

## 10. Diagnostics

**Electrophysiology (central test)**
- Median-nerve SSEPs show giant cortical potentials: "SSEPs in 9 of 9 affected patients showed giant cortical responses." All 12 unaffected relatives tested had normal responses.
- Routine EEG is normal.
- General criteria for cortical myoclonus "include the presence of giant somatosensory evoked potentials, enhanced long-latency reflexes," though "they are fulfilled only by a minority of patients" (Latorre et al. 2023, PMID 37948946).
- Whether the C-reflex or jerk-locked back-averaging was abnormal in this family was not retrievable.
- Procedure terms: NCIT:C38054 (Electroencephalography); NCIT:C38056 (Electromyography).

**Laboratory, biomarker, biopsy.** No specific findings. SSEP amplitude is the only candidate biomarker, and it separated affected from unaffected relatives.

**Genetic testing**
- Single-gene, panel or exome/genome sequencing covering NOL3 can detect the variant. The original discovery used linkage plus targeted regional sequencing.
- Interpretation is the main difficulty: E21Q is a VUS in ClinVar, and other NOL3 missense variants are of unknown significance.
- CMA, karyotype, FISH, mitochondrial DNA testing and omics-based diagnostics have no established role for NOL3.
- Repeat-expansion testing is relevant only to exclude FAME, which is caused by "noncoding TTTTA and inserted TTTCA pentanucleotide repeat expansions within six different genes" (Corbett et al. 2023, PMID 37021642).
- GTR was not queried.

**Diagnostic criteria.** None are standardised. A working definition is adult-onset autosomal dominant multifocal action and stimulus-sensitive myoclonus, giant SSEPs, normal EEG, no seizures or dementia, and a NOL3 variant.

**Differential diagnosis** (as discussed by Russell et al.)

| Condition | Distinguishing features |
|---|---|
| FAME/FCMTE (benign adult familial myoclonic epilepsy, MONDO:0019448) | Cortical tremor plus seizures; repeat expansions; linkage excluded in the family |
| Progressive myoclonic ataxia / MONDO:0020074 (progressive myoclonus epilepsy) | Prominent ataxia, seizures, cognitive decline |
| MONDO:0000903 (myoclonus-dystonia syndrome) (SGCE) | Juvenile onset, dystonia, psychiatric comorbidity, alcohol response, subcortical origin |
| Hereditary hyperekplexia | Brainstem startle; no giant SSEPs |
| MONDO:0100092 (myoclonus, familial, 2) (SCN8A) | "autosomal dominant upper limb isolated myoclonus" (Wagnon et al. 2018, PMID 29726066) |

**Screening.** No population or newborn screening applies. Cascade testing of relatives is possible in principle, and SSEP can serve as a functional adjunct, but predictive use is limited by the variant's VUS status.

---

## 11. Outcome / Prognosis

- **Survival.** No survival or mortality data were given; reduced life expectancy was not reported in the retrieved text.
- **Morbidity.** Progressive motor disability, injurious falls (8/11) and wheelchair dependence in older patients. Cognition is preserved and there is no epilepsy.
- **Recovery.** No spontaneous recovery; symptomatic suppression with medication.
- **Prognostic factors and biomarkers.** None established.
- **Quality-of-life measures.** None published.

---

## 12. Treatment

No disease-specific trials or guidelines exist; treatment is symptomatic.

**Reported in the family** (PMID 22926851)
- "Myoclonus was effectively suppressed by clonazepam or valproic acid."
- Table 1 lists clonazepam as effective in 3 individuals and valproate in 3, with one person on both.
- Terms: NCIT:C28935 (Clonazepam), CHEBI:3756 (clonazepam); NCIT:C29536 (Valproic Acid), CHEBI:39867 (valproic acid).

**Extrapolated from cortical myoclonus generally** (not tested in MYOCL1)
- For FCMTE: "Preferred treatment is with valproate (mind teratogenicity), levetiracetam, and/or clonazepam." (van den Ende et al. 2018, PMID 29416935). Terms: NCIT:C47581 (Levetiracetam), CHEBI:6437 (levetiracetam).
- Perampanel in progressive myoclonic epilepsies: "Nine out of 11 individuals improved their disability related to the action myoclonus." (Assenza et al. 2021, PMID 33841303)
- Piracetam is widely used for cortical myoclonus, but no retrieved abstract supports it here. Terms only: NCIT:C66410 (Piracetam), CHEBI:32010 (Piracetam).

**Other modalities**
- **Supportive and rehabilitative.** Fall prevention, mobility aids, sleep hygiene and regular meals are reasonable given the reported triggers; this is an inference, not trial evidence. Terms: NCIT:C15302 (Physical Therapy); NCIT:C121351 (Occupational Therapy).
- **Surgery.** No MYOCL1 data. Deep brain stimulation, NCIT:C21024 (Deep Brain Stimulation), has been reported only in other myoclonus types such as post-hypoxic myoclonus (PMID 33066158).
- **Gene, cell, RNA, targeted and immunotherapies; pharmacogenomics.** None exist. If the gain-of-function hypothesis holds, allele-specific silencing would be the logical approach; this is speculative.
- **Clinical trials.** None identified in the literature; ClinicalTrials.gov was not queried directly.
- **Response rates and adverse events.** No disease-specific data.

---

## 13. Prevention

- **Primary prevention.** None, other than reproductive options. Prenatal or preimplantation testing is technically feasible for a known familial variant, but its use is limited by the VUS classification and the adult-onset, non-lethal phenotype.
- **Secondary prevention.** Clinical and SSEP evaluation of at-risk relatives.
- **Tertiary prevention.** Fall and injury prevention; avoidance of sleep deprivation, fasting and over-exertion (based on reported triggers).
- **Counselling.** NCIT:C15240 (Genetic Counseling): 50% transmission risk, variable age at onset, possible incomplete penetrance, and uncertainty over the gene–disease relationship.
- **Immunisation, public health, prophylaxis.** Not applicable.

---

## 14. Other Species / Natural Disease

- No naturally occurring NOL3-associated myoclonus in animals was identified. OMIA was not queried.
- **Orthologues (NCBI Gene).** NCBITaxon:9606 (Homo sapiens) NOL3, Gene 8996; NCBITaxon:10090 (Mus musculus) Nol3, Gene 78688 (MGI:1925938); rat Nol3, Gene 85383 (RGD:708558); dog NOL3, Gene 611249. No zebrafish orthologue was returned by the search.
- **Conservation.** E21 is 100% conserved across NOL3 homologues in higher vertebrates (PMID 22926851).
- **Evolutionary note.** A comparative genomics study lists NOL3 among "GSSV-regulated genes (such as NOL3) that potentially contribute to the altered brain development" in great apes (Zhou et al. 2023, PMID 37565562).
- **Zoonosis and transmission.** Not applicable.

---

## 15. Model Organisms

**Nol3 (ARC) knockout mouse**
- **Neurological phenotype.** It does not reproduce the disease. Mice "did not exhibit any overt motor phenotype including myoclonus", and SSEP time-to-peak was similar to wild type (59.4 vs 58.3 ms; n = 4 vs 3; 5 months old) (PMID 22926851).
- **Hippocampus.** Reduced adult hippocampal neurogenesis (Kronenberg et al. 2019, PMID 31356897).
- **Non-neurological phenotypes.**
  - "ARC-deficient mice developed accelerated cardiomyopathy compared with littermate controls" under stress (Donath et al. 2006, PMID 16505176).
  - "ARC-deficient mice exhibited diminished vascular remodeling" in hypoxic pulmonary hypertension (Zaiman et al. 2011, PMID 22082675).
  - Skeletal muscle changes (Mitchell et al. 2015, PMID 25596718).
  - Greater susceptibility to DSS colitis (Wang et al. 2020, PMID 32816906).

**E21Q knock-in mouse.** Russell et al. stated they planned to make one. No published report was found in PubMed (search term "NOL3 myoclonus" returned 2 results) or among the 11 papers citing the original report.

**Cellular models.** HEK293 stable and transient lines and COS7 cells overexpressing FLAG-NOL3 (wild type vs E21Q). No neuronal or iPSC models exist.

**Limitations.** No model shows cortical hyperexcitability. The knockout tests loss of function, which is probably not the disease mechanism. The cell models are non-neuronal overexpression systems.

**Resources.** MGI:1925938 (Nol3) and RGD:708558; strain availability (IMSR/MMRRC) was not checked.

---

## Key Evidence Items

| Claim | Evidence type | Source | Supporting quote |
|---|---|---|---|
| Disease definition and gene | Human, single family | PMID 22926851 (abstract) | "familial cortical myoclonus is a novel movement disorder that may be caused by mutation in NOL3." |
| Linkage | Human genetics | PMID 22926851 (full text) | "The peak pairwise LOD score was 4.54." |
| Cortical origin | Human electrophysiology | PMID 22926851 (full text) | "SSEPs in 9 of 9 affected patients showed giant cortical responses." |
| No epilepsy | Human clinical | PMID 22926851 (full text) | "Repeated EEG recordings in several affected family members were always normal with no epileptiform activity." |
| Treatment | Human, observational | PMID 22926851 (full text) | "Myoclonus was effectively suppressed by clonazepam or valproic acid." |
| Mechanism uncertain, gain of function favoured | In vitro, mouse, inference | PMID 22926851 (full text) | "it seems more plausible that NOL3 mutation causes FCM by a gain-of-function or neomorphic mechanism" |
| Knockout lacks phenotype | Mouse | PMID 22926851 (full text) | "did not exhibit any overt motor phenotype including myoclonus." |
| No replication | Human cohort (n=107) | PMID 25138476 (letter, PMC full text) | "we identified only one novel single nucleotide mutation in NOL3 (c.238G>A; p.A80T) in one subject." / "the pathogenic role of the detected variant remains uncertain." |
| E21Q classification | Database | [ClinVar VCV000039803](https://www.ncbi.nlm.nih.gov/clinvar/variation/39803/) | Uncertain significance; criteria provided, multiple submitters, no conflicts (2025-08-28) |

## Sources

- Russell JF, et al. Familial cortical myoclonus with a mutation in NOL3. Ann Neurol. 2012;72(2):175-83. PMID 22926851; doi:10.1002/ana.23666 — https://pmc.ncbi.nlm.nih.gov/articles/PMC3431191
- Macerollo A, et al. Screening of mutations in NOL3 in a myoclonic syndromes series. J Neurol. 2014;261(9):1830-1. PMID 25138476 — https://pmc.ncbi.nlm.nih.gov/articles/PMC4155162
- Wagnon JL, et al. Hum Mutat. 2018;39:965-969. PMID 29726066
- Kronenberg G, et al. Neuroscience. 2019. PMID 31356897
- Donath S, et al. Circulation. 2006. PMID 16505176
- Zaiman AL, et al. Circulation. 2011. PMID 22082675
- Mitchell AS, et al. Apoptosis. 2015. PMID 25596718
- Wang Q, et al. Cancer Res. 2020. PMID 32816906
- Lu D, et al. J Biol Chem. 2013. PMID 23382383
- Sohn EJ, et al. Int J Mol Med. 2016. PMID 27221790
- Latorre A, et al. Clin Neurophysiol. 2023. PMID 37948946
- Latorre A, et al. Brain. 2020. PMID 32417917
- van den Ende T, et al. Tremor Other Hyperkinet Mov. 2018. PMID 29416935
- Corbett MA, et al. Epilepsia. 2023. PMID 37021642
- Assenza G, et al. Front Neurol. 2021. PMID 33841303
- Kim MJ, et al. Brain Sci. 2020. PMID 33066158
- Zhou B, et al. Mol Biol Evol. 2023. PMID 37565562
- Monarch Initiative, MONDO:0100093 — https://api-v3.monarchinitiative.org/v3/api/entity/MONDO:0100093
- EBI OLS4 (ontology term verification) — https://www.ebi.ac.uk/ols4/
- KEGG Disease H02789 — https://www.kegg.jp/entry/H02789
- ClinVar VCV000039803 — https://www.ncbi.nlm.nih.gov/clinvar/variation/39803/
- UniProt O60936 — https://www.uniprot.org/uniprotkb/O60936
- HGNC:7869 — https://rest.genenames.org/fetch/symbol/NOL3
- NCBI Gene 8996 — https://www.ncbi.nlm.nih.gov/gene/8996
- GARD record — https://rarediseases.info.nih.gov/assets/singles/17444.json
- NORD, myoclonus, familial, 1 — https://rarediseases.org/?p=269382

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 21 |
| Resolved | 21 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 14 |
| Quoted claims found in source | 14 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 21 |
| On topic | 10 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 62 |
| Resolved | 55 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 6 |
| Terms whose name was checked | 48 |
| Terms named correctly | 48 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `MEDGEN:761667` (1 mention)
- `UMLS:C3539916` (1 mention)
- `GARD:0026043` (1 mention), reported as "GARD"
- `ORPHA:319189` (1 mention)
- `MGI:1925938` (2 mentions), reported as "Nol3"
- `RGD:708558` (2 mentions)

55 of 62 terms resolved to a current term; the rest could not be looked up either way.