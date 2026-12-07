---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-04T01:11:30.735625'
end_time: '2026-12-04T01:20:10.093241'
duration_seconds: 519.36
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: SUCLG1-Related Mitochondrial DNA Depletion Syndrome
  mondo_id: MONDO:0009504
  category: Mendelian
  causal_genes: SUCLG1
  omim_id: OMIM:245400
  synonyms: mitochondrial DNA depletion syndrome type 9; SUCLG1 mitochondrial DNA
    depletion syndrome; mitochondrial DNA depletion syndrome caused by mutation in
    SUCLG1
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
  web_search_requests: 9
  num_turns: 20
  total_cost_usd: 1.3897443800000004
  session_id: 5627eba7-2ea8-478e-821e-0884915af1a2
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 53
  retrieval_calls: 51
  assistant_text_blocks: 4
citation_count: 21
reference_validation:
  total_references: 26
  verified: 25
  not_found: 0
  unverifiable: 1
  confabulation_rate: 0.0
  quotes_checked: 4
  quotes_valid: 4
  relevance_assessed: 25
  on_topic: 19
  validator_version: 0.8.0
term_validation:
  total_terms: 69
  verified: 21
  not_found: 0
  obsolete: 0
  unverifiable: 48
  confabulation_rate: 0.0
  labels_checked: 5
  labels_matching: 4
  labels_variant: 1
  unresolvable_prefixes:
  - EXT_ID
  service_unreachable: 43
  obsolescence_unchecked: 2
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** SUCLG1-Related Mitochondrial DNA Depletion Syndrome
- **MONDO ID:** MONDO:0009504 (if available)
- **Causal gene(s):** SUCLG1
- **OMIM:** OMIM:245400
- **Synonyms:** mitochondrial DNA depletion syndrome type 9; SUCLG1 mitochondrial DNA depletion syndrome; mitochondrial DNA depletion syndrome caused by mutation in SUCLG1
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **SUCLG1-Related Mitochondrial DNA Depletion Syndrome** covering all of the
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


## Output

Fetching from PubMed and NCBI is mostly blocked, so I'm switching to targeted web searches to collect the remaining evidence.

The fetch results have three problems you should know about before using them:

- **Partial verbatim text.** The 17-ID fetch returned the verbatim JSON for only the first 39,499 of 125,520 characters. The rest is a model-written summary. That summary covers 11 records (marked "summary-only" below), which I cannot check against source text. Some of its details are not visible in any verbatim text I have, so treat them as unverified.
- **Contradictory search summary.** The NDPK search's model summary lists four PMIDs (41932951, 41124372, 33231368, 39482887) that do not appear in the verbatim text. I excluded them.
- **Missing requested papers.** Elpeleg 2005 and Kowluru 2002 did not appear in any result I could read.

Quotes below are under 125 characters and were checked against verbatim text where the record is marked as such.

## A. Abstracts for the 17 EXT_IDs (hitCount 17; all 17 accounted for)

**28358460**: El-Hattab AW, 1993 (pubYear). GeneReviews book chapter, no journal title. [verbatim, from the earlier fetch]
- Clinical: most affected newborns have hypotonia, muscle atrophy, feeding difficulties and lactic acidosis. Others have developmental delay, growth retardation, hepatopathy, hearing loss, dystonia, and hypertonia. Some have hypertrophic cardiomyopathy and epilepsy.
- Median survival is 20 months. Each sibling of an affected individual has a 25% chance of being affected, 50% of being a carrier, and 25% of being unaffected and not a carrier.
- No variants are named. Management is supportive (physical therapy, nutrition with tube feeding, chest physiotherapy, antibiotics, anti-seizure medication). No countries are stated.
- Quotes: "Life span is shortened, with median survival of 20 months." / "inherited in an autosomal recessive manner."

**42187506**: Zhang GX, 2026, Physiol Res 75(2):293-299. [verbatim]
- Systematic review of Chinese-literature cases: 13 children from 9 articles, China.
- Features: hypotonia, psychomotor retardation, feeding difficulty, growth retardation, hearing impairment, liver impairment. Urine shows mildly raised methylmalonic acid. Plasma propionyl- and/or butyrylcarnitine are raised. Lactate and pyruvate are raised in plasma and CSF. Brain MRI shows basal ganglia lesions and/or atrophy.
- 14 SUCLG1 variants, all given as cDNA changes: c.550G>A, c.751C>T, c.809A>C, c.961C>G, c.826-2A>G, c.713T>C, c.916G>T, c.619T>C, c.980dupT, c.40A>G, c.142C>T, c.601A>G, c.871G>C, c.721_c.722delGA. c.826-2A>G was the most frequent (4 children), then c.550G>A.
- No genotype-phenotype correlation. All 13 received vitamin B complex and coenzyme Q10. Two died and the rest improved.
- Quotes: "All 13 children were treated with vitamin B complex and coenzyme Q10." / "No significant correlation was found between genotype and phenotype."

**20693550**: Rouzier C, 2010, J Med Genet 47(10):670-676. [summary-only]
- Summary says two unrelated French patients with three novel mutations, including p.Pro170Arg and c.97+3G>C (exon 1 skipping). One patient had no detectable SUCLG1 protein in fibroblasts and an antenatal-onset severe course. The other had residual protein and a milder course, and was reported alive at age 12.
- No verbatim quotes available.

**20197121**: Valayannopoulos V, 2010, Mitochondrion 10(4):335-341. [summary-only]
- Summary says three new patients from France, with urinary methylmalonic acid and C4-DC carnitine elevation and basal ganglia MRI lesions. mtDNA depletion was inconsistent. The title confirms "New SUCLG1 patients" but not the counts.
- No verbatim quotes available.

**21093335**: Randolph LM, 2011, Mol Genet Metab 102(2):149-152. [summary-only]
- Summary says one patient, diagnosed at 2 weeks, with fatal infantile lactic acidosis, a novel homozygous SUCLG1 mutation (not named), mtDNA depletion, and muscle enzyme defects. Prenatal MRI suggested the diagnosis. The record is US-based.
- No verbatim quotes available.

**20227526**: Rivera H, 2010, Mitochondrion 10(4):362-368. [summary-only]
- Summary says two newborns from Spain with lethal neonatal acidosis, multi-organ failure, interrupted aortic arch, mild methylmalonic aciduria, and marked muscle mtDNA depletion. The title refers to a single novel mutation, which conflicts with the "two newborns" count, so the count is unconfirmed.
- No verbatim quotes available.

**21639866**: Sakamoto O, 2011, Pediatr Int 53(6):921-925. [summary-only]
- Summary says one Japanese female with compound heterozygous p.M14T and p.S200F variants, neonatal lactic acidosis, methylmalonic aciduria, and complex I deficiency.
- No verbatim quotes available.

**26028457**: Liu Y, 2016, Brain Dev 38(1):61-67. [summary-only, with the count confirmed by the title]
- Title confirms three Chinese patients and five novel SUCLG1 mutations. Summary adds ages 7 to 9 months, variants c.550G>A (p.G184S), c.751C>T (p.G251S), c.809A>C (p.L270W), c.961C>G (p.A321P), and c.826-2A>G, no significant leukocyte mtDNA depletion, mild complex I and V reductions, and treatment with cobalamin, folinate, L-carnitine, vitamins B1 and C, and CoQ10.
- No verbatim quotes available.

**27896121**: Landsverk ML, 2014, Mol Genet Metab Rep 1:451-454. [summary-only, title confirmed]
- Title: "A SUCLG1 mutation in a patient with mitochondrial DNA depletion and congenital anomalies." Summary adds a single US patient with congenital kidney and heart anomalies, a novel homozygous variant (not named), and a defective respiratory chain.
- No verbatim quotes available.

**29217198**: Maalej M, 2018, Biochem Biophys Res Commun 495(2):1730-1737. [summary-only, title confirmed]
- Title confirms two cases from a consanguineous family. Summary adds two siblings from Tunisia with c.41T>C (p.M14T), reduced leukocyte mtDNA, and hearing loss, lactic acidosis, hypotonia and methylmalonic aciduria. No treatment is mentioned.
- No verbatim quotes available.

**26475597**: Carrozzo R, 2016, J Inherit Metab Dis 39(2):243-252. [verbatim, from the first fetch]
- 71 patients (50 SUCLA2, 21 SUCLG1). 25 are newly reported: 20 SUCLA2 with 16 different mutations (9 novel) and 5 SUCLG1 missense (2 novel). The other 46 were previously reported.
- Median onset: 2 months for SUCLA2 and birth for SUCLG1. Median survival: 20 years for SUCLA2 and 20 months for SUCLG1. Survival to 20 years or more: 12% (SUCLA2) and 10% (SUCLG1).
- Hepatopathy: 38% of SUCLG1 cases, none of SUCLA2. Hypertrophic cardiomyopathy: 14% of SUCLG1 cases. Basal ganglia involvement: 69% (SUCLA2) and 80% (SUCLG1). Epilepsy was more frequent in SUCLA2.
- Muscle respiratory chain usually showed combined complex I and IV deficiency. Urinary methylmalonic acid was only marginally raised in 5 patients, but plasma methylmalonic acid was consistently raised.
- SUCLA2 variants include a homozygous whole-gene deletion, large deletions, and nonsense and missense changes. No HGVS notation is given. Founder variants are noted in the Faroe Islands and the Scandinavian population. No treatment is mentioned.
- Quotes: "Median survival was 20 years for SUCLA2 and 20 months for SUCLG1." / "Hypertrophic cardiomyopathy and liver involvement was exclusively found in patients with SUCLG1 mutations"

