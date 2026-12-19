---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-08T21:37:15.464635'
end_time: '2026-12-08T21:41:11.647057'
duration_seconds: 236.18
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Congenital Diarrhea 14
  mondo_id: MONDO:0976266
  category: Mendelian
  causal_genes: GRWD1
  omim_id: OMIM:621160
  synonyms: DIAR14; congenital diarrhea-14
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
  num_turns: 17
  total_cost_usd: 1.03865206
  session_id: 3aa7cb76-0ec7-4eff-baff-07fe90bdc4b5
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 71
  retrieval_calls: 68
  assistant_text_blocks: 2
citation_count: 16
reference_validation:
  total_references: 8
  verified: 8
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 11
  quotes_valid: 1
  quotes_unsupported: 10
  unsupported_quote_references:
  - PMID:40174224
  - PMID:25990725
  relevance_assessed: 8
  on_topic: 2
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 36
  verified: 31
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 19
  labels_matching: 19
  not_configured: 4
  not_configured_terms:
  - OMIM:621160
  - HSA:83743
  - MGI:2141989
  - RGD:1310649
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Congenital Diarrhea 14
- **MONDO ID:** MONDO:0976266 (if available)
- **Causal gene(s):** GRWD1
- **OMIM:** OMIM:621160
- **Synonyms:** DIAR14; congenital diarrhea-14
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Congenital Diarrhea 14** covering all of the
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

Bash seems restricted; I'll read the PDF directly.

# Congenital Diarrhea 14 (DIAR14; *GRWD1*-related congenital diarrhea and enteropathy): research report

**Scope and how the sources were gathered.** This report covers the disease given by **MONDO:0976266 (diarrhea 14, congenital)** and OMIM:621160. Its causal gene is ***GRWD1*** (glutamate-rich WD repeat-containing 1; HGNC:21270; NCBI Gene 83743).

