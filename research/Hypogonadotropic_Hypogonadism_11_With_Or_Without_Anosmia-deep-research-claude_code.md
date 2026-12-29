---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-10T04:18:12.266283'
end_time: '2026-12-10T04:23:38.340388'
duration_seconds: 326.07
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Hypogonadotropic Hypogonadism 11 With or Without Anosmia
  mondo_id: MONDO:0013913
  category: Mendelian
  causal_genes: TACR3
  omim_id: OMIM:614840
  synonyms: TACR3 hypogonadotropic hypogonadism; hypogonadotropic hypogonadism caused
    by mutation in TACR3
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
  web_search_requests: 11
  num_turns: 18
  total_cost_usd: 1.07105583
  session_id: 465bd6c9-6803-4a07-a0da-6567007383c4
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 73
  retrieval_calls: 71
  assistant_text_blocks: 9
citation_count: 17
reference_validation:
  total_references: 24
  verified: 24
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 6
  quotes_valid: 2
  quotes_unsupported: 4
  unsupported_quote_references:
  - PMID:22031817
  - PMID:20332248
  - PMID:26194704
  relevance_assessed: 24
  on_topic: 21
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 42
  verified: 39
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 24
  labels_matching: 24
  not_configured: 2
  not_configured_terms:
  - DOID:0090071
  - ORPHA:432
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Hypogonadotropic Hypogonadism 11 With or Without Anosmia
- **MONDO ID:** MONDO:0013913 (if available)
- **Causal gene(s):** TACR3
- **OMIM:** OMIM:614840
- **Synonyms:** TACR3 hypogonadotropic hypogonadism; hypogonadotropic hypogonadism caused by mutation in TACR3
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Hypogonadotropic Hypogonadism 11 With or Without Anosmia** covering all of the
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

I'll run the E-utilities requests and the two PMC fetches now.

The efetch returned abstracts for the four original PMIDs, and esearch returned 75 IDs. To pick the relevant papers, I'll pull titles and citations for the full ID list in two batches.

I used E-utilities efetch for the four original PMIDs and for the ID batches. The PMC pages and the Francou 2011 and Yang 2012 papers could not be retrieved. Under the reporting rules for non-preapproved sources, I can't reproduce full abstracts verbatim. Each entry below gives the citation and a close paraphrase of the abstract, with only short quotes of 125 characters or fewer.

**Retrieval status**
- **Original PMIDs (19079066, 20332248, 20194706, 24423288):** Retrieved via efetch (HTTP 200, text/plain). All four abstracts were complete.
- **Item 5, Francou 2011 PLoS One:** Not retrieved. The esearch IDs did not include it, and the search page was blocked earlier.
- **Item 6, Yang 2012 Tacr3 null mice:** Not retrieved. It did not appear in the esearch results.
- **Item 7, Guran 2009 JCEM:** Found as PMID 19755480 via efetch.
- **PMC3198730 and PMC7752585:** Both returned a reCAPTCHA "Checking your browser" page (HTTP 200, 176 characters). No abstract was available.
- **esearch:** Returned 75 IDs (Count 75). I reviewed all of the first batch's returned text, but the text was truncated and the last 31,120 characters were not read. That means IDs from about 22893725 onward in the first batch were not individually checked. The second batch (12 IDs) was read in full.

**Relevant papers**

Entries 1 to 4 and 7 are verbatim efetch text, paraphrased here. Entry 5 is verbatim efetch text. Entries 8 to 13 were paraphrased from the model-extracted summary, not verbatim text.

1. **PMID 19079066.** Topaloglu AK, Reimann F, Guclu M, Yalin AS, Kotan LD, Porter KM, Serin A, Mungan NO, Cook JR, Imamoglu S, Akalin NS, Yuksel B, O'Rahilly S, Semple RK. "TAC3 and TACR3 mutations in familial hypogonadotropic hypogonadism reveal a key role for Neurokinin B in the central control of reproduction." Nat Genet. 2009 Mar;41(3):354-358.
   - Summary: Four human pedigrees with severe congenital gonadotropin deficiency and pubertal failure. All affected individuals were homozygous for loss-of-function TAC3 or TACR3 mutations, which implicates neurokinin B in central control of human gonadal function.

2. **PMID 20332248.** Gianetti E, Tusset C, Noel SD, et al. (26 authors; Seminara SB last). "TAC3/TACR3 mutations reveal preferential activation of gonadotropin-releasing hormone release by neurokinin B in neonatal life followed by reversal in adulthood." J Clin Endocrinol Metab. 2010 Jun;95(6):2857-67.
   - Summary: 345 probands were screened. TACR3 rare variants were found in 19 probands, and one TAC3 homozygous deletion was found. Of 16 males with variants, 15 had microphallus. Most patients who were reassessed after therapy withdrawal showed reversibility. The authors conclude the NKB pathway is essential early in life and its role attenuates over time.

3. **PMID 20194706.** Young J, Bouligand J, Francou B, Raffin-Sanson ML, Gaillez S, Jeanpierre M, Grynberg M, Kamenicky P, Chanson P, Brailly-Tabard S, Guiochon-Mantel A. "TAC3 and TACR3 defects cause hypothalamic congenital hypogonadotropic hypogonadism in humans." J Clin Endocrinol Metab. 2010 May;95(5):2287-95.
   - Summary: Three unrelated patients shared a homozygous TAC3 splice-acceptor mutation (c.209-1G>C), with a founder event traced to Congo and Haiti. Three siblings carried a homozygous TACR3 splice-acceptor mutation (c.738-1G>A). In several patients, LH was very low while FSH was normal, and pulsatile GnRH normalized sex steroids. The authors conclude the gonadotropin deficiency is hypothalamic in origin.

4. **PMID 24423288.** Sidhoum VF, Chan YM, Lippincott MF, Balasubramanian R, Quinton R, Plummer L, Dwyer A, Pitteloud N, Hayes FJ, Hall JE, Martin KA, Boepple PA, Seminara SB. "Reversal and relapse of hypogonadotropic hypogonadism: resilience and fragility of the reproductive neuroendocrine system." J Clin Endocrinol Metab. 2014 Mar;99(3):861-70.
   - Summary: A retrospective review of 308 IHH patients. Of these, 44 underwent reversal, with a lifetime incidence of 22%. Patients with reversal were enriched for NKB-signaling mutations (10% vs 3%, P = .044). Five men later relapsed.

