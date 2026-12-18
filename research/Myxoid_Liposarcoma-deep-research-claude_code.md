---
provider: claude_code
model: claude-haiku-4-5-20251001, claude-opus-5[1m]
cached: false
start_time: '2026-12-09T03:54:07.597875'
end_time: '2026-12-09T04:13:24.130525'
duration_seconds: 1156.53
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Myxoid Liposarcoma
  mondo_id: MONDO:0013280
  category: ''
  causal_genes: FUS, DDIT3
  omim_id: OMIM:613488
  synonyms: myxoid liposarcoma (morphologic abnormality)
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
  num_turns: 90
  total_cost_usd: 6.729151000000002
  session_id: 6f8b44df-7bed-4c29-8870-9d9250fc1f4b
  stop_reason: end_turn
  tool_calls: 89
  retrieval_calls: 89
  assistant_text_blocks: 2
citation_count: 49
reference_validation:
  total_references: 70
  verified: 58
  not_found: 0
  unverifiable: 12
  confabulation_rate: 0.0
  relevance_assessed: 58
  on_topic: 30
  off_topic: 2
  off_topic_references:
  - DOI:10.1155/2012/171342
  - DOI:10.3390/vetsci12111038
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 34
  verified: 30
  not_found: 0
  obsolete: 0
  unverifiable: 2
  confabulation_rate: 0.0
  labels_checked: 29
  labels_matching: 29
  not_configured: 2
  not_configured_terms:
  - OMIM:613488
  - ORPHA:99967
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Myxoid Liposarcoma
- **MONDO ID:** MONDO:0013280 (if available)
- **Causal gene(s):** FUS, DDIT3
- **OMIM:** OMIM:613488
- **Synonyms:** myxoid liposarcoma (morphologic abnormality)
- **Category:** 

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Myxoid Liposarcoma** covering all of the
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

I'll research this systematically. Let me start by loading the web tools and gathering sources.

# Myxoid Liposarcoma (MONDO:0013280) — Comprehensive Disease Characteristics Report

**Prepared:** 9 December 2026
**Scope note / interpretation:** The target is the soft-tissue sarcoma `MONDO:0013280 (Myxoid liposarcoma)`, cross-referenced to OMIM:613488, ORPHA:99967, and driven by the somatic fusion of **`HGNC:4010 (FUS DNA/RNA binding protein)`** (16p11.2) to **`HGNC:2726 (DNA damage inducible transcript 3)`** (DDIT3, 12q13.3). This is a **somatic, translocation-driven neoplasm, not a germline Mendelian disorder** — the "causal genes" listed in the template are the fusion partners of an acquired chromosomal rearrangement. Note that germline *FUS* variants cause an unrelated disease (ALS6); that entity is explicitly **not** the subject of this report.

**Retrieval limitations (stated up front):** OMIM's web entry (omim.org/entry/613488) returned HTTP 403, the Orphanet clinical narrative page returned a bot block, NCBI Gene returned a CAPTCHA, PathologyOutlines returned HTTP 429, and the ASCO full text returned 403. Where I could only obtain content through a search-engine summary rather than a retrieved abstract, I say so explicitly in-line. Sections 2 (protective factors, gene–environment interaction) and parts of 6 (metabolomics, lipidomics) are genuinely data-poor for this disease and are marked as such rather than filled from memory.

---

## 1. Disease Information

### Overview

