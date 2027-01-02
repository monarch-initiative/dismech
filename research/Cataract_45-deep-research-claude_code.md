---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-31T05:22:40.019125'
end_time: '2026-12-31T05:29:03.884372'
duration_seconds: 383.87
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Cataract 45
  mondo_id: MONDO:0014799
  category: Mendelian
  causal_genes: SIPA1L3
  omim_id: OMIM:616851
  synonyms: CTRCT45; SIPA1L3 early-onset non-syndromic cataract; cataract type 45;
    early-onset non-syndromic cataract caused by mutation in SIPA1L3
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
  web_search_requests: 5
  num_turns: 16
  total_cost_usd: 1.02506852
  session_id: d4435910-5ca6-4196-a7e6-c2b96caa7b92
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 92
  retrieval_calls: 90
  assistant_text_blocks: 2
citation_count: 11
reference_validation:
  total_references: 11
  verified: 11
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 8
  quotes_valid: 7
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:26231217
  relevance_assessed: 11
  on_topic: 8
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 40
  verified: 36
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 27
  labels_matching: 26
  labels_variant: 1
  not_configured: 3
  not_configured_terms:
  - DOID:0110262
  - OMIM:616851
  - MGI:1921585
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Cataract 45
- **MONDO ID:** MONDO:0014799 (if available)
- **Causal gene(s):** SIPA1L3
- **OMIM:** OMIM:616851
- **Synonyms:** CTRCT45; SIPA1L3 early-onset non-syndromic cataract; cataract type 45; early-onset non-syndromic cataract caused by mutation in SIPA1L3
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Cataract 45** covering all of the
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

Status: I have the Chinese family case report and the ontology terms. Next I'm pulling the abstracts of the two 2015 founding papers from Europe PMC.

# Cataract 45 (CTRCT45; MONDO:0014799; OMIM #616851): research report on SIPA1L3-associated non-syndromic cataract