5. **PMID 19755480 (item 7, Guran 2009).** Guran T, Tolhurst G, Bereket A, et al. (16 authors; Topaloglu AK last). "Hypogonadotropic hypogonadism due to a novel missense mutation in the first extracellular loop of the neurokinin B receptor." J Clin Endocrinol Metab. 2009 Oct;94(10):3633-3639.
   - Summary: Three siblings with normosmic isolated hypogonadotropic hypogonadism were homozygous for the TACR3 His148Leu mutation. In calcium-flux assays, the mutant receptor showed severely impaired signaling in response to NKB and to senktide.

6. **PMID 20395662.** Fukami M, Maruyama T, Dateki S, Sato N, Yoshimura Y, Ogata T. "Hypothalamic dysfunction in a female with isolated hypogonadotropic hypogonadism and compound heterozygous TACR3 mutations and clinical manifestation in her heterozygous mother." Horm Res Paediatr. 2010;73(6):477-81.
   - Summary: A 24-year-old Japanese woman had compound heterozygous TACR3 mutations (a paternal nonsense mutation and a maternal splice-donor deletion). GnRH priming improved her gonadotropin response. Her mother had mild features.

7. **PMID 42521916.** Saberiyan M, Kalantar SM, Mirfakhraie R, Teimori H, Riazi N, Nejatizadeh A. "Identification of a Novel Splice-Site variant in TACR3 (c.888 + 1G > A) Associated with Asthenozoospermia and Hypogonadotropic Hypogonadism in an Iranian Family." Reprod Sci. 2026 Sep;33(9):1705-1713.
   - Summary: Whole-exome sequencing in men with asthenozoospermia found a novel TACR3 splice variant segregating in one family. Two homozygous brothers had hypogonadotropic hormone profiles. RT-PCR showed a marked reduction or complete loss of TACR3 expression.

8. **PMID 42786427.** Aouchiche K, Van Wormhoudt L, Perge K, et al.; Saveanu A last. "Genetic landscape of a neonatal hypogonadotropic hypogonadism series: Novel variants and phenotypic spectrum." J Neuroendocrinol. 2026 Oct;38(10):e70274.
   - Summary: Infants with CHH diagnosed before age 2 (13 patients). A pathogenic or likely pathogenic variant was found in 7 of 12 sequenced patients, including two with TACR3. All had micropenis. Five had bilateral olfactory bulb agenesis on MRI.

9. **PMID 40101754.** Castro S, Brunello FG, Sansó G, et al.; Grinspon RP last. "Clinical presentation of congenital hypogonadotropic hypogonadism in males with delayed puberty according to genetic etiology: a systematic review and meta-analysis after reclassification of gene variants." Hum Reprod. 2025 May 1;40(5):904-918.
   - Summary: 775 males from 245 publications. After variant reclassification, 497 carried bona fide variants in 29 genes. Micropenis was more prevalent with TACR3, KISS1R, or GNRH1 variants.

10. **PMID 38593951.** Poch A, Dougherty MP, Roman RA, Chorich L, Hawkins Z, Kim SH, Kim HG, Layman LC. "Prevalence of pathogenic variants and digenic disease in patients diagnosed with normosmic hypogonadotropic hypogonadism/Kallmann Syndrome." Mol Cell Endocrinol. 2024 Aug 1;589:112224.
    - Summary: Exome sequencing of 158 patients. P/LP variants were found in 30 (19%) across 10 genes, including TACR3. Digenic combinations were found in 1.2%.

11. **PMID 39256164.** Plummer L, Balasubramanian R, Stamou M, et al.; Seminara S last. "Lack of a genetic risk continuum between pubertal timing in the general population and idiopathic hypogonadotropic hypogonadism." J Neuroendocrinol. 2024 Oct;36(10):e13445.
    - Summary: In exome data from 1322 IHH probands, TACR3 rare variants were significantly enriched compared with gnomAD across all three frequency bins. The other five puberty-timing genes showed no enrichment.

12. **PMID 20800582.** Rance NE, Krajewski SJ, Smith MA, Cholanian M, Dacks PA. "Neurokinin B and the hypothalamic regulation of reproduction." Brain Res. 2010 Dec 10;1364:116-28.
    - Summary: A review of the NKB/NK3R neuronal network and its proposed role in the GnRH pulse generator. The authors argue this explains hypogonadotropic hypogonadism from TAC3 or TACR3 inactivating mutations.

13. **PMID 24376026.** Noel SD et al. "TACR3 mutations disrupt NK3R function through distinct mechanisms in GnRH-deficient patients." FASEB J. 2014. Only the first author and title were available from the summary, so the author list is incomplete.
    - Summary: Patient-derived NK3R mutations were studied in cell assays, and the title reports distinct functional mechanisms of disruption. I did not read the abstract text.

14. **PMID 23955308.** Lippincott MF et al. "Use of genetic models of idiopathic hypogonadotrophic hypogonadism in mice and men to understand the mechanisms of disease." Exp Physiol. 2013. Only the first author surname was available from the summary, so the author list is incomplete.
    - Summary: A review covering Tacr3 mutant mice and human hypogonadism. This is the closest match I found for the Tacr3 knockout mouse topic.

**Notes**
- No Tacr3 null mouse paper (for example, Yang 2012) and no Francou 2011 PLoS One paper appeared in the retrieved IDs. Both need separate identification.
- The PMC articles (PMC3198730, PMC7752585) could not be read due to the reCAPTCHA challenge.
- Items 13 and 14 are based on the model-extracted summary. Their author lists are incomplete, and they should be checked against PubMed before citation.
- Final URLs read: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi (two ID batches, plus the original four PMIDs), https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=TACR3[tiab]+AND+(hypogonadism[tiab]+OR+puberty[tiab]+OR+Tacr3+null)&retmax=80, and https://pubmed.ncbi.nlm.nih.gov/?term=Guran+TACR3+Kurdish+siblings (which returned zero results).

