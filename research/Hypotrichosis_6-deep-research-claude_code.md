---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-30T22:58:14.561955'
end_time: '2026-12-30T23:05:34.693727'
duration_seconds: 440.13
template_file: templates/disease_pathophysiology_research.md
template_sha: f452f0a9c7e3536175154b9683c45663f686f283
template_variables:
  disease_name: Hypotrichosis 6
  mondo_id: MONDO:0011932
  category: Mendelian
  causal_genes: DSG4
  omim_id: OMIM:607903
  synonyms: DSG4 hypotrichosis; HYPT6; LAH1; autosomal recessive localised hypotrichosis;
    hypotrichosis caused by mutation in DSG4; hypotrichosis type 6; hypotrichosis,
    localized, autosomal recessive 1; monilethrix-like hypotrichosis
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
  web_search_requests: 7
  num_turns: 16
  total_cost_usd: 1.238702505
  session_id: 0df9fb67-e3a0-4461-a3f2-e4449e3b3a17
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 80
  retrieval_calls: 78
  assistant_text_blocks: 5
citation_count: 9
reference_validation:
  total_references: 32
  verified: 31
  not_found: 0
  unverifiable: 1
  confabulation_rate: 0.0
  quotes_checked: 19
  quotes_valid: 18
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:12705872
  relevance_assessed: 31
  on_topic: 24
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 42
  verified: 39
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 36
  labels_matching: 36
  not_configured: 2
  not_configured_terms:
  - OMIM:607903
  - MGI:2661061
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Hypotrichosis 6
- **MONDO ID:** MONDO:0011932 (if available)
- **Causal gene(s):** DSG4
- **OMIM:** OMIM:607903
- **Synonyms:** DSG4 hypotrichosis; HYPT6; LAH1; autosomal recessive localised hypotrichosis; hypotrichosis caused by mutation in DSG4; hypotrichosis type 6; hypotrichosis, localized, autosomal recessive 1; monilethrix-like hypotrichosis
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Hypotrichosis 6** covering all of the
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

Gathering primary abstracts and ontology IDs now.

The Europe PMC data came back, but I can't give the abstracts verbatim. Quotes from this source are capped at 125 characters, so each abstract is paraphrased below, and the full text is at the DOI. Titles over 125 characters are shortened with an ellipsis for the same reason.

**Part 1: the seven PMIDs (Europe PMC, all 7 returned, hitCount 7)**

| PMID | Title | First author | Journal | Year | DOI |
|---|---|---|---|---|---|
| 25251037 | "A novel deletion mutation in the DSG4 gene underlies autosomal recessive hypotrichosis with variable phenotype ..." | Ullah A | Clin Exp Dermatol | 2015 (print; epub 2014-09-23) | 10.1111/ced.12457 |
| 16702971 | "More than one gene involved in monilethrix: intracellular but also extracellular players." | Schweizer J | J Invest Dermatol | 2006 | 10.1038/sj.jid.5700266 |
| 16439973 | "Mutations in the desmoglein 4 gene are associated with monilethrix-like congenital hypotrichosis." | Shimomura Y | J Invest Dermatol | 2006 | 10.1038/sj.jid.5700113 |
| 16533311 | "Desmoglein 4 is expressed in highly differentiated keratinocytes and trichocytes in human epidermis and hair follicle." | Bazzi H | Differentiation | 2006 | 10.1111/j.1432-0436.2006.00061.x |
| 16382669 | "Desmoglein 4 mutations underlie localized autosomal recessive hypotrichosis in humans, mice, and rats." | Bazzi H | J Investig Dermatol Symp Proc | 2005 | 10.1111/j.1087-0024.2005.10110.x |
| 15191570 | "A recurrent intragenic deletion mutation in DSG4 gene in three Pakistani families with autosomal recessive hypotrichosis." | Rafiq MA | J Invest Dermatol | 2004 | 10.1111/j.0022-202x.2004.22715.x |
| 12705872 | "Desmoglein 4 in hair follicle differentiation and epidermal adhesion: ..." | Kljuic A | Cell | 2003 | 10.1016/s0092-8674(03)00273-3 |

Abstract content (paraphrased):
- **25251037:** Two consanguineous families with autosomal recessive hypotrichosis. Linkage to DSG4 on chromosome 18q21 was found. Sequencing showed a novel deletion (c.85-1_191del) in affected members, and some had monilethrix-like scalp hair.
- **16702971:** A short commentary. Monilethrix is caused by mutations in type II hair keratins. Some non-vertically transmitted cases overlap with localized recessive hypotrichosis, which is linked to DSG4, a desmosomal cadherin also expressed in the hair follicle cortex.
- **16439973:** A Japanese patient with congenital hypotrichosis first diagnosed as monilethrix. No type II keratin mutations were found. Compound heterozygous DSG4 variants were identified, and the authors propose the two conditions may overlap.
- **16533311:** DSG4 expression in human skin. It is found in the more differentiated epidermal layers, the hair shaft cortex, the lower hair cuticle, and the upper inner root sheath cuticle. Mouse and rat Dsg4 localizes to desmosomes.
- **16382669:** A review of localized autosomal recessive hypotrichosis, linked to chromosome 18. It was tied to a large intragenic DSG4 deletion in Pakistani families, and shown to be allelic with the lanceolate hair mouse and rat.
- **12705872:** DSG4 is expressed in suprabasal epidermis and hair follicle. Mutations cause hypotrichosis in families and in the lanceolate hair mouse. DSG4 is an autoantigen in pemphigus vulgaris, and mutant mice show disrupted desmosomal adhesion.
- **15191570:** This is a Letter, and the Europe PMC record has no abstract field.

**Part 2: DSG4 hypotrichosis search (Europe PMC)**

The PubMed search URL from the first request could not be read. The Europe PMC query returned hitCount 318, but I received only the first page of up to 100 records. The page was truncated in the fetch, so the rest was summarised by a model. Titles below are shortened or paraphrased for the quoting limit. Many hits are off-topic (goats, sheep, alopecia areata).

Records read directly from the JSON (first part of the page):

| PMID | Year | Title (shortened or paraphrased) |
|---|---|---|
| 43243984 | 2027 | MicroRNAs in androgenetic alopecia: mechanism to clinical translation (review) |
| 43239938 | 2026 | Autosomal recessive monilethrix due to DSG4 mutation: case series with review |
| 43169758 | 2026 | Multi-tissue transcriptomic atlas for complex traits in goat |
| 42771602 | 2026 | METTL1-mediated m7G modification regulates hair follicle cycle via HOXC13/FOXN1/DSG4 |
| 42781238 | 2026 | Proteome of human scalp hair follicles |
| 42511055 | 2026 | SNP and SV analyses of high-altitude adaptation in goats |
| 42330236 | 2026 | Follicular lesions in pediatric dermatology: review and approach |
| 42142777 | 2026 | Polysaccharide hydrogel with Poria cocos vesicles for androgenetic alopecia |
| 42190187 | 2026 | Scalp involvement in pemphigus: retrospective cohort |
| 42029647 | 2026 | Desmosomal-type acantholysis as a histologic pattern |
| 41897904 | 2026 | Skin transcriptomics of cashmere fiber production in goats |
| 41772638 | 2026 | Ginseng exosomes and melanosomes via microneedles for vitiligo |
| 41403566 | 2026 | Phototherapeutic cryogel for infected wound healing |
| 41634041 | 2026 | Multi-ancestry genetic reference for the Quebec population |
| 41626099 | 2026 | Coexistence of monilethrix and trichorrhexis nodosa in a child (case report) |
| 40457931 | 2026 | Woolly hair/hypotrichosis with homozygous LIPH mutation (case report) |
| 43094504 | 2026 | Dihydrokaempferol for androgenetic alopecia via mast cell axis |
| 42756864 | 2026 | Extracellular vesicles for androgenetic alopecia (review) |
| 41695674 | 2026 | RNA-seq of hair follicle development in Angora goat skin |
| 41442087 | 2025 | Biallelic LSS variants in autosomal recessive hypotrichosis simplex |
| 41271712 | 2025 | Cell dynamics in ex vivo human hair follicles |
| 41257584 | 2025 | Melatonin-regulated hair follicle growth in cashmere goats |
| 41257555 | 2025 | Pelage variation between hairy and coarse-woolly sheep |
| 40439138 | 2025 | Clinical features and therapy of monilethrix (systematic review) |
| 40216155 | 2025 | T cells and transcriptional programs in keratinocytes and fibroblasts |
| 41096925 | 2025 | Scalp transcriptomics and serum proteomics in alopecia areata |
| 40748556 | 2025 | Gene expression of lesional scalp in alopecia areata (meta-analysis) |
| 40654284 | 2025 | Ritlecitinib response in alopecia areata subtypes |
| 40660260 | 2025 | Adipose stem cell exosomes and anti-scar healing |
| 40389837 | 2025 | Circ 0020938 and the miR-142-5p/DSG4 axis in cashmere goats |
| 40072511 | 2025 | Epidermal ceramide changes and barrier function in mice |
| 39992008 | 2025 | Paediatric hypotrichosis: diagnostic approach |
| 41306831 | 2025 | Oral minoxidil in monilethrix |
| 40282356 | 2025 | Retrotransposons in African hedgehog and 3D genome |
| 40004137 | 2025 | zDHHC-mediated S-palmitoylation in skin health (review) |
| 39976849 | 2025 | CCL3 in cervical squamous cell carcinoma |
| 39845463 | 2025 | Autosomal recessive hypotrichosis simplex (case report) |
| 41646931 | 2025 | Anwuligan and the hair follicle cycle |
| 41427131 | 2025 | Hair follicle genes in Qianhua Mutton Merino sheep |
| 41041060 | 2025 | Hydrogel for infected diabetic wound healing |
| 40001617 | 2025 | Secretome of the inductive tooth germ |
| 39863835 | 2025 | Non-coding RNAs in hair follicle cycling in Rex rabbits |
| 39693959 | 2025 | Skin transcriptome and melanin pigmentation in chick embryos |
| 39480496 | 2024 | PITX1 reprogramming of keratinocytes in wound healing |
| PMC11627200 (no PMID) | 2024 | ESHG 57th conference abstracts (hybrid posters) |

