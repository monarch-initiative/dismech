---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-31T06:32:12.120758'
end_time: '2026-12-31T06:35:39.578239'
duration_seconds: 207.46
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Autosomal Dominant Nonsyndromic Hearing Loss 20
  mondo_id: MONDO:0011480
  category: Mendelian
  causal_genes: ACTG1
  omim_id: OMIM:604717
  synonyms: DFNA20; DFNA26; DFNA20/26; ACTG1-related autosomal dominant nonsyndromic
    hearing loss; Deafness, autosomal dominant 20; Deafness, autosomal dominant 20/26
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
  web_search_requests: 22
  num_turns: 1
  total_cost_usd: 1.2735403700000005
  session_id: 8a778fef-3340-4d2c-a60d-65112621f681
  stop_reason: end_turn
  tool_calls: 92
  retrieval_calls: 92
  assistant_text_blocks: 10
citation_count: 19
reference_validation:
  total_references: 17
  verified: 17
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 1
  quotes_valid: 1
  relevance_assessed: 17
  on_topic: 15
  validator_version: 0.8.0
term_validation:
  total_terms: 48
  verified: 46
  not_found: 0
  obsolete: 0
  unverifiable: 2
  confabulation_rate: 0.0
  labels_checked: 46
  labels_matching: 41
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: UBERON:0001846
    reported_labels:
    - internal ear; "inner ear" is an exact synonym
    - internal ear
    ontology_label: internal ear
  labels_variant: 4
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Autosomal Dominant Nonsyndromic Hearing Loss 20
- **MONDO ID:** MONDO:0011480 (if available)
- **Causal gene(s):** ACTG1
- **OMIM:** OMIM:604717
- **Synonyms:** DFNA20; DFNA26; DFNA20/26; ACTG1-related autosomal dominant nonsyndromic hearing loss; Deafness, autosomal dominant 20; Deafness, autosomal dominant 20/26
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Autosomal Dominant Nonsyndromic Hearing Loss 20** covering all of the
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

I'll run the OLS4 searches in parallel batches, starting with the MONDO queries.

The first MONDO batch returned results. Next I'll query the HP terms.

I'm collecting the primary sources and PMIDs for ACTG1/DFNA20/26. An ontology-ID lookup is running in the background.

HP results are in. "Downsloping audiogram" returned nothing, so I'll try a broader variant later. Next are the GO and CL queries.

GO and CL are done. "stereocilium organization" returned nothing, but "stereocilium maintenance" matched. Next are UBERON, NCBITaxon, NCIT, and the HGNC lookups.

Most queries are resolved. Two need a fallback: "Cochlear Implantation" was not found in NCIT, and "Downsloping audiogram" had no hits. I'll try the allowed alternates.

All requested queries were run against the OLS4 search API (or the MONDO term endpoint and HGNC REST API where specified). Every returned CURIE below came from the API. Only two items came back not found, both with a stated fallback that did match.

**MONDO**
- "autosomal dominant nonsyndromic hearing loss 20" -> MONDO:0011480 (autosomal dominant nonsyndromic hearing loss 20)
- MONDO:0011480 term lookup -> MONDO:0011480 (autosomal dominant nonsyndromic hearing loss 20)
- "Baraitser-Winter syndrome 2" -> MONDO:0013812 (Baraitser-winter syndrome 2; note the lowercase "w" in the API label)
- "autosomal dominant nonsyndromic hearing loss" -> MONDO:0019587 (autosomal dominant nonsyndromic hearing loss)
- "nonsyndromic genetic hearing loss" -> MONDO:0019497 (nonsyndromic genetic hearing loss)

**HP**
- Sensorineural hearing impairment -> HP:0000407 (Sensorineural hearing impairment)
- Progressive sensorineural hearing impairment -> HP:0000408 (Progressive sensorineural hearing impairment)
- Autosomal dominant inheritance -> HP:0000006 (Autosomal dominant inheritance)
- High-frequency hearing impairment -> HP:0005101 (High-frequency hearing impairment)
- Postlingual sensorineural hearing impairment -> HP:0008596 (Postlingual sensorineural hearing impairment)
- Bilateral sensorineural hearing impairment -> HP:0008619 (Bilateral sensorineural hearing impairment)
- Tinnitus -> HP:0000360 (Tinnitus)
- Severe sensorineural hearing impairment -> HP:0008625 (Severe sensorineural hearing impairment)
- Profound sensorineural hearing impairment -> HP:0011476 (Profound sensorineural hearing impairment)
- Moderate sensorineural hearing impairment -> HP:0008504 (Moderate sensorineural hearing impairment)
- Downsloping audiogram -> NOT FOUND (exact and non-exact queries, plus "Downsloping" and "Audiogram abnormality" alternates, all returned 0 hits)
- Variable expressivity -> HP:0003828 (Variable expressivity)
- Incomplete penetrance -> HP:0003829 (Typified by incomplete penetrance; matched via exact synonym "Incomplete penetrance")
- Adult onset -> HP:0003581 (Adult onset)
- Childhood onset -> HP:0011463 (Childhood onset)
- Juvenile onset -> HP:0003621 (Juvenile onset)
- Hearing impairment -> HP:0000365 (Hearing impairment)

