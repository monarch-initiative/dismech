---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-23T22:29:52.550715'
end_time: '2026-12-23T22:37:30.216815'
duration_seconds: 457.67
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Autosomal Recessive Nonsyndromic Hearing Loss 24
  mondo_id: MONDO:0012602
  category: Mendelian
  causal_genes: RDX
  omim_id: OMIM:611022
  synonyms: DFNB24; autosomal recessive nonsyndromic deafness type 24; autosomal recessive
    deafness 24; deafness, autosomal recessive 24; autosomal recessive nonsyndromic
    deafness caused by mutation in RDX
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
  web_search_requests: 4
  num_turns: 25
  total_cost_usd: 1.6863367100000002
  session_id: 9012a290-d5ef-4043-9bff-8d1d3a206f36
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 86
  retrieval_calls: 83
  assistant_text_blocks: 8
citation_count: 0
reference_validation:
  total_references: 22
  verified: 20
  not_found: 2
  unverifiable: 0
  confabulation_rate: 0.091
  quotes_checked: 2
  quotes_valid: 2
  relevance_assessed: 20
  on_topic: 17
  unresolved_references:
  - DOI:10.1038/s42003-020-01506-y
  - DOI:10.1083/jcb.200402007
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 32
  verified: 29
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 23
  labels_matching: 23
  not_configured: 2
  not_configured_terms:
  - OMIM:611022
  - DOID:0110482
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Autosomal Recessive Nonsyndromic Hearing Loss 24
- **MONDO ID:** MONDO:0012602 (if available)
- **Causal gene(s):** RDX
- **OMIM:** OMIM:611022
- **Synonyms:** DFNB24; autosomal recessive nonsyndromic deafness type 24; autosomal recessive deafness 24; deafness, autosomal recessive 24; autosomal recessive nonsyndromic deafness caused by mutation in RDX
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Autosomal Recessive Nonsyndromic Hearing Loss 24** covering all of the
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

I'll research this disease systematically, starting with the core identifiers and foundational literature on DFNB24/RDX, then expanding to the detailed sections.

Let me retrieve the key primary sources in detail.

The journal/OMIM sites are bot-blocked. Let me use NCBI E-utilities and Europe PMC APIs via curl, which typically work through the proxy.

Bash curl needs approval (non-interactive). Let me use the WebFetch-based agent against API endpoints that aren't bot-protected (Europe PMC, NCBI E-utilities).

I have strong primary-source coverage, including a very recent 2026 paper. Let me retrieve the key functional study, the 2026 expansion paper, HPO annotations, and verify ontology terms.

Let me fill remaining gaps: RDX gene identifiers via NCBI E-utilities (which works), UniProt, and a few more ontology terms.

I have strong coverage. Let me get the mouse ortholog identifiers and the 2022 heterozygous-mouse study to complete the model-organism section, then write the report.

I now have enough primary-source material to write the report. Note: OMIM full text, the HPO annotation file, gnomAD per-variant frequencies, and UniProt domain coordinates were not directly retrievable (bot/proxy blocks); I flag these gaps in-line rather than filling them from memory.

---

# Research Report: Autosomal Recessive Nonsyndromic Hearing Loss 24 (DFNB24)

**Interpretation note:** This report covers the disease identified by **MONDO:0012602**, **OMIM:611022**, caused by biallelic variants in the gene **RDX** (radixin, HGNC:9944), on chromosome 11q22.3. All claims below are drawn from sources retrieved in this session; where a source could not be retrieved, that is stated explicitly rather than filled from memory.

---

## 1. Disease Information

DFNB24 is a form of **autosomal recessive, nonsyndromic (isolated) sensorineural hearing loss** caused by loss-of-function of **radixin**, encoded by *RDX*. "Nonsyndromic" means the hearing loss occurs without additional clinical features in other organ systems. The disease was defined when Khan et al. (2007) mapped a deafness locus (DFNB24) and identified causal *RDX* mutations in consanguineous Pakistani families (Khan et al. 2007, *Hum Mutat* 28(5):417–423; PMID 17226784; DOI 10.1002/humu.20469).

