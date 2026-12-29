---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-19T02:52:13.344862'
end_time: '2026-12-19T03:00:25.984969'
duration_seconds: 492.64
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: MLIP-Related Myopathy
  mondo_id: MONDO:0859322
  category: Mendelian
  causal_genes: MLIP
  omim_id: OMIM:620138
  synonyms: MMCKR1; MLIP-associated myopathy; MLIP-related rhabdomyolysis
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
  num_turns: 33
  total_cost_usd: 1.5646199049999998
  session_id: 901e2a68-5df3-4ad5-a978-a827b0a6c3b0
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 137
  retrieval_calls: 135
  assistant_text_blocks: 3
citation_count: 16
reference_validation:
  total_references: 19
  verified: 17
  not_found: 0
  unverifiable: 2
  confabulation_rate: 0.0
  quotes_checked: 13
  quotes_valid: 13
  relevance_assessed: 17
  on_topic: 12
  validator_version: 0.8.0
term_validation:
  total_terms: 66
  verified: 62
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 39
  labels_matching: 35
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0975830
    reported_labels:
    - "\u2026rhabdomyolysis 2"
    ontology_label: myopathy with myalgia, increased serum creatine kinase, and with
      or without episodic rhabdomyolysis 2
  labels_variant: 3
  not_configured: 3
  not_configured_terms:
  - OMIM:620138
  - OMIM:620971
  - DOID:0061183
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** MLIP-Related Myopathy
- **MONDO ID:** MONDO:0859322 (if available)
- **Causal gene(s):** MLIP
- **OMIM:** OMIM:620138
- **Synonyms:** MMCKR1; MLIP-associated myopathy; MLIP-related rhabdomyolysis
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **MLIP-Related Myopathy** covering all of the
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

I'm gathering primary sources on MLIP myopathy. Next I'll pull the details and abstract quotes from the key papers and databases.

I'm pulling full texts from Europe PMC and checking the ontology term IDs in EBI OLS.

# MLIP-Related Myopathy (MMCKR1; OMIM:620138; MONDO:0859322): Research Report

**Scope and limits of this report.** This report covers the disease defined by MONDO:0859322 (myopathy with myalgia, increased serum creatine kinase, and with or without episodic rhabdomyolysis 1) and OMIM:620138. Its causal gene is **MLIP** (muscular LMNA-interacting protein; HGNC:21355). Two similarly named entries are different diseases and are excluded: MMCKR2 (OMIM:620971), which is caused by *DTNA*, and MONDO:0975830 ("…rhabdomyolysis 2").

Several resources could not be opened directly in this session: PubMed pages, PMC article pages, OMIM, ClinVar/ClinVar Miner, LOVD, KEGG, MedGen and PanelApp. Facts from those sources come from search-engine snippets, Europe PMC API records, or full text I did read (Mezreani et al. 2022). I could not read the per-patient tables of the founding *Brain* 2021 paper, so the per-variant and per-patient detail is incomplete. Quotes are exact only where the Europe PMC abstract text was returned. Ontology IDs were checked in EBI OLS4 during this session.

---

## 1. Disease Information

**Overview.** MLIP-related myopathy is a rare autosomal recessive muscle disease caused by biallelic, mostly truncating, loss-of-function variants in *MLIP*. The founding report described "seven individuals in six families from different ethnic backgrounds with biallelic variants in MLIP" (Lopes Abath Neto et al., *Brain* 2021;144:2722–2731, PMID 34581780, DOI 10.1093/brain/awab275). Their phenotype was mild weakness, exercise-induced muscle pain and variable susceptibility to rhabdomyolysis, on top of persistently raised baseline creatine kinase (hyperCKemia). A 2023 review summarised the disease as "characterized by episodes of rhabdomyolysis, myalgia triggered by mild to moderate exercise", plus mild weakness and sometimes cardiac involvement such as cardiomyopathy and rhythm abnormalities (Al Amrani et al., *J Neuromuscul Dis* 2023;10:293–299, PMID 36641683).

Later reports widened the picture:
- Myopathy with hyperCKemia, including adults, without rhabdomyolysis (PMIDs 34935254, 35672413).
- Late-onset progressive weakness at age 80 (PMID 35915960).
- Exercise-induced stiffness without myalgia or rhabdomyolysis (PMID 42494462, 2026).

**Identifiers**