**GO**
- actin filament -> GO:0005884 (actin filament)
- stereocilium -> GO:0032420 (stereocilium)
- actin cytoskeleton organization -> GO:0030036 (actin cytoskeleton organization)
- sensory perception of sound -> GO:0007605 (sensory perception of sound)
- stereocilium maintenance -> GO:0120045 (stereocilium maintenance)
- stereocilium organization -> NOT FOUND (0 hits; "stereocilium maintenance" is the match above)
- actin filament polymerization -> GO:0030041 (actin filament polymerization)
- cuticular plate -> GO:0032437 (cuticular plate)
- adherens junction -> GO:0005912 (adherens junction)
- auditory receptor cell stereocilium organization -> GO:0060088 (auditory receptor cell stereocilium organization)
- inner ear morphogenesis -> GO:0042472 (inner ear morphogenesis)

**CL**
- cochlear outer hair cell -> CL:0000601 (cochlear outer hair cell)
- cochlear inner hair cell -> CL:0000589 (cochlear inner hair cell)
- auditory hair cell -> CL:0000202 (auditory hair cell)

**UBERON**
- cochlea -> UBERON:0001844 (cochlea)
- organ of Corti -> UBERON:0002227 (spiral organ of cochlea; "organ of Corti" is an exact synonym)
- inner ear -> UBERON:0001846 (internal ear; "inner ear" is an exact synonym)
- ear -> UBERON:0001690 (ear)

**HGNC (rest.genenames.org)**
- ACTG1 -> HGNC:144 (actin gamma 1)
- ACTB -> HGNC:132 (actin beta)

**NCBITaxon**
- Homo sapiens -> NCBITaxon:9606 (Homo sapiens)
- Mus musculus -> NCBITaxon:10090 (Mus musculus)
- Danio rerio -> NCBITaxon:7955 (Danio rerio)
- Saccharomyces cerevisiae -> NCBITaxon:4932 (Saccharomyces cerevisiae)

**NCIT**
- "Cochlear Implantation" -> NOT FOUND (0 hits); "Cochlear Implant" -> NCIT:C157820 (Cochlear Implant)
- Hearing Aid -> NCIT:C183182 (Hearing Aid)
- Genetic Counseling -> NCIT:C15240 (Genetic Counseling)
- Audiometry -> NCIT:C38036 (Audiometric Test; "Audiometry" is an exact synonym)
- Gene Therapy -> NCIT:C15238 (Gene Therapy)

Not queried: CHEBI (not needed per your request).

The ontology lookups are done. I'm waiting on the agent that is pulling the exact abstract quotes from the 12 key papers before I write the report.

Ten of the twelve URLs could not be read. PubMed returned a cookie-wall page (HTTP 203, "Cookies must be enabled") instead of the article record, so I have no PMID, author, year, journal or abstract for items 1 to 9 or 12. That is a permanent block, so sending those URLs again would fail the same way. I did not retry or try variants. The two PMC articles (items 10 and 11) loaded and are covered below.

**Items 1 to 9 and 12 (not retrieved)**
1. https://pubmed.ncbi.nlm.nih.gov/13680526/: HTTP 203, cookie-wall page
2. https://pubmed.ncbi.nlm.nih.gov/14684684/: HTTP 203, cookie-wall page
3. https://pubmed.ncbi.nlm.nih.gov/16773128/: HTTP 203, cookie-wall page
4. https://pubmed.ncbi.nlm.nih.gov/16690605/: HTTP 203, cookie-wall page
5. https://pubmed.ncbi.nlm.nih.gov/19477959/: HTTP 203, cookie-wall page
6. https://pubmed.ncbi.nlm.nih.gov/19497859/: HTTP 203, cookie-wall page
7. https://pubmed.ncbi.nlm.nih.gov/20976199/: HTTP 203, cookie-wall page
8. https://pubmed.ncbi.nlm.nih.gov/22200607/: HTTP 203, cookie-wall page
9. https://pubmed.ncbi.nlm.nih.gov/25792668/: HTTP 203, cookie-wall page
12. https://pubmed.ncbi.nlm.nih.gov/22366783/: HTTP 203, cookie-wall page

**10. https://pmc.ncbi.nlm.nih.gov/articles/PMC7184572/** (read; the page was truncated, and the last part is a model-extracted summary)
- PMID 32341388. First author Hiroki Miyajima. Sci Rep, 2020 (Apr 27; 10:7056).
- Abstract quotes (each under 125 characters):
  - "Human ACTG1 mutations are associated with high-frequency hearing loss"
  - "we identified 15 probands (1.1%) with 13 potentially pathogenic ACTG1 variants"
  - "The average progression rate of hearing deterioration in pure-tone average for four frequencies was 1.7 dB/year"
  - "all individuals over 60 years of age had severe hearing loss"