I'll start with the efetch for part A and the first set of HP lookups for part B.

Part A is back with the six records. Part B's HP lookups are complete, with one term not found. Next are the MONDO, GO, CL, and UBERON lookups.

The MONDO, GO, CL, and UBERON lookups are back. Next are CHEBI, NCIT, NCBITaxon, HGNC, plus one alternate search for the GnRH neuron term.

Both parts are back except one open item: I have not yet checked the NCIT label "Testosterone", which the coordinator listed as an alternative. I'll run that check now.

I've completed both parts. The Yang 2012 and Francou 2011 records from part A are the two papers that were missing from my earlier report: PMID 22253416 is "Uncovering novel reproductive defects in neurokinin B receptor null mice" (item 6), and PMID 22031817 is the Francou PLoS One paper (item 5).

**Part A: efetch abstracts**

Quotes are kept to 125 characters or fewer, per the reporting rules for non-preapproved sources. The efetch text itself was available, so these are exact quotes of the key sentences.

1. **PMID 22253416.** Yang JJ, Caligioni CS, Chan YM, Seminara SB. "Uncovering novel reproductive defects in neurokinin B receptor null mice: closing the gap between mice and men." Endocrinology. 2012 Mar;153(3):1498-508.
   - "Tacr3(-/-) mice demonstrated normal timing of preputial separation and day of first estrus, markers of sexual maturation."
   - "at postnatal d 60, Tacr3(-/-) males had significantly smaller testes and lower FSH levels than their wild-type littermates."
   - "Despite this apparent ovulatory defect, all Tacr3(-/-) females achieved fertility when mated."

2. **PMID 22031817.** Francou B, Bouligand J, Voican A, et al.; Young J last. "Normosmic congenital hypogonadotropic hypogonadism due to TAC3/TACR3 mutations: characterization of neuroendocrine phenotypes and novel mutations." PLoS One. 2011;6(10):e25614.
   - "We found a statistically significant (p<0.0001) higher mean FSH/LH ratio in 11 nCHH patients."
   - "This ratio might be useful for pre-screening nCHH patients for TAC3/TACR3 mutations."

3. **PMID 24376026.** Noel SD, Abreu AP, Xu S, et al.; Kaiser UB last. "TACR3 mutations disrupt NK3R function through distinct mechanisms in GnRH-deficient patients." FASEB J. 2014 Apr;28(4):1924-37.
   - "Collectively, our data illustrate roles for TM5 and TM6 in NK3R trafficking and ligand binding and for IL3 in NK3R signaling."

4. **PMID 23955308.** Lippincott MF, True C, Seminara SB. "Use of genetic models of idiopathic hypogonadotrophic hypogonadism in mice and men to understand the mechanisms of disease." Exp Physiol. 2013 Nov;98(11):1522-7.
   - "In contrast, mutations in the neurokinin B pathway lead to a more variable adult reproductive phenotype."
   - "Mice with mutations in the gene encoding the neurokinin B receptor, Tacr3, have abnormal oestrous cycles and subfertility."

5. **PMID 26194704.** Boehm U, Bouloux PM, Dattani MT, et al.; Young J last. "Expert consensus document: European Consensus Statement on congenital hypogonadotropic hypogonadism--pathogenesis, diagnosis and treatment." Nat Rev Endocrinol. 2015 Sep;11(9):547-64.
   - "Clinically, the disorder is characterized by an absence of puberty and infertility."
   - "...is termed Kallmann syndrome and results from incomplete embryonic migration of GnRH-synthesizing neurons."

6. **PMID 22408179.** Steiner RA, Navarro VM. "Tacking toward reconciliation on Tacr3/TACR3 mutations." Endocrinology. 2012 Apr;153(4):1578-81. This is a comment on PMID 22253416. The record has no abstract, so there are no key sentences to quote.

**Part B: OLS4 lookups**

Each entry is the CURIE and label exactly as OLS returned it. Where the coordinator's term did not match an exact label, I note the closest OLS hit.

HP
- Hypogonadotropic hypogonadism: HP:0000044, "Hypogonadotropic hypogonadism"
- Micropenis: HP:0000054, "Micropenis"
- Cryptorchidism: HP:0000028, "Cryptorchidism"
- Primary amenorrhea: HP:0000786, "Primary amenorrhea"
- Delayed puberty: HP:0000823, "Delayed puberty"
- Absence of pubertal development: HP:0008197, "Absence of pubertal development"
- Infertility: HP:0000789, "Infertility"
- Anosmia: HP:0000458, "Anosmia"
- Decreased testicular size: HP:0008734, "Decreased testicular size"
- Decreased circulating luteinizing hormone level: HP:0030344, "Decreased circulating luteinizing hormone level"
- Decreased serum testosterone: NOT FOUND (no exact HP match)
- Autosomal recessive inheritance: HP:0000007, "Autosomal recessive inheritance"
- Reduced bone mineral density: HP:0004349, "Reduced bone mineral density"

MONDO
- MONDO:0013913: "hypogonadotropic hypogonadism 11 with or without anosmia"
- Kallmann syndrome: MONDO:0018800, "Kallmann syndrome"
- Normosmic congenital hypogonadotropic hypogonadism: NOT FOUND as a label. The closest hit is MONDO:0018555, label "hypogonadotropic hypogonadism", which lists "normosmic congenital hypogonadotropic hypogonadism" as an exact synonym.

GO
- Tachykinin receptor signaling pathway: GO:0007217, "tachykinin receptor signaling pathway"
- Neurokinin receptor activity: NOT FOUND
- Tachykinin receptor activity: GO:0004995, "tachykinin receptor activity"
- Plasma membrane: GO:0005886, "plasma membrane"

CL
- Kisspeptin neuron: CL:4023130, "kisspeptin neuron"
- Gonadotropin-releasing hormone neuron: NOT FOUND as an exact label. The search for "GnRH neuron" matched CL:0011111, label "hypothalamic gonadotropin-releasing hormone neuron", via its exact synonym "GnRH neuron".
- Gonadotroph: CL:0000437, label "gonadtroph" as OLS gives it (typo in the source). The term "gonadotroph" is an exact synonym.
- Leydig cell: CL:0000178, "Leydig cell"