Records from the model summary of the rest of the page (not verbatim, so treat as unverified):

| PMID | Year | Title (paraphrased) |
|---|---|---|
| (truncated, not visible) | 2024 | Not visible |
| 39593117 | 2024 | Conjoint methylation, transcriptomic and proteomic analysis in pemphigus vulgaris |
| 39053660 | 2024 | Inbreeding and genetic diversity in Indian yak populations |
| 39026424 | 2024 | KRT31 nonsense variant in autosomal dominant monilethrix |
| 39428471 | 2024 | MCPIP1 and the miRNA-mRNA landscape in keratinocyte carcinomas |
| 39407092 | 2024 | Cashmere goat hair follicle during cytodifferentiation |
| 39244550 | 2024 | Genetic profiling in ectodermal dysplasias in Korea |
| 39273442 | 2024 | Pathological mechanisms in epidermolysis bullosa simplex |
| 39092175 | 2024 | African manatee genome and aquatic adaptation |
| 38594178 | 2024 | Autosomal dominant monilethrix with a novel KRT86 mutation |
| 38940346 | 2024 | Desmosomes overview |
| 38771644 | 2024 | ADAM17 variant and hair loss via TRIM47 |
| PMC11062665 (no PMID) | 2024 | Bibliometric analysis of pemphigus publications |
| 38784309 | 2024 | Frontal fibrosing alopecia vs keratosis pilaris atrophicans faciei |
| 38512728 | 2024 | Imaging features of arrhythmogenic cardiomyopathies |
| 37137429 | 2024 | KRT74 and EDAR mutations in Chinese fine-wool sheep |
| 38473119 | 2024 | Circular RNAs in cattle, goats and sheep |
| PMC10772074 (no PMID) | 2024 | ESHG 56th conference abstracts (hybrid posters) |
| 39726582 | 2024 | Dorper sheep wool shedding and hair follicle development |
| 39553299 | 2024 | Oral mucosal lesions as a sign of dermatological disease |
| 39450179 | 2024 | Monoclonal antibody against desmoglein 3 for pemphigus research |
| 37932811 | 2023 | Selection signals in East Adriatic sheep breeds |
| 37895213 | 2023 | Arrhythmogenic cardiomyopathy with human pluripotent stem cell models |
| 37760343 | 2023 | Resequencing and sheep wool fineness |
| 37217505 | 2023 | Genetic diagnosis with the BGISEQ-500 platform |
| 38835414 | 2023 | Genetic studies of eczema |
| 37089857 | 2023 | Hair shaft disorders in children |
| 36838553 | 2023 | Notocactus ottonis extract and hair growth in mice |
| 36833343 | 2023 | Vertebrate adaptive evolution (systematic review) |
| 36578135 | 2023 | Anti-desmocollin autoantibodies in pemphigus |
| 37000833 | 2023 | Forehead corneocyte proteins: frontal fibrosing vs androgenetic alopecia |
| 36760362 | 2023 | Cold atmospheric microwave plasma and wound healing in dog keratinocytes |
| 36553593 | 2022 | Molecular classification of ectodermal dysplasias |
| 36382357 | 2022 | PAPSS2 introgression and high-altitude goats |
| 36423088 | 2022 | Min pig hair follicle transcriptome across seasons |
| 36605870 | 2022 | Monilethrix from a cytologist's perspective |
| 36142674 | 2022 | Genotype-phenotype correlations in cardiocutaneous genes |
| 35758554 | 2022 | Cetacean epidermal specialization (review) |
| 35851076 | 2022 | Desert adaptability of Taklimakan sheep |
| 35672687 | 2022 | Gene network for sheep hair follicle development |
| 35146972 | 2022 | Novel DSG4 variants in three Chinese monilethrix families |
| 34657330 | 2022 | Naked mutant mice and a Hoxc13 nonsense mutation |
| 35119923 | 2022 | Genomic basis for skin phenotype in Steller's sea cow |
| 34905516 | 2022 | Th17-skewed inflammation from cadherin stress sensor deficiency |
| 34847081 | 2022 | ISG15 deficiency and skin homeostasis |
| 36685177 | 2022 | Novel homozygous LSS mutation in hypotrichosis simplex |
| 36338621 | 2022 | Proteomics in skin diseases (review) |
| 36212123 | 2022 | Key proteins for hair types in sheep and goats |
| 36061207 | 2022 | Biallelic desmocollin 3 variant with hypotrichosis and skin vesicles |
| 35720332 | 2022 | Acantholysis mechanisms in pemphigus |
| 35711465 | 2022 | Dsg1 and Dsg3 in desmosomes of pemphigus vulgaris skin |
| 35024684 | 2022 | Uterine leiomyomas and scalp gene expression in CCCA |
| 34878611 | 2022 | Independent DSG4 frameshift variants in cats with hair shaft dystrophy |
| 34425055 | 2022 | Desmosomal cadherins in health and disease (review) |
| 34843009 | 2021 | Hair microscopy in systemic disease in children |
| 34753940 | 2021 | Cashmere fineness genes and ceRNA network in goats |

Of the 318 hits, only about 95 have been listed here, and the rest were not fetched. The next page is at the `nextPageUrl` in the JSON, which I have not followed.

I fetched the Europe PMC core records for the ten PMIDs and the lite search for 2003 to 2021. Quotes are limited to 125 characters, so each record gets at most four short quoted fragments, with the rest paraphrased.

## Task 1: ten PMIDs

**43239938.** "Autosomal Recessive Monilethrix due to DSG4 Mutation: A Case Series with Review of Literature." First author Shajil C. Indian Dermatol Online J, 2026 (ahead of print).
- "The autosomal recessive (AR) variant is rarer and more severe than its autosomal dominant (AD) counterpart"
- "we report four cases of AR monilethrix, including one with a novel pathogenic DSG4 variant"
- "Genetic analysis of DSG4 mutations is frequently required for a definitive diagnosis."
- Paraphrase: monilethrix is defined by beaded hairs on microscopy or trichoscopy, and the recessive form can be subtle enough to miss on light microscopy. Three of the four cases carried previously reported mutations.

**35146972.** "Autosomal recessive monilethrix: Novel variants of the DSG4 gene in three Chinese families." First author Zhou C. Mol Genet Genomic Med, 2022.
- "a homozygous splice site variant c.2355 + 1G > A"
- "a homozygous 48,644 bp large deletion variant g.31381440_31430084del in the DSG4 gene"
- "All the patients had sparse, fragile hair involving the scalp, eyebrows, and eyelashes"
- Paraphrase: three families with onset at birth. Dermoscopy showed atypical beaded hairs and broken shaft fragments. Two further variants were found (heterozygous c.837del and c.2389C>T).

**34878611.** "Independent DSG4 frameshift variants in cats with hair shaft dystrophy." First author Kiener S. Mol Genet Genomics, 2022 (epub 2021-12-08).
- "revealed independent frameshift variants in each case, c.76del or p.Ile26fsLeu*4 in case no. 1"
- "Both identified DSG4 variants in the affected cats lead to premature stop codons"
- "were similar to those in mice with lanceolate hair phenotype"
- Paraphrase: two unrelated domestic shorthair cats with bulbous hair-shaft swellings. Whole-genome sequencing was compared with 61 controls. The authors describe the first pathogenic DSG4 variants reported in domestic animals.

