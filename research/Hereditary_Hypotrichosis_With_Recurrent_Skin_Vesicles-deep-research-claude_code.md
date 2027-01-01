---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-24T13:02:32.721987'
end_time: '2026-12-24T13:11:50.342390'
duration_seconds: 557.62
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Hereditary Hypotrichosis With Recurrent Skin Vesicles
  mondo_id: MONDO:0013136
  category: Mendelian
  causal_genes: DSC3
  omim_id: OMIM:613102
  synonyms: not recorded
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
  web_search_requests: 2
  num_turns: 16
  total_cost_usd: 1.5731478599999997
  session_id: 47c06be8-b847-4930-a705-8ba3010d3dc3
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 62
  retrieval_calls: 60
  assistant_text_blocks: 6
citation_count: 10
reference_validation:
  total_references: 13
  verified: 9
  not_found: 4
  unverifiable: 0
  confabulation_rate: 0.308
  quotes_checked: 4
  quotes_valid: 4
  quotes_not_checkable: 1
  relevance_assessed: 9
  on_topic: 5
  unresolved_references:
  - DOI:10.1016/j.ajhg.2009.08.015
  - DOI:10.1016/j.ajhg.2009.09.021
  - DOI:10.1016/j.jid.2019.10.015
  - DOI:10.1242/jcs.031518
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 27
  verified: 24
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 22
  labels_matching: 22
  not_configured: 2
  not_configured_terms:
  - OMIM:613102
  - ORPHA:217407
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Hereditary Hypotrichosis With Recurrent Skin Vesicles
- **MONDO ID:** MONDO:0013136 (if available)
- **Causal gene(s):** DSC3
- **OMIM:** OMIM:613102
- **Synonyms:** not recorded
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Hereditary Hypotrichosis With Recurrent Skin Vesicles** covering all of the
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

PMC is blocked by a bot-check. Let me try the Europe PMC API and the Frontiers site directly.

Bash curl needs approval (non-interactive). Let me use the fetch agent on Europe PMC and Frontiers full-text URLs instead.

Got PMIDs. Europe PMC's EBI host works. Let me pull abstracts and the open-access full text from there.

Rich detail. Now let me get the remaining primary sources (Ayub abstract, Payne letter, Onoufriadis 2020, mouse models) and ontology IDs.

Let me close remaining gaps: the Chen 2008 mouse paper, HGNC ID, and HPO/GO/CHEBI/NCIT/NCBITaxon terms.

I now have enough primary-source material to write the report. Note the two Bash/curl attempts and PMC full text were blocked, but Europe PMC's EBI API and OLS gave me the primary literature and ontology IDs. Writing the report inline now.

---

# Research Report: Hereditary Hypotrichosis with Recurrent Skin Vesicles (HYPTSV)

**MONDO:0013136 · OMIM:613102 · causal gene DSC3 (`HGNC:3037`)**

> **Interpretation note / scope:** This is an ultra-rare autosomal-recessive genodermatosis for which, as of this research, only **three or four families worldwide** have been reported in the primary literature. Because of this, large swaths of the template (quantitative epidemiology, survival/mortality statistics, clinical-trial treatment data, imaging databases, omics profiling, population allele frequencies) **have no disease-specific data to retrieve**, and I say so explicitly in each affected section rather than fill them from memory. The entire evidence base is human case reports plus two mouse studies. The disease is caused by biallelic (recessive) variants in **DSC3**, the gene encoding **desmocollin-3**, a desmosomal cadherin.