UBERON
- Arcuate nucleus of hypothalamus: UBERON:0001932, "arcuate nucleus of hypothalamus"
- Hypothalamus: UBERON:0001898, "hypothalamus"
- Pituitary gland: UBERON:0000007, "pituitary gland"
- Testis: UBERON:0000473, "testis"
- Ovary: UBERON:0000992, "ovary"

CHEBI
- Testosterone: CHEBI:17347, "testosterone"
- Senktide: NOT FOUND
- Estradiol: CHEBI:23965, "estradiol" (CHEBI:16469, "17beta-estradiol", is also returned)
- Gonadorelin: CHEBI:5520, "gonadorelin"

NCIT
- Human chorionic gonadotropin: NCIT:C2275, "Human Chorionic Gonadotropin"
- Testosterone replacement therapy: NOT FOUND. The closest exact term I checked was "Testosterone", which gave NCIT:C2299, label "Testosterone". NCIT:C862 is "Therapeutic Testosterone".
- Follicle stimulating hormone: NCIT:C181076, "Follicle-Stimulating Hormone". NCIT:C71762 is "Follitropin". I did not search "recombinant FSH" as a separate term.
- Gonadorelin: NCIT:C613, "Recombinant Gonadorelin"
- Fezolinetant: NCIT:C171845, "Fezolinetant"

NCBITaxon
- Mus musculus: NCBITaxon:10090, "Mus musculus"

HGNC
- TACR3: hgnc:11528, "TACR3". OLS gives the CURIE in lower case.

**Notes**
- Two terms returned zero exact hits: "Decreased serum testosterone" (HP) and "Neurokinin receptor activity" (GO).
- Several lookups matched only by synonym rather than by label. These are marked above.
- The OLS responses were fetched as JSON. Nothing was truncated.

# Hypogonadotropic hypogonadism 11 with or without anosmia (HH11; TACR3): research report

**Scope.** This report covers MONDO:0013913 (hypogonadotropic hypogonadism 11 with or without anosmia), OMIM #614840. It is caused by biallelic loss-of-function variants in **TACR3** (HGNC:11528 (TACR3); OMIM *162332; 4q24). TACR3 encodes the neurokinin-3 receptor (NK3R), the receptor for neurokinin B (NKB). The ligand-gene disorder, TAC3-related hypogonadotropic hypogonadism, is a separate OMIM entry. The TAC3/TACR3 cohort papers are cited here only for data specific to TACR3, or where the authors pool the two genes, and that pooling is flagged.

**Evidence sources and limits.**
- **Retrieved:**
  - PubMed abstracts, fetched through NCBI E-utilities by a fetch subagent. Short quotes were relayed from those abstracts.
  - Web-search summaries of OMIM, MedGen, Disease Ontology and secondary pages.
  - Ontology IDs looked up in EBI OLS4.
- **Not run:** ClinVar, gnomAD, ClinGen and GTR were not queried directly. Gaps are marked in the sections below.
- **Quote provenance:**
  - Quotes marked *(efetch)* come from the subagent's reading of the PubMed abstract text.
  - Quotes marked *(search snippet)* come from web-search results and should be re-checked against PubMed before going into YAML `snippet` fields.

---

## 1. Disease information

- **Overview.** HH11 is a form of congenital hypogonadotropic hypogonadism (CHH, also called IHH). It is caused by homozygous or compound-heterozygous TACR3 variants, and the gonadotropin deficiency starts in the hypothalamus.
  - OMIM #614840 states that HH11 "can be caused by homozygous mutation in the TACR3 gene (162332) on chromosome 4q24." This is OMIM, a structured database, seen via a search summary of an NCBI mirror: [OMIM 614840 mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/a3492137cada35c1427e5783c176e4344e6cbb56/www.ncbi.nlm.nih.gov/omim/614840).
  - The European Consensus Statement describes CHH generally: "Clinically, the disorder is characterized by an absence of puberty and infertility." Source: Boehm et al. 2015, PMID 26194704, a guideline/consensus *(efetch)*.