**40439138.** "Clinical Features and Current Therapeutic Approaches to Monilethrix: A Systematic Review." First author Yu AC. Pediatr Dermatol, 2025.
- "A systematic review of 24 studies (16 pediatric only, 3 mixed adult and pediatric, 3 adult only, and 2 unspecified)"
- "topical and oral minoxidil as the most effective therapies"
- "oral retinoids and other treatments showed variable efficacy"
- Paraphrase: monilethrix is caused by keratin or DSG4 mutations. The authors call for more pediatric and long-term outcome studies.

**41306831.** "Effect of Oral Minoxidil on Monilethrix." First author Munhoz N. Int J Trichology, 2025. The Europe PMC record has no abstract, so no fragments or paraphrase are available.

**12705872.** "Desmoglein 4 in hair follicle differentiation and epidermal adhesion: evidence from inherited hypotrichosis and acquired pemphigus vulgaris." First author Kljuic A. Cell, 2003.
- "We identified a cadherin family member, desmoglein 4, which is expressed in the suprabasal epidermis and hair follicle."
- "We also show that DSG4 is an autoantigen in pemphigus vulgaris."
- "identifying mutations in families with inherited hypotrichosis, as well as in the lanceolate hair mouse"
- Paraphrase: DSG4 coordinates the switch from proliferation to differentiation in the hair follicle. Mutant mice show disrupted desmosomal adhesion.

**16439973.** "Mutations in the desmoglein 4 gene are associated with monilethrix-like congenital hypotrichosis." First author Shimomura Y. J Invest Dermatol, 2006.
- "we identified novel compound heterozygous mutations in the DSG4 gene of our patient"
- "On the maternal allele is a novel S192P transition within the extracellular cadherin II domain of DSG4"
- "on the paternal allele is a novel 2039insT mutation leading to the generation of unstable transcripts"
- Paraphrase: a Japanese patient first diagnosed as monilethrix, with no type II keratin mutations. The authors propose that the two conditions overlap.

**16533311.** "Desmoglein 4 is expressed in highly differentiated keratinocytes and trichocytes in human epidermis and hair follicle." First author Bazzi H. Differentiation, 2006.
- "DSG4 protein is expressed in the more highly differentiated layers of the epidermis."
- "DSG4 is expressed specifically in the hair shaft cortex, the lower hair cuticle"
- "Dsg4 localizes to desmosomes both in vitro and in vivo."
- Paraphrase: the same expression pattern appears in cultured keratinocytes. Tagged mouse and rat Dsg4 localizes to desmosomes. The authors argue this supports a role in hair shaft integrity.

**16382669.** "Desmoglein 4 mutations underlie localized autosomal recessive hypotrichosis in humans, mice, and rats." First author Bazzi H. J Investig Dermatol Symp Proc, 2005.
- "A large, intragenic deletion in the desmoglein 4 gene (DSG4)"
- "human LAH is allelic with the lanceolate hair (lah) mouse, as well as the lanceolate hair (lah) rat phenotype"
- "Typical hairs are fragile and break easily"
- Paraphrase: the condition maps to chromosome 18 and spares facial, pubic and axillary hair. Comparative genomics links the human and rodent lanceolate phenotypes.

**25251037.** "A novel deletion mutation in the DSG4 gene underlies autosomal recessive hypotrichosis with variable phenotype in two unrelated consanguineous families." First author Ullah A. Clin Exp Dermatol, 2015.
- "Sequence analysis of DSG4 revealed a novel deletion mutation (c.85-1_191del) in the affected subjects of both families."
- "Clinical investigation revealed typical hypotrichosis in the affected members of one family"
- "established linkage in both families to the DSG4 gene on chromosome 18q21"
- Paraphrase: the second family had monilethrix-like scalp hair. The authors conclude DSG4 mutations can cause both hypotrichosis and monilethrix-like hair.

## Task 2: lite search, 2003 to 2021

The query returned hitCount 120 and a nextCursorMark, so there are more pages. The verbatim JSON covered about 36 records. The rest came from a model summary, which I have marked as unverified. The summary's statement that hitCount was absent was wrong.

**Verbatim portion (PMID, year, title):**

| PMID | Year | Title |
|---|---|---|
| 33531747 | 2020 | A Case of Monilethrix with Trichoscopic Changes. |
| 33995349 | 2021 | Desmoglein-4 Deficiency Exacerbates Psoriasiform Dermatitis in Rats While Psoriasis Patients Displayed a Decreased Gene Expression of DSG4. |
| 34272078 | 2021 | Moniletrix of the scalp from almost normal aspect to total alopecia: variable intrafamilial expressiveness. |
| 30815452 | 2019 | "My Daughter Has Thin and Short Hair" |
| 30050820 | 2018 | Co-occurrence of Monilethrix and Type 1 Diabetes Mellitus. |
| 31332722 | 2019 | Genetic Hair Disorders: A Review. |
| 29770335 | 2018 | The Significance of Scalp Involvement in Pemphigus: A Literature Review. |
| 28839397 | 2017 | Discreet Monilethrix: De novo Mutation on the Example of Polish Families. |
| 25809918 | 2015 | A novel KRT86 mutation in a Turkish family with monilethrix, and identification of maternal mosaicism. |
| 25615553 | 2015 | An autosomal recessive mutation of DSG4 causes monilethrix through the ER stress response. |
| 25672313 | 2015 | Monilethrix: a typical case report with microscopic and dermatoscopic findings. |
| 33470013 | 2021 | Hair follicle dystrophy in a litter of domestic cats resembling lanceolate hair mutant mice. |
| 32055512 | 2020 | Monilethrix: A Report of Three Cases in Children Confirmed with Dermoscopy. |
| 21495994 | 2011 | A case of monilethrix caused by novel compound heterozygous mutations in the desmoglein 4 (DSG4) gene. |
| 26173648 | 2015 | Novel D323G mutation of DSG4 gene in a girl with localized autosomal recessive hypotrichosis clinically overlapped with monilethrix. |
| 24361867 | 2014 | To grow or not to grow: hair morphogenesis and human genetic hair disorders. |
| 19683850 | 2009 | Desmoglein 4 is regulated by transcription factors implicated in hair shaft differentiation. |
| 16543896 | 2006 | Mutations in the desmoglein 4 gene underlie localized autosomal recessive hypotrichosis with monilethrix hairs and congenital scalp erosions. |
| 30794648 | 2019 | Bald thigh syndrome in sighthounds-Revisiting the cause of a well-known disease. |
| 22628999 | 2012 | Monilethrix: A New Family with the Novel Mutation in KRT81 Gene. |
| 16575393 | 2006 | An autosomal recessive form of monilethrix is caused by mutations in DSG4: clinical overlap with localized autosomal recessive hypotrichosis. |
| 25429336 | 2014 | Genetic dissection of two Pakistani families with consanguineous localized autosomal recessive hypotrichosis (LAH). |
| 34501349 | 2021 | Pili Torti: A Feature of Numerous Congenital and Acquired Conditions. |
| 15617564 | 2004 | A spontaneous mutation in the desmoglein 4 gene underlies hypotrichosis in a new lanceolate hair rat model. |
| 24898506 | 2014 | [Alopecia and hypotrichosis in childhood: clinical features and diagnosis]. |
| 24778539 | 2013 | Monilethrix. |
| 17951043 | 2007 | Broken hearts, woolly hair, and tattered skin: when desmosomal adhesion goes awry. |
| 18677469 | 2008 | Mast cell hyperplasia in the skin of Dsg4-deficient hypotrichosis mice, which are long-living mutants of lupus-prone mice. |
| 16770573 | 2006 | Recurrent intragenic deletion mutation in desmoglein 4 gene underlies autosomal recessive hypotrichosis in two Pakistani families of Balochi and Sindhi origins. |
| 33926013 | 2021 | A Nonsense Variant in Hephaestin Like 1 (HEPHL1) Is Responsible for Congenital Hypotrichosis in Belted Galloway Cattle. |
| 15606503 | 2004 | Intragenic deletion in the Desmoglein 4 gene underlies the skin phenotype in the Iffa Credo "hairless" rat. |
| 34356054 | 2021 | A KRT71 Loss-of-Function Variant Results in Inner Root Sheath Dysplasia and Recessive Congenital Hypotrichosis of Hereford Cattle. |
| 18803659 | 2009 | Autosomal recessive woolly hair with hypotrichosis caused by a novel homozygous mutation in the P2RY5 gene. |
| 17392831 | 2007 | Localized autosomal recessive hypotrichosis due to a frameshift mutation in the desmoglein 4 gene exhibits extensive phenotypic variability within a Pakistani family. |
| 15081105 | 2004 | The lanceolate hair rat phenotype results from a missense mutation in a calcium coordinating site of the desmoglein 4 gene. |

Also in the verbatim portion, and already covered in Task 1: 16439973, 16533311, 16382669, 25251037, 15191570, 12705872, 16702971.