**17668387**: Ostergaard E, 2007 (year and journal as summarized). American Journal of Human Genetics. [summary-only]
- Summary says a homozygous 2-bp deletion in SUCLG1 caused fatal infantile lactic acidosis with onset on day one, combined respiratory chain deficiency, and mtDNA depletion. This is consistent with a family described in the verbatim abstract of 19526370, but I have not seen this record's own text.
- No verbatim quotes available.

**38073635**: Almudhry M, 2023, Front Neurol 14:1265115. [verbatim]
- Cross-sectional series of 5 patients with SUCLG1 or SUCLA2 variants, from two centres in Canada and India.
- All 5 presented in early infancy with movement disorder, psychomotor regression, developmental delay, hearing loss, or behavioural issues. All 5 had elevated methylmalonic acid metabolites, abnormal acylcarnitines and lactic acidaemia. Homozygous mutations were found in 4 patients and compound heterozygosity in 1.
- Conclusion: C3, C4DC and C5-OH acylcarnitines are also raised. No specific variants or treatments are named.
- Quotes: "Elevated methylmalonic acid metabolites, an abnormal acylcarnitine profile, and lactic acidemia were noted" / "pathogenic homozygous mutations in four subjects and compound heterozygosity in one subject"

**35762302**: Chen YM, 2022, Mol Genet Genomic Med 10(9):e2010. [verbatim]
- One infant from China with hypotonia, lactic acidosis, mild methylmalonic aciduria, hearing loss and psychomotor retardation.
- Compound heterozygous SUCLG1 variants: c.601A>G (p.R201G), exon 6, and c.871G>C (p.A291P), exon 8. Predicted to affect protein stability and mitochondrial translocation.
- mtDNA content was 68% lower than controls by qRT-PCR. No treatment is mentioned.
- Quote: "qRT-PCR showed 68% depletion of mtDNA content in proband as compared to controls."

**33230783**: Molaei Ramsheh S, 2020, Mol Biol Rep 47(12):9699-9714. [verbatim]
- Case of a 5-year-old boy from Iran with mitochondrial encephalomyopathy, plus a systematic review of published SUCLG1 cases (no counts given in the abstract).
- Novel homozygous missense variant chr2:84676796 A>T (hg19), causing Cys to Ser at position 60. The residue is conserved in mammals. mtDNA was quantified by qPCR, but no value is given. No treatment is mentioned.
- Quote: "We identified a novel, homozygote missense variant chr2: 84676796 A > T (hg19) in the SUCLG1 gene."

**30560055**: Finsterer J, 2019, Mol Genet Metab Rep 18:7. [verbatim]
- The record has no abstract. Only the title, keywords and affiliation are present, so there is nothing to paraphrase.
- Title: "Leigh-like syndrome with mild mtDNA depletion due to the SUCLG1 variant c.626C > T." Note that 30470562 gives c.626C>A for the same codon. I have not resolved this discrepancy.

**30470562**: Chinopoulos C, 2019, Mol Genet Metab 126(1):43-52. [verbatim]
- Fatal case of a female patient with SUCLG1 c.626C>A (p.Ala209Glu). The variant was heterozygous in genomic DNA and homozygous at the transcript level.
- Early neurometabolic disease with severe brain atrophy and dystonia. Death at 3.5 years. No SUCLG1 protein was detected by immunoblot. SUCLA2 and SUCLG2 were largely reduced. SUCLG2 mislocalised and mitochondria were fragmented.
- Fibroblasts showed loss of mitochondrial substrate-level phosphorylation and mild mtDNA depletion, with no change in respiratory chain activities. Oxygen consumption changed only with glutamine. Country is not stated. No treatment is mentioned.
- Quotes: "leading to death by the age of 3.5 years" / "Immunoblot analysis revealed no detectable levels of SUCLG1"

## B. Query: (SUCLA2 OR "succinyl-CoA ligase" OR "succinate-CoA ligase") AND ("nucleoside diphosphate kinase" OR NDPK)

hitCount 220. Only the first 6 results are readable in verbatim text, so I cannot give the top 10. None of the readable abstracts mention NDPK.

| # | PMID | Year | First author | Title (short) |
|---|---|---|---|---|
| 1 | 42741765 | 2026 | Alsadi MO | Normal neuroimaging in an infant with SUCLA2-related MTDPS5 |
| 2 | 42406156 | 2026 | Lee DC | Succinate and lactate as biomarkers of substrate-level phosphorylation |
| 3 | 39070054 | 2024 | Zhang X | Two novel SUCLA2 variants cause MTDPS-5 in two siblings |
| 4 | 41952999 | 2026 | Li Y | Ketones and succinate in myocardial hypertrophy and heart failure |
| 5 | 42997144 | 2026 | Guo S | Essential genes in Brucella abortus (not relevant) |
| 6 | 40967432 | 2025 | Ward AS | Compartmentalized thymidine phosphorylation by TK2 and CMPK2 |

Results 7 to 10 were cut off in the verbatim text, and the summary's list for them conflicts with it.

Most relevant abstracts (both SUCLA2-related):
- **42741765 (Alsadi, 2026, Oxf Med Case Rep)**: a male infant of consanguineous parents with hypotonia and global delay from 3 months. The initial MRI and newborn screen were normal. Exome sequencing found a homozygous likely pathogenic SUCLA2 variant, p.Met329Val. Clinical improvement followed a "mitochondrial cocktail". Author affiliations are in Syria and Jordan, but the patient's country is not stated.
- **39070054 (Zhang X, 2024, Front Neurol 15:1394150)**: two affected siblings from Chengdu, China, with a novel maternal nonsense variant c.1234C>T (p.Arg412*) and a paternal indel g.48569263-48571020del1758insATGA. Blood mtDNA content was below 33% of age-matched controls.

I did not search for Elpeleg 2005 or Kowluru 2002 specifically, so I cannot say whether they match this query.

## C. Query: SUCLG1 AND (mouse OR zebrafish OR yeast OR drosophila OR "C. elegans" OR iPSC OR fibroblast)

hitCount 898. Top 10 (lite records, full list returned, no truncation):

| # | PMID | Year | First author | Title (short) |
|---|---|---|---|---|
| 1 | 41655743 | 2026 | Hernandez-Lima MA | FICD AMPylation and ER stress across species |
| 2 | 42898631 | 2026 | Wu K | AT-RvD1 liposomes and the ANGPTL4-SUCLG1-propionate axis |
| 3 | 41827019 | 2026 | Choudhary D | Succinate supplementation in a BCARD syndrome model |
| 4 | 42764935 | 2026 | Zhu T | Elesclomol-mediated cuproptosis and cisplatin resistance |
| 5 | 42620795 | 2026 | Chen B | NSUN2 and metabolic reprogramming in cancer immune evasion |
| 6 | 42718820 | 2026 | Jiang H | NDUFS8 and SUCLG1 as biomarkers for mechanical asphyxia |
| 7 | 41991142 | 2026 | Yu X | SIRT4-mediated debutyrylation of SUCLG1 in HFpEF |
| 8 | 42033176 | 2026 | Liu Z | RNA sequencing resolves cryptic variants in mitochondrial disease |
| 9 | 40149709 | 2025 | Magro G | Leigh syndrome review |
| 10 | 41226312 | 2025 | Somai S | Mitochondrial DNA replication and disease, historical review |

The lite records do not show the organism or cell type used in each study, so I cannot confirm which hits use mouse, zebrafish, yeast, Drosophila, C. elegans, iPSC or fibroblast models. Most titles do not mention those systems at all. Only the top 10 are listed here; 15 more are in the result.

## Sources read
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:28358460%20OR%20EXT_ID:42187506%20OR%20EXT_ID:20693550%20OR%20EXT_ID:20197121%20OR%20EXT_ID:21093335%20OR%20EXT_ID:20227526%20OR%20EXT_ID:21639866%20OR%20EXT_ID:30470562%20OR%20EXT_ID:33230783%20OR%20EXT_ID:26028457%20OR%20EXT_ID:35762302%20OR%20EXT_ID:30560055%20OR%20EXT_ID:27896121%20OR%20EXT_ID:29217198%20OR%20EXT_ID:26475597%20OR%20EXT_ID:17668387%20OR%20EXT_ID:38073635&resultType=core&format=json&pageSize=25 (truncated, rest summarised)
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%28SUCLA2%20OR%20%22succinyl-CoA%20ligase%22%20OR%20%22succinate-CoA%20ligase%22%29%20AND%20%28%22nucleoside%20diphosphate%20kinase%22%20OR%20NDPK%29&resultType=core&format=json&pageSize=10 (truncated, rest summarised)
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=SUCLG1%20AND%20%28mouse%20OR%20zebrafish%20OR%20yeast%20OR%20drosophila%20OR%20%22C.%20elegans%22%20OR%20iPSC%20OR%20fibroblast%29&resultType=lite&format=json&pageSize=25

All 13 summary-only records now have verbatim abstracts. Quotes are under 125 characters and are exact. Two corrections to my earlier report:

- The earlier summary placed muscle among the organs for PMID 29217198 (Maalej). The verbatim abstract does not mention muscle.
- The earlier conflict I flagged for PMID 20227526 (Rivera) is resolved. The abstract says two newborns and a single novel mutation.

## A. Re-fetched batches (all verbatim)

**20693550**: Rouzier C, 2010, J Med Genet 47(10):670-676. Nice, France.
- Two unrelated patients with three novel SUCLG1 mutations. Patient 1 was severe from birth: compound heterozygous p.Pro170Arg (missense) and c.97+3G>C, which causes complete skipping of exon 1 in a minigene assay. SUCLG1 protein was absent from fibroblasts on western blot.
- Patient 2 had a milder, SUCLA2-like phenotype, was alive at 12 years, and had residual SUCLG1 protein.
- Conclusion: complete absence of SUCLG1 causes a very severe antenatal disorder. When SUCLG1 is absent, no SUCLA2 protein is found in fibroblasts.
- Treatment: none mentioned. Organs: fibroblasts (lab), antenatal manifestations.
- Quotes: "showed absence of SUCLG1 protein in fibroblasts" / "is still alive at 12 years of age"

**20197121**: Valayannopoulos V, 2010, Mitochondrion 10(4):335-341. Paris, France.
- Three new SUCLG1 patients plus a literature meta-analysis. No numbers beyond the three patients, no variants named, no treatment.
- Hallmarks: urinary methylmalonic acid and C4-DC carnitine, and basal ganglia MRI lesions. Muscle mtDNA depletion is not a constant finding, so diagnosis should not rely on it.
- Organs: basal ganglia, muscle.
- Quotes: "we described three new SUCLG1 patients and performed a meta-analysis of the literature" / "basal ganglia MRI lesions are the hallmarks of SCS defects"

**21093335**: Randolph LM, 2011, Mol Genet Metab 102(2):149-152. Children's Hospital Los Angeles, USA.
- One patient with fatal infantile lactic acidosis, a novel homozygous SUCLG1 mutation (not named in the abstract), and mtDNA depletion.
- Histological and enzymatic abnormalities in skeletal muscle. Prenatal MRI suggested the diagnosis. Molecular diagnosis was made at 2 weeks of age.
- Treatment: none mentioned.
- Quotes: "the confirmatory molecular diagnosis was established at 2 weeks of age" / "Histological and enzymatic abnormalities in skeletal muscle support the diagnosis"

## B. Batch B (verbatim)

**20227526**: Rivera H, 2010, Mitochondrion 10(4):362-368. Hospital Universitario 12 de Octubre, Madrid, Spain.
- Two apparently unrelated newborns with lethal lactic acidosis, multi-organ failure, and congenital malformations including interrupted aortic arch.
- Mild methylmalonic aciduria, combined respiratory chain deficiency, and marked muscle mtDNA depletion. One novel SUCLG1 mutation (not named in the abstract).
- The abstract says severity correlates more with muscle mtDNA content than with tissue distribution of the subunits. No treatment mentioned.
- Quotes: "two apparently unrelated newborns having lethal lactic acidosis" / "more correlated to the muscle mtDNA content than to the tissue distribution"

**21639866**: Sakamoto O, 2011, Pediatr Int 53(6):921-925. Tohoku University School of Medicine, Sendai, Japan.
- One Japanese female with neonatal-onset lactic acidosis and urinary methylmalonic acid.
- Complex I deficiency. Compound heterozygous p.M14T and p.S200F (no cDNA notation given).
- Organs: not specified. Treatment: none mentioned.
- Quotes: "the patient was a compound heterozygote for disease-causing mutations (p.M14T and p.S200F)" / "MRC complex I was deficient"

**26028457**: Liu Y, 2016, Brain Dev 38(1):61-67. Peking University First Hospital, Beijing, China.
- Three patients (two boys, one girl) hospitalised at 7 to 9 months with severe encephalomyopathy: psychomotor retardation, hypotonia, dystonia, athetoid movements, seizures, feeding problems, failure to thrive.
- Five novel SUCLG1 variants: c.550G>A (p.G184S), exon 5; c.751C>T (p.G251S), exon 7; c.809A>C (p.L270W), exon 7; c.961C>G (p.A321P), exon 8; c.826-2A>G (splicing), exon 9.
- Urinary methylmalonic acid mildly raised. Blood propionylcarnitine raised. No significant mtDNA depletion in leukocytes. Complex I reduced in two patients and complex V in one.
- Treatment: cobalamin, calcium folinate, L-carnitine, vitamins B1 and C, CoQ10, and nutritional support. The patients improved.
- Quotes: "Significant depletion of mtDNA was not observed in the peripheral leukocytes of the three patients" / "Five novel pathogenic mutations in SUCLG1 were identified."

## C. Batch C (verbatim)

**27896121**: Landsverk ML, 2014, Mol Genet Metab Rep 1:451-454. Baylor College of Medicine, Houston, TX, USA.
- One patient with fatal infantile lactic acidosis and multiple congenital anomalies, including renal and cardiac defects.
- Defective electron transport chain, mtDNA depletion, and a novel homozygous SUCLG1 mutation (not named in the abstract). No treatment mentioned.
- Quotes: "we describe a patient with fatal infantile lactic acidosis and multiple congenital anomalies" / "a novel homozygous mutation in the SUCLG1 gene"

**29217198**: Maalej M, 2018, Biochem Biophys Res Commun 495(2):1730-1737. University of Sfax and University of Sousse, Tunisia.
- Two Tunisian siblings from a consanguineous family with mitochondrial encephalomyopathy, hearing loss, lactic acidosis, hypotonia, psychomotor retardation and methylmalonic aciduria.
- c.41T>C (exon 1, homozygous), giving p.M14T (Met14Thr), in the mitochondrial targeting sequence. In silico analysis predicts altered stability and mitochondrial translocation.
- mtDNA copy number was reduced in peripheral blood leukocytes of both patients versus controls (no value given). No treatment mentioned.
- Organs: nervous system, inner ear, blood leukocytes.
- Quotes: "We report here, two Tunisian patients belonging to a consanguineous family" / "a decrease in mtDNA copy number was revealed by real time PCR in the peripheral blood leukocytes"

**17668387**: Ostergaard E, 2007, Am J Hum Genet 81(2):383-387. Rigshospitalet, Copenhagen, Denmark.
- A small consanguineous family with fatal infantile lactic acidosis, onset within the first day of life. Combined respiratory chain enzyme deficiency with mtDNA depletion.
- SNP homozygosity mapping showed homozygous regions on four chromosomes. Sequencing found a homozygous 2-bp deletion in SUCLG1.
- Proposed mechanism: mtDNA depletion is likely due to decreased mitochondrial NDPK activity, because NDPK cannot form a complex with SUCL. Family ethnicity not stated. No treatment mentioned.
- Quotes: "The mtDNA depletion is likely explained by decreased mitochondrial nucleoside diphosphate kinase (NDPK) activity" / "homozygous 2-bp deletion in SUCLG1"

## D. Batch D (verbatim)

**27484306**: Donti TR, 2016, Mol Genet Metab 119(1-2):68-74. Baylor College of Medicine, Houston, TX, USA.
- One 11-year-old with truncal ataxia, chorea, hypotonia, bilateral sensorineural hearing loss, and preserved cognition.
- Whole-exome sequencing found a known pathogenic SUCLG1 variant and a novel heterozygous missense variant of uncertain significance (not named in the abstract).
- Patient fibroblasts lacked SUCLG1 protein, with reduced SUCLA2 and SUCLG2. Succinyl-CoA ligase activity was essentially undetectable, with mtDNA depletion and respiratory defects. Wild-type SUCLG1 rescued the phenotype. No treatment mentioned.
- Quotes: "The patient's cells lack the SUCLG1 protein, with significantly reduced levels of SUCLA2 and SUCLG2 protein." / "These abnormal phenotypes are rescued upon ectopic expression of wild-type SUCLG1"

**24271779** (mouse model): Donti TR, 2014, Dis Model Mech 7(2):271-280. Baylor College of Medicine, Houston, TX, USA.
- A gene-trap screen in mouse embryonic stem cells identified a Sucla2 allele, Sucla2(SAβgeo). Homozygotes showed recessive lethality, mostly dying late in gestation (e18.5).
- mtDNA depletion of 20 to 60% in placenta, embryonic brain, heart and muscle at e17.5. No depletion in liver. Methylmalonic acid raised in embryonic brain.
- Sucla2-deficient mouse embryonic fibroblasts had 50% less mtDNA. Reintroducing Sucla2 restored mtDNA content. No HGVS notation is given.
- Quotes: "Sucla2(SAβgeo) homozygotes exhibited recessive lethality, with most mutants dying late in gestation (e18.5)" / "mtDNA content could be restored by reintroduction of Sucla2."

**27496549** (mouse models): Kacso G, 2016, Biochem J 473(20):3463-3485. Semmelweis University, Budapest, Hungary.
- Mice with one Sucla2 allele deleted, one Suclg2 allele deleted, and double heterozygotes.
- Sucla2 heterozygotes had reduced Sucla2 expression and ATP-forming activity. Cardiac Suclg2 expression and GTP-forming activity rose. Substrate-level phosphorylation was unchanged unless SUCL was also inhibited pharmacologically.
- mtDNA was moderately reduced and blood carnitine esters were significantly raised. Suclg2 heterozygotes showed no compensatory rise. Double heterozygotes showed a compensatory rise in Suclg2 and more marked mtDNA and carnitine changes. Succinate dehydrogenase activity increased.
- No numerical mtDNA values are given and no variants are named in HGVS.
- Quotes: "We generated mice lacking either one Sucla2 or Suclg2 allele." / "Sucla2 heterozygote mice exhibited tissue- and age-dependent decreases in Sucla2 expression"