| Resource | ID |
|---|---|
| MONDO | MONDO:0859322 (myopathy with myalgia, increased serum creatine kinase, and with or without episodic rhabdomyolysis 1). OLS4 cross-references: OMIM:620138, DOID:0061183, MedGen 1824033, UMLS C5774260 |
| OMIM (phenotype) | #620138 MMCKR1 |
| OMIM (gene) | *614106 MLIP |
| KEGG Disease | H02791 |
| Orphanet / ICD-10 / ICD-11 / MeSH | No disease-specific code was retrieved. Generic parent concepts: MONDO:0005336 (myopathy), HP:0003201 (Rhabdomyolysis) |

**Synonyms.** MMCKR1; MLIP-associated myopathy; MLIP-related myopathy; MLIP-related rhabdomyolysis; "recessive myopathy with rhabdomyolysis, myalgia and baseline elevated serum creatine kinase". Gene synonyms (HGNC via OLS4): CIP (cardiac ISL1-interacting protein), muscle-enriched A-type lamin interacting protein, C6orf142, MGC18257.

**Source of evidence.** All evidence comes from individual-patient case reports and small case series, roughly 15–20 patients across about 7 publications. There are no registries or EHR cohorts.

---

## 2. Etiology

- **Causal factor:** biallelic (homozygous or compound heterozygous) germline loss-of-function variants in *MLIP*. The variants are predominantly nonsense, frameshift and canonical-splice (PMIDs 34581780, 34935254, 35672413, 35915960, 42494462).
- **Genetic risk factors:**
  - Consanguinity: reported in the Arab-Muslim family (PMID 34935254) and in the 80-year-old Spanish patient (PMID 35915960).
  - Founder or shared haplotype in the Old Order Amish: p.Lys609Ter in "two distantly related families" (PMID 34935254).
  - No GWAS loci or modifier genes are known.
- **Environmental and triggering factors:**
  - Exertion triggers myalgia and rhabdomyolysis. Salzer-Sheelo et al. describe "muscle decompensation and fatigability during low-to-moderate intensity muscle exertion" (PMID 34935254).
  - Walking or running triggered stiffness in the Mexican cases (PMID 42494462).
  - Other classic rhabdomyolysis triggers (fever, fasting, drugs, anaesthesia) were **not verified** in the sources I could retrieve.
- **Protective factors:** none established.
  - Mezreani et al. suggest that compensatory alternative splicing (exon 4-containing transcripts) and possible read-through or exon-5 skipping may explain a milder adult phenotype. This is a hypothesis, not demonstrated (PMID 35672413).
- **Gene–environment interaction:** genotype (MLIP loss) combined with exercise leads to myalgia or rhabdomyolysis. This is clinical inference; no formal GxE studies exist. The mouse data fit an impaired stress response: "Mlip(-/-) hearts showed an impaired capacity to adapt to stress" (Cattin et al. 2015, PMID 26359501).

---

## 3. Phenotypes

Approximate denominators: 12 patients reviewed through 2022 (PMID 36641683), plus the Al Amrani case and the two Mexican cases (2026). I could not retrieve exact per-phenotype counts, so frequencies are qualitative.