**Model-summary portion (unverified, shortened titles):** 23960388 (2013, desmogleins and hair); 34769105 (2021, epidermal barrier); 31645385 (2019, sparse scalp hair and vision loss); 31445571 (2019, forward genetic screening in skin); 23723505 (2013, monilethrix review); **16297213 (2005, DSG4 missense in cadherin interaction site)**; **15304105 (2004, recurrent DSG4 intragenic deletion in LAH)**; 15520410 (2004, locus at 3q26.33-q27.3); PMC3171848 (2011, genotrichoses session); 34631720 (2021, desmosomes as signaling hubs); 22189787 (2012, desmoglein as a target); 31559249 (2019, alopecia in autoimmune blistering); **18692037 (2008, Smad4-dependent Dsg4 expression in hair follicle)**; 667439 (2015, inherited heart and skin disorders); 17531221 (2007, epidermal keratin disease); 22670615 (2012, KRT86 monilethrix); 18692127 (2008, P2RY5 mutation); 20805970 (2009, hair abnormalities in junctional disorders); **15545999 (2004, DSG4 in pemphigus and SSSS)**; 21188029 (2010, monilethrix in siblings); 23960403 (2013, monilethrix variable expressivity); **16760845 (2006, LAH and recurrent DSG4 deletion, German title)**; 20182609 (2010, cadherins in genetic disease); 16922726 (2006, APMR2 locus); 17451405 (2007, APMR3 locus); 23063621 (2012, HOXC13 mutations); 21176769 (2011, keratin gene mutations); 30401459 (2018, LSS mutations); 26897375 (2016, t-flavanone and hair loss); 19765682 (2009, DSC3 nonsense mutation); 32741357 (2020, rat disease models); 21070332 (2011, LPAR6 mutation); 26288350 (2015, mouse skin carcinogenesis mutation); 26073755 (2015, dermatitis and metabolic wasting); 18445047 (2008, LIPH deletion); 23066499 (2012, LIPH mutation); 20467217 (2010, autoimmune skin diseases targeting desmogleins); 20213768 (2010, LIPH founder mutations); 27472364 (2016, PDE6H and LPAR6 variants); 25542773 (2015, Dsg3 deletion in mice); 16077256 (2005, desmosome gene mutations and hair); 25274756 (2014, genetics of skin disease); 25368015 (2014, desmosomes review); 17075192 (2006, desmoglein autoimmunity); 16773573 (2006, DSG2 mutations); 17333281 (2007, LIPH mutation); 16273389 (2006, APMR2 locus); 20203473 (2010, P-cadherin splice mutations); 27741315 (2016, hair shaft protein extraction); 19955337 (2009, desmosomes overview); 23481192 (2013, desmosome structure); 33575564 (2020, disease genes in mammals); 21191399 (2011, Foxn1 and HOXC13); 19365138 (2009, inbreeding and compound heterozygotes).

**Named items you asked about:**
- **Messenger 2005:** not found in any page I read.
- **Jackson/lahJ:** no dedicated record. The mouse lanceolate hair phenotype is covered by 12705872 and referenced by 18677469 and 33470013.
- **Zlotogorski 2006 = 16575393; Wajid 2007 = 17392831; Schaffer 2006 = 16543896; rat lah = 15617564 and 15081105; Iffa Credo rat = 15606503; cat = 34878611; Bazzi 2009 = 19683850.**

**Fragments for the records above that report human DSG4 mutations or Dsg4 animal models:**

**25615553.** "An autosomal recessive mutation of DSG4 causes monilethrix through the ER stress response." Kato M. J Invest Dermatol, 2015.
- "Genetic analysis revealed a homozygous mutation, c.2119delG (p.Asp707Ilefs*109), in the DSG4 gene"
- "The mutation has not been reported previously."
- "the mutant DSG4 lost its affinity to plakoglobin and accumulated in the endoplasmic reticulum"
- Paraphrase: a Japanese woman. Electron microscopy showed fewer desmosomes. The mutant protein is degraded in the ER, which the authors link to ER stress.

**26173648.** "Novel D323G mutation of DSG4 gene in a girl with localized autosomal recessive hypotrichosis clinically overlapped with monilethrix." Wang JM. Int J Dermatol, 2015.
- "A homozygous mutation A1103G in exon 8 of DSG4 was identified in the patient"
- "resulting in the substitution of an aspartic acid by glycine (D323G)"
- "DSG4 mutations have been reported in 14 pedigrees of LAH overlapping with monilethrix."
- Paraphrase: a two-year-old Chinese girl with cuticle damage and dysadhesion in the outer root sheath, and reduced DSG4 in the scalp epidermis.

**21495994.** "A case of monilethrix caused by novel compound heterozygous mutations in the desmoglein 4 (DSG4) gene." Farooq M. Br J Dermatol, 2011.
- "identification of novel compound heterozygous mutations, c.624delG (p.M208IfsX4) and c.2468G>A (p.W823X)"
- "the mutant DSG4 protein with the mutation p.W823X severely affects the affinity to plakoglobin protein"
- Paraphrase: a Japanese patient with sparse, fragile scalp hair since birth. Co-immunoprecipitation and immunofluorescence were used to test function.

**16770573.** "Recurrent intragenic deletion mutation in desmoglein 4 gene underlies autosomal recessive hypotrichosis in two Pakistani families ..." John P. Arch Dermatol Res, 2006.
- "a recurrent intragenic deletion mutation (Ex5_8del) was identified in DSG4 gene in two Pakistani families"
- "Manifestation of identical intragenic deletion mutation in eight Pakistani families, six reported earlier and two here"
- Paraphrase: the authors interpret the shared deletion as evidence of ancestral chromosome spread across ethnic groups.

**16575393 (Zlotogorski 2006).** The Europe PMC record has the abstract.
- "Since no mutations were found in these three hair keratin genes"
- "Sequencing of the main candidate gene from this region revealed four different mutations in desmoglein 4 (DSG4)."
- "a common haplotype in the homozygous state was found among all seven Iraqi patients, but not in 20 controls"
- Paraphrase: 12 Jewish families from Iraq, Iran and Morocco with monilethrix on microscopy but no vertical transmission.

**16543896 (Schaffer 2006).**
- "We report three siblings of Iraqi and Iranian origin with LAH that presented with congenital scalp erosions"
- "Novel compound heterozygous DSG4 mutations, including a splice-site mutation and a missense mutation"
- "a missense mutation that disrupts a conserved calcium-binding site in the extracellular (EC)2-EC3 interface"

**17392831 (Wajid 2007).** The Europe PMC record is a letter with no abstract, so no fragments are available.

**25429336.** This is not a DSG4 mutation report. The authors found no pathogenic P2RY5 mutation.
- "sequencing of P2RY5 gene in family B showed no pathogenic mutation."
- "Family A excluded all known diseased regions that is suggestive of some novel chromosomal disorder."

**15617564 (Meyer 2004, rat lah).**
- "revealed a homozygous C-to-T transition generating a premature termination codon within exon 8"
- "The mutant rats develop generalized alopecia except for partial hair growth on their heads."
- "providing further support for the crucial role of desmoglein 4 in hair shaft differentiation."
- Paraphrase: a spontaneous recessive hairless mutation in a congenic SHR line, mapped to rat chromosome 18p12.

**15081105 (Jahoda 2004, rat lah).**
- "we discovered a missense mutation in a naturally occurring lanceolate hair (lah) rat mutant"
- "Phenotypic analysis of lah/lah mutant rats revealed a striking hair shaft defect with the appearance of a lance head"
- "The mutation disrupts a critical calcium binding site bridging the second and third extracellular domains of Dsg4"

**15606503 (Bazzi 2004, Iffa Credo rat).**
- "found a large intragenic deletion encompassing nine exons of the gene"
- "confirms that the IC rat is allelic with the lanceolate hair (lah) mutations in mice and rats"
- "the subsequent processes of inner root sheath and hair shaft formation are severely disturbed"

**18677469 (Zhang 2008, Dsg4-deficient mice).**
- "We identified a mutation of a cadherin superfamily member, namely, desmoglein 4 (Dsg4), in early onset of death"
- "The mutation was induced by the insertion of an early transposon II-beta into intron 8 of Dsg4."
- "Mast cell hyperplasia was observed in the skin of EOD"
- Paraphrase: the mice are long-lived mutants of lupus-prone mice. The authors suggest disorganized anagen follicles offer niches for mast cell precursors.

**33470013 (Rostaher 2021, cats).** This describes cat hair dystrophy resembling lanceolate hair. The abstract does not report a DSG4 variant.
- "A new congenital hair-shaft abnormality resembling the lanceolate hair phenotype of rodents"
- "Light and scanning electron microscopy of the hairs revealed lance- or spear-head shaped defects of the hair tip."
- "There was a statistically significant decrease in sulfur content just below the defects in the hair shafts"
- Paraphrase: four domestic shorthair kittens, compared with Dsg4 lahJ and Krt75 mutant mice.