## E. Query: "succinyl-CoA" AND "nucleoside diphosphate kinase" AND (mtDNA OR "mitochondrial DNA")

hitCount 67. Lite list of the first 15:

| # | PMID | Year | First author | Title (short) |
|---|---|---|---|---|
| 1 | 42741765 | 2026 | Alsadi MO | Normal neuroimaging in an infant with SUCLA2-related MTDPS5 |
| 2 | 42406156 | 2026 | Lee DC | Succinate and lactate as biomarkers of substrate-level phosphorylation |
| 3 | 41751576 | 2026 | Fogle KJ | Citric acid cycle and neurologic health in metabolic disease |
| 4 | 40967432 | 2025 | Ward AS | Compartmentalized thymidine phosphorylation by TK2 and CMPK2 |
| 5 | 39070054 | 2024 | Zhang X | Two novel SUCLA2 variants cause MTDPS-5 in two siblings |
| 6 | 40824221 | 2025 | MacVicar T | Transport and metabolism of mitochondrial nucleotides |
| 7 | 39482887 | 2024 | Lancaster MS | Sucla2 knock-out in skeletal muscle: mouse mitochondrial myopathy |
| 8 | 42545720 | 2026 | Taheri P | Computational modelling of lung mitochondrial respiration in hyperoxia |
| 9 | 41952999 | 2026 | Li Y | Ketones and succinate in myocardial hypertrophy |
| 10 | 36012783 | 2022 | Seccia R | Citrate regulates the yeast mitochondrial GDP/GTP carrier |
| 11 | 35762302 | 2022 | Chen YM | Novel compound heterozygous SUCLG1 variants and MTDPS9 |
| 12 | 37708895 | 2023 | Lee YT | Mitochondrial GTP metabolism controls reproductive aging in C. elegans |
| 13 | 38180572 | 2024 | Ferrucci V | PRUNE1 and NME/NDPK family proteins in cancer metastases |
| 14 | 37904651 | 2023 | Hu Q | SUCLG2 regulates mitochondrial dysfunction through succinylation |
| 15 | 35235001 | 2022 | Hiramatsu Y | Hereditary peripheral neuropathies from mitochondrial-related nuclear genes |

The most NDPK-relevant hit is 38180572, a review of NDPK family proteins in cancer, which I have not paraphrased. Items 1 and 5 are SUCLA2 cases already reported above.

## F. Elpeleg 2005 and Kowluru 2002

**15877282**: Elpeleg O, 2005, Am J Hum Genet 76(6):1081-1086. Shaare-Zedek Medical Center, Jerusalem, Israel. Found by exact-title search.
- Markedly decreased succinyl-CoA synthetase activity was found in muscle mitochondria of patients with encephalomyopathy and mtDNA depletion. A deleterious SUCLA2 mutation was the cause. No numbers, variants, or countries are given in the abstract.
- The authors propose that succinyl-CoA synthetase forms a complex with mitochondrial NDPK. A defect in the last step of mitochondrial dNTP salvage would then be a new cause of mtDNA depletion.
- Quotes: "Succinyl-CoA synthetase is invariably in a complex with mitochondrial nucleotide diphosphate kinase" / "a defect in the last step of mitochondrial dNTP salvage is a novel cause of the mtDNA depletion syndrome"

**11831846**: Kowluru A, Tannous M, Chen HQ, 2002, Arch Biochem Biophys 398(2):160-169. Wayne State University, Detroit, USA. The "Kowluru 2002" paper matching NDPK and succinyl-CoA synthase is this one.
- Localises mitochondrial NDPK (nm23-H4) in the pancreatic beta cell. NDPK was recovered in immunoprecipitates of mitochondria using anti-succinyl-CoA synthetase serum, suggesting the two stay complexed. Insulin-secreting cell work only, not patient data.
- Quotes: "suggesting that NDPK might remain complexed with SCS" / "We provide the first evidence for the localization of a mitochondrial isoform of the NDPK in the islet beta cell"

## G. Query: TITLE:"succinylation" AND (SUCLA2 OR "succinyl-CoA synthetase") AND (mitochondrial disease OR deficiency)

hitCount 33. Lite list of the first 15 (no SUCLA2-deficiency paper; the "Gut et al. 2020" you mentioned does not appear):

| # | PMID | Year | First author | Title (short) |
|---|---|---|---|---|
| 1 | 43105567 | 2026 | Duan Y | Succinylation in lung cancer |
| 2 | 41891977 | 2026 | Xiong Y | Succinylation in diabetes and complications (review) |
| 3 | 42711924 | 2026 | Meng N | SIRT7-mediated H2BK120 succinylation in sepsis cognitive dysfunction |
| 4 | 40865948 | 2025 | Cong Y | Succinylation-encoded metabolic codes (review) |
| 5 | 41872972 | 2026 | Liu W | Succinate and succinylation in cardiovascular disease (review) |
| 6 | 41828762 | 2026 | Liu D | Succinylation in cancer metabolism and epigenetics (review) |
| 7 | 41476741 | 2025 | Chai F | Lysine succinylation in neurodegenerative disorders (review) |
| 8 | 41260100 | 2025 | Mu F | Lysine succinylation in cardiovascular disease (review) |
| 9 | 37619563 | 2023 | Ibrahim L | Succinylation of a KEAP1 sensor lysine promotes NRF2 activation |
| 10 | 37904651 | 2023 | Hu Q | SUCLG2 regulates mitochondrial dysfunction through succinylation |
| 11 | 35115046 | 2022 | Zhang J | Mitochondrial protein succinylation against oxidative stress in cancer |
| 12 | 42402603 | 2026 | Shi M | TCA-controlled histone succinylation and IDH3B in AML |
| 13 | 34913133 | 2021 | Ma Q | Glutaminase succinylation |
| 14 | 42183207 | 2026 | Xie P | Succinylation in cancer immunotherapy (review) |
| 15 | 42107084 | 2026 | Jing YP | H3K14 and H3K23 succinylation in insect metamorphosis |

Most relevant:
- **37904651 (Hu Q, 2023, Adv Sci 10(35))**: in lung adenocarcinoma cells, SUCLG2 loss raised succinylation of mitochondrial proteins, reduced key enzyme activity or stability, and impaired mitochondrial function. SUCLG2 is itself succinylated on Lys93, which increases its stability. SIRT5 removes this succinylation, and TRIM21 then drives ubiquitination and degradation. No patient or animal data are described. Quotes: "SUCLG2 itself is also succinylated on Lys93, and this succinylation enhances its protein stability" / "Sirtuin 5 (SIRT5) desuccinylates SUCLG2 on Lys93"
- **35115046 (Zhang J, 2022, Mil Med Res)**: a letter with no abstract text in the record (only affiliations), so there is nothing to paraphrase.

## Sources read
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:20693550%20OR%20EXT_ID:20197121%20OR%20EXT_ID:21093335&resultType=core&format=json&pageSize=3
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:20227526%20OR%20EXT_ID:21639866%20OR%20EXT_ID:26028457&resultType=core&format=json&pageSize=3
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:27896121%20OR%20EXT_ID:29217198%20OR%20EXT_ID:17668387&resultType=core&format=json&pageSize=3
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:27484306%20OR%20EXT_ID:24271779%20OR%20EXT_ID:27496549&resultType=core&format=json&pageSize=3
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%22succinyl-CoA%22%20AND%20%22nucleoside%20diphosphate%20kinase%22%20AND%20%28mtDNA%20OR%20%22mitochondrial%20DNA%22%29&resultType=lite&format=json&pageSize=15
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE:%22succinylation%22%20AND%20%28SUCLA2%20OR%20%22succinyl-CoA%20synthetase%22%29%20AND%20%28%22mitochondrial%20disease%22%20OR%20deficiency%29&resultType=lite&format=json&pageSize=15
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE:%22Deficiency%20of%20the%20ADP-forming%20succinyl-CoA%20synthase%20activity%20is%20associated%20with%20encephalomyopathy%20and%20mitochondrial%20DNA%20depletion%22&resultType=core&format=json&pageSize=3
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=AUTH:%22Kowluru%22%20AND%20%28SUCL%20OR%20%22succinyl-CoA%22%20OR%20%22succinate-CoA%22%29&resultType=core&format=json&pageSize=5
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:37904651%20OR%20EXT_ID:35115046&resultType=core&format=json&pageSize=2

# SUCLG1-Related Mitochondrial DNA Depletion Syndrome (MTDPS9): Research Report

**Scope and how the evidence was gathered.** This report covers the disease with MONDO:0009504 and OMIM:245400. It is caused by biallelic variants in **SUCLG1**, which codes for the α-subunit of succinyl-CoA ligase. It is not the SUCLA2 disorder, MTDPS5 (OMIM:612073), although the two look clinically similar and are often reviewed together.

Direct access to NCBI (PubMed, PMC, GeneReviews and ClinVar pages) was blocked by the proxy in this session. The evidence below comes from:
- Europe PMC REST records (abstracts and metadata, read as paraphrase plus short verbatim quotes);
- web-search excerpts of GeneReviews, MedlinePlus and NCBI Gene.