**Primary sources retrieved this session (all via Europe PMC):**
- **Ayub et al. 2009**, *Am J Hum Genet* 85(4):515–520 — landmark gene-discovery paper — **PMID 19765682**, DOI 10.1016/j.ajhg.2009.08.015 ([Europe PMC](https://europepmc.org/abstract/MED/19765682)).
- **Payne 2010** (correspondence), *Am J Hum Genet* 86(2):292 — **PMID 20159115**, DOI 10.1016/j.ajhg.2009.09.021 — "No evidence of skin blisters with human desmocollin-3 gene mutation" (a published challenge to the Ayub interpretation).
- **Onoufriadis et al. 2020**, *J Invest Dermatol* 140(6):1285–1288 — **PMID 31790667**, DOI 10.1016/j.jid.2019.10.015 — Egyptian family.
- **Al Hawsawi et al. 2022**, *Front Genet* 13:994509 — **PMID 36061207**, DOI 10.3389/fgene.2022.994509 — Saudi family ([full text, Europe PMC OA](https://europepmc.org/article/MED/36061207)).
- **Chen, Den & Koch 2008**, *J Cell Sci* 121(17):2844–2849 — **PMID 18682494**, DOI 10.1242/jcs.031518 — *Dsc3* epidermal-knockout mouse.
- **Den et al. 2006**, *J Cell Sci* 119(3):482–489 — **PMID 16418220**, DOI 10.1242/jcs.02769 — *Dsc3*-null mouse (embryonic lethal).

---

## 1. Disease Information

Hereditary hypotrichosis with recurrent skin vesicles (abbreviated **HYPTSV**) is a rare autosomal-recessive ectodermal disorder characterized by **sparse, fragile scalp hair, absent or sparse eyebrows and eyelashes, and recurrent fluid-filled vesicles** on the scalp and over much of the body, with sparing of the oral mucosa. It was first delineated as a distinct Mendelian entity by Ayub et al. in a consanguineous Afghan family, who mapped and identified the causal gene **DSC3** (PMID 19765682). The abstract of that paper reports that "all four affected individuals showed sparse and fragile hair on scalp" together with recurrent skin vesicles (PMID 19765682).

**Key identifiers:**
- **MONDO:** `MONDO:0013136 (hereditary hypotrichosis with recurrent skin vesicles)` (confirmed via EBI OLS).
- **OMIM:** 613102.
- **Orphanet:** ORPHA:217407 (per NCBI MedGen C2751292).
- **MedGen:** C2751292.
- **KEGG DISEASE:** H00782 ("Hypotrichosis and recurrent skin vesicles").
- **LOVD disease:** #03256 (HYPTSV).
- **ICD-10 / ICD-11 / MeSH:** No dedicated code was retrievable; the condition is not individually enumerated in ICD-10/11 or as a MeSH descriptor. **Not available.**

**Synonyms / alternative names:** HYPTSV; "hypotrichosis and recurrent skin vesicles"; the Onoufriadis report framed the same gene–disease relationship as "skin fragility and hypotrichosis" (PMID 31790667). The template lists synonyms as "not recorded," consistent with what was retrievable.

**Source type:** All information is **disease-level knowledge aggregated from individual patient case reports** (a handful of consanguineous families), not EHR-derived population data.

---

## 2. Etiology

**Primary cause — genetic.** HYPTSV is a monogenic disorder caused by **biallelic (homozygous or compound-heterozygous) loss-of-function/damaging variants in DSC3** (`HGNC:3037`), encoding desmocollin-3 (PMID 19765682, PMID 31790667, PMID 36061207). There is no infectious, environmental, or acquired etiology.

**Genetic risk factors:**
- The disease-causing variants are the sole established risk determinant. Reported variants (see §4): the nonsense **c.2129T>G (p.Leu710\*)** (Ayub 2009, PMID 19765682); the nonsense **c.2180T>G (p.Leu727\*)** (Onoufriadis 2020, as cited by PMID 36061207); and the missense **c.154G>C (p.Val52Leu)** (Al Hawsawi 2022, PMID 36061207).
- **Consanguinity** is the dominant contextual risk factor: every reported family is consanguineous (Afghan, Egyptian, Saudi), and the Saudi parents were first cousins (PMID 36061207). Consanguinity raises the probability of homozygosity for a rare recessive allele.
- **Modifier/susceptibility loci:** None identified. **Not available.**

**Environmental / lifestyle risk factors:** None known. Mechanical trauma may *precipitate* blistering in affected (already-mutant) skin (Onoufriadis 2020, via PMID 36061207) but is not an etiologic risk factor in unaffected individuals.

**Protective factors (genetic or environmental):** None identified. **Not available/Not applicable.**

**Gene–environment interactions:** The only plausible interaction is trauma-induced bullae superimposed on a genetically fragile epidermis (consistent with the *Dsc3* mouse phenotype of trauma-related blistering, PMID 18682494). No formal GxE data exist. **Largely not applicable.**

---

## 3. Phenotypes

Phenotypes are compiled from the three human reports. Frequencies are expressed as fraction of reported patients because the total N is tiny (not statistically generalizable).

| Phenotype | Type | Onset | Course | Reported frequency | Suggested HPO term |
|---|---|---|---|---|---|
| Sparse/fragile scalp hair (hypotrichosis) | Physical manifestation | Congenital–infancy | Variable (Saudi case: normal at birth → loss by age 2 → partial regrowth) | All families | `HP:0002209 (Sparse scalp hair)`; brittleness `HP:0002299 (Brittle hair)` / `HP:0004779 (Brittle scalp hair)` |
| Absent/sparse eyebrows | Physical manifestation | Infancy–early childhood | Partial later regrowth in Saudi case | Multiple families | `HP:0002223 (Absent eyebrow)` |
| Absent/sparse eyelashes | Physical manifestation | Infancy–early childhood | Partial later regrowth in Saudi case | Multiple families | `HP:0000561 (Absent eyelashes)` |
| Diffuse non-scarring alopecia | Clinical sign | Infancy | Variable | Saudi case (PMID 36061207) | `HP:0001596 (Alopecia)` |
| Recurrent skin vesicles with thin watery fluid | Clinical sign | Infancy/early childhood | **Episodic/recurrent**; in Afghan family vesicles burst, released fluid, and left scars healing over ~3–4 months | All families (defining feature) | `HP:0200037 (Skin vesicle)` |
| Intra-epidermal blister / bulla | Lab/histological + clinical | Childhood | Episodic | Saudi case (single bulla, dorsum of 4th finger) | `HP:0200037 (Skin vesicle)` (blister); `HP:0001030 (Fragile skin)` |
| Skin fragility / trauma-induced bullae | Clinical sign | Childhood | Trauma-triggered | Egyptian case (PMID 31790667); **absent** in Saudi case per its Table 1 | `HP:0001030 (Fragile skin)` |
| Post-inflammatory hyperpigmented macules | Clinical sign | At healed blister sites | Residual | Saudi case | *(no confirmed HPO term looked up — left blank rather than guess)* |
| Follicular hyperkeratosis / follicular papules on extremities | Clinical sign | Childhood | Stable | Saudi case | `HP:0007502 (Follicular hyperkeratosis)` |
| Dental anomalies, leukonychia, cracked lips, inverted nipple, syndactyly/clinodactyly | Mixed | — | — | Reported in the Egyptian case; **absent** in Afghan/Saudi cases | *(not individually term-mapped)* |

**Mucosal sparing:** Oral/mucosal vesicles are characteristically **not** seen — a key distinguishing feature from pemphigus and from some epidermolysis bullosa subtypes.

**Severity/progression:** Severity is **variable** between families and the hair phenotype can **fluctuate** (loss then partial regrowth with age, as documented longitudinally in the Saudi boy, PMID 36061207). Vesicle eruptions are **episodic/recurrent** by definition.

**Quality-of-life impact:** No formal QoL instrument (EQ-5D, SF-36, PROMIS) data exist for this disease. **Not available.** Qualitatively, recurrent painful/pruritic vesicles, visible alopecia and residual pigmentation/scarring carry cosmetic and psychosocial burden; life-threatening complications are not reported.

---

## 4. Genetic / Molecular Information

**Causal gene:** **DSC3** — desmocollin-3 — `HGNC:3037`, cytoband **18q12.1**, transcript NM_001941.4 (per PMID 36061207); NCBI MedGen lists DSC3 at 18q12.1. OMIM gene entry 600271 (desmocollin-3). DSC3 is one of three clustered desmocollin genes (DSC1–3) adjacent to the four desmoglein genes on chromosome 18.

**Pathogenic variants reported (complete known set):**

| Variant (cDNA) | Protein | Type | Exon | Zygosity | Family | Reference |
|---|---|---|---|---|---|---|
| c.2129T>G | p.Leu710\* | Nonsense (LoF) | exon 14 | Homozygous | Afghan (4 affected) | PMID 19765682 |
| c.2180T>G | p.Leu727\* | Nonsense (LoF) | — | Homozygous | Egyptian (1 boy) | PMID 31790667 (cited in PMID 36061207) |
| c.154G>C | p.Val52Leu | Missense | exon 2 | Homozygous (biallelic) | Saudi (1 boy) | PMID 36061207 |

- **Variant classification (ACMG/AMP):** The Saudi missense variant was classified as a **variant of uncertain significance (VUS, class 3)**, with VarSome criteria **PM2 + PP3** (PMID 36061207). The two nonsense variants are loss-of-function and are the basis for the disease's LoF mechanism.
- **In silico predictions for p.Val52Leu** (PMID 36061207): SIFT damaging (0), PROVEAN damaging (−2.46), MutationTaster disease-causing (0.9999), MutPred pathogenic (0.746), FATHMM damaging (0.7668), EIGEN pathogenic (0.8312), MetaRNN damaging (0.8289), Mutation Assessor medium (3.005). Val52 is evolutionarily conserved. 3D modeling (mCSM/ENCoM/DUET ΔΔG, mixed signs) led the authors to conclude the change "might disrupt DSC3 protein structure and function." CADD and PolyPhen-2 scores were not reported.
- **Allele frequency:** All three variants are private to their families. The Saudi variant was **absent (including heterozygous) from ~2000 in-house controls** and not present in the biallelic state in 1000 Genomes, gnomAD, or ExAC; no numeric frequency given (PMID 36061207). The Afghan variant was absent from control chromosomes in the original study. In population terms these are essentially **ultra-rare/private** alleles.
- **Somatic vs germline:** **Germline** in all cases.
- **Functional consequence:** **Loss of function** for the two nonsense variants (premature stop → truncated/absent desmocollin-3, likely nonsense-mediated decay). The missense variant is a presumed **hypomorphic/structure-disrupting** change (functional assays not performed).

**Modifier genes:** None identified. **Not available.**

**Epigenetic information:** No DNA methylation, histone, or chromatin studies exist for this disease. **Not available.**

**Chromosomal abnormalities:** None; chromosomal analysis was normal in the Saudi case (PMID 36061207). This is a single-gene point-mutation disorder, not a structural/CNV disorder.

---

## 5. Environmental Information

- **Environmental factors (toxins/radiation/pollution/occupational):** None implicated. **Not applicable** — this is a purely genetic disorder.
- **Lifestyle factors:** None implicated. **Not applicable.** (Mechanical friction/trauma can trigger blisters on already-affected skin, but is not a lifestyle risk factor.)
- **Infectious agents:** None. Mucosa is spared and there is no infectious trigger. **Not applicable.**

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain (initiating lesion → clinical manifestation)

1. **Biallelic DSC3 variant** (nonsense → truncation/NMD; or damaging missense) **leads to** loss or dysfunction of desmocollin-3 protein in desmosome-bearing epithelia (PMID 19765682, PMID 36061207). *(Demonstrated genetically; protein-level loss inferred for the human nonsense alleles, directly shown in mouse.)*
2. Reduced functional desmocollin-3 **results in** defective desmosomal cadherin complexes — desmocollin-3 normally pairs with desmogleins and links (via plakoglobin and plakophilins, especially PKP3, and desmoplakin) to the keratin intermediate-filament cytoskeleton (`GO:0030057 (desmosome)`) (background in PMID 36061207).
3. Defective desmosomes **lead to** impaired keratinocyte–keratinocyte adhesion in the epidermis. In the *Dsc3* conditional-knockout mouse, "loss of Dsc3 function in the epidermis causes impaired cell-cell adhesion, leading to intra-epidermal blistering" (PMID 18682494). *(Demonstrated in mouse; inferred for human.)*
4. Loss of adhesion **results in** acantholysis/intercellular separation (increased spaces between keratinocytes) and **intra-epidermal blister/vesicle formation** — histologically confirmed in the Saudi patient as an intraepidermal blister with widened interkeratinocyte spaces (PMID 36061207). The mouse lesions "resemble those observed in individuals with pemphigus vulgaris" (PMID 18682494).
5. **Branch A (skin):** vesicles fill with thin watery fluid, rupture, and heal (with scarring and residual hyperpigmentation over ~3–4 months in the Afghan family) → **recurrent skin vesicles** (PMID 19765682). Trauma can precipitate bullae (Egyptian case).
6. **Branch B (hair):** desmocollin-3 is required for hair-follicle integrity; its loss **leads to** telogen hair loss in mouse ("telogen hair loss," PMID 18682494) and to the human phenotype of **sparse/fragile scalp hair and absent eyebrows/eyelashes** (hypotrichosis) (PMID 19765682). A scalp biopsy in the Afghan family showed mild hair-follicle plugging.

### Supporting detail by category

- **Molecular pathways:** Desmosomal **cadherin-mediated cell–cell adhesion**; downstream linkage to the keratin cytoskeleton via armadillo proteins (plakoglobin, plakophilin-3) and desmoplakin. Not a classic signaling cascade (Wnt/MAPK/etc.). Relevant GO processes: `GO:0030057 (desmosome)` and `GO:0030216 (keratinocyte differentiation)`.
- **Cellular processes:** Loss of intercellular adhesion / acantholysis; blister cavity formation; disruption of the hair-follicle keratinocyte compartment.
- **Protein dysfunction:** Desmocollin-3 is a **type-1 transmembrane cadherin glycoprotein** with extracellular cadherin (EC) repeats and a cytoplasmic domain; "a" and "b" isoforms arise by alternative splicing of the C-terminus (PMID 36061207). Nonsense alleles truncate the protein (loss of function); the p.Val52Leu missense lies within the modeled extracellular cadherin region (Val52 interacting with Ile50, Ile60, Asp61) and is predicted to perturb folding/interactions (PMID 36061207).
- **Metabolic / biochemical abnormalities:** None — this is a structural adhesion defect, not a metabolic/enzymatic one. **Not applicable.**
- **Immune system involvement:** None primary. Notably the lesions *histologically resemble* pemphigus vulgaris (an autoantibody-mediated desmoglein-3 disease), but HYPTSV is **genetic, not autoimmune** (PMID 18682494). This resemblance is also central to the Payne 2010 critique (PMID 20159115), which questioned the blistering interpretation.
- **Tissue damage mechanism:** Mechanical/adhesive failure of the epidermis (± trauma), not oxidative/ischemic/fibrotic.
- **Molecular profiling (transcriptomics/proteomics/metabolomics/lipidomics), single-cell, spatial, multi-omics, CRISPR/RNAi screens:** **None available for this disease.**

**Cell types / anatomy for ontology annotation:** `CL:0000312 (keratinocyte)`; tissue `UBERON:0001003 (skin epidermis)`, `UBERON:0002073 (hair follicle)`; sites `UBERON:0000403 (scalp)` / `UBERON:8300000 (skin of scalp)`.

---

## 7. Anatomical Structures Affected

- **Organ level — primary:** **Skin** (epidermis) and **hair** (scalp hair, eyebrows, eyelashes). Body system: **integumentary**.
- **Secondary involvement:** Variable ectodermal appendage involvement in some patients — nails (leukonychia) and teeth (dental anomalies) in the Egyptian case; nails/teeth normal in the Saudi case (PMID 36061207). No internal-organ involvement; echocardiogram normal in the Saudi case.
- **Tissue level:** Stratified squamous **epithelial** tissue of the epidermis; hair-follicle epithelium. Suprabasal/intra-epidermal plane of blistering.
- **Cell level:** **Keratinocytes** (`CL:0000312 (keratinocyte)`) — the desmosome-bearing cells whose adhesion fails.
- **Subcellular level:** The **desmosome** (`GO:0030057 (desmosome)`), a plasma-membrane-associated intercellular junction. The affected protein is a transmembrane component of this junction. *(I did not look up a GO cellular-component term beyond "desmosome," so no additional CC term is asserted.)*
- **Localization:** `UBERON:0001003 (skin epidermis)`; `UBERON:0002073 (hair follicle)`; vesicle-prone sites include `UBERON:0000403 (scalp)` and extremities/trunk. **Lateralization:** bilateral/generalized distribution of vesicles and hypotrichosis (not a lateralized disorder).

---

## 8. Temporal Development

- **Onset:** **Congenital to early infancy.** Hypotrichosis/vesicles are present from birth or the first years. In the Saudi boy, blisters were present "since birth" while hair was normal at birth, with hair loss beginning ~age 1 and peaking by age 2 (PMID 36061207).
- **Onset pattern:** Chronic/insidious for hair; **episodic/recurrent** for vesicles.
- **Progression / course:** The hair phenotype can **fluctuate** — documented partial regrowth of scalp hair, eyebrows and eyelashes after age 2–3 in the Saudi case (PMID 36061207). Vesicles follow a **relapsing/recurrent** course; individual lesions in the Afghan family burst and then healed with scarring over ~3–4 months (PMID 19765682).
- **Disease stages:** No formal staging system exists. **Not applicable.**
- **Duration:** **Chronic/lifelong** genetic condition.
- **Remission patterns:** No spontaneous disease-level remission; individual vesicles resolve. The hair phenotype may partially improve with age.
- **Critical periods:** Infancy/early childhood (peak hair loss ~age 2 in the one longitudinally described case).

---

## 9. Inheritance and Population

- **Inheritance pattern:** **Autosomal recessive** — `HP:0000007 (Autosomal recessive inheritance)` — consistent across all reports (PMID 19765682, PMID 31790667, PMID 36061207).
- **Penetrance:** Appears **complete** in homozygotes within reported families (all biallelic carriers affected; heterozygous parents/sibs unaffected). Formal penetrance estimates not possible from so few families.
- **Expressivity:** **Variable** between families — e.g., trauma-induced bullae and dental/nail anomalies in the Egyptian case but not the Saudi case; hair phenotype fluctuates (PMID 36061207).
- **Genetic anticipation:** Not applicable (not a repeat-expansion disorder).
- **Germline mosaicism:** Not reported. **Not available.**
- **Founder effects:** None established; each family carries a private variant.
- **Consanguinity:** **Central** — all reported families are consanguineous (first-cousin parents in the Saudi family) (PMID 36061207).
- **Carrier frequency:** Not established; variants are private/ultra-rare, essentially absent from gnomAD in the biallelic state. **Not available.**
- **Epidemiology — prevalence/incidence:** **No quantitative estimate exists.** The disorder is "extremely rare"; the 2022 report notes only two families had been described before it (PMID 36061207), making ~3–4 families total worldwide. Orphanet does not publish a prevalence figure. **Prevalence/incidence: not available.**
- **Population demographics:** Reported families are of **Afghan/Pakistani, Egyptian, and Saudi** (Middle Eastern/South Asian consanguineous) origin — reflecting consanguinity rather than a true ethnic predilection.
- **Sex ratio:** Both sexes affected (Afghan family: 3 female, 1 male per the Table in PMID 36061207; Egyptian and Saudi probands male). No established sex bias (recessive, non-sex-linked).
- **Age distribution:** Affects children from birth onward; lifelong.

---

## 10. Diagnostics

- **Clinical examination / skin biopsy & histopathology:** The diagnostic cornerstone in practice. Skin biopsy of a blister edge in the Saudi case showed an **intraepidermal blister with increased spaces between keratinocytes (acantholysis-like)** (PMID 36061207). Scalp biopsy in the Afghan family showed **mild hair-follicle plugging** (PMID 19765682). The mouse model showed intra-epidermal, pemphigus-vulgaris-like separation (PMID 18682494).
- **Immunohistochemistry / direct immunofluorescence:** Not reported in the retrieved human cases — but clinically important to **exclude pemphigus** (DIF would be negative for autoantibodies in HYPTSV, distinguishing it from autoimmune pemphigus). **Disease-specific IHC data not available.**
- **Electron microscopy:** Not reported for the human cases. **Not available.**
- **Trichoscopy:** Normal in the Saudi case (PMID 36061207).
- **Laboratory tests / biomarkers / imaging / electrophysiology:** No specific blood/urine biomarker, imaging finding, or electrophysiologic test exists. Echocardiogram and chromosomal analysis were normal (PMID 36061207, used to exclude other conditions). **No disease-specific biomarker available.**
- **Genetic testing (definitive):**
  - **Single-gene / targeted DSC3 sequencing** confirms diagnosis when the phenotype is recognized.
  - **Whole-exome (WES)** and **whole-genome sequencing (WGS)** are the practical discovery tools; the Saudi diagnosis used **WGS** (Centogene; Illumina HiSeqX ~30×, BWA/hg19, SAMtools/PINDEL calling), followed by **Sanger sequencing** to confirm family segregation (PMID 36061207). The original Afghan diagnosis used **homozygosity/linkage mapping** (max multipoint LOD 3.30 at D18S877, locus 18q12.1) then candidate-gene Sanger sequencing of the desmoglein/desmocollin cluster (PMID 19765682).
  - **Chromosomal microarray/karyotype/FISH:** normal / not informative (point-mutation disorder).
  - **mtDNA / repeat-expansion testing:** Not applicable.
- **Omics-based diagnostics:** None in clinical use for this disease. **Not applicable.**
- **Clinical/diagnostic criteria:** No formal consensus criteria. Diagnosis rests on the triad of **hypotrichosis + recurrent (intra-epidermal) skin vesicles with mucosal sparing + biallelic DSC3 variant**.
- **Differential diagnosis** (per PMID 36061207): **ectodermal dysplasia–skin fragility syndrome (ED-SFS, PKP1)**, **skin fragility–woolly hair syndrome (DSP)**, and **pemphigus vulgaris** (autoimmune; distinguished by positive DIF/autoantibodies and mucosal involvement). Also epidermolysis bullosa subtypes.
- **Screening:** For at-risk consanguineous families, **cascade/carrier testing** of the known familial variant and **prenatal/preimplantation genetic testing** are the relevant approaches (see §13). No newborn-screening program exists.

---

## 11. Outcome / Prognosis

- **Survival / mortality / life expectancy:** No data suggest reduced survival; HYPTSV is **not life-threatening** and there are no reported disease-specific deaths. Formal survival statistics **do not exist (not applicable)**. (Note: complete *Dsc3*-null mice are embryonic-lethal (PMID 16418220), but humans with the disease are hypomorphic/epidermis-level and survive normally.)
- **Morbidity / disability:** Morbidity is **cutaneous and cosmetic** — recurrent vesicles, scarring, residual hyperpigmentation, and visible alopecia. No systemic disability reported. No ICF/disability data available.
- **Quality-of-life measures:** No EQ-5D/SF-36/PROMIS data. **Not available.**
- **Complications:** Potential secondary bacterial infection of ruptured vesicles and scarring (general dermatologic expectation; not quantified in the sources). Residual post-inflammatory hyperpigmentation documented (PMID 36061207).
- **Recovery potential:** Individual vesicles heal; hair may partially regrow with age (PMID 36061207). The underlying genetic defect is permanent.
- **Prognostic factors / prognostic biomarkers:** None established. **Not available.** Expressivity varies by family/variant.

---

## 12. Treatment

**There is no disease-specific or curative therapy.** Management is **supportive** (`NCIT:C15747 (Supportive Care)`).

- **Pharmacotherapy / supportive care (per PMID 36061207):** "Although there is no specific management in these cases, patients are treated with supportive treatment." Reported measures: **calamine lotion** (`CHEBI:756047 (calamine)`) for blisters, and **NSAIDs** for symptom relief — ibuprofen (`CHEBI:5855 (ibuprofen)`), naproxen, and aspirin. Good wound/skin care and infection prevention follow general genodermatosis practice.
- **Pharmacogenomics:** Not applicable. **Not available.**
- **Advanced therapeutics** (gene therapy, cell therapy, RNA-based, targeted, immunotherapy): **None developed or in trials.** Not applicable.
- **Surgical / interventional:** None indicated.
- **Rehabilitative:** Not applicable.
- **Experimental / clinical trials:** No registered trials (ClinicalTrials.gov) for HYPTSV were identifiable. **Not available.**
- **Treatment outcomes / adverse events:** No response-rate or FAERS data specific to this disease. **Not applicable.**
- **Treatment strategy / personalized medicine:** Care is individualized symptomatic dermatologic management plus **genetic counseling** (`NCIT:C15240 (Genetic Counseling)`).

Suggested NCIT intervention terms: `NCIT:C15747 (Supportive Care)`, `NCIT:C15240 (Genetic Counseling)`.

---

## 13. Prevention

- **Primary prevention:** Not possible at the individual genetic level. At the population/family level, **genetic counseling** about consanguinity and recurrence risk (25% per pregnancy for carrier couples) is the key intervention (`NCIT:C15240 (Genetic Counseling)`).
- **Secondary prevention:** Early recognition and skin care to limit vesicle complications; prompt treatment of superinfection.
- **Tertiary prevention:** Wound care, infection prevention, and cosmetic/psychosocial support to limit scarring and disability.
- **Immunization / public-health / environmental interventions:** Not applicable (non-infectious, non-environmental).
- **Genetic screening / reproductive options (per PMID 36061207):** For known-carrier/affected families — **carrier (cascade) testing**, **prenatal diagnosis**, and **preimplantation genetic testing for monogenic disease (PGT-M) with IVF**. The Saudi report explicitly recommends PGT-M/PGT with IVF for future pregnancies and cites Saudi NIPT/PGT programs.
- **Risk stratification:** Consanguineous families with an affected proband are the high-risk group warranting counseling and testing.

---

## 14. Other Species / Natural Disease

- **Taxonomy / orthologs:** Human `NCBITaxon:9606 (Homo sapiens)` DSC3 (`HGNC:3037`) has a mouse (`NCBITaxon:10090 (Mus musculus)`) ortholog **Dsc3**, the basis of the knockout models below. Desmocollins are conserved across mammals.
- **Naturally occurring disease in other species / breeds (OMIA, VetCompass):** **No naturally occurring DSC3-linked disease in companion animals or other species was retrievable.** No VBO breed association found. **Not available / not applicable.**
- **Comparative biology:** The mouse epidermal-knockout recapitulates the human adhesion defect (see §15) and the lesions are compared to human **pemphigus vulgaris** (PMID 18682494), illustrating conserved desmosomal adhesion biology.
- **Zoonotic / cross-species transmission:** Not applicable (genetic, non-transmissible).

---

## 15. Model Organisms

Two mouse models define the mechanistic understanding of DSC3 loss:

**1. Global *Dsc3*-null mouse — Den, Cheng, Merched-Sauvage & Koch 2006** (*J Cell Sci* 119:482–489; **PMID 16418220**):
- **Type:** Conventional germline knockout (mammalian, mouse).
- **Phenotype:** "**Unexpectedly, homozygous mutants show a pre-implantation lethal phenotype**" — most die "even before mature desmosomes are formed in the embryo" (PMID 16418220).
- **Implication/limitation:** Complete germline loss is **embryonic-lethal**, so it cannot model the postnatal skin/hair disease; it established that *Dsc3* has an essential early-developmental role beyond epidermis. Humans with HYPTSV survive because their alleles are hypomorphic or because epidermal consequences differ — a point central to the Payne critique (PMID 20159115).

**2. Epidermis-specific conditional *Dsc3* knockout — Chen, Den & Koch 2008** (*J Cell Sci* 121(17):2844–2849; **PMID 18682494**):
- **Type:** **Conditional (Cre/loxP) epidermis-targeted knockout** mouse.
- **Phenotype recapitulation:** "Loss of Dsc3 function in the epidermis causes **impaired cell-cell adhesion, leading to intra-epidermal blistering and telogen hair loss**," with lesions that "**resemble those observed in individuals with pemphigus vulgaris**" (PMID 18682494). This captures the **two cardinal human features — skin blistering/vesicles and hair loss** — making it the best available model of HYPTSV mechanism.
- **Limitations:** Mouse blistering is described as PV-like and intra-epidermal; the exact correspondence to the human "watery vesicle" morphology and the species-level differences (e.g., trauma dependence, mucosal involvement) are not fully resolved. The model is a complete epidermal null, whereas human patients carry specific point mutations (including a VUS missense) that may be hypomorphic.
- **Applications:** Mechanistic study of desmocollin-3 in epidermal adhesion and hair-cycle/telogen biology; a comparative model for pemphigus-like acantholysis.

**Other model systems** (zebrafish, Drosophila, C. elegans, yeast, organoids, iPSC, cell lines) specific to HYPTSV: **none retrievable.** **Not available.** Model-organism resource: Mouse Genome Informatics (MGI) curates *Dsc3* alleles (not independently queried this session).

---

## Evidence Summary & Key Quotes

- **Gene discovery (human):** "revealed a homozygous nonsense mutation (c.2129T>G [p.Leu710X]) in exon-14 of the desmocollin-3 (DSC3) gene"; "A maximum multipoint LOD score of 3.30 (theta = 0.00) was obtained at marker D18S877" — Ayub et al. 2009, **PMID 19765682**.
- **Controversy (human):** "No evidence of skin blisters with human desmocollin-3 gene mutation" — Payne 2010, **PMID 20159115** (a published challenge; the gene–disease relationship was subsequently supported by the Egyptian and Saudi families).
- **Third family / missense (human):** novel biallelic **c.154G>C (p.Val52Leu)** in DSC3, "the 3rd novel variant reported in the DSC3 gene associated with the HYPTSV phenotype," VUS (PM2, PP3) — Al Hawsawi et al. 2022, **PMID 36061207**.
- **Mechanism (mouse):** "loss of Dsc3 function in the epidermis causes impaired cell-cell adhesion, leading to intra-epidermal blistering and telogen hair loss" — Chen et al. 2008, **PMID 18682494**.
- **Early essentiality (mouse):** "homozygous mutants show a pre-implantation lethal phenotype" — Den et al. 2006, **PMID 16418220**.

## Consolidated ontology term suggestions

| Concept | Term |
|---|---|
| Disease | `MONDO:0013136 (hereditary hypotrichosis with recurrent skin vesicles)` |
| Causal gene | `HGNC:3037 (DSC3)` |
| Desmosome (junction/CC) | `GO:0030057 (desmosome)` |
| Keratinocyte differentiation | `GO:0030216 (keratinocyte differentiation)` |
| Target cell | `CL:0000312 (keratinocyte)` |
| Epidermis | `UBERON:0001003 (skin epidermis)` |
| Hair follicle | `UBERON:0002073 (hair follicle)` |
| Scalp | `UBERON:0000403 (scalp)` / `UBERON:8300000 (skin of scalp)` |
| Sparse scalp hair | `HP:0002209 (Sparse scalp hair)` |
| Brittle/fragile hair | `HP:0002299 (Brittle hair)`; `HP:0004779 (Brittle scalp hair)` |
| Absent eyebrows | `HP:0002223 (Absent eyebrow)` |
| Absent eyelashes | `HP:0000561 (Absent eyelashes)` |
| Alopecia | `HP:0001596 (Alopecia)` |
| Skin vesicle/blister | `HP:0200037 (Skin vesicle)` |
| Skin fragility | `HP:0001030 (Fragile skin)` |
| Follicular hyperkeratosis | `HP:0007502 (Follicular hyperkeratosis)` |
| Inheritance | `HP:0000007 (Autosomal recessive inheritance)` |
| Treatment — calamine | `CHEBI:756047 (calamine)` |
| Treatment — ibuprofen | `CHEBI:5855 (ibuprofen)` |
| Supportive care | `NCIT:C15747 (Supportive Care)` |
| Genetic counseling | `NCIT:C15240 (Genetic Counseling)` |
| Human / mouse taxa | `NCBITaxon:9606 (Homo sapiens)` / `NCBITaxon:10090 (Mus musculus)` |

**Sources:**
- [Ayub et al. 2009, Am J Hum Genet — PMID 19765682](https://europepmc.org/abstract/MED/19765682)
- [Payne 2010, Am J Hum Genet — PMID 20159115](https://europepmc.org/abstract/MED/20159115)
- [Onoufriadis et al. 2020, J Invest Dermatol — PMID 31790667](https://europepmc.org/abstract/MED/31790667)
- [Al Hawsawi et al. 2022, Front Genet — PMID 36061207 (open access)](https://europepmc.org/article/MED/36061207)
- [Chen, Den & Koch 2008, J Cell Sci — PMID 18682494](https://europepmc.org/articles/PMC2659849)
- [Den et al. 2006, J Cell Sci — PMID 16418220](https://europepmc.org/abstract/MED/16418220)
- [NCBI MedGen C2751292 (DSC3, 18q12.1; Orphanet ORPHA217407)](https://www.ncbi.nlm.nih.gov/medgen/C2751292)
- [KEGG DISEASE H00782](https://www.kegg.jp/entry/H00782)
- [LOVD disease #03256 (HYPTSV)](https://databases.lovd.nl/shared/diseases/03256)
- [Wikipedia: DSC3](https://en.wikipedia.org/wiki/DSC3)
- Ontology IDs confirmed via EBI OLS4 (MONDO, GO, CL, UBERON, HP, CHEBI, NCIT, NCBITaxon) and HGNC.

---

**Coverage note:** Sections drawing on patient-level clinical, genetic, and mouse-model data are well supported by primary literature (6 PMIDs). Sections requiring population-scale or trial data — quantitative epidemiology (prevalence/incidence), survival/mortality statistics, formal QoL metrics, omics profiling, registered clinical trials, and naturally occurring animal disease — returned **no disease-specific data** and are marked "not available/not applicable" above rather than populated from memory, as instructed. Two intended retrievals (direct PMC HTML and a local `curl`) were blocked (bot-check / sandbox approval); I routed around them through the Europe PMC and EBI OLS APIs, so no cited claim rests on an un-retrieved source.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 13 |
| Resolved | 9 |
| Unresolved (possible confabulation) | 4 |
| Unverifiable | 0 |
| Quoted claims checked | 4 |
| Quoted claims found in source | 4 |
| Quoted claims **not** found in source | 0 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 9 |
| On topic | 5 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1016/j.ajhg.2009.08.015` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1016/j.ajhg.2009.09.021` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1016/j.jid.2019.10.015` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1242/jcs.031518` (1 mention) - Identifier did not resolve to a record

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `PMID:31790667`: "skin fragility and hypotrichosis"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 27 |
| Resolved | 24 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 22 |
| Terms named correctly | 22 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:613102` (1 mention)
- `ORPHA:217407` (1 mention)

24 of 27 terms resolved to a current term; the rest could not be looked up either way.