| Phenotype | HPO | Type | Onset / course | Frequency (qualitative) | Sources |
|---|---|---|---|---|---|
| Raised serum CK at baseline, with episodic peaks | HP:0003236 (Elevated circulating creatine kinase activity) | Lab | Childhood → adulthood; persistent | Essentially universal | 34581780, 34935254, 35672413 |
| Rhabdomyolysis, episodic | HP:0003201 (Rhabdomyolysis) | Sign / lab | Childhood; episodic, exercise-triggered | Variable; absent in several later reports | 34581780, 36641683 vs 34935254, 35672413, 42494462 |
| Exercise-induced myalgia | HP:0003738 (Exercise-induced myalgia); HP:0003326 (Myalgia) | Symptom | Episodic | Common in the original cohort; absent in the Mexican cases | 34581780, 36641683, 42494462 |
| Muscle cramps | HP:0003394 (Muscle spasm) | Symptom | Episodic | Reported (e.g., adult case) | 35672413 |
| Mild muscle weakness | HP:0001324 (Muscle weakness); HP:0003701 (Proximal muscle weakness) | Sign | Mild, stable or slowly progressive | Common | 34581780, 36641683 |
| Distal > proximal leg weakness, distal hand weakness (adult case) | HP:0001324 (Muscle weakness) | Sign | Onset ~50 y, progressive | Single case | 35672413 |
| Fatigability / exercise intolerance | HP:0003546 (Exercise intolerance); HP:0003473 (Fatigable weakness) | Symptom | Episodic | Reported | 34935254; 35672413 (poor sports performance at age 5) |
| Exercise-induced muscle stiffness | HP:0008967 (Exercise-induced muscle stiffness) | Symptom | Childhood | Both Mexican cases | 42494462 |
| Cardiac involvement (abnormal ECG, sinus arrhythmia, cardiomyopathy) | HP:0003115 (Abnormal EKG); HP:6001086 (Irregular RR interval, which includes sinus arrhythmia); HP:0001638 (Cardiomyopathy); HP:0011675 (Arrhythmia) | Sign | Not defined | Occasional, "possible" | 34935254, 36641683. Normal ECG, echo and Holter in the adult case (35672413) |
| Gait abnormalities (lordosis, Trendelenburg gait) | — (not looked up) | Sign | Age 60 | Single case | 35672413 |
| Loss of ambulation (age 63) | HP:0002505 (Loss of ambulation) | Disability | Slowly progressive | Single case (per ClinVar snippet) | 35915960 |
| Myopathic EMG | HP:0003458 (EMG: myopathic abnormalities) | Electrophysiology | — | Adult case: "small polyphasic motor units with some fibrillations and positive sharp waves" | 35672413 |
| Internalized nuclei on biopsy | HP:0031237 (Internally nucleated skeletal muscle fibers) | Pathology | — | Scattered fibres (P1, P4 in the founding cohort); "many fibers with internal nuclei" in the adult case | 34581780, 35672413 |
| Fibre-size variability, necrotic fibres | HP:0003557 (Increased variability in muscle fiber diameter); HP:0003713 (Muscle fiber necrosis) | Pathology | — | Adult case | 35672413 |
| Joint / neurological / behavioural findings | e.g., HP:0034392 (Joint contracture). The specific joint finding was not verified | — | — | Case 1 only; "not previously described" | 42494462 |

**Quality of life.** No EQ-5D, SF-36 or other patient-reported outcome data exist. The main impacts are exercise limitation, pain episodes, the risk of rhabdomyolysis-related hospitalisation and, in rare adults, loss of mobility.

---

## 4. Genetic / Molecular Information

**Gene.** *MLIP*, HGNC:21355, on chromosome 6 (former name C6orf142). The gene spans about 247 kb (OMIM 614106 snippet).

Key features of the gene and protein:
- It is "a unique single copy gene that is an innovation of amniotes".
- It "encodes alternatively spliced variants (23–57 kDa)" and is "expressed ubiquitously and most abundantly in heart, skeletal, and smooth muscle".
- "MLIP interacts directly and co-localizes with lamin A and C in the nuclear envelope" and co-localises with PML bodies (Ahmady et al., *J Biol Chem* 2011, PMID 21498514).
- In mouse, tissue-specific alternative transcription start sites mean "the heart utilizes only exon 1a … whereas the brain exclusively uses exon 1b". The lamin-binding domain is encoded in exon 1a (Cattin et al., *J Biol Chem* 2018, PMID 30389785).
- In human muscle the most highly expressed isoforms are MLIP-213 and MLIP-206 (OMIM summary of PMID 34581780).