Quotes in quotation marks are exact abstract text as returned by Europe PMC. ClinVar, gnomAD, HPO annotation files, MGI/ZFIN and ClinicalTrials.gov could not be queried directly. Statements that depend on them are marked **[not retrieved]**. Ontology IDs offered as suggestions (HPO, GO, CL, UBERON, CHEBI, NCIT) were not checked against the ontologies in this session and should be confirmed before use.

---

## 1. Disease information

**Overview.** SUCLG1-related mtDNA depletion syndrome is an autosomal recessive mitochondrial disorder of the tricarboxylic acid (TCA) cycle enzyme succinyl-CoA ligase (SUCL; also called succinyl-CoA synthetase, SCS). It usually presents at or before birth with:
- lactic acidosis;
- hypotonia, muscle atrophy and feeding difficulty;
- encephalomyopathy with basal ganglia lesions;
- sensorineural hearing loss;
- mild methylmalonic aciduria (MMA);
- mtDNA depletion.

Hepatopathy and hypertrophic cardiomyopathy occur in a subset. The most severe form is fatal infantile lactic acidosis (FILA) with death in the first days of life.

GeneReviews (El-Hattab & Scaglia, first posted 30 March 2017; PMID 28358460, NBK425223) states: "Life span is shortened, with median survival of 20 months." MedlinePlus describes it as "an inherited disorder that affects the early development of the brain. Signs and symptoms typically appear soon after birth. Most affected children develop severe brain dysfunction and muscle weakness" ([MedlinePlus](https://medlineplus.gov/genetics/condition/suclg1-related-mitochondrial-dna-depletion-syndrome)).

**Identifiers**

| Resource | ID | Status |
|---|---|---|
| MONDO | MONDO:0009504 | given in the template |
| OMIM (phenotype) | 245400, MTDPS9 | given in the template |
| OMIM (gene) | 611224 | confirmed via NCBI Gene ([NCBI Gene 8802](https://www.ncbi.nlm.nih.gov/gene/8802)) |
| Orphanet | ORPHA:1933, "Mitochondrial DNA depletion syndrome, encephalomyopathic form with methylmalonic aciduria" | see note 1 |
| MedGen | 413170 (the encephalomyopathic/MMA form) | see note 2 |
| ICD-10 | E88.4 (mitochondrial metabolism disorders) is the probable code | not confirmed: the PhenoDis/Orphanet mirror has an empty ICD-10 field |
| ICD-11 / MeSH | no disease-specific entries | [not retrieved] |

1. Several sources give ORPHA:1933, but this Orphanet entity appears to group the SUCLA2 and SUCLG1 forms together ([PhenoDis](https://mips.helmholtz-muenchen.de/phenodis/disease/show/1740); [NORD/Mondo](https://rarediseases.org/mondo-disease/mitochondrial-dna-depletion-syndrome-encephalomyopathic-form-with-methylmalonic-aciduria/)).
2. MedGen 413170 appeared in search results only ([MedGen](https://ncbi.nlm.nih.gov/medgen/413170)).

**Synonyms:**
- mitochondrial DNA depletion syndrome 9 (encephalomyopathic type with methylmalonic aciduria), MTDPS9;
- succinate-CoA ligase deficiency;
- SUCLG1 deficiency;
- succinyl-CoA ligase deficiency;
- fatal infantile lactic acidosis with mtDNA depletion (the FILA end of the spectrum).

Sources: [Patient.info](https://patient.info/genetics/condition/suclg1-related-mitochondrial-dna-depletion-syndrome); PMID 17668387.

**Source of evidence.** Almost all knowledge comes from published case reports and small series of individual patients, plus aggregated reviews:
- GeneReviews (29 SUCLG1 patients);
- Carrozzo et al. 2016 (21 SUCLG1 patients among 71 with SUCL deficiency; PMID 26475597);
- Valayannopoulos et al. 2010 meta-analysis (PMID 20197121);
- Zhang et al. 2026 review of Chinese cases (n=13; PMID 42187506).

There is no registry or EHR-based dataset. MedlinePlus cites about 40 reported individuals.

---

## 2. Etiology

**Causal factors**
- **Genetic, and the only established cause:** biallelic pathogenic variants in *SUCLG1* (2p11.2). The first report, Ostergaard et al. 2007 (PMID 17668387), found a "homozygous 2-bp deletion in SUCLG1" in a small consanguineous family with FILA. That family had "combined respiratory-chain enzyme deficiency associated with mitochondrial DNA (mtDNA) depletion."
- **Mechanism:** loss of SUCL α-subunit. Because the α-subunit is shared by the ADP-forming (SUCLA2) and GDP-forming (SUCLG2) enzymes, both enzymes are lost. This leads to a block at succinyl-CoA → succinate, loss of substrate-level phosphorylation, buildup of succinyl-CoA/methylmalonyl-CoA, and mtDNA depletion (see section 6).

**Genetic risk factors**
- Biallelic loss-of-function genotype; consanguinity (PMIDs 17668387, 29217198).
- **Residual protein as the main severity determinant:** Rouzier et al. 2010 (PMID 20693550) reported that complete absence of SUCLG1 protein causes a "very severe antenatal" phenotype. A patient with residual protein had a milder, SUCLA2-like course and "is still alive at 12 years of age."
- **Recurrent variants in China:** c.826-2A>G was the most frequent variant (4 of 13 children), followed by c.550G>A (PMID 42187506).
- Modifier genes: none identified.

**Environmental risk factors:** none established. It is a monogenic disorder.

**Protective factors:** no genetic or environmental protective factors are known. Residual SUCLG1 protein (hypomorphic alleles) is linked to milder disease (PMID 20693550).

**Gene-environment interactions:** none documented. A theoretical point, not studied in SUCLG1 patients: as in other mitochondrial disorders, catabolic stress such as intercurrent infection may cause metabolic decompensation. GeneReviews lists antibiotics and chest physiotherapy among supportive measures (PMID 28358460).

---

## 3. Phenotypes

Frequencies come from GeneReviews (n=29), Carrozzo 2016 (SUCLG1 n=21) and individual reports. Onset is typically neonatal; Carrozzo reports a median onset of birth for SUCLG1. The course is progressive and severe.

| Phenotype | Suggested HPO term | Frequency / characteristics | Source |
|---|---|---|---|
| Lactic acidosis / lactic acidemia | HP:0003128 Lactic acidosis | Most patients; neonatal; can be fatal (FILA) | PMID 28358460; 17668387; 38073635 ("Elevated methylmalonic acid metabolites, an abnormal acylcarnitine profile, and lactic acidemia were noted" in 5/5) |
| Hypotonia | HP:0001252 | >50%, "most affected newborns" | PMID 28358460; 26028457 |
| Muscle atrophy | HP:0003202 | >50% | PMID 28358460 |
| Feeding difficulties / failure to thrive | HP:0011968; HP:0001508 | >50% | PMID 28358460; 26028457 |
| Developmental delay / psychomotor retardation / cognitive impairment | HP:0001263; HP:0100543 | >50% | PMID 28358460; 42187506 |
| Growth retardation | HP:0001510 | Common | PMID 28358460; 42187506 |
| Sensorineural hearing loss | HP:0000407 | Common | PMID 28358460; 29217198; 27484306; 35762302 |
| Dystonia / hyperkinetic movements (chorea, athetosis) | HP:0001332; HP:0002072; HP:0002305 | Common | PMID 26028457; 27484306; 30470562 |
| Hypertonia | HP:0001276 | Subset | PMID 28358460 |
| Ataxia (truncal) | HP:0002078 | Rare, in milder cases | PMID 27484306 |
| Seizures / epilepsy | HP:0001250 | Subset; less frequent than in SUCLA2 | PMID 26475597; 26028457 |
| Basal ganglia T2 hyperintensities (Leigh-like) | HP:0002134 | 80% of SUCLG1 | PMID 26475597; 20197121 |
| Cerebral atrophy | HP:0002059 | ~30% | GeneReviews (search excerpt); PMID 30470562 |
| Leukoencephalopathy | HP:0002352 | ~20% | GeneReviews (search excerpt) |
| Hepatopathy / liver failure | HP:0001392; HP:0001399 | 38% of SUCLG1 (0% in SUCLA2) | PMID 26475597; 20453710 |
| Hypertrophic cardiomyopathy | HP:0001639 | 14% of SUCLG1 | PMID 26475597 |
| Congenital anomalies (interrupted aortic arch, renal/cardiac defects) | HP:0011611; HP:0000077 | Rare, FILA cases | PMID 20227526; 27896121 |
| Methylmalonic aciduria (mild) | HP:0012120 | Nearly universal; urine may be only marginally raised | PMID 26475597 |
| Elevated plasma methylmalonic acid | HP:0003217 | Consistent | PMID 26475597 |
| Elevated C4-dicarboxylic (methylmalonyl/succinyl) carnitine; elevated C3 | HP:0003649 (abnormal acylcarnitine) | Hallmark | PMID 20197121; 38073635 |
| Raised CSF lactate | HP:0002490 | Common | PMID 42187506 |
| Reduced mtDNA content in muscle/tissues | HP:0012097 (or closest term) | Inconsistent: depletion "not a constant finding" | PMID 20197121; 26028457 |
| Combined respiratory chain deficiency (complexes I, III, IV) | HP:0011925 (or closest term) | Common in muscle | PMID 17668387; 20227526; 21639866 |
| Behavioral problems (milder cases) | HP:0000708 | Rare | PMC6498818 (search excerpt only) |

Additional numbers:
- **Muscle mtDNA:** GeneReviews gives a range of 15–50% of controls (search excerpt).
- **Plasma MMA:** "elevated in all affected children and ranges from 1 to 10 mmol/L (normal <0.3 mmol/L)" (GeneReviews excerpt).

**Quality-of-life impact:** severe. Most children have profound motor and cognitive disability, need tube feeding, and are deaf. No EQ-5D, SF-36 or PedsQL data have been published **[not retrieved / none found]**.

---

## 4. Genetic and molecular information

**Gene:** *SUCLG1*, succinate-CoA ligase GDP/ADP-forming subunit alpha.
- HGNC:11449; NCBI Gene 8802; OMIM 611224; 2p11.2.
- GRCh38 coordinates: NC_000002.12:84423528–84459280 (minus strand).
- Aliases: GALPHA, SUCLA1.

Sources: [NCBI Gene](https://www.ncbi.nlm.nih.gov/gene/8802); [LOVD](https://databases.lovd.nl/shared/genes/SUCLG1).

The protein is the α-subunit shared by both SUCL isoenzymes. It pairs with SUCLA2 (β, ADP-forming) or SUCLG2 (β, GDP-forming). Function per NCBI Gene: "catalyzes the conversion of succinyl CoA and ADP or GDP to succinate and ATP or GTP".

**Published pathogenic variants (examples)**

| Variant | Type | Context | PMID |
|---|---|---|---|
| Homozygous 2-bp deletion | Frameshift | FILA, consanguineous family | 17668387 |
| c.40A>T p.(Met14Leu), homozygous | Missense, mitochondrial targeting sequence | Hepatoencephalomyopathy (neonatal lactic acidosis, later liver failure, myopathy, Leigh) | 20453710 |
| c.41T>C p.(Met14Thr), homozygous | Missense, mitochondrial targeting sequence | Two Tunisian siblings | 29217198 |
| p.Met14Thr + p.Ser200Phe | Compound heterozygous missense | Japanese female, neonatal onset | 21639866 |
| p.Pro170Arg + c.97+3G>C | Missense + splice (exon 1 skipping in a minigene assay) | Severe antenatal case, no protein | 20693550 |
| c.550G>A p.(Gly184Ser); c.751C>T p.(Gly251Ser); c.809A>C p.(Leu270Trp); c.961C>G p.(Ala321Pro); c.826-2A>G | Missense / splice-acceptor | 3 Chinese patients | 26028457 |
| c.601A>G p.(Arg201Gly) + c.871G>C p.(Ala291Pro) | Compound heterozygous missense | Chinese infant; 68% mtDNA depletion | 35762302 |
| c.626C>A p.(Ala209Glu) | Missense; heterozygous in gDNA but homozygous at the transcript level | Death at 3.5 y | 30470562 |
| chr2:84676796A>T (hg19), p.Cys60Ser | Missense | 5-year-old Iranian boy | 33230783 |
| Other Chinese-cohort variants: c.713T>C, c.916G>T, c.619T>C, c.980dupT, c.40A>G, c.142C>T, c.721_722delGA | Missense / frameshift | Chinese review cohort | 42187506 |

Notes:
- A letter reports the p.Ala209 variant as c.626C>T, which conflicts with c.626C>A in PMID 30470562 (PMID 30560055; unresolved).
- Overall variant classes are missense (the most common), frameshift, splice-site, and small indels. No whole-gene deletions are reported for SUCLG1. Large deletions are described in SUCLA2 (PMID 26475597).
- **ACMG classification / ClinVar counts:** **[not retrieved]**.
- **Allele frequencies (gnomAD):** **[not retrieved]**.
- All variants are germline. There are no somatic disease associations. Somatic and expression changes of SUCLG1 in leukaemia are a separate oncology topic (PMIDs 38649537, 40811057).
- **Functional consequence: loss of function.** Patient fibroblasts lack SUCLG1 protein and secondarily lose SUCLA2 and SUCLG2 (PMIDs 20693550, 27484306, 30470562). Donti 2016: "The patient's cells lack the SUCLG1 protein, with significantly reduced levels of SUCLA2 and SUCLG2 protein." Chinopoulos 2019: mutated SUCLG1 causes SUCLG2 to mislocalise and mitochondria to fragment.
- **Genotype-phenotype correlation:** residual protein correlates with milder disease (PMID 20693550). The 2026 Chinese review found "No significant correlation was found between genotype and phenotype" (PMID 42187506). Rivera 2010 found severity "more correlated to the muscle mtDNA content than to the tissue distribution" of SUCL subunits (PMID 20227526).
- **Modifier genes:** none known. **Epigenetic changes:** none described in patients. **Chromosomal abnormalities:** none reported.

---

## 5. Environmental information

No environmental, lifestyle or infectious causes are known. This is a purely genetic disorder. Intercurrent illness is a plausible trigger for decompensation (an inference from general mitochondrial disease practice; not studied specifically).

---

## 6. Mechanism and pathophysiology

**Causal chain**

1. Biallelic *SUCLG1* loss-of-function variants **result in** absent or reduced SUCLG1 (α) protein in the mitochondrial matrix (demonstrated: PMIDs 20693550, 27484306, 30470562).
2. Loss of α-subunit **leads to** secondary loss or instability of both β-subunits, SUCLA2 and SUCLG2. Both the ATP-forming and GTP-forming SUCL activities are lost in all tissues. This explains why SUCLG1 disease is more severe and multisystemic (liver, heart) than SUCLA2 disease, which mainly affects brain and muscle (demonstrated in fibroblasts: PMIDs 27484306, 20693550; the tissue-distribution explanation is inferred: PMID 26475597).
3. Loss of SUCL **leads to** a block in the TCA cycle at succinyl-CoA → succinate, with loss of mitochondrial substrate-level phosphorylation (demonstrated in fibroblasts: PMID 30470562; succinate/lactate proposed as biomarkers of substrate-level phosphorylation in PMID 42406156, title only).
   - **3a. Metabolic branch:** succinyl-CoA accumulates and is converted back to methylmalonyl-CoA by methylmalonyl-CoA mutase working in reverse. This **results in** mild methylmalonic aciduria, raised methylcitrate, and C4-DC (methylmalonyl/succinyl) carnitine plus C3 carnitine (PMIDs 18392745, 20197121, 38073635; the reverse-mutase step is inferred).
   - **3b. Nucleotide branch:** SUCL normally forms a complex with mitochondrial nucleoside diphosphate kinase (NDPK/NME4). Losing the complex **leads to** less dNTP salvage in mitochondria. Ostergaard 2007: "The mtDNA depletion is likely explained by decreased mitochondrial nucleoside diphosphate kinase (NDPK) activity" (proposed, PMID 17668387). Supporting evidence: Elpeleg 2005, "Succinyl-CoA synthetase is invariably in a complex with mitochondrial nucleotide diphosphate kinase" (PMID 15877282), and NDPK co-immunoprecipitated with SCS in β-cell mitochondria (PMID 11831846). This step is mechanistically plausible but not fully proven in SUCLG1 patients.
4. The dNTP imbalance **leads to** impaired mtDNA replication and mtDNA depletion. Depletion was demonstrated in muscle and fibroblasts and rescued by wild-type SUCLG1 (PMID 27484306). In the analogous Sucla2 mouse it was rescued by restoring Sucla2 (PMID 24271779). Depletion is variable and sometimes absent (PMIDs 20197121, 26028457).
5. mtDNA depletion **results in** too few mtDNA-encoded subunits. This causes combined respiratory chain deficiency (complexes I, III, IV; sometimes V) and impaired OXPHOS (PMIDs 17668387, 20227526, 21639866, 26028457).
6. Steps 3 and 5 together **lead to** an energy deficit and a shift to glycolysis, which **results in** lactic acidosis (blood and CSF) and multi-organ failure in FILA (PMIDs 17668387, 21093335, 20227526).
7. The energy deficit in high-demand tissues **leads to** the clinical picture (inferred tissue vulnerability):
   - basal ganglia neurons → Leigh-like lesions, dystonia, developmental regression (PMID 26475597: 80% basal ganglia involvement);
   - cochlear hair cells → sensorineural hearing loss;
   - skeletal muscle → hypotonia and atrophy;
   - hepatocytes → hepatopathy (38%);
   - cardiomyocytes → hypertrophic cardiomyopathy (14%).
8. **Possible additional branch (hypothesis only):** accumulated succinyl-CoA may cause abnormal protein lysine succinylation. This has been shown for SUCLG1 deficiency in leukaemia cells, where SUCLG1 loss increased histone succinylation (PMID 40811057, title only) and POLRMT succinylation (PMID 38649537). It has not been studied in patient tissues.

**Checklist detail**
- **Pathways:** TCA cycle (KEGG hsa00020; Reactome "Citric acid cycle (TCA cycle)"); propionate metabolism (KEGG hsa00640); mitochondrial nucleotide salvage; oxidative phosphorylation.
- **Suggested GO terms:**
  - GO:0006099 tricarboxylic acid cycle; GO:0006104 succinyl-CoA metabolic process; GO:0004775 succinate-CoA ligase (ADP-forming) activity; GO:0004776 succinate-CoA ligase (GDP-forming) activity;
  - GO:0000002 mitochondrial genome maintenance; GO:0006264 mitochondrial DNA replication; GO:0006119 oxidative phosphorylation; GO:0009142 nucleoside triphosphate biosynthetic process.
- **Suggested cell types (CL):** neuron (CL:0000540), skeletal muscle fibre (CL:0008002), hepatocyte (CL:0000182), cardiac muscle cell (CL:0000746), cochlear hair cell (CL:0000202), fibroblast (CL:0000057, the diagnostic cell).
- **Protein dysfunction:** loss of function, unstable heterodimer, and mitochondrial mistargeting. Met14 variants lie in the mitochondrial targeting sequence and are predicted to affect translocation (PMID 29217198).
- **Metabolites (suggested CHEBI terms):** methylmalonic acid (CHEBI:30860), succinyl-CoA (CHEBI:15380), lactate (CHEBI:24996), methylcitric acid, C4-dicarboxylic carnitine.
- **Immune involvement:** none intrinsic.
- **Molecular profiling, transcriptomics, single-cell, CRISPR screens:** none disease-specific found **[not retrieved]**.

---

## 7. Anatomical structures affected

- **Primary organs (suggested UBERON terms):**
  - brain, especially basal ganglia (UBERON:0000955, UBERON:0002420);
  - skeletal muscle (UBERON:0001134);
  - inner ear/cochlea (UBERON:0001844);
  - liver (UBERON:0002107);
  - heart (UBERON:0000948).
- **Secondary involvement:** multi-organ failure in FILA. Congenital cardiac anomalies (interrupted aortic arch) and renal anomalies have been reported (PMIDs 20227526, 27896121).
- **Body systems:** nervous, muscular, auditory, hepatic, cardiovascular, metabolic.
- **Subcellular (suggested GO cellular-component terms):** mitochondrial matrix (GO:0005759); succinate-CoA ligase complex (GO:0009361 / GO:0042709); mitochondrial nucleoid (GO:0042645).
- **Laterality:** bilateral and symmetric. Hearing loss is bilateral (PMID 27484306), and basal ganglia lesions are symmetric.

---

## 8. Temporal development

- **Onset:** median at birth for SUCLG1, with a range from the prenatal period to age 1 year (PMID 26475597; GeneReviews).
  - Prenatal MRI has suggested the diagnosis (PMID 21093335).
  - Some series report onset at 7–9 months (PMID 26028457).
- **Onset pattern:** acute neonatal metabolic acidosis in FILA; otherwise subacute infantile onset of hypotonia and developmental delay.
- **Course:** progressive.
  - **FILA:** death within days. "Infants with fatal infantile lactic acidosis typically only survive for a few days after birth" (GeneReviews excerpt).
  - **Encephalomyopathic form:** death in infancy or childhood; median survival 20 months.
  - **Rare milder course:** survival into adolescence, with preserved cognition and ataxia/chorea (PMIDs 20693550, 27484306).
- **Remission:** none spontaneous. Some Chinese patients "improved" on vitamin cofactor therapy (PMIDs 26028457, 42187506; uncontrolled).
- **Critical period:** the neonatal period, when metabolic decompensation is most dangerous.

---

## 9. Inheritance and population

- **Inheritance:** autosomal recessive. Sibling risk is 25% affected and 50% carrier (PMID 28358460).
- **Penetrance:** presumed complete for biallelic null alleles. **Expressivity:** variable, ranging from FILA to survival past 12 years.
- **Anticipation / germline mosaicism:** not reported. One apparent case of transcript-level homozygosity despite genomic heterozygosity (PMID 30470562) suggests checking for allelic imbalance or a second hidden variant.
- **Consanguinity:** frequent in reported families (Denmark, Tunisia; PMIDs 17668387, 29217198).
- **Prevalence:** unknown, very rare. About 29 patients in GeneReviews and about 40 per MedlinePlus. Orphanet prevalence **[not retrieved]**.
- **Geographic distribution:** cases reported from Denmark/Scandinavia, France, Spain, the USA, Japan, China, Tunisia, Iran, India and Canada (PMIDs above; 38073635).
  - The Faroese founder variant is in **SUCLA2**, not SUCLG1 (PMID 26475597 mentions Faroese/Scandinavian founder variants in the SUCLA2 context).
  - c.826-2A>G recurs in Chinese patients (PMID 42187506).
- **Carrier frequency / gnomAD:** **[not retrieved]**.
- **Sex ratio:** no sex bias is expected; not formally reported.

---

## 10. Diagnostics

**Diagnostic standard.** GeneReviews: "The diagnosis of SUCLG1-related mtDNA depletion syndrome is established in a proband by the identification of biallelic pathogenic variants in SUCLG1 on molecular genetic testing."

**Biochemistry**
- Plasma lactate is raised; CSF lactate and pyruvate are raised.
- Plasma MMA is raised in all patients (1–10 mmol/L); urine MMA is mildly raised. Urine MMA can be only marginally elevated, so plasma MMA is more reliable (PMID 26475597).
- Urinary methylcitrate is raised.
- Acylcarnitines: raised C4-DC (methylmalonyl/succinyl-carnitine), C3 and C5-OH (PMIDs 20197121, 38073635). The Almudhry case series explicitly proposes MMA as a biochemical marker of MTDPS in children with developmental delay and movement disorders (PMID 38073635).

**Imaging**
- Brain MRI: bilateral basal ganglia T2 hyperintensities (80%), cerebral atrophy, leukoencephalopathy.
- MR spectroscopy may show a lactate peak (general mitochondrial-disease inference).
- Echocardiography to look for HCM; hepatic ultrasound.

**Other tests**
- Audiology: ABR (auditory brainstem response) for sensorineural hearing loss.
- Muscle biopsy: combined complex I+IV or I+III+IV deficiency; mtDNA content 15–50% of controls by qPCR. Depletion may be absent in leukocytes or muscle (PMIDs 20197121, 26028457).
- Fibroblasts: SUCL enzyme activity, western blot for SUCLG1/SUCLA2/SUCLG2, and mtDNA content (PMIDs 20693550, 27484306).

**Genetic testing**
- Recommended: a multigene mtDNA-depletion or mitochondrial panel, or exome/genome sequencing. Exome sequencing has identified variants in several reports (PMIDs 27484306, 33230783).
- GeneReviews warns that some MTDPS panels may omit SUCLG1, and that SUCLG1 and SUCLA2 phenotypes "are difficult to distinguish."
- RNA studies help with splice variants (minigene assay, PMID 20693550; RNA-seq for cryptic variants, PMID 42033176, title only).
- CMA, karyotype and FISH: not indicated.
- mtDNA sequencing is not diagnostic, but mtDNA copy number is.

**Differential diagnosis** (distinguishing features)
- **SUCLA2-MTDPS5:** no hepatopathy or HCM, longer survival (median 20 y), more epilepsy (PMID 26475597).
- Other MMA disorders:
  - mut0/MMUT, cblA/B: much higher MMA, no mtDNA depletion;
  - cobalamin C: raised homocysteine.
- Other MTDPS genes: *POLG, DGUOK, MPV17, TK2, RRM2B, FBXL4* (FBXL4 also causes lactic acidosis and encephalopathy).
- Leigh syndrome due to other genes (PMID 36675121 lists SUCLG1 among Leigh genes).
- Pyruvate dehydrogenase deficiency.

**Screening.** Newborn screening tandem MS may detect raised C4-DC or C3 carnitine. However, a SUCLA2 case had a normal newborn screen (PMID 42741765), so sensitivity is uncertain. Carrier and cascade testing are possible once familial variants are known.

---

## 11. Outcome and prognosis

**Survival**
- Median 20 months for SUCLG1 vs 20 years for SUCLA2: "Median survival was 20 years for SUCLA2 and 20 months for SUCLG1" (PMID 26475597).
- 10% of SUCLG1 patients survived to ≥20 years.
- Two-thirds (14/21) died in childhood, 5 of them as neonates (GeneReviews excerpt).
- FILA: death within days.
- In the Chinese cohort, 2 of 13 died (PMID 42187506).

**Morbidity:** severe psychomotor disability, deafness, feeding dependence, and movement disorder.

**Complications:** metabolic crises, respiratory infections or aspiration, liver failure, cardiomyopathy, and seizures.

**Prognostic factors**
- Absence of residual SUCLG1 protein → worse (PMID 20693550).
- Degree of muscle mtDNA depletion → correlates with severity (PMID 20227526).
- Neonatal or antenatal onset → worse.

**Validated QoL instruments or prognostic biomarkers:** none.

---

## 12. Treatment

There is **no disease-modifying therapy**. Management is supportive (GeneReviews, PMID 28358460):
- physical therapy;
- nutrition, including tube or gastrostomy feeding;
- chest physiotherapy and antibiotics for respiratory infections;
- anti-seizure medication;
- hearing aids or cochlear implant evaluation (standard practice);
- management of cardiomyopathy and hepatopathy.

**Vitamin and cofactor "mitochondrial cocktails" (uncontrolled observations):**
- Liu 2016: cobalamin, calcium folinate, L-carnitine, vitamins B1 and C, CoQ10 and nutritional support; patients "improved" (PMID 26028457).
- Zhang 2026: "All 13 children were treated with vitamin B complex and coenzyme Q10"; 11 of 13 survived or improved (PMID 42187506).

**Suggested NCIT intervention terms:** Coenzyme Q10 (C1026); Levocarnitine (C61803); Cyanocobalamin / hydroxocobalamin; Thiamine; Folinic acid (leucovorin, C607); Enteral nutrition / gastrostomy; Physical therapy (C15449). These codes were not verified.

**Agents to avoid:** valproate is generally avoided in mitochondrial disease. A GeneReviews statement specific to SUCLG1 was **[not retrieved]**.

**Pharmacogenomics:** none.

**Advanced therapies:**
- No gene, cell or RNA therapy for SUCLG1 exists.
- Deoxynucleoside therapy has been tried in TK2 deficiency, but there are no SUCLG1 data.
- Succinate supplementation was tested in a different model (BCARD; PMID 41827019, title only) and is not established for SUCLG1.
- Liver transplantation for SUCLG1 has not been reported **[none found]**.

**Clinical trials:** ClinicalTrials.gov **[not retrieved]**. No SUCLG1-specific NCT trials were identified.

---

## 13. Prevention

- **Primary prevention:** genetic counseling. Carrier testing of relatives, prenatal diagnosis (CVS or amniocentesis) and preimplantation genetic testing are possible once familial variants are known (standard for AR disorders; GeneReviews counseling section).
- **Secondary prevention:** early diagnosis by MMA/acylcarnitine testing in hypotonic, lactic-acidotic neonates. Prenatal MRI findings have suggested the diagnosis (PMID 21093335).
- **Tertiary prevention:** avoid catabolism, treat infections promptly, and monitor for hearing loss, HCM and liver disease.
- Vaccines and public-health or environmental interventions: not applicable.

---

## 14. Other species and natural disease

- **Naturally occurring animal disease:** none identified (OMIA **[not retrieved]**).
- **Orthologs:** *SUCLG1* is conserved. Mouse *Suclg1* (NCBI Gene ID **[not retrieved]**); zebrafish *suclg1*; yeast *LSC1* (the α-subunit). Specific IDs were not verified.
- **Evolutionary conservation:** succinyl-CoA synthetase is conserved from bacteria to humans. A C. elegans study links mitochondrial GTP metabolism to reproductive ageing (PMID 37708895, title only).
- **Zoonotic relevance:** none.

---

## 15. Model organisms

| Model | Findings | Recapitulation | PMID |
|---|---|---|---|
| Patient fibroblasts (in vitro) | No SUCLG1 protein; reduced SUCLA2/SUCLG2; "essentially undetectable" SUCL activity; mtDNA depletion; respiratory defects; rescued by wild-type SUCLG1 | Good for biochemistry | 27484306 |
| Patient fibroblasts (p.Ala209Glu) | Loss of substrate-level phosphorylation; mild mtDNA depletion; SUCLG2 mislocalisation; fragmented mitochondria | Mechanistic | 30470562 |
| Mouse *Sucla2* gene-trap (SAβgeo), a related gene | Recessive lethality at ~e18.5; 20–60% mtDNA depletion in brain, heart, muscle and placenta (not liver); raised MMA in brain; MEFs 50% mtDNA, restored by Sucla2 | Models the β-subunit/SCS mechanism, not SUCLG1 itself | 24271779 |
| Mouse *Sucla2*+/−, *Suclg2*+/−, double heterozygotes | Tissue/age-dependent loss of expression; moderate mtDNA decrease; raised blood carnitine esters; compensatory Suclg2 rise | Mild | 27496549 |
| Mouse *Sucla2* skeletal-muscle KO | Mitochondrial myopathy | Muscle features | 39482887 (title only) |
| Mouse *Suclg1* KO | A dedicated Suclg1 knockout disease model was not found in this search. Constitutive SCS-subunit knockouts are reported to be embryonic lethal | — | [not retrieved] |

**Limitations:** there is no viable whole-body SUCLG1 model. The β-subunit mice do not reproduce combined ATP- and GTP-SUCL loss, hepatopathy or cardiomyopathy. Resources (MGI, IMPC, ZFIN): **[not retrieved]**.

---

## Key references (PMIDs, read via Europe PMC this session)

- 17668387: Ostergaard 2007, Am J Hum Genet. First SUCLG1 report (FILA).
- 19526370: Ostergaard 2010, Eur J Pediatr. Encephalomyopathic form with MMA.
- 18392745: Ostergaard 2008, J Inherit Metab Dis. SUCL deficiency review.
- 20693550: Rouzier 2010, J Med Genet. Residual protein correlates with severity.
- 20197121: Valayannopoulos 2010, Mitochondrion. Meta-analysis.
- 20227526: Rivera 2010, Mitochondrion. FILA with interrupted aortic arch.
- 20453710: Van Hove 2010, Pediatr Res. Hepatoencephalomyopathy, p.M14L.
- 21093335: Randolph 2011, Mol Genet Metab.
- 21639866: Sakamoto 2011, Pediatr Int.
- 27896121: Landsverk 2014, Mol Genet Metab Rep.
- 26028457: Liu 2016, Brain Dev.
- 26475597: Carrozzo 2016, J Inherit Metab Dis. 71-patient cohort.
- 27484306: Donti 2016, Mol Genet Metab.
- 29217198: Maalej 2018, Biochem Biophys Res Commun.
- 30470562: Chinopoulos 2019, Mol Genet Metab.
- 33230783: Molaei Ramsheh 2020, Mol Biol Rep.
- 35762302: Chen 2022, Mol Genet Genomic Med.
- 38073635: Almudhry 2023, Front Neurol.
- 42187506: Zhang 2026, Physiol Res.
- 28358460: El-Hattab & Scaglia, GeneReviews (NBK425223).
- 15877282: Elpeleg 2005, Am J Hum Genet.
- 11831846: Kowluru 2002, Arch Biochem Biophys.
- 24271779: Donti 2014, Dis Model Mech.
- 27496549: Kacso 2016, Biochem J.

**Web sources:**
- [MedlinePlus condition](https://medlineplus.gov/genetics/condition/suclg1-related-mitochondrial-dna-depletion-syndrome)
- [NCBI Gene 8802](https://www.ncbi.nlm.nih.gov/gene/8802)
- [GeneReviews NBK425223](https://www.ncbi.nlm.nih.gov/books/NBK425223/)
- [Europe PMC REST API](https://www.ebi.ac.uk/europepmc/webservices/rest/search)
- [PhenoDis ORPHA:1933](https://mips.helmholtz-muenchen.de/phenodis/disease/show/1740)
- [LOVD SUCLG1](https://databases.lovd.nl/shared/genes/SUCLG1)
- [Patient.info](https://patient.info/genetics/condition/suclg1-related-mitochondrial-dna-depletion-syndrome)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 26 |
| Resolved | 25 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 1 |
| Quoted claims checked | 4 |
| Quoted claims found in source | 4 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 25 |
| On topic | 19 |
| Off topic | 0 |

25 of 26 references resolved; the rest could not be looked up either way.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 69 |
| Resolved | 21 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 48 |
| Terms whose name was checked | 5 |
| Terms named correctly | 4 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 1 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0003202` (1 mention) - the report calls it "Muscle atrophy"; HP calls it **Skeletal muscle atrophy**, and lists "Muscle atrophy" among its other names

### Terms the ontology service could not be reached for

43 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `EXT_ID:28358460` (2 mentions)
- `EXT_ID:27484306` (2 mentions)
- `MONDO:0009504` (2 mentions)
- `OMIM:245400` (1 mention)
- `OMIM:612073` (1 mention)
- `ORPHA:1933` (3 mentions)
- `HP:0011968` (1 mention)
- `HP:0001263` (1 mention)
- `HP:0100543` (1 mention)
- `HP:0001510` (1 mention)
- `HP:0000407` (1 mention)
- `HP:0001332` (1 mention)
- `HP:0002305` (1 mention)
- `HP:0001276` (1 mention)
- `HP:0002078` (1 mention)
- `HP:0002134` (1 mention)
- `HP:0002059` (1 mention)
- `HP:0002352` (1 mention)
- `HP:0001392` (1 mention)
- `HP:0001399` (1 mention)
- `HP:0011611` (1 mention)
- `HP:0000077` (1 mention)
- `HP:0012120` (1 mention)
- `HP:0003217` (1 mention)
- `HP:0003649` (1 mention)
- `HP:0002490` (1 mention)
- `HP:0012097` (1 mention)
- `HP:0011925` (1 mention)
- `HP:0000708` (1 mention)
- `NC_000002.12:84423528` (1 mention)
- `GO:0006099` (1 mention)
- `GO:0006104` (1 mention)
- `GO:0004775` (1 mention)
- `GO:0004776` (1 mention)
- `GO:0009142` (1 mention)
- `CL:0000202` (1 mention)
- `CHEBI:30860` (1 mention)
- `CHEBI:15380` (1 mention)
- `CHEBI:24996` (1 mention)
- `UBERON:0002420` (1 mention)
- `UBERON:0001844` (1 mention)
- `GO:0009361` (1 mention)
- `GO:0042709` (1 mention)

### Terms whose obsolescence could not be checked

2 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `HP:0003128` (1 mention)
- `HP:0001252` (1 mention)

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `EXT_ID`.

21 of 69 terms resolved to a current term; the rest could not be looked up either way.