Myxoid liposarcoma (MLS) is a malignant adipocytic (mesenchymal) neoplasm of deep soft tissue, defined molecularly by a recurrent *FUS::DDIT3* gene fusion. MONDO defines it as *"A liposarcoma characterized by the presence of round non-lipogenic primitive mesenchymal cells and small signet ring lipoblasts within a myxoid stoma with a branching vascular pattern"* ([OLS4/MONDO:0013280](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0013280)). MedGen adds that it is *"a hypocellular spindle cell proliferation set in a myxoid background, often with mucin pooling"* with small, typically single-vacuolated lipoblasts clustered around vessels or at the lesion periphery ([MedGen UID 104903](https://www.ncbi.nlm.nih.gov/medgen/?term=613488%5BMIM%5D)).

It is the **second most common liposarcoma subtype**, accounting for ~30–35% of liposarcomas and ~10% of all sarcomas (Hou et al., *Biomolecules* 2024, PMID **39456230**, [PMC11506083](https://pmc.ncbi.nlm.nih.gov/articles/PMC11506083/)). In US SEER data, myxoid histology comprised 19% of liposarcomas (Bock et al., *IJERPH* 2020, PMID **32326423**, [PMC7215751](https://pmc.ncbi.nlm.nih.gov/articles/PMC7215751/)).

### Key identifiers

| Resource | Identifier | Source |
|---|---|---|
| MONDO | `MONDO:0013280 (Myxoid liposarcoma)` | OLS4 |
| OMIM | 613488 | MONDO xref; MedGen |
| Orphanet | ORPHA:99967 ("Myxoid/round cell liposarcoma") | Orphadata cross-referencing API |
| NCIT | `NCIT:C27781` (per MONDO xref) | MONDO xref |
| UMLS | C0206634 | MONDO; Orphadata; MedGen |
| MeSH | D018208 (exact mapping) | MONDO; Orphadata |
| DOID | 5363 | MONDO xref |
| HPO | `HP:0012268 (Myxoid liposarcoma)` | OLS4/HPO; MedGen |
| MedGen | UID 104903 / CUI C0206634 | MedGen |
| SNOMED CT | 404069006; 27849002 | MedGen |
| ICD-10 | C49.9 (narrower-than-target mapping, per Orphadata) | Orphadata |
| ICD-O-3 / ICD-11 | 8852/3; ICD-11 2B59.Y + XH3EL0 — *reported via search summary of PathologyOutlines/Wikidata, not directly retrieved; verify before use* | [search result](https://www.pathologyoutlines.com/topic/softtissuemyxoidliposarcoma.html) |

### Synonyms

Myxoid liposarcoma; myxoid/round cell liposarcoma (MRCLS); myxoid/round-cell liposarcoma; myxoliposarcoma; round cell liposarcoma; "Liposarcoma, Myxoid"; "Liposarcoma, Round Cell" (MONDO; MedGen).

**Terminology update:** WHO's 5th edition no longer endorses "round cell liposarcoma" as a separate entity, because the hypercellular areas of high-grade MLS are not exclusively round-cell in appearance; high-grade MLS is part of the same entity ([search summary of WHO 5th ed. commentary](https://www.pathologyoutlines.com/topic/softtissuewhoclassification.html)).

### Provenance of information

All content here derives from **aggregated, disease-level resources** — ontologies (MONDO, HPO, MedGen, HGNC, GO, CL, UBERON, CHEBI, NCIT), population cancer registries (SEER, Netherlands Cancer Registry), institutional case series, systematic reviews, and registered clinical trials. **No individual-patient EHR data were accessed.**

---

## 2. Etiology

### 2.1 Disease causal factors

The **initiating and defining causal event is somatic and genetic**: a balanced reciprocal chromosomal translocation **t(12;16)(q13;p11)** generating the chimeric oncogene *FUS::DDIT3*, present in **>90%** of MLS (Hou 2024, PMID 39456230). Per HGNC, *DDIT3* maps to **12q13.3** and *FUS* to **16p11.2**, so the 12q13 breakpoint is *DDIT3* and the 16p11 breakpoint is *FUS* ([HGNC:2726](https://rest.genenames.org/fetch/symbol/DDIT3); [HGNC:4010](https://rest.genenames.org/fetch/symbol/FUS)). A minority carry the variant **t(12;22)(q13;q12)** generating *EWSR1::DDIT3*.

In a 2026 FISH/molecular series, *"51 cases (51/57, 89.5%) showed FUS rearrangements, 5 cases (5/57, 8.8%) displayed EWSR1 rearrangements"* (Chen et al., *Zhonghua Bing Li Xue Za Zhi* 2026, PMID **42103615**). A novel **SMARCA2::DDIT3** fusion has been reported in an atypical case, underscoring that retention of the DDIT3 functional domain is the common requirement (Shah et al., *Genes Chromosomes Cancer* 2025, PMID **41108625**, DOI 10.1002/gcc.70089).

### 2.2 Risk factors

**Genetic risk factors.** There is **no established germline predisposition specific to MLS**. The driver is somatic. Secondary *somatic* alterations accumulate as subclonal events and modify behaviour (see §4). Broad sarcoma-predisposition syndromes (Li-Fraumeni/*TP53*, neurofibromatosis) raise soft-tissue sarcoma risk generally, but the retrieved sources describe this at the level of sarcoma/liposarcoma, not MLS specifically, and note that *"most adult soft tissue sarcomas are not related to any classical clinically identified genetic disease or previous radiation therapy"* ([search summary citing StatPearls/Penn Medicine and Frequency of Established Risk Factors, PMC2386887](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC2386887/)). **No GWAS Catalog susceptibility locus for myxoid liposarcoma was retrieved in this session.**

**Environmental risk factors.**
- *Prior therapeutic radiation* is an established risk factor for secondary sarcoma generally (latency ~8–20 years; absolute risk <1%; higher above cumulative ~50 Gy; radiation-induced sarcomas ≈3.3% of cases) — again, a sarcoma-level, not MLS-specific, association ([search summary](https://www.ncbi.nlm.nih.gov/books/NBK538265/)).
- *Age* and *sex*: male predominance and a characteristic young-adult age peak (see §9) are demographic associations, not causal exposures.
- **No occupational, dietary, infectious, or toxicological exposure has been established as causal for MLS in the sources retrieved.** CTD/TOXNET-type exposure associations specific to this entity were not found.

### 2.3 Protective factors

**No genetic or environmental protective factors for myxoid liposarcoma were identified in this session.** No protective allele, modifier allele, dietary factor, or lifestyle exposure has been reported. This is expected for a sporadic translocation-driven sarcoma; I am flagging the absence rather than inferring one.

### 2.4 Gene–environment interactions

**No gene–environment interaction data for myxoid liposarcoma were retrieved.** The one mechanistically relevant "context dependence" demonstrated is *cellular*, not environmental: fusion expression alone is insufficient for tumour formation in some genetic backgrounds and cell contexts (see §15 — Pérez-Mancera 2007, PMID 17468515; Charytonowicz 2012, PMID 22293175).

---

## 3. Phenotypes

MLS is a localized neoplasm; its "phenotype" is tumour-related rather than a multisystem syndrome. HPO coverage is accordingly thin — the disease itself has a dedicated term.

| Phenotype | Type | HPO term | Onset / severity / course | Frequency | QoL impact |
|---|---|---|---|---|---|
| Deep soft-tissue mass, usually painless, slowly enlarging, in the thigh/lower limb | Physical manifestation / clinical sign | `HP:0012268 (Myxoid liposarcoma)`; `HP:0012034 (Liposarcoma)`; `HP:0030448 (Soft tissue sarcoma)`; `HP:0100242 (Sarcoma)`; `HP:6000840 (Localized soft-tissue swelling on extremity)` | Adult onset, median ~47–49 y; insidious, progressive | Essentially 100% — the presenting feature | Dominant driver of functional loss via tumour bulk and subsequent limb-salvage surgery + radiotherapy |
| Lower-limb location (thigh predominant) | Localization | `UBERON:0000376 (hindlimb stylopod)` (thigh) | — | Lower limb 64% (NL registry, n=901, PMID **33029074**); lower extremity 92.5% in a surgical series (PMID **22190864**) | Limb function, gait |
| Local recurrence | Clinical course | — | Typically within 5 y; progressive | 5-y local recurrence 12.9%, 10-y 14.3% (PMID 22190864); 12.8% in a 2026 Korean cohort (PMID **43145462**); only 2.6% at 5 y with modern 36 Gy preoperative RT (PMID **42141895**) | Repeat surgery, possible amputation |
| Distant metastasis — characteristically **extrapulmonary first** | Clinical course / complication | — | Median time to first metastasis variable; progressive | 52/160 (32.5%) developed metastases; 5-y metastasis rate 34%, 10-y 40%; *"Of 52 patients who developed metastases, 38 (73%) had purely extrapulmonary metastases"* (PMID 22190864). In 2026: metastasis in 15/47 (31.9%), *"14 of 15 (93.3%) had extrapulmonary involvement at first metastasis"* (PMID 43145462) | Transition to incurable disease; median OS after first distant metastasis 33.7 months (PMID 43145462) |
| Bone / spinal metastasis, often MRI-only visible | Physical manifestation | `UBERON:0001130 (vertebral column)`; symptom term `HP:0002653 (Bone pain)` | Late; progressive | Spine metastases in ~¼ of patients; *"spine disease was only visible on MRI… for over one-quarter of patients with spine metastases"* ([Springer/Ann Surg Oncol 2023](https://link.springer.com/article/10.1245/s10434-023-14309-2), search summary) | Pain, cord compression risk, pathological fracture |
| Pulmonary metastasis | Complication | — | Usually later than extrapulmonary | Pulmonary involvement in 68% at some point in disease course (search summary, Duke series) | Dyspnoea, respiratory failure |
| High nuclear grade / hypercellular ("round cell") morphology | Laboratory/pathology abnormality | — | Present at diagnosis; stable attribute | 21% with 1–5% round cell, 17% with 6–25%, 15% with >25% in one series (search summary) | Proxy for aggressive course |

**Quality-of-life evidence (disease-level, extremity STS rather than MLS-specific):** In surgically treated lower-extremity STS, mean MSTS 22.4 ± 6, TESS 81.7 ± 17, EORTC QLQ-C30 60 ± 24; TESS lower-limb scores correlated strongly with QLQ-C30 physical (r = 0.74), role (r = 0.63) and social functioning (r = 0.62) ([PMC12394854](https://pmc.ncbi.nlm.nih.gov/articles/PMC12394854/), search summary). Survivors *"generally maintain good function and health-related quality of life, but functional impairments significantly affect some patients"* ([Tang et al., *Sarcoma* 2012 systematic review](https://onlinelibrary.wiley.com/doi/10.1155/2012/171342), search summary). No sarcoma-specific validated instrument yet exists. **No MLS-specific EQ-5D or PROMIS dataset was retrieved.**

---

## 4. Genetic / Molecular Information

### 4.1 Causal genes and the fusion

| Gene | HGNC | Locus | OMIM | Ensembl | NCBI Gene | Role |
|---|---|---|---|---|---|---|
| **FUS** (TLS, FUS1, hnRNP-P2) | `HGNC:4010 (FUS DNA/RNA binding protein)` | 16p11.2 | 137070 | ENSG00000089280 | 2521 | 5′ partner; donates N-terminal prion-like/SYGQ low-complexity domain + RGG1 |
| **DDIT3** (CHOP, CHOP10, GADD153) | `HGNC:2726 (DNA damage inducible transcript 3)` | 12q13.3 | 126337 | ENSG00000175197 | 1649 | 3′ partner; contributes full-length DDIT3 incl. bZIP domain |
| *EWSR1* (variant partner) | — | 22q12 | — | — | — | 5′ partner in ~5–9% |

**Fusion protein architecture:** the chimera *"combines the N-terminal prion-like domain (LCD/SYGQ-rich region) and RGG1 domains from FUS with the full-length DDIT3, including its basic leucine zipper (bZIP) domain"*, with the critical consequence that *"the RNA-binding domain of FUS protein is replaced by DDIT3"* (Hou 2024, PMID 39456230).

**Fusion variants:** at least 12 structural variant types are described; **type 2 (FUS exon 5 → DDIT3 exon 2) is most prevalent**, followed by types 1 and 3. Importantly, *"These variants in the FUS::DDIT3 structure did not significantly affect the level of adipogenesis"* or clinical outcome (Hou 2024). At least 14 distinct *FUS::DDIT3* and *EWSR1::DDIT3* variants complicate RT-PCR–based detection (Hou 2024).

### 4.2 Variant classification, origin, population frequency

- **Somatic vs germline:** The *FUS::DDIT3* fusion is **exclusively somatic**. It is not a germline variant and therefore has **no allele frequency in gnomAD, 1000 Genomes, or TOPMed** — this is a structural somatic driver, and population-frequency fields should be recorded as *not applicable*.
- **ACMG/AMP classification:** The ACMG/AMP germline framework does not apply. The appropriate framework is the AMP/ASCO/CAP somatic tiering system; *FUS::DDIT3* is a **Tier I diagnostic-defining somatic alteration** for this entity. (Framework statement; no ClinVar germline record for this fusion was retrieved.)
- **Functional consequence:** **Gain of function / neomorphic** — the chimera is an aberrant transcription factor (`GO:0003700 (DNA-binding transcription factor activity)`) with activities neither parent protein possesses. It also exerts **dominant-negative** effects on C/EBPβ-dependent adipogenic transcription (Hou 2024).
- **Clonality:** Fusions are truncal and uniform. *"Patient-specific t(12;16) or t(12;22) translocations… remained identical in primary tumors, recurrences, and metastases"* (Schmid et al., *Cancer* 2025, PMID **40489430**, DOI 10.1002/cncr.35937).

### 4.3 Secondary somatic alterations ("modifier" events)

From a 170-sample / 20-tumour / 12-patient multiregion NGS study (Schmid 2025, PMID 40489430):

| Alteration | Frequency | Distribution |
|---|---|---|
| t(12;16) or t(12;22) | 94% of samples (159/170) | Uniform, truncal |
| *TERT* promoter mutation | 85% of tumours (17/20) | Homogeneous |
| *PIK3CA* mutation | 39% of samples (66/170) | *"pronounced heterogeneous distribution pattern"* — **subclonal** |
| *TP53*, *PTEN*, *TET2* | Rare | Limited |

Independent series report *TERT* promoter mutation 68%, *PTEN* 17%, *PIK3CA* 15%, with *PIK3CA* and *PTEN* as independent predictors of disease-free survival and concurrent *PIK3CA*+*PTEN* alteration conferring HR 16.34 vs neither ([search summaries of Oncotarget/Vera Health and PMC5855830](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5855830/) — *reported via search summary, abstracts not individually retrieved*). Schmid 2025 found *TERT* promoter mutation prevalence *"did not correlate significantly with any of the analyzed clinicopathologic parameters."*

**Therapeutic implication of subclonality (important):** *"therapies that target PIK3CA are unlikely to succeed because of its limited subclonal distribution"* (Schmid 2025, PMID 40489430).

### 4.4 Epigenetic information

- **Chromatin remodelling is a core fusion mechanism, not a bystander.** *"FUS::DDIT3-bound SWI/SNF complexes in myxoid liposarcoma cells are enriched in PBAF and GBAF components"*; FET oncoproteins *"caused no major disruption of complex composition"* but rather recruit fully assembled, functional SWI/SNF complexes with subtype-specific partners (Lindén et al., *Cell Mol Biol Lett* 2025, PMID **40988026**, DOI 10.1186/s11658-025-00792-w).
- *FUS::DDIT3* *"attenuates the formation of C/EBPβ homodimers that bind to enhancers and target BAF complexes"* (Hou 2024).
- **Methylation classifiers:** DNA-methylation-based sarcoma classifiers (v12.3 → v13.1) are entering diagnostic practice, with *"96.6% alignment between classifier diagnosis and histopathology in high-confidence cases"* (Osterloh et al., *J Cancer Res Clin Oncol* 2026, PMID **42142152**, DOI 10.1007/s00432-026-06494-w). **No MLS-specific differentially methylated region catalogue (ENCODE/Roadmap/DiseaseMeth) was retrieved.**

### 4.5 Chromosomal abnormalities

- **t(12;16)(q13;p11.2)** → *FUS::DDIT3* (>90%)
- **t(12;22)(q13;q12)** → *EWSR1::DDIT3* (~5–9%)
- **Cryptic/complex rearrangements:** 6 cryptic cases in a 57-case series, 4 of which were *EWSR1::DDIT3* (PMID 42103615) — relevant because break-apart FISH can miss these.
- **Notably absent:** MDM2/CDK4 amplification (the hallmark of well-differentiated/dedifferentiated liposarcoma) is characteristically *not* present, which is diagnostically decisive (see §10).
- Acquired **chromosomal losses affecting TC-NER genes such as *UVSSA*** underlie trabectedin resistance (Hou 2024).

---

## 5. Environmental Information

- **Environmental factors:** No MLS-specific toxin, pollutant, radiation, or occupational exposure has been established. Prior therapeutic irradiation is a general secondary-sarcoma risk factor only (see §2.2). CTD/EPA-level associations specific to this entity were not found.
- **Lifestyle factors:** **No evidence retrieved** linking smoking, alcohol, diet, obesity, or physical activity to MLS risk. This should be recorded as "not established" rather than "none."
- **Infectious agents:** **Not applicable.** MLS has no known infectious aetiology or trigger.
- **Relevant microenvironmental (non-"environmental") factor:** the tumour's own extracellular matrix. Using decellularized patient-derived xenograft scaffolds, Ranji et al. showed *"the cell-free MLS microenvironment and FUS::DDIT3 expression both induced biological processes related to cell-to-cell and cell-to-extracellular matrix interactions, as well as chromatin remodeling, immune response, and metabolism"*, concluding that *"FUS::DDIT3-expressing tumor cells can create their own extracellular niche"* (*J Transl Med* 2024, PMID **38671504**, DOI 10.1186/s12967-024-05211-w).

---

## 6. Mechanism / Pathophysiology

### 6.1 Ordered causal chain (initiating lesion → clinical manifestation)

1. **A somatic balanced translocation t(12;16)(q13;p11.2) arises in a mesenchymal progenitor cell** (`CL:0000134 (mesenchymal stem cell)`), joining the 5′ portion of *FUS* to *DDIT3* → **results in** an in-frame *FUS::DDIT3* fusion gene driven by the constitutively active *FUS* promoter. *Branch:* in ~5–9% the partner is *EWSR1* via t(12;22)(q13;q12); rarely *SMARCA2*. (PMID 39456230; PMID 42103615; PMID 41108625)
2. **Constitutive transcription of the fusion → leads to** a chimeric nuclear protein retaining the FUS prion-like/SYGQ low-complexity domain and RGG1 but with the FUS RNA-binding domain **replaced** by full-length DDIT3 including its bZIP dimerization/DNA-binding module. (PMID 39456230)
3. **The chimera acts as a neomorphic DNA-binding transcription factor** (`GO:0003700`) and **recruits/engages SWI/SNF chromatin-remodelling complexes — enriched for PBAF and GBAF subunits — → results in** genome-wide enhancer/promoter reprogramming rather than complex disassembly. (PMID 40988026) *Mechanistically demonstrated in vitro (IP-MS in MLS cell lines).*
4. **Branch A — differentiation arrest (the defining lesion).** The fusion heterodimerizes with C/EBPβ, blocking its DNA binding and transactivation, and *"represses the active sequences of the PPARγ and C/EBPα promoters"* → **leads to** `GO:0045599 (negative regulation of fat cell differentiation)` → arrest of adipocytic maturation at a **pre-adipocyte stage** (`CL:0002334 (preadipocyte)`) → **results in** the histologic hallmark of primitive non-lipogenic mesenchymal cells plus small univacuolar signet-ring lipoblasts in myxoid stroma. (PMID 39456230)
5. **Branch B — proliferative drive.** The fusion drives *IGF2* expression → activates an **IGF-II/IGF-IR transactivation loop** → `GO:0043491 (phosphatidylinositol 3-kinase/protein kinase B signal transduction)` → mTOR activation; in parallel the fusion closes the **Hippo pathway**, allowing **YAP1 nuclear translocation**. The chimera also *"binds to cell cyclin-dependent kinase 2 (CDK2) via the DDIT3 portion"*, and *"inhibits miR-486 expression, thereby promoting CDK4 expression"*, with cyclin D1/E overexpression → **results in** unchecked G1/S transit. **JAK/STAT signalling** concurrently *"regulates the size of CSC-like subpopulations."* (PMID 39456230)
6. **Branch C — invasion and metastasis.** The fusion *"transactivates the MMP-2 and MMP-9 promoters"* through AP-1/NF-κB/C-EBPβ sites; *"increases the phosphorylation level of SRC and FAK"* → RHO/ROCK → myosin light chain 2 phosphorylation → contractility-driven invasion; and via miR-486 suppression *"can induce PAI-1 expression… thus promoting tumor metastasis."* → **results in** the characteristic extrapulmonary, adipose/marrow-tropic dissemination. (PMID 39456230) *The tissue-tropism step is clinically observed (PMID 22190864; PMID 43145462) but the molecular basis of the adipose/bone tropism is **inferred, not demonstrated**.*
7. **Branch D — immune/microenvironmental remodelling.** The fusion *"suppresses IL24 mRNA expression via induction of proteoglycan 4"* (PRG4) and PAI-1 → removes an antitumour cytokine brake (Oikawa et al., *Biomed Rep* 2023, PMID **37614985**). Separately, proteogenomics implicates **MIF** as *"a potential contributor to tumor-associated macrophage differentiation,"* with high MIF correlating with poor outcome (Hori et al., *Mol Cancer Res* 2026, PMID **43002662**).
8. **Subclonal secondary hits accumulate → modulate** aggressiveness: *TERT* promoter mutations (telomere maintenance; 68–85%) are early/homogeneous, whereas *PIK3CA* (15–39%) and *PTEN* (~17%) are later and subclonal, further amplifying PI3K-AKT output. (PMID 40489430)
9. **Expanding myxoid, capillary-rich mass in deep soft tissue → produces** a painless, slowly enlarging extremity mass; increasing cellularity/nuclear grade → **leads to** elevated metastatic hazard.
10. **Clinical endpoint:** local recurrence and/or extrapulmonary metastasis (soft tissue, retroperitoneum, bone/spine), then pulmonary disease, then disease-specific death.

**Critical nuance — the fusion alone is not always sufficient.** In fat-specific (aP2/Fabp4-driven) *FUS-DDIT3* transgenic mice, animals *did not* develop liposarcoma and instead showed increased adipose tissue, establishing *"that PPARgamma inactivation is required for liposarcoma development"* (Pérez-Mancera et al., *Carcinogenesis* 2007, PMID **17468515**). By contrast, FUS-CHOP expressed in **primary mesenchymal progenitor cells** produced *"tumors resembling human myxoid liposarcoma"* (Riggi et al., *Cancer Res* 2006, PMID **16849546**). **The cell-of-origin context is therefore part of the causal chain, not a detail.**

### 6.2 Category checklist

- **Molecular pathways:** IGF-IR→PI3K→AKT→mTOR; JAK/STAT; Hippo/YAP1; SRC/FAK/RHO/ROCK; AP-1/NF-κB/C-EBPβ at MMP promoters; PPARγ/C-EBPα adipogenic program; miR-486/CDK4 axis. (PMID 39456230)
- **Cellular processes:** blocked terminal differentiation (`GO:0045444 (fat cell differentiation)`, `GO:0045599`), cell-cycle dysregulation, apoptosis evasion (BAD hyper-phosphorylation — *"previously unrecognized apoptosis suppression"*, PMID 43002662), invasion/migration, cancer-stem-cell self-renewal.
- **Protein dysfunction:** gain-of-function chimeric transcription factor; dominant-negative sequestration of C/EBPβ; loss of FUS's own RNA-binding function in the fusion allele. FET fusion condensate behaviour is RNA-dependent and chromatin-modulated (Supakar et al., *J Mol Biol* 2025, PMID **40848932**; Ongena et al., bioRxiv preprint 2026, DOI 10.64898/2026.08.28.746988 — *preprint, not peer-reviewed*).
- **Metabolic changes:** lipid-metabolism/adipogenic program is transcriptionally blocked; Ranji 2024 (PMID 38671504) reports metabolism among induced process categories. **No dedicated MLS metabolomics or lipidomics dataset (MetaboLights/Metabolomics Workbench/LIPID MAPS) was retrieved — record as not available.**
- **Immune involvement:** IL-24 suppression via PRG4/PAI-1 (PMID 37614985); MIF-driven TAM differentiation (PMID 43002662); high NY-ESO-1 cancer-testis antigen expression creating an immunotherapeutic target (PMID 22936067). No autoimmunity or immunodeficiency component.
- **Tissue damage mechanisms:** mass effect, local destructive invasion, MMP-mediated matrix degradation; no primary oxidative-stress/ischaemia/fibrosis mechanism.
- **Molecular profiling:**
  - *Transcriptomics:* RNA-seq of trabectedin-treated PDX showed a two-phase response — initial FUS-DDIT3-independent cytotoxicity, then *"a transcriptionally active pro-differentiation phase"* (PMID 39587691). Riggi 2006 identified *PDGFA* among fusion-induced transcripts confirmed in human samples (PMID 16849546).
  - *Proteomics:* Hori 2026 proteogenomics on **72 surgical specimens**: aggressive cases show *"heightened AKT substrate phosphorylation and widespread upregulation of transcriptional/translational activities"*; MIF high → poor outcome (PMID 43002662). Ranji 2024 used MS to characterize decellularized MLS scaffolds (PMID 38671504).
  - *Epigenomics:* ChIP-seq mapping of FUS-DDIT3 binding sites in sensitive vs resistant PDX (PMID 39587691); SWI/SNF interactome by IP-MS (PMID 40988026).
  - *Single-cell / spatial:* **No single-cell or spatial transcriptomic atlas of MLS was retrieved in this session** — this is a genuine gap in the literature I could reach.
  - *Functional genomics:* no MLS-specific DepMap/CRISPR screen retrieved; a WEE1-kinase dependency screen exists as a **bioRxiv preprint** ([2024.03.13.584771](https://www.biorxiv.org/content/10.1101/2024.03.13.584771v1.full.pdf)) — *preprint, unverified*.
- **Suggested GO/CL terms:** `GO:0045444 (fat cell differentiation)`, `GO:0045599 (negative regulation of fat cell differentiation)`, `GO:0003700 (DNA-binding transcription factor activity)`, `GO:0043491 (phosphatidylinositol 3-kinase/protein kinase B signal transduction)`, `GO:0051897 (positive regulation of phosphatidylinositol 3-kinase/protein kinase B signal transduction)`; `CL:0000134 (mesenchymal stem cell)`, `CL:0002334 (preadipocyte)`, `CL:0002570 (mesenchymal stem cell of adipose tissue)`.

---

## 7. Anatomical Structures Affected

### Organ level
- **Primary:** deep soft tissues of the **limbs**, overwhelmingly the **thigh** (intermuscular compartment). Lower limb 64% of 901 Dutch registry patients, trunk 21%, upper limb 6%, other 9% (PMID 33029074); lower extremity 92.5% of 160 surgical patients (PMID 22190864).
- **Secondary (metastatic):** soft tissue (84%), lung (68%), intra-abdominal (48%), solid organs (48%), bone (45%), lymph node (32%), retroperitoneum (29%) — proportions across disease course from a 169-patient Duke series ([Scholars@Duke record](https://scholars.duke.edu/individual/pub1482267), search summary). Spine is a signature site.
- **Rare primary sites:** retroperitoneum; a 2026 case report documents primary **thyroid** MLS (PMID **42784767**).
- **Body systems:** musculoskeletal/connective tissue (primary); skeletal, respiratory, and hepatobiliary/abdominal systems secondarily.

### Tissue and cell level
- **Tissue:** connective/adipose tissue — `UBERON:0001013 (adipose tissue)`; deep intermuscular soft tissue; myxoid (mucopolysaccharide-rich) stroma with a pathognomonic delicate branching "chicken-wire" capillary plexus.
- **Cells:** `CL:0000134 (mesenchymal stem cell)` / `CL:0002570 (mesenchymal stem cell of adipose tissue)` as the probable cell of origin — *"MPCs may constitute one cell type from which these tumors originate"* (PMID 16849546); the tumour cell phenotype is arrested at `CL:0002334 (preadipocyte)`. Tumour-associated macrophages are a prominent stromal population (PMID 43002662).

### Subcellular level
- **Nucleus** — the compartment where FUS::DDIT3 acts; *"CDK2 translocates to nuclear structures defined by FUS::DDIT3"*, and diffuse **nuclear** DDIT3 staining is the diagnostic IHC pattern (PMID 39456230). Chromatin/SWI/SNF complexes are the functional subcellular target (PMID 40988026). Cytoplasmic lipid droplets define the lipoblast.

### Localization and lateralization
- `UBERON:0000376 (hindlimb stylopod)` (thigh); `UBERON:0001130 (vertebral column)` for the characteristic spinal metastases; `UBERON:0001013 (adipose tissue)`.
- **Lateralization: unilateral** at presentation (a solitary primary). Multifocal/bilateral disease represents metastatic spread rather than a bilateral primary phenotype.

---

## 8. Temporal Development

### Onset
- **Typical age:** adult, with a notably **younger peak than other liposarcomas** — median age **49 years** (IQR 38–62) in the Dutch registry (PMID 33029074); median **47 years** (range 12–92) in a surgical series (PMID 22190864); peak in the 4th–5th decades. Patients with round-cell-rich tumours were older (median 53 vs 48 y; p=0.01) (PMID 33029074).
- **Paediatric:** MLS is the **most common liposarcoma subtype in children and adolescents**; in young patients liposarcoma occurs at median age 18 y and is myxoid in 74% ([NetSarc+ young-patient analysis](https://www.sciencedirect.com/science/article/pii/S2772610X23000247), search summary). Case reports extend to age 2.
- **Onset pattern:** **insidious and chronic** — a painless, slowly enlarging deep mass, frequently present for months before presentation.

### Progression
- **Staging:** AJCC soft-tissue sarcoma staging (site-specific); FNCLCC grading assigns MLS a differentiation score of 2 and high-grade MLS 2–3 ([WHO 5th ed. summary](https://www.pathologyoutlines.com/topic/softtissuewhoclassification.html), search summary). **Nuclear grading outperforms conventional grading**: in 280 patients, *"Nuclear grading demonstrates superior prognostic performance over conventional grading, including in tumors diagnosed by needle biopsy"* (Marcelis et al., *Virchows Arch* 2026, PMID **42873287**).
- **Rate:** variable, dictated principally by cellularity/nuclear grade and round-cell fraction. Pure myxoid tumours are indolent (10-y disease-specific survival 91%); tumours with >5% round cell are aggressive (10-y DSS 31%) (PMID 22190864).
- **Course pattern:** **progressive**, with a long tail — late recurrences and late metastases occur, mandating prolonged surveillance.
- **Sequence of spread (distinctive):** extrapulmonary first. *"Among seven patients developing both pulmonary and extrapulmonary disease, extrapulmonary metastasis preceded or accompanied pulmonary involvement"* (PMID 43145462).
- **Duration:** not self-limited; lifelong risk after diagnosis.

### Patterns
- **Remission:** treatment-induced only. **No spontaneous remission is reported.** Cure is achievable with complete resection ± radiotherapy in localized low-grade disease; metastatic disease is treatable but not curable — median OS 10 months historically (1989–2002) improving to 20 months (2003–2016) (PMID 33029074).
- **Critical intervention windows:** (i) at primary diagnosis — achieving negative margins plus preoperative radiotherapy; (ii) the oligometastatic window, where modest-dose radiotherapy can achieve local control and postpone systemic therapy ([Radiother Oncol study](https://www.sciencedirect.com/science/article/abs/pii/S0167814021060734)); (iii) surveillance of the spine/abdomen, where MRI-only-visible disease is otherwise missed.

---

## 9. Inheritance and Population

### Epidemiology
- **Incidence (all liposarcoma):** age-adjusted **1.08 per 100,000 person-years** (95% CI 1.06–1.10) in SEER and **1.01** (95% CI 1.00–1.02) nationwide (SEER+NPCR), from 11,162 SEER and 37,499 nationwide cases (Bock 2020, PMID 32326423).
- **Incidence (myxoid subtype):** **0.21 per 100,000** person-years; 19% of all liposarcomas (PMID 32326423).
- **Time trend:** liposarcoma incidence rose 2001–2016, APC **1.43%** (95% CI 1.12–1.74), a 19% total increase; greater in males (1.67%) than females (0.89%) (PMID 32326423).
- **Prevalence:** no direct MLS prevalence figure was retrievable (Orphanet's narrative page was blocked). Orphanet classifies ORPHA:99967 as a histopathological **subtype** rather than a standalone prevalence-bearing disorder.

### Genetic etiology (adapted — somatic disease)
| Field | Value |
|---|---|
| Inheritance pattern | **Not applicable — somatic/sporadic.** No Mendelian inheritance; not transmitted to offspring |
| Penetrance | Not applicable |
| Expressivity | Not applicable in the germline sense; *phenotypic variability* at tumour level is driven by nuclear grade/round-cell fraction and subclonal secondary mutations |
| Genetic anticipation | Not applicable (no repeat expansion) |
| Germline mosaicism | Not applicable / not reported |
| Founder effects | **None reported** — the driver is a somatic rearrangement, not a population-segregating allele |
| Consanguinity | No role |
| Carrier frequency | Not applicable; no carrier screening exists or is indicated |

### Population demographics
- **Sex ratio:** male predominant. 512 M (57%) vs 389 F (43%) in the Dutch registry (PMID 33029074); 99 M vs 61 F (62% male) in a surgical series (PMID 22190864). For liposarcoma overall, male rates are nearly double female (PMID 32326423).
- **Ethnicity:** 82–86% of US liposarcoma cases occurred in white patients (PMID 32326423); in the trabectedin pooled MRCLS cohort, 79% White (PMID 42352455). **Whether this reflects true biological risk differences or ascertainment is not established in the sources retrieved.**
- **Geographic distribution:** no endemic clustering; MLS is reported worldwide (European, North American, Korean, Japanese, and Chinese cohorts cited throughout this report). **No geographic variation in fusion-variant distribution was identified.**
- **Age distribution:** unimodal peak in the 4th–5th decades (median ~47–49 y), contrasting sharply with liposarcoma overall, which peaks at ages 75–84 (4.36/100,000 male, 1.89/100,000 female) (PMID 32326423).

---

## 10. Diagnostics

### Clinical/pathological tests

**Biopsy and histopathology (diagnostic standard).** Core needle or incisional biopsy showing bland spindled/ovoid primitive mesenchymal cells, scattered univacuolar signet-ring lipoblasts, abundant myxoid matrix with mucin pooling, and a delicate branching capillary network. Grading by nuclear features is now preferred (PMID 42873287). A **pleomorphic variant** exists and is a diagnostic trap — 11 such cases all retained DDIT3 rearrangement (Elmoryah et al., *Histopathology* 2026, PMID **43071997**).

**Immunohistochemistry.**
- **DDIT3 (CHOP) nuclear IHC** is the key marker. In a 128-tumour study (45 MLS, 83 mimics): *"DDIT3 IHC was positive in 42/45 (93.3%) MLS cases and 3/83 (3.6%) histological mimics (P<0.001), yielding a sensitivity of 93.3%, specificity of 96.4%"*, PPV 93.3%, NPV 96.4% (Moustafa et al., *Rev Esp Patol* 2026, PMID **42772445**). Hou 2024 reports sensitivity 96% / specificity 98% for distinguishing high-grade MLS from other round-cell sarcomas, and notes DDIT3 IHC *"recognizes almost all FUS::DDIT3 variants except type 4"* (PMID 39456230).
- **MDM2/CDK4** should be **negative** — their positivity redirects to well-differentiated/dedifferentiated liposarcoma.

**Imaging.**
- **MRI** is the primary local-staging modality: large, well-defined, multilobulated **intermuscular** lesions, predominantly low signal on T1 and markedly high on T2, with myxoid matrix giving a *"water-like"* fat-suppressed T2 signal and a **pseudocystic** appearance that can mimic a ganglion or myxoma. Macroscopic fat is typically **<10%** and may appear as linear/amorphous T1-hyperintense foci — a pattern suggestive of MLS. High-grade tumours show heterogeneous T2 signal and more conspicuous fat ([AJR taxonomy of myxoid neoplasms](https://www.ajronline.org/doi/pdf/10.2214/AJR.14.12888); [RadioGraphics fat-containing masses](https://pubs.rsna.org/doi/10.1148/rg.2016150133), search summaries).
- **Radiomics:** an externally validated T1-weighted SVM model distinguishes MLS from myxoma with performance *"comparable to experienced radiologists"* (Chen YH et al., *Skeletal Radiol* 2026, PMID **42944886**).
- **Staging/surveillance — a disease-specific requirement.** Because metastases are extrapulmonary-first, chest-only CT surveillance is inadequate. WB-MRI *"consistently demonstrated high sensitivity for detecting extra-pulmonary and particularly osseous metastases"*; a 2026 head-to-head found **WB-MRI superior for osseous metastases while CT chest retained value for small pulmonary nodules** (Khurram et al., *Skeletal Radiol* 2026, PMID **42498840**). Whole-body PET/MRI is under evaluation ([Skeletal Radiol 2025](https://link.springer.com/article/10.1007/s00256-025-05087-x)).
- **Laboratory tests / biomarkers / functional tests / electrophysiology:** **No validated blood or urine biomarker, enzyme assay, functional test, or electrophysiological test exists for MLS.** This field should be recorded as not applicable. MIF is an emerging *tissue* prognostic marker only (PMID 43002662).

### Genetic testing

**Recommended approach:** confirm *DDIT3* rearrangement on tumour tissue in any myxoid soft-tissue neoplasm where MLS is in the differential.

| Modality | Utility in MLS |
|---|---|
| **FISH (DDIT3 break-apart)** | *"remains the gold standard for molecular diagnosis"* (PMID 39456230). **Caveat:** cryptic rearrangements occur (6/57 cases; 4 were *EWSR1::DDIT3*) and can be missed — PMID 42103615 |
| **RT-PCR** | Detects the fusion but must cover ≥14 variant breakpoints; false negatives possible (PMID 39456230) |
| **Targeted RNA fusion panels / NGS** | Preferred where available; agnostic to breakpoint and partner (detects *FUS*, *EWSR1*, and novel partners such as *SMARCA2* — PMID 41108625). MLS-specific NGS panels also capture *TERT* promoter, *PIK3CA*, *PTEN*, *TP53* (PMID 40489430) |
| **DNA methylation classifier** | Emerging adjunct; v13.1 shows 96.6% concordance with histopathology in high-confidence calls (PMID 42142152) |
| **Karyotyping / CMA** | Karyotype can show t(12;16); CMA detects secondary copy-number changes but **does not detect a balanced translocation** — not a primary diagnostic tool here |
| **WGS / WES** | WGS can detect the structural variant; WES will usually miss a balanced rearrangement. Neither is first-line |
| **Single-gene germline testing, mtDNA testing, repeat-expansion testing** | **Not applicable** |

**Omics-based diagnostics:** RNA-seq (fusion detection) and methylation profiling are in diagnostic use; proteomics (PMID 43002662) is research-stage. **Liquid biopsy / ctDNA for MLS fusion detection: no validated assay was retrieved** — record as investigational.

### Clinical criteria and differential diagnosis

Diagnosis = compatible morphology **+** demonstration of *DDIT3* rearrangement (or diffuse nuclear DDIT3 IHC). Key differentials:

| Differential | Distinguishing feature |
|---|---|
| Intramuscular **myxoma** | No DDIT3 rearrangement; no capillary plexus; radiomics/MRI models now assist (PMID 42944886) |
| **Well-differentiated / dedifferentiated liposarcoma** | MDM2/CDK4 amplified; DDIT3-negative |
| **Myxofibrosarcoma** | Curvilinear vessels, pleomorphism; DDIT3-negative. A 2026 case report documents a giant retroperitoneal myxofibrosarcoma *mimicking* MLS (PMID **42877478**) |
| **Low-grade fibromyxoid sarcoma** | *FUS::CREB3L2* fusion, MUC4-positive |
| Other **round-cell sarcomas** (Ewing, etc.) | DDIT3 IHC sensitivity 96%/specificity 98% in this distinction (PMID 39456230) |
| **Lipoblastoma** (paediatric) | *PLAG1* rearrangement; benign |

### Screening
**No population, newborn, carrier, or cascade screening exists or is indicated** — MLS is somatic and sporadic. "Screening" in MLS means **post-diagnosis surveillance imaging** (see above), not pre-symptomatic population screening.

---

## 11. Outcome / Prognosis

### Survival and mortality
- **Localized disease (n=851, Netherlands Cancer Registry 1989–2016):** 1-y OS **93%**, 5-y OS **78%**, 10-y OS **66%** (PMID 33029074).
- **Metastatic disease (n=50):** median OS **10 months**; 1-y OS 47%; 3-y OS 24%. Median OS improved from 9 months (1989–2002) to **20 months** (2003–2016), p=0.011 (PMID 33029074).
- **Disease-specific survival (surgical series, n=160):** 5-y DSS **75%**, 10-y DSS **56%**; stratified by round-cell content — pure myxoid **91%** at 10 y vs **31%** for >5% round cell (PMID 22190864).
- **Contemporary localized disease with 36 Gy preoperative RT (n=90):** *"Local recurrence-free survival, progression-free survival, disease-specific survival, and overall survival rates at 5 years were 97.4%, 81.0%, 89.5%, and 88.5%, respectively"* (DOREMY, PMID **42141895**).
- **2026 Korean cohort (n=47):** 2-y and 5-y OS 82.0% and 73.5%; median survival after first distant metastasis 33.7 months (PMID 43145462).
- **Paediatric/adolescent:** 5-y survival **83%** for myxoid histology; all deaths in one series were in **centrally located** tumours, while *"all patients with peripheral lesions are alive and well"* ([Stanelle et al., *Sarcoma* 2012](https://pmc.ncbi.nlm.nih.gov/articles/PMC3443598/), search summary).

### Morbidity and function
Principal morbidity is **limb dysfunction** from the tumour and from limb-salvage surgery plus radiotherapy (fibrosis, oedema, wound complications). With 36 Gy preoperative RT, wound complications requiring intervention were **17%** and grade ≥2 toxic effects **14%** (PMID 33180100). Functional scores in extremity STS cohorts: MSTS 22.4 ± 6, TESS 81.7 ± 17, QLQ-C30 60 ± 24 (search summary, PMC12394854). **No MLS-specific ICF disability dataset was retrieved.**

### Complications
Local recurrence; extrapulmonary metastases (soft tissue, retroperitoneum, abdomen, solid organs); **spinal metastases with pain, pathological fracture and cord-compression risk**; pulmonary metastases; treatment toxicity (radiotherapy wound complications/fibrosis; trabectedin hepatotoxicity — a 2026 report describes grade 3 liver injury with peritonitis-like ascites, PMID **42963961**; T-cell-therapy cytokine release syndrome and cytopenias, PMID 39836945).

### Prognostic factors

**From multivariable analysis of localized disease (n=851; PMID 33029074):**

| Factor | HR | 95% CI | p |
|---|---|---|---|
| Age (per year) | 1.05 | 1.04–1.06 | <0.001 |
| Tumour size >5 cm | 2.24 | 1.59–3.16 | <0.001 |
| "Other" (non-limb/trunk) location | 2.73 | 1.93–3.87 | <0.001 |
| Trunk location | 1.29 | 0.96–1.72 | 0.09 |

**Additional established factors:**
- **Round-cell component >5%** — *"The occurrence of any round cell component is the most important adverse prognostic factor"* (PMID 22190864); >25% round cell carries ~3× the metastatic probability of <5% (search summary of Haniball/Fiore series).
- **Nuclear grade** — superior to conventional grading across 280 patients, predicting disease-specific, metastasis-free and disease-free survival, and usable on needle biopsy (PMID 42873287).
- Age >45 y, tumour diameter >10 cm, positive resection margins (search summaries of SEER/ICES analyses and the neoadjuvant-RT systematic review, [PMC12192070](https://pmc.ncbi.nlm.nih.gov/articles/PMC12192070/)).
- **Molecular:** high MIF expression → poor outcome; aggressive cases show elevated AKT-substrate phosphorylation and BAD hyper-phosphorylation (PMID 43002662). *PIK3CA* and *PTEN* mutations predict shorter disease-free survival (search summary; abstract not individually retrieved). *TERT* promoter status did **not** correlate with outcome in the multiregion study (PMID 40489430).

---

## 12. Treatment

### 12.1 Surgical and interventional (backbone of curative therapy)
- **Wide local excision with negative margins**, limb-sparing wherever feasible — `NCIT:C16042 (Limb Salvage Procedure)`. Marginal/intralesional margins independently predict local recurrence (PMID 22190864). Total femoral prosthetic reconstruction is feasible in salvage settings (PMID **42534227**).
- Metastasectomy and local ablative radiotherapy are used for oligometastatic disease, where *"modest dose radiotherapy"* achieves local control and postpones systemic therapy ([Radiother Oncol](https://www.sciencedirect.com/science/article/abs/pii/S0167814021060734)).

### 12.2 Radiotherapy (MLS is exceptionally radiosensitive)
- **Standard:** 50 Gy preoperative or 60–66 Gy postoperative, as for extremity STS.
- **De-escalated standard — DOREMY:** 36 Gy in 2-Gy daily fractions (18 fractions, IMRT). Primary analysis (79 eligible patients, 9 European/US centres): **91% extensive pathological response** (pre-specified target ≥70%), **100% local control**, 17% wound complications requiring intervention, 14% grade ≥2 toxicity; the authors concluded *"deintensification of preoperative radiotherapy dose is effective and oncologically safe"* (Lansu et al., *JAMA Oncol* 2021, PMID **33180100**, DOI 10.1001/jamaoncol.2020.5865). Mature 5-year data in 90 patients confirm LRFS 97.4%, PFS 81.0%, DSS 89.5%, OS 88.5% with *"excellent local control and a favorable toxicity profile"* (Lansu et al., *JAMA Oncol* 2026, PMID **42141895**, DOI 10.1001/jamaoncol.2026.1577).

### 12.3 Pharmacotherapy

| Agent | Class / MoA | Evidence in MLS | Ontology |
|---|---|---|---|
| **Doxorubicin** ± **ifosfamide** | Anthracycline (topoisomerase II) + alkylator | First-line standard for advanced STS per ESMO–EURACAN–GENTURIS 2021 ([Annals of Oncology](https://www.annalsofoncology.org/article/S0923-7534(21)02184-0/fulltext)) | `CHEBI:28748 (doxorubicin)`; `CHEBI:5864 (ifosfamide)` |
| **Trabectedin** | DNA minor-groove binder; *"blocks the binding of FUS::DDIT3 to the DNA promoter, reduces the oncoproteins FUS::DDIT3 type I and II"* (PMID 39456230) | **Disproportionately active in MLS.** Pooled analysis of 3 prospective trials (NCT01343277, NCT00060944, NCT00210665; n=63): *"The objective response rate was 16.3% (8/49)"* (95% CI 7.3–29.7), DCR 77.6%, median DOR 7.66 mo, median OS *"22.51 months (95% CI: 16.99–34.33)"* (Nathenson et al., *Cancers* 2026, PMID **42352455**, DOI 10.3390/cancers18121921). ESMO: second-line and beyond | `CHEBI:84050 (trabectedin)`; `NCIT:C1691 (Trabectedin)` |
| **Eribulin** | Microtubule dynamics inhibitor | Phase 3 (n=452, liposarcoma + leiomyosarcoma, ≥2 prior regimens): median OS **13.5 vs 11.5 months** with dacarbazine, HR 0.77, p=0.0169; grade ≥3 AEs 67% vs 56% (Schöffski et al., *Lancet* 2016, PMID **26874885**). **Caveat: benefit was driven by the liposarcoma stratum overall; MLS-specific subgroup efficacy is not separately established in the retrieved abstract** | `CHEBI:63587 (eribulin)`; `CHEBI:70710 (eribulin mesylate)` |
| **PPARγ agonists** (pioglitazone, efatutazone) | Force terminal adipocytic differentiation | Rational given the PPARγ-repression mechanism. Pioglitazone + trabectedin phase II **NCT04794127**; efatutazone **NCT00408434**, **NCT02249949** (PMID 39456230). Preclinically, *"PPARγ agonists enhanced the differentiation process"* induced by ET-743 (PMID 22293175) | — |
| **Itacitinib** (JAK1 inhibitor) | JAK/STAT blockade | Phase I **NCT03670069** in advanced/metastatic sarcoma incl. MLS (PMID 39456230) | — |
| **Selinexor** | Nuclear export (XPO1) inhibitor | Under evaluation in liposarcoma (Kim et al., *Cancers* 2026 review, PMID **42279279**) | — |

**Pharmacogenomics:** **No CPIC/PharmGKB MLS-specific genotype-guided dosing guideline was retrieved.** General anthracycline and alkylator pharmacogenomics apply but are not disease-specific.

### 12.4 Advanced therapeutics

**Engineered T-cell therapy — the major recent advance.**
MLS expresses the cancer-testis antigen **NY-ESO-1** (*CTAG1B*) at high frequency — *"The cancer-testis antigen NY-ESO-1 is highly expressed in myxoid and round cell subset of liposarcomas"* (Hemminger et al., *Mod Pathol* 2013, PMID **22936067**, DOI 10.1038/modpathol.2012.133); a separate series reported 100% of MRCLS positive vs 6% of WD/DD liposarcoma ([Shurell et al., *Oncotarget* 2016](https://www.ebi.ac.uk/europepmc/), via search summary).

**Letetresgene autoleucel (lete-cel; NY-ESO-1c259T)** — pilot phase, NCT02992743 (D'Angelo et al., *JCO* 2025, PMID **39836945**, DOI 10.1200/JCO-24-01466): of 23 enrolled, 20 treated across reduced-dose (cohort 1) and standard-dose (cohort 2) lymphodepletion. *"Investigator-assessed ORR was 20% (95% CI, 2.5 to 55.6) and 40% (95% CI, 12.2 to 73.8), median duration of response was 5.3 months… and 7.5 months…, and median progression-free survival was 5.4 months… and 8.7 months… in cohorts 1 and 2, respectively."* AEs included **cytokine release syndrome and cytopenias**. The authors conclude it is *"the first demonstrating the clinical promise of lete-cel in HLA-/NY-ESO-1-positive patients with advanced MRCLS."* An accompanying JCO commentary frames it as *"A Milestone in Treatment of Myxoid/Round Cell Liposarcoma"* (Hatipoglu et al., 2025, PMID **40245358**).

**Regulatory status:** In the pivotal **IGNYTE-ESO** phase 2, lete-cel produced ORR 43%, median PFS 7.7 months, median DOR 12.2 months in MRCLS; FDA granted **Breakthrough Therapy Designation** (January 2025) for unresectable/metastatic MRCLS after prior anthracycline in HLA-A*02:01/02:05/02:06-positive, NY-ESO-1-expressing patients ([Adaptimmune press release, 13 Jan 2025](https://d1io3yog0oux5.cloudfront.net/_a238800713053d6455e191465ff24faf/adaptimmune/news/2025-01-13_Adaptimmune_Announces_U_S_FDA_Breakthrough_281.pdf); [OncLive](https://www.onclive.com/view/lete-cel-receives-fda-breakthrough-therapy-designation-for-advanced-myxoid-round-cell-liposarcoma)). *The IGNYTE-ESO figures come from secondary reporting of conference data, not a retrieved primary publication.*

**Gene therapy, RNA-based therapy (ASO/siRNA/mRNA):** none approved or in registered trials for MLS. The fusion is a conceptually attractive but undrugged target.

### 12.5 Experimental treatments (recruiting trials, retrieved from ClinicalTrials.gov on 9 Dec 2026)

| NCT | Title / intervention | Phase |
|---|---|---|
| **NCT07261657** | N-803 (nogapendekin alfa inbakicept) in progressive synovial sarcoma and MRCLS | Early Phase 1 |
| **NCT06083883** | NK cells expressing affinity-enhanced NY-ESO-1 TCR + IL-15, with fludarabine/cyclophosphamide | Phase 1 |
| **NCT02275286** | Trabectedin plus radiotherapy in STS | Phase 1/2 |
| **NCT04699292** | International prospective registry on local treatment approaches in MLS (surgery, RT schedules) | Registry |
| **NCT06843967** | Mirdametinib (MEK) + palbociclib (CDK4/6) in liposarcoma | Phase 1/2 |
| **NCT05492682** | PeptiCRAd-1 oncolytic vaccine + cyclophosphamide + pembrolizumab | Phase 1 |
| **NCT06239272** | NRSTS2021 risk-adapted paediatric protocol (pazopanib maintenance, proton RT, ifosfamide/doxorubicin, selinexor) | Phase 1/2 |
| **NCT06644755** | DS-2243a first-in-human, advanced solid tumours | Phase 1 |

**Preclinical agents with MLS rationale** (all from PMID 39456230 unless noted): verteporfin (YAP1), NVP-AEW541 and picropodophyllin (IGF-IR), buparlisib/BKM120 (PI3K), ruxolitinib (JAK-STAT, reduces chemoresistant CSC-like populations), dasatinib (SRC), PF-573228 (FAK), RKI-1447 (ROCK). A clinically available apoptosis-pathway drug showed *"potent antitumor effects at concentrations achievable in the clinic"* in MLS cells (PMID 43002662).

### 12.6 Treatment strategy and algorithm

1. **Localized disease:** biopsy + MRI → molecular confirmation → **preoperative radiotherapy (36 Gy per DOREMY, or 50 Gy standard) → wide local excision with negative margins**. Adjuvant RT if margins compromised.
2. **High-risk localized (>5% round cell / high nuclear grade / >10 cm):** consider perioperative anthracycline + ifosfamide; the ISG-STS 1001 randomized trial compared standard AI vs histology-tailored neoadjuvant regimens and found RECIST radiologic response significantly correlated with DFS and OS (Vanzulli et al., *ESMO Open* 2025, PMID **40056850**).
3. **Oligometastatic:** metastasectomy and/or modest-dose RT to postpone systemic therapy.
4. **Advanced/metastatic:** first-line **anthracycline-based**; then **trabectedin** (ESMO second-line and beyond; category 1 for liposarcoma) or **eribulin**; then, for HLA-A*02:01/02:05/02:06-positive, NY-ESO-1-expressing patients, **lete-cel**.
5. **Combinations:** trabectedin + pioglitazone (NCT04794127); trabectedin + regional hyperthermia showed no overall PFS benefit (3.0 vs 3.5 months, HR 0.86) though a post-hoc ≥5-cycle subgroup favoured hyperthermia (12.8 vs 7.8 months) (HyperTET, Schuebbe et al., *ESMO Open* 2026, PMID **41962307**).
6. **Personalized medicine:** HLA typing + NY-ESO-1 IHC should be performed early in advanced disease to preserve the cell-therapy option. Conversely, *PIK3CA*-directed therapy is **not** advisable given subclonality (PMID 40489430).

---

## 13. Prevention

- **Primary prevention: none exists and none is plausible.** MLS arises from a sporadic somatic translocation with no identified modifiable exposure. No vaccination, chemoprophylaxis, dietary, or behavioural intervention has been shown to reduce risk. The only generalizable measure is minimizing avoidable therapeutic radiation exposure where clinically appropriate — relevant to secondary sarcoma risk broadly, not MLS specifically.
- **Secondary prevention (early detection):** No population screening programme exists or is justified given incidence (~0.21/100,000/yr). Practical early detection rests on **prompt specialist referral and MRI for any deep, enlarging, or >5 cm soft-tissue mass** before unplanned excision.
- **Tertiary prevention (preventing complications — the clinically actionable level):**
  - Negative-margin resection plus preoperative radiotherapy to prevent local recurrence (97.4% 5-y LRFS with 36 Gy; PMID 42141895).
  - **Disease-specific surveillance imaging:** because first metastases are extrapulmonary in ~73–93% of cases (PMID 22190864; PMID 43145462), surveillance must cover **chest, abdomen, spine and pelvis — preferably whole-body MRI**, not chest CT alone ([WB-MRI studies](https://www.sciencedirect.com/science/article/abs/pii/S0748798316000378); PMID 42498840). This is arguably the single highest-yield preventive intervention in MLS management.
  - Dose-reduced radiotherapy itself functions as prevention of treatment morbidity (wound complications 17%, grade ≥2 toxicity 14%; PMID 33180100).
- **Immunization:** Not applicable.
- **Genetic screening / carrier screening / PGD / prenatal testing:** **Not applicable** — somatic disease, no heritable risk.
- **Genetic counselling:** The relevant counselling message is **reassurance**: *FUS::DDIT3* is somatic and confers no risk to relatives or offspring. Counselling is indicated only if independent clinical features suggest a cancer-predisposition syndrome.
- **Public health / environmental interventions:** None applicable.

---

## 14. Other Species / Natural Disease

- **Taxonomy:** Human — `NCBITaxon:9606 (Homo sapiens)`. Naturally affected non-human species: dog — `NCBITaxon:9615 (Canis lupus familiaris)`; also reported in cats and other animals. Laboratory model species: `NCBITaxon:10090 (Mus musculus)`.
- **Orthologous genes:** Human *FUS* (ENSG00000089280) ↔ mouse ENSMUSG00000030795, **ortholog_one2one** (Ensembl REST). Human *DDIT3* (ENSG00000175197) ↔ mouse ENSMUSG00000025408, **ortholog_one2one** (Ensembl REST). NCBI Gene IDs for the human genes: *FUS* 2521, *DDIT3* 1649 (HGNC).
- **Breed:** In dogs, *"The Brittany spaniel and dachshund had the highest incidence"* of liposarcoma ([Liposarcomas in dogs: 56 cases (1989–2000)](https://www.researchgate.net/publication/8631766_Liposarcomas_in_dogs_56_cases_1989-2000), search summary). **No VBO identifiers were looked up in this session**, so none are given.
- **Natural disease:**
  - Canine liposarcoma occurs mainly in older dogs (mean age 9–10 y) and comprised 20.2% of canine soft-tissue sarcomas in one survey; in cats liposarcomas were 3.0% of STS, far behind injection-site sarcomas (86.1%) ([Doria-Torra et al., "Liposarcoma in animals," *J Vet Diagn Invest* 2015](https://journals.sagepub.com/doi/full/10.1177/1040638714567190) and [Lithuanian prevalence survey, *Vet Sci* 2025](https://doi.org/10.3390/vetsci12111038), search summaries).
  - Canine liposarcomas are *"locally invasive and tend to recur but have a low incidence of metastasis"*; however, by subtype, *"in myxoid liposarcomas, metastatic rate can reach 60%"* (same source, search summary).
  - A 2026 report characterizes *"a recurrent metastatic intramuscular myxoid liposarcoma in a dog"* (Ng et al., *N Z Vet J* 2026, PMID **43044578**, DOI 10.1080/00480169.2026.2760901).
  - Feline extradural liposarcoma is a differential for chronic progressive paraparesis and pelvic-limb ataxia (search summary).
- **OMIA:** A search of OMIA returned **no liposarcoma or lipoma phene entries** — consistent with these being sporadic somatic neoplasms rather than catalogued inherited animal traits.
- **Comparative pathology:** Animal myxoid liposarcomas are morphologically analogous and share the aggressive behaviour of the human high-grade form, but **I found no evidence that canine or feline myxoid liposarcomas carry a *FUS::DDIT3* orthologous fusion** — the molecular correspondence to human MLS is therefore **unestablished**, and the veterinary entity should not be assumed to be the same disease at the mechanistic level.
- **Evolutionary conservation:** Both *FUS* and *DDIT3* have one-to-one mouse orthologues (Ensembl), and mouse models recapitulate the oncogenic program (§15), indicating the downstream adipogenic-differentiation circuitry is conserved.
- **Transmission:** **No zoonotic potential; not transmissible.** Not applicable.

---

## 15. Model Organisms

### Genetically engineered mouse models (GEMMs)

| Model | Design | Phenotype recapitulation | Reference |
|---|---|---|---|
| **CHOP transgenic + FUS domain** | Restoring the FUS domain in CHOP-transgenic mice | *"Expression of the FUS domain restores liposarcoma development in CHOP transgenic mice"* — genetic proof that both moieties are required | Pérez-Mancera et al., *Oncogene* 2002, PMID **11896599**, DOI 10.1038/sj.onc.1205220 |
| **aP2/Fabp4-driven (fat-specific) FUS-DDIT3** | Fusion restricted to aP2-positive adipocytic cells | **Negative result, highly informative:** mice did **not** develop liposarcoma and instead had increased adipose tissue; establishes *"that PPARgamma inactivation is required for liposarcoma development"* | Pérez-Mancera et al., *Carcinogenesis* 2007, PMID **17468515**, DOI 10.1093/carcin/bgm107 |
| **Mesodermally-restricted TLS:CHOP on p53-depleted background** | Conditional, mesoderm-restricted | *"resembled MRCLS histologically as well as functionally in terms of its specific adipocytic differentiation-based response to ET-743"*; used to show PPARγ agonists enhance ET-743-induced adipogenic differentiation | Charytonowicz et al., *J Clin Invest* 2012, PMID **22293175**, DOI 10.1172/JCI60015 |
| **Cre/loxP FUS-CHOP mice** | Fusion oncogene activation in vivo | Drives **high-grade spindle cell sarcomas** — i.e., incomplete phenotypic fidelity to human MLS | Chen et al., *Sarcoma* 2019, PMID **31427882**, DOI 10.1155/2019/1340261 |

### Cellular and in vitro models

| Model | Finding |
|---|---|
| **Primary mesenchymal progenitor cells (MPCs) + FUS-CHOP** | *"FUS-CHOP-expressing cells formed tumors resembling human myxoid liposarcoma"*, whereas EWS-ATF1 and SYT-SSX1 did not transform the same cells; identified *PDGFA* among induced transcripts, confirmed in human samples. Conclusion: *"expression of FUS-CHOP may be the initiating event in myxoid liposarcoma pathogenesis, and that MPCs may constitute one cell type from which these tumors originate"* — Riggi et al., *Cancer Res* 2006, PMID **16849546**, DOI 10.1158/0008-5472.CAN-05-3979 |
| **Immortalized/transformed human MSCs + FUS::DDIT3** | Drive MLS formation (PMID 39456230) |
| **Decellularized PDX scaffold reconstitution** | Novel cell-free-microenvironment platform; optimal culture 3 weeks; *"FUS::DDIT3 expression decreased cell proliferation and scaffold invasiveness"*; *"FUS::DDIT3 expression more than the microenvironment determined the pre-adipocytic phenotype that is typical for MLS"* — Ranji et al., *J Transl Med* 2024, PMID **38671504** |
| **PDX models (trabectedin-sensitive and -resistant pairs)** | ChIP-seq + RNA-seq showed *"trabectedin inhibits the binding of FUS-DDIT3 to its target genes, restoring adipocyte differentiation"*; resistance = diminishing effect on the chimera over time — Craparotta et al., *J Exp Clin Cancer Res* 2024, PMID **39587691** |
| **MLS cell lines** | Used for SWI/SNF interactome mapping (PMID 40988026) and for IL-24/PRG4/PAI-1 circuitry (PMID 37614985) |

### Model characteristics and limitations
- **Recapitulation:** MPC- and mesoderm-restricted models reproduce the myxoid histology, the adipogenic-differentiation block, and the differentiation-based response to trabectedin/ET-743 — the three features that matter most for mechanism and drug testing.
- **Limitations (explicit):** (i) fat-specific fusion expression fails to produce tumours, so **the model is exquisitely sensitive to the cell of origin and to the differentiation stage targeted**; (ii) several models require a permissive *p53*-depleted background absent from most human MLS; (iii) the Cre/loxP model yields high-grade spindle cell sarcoma rather than MLS proper; (iv) **no model reproduces the human disease's signature extrapulmonary/spinal metastatic tropism**, which is the dominant clinical problem; (v) no zebrafish, *Drosophila*, *C. elegans*, or organoid/iPSC MLS model was identified in this session.
- **Research applications:** cell-of-origin mapping, differentiation-therapy testing (PPARγ agonists, trabectedin), chromatin/SWI/SNF dependency mapping, resistance-mechanism discovery, microenvironment reconstitution.
- **Resources:** MGI, IMSR, Alliance of Genome Resources, Cellosaurus (for MLS lines). *Note: direct MGI/Alliance allele queries failed in this session (API 404 / CAPTCHA), so no MGI allele identifiers are quoted.* A 2025 review surveys the broader landscape: *"GEMMs allow for the precise modelling of recurrent sarcoma genetics"* (Remiszewski et al., *Curr Oncol Rep* 2025, PMID **41123840**, DOI 10.1007/s11912-025-01717-8).

---

## Consolidated Ontology Term Index

**Disease:** `MONDO:0013280 (Myxoid liposarcoma)`
**Phenotypes:** `HP:0012268 (Myxoid liposarcoma)`, `HP:0012034 (Liposarcoma)`, `HP:0030448 (Soft tissue sarcoma)`, `HP:0100242 (Sarcoma)`, `HP:0002653 (Bone pain)`, `HP:6000840 (Localized soft-tissue swelling on extremity)`
**Genes:** `HGNC:4010 (FUS DNA/RNA binding protein)`, `HGNC:2726 (DNA damage inducible transcript 3)`
**Biological processes / functions:** `GO:0045444 (fat cell differentiation)`, `GO:0045599 (negative regulation of fat cell differentiation)`, `GO:0045600 (positive regulation of fat cell differentiation)`, `GO:0003700 (DNA-binding transcription factor activity)`, `GO:0043491 (phosphatidylinositol 3-kinase/protein kinase B signal transduction)`, `GO:0051897 (positive regulation of phosphatidylinositol 3-kinase/protein kinase B signal transduction)`
**Cell types:** `CL:0000134 (mesenchymal stem cell)`, `CL:0002570 (mesenchymal stem cell of adipose tissue)`, `CL:0002334 (preadipocyte)`
**Anatomy:** `UBERON:0000376 (hindlimb stylopod)` (thigh), `UBERON:0001013 (adipose tissue)`, `UBERON:0001130 (vertebral column)`
**Chemicals:** `CHEBI:84050 (trabectedin)`, `CHEBI:28748 (doxorubicin)`, `CHEBI:5864 (ifosfamide)`, `CHEBI:63587 (eribulin)`, `CHEBI:70710 (eribulin mesylate)`
**Interventions:** `NCIT:C1691 (Trabectedin)`, `NCIT:C16042 (Limb Salvage Procedure)`
**Taxa:** `NCBITaxon:9606 (Homo sapiens)`, `NCBITaxon:10090 (Mus musculus)`, `NCBITaxon:9615 (Canis lupus familiaris)`

*Terms not given because they were not looked up in this session: UBERON terms for lung/retroperitoneum, a CL term for mature adipocyte, VBO breed identifiers, and NCIT terms for radiotherapy/cell-therapy interventions. These should be resolved before knowledge-base ingestion rather than inferred.*

---

## Evidence Source Type Summary

| Evidence type | Representative sources |
|---|---|
| **Human clinical — population registry** | PMID 33029074 (NCR, n=901); PMID 32326423 (SEER/NPCR, n=11,162/37,499) |
| **Human clinical — institutional series** | PMID 22190864 (n=160); PMID 43145462 (n=47); PMID 42873287 (n=280) |
| **Human clinical — prospective trials** | PMID 33180100 & 42141895 (DOREMY); PMID 39836945 (lete-cel, NCT02992743); PMID 26874885 (eribulin phase 3); PMID 42352455 (trabectedin pooled); PMID 40056850 (ISG-STS 1001); PMID 41962307 (HyperTET) |
| **Human tissue — molecular/pathology** | PMID 40489430 (multiregion NGS); PMID 42772445 (DDIT3 IHC); PMID 42103615 (FISH); PMID 43002662 (proteogenomics); PMID 22936067 (NY-ESO-1) |
| **Model organism (mouse)** | PMID 11896599; 17468515; 22293175; 31427882 |
| **In vitro / PDX** | PMID 16849546; 38671504; 39587691; 40988026; 37614985 |
| **Review / synthesis** | PMID 39456230; 42279279; 41123840; ESMO–EURACAN–GENTURIS 2021 |
| **Computational** | PMID 42944886 (MRI radiomics); PMID 42142152 (methylation classifier) |

---

**Sources:**

- [FUS::DDIT3 Fusion Protein in the Development of Myxoid Liposarcoma and Possible Implications for Therapy (PMID 39456230)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11506083/)
- [MONDO:0013280 via EBI OLS4](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0013280)
- [MedGen: Myxoid Liposarcoma (UID 104903)](https://www.ncbi.nlm.nih.gov/medgen/?term=613488%5BMIM%5D)
- [Orphadata cross-referencing API, ORPHA:99967](https://api.orphadata.com/rd-cross-referencing/orphacodes/99967?lang=en)
- [HGNC: DDIT3](https://rest.genenames.org/fetch/symbol/DDIT3) · [HGNC: FUS](https://rest.genenames.org/fetch/symbol/FUS)
- [Time Trends and Prognostic Factors for Overall Survival in Myxoid Liposarcomas (PMID 33029074)](https://pmc.ncbi.nlm.nih.gov/articles/PMC7528038/)
- [Increasing Incidence of Liposarcoma, 2001–2016 (PMID 32326423)](https://pmc.ncbi.nlm.nih.gov/articles/PMC7215751/)
- [Prognostic Factors and Metastatic Patterns in Primary Myxoid/Round-Cell Liposarcoma (PMID 22190864)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3236386/)
- [Intratumoral heterogeneity of cancer driver genomic alterations in myxoid liposarcomas (PMID 40489430)](https://pmc.ncbi.nlm.nih.gov/articles/PMC12148203/)
- [Pooled Analysis of Trabectedin Efficacy in MRCLS (PMID 42352455)](https://pmc.ncbi.nlm.nih.gov/articles/PMC13297495/)
- [Letetresgene Autoleucel in Advanced/Metastatic MRCLS (PMID 39836945)](https://ascopubs.org/doi/10.1200/JCO-24-01466) · [NCT02992743](https://clinicaltrials.gov/study/NCT02992743)
- [Adaptimmune FDA Breakthrough Therapy announcement, 13 Jan 2025](https://d1io3yog0oux5.cloudfront.net/_a238800713053d6455e191465ff24faf/adaptimmune/news/2025-01-13_Adaptimmune_Announces_U_S_FDA_Breakthrough_281.pdf) · [OncLive coverage](https://www.onclive.com/view/lete-cel-receives-fda-breakthrough-therapy-designation-for-advanced-myxoid-round-cell-liposarcoma)
- [Dose Reduction of Preoperative Radiotherapy in Myxoid Liposarcoma — DOREMY 2021 (PMID 33180100)](https://dx.doi.org/10.1001/jamaoncol.2020.5865) · [DOREMY 5-year, 2026 (PMID 42141895)](https://doi.org/10.1001/jamaoncol.2026.1577)
- [Deciphering the role of FUS::DDIT3 expression and tumor microenvironment (PMID 38671504)](https://pubmed.ncbi.nlm.nih.gov/38671504/)
- [FET fusion oncoproteins enrich SWI/SNF complex subtypes (PMID 40988026)](https://doi.org/10.1186/s11658-025-00792-w)
- [Mechanism of efficacy of trabectedin against myxoid liposarcoma (PMID 39587691)](https://doi.org/10.1186/s13046-024-03228-z)
- [Eribulin versus dacarbazine, phase 3 (PMID 26874885)](https://doi.org/10.1016/S0140-6736(15)01283-0)
- [Soft tissue and visceral sarcomas: ESMO–EURACAN–GENTURIS Clinical Practice Guidelines](https://www.annalsofoncology.org/article/S0923-7534(21)02184-0/fulltext)
- [Whole-body MRI in myxoid liposarcoma for extra-pulmonary metastatic disease](https://www.sciencedirect.com/science/article/abs/pii/S0748798316000378) · [Distribution and Rate of Myxoid Liposarcoma Spine Metastases](https://link.springer.com/article/10.1245/s10434-023-14309-2)
- [Anatomical patterns and sequence of distant metastasis in myxoid liposarcoma (PMID 43145462)](https://link.springer.com/article/10.1186/s12957-026-04570-6)
- [Taxonomy and MRI Features of Myxoid Soft-Tissue Neoplasms](https://www.ajronline.org/doi/pdf/10.2214/AJR.14.12888) · [Spectrum of Fat-containing Soft-Tissue Masses at MR Imaging](https://pubs.rsna.org/doi/10.1148/rg.2016150133)
- [Liposarcoma in animals, *J Vet Diagn Invest* 2015](https://journals.sagepub.com/doi/full/10.1177/1040638714567190) · [Liposarcomas in dogs: 56 cases (1989-2000)](https://www.researchgate.net/publication/8631766_Liposarcomas_in_dogs_56_cases_1989-2000)
- [Prognostic Factors and Survival in Pediatric and Adolescent Liposarcoma](https://pmc.ncbi.nlm.nih.gov/articles/PMC3443598/)
- [Evaluation of Prognostic Factors in Myxoid Liposarcoma Treated with Neoadjuvant Radiotherapy — systematic review](https://pmc.ncbi.nlm.nih.gov/articles/PMC12192070/)
- [Functional and Oncological Outcomes in Lower Extremity Soft Tissue Sarcoma](https://pmc.ncbi.nlm.nih.gov/articles/PMC12394854/) · [Systematic Review of QoL in Adult Extremity Sarcoma Survivors](https://onlinelibrary.wiley.com/doi/10.1155/2012/171342)
- [ClinicalTrials.gov API query — recruiting myxoid liposarcoma studies](https://clinicaltrials.gov/api/v2/studies?query.cond=myxoid%20liposarcoma&filter.overallStatus=RECRUITING)
- [Europe PMC REST API](https://www.ebi.ac.uk/europepmc/webservices/rest/) (used for abstracts of PMIDs 38671504, 16849546, 17468515, 11896599, 22293175, 31427882, 22936067, 42772445, 42103615, 41108625, 42873287, 43002662, 42141895, 33180100, 40988026, 39587691, 26874885, 42279279, 40056850, 41962307, 42142152, 41123840)
- [EBI OLS4 ontology lookup service](https://www.ebi.ac.uk/ols4/) (HP, GO, CL, UBERON, CHEBI, NCIT, NCBITaxon terms) · [Ensembl REST homology API](https://rest.ensembl.org/)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 70 |
| Resolved | 58 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 12 |
| References weighed for topical relevance | 58 |
| On topic | 30 |
| Off topic | 2 |

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `DOI:10.1155/2012/171342` (3 mentions) - A Systematic Review of the Recent Quality of Life Studies in Adult Extremity Sarcoma Survivors
  - shared terms: sarcoma, patient
- `DOI:10.3390/vetsci12111038` (2 mentions) - Retrospective Analysis of Prevalence of Tumors in Dogs and Cats in Lithuania
  - shared terms: cell

Weighed against this report's own most characteristic terms: `mls`, `liposarcoma`, `myxoid`, `fus`, `cell`, `disease`, `ddit3`, `fusion`, `tumour`, `sarcoma`, `primary`, `metastatic`, `serie`, `patient`, `tissue`, `gene`, `clinical`, `radiotherapy`, `local`, `somatic`.

58 of 70 references resolved; the rest could not be looked up either way.
Resolving is not the same as being relevant, though - see the references listed above as possibly off topic.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 34 |
| Resolved | 30 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 2 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 29 |
| Terms named correctly | 29 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:613488` (1 mention)
- `ORPHA:99967` (4 mentions), reported as "Myxoid/round cell liposarcoma"

30 of 34 terms resolved to a current term; the rest could not be looked up either way.