**Reported pathogenic variants** (this list is incomplete; the founding cohort's six variants were not all retrieved)

| Variant | Type | Zygosity / population | Source |
|---|---|---|---|
| c.1706delA, p.His569ProfsTer7 (exon 4) | Frameshift | Homozygous | 34581780 (via OMIM snippet) |
| c.1799delT (exon 4) | Frameshift | Compound heterozygous | 34581780 (via OMIM snippet) |
| c.1825A>T, p.Lys609Ter | Nonsense | Homozygous; Old Order Amish | 34935254 |
| c.2530C>T, p.Arg844Ter | Nonsense | Homozygous; Arab-Muslim girl, consanguineous parents; gnomAD ~0.00002 (ClinVar Miner snippet) | 34935254 |
| NM_001281747.2:c.2284C>T, p.Gln762Ter (exon 5) | Nonsense | Homozygous; adult male | 35672413 |
| c.668del, p.Leu223CysfsTer8 | Frameshift | Homozygous; 80-year-old, consanguineous | 35915960 |
| c.645+2T>C and c.1905_1912del | Splice-donor and frameshift | Compound heterozygous (case 1); c.1905_1912del homozygous (case 2); Mexico | 42494462 |
| c.628C>T, c.1739del | Truncating | Listed in ClinVar Miner; individual patient source not verified | ClinVar Miner snippet |

- **ACMG classification:** across ClinVar, the condition has about 7 pathogenic and 2 likely pathogenic MLIP submissions (ClinVar Miner snippet). I could not retrieve individual records.
- **Origin:** all germline. No somatic disease relevance has been reported.
- **Functional consequence:** loss of function.
  - The founding cohort's truncating variants were "predicted to result in disruption of the nuclear localizing signal of MLIP" (PMID 34581780).
  - In the adult case, "decreased MLIP levels are seemingly due to nonsense-mediated decay of transcripts containing the exon 5 mutation", while "a compensatory mechanism upregulates the functionally lacking isoforms and generates novel transcripts" (PMID 35672413). There, MLIP transcripts fell by about 40% on ddPCR/RT-qPCR. The 27 kDa protein isoform was decreased, but the 50 kDa isoform showed "a negligible change".
  - A secondary French summary of the *Brain* paper reports reduced RNA of the main isoform in three patients, but nuclear MLIP protein amounts comparable to controls (PMID 34878397; I could not read it directly).
- **Modifier genes:** none known. LMNA was "considerably" upregulated in the adult case's muscle (PMID 35672413).
- **Epigenetics:** a bioinformatic and HUVEC study reports that "MLIP expression is regulated by promoter methylation and chromatin accessibility", in a sepsis context unrelated to this myopathy (PMID 40028316).
- **Chromosomal abnormalities:** none reported.

---

## 5. Environmental Information

- **Exercise / exertion:** the principal trigger. Even low-to-moderate exertion can trigger symptoms (PMID 34935254; PMID 36641683).
- **Toxins, infections, other lifestyle factors:** I retrieved no evidence on drugs, toxins or infectious triggers. Not established.

---

## 6. Mechanism / Pathophysiology

**Causal chain (human data plus model inference)**

1. Biallelic truncating *MLIP* variants **lead to** premature stop codons, mostly in exons 4–5 or upstream (human genetics: PMIDs 34581780, 35672413, 35915960).
2. These **result in** nonsense-mediated decay of the affected transcripts and loss of isoforms containing the nuclear localisation signal. This is demonstrated at RNA level in the adult case (PMID 35672413); NLS disruption is predicted (PMID 34581780).
   - **Branch A:** compensatory splicing toward exon 4-containing / exon 5-lacking transcripts **partially preserves** some protein isoforms. This may **lead to** a milder, adult-onset phenotype. Hypothesis (PMID 35672413).
3. Loss of nuclear MLIP **removes** a lamin A/C-binding nuclear envelope protein and a chromatin-associated factor. MLIP "may function as a transcriptional co-factor" and "is required for C2C12 myoblast differentiation into myotubes" (Ahmady et al., *Cells* 2021, PMID 33802236; in vitro).
4. This **is inferred to lead to** impaired myonuclear positioning and impaired adaptation of muscle to mechanical or metabolic stress, probably through dysregulated Akt/mTOR signalling.
   - Mouse heart: MLIP loss **leads to** cardiac Akt/mTOR hyperactivation and impaired stress adaptation (PMID 26359501).
   - Mouse skeletal muscle: deleting exon 1a gave "a 7-fold increase in the prevalence of centralized nuclei in muscle fibers" (PMID 30389785).
   - The extension to human skeletal muscle is inferred.
5. Under exertion, fragile and maladapted myofibres **undergo** sarcolemmal leak and necrosis. This **results in** persistent hyperCKemia and, when severe, rhabdomyolysis with myalgia (clinical observation; the cellular step is inferred).
6. Repeated injury **leads to** regeneration (internalised nuclei) and, in some patients, chronic myopathy with mild or slowly progressive weakness (biopsy and clinical findings: PMIDs 34581780, 35672413, 35915960).
   - **Branch B (heart):** loss of MLIP/CIP **predisposes** to maladaptive cardiac remodelling. In mice, "Deletion of the CIP-encoding gene accelerated progress from hypertrophy to heart failure", and combined lamin A/C deficiency caused dilated cardiomyopathy (Huang et al., *J Clin Invest* 2015, PMID 26436652). This may underlie the occasional ECG or cardiac findings in patients (inferred).

**Upstream vs downstream.** The genetic lesion, NMD/isoform loss and nuclear lamina/chromatin dysfunction are upstream. Signalling dysregulation (Akt/mTOR, FOXO1, p53) is intermediate. Fibre necrosis, CK release and rhabdomyolysis are downstream.

Pathway notes:
- In the adult case, RNA-seq showed no Akt/mTOR or FOXO1 changes, but the Syndecan-1 pathway was upregulated (PMID 35672413).
- In the CIP mouse heart, FOXO1 and p53 gene networks were disturbed after pressure overload (PMID 26436652).
- MLIP has been reviewed as interacting with "the PI3K/Akt/mTOR pathway, p53, MAPK9, and FOXO transcription factors" (Hamwi et al., *Cells* 2024, PMID 38994962).
- In C3H10T1/2 cells, MLIP is ubiquitinated by UBE3C and competes with Islet-1 in myocardial differentiation (PMID 36112854).

**Suggested GO terms:**
- GO:0005521 (lamin binding)
- GO:0003682 (chromatin binding)
- GO:0005635 (nuclear envelope)
- GO:0005652 (nuclear lamina)
- GO:0016605 (PML body)
- GO:0005654 (nucleoplasm)
- GO:0035914 (skeletal muscle cell differentiation)
- GO:0032006 (regulation of TOR signaling)
- GO:0014898 (cardiac muscle hypertrophy in response to stress)
- GO:0043403 (skeletal muscle tissue regeneration)
- GO:0046716 (muscle cell cellular homeostasis)

**CL terms:** CL:0008002 (skeletal muscle fiber), CL:0000746 (cardiac muscle cell), CL:0000056 (myoblast), CL:0000594 (skeletal muscle satellite cell; regeneration is inferred), CL:0000192 (smooth muscle cell; expression only).

**Omics.** The only omics data are bulk muscle RNA-seq and long-read sequencing in one patient (PMID 35672413). There are no single-cell, spatial, proteomic, metabolomic or CRISPR-screen data.

---

## 7. Anatomical Structures Affected

- **Primary organ/tissue:** UBERON:0001134 (skeletal muscle tissue). Weakness is mostly proximal; distal-predominant leg weakness occurred in one adult (PMID 35672413). The weakness is bilateral and symmetric.
- **Secondary:**
  - UBERON:0000948 (heart) and UBERON:0002349 (myocardium): possible involvement (PMIDs 34935254, 36641683).
  - UBERON:0002113 (kidney): theoretical risk from myoglobinuria during rhabdomyolysis (HP:0002913, Myoglobinuria; HP:0001919, Acute kidney injury). I retrieved no reported renal failure cases.
- **Cells:** skeletal muscle fibres and cardiomyocytes (CL terms above).
- **Subcellular:** nucleus (GO:0005634), nuclear envelope and lamina, PML bodies (PMID 21498514).

---

## 8. Temporal Development

- **Onset:** usually childhood (HP:0011463, Childhood onset); possibly infancy (HP:0003593, Infantile onset). The founding cohort was paediatric; Mezreani et al. describe "seven pediatric biallelic carriers" in the prior literature. Adult presentation is documented (HP:0003581, Adult onset): weakness from about age 50 after poor sports performance from age 5 (PMID 35672413), and an 80-year-old with progressive weakness (PMID 35915960). The ClinVar entry for that patient reportedly records symptoms from early childhood and loss of ambulation at 63, which conflicts with the "late-onset" framing.
- **Course:**
  - Episodic: exertion-triggered myalgia and rhabdomyolysis episodes.
  - Persistent: baseline hyperCKemia.
  - Long-term: weakness is mild and stable or slowly progressive (HP:0003677, Slowly progressive). Some adults progress meaningfully.
- **Stages, remission, critical periods:** none defined. Rhabdomyolysis episodes are self-limited.

---

## 9. Inheritance and Population

- **Inheritance:** autosomal recessive (HP:0000007, Autosomal recessive inheritance).
- **Penetrance:** apparently complete for hyperCKemia in biallelic carriers. Expressivity is highly variable: some patients have rhabdomyolysis, others only hyperCKemia, and onset ranges from childhood to adulthood. No anticipation has been described.
- **Prevalence:** unknown. Fewer than about 20 patients have been published worldwide (PMIDs 36641683, 42494462).
- **Ancestries reported:**
  - Founding cohort: diverse ethnic backgrounds (PMID 34581780).
  - Old Order Amish (p.Lys609Ter; likely founder, by inference); Arab-Muslim (PMID 34935254).
  - Spanish (PMID 35915960).
  - Mexican (PMID 42494462).
  - Japanese and German co-authorship of PMID 34581780 suggests further origins, but this was **not verified**.
- **Consanguinity:** present in several families. It is absent in the adult Q762X case ("absence of … consanguinity", PMID 35672413).
- **Carrier frequency, sex ratio:** not established. Both sexes are affected.

---

## 10. Diagnostics

- **Laboratory:**
  - Serum CK is the key marker. Baseline values are typically raised; the adult case had 888 U/L (PMID 35672413). Values reach "up to 16,000 U/L" in a child (PMID 34935254) and rise much higher during rhabdomyolysis.
  - Urine myoglobin during episodes.
  - HP:0002910 (Elevated circulating hepatic transaminase concentration) is expected with muscle injury. This is inferred and was not verified in MLIP cases.
- **EMG:** myopathic (PMID 35672413).
- **Muscle biopsy** (NCIT:C51895, Muscle Biopsy):
  - Founding cohort: mild changes, with internalised nuclei in scattered fibres, interpreted as regeneration (PMID 34581780).
  - Adult case: "only a single necrotic fiber, but many fibers with internal nuclei", plus fibre-size variability, type 1 atrophy and small rimmed vacuoles in type 2 fibres (PMID 35672413).
- **Imaging:** muscle MRI (NCIT:C16809, Magnetic Resonance Imaging). I retrieved no pattern data.
- **Cardiac screening:** NCIT:C38053 (Electrocardiography) and NCIT:C16525 (Echocardiography Test), given possible cardiac involvement (PMIDs 34935254, 36641683).
- **Genetic testing:**
  - Exome or genome sequencing (NCIT:C101295, Whole Exome Sequencing), or rhabdomyolysis / metabolic myopathy / congenital myopathy panels that include *MLIP*. Genomics England PanelApp rates MLIP green on its rhabdomyolysis panels and also lists it on congenital myopathy and cardiac arrhythmia panels.
  - Reanalysis of exome data found c.668del (PMID 35915960).
  - Muscle **RNA-seq** found the variant after "inconclusive gene panel testing" (PMID 35672413), showing its value as a second-tier test.
  - CMA, karyotype, FISH, mtDNA and repeat-expansion testing are not relevant, except to exclude differentials.
- **Advice from the literature:** pathogenic MLIP variants should be sought in undiagnosed patients with exercise-induced myalgia and rhabdomyolysis (PanelApp summary of PMID 34581780). MLIP should also be considered "outside of pediatric cases" (PMID 35672413).
- **Differential diagnosis** (general, not MLIP-specific evidence): other causes of recurrent rhabdomyolysis such as *RYR1*, *LPIN1*, *ACADVL*/fatty-acid oxidation disorders, glycogenoses (*PYGM*), dystrophinopathies/*ANO5*, *DTNA* (MMCKR2), and *OBSCN*. Distinguishing features of MLIP disease are persistent baseline hyperCKemia, mild myopathic biopsy with internalised nuclei, and normal metabolic work-up. This list is inferred.
- **Formal criteria and screening:** none exist. Cascade testing of siblings is reasonable (inferred).

---

## 11. Outcome / Prognosis

- No disease-specific mortality or survival data. Patients have survived to 60 years (PMID 35672413) and 80 years (PMID 35915960).
- **Morbidity:**
  - Recurrent rhabdomyolysis episodes; acute kidney injury is a theoretical complication.
  - Chronic mild weakness, with possible progression to gait disturbance and loss of ambulation in later adulthood.
  - Possible cardiac rhythm or myocardial involvement.
- **Prognostic factors:** none validated. Adult-onset or protein-preserving variants may be milder, which is a hypothesis (PMID 35672413).

---

## 12. Treatment

No disease-specific, approved or trial treatments exist. I found no MLIP trials, and no gene or RNA therapy programmes.

Management is supportive and extrapolated from general rhabdomyolysis and myopathy care; none of it is validated for MLIP:
- Hydration and intravenous fluids during rhabdomyolysis: NCIT:C28009 (Hydration).
- Graded exercise counselling and avoiding strenuous exertion: NCIT:C15302 (Physical Therapy).
- Cardiac surveillance with ECG and echocardiography.
- Genetic counselling: NCIT:C15240 (Genetic Counseling).

Experimental angle: in mice, cardiac CIP/MLIP overexpression (transgenic and AAV) "prevented pathologic remodeling and preserved cardiac function" (PMID 26436652). This is a preclinical rationale for gene replacement, not a human therapy. No pharmacogenomic data exist.

---

## 13. Prevention

- **Primary:** none (genetic disease). Carrier and prenatal or preimplantation testing is possible once familial variants are known, especially in consanguineous or Amish communities (inferred).
- **Secondary:** early recognition when a child has persistent hyperCKemia or exercise myalgia, followed by genetic testing.
- **Tertiary:** avoid triggering exertion, hydrate, seek prompt care for dark urine or severe myalgia, and screen the heart periodically (inferred from the phenotype).
- Immunization and public-health measures: not applicable.

---

## 14. Other Species / Natural Disease

- No naturally occurring animal disease has been reported. I did not access OMIA.
- MLIP is an amniote-specific gene ("innovation of amniotes", PMID 21498514), so fish and invertebrates have no ortholog.
- Mouse ortholog: *Mlip* (formerly 2310046A06Rik) in NCBITaxon:10090 (Mus musculus). I did not retrieve the NCBI Gene ID.
- Zoonotic potential: not applicable.

---

## 15. Model Organisms

| Model | Phenotype | Recapitulation | Source |
|---|---|---|---|
| *Mlip*−/− mouse (global KO) | Normal baseline cardiac function, but metabolic abnormalities and cardiac Akt/mTOR overactivation. After isoproterenol (CHEBI:64317, isoprenaline): rapid heart-weight gain without cardiomyocyte hypertrophy and impaired adaptation. Cardiac MLIP overexpression inhibits Akt/mTOR | Cardiac stress susceptibility; skeletal muscle not characterised in this abstract | Cattin et al. 2015, PMID 26359501 |
| *Mlip* exon 1a-deleted mouse | 7-fold increase in centrally nucleated muscle fibres | Reproduces the internalised-nuclei pathology (more prominent than in patients, per the *Brain* 2021 discussion) | Cattin et al. 2018, PMID 30389785 |
| CIP (MLIP) KO mouse | More fibrosis and accelerated progression to heart failure under pressure overload (TAC). Combined with *Lmna* deletion: severe dilated cardiomyopathy | Cardiac branch; lamin interaction in vivo | Huang et al. 2015, PMID 26436652 |
| C2C12 myoblast knockdown (in vitro) | ↓MyoD/MyoG, impaired differentiation; Mlip binds chromatin | Mechanistic | Ahmady et al. 2021, PMID 33802236 |
| Patient muscle tissue (ex vivo) | RNA-seq, ddPCR, western blot | Human mechanism | PMID 35672413 |

**Limitations of the models:**
- No model has shown exercise-induced rhabdomyolysis or quantified CK elevation. Retrieved sources do not report this.
- Patient iPSC models do not exist.
- There are no zebrafish or Drosophila models, because the gene is absent in those lineages.

Mouse resources: MGI (*Mlip*). I could not retrieve the allele listings.

---

## Key evidence items (PMID → quote)

| PMID | Paper | Quote |
|---|---|---|
| 34581780 | Lopes Abath Neto et al., *Brain* 2021 | "Here we report seven individuals in six families from different ethnic backgrounds with biallelic variants in MLIP." / "The biallelic truncating variants were predicted to result in disruption of the nuclear localizing signal of MLIP." |
| 34935254 | Salzer-Sheelo et al., *Eur J Neurol* 2022 | "five individuals from two unrelated pedigrees" / "biallelic truncating variants in MLIP result in myopathy characterized by hyperCKemia." |
| 35672413 | Mezreani et al., *npj Genom Med* 2022 | "a new adult-onset myopathy with muscle weakness and hyperCKemia caused by a nonsense variant in muscular LMNA-interacting protein (MLIP)" / "Muscle pain and cramping were observed but no rhabdomyolysis was reported." |
| 36641683 | Al Amrani et al., *J Neuromuscul Dis* 2023 | "characterized by episodes of rhabdomyolysis, myalgia triggered by mild to moderate exercise" |
| 35915960 | Bermejo-Guerrero et al., *Brain* 2022 (letter) | No abstract; reports homozygous c.668del in an 80-year-old |
| 42494462 | *Mol Syndromol* 2026 | Two Mexican cases; stiffness with walking or running; no myalgia, cramps or rhabdomyolysis |
| 21498514 | Ahmady et al., *J Biol Chem* 2011 | "MLIP interacts directly and co-localizes with lamin A and C in the nuclear envelope." |
| 26359501 | Cattin et al., *J Biol Chem* 2015 | "MLIP is required for normal myocardial adaptation to stress through integrated regulation of the Akt/mTOR pathways." |
| 30389785 | Cattin et al., *J Biol Chem* 2018 | "a 7-fold increase in the prevalence of centralized nuclei in muscle fibers" |
| 26436652 | Huang et al., *J Clin Invest* 2015 | "Deletion of the CIP-encoding gene accelerated progress from hypertrophy to heart failure" |
| 33802236 | Ahmady et al., *Cells* 2021 | "Mlip is required for C2C12 myoblast differentiation into myotubes." |
| 34581775 | Ravenscroft & Cabrera-Serrano, *Brain* 2021 | Commentary on PMID 34581780: "Another step towards defining the genetic landscape of rhabdomyolysis" |

**Discrepancies I could not resolve:**
- Salzer-Sheelo et al. report five individuals, but the retrieved abstract snippets describe three Amish individuals plus one Arab girl, which totals four.
- The 80-year-old patient is framed as late-onset, but ClinVar reportedly records onset in early childhood.

**Sources:** [Brain 2021 (OUP)](https://academic.oup.com/brain/article/144/9/2722/6377325) · [PubMed 34581780](https://www.pubmed.gov/34581780/) · [Eur J Neurol 2022](https://onlinelibrary.wiley.com/doi/10.1111/ene.15218) · [npj Genom Med 2022](https://www.nature.com/articles/s41525-022-00307-y) · [Brain 2022 letter](https://academic.oup.com/brain/article/145/10/e99/6653152) · [JND 2023, PMID 36641683](https://pubmed.ncbi.nlm.nih.gov/36641683) · [Mol Syndromol 2026, PMID 42494462](https://pubmed.ncbi.nlm.nih.gov/42494462/) · [OMIM 620138](https://www.omim.org/entry/620138) · [OMIM 614106](https://omim.org/entry/614106) · [KEGG H02791](https://www.kegg.jp/entry/H02791) · [PanelApp MLIP](https://panelapp.genomicsengland.co.uk/panels/1141/gene/MLIP) · [Cattin 2015 (PMC4646324)](https://pmc.ncbi.nlm.nih.gov/articles/PMC4646324) · [Huang 2015, PMID 26436652](https://pubmed.ncbi.nlm.nih.gov/26436652/) · [Ahmady 2011 (PMC3103349)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3103349) · [Cells 2021](https://mdpi.com/2073-4409/10/3/615) · [ClinVar Miner](https://clinvarminer.genetics.utah.edu/variants-by-gene/MLIP) · Europe PMC REST API · EBI OLS4

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 19 |
| Resolved | 17 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 2 |
| Quoted claims checked | 13 |
| Quoted claims found in source | 13 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 17 |
| On topic | 12 |
| Off topic | 0 |

17 of 19 references resolved; the rest could not be looked up either way.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 66 |
| Resolved | 62 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 39 |
| Terms named correctly | 35 |
| Terms named as a **different** term | 1 |
| Terms whose name is worth a second look | 3 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0975830` (1 mention) - the report calls it "…rhabdomyolysis 2"; MONDO calls it **myopathy with myalgia, increased serum creatine kinase, and with or without episodic rhabdomyolysis 2**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `CL:0000594` (1 mention) - the report calls it "skeletal muscle satellite cell; regeneration is inferred"; CL calls it **skeletal muscle satellite cell**
- `CL:0000192` (1 mention) - the report calls it "smooth muscle cell; expression only"; CL calls it **smooth muscle cell**
- `GO:0005634` (1 mention) - the report calls it "Subcellular:** nucleus"; GO calls it **nucleus**, and lists "cell nucleus" among its other names

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:620138` (3 mentions)
- `OMIM:620971` (1 mention)
- `DOID:0061183` (1 mention)