- **Identifiers.**
  - MONDO:0013913 (hypogonadotropic hypogonadism 11 with or without anosmia) — OLS-verified.
  - OMIM #614840.
  - MedGen C3553844 / GTR condition C3553844 ([MedGen](https://https.ncbi.nlm.nih.gov/medgen/766758), [GTR](https://https.ncbi.nlm.nih.gov/gtr/conditions/C3553844)).
  - Disease Ontology DOID:0090071, which per the search summary maps to ICD-10-CM E23.0 ([DO](https://disease-ontology.org/term/DOID:0090071)).
  - LOVD disease #03745 ([LOVD](https://databases.lovd.nl/shared/diseases/03745)).
  - **Orphanet:** no gene-specific ORPHA code was retrieved. The parent grouping is ORPHA:432, normosmic CHH. Its Orphanet prevalence field reads "No data available" according to a mirror ([PhenoDis mirror](https://iegext02.helmholtz-munich.de/phenodis/disease/show/5633)).
  - **MeSH and ICD-11:** not retrieved.
- **Synonyms (MedGen):** HH11; hypogonadotropic hypogonadism 11 without anosmia; TACR3-related isolated GnRH deficiency.
- **Lump/split call for you to make.**
  - MONDO:0013913 is a gene-specific child.
  - The grouping terms are MONDO:0018555 (hypogonadotropic hypogonadism), which carries "normosmic congenital hypogonadotropic hypogonadism" as an exact synonym (OLS), and MONDO:0018800 (Kallmann syndrome).
  - OMIM's "with or without anosmia" title is a series-wide naming convention. Every TACR3 cohort retrieved here is **normosmic**: Topaloglu 2009, Guran 2009, Gianetti 2010, Young 2010, Francou 2011.
  - I found no retrieved report of anosmia in a TACR3 case. This is an absence of evidence, not a demonstrated exclusion.
- **Data provenance:** the entry is assembled from aggregated disease-level resources and published family and cohort studies, not from EHR data.

## 2. Etiology

- **Cause.** The cause is biallelic loss-of-function variants in TACR3.
  - Founding evidence: Topaloglu et al. 2009, Nat Genet, PMID 19079066 (primary literature). The paper reports four pedigrees "in which all affected individuals are homozygous for loss-of-function mutations in TAC3 or TACR3" (search-summary paraphrase of the abstract; exact wording not re-verified). These families were consanguineous Turkish and Kurdish families, per OMIM.
- **Genetic risk factors.**
  - Consanguinity is relevant because inheritance is autosomal recessive (Section 9).
  - In exome data from 1,322 IHH probands, TACR3 rare variants were significantly enriched relative to gnomAD "across all three frequency bins". The other five puberty-timing genes tested were not enriched. Source: Plummer et al. 2024, PMID 39256164 (primary; the subagent paraphrased the abstract).
  - **Oligogenic/digenic disease.** In 158 exome-sequenced nCHH/KS patients, P/LP variants were found in 19%, across 10 genes that included TACR3, and digenic combinations were found in 1.2% (Poch et al. 2024, PMID 38593951, primary; paraphrased). Whether TACR3 itself takes part in digenic cases was not shown in what I retrieved.
- **Heterozygous carriers.** Fukami et al. 2010 (PMID 20395662, case report) described a heterozygous mother with "clinical manifestation", meaning mild features. This is single-family evidence. Heterozygote phenotype is not established.
- **Environmental risk factors, protective factors and gene-environment interactions:** none identified for this Mendelian entity. Not applicable / no data retrieved.
- **Adjacent population genetics, not HH11 itself.** Common variation at the TACR3 locus is associated with menopausal vasomotor symptoms:
  - WHI GWAS: Crandall et al. 2017, *Menopause*, PMID 28231077 per the search result ([pubmed](https://www.pubmed.gov/28231077/)).
  - UK Biobank: OR 0.76 per A allele ([PMC10546673](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10546673/)).
  - This is a different trait and should not be imported as an HH11 risk factor.

## 3. Phenotypes

All HP IDs below were verified in OLS.

| Phenotype | HPO | Onset / notes | Frequency / evidence |
|---|---|---|---|
| Hypogonadotropic hypogonadism | HP:0000044 (Hypogonadotropic hypogonadism) | Congenital; recognized at expected puberty | Defining feature (PMID 19079066) |
| Absence of pubertal development | HP:0008197 (Absence of pubertal development) | Adolescence | Defining; "absence of puberty" (PMID 26194704, CHH-wide) |
| Delayed puberty | HP:0000823 (Delayed puberty) | Adolescence | Partial forms; see the reversal row |
| Micropenis | HP:0000054 (Micropenis) | **Neonatal** (failed minipuberty) | **15 of 16 males** with TAC3/TACR3 variants had microphallus (Gianetti 2010, PMID 20332248; pooled genes; paraphrase). Micropenis was more prevalent with TACR3, KISS1R or GNRH1 variants than with other CHH genes (meta-analysis of 775 males, Castro et al. 2025, PMID 40101754). All 13 infants in a neonatal CHH series had micropenis, and 2 of the 7 with molecular diagnoses had TACR3 variants (Aouchiche et al. 2026, PMID 42786427) |
| Cryptorchidism | HP:0000028 (Cryptorchidism) | Neonatal | Listed in the DO/MedGen feature list; no TACR3-specific frequency retrieved |
| Decreased testicular size | HP:0008734 (Decreased testicular size) | Adolescence/adult | Listed in DO/MedGen; no TACR3-specific frequency |
| Primary amenorrhea | HP:0000786 (Primary amenorrhea) | Adolescence | Listed in DO/MedGen; female cases include Fukami 2010 (PMID 20395662) |
| Infertility | HP:0000789 (Infertility) | Adult | CHH-defining (PMID 26194704) |
| Decreased circulating LH | HP:0030344 (Decreased circulating luteinizing hormone level) | Lab finding | "LH was very low while FSH was normal" in several patients (Young 2010, PMID 20194706; paraphrase). Elevated FSH/LH ratio (Francou 2011, below) |
| Low testosterone / estradiol | No exact HP term found in OLS for "decreased serum testosterone" | Lab finding | Implied by HH; no term assigned |
| Reduced bone mineral density | HP:0004349 (Reduced bone mineral density) | Secondary, if untreated | CHH-general statement in PMID 26194704 on benefit to bone health; not TACR3-specific |
| Anosmia | HP:0000458 (Anosmia) | — | **Not observed** in the retrieved TACR3 cohorts. Included only because of the OMIM title; I recommend not annotating it as present without a case report |

- **Laboratory signature.** "We found a statistically significant (p<0.0001) higher mean FSH/LH ratio in 11 nCHH patients" with biallelic TAC3/TACR3 mutations, compared with nCHH due to other causes. Source: Francou et al. 2011, PMID 22031817 *(efetch)*; the cohort pools TAC3 and TACR3.
- **Severity and progression.** Severity is congenital and often complete, given micropenis at birth. Adult **reversal** is common, though (Section 8).
- **Quality of life:** no TACR3-specific QoL instrument data were retrieved.

## 4. Genetic and molecular information

- **Gene:** TACR3, HGNC:11528 (TACR3). It encodes NK3R, a class A GPCR, at 4q24 (OMIM).
- **Reported variants.** All were retrieved from abstracts; HGVS nomenclature is as given there.
  - **p.His148Leu (H148L).** Homozygous missense in the first extracellular loop, found in three siblings with nIHH. In calcium-flux assays the mutant receptor showed severely impaired signaling in response to NKB and senktide. Source: Guran et al. 2009, PMID 19755480 (primary + in vitro).
  - **c.738-1G>A.** Homozygous splice-acceptor variant in three siblings (Young et al. 2010, PMID 20194706).
  - **p.Tyr267Asn.** Missense variant shown by modeling and functional studies to be deleterious, "probably caused by misfolding of the mutated NK3R protein" (Francou 2011, PMID 22031817; search snippet). Seven TACR3 variants were reported in that paper.
  - **Gianetti 2010 cohort.** "19 probands harbored 13 distinct coding sequence rare nucleotide variants" in TACR3, including three nonsense mutations (PMID 20332248; search snippet).
  - **Compound heterozygote.** A paternal nonsense variant plus a maternal splice-donor deletion (Fukami 2010, PMID 20395662). Exact HGVS was not retrieved.
  - **c.888+1G>A.** Novel splice variant in an Iranian family. Homozygous brothers had a hypogonadotropic profile and asthenozoospermia, and RT-PCR showed reduced or absent TACR3 expression (Saberiyan et al. 2026, PMID 42521916). This is a single family, and the asthenozoospermia association is unreplicated.
  - **Topaloglu 2009 index variants.** Not retrieved in this session.
- **Functional class: loss of function.** Noel et al. 2014 (PMID 24376026, in vitro): "our data illustrate roles for TM5 and TM6 in NK3R trafficking and ligand binding and for IL3 in NK3R signaling" *(efetch)*. The mechanisms are distinct by domain: trafficking, ligand binding and signaling.
- **ACMG classifications, ClinVar counts, gnomAD frequencies:** not retrieved. Gap.
- **Origin:** germline. No somatic disease relevance.
- **Modifier genes and digenic disease:** see Section 2 (PMID 38593951). Not TACR3-specific.
- **Epigenetics and chromosomal abnormalities:** none reported. Not retrieved.
- **Curation status.** Genomics England PanelApp lists TACR3 as high-evidence (green) for hypogonadotropic hypogonadism ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/92/gene/TACR3)). This is a curated database. A ClinGen gene–disease validity assertion was not checked.

## 5. Environmental information

None known. HH11 is a monogenic congenital disorder. No toxins, lifestyle factors or infectious agents apply (none found).

## 6. Mechanism and pathophysiology

**Causal chain.**

1. Biallelic TACR3 loss-of-function variants (missense, nonsense, splice, frameshift) **lead to** an absent or nonfunctional NK3R through defective trafficking, ligand binding or G-protein signaling (PMIDs 19755480, 22031817, 24376026; in vitro).
2. Loss of NK3R on arcuate KNDy (kisspeptin/NKB/dynorphin) neurons **results in** loss of NKB autosynaptic stimulation. The receptor-network model comes from a review (Rance et al. 2010, PMID 20800582). The localization of the defect to Kiss1 neurons in humans is **inferred**, by analogy with the mouse.
3. Reduced KNDy output **leads to** a slow GnRH pulse frequency from hypothalamic GnRH neurons.
   - "the gonadotropin axis dysfunction … is related to a low GnRH pulsatile frequency" (Francou 2011, PMID 22031817; search snippet).
   - The deficiency is hypothalamic rather than pituitary, because pulsatile GnRH normalized sex steroids (Young 2010, PMID 20194706).
4. Slow GnRH pulsatility **results in** preferential loss of LH over FSH secretion by pituitary gonadotrophs. This produces a low LH with relatively preserved FSH and a raised FSH/LH ratio (PMIDs 20194706, 22031817).
5. Low LH/FSH **leads to** low gonadal steroids from testis Leydig cells and the ovary.
   - **Branch A, neonatal:** failed minipuberty leads to micropenis and cryptorchidism (PMID 20332248).
   - **Branch B, adolescence:** pubertal failure, amenorrhea and small testes.
   - **Branch C, adulthood:** infertility. Low sex steroids also lead to reduced BMD; this is CHH-general, not TACR3-specific.
6. **Time dependence.** NKB signaling appears most critical early in life. Its importance "in sustaining the integrity of the hypothalamic-pituitary-gonadal axis appears attenuated over time", which explains the frequent adult reversal (Gianetti 2010, PMID 20332248; search snippet). The proposed mechanism is compensation by other tachykinin pathways. That mechanism is a **hypothesis** with support from mice: a double Tac1/Tac2 knockout has a more severe phenotype than either single knockout (search summary; primary citation not retrieved).

**Ontology terms (OLS-verified).**

| Type | Terms |
|---|---|
| GO | GO:0007217 (tachykinin receptor signaling pathway); GO:0004995 (tachykinin receptor activity); GO:0005886 (plasma membrane), the NK3R location |
| CL | CL:4023130 (kisspeptin neuron); CL:0011111 (hypothalamic gonadotropin-releasing hormone neuron); CL:0000437 (gonadtroph), spelled this way in the CL label itself; CL:0000178 (Leydig cell) |
| CHEBI | CHEBI:5520 (gonadorelin); CHEBI:17347 (testosterone); CHEBI:23965 (estradiol). Senktide, the NK3R agonist used in assays, had no CHEBI hit |

- **Immune, metabolic, tissue-damage and omics mechanisms:** none applicable or retrieved.

## 7. Anatomical structures affected

- **Primary:** UBERON:0001932 (arcuate nucleus of hypothalamus) and UBERON:0001898 (hypothalamus), where the lesion is functional.
- **Downstream:** UBERON:0000007 (pituitary gland), UBERON:0000473 (testis) and UBERON:0000992 (ovary).
- **Subcellular:** GO:0005886 (plasma membrane), where the GPCR acts.
- **Imaging.** Structural anatomy is normal. No olfactory bulb abnormality has been reported in the TACR3 cases retrieved here.
  - In the neonatal series, 5 of 13 infants had bilateral olfactory bulb agenesis (PMID 42786427).
  - Which genotypes those five carried was not retrieved. Do not attribute this finding to TACR3.
- **Laterality:** bilateral gonadal involvement (inferred from the endocrine mechanism).

## 8. Temporal development

- **Onset.** Congenital, with a neonatal window: micropenis indicates absent minipuberty (PMIDs 20332248, 42786427). The disorder becomes clinically evident at the expected age of puberty. This is a key pediatric point: **a neonate with micropenis plus low gonadotropins during minipuberty is the earliest diagnostic window.**
- **Course.** Lifelong in most patients, but **reversal is unusually frequent:**
  - Gianetti 2010: "a significant proportion of patients carrying mutations exhibited partial or complete reversal of their hypogonadotropism in adult life" (PMID 20332248; search snippet).
  - Sidhoum 2014 (PMID 24423288; primary, retrospective, 308 IHH patients): lifetime reversal incidence was 22% across all IHH. "Subjects with reversal were enriched for mutations affecting neurokinin B signaling compared with a cohort of IHH patients without reversal (10% vs 3%, P = .044)" (search snippet). Relapse after reversal occurred, in 5 men.
- **Critical periods:**
  - Neonatal minipuberty, the window for diagnosis.
  - Adolescence, for puberty induction and bone accrual.
  - Adulthood, when withdrawing treatment to test for reversal is warranted.

## 9. Inheritance and population

- **Inheritance:** HP:0000007 (Autosomal recessive inheritance), per OMIM and DO.
- **Penetrance and expressivity.** Penetrance in biallelic carriers looks high for the congenital defect. Expressivity is variable over time because of reversal. The heterozygote phenotype is uncertain (PMID 20395662).
- **Prevalence:**
  - No HH11-specific figure was found.
  - CHH context: Kallmann syndrome affects about 1/30,000 males and 1/125,000 females (Finnish data, via search summary). About 40% of isolated GnRH deficiency is normosmic (GeneReviews NBK1334, via search summary).
  - TAC3/TACR3 variants account for 9 of 173 nCHH patients, or 5.2%, in a French cohort (PMID 22031817).
- **Founder effects and populations:**
  - Index families were consanguineous Turkish and Kurdish (OMIM; PMIDs 19079066, 19755480).
  - Further cases come from Japan (PMID 20395662), Iran (PMID 42521916) and multinational cohorts (PMIDs 20332248, 20194706).
  - A founder effect from Congo and Haiti was shown in Young 2010, but for **TAC3** c.209-1G>C, not TACR3.
- **Sex ratio:** both sexes are affected. Male predominance in cohorts reflects CHH ascertainment; no TACR3-specific ratio was retrieved.
- **Anticipation and mosaicism:** not applicable or not reported.
- **Carrier frequency:** gnomAD not queried. Gap.

## 10. Diagnostics

- **Biochemistry.** Low or inappropriately normal LH and FSH with low testosterone or estradiol.
  - A **high FSH/LH ratio** "might be useful for pre-screening nCHH patients for TAC3/TACR3 mutations" (PMID 22031817, *efetch*).
  - Frequent LH or α-subunit sampling shows slow pulse frequency (PMID 22031817), but this is a research tool.
  - GnRH stimulation and priming show a pituitary response (PMIDs 20194706, 20395662).
  - In infancy, minipuberty hormone sampling applies (CHH-general).
- **Smell testing and MRI** separate normosmic from Kallmann presentations and exclude structural lesions. This follows the consensus approach (PMID 26194704; specific protocols not retrieved).
- **Genetic testing.** Use a multigene CHH/KS panel or exome sequencing; TACR3 is on PanelApp panel 92. The CHH consensus notes "more than 25 different causal genes" (PMID 26194704; search snippet), so panel or exome testing is preferred over single-gene testing.
  - Check for oligogenic findings (PMID 38593951).
  - CMA, karyotype, FISH, repeat-expansion and mtDNA tests have no specific role, except karyotype in differential workup (inference).
- **Differential diagnosis:**
  - Constitutional delay of growth and puberty. The consensus calls this distinction "challenging" (PMID 26194704).
  - Kallmann syndrome (MONDO:0018800).
  - Other nCHH genes: GNRHR, KISS1R, TAC3, GNRH1.
  - Combined pituitary hormone deficiency.
  - Functional or acquired hypogonadotropic hypogonadism.
- **Screening:** no newborn or population screening. Cascade testing of siblings is appropriate for AR disease (inference).

## 11. Outcome and prognosis

- **Life expectancy:** no data indicating reduced survival. No mortality data were retrieved.
- **Morbidity:** infertility, sexual dysfunction, and bone and metabolic effects of untreated hypogonadism. The bone and metabolic points are CHH-general, from PMID 26194704: treatment "can be beneficial for sexual, bone and metabolic health" (search snippet).
- **Prognostic factor.** Compared with other IHH genotypes, TACR3 genotype predicts a **higher chance of reversal** (PMIDs 20332248, 24423288). Lippincott et al. 2013 (PMID 23955308, review): "mutations in the neurokinin B pathway lead to a more variable adult reproductive phenotype" *(efetch)*.
- **Recovery potential.** Fertility can usually be induced (PMID 26194704, CHH-general). The CHH-wide spontaneous recovery rate is about 10–20% (consensus, search snippet).

## 12. Treatment

No TACR3-specific trials exist. Management follows CHH consensus (PMID 26194704).

| Treatment | NCIT | Use / evidence |
|---|---|---|
| Testosterone | NCIT:C2299 (Testosterone); NCIT:C862 (Therapeutic Testosterone) | Puberty induction and maintenance in males (CHH-general) |
| Estrogen (estradiol) | NCIT term not looked up | Puberty induction in females (CHH-general) |
| hCG | NCIT:C2275 (Human Chorionic Gonadotropin) | Testicular development and spermatogenesis, ± FSH (CHH-general) |
| FSH | NCIT:C181076 (Follicle-Stimulating Hormone); NCIT:C71762 (Follitropin) | Spermatogenesis and ovulation induction (CHH-general) |
| Pulsatile GnRH | NCIT:C613 (Recombinant Gonadorelin); CHEBI:5520 (gonadorelin) | Normalized sex steroids in TAC3/TACR3 patients, which is evidence for a hypothalamic defect (PMID 20194706). Improved response in the Fukami patient (PMID 20395662) |

- **Strategy.** Periodically withdraw treatment to test for reversal, then monitor for relapse (PMID 24423288).
- **Pediatric point.** Early or infant gonadotropin therapy for micropenis and cryptorchidism is a CHH-general consideration. No TACR3-specific data were retrieved.
- **Pharmacogenomics, gene therapy, cell therapy and RNA therapies:** none.
- **Clinical trials:** no TACR3-specific NCT trials were found. I did not search ClinicalTrials.gov directly.
- **Fezolinetant.** Fezolinetant (NCIT:C171845 (Fezolinetant)) is an NK3R antagonist, a pharmacological analogue of the receptor's loss of function, used for menopausal vasomotor symptoms. It is **not** a treatment for HH11. I did not retrieve a primary citation for it.

## 13. Prevention

- **Primary prevention:** none, apart from reproductive genetic counseling.
- **Carrier and prenatal options:** carrier testing and PGT/prenatal testing are options in families with known variants (inference; no guideline retrieved).
- **Secondary prevention:** early recognition of neonatal micropenis and cryptorchidism.
- **Tertiary prevention:** timely sex-steroid replacement to protect bone mineral density (PMID 26194704).
- **Vaccines, behavioral and public-health measures:** not applicable.

## 14. Other species

- **Naturally occurring disease:** no OMIA entry for TACR3 was retrieved. OMIA was not checked. Gap.
- **Conservation:** the NKB/NK3R system is conserved in mammals. The mouse ortholog is Tacr3 in NCBITaxon:10090 (Mus musculus); the NCBI Gene ID was not retrieved.
- **Zoonotic potential:** none.

## 15. Model organisms

**Tacr3⁻/⁻ mouse (knockout)** — Yang et al. 2012, *Endocrinology*, PMID 22253416. Primary literature, model organism.

| Feature | Finding (quotes are *efetch*) |
|---|---|
| Pubertal timing | "Tacr3(-/-) mice demonstrated normal timing of preputial separation and day of first estrus" |
| Males | "at postnatal d 60, Tacr3(-/-) males had significantly smaller testes and lower FSH levels" |
| Females | Abnormal estrous cycles; about half lacked corpora lutea. Even so, "all Tacr3(-/-) females achieved fertility when mated" |
| Summary in review | "Mice with mutations in the gene encoding the neurokinin B receptor, Tacr3, have abnormal oestrous cycles and subfertility" (Lippincott 2013, PMID 23955308) |

- **Recapitulation:** partial. There are central reproductive defects but no complete HH, which is a mouse–human discordance. Steiner & Navarro 2012 (PMID 22408179, commentary) discuss the discordance and propose that the defect may lie in Kiss1 neurons, testable with a Kiss1-Cre conditional knockout (search summary).
- **Limitations:** tachykinin redundancy in mice, reported via search summary (Tac1/Tac2 double knockout; primary PMID not retrieved). A rescue paradigm for the adult-reversal phenotype has not been established.
- **Cellular models:** heterologous-cell NK3R assays (calcium flux, IP accumulation, trafficking) for classifying variants (PMIDs 19755480, 24376026, 22031817).
- **Resources:** MGI/IMPC/MMRRC allele IDs not retrieved.

---

## Key gaps to close before curation

1. Topaloglu 2009 index variants, with exact HGVS.
2. ClinVar and gnomAD data for TACR3, and any ClinGen validity curation.
3. An Orphanet code specific to HH11, if one exists, plus MeSH and ICD-11 codes.
4. TACR3-only (not TAC3-pooled) frequencies for micropenis, cryptorchidism and reversal. The Gianetti 2010 full text would provide these.
5. Re-verify the search-snippet quotes against the PubMed abstracts.

### Sources
- PubMed PMIDs (abstracts via E-utilities): 19079066, 20332248, 20194706, 22031817, 19755480, 20395662, 24423288, 24376026, 22253416, 23955308, 22408179, 26194704, 20800582, 38593951, 39256164, 40101754, 42786427, 42521916
- [OMIM 614840 mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/a3492137cada35c1427e5783c176e4344e6cbb56/www.ncbi.nlm.nih.gov/omim/614840)
- [MedGen](https://https.ncbi.nlm.nih.gov/medgen/766758)
- [GTR](https://https.ncbi.nlm.nih.gov/gtr/conditions/C3553844)
- [Disease Ontology](https://disease-ontology.org/term/DOID:0090071)
- [PanelApp](https://panelapp.genomicsengland.co.uk/panels/92/gene/TACR3)
- [LOVD](https://databases.lovd.nl/shared/diseases/03745)
- [PMC3198730](https://pmc.ncbi.nlm.nih.gov/articles/PMC3198730)
- [PMC2902066](https://pmc.ncbi.nlm.nih.gov/articles/PMC2902066)
- [PMC3281542](https://pmc.ncbi.nlm.nih.gov/articles/PMC3281542)
- [PubMed 28231077](https://www.pubmed.gov/28231077/)
- [PMC10546673](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10546673/)
- [Orphanet mirror](https://iegext02.helmholtz-munich.de/phenodis/disease/show/5633)
- [GeneReviews NBK1334](https://www.ncbi.nlm.nih.gov/books/NBK1334/)
- [Consensus PDF](https://iris.unige.it/retrieve/e268c4cb-88bc-a6b7-e053-3a05fe0adea1/nrendo.2015.112_1437642787_1.pdf)
- EBI OLS4 for ontology IDs

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 24 |
| Resolved | 24 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 6 |
| Quoted claims found in source | 2 |
| Quoted claims **not** found in source | 4 |
| References weighed for topical relevance | 24 |
| On topic | 21 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

1 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:22031817`: "probably caused by misfolding of the mutated NK3R protein"
  - closest text in source: "Modeling and functional studies of the latter demonstrated the deleterious consequence of one missense mutation (Tyr267Asn) probably caused by the misfolding of the mutated NK3R protein"
- `PMID:22031817`: "the gonadotropin axis dysfunction … is related to a low GnRH pulsatile frequency"
  - closest text in source: "CONCLUSION: The gonadotropin axis dysfunction associated with nCHH due to TAC3/TACR3 mutations is related to a low GnRH pulsatile frequency leading to a low frequency of alpha-subunit pulses and to an elevated FSH/LH ratio"
- `PMID:20332248` *(abstract only)*: "a significant proportion of patients carrying mutations exhibited partial or complete reversal of their hypogonadotropism in adult life"
  - closest text in source: "Seven of the 16 males and five of the seven females were assessed after discontinuation of therapy; six of the seven males and four of the five females demonstrated evidence for reversibility of their hypogonadotropism"
- `PMID:26194704`: "more than 25 different causal genes"
  - closest text in source: "CHH is clinically and genetically heterogeneous, with >25 different causal genes identified to date"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 42 |
| Resolved | 39 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 24 |
| Terms named correctly | 24 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `DOID:0090071` (4 mentions)
- `ORPHA:432` (1 mention)

39 of 42 terms resolved to a current term; the rest could not be looked up either way.