**19683850 (Bazzi 2009, Differentiation).** This is an expression-regulation study, not a mutation report.
- "Desmoglein 4 (DSG4) is the major desmosomal cadherin expressed in the hair shaft cortex"
- "In humans, mutations affecting either the hair keratins or DSG4 lead to beaded hair phenotypes with features of monilethrix."
- "We show that HOXC13, LEF1 and FOXN1 repress DSG4 transcription"
- Paraphrase: the Notch pathway is linked to DSG4 activation in the hair follicle. Mouse and rat data are included.

**Not covered:** I did not fetch any further pages of the lite search (about 84 hits remain), and I did not fetch the full text of any article.

## Europe PMC: six PMIDs

**16297213.** "A missense mutation in the cadherin interaction site of the desmoglein 4 gene underlies localized autosomal recessive hypotrichosis." First author Messenger AG. J Invest Dermatol, 2005. The Europe PMC record is a letter with no abstract, so there are no fragments or paraphrase.

**15304105.** "A recurrent intragenic deletion in the desmoglein 4 gene underlies localized autosomal recessive hypotrichosis." First author Moss C. J Invest Dermatol, 2004. Also a letter with no abstract in the record.

**18692037.** "Smad4-dependent desmoglein-4 expression contributes to hair follicle integrity." First author Owens P. Dev Biol, 2008.
- "Among them, Desmoglein 4 (Dsg4) was down-regulated in Smad4-deleted skin prior to the onset of hair follicle abnormalities"
- "BMP ligands, but not ligands of TGFbeta and Activin, induced endogenous Dsg4 expression."
- "Mutating the SBE of the Dsg4 promoter abrogated Smad4 transactivation of Dsg4."
- Paraphrase: a mouse study. Loss of Smad4 in keratinocytes lowers Dsg4, and BMP signalling regulates Dsg4 transcription. The authors conclude that Dsg4 loss contributes to hair follicle degeneration. This is not a human mutation study.

**33995349.** "Desmoglein-4 Deficiency Exacerbates Psoriasiform Dermatitis in Rats While Psoriasis Patients Displayed a Decreased Gene Expression of DSG4." First author Moreno-Sosa T. Front Immunol, 2021.
- "Oncins France Colony A (OFA) with Sprague-Dawley (SD) genetic background were used"
- "OFA rats displayed an intense skin inflammation while SD showed only mild inflammatory changes after IMQ treatment."
- "PSO displayed twofold less DSG4 expression than healthy samples"
- Paraphrase: Dsg4-deficient rats developed more severe imiquimod-induced psoriasiform inflammation, with more CD3+ T cells. Human psoriasis samples showed lower DSG4 expression. The authors suggest DSG4 could be a biomarker or therapeutic target.

**16760845.** "[Localised autosomal recessive hypotrichosis and recurrent intragenic deletion of the desmoglein 4 gene: good intercellular adhesion is a prerequisite for development of hair follicles]." First author Dereure O. Ann Dermatol Venereol, 2006. The record is in French and has no abstract, so there are no fragments or paraphrase.

**15545999.** "Defining the pathogenic involvement of desmoglein 4 in pemphigus and staphylococcal scalded skin syndrome." First author Nagasaka T. J Clin Invest, 2004.
- "Dsg4 was recognized by 30 (77%) of 39 pemphigus sera containing anti-Dsg1 IgG"
- "Dsg4 was not cleaved by exfoliative toxins that induce blisters in SSSS."
- "Thus, pemphigus sera show Dsg4 reactivity due to cross-reactivity of a subset of anti-Dsg1 IgG"
- Paraphrase: Dsg4 reactivity in pemphigus sera comes from cross-reacting anti-Dsg1 antibodies. Those antibodies did not cause blisters in neonatal mice. The authors suggest Dsg4 may have roles beyond adhesion.

## Orphanet

The fetch of https://www.orpha.net/en/disease/detail/170943 returned a browser verification page ("Vérification de la connexion ... protégé par haphash") and no disease content. I did not try a variant URL or search page to get around the check. I cannot confirm the ORPHA code, prevalence, or ICD-10/ICD-11 codes, and I have not filled them in from memory. The code 170943 was your suggestion and is unverified. The page needs to be checked in a browser.

## ClinVar

The fetch of https://www.ncbi.nlm.nih.gov/clinvar/?term=DSG4%5Bgene%5D returned a reCAPTCHA page, so I have no ClinVar counts. I did not try the E-utilities endpoint, because it is on the same NCBI host that returned the bot check. You can run the esearch query yourself (db=clinvar, term=DSG4[gene]) and count the pathogenic and likely pathogenic classifications from the results.

# Hypotrichosis 6 (HYPT6; DSG4-related localized autosomal recessive hypotrichosis / autosomal recessive monilethrix): research report

**How I scoped this:** The report covers MONDO:0011932 (hypotrichosis 6), OMIM:607903, which is caused by biallelic variants in **DSG4** (desmoglein 4; HGNC:21307 (DSG4)). The literature describes the same DSG4 disorder as "localized autosomal recessive hypotrichosis (LAH)" and as "autosomal recessive monilethrix". Both labels are included here because primary sources treat them as one allelic spectrum.

**Limits on what I could retrieve:** PubMed, ClinVar and Orphanet pages were blocked for automated fetching (a cookie wall, a CAPTCHA and a bot-check page). I took abstracts from Europe PMC records instead. Quoted fragments are verbatim but short, under about 125 characters each. I could not retrieve the Orphanet code, ICD codes, ClinVar variant counts or gnomAD frequencies, and I mark those gaps where they occur. Several key 2004–2007 mutation reports are letters with no abstract (PMIDs 15191570, 15304105, 16297213, 17392831, 16760845). Where I cite them, the details come from secondary summaries (MedlinePlus, OMIM-derived pages, search snippets).

---

## 1. Disease information