- Clinical data:
  - **Cohort:** 7,048 unrelated Japanese hearing-loss probands screened. Of 1,336 autosomal dominant probands, 15 families carried 13 candidate ACTG1 variants (6 novel). 27 affected individuals.
  - **Onset:** Age at onset varied from 3 to 59 years (verbatim). The summary's estimate of about 14 years rests on the model summary, not verbatim text.
  - **Severity at last test:** 3 mild, 11 moderate, 5 severe, 4 profound. Four carriers had normal hearing, and the authors suspected high-frequency-only loss or later onset in some (Family 2 III-2, Family 3 III-1 and III-2).
  - **Audiogram shape and progression:** Higher frequencies are affected first. PTA(500–4000 Hz) worsened 1.7 dB/year from age 0 to 50. Lower frequencies worsened 0.8–1.0 dB/year and higher frequencies 1.9 dB/year. Progression was noted in 23 of 27 (85%).
  - **Symptoms:** Tinnitus in 14 (52%), vertigo or dizziness in 4 (14%). Vestibular tests were normal in 2.
  - **Variants (cDNA / protein, NM_001614):** c.102C>G p.(Ile34Met); c.110G>A p.(Arg37His); c.142G>C p.(Gly48Arg); c.246G>A p.(Met82Ile); c.266C>T p.(Thr89Ile); c.353A>T p.(Lys118Met); c.493A>G p.(Ile165Val); c.721G>A p.(Glu241Lys); c.791C>T p.(Pro264Leu); c.823C>T p.(His275Tyr); c.895C>G p.(Leu299Val); c.914T>C p.(Met305Thr); c.994C>T p.(Pro332Ser). The methods text gives c.493 as "C > G" while Table 1 gives "A > G", so the direction is inconsistent in the paper.
  - **Interventions:** Of 21 individuals with data, 13 used hearing aids and 2 had electric-acoustic stimulation (EAS). Cochlear implants are not mentioned in the verbatim text.
  - **Penetrance and variability:** Variability is marked (onset 3–59 years). The authors did not formally report penetrance. Some carriers with normal hearing were young.
  - **Genotype-phenotype:** In NIH/3T3 cells, p.I34M, p.M82I, p.K118M and p.I165V formed aggregates. p.R37H, p.G48R, p.E241K and p.H275Y distributed like wild type. The summary says no clear genotype-phenotype pattern emerged.

**11. https://pmc.ncbi.nlm.nih.gov/articles/PMC8544197/** (read; truncated, with a model-extracted summary for the remainder)
- PMID 34698053 (from the page). First author Ugo Sorrentino. Audiol Res, 2021 (Oct 18; 11(4):582–593).
- Abstract quotes:
  - "an autosomal-dominant, progressive, typically post-lingual non-syndromic hearing loss"
  - "we report a novel ACTG1 variant [c.625G>A (p. Val209Met)] in an adult patient with moderate-severe NSHL"
  - "characterized by a downsloping audiogram"
  - "The patient, who had a clinical history of slowly progressive NSHL and tinnitus"
- Clinical data:
  - **Cohort:** One new proband, a 57-year-old man. Family segregation was not possible. The literature review covers 36 missense variants in 48 DFNA20/26 families.
  - **Onset and course:** Onset about age 6 with tinnitus. Hearing aids from the late 30s. Moderate-severe loss at 57 with a downsloping audiogram. The authors describe slower progression than most reported cases.
  - **Variant:** Heterozygous c.625G>A p.(Val209Met), exon 4, NM_001614.5 / NP_001605.1. Classified as a variant of uncertain significance under ACMG rules. It is not in the literature or databases checked.
  - **Review of phenotype (verbatim):** Onset is mostly in the first or second decade. High frequencies are affected first, with sloping audiograms. Progression is 1 to 6 dB/year, and loss is usually severe to profound by age 60. Tinnitus and vertigo are inconsistent across variants.
  - **Outcomes (verbatim):** Some authors saw good cochlear implant performance. All reported EAS cases had a favorable outcome.
  - **Penetrance and variability:** The authors describe "extreme clinical variability" even with the same variant. Few cases are pre-lingual or slowly progressive.
  - **Genotype-phenotype:** The authors found no link between tinnitus and severity or protein subdomain. The most recurrent variants in the review are c.353A>T (p.Lys118Met, 4 families), c.266C>T (p.Thr89Ile, 3), c.94C>T (p.Pro32Ser, 3), and c.914T>C (p.Met305Thr, 2).

# Autosomal Dominant Nonsyndromic Hearing Loss 20 (DFNA20/26), caused by *ACTG1*: research report

**Scope.** This report covers MONDO:0011480 (autosomal dominant nonsyndromic hearing loss 20) / OMIM #604717. It is caused by heterozygous missense variants in ***ACTG1*** (HGNC:144 (actin gamma 1)) on 17q25.3, the gene that encodes cytoplasmic γ‑actin. The disease names DFNA20 and DFNA26 refer to the same disorder. Other *ACTG1* variants cause a different disease, Baraitser–Winter syndrome 2 (MONDO:0013812 (Baraitser-winter syndrome 2)). It is covered here only as a differential diagnosis.

**Limits on the sources:**
- PubMed abstract pages could not be loaded (they returned a cookie wall).
- Full text was read only for two papers: Miyajima 2020 (PMID 32341388) and Sorrentino 2021 (PMID 34698053).
- Every other PMID was confirmed through search-result metadata.
- Text marked *"(snippet)"* is abstract wording as it appeared in search results. Check it word for word before using it as an exact quote.

---

## 1. Disease information

**Overview.** DFNA20/26 is an autosomal dominant, progressive, sensorineural, nonsyndromic hearing loss that usually begins after speech has developed (postlingual).
- It starts at the high frequencies and spreads to all frequencies over time, giving a sloping audiogram.
- It often becomes severe to profound by late adulthood.
- Sources: OMIM summary ([OMIM 604717 mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/16b4b23030b9c25e5a647a69ebd82dc9aecccaad/www.ncbi.nlm.nih.gov/omim/604717)); Sorrentino et al. 2021, PMID 34698053.
- Sorrentino et al. describe it as *"an autosomal-dominant, progressive, typically post-lingual non-syndromic hearing loss"* (PMID 34698053, [PMC8544197](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8544197/)).