- **One primary clinical source.** The only human clinical and functional evidence I found is one multicenter study: Gaibee Z, et al., "The Genetic Architecture of Congenital Diarrhea and Enteropathy," *N Engl J Med* 2025;392(13):1297–1309, PMID 40174224, PMC11968080, DOI 10.1056/NEJMoa2405333. I read its full text from a PDF copy (https://lafontainelab.com/wp-content/uploads/Gaibee2025.pdf). A Europe PMC search for GRWD1 together with diarrhea or enteropathy returned no other disease report on GRWD1.
- **Blocked databases.** OMIM (HTTP 403), NCBI Gene and PubMed (browser challenges) refused automated access, so I could not read the OMIM clinical synopsis directly.
- **Ontology IDs.** I checked these through the EBI OLS4 API.
- **Gaps are stated in each section.** Many template fields cannot be filled for a disease known from **two affected siblings in one family**.

---

## 1. Disease information

**Overview.** Congenital diarrhea and enteropathies (CODEs) are described as "a group of rare disorders that primarily affect the function of intestinal epithelial cells, leading to infantile-onset diarrhea and poor growth" (PMID 40174224). The abstract adds that "Congenital diarrhea and enteropathies (CODEs) are associated with high morbidity and mortality" (PMID 40174224).

- DIAR14 is the *GRWD1*-associated form.
- It was found in a brother–sister pair "who presented with diffuse arterial hypoplasia and diarrhea within the first years of life that was treated with parenteral nutrition" (PMID 40174224, full text).
- The authors conclude: "GRWD1 deficiency leads to defective ribosomal biogenesis that may result in systemic disease" (PMID 40174224).

**Identifiers**

| Resource | ID | Status |
|---|---|---|
| MONDO | MONDO:0976266 (diarrhea 14, congenital) | confirmed in OLS4 |
| Parent concept | MONDO:0000824 (congenital diarrhea) | confirmed in OLS4 |
| OMIM (phenotype) | 621160 | from the template; OMIM page blocked (403) |
| MedGen | C5830477 | seen in search results (https.ncbi.nlm.nih.gov/medgen/C5830477); content not read |
| KEGG Disease | H01174 (congenital diarrhea), which lists "(DIAR14) GRWD1 [HSA:83743]" | https://www.kegg.jp/entry/H01174 |
| Orphanet, ICD-10, ICD-11, MeSH | no DIAR14-specific entry found | at most, the generic congenital diarrhea codes apply |

**Synonyms:** diarrhea 14, congenital; DIAR14; congenital diarrhea 14. GeneCards links GRWD1 to "Diarrhea 14, Congenital" (https://www.genecards.org/card/GRWD1).

**Type of evidence.** The data come from individual patients: one research-sequenced family in the PediCODE consortium. They are not aggregated registry data.

## 2. Etiology

- **Cause.** The disease is monogenic. The affected siblings carry biallelic *GRWD1* missense variants in trans (compound heterozygous), discussed in Section 4.
- **Genetic risk factors.** The only known risk factor is carrying two pathogenic *GRWD1* alleles. No susceptibility loci, GWAS signals or modifier genes have been reported.
- **Environmental risk factors.** None reported. The disease is congenital or infantile and genetic.
- **Protective factors.** No genetic or environmental protective factors are reported.
- **Gene–environment interactions.** None reported, and there are no CTD data specific to DIAR14.

## 3. Phenotypes

The phenotypes below come only from the two siblings in PMID 40174224. Frequencies are therefore n/2 and cannot be generalized.

| Phenotype | Type | HPO term | Onset | Frequency | Notes |
|---|---|---|---|---|---|
| Chronic diarrhea | symptom | HP:0002028 (Chronic diarrhea); also HP:0002014 (Diarrhea) | "within the first years of life"; see HP:0003593 (Infantile onset) | 2/2 | Severe enough to need parenteral nutrition. Stool osmolality (secretory vs osmotic) was not reported in the main text. |
| Diffuse arterial hypoplasia | physical / vascular finding | no exact HPO term found. The OLS fallbacks (HP:0025495 Descending aorta hypoplasia; HP:0005290 Internal carotid artery hypoplasia) are not equivalent, so no term is suggested | not stated | 2/2 | This sign of systemic involvement is the main extra-intestinal feature. |
| Need for parenteral nutrition, implying intestinal failure or malabsorption | clinical management feature | no exact HPO term for "intestinal failure" | infancy | 2/2 | — |
| Poor growth | sign | HP:0001508 (Failure to thrive) is plausible, since the paper describes CODEs generally as causing "poor growth" | — | not stated for these siblings | — |

- **Severity, course and quality of life.** None of these is described. No EQ-5D, SF-36 or other quality-of-life data exist. Dependence on parenteral nutrition implies a heavy burden: central venous access and frequent hospital care.
- **Laboratory and histology.** No laboratory values or intestinal biopsy findings for the *GRWD1* siblings appear in the main text. The supplementary appendix was not accessed.

## 4. Genetic and molecular information

**Causal gene.** *GRWD1*.

- Identifiers: HGNC:21270; NCBI Gene 83743; Ensembl ENSG00000105447.
- Location: chromosome 19, GRCh38 approximately 48,445,983–48,457,022 (NCBI, via search result). I could not confirm the cytoband.
- Aliases: WDR28, RRB1, CDW4.
- Protein: 446 amino acids.
- The NEJM figure shows **seven WD40 repeats**. GeneCards and NCBI summaries say five, so the count differs by source.
- OMIM gene entry number: not retrieved (OMIM was blocked).

**Variants** (PMID 40174224, Fig. 2A; genomic coordinates as given in the paper, presumably GRCh37)

| Variant | Protein change | Inheritance | CADD | Domain |
|---|---|---|---|---|
| 19:48451128 A>G | p.His307Arg (H307R) | maternal | 25 | WD40 repeat 5 |
| 19:48452786 G>T | p.Val368Phe (V368F) | paternal | 28 | WD40 repeat 6 |

- **Zygosity.** Both siblings are compound heterozygous (H307R/V368F). Both parents are heterozygous and unaffected.
- **Variant type.** Missense, germline.
- **Conservation.** Both residues are conserved in human, mouse, zebrafish, *Drosophila*, *C. elegans* and yeast alignments (Fig. 2A).
- **ClinVar classification and gnomAD frequency.** Not retrieved. The study filtered for gnomAD allele frequency <0.01 and CADD >20 and called the variants "rare and damaging."
- **Functional consequence: loss of function (hypomorphic)**
  - Reduced binding to RPL3 and to ribosome-assembly factors.
  - Increased binding to prefoldin and CCT chaperones.
  - The proteins mislocalize to the cytoplasm.
  - The authors write: "the H307R and V368F GRWD1 variants were predominantly localized to the cytoplasm, and the wild-type protein was primarily localized to the nucleus" (PMID 40174224).
- **Modifier genes, epigenetics, chromosomal abnormalities.** None reported. GRWD1 itself is a histone-binding chromatin regulator, covered under the mechanism section.

## 5. Environmental information

Not applicable. No environmental, lifestyle or infectious contributors are reported.

## 6. Mechanism and pathophysiology

**Causal chain.** Steps 1–5 are partly demonstrated. Steps 6–8 are inferred.

1. Biallelic missense variants (H307R, V368F) alter conserved residues in GRWD1 WD40 repeats 5 and 6. This leads to a protein that is still made but functionally impaired. *[human genetics; PMID 40174224]*
2. The variant proteins are retained in the cytoplasm rather than the nucleus or nucleolus. *[demonstrated in transfected HeLa cells, cytosol:nucleus ratio P<0.001; PMID 40174224]*
3. The variant proteins lose their interaction with the ribosomal protein RPL3 and with large-subunit assembly factors (NOL8, NOL10, NOP14, SRFBP1, METTL18, UTP14A), and gain interactions with prefoldin and CCT folding chaperones. This results in defective RPL3 chaperone activity. *[BioID and orthogonal affinity purification in HEK293 cells; PMID 40174224]*
   - Background: yeast Rrb1 and worm GRWD-1 "are reported to act as chaperones for rpl3 and thus are critical to the formation and function of the ribosomal peptidyl transferase center" (PMID 40174224).
4. Impaired chaperoning of RPL3 leads to defective large ribosomal subunit biogenesis. *[inferred from interaction data; consistent with GRWD1's role in ribosome biogenesis per Gratenstein et al., Genomics 2005, PMID 15885502]*
5. Ribosome-biogenesis stress triggers nucleolar surveillance and activates p53. *[shown in zebrafish: "Differential RNA expression analysis of whole grwd1 crispant larvae … revealed perturbation in several ribosomal and p53-regulated genes, a finding consistent with the activation of nucleolar surveillance" (PMID 40174224)]*
   - **Branch:** wild-type GRWD1 also restrains p53 directly by competing with RPL11 for MDM2. Kayama et al. (EMBO Rep 2017, PMID 27856536) report that "The ribosomal protein L11 (RPL11) binds and inhibits the MDM2 ubiquitin ligase, thereby promoting p53 stability." Loss of GRWD1 function could therefore raise p53 activity through this route as well. *[in vitro, cancer cell lines; applying it to DIAR14 is inferred]*
6. p53 activation and reduced translational capacity in rapidly renewing intestinal epithelium lead to disrupted gut architecture: shorter gut, disorganized enterocytes, an irregular lumen, and enlarged goblet cells with increased goblet-cell area. *[zebrafish crispants; the link to p53 is inferred]*
7. Loss of epithelial integrity and absorptive capacity results in chronic diarrhea that requires parenteral nutrition. *[inferred]*
8. **Systemic branch:** GRWD1 is broadly expressed, so ribosome-biogenesis failure in other tissues may lead to the diffuse arterial hypoplasia seen in the siblings. *[inferred; the authors write that it "may result in systemic disease"]*

**Other GRWD1 functions that might contribute (untested in DIAR14).** GRWD1 is "a novel histone-binding protein that facilitates MCM loading through its influence on chromatin architecture" (Sugimoto et al., *Nucleic Acids Res* 2015, PMID 25990725). It thereby affects chromatin openness and the licensing of DNA replication origins.

**Suggested GO terms**

| Category | Terms |
|---|---|
| Biological process | GO:0042273 (ribosomal large subunit biogenesis); GO:0042254 (ribosome biogenesis); GO:1901797 (negative regulation of signal transduction by p53 class mediator); GO:0006334 (nucleosome assembly); GO:0006335 (DNA replication-dependent chromatin assembly) |
| Molecular function | GO:0042393 (histone binding) |
| Cellular component | GO:0005730 (nucleolus); GO:0005634 (nucleus); GO:0005737 (cytoplasm), the abnormal site where the variant proteins accumulate |

**Suggested CL terms:** CL:0000160 (goblet cell); CL:0019033 (enterocyte); CL:0002563 (intestinal epithelial cell).

**Molecular profiling.** Bulk RNA-seq of pooled *grwd1* crispant zebrafish (DESeq2) shows changes in ribosomal and p53-target genes (Fig. S5, not read). The BioID proteomics are described in step 3. No human transcriptomic, metabolomic, single-cell or spatial data exist.

## 7. Anatomical structures affected

- **Primary organ.** UBERON:0000160 (intestine). The exact segment is not specified for the patients; the zebrafish data concern the whole gut. UBERON:0002108 (small intestine) is the typical CODE target but was not confirmed for these patients.
- **Tissue.** UBERON:0001277 (intestinal epithelium).
- **Secondary or systemic.** UBERON:0001637 (artery), from the diffuse arterial hypoplasia.
- **Cells.** Goblet cells and enterocytes (CL terms in Section 6).
- **Subcellular.** Nucleolus and nucleus in normal function; cytoplasmic mislocalization with the disease variants.
- **Lateralization.** Not applicable; the involvement is diffuse.

## 8. Temporal development

- **Onset.** Congenital or infantile: diarrhea "within the first years of life." Suggested terms: HP:0003593 (Infantile onset); HP:0003577 (Congenital onset) cannot be confirmed for these patients.
- **Course, stages, remission and critical periods.** Not described. Dependence on parenteral nutrition suggests a chronic course, but no natural-history data exist.

## 9. Inheritance and population

- **Inheritance.** Autosomal recessive, HP:0000007 (Autosomal recessive inheritance). The evidence is compound heterozygosity in two affected sibs with heterozygous unaffected parents.
  - The family is not listed among the consanguineous families.
  - Across the cohort, "58 (94%) had autosomal recessive disorders" (PMID 40174224).
- **Penetrance and expressivity.** Unknown. Both siblings, one male and one female, were affected with similar features.
- **Prevalence and incidence.** Unknown. One family is reported worldwide.
- **Not known:** founder effect, carrier frequency, ancestry, geographic distribution, and sex ratio (affected so far: 1 male, 1 female).

## 10. Diagnostics

- **Recommended approach.** Exome or genome sequencing, ideally trio. The *GRWD1* variants were found by "Further interrogation of the exome data from patients with negative exome sequencing analysis" (PMID 40174224).
- **Cohort diagnostic yield.** The overall CODE yield was 48% (62/129).
  - Some variants needed genome or Sanger sequencing because of poor exome coverage.
  - *GRWD1* is a recently described gene and may be missing from older CODE panels.
- **Functional or research assays** (not clinical tests): subcellular localization of GRWD1, and the GRWD1–RPL3 interaction.
- **Clinical work-up.** For congenital diarrhea generally, stool electrolytes and osmolality to classify the diarrhea (per Thiagarajah et al., cited in PMID 40174224), plus intestinal biopsy. Vascular imaging may be relevant given the arterial hypoplasia. No *GRWD1*-specific laboratory, histologic or imaging signature has been published.
- **Differential diagnosis.** Other CODE genes in the PediCODE cohort, including:
  - *EPCAM* (tufting enteropathy)
  - *MYO5B* (microvillus inclusion disease)
  - *TTC7A*, *SKIV2L*, *SLC9A3*, *DGAT1*, *XIAP*, *NEUROG3*
  - newly reported *MYO1A* and *MON1A* (PMID 40174224)
- **Screening.** No newborn screening. Cascade carrier testing in families is possible once the variants are known.
- **Not applicable:** cytogenetic, microarray, mitochondrial DNA and repeat-expansion testing.

## 11. Outcome and prognosis

No survival, mortality, morbidity or quality-of-life data exist for DIAR14. For CODEs generally, the authors note that "patients often receive lifelong fluid and nutritional management" (PMID 40174224). Complications of long-term parenteral nutrition, such as catheter infections and liver disease, would be expected but have not been reported for these patients. There are no prognostic biomarkers.

## 12. Treatment

- **Supportive care.** Parenteral nutrition was used in both siblings: NCIT:C29484 (Total Parenteral Nutrition). Fluid and electrolyte management applies, as for CODEs generally.
- **Not available:** targeted, gene, RNA or cell therapies; clinical trials; pharmacogenomic data.
- **Speculative direction (not tested in DIAR14).** The p53-mediated nucleolar stress mechanism mirrors that of the ribosomopathies.

## 13. Prevention

- **Primary prevention.** Genetic counseling for carrier parents, whose recurrence risk is 25% per pregnancy under autosomal recessive inheritance.
- **Prenatal or preimplantation testing.** Possible once the familial variants are known.
- **Tertiary prevention.** Standard intestinal-failure care to prevent complications of parenteral nutrition.
- **Not applicable:** vaccination, behavioral and public-health measures.

## 14. Other species and natural disease

- **Orthologs:**
  - mouse *Grwd1* (MGI:2141989), in NCBITaxon:10090 (Mus musculus)
  - rat *Grwd1* (RGD:1310649)
  - zebrafish *grwd1*, in NCBITaxon:7955 (Danio rerio)
  - yeast *RRB1*, in NCBITaxon:4932 (Saccharomyces cerevisiae)
  - worm *grwd-1*, in NCBITaxon:6239 (Caenorhabditis elegans)
- **Conservation.** H307 and V368 are conserved from yeast to humans (Fig. 2A, PMID 40174224).
- **Naturally occurring animal disease.** I found none (OMIA not searched successfully).
- **Zoonotic potential.** Not applicable.

## 15. Model organisms

**Zebrafish F0 *grwd1* crispants** (CRISPR–Cas9; PMID 40174224)

- **Why a mosaic model.** "Because knockout of grwd1 was lethal in zebrafish," the authors made F0 mosaic mutants, which survive until 15 days after fertilization.
- **Phenotypes at 8 days after fertilization:**
  - normal body length
  - significantly shorter gut (P=0.001)
  - "disrupted intestinal architecture, including enlarged, rounded goblet cells, disorganized enterocytes, and irregular gut lumen surface"
  - greater goblet-cell area (P<0.001; H&E and Alcian blue staining)
  - ribosomal and p53-pathway transcript changes
- **What it recapitulates.** The intestinal epithelial disease, at the tissue level.
- **Limitations:**
  - mosaicism
  - a null-like allele rather than the patients' hypomorphic missense variants
  - early larval stage only
  - diarrhea and the arterial phenotype were not assessed

**Cell models**

- HEK293 Flp-In T-REx cells for BioID.
- HEK293T cells for Flag affinity purification.
- HeLa cells for localization.

**Not found:**

- **Mouse:** no published *Grwd1* knockout phenotype was found. IMPC and MGI phenotype pages were not accessed.
- **Organoids and iPSCs:** none reported.

**Resources:** ZFIN publication ZDB-PUB-250403-5; MGI:2141989.

---

## Key evidence items

| PMID | Evidence type | Claim |
|---|---|---|
| 40174224 | human genetics, zebrafish, in vitro | "we also uncovered and functionally characterized three novel genes associated with CODEs: GRWD1, MYO1A, and MON1A." It also reports the sibling pair, the H307R/V368F compound heterozygosity, the zebrafish gut phenotype, loss of RPL3 binding, and cytoplasmic mislocalization. |
| 15885502 | in vitro | GRWD1 was first described as a WD-repeat protein with "potential roles in myeloid differentiation and ribosome biogenesis" (Genomics 2005). |
| 27856536 | in vitro | GRWD1 negatively regulates p53 via the RPL11–MDM2 pathway (EMBO Rep 2017). |
| 25990725 | in vitro | GRWD1 is a histone-binding protein that facilitates MCM loading (Nucleic Acids Res 2015). |

## Key limitations

- **Evidence base.** One family (n=2) and one paper. The genotype–phenotype relationship, full clinical spectrum, natural history, prevalence and treatment response are all unknown.
- **Source access.** I could not read the OMIM clinical synopsis or the supplementary appendix (which has the patient tables and Fig. S5), so details such as stool studies, histology and vascular imaging are missing.
- **Gaps in ontology mapping.** No exact HPO terms exist for "diffuse arterial hypoplasia" or "intestinal failure."

**Sources**

- [Gaibee et al., NEJM 2025 (PMC11968080)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11968080/), PDF at [lafontainelab.com](https://lafontainelab.com/wp-content/uploads/Gaibee2025.pdf)
- [ZFIN ZDB-PUB-250403-5](https://www.zfin.org/ZDB-PUB-250403-5)
- [GeneCards GRWD1](https://www.genecards.org/card/GRWD1)
- [KEGG H01174](https://www.kegg.jp/entry/H01174+-ja)
- [MedGen C5830477](https://https.ncbi.nlm.nih.gov/medgen/C5830477/)
- [MGI:2141989](https://www.informatics.jax.org/marker/MGI:2141989)
- [Kayama et al. 2017 (Europe PMC, PMID 27856536)](https://pmc.ncbi.nlm.nih.gov/articles/PMC5210153)
- [Sugimoto et al. 2015 (PMC4499137)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4499137/)
- [GRWD1 – Wikipedia (PMID 15885502 citation)](https://en.wikipedia.org/wiki/GRWD1)
- [SickKids news](https://www.sickkids.ca/en/news/archive/2025/novel-genes-linked-to-rare-childhood-diarrhea)
- [Boston Children's Answers](https://answers.childrenshospital.org/genetics-congenital-diarrhea-enteropathy/)
- [UCLA Health release](https://www.uclahealth.org/news/release/multi-center-study-uncovers-genetic-underpinnings-congenital)
- [VUMC news](https://news.vumc.org/2025/04/04/study-details-genetic-architecture-of-congenital-diarrheal-disorders-in-infants/)
- [EBI OLS4](https://www.ebi.ac.uk/ols4/) (ontology IDs)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 8 |
| Resolved | 8 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 11 |
| Quoted claims found in source | 1 |
| Quoted claims **not** found in source | 10 |
| References weighed for topical relevance | 8 |
| On topic | 2 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

1 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:40174224`: "a group of rare disorders that primarily affect the function of intestinal epithelial cells, leading to infantile-onset diarrhea and poor growth"
  - closest text in source: "Congenital diarrhea and enteropathies (CODE) are a group of rare disorders that primarily affect intestinal epithelial cell function, leading to infantile onset diarrhea and poor growth"
- `PMID:40174224`: "who presented with diffuse arterial hypoplasia and diarrhea within the first years of life that was treated with parenteral nutrition"
  - closest text in source: "The first candidate gene, GRWD1, was identified in a sib pair (comprising a male and female) who presented with congenital diarrhea requiring parenteral nutrition and diffuse arterial hypoplasia"
- `PMID:40174224`: "GRWD1 deficiency leads to defective ribosomal biogenesis that may result in systemic disease"
  - closest text in source: "We conclude that GRWD1 deficiency results in defective ribosomal biogenesis, and specifically in the gut, goblet cell dysfunction resulting in a novel CODE"
- `PMID:40174224`: "the H307R and V368F GRWD1 variants were predominantly localized to the cytoplasm, and the wild-type protein was primarily localized to the nucleus"
  - closest text in source: "Finally, Flag-tagged versions of the H307R and V368F GRWD1 variants were predominantly localized to the cytoplasm and the wildtype protein was primarily localized to the nucleus in transfected HeLa cells (Figure 2G)"
- `PMID:40174224`: "are reported to act as chaperones for rpl3 and thus are critical to the formation and function of the ribosomal peptidyl transferase center"
  - closest text in source: "elegans) are reported to act as chaperones for rpl3 26 , 27 , and thus critical to the formation and function of the ribosomal peptidyl transferase center 28"
- `PMID:40174224`: "Differential RNA expression analysis of whole grwd1 crispant larvae … revealed perturbation in several ribosomal and p53-regulated genes, a finding consistent with the activation of nucleolar surveillance"
  - closest text in source: "Differential expression analysis and pathway analysis of whole 8 dpf grwd1 crispant larvae revealed perturbation in several ribosomal and p53 regulated genes (Figure 2D)"
- `PMID:25990725` *(abstract only)*: "a novel histone-binding protein that facilitates MCM loading through its influence on chromatin architecture"
  - closest text in source: "Taken together, these findings suggest that GRWD1 may be a novel histone-binding protein that regulates chromatin dynamics and MCM loading at replication origins."
- `PMID:40174224`: "58 (94%) had autosomal recessive disorders"
  - closest text in source: "Of these 62 diagnosed probands, 58 (94%) had autosomal recessive (AR) and 4 (6%) had X-linked disorders (Table S8)"
- `PMID:40174224`: "Further interrogation of the exome data from patients with negative exome sequencing analysis"
  - closest text in source: "Further interrogation of the exome data from patients with negative WES analysis revealed three novel candidate CODE genes based on genetic heritability, population frequency, CADD score, known gene function, or available animal models (detailed in Table S9)"
- `PMID:40174224`: "patients often receive lifelong fluid and nutritional management"
  - closest text in source: "Patients often require lifelong fluid and nutritional management"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 36 |
| Resolved | 31 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 4 |
| Terms whose name was checked | 19 |
| Terms named correctly | 19 |
| Terms named as a **different** term | 0 |

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MGI:2141989` - called "Grwd1", "mouse *Grwd1"
- `RGD:1310649` - called "Grwd1", "rat *Grwd1"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:621160` (1 mention)
- `HSA:83743` (1 mention)
- `MGI:2141989` (5 mentions), reported as "Grwd1", "mouse *Grwd1"
- `RGD:1310649` (1 mention), reported as "Grwd1", "rat *Grwd1"

31 of 36 terms resolved to a current term; the rest could not be looked up either way.