**Overview.** Hypotrichosis 6 is a rare autosomal recessive hair disorder caused by biallelic loss-of-function variants in **DSG4**, the gene for desmoglein 4, a desmosomal cadherin. The hair is sparse, short and fragile, and often beaded (monilethrix-like). It mainly affects the scalp, trunk and limbs, starts at birth or in early infancy, and lasts for life.
- Bazzi et al. 2005 (PMID 16382669) describe LAH as mapping to chromosome 18 and caused by "A large, intragenic deletion in the desmoglein 4 gene (DSG4)". They note that "Typical hairs are fragile and break easily".
- MedGen (https://ncbi.nlm.nih.gov/medgen/335812) places DSG4 at 18q12.1. Ullah et al. 2015 (PMID 25251037) report linkage "to the DSG4 gene on chromosome 18q21". The difference is in cytoband notation only; it is the same gene.

**Identifiers** (from the OLS MONDO record for MONDO:0011932 unless stated otherwise):
- **MONDO:** MONDO:0011932 (hypotrichosis 6)
- **OMIM:** 607903 (disease). The DSG4 gene entry is OMIM 607892, as listed by MedlinePlus (https://medlineplus.gov/genetics/gene/dsg4).
- **MeSH:** C564312 (supplementary concept)
- **UMLS:** C1842839
- **MedGen:** 335812
- **GARD:** 0015423
- **DOID:** 0110703
- **Orphanet / ICD-10 / ICD-11:** The MONDO record carries no Orphanet or ICD cross-reference, and the Orphanet page could not be retrieved. These are **not verified**.

**Synonyms** (MONDO): hypotrichosis type 6; DSG4 hypotrichosis; HYPT6; LAH1; autosomal recessive localised hypotrichosis; hypotrichosis caused by mutation in DSG4; hypotrichosis, localized, autosomal recessive 1; monilethrix-like hypotrichosis. The literature also uses "autosomal recessive monilethrix (DSG4)" (PMIDs 16575393, 35146972, 43239938).

**Source type.** Knowledge of this disease is aggregated at disease level from case reports and family studies, mostly consanguineous pedigrees. No EHR-based or registry cohorts were found.

---

## 2. Etiology

**Causal factors.** The disease is purely genetic: biallelic (homozygous or compound heterozygous) pathogenic DSG4 variants.
- Kljuic et al. 2003 (*Cell*, PMID 12705872) identified the gene "identifying mutations in families with inherited hypotrichosis, as well as in the lanceolate hair mouse".

**Genetic risk factors**
- **Parental consanguinity.** Most reported families are consanguineous: Pakistani (PMIDs 15191570, 16770573, 17392831, 25251037), Iraqi/Iranian Jewish (PMID 16575393) and Chinese (PMID 35146972).
- **Founder alleles.**
  - **Pakistan:** EX5_8del. John et al. 2006 (PMID 16770573) report the "identical intragenic deletion mutation in eight Pakistani families, six reported earlier and two here". They attribute this to an ancestral chromosome that spread across ethnic groups.
  - **Iraqi Jewish families:** Zlotogorski et al. 2006 (PMID 16575393) found "a common haplotype in the homozygous state ... among all seven Iraqi patients, but not in 20 controls".
- **Modifier genes:** none identified.
- **GWAS:** no relevant data found.

**Environmental risk factors.** None are known. As in monilethrix generally, friction and mechanical trauma are assumed to make breakage of fragile shafts worse. This is inferred; no study tested it for HYPT6.

**Protective factors.** None identified, genetic or environmental.

**Gene–environment interactions.** None described in humans.
- In a related rat finding, Dsg4-deficient OFA rats developed "an intense skin inflammation" after topical imiquimod, whereas Sprague-Dawley controls showed only mild changes (Moreno-Sosa 2021, PMID 33995349). This is an animal model of psoriasiform dermatitis, not of HYPT6 itself.

---

## 3. Phenotypes

| Phenotype | Suggested HPO term | Onset / course | Frequency and evidence |
|---|---|---|---|
| Sparse, short scalp hair | HP:0002209 (Sparse scalp hair) | Congenital or infancy; lifelong; often stable | Essentially all reported cases (PMIDs 16382669, 35146972) |
| Hypotrichosis (overall) | HP:0008070 (Sparse hair) — "Hypotrichosis" is an exact synonym | Congenital | Defining feature |
| Fragile hair, breaks easily | HP:0002299 (Brittle hair) | Congenital | "Typical hairs are fragile and break easily" (PMID 16382669) |
| Beaded hair shafts | HP:0032470 (Monilethrix) | Infancy | Common. Reported in Iraqi/Iranian Jewish families (PMID 16575393), Japanese and Chinese cases (PMIDs 16439973, 25615553, 35146972), and one of two Pakistani families (PMID 25251037). Can be subtle on light microscopy (PMID 43239938). |
| Sparse eyebrows | HP:0045075 (Sparse eyebrow) | Congenital | Variable. Present in all patients of three Chinese families: "sparse, fragile hair involving the scalp, eyebrows, and eyelashes" (PMID 35146972) |
| Sparse eyelashes | HP:0000653 (Sparse eyelashes) | Congenital | Variable (PMID 35146972; MedlinePlus) |
| Sparse body/limb hair | HP:0002231 (Sparse body hair) | Childhood | Common in LAH: chest, arms and legs (MedlinePlus summary) |
| Sparse axillary hair | HP:0002215 (Sparse axillary hair) | Puberty | Variable. Facial, pubic and axillary hair are often relatively spared (PMID 16382669) |
| Follicular papules / follicular hyperkeratosis | HP:0007502 (Follicular hyperkeratosis), HP:0200034 (Papule) | Childhood | Commonly described in LAH and monilethrix. I did not retrieve a quantitative source, so treat as unquantified. |
| Pruritus of scalp/skin | HP:0000989 (Pruritus) | Variable | Described in LAH. Unquantified; primary source not retrieved. |
| Congenital scalp erosions | No verified HPO term | Neonatal | Three siblings of Iraqi/Iranian origin "presented with congenital scalp erosions" (Schaffer 2006, PMID 16543896) |
| Abnormal hair shaft morphology (cuticle damage) | HP:0001595 (Abnormal hair morphology) | — | Cuticle damage and outer root sheath dysadhesion in a D323G patient (PMID 26173648) |
| Inheritance / onset | HP:0000007 (Autosomal recessive inheritance); HP:0003577 (Congenital onset) | — | — |

**Severity and expressivity.** Severity is variable, even within one family.
- Wajid et al. 2007 (PMID 17392831) describe LAH from a frameshift "exhibits extensive phenotypic variability within a Pakistani family" (title).
- Ullah et al. 2015 (PMID 25251037) found that the same c.85-1_191del variant gave "typical hypotrichosis in the affected members of one family" and monilethrix-like hair in the other.
- Shajil et al. 2026 (PMID 43239938): "The autosomal recessive (AR) variant is rarer and more severe than its autosomal dominant (AD) counterpart." The comparison is with keratin-related autosomal dominant monilethrix.

**Quality of life.** No validated quality-of-life studies (EQ-5D, SF-36, DLQI) were found for HYPT6. The main impact is assumed to be psychosocial distress from visible hair loss (inferred).

---

## 4. Genetic and molecular information

**Causal gene.** DSG4, desmoglein 4: HGNC:21307 (DSG4); OMIM gene 607892; located at 18q12.1 within the desmoglein/desmocollin cluster.
- Normal expression (Bazzi 2006, PMID 16533311): "DSG4 is expressed specifically in the hair shaft cortex, the lower hair cuticle", and also in the upper inner root sheath cuticle and the highly differentiated epidermal layers.

**Reported pathogenic variants.** All are germline and biallelic. Somatic involvement is not applicable.

| Variant (as reported) | Type | Population | Phenotype | PMID |
|---|---|---|---|---|
| EX5_8del (large intragenic deletion) | Structural (multi-exon deletion), recurrent founder | Pakistani (≥8 families) | LAH | 12705872, 15191570, 15304105, 16770573 |
| c.85-1_191del | Splice/deletion | Pakistani (2 families) | Hypotrichosis or monilethrix-like | 25251037 |
| Frameshift (exact nomenclature not retrieved) | Frameshift | Pakistani | LAH, variable expressivity | 17392831 |
| Missense in the cadherin interaction site (details not retrieved) | Missense | — | LAH | 16297213 |
| p.S192P + c.2039insT | Missense (EC2) + frameshift ("unstable transcripts") | Japanese | Monilethrix-like | 16439973 |
| Four different DSG4 mutations, plus a shared Iraqi haplotype | Mixed | Iraqi, Iranian and Moroccan Jewish (12 families) | AR monilethrix | 16575393 |
| Splice-site + missense disrupting "a conserved calcium-binding site in the extracellular (EC)2-EC3 interface" | Compound heterozygous | Iraqi/Iranian | LAH with monilethrix and scalp erosions | 16543896 |
| c.624delG (p.M208IfsX4) + c.2468G>A (p.W823X) | Frameshift + nonsense | Japanese | Monilethrix | 21495994 |
| c.2119delG (p.Asp707Ilefs*109), homozygous | Frameshift | Japanese | Monilethrix | 25615553 |
| c.1103A>G, p.D323G (exon 8), homozygous | Missense | Chinese | LAH overlapping with monilethrix | 26173648 |
| c.2355+1G>A, homozygous; 48,644-bp deletion g.31381440_31430084del, homozygous; c.837del; c.2389C>T | Splice, large deletion, frameshift, nonsense/missense | Chinese (3 families) | AR monilethrix | 35146972 |
| One novel variant (details not retrieved) | — | Indian | AR monilethrix | 43239938 |

- **Count of affected families.** In 2015, Wang et al. (PMID 26173648) stated: "DSG4 mutations have been reported in 14 pedigrees of LAH overlapping with monilethrix." MedlinePlus states that at least 10 DSG4 mutations cause autosomal recessive hypotrichosis.
- **ACMG/ClinVar classifications:** not retrievable (ClinVar was blocked). EX5_8del and the homozygous truncating variants segregate in consanguineous families and have functional support, consistent with pathogenic status. This is an inference, not a retrieved classification.
- **Population allele frequencies (gnomAD):** not retrieved.

**Functional consequence: loss of function.**
- Truncating alleles and large deletions predominate.
- The p.W823X allele "severely affects the affinity to plakoglobin protein" (PMID 21495994).
- The c.2119delG mutant "lost its affinity to plakoglobin and accumulated in the endoplasmic reticulum" (PMID 25615553).
- The rat lah missense allele "disrupts a critical calcium binding site bridging the second and third extracellular domains of Dsg4" (PMID 15081105).
- No gain-of-function or dominant-negative mechanism has been shown. Heterozygous carriers are unaffected.

**Modifier genes:** none known. **Epigenetic contribution:** none reported. **Chromosomal abnormalities:** none, apart from intragenic deletions, which are the main structural variants.

**Upstream regulators of DSG4** (relevant to mechanism, not causal for the disease):
- HOXC13, LEF1 and FOXN1 "repress DSG4 transcription", while Notch signalling is associated with activating DSG4 (Bazzi 2009, PMID 19683850).
- BMP/Smad4 signalling induces Dsg4 in mice (Owens 2008, PMID 18692037).

---

## 5. Environmental information

There are no causal environmental factors, lifestyle factors or infectious agents. Not applicable beyond the presumed aggravation by mechanical trauma noted in Section 2.

---

## 6. Mechanism and pathophysiology

**Causal chain**
1. Biallelic germline DSG4 loss-of-function variants (large deletions, frameshift/nonsense, splice, or calcium-site missense) **lead to** absent, unstable or non-functional desmoglein 4 protein.
   - Shown for unstable transcripts (PMID 16439973), ER retention and degradation (PMID 25615553), and disrupted Ca²⁺-binding EC2–EC3 sites (PMIDs 15081105, 16543896).
2. Loss of DSG4 **results in** failed desmosome assembly or adhesion in DSG4-dependent cells. In Japanese patients, mutant DSG4 loses binding to plakoglobin (PMIDs 21495994, 25615553), and electron microscopy shows fewer desmosomes (PMID 25615553).
   - **Branch (a):** In mutant mice, "disrupted desmosomal adhesion" (PMID 12705872).
   - **Branch (b):** For some missense or frameshift alleles, misfolded DSG4 accumulates in the ER and **leads to** an ER stress response (PMID 25615553; shown in vitro, its contribution in vivo is inferred).
3. DSG4 is the "major desmosomal cadherin expressed in the hair shaft cortex" (PMID 19683850). Its loss therefore **leads to** poor cell–cell cohesion among differentiating cortical trichocytes, lower hair cuticle cells and upper inner root sheath cuticle cells (PMID 16533311).
4. Defective adhesion **disrupts** the coordinated switch from proliferation to differentiation in the hair follicle precortex (PMID 12705872).
   - In the Iffa Credo rat, "the subsequent processes of inner root sheath and hair shaft formation are severely disturbed" (PMID 15606503).
5. Abnormal keratinization of the hair shaft **results in** structurally weak shafts with focal constrictions or swellings: beading in humans, lance-head swellings in rodents (PMIDs 15081105, 16575393). The beading mechanism in humans is inferred from histology and the animal data.
6. Fragile shafts **break** at weak points, which **results in** short, sparse hair and clinical hypotrichosis.
   - **Branch:** In the epidermis, reduced DSG4 in the suprabasal layers may contribute to follicular hyperkeratosis or papules and, rarely, scalp erosions (PMIDs 16543896, 26173648). This is inferred.
7. Disordered anagen follicles may be secondarily associated with mast cell hyperplasia (mouse, PMID 18677469). In rats, Dsg4 deficiency increases susceptibility to inflammation (PMID 33995349). Neither is established in humans.

**Coverage of the mechanism checklist**
- **Molecular pathways (upstream):**
  - HOXC13, LEF1 and FOXN1 repress DSG4 (in vitro).
  - Notch signalling is correlated with DSG4 activation or maintenance (PMID 19683850).
  - BMP→Smad4 induces Dsg4; mutating the Smad-binding element in the promoter "abrogated Smad4 transactivation of Dsg4" (PMID 18692037).
- **Protein dysfunction:** loss of function, misfolding and ER retention, loss of plakoglobin binding, and disruption of Ca²⁺ coordination.
- **Immune involvement:** not part of HYPT6 itself.
  - DSG4 is recognized by pemphigus sera, but "due to cross-reactivity of a subset of anti-Dsg1 IgG" (Nagasaka 2004, PMID 15545999).
  - Kljuic 2003 reported "DSG4 is an autoantigen in pemphigus vulgaris" (PMID 12705872).
- **Metabolic and lipid changes:** none reported.
  - In cat hair dystrophy resembling lanceolate hair, sulfur content was significantly lower just below the shaft defects (PMID 33470013).
- **Omics, single-cell, spatial and CRISPR screens:** none specific to HYPT6 found.

**Suggested GO terms** (IDs verified):
- GO:0030057 (desmosome)
- GO:0098609 (cell-cell adhesion)
- GO:0005509 (calcium ion binding)
- GO:0001942 (hair follicle development)
- GO:0030216 (keratinocyte differentiation)
- GO:0042633 (hair cycle)

**Suggested CL terms:**
- CL:0000312 (keratinocyte)
- CL:0002562 (hair germinal matrix cell); "trichocyte" is an exact synonym
- CL:0010000 (keratinized cell of hair follicle), for cortical trichocytes
- CL:0002560 (inner root sheath cell)

---

## 7. Anatomical structures affected

- **Organ and system:** Skin and its appendages (integumentary system), mainly hair. No internal organs are involved.
- **Primary sites:**
  - UBERON:0002073 (hair follicle)
  - UBERON:0002074 (hair shaft)
  - UBERON:0002077 (cortex of hair)
  - UBERON:0002076 (cuticle of hair)
  - UBERON:0005941 (hair inner root sheath)
  - UBERON:0001003 (skin epidermis), the suprabasal layers
- **Body locations:**
  - UBERON:0000403 (scalp), which is mainly affected
  - UBERON:0010163 (eyebrow) and UBERON:0001702 (eyelash), affected variably
  - Trunk and limb hair are affected; facial, pubic and axillary hair are often relatively spared (PMID 16382669)
- **Subcellular:** GO:0030057 (desmosome); the ER for mutant protein accumulation (PMID 25615553).
- **Laterality:** bilateral and diffuse. No lateralization reported.

---

## 8. Temporal development

- **Onset:** Congenital or neonatal. Chinese families had onset at birth (PMID 35146972), and a Japanese patient had sparse hair "since birth" (PMID 21495994). Hair may look normal at birth and then be replaced by fragile, sparse hair during infancy; this pattern is reported for monilethrix in general, and I did not retrieve a specific HYPT6 source for it.
- **Course:** Chronic and lifelong. Generally stable, with variable expressivity. No staging system exists.
- **Remission:** No spontaneous remission is documented. Partial improvement with minoxidil is reported in the broader monilethrix literature (Section 12).
- **Critical periods:** None defined. Early diagnosis mainly helps avoid repeated workups and supports counseling.

---

## 9. Inheritance and population

- **Inheritance:** Autosomal recessive (HP:0000007).
- **Penetrance:** Appears complete in biallelic individuals. Heterozygotes are unaffected.
- **Expressivity:** Variable, both within and between families (PMIDs 17392831, 25251037).
- **Anticipation and germline mosaicism:** None reported.
- **Founder effects:**
  - EX5_8del in Pakistan, across Balochi, Sindhi and other ethnic groups (PMID 16770573).
  - A shared haplotype among Iraqi Jewish patients (PMID 16575393).
- **Consanguinity:** Major role (see Section 2).
- **Prevalence and incidence:** Unknown. The figure MedlinePlus cites, about 1 in 10,000 in Japan (https://medlineplus.gov/genetics/condition/autosomal-recessive-hypotrichosis), covers **all** autosomal recessive hypotrichosis, which is mostly LIPH- and LPAR6-related. It is not a DSG4-specific figure. Fewer than about 30 families appear to have been reported worldwide (inferred from the reports above).
- **Carrier frequency:** Not retrieved.
- **Geography:** Pakistan, Iraq, Iran and Morocco (Jewish communities), Japan, China and India (PMIDs listed above). A UK report also exists (Moss 2004, PMID 15304105; the population was not retrieved from the abstract-less letter).
- **Sex ratio:** No sex bias expected or reported (autosomal).

---

## 10. Diagnostics

- **Clinical examination and trichoscopy:**
  - Dermoscopy shows "atypical beaded hairs" and broken shaft fragments (PMID 35146972).
  - Monilethrix is defined by beaded hair on microscopy or trichoscopy, but the autosomal recessive form may be missed on light microscopy (PMID 43239938).
- **Light and electron microscopy of hair:** shows beading (nodes and internodes), cuticle damage and fractures. Electron microscopy of skin shows reduced desmosomes (PMID 25615553).
- **Histology and immunohistochemistry:** reduced DSG4 staining in scalp epidermis (PMID 26173648), and outer root sheath dysadhesion.
- **Laboratory or biochemical tests and imaging:** none specific.
- **Genetic testing:**
  - "Genetic analysis of DSG4 mutations is frequently required for a definitive diagnosis" (PMID 43239938).
  - A suitable approach is a hair-disorder gene panel or exome sequencing that includes DSG4, the hair keratin genes KRT81/KRT83/KRT86, and the other autosomal recessive hypotrichosis genes LIPH and LPAR6. Many families have been diagnosed by homozygosity mapping or linkage followed by Sanger sequencing (PMID 25251037).
  - The analysis must be able to detect copy-number and intragenic deletions, because EX5_8del and the 48.6-kb deletion are large (PMIDs 15191570, 35146972). Exome data needs CNV analysis, or MLPA/qPCR is needed; whole-genome sequencing captures these directly. The method recommendation is inferred from the variant spectrum.
  - Karyotyping, FISH, mitochondrial DNA testing and repeat-expansion testing are not relevant.
- **Differential diagnosis:**
  - Autosomal dominant monilethrix from KRT81/KRT83/KRT86 variants: vertical transmission; Zlotogorski et al. "no mutations were found in these three hair keratin genes" in their autosomal recessive families (PMID 16575393).
  - LIPH- and LPAR6-related autosomal recessive woolly hair/hypotrichosis (MedlinePlus).
  - Hypotrichosis simplex (e.g., LSS variants; PMIDs 36685177, 41442087).
  - DSC3-related hypotrichosis with skin vesicles (PMID 36061207).
  - Pili torti and other hair shaft dystrophies.
  - Acquired hair loss.
- **Screening:** No newborn screening. Carrier and cascade testing is possible in consanguineous families with a known variant.

---

## 11. Outcome and prognosis

- **Survival:** Normal life expectancy is expected. No disease-related mortality has been reported in humans.
  - The severe null mouse allele (lah^J) has been associated with weakness and death before weaning (MGI summary). This has no human counterpart.
- **Morbidity:** Cosmetic and psychosocial. Occasional pruritus and follicular papules; rarely, congenital scalp erosions (PMID 16543896).
- **Quality-of-life data:** None.
- **Prognostic factors:** None established. Allele type does not reliably predict severity, because the same variant can give different phenotypes (PMID 25251037).

---

## 12. Treatment

No disease-specific trials exist. Evidence comes from the wider monilethrix literature, which includes DSG4 cases.

- **Minoxidil** (topical or oral): CHEBI:6942 (minoxidil); NCIT:C47623 (Minoxidil).
  - A 2025 systematic review of 24 studies identified "topical and oral minoxidil as the most effective therapies"; "oral retinoids and other treatments showed variable efficacy" (Yu 2025, PMID 40439138).
  - A report on oral minoxidil in monilethrix exists (Munhoz 2025, PMID 41306831; abstract not available).
- **Oral retinoids** (acitretin and others): variable efficacy (PMID 40439138). They may help follicular keratosis (inferred).
- **Supportive care:** Avoid trauma and harsh cosmetic procedures, and use gentle hair care. Wigs or hairpieces are an option; no verified NCIT term was found for wigs. Offer psychosocial support.
- **Genetic counseling:** NCIT:C15240 (Genetic Counseling).
- **Pharmacogenomics:** not applicable.
- **Gene, cell, RNA, targeted and immune therapies:** none.
- **Clinical trials:** none found for HYPT6 or DSG4 (ClinicalTrials.gov was not searched directly; none appeared in the literature searches).

---

## 13. Prevention

- **Primary prevention:** Not applicable beyond genetic counseling.
- **Genetic screening:** For couples with a known familial DSG4 variant, carrier testing, prenatal diagnosis and PGT-M are possible. This applies standard autosomal recessive practice; no DSG4-specific guidance was found. The recurrence risk for carrier parents is 25%.
- **Tertiary prevention:** Gentle hair care to reduce breakage.
- **Vaccines, public health measures and prophylaxis:** not applicable.

---

## 14. Other species and natural disease

- **Mouse** (NCBITaxon:10090 (Mus musculus)):
  - The lanceolate hair (lah) mutation in Dsg4 was identified by Kljuic 2003 (PMID 12705872).
  - The lah^J allele is null and more severe; lah is hypomorphic (MGI, https://informatics.jax.org/marker/MGI:2661061).
  - The early-onset-of-death (EOD) mouse carries an early transposon II-beta insertion into intron 8 of Dsg4 and shows mast cell hyperplasia (PMID 18677469).
- **Rat** (NCBITaxon:10116 (Rattus norvegicus)):
  - lah rat: missense mutation in the calcium-coordinating site; "hair shaft defect with the appearance of a lance head" (Jahoda 2004, PMID 15081105).
  - Spontaneous nonsense mutation (premature stop in exon 8) in an SHR congenic line: "generalized alopecia except for partial hair growth on their heads" (Meyer 2004, PMID 15617564).
  - Iffa Credo "hairless" rat: "large intragenic deletion encompassing nine exons" (Bazzi 2004, PMID 15606503).
  - OFA rats (Dsg4-deficient): psoriasiform dermatitis model (PMID 33995349).
- **Domestic cat:**
  - Two unrelated domestic shorthair cats with hair shaft dystrophy carried independent frameshift variants, including "c.76del or p.Ile26fsLeu*4", which lead to premature stop codons. The phenotype "similar to those in mice with lanceolate hair phenotype" (Kiener 2022, PMID 34878611). These were the first DSG4 variants reported in a domestic animal.
  - A litter of kittens with a lanceolate-like defect has also been described (Rostaher 2021, PMID 33470013; no variant in that abstract).
  - An NCBITaxon ID for cat was not looked up, so none is given.
- **Comparative conservation:** Human LAH "is allelic with the lanceolate hair (lah) mouse, as well as the lanceolate hair (lah) rat phenotype" (PMID 16382669). Across species, the shared defect is a focally swollen or beaded, fragile hair shaft. Rodents show lance-head swellings, whereas humans show monilethrix-like beading.
- **Zoonotic potential:** not applicable. OMIA was not queried. Ortholog NCBI Gene IDs were not retrieved.

---

## 15. Model organisms

| Model | Type | Recapitulation | Limitations | PMID / resource |
|---|---|---|---|---|
| Dsg4^lah mouse | Spontaneous hypomorph | Sparse, rough hair; lance-head shaft enlargement at the breakpoint; disrupted desmosomal adhesion | Lance-shaped rather than beaded shafts | 12705872; MGI:2661061 |
| Dsg4^lah-J mouse | Spontaneous null | All pelage follicles abnormal from about P9; sparse, poorly formed desmosomes | More severe; pre-weaning death in severely affected animals, unlike humans | MGI (allele pages) |
| EOD mouse (transposon insertion) | Spontaneous, lupus-prone background | Hypotrichosis; mast cell hyperplasia | Confounded by genetic background | 18677469 |
| lah rat (Ca²⁺-site missense) | Spontaneous | Lance-head shaft defect | — | 15081105 |
| SHR-congenic lah rat (nonsense) | Spontaneous | Generalized alopecia | — | 15617564 |
| Iffa Credo rat (9-exon deletion) | Spontaneous | Severely disturbed inner root sheath and shaft formation | — | 15606503 |
| OFA rat | Dsg4-deficient | Used for inflammation and psoriasis susceptibility | Not a hair-disease model per se | 33995349 |
| HaCaT and other keratinocyte cultures | In vitro | DSG4 promoter regulation (HOXC13, LEF1, FOXN1, Notch, Smad4); mutant trafficking and ER stress | No hair-shaft context | 19683850, 18692037, 25615553 |

- **Applications of these models:** hair shaft differentiation, desmosome biology and transcriptional regulation of DSG4.
- **Not found:** iPSC, organoid, zebrafish or engineered knockout/knock-in models specific to HYPT6. IMPC data were not checked.

---

## Key references (PMIDs)

- 12705872 — Kljuic 2003, *Cell*
- 15191570 — Rafiq 2004, JID
- 15304105 — Moss 2004, JID
- 16297213 — Messenger 2005, JID
- 16382669 — Bazzi 2005, JID Symp Proc
- 16439973 — Shimomura 2006, JID
- 16575393 — Zlotogorski 2006, JID
- 16543896 — Schaffer 2006, JID
- 16533311 — Bazzi 2006, *Differentiation*
- 16702971 — Schweizer 2006, JID commentary
- 16770573 — John 2006, Arch Dermatol Res
- 17392831 — Wajid 2007, JID
- 19683850 — Bazzi 2009, *Differentiation*
- 18692037 — Owens 2008, *Dev Biol*
- 21495994 — Farooq 2011, BJD
- 25615553 — Kato 2015, JID
- 26173648 — Wang 2015, Int J Dermatol
- 25251037 — Ullah 2015, Clin Exp Dermatol
- 35146972 — Zhou 2022, Mol Genet Genomic Med
- 34878611 — Kiener 2022, Mol Genet Genomics
- 40439138 — Yu 2025, Pediatr Dermatol
- 41306831 — Munhoz 2025, Int J Trichology
- 43239938 — Shajil 2026, Indian Dermatol Online J
- 15081105 — Jahoda 2004
- 15617564 — Meyer 2004
- 15606503 — Bazzi 2004
- 18677469 — Zhang 2008
- 33995349 — Moreno-Sosa 2021
- 15545999 — Nagasaka 2004
- 33470013 — Rostaher 2021

**Web sources:**
- MedGen: https://ncbi.nlm.nih.gov/medgen/335812
- MedlinePlus, DSG4 gene: https://medlineplus.gov/genetics/gene/dsg4
- MedlinePlus, autosomal recessive hypotrichosis: https://medlineplus.gov/genetics/condition/autosomal-recessive-hypotrichosis
- MGI, Dsg4 marker: https://informatics.jax.org/marker/MGI:2661061
- MGI, OMIM:607903 disease page: https://www.informatics.jax.org/disease/OMIM:607903
- Europe PMC REST API: https://www.ebi.ac.uk/europepmc/webservices/rest/
- EBI OLS4: https://www.ebi.ac.uk/ols4/

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 32 |
| Resolved | 31 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 1 |
| Quoted claims checked | 19 |
| Quoted claims found in source | 18 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 31 |
| On topic | 24 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:12705872` *(abstract only)*: "disrupted desmosomal adhesion"
  - Text part not found as substring: 'disrupted desmosomal adhesion' (note: only abstract available for PMID:12705872, full text may contain this excerpt)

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
| Terms whose name was checked | 36 |
| Terms named correctly | 36 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:607903` (4 mentions)
- `MGI:2661061` (4 mentions)

39 of 42 terms resolved to a current term; the rest could not be looked up either way.