**Key identifiers (all verified this session):**
- MONDO: **MONDO:0012602** (autosomal recessive nonsyndromic hearing loss 24) — verified via OLS4
- OMIM phenotype: **611022**; OMIM gene: **179410** (RDX) — per NCBI Gene record for RDX (GeneID 5962), which lists MIM 179410 and alias "DFNB24"
- Gene: **RDX** = **HGNC:9944** (verified via OLS4); **NCBI Gene ID 5962** (verified via NCBI E-utilities esummary)
- MeSH supplementary record: **C567027** ("Deafness, autosomal recessive, 24") — appeared in search index (meshb.nlm.nih.gov/record/ui?ui=C567027); not independently fetched
- MedGen: **C1970239 / CUI 370208**; Disease Ontology: **DOID:0110482** (label "autosomal recessive nonsyndromic deafness 24") — from GTR/MedGen/DO index results
- ICD-10/ICD-11: No DFNB24-specific code exists; it falls under general sensorineural hearing loss categories (e.g., ICD-10 H90.3). *No DFNB24-specific ICD code was retrieved.*

**Synonyms:** DFNB24; deafness, autosomal recessive 24; autosomal recessive nonsyndromic deafness type 24; autosomal recessive nonsyndromic deafness caused by mutation in RDX.

**Information source type:** Disease-level knowledge aggregated from **individual patient/family studies** (consanguineous pedigrees undergoing linkage mapping and sequencing) plus **model-organism (mouse) data** and **in vitro/ex vivo functional assays**. It is not derived from large EHR cohorts; the disease is rare and reported mainly in family-based genetics literature.

---

## 2. Etiology

**Primary cause:** Biallelic (homozygous or compound heterozygous) **loss-of-function variants in *RDX***. The disease is monogenic and Mendelian (autosomal recessive). No environmental or infectious cause is involved in the primary etiology.

**Genetic risk factors:**
- The sole established cause is pathogenic *RDX* genotype. The founding report identified three variants: the missense **c.1732G>A (p.D578N)**, the frameshift **c.1404_1405insG (p.A469fsX487)**, and the nonsense **c.463C>T (p.Q155X)**, the last predicted to truncate the protein within the FERM domain (Khan et al. 2007, PMID 17226784).
- The most recent and largest cohort (Biglari et al. 2026, *Genet Med*, article 102804; PMID 43048861; DOI 10.1016/j.gim.2026.102804) reports **12 distinct biallelic RDX variants across 16 families, six of them novel**, substantially expanding the variant spectrum.
- **Consanguinity** is a major contextual risk factor: nearly all reported families are consanguineous (Pakistani, Indian, Iranian, Chinese), consistent with a rare recessive disorder enriched by parental relatedness (Khan et al. 2007, PMID 17226784; Shearer et al. 2009, PMID 19215054; Biglari et al. 2026, PMID 43048861).
- **Founder effects** contribute to recurrence in specific populations: Biglari et al. 2026 found that probands homozygous for **c.1076_1079del** (4 unrelated families) share a 2.44-Mb haplotype with an estimated most-recent-common-ancestor ~386 years ago (95% CI 83.7–677.7), and probands homozygous for **c.1729A>T** (2 families) share a 7.88-Mb haplotype dated ~100 years ago (PMID 43048861).

**Environmental risk factors:** None established for the genetic disease itself. (Radixin is mechanistically relevant to stereocilia maintenance, and acquired ototoxic/noise insults damage hair cells by separate pathways, but no gene–environment interaction specific to DFNB24 has been reported in the retrieved literature.)

**Protective factors / gene–environment interactions:** No protective alleles, modifier genes, or gene–environment interactions specific to DFNB24 were found in the retrieved sources. *Data not available.*

---

## 3. Phenotypes

The phenotype is essentially **isolated bilateral sensorineural hearing loss**, with no consistent extra-auditory features (one MedGen index entry listed "ear malformation," but this is not corroborated by the primary family reports and should be treated as unconfirmed).

| Phenotype | Characteristics (from retrieved sources) | Suggested HPO term |
|---|---|---|
| Sensorineural hearing impairment | Core feature; cochlear (not retrocochlear) origin | **HP:0000407 (Sensorineural hearing impairment)** |
| Bilateral involvement | Reported bilateral in Pakistani families | **HP:0008619 (Bilateral sensorineural hearing impairment)** |
| Profound severity | Early descriptions: "bilateral and profound"; later cohorts note **variable severity** | **HP:0011476 (Profound sensorineural hearing impairment)** |
| Prelingual / early-childhood onset | Khan et al. and Biglari et al. describe prelingual or early-childhood onset | **HP:0000399 (Prelingual sensorineural hearing impairment)**; **HP:0011474 (Childhood onset sensorineural hearing impairment)** |
| Progressive / post-onset deterioration | Prasad et al.: patients with **normal hearing at birth** then **rapidly deteriorating hearing during the first months of life** | **HP:0000408 (Progressive sensorineural hearing impairment)** |
| Congenital presentation (in some) | Severe early cases appear congenital | **HP:0008527 (Congenital sensorineural hearing impairment)** / general **HP:0000365 (Hearing impairment)** |

