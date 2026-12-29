---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-19T21:24:07.866975'
end_time: '2026-12-19T21:28:23.767050'
duration_seconds: 255.9
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Cataract 42
  mondo_id: MONDO:0007283
  category: Mendelian
  causal_genes: CRYBA2
  omim_id: OMIM:115900
  synonyms: cataract type 42; A cataract that has_material_basis_in heterozygous mutation
    in the CRYBA2 gene on chromosome 2q35.; CRYBA2 early-onset non-syndromic cataract;
    CTRCT42; early-onset non-syndromic cataract caused by mutation in CRYBA2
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
  web_search_requests: 4
  num_turns: 13
  total_cost_usd: 1.08611951
  session_id: 4c5d6716-1083-4505-a55c-d14a385fae2d
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 79
  retrieval_calls: 77
  assistant_text_blocks: 5
citation_count: 19
reference_validation:
  total_references: 20
  verified: 20
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 1
  quotes_valid: 0
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMC:PMC5656277
  relevance_assessed: 20
  on_topic: 17
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 38
  verified: 34
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 30
  labels_matching: 30
  not_configured: 3
  not_configured_terms:
  - EXT_ID:38909969
  - PUB_YEAR:2011
  - OMIM:115900
  obsolescence_unchecked: 1
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Cataract 42
- **MONDO ID:** MONDO:0007283 (if available)
- **Causal gene(s):** CRYBA2
- **OMIM:** OMIM:115900
- **Synonyms:** cataract type 42; A cataract that has_material_basis_in heterozygous mutation in the CRYBA2 gene on chromosome 2q35.; CRYBA2 early-onset non-syndromic cataract; CTRCT42; early-onset non-syndromic cataract caused by mutation in CRYBA2
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Cataract 42** covering all of the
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

Gathering sources on CRYBA2 / cataract 42. Next I'll pull the key paper abstracts and check the ontology IDs.

Running the coordinator's follow-up requests now: the six NCIT queries without `exact=true`, the CRYBA2 lookups, the UniProt query, and the HP queries.

Results for the coordinator's follow-up requests are below. The NCBI gene page and the UniProt REST query did not return data, and the HGNC lookup gave only the ID and name. Chromosome location, UniProt accession, aliases, and mouse ortholog remain unknown.

**(a) NCIT, queried without exact=true**
- ncit: "Cataract Extraction" -> no hit (numFound 0)
- ncit: "Intraocular Lens Implantation" -> NCIT:C49999 (Intraocular Lens Implant Device). This is the top of 4 hits, and the label is not an exact match to the query. The exact synonym "Intraocular Lens Implant" is on that term.
- ncit: "Phacoemulsification" -> no hit (numFound 0)
- ncit: "Cataract Surgery" -> NCIT:C157809 (Cataract Surgery). Exact label match; 5 hits in total.
- ncit: "Prenatal Genetic Testing" -> NCIT:C92721 (Pregnancy Related Screening Test). The only hit. It carries the exact synonym "Prenatal Testing", not "Prenatal Genetic Testing".
- ncit: "Whole Exome Sequencing" -> NCIT:C101295 (Whole Exome Sequencing). Exact label match; 7 hits in total.

**(b) CRYBA2**
- OLS hgnc search for "CRYBA2" -> hgnc:2395 (CRYBA2). The description is "crystallin beta A2", and the related synonym is "crystallin, beta A2". This gives the HGNC ID (2395) only. Location, Ensembl ID, UniProt, and the full alias and previous-name lists were not returned.
- https://www.ncbi.nlm.nih.gov/gene/1412 returned a reCAPTCHA interstitial page ("Checking your browser"), not gene data. I did not retry it because the page is a bot check.
- https://rest.uniprot.org/uniprotkb/search?query=gene:CRYBA2+AND+organism_id:9606&fields=accession,protein_name,length,cc_function,cc_subunit&format=tsv failed with "proxy refused the connection". A retry would fail the same way, so I did not retry it.
- Mouse ortholog: not obtained from any source.