**Scope.** This report covers MONDO:0014799 (cataract 45), which is caused by variants in **SIPA1L3** (HGNC:23801; gene MIM *616655; chromosome 19q13). It does not cover other numbered cataract loci, such as cataract 44, which GeneCards also lists against SIPA1L3 ([GeneCards](https://www.genecards.org/card/SIPA1L3)).

**Limits on the evidence.**
- I could not reach NCBI PubMed E-utilities from the shell. PMIDs come from Europe PMC metadata and the article pages themselves.
- The Greenlees 2015 paper (PMID 26231217) is not open access. Only its abstract was available.
- Only part of ClinVar could be read.
- Copyright limits on the pages I fetched meant abstracts are often paraphrased, with short verbatim fragments in quotation marks.

---

## 1. Disease information

**Overview.** MONDO defines cataract 45 as: "Any early-onset non-syndromic cataract in which the cause of the disease is a mutation in the SIPA1L3 gene" (MONDO:0014799, via EBI OLS4). The Disease Ontology (DOID:0110262) defines it as: "A cataract that has_material_basis_in homozygous mutation in the SIPA1L3 gene on chromosome 19q13" ([MGI/DO page](https://www.informatics.jax.org/disease/OMIM:616851)).

The founding report found the disease in two sisters from a distantly consanguineous German family. Both had bilateral dense white cataracts from birth or early infancy, and both were homozygous for a SIPA1L3 nonsense variant (Evers et al., 2015, PMID 25804400; [PMC4795213](https://pmc.ncbi.nlm.nih.gov/articles/PMC4795213/)).

**Identifiers** (MONDO xrefs retrieved from OLS4):

| Resource | ID |
|---|---|
| MONDO | MONDO:0014799 (cataract 45) |
| OMIM (phenotype) | 616851 |
| OMIM (gene) | 616655 |
| DOID | DOID:0110262 |
| GARD | 0025016 |
| MedGen | 895198 |
| UMLS | C4225182 |
| Orphanet | No direct xref in MONDO |
| MeSH | No specific term; the general MeSH heading is Cataract |
| ICD-10/ICD-11 | No disease-specific code. Congenital cataract codes would apply (e.g., ICD-10 Q12.0), but I did not check these in this session. |

**Synonyms:** CTRCT45; cataract type 45; SIPA1L3 early-onset non-syndromic cataract; "Cataracts 45" ([Arizona Hereditary Ocular Diseases](https://disorders.eyes.arizona.edu/disorders/cataracts-45)).

**Source of the information.** Everything comes from aggregated disease-level resources (OMIM, MONDO, DO, the Arizona database) built on a handful of published case and family reports. There are no EHR or registry data.

---

## 2. Etiology

**Causal factors.** The disease is genetic, caused by germline SIPA1L3 variants:
- **Homozygous nonsense:** c.4489C>T, p.(Arg1497*) (NM_015073.1, exon 17), in two sisters. Both parents were heterozygous carriers and had normal eye examinations (PMID 25804400). The abstract concludes that SIPA1L3 is "a novel gene for autosomal recessive congenital cataract."
- **Other reported alleles (Greenlees et al., 2015, PMID 26231217; abstract via [Europe PMC](https://europepmc.org/article/MED/26231217)):**
  - A de novo balanced translocation, 46,XY,t(2;19)(q37.3;q13.1), that transects SIPA1L3. The patient had lens and anterior segment abnormalities.
  - A heterozygous missense variant, c.442G>T, p.Asp148Tyr, in a patient with cataracts.
- **Heterozygous missense in a family (Yang et al., 2021, PMID 34603379; [PMC8481882](https://pmc.ncbi.nlm.nih.gov/articles/PMC8481882/)):** c.1871A>G, p.Lys624Arg, in the RapGAP domain, segregating with juvenile-onset cataract across three generations of a Chinese family. The authors classified it as a variant of uncertain significance (VUS) under ACMG criteria.

**Genetic risk factors.** The only established risk factor is biallelic loss-of-function SIPA1L3 variants. Heterozygous variants have weaker, unconfirmed support. No GWAS or susceptibility loci, and no modifier genes, have been reported.

**Environmental risk factors.** None have been reported for this Mendelian form.

**Protective factors.** None have been reported, genetic or environmental.

**Gene–environment interactions.** None have been reported. The CTD was not searched.

---

## 3. Phenotypes

| Phenotype | HPO term | Onset / severity / course | Frequency in reported patients | Source |
|---|---|---|---|---|
| Congenital/infantile cataract, bilateral and dense white | HP:0000519 (Developmental cataract) | Diagnosed at age 2 weeks or "soon after birth". Severe: visually significant, needed surgery. | 2/2 sisters in the founding family | PMID 25804400: "bilateral dense white cataracts were diagnosed at age 2 weeks" |
| Cataract (general) | HP:0000518 (Cataract) | Congenital | Greenlees patient 2 | PMID 26231217 |
| Juvenile-onset cataract, asymmetric, cortical/nuclear and Y-suture opacities | HP:0001118 (Juvenile cataract); HP:0100018 (Nuclear cataract) | Proband onset about 14 years, progressive, with left-eye vision loss by 17. Father and grandmother had variable severity. | 3 carriers in one Chinese family (VUS) | PMID 34603379 |
| Microphthalmia | HP:0000568 (Microphthalmia) | Congenital | 1 patient (translocation) | PMID 34603379, summarizing Greenlees |
| Ocular anterior segment dysgenesis | HP:0007700 (Ocular anterior segment dysgenesis) | Congenital, severe | 1 patient (translocation) | PMID 26231217 |
| Sclerocornea, corneal-lens adhesion, glaucoma | HP:0000647 (Sclerocornea) | Congenital | 1 patient (translocation) | PMID 34603379, summarizing Greenlees |
| Reduced visual acuity | HP:0007663 (Reduced visual acuity) | Juvenile; e.g., right eye 20/80 in the Chinese proband | Chinese family | PMID 34603379 |

**Notes on the phenotypes:**
- **Non-syndromic.** At last follow-up (ages 4 and 2 years), the two sisters "showed a normal psychomotor development, normal growth, and no dysmorphic signs" (PMID 25804400).
- **Not reported:** nystagmus (HP:0000639), strabismus (HP:0000486), amblyopia (HP:0000646), and visual outcome after surgery in the founding family.
- **Severity pattern.** Yang et al. summarize the reported SIPA1L3 cataracts as "characterized by an infantile or early onset with high severity" (PMID 34603379).
- **Quality of life.** There are no disease-specific QoL data (EQ-5D, SF-36). The impact can only be inferred from the general picture of dense congenital cataract: a risk of deprivation amblyopia and lifelong need for optical correction after aphakia.

---

## 4. Genetic and molecular information

**Gene**

| Field | Value |
|---|---|
| Symbol | SIPA1L3, signal-induced proliferation-associated 1 like 3 |
| HGNC | HGNC:23801 |
| Location | 19q13.13–q13.2 |
| Ensembl | ENSG00000105738 |
| Entrez Gene | 23094 |
| OMIM (gene) | 616655 |
| UniProt | O60292 |

Gene identifiers come from the [HGNC REST record](https://rest.genenames.org/fetch/symbol/SIPA1L3). The protein is 1,781 amino acids long (PMID 25804400). Its domains are:
- a Rap GTPase-activating protein (RapGAP) domain, residues 611–828;
- a PDZ domain, residues 966–1042;
- DUF3401;
- a C-terminal coiled-coil, residues 1720–1774.

Domain positions are from PMID 34603379; DUF3401 is named in PMID 25804400.

**Pathogenic and reported variants**

| Variant | Type | Zygosity | Population frequency | Classification | Proposed consequence |
|---|---|---|---|---|---|
| c.4489C>T, p.(Arg1497*) | Nonsense | Homozygous | "absent in the 1000 genome project and in the EVS" | Causal per authors and OMIM | Escapes NMD ("SIPA1L3 mRNA was not subject to degradation by NMD"), giving a protein that lacks the last 284 aa. Likely loss of function. (PMID 25804400) |
| t(2;19)(q37.3;q13.1), de novo | Structural rearrangement | Heterozygous | n/a | Causal per authors | Disrupts the gene, with "reduced SIPA1L3 expression in patient lymphoblasts". Haploinsufficiency. (PMID 26231217) |
| c.442G>T, p.Asp148Tyr | Missense, in a putative actin-binding region | Heterozygous | Not retrieved | Not verified in ClinVar | Abnormal actin stress-fibre clustering and fewer adherens junctions in an epithelial cell line. Yang et al. propose a dominant-negative mechanism. (PMID 26231217; PMID 34603379) |
| c.1871A>G, p.Lys624Arg | Missense, in the RapGAP domain | Heterozygous | gnomAD 0.000009; absent from 200 controls | VUS (PM2, PP1, PP3) | Predicted to disrupt binding to Rap·GTP, by homology to Rap1GAP Lys194 (computational) (PMID 34603379) |
| c.947G>A p.Arg316His; c.3535T>G p.Tyr1179Asp; c.5248C>T p.Arg1750Trp | Missense | Not stated | Not stated | ClinVar entries reported for "Congenital cataract 45", as cited by Yang et al.; I did not confirm them in ClinVar myself | Unknown |

**ClinVar overview.** E-utilities returned 638 SIPA1L3 records. In the first 100 I sampled, most were VUS or (likely) benign. None listed cataract 45 as the condition, and none was a verified pathogenic or likely pathogenic SNV.

**Origin.** All variants are germline, and the translocation arose de novo. No somatic role in cataract is known. SIPA1L3 is studied in cancer (e.g., NSCLC, PMID 41088697), but that work is unrelated to this disease.

**Modifier genes:** none reported. The Chinese grandmother also carried DNMBP and NHS variants, which the authors judged unlikely to explain the phenotype (PMID 34603379).

**Epigenetics:** no data.

**Chromosomal abnormalities:** the balanced t(2;19) translocation described above.

---

## 5. Environmental information

Cataract 45 is a monogenic disorder. No environmental exposures, lifestyle factors, or infectious agents are known to cause or modify it. General congenital-cataract differentials such as TORCH infections are diagnostic exclusions (section 10), not causes of this disease.

---

## 6. Mechanism and pathophysiology

**Causal chain**

1. **Germline SIPA1L3 variant.** A nonsense variant, gene-disrupting translocation, or missense variant **leads to** loss or reduction of functional SIPA1L3 protein. This is shown for the translocation (lower expression in lymphoblasts) and inferred for p.Arg1497*, where the protein is truncated but the mRNA is stable.
2. **Loss of SIPA1L3, a putative RapGAP, is inferred to result in** abnormal Rap1 GTPase signalling. SIPA1L3 is described as "a negative regulator of Rap signaling" (PMID 34603379). No study has directly measured Rap1-GTP in SIPA1L3-deficient lens cells.
   - **Supporting evidence:** conditional Rap1a/Rap1b loss in the mouse lens causes "microphthalmia and lens opacification", with loss of E-cadherin and ZO-1 junctions and EMT markers (Maddala et al., 2015, PMID 26212757, [PMC4587029](https://pmc.ncbi.nlm.nih.gov/articles/PMC4587029/)). This is a parallel phenotype, not a direct test of SIPA1L3.
3. **Abnormal Rap and cytoskeletal regulation leads to** disorganized actin and failed adherens junction formation in epithelial cells. This is shown in vitro for p.Asp148Tyr: "abnormal clustering of actin stress fibres and decreased adherens junctions" (PMID 26231217).
4. **Junction and cytoskeletal defects result in** loss of apical–basal polarity and organization in lens epithelial cells. Sipa1l3−/− mice show "disrupted epithelial cell organization and polarity" (PMID 26231217).
5. **Loss of polarity is associated with** abnormal epithelial-to-mesenchymal transition (EMT) in the lens (Sipa1l3−/− mice; PMID 26231217). Disturbed lens fiber differentiation downstream of this is inferred.
6. **Disorganized lens epithelium and fibers lead to** loss of lens transparency (cataract). Where SIPA1L3 dosage is very low (the translocation patient, and morphant and knockout animals), the defect **branches into** broader eye maldevelopment: microphthalmia and anterior segment dysgenesis.

**Supporting detail**
- **Expression.** The mouse ortholog shows "lens-enriched expression ... in embryonic mice" (PMID 25804400). This fits an early role in lens development, consistent with congenital onset.
- **Upstream vs downstream.** Rap1 regulation and actin/junction assembly are upstream; polarity loss and EMT are intermediate; lens opacity and eye malformation are downstream.
- **Not applicable or no data:** metabolic changes, immune involvement, transcriptomics, proteomics, single-cell or spatial studies, and CRISPR screens.

**Suggested GO terms:**
- GO:0002088 (lens development in camera-type eye)
- GO:0070306 (lens fiber cell differentiation)
- GO:0007163 (establishment or maintenance of cell polarity)
- GO:0030036 (actin cytoskeleton organization)
- GO:0034333 (adherens junction assembly)
- GO:0001837 (epithelial to mesenchymal transition)
- GO:0032487 (regulation of Rap protein signal transduction)
- Cellular components: GO:0005884 (actin filament); GO:0005911 (cell-cell junction)

**Cell types:** CL:0002224 (lens epithelial cell); CL:0011004 (lens fiber cell).

---

## 7. Anatomical structures affected

- **Primary organ:** UBERON:0000965 (lens of camera-type eye). The eye, UBERON:0000970 (eye), is the only body system involved, since the disease is non-syndromic.
- **Tissues and sites:**
  - UBERON:0001803 (epithelium of lens)
  - UBERON:0002444 (lens fiber)
  - UBERON:0000389 (lens cortex) and UBERON:0000390 (lens nucleus): opacities in the Chinese proband
  - UBERON:0001801 (anterior segment of eyeball): in the translocation case
- **Subcellular:** actin cytoskeleton and adherens and cell–cell junctions (GO terms in section 6).
- **Laterality:**
  - Bilateral in the recessive sisters and in Greenlees patient 2.
  - Bilateral but asymmetric in the Chinese proband: "the development of cataracts in his two eyes was asymmetric" (PMID 34603379).

---

## 8. Temporal development

- **Onset:**
  - Congenital or neonatal in the biallelic cases (diagnosed by 2 weeks).
  - Juvenile in the heterozygous p.Lys624Arg family (about 14 years). Onset in the older carriers was not determined.
- **Progression:**
  - Congenital cases were dense at diagnosis.
  - The juvenile case progressed over about 3 years to loss of vision in one eye (PMID 34603379).
- **Course:** lifelong. There is no spontaneous remission.
- **Critical period:** the visual-development window in early infancy. Dense bilateral congenital cataract needs early surgery to prevent deprivation amblyopia. This is general pediatric cataract principle; it has not been studied specifically for CTRCT45.

---

## 9. Inheritance and population

- **Inheritance:**
  - Autosomal recessive per OMIM, DO, the Arizona database, and Evers (HP:0000007, Autosomal recessive inheritance).
  - Heterozygous cases suggest possible autosomal dominant or semidominant transmission: Greenlees patient 2, and a family whose "co-segregation ... implies an autosomal dominant inheritance" (PMID 34603379; HP:0000006, Autosomal dominant inheritance).
  - DrugMap lists the mode as "semidominant", with limited evidence ([DrugMap](https://drugmap.idrblab.net/data/disease/details/DIS44GNP)).
  - Overall, the mode of inheritance is unsettled.
- **Penetrance:**
  - Heterozygous parents of the recessive cases were unaffected (PMID 25804400).
  - In the dominant family, all three carriers were affected, with variable expressivity in morphology, severity, and onset (PMID 34603379).
- **Consanguinity:** the founding family's parents were fourth-degree cousins.
- **Not reported:** anticipation, germline mosaicism, and founder effects.
- **Epidemiology:** prevalence is unknown. Fewer than 10 affected individuals across 4 families or patients have been published, in Germany, China, and the Greenlees cohort (UK/Australia; not confirmed from full text).
- **Sex:** cases include both sexes (two girls; male probands in Greenlees patient 1 and the Chinese family). Numbers are too small to estimate a sex ratio.
- **Carrier frequency:** p.Lys624Arg has a gnomAD allele frequency of about 9×10⁻⁶. No disease-specific carrier frequency has been estimated.

---

## 10. Diagnostics

- **Clinical:**
  - Slit-lamp examination and red-reflex testing, describing morphology (dense white, nuclear/cortical, Y-suture).
  - Exam for microphthalmia and anterior segment dysgenesis.
  - Systemic and developmental assessment to confirm the cataract is non-syndromic.
  - There are no biochemical biomarkers.
- **Genetic testing:**
  - Multigene congenital-cataract panels, or exome sequencing. SIPA1L3 appears on PanelApp Australia cataract panels ([PanelApp AUS](https://panelapp-aus.org/panels/66/gene/SIPA1L3/)).
  - Exome sequencing combined with linkage identified the gene originally (PMID 25804400).
  - Exome sequencing with Sanger confirmation identified the Chinese family's variant (PMID 34603379).
  - Genome sequencing or karyotype, chromosomal microarray, and breakpoint mapping can find structural rearrangements that disrupt SIPA1L3 (PMID 26231217).
  - Not relevant: mtDNA testing, repeat-expansion testing, and omics tests.
- **Diagnostic criteria:** none are standardized. Diagnosis rests on early-onset non-syndromic cataract plus SIPA1L3 variants and segregation.
- **Differential diagnosis:**
  - Other genetic cataracts: crystallin, connexin (GJA3/GJA8), EPHA2, and similar genes. Over 85 cataract genes and loci are catalogued in Cat-Map (Shiels, 2024, PMID 38927721).
  - Syndromic or metabolic causes such as galactosemia.
  - Intrauterine infections.
  - PAX6 and other anterior segment dysgenesis genes, where microphthalmia or ASD is present.
- **Screening:** no specific newborn screening. Neonatal red-reflex screening is the general approach. Cascade testing of relatives is possible once a familial variant is known.

---

## 11. Outcome and prognosis

- **Survival:** no effect on life expectancy is expected, since the disease is isolated and ocular with normal development (PMID 25804400). There are no mortality data.
- **Morbidity:**
  - Visual impairment.
  - Dependence on aphakic correction: the sisters' "aphakia was corrected with contact lenses."
  - The Chinese proband's left eye reached only 20/100 after surgery (PMID 34603379).
- **Complications:**
  - Glaucoma, in the translocation phenotype.
  - The general long-term risks of pediatric cataract surgery (aphakic glaucoma, amblyopia) have not been reported specifically for this disease.
- **Prognostic factors:** none established. Presumably, as in general practice, prognosis depends on dense versus partial opacity, age at surgery, and associated microphthalmia or ASD.

---

## 12. Treatment

- **Surgery:**
  - Cataract extraction, with aphakia corrected by contact lenses (PMID 25804400). The Arizona database notes: "Surgical removal has apparently been successful."
  - Cataract surgery in the juvenile proband (PMID 34603379).
  - Intraocular lens: NCIT:C49999 (Intraocular Lens Implant Device). I did not find NCIT terms for cataract extraction or phacoemulsification.
- **Supportive and rehabilitative care:** optical correction, amblyopia therapy, and low-vision support. These are general care and have not been studied for this disease.
- **Not available or not reported:**
  - Pharmacotherapy and pharmacogenomics.
  - Gene, cell, RNA, or targeted therapies.
  - Clinical trials (none found).
- **Genotype-guided treatment:** none.

---

## 13. Prevention

- **Primary prevention:** none, beyond reproductive options.
- **Secondary prevention:** neonatal red-reflex screening and early eye exams for at-risk siblings or offspring, to allow timely surgery.
- **Tertiary prevention:** long-term follow-up after surgery for glaucoma and amblyopia.
- **Genetic counseling (NCIT:C15240, Genetic Counseling):**
  - For biallelic cases, recurrence risk is 25% per pregnancy for carrier parents.
  - Where heterozygous transmission appears to be present, counsel on a possible 50% risk, while noting the uncertainty (VUS).
  - Prenatal or preimplantation testing is technically possible once familial variants are known.
- **Not applicable:** vaccines and public-health or environmental measures.

---

## 14. Other species and natural disease

- **Naturally occurring disease:** no SIPA1L3-associated cataract has been reported in animals. OMIA was not searched successfully.
- **Orthologs:** used experimentally in mouse (NCBITaxon:10090, *Mus musculus*) and zebrafish (NCBITaxon:7955, *Danio rerio*) (PMID 26231217).
- **Conservation:**
  - Lys624 is conserved across species (PMID 34603379).
  - I could not retrieve the ortholog Gene IDs or the Sipa1l3 MGI ID. MGI:1921585 resolved to Xrcc3, so it is not the right ID.
- **Zoonotic potential:** not applicable.

---

## 15. Model organisms

**Mouse, Sipa1l3−/−** (PMID 26231217, abstract only):
- Reduced expression "caused severe lens and eye abnormalities", with "disrupted epithelial cell organization and polarity and ... abnormal epithelial to mesenchymal transition in the lens."
- The model recapitulates the lens opacity and eye malformation spectrum, and is useful for studying polarity and EMT.
- Allele details, onset, and penetrance were not available.
- MGI shows "Models (0)" curated for DOID:0110262.

**Zebrafish, Sipa1l3 knockdown** (PMID 26231217; ZFIN ZDB-PUB-150802-5):
- Reduced expression produced lens and eye defects.
- I could not retrieve the reagent and phenotype details.

**Cell model** (PMID 26231217):
- An epithelial cell line expressing p.Asp148Tyr shows abnormal actin stress fibres and fewer adherens junctions.

**Related mouse model** (PMID 26212757):
- Rap1a/Rap1b conditional double knockout in the lens.
- It mimics the downstream phenotype (microphthalmia, lens opacification, junction loss, EMT), supporting the proposed pathway.

**Limitations:**
- Morpholino knockdown can produce off-target effects.
- The knockout is more severe than the isolated congenital cataract seen in the recessive human cases.
- No knock-in model of a patient variant exists.
- No iPSC or lentoid models have been reported.

---

### Key references
- Evers C, et al. *SIPA1L3 identified by linkage analysis and whole-exome sequencing as a novel gene for autosomal recessive congenital cataract.* Eur J Hum Genet 2015;23:1627–33. PMID 25804400; PMC4795213; doi:10.1038/ejhg.2015.46.
- Greenlees R, et al. *Mutations in SIPA1L3 cause eye defects through disruption of cell polarity and cytoskeleton organization.* Hum Mol Genet 2015;24:5789–804. PMID 26231217; doi:10.1093/hmg/ddv298.
- Yang D, et al. *Case Report: A Novel Missense Variant in the SIPA1L3 Gene Associated With Cataracts in a Chinese Family.* Front Genet 2021;12:715599. PMID 34603379; PMC8481882.
- Maddala R, et al. *Rap1 GTPase is required for mouse lens epithelial maintenance and morphogenesis.* Dev Biol 2015;406:74–91. PMID 26212757; PMC4587029.
- Shiels A. *Through the Cat-Map Gateway: A Brief History of Cataract Genetics.* Genes 2024;15:785. PMID 38927721.

### Sources
- [Arizona Hereditary Ocular Diseases – Cataracts 45](https://disorders.eyes.arizona.edu/disorders/cataracts-45)
- [MGI disease page (OMIM:616851)](https://www.informatics.jax.org/disease/OMIM:616851)
- [Evers et al. 2015 (PMC4795213)](https://pmc.ncbi.nlm.nih.gov/articles/PMC4795213/)
- [Yang et al. 2021 (PMC8481882)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8481882/)
- [Maddala et al. 2015 (PMC4587029)](https://pmc.ncbi.nlm.nih.gov/articles/PMC4587029/)
- [ZFIN ZDB-PUB-150802-5](https://zfin.org/ZDB-PUB-150802-5)
- [DrugMap – Cataract 45](https://drugmap.idrblab.net/data/disease/details/DIS44GNP)
- [PanelApp Australia – SIPA1L3](https://panelapp-aus.org/panels/66/gene/SIPA1L3/)
- [GeneCards – SIPA1L3](https://www.genecards.org/card/SIPA1L3)
- [HGNC REST record – SIPA1L3](https://rest.genenames.org/fetch/symbol/SIPA1L3)
- EBI OLS4 (ontology terms and the MONDO record); Europe PMC REST (abstract metadata); NCBI ClinVar E-utilities

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 11 |
| Resolved | 11 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 8 |
| Quoted claims found in source | 7 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 11 |
| On topic | 8 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:26231217` *(abstract only)*: "abnormal clustering of actin stress fibres and decreased adherens junctions"
  - closest text in source: "Examination of the p.Asp148Tyr mutation in an epithelial cell line showed abnormal clustering of actin stress fibres and decreased formation of adherens junctions"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 40 |
| Resolved | 36 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 27 |
| Terms named correctly | 26 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 1 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0000639` (1 mention) - the report calls it "Not reported:** nystagmus"; HP calls it **Nystagmus**

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `DOID:0110262` (3 mentions), reported as "DOID"
- `OMIM:616851` (4 mentions)
- `MGI:1921585` (1 mention)

36 of 40 terms resolved to a current term; the rest could not be looked up either way.