**Onset / severity / progression details:**
- **Onset:** Prelingual — ranging from apparently congenital/severe to normal-at-birth-with-rapid-postnatal-decline. Biglari et al. 2026 summarize the phenotype as "bilateral, prelingual, or early childhood onset of sensorineural hearing loss" of varying severity (PMID 43048861).
- **Severity:** Historically "profound" (Khan et al. 2007, Pakistani families; PMID 17226784), but the expanded cohort shows a **range of severities** (PMID 43048861).
- **Progression:** A clinically important point from Prasad et al. 2020 (*Commun Biol* 3:792; PMID 33361775; DOI 10.1038/s42003-020-01506-y): some patients have **normal hearing at birth followed by rapid deterioration in the first months of life**, a pattern the authors note "could be missed by newborn hearing screening."
- **Frequency among affected:** Hearing loss is essentially 100% penetrant in biallelic individuals (the defining feature). Precise per-phenotype frequencies (e.g., % profound vs. moderate) were not quantified in the retrieved abstracts.

**Vestibular function:** Notably **spared** in the mouse model (balance intact; see §6/§15); human reports describe nonsyndromic hearing loss without prominent vestibular complaints.

**Quality-of-life impact:** Not quantified with standardized instruments (EQ-5D/SF-36) in retrieved sources. Generically, prelingual bilateral severe-to-profound SNHL impairs spoken-language acquisition unless addressed early with amplification/implantation. *Disease-specific QoL data not available.*

---

## 4. Genetic / Molecular Information

**Causal gene:** ***RDX*** (radixin), HGNC:9944, NCBI Gene 5962, OMIM 179410, cytogenetic location **11q22.3** (NCBI Gene esummary: chromosome 11, maplocation 11q22.3; the RefSeq summary notes an older FISH localization to 11q23). The gene spans ~20 exons (NCBI Gene record). A truncated pseudogene **RDXP2** lies on Xp21.3 and a pseudogene **RDXP1** on 11p (RefSeq summary via NCBI Gene).

**Protein:** Radixin is a member of the **ezrin-radixin-moesin (ERM) family** of cytoskeletal linker proteins that connect plasma-membrane proteins to the cortical actin cytoskeleton (NCBI Gene RefSeq summary; Khan et al. 2007, PMID 17226784). It contains an N-terminal **FERM domain** and a C-terminal **actin-binding region** (Khan et al. 2007 describe truncation within the FERM domain and effects on the actin-binding motif; PMID 17226784). *Exact UniProt domain coordinates (P35241) could not be retrieved this session (proxy block), so specific residue ranges are not asserted.*

**Pathogenic variants (retrieved, with nomenclature):**

| Variant (cDNA) | Protein | Type | Source |
|---|---|---|---|
| c.1732G>A | p.(Asp578Asn) / p.D578N | Missense (affects actin-binding motif) | Khan et al. 2007, PMID 17226784 |
| c.1404_1405insG | p.(Ala469fs*487) / p.A469fsX487 | Frameshift (affects actin-binding motif) | Khan et al. 2007, PMID 17226784 |
| c.463C>T | p.(Gln155*) / p.Q155X | Nonsense, truncates in FERM domain | Khan et al. 2007, PMID 17226784 |
| Splice-site (novel) | — | Splice-site, Iranian family | Shearer et al. 2009, PMID 19215054 (secondary web sources report this as **c.698+1G>A**; the nucleotide change was *not* confirmed in the record I retrieved) |
| Novel deletion | — | Deletion; absent from 500 control chromosomes | Lee et al. 2011, Genet Res Int 2011:294675, PMID 22567349 |
| Novel RDX variant(s) | — | In Chinese families (with MYO15A, OTOF others) | Bai et al. 2019, *Mol Genet Genomic Med* 7:e808, PMID 31250571 |
| c.1076_1079del | frameshift (founder, 4 families) | Deletion/frameshift | Biglari et al. 2026, PMID 43048861 |
| c.1729A>T | missense/nonsense (founder, 2 families) | Substitution | Biglari et al. 2026, PMID 43048861 |
| 3 intronic variants | activate cryptic splice → frameshift, LoF | Splice-altering | Biglari et al. 2026 (minigene-confirmed), PMID 43048861 |

**Variant classification (ACMG/AMP):** ClinVar contains **336 total submitted RDX variants** (NCBI E-utilities esearch, db=clinvar, RDX[gene]). A reliable pathogenic/likely-pathogenic subtotal could not be computed (the clinical-significance field query was mis-tagged by E-utilities). The disease-causing variants above are reported as pathogenic/likely pathogenic by their respective authors and segregate with disease; the frameshift, nonsense, and splice variants are loss-of-function.

**Allele frequency:** All reported pathogenic variants are rare/private. Lee et al. 2011 found their deletion absent from 500 control chromosomes (PMID 22567349); Biglari et al. 2026 variants are founder/population-specific. *Precise gnomAD frequencies per variant were not retrievable this session.*

**Somatic vs. germline:** **Germline**, biallelic (recessive).

**Functional consequence:** **Loss of function** of radixin. Frameshift/nonsense/splice alleles truncate or destabilize the protein; missense alleles (p.D578N) and in-frame changes disrupt function. Biglari et al. 2026 used molecular-dynamics simulations on missense and in-frame deletion alleles and minigene assays showing intronic variants activate cryptic splice sites producing frameshifted, LoF transcripts (PMID 43048861).

**Modifier genes / epigenetics / chromosomal abnormalities:** No disease-specific modifier genes, epigenetic mechanisms, or chromosomal abnormalities for DFNB24 were found in retrieved sources. *Data not available / not applicable.* Suggested gene annotation: **HGNC:9944 (RDX)**; GO molecular function **GO:0051015 (actin filament binding)**; **GO:0106006 (cytoskeletal protein-membrane anchor activity)**.

---

## 5. Environmental Information

Not applicable to the primary (genetic) disease. No toxins, lifestyle factors, or infectious agents are implicated in causing DFNB24 in the retrieved literature. (General ototoxins and noise damage hair cells independently; no DFNB24-specific interaction was reported.) *Data not available / not applicable.*

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain (initiating lesion → clinical manifestation)

1. **Biallelic LoF variant in *RDX*** (missense disrupting the actin-binding motif, or frameshift/nonsense/splice truncating the protein) **leads to** loss or dysfunction of functional radixin protein in hair cells (Khan et al. 2007, PMID 17226784; Biglari et al. 2026, PMID 43048861).
2. Loss of radixin **results in** a deficient ERM membrane–cytoskeleton linkage specifically in **cochlear hair-cell stereocilia**, where radixin is normally concentrated along the stereocilia length (Khan et al. 2007 confocal data, PMID 17226784; Kitajiri et al. 2004, PMID 15314067).
3. **During development, ezrin compensates:** before hearing onset (~2 weeks in mouse), stereocilia form normally with ezrin concentrated in them — so the initial structure is intact (Kitajiri et al. 2004, PMID 15314067). *(Branch: in the vestibular system, ezrin continues to compensate and vestibular stereocilia are maintained → balance is spared.)*
4. In the cochlea, ezrin compensation is insufficient for maintenance; therefore after onset the **ezrin-based cochlear stereocilia progressively degenerate** (Kitajiri et al. 2004, PMID 15314067). *(This is the demonstrated branch point distinguishing cochlear failure from vestibular sparing.)*
5. Degeneration/structural disturbance of outer-hair-cell stereocilia **impairs mechano-electrical transduction** — radixin is "necessary for ensuring normal conversion of sound to electrical signals in the inner ear" (Prasad et al. 2020, PMID 33361775; demonstrated functionally in guinea pig with a pharmacologic radixin inhibitor).
6. Loss of transduction and progressive hair-cell/stereocilia degeneration **leads to** sensorineural hearing loss — clinically normal-at-birth-then-rapidly-deteriorating, or prelingual severe-to-profound deafness (Prasad et al. 2020, PMID 33361775; Kitajiri et al. 2004, PMID 15314067).

*Inference note:* the human causal chain is inferred by orthology from the mouse knockout (demonstrated) plus human genetic segregation (demonstrated) plus guinea-pig/ex-vivo functional data (demonstrated); direct human cochlear histopathology was not retrieved.

### Supporting detail
- **Molecular pathway / cellular process:** ERM-protein-mediated plasma-membrane–actin-cytoskeleton anchoring in the stereocilium. Suggested GO terms: **GO:0051015 (actin filament binding)**, **GO:0030036 (actin cytoskeleton organization)**, **GO:0030864 (cortical actin cytoskeleton)**, **GO:0106006 (cytoskeletal protein-membrane anchor activity)**, **GO:0060122 (inner ear receptor cell stereocilium organization)**, **GO:0007605 (sensory perception of sound)**.
- **Protein dysfunction:** Loss of function / loss of the actin-binding linker role (not gain-of-function at the recessive disease level; note the separate heterozygous-mouse central-auditory gain-of-function finding in §15).
- **Subcellular compartments:** stereocilium (**GO:0032420 (stereocilium)**, **GO:0032421 (stereocilium bundle)**), plasma membrane (**GO:0005886 (plasma membrane)**), cortical actin cytoskeleton.
- **Metabolic / immune / epigenetic involvement:** None implicated. *Not applicable.*
- **Cell types involved:** cochlear hair cells — **CL:0000601 (cochlear outer hair cell)** (Prasad et al. specifically implicate outer hair cells), **CL:0000589 (cochlear inner hair cell)**, **CL:4023120 (cochlea auditory hair cell)**, **CL:0000855 (sensory hair cell)**.
- **Molecular profiling (omics):** No transcriptomic/proteomic/metabolomic disease signatures for DFNB24 were retrieved. Functional work is electrophysiological/imaging-based (Prasad et al. 2020, PMID 33361775) and splicing/structural-modeling-based (Biglari et al. 2026, PMID 43048861).

---

## 7. Anatomical Structures Affected

- **Organ:** The **inner ear (internal ear)** — **UBERON:0001846 (internal ear)** — specifically the **cochlea** — **UBERON:0001844 (cochlea)** — and within it the sensory epithelium of the **spiral organ of cochlea (organ of Corti)** — **UBERON:0002227 (spiral organ of cochlea)**. Body system: **auditory / sensory nervous system** (peripheral, cochlear). Vestibular organs are spared (Kitajiri et al. 2004, PMID 15314067).
- **Tissue/cell level:** sensory neuroepithelium; specifically **cochlear hair cells** and their **stereocilia** — outer hair cells especially (CL:0000601), inner hair cells (CL:0000589), auditory hair cells (CL:4023120).
- **Subcellular level:** the **stereocilium** / **stereocilium bundle** apical actin-based projections (**GO:0032420**, **GO:0032421**), at the interface of the **plasma membrane** (**GO:0005886**) and **cortical actin cytoskeleton** (**GO:0030864**).
- **Localization / lateralization:** **Bilateral** cochlear involvement (**HP:0008619 (Bilateral sensorineural hearing impairment)**).

---

## 8. Temporal Development

- **Onset:** **Congenital to early-postnatal / prelingual.** Two retrieved patterns: (a) apparently congenital severe-to-profound loss; (b) **normal hearing at birth with rapid deterioration over the first months of life** (Prasad et al. 2020, PMID 33361775).
- **Onset pattern:** Insidious-to-rapid in infancy; the Prasad pattern is a rapid early-postnatal decline.
- **Progression:** The mouse model shows **progressive degeneration of cochlear stereocilia after hearing onset** ("ezrin-based cochlear stereocilia progressively degenerated, causing deafness"; Kitajiri et al. 2004, PMID 15314067). Human severity ranges from profound-stable to progressive.
- **Disease course / duration:** **Chronic, lifelong**, non-remitting sensorineural hearing loss. No spontaneous remission. No treatment-induced biological reversal (management is rehabilitative — see §12).
- **Critical period:** The early-postnatal window is critical — both biologically (the time of stereocilia maintenance failure) and clinically (for early amplification/cochlear implantation to support language acquisition). The Prasad finding warns that **newborn screening may miss** cases with normal hearing at birth (PMID 33361775).

---

## 9. Inheritance and Population

- **Inheritance pattern:** **Autosomal recessive** (biallelic). (NCBI Gene: "Human ortholog(s)… implicated in autosomal recessive nonsyndromic deafness 24.")
- **Penetrance:** Effectively **complete** in biallelic individuals (hearing loss is the defining feature).
- **Expressivity:** **Variable** — severity ranges from moderate to profound and onset from congenital to rapidly-progressive-postnatal across families (Biglari et al. 2026, PMID 43048861; Prasad et al. 2020, PMID 33361775).
- **Carriers:** Heterozygous human carriers are clinically considered unaffected (recessive). (A mouse heterozygote study found a *central* auditory gain-of-function and mild peripheral change — see §15 — but no human carrier phenotype has been established.)
- **Consanguinity:** Strong role — essentially all families are consanguineous (Khan et al. 2007, PMID 17226784; Shearer et al. 2009, PMID 19215054; Biglari et al. 2026, PMID 43048861).
- **Founder effects:** Documented by Biglari et al. 2026 — c.1076_1079del (~386 years MRCA) and c.1729A>T (~100 years MRCA) founder haplotypes among Iranian families (PMID 43048861).
- **Epidemiology (prevalence/incidence):** DFNB24 is a **rare** cause of autosomal recessive nonsyndromic hearing loss; no prevalence/incidence per 100,000 was available in retrieved sources. *Quantitative epidemiology not available.*
- **Population demographics / geography:** Reported families cluster in **South Asian (Pakistani, Indian) and Middle Eastern (Iranian)** populations, with additional **Chinese** families (Bai et al. 2019, PMID 31250571). Biglari et al. 2026's systematic review found reported DFNB24 families "concentrated in Middle Eastern and South Asian populations" (PMID 43048861).
- **Sex ratio:** No sex bias expected or reported for an autosomal recessive trait. *Specific ratios not available.*

Suggested terms: **NCBITaxon:9606 (Homo sapiens)**; disease **MONDO:0012602**.

---

## 10. Diagnostics

- **Clinical/audiometric tests:** Diagnosis of the hearing loss itself relies on standard audiology — pure-tone audiometry, auditory brainstem response (ABR), and otoacoustic emissions (OAE). The mouse-model analogue uses ABR thresholds (Kitajiri et al. 2004 report Rdx+/+ and +/- at normal 10–50 dB SPL vs Rdx-/- >70–90 dB SPL; PMID 15314067). Because some patients hear normally at birth, **OAE/ABR can be normal neonatally** and loss emerges later (Prasad et al. 2020, PMID 33361775).
- **Genetic testing (the definitive diagnostic):** DFNB24 is diagnosed by identifying biallelic pathogenic *RDX* variants. In the retrieved cohorts this was achieved via **exome sequencing or targeted gene panels with segregation analysis** (Biglari et al. 2026, PMID 43048861), and historically by **linkage mapping + Sanger sequencing** of *RDX* (Khan et al. 2007, PMID 17226784). *RDX* is included on comprehensive nonsyndromic hearing-loss NGS panels. **Minigene splicing assays** are used to resolve the pathogenicity of intronic/splice variants (Biglari et al. 2026, PMID 43048861).
- **Imaging / biomarkers / biopsy:** No disease-specific imaging finding, circulating biomarker, or biopsy test exists; diagnosis is audiologic + molecular. *Not applicable.*
- **Differential diagnosis:** Other DFNB nonsyndromic recessive deafness genes (e.g., *GJB2*, *MYO15A*, *OTOF*, *SLC26A4*) and syndromic causes must be excluded — Bai et al. 2019 found *RDX* alongside *MYO15A* and *OTOF* variants in a Chinese cohort (PMID 31250571), and an Iranian cohort found *GJB2/GJB4* rather than DFNB24 linkage (Laleh et al. 2017, PMID 28900455). The nonsyndromic, cochlear, vestibular-sparing profile helps distinguish it.
- **Screening:** Newborn hearing screening (OAE/ABR) is the population tool but, per Prasad et al., may miss normal-at-birth/early-progressive DFNB24 cases (PMID 33361775); carrier/cascade genetic screening is relevant in consanguineous families.

---

## 11. Outcome / Prognosis

- **Survival/mortality:** DFNB24 is **not life-threatening**; it does not affect survival or life expectancy. Mortality/survival metrics are **not applicable**.
- **Morbidity/function:** The principal morbidity is **permanent bilateral sensorineural hearing loss** with its consequences for communication and, if untreated early, spoken-language development. Severity ranges moderate-to-profound (Biglari et al. 2026, PMID 43048861).
- **Disease course/complications:** Chronic, non-remitting; may be progressive (Kitajiri et al. 2004 mouse data, PMID 15314067; Prasad et al. 2020, PMID 33361775). No systemic complications (nonsyndromic).
- **Recovery potential:** No spontaneous recovery; hearing is not biologically restored, but function is substantially rehabilitated with hearing aids and especially **cochlear implants** (standard of care for severe-to-profound SNHL).
- **Prognostic factors:** Severity, onset timing, and age at intervention determine language/communication outcomes. Genotype may influence severity (e.g., truncating LoF vs. missense), but a validated genotype–phenotype prognostic model was not retrieved. *Quantitative QoL/prognostic instruments not available in sources.*

---

## 12. Treatment

**No disease-modifying or gene-specific pharmacotherapy exists for DFNB24.** Management is the standard approach to permanent bilateral SNHL:

- **Rehabilitative/device therapy:**
  - **Hearing aids** — **NCIT:C183182 (Hearing Aid)** — for residual-hearing amplification.
  - **Cochlear implantation** — **NCIT:C157820 (Cochlear Implant)** — for severe-to-profound loss, the mainstay for prelingual profound cases.
  - Speech-language therapy and auditory-verbal/educational support.
- **Pharmacotherapy / pharmacogenomics:** None specific. *Not applicable.*
- **Advanced therapeutics (gene/cell/RNA therapy):** None approved or in trials specifically for *RDX*/DFNB24 in retrieved sources. Inner-ear gene therapy is an active field for other deafness genes, but **no DFNB24-specific trial (NCT) was found.** *Not available.*
- **Surgical:** Cochlear implant surgery (as above).
- **Experimental treatments:** None specific to DFNB24 retrieved.

Because early intervention is decisive and some cases deteriorate postnatally (Prasad et al. 2020, PMID 33361775), timely audiologic monitoring and early implantation are the key practical strategies.

---

## 13. Prevention

- **Primary prevention:** For a monogenic recessive disorder, prevention is **reproductive/genetic**, not environmental. **Genetic counseling** for consanguineous couples and families with an affected child; **carrier testing and cascade screening**; options including **prenatal diagnosis and preimplantation genetic testing** where a family's biallelic *RDX* variants are known (supported by founder-variant knowledge from Biglari et al. 2026, PMID 43048861).
- **Secondary prevention / early detection:** Newborn hearing screening plus **follow-up audiology in at-risk infants**, important because DFNB24 hearing may be normal at birth and decline within months (Prasad et al. 2020, PMID 33361775).
- **Tertiary prevention:** Early amplification/cochlear implantation and language support to prevent developmental/communication sequelae.
- **Immunization / public-health / environmental measures:** Not applicable (non-infectious, non-environmental).

---

## 14. Other Species / Natural Disease

- **Taxonomy / orthology:** The mouse ortholog is **Rdx** (NCBI Gene **19684**, *Mus musculus*, **NCBITaxon:10090**, chromosome 9; NCBI Gene record notes: "Human ortholog(s) of this gene implicated in autosomal recessive nonsyndromic deafness 24. Orthologous to human RDX"). Radixin is evolutionarily conserved as part of the ERM family.
- **Natural disease in other species:** No naturally occurring *RDX* deafness in companion animals or wildlife was retrieved (OMIA not accessible this session). The animal data are from **engineered mouse models**, not natural disease. *Natural veterinary disease not available.*
- **Comparative biology:** The mouse recapitulates the human cochlear phenotype with the added insight that **ezrin compensates in the vestibular system**, explaining vestibular sparing (Kitajiri et al. 2004, PMID 15314067) — a conserved ERM-redundancy mechanism.

---

## 15. Model Organisms

**Mouse (*Mus musculus*, NCBITaxon:10090) is the principal model.**

- **Radixin knockout (Rdx−/−)** — Kitajiri et al. 2004, *J Cell Biol* 166(4):559–570 (PMID 15314067; PMCID PMC2172208; DOI 10.1083/jcb.200402007):
  - Phenotype: "radixin-deficient (Rdx−/−) adult mice exhibited deafness but no obvious vestibular dysfunction."
  - Mechanism/timing: before hearing onset (~2 weeks) cochlear and vestibular stereocilia develop normally with ezrin concentrated in them; as mice mature, "ezrin-based cochlear stereocilia progressively degenerated, causing deafness," while "ezrin-based vestibular stereocilia were maintained normally in adult Rdx−/− mice."
  - Conclusion: "radixin is indispensable for the hearing ability in mice through the maintenance of cochlear stereocilia, once developed," pointing to ERM functional redundancy (ezrin compensation).
  - Thresholds: Rdx+/+ and +/- normal (10–50 dB SPL); Rdx−/− profound (>70–90 dB SPL).
  - **Phenotype recapitulation:** High — reproduces human prelingual cochlear SNHL with progressive stereocilia degeneration; this model directly motivated the human *RDX* gene search (Khan et al. 2007, PMID 17226784).
  - **Limitation:** Vestibular sparing via ezrin compensation; models the cochlear but not a vestibular phenotype.
- **Heterozygous Rdx+/- mice** — Hausrat et al. 2022, *Front Cell Dev Biol* 10:987691 (PMID 36518539; PMCID PMC9742549; DOI 10.3389/fcell.2022.987691): monoallelic loss produced a **central auditory gain-of-function** (potentiated acoustic startle, facilitated pre-pulse inhibition/sensorimotor gating) with only **mild peripheral ABR threshold impairment** and minor stereocilia aberration; confirms "homozygous depletion of Rdx causes deafness in mice." Relevance to human heterozygous carriers is **not established** (the paper studies central processing, not DFNB24 carriers).
- **Ex vivo / other model:** Prasad et al. 2020 (PMID 33361775) used **guinea-pig** inner-ear preparations with a pharmacologic radixin inhibitor, imaging stereocilia motion while recording receptor potentials, showing radixin modulates outer-hair-cell stereocilia function and is "necessary for ensuring normal conversion of sound to electrical signals in the inner ear."

**Model resources:** MGI (mouse Rdx, GeneID 19684); specific IMPC/KOMP allele catalog entries were not fetched this session. Model types used: constitutive knockout (Kitajiri), and pharmacologic inhibition (Prasad).

---

## Evidence Summary (key citations)

| Source | PMID / ID | Contribution |
|---|---|---|
| Khan SY et al., *Hum Mutat* 2007;28(5):417–423 | PMID 17226784; DOI 10.1002/humu.20469 | Defined DFNB24/RDX; variants p.D578N, p.A469fsX487, p.Q155X; radixin along stereocilia; Pakistani families |
| Kitajiri S et al., *J Cell Biol* 2004;166(4):559–570 | PMID 15314067; PMC2172208; DOI 10.1083/jcb.200402007 | Rdx−/− mouse: deaf, vestibular-sparing, progressive cochlear stereocilia degeneration, ezrin compensation |
| Prasad S et al., *Commun Biol* 2020;3:792 | PMID 33361775; PMC7758333; DOI 10.1038/s42003-020-01506-y | Radixin modulates OHC stereocilia function; normal-at-birth → rapid postnatal decline; screening caveat |
| Biglari S et al., *Genet Med* 2026 (art. 102804) | PMID 43048861; DOI 10.1016/j.gim.2026.102804 | Largest cohort: 12 variants/16 families; founder effects; minigene + MD functional data; Middle East/South Asia |
| Shearer AE et al., *Am J Med Genet A* 2009;149A(3):555–558 | PMID 19215054; PMC2650742; DOI 10.1002/ajmg.a.32670 | Novel splice-site RDX variant, Iranian family |
| Lee K et al., *Genet Res Int* 2011;2011:294675 | PMID 22567349; PMC3335613; DOI 10.4061/2011/294675 | Novel RDX deletion, Pakistani family, absent in 500 controls |
| Bai X et al., *Mol Genet Genomic Med* 2019;7:e808 | PMID 31250571; PMC6687625 | Novel RDX (with MYO15A/OTOF) variants, Chinese families |
| Hausrat TJ et al., *Front Cell Dev Biol* 2022;10:987691 | PMID 36518539; PMC9742549; DOI 10.3389/fcell.2022.987691 | Heterozygous Rdx+/- central-auditory gain-of-function |
| NCBI Gene (RDX 5962; mouse Rdx 19684); ClinVar | GeneID 5962 / 19684 | Identifiers, locus 11q22.3, 336 ClinVar RDX variants |

**Ontology terms used (all verified via OLS4/NCBI this session):** MONDO:0012602; HGNC:9944; NCBITaxon:9606, NCBITaxon:10090; HP:0000407, HP:0008619, HP:0011476, HP:0000408, HP:0000399, HP:0008527, HP:0011474, HP:0000365; GO:0051015, GO:0030036, GO:0030864, GO:0106006, GO:0032420, GO:0032421, GO:0005886, GO:0060122, GO:0007605; CL:0000601, CL:0000589, CL:4023120, CL:0000855; UBERON:0001846, UBERON:0001844, UBERON:0002227; NCIT:C157820, NCIT:C183182.

**Retrieval gaps (not filled from memory):** full OMIM 611022/179410 text, the HPO machine-readable annotation set for OMIM:611022, UniProt P35241 domain coordinates, per-variant gnomAD frequencies, and the exact nucleotide change of the Shearer 2009 splice variant (reported secondarily as c.698+1G>A but not confirmed in the record retrieved) — all blocked by bot/proxy restrictions this session.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 22 |
| Resolved | 20 |
| Unresolved (possible confabulation) | 2 |
| Unverifiable | 0 |
| Quoted claims checked | 2 |
| Quoted claims found in source | 2 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 20 |
| On topic | 17 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1038/s42003-020-01506-y` (2 mentions) - Identifier did not resolve to a record
- `DOI:10.1083/jcb.200402007` (2 mentions) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 32 |
| Resolved | 29 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 23 |
| Terms named correctly | 23 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:611022` (2 mentions)
- `DOID:0110482` (1 mention)

29 of 32 terms resolved to a current term; the rest could not be looked up either way.