**Identifiers**

| Resource | ID |
|---|---|
| MONDO | MONDO:0011480 (autosomal dominant nonsyndromic hearing loss 20). Parent terms: MONDO:0019587 (autosomal dominant nonsyndromic hearing loss), MONDO:0019497 (nonsyndromic genetic hearing loss) |
| OMIM | #604717 (phenotype); gene *ACTG1* *102560 ([OMIM mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/16b4b23030b9c25e5a647a69ebd82dc9aecccaad/www.ncbi.nlm.nih.gov/omim/604717)) |
| MedGen / UMLS | C1858172 ([MedGen 346852](https://ncbi.nlm.nih.gov/medgen/346852)) |
| Orphanet, ICD‑10/11, MeSH | Not retrieved this session. No disease-specific code was confirmed, and these resources most likely map only to general hearing-loss categories |

**Synonyms:** DFNA20; DFNA26; DFNA20/26; Deafness, autosomal dominant 20 (/26); ACTG1-related autosomal dominant nonsyndromic deafness ([NORD](https://rarediseases.org/?p=263477)).

**Where the data come from.** Everything here comes from family-based case reports, cohort sequencing studies and curated disease-level resources (OMIM, MedGen). No EHR-derived data were found.

**History of the locus**
- Two loci were mapped separately to 17q25: DFNA20 (Morell et al. 2000) and DFNA26 (Yang & Smith 2000, two American families).
- Gene identification showed they are the same disorder. Zhu et al. 2003 found *ACTG1* missense variants in four families (PMID 13680526). Van Wijk et al. 2003 found p.Thr278Ile in a Dutch family (PMID 14684684).
- Source: OMIM summary.

## 2. Etiology

**Cause.** The disease is caused by germline, heterozygous missense variants in *ACTG1*.
- Zhu et al. (AJHG 2003): *"Sequence analysis of the gamma-actin gene (ACTG1) revealed missense mutations in highly conserved actin domains in all four families"* (snippet; PMID 13680526).
- Van Wijk et al. (J Med Genet 2003) called p.Thr278Ile *"the first disease causing germline mutation in a cytoplasmic actin isoform"* (snippet; PMID 14684684).

**Genetic risk factors**
- **The causal variant.** About 36 missense variants had been reported in 48 DFNA20/26 families by 2021 (PMID 34698053).
- **Recurrent variants** (PMID 34698053): p.Lys118Met (4 families), p.Thr89Ile (3), p.Pro32Ser (3), p.Met305Thr (2).
- **Possible modifier.** In a Chinese family carrying p.Lys213Arg, one sibling also had homozygous *GJB2* c.109G>A (p.V37I) and a more severe phenotype. The authors suggest the two genes acted together (Yuan et al. 2016, BMC Genet, PMID 26832775). This rests on a single observation.

**Environmental risk factors.** None specific to this disease has been reported. It is reasonable, but not shown in DFNA20/26 cohorts, that noise and ototoxic drugs would add to the damage in an inner ear that is already losing hair cells.

**Protective factors.** None is known, genetic or environmental.

**Gene–environment interactions.** None has been documented. There are no relevant CTD or GxE entries.

## 3. Phenotypes

The most detailed cohort data come from **Miyajima et al. 2020** (PMID 32341388): 15 Japanese families and 27 affected people.

| Phenotype | HPO term | Onset / severity / course | Frequency |
|---|---|---|---|
| Hearing loss affecting both ears, sensorineural | HP:0000407 (Sensorineural hearing impairment); HP:0008619 (Bilateral sensorineural hearing impairment) | Core feature | ~100% of clinically affected people (some carriers had normal hearing, see below) |
| Progressive loss | HP:0000408 (Progressive sensorineural hearing impairment) | 1.7 dB/year (PTA 0.5–4 kHz, ages 0–50) | 23/27 (85%) showed progression (PMID 32341388) |
| High-frequency loss at onset; sloping audiogram (no HPO term for "downsloping audiogram" was found) | HP:0005101 (High-frequency hearing impairment) | High frequencies ~1.9 dB/year vs low frequencies 0.8–1.0 dB/year | Typical presentation (PMIDs 32341388, 34698053) |
| Postlingual onset | HP:0008596 (Postlingual sensorineural hearing impairment) | Onset ages 3–59 years; mostly first or second decade | Majority; prelingual cases are rare (PMID 34698053) |
| Severity grades | HP:0008504 (Moderate sensorineural hearing impairment); HP:0008625 (Severe sensorineural hearing impairment); HP:0011476 (Profound sensorineural hearing impairment) | Severity rises with age; "all individuals over 60 years of age had severe hearing loss" | At last test: mild 3, moderate 11, severe 5, profound 4 of 23 (PMID 32341388) |
| Tinnitus | HP:0000360 (Tinnitus) | Variable | 14/27 (52%) (PMID 32341388) |
| Vertigo / dizziness | No term assigned | Not consistent; vestibular tests were normal in the patients tested | 4/27 (14%) (PMID 32341388) |

**Inheritance and age-of-onset terms:** HP:0000006 (Autosomal dominant inheritance); HP:0003828 (Variable expressivity); HP:0011463 (Childhood onset) / HP:0003621 (Juvenile onset) / HP:0003581 (Adult onset).

**Supporting reviews**
- Drummond et al. 2012 (Hear Res, PMID 22200607): hearing *"initially appears normal in young DFNA20/26 individuals and begins to deteriorate at high frequencies in the 1st to 3rd decade of life"* (snippet).
- Sorrentino et al. 2021 literature review: progression of 1–6 dB/year, usually severe to profound by about age 60, with *"extreme clinical variability"* even among carriers of the same variant (PMID 34698053).

**Quality of life.** No DFNA20/26-specific EQ‑5D, SF‑36 or other QoL data were found. The impact is that of progressive adult-onset hearing loss: hard-to-follow speech in noise, then trouble communicating, and tinnitus distress in about half of patients.

## 4. Genetic / molecular information

**Gene.** *ACTG1* (HGNC:144), 17q25.3, OMIM *102560. It encodes cytoplasmic γ‑actin, which is expressed in all tissues and is abundant in the stereocilia of cochlear hair cells (PMID 22200607).

**Reported variants.** All are missense. The examples below use NM_001614 and are taken from Miyajima 2020 (PMID 32341388) unless another source is given:

| Variant | Notes |
|---|---|
| c.94C>T p.(Pro32Ser) | Recurrent (PMID 34698053) |
| c.102C>G p.(Ile34Met) | — |
| c.110G>A p.(Arg37His) | — |
| c.142G>C p.(Gly48Arg) | — |
| c.246G>A p.(Met82Ile) | — |
| c.266C>T p.(Thr89Ile) | Original Zhu 2003 variant; recurrent |
| c.353A>T p.(Lys118Met) | Most recurrent |
| p.Lys118Asn | Morín 2009 (PMID 19477959) |
| c.493A>G p.(Ile165Val) | — |
| c.625G>A p.(Val209Met) | Classified VUS (PMID 34698053) |
| c.638A>G p.(Lys213Arg) | PMID 26832775 |
| c.721G>A p.(Glu241Lys) | Also in Morín 2009 |
| c.791C>T p.(Pro264Leu) | — |
| c.823C>T p.(His275Tyr) | — |
| p.Thr278Ile | PMID 14684684 |
| c.895C>G p.(Leu299Val) | — |
| c.914T>C p.(Met305Thr) | — |
| c.994C>T p.(Pro332Ser) | — |
| p.Val370Ala | Norwegian family (PMID 16773128) |

- Earlier variants cluster in actin subdomains 1 and 3 (Morín 2009, PMID 19477959, snippet).
- **Variant classification.** The VUS call for p.Val209Met follows ACMG criteria (PMID 34698053). Miyajima 2020 treated "pathogenic/likely pathogenic" variants that were absent from population databases and from 333 Japanese controls as strong candidates. Individual ClinVar and ClinGen records were not retrieved.
- **Population frequency.** The causal variants were absent from, or ultra-rare in, gnomAD and control panels (PMID 32341388). Exact gnomAD figures were not retrieved.
- **Origin.** Germline, usually inherited. Somatic origin is not relevant.

**Functional consequence**
- Reviews describe *ACTG1* variants as having **gain-of-function or dominant effects** (PMID 34698053).
- Studies in yeast actin show that the mutant proteins can still polymerize but are **regulated abnormally by actin-binding proteins**. Bryan et al. 2006 (PMID 16690605): *"The authors argue that the deafness is mainly driven by an altered ability of actin filaments to be properly regulated by actin-binding proteins, rather than by an inability to polymerize"* (snippet paraphrase).
- Specific effects:
  - Filaments carrying T89I or V370A are more easily taken apart by cofilin.
  - Lys118 variants change regulation by Arp2/3.
  - E241K forms bundles in vitro, which tropomyosin reduces (PMID 19477959).
- In NIH/3T3 cells, p.I34M, p.M82I, p.K118M and p.I165V formed aggregates, while other variants were distributed like wild-type actin (PMID 32341388).

**Modifier genes.** *GJB2* p.V37I is a candidate from one family (PMID 26832775). Separately, loss of γ‑actin in mice triggers compensatory up-regulation of β‑actin (*ACTB*, HGNC:132) (PMID 19497859).

**Epigenetics and chromosomal abnormalities.** No data were found. Not applicable.

## 5. Environmental information

No environmental, lifestyle or infectious causes have been described. This is a monogenic disorder. General hearing-conservation advice (avoiding noise and ototoxic drugs) is a reasonable precaution, but there is no DFNA20/26-specific evidence for it.

## 6. Mechanism / pathophysiology

**Causal chain**
1. A heterozygous germline missense variant in *ACTG1* changes a conserved residue in γ‑actin (human genetics; PMIDs 13680526, 14684684).
2. → The mutant protein is still made and still enters filaments. Mutant γ‑actin can polymerize. It localizes normally to stereocilia in cochlear explants and in a P264L knock-in mouse (PMID 19477959; the knock-in data come from an unpublished MSU thesis abstract).
3. → Filament dynamics and regulation become abnormal. Responses to cofilin, Arp2/3 and tropomyosin are altered, and some variants form aggregates or bundles (yeast and in vitro data: PMIDs 16690605, 19477959; cell data: PMID 32341388). This acts as a dominant or gain-of-function effect, not simple loss of function, which fits the disease being dominant and missense-only. That link is inferred.
4. → The cell can no longer maintain or repair the actin cores of stereocilia (or the cuticular plate and junctions) over time. Mouse evidence:
   - Actg1⁻/⁻ stereocilia "form normally" but "cannot maintain the integrity of the stereocilia actin core" (snippet; PMID 19497859).
   - Hair-cell-specific knockouts show *"unique postdevelopmental functions for β-actin and γ-actin in maintaining hair cell stereocilia"* (snippet; PMID 20976199).
   - The step from dominant missense variants to failed maintenance is inferred from these null models. It has not been shown directly in human tissue.
5. → Stereocilia degenerate and are lost, first in outer hair cells and in the high-frequency basal turn, then spreading toward the apex. Mouse evidence: SEM shows loss of stereocilia from all three rows of outer hair cells (PMID 19497859). The basal-to-apical order is inferred from the human audiogram pattern.
6. → Mechanotransduction and cochlear amplification decline, and hair cells may die (inferred).
7. → The result is progressive, high-frequency-first sensorineural hearing loss with onset after speech development (human data).

**Branch:** de novo variants that act on other tissues (e.g. p.Ser155Phe) affect brain and face development and cause Baraitser–Winter syndrome instead (Rivière 2012, PMID 22366783).

**Mechanism category checklist**
- **Molecular pathways.** Actin polymerization and depolymerization (cofilin, Arp2/3, tropomyosin). No signaling cascade is primarily involved.
- **Protein dysfunction.** Missense change with altered regulation, aggregation and a dominant effect.
- **Metabolic or immune involvement.** None. Abnormal mitochondrial morphology was seen in yeast mutants only (PMID 16690605).
- **Tissue damage.** Degeneration of the cytoskeleton of sensory hair cells.
- **Omics, single-cell and CRISPR screens.** No disease-specific data were found.

**GO terms**
- GO:0005884 (actin filament)
- GO:0030041 (actin filament polymerization)
- GO:0030036 (actin cytoskeleton organization)
- GO:0120045 (stereocilium maintenance)
- GO:0060088 (auditory receptor cell stereocilium organization)
- GO:0007605 (sensory perception of sound)

**CL terms**
- CL:0000601 (cochlear outer hair cell)
- CL:0000589 (cochlear inner hair cell)
- CL:0000202 (auditory hair cell)

## 7. Anatomical structures affected

- **Organs.** Only the inner ear is affected: UBERON:0001846 (internal ear) → UBERON:0001844 (cochlea) → UBERON:0002227 (spiral organ of cochlea). Body system: sensory (auditory). There is no involvement of other organs; that defines it as nonsyndromic.
- **Cells.** Sensory hair cells (CL terms above).
- **Subcellular compartments:**
  - GO:0032420 (stereocilium)
  - GO:0005884 (actin filament)
  - GO:0032437 (cuticular plate)
  - GO:0005912 (adherens junction)
  - The cuticular plate and junctions are implicated through γ‑actin's known localization (PMID 22200607).
- **Laterality.** Both ears, roughly symmetric (PMIDs 32341388, 34698053).

## 8. Temporal development

- **Onset.** Usually first or second decade, with a range of 3–59 years. It comes on slowly and insidiously, often first noticed as tinnitus or difficulty with high-pitched sounds (PMIDs 32341388, 34698053, 25792668).
- **Progression.**
  - About 1.7 dB/year on average, with a reported range of 1–6 dB/year.
  - Typically severe by age 60.
  - OMIM describes it as profound by the 6th decade.
  - Lifelong; there is no remission.
- **Stages** (informal): normal hearing in childhood → high-frequency loss → loss across all frequencies → severe to profound loss.
- **Window for intervention.** The years of residual low-frequency hearing are when hearing aids or electric-acoustic stimulation (EAS) can help most, and when any future therapy to preserve hair cells would have the best chance.

## 9. Inheritance and population

- **Inheritance.** Autosomal dominant (HP:0000006).
- **Penetrance.** High, but onset depends on age. Some young carriers have normal hearing (PMID 32341388).
- **Expressivity.** Variable, including within families (PMIDs 26832775, 34698053).
- **Not reported:** anticipation, germline mosaicism, founder effects.
- **Frequency.**
  - 1.1% of Japanese autosomal dominant hearing-loss probands (15/1,336) (PMID 32341388).
  - Earlier Japanese screen: 4 variants in 5 families among 1,120 patients (PMID 25792668).
  - No disease-causing variant in 19 Norwegian/Danish autosomal dominant families (PMID 16773128).
  - Usami's group reports *ACTG1* in about 2% of Japanese cochlear implant/EAS patients, mainly in the postlingual group ([PMC review](https://pmc.ncbi.nlm.nih.gov/articles/PMC7064903)).
- **Context.** GeneReviews estimates that autosomal dominant inheritance accounts for about 19% of nonsyndromic genetic hearing loss ([NBK1434](https://www.ncbi.nlm.nih.gov/books/NBK1434/)).
- **Prevalence, incidence and sex ratio.** Not established. The disease is very rare. Families have been reported from the USA, Netherlands, Norway, Spain, China, Japan and Italy. No sex bias is expected or reported.

## 10. Diagnostics

**Clinical tests:**
- Pure-tone audiometry (NCIT:C38036 (Audiometric Test)), showing a sloping, high-frequency-first sensorineural pattern
- Speech audiometry
- Otoacoustic emissions and ABR
- Vestibular testing is usually normal
- Imaging (CT/MRI) is expected to be normal and helps exclude other causes. This is inferred; no data were found.
- There are no blood or other biomarkers.

**Genetic testing**
- Multigene hearing-loss panels or exome sequencing are the standard approach. *ACTG1* is included in comprehensive hearing-loss panels; Miyajima 2020 used targeted massively parallel sequencing of 63 genes, later more.
- Single-gene testing makes sense for families already known to carry a variant (cascade testing).
- Genome sequencing has no unique benefit, because all known variants are missense.
- Chromosomal microarray, karyotype, FISH, mitochondrial DNA testing and repeat-expansion testing are not indicated.
- Segregation analysis and functional data help classify a VUS (PMID 34698053).

**Differential diagnosis**
- Other progressive autosomal dominant nonsyndromic hearing loss with high-frequency onset (e.g. *KCNQ4*/DFNA2, *MYO6*, *TMC1*, *POU4F3*)
- *ACTG1* Baraitser–Winter syndrome, which has brain malformation, facial dysmorphism and coloboma
- Age-related hearing loss
- Noise-induced hearing loss

**Screening.** Newborn hearing screening usually misses this disease because onset is postlingual. Testing and audiometric follow-up of at-risk relatives are appropriate.

## 11. Outcome / prognosis

- **Survival.** No effect on survival or life expectancy is reported. The Actg1⁻/⁻ mouse has reduced survival, but this is not relevant to heterozygous human missense variants (PMID 19497859).
- **Morbidity.** Progressive communication disability, ending in severe to profound deafness. Tinnitus affects about 52% (PMID 32341388).
- **Prognostic factors.** Age (severity rises steadily), and possibly the specific variant. No clear genotype–phenotype correlation has been established.
- **Response to rehabilitation is favorable.** Sorrentino 2021: *"All reported EAS cases had a favorable outcome"* and cochlear implant performance was good (summary of the review; PMID 34698053). Japanese series also report good cochlear implant/EAS outcomes in *ACTG1* patients ([PMC4710159](https://pmc.ncbi.nlm.nih.gov/articles/PMC4710159), [PMC7064903](https://pmc.ncbi.nlm.nih.gov/articles/PMC7064903)).
- **Plausible reason (not demonstrated).** The damage is confined to hair cells, so the spiral ganglion is spared and cochlear implants work well.

## 12. Treatment

- **Drug treatment and pharmacogenomics.** No disease-modifying drug exists.
- **Hearing aids** (NCIT:C183182 (Hearing Aid)): first line. 13/21 patients in Miyajima 2020 used them.
- **EAS / hybrid implants** for patients who still have low-frequency hearing. 2 patients in Miyajima 2020; good outcome in PMID 25792668.
- **Cochlear implants** (NCIT:C157820 (Cochlear Implant)) once loss is severe to profound.
- **Supportive care.** Tinnitus management, auditory rehabilitation and communication strategies.
- **Experimental therapy.** None. No *ACTG1* gene therapy (NCIT:C15238 (Gene Therapy)), ASO or allele-specific silencing has been reported, and no ClinicalTrials.gov entry was found. Allele-specific knockdown of the mutant transcript would be the logical strategy for a dominant missense disease, but it is untested.
- **Personalized approach.** A genetic diagnosis predicts continued progression, which supports early hearing-aid and EAS planning and long-term audiological follow-up.

## 13. Prevention

- **Primary prevention.** Not possible except through reproductive options: prenatal or preimplantation testing for a known familial variant.
- **Secondary prevention.** Cascade genetic testing and regular audiograms for at-risk relatives, with early fitting of hearing aids.
- **Tertiary prevention.**
  - Protect remaining hearing by avoiding noise and ototoxic drugs. This is general advice, not evidence specific to DFNA20/26.
  - Implant on time.
- **Genetic counseling** (NCIT:C15240 (Genetic Counseling)): each child of an affected person has a 50% risk. Counseling should cover variable expressivity and age-dependent onset.
- **Not applicable:** vaccines, prophylactic drugs, public-health measures.

## 14. Other species / natural disease

- No naturally occurring *ACTG1* hearing disease in animals was found; no OMIA search result was retrieved.
- γ‑actin is extremely conserved across eukaryotes. That conservation is why yeast (NCBITaxon:4932 (Saccharomyces cerevisiae)) actin can model the human variants (PMID 16690605).
- Orthologue gene IDs were not retrieved.
- Zoonotic transmission: not applicable.

## 15. Model organisms

| Model | Findings | Relevance to human disease |
|---|---|---|
| **Mouse Actg1⁻/⁻ null** (NCBITaxon:10090 (Mus musculus)); Belyantseva et al. PNAS 2009, PMID 19497859 | Viable but with higher mortality. Near-normal ABR up to about 6 weeks, then progressive hearing loss. Stereocilia actin cores break down and stereocilia are lost despite more β‑actin. *"γcyto-actin is required for reinforcement and long-term stability of F-actin-based structures but is not an essential building block of the developing cytoskeleton"* (snippet) | Reproduces the progressive, postdevelopmental hearing loss. Limitation: complete loss of the protein, not a dominant missense variant |
| **Hair-cell-specific Actg1 (and Actb) knockouts**; Perrin et al. PLoS Genet 2010, PMID 20976199 | Normal development and hearing when young. Progressive loss with age, with distinct stereocilia damage for each isoform | Shows γ‑actin's role in maintenance is specific to hair cells |
| **Actg1 p.P264L knock-in** (MSU dissertation, Drummond; no peer-reviewed paper found) | Homozygotes have early hearing loss that progresses quickly in adolescence. The mutant protein localizes correctly to stereocilia | Closest genetic model. Not peer reviewed; the heterozygous phenotype is unclear |
| **Yeast with human variants engineered into actin** (PMIDs 16690605, 19477959) | Viable. Abnormal actin cables and patches. Altered cofilin, Arp2/3 and tropomyosin regulation. Some variants aggregate or bundle | Shows the biochemical mechanism. No inner ear |
| **Cell lines and cochlear explants** (NIH/3T3; mouse cochlear explants; PMIDs 32341388, 19477959) | Some variants aggregate. No obvious change in stereocilia in short-term explants | Short-term assays may miss maintenance defects |
| **Zebrafish** (NCBITaxon:7955 (Danio rerio)) | No *actg1* deafness model found | — |

Repositories to check for these lines: MGI, IMSR, MMRRC. Specific strain IDs were not retrieved.

---

## Key references (PMIDs confirmed via search metadata or PMC this session)

| PMID | Study |
|---|---|
| 13680526 | Zhu et al. 2003, Am J Hum Genet: *ACTG1* mutations in DFNA20/26 |
| 14684684 | van Wijk et al. 2003, J Med Genet: p.Thr278Ile |
| 16773128 | Norwegian/Danish screen; p.V370A, Eur J Hum Genet 2006 |
| 16690605 | Bryan et al. 2006, J Biol Chem: yeast functional studies |
| 19477959 | Morín et al. 2009, Hum Mol Genet: K118N, E241K |
| 19497859 | Belyantseva et al. 2009, PNAS: Actg1⁻/⁻ mouse |
| 20976199 | Perrin et al. 2010, PLoS Genet: hair-cell actin knockouts |
| 22200607 | Drummond et al. 2012, Hear Res: review |
| 22366783 | Rivière et al. 2012, Nat Genet: Baraitser–Winter syndrome |
| 25792668 | Miyagawa et al. 2015, Ann Otol Rhinol Laryngol: Japanese MPS screen |
| 26832775 | Yuan et al. 2016, BMC Genet: p.K213R; GJB2 interaction |
| 32341388 | Miyajima et al. 2020, Sci Rep: 15 families, natural history |
| 34698053 | Sorrentino et al. 2021, Audiol Res: case report and review of 48 families |

Other sources: [GeneReviews Genetic Hearing Loss Overview, NBK1434](https://www.ncbi.nlm.nih.gov/books/NBK1434/); [MedGen 346852](https://ncbi.nlm.nih.gov/medgen/346852); [NORD](https://rarediseases.org/?p=263477); [PMC7064903](https://pmc.ncbi.nlm.nih.gov/articles/PMC7064903); [PMC4710159](https://pmc.ncbi.nlm.nih.gov/articles/PMC4710159); [OMIM 604717 mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/16b4b23030b9c25e5a647a69ebd82dc9aecccaad/www.ncbi.nlm.nih.gov/omim/604717).

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 17 |
| Resolved | 17 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 1 |
| Quoted claims found in source | 1 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 17 |
| On topic | 15 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 48 |
| Resolved | 46 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 2 |
| Terms whose name was checked | 46 |
| Terms named correctly | 41 |
| Terms named as a **different** term | 1 |
| Terms whose name is worth a second look | 4 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `UBERON:0001846` (2 mentions) - the report calls it "internal ear; "inner ear" is an exact synonym", "internal ear"; UBERON calls it **internal ear**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `MONDO:0013812` (2 mentions) - the report calls it "Baraitser-winter syndrome 2; note the lowercase "w" in the API label", "Baraitser-winter syndrome 2"; MONDO calls it **Baraitser-winter syndrome 2**, and lists "Baraitser-Winter syndrome type 2" among its other names
- `HP:0003829` (1 mention) - the report calls it "Typified by incomplete penetrance; matched via exact synonym "Incomplete penetrance"; HP calls it **Typified by incomplete penetrance**
- `UBERON:0002227` (2 mentions) - the report calls it "spiral organ of cochlea; "organ of Corti" is an exact synonym", "spiral organ of cochlea"; UBERON calls it **spiral organ of cochlea**
- `NCIT:C38036` (2 mentions) - the report calls it "Audiometric Test; "Audiometry" is an exact synonym", "Audiometric Test"; NCIT calls it **Audiometric Test**, and lists "Audiometric Testing" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0013812` - called "Baraitser-winter syndrome 2; note the lowercase "w" in the API label", "Baraitser-winter syndrome 2"
- `UBERON:0002227` - called "spiral organ of cochlea; "organ of Corti" is an exact synonym", "spiral organ of cochlea"
- `UBERON:0001846` - called "internal ear; "inner ear" is an exact synonym", "internal ear"
- `HGNC:144` - called "actin gamma 1", "ACTG1"
- `NCIT:C38036` - called "Audiometric Test; "Audiometry" is an exact synonym", "Audiometric Test"