**(c) HP and GO**
- hp: "Myopia" -> HP:0000545 (Myopia)
- hp: "Ectopia pupillae" -> HP:0009918 (Ectopia pupillae). Exact synonyms include "Corectopia" and "Displaced pupil".
- hp: "Corectopia" -> HP:0009918 (Ectopia pupillae). The query matched an exact synonym.
- go: "protein homodimerization activity" was skipped, as the coordinator said.

Pages read (all under https://www.ebi.ac.uk/ols4/api/search): NCIT queries with and without exact=true, the hgnc search for CRYBA2, and the HP queries for Myopia, Ectopia pupillae, and Corectopia. Also https://www.ncbi.nlm.nih.gov/gene/1412, which returned only the interstitial page.

**Summary:** Two new Cryba2 mouse/human results matter most. Puk et al. 2011 (PMID 21212184) is the Cryba2 mouse paper. CRYBA2 has a "Limited" ClinGen classification (PMID 42091610). The 38909969 variant is a different residue from Y153H. The knockout query's tail was only partly read, so I cannot rule out other Cryba2 mouse models.

**Items 1-6: Europe PMC core records (EXT_ID query)**

Source: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:38909969%20OR%20EXT_ID:42091610%20OR%20EXT_ID:42370641%20OR%20EXT_ID:40206405%20OR%20EXT_ID:41868570%20OR%20EXT_ID:33243271&format=json&resultType=core

- **PMID 38909969.** Liu Y, Ye Z, Yu H, Zhang Y, Li Z. "A novel base substitution mutation of the CRYBA2 gene is associated with autosomal dominant congenital cataract." Gene, 2024, vol 927, 148726. DOI 10.1016/j.gene.2024.148726. Full text is closed.
  - Variant: cDNA c.223T>C, protein p.Tyr75His (the abstract says "a new missense mutation in CRYBA2 (c.223T>C: p.Tyr75His)"). This is a different residue from the Y153H variant in the Kong 2023 paper.
  - Family origin: "In a Chinese family". Family members studied were the mother and two sons. Whole-exome sequencing was used.
  - Phenotype: "autosomal dominant congenital bilateral cataract". The abstract gives no morphology.
  - Functional work: none reported in the abstract.
  - Classification: "determined to be a variant of unknown clinical significance" (ACMG guidelines).
- **PMID 42091610.** Ing A, Weisman AG, et al. "Evaluating gene-disease relationship strength in crystallin genes in association with pediatric cataracts." Ophthalmic Genet, 2026, 47(6):554-559. Full text is closed.
  - ClinGen classification for CRYBA2: the abstract says "four genes have Limited support (CRYBA2, CRYBA4, CRYBB3 and CRYGB)". CRYBA2 is therefore classified Limited. The abstract lists five genes whose score rose with experimental evidence, and CRYBA2 is not among them, so it stayed Limited.
  - Method: ClinGen gene-curation protocols for 13 crystallin genes.
- **PMID 42370641.** Ma M, Zhang X, et al. "Human Crystallin Variation and Cataract." Invest Ophthalmol Vis Sci, 2026, 67(6):55. Review, open access. The abstract is general. Quote: "Cataract is a leading cause of reversible childhood blindness worldwide". It does not mention CRYBA2 specifically.
- **PMID 40206405.** Rossen JL, Williams AL, Bohnsack BL. "Zebrafish as a model for crystallin-associated congenital cataracts in humans." Front Cell Dev Biol, 2025, 13:1552988. Review, open access. Quote: "Isolated congenital cataracts are most commonly associated with pathogenic variants in one of the Crystallin genes." CRYBA2 is not named in the abstract.
- **PMID 41868570.** Rossen JL, Drackley A, et al. "Candidate Genes for Non-Syndromic Pediatric Cataracts." Clin Ophthalmol, 2026, 20:555904. Review, open access. Quote: "comprehensive list of the 81 candidate genes potentially associated with non-syndromic pediatric cataracts". The abstract gives no CRYBA2 classification and says ClinGen grading is future work.
- **PMID 33243271.** Berry V, Ionides A, et al. "The genetic landscape of crystallins in congenital cataract." Orphanet J Rare Dis, 2020, 15:333. Open access. Quote: "We have identified 10 different heterozygous crystallin variants." CRYBA2 is not among the reported variants.

**Puk et al. 2011 Cryba2 mouse paper**

Source: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=AUTH:%22Puk%20O%22%20AND%20Cryba2&format=json&resultType=core

- **PMID 21212184.** Puk O, Ahmad N, Wagner S, Hrabé de Angelis M, Graw J. "First mutation in the βA2-crystallin encoding gene is associated with small lenses and age-related cataracts." Invest Ophthalmol Vis Sci, 2011, 52(5):2571-2576. Not open access in Europe PMC.
  - Allele: the abstract does not give an allele symbol. It describes an ENU-induced mutant from a mutagenesis screen. "a T→C exchange at cDNA position 139 led to a p.S47P amino-acid alteration".
  - Phenotype: "a clear, but significantly smaller lens" and "the lenses of homozygous mutants were completely opaque" (at 25 weeks). Heterozygotes develop "a subcapsular cortical cataract" at 25 weeks.
  - Conclusion: "the human CRYBA2 gene should be considered as a strong candidate gene for age-related cataracts".
- Not the Cryba2 paper: PMID 21617753 (Puk et al., Mol Vis 2011) describes the Lim2 C51R mutant mouse, not Cryba2.

**Cryba2 AND mouse AND PUB_YEAR:2011**

Source: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=Cryba2%20AND%20mouse%20AND%20PUB_YEAR:2011&format=json&resultType=core

The hit count is 9. The verbatim part of the page includes PMID 21212184 (the Puk paper above). The model summary of the rest of the page says "No results match". That summary contradicts the verbatim record, so I do not rely on it. Its other PMIDs (22553694, 21249158, 21921991) appear only in that summary and I could not verify them.

**Cryba2 AND (knockout OR mouse)**

Source: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=Cryba2%20AND%20(knockout%20OR%20mouse)&format=json&resultType=core

- The hit count is 245. I read the verbatim text up to about character 39,856 of 215,855, and the model summary covers the rest. The final 75,999 characters were not read. Offset 139856 would read more.
- In the verbatim part, the records that mention Cryba2 are reviews or non-mouse studies, not mouse alleles. These are PMIDs 41868570, 40005930, 42370641, 42194952 (a rodent transcriptome study, not a Cryba2 model), and 40206405.
- The model summary of the unread part reported no Cryba2 knockout, mutant, or allele. It also lists PMIDs such as 40763210 and 39080045, which I could not verify, and a partial record it could not identify.
- Conclusion: the only Cryba2 mouse allele I could confirm is the Puk 2011 paper. I cannot rule out others in the unread part of this 245-hit result.

**Note on the earlier task:** the Springer full text (item 1 of the original request) remains unread because the proxy refused it. The Europe PMC data above are the only source for that paper.

# Cataract 42 (CTRCT42; MONDO:0007283), caused by CRYBA2: research report

**Interpretation and scope.** This report covers MONDO:0007283 (cataract 42), OMIM 115900, the autosomal dominant cataract caused by heterozygous variants in **CRYBA2** (HGNC:2395; crystallin beta A2). It is not about other "cataract NN" entries.

**Retrieval limits:**
- PubMed, NCBI Gene, UniProt, HGNC REST, OMIM and the Springer full text could not be opened directly; they returned bot checks or the proxy refused them. Abstracts and metadata came from Europe PMC, PMC full text (PMC3683360) and search snippets.
- Orphanet, ICD-10/11 and MeSH codes were not retrieved. They are marked "not retrieved" below rather than filled in from memory.
- Ontology IDs were checked against EBI OLS4.
- Exact quotes are short fragments returned by the fetch tool.

---

## 1. Disease information

**Overview.** Cataract 42 is a non-syndromic, early-onset lens opacity. Its material basis is heterozygous mutation in CRYBA2 on chromosome 2q35. The MONDO/NORD definition reads: *"A cataract that has_material_basis_in heterozygous mutation in the CRYBA2 gene on chromosome 2q35"* ([NORD/Mondo page](https://rarediseases.org/mondo-disease/cataract-42/)).

The gene–disease link was first made by whole-exome sequencing of dominant cataract families (Reis et al., Hum Genet 2013; PMID 23508780; [PMC3683360](https://pmc.ncbi.nlm.nih.gov/articles/PMC3683360/)).

**Identifiers**

| Resource | ID | Note |
|---|---|---|
| MONDO | MONDO:0007283 (cataract 42) | Verified in OLS |
| Parent MONDO terms | MONDO:0011060 (early-onset non-syndromic cataract); MONDO:0005129 (cataract) | Verified in OLS |
| OMIM, phenotype | 115900 | [MGI OMIM:115900](https://www.informatics.jax.org/disease/OMIM:115900) |
| OMIM, gene | 600836 (CRYBA2) | Locus table in [PMC5656277](https://pmc.ncbi.nlm.nih.gov/articles/PMC5656277) |
| HGNC | HGNC:2395 (CRYBA2) | OLS hgnc |
| NCBI Gene | 1412 (human); 12958 (mouse Cryba2) | [NCBI Gene 1412](https://www.ncbi.nlm.nih.gov/gene/1412); [Sigma gene page](https://www.sigmaaldrich.com/AR/en/genes/cryba2) |
| Orphanet / ICD-10 / ICD-11 / MeSH | Not retrieved | — |

**Synonyms:** cataract type 42; CTRCT42; CRYBA2 early-onset non-syndromic cataract; early-onset non-syndromic cataract caused by mutation in CRYBA2.

**Cytoband.** The MONDO definition says 2q35. One review's locus table lists "CTRCT42 | 2q34 | AD | CRYBA2 | 115900 | 600836" ([PMC5656277](https://pmc.ncbi.nlm.nih.gov/articles/PMC5656277)). The sources disagree on the band.

**Source of the data.** Everything here comes from aggregated disease-level resources and a small number of published family reports. No EHR-level data was found.

## 2. Etiology

**Primary cause:** monogenic.
- The cause is germline heterozygous missense variants in CRYBA2, which encodes βA2-crystallin, a structural βγ-crystallin of the lens.
- **Founding report:** p.(Val50Met) cosegregated with disease in a four-generation pedigree with *"autosomal dominant congenital cataracts with incomplete penetrance"* (PMID 23508780).

**Strength of the gene–disease link: limited.**
- A 2026 ClinGen-framework curation of 13 crystallin genes found that *"four genes have Limited support (CRYBA2, CRYBA4, CRYBB3 and CRYGB)"* (Ing et al., Ophthalmic Genet 2026; PMID 42091610).
- Knowledge-base users should note this: the gene–disease evidence base is thin.

**Genetic risk factors (reported variants)**
- c.148G>A p.(Val50Met), NM_057093.1 — Hispanic family from Uruguay (PMID 23508780).
- c.457T>C p.(Tyr153His), NM_057093 — Chinese family with presenile cataract (Kong et al., Mol Genet Genomics 2023; PMID 37438446).
- c.223T>C p.(Tyr75His) — Chinese family; the authors classed it as a VUS under ACMG (Liu et al., Gene 2024; PMID 38909969).
- c.446+1G>A splice variant — found in a congenital cataract family but **excluded** as causal; the cause there was EPHA2 c.2925dupC (Reis et al., Mol Vis 2014; PMID 24940039).

**Negative evidence.** In a Kuwaiti dominant congenital cataract family linked to 2q34–36.1, CRYBA2 showed no sequence change; the cause was in CRYGB (AlFadhli et al., Mol Vis 2012; PMID 23288985).

**Environmental risk factors, protective factors and gene–environment interactions.** No CRYBA2-specific data were found. The mouse Cryba2 S47P model shows age-related opacification (PMID 21212184). This suggests ageing may unmask the defect, but that is inferred and not shown in humans.

## 3. Phenotypes

| Phenotype | HPO | Onset | Frequency / notes | Source |
|---|---|---|---|---|
| Congenital/developmental cataract, bilateral, "multifocal" in the proband | HP:0000519 (Developmental cataract) | Congenital | Most carriers in the V50M family; "congenital in all cases except" two | PMID 23508780 |
| Juvenile cataract | HP:0001118 (Juvenile cataract) | Childhood | 1 individual, diagnosed at age 9 | PMID 23508780 |
| Presenile cataract | HP:0007819 (Presenile cataracts) | 24–30 years | 5/5 affected in the Y153H family; one V50M carrier diagnosed at 34 | PMID 37438446; PMID 23508780 |
| Glaucoma | HP:0000501 (Glaucoma) | Variable | "Some" affected members; it is unclear whether this is primary or after surgery | PMID 23508780 |
| Myopia | HP:0000545 (Myopia) | Variable | Some affected members | PMID 23508780 |
| Eccentric pupil | HP:0009918 (Ectopia pupillae) | Congenital | Proband only | PMID 23508780 |
| Incomplete penetrance | HP:0003829 (Typified by incomplete penetrance) | — | Three obligate carriers in the V50M family | PMID 23508780 |
| Autosomal dominant inheritance | HP:0000006 (Autosomal dominant inheritance) | — | — | PMIDs 23508780, 37438446, 38909969 |

**Morphology.** Cataract morphology (nuclear, lamellar or cortical) is not described in the abstracts retrieved.

**Expected secondary features of untreated congenital cataract (not CRYBA2-specific).** No source documents these in CRYBA2 patients. Suggested terms only: HP:0007663 (Reduced visual acuity), HP:0000646 (Amblyopia), HP:0000639 (Nystagmus), HP:0000486 (Strabismus).

**Quality of life.** No CRYBA2-specific QoL data (EQ-5D, SF-36) were found.

## 4. Genetic and molecular information

**Gene.**
- CRYBA2, HGNC:2395, NCBI Gene 1412, OMIM 600836.
- It is a member of the βγ-crystallin superfamily. Crystallins are described as functioning *"to maintain the transparency and refractive index of the lens"* ([NCBI Gene 1412](https://www.ncbi.nlm.nih.gov/gene/1412)).
- UniProt accession not retrieved.

**Variants**

| Variant | Type | ACMG/ClinVar | Population frequency | Evidence |
|---|---|---|---|---|
| c.148G>A p.(Val50Met) | Missense | Not retrieved from ClinVar | 0 in ~13,000 EVS chromosomes (0/12,948) | Cosegregation over 4 generations; valine conserved in all βγ-crystallins; PolyPhen/SIFT damaging (PMID 23508780) |
| c.457T>C p.(Tyr153His) | Missense | Not stated | Not retrieved | Cosegregation; conserved residue; molecular dynamics predicts destabilization (PMID 37438446) |
| c.223T>C p.(Tyr75His) | Missense | VUS (authors' ACMG call) | Not retrieved | Mother and two sons (PMID 38909969) |
| c.446+1G>A | Splice donor | Excluded as cause | — | PMID 24940039 |

**Other features:**
- All reported variants are germline; no somatic data.
- **Functional consequence:** a destabilized βA2-crystallin was proposed from molecular dynamics only. In the abstract, *"the p.Y153H mutant disrupted hydrogen bond formation between Y153 and R193,"* leading to *"destabilization of the βA2-crystallin"* (PMID 37438446). Whether the effect is dominant-negative or gain-of-function (aggregation) has not been shown experimentally.
- **Modifier genes, epigenetics and chromosomal abnormalities:** none reported.

## 5. Environmental information

No toxin, lifestyle or infectious factors have been described specifically for CTRCT42. There is no infectious cause, so infectious agents are not applicable.

## 6. Mechanism and pathophysiology

**Causal chain** (steps 3–5 are inferred, except where stated):

1. A heterozygous germline CRYBA2 missense variant (e.g., V50M, Y153H) changes a conserved residue in a Greek-key domain of βA2-crystallin (PMIDs 23508780, 37438446).
2. This **leads to** reduced structural stability of βA2-crystallin. For Y153H, simulation shows loss of the Y153–R193 hydrogen bond in the fourth Greek-key motif (PMID 37438446; computational only).
3. Destabilized protein **is expected to result in** unfolding or aggregation. It may also disrupt the β-crystallin oligomer, since β-crystallins form hetero-oligomers. This is inferred by analogy with other β-crystallins (e.g., the CRYBB1 S129R work in [PMC3087119](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3087119/)) and has not been shown for CRYBA2.
4. Aggregates in long-lived, organelle-free lens fiber cells **lead to** light scattering and loss of transparency, i.e., cataract (inferred).
5. **The mechanism branches on timing:**
   - **5a.** Where expression begins early in development, opacity is congenital. Zebrafish cryba2a and cryba2b are expressed in the posterior lens mass at 22 hpf and robustly in developing lens fiber cells at 48 hpf (PMID 23508780).
   - **5b.** Where destabilization is milder, opacity builds up with age, giving juvenile, presenile or age-related cataract. This is supported by the Y153H family (onset 24–30 years) and by the mouse S47P model: heterozygotes develop subcapsular cortical cataract at 25 weeks; homozygotes have small lenses that become completely opaque (PMID 21212184).
6. In an infant, cataract **results in** visual deprivation and, by inference, amblyopia or nystagmus. Glaucoma and myopia were also seen in some carriers (PMID 23508780).

**Ontology terms (OLS-verified):**
- GO:0005212 (structural constituent of eye lens)
- GO:0002088 (lens development in camera-type eye)
- GO:0043010 (camera-type eye development)
- GO:0007601 (visual perception)
- GO:0005737 (cytoplasm)
- CL:0011004 (lens fiber cell); CL:0002224 (lens epithelial cell). Human CRYBA2 expression in adult lens epithelium and fiber cells is cited in PMID 23508780 (Hawse 2005).

**Pathway context.** No canonical signalling pathway is implicated. The defect is in a structural protein, with no metabolic or immune component known.

**Omics, single-cell and CRISPR-screen data:** none found for CRYBA2.

## 7. Anatomical structures

- **Primary organ:** UBERON:0000965 (lens of camera-type eye), within UBERON:0000970 (eye).
- **Tissue:** UBERON:0002444 (lens fiber).
- **Location within the lens:**
  - Mouse heterozygotes: subcapsular cortical, UBERON:0000389 (lens cortex) (PMID 21212184).
  - UBERON:0000390 (lens nucleus) is relevant for congenital opacities, but human morphology is unreported.
- **Lateralization:** bilateral (PMIDs 23508780, 38909969).
- **Secondary involvement:** glaucoma, myopia and an eccentric pupil in some individuals (PMID 23508780).
- **Body system:** visual system only; no systemic involvement.

## 8. Temporal development

- **Onset:** ranges from congenital (most V50M carriers) to juvenile (age 9) to presenile (24–34 years) (PMIDs 23508780, 37438446).
- **Pattern:** insidious and chronic.
- **Progression:** the mouse model shows progressive, age-related opacification (PMID 21212184). Human natural-history data are not available.
- **Remission:** none; treatment is surgical.
- **Critical period (general paediatric principle, not CRYBA2-specific):** early infancy matters for preventing deprivation amblyopia. No CRYBA2 source was retrieved for this.

## 9. Inheritance and population

- **Inheritance:** autosomal dominant (HP:0000006).
- **Penetrance:** incomplete (PMID 23508780).
- **Expressivity:** variable, both in onset age and in associated features.
- **Anticipation, mosaicism, founder effects:** not reported.
- **Prevalence:** not established. Only about three families with plausibly causal variants are published, and one more variant was excluded.
- **Reported populations:** Hispanic/Uruguayan (PMID 23508780) and Chinese (PMIDs 37438446, 38909969).
- **Contribution to cataract overall:** in the 2013 exome study of 23 dominant cataract families, fewer than half had causes in known genes, and CRYBA2 explained one family (PMID 23508780).
- **Sex ratio:** no bias described.

## 10. Diagnostics

**Clinical diagnosis.** Slit-lamp examination documents lens opacity and its morphology. There are no biochemical biomarkers.

**Genetic testing:**
- Multigene congenital cataract panels or exome sequencing are the routes used. All human reports used WES, NCIT:C101295 (Whole Exome Sequencing) (PMIDs 23508780, 37438446, 38909969).
- CRYBA2 is included on paediatric cataract panels ([PMC5656277](https://pmc.ncbi.nlm.nih.gov/articles/PMC5656277)).
- Because ClinGen support is only "Limited" (PMID 42091610), CRYBA2 variants should be interpreted cautiously. Segregation data are important. Example: the Y75H variant remained a VUS (PMID 38909969).
- CMA, karyotype, FISH, mtDNA and repeat-expansion testing are not relevant.

**Differential diagnosis:**
- Other crystallin-gene cataracts: CRYBB3, CRYGB, CRYBA4 and others.
- EPHA2-related cataract (PMID 24940039).
- Syndromic cataract, for example Sengers syndrome (AGK) misdiagnosed as isolated cataract (PMID 41695748, title only).

**Screening:** no newborn genetic screening exists. Cascade eye examination of relatives is a reasonable approach (general principle).

## 11. Outcome and prognosis

- Life expectancy is not affected; this is a non-syndromic eye disease.
- Morbidity comes from visual impairment: amblyopia if a congenital cataract is not treated, plus glaucoma and myopia in some carriers (PMID 23508780).
- No CRYBA2-specific outcome or QoL data exist.

## 12. Treatment

- **Surgery:** cataract surgery, NCIT:C157809 (Cataract Surgery). This is the only definitive treatment, with or without intraocular lens placement, NCIT:C49999 (Intraocular Lens Implant Device).
  - General paediatric surgical practice is described in, e.g., PMID 37601772 (title only retrieved).
- **Drugs, pharmacogenomics, gene/RNA/cell therapies and clinical trials:** none specific to CRYBA2; no NCT trials found.
- **Supportive care (general practice, not CRYBA2-specific):** refractive correction, amblyopia management, and glaucoma surveillance after surgery.

## 13. Prevention

- **Primary prevention:** none.
- **Genetic counseling:** NCIT:C15240 (Genetic Counseling). Each offspring of a carrier has a 50% risk of inheriting the variant. Counseling should account for incomplete penetrance and the limited gene–disease evidence.
- **Prenatal or preimplantation testing:** possible once a familial variant is confirmed, NCIT:C92721 (Pregnancy Related Screening Test).
- **Secondary prevention:** early eye examination of at-risk infants.
- **Tertiary prevention:** monitoring for glaucoma.

## 14. Other species

- **Mouse:** Mus musculus, NCBITaxon:10090; Cryba2 is NCBI Gene 12958. The ENU-induced S47P allele is described in section 15 (PMID 21212184).
- **Zebrafish:** Danio rerio, NCBITaxon:7955; orthologs cryba2a (NM_001002049.1) and cryba2b (NM_001002584.1) (PMID 23508780).
- **Naturally occurring CRYBA2 cataract in animals:** none found (OMIA not queried).

## 15. Model organisms

**Mouse Cryba2 c.139T>C p.S47P (ENU mutagenesis)** (Puk et al., IOVS 2011; PMID 21212184)
- Heterozygotes develop *"a subcapsular cortical cataract"* by 25 weeks.
- Homozygotes have *"a clear, but significantly smaller lens"* that later becomes *"completely opaque"*.
- The authors concluded *"the human CRYBA2 gene should be considered as a strong candidate gene for age-related cataracts"*.
- **Recapitulation:** captures dominant opacity and age-dependent progression. It does not reproduce the congenital onset seen in most human V50M carriers.

**Zebrafish:** expression data only (PMID 23508780). No cryba2 knockout or morphant phenotype was found. A 2025 review discusses zebrafish as a model for crystallin cataract generally (PMID 40206405).

**Not found:** cell or iPSC models, and knock-ins of the human alleles.

---

### Key references
- Reis LM et al. *Hum Genet* 2013;132:761–770. PMID 23508780 / PMC3683360 — founding CRYBA2 report, p.V50M.
- Kong Y et al. *Mol Genet Genomics* 2023;298:1237–1244. PMID 37438446 — p.Y153H, presenile cataract.
- Liu Y et al. *Gene* 2024;927:148726. PMID 38909969 — p.Y75H, VUS.
- Puk O et al. *IOVS* 2011;52:2571–2576. PMID 21212184 — mouse S47P model.
- Ing A et al. *Ophthalmic Genet* 2026;47:554–559. PMID 42091610 — ClinGen "Limited".
- Reis LM et al. *Mol Vis* 2014;20:836–842. PMID 24940039 — CRYBA2 splice variant excluded.
- AlFadhli S et al. *Mol Vis* 2012;18:2931–2936. PMID 23288985 — CRYBA2 excluded in a 2q34-linked family.

Sources: [PMC3683360](https://pmc.ncbi.nlm.nih.gov/articles/PMC3683360/), [PubMed 23508780](https://pubmed.ncbi.nlm.nih.gov/23508780/), [PubMed 37438446](https://pubmed.ncbi.nlm.nih.gov/37438446/), [Springer 10.1007/s00438-023-02052-y](https://link.springer.com/article/10.1007/s00438-023-02052-y), [PMC3533929](https://pmc.ncbi.nlm.nih.gov/articles/PMC3533929/), [PMC5656277](https://pmc.ncbi.nlm.nih.gov/articles/PMC5656277), [NCBI Gene 1412](https://www.ncbi.nlm.nih.gov/gene/1412), [MGI OMIM:115900](https://www.informatics.jax.org/disease/OMIM:115900), [NORD/Mondo cataract 42](https://rarediseases.org/mondo-disease/cataract-42/), [PMC3087119](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3087119/), [Europe PMC REST](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=CRYBA2%20AND%20cataract&format=json&pageSize=50), [EBI OLS4](https://www.ebi.ac.uk/ols4/).

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 20 |
| Resolved | 20 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 1 |
| Quoted claims found in source | 0 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 20 |
| On topic | 17 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMC:PMC5656277` *(abstract only)*: "CTRCT42 | 2q34 | AD | CRYBA2 | 115900 | 600836"
  - Text part not found as substring: 'CTRCT42 | 2q34 | AD | CRYBA2 | 115900 | 600836' (note: only abstract available for PMID:26310156, full text may contain this excerpt)

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 38 |
| Resolved | 34 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 30 |
| Terms named correctly | 30 |
| Terms named as a **different** term | 0 |

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0000006` - called "Autosomal dominant inheritance", "Inheritance:** autosomal dominant"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `EXT_ID:38909969` (2 mentions)
- `PUB_YEAR:2011` (1 mention)
- `OMIM:115900` (5 mentions)

### Terms whose obsolescence could not be checked

1 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `GO:0007601` (1 mention)

34 of 38 terms resolved to a current term; the rest could not be looked up either way.