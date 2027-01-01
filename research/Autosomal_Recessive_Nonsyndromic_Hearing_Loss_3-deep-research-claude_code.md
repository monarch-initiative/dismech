---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-29T14:17:15.162229'
end_time: '2026-12-29T14:21:36.302282'
duration_seconds: 261.14
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Autosomal Recessive Nonsyndromic Hearing Loss 3
  mondo_id: MONDO:0010860
  category: Mendelian
  causal_genes: MYO15A
  omim_id: OMIM:600316
  synonyms: DFNB3; deafness, autosomal recessive 3; autosomal recessive nonsyndromic
    deafness 3; neurosensory nonsyndromic recessive deafness 3; MYO15A-related nonsyndromic
    hearing loss; autosomal recessive nonsyndromic deafness caused by mutation in
    MYO15A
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
  web_search_requests: 12
  num_turns: 19
  total_cost_usd: 1.01585789
  session_id: 0651f5bc-1483-4940-9f6d-6130b2353d1f
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  - Write
  tool_calls: 96
  retrieval_calls: 93
  assistant_text_blocks: 5
citation_count: 10
reference_validation:
  total_references: 25
  verified: 25
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 9
  quotes_valid: 8
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:27375115
  relevance_assessed: 25
  on_topic: 22
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 38
  verified: 37
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 33
  labels_matching: 18
  labels_variant: 15
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Autosomal Recessive Nonsyndromic Hearing Loss 3
- **MONDO ID:** MONDO:0010860 (if available)
- **Causal gene(s):** MYO15A
- **OMIM:** OMIM:600316
- **Synonyms:** DFNB3; deafness, autosomal recessive 3; autosomal recessive nonsyndromic deafness 3; neurosensory nonsyndromic recessive deafness 3; MYO15A-related nonsyndromic hearing loss; autosomal recessive nonsyndromic deafness caused by mutation in MYO15A
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Autosomal Recessive Nonsyndromic Hearing Loss 3** covering all of the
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

I'm gathering primary sources on MYO15A/DFNB3. Next I'm looking up the mutation update, the isoform studies, the Bengkala founder population, and the treatment literature.

I'll run these lookups now, as the coordinator asked. The first batch covers the OLS terms, the first E-utilities searches for the author-based references, and the two ClinicalTrials.gov and Orphanet pages.

Most of the OLS and PubMed lookups came back. Several PMIDs still need titles confirmed before I can report them, and I'll fetch those abstracts now.

All the requested lookups are done except Orphanet, which returned a verification page instead of the disease record. Two of your PMID-to-author assignments turned out to be different papers, flagged below.

**A. OLS lookups**

| Query | ID | Label |
|---|---|---|
| uberon, exact "inner ear" | UBERON:0001846 | internal ear (exact synonym "inner ear") |
| uberon "vestibular system" | UBERON:0004681 | vestibular system |
| uberon "vestibule of ear" | UBERON:0005236 | osseus labyrinth vestibule (exact synonyms include "vestibule of bony labyrinth"; "vestibule of ear" is not an exact label) |
| go "stereocilium bundle" | GO:0032421 | stereocilium bundle |
| go "actin filament bundle" | GO:0032432 | actin filament bundle |
| ncit "Cochlear Implantation" | NCIT:C157820 | Cochlear Implant (no procedure term returned; the closest procedure-like hit is NCIT:C219863, "Cochlear Implant Revision Surgery") |
| ncit "Cochlear Implant Placement" | none | 0 results |
| ncit "Genetic Counseling" | NCIT:C15240 | Genetic Counseling |
| ncit "Gene Therapy" | NCIT:C15238 | Gene Therapy |
| hp "Mild sensorineural hearing impairment" | HP:0008587 | Mild neurosensory hearing impairment (exact synonym "Mild neurosensory hearing loss") |
| hp "Low-frequency hearing loss" | HP:0008542 | Low-frequency hearing loss |
| hp "High-frequency hearing impairment" | HP:0005101 | High-frequency hearing impairment |
| ncbitaxon "Mus musculus" | NCBITaxon:10090 | Mus musculus |
| ncbitaxon "Homo sapiens" | NCBITaxon:9606 | Homo sapiens |
| go "motor activity" | GO:0003777 | microtubule motor activity (wrong for actin; not used) |
| go "actin-dependent ATPase activity" | GO:0000146 | microfilament motor activity (exact synonym "actin-dependent ATPase activity") |

The "microfilament motor activity" query returned GO:0000146 as its top hit as well.

**B. PubMed**

All PMIDs below were confirmed with E-utilities efetch.

| Reference | PMID | Title (as returned) |
|---|---|---|
| Belyantseva 2005 | 15654330 | Myosin-XVa is required for tip localization of whirlin and differential elongation of hair-cell stereocilia. (Nat Cell Biol 2005) |
| Friedman 1995 | 7704031 | A gene for congenital, recessive deafness DFNB3 maps to the pericentromeric region of chromosome 17. (Nat Genet 1995) |
| Fang 2015 | 26302205 | The 133-kDa N-terminal domain enables myosin 15 to maintain mechanotransducing stereocilia and is essential for hearing. (eLife 2015) |
| Zhang 2019 | 30953472 | Genotype-phenotype correlation analysis of MYO15A variants in autosomal recessive non-syndromic hearing loss. (BMC Med Genet 2019) |
| Moreland 2025 | 39843411 | Myosin-based nucleation of actin filaments contributes to stereocilia development critical for hearing. (Nat Commun 2025) |
| Nal 2007 | 17546645 | Mutational spectrum of MYO15A: the large N-terminal extension of myosin XVA is required for hearing. (Hum Mutat 2007) |
| Winata 1995 (Bengkala) | 7616538 | Congenital non-syndromal autosomal recessive deafness in Bengkala, an isolated Balinese village. (J Med Genet 1995) |
| Gong R 2022 (cryo-EM, jordan) | 35857845 | Structural basis for tunable control of actin dynamics by myosin-15 in mechanosensory stereocilia. (Sci Adv 2022) |
| Anderson DW 2000 | 10915760 | The motor and tail regions of myosin XV are critical for normal structure and function of auditory and vestibular hair cells. (Hum Mol Genet 2000; not Hear Res) |
| Hadi 2020 isoform | 40027801 | Not a 2020 paper. This is Behnammanesh G et al., bioRxiv preprint 2025, "A Myosin Nanomotor Essential for Stereocilia Maintenance Expands the Etiology of Hereditary Hearing Loss DFNB3." (Hadi S is a co-author.) |
| Manzoli 2016 | none | 0 results for Manzoli AND Myo15 |
| Miyagawa 2015 Japan MYO15A | 25792667 | Mutations in the MYO15A gene are a significant cause of nonsyndromic hearing loss: massively parallel DNA sequencing-based analysis. (Ann Otol Rhinol Laryngol 2015, not PLoS One) |

Notes on the table:
- The Miyagawa search also returned PLoS One papers 24130743 (2013) and 23967202 (2013). Both are Miyagawa papers that mention MYO15A among other deafness genes, but neither is titled as a MYO15A study.
- The gene therapy/AAV search (`Myo15 AND (gene therapy OR AAV) AND shaker`) returned one PMID, 9603735, the Probst 1998 BAC-transgene rescue paper. It is not an AAV study, and no AAV paper was found.

**Verbatim abstract sentences (quotes kept under 125 characters)**
- 15654330: "Myosin-XVa then delivers whirlin to the tips of stereocilia."
- 7704031: "Two percent of the residents of Bengkala, Bali, have profound, congenital, neurosensory, nonsyndromal deafness"
- 26302205: "Mutations of the molecular motor myosin 15 stunt stereocilia growth and cause deafness."
- 30953472: "The majority of MYO15A variants are associated with a congenital severe-to-profound hearing loss phenotype"
- 39843411: "Here, we show that MYO15A is itself an actin nucleation-promoting factor."
- 17546645: "These data demonstrate that isoform 1, containing the large N-terminal extension, is also necessary for normal hearing."
- 35857845: "Here, we present cryo-electron microscopy structures of myosin-15 bound to F-actin,"
- 10915760: "Recessive mutations in myosin 15, a class XV unconventional myosin, cause profound congenital deafness in humans"

**C. ClinicalTrials.gov and Orphanet**
- ClinicalTrials.gov (`https://clinicaltrials.gov/api/v2/studies?query.term=MYO15A`): HTTP 200 with `{"studies":[]}`. No studies were returned for MYO15A.
- Orphanet (`https://www.orpha.net/en/disease/detail/90636`): HTTP 200, but the response was a connection-verification page, not the disease record. No ORPHA code was obtained. I did not retry or try other URLs, since the page is blocked by a verification check. Retrying would most likely hit the same check, so a direct check in a browser is the realistic route to the DFNB3 code.

Final URLs read (all E-utilities or OLS API endpoints, plus the two URLs above):
- `https://www.ebi.ac.uk/ols4/api/search` (queries listed in A)
- `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi` and `efetch.fcgi` (PMIDs listed in B)
- `https://clinicaltrials.gov/api/v2/studies?query.term=MYO15A`
- `https://www.orpha.net/en/disease/detail/90636`

# Autosomal Recessive Nonsyndromic Hearing Loss 3 (DFNB3; MYO15A): Research Report

**How I scoped this report.** It covers MONDO:0010860 (autosomal recessive nonsyndromic hearing loss 3), OMIM 600316, which is caused by biallelic variants in **MYO15A**. The gene is HGNC:7594 (MYO15A), "myosin XVA", located at 17p11.2 (retrieved from the HGNC REST service). I found the literature through web search and checked every PMID listed against PubMed E-utilities. Orphanet sent back a verification page rather than the record, and a few sections have no disease-specific data at all; I say so where that applies. The ontology IDs come from EBI OLS4 lookups.

---

## 1. Disease Information

**Overview.** DFNB3 is a congenital, nonsyndromic sensorineural hearing loss. It is inherited as an autosomal recessive trait and is usually severe to profound. The locus was first mapped in Bengkala, a village in north Bali: "Two percent of the residents of Bengkala, Bali, have profound, congenital, neurosensory, nonsyndromal deafness" (Friedman et al. 1995, PMID 7704031). Linkage analysis placed the gene in the pericentromeric region of chromosome 17, in a 5.3 cM interval between D17S122 and D17S783 (PMID 7704031). In 1998 the gene was identified as the unconventional myosin MYO15 (PMID 9603736). The same year, a BAC transgene carrying the mouse orthologue Myo15 rescued the deafness of shaker-2 mice (PMID 9603735).

**Identifiers**
- **MONDO:** MONDO:0010860 (autosomal recessive nonsyndromic hearing loss 3)
- **OMIM:** 600316 (phenotype). The OMIM gene entry number was not retrieved.
- **HGNC:** HGNC:7594 (MYO15A)
- **Orphanet:** I could not retrieve it. The Orphanet page returned a verification wall, so no ORPHA code is given here.
- **ICD-10, ICD-11, MeSH:** I did not retrieve these. Generic sensorineural hearing loss codes would apply (for example, ICD-10 H90.3), but I did not verify that code in this session.

**Synonyms:** DFNB3; deafness, autosomal recessive 3; autosomal recessive nonsyndromic deafness 3; neurosensory nonsyndromic recessive deafness 3; MYO15A-related nonsyndromic hearing loss.

**Source of the information.** Everything here comes from aggregated, disease-level resources and published family and cohort studies, mainly consanguineous pedigrees and sequencing cohorts. None of it comes from EHR data.

## 2. Etiology

- **Cause.** The disease is purely genetic: biallelic (homozygous or compound heterozygous) loss-of-function variants in MYO15A. Wang et al. found "two missense mutations and one nonsense mutation" that cosegregated with congenital recessive deafness in three unrelated DFNB3 families (PMID 9603736).
- **Genetic risk.** The main risk factors are consanguinity and founder alleles, for example in the Bengkala isolate (PMID 7616538) and in Pakistani, Iranian and Turkish families (PMID 17546645, PMID 17853461). Rehman et al. write that "Across diverse ethnic groups, mutations of MYO15A at the DFNB3 locus appear to be the third or fourth most common cause" of ARNSHL (PMID 27375115).
- **Environmental risk, protective factors, and gene–environment interactions.** I found no data. No environmental cause, protective variant, or GxE interaction has been reported for DFNB3. As with any sensorineural loss, noise or ototoxic drugs could in principle worsen residual hearing, but I found no MYO15A-specific evidence for that.
- **Modifiers.** None has been established. The variation in severity is attributed mainly to where the variant sits in the gene and which isoform it affects (see §4).

## 3. Phenotypes

| Phenotype | HPO | Onset, severity and course | Frequency | Evidence |
|---|---|---|---|---|
| Congenital sensorineural hearing loss | HP:0008527 (Congenital sensorineural hearing impairment) | Congenital and prelingual | Nearly all patients (the hallmark feature) | "The majority of MYO15A variants are associated with a congenital severe-to-profound hearing loss phenotype" (PMID 30953472) |
| Profound / severe SNHL | HP:0011476 (Profound sensorineural hearing impairment); HP:0008625 (Severe sensorineural hearing impairment) | Usually stable and profound | Most patients | PMID 30953472, PMID 27375115 |
| Prelingual onset | HP:0000399 (Prelingual sensorineural hearing impairment) | Before speech develops | Most patients | PMID 7704031 |
| Milder or moderate loss with residual low-frequency hearing (down-sloping audiogram) | HP:0008504 (Moderate sensorineural hearing impairment); HP:0005101 (High-frequency hearing impairment); HP:0008542 (Low-frequency hearing loss), which applies only when the low frequencies are the ones affected | Variable, sometimes progressive | A minority; enriched for variants in exon 2 / the N-terminal domain | Zhang 2019 (PMID 30953472); 2015 literature analysis ([PMC4588721](https://pmc.ncbi.nlm.nih.gov/articles/PMC4588721)) |
| Progressive hearing loss | HP:0000408 (Progressive sensorineural hearing impairment) | Reported in some patients with the milder phenotype | Uncommon | [PMC6451310](https://pmc.ncbi.nlm.nih.gov/articles/PMC6451310) |
| Delayed speech and language (secondary) | HP:0000750 (Delayed speech and language development) | Childhood, if not treated | Common when there is no early intervention | Inferred from prelingual profound deafness |
| Inheritance | HP:0000007 (Autosomal recessive inheritance) | — | — | PMID 7616538 |

**Vestibular function.** Shaker-2 mice have clear vestibular dysfunction (circling and head bobbing; PMID 9603735, PMID 10915760). In humans, DFNB3 is classed as nonsyndromic, and I found no consistent evidence of a vestibular phenotype. HP:0001751 (Abnormal vestibular function) should therefore **not** be assigned without patient-level evidence.

**Genotype–phenotype complexity.** Zhang et al. observed that milder phenotypes also occur with variants outside exon 2, "indicating that the genotype-phenotype correlation of MYO15A is complicated" (PMID 30953472). In a 2022 Chinese cohort, Fu et al. found that biallelic non-truncating variants commonly caused profound loss, and that truncating alleles increased risk (DOI 10.1186/s12920-022-01201-3).

**Quality of life.** I found no DFNB3-specific EQ-5D, SF-36 or other QoL data. The main burden is on communication, language and education, as with other congenital profound deafness. In Bengkala, the community developed a village sign language that "is used by many of the hearing and deaf people" (PMID 7616538).

## 4. Genetic and Molecular Information

**Gene structure.** MYO15A has 66–67 exons, and alternative splicing produces two main isoforms (Liang et al. 1999, PMID 10552926):
- **Isoform 1** contains exon 2, which encodes a large N-terminal extension of about 133 kDa (1,223–1,233 residues).
- **Isoform 2** skips exon 2 and starts translation in exon 3.

The full-length protein has 3,530 residues, which makes it "the largest known myosin in the mammalian proteome" (PMID 27375115). Its domains are the N-terminal extension, an ATPase motor domain, IQ motifs, MyTH4–FERM tandems, an SH3 domain, and a C-terminal PDZ-binding motif.

**Variant spectrum.** Rehman et al. (2016) catalogued 192 recessive mutations across 49 of the 67 exons. Exon 2 carries 17 truncating mutations but "no convincing deafness-causing missense mutations" (PMID 27375115). Nal et al. (2007) reported 16 novel mutations in 20 DFNB3-linked families. They concluded that "isoform 1, containing the large N-terminal extension, is also necessary for normal hearing" (PMID 17546645).

Variant classes seen include:
- missense variants, concentrated in the motor and MyTH4/FERM domains
- nonsense and frameshift variants
- splice-site variants (Chen et al. 2022 reviewed 58 splice-site variants associated with severe deafness; PMID 36401330)
- small indels

I did not retrieve ClinVar counts or gnomAD allele frequencies in this session.

**Origin and functional consequence.** All reported variants are germline. They cause **loss of function**, and I found no reports of gain-of-function or dominant-negative alleles. Kalay et al. modelled a novel motor-domain mutation and found it disrupted motor function (PMID 17853461).

**Modifiers, epigenetics, chromosomal abnormalities.** None reported. The gene lies in 17p11.2, the Smith–Magenis region, so a deletion of that region could in principle unmask a recessive allele. I did not retrieve a published case.

## 5. Environmental Information

Not applicable. No environmental, lifestyle or infectious factors cause or modify DFNB3 in the literature I retrieved.

## 6. Mechanism and Pathophysiology

**Causal chain**

1. Biallelic MYO15A loss-of-function variants **lead to** absent or nonfunctional myosin XVa. Variants outside exon 2 affect both isoforms; exon 2 truncations affect only isoform 1. (Human genetics: PMID 9603736, PMID 17546645.)
2. **Branch A (isoform 2, development).** Without motor activity, myosin XVa cannot move to stereocilia tips. As a result, the elongation complex fails to assemble there. That complex comprises whirlin, EPS8, GPSM2 and GNAI3. Evidence:
   - "Myosin-XVa then delivers whirlin to the tips of stereocilia" (PMID 15654330).
   - Elongation-complex proteins are absent from the stereocilia of shaker-2 mice (PMID 39843411).
   - This step comes from mouse and in vitro work.
3. **Branch A, continued.** Myosin XVa also acts directly as an actin nucleation-promoting factor: "MYO15A is itself an actin nucleation-promoting factor" (PMID 39843411). Cryo-EM structures of the myosin-15–F-actin complex support this; the jordan mutation (D1647G) inhibits polymerization (PMID 35857845). Losing this activity **results in** failed developmental elongation of the actin core. The stereocilia are short, the staircase bundle does not form, and shaker-2 hair cells also show an abnormal basal actin protrusion (PMID 9603735, PMID 15654330).
4. **Branch B (isoform 1, maintenance).** Hair cells switch to isoform 1 as they mature. This isoform moves to the shorter, mechanotransducing stereocilia rows and prevents their actin cores from disassembling. Without it, a normally formed bundle **leads to** later retraction of the transducing stereocilia (Fang et al. 2015, PMID 26302205; mouse). This branch is thought to explain the human N-terminal/exon 2 phenotype, which can be milder or progressive. That link is inferred from the mouse model together with human genotype–phenotype data (PMID 17546645, PMID 30953472). A 2025 preprint describes a myosin nanomotor essential for stereocilia maintenance as expanding DFNB3 etiology (PMID 40027801; I retrieved only the title).
5. Abnormal or retracted hair bundles **result in** loss of mechanoelectrical transduction in inner and outer hair cells. Hearing is lost in the cochlea, and in mice vestibular function is lost too (PMID 10915760).
6. That transduction failure **leads to** congenital (Branch A) or progressive/residual (Branch B) sensorineural hearing loss. Without intervention, prelingual deafness then leads to delayed speech and language development.

**Categories covered**
- **Pathway:** actin cytoskeleton organization; hair-bundle morphogenesis. This is not a classic signalling cascade, but the GPSM2–GNAI3 module is a G-protein component.
- **Protein dysfunction:** loss of motor activity, loss of cargo transport, and loss of nucleation activity.
- **Immune system, metabolism, oxidative stress:** none reported.
- **Omics and single-cell data:** I found no DFNB3-specific datasets.

**Suggested GO terms**
- GO:0007605 (sensory perception of sound)
- GO:0060088 (auditory receptor cell stereocilium organization)
- GO:0007015 (actin filament organization)
- GO:0000146 (microfilament motor activity)

**Suggested CL terms**
- CL:0000202 (auditory hair cell)
- CL:0000589 (cochlear inner hair cell)
- CL:0000601 (cochlear outer hair cell)

## 7. Anatomical Structures Affected

- **Organ:** UBERON:0001846 (internal ear), UBERON:0001844 (cochlea), UBERON:0002227 (spiral organ of cochlea). The vestibular system, UBERON:0004681 (vestibular system), is affected in mice; I found no established human involvement. The body system involved is the sensory (auditory) nervous system. I found no secondary organ involvement.
- **Cells:** auditory hair cells (CL:0000202), both inner and outer (CL:0000589, CL:0000601).
- **Subcellular:** GO:0032420 (stereocilium), GO:0032426 (stereocilium tip), GO:0032421 (stereocilium bundle), GO:0032432 (actin filament bundle).
- **Laterality:** bilateral and symmetric, as is typical of recessive genetic SNHL (I found no specific asymmetry data).

## 8. Temporal Development

- **Onset:** congenital and prelingual (PMID 7704031, PMID 30953472).
- **Course:** usually stable profound loss. A subset of patients with exon 2 / N-terminal variants have residual low-frequency hearing that may progress (PMC4588721; PMID 30953472). In mice, the maintenance defect appears after birth, once the isoform switch has happened (PMID 26302205).
- **Duration:** lifelong. There is no remission.
- **Critical period:** the window for language development in the first years of life. Early cochlear implantation matters during this window (see §12). Residual hearing in patients with N-terminal variants is a reason to choose hearing-preservation implantation (PMC4588721).
- **Formal staging:** none exists.

## 9. Inheritance and Population

- **Inheritance:** autosomal recessive, HP:0000007 (Autosomal recessive inheritance). Penetrance is complete: the Bengkala variant was described as "fully penetrant" (PMID 7616538).
- **Expressivity:** variable, depending on genotype (PMID 30953472).
- **Anticipation and mosaicism:** none reported.
- **Founder effects and consanguinity:** Bengkala, Bali, where about 2% of 2,185 villagers are deaf (PMID 7704031, PMID 7616538). Most published families are consanguineous: Pakistani, Indian, Turkish and Iranian (PMID 17546645, PMID 17853461).
- **Share of ARNSHL caused by MYO15A:**

  | Population | Share |
  |---|---|
  | Pakistan | about 5% of recessive severe-to-profound deafness; 4.9% of GJB2-negative ARNSHL in a pooled table |
  | Iran | 3.3–5.8% |
  | Turkey | about 4.4–4.8% |
  | Japan | MYO15A was a "significant cause" of NSHL in a massively parallel sequencing study (PMID 25792667) |

  The Pakistan, Iran and Turkey figures come from the pooled table in [PMC5010850](https://pmc.ncbi.nlm.nih.gov/articles/PMC5010850) and [PMC7395192](https://pmc.ncbi.nlm.nih.gov/articles/PMC7395192). They are rough estimates from small cohorts.
- **Prevalence and incidence in the general population:** I retrieved none. No carrier frequency was retrieved either, since I did not query gnomAD.
- **Sex ratio:** expected to be 1:1 for an autosomal recessive trait. I found no specific data.

## 10. Diagnostics

- **Audiology:** newborn hearing screening by OAE or AABR, then diagnostic ABR and pure-tone audiometry. The typical result is bilateral severe-to-profound SNHL, sometimes with residual low-frequency hearing.
- **Imaging:** I found no DFNB3-specific data. Inner-ear morphology is expected to be normal on CT/MRI because the defect is cellular. Imaging serves to exclude malformations and cochlear nerve deficiency, which predicts poorer implant outcomes (PMC9405031).
- **Biochemical markers:** none.
- **Genetic testing:**
  - Recommended approach: first rule out GJB2, then use a comprehensive hearing-loss NGS panel or exome sequencing that includes MYO15A.
  - Practical problems: the gene is large (66–67 exons), the giant exon 2 matters, and splice and intronic variants are common (PMID 36401330). Panels and exomes therefore need good coverage of exon 2.
  - Massively parallel sequencing showed that MYO15A is a frequent diagnostic gene (PMID 25792667).
  - CMA, karyotype, FISH, mtDNA testing and repeat-expansion testing are not indicated unless something else suggests them.
- **Differential diagnosis:**
  - other DFNB loci, such as GJB2 (DFNB1), SLC26A4 (where imaging shows an enlarged vestibular aqueduct), OTOF (auditory neuropathy), TMC1 and CDH23
  - syndromic forms, such as Usher syndrome (look for retinitis pigmentosa) and Pendred syndrome
  - acquired causes, such as congenital CMV infection and ototoxicity

## 11. Outcome and Prognosis

- **Survival:** life expectancy is normal. The disease is not lethal, and I found no mortality data.
- **Morbidity:** lifelong hearing disability. Language and educational delays follow if there is no early intervention.
- **Prognostic factors:**
  - Genotype: N-terminal/exon 2 variants are associated with residual hearing (PMC4588721), whereas truncating or non-truncating biallelic variants elsewhere are associated with profound loss (DOI 10.1186/s12920-022-01201-3).
  - Cochlear nerve status (PMC9405031).
  - Age at implantation.
- **Recovery:** hair-cell function does not recover spontaneously.

## 12. Treatment

- **Hearing aids,** NCIT:C183182 (Hearing Aid), for patients with residual or moderate hearing.
- **Cochlear implantation,** NCIT:C157820 (Cochlear Implant). This is a device term; OLS returned no procedure term. Evidence is limited to small series and case reports, but they support good outcomes:
  - Chen et al. 2022 concluded that patients with MYO15A-associated hearing loss are good implant candidates (PMID 36401330).
  - In a Taiwanese cohort, carrying a variant in common NSHL genes including MYO15A was associated with favorable outcomes (PMC9405031).
  - A child implanted at age 1 had satisfactory speech and language at 5 years (PMC9673454).
- **Rehabilitation:** speech-language therapy and auditory-verbal therapy; sign language and educational support.
- **Pharmacotherapy and pharmacogenomics:** none.
- **Gene therapy,** NCIT:C15238 (Gene Therapy): I found no published AAV rescue of a Myo15 mutant in PubMed. The only "rescue" paper is the BAC transgenic correction of shaker-2 (PMID 9603735). A short MYO15A cDNA microinjected into cultured shaker-2 hair cells restored the staircase architecture (PMID 15654330; reported in a press summary). The size of the coding sequence (3,530 aa) is a major barrier to AAV delivery. Myo15 *promoters* are already used to target hair cells in gene therapy for other genes, such as OTOF (PMID 38404504).
- **Clinical trials:** a ClinicalTrials.gov API query for "MYO15A" returned no studies.

## 13. Prevention

- **Primary prevention:** carrier testing for at-risk relatives and consanguineous couples; prenatal diagnosis or PGT once the familial variants are known.
- **Genetic counseling,** NCIT:C15240 (Genetic Counseling): each pregnancy of a carrier couple has a 25% recurrence risk, as for any autosomal recessive condition.
- **Secondary prevention:** universal newborn hearing screening followed by early molecular diagnosis.
- **Tertiary prevention:** early implantation or amplification to prevent language deprivation; protecting residual hearing during surgery.
- **Vaccination and prophylaxis:** not applicable.

## 14. Other Species and Natural Disease

- **Orthologue:** mouse *Myo15* (also written *Myo15a*), in NCBITaxon:10090 (Mus musculus). I did not retrieve an NCBI Gene ID.
- **Naturally occurring disease:** I found no OMIA entry or report of naturally occurring disease in domestic animals. The shaker-2 allele arose spontaneously in a laboratory mouse.
- **Conservation:** the mechanism is conserved between mouse and human: short stereocilia and profound deafness from motor-domain mutations (PMID 9603735, PMID 9603736).
- **Zoonotic potential:** not applicable.

## 15. Model Organisms

| Model | Lesion | Phenotype | Reference |
|---|---|---|---|
| *shaker-2* (*Myo15^sh2*) | Spontaneous missense change at a conserved motor-domain residue | Profound deafness, circling and head bobbing, very short stereocilia, basal actin protrusion; BAC transgene rescue | PMID 9603735 |
| *shaker-2J* and related alleles (motor/tail) | Motor- and tail-region mutations | Abnormal structure and function of auditory and vestibular hair cells | PMID 10915760 |
| Isoform 1–specific knockout (exon 2 / N-terminal) | Only isoform 2 is made | Normal bundle development, then retraction of transducing stereocilia; progressive deafness | PMID 26302205 |
| *jordan* (D1647G) | Motor-domain missense | Impaired actin polymerization and stereocilia elongation | PMID 35857845 |
| Isoform 2–focused analyses | — | Isoform 2 is required for developmental elongation; isoform 1 maintains the shorter stereocilia | PMID 39843411 |

**How well the models fit the human disease.** The shaker-2 phenotype closely matches congenital profound DFNB3, and the isoform 1 knockout mirrors the milder or progressive exon 2 phenotype. Two limitations stand out. Mice show prominent vestibular dysfunction, which is not established in humans. Mice also have a short lifespan and a different developmental timing of hearing onset.

**Uses.** The models are used to study stereocilia elongation, the tip complex and actin nucleation, and to test therapies. They are available from repositories such as MGI and the JAX/MMRRC, though I did not retrieve specific stock IDs.

---

### Key references

| PMID or link | Reference |
|---|---|
| 7704031 | Friedman et al. 1995, *Nat Genet* — DFNB3 maps to chromosome 17 |
| 7616538 | Winata et al. 1995, *J Med Genet* — deafness in Bengkala |
| 9603736 | Wang et al. 1998, *Science* — MYO15 mutations cause DFNB3 |
| 9603735 | Probst et al. 1998, *Science* — BAC transgene rescue of shaker-2 |
| 10552926 | Liang et al. 1999, *Genomics* — human and mouse MYO15 genes |
| 10915760 | Anderson et al. 2000, *Hum Mol Genet* — motor and tail regions of myosin XV |
| 15654330 | Belyantseva et al. 2005, *Nat Cell Biol* — myosin XVa delivers whirlin to stereocilia tips |
| 17546645 | Nal et al. 2007, *Hum Mutat* — MYO15A spectrum; N-terminal extension needed for hearing |
| 17853461 | Kalay et al. 2007, *Am J Med Genet A* — Turkish families; motor-domain modelling |
| 25792667 | Miyagawa et al. 2015, *Ann Otol Rhinol Laryngol* — MYO15A in Japanese NSHL |
| 26302205 | Fang et al. 2015, *eLife* — 133-kDa N-terminal domain maintains stereocilia |
| 27375115 | Rehman et al. 2016, *Hum Mutat* — MYO15A mutation update |
| 30953472 | Zhang et al. 2019, *BMC Med Genet* — genotype–phenotype correlation |
| 35857845 | Gong et al. 2022, *Sci Adv* — cryo-EM of myosin-15 on F-actin |
| 36401330 | Chen et al. 2022, *BMC Med Genomics* — splice variants; implant candidacy |
| 39843411 | Moreland et al. 2025, *Nat Commun* — MYO15A as an actin nucleation-promoting factor |
| 40027801 | Behnammanesh et al. 2025, bioRxiv preprint — stereocilia-maintenance nanomotor |
| 38404504 | 2024, *Mol Ther Nucleic Acids* — Myo15 promoter used for OTOF gene therapy |
| [PMC4588721](https://pmc.ncbi.nlm.nih.gov/articles/PMC4588721) | 2015 literature analysis — N-terminal variants and residual hearing |
| DOI 10.1186/s12920-022-01201-3 | Fu et al. 2022, *BMC Med Genomics* — Chinese cohort |
| [PMC9405031](https://pmc.ncbi.nlm.nih.gov/articles/PMC9405031), [PMC9673454](https://pmc.ncbi.nlm.nih.gov/articles/PMC9673454) | Cochlear implant outcome studies |

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 25 |
| Resolved | 25 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 9 |
| Quoted claims found in source | 8 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 25 |
| On topic | 22 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

- `PMID:27375115`: "the largest known myosin in the mammalian proteome"
  - closest text in source: "The longest human MYO15A transcript encodes a protein of 3,530 residues (isoform 1) that has a predicted molecular weight of 395 kDa, making it the largest of all known myosins in the mammalian proteome"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 38 |
| Resolved | 37 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Terms whose name was checked | 33 |
| Terms named correctly | 18 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 15 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `UBERON:0001846` (2 mentions) - the report calls it "uberon, exact "inner ear", "internal ear"; UBERON calls it **internal ear**, and lists "inner ear" among its other names
- `UBERON:0004681` (2 mentions) - the report calls it "uberon "vestibular system", "vestibular system"; UBERON calls it **vestibular system**
- `UBERON:0005236` (1 mention) - the report calls it "uberon "vestibule of ear"; UBERON calls it **osseus labyrinth vestibule**, and lists "vestibule of bony labyrinth" among its other names
- `GO:0032421` (2 mentions) - the report calls it "go "stereocilium bundle", "stereocilium bundle"; GO calls it **stereocilium bundle**
- `GO:0032432` (2 mentions) - the report calls it "go "actin filament bundle", "actin filament bundle"; GO calls it **actin filament bundle**
- `NCIT:C157820` (2 mentions) - the report calls it "ncit "Cochlear Implantation", "Cochlear Implant"; NCIT calls it **Cochlear Implant**
- `NCIT:C15240` (2 mentions) - the report calls it "ncit "Genetic Counseling", "Genetic Counseling"; NCIT calls it **Genetic Counseling**
- `NCIT:C15238` (2 mentions) - the report calls it "ncit "Gene Therapy", "Gene Therapy"; NCIT calls it **Gene Therapy**
- `HP:0008587` (1 mention) - the report calls it "hp "Mild sensorineural hearing impairment"; HP calls it **Mild neurosensory hearing impairment**
- `HP:0008542` (2 mentions) - the report calls it "hp "Low-frequency hearing loss"; HP calls it **Low-frequency hearing loss**
- `HP:0005101` (2 mentions) - the report calls it "hp "High-frequency hearing impairment"; HP calls it **High-frequency hearing impairment**
- `NCBITaxon:10090` (2 mentions) - the report calls it "ncbitaxon "Mus musculus", "Mus musculus"; NCBITaxon calls it **Mus musculus**
- `NCBITaxon:9606` (1 mention) - the report calls it "ncbitaxon "Homo sapiens"; NCBITaxon calls it **Homo sapiens**
- `GO:0003777` (1 mention) - the report calls it "go "motor activity"; GO calls it **microtubule motor activity**, and lists "axonemal motor activity" among its other names
- `GO:0000146` (3 mentions) - the report calls it "go "actin-dependent ATPase activity", "microfilament motor activity"; GO calls it **microfilament motor activity**, and lists "actin-dependent ATPase activity" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `UBERON:0001846` - called "uberon, exact "inner ear", "internal ear"
- `UBERON:0004681` - called "uberon "vestibular system", "vestibular system"
- `GO:0032421` - called "go "stereocilium bundle", "stereocilium bundle"
- `GO:0032432` - called "go "actin filament bundle", "actin filament bundle"
- `NCIT:C157820` - called "ncit "Cochlear Implantation", "Cochlear Implant"
- `NCIT:C15240` - called "ncit "Genetic Counseling", "Genetic Counseling"
- `NCIT:C15238` - called "ncit "Gene Therapy", "Gene Therapy"
- `NCBITaxon:10090` - called "ncbitaxon "Mus musculus", "Mus musculus"
- `GO:0000146` - called "go "actin-dependent ATPase activity", "microfilament motor activity"
- `CL:0000202` - called "auditory hair cell", "Cells:** auditory hair cells"

37 of 38 terms resolved to a current term; the rest